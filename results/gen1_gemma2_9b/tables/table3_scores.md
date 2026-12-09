<!-- Rubric scores (0-100), mean of judge consensus; 95% bootstrap CI on overall -->
| system | comprehensiveness | diversity | empowerment | logical | readability | overall_score | overall_ci_low | overall_ci_high | n |
|---|---|---|---|---|---|---|---|---|---|
| Gemma-2-9B-Instruct (Zero-Retrieval / Closed-Book) | 62.83 | 53.00 | 57.83 | 78.33 | 84.00 | 67.20 | 62.07 | 72.17 | 30 |
| BM25 RAG (top-5) | 71.67 | 57.00 | 75.17 | 85.33 | 86.33 | 75.10 | 69.50 | 80.27 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 72.83 | 60.17 | 80.00 | 86.50 | 87.17 | 77.33 | 72.37 | 81.60 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 71.67 | 57.67 | 77.50 | 86.00 | 86.00 | 75.77 | 70.53 | 80.63 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 72.50 | 55.17 | 78.00 | 85.00 | 85.83 | 75.30 | 69.97 | 80.20 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 74.50 | 59.17 | 79.67 | 86.67 | 87.00 | 77.40 | 72.10 | 82.23 | 30 |
| HCAD-RAG | 78.33 | 64.33 | 84.33 | 89.83 | 88.67 | 81.10 | 77.40 | 84.30 | 30 |
| HCAD-RAG w/o Decoupling | 82.00 | 67.50 | 86.17 | 90.67 | 88.83 | 83.03 | 79.37 | 85.97 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 79.17 | 64.00 | 84.00 | 89.50 | 87.83 | 80.90 | 77.03 | 84.23 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 77.83 | 63.67 | 82.33 | 88.67 | 88.50 | 80.20 | 76.70 | 83.40 | 30 |
| HCAD-RAG w/o Decision Gate | 76.17 | 63.17 | 80.67 | 87.33 | 87.00 | 78.87 | 74.27 | 82.97 | 30 |
