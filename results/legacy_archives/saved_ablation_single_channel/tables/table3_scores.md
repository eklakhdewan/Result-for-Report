<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 61.00 | 50.50 | 56.67 | 74.83 | 79.17 | 64.43 | 57.50 | 70.90 | 30 |
| BM25 RAG (top-5) | 70.50 | 53.83 | 71.17 | 81.50 | 83.83 | 72.17 | 67.13 | 76.93 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 71.50 | 56.17 | 74.67 | 83.83 | 86.17 | 74.47 | 69.63 | 78.70 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 73.67 | 53.17 | 74.50 | 83.83 | 85.67 | 74.17 | 69.77 | 78.30 | 30 |
| HCAD-RAG | 73.83 | 55.33 | 75.83 | 84.00 | 84.00 | 74.60 | 68.67 | 79.50 | 30 |
