# Alpöge’s proof of the generalized Riemann hypothesis for Dirichlet *L*-functions

*A detailed exposition* by Yutian Li · 29 November 2026

[Read the paper (PDF, 661 pages)](dirichlet_grh_exposition.pdf) · [LaTeX source](dirichlet_grh_exposition.tex)

This paper gives a detailed exposition of Levent Alpöge’s argument for the generalized Riemann hypothesis (GRH) for Dirichlet *L*-functions. If χ is a Dirichlet character and L(s, χ) = 0 with 0 < Re(s) < 1, then Re(s) = 1/2 (Theorem 1.1). The character of conductor one gives the Riemann hypothesis for the Riemann zeta function (Corollary 1.2).

## How to read and check the proof

- **Structure.** Parts I and II assemble the proof from numbered lemmas, propositions and theorems. The proof of Theorem 1.1 occupies **§7.4 (p. 25)**. Parts III–VI supply the supporting arithmetic results. A notation guide on p. 7 gives the symbols and their first uses.
- **Written proofs.** The paper gives the arguments in mathematical prose and cites the published theorems it invokes. Theorem 7.4 (p. 24) and Proposition 7.5 (p. 25) turn a determinant inequality into an upper bound for a weighted sum of prime powers at every sufficiently large real cutoff. On p. 25, the proof applies Proposition 3.2 at the fixed character modulus to exclude zeros to the right of the critical line.
- **Checking the moment estimates.** Equations (8.12) and (10.3) give the first and second moments. Section 6.2 (pp. 19–20) applies both to the same projected map and states how accurately they must hold to give the rank needed for the determinant.
- **Traceability to Lean.** Of the 624 written proofs, 623 end with a reference to the corresponding Lean code or to the formal result they support. Corollary 3.3 (pp. 12–13) gives a direct proof of the signed fourth-power criterion using Olga Holtz’s quadrature method. Where the arguments differ, the paper explains the difference. For example, Proposition 7.5 selects one fourth power per interval for the determinant estimate. The cited Lean proof first bounds the remainder at every sufficiently large integer and then passes to real cutoffs. [Lean source for Proposition 7.5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33)

## Figure 1. The arithmetic and analytic estimates in the proof of Theorem 1.1

![Short theta lifts, independent translates and a determinant lower bound give the determinant comparison. Two cutoffs turn it into a prime-sum bound. Quadratic twist separation and the Mellin argument then exclude zeros to the right of the critical line.](figures/figure-1.png)

The theorem numbers in the diagram are those of the paper. The original figure on p. 4 of the PDF links to the corresponding statements.

## Contents

| Part | Subject | First page |
| --- | --- | ---: |
| I | A prime-sum criterion for zeros | 8 |
| II | The arithmetic proof of the prime-sum bound | 13 |
| III | Auxiliary levels, automorphic periods and independent lifts | 26 |
| IV | Congruences and integral Galois representations | 166 |
| V | Hecke values, CM periods and theta derivatives | 410 |
| VI | Global pairings and the height of the determinant | 501 |

Appendix A (p. 656) lists the classical theorems used and identifies the exact revisions of the Lean sources. In the proof notes, *Lean, comparison* discusses a difference between the written and formal arguments. *Lean, formal context* identifies the formal result to which a written step contributes. [Luke Sernau’s Lean exposition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [Lean formalization](https://github.com/leanprover-community/riemann-hypothesis/tree/d1a89786248472c61263785a6fe60d9fec66afc2)
