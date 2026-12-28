---
author: Yin
---

# Omitting poles at a cost given by an average logarithm

<a id="origin"></a>
## Large residues in short arcs

I developed this refinement for Sheng Yin on 28 December 2026 UTC in the [integral inverse test](../strategies/Yin_S_G0042.md#supply) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The maximum of the local masses in the [sign estimate](Yin_C_G0961_v8.md#bound) charges the whole function for the worst interval.
I use some of the available degree to multiply by a positive trigonometric polynomial that is small near concentrations of omitted mass.
The loss then depends on an average logarithm and is bounded in particular by a logarithm of the total mass.

<a id="result"></a>
## An estimate after arbitrary omissions

Use the [rational function, poles, signs and paired list](Yin_C_G0961_v8.md#list) of C961 v8.
Thus \(F\) is holomorphic at zero with boundary real part \(1/2\) away from the poles, \(g\) is its total disk pole mass and \(A_L\) is the absolute sum of its first \(L\) Taylor coefficients.
Omit any set \(O\) of simple circle poles before forming the list, with no bound on individual weights.
Write
\[
  \rho=\sum_{\xi\in O}|\gamma_\xi|\delta_{\xi},\qquad
  D(x)=1+\frac{L}{B}\int_{\mathbb T}
           \frac{d\rho(e(y))}{(1+L\|x-y\|)^2},\qquad
  J_B=\int_0^1\log D(x)\,dx
\]
for \(B\ge1+A_L\), where \(e(x)=\exp(2\pi i x)\), \(\|\cdot\|\) denotes distance to the nearest integer and \(x,y\) are in turns.
Here \(D\) is a positive function of angle.
Let \(d\sigma\) be normalized arclength.
Take \(0<\delta<1/2\), integers \(L\ge2,\ L/2\le M\le(1-\delta)L\), and delete \(0\le a\le(L-M)/8\) entries from the paired list \(Z_0\) to form \(Z\).
If \(|Z|<M\), then with the [disjoint arc sum](Yin_C_G0961_v6.md#statement) we have
\[
 \boxed{
 \int\log^+(|F|/B)\,d\sigma\le
           J_B+C_\delta\left(1+g+
                 \frac{\mathcal P_M(Z)+a^2}{L}\right)
 } .                                                                    \tag{1}
\]
In particular \(J_B\le\log(1+2\rho(\mathbb T)/B)\) by integration and Jensen's inequality.
There is no requirement that the omitted poles be separated.

<a id="mask"></a>
## A positive polynomial adapting to the omitted mass

Put \(s=\lfloor(L-M)/2\rfloor\) and \(q=1+\lfloor s/2\rfloor\).
Thus \(q\gg_\delta L\), including the bounded values of \(L\).
For \(K_q(x)=q^{-1}|\sum_{j=0}^{q-1}e(jx)|^2\) use the positive averaging kernel
\[
                 K(x)=K_q(x)^2\Big/\int_0^1 K_q^2 .
\]
This is the normalized square of the [Fejér kernel](../audits/literature/DTU17/readme.md#edition).
It has degree \(2(q-1)\le s\), and
\[
     K(x)\ll\frac{q}{(1+q\|x\|)^4},\qquad
     \int_0^1 K(x)(1+L\|x\|)^2\,dx\ll_\delta1 .
\]
Indeed \(K_q\ll q/(1+q\|x\|)^2\) by the geometric sum and \(K_q\gg q\) on \(\|x\|\le1/(4q)\) by the sine formula, so its squared integral is comparable to \(q\).

The function \(W_1=K*(1/D)\) is a strictly positive trigonometric polynomial of degree at most \(s\) with \(W_1\le1\).
Convexity of the negative logarithm gives
\[
      -\int\log W_1\,d\sigma\le J_B,\qquad
                     W_1(x)\ll_\delta D(x)^{-1}.                     \tag{2}
\]
For the second inequality use \(D(x)\le(1+L\|x-y\|)^2 D(y)\) by the triangle inequality and then the second moment bound for \(K\).
On any arc \(I\) of length \(1/L\) we have \(D(x)\ge1+L\rho(I)/(4B)\) for \(e(x)\in I\).
Therefore
\[
                       \int_I W_1\,d\rho\ll_\delta B/L.               \tag{3}
\]

<a id="assembly"></a>
## Keeping the signs and removing the large local cost

Use the [paired construction](Yin_C_G0961_v8.md#replacement) for the chosen signs, omitted points and deletions at length \(L'=L-s\).
Indeed \(L'/2\le M<L'\), \(L'-M\ge(L-M)/2\) and \(a\le(L'-M)/4\).
The construction of its polynomial uses no estimate for the omitted weights.
It produces a real trigonometric polynomial \(W_0\) of degree below \(L'\) with \(\int|W_0|\,d\sigma=1\) and
\[
  -\int\log |W_0|\,d\sigma\ll_\delta
               1+g+\frac{\mathcal P_M(Z)+a^2}{L}.
\]
It has all the required interior zeros and gives only nonnegative surviving coefficients at the retained circle poles in the convention of v8.

Put \(W=W_0W_1\).
The degree is below \(L\), the signs and pole cancellations still hold and \(\int|W|\,d\sigma\le1\).
By (3) and the [weighted sampling proof of v8, (3)](Yin_C_G0961_v8.md#transfer) applied to \(W_0\) at length \(L\) with measure \(W_1\rho\),
\[
                 \sum_{\xi\in O}|\gamma_\xi|\,|W(\xi)|
                    =\int|W_0|W_1\,d\rho\ll_\delta B .
\]
Repeat the [transform argument](Yin_C_G0961_v8.md#transfer) for \(WF\).
The bound of one on the absolute mean suffices for the estimate \(A_L\) on the absolute constant term and on the integral of the product with the Taylor prefix.
The sum of the negative parts of the surviving coefficients is \(O_\delta(B)\).
Hence their absolute sum is \(O_\delta(B)\) by the signed sum identity, and
\[
                         \int\log^+(|WF|/B)\,d\sigma\ll_\delta1 .
\]
Finally \(\int\log^+(1/|W|)\,d\sigma\le\log2-\int\log|W|\,d\sigma\).
Adding the two costs using (2) proves (1).

<a id="consequence"></a>
## What must remain after discarding all small coefficients?

Suppose \(bF\) has integer Taylor coefficients for an integer \(b\ge1\).
Under the size and deletion conditions of (1), with \(0<g\) sufficiently small, the [integer series bound](Yin_C_G0147_v288.md#poles) and the [radial passage in v8](Yin_C_G0961_v8.md#arithmetic) give
\[
      \log\log(1/g)\ll_\delta
        1+\log(bB)+J_B+\frac{\mathcal P_M(Z)+a^2}{L}.                \tag{4}
\]
For the two standard seeds in [v8, (6)](Yin_C_G0961_v8.md#arithmetic), \(g=\mu=m(P)\), \(b=1,\ B=2,\ L=n+1\) and \(m(P)\gg n^{-3}\).
In particular, for an absolute \(c>0\) sufficiently small one can omit **any** collection of boundary poles of total absolute coefficient at most \([\log(1/\mu)]^c\).
With \(M=\lceil L/2\rceil\) and \(a=0\), the remaining signs have \(q_0\) cyclic changes satisfying
\[
                  r+q_0/2\gg\sqrt{n\log\log(1/\mu)}                 \tag{5}
\]
as \(\mu\to0\), where \(r\) is the number of interior roots of \(P\).
Indeed (4) absorbs the total mass estimate for \(J_B\) by fixing \(\delta=1/4\) and choosing \(c\) small.
The occupancy sum is at most \((r+q_0/2)^2\), and the alternative \(|Z|\ge M\) gives (5) directly since \(\log\log(1/\mu)\ll\log(2n)\).
There are at most \(2n+1\) boundary poles, so one may discard all coefficients of modulus at most \([\log(1/\mu)]^c/(2n+1)\).
This removes the dependence of that threshold on the local spacing.
The argument gives a necessary condition on both standard inverses and does not produce one of small cost.

## Assessment history

### Decision average-cost

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:20 |
| status | proved |
| reason | I accept the review of the degree split, the positive factor and its application to arbitrary omissions. The cost uses the logarithm before integration and allows a growing total omitted mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Estimate](#result) | Average logarithm for arbitrary omitted mass, with a bound by its total. Integers and two standard seeds. |
| argument | [Positive factor](#mask) | Degree, smoothing and the weighted local bound. |
| argument | [Assembly](#assembly) | Degree budget, sampling and the mean of the logarithm. |
| argument | [Consequence](#consequence) | Integers and two standard seeds, with proofs. |
| support | [Origin](#origin) | Local estimate being refined. |
| dependency | [C961 v8](Yin_C_G0961_v8.md#list) | Sign prescription, paired points and pole weights. |
| support | [C961 v8](Yin_C_G0961_v8.md#bound) | Comparison with the maximum over arcs. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#statement) | Disjoint arc sum. |
| support | [DTU17](../audits/literature/DTU17/readme.md#edition) | Normalization of the Fejér kernel. |
| dependency | [C961 v8](Yin_C_G0961_v8.md#replacement) | Signed multiplier for shortened degree budget. |
| dependency | [C961 v8](Yin_C_G0961_v8.md#transfer) | Sampling and decomposition into transforms. |
| dependency | [C961 v8](Yin_C_G0961_v8.md#arithmetic) | Radial passage, seed parameters and degree bound. |
| dependency | [C147 v288](Yin_C_G0147_v288.md#poles) | Total pole mass bound. |
| review | [R2490](../audits/reviews/Yin_R_G2490_v1.md#finding) | Isolated independent review of (1)–(5) and the standard seed application. |

## Current assessment

[Selected decision](#decision-average-cost)
