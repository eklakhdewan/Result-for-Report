# Blinded Clinician Audit Protocol

This directory contains a double-blind side-by-side clinical evaluation packet constructed from the saved `base_paper_checkpoint.jsonl` outputs (`n = 18` stratified pairs: 6 per difficulty tier, balanced across 9 `HCAD-RAG vs. GraphRAG` and 9 `HCAD-RAG vs. Dense RAG` comparisons with seed-42 A/B position randomization and normalized `[Ref N]` citation markers).

## Files
- `blinded_clinician_review.html`: Offline browser grading interface with local autosave and CSV/JSON export.
- `blinded_clinician_review.csv`: Spreadsheet template matching the HTML export schema.
- `prepare_audit_packet.py`: Script that regenerates the blinded forms and sealed `answer_key.json` from any checkpoint JSONL.
- `answer_key.json`: Sealed mapping from `pair_id` to system identity and automated `Qwen3-14B` judge verdicts (do not share with clinicians prior to grading).
- `score_human_audit.py`: Aggregation script computing blinded clinical Accuracy & Safety (1–5), Polarity Safety Pass Rate, Win/Tie/Loss rates, inter-rater Cohen's kappa, and human-vs-LLM agreement.

## Usage
1. Share only `blinded_clinician_review.html` (or `blinded_clinician_review.csv`) with participating clinicians.
2. Collect exported CSV files (e.g., `blinded_audit_MD_01.csv`, `blinded_audit_MD_02.csv`).
3. Score results:
   ```bash
   python score_human_audit.py --reviews blinded_audit_MD_01.csv blinded_audit_MD_02.csv --key answer_key.json --out-json human_audit_summary.json
   ```
