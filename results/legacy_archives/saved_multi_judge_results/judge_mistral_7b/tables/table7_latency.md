<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 28.26 | 4.54 | 281.00 | 662.50 | 32.22 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 19.70 | 4.79 | 536.80 | 591.40 | 30.86 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.15 | 0.00 | 19.80 | 4.50 | 535.00 | 617.70 | 31.94 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.16 | 0.00 | 19.99 | 4.88 | 534.50 | 623.00 | 31.95 | 0.00 | 30 |
| HCAD-RAG | 0.19 | 0.16 | 20.35 | 4.80 | 561.80 | 626.10 | 31.55 | 0.00 | 30 |
