---
author: Yin
---

# Selecting Pisot seeds for a Salem polynomial of bounded measure

<a id="delay-and-sign"></a>
## Root bounds according to the delay and sign

Let \(f\) be the minimal polynomial of a Pisot number \(\theta>1\), let \(c=f(0)\), \(q=|c|\), and put \(f^*(z)=z^{\deg f}f(1/z)\).
Suppose \(z^n f+\varepsilon f^*\), with \(n\ge1\) and \(\varepsilon\in\{1,-1\}\), has a Salem root \(\sigma>1\).
Put \(M=\sigma+\sigma^{-1}\).
If \(n\ge2\), or if \(n=1\) and \(\varepsilon c<0\), then
\[
                              \theta\le M+1.                         \tag{1}
\]
If \(n=1\) and \(\varepsilon c>0\), then
\[
                              0\le\theta-q\le M+2.                    \tag{2}
\]
In particular a sequence of unbounded Pisot roots representing bounded Salem numbers must on its diverging subsequence eventually use delay one and the matching sign, with \(q\to\infty\).
The [two-point estimate for a positive constant](Yin_C_G0345_v4.md#two-points) already gives a sharper two-sided estimate in its positive-sign, \(q\ge2\) case.

For the proof one may assume that \(f,f^*\) are relatively prime.
Indeed if they are not, irreducibility makes them proportional, and \(z^nf+\varepsilon f^*\) then has only the roots of \(f\) and roots of unity.
A Pisot minimal polynomial contains no Salem root.
Let \(r=1/\sigma\) and \(a=1/\theta\); the product \(z^nf+\varepsilon f^*\) is reciprocal up to sign, so \(r\) is a root.
The function
\[
                     U(z)=\frac{a-z}{1-az}\frac{f(z)}{f^*(z)}
\]
is holomorphic on a neighborhood of the closed disk after cancelling its one interior pole, and it has modulus one on the circle.
Consequently it maps the disk into the closed disk, including when it is constant.
Here \(U(0)=ca\) and \(U(r)=\varepsilon(r-a)/(r^n(1-ar))\).
The product of the interior root moduli gives \(q\le\theta\).

If \(\theta\le\sigma\), both (1) and (2) follow at once.
Suppose \(\theta>\sigma\), so \(r>a\).
The bound \(|U(r)|\le1\) gives \((r-a)/(1-ar)\le r^n\).
When \(n\ge2\) this is at most \(r^2\), hence \(a\ge(r-r^2)/(1-r^3)\), which is (1).
If \(\varepsilon c<0\), the real values \(U(0),U(r)\) have opposite signs and \(U\) is nonconstant.
Their pseudohyperbolic distance is then at least \(|U(r)|\), and Schwarz–Pick bounds it by \(r\).
This yields \((r-a)/(1-ar)\le r^{n+1}\) and proves (1) also at \(n=1\).
For the remaining case \(n=1\), the disk Schwarz–Pick bound gives \(|U(r)|\le(r+qa)/(1+rqa)\); the bound holds also for a unimodular constant.
Substitution gives \(\theta\le q+M+1+q/\theta\), hence (2).

The [Boyd representations for both signs](../audits/literature/MS12b/Yin_U001.md#ms12b-u001) give each Salem minimum \(P\) of degree \(d\) infinitely many Pisot polynomials \(A=z^j f\) with \(zA+A^*=(z^2+1)P\), and infinitely many with \(zA-A^*=(z-1)P\).
In the first identity \(n=j+1\) and \(\deg f=d+1-j\); in the second \(n=j+1\) and \(\deg f=d-j\).
Thus (1) controls any such representative with \(j\ge1\) or with the opposite sign at \(j=0\).
Boyd's theorem by itself gives no uniform upper bound for the smallest available Pisot root.
Indeed there are [unbounded positive-sign representatives at every fixed target](Yin_C_G0901_v577.md#statement).

<a id="seed-and-trace"></a>
## The least same-degree positive constant and the least interlacer trace

Let \(P(z)=z^m S(z+z^{-1})\) be a Salem minimum of degree \(2m\), with trace roots \(x_1,\ldots,x_{m-1}\in(-2,2)\) and \(x_m=M=\sigma+\sigma^{-1}\).
Write \(t=t(S)\) for the least positive leading coefficient of an integral polynomial of degree \(m-1\) strictly interlacing \(S\).
It exists since \(S'\) is a choice; it is the [least trace of a totally positive element of the trace-order codifferent](../ledger/Yin_L_G0462_v135.md#minimum).
Let \(q_{\min}(P)\) be the least positive integer \(q\ge2\) for which there is a monic Pisot minimal polynomial \(f\) of degree \(2m\), constant \(q\), satisfying \(zf+f^*=(z+1)P\).
For each fixed \(M_0>2\) and all these inputs with \(M\le M_0\),
\[
                          q_{\min}(P)\asymp_{M_0}t(S).                \tag{3}
\]
The same comparison holds for the least exterior Pisot root of these representatives.
The [inverse construction ensuring small excess](Yin_C_G0345_v34.md#interlacer) chooses \(q\sim t(S)/\log\sigma\) on shrinking Salem inputs with the additional requirement \(\theta-q\to0\).
Here the two-sided size comparison concerns the minimum over all positive constants of the stated same-degree inverses.

Choose a minimizing interlacer \(C\) and let \(c_i=C(x_i)/S'(x_i)>0\), so \(\sum_i c_i=t\).
Write \(D_k(z+z^{-1})=z^k+z^{-k}\) for the integral trace polynomials, and \(g_k(x)=(x+2)(D_k(x)-2)\) for \(k\ge1\).
Put \(B=17+4(M_0+2)\) and choose the least \(k\ge1\) such that \(c_m g_k(M)\ge Bt\).
Such a \(k\) exists even for arbitrarily small \(c_m>0\), since \(\sigma>1\).
If \(k=1\) then \(c_m g_1(M)\le t(M_0+2)(M_0-2)\).
For \(k\ge2\), writing \(w=(\log\sigma)/2>0\) gives
\[
    \frac{g_k(M)}{g_{k-1}(M)}
     =\left(\frac{\sinh(kw)}{\sinh((k-1)w)}\right)^2
     \le (2\cosh w)^2=M+2 .
\]
The inequality follows from the recurrence for \(\sinh(kw)\).
Thus \(Bt\le c_m g_k(M)\le Kt\), where \(K=\max\{(M_0+2)(M_0-2),(M_0+2)B\}\).
For \(i<m\), one has \(0<-g_k(x_i)\le4(x_i+2)\le16\), since every unit-circle root of \(P\) is nontorsion.

Take the remainder \(p\equiv g_k C\bmod S\) of degree below \(m\) and set \(f=P-(z-1)z^{m-1}p(z+z^{-1})\).
This is a monic integral polynomial of degree \(2m\) with \(zf+f^*=(z+1)P\) by the [reciprocal identity and remainder construction](../ledger/Yin_L_G0462_v135.md#seed).
Its constant term is \(q=1+\sum_i c_i g_k(x_i)\), by reading the leading coefficient in the partial fraction expansion of \(p/S\).
Hence \(1+(B-16)t\le q\le1+Kt\).
In the [inverse simplex criterion](Yin_C_G0345_v4.md#simplex), the interior residues are \(b_i=(M-x_i)c_i(-g_k(x_i))>0\) and satisfy
\[
                    \sum_{i<m}\frac{b_i}{2+x_i}
                        \le4(M_0+2)t<q+M/2 .
\]
This proves that \(f\) is a Pisot minimal polynomial, and proves the upper bound in (3).

Conversely let \(f\) be any such same-degree positive-constant inverse.
Let \(u_1=[z]f/f^*\) at zero and put \(j=u_1-q^2+1\).
The [integral trace numerator](Yin_C_G0345_v7.md#trace) strictly interlaces \(S\) with leading coefficient \(j\), so \(j\ge t\).
For \(U\) above, Schwarz–Pick at zero gives
\[
  |u_1-(\theta-1/\theta)q|
                   \le (\theta-q)(1+q/\theta).
\]
It follows that \(t\le j\le(\theta-q)(q+1/\theta+1+q/\theta)\le(M_0+2)(q+3)\), where (2) bounds \(\theta-q\).
Since \(q\ge2\), this proves the other half of (3).
The set of roots of the admissible representatives has a least member because bounded degree and bounded measure give only finitely many monic integral polynomials; (2) compares its infimum with \(q_{\min}(P)\).

The [trace-discriminant estimate](Yin_C_G0904_v71.md#size) already gives \(d/|\operatorname{disc}P|^{1/d}\le 2t(S)\) by applying its equation (5) to a minimizing interlacer and using its endpoint factor \(E\ge1\).
The [variation estimate for general powers](Yin_C_G0904_v205.md#transport) gives a related bound from integral moments.
In a fixed positive measure interval the [two-block determinant](Yin_C_G0911_v3.md#critical-index) therefore already bounds each fixed-prime normalized mixed resultant when \(t(S)\) is bounded.
Formula (3) identifies the arithmetic condition for choosing a bounded Pisot root within the specific same-degree inverse class above.
It gives no uniform bound for \(t(S)\) over all Salem trace polynomials.

## Assessment history

### Decision pisot-seed-and-interlacer

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:33 |
| status | proved |
| reason | The delay and sign estimates and both directions of the same-degree trace comparison have been independently verified. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Permitted delays and signs at a large seed](#delay-and-sign) | Permitted delays and signs at a large seed. |
| argument | [Least same-degree positive seed and interlacing trace](#seed-and-trace) | Least same-degree positive seed and interlacing trace. |
| dependency | [Boyd representations for both signs](../audits/literature/MS12b/Yin_U001.md#ms12b-u001) | Boyd representations for both signs. |
| dependency | [Integral representation from a trace numerator](../ledger/Yin_L_G0462_v135.md#seed) | Integral representation from a trace numerator. |
| dependency | [Strict inverse simplex](Yin_C_G0345_v4.md#simplex) | Strict inverse simplex. |
| dependency | [Strict integral trace numerator](Yin_C_G0345_v7.md#trace) | Strict integral trace numerator. |
| review | [Independent review](../audits/reviews/Yin_R_G1133_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-pisot-seed-and-interlacer)
