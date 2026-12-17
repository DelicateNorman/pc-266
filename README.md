# PC-266 · Smaller shields for one-bit locking

[Proof](proof.pdf) · [Markdown](submission/proof.md) · [Exact checks](check_output.txt) · [Work log](log.md) · [Research excerpts](trace/actions.jsonl)

The general unbounded-loss answer is due to [Liu, Yu and Qiao](https://arxiv.org/abs/2612.26590v1). We give a quantitative extension: simultaneous local readout within each of two commuting families indexed by the eight-element field, Bell-character summation before absolute values and deterministic map selection. These reduce the local qubit counts for an explicit locking guarantee. The bit is independent between copies. All rates are asymptotic two-way rates per input copy.

For θ = 9/50, d = 2^k, g = 3d² + 3d + 1, both rates are k before and at most [(log₂ g)/3 + log₂(1 + correction)]/(1−θ) after discarding one classical bit. Alice's count includes that bit.

| Construction | Alice | Bob | Correction |
|---|---:|---:|---:|
| Liu–Yu–Qiao as stated | 5k + 3⌈32k/θ⌉ + 1 | k + 3⌈32k/θ⌉ | 1/d |
| This note, 40k blocks | 365k + 1 | 361k | 1/d |
| This note, 32k blocks | 293k + 1 | 289k | d^(−1/100) |

The last line gives the same leading loss guarantee but a different finite-size correction. This is not a claim about the largest possible locked fraction or optimal dimensions.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each), supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) performed research, derivation, testing, coding and drafting.

## Checks

The argument is analytic. From the repository root use Python 3.12 with assertions enabled (tested with 3.12.3 and NumPy 2.5.5). No network after package setup.

~~~sh
python -m pip install numpy==2.5.5
python -B submission/field.py
python -B submission/sparse.py
python -B submission/bell.py
python -B submission/design.py
~~~

- field.py checks the field, all middle-register commutators, fixed spaces and invariant complements.
- sparse.py independently builds the nonzero entries of each partially transposed permutation. On the active cases it verifies that K²/2 consists of two-element all-ones blocks on its support and zero elsewhere. This matrix is positive with square K², hence equals |K|. Its partial transpose is checked as a permutation. A defective two-limb alternative has reversed row sum 2 and fails this criterion.
- bell.py checks all Bell characters up to d = 16 by direct signed matrix sums and the rate constants by integer arithmetic, including a 31k-block negative control.
- design.py implements conditional expectation, independently recomputes the final weight and tests small instances. It is exponential in k. Larger demonstrations are not needed for the proof.

No test simulates asymptotic protocols. The cited operational test and limiting arguments need mathematical review. Original text and data CC BY 4.0; original code Apache-2.0. Third-party material retains its own terms.
