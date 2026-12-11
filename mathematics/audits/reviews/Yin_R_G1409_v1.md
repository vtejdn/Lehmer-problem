---
author: Yin
---

# Review of the upper endpoint for unit Pisot seeds at delay one

<a id="finding"></a>
## The seed bound, equality and the two extreme continuations

At 2026-12-11 08:02 UTC an agent for Yin independently reviewed the complete proposed G0147 v155.
The reviewer had previously inspected G0147 v150, took no part in developing v155 and received its frozen argument and assignment without development dialogue, author explanations or earlier findings on v155.
The lower and upper bounds, the conditional limiting quotient and unit first discrepancy, and the existence of distinct seeds tending to the endpoint with cyclotomic outputs follow under the stated hypotheses.

**The positive measure.**
The uniform gap in G0147 v153 excludes every seed below \(2+\eta\) once the positive excess is sufficiently small.
For the opposite sign the exterior root exceeds the seed, which rules out that sign on the same tail.
For the matched sign, the root-count argument gives a simple positive exterior root \(\tau\), its simple inverse \(s\) and no further off-circle roots.
At unit norm the earlier Schur estimate has \(D=(1+1/\theta)(\theta-1)=\theta-1/\theta\), so the seeds remain in a bounded interval.
Each fixed seed gives at most two fixed measures, hence has finite occurrence along the sequence of strictly positive excesses tending to zero.
Distinct seeds yield distinct signed quotients through their distinct disk poles.
Boyd and Mauldin's compactness and derived-set criteria at bounded pole parameter therefore give a rational limit with the claimed simple interior pole, real integral Taylor coefficients and strict boundary modulus loss on an open arc.

Multiplication by \(b_r\) cancels the simple pole of \(F_i\) at \(r=1/\theta_i\) and leaves exactly the \(\deg f_i-1\) interior zeros of \(f_i\).
The equation \(-sF_i(s)=1\) fixes \(s\) under the degree-\(\deg f_i\) disk map \(h\) because \(s\ne r\).
At a circle fixed point, conjugation taking \(s\) to zero preserves the angular derivative and the conjugated product has a zero at zero and at least one further Blaschke factor.
Its angular derivative there is the sum of one and strictly positive Poisson kernels.
It follows by the quotient rule for phases that each circle pole of \(J\) is simple with positive kernel coefficient, and the multiplier \(T-2\operatorname{Re}\xi\) is positive.
The simple disk pole at \(s\) is canceled and \(J(0)=1,\ J'(0)=-2\) give removal at zero and \(K_i(0)=T/2+1\).
After the surviving kernels are removed the rational remainder is analytic through the closed disk with zero real part on the circle.
This gives the positive representing measure with the stated mass and real moments.

At \(T=2\) the identity for \(K\) follows by clearing \(1+zF\) in the germ at zero.
Uniformly bounded masses give compactness of the positive transforms, so this germ determines the transform throughout the disk.
Its Taylor coefficients are integral by stabilization of the quotients at zero.
Twice its representing measure has mass four and Fourier coefficients \(a_n\), including the factor two in the kernel expansion.
On an open arc of strict modulus loss away from \(1\), the real part of \((1-zF)/(1+zF)\) is strictly positive and the extra factor \(|1-z|^2\) preserves this.
Equality in \(|a_n|\le4\) for \(n>0\) would require a constant value of \(z^n\) almost everywhere for this measure, which is impossible on that arc.

**Eliminating moments of absolute value three.**
Multiplication by \(|1-\epsilon z^j|^2\) gives an even positive measure of mass \(8-2\epsilon a_j=2\) with integer Fourier coefficients and an absolutely continuous part positive on an arc.
This last property ensures that no nonzero Laurent polynomial vanishes almost everywhere, the support hypothesis in the mass-two classification.
Its three possible densities have the normalizations in the candidate.
A density equal to one or two would force a nonintegrable inverse-square singularity in the continuous part of the original measure at each zero of the multiplier.
For the remaining density, finiteness similarly requires the numerator binomial to vanish at every zero of the denominator binomial.
Simple distinct zeros and unit leading coefficient give integral division, and both binomials have Mahler measure one.
Consequently the continuous density of the original measure is \(|P|^2\) almost everywhere with \(M(P)=1\), irrespective of possible atoms at the zeros of the multiplier.

Rationality supplies a deterministic linear recurrence on a tail for the bounded integer coefficients of \(K\).
The finite state space then yields an eventually periodic series.
The normalized denominator \(l\) of the reduced integral presentation divides a binomial and has measure one, including the polynomial case \(l=1\).
Writing \(X=(1-z)l\), the difference \(|X-zk|^2-|X-k|^2\) equals \(2|1-z|^2\operatorname{Re}(k\bar l)\).
Since \(\gcd(k,l)=1\) and \(Q+zA=(1-z)^2l\), every common factor in \(A,Q\) is supported at one.
The defect therefore has measure one both before and after cancellation, from \(|1-z|^2|l|^2|P|^2\) on the circle.
The reduced denominator of \(F\) has exactly one simple disk zero and no circle zero by the derived Pisot representation.
The fixed-function width formula and the width-one completion theorem supply bounded-term cyclotomic multiples on this extracted sequence.
Signed reversal gives an integer multiple of each matched completion with bounded term count and the same measure, contradicting the fixed-support gap even when the bound depends on the extracted function.
This rules out either sign of three at every fixed positive index.

**Equality and the actual endpoint seeds.**
At the simple seed pole \(r=1/x\) the rational expression for \(K\) has the removable value \((1-r)/r=x-1\).
Summing the upper estimate \(a_n\le2\) with positive weights \(x^{-n}\) gives \((x-2)^2\le3\).
At upper equality the sum of \((2-a_n)x^{-n}\) is zero, hence each \(a_n=2\).
Inversion of \(K=2/(1-z)\) gives the displayed \(F_0\), whose coefficient of \(z\) is six.
Meromorphic compactness gives convergence to the unique limit along the whole sequence when the seeds converge to the endpoint, and the first discrepancy indices tend to infinity by integrality and the strict boundary loss of \(F_0\).

For this numerator and denominator \(Q+zA=(1-z)^3\), so they are coprime since \(Q(1)=-2\).
The defect \(2(1-z)^2(1-1/z)^2\) has measure two and lowest nonzero exponent \(-2\) with coefficient two.
The two distances from the coefficient of the limiting germ to Boyd's interval endpoints tend to two, giving an eventual absolute integer discrepancy at most two.
For a feasible extreme value one endpoint distance tends to zero and the other tends to four.
The stated recurrence gives a next interval of length tending to zero, and \(4uv/(u+v)\le u+v\) gives nonincrease thereafter, with the terminal case already unique.
A sufficiently late first departure of either extreme sign therefore has at most one integral continuation.

With \(t=n+2\), the unit constant terms of \(Q,Q_t\) give exactly \(2s\) as the first discrepancy at index \(n\) of \(A_t/Q_t\).
On the circle \(Q\) is nonvanishing and dominates every strictly shrunken high term by the defect inequality.
Rouché followed by passage to the unshrunken term bounds the number of disk zeros of \(Q_t\) by one, counting multiplicity.
Local convergence around \(2-\sqrt3\) forces one simple real positive zero \(r_t\) there, with \(A_t(r_t)\ne0\).
The monic unit polynomial \(sA_t\) thus has unique exterior root \(1/r_t\).
If its irreducible factor containing \(1/r_t\) had a circle root, complex conjugation would give a shared root with the reversed factor and irreducibility would force reciprocity.
That would also give a zero at \(r_t\), contradicting \(A_t(r_t)\ne0\).
Thus the exterior root is indeed a nonreciprocal Pisot unit and the other monic factors are cyclotomic by Kronecker.
Reversal of the cyclotomic cofactor multiplies it by its constant sign, so \(A_t/Q_t\) is the normalized quotient of this actual seed.
Along either sign the changing first discrepancy index distinguishes both quotient and seed, and \(1/r_t\) tends to \(2+\sqrt3\).
Finally \(A(1/z)+zQ(1/z)=-(1-z)^3/z^2\) gives exactly \(Q_t+zA_t=(1-z)^3(1-sz^{t-2})\).
Removing the cyclotomic cofactor and the constant sign yields the matched delay-one polynomial, with measure one.
Hence actual seeds realize both extreme departures, but their unique continuations cannot occur in the sequence of strictly positive excesses, leaving only discrepancies of size one there.
The existence of shrinking strictly positive outputs with seeds tending to the upper endpoint remains open.
This review checked the applications of the cited established theorems using the recorded source inspections and rederived the delay-one identities and continuation arguments above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Seed interval and endpoint](../../claims/Yin_C_G0147_v155.md#interval) | Both signs, all cluster points, uniform lower margin, upper endpoint, unique limiting germ, unit discrepancy and actual measure-one examples. |
| [Finding](#finding) | [Positive measure](../../claims/Yin_C_G0147_v155.md#measure) | Sign reduction and extraction, degree of the disk map, positive weights, normalization, germ and nonzero continuous density. |
| [Finding](#finding) | [Large moment](../../claims/Yin_C_G0147_v155.md#moments) | Both signs at every index, mass two, singularities of the density, integral denominator, reduced defect and exclusion by width one. |
| [Finding](#finding) | [Equality and departures](../../claims/Yin_C_G0147_v155.md#endpoint) | Sharp series estimate, whole-sequence uniqueness, exact width, interval uniqueness, seed identification and cyclotomic delay-one output. |
| [Finding](#finding) | [Uniform interval near two](../../claims/Yin_C_G0147_v153.md#interval) | Both signs at delay one on the full open seed interval \(1<\theta<2+\eta\). |
| [Finding](#finding) | [Schur upper estimate](../../claims/Yin_C_G0147_v76.md#endpoint) | Uniform boundedness for small strictly positive excess at norm one, where \(D=\theta-1/\theta\). |
| [Finding](#finding) | [Both signs and exterior root](../../claims/Yin_C_G0147_v76.md#completion) | Opposite sign exceeds the seed and matched positive excess has one simple positive exterior root and its inverse. |
| [Finding](#finding) | [Compactness of Pisot functions](../literature/BM96/Yin_U001.md#bm96-u001) | Distinct bounded-parameter quotients, meromorphic subsequences, simple disk pole and strict boundary modulus loss. |
| [Finding](#finding) | [Pole removal](../../ledger/Yin_L_G0462_v114.md#positive) | Fixed-point angular derivative and positive simple kernels adapted from delay two to degree at least two at delay one. |
| [Finding](#finding) | [Mass-two classification](../../claims/Yin_C_G0345_v11.md#classification) | Symmetric positive measure on the circle, integral Fourier transform, nonvanishing continuous component and the possible densities. |
| [Finding](#finding) | [Width from a defect](../../ledger/Yin_L_G0462_v116.md#width) | Common cyclotomic factors, reduced denominator with one simple disk zero and both exact multiplicative widths. |
| [Finding](#finding) | [Width-one seed multiples](../../ledger/Yin_L_G0462_v116.md#completions) | Bounded support at a fixed derived function, actual seed times a cyclotomic cofactor and either sign after returning. |
| [Finding](#finding) | [Fixed-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | The univariate consequence of Theorem 2 applied to the bounded-term integer multiple with strictly positive measure excess. |
| [Finding](#finding) | [Boyd coefficient intervals](../literature/Boy78/Yin_U001.md#narrow-branches) | Limiting distances to interval endpoints, width formula and next-interval recurrence at a feasible first departure. |
| [Finding](#finding) | [Extreme departures](../../ledger/Yin_L_G0462_v117.md#extreme) | Width-two interval mechanism and uniqueness for either admissible discrepancy of size two at sufficiently large index. |
| [Finding](#finding) | [Kronecker classification](../literature/Smy08/Yin_U001.md#smy08-u001) | Complementary monic unit factors with every root in the closed disk in the explicit endpoint construction. |
