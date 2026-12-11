---
author: Yin
---

# Review of derived Pisot functions with cyclotomic first returns

<a id="finding"></a>
## Widths, two-sided realization and local stability

At 2026-12-11 08:43 UTC a separate agent acting for Yin independently reviewed all five sections of the proposed G0147 v160.
The reviewer previously inspected G0147 v150 and v155, took no part in developing v160 and received the frozen candidate without development discussion, author explanations or earlier findings on this argument.
The parametrization and width spectrum, the bounds for the limit seeds, the positive-return obstruction and both stability equivalences follow with the stated fixed-norm quantifiers.

**Reconstructing the pole from a measure.**
For a positive symmetric measure of mass \(2(q+1)\), the half-mass Herglotz kernel has constant term \(q+1\) and positive-index coefficients equal to the full moments.
Applied on \(\mathbb Z\), the integer Fourier–Stieltjes theorem gives a finite signed coset expansion.
Inverse transformation of singleton cosets gives the integral Laurent density, and the other terms are measures on finite groups of roots of unity.
Uniqueness of Lebesgue decomposition gives positivity of each part and conjugation symmetry.
Subtracting the integer coefficients of the density leaves integral periodic moments for the atomic part, including its total mass.
This proves rationality and gives a denominator dividing a binomial after reduction with constant term one.

The map \(1/(1+K)\) is a holomorphic strict disk map taking values in the right half-plane, so it is not a disk automorphism.
For \(0<r<1\) the symmetry cancels the imaginary part of the Herglotz kernel and gives
\[
             \frac{rK(r)}{1-r}
             =\int\frac{r(1+r)}{2|1-rv|^2}\,d\mu(v).
\]
Fatou's bound on the liminf is greater than one even at mass four, since \(|1-v|^{-2}\ge1/4\) and the continuous part gives positive mass away from \(-1\).
The continuous function on the left starts at zero and therefore attains one at a positive radius.
Conjugating this fixed point to zero gives derivative of modulus less than one and precludes a second disk fixed point by Schwarz's lemma.
Consequently the corresponding disk zero of \(Q\) is simple.
The common-divisor identity, \(\gcd(A,l)=1\), and \(l(0)=1\) permit cancellation only at one and preserve both constants.
The circle modulus inequality extends through cancellation by continuity, ruling out a circle zero of the reduced denominator by coprimality.
The reversal of \(Q\) is monic integral with nonzero constant term, one simple positive exterior root \(x\) and all remaining roots strictly inside.
An additional monic integer factor would have nonzero absolute constant strictly below one.
Thus this reversal really is the minimum of \(x\), including the possible linear case.
The defect is nonnegative and nonzero and its multiplicative measure is \(M(D)\), since \(|1-z|^2\), \(|l|^2\) and the squared modulus of the canceled factor have measure one.
The actual return sequences below place \(A/Q\) in the derived class required by the width formula.

**Realizing both directions and recovering the measure.**
The polynomial \(H=Q+zA\) after cancellation is a signed cyclotomic product with constant one, so its signed reversal identity applies to the entire polynomial.
Direct reversal gives \(Q_t+zA_t=H(1+s\epsilon z^{t+1-h})\) and \((sA_t)^*=Q_t\).
Any circle zero of \(Q_t\) is consequently a zero of this product and is torsion.
Shrinking the high term gives Rouché on the circle with strict domination since \(Q\) is nonvanishing there.
Passage to the limit bounds the number of strict disk zeros by one, and convergence near \(r\) gives a simple real positive zero \(r_t\) for large \(t\).
As \(A_t(r_t)\to A(r)\ne0\), the disk pole of \(A_t/Q_t\) survives and the irreducible exterior factor of \(sA_t\) is nonreciprocal.
It has no torsion conjugate and every other root of this factor is strictly inside, since all circle roots of \(sA_t\) are torsion.
Every complementary monic factor has nonzero constant and all roots in the closed disk, hence is cyclotomic by Kronecker.
This preserves the absolute norm \(q\), and reversal of the cofactor with its own constant sign gives exactly the normalized minimum quotient and matched return in the candidate.
If the minimum had positive constant, the matched polynomial would be negative at one and positive sufficiently far to its right, contradicting purity.

If \(A(x)=0\), division by the monic minimum of \(x\) gives a nonzero integral polynomial.
On the circle its modulus is at most one and strictly less on an arc because the reduced defect is nonzero there, contradicting the positive integer coefficient square sum by Parseval.
Thus \(Q_t(r)=s r^t A(x)\ne0\).
Derivatives converge uniformly near \(r\), giving \(r_t-r\sim-sr^tA(x)/Q'(r)\) and the asserted formula after taking reciprocals.
For fixed \(s\) the differences are eventually nonzero and approach zero on the indicated side.
The two choices give opposite sides, and one can extract pairwise distinct seeds on each.
The unreduced pair \(A_t,Q_t\) converges locally uniformly to \(A,Q\), which have no common zero in the disk, giving meromorphic convergence of the quotients.

Conversely the sign at one forces negative constant for a pure matched return, so the cyclotomic moment construction applies with \(G=f\).
Here \(S(0)=1+q=w\), and its moments have generating function \(w+(1-z)S\), including when the return has a triple zero at one.
Since \(1-f/C=(1+F_f)/(1+zF_f)\), the half-mass Herglotz transform is exactly \((1-z)S\).
Weak compactness at fixed mass preserves positivity and symmetry and gives integral limiting moments by convergence at each Fourier character.
Distinct seeds have distinct poles and hence give a derived function.
The strict boundary modulus loss from the Pisot compactness theorem makes the limiting density positive on an arc through the stated real-part identity.
The rational transform therefore recovers the same \(F\) by inversion and uniquely determines its measure by its moments.
Conversely every proposed \(D\) can be completed by the point mass at one of nonnegative integer mass \(2(q+1)-[z^0]D\), including zero.
This verifies both inclusions in the width spectrum.

**Sparsity and positive returns.**
The ordered integer-frequency Littlewood inequality applies to all nonzero coefficients of \(D\), even at negative frequencies, with \(L^1\) norm equal to its mean.
It bounds the term count by a function of \(q\), and each coefficient is at most the same mean in absolute value.
On a finite cyclic group covering the atomic support, the normalized Fourier transform of the integral moment sequence of \(\sigma\) consists of its positive atom masses, with norm \(\sigma(\mathbb T)\le2(q+1)\).
A bounded signed coset expansion therefore gives the claimed length bounds on the denominator product and the cleared numerator, including an empty product when \(\sigma=0\).
The nonnegative-index moments of \(D\) contribute a bounded-length polynomial and the correction at zero is bounded at fixed \(q\).
Passing from the resulting unreduced \(Q_0\) to \(Q\) removes only factors of the binomial product and a possible power of \(1-z\).
Reversal preserves length, and the monic reversal of \(Q\) is the actual minimum of \(x\).
Its cyclotomic multiplier thus works for every delay and both signs, since signed reversal gives at most twice the bounded term count for a multiple of the return with unchanged measure.
The resulting gap depends only on the original \(q\), even when \(|N(x)|\) differs from \(q\).

For a shrinking positive first-return sequence at fixed \(q\), the fixed-norm moment theorem first gives the same admissible \(\mu\).
If its width is strictly below \((1+\sqrt{17})/4\), its nonzero integral symmetric defect has outer coefficients of absolute value one by the integer leading-coefficient bound and \(w<2\).
For either sign, choosing \(t=n+\deg_+\Delta\) realizes that signed first discrepancy at every sufficiently large \(n\), by the unit constant denominators in the difference formula.
Boyd's uniqueness at a late first discrepancy pertains to this fixed limiting function, and both permitted departures already have the constructed cyclotomic returns.
Every approximating actual quotient has a first discrepancy since its boundary modulus is one and the derived function has strict modulus loss on an arc.
The discrepancy index tends to infinity by integrality, so strictly positive returns cannot approach a function of strictly subthreshold width.
Across all \(q\), shifting \(D\) gives an ordinary integral polynomial of the same measure and hence \(\Lambda\le W\).
For each integral \(P\) of strictly positive logarithmic measure the squared-modulus density has width \(M(P)^2\) and is allowed for some \(q\) depending on its coefficient square sum, giving \(W\le2\Lambda\).

**Local stability and finite agreement.**
Multiplication of \(1+zF_i\) by \(1-\theta_i z\) removes the seed pole and precisely tracks the zeros of the matched polynomial in the disk, since \(f_i^*/(1-\theta_i z)\) is zero-free there.
Near \(1/x\) the boundary of a fixed small disk lies in the region of ordinary uniform convergence.
The maximum modulus principle extends convergence of the removable products across this disk.
Their limit \(H/(Q/(1-xz))\) has no disk zero, so no strict interior return root can stay in a fixed closed subdisk along a subsequence.
The reciprocal pair count bounds the multiplicative measure by the inverse of the unique interior radius when a pair exists, giving convergence to one.
The nonpure quadratic option has integral reciprocal trace at least three, so sufficiently late nonpure outputs have a Salem exterior root.
Any fixed-\(q\) failure of the uniform positive gap yields a sequence of nonpure matched returns with measures tending to one, bounded seed parameters and a derived limit of the type just parametrized.
For the opposite sign the exterior root exceeds the nonreciprocal seed, and Pisot numbers have a uniform lower bound greater than one.
The latter fact also follows directly from the closedness of the Pisot set in \(\mathbb R\) and its exclusion of \(1\).
In the other direction failure of the stated neighborhood condition gives a convergent nonpure sequence by metrizability of local meromorphic convergence with the pole parameter.
The preceding continuity of the matched measures then rules out a fixed positive gap.

The explicit \(x_q\) from the fixed-norm theorem is strictly below \(q+6\), leaving room for both sets of approximating seeds at the same derived function.
Thus a shrinking sequence and the pure approximants contradict any proposed finite separator by eventual agreement of the integer Taylor coefficients through each prescribed order.
Conversely mixed pairs in that bounded range with common prefix lengths tending to infinity have simultaneous subsequential limits by bounded-pole compactness.
Their germs agree at every index and determine the same meromorphic function and pole parameter.
If a fixed seed recurred infinitely on either side, its inner quotient would be isolated in the class and force both sides eventually to coincide on that subsequence, contradicting different purity.
A further subsequence of distinct pure seeds therefore realizes a pure derived function, and the nonpure partners have measures tending to one by the preceding argument.
The separator is asserted for each fixed \(q\), and neither implication produces an effective prefix length.
This review checked the indicated source theorems at their recorded statement and applicability depth and the local mathematical deductions at the interfaces below.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Width spectrum](../../claims/Yin_C_G0147_v160.md#spectrum) | Fixed norm, distinct bounded seeds, both directions of the spectrum, two-sided realization, positive-return obstruction, limit-seed gap and global infima. |
| [Finding](#finding) | [Parametrization](../../claims/Yin_C_G0147_v160.md#parametrization) | Integral measures, reduced denominator, unique simple positive disk zero, limit minimum, circle conditions and exact width. |
| [Finding](#finding) | [Both approaches and converse](../../claims/Yin_C_G0147_v160.md#completions) | Cyclotomic return, norm and sign of the minimum, nonzero displacement on each side, converse and independent realization of every listed density. |
| [Finding](#finding) | [Limit seeds and obstruction](../../claims/Yin_C_G0147_v160.md#consequences) | Bounded lengths at fixed norm, all-delay gap, strict width threshold, and both inequalities for the infima when the norm varies. |
| [Finding](#finding) | [Local and finite tests](../../claims/Yin_C_G0147_v160.md#stability) | Continuity of matched measures, eventual Salem factors for nonpure outputs, neighborhood characterization, bounded cutoff and both directions of the finite-prefix equivalence. |
| [Finding](#finding) | [Integer Fourier–Stieltjes transforms](../literature/San20/Yin_U001.md#fourier-stieltjes) | Corollary 12.4 for \(\mathbb Z\), with singleton cosets and positive-index periodic contributions after Lebesgue decomposition. |
| [Finding](#finding) | [Fixed-norm integral moments](../../claims/Yin_C_G0147_v157.md#density) | Limiting positive measure and density, matched sign, compact pole parameters and rational transform for strictly positive shrinking measures. |
| [Finding](#finding) | [Pisot compactness and isolation](../literature/BM96/Yin_U001.md#bm96-u001) | Rational class conditions, strict boundary loss for derived quotients, bounded extraction, continuity of the pole, isolation of actual inner quotients and closedness of Pisot numbers. |
| [Finding](#finding) | [Width from the boundary defect](../../ledger/Yin_L_G0462_v116.md#width) | A single simple disk pole, no remaining circle pole, Jensen normalization and common cyclotomic factors. |
| [Finding](#finding) | [Kronecker classification](../literature/Smy08/Yin_U001.md#smy08-u001) | Monic integral complementary factors with nonzero constant and all roots in the closed disk. |
| [Finding](#finding) | [Cyclotomic first-return moments](../../claims/Yin_C_G0147_v142.md#moments) | Positive symmetric measure, endpoint multiplicity, periodic integer moments and mass \(2(1+q)\) at \(G=f\). |
| [Finding](#finding) | [Ordered-frequency Littlewood bound](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and integer-frequency normalization, giving support bounds from a fixed upper bound on the mean of a nonnegative integer Laurent polynomial. |
| [Finding](#finding) | [Finite coset expansion](../../claims/Yin_C_G0147_v83.md#period) | Fourier norm on the actual finite period, signed residue classes and bounded coefficient lengths on clearing denominators. |
| [Finding](#finding) | [Sanders's finite group theorem](../literature/San20/Yin_U001.md#san20-u001) | Uniform coset count as a function of the Fourier algebra norm for the integer-valued atomic moment sequence. |
| [Finding](#finding) | [Fixed-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 applied to bounded-term integer multiples of nonzero completions of the limit minima. |
| [Finding](#finding) | [Narrow Boyd branches](../literature/Boy78/Yin_U001.md#narrow-branches) | Only strict width below the given threshold, sufficiently late unit departures and uniqueness of the continuation at each sign for a fixed function. |
| [Finding](#finding) | [Reciprocal pair and sign](../../claims/Yin_C_G0147_v76.md#completion) | Opposite-sign positive exterior root, matched pair count and the discrete quadratic alternative. |
| [Finding](#finding) | [Pisot lower bound](../../claims/Yin_C_G0914_v8.md#radii) | The plastic-number lower bound used in the cited construction, with the needed general separation from one also following from the cited closed Pisot set. |
| [Finding](#finding) | [Bound on positive-return seed limits](../../claims/Yin_C_G0147_v157.md#minimum) | Explicit upper bound \(x_q\) for every cluster parameter at fixed \(q\), strictly below the cutoff \(q+6\). |
