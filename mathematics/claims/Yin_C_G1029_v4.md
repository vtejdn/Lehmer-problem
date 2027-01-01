---
author: Yin
---

# The cost of prescribing a growing order at the original orbit in a differential expression

<a id="origin"></a>
## Can a high power make the auxiliary error negligible?

On 1 January 2027 UTC I investigated [the simultaneous differential choice in S95](../strategies/Yin_S_G0095.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Taking a higher power in the denominator can reduce the cost of extracting a radical relative to the original measure.
It also prescribes more coefficients in the expansions at every root.
I compare the resulting rational expression with the one given by the prescribed monomial alone.
This gives a restriction independent of the degree of the auxiliary polynomial and all coefficient degrees.

<a id="statement"></a>
## Order of the difference and the exceptional exponent

Use natural logarithms, probability arclength \(\nu\) and total logarithmic Mahler measure as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial count multiplicities in the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle,
\[
 m\left(b\prod_i(X-z_i)\right)=\log|b|+\sum_i\log\max(1,|z_i|)
           =\int\log\left|b\prod_i(X-z_i)\right|\,d\nu .
\]
Clear Laurent shifts by a monomial.
For a rational function write \(I(V)=\int\log\max(1,|V|)\,d\nu\) at given complex coefficients, ignoring finite pole sets.

Let \(P\in\mathbb Z[X]\) be monic irreducible of even degree \(d=2g\) with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Take integers \(n\ge r\ge1\) and a nonconstant integral Laurent polynomial \(W\) with \(W\equiv1\bmod P^n\).
Write
\[
  p_c=X^{-g}P,\qquad v=\operatorname{ord}_P(W-1)\ge n,\qquad
  Z_0=p_c^{-n},\qquad Z=W Z_0,\qquad \theta=X\,d/dX.
\]
Use the largest power dividing \(W-1\) in the Laurent ring.
For instance \(W=X^{-N}A\) when the numerator \(A\) is prescribed to equal \(X^N\) modulo \(P^n\).

For \(1\le j\le r\) set
\[
 G_j=\frac{\theta^j Z}{nZ},\qquad G_j^0=\frac{\theta^j Z_0}{nZ_0} .
\]
Use coefficients \(B_j\in\mathcal O_K[X,X^{-1}]\) over any number field \(K\), where \(\mathcal O_K\) denotes its ring of integers.
Set
\[
       R=\sum_{j=1}^r B_j G_j,\qquad
       R_0=\sum_{j=1}^r B_j G_j^0,\qquad
       Y=P^rR,\qquad D=R-R_0 .
\]
Assume that \(Y\) is an integral Laurent polynomial over \(\mathcal O_K\) and \(B_r(\alpha)\ne0\) at some root \(\alpha\) of \(P\).
Equivalently for the latter condition, \(R\) has pole order \(r\) at some root.
The integral output condition is part of the hypothesis.

Use the uniform average over the embeddings of \(K\) into \(\mathbb C\), including both members of each complex pair, and put
\[
 \begin{split}
 H&=\mathbb E_\sigma\int\log\max(|Y^\sigma|,|P|^r)\,d\nu
                         =r\mu+\mathbb E_\sigma I(R^\sigma),\\
 H_B&=\mathbb E_\sigma\int\log\max(1,|B_1^\sigma|,\ldots,|B_r^\sigma|)\,d\nu .
 \end{split}
\]
These are the [joint torus heights with zero finite contribution](Yin_C_G0904_v313.md#places).
Here and below write rational coefficients without a superscript when their image under every embedding is unchanged.

Then
\[
 \boxed{\quad D\in P^{v-r}\mathcal O_K[X,X^{-1}].\quad}                \tag{1}
\]
At the chosen \(\alpha\) the order is exactly \(v-r\) unless \(r\) is even and \(v=2n+r-1\).
For \(D\ne0\), its span, meaning the difference between largest and smallest exponents, is at least \((v-r)d\) and we have
\[
 \boxed{\quad v\mu\le H+H_B+r\log(nd)+O(r).\quad}                    \tag{2}
\]
Here the span of \(D\) is at most the diameter of the union of the supports of the \(B_j\), by comparison at zero and infinity.
For \(D=0\) one necessarily has \(r\) even, \(v=2n+r-1\), and
\[
 \boxed{\quad (n+r-2)\mu
         \le m(W)-n\mu+\log(nd)+I(G_1/d)+O(1) .\quad}                \tag{3}
\]
The constants are absolute.
In (3) one may replace \(m(W)-n\mu\) by the larger quantity
\[
              nI_{\rm rad}
                =n\int\log\max\left(1,\frac{|W|^{1/n}}{|P|}\right)\,d\nu .
\]
No choice of a global branch of the radical is needed.

<a id="scale"></a>
## A restriction on the power for a small correction

For any such inputs, combining (2) and (3) gives
\[
  n\mu\le
   \max\{H+H_B+r\log(nd),\ nI_{\rm rad}+\log(nd)+I(G_1/d)\}+O(r).         \tag{4}
\]
In particular along any sequence with \(nd\to\infty\),
\[
 \left.
 \begin{aligned}
    I_{\rm rad}&=O(\log(nd)/n),\qquad I(G_1/d)=O(\log(nd)),\\
    H+H_B&=O(r\log(nd))
 \end{aligned}
 \right\}
             \quad\Longrightarrow\quad n\mu=O(r\log(nd)).             \tag{5}
\]
A sufficient set of hypotheses for the second line when \(r\) is fixed is a polynomial bound in \(nd\) for the Euclidean norms of the \(B_j^\sigma\) at all embeddings, and \(I(G_j)=O_r(\log(nd))\) for every \(1\le j\le r\).
There is no degree restriction in this criterion.
Thus taking \(n\mu\) much larger than \(r\log(nd)\) rules out this particular simultaneous construction even if increasing the power improves the radical estimate.

<a id="orders"></a>
## The first coefficient in the difference

Work in the local coordinate \(t=X-\beta\) at any root \(\beta\) of \(P\).
The root is nonzero and simple.
Irreducibility and the exact power dividing \(W-1\) give local expansions
\[
       W=1+c_\beta t^v+O(t^{v+1}),\qquad
       Z_0=a_\beta t^{-n}(1+O(t)),\qquad
                          c_\beta a_\beta\ne0 .
\]
For \(b\in\mathbb Z\) let \((b)_j=b(b-1)\cdots(b-j+1)\).
Since \(\theta=(\beta+t)d/dt\), the coefficient at \(t^{b-j}\) of \(\theta^j(t^b(1+O(t)))\) equals \(\beta^j(b)_j\), with no lower terms, even when that coefficient vanishes.
Using \(Z=WZ_0\) gives
\[
   G_j-G_j^0
   =\frac{\theta^j((W-1)Z_0)-(W-1)\theta^j Z_0}{n W Z_0}
   =\frac{c_\beta\beta^j}n
          \big((v-n)_j-(-n)_j\big)t^{v-j}+O(t^{v-j+1}).                \tag{6}
\]
Both \(G_j\) and \(G_j^0\) have leading polar coefficient \(\beta^j(-n)_j/n\) at order \(j\).
Consequently \(R\) has pole order \(r\) exactly at those roots where \(B_r\) is nonzero.

At the chosen \(\alpha\), only \(j=r\) in (6) can contribute at order \(v-r\).
For \(r\) odd the second falling factorial is negative and the first is nonnegative.
For \(r\) even the second is \(n(n+1)\cdots(n+r-1)\).
The first is zero for \(0\le v-n<r\) and strictly increasing as a function of the integer \(v-n\) from \(r-1\) onward.
Equality therefore occurs precisely for \(v-n=n+r-1\) in this even case.

To see integrality put \(Q_j=P^jG_j^0\).
Direct differentiation gives
\[
       Q_1=gP-\theta P,\qquad
       Q_{j+1}=P\theta Q_j+(ngP-(n+j)\theta P)Q_j .                    \tag{7}
\]
Each \(Q_j\in\mathbb Z[X]\) is nonzero by the leading coefficient at a pole, and \(\deg Q_j\le jd\).
Thus \(P^r D=Y-\sum_j B_j P^{r-j}Q_j\) is integral Laurent.
By (6) this polynomial has order at least \(v\) at every root of \(P\).
After clearing negative powers, monic division by \(P^v\) has zero remainder and is integral, proving (1).

At both zero and infinity, \(\theta^j Z/Z\) is regular since \(\theta\) preserves the order lower bound in a Laurent expansion at either point.
The same holds for \(Z_0\).
Thus \(D\) has no terms below the smallest exponent of the \(B_j\) or above their largest exponent.
If \(D\ne0\), its span is at least \((v-r)d\) by (1) and the nonzero endpoints of \(P\).
This gives the degree assertions.

<a id="derivative"></a>
## A uniform integral of a normalized logarithmic derivative

For every nonzero complex polynomial \(Q\) of degree \(a\ge1\),
\[
                      I\left(\frac{\theta Q}{aQ}\right)\ll1 .          \tag{8}
\]
We give the one-variable estimate directly, using the positive real part method of [C1028 v2](Yin_C_G1028_v2.md#derivative).
For roots \(\gamma\) of \(Q\) the terms of \(\theta Q/Q\) are \(z/(z-\gamma)\).
When \(|\gamma|\le1\) this equals the conjugate of \(1/(1-\bar\gamma z)\) on the circle at regular points.
For \(|\gamma|>1\) it is \(1-1/(1-z/\gamma)\).
Thus after division by \(a\) it is a sum of a constant of modulus at most one, the conjugate of a function \(H_1\) and the negative of a function \(H_2\), where each \(H_i\) is a sum of \(1/(1-bz)\), \(|b|\le1\), with nonnegative weights of total at most one.
Each such \(H_i\) has nonnegative real part in the disk and on the regular part of its boundary.
Hence \(\max(1,|H_i|)\le|1+H_i|\).
The rational function \(1+H_i\) has no zeros or poles in the open disk, so the root formula for its numerator and denominator gives
\[
                       I(H_i)\le\log(1+H_i(0))\le\log 2 .
\]
Bounding the sum by three times the largest modulus gives (8).
Constant polynomials have zero derivative, and the same bound holds with any larger positive normalizing degree.

For \(j\ge0\), taking \(G_0^0=1/n,\ Q_0=1/n\) for this calculation, we have
\[
         \frac{G_{j+1}^0}{G_j^0}
                    =\frac{\theta Q_j}{Q_j}+ng-(n+j)\frac{\theta P}{P}.
\]
Indeed \(\theta^j Z_0=nZ_0 Q_j/P^j\).
By (8), \(\deg Q_j\le jd\) and \(j<r\le n\), the integral \(I\) of each ratio for \(0\le j<r\) is at most \(\log(nd)+O(1)\).
To see this, divide the ratio by \(nd\), use \(g/d=1/2\), \((n+j)/n\le2\), and bound the modulus of the sum by three times its largest summand.
The maximum of one and all \(|G_i^0|\) for \(1\le i\le r\) is bounded by the product of the maxima of one and the moduli of these ratios because \(|G_0^0|\le1\).
Consequently
\[
             \mathbb E_\sigma I(R_0^\sigma)
                            \le H_B+r\log(nd)+O(r).                   \tag{9}
\]
This uses the sum of at most \(r\) products at each embedding, with \(\log r\) absorbed by the error.

<a id="comparison"></a>
## Two different integral multiples

If \(D\ne0\), (1) gives
\[
  (v-r)\mu\le\mathbb E_\sigma m(D^\sigma)
       \le \log 2+\mathbb E_\sigma I(R^\sigma)
                            +\mathbb E_\sigma I(R_0^\sigma).
\]
Indeed the integral quotient by \(P^{v-r}\) has nonnegative mean measure by the product of the embeddings of its nonzero leading coefficient.
The last inequality follows by bounding a difference by twice the larger modulus.
The definition of \(H\) and (9) now prove (2).

If \(D=0\) then (6) requires \(v=2n+r-1\) and even \(r\).
Use the other nonzero integral multiple
\[
           P^{v-1}\mid \theta W,\qquad
           \frac{\theta W}{W}=n\left(G_1+\frac{\theta P}{P}-g\right).
\]
The divisibility follows by differentiation of \(W-1\), and nonconstancy makes the derivative nonzero.
The identity follows from \(Z=WZ_0\).
Using (8) again gives
\[
       (v-1)\mu\le m(\theta W)
             \le m(W)+\log(nd)+I(G_1/d)+O(1).
\]
In fact the integral of the logarithm of \(|\theta W/W|\) equals \(m(\theta W)-m(W)\).
After division by \(nd\) its positive logarithm is bounded in mean by \(I(G_1/d)+O(1)\).
Substitution of the exceptional order proves (3).
The upper bound on \(m(W)-n\mu\) follows by replacing the logarithm of \(|W|^{1/n}/|P|\) by its positive part.

In this last case \(r\ge2\), so \(n+r-2\ge n\).
In the other case \(v\ge n\).
This gives (4), and (5) follows immediately.
For the sufficient condition after (5), integration of integer powers on the full circle as in [Sha23, top of p. 97](../audits/literature/Sha23/readme.md#fourier-scope) gives
\[
       \int |B_j^\sigma|^2\,d\nu=\|B_j^\sigma\|_2^2.
\]
Use \(\max(1,\max_j |B_j^\sigma|)^2\le1+\sum_j|B_j^\sigma|^2\) and take the logarithm and the integral, bounded above by the logarithm of the integral.
The latter inequality follows from the tangent line inequality for the logarithm at the mean.
Thus \(H_B=O_r(\log(nd))\).
Also \(H\le r\mu+\log r+H_B+\sum_{j=1}^r I(G_j)\) by the triangle inequality, proving the assertion.

<a id="limits"></a>
## The range left by this comparison

At fixed \(r\) a growing power with \(n\mu/\log(nd)\to\infty\) violates (5).
For a shrinking sequence with \(n\) between \(\log(3d)/\sqrt\mu\) and \(2\log(3d)/\sqrt\mu\), one has \(n\mu/\log(nd)\to0\).
The estimate is compatible with that choice.
One would still need a mechanism controlling both the actual integral output and its differential coefficients at the same time, or a method that does not require the coefficient estimate.

## Assessment history

### Decision power-versus-differential-cost

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:37 |
| status | proved |
| reason | I accept (1) through (5) after R3310 and R3311. The actual order of contact controls the first difference from the monomial calculation. When the two falling factorials coincide, a nonzero derivative of the prescribed Laurent polynomial provides the other integral multiple needed in the estimate. The normalized logarithmic derivative bound holds for every degree, and using the product of successive ratios in the integral costs only the stated linear error. The conclusion excludes an increase of the power beyond the simultaneous budget in (5), and leaves the smaller proposed power range open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v4](#statement) | Divisibility by the prescribed power, the exceptional even order, the two cost bounds, and the resulting restriction independent of auxiliary degree. |
| argument | [Power range](#scale) | Consequence for simultaneous control and coefficient norms. |
| argument | [Order comparison](#orders) | Principal coefficients, integrality, width and even order exception. |
| argument | [Uniform comparison](#derivative) | Positive real part calculation and the integral of the product of successive ratios. |
| argument | [Integral multiples](#comparison) | Norm of the difference or of the derivative and the two height conclusions. |
| argument | [Scope](#limits) | Range where the smaller power is still compatible. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Height averages, finite places and product formula. |
| dependency | [C1028 v2](Yin_C_G1028_v2.md#derivative) | Positive real part argument for the normalized derivative. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Orthogonality on the full circle. |
| review | [R3310](../audits/reviews/Yin_R_G3310_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3311](../audits/reviews/Yin_R_G3311_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-power-versus-differential-cost)
