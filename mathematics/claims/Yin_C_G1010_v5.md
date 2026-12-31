---
author: Yin
---

# Coefficient and frequency bounds for decompositions of trace evaluation vectors

<a id="origin"></a>
## The question about short vectors

I developed this argument on 31 December 2026 UTC as Sheng Yin's strategy delegate and then as the proof developer under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating agent proposed the evaluation vectors, the weighted norm and the rational span question below for the [mixed tests in S74](../strategies/Yin_S_G0074.md#separation).
The question is whether integrality and proximity to the real span of the integral circle inputs can force all the tests to vanish at the selected point.
I use a large prime to find a difference of two coordinates that survives at this point.
Congruences at other primes then force many further coordinates in any short vector on which the difference survives.

<a id="vectors"></a>
## The evaluation lattice and the norm

For integers \(g,L\ge1\) and \(x\in\mathbb R^g\) put
\[
 F_x(Y)=Y^g+\sum_{j=1}^g x_jY^{g-j},\qquad
 P_x(z)=z^g F_x(z+z^{-1}).
\]
Write \(y_1,\ldots,y_g\) for the roots of \(F_x\) with multiplicity and \(K_g\) for the real \(x\) with all \(y_i\in[-2,2]\).
Use the [Chebyshev polynomials of C1010 v2](Yin_C_G1010_v2.md#powers) given by \(C_0=2,\ C_1=Y,\ C_{j+1}=YC_j-C_{j-1}\) for \(j\ge1\).
Thus \(C_j(z+z^{-1})=z^j+z^{-j}\).
Set \(B_0=1\) and \(B_j=C_j\) for \(j\ge1\).
In the real vector space of homogeneous forms of degree \(g\) in \(T_0,\ldots,T_L\) put
\[
 \begin{aligned}
 V_{F_x}(T)&=\prod_{i=1}^g\left(\sum_{j=0}^L B_j(y_i)T_j\right),\\
 U&=\operatorname{span}_{\mathbb Z}\{V_{F_x}\mid x\in\mathbb Z^g\},\\
 W&=\operatorname{span}_{\mathbb R}\{V_{F_x}\mid x\in K_g\cap\mathbb Z^g\}.
 \end{aligned}
\]
A pattern \(\lambda\) is a multiset of \(g\) entries from \(0,\ldots,L\).
Write \(n_j(\lambda)\) for the multiplicity of \(j\), \(S(\lambda)\) for the set of distinct positive entries and \(\sigma(\lambda)=g-n_0(\lambda)\) for the number of occupied coordinates.
Use \(T^\lambda=\prod_j T_j^{n_j(\lambda)}\), \(v_\lambda=[T^\lambda]v\) and
\[
 \omega_\lambda=2^{\sigma(\lambda)}\frac{g!}{\prod_{j=0}^L n_j(\lambda)!},
 \qquad
 \|v\|_*^2=\sum_\lambda\frac{|v_\lambda|^2}{\omega_\lambda},
 \qquad
 d_W(v)=\inf_{w\in W}\|v-w\|_* .
\]
For \(1\le h\le L\) and \(1\le a\le g\), let \(\lambda(h,a)\) consist of \(a\) copies of \(h\) and \(g-a\) zeros.
For \(2\le p\le L\) consider the functional
\[
 D_{p,a}(v)=v_{\lambda(p,a)}-v_{\lambda(1,a)} .
\]
Its norm dual to \(\|\cdot\|_*\) is \(\sqrt{2^{a+1}\binom ga}\) by the two weights.

<a id="statement"></a>
## Lower bounds at the selected irreducible factor

All logarithms are natural.
We use the [Haar probability normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable formula derived in the Den09 source audit](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
For a nonzero polynomial with roots repeated according to multiplicity this gives
\[
 m\left(b\prod_i(z-\beta_i)\right)
 =\log|b|+\sum_i\log\max(1,|\beta_i|).
\]

For each sufficiently large positive multiple \(N\) of six take the unique real root \(\alpha_N>1\) of
\[
 G_{2N}(z)=z^{4N}-z^{2N+1}-z^{2N}-z^{2N-1}+1.
\]
Let \(P_c\) be its monic minimal polynomial of degree \(2g\).
By [C1005 v2, (1)](Yin_C_G1005_v2.md#statement) and [C1010 v3, (6)](Yin_C_G1010_v3.md#family) there is an absolute \(\kappa>0\) such that
\[
 c\in\mathbb Z^g,\qquad g\asymp N,\qquad
 \kappa\le m(P_c)<1,\qquad
 \log\max_{P_c(\beta)=0}|\beta|\le 1/g.                              \tag{1}
\]
Here the trace polynomial \(F_c\) belongs to this individual factor.

There are absolute constants \(P_1>P_0>2\) and \(0<\rho<1/2\) such that for every sufficiently large such \(N\) one can choose a prime \(p\) and an integer \(a\) with
\[
 P_0g<p\le P_1g,\qquad p>2g+1,\qquad \rho g<a\le g.
\]
For all \(L\ge p\) the same choices give \(D_{p,a}(W)=0\) and
\[
 \boxed{\quad
 d_W(V_{F_c})\ \ge\
 \frac{|D_{p,a}(V_{F_c})|}{\sqrt{2^{a+1}\binom ga}}
 \ \ge\ \frac{e^{p\kappa}}{2\sqrt{2g}\,6^{g/2}} .
 \quad}                                                               \tag{2}
\]
Consequently for any \(\eta>0\) every finite decomposition
\[
 V_{F_c}=w_0+\sum_{i=1}^m b_i v_i,\qquad
 w_0\in W,\quad b_i\in\mathbb Q,\quad v_i\in U,\quad
 d_W(v_i)<e^{\eta L}
\]
satisfies
\[
 \boxed{\qquad \sum_{i=1}^m |b_i|
       \ \ge\ \frac{e^{p\kappa-\eta L}}{2\sqrt{2g}\,6^{g/2}} .\qquad}      \tag{3}
\]
We choose \(P_0\) so that this last lower bound grows exponentially in \(g\) whenever \(\eta L\le g\).

For every fixed integer \(k\ge1\) there are constants \(A_k\ge P_1\) and \(c_k>0\) with the following property for all sufficiently large such \(N\).
Suppose \(L\ge A_k g\), \(0<\eta L\le g\), \(v\in U\), \(d_W(v)<e^{\eta L}\) and \(D_{p,a}(v)\ne0\).
For every real \(w\in W\) one can choose \(h\in\{1,p\}\) with \((v-w)_{\lambda(h,a)}\ne0\) such that
\[
 \boxed{\quad
 \#\left\{\lambda\ \middle|\
 \begin{aligned}
 &(v-w)_\lambda\ne0,\quad |S(\lambda)|\ge k+1,\\
 &\sigma(\lambda)\ge a,\quad n_h(\lambda)\ge a-2k
 \end{aligned}
 \right\}\ \ge\ c_k\left(\frac{g}{\log g}\right)^k .
 \quad}                                                                \tag{4}
\]
For every decomposition in (3) in this range there is an index \(i\) with \(b_i\ne0\) such that (4) applies to \(v=v_i\) for every \(w\in W\).
In particular one can take \(L=\lfloor Ag\rfloor\) for any fixed \(A>A_k\) and \(0<\eta\le1/A\) once \(g\) is sufficiently large.

<a id="pairing"></a>
## Fourier coefficients and integer values

For each pattern put
\[
 M_\lambda(y)=[T^\lambda]V_{F_x}(T)
 =\sum_{(j_1,\ldots,j_g)}\prod_{i=1}^g B_{j_i}(y_i),
\]
where the sum uses each distinct ordering of \(\lambda\) once.
Under \(y_i=z_i+z_i^{-1}\) this is the sum of the \(\omega_\lambda\) distinct Laurent monomials with absolute exponents \(\lambda\), each with coefficient one.
The choice \(B_0=1\) accounts for coordinates of frequency zero.

A real polynomial \(H(x)\) of ordinary degree at most \(L\) becomes a symmetric polynomial in \(y\) of degree at most \(L\) in each variable on substituting \(x_j=(-1)^j e_j(y)\), where \(e_j\) is the elementary symmetric polynomial.
The converse with preservation of integer coefficients follows from the [leading monomial argument in C1010 v2](Yin_C_G1010_v2.md#roots), checked in [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding).
The symmetric polynomial identity over the coefficient ring is also given by [Mil22, Theorem 5.36](../audits/literature/Mil22/readme.md#symmetric).
In particular \(U\) consists of forms with integer coefficients.
The \(B_j\) are monic of degree \(j\), so the \(M_\lambda\) form a basis by expanding first in the product basis and then grouping permutations.
In this basis write
\[
 H(x)=\sum_\lambda b_\lambda M_\lambda(y),\qquad
 \Lambda_H(v)=\sum_\lambda b_\lambda v_\lambda .
\]
Then \(\Lambda_H(V_{F_x})=H(x)\), and a rational \(H\) is integer-valued on \(\mathbb Z^g\) exactly when \(\Lambda_H(U)\subseteq\mathbb Z\).
We use the same pairing for a symmetric expression in the \(y_i\) whenever its separate degrees are at most \(L\).

Distinct Laurent monomials are orthogonal for probability arclength in each variable because every nonconstant character integrates to zero.
Thus the squared dual norm of \(\Lambda_H\) is \(\sum_\lambda \omega_\lambda |b_\lambda|^2\), the mean square of the Laurent polynomial on the product of circles.
Each \(y_i\) then ranges independently over \([-2,2]\), so
\[
 |\Lambda_H(v)|\le \|H\|_{K_g}\|v\|_*,
 \qquad \|H\|_{K_g}=\sup_{x\in K_g}|H(x)|.
\]
If \(\Lambda_H(W)=0\), subtracting any \(w\in W\) and taking the infimum gives the same inequality with \(d_W(v)\).

For an integer-valued \(H\) with \(\|H\|_{K_g}\le e^{-\eta L}<1\), every value on \(K_g\cap\mathbb Z^g\) is zero.
It follows that \(\Lambda_H(W)=0\) and \(\Lambda_H(v)=0\) for every \(v\in U\) with \(d_W(v)<e^{\eta L}\), since this last value is an integer of modulus less than one.
The existence of a decomposition as in (3) would therefore force \(H(c)=0\) for all these tests.
Allowing \(w_0\in W\) preserves the rational span question.
Indeed the displayed decomposition makes \(w_0\) rational, and a rational vector in the real span of integral vectors lies in their rational span by elimination in a finite independent subfamily.
The integral generators of \(W\) already have distance zero.

<a id="primes"></a>
## Powering on the circle and reduction at a prime

For \(x\in K_g\cap\mathbb Z^g\), the monic integral \(P_x\) has all roots on the circle and constant coefficient one.
The following elementary argument gives the case of [Kronecker's theorem recorded with multiplicities for Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) that we need.
All lists of positive powers of the roots give monic integral polynomials by symmetry, with coefficients bounded by the corresponding binomial coefficients.
Two such lists coincide, say at exponents \(u<v\), so for a permutation \(\pi\) of the root indices one has \(\beta_i^u=\beta_{\pi(i)}^v\).
Following a cycle of length \(l\) gives \(\beta_i^{u^l}=\beta_i^{v^l}\), and every \(\beta_i\ne0\) is a root of unity.

By [Mil22, Lemma 5.9 and Theorem 5.10](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), a primitive root of order \(n\) has minimal polynomial \(\Phi_n\) over \(\mathbb Q\) of degree \(\varphi(n)\).
Thus each complete orbit occurs with its multiplicity in \(P_x\).
A prime \(q>2g+1\) divides none of these orders, since otherwise \(\varphi(n)\ge q-1>2g\).
Powering by \(q\) permutes each orbit.
Taking \(\beta+\beta^{-1}\) on the full list counts each trace root twice, including the endpoints.
It follows that the multiset of \(C_q(y_i)\) equals that of the \(y_i\).
In particular \(D_{q,a}(W)=0\) for \(q\le L\), because \(M_{\lambda(q,a)}=e_a(C_q(y_1),\ldots,C_q(y_g))\).
For every positive integer \(b\) the trace difference
\[
 Z_{q,b}(y)=\sum_{i=1}^g\bigl(B_{bq}(y_i)-B_b(y_i)\bigr)
\]
also vanishes there by \(C_{bq}=C_b\circ C_q\).

For every \(x\in\mathbb Z^g\) and prime \(q\), the identity \(C_{bq}(Y)\equiv C_b(Y)^q\bmod q\) follows by raising \(z^b+z^{-b}\) to the \(q\)-th power in characteristic \(q\).
Substitution of \(z+z^{-1}\) is injective over the residue field by the highest Laurent exponent.
Consequently \(Z_{q,b}\) reduces to \((\sum_i C_b(y_i))^q-\sum_i C_b(y_i)\), which evaluates to zero modulo \(q\) at integral coefficients.
Indeed the sum is a polynomial over the integers in the elementary symmetric functions and its value reduces to an element of the prime field.
Likewise \(e_a(C_q(y_1),\ldots,C_q(y_g))\) reduces to \(e_a(y_1,\ldots,y_g)^q\), so \(D_{q,a}(U)\subseteq q\mathbb Z\) when \(q\le L\).
These congruences use symmetric polynomial identities before evaluation and allow repeated roots.
For any pattern \(\nu\) with \(\max\nu+bq\le L\), the product \(M_\nu Z_{q,b}\) defines a functional taking values in \(q\mathbb Z\) on \(U\), since \(M_\nu\) takes integer values on the generating inputs.
For \(q>2g+1\) this functional annihilates \(W\).

<a id="power"></a>
## A nonzero difference with many occupied coordinates

The [degree and measure estimates for the selected factor](Yin_C_G1005_v2.md#measure) at the scope of [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) give the first measure bound in (1) with a fixed \(\kappa>0\) and the upper bound \(m(P_c)<\log\theta_0<1\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\).
The [house calculation and trace representation](Yin_C_G1010_v3.md#family) checked in [R3033](../audits/reviews/Yin_R_G3033_v1.md#finding) give the other assertions of (1).

Write \(\vartheta(x)=\sum_{q\le x,\ q\ {\rm prime}}\log q\).
The [elementary estimates of C1004 v32](Yin_C_G1004_v32.md#growth), checked in [R3021](../audits/reviews/Yin_R_G3021_v1.md#finding), give absolute constants \(c_-,c_+>0\) with \(c_-x\le\vartheta(x)\le c_+x\) for all large \(x\).
Choose \(P_0>3\) with \(P_0\kappa>\log 4+4\), then \(P_1>P_0\) with \(c_-P_1>c_+P_0\).
The difference of the two prime sums gives a prime \(p\) in the stated interval.

List the \(p\)-th powers of all roots of \(P_c\) with multiplicity in the monic polynomial \(P_c^{[p]}\).
The [powered quadratic formula of C1010 v2](Yin_C_G1010_v2.md#powers) gives
\[
 P_c^{[p]}(z)-P_c(z)
 =\sum_{a=1}^g (-z)^a(z^2+1)^{g-a}D_{p,a}(V_{F_c}).
\]
The polynomial \(P_c^{[p]}\) has measure \(p\,m(P_c)\) by the root formula, so its maximum modulus on the circle is at least \(e^{p\kappa}\) by the integral normalization.
On that circle each factor \(z-\beta\) of \(P_c\) has modulus at most \(2\max(1,|\beta|)\).
It follows that
\[
 e^{p\kappa}\le 4^g e^{m(P_c)}
             +\sum_{a=1}^g 2^{g-a}|D_{p,a}(V_{F_c})|.
\]

For each inverse pair choose the member of modulus at least one.
By (1) we have \(|C_p(y_i)|\le2e^{P_1}\) and \(|y_i|\le2e^{P_1}\).
Hence
\[
 2^{g-a}|D_{p,a}(V_{F_c})|\le 2^{g+1}\binom ga e^{P_1 a}.
\]
Put \(E(u)=-u\log u-(1-u)\log(1-u)\) for \(0<u<1\).
Choose \(0<\rho<1/2\) so small that \(\log2+E(\rho)+P_1\rho<P_0\kappa\), using \(E(u)\to0\) as \(u\downarrow0\).
For \(a\le\rho g\), the weight \(\rho^a(1-\rho)^{g-a}\) is at least \(e^{-gE(\rho)}\), so the binomial theorem gives \(\sum_{a\le\rho g}\binom ga\le e^{gE(\rho)}\).
The sum over \(1\le a\le\rho g\) and the term \(4^g e^{m(P_c)}\) together are at most \(e^{p\kappa}/2\) for all sufficiently large \(g\).

Maximize \(|D_{p,a}(V_{F_c})|/\sqrt{2^{a+1}\binom ga}\) over the remaining indices \(a>\rho g\).
The sum of the multiplying weights is bounded by
\[
 \sum_{a=1}^g 2^{g-a}\sqrt{2^{a+1}\binom ga}
 \le\sqrt{2g}\left(\sum_{a=0}^g4^{g-a}2^a\binom ga\right)^{1/2}
 =\sqrt{2g}\,6^{g/2}.
\]
This proves the second inequality of (2).
The first follows from \(D_{p,a}(W)=0\) and the dual norm.
Applying this functional to the decomposition and bounding each \(|D_{p,a}(v_i)|\) by its dual norm times \(d_W(v_i)\) proves (3).
The choice of \(P_0\) gives the asserted exponential growth for \(\eta L\le g\).
In particular some \(b_iD_{p,a}(v_i)\) is nonzero.

<a id="shift"></a>
## A shift by a multiple of a prime

Fix \(k\), and set \(J=8k^2+1\).
Choose \(B>3\) with \(c_-B-3c_+>\log(4k+1)+5\), and let \(A_k=P_1+2kJB+1\).
Use the primes \(2g+1<q\le Bg\), whose logarithms sum to more than \((\log(4k+1)+5)g\) for large \(g\).
Fix \(v,w\) as in (4) and write \(s=v-w\).
Since \(D_{p,a}(s)=D_{p,a}(v)\ne0\), fix \(h\in\{1,p\}\) with \(s_{\lambda(h,a)}\ne0\).
This choice may depend on \(w\).

At step \(j\), where \(0\le j<k\), take a pattern \(\lambda\) with \(s_\lambda\ne0\) satisfying
\[
 j+1\le |S(\lambda)|\le 2j+1,\qquad
 n_h(\lambda)\ge a-2j,\qquad \sigma(\lambda)\ge a,\qquad
 \max\lambda\le P_1g+2jJBg .
\]
These hold at \(j=0\) with \(\lambda=\lambda(h,a)\).
Write \(m_h=n_h(\lambda)\), which is at least three for large \(g\) since \(a>\rho g\).

Let \(I=S(\lambda)\cup\{0\}\) and put
\[
 \mathcal E(I)=\{u+v\mid u,v\in I\}\cup\{|u-v|\mid u,v\in I\}.
\]
Take \(b\) to be the least positive integer outside \(\mathcal E(I)\).
Since \(|I|\le 2k\), we have \(b\le J\).
For \(I=\{0,h\}\) the positive forbidden values are \(h\) and \(2h\), so the first choice is \(3\) if \(h=1\) and \(1\) if \(h=p\).
For a prime in the chosen interval write \(R=bq\) and \(d=h+R\).
Retain exactly those primes satisfying
\[
 R\notin\mathcal E(I),\qquad h+2R\notin I,\qquad
 d+b\notin I,\qquad d-b\notin I.
\]
Only \(O_k(1)\) primes are discarded, since each equality to a fixed forbidden value determines at most one \(q\).
For either \(r=b\) or \(r=R\) and any \(t\in I\), both \(t+r\) and \(|t-r|\) lie outside \(I\).
Indeed an equality with \(u\in I\) would give \(r=|u-t|\) or \(r=u+t\).
In particular \(d\notin I\) and \(d>R>b\).

Replace one \(h\) in \(\lambda\) by \(d\) to obtain \(\nu\).
Use the functional associated to
\[
 J_q(y)=M_\nu(y) Z_{q,b}(y).
\]
Its separate degree is at most \(\max\nu+R\le P_1g+2(j+1)JBg\le L\).
By the [prime congruences](#primes), \(\Lambda_{J_q}(s)=\Lambda_{J_q}(v)\in q\mathbb Z\).
The product expansion will have the form
\[
 J_q=m_h M_\lambda+\sum_{\mu\ne\lambda} c_{q,\mu} M_\mu,\qquad
 c_{q,\mu}\in\mathbb Z .
\]
We check that every other pattern with nonzero coefficient satisfies the step \(j+1\) bounds and contains at least one of the four positive entries
\[
 \boxed{\qquad h+bq,\qquad h+2bq,\qquad h+bq+b,\qquad h+bq-b .\qquad}      \tag{5}
\]

In one ordering of \(\nu\), multiplication by a term of \(Z_{q,b}\) affects one position of frequency \(t\) by a factor \(B_r\), with sign positive for \(r=R\) and negative for \(r=b\).
For \(t=0\) this gives \(B_r\) once.
For \(t>0\) we have \(t\ne r\) by the exclusions for \(I\) and the inequality \(d>R\).
The Laurent identity gives \(B_t B_r=B_{t+r}+B_{|t-r|}\), with both indices positive.

If the affected position has frequency \(d\), the choice \(r=R\) produces \(h\) or \(h+2R\).
The first restores \(\lambda\).
For each fixed ordering of \(\lambda\), exactly \(m_h\) choices of the restored position give this ordering, each with coefficient \(+1\).
At the initial step the coefficient of the restored pattern is therefore \(a\).
The second choice for \(r=R\) produces a new frequency outside \(I\), as do both possibilities \(d\pm b\) for \(r=b\).
The remaining \(m_h-1\) copies of \(h\) keep that frequency present.

If the affected position has frequency \(t\in I\), the entry \(d\) survives.
At \(t=0\) we introduce \(r\), which is outside \(I\) and different from \(d\).
At \(t>0\) the resulting entry is outside \(I\).
For \(r=b\), equality of that entry with \(d\) would require \(t=d-b\) or \(t=d+b\), both excluded.
For \(r=R\), equality with \(d\) would require \(t=h\) or \(t=h+2R\).
Only \(t=h\) is possible, and then at least \(m_h-2\ge1\) copies of \(h\) remain.
Thus even when the new entry equals \(d\), the number of distinct positive entries increases.
In every other case we add two distinct positive entries outside \(I\) and lose at most the single frequency \(t\).

These cases give the asserted coefficient of \(M_\lambda\) and (5).
For every other pattern the number of distinct positive entries increases by one or two, the number of occupied coordinates never decreases and at most two copies of \(h\) disappear.
The largest entry is at most \(\max\nu+R\).
Grouping orderings and cancelling terms cannot introduce any further patterns.

<a id="count"></a>
## Many choices of the next pattern

For a fixed \(\lambda\), suppose at a retained prime \(q\) that \(s_\mu=0\) for every \(\mu\ne\lambda\) with \(c_{q,\mu}\ne0\).
Then
\[
 0\ne m_hs_\lambda=\Lambda_{J_q}(v)\in q\mathbb Z.
\]
The right side is bounded in absolute value by \(\|J_q\|_{K_g}d_W(v)\) since the functional annihilates \(W\).
On the product of circles each \(B_r\) for \(r>0\) has modulus at most two, and \(M_\nu\) uses at most \(2j+2\le2k\) distinct positive entries.
Summing the absolute bounds over all choices from those entries and zero in each position gives \(|M_\nu|\le (4k+1)^g\).
We have \(|Z_{q,b}|\le4g\), whence
\[
 |m_hs_\lambda|\le 4g(4k+1)^g e^{\eta L}.
\]

The same real number \(m_hs_\lambda\) occurs for all primes with this vanishing property.
If there is at least one such prime, the equality makes it a nonzero integer divisible by the product of all such primes.
Their logarithms therefore sum to at most \(g\log(4k+1)+g+\log(4g)\), a bound also valid for the empty set.
This argument needs no integrality of \(w\) or of \(s_\lambda\).
The discarded primes cost \(O_k(\log g)\) in the logarithmic sum.
The initial prime sum and the bound \(\log q\le\log(Bg)\) leave at least \(c'_k g/\log g\) primes for some \(c'_k>0\) at each \(\lambda\), each giving at least one other pattern \(\mu\) with \(c_{q,\mu}s_\mu\ne0\).

For each such pair \((\lambda,q)\) choose one such \(\mu\).
Fix a resulting \(\mu\), keeping the original \(h\) fixed throughout.
There are at most \(2k+1\) choices of its distinct positive entry in (5), at most \(J\) choices of \(b\) and four displayed expressions, each determining at most one \(q\).
For each resulting choice of \(q,b\), recover the affected position up to permutation by choosing its output frequency \(u\in S(\mu)\) and \(r\in\{b,bq\}\).
The previous entry is among \(u+r\) and \(|u-r|\), including zero when \(u=r\).
Replacing one \(u\) by this entry recovers a possible \(\nu\).
Replacing one \(d=h+bq\) in \(\nu\) by \(h\) then recovers a possible \(\lambda\), with no choice coming from repeated equal entries.
Inconsistent choices are discarded.
Hence each \(\mu\) has at most \(C_k=16J(2k+1)^2\) preceding pairs \((\lambda,q)\).

Starting with the single pattern \(\lambda(h,a)\), the number of distinct patterns with nonzero coordinates at the next step is at least \(c'_k g/(C_k\log g)\) times the current number.
Iteration for \(k\) steps proves (4) with \(c_k=(c'_k/C_k)^k\).
Already at the first step, (5) forces the union of the positive frequencies of the resulting patterns to have size at least \(c'_k g/(4\log g)\), since \(b,h\) are then fixed and each listed frequency determines at most four primes.

<a id="distance"></a>
## A distance test and its limitations

With \(p,a\) from (2) and \(L\ge p\), consider
\[
 \delta_{p,a}(g,L)
 =\min\{d_W(v)\mid v\in U,\ D_{p,a}(v)\ne0\}.
\]
The set is nonempty by (2).
The orthogonal projection onto \(W^\perp\) for the weighted inner product has rational entries, since a basis of \(W\) can be selected from its integer generators and the Gram matrix has rational entries.
Clearing a common denominator of this projection puts the projected integer vectors in a discrete grid.
The condition \(D_{p,a}(v)\ne0\) depends only on the projection, so a positive minimum is attained.
In fact the congruence at \(p\) gives
\[
 \frac{p}{\sqrt{2^{a+1}\binom ga}}
 \le\delta_{p,a}(g,L)\le d_W(V_{F_c}).
\]

A lower bound \(\delta_{p,a}(g,L)\ge e^{\eta L}\) would put every admissible short vector in the kernel of \(D_{p,a}\) and exclude \(V_{F_c}\) from their rational span by (2).
A smaller minimum would supply one vector outside that kernel and leave the span question open.
The rational span question imposes no upper bound on the coefficient sum in (3).
The support bound (4) allows vectors with many mixed frequencies, and the degree allowance in its proof depends on the prescribed number of steps.
Neither bound settles the unrestricted span question or produces an integer-valued test separating \(c\) at linear degree.
The use of a fixed positive \(\kappa\) in (2) leaves open the required estimate for hypothetical shrinking strict records.

## Assessment history

### Decision mixed-patterns

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:21 |
| status | proved |
| reason | I adopt (1) through (5) at their stated quantifiers after R3044. I checked the initial positive proportion of occupied coordinates, the prime shifts and reverse counts, and the use of an arbitrary real translate. The shifted functional vanishes on the translating subspace. This preserves the integral congruence without requiring integral individual translated coordinates. The degree budget for the pattern count depends on the fixed number of steps. These bounds leave the full rational span question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v5](#statement) | At the selected irreducible factors a decomposition with small distances requires a large sum of absolute coefficients. Some summand retains many mixed patterns after every allowed real translation. |
| argument | [Evaluation vectors](#vectors) | Weights for patterns and distance to the circle span. |
| argument | [Pairing](#pairing) | Integer values and the dual norm. |
| argument | [Powering](#primes) | Prime invariance and trace congruences. |
| argument | [Occupied coordinates](#power) | A large functional on patterns of positive occupancy. |
| argument | [Prime shifts](#shift) | Generating more distinct frequencies. |
| argument | [Reverse count](#count) | Controlling multiplicity in the iteration. |
| argument | [Scope](#distance) | What the distance test still requires. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#powers) | Powered coefficient bounds. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#roots) | Trace degree. |
| dependency | [C1010 v3](Yin_C_G1010_v3.md#family) | House on the selected family. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Positive measure example. |
| dependency | [C1004 v32](Yin_C_G1004_v32.md#growth) | Elementary prime estimates. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum including boundary roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree of a primitive root of unity. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Torsion criterion and normalization. |
| support | [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding) | Review scope for powering. |
| support | [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) | Review scope for the selected factor. |
| support | [R3033](../audits/reviews/Yin_R_G3033_v1.md#finding) | Review scope for the house. |
| support | [R3021](../audits/reviews/Yin_R_G3021_v1.md#finding) | Review scope for the prime estimates. |
| review | [R3044](../audits/reviews/Yin_R_G3044_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-mixed-patterns)
