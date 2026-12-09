#!/usr/bin/env python3
"""Generate publication-quality 1000 DPI Matplotlib/Seaborn figures from saved TRIAGE artifacts."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import seaborn as sns
from PIL import Image

COLORS = {
    "cb": "#6E7781",
    "bm25": "#D98200",
    "dense": "#0066A2",
    "hybrid": "#4EA8DE",
    "reranker": "#6A51A3",
    "graphrag": "#7A1F5C",
    "hcad": "#007256",
    "hcad_light": "#8ED1C0",
    "hcad_mid": "#0D9473",
    "alert": "#C44E1A",
    "tie": "#D8DEE4",
    "ink": "#1F2933",
    "muted": "#52606D",
    "grid": "#CBD2D9",
    "abl_dec": "#C44E1A",
    "abl_gs": "#C779A2",
    "abl_gate": "#1F1B6D",
    "abl_aniso": "#8C9335",
}

GEN_DIRS = [
    ("Llama-3.1-8B", "gen0_llama3.1_8b"),
    ("Gemma-2-9B", "gen1_gemma2_9b"),
    ("Mistral-7B-v0.3", "gen2_mistral_7b"),
    ("Granite-3.3-8B", "gen3_granite3.3_8b"),
]

SYSTEM_DISPLAY = [
    ("closed_book", "Granite-3.3-8B (Zero-Retrieval / Closed-Book)", "Closed-Book", COLORS["cb"]),
    ("bm25", "BM25 RAG (top-5)", "BM25", COLORS["bm25"]),
    ("dense", "Dense RAG (S-PubMedBERT, top-5)", "Dense RAG", COLORS["dense"]),
    ("hybrid", "Hybrid BM25+Dense RAG (RRF, top-5)", "Hybrid RRF", COLORS["hybrid"]),
    ("reranker", "Cross-Encoder Rerank RAG (MedCPT, top-5)", "MedCPT-Rerank", COLORS["reranker"]),
    ("graphrag", "GraphRAG (PrimeKG 2-hop + Dense, top-5)", "GraphRAG", COLORS["graphrag"]),
    ("hcad", "HCAD-RAG", "HCAD-RAG", COLORS["hcad"]),
]


def configure_style() -> None:
    """Apply cohesive publication typography and clean axes styling."""
    sns.set_theme(style="white", font="DejaVu Sans")
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10.5,
            "axes.edgecolor": COLORS["ink"],
            "axes.linewidth": 0.9,
            "axes.labelcolor": COLORS["ink"],
            "xtick.color": COLORS["ink"],
            "ytick.color": COLORS["ink"],
            "text.color": COLORS["ink"],
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
        }
    )


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save_png(fig: plt.Figure, out_path: Path, dpi: int) -> None:
    """Save figure as PNG with explicit target DPI metadata."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    with Image.open(out_path) as im:
        im.save(out_path, dpi=(dpi, dpi))


def style_top_right_off(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="both", length=4, width=0.8)


def plot_cross_generator_overall(results_dir: Path, out_dir: Path, dpi: int) -> None:
    rows = load_csv_rows(results_dir / "cross_generator/table_generators_comparison.csv")
    gen_labels = [g[0] for g in GEN_DIRS]
    fig, ax = plt.subplots(figsize=(6.35, 3.65))

    n_sys = len(SYSTEM_DISPLAY)
    bar_w = 0.112
    x = np.arange(len(rows))
    offsets = (np.arange(n_sys) - (n_sys - 1) / 2.0) * bar_w

    for idx, (csv_key, _, short_label, color) in enumerate(SYSTEM_DISPLAY):
        vals = [float(r[csv_key]) for r in rows]
        ax.bar(
            x + offsets[idx],
            vals,
            width=bar_w * 0.94,
            color=color,
            label=short_label,
            zorder=3,
        )
        if csv_key == "hcad":
            for gi, val in enumerate(vals):
                delta = float(rows[gi]["delta_vs_dense"])
                xpos = x[gi] + offsets[idx]
                ax.text(
                    xpos,
                    val + 0.8,
                    f"{val:.1f}",
                    ha="center",
                    va="bottom",
                    fontsize=9.5,
                    fontweight="bold",
                    color=COLORS["hcad"],
                )
                ax.text(
                    xpos - 0.08,
                    val + 3.4,
                    f"+{delta:.2f}\nvs. Dense",
                    ha="center",
                    va="bottom",
                    fontsize=8.0,
                    color=COLORS["hcad"],
                    bbox={
                        "boxstyle": "round,pad=0.22",
                        "fc": "white",
                        "ec": COLORS["hcad"],
                        "lw": 0.75,
                    },
                )

    ax.set_ylim(50, 96)
    ax.set_yticks([50, 60, 70, 80, 90])
    ax.set_xticks(x)
    ax.set_xticklabels(gen_labels, fontsize=10.5)
    ax.set_ylabel("Mean rubric score (0\u2013100; axis starts at 50)")
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)
    style_top_right_off(ax)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.13),
        ncol=7,
        frameon=False,
        fontsize=8.3,
        handlelength=1.1,
        columnspacing=0.9,
    )
    save_png(fig, out_dir / "fig_cross_generator_overall.png", dpi)


def plot_gen3_forest_significance(results_dir: Path, out_dir: Path, dpi: int) -> None:
    gen3 = load_json(results_dir / "gen3_granite3.3_8b/base_paper_benchmark_results.json")
    comps = gen3["statistical_tests"]["comparisons"]

    ordered = [
        ("hcad_vs_closed_book", "vs. Closed-Book", False),
        ("hcad_vs_bm25", "vs. BM25", False),
        ("hcad_vs_dense", "vs. Dense RAG", False),
        ("hcad_vs_reranker", "vs. MedCPT-Rerank", False),
        ("hcad_vs_hybrid", "vs. Hybrid RRF", False),
        ("hcad_vs_graphrag", "vs. GraphRAG", False),
        ("hcad_vs_hcad_no_decoupling", "vs. w/o Decoupling", True),
        ("hcad_vs_hcad_no_gs", "vs. w/o Soft GS", True),
        ("hcad_vs_hcad_no_gate", "vs. w/o Decision Gate", True),
        ("hcad_vs_hcad_no_aniso", "vs. w/o Anisotropy", True),
    ]

    fig, ax = plt.subplots(figsize=(6.35, 3.65))
    y_pos = np.arange(len(ordered))[::-1]

    ax.axhspan(-0.5, 3.5, color="#F3F5F7", zorder=0)
    ax.axhline(3.5, color=COLORS["muted"], linestyle="--", linewidth=1.0, zorder=1)
    ax.axvline(0.0, color=COLORS["ink"], linestyle="--", linewidth=1.2, zorder=1)
    ax.xaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)

    for idx, (key, _, is_ablation) in enumerate(ordered):
        y = y_pos[idx]
        c = comps[key]["consensus"]
        ci = c["paired_difference_ci"]
        mean_d = float(ci["mean_difference"])
        lo = float(ci["ci_low"])
        hi = float(ci["ci_high"])
        dz = float(c["paired_t_test"]["effect_size_dz"])
        p_val = float(c["paired_t_test"]["p_value"] if key == "hcad_vs_hybrid" else c["wilcoxon_signed_rank"]["p_value"])

        color = "#334E68" if is_ablation else COLORS["hcad"]
        marker = "o" if is_ablation else "D"
        mfc = "white" if is_ablation else COLORS["hcad"]

        ax.errorbar(
            mean_d,
            y,
            xerr=[[mean_d - lo], [hi - mean_d]],
            fmt=marker,
            color=color,
            mfc=mfc,
            mec=color,
            markersize=6.2,
            elinewidth=1.7,
            capsize=3.2,
            zorder=4,
        )

        p_str = "<0.001" if p_val < 0.001 else f"= {p_val:.3f}" + (r"$^\dagger$" if key == "hcad_vs_hybrid" else "")
        ci_str = f"+{mean_d:.2f} [{lo:+.2f}, {hi:+.2f}]"
        is_bold = key == "hcad_vs_dense"
        weight = "bold" if is_bold else "normal"
        ax.text(25.2, y, ci_str, va="center", ha="left", fontsize=9.0, fontweight=weight)
        ax.text(39.0, y, p_str, va="center", ha="left", fontsize=9.0, fontweight=weight)
        ax.text(46.0, y, f"{dz:.2f}", va="center", ha="left", fontsize=9.0, fontweight=weight)

    ax.text(23.5, 9.28, "Baselines", ha="right", va="center", fontsize=9.2, style="italic", color=COLORS["muted"])
    ax.text(23.5, 3.15, "Ablations", ha="right", va="center", fontsize=9.2, style="italic", color=COLORS["muted"])
    ax.text(29.8, 10.1, "Mean [95% CI]", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
    ax.text(40.5, 10.1, "p", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
    ax.text(47.0, 10.1, r"$d_z$", ha="center", va="bottom", fontsize=9.5, fontweight="bold")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([row[1] for row in ordered], fontsize=9.5)
    ax.set_xlim(-4.2, 23.8)
    ax.set_ylim(-0.6, 9.8)
    ax.set_xlabel("Paired score difference, HCAD-RAG \u2212 comparator (points)")
    style_top_right_off(ax)
    fig.subplots_adjust(right=0.58)
    save_png(fig, out_dir / "fig_gen3_forest_significance.png", dpi)


def plot_tier_complexity_decay(results_dir: Path, out_dir: Path, dpi: int) -> None:
    gen3 = load_json(results_dir / "gen3_granite3.3_8b/base_paper_benchmark_results.json")
    tier_data = gen3["scoring_by_difficulty_tier"]
    tier_keys = ["1", "2", "3"]
    tier_labels = [
        "Tier 1: single-hop\n(n = 10)",
        "Tier 2: two-stage\n(n = 10)",
        "Tier 3: three-stage nested\n(n = 10)",
    ]

    fig, ax = plt.subplots(figsize=(6.35, 3.65))
    n_sys = len(SYSTEM_DISPLAY)
    bar_w = 0.112
    x = np.arange(len(tier_keys))
    offsets = (np.arange(n_sys) - (n_sys - 1) / 2.0) * bar_w

    hcad_xs: list[float] = []
    hcad_ys: list[float] = []
    for idx, (_, json_key, short_label, color) in enumerate(SYSTEM_DISPLAY):
        vals = [float(tier_data[tk][json_key]) for tk in tier_keys]
        ax.bar(x + offsets[idx], vals, width=bar_w * 0.94, color=color, label=short_label, zorder=3)
        if json_key == "HCAD-RAG":
            hcad_xs = list(x + offsets[idx])
            hcad_ys = vals

    ax.plot(
        hcad_xs,
        hcad_ys,
        color=COLORS["hcad"],
        marker="o",
        mfc="white",
        mec=COLORS["hcad"],
        mew=1.8,
        linewidth=2.0,
        label="HCAD-RAG trend",
        zorder=5,
    )

    dense_key = "Dense RAG (S-PubMedBERT, top-5)"
    for ti, tk in enumerate(tier_keys):
        delta = hcad_ys[ti] - float(tier_data[tk][dense_key])
        ax.text(
            hcad_xs[ti],
            hcad_ys[ti] + 1.0,
            f"{hcad_ys[ti]:.1f}",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color=COLORS["hcad"],
        )
        weight = "bold" if tk == "3" else "normal"
        lw = 1.1 if tk == "3" else 0.7
        ax.text(
            hcad_xs[ti] - (0.04 if tk != "3" else 0.0),
            hcad_ys[ti] + (4.8 if tk != "3" else 4.2),
            f"+{delta:.1f} vs. Dense",
            ha="center",
            va="bottom",
            fontsize=8.2,
            fontweight=weight,
            color=COLORS["hcad"],
            bbox={"boxstyle": "round,pad=0.22", "fc": "white", "ec": COLORS["hcad"], "lw": lw},
        )

    ax.set_ylim(50, 96)
    ax.set_yticks([50, 60, 70, 80, 90])
    ax.set_xticks(x)
    ax.set_xticklabels(tier_labels, fontsize=10.0)
    ax.set_ylabel("Mean rubric score (axis starts at 50)")
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)
    style_top_right_off(ax)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.14),
        ncol=4,
        frameon=False,
        fontsize=8.8,
        columnspacing=1.2,
    )
    save_png(fig, out_dir / "fig_tier_complexity_decay.png", dpi)


def plot_polarity_rank_separation(results_dir: Path, out_dir: Path, dpi: int) -> None:
    rows = defaultdict(lambda: {"gold": [], "opp": [], "err": 0, "n": 0})
    per_query = results_dir / "gen3_granite3.3_8b/polarity_benchmark_per_query.jsonl"
    with per_query.open("r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            arm = r["arm"]
            rows[arm]["n"] += 1
            rows[arm]["err"] += int(bool(r.get("polarity_error")))
            if r.get("rank_gold") is not None:
                rows[arm]["gold"].append(float(r["rank_gold"]))
            if r.get("rank_opposite") is not None:
                rows[arm]["opp"].append(float(r["rank_opposite"]))

    arms = [
        ("bm25", "BM25", COLORS["bm25"], False),
        ("hybrid", "Hybrid RRF", COLORS["hybrid"], False),
        ("dense", "Dense (S-PubMedBERT)", COLORS["dense"], False),
        ("rel_prefix", "Rel-prefixed dense", "#949E32", False),
        ("reranker", "MedCPT-Rerank", COLORS["reranker"], False),
        ("hcad", "HCAD-RAG (text-only)", COLORS["hcad"], True),
        ("hcad_kg", "HCAD-KG (+metadata)", COLORS["hcad_mid"], True),
    ]

    fig, ax = plt.subplots(figsize=(6.35, 3.65))
    y_pos = np.arange(len(arms))[::-1]
    ax.axvspan(0.5, 5.5, color="#FDECE2", zorder=0)
    ax.text(3.0, 6.45, "Top-5 window", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=COLORS["alert"])
    ax.xaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)

    for idx, (arm_key, _, color, is_hcad) in enumerate(arms):
        y = y_pos[idx]
        d = rows[arm_key]
        g_med = float(np.median(d["gold"]))
        o_med = float(np.median(d["opp"]))
        q25, q75 = np.percentile(d["opp"], [25, 75])

        if q75 > q25:
            ax.barh(y, q75 - q25, left=q25, height=0.22, color="#D8DEE4", zorder=2)
        ax.plot([g_med, o_med], [y, y], color="#8E9BAE", linewidth=1.2, zorder=2)
        ax.scatter([g_med], [y], color=COLORS["ink"], s=42, zorder=4)
        ax.scatter([o_med], [y], color=color, marker="D", s=44, zorder=5)
        ax.text(
            o_med,
            y + 0.25,
            f"{int(round(o_med))}",
            ha="center",
            va="bottom",
            fontsize=8.8,
            fontweight="bold",
            color=color,
        )

        err_pct = 100.0 * d["err"] / d["n"]
        err_lbl = f"{err_pct:.1f}% ({d['err']}/{d['n']})"
        ax.text(
            42.8,
            y,
            err_lbl,
            va="center",
            ha="left",
            fontsize=9.2,
            fontweight="bold" if is_hcad else "normal",
            color=color if is_hcad else COLORS["ink"],
        )

    ax.text(42.8, 6.55, "Polarity error", ha="left", va="bottom", fontsize=9.5, fontweight="bold")
    legend_handles = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS["ink"], markersize=6.5, label="Gold target (median rank)"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor="#8E9BAE", markersize=6.5, label="Opposite-polarity distractor (median rank)"),
        mpatches.Patch(color="#D8DEE4", label="Distractor IQR"),
    ]
    ax.legend(handles=legend_handles, loc="center", bbox_to_anchor=(0.54, 0.57), frameon=False, fontsize=8.8)

    ax.set_yticks(y_pos)
    ax.set_yticklabels([a[1] for a in arms], fontsize=9.5)
    ax.set_xticks([1, 5, 10, 15, 20, 25, 30, 35, 40])
    ax.set_xlim(0, 41.0)
    ax.set_ylim(-0.6, 6.7)
    ax.set_xlabel("Rank position in the 70-statement corpus (1 = top retrieved)")
    style_top_right_off(ax)
    fig.subplots_adjust(right=0.80)
    save_png(fig, out_dir / "fig_polarity_rank_separation.png", dpi)


def plot_ablations_deviation_lollipop(results_dir: Path, out_dir: Path, dpi: int) -> None:
    rows = load_csv_rows(results_dir / "cross_generator/table_generators_comparison.csv")
    gen_labels = [g[0] for g in GEN_DIRS]
    ablations = [
        ("hcad_no_decoupling", "w/o Decoupling", COLORS["abl_dec"], "o"),
        ("hcad_no_gs", "w/o Soft GS", COLORS["abl_gs"], "s"),
        ("hcad_no_gate", "w/o Decision Gate", COLORS["abl_gate"], "^"),
        ("hcad_no_aniso", "w/o Anisotropy", COLORS["abl_aniso"], "D"),
    ]

    fig, ax = plt.subplots(figsize=(6.35, 3.65))
    x = np.arange(len(rows))
    offsets = [-0.27, -0.09, 0.09, 0.27]
    ax.axhline(0.0, color=COLORS["ink"], linewidth=1.2, zorder=2)
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)

    for gi, r in enumerate(rows):
        hcad_val = float(r["hcad"])
        for ai, (col, _, color, marker) in enumerate(ablations):
            shift = float(r[col]) - hcad_val
            xp = x[gi] + offsets[ai]
            is_noop = col == "hcad_no_aniso" and gi < 3
            ax.plot([xp, xp], [0.0, shift], color=color, linewidth=1.8, zorder=3)
            ax.scatter(
                [xp],
                [shift],
                marker=marker,
                s=46,
                facecolors="white" if is_noop else color,
                edgecolors=color,
                linewidths=1.4,
                zorder=4,
            )
            va = "bottom" if shift >= 0 else "top"
            pad = 0.25 if shift >= 0 else -0.25
            ax.text(xp, shift + pad, f"{shift:+.2f}", ha="center", va=va, fontsize=8.3, fontweight="bold", color=color)

    ax.annotate(
        "Active on Granite-3.3-8B:\n19/30 context pools altered",
        xy=(x[3] + offsets[3], -0.47),
        xytext=(x[3] + 0.02, 1.55),
        ha="center",
        fontsize=8.3,
        color=COLORS["abl_aniso"],
        arrowprops={"arrowstyle": "-", "color": COLORS["abl_aniso"], "lw": 0.9},
    )

    handles = [
        plt.Line2D([0], [0], color=color, marker=marker, markersize=6.5, label=label)
        for _, label, color, marker in ablations
    ]
    handles.append(
        plt.Line2D(
            [0],
            [0],
            color="w",
            marker="D",
            markerfacecolor="white",
            markeredgecolor=COLORS["abl_aniso"],
            markeredgewidth=1.4,
            markersize=6.5,
            label="no-op on Gen0\u2013Gen2",
        )
    )
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=5, frameon=False, fontsize=8.4)
    ax.set_xticks(x)
    ax.set_xticklabels(gen_labels, fontsize=10.2)
    ax.set_ylim(-6.0, 5.5)
    ax.set_yticks([-6, -4, -2, 0, 2, 4])
    ax.set_ylabel("Score shift vs. full HCAD-RAG (points)")
    style_top_right_off(ax)
    save_png(fig, out_dir / "fig_ablations_deviation_lollipop.png", dpi)


def plot_dimension_heatmap(results_dir: Path, out_dir: Path, dpi: int) -> None:
    dims = ["comprehensiveness", "diversity", "empowerment", "logical", "readability"]
    dim_labels = ["Comprehensiveness", "Diversity", "Empowerment", "Logical", "Readability"]
    hcad_key = "HCAD-RAG"
    dense_prefix = "Dense RAG"
    graph_prefix = "GraphRAG"

    scores = np.zeros((len(GEN_DIRS), len(dims)))
    annots = []
    for gi, (_, gdir) in enumerate(GEN_DIRS):
        sb = load_json(results_dir / gdir / "base_paper_benchmark_results.json")["scoring_based_assessment"]
        d_key = next(k for k in sb if k.startswith(dense_prefix))
        g_key = next(k for k in sb if k.startswith(graph_prefix))
        row_ann = []
        for di, dname in enumerate(dims):
            hv = float(sb[hcad_key][dname])
            dd = hv - float(sb[d_key][dname])
            dg = hv - float(sb[g_key][dname])
            scores[gi, di] = hv
            row_ann.append(f"{hv:.2f}\n({dd:+.1f} / {dg:+.1f})")
        annots.append(row_ann)

    fig, ax = plt.subplots(figsize=(6.35, 3.35))
    sns.heatmap(
        scores,
        annot=np.array(annots),
        fmt="",
        cmap=sns.light_palette(COLORS["hcad"], as_cmap=True),
        linewidths=1.4,
        linecolor="white",
        cbar_kws={"label": "HCAD-RAG mean score"},
        xticklabels=dim_labels,
        yticklabels=[g[0] for g in GEN_DIRS],
        ax=ax,
    )
    ax.set_title("Cell: HCAD-RAG score (+gain vs. Dense / +gain vs. GraphRAG); HCAD-RAG leads both baselines in 20/20 cells", fontsize=9.0, pad=10)
    ax.tick_params(axis="x", rotation=0, labelsize=9.2)
    ax.tick_params(axis="y", rotation=0, labelsize=9.5)
    save_png(fig, out_dir / "fig_dimension_heatmap.png", dpi)


def plot_pairwise_win_loss_diverging(results_dir: Path, out_dir: Path, dpi: int) -> None:
    gen3 = load_json(results_dir / "gen3_granite3.3_8b/base_paper_benchmark_results.json")
    sel = gen3["selection_based_assessment"]

    rows = [
        ("hcad_vs_closed_book", "HCAD vs. Closed-Book", False),
        ("hcad_vs_reranker", "HCAD vs. MedCPT-Rerank", False),
        ("hcad_vs_bm25", "HCAD vs. BM25", False),
        ("hcad_vs_dense", "HCAD vs. Dense RAG", False),
        ("hcad_vs_hcad_no_decoupling", "HCAD vs. w/o Decoupling", False),
        ("hcad_vs_hcad_no_aniso", "HCAD vs. w/o Anisotropy", False),
        ("hcad_vs_graphrag", "HCAD vs. GraphRAG", False),
        ("hcad_vs_hybrid", "HCAD vs. Hybrid RRF", False),
        ("hcad_vs_hcad_no_gs", "HCAD vs. w/o Soft GS", False),
        ("dense_vs_closed_book", "Dense vs. Closed-Book", True),
        ("hcad_vs_hcad_no_gate", "HCAD vs. w/o Decision Gate", False),
    ]

    fig, ax = plt.subplots(figsize=(6.35, 4.15))
    y_pos = np.arange(len(rows))[::-1]
    ax.axvline(0.0, color=COLORS["ink"], linestyle=":", linewidth=1.0, zorder=4)
    ax.xaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)

    for idx, (key, _, is_dense_row) in enumerate(rows):
        y = y_pos[idx]
        ov = sel[key]["overall"]
        wp = float(ov["win_pct"])
        tp = float(ov["tie_pct"])
        lp = float(ov["loss_pct"])
        w_n = float(ov["wins"])
        l_n = float(ov["losses"])
        dec = 100.0 * w_n / (w_n + l_n) if (w_n + l_n) > 0 else 50.0

        left_col = COLORS["dense"] if is_dense_row else COLORS["hcad"]
        ax.barh(y, tp, left=-tp / 2.0, height=0.62, color=COLORS["tie"], zorder=2)
        ax.barh(y, wp, left=-(tp / 2.0 + wp), height=0.62, color=left_col, zorder=2)
        ax.barh(y, lp, left=tp / 2.0, height=0.62, color=COLORS["alert"], zorder=2)

        ax.text(-(tp / 2.0 + wp / 2.0), y, f"{wp:.0f}%", va="center", ha="center", color="white", fontsize=8.5, fontweight="bold")
        ax.text(0.0, y, f"{tp:.0f}%", va="center", ha="center", color=COLORS["ink"], fontsize=8.5, fontweight="bold")
        ax.text(tp / 2.0 + lp / 2.0, y, f"{lp:.0f}%", va="center", ha="center", color="white", fontsize=8.5, fontweight="bold")
        ax.text(
            90.0,
            y,
            f"{dec:.1f}",
            va="center",
            ha="center",
            fontsize=9.2,
            fontweight="bold",
            color=COLORS["hcad"] if dec >= 55.0 else COLORS["muted"],
        )

    ax.text(90.0, 10.65, "Decisive\nwin %", va="bottom", ha="center", fontsize=9.2, fontweight="bold")
    handles = [
        mpatches.Patch(color=COLORS["hcad"], label="HCAD-RAG wins"),
        mpatches.Patch(color=COLORS["dense"], label="Dense wins (row 10)"),
        mpatches.Patch(color=COLORS["tie"], label="Tie"),
        mpatches.Patch(color=COLORS["alert"], label="Comparator wins"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=4, frameon=False, fontsize=8.6)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([r[1] for r in rows], fontsize=9.2)
    ax.set_xlim(-78, 78)
    ax.set_xticks([-60, -40, -20, 0, 20, 40, 60])
    ax.set_xticklabels(["60", "40", "20", "0", "20", "40", "60"])
    ax.set_xlabel("System A wins (left)  |  ties (centre)  |  comparator wins (right), % of AB+BA verdicts")
    style_top_right_off(ax)
    fig.subplots_adjust(right=0.84)
    save_png(fig, out_dir / "fig_pairwise_win_loss_diverging.png", dpi)


def plot_criteria_heatmap(results_dir: Path, out_dir: Path, dpi: int) -> None:
    gen3 = load_json(results_dir / "gen3_granite3.3_8b/base_paper_benchmark_results.json")
    sel = gen3["selection_based_assessment"]
    criteria = ["comprehensiveness", "empowerment", "accuracy", "relevance", "coherence", "clarity", "logical", "flexibility"]
    crit_labels = ["Comprehensiveness", "Empowerment", "Accuracy", "Relevance", "Coherence", "Clarity", "Logical", "Flexibility"]
    rows = [
        ("hcad_vs_closed_book", "HCAD vs. Closed-Book"),
        ("hcad_vs_reranker", "HCAD vs. MedCPT-Rerank"),
        ("hcad_vs_bm25", "HCAD vs. BM25"),
        ("hcad_vs_dense", "HCAD vs. Dense RAG"),
        ("hcad_vs_hcad_no_decoupling", "HCAD vs. w/o Decoupling"),
        ("hcad_vs_hcad_no_aniso", "HCAD vs. w/o Anisotropy"),
        ("hcad_vs_graphrag", "HCAD vs. GraphRAG"),
        ("hcad_vs_hybrid", "HCAD vs. Hybrid RRF"),
        ("hcad_vs_hcad_no_gs", "HCAD vs. w/o Soft GS"),
        ("dense_vs_closed_book", "Dense vs. Closed-Book"),
        ("hcad_vs_hcad_no_gate", "HCAD vs. w/o Decision Gate"),
    ]

    mat = np.zeros((len(rows), len(criteria)))
    annots = []
    for ri, (key, _) in enumerate(rows):
        cdict = sel[key]["criteria"]
        row_ann = []
        for ci, crit in enumerate(criteria):
            st = cdict[crit]
            net = float(st["win_pct"]) - float(st["loss_pct"])
            mat[ri, ci] = net
            sign = "+" if round(net) > 0 else ""
            row_ann.append(f"{sign}{round(net):.0f}\n{int(st['wins'])}/{int(st['losses'])}")
        annots.append(row_ann)

    cmap = sns.diverging_palette(25, 165, s=85, l=42, center="light", as_cmap=True)
    fig, ax = plt.subplots(figsize=(6.35, 4.45))
    sns.heatmap(
        mat,
        annot=np.array(annots),
        fmt="",
        cmap=cmap,
        center=0.0,
        vmin=-60,
        vmax=60,
        linewidths=1.1,
        linecolor="white",
        cbar_kws={"label": "Net win % (Win% \u2212 Loss%)", "shrink": 0.85},
        xticklabels=crit_labels,
        yticklabels=[r[1] for r in rows],
        ax=ax,
    )
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", rotation=32, labelsize=8.8)
    ax.tick_params(axis="y", rotation=0, labelsize=8.8)
    ax.set_xlabel("Cell: net win % (top) and raw wins/losses out of 30 (bottom)", fontsize=9.0, labelpad=8)
    save_png(fig, out_dir / "fig_criteria_heatmap.png", dpi)


def plot_medhallu_grounded_drop(results_dir: Path, out_dir: Path, dpi: int) -> None:
    hdir = results_dir / "gen3_granite3.3_8b/hallucination"
    dense = load_json(hdir / "medhallu_dense_rag_s-pubmedbert_top-5.json")
    hcad = load_json(hdir / "medhallu_hcad-rag.json")
    tiers = [("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard"), ("overall", "Overall")]

    fig, ax = plt.subplots(figsize=(6.35, 3.65))
    x = np.arange(len(tiers))
    bar_w = 0.34
    d_vals = [100.0 * float(dense[k]["grounded_hallucination_rate"]) for k, _ in tiers]
    h_vals = [100.0 * float(hcad[k]["grounded_hallucination_rate"]) for k, _ in tiers]

    ax.bar(x - bar_w / 2.0, d_vals, width=bar_w * 0.94, color=COLORS["dense"], label="Dense RAG", zorder=3)
    ax.bar(x + bar_w / 2.0, h_vals, width=bar_w * 0.94, color=COLORS["hcad"], label="HCAD-RAG", zorder=3)

    for ti, (tkey, _) in enumerate(tiers):
        ds = dense[tkey]
        hs = hcad[tkey]
        ax.text(
            x[ti] - bar_w / 2.0,
            d_vals[ti] + 1.8,
            f"{d_vals[ti]:.1f}%\n({ds['n_grounded_hallucinated']}/{ds['n_grounded_answered']})",
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
            color=COLORS["dense"],
        )
        ax.text(
            x[ti] + bar_w / 2.0,
            h_vals[ti] + 1.8,
            f"{h_vals[ti]:.1f}%\n({hs['n_grounded_hallucinated']}/{hs['n_grounded_answered']})",
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
            color=COLORS["hcad"],
        )
        diff = h_vals[ti] - d_vals[ti]
        top_y = max(d_vals[ti], h_vals[ti]) + 17.5
        ax.text(
            x[ti],
            top_y,
            f"{diff:+.1f} pp".replace("-", "\u2212"),
            ha="center",
            va="center",
            fontsize=8.8,
            fontweight="bold",
            color="white",
            bbox={"boxstyle": "round,pad=0.32", "fc": COLORS["hcad"], "ec": "none"},
        )

    ax.set_xticks(x)
    ax.set_xticklabels([t[1] for t in tiers], fontsize=10.2)
    ax.set_ylim(0, 134)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_ylabel("Grounded hallucination rate, non-abstaining answers (%)")
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)
    style_top_right_off(ax)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=2, frameon=False, fontsize=9.8)
    save_png(fig, out_dir / "fig_medhallu_grounded_drop.png", dpi)


def plot_latency_profile_horizontal(results_dir: Path, out_dir: Path, dpi: int) -> None:
    lb = load_json(results_dir / "gen3_granite3.3_8b/latency_breakdown.json")["latency_breakdown"]
    rows = [
        ("Granite-3.3-8B (Zero-Retrieval / Closed-Book)", "Closed-Book", COLORS["cb"]),
        ("BM25 RAG (top-5)", "BM25", COLORS["bm25"]),
        ("Dense RAG (S-PubMedBERT, top-5)", "Dense RAG", COLORS["dense"]),
        ("Hybrid BM25+Dense RAG (RRF, top-5)", "Hybrid RRF", COLORS["hybrid"]),
        ("Cross-Encoder Rerank RAG (MedCPT, top-5)", "MedCPT-Rerank", COLORS["reranker"]),
        ("GraphRAG (PrimeKG 2-hop + Dense, top-5)", "GraphRAG", COLORS["graphrag"]),
        ("HCAD-RAG", "HCAD-RAG", COLORS["hcad"]),
    ]

    fig, ax = plt.subplots(figsize=(6.35, 3.35))
    y_pos = np.arange(len(rows))[::-1]
    ax.xaxis.grid(True, linestyle="--", alpha=0.55, color=COLORS["grid"], zorder=0)

    for idx, (json_key, _, color) in enumerate(rows):
        y = y_pos[idx]
        entry = lb[json_key]
        t_ret = float(entry["retrieval_seconds_per_question"]["mean"])
        t_gen = float(entry["generation_seconds"]["mean"])
        share = 100.0 * t_ret / (t_ret + t_gen) if (t_ret + t_gen) > 0 else 0.0

        if json_key == "HCAD-RAG":
            st = entry["retrieval_stage_seconds"]
            s2 = float(st["candidate_pool"]["mean"])
            s4 = float(st["scoring_and_filter"]["mean"])
            s_other = float(st["query_understanding"]["mean"]) + float(st["semantic_decoupling"]["mean"]) + float(st["decision_gate"]["mean"])
            ax.barh(y, s2, left=0.0, height=0.56, color="#005B45", edgecolor="white", linewidth=0.7, zorder=3)
            ax.barh(y, s4, left=s2, height=0.56, color=COLORS["hcad_mid"], edgecolor="white", linewidth=0.7, zorder=3)
            ax.barh(y, s_other, left=s2 + s4, height=0.56, color=COLORS["hcad_light"], edgecolor="white", linewidth=0.7, zorder=3)
            ax.text(s2 / 2.0, y, f"Stage 2 pool  {round(s2 * 1000)} ms", va="center", ha="center", color="white", fontsize=8.5, fontweight="bold")
            ax.text(s2 + s4 / 2.0, y, f"{round(s4 * 1000)} ms", va="center", ha="center", color="white", fontsize=8.3, fontweight="bold")
            ax.text(t_ret + 0.02, y, f"{t_ret:.3f} s", va="center", ha="left", color=COLORS["hcad"], fontsize=9.2, fontweight="bold")
        else:
            ax.barh(y, t_ret, left=0.0, height=0.56, color=color, zorder=3)
            ax.text(t_ret + 0.02, y, f"{t_ret:.3f} s", va="center", ha="left", color=COLORS["ink"], fontsize=9.2)

        weight = "bold" if json_key == "HCAD-RAG" else "normal"
        ax.text(1.36, y, f"{t_gen:.1f} s  |  {share:.1f}%", va="center", ha="left", fontsize=9.2, fontweight=weight)

    h_st = lb["HCAD-RAG"]["retrieval_stage_seconds"]
    s2_ms = round(float(h_st["candidate_pool"]["mean"]) * 1000)
    s4_ms = round(float(h_st["scoring_and_filter"]["mean"]) * 1000)
    s135_ms = round(
        (float(h_st["query_understanding"]["mean"]) + float(h_st["semantic_decoupling"]["mean"]) + float(h_st["decision_gate"]["mean"])) * 1000
    )
    legend_handles = [
        mpatches.Patch(color="#005B45", label=f"Stage 2 pool ({s2_ms} ms)"),
        mpatches.Patch(color=COLORS["hcad_mid"], label=f"Stage 4 scoring ({s4_ms} ms)"),
        mpatches.Patch(color=COLORS["hcad_light"], label=f"Stages 1+3+5 ({s135_ms} ms)"),
    ]
    ax.legend(handles=legend_handles, loc="upper center", bbox_to_anchor=(0.72, 0.96), frameon=False, fontsize=8.6)
    ax.text(1.36, 6.45, "LLM generation  |  retrieval share", ha="left", va="bottom", fontsize=9.2, fontweight="bold")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([r[1] for r in rows], fontsize=9.5)
    ax.set_xlim(0.0, 1.32)
    ax.set_xticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax.set_xlabel("Warm retrieval-only wall-clock per question (s; n = 30, 3 timed runs)")
    style_top_right_off(ax)
    fig.subplots_adjust(right=0.69)
    save_png(fig, out_dir / "fig_latency_profile_horizontal.png", dpi)


def main() -> None:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=default_root / "results")
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "figures")
    parser.add_argument("--dpi", type=int, default=1000)
    args = parser.parse_args()

    configure_style()
    plot_cross_generator_overall(args.results_dir, args.out_dir, args.dpi)
    plot_gen3_forest_significance(args.results_dir, args.out_dir, args.dpi)
    plot_tier_complexity_decay(args.results_dir, args.out_dir, args.dpi)
    plot_polarity_rank_separation(args.results_dir, args.out_dir, args.dpi)
    plot_ablations_deviation_lollipop(args.results_dir, args.out_dir, args.dpi)
    plot_dimension_heatmap(args.results_dir, args.out_dir, args.dpi)
    plot_pairwise_win_loss_diverging(args.results_dir, args.out_dir, args.dpi)
    plot_criteria_heatmap(args.results_dir, args.out_dir, args.dpi)
    plot_medhallu_grounded_drop(args.results_dir, args.out_dir, args.dpi)
    plot_latency_profile_horizontal(args.results_dir, args.out_dir, args.dpi)


if __name__ == "__main__":
    main()
