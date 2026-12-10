---
author: Yin
---

# Exact depth and Fourier energy of cyclotomic corrections under powering

<a id="depth"></a>
## The first changing coefficient of a cyclotomic product

Fix a prime \(p\) and write a monic cyclotomic product in the form
\[
 C=\prod_{\substack{u\ge1,\ p\nmid u\\e\ge0}}\Phi_{up^e}^{c_{u,e}},
 \qquad
 D=\prod_{u,e}\Phi_u^{\varphi(p^e)c_{u,e}},\qquad
 \ell=\min_{\substack{u,\ e>0\\ c_{u,e}>0}}v_p(c_{u,e}).
\]
All multiplicities are nonnegative, only finitely many are nonzero, and an empty minimum is \(+\infty\).
Write \(F_{[n]}\) for the monic polynomial on the full list of \(n\)-th powers of the roots of a monic \(F\).
For an integer polynomial let \(v_p(F)\) be the minimum valuation of its coefficients, with \(v_p(0)=+\infty\).
Then
\[
 v_p(C_{[p]}-C)=v_p(C-D)=\ell+1.                                      \tag{1}
\]
For every integer \(j\ge0\), \(C=B_{[p^j]}\) for some monic cyclotomic product \(B\) if and only if \(\ell\ge j\).
Indeed a target orbit of order \(up^e\) with \(e>0\) can only come from order \(up^{e+j}\), whose primitive roots map onto it with multiplicity \(p^j\).
The orbits of order prime to \(p\) can be kept with their original multiplicities since powering permutes each one.
This gives a preimage whenever the indicated divisibilities hold.

<a id="poles"></a>
## Detecting multiplicities at primitive roots

For \(p\nmid u\), \(e>0\), put \(h=\varphi(p^e)\).
The polynomial identity
\[
 \Phi_{up^e}(X)=\Phi_u(X^{p^e})/\Phi_u(X^{p^{e-1}})
\]
gives \(\Phi_{up^e}\equiv\Phi_u^h\bmod p\).
Define \(T_{u,e}=(\Phi_{up^e}-\Phi_u^h)/(p\Phi_u^h)\).
Its reduction is a rational function over \(\mathbb F_p\) with a pole of exact order \(h\) at each primitive \(u\)-th root and no other finite pole.
Indeed choose a primitive \(u\)-th root \(\zeta\) lifting the residue root in an unramified extension of \(\mathbb Q_p\).
Taking the ratio of the derivatives at \(\zeta\) gives
\[
 \Phi_{up^e}(\zeta)/p
 =\zeta^{p^e-p^{e-1}}
    \frac{\Phi'_u(\zeta^{p^e})}{\Phi'_u(\zeta^{p^{e-1}})}.
\]
The two derivative values are units because \(X^u-1\) has simple roots in characteristic \(p\).
Thus the integral numerator \((\Phi_{up^e}-\Phi_u^h)/p\) is nonzero at the residue root and the denominator \(\Phi_u^h\) vanishes there to order \(h\).

For \(\ell<\infty\) let \(F=\prod_{u,e>0}(1+pT_{u,e})^{c_{u,e}/p^\ell}\), where the product runs over the positive multiplicities with \(e>0\).
Then \(C/D=F^{p^\ell}\).
Use the Gauss valuation on rational functions, given by the minimum coefficient valuation on each polynomial and subtraction on quotients.
The reduction of \((F-1)/p\) is
\(\sum_{u,e>0}(c_{u,e}/p^\ell)\overline{T}_{u,e}\).
Choose a \(u\) for which a coefficient in this sum is nonzero modulo \(p\), and take the largest such \(e\) for that \(u\).
At a primitive \(u\)-th root its pole order \(\varphi(p^e)\) exceeds those of the smaller levels, and other prime-to-\(p\) orders are regular there.
The sum has a pole, so \(v_p(F-1)=1\).

If \(v_p(Y-1)=t\ge1\), the binomial expansion gives \(v_p(Y^p-1)=t+1\) for odd \(p\), and for \(p=2\) when \(t\ge2\).
For the first squaring of \(F=1+2T\), the reduction of \((F^2-1)/4=T+T^2\) still has a pole, of twice the order of a pole of \(\bar T\).
This proves \(v_p(F^{p^\ell}-1)=\ell+1\) in every case.
Since \(D\) is monic, \(v_p(C-D)=\ell+1\).
Moreover \(D_{[p]}=D\) and the [coefficient contraction](Yin_C_G0904_v244.md#digits) gives \(C_{[p]}\equiv D\bmod p^{\ell+2}\), proving (1).
If \(\ell=\infty\), \(C=D=C_{[p]}\), including the empty product.

<a id="powered-correction"></a>
## The positive logarithm of a corrected power polynomial

Let \(P\in\mathbb Z[X]\) be monic with positive logarithmic Mahler measure, set \(a\ge1\), \(j=v_p(a)\), \(P_a=P_{[a]}\), and \(Q=P_a C\).
For \(k\ge0\) define \(\ell_k=\min_{u,e>k,\ c_{u,e}>0}v_p(c_{u,e})\).
With \(A(Q)=\int\log^+|Q(e^{it})|\,dt/(2\pi)\), one has
\[
 (p+1)p^k A(Q)\ \ge\ (k+1+\min(j,\ell_k))\log p-\log2 .                 \tag{2}
\]
If \(\ell_k<j\), the exact coefficient depth is
\[
 v_p\bigl(Q_{[p^{k+1}]}-Q_{[p^k]}\bigr)=k+1+\ell_k.                   \tag{3}
\]
In \(C_{[p^k]}\), each original order \(up^e\) with \(e>k\) gives order \(up^{e-k}\) with multiplicity \(p^k c_{u,e}\).
The other orders are prime to \(p\) after powering.
Writing \(C_k=C_{[p^k]}\), (1) therefore gives \(v_p(C_{k+1}-C_k)=k+1+\ell_k\).
At the same step \(P_{ap^{k+1}}-P_{ap^k}\) is divisible by \(p^{j+k+1}\) by the [power-polynomial congruence](Yin_C_G0911_v1.md#digits).
Expand the difference for \(Q\) as \(P_{ap^{k+1}}(C_{k+1}-C_k)+(P_{ap^{k+1}}-P_{ap^k})C_k\).
Monicity preserves the depth of the first summand, so the difference is divisible through the minimum depth, with equality when \(\ell_k<j\).
It is nonzero because \(m(Q_{[p^k]})=ap^k m(P)>0\) increases strictly at the next power.
Its logarithmic Mahler measure is at least its coefficient depth times \(\log p\).
On the circle its modulus is at most twice the larger modulus of the two polynomials.
The [boundary transfer](Yin_C_G0911_v7.md#difference) bounds the sum of their positive logarithmic means by \((p+1)p^k A(Q)\), which proves (2).
This refines the [maximum-order bound](Yin_C_G0911_v7.md#multipliers) at intermediate \(k\) by retaining the divisibility of the surviving multiplicities.

<a id="layer-energy"></a>
## Fourier energy at the orders still divisible by \(p\)

Write \(C=\prod_{n\ge1}(X^n-1)^{b_n}\) as a finite rational product with integer exponents, using the cyclotomic factorization of \(X^n-1\) and Möbius inversion.
For \(e\ge1\) put
\[
 G_e=\sum_{\substack{u,v\ge1\\p\nmid uv}}
      b_{p^eu}b_{p^ev}\,\frac{\gcd(u,v)^2}{uv}.
\]
For every \(k\ge0\) the same polynomial \(Q\) obeys
\[
 (p+1)A(Q)+\frac{\pi\sqrt{p^2-1}}{4\sqrt3}
       \left(\sum_{e>k}G_e\right)^{1/2}
 \ \ge\ \frac{(j+k+1)\log p-\log2}{p^k}.                              \tag{4}
\]
In particular, if \(A(Q)\le B\) with \(p,B\) fixed and \(j\to\infty\), then for every fixed \(0<\varepsilon<1\),
\(\sum_{e>k}G_e\gg_{p,B,\varepsilon}j^{2\varepsilon}\) at \(k=\lfloor(1-\varepsilon)\log_p j\rfloor\).
The estimate concerns the signed exponents \(b_n\) of the actual correction, including cancellations within each level.

Let \(L_n(t)=\log|1-e^{int}|\), \(h=\sum b_n L_n\), and let \(S_p h(t)=\sum_{s=0}^{p-1}h((t+2\pi s)/p)\).
Factoring over the \(p\)-th roots gives \(S_pL_n=L_n\) for \(p\nmid n\) and \(S_pL_n=pL_{n/p}\) for \(p\mid n\).
It follows that
\[
 p^{-k}(S_p-I)S_p^k h
 =\sum_{e>k}\sum_{p\nmid u} b_{p^eu}
       \bigl(pL_{p^{e-k-1}u}-L_{p^{e-k}u}\bigr).
\]
For \(p\nmid u\), the function \(pL_u-L_{pu}\) has Fourier coefficient \(-pu/(2|n|)\) when \(u\mid n\) and \(p\nmid n\), and zero elsewhere, including \(n=0\).
This follows from the \(L^2\) Fourier expansion \(\log|1-e^{it}|=-\sum_{n\ge1}\cos(nt)/n\).
The layer indexed by \(e\) consequently has its nonzero frequencies at valuation \(e-k-1\).
These layers are orthogonal, and within one layer the inner product of the two terms indexed by \(u,v\) is
\[
 \frac{(p^2-1)\pi^2}{12}\,\frac{\gcd(u,v)^2}{uv}.
\]
Indeed their common frequencies before dilation are the nonzero multiples of \(\operatorname{lcm}(u,v)\) coprime to \(p\), and dilation preserves normalized circle integrals.
Thus each \(G_e\) is nonnegative and the squared norm of the displayed sum is exactly \((p^2-1)\pi^2\sum_{e>k}G_e/12\).
Apply the [correction inequality](Yin_C_G0911_v7.md#multipliers) at exponent \(ap^k\) to the correction \(C_k\) with logarithm \(S_p^k h\).
Divide by \(p^k\), use \(A(Q_{[p^k]})\le p^kA(Q)\), and bound the normalized \(L^1\) norm of the difference by its \(L^2\) norm to obtain (4).
Whether cyclotomic corrections can keep \(A(P_aC)\) uniformly bounded on the highly divisible powers required by the [prescribed-interval criterion](Yin_C_G0911_v6.md#powers) remains open.

The coordinating agent supplied the multiplicity criterion, the primitive-root pole argument and the orthogonal frequency layers.
The collaborating agent checked the exact depths, the powers at the prime two, and the constants in the boundary estimates, and derived the quantitative tail consequence of (4).

## Assessment history

### Decision cyclotomic-depth-by-order

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:21 |
| status | proved |
| reason | The coefficient valuations, power image criterion and normalized Fourier layer estimate hold at every prime, including the first dyadic squaring. The fixed statements and proofs passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact coefficient depth and power images](#depth) | Exact coefficient depth and power images. |
| argument | [Distinct primitive residue poles](#poles) | Distinct primitive residue poles. |
| argument | [Depth after further powering](#powered-correction) | Depth after further powering. |
| argument | [Orthogonal Fourier layers](#layer-energy) | Orthogonal Fourier layers. |
| dependency | [Coefficient contraction](Yin_C_G0904_v244.md#digits) | Coefficient contraction. |
| dependency | [Power-polynomial congruence](Yin_C_G0911_v1.md#digits) | Power-polynomial congruence. |
| dependency | [Boundary correction estimate](Yin_C_G0911_v7.md#multipliers) | Boundary correction estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1145_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-cyclotomic-depth-by-order)
