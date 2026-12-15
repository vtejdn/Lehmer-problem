---
author: Yin
---

# Relations among cyclotomic values and factor degrees of differences of products

<a id="statement"></a>
## High orders survive arbitrary low orders and arbitrary integer exponents

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\) and absolute logarithmic height \(h\), and set \(K=\mathbb Q(\alpha)\).
Use the notation of [C933 v2](Yin_C_G0933_v2.md#statement).
For an integer \(T\ge1\) and \(z\in K^\times\) put
\[
 V_T(z)=\frac1d\sum_{\mathfrak p:\ o_{\mathfrak p}(\alpha)\ge T}
                |v_{\mathfrak p}(z)|\log N\mathfrak p.
\]
Only the primes of the principal fractional ideal of \(z\) can contribute.
For any finitely supported integer sequence \((b_s)_{s\ge1}\) and any \(\eta\in\mathcal O_K^\times\) write
\[
 Z=\eta\prod_{s\ge1}\Phi_s(\alpha)^{b_s},
 \qquad
 W_T=\sum_{s\ge T}|b_s|\varphi(s).
\]
Fix \(\kappa>0\).
As \(T\to\infty\), uniformly whenever \(T\ge d^{1+\kappa}\),
\[
                   \boxed{V_T(Z)=(1+o_\kappa(1))hW_T.}                \tag{1}
\]
If \(W_T=0\) the left side vanishes exactly.
For all sufficiently large such \(T\), if \(Z\) is a unit then every \(b_s\) with \(s\ge T\) vanishes.
If \(Z\) is a unit times a \(k\)-th power in \(K^\times\), for any integer \(k\ge2\), each \(b_s\) with \(s\ge T\) is a multiple of \(k\).

Here are two consequences for integer polynomials.

* Suppose \(A,B\) are products of monic cyclotomic polynomials, possibly with repetitions, and \(F,G\) are nonzero integer polynomials with \(F(\alpha)G(\alpha)\ne0\).
  Suppose
  \[
               A(\alpha)F(\alpha)=\eta B(\alpha)G(\alpha).
  \]
  Let \(b_s\) be the multiplicity in \(A\) minus the multiplicity in \(B\) of \(\Phi_s\).
  With \(\|F\|_1\) the sum of absolute coefficients, one has
  \[
   (1-o_\kappa(1))h W_T
       \le (\deg F+\deg G)h+\log(\|F\|_1\|G\|_1).                      \tag{2}
  \]
  If \(F=G=1\) and \(N=\max\{s:b_s\ne0\}\) tends to infinity, then for every fixed \(0<\lambda<1\) eventually \(d>N^{1-\lambda}\).
  This includes any such unit root of \(A(X)\pm X^\ell B(X)\) with \(\ell\ge0\), after cancelling common factors.
* For the [aligned products of C345 v928](Yin_C_G0345_v928.md#statement) every monic irreducible nontorsion factor \(Q\), with no restriction on its measure, satisfies for each \(\epsilon>0\)
  \[
       \deg Q\gg_\epsilon n^{60-\epsilon},
       \qquad m(Q)\gg_\epsilon n^{19-\epsilon}.                        \tag{3}
  \]
  Hence there are \(O_\epsilon(n^{1+\epsilon})\) such factors with multiplicities, and their least total logarithmic Mahler measure tends to infinity.

<a id="scope"></a>
## Inputs and comparison

I developed this project argument for Yin on 2026-12-15T06:49 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), addressing [S19](../strategies/Yin_S_G0019.md#unexcluded-corridors) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The input about simple primitive ideals in C933 v2 uses [Ope26u at the stated external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
The proof uses the elementary distinction between a primitive divisor at index \(s\) and a divisor of a lower power, as in [PM26b, pp. 1–4](../literature/pdf/PM26b.pdf#page=3).
It needs uniformity at every integer \(s\ge T\) as both field and degree vary.
The norm estimate of [Stewart, Ste13, Theorem 1.1](../audits/literature/Ste13/readme.md#ste13-discovery-screen) concerns a different degree range and does not by itself separate contributions by order and multiplicity.

For (3) the [conditional calculation in C345 v930](Yin_C_G0345_v930.md#application) is a different proof using a single power and the small norms of common factors.
Here the degree estimate uses only the surviving cyclotomic orders of the parent.
For the measure of its individual factors we still need [the degree to measure comparison](Yin_C_G0345_v928.md#statement).

<a id="orders"></a>
## The variation at large orders

An ideal \(\mathfrak p\) dividing \(\Phi_s(\alpha)\) has \(o_{\mathfrak p}(\alpha)\mid s\), since \(\Phi_s\mid X^s-1\).
Thus all \(s<T\) contribute zero after restriction to the primes defining \(V_T\).
For \(s\ge T\) retain first just the primes of order \(s\) and valuation one in \(1-\alpha^s\).
Their valuations in \(\Phi_s(\alpha)\) are one by the [exact-order argument of C933 v2](Yin_C_G0933_v2.md#simple).
They contribute \(S_s(\alpha)\) to the normalized weight, and the supports for distinct \(s\) are disjoint.
All other valuations of \(\Phi_s(\alpha)\), counted with multiplicity even before restriction, have total weight
\[
                        L_K(\Phi_s(\alpha))-S_s(\alpha).
\]
The triangle and reverse triangle inequalities applied to the weighted sum of absolute valuations give
\[
 \left|V_T(Z)-\sum_{s\ge T}|b_s|S_s(\alpha)\right|
 \le\sum_{s\ge T}|b_s|\big(L_K(\Phi_s(\alpha))-S_s(\alpha)\big).
\]
By [C933 v2, (1)](Yin_C_G0933_v2.md#statement), for every \(\delta>0\) and sufficiently large \(T\) the individual bounds
\[
  (1-\delta)\varphi(s)h\le S_s(\alpha)\le L_K(\Phi_s(\alpha))
                                  \le(1+\delta)\varphi(s)h
\]
hold simultaneously at all \(s\ge T\), since \(s\ge d^{1+\kappa}\).
This proves (1), with no dependence on the number, sizes or signs of the exponents.

<a id="maximal"></a>
## The largest index

For \(T\) large enough each \(S_s\) above is positive.
If \(b_N\ne0\) at the largest active index \(N\ge T\), choose a prime of order \(N\) and valuation one in \(1-\alpha^N\).
No smaller index can contribute at it, and \(v_{\mathfrak p}(Z)=b_N\).
This also proves the assertion for units directly.
If \(Z\) is a unit times a \(k\)-th power then \(k\mid b_N\).
Division by \(\Phi_N(\alpha)^{b_N}\) preserves that property.
Descent over the finite set of remaining indices at least \(T\) proves the divisibility assertion.

For (2), \(Z\) with the appropriate unit multiplier equals \(G(\alpha)/F(\alpha)\).
Thus \(V_T(Z)\le L_K(F(\alpha))+L_K(G(\alpha))\).
The estimate
\[
 |F(\sigma(\alpha))|\le\|F\|_1\max(1,|\sigma(\alpha)|)^{\deg F}
\]
and its counterpart for \(G\) give the bound by averaging.
For the unit relation alone, use \(T=N\) and \(\kappa=\lambda/(1-\lambda)\).
Then \(d\le N^{1-\lambda}\) would imply \(T\ge d^{1+\kappa}\), impossible once \(N\) is sufficiently large.

<a id="aligned"></a>
## The aligned products

Write \(P_n=AU-X^\ell BV\) with the [exact exponents in C345 v928](Yin_C_G0345_v928.md#statement).
Every root is an algebraic unit by [the parent normalization](Yin_C_G0345_v928.md#orbit).
All four factors \(A,U,B,V\) are products of cyclotomic polynomials up to sign by [the factorization of \(X^j-1\)](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
With \(u_i=n^{60}+2i\), \(v_i=n^{60}-n^{59}+2i+1\), the largest order in \(1+X^{2u_i}\) is \(4u_i\).
Indeed the roots have order dividing \(4u_i\), and every primitive root of that order has \(2u_i\)-th power \(-1\).
The same statement holds with \(v_i\).
Every order in \(A\) or \(B\) is at most \(n^{13}\).
Thus for large even \(n\), \(N=4u_n\sim4n^{60}\) occurs on the \(AU\) side and exceeds every order on the \(BV\) side.
It survives cancellation.

Every nontorsion root \(\alpha\) of the parent therefore satisfies the unit relation of the [largest-index argument](#maximal), with the monomial evaluated at \(\alpha\) a unit.
It follows that \(\deg Q>N^{1-\lambda}\) eventually for each fixed \(0<\lambda<1\).
Taking \(0<\epsilon<1\) and \(\lambda=\epsilon/60\) gives the first assertion of (3).
The [factorwise estimate \(m(Q)/\deg Q\sim 1/(2n^{41})\)](Yin_C_G0345_v928.md#statement) gives the second.
The [parent degree](Yin_C_G0345_v928.md#orbit) is asymptotic to \(2n^{61}\), which gives the count.
Larger \(\epsilon\) follow by weakening the estimates.

This excludes bounded-measure factors in that construction.
For another parent the same argument needs either a surviving large order with unit multipliers or the quantitative comparison (2) with the actual residual polynomials.
It gives no representation of an arbitrary small-measure unit by such a relation.

## Assessment history

### Decision largest-cyclotomic-order

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:00 |
| status | proved |
| reason | The valuation vectors at simple primitive primes have disjoint support, with a uniform bound for all discarded weight. The largest remaining order survives even with arbitrary exponents. Applied to the aligned family this excludes every sequence of bounded-measure nontorsion factors. The argument does not supply such a presentation for arbitrary units. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C933 v3](#statement) | All hypotheses, (1)–(3), both exact conclusions, uniformity, counting and divergence. |
| argument | [Inputs and comparison](#scope) | Source roles and distinction from the conditional argument for the same parent. |
| argument | [Variation](#orders) | Order restriction, disjoint retained supports, discarded mass and the simultaneous relative estimate. |
| argument | [Last active index](#maximal) | Units, descent for arbitrary powers, the residual norm estimate and the degree threshold. |
| argument | [Aligned products](#aligned) | Surviving largest order, all nontorsion factors, both powers of \(n\) and count with multiplicities. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#statement) | Definitions and the full uniform assertion (1) for varying units, fields and indices. |
| dependency | [Simple primitive ideals](Yin_C_G0933_v2.md#simple) | Both order implications, equality of orders of vanishing, bad primes and multiplicities for (1). |
| dependency | [Selected v2 decision](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Later selection of the unchanged argument for (1), its external inputs and R1812. |
| dependency | [C345 v928](Yin_C_G0345_v928.md#statement) | Exact even family and uniform height estimate (1) for all nontorsion factors. |
| dependency | [Full orbit](Yin_C_G0345_v928.md#orbit) | Parent normalization, nonemptiness, degree, two radial signs, (3)–(6) and integral norms. |
| dependency | [Individual height](Yin_C_G0345_v928.md#comparison) | Absorption of the exceptional term and uniform conversion from degree to measure. |
| dependency | [Selected factor decision](Yin_C_G0345_v928.md#decision-factorwise-aligned-profile) | Applicable proof and independent finding for (1) and the parent. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, factorization, integral coefficients, roots, degrees and irreducibility. |
| support | [Different calculation](Yin_C_G0345_v930.md#application) | Comparison only with the conditional use of a single power. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Independent coverage of the same v2 input, including (1), the source scope and the PM26 and PM26b comparisons. |
| support | [Accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence) | Statement, immediate proof interfaces and published comparison evidence only. |
| support | [Primitive divisor comparison](../literature/pdf/PM26b.pdf#page=3) | Pages 1–4 as cited in v3, terminology only, with the order distinction checked directly in the argument. |
| support | [Ste13](../audits/literature/Ste13/readme.md#ste13-discovery-screen) | Theorem 1.1 on page 3 for the total norm and its degree threshold, comparison only. |
| review | [R1813](../audits/reviews/Yin_R_G1813_v1.md#finding) | Independent whole-proof review, including the input from C933 v2, the external scope of Ope26u and the factorwise measure interface. |

## Current assessment

[Selected decision](#decision-largest-cyclotomic-order)
