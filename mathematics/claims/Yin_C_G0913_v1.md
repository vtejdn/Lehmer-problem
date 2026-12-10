---
author: Yin
---

# Cyclotomic grid factors with a bounded Mahler measure after a monomial perturbation

<a id="structure"></a>
## Approximation by factors of a bounded-order grid

Let \(n\ge2\) and let \(H\) be a nonconstant monic integer divisor of \(X^n-1\).
For any integers \(g\ge1\), \(j\ge0\) and complex \(a\) with \(|a|\ge1\), let \(G(X)=H(X^g)+aX^j\).
Given \(Y\ge2\), define
\[
 h_q=\left\lceil\frac{2\log Y}{\log q}\right\rceil,\qquad
 s=\gcd\!\left(n,\prod_{\substack{q\le Y\\q\ {\rm prime}}}q^{h_q}\right)
       \le Y^{3Y}.
\]
There is a monic integer divisor \(H_s\) of \(X^s-1\), possibly \(1\), such that
\[
 \frac1n\,\#\big(\{H=0\}\mathbin{\triangle}
                     \{H_s(X^{n/s})=0\}\big)
       \ \le\ \frac{2\mathcal J}{\log Y}+\frac1Y,
 \qquad
 \mathcal J=\frac1n\log\left|\operatorname{Res}
       \left(H,\frac{X^n-1}{H}\right)\right|
       \ \le\ \coth(1/2)\big(m(G)+\sqrt\pi\,\zeta(3/2)\big)+\frac{\pi^2}{96}.       \tag{S}
\]
The count is the number of original grid points on which membership differs.
It is normalized by the size of the whole grid.
There is no bound on the number of cyclotomic factors of the input.
In particular, bounded total shifted measure gives an approximation to any prescribed positive error with a reduced conductor bounded independently of \(n,g,j,a\).
For rough conductors there is also the direct inequality
\[
 \mathcal J\ \ge\ (\log\ell(n))\,\frac{\deg H}{n}
                                       \left(1-\frac{\deg H}{n}\right),                 \tag{B}
\]
where \(\ell(n)\) is the least prime divisor.
Thus at conductors with least prime divisor tending to infinity, any partition retaining fractions bounded away from both zero and one has diverging complete shifted measure.
No bound on the Mahler measure of the error factors follows merely from their proportion.

<a id="deformations"></a>
## The cost of perturbing one cyclotomic polynomial

For \(n\ge2\), let \(\ell(n)\) be its smallest prime divisor and put
\[
 A_n=\sum_{q\mid n,\ q\ {\rm prime}}\frac{\log q}{q-1},
 \qquad d_n=\varphi(n),\qquad
 \delta(\Phi_n)=\frac{d_n}{|\operatorname{disc}\Phi_n|^{1/d_n}}.
\]
There are absolute constants \(c>0\) and \(C<\infty\) such that, for every \(g\ge1\), \(j\ge0\) and complex \(a\) with \(|a|\ge1\),
\[
 m\big(\Phi_n(X^g)+aX^j\big)
       \ \ge\ c\min\{A_n,\log\ell(n)\}-C .                              \tag{1}
\]
Here \(g,j\) are integers and \(m\) denotes total logarithmic Mahler measure.
In the [cyclotomic example with a large discriminant ratio on a power window](Yin_C_G0910_v2.md#cyclotomic), every conductor constructed for window parameter \(N\) satisfies \(\delta(\Phi_n)\ge N\) and \(\ell(n)>pvN\) for fixed \(p,v>0\).
Consequently (1) is at least \(c\log N-O_{p,v}(1)\), uniformly in the exponent, dilation, scalar and choice of conductor meeting these conditions.
This excludes all the complete polynomials in that monomial perturbation of the specified controls from a bounded-measure sequence as \(N\to\infty\).
The [existing estimate in the number of prime factors](Yin_C_G0345_v91.md#statement) gives a stronger rate on these single-cyclotomic parents, since \(A_n\le\omega(n)\log\ell(n)/(\ell(n)-1)\) and hence \(\omega(n)\gg_{p,v} N\) in the stated window.
The estimate below uses the full allocation of factors on a grid and applies to products with unboundedly many distinct conductors.

<a id="grid-sampling"></a>
## Sampling a circle-root polynomial on its own grid

Let \(H\) be a nonconstant monic divisor over \(\mathbb C\) of \(X^n-1\), of degree \(d\), and put \(L(t)=\log|H(e^{it})|\).
The normalized circle measure is \(d\nu=dt/(2\pi)\), and \(L^-=\max(0,-L)\).
Writing \(D_H=|\operatorname{disc}H|\), one has
\[
 \int L^-\,d\nu
 \ \ge\ \tanh(1/2)\frac dn
            \left[\log\!\left(\frac{n}{D_H^{1/d}}\right)-\frac{\pi^2}{96}\right]_+ .
                                                                           \tag{2}
\]
The convention is \(D_H=1\) in degree one.
Take \(\rho=e^{-1/n}\) and a root \(\zeta\) of \(H\).
For every other root \(\xi\), let \(k\in[1,n/2]\) be the smaller positive distance between the two grid indices modulo \(n\).
Then \(|\zeta-\xi|\ge4k/n\) and
\[
 \frac{|\rho\zeta-\xi|^2}{|\zeta-\xi|^2}
      =\rho+\frac{(1-\rho)^2}{|\zeta-\xi|^2}
      \le1+\frac1{16k^2}.
\]
At most two roots occur at each such distance.
Taking logarithms, summing the upper errors and using \(1-\rho\le1/n\) for the factor at \(\zeta\) yields
\[
 \log|H(\rho\zeta)|\le\log|H'(\zeta)|-\log n+\frac{\pi^2}{96}.
\]
The product of the absolute derivatives over the roots is \(D_H\).
The integrable boundary logarithm has Poisson integral \(\log|H(\rho e^{it})|\), by the Fourier series of each circle-root factor, or the [circle-root Poisson comparison](Yin_C_G0345_v101.md#poisson).
The sum of the Poisson kernels at all \(n\) grid points is \(nP_{\rho^n}(nt)\) and is bounded by \(n\coth(1/2)\).
Positivity of the kernel bounds \(-\sum_{H(\zeta)=0}\log|H(\rho\zeta)|\) from above by \(n\coth(1/2)\int L^-\,d\nu\).
Together the two estimates and nonnegativity give (2).

Let \(K=(X^n-1)/H\).
At each root of \(H\) one has \(H'(\zeta)K(\zeta)=n\zeta^{n-1}\).
Consequently \(D_H|\operatorname{Res}(H,K)|=n^d\), including \(K=1\), and (2) yields
\[
       \mathcal J\le\coth(1/2)\int L^-\,d\nu+\frac{\pi^2}{96}\frac dn .
\]
The [one-monomial inequality](Yin_C_G0345_v90.md#statement) applies to \(H(X^g)\), which has only circle roots.
Its boundary logarithm has mean zero, and the perturbation has constant boundary modulus \(|a|\ge1\).
It follows that \(\int L^-\,d\nu\le m(G)+\sqrt\pi\,\zeta(3/2)\), giving the upper bound in (S).

<a id="allocation"></a>
## Resultant costs between the selected and omitted conductors

Each factor \(\Phi_b\) with \(b\mid n\) is either present in \(H\) or present in \(K\), by irreducibility and separability.
Write \(c(b)=1\) in the first case and \(0\) in the second.
For \(q^e\parallel n\) and \(t\mid n/q^e\), compare the \(e+1\) colors \(c(tq^i)\), \(0\le i\le e\).
Put \(\nu_q(i)=\varphi(q^i)/q^e\), including \(\varphi(1)=1\).
Then
\[
 \mathcal J=\sum_{q^e\parallel n}(\log q)
  \sum_{t\mid n/q^e}\frac{\varphi(t)}{n/q^e}
  \sum_{0\le i<k\le e}\nu_q(i)|c(tq^i)-c(tq^k)|,                        \tag{3}
\]
where \(q\) ranges over prime divisors throughout.
For completeness, a prime \(q\) divides the resultant of two distinct cyclotomic polynomials only if their conductors have the same \(q\)-free part.
Indeed for \(q\nmid t\) the roots of \(\Phi_t\) modulo \(q\) have exact order \(t\) by the separable factorization of \(X^t-1\).
For \(k\ge1\) the identity \(\Phi_{tq^k}(X)=\Phi_t(X^{q^k})/\Phi_t(X^{q^{k-1}})\) gives reduction \(\Phi_t(X)^{\varphi(q^k)}\).
Conversely for \(0\le i<k\), at a primitive \(tq^i\)-th root \(\zeta\) the numerator and denominator in the identity vanish simply.
Their derivative ratio is
\[
 q\zeta^{q^k-q^{k-1}}\,
      \frac{\Phi_t'(\zeta^{q^k})}{\Phi_t'(\zeta^{q^{k-1}})} .
\]
Both powered arguments traverse all primitive \(t\)-th roots with the same multiplicity as \(\zeta\) varies.
The absolute resultant is therefore exactly \(q^{\varphi(tq^i)}\).
Multiplying these contributions over opposite colors proves (3).

For squarefree \(n\), (3) becomes
\[
 \mathcal J=\sum_{q\mid n,\ q\ {\rm prime}}\frac{\log q}{q}
      \sum_{t\mid n/q}\frac{\varphi(t)}{n/q}|c(t)-c(tq)|.
\]
For example, assign \(\Phi_b\) to \(H\) precisely when \(b\) has an odd number of prime divisors.
Then every displayed difference is one and \(\mathcal J=\sum_{q\mid n}(\log q)/q\).
For the squarefree conductors of the prescribed-window example in (1), this sum is at least \(A_n/2\ge(\log N)/2\).
Here both parts contain \(2^{\omega(n)-1}\) distinct cyclotomic factors.
Thus arbitrarily complicated partitions can incur a logarithmic cost even when shifts, coefficients and dilations all vary.

<a id="compression"></a>
## Replacing high prime coordinates and rare prime-power levels

Select a point uniformly among all \(n\)-th roots of unity.
Its order \(b\) has probability \(\varphi(b)/n\), with independent coordinates \(i_q=v_q(b)\) distributed according to \(\nu_q\).
Let \(f=c(b)\), and let \(V_q\) denote its variance over coordinate \(i_q\) with the other coordinates held fixed.
Writing \(t\) for the product of the other prime powers in \(b\), the exact variance is
\[
 V_q=\sum_{i<k}\nu_q(i)\nu_q(k)|c(tq^i)-c(tq^k)|.
\]
Thus (3) bounds \(\sum_q(\log q)\mathbb E V_q\) by \(\mathcal J\).
For a product distribution, \(\operatorname{Var}(f)\le\sum_q\mathbb E V_q\).
Indeed reveal the coordinates successively and telescope the variances of the conditional expectations.
The contribution of each newly revealed coordinate is at most its expected single-coordinate variance by Jensen's inequality applied over the unrevealed coordinates.
This gives (B), since \(\mathbb E f=\deg H/n\).
Conditioning instead on all \(i_q\) at \(q\le Y\), the same inequality for the remaining product distribution gives
\[
 \mathbb E\operatorname{Var}(f\mid i_q,\ q\le Y)
     \le\sum_{q>Y}\mathbb E V_q\le\frac{\mathcal J}{\log Y}.
\]
Replace \(f\) on each such fiber by its majority value, breaking ties arbitrarily.
For a zero-one variable with success probability \(b_0\), this changes a fraction \(\min(b_0,1-b_0)\le2b_0(1-b_0)\).
The total changed fraction is at most \(2\mathcal J/\log Y\).

For \(q\le Y\) put \(e'_q=\min(e_q,h_q)\), where \(q^{e_q}\parallel n\).
After the power \(n/s\), the order coordinate becomes \(i'_q=\max(0,i_q-e_q+e'_q)\).
If \(e_q\le h_q\) it retains the entire small-prime coordinate.
When \(e_q>h_q\), only \(i_q\le e_q-h_q\) can be ambiguous, and this event has probability \(q^{-h_q}\) by summation of \(\varphi(q^i)\).
At such coordinates take one fixed representative of each ambiguous value when evaluating the majority rule.
The additional error is at most \(\sum_{q\le Y,\ e_q>h_q}q^{-h_q}\le1/Y\).
The resulting rule depends only on the order after the power \(n/s\), hence selects a divisor \(H_s\) of \(X^s-1\) by its primitive conductors.
Its pullback to the entire original grid gives the symmetric-difference count in (S).
Finally \(q^{h_q}\le qY^2\le Y^3\), and at most \(Y\) primes enter, as required for the uniform bound on \(s\).
For squarefree \(n\) the final \(1/Y\) can be omitted because no small-prime coordinate is compressed.
For \(n=q\) prime and \(H=X-1\), one has \(\mathcal J=(\log q)/q\) and \(\operatorname{Var}(f)=(1-1/q)/q\), so the coefficient of \(\log\ell(n)\) in (B) is asymptotically attained.

<a id="prime-loss"></a>
## Removing the density loss at conductors with large prime divisors

For \(H=\Phi_n\), the [cyclotomic discriminant formula](../audits/literature/Bel17/Yin_U002.md#bel17-u002) gives \(\log(n/D_H^{1/d_n})=A_n\) and \(\delta(\Phi_n)=(d_n/n)e^{A_n}\).
Put \(A=A_n>0\), \(\ell=\ell(n)\), and for \(s\ge0\) write
\[
 U(s)=\prod_{q\mid n,\ q\ {\rm prime}}(1-q^{-1-s})^{-1}.
\]
The finite logarithmic derivative satisfies \(-(\log U)'(s)=\sum_{q\mid n}\log q/(q^{1+s}-1)\le A\), with the sum over prime divisors.
Thus \(U(0)\le e U(1/A)\).
For \(s>0\), expand \(U(s)\) over positive integers supported on these primes.
Every integer \(k<\ell\) is coprime to their product, so multiplying such an integer \(k\) by an integer from the expansion gives distinct products as the pair varies.
Consequently
\[
 U(s)\sum_{1\le k<\ell}k^{-1-s}\le \zeta(1+s)\le1+1/s,\qquad
 \sum_{1\le k<\ell}k^{-1-s}\ge\int_1^\ell x^{-1-s}dx=\frac{1-\ell^{-s}}s.
\]
Using \(s=1/A\) gives
\[
 \frac{d_n}{n}=\frac1{U(0)}
   \ \ge\ e^{-1}\frac{A}{1+A}\big(1-e^{-\log\ell/A}\big).
\]
For \(A\ge1\), it follows that \((d_n/n)A\ge(1-e^{-1})\min\{A,\log\ell\}/(2e)\).
For \(A<1\) an absolute additive constant covers the same comparison.

Jensen's formula gives \(\int L^+\,d\nu=\int L^-\,d\nu\), since all roots of \(\Phi_n\) are on the circle and it is monic.
Angular dilation preserves this integral.
The [circle-root perturbation inequality](Yin_C_G0345_v90.md#statement), with perturbation of constant boundary modulus \(|a|\ge1\), gives
\[
 m(\Phi_n(X^g)+aX^j)\ge\int L^-\,d\nu-\sqrt\pi\,\zeta(3/2).
\]
Combining this with (2) proves (1).
The window consequence follows from \(A_n\ge\log\delta(\Phi_n)\).

<a id="cofactor-price"></a>
## A reciprocal factor of bounded measure requires a growing noncyclotomic cofactor

Take conductors satisfying the window conditions above with \(N\to\infty\), integer \(a\ne0\), and write \(D=g\varphi(n)\).
If a monic irreducible reciprocal nontorsion polynomial \(F\) divides \(\Phi_n(X^g)+aX^j\), then \(D=2j\).
Indeed at a root \(\beta\) of \(F\) both \(\beta\) and \(\beta^{-1}\) annihilate the shifted polynomial.
The reciprocal identity for \(\Phi_n(X^g)\) gives \(\beta^{D-2j}=1\), forcing the exponent to vanish.
The shift is therefore monic of degree \(D\), and its quotient by \(F\) is an integral monic polynomial \(Q\).

Let \(h\) be the degree left in \(Q\) after removing all cyclotomic factors with multiplicity.
Suppose \(m(F)\) stays bounded.
Put \(Y=1+m(FQ)\) and \(\Delta=\log(2D)\).
For large \(N\), (1) gives \(Y\gg\log N\), hence \(m(Q)=m(FQ)-m(F)\ge Y/2\).
The [cofactor bound for central shifts](Yin_C_G0345_v102.md#statement) then yields
\[
 1\ll h/D+D^{-1/2}h^{3/4}\big((Y+\Delta)/Y^2\big)^{1/4}.
\]
At least one term controls a fixed positive constant.
Since \(y^2/(y+\Delta)\) increases for positive \(y\), it follows that
\[
 h\ \gg\ \min\!\left\{D,\,
            D^{2/3}\left(\frac{(\log N)^2}{\log N+\log(2D)}\right)^{1/3}\right\}.
\]
In particular removing only cyclotomic factors preserves the entire diverging measure.
The estimate leaves open the size of the measure that an individual irreducible factor can retain when the noncyclotomic cofactor is sufficiently large.

## Assessment history

### Decision cyclotomic-grid-compression

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:33 |
| status | proved |
| reason | The divisor approximation, the loss from large primes and the cost to other factors have been independently verified. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounded-grid approximation](#structure) | Bounded-grid approximation. |
| argument | [Application to deformed grids](#deformations) | Application to deformed grids. |
| argument | [Boundary sampling](#grid-sampling) | Boundary sampling. |
| argument | [Resultant contributions by prime](#allocation) | Resultant contributions by prime. |
| argument | [Approximation by a bounded divisor](#compression) | Approximation by a bounded divisor. |
| argument | [Divergence as the least prime grows](#prime-loss) | Divergence as the least prime grows. |
| argument | [Cost to remaining factors](#cofactor-price) | Cost to remaining factors. |
| dependency | [Constant-modulus perturbation inequality](Yin_C_G0345_v90.md#statement) | Constant-modulus perturbation inequality. |
| dependency | [Circle-root Poisson comparison](Yin_C_G0345_v101.md#poisson) | Circle-root Poisson comparison. |
| dependency | [Central-shift cofactor estimate](Yin_C_G0345_v102.md#statement) | Central-shift cofactor estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1132_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-cyclotomic-grid-compression)
