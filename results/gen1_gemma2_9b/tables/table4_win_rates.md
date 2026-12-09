<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Gemma-2-9B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 76.67 | 16.67 | 6.67 | 92.00 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 43.33 | 40.00 | 16.67 | 72.22 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 40.00 | 36.67 | 23.33 | 63.16 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 36.67 | 36.67 | 26.67 | 57.89 |
| hcad_vs_reranker | HCAD-RAG | Cross-Encoder Rerank RAG (MedCPT, top-5) | 30 | 46.67 | 33.33 | 20.00 | 70.00 |
| hcad_vs_graphrag | HCAD-RAG | GraphRAG (PrimeKG 2-hop + Dense, top-5) | 30 | 43.33 | 36.67 | 20.00 | 68.42 |
| hcad_vs_hcad_no_decoupling | HCAD-RAG | HCAD-RAG w/o Decoupling | 30 | 20.00 | 46.67 | 33.33 | 37.50 |
| hcad_vs_hcad_no_gs | HCAD-RAG | HCAD-RAG w/o Soft Gram-Schmidt | 30 | 23.33 | 46.67 | 30.00 | 43.75 |
| hcad_vs_hcad_no_gate | HCAD-RAG | HCAD-RAG w/o Decision Gate | 30 | 26.67 | 50.00 | 23.33 | 53.33 |
| hcad_vs_hcad_no_aniso | HCAD-RAG | HCAD-RAG w/o Anisotropic Weighting | 30 | 30.00 | 50.00 | 20.00 | 60.00 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Gemma-2-9B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 50.00 | 43.33 | 6.67 | 88.24 |
