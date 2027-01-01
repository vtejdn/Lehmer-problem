---
author: Yin
---

# A dominant coefficient and the signed integral for interpolation on a small orbit

<a id="origin"></a>
## Can a short numerator gain a fixed amount by cancellation?

On 1 January 2027 UTC I investigated the [simultaneous congruences in S100](../strategies/Yin_S_G0100.md#mechanism) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether every integral choice with nearly minimal sum of absolute coefficients must lose the intended saving in the signed logarithmic integral.
A second moment on the conjugates gives a first restriction.
I multiply by a binomial chosen from the two largest coefficients before taking that moment.
This gives a stronger threshold even when the number of variables and the number of exponents both grow.

<a id="statement"></a>
## A joint orbit estimate

Use natural logarithms and the [circle normalization of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(X)=a\prod_i(X-x_i)\) the total logarithmic Mahler measure is
\(\log|a|+\sum_i\log\max(1,|x_i|)\) by the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), with multiplicities and circle zeros included.
Use the [absolute logarithmic height of Smy08, arXiv v2, Sections 1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Along a sequence take \(r\ge1\) multiplicatively independent algebraic units \(x_1,\ldots,x_r\) and a nonzero complex Laurent polynomial \(F\) in \(r\) variables.
Write \(\mathbb E\) for the mean over the complex embeddings of \(\mathbb Q(x_1,\ldots,x_r)\), with both members of each complex pair, applying the embeddings to the \(x_j\) only.
Write \(D_j\) for the span of exponents in variable \(j\), \(L=\|F\|_1\) for the sum of absolute coefficients, and \(d\nu\) for probability Haar measure on \(\mathbb T^r\).
All data can vary.
Suppose
\[
  \sum_{j=1}^r D_jh(x_j)\to0,\qquad
  \mathbb E\log|F(\sigma x_1,\ldots,\sigma x_r)|\ge W,\qquad
  \limsup L e^{-W}\le\sqrt{8/3}                                      \tag{1}
\]
for a finite real number \(W\) at each index.
In particular no orbit value vanishes.
Then
\[
 \boxed{\quad
   \liminf\frac{\max_\nu |[X^\nu]F|}{L}>\frac12,\qquad
   \int_{\mathbb T^r}\log|F|\,d\nu
       \ \ge\ \mathbb E\log|F(\sigma x_1,\ldots,\sigma x_r)|-o(1).
       \quad}                                                        \tag{2}
\]
In the coefficient maximum \(\nu\) ranges over exponent vectors.
The integral in (2) is needed only on the tail where dominance makes the integrand continuous.
When \(Le^{-W}\to1\), the maximum coefficient modulus divided by \(L\) tends to one.
Thus after normalization by \(e^W\), one monomial with a coefficient of modulus one approximates \(F/e^W\) in the sum of absolute coefficients, allowing the monomial and its phase to vary.

In particular, let \(x,y\) be conjugates from distinct inverse pairs of a monic [shrinking strict record](Yin_C_G0933_v35.md#records) of degree \(d\) and measure \(\mu\).
Use the Galois orbit \(\mathcal O\) of \((x,y)\), of size \(n\).
For a finite set \(T\) of primes, choose at each \(p\in T\) an embedding of the splitting field into \(\overline{\mathbb Q}_p\) and a subset \(J_p\subseteq\mathcal O\).
Take any nonzero integral Laurent polynomial \(F\) of spans \(D_1,D_2\), with nonzero value on the orbit, satisfying
\[
      v_p(F(a,b))\ge s_p
        \quad ((a,b)\in J_p),\qquad v_p(p)=1,\qquad s_p\ge0 .
\]
This includes the Frobenius graph at good primes, with arbitrary subsets of primes and common precision.
If \((D_1+D_2)\mu/d\to0\), define
\[
                      W=\frac1n\sum_{p\in T}s_p |J_p|\log p .
\]
Then \(\limsup Le^{-W}\le\sqrt{8/3}\) implies (2) and in particular
\[
                 \int_{\mathbb T^2}\log |F|\,d\nu\ge W-o(1).          \tag{3}
\]
The precision is unrestricted.
It includes the complete rectangle of powers of \(x\) below \(d\) and powers of \(y\) below the size of the fiber over \(x\).
In that rectangle every nonzero rational polynomial has nonzero orbit values.

<a id="orbit"></a>
## Testing bounded functions at the phases of the conjugates

Multiply \(F\) by a Laurent monomial to make each minimum exponent zero.
This leaves the mean logarithm unchanged because each unit has absolute norm one.
It leaves the torus moduli unchanged.
Put \(f=F/L\) after this shift, and for an embedding \(\sigma\) put
\[
 z_{\sigma j}=\frac{\sigma x_j}{|\sigma x_j|},\qquad
 b_\sigma=\sum_jD_j\log\max(1,|\sigma x_j|),\qquad
 Z_\sigma=e^{-b_\sigma} f(\sigma x_1,\ldots,\sigma x_r).
\]
Thus \(|Z_\sigma|,|f(z_\sigma)|\le1\), \(\mathbb E b_\sigma=o(1)\), and
\[
     \mathbb E|Z_\sigma-f(z_\sigma)|
        \le\sum_j D_j \mathbb E|\log|\sigma x_j||=o(1).              \tag{4}
\]
Indeed each damped monomial differs from its phase by at most
\(1-\exp(-\sum_j D_j|\log|\sigma x_j||)\), and the sum of absolute coefficients is one.
The displayed mean of the absolute logarithm of a unit is twice its height.

For every fixed \(A>0\), uniformly for all nonzero integer vectors \(v\) with \(|v_j|\le A D_j\),
\[
                             \mathbb E z_\sigma^v=o(1).              \tag{5}
\]
Otherwise take a violating sequence of such vectors.
The single unit \(x^v=\prod_j x_j^{v_j}\) is nontorsion and has height at most \(A\sum_jD_jh(x_j)\to0\).
Its phases thus have mean tending to zero by [Bilu, published edition, Theorem 1.1, pp. 465–467](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), with the bounded continuous test \(z/|z|\) on \(\mathbb C^\times\).
The mean on the larger field gives the same answer by equal extension counts.
Only dimension one is used, even for growing \(r\).
If all spans vanish there is no nonzero vector to test.

Consequently any Laurent polynomial in these ranges with bounded sum of absolute coefficients has mean at \(z_\sigma\) equal to its Haar mean up to \(o(1)\).
This follows term by term from (5) with the uniform error.
It applies to fixed moments of \(f\) and its complex conjugate on the torus, since a product has coefficient sum at most the product of the sums.
It also applies with a bounded number of extra factors \(1-\lambda z^v\) and their conjugates for \(|\lambda|\le1/2\), \(|v_j|\le D_j\).
For any such \(v\ne0\),
\[
                        \mathbb E\log|1-\lambda z_\sigma^v|=o(1),    \tag{6}
\]
by first truncating the absolutely convergent real part of the logarithm series uniformly in that disk, applying (5) to each term, then letting the truncation grow.

<a id="test"></a>
## A second moment after multiplication by one binomial

Write \(f=\sum_\nu A_\nu X^\nu\) and \(S=\sum_\nu |A_\nu|^2\).
Set \(g(z)=1-\lambda z^v\) as in (6), or \(g=1\).
Then (1), (4) and (6) imply
\[
 \begin{split}
      \liminf\mathbb E\log |Z_\sigma g(z_\sigma)|^2&\ge\log(3/8),\\
      \mathbb E |Z_\sigma g(z_\sigma)|^2
             &=\int |fg|^2\,d\nu+o(1).
 \end{split}                                                         \tag{7}
\]
In particular \(\liminf\int |fg|^2\,d\nu\ge3/8\) by concavity of the logarithm.
If this integral tends to \(3/8\), then
\[
                    \int\big(|fg|^2-3/8\big)^2\,d\nu\to0.            \tag{8}
\]
To see this put \(w=|Z_\sigma g(z_\sigma)|^2\), so \(0<w\le9/4\).
The tangent line to the logarithm at \(3/8\) exceeds \(\log w\) by at least \((w-3/8)^2/(2(9/4)^2)\) by its second derivative.
Equation (7) forces the mean of this last square to tend to zero.
Use (4) and (5) for the second and fourth moments to obtain (8).

Assume contrary to the first assertion in (2) that on a subsequence the two largest coefficient moduli \(a,b\), in descending order, have limits with \(\lim a\le1/2\).
Take the second modulus zero if there is just one term.
With \(g=1\), (7) gives \(\liminf S\ge3/8\).
Since \(S\le a^2+(1-a)b\), the limit of \(b\) is positive.
Put \(c=1-a-b\) and \(t=\lim c\).
Use \(u,w\) for the two distinct exponents of the largest coefficients and \(v=w-u\).
In the correlation
\[
                 C_v=\int f(z)\overline{z^v f(z)}\,d\nu
                       =\sum_\nu A_{\nu+v}\overline{A_\nu}
\]
the term \(A_w\overline{A_u}\) has modulus \(ab\).
The sum of the moduli of all other terms is at most \(ac\).
Indeed the pairs separated by \(v\) form paths along the cosets of \(\mathbb Z v\).
In the coset containing \(u,w\), charge each remaining pair to its endpoint farther from the two consecutive positions \(u,w\).
In every other coset use the endpoint larger in the direction of \(v\).
Each position outside \(u,w\) is charged at most once and its partner has modulus at most \(a\).
It follows that \(|C_v|\ge a(b-c)\).

Suppose first \(0\le t\le1/4\).
Then
\[
 \begin{aligned}
           \limsup S&\le L_t=\tfrac12-t+2t^2,\\
           \liminf |C_v|&\ge R_t=\tfrac14-t .
 \end{aligned}                                                       \tag{9}
\]
Indeed \(S\le a^2+b^2+c^2\), and at fixed limiting sum \(1-t\) the first two squares are maximized at \(1/2,1/2-t\).
For the correlation use \(a(b-c)=a(1-2c-a)\), whose limit as a function of \(\lim a\) is decreasing on \([(1-t)/2,1/2]\).
Choose \(\lambda\) of modulus \(R_t/L_t\) and the phase of \(C_v\), with arbitrary phase at zero.
This modulus is at most \(1/2\).
We obtain
\[
 \begin{aligned}
 \limsup\int |fg|^2\,d\nu
     &=\limsup\big((1+|\lambda|^2)S-2|\lambda||C_v|\big)\\
     &\le L_t-R_t^2/L_t\le 3/8,\\
 L_t^2-\tfrac38L_t-R_t^2
     &=t(t-1/4)^2(4t-2).
 \end{aligned}                                                       \tag{10}
\]
For \(0<t<1/4\) this contradicts (7).
At \(t=0,1/4\) the integral must tend to \(3/8\) and the bound on \(S\) in (9) must be attained in the limit.

If \(t\ge1/4\), use \(g=1\) and put \(a_*=\lim a,\ b_*=\lim b\).
We have
\[
    \limsup S\le a_*^2+(1-a_*)b_*,
           \qquad b_*\le\min(a_*,3/4-a_*).
\]
When \(a_*\le3/8\) the right side for \(S\) is at most \(a_*\).
For \(3/8\le a_*\le1/2\) it is at most \(2a_*^2-7a_*/4+3/4\).
This strictly convex quadratic takes value \(3/8\) at both endpoints.
Thus equality is necessary, with \((a_*,b_*)=(3/8,3/8)\) or \((1/2,1/4)\), and \(t=1/4\).
The first pair is impossible since \(a^2+b^2+c^2\) would tend to \(22/64<3/8\).

<a id="endpoints"></a>
## Strictness in the two equality cases

At \(t=0\) the two largest moduli tend to \(1/2,1/2\), and the rest have sum tending to zero.
The binomial has \(|\lambda|=1/2\).
After dropping the remaining terms, \(fg\) becomes
\[
                    (A_u z^u+A_w z^w)(1-\lambda z^{w-u}).
\]
The coefficient of its squared modulus at frequency \(2(w-u)\) has modulus \(|\lambda|ab\to1/8\), from the two end positions.
The dropped terms change the squared modulus uniformly by \(o(1)\).
This contradicts (8), which bounds every nonconstant Fourier coefficient in modulus by the square root of the integral there.

At \(t=1/4\) the largest moduli tend to \(1/2,1/4\), and \(g=1\).
The remaining coefficients have sum of moduli tending to \(1/4\) and sum of squares tending to \(1/16\).
Since their sum of squares is bounded by the largest remaining modulus times their sum of moduli, that largest modulus tends to \(1/4\).
Thus \(f\) differs in coefficient sum by \(o(1)\) from a trinomial whose three moduli stay bounded below.
The lexicographic maximum and minimum exponents of the trinomial are the unique ordered pair with their difference.
The associated nonzero Fourier coefficient of the squared modulus is bounded away from zero, again contradicting (8).
This proves the first assertion of (2).

<a id="transfer"></a>
## Comparing the two logarithms

On the tail let \(A_u z^u\) be the dominant term of \(f\).
We have
\[
             \min_{\mathbb T^r}|f|\ge 2a-1\ge\eta>0
\]
for a fixed \(\eta\).
The remaining part divided by \(A_u z^u\) has sum of absolute coefficients at most \((1-a)/a\), bounded strictly below one.
Expand the logarithm of one plus this quotient, taking the real part.
Every fixed partial sum is a Laurent polynomial on the torus of bounded coefficient sum with its exponents bounded in each coordinate by a fixed multiple of \(D_j\).
The tail is uniformly small as the truncation grows.
Therefore (5) gives
\[
              \mathbb E\log|f(z_\sigma)|
                    =\int_{\mathbb T^r}\log |f|\,d\nu+o(1).
\]
Since
\[
            \log |Z_\sigma|\le \log|f(z_\sigma)|
                           +\eta^{-1}|Z_\sigma-f(z_\sigma)|,
\]
equation (4) and \(\mathbb E b_\sigma=o(1)\) give the second assertion of (2) on restoring \(L\).
If \(Le^{-W}\to1\), the lower bound in (7) for \(g=1\) improves to zero for the logarithm.
Then \(1-o(1)\le S\le a\le1\).
This gives the monomial assertion by summing the remaining coefficient moduli.

<a id="application"></a>
## The finite contribution and the role of the length threshold

In the two-variable application, the [strict record reduction](Yin_C_G0933_v35.md#records) gives the unit and reciprocal properties, preservation of power degree and \(h(x)=h(y)=\mu/d\) on the tail.
Distinct inverse pairs give multiplicatively independent representatives by [C345 v270](Yin_C_G0345_v270.md#statement).
Indeed [compression by torsion quotients](Yin_C_G0345_v264.md#labels) leaves the roots unchanged, and the block sizes tend to infinity so that the two positions omit at least one pair in every block.
The product of the values of \(F\) on the orbit is a nonzero rational integer.
The entries are integral even at negative powers by the unit property and their product is Galois invariant by [the splitting field property](../audits/literature/Mil22/readme.md#finite-splitting-field).
The valuations in the statement give a lower bound \(nW\) for the logarithm of its absolute value.
All embeddings of the pair occur equally often under Galois transport, so this is precisely the required lower bound for the mean in (1) after division by \(n\).
For the stated rectangle, if one value vanished then all would vanish.
At each first coordinate there are as many distinct second coordinates as the fiber size, so the coefficients in the second variable would have to vanish at each of the \(d\) first coordinates.
Their degree bound forces the polynomial to be zero.
This proves (3) and the rectangle assertion.

Here is a limit on improving the dominance conclusion in the general orbit formulation.
For a shrinking record choose one root \(x\) and take \(F(X)=1+2X-X^2\) and \(W=\mathbb E\log|F(\sigma x)|\).
The largest coefficient modulus is precisely half the length.
All conjugate moduli tend uniformly to one by the unit property and the decreasing total measure.
The zeros \(1\pm\sqrt2\) are off the unit circle.
Thus on the tail the logarithm agrees at all the conjugates with a bounded continuous test function equal to it on a closed annulus about the circle and cut off outside a slightly larger annulus avoiding both zeros.
Bilu's theorem and the one-variable formula give \(W\to\log(1+\sqrt2)\).
Hence \(Le^{-W}\to4/(1+\sqrt2)\).
This is an example under the same hypothetical existence of shrinking records.
It concerns the first conclusion in (2) and the general orbit mean as \(W\).
It supplies no example of a fixed saving in (3).

The transfer leaves open longer representatives whose torus values approach zero on small sets.
It also leaves open whether the original problem admits any shrinking sequence.

## Assessment history

### Decision dominance-and-signed-transfer

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:05 |
| status | proved |
| reason | I accept (1) through (3) and the threshold example after R3400 and R3401. Applying the one-dimensional distribution theorem to each possible moving frequency gives a uniform error on every fixed multiple of the span box. The weighted second moment tests one correlation of the two largest terms. At both equality cases a nonzero Fourier coefficient of the squared modulus excludes concentration at a constant. Dominance then controls the logarithm on the torus, and the damping cost tends to zero on the orbit. This is a one-sided comparison. The threshold concerns the normalized sum of absolute coefficients and the example bounds the scope of dominance alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v5](#statement) | Dominance and transfer of the logarithm at and below the stated ratio, including varying dimensions and simultaneous finite conditions. |
| argument | [Phases](#orbit) | Moving frequencies and radial damping. |
| argument | [Correlation](#test) | Second moment with a binomial. |
| argument | [Equality](#endpoints) | Extreme frequencies in the two cases. |
| argument | [Logarithms](#transfer) | Continuous comparison from a dominant term. |
| argument | [Frobenius graph](#application) | Finite weight and conditional example. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Orbit distribution at statement level. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating actions on the blocks. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Definition of the labels. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitive action. |
| review | [R3400](../audits/reviews/Yin_R_G3400_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3401](../audits/reviews/Yin_R_G3401_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-dominance-and-signed-transfer)
