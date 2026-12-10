---
author: Yin
---

# The prime orders required of a correction to one prescribed power

<a id="one-power"></a>
## A boundary lower bound at the specified exponent

Let \(P\) be a monic integer polynomial with unit constant term and \(\mu=m(P)>0\).
For \(n\ge1\) write its full power polynomial in constant-one reversal convention as \(F_n(z)=\prod_i(1-\alpha_i^n z)\).
Let \(K=\prod_h (\Phi_h^*)^{b_h}\) be any finite signed cyclotomic product in that convention, with net multiplicities \(b_h\in\mathbb Z\).
For a prime \(p\) put
\[
       t_p(K)=\min_{p\mid h,\, b_h\ne0} v_p(b_h)
\]
with empty minimum \(+\infty\).
At the individual exponent \(n\) one has
\[
  2(p+1)\int\bigl|\log|F_nK|\bigr|\,d\nu
      \ \ge\ p^{1+\min(v_p(n),t_p(K))}e^{-(p+1)n\mu}-1 .            \tag{1}
\]
Neither the degree of \(P\) nor the size of its power fibers appears here.
For \(K=1\), \(p=2\), and \(n=2^j\) with \(n\mu\le1\), this gives
\(\int\log^+|F_n|\,d\nu\gg n\) and \(\log\|F_n\|_2\gg n\) at every such \(n\).
The bounds concern the actual single power polynomial.
For all \(n=2^j\), including \(n\mu>1\), Jensen also gives \(\log\|F_n\|_2\ge n\mu\).

<a id="precision"></a>
## Exact congruence of a signed cyclotomic product under powering

Let \(K_{[p]}\) raise every root in the numerator and denominator of \(K\) to the \(p\)-th power, preserving all signed multiplicities and the constant-one normalization.
The integer series \(K_{[p]}/K-1\) has coefficientwise \(p\)-adic valuation exactly \(1+t_p(K)\); it is zero if \(t_p(K)=+\infty\).
Here the valuation of a series is the minimum of its coefficient valuations.
To see this, for \(p\nmid M\) let \(A_M=\Phi_M^*\) and \(H_M(z)=A_M(z)^p/A_M(z^p)\).
Its logarithm in \(\mathbb Q[[z]]\) satisfies
\[
   p^{-1}\log H_M(z)=-\sum_{p\nmid b}\frac{c_M(b)}{b}z^b,\qquad
          c_M(b)=\sum_{\zeta\ {\rm primitive}\ M}\zeta^b .
\]
The missing terms cancel since raising to \(p\) permutes the primitive \(M\)-th roots.
A factor at order \(M\) contributes nothing to \(K_{[p]}/K\).
One at order \(pM\) contributes \(H_M\), since its roots map with multiplicity \(p-1\) onto order \(M\).
For \(j\ge2\) a factor at order \(p^jM\) contributes \(H_M(z^{p^{j-1}})/H_M(z^{p^{j-2}})\), by the cyclotomic quotient formula and the fiber size \(p\).
Thus the coefficients of \(p^{-1}\log(K_{[p]}/K)\) at indices \(p^j b,\ p\nmid b,\ j\ge0\), are
\[
     -b^{-1}\sum_{p\nmid M}
         (b_{p^{j+1}M}-b_{p^{j+2}M})c_M(b).
\]
The minimum valuation of all the differences in these rows is \(t_p(K)\) when finite, by telescoping the finitely supported columns.
A row with a difference of that valuation retains a coefficient of that valuation after summation.
Indeed divide its differences by the common power of \(p\) and reduce modulo \(p\).
If the resulting sums vanished at every \(b\) prime to \(p\), they would vanish at all positive integers \(b\) because \(c_M(pb)=c_M(b)\).
In \(\overline{\mathbb F}_p\) these sums are the powers of pairwise distinct nonzero primitive roots, weighted by the row entries at their respective orders.
Using exponents from one to the number of roots gives an invertible Vandermonde matrix, a contradiction.
If all differences vanish, then the ratio is one.

For a constant-one series and an integer \(u\ge1\), divisibility of its nonconstant part by \(p^u\) is equivalent to the same divisibility of its formal logarithm.
Use the power series for the logarithm and exponential coefficient by coefficient, with \(ju-v_p(j)\ge u\) and \(ju-v_p(j!)\ge u\) for \(j\ge1\).
This includes \(p=2\) and proves the claimed precision.

<a id="transfer"></a>
## Transferring the comparison to one polynomial

The [integer congruence for the full power lists](Yin_C_G0911_v1.md#digits) gives \(F_{pn}\equiv F_n\bmod p^{1+v_p(n)}\).
Thus \(G=F_nK\) and \(G_{[p]}=F_{pn}K_{[p]}\) agree coefficientwise modulo \(p^{1+\min(v_p(n),t_p(K))}\) as integer series at zero.
They differ because their measures are \(n\mu\) and \(pn\mu\).
Their first unequal coefficient has modulus at least this prime power.
Clear a common constant-one cyclotomic denominator on both sides.
It preserves the first unequal coefficient, adds zero measure, and makes two constant-one polynomials of the same degree, since powering preserves the signed numerator-minus-denominator degree.
The [first unequal coefficient estimate](Yin_C_G0917_v5.md#coefficient) bounds that coefficient by
\[
         e^{(p+1)n\mu}
        \left(1+2\int|\log|G_{[p]}|-\log|G||\,d\nu\right).
\]
Averaging over the \(p\)-th roots of each angle gives \(\log|G_{[p]}|=pT_p\log|G|\), with \(T_p\) a contraction on \(L^1\), by the factorization of signed power lists.
The triangle inequality now proves (1).

For the claimed dyadic consequence put \(I=\int\log^+|F_n|\), so the left integral in (1) is \(2I-n\mu\).
For \(n\mu\le1\) its right side is at least \(2n e^{-3}-1\).
This gives \(I\gg n\) for all sufficiently large \(n\).
For bounded dyadic \(n\) a uniform positive lower bound for \(I\) follows from (1) when \(n\mu\le(\log 2)/6\), and from \(I\ge n\mu\) otherwise.
Finally \(2I\le\log(1+\|F_n\|_2^2)\) by Jensen, and the two unit endpoints bound the norm below by \(\sqrt2\), giving the stated single-exponent norm estimate.

<a id="many-primes"></a>
## A common power in a positive measure window

Fix \(0<u<v\).
There is a constant \(\delta>0\) depending only on this interval with the following property for sufficiently small \(\mu>0\).
Write \(L=\log(1/\mu)\), \(Y=\delta\sqrt{L\log L}\).
There is an integer \(n\) in the prescribed window \(u<n\mu<v\), chosen independently of the correction, such that every signed cyclotomic \(K\) satisfying
\[
                  \int|\log|F_nK||\,d\nu\le e^Y
\]
has a nonzero multiplicity \(b_h\) at an order divisible by \(p\) for every prime \(Y\le p\le2Y\).
More precisely one must have \(v_p(b_h)<j_p\) for some such order, where
\[
          j_p=\left\lceil
             \frac{(p+1)v+\log(1+2(p+1)e^Y)}{\log p}\right\rceil .
\]
In particular the conductors of the correction involve \(\gg\sqrt{L/\log L}\) distinct primes, and its total signed-factor degree \(\sum_h |b_h|\varphi(h)\) is \(\gg L\).

Indeed choose \(n\) divisible by \(A=\prod_{Y\le p\le2Y}p^{j_p}\).
The [prime number theorem](../audits/literature/Ked07/Yin_U001.md#ked07-u001) gives \(\log A\ll_v Y^2/\log Y\), which is less than \(L/2\) upon choosing \(\delta\) small.
Some multiple fits strictly between \(u/\mu\) and \(v/\mu\).
If every multiplicity at orders divisible by one of these primes were divisible by \(p^{j_p}\), including the case of no such orders, (1) would force the integral to exceed \(e^Y\).
This proves the simultaneous claim for all corrections.
For any order \(h\), the sum of \(p-1\) over the listed primes dividing \(h\) is at most their product, which is at most \(\varphi(h)\) when the list is nonempty and consists of odd primes.
Summing over the support gives total degree at least \(\sum_{Y\le p\le2Y}(p-1)\gg Y^2/\log Y\gg L\).
This supplies a necessary expense at one exponent of each small-measure orbit.
It does not upper-bound the expense available for an unrestricted correction.


<a id="density"></a>
## Most individual powers in a shrinking measure window

Along any sequence \(k\to\infty,\ k\mu\to0\), for every fixed \(A>0\) the proportion of \(1\le n\le k\) with \(\int\log^+|F_n|\le A\) tends to zero.
The same holds for the proportion with \(\log\|F_n\|_2\le A\).
Indeed fix any finite set of sufficiently large primes.
Eventually \((p+1)k\mu\le1\) for every prime in that set.
For each multiple \(n\le k\) of such a \(p\), (1) with \(K=1\) gives
\[
        \int\log^+|F_n|\ge\frac{p^2/e-1}{4(p+1)} .
\]
The primes can all be taken large enough that the last bound exceeds any prescribed threshold.
The exceptional set has upper proportion at most the product of \(1-1/p\) over the finite set, by periodic counting.
This product can be made arbitrarily small because the reciprocal prime sum diverges, also by the prime number theorem used above.
Finally \(2\int\log^+|F_n|\le\log(1+\|F_n\|_2^2)\) transfers the result to the coefficient norms.

## Assessment history

### Decision single-power-conductor-precision

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:25 |
| status | proved |
| reason | The exact Frobenius precision of the signed correction and the first unequal coefficient force the one-power boundary estimate. A common multiple in each window yields the stated conductor and multiplicity requirements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual power](#one-power) | Individual power. |
| argument | [Exact precision](#precision) | Exact precision. |
| argument | [Transfer](#transfer) | Transfer. |
| argument | [Positive window](#many-primes) | Positive window. |
| argument | [Density](#density) | Density. |
| dependency | [Powered polynomial digits](Yin_C_G0911_v1.md#digits) | Powered polynomial digits. |
| dependency | [First coefficient](Yin_C_G0917_v5.md#coefficient) | First coefficient. |
| dependency | [Prime count](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Prime count. |
| review | [Independent review of the exact precision and archimedean consequences](../audits/reviews/Yin_R_G1214_v1.md#finding) | Independent review of the exact precision and archimedean consequences. |

## Current assessment

[Selected decision](#decision-single-power-conductor-precision)
