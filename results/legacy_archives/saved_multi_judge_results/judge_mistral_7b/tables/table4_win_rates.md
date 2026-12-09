<!-- Pairwise outcomes from system A's perspective (judge consensus, AB+BA counterbalanced) -->
| comparison | system_a | system_b | n | win_pct | tie_pct | loss_pct | decisive_win_rate_pct |
|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | HCAD-RAG | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 3.33 | 93.33 | 3.33 | 50.00 |
| hcad_vs_bm25 | HCAD-RAG | BM25 RAG (top-5) | 30 | 6.67 | 93.33 | 0.00 | 100.00 |
| hcad_vs_dense | HCAD-RAG | Dense RAG (S-PubMedBERT, top-5) | 30 | 3.33 | 96.67 | 0.00 | 100.00 |
| hcad_vs_hybrid | HCAD-RAG | Hybrid BM25+Dense RAG (RRF, top-5) | 30 | 3.33 | 96.67 | 0.00 | 100.00 |
| dense_vs_closed_book | Dense RAG (S-PubMedBERT, top-5) | Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 30 | 0.00 | 100.00 | 0.00 | - |
