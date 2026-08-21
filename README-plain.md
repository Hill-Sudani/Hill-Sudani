# Hill Sudani

CS junior at Arizona State University, GPA 3.83, graduating May 2028.
F-1, CPT-eligible. Targeting **Summer 2027** internships in ML research,
quantitative research, and software engineering.

Mechanistic interpretability, GPU systems, and quantitative research.

This is the image-free version of [README.md](README.md). Same content, no
external requests, nothing to fail to load.

---

## The arc

Four of my five repositories are one continuous line of work, not four separate
projects that happen to share a topic. Each asks the same question at a lower
level of the stack, and each hands the next something it genuinely needed:

> What is actually happening inside a neural network, and does the story survive
> contact with real hardware, real circuits, and real pretrained models?

### 01 · GRADIENT — nn-from-scratch

*Can I derive and implement backpropagation with no framework at all?*

**97.01% MNIST test accuracy.** 784-128-64-10 in pure NumPy. No autograd, no
optimizer object, no framework loss. Every gradient hand-derived, then checked
against finite differences.

Hands forward: a workload whose eight matmuls are known exactly.

### 02 · HARDWARE — cuda-matmul

*If I write the matrix multiply myself, can I make that network faster?*

**A 6.04× slowdown.** The kernel got faster; the application got slower. Nsight
Compute puts both kernels memory-bound, not compute-bound.

Hands forward: the habit of measuring rather than assuming.

### 03 · CIRCUIT — induction-heads

*What structure actually forms inside a two-layer transformer?*

**99.98% accuracy collapses to 0.09%** when four induction heads are zeroed. A
one-layer control, identical in every other respect, reaches 25.62%.

Hands forward: a probe design and a preregistered failure criterion.

### 04 · PRETRAINED — qlora-finetuning

*Do those circuits exist in real models, and does fine-tuning break them?*

**A rank-1 adapter — 36,864 parameters — recovers 80.0% of full fine-tuning.**
No method damaged the pretrained circuits. All three left them stronger.

### Outside the arc · QUANTITATIVE — stat-arb-kalman

*Can I tell when my own result is not real?*

**Best net Sharpe 0.184**, from the static baseline rather than the Kalman filter
the project was built for. Two predeclared gates disagreed, so the finding is:
no edge in this sample.

### How real are the connections

The link from **01 to 02** is shared code, not a shared theme.
`cuda-matmul/nn_integration/` holds genuine derivatives of four files from
`nn-from-scratch`, with the eight `@` operators replaced by an injectable
backend. The originals were never modified, and that is a checked fact rather
than a claim — SHA-256 hashes recorded before the work began still match. Both
backends produce the same training run, agreeing on final loss to within
6.6e-10, so the 6.04× slowdown compares two implementations of one computation
rather than two different computations.

The link from **03 to 04** is weaker, and is described that way: the measurement
design transferred, the code did not. Comparing the two codebases, the only
overlap is import boilerplate.

---

## Repositories

| Repository | Stack | Beyond the headline number |
| --- | --- | --- |
| [induction-heads](https://github.com/Hill-Sudani/induction-heads) | PyTorch | The layer-0 previous-token head scores 0.988. Ablating that one head — the circuit's input — costs 74.54 accuracy points and drags prefix-matching from 0.945 down to 0.211. |
| [stat-arb-kalman](https://github.com/Hill-Sudani/stat-arb-kalman) | pandas, statsmodels, scikit-learn | 2,000 timing permutations per test year, corrected for 15 declared trials. Deflated Sharpe says 10.4%, the permutation test says p = 0.0120. The gates disagree, so no edge is claimed. |
| [cuda-matmul](https://github.com/Hill-Sudani/cuda-matmul) | C++, CUDA, Nsight Compute | Tiled 248.249 ms against cuBLAS at 35.690 ms for N=4096. Measured arithmetic intensity is 14.940 FLOP/byte against a 31.995 ridge point, so the kernel is memory-bound and tiling could never have saved it. |
| [qlora-finetuning](https://github.com/Hill-Sudani/qlora-finetuning) | PyTorch, transformers, peft, bitsandbytes | GPT-2 medium with LoRA reaches 12.74 perplexity, beating GPT-2 small with full fine-tuning at 15.53 on the same card. Scale beat method. |
| [nn-from-scratch](https://github.com/Hill-Sudani/nn-from-scratch) | NumPy | 97.01% test accuracy, with a per-class range from 95.24% on digit 9 to 98.88% on digit 0. Every gradient checked against a finite-difference estimate. |

Every one of them carries `scripts/verify.py`. Four recompute the published
numbers from stored artifacts and check those artifacts against recorded SHA-256
hashes; the fifth runs five behavioural checks that catch silent training
failures. They are not test suites. A test suite checks that the code is
correct — these check that the numbers in the write-up are the numbers the
artifacts actually contain.

```bash
python induction-heads/scripts/verify.py
```

---

## Negative results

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

---

## Toolchain

**Languages** — Python, C, C++, CUDA, Java, Bash, PowerShell

**Machine learning** — PyTorch, Hugging Face transformers, peft, bitsandbytes, NumPy, scikit-learn

**Quantitative** — pandas, statsmodels, SciPy

**Systems** — Nsight Compute, CMake, Git, Linux

---

## Contact

- Email: <hsudani@asu.edu>
- LinkedIn: https://www.linkedin.com/in/hill-sudani-07614038a/
- GitHub: https://github.com/Hill-Sudani

---

Everything in `assets/` is generated by `scripts/generate_assets.py` from
`data/metrics.json`. `scripts/verify.py` re-renders them and checks that both
READMEs claim no number the data file does not contain.
