<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 47.61 | 8.98 | 279.40 | 676.20 | 24.10 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 26.56 | 6.83 | 533.60 | 610.60 | 23.52 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.15 | 0.01 | 25.17 | 4.41 | 532.20 | 613.50 | 24.94 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.17 | 0.01 | 26.09 | 6.24 | 531.20 | 614.60 | 24.06 | 0.00 | 30 |
| HCAD-RAG | 0.09 | 0.10 | 26.28 | 6.06 | 565.30 | 621.90 | 24.16 | 0.00 | 30 |
