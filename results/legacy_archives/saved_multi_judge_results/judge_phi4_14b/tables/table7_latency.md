<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 39.14 | 6.74 | 278.20 | 638.70 | 32.21 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 21.29 | 5.13 | 530.50 | 623.30 | 30.49 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.16 | 0.00 | 19.71 | 4.51 | 532.90 | 617.50 | 32.30 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.17 | 0.01 | 19.28 | 4.18 | 530.90 | 602.60 | 32.25 | 0.00 | 30 |
| HCAD-RAG | 0.21 | 0.19 | 20.47 | 4.03 | 558.40 | 628.10 | 31.73 | 0.00 | 30 |
