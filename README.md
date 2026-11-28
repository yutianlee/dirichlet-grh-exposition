# Alpöge’s proof of the generalized Riemann hypothesis for Dirichlet $L$-functions

*A detailed exposition* by Yutian Li · 28 November 2026

[Read the paper (PDF, 665 pages)](dirichlet_grh_exposition.pdf) · [LaTeX source](dirichlet_grh_exposition.tex)

This paper gives a detailed exposition of Levent Alpöge’s argument for the generalized Riemann hypothesis (GRH) for Dirichlet $L$-functions. Theorem 1.1 states that for every Dirichlet character $\chi$, every zero of $L(s,\chi)$ in the strip $0<\operatorname{Re}s<1$ lies on the line $\operatorname{Re}s=1/2$. The character of conductor one gives the Riemann hypothesis for the Riemann zeta function (Corollary 1.2).

## Where to begin

Read the introduction and its proof diagram, then turn to **§7.4 (p. 25)** for the proof of Theorem 1.1. The argument turns on a one-sided upper bound for a weighted sum of prime powers. A quadratic twist separates a hypothetical zero from zeros that could cancel its contribution. Landau’s theorem then shows that a zero to the right of the critical line is incompatible with the upper bound.

The arithmetic question is how to obtain that bound. The paper compares two estimates for the same Gram determinant of theta lifts. Divisibility of derivatives at CM points contributes the prime sum to one estimate. Congruences between Hecke eigenforms control the denominators in the other. Parts I and II assemble these estimates into the proof. Parts III–VI give the supporting arguments in detail.

| Part | Subject | First page |
| --- | --- | ---: |
| I | A prime-sum criterion for zeros | 8 |
| II | The arithmetic proof of the prime-sum bound | 12 |
| III | Auxiliary levels, automorphic periods and independent lifts | 26 |
| IV | Congruences and integral Galois representations | 170 |
| V | Hecke values, CM periods and theta derivatives | 414 |
| VI | Global pairings and the height of the determinant | 505 |

## Checking the proofs

The written proofs cite published theorems where they enter and end with references to the corresponding Lean sources. A note headed *Lean, formal context* identifies the formal result to which the written argument contributes. Appendix A (p. 660) records the classical inputs and the source revisions used for these comparisons, including [Luke Sernau’s Lean exposition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) and the [Lean formalization](https://github.com/leanprover-community/riemann-hypothesis/tree/d1a89786248472c61263785a6fe60d9fec66afc2).
