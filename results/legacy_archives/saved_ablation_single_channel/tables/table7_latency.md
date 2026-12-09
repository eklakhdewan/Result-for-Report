<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 47.20 | 8.02 | 281.00 | 638.30 | 24.79 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 26.64 | 6.28 | 536.00 | 613.90 | 23.48 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.15 | 0.01 | 22.85 | 3.23 | 537.80 | 581.70 | 26.04 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.17 | 0.01 | 24.78 | 5.34 | 534.90 | 608.60 | 25.23 | 0.00 | 30 |
| HCAD-RAG | 0.17 | 0.12 | 25.31 | 4.65 | 580.10 | 607.80 | 24.57 | 0.00 | 30 |
