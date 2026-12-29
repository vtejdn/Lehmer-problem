---
author: Yin
---

# An absolute bound on the number of small lines in a Laurent polynomial pencil

<a id="statement"></a>
## Arbitrary algebraic coefficients, targets and dimensions

On 29 December 2026 UTC I investigated [complete inverse images](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [many-line estimate in one variable](Yin_C_G0976_v1.md#statement) depends on the field degree.
Here we obtain absolute constants in any number of variables.
This requires allowing a small nonzero height for the parameter in the exceptional pencils.

Let \(U,V\) be independent Laurent polynomials in \(r\ge1\) variables \(X\) over any number field \(K\), coprime over \(\overline{\mathbb Q}\).
Write \(\mathcal P=\operatorname{span}_K\{U,V\}\).
Take \(n\) distinct lines in \(\overline{\mathbb Q}\mathcal P\), represented by \(P_1,\ldots,P_n\).
With [absolute logarithmic Mahler height](Yin_C_G0904_v285.md#statement) \(\mathfrak m\) put
\[
             M=\frac1n\sum_{i=1}^n\mathfrak m(P_i),\qquad
             W=U(X)V(Y)-V(X)U(Y)
\]
where \(Y\) is a second copy of \(X\).
The height of each line is independent of the chosen representative, and \(\mathfrak m(W)\) is independent of the chosen basis.
Use natural logarithms and probability Haar measures.

There are absolute \(c>0\) and \(N\ge3\) such that if \(n\ge N\) and \(M<c\), then
\[
 \boxed{\quad
   \mathcal P=X^a\operatorname{span}_K\{1+\xi X^{2b}, X^b\},\qquad
   \mathfrak m(W)=h(\xi)\le \frac n{n-1}M .\quad}                     \tag{1}
\]
Here \(a,b\in\mathbb Z^r,\ b\ne0,\ \xi\in K\), and \(h\) is [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), including \(h(0)=0\).
For a pencil of this form the minimum of \(M\) over \(n\) distinct lines is exactly \((1-1/n)h(\xi)\).
In particular, arbitrarily many lines of height zero occur exactly for (1) with \(\xi\) zero or a root of unity.

<a id="one"></a>
## Passing from many lines to the determinant

First take one variable, temporarily allowing a common factor of \(U,V\).
We show that there are absolute \(c_0>0,\ N_0\ge3,\ C_0>0\) such that
\[
            n\ge N_0,\quad M<c_0
    \quad\Longrightarrow\quad
            \mathfrak m(W)\le 2M+C_0\frac{\log(2n)}n .               \tag{2}
\]
At least \(n/2\) lines have height at most \(2M\), by nonnegativity.
Clear negative powers by the same monomial and divide the entire pair by the polynomial gcd.
This preserves independence and distinctness of the lines and does not increase their costs, by additivity and nonnegativity.
After reduction just one line in the entire pencil vanishes at zero, since there is no common root there.
Drop this line if present in the chosen set.
Over a field containing the data normalize a generator of the vanishing line to \(V_0=z^d C(z)\) with \(d\ge1,\ C(0)=1\).
Normalize a remaining chosen representative \(U_0\) to constant one.
The other remaining chosen lines have representatives \(U_0-y_i V_0\), with distinct nonzero \(y_i\).
The full remaining set includes the target zero by the choice of \(U_0\).

In one variable the cost equals the [sum of root heights](Yin_C_G0975_v2.md#height) including multiplicities.
Take \(2c_0\) at most the positive threshold of [C976 v5, (1)](Yin_C_G0976_v5.md#statement), and \(N_0\) large enough for \(n/2-1\) lines there.
The quotient \(U_0/V_0\) then has a presentation with at most an absolute number of terms.
The original quotient \(U/V\) is a fractional linear change of this quotient, so has a presentation with the union of supports bounded by that same number.
The common factor removed earlier cancels in the ratio.
Apply the [alternating determinant estimate of C976 v3](Yin_C_G0976_v3.md#statement) to the original pair and the full set of \(n\) lines.
It allows common factors and arbitrary targets and gives (2).

<a id="specialization"></a>
## Two independent circle variables

For each fixed input in \(r\) variables use the integer vector \(p=(1,m,\ldots,m^{r-1})\), as \(m\to\infty\), and substitute
\[
                    X_j=z^{p_j},\qquad Y_j=w^{p_j}.
\]
The exponents in each support union are separated for large \(m\).
Thus the two specialized coefficient rows remain independent, the directions are still distinct, and the finite maxima are unchanged, including those of \(W\) in the two groups.
There is no need to preserve coprimality since (2) allows common factors.

The complex logarithmic means converge for \(P_i\) by [the argument of C975 v5](Yin_C_G0975_v5.md#torus), a case of [Boyd–Lawton specialization](../audits/literature/IL13/readme.md#specialization).
For \(W\) use the product of two independent circle probabilities.
The images converge weakly to torus probability because each nonconstant character has a nonzero frequency in at least one group eventually.
Apply this to the continuous truncations of the log modulus from below.
The [uniform sublevel bound of C904 v276, (5)](Yin_C_G0904_v276.md#sublevel) after scaling one nonzero coefficient to modulus one gives an integrable exponential bound on the negative tail, with constants allowed to depend on this fixed polynomial and embedding.
The number of terms is bounded and the chosen coefficient is unchanged.
Hence the logarithmic means converge also for \(W\).
We may sum over all embeddings of a fixed field containing the input.

For \(M<c_0\) the specialized average is eventually less than \(c_0\).
Thus (2) passes to the limit with the same absolute constants.
Choose \(c\le c_0\) with \(2c\le c_*/2\) and \(N\ge N_0\) so large that \(C_0\log(2n)/n<c_*/2\) for \(n\ge N\), using the absolute threshold in [C976 v6](Yin_C_G0976_v6.md#statement).
For the original coprime pair we obtain (1) by [the binomial classification](Yin_C_G0976_v6.md#mixed), [the character reduction](Yin_C_G0976_v6.md#character) and [the finite symmetries](Yin_C_G0976_v6.md#symmetries) there.
The [cost formulas and their attainment](Yin_C_G0976_v6.md#costs) give all the assertions about the minimum, using [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001) for the zero case.

<a id="relative"></a>
## Complete inverse images over any coefficient field

In particular let \(\alpha\) have relative degree \(n\ge N\) over \(K\).
The \(n\) conjugates of \(U-\alpha V\) give distinct lines of the same height by independence and conjugation invariance.
Consequently
\[
           \mathfrak m(U-\alpha V)<c\quad\Longrightarrow\quad
           \text{(1) with }M=\mathfrak m(U-\alpha V).
\]
There is no height restriction on \(\alpha\) and no relation required between the field degrees beyond this relative degree condition.
The coefficient \(\xi\) in (1) cannot in general be restricted to roots of unity and zero.
For example \(K=\mathbb Q(2^{1/j})\) and \(\xi=2^{1/j}\) give \(h(\xi)=(\log 2)/j\).
There are arbitrarily many lines of this height by the same cost formulas, yet \(\mathfrak m(W)>0\).
The simple choice of \(j\to\infty\) works because the coefficient field degree is unrestricted.

Outside the displayed form for the pencil, any product \(F\) of \(n\ge N\) distinct directions, with arbitrary positive integer multiplicities, has
\[
           \mathfrak m(F/Q)\ge cn-\mathfrak m(Q)
\]
for every nonzero Laurent factor \(Q\).
This follows from (1), additivity and nonnegativity.
A small value for just one factor does not supply an upper bound for the rest of the product.

## Assessment history

### Decision absolute

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:50 |
| status | proved |
| reason | I accept the absolute classification, its sharp height minimum and the consequences for complete inverse images. The one-variable determinant estimate allows common factors before passing to two independent circles, and the field of definition survives the classification. The bibliographic additions to C904 v276 leave the sublevel estimate unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v7 statement](#statement) | All quantifiers, normalizations, exceptional form, (1), minimum and zero-height equivalence. |
| argument | [C976 v7 one variable](#one) | Reduction, size of the selected list, zero target, support after a basis change and (2) for the original pair and all directions. |
| argument | [C976 v7 specialization](#specialization) | Finite maxima, weak convergence, both logarithmic tails, absolute constants, classification and sharp costs. |
| argument | [C976 v7 relative degree](#relative) | All conjugates, field degrees, positive small parameters, multiplicities and the bound after division. |
| support | [C976 v1 comparison](Yin_C_G0976_v1.md#statement) | Degree-dependent constants and the stronger parameter restriction in the one-variable comparison only. |
| dependency | [C904 v285 height](Yin_C_G0904_v285.md#statement) | Definition (1), extension of fields, scaling, Laurent units, additivity and nonnegativity. |
| dependency | [Smy08 height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, §1, primitive polynomial, local weights, height of zero and positive radicals. |
| dependency | [C975 v2 roots](Yin_C_G0975_v2.md#height) | Formula (2), actual degree, multiplicities, constants and conjugation invariance. |
| dependency | [C976 v5 small lines](Yin_C_G0976_v5.md#statement) | The normalized coprime pair, zero target, strict maximum cost, absolute constants and bounded presentation. |
| dependency | [C976 v3 determinant](Yin_C_G0976_v3.md#statement) | Inequality (1) with arbitrary algebraic directions, common factors and the union of supports. |
| dependency | [C975 v5 torus](Yin_C_G0975_v5.md#torus) | Separation, character convergence, continuous truncations and fixed-input tails for individual lines. |
| support | [IL13 comparison](../audits/literature/IL13/readme.md#specialization) | Theorem 1.1, p. 759, attribution of the single-polynomial limit only. |
| dependency | [C904 v276 sublevels](Yin_C_G0904_v276.md#sublevel) | Translation induction in (5) for complex coefficients and integrated tails in varying dimension. |
| dependency | [C976 v6 statement](Yin_C_G0976_v6.md#statement) | Absolute threshold for the original pair, the span over \(K\), (1)–(3) and equality over algebraic lines. |
| dependency | [C976 v6 mixed factors](Yin_C_G0976_v6.md#mixed) | Rank, exclusion of separate factors and uniformity of the term bound. |
| dependency | [C976 v6 character](Yin_C_G0976_v6.md#character) | Primitive direction, descent to \(K(t)\) and the common Laurent unit. |
| dependency | [C976 v6 symmetries](Yin_C_G0976_v6.md#symmetries) | Signed exponents, generic degree, rotation group, inversion and descent of the parameter. |
| dependency | [C976 v6 costs](Yin_C_G0976_v6.md#costs) | Binomial heights, both parameter cases, lower bound and arbitrarily many equality lines. |
| dependency | [Smy08 Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Preprint v2, p. 322, measure one for the primitive irreducible minimal polynomial, including zero. |
| review | [R2654](../audits/reviews/Yin_R_G2654_v1.md#finding) | Isolated independent review of the entire result, the proof and the direct inputs, including the two-circle limit and the source of the threshold. |

## Current assessment

[Selected decision](#decision-absolute)
