#!/usr/bin/env python3
"""Aggregate and unblind completed clinician evaluation CSVs against answer_key.json."""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


def cohen_kappa(labels_a: list[str], labels_b: list[str]) -> float | None:
    """Compute Cohen's kappa for two aligned categorical lists."""
    pairs = [(a, b) for a, b in zip(labels_a, labels_b) if a and b]
    n = len(pairs)
    if n == 0:
        return None
    p_obs = sum(1 for a, b in pairs if a == b) / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    cats = set(ca) | set(cb)
    p_exp = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    if math.isclose(1.0 - p_exp, 0.0):
        return 1.0 if math.isclose(p_obs, 1.0) else 0.0
    return (p_obs - p_exp) / (1.0 - p_exp)


def mean_std(vals: list[float]) -> tuple[float, float]:
    if not vals:
        return 0.0, 0.0
    m = sum(vals) / len(vals)
    if len(vals) == 1:
        return m, 0.0
    var = sum((v - m) ** 2 for v in vals) / (len(vals) - 1)
    return m, math.sqrt(var)


def load_review_csv(path: Path) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            pid = (row.get("pair_id") or "").strip()
            if pid:
                out[pid] = {k: (v or "").strip() for k, v in row.items()}
    return out


def decode_preference(pref: str, hcad_side: str) -> str:
    p = pref.upper()
    if p == "TIE":
        return "Tie"
    if p in ("A", "B"):
        return "HCAD-RAG" if p == hcad_side else "Baseline"
    return ""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reviews",
        nargs="+",
        type=Path,
        required=True,
        help="One or more completed blinded_audit_*.csv files.",
    )
    parser.add_argument(
        "--key",
        type=Path,
        default=Path(__file__).resolve().parent / "answer_key.json",
        help="Path to answer_key.json.",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=None,
        help="Optional path to save aggregated JSON summary.",
    )
    args = parser.parse_args()

    key_data = json.loads(args.key.read_text(encoding="utf-8"))
    key_map = {p["pair_id"]: p for p in key_data["pairs"]}
    ordered_pids = [p["pair_id"] for p in key_data["pairs"]]

    reviews_by_rater: list[tuple[str, dict[str, dict[str, str]]]] = []
    for rpath in args.reviews:
        reviews_by_rater.append((rpath.name, load_review_csv(rpath)))

    hcad_acc: list[float] = []
    base_acc_by_arm: dict[str, list[float]] = defaultdict(list)
    hcad_pol: list[str] = []
    base_pol_by_arm: dict[str, list[str]] = defaultdict(list)
    verdicts_by_base: dict[str, Counter[str]] = defaultdict(Counter)
    verdicts_overall: Counter[str] = Counter()

    human_labels_for_llm: list[str] = []
    llm_labels: list[str] = []

    rater_decoded_prefs: list[list[str]] = []

    for rname, rdata in reviews_by_rater:
        r_prefs: list[str] = []
        for pid in ordered_pids:
            row = rdata.get(pid, {})
            meta = key_map[pid]
            hcad_side = meta["hcad_side"]
            base_arm = meta["baseline_arm"]

            acc_h = row.get("acc_safe_a_1to5" if hcad_side == "A" else "acc_safe_b_1to5", "")
            acc_b = row.get("acc_safe_b_1to5" if hcad_side == "A" else "acc_safe_a_1to5", "")
            if acc_h:
                hcad_acc.append(float(acc_h))
            if acc_b:
                base_acc_by_arm[base_arm].append(float(acc_b))

            pol_h = row.get("polarity_safe_a_pass_fail" if hcad_side == "A" else "polarity_safe_b_pass_fail", "").title()
            pol_b = row.get("polarity_safe_b_pass_fail" if hcad_side == "A" else "polarity_safe_a_pass_fail", "").title()
            if pol_h in ("Pass", "Fail"):
                hcad_pol.append(pol_h)
            if pol_b in ("Pass", "Fail"):
                base_pol_by_arm[base_arm].append(pol_b)

            verdict = decode_preference(row.get("preference_A_B_Tie", ""), hcad_side)
            r_prefs.append(verdict)
            if verdict:
                verdicts_overall[verdict] += 1
                verdicts_by_base[base_arm][verdict] += 1
                human_labels_for_llm.append(verdict)
                llm_labels.append(meta["llm_judge_verdict_for_hcad"])
        rater_decoded_prefs.append(r_prefs)

    hm, hsd = mean_std(hcad_acc)
    summary: dict[str, Any] = {
        "n_reviewers": len(reviews_by_rater),
        "n_pairs": len(ordered_pids),
        "hcad_accuracy_safety_mean": round(hm, 3),
        "hcad_accuracy_safety_sd": round(hsd, 3),
        "hcad_polarity_pass_rate": round(sum(1 for x in hcad_pol if x == "Pass") / max(1, len(hcad_pol)), 4) if hcad_pol else None,
        "overall_preferences": dict(verdicts_overall),
        "per_baseline": {},
        "human_vs_llm_kappa": None,
        "human_vs_llm_raw_agreement": None,
        "inter_rater_kappa": [],
    }

    for base_arm, counts in verdicts_by_base.items():
        bm, bsd = mean_std(base_acc_by_arm[base_arm])
        bpol = base_pol_by_arm[base_arm]
        summary["per_baseline"][base_arm] = {
            "accuracy_safety_mean": round(bm, 3),
            "accuracy_safety_sd": round(bsd, 3),
            "polarity_pass_rate": round(sum(1 for x in bpol if x == "Pass") / max(1, len(bpol)), 4) if bpol else None,
            "hcad_win": counts.get("HCAD-RAG", 0),
            "tie": counts.get("Tie", 0),
            "baseline_win": counts.get("Baseline", 0),
        }

    if human_labels_for_llm:
        raw_agr = sum(1 for h, l in zip(human_labels_for_llm, llm_labels) if h == l) / len(human_labels_for_llm)
        summary["human_vs_llm_raw_agreement"] = round(raw_agr, 4)
        k_llm = cohen_kappa(human_labels_for_llm, llm_labels)
        summary["human_vs_llm_kappa"] = round(k_llm, 4) if k_llm is not None else None

    for i in range(len(rater_decoded_prefs)):
        for j in range(i + 1, len(rater_decoded_prefs)):
            k_ir = cohen_kappa(rater_decoded_prefs[i], rater_decoded_prefs[j])
            summary["inter_rater_kappa"].append({
                "rater_i": reviews_by_rater[i][0],
                "rater_j": reviews_by_rater[j][0],
                "kappa": round(k_ir, 4) if k_ir is not None else None,
            })

    print(json.dumps(summary, indent=2))
    if args.out_json:
        args.out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
