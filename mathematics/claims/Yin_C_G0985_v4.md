---
author: Yin
---

# Which real reciprocal polynomials occur as traces with one exceptional parameter?

<a id="statement"></a>
## The exact range and the choice of parameters

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [cyclic product](Yin_C_G0985_v1.md#product) gives an upper bound on the measure by varying one real parameter.
Here we invert this construction, allowing either sign, even or odd length and any number of roots off the circle.
The input to the inversion is [the minimum for a summand of a reciprocal polynomial](Yin_C_G0980_v2.md#minimum).

Let \(P\) be monic, real and reciprocal of degree \(n\ge2\).
Use \(R_j U=z^jU(1/z)\), the [total Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(M\), its natural logarithm \(m\), and \(\mu=m(P)\).
Put \(r=n-1\).
Fix a real \(t\) with \(|t|>1\).
There are real \(a_1,\ldots,a_r\) with \(|a_i|<1\) such that
\[
 P(z)=\operatorname{tr}\left(L(t,z)\prod_{i=1}^r L(a_i,z)\right),
 \qquad L(a,z)=\begin{pmatrix}1&az\\ a&z\end{pmatrix}                   \tag{1}
\]
if and only if
\[
                          |t|>\cosh\mu.                                 \tag{2}
\]
The product is ordered from left to right with increasing indices.
There is no sign condition on \(P(1)\).

More precisely, for fixed \(P,t\) the lists in (1) correspond bijectively to the real polynomials
\[
             \deg Q\le r,\qquad Q+R_n Q=P,\qquad M(Q)<|t|.             \tag{3}
\]
For every list one has the additional bound
\[
       (t^2-1)\prod_{i=1}^r(1-a_i^2)\le t^2-M(Q)^2
                                         \le t^2-\cosh^2\mu .           \tag{4}
\]
If a subfield \(K\) of the real numbers contains \(t\) and the coefficients of \(P\), then under (2) we can take \(Q\) over \(K\).
All the resulting parameters together have degree over \(K\) at most
\[
              \binom{r-1}{\lfloor(r-1)/2\rfloor}.
\]
The proof identifies a single positive number generating that extension.
It also characterizes the lists defined over \(K\) itself.

<a id="ordinary"></a>
## Recovering the factors with parameters in the open interval

Call a real polynomial stable here if it has no zero on the closed unit disk.
For any \(j\ge0\), the products of \(j\) ordinary factors \(L(a,z)\), \(|a|<1\), are exactly
\[
         G_j=\begin{pmatrix}A&B\\R_jB&R_jA\end{pmatrix},
 \quad \deg A,\deg B\le j,\quad A(0)=1,\quad B(0)=0,\quad A\text{ stable},
 \quad |A|^2-|B|^2=c>0\quad (|z|=1),                                 \tag{5}
\]
where \(c\) is constant.
Each such product has a unique ordered list and \(c\) is the product of its \(1-a^2\).
At \(j=0\) the only matrix is the identity.

Indeed, prepending \(L(a,z)\) to the matrix for \(A',B'\) of length \(j-1\) gives
\[
          A=A'+azR_{j-1}B',\qquad B=B'+azR_{j-1}A'.
\]
The lower row follows by reversal.
Stability follows by applying the maximum modulus principle to \(zR_{j-1}B'/A'\).
Taking determinants on the circle, where \(\det G_j=z^jc\), gives the formula for \(c\).

Conversely, given (5) with \(j\ge1\), one must take \(a=[z^j]B\).
Then \(|a|<1\) by evaluating \(R_jB/A\) at zero and using the strict boundary bound.
The coefficient of \(z^j\) in \(A(z)A(1/z)-B(z)B(1/z)\) gives \([z^j]A=0\).
Put
\[
        A'=\frac{A-aR_jB}{1-a^2},\qquad B'=\frac{B-aR_jA}{1-a^2}.
\]
They have degree at most \(j-1\) and constant terms one and zero respectively.
The same strict bound for \(R_jB/A\) gives stability of \(A'\).
Substitution recovers \(G_j=L(a,z)G_{j-1}\), with the determinant giving (5) for \(G_{j-1}\).
This proves the assertion by induction and shows that both directions preserve the coefficient field.

<a id="completion"></a>
## Completing a summand by a stable polynomial

For \(G_r\) in (1), put
\[
             Q=A+tB,\qquad H=tA+B,\qquad h=(t^2-1)c.
\]
The trace is \(Q+R_n Q\).
Furthermore \(H(0)=t\) and \(H\) is stable, since \(|B/A|<1\) on the closed disk.
On the circle one has
\[
                            |H|^2=|Q|^2+h.                             \tag{6}
\]
Writing the integral with respect to normalized arc measure, [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
              \log|t|=I(h),\qquad I(y)=\tfrac12\int\log(|Q|^2+y).
\]
Since \(I(0)=\log M(Q)\) and \(h>0\), this proves (3).
Applying convexity of \(v\mapsto\log(e^v+h)\) to the integrable function \(v=\log|Q|^2\) gives \(t^2\ge M(Q)^2+h\).
The [minimum in the affine space](Yin_C_G0980_v2.md#minimum) now gives (4) and (2).

Conversely, for any (3), \(Q(0)=1\) and there is a unique \(h>0\) with \(I(h)=\log|t|\).
Indeed \(I\) increases strictly to infinity, and continuity at zero follows by domination using the integrable logarithm there and the upper bound at one.
For any \(y>0\) the [scalar Fejér–Riesz factorization](../audits/literature/DR10/Yin_U001.md#dr10-u001) here amounts to selecting the exterior roots of
\[
                  z^k\big(Q(z)Q(1/z)+y\big),\qquad k=\deg Q .
\]
For \(k>0\) the polynomial has degree \(2k\), nonzero constant term and no roots on the unit circle.
Its roots come in inverse pairs, and the exterior multiset is closed under conjugation.
A real polynomial with precisely these \(k\) exterior roots gives the required squared modulus up to a positive constant by comparison of roots and positivity on the circle.
A stable factor must have degree \(k\) by the outermost Laurent coefficient and must take all the exterior roots.
For \(k=0\) the factor is constant.
Thus the real stable factor \(H_y\) is unique on choosing its constant term to have the sign of \(t\), and \(|H_y(0)|=\exp I(y)\).
Taking \(H=H_h\) gives (6) and \(H(0)=t\).

Put
\[
             A=\frac{tH-Q}{t^2-1},\qquad B=\frac{tQ-H}{t^2-1}.
\]
Condition (6) shows that \(|Q/H|<1\) on the closed disk, hence \(A\) is stable.
Direct substitution gives (5) with \(j=r\) and \(c=h/(t^2-1)\).
Recovering the unique list proves the bijection.
Under (2) we may start with the minimizing \(Q\), or approximate it over \(K\) by solving the affine equations by elimination and approximating the free real entries by rationals.
The measure is continuous here by the [monic reversal argument](Yin_C_G0980_v2.md#equality).
This proves existence.

<a id="field"></a>
## The coefficient field of the list

Suppose \(Q\) in (3) has coefficients in \(K\).
The list generates precisely \(K(h)\) over \(K\), and, if \(k\ge1\),
\[
                     [K(h):K]\le\binom{k-1}{\lfloor(k-1)/2\rfloor}.    \tag{7}
\]
For \(k=0\) this follows with bound one directly from \(H=t\) and \(h=t^2-1\).

Take \(k>0\), \(q=[z^k]Q\).
For \(y>0\) take the pairs \(\{\alpha_i,\alpha_i^{-1}\}\) of roots used above, counting multiplicities and taking \(|\alpha_i|>1\).
Form
\[
        D(y)=\prod_{\delta\in\{-1,1\}^k}
           \left(\frac{(-1)^k t^2}{q}-\prod_{i=1}^k\alpha_i^{\delta_i}\right).
\]
It is a polynomial over \(K\) in \(y\).
Indeed the expression is invariant under independent inversions, so is polynomial in the traces \(\alpha_i+\alpha_i^{-1}\) by grouping powers with their negatives.
It is symmetric in the traces, which are the roots of the degree \(k\) polynomial obtained from \(Q(z)Q(1/z)+y\) in \(z+1/z\), with leading coefficient \(q\).
The elementary symmetric polynomials therefore belong to \(K[y]\).

By the leading Laurent coefficient one has \([z^k]H_y=q/H_y(0)\), and hence
\[
                 \prod_i\alpha_i=(-1)^k\exp(2I(y))/q .
\]
This choice has strictly largest modulus among the products in \(D\).
Thus \(D(h)=0\), whereas \(D(y)\ne0\) for \(0<y<h\) by strict increase.
At \(y=h\) the exterior multiset is also the unique \(k\)-element selection from all \(2k\) roots with product \((-1)^k t^2/q\).
Every automorphism of the splitting field over \(K(h)\) preserves this multiset, so \(H\) is defined over \(K(h)\) by its constant term and roots.
The reconstruction shows that the parameters lie in this field, and (4) with the defining formula for \(h\) recovers \(h\) from them.

As \(y\to+\infty\), all the exterior roots have modulus comparable to \(y^{1/k}\).
Indeed \(|Q(z)Q(1/z)|\) is bounded on every compact annulus \(1\le|z|\le C\) and is asymptotic to \(|q||z|^k\) at infinity.
Bounding the factors of \(D\) with \(j\) exterior choices separately gives
\[
             \deg D\le\sum_{j>k/2}\binom kj(2j-k)/k
                           =\binom{k-1}{\lfloor(k-1)/2\rfloor}.
\]
The sum telescopes by subtracting consecutive binomial coefficients of order \(k-1\).
This gives (7), and the bound increases weakly with \(k\) by Pascal's identity.
In particular a list over \(K\) exists precisely if some \(Q\) over \(K\) in (3) has \(h\in K\).
For \(k>0\) the relevant \(h\) is the smallest positive root of \(D\).
The criterion leaves rationality in the strict parameter range open in general.

## Assessment history

### Decision inverse

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:29 |
| status | proved |
| reason | I accept the exact open range, bijection, bound on the product of determinants and degree estimate. The exterior roots have a unique largest product in modulus, also at multiplicities, which gives the field equality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Range](#statement) | All stated real targets and exceptional parameters, (1)–(4), ordered bijection and joint degree bound. |
| argument | [Ordinary factors](#ordinary) | Both directions of (5), stability, determinant, uniqueness and field preservation for every length. |
| argument | [Stable completion](#completion) | Trace, (6), boundary logarithms, both signs, constant summands, inverse and approximation over the base field. |
| argument | [Coefficient field](#field) | Polynomiality, smallest positive root, multiplicities, descent, (7), degree at length \(r\) and base field criterion. |
| support | [Cyclic product](Yin_C_G0985_v1.md#product) | Comparison of the trace convention and earlier upper bound in its original parameter range. |
| dependency | [Minimum](Yin_C_G0980_v2.md#minimum) | The minimum over real summands of degree strictly below the degree of the reciprocal target. |
| dependency | [Lower bound](Yin_C_G0980_v2.md#bound) | Disk root cases and logarithmic comparison for that minimum. |
| dependency | [Attainment](Yin_C_G0980_v2.md#equality) | Positive and zero logarithmic measure, repeated circle roots and continuity via monic reversal. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure, natural logarithm and root product including circle zeros. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability. |
| support | [DR10](../audits/literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz name, degree and root pairing for a positive Laurent polynomial. |
| review | [R2713](../audits/reviews/Yin_R_G2713_v1.md#finding) | Independent review of both directions, reconstruction, elimination and direct inputs. |

## Current assessment

[Selected decision](#decision-inverse)
