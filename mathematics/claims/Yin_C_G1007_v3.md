---
author: Yin
---

# Almost linear separation for a sum of monomial shifts of rational functions

<a id="origin"></a>
## Sampling the numerators on the full denominator

I developed this argument on 31 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [separation question](../strategies/Yin_S_G0071.md#arbitrary-order) concerns representations of an integer polynomial where the coefficient degrees can grow.
The [quadratic separation argument](Yin_C_G1007_v2.md#places) evaluates at each denominator root using a bound on the full coefficient length.
Here I average those evaluations with multiplicities.
The logarithmic energy of a random linear combination of the numerators costs their degree times the joint measure.
This degree can be much smaller than the degree of the sum.

<a id="statement"></a>
## Two sufficient separations and a bound using the actual multiplicities

Use natural logarithms, probability arclength \(\nu\), the [total Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001)
\[
      m(F)=\log|c|+\sum_j \log^+|\alpha_j|=\int\log|F|\,d\nu,\qquad
       F=c\prod_j(z-\alpha_j)\ne0,\qquad \log^+u=\log\max(1,u).
\]
All roots count with multiplicity.
Use \(\ell(F)\) for the sum of absolute coefficients, and use the larger degree of numerator and denominator in a reduced rational function.

Fix \(s\ge2\) and \(H\ge0\).
Let \(b\ge1\) be an integer and suppose
\[
 \begin{gathered}
 P=\sum_{i=1}^s z^{n_i}A_i\in\mathbb Z[z],\qquad P(0)\ne0,\quad
 m(P)\le H,\qquad A_i\in\mathbb C(z)^\times,\quad \deg A_i\le b,\\
      0=n_1<\cdots<n_s,\quad n_i\in\mathbb Z,\qquad
      q=\min_{i<s}(n_{i+1}-n_i),\quad g=sb,\quad y=q/g .             \tag{1}
 \end{gathered}
\]
For \(q>2g\) use the [primitive common denominator](Yin_C_G1007_v2.md#descent) \(D\) with positive leading coefficient and integral \(B_i=DA_i\), with no common nonconstant factor of \(D,B_1,\ldots,B_s\).
Write \(D^\circ\) for the product of its primitive positive measure irreducible factors, retaining all multiplicities.
Set
\[
       M=m(D)=m(D^\circ),\qquad
       l=\max_{f\mid D^\circ}\operatorname{ord}_f D^\circ,\qquad
       m_g=\min_{\substack{0\ne F\in\mathbb Z[z]\\
                              \deg F\le g,\ m(F)>0}}m(F),
       \qquad R_g=\frac{\log(2g)}{m_g}.
\]
The maximum uses irreducible factors, with value zero on the empty set.
The minimum exists by \(\ell(F)\le 2^{\deg F}e^{m(F)}\) and the test \(F=2\).

For \(y\) above a sufficiently large constant depending on \(s\), we have
\[
 \boxed{\quad y M\ll_{s,H}
             1+M+\sqrt{(1+M)\,l\log(2g)}.\quad}                      \tag{2}
\]
In particular there is a constant \(C=C(s,H)>2\) such that
\[
  y\ge C\sqrt{R_g}
       \quad\Longrightarrow\quad
  M\ll_{s,H} y^{-1}+R_g/y^2,\qquad
  D\ \text{is a power of }z\text{ times a cyclotomic product}.          \tag{3}
\]
The assertion on \(D\) requires taking the constant sufficiently large.
The estimate preceding it will be used to choose that constant.
One sufficient condition in (3) is
\[
             \boxed{\quad q\ge C'(s,H)\, b
                   \frac{\log^2(3b)}{(\log\log(3b))^{3/2}}.\quad}      \tag{4}
\]

Under (3), meaning its separation hypothesis, or under the alternative condition
\[
           y\ge C_s,\qquad y\ge a\sqrt{l\log(2g)},\qquad a>0           \tag{5}
\]
for a sufficiently large \(C_s\) and fixed \(a\), the following bounds hold.
In (5) take \(C_s\) large enough for (2) and the absorption below, depending only on \(s\).

* \(M=O(1)\), and \(\int\log\max(|B_i|,|DP|)\,d\nu=O(1)\) for every \(i\).
* Every primitive integer denominator of \(A_i/P\) in lowest terms divides a nonzero integer polynomial of bounded length.
There is an \(\eta>0\) such that every integer divisor of such a denominator has measure zero or at least \(\eta\).
* If \(0<m(P)<\eta\), every primitive positive measure irreducible factor of \(P\) divides every \(B_i\) with at least its full multiplicity in \(P\).
In particular for irreducible \(P\) there is a uniform positive gap above zero.

The constants in these consequences depend only on \(s,H\) and, for (5), \(a\).
The gap uses the [bounded length divisor theorem at its indicated source scope](Yin_C_G0345_v1004.md#source).
No bound on the ratio \(n_s/q\) is assumed.

<a id="rows"></a>
## An integral estimate with arbitrary relative positions

We will use the following consequence of [C345 v333](Yin_C_G0345_v333.md#model).
For each fixed number \(k\ge1\) of nonzero integer polynomials \(C_i\) of degrees at most \(g\ge1\), and integer shifts \(p_i\) with pairwise distances at least \(K_k g\), there is a bound
\[
        \int\log\max_i|C_i|\,d\nu
                \ll_k 1+m\left(\sum_i z^{p_i}C_i\right)               \tag{6}
\]
for a sufficiently large \(K_k\).
We allow Laurent shifts, which do not affect the circle measure.
No constant in (6) depends on the measure of the sum.

We argue by induction on \(k\), starting with equality before adding one for a single term.
Otherwise, failure gives a sequence with minimum distance divided by \(g\) tending to infinity and ratio of the two sides tending to infinity.
Shift the first starting index to zero and let the last be \(N\).
On a subsequence group the terms with the same limit \(p_i/N\).
There are at least two groups with distinct limits \(\lambda_j\), including zero and one.
Write \(Z_j\) for the subtotal in group \(j\) and \(Z=\sum_j Z_j\).
All supports are disjoint eventually, and the support of \(Z_j\) lies in \(\lambda_jN+[-o(N),o(N)]\).

As in [the integral row argument](Yin_C_G1004_v14.md#rows), write \(\lambda_j=u_j\cdot\beta\) with distinct fixed integer vectors \(u_j\) and rationally independent coordinates of \(\beta\).
Use a basis of the rational span of the limits divided by a common denominator of their coordinates.
Round \(N\beta\) to \(q_N\), remove \(z^{u_j\cdot q_N}\) from each subtotal and divide the resulting Laurent polynomials by their joint gcd \(G\) including content, normalized to least exponent zero.
The primitive rows are supported in \([-d_N,d_N]\) with \(1\le d_N=o(N)\) by additivity of both extreme exponents.
Their diagonal sum has measure \(\mu=m(Z)-m(G)\ge0\).

For the independent torus mean \(I\) in the model of C345 v333, its [fixed clipping estimate](Yin_C_G0345_v333.md#diagonal) gives
\[
                         I\le\mu+O(1)+O(d_N/N)\,I .
\]
This is the estimate there at clipping level \(1/2\), before specializing to bounded \(\mu\).
Its [comparison of clipped integrals](Yin_C_G0345_v333.md#clipped) has no coefficient size hypothesis.
Thus \(I\le 2\mu+O(1)\) eventually.
The same coefficient extraction in the fixed independent variables and restoration of \(G\) give
\[
               \int\log\max_j |Z_j|\,d\nu
                          \le I+O(1)+m(G)\ll 1+m(Z).
\]
The constants here may depend on the chosen limits, which are fixed on the subsequence.
In particular \(0\le m(Z_j)\ll 1+m(Z)\).
Apply induction inside each group to obtain
\[
       \int\log\!\left(\max_{i\text{ in } j}|C_i|/|Z_j|\right)d\nu
                                      \ll_k 1+m(Z_j).
\]
The integrand is at least \(-\log k\) almost everywhere by the triangle inequality, so the positive part has the same upper bound up to \(\log k\).
Pointwise \(\log\max_i|C_i|\) is at most \(\log\max_j|Z_j|\) plus the sum of these positive parts.
This contradicts the diverging ratio on the chosen subsequence, proving (6).

<a id="energy"></a>
## Averaging the numerator logarithms

Assume \(y>\max(2,K_s)\).
The proof in [C1007 v2](Yin_C_G1007_v2.md#descent) uses only \(q>2g\) for descent, primitivity and integrality.
Indeed products of the original denominators give a presentation of degrees at most \(g\), and cross multiplication of any two such presentations gives a relation on disjoint intervals of width \(2g\).
The resulting uniqueness of all ratios permits rational row reduction and the separated coefficients of \(DP\) give the integral \(B_i\).
In particular \(\deg D,\deg B_i\le g\).

Let \(J\) be the gcd of the \(B_i\) including content.
Since \(J\) divides \(DP\) and shares no nonconstant factor with \(D\), primitivity of \(D\) and [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) give \(J\mid P\) integrally.
Put \(C_i=B_i/J\), so
\[
            \sum_i z^{n_i} C_i=D(P/J),\qquad \gcd(C_1,\ldots,C_s)=1 .
\]
They have no common complex zero.
For independent Haar unit phases \(u_1,\ldots,u_s\) write
\[
 Q_u(z)=\sum_i u_i C_i(z),\qquad
 I=\mathbb E_u m(Q_u),\qquad e=\max_i\deg C_i\le g.
\]
At every complex point \(x\),
\[
 \log\max_i|C_i(x)|\le \mathbb E_u\log|Q_u(x)|
                      \le\log s+\log\max_i|C_i(x)|.
\]
For the lower bound integrate the phase of a largest coefficient first by the circle formula for a linear polynomial.
The logarithms are integrable since the positive parts are bounded at each fixed \(x\) and the displayed lower bound is finite.
On the unit circle the positive parts are uniformly bounded for the given list, and \(\max_i |C_i|\) has positive minimum.
Thus Fubini and (6) give
\[
              0\le I\ll_s 1+H+M .                                    \tag{7}
\]
The lower bound follows also by retaining one integral \(C_i\).

Write \(w(x)=x/\max(1,|x|)^2\).
Outside a null set \(Q_u\) has degree \(e\).
For \(j\ge1\) set
\[
                    v_j=\mathbb E_u\sum_{Q_u(x)=0}w(x)^j.
\]
Then
\[
                 \sum_{j\ge1}|v_j|^2/j\le 2eI.                         \tag{8}
\]
For \(e=0\) the list of roots is empty.
For positive \(e\), the resultant of \(Q_u,Q_{u'}\) in \(z\) for independent parameter vectors is a nonzero integer polynomial in the parameters.
Indeed choose any full degree member and choose a second full degree member avoiding its finitely many roots, since no root is common to all the \(C_i\).
The prohibited choices are finitely many proper hyperplanes.
Its mean logarithm is nonnegative by the circle formula applied successively to leading coefficients in each parameter.
This also gives integrability, since the positive part is bounded and nonzero polynomial zero sets on the torus have measure zero by successive one-variable slicing.
The same reasoning applies to the leading coefficients of \(Q_u\).
Apply the [independent resultant calculation](Yin_C_G0345_v331.md#energy) to the two parameter vectors.
In detail, for \(0<\tau<1\) and any \(x,x'\),
\[
       |1-\tau w(x)\overline{w(x')}|\ge
                  \frac{\sqrt\tau\,|x-x'|}
                       {\max(1,|x|)\max(1,|x'|)} .
\]
Summing the negative logarithm over cross pairs and averaging gives
\[
             \sum_{j\ge1}\tau^j|v_j|^2/j
                  \le 2e I-\mathbb E\log|\operatorname{Res}(Q_u,Q_{u'})|
                                      -(e^2/2)\log\tau .
\]
Indeed the absolutely convergent logarithm series and independence yield the squares, and the leading coefficients in the resultant complete the two measures.
Letting \(\tau\) increase to one proves (8).

<a id="places"></a>
## A joint estimate at all roots carrying positive measure

Put \(n=\deg D^\circ\le g\) and \(\rho=\exp(-1/g)\).
Take an irreducible factor \(f\mid D^\circ\) and the largest \(i\) with \(f\nmid C_i\).
For every root \(\alpha\) of \(f\) we have
\[
                 0\ne C_i(\alpha)
                   =-\sum_{j<i}\alpha^{n_j-n_i} C_j(\alpha).
\]
Here \(\alpha\ne0\) and \(i>1\).
At an archimedean embedding use the identity for \(|\alpha|>1\) and direct evaluation otherwise.
This gives
\[
       \log |C_i(\alpha)|+q\log^+|\alpha|
                     \le\log s+\mathbb E_u\log|Q_u(\alpha)|.
\]
At a finite place \(v\), integrality of all \(C_j\) gives
\(\log|C_i(\alpha)|_v+(q-g)\log^+|\alpha|_v\le0\) by the same two choices.
The degree allowance \(g\) is needed here for a nonmonic \(f\).
Use the [product formula and absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) on the field of one root, counting each complex embedding separately and finite places with their local degrees.
Summing over \(f\) with multiplicity gives
\[
       (q-g) M
       \le n\log s+
            \sum_{D^\circ(\alpha)=0}
                  \big(\mathbb E_u\log|Q_u(\alpha)|-g\log^+|\alpha|\big).
                                                                         \tag{9}
\]
Indeed the sum of the positive logarithms over all places with these weights is \(m(f)\), and \(C_i(\alpha)\ne0\) permits the product formula.

For each \(\alpha\) the reflected pair inequality above with \(\tau=\rho^2\) gives
\[
 \log |Q_u(\alpha)|-g\log^+|\alpha|
   \le m(Q_u)+e/g+
         \sum_{Q_u(x)=0}\log |1-\rho^2 w(\alpha)\overline{w(x)}| .
\]
Average, sum over \(\alpha\) and use Cauchy–Schwarz on the logarithm series.
By (8) and the [squarefree layer estimate](Yin_C_G0345_v987.md#layers) with \(d=g\) on the primitive \(D^\circ\) we get
\[
 \begin{aligned}
      (q-g) M
           &\le n(\log s+ I+1)+\sqrt{2g I\, E_g(D^\circ)},\\
      E_g(D^\circ)
           &=\sum_{j\ge1}\frac{\rho^{2j}}j
                          \left|\sum_{D^\circ(\alpha)=0}w(\alpha)^j\right|^2
             \le n\big(2M+n/g+l\log(2g)\big).
 \end{aligned}                                                         \tag{10}
\]
In the first line the second factor in Cauchy–Schwarz can use the full series (8), since \(\rho^{4j}\le\rho^{2j}\).
These estimates include \(n=0\) by empty sums.
In particular
\[
          y M\ll_s 1+H+M+\sqrt{(1+H+M)l\log(2g)},                      \tag{11}
\]
which proves (2).

<a id="thresholds"></a>
## Separation thresholds and divisors

Take \(C_s\) large enough to absorb the linear term in \(M\) on the right in (11) and to ensure \(y>\max(2,K_s)\).
Under (5) division by \(y\) then gives
\[
           M\ll_s (1+H)/y+a^{-1}\sqrt{1+H+M},
\]
so \(M\ll_{s,H,a}1\).
In general \(l\le M/m_g\) by additivity of the measure on the positive measure factors.
Thus (11) gives
\[
        yM\ll_s 1+H+M+\sqrt{(1+H)M R_g}+M\sqrt{R_g}.
\]
As \(m_g\le\log 2\), we have \(R_g\ge1\).
Taking \(y\ge C\sqrt{R_g}\) with \(C\) sufficiently large depending on \(s\) absorbs both linear terms.
After division by \(y\), bound the term in \(\sqrt M\) by \(M/2+O_s((1+H)R_g/y^2)\).
This proves the quantitative bound in (3).
In particular \(M\le1\) if \(C\) is sufficiently large in terms of \(s,H\).

In either case of bounded \(M\), apply (6) to the original \(B_i\).
Since \(|DP|\le s\max_i|B_i|\) on the circle, we obtain
\[
           \int\log\max(|B_i|,|DP|)\,d\nu
               \le\log s+\int\log\max_j |B_j|\,d\nu
               \ll_s 1+H+M .                                         \tag{12}
\]
The finite coefficient contributions for this pair in the joint height are nonpositive by integrality.
The [bounded length multiple theorem](Yin_C_G0904_v309.md#statement) for the reduced Laurent denominator of \(B_i/(DP)=A_i/P\) therefore gives the asserted integer multiple, by clearing Laurent powers and restoring any necessary power of \(z\).
The same bound for its divisors follows by divisibility, and the [divisor gap](Yin_C_G0345_v1004.md#statement) supplies \(\eta>0\), decreased to at most \(\log2\) for the content.
The argument for the gap has the [verification limits of that theorem](Yin_C_G0345_v1004.md#source).
Every positive measure primitive irreducible factor of \(D\) occurs in one of these denominators, since some \(B_i\) is coprime to that factor.
When \(M\le1\), the lower bound for such a factor depends only on \(s,H\) by (12).
Increase \(C(s,H)\) once more so that the estimate in (3) gives \(M<\eta\) for this last bound.
There is then no such factor.
Primitivity and the [zero measure characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) prove the remaining conclusion of (3).

If \(0<m(P)<\eta\), any irreducible factor of positive measure would violate the same gap if any copy remained in any reduced denominator.
Thus it must divide every \(B_i\) with its full multiplicity in \(P\).
For irreducible nonconstant \(P\) with positive measure, this is impossible because
\(\deg P\ge n_s-\deg D\ge q-g>g\) by the last disjoint interval.
This proves the gap.

Finally
\[
                 m_g\gg \left(\frac{\log\log(3g)}{\log(3g)}\right)^3 .
\]
Indeed if \(m_g<\log2\), a minimizing polynomial has a positive measure irreducible factor of the same measure, with both endpoints of modulus one.
Take the monic sign.
This polynomial is squarefree with no root of unity.
The [discriminant deficit bound](Yin_C_G0933_v245.md#statement) and its nonzero integral discriminant give
\[
                m_g^{-1/3}\log(1/m_g)\ll \log g+4.
\]
Writing \(u=m_g^{-1/3}\), the inequality \(u\log u\ll\log(3g)\) gives \(u\ll\log(3g)/\log\log(3g)\) by separating \(u\le\sqrt{\log(3g)}\) from larger \(u\).
Bounded values of \(g\) can be included by decreasing the constant.
The case \(m_g=\log2\) is immediate.
This proves (4).

<a id="scope"></a>
## What separation is used

The integral comparison (6) needs only a sufficiently large constant multiple of \(g\).
The loss in (10) arises in the energy of the positive measure part of \(D\).
For bounded multiplicity there the sufficient separation in (5) grows only as \(b\sqrt{\log(2b)}\) at fixed \(s\).
The position of the final shift can be arbitrarily large compared with \(q\).
The proof gives neither a bound on \(M\) at all fixed ratios \(q/g>2\) nor a supply of these representations for arbitrary small measure inputs.

## Assessment history

### Decision almost-linear-separation

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:52 |
| status | proved |
| reason | I adopt (1)–(12) after R2995. I checked the induction over arbitrary relative positions in (6), the gain from using the row degree in the independent resultant, the finite place allowance in (9) and the two absorptions in (11). The bounds for the measure of the denominator use no bounded length gap. The stronger zero measure conclusion and the gap and multiplicity statements retain the source limitations of C345 v1004. The proof does not cover every fixed ratio between separation and degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1007 v3](#statement) | Almost linear separation for a fixed number of monomial shifts of rational functions, with a second threshold involving the actual nontorsion multiplicity. |
| argument | [Arbitrary relative positions](#rows) | Bound on the integral of the largest coefficient polynomial. |
| argument | [Phase average](#energy) | Energy of the averaged roots of integral linear combinations with random phases. |
| argument | [Denominator evaluations](#places) | Product formula on the last nonzero numerator and a joint energy bound. |
| argument | [Consequences](#thresholds) | Absorbing the denominator measure and using the divisor gap at bounded height. |
| argument | [Separation and degree](#scope) | The remaining restrictions on spacing and the supply of representations. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1007 v2](Yin_C_G1007_v2.md#descent) | Unique primitive integral presentation. |
| dependency | [C345 v333](Yin_C_G0345_v333.md#model) | Fixed clipping comparison with varying diagonal measure. |
| dependency | [C1004 v14](Yin_C_G1004_v14.md#rows) | Passage to primitive integral rows in the limiting directions. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integer factors and content. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#energy) | Reflected distance and independent resultant. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product formula, absolute height and zero measure criterion. |
| dependency | [C345 v987](Yin_C_G0345_v987.md#layers) | Energy of a polynomial with repeated factors. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Bounded length multiple of a reduced denominator. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#statement) | Positive gap for divisors. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#source) | Scope of that gap input. |
| dependency | [C933 v245](Yin_C_G0933_v245.md#statement) | Lower bound using the discriminant deficit. |
| review | [R2995](../audits/reviews/Yin_R_G2995_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-almost-linear-separation)
