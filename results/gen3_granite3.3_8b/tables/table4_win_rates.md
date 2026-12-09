<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Granite-3.3-8B (Zero-Retrieval / Closed-Book) | 30 | 63.33 | 23.33 | 13.33 | 82.61 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 46.67 | 40.00 | 13.33 | 77.78 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 36.67 | 50.00 | 13.33 | 73.33 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 20.00 | 66.67 | 13.33 | 60.00 |
| hcad_vs_reranker | HCAD-RAG | Cross-Encoder Rerank RAG (MedCPT, top-5) | 30 | 40.00 | 50.00 | 10.00 | 80.00 |
| hcad_vs_graphrag | HCAD-RAG | GraphRAG (PrimeKG 2-hop + Dense, top-5) | 30 | 36.67 | 43.33 | 20.00 | 64.71 |
| hcad_vs_hcad_no_decoupling | HCAD-RAG | HCAD-RAG w/o Decoupling | 30 | 26.67 | 60.00 | 13.33 | 66.67 |
| hcad_vs_hcad_no_gs | HCAD-RAG | HCAD-RAG w/o Soft Gram-Schmidt | 30 | 33.33 | 40.00 | 26.67 | 55.56 |
| hcad_vs_hcad_no_gate | HCAD-RAG | HCAD-RAG w/o Decision Gate | 30 | 23.33 | 46.67 | 30.00 | 43.75 |
| hcad_vs_hcad_no_aniso | HCAD-RAG | HCAD-RAG w/o Anisotropic Weighting | 30 | 33.33 | 50.00 | 16.67 | 66.67 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Granite-3.3-8B (Zero-Retrieval / Closed-Book) | 30 | 36.67 | 30.00 | 33.33 | 52.38 |
