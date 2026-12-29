---
author: Yin
---

# First and later series for a weighted three-term relation

<a id="finding"></a>
## Independent review of both extractions

At 2026-12-29T08:39 UTC I found the full statement and argument of [C345 v1035](../../claims/Yin_C_G0345_v1035.md#statement) valid at SHA-256 `2F8B54611408F2C3F7200EE9F788F70857FBEC7F3B56CD572C47C9D130FA8DDA`.
Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I received the unassessed candidate and read the necessary mathematical passages before reporting my initial findings.
Only then did I consult input decisions, earlier reviews and source evidence.
I received no development discussion, defense or earlier verdict on this candidate.

In each case there is one subsequence for all fixed cutoffs, with eventual agreement allowed to start at a different index for each cutoff.
Separation is eventual for each fixed nonzero group element.
The first series admits full specialization, whereas the two corrections have the stated recovery after truncation.
The constants in the intermediate estimates may depend on the three fixed signed integers.

### Heights and Euler coefficients

For \(b_i>0\), evaluation at zero gives \(a=c\), and the coefficient at \(b_i\) in \(A_i-C_i\) is \(\kappa=b/a\).
This is a nonzero integer since the leading coefficient of \(B_i\) is one.
The scaled row against \((1,0,1)\) has determinant \(\kappa B_i\), order \(b_i\) and combined measure cost \(\mu_i+\log|\kappa|\).
Thus C917 v64 (2) gives the claimed height at \(H=Lb_i\).
Replacing \(\kappa B_i\) by \(C_i\) in the maximum costs at most \(\log 2\).
The Euler quotient \(C_i/A_i\) has unit constants and first Euler exponent \(\kappa\).

In the second case the common initial terms give \(J_i>b_i\).
The fixed support of \(P\) gives \(b_i=O_P(\|e_i\|)=o(J_i)\), including the constant support case.
The determinant of the weighted rows is \(abA_iQ_i(f_i-P_i/Q_i)\), of order \(J_i\) with leading coefficient \(ab\Delta_i\ne0\).
Both rows are integral and nonzero at zero, and their combined cost is \(\mu_i+2\log|abc|\).
Dropping the integer scalars from the maxima can only decrease the heights.
The two normalized pairs in the proof have polynomial entries with constant one and sums of measures at most \(\mu_i\).
Their quotients have first changes \(\Delta_i\) at \(J_i-b_i\) and \(-(b/c)\Delta_i\) at \(J_i\), respectively.
Both coefficients are nonzero integers by the unit denominators, even when \(c\) does not divide \(b\).

For the first pair, removing the monomial adds \(s b_i\) to the product bound.
For the second, each sum relation costs at most the factor \((|a|+|b|)/|c|\) in bounding the relevant maximum.
This factor is at least one since \(a=c\) at positive order and \(a=b+c\) at order zero.
For either initial order \(j\) we have \(J_i/2\le j\le J_i\) eventually, so \(2Lj\ge LJ_i\) and the height at depth \(1/(2Lj)\) is \(O_{a,b,c}(\log(2L))\).

For all three Euler quotients the two radial means are nonnegative by Jensen and their sum is at most \(\mu_i\).
Thus the absolute logarithm of the modulus of the quotient has mean bounded by twice the pair height.
The product of the reflection ratios has constant one and squared distance from one in \(L^2\) at most \(e^{2\mu_i}-1\).
In particular the fixed scaling cost in the first case never enters this error.
The dyadic derivative estimate of v904 (12)–(13) applies to these bounded reflection factors and the positive frequencies of the real log ratio.
At cutoff \(Mj\) with \(j\) the first occupied order, summing the cutoffs and reversing the damping gives a polynomial of norm \(O_{a,b,c}(\log^2(2M))\) in \(L^1\).

If \(S_h\) is the sum of the magnitudes of the first \(h\) nonzero Euler exponents, the shifts in the correction through the last of these orders cost at most \(e(1+\log M)S_h\sqrt{e^{2\mu_i}-1}\) in \(L^2\).
Möbius inversion uses all needed divisors through \(M\), since a harmonic of any order at least \(j\) contributing through \(Mj\) has multiplier at most \(M\).
The ordered inequality applies even with the remaining complex tail.
For the weighted sum of the first \(h\) magnitudes with denominators \(k+1\), the error after inversion is \(O(\sqrt{\mu_i}\log^2(2M)S_h)\).
The mass \(S_h\) is at most \(h+1\) times that weighted sum.
Fixing a rank with harmonic sum exceeding twice the main bound \(C_{a,b,c}\log^3(2M)\) before taking \(i\) large allows absorption up to that rank.
Integrality excludes that rank and bounds the remaining mass by \(\exp(C'_{a,b,c}\log^3(2M))\).
For each fixed integer \(L\ge2\) take \(M=L\) in the first case and \(M=2L\) in the second.

### The scaled first series

Diagonal selection on the integer ranges stabilizes the lists, limiting weights and signs of all finite integer combinations.
Distinct classes modulo eventual equality remain orthogonal under the limiting phase law even at equal weights.
The range bounds grow as \(\exp(o(m))\) in range number \(m\), so absolute logarithmic and binomial expansion works at every positive depth.
The initial class has coefficient \(\kappa\), and the nonvanishing product excludes the value one.

For a proposed isolated zero, the tail estimate on the larger translated disk gives one finite phase neighborhood of positive limiting mass for all sufficiently large fixed truncations.
The first strict disk comparison supplies a zero of \(T_{i,L}\) and a positive lower bound on the smaller boundary.
At depth \(\tau/b_i\), \(0<\tau<\min(1,s_0/2)\), the common analytic denominator has bounded central log modulus by the height estimate.
The order of \(-\kappa B_i+A_i T_{i,L}\) is at least \(Lb_i\), so after division the error is bounded by \((1+C_\tau)e^{-L(s_0-\tau)}\).
For \(-\kappa z^{-b_i}B_i\), Jensen subtracts \(\log|\kappa|\) from the boundary mean.
Together with \(A_i\) this leaves at most \(\mu_i b_i/s_0\) relevant roots counted with multiplicity.
Each excludes angles of length \(O(1/b_i)\), hence the loss tends to zero even for bounded \(b_i\).
The mean central loss of the normalized \(A_i\) is bounded by the log modulus of the denominator at zero.
Selecting an admissible angle with bounded loss and using the positive disk kernel gives a common lower bound on the smaller disk.
Choosing \(L\) large and then \(i\) late makes the second comparison strict and forces an excluded root of \(B_i\).

In the cusp normalization of v1027 the two double coverings give leading terms \(J'(0)^2 q^2/16\) and \(J'(0)q^d\), where \(d>0\) is the dilation of the upper half-plane and \(q=e^{\pi i y}\).
The simple zero forces \(d=2\) and \(J'(0)=16\).
The lift to the disk agrees with the inverse germ far to the right, with the zero lift for an identically zero limit.
Boundedness and uniqueness there give continuity under phase limits.
Absolute composition followed by holomorphic continuation of each projected coefficient gives the primitive coefficient divided by 16, times its exponential weight.
Letting real depth decrease to zero in each finite orthogonal projection proves (6).
The argument stops at 256 since the scaled initial coefficient need not be a unit.

Each decomposition decreases the weight of each summand by at least one, so the finite primitive set generates the support additively.
Its minimum weight to norm ratio gives (2) by the triangle inequality.
Each primitive index is eventually at least \(b_i\), giving local finiteness of the full specialization.
For fixed \(L\), the actual prefix uses at most \(\lfloor L\rfloor\) factors per word from finitely many ranges.
The possible sums of primitives have the same length bound.
Including all Euler representations of those finitely many classes still gives a finite list by weight.
Stabilizing all equality tests preserves cancellations even at the cutoff.
Taking \(L\) strictly above the weight of any one occupied class isolates its coefficient in \(\kappa f_i\) eventually.
It therefore belongs to \(\kappa\mathbb Z\), so division gives an integral nonzero series and (6) bounds the number of primitives by \(256/\kappa^2\).
This bounds the rank and gives the asserted order limit, including exact agreement.

### The old lattice and the new directions

For the joint Euler lists, selection on the half-scale intervals retains both marked indices and all old coordinates.
The sign tests make the group of sequences torsion-free with the old lattice embedded by separation.
The Euler indices have limiting weights at least one because \(b_i=o(J_i)\).
Both series and the sums of the logarithms of their Euler factors converge absolutely at every positive depth as in v1028 (7), giving nonvanishing for all characters.
The common first order when \(b_i=0\) gives one label with two nonzero multiplicities.
If \(J_i\) is bounded on a subsequence, the old coordinates are eventually zero there, so separation forces the old lattice to be trivial.

Each actual prefix uses at most \(\lfloor2L\rfloor\) factors per word.
Combining these finitely many candidates with all words of weight at most \(L+1\) and every representation of their classes again gives a finite list.
A candidate above \(L+1\) eventually misses the actual cutoff, and exact equalities among the others stabilize.
This proves recovery through \(\lfloor LJ_i\rfloor\), including ties.
Enlarging the fixed range absorbs the finitely many old shifts of size \(o(J_i)\), so a failure of (4) at any one class would persist in the specialized identity.

At a nonzero coset the relation \(bP U_\alpha=-cT V_\alpha\) in the old Laurent domain forces simultaneous vanishing or simultaneous nonvanishing.
The first coefficient of \(V_i-1\) gives a surviving class of weight one.
For any Euler label choose a product with nonzero multiplicity there.
Its formal logarithm either witnesses a sum of support elements or requires an occupied proper divisor of the label with smaller weight.
Induction proves that the two supports together generate every label additively.
Their common image \(E\) then yields generation by the old lattice and the support of \(U\) alone.

For each regular old character the equality \(1-h_0=cT(\chi)/(aQ(\chi))\) puts the center outside both punctures.
Each old character extends by adjoining one generator at a time and taking a root when a least positive multiple is already present.
Characters of the quotient distinguish its torsion as well as its free directions, so orthogonality on the fiber separates whole cosets.
Uniform decay of the absolute nonconstant sums on this fiber supplies a common half-plane for inversion.
The lift has primitive Fourier coefficient
\[
 \frac{h_0}{\Pi'(0)}\,\widetilde\chi(g_\alpha)U_\alpha(\chi)e^{-\lambda(\alpha)t},
\]
since every nonlinear contribution would decompose the coset.
Here \(\widetilde\chi\) is any one extension and \(\Pi\) is the disk cover centered at \(h_0\).
The bounded lifts vary continuously by compactness and uniqueness on the common half-plane.
Thus the coefficient identity continues holomorphically to all positive real parts.
Finite orthogonal projections at positive depth, followed by passage to zero and the derivative bound at \(h_0\), give the stated squared estimate.

Each nonzero integral Laurent coefficient polynomial has integrable log modulus of nonnegative mean by successive Jensen inequalities retaining an extreme coefficient.
The log modulus of the center is integrable since it is a constant plus the difference of the two old log moduli.
For any \(n\ge1\) distinct primitive cosets, the geometric mean of the coefficient moduli is bounded by their root mean square.
Taking logarithms, integrating and using concavity, the mean of the logarithm of this geometric mean lies between zero and
\[
 \log\!\left(2\left(L_0+\int|\log|h_0||\,d\chi\right)\right)-\tfrac12\log n .
\]
The integral is finite and independent of the chosen subset, including for the one-point old torus.
The upper bound becomes negative for large \(n\), so there are only finitely many primitive cosets.
Weight descent now gives finite generation and torsion-freeness gives freeness.
The weight-one element is independent of the old lattice over the rationals.
Representatives on a basis give (1) and agree with the old maps on a finite old basis eventually.
They recover every fixed truncation because only finitely many representatives must agree at once.

### Source evidence and limits

I matched the mathematical texts before assessment history, with LF endings and a single final LF, to the digests in R2606, R2609, R2610, R2611 and R2616.
I used the established integral row bound and checked the changes to the earlier extraction arguments against those texts.
The comparison with v1033 concerns its absolute bound on length before cancellation under its own hypotheses.
The second extraction alone supplies neither a strict cone on the correction supports nor unrestricted specialization of the two series.

I found the recorded source identifications and applicability sufficient at the scopes below.
I accepted the normalized Mahler and Jensen conventions, the ordered inequality with arbitrary complex coefficients, the strict disk comparisons, the covering and lifting facts and the derivative estimate at the actual complex center.
I used the recorded source inspections without reopening the publications or auditing the original proofs.
I did not reprove the area estimates behind C917 v64, review the later rationality argument in v1033 or assess any Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two extractions](../../claims/Yin_C_G0345_v1035.md#statement) | Both sets of hypotheses, quantifiers, (1)–(5), rank, convergence, full first specialization and later truncations. |
| [Finding](#finding) | [Positive order](../../claims/Yin_C_G0345_v1035.md#first) | Signed scaling, heights, reflection, phases, translated zeros, (6), cone, divisibility and rank. |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_G0345_v1035.md#relative) | Orders, normalized pairs, estimates, joint group, exact transfer, weighted identities, common cosets and support generation. |
| [Finding](#finding) | [Finite rank](../../claims/Yin_C_G0345_v1035.md#fiber) | Complex center, fiber projections, logarithmic means, finite generation, rank growth and basis representatives. |
| [Finding](#finding) | [Length comparison](../../claims/Yin_C_G0345_v1033.md#statement) | Absolute length in (3) before cancellation, subject to the model assumptions and finite disagreement. |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0917_v64.md#separate) | Integral triples in (2), a zero coordinate, both determinant orders, scalar costs and variable radii. |
| [Finding](#finding) | [First model](../../claims/Yin_C_G0345_v1027.md#statement) | Comparison of signs, unit hypothesis, scale, fixed cutoffs and strength of the rank bound. |
| [Finding](#finding) | [Euler bound](../../claims/Yin_C_G0345_v1027.md#euler) | Reflection, cutoff, correction, inversion and absorption in (4) with a supplied height estimate. |
| [Finding](#finding) | [Limiting phases](../../claims/Yin_C_G0345_v1027.md#phases) | Stabilized relations, weights, convergence, limiting measure and character orthogonality in (5)–(8). |
| [Finding](#finding) | [Isolated zeros](../../claims/Yin_C_G0345_v1027.md#zero) | Uniform neighborhoods, denominator, Schwarz decay, discarded angles and both strict comparisons in (9)–(10). |
| [Finding](#finding) | [Cusp](../../claims/Yin_C_G0345_v1027.md#cover) | Double covers, positive dilation and simple cusp derivative in (11). |
| [Finding](#finding) | [Inverse projection](../../claims/Yin_C_G0345_v1027.md#bessel) | Lifting, continuity, (12)–(13) and primitive projection through the non-strict bound. |
| [Finding](#finding) | [First lattice](../../claims/Yin_C_G0345_v1027.md#lattice) | Descent, eventual orders, strict cone and finite lists with exact cancellation. |
| [Finding](#finding) | [Relative model](../../claims/Yin_C_G0345_v1028.md#statement) | Comparison of initial orders, old lattice, joint truncation and rank conclusions. |
| [Finding](#finding) | [Two Euler products](../../claims/Yin_C_G0345_v1028.md#relative) | Nonunit first coefficients, normalized presentations and common cutoff in (5). |
| [Finding](#finding) | [Joint group](../../claims/Yin_C_G0345_v1028.md#group) | Half-scale lists, simultaneous first labels, signs, old directions and absolute products in (6)–(7). |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0345_v1028.md#transfer) | Finite sums, endpoints, old shifts, common support modulo the old lattice and logarithmic recursion. |
| [Finding](#finding) | [Character fibers](../../claims/Yin_C_G0345_v1028.md#fiber) | Extensions, torsion, orthogonality and the first row of (10) with the weighted center. |
| [Finding](#finding) | [Centered projection](../../claims/Yin_C_G0345_v1028.md#bessel) | First row of (11)–(12), primitive coefficients, analytic continuation and derivative normalization. |
| [Finding](#finding) | [Laurent means](../../claims/Yin_C_G0345_v1026.md#least) | Initial argument for logarithmic integrability and the extreme coefficient lower bound. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Negative residual coefficient and integral exponents. |
| [Finding](#finding) | [Analytic cutoffs](../../claims/Yin_C_G0345_v904.md#prefix) | Reflection and derivative multipliers in (11)–(13) for the full quotient. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization on a scaled disk including shared circle zeros. |
| [Finding](#finding) | [Cusp coordinate](../../claims/Yin_C_G0345_v1025.md#lift) | Period two, correspondence on the real interval and simple zero. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, Haar probability and monomial invariance. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), center subtraction, multiplicities and circle zeros. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), pp. 3–4, integer period, complex tail and ranks starting at one. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict comparisons on the smaller boundary. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk positivity, normalization and reproduction for the harmonic loss. |
| [Finding](#finding) | [Ideal triangle](../literature/KRS11/Yin_U001.md#cover) | Section 2.3, p. 5, universal covering with three infinite orders. |
| [Finding](#finding) | [Derivative at zero](../literature/KRS11/Yin_U001.md#hempel) | Display after Corollary 2.7, p. 6, for the disk cover at any regular center. |
| [Finding](#finding) | [Inspection scope](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and coverage of the two statements. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 §1.3, Propositions 1.33–1.34, lifting and uniqueness, and ABR01 p. 123, disk Schwarz lemma. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Current integral triple estimate, including a zero coordinate. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Clarified text and scope of the Laurent mean argument. |
| [Finding](#finding) | [R2610](Yin_R_G2610_v1.md#finding) | Original Euler, phase, disk, cusp, inverse and lattice arguments and attribution of the cusp coefficient. |
| [Finding](#finding) | [R2611](Yin_R_G2611_v1.md#finding) | Nonunit Euler estimates, joint transfer, quotient characters and centered projection. |
| [Finding](#finding) | [R2616](Yin_R_G2616_v1.md#finding) | Scope and absolute constant of the length comparison only. |
