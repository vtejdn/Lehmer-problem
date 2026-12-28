---
author: Yin
---

# Independent review of trace recovery and two rows of powers in reciprocal fields

<a id="finding"></a>
## The comparison holds for every indicated divisor and target

At 2026-12-28T04:25 UTC I independently reviewed [C948 v6](../../claims/Yin_C_G0948_v6.md#statement) for Sheng Yin as an isolated Codex agent with no role in developing the proof.
I checked the entire mathematical text through [the implications](../../claims/Yin_C_G0948_v6.md#limits) in the file with SHA-256 `7AFD4B573849FCBFE7FB58BD806313950E587C1A377C1C6FEF53C780898B8B32`.
I formed my findings from that text and its mathematical inputs before consulting the assessment histories, [the earlier self-review](Yin_R_G2423_v1.md#finding) and [the review of the family](Yin_R_G1436_v1.md#finding).
I found no gap in (1) through (4), the mean bound or the stated limits of the example.
This finding concerns the intermediate comparison alone.

### The family and the two radial sums

I checked the necessary parts of C147 v179 directly at \(n=g\).
After translation by one the reduction modulo two is \(Z^{2g}\) and the constant term is \(-2\), giving irreducibility.
At the smallest positive root both factors \(1-2Z^{g\pm1}\) are positive.
Their product decreases to the required value \(3Z^{2g}\) before either factor vanishes.
The reverse triangle inequalities exclude smaller moduli and force equality on that circle only at the positive root, since \(\gcd(g-1,g+1)=1\) even at \(g=2\).
Inversion gives the unique largest conjugate, so transporting one member of a putative collision of powers to that conjugate rules out the collision.
The equation there gives the bound \(\log(4)/(g-1)\) on all absolute logarithmic radii.
Reciprocity identifies the power sums with the coefficients of \(-ZP'/P\), zero in positive degrees below \(g-1\).

For the limit of \(m(P)\), the two damped logarithms in C147 v179 have integrable lower bounds from \(|1-re^{iw}|^2\ge r|1-e^{iw}|^2\) and isolated zeros of finite order in the undamped factors.
Expanding for \(r<1\) leaves only frequencies \(g l\) by periodicity.
For \(K=g l\), the phases \(\theta(u)\pm u/g\) have uniformly nonvanishing second derivatives near \(0,\pi\) and first derivatives bounded away from zero elsewhere for large \(g\).
In each neighborhood the interval where the absolute first derivative is at most \(K^{-1/2}\) has length \(O(K^{-1/2})\).
On either side of this interval the reciprocal derivative is monotone and bounded by \(K^{1/2}\) in absolute value, giving the same integral bound by parts.
Outside the two neighborhoods the bound is \(O(K^{-1})\).
Thus (3) of that argument gives an error \(O(g^{-3/2}\sum_{l\ge1}l^{-3/2})\) uniformly as the damping is removed.
Only convergence to \(\log 2\) is needed here.

Distinct powers and inversion give exactly \(g\) conjugate traces, with no fixed point since the roots have infinite order.
The ellipse expression contributes \(a|\log|\beta||\) per inverse pair, exactly the contribution of the exterior member to \(a\,m(P)\), with zero contribution on the circle.
For the modulus expression the bound \(a|t|=O(1/h)\) gives the maximum via \(2\cosh(at)\) and restricts positive contributions to \(|\sin(a\phi)|=O(1/h)\).
With \(H=\lfloor h^{2/3}\rfloor\), every frequency \(2ra\) used off the diagonal is below \(g-1\) eventually because \(2Hq/g\to0\).
Pairing inverse roots removes the odd part in \(t\), and the remaining error \(\cosh(2rat)-1\) is uniformly \(O((r/h)^2)\).
The normalized square therefore has mean \(H^{-1}+O(H^2/h^2)\) and tends uniformly to one on the indicated set since \(H/h\to0\).
The resulting sum is \(O(gh^{-5/3})=O(qh^{-2/3})=o(1)\), whereas \(q\,m(P)\) diverges.
In the identity \(T_h(\theta_q)=2\theta_1\) the monic term of degree \(h\) survives multiplication by any nonzero denominator of degree below \(h\) and subtraction of twice a numerator of degree below \(h\).
The resulting degree is at most \(2h-1<g\), impossible at \(\theta_q\).

### Odd primes and the rational norm bound

Changing \(j\) to \(s=j-q\) when needed shifts the second index interval by one.
Substituting \(X=Z^q\) in the quadratic gives \(-Z^{1-g}P/2\), a unit multiple in the Laurent ring.
The determinant of multiplication by the test is the product at the two reciprocal roots.
For nonzero determinant the triangular reduction gives two nonzero diagonal entries, whose quotient dimensions add by projection onto the second coordinate.
Removing Laurent units identifies each dimension with the width.
The determinant exponents lie between \(-h|s|\) and \(2(l+\epsilon)+h|s|\).
The extra equation can only reduce dimension, and \(P(0)=1\) ensures that this final dimension counts the whole gcd with multiplicity.
Divisibility by \(P\) for a rational return therefore forces \(l\ge g-h|s|-\epsilon\).

In characteristic zero and at \(p\ge5\), a repeated discriminant zero would force \(X^{2h}=1\) and \(\pm2=\pm4\), since \(h\) is a power of two.
The simple zeros prevent squareness even after multiplying by the square of \(U_{|s|-1}(t)\), a nonzero polynomial in the transcendental \(t\) by monicity.
This excludes a zero determinant, including when \(p\mid s\).
At three, cancellation on one branch forces both coefficients to be nonzero and \(\operatorname{width}(B)+h|s|\le l+\epsilon\).
The opposite shifts are distinct, so the surviving expression has width at most \(\operatorname{width}(B)+2h|s|\le2(l+\epsilon)\).
The branch equations \(Z=-X^{\pm h}\) give the two factors \(Z^{g-1}+1\) and \(Z^{g+1}+1\) of \(\bar P\).
In either quotient a signed power of \(Z^q\) recovers \(Z\) by coprimality.
The width bound thus applies in the full quotient, even with repeated factors.
For each irreducible factor the inequality \(\min(c,a+b)\le\min(c,a)+\min(c,b)\) permits adding the two contributions even at the common root \(-1\).
The total is at most \(g+1+2(l+\epsilon)\le g+2l+3\).

### The two integral changes of basis

At two, before truncation at \(v^d\), the two possible initial orders are \(0\) and \(b_j\) modulo \(q\), with \(0<b_j<q\).
The second can reach \(lq+b_j\) with the first row in the transformed expression zero, proving the capped formula for \(d\Delta_2\).
For (6), the successive new endpoints occur once with coefficient one, so the change is unimodular even for a singleton interval.
The largest exponent divided out is \(M=\lfloor l/(2h)\rfloor\), attained at \(e=r=0\).
After division and reduction the two lists in a group have opposite center parities.
For \(2l+3<g\) the total span of the offsets is at most \(q/2+2M<q\), including at the wrap around \(2g\).
At each center a relation thus gives an identity in \(\mathbb F_2[Z^{\pm1}]\) before reduction modulo \(Z^{2g}-1\).
Inversion separates its two rows because \(Z^s+Z^{-s}\ne0\) in that Laurent ring, and the leading exponents distinguish the powers of \(T\).
Independence modulo two forces coefficientwise divisibility at every depth by successive cancellation of two in the free integral quotient.
Primitivity in the undivided basis consequently allows at most depth \(M\), achieved by a single column if \(M>0\).
For \(M=0\) only \(Q=1\) remains, since the odd prime estimate is strictly below \(d\) throughout this range.

For the longer rows the original offsets \(0,j\) give \(2L\) entries in every residue group, covering both parities for each \(t<L\).
After the triangular replacement by powers of \(v^q\), divide a putative relation by \(v^{qb}\) for its least occupied block \(b\).
Reduction modulo \(v^q\) then isolates that block since \(d-qb\ge q\).
The basis \(T^t,vT^t\) for \(0\le t<q/2\) has all distinct initial orders from zero to \(q-1\).
Before truncation the coefficient of \(v\) in the expression for \(Z^j\) has \(T\)-order \((2b_j-2)/2=b_j-1\).
Multiplication by nonzero \(B\) of degree below \(L\) leaves this order at most \(q/2-1\), so its \(v\)-component survives independently of the first row.
This includes \(j=q/2\) and \(q=2\), where \(L=1\).
Independence lifts to characteristic zero before division and excludes every degree below \(2hL=g-2h(b_j-1)\).
At degree \(g\) the \(2g+2\) columns are dependent while each row alone is independent, giving a denominator nonzero at \(x\).
Thus every odd target attains \(g\).
The mean deficit from \(g\) is bounded by \(2h((q/2)\log_2 q-(q-1))/(q-1)\), which implies the claimed estimate.

### Scope and sources

When \(l\to\infty\) and \(l=o(d)\), the strict length condition holds eventually.
Wherever \(Q_{\max}>1\), the lower bound \(l\ge d/q\) gives \(\log l\sim\log d\) in the stated logarithmic range of \(q\).
Hence \(\log Q_{\max}=o(\log l)\) there and is zero elsewhere.
Every odd prime has \(\Delta_p\le1/2+o(1)\) uniformly in \(j\).
These bounds allow \(lq/d\to\infty\), for instance with \(l=\lfloor d/\sqrt q\rfloor\).
The example separates the weaker trace data from the full radial cost and fails strict minimality eventually because the quadratic competitor has multiplicative measure \((1+\sqrt5)/2<2\).
It leaves the case of shrinking records open.

I checked the ordinary degree and prime power conventions in the two cited statements independently of their estimates.
The [record definition](../../claims/Yin_C_G0933_v35.md#records) allows the quadratic competitor.
For the total logarithmic normalization I used the [recorded one-variable formula](../literature/Den09/Yin_U001.md#mahler-measure), including roots on the unit circle.
I found no missing substantive source input in this comparison.
I did not re-audit the original source of that normalization or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0948_v6.md#statement) | All hypotheses and conclusions (1) through (4), including uniformity, the mean and limiting products. |
| [Finding](#finding) | [Trace estimates](../../claims/Yin_C_G0948_v6.md#traces) | Pairing, both radial sums, the finite square and the least trace degree. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0948_v6.md#norm) | Determinant width, rational return and all odd primes with multiplicities. |
| [Finding](#finding) | [Dyadic tests](../../claims/Yin_C_G0948_v6.md#dyadic) | Initial orders, the integral basis, separated centers and exact maximal modulus. |
| [Finding](#finding) | [Long rows](../../claims/Yin_C_G0948_v6.md#full) | Independence in truncated blocks, attainable degree, mean and asymptotic estimates. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0948_v6.md#limits) | Separation of the two trace conditions, return degrees and limitations for strict records. |
| [Finding](#finding) | [Family theorem](../../claims/Yin_C_G0147_v179.md#concentration) | Family at \(n=g\), degrees, annular bound and limiting measure. |
| [Finding](#finding) | [Root moduli](../../claims/Yin_C_G0147_v179.md#family) | Irreducibility, unique extremal root, degrees of powers and radii. |
| [Finding](#finding) | [Initial traces](../../claims/Yin_C_G0147_v179.md#windows) | Vanishing through \(g-2\). |
| [Finding](#finding) | [Measure limit](../../claims/Yin_C_G0147_v179.md#measure) | Damping, frequency selection and uniform summable bound through (3) for convergence only. |
| [Finding](#finding) | [Moduli](../../claims/Yin_C_G0948_v5.md#statement) | Test supports, gcd multiplicity and separately primitive prime power witnesses. |
| [Finding](#finding) | [Return degrees](../../claims/Yin_C_G0345_v1017.md#statement) | Ordinary rational degree after cancellation and field hypothesis. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Competitor class in definition (9) only. |
| [Finding](#finding) | [Normalization](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable integral and root product for the logarithmic measure. |
