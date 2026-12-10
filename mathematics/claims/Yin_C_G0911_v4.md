---
author: Yin
---

# Frobenius resultants from the Mahler measure of a nonreciprocal auxiliary polynomial

<a id="outer-bound"></a>
## A degree-linear estimate with every exterior signature allowed

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit, \(d=\deg P\), \(m=m(P)=\log M(P)\), and \(D_b(P)=\prod_{P(z)=0}P(z^b)\) for an integer \(b\ge2\).
Let \(C\) be a monic cyclotomic product, including the possibility \(C=1\), and put \(T=PC\) and \(D=\deg T\).
Let \(f\in\mathbb Z[X]\) have degree \(k\ge1\), nonzero constant term, and no common root with \(f^*(X)=X^kf(1/X)\).
Write \(m_f=\log M(f)\) and \(\mathcal R_f=|\operatorname{Res}(f,f^*)|\ge1\).
Suppose that \(|T(z)|\le A|f(z)|\) on the unit circle for some \(A\ge1\).
Then
\[
 \frac{\log|D_b(P)|}{d}
 \le \left(1+\frac{bk}{d}\right)\log A
       +\frac{b(D-k)}d\,m
       +\frac{D+bk+2\sqrt b\,k}{d}\,m_f
       -\frac{\sqrt b}{d}\log\mathcal R_f.                        \tag{1}
\]
The polynomial \(P\) can have any number of roots outside the circle.
The auxiliary \(f\) can have roots on both sides of the circle with arbitrary multiplicities.
In particular bounded \(A,m,m_f,D/d,k/d\) give a degree-independent bound at each fixed \(b\).
For a monic integral \(f\) in a completion \(T=X^n f\pm f^*\), the boundary inequality holds with \(A=2\).

<a id="auxiliary-energy"></a>
## Controlling the reflected roots through an integer resultant

For a polynomial \(H\) with nonzero constant term and roots \(z_j\), counted with multiplicity, put
\[
 u_j=z_j/\max(1,|z_j|)^2,\qquad
 G_H(Z)=\prod_j(1-\overline{u_j}Z).
\]
Then \(|H(z)|=e^{m(H)}|G_H(z)|\) on \(|z|=1\).
The reflected roots \(c_j\) of \(f\) all have modulus less than one because \(f\) has real coefficients and \(\gcd(f,f^*)=1\).
Define \(s_\ell=\sum_j c_j^\ell\) and \(E_f=\sum_{\ell\ge1}|s_\ell|^2/\ell\).
The series converges absolutely for each fixed \(f\) and satisfies
\[
              E_f\le 2k m_f-\log\mathcal R_f.                      \tag{2}
\]
In fact for roots \(x,y\) of \(f\), dividing \(|1-x\bar y|\) by \(\max(1,|x|)\max(1,|y|)\) gives \(|1-u_x\bar u_y|\) on the same side of the circle and \(|u_x-u_y|\) on opposite sides.
In the latter case the first quantity is at least the second by the disk identity
\[
 |1-u_x\bar u_y|^2-|u_x-u_y|^2=(1-|u_x|^2)(1-|u_y|^2).
\]
This is the pair comparison in the [reflected resultant argument](Yin_C_G0345_v280.md#reflection).
With \(a_f\) the leading coefficient of \(f\), \(\mathcal R_f=|a_f|^{2k}\prod_{x,y}|1-x\bar y|\) because the roots occur with their conjugates.
The resulting upper bound is \(e^{2k m_f}\prod_{i,j}|1-c_i\bar c_j|\).
Expansion of the logarithms gives \(-E_f\) for the logarithm of the last product, proving (2).

<a id="disk-transfer"></a>
## Transferring the boundary inequality to the full powered list

The polynomial \(G_f\) has no zero on the closed disk.
The maximum modulus principle applied to \(G_T/G_f\) gives
\[
                 |G_T(w)|\le A e^{m_f-m}|G_f(w)|\qquad(|w|\le1),       \tag{3}
\]
since \(m(T)=m\).
Applied to \(T/G_f\) and \(T^*/G_f\), it gives \(|T(w)|,|T^*(w)|\le A e^{m_f}|G_f(w)|\) on that disk.
For an exterior argument the reversal identity and real coefficients give \(|T(z^b)|=|z|^{bD}|T^*(u_z^b)|\).
For an interior or boundary argument \(u_z=z\).
The product \(\prod_{P(z)=0} C(z^b)\) is a nonzero rational integer, since a power of such a conjugate cannot be a root of unity.
Also \(D_b(P)\ne0\) since the positive absolute logarithmic height of a conjugate increases under \(b\)-th powering.
It follows that
\[
 \log |D_b(P)|\le bD m+d(\log A+m_f)+
                         \sum_{P(z)=0}\log |G_f(u_z^b)|.                \tag{4}
\]

To bound the last sum, extend it to the roots of \(T\).
The full contribution of roots \(z\) of \(C\) is at least \(-(\deg C)m_f\), since \(u_z=z\) there and the product of \(f(z^b)\) over \(C\) is a nonzero integer.
For each reflected root \(c_i\) of \(f\), use all \(b\) roots \(\omega\) of \(\omega^b=c_i\).
Factoring \(1-\bar c_i u^b\) and taking absolute values gives the exact identity
\[
 \prod_{T(z)=0}|G_f(u_z^b)|
     =\prod_{i=1}^k\ \prod_{\omega^b=c_i}|G_T(\omega)|.
\]
By (3) the right side is at most
\[
 (Ae^{m_f-m})^{bk}\prod_{i,j}|1-\bar c_j^{\,b}c_i|.
\]
The logarithm of this last product is
\(-\sum_{\ell\ge1}\Re(s_\ell\overline{s_{b\ell}})/\ell\).
Cauchy–Schwarz bounds it above by \(\sqrt b\,E_f\) since the second square sum is \(b\) times a subseries of \(E_f\).
Insert these estimates into (4), including the contribution from \(C\), and then apply (2) to obtain (1).

<a id="half-seeds"></a>
## Both canonical halves of any reciprocal minimum

Every monic irreducible reciprocal unit minimum \(P\) of degree \(d=2h\ge4\) and positive measure has [two explicit monic integral seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) \(f_\pm\) of degree \(h+1\), satisfying \(X^h f_\pm+f_\pm^*=(X+1)P\).
For either seed, its monic reciprocal gcd divides \((X+1)P\) and has smaller degree than \(P\).
It is either \(1\) or \(X+1\), as \(P(-1)\ne0\).
In the second case cancel \(X+1\) in the identity, which gives a coprime seed of degree \(h\) with the same Mahler measure and full polynomial \(P\).
In both cases \(D-k=h\), \(k/d\le3/4\), \(D/d\le5/4\).
Thus for **each** original half seed,
\[
 \frac{\log|D_b(P)|}{d}
 \le (1+3b/4)\log2+(b/2)m(P)
       +(5/4+3b/4+3\sqrt b/2)m(f_\pm).                               \tag{5}
\]
In particular take a reciprocal unit \(\alpha\) whose positive powers all preserve degree \(d\), and let \(P_a\) be the minimum of \(\alpha^a\) with \(u<a\,m(\alpha)<v\).
At a fixed prime \(p\), the [coefficient digit bound](Yin_C_G0911_v1.md#digits) implies
\[
 \min_{\epsilon=\pm1}m(f_{\epsilon,a})
 \;\ge\;
 \frac{(v_p(a)+1)\log p-(1+3p/4)\log2-pv/2}
      {5/4+3p/4+3\sqrt p/2}.                                         \tag{6}
\]
Here \(f_{\epsilon,a}\) are the two specified integer halves of \((X+1)P_a\).
Consequently if a single positive interval admits a uniform bound for the smaller half-seed measure of every such minimum, the [prescribed-interval theorem](Yin_C_G0911_v1.md#window) gives an unrestricted positive gap.
Degree two can be included by increasing the resultant bound, since only finitely many quadratic minima lie in a bounded interval.
In each window of \(N\ge1\) consecutive exponents, multiples of \(p^j\) occupy at least \(\lfloor N/p^j\rfloor\) places, and both seeds there obey (6) with \(v_p(a)\ge j\).
This tests total logarithmic measure of the seeds even when both have many exterior roots, the regime left by the [one-sided delay estimate](Yin_C_G0345_v3.md#half-degree).

<a id="linear-salem"></a>
## Moving Pisot seeds up to the Salem degree scale

Suppose \(T=X^nf\pm f^*=PC\) is a Salem completion as in the [moving-seed theorem](Yin_C_G0911_v2.md#moving-pisot-seeds), with Pisot root \(\tau\), Salem root \(\sigma\), and \(\gcd(f,f^*)=1\).
Here \(m_f=\log\tau\), \(m=\log\sigma\), and the [cyclotomic degree estimate](Yin_C_G0911_v2.md#moving-seed-cofactor) gives \(0\le D-d\le12k\).
For bounded \(m,m_f\), rearranging (1) gives
\[
               d^{-1}\log|D_p(P)|\le \log2+p m +m_f+O_{p,m_{\max},m_{f,\max}}(k/d). \tag{7}
\]
If \(m\le B\) and \(n\to\infty\), the [full-completion lower bound](Yin_C_G0345_v3.md#statement) gives \(m_f\le m+O((1+\log n)/n)\) since the seed has one exterior root.
Hence (7) gives
\[
       d^{-1}\log|D_p(P)|\le \log2+(p+1)m+
                      O_{p,B}\!\left(k/d+(1+\log n)/n\right).          \tag{8}
\]
The normalized log resultant stays bounded for \(k=O(d)\), and the error tends to zero for \(k=o(d)\).
The comparison uses all root pairs of the original minimal polynomial.
It also gives (7) at bounded delay whenever the Pisot roots are uniformly bounded.
The existence of a uniformly bounded auxiliary measure on the unrestricted positive window remains open.

## Assessment history

### Decision auxiliary-mahler-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:33 |
| status | proved |
| reason | The reflected-root energy, transfer to the full powered list, half-seed bounds and Salem degree range have passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Auxiliary Mahler measure estimate](#outer-bound) | Auxiliary Mahler measure estimate. |
| argument | [Integer resultant and square sum](#auxiliary-energy) | Integer resultant and square sum. |
| argument | [Transfer to both full root lists](#disk-transfer) | Transfer to both full root lists. |
| argument | [Canonical half-degree completions](#half-seeds) | Canonical half-degree completions. |
| argument | [Moving Pisot seeds](#linear-salem) | Moving Pisot seeds. |
| dependency | [Reflected pair comparison](Yin_C_G0345_v280.md#reflection) | Reflected pair comparison. |
| dependency | [Two explicit half-degree seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Two explicit half-degree seeds. |
| dependency | [Coefficient divisibility under powering](Yin_C_G0911_v1.md#digits) | Coefficient divisibility under powering. |
| dependency | [Prescribed positive interval](Yin_C_G0911_v1.md#window) | Prescribed positive interval. |
| dependency | [Cyclotomic degree bound](Yin_C_G0911_v2.md#moving-seed-cofactor) | Cyclotomic degree bound. |
| dependency | [One-sided radial lower bound](Yin_C_G0345_v3.md#statement) | One-sided radial lower bound. |
| review | [Independent review](../audits/reviews/Yin_R_G1135_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-auxiliary-mahler-transfer)
