<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 50.94 | 7.10 | 278.20 | 655.40 | 25.74 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 25.44 | 6.17 | 540.90 | 607.00 | 24.50 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.18 | 0.00 | 23.03 | 5.18 | 586.40 | 587.10 | 26.17 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.20 | 0.01 | 21.72 | 3.69 | 568.40 | 541.00 | 25.60 | 0.00 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 0.29 | 0.06 | 22.94 | 3.94 | 546.60 | 561.00 | 25.02 | 0.00 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 0.45 | 0.12 | 23.04 | 3.60 | 563.30 | 568.90 | 25.17 | 0.00 | 30 |
| HCAD-RAG | 0.23 | 0.21 | 24.82 | 4.92 | 592.60 | 610.00 | 25.20 | 0.00 | 30 |
| HCAD-RAG w/o Decoupling | 0.24 | 0.21 | 24.24 | 4.22 | 620.50 | 596.50 | 25.19 | 0.00 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 0.24 | 0.20 | 23.39 | 3.56 | 604.50 | 575.60 | 25.22 | 0.00 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 0.24 | 0.20 | 23.30 | 3.72 | 592.60 | 582.00 | 25.16 | 0.00 | 30 |
| HCAD-RAG w/o Decision Gate | 0.24 | 0.20 | 22.84 | 4.07 | 618.50 | 563.10 | 25.15 | 0.00 | 30 |
