<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 78.17 | 69.00 | 70.00 | 85.50 | 85.00 | 77.53 | 73.07 | 80.73 | 30 |
| BM25 RAG (top-5) | 78.83 | 67.00 | 78.50 | 85.67 | 85.50 | 79.10 | 75.63 | 81.90 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 80.33 | 69.17 | 80.33 | 85.17 | 85.83 | 80.17 | 76.30 | 82.90 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 79.17 | 66.33 | 78.50 | 84.67 | 85.00 | 78.73 | 74.17 | 81.93 | 30 |
| HCAD-RAG | 78.33 | 67.83 | 78.00 | 83.83 | 85.67 | 78.73 | 74.10 | 81.97 | 30 |
