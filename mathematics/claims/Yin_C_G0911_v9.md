---
author: Yin
---

# Large values of a powered polynomial at roots of unity of small order

<a id="orders"></a>
## The norm at each order and the total weight of exceptions

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\) and positive logarithmic Mahler measure \(m(P)\).
For positive \(a\) and a prime \(p\), set \(F=P_{[a]}\), \(G=P_{[ap]}\), \(j=v_p(a)\) and \(t=(j+1)\log p-\log2\).
The brackets mean powering the full root list with multiplicities.
For an order \(q\ge1\) let \(A_q(H)\) be the average of \(\log^+|H|\) over all primitive \(q\)-th roots of unity, taking \(\log^+0=0\).
Call \(q\) exceptional if \(\Phi_q\mid G-F\).
For each other order there is the sharper estimate
\[
 \frac1{\varphi(q)}\sum_{\operatorname{ord}\zeta=q}
       \max\bigl(\log|F(\zeta)|,\log|G(\zeta)|\bigr)\ \ge\ t .        \tag{1}
\]
Here \(\log0=-\infty\), and both values cannot vanish at a nonexceptional order.
Indeed the [integral power congruence](Yin_C_G0911_v1.md#digits) makes \((G-F)/p^{j+1}\) an integer polynomial.
At a primitive root of a nonexceptional order its value is a nonzero algebraic integer, whose absolute norm is at least one.
The pointwise inequality \(|G-F|\le2\max(|F|,|G|)\) gives (1) on that orbit, keeping the coefficient gain in the [boundary difference estimate](Yin_C_G0911_v7.md#difference).
For any nonzero common multiplier \(C\in\mathbb Z[X]\) with \(\Phi_q\nmid C\), the same argument applied to \(C(G-F)\) gives
\[
                         A_q(FC)+A_q(GC)\ge t .                         \tag{2}
\]

The polynomial \(G-F\) is nonzero since \(m(G)=p\,m(F)>m(F)\), and its leading terms cancel.
Thus the total \(\sum\varphi(q)\) over all exceptional orders is at most \(D=d-1\).
In (2), counting also the orders dividing \(C\) increases this upper bound by at most \(\deg C\).
There is a sharper choice of \(D\) when \(F\) and \(G\) are both reciprocal of degree \(d\) with constant coefficient one.
This includes the full powers of a reciprocal algebraic unit of even degree with reciprocal minimum.
Let \(k\) be the first positive index at which the power sums of \(F\) and \(G\) differ.
Such an index exists by Newton's identities and \(F\ne G\).
Those identities place the first differing coefficient from the leading end at index \(k\), and reciprocity places the first difference from the constant end at the same index.
In particular \(2k\le d\) and \((G-F)/X^k\) has degree exactly \(d-2k\) and nonzero constant term.
We may therefore use \(D=d-2k\) in every exceptional-order count below.

<a id="transfer"></a>
## Passing from two powers to one polynomial

The factorization \(|G(\zeta)|=\prod_{\eta^p=\zeta}|F(\eta)|\) allows the samples to be taken on \(F\) alone.
For \(p\nmid q\), the preimages of each primitive \(q\)-th root consist of one root of order \(q\) and \(p-1\) of order \(pq\).
For \(p\mid q\) all \(p\) preimages have order \(pq\).
Consequently (1) implies, at every nonexceptional order,
\[
 \begin{cases}
 2A_q(F)+(p-1)A_{pq}(F)\ge t,&p\nmid q,\\
 A_q(F)+p A_{pq}(F)\ge t,&p\mid q .
 \end{cases}                                                         \tag{3}
\]
If \(t>0\), (1) also supplies an individual \(\zeta\) with \(\max(\log|F(\zeta)|,\log|G(\zeta)|)\ge t\).
Either \(\zeta\) itself or one of its \(p\)-th roots then satisfies \(\log|F(\eta)|\ge t/p\).
Each resulting point \(\eta\) can serve at most two source points, namely \(\eta\) and \(\eta^p\).
Each resulting order likewise serves at most two source orders.

For \(p\nmid q\), an integer norm can rule out exceptionality even at small \(q\).
Write \(R_q(H)=|\operatorname{Res}(\Phi_q,H)|\).
Taking the product of the preimage factorization gives \(R_q(G)=R_q(F)R_{pq}(F)\).
If \(R_q(F)>0\) and \(q\) is exceptional, then \(F=G\) at each primitive \(q\)-th root and hence \(R_{pq}(F)=1\).
Thus \(R_{pq}(F)>1\) certifies (1)–(3) whenever \(R_q(F)>0\), in particular for every \(F\) arising from a nontorsion irreducible input.

<a id="small-orders"></a>
## Many orders up to the square root of the degree

For an integer \(Y\ge1\) put \(W_Y=\sum_{q\le Y}\varphi(q)\).
The total number of primitive sample points at the nonexceptional orders \(q\le Y\) is at least \(W_Y-D\).
Since each such order accounts for at most \(Y\) points, the conclusion about individual values following (3) gives, for \(t>0\),
\[
 \#\{\,n\le pY:\ \exists\,\eta,\ \operatorname{ord}\eta=n,\
                       \log|F(\eta)|\ge t/p\,\}
       \ \ge\ \frac{W_Y-D}{2Y}.                                       \tag{4}
\]
To bound \(W_Y\), count ordered pairs in \(\{1,\ldots,Y\}^2\).
At most \(Y^2\sum_{n\ge2}n^{-2}<3Y^2/4\) have a nontrivial common divisor.
The coprime pairs number \(2W_Y-1\) by reflection about the diagonal, so \(W_Y>Y^2/8\).
At \(Y=\lceil4\sqrt d\rceil\), (4) gives at least \(Y/32\) distinct orders up to \(pY\) at which \(F\) has such a value.
This requires positive measure and keeps full root multiplicities even if the powered roots collide.
When the first differing trace index is known, taking \(Y=\lceil4\sqrt{d-2k+1}\rceil\) instead gives at least \(Y/32\) orders in this smaller range.
For a common multiplier the same exceptional-weight calculation gives at least \((W_Y-D-\deg C)/Y\) orders \(q\le Y\) on which the larger of \(|FC|\) and \(|GC|\) attains \(e^t\) or more, by the norm proof of (2).

<a id="point-count"></a>
## A discriminant bound for the number of individual samples

Assume in addition that \(F\) and \(G\) have distinct roots within each polynomial.
This holds when \(P\) is the minimum of an algebraic unit whose positive powers preserve its degree.
Set \(\rho=e^{-1/d}\), \(b=\log(1/(1-\rho))\), and for \(H=F,G\) define
\[
 U_H=m(H)+\tfrac12+
   \sqrt{b\left(db-\tfrac12 d(d-1)\log\rho
                    +2(d-1)m(H)-\log|\operatorname{disc}H|\right)},\qquad
 U=\max(U_F,U_G).
\]
Then \(\log^+|H(w)|\le U_H\) at every point of the unit circle.
Indeed, write \(z_i\) for the roots of \(H\), \(w_i=z_i/\max(1,|z_i|)^2\), and \(s_n=\sum_i w_i^n\).
For \(|w|=1\), the exact boundary factorization is \(|H(w)|=e^{m(H)}\prod_i|1-w_i\bar w|\).
The inequality \(|1-v|^2\le\rho^{-1}|1-\rho v|^2\) for \(|v|\le1\) permits damping each logarithm at total cost \(-d\log\rho/2=1/2\).
Expanding the damped logarithms and applying Cauchy–Schwarz bounds their sum above by \((b\sum_{n\ge1}\rho^n|s_n|^2/n)^{1/2}\).
For completeness, expanding the squared sums gives \(-\sum_{i,l}\log|1-\rho w_i\overline{w_l}|\), as in the [reflected-root energy estimate](../ledger/Yin_L_G0462_v70.md#energy).
The diagonal terms cost at most \(db\).
Put \(B_i=\max(1,|z_i|)\).
For distinct roots, \(B_iB_l|1-w_i\overline{w_l}|\ge|z_i-z_l|\).
There is equality across the unit circle, and for two roots on the same side this follows from \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\) on the closed disk, reflecting both roots when they are exterior.
Use the damping inequality above on these off-diagonal terms and multiply the pair distances to obtain precisely \(db-d(d-1)\log\rho/2+2(d-1)m(H)-\log|\operatorname{disc}H|\).
This also proves its nonnegativity.

For any finite collection \(\mathcal S\) of source orders, let \(W=\sum_{q\in\mathcal S}\varphi(q)\), and suppose \(W>D\).
Given \(0<T<t\), at least
\[
           \frac{(W-D)(t-T)}{2(U-T)}                                  \tag{5}
\]
distinct roots of unity \(\eta\) with order in \(\mathcal S\cup p\mathcal S\) satisfy \(\log|F(\eta)|>T/p\), where \(p\mathcal S=\{pq:q\in\mathcal S\}\).
Indeed on every good orbit the mean of the nonnegative maximum of the two positive logarithms is at least \(t\) and each term is at most \(U\).
At least the proportion \((t-T)/(U-T)\) of its points therefore have maximum strictly greater than \(T\).
Summing over the surviving orbits and applying the transfer with at most two source points per witness proves (5).

For fixed \(p,v\) and \(m(F)\le v\), the integrality of the two nonzero discriminants gives \(U\ll_{p,v}\sqrt d\,\log(2d)\), since \(m(G)=p\,m(F)\) and \(b=\log d+O(1)\).
With all \(q\le\lceil4\sqrt d\rceil\), \(t>0\), and \(T=t/2\), (5) supplies
\[
       \gg_{p,v}\frac{(j+1)\sqrt d}{\log(2d)}
\]
distinct points of order at most \(p\lceil4\sqrt d\rceil\) with \(\log|P_{[a]}(\eta)|>t/(2p)\).
The estimate (4) simultaneously supplies \(\gg\sqrt d\) distinct orders in that range.
These bounds describe sampled boundary values on divisible powers and leave the unrestricted positive Mahler gap open.

## Assessment history

### Decision torsion-sample-supply

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:41 |
| status | proved |
| reason | Independent review confirms the orbit estimates, the counts of distinct orders and points, and the separate squarefree hypothesis for the discriminant estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Orbit norm and exceptional weight](#orders) | Orbit norm and exceptional weight. |
| argument | [Power fibers and the nontrivial resultant test](#transfer) | Power fibers and the nontrivial resultant test. |
| argument | [Square-root range of orders](#small-orders) | Square-root range of orders. |
| argument | [Individual points under the discriminant bound](#point-count) | Individual points under the discriminant bound. |
| dependency | [Coefficient congruence](Yin_C_G0911_v1.md#digits) | Coefficient congruence. |
| dependency | [Power-difference and transfer identities](Yin_C_G0911_v7.md#difference) | Power-difference and transfer identities. |
| review | [Independent review](../audits/reviews/Yin_R_G1146_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-torsion-sample-supply)
