<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (Zero-Retrieval / Closed-Book) | 61.50 | 54.17 | 57.17 | 77.00 | 81.67 | 66.30 | 60.67 | 71.77 | 30 |
| BM25 RAG (top-5) | 69.17 | 56.67 | 73.00 | 82.00 | 82.83 | 72.73 | 68.13 | 77.10 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 70.00 | 56.00 | 73.33 | 81.17 | 82.33 | 72.57 | 66.93 | 77.83 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 73.33 | 59.00 | 77.33 | 84.67 | 85.00 | 75.87 | 70.70 | 80.37 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 70.00 | 55.33 | 74.33 | 82.33 | 83.67 | 73.13 | 68.03 | 77.90 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 72.67 | 58.00 | 77.17 | 84.67 | 84.17 | 75.33 | 69.73 | 80.30 | 30 |
| HCAD-RAG | 79.50 | 63.17 | 81.83 | 88.33 | 86.17 | 79.80 | 76.90 | 82.43 | 30 |
| HCAD-RAG w/o Decoupling | 79.17 | 65.00 | 79.67 | 87.17 | 85.83 | 79.37 | 75.57 | 82.60 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 78.83 | 62.67 | 78.83 | 86.33 | 85.50 | 78.43 | 74.80 | 81.63 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 80.83 | 65.33 | 80.83 | 87.67 | 86.17 | 80.17 | 77.00 | 83.00 | 30 |
| HCAD-RAG w/o Decision Gate | 72.50 | 58.67 | 75.33 | 83.50 | 83.83 | 74.77 | 70.67 | 78.47 | 30 |
