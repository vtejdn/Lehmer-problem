---
author: Yin
---

# Rational trace labels and large primitive primes at orders with a large dyadic or triadic part

<a id="statement"></a>
## A discriminant bound for all the exceptional orders together

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit \(\alpha\), with \(X^d P(1/X)=P(X)\), \(d=\deg P\), \(K=\mathbb Q(\alpha)\).
Use the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(\mu=m(P)=dh\), where \(h=h(\alpha)\).
Choose \(q\in\{2,3\}\), an integer \(b\ge1\) prime to \(q\), and set \(k=qb\).
Assume just \(\deg(\alpha^k)=d\) at this power.
Then
\[
           P_k(X)=\prod_{P(\beta)=0}(X-\beta^k)
\]
is the minimal polynomial of \(\alpha^k\), and \(m(P_k)=k\mu\).

For each prime ideal \(\mathfrak p\) of \(K\) above \(p\), write \(o_{\mathfrak p}\) for the residue order of \(\alpha\), \(e_{\mathfrak p},f_{\mathfrak p}\) for its ramification index and residue degree, and \(v_{\mathfrak p}\) for the integer valuation.
At \(o_{\mathfrak p}=N=q^m b\) with \(m\ge2\) put \(a_{\mathfrak p}=v_{\mathfrak p}(1-\alpha^N)\).
Call such an ideal exceptional if neither line below holds:
\[
 \begin{array}{c|c}
       p\equiv 1 \pmod N& (e_{\mathfrak p},f_{\mathfrak p})=(1,1)\\
       p\equiv-1 \pmod N& (e_{\mathfrak p},f_{\mathfrak p})=(1,2).
 \end{array}                                                            \tag{1}
\]
Write \(\mathcal E_N\) for the exceptional ideals of order \(N\).
Then unconditionally
\[
 \boxed{\quad
   \sum_{m\ge2}\ \sum_{\mathfrak p\in\mathcal E_{q^m b}}
           a_{\mathfrak p}\log N\mathfrak p
   \ \le\ \log|\operatorname{disc}P_k|
   \ \le\ d\log d+2(d-1)k\mu .
 \quad}                                                               \tag{2}
\]
Here \(N\mathfrak p=|\mathcal O_K/\mathfrak p|\) denotes the ideal norm, independently of the index \(N\).

<a id="labels"></a>
## Recovering the polynomial at a single order

For \(N=q^m b\) as above, let \(\mathcal A_{N,p}\) consist of all \(t\in\mathbb F_p\) of the form
\[
    t=z+z^{-1},\qquad z\in\overline{\mathbb F}_p^\times,\qquad
    \operatorname{ord}(z)=N,\qquad P(z)=0 .
\]
The two choices of \(z\) for a given trace are distinct inverses.
They both satisfy the same conditions.
These labels are defined without choosing a field embedding of \(\alpha\) at \(p\).
They occur only at \(p\equiv\pm1\bmod N\), since \(z^p=z^{\pm1}\).
Put
\[
              W_N=\sum_p|\mathcal A_{N,p}|\log p .
\]
Fix \(\kappa>0\) and let \(N\to\infty\), allowing all the data to vary subject to
\[
         N\ge d^{1+\kappa},\qquad kd=o(\varphi(N)).                     \tag{3}
\]
Then
\[
                         2W_N\sim\varphi(N)\mu.                         \tag{4}
\]
This holds along every sequence satisfying (3).
In particular it holds uniformly for powers of two or powers of three with \(N\ge d^{1+\kappa}\).
The conclusion still holds if we keep only labels with \(P_k'(z^k)\ne0\) in the residue field and valuation one at the corresponding ideals.

For any fixed \(B>0\) and \(\theta>0\), suppose also \(\mu\le B\).
If a monic \(H\in\mathbb Z[X]\) has degree at most \(d\), \(m(H)\le B\), and for labels of total weight at least \(\theta W_N\) it vanishes at **both** roots of \(X^2-tX+1\) modulo the indicated prime, then \(H=P\) eventually.
A reciprocal competitor need only be tested at one of the two roots.
Even with arbitrary degrees, the [overlap bound](#overlap) is finite for a fixed competitor coprime to \(P\), summed over all distinct orders.

Under (3) the largest rational prime \(p_{\max}\) supporting a label satisfies
\[
      \liminf \frac{p_{\max}}{\varphi(N)^2 h}
                       \ \ge\ \frac{\rho}{4(1+\rho)},\qquad
                    \rho=\frac{\kappa}{1+\kappa}.                      \tag{5}
\]
The same conclusion holds for the restricted labels in (4).

<a id="inputs"></a>
## Scope and provenance

I developed this project calculation for Yin on 2026-12-15T07:11 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), seeking a degree-sensitive arithmetic observation for the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The question arose from a research delegate's test of common valuations of conjugate powers.
For (2) I use the Frobenius lift at full valuation in [Pineda Montoya, PM26b, Lemmas 2.4 and 3.1, pp. 10 and 12–13](../literature/pdf/PM26b.pdf#page=10).
Instead of taking many different short relations as in Lemma 3.2, I take one power \(k\) of the conjugates and charge all exceptional orders to its polynomial discriminant.
For comparison, [C345 v365](Yin_C_G0345_v365.md#statement) bounds a power index via two polynomial rows and a different resultant.
The [interval of orders in C147 v215](Yin_C_G0147_v215.md#recovery) uses an elementary bound on coefficients for reconstruction.
Here the product discriminant gives the required separation at a single order.

Equations (4) and (5) and the large-order reconstruction use [the uniform simple primitive divisor theorem](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) and thus [Ope26u at the accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
The local and discriminant estimates in (2) and the finite overlap estimate do not use that input.
We use the conventions of [the Stacks Project, Tags 09EC, 09ED and 09E8](../audits/literature/The26b/Yin_U001.md#the26b-u001) and [the ideal norm formulas in Sut21c, pp. 4–5](../literature/pdf/Sut21c.pdf#page=4).

<a id="collision"></a>
## A single power shared by all exceptional primes

Let \(N=q^m b\) and \(o_{\mathfrak p}=N\), so \(p\nmid N\).
Take a prime \(\mathfrak P\) of the normal closure \(L\) of \(K\) above \(\mathfrak p\), let \(D\) be its decomposition group over \(\mathbb Q\) and write
\[
            A=v_{\mathfrak P}(1-\alpha^N)
                 =e(\mathfrak P/\mathfrak p)a_{\mathfrak p}.
\]
Each \(\beta=\sigma\alpha\), \(\sigma\in D\), has \(v_{\mathfrak P}(1-\beta^N)=A\).
We will find such a \(\beta\) and \(\epsilon\in\{1,-1\}\) for which
\[
            \beta\ne\alpha^\epsilon,\qquad
            \overline{\beta}^{\,k}=\overline{\alpha}^{\,\epsilon k}.    \tag{6}
\]
Bars here denote reduction at \(\mathfrak P\).

First suppose \(p\not\equiv\pm1\bmod N\).
We claim that for some \(j\ge1\),
\[
             p^j\equiv\epsilon\bmod q^{m-1},\qquad
             p^j\not\equiv\pm1\bmod N.                                 \tag{7}
\]
If \(p\equiv\pm1\bmod q^m\) take \(j=1\).
Otherwise take a sign \(s\) such that \(sp\equiv1\bmod4\) for \(q=2\), or \(sp\equiv1\bmod3\) for \(q=3\).
With \(c=v_q(sp-1)<m\), take \(j=q^{m-1-c}\).
The binomial expansion gives \(v_q((sp)^j-1)=m-1\).
In fact the valuation increases by one at each \(q\)-th powering, since it starts at least at two for \(q=2\) and at one for \(q=3\).
As \(q^{m-1}>2\) in this case, \((sp)^j\) cannot be \(-1\bmod q^m\) either.
This proves (7) with \(\epsilon=s^j\).
Lift the \(j\)-th power of residue Frobenius to \(D\) by [Tag 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001).
As \(\overline\alpha\) has order \(N\) and \(\overline\alpha^k\) has order \(q^{m-1}\), this lift gives (6).

Next suppose \(p\equiv1\bmod N\) or \(p\equiv-1\bmod N\).
The \(D\)-orbit of \(\alpha\) has size \(e_{\mathfrak p}f_{\mathfrak p}\).
Indeed the stabilizer in \(D\) is the decomposition group over \(K\).
In a Galois extension the primes over a given prime are conjugate, with equal indices and residue degrees.
Indeed two distinct orbits would allow an integer zero modulo every prime in one orbit and one modulo every prime in the other by the Chinese remainder theorem.
Its relative norm would be zero and one modulo the same base prime.
The degree sum and orbit-stabilizer formula therefore give the order of the decomposition group as the local degree, and the ratio of the two local degrees is \(e_{\mathfrak p}f_{\mathfrak p}\).
In the first case all residues in the orbit equal \(\overline\alpha\), and exceptionality gives more than one element.
In the second case the possible residues are \(\overline\alpha,\overline\alpha^{-1}\), which are distinct.
Here \(f_{\mathfrak p}\) is even since the residual order is \(N>2\), so exceptionality gives more than two elements.
In either case some \(\beta\notin\{\alpha,\alpha^{-1}\}\) has the required reduction and gives (6).

By reciprocity \(\gamma=\beta^\epsilon\) is a conjugate of \(\alpha\) distinct from \(\alpha\).
Set \(x=\gamma^k,\ y=\alpha^k\).
Then \(x\ne y\) by preservation of degree at \(k\), and their reductions agree.
Both \(x^N\) and \(y^N\) are congruent to one modulo \(\mathfrak P^A\).
The quotient \((x^N-y^N)/(x-y)\) reduces to \(N\bar y^{N-1}\ne0\).
Hence \(v_{\mathfrak P}(x-y)\ge A\).
As \(x-y\) up to sign is a factor of \(P_k'(\alpha^k)\) with integral complementary factors in \(L\), descent gives
\[
                        v_{\mathfrak p}(P_k'(\alpha^k))
                                    \ge a_{\mathfrak p}.                \tag{8}
\]
Every prime ideal has just one residue order.
Taking norms over the disjoint sets of exceptional ideals proves the first inequality in (2), since the absolute norm of the derivative is the absolute discriminant of \(P_k\).
For the second use [Mahler's discriminant inequality, Mah64, Theorem 1](../literature/pdf/Mah64--reprint.pdf#page=6) with the [logarithmic convention in Smy08 (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The rows of the Vandermonde matrix have norms at most \(\sqrt d\max(1,|\sigma(\alpha^k)|)^{d-1}\), which gives the displayed bound directly.

<a id="count"></a>
## Passing to distinct traces without a monogenicity assumption

Fix \(p\).
For each \(\mathfrak p\mid p\), let \(g_{\mathfrak p}\in\mathbb F_p[X]\) be the minimal polynomial of the reduction of \(\alpha\), of degree \(l_{\mathfrak p}\mid f_{\mathfrak p}\).
Then
\[
              P\bmod p=\prod_{\mathfrak p\mid p}
                 g_{\mathfrak p}^{\,e_{\mathfrak p}f_{\mathfrak p}/l_{\mathfrak p}} .
                                                                         \tag{9}
\]
To see this take multiplication by \(\alpha\) on \(\mathcal O_K\) in an integral basis.
Its characteristic polynomial is \(P\) since the rational representation has dimension \(d\) and minimum \(P\).
Modulo \(p\), split \(\mathcal O_K/(p)\) as the product of \(\mathcal O_K/\mathfrak p^{e_{\mathfrak p}}\).
In each factor, each of the \(e_{\mathfrak p}\) successive principal-ideal layers after localization is a one-dimensional residue-field space.
Multiplication on each layer is by the same residue of \(\alpha\).
The residue field is of dimension \(f_{\mathfrak p}/l_{\mathfrak p}\) over its subfield generated by that residue, proving (9) by block triangularity.
This avoids assuming [the monogenic hypothesis of Dedekind–Kummer](../audits/literature/Sut21c/Yin_U001.md#sut21c-u001).
The same reasoning applies to \(\alpha^k\) and \(P_k\).

For each trace in \(\mathcal A_{N,p}\), its two roots either form two linear factors of \(P\bmod p\) or form one irreducible quadratic factor.
In each case (9) supplies at least two in the sum of the residue degrees at ideals of order \(N\).
Distinct traces use disjoint factors.
Conversely discard all ideals of order \(N\) dividing \(P_k'(\alpha^k)\).
Every remaining ideal satisfies (1) by (8).
Its residue \(z\) gives a trace in \(\mathbb F_p\).
The root \(z^k\) of \(P_k\bmod p\) is simple.
Since \(P_k\bmod p\) has for its multiset of roots the \(k\)-th powers of the roots of \(P\bmod p\), \(z\) is simple in \(P\bmod p\).
The multiset assertion follows by reducing the root product in the normal closure.
Thus by (9) at most two in the sum of the residue degrees can map to the same trace after this deletion.
Also \(P_k\) is reciprocal, so simplicity of \(z^k\) and of \(z^{-k}\) are equivalent.
In particular, when \(p\equiv1\bmod N\), for each of the two linear factors the ideal in (9) is unique and of degree one.
When \(p\equiv-1\bmod N\), the quadratic gives a unique ideal of degree two.

Let \(U_N=\sum_{o_{\mathfrak p}=N}\log N\mathfrak p\) and \(U_N^{(1)}\) be the part with \(a_{\mathfrak p}=1\).
Let \(W_N^{(1)}\) use the restriction following (4), requiring valuation one for both corresponding ideals when there are two.
The automorphism of \(K\) taking \(\alpha\) to \(\alpha^{-1}\) interchanges the ideals of a split pair and preserves \(a_{\mathfrak p}\), since \(1-\alpha^{-N}\) is a unit multiple of \(1-\alpha^N\).
Consequently
\[
 U_N^{(1)}-\log|\operatorname{disc}P_k|
       \ \le\ 2W_N^{(1)}\ \le\ 2W_N\ \le\ U_N .                          \tag{10}
\]
The lower bound charges the discarded ideals at most once to the derivative norm.
Every ideal with residue order \(N\) divides \(\Phi_N(\alpha)\).
Thus by [C933 v2, (1)](Yin_C_G0933_v2.md#statement), \(U_N^{(1)}\sim U_N\sim\varphi(N)\mu\).
By [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) and \(d\le N^{1-\rho}\),
\[
 \frac{d\log d}{\varphi(N)\mu}\ll\frac{d\log^4(3d)}{\varphi(N)}
           \le N^{-\rho+o(1)},
\]
where the [divisor bound](Yin_C_G0933_v2.md#size) gives \(N/\varphi(N)=N^{o(1)}\).
Together with (2) and (3) this proves (4).

<a id="overlap"></a>
## A bound for the overlap with a second polynomial

Let a monic integer polynomial \(H\) be coprime to \(P\).
Let \(H_0\) be the monic product of its distinct monic irreducible factors over \(\mathbb Q\), so \(m(H_0)\le m(H)\) and \(H_0\) is integral by monicity and Gauss's lemma.
Write \(D=d+\deg H_0\).
For each pair \((N,p)\) let \(r_{N,p}\) count the traces from \(\mathcal A_{N,p}\) whose two roots are zeros of \(H\) modulo \(p\).
They remain zeros of \(H_0\).
For fixed \(p\), the different orders use disjoint sets of roots.
By (9) the corresponding ideals in \(K\) divide \(H_0(\alpha)\) and their residue degrees sum to at least twice the number of these traces.
We have
\[
 \begin{aligned}
  2\sum_{N,p} r_{N,p}\log p
   &\le \log|\operatorname{Res}(P,H_0)|\\
   &\le \tfrac12 D\log D+(D-1)(\mu+m(H_0)).                           \tag{11}
 \end{aligned}
\]
The sum can use any collection of distinct orders \(N>2\), defining the same trace sets outside the special shape as well.
The first bound uses the absolute norm, and the second uses the [product discriminant calculation of C345 v707](Yin_C_G0345_v707.md#resultants).
Indeed \(PH_0\) is squarefree and its absolute discriminant equals the squared resultant times two positive integer absolute discriminants, with the factor for \(H_0=1\) set to one.
Now apply the same Vandermonde bound as in (2).

If \(\deg H\le d\) and \(\mu,m(H)\le B\), the right side is \(O_B(d\log(2d))=o(\varphi(N)\mu)\) under (3).
By (4) agreement of weight at least \(\theta W_N\) contradicts coprimality.
Thus \(P\mid H\) and the degrees and monicity give equality.

<a id="primes"></a>
## Size of a rational prime in the support

The counting argument follows the two-progression method in [PM26, Section 4.1, p. 18](../literature/pdf/PM26.pdf#page=18), with the multiplicity bound from the degree of the actual polynomial.
For \(X>N\), [Montgomery and Vaughan, MV73, Theorem 2, (1.10), p. 121](../literature/pdf/MV73.pdf#page=3) bounds the number of primes in \((1,1+X]\) in a reduced class modulo \(N\) by \(2X/(\varphi(N)\log(X/N))\).
I accept this [inspected statement](../audits/literature/MV73/readme.md#edition) without a new review of the sieve proof.
We use positive representatives \(1,N-1\), both coprime to \(N\).
Each prime gives at most \(d/2\) traces.
Thus for either choice of weights in (4),
\[
             2\sum_{p\le X}|\mathcal A_{N,p}|\log p
                \le \frac{4d X\log X}{\varphi(N)\log(X/N)}.            \tag{12}
\]
For \(X=c\varphi(N)^2 h\) with \(c>0\) fixed, \(X/N\ge N^{\rho-o(1)}\) by the same height and divisor bounds.
Consequently
\[
      \log X/\log(X/N)=1+\log N/\log(X/N)\le 1+1/\rho+o(1).
\]
For \(c<\rho/(4(1+\rho))\), (12) is strictly below \(\varphi(N)\mu\) by a fixed fraction for large \(N\).
Equation (4) forces a prime larger than \(X\), proving (5).
In fact the estimate leaves a positive fraction of the weight above this threshold.

These facts apply in particular to the [degree-preserving reciprocal reduction of G0001](Yin_C_G0911_v1.md#digits).
The reconstruction is uniqueness within a specified degree and measure range.
It supplies neither an efficient reconstruction algorithm nor an upper bound on the positive part of the logarithm on the complex circle.
No assertion here gives a uniform positive lower bound for \(\mu\).

## Assessment history

### Decision one-order-trace-reconstruction

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:22 |
| status | proved |
| reason | A Frobenius power at each exceptional ideal yields the same derivative divisor across all the indicated orders. The finite-ring calculation counts rational traces without assuming that the order is maximal. The primitive-weight theorem then gives recovery at any fixed positive proportion and the stated prime bound. No uniform Mahler gap follows from uniqueness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal polynomial, measure, order and exception hypotheses, both bounds in (2) and the sum over all exponents. |
| statement | [Labels](#labels) | Trace pairs, (3)–(5), pure powers, restricted weights, competitors and quantifiers. |
| argument | [Inputs](#inputs) | Dependence on v2, method attributions and comparisons. |
| argument | [Collision](#collision) | Both Frobenius cases, orbit sizes, (6)–(8), full valuation descent and discriminant. |
| argument | [Counting](#count) | Characteristic polynomial with multiplicities, ideal pairing, (9)–(10) and the relative error. |
| argument | [Overlap](#overlap) | Both inequalities in (11), arbitrary distinct orders and recovery at one order. |
| argument | [Prime size](#primes) | Progressions, multiplicity, (12), liminf, positive tail and limits for G0001. |
| dependency | [Primitive divisors](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Exact selected theorem, adopted proof and reliance on R1812. |
| dependency | [Ideal weights](Yin_C_G0933_v2.md#statement) | Equation (1) with varying degree and height, original-field normalization and simple orders. |
| dependency | [Size bounds](Yin_C_G0933_v2.md#size) | Divisor estimate, lower scale and cyclotomic norm control. |
| dependency | [Simple ideals](Yin_C_G0933_v2.md#simple) | Separable reduction and valuation-one weights at exact order. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, multiplicativity and field extension. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 at all nontorsion degrees at least two. |
| dependency | [Decomposition](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for stabilizers, residue lifts and degree sums. |
| dependency | [Finite fields](../audits/literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and finite separable residue extensions. |
| dependency | [Chinese remainder theorem](../literature/pdf/Hun74.pdf#page=157) | III.2.25, p. 131, for pairwise comaximal ideals and their powers in rings with identity. |
| dependency | [Gauss's lemma](../literature/pdf/Hun74.pdf#page=188) | III.6.11–6.13, pp. 162–163, primitive products and monic factor integrality over the integers. |
| dependency | [Ideal norms](../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11, pp. 4–5, principal ideals, multiplicativity and residue degrees. |
| dependency | [Discriminant bound](../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1, original p. 261, for degrees \(d\) and \(D\). |
| dependency | [Discriminant convention](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Equation (33), squared Vandermonde and total logarithmic measure. |
| dependency | [Product discriminant](Yin_C_G0345_v707.md#resultants) | Within-factor discriminants and squared cross resultant only. |
| dependency | [Full valuation](../literature/pdf/PM26b.pdf#page=10) | Lemma 2.4 and (2.7), equal residues and the unit cofactor. |
| dependency | [Frobenius lift](../literature/pdf/PM26b.pdf#page=12) | Lemma 3.1, pp. 12–13, decomposition group and full-depth congruence with ramification allowed. |
| dependency | [Progression inequality](../literature/pdf/MV73.pdf#page=3) | Theorem 2, (1.10), p. 121, exact factor, modulus, representatives and strict length condition. |
| dependency | [Reciprocal reduction](Yin_C_G0911_v1.md#digits) | Applicability to the degree-preserving units from the small-measure reduction only. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Unchanged v2 proof through (1), external acceptance and limits of the prior independent checks. |
| support | [External scope](../audits/literature/Ope26u/Yin_U001.md#evidence) | Existing basis and limits of acceptance only. |
| support | [Dedekind–Kummer](../audits/literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic restriction of Theorem 6.14, avoided in (9). |
| support | [Short relations](../literature/pdf/PM26b.pdf#page=13) | Lemma 3.2 as comparison only. |
| support | [Progression method](../literature/pdf/PM26.pdf#page=18) | Section 4.1 and (4.1), interval choice and counting by reduced classes only. |
| support | [Prime counting](../literature/pdf/MV73.pdf#page=2) | Printed p. 120, prime counting convention. |
| support | [Two rows](Yin_C_G0345_v365.md#statement) | Two-row resultant for the prime-to-\(p\) part of the index, comparison only. |
| support | [Interval recovery](Yin_C_G0147_v215.md#recovery) | Coefficient-length argument over an interval, comparison only. |
| review | [R1817](../audits/reviews/Yin_R_G1817_v1.md#finding) | Independent whole-proof review of the finite bounds, full valuation descent, prime-degree accounting, uniform asymptotics, separation and Brun–Titchmarsh constant, using the external scope independently checked in R1812. |

## Current assessment

[Selected decision](#decision-one-order-trace-reconstruction)
