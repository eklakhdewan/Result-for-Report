<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Mistral-7B-Instruct-v0.3 (Zero-Retrieval / Closed-Book) | 30 | 56.67 | 30.00 | 13.33 | 80.95 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 46.67 | 36.67 | 16.67 | 73.68 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 36.67 | 43.33 | 20.00 | 64.71 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 40.00 | 30.00 | 30.00 | 57.14 |
| hcad_vs_reranker | HCAD-RAG | Cross-Encoder Rerank RAG (MedCPT, top-5) | 30 | 43.33 | 36.67 | 20.00 | 68.42 |
| hcad_vs_graphrag | HCAD-RAG | GraphRAG (PrimeKG 2-hop + Dense, top-5) | 30 | 40.00 | 40.00 | 20.00 | 66.67 |
| hcad_vs_hcad_no_decoupling | HCAD-RAG | HCAD-RAG w/o Decoupling | 30 | 30.00 | 33.33 | 36.67 | 45.00 |
| hcad_vs_hcad_no_gs | HCAD-RAG | HCAD-RAG w/o Soft Gram-Schmidt | 30 | 26.67 | 43.33 | 30.00 | 47.06 |
| hcad_vs_hcad_no_gate | HCAD-RAG | HCAD-RAG w/o Decision Gate | 30 | 46.67 | 36.67 | 16.67 | 73.68 |
| hcad_vs_hcad_no_aniso | HCAD-RAG | HCAD-RAG w/o Anisotropic Weighting | 30 | 30.00 | 43.33 | 26.67 | 52.94 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Mistral-7B-Instruct-v0.3 (Zero-Retrieval / Closed-Book) | 30 | 50.00 | 16.67 | 33.33 | 60.00 |
