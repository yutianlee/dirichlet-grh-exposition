# Alpöge’s proof of the generalized Riemann hypothesis for Dirichlet *L*-functions

*A detailed exposition* by Yutian Li · 3 December 2026

[Read the paper (PDF, 664 pages)](dirichlet_grh_exposition.pdf) · [LaTeX source](dirichlet_grh_exposition.tex)

This paper gives a detailed exposition of Levent Alpöge’s argument for the generalized Riemann hypothesis (GRH) for Dirichlet *L*-functions. If χ is a Dirichlet character and L(s, χ) = 0 with 0 < Re(s) < 1, then Re(s) = 1/2 (Theorem 1.1). The character of conductor one gives the Riemann hypothesis for the Riemann zeta function (Corollary 1.2).

## How to read and check the proof

- **Structure.** Parts I and II assemble the proof from numbered lemmas, propositions and theorems. The proof of Theorem 1.1 occupies **§7.4 (pp. 26–27)**. Parts III–VI supply the supporting arithmetic results. A notation guide on p. 7 gives the symbols and their first uses.
- **Written proofs.** The paper gives the arguments in mathematical prose and cites the published theorems it invokes. Theorem 7.4 (p. 25) and Proposition 7.5 (p. 26) turn a determinant inequality into an upper bound for a weighted sum of prime powers at every sufficiently large real cutoff. On pp. 26–27, the proof applies Proposition 3.2 at the fixed character modulus to exclude zeros to the right of the critical line.
- **Checking the moment estimates.** Equations (8.12) and (10.3) give the first and second moments. Section 6.2 (pp. 20–21) applies both to the same projected map and states how accurately they must hold to give the rank needed for the determinant.
- **Traceability to Lean.** Each of the 625 written proofs ends with a note identifying relevant Lean code or formal context. Where the arguments differ, the paper explains the difference. The new fourth-power interpolation and criterion are written mathematical additions; they are not formalized in the cited Lean revision. Proposition 7.5 selects one fourth power per interval for the determinant estimate. The cited Lean proof first bounds the remainder at every sufficiently large integer and then passes to real cutoffs. [Lean source for Proposition 7.5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33)

## Fourth-power averages and the determinant comparison

The 3 December revision adds Lemma 3.3 and Corollary 3.4 (pp. 12–13), adapting the fourth-power criterion in [Olga Holtz’s *The Riemann Hypothesis for humans*](https://arxiv.org/abs/2612.03144v1) to fixed character moduli. A one-sided signed average of the weighted remainders at the cutoffs j⁴ suffices for zero exclusion. Proposition 7.6 (pp. 27–28) gives the corresponding arithmetic sufficient condition. The main proof retains the stronger pointwise bound of Proposition 7.5.

The discussion of a selected subspace (pp. 25–26) identifies a possible route to a shorter determinant argument. Applying it to the theta tower requires additional pairing and finite-place estimates on the same subspace. This is a research target; the proof continues to use the completed determinant.

### Research note: exterior powers on selected columns

[Read the research note (PDF, 11 pages)](research/selected-subspace-lattices.pdf) · [LaTeX source](research/selected-subspace-lattices.tex) · 4 December 2026

The note proves that an integral clearing operator on a full lift image bounds every exterior power using one determinant denominator. It verifies the required lattice preservation for the exposition's single-lift operators. Selecting at least half the source dimension makes the sum of their known costs $O(nfa\log b)$.

It also gives the exact two-factor comparison, including its additional conjugation cost, and a product-formula criterion for the desired lower bound on the selected columns. The remaining work is to construct a compatible, nondegenerate pairing for the actual terminal theta columns and control the integral transports and conjugations used in that construction. Counterexamples explain why characteristic polynomials, integral eigenvalues, and arbitrary selected projections do not supply those bounds. This note does not remove the completion argument or change the 664-page manuscript.

## Figure 1. The arithmetic and analytic estimates in the proof of Theorem 1.1

![Short theta lifts, independent translates and a determinant lower bound give the determinant comparison. Two cutoffs turn it into a prime-sum bound. Quadratic twist separation and the Mellin argument then exclude zeros to the right of the critical line.](figures/figure-1.png)

The theorem numbers in the diagram are those of the paper. The original figure on p. 4 of the PDF links to the corresponding statements.

## Contents

| Part | Subject | First page |
| --- | --- | ---: |
| I | A prime-sum criterion for zeros | 8 |
| II | The arithmetic proof of the prime-sum bound | 13 |
| III | Auxiliary levels, automorphic periods and independent lifts | 28 |
| IV | Congruences and integral Galois representations | 167 |
| V | Hecke values, CM periods and theta derivatives | 412 |
| VI | Global pairings and the height of the determinant | 504 |

Appendix A (p. 659) lists the classical theorems used and identifies the exact revisions of the Lean sources. In the proof notes, *Lean, comparison* discusses a difference between the written and formal arguments. *Lean, formal context* identifies the formal result to which a written step contributes. [Luke Sernau’s Lean exposition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [Lean formalization](https://github.com/leanprover-community/riemann-hypothesis/tree/d1a89786248472c61263785a6fe60d9fec66afc2)
