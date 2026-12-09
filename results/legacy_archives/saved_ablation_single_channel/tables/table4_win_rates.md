<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 63.33 | 23.33 | 13.33 | 82.61 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 36.67 | 46.67 | 16.67 | 68.75 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 33.33 | 46.67 | 20.00 | 62.50 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 30.00 | 36.67 | 33.33 | 47.37 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 56.67 | 16.67 | 26.67 | 68.00 |
