---
author: Yin
---

# Independent review of the weighted path construction in C917 v209

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T16:29 UTC I found that the proof supports the full [theorem](../../claims/Yin_C_G0917_v209.md#statement) under its stated hypotheses, including all the limits in (8) and (9).
The finite prefix assertion and the conditional implication for Lehmer's problem also hold.
The existence of the required complete lists for arbitrarily large \(k\) remains open.

I reviewed this for Sheng Yin as a separate agent outside proof development, with no proposer dialogue or role in a repair.
I received the assigned scope, including a request to check normalization and quantifiers, and verified the working file's SHA-256 before inspection.
The input was `D21CDC107FA3B6264C5416F6E9D3F5012A56269A17E77CD5597DA85B704B5E17`, before any later decision append.
I checked the statement, proof, necessary mathematical inputs and source conventions and formed my first findings before consulting prior verdicts.
I then compared the applicable decisions and independent findings at the scopes below.
There was no local mathematics erratum file at inspection.
This finding makes no Claim or Task decision.

### Exact arithmetic

Expansion of the tridiagonal determinant gives the multiplier \(q_i\) on the prefix of length \(i\), including the empty prefix.
The division at \(i=1\) uses \(q_1=1\).
At \(i=2\) the second congruence uses \(xG_0=q_0G_1\).
Thereafter the previous two recurrences give both congruences, and multiplying the numerator by \(q_{i-1}^2\) gives \(-(q_{i-2}q_{i+1}^2+q_{i-1}^2q_{i+2})G_{i-1}\) modulo \(q_i\).
Adjacent coprimality permits cancellation.
This proves integrality before normalization.
The odd parity and \(q_N=1\) give the monic \(H\).
For \(0\le l\le r\), the highest term of \(z^r(2+z+z^{-1})^l\) is \(z^{r+l}\) with coefficient one.
Hence all \(r\) free coefficients are recovered over the integers, even for reducible \(P\).
The full arithmetic observation required in the allocation is present without invoking the deficient-rank perturbation theorem on this output.

For every allowed center \(i\), multiplying either outer entry \(q_{i\pm2}\) by the square of the opposite neighbor preserves its gcd with \(q_i\).
The congruence makes the resulting two gcds equal, including their prime powers.
The centers \(2,4,\ldots,N-1\) propagate \(g=\gcd(q_0,q_2)\) through the last pair \((q_{N-1},q_{N+1})\).
The odd chain begins with gcd one.
At even centers we divide both the modulus and the dividend by \(g\), including when the new modulus is one.
At odd centers \(g\) divides an adjacent entry and is coprime to the unchanged modulus, so cancellation of \(g^2\) in the dividend is valid.
All \(h_i\) persist, and exactly the even-indexed \(G_i\), including \(G_0\), scale by \(1/g\).
As a check of (1) alone, set every even-indexed entry to \(g>1\) and every odd-indexed entry to one.
All weights equal one, so their reduced denominators are one even though the original products \(q_iq_{i+1}\) equal \(g\).

Now distances one and two give coprime entries, so both factors in the weight denominator survive.
For \(2\le i\le N\) the degree \(i-2\) coefficient in \(q_{i-1}G_i\) is a unit modulo each prime dividing \(q_i\), since it reduces to \(-q_{i+1}q_{i-2}\).
This includes \(i=2\) and handles every possible content prime.
Reversal preserves the normalized conditions and gives the multiplier \(q_u\) on the suffix beginning at \(u\).
Using one for each empty factor, the deletion numerators are primitive by reduction modulo each prime.
The sign in (11) agrees with the two-vertex case and the subsequent multipliers \(w_L\).
The odd and even products are respectively \(q_0/q_{N-1}\) and \(q_{N+1}/q_2\), so clearing the two deletion denominators gives (7) by monic division.
Removing \(w_1,w_L\) leaves exactly \(1/(q_3q_{N-2})\).

For fixed prefix length and fixed restricted intervals, the progression length is at least a constant times \(B\), uniformly over previous choices.
The modulus at the first step is one.
At later steps the coefficient of the unknown is invertible, and the step is prime to \(Q=q_{i+1}\).
The inclusion-exclusion error is at most \(2^{\omega(Q)}\), also for \(Q=1\).
Since \(Q\le B^A\) for some fixed \(A>0\), taking \(A\alpha<1\) gives \(4^{\omega(Q)}=o(B)\).
This works for every sufficiently large \(B\) for that prefix.
Once \(h_i\le1\) after \(c\), the positive range has length at most \(q_i\) and contains at most one admissible representative of the class.
This applies at least at \(N-1\), and reversal replaces \(h_i\) by its reciprocal at the reflected vertex.
No uniform prefix length or simultaneous endpoint choice follows.

### Spectrum and integral moments

Positive couplings give simple eigenvalues by the endpoint recurrence, and alternating signs pair them with their negatives.
The quadratic form on \(v_c=0\) has strict upper Rayleigh bound two on each nonempty component, so at most one eigenvalue can be at least two.
The \(4k\) vertices on each side use only the permitted neighboring edges.
The pivots stay above \(1+1/l\) at step \(l\), and their excess grows by at most \(1/(20k^2)\) per step, so the final pivots are at most \(1+9/(20k)\).
Their product is strictly below \(1+1/k\) even at \(k=8\).
The resulting negative direction and the positive geometric comparison vector give \(s<\xi\le\sqrt{1+\delta}\) for \(\rho=\xi+\xi^{-1}\).
Each positive eigenvalue supplies one square in \(H\), with zero removed.
Only the factor for \(\rho^2\) contributes an exterior root, namely \(\xi^2\), giving \(\log(1+2/(5k))<m(P)=2\operatorname{arcosh}(\rho/2)\le\log(1+\delta)\).

On a hypothetical subsequence with \(\sum|\beta_\lambda|\le M\), a sign choice gives \(0<w=|\beta_\rho+\beta_{-\rho}|\le M\).
The neutral measure has variation at most \(2M\), counting the coincident lifts of zero twice at \(-1\).
The polynomial \(D_{|n|}(x^2-2)\) gives the required integer for every signed index, including zero, with exponent \(\mu=2\log\xi\to0^+\).
This contradicts C904 v162 even when \(w\to0\).
The positive version suffices for diagonal entries alone.

I checked the signed theorem's separation and modulation steps.
The short divided powers force every torsion point in the limiting support to have all undivided auxiliary coordinates one.
The product bounds \((3/4)^l V\) give that set zero intermediate annular mass.
The tight parts therefore account for the torsion atoms, with summable bounds \(b_\zeta\).
For each rational shift the rounding error in the exponent times \(\mu_i\) is at most \(Q_i\mu_i=o(1)\).
The discrete direct sum is locally compact abelian, and the finite coset representation applies to each limiting integer transform.
Finite-index cosets give torsion atoms with integral total mass and infinite-index cosets give nonatomic measures.
The tight arcs control phase differences, and the summable tails extend the torsion total continuously.
Its boundedness contradicts constancy after addition of \(e^s+w_0^2e^{-s}\), including \(w_0=0\).
In the positive alternative, minimal atomic mass over all finite direction lists prevents loss to diffuse fibers, and the averaged exceptional restriction would give just such a loss.

The corner cofactor has numerator \(\sqrt W\) with positive sign.
The integral numerators and monic integral denominator give integral Laurent coefficients in (14), and multiplication back by \(F\) confirms minimality of each diagonal multiplier by primitivity of \(B_i\).
The positive top eigenvector lets (13) apply to a minimizing vertex on each path.
The bound \(\kappa_{i-1}\le(1+\delta)q_i^3\) includes \(i=2\) since \(q_0\ge1\).
Thus the interior minimum diverges uniformly, excluding unit weights eventually and giving the stated near-edge denominator bound by (5).
The two endpoint inequalities and the interior product give (8).
A positive lower bound on all interior weights along a subsequence would bound the negative log of their product for bounded \(D\), a contradiction.

For (15) both endpoints have the same alternating sign, \(f\) is even and \(f(\rho)>0\), so the two exterior coefficients coincide and are positive.
Cauchy–Schwarz on the absolute eigenbasis coordinates has factors \(1\) and \(\|f(J)e_1\|\) before division by \(\sqrt W\).
The argument allows \(f\) and the orientation to vary on every path.

### Loss, distance and the sixth moment

The expansion of \(H'/H\) gives integral power sums in every positive degree.
From the entries of \(J^2\) I obtain \(T_2=X(w)\), with linear coefficients \(-6\) in the interior and \(-4\) at the ends in the expansion in \(a\).
Thus (16) holds and the only negative terms cost at most \(4\delta/(100k^2)\le\delta^2/200\).
The integer \(D>-1\) cannot be zero since then \(0<B\le2\delta+2\delta^2<1\).

For \(D=1\) the vanishing interior minimum leaves only \(\varepsilon+\delta\) of nonnegative loss elsewhere.
This gives eventual global uniqueness, separation from \(c\), \(W/\varepsilon\to1\), and convergence of the product over the opposite parity to one.
By (12) the two parity conclusions hold along their respective infinite subsequences.
If both outside integers stay bounded, either infinite parity choice would contradict the interior minimum in (8).
Integrality and \(B\to1\) give (17) by isolating \(a_j\).
Even if an edge next to \(j\) is an end edge, its contributions to \(A\) and to \(t\) come from distinct terms in (16).
The lower bound on \(X(b)\) therefore gives \(R=O(\sqrt\varepsilon)\) before any distance conclusion.

If \(dR/\sqrt\varepsilon\) stayed bounded on a subsequence, orienting \(j=d\) gives \(d\mu\le d\delta=O(\sqrt\varepsilon)\).
In the difference recurrence the last forcing term replaces \(e_{d+1}\) by \(\sqrt\varepsilon\,e_{d+1}\).
Each earlier edge occurs at most twice with operator norm factor at most \(d e^{d\mu/2}\).
The resulting bound is \(O(\sqrt\varepsilon)\) for \(U_d(J)e_1\) and also after multiplication by \(J\).
The parity choice in the proof gives an even integral polynomial positive at \(\rho\), contradicting (15).
This yields (18) and then \(d\to\infty\).

Squaring the distance-one and distance-three entries of \(J^3\) gives the coefficients \(1,3,3\) in \(Z\).
In the difference at the unit list, the linear coefficients are \(15,27,30\) at the ends, next to them and in the remaining interior.
Quadratic coefficients for squares are \(-6,-9\) at ends and elsewhere, for adjacent pairs \(-15,-18\) at end pairs and elsewhere, and for distance two always \(-3\).
These give (19), whose integer left side tends to one since \(d\to\infty\) and \(R\to0\).
The powers of the absolute sum \(R\) bound the remainders independently of \(N\).
At first order (17) cancels \(A+t-\varepsilon\), giving \(C+U=O(R^2)\) with both terms nonnegative.
Thus the products involving these entries in (20) and \(K\) cost \(O(R^3)\).
At second order substitution of (17) gives (21).
The four possible negative products in \(X(b)/2+Y(b)\) cost at most \(4\delta/(100k^2)=O(R^3)\).
The retained distance-two product cancels \(st'\), leaving
\[
  \delta^2/2\le ((\varepsilon-t)^2+E)/2+O(R^3)
                \le A^2+O(R^3)\le\varepsilon^2+O(R^3).
\]
On every subsequence of bounded \(\varepsilon/\delta\) the divided error is \(O(\delta)\).
Any violation of the claimed lower limit would give such a subsequence.
Consequently \(R=O(\varepsilon)\), so (18) forces \(d\sqrt\varepsilon\to\infty\) and \(C+U=O(\varepsilon^2)\) as claimed.

### Sources and limits

I found the necessary source evidence sufficient at the recorded scopes.
I used the existing inspections for Smy08's total measure, Miy22's monic recurrence, Bin22's finite spectral and Rayleigh facts and San20's published Corollary 12.4.
I did not re-audit the original external proofs.
For attribution, (11) is the Desnanot–Jacobi identity with the first and last indices, the two cross minors contributing \(W\).
The recurrence used to prove (13) gives \(D_n(T)=2T_n^{\rm Cheb}(T/2)\) in the first-kind convention.
The logarithmic derivative includes Newton's identities through degree \(r\) and directly gives the later sums as well.
These calculations are local.
The earlier interpolation, cuts and cofactor examples are comparisons, and integrality of \(F\) alone supplies no integer-entry hypothesis for MS12.

For every \(\eta>0\), choosing an integer \(K\ge8\) with \(K>2/\eta\) would suffice if a complete input existed for some \(k\ge K\).
The exact negation is that there exists an integer \(K\ge8\) for which every integer \(k\ge K\) admits no such list at any allowed odd \(N\) and any edge \(c\).
Excluding these paths would leave both alternatives of the unrestricted Task undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v209.md#statement) | All hypotheses and conclusions (1)–(9), including every sequence with \(k\) tending to infinity. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0917_v209.md#construction) | Quantifier order, both strict small-measure tests and the exact negation. |
| [Finding](#finding) | [Exact division](../../claims/Yin_C_G0917_v209.md#proof) | All prefix recurrences, initial cases, monicity, parity and full coefficient recovery. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0917_v209.md#reciprocity) | Propagation and cancellation of the gcd, primitivity, exact denominators, (7) and (10)–(12). |
| [Finding](#finding) | [Closure](../../claims/Yin_C_G0917_v209.md#closure) | Fixed intervals, uniformity in earlier choices, coprime progression and endpoint restrictions in both directions. |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G0917_v209.md#transfer) | Simple pairs, compression, pivot bounds, positive comparison and total measure in (6). |
| [Finding](#finding) | [Integer moments](../../claims/Yin_C_G0917_v209.md#moments) | Both signs and all indices in (13), cofactor normalization, (8), bounded loss and varying polynomials in (15). |
| [Finding](#finding) | [Fourth moment](../../claims/Yin_C_G0917_v209.md#fourth) | Trace integrality, expansion (16), constants and exclusion of zero net loss. |
| [Finding](#finding) | [Weak edge](../../claims/Yin_C_G0917_v209.md#weak) | Uniqueness, parity products, endpoint bounds, (17) and the initial estimate on \(R\). |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0917_v209.md#distance) | Reversal, Chebyshev norms, cancellation at the weak edge and (18). |
| [Finding](#finding) | [Sixth moment](../../claims/Yin_C_G0917_v209.md#sixth) | End coefficients and uniform errors in (19)–(21), lower limit and all remaining assertions of (9). |
| [Finding](#finding) | [Input scope](../../claims/Yin_C_G0917_v209.md#scope) | Logical dependencies, conventions, comparisons and outstanding existence problem. |
| [Finding](#finding) | [Signed gap](../../claims/Yin_C_G0904_v162.md#statement) | General measure theorem with bounded variation and arbitrarily small positive exterior coefficient. |
| [Finding](#finding) | [Short powers](../../claims/Yin_C_G0904_v162.md#directions) | Divisibility, contraction on intermediate arcs and tight contributions at torsion points. |
| [Finding](#finding) | [Modulations](../../claims/Yin_C_G0904_v162.md#modulation) | All characters, limiting amplitudes, atomic mass and continuity. |
| [Finding](#finding) | [Signed decision](../../claims/Yin_C_G0904_v162.md#decision-bounded-signed-corrections) | Selected measure proof only, excluding geometric and periodic applications. |
| [Finding](#finding) | [Signed review](Yin_R_G0562_v1846.md#finding) | Independent coverage of the signed theorem and its Fourier input. |
| [Finding](#finding) | [Positive gap](../../claims/Yin_C_G0904_v159.md#statement) | General positive measure version for diagonal moments alone. |
| [Finding](#finding) | [Atomic minimum](../../claims/Yin_C_G0904_v159.md#minimum) | Coset inversion and minimal atomic mass over finite direction lists. |
| [Finding](#finding) | [Tightness](../../claims/Yin_C_G0904_v159.md#tight) | Positive empirical averages and absence of diffuse mass on the chosen fibers. |
| [Finding](#finding) | [Amplitudes](../../claims/Yin_C_G0904_v159.md#amplitudes) | Rounded shifts and continuity including vanishing limiting exterior weight. |
| [Finding](#finding) | [Positive decision](../../claims/Yin_C_G0904_v159.md#decision-bounded-trace-salem-gap) | Scope of the positive alternative without an interlacing assumption on the path. |
| [Finding](#finding) | [Positive review](Yin_R_G0562_v1840.md#finding) | Independent coverage of the positive measure argument. |
| [Finding](#finding) | [Fourier source](../literature/San20/Yin_U001.md#san20-u001) | Source unit selected by both measure decisions, restricted to the locally compact theorem. |
| [Finding](#finding) | [Coset representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | Published Section 12, (12.2) and Corollary 12.4 on the discrete lattices and direct sum. |
| [Finding](#finding) | [Spectral facts](../literature/Bin22/Yin_U001.md#bin22-u001) | Section 1, p. 1 and Section 2, pp. 3–4 for finite symmetric matrices and extremizers. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading scalar, multiplicity and total natural logarithm. |
| [Finding](#finding) | [Chebyshev recurrence](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Initial values and monic recurrence used for (18). |
| [Finding](#finding) | [Recurrence locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published p. 5, scalar polynomial normalization only. |
| [Finding](#finding) | [Integer matrices](../literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2, p. 3, comparison of the matrix integrality hypothesis only. |
| [Finding](#finding) | [Deletion attribution](../../claims/Yin_C_G0858_v15.md#adjacent) | BDZ13, arXiv v2, Section 4, (30), p. 8, index order and sign for (11). |
| [Finding](#finding) | [Deletion source check](Yin_R_G1537_v1.md#source-completeness-and-review-limits) | Prior inspection of the general deletion identity only. |
| [Finding](#finding) | [First-kind convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, symmetric Laurent expression only. |
| [Finding](#finding) | [Newton attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, for the power sums through the degree only. |
| [Finding](#finding) | [Rank test](../../claims/Yin_C_G0910_v16.md#statement) | Full-rank identification and limits of the deficient-rank result. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of rational reciprocal coefficient variations. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular substitution, with the shift by two checked directly here. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the calibration, without any inference of irreducibility. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Full coefficient recovery and distinction from compressed observations. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v199.md#statement) | Prescribed target roots as a comparison only. |
| [Finding](#finding) | [Trace input](../../claims/Yin_C_G0904_v156.md#statement) | Initial trace polynomial in the comparison. |
| [Finding](#finding) | [Rational cuts](../../claims/Yin_C_G0904_v156.md#cuts) | Prescribed tail comparison only. |
| [Finding](#finding) | [Continuants](../../claims/Yin_C_G0904_v154.md#cut) | Rational tail determinant comparison only. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0147_v98.md#reverse) | Corner numerator comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective for this review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic gap and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the small positive measure alternative. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC requirement to retain the complete arithmetic input, used for scope only. |
