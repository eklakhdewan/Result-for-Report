<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 45.74 | 8.72 | 280.10 | 648.90 | 24.99 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 25.97 | 6.49 | 533.90 | 607.70 | 23.95 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.16 | 0.00 | 24.68 | 4.58 | 536.10 | 617.60 | 25.60 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.18 | 0.01 | 24.92 | 4.62 | 533.50 | 608.50 | 24.95 | 0.00 | 30 |
| HCAD-RAG | 0.13 | 0.17 | 24.50 | 4.97 | 552.80 | 594.40 | 24.79 | 0.00 | 30 |
