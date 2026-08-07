# Hill Sudani

CS junior at Arizona State University (3.83 GPA) seeking Summer 2027 ML/quant research and SWE internships.  
I build test-backed systems and empirical studies that emphasize causal ablation, leakage-aware evaluation, deflated Sharpe ratios, and honest negative results—not headline metrics alone.

## Featured Projects

| Project | What I built | Key result |
| --- | --- | --- |
| [Induction Heads](https://github.com/Hill-Sudani/induction-heads) | Two-layer, attention-only transformer reproducing Anthropic's induction circuit, with causal ablations and a one-layer control. | **99.98%** held-out accuracy; ablating layer-1 induction heads reduced accuracy to **0.09%**. The OOD result missed its preregistered threshold and is reported as such. |
| [Adaptive Statistical Arbitrage with Kalman Filter](https://github.com/Hill-Sudani/stat-arb-kalman) | Leakage-aware ETF pairs study comparing static OLS, an adaptive Kalman filter, and an MLP under costs and walk-forward validation. | Deflated Sharpe and 2,000-iteration permutation testing correctly rejected an apparently profitable Kalman-filtered strategy (-0.261 vs. 0.184 net Sharpe for the simpler static baseline) that a naive backtest would have missed. |
| [CUDA-Accelerated Matrix Multiplication](https://github.com/Hill-Sudani/cuda-matmul) | C++/CUDA matrix multiplication with naive and tiled kernels, a cuBLAS baseline, Nsight Compute roofline analysis, and NumPy-network integration. | At N=4096, tiled CUDA ran in **249.851 ms** vs. **36.089 ms** for cuBLAS; the transparent NN binding was **6.04× slower** than NumPy, exposing transfer and launch overhead. |
| [NumPy Neural Network from Scratch](https://github.com/Hill-Sudani/nn-from-scratch) | A 784–128–64–10 MNIST network with manual forward pass, cross-entropy, backpropagation, SGD, and IDX parsing—no autograd or ML framework. | **97.01%** test accuracy on 10,000 images; finite-difference gradient checks validate the manual backpropagation. |

## Tech Stack

**Languages**  
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat&logo=openjdk&logoColor=white)
![C/C++](https://img.shields.io/badge/C%2FC%2B%2B-00599C?style=flat&logo=cplusplus&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=flat&logo=nvidia&logoColor=white)

**Machine Learning**  
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)

**Quant / Statistics**  
![pandas](https://img.shields.io/badge/pandas-150458?style=flat&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-4051B5?style=flat)

**Systems / Cloud**  
![Git](https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat&logo=vercel&logoColor=white)
![Oracle Cloud](https://img.shields.io/badge/Oracle%20Cloud-F80000?style=flat&logo=oracle&logoColor=white)
![NVIDIA Nsight](https://img.shields.io/badge/NVIDIA%20Nsight-76B900?style=flat&logo=nvidia&logoColor=white)

## GitHub Activity

![Hill Sudani's GitHub stats](https://github-readme-stats.vercel.app/api?username=Hill-Sudani&show_icons=true&hide_title=true&hide_rank=true&hide_border=true&theme=transparent)

## Contact

[Email](mailto:hsudani@asu.edu) · [LinkedIn](https://www.linkedin.com/in/hill-sudani-07614038a/) · Portfolio: coming soon

<!-- Replace "Portfolio: coming soon" with [Portfolio](https://your-domain.com) when the site is live. -->
