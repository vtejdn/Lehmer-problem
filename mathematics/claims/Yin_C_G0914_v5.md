---
author: Yin
---

# Powering the angles of a type IV Salem output and of its two inputs

<a id="transfer"></a>
## The contribution of the cyclotomic factors

Let \(P,Q\) be a monic McKee–Smyth type IV pair, let \(F=2(X-1)P-(X+1)Q\), and let \(R\) be the minimal polynomial of the Salem output \(\tau\).
Choose either \(J=P\) or \(J=Q\), and let \(H\) be the minimal polynomial of its exterior root \(r>1\).
Write \(F=C_F R\) and \(J=C_J H\), with monic cyclotomic products \(C_F,C_J\).
The exterior roots are simple and all remaining factors are cyclotomic by the [type IV factorization](Yin_C_G0914_v4.md#core-moments).

For a polynomial \(B\) with nonzero roots, place one unit atom at the argument in turns of each root, counting multiplicities.
Write \(N_B\) for the mean-zero periodic antiderivative of this counting measure minus \((\deg B)\,dt\), with \(dt\) probability Lebesgue measure on the circle.
Use subtraction for a ratio of polynomials with nonzero constant terms.
Fix a prime \(p\), and set \(D_p(B)=N_{B_{[p]}}-N_B\), where \(B_{[p]}\) uses the full list of powers.
Then
\[
     \|D_p(R)-D_p(H)-D_p(C_J/C_F)\|_\infty\ll p+1.                 \tag{1}
\]
Let \(w_p(B)\) be the minimum total circular distance in turns matching the angles of \(B\) to their \(p\)-th powers, with unit mass per occurrence.
Then
\[
       |w_p(R)-w_p(H)|\le
       \sqrt{(p^2-1)G(C_J/C_F)/12}+O(p+1).                          \tag{2}
\]
All constants in (1) and in the error of (2) are absolute.
For the finite integral expansion \(C_J/C_F=\prod_n(X^n-1)^{b_n}\), the nonnegative quantity in (2) is
\[
 G(C_J/C_F)=\sum_{e\ge1}\ \sum_{p\nmid u,v}
          b_{p^eu}b_{p^ev}\frac{\gcd(u,v)^2}{uv}.
\]
In particular the bound on this contribution is zero whenever the two cyclotomic cofactors have equal multiplicities at every order divisible by \(p\), regardless of all their prime-to-\(p\) factors.

Indeed the [semicircle pairing](Yin_C_G0901_v575.md#circle) bounds the centered difference of the complete circle counts of \(F\) and \(J\) on every arc by an absolute constant.
The two off-circle roots in each polynomial are positive and project to the same two atoms at zero.
Hence \(N_F-N_J\) has bounded oscillation and bounded supremum norm, since its mean is zero.
The operator \(S_p f(t)=\sum_{h=0}^{p-1} f((t+h)/p)\) sends \(N_B\) to \(N_{B_{[p]}}\), as one sees by taking distributional derivatives and means.
Its supremum norm as an operator is at most \(p\), proving (1).
The [Hilbert transform identity](Yin_C_G0917_v2.md#angular) gives \(\pi\|D_p(C_J/C_F)\|_2=\|(S_p-I)\log|C_J/C_F|\|_2\), evaluating the logarithm on the circle.
The [orthogonal layer calculation](Yin_C_G0911_v8.md#layer-energy) gives the square of this last norm as \((p^2-1)\pi^2G(C_J/C_F)/12\).
Its calculation is linear in the signed grid exponents before taking the squared norm and therefore applies to their difference.
The [circular matching formula](Yin_C_G0917_v2.md#transport) gives \(w_p(B)=\inf_c\|D_p(B)-c\|_1\).
This seminorm obeys the triangle inequality and is at most the \(L^2\) norm, proving (2) in both directions.

<a id="input-degrees"></a>
## A restriction with the output in a fixed positive measure interval

Suppose \(R=P_{a}\) is the minimum of \(\alpha^a\), where \(\alpha\) is a reciprocal nontorsion unit with all powers of the same degree.
Write \(j=v_p(a)\), \(m(R)=\log M(R)\), and \(k=\deg H\).
Each type IV input satisfies
\[
 (j+1)\log p \ll (p+1)
       \left[1+m(R)+\sqrt{k(\log(2k)+\log r)}
                        +\sqrt{G(C_J/C_F)}\right].                    \tag{3}
\]
More precisely, for fixed \(p\) and \(m(R)\le v\), if \(j\to\infty\) and a given cofactor ratio has \(G=o(j^2)\), that input has \(\|D_p(H)\|_2\gg_{p,v}j\) and \(k(\log(2k)+\log r)\gg_{p,v}j^2\).
Its minimum total angular matching distance satisfies
\[
              w_p(H)\gg_{p,v}\frac{j}{\log(2+k/j)}.                 \tag{4}
\]
The degree in the logarithm is that of the irreducible input \(H\).
At bounded \(r\) this requires \(k\gg_{p,v,r_{\max}}j^2/\log(2+j)\).
This applies in particular with \(0<u<m(R)<v\), even when the outputs stay away from one.
It gives a necessary alternative on any such sequence without assuming the existence of unbounded \(j\) in this interval.

For the lower bound write \(g_B=\log|B(e^{2\pi it})|\) and let \(B^\circ\) project every root radially onto the circle.
For monic \(B\) with unit constant term the difference \(g_B-g_{B^\circ}\) is nonnegative and has integral \(m(B)\), by the [radial identity](Yin_C_G0916_v1.md#projection).
Applying this to \(R\) and \(R_{[p]}\), then using the [integral power-difference estimate](Yin_C_G0911_v7.md#difference), yields
\[
 \pi\|D_p(R)\|_2
 \ \ge\ \|g_{(R_{[p]})^\circ}-g_{R^\circ}\|_1
 \ \ge\ 2\big((j+1)\log p-\log2-(p+1)m(R)\big).                     \tag{5}
\]
Here the first inequality follows from the Hilbert transform identity and its \(L^2\) isometry on mean-zero functions.
Equations (1) and (5) prove the asserted lower bound for \(\|D_p(H)\|_2\).

For (4), the middle norm in (5) equals \(\pi\|\mathcal H D_p(R)\|_1\), with \(\mathcal H\) the circle Hilbert transform.
In (1) the error contributes \(O(p+1)\) to the \(L^1\) norm of its transform by the \(L^2\) isometry.
The cofactor term similarly contributes at most \(\sqrt{(p^2-1)G/12}\).
Thus \(\|\mathcal H D_p(H)\|_1\gg_{p,v}j\) under \(G=o(j^2)\).
Take a median \(c\) of \(D_p(H)\) and write \(w=\int|D_p(H)-c|=w_p(H)\).
The difference of the two counts of \(k\) angles on any arc has absolute value at most \(k\), so \(\|D_p(H)-c\|_\infty\le k\).
Apply the [two-sided counting entropy estimate](Yin_C_G0917_v2.md#entropy) to the positive and negative parts about this median.
Their means \(a_+,a_-\) sum to \(w\), and their entropies are at most \(a_\pm\log(k/a_\pm)\), with the zero terms taken as zero.
It follows that \(j\ll_{p,v}w\log(2ek/w)\).
In particular \(j\ll_{p,v}k\), since \(w\le k\).
When \(w<j\), division by \(w\) gives \(j/w\ll_{p,v}\log(2+ k/j)+\log(j/w)\), implying (4) by absorbing the last term for large \(j/w\).
When \(w\ge j\), (4) follows directly.

For the upper bound on this input write \(s_n\) for the power sum of its \(k-2\) compact conjugates.
The [discriminant calculation for one input](Yin_C_G0914_v4.md#upper), using smoothing radius \(e^{-1/k}\), gives
\(\sum_{n\le k}|s_n|^2/n\ll k(\log(2k)+\log r)\).
Indeed the diagonals cost \(O(k\log(2k))\), the off-diagonal smoothing error is \(O(k^2/k)\), and the omitted discriminant factors have total positive logarithm \(O(k(1+\log r))\).
Beyond \(k\), the elementary bound \(|s_n|\le k-2\) gives \(\sum_{n>k}|s_n|^2/n^2\ll k\).
The two positive exterior and interior roots of \(H\) project to argument zero and add two to each projected power sum.
Parseval therefore gives \(\|N_H\|_2^2\ll k(\log(2k)+\log r)\), using \(|\widehat N_H(n)|=|s_{|n|}+2|/(2\pi |n|)\) for \(n\ne0\).
The operator \(S_p\) has \(L^2\) norm at most \(p\) by Cauchy–Schwarz and change of variables.
Thus \(\|D_p(H)\|_2\le(p+1)\|N_H\|_2\), proving (3).

<a id="actual-family"></a>
## An explicit sequence of type IV witnesses

Let \(f=X^3-2X^2-X+1\), let \(f^*=X^3 f(1/X)\), and write \(T_n=(X^nf-f^*)/(X-1)\).
The cubic has roots in \((-1,0),(0,1),(2,3)\) and is irreducible by the rational root test.
Its exterior root \(\theta\) is Pisot and satisfies \(f^*(\theta)>0\).
Indeed the positive compact root \(b\) and negative compact root \(c\) satisfy \(b|c|\theta=1\), so \(0<1/\theta<b\) and \(f(1/\theta)>0\).
Take \(P=T_{n+1}\) and \(Q=(X-1)T_n\).
For all large \(n\) the [consecutive Pisot construction in McKee–Smyth, Theorem 6.3](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) gives interlacing and a unique exterior root \(\beta_k>\theta\) of \(T_k\) for \(k=n,n+1\).
For these polynomials \(T_{n+1}-T_n=X^n f\) and \(T_{n+1}(1)=-(n+2)\).
Thus \(P,Q\) are coprime, since \(f,f^*\) are coprime.
Also \(T_{n+1}(\theta)<0<T_{n+1}(\beta_n)\), so \(\theta<\beta_{n+1}<\beta_n\) and the larger exterior root belongs to \(Q\).
Their cleared output equals
\[
             2(X-1)P-(X+1)Q=(X-1)(X^nf+f^*).
\]
For all sufficiently large \(n\), \(X^nf+f^*\) has precisely \(n+1\) simple circle roots.
On the circle the argument of \(X^n f/f^*\) has positive derivative \(n+O_f(1)\) and winding number \(n+1\), because \(f\) has two disk zeros and \(f^*\) one.
The remaining pair consists of a positive reciprocal pair \(\tau_n,\tau_n^{-1}\), with \(\tau_n\to\theta\) and \(\tau_n<\theta\).
Indeed for each sufficiently small fixed \(\epsilon>0\) the polynomial has opposite signs at \(\theta-\epsilon>1\) and at \(\theta\) for all sufficiently large \(n\).
Its irreducible factor containing \(\tau_n\) contains the reciprocal root as well, since it is a monic unit polynomial and the other available roots have modulus one.
All other factors are cyclotomic.
The degrees of these minima tend to infinity by coefficient finiteness at bounded degree and measure, since \(\tau_n\to\theta\) without attaining it.
In particular the outputs are Salem numbers for all sufficiently large \(n\), and satisfy the type IV equation and the defining condition on its nonzero solutions.
All their positive powers retain degree because the exterior root is unique.
For any fixed \(p\), both measures \(m(R_n)\) and \(m((R_n)_{[p]})\) stay in a common positive compact interval.

On this sequence the initial and powered angles have bounded total matching cost for fixed \(p\).
The complete polynomial \(X^nf+f^*\) has at most eight terms, giving a uniform centered sector count by the [sparse sector inequality](Yin_C_G0879_v1.md#angular-count).
Its complete cyclotomic factor is a signed product of a bounded number of rotated grid polynomials by the [torsion-coset decomposition](Yin_C_G0918_v2.md#sparse-values), and each grid has bounded centered arc count.
Subtracting those counts bounds \(\|N_{R_n}\|_\infty\), hence \(\|D_p(R_n)\|_\infty\ll_f p+1\).
This explicit sequence belongs to the sparse-completion class.
The comparisons (1)–(5) allow arbitrary type IV inputs and outputs.

## Assessment history

### Decision interlacing-angle-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:31 |
| status | proved |
| reason | Interlacing controls the difference of transport costs after accounting for the signed cyclotomic layers, including on an explicit family of genuine type IV outputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison for both inputs](#transfer) | Comparison for both inputs. |
| argument | [Degree and matching constraints](#input-degrees) | Degree and matching constraints. |
| argument | [Explicit family of type IV outputs](#actual-family) | Explicit family of type IV outputs. |
| dependency | [Semicircle pairing](Yin_C_G0901_v575.md#circle) | Semicircle pairing. |
| dependency | [Fourier energy of cyclotomic layers](Yin_C_G0911_v8.md#layer-energy) | Fourier energy of cyclotomic layers. |
| dependency | [Circular matching formula](Yin_C_G0917_v2.md#transport) | Circular matching formula. |
| dependency | [Discriminant bound for compact traces](Yin_C_G0914_v4.md#upper) | Discriminant bound for compact traces. |
| dependency | [McKee–Smyth Salem constructions](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | McKee–Smyth Salem constructions. |
| dependency | [Torsion decomposition of a sparse multiple](Yin_C_G0918_v2.md#sparse-values) | Torsion decomposition of a sparse multiple. |
| review | [Independent review](../audits/reviews/Yin_R_G1158_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-interlacing-angle-transfer)
