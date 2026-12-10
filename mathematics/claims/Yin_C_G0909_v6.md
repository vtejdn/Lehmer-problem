---
author: Yin
---

# A power-law boundary tail for nonreal exterior roots

<a id="complex-tail"></a>
## A bounded number of contributing outer roots

Let \(P\) be a monic reciprocal integral polynomial of positive logarithmic Mahler measure and unit constant coefficient.
List its exterior roots with multiplicities as \(\alpha_i=e^{b_i}\omega_i\), with \(|\omega_i|=1\) and \(0<b_i\le b=\max_i b_i\).
Take any integer \(h\ge1\) and any signed product \(D\) of monic cyclotomic polynomials.
Write \(\mu=h\,m(P)=h\sum_i b_i\), \(y=hb\), \(X=\log(1/y)\), and \(f=\log|P^hD|-\mu\) on the circle with Haar probability measure.
The following are two sufficient radial hypotheses, each with a fixed parameter \(K\ge1\):
\[
 \sum_i(b_i/b)^2\le K,\qquad\text{or}\qquad
 \#\{i:b_i\ge b/X\}\le K.                                                   \tag{1}
\]
There exist \(c_K,\delta_K,\mu_K>0\) such that under either hypothesis and \(0<\mu<\mu_K\),
\[
 \int_{\{|f|>c_K\max(b^{-1/2},\,1/(b\|f\|_1))\}} |f|\,d\nu\ \ge\ \delta_K.
                                                                                \tag{2}
\]
All exterior arguments and all signed cyclotomic multiplicities are allowed.
The constants allow an arbitrary common multiplicity \(h\), whereas the counts and the squared radial sum in (1) refer to \(P\) before this multiplication.
For a bounded centered first moment the threshold in (2) is at least a constant times \(1/b\).
In particular (2) supplies an absolute first moment at a power-law level in \(1/b\) for every bounded number of nonreal and real exterior roots.
The unrestricted real-root result already allows arbitrarily many exterior roots. [Real exterior pairs](Yin_C_G0909_v5.md#real-tail)

<a id="complex-crossing"></a>
## A positive proportion of nonintegral radial coordinates

For the first hypothesis in (1) take \(H=\{i:b_i\ge b/2\}\).
For the second take \(H=\{i:b_i\ge b/X\}\).
For sufficiently small \(\mu\), both choices contain a maximal root, are closed under conjugation, and have size \(1\le l\le4K\).
Set \(S_n=\sum_{i\in H}\alpha_i^n\), which is real.
Let \(n_*\) be the first \(n\ge\lceil 1/b\rceil\) such that \(h|S_n|/n\ge1/4\).
We first prove existence and the localization
\[
             X/2<bn_*\le X+(l+3)\log(2+X)+O_l(1).                               \tag{3}
\]
Here \(y\le\mu\to0\), so \(X\to\infty\).
For \(1\le bn\le X/2\), \(h|S_n|/n\le l y e^{X/2}=l\sqrt y\).
For the other bound let \(v=\lfloor1/b\rfloor\) and \(M=\lceil[X+(l+3)\log(2+X)]/(vb)\rceil\).
Then \(1/2\le vb\le1\), and at least one of the numbers \(z_i=(e^{-b}\alpha_i)^v\), \(i\in H\), has modulus one, while all have modulus at most one.
The [elementary Turán block estimate](Yin_C_G0917_v3.md#block) supplies \(M\le a<M+l\) with \(|\sum_{i\in H}z_i^a|\gg_l(M+1)^{-(l-1)}\).
For \(n=va\), writing \(x=bn\), we have \(h|S_n|/n=(y e^x/x)|\sum z_i^a|\gg_l X^3\) for large \(X\).
This proves (3).

Put \(I=[n_*-\lfloor1/(10b)\rfloor,n_*)\cap\mathbb N\), of cardinality \(L\asymp b^{-1}\).
For \(1\le u\le\lfloor1/(10lb)\rfloor\), the polynomial \(\prod_{i\in H}(Z-\alpha_i^u)\) expresses \(S_{n_*}\) as a linear combination of \(S_{n_*-ju}\), \(1\le j\le l\), with sum of absolute coefficients at most \(C_l=(1+e^{1/(10l)})^l\).
Hence at least one of these preceding indices \(n\) has \(h|S_n|/n\ge1/(4C_l)\).
It lies in \(I\) and satisfies \(h|S_n|/n<1/4\) by minimality, since (3) places the whole interval above \(1/b\).
Each index occurs for at most \(l\) different \(u\), so these inequalities hold for \(\gg_K L\) distinct indices.
This is the [strided recurrence for a first crossing](Yin_C_G0904_v179.md#propagate); the factor \(h\) changes the location through \(X=\log(1/(hb))\).

Put \(\phi(t)=2(\cosh t-1)\), \(R_j=\sum_i\omega_i^j\phi(jb_i)\), and \(U_n(R)=n^{-1}\sum_{d\mid n}\mu_{\rm M}(d)R_{n/d}\), where \(\mu_{\rm M}\) is the Möbius function.
Uniformly on \(I\), we claim
\[
                        hU_n(R)=hS_n/n+o_K(1)\quad(\mu\to0).                    \tag{4}
\]
Write \(x=nb\), so \(x\asymp X\) and (3) bounds \(x\) from above.
In the term with \(d=1\), replacing the contribution of \(H\) by \(S_n\) costs at most \(2l h/n\).
The total cost on \(H\) from \(d\ge2\) is \(O_l((h/n)x^2e^{x/2})\), since \(\phi(t)\le t^2e^t\) and \(\sum_{d\ge2}d^{-2}<\infty\).
Both costs tend to zero since \(h/n=y/x\) and \(ye^{x/2}\le\sqrt y\,(2+X)^{O_K(1)}\).
For \(i\notin H\) sum over all divisors using \(\phi(t/d)\le d^{-2}\phi(t)\), from the positive even-power series.
Under the first hypothesis the same series gives \(\phi(nb_i)\le4(b_i/b)^2\phi(x/2)\).
Thus the entire complementary contribution is at most \(4\zeta(2)K(y/x)\phi(x/2)=o_K(1)\).
Under the second hypothesis \(nb_i<x/X\le2\) for sufficiently large \(X\), so the contribution is at most
\[
 C h n\sum_{i\notin H} b_i^2
       \le C h n(b/X)\sum_i b_i\le C(x/X)\mu=o_K(1).
\]
These are the [radial divisor estimates](Yin_C_G0904_v180.md#radial) with the scaling by \(h\) retained.
Equation (4) proves \(\operatorname{dist}(hU_n(R),\mathbb Z)\ge\gamma_K>0\) for the selected indices.

<a id="complex-rows"></a>
## From radial coordinates to absolute first-moment tails

Let \(t_j\) be the signed power sum of the roots and poles of \(P^hD\), and let \(s_j\) be its signed power sum after projecting every root and pole onto its unit direction.
Conjugation and reciprocity pair each exterior root \(e^{b_i}\omega_i\) with the interior root \(e^{-b_i}\omega_i\); the roots of the signed correction already lie on the circle.
Consequently \(t_j-s_j=hR_j\).
The [integer Euler exponents](Yin_C_G0904_v176.md#integrality) give \(U_n(t)\in\mathbb Z\) by the formal expansion of the reversed signed product, normalized at zero.
It follows that \(|U_n(s)|\ge\gamma_K\) on the selected indices.
Let \(g\) be the signed logarithm of the monic factors on the projected directions.
The [projection identity](Yin_C_G0916_v1.md#projection) gives \(\|f-g\|_1\le2\mu\), and the logarithmic kernel gives \(\widehat g(j)=-s_j/(2j)\) for \(j>0\).

For \(B_n u=\sum_{j\mid n}\mu_{\rm M}(n/j)(j/n)\widehat u(j)\), we have \(B_ng=-U_n(s)/2\) and \(|B_nu|\le(\sigma_1(n)/n)\|u\|_1\).
The mean of \(\sigma_1(n)/n\) on \(I\) is bounded, since
\[
 \sum_{n\in I}\frac{\sigma_1(n)}n
 \le\sum_{d\le n_*} d^{-1}(L/d+1)\ll L+\log(2n_*)\ll_K L .
\]
The last bound uses (3) and \(X\le\log(1/b)\).
Discarding rows with \(\sigma_1(n)/n>A_K\), with \(A_K\) sufficiently large, leaves a set \(J\) of \(\gg_K L\) selected rows.
Thus \(|B_nf|\ge\gamma_K/2-2A_K\mu\ge\gamma_K/4\) for \(n\in J\).
The [short-interval Gram estimate and truncation](Yin_C_G0909_v5.md#real-rows) apply to these same rows: the absolute Gram row sum is bounded by
\[
 C n_*^{-2}\sum_{j\mid n}j^2(L/j+1)
 \le C n_*^{-2}(L\sigma_1(n)+n^2\zeta(2))\ll_K1,
\]
because each \(j\) has at most \(L/j+1\) multiples in \(I\).
The symmetric row bound and Parseval give \(\sum_{n\in J}|B_nu|^2\ll_K\|u\|_2^2\).
In particular \(\|f\|_2\gg_K b^{-1/2}\).
If the tail above a threshold \(T\) had absolute first moment smaller than \(\delta_K=\gamma_K/(8A_K)\), each selected row on \(u=f{\bf1}_{\{|f|\le T\}}\) would still have modulus at least \(\gamma_K/8\).
The Gram bound would force \(\|u\|_2^2\ge c'_K/b\), while \(\|u\|_2^2\le\min(T^2,T\|f\|_1)\).
Taking \(T=c_K\max(b^{-1/2},1/(b\|f\|_1))\) with \(\max(c_K,c_K^2)<c'_K\) proves (2).
The projection and Gram steps are unchanged from the real case; the nonreal step uses a Turán block and recurrence on the selected roots while estimating all remaining radii before rounding.
The result leaves configurations in which neither condition in (1) controls the contributing radii.

## Assessment history

### Decision nonreal-radial-crossing

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:39 |
| status | proved |
| reason | A first crossing for the largest nonreal contributions survives the complementary radial terms under either hypothesis, and the selected rows detect an absolute first-moment tail. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail for the two radial conditions](#complex-tail) | Tail for the two radial conditions. |
| argument | [First crossing and the remaining radii](#complex-crossing) | First crossing and the remaining radii. |
| argument | [Integral rows and value truncation](#complex-rows) | Integral rows and value truncation. |
| dependency | [Turán block estimate](Yin_C_G0917_v3.md#block) | Turán block estimate. |
| dependency | [Propagation of the crossing](Yin_C_G0904_v179.md#propagate) | Propagation of the crossing. |
| dependency | [Radial divisor estimates](Yin_C_G0904_v180.md#radial) | Radial divisor estimates. |
| dependency | [Integral Euler exponents](Yin_C_G0904_v176.md#integrality) | Integral Euler exponents. |
| dependency | [Radial projection](Yin_C_G0916_v1.md#projection) | Radial projection. |
| dependency | [Gram bound and truncation](Yin_C_G0909_v5.md#real-rows) | Gram bound and truncation. |
| review | [Complex crossing and absolute tail](../audits/reviews/Yin_R_G1185_v1.md#finding) | Complex crossing and absolute tail. |

## Current assessment

[Selected decision](#decision-nonreal-radial-crossing)
