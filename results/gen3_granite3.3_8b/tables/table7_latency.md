<!-- Retrieval-only vs generation latency (mean, std) -->
| system | retrieval_mean_s | retrieval_std_s | generation_mean_s | generation_std_s | prompt_tokens | generated_tokens | tokens_per_s | abstention_rate | n |
|---|---|---|---|---|---|---|---|---|---|
| Granite-3.3-8B (Zero-Retrieval / Closed-Book) | 0.00 | 0.00 | 28.20 | 4.93 | 352.50 | 764.90 | 28.50 | 0.00 | 30 |
| BM25 RAG (top-5) | 0.01 | 0.00 | 25.62 | 4.91 | 675.60 | 695.50 | 28.04 | 0.00 | 30 |
| Dense RAG (S-PubMedBERT, top-5) | 0.18 | 0.00 | 25.96 | 4.25 | 726.30 | 702.00 | 27.88 | 0.00 | 30 |
| Hybrid BM25+Dense RAG (RRF, top-5) | 0.19 | 0.01 | 26.12 | 4.49 | 704.00 | 705.20 | 27.80 | 0.00 | 30 |
| Cross-Encoder Rerank RAG (MedCPT, top-5) | 0.29 | 0.07 | 25.34 | 4.90 | 683.40 | 683.60 | 27.79 | 0.00 | 30 |
| GraphRAG (PrimeKG 2-hop + Dense, top-5) | 0.44 | 0.12 | 24.99 | 4.06 | 698.30 | 677.90 | 27.77 | 0.00 | 30 |
| HCAD-RAG | 1.05 | 0.37 | 27.45 | 4.19 | 975.30 | 726.50 | 27.59 | 0.00 | 30 |
| HCAD-RAG w/o Decoupling | 1.06 | 0.38 | 28.00 | 3.46 | 989.60 | 743.80 | 27.66 | 0.00 | 30 |
| HCAD-RAG w/o Soft Gram-Schmidt | 1.05 | 0.37 | 28.01 | 4.27 | 993.90 | 744.40 | 27.72 | 0.00 | 30 |
| HCAD-RAG w/o Anisotropic Weighting | 1.05 | 0.36 | 26.64 | 3.33 | 968.30 | 710.00 | 27.80 | 0.00 | 30 |
| HCAD-RAG w/o Decision Gate | 1.05 | 0.38 | 25.96 | 4.24 | 964.40 | 695.10 | 27.81 | 0.00 | 30 |
