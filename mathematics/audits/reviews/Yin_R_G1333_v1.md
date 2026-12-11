---
author: Yin
---

# Review of the exact trace equation for a squared Pisot seed

<a id="finding"></a>
## Exterior roots, the positive trace measure and bounded seed norm

On 11 December 2026 at 00:28 UTC an independent agent for Yin reviewed all four sections of the candidate for G0147 v80.
The reviewer had no role in their development and inspected the fixed argument and its referenced inputs without development discussions, author explanations or prior review findings about the candidate.

Writing \(a=zS(z)\) and \(b=-zS(-z)\) gives \(1-z(Y(z)-Y(-z))=(1-ab)/((1+a)(1+b))\).
The trace representation of \(Y\) gives the last expression in (2), since the terms \(n\) cancel and \(zy=1+z^2\).
At \(z=\tau^{-1/2}\) the product formula for the squared seed makes \(1-ab=0\) whenever the factors are finite.
At the exceptional point \(z=1/\delta\), the reversal of the squared minimum vanishes at \(z^2\), and coprimality makes the squared minimum nonzero there, excluding a bracket root.
At other points \(0<z<1\), a zero of \(1+b\) would give the excluded negative exterior root of the unsquared associate.
A simultaneous zero of \(1+a\) and \(1-ab\) would imply \(b=-1\) as well.
Thus a bracket root really gives \(T=y^2\) in the integral equation, and cannot lie at a pole of that equation.

Conversely every strict exterior zero of an unsquared bracket corresponds to a trace pole with positive residue by the real-pole argument.
Away from such poles both factors in the denominator are nonzero wherever they are finite.
At \(z=1/\delta\), dividing numerator and denominator by \(zS(z)\) gives the removable value \(zS(-z)/(1-zS(-z))\).
Here \(S(-z)\) is finite since \(-\delta\) cannot be a conjugate of a Pisot number, and it is nonzero since a conjugate \(-1/\delta\) would force absolute norm one and degree two by the product of the remaining conjugate moduli.
In that exceptional quadratic case the two squared conjugates are mutual reciprocals, contrary to the stated hypothesis on the minimum of \(\delta^2\).
This establishes the converse on every pole-free subinterval of \(T>4\).

For the squared minimum \(g\), multiplying the \(Xg\) term in the matching bracket by a real \(v>1\) gives strict dominance over \(g^*\) on the circle, since \(g\) has no circle root.
Rouché counts \(\deg g\) interior roots of this degree-\(\deg g+1\) polynomial, leaving a single exterior root.
In the limit \(v\downarrow1\), small disks about any strict exterior roots retain their total multiplicity, so the original bracket has at most one such root.
When a squared support point exceeds four, the positive residue at the largest one gives divergence from the right, strict decrease above it and decay to zero.
The resulting root exhausts the exterior-root count, excluding a solution on the other side of the pole.
For support in \([0,4]\) after squaring, a nonzero measure gives strict decrease on \((4,\infty)\), so equality with one in the endpoint limit is insufficient for an exterior root.
Zero mass gives no solution.

Every summand in the resolvent expansion after \(T^{-1}+u^2T^{-2}\) is nonnegative on the actual solution branch.
For \(j=2\), a zero second moment would force \(T=4\), hence integrality gives \(m_2\ge1\).
Solving \(T^2\ge4T+2\) gives \(t\ge\sqrt6-2\).
For \(j\ge3\) the constant term already implies \(T\ge2j\).
As exact checks, the seed minimum \(X^2-4X+2\) gives \(R(y)=1/(y-3)\) and its square bracket is \((X+1)(X^2-9X+1)\), giving \(T=11>9\).
For the opposite constant sign, \(X^2-3X-2\) gives \(R(y)=6/y\) and the square bracket \((X+1)(X^2-10X+1)\), giving \(T=12=2j\).

For Salem outputs approaching one, the gap forces mass one eventually.
The supports lie in a common compact set and shrink into every neighborhood of \([-2,2]\).
On any weakly convergent subsequence, polynomial moments converge and are integers, so each fixed moment is eventually constant.
For each finite truncation height, the truncated inverse kernel, extended constantly past its singularity on both ends, is continuous jointly in \(T,u\) near \(T=4\).
Uniform convergence there and monotone convergence in the truncation height give the bound two, including the exclusion of endpoint atoms.
If the limit had finite support, its singular integer moment matrix would supply a nonzero rational kernel vector.
After clearing denominators the resulting polynomial would have squared norm zero on all sufficiently late measures of that subsequence.
Positivity would then bound the number of poles of each actual rational Cauchy transform by the degree of this one polynomial.
Recovering \(S\) has bounded rational degree in this situation, independently of the size of the scalar \(n\), and coprimality of \(h,h^*\) bounds \(\deg h\).
This contradicts the Salem degrees tending to infinity since the square bracket has degree \(\deg h+1\).
The limit therefore satisfies the hypotheses of the integer Chebyshev moment classification.
Its symmetric circle lift gives the same inverse moment bound as in that classification, which depends only on the limiting probability, its infinite support and its integer moments.
Every convergent subsequence consequently has the semicircle limit, giving full weak convergence and eventual equality for each fixed moment.

On a subsequence with fixed \(n\), the kernels \(z/(1-uz+z^2)\) are uniformly nonsingular on each compact subdisk for all sufficiently late supports.
Weak convergence and the semicircle generating function give \(R(z+1/z)\to z\) locally uniformly, including zero.
The inverted numerator tends to \(n\), and the limiting denominator \(1-nz-z^2\) has one simple disk root \(r=(\sqrt{n^2+4}-n)/2\), with its other root \(-1/r\).
The pole of the actual function is therefore forced to converge to \(r\) by local Rouché, and local convergence at zero stabilizes its integral Taylor coefficients one at a time.
The fixed limit is a derived function of distinct minima, since a subsequence may have strictly increasing degrees.
On the circle \((1-z^2)/z\) is purely imaginary, so the width defect is precisely \(|1-z^2|^2\), of multiplicative measure one.
The numerator \(n\) and denominator \(1-nz-z^2\) meet the completion theorem's normalization and pole requirements and have four terms in total.
That theorem provides actual monic multiples \(Ch\) with at most four terms on this fixed-norm tail.
The full-square product identity gives at most sixteen terms for \(C_{[2]}h_{[2]}\).
Root squaring preserves the seed degree because equality of the squares of two conjugates would carry by transitivity to equality of the squares of the sole exterior conjugate and another one.
Every irreducible factor of the powered cyclotomic product is still cyclotomic, allowing repetitions, so its reversal differs only by a sign.
The corresponding delay-one bracket has at most thirty-two terms and is that cyclotomic product times the actual square bracket.
The bracket is monic with the sole exterior root \(\tau\) of multiplicity one, so the logarithmic Mahler measure of the resulting nonzero integer polynomial is exactly \(\log\tau\).
The accepted bounded-term theorem excludes its approach to zero from above.
This proves divergence of the integer norms by excluding each constant-norm subsequence.
The argument makes no uniform neighborhood choice for different limiting Boyd functions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact trace equation](../../claims/Yin_C_G0147_v80.md#equation) | Signed product, exceptional disk point, both directions at pole-free values, exterior-root count, branch ordering and endpoint criterion. |
| [Finding](#finding) | [Gap at mass at least two](../../claims/Yin_C_G0147_v80.md#gap) | Strictly positive denominators, integer second moment and both absolute lower bounds. |
| [Finding](#finding) | [Limiting trace law](../../claims/Yin_C_G0147_v80.md#semicircle) | Kernel truncation, compactness, infinite support, identification and stabilization of each fixed moment without an initial norm hypothesis. |
| [Finding](#finding) | [Fixed-norm obstruction](../../claims/Yin_C_G0147_v80.md#fixed) | Inversion and pole limit, width one, fixed-profile completion, term count under squaring and application to the actual square associate. |
| [Finding](#finding) | [Product for a square seed](../../claims/Yin_C_G0147_v78.md#fold) | Preservation of degree and the matching product identity for the two associated functions. |
| [Finding](#finding) | [Positive trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Both signs, integral moments, absence of negative exterior poles and positive residues at exterior bracket roots. |
| [Finding](#finding) | [Finite-support exclusion](../../claims/Yin_C_G0147_v78.md#limits) | Rational moment kernel, recovery of the seed's degree bound and the Salem degree contradiction. |
| [Finding](#finding) | [Semicircle classification](../../claims/Yin_C_G0147_v78.md#semicircle) | Integer Chebyshev norms and the uniqueness theorem under the limiting inverse-moment bound. |
| [Finding](#finding) | [Width formula](../../ledger/Yin_L_G0462_v116.md#width) | Hypotheses for the fixed derived function and its nonzero defect with Mahler measure one. |
| [Finding](#finding) | [Width-one completion](../../ledger/Yin_L_G0462_v116.md#completions) | Eventual monic cyclotomic multiples of the individual Pisot minima with the numerator-plus-denominator term bound. |
| [Finding](#finding) | [Fixed-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Accepted univariate positive logarithmic gap for nonzero integer polynomials with at most thirty-two terms. |
