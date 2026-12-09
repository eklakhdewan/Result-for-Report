<!-- Paired significance tests on overall score -->
| comparison | judge | n | mean_a | mean_b | mean_diff | ci_low | ci_high | wilcoxon_p | t_test_p | mcnemar_p |
|---|---|---|---|---|---|---|---|---|---|---|
| hcad_vs_closed_book | consensus | 30 | 79.80 | 66.30 | 13.50 | 7.50 | 19.70 | 0.00 | 0.00 | 0.02 |
| hcad_vs_closed_book | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 66.30 | 13.50 | 7.50 | 19.70 | 0.00 | 0.00 | 0.02 |
| hcad_vs_bm25 | consensus | 30 | 79.80 | 72.73 | 7.07 | 2.27 | 11.87 | 0.01 | 0.01 | 0.09 |
| hcad_vs_bm25 | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 72.73 | 7.07 | 2.27 | 11.87 | 0.01 | 0.01 | 0.09 |
| hcad_vs_dense | consensus | 30 | 79.80 | 72.57 | 7.23 | 1.77 | 13.03 | 0.07 | 0.02 | 0.18 |
| hcad_vs_dense | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 72.57 | 7.23 | 1.77 | 13.03 | 0.07 | 0.02 | 0.18 |
| hcad_vs_hybrid | consensus | 30 | 79.80 | 75.87 | 3.93 | -0.90 | 9.33 | 0.49 | 0.15 | 0.51 |
| hcad_vs_hybrid | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 75.87 | 3.93 | -0.90 | 9.33 | 0.49 | 0.15 | 0.51 |
| hcad_vs_reranker | consensus | 30 | 79.80 | 73.13 | 6.67 | 1.20 | 12.27 | 0.10 | 0.03 | 0.09 |
| hcad_vs_reranker | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 73.13 | 6.67 | 1.20 | 12.27 | 0.10 | 0.03 | 0.09 |
| hcad_vs_graphrag | consensus | 30 | 79.80 | 75.33 | 4.47 | -0.57 | 10.17 | 0.38 | 0.11 | 0.23 |
| hcad_vs_graphrag | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 75.33 | 4.47 | -0.57 | 10.17 | 0.38 | 0.11 | 0.23 |
| hcad_vs_hcad_no_decoupling | consensus | 30 | 79.80 | 79.37 | 0.43 | -3.27 | 4.20 | 0.69 | 0.82 | 0.69 |
| hcad_vs_hcad_no_decoupling | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 79.37 | 0.43 | -3.27 | 4.20 | 0.69 | 0.82 | 0.69 |
| hcad_vs_hcad_no_gs | consensus | 30 | 79.80 | 78.43 | 1.37 | -1.33 | 4.27 | 0.42 | 0.35 | 1.00 |
| hcad_vs_hcad_no_gs | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 78.43 | 1.37 | -1.33 | 4.27 | 0.42 | 0.35 | 1.00 |
| hcad_vs_hcad_no_gate | consensus | 30 | 79.80 | 74.77 | 5.03 | 1.00 | 9.53 | 0.03 | 0.03 | 0.23 |
| hcad_vs_hcad_no_gate | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 74.77 | 5.03 | 1.00 | 9.53 | 0.03 | 0.03 | 0.23 |
| hcad_vs_hcad_no_aniso | consensus | 30 | 79.80 | 80.17 | -0.37 | -2.07 | 1.23 | 0.82 | 0.67 | 1.00 |
| hcad_vs_hcad_no_aniso | ollama:qwen3:14b-q4_K_M | 30 | 79.80 | 80.17 | -0.37 | -2.07 | 1.23 | 0.82 | 0.67 | 1.00 |
| dense_vs_closed_book | consensus | 30 | 72.57 | 66.30 | 6.27 | 0.10 | 12.47 | 0.05 | 0.06 | 0.42 |
| dense_vs_closed_book | ollama:qwen3:14b-q4_K_M | 30 | 72.57 | 66.30 | 6.27 | 0.10 | 12.47 | 0.05 | 0.06 | 0.42 |
