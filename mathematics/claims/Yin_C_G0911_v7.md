---
author: Yin
---

# Boundary variation forced by integral differences of power polynomials

<a id="difference"></a>
## Pairwise separation on a prime-power orbit

Let \(P\in\mathbb Z[X]\) be monic with \(m(P)>0\), where \(m(F)=\int\log|F(e^{it})|\,d\nu(t)\) and \(\nu\) is normalized circle measure.
Write \(P_n=P_{[n]}\) for the monic polynomial on the full list of \(n\)-th powers of its roots, with multiplicities, and \(g_n(t)=\log|P_n(e^{it})|\).
For a prime \(p\), integer \(a\ge1\), \(j=v_p(a)\) and \(0\le r<s\), put \(u=ap^r,\ w=ap^s\), and \(L=(j+r+1)\log p-\log2\).
Then
\[
        \int\max(g_u,g_w)\,d\nu\ \ge L,\qquad
        \tfrac12\|g_w-g_u\|_1\ \ge L-\tfrac{u+w}{2}m(P).                \tag{1}
\]
The positive part \(A(F)=\int\log^+|F|\,d\nu\) therefore satisfies
\[
                  A(P_a)\ge \frac{(j+1)\log p-\log2}{p+1}.               \tag{2}
\]
These bounds on full power polynomials allow nonreciprocal inputs, degree drops of the underlying numbers, and repeated roots.

The [coefficient congruence under powering](Yin_C_G0911_v1.md#digits) gives \(P_{np}-P_n\in p^{v_p(n)+1}\mathbb Z[X]\).
Telescoping gives \(P_w-P_u\in p^{j+r+1}\mathbb Z[X]\).
This difference is nonzero since \(m(P_n)=n m(P)\).
Any nonzero integer polynomial has nonnegative logarithmic Mahler measure, by its leading coefficient and root product, so \(m(P_w-P_u)\ge(j+r+1)\log p\).
Use \(|P_w-P_u|\le2\max(|P_w|,|P_u|)\) on the circle and \(2\max(g_u,g_w)=g_u+g_w+|g_u-g_w|\) to obtain (1).

For an integrable circle function \(f\) put \(S_p f(t)=\sum_{k=0}^{p-1}f((t+2\pi k)/p)\).
Factoring at the \(p\)-th roots of \(e^{it}\) gives \(g_{pa}=S_pg_a\) almost everywhere.
Then \(\int (S_pf)_+\,d\nu\le p\int f_+\,d\nu\) and \(\|S_pf\|_1\le p\|f\|_1\).
The maximum in (1) is bounded by the sum of the two positive parts, and hence by their integrals \(A(P_a)+A(P_{pa})\le(p+1)A(P_a)\) after integration.
This proves (2) and strengthens the [bound through the auxiliary resultant](Yin_C_G0911_v6.md#powers) for a single power.

<a id="multipliers"></a>
## The cost of changing a correction under powering

Let \(C\) be any monic cyclotomic product, including \(C=1\), and \(h=\log|C(e^{it})|\).
Then
\[
 (p+1)A(P_a C)+\tfrac12\|\log|C_{[p]}|-\log|C|\|_1
                \ \ge (j+1)\log p-\log2 .                              \tag{3}
\]
In fact (3) holds with \(A(P_a C)=\int(g_a+h)_+\,d\nu\) and the second term \(\tfrac12\|S_p h-h\|_1\) for any real, mean-zero \(h\in L^1(\nu)\).
To see this, express \(g_{pa}-g_a=(S_p-I)(g_a+h)-(S_p-I)h\) and use the triangle inequality in (1) with \(r=0,s=1\).
The identity \(\|g_a+h\|_1=2\int(g_a+h)_+\,d\nu-a\,m(P)\) cancels the mean term in (1).
For the cyclotomic case \(\log|C_{[p]}|=S_p h\) almost everywhere.

If all orders in \(C\) are prime to \(p\), then \(C_{[p]}=C\) and (2) still holds with \(P_a C\) on the left, without any degree or multiplicity limit on \(C\).
In general put \(e=\max_{\Phi_n\mid C}v_p(n)\), using zero when \(C=1\).
After powering by \(p^e\) all orders are prime to \(p\); the full powered multiplier is still a product of whole Galois orbits.
Apply the preceding bound to \(P_{ap^e}C_{[p^e]}=(P_a C)_{[p^e]}\) and use \(A((P_a C)_{[p^e]})\le p^e A(P_a C)\).
This gives
\[
     (p+1)p^e A(P_a C)\ \ge\ (j+e+1)\log p-\log2 .                       \tag{4}
\]
In particular if \(A(P_a C)\le B\) along a sequence with \(v_p(a)\to\infty\), the largest \(p\)-power in the orders of its factors must grow at least linearly in \(v_p(a)\) for fixed \(p,B\).

There is also a degree-free obstruction when the auxiliary polynomial is itself transported along the orbit.
For any monic \(B\in\mathbb Z[X]\), apply (2) at the exponent \(p^j\) to the monic polynomial \(P_{a/p^j}B\).
It has positive measure since \(P\) has positive measure and \(m(B)\ge0\).
Thus (2) holds with \(P_a B_{[p^j]}\) on the left, even if \(B\) is selected separately for every \(a\).

<a id="common-correction"></a>
## A common correction and separation of adaptive multipliers

For any real mean-zero \(h_u,h_w\in L^1(\nu)\), let \(A_i(h_i)=\int(g_i+h_i)_+\,d\nu\) for \(i=u,w\).
Then
\[
            A_u(h_u)+A_w(h_w)+\tfrac12\|h_w-h_u\|_1\ \ge L .             \tag{5}
\]
Indeed \(\|g_w-g_u\|_1\le\|g_u+h_u\|_1+\|g_w+h_w\|_1+\|h_w-h_u\|_1\), so (1) and the mean-zero condition prove (5).
For a shared correction, the exact infimum of \(A_u(h)+A_w(h)\) over such \(h\) is
\[
             \max\{(u+w)m(P),\ \int\max(g_u,g_w)\,d\nu\}.                \tag{6}
\]
The sum of positive parts bounds both entries from below.
To attain the maximum put \(k=|g_w-g_u|/2,\ s_0=(g_w+g_u)/2,\ \mu=\int s_0\,d\nu>0\).
If \(\int k\,d\nu>0\), choose \(h=\mu k/\int k\,d\nu-s_0\), of mean zero.
The two corrected values are \(x\pm k\) in some order, with \(x=\mu k/\int k\,d\nu\).
If \(x\le k\) everywhere their summed positive parts integrate to \(\mu+\int k\,d\nu\); if \(x\ge k\) everywhere they integrate to \(2\mu\).
For \(k=0\) almost everywhere use \(h=\mu-s_0\).
This optimum concerns the full real class of corrections; (5) applies in particular to logarithms of any cyclotomic products with no degree limit.

If the unrestricted gap fails, then for every integer \(J\ge1\) one can choose a reciprocal nontorsion unit of measure \(0<m(P)<p^{-2J}/J\) with all positive powers of full degree.
This follows from the [degree-preserving descent and the nonreciprocal lower bound](Yin_C_G0911_v1.md#digits).
For \(J\le i\le2J\), all \(P_{p^i}\) are then actual irreducible minima of positive measure less than \(1/J\).
Every distinct pair of their logarithms has \(L^1\) distance at least \(2((J+1)\log p-\log2-1/J)\).
If each minimum admits a correction with positive logarithmic mean at most \(B\), (5) forces every pair of corrections to have \(L^1\) distance at least \(2((J+1)\log p-\log2-2B)\).
Thus a family of \(o(J)\) correction functions cannot serve these \(J+1\) near-zero minima at a bounded cost.
No restriction on the permitted degree or conductor of a selected cyclotomic correction is needed for the separation.
Whether appropriately varying corrections can control the highly divisible powers on one prescribed positive interval remains open.

## Assessment history

### Decision power-differences

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:16 |
| status | proved |
| reason | The integer difference, variation estimates, cyclotomic powering and attained optimum for unrestricted integrable corrections have passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pairwise separation on a prime-power orbit](#difference) | Pairwise separation on a prime-power orbit. |
| argument | [Cyclotomic factors under powering](#multipliers) | Cyclotomic factors under powering. |
| argument | [Common corrections and near-zero packets](#common-correction) | Common corrections and near-zero packets. |
| dependency | [Coefficient congruence and degree-preserving descent](Yin_C_G0911_v1.md#digits) | Coefficient congruence and degree-preserving descent. |
| dependency | [Coefficient contraction](Yin_C_G0904_v244.md#digits) | Coefficient contraction. |
| review | [Independent review](../audits/reviews/Yin_R_G1141_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-power-differences)
