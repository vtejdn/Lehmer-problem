---
author: Yin
---

# Independent review of a uniform cyclotomic multiple on a Pisot interval containing two

<a id="finding"></a>
## Both approaches to two and both signs at every positive delay

At 2026-12-11T07:46 UTC a separate agent for Yin reviewed the complete proposed G0147 v153 at the three sections bound below.
The reviewer had no part in developing the proof and received the fixed candidate and dependency locators without development dialogue, author explanations or previous findings about this candidate.
The argument proves that one finite coefficient-length bound holds for every seed in some interval \((1,2+\eta)\), including the integer seed two.
It also proves the uniform gap for both signs at every positive delay, the stated bound for the full traces and the bounds on the genuine first doubling coefficients in the indicated families.

If no pair of constants works, the counterexample for \((\eta,L)=(1/i,i)\) has least achievable length greater than \(i\).
On each compact range below two, a cyclotomic multiple with \(s\) terms and measure \(\theta\) has length at most \(2^{s-1}\theta\) by summing the ordered coefficient bounds.
Thus the seeds converge to two, and each fixed seed occurs only finitely many times because its minimum itself supplies an admissible multiple.
In particular \(z-2\) has length three.
For nonlinear minima the absolute norm is at most \(\theta\), and the norm-two lower bound \(20/9\) excludes the only possible nonunit norm on the resulting tail.
For a reciprocal minimum each interior conjugate must have an exterior inverse, so the only possible pair is \(\theta,\theta^{-1}\), whose integral sum cannot approach \(5/2\).

For a nonreciprocal unit, the sum of the negative logarithms of the interior moduli equals \(\log\theta\) on either side of two.
The triangle inequality and superadditivity of \(\sinh\) bound the interior contribution to the \(j\)-th trace difference by \(\theta^j-\theta^{-j}\) in absolute value.
The zero of \(f^*-cf\) at zero is simple since its opposite-end degree loss agrees with its order while the \(d-2\) circle crossings use the remaining degree, also when \(d=2\).
Its linear coefficient is \(-b\), so the radial inequality and integrality leave just \(b=1,2,3\) near two.
At \(b=1\), removing the factor \(z\) leaves a polynomial monic up to sign with all roots simple and on the circle, so its residual factor after removal of torsion is one.
The circle kernel weights are positive, with sum \(W=D_2/b^2\) bounded uniformly by the radial estimate.
The even periodic moments for the circle poles are integral by periodicity and their integral Laurent tail, and their Fourier algebra norm is at most \(2W\).
The signed coset decomposition therefore uses boundedly many classes.
Clearing their binomial denominators gives a bounded-length multiple of \(f\) with multiplier the denominator product divided by the full cyclotomic factor, up to sign.
Divisibility follows from the identity in v150 and coprimality with \(f\).
This use of the bounded-degree argument requires only uniform boundedness of \(W\).

The normalized functions \((1-\theta_i z)R_i/(\theta_i-z)\) have removable disk poles and modulus one on the circle.
On a normal subsequence they converge inside the disk, and on a neighborhood of zero the integral coefficients of \(R_i\) stabilize individually by Cauchy's formula.
The numerator limit consequently has integer coefficients, constant one, linear coefficient \(b-2\) and modulus bounded by \(|2-z|\).
At \(b=3\) its quotient \(g\) by \(2-z\) satisfies \(g(0)=1/2\) and \(g'(0)=3/4\).
The disk automorphism sending \(1/2\) to zero gives equality with positive derivative in Schwarz's lemma, fixing \(g=(1+2z)/(2+z)\).
The quadratic coefficient of \((2-z)g\) equals \(-3/2\).
At \(b=2\) the coefficient-square sum is at most five, and the coefficient autocorrelation argument in v150 uses only the limiting disk inequality and the two fixed initial coefficients.
Its possibilities are \(1-z^2\) and \(1\), independently of the direction of approach.
For \(A=1-z^2\) the limiting denominator \(1-2z\) is coprime to \(A\) and has one simple disk zero.
The defect is \(|z^2-z+1|^2\) on the circle and hence has multiplicative measure one.
The quotients of distinct nonreciprocal seeds are distinct since their disk poles identify their seeds.
Boyd's fixed-function uniqueness applies once the first discrepancy is sufficiently late, as it is by coefficient stabilization and the nonzero circle defect.
The two constructed completions have coefficient length at most \(2+3=5\), with a cyclotomic cofactor by the sole exterior root count and the unit endpoints.

For \(A=1\), dividing \(f_i^*+c_i z^2 f_i\) by the zero-free polynomial \(f_i^*/(1-\theta_i z)\) gives convergence to \((1-z)^2\) on compact subdisks, including the moving pole neighborhood.
For each \(0<r<1\) the minimum modulus of the limit on \(|z|\le r\) is positive, so \(f_i^*+c_i z^2 f_i\) has no zero there eventually.
The winding for the rotated target at delay two gives at least \(d_i\) distinct circle roots of a degree \(d_i+2\) polynomial.
Reciprocity and unit endpoints then leave at most one exterior root, paired with an interior inverse, so the limsup of its measure is at most \(1/r\) for every \(0<r<1\).
The proved gap at delay two applies to \(c_i(f_i^*+c_i z^2 f_i)=z^2 f_i+c_i f_i^*\) and forces eventual measure one.
If \(c_i=1\), the polynomial is monic and its value at one is \(2f_i(1)<0\), because the exterior positive root is the only conjugate giving a negative real factor at one.
This contradicts the circle-root conclusion.
The negative associate is therefore cyclotomic up to sign and the all-circle classification gives length at most 64.
Every subsequence case contradicts the unbounded least lengths, so the resulting \(\eta,L\) are common to all seeds and do not depend on the subsequent choice of sign or delay.

Multiplication by the same cyclotomic \(D\) preserves Mahler measure and gives a signed sum of a translate and a reversal of \(Df\).
Its degree is \(n+\deg(Df)\), so it is nonzero for every \(n\ge1\), with at most \(2L\) terms.
The fixed-support theorem gives an absolute positive multiplicative gap after exponentiation.
The entire torsion divisor of \(Df\) is \(D\) because the irreducible Pisot minimum has no torsion roots.
The sparse torsion-divisor representation bounds \(\|\log|D|\|_1\) by the binomial count times \(\|\log|1-z|\|_1\) by Haar invariance.
Thus \(A(f)\le\log L+\|\log|D|\|_1\), and Jensen gives \(\|\log|f|\|_1\le2A(f)\).
The linear-factor Fourier formula gives the stated error for every \(j\) with \(K=4\sup A(f)\).
On each indicated Salem progression, \(|z^nf+f^*|\le2|f|\) on the circle, and removing a member of the universal finite list preserves a uniform bound on the absolute logarithmic integral.
For the seed or progression minimum, the constant-one reversed root-square polynomial has absolute logarithmic integral at most twice that of the original reversal by Haar invariance and the two square roots.
The weighted coefficient inequality now applies at the actual first nonzero index, which exists since squaring doubles the positive logarithmic measure.
These applications use project theorems at the bound interfaces and published results at the statements and hypotheses recorded in the source units.
This review checked the local deductions, including those extended across two, without a fresh review of every underlying theorem's proof or a numerical determination of the constants.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform seed interval](../../claims/Yin_C_G0147_v153.md#interval) | Common length, both signs, all positive delays, full traces and first coefficients including progression transfer. |
| [Finding](#finding) | [Geometric limit](../../claims/Yin_C_G0147_v153.md#geometric) | Pole removal, local zero exclusion, off-circle root count, gap, sign and length bound. |
| [Finding](#finding) | [All limiting alternatives](../../claims/Yin_C_G0147_v153.md#limits) | Counterexample sequence, arithmetic exclusions, three slopes, both endpoint functions and both sides of two. |
| [Finding](#finding) | [Compact seeds](../../claims/Yin_C_G0345_v27.md#compact) | Uniform number of terms for a cyclotomic multiple on each interval below a fixed cutoff less than two. |
| [Finding](#finding) | [Ordered coefficients](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 on p. 2 bounds the coefficient at each position by its binomial factor times the multiplicative measure. |
| [Finding](#finding) | [Norm-two exclusion](../../ledger/Yin_L_G0462_v113.md#nonunit) | Nonlinear positive Pisot seed of absolute norm two satisfies the strict bound \(20/9\). |
| [Finding](#finding) | [Unshifted reciprocal difference](../../claims/Yin_C_G0147_v150.md#unshifted) | Radial inequalities on unit inputs, winding, simplicity, leading coefficient and total pole mass independently of the side of approach. |
| [Finding](#finding) | [Filtered integer moments](../../claims/Yin_C_G0147_v150.md#sparse) | Integrality, periodicity and uniform Fourier norm for residual factor one. |
| [Finding](#finding) | [Bounded-degree construction](../../claims/Yin_C_G0147_v150.md#degree) | Constant residual factor, uniformly bounded pole mass, signed classes and cyclotomic quotient. |
| [Finding](#finding) | [Integer functions on a cyclic group](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 in Section 1 of arXiv v5 gives the signed coset count as a function of the Fourier algebra norm. |
| [Finding](#finding) | [Endpoint numerator](../../claims/Yin_C_G0147_v150.md#endpoint) | Classification under the disk bound and fixed initial coefficients, before any slope-parity selection. |
| [Finding](#finding) | [Width-one completion](../../ledger/Yin_L_G0462_v116.md#completions) | Exact signed departures, orientation, sole strict exterior root and resulting cyclotomic factor of a seed multiple. |
| [Finding](#finding) | [Fixed narrow branches](../literature/Boy78/Yin_U001.md#narrow-branches) | Boyd's associated functions, width formula and Lemma 1 in Sections 2–3, pp. 1246–1251, at the fixed derived function of width one. |
| [Finding](#finding) | [Circle winding](../../claims/Yin_C_G0147_v140.md#roots) | Either circle target and at most two off-circle roots at delay two. |
| [Finding](#finding) | [Gap at delay two](../../claims/Yin_C_G0345_v30.md#statement) | The accepted uniform gap for every Pisot minimum and either sign at \(N=2\). |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Measure-one integer polynomials with nonzero constant, in the normalization on p. 322 of the survey. |
| [Finding](#finding) | [Cyclotomic negative associate](../../claims/Yin_C_G0147_v146.md#statement) | Length at most 64 for the nonreciprocal positive Pisot minimum at delay two. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, p. 2 of arXiv v2, at a bounded number of terms of a nonzero integer polynomial. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Sparse full torsion divisor including multiplicities and the Haar logarithmic integral of each rotated binomial. |
| [Finding](#finding) | [Pisot Fourier coefficient](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Factorwise identity for the unique exterior conjugate and the normalization \(2j\). |
| [Finding](#finding) | [First doubling coefficients](../../claims/Yin_C_G0147_v149.md#boundary) | Transfer of bounds for boundary integrals to genuine first coefficients. |
| [Finding](#finding) | [Weighted logarithms](../../claims/Yin_C_G0147_v95.md#weighted) | First nonzero coefficient of the difference of two constant-one polynomial logarithms. |
| [Finding](#finding) | [Salem progressions](../../claims/Yin_C_G0147_v141.md#progression) | Nonreciprocal seeds and sufficiently large positive delays on a seed-dependent progression with a cofactor from one fixed finite list. |
