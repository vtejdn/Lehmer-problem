---
author: Yin
---

# Two largest conjugates in the trace of a subset polynomial

<a id="origin"></a>
## Separating two contributions after reversal

I developed this argument on 30 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
[C998 v2](Yin_C_G0998_v2.md#limits) asks whether two conjugates tied for largest modulus can cancel in the entire sum of two reversed subset polynomials.
I evaluate at one of their inverses.
One term vanishes, and in the other the two extreme roots must occupy opposite groups of slots.
Their separation enters this value quadratically.
When the two points are very close, I evaluate at zero, where the two phases then reinforce one another.
The remaining factor is the polarization of a polynomial on a disk free of its zeros.
The discriminant bound controls its logarithm on this disk.

<a id="statement"></a>
## A uniform answer to the two-root test

Use the shrinking inputs of [C998 v2](Yin_C_G0998_v2.md#statement) before its additional separation hypothesis.
Thus \(P(z)=\sum_{j=0}^d p_j z^j\) is monic irreducible reciprocal in \(\mathbb Z[z]\), with \(P(0)=1\) and
\[
 P(z)=\prod_{i=1}^d(1-\alpha_i z),\qquad
 \mu=m(P)=\sum_i\log\max(1,|\alpha_i|)\longrightarrow0^+ .
\]
Its roots are the \(\alpha_i\), and every positive power of a root retains degree \(d\).
These conditions hold eventually on shrinking [strict records](Yin_C_G0933_v35.md#records).
All measures are total logarithmic Mahler measures with leading coefficient and multiplicities, and all logarithms are natural.
Write
\[
 \Lambda=\log(2d),\qquad B=\sqrt d\,\Lambda,\qquad
 s=\max_i\log|\alpha_i|,\qquad r=e^{-s}.
\]
Suppose the number \(h\) of roots of modulus \(e^s\) is one or two.
Put these first in the list and suppose
\[
   \Delta=s-\max_{i>h}\log^+|\alpha_i|,\qquad
                           d\Delta/B\longrightarrow\infty .           \tag{1}
\]
Here \(\log^+ t=\max(0,\log t)\) for \(t>0\).
No phase separation is assumed.
For \(h=2\) the pair must be nonreal conjugate, since two opposite real roots have the same square.
In this case write \(\alpha_1=e^{s+\mathrm i\theta},\ \alpha_2=\overline{\alpha_1}\) and \(y=1/\alpha_1\).
For \(h=1\) still write \(y=1/\alpha_1\), now real of either sign.

Fix \(0<\eta<1/2\) and take integers \(\eta d\le k\le d/2\).
Use the notation
\[
 \begin{split}
 L&=d-k,\qquad N=\binom dk,\qquad
 F_x(z)=[v^k]\left((1+v)^dP\left(\frac{z+xv}{1+v}\right)\right),\\
 W_k&=\sum_{i=1}^d F_{\alpha_i},\qquad
 \|U\|_{\rm coeff}=\max_j|[z^j]U|.
 \end{split}
\]
Then with a constant depending at most on \(\eta\),
\[
 \boxed{\quad
   \frac1N\left\|\sum_{i=1}^h e^{-ks}\alpha_i^k F_{1/\alpha_i}
                       \right\|_{\rm coeff}\ge e^{-O_\eta(B)} .
 \quad}                                                               \tag{2}
\]
In particular for \(h=2\) this gives the bound \(e^{-o(ds)}\) for the normalized sum with phase coefficients \(e^{\mathrm i k\theta}\) and \(e^{-\mathrm i k\theta}\) in the open test of C998 v2.
Its conditions \(\Delta\ge c s\) with \(c>0\) fixed and \(ds/B\to\infty\) imply (1).

The trace \(W_k\) is a nonzero integer polynomial on sufficiently late inputs and satisfies
\[
 \boxed{\begin{aligned}
     \log\big(\|W_k\|_{\rm coeff}/N\big)&=ks+O_\eta(B),\\
     h_{\rm coeff}(W_k)&\ge
             \tfrac14\eta s(d/2-k)-O_\eta(B).
 \end{aligned}}                                                       \tag{3}
\]
Here \(h_{\rm coeff}\) is the projective coefficient height, the logarithm of the maximum coefficient modulus after dividing by the positive content in this case.
For a polynomial \(U\) over a number field \(K\), let
\[
 \mathfrak m(U)=
 \frac1{[K:\mathbb Q]}
       \left(\sum_{\sigma:K\hookrightarrow\mathbb C}m(U^\sigma)
       +\sum_{\mathfrak p}\log\max_j |[z^j]U|_{\mathfrak p}\right),
 \qquad
 |a|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}a}
\]
at nonzero primes for \(a\ne0\), with \(|0|_{\mathfrak p}=0\).
This is the [absolute logarithmic Mahler height](Yin_C_G0904_v285.md#statement).
For fixed \(\delta>0\), if \(\eta d\le k\le(1/2-\delta)d\), then for every nonzero algebraic \(\lambda\),
\[
 \boxed{\quad h_{\rm coeff}(W_k)\gg_{\eta,\delta}ds,\qquad
     \mathfrak m(P+\lambda z^k W_k)
                              \gg_{\eta,\delta}\frac{ds^2}{\Lambda} .\quad}       \tag{4}
\]
Consequently the last height divided by \(G=d^{-1}\log D_{2d}(P)-2\mu\) tends to infinity, where \(D_{2d}(P)\) is the Gram determinant of the \(d\) successive coefficient shifts starting at exponent zero.
Indeed \(G\to\infty\) and \(G\le\Lambda+2\mu\) by [C933 v186, (1)](Yin_C_G0933_v186.md#statement), while \(ds^2/\Lambda^2=(ds/B)^2\to\infty\).
The conclusion in (4) concerns the ordinary trace.

<a id="disk"></a>
## A lower bound after removing the nearest roots

Let
\[
             C(z)=\prod_{i>h}(1-\alpha_i z).
\]
Its zeros have modulus at least \(r e^\Delta>r\).
We claim
\[
                      |\log|C(z)||\ll B\qquad (|z|\le r).            \tag{5}
\]
Set \(\beta_i=\alpha_i/\max(1,|\alpha_i|)^2\).
The [discriminant estimate in C345 v108, (3)](Yin_C_G0345_v108.md#phases) gives
\[
     \sum_{j\ge1}\frac{e^{-2j/d}}j
             \left|\sum_i\beta_i^j\right|^2\ll d(\mu+\Lambda).
\]
Removing the \(h\le2\) terms increases the upper estimate by at most an absolute factor, since \(\sum e^{-2j/d}/j\le\Lambda\) and \(|\beta_i|\le1\).
By (1), \(s\ge2/d\) eventually.
For \(|z|\le r\), Cauchy–Schwarz in the logarithmic expansion yields
\[
 \left|\log\prod_{i>h}(1-\beta_i z)\right|
 \ll \sqrt{d(\mu+\Lambda)}
             \left(\sum_{j\ge1}\frac{e^{2j/d}|z|^{2j}}j\right)^{1/2}
 \ll B .
\]
Use the logarithm vanishing at zero.

For \(i>h\) with \(t_i=\log|\alpha_i|>0\) compare the two logarithms by varying the modulus from \(e^{-t_i}\) to \(e^{t_i}\) at fixed argument.
Every intermediate factor has the argument of its linear term fixed, and that term has modulus at most \(e^{-\Delta}\).
The derivative of the logarithm in the log radius has modulus at most \(1/(e^\Delta-1)\le1/\Delta\).
Thus the change summed over these \(i\) is at most \(2\mu/\Delta=o(B)\).
Indeed \(1/\Delta=o(d/B)\) by (1) and \(d/B\le B\) eventually.
The remaining terms did not change.
This proves (5).

Let \(\mathcal C\) be the unique symmetric polynomial affine in each of \(d-h\) variables with diagonal \(C\).
Every value of \(\mathcal C\) on the closed polydisk of radius \(r\) is a value of \(C\) on \(|z|\le r\).
To verify this directly, if \(w\) is omitted there then \(C-w\) has no zero even on a slightly larger closed disk, by compactness.
After rescaling, apply the [interior specialization argument of C999 v2](Yin_C_G0999_v2.md#composition) to its polarization \(\mathcal C-w\).
It cannot vanish on the original polydisk.
We may therefore use (5) for every such polarized value.

<a id="values"></a>
## Two evaluation points for the pair

Write \(\mathcal P\) for the corresponding polarization of \(P\).
Brackets \(x^{[j]}\) in an argument list mean \(j\) copies of the argument \(x\).
Then
\[
             F_x(z)/N=\mathcal P(x^{[k]},z^{[L]}).                  \tag{6}
\]
Indeed expanding the product of \((1-\alpha_i z)+v(1-\alpha_i x)\) and dividing by \(N\) averages over assignments of the \(k\) slots.
This is the symmetric multi-affine average of the linear factors, with diagonal \(P\).
Equivalently assign the \(d\) factors uniformly to the \(d\) slots.
After conditioning on which slots receive the first \(h\) factors, the average of the rest is \(\mathcal C\) at the remaining slots.

If \(h=1\), set \(x=y,\ z=0\).
The factor \(1-z/y\) must occupy a zero slot for a nonzero product.
The average is \((L/d)\mathcal C(y^{[k]},0^{[L-1]})\).
This gives (2) by (5), since \(L/d\ge1/2\) and \(|e^{-ks}\alpha_1^k|=1\).

If \(h=2\), let
\[
     U(z)=N^{-1}\left(e^{\mathrm i k\theta}F_y(z)
                        +e^{-\mathrm i k\theta}F_{\bar y}(z)\right),
              \qquad \tau=|1-y/\bar y|=2|\sin\theta|.
\]
At \(z=\bar y\), the second term is zero by \(P(\bar y)=0\).
For \(F_y(\bar y)\) the two factors for \(y,\bar y\) must occupy respectively a \(\bar y\) slot and a \(y\) slot.
Thus
\[
      U(\bar y)
       =e^{\mathrm i k\theta}\frac{kL}{d(d-1)}\tau^2
                         \mathcal C(y^{[k-1]},\bar y^{[L-1]}).         \tag{7}
\]
Choose \(C_1\ge1\) such that the absolute value of every logarithm of a modulus in (5), also after polarization, is at most \(C_1 B\).
If \(\tau\ge e^{-4C_1 B}\), (7) gives \(|U(\bar y)|\ge(\eta/2)e^{-9C_1 B}\).
The coefficient norm is at least this quantity divided by \(L+1\).

It remains to consider \(\tau<e^{-4C_1B}\).
At zero the same conditioning gives
\[
 \frac{F_y(0)}N=
      \frac{L(L-1)}{d(d-1)}\mathcal C(y^{[k]},0^{[L-2]})
      +\frac{kL}{d(d-1)}
             (1-y/\bar y)\mathcal C(y^{[k-1]},0^{[L-1]}).           \tag{8}
\]
In fact the first distinguished factor must take a zero slot, and the second can take either kind.
The second term in (8) has modulus at most \(\tau e^{C_1B}\).

Choose \(\varepsilon=\pm1\) with \(|e^{\mathrm i\theta}-\varepsilon|\le\tau\), which is possible by comparing squared distances to \(1\) and \(-1\).
Then \(|y-\varepsilon r|\le r\tau\) and \(|e^{\mathrm i k\theta}-\varepsilon^k|\le k\tau\).
The value
\(\mathcal C((\varepsilon r)^{[k]},0^{[L-2]})\)
is real, since \(C\) has real coefficients, and its modulus is at least \(e^{-C_1B}\).
Changing a single slot of a polarized value in the disk from \(\varepsilon r\) to \(y\) changes that value by at most \(\tau e^{C_1B}\).
Indeed with the other slots fixed, the affine coefficient is at most \(e^{C_1B}/r\) by the bound on the disk of radius \(r\).
Consequently \(e^{\mathrm i k\theta}F_y(0)/N\) differs from the real number
\[
     \varepsilon^k\frac{L(L-1)}{d(d-1)}
                        \mathcal C((\varepsilon r)^{[k]},0^{[L-2]})
\]
by at most \((2k+1)\tau e^{C_1 B}=o(e^{-C_1 B})\).
The real number has modulus at least \(e^{-C_1 B}/8\) eventually.
The remaining term of \(U(0)\) is the complex conjugate of the first, so \(|U(0)|\gg e^{-C_1 B}\).
Together with (7) this proves (2) over the entire range of the angle.

<a id="trace"></a>
## Content of the ordinary trace

By [C998 v2, (7)](Yin_C_G0998_v2.md#upper),
\[
 [z^j] F_x=\sum_{t=0}^k H_{jt}p_{j+t}x^t,\qquad
 H_{jt}=\binom{j+t}{t}\binom{d-j-t}{k-t},\qquad \sum_t H_{jt}\le2N .
\]
The power sums of the \(\alpha_i\) are integers by Newton's identities, so \(W_k\) is integral.
For \(i>h\) we have
\[
             \|F_{\alpha_i}\|_{\rm coeff}
                 \le 2N \exp\big(k(s-\Delta)+O(B)\big)
\]
using the [uniform bound (5) there](Yin_C_G0998_v2.md#disk) on the \(p_j\), which uses only the discriminant estimate.
All \(d\) summands satisfy the same bound with \(\Delta=0\).
By the [reversal identity in C998 v2](Yin_C_G0998_v2.md#reverse),
\[
             z^L F_{\alpha_i}(1/z)=\alpha_i^k F_{1/\alpha_i}(z).
\]
Reversal in degree \(L\) preserves the coefficient norm.
After dividing the reversed trace by \(Ne^{ks}\), the omitted \(i>h\) cost at most \(e^{-\eta d\Delta+O(B)}\), which is negligible compared with the lower bound (2) by (1).
This proves nonvanishing and the first assertion of (3).

Let \(J=\operatorname{ord}_0 W_k\).
The [reversal argument for the first coefficient](Yin_C_G0998_v2.md#content) gives \(J\le d/2\), since for \(W_k/d\) the zeroth moment of the weights \(1/d\) is one, \(P\) is reciprocal and \(k\le d/2\).
Also the binomial average giving [C998 v2, (8)](Yin_C_G0998_v2.md#upper) uses only \(|d^{-1}\sum_i\alpha_i^t|\le e^{st}\) and the upper bound on the \(p_j\).
It gives
\[
        |[z^J]W_k|\le N\exp\left(ks-\tfrac14\eta s(L-J+1)+O(B)\right)
\]
after absorbing \(\log d\) into the error.
The positive content is at most this absolute value.
Using the first assertion of (3) and \(L-J\ge d/2-k\) proves the second one.

<a id="height"></a>
## Passage to Mahler height

For \(k\le(1/2-\delta)d\) the second bound of (3) gives \(h_{\rm coeff}(W_k)\gg_{\eta,\delta}ds\) by (1).
For \(Q=P+\lambda z^kW_k\) put \(M=\mathfrak m(Q)\).
The proof of [C998 v2, (22)](Yin_C_G0998_v2.md#places) gives
\[
           h_{\rm coeff}(W_k)
                     \ll_\eta 1+M+\sqrt{d\Lambda(1+M)} .
\]
For the resultant in that comparison we need \(\gcd(P,Q^\sigma)=1\) at every embedding.
Here \(W_k\) is a nonzero integer polynomial of degree at most \(L<d\), so by irreducibility over the rationals it is nonzero at every root \(\alpha\) of \(P\).
Thus \(Q^\sigma(\alpha)=\sigma(\lambda)\alpha^k W_k(\alpha)\ne0\), as required.
Also \(\deg Q\le d\), the perturbation starts at order at least \(k\ge\eta d\), and scaling and shifting preserve its projective coefficient height.
If \(1+M\le d\Lambda\), squaring gives \(1+M\gg_{\eta,\delta}ds^2/\Lambda\).
Otherwise this bound is immediate since \(s\to0\).
The right side tends to infinity, which gives (4).

The coefficient norm estimate holds at \(k=d/2\).
In the two-root case the content estimate does not exclude cancellation of the primitive height at that endpoint.
Also (1) can fail if several different radial levels approach each other.
The proof gives no construction of the small-height comparison polynomials needed for a resolution of the original question.

## Assessment history

### Decision tied-maximum

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:20 |
| status | proved |
| reason | I adopt (2)–(4) after R2865 and its check of the corrected coprimality explanation. I checked the projection of the disk, the forced opposite slots, the real lower bound when the two phases are close, and why the ordinary integral trace of degree below d is nonzero at every root of P. The result answers the two-root test of v2. At the midpoint the norm estimate still holds, while the comparison with the first nonzero coefficient may give no growing lower bound after removing content. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C998 v3](#statement) | Lower bound despite phase cancellation when the top modulus is attained once or twice and the next radial level is sufficiently separated, with an application to the ordinary trace. |
| argument | [After removing the two roots](#disk) | Comparison of reflected logarithms and the polarization on the smaller disk. |
| argument | [Evaluations](#values) | Opposite slots and the case of close arguments. |
| argument | [Trace and content](#trace) | Reversal, omitted terms, first nonzero coefficient and integral content. |
| argument | [All places](#height) | Coprimality of the perturbation and the coefficient to measure comparison. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#statement) | Initial assumptions, notation and subset polynomials. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#limits) | The open two-root test. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#upper) | Positive binomial average and coefficient bound. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#reverse) | Reversal identity. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#content) | Position of the first nonzero coefficient. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#disk) | Coefficient bound for the input. |
| dependency | [C998 v2](Yin_C_G0998_v2.md#places) | Height estimate using a nonzero resultant. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Record reduction. |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | Absolute logarithmic Mahler height. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Gram determinant scale. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | Discriminant bound for reflected moments. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#composition) | Direct open disk proof for the symmetric polarization. |
| support | [R2865](../audits/reviews/Yin_R_G2865_v1.md#recheck-of-the-corrected-height-comparison) | The exact corrected body and its resultant comparison. |
| support | [BBL09](../audits/literature/BBL09/readme.md#disk-coincidence) | Attribution of the disk coincidence principle proved locally. |
| review | [R2865](../audits/reviews/Yin_R_G2865_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-tied-maximum)
