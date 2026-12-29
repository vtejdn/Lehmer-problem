---
author: Yin
---
# Cyclotomic tests for integral bases of polynomial multiples in C986 v19

<a id="finding"></a>

## Independent review of the bounds and the equivalences

On 2026-12-29T19:29 UTC I found the full argument of [C986 v19](../../claims/Yin_C_G0986_v19.md#statement) valid at the stated polynomial lengths.
I reviewed the working file with SHA-256 99775EE567AE9C643915611D100FCD17058FA4B71C796AEC121FA08154FB478D as a separate agent for Yin with no role in proof development.
I read the claim and the mathematical text of v17 and v16 without prior verdicts or development discussion.
After reporting my initial findings I checked the selected decisions, the scope of the earlier independent reviews and the source evidence.

### The tests and the two circle estimates

For positive \(n\) the monic integral \(\Phi_n\) are distinct, since a primitive root determines its order.
The coefficient bounds for degree at most \(d\) leave only finitely many of them, including \(\Phi_1\).
Irreducibility and \(\mu>0\) exclude a common root with \(P\).
Thus the product of \(|P(\zeta)|\) over all primitive roots of each order is the absolute value of a nonzero integer.
Truncation cannot decrease this product, and \(d^{-C}\) decreases with \(C\).
The basis minimum exists at each positive integer length because the monomials give one basis and the possible squared maxima are positive integers.

In (2) put \(s=d+r\).
There are at most \(s\) coefficients in \(Pf\), and every power used on the displaced circle has modulus at most \((1+1/s)^{s-1}<e\).
The logarithmic mean of each linear factor after \(z=\zeta+v/s\) is \(\log\max(1/s,|\zeta-\alpha_i|)\), including equality at the boundary.
For \(f\) the same formula retains the leading coefficient and gives at least \(\log|f(\zeta)|=0\), also for constant \(f\).
Combining the means with the uniform Cauchy–Schwarz bound proves (2) for the complex minimum.

For (3) the near case costs \(2/M+|1-a|\le\rho\) with degree \(M-1<4/\rho\) and \(\tau=\rho\).
Otherwise \(|1-a|\ge\tau/2\).
When the radial displacement is at least \(\tau/4\), the chosen power gives modulus at most \(e^{-10}\) or at least \(e^8\).
In the angular case \(a\ne0\) and \(\theta\ge \left|1-a/|a|\right|\ge\tau/4\), so the first multiple reaching \(\pi/2\) is at most \(3\pi/2\) and the exponent is at most \(2\pi/\tau+1\).
Both choices meet \(m\le41/\tau\).

I expanded the two conjugate factors as \(v^2-2(\operatorname{Re} b)v+|b|^2\).
For \(|b|\le1/100\) the positive contribution to the normalized square is bounded by \(4(0.01)(1.0001)(0.99)^{-4}(1-\cos x)<0.042(1-\cos x)\) when \(\cos x<1\), and vanishes at equality.
The claimed weaker bound, multiplied by \((1+\cos x)/2\), gives \(1-(1-\cos x)^2/4\le1\).
For large modulus \(v^3 F_b(1/v)=F_{1/b}(v)\), and for nonpositive real part all coefficients are nonnegative and sum to one.
In every case \(b\ne1\) and \(F_b(a^m)=0\), so division by \(w-a\) is exact and the quotient with the factor \(1-a\) takes value one at \(w=1\).
The degree is at most \(3m-1<124/\tau\).
Multiplication over the roots gives degree strictly below \(r\) under (3), with no loss from rotation since \(|\zeta|=1\).
Orthogonality of the powers on the circle bounds the coefficient norm by the product of the pointwise bounds.

### Remaining irreducibles

The exterior test divides the norm by \(|\beta|^{r-1}\), while the constant test works also at zero.
The factor \(b^{1-r}\) in v17 contributes exactly the leading coefficient term of (4).
Each linear factor contributes at most \(2\max(1,|\alpha_i|)\) to the coefficient length bound.

If (5) fails, \(b\ge2\) is impossible.
At modulus one the prime count with \(A=2\) gives \(\pi(8d)-\pi(4d)\sim4d/\log d\), and \(8d\) is composite.
Choose \(4d<p<8d\) prime and reduce the \(p\)-th power of \(s_l\) modulo \(p\) in the ring of algebraic integers.
The binomial expansion gives \(s_{pl}\) and Fermat's congruence gives \(s_l\), so \((s_{pl}-s_l)/p\) is a rational algebraic integer.
For \(1\le l\le d\), every root contributes at most \(e^{1/2}\) in modulus to either sum.
Their difference has modulus at most \(2\sqrt e\,d<p\), proving equality.
The coefficients of \(B\) through degree \(q\) follow successively by comparing coefficients after multiplying the logarithmic derivative identity by \(B\), with \(B(0)=1\).
The known count \(q\) also fixes any multiplicity at zero.
The two root multisets therefore agree, so every nonzero root lies on a finite cycle of the power map.
Irreducibility leaves only \(t\) or a cyclotomic polynomial.

### Lengths, quantifiers and dependence on prior results

The hypotheses on \(P\) match v17 (5), which supplies a nonzero cofactor of degree \(k<d\) with product norm at most \(2\sqrt2\,e^2d\).
Removing a power of \(t\) preserves the norm and only lowers the degree.
For \(r=\lceil200d^{C+1}\rceil\), (4) and (5) give
\[
 \log A_r(Q)\le d\log2+1-\frac{200d^{C+1}-1}{16d^3}<0
\]
eventually even for \(C=3\) and \(q=d\), outside the two exceptional classes.
For each remaining cyclotomic factor the sum in (3) is at most \(d^{C+1}\) and its degree is at most \(d\).
Averaging the logarithms gives \(A_r(\Phi_n)\le e^{J_C(P)}\).
Hence \(H\ll d e^{J_C(P)}\) in v17, including the case of a constant cofactor.
The length \(j=r+2d\) satisfies \(j\ge r+2k\), and the factor \(2j\) in the basis bound costs \(O_C(\log d)\) in logarithms.

Conversely a basis spans \(1\), so v17 (2) applies with width \(j\) to every \(\Phi_n\) of degree at most \(d\).
Since \(1/(d+j)\ge d^{-C-2}\) eventually, (2) here gives the stated lower bound after averaging and maximizing.
The upper bound gives the second condition from the first, and a basis gives the third with product degrees below \(d+j\).
From the third condition take \(r=1+\max_i\deg f_i\) separately for each input.
Conversion from height to norm costs at most \(\sqrt{d+r}\), independently of the size of the family.
One fixed \(C\ge3\) with \(d^C\ge d+r\) eventually works along the sequence by the uniform polynomial degree bound.
The same necessity argument now gives \(J_C(P)=O(\log d)\).

For the last equivalence I checked the additional assumptions \(\mu\to0\), \(N/(d\log d)\to\infty\), \(N\le d(\log d)^2\) and \(N\mu/d=o(\log d)\).
In v16 take \(D\) to be the larger of \(N\) and the maximum product degree in one direction, or of \(N\) and the representation length in the other.
This keeps \(D\) polynomial and uses a common bounded list for the entire entry ball of radius \(d^2\) with equality on the two-sided continuations.
The argument leaves open a degree bound \(O(N)\) and the size of \(J_C\) on shrinking records.

I relied on the adopted independent findings for v17 and v16 at these interfaces.
The mathematical texts preceding their assessment histories match the reviewed hashes with one terminal newline.
I used the recorded source statements at the passages below, including the integrable logarithm at zeros on a circle and the ineffective prime estimate.
I found no unresolved input for this claim.
I did not re-audit the external proofs, the full chains behind v17 and v16 or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0986_v19.md#statement) | All polynomial hypotheses, maxima, monotonicity, positivity of the basis norm, both bounds in (1), uniform quantifiers and the recurrence application. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0986_v19.md#circle) | All unit points, widths and truncation radii in (2) and (3), the displaced circle, both constructions, the square expansion and the product norm. |
| [Finding](#finding) | [Other factors](../../claims/Yin_C_G0986_v19.md#other) | All degrees through \(d\), leading coefficients, zero, (4), the prime interval, power sums, root cycles and both exceptions in (5). |
| [Finding](#finding) | [Integral bases](../../claims/Yin_C_G0986_v19.md#criterion) | Removal of powers of \(t\), the endpoint \(C=3\), all factors, the two lengths, both inequalities and every implication with uniform constants. |
| [Finding](#finding) | [Basis test](../../claims/Yin_C_G0986_v17.md#statement) | Complex minima, normalization, empty factor set, (1) at \(j\ge r+2k\) and (2) for every gcd-one family. |
| [Finding](#finding) | [Quotient volume](../../claims/Yin_C_G0986_v17.md#volume) | Dependence of (3) on the normalized factors with their multiplicities, including nonmonic and repeated factors. |
| [Finding](#finding) | [Minimizing space](../../claims/Yin_C_G0986_v17.md#cut) | Dependence on a single cofactor, the index interval and fullness at all lengths from \(r+2k\). |
| [Finding](#finding) | [Basis lifts](../../claims/Yin_C_G0986_v17.md#basis) | Integral basis and the factor \(2jH\) in the coefficient norm. |
| [Finding](#finding) | [Starting cofactor](../../claims/Yin_C_G0986_v17.md#finite) | Equation (5) under the polynomial assumptions alone, including the degree and Euclidean norm. |
| [Finding](#finding) | [Basis review](Yin_R_G2735_v1.md#finding) | Adopted coverage of v17 (1), (2) and (5) at the preceding scopes. |
| [Finding](#finding) | [Recurrence criterion](../../claims/Yin_C_G0986_v16.md#statement) | Equivalence of conditions 1 and 2, the entire cube, the same list, full continuation and every permitted \(D\). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0986_v16.md#multiples) | Equation (3) with product heights, rational gcd and the maximum product degree. |
| [Finding](#finding) | [Block length](../../claims/Yin_C_G0986_v16.md#blocks) | Common generators at \(t=N\) in (5) for the sufficient direction. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0986_v16.md#relations) | Generation of the kernel from representations of the whole ball with the bounds (6). |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0986_v16.md#minors) | Necessity via the ideal \((P)\) and polynomial bounds in (8) for bounded list size. |
| [Finding](#finding) | [Generation review](Yin_R_G2734_v1.md#finding) | Adopted coverage of the two directions of the v16 criterion and its length hypotheses. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial class used in v17 (5) and the two-sided continuation convention. |
| [Finding](#finding) | [Length regime](../../claims/Yin_C_G0986_v7.md#setting) | The lattice, forward shift and all length restrictions in (2) used by v16. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Multiplicities, zero roots, leading coefficient and total logarithmic normalization only. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, April 2017, pp. 3 and 6–7, primitive roots, degree, integrality and irreducibility for every positive order. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | JT26 v1, Section 2 root product with monic first polynomial. |
| [Finding](#finding) | [Integer determinant](../../claims/Yin_C_G0147_v245.md#proof) | Integrality and nonvanishing of the resultant for \(Q=\Phi_n\) and \(V=P\). |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, Section 1, normalized logarithmic mean in one variable after translation and scaling, including circle zeros. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and \(A=2\) at both interval endpoints for sufficiently large \(d\). |
