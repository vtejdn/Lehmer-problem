---
author: Yin
---

# A finite linear dual for cyclotomic completion and the cost of integer multiplicities

<a id="dual"></a>
## A conductor cutoff independent of the prescribed coefficients

Let \(P\in\mathbb Z[X]\) be monic with constant term \(\pm1\), fix \(k\ge1\), and let \(D_P(k)\) be the [least degree of a cyclotomic completion](Yin_C_G0923_v1.md#completion).
Take the integers \(b_j\) determined by \(1/P^*(z)\equiv\prod_{j\le k}(1-z^j)^{b_j}\pmod {z^{k+1}}\).
For each \(m\ge1\) put
\[
 a_{jm}={\bf1}_{j\mid m}\,\mu_{\rm M}(m/j),\qquad
 s_m=\sum_{j\le k}|a_{jm}|,\qquad
 \mathcal M_k=\{1\le m\le30k^2:\varphi(m)\le k s_m\},
\]
where \(a_{jm}=0\) if \(j\nmid m\).
The exact degree is the minimum of \(\sum_{m\in\mathcal M_k}\varphi(m)x_m\) over nonnegative integers \(x_m\) with \(\sum_m a_{jm}x_m=b_j\) for \(1\le j\le k\).
Allowing nonnegative real \(x_m\) gives a minimum \(L_P(k)\) with the finite dual
\[
 L_P(k)=\max_{\lambda\in\mathbb R^k}
    \left\{\sum_{j\le k}\lambda_j b_j:
        \sum_{j\le k}\lambda_j a_{jm}\le\varphi(m)
        \ \text{for every }m\in\mathcal M_k\right\}.                    \tag{1}
\]
The largest necessary conductor is \(O_\epsilon(k^{1+\epsilon})\) for every \(\epsilon>0\).

The reversal of \(\Phi_m\) has truncated Euler exponents \(a_{jm}\) by Möbius inversion, including the constant-one reversal \(1-z\) for \(m=1\).
Each unit vector in either sign is realized by a cyclotomic product of degree at most \(k\): use \(1-z^j\) for the positive sign and \((1-z^{j(\lfloor k/j\rfloor+1)})/(1-z^j)\) for the negative sign, in constant-one reversal convention.
Thus a column \(a_m\) can be replaced by a nonnegative integral sum of columns at cost at most \(ks_m\).
Orders in these replacement products are at most \(2k\).
If \(\varphi(m)>ks_m\), a replacement strictly reduces the positive integer *unit cost*, even if only a fractional copy of that column is being replaced.
Any replacement columns still violating the criterion can in turn be replaced, with strict descent of unit costs on every branch.
Zero columns can be discarded.
This proves that it suffices to retain precisely the displayed cost filter, for integer and real multiplicities.

At most \(2^{\omega(m)}\) divisors give nonzero Möbius coefficients, where \(\omega(m)\) counts distinct prime factors.
At a prime power \(p^a\Vert m\) the local ratio \(\varphi(p^a)/(2\sqrt{p^a})\) increases with \(a\) and is at least one for \(p\ge7\).
The minimum factors at \(p=2,3,5\) have product \(1/\sqrt{30}\).
It follows that \(\varphi(m)/2^{\omega(m)}\ge\sqrt{m/30}\), proving the explicit cutoff.
Also \(\varphi(m)\ge m/2^{\omega(m)}\), so every retained \(m\) satisfies \(m\le k\,4^{\omega(m)}\).
For every \(\eta>0\), \(4^{\omega(m)}\le C_\eta m^\eta\), by paying a fixed constant for primes below \(4^{1/\eta}\).
Choosing \(\eta<1\) sufficiently small gives the claimed near-linear cutoff.
The signed coordinate products ensure feasibility for the integral target, and the positive costs give compact objective sublevel sets in the finite primal.
Finite-dimensional linear programming duality now proves (1).

<a id="rounding"></a>
## Additive rounding error and the exterior powers

Uniformly in \(P\) one has
\[
 0\le D_P(k)-L_P(k)\le k^2\max_{m\in\mathcal M_k}s_m
      \le k^3,\qquad D_P(k)-L_P(k)\ll_\epsilon k^{2+\epsilon}.           \tag{2}
\]
A minimizing basic solution has at most \(k\) positive multiplicities.
Round each down to an integer.
The remaining target is an integer vector whose coordinate sum of absolute values is at most \(k\max_{\mathcal M_k}s_m\), since it is the sum of at most \(k\) fractional multiples of columns.
Correct it using the signed coordinate products at cost at most \(k\) per unit, proving the first inequality.
The bounds \(s_m\le k\) and \(s_m\le 2^{\omega(m)}\ll_\eta m^\eta\), together with the conductor cutoff, prove both upper estimates.

For the [exterior-power polynomials and Euclidean degree statistic](Yin_C_G0923_v1.md#exterior), let \(B_P^{\rm lin}(k)\) denote the same statistic with each \(D_{Q_j}(k)\) replaced by \(L_{Q_j}(k)\).
For \(d=\deg P\ge2\), the Euclidean triangle inequality gives
\[
       0\le B_P(k)-B_P^{\rm lin}(k)\le
               \sqrt{d-1}\,k^2\max_{\mathcal M_k}s_m.
\]
Since both statistics are at least \(\sqrt2\), their logarithms divided by \(k\) differ by \(o(1)\) along any sequence with \(k\to\infty\) and \(\log d=o(k)\).
Thus the exponential behavior at these depths can be tested by linear dual witnesses, with no dependence of their finite constraint lists on the coefficients.

<a id="example"></a>
## An exact nonintegral minimum at depth five

Take the reciprocal polynomial
\[
 P_0=X^{12}-2X^{11}+X^{10}+X^9-X^8+X^6-X^4+X^3+X^2-2X+1 .
\]
Its target at \(k=5\) is \(b=(-2,0,1,1,1)\), since through this depth its reversal agrees with \((1-z)^2/((1-z^3)(1-z^4)(1-z^5))\).
One copy of each of \(\Phi_1,\Phi_2,\Phi_3,\Phi_4,\Phi_5\) is an integral solution of cost ten.
The fractional solution with one copy of \(\Phi_4\) and a half copy of each of \(\Phi_2,\Phi_3,\Phi_5,\Phi_{30}\) has cost \(19/2\).
Both equalities of target vectors follow by summing the columns above.
The dual vector \(\lambda=(1,3,5,7,9)/2\) has value \(19/2\).
For \(\varphi(m)\ge13\) its constraint follows from \(2|\lambda\cdot a_m|\le25\).
The remaining exact checks, with \(n=m\) in the table, are

| \(n\) | \(2\lambda\cdot a_n\), in the same order |
| --- | --- |
| \(1,2,3,4,5,6,7,8,9\) | \(1,2,4,4,8,-7,-1,-7,-5\) |
| \(10,11,12,13,14,15,16,18,20\) | \(-11,-1,-4,-1,-2,-13,0,5,-4\) |
| \(21,22,24,26,28,30,36,42\) | \(-4,-2,7,-2,-4,16,0,7\) |

These lists can be obtained by taking \(1\le n\le288\), retaining those with \(\varphi(n)=n\prod_{p\mid n}(1-1/p)\le12\), then summing \((2j-1)\mu_{\rm M}(n/j)\) for \(j\mid n,\ j\le5\).
The bound \(\varphi(n)^2\ge n/2\) exhausts the remaining candidates at 288.
Each entry is at most \(2\varphi(n)\).
Integrality of the objective therefore gives \(L_{P_0}(5)=19/2\) and \(D_{P_0}(5)=10\).

The displayed seed is irreducible and noncyclotomic.
For its reduction \(f\) modulo two, successive squaring gives \(X^{2^{12}}\equiv X\pmod f\).
At the two proper exponents \(4,6\) corresponding to prime divisors of 12, the remainders of \(X^{2^i}-X\) are respectively \(X^{10}+X^9+X^4+X^3+X^2\) and \(X^{11}+X^9+X^8+X^7+X^5+X^3+X^2\).
Each has gcd one with \(f\) by Euclidean division.
This proves irreducibility over \(\mathbb F_2\) by the finite-field degree test, and hence over \(\mathbb Q\).
Its first power sum is two, whereas the first power sum of a cyclotomic polynomial is a Möbius value.

<a id="blocks"></a>
## Simultaneous independent constraints on prime multiples

Let \(\mathcal P=\{p\text{ prime}: k/6<p\le k/5\}\) for integers \(k\to\infty\) and put \(S_k(X)=\prod_{p\in\mathcal P}P_0(X^p)\).
These are actual monic reciprocal integer unit polynomials.
Writing \(A_k=\sum_{p\in\mathcal P}p\) and \(u_k=|\mathcal P|\), one has
\[
 \begin{split}
    10(A_k-u_k)&\le D_{S_k}(k)\le10A_k,\\
    (19/2)(A_k-u_k)&\le L_{S_k}(k)\le (19/2)A_k                         \tag{3}
 \end{split}
\]
for all sufficiently large \(k\).
Consequently \(D_{S_k}(k)/L_{S_k}(k)\to20/19\) and
\[
       D_{S_k}(k)-L_{S_k}(k)
          =\tfrac12 A_k+O(u_k)\ \sim\ \frac{11}{3600}\frac{k^2}{\log k}.
\]
Together with (2), this determines the worst-case power of \(k\) in the additive error.

For a fixed \(p\in\mathcal P\) the five coordinates \(p,2p,\ldots,5p\) have values \(b_1,\ldots,b_5\), and no further multiple of \(p\) is in range.
Different primes give disjoint coordinates as their pairwise products exceed \(k\).
These assertions follow by substitution in the constant-one Euler product.
In a feasible solution restrict the equations to these five coordinates.
Only conductors \(p\ell\) can contribute there, and \(a_{pj,p\ell}=a_{j,\ell}\).
Thus \(x_{p\ell}\) yields a feasible depth-five solution, of the same type of multiplicities.
The degree \(\varphi(p\ell)\) is at least \((p-1)\varphi(\ell)\), including \(p\mid\ell\).
An optimal solution uses only \(\mathcal M_k\), whose largest element is \(O(k^{3/2})\) and eventually smaller than every product of two distinct block primes.
Therefore the projected costs for the different primes use disjoint columns, giving the lower bounds in (3).
For the upper bounds substitute \(X^p\) for \(X\) in every cyclotomic polynomial of the depth-five solutions.
Such a substitution has only roots of unity and is a monic integral cyclotomic product of exactly \(p\) times the original degree.
Taking its full factorization with the original multiplicity, integral or fractional, embeds the five coordinates at multiples of \(p\), with no other contribution through \(k\).
Adding these feasible solutions proves (3).
The [prime number theorem](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one and partial summation give \(A_k\sim \tfrac12(5^{-2}-6^{-2})k^2/\log k\) and \(u_k=O(k/\log k)\).

There are also irreducible examples with an unbounded additive error.
For one sufficiently large prime \(p\) take \(P_0(X^p)\) alone and depth \(5p\).
The same projection and substitution give integer and fractional optima between \(10(p-1),10p\) and between \((19/2)(p-1),(19/2)p\), respectively.
For a root \(\alpha\) of \(P_0\) put \(K=\mathbb Q(\alpha)\).
If \(X^p-\alpha\) is reducible over \(K\), a root \(\beta\) of a factor of degree \(1\le s<p\) gives \(N_{K(\beta)/K}(\beta)^p=\alpha^s\).
Bézout's identity for \(s,p\) makes \(\alpha\) a \(p\)-th power in \(K\).
This can occur for only finitely many primes, since such roots in \(K\) have bounded degree, tend to zero in absolute logarithmic height and are nontorsion.
Indeed their bounded heights and degrees bound their integral minimum polynomial coefficients by the root formula, giving a finite list.
Thus \([K(\beta):\mathbb Q]=12p\) for all sufficiently large primes, and \(P_0(X^p)\) is irreducible.
These dilations have genuine power collisions and fixed positive Mahler measure.
The simultaneous example in (3) is a product and its cost estimates require no irreducibility assumption.

## Assessment history

### Decision finite-completion-dual

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:51 |
| status | proved |
| reason | Finite conductor reduction gives exact primal and dual linear programs. Rounding and separated prime blocks determine the worst power of the depth in the additive discrepancy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite conductor set and linear dual](#dual) | Finite conductor set and linear dual. |
| argument | [Uniform error of rounding multiplicities](#rounding) | Uniform error of rounding multiplicities. |
| argument | [An exact fractional and integral optimum](#example) | An exact fractional and integral optimum. |
| argument | [Independent prime blocks and their discrepancy](#blocks) | Independent prime blocks and their discrepancy. |
| dependency | [Integral completion conventions](Yin_C_G0923_v1.md#completion) | Integral completion conventions. |
| dependency | [Exterior-power degree statistic](Yin_C_G0923_v1.md#exterior) | Exterior-power degree statistic. |
| dependency | [Prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Prime number theorem at modulus one. |
| review | [Independent verification of the dual and rounding examples](../audits/reviews/Yin_R_G1201_v1.md#finding) | Independent verification of the dual and rounding examples. |

## Current assessment

[Selected decision](#decision-finite-completion-dual)
