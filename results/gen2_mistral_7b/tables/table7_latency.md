<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 39.00 | 8.32 | 335.30 | 665.10 | 28.30 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 26.54 | 7.13 | 675.10 | 679.00 | 26.42 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.19 | 0.01 | 24.09 | 5.96 | 723.60 | 630.30 | 26.99 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.21 | 0.02 | 25.75 | 5.10 | 702.80 | 671.60 | 26.81 | 0.00 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 0.30 | 0.07 | 24.33 | 4.76 | 682.30 | 634.50 | 26.80 | 0.00 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 0.48 | 0.15 | 25.05 | 6.59 | 696.30 | 653.70 | 26.67 | 0.00 | 30 |
| HCAD-RAG | 1.15 | 0.46 | 22.68 | 4.65 | 966.50 | 579.40 | 26.75 | 0.00 | 30 |
| HCAD-RAG w/o Decoupling | 1.17 | 0.45 | 25.02 | 5.36 | 980.70 | 619.10 | 25.75 | 0.00 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 1.16 | 0.46 | 24.08 | 4.21 | 985.90 | 606.30 | 26.25 | 0.00 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 1.14 | 0.46 | 24.01 | 4.76 | 966.50 | 623.90 | 26.15 | 0.00 | 30 |
| HCAD-RAG w/o Decision Gate | 1.13 | 0.42 | 23.27 | 5.75 | 958.30 | 591.70 | 26.47 | 0.00 | 30 |
