---
author: Yin
---

# Exact local growth of mixed resultants and its realization by Salem units

<a id="local-slope"></a>
## Counting the ordered residue pairs that contribute at each level

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), with conjugates \(\alpha_i\), all of whose positive powers preserve degree.
For primes \(p\) and integers \(a\ge1\) put
\[
 R_p(a)=\left|\prod_{i,j}(\alpha_i^{pa}-\alpha_j^a)\right|.
\]
This is the absolute mixed resultant for \(\alpha^a\).
It is a nonzero integer, and \(R_p(c)\mid R_p(a)\) whenever \(c\mid a\), by the [full powered-list identities](Yin_C_G0231_v1.md#mixed-power-resultant-identities).
Use valuations \(v_p(p)=1\).

Suppose first that \(p\) does not divide the discriminant of the minimal polynomial of \(\alpha\).
Its roots reduce to distinct elements \(x_i\) in the algebraic closure of \(\mathbb F_p\) and lift uniquely to the integer ring of a finite unramified splitting extension.
For \(b\ge1\) coprime to \(p\) put
\[
 m_c=\#\{i:x_i^b=c\},\qquad K_b=\sum_c m_c^2,\qquad \kappa_b=K_b/d .
\]
The equality \(x_i^{pb}=x_j^b\) holds for exactly \(K_b\) ordered pairs, since Frobenius permutes the \(x_i\).
For odd \(p\) and \(j\ge1\), and for \(p=2\) and \(j\ge2\), one has
\[
 v_p R_p(bp^j)-v_p R_p(bp^{j-1})=K_b.                                  \tag{1}
\]
For every \(p\) and \(j\ge0\) one also has \(v_pR_p(bp^j)\ge(j+1)K_b\).
Indeed, \(w=(\alpha_i^p/\alpha_j)^b\) is a unit.
If its residue differs from one, \(w^{p^j}-1\) has valuation zero for all \(j\).
Otherwise \(v_p(w-1)\ge1\).
For odd \(p\) binomial expansion of \(w^p-1\) increases the valuation by exactly one.
For \(p=2\) the first increment is \(v_2(w+1)\ge1\); every later increment equals one because \(w^2\equiv1\bmod4\).
This also identifies the first dyadic increment exactly by summing \(v_2(w+1)\) over the matching pairs.

The primitive orders can be separated.
Put \(A_t=\left|\prod_{i,j}\Phi_t(\alpha_i^p/\alpha_j)\right|\), which is a nonzero integer by Galois invariance and the unit hypothesis.
Then \(R_p(a)=\prod_{t\mid a}A_t\).
Write \(C_s=\#\{(i,j):\operatorname{ord}(x_i^p/x_j)=s\}\).
For \(s\) prime to \(p\) and the values of \(j\) in (1), one has \(v_p A_{s p^j}=C_s\).
In fact the difference in (1) equals \(\sum_{s\mid b}v_p A_{s p^j}\), whereas \(K_b=\sum_{s\mid b} C_s\), so divisor inversion gives the assertion.
This applies the [primitive cyclotomic depth calculation](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) to the ordered mixed ratios, with the multiplicities of every residue order retained.

<a id="collision-moment"></a>
## A power lower bound from a nontrivial collision density

For any interval \(I\) of \(N\ge1\) consecutive positive exponents,
\[
  \frac1N\sum_{a\in I}\min\{R_p(a)^{1/d},N\}
          \ \ge\ \frac{N^{\,1-1/\kappa_b}}{bp}-1.                       \tag{2}
\]
Indeed set \(j=\lceil(\log N)/(\kappa_b\log p)\rceil\).
Each exponent divisible by \(bp^j\) has \(R_p(a)^{1/d}\ge p^{(j+1)\kappa_b}\ge N\) by (1) and divisibility.
There are at least \(N/(bp^j)-1\) such exponents.
In particular fixed \(p,b\) and \(\kappa_b\ge1+\eta\), for fixed \(\eta>0\), give growth at least of order \(N^{\eta/(1+\eta)}\) on arbitrarily long intervals satisfying these assumptions.
The [unconditional truncated lower bound](Yin_C_G0911_v3.md#critical-window) on actual measure windows has logarithmic growth before inserting these collisions.

<a id="salem-template"></a>
## The finite valuations of one growing-degree sequence

Set \(f=X^3-X-1,\ g=1-X^2-X^3,\ T_n=X^nf-g,\ P_n=T_n/(X-1)\).
For \(n\equiv8\bmod60,\ n\ge8\), the [irreducible Salem polynomial](Yin_C_G0905_v2.md#family) \(P_n\) has degree \(d=n+2\) and unique exterior root \(\beta_n>1\), with \(\beta_n\to\theta\), the real root of \(f\).
Write \(R_{p,n}(a)\) for \(R_p(a)\) with this input, and \(d_0=10\) for the degree at \(n_0=8\).
The powers preserve degree because a collision of distinct powered conjugates could be transported to the unique conjugate of largest modulus.
For arbitrary finite sets \(\mathcal P,\mathcal L\) of primes and any integer \(H\ge1\), there is a positive multiple \(M\) of \(60\) such that, for every \(n=8+tM,\ t\ge1\),
\[
 v_\ell R_{p,n}(a)=v_\ell R_{p,8}(a)+
             \mathbf1_{\ell=p}(d-d_0)(1+v_p(a))
       \qquad(p\in\mathcal P,\ \ell\in\mathcal L,\ 1\le a\le H).         \tag{3}
\]
The sets of tested primes and the window of exponents are prescribed before choosing the progression.

<a id="residue-tests"></a>
## Isolating the exceptional residues

Fix \(\ell\in\mathcal L\) and work initially in \(\overline{\mathbb F}_\ell\).
Write \(h=g/f\).
The reductions of \(f,g\) are coprime at every prime, since \(g=-X(X+1)\) at every zero of \(f\), and \(f(0)=f(-1)=-1\).
Both polynomials have nonzero constant and leading coefficients in every characteristic.
Thus \(h\) has a nonempty finite pole set away from zero and infinity.
Every root \(x\) of \(\overline T_n\) is nonzero and satisfies \(x^n=h(x)\) with both numerator and denominator nonzero.

Require \(n\equiv8\bmod\ell\) and \(n\equiv8\bmod e\) for each \(e\le H\) prime to \(\ell\).
The residue \(1\) is never a root of \(\overline P_n\), since \(P_n(1)=7-n\).
Every multiple root of \(\overline T_n\) is a root of
\[
 W_8=8fg+X(f'g-fg'),
\]
as follows by differentiating \(X^nf/g\).
The coefficients of \(X^6,X^5\) in \(W_8\) are \(-8,-9\), so its reduction is nonzero in every characteristic.

If two residues \(x,y\) of roots of \(P_n\) satisfy \(x^{pa}=y^a\) for \(a\le H\), then \(y=\zeta x^p\) for a root of unity \(\zeta\) of order \(e\mid a\) prime to \(\ell\).
The root equations therefore imply
\[
                          h(\zeta x^p)=\zeta^8 h(x)^p.                    \tag{4}
\]
When \(\ell\ne p\), this rational equation is never an identity in \(x\).
The inverse image of the pole set of \(h\) under \(X\mapsto\zeta X^p\) has \(p\) times the cardinality of that set, because this map is separable away from zero and infinity.
The right side of (4) has the original pole set.
When \(\ell=p\), put \(z=x^p\), so (4) is \(h(\zeta z)=\zeta^8h(z)\).
For \(\zeta\ne1\) an identity would preserve the pole divisor with multiplicities and hence give \(f(\zeta X)=\zeta^3 f(X)\).
Its constant and linear coefficients force \(\zeta^3=1\) and \(\zeta=1\), respectively.
Thus (4) has only finitely many solutions in all these cases.
For \(\ell=p,\ \zeta=1\) it is the ordinary Frobenius matching.

For that matching use the integral polynomial
\[
         U_p(X)=\frac{g(X)^p f(X^p)-f(X)^p g(X^p)}{p}.
\]
The numerator is zero modulo \(p\), while the coefficient of \(X\) in \(U_p\) is \((-1)^{p-1}\).
In characteristic two use also the integral polynomial
\[
         V(X)=\frac{g(X)^2f(-X^2)-f(X)^2g(-X^2)}{2}.
\]
Its integral coefficients follow by reduction modulo two, and its linear coefficient is \(-1\).
These reductions therefore have finitely many roots.
The dyadic numerator is the one used in the [signed doubling calculation](Yin_C_G0905_v3.md#two-resultants).

Form a finite set of nonzero residues containing the roots of \(\overline T_8\) and of \(\overline W_8\), all the solutions \(x\) of the nonidentical equations (4) with \(f(x)f(\zeta x^p)\ne0\), and their partners \(y=\zeta x^p\).
If \(\ell\in\mathcal P\), also include the nonzero roots of \(\overline U_\ell\), and at \(\ell=2\) include those of \(\overline V\).
Require \(n-8\) to be divisible by the multiplicative order of every member of this finite set.
Any member of the set that is a root of \(\overline T_n\) is then already a root of \(\overline T_8\).
All these requirements for all tested \(\ell\) are simultaneous divisibility conditions on \(n-8\).

<a id="lifting-template"></a>
## Preserving the reference roots to finite precision

Choose \(\ell^s>11\) dividing \(n-8\), increasing the eventual progression modulus as necessary.
At each residue of a root of \(T_8\), the polynomial \(X^{n-8}-1\) then vanishes to order at least \(\ell^s\) modulo \(\ell\).
Since \(T_n-T_8=X^8 f(X)(X^{n-8}-1)\), the multiplicity at this residue in \(\overline T_n\) equals its multiplicity in \(\overline T_8\), which is at most \(11\).
Every other residue root is simple by the test with \(W_8\).
The residue \(1\) corresponds to the simple removed root of \(T_n\) and \(T_8\).

In a finite extension \(K\) of \(\mathbb Q_\ell\) containing the roots \(\xi_i\) of \(P_8\), these roots are units and \(T'_8(\xi_i)\ne0\).
Choose a precision exceeding the valuations of all differences \(\xi_i-\xi_j\) for distinct roots and all mixed differences \(\xi_i^{pa}-\xi_j^a\) for the finite tested \(p,a\).
The latter are nonzero by the [mixed-power noncollision](Yin_C_G0231_v1.md#mixed-power-resultant-identities).
For arbitrarily large \(k\), impose both \(\ell^k\mid n-8\) and divisibility of \(n-8\) by the orders of the \(\xi_i\) in the finite group \((\mathcal O_K/\ell^k\mathcal O_K)^\times\).
This makes \(T_n(\xi_i)\equiv0\bmod\ell^k\) and \(T'_n(\xi_i)\equiv T'_8(\xi_i)\bmod\ell^k\).
For \(k\) sufficiently large, Hensel's lemma gives one root of \(T_n\) in \(K\) closer to \(\xi_i\) than the chosen precision, since \(v_\ell(T_n(\xi_i))>2v_\ell(T'_n(\xi_i))\) and the root can be taken at distance of valuation at least \(k-v_\ell(T'_n(\xi_i))\).
The \(d_0\) resulting distinct roots belong to \(P_n\).
By preservation of residue multiplicities they account for every root above the residues of \(P_8\), even when \(\overline P_8\) has a multiple root.
They contribute exactly \(v_\ell R_{p,8}(a)\) from pairs within this sublist.
Each of the other \(d-d_0\) roots is the unique lift of a simple residue root and lies in an unramified extension.

When \(\ell\ne p\), every matching pair of residues belongs to the reference sublist by (4).
When \(\ell=p\), the same assertion holds for a matching with \(\zeta\ne1\).
An ordinary Frobenius matching preserves the reference residue set and its complement because \(\overline P_8\) is defined over \(\mathbb F_p\).
For each nonreference root \(\alpha_i\), the unique residue match \(x_j=x_i^p\) belongs to a unique nonreference root \(\alpha_j\).
In the unramified splitting field of these simple roots, let \(w=\alpha_i^p/\alpha_j\).
All other roots have different residue from \(\alpha_i^p\), so \(v_p(w-1)=v_p(P_n(\alpha_i^p))\).
At the root \(\alpha_i\) the exact identity
\[
 P_n(\alpha_i^p)=\frac{p\,U_p(\alpha_i)}{(\alpha_i^p-1)f(\alpha_i)^p}
\]
has unit denominator and \(U_p(\alpha_i)\) is a unit by the exceptional-residue test.
Thus \(v_p(w-1)=1\).
When \(p=2\), using that \(n\) is even gives
\[
 P_n(-\alpha_i^2)=\frac{2 V(\alpha_i)}{(-\alpha_i^2-1)f(\alpha_i)^2}.
\]
Its denominator and \(V(\alpha_i)\) are units.
The same unique residue match then gives \(v_2(w+1)=1\).
The binomial calculation used for (1), together with \(v_p(w^c-1)=v_p(w-1)\) for \(p\nmid c\), gives \(v_p(w^a-1)=1+v_p(a)\) for every \(a\).
Each of the \(d-d_0\) simple nonreference roots therefore contributes exactly the second term of (3) per root, with all other pairs contributing zero valuation.
Taking a common multiple of the finitely many required moduli, including \(60\), completes the proof.

<a id="finite-place-limit"></a>
## What the finite observations see

At fixed \(H,\mathcal P,\mathcal L\) the normalized additive error in (3) from the function \(\mathbf1_{\ell=p}(1+v_p(a))\) tends uniformly to zero as \(d\to\infty\) along the progression.
A diagonal choice permits \(H\) and both prime sets to grow while that supremum still tends to zero.
For a fixed \(p\) and \(a\le H\) the error can equally be made \(o(1)\) uniformly before exponentiating with base \(p\), so the local factor \(p^{v_pR_{p,n}(a)/d}\) differs from \(p^{1+v_p(a)}\) by a uniform relative \(o(1)\) on any such diagonal with that prime.
The same relative estimate persists after truncating at any cap at least one and averaging.
The growing-degree examples are nontorsion and have positive measures tending to \(\log\theta\).
Their long prescribed exponent intervals are therefore distinct from the long fixed-measure windows required in the [gap equivalence](Yin_C_G0911_v3.md#critical-gap).
Formula (3) controls any specified finite list of valuations; the absolute mixed norms can also receive contributions at untested primes.

## Assessment history

### Decision local-growth-on-salem-progressions

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:33 |
| status | proved |
| reason | The local lifting calculation and the simultaneous finite-place realization have been checked on the full lists, including the first dyadic step. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Growth per matched residue pair](#local-slope) | Growth per matched residue pair. |
| argument | [Truncated interval mean](#collision-moment) | Truncated interval mean. |
| argument | [Finite-place realization](#salem-template) | Finite-place realization. |
| argument | [Exceptional residue classes](#residue-tests) | Exceptional residue classes. |
| argument | [Exact valuations](#lifting-template) | Exact valuations. |
| argument | [Limits of finite local data](#finite-place-limit) | Limits of finite local data. |
| dependency | [Integral mixed products](Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Integral mixed products. |
| dependency | [Local cyclotomic layers](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Local cyclotomic layers. |
| dependency | [Irreducible Salem progression](Yin_C_G0905_v2.md#family) | Irreducible Salem progression. |
| dependency | [Power-window mean](Yin_C_G0911_v3.md#critical-window) | Power-window mean. |
| review | [Independent review](../audits/reviews/Yin_R_G1134_v1.md#local-finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-local-growth-on-salem-progressions)
