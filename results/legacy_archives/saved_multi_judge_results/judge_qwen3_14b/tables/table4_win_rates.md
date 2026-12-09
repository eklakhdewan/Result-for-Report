<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 53.33 | 16.67 | 30.00 | 64.00 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 36.67 | 36.67 | 26.67 | 57.89 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 20.00 | 46.67 | 33.33 | 37.50 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 26.67 | 33.33 | 40.00 | 40.00 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 56.67 | 13.33 | 30.00 | 65.38 |
