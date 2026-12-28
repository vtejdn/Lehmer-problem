---
author: Yin
---

# Denominators, cyclotomic obstructions and rational powers of a record

<a id="cost"></a>
## Removing the denominator

On 28 December 2026 UTC I investigated [the rational power question](../strategies/Yin_S_G0044.md#powers) in working draft D94 as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I show that a denominator cannot change the existence of a uniform bound for squares.
A separate obstruction at roots of unity applies to every exponent, even at zero measure.
It also gives a test on reductions of the original polynomial at any prime by using orders prime to the characteristic.

Write \(R=\mathbb Z[z,z^{-1}]\) and take \(A,B,P\in R\setminus\{0\}\) and an integer \(k\ge2\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\), probability arclength \(d\omega\), natural logarithms and \(\log^+x=\max(0,\log x)\) for positive \(x\).
Put
\[
  \mu=m(P),\qquad
  J_k=k\,m(B)+\int_{\mathbb T}\log^+\frac{|A/B|^k}{|P|}\,d\omega,
  \qquad H=\mu+J_k ,
\]
omitting finite zero sets.
Write \(\ell(F)\) for the sum of absolute coefficients of a Laurent polynomial.
As in the [denominator estimate](Yin_C_G0147_v289.md#denominators), we have exactly
\[
  H=\int_{\mathbb T}\log\max(|A|^k,|P B^k|)\,d\omega .
\]
In particular \(H\ge\max(km(A),\mu+km(B))\).
Multiplying the two polynomials \(A^k,P B^k\) by the same monomial clears negative powers without changing the displayed integral or their quotient.
The [short quotient bound](Yin_C_G0147_v203.md#estimate) gives nonzero integer polynomials \(U,V\) satisfying
\[
       \frac{A^k}{P B^k}=\frac UV,\qquad
       \ell(U),\ell(V)\le \exp\exp(C(1+H))                         \tag{1}
\]
for an absolute \(C\).
Neither coprimality nor a restriction on the degree is needed.

Suppose \(P\) is squarefree in \(R\).
Then
\[
              U V^{k-1}=P^{k-1}D^k,\qquad D=\frac{AV}{PB}\in R.    \tag{2}
\]
Indeed the identity holds in the fraction field by (1).
If a prime element occurred with negative valuation in \(D\), the valuation on the right would be at most \(k-1-k=-1\).
This is impossible by unique factorization, using [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) and inverting \(z\).
In particular
\[
         \ell(P^{k-1}D^k)\le\exp\!\left(k\exp(C(1+H))\right).
\]
Conversely, for any nonzero \(D\in R\), take \(A'=P D,\ B'=1\).
The quotient is \(P^{k-1}D^k\), so
\[
       J_k(A',B',P)\le\log\ell(P^{k-1}D^k).
\]
Indeed the stronger pointwise inequality \(|A'|^k\le\ell(P^{k-1}D^k)|P|\) holds everywhere on the circle.

For squarefree inputs of bounded measure and fixed \(k\), uniformly bounded cost is thus equivalent to the existence of multiples \(P^{k-1}D^k\) of uniformly bounded length.
In particular for \(k=2\) it suffices to seek \(P D^2\), and one may insist that the new numerator be divisible by \(P\).
The exponential loss in the bound for the new cost does not preserve every rate of growth.
For example \(J_2=o(\log\log(1/\mu))\) as \(\mu\downarrow0\) gives only \(\log\ell(PD^2)\le(\log(1/\mu))^{o(1)}\) by this argument.

<a id="orders"></a>
## A support bound from two different sets of orders

Let \(K\) be an algebraically closed field, let \(N>1\) be squarefree with \(r\) distinct prime factors and smallest prime factor \(q\), and assume that the characteristic of \(K\) does not divide \(N\).
Write \(\Omega_n\) for the primitive \(n\)-th roots of unity in \(K\), with \(\Omega_1=\{1\}\).
Take \(a\in K^\times\) and nonzero Laurent polynomials \(U,V\) over \(K\).
Let \(E_U,E_V\) be their supports, and \(E_U+E_V\) the set of all sums of one exponent from each.

Suppose the pairs
\[
                   (\operatorname{ord}_{a\xi}U,\operatorname{ord}_{a\xi}V)
\]
occurring for \(\xi\in\Omega_N\) are disjoint from the pairs occurring for \(\xi\in\bigcup_{p\mid N}\Omega_{N/p}\), where \(p\) ranges over primes.
Then
\[
                         |E_U+E_V|\ge\min(q,2^r).                 \tag{3}
\]
In particular a single polynomial whose orders on the two sets are disjoint has at least this many terms, by setting \(V=1\).

To prove (3), suppose \(|E_U+E_V|<q\).
Shift \(U,V\) by monomials separately so that both are polynomials, without changing any indicated order or the cardinality of the sumset.
For nonnegative \(i,j\) define
\[
  W_{ij}(x)=[s^i t^j]\, U(ax(1+s))\,V(ax(1+t)).
\]
Every such polynomial has support contained in \(E_U+E_V\), using the shifted supports.
At a nonzero \(x=\xi\), the first nonzero powers of \(s\) and \(t\) in the two factors are precisely the two indicated orders.
This works also in positive characteristic because we take coefficients directly.

For each \(n>1\) dividing \(N\), if \(W_{ij}\) vanishes on \(\Omega_n\), then
\[
                             W_{ij}\equiv0\pmod{x^n-1}.           \tag{4}
\]
Indeed \(x^n-1\) has simple roots and its [cyclotomic factorization](../audits/literature/Bel17/Yin_U001.md#bel17-u001) gives exactly \(\Omega_n\) as the roots of \(\Phi_n\), by induction on the divisors.
The remainder of \(W_{ij}\) modulo \(x^n-1\) is divisible by \(\Phi_n\), has degree less than \(n\) and has fewer than \(q\) terms.
It vanishes by the [minimum support bound over arbitrary fields](Yin_C_G0144_v1.md#squarefree-cyclotomic-code), since the least prime factor of \(n\) is at least \(q\).
For \(n=1\) the same implication is evaluation at one.

Let \(e\) be the minimum sum of the two orders on \(\Omega_N\).
For \(i+j<e\), \(W_{ij}\) vanishes on \(\Omega_N\), so (4) makes it vanish on every \(N\)-th root.
Consequently the sum of the two orders at every \(a\xi\) with \(\xi^N=1\) is at least \(e\).
Choose an actual minimizing pair \((i,j)\) on \(\Omega_N\).
Now \(W_{ij}\) is nonzero at some primitive \(N\)-th root.
If it were nonzero at any \(\xi\in\Omega_{N/p}\), the two orders there would be at most \(i,j\) respectively.
Their sum being at least \(i+j=e\), the pair would coincide with \((i,j)\), contrary to disjointness.
Thus \(W_{ij}\) vanishes on every \(\Omega_{N/p}\).

The coefficient array of \(W_{ij}\) modulo \(x^N-1\) is nonzero and is indexed by \(\prod_{p\mid N}\mathbb Z/p\mathbb Z\) by the Chinese remainder theorem.
Summing along any one coordinate gives the zero array, by (4) with \(n=N/p\).
Such a nonzero array has at least \(2^r\) nonzero entries.
Indeed there must be at least two nonzero slices at distinct values of the last coordinate, and each has the same vanishing sums in the other coordinates.
Induct from a nonzero scalar in dimension zero.
Reduction of exponents modulo \(N\) cannot increase support, proving (3).

<a id="test"></a>
## A test for a rational power in characteristic zero or after reduction

For \(P\) as in (1), consider its primitive part over \(\mathbb C\), or reduce that primitive part in \(\overline{\mathbb F}_l\) for any prime \(l\nmid N\).
Denote the result by \(P_*\).
Suppose there is some \(a\in K^\times\) in the chosen field such that the sets of residues
\[
  \{\operatorname{ord}_{a\xi}P_*\bmod k:\xi\in\Omega_N\},
  \qquad
  \left\{\operatorname{ord}_{a\xi}P_*\bmod k:
                  \xi\in\bigcup_{p\mid N}\Omega_{N/p}\right\}         \tag{5}
\]
are disjoint.
An order is zero wherever the polynomial is nonzero.
Then
\[
       \min(q,2^r)\le\exp\!\left(2\exp(C(1+\mu+J_k))\right).         \tag{6}
\]
The bound is uniform in \(k\), and does not require \(P\) to be squarefree.

Indeed clear denominators in (1) to obtain \(A^k V=P B^k U\).
Taking primitive parts on each factor preserves the equality up to sign by Gauss's lemma.
Each primitive part remains nonzero upon reduction, and the same equality holds up to sign in the chosen field.
Thus the difference of the two orders of \(U_*,V_*\) is congruent modulo \(k\) to minus the corresponding order of \(P_*\).
The hypothesis of (3) follows.
The sumset has size at most \(\ell(U)\ell(V)\), proving (6).
In particular for \(k=2\) the same test gives
\[
          \#\operatorname{supp}(P D^2)\ge\min(q,2^r)
                       \qquad(0\ne D\in R),                          \tag{7}
\]
by applying (3) to the primitive part of \(P D^2\) in the chosen field and to \(1\).

<a id="cyclotomic"></a>
## An irreducible input of measure zero and unrestricted cyclotomic factors

Choose \(N\) to be a product of \(r\) distinct odd primes greater than \(2^r\).
Take \(P=\Phi_N P_0\) with \(P_0=1\) or any integer polynomial with no root of unity.
For \(a=1\) over \(\mathbb C\) the two sets in (5) are \(\{1\},\{0\}\) for every \(k\ge2\).
Consequently every \(P D^2\) has at least \(2^r\) terms, with no bound on its degree.
The polynomial \(z^N-1\) is a two-term multiple of \(\Phi_N\).
The restriction on the other factor in (7) is essential.

For \(P_0=1\) this gives a sequence of [monic irreducible cyclotomic polynomials](../audits/literature/Bel17/Yin_U001.md#bel17-u001), reciprocal by inversion of their primitive roots, of measure zero with
\[
                          J_k\gg\log r
\]
for large \(r\), uniformly over \(A,B,k\), by (6).
For any hypothetical sequence of monic irreducible reciprocal \(P_0\) with \(\mu=m(P_0)>0\) tending to zero, multiplication by \(\Phi_N\) gives squarefree reciprocal polynomials of the same positive measure.
The choice of \(r\) is independent of \(\mu\), so the lower bound on their costs can exceed any prescribed finite function of \(1/\mu\).
This rules out a uniform construction on the enlarged class using small measure and squarefreeness alone, conditional on existence of the shrinking sequence.
The irreducible case of this example has exactly zero measure, while the positive-measure case has a cyclotomic factor.

The bound also applies to a positive integral form \(G_0=f^*Mf\not\equiv0\) with \(M\) symmetric positive semidefinite integral and \(f\) an integral Laurent column.
Put \(\Gamma=\int\log^+(G_0/(|B|^2|P|))\,d\omega\).
The [first-coefficient projection](Yin_C_G0147_v289.md#gram) gives \(A\ne0\) and an integer \(c\ge1\) with \(|A|^2\le cG_0\) and \(\log c\le m(G_0)\).
This step only uses the nonzero form.
Since \(m(G_0)\le\mu+2m(B)+\Gamma\), it gives \(J_2\le\mu+4m(B)+2\Gamma\).
Thus the same examples force \(2m(B)+\Gamma\gg\log r\) when \(\mu\le1\).

<a id="records"></a>
## Restrictions on corrections of the original record

A failure of the gap supplies [strict records](Yin_C_G0933_v35.md#records) of positive measure tending to zero.
They are irreducible monic reciprocal unit polynomials whose distinct roots have no root-of-unity quotient, since every positive power preserves degree.
In particular (5) cannot hold on any such record in characteristic zero for the above choices of \(N\) with \(r\ge2\).
At most one of the tested points can be a root, and both sets of points have more than one element.
The test after reduction concerns the original polynomial without adjoining any factors.
For example at \(k=2\) it applies when the reduction has odd order at each root of \(\Phi_N\) and is coprime to every \(\Phi_{N/p}\).
I have no proof that such reductions must occur for strict records.

There is a different restriction on using an original root \(\alpha\) of a record \(P\) to produce \(A,B\).
Remove their common factors, their separate contents and Laurent monomials to give primitive coprime polynomials \(A_0,B_0\) with nonzero constant terms.
This can only decrease the height of the pair \(A^k,P B^k\).
Indeed a common factor \(F\) contributes \(k m(F)\ge0\), the separate contents have modulus at least one, and unit monomials have modulus one.
Suppose all noncyclotomic irreducible factors of \(A_0,B_0\), up to signs, are minimal polynomials of numbers satisfying
\[
        \beta_i^{b_i}=\zeta_i\alpha^{u_i},\qquad
        b_i\ge1,\quad u_i\ne0,\quad
        \gcd(b_i,u_i)=1,\quad \operatorname{ord}(\zeta_i)=t_i<\infty .
\]
Count factors with their multiplicities on both sides.
Any conjugate of \(\alpha\) can be used by conjugating the equation back to this root.
Write
\[
  W=\sum_i |u_i| j_i,\qquad
  j_i=\frac{[\mathbb Q(\beta_i):\mathbb Q(\alpha)]}{b_i}.
\]
A record unit is primitive modulo the roots of unity of its field, since an extraction there up to torsion would give a smaller positive total measure in degree no larger.
By the [norm calculation for records](Yin_C_G0345_v336.md#norm), \(j_i\) is a positive integer and the corresponding factor has measure \(|u_i|j_i\mu\).
Also \(j_i\le\varphi(t_i)\), by first adjoining \(\zeta_i\) and then taking a \(b_i\)-th root.
The following bounds hold as \(\mu\downarrow0\).
For \(J_k\le C_0\),
\[
                k W\gg_{C_0}1/\mu ,
\]
and for \(J_k=o(\log\log(1/\mu))\),
\[
                k W\ge (1/\mu)^{1-o(1)} .                          \tag{8}
\]
They allow arbitrarily large extraction orders \(b_i\) and arbitrary additional cyclotomic factors in numerator and denominator.

Indeed the pair height \(H_0\) of \(A_0^k,P B_0^k\) is at most \(H\).
The sum of their individual measures is
\[
                  \delta=\mu(1+kW).
\]
Their quotient has a surviving nontorsion order, since its order at \(\alpha\) is \(-1\) modulo \(k\).
All factors are minimal polynomials of algebraic units, so separate sign adjustments give constant term one without changing moduli on the circle or orders at \(\alpha\).
If \(\delta\) is sufficiently small, the [absolute first moment bound](Yin_C_G0147_v211.md#statement) with center zero gives, for \(L=\log(1/\delta)\),
\[
      2H\ \ge\ 2H_0-\delta
       =\int_{\mathbb T}\left|\log\left|\frac{A_0^k}{P B_0^k}\right|\right|\,d\omega
       \gg \frac{L^{1/4}}{(\log L)^3}.
\]
For \(J_k\le C_0\) this bounds \(L\) in terms of \(C_0\), hence \(\delta\) is bounded away from zero in all cases.
In the second regime \(\delta\le\mu^\epsilon\) for any fixed \(\epsilon>0\) along a subsequence would force \(H\gg(\epsilon\log(1/\mu))^{1/8}\) there for sufficiently small \(\mu\), a contradiction.
This proves (8).
The reverse estimate \(\mu(1+kW)\le2H_0\le2H\) follows from the individual measures, so bounded \(J_k\) would require \(kW\asymp_{C_0}1/\mu\).
Even with unbounded extraction orders a construction from ordinary roots, powers and twists must therefore pay for large total \(k\sum_i |u_i|\varphi(t_i)\) or use factors outside this class.
The estimates supply no rational power of the required cost on the original records and leave both alternatives of the Lehmer question open.

## Assessment history

### Decision order-obstructions

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:50 |
| status | proved |
| reason | I accept the independent review of the equivalence at bounded cost and of the support tests in all permitted characteristics. The example of positive measure is conditional and the reduction test has no existence assertion on records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Denominators](#cost) | Short quotient bound and converse for squarefree integer Laurent polynomials. Two sets of order vectors over any permitted field. Residue classes modulo any exponent after taking primitive parts. Unconditional measure-zero obstruction, conditional positive-measure examples and integral forms. Limits on the torsion test and the total cost of rational power corrections. |
| argument | [Denominators](#cost) | Integral quotient, valuations and the converse construction in (1) and (2). |
| argument | [Support](#orders) | Two sets of order vectors over any permitted field, with proof. |
| argument | [Reduction](#test) | Residue classes modulo any exponent after taking primitive parts, with proof. |
| argument | [Cyclotomic inputs](#cyclotomic) | Unconditional measure-zero obstruction, conditional positive-measure examples and integral forms, with proofs. |
| argument | [Records](#records) | Limits on the torsion test and the total cost of rational power corrections, with proof. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Measure and integral normalization. |
| support | [C147 v289](Yin_C_G0147_v289.md#denominators) | Denominator cost and the underlying pair height. |
| dependency | [C147 v203](Yin_C_G0147_v203.md#estimate) | Short integer quotient. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Gauss's lemma. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and irreducibility. |
| dependency | [C144 v1](Yin_C_G0144_v1.md#squarefree-cyclotomic-code) | Minimum support after reduction of exponents. |
| dependency | [C147 v289](Yin_C_G0147_v289.md#gram) | Projection of an integral form. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#norm) | Field containment, exact measure and primitivity. |
| dependency | [C147 v211](Yin_C_G0147_v211.md#statement) | First absolute logarithmic moment at small total measure. |
| review | [R2497](../audits/reviews/Yin_R_G2497_v1.md#finding) | Isolated independent review of (1)–(8), the form consequence and the arithmetic inputs. |

## Current assessment

[Selected decision](#decision-order-obstructions)
