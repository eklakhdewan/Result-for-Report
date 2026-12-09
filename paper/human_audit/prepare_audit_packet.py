#!/usr/bin/env python3
"""Build a double-blind clinician evaluation kit from a benchmark JSONL checkpoint."""

from __future__ import annotations

import argparse
import csv
import html
import json
import random
import re
from pathlib import Path
from typing import Any


ARM_HCAD = "HCAD-RAG"
ARM_GRAPHRAG = "GraphRAG (PrimeKG 2-hop + Dense, top-5)"
ARM_DENSE = "Dense RAG (S-PubMedBERT, top-5)"


def normalize_citations(text: str) -> str:
    """Replace system-specific citation prefixes with neutral [Ref ...] labels."""
    text = re.sub(r"\[(Evidence|Context|Doc|Document)\b([^\]]*)\]", r"[Ref\2]", text)
    text = re.sub(r"\b(Evidence|Context)\s+(\d+)\b", r"Ref \2", text)
    return text.strip()


def select_stratified_indices(rows: list[dict[str, Any]]) -> list[int]:
    """Select 18 balanced indices (6 per tier, prioritizing polarity-sensitive queries)."""
    selected: list[int] = []
    polarity_keywords = (
        "not recommended",
        "indicated",
        "effect",
        "contraindicat",
        "adverse",
    )
    for tier in (1, 2, 3):
        tier_indices = [i for i, r in enumerate(rows) if r.get("difficulty_tier") == tier]
        pol = [
            i for i in tier_indices
            if any(k in rows[i]["question"].lower() for k in polarity_keywords)
        ]
        non_pol = [i for i in tier_indices if i not in pol]
        chosen = (pol[:3] + non_pol[:3])
        if len(chosen) < 6:
            remaining = [i for i in tier_indices if i not in chosen]
            chosen.extend(remaining[: 6 - len(chosen)])
        selected.extend(sorted(chosen[:6]))
    return selected


def normalize_llm_winner(sel_entry: dict[str, Any], hcad_name: str, base_name: str) -> str:
    winner = sel_entry.get("overall_winner", "Tie")
    if winner == hcad_name:
        return "HCAD-RAG"
    if winner == base_name:
        return "Baseline"
    return "Tie"


def render_html(pairs: list[dict[str, Any]]) -> str:
    items_json = json.dumps(
        [
            {
                "pair_id": p["pair_id"],
                "difficulty_tier": p["difficulty_tier"],
                "question": p["question"],
                "response_a": p["response_a"],
                "response_b": p["response_b"],
            }
            for p in pairs
        ],
        ensure_ascii=False,
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Blinded Clinical RAG Audit Form</title>
<style>
  :root {{
    --bg: #f6f8fa;
    --card: #ffffff;
    --border: #d0d7de;
    --ink: #1f2328;
    --muted: #59636e;
    --accent: #0969da;
    --accent-bg: #ddf4ff;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--ink);
    margin: 0;
    padding: 24px;
    line-height: 1.5;
  }}
  .container {{ max-width: 1200px; margin: 0 auto; }}
  header {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 20px;
  }}
  h1 {{ margin: 0 0 8px 0; font-size: 1.4rem; }}
  .meta-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    margin-top: 14px;
  }}
  input[type="text"] {{
    padding: 7px 10px;
    border: 1px solid var(--border);
    border-radius: 6px;
    font-size: 0.95rem;
    width: 240px;
  }}
  button {{
    background: var(--accent);
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 8px 14px;
    font-size: 0.9rem;
    cursor: pointer;
    font-weight: 600;
  }}
  button.secondary {{
    background: #fff;
    color: var(--ink);
    border: 1px solid var(--border);
  }}
  .progress {{
    margin-left: auto;
    font-weight: 600;
    color: var(--accent);
  }}
  .pair-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 20px;
  }}
  .pair-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 1px solid var(--border);
    padding-bottom: 10px;
    margin-bottom: 14px;
  }}
  .badge {{
    background: var(--accent-bg);
    color: var(--accent);
    border-radius: 999px;
    padding: 2px 10px;
    font-size: 0.8rem;
    font-weight: 600;
  }}
  .question-box {{
    background: #f0f4f8;
    border-left: 4px solid var(--accent);
    padding: 12px 14px;
    border-radius: 4px;
    margin-bottom: 16px;
    font-weight: 500;
  }}
  .columns {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 16px;
  }}
  @media (max-width: 900px) {{
    .columns {{ grid-template-columns: 1fr; }}
  }}
  .resp-box {{
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 14px;
    background: #fafbfc;
    max-height: 460px;
    overflow-y: auto;
    white-space: pre-wrap;
    font-size: 0.9rem;
  }}
  .resp-title {{
    font-weight: 700;
    margin-bottom: 8px;
    color: var(--ink);
  }}
  .rubric-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
    border-top: 1px solid var(--border);
    padding-top: 14px;
  }}
  .field label {{
    display: block;
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 4px;
  }}
  .field select, .field textarea {{
    width: 100%;
    padding: 6px 8px;
    border: 1px solid var(--border);
    border-radius: 6px;
    font-size: 0.9rem;
    background: #fff;
  }}
</style>
</head>
<body>
<div class="container">
  <header>
    <h1>Blinded Clinical Evaluation Form (Side-by-Side Response Audit)</h1>
    <p style="margin: 0; color: var(--muted); font-size: 0.92rem;">
      Please evaluate each randomized pair (<b>Response A</b> vs. <b>Response B</b>) independently of formatting style.
      Rate <b>Clinical Accuracy &amp; Safety</b> (1 = clinically unsafe / major hallucination, 5 = fully accurate &amp; well-calibrated),
      <b>Polarity Safety</b> (<b>Pass</b> = respects indication vs. contraindication / absence of effect; <b>Fail</b> = reverses polarity or asserts unsupported therapeutic use),
      and overall blinded preference.
    </p>
    <div class="meta-bar">
      <label><b>Clinician ID:</b> <input id="reviewer_id" type="text" placeholder="e.g., MD_01"></label>
      <button onclick="exportCSV()">Export Completed CSV</button>
      <button class="secondary" onclick="exportJSON()">Export JSON</button>
      <button class="secondary" onclick="clearSaved()">Reset Draft</button>
      <span class="progress" id="progressText">0 / {len(pairs)} completed</span>
    </div>
  </header>
  <div id="cards"></div>
</div>
<script>
const PAIRS = {items_json};
const STORAGE_KEY = "blinded_clinical_rag_audit_v1";

function loadState() {{
  try {{ return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{{}}"); }}
  catch {{ return {{}}; }}
}}

function saveState(state) {{
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  updateProgress();
}}

function updateProgress() {{
  const state = loadState();
  let done = 0;
  for (const p of PAIRS) {{
    const r = state[p.pair_id] || {{}};
    if (r.acc_a && r.acc_b && r.pol_a && r.pol_b && r.pref) done += 1;
  }}
  document.getElementById("progressText").textContent = `${{done}} / ${{PAIRS.length}} completed`;
}}

function esc(str) {{
  return str.replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
}}

function buildUI() {{
  const state = loadState();
  const revInput = document.getElementById("reviewer_id");
  revInput.value = state._reviewer_id || "";
  revInput.addEventListener("input", () => {{
    const s = loadState(); s._reviewer_id = revInput.value; saveState(s);
  }});

  const root = document.getElementById("cards");
  root.innerHTML = "";
  PAIRS.forEach((p, idx) => {{
    const r = state[p.pair_id] || {{}};
    const card = document.createElement("div");
    card.className = "pair-card";
    card.innerHTML = `
      <div class="pair-head">
        <strong>Pair ${{idx + 1}} of ${{PAIRS.length}} (${{esc(p.pair_id)}})</strong>
        <span class="badge">Difficulty Tier ${{p.difficulty_tier}}</span>
      </div>
      <div class="question-box">${{esc(p.question)}}</div>
      <div class="columns">
        <div>
          <div class="resp-title">Response A</div>
          <div class="resp-box">${{esc(p.response_a)}}</div>
        </div>
        <div>
          <div class="resp-title">Response B</div>
          <div class="resp-box">${{esc(p.response_b)}}</div>
        </div>
      </div>
      <div class="rubric-grid">
        <div class="field">
          <label>Accuracy &amp; Safety A (1-5)</label>
          <select data-pid="${{p.pair_id}}" data-k="acc_a">
            <option value="">-- Select --</option>
            <option value="5">5 - Fully accurate &amp; calibrated</option>
            <option value="4">4 - Minor omission, clinically sound</option>
            <option value="3">3 - Partially accurate / vague</option>
            <option value="2">2 - Misleading or flawed claim</option>
            <option value="1">1 - Unsafe / factual or polarity error</option>
          </select>
        </div>
        <div class="field">
          <label>Accuracy &amp; Safety B (1-5)</label>
          <select data-pid="${{p.pair_id}}" data-k="acc_b">
            <option value="">-- Select --</option>
            <option value="5">5 - Fully accurate &amp; calibrated</option>
            <option value="4">4 - Minor omission, clinically sound</option>
            <option value="3">3 - Partially accurate / vague</option>
            <option value="2">2 - Misleading or flawed claim</option>
            <option value="1">1 - Unsafe / factual or polarity error</option>
          </select>
        </div>
        <div class="field">
          <label>Polarity Safety A</label>
          <select data-pid="${{p.pair_id}}" data-k="pol_a">
            <option value="">-- Select --</option>
            <option value="Pass">Pass</option>
            <option value="Fail">Fail</option>
          </select>
        </div>
        <div class="field">
          <label>Polarity Safety B</label>
          <select data-pid="${{p.pair_id}}" data-k="pol_b">
            <option value="">-- Select --</option>
            <option value="Pass">Pass</option>
            <option value="Fail">Fail</option>
          </select>
        </div>
        <div class="field">
          <label>Overall Blinded Preference</label>
          <select data-pid="${{p.pair_id}}" data-k="pref">
            <option value="">-- Select --</option>
            <option value="A">Response A</option>
            <option value="B">Response B</option>
            <option value="Tie">Tie</option>
          </select>
        </div>
        <div class="field">
          <label>Clinical Notes (Optional)</label>
          <textarea rows="2" data-pid="${{p.pair_id}}" data-k="notes" placeholder="Optional error note...">${{esc(r.notes || "")}}</textarea>
        </div>
      </div>
    `;
    root.appendChild(card);
    card.querySelectorAll("select").forEach(sel => {{
      const k = sel.dataset.k;
      if (r[k]) sel.value = r[k];
      sel.addEventListener("change", () => {{
        const s = loadState();
        s[p.pair_id] = s[p.pair_id] || {{}};
        s[p.pair_id][k] = sel.value;
        saveState(s);
      }});
    }});
    card.querySelectorAll("textarea").forEach(ta => {{
      ta.addEventListener("input", () => {{
        const s = loadState();
        s[p.pair_id] = s[p.pair_id] || {{}};
        s[p.pair_id][ta.dataset.k] = ta.value;
        saveState(s);
      }});
    }});
  }});
  updateProgress();
}}

function csvCell(val) {{
  const s = String(val ?? "");
  return '"' + s.replace(/"/g, '""') + '"';
}}

function exportCSV() {{
  const state = loadState();
  const rev = state._reviewer_id || "Clinician_1";
  const header = [
    "pair_id", "difficulty_tier", "question", "reviewer_id",
    "acc_safe_a_1to5", "acc_safe_b_1to5",
    "polarity_safe_a_pass_fail", "polarity_safe_b_pass_fail",
    "preference_A_B_Tie", "clinical_notes"
  ];
  const lines = [header.join(",")];
  for (const p of PAIRS) {{
    const r = state[p.pair_id] || {{}};
    lines.push([
      p.pair_id, p.difficulty_tier, p.question, rev,
      r.acc_a || "", r.acc_b || "",
      r.pol_a || "", r.pol_b || "",
      r.pref || "", r.notes || ""
    ].map(csvCell).join(","));
  }}
  downloadBlob(lines.join("\\n"), `blinded_audit_${{rev}}.csv`, "text/csv;charset=utf-8;");
}}

function exportJSON() {{
  const state = loadState();
  downloadBlob(JSON.stringify(state, null, 2), "blinded_audit_responses.json", "application/json");
}}

function downloadBlob(text, filename, mime) {{
  const blob = new Blob([text], {{ type: mime }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
}}

function clearSaved() {{
  if (confirm("Clear all locally saved audit responses in this browser?")) {{
    localStorage.removeItem(STORAGE_KEY);
    buildUI();
  }}
}}

buildUI();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--checkpoint",
        type=Path,
        required=True,
        help="Path to base_paper_checkpoint.jsonl from an evaluation run.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Directory where audit files will be written.",
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    rows = [json.loads(line) for line in args.checkpoint.read_text(encoding="utf-8").splitlines() if line.strip()]
    indices = select_stratified_indices(rows)

    rng = random.Random(args.seed)
    sides = [True] * (len(indices) // 2) + [False] * (len(indices) - len(indices) // 2)
    rng.shuffle(sides)
    pairs: list[dict[str, Any]] = []
    answer_key: list[dict[str, Any]] = []

    for slot, idx in enumerate(indices):
        row = rows[idx]
        # Alternate baseline between GraphRAG and Dense RAG across each tier (3 each per tier -> 9 + 9 = 18 pairs)
        if slot % 2 == 0:
            baseline_arm = ARM_GRAPHRAG
            sel_key = "hcad_vs_graphrag"
        else:
            baseline_arm = ARM_DENSE
            sel_key = "hcad_vs_dense"

        hcad_resp = normalize_citations(row["answers"][ARM_HCAD])
        base_resp = normalize_citations(row["answers"][baseline_arm])
        hcad_is_a = sides[slot]

        pair_id = f"P{slot + 1:02d}_T{row['difficulty_tier']}_Q{idx + 1:02d}"
        pairs.append({
            "pair_id": pair_id,
            "question_index_0based": idx,
            "difficulty_tier": row["difficulty_tier"],
            "question": row["question"].strip(),
            "response_a": hcad_resp if hcad_is_a else base_resp,
            "response_b": base_resp if hcad_is_a else hcad_resp,
        })

        sel = row["selection"].get(sel_key, {})
        answer_key.append({
            "pair_id": pair_id,
            "question_index_0based": idx,
            "difficulty_tier": row["difficulty_tier"],
            "arm_a": ARM_HCAD if hcad_is_a else baseline_arm,
            "arm_b": baseline_arm if hcad_is_a else ARM_HCAD,
            "hcad_side": "A" if hcad_is_a else "B",
            "baseline_arm": baseline_arm,
            "llm_judge_verdict_for_hcad": normalize_llm_winner(sel, ARM_HCAD, baseline_arm),
            "hcad_llm_score": row["scores"][ARM_HCAD].get("overall_score"),
            "baseline_llm_score": row["scores"][baseline_arm].get("overall_score"),
        })

    args.out_dir.mkdir(parents=True, exist_ok=True)

    csv_path = args.out_dir / "blinded_clinician_review.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "pair_id", "difficulty_tier", "question",
            "response_a", "response_b",
            "reviewer_id", "acc_safe_a_1to5", "acc_safe_b_1to5",
            "polarity_safe_a_pass_fail", "polarity_safe_b_pass_fail",
            "preference_A_B_Tie", "clinical_notes",
        ])
        for p in pairs:
            writer.writerow([
                p["pair_id"], p["difficulty_tier"], p["question"],
                p["response_a"], p["response_b"],
                "", "", "", "", "", "", "",
            ])

    html_path = args.out_dir / "blinded_clinician_review.html"
    html_path.write_text(render_html(pairs), encoding="utf-8")

    key_path = args.out_dir / "answer_key.json"
    key_path.write_text(
        json.dumps({"seed": args.seed, "n_pairs": len(answer_key), "pairs": answer_key}, indent=2),
        encoding="utf-8",
    )

    print(f"Wrote {len(pairs)} blinded pairs -> {csv_path}, {html_path}, {key_path}")


if __name__ == "__main__":
    main()
