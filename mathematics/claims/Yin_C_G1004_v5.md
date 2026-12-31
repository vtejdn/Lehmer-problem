---
author: Yin
---

# An integer trace recurrence from one coefficient of a differential equation

<a id="origin"></a>
## Using a simple root at one end

I developed the following argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate who proposed the [order two test](../strategies/Yin_S_G0071.md#mechanism) used a family of shifted columns of a Hankel matrix.
I give an estimate in which the higher derivatives are all allowed at the same time.
It uses only a lower bound for the linear coefficient in the normalized equation at zero.
It recovers an exact rational solution of the equation when there are sufficiently many terms for its order.

<a id="statement"></a>
## The coefficient test

Use natural logarithms and \(\theta=z\,d/dz\).
Fix a nonnegative integer \(h\) and a positive integer \(l\).
Take any sequence of integer polynomials \(P\) of degrees \(N\to\infty\) with \(P(0)=1\), leading coefficient \(1\) or \(-1\), and every root of multiplicity at most \(l\).
Suppose the [total logarithmic Mahler measures](../audits/literature/Den09/Yin_U001.md#mahler-measure) satisfy
\[
  \mu=\sum_{P(x)=0}\log^+|x|\to0,\qquad
  g=\max_{P(x)=0}\big|\log |x|\big|\le\mu ,
\]
where \(\log^+ t=\log\max(1,t)\) and roots are taken with multiplicities.
The bound for \(g\) follows since the product of the root moduli is one.
Take integers \(m=m_N\) such that
\[
         \log N=o(m),\qquad m=N^{o(1)},\qquad mg=o(\log N).           \tag{1}
\]
Such lengths always exist, for example the integer part of \(\log N\min(\log N,g^{-1/2})\), interpreting the second choice in the minimum as infinity at zero.

For complex polynomial coefficients \(a_i\) of degrees at most \(h\), use the norm \(\|\cdot\|\) given by the sum of absolute coefficients, and put \(e=\max(1,3h)\).
Suppose
\[
 \mathcal L P=\sum_{i=0}^r a_i(z)(\theta/N)^i P=0,\qquad
 r\ge1,\qquad
 \max_{0\le i\le r}\|a_i\|=1,\qquad
 \|a_1\|\ge N^{-1/(12(e+1))}.                                        \tag{2}
\]
Here \(r\) may vary and the operators \((\theta/N)^i\) act only on the following argument.
Then for all sufficiently large \(N\) on this sequence, with a fixed positive integer \(L\) depending only on \(h\), there are integers \(u_b\) such that
\[
 \boxed{\quad U=\prod_{b\mid L}(1-z^b)^{u_b},\qquad
    \sum_{b\mid L} b |u_b|\ll_{h,l}\sqrt{N\log N},\qquad
    P-U\in z^{m-2e+1}\mathbb Z[[z]].\quad}                             \tag{3}
\]
For \(r=o(m)\) one has the additional exact identity
\[
                              \mathcal L U=0.                          \tag{4}
\]
Neither assertion needs reciprocity.
For later use the hypotheses on \(P\) alone give
\[
                        \log\max_{|z|=1}|P(z)|\ll_l\sqrt N\log N .     \tag{5}
\]

<a id="moments"></a>
## A bound uniform over the allowed multiplicities

Write \(P=\prod(1-\beta z)\) over the reciprocal roots \(\beta\).
The list splits into at most \(l\) squarefree lists by retaining each distinct root in layer \(a\) if its multiplicity is at least \(a\).
Each layer is a complete union of roots of monic irreducible integer factors of the reversed polynomial, by [primitive factorization](../audits/literature/Hun74/readme.md#primitive-products).
Inversion of the list and the product of the moduli give \(\sum_\beta\log^+|\beta|=\mu\).
Put \(w_\beta=\beta/\max(1,|\beta|)^2\) and \(\rho=1-1/N\).
We use the [reflected distance calculation](Yin_C_G0904_v341.md#arcs) and the [coefficient bound on the circle](Yin_C_G0999_v11.md#bounds), with the calculation specified here for the layers.

For two distinct elements \(\beta,\gamma\) of a layer,
\[
 |1-\rho w_\beta\overline{w_\gamma}|
 \ge\sqrt\rho\, |1-w_\beta\overline{w_\gamma}|
 \ge\sqrt\rho\,\frac{|\beta-\gamma|}
                        {\max(1,|\beta|)\max(1,|\gamma|)} .
\]
The first inequality follows on squaring.
For the second, opposite sides of the circle give equality, and on the same side the difference of the squares after removing \(\rho\) is \((1-|w_\beta|^2)(1-|w_\gamma|^2)\).
The off-diagonal product of the distances in a layer is the modulus of its nonzero integral discriminant.
Bound the diagonal logarithmic losses by \(\log N\) each.
Summing the negative logarithms and expanding gives
\[
 \sum_{j\ge1}\frac{\rho^j}j\left|\sum_{\beta\text{ in layer}} w_\beta^j\right|^2
       \le N\log N+\tfrac12 N(N-1)|\log\rho|+2N\mu .
\]
Thus for \(s_j=\sum_\beta w_\beta^j\), the same sum with \(|s_j|^2\) is \(O_l(N\log N)\) by Cauchy–Schwarz.
On \(|z|=1\), \(|P(z)|=e^\mu\prod_\beta |1-w_\beta z|\).
Use \(|1-w|\le\rho^{-1/2}|1-\rho w|\) for \(|w|\le1\).
Expanding at radius \(\rho\) and applying Cauchy–Schwarz again gives
\[
       \log |P(z)|\le \mu+\tfrac12 N|\log\rho|
                        +\sum_{j\ge1}\rho^j |s_j|/j
                \ll_l 1+\sqrt{N\log N}\sqrt{-\log(1-\rho)} ,
\]
proving (5).

Set \(T=\theta P/P=\sum_{j\ge1}t_jz^j\).
Its coefficients are integers by division of series at constant term one, and \(t_j=-\sum_\beta\beta^j\).
Since only exterior points changed, we have
\[
 |t_j|\le |s_j|+2j\mu e^{jg}
       \ll_l \sqrt{jN\log N}\,\rho^{-j/2}+2j\mu e^{jg}.              \tag{6}
\]
Indeed \(e^{jy}-e^{-jy}\le2jy e^{jg}\) for \(0\le y\le g\).
In particular \(\sum_{1\le j\le m}|t_j|\le N^{1/2+o(1)}\) under (1), and \(|t_j|\ll_{j,l}\sqrt{N\log N}\) at every fixed index.

<a id="expansion"></a>
## Eliminating the quadratic term to sufficient accuracy

For a series let \(\|\cdot\|_m\) sum absolute coefficients through degree \(m\), including the constant term.
It is submultiplicative and \(\|\theta F\|_m\le m\|F\|_m\).
Let \(F_i=(\theta/N)^iP/P\), meaning that the numerator is obtained by differentiating \(P\).
The product rule gives
\[
 F_0=1,\qquad F_{i+1}=(\theta F_i+T F_i)/N,\qquad
                  \|F_i\|_m\le\big((m+\|T\|_m)/N\big)^i .
\]
The ratio is \(N^{-1/2+o(1)}\) or smaller.
Thus terms \(i\ge3\) in \(\sum_i a_i F_i\) have combined norm at most \(N^{-3/2+o(1)}\), by a geometric series independently of \(r\).
Write \(a_2=0\) if necessary.
From \(F_2=(\theta T+T^2)/N^2\), the bound on \(\theta T\) and (2) we obtain
\[
             \|a_1 T+N a_0+a_2 T^2/N\|_m\le N^{-1/2+o(1)}.
\]
It follows first that \(\|a_1 T+N a_0\|_m\le N^{o(1)}\) and hence \(\|N a_0\|\le N^{1/2+o(1)}\), using \(m\ge h\).
The difference of the squares of \(a_1 T\) and \(N a_0\) has norm at most \(N^{1/2+o(1)}\) through \(m\).
Multiply the preceding display by \(a_1^2\) inside the norm and use this difference to conclude
\[
              \|a_1^3 T+N(a_1^2 a_0+a_2 a_0^2)\|_m
                                      \le N^{-1/2+o(1)}.              \tag{7}
\]
The polynomial added to \(a_1^3 T\) has degree at most \(e\).

<a id="minors"></a>
## From approximate column relations to an exact recurrence

Consider the integer matrix
\[
                (t_{i+j})_{1\le i\le m-2e,\ 0\le j\le 2e}.
\]
Put \(W=(a_1/\|a_1\|)^3=\sum_{k=0}^e w_k z^k\).
For \(0\le b\le e\), take the sum of columns \(e+b-k\) with weights \(w_k\).
Each entry has modulus at most
\[
                N^{-1/2+1/(4(e+1))+o(1)},                            \tag{8}
\]
by (2) and (7), at the index \(i+e+b\) between \(e+1\) and \(m\).
The \(e+1\) vectors defining the combinations are independent.
As polynomials in a column variable they are the translates \(z^b z^e W(1/z)\), and a product of two nonzero polynomials cannot vanish.
They can be completed by \(e\) coordinate vectors to a square matrix with determinant of modulus at least a constant depending only on \(h\).
In fact the maximum absolute determinant over the finitely many completions is continuous and positive on the compact set of polynomials \(a_1/\|a_1\|\) of degree at most \(h\) and norm one.

On any \(2e+1\) rows apply this change of columns and expand the determinant.
The unchanged columns cost at most \(N^{1/2+o(1)}\) per entry by (6).
Thus the original integer determinant has absolute value at most
\[
         O_h(1)N^{(e+1)(-1/2+1/(4(e+1)))+e/2+o(1)}
                                      =N^{-1/4+o(1)} .
\]
Every such minor is zero eventually.
Take a rational dependence of the columns with highest index \(b\le2e\), scaling the coefficient at \(b\) to one.
It has the form
\[
               t_{i+b}+d_1 t_{i+b-1}+\cdots+d_b t_i=0
                                     \qquad(1\le i\le m-2e).
\]
For \(b=0\) this just means \(t_i=0\) in that range.
Multiplying \(T\) by \(D=1+\sum_{j=1}^b d_jz^j\) leaves zero coefficients from degree \(b+1\) through \(m-2e+b\).
Dividing its polynomial part through degree \(b\) by \(D\) gives a rational approximation matching \(T\) through at least \(m-2e\).

<a id="solution"></a>
## The rational function and the exact equation

Apply [C1004 v2 (1)–(3)](Yin_C_G1004_v2.md#statement) with \(s=2e\), prefix length \(m-2e\), and \(X=N\).
The coefficient bound follows from (6) and the length condition from (1).
The fixed \(L=L_{2e}\) of that result gives (3) by (6) at the finitely many indices up to \(L\).

Assume now \(r=o(m)\).
The series of \(\mathcal L U\) vanishes through degree \(m-2e\), since \(\theta\) preserves the order of every nonconstant monomial and the coefficients have no negative powers.
For \(E=1-z^L\), the function \(\theta U/U\) has denominator dividing \(E\) with numerator of degree at most \(L\) after multiplication by \(E\), by logarithmic differentiation of (3).
By the product rule used above, \(E^i((\theta/N)^i U)/U\) is a polynomial of degree at most \(iL\).
For the induction, differentiating a numerator of degree \(iL\) over \(E^i\) gives, after applying \(\theta\) and clearing \(E^{i+1}\), degree at most \((i+1)L\).
The product with \(\theta U/U\) has the same bound after clearing.
Hence \(E^r\mathcal L U/U\) is a polynomial of degree at most \(h+rL\).
Since \(U(0)=E(0)=1\) and \(h+rL<m-2e\) eventually, this polynomial vanishes identically.
This proves (4).

The coefficient threshold in (2) is a hypothesis.
Dimension counting alone does not give it.
Even the additional solution in (4) need not determine the original polynomial when the equation has higher order.

## Assessment history

### Decision linear-coefficient-test

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:59 |
| status | proved |
| reason | I adopt (1)–(8) after R2972. I checked the layer estimates, the geometric sum over all orders, the power in the column bound, and the degree after clearing the rational equation. The entry estimate in the shift argument of v2 is multiplied by the number of columns for the row sum. I corrected that local constant in v2 to the value already checked by R2968 and R2972. The resulting limit and the present argument are unchanged. The coefficient threshold remains a hypothesis, and exact annihilation needs the stated additional order bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v5](#statement) | A cyclotomic rational approximation from one normalized coefficient, uniform in the equation order, and an exact solution at smaller orders. |
| argument | [Power sums](#moments) | Bounded multiplicities and the two size estimates. |
| argument | [Approximate identity](#expansion) | Geometric control of higher derivatives and removal of the square. |
| argument | [Column combinations](#minors) | Exact dependence over the rationals. |
| argument | [Rational function](#solution) | Finite identification and annihilation after clearing denominators. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors in the layers. |
| dependency | [C904 v341](Yin_C_G0904_v341.md#arcs) | Reflected distances. |
| dependency | [C999 v11](Yin_C_G0999_v11.md#bounds) | Comparison for the maximum on the circle. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#statement) | Identification on a sufficiently long integral prefix. |
| review | [R2972](../audits/reviews/Yin_R_G2972_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-linear-coefficient-test)
