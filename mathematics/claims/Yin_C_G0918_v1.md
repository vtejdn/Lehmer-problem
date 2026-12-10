---
author: Yin
---

# A subplastic Salem polynomial equal to one at almost all roots of unity on its degree grid

<a id="salem-grid"></a>
## Values on the full degree grid

Let \(d\) run through the sufficiently large multiples of \(60\), and put \(f=X^3-X-1\) and \(f^*=1-X^2-X^3\).
The polynomial
\[
 S_d(X)=1+X^2f(X)\frac{X^d-1}{X^5-1}                                      \tag{1}
\]
is the degree-\(d\) minimal polynomial of a Salem number \(\beta_d\) increasing to the plastic number \(\theta\) from below.
Every positive power of \(\beta_d\) has degree \(d\).
Write \(\mu_b=\{z:z^b=1\}\).
Then
\[
 S_d(z)=
 \begin{cases}
 1,&z\in\mu_d\setminus\mu_5,\\
 1+(d/5)z^2 f(z),&z\in\mu_5 .
 \end{cases}                                                               \tag{2}
\]
All five exceptional moduli are comparable to \(d\), with absolute comparison constants.

In fact \(X^2f-f^*=X^5-1\), so multiplying (1) by \(X^5-1\) gives \(X^{d+2}f-f^*\).
The [negative plastic completion](Yin_C_G0345_v131.md#minus) has one simple exterior root, a Salem number increasing to \(\theta\), and its other irreducible factors outside the Salem minimum are cyclotomic.
The [even-index conductor calculation](Yin_C_G0345_v131.md#torsion) at \(d+2\equiv2\bmod60\) leaves exactly orders \(1,5\), and all those roots occur in \(X^5-1\).
The geometric sum in (1) gives (2).
The cubic has no circle root, so none of those five values vanishes for sufficiently large \(d\).
The quotient thus has no cyclotomic factor, proving the assertion about the minimum and its degree.
Each embedding of \(\mathbb Q(\beta_d)\) over \(\mathbb Q(\beta_d^a)\) must take \(\beta_d\) to a conjugate of the same modulus, and the only conjugate of that modulus is \(\beta_d\).
Separability proves the degree assertion.

<a id="grid-powers"></a>
## The sampled values after powering

For \(a\mid d\) let \(S_{d,[a]}\) be the full power polynomial, which is also the minimum of \(\beta_d^a\).
At every \(z\in\mu_{d/a}\) its value is
\[
 S_{d,[a]}(z)=
 \prod_{\substack{\xi\in\mu_5\\ \xi^a=z}}\big(1+(d/5)\xi^2 f(\xi)\big).   \tag{3}
\]
Indeed all \(a\)-th roots of \(z\) belong to \(\mu_d\).
The product of \(S_d\) over these \(a\) preimages is \(S_{d,[a]}(z)\) because \(d\) is even, and (2) accounts for every factor.
In particular all nonunit moduli on this grid lie on the image \(\{\xi^a:\xi\in\mu_5\}\).
For all sufficiently large \(d\) the moduli of the individual exceptional factors exceed one.
Therefore
\[
 \frac{a}{d}\sum_{z\in\mu_{d/a}}\log^+|S_{d,[a]}(z)|
    =\frac{a}{d}\big(5\log d+O(1)\big),                                 \tag{4}
\]
where the bound is absolute and simultaneous for every divisor \(a\).
For \(a=1\) the grid has as many points as the degree, and its positive logarithmic mean tends to zero even though \(m(S_d)\to\log\theta>0\).
Taking \(a=2^J\), \(d=60a^3\) in (4) gives a grid of \(60a^2\) points where the sampled mean still tends to zero.
The circle mean of the positive logarithm is at least \(m(S_{d,[a]})=a\log\beta_d\), which tends to infinity on this last sequence.

<a id="collisions"></a>
## Exact coincidence of different powers on the same grid

Fix a prime \(p\).
Suppose \(pa\mid d\) and \(5\mid a\).
On \(\mu_{d/(pa)}\) the two distinct minimal polynomials \(S_{d,[pa]}\) and \(S_{d,[a]}\) coincide at every point.
Formula (3) puts all five exceptional factors in the product at \(1\) for both exponents.
Both polynomials take the value one at every other point of this grid.
Their measures differ, so the nonzero integral difference is divisible by \(X^{d/(pa)}-1\).
For fixed \(a=5\), the number of exact collisions is at least \(d/(5p)\) along arbitrarily large such degrees.
This gives a linear lower bound in the degree for the possible number of exceptional points even on distinct irreducible powers of a single Salem number.
The same construction works for any finite list of exponents divisible by \(5\) and any finite list of orders by taking \(d\) divisible by every exponent times every order and by \(60\).
It makes all the powered polynomials equal pointwise on every listed primitive orbit, and permits an arbitrarily large \(p\)-adic valuation of each exponent.
For exponents tending to infinity the powered measures in this example also grow.
Only the original measures lie eventually in the interval \((\log(13/10),\log\theta)\).

For \(5\nmid a\), (3) still makes \(S_{d,[a]}\) identically one on every primitive orbit in the grid of order other than \(1,5\).
Thus for every fixed finite list of powers and orders avoiding \(1,5\), one can take \(d\) divisible by all the indicated products and by \(60\) to obtain identical unit values for every power on all the selected orbits, whether or not the exponents are prime to \(5\).
These exact values concern finite grids.
They do not bound the boundary integral of a hypothetical family with positive measures tending to zero.

## Assessment history

### Decision salem-grid-values

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:41 |
| status | proved |
| reason | The quotient is an actual Salem minimum and the grid identities, including merged exceptional fibers, have passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Minimal polynomial and the five values](#salem-grid) | Minimal polynomial and the five values. |
| argument | [Exact products and sampled means](#grid-powers) | Exact products and sampled means. |
| argument | [Pointwise equality for distinct powers](#collisions) | Pointwise equality for distinct powers. |
| dependency | [Unique expanding root in the negative plastic family](Yin_C_G0345_v131.md#minus) | Unique expanding root in the negative plastic family. |
| dependency | [Cyclotomic factors for even indices](Yin_C_G0345_v131.md#torsion) | Cyclotomic factors for even indices. |
| review | [Independent review](../audits/reviews/Yin_R_G1148_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-salem-grid-values)
