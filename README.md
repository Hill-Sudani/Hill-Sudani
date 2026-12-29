<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Hill Sudani — CS junior at Arizona State University, GPA 3.83, graduating May 2028. Mechanistic interpretability, GPU systems, and quantitative research. F-1, CPT-eligible, targeting Summer 2027." src="assets/hero-dark.svg" width="100%">
</picture>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3600&pause=900&color=F2A93B&vCenter=true&width=720&height=42&lines=derive+the+gradient+by+hand%2C+then+check+it+numerically;take+it+to+the+GPU+and+measure+the+6.04x+slowdown+you+caused;open+the+model+and+prove+the+circuit+causally%2C+with+controls;then+test+whether+it+survives+a+real+pretrained+network">
  <img alt="derive the gradient by hand, then check it numerically — take it to the GPU and measure the 6.04x slowdown you caused — open the model and prove the circuit causally, with controls — then test whether it survives a real pretrained network" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3600&pause=900&color=9A6410&vCenter=true&width=720&height=42&lines=derive+the+gradient+by+hand%2C+then+check+it+numerically;take+it+to+the+GPU+and+measure+the+6.04x+slowdown+you+caused;open+the+model+and+prove+the+circuit+causally%2C+with+controls;then+test+whether+it+survives+a+real+pretrained+network">
</picture>

<br>

<img alt="Every repository ships verify.py" src="https://img.shields.io/badge/every_repo_ships-verify.py-F2A93B?style=flat-square&labelColor=0D131C">
<img alt="38 tests across four repositories" src="https://img.shields.io/badge/tests-38-3FC1C9?style=flat-square&labelColor=0D131C">
<img alt="Five negative results published rather than buried" src="https://img.shields.io/badge/negative_results-5_published-F2545B?style=flat-square&labelColor=0D131C">

<sub>Images not loading, or using a screen reader? <a href="README-plain.md">README-plain.md</a> is the same content with no images at all.</sub>

</div>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-arc-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/section-arc-light.svg">
  <img alt="Section: The Arc" src="assets/section-arc-dark.svg" width="100%">
</picture>

Four of my five repositories are one continuous line of work, not four separate
projects that happen to share a topic. Each one asks the same question at a lower
level of the stack, and each one hands the next something it genuinely needed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arc-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/arc-light.svg">
  <img alt="The arc, as four numbered stations descending a spine. 01 GRADIENT, nn-from-scratch: can I derive and implement backpropagation with no framework at all? 97.01% MNIST test accuracy. It hands forward a workload whose eight matmuls are known exactly. 02 HARDWARE, cuda-matmul: if I write the matrix multiply myself, can I make that network faster? A 6.04x slowdown. It hands forward the habit of measuring rather than assuming. 03 CIRCUIT, induction-heads: what structure actually forms inside a two-layer transformer? 0.09% accuracy after ablation, down from 99.98%. It hands forward a probe design and a preregistered failure criterion. 04 PRETRAINED, qlora-finetuning: do those circuits exist in real models, and does fine-tuning break them? A rank-1 adapter recovers 80.0% of full fine-tuning. Separated below the arc: stat-arb-kalman, can I tell when my own result is not real? Best net Sharpe 0.184, from the static baseline rather than the Kalman filter the project was built for." src="assets/arc-dark.svg" width="100%">
</picture>

The connection from **01 to 02** is shared code, not a shared theme:
`cuda-matmul/nn_integration/` holds genuine derivatives of four files from
`nn-from-scratch`, with the eight `@` operators replaced by an injectable
backend. The originals were never modified, and that is a checked fact rather
than a claim — SHA-256 hashes recorded before the work began still match. Both
backends produce the same training run, agreeing on final loss to within
6.6 × 10⁻¹⁰, so the 6.04× slowdown compares two implementations of one
computation rather than two different computations.

The connection from **03 to 04** is weaker, and is described that way: the
measurement design transferred, the code did not. Comparing the two codebases,
the only overlap is import boilerplate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-repos-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/section-repos-light.svg">
  <img alt="Section: Repositories" src="assets/section-repos-dark.svg" width="100%">
</picture>

| Repository | Stack | Beyond the headline number |
| --- | --- | --- |
| **[induction-heads](https://github.com/Hill-Sudani/induction-heads)** | PyTorch | The layer-0 previous-token head scores 0.988. Ablating that one head — the circuit's *input* — costs 74.54 accuracy points and drags prefix-matching from 0.945 down to 0.211. |
| **[stat-arb-kalman](https://github.com/Hill-Sudani/stat-arb-kalman)** | pandas · statsmodels · scikit-learn | 2,000 timing permutations per test year, corrected for 15 declared trials. Deflated Sharpe says 10.4%, the permutation test says p = 0.0120. The gates disagree, so no edge is claimed. |
| **[cuda-matmul](https://github.com/Hill-Sudani/cuda-matmul)** | C++ · CUDA · Nsight Compute | Tiled 248.249 ms against cuBLAS at 35.690 ms for N=4096. Measured arithmetic intensity is 14.940 FLOP/byte against a 31.995 ridge point, so the kernel is memory-bound and tiling could never have saved it. |
| **[qlora-finetuning](https://github.com/Hill-Sudani/qlora-finetuning)** | PyTorch · transformers · peft · bitsandbytes | GPT-2 medium with LoRA reaches 12.74 perplexity, beating GPT-2 small with *full* fine-tuning at 15.53 on the same card. Scale beat method. |
| **[nn-from-scratch](https://github.com/Hill-Sudani/nn-from-scratch)** | NumPy | 97.01% test accuracy, with a per-class range from 95.24% on digit 9 to 98.88% on digit 0. Every gradient checked against a finite-difference estimate. |

Every one of them carries `scripts/verify.py`. Four recompute the published
numbers from stored artifacts and check those artifacts against recorded SHA-256
hashes; the fifth runs five behavioural checks that catch silent training
failures. They are not test suites. A test suite checks that the code is
correct — these check that the numbers in the write-up are the numbers the
artifacts actually contain.

```bash
python induction-heads/scripts/verify.py
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-negative-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/section-negative-light.svg">
  <img alt="Section: Negative Results" src="assets/section-negative-dark.svg" width="100%">
</picture>

The negative results are load-bearing. They are what make the positive ones
worth believing.

- **My own CUDA optimisation made training 6.04× slower.** The kernel really was
  faster in isolation. The layer matrices are small, and the deliberately
  transparent `ctypes` bridge pays allocation and PCIe transfer on every one of
  11,256 calls.
- **Ablating three control heads cost 33.08 points against 34.17 for three real
  induction heads.** A gap of about one point. Head specificity is reported as
  mixed rather than clean.
- **The generalisation test reached 43.75% against a preregistered 80% bar.** Far
  above the 3.125% chance level, and still a miss. The bar was declared before
  the test ran, and the result is written up as a failure rather than quietly
  dropped.
- **The sophisticated trading model lost to its own baseline.** Static OLS ranked
  first at 0.184 net Sharpe. No threshold was moved afterwards and no losing year
  was deleted.
- **The from-scratch GPT never grew the circuit it was probed for.** Previous-token
  heads at 0.95, induction at 0.0124 against 0.0050 chance. TinyShakespeare
  contains almost no exact repetition, so nothing ever paid for an induction
  circuit — which sharpens the finding in `induction-heads` rather than
  contradicting it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-toolchain-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/section-toolchain-light.svg">
  <img alt="Section: Toolchain" src="assets/section-toolchain-dark.svg" width="100%">
</picture>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cpytorch%2Csklearn%2Cc%2Ccpp%2Cjava%2Cgit%2Cgithub%2Clinux%2Cbash%2Cpowershell%2Cvscode&theme=dark&perline=12">
  <img alt="Python, PyTorch, scikit-learn, C, C++, Java, Git, GitHub, Linux, Bash, PowerShell, VS Code" src="https://skillicons.dev/icons?i=python%2Cpytorch%2Csklearn%2Cc%2Ccpp%2Cjava%2Cgit%2Cgithub%2Clinux%2Cbash%2Cpowershell%2Cvscode&theme=light&perline=12">
</picture>

<br>

<img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">
<img alt="CUDA" src="https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white">
<img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white">
<img alt="SciPy" src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white">
<img alt="statsmodels" src="https://img.shields.io/badge/statsmodels-4051B5?style=flat-square">
<img alt="Hugging Face Transformers" src="https://img.shields.io/badge/transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black">
<img alt="Nsight Compute" src="https://img.shields.io/badge/Nsight_Compute-76B900?style=flat-square&logo=nvidia&logoColor=white">
<img alt="SQL" src="https://img.shields.io/badge/SQL-336791?style=flat-square">
<img alt="AWS" src="https://img.shields.io/badge/AWS-FF9900?style=flat-square">

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/section-activity-light.svg">
  <img alt="Section: Activity" src="assets/section-activity-dark.svg" width="100%">
</picture>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/contributions-light.svg">
  <img alt="GitHub contribution grid for the last year, one box per day, brighter for more contributions" src="assets/contributions-dark.svg" width="100%">
</picture>

<br>

<img alt="GitHub contributions in the last year" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fgithub-contributions-api.jogruber.de%2Fv4%2FHill-Sudani%3Fy%3Dlast&query=%24.total.lastYear&label=contributions%20in%20the%20last%20year&color=F2A93B&style=flat-square&labelColor=0D131C">
<img alt="Number of public repositories" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FHill-Sudani&query=%24.public_repos&label=public%20repos&color=3FC1C9&style=flat-square&labelColor=0D131C">
<img alt="Year joined GitHub" src="https://img.shields.io/badge/on_GitHub_since-2020-F2545B?style=flat-square&labelColor=0D131C">


</div>

---

<div align="center">

**Hill Sudani** · CS junior, Arizona State University · graduating May 2028<br>
Looking for **Summer 2027** internships in ML research, quantitative research, and software engineering.

<a href="mailto:hsudani@asu.edu"><img alt="Email hsudani@asu.edu" src="https://img.shields.io/badge/hsudani@asu.edu-F2A93B?style=flat-square&logo=gmail&logoColor=0D131C"></a> <a href="https://www.linkedin.com/in/hill-sudani-07614038a/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>

<sub>Everything in <code>assets/</code> is generated by <a href="scripts/generate_assets.py"><code>scripts/generate_assets.py</code></a> from <a href="data/metrics.json"><code>data/metrics.json</code></a> and <a href="data/contributions.json"><code>data/contributions.json</code></a> &middot; <a href="scripts/verify.py"><code>scripts/verify.py</code></a> re-renders them and checks that this README claims no number the data file does not contain.</sub>

</div>
