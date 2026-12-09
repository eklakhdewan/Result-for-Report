<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 56.67 | 48.17 | 52.83 | 73.50 | 79.33 | 62.10 | 56.17 | 67.97 | 30 |
| BM25 RAG (top-5) | 66.50 | 50.17 | 69.83 | 78.83 | 81.33 | 69.33 | 63.40 | 74.90 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 70.50 | 52.33 | 72.17 | 81.33 | 83.50 | 71.97 | 66.67 | 76.80 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 67.00 | 50.67 | 70.67 | 79.50 | 82.67 | 70.10 | 64.17 | 75.50 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 65.17 | 47.00 | 68.00 | 79.17 | 82.83 | 68.43 | 63.43 | 73.23 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 72.00 | 53.17 | 77.17 | 85.00 | 86.00 | 74.67 | 70.87 | 78.43 | 30 |
| HCAD-RAG | 76.00 | 57.50 | 77.83 | 86.50 | 87.17 | 77.00 | 73.13 | 80.70 | 30 |
| HCAD-RAG w/o Decoupling | 74.33 | 57.17 | 76.00 | 85.00 | 85.67 | 75.63 | 71.00 | 79.63 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 73.33 | 55.50 | 76.17 | 83.83 | 85.17 | 74.80 | 69.10 | 79.93 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 75.83 | 59.17 | 78.67 | 85.67 | 86.17 | 77.10 | 72.57 | 81.20 | 30 |
| HCAD-RAG w/o Decision Gate | 72.00 | 54.33 | 75.50 | 83.33 | 85.33 | 74.10 | 69.30 | 78.67 | 30 |
