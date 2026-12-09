# TRIAGE Benchmark Results (`Gen0`–`Gen3` Complete)

Authoritative, deduplicated archive of all four `evidence-v4` generator evaluations (`n = 30` held-out test questions, 11 arms, fixed `Qwen3-14B` judge), 4-generator summary tables, and isolated historical archives.

> **Note on protocol versions:** `Gen0`–`Gen2` used `Protocol v1` (`T = 0.1`, inactive coordinate-level `w/o Aniso` toggle, raw `MedHallu v1` flags, and uncalibrated `PubMedQA` prompting). `Gen3` (`Granite-3.3-8B`) introduced `Protocol v2` (`T = 0.0`, active uniform `(1/3,1/3,1/3)` channel-anisotropy ablation changing `19/30` context pools, abstention-aware `MedHallu v2`, and balanced `PubMedQA` prompting).

## Folder Layout

- `cross_generator/` — Final 4-generator comparison tables (`table_generators_comparison.{csv,md}`, `generators_comparison.json`) and legacy multi-panel comparison plots (`multi_generator_{overall,dimensions,ablations,external}.{png,pdf}`).
- `gen0_llama3.1_8b/` — Complete `Llama-3.1-8B-Instruct` (`q4_K_M`) 11-arm run (`30/30`), polarity, `NevIR`, `ExcluIR`, `MIRAGE`, and `MedHallu` outputs.
- `gen1_gemma2_9b/` — Complete `Gemma-2-9B-Instruct` (`q4_K_M`) 11-arm run (`30/30`) + external suites.
- `gen2_mistral_7b/` — Complete `Mistral-7B-Instruct-v0.3` (`q4_K_M`) 11-arm run (`30/30`) + external suites.
- `gen3_granite3.3_8b/` — Complete `Granite-3.3-8B` (`Protocol v2`) 11-arm run (`30/30`), unconfounded latency breakdown (`latency_breakdown.json`), per-query polarity ranks (`polarity_benchmark_per_query.jsonl`), dev-pool ablations, and `MedHallu v2` files.
- `legacy_archives/` — Historical pre-11-arm / 4-judge / single-channel studies and `Reviewer_remarks.pdf`, kept isolated from current manuscript figures and tables.
- *(Runtime ChromaDB/PrimeKG corpus artifacts are stored separately outside this evaluation bundle due to size.)*

## 4-Generator Summary (`n = 30`, `Qwen3-14B` judge)

| Generator | Closed-Book | BM25 | Dense | Hybrid | MedCPT | GraphRAG | **HCAD-RAG** | w/o Gate | w/o GS | w/o Decoupling | w/o Aniso | MIRAGE HCAD | Polarity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Llama-3.1-8B (`Gen0`, `v1`) | 62.10 | 69.33 | 71.97 | 70.10 | 68.43 | 74.67 | **77.00** | 74.10 | 74.80 | 75.63 | 77.10 | 0.483 | 1.000 |
| Gemma-2-9B (`Gen1`, `v1`) | 67.20 | 75.10 | 77.33 | 75.77 | 75.30 | 77.40 | **81.10** | 78.87 | 80.90 | 83.03 | 80.20 | 0.483 | 1.000 |
| Mistral-7B-v0.3 (`Gen2`, `v1`) | 66.30 | 72.73 | 72.57 | 75.87 | 73.13 | 75.33 | **79.80** | 74.77 | 78.43 | 79.37 | 80.17 | 0.500 | 1.000 |
| Granite-3.3-8B (`Gen3`, `v2`) | 66.93 | 74.83 | 75.23 | 76.20 | 75.47 | 78.20 | **82.80** | 81.87 | 80.57 | 81.80 | 82.33 | 0.567 | 1.000 |
