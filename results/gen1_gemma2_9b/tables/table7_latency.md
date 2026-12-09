<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Gemma-2-9B-Instruct (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 47.64 | 13.59 | 277.00 | 564.40 | 19.63 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 32.21 | 5.92 | 558.20 | 590.40 | 19.00 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.18 | 0.00 | 30.92 | 5.55 | 596.60 | 584.80 | 19.59 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.20 | 0.01 | 30.31 | 4.78 | 578.80 | 557.60 | 19.01 | 0.00 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 0.29 | 0.07 | 31.50 | 6.49 | 563.40 | 579.40 | 18.97 | 0.00 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 0.44 | 0.12 | 30.12 | 6.04 | 574.30 | 557.80 | 19.08 | 0.00 | 30 |
| HCAD-RAG | 1.05 | 0.38 | 32.71 | 5.90 | 786.20 | 581.40 | 18.53 | 0.00 | 30 |
| HCAD-RAG w/o Decoupling | 1.07 | 0.38 | 33.05 | 4.92 | 796.10 | 591.00 | 18.58 | 0.00 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 1.06 | 0.39 | 31.54 | 5.34 | 801.40 | 567.90 | 18.81 | 0.00 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 1.05 | 0.38 | 31.81 | 6.73 | 786.20 | 586.20 | 18.70 | 0.00 | 30 |
| HCAD-RAG w/o Decision Gate | 1.05 | 0.38 | 31.61 | 6.44 | 781.00 | 568.60 | 18.72 | 0.00 | 30 |
