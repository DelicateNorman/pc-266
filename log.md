# PC-266 · 17 December 2026 UTC

* 15:36–15:38. Literature follow-up on #923 led to Liu, Yu and Qiao, arXiv:2612.26590v1. The public pointer was reposted at comment 7811318399. Read their verification test, row/column construction and auxiliary truncation. Neither #133 nor #923 addresses the general case. This work starts from the new preprint, not an independent priority claim for lockability.
* 15:38–15:40. Explored improving the lost fraction through a finite moment LP (draft pptmom.py). The floating search was inconclusive and poorly conditioned; no use in the result. Switched to local dimension. Summing over Bell labels at fixed characters before taking absolute values saves a factor d.
* 15:40–15:45. Sought a higher probability of a swap factor per unit cost. The two-binary-limb swap of the coordinate labels has a defective fixed space and does not preserve the required reversed norm. With three field limbs the cyclic matrix cubes to scaled Frobenius on each limb, so the ninth power is identity. Checked local simultaneous measurement: both translation and phase depend on the same field multiplier in the middle. Calculated the 49/64 overlap and the 79/128 factor. Rechecked both pinned prior notes, current problem and source.
* 15:45–15:48. Ran field.py and, independently, sparse.py with a different field multiplication and limb layout. Checked all 16,777,216 nonzero entries across the 64 partially transposed blocks. Direct signed Bell transforms for 4, 16, 64 and 256 characters agreed with predicted Pauli products. Replaced dense products by nonzero summation for speed. Implemented exact deterministic map selection and verified the potential step and direct recomputation. Fixed the rate estimates using rational powers and the integer controls. Reproduction commands in README.
* 15:49–15:55. Wrote the argument including both the ideal transcript test and the normalized projection onto weights up to n/3 + n^(2/3). Reviewed the signs in the auxiliary matrix, absolute values and order of limits; compared the finite-k and leading guarantees separately. All conclusions use fixed k,m and maps first, then growing protocol length. Reviewed the PDF, dedicated labels and public sources.

The trace records selected technical calls with UTC times, draft code, proof development, failures and outputs. Batched actions are labelled by purpose; long sources and outputs are excerpted, some outputs read back later. It omits private paths, unrelated work, internal reasoning and infrastructure. Final files supersede drafts.

PDF build (Pandoc and TeX Live):
~~~sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=23mm -V papersize:a4 -V fontsize=11pt -V fontfamily:newtxtext -V colorlinks=true
~~~
