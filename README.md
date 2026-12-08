# Alpöge’s proof of the generalized Riemann hypothesis for Dirichlet *L*-functions

*A detailed exposition* by Yutian Li · 8 December 2026

[Read the paper (PDF, 664 pages)](dirichlet_grh_exposition.pdf) · [LaTeX source](dirichlet_grh_exposition.tex)

This paper gives a detailed exposition of Levent Alpöge’s argument for the generalized Riemann hypothesis (GRH) for Dirichlet *L*-functions. If χ is a Dirichlet character and L(s, χ) = 0 with 0 < Re(s) < 1, then Re(s) = 1/2 (Theorem 1.1). The character of conductor one gives the Riemann hypothesis for the Riemann zeta function (Corollary 1.2).

## How to read and check the proof

- **Structure.** Parts I and II assemble the proof from numbered lemmas, propositions and theorems. The proof of Theorem 1.1 occupies **§7.4 (pp. 26–27)**. Parts III–VI supply the supporting arithmetic results. A notation guide on p. 7 gives the symbols and their first uses.
- **Written proofs.** The paper gives the arguments in mathematical prose and cites the published theorems it invokes. Theorem 7.4 (p. 24) and Proposition 7.5 (p. 26) turn a determinant inequality into an upper bound for a weighted sum of prime powers at every sufficiently large real cutoff. On pp. 26–27, the proof applies Proposition 3.2 at the fixed character modulus to exclude zeros to the right of the critical line.
- **Checking the moment estimates.** Equations (8.12) and (10.3) give the first and second moments. Section 6.2 (pp. 19–20) applies both to the same projected map and states how accurately they must hold to give the rank needed for the determinant.
- **Traceability to Lean.** Of the 624 written proofs, 623 end with a reference to the corresponding Lean code or formal context. Corollary 3.3 gives a classical quadrature proof following Olga Holtz. Proposition 7.5 selects one fourth power per interval for the determinant estimate. The cited Lean proof first bounds the remainder at every sufficiently large integer and then passes to real cutoffs. [Lean source for Proposition 7.5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33)

## Fourth-power averages and the determinant comparison

Corollary 3.3 (pp. 12–13) gives a sufficient condition for zero exclusion at a fixed Dirichlet modulus in terms of the signed sum at fourth powers. Proposition 7.6 (pp. 27–28) identifies the corresponding arithmetic sum. Choosing the data once at each fourth power bounds the total weighted error independently of the endpoint. The main proof uses the stronger pointwise estimate in Proposition 7.5. [Olga Holtz’s quadrature argument, Lemma 2.1](https://arxiv.org/html/2612.03144v1#S2)

The discussion after Theorem 7.4 identifies possible routes to a shorter determinant argument. The companion constructs the relative pairing on the terminal theta image and gives sufficient conditions involving source Hecke congruences or projection onto a sign of an old-level involution. The new continuation fills every spherical component on which the period is nonzero by bounded, integral Hecke operations. Nonvanishing on every component would therefore supply a full short basis. An arithmetic estimate for removing invisible components would also suffice. These remaining assertions are open in the notes. The exposition's proof of Theorem 7.4 uses the completed determinant.

### Congruence modules for the visible period space

[Research note (PDF, 39 pages)](research/visible-support-congruences.pdf) · [LaTeX source](research/visible-support-congruences.tex) · [Local image-length calculator](research/visible-congruence-image.py) · [Four-minor calculator](research/residual-principal-minors.py)

The completed visible basis spans a single determinant line. Theorem 3.2 computes the extra finite allowance from the image of each cleared auxiliary return in the congruence module joining the visible and invisible lattices. The computation uses a matrix with one row per omitted dimension. It retains the valuation credit from the Ribet determinant on the invisible summands. Proposition 3.3 averages the auxiliary comparison within each packet of fixed old type and determinant. One matrix on the multiplicity space suffices, now with one row per invisible system in that packet.

Proposition 4.1 gives a separate criterion in terms of the mean valuation of the normalized critical-value ratios on the invisible systems. Corollary 4.2 gives a sufficient higher-moment estimate. A finite count of the systems above each valuation threshold computes the centered mean exactly. The uniform estimate across the actual family remains open. Section 5 constructs a split order where a single invisible system produces a large denominator for every supported exterior component of half rank or more, and quantifies the support needed for a full Schur spanning family on large packets.

Proposition 6.1 (p. 12) pays for every mixed packet with at most $b^{10-\epsilon}$ visible systems, for any fixed $\epsilon>0$, while retaining the full visible rank. The proof separates an invisible system from each visible neighbour by a bounded, integrally transferable Schur Hecke coefficient. Corollary 6.2 sharpens the height per pair using Rankin–Selberg on those two systems. Proposition 6.3 also covers arbitrarily large packets when the invisible systems have sufficiently large Galois orbits of Hecke eigenvalue rows. The proof sums valuations over places before using the row symmetry.

Theorem 7.3 (p. 18) bounds the same compressed determinant in two ways. The first uses the ideals of differences between visible and invisible Hecke eigenvalues. The second uses the characteristic polynomial of the actual twisted integral return and the principal minors of its fixed untwisted multiplicity matrix. Their minimum can be taken prime by prime. For one visible and one invisible system it is the smaller of the Hecke congruence depth and half the positive valuation of the determinant divided by the two diagonal entries. The note proves sharpness for the local common-lattice problem and gives the degree-six calculation for three systems. A uniform estimate on the remaining large mixed blocks is open. Section 8 gives an alternative sufficient bound on the height of a fixed exterior operator in the gluing construction.

Theorem 9.2 conditions on the purely visible and purely invisible residual classes at the coefficient prime. In an arbitrarily large packet with a single mixed residual pair, the selected pole is at most half the positive valuation of a ratio of four principal minors, and at most the pair's Hecke congruence depth. In the connected three-system example the new bound is zero and the earlier bound is arbitrarily large. Proposition 9.3 gives a bound for several mixed classes using the same four-minor ratios. Section 9.2 realizes one unit of signed determinant loss at each of arbitrarily many primes. Two globally defined returns and the Hecke order preserve a single lattice in this example. Section 8 also gives a fixed comparison on the gluing tuples that charges the denominators of a complementary exterior power of degree equal to the invisible codimension.

**Forward critical values on the invisible systems (§10, pp. 29–34).** Proposition 10.1 factors the visible Gram determinant through the full single-lift determinants and the product of twisted-to-untwisted standard $L$-value ratios on the invisible systems. Theorem 10.2 bounds the remaining cost by a signed sum at the exceptional primes, including the support of the scalar height witness. Corollary 10.3 applies this estimate only at the lift and block pairs where the congruence estimate is still too large. A normalized logarithmic denominator bound of $O(b^{11-\varepsilon})$ per invisible system for its product of forward ratios would suffice. Section 11 establishes this bound at the last lift. Section 10.4 gives two rational returns of fixed spectrum $\{1,2\}$ whose relative eigenvalues approach 1 at the real place while the signed loss at finite places grows unboundedly.

**The last definite lift and the remaining Euler factors (§11, pp. 34–38).** Proposition 11.1 gives a nonzero algebraic integer for each spherical system that clears all its forward critical-value ratios at the last lift, at every coefficient prime away from the twist conductor. It is an eigenvalue of the scaled untwisted theta Gram matrix. Its normalized logarithmic norm is at most $b x^{O(1)}$, so the last lift costs $o(nfa\log b)$ on the invisible systems. Proposition 11.2 cancels the local factors above the coefficient prime for every lift. Proposition 11.3 permits one more ramified pair with arbitrarily large prescribed Frobenius divisibility. The depleted untwisted value also changes with this pair. Corollary 11.4 (p. 38) combines these Euler factors across the earlier lifts at one coefficient place. If the depleted product over invisible systems grows strictly more slowly along a subsequence than the valuation supplied by the added pair, the original product has negative logarithmic absolute value along that subsequence. Proving this growth bound for the automorphic values and meeting the global witness conditions remain open. These propositions are written arguments using inputs from the pinned formal development.

### 6 December: the height of Hecke completion

[Read the continuation (PDF, 24 pages)](research/period-rank-continuation.pdf) · [LaTeX source](research/period-rank-continuation.tex)

**Theorem 1.1 and Sections 2–6.** The actual old-translate period span has relative defect at most $b^{-10+o(1)}$, uniformly on determinant-character fibres for unramified twisting groups of order prime to $r$. Proposition 2.2 separates the identity in the finite Bessel character mean. The squared mass away from the identity is at most $2^{-m/2}/V_T$, with $V_T\ge1/2$. Keeping the unrounded constants in the second moment gives the same tenth-power scale. A Rankin–Selberg Gram matrix proves that Schur Hecke products with logarithmic support $O(x^{30})$ span all spherical eigenvalue tuples in the source family. The full theta-transfer polynomial gives integral realizations at every finite coefficient embedding, including the operators' support primes and the actual auxiliary first-lift spaces. Each added normalized operator has logarithmic norm $O(bx^{30})$.

Let $V_F$ be the span of the original period columns and all their old translates, and let $W$ be the sum of the spherical systems on which the period is nonzero. Retain the original near-full short list, extend it to a basis of $V_F$ using old translates, and then complete it to $W$ by bounded Hecke images of the original columns. The additional Hecke height is $O(D b^{-9+o(1)}x^{30})=o(Dfa\log b)$, and the finite clearing index remains within the existing budget. This closes the quantitative height condition for completion to the visible support. It does not prove that every system is visible.

**Section 7.** A full short basis now requires only nonzero periods on each spherical system, rather than full rank of the original period in every old-type multiplicity space. Alternatively, enough fully visible packets or a suitable integral source-order annihilator would yield the selected determinant. The complementary-compound construction charges the annihilator's height in proportion to the invisible dimension. A conductor–index estimate gives a coarse unconditional projection-depth bound, but that bound is still insufficient for the required budget. The note includes the precise sufficient inequalities and an example showing why a small rank defect alone does not control annihilator height.

**Expository changes.** The paragraph immediately after Theorem 7.4 now derives the choice $m\asymp\sqrt{x}$ from the linear gain $mS$ and quadratic error $O(fm^2b\log b)$. In Section 11, the valuation and transfer estimates display the same removed-column term, which cancels at each lift and leaves $(g_p-2\lambda_p)/m$; the source-module colength is then treated separately.

The continuation is self-contained relative to the pinned 664-page exposition and 99-page companion at revision `a1a3de85eb41`. The new arguments are written mathematical proofs and have not been formalized in the cited Lean revision.

### Research note: exterior powers on selected columns

[Read the research note (PDF, 99 pages)](research/selected-subspace-lattices.pdf) · [LaTeX source](research/selected-subspace-lattices.tex) · 5 December 2026

**Section 17 (pp. 90–95).** Theorem 17.3 computes the target multiplicity of each good old type. A type occurs exactly when its scalar character agrees with the coefficient character on the roots of unity of the CM field. Every occurring type has enough copies in the Bessel representation induced from the actual ramified input. Proposition 17.4 reduces the remaining spanning question to positivity of the actual period on one Whittaker line per copy. Equation (147) gives a test using the unfolded return operators. Corollary 17.5 shows that full rank would allow the missing short columns to be adjoined individually within the finite-place budget. Equation (148) bounds the mean fractional rank defect of the actual period by $(21+o(1))b^{-4}$ across the occurring types.

**Sections 15–16 (pp. 81–90).** Proposition 15.1 corrects the suggested use of the unrestricted residual test. The global Euler characteristic forces its ambient strict cohomology group to have positive dimension at every actual source, so the two vanishings on pp. 77–78 cannot hold together. The Hecke deformations themselves occur in torsion quotients of crystalline lattices away from the old level. In the small-weight unramified range, this gives a smaller ray class modulus. The finite-image cohomology term vanishes for every coefficient prime $p\ge 2(r+1)$. Pages 83–85 give a test for an upper bound at finite torsion level and establish polarized descent at $p\nmid 2r$.

Proposition 16.1 computes the multiplicity of each actual source character from its finite types. Proposition 16.2 permits discarding the upper tail of the source congruence depths. Proposition 16.5 gives an alternative using only an ordinary rank. The involution $s$ is represented by $\operatorname{diag}(1,-1,1,\ldots,1)$ at the chosen old places above $p_0$. If $W$ is an admissible short span and $Z$ is a matrix whose columns form a basis of $W^\perp$ in orthonormal coordinates, it suffices to show that one of $Z^*(I-\rho(s))Z$ and $Z^*(I+\rho(s))Z$ is nonsingular. Page 90 gives the proof and explains the limitation of the existing moment bounds.

**Section 14 (pp. 75–81).** At fixed old type and determinant, Proposition 14.1 bounds the internal Hecke congruence depth by the length of a finite module of traceless adjoint Galois deformations. Its classes restrict to zero at a primitive old place. Proposition 14.2 shows that imposing unramified inertia at every other old place away from the coefficient prime costs an amount already within the budget. The residual calculation on pp. 77–78 is refined in §15 using the conditions at the coefficient prime.

Theorem 14.3 chooses the short columns with the source depths as weights. Equation (145) gives a sufficient bound using their multiplicity-weighted mean and root mean square. A separate test on pp. 79–80 uses spanning families of integral Hecke evaluations of bounded height. Example 14.4 exhibits an arbitrarily large finite cost in a comparison of linear maps even with only one direction omitted. A uniform bound in the automorphic family remains open.

**Section 13 (pp. 68–75).** Theorem 13.8 replaces the sufficient condition in equation (123) with one involving only the fixed source Hecke order. Choose a nonzero character component of the original short exterior vector. Each of the $m$ auxiliary lifts pays once to project onto that component, and the terminal pairing pays once more. The projection can be cleared using the selected directions or the omitted directions, whichever costs less. Within an integral residual factor used in full or omitted entirely, the projection costs zero. Equations (141)–(142) give the resulting arithmetic targets. Their required uniform bound as the source varies remains open.

For the original rank $D-n\le Dx^{-204}$, equation (142) permits a degree-weighted average of the maximum source congruence depth of order $x^{204}fa\log b/(m+1)$. Theorem 13.1 also gives a criterion in terms of the actual terminal Smith exponents, and Theorem 13.3 allows separate scalar normalizations for each old finite type. Proposition 13.5 computes the exact local denominator of the actual ratio. Example 13.6 shows how all two-character projections can miss a denominator involving three characters.

**Section 12 (pp. 53–67).** For each fixed source, the existing Ribet clearing operator for each lift can be multiplied with the others to clear the full normalized return outside a finite set of primes independent of the chosen twist (Corollary 12.11). At the remaining primes, Theorem 12.13 reduces a sufficient bound to degree-weighted congruence depths of fixed, untwisted Hecke spaces. The total depth as the source varies is still unknown; the main manuscript retains the completed determinant.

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

The new trace calculation uses the fixed algebraic numbers $c_j(x)=\operatorname{tr}(e_xC_{j,1})$. On the actual auxiliary lattice, Proposition 12.10 proves $\lambda_{j,\xi}\mu_{j,\xi}c_j\in\mathbb B_p^\vee$. This is an integral functional on the entire source order. A finite module independent of the twist contains the residual denominator after multiplying the clearers. Theorem 12.3 gives the least determinant cost for the actual ratio from the character fibres of its denominator ideal, including multiplicities and cancellation between lifts.

**How to test the remaining congruences.** Proposition 12.15 keeps only the joint Hecke eigenvalue tuples whose coordinates are all nonzero. The test contributes no local cost precisely when every such tuple has at least one unit coordinate. Equation (124) computes its exact exponent from evaluation matrices over a splitting valuation ring. For integer-coordinate examples, the [joint-root calculator](research/joint-root-ideal.py) computes the ideal over the integers. It accepts supplied eigenvalues; it does not generate spectra of the automorphic family. With Python and SymPy installed, run:

```sh
python research/joint-root-ideal.py '[[2,1],[1,2]]'
```

This example returns a joint ideal generator of 1 and separate generators of 2 and 2.

A separate saturation argument retains the signed volume of the tested exterior product, which can be smaller than the cost of clearing its columns independently. Proposition 12.17 identifies the remaining defect with a quotient of an untwisted pairing discriminant; the required arithmetic transport to the terminal columns is open.

Earlier results in the note include the one-determinant exterior bound for the existing single-lift clearing operators, selection by pairwise sums for general invertible forms, exact two-arrow insertion formulas, cleared-commutator and cleared-left-inverse criteria, and exponentially small ordinary exterior distortion for the full theta tower.

The scalar identity, nondegeneracy, scalar height, and untwisted bounds are proved. The quantitative global finite estimate remains open in this companion. The revised exposition points to §§13–17 for the congruence estimate and the period rank tests, and to the new continuation for bounded Hecke saturation and the remaining support conditions. The additions are written classical proofs.

## Figure 1. The arithmetic and analytic estimates in the proof of Theorem 1.1

![Short theta lifts, independent translates and a determinant lower bound give the determinant comparison. Two cutoffs turn it into a prime-sum bound. Quadratic twist separation and the Mellin argument then exclude zeros to the right of the critical line.](figures/figure-1.png)

The theorem numbers in the diagram are those of the paper. The original figure on p. 4 of the PDF links to the corresponding statements.

## Contents

| Part | Subject | First page |
| --- | --- | ---: |
| I | A prime-sum criterion for zeros | 8 |
| II | The arithmetic proof of the prime-sum bound | 13 |
| III | Auxiliary levels, automorphic periods and independent lifts | 28 |
| IV | Congruences and integral Galois representations | 168 |
| V | Hecke values, CM periods and theta derivatives | 412 |
| VI | Global pairings and the height of the determinant | 504 |

Appendix A (p. 659) lists the classical theorems used and identifies the exact revisions of the Lean sources. In the proof notes, *Lean, comparison* discusses a difference between the written and formal arguments. *Lean, formal context* identifies the formal result to which a written step contributes. [Luke Sernau’s Lean exposition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [Lean formalization](https://github.com/leanprover-community/riemann-hypothesis/tree/d1a89786248472c61263785a6fe60d9fec66afc2)
