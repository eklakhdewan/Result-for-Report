<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 60.17 | 49.50 | 55.67 | 73.67 | 78.33 | 63.47 | 56.83 | 69.90 | 30 |
| BM25 RAG (top-5) | 63.67 | 48.67 | 64.83 | 75.17 | 80.33 | 66.53 | 60.83 | 72.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 69.83 | 53.17 | 71.83 | 81.17 | 83.83 | 71.97 | 67.37 | 76.43 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 66.50 | 48.67 | 68.00 | 79.50 | 81.83 | 68.90 | 63.70 | 73.87 | 30 |
| HCAD-RAG | 76.33 | 59.67 | 79.33 | 86.00 | 86.00 | 77.47 | 73.13 | 81.30 | 30 |
