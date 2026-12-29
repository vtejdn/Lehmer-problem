---
author: Yin
---

# A uniform bound on the length of an integral trace in terms of a common denominator

<a id="statement"></a>
## Separate sums of all degrees

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate studying both endpoint signs obtained [an exponential lower bound](Yin_C_G0985_v7.md#statement) for large squared mass.
Here I use a second moment of the orbit sums to control the remaining regime without bounding the number of entries.

Use the [trace polynomial](Yin_C_G0985_v1.md#product) \(F\) of length \(n\ge3\), of either parity.
Assume real parameters with \(1<|a_0|\le2\), \(|a_i|\le1\) otherwise, and write \(E=\sum_i a_i^2\).
Let \(G\) be the dihedral group of \(I=\mathbb Z/n\mathbb Z\).
Suppose \(q\ge1\) is an integer with
\[
             q A(S)\in\mathbb Z,\qquad
             A(S)=\sum_{g\in G}\prod_{i\in S}a_{g(i)}
                       \qquad(S\subseteq I,\ |S|\text{ even}).         \tag{1}
\]
Put \(L(F)=\sum_j|[z^j]F|\).
There is an absolute \(C\) such that
\[
                             \log L(F)\le C(E+\log q).                 \tag{2}
\]

Suppose in addition \(F\in\mathbb Z[z]\), \(F(1)\ne0\), and at most one ordinary parameter has absolute value one.
Then for an absolute \(C'>0\),
\[
                     L(F)\le (2q)^{C'},\qquad
                     m(F)=0\quad\text{or}\quad m(F)\ge(2q)^{-C'},       \tag{3}
\]
where \(m\) is total logarithmic Mahler measure.
This allows all lengths, real coefficients in the matrices, zero entries and repetitions, and either sign at one.
If instead we allow up to \((1-\gamma)E\) ordinary endpoints for fixed \(0<\gamma<1\), the same result holds with \(C'\) depending only on \(\gamma\).

<a id="frequency"></a>
## Bounded Fourier sums of the entries

Write
\[
  \mathcal P(x)=\sum_{|S|\ {\rm even}} A(S)\prod_{i\in S}x_i
     =\tfrac12\sum_{g\in G}\sum_{\tau=\pm1}\prod_{i\in I}(1+\tau x_i a_{g(i)}).
\]
Its degree \(D\) is \(O(E+\log q)\).
Indeed the [arithmetic-geometric mean estimate](Yin_C_G0985_v3.md#degree) gives \(1/q\le 2E(E/D)^{D/2-1}\) when \(D\ge2\).
For \(D\ge 2E\) this implies \(D\ll\log(2Eq)\).
For real \(|x_i|\le1\) set \(p_x(t)=\mathcal P(tx)\).
Then on \(t=\mathrm i u\), \(-1\le u\le1\), we have \(|p_x(t)|\le 2n e^{E/2}\).
Hence
\[
  \left|[t^2]p_x(t)\right|\ll n e^{E/2}(1+D)^3 .
\]
Indeed \(p_x(\mathrm i\sin\theta)\) is a trigonometric polynomial with frequencies of modulus at most \(D\).
Each Fourier coefficient is bounded by the supremum, and its second derivative at zero recovers \(-2[t^2]p_x(t)\).

For \(h\in I\) put \(s_h=\sum_{i\in I}a_i e^{2\pi\mathrm i h i/n}\).
Use \(x_i=\cos(2\pi h i/n)\) and then \(x_i=\sin(2\pi h i/n)\).
Their two quadratic coefficients add to \(n(|s_h|^2-E)\), because
\[
       [t^2]p_x(t)=\tfrac12\sum_g
            \left(\left(\sum_i x_i a_{g(i)}\right)^2-\sum_i x_i^2 a_{g(i)}^2\right)
\]
and the Fourier modulus is unchanged by each permutation in \(G\).
Consequently
\[
                \max_h |s_h|^2\ll e^{E/2}(1+D)^3 .                    \tag{4}
\]

<a id="moment"></a>
## Squaring the orbit sums

For \(g\in G\) write \(b_g=\sum_i a_i a_{g(i)}\), \(c_g=\sum_i a_i^2 a_{g(i)}^2\).
Summation over the two types of motion gives
\[
   \sum_g c_g=2E^2,\qquad
   \sum_g b_g^2=\frac{2}{n}\sum_h |s_h|^4\le 2E\max_h |s_h|^2.         \tag{5}
\]
Indeed the Fourier sums in the translation parameter of the correlations for \(i\mapsto j+i\) and \(i\mapsto j-i\) are \(|s_h|^2\) and \(s_h^2\) respectively, so (5) follows from orthogonality.

Expanding the squares and changing indices by the first of the two permutations gives
\[
  \sum_{\substack{|S|>0\\ |S|\ {\rm even}}} A(S)^2
    =2n\sum_g
      \left(\frac12\sum_{\tau=\pm1}\prod_i(1+\tau a_i a_{g(i)})-1\right).
\]
Each summand in parentheses is bounded above by \(C_1 e^{C_1 E}(b_g^2+c_g)\) for an absolute \(C_1\).
Indeed if any \(|a_i a_{g(i)}|\ge1/2\), we have \(c_g\ge1/4\) and each absolute product is at most \(\exp(\sum_i |a_i a_{g(i)}|)\le e^E\).
Otherwise all factors are positive and \(1+x\le e^x\) gives the upper bound \(\cosh b_g-1\le b_g^2 e^E\), since \(|b_g|\le E\).
Thus (4) and (5) show that
\[
          \sum_{\substack{|S|>0\\ |S|\ {\rm even}}}|A(S)|
           \le q \sum_{\substack{|S|>0\\ |S|\ {\rm even}}} A(S)^2
           \ll q n e^{O(E)}(1+D)^3.                                  \tag{6}
\]

Every even set of changes in a [cyclic binary word](Yin_C_G0985_v1.md#product) specifies exactly two complementary words.
The sum of their two powers of \(z\) depends only on the orbit of the set, by [the dihedral action](Yin_C_G0985_v1.md#reflection).
Average the expansion over that action, replacing the product for each \(S\) by \(A(S)/(2n)\).
The empty set contributes the constant and leading terms.
Hence
\[
        L(F)\le 2+\frac1n\sum_{\substack{|S|>0\\ |S|\ {\rm even}}}|A(S)|.
\]
Together with (6) and \(D\ll E+\log q\) this gives (2).

<a id="gap"></a>
## Positive measure with an integral trace

Under the extra assumptions of (3) we have \(|F(1)|\ge1\).
We may negate the whole list to put \(a_0\) below \(-1\), as only even products occur.
For \(E\ge2\) a single ordinary endpoint meets the stated proportion restriction with \(\gamma=1/2\).
Use the [high degree denominator bound](Yin_C_G0985_v7.md#statement) with \(\alpha=1/2\).
It gives \(E\ll_\gamma 1+\log q\), absorbing the bounded range into the constant.
Thus (2) proves the length bound, and the number of nonzero coefficients is at most \(L(F)\).
The [support bound for integral polynomials](Yin_C_G0345_v163.md#statement) gives (3) after increasing \(C'\).

For example, the [two-point denominator](Yin_C_G0985_v2.md#budget) in odd length under the two field choices and pairwise coprimality there can serve as \(q\) in (1).
Thus the absolute gap for bounded two-point denominator in that setting also covers positive values at one, composite lengths and zero entries.
The [full rational formulation](Yin_C_G0985_v5.md#test) supplies no such upper bound.
Even at fixed small measure the [prime length test](Yin_C_G0985_v6.md#statement) exhibits the cost of requiring nonzero entries everywhere.
The lower bound (3) allows unbounded denominators and does not settle the gap.

## Assessment history

### Decision length

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:55 |
| status | proved |
| reason | I accept the length estimate and the power bound for positive logarithmic measure. Version 7 now supplies the required squared mass bound. The two-point application retains the stated field and coprimality hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every length at least three, both signs, real lists, all common denominators in (1), both endpoint allowances and the constants in (2) and (3). |
| argument | [Fourier bound](#frequency) | All degrees including zero, imaginary segment, quadratic extraction and every frequency in (4). |
| argument | [Second moment](#moment) | Both correlations, multiplicities and product estimates in (5) and (6), word average and (2). |
| argument | [Gap](#gap) | All hypotheses and uniformity of (3), the two-point consequence and both comparisons. |
| dependency | [Trace](Yin_C_G0985_v1.md#product) | Ordered product, cyclic words, leading and constant coefficients for the enlarged range. |
| dependency | [Reflection](Yin_C_G0985_v1.md#reflection) | Edge and vertex actions for both parities, multiplicities and the two field conventions. |
| dependency | [Two-point sums](Yin_C_G0985_v2.md#budget) | Clearing all even sums by R under pairwise coprimality in odd length, independently of the sign. |
| dependency | [Degree](Yin_C_G0985_v3.md#degree) | Arithmetic-geometric mean bound with nonzero sums of modulus at least the reciprocal of q. |
| support | [Rational test](Yin_C_G0985_v5.md#test) | Scope of (5) and absence of an upper bound on the separate denominators. |
| support | [Prime length](Yin_C_G0985_v6.md#statement) | Nonzero entries, two fields, at most one ordinary endpoint, endpoint magnitude and both denominator tests. |
| support | [Symmetric sums](Yin_C_G0985_v6.md#application) | Passage from a common orbit denominator to the two tests with the factor 2n. |
| dependency | [Large mass](Yin_C_G0985_v7.md#statement) | Application of (2) with cutoff one half and a nonzero integral endpoint value, for both endpoint allowances. |
| dependency | [Support](Yin_C_G0345_v163.md#statement) | Full one-variable integral input with arbitrary degree, coefficients and multiplicities, using (1) only. |
| support | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm of total Mahler measure including circle zeros. |
| review | [R2718](../audits/reviews/Yin_R_G2718_v1.md#finding) | Independent check of the Fourier calculation, both correlations, the normalized orbit count and the now resolved large mass input. |

## Current assessment

[Selected decision](#decision-length)
