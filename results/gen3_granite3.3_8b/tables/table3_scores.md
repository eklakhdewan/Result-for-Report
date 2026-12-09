<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Granite-3.3-8B (Zero-Retrieval / Closed-Book) | 64.17 | 53.00 | 59.67 | 77.50 | 80.33 | 66.93 | 60.93 | 72.83 | 30 |
| BM25 RAG (top-5) | 72.83 | 58.83 | 75.00 | 83.83 | 83.67 | 74.83 | 69.43 | 79.67 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 73.17 | 58.50 | 76.50 | 83.83 | 84.17 | 75.23 | 70.40 | 79.40 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 75.17 | 60.00 | 77.67 | 84.00 | 84.17 | 76.20 | 69.83 | 81.73 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 72.67 | 57.50 | 78.33 | 84.67 | 84.17 | 75.47 | 70.40 | 80.07 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 76.17 | 61.17 | 80.50 | 86.50 | 86.67 | 78.20 | 74.50 | 81.50 | 30 |
| HCAD-RAG | 82.83 | 68.83 | 85.00 | 90.33 | 87.00 | 82.80 | 79.70 | 85.30 | 30 |
| HCAD-RAG w/o Decoupling | 81.50 | 66.67 | 84.83 | 89.50 | 86.50 | 81.80 | 77.67 | 85.07 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 79.33 | 66.50 | 82.83 | 88.00 | 86.17 | 80.57 | 76.73 | 84.03 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 82.67 | 66.67 | 84.33 | 90.67 | 87.33 | 82.33 | 79.87 | 84.50 | 30 |
| HCAD-RAG w/o Decision Gate | 81.83 | 67.17 | 83.50 | 89.67 | 87.17 | 81.87 | 78.63 | 84.63 | 30 |
