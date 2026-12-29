---
author: Yin
---

# The longest parameter interval with all roots on the unit circle

<a id="interval"></a>
## The endpoint ratio

Let \(P\) be a monic real polynomial of degree \(N\ge2\) with \(R_NP=P\), where \(R_j Z=z^jZ(1/z)\).
Use the [total Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(M\), its natural logarithm \(m\), and assume \(\mu=m(P)>0\).
Write \(X=M(P)+M(P)^{-1}=2\cosh\mu\).
Take real \(V\ne0\) of degree less than \(N\) with \(V(0)=0\).
Consider intervals \([a,b]\), \(0<a<b\), such that
\[
      P+tV\text{ has all its roots on the unit circle for every }t\in[a,b].       \tag{1}
\]
We allow multiplicities throughout.
One then has \(R_NV=V\) since any such member of the pencil is monic with constant term one and reciprocal by conjugation.
The exact maximum over \(V,a,b\) is
\[
                  \max\frac ba=\coth^2(\mu/2).                                  \tag{2}
\]
The maximizing direction is unique up to positive scaling.
For rational \(P\) with no repeated circle root the supremum is unchanged if \(V\) must be integral and \(a,b\) rational.
When \(P\) itself is integral, attaining the maximum with an integral direction requires
\[
                X=M(P)+M(P)^{-1}\ \ge\ \frac{1+\sqrt{21}}2 .                     \tag{3}
\]
Equality in (3) occurs already in degree four.

On 29 December 2026 UTC I investigated [the stable construction](../strategies/Yin_S_G0058.md#stable) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The distinction between the supremum and attainment concerns the arithmetic of the direction even when the real endpoints are free.

<a id="slit"></a>
## A holomorphic map of the disk

Set
\[
  s=(a+b)/2,\qquad h=(b-a)/4,\qquad
  \rho=\frac{\sqrt b-\sqrt a}{\sqrt b+\sqrt a}=e^{-\tau},
  \qquad s/h=\rho+\rho^{-1}.
\]
The map \(u\mapsto s-h(u+1/u)\) takes the open unit disk bijectively and conformally onto the complement of \([a,b]\) in the sphere.
Indeed for a finite value off the segment the two inverse images have product one and neither is on the unit circle.
The critical points are \(1,-1\), and zero is a simple pole.

The meromorphic function \(-P/V\) omits the entire segment in the disk by (1), which also excludes any common disk zero.
Composing with the inverse map gives a holomorphic disk map \(U\) with \(U(0)=0\).
The function
\[
                 S=\frac{\rho-U}{1-\rho U}
\]
takes values in the disk and has \(S(0)=\rho\).
Its zeros are exactly the disk roots of \(P\) with their multiplicities, since \(s-h(\rho+1/\rho)=0\).
Form the product \(J\) of \((z-\alpha)/(1-\bar\alpha z)\) over these roots \(\alpha\), multiplied by a unimodular constant so \(J(0)>0\).
By reciprocity \(J(0)=e^{-\mu}\).
Then \(W=S/J\) extends holomorphically to the disk and has modulus at most one by the maximum principle on circles of radii tending to one.
Consequently \(W(0)=e^{\mu-\tau}\le1\), proving the upper bound in (2).
For normalized arc measure \(\nu\) and every \(0<r<1\) the mean value at zero gives
\[
           \int |W(rz)-1|^2\,d\nu(z)\le2(1-e^{\mu-\tau}).                         \tag{4}
\]
Equality in (2) forces \(S=J\).
This determines \(U\), hence \(hV\) by \(P=hV(U+1/U-s/h)\), since \(\rho\) and \(s/h\) are then fixed.

<a id="direction"></a>
## Constructing the maximizing direction

Let \(d\) count the disk roots of \(P\), so \(d>0\), and take the factor \(C\) of circle roots with constant term one.
Use [the minimizing summand construction](Yin_C_G0980_v2.md#equality) and its [stable factor](Yin_C_G0980_v2.md#bound).
It gives \(B\) of degree less than \(d\) with \(B(0)=1\) and no zeros in the closed disk, a sign \(\sigma\), and
\[
  B^\sharp=R_dB,\qquad
  P=C\bigl(B^2+(B^\sharp)^2-\sigma X BB^\sharp\bigr),\qquad
  V_0=\sigma C BB^\sharp.                                                        \tag{5}
\]
Indeed the formula for \(P\) follows by adding (4) of that construction to its reversal.
Here \(R_{N-2d}C=C\), so \(V_0\) is fixed by \(R_N\) and has zero constant and leading coefficients at the ends of the degree \(N\) range.
The function \(u=\sigma B^\sharp/B\) has unit modulus on the circle, vanishes at zero and maps the open disk into itself.
For \(X-2\le t\le X+2\),
\[
                     (P+tV_0)/(CB^2)=1-(X-t)u+u^2
\]
cannot vanish in the disk since the two scalar roots have modulus one.
Reciprocity gives (1).
The ratio \((X+2)/(X-2)\) is the right side of (2).

<a id="rational"></a>
## Approximating the ratio with integral directions

Suppose \(P\) is rational with at least one circle root and all its circle roots simple.
For any rational \(\lambda>\cosh\mu\) use the [prescribed rational factors](Yin_C_G0980_v2.md#rational) \(A,B,\sigma\) there, now depending on \(\lambda\).
Write \(u=\sigma R_dB/B\), \(v=\sigma R_{N-d}A/A\) and
\[
 V=AB(u+v),\qquad (P+tV)/(AB)=1-(\lambda-t)(u+v)+uv.
\]
Both \(u\) and \(v\) map the open unit disk into itself, since both vanish at zero and have unit modulus on the circle.
The polynomial \(V\) is rational, nonzero at one and fixed by \(R_N\) with \(V(0)=0\).
For \(-1\le\eta=\lambda-t\le1\) the last display cannot vanish in the disk since
\[
                  |(\eta-u)v|<|1-\eta u|
\]
by \(|\eta-u|\le|1-\eta u|\) and \(|v|<1\).
Thus the interval \([\lambda-1,\lambda+1]\) works, and its endpoint ratio tends to the maximum as \(\lambda\downarrow\cosh\mu\).

If \(P\) has no circle root, (5) gives simple circle roots for every \(t\) strictly between \(X-2\) and \(X+2\).
Indeed \(u\) there is a unimodular constant times a product of \(d\) disk factors as for \(J\), by the roots of \(B^\sharp\) and the form of its reversal.
Each factor has positive angular derivative of its argument on the circle, equal by differentiation to \((1-|\alpha|^2)/|z-\alpha|^2\).
The two scalar target values are distinct.
Within real monic reciprocal polynomials of fixed degree, having all roots simple on the circle is open.
Each simple root persists uniquely nearby and so is fixed by inverse conjugation.
By compactness any fixed closed subinterval of the interior therefore still works for all sufficiently close directions in the linear space \(R_NV=V,\ V(0)=0\).
Take rational endpoints and approximate \(V_0\) in this space by a rational direction.

In both cases multiplying the direction by a common positive denominator and dividing the endpoints by it preserves the ratio.
It follows that the infimum in the [full contract](../tasks/Yin_T_G0002_v1.md#contract) is one exactly when (1) admits arbitrarily large endpoint ratios with monic reciprocal integral \(P\) of positive measure \(\mu\), integral \(V\) and rational endpoints.
In fact [the reduction by irreducible factors](Yin_C_G0980_v2.md#gap) gives such inputs \(P\) with simple circle roots and arbitrarily small \(\mu>0\) from a failure of the gap.
The reverse implication uses the upper bound in (2) alone.

<a id="scale"></a>
## The size of an integral interval

Suppose both polynomials are integral and \(b\ge2a\).
For an absolute \(c>0\) one has \(b\ll\mu^c\) as \(\mu\to0^+\).
To see this, average in the parameter by putting
\[
      L(z)=\int\log|P(z)+(s+h(w+1/w))V(z)|\,d\nu(w)
\]
on the circle.
For fixed \(w\) the mean in \(z\) is zero by (1).
The positive part is bounded on the torus, so the negative part is integrable as well, and \(\int L\,d\nu=0\).
Multiplying the expression inside the modulus by \(w\) gives a quadratic in \(w\).
The root formula bounds its constant and middle coefficients by \(e^{L(z)}\) and \(2e^{L(z)}\), respectively.
The same bounds hold when \(V(z)=0\) off the finite common zero set.
Hence \(h|V|\le e^L\), \(|P+sV|\le2e^L\) almost everywhere.
Since \(s/h\le6\) and \(b/h\le8\), this gives
\[
           H=\int\log\max(|P|,|V|)\,d\nu\le \log 8+\log^+(1/b).
\]
Use the [joint height bound (3)](Yin_C_G0147_v290.md#partners) with \(V/P\) and multiplicity \(\max(0,-j)\) at each nontorsion point of order of vanishing \(j\).
There is no common root off the circle by (1).
The selected polynomial is a monic divisor of \(P\) containing all its exterior roots with full multiplicities, so its logarithmic measure is \(\mu\).
Thus \(\log^+(1/\mu)\ll 1+H\), proving the claim about \(b\).

<a id="field"></a>
## The field of a maximizing direction

Let \(P\) be integral, and suppose some nonzero scalar multiple of \(V_0\) in (5) has coefficients in a number field \(K\subset\mathbb C\).
Then
\[
             [K(X):K]\le2,\qquad
             1\le (X-2)(X+2)^{2[K:\mathbb Q]-1}.                                    \tag{6}
\]
In particular \([K:\mathbb Q]\gg\log(1/\mu)\) as \(\mu\to0^+\).

Indeed \(C\) is the common divisor of \(P,V_0\) normalized to constant term one and of greatest possible degree, since \(B,B^\sharp\) are coprime and (5) excludes their zeros from \(P/C\).
Hence both \(C\) and \(P_o=P/C\) are defined over \(K\).
Write
\[
   T=B-B^\sharp,\qquad Z=B+B^\sharp,\qquad
   P_o=\tfrac{2-\sigma X}{4}Z^2+\tfrac{2+\sigma X}{4}T^2 .
\]
Both squares lie on the affine line through \(P_o\) with direction \(V_0/C\).
This direction is defined projectively over \(K\) and nonzero at one, so \(T^2\) is defined over \(K\) as the unique member vanishing there.
Put \(A=T^2,\ D=P_o-T^2\).
Then
\[
                        Z^2=A+\frac4{2-\sigma X}D.                                \tag{7}
\]
Since \(Z(0)=1\), successive coefficients in (7) show \(Z\in K(X)[z]\).
Each conjugate of \(X\) over \(K\) gives a distinct square on \(A+tD\), different from \(A\).

The line contains at most three squares over \(\mathbb C\).
In fact \(A\) has degree \(2d\), and \(D=(2-\sigma X)BB^\sharp\) is nonzero of smaller degree and coprime to \(A\).
The polynomial \(A'D-AD'\) is nonzero of degree at most \(4d-2\).
Every square \(A+tD\) has a square root of degree \(d\) dividing this polynomial, by differentiation.
The square roots for different \(t\) are pairwise coprime.
This proves the degree bound in (6).

The number \(M(P)\) is an algebraic unit since it is up to sign the product of the exterior roots and \(P(0)=1\).
Every conjugate of that product has modulus between \(1/M(P)\) and \(M(P)\) by reciprocity and permutation of the whole multiset of roots.
Thus \(X\) is an algebraic integer with all conjugates of absolute value at most \(X\).
The nonzero integer norm of \(X-2\) over \(\mathbb Q\) now gives the second bound of (6), since \([\mathbb Q(X):\mathbb Q]\le2[K:\mathbb Q]\).

<a id="threshold"></a>
## A sharp restriction over the rationals

Suppose \(K=\mathbb Q\) and \(2<X<3\).
Then \(X\) is quadratic by (6) and integrality, with real conjugate \(X'\) satisfying \(|X'|\le X<3\).
At one, (7) gives
\[
                        Z(1)^2=4P_o(1)/(2-\sigma X)>0 .
\]
The conjugate is also positive because \(Z(1)\in\mathbb Q(X)\) is nonzero and both embeddings are real.
Hence \(2-\sigma X\) and \(2-\sigma X'\) have the same sign.
If \(\sigma=1\), this forces \(2<X'<3\), impossible because \(0<(X-2)(X'-2)<1\).
Thus \(\sigma=-1\), giving \(-2<X'<2\) by the same norm argument and irrationality.

Write \(k=X+X'\in\{1,2,3,4\}\).
Taking norms of the square at one shows that \((2+X)(2+X')=j^2\) for an integer \(j>0\), since the product is a rational square and is integral.
Now
\[
           (2-X)(2-X')=j^2-4k<0,\qquad
           (3-X)(3-X')=5-5k+j^2>0 .
\]
The only square in the open interval \((5k-5,4k)\) for these four choices occurs at \(k=j=1\).
Thus \(XX'=-5\), proving (3).

Take \(X=(1+\sqrt{21})/2\), \(q=3-X=1/(2+X)\), \(B=1+qz\), \(B^\sharp=z^2+qz\).
Direct expansion gives
\[
  B^2+(B^\sharp)^2+XBB^\sharp=z^4+z^3+3z^2+z+1,\qquad
                 -BB^\sharp=-qz(1+5z+z^2).
\]
For \(L>1\) with \(L+L^{-1}=X\), the two factors \(B+LB^\sharp,\ B+L^{-1}B^\sharp\) have all roots inside and outside the circle, respectively.
This follows from \(|B^\sharp/B|\le1\) on the closed disk, applied to the reversal of the first factor and to the second factor.
The first has leading coefficient \(L\) and the second constant term one, so the measure of the quartic is \(L\).
The interval in (5) with \(\sigma=-1\) therefore gives the maximum, and scaling by \(1/q\) gives the integral direction.

## Assessment history

### Decision interval

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:36 |
| status | proved |
| reason | I accept (1) through (7) and the equivalence for unbounded ratios. The disk map controls the whole interval and fixes the maximizing direction. The square count restricts exact attainment. Approximation with integral directions allows the interval to shrink toward zero, and the sharp quartic example allows real endpoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Endpoint ratio](#interval) | All real monic reciprocal targets of degree at least two with positive logarithmic measure, every interval in (1), multiplicities, uniqueness, rational supremum the scale and field bounds and (3). |
| argument | [Slit map](#slit) | Poles, zero orders, disk estimate, (4) for every interior radius and rigidity up to positive scaling. |
| argument | [Maximizer](#direction) | Construction (5), both endpoints and attainment allowing repeated circle roots. |
| argument | [Rational approximation](#rational) | Both circle-root cases under the simplicity hypothesis, integral scaling and both implications for arbitrarily large ratios. |
| argument | [Scale](#scale) | Integral pairs with \(b\ge2a\), joint integrability, degree drop, negative orders and absolute exponent. |
| argument | [Field](#field) | Arbitrary number field of a projective direction, square count, conjugate bounds, (6), (7) and degree growth. |
| argument | [Threshold](#threshold) | Rational direction, signs, norms, possible traces and quartic equality with real endpoints. |
| dependency | [Total measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, leading coefficient and circle roots. |
| dependency | [Jensen formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula and boundary zeros for the two circle averages. |
| dependency | [Stable transform](Yin_C_G0980_v2.md#bound) | Formula (2) for the normalized disk factor and strict degree bound. |
| dependency | [Minimizing summand](Yin_C_G0980_v2.md#equality) | Full circle factor, sign and summand (4) at positive logarithmic measure. |
| dependency | [Prescribed factors](Yin_C_G0980_v2.md#rational) | Formula (9) with rational target and rational parameter above the minimum for a nonempty simple circle set. |
| dependency | [Irreducible reduction](Yin_C_G0980_v2.md#gap) | Passage from unrestricted small positive measure to monic reciprocal integral targets with simple circle roots. |
| dependency | [Joint height](Yin_C_G0147_v290.md#partners) | Bound (3) for all nonzero integral pairs with the negative-order selector, including common circle factors. |
| review | [R2690](../audits/reviews/Yin_R_G2690_v1.md#finding) | Independent review of the analytic estimate, both realizations, the joint height argument, the field obstruction and sharpness. |

## Current assessment

[Selected decision](#decision-interval)
