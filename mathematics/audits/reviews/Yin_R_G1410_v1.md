---
author: Yin
---

# Review of the Salem limits at the Pisot seed two

<a id="finding"></a>
## The limit set, its realization and its least member

At 2026-12-11 08:03 UTC an agent for Yin independently reviewed all five sections of the proposed G0147 v156, including the sharp lower limit.
The reviewer received the candidate and review scope without its proof-development dialogue, an author explanation of the proof or an earlier finding on this candidate.
The reviewer did not develop the proof and checked the final construction against the four circle defects and the regular-family identity.
The fixed-delay classification, the compact exclusions, the limit two at growing delays and the sharp lower limit \(\rho\) follow under the stated seed and Salem hypotheses.

Near two, a nonlinear positive Pisot number of norm two is excluded by the bound \(20/9\), and a reciprocal Pisot unit would have integral quadratic trace tending to \(5/2\).
The disk normal-family bound applies to every remaining minimum after removal of the pole at \(1/\theta_i\), regardless of the value of \(b\).
The integral coefficients of \(R_i\) eventually stabilize at each fixed index on the extracted subsequence, giving integral coefficients of \(A\) since \(\theta_i\to2\).
The radial and winding estimates give \(0<b\le 2(\theta_i-\theta_i^{-1})\), leaving the three indicated integer slopes.
For \(b=3\) the disk automorphism forced by equality has the forbidden quadratic coefficient on multiplying by \(2-z\).
For \(b=2\) the existing coefficient classification uses only the two initial coefficients and the disk modulus bound, so it applies on either approach to two.
For \(b=1\) the top autocorrelation and the strictly smaller nonconstant Fourier coefficients rule out square sums four and five.
The remaining three-term case has the stated sine defect, negative near zero for the minus choice and negative at \(3\pi/(2k-1)\) for the plus choice when \(k\ge3\).
Direct multiplication gives the four listed defects, whose circle zeros all have finite order.

The removed factor \(f_i^*/(1-\theta_i z)\) is zero-free throughout the open disk.
Rouché's theorem with \(0<t<1\) counts one disk zero of the contracted limiting polynomial.
Local stability of zeros with multiplicity therefore permits at most one strict disk zero after \(t\) increases to one, irrespective of any boundary zeros.
At a circle zero of \(H\) the equal moduli give a zero of its defect, hence a root of unity.
The actual-degree reversal is monic because \(H(0)=1\), and the irreducible factor of a positive exterior root has no torsion conjugate.
This proves that each reciprocal \(1/s\) is Pisot with degree at most \(h+2\).
For \(h_i\to\infty\), local boundedness makes \(z^{h_i}A_i\) tend locally uniformly to zero, and the unique zero near \(1/2\) must be the reciprocal of the Salem root by the winding count.
At fixed delay the same count identifies the one possible interior zero, and value one at zero prevents its convergence to zero in either delay case.
The eventually applicable uniform interval gap excludes Salem outputs tending to one since their full-return multiplicative measure equals their exterior root.
These arguments give the subsequence and compact exclusions for a common neighborhood over all delays, including exclusion for each fixed Salem output since a Salem number is neither two nor Pisot.
For seed two itself at delay one, direct substitution gives a reciprocal quadratic and \(z^2-1\), neither with a Salem root.

For the general construction \(p>\max(\deg A,1)\) ensures both paired polynomials are monic with constant one.
The contraction and the simple zero of the local limit \(1-2z\) give a unique simple real disk zero of \(Q_p\), different from \(1/2\) since \(A(2)\ne0\).
Equality of the moduli on every circle zero forces a torsion zero by the computed defects, so the irreducible factor of the exterior root of \(A_p\) has all its other conjugates strictly inside.
Kronecker's theorem applies to every other monic factor because all of its roots have modulus at most one and its constant coefficient is a unit.
Removing such factors preserves the off-circle zeros of the return with a possible change of sign since each cyclotomic cofactor equals its reversal up to sign.
Expansion gives exactly \(H+\nu z^{p+h}H(1/z)\), whose positive zero moves away from \(s\) when \(H(1/s)\ne0\).
The minimum of the corresponding exterior root must include the unique interior reciprocal by its unit norm.
The only possible non-Salem case is quadratic, and the discreteness of the integral traces \(\beta+\beta^{-1}\) excludes this case eventually for a sequence converging to but never equal to its limit.
The seeds likewise admit a distinct subsequence because they converge to but never equal two.

For the reciprocal coincidence \(H(s)=H(1/s)=0\), the Laurent defect can vanish in \((0,1)\) only at the smaller root of \(3-z-z^{-1}=0\).
Substitution singles out \(A=1-z,\ h=1,\ \nu=-1\).
For the second regular family the strict boundary inequality for \(P_m\) gives its unique exterior root, and the squared defect gives the upper bound of one exterior root for \(F_m\) by contraction at fixed degree.
At a circle zero of \(F_m\) the vanishing of \((z^m+1)(z-1)\) again proves torsion.
The local limit of \(F_m^*\) and \(F_m(2)\ne0\) now give distinct Pisot seeds on extraction.
Expanding \(F_m^*-zF_m\) yields the displayed expression and its nonzero value \(s^m(1-s^2)\) at the fixed root.
The same local zero count, cofactor removal and quadratic exclusion give genuine Salem outputs tending to this exceptional value.
The progression theorem applies to the nonreciprocal tail of a constructed seed family and permits delays chosen strictly increasing with error tending to zero, realizing the remaining limit two.

For the negative sign positivity of \(A\) locates the unique zero below \(1/2\).
For the positive sign evaluation of \(H_{h+1}\) at the existing zero of \(H_h\) gives a strict negative value, so the reciprocals strictly increase after the first successful delay.
The four first such delays are \(3,1,1,2\) in the order of the four numerators.
The factorizations at these delays yield respectively \(\varphi,\rho,\varphi,\rho\), and the preceding lower delays contribute only boundary zeros.
The cubic \(x^3-x^2-1\) increases for \(x>1\) and takes the values \(-1\) and \(\varphi-1>0\) at \(1,\varphi\), so \(1<\rho<\varphi<2\).
Compactness away from one and the interval gap then exclude all outputs below each fixed \(t<\rho\) sufficiently near the seed two, while the delay-one construction for \(1-z^2\) realizes \(\rho\) as a limit.
The conclusion concerns limits with seeds approaching two and supplies no global lower bound of \(\rho\) for Salem numbers.
The review used the established project inputs and the stated classical theorems at their documented interfaces, without a new inspection of the source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Limit classification](../../claims/Yin_C_G0147_v156.md#limits) | Full fixed- and growing-delay assertions, degree bound, sharp endpoint, compact and fixed-Salem exclusions, and scope at the seed two. |
| [Finding](#finding) | [Four possible numerator limits](../../claims/Yin_C_G0147_v156.md#numerators) | Unit reduction, normal-family extraction, three slopes, coefficient restrictions and all four circle defects. |
| [Finding](#finding) | [Zeros of the limiting return](../../claims/Yin_C_G0147_v156.md#necessity) | Zero-free division, contraction, winding, positive Pisot limits, escape and exclusion at one. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0147_v156.md#attainment) | General and exceptional seed constructions, torsion on the circle, distinct genuine Salem outputs and realization at increasing delays. |
| [Finding](#finding) | [Least possible limit](../../claims/Yin_C_G0147_v156.md#least) | Both signs, first interior zero for each numerator, subsequent monotonicity, strict comparisons, neighborhood exclusion and attainability. |
| [Finding](#finding) | [Reduction for seeds near two](../../claims/Yin_C_G0147_v153.md#limits) | Both approaches, norm and reciprocal exclusions, positive bounded slopes and disk-normalized convergence with coefficient stabilization. |
| [Finding](#finding) | [Seed interval and gap](../../claims/Yin_C_G0147_v153.md#interval) | Every sufficiently near seed is covered by the same all-delay gap for either sign. |
| [Finding](#finding) | [Zero linear coefficient](../../claims/Yin_C_G0147_v150.md#endpoint) | Integer-coefficient classification for constant term one, linear term zero and the specified disk modulus bound. |
| [Finding](#finding) | [Radial trace and winding bounds](../../claims/Yin_C_G0147_v150.md#unshifted) | Positivity of the first integral trace difference and bound from the sum of the interior logarithmic radii for units. |
| [Finding](#finding) | [Norm-two separation](../../ledger/Yin_L_G0462_v113.md#nonunit) | Strict lower bound for the nonlinear positive Pisot seeds of norm two. |
| [Finding](#finding) | [Winding and exterior roots](../../claims/Yin_C_G0147_v140.md#roots) | At most two off-circle roots, reciprocal norm allocation and the discrete reciprocal-quadratic exception. |
| [Finding](#finding) | [Second regular family](../../claims/Yin_C_G0147_v145.md#regular-multiple) | The positive second perturbation with equal parameters, polynomial identity and circle defect used for the exceptional realization. |
| [Finding](#finding) | [Salem outputs on a progression](../../claims/Yin_C_G0147_v141.md#progression) | Approximation to each fixed nonreciprocal Pisot seed at arbitrarily large delays after removing its cofactor. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Monic integer factors with all roots of modulus at most one and nonzero constant term are cyclotomic products. |
