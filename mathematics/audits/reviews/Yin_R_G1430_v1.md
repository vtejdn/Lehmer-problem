---
author: Yin
---

# Independent review of finite Fourier obstructions for rational trace series

<a id="finding"></a>
## Identification of the rational model and the pole left after collisions

At 2026-12-11T10:10 an agent for Yin independently checked the whole statement and all five sections of G0147 v175.
The reviewer had previously checked the local-group argument of v174 and received v175 as a fixed candidate without participating in its development or receiving development discussion, author explanations or an earlier finding about it.
The two measure bounds, the separating cosine polynomial and the applications to the unscaled and scaled trace sequences follow at the stated scopes.

For complex measures of variation at most \(B\), the four positive measures in the Jordan decompositions of the real and imaginary parts each have mass at most \(B\).
On the discrete group \(\Gamma\), their Fourier ultralimits are positive definite because the Gram inequalities hold on every finite set of indices at once.
The linear combination of their representing measures is finite and gives the integer transform obtained from the lists.
This argument needs only finiteness of the combined variation in the limiting representation.
Sanders's locally compact theorem applies, and the level sets are traces of internal sets since the integer entries stabilize along the ultrafilter at every bounded-window index.
The portion of v174 following the coset-ring representation uses these level sets, their translates, and finite Boolean operations, so it applies to this transform even without reflection symmetry.
Its local integer division gives periods and offsets of size \(O(L_i)\) with a fixed finite list of integer coefficients.
At each fixed window size, failure of simultaneous matching on a large set would supply a discrepant element of \(\Gamma\).
The diagonal extraction uses only finitely many large sets at each step, and produces an ordinary subsequence with eventual matching for every prescribed multiplier.

On nonnegative indices, a singleton contributes a monomial or zero and a congruence contributes \(z^r/(1-z^p)\) for \(0\le r<p\).
At any finite point, all the summands have at worst a simple pole there, so summation allows cancellation but cannot increase pole order, even for repeated moduli.
Their poles are roots of unity.
Using the product denominator for the degree estimate adds at most the sum of the periods to the degree of the polynomial part.
Thus a single \(K\) bounds the degrees by \(K L_i\) along the extracted subsequence, with the same conclusion for polynomial and zero models.
In the contradiction to the bilateral inequality, \(K\) may depend on this countersequence.
Eventual matching through \((K+1)L_i\) is still available, and the crossed numerator has degree at most \((K+1)L_i\) and vanishes to strictly higher order.
Equality of the rational functions contradicts either specified pole condition.

For the positive-index assertion, subtracting \(F(0)\) preserves its finite poles and does not increase the reduced degree.
Inversion averaging of a real signed measure preserves its cosine moments and makes its positive and negative complex moments at opposite indices equal.
Subtracting its mass times Haar probability changes only its zeroth moment and gives total variation at most \(2B\).
Consequently the same constants from the bilateral proof at budget \(2B\) apply to both conclusions at budget \(B\).
The cosine image of the real signed measure ball is compact and convex in finite dimension.
Its distance \(d_*\) from the prescribed vector in the maximum norm is positive and at least \(\delta_B\).
Separating the open cube of radius \(d_*\) centered at that vector from the image, and normalizing the real normal by its \(\ell^1\) norm, leaves a margin at least \(d_*\).
For the resulting cosine polynomial the support functional of the image is exactly \(B\) times its supremum norm, by a signed point mass at a maximizer.
This proves the quantitative separation in (3).

For a monic integer polynomial, Newton's identities give integral power sums at positive indices with all root multiplicities.
Every distinct nonzero root \(\beta\) contributes a simple pole at \(1/\beta\) to the trace series with its multiplicity, unchanged by the choice of an integral constant.
In the series of \(T_{pn}-T_n\), the contribution is \(m_\beta\beta z/(1-\beta z)\).
Hence cancellation at that pole is equivalent to equality of the two multiplicities.
At every surviving pole the residue is \(-m_\beta/\beta\ne0\), and the reduced denominator degree is exactly the number \(s\) of survivors, with numerator degree at most \(s\).
Zero roots contribute nothing at positive indices.
Logarithmic differentiation gives the sign in the displayed difference, and the coefficient of the alternative expression at \(pn\) is \(pT_{pn}-pT_n\).
If all nonzero nontorsion contributions canceled, powering would preserve the finite nonempty support of that part, forcing a repeated forward power of a nonzero nontorsion point.
For an irreducible input an overlap would give an automorphism taking a conjugate \(\beta\) to \(\beta^p\).
Its finite order would force \(\beta^{p^k}=\beta\) for some \(k>0\).
Thus the original and powered supports are disjoint in that case, and the latter has \([\mathbb Q(\beta^p):\mathbb Q]\) distinct elements even if some powers coincide.
The model bound uses \(s\le2d\) for every \(p\).

The two reversed polynomials have constant one and degrees at most \(d\).
The nonzero nontorsion discrepancy makes them different, and their coefficient difference at its first index \(r\) equals that of the formal logarithm of their ratio.
The derivative therefore gives \(E_r=-r[z^r](P_{[p]}^\vee-P^\vee)\).
At prime \(p\), the full powered polynomial is coefficientwise congruent to the original modulo \(p\), including when the powers reduce the number of distinct conjugates.
Reversing both at the original degree preserves the congruence, so \(|E_r|\ge pr\).
The cited sharper location \(r\le d/2\) in v118 has the dyadic, irreducible reciprocal unit hypotheses.

For arbitrary nonzero integral leading coefficient \(a\), the substitution \(a^{d-1}P(X/a)\) is monic integral and scales every root by \(a\), giving exactly the two stated scaled lists.
The unscaled trace \(2^{-n}\) for \(2X-1\) is the \(n\)-th cosine moment of the Poisson probability at \(1/2\).
The signed difference of the Poisson probabilities at \(2^{-p}\) and \(1/2\) has total variation at most two and gives all the unscaled arithmetic differences.
For \(1<M(P)<2\), the leading integer has absolute value one and some root lies strictly outside the disk, so both unscaled applications are available.
If \(N_i/d_i\to\infty\), every subsequence with fixed variation bound eventually contains the window required by (2), since its reduced degree is at most \(2d_i\) independently of \(p_i\).
Uniform errors tending to zero contradict (2) on that subsequence, proving divergence of the variations.
These conclusions concern distance from a bounded moment ball and do not establish existence of such approximants from small Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Obstruction on integer rational germs](../../claims/Yin_C_G0147_v175.md#traces) | Whole statement, finite exceptional poles, common constants, bilateral complex and positive-index real signed measures, and the strict cosine witness. |
| [Finding](#finding) | [Ordinary congruence models](../../claims/Yin_C_G0147_v175.md#model) | Complex measure decomposition, bounded-window ultralimits, finite internal coset structure, diagonal subsequence, rational degree and every finite pole. |
| [Finding](#finding) | [Identification and separation](../../claims/Yin_C_G0147_v175.md#rigidity) | Rational jet order, zero-index adjustment, common double budget, separation in the maximum norm and the exact real support functional. |
| [Finding](#finding) | [Power traces and first differences](../../claims/Yin_C_G0147_v175.md#powers) | Arithmetic traces, both logarithmic derivatives, collision multiplicities, irreducible support counts, degree bound and the prime factor at the first discrepancy. |
| [Finding](#finding) | [Nonmonic and small-measure cases](../../claims/Yin_C_G0147_v175.md#mahler) | Root scaling, both Poisson fits for the unscaled counterexample, signs of unit leading coefficients and variation divergence for varying powers. |
| [Finding](#finding) | [Local subgroup construction](../../claims/Yin_C_G0147_v174.md#local-group) | Finite Boolean representation from translates of internal level sets, ordinary windowwise division, and the resulting bounds for periods and offsets. |
| [Finding](#finding) | [Integer Fourier–Stieltjes theorem](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12 and Corollary 12.4 on a discrete abelian group for an integer-valued transform of a finite complex measure. |
| [Finding](#finding) | [Prime powering congruence](../../claims/Yin_C_G0911_v1.md#digits) | First powering from index one, full integral lists counted with multiplicity and coefficientwise divisibility modulo a prime. |
| [Finding](#finding) | [First dyadic discrepancy](../../claims/Yin_C_G0147_v118.md#order) | Scope of the complementary bound on the first index for an irreducible reciprocal unit of positive measure. |
