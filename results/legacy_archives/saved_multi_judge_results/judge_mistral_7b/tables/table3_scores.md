<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 80.33 | 74.67 | 83.33 | 90.17 | 89.00 | 83.50 | 82.87 | 84.17 | 30 |
| BM25 RAG (top-5) | 80.00 | 71.67 | 86.17 | 90.00 | 88.83 | 83.33 | 82.60 | 84.03 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 80.00 | 72.67 | 88.33 | 89.67 | 88.83 | 83.90 | 83.07 | 84.67 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 80.67 | 72.00 | 88.50 | 90.33 | 89.67 | 84.23 | 83.30 | 85.33 | 30 |
| HCAD-RAG | 80.67 | 72.67 | 88.00 | 89.83 | 88.50 | 83.93 | 82.90 | 84.90 | 30 |
