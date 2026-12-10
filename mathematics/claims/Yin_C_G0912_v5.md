---
author: Yin
---

# Approximation of circle logarithms by normalized cyclotomic products

<a id="closure"></a>
## The complete and depth-restricted closures

Use probability Haar measure on the circle, and let \(\mathcal H\) be the real Hilbert space of even real \(L^2\) functions of mean zero.
For a monic cyclotomic product \(C\), including \(1\), write \(h_C(t)=\log|C(e^{it})|\).
Fix a prime \(p\) and a nonnegative integer \(e\).
The \(L^2\) closure of \(h_C/k\), for positive integers \(k\) and products \(C\) all of whose cyclotomic orders \(q\) satisfy \(v_p(q)\le e\), is precisely
\[
 V_e=\{f\in\mathcal H:\ \widehat f(p^{j+1}r)=p^{-1}\widehat f(p^j r)
                     \text{ for }p\nmid r,\ r\ge1,\ j\ge e\}.
 \tag{1}
\]
With no restriction on the orders the closure is all of \(\mathcal H\).

Indeed put \(L_n(t)=\log|1-e^{int}|\), whose nonzero complex Fourier coefficients are \(-n/(2|m|)\) for \(n\mid m,\ m\ne0\).
The cyclotomic factorization of \(X^n-1\) and its Möbius inverse show that the allowed \(h_C\) and the \(L_n\) with \(v_p(n)\le e\) have the same real linear span.
This span lies in \(V_e\), because for \(p\nmid r,\ j\ge e\), \(n\mid p^jr\) and \(n\mid p^{j+1}r\) are equivalent for each allowed \(n\).
To see density of the span in \(V_e\), take \(d=p^h r\) with \(p\nmid r,\ 0\le h\le e\).
Then, writing \(\mu_{\rm M}\) for the Möbius function, one has in \(L^2\)
\[
 -\sum_{\substack{a\le R\\p\nmid a}}\frac{\mu_{\rm M}(a)}a L_{da}(t)
 \ \longrightarrow\ B_d(t)=\sum_{j\ge0}p^{-j}\cos(p^j d t).
 \tag{2}
\]
At a frequency \(dm\), the cosine coefficient on the left is \(m^{-1}\sum_{a\mid m,\,a\le R,\,p\nmid a}\mu_{\rm M}(a)\).
Its limit is \(1/m\) when \(m\) is a power of \(p\) and zero otherwise.
Its absolute value is bounded by \(\tau(m)/m\), whose squares sum to a finite number, for instance by the Euler product for \(\sum\tau(m)^2/m^2\).
Parseval and dominated convergence prove (2).
For \(h<e\) the difference \(B_d-p^{-1}B_{pd}\) is \(\cos(dt)\).
These individual harmonics for \(v_p(d)<e\), together with the \(B_d\) for \(v_p(d)=e\), span a dense subspace of \(V_e\) by their disjoint Fourier supports and (1).
Every cosine belongs to one of these closures for sufficiently large \(e\).

It remains to realize signed real combinations by normalized genuine products without introducing larger depths.
Approximate the finitely many coefficients of any given combination of cyclotomic logs by rationals and clear their denominators.
This gives \(k_0^{-1}\log|P/Q|\) for monic cyclotomic products \(P,Q\) of allowed orders.
Choose \(D\) divisible by all the orders of \(Q\) with \(v_p(D)\le e\), and let \(M\) be the largest multiplicity in \(Q\).
If \(Q=1\) the combination is already admissible.
Otherwise let \(l_1,\ldots,l_s\) be distinct primes different from \(p\), all at least \(s\).
Then
\[
 C_s=(P/Q)^s\prod_{i=1}^s(X^{D l_i}-1)^M
\]
is a monic cyclotomic product of allowed orders, since each binomial to power \(M\) is divisible by \(Q\).
The difference of \(h_{C_s}/(s k_0)\) from the desired signed combination is \((M/k_0)s^{-1}\sum_i L_{D l_i}\).
The Fourier coefficients give \(\langle L_u,L_v\rangle=(\pi^2/12)\gcd(u,v)^2/(uv)\).
Thus the squared norm of that average is at most \((\pi^2/12)(s^{-1}+s^{-2})\), which tends to zero.
This proves (1) for genuine products, including the case \(e=0\).

<a id="drift"></a>
## The exact quadratic cost of a bounded depth

For \(f\in\mathcal H\), \(p\nmid r\) and \(j\ge e\) put \(u_{r,j}=p^j\widehat f(p^jr)\), and let \(\bar u_r\) be the mean of these values with weights \(p^{-2j}\).
For the products in (1) the precise infimum is
\[
 \mathcal E_e(f):=\inf_{k,C}\|f+h_C/k\|_2^2
 =2\sum_{\substack{r\ge1\\p\nmid r}}\ \sum_{j\ge e}
          p^{-2j}|u_{r,j}-\bar u_r|^2 .                              \tag{3}
\]
Indeed on each disjoint tower the low coefficients \(j<e\) can be cancelled independently, and in the tail one subtracts a single constant from the \(u_{r,j}\).
The weighted least-squares minimizer is their weighted mean, and the factor two counts both signs of the frequency.
The resulting orthogonal projection exists by (1), although a single cyclotomic product need not attain the infimum.
For a real polynomial \(F\) with centered boundary log \(f=\log|F|-m(F)\), the coefficient at \(n>0\) is \(-\sum_i\overline{w_i}^{\,n}/(2n)\), where \(w_i=z_i/\max(1,|z_i|)^2\) for its roots \(z_i\).
Thus (3) uses only the variation of its reflected power sums along each individual tower, allowing arbitrary tower means.
This distance to all permitted corrections differs from the [energy of the change of one specified correction](Yin_C_G0911_v8.md#layer-energy).

For monic real \(F\), let \(G=F_{[p]}\), \(H=\int\log\max(|F|,|G|)\), \(\mu=m(F)\) and \(f=\log|F|-\mu\).
Then
\[
 H\le \frac{p+1}{2}\left(\mu+\sqrt{\mu^2+\mathcal E_0(f)}\right).
 \tag{4}
\]
In fact, for products of prime-to-\(p\) orders, \(C_{[p]}=C\).
Writing \(A(T)=\int(\log|T|)_+\), the [full-list transfer](Yin_C_G0911_v7.md#difference) gives
\[
 kH=\int\log\max(|CF^k|,|CG^k|)
 \le A(CF^k)+A(CG^k)\le(p+1)A(CF^k).
\]
The normalized log of \(CF^k\) has mean \(\mu\) and squared \(L^2\) norm \(\mu^2+\|f+h_C/k\|_2^2\).
Use \(x_+=(x+|x|)/2\), Cauchy–Schwarz and (3) to obtain (4).
Consequently a uniform bound on the single explicitly weighted variance (3) at \(e=0\) suffices to bound \(H\) for bounded positive \(\mu\).
For \(F=P_{[a]}\) with \(P\in\mathbb Z[X]\) monic of positive measure and \(a\) a positive integer, the [integral difference bound](Yin_C_G0911_v7.md#difference) gives \(H\ge(1+v_p(a))\log p-\log2\).
At bounded \(\mu\), (4) therefore forces \(\mathcal E_0(f)\gg_{p,\mu_{\max}}(1+v_p(a))^2\) for sufficiently large \(v_p(a)\).
If in addition \(|P(0)|=1\), the [first unequal coefficient estimate](Yin_C_G0917_v5.md#powers) improves the lower bound on \(H\) to a constant times \(p^{1+v_p(a)}\) for all sufficiently large \(v_p(a)\) in that interval.
Equation (4) then gives \(\mathcal E_0(f)\gg_{p,\mu_{\max}}p^{2(1+v_p(a))}\).
This implication supplies no converse bounding that variance for general units of small measure.

<a id="shared"></a>
## A common cyclotomic correction for two positive logarithms

Let \(F,G\) be nonzero real polynomials with \(m(F)+m(G)>0\), and \(H=\int\log\max(|F|,|G|)\).
With unrestricted orders,
\[
 \inf_{k,C}\frac{A(CF^k)+A(CG^k)}{k}=\max\{m(F)+m(G),H\}.             \tag{5}
\]
Both entries are lower bounds by integration of the sum and of the maximum after the common mean-zero correction.
The [minimizer for real mean-zero corrections](Yin_C_G0911_v7.md#common-correction) applies to these two boundary logs by its pointwise proof.
Explicitly, put \(s=(\log|F|+\log|G|)/2,\ t=|\log|F|-\log|G||/2,\ \gamma=\int s\).
If \(\int t>0\), the even \(L^2\) function \(\gamma t/\int t-s\) has mean zero and gives the larger of \(2\gamma,\gamma+\int t\).
If \(\int t=0\), use \(\gamma-s\).
Approximation of this minimizer in \(L^2\) by \(h_C/k\) gives convergence of both objective terms because the positive part is 1-Lipschitz and Haar measure has mass one.
Thus the infimum in (5) uses only genuine monic cyclotomic products.

For unrestricted orders, clearing a fixed cyclotomic denominator is also possible with a small uniform upper bound on the additional logarithm.
If \(Q\mid(X^D-1)^M\), the [Vandermonde auxiliary polynomial](Yin_C_G0345_v730.md#auxiliary) \(V_n(X)=\prod_{j=1}^{n-1}(X^j-1)^{n-j}\) has \(\|V_n\|_\infty\le n^{n/2}\) on the circle.
With \(k=n(n-1)/2\), the product \(V_n(X^D)^M\) is divisible by \(Q^k\), while \(k^{-1}\log\|V_n(X^D)^M\|_\infty\le M\log n/(n-1)\).
This one-sided estimate concerns clearing an already specified denominator.

<a id="integer"></a>
## The obstruction without normalization

If \(C,D\) are distinct monic cyclotomic products, write \(C/D=\prod_{n\ge1}(X^n-1)^{b_n}\) with finitely supported integers \(b_n\), and take the first \(n\) with \(b_n\ne0\).
The complex Fourier coefficient of \(h_C-h_D\) at \(n\) is exactly \(-b_n/2\), since no smaller index contributes.
Thus \(\|h_C-h_D\|_1\ge1/2\) and \(\|h_C-h_D\|_2\ge1/\sqrt2\).
In particular the unnormalized set is closed and uniformly separated even when all orders and multiplicities are allowed.
For a concrete unnormalized cost, \(F=X-1\) has measure zero but \(A(CF)\ge1/4\) for every monic cyclotomic product \(C\), by taking \(D=1\) and using that \(h_{CF}\) has mean zero.
Equations (3) and (5) therefore make assertions about normalized powers and do not provide an unscaled cyclotomic correction on an unrestricted positive window.

## Assessment history

### Decision cyclotomic-logarithm-closure

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | The Fourier closure gives the exact normalized approximation costs. The corrected arithmetic lower bounds use an integral seed and the exponential variance bound also uses its unit constant coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Closures for unrestricted and bounded depths](#closure) | Closures for unrestricted and bounded depths. |
| argument | [Quadratic cost and arithmetic powers](#drift) | Quadratic cost and arithmetic powers. |
| argument | [One cyclotomic product for two logarithms](#shared) | One cyclotomic product for two logarithms. |
| argument | [Separation without normalization](#integer) | Separation without normalization. |
| dependency | [Real mean-zero common correction](Yin_C_G0911_v7.md#common-correction) | Real mean-zero common correction. |
| dependency | [Exponential lower bound in the valuation](Yin_C_G0917_v5.md#powers) | Exponential lower bound in the valuation. |
| dependency | [Vandermonde denominator clearing](Yin_C_G0345_v730.md#auxiliary) | Vandermonde denominator clearing. |
| review | [Independent review](../audits/reviews/Yin_R_G1166_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |
| review | [Independent recheck of the correction](../audits/reviews/Yin_R_G1169_v1.md#finding) | The integral seed, unit condition and quantitative variance bounds in the repaired implication. |

## Current assessment

[Selected decision](#decision-cyclotomic-logarithm-closure)
