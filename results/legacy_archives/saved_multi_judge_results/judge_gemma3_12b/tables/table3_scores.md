<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 66.00 | 45.33 | 68.00 | 81.33 | 82.50 | 68.63 | 64.43 | 72.23 | 30 |
| BM25 RAG (top-5) | 66.33 | 47.50 | 73.33 | 80.83 | 83.17 | 70.23 | 68.03 | 72.30 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 69.83 | 50.83 | 76.67 | 82.33 | 83.50 | 72.63 | 70.57 | 74.50 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 69.00 | 48.17 | 75.50 | 82.33 | 83.17 | 71.63 | 69.93 | 73.13 | 30 |
| HCAD-RAG | 71.00 | 53.17 | 75.33 | 82.00 | 82.83 | 72.87 | 70.73 | 74.43 | 30 |
