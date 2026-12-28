---
author: Yin
---

# Rigidity from integral images of even powers in the equal embedding metric

<a id="finding"></a>
## Independent finding on C957 v6

At 2026-12-28T07:28 UTC I found the full [statement and argument](../../claims/Yin_C_G0957_v6.md#statement) valid at their stated scope.
I reviewed for Yin as a separate agent with no role in developing the proof.
The input from the origin through the induction had SHA-256 `3585C0BCCF288032691CCB1CBDCCF09B63BE9245489ACD1AECDCA30A47EAFFBC` before assessment.
I formed and reported my initial findings from this text and mathematical inputs before reading earlier assessments, reviews or the cited strategy passages.
I received no development discussion or defense.

The conclusion holds uniformly for sufficiently small positive total logarithmic measure under the stated degree, reciprocity, power and real trace hypotheses.
In particular the threshold is independent of the rational isometry.
For any sequence with measure tending to zero, bounded degree on a subsequence would bound all coefficients there by the binomial bounds times \(e^\mu\), leaving only finitely many positive measures.
Thus we may impose every fixed lower threshold on \(n\).
A failure of uniformity would itself give a sequence of counterexamples with \(\mu\to0^+\).

### The rational action

The conjugate-compatible embedding vectors span a real form of \(\mathbb C^{2n}\), as follows from the invertible power evaluation matrix.
Their Hermitian inner products are real, so polarization and complex extension give unitarity.
Applying \(g\) to \(P_cBP_c^{-1}=B^{-t}\) and conjugating by \(P_g\) gives the same equality for \(gcg^{-1}\).
Inverse transpose commutes with permutation conjugation and squares to the identity.
This gives exact commutation for every even word.

Every trace is real, so conjugation fixes all inverse pairs as sets.
Distinct roots cannot have torsion quotient since some power would then have fewer conjugates.
Thus the alternating actions of C345 v270 apply to the \(n\) inverse pairs at the original degree \(2n\), with measure ceiling one.
In C926 v45 the reflected energy at depth \(1/(2n)\) bounds the even Poisson sum at radial parameter \(e^{-1/\sqrt{2n}}\) by \(O(n\sqrt{\log n})\).
All but \(O(\sqrt n)\) real roots contribute at least \(\sqrt{2n}/3\) each by the total radial cost \(2\mu\).
Consequently there are \(O(\sqrt{n\log n})\) real pairs, fewer than the size of one block.
There is at least one such pair by positivity of the measure.
A three-cycle on a mixed triple changes the set flipped by \(c\) in exactly two positions, independently of lift signs.
Normality and transitivity then give all within-block double flips as even words.

A double flip through one given pair can avoid any other, including one in its own block.
This separates the antisymmetric characters from each other and from the trivial character.
The vector \(\delta\) is nonzero at every embedding, and its image is antisymmetric, so its coordinate ratios are the conjugates of one element of \(F\).
Real unit modulus forces that element to square to one.
The sign normalization preserves every integrality assumption.
The restricted metric on \(F\) is twice the trace pairing.
Both half-sums in the reduction are integral by subtraction and their inner product is zero by equality of norms.
The integral element \(T1\) has mean square one and absolute norm at least one, so equality of the arithmetic and geometric means forces its square to be one.

### Bounds independent of the exponent

In C926 v18 the single separable unit list has length \(2n\), starting exponent one and total measure \(\mu\).
Thus the lower estimate uses exactly depth \(1/n\).
The upper estimate (4) applies at both depths above since the discriminant has absolute value at least one.
I checked the lower bound through the prime average, including the disjoint powered lists by equality of degrees and distinct positive measures.
The coefficient congruence gives a resultant divisible by \(p^{2n}\), and the rotation quotient is a nonzero integral determinant in absolute value before squaring.
The common interval supplies \(\gg\mu^{-2/3}\) primes, so after division the two terms bounding a positive constant are of orders \(A\mu^{1/3}\) and \(A^2\mu^{2/3}\) with \(A=1+E/(2n)\).
This gives (1) of v6 by comparison and by retaining a single moment for \(h\le n\).

In the angular count, \(2(m-1)\le n\) eventually and the normalized error after division by \(m^2\) is \(O(n^{-3/8}\sqrt{\log n})\).
The term \(1/m\) is \(O(t+n^{-1/4})\), including \(m=1\).
Integrating the count up to \(\log n\) costs \(O(n^{-1/4}(1+\log n)^2)\) in addition to the stated term depending on \(\epsilon\).
Taking the degree limit first therefore justifies (3) without any separation hypothesis.

The first crossing defining \(b\) has overshoot at most a factor \(e^{2L}\).
The largest summand and the sum of at most \(r\) such bounds give both endpoints in (4).
In particular \(b\to\infty\), \(9b\le n\) eventually and \((\log n)^2D(a)=O(n^{7/8}(\log n)^{11/8})=o(n)\).
For like parities all real contributions have the same positive sign.
Up to \(8b\), the two nonzero frequencies are at most \(9b\) and their combined bound is smaller than the real lower bound of order \((n/\log n)^{7/8}\).
The coincident indices give a positive squared norm since no root is torsion.
For a sum of indices at least \(8b\), the largest real contribution alone dominates \(4n\), covering also the two comparisons below \(a\).

### The polynomial and the two norm tests

The product is normalized at zero, with boundary modulus \(\prod_i\rho_i^{-1}=e^{2\mu}\).
Each pole lies strictly outside the closed disk.
For \(j>b\), \(m<n\) and \(j-2m\) equals \(a\) or \(a+1\), so all correction terms have the required earlier even indices.
The convolution kernel has integral one and absolute integral \(O(\log(2n))\).
Both \((B-B_m)/z^{m+1}\) and \(z^m B_m(1/z)\) extend holomorphically past the closed disk, giving the same order of bound throughout it by the maximum principle.
At a real pair the exterior term gains \(\rho_i^{m+1}\) and the interior term costs at most \(\rho_i^{-m}\) before the powers of \(x\) are included.
This yields the \(D(a)\) bound for either sign of \(x\).

For (8) the denominator squared is \((1-\rho_i)^2+4\rho_i\sin^2(t/2)\), bounded below by a constant times \(d^2\) since \(L\le\mu\).
The derivative numerator has modulus \(\rho_i^{-1}-\rho_i=O(\lambda_i)\).
Telescoping and differentiation therefore cost only the sum \(\mu\) times a bounded product factor.
In particular \(\|f\|_1=O(\mu(1+\log(1/\mu)))\).
For \(q=\min(d/2,d^2)\), cancellation near the kernel singularity costs \(O(\mu q/d^2)\).
The complementary integral is bounded by \(O(1+\log^+(1/d))\) and for \(d\ge\epsilon\) by \(O_\epsilon(\|f\|_1+|f(t)|)\).
Together with the global logarithmic bound this gives the required envelope uniformly in \(m\).
Both sample points have distance \(d_x\), and their prefactors have modulus one.
Equation (3) now gives (7) for all permitted indices simultaneously.

Under the earlier common sign, the neutral part of \(y-Tp_j\) has norm \(o(\sqrt n)\).
The norm of \(p_j\) is \(O(\sqrt n)\), so squaring costs only \(o(n)\) in (10).
On real coordinates the same identity gives \(|y_i|\ll\sqrt n+e^{j\lambda_i}\).
For each required norm, the real pairs therefore contribute \(O(r\log n+2n\mu)=o(n)\) in positive logarithms, even at the last exponent.
These estimates use the exact earlier sign and incur no accumulation over the induction.

Above each neutral pair, \(y_i\) is real and the antisymmetric part is purely imaginary, so \(t_i=1+(y_i^2-(\tau_j)_i^2)/4=1+w_i(w_i-(\tau_j)_i)\).
The norm of the nonzero integral image \(v\) counts one factor \(t_i>0\) per neutral pair.
Thus the sum of \(t_i-1-\log t_i\) is nonnegative and \(o(n)\).
Subtracting \((\sqrt{t_i}-1)^2\) leaves \(2(\sqrt{t_i}-1-\log\sqrt{t_i})\ge0\), which justifies the subsequent Cauchy–Schwarz bound.
For the second norm there is one factor \(|t_i-1|\) per neutral embedding of \(F\).
Their mean tends to zero, so their product is eventually at most \(2^{-(n-r)}\).
The real factors contribute at most \(e^{o(n)}\), forcing the integral element \(w(w-\tau_j)\) to vanish.

### The group and the scope of comparison

The even member of \(\{b-1,b\}\) lies in \([a,b]\) eventually.
It connects all initial signs needed for induction, then each new even index through \(2n-2\).
Comparison with \(8b\) includes \(j=0\).
The degree of \(\alpha^2\) forces \([\mathbb Q(\tau_2):\mathbb Q]\ge n\), hence equality and generation of \(F\).
Starting with \(\tau_0=2\), the recurrence is triangular with unit leading coefficients in positive degrees.
The common sign on \(F\) and the normalized action on \(\delta F\) yield exactly the four asserted maps after restoring the overall sign.

Every linear isometry of the order extends rationally and satisfies the integral-image test.
Conversely \(\alpha^{-1}\in\mathbb Z[\alpha]\) and inversion permutes embeddings, giving the converse inclusion.
For the left product \(UA\) in S39, the two scalar choices preserve every eigenvalue modulus and \(JAJ=A^{-1}\) gives measure zero for the other two choices.
This comparison requires no strict record.
It leaves open the test with only integral characteristic polynomial and gives no completion finding on Lehmer's problem.

### Source evidence and limits

I checked the selected decisions and applicable independent findings for the two C926 inputs and the alternating partition after my initial inspection.
I used the existing review of the deeper block estimates and primitive group exclusions, including the separate check of the classical case in R1852.
I did not re-audit those antecedent proofs or the original external works.
For attribution, the [recorded Garcia, Mashreghi and Ross formula](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) in arXiv v2, p. 14, (7.2)–(7.3), gives the boundary logarithmic derivative with the same zeros.
Multiplication by the normalization constant leaves that derivative unchanged.
The sampling and remainder estimates are local deductions.
I found no unresolved source issue for the mathematics used here.
I checked the stated attribution against the cited task and strategy scope without inspecting the draft or independently reconstructing the division of authorship.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0957_v6.md#origin) | Research context and stated division of contributions, subject to the limits above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0957_v6.md#statement) | Power degrees, real traces, total measure, equal weights, integral images and the full order group. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0957_v6.md#reduction) | Exact permutation conjugation, characters, rational sign, trace metric, half-sums and the image of one. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0957_v6.md#angles) | Reflected moments, real pairs, degree growth, both directions on the circle and the order of limits in (1)–(3). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0957_v6.md#window) | First crossing, rounding, both parity classes, zero frequencies and strict positivity throughout (4)–(6). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0957_v6.md#polynomial) | Earlier even terms, reversal, Taylor remainder, kernel cancellation and uniform sampling in (7)–(8). |
| [Finding](#finding) | [Integral norms](../../claims/Yin_C_G0957_v6.md#integer) | Neutral and real estimates, integrality, multiplicities and the two norm arguments giving (9)–(10). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0957_v6.md#induction) | Initial and final indices, trace basis, four maps and both outcomes for the product with multiplication. |
| [Finding](#finding) | [C926 v45 hypotheses](../../claims/Yin_C_G0926_v45.md#statement) | Constant positive ceiling, original degree and the fixed-label case. |
| [Finding](#finding) | [C926 v45 coordinates](../../claims/Yin_C_G0926_v45.md#proof) | Power basis, permutation convention and rational covariance (4). |
| [Finding](#finding) | [C926 v45 conjugation](../../claims/Yin_C_G0926_v45.md#diagonal) | Even words and the specialization of (5) with both diagonal factors equal to the identity. |
| [Finding](#finding) | [C926 v45 inverse pairs](../../claims/Yin_C_G0926_v45.md#labels) | Singleton compression, quadratic trace fibers and block size. |
| [Finding](#finding) | [C926 v45 fixed labels](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Real count, mixed triples and support of every within-block double flip. |
| [Finding](#finding) | [C926 v45 decision](../../claims/Yin_C_G0926_v45.md#decision-rank-over-inverse-pairs) | Selected proof and review for these inputs only. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | One orbit starting at exponent one, nontorsion unit and full degrees. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected moments and (1) with list size twice the trace degree. |
| [Finding](#finding) | [C926 v18 scales](../../claims/Yin_C_G0926_v18.md#scales) | Positive kernel comparison and integration used for the single orbit. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Damped distance, mixed resultant and (4) at inverse degree and twice inverse degree. |
| [Finding](#finding) | [C926 v18 rotation](../../claims/Yin_C_G0926_v18.md#rotations) | Single-orbit factors in (5) and the nonzero determinant. |
| [Finding](#finding) | [C926 v18 prime average](../../claims/Yin_C_G0926_v18.md#primes) | Single-orbit resultant floors, interval, cross terms and measure exponent. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selected single-orbit proof and review. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at starting exponent one only. |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | Elementary count in the first paragraph only. |
| [Finding](#finding) | [C345 v270 action](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion with two roots per label at bounded measure. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Block count and independent alternating actions using the reviewed block and primitive inputs. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the partition proof and antecedents. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent partition coverage with classical exclusion at statement depth. |
| [Finding](#finding) | [R1852](Yin_R_G1852_v1.md#finding) | Applicable independent checks of covariance, block inputs including classical exclusion, and the fixed-label argument. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent energy verification and source scope for the single orbit. |
| [Finding](#finding) | [GMR18 boundary derivative](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) | Recorded arXiv v2 normalization and equations (7.2)–(7.3) for attribution only. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Cited research context only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure convention and distinction from the full question. |
| [Finding](#finding) | [S39 multiplication](../../strategies/Yin_S_G0039.md#mechanism) | Left product and smaller positive measure as the test under comparison. |
| [Finding](#finding) | [S39 original order](../../strategies/Yin_S_G0039.md#returns) | Equal weights and scope of the integral-image question. |
| [Finding](#finding) | [S39 comparison](../../strategies/Yin_S_G0039.md#remaining) | Totally real traces and the distinction from integrality of the output polynomial alone. |
