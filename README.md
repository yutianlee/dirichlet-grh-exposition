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

[Read the research note (PDF, 57 pages)](research/selected-subspace-lattices.pdf) · [LaTeX source](research/selected-subspace-lattices.tex) · 4 December 2026

The note constructs a comparison on the actual terminal theta image:

$$
\Theta_\xi^*E_\xi\Theta_\xi
=\beta_\xi\Theta_1^*\Theta_1,\qquad E_1=I,\qquad
h((\beta_{\theta_\iota}^{-1})_\iota)
\le-\mathcal A_{\rm main}+O(fa\log b).
$$

The fixed form is positive, so any independent short list of rank $n\ge D/2$ is nondegenerate. Its clearing-index cost is $o(nfa\log b)$, and the untwisted identity contributes no operator cost at any coefficient embedding. Relative gluing maps and finite Hecke interpolation give algebraic ambient extensions without assuming that the true lift images are algebraic subspaces.

The global arithmetic target now has an exact special-value form. For each first lift, let

$$
L_{j,\xi}(x)=L^{S_0}\!\left(\frac{5r+1}{2},\Pi_x\otimes\chi_{V,j,\xi}^{-1}\right).
$$

Here $S_0$ is the fixed old omission set, $q_\xi=\mathrm NQ_\xi$, and $t=5r$. The note proves

$$
\mu_{j,\xi}(x)=\rho_{j,\xi}q_\xi^{-rt}
\frac{L_{j,1}(x)}{L_{j,\xi}(x)}.
$$

The omitted twist-place factors cancel against the original scalar $c_Q$. The explicit weights prove that the evaluation point is critical. In the main-row Galois normalization the same value is $L^{S_0}(t,T_{j,x}\otimes a_{\xi^j})=L^{S_0}(1,(T_{j,x}\otimes a_{\xi^j})^\vee)$. This last equality uses conjugation and polarization, with no inference about Selmer-group sizes.

The finite-place calculations give the following results:

- **The actual good types introduce no new clearing cost.** Each source spherical Hecke character determines exactly one good finite-type tuple, even when its multiplicity is greater than one. The existing Ribet clearers belong to a central order $\mathbb B_p$ that has integral terminal realizations at every coefficient prime. Away from the two old level primes it equals the original spherical order: an explicit degree-$r$ tame trace projector has denominator dividing the group-order factor already paid for in the manuscript. No additional factor of $c$, factorial in $D$, or spectral splitting cost is added.

- **Integral transfer through the actual tower.** Integral source spherical Hecke expressions, including inverse central translations, have integral ambient terminal realizations. For the particular relative function $\mu_\xi=M_\xi^{-1}$, an invertible element $t$ with both $t$ and $t\mu_\xi$ in the integral source Hecke order gives $\|\bigwedge^n E_\xi\|_p\le|\det(t|_V)|_p^{-1}$. The determinant is charged once. Newton divided differences give a concrete membership test for this particular function.
- **An explicit local Rallis calculation.** At one common off-level split place, the relative factor is $D_\xi D_1^{-1}$ for two explicit integral Hecke-polynomial expressions. A lattice-counting proof fixes the normalization. The actual evaluation arguments are global avatar values, and residual-identity Frobenius places show that multiplying all the uncanceled local denominators gives unbounded valuation at each coefficient prime. A global argument must retain cancellation or construct the normalized function arithmetically.
- **The exact index for selected auxiliary columns.** The reverse map factors as $F_1^{-1}F_\xi$ through the common adjoint image. For $\Gamma=F_\xi X(R^n)$, the additional clearing index is the length of $\Gamma/(\Gamma\cap F_1L_1)$, computable from the maximal minors of an augmented matrix. The calculation can be restricted to the selected rank-$n$ carrier. Paired discriminants record the residual cost without assuming a valuation-preserving complex conjugation.
- **A joint determinant multiplier.** The product formula only needs a bound for $\gamma\Delta_1$, not separate bounds for its two factors. For one lift a selected multiplier converts the relative determinant exactly into the direct integral gluing pairing. A mixed-chain identity identifies the additional endpoint transports and cross-carrier contractions required in the full tower. A correlated countermodel shows why the full determinant witness alone does not supply the selected finite estimate.

A further saturation criterion can replace a direct untwisted inverse bound by the largest $n$ elementary divisors of $L\cap(\mathcal A C_1L)\subseteq L$, once a compatible lattice is supplied. It distinguishes integrality in $\operatorname{End}(L)$ from membership in a transferable Hecke order. The existing correlated countermodel also shows that even a full matrix order need not yield a cheap relative denominator.

The remaining requirement is a uniform finite-place bound for the normalized global relative return, or its tested determinant, with total additional cost $O(nfa\log b)$. The new special-value criterion states exactly what would suffice: integral Hecke-valued critical values with a common period across twists, all local factors retained, and a bounded determinant for the denominator witness. The existing clearers now belong to the appropriate source order, but their products with $\mu_\xi$ are not known to do so. The source's rank-one distributions do not themselves establish this rank-$r$ assertion. The direct-pairing alternative still needs the mixed-chain contraction and endpoint transport bounds.

Earlier results in the note include the one-determinant exterior bound for the existing single-lift clearing operators, selection by pairwise sums for general invertible forms, exact two-arrow insertion formulas, cleared-commutator and cleared-left-inverse criteria, and exponentially small ordinary exterior distortion for the full theta tower.

The scalar identity, nondegeneracy, scalar height, and untwisted bounds are proved. The quantitative global finite estimate remains open in this note. The 664-page manuscript continues to use its completed determinant and is unchanged by this research update. The additions are written classical proofs; no additional Lean formalization is claimed.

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
