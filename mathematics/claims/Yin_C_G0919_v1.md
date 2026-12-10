---
author: Yin
---

# Finite contributions to heights of polynomial quotients at roots of unity

<a id="finite-quotient"></a>
## The common ideal as a quotient of the resultant ring

Let \(F,G\in\mathbb Z[X]\) be monic and relatively prime in \(\mathbb Q[X]\), and put \(R=|\operatorname{Res}(F,G)|\).
For \(q\ge1\) let \(\zeta_q\) be a primitive \(q\)-th root, \(K_q=\mathbb Q(\zeta_q)\), and write
\[
 \mathfrak a_q=(F(\zeta_q),G(\zeta_q))\subset\mathbb Z[\zeta_q],
 \qquad N_q=\big|\mathbb Z[\zeta_q]/\mathfrak a_q\big|,
 \qquad \lambda_q=\frac{\log N_q}{\varphi(q)}.
\]
The common ideal is nonzero since the two polynomials have no common complex root.
For the unit ideal we use \(N_q=1\).
If either polynomial is the monic constant \(1\), then \(R=N_q=1\) for all \(q\), with the same convention when both are \(1\).
All statements below allow either polynomial to have a zero root.

Set \(M=\mathbb Z[X]/(F,G)\) and let \(x\) be the image of \(X\).
Multiplication by \(G\) on the free group \(\mathbb Z[X]/(F)\) has determinant \(\operatorname{Res}(F,G)\) and cokernel \(M\), so \(|M|=R\).
Since \(\mathbb Z[\zeta_q]\) is the ring of integers of \(K_q\) and is presented by \(\Phi_q(X)\), evaluation induces
\[
       \mathbb Z[\zeta_q]/\mathfrak a_q \simeq M/\Phi_q(x)M,
       \qquad N_q\mid R.                                             \tag{1}
\]
The absolute logarithmic projective height and the archimedean mean are related by
\[
 h_q=h([F(\zeta_q):G(\zeta_q)])=\mathcal A_q-\lambda_q,\qquad
 \mathcal A_q=\frac1{\varphi(q)}
  \sum_{\operatorname{ord}\xi=q}\log\max(|F(\xi)|,|G(\xi)|).          \tag{2}
\]
Indeed the finite terms for these integral coordinates sum to
\(-\sum_{\mathfrak p}\min(v_{\mathfrak p}(F(\zeta_q)),v_{\mathfrak p}(G(\zeta_q)))\log N\mathfrak p/\varphi(q)\), with \(v_{\mathfrak p}(0)=+\infty\).
Thus (2) also holds with one coordinate zero, when \(h_q=0\).
When both coordinates are nonzero, it gives the ordinary quotient height used in the [relative-height bound](Yin_C_G0911_v10.md#relative).

<a id="interval"></a>
## The total loss on an interval of orders

For any finite set \(S\) of positive integers in which no ratio of two distinct members is a positive integral power of a prime,
\[
               \prod_{q\in S} N_q\mid R,\qquad
               \sum_{q\in S}\varphi(q)\lambda_q\le\log R.              \tag{3}
\]
In fact the [cyclotomic resultant formula](../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing) gives
\(|\operatorname{Res}(\Phi_q,\Phi_{q'})|=1\) for distinct \(q,q'\in S\).
The corresponding ideals are pairwise comaximal in \(\mathbb Z[X]\), hence also in \(M\).
The Chinese remainder surjection from \(M\) onto the product of the quotients in (1) proves divisibility.
In particular (3) applies to every subset of \((Y,2Y]\), \(Y>0\), since the ratio of two of its members is strictly less than \(2\) when placed in decreasing order.
For every \(\eta>0\) the orders in this interval with \(\lambda_q\ge\eta\) have total totient weight at most \(\log R/\eta\).

For example, suppose \(G-F\ne0\) and \(G-F\in p^t\mathbb Z[X]\) at a prime \(p\), with \(t\ge1\).
At every order with \(\Phi_q\nmid G-F\), the nonzero algebraic integer \((G-F)(\zeta_q)/p^t\) has absolute norm at least one.
Using \(2\max(|F|,|G|)\ge |G-F|\) in each complex embedding gives \(\mathcal A_q\ge t\log p-\log2\).
If \(B<t\log p-\log2\), (2) and (3) give
\[
 \sum_{\substack{Y<q\le2Y\\ h_q\le B}}\varphi(q)
 \le \deg(G-F)+\frac{\log R}{t\log p-\log2-B}.                       \tag{4}
\]
The first term counts possible orders of equality by divisibility by distinct \(\Phi_q\).
The second charges the remaining orders to the finite part, including those divisible by \(p\).
For \(F=P_{[ap^i]},\,G=P_{[ap^l]}\) with \(i<l\), the [coefficient congruence](Yin_C_G0911_v1.md#digits) gives \(t=v_p(a)+i+1\).
The coprimality required in (4) holds for the degree-preserving irreducible minima in the [quotient-height test](Yin_C_G0911_v10.md#interval-test), since their positive Mahler measures are distinct.
On other powered lists one must check coprimality.
Inequality (4) measures how much a fixed pair's resultant can contribute when testing for many small heights on a prescribed interval.

<a id="summable"></a>
## Summation over all orders and sharp constants

The normalized losses are summable, with
\[
 \sum_{q\ge1}\lambda_q\le
 \sum_{p\mid R}\left(1+\frac{p}{(p-1)^2}\right)v_p(R)\log p
 \le 3\log R .                                                        \tag{5}
\]
To prove this, fix a prime \(p\mid R\), and let \(M_p\) be the \(p\)-primary factor of the finite ring \(M\).
Its additive order is \(p^{v_p(R)}\), and the other primary factors have order prime to \(p\).
For \(m\ge1\) prime to \(p\) and \(e\ge0\), reduction gives
\(\overline{\Phi}_{mp^e}=\overline{\Phi}_m^{\,\varphi(p^e)}\).
For \(e\ge1\) this follows by reducing \(\Phi_m(X^{p^e})/\Phi_m(X^{p^{e-1}})\), and \(e=0\) is immediate.
The different \(\overline{\Phi}_m\) have disjoint roots since their roots have exact prime-to-\(p\) order \(m\).
At each fixed \(e\), the resulting ideals in \(M_p\) for distinct \(m\) are pairwise comaximal because their sum contains an element congruent to \(1\) modulo the nilpotent ideal \(pM_p\).
Applying the Chinese remainder theorem to each finite set of \(m\)'s gives
\[
                   \sum_{(m,p)=1}v_p(N_{mp^e})\le v_p(R).
\]
In the contribution to (5) the denominators are \(\varphi(m)\varphi(p^e)\).
Use \(\varphi(m)\ge1\), then sum \(1/\varphi(p^e)\) for \(e\ge0\) to obtain \(1+p/(p-1)^2\).
The prime \(2\) gives the maximum \(3\).
It follows that over all positive integers at most \(3\log R/\eta\) orders have \(\mathcal A_q-h_q\ge\eta\) for a given \(\eta>0\).

Each prime coefficient in (5) is attained.
Take \(F=X-1\), \(G=X-1+p\), so \(M=\mathbb F_p\) with \(x=1\) and \(R=p\).
Equation (1) gives \(N_q=p\) precisely for \(q=p^e\), \(e\ge0\), and \(N_q=1\) otherwise, by the reduction formula and the order of \(1\).
The sum is therefore exactly \((1+p/(p-1)^2)\log p\).
At \(p=2\) it attains the uniform constant \(3\).

<a id="tails"></a>
## Exact support and eventual norm on each prime-power sequence

For a prime \(p\) let \(H_p=\gcd(\overline F,\overline G)\) be monic in \(\mathbb F_p[X]\).
For \((m,p)=1\) and \(\operatorname{ord}\omega=m\) in \(\overline{\mathbb F}_p^\times\), let \(h_\omega\) be the multiplicity of \(\omega\) in \(H_p\), allowing zero.
Set \(s_{p,m}=\sum_{\operatorname{ord}\omega=m}h_\omega\) and \(b_{p,m}=\max_{\operatorname{ord}\omega=m}h_\omega\).
Then
\[
 \begin{aligned}
 p\mid N_{mp^e} &\ \Longleftrightarrow\ s_{p,m}>0 &&(e\ge0),\\
 v_p(N_{mp^e}) &=s_{p,m} &&(e\ge1,\ \varphi(p^e)>b_{p,m}).
 \end{aligned}                                                       \tag{6}
\]
Indeed \(p\mid N_q\) exactly when the quotient in (1) tensored with \(\mathbb F_p\) is nonzero, equivalently when \(\overline F,\overline G,\overline\Phi_q\) have a common root.
The reduction of \(\Phi_{mp^e}\) above proves the support statement.
In particular common roots at zero modulo \(p\) contribute to no order.

To prove the valuation statement, group the residues of order \(m\) into Frobenius orbits.
An orbit of length \(f\) gives one unramified local factor \(U/\mathbb Q_p\) of degree \(f\) in \(\mathbb Q(\zeta_m)\), by the separable factorization of \(\overline\Phi_m\) and Hensel lifting.
Choose a representative \(\omega\), its unique \(m\)-th root of unity lift \(w\in U\), and a primitive \(p^e\)-th root \(\xi\).
The corresponding completion for order \(mp^e\) is \(U(\xi)\), in which a primitive \(mp^e\)-th root is \(w\xi\).
Indeed \((m,p)=1\) separates the two root-of-unity factors by integer powers, and \(\Phi_{p^e}(1+Y)\) is Eisenstein over \(U\) since it reduces to \(Y^{\varphi(p^e)}\) with constant coefficient \(p\).
Thus there is one prime for this orbit in the compositum, its residue degree is \(f\), and \(\pi=\xi-1\) is a uniformizer with \(v_\pi(p)=E=\varphi(p^e)\).

For \(D=F,G\) expand \(D(w(1+Y))=\sum_i A_iY^i\) over the integers of \(U\).
If \(\omega\) has multiplicity \(t\) in \(\overline D\), then all coefficients of index below \(t\) are divisible by \(p\), and \(A_t\) is a unit since \(\omega\ne0\).
Put \(h=h_\omega\), the smaller of the two multiplicities.
If \(h<E\), terms of index below \(h\) have valuation at least \(E\) at \(Y=\pi\), and terms of index above \(h\) have valuation greater than \(h\).
For one of \(F,G\) the term at \(h\) has valuation exactly \(h\), while for both its valuation is at least \(h\).
It follows that the common ideal has local valuation exactly \(h\), even if one polynomial vanishes at \(w\xi\).
Each orbit contributes \(fh\) to the norm exponent, proving (6).

In particular the unnormalized losses for a fixed pair have the asymptotic
\[
 \sum_{q\le Y}\log N_q
   =\left(\sum_{p\mid R}\big(\deg H_p-\operatorname{mult}_0 H_p\big)\right)
       \log Y+O_{F,G}(1)\qquad(Y\longrightarrow\infty).               \tag{7}
\]
Only finitely many \(p,m\) have \(s_{p,m}>0\), by (1) and the finite number of nonzero roots of each \(H_p\).
For each such pair the number of terms \(mp^e\le Y\) is \((\log Y)/\log p+O_{p,m}(1)\), and all but finitely many terms contribute \(s_{p,m}\log p\) to the \(p\)-part by (6).
Summing \(s_{p,m}\) over \(m\) counts every nonzero root of \(H_p\) with multiplicity.
The constant in (7) depends on the polynomial pair, while (3) and (5) give finite bounds in terms of its resultant alone.

## Assessment history

### Decision common-ideal-loss

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:05 |
| status | proved |
| reason | Independent review verifies the quotient-ring computation, interval divisibility, sharp global loss and exact eventual valuation at every prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common ideals and local heights](#finite-quotient) | Common ideals and local heights. |
| argument | [Products of ideals on sets of orders](#interval) | Products of ideals on sets of orders. |
| argument | [Summable normalized losses with sharp constants](#summable) | Summable normalized losses with sharp constants. |
| argument | [Exact prime-power valuations and total growth](#tails) | Exact prime-power valuations and total growth. |
| dependency | [Coefficient congruence used in the application](Yin_C_G0911_v1.md#digits) | Coefficient congruence used in the application. |
| dependency | [Relative heights for the powered pair](Yin_C_G0911_v10.md#relative) | Relative heights for the powered pair. |
| dependency | [Scope of the prescribed-interval test](Yin_C_G0911_v10.md#interval-test) | Scope of the prescribed-interval test. |
| review | [Independent review](../audits/reviews/Yin_R_G1150_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-common-ideal-loss)
