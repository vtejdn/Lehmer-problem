---
author: Yin
---

# A uniform Mahler gap for Hermitian matrices of Laurent polynomials

An integral Hermitian matrix of Laurent polynomials gives a reciprocal determinant in one additional variable.
Its positive total logarithmic Mahler measure has an absolute lower bound, independent of the size of the matrix, the number of variables and the Laurent exponents.
We also allow a rational Hermitian matrix if the same leading coefficient clears its entries.
In that case a sufficiently small determinant measure can only come from the leading coefficient as a common factor.

<a id="statement"></a>
## The determinant and its measure

Let \(r\ge0\), \(X=(X_1,\ldots,X_r)\), \(\mathcal R=\mathbb Z[X_1^{\pm1},\ldots,X_r^{\pm1}]\) and \(\mathcal K\) its fraction field.
Use \(u^*(X)=u(X^{-1})\) on scalars in \(\mathcal K\) and transpose in addition on matrices, with inversion in every coordinate.
At points of \(\mathbb T^r\) where defined these operations give complex conjugation and the Hermitian adjoint.
For any nonzero Laurent polynomial \(G\) write
\[
           m(G)=\int\log|G|,\qquad M(G)=\exp(m(G)),
\]
using natural logarithms and probability Haar measure on the full torus of its variables.
A zero-dimensional torus consists of a single point.
This is the [total logarithmic normalization in BM05](../audits/literature/BM05/Yin_U001.md#bm05-u001), without division by degree or matrix size.

<a id="pencil"></a>
**Definition.**
Take \(A=A^*\in M_n(\mathcal K)\), \(n\ge1\), and \(0\ne D\in\mathcal R\).
Assume
\[
             DA\in M_n(\mathcal R),\qquad
    F(z,X)=D(X)\det\big((1+z^2)I_n-z A(X)\big)\in\mathcal R[z] .       \tag{1}
\]
The two conditions are imposed separately.
The indeterminate \(z\) is independent of \(X\).
The leading and constant coefficients in \(z\) are both \(D\).

**Theorem.**
Put
\[
              \gamma=\frac{\log(11/4)}{12},\qquad
              c=\frac{\gamma}{34}=\frac{\log(11/4)}{408}.
\]
Then the following implication holds.
\[
 \boxed{
 \begin{split}
 m(F)<c\quad\Longrightarrow\quad&
   A\in M_n(\mathcal R),\qquad \|A(x)\|_{\rm op}\le2
                                      \quad(x\in\mathbb T^r),\\
 & F=D\,F_0,\qquad F_0\in\mathcal R[z],\qquad
       m(F_0)=0,\qquad m(F)=m(D).
 \end{split}}                                                        \tag{2}
\]
In particular, for \(D=1\), or whenever \(F\) is primitive in \(z\) over \(\mathcal R\),
\[
                       \boxed{m(F)=0\quad\text{or}\quad m(F)\ge c.}   \tag{3}
\]
Primitivity means that no nonunit in \(\mathcal R\) divides all coefficients.
For instance (3) applies to a determinant (1) irreducible in the Laurent ring including \(z\).
The proof uses the [symmetric integer matrix theorem of McKee and Smyth](../audits/literature/MS12/Yin_U001.md#ms12-u001) only on finite matrices with rational integer entries.
We give a second route to an absolute, smaller constant without that theorem.

<a id="scalar"></a>
## A scalar estimate including denominators

For a real value \(y\) put
\[
  a(y)=
   \begin{cases}
     0,& |y|\le2,\\
     \operatorname{arcosh}(|y|/2),& |y|>2 .
   \end{cases}
\]
Thus \(|y|\le2\cosh a(y)\), and \(a(y)\) is the logarithmic measure of \(z^2-yz+1\) by the root formula.
For a real-symmetric scalar \(f=f^*\in\mathcal K\) put \(h(f)=\int_{\mathbb T^r} a(f(x))\,dx\), using its almost everywhere defined values.
Use the [trace Chebyshev polynomials](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope)
\[
      C_0=2,\qquad C_1=Y,\qquad C_{j+1}=Y C_j-C_{j-1}.
\]
Induction yields \(C_j(w+w^{-1})=w^j+w^{-j}\), and
\[
                          a(C_j(y))=j a(y)\qquad(j\ge1).             \tag{4}
\]

We use the [one-variable Jensen formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) also to justify the multivariable integrals.
A nonzero Laurent polynomial has zero set of Haar measure zero by induction on the number of variables, using any nonzero coefficient in the last variable and the finite zero set in each nonzero fiber.
Its positive logarithm is bounded above.
After multiplying by a monomial, apply the one-variable formula in the last coordinate.
The mean logarithm there is at least the logarithm of the modulus of the leading coefficient in that coordinate, almost everywhere.
This last logarithm is integrable by induction.
The negative part therefore has finite integral by Tonelli's theorem, and the same induction starting with a nonzero integer proves \(m(G)\ge0\) for integral Laurent polynomials.
Logarithms of moduli of nonzero rational functions are integrable by subtraction.
For \(f\ne0\) the bound \(a(f)\le\log^+|f|\) gives finiteness of \(h(f)\), and \(h(0)=0\).

**Scalar lemma.**
For \(f=U/V=f^*\), with \(U,V\in\mathcal R,\ V\ne0\), and any prime \(p\ge5\), one has
\[
 m(V)+h(f)<\frac{\log(p/4)}{p+1}
 \quad\Longrightarrow\quad
      f\in\mathcal R,\qquad |f(x)|\le2\quad(x\in\mathbb T^r).            \tag{5}
\]
No coprimality is required for these \(U,V\).

Indeed form
\[
       G(X)= V(X)^p V(X^p)\big(C_p(f(X))-f(X^p)\big)\in\mathcal R,
\]
where \(X^p\) denotes coordinatewise powering.
One has \(C_p(Y)\equiv Y^p\bmod p\) by substituting \(Y=w+w^{-1}\) and using the binomial theorem in characteristic \(p\).
This substitution is injective even over \(\mathbb F_p\) by the highest Laurent exponent.
Moreover \(U(X^p)\equiv U(X)^p\bmod p\) and likewise for \(V\).
After clearing denominators the two terms in \(G\) thus cancel modulo \(p\), also when all coefficients of \(V\) are divisible by \(p\).
If \(G\ne0\) we get
\[
 \begin{aligned}
 \log p\le m(G)
 &\le (p+1)m(V)+\log4+(p+1)h(f).
 \end{aligned}
\]
For the lower bound \(G/p\) is integral.
For the upper bound use \(|C_p(f(x))|\le2e^{p a(f(x))}\) and \(|f(x^p)|\le2e^{a(f(x^p))}\), and the invariance of Haar probability under the surjective power map.
This contradicts the strict inequality in (5).

<a id="identity"></a>
## The scalar identity has no nonunit denominator

It remains to consider \(C_p(f(X))=f(X^p)\) as rational functions.
Integration of (4) gives \(p h(f)=h(f)\), so \(h(f)=0\).
The assertion is immediate for \(f=0\).
Otherwise reduce \(f=U_0/V_0\) to coprime elements of \(\mathcal R\).
This ring has unique factorization by [Gauss's lemma, Hun74, III.6, pp. 162–164](../literature/pdf/Hun74.pdf#page=188) applied successively, followed by inverting the variables, which only discards prime factors associated to those variables.
The units are the signed monomials.
Since \(V_0\) divides \(V\), we have \(m(V_0)\le m(V)<\log 2\).
Here \(\log(p/4)/(p+1)<\log2\) by \(p<4\cdot 2^{p+1}\).

Because \(C_p\) is monic of degree \(p\), the cleared numerator \(V_0^p C_p(U_0/V_0)\) is coprime to \(V_0\).
The rational identity gives
\[
                           V_0(X)^p\mid V_0(X^p).
\]
In each variable the difference of the largest and smallest exponents is additive on products, by looking at the two extreme coefficients over an integral domain.
The two sides have equal differences in every variable, so the quotient is an integer times a monomial.
The lowest exponents agree in each variable as well, so the quotient is constant.

If \(V_0\) had two or more terms, order its support by an integer linear functional separating its exponent vectors.
Such a functional exists, for example by taking successive sufficiently large powers of an integer as its coefficients.
Let the two smallest values be \(a<b\).
In \(V_0(X)^p\) the second smallest value is \((p-1)a+b\), with nonzero coefficient equal to \(p\) times the product of the lowest coefficient to power \(p-1\) and the next coefficient.
In \(V_0(X^p)\) that value is absent since \(pb>(p-1)a+b\).
This is a contradiction over the integers.
Thus \(V_0\) is a monomial times an integer of absolute value less than two, hence a unit.
Now \(f\) is continuous on the torus, and \(h(f)=0\) gives the pointwise bound in (5).

<a id="reciprocity"></a>
## Reciprocal factors of a small denominator

Let \(\theta_0>1\) be the real root of \(Y^3-Y-1\).
Every nonzero \(B\in\mathcal R\) with \(m(B)<\log\theta_0\) satisfies \(B^*=\pm X^b B\) for an integer exponent vector \(b\).
For a univariate Laurent polynomial this follows by removing a monomial and using [Smyth's theorem, Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
Indeed the leading and nonzero constant coefficients have absolute values at most \(M(B)<2\).
Every positive-degree irreducible factor is monic up to sign and has logarithmic measure less than \(\log\theta_0\).
The factor \(Y-1\) also satisfies reciprocity up to sign.

For \(r\ge2\) take \(b_L=(1,L,\ldots,L^{r-1})\) and specialize \(X_i\mapsto t^{(b_L)_i}\).
The [Lawton formula in Den09, Theorem 14, printed p. 12](../audits/literature/Den09/Yin_U002.md#den09-u002) gives convergence of these logarithmic measures to \(m(B)\).
Indeed every nonzero integer vector in any fixed bounded box has nonzero pairing with \(b_L\) eventually by the finite zero set of a nonzero polynomial in \(L\).
The specialized polynomial is nonzero for large \(L\) since the pairing then separates the finite support.
Thus the univariate reciprocity just proved holds for all large \(L\).
It lifts to the original support.
More explicitly, after passing to a subsequence take the sign and the pairing of the extreme and intermediate terms under reversal to be fixed.
The sum of each exponent vector and its paired vector has the same pairing with \(b_L\) for infinitely many \(L\), hence every such sum equals the same vector.
The coefficients match with the fixed sign, as required.
For \(r=0\) the assertion is immediate.

In particular, if \(m(D)<\log\theta_0\), every irreducible factor \(B\) of \(D\) is associated to \(B^*\), by additivity and nonnegativity.
It follows that
\[
 u\in\mathcal K,\quad Du\in\mathcal R,\quad uu^*\in\mathcal R
                     \quad\Longrightarrow\quad u\in\mathcal R .        \tag{6}
\]
For \(u\ne0\) any prime with negative order in \(u\) would divide \(D\) and would have the same negative order in \(u^*\).
This contradicts the integrality of \(uu^*\).

<a id="columns"></a>
## Bounding the columns and removing all denominators

At each torus point \(x\) with \(D(x)\ne0\), let \(y_1(x),\ldots,y_n(x)\) be the real eigenvalues of \(A(x)\), with multiplicities.
By the spectral theorem and the [quadratic Jensen calculation](../audits/literature/BM05/Yin_U001.md#source-quadratic-families),
\[
            m(F)=m(D)+\int_{\mathbb T^r}\sum_{l=1}^n a(y_l(x))\,dx .   \tag{7}
\]
Indeed factor the determinant into \(z^2-y_l(x)z+1\) and integrate first in \(z\).
The preceding integrability argument justifies this order.
Only the sum over all eigenvalues occurs, and each summand is nonnegative.

For \(s\ge1\) write
\[
              f_{i,s}=(C_{2s}(A))_{ii}.
\]
This is a scalar with \(f_{i,s}^*=f_{i,s}\) and \(D^{2s} f_{i,s}\in\mathcal R\).
At each regular \(x\) it is a convex combination of the \(C_{2s}(y_l(x))\), since the weights are the squared absolute values in a row of a unitary eigenbasis matrix.
Hence
\[
  m(D^{2s})+h(f_{i,s})
    \le 2s\left(m(D)+\int \max_l a(y_l(x))\,dx\right)
    \le 2s\,m(F) .                                                     \tag{8}
\]
The first bound uses (4) and monotonicity of \(a(y)\) in \(|y|\).

Assume \(m(F)<c\).
For \(s=1\) and \(s=17\), the right side of (8) is strictly less than \(\gamma\).
Apply (5) with \(p=11\).
Each \(f_{i,s}\) belongs to \(\mathcal R\) and has absolute value at most two on the torus.
Because \(C_s^2=C_{2s}+2\) as polynomials, by the Laurent substitution above, we get
\[
        \sum_{a=1}^n |(C_s(A(x)))_{ai}|^2
                         =2+f_{i,s}(x)\le4                           \tag{9}
\]
at all regular points.

At \(s=1\) this gives \(|u(x)|\le2\) for every entry \(u\) of \(A\).
Now \(f=uu^*-2\) is real-symmetric, \((DD^*)f\in\mathcal R\), and \(-2\le f(x)\le2\) at regular points.
Thus \(h(f)=0\), while \(m(DD^*)=2m(D)\le2m(F)<\gamma\).
The scalar lemma gives \(uu^*\in\mathcal R\).
Since \(m(D)<c<\log\theta_0\), (6) makes \(u\) integral Laurent.
For the numerical comparison, \(\theta_0>5/4\) by evaluation in the cubic and \((5/4)^{408}>11/4\).
This holds for all entries, including the zero entries.
Consequently \(A\) and \(C_{17}(A)\) are matrices of integral Laurent polynomials and (9) holds everywhere by continuity.

<a id="radius"></a>
## A uniform spectral bound from finite tori

Integrate (9) with \(s=17\).
For each column of \(B=C_{17}(A)\), orthogonality of distinct Laurent monomials shows that the sum of squares of all its integer coefficients is at most four.
Every integer \(b\) satisfies \(|b|\le b^2\).
Thus the absolute coefficient sum over that column is at most four.
At every point of the torus each column therefore has absolute entry sum at most four.
The same is true of the rows by Hermitian symmetry.
Applying the row bound at a component of largest modulus in each eigenvector yields spectral radius at most four.
By (4),
\[
        \max_l a(y_l(x))\le\frac{\operatorname{arcosh}2}{17}
                              \qquad(x\in\mathbb T^r).                 \tag{10}
\]

Suppose some point has an eigenvalue of absolute value greater than two.
The operator norm is continuous on the torus now that all denominators are removed.
Thus there is a point with all coordinates roots of unity of some common order dividing \(M\), at which the norm exceeds two.
For \(r=0\) use the unique point with \(M=1\).
Replace each \(X^b\) of \(A\) by translation by \(b\) on the finite group \((\mathbb Z/M\mathbb Z)^r\).
This gives a symmetric integer matrix because translation by \(-b\) is the transpose and the Laurent coefficients satisfy \(A_{-b}=A_b^{\mathsf T}\).
The characters of the finite group form a basis by geometric summation.
On each character space of translations the matrix acts by one \(A(x)\) with \(x_i^M=1\), and every such \(x\) occurs.
This is the several-variable version of the [finite Fourier calculation in C888](Yin_C_G0888_v1.md#finite-fourier-factorization).

The resulting integer matrix has spectral radius greater than two.
By the [spectral radius bound following MS12, Corollary 2, p. 3](../audits/literature/MS12/Yin_U001.md#spectral-radius), its spectral radius is at least \(\sqrt{\lambda_0}+1/\sqrt{\lambda_0}\) with \(\lambda_0\) Lehmer's number.
For completeness, among principal submatrices of spectral radius greater than two choose one of smallest order.
Every deletion of one coordinate has spectrum in \([-2,2]\).
Interlacing with any such deletion gives at most one eigenvalue above two and at most one below minus two for the chosen minimal submatrix.
Its associated logarithmic measure is at least \(\log\lambda_0\), so one eigenvalue contributes at least \((\log\lambda_0)/2\).
Interlacing transfers the absolute bound to the full matrix.
This proof uses the sharp measure gap only as an established external result.

But \(\lambda_0>117/100\) by the [degree-ten sign check in C917 v197](Yin_C_G0917_v197.md#records).
In particular \(\lambda_0^{17}>(117/100)^{17}>14>(2+\sqrt3)^2\), by integer arithmetic and \(4\sqrt3<7\).
Hence \((\log\lambda_0)/2>\operatorname{arcosh}(2)/17\), contradicting (10) at the character giving the spectral radius.
We conclude \(\|A(x)\|_{\rm op}\le2\) for every \(x\).
Equation (7) now gives \(m(F)=m(D)\), and \(F_0=\det((1+z^2)I_n-zA)\) is integral Laurent in \(X\) and monic in \(z\).
It has logarithmic measure zero by (7) with \(D=1\).
If \(F\) is primitive in \(z\), then \(D\) is a unit.
This proves (2)–(3).

<a id="alternative"></a>
## A second constant using integral moments

There is also a proof with
\[
 b=2^{-11}e^{-8\pi},\qquad
 s_0=1+\left\lfloor\operatorname{arcosh}(2)/b\right\rfloor,\qquad
 c'=\gamma/(2s_0)
\]
in place of \(c\).
Use \(s=1,s_0\) in (8)–(9) under \(m(F)<c'\).
The same argument clears all denominators and bounds the largest logarithmic radius by \(\operatorname{arcosh}(2)/s_0<b\).
In the finite translation matrix all powers are integral.
By the [single-coordinate estimate in C917 v221, (2) and the proof of (3)](Yin_C_G0917_v221.md#spectral), with a standard coordinate having nonzero projection onto any one exterior eigenspace, the largest logarithmic radius must be at least \(b\) if positive.
This contradiction proves (2)–(3) with \(c'\) without the classification of integer symmetric matrices.

<a id="scope"></a>
## What a reduction from the original question would require

For arbitrary nonzero \(P\in\mathbb Z[X]\) the matrix
\[
 A_N(X)=(X^N+X^{-N})I_2+
       \begin{pmatrix}0&P(X)\\ P(X^{-1})&0\end{pmatrix},\qquad N\ge1,
\]
is integral Hermitian in the present sense.
With \(D=1\), specialization of the corresponding \(F\) gives
\[
               F(X^N,X)=-X^{2N}P(X)P(X^{-1}).
\]
The right side has logarithmic measure \(2m(P)\).
This equality follows by canceling the entire diagonal in (1).
The lower bound (3) concerns the independent variables, and this diagonal depends on \(N\).
Lawton's theorem for one fixed polynomial provides no uniform passage to these varying matrices.
A sufficient transfer would assign to each member of a hypothetical shrinking sequence, at least on a subsequence, a primitive determinant satisfying (1) with positive measure tending to zero in the independent variables.
No such transfer is proved here.

This is a project deduction by the coordinating researcher for Yin on 2026-12-15T17:23 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and [the matrix constructions of S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [finite code-lattice calculation](Yin_C_G0917_v220.md#gap) and the [positive moment estimate](Yin_C_G0917_v221.md#statement) motivate testing the individual diagonal entries of the trace polynomials.
The two-by-two specialization was supplied by the delegate investigating transfer to the original variable.
For the earlier fixed-symbol setting compare [C888](Yin_C_G0888_v1.md#statement).
For the integer matrix input compare also the [principal block argument of C147 v127](Yin_C_G0147_v127.md#deletion).
I checked the spectral radius paragraph in MS12 and used the [recorded classification scope](../audits/literature/MS12/Yin_U001.md#spectral-radius), without redoing the graph classification.
The [Lawton statement checked through Den09](../audits/literature/Den09/Yin_U002.md#den09-u002) is used only for each fixed Laurent factor in (6).
The proof retains all entries and the entire determinant, with no deletion of factors in its measure.
The unrestricted gap and the construction of a shrinking sequence both remain open.

## Assessment history

### Decision laurent-matrix-gap

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:39 |
| status | proved |
| reason | The scalar divisibility argument controls the denominators and the norms of the columns of the trace polynomials. Finite symmetric integer matrices then rule out expansion on the torus. The gap for the primitive determinant requires an independent variable. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full [pencil theorem](#pencil) in every dimension, including both constants, the separate clearing conditions and the content restriction. |
| argument | [Pencil](#pencil) | Both integrality assumptions, independent variable, leading and constant terms, both implications (2)–(3), primitivity and Laurent irreducibility. |
| argument | [Scalar bound](#scalar) | Integrability, powering, (4)–(5), strict threshold for every prime at least five and unreduced clearing modulo the prime. |
| argument | [Identity](#identity) | Zero case, reduced numerator, divisibility, exponent extremes, second support weight, content and continuity. |
| argument | [Reciprocity](#reciprocity) | Every Laurent factor, specialization limit, signed support reversal and prime orders in (6). |
| argument | [Columns](#columns) | All multiplicities, leading factor in (7), convex combinations in (8), column norms in (9) and entrywise cancellation. |
| argument | [Radius](#radius) | Integer coefficient sums, (10), finite translations, principal blocks, exact constant and zero-measure quotient. |
| argument | [Moment alternative](#alternative) | Strict rounded cutoff, coordinate visibility, integrality at every power and the classification-free constant. |
| argument | [Specialization](#scope) | Exact determinant, full logarithmic cost, provenance of comparisons and quantifiers of the proposed transfer. |
| dependency | [Normalization](../audits/literature/BM05/Yin_U001.md#bm05-u001) | Journal (1–1), normalized Haar integral and logarithmic convention. |
| dependency | [Quadratic fibers](../audits/literature/BM05/Yin_U001.md#source-quadratic-families) | Journal pp. 406–407, (3–1)–(3–2), real reciprocal quadratic contribution with leading coefficient retained. |
| dependency | [Jensen](../audits/literature/Den09/Yin_U001.md#mahler-measure) | One-variable Laurent convention, leading coefficient and boundary singularities. |
| dependency | [Boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, §1.2, centered (1.2) with zeros at the center removed by monomials. |
| dependency | [Root product](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicity, leading scalar, constants and full logarithm only. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Author preliminary version, Theorem 1.7.15, pp. 200–201, measurable nonnegative parts on finite product spaces. |
| dependency | [Trace convention](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, first-kind identity rescaled to twice the value at half the trace. |
| dependency | [Factorization](../literature/pdf/Hun74.pdf#page=188) | III.6, printed pp. 162–164, Lemmas 6.11–13 and Theorem 6.14, checked on PDF pp. 188–190. |
| dependency | [Polynomial domain](../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 for the polynomial ring over the integers before localization. |
| dependency | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic hypothesis on each monic irreducible, with zero and one excluded. |
| dependency | [Lawton](../audits/literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, fixed Laurent polynomial, sup norm of integer relations and allowance of zeros. |
| dependency | [Spectral decomposition](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | Finite real symmetric case used in the moment bound. |
| dependency | [Symmetric matrix gap](../audits/literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2 for the entire reciprocal polynomial of any symmetric integer matrix. |
| dependency | [Radius consequence](../audits/literature/MS12/Yin_U001.md#spectral-radius) | Paragraph after Corollary 2 and minimal principal submatrix argument. |
| dependency | [Degree-ten polynomial](Yin_C_G0917_v197.md#example) | The polynomial denoted by g only. |
| dependency | [Exterior interval](Yin_C_G0917_v197.md#records) | Centered quintic, endpoint signs, root count and lower bound on Lehmer’s number. |
| dependency | [Positive rates](Yin_C_G0917_v221.md#statement) | The minimum in (1) for the finite positive distribution from the coordinate. |
| dependency | [One vector](Yin_C_G0917_v221.md#operator) | All diagonal moments, visible exterior maximum and (2)–(3) with squared length one. |
| dependency | [Curvature](Yin_C_G0917_v221.md#curvature) | Crossing, difference interval, twisted sum and convolution exponential giving (1). |
| dependency | [Spectral weights](Yin_C_G0917_v221.md#spectral) | Even trace powers, both exterior signs, coincident neutral lifts, factor two and single-coordinate proof of (3). |
| support | [Fixed symbol](Yin_C_G0888_v1.md#statement) | One cyclic variable and fixed symbol, including the scope of its nonuniform bound. |
| support | [Finite Fourier decomposition](Yin_C_G0888_v1.md#finite-fourier-factorization) | Shift direction, orthogonality, negative powers and full direct sum in one variable. |
| support | [Principal blocks](Yin_C_G0147_v127.md#deletion) | Comparison with two-sided interlacing in a symmetric integer matrix. |
| support | [Code comparison](Yin_C_G0917_v220.md#gap) | Motivation from integral compression and the MS12 gap only. |
| review | [R1932](../audits/reviews/Yin_R_G1932_v1.md#finding) | Independent whole-proof review of both constants, the content conclusion, the input results and the precise limitation on specialization. |

## Current assessment

[Selected decision](#decision-laurent-matrix-gap)
