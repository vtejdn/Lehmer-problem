---
author: Yin
---

# A lower bound for the rank of late power sums of shrinking strict records

<a id="origin"></a>
## Using the same rational function in four tests

I developed this synthesis for Sheng Yin on 31 December 2026 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
In the [late observation strategy](../strategies/Yin_S_G0072.md#late) I asked a strategy delegate to test recurrences without prescribing a list of approximate roots.
The delegate proposed passing from a late recurrence to a rational function at the origin and identifying the weights of its poles.
Separate delegated developments treated its noncyclotomic factor and the possible weights at roots of unity.
Here I verify that both circle tests at roots of unity apply to the very same remainder, keep the full prime powers at the first discrepancy and use the degree estimate for the final signed product.

<a id="statement"></a>
## Late Hankel rank and approximation by complex exponentials

Use natural logarithms, \(\log^+x=\log\max(1,x)\), and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                     m(P)=\log|b|+\sum_i\log^+|\alpha_i|,
                  \qquad P=b\prod_i(z-\alpha_i)\ne0
\]
with multiplicities.
Let \(P\) run through monic strict records with degree \(d\) and \(\mu=m(P)\to0^+\).
That is, \(P\) is integral and \(\mu\) is the smallest positive measure among all nonzero integer polynomials of degrees at most \(d\), strictly below the minimum through \(d-1\).
Put \(t_j=\sum_i\alpha_i^j\) for \(j\ge1\).
Fix \(0<\delta\le1\) and \(1/2<a<4/7\), set \(B=\lceil d^a\rceil\) and take any integer \(\delta d\le M\le d/\delta\).

For every sufficiently late member and every such \(M\),
\[
 \boxed{\quad
     \operatorname{rank}_{\mathbb C}
       (t_{j+i})_{\substack{M\le j\le 3M-B\\0\le i\le B}}=B+1 .
        \quad}                                                         \tag{1}
\]
In particular there is no nonzero constant coefficient recurrence of width at most \(d^{a_0}\), for any fixed \(0\le a_0<4/7\), valid on all its translates in \([M,3M]\) eventually.
The width is the largest index minus the smallest after deleting zero coefficients.
The recurrence coefficients may be complex and may vary.

There is also a constant \(C=C(\delta,a)\) such that, for every integer \(0\le s\le B/2\) and arbitrary complex \(b_i,y_i\),
\[
          \boxed{\quad
            \max_{M\le j\le3M}\left|t_j-\sum_{i=1}^s b_i y_i^j\right|
                  \ge\exp\{-C(\log d+d\mu/B)\}.\quad}                  \tag{2}
\]
No hypothesis on the heights of the nodes or weights, on their magnitudes, or on an auxiliary interval of more accurate observations is imposed.

If there are at least \(d\) rows in (1), the first assertion already follows from the Vandermonde matrix at the distinct nonzero roots.
Indeed the first \(d\) rows factor as their square Vandermonde, the diagonal of their \(M\)-th powers and their evaluations on \(1,z,\ldots,z^B\), the last matrix having full column rank for \(B<d\).
The result also covers every fixed proportion for which \(2M<d\).

<a id="poles"></a>
## Reducing to one sum on roots of unity

Suppose (1) fails on a subsequence and choose one offending \(M\) per member.
By [C933 v35](Yin_C_G0933_v35.md#records), eventually \(d\to\infty\), \(P\) is irreducible and reciprocal and \(P(0)=1\).
Write \(\theta=z\,d/dz,\ T_W=-\theta W/W\) and \(T=T_P\).
The integral Taylor expansion is \(T=\sum_{j\ge1}t_jz^j\) because inversion preserves the root list.
Put \(L=\log d\).

Choose \(c\) strictly between \(3a-1\) and \(1-a/2\), possible since \(7a<4\).
The [late recurrence theorem](Yin_C_G1006_v4.md#statement) gives coprime \(A_0,D_0\in\mathbb Z[z]\) and
\[
  \begin{gathered}
     R=A_0/D_0=\sum_{j\ge1}u_j z^j,\qquad A_0(0)=0,\quad D_0(0)=1,\\
     \deg A_0\le\deg D_0\le2B,\qquad m(D_0)\le(1+o(1))\mu,\qquad
             \log^+\ell(A_0)+\log^+\ell(D_0)\ll\sqrt B\,L,\\
     k=\operatorname{ord}_0(T-R),\qquad d/L\ll k\le d+2B,\qquad
             \Delta=t_k-u_k\ne0 .                                     \tag{3}
  \end{gathered}
\]
Here \(\ell\) is the sum of absolute coefficients, with value zero on the zero polynomial.
The length estimate follows from the circle suprema there by Fourier integration and the factor \(2B+1\).
Use degree \(-\infty\) for the zero polynomial.
The denominator is squarefree with leading coefficient a sign.
The \(u_j\) are integers satisfying \(u_{pj}\equiv u_j\bmod p\) at every \(j\ge1\) for every prime \(p\le X_0=\lfloor k/(100B)\rfloor\), by [the Cartier identity](Yin_C_G1006_v4.md#cartier).
In particular \(X_0\gg d/(BL)\).

If the denominator has a noncyclotomic factor, it has exactly one, by the same theorem.
Normalize it as \(Q\) with \(Q(0)=1\).
It has measure \(m(Q)=m(D_0)\).
The [weight dichotomy](Yin_C_G1006_v5.md#statement) applies by (3), and \(Q\mid A_0\) is impossible by coprimality.
All weights at its roots are therefore one.
When there is no such factor put \(Q=1\).
In both cases
\[
          R=T_Q+C,\qquad
          C(z)=\sum_{\zeta\in\Omega} c_\zeta\frac{z}{\zeta-z} .          \tag{4}
\]
The remaining poles form a union \(\Omega\) of complete primitive orders of roots of unity by [cyclotomic irreducibility](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Its cardinality is at most \(2B\).
The simple pole formula \(c_\zeta=-A_0(\zeta)/(\zeta D'_0(\zeta))\) shows both that \(c_\zeta\in\mathbb Q(\zeta)\) and that these weights are equivariant under embeddings.

Write \(v_j=[z^j]C\).
These coefficients are integral and satisfy \(v_{pj}\equiv v_j\bmod p\) for the same primes, since \(Q\in1+z\mathbb Z[z]\) and the [formal Euler product](Yin_C_G1006_v3.md#primes) gives the congruence for \(T_Q\) at every prime.
With
\[
                        U=\exp\left(-\sum_{j\ge1}v_j z^j/j\right)
\]
we have \(T_U=C\) as formal series.
By (3) and (4), \(T_{P/Q}-T_U\) has order \(k\).
For a formal series \(1+c z^k+\cdots\) with \(k\ge1,\ c\ne0\), its negative Euler logarithmic derivative starts with \(-kc z^k\).
Thus \(U\equiv P/Q\bmod z^k\).
In particular its coefficients are integral through \(k-1\gg d/L\) by division at zero.

<a id="circles"></a>
## Two circle estimates before identifying the weights

Use \(\mathrm e(t)=\exp(2\pi i t)\), \(0\le t<1\), and probability measure \(dt\).
For \(W=P,D_0\) put
\[
           \mathcal G_W(z)=\sum_{W(\xi)=0,\ |\xi|<1}
                        \log\left|\frac{1-\bar\xi z}{z-\xi}\right|.
\]
These functions are nonnegative in the disk and their means on every interior circle centered at zero are at most \(m(W)\).
For \(z=e^{-y}\mathrm e(t)\) and \(1/(3d)\le y\le1\), [C1006 v4 (5)](Yin_C_G1006_v4.md#statement) gives off the poles
\[
            \log |(T-R)(z)/d|
                \le -ky+O(\sqrt B\,L)+\mathcal G_P(z)+\mathcal G_{D_0}(z).
                                                                         \tag{5}
\]
We use (5) for both tests with just \(k\gg d/L\).

First put \(y_*=L^2/\sqrt d\).
Choose \(y_0\in[y_*,2y_*]\) for which \(e^{-y_0}\) differs from every root modulus of \(P,D_0\) by at least \(d^{-4}\).
The total excluded length in the radius is \(O(d^{-3})=o(y_*)\).
For a root of depth \(v=\log(1/|\xi|)\ge y_0/2\) each logarithm costs \(O(L)\) by this choice.
There are \(O(1/y_0)\) such roots since \(\sum v=m(P)+m(D_0)=O(1)\) over the interior roots, by the unit constant terms.
For \(0<v<y_0/2\) use \(|z-\xi|\gg y_0\) and
\[
             |1-\bar\xi z|^2=|z-\xi|^2+(1-|z|^2)(1-|\xi|^2).
\]
The term costs \(O(v/y_0)\).
The two Green functions together are \(O(L/y_0)\) uniformly.
Since \(ky_0\gg\sqrt d\,L\) dominates both \(L/y_0\) and \(\sqrt B\,L\), the absolute discrepancy is at most one on this circle eventually.
The linear fractions for \(T,T_Q\) have absolute values at most \(d^4\) each, since \(Q\mid D_0\).
Thus
\[
                    \max_t |C(e^{-y_0}\mathrm e(t))|\le d^{C_0}         \tag{6}
\]
for a fixed constant.

Next take \(y=1/B\).
Now \(k/B\gg d/(BL)\) dominates \(\sqrt B\,L+\log d\), since \(3a/2<1\).
Exclude the set where \(\mathcal G_P+\mathcal G_{D_0}>k/(2B)\).
Its measure is \(O(B/k)=O(BL/d)\) by the mean estimates.
Also exclude the angles for which \(z\) lies within \(d^{-4}\) of any root of \(P,D_0\).
Each excluded arc has length \(O(d^{-4})\) since the radius is at least \(1/2\) eventually, so this costs \(O(d^{-3})\).
Off the resulting set \(E\), (5) again gives absolute discrepancy at most one and every fraction for \(T,T_Q\) is bounded by \(d^4\).
Increasing the same \(C_0\) if necessary gives
\[
                    |C(e^{-1/B}\mathrm e(t))|\le d^{C_0}
                       \quad(t\notin E),\qquad |E|\ll BL/d .           \tag{7}
\]

<a id="arithmetic"></a>
## Keeping the prime powers at the first discrepancy

All the hypotheses of [C1006 v6 (1)–(3)](Yin_C_G1006_v6.md#statement) now hold for this \(C\).
Indeed the prime cutoff is \(X_0\), the prefix length is \(k-1\), and (6) and (7) are on the required circles for the same sum.
Consequently the weights are constant integers \(c_n\) on each primitive order \(n\), and \(U\) is a finite product of integer powers of binomials \(1-z^j\).
The conclusion includes the empty sum \(C=0,\ U=1\).

In particular \(P/(QU)\in1+z\mathbb Z[[z]]\).
Its negative Euler logarithmic derivative is \(T-R\), of order \(k\) with coefficient \(\Delta\).
Writing \(P/(QU)=1+c z^k+O(z^{k+1})\) gives \(\Delta=-kc\) with \(c\in\mathbb Z\setminus\{0\}\).
Thus \(k\mid\Delta\).
By the [prime power implication of C1006 v4](Yin_C_G1006_v4.md#stride) the same late dependence forces
\[
                              k\gg d.                                  \tag{8}
\]
Here the use of the late interval a second time is essential in this proof.
Agreement modulo \(p\) at the origin alone does not permit division by \(k\) at primes dividing \(k\).

<a id="exclusion"></a>
## The signed product gives the contradiction

Use [C1006 v7 (1)–(3)](Yin_C_G1006_v7.md#statement).
Indeed \(Q\) is either one or a squarefree noncyclotomic integer polynomial with constant term one, degree at most \(2B\) and \(m(Q)\le2\mu\) eventually.
It divides \(D_0\), which also vanishes at all the retained roots of unity and is squarefree.
The length estimate required there is in (3).
The weights from (4) are constant integers on each primitive order with at most \(2B\) poles in total.
By (8) the same \(R\) satisfies the proportional agreement requirement for some fixed positive constant.
The result gives
\[
                             \sum_n\varphi(n)|c_n|\ll d .
\]
Thus on writing \(U\) as a quotient of the two integer products with constant term one, both products have degree \(O(d)\).
The [integral comparison in that proof](Yin_C_G1006_v7.md#comparison) excludes these data, since the noncyclotomic irreducible \(P\) of degree \(d\) cannot be canceled by the smaller \(Q\) or any root of unity.
This contradicts the assumed late dependence and proves (1).

A relation of width at most \(d^{a_0}\) would give a column dependence by padding with zeros after taking \(a\) strictly between \(\max(1/2,a_0)\) and \(4/7\).
For (2) use the [integer minor bound of C1006 v4](Yin_C_G1006_v4.md#approximation) since (1) makes its first \(B\) columns independent.
This argument includes an empty model, repeated nodes and zero nodes.

The conclusion is a lower bound conditional on a sequence of strict records with measures tending to zero.
It gives no source of a contradictory upper bound on the same rank or of sufficiently accurate approximating exponential sums on that interval.

## Assessment history

### Decision late-rank-exclusion

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:31 |
| status | proved |
| reason | I adopt (1)–(8), the recurrence exclusion and the complex approximation bound after R3005 and R3006. I checked the choice of common subsequence and exponent, the coprime denominator, both circles for the unchanged remainder, the full initial integrality and the actual cleared degrees. R3005 checked directly the needed primitive powering, pairing and radius calculations where earlier working digests of C1004 v2, C917 v87 and C345 v956 differ from the current bodies. The row sum correction in C1004 v2 does not enter. I rely on those directly checked passages and the matched intermediate inputs. The result is a necessary lower bound on hypothetical shrinking strict records and gives no opposing approximation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v8](#statement) | Uniform late Hankel rank for all fixed exponents below four sevenths and an error lower bound for arbitrary complex exponential models on the same interval. |
| argument | [One approximation](#poles) | Reduction to a sum on roots of unity and the integral formal prefix. |
| argument | [Two radii](#circles) | Simultaneous verification of both circle estimates for the same rational function. |
| argument | [First discrepancy](#arithmetic) | Integer weights and divisibility at the full first index. |
| argument | [Final comparison](#exclusion) | Controlling the total degree and using the resulting full rank. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records, irreducibility and powering. |
| dependency | [C1006 v4](Yin_C_G1006_v4.md#statement) | Rational approximation and Green estimate from late dependence. |
| dependency | [C1006 v4](Yin_C_G1006_v4.md#cartier) | Prime congruences. |
| dependency | [C1006 v5](Yin_C_G1006_v5.md#statement) | Weights on the irreducible noncyclotomic factor. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Full primitive orders. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#primes) | Euler expansion and prime congruences. |
| dependency | [C1006 v6](Yin_C_G1006_v6.md#statement) | Rational and integral weights on each primitive order. |
| dependency | [C1006 v4](Yin_C_G1006_v4.md#stride) | Strong prime power step. |
| dependency | [C1006 v7](Yin_C_G1006_v7.md#statement) | Total degree after clearing the signed product. |
| dependency | [C1006 v7](Yin_C_G1006_v7.md#comparison) | Proportional agreement and cancellation. |
| dependency | [C1006 v4](Yin_C_G1006_v4.md#approximation) | Approximation lower bound by a nonzero minor. |
| review | [R3005](../audits/reviews/Yin_R_G3005_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3006](../audits/reviews/Yin_R_G3006_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-late-rank-exclusion)
