---
author: Yin
---

# All roots over the unit torus from bounded conjugates in a recurrence

<a id="origin"></a>
## Passing from selected points to all the roots

I developed this argument on 1 January 2027 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
For the [coupled equations](../strategies/Yin_S_G0085.md#mechanism) a problem with bounded exponents is that the height of one trace lift can tend to zero without any prior small height estimate on its neighbor.
I use a determinant of evaluations at conjugates to construct a fixed relation.
A second comparison forces a monic equation in the neighboring coordinate.
Finally a test with many translates of a trigonometric polynomial sees any omitted local branch.
The determinant comparisons use the [integral and Galois conventions](Yin_C_G0904_v309.md#statement) of the sparse presentation problem.
Here no bound on a joint height of two initial polynomial rows is assumed.

<a id="statement"></a>
## A criterion over a base of units

Fix \(p\ge1\) and use variables \(Z=(Z_1,\ldots,Z_p)\) and \(Y\).
Use the lexicographic order on \(\mathbb Z^p\), comparing the first unequal coordinates.
Take a sequence of algebraic tuples \((z_i,y_i)\), with \(p\) algebraic units in \(z_i\) and one algebraic integer \(y_i\).
Assume the following.

* All conjugates of all the coordinates and the inverses of the unit coordinates have modulus at most a fixed \(M\).
* Each entry of \(z_i\) has [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) tending to zero.
  For a unit this is the mean of \(\log^+\) of the conjugate moduli, with \(\log^+x=\log\max(1,x)\).
* For every nonzero rational Laurent polynomial \(A\) in the \(p\) variables, \(A(z_i)\ne0\) eventually.

Let \(\mathcal K\) be the set of all limits of
\((\sigma_j z_{i_j},\sigma_j y_{i_j})\) along subsequences with \(i_j\to\infty\), subject to the limiting base point belonging to \(\mathbb T^p\).
Here \(\mathbb T\) is the complex unit circle and the embeddings act on the whole tuple simultaneously.
Use \(\|\cdot\|_{\mathcal K}\) for the supremum of the modulus on this set.

Suppose there is a polynomial
\[
             H\in\mathbb C[Z_1^{\pm1},\ldots,Z_p^{\pm1},Y],
                  \qquad t=\deg_Y H\ge1,\qquad
                  \|H\|_{\mathcal K}<1,                             \tag{1}
\]
in which the last Laurent term of \([Y^t]H\) has coefficient one.
Also assume that for all integers \(j\ge0\) there are
\[
 \begin{split}
   P_j&\in\mathbb Z[Z_1^{\pm1},\ldots,Z_p^{\pm1},Y],\qquad
       P_j=Y^j+\text{terms of smaller degree in }Y,\\
   \|P_j\|_{\mathcal K}&\le C(j+1)^C,\qquad
      \|\alpha\|_\infty\le C(j+1)^C
              \quad\text{for every occurring base exponent }\alpha .
 \end{split}                                                       \tag{2}
\]
The real constant \(C\ge1\) is fixed.
There is no bound on coefficients in (2), and the degrees need not increase from any given recursion.

Then on an infinite subsequence there is a fixed monic polynomial
\[
  \boxed{\quad
       F\in\mathbb Z[Z_1^{\pm1},\ldots,Z_p^{\pm1},Y],\quad
       r=\deg_Y F>0,\quad F(z_i,y_i)=0
       \quad}                                                       \tag{3}
\]
irreducible over \(\mathbb Q(Z)\) in \(Y\).
Moreover, for every \(z\in\mathbb T^p\) **every** complex root \(y\) of \(F(z,Y)\) belongs to the fiber of \(\mathcal K\) at \(z\).
The conclusion includes the limiting repeated roots at an exceptional base point.
In fact the latter property holds using only the limits from the chosen subsequence.

<a id="conjugates"></a>
## An upper estimate and rational dependence for a fixed list

Use a [finite Galois field](../audits/literature/Mil22/readme.md#finite-splitting-field) containing each tuple, with uniform averaging over all automorphisms.
Each single conjugate is counted with its proper multiplicity by restriction.
For a unit the mean absolute value of the logarithm of its modulus is twice its height by the norm formula.
In particular the probability that any base modulus differs from one by more than any fixed positive amount tends to zero.
Thus \(\mathcal K\) is nonempty and compact, by compactness of the ambient bounded annuli and disk and the definition as a set of subsequential limits.

For any fixed finite list \(B_1,\ldots,B_m\) of complex Laurent polynomials in the base and ordinary polynomials in \(Y\), take any \(m\) conjugates of the tuple as rows.
Apply one additional uniformly chosen automorphism \(\sigma\) to the row points and evaluate the same functions, with their coefficients held fixed.
Use \(\Delta_\sigma\) for the resulting determinant.
Then
\[
     \limsup_{i\to\infty}\mathbb E_\sigma\log|\Delta_\sigma|
                       \le\log(m!)+\sum_{j=1}^m\log\|B_j\|_{\mathcal K}.
                                                                    \tag{4}
\]
Here \(\log0=-\infty\).
Indeed replace each norm by that norm plus an arbitrary fixed \(\epsilon>0\).
Every sufficiently late conjugate with all base moduli sufficiently close to one satisfies all these enlarged bounds.
Otherwise a convergent subsequence would violate the definition of the norms.
For fixed \(m\) the probability of a violation by any row tends to zero by the union bound, even though the same \(\sigma\) acts on all rows.
Everywhere else use the determinant expansion and on the exceptional event use the global bounds for this fixed list on the original compact annuli and disk.
Letting \(\epsilon\downarrow0\) proves (4).
The same reasoning applies after any extraction using the corresponding smaller set of limits.

For a fixed list with integral coefficients the row entries are algebraic integers.
If the determinant at some chosen rows is nonzero, its conjugates have mean log modulus at least zero, by the absolute norm.
Furthermore, if the full evaluation matrix of \(m\) fixed integral polynomials on all conjugates has rank less than \(m\) infinitely often, some fixed nontrivial rational linear combination vanishes at infinitely many tuples.
To see this take a subsequence with a fixed maximal independent sublist and take one additional column.
If the rank is zero there is nothing to prove.
Otherwise the unique expression in the independent sublist has rational coefficients by Galois invariance, since automorphisms only permute rows.
By solving on an invertible square minor, each coefficient is a quotient of two algebraic integer determinants with all conjugates bounded in modulus by a fixed constant.
These rational numbers range over a finite set.
Indeed if \(a/b=u/v\) with coprime integers \(a,b\), \(b>0\), and such determinants \(u,v\), then \(v/b\) is integral by an integer linear combination of \(a,b\) giving one.
If the ratio is nonzero, \(u/a=v/b\).
Taking norms bounds \(|a|,b\) by the same constant.
A further subsequence therefore fixes the relation.

<a id="relation"></a>
## Obtaining one fixed polynomial

For an integer \(q\) tending to infinity put \(m=q^3\) and take all
\[
           Z^\alpha Y^j,\qquad
              \alpha\in[-m,m]^p\cap\mathbb Z^p,\quad 0\le j<q.
\]
Write \(n=q(2m+1)^p\) for their number.
Let \(Z^\lambda\) be the last monomial of \([Y^t]H\).
Writing \(j=t u+v\), \(0\le v<t\), replace the column polynomial by
\[
                         Z^{\alpha-u\lambda} H^u Y^v                 \tag{5}
\]
when \(\alpha\) has distance at least \(C_H q\) from all faces of the box, with \(C_H\) larger than the largest coordinate difference of a base exponent of \(H\) from \(\lambda\).
The substitution stays in the space and is triangular with diagonal one, ordering by \(Y\) degree and then by the base exponent.
Hence the determinant is unchanged on **each** set of row points.
This holds with the same complex polynomial \(H\) even after applying the additional automorphism to the points.

Only an \(O_H(q/m)\) fraction of columns are unchanged by the boundary rule.
Their log norms are at most \(q\log M\).
The rest have log norms at most \(t\log M+u\log\rho\) for some fixed \(0<\rho<1\) by (1).
The sum of these bounds is at most \(-c_H n q\) for large \(q\), as the average of \(u\) is \(q/(2t)+O(1)\).
As \(\log(n!)=O_{p}(n\log q)\), first fix \(q\) large enough for a strictly negative right side in (4).
If the original monomials have full evaluation rank infinitely often, choose a nonzero determinant each time.
For the transformed columns it is the very same algebraic integer on those rows and gives its conjugate on their conjugates.
The norm lower bound contradicts (4).
We obtain a fixed relation by the preceding argument.

Factor it over \(\mathbb Q\) after clearing monomials.
Choose an irreducible primitive integral factor \(F=\sum_{j=0}^r a_j(Z)Y^j\) vanishing on a subsequence.
The base hypothesis excludes \(r=0\).
By [primitive factorization](../audits/literature/Hun74/readme.md#primitive-products), using the polynomial rings and inverting the base variables, \(F\) is irreducible over \(\mathbb Q(Z)\) in \(Y\).
Any other rational Laurent polynomial relation holding on infinitely many tuples of this subsequence is divisible by \(F\).
Indeed otherwise the relatively prime polynomials in \(Y\) give by division a combination equal to one over \(\mathbb Q(Z)\), leading on clearing denominators to a forbidden nonzero relation in the base variables.
For every fixed finite space with an integral polynomial basis the rational relations modulo \(F\) therefore account for every dependence of the evaluation columns on the tail.
For this last assertion take an independent sublist modulo \(F\) and apply the rational dependence argument above if it becomes dependent at infinitely many indices.
All further limits use this chosen subsequence.

<a id="index"></a>
## The coefficient index forces zero measure at the leading term

Let \(a=a_r\) and use the [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability Haar measure on \(\mathbb T^p\).
We prove
\[
                               m(a)=0 .                              \tag{6}
\]
We will use that the mean log modulus of any nonzero Laurent polynomial is at least the log modulus of the coefficient at its last lexicographic exponent.
Indeed integrate first in the first variable using the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [centered Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and repeat on the resulting leading coefficient.
The logarithms are integrable and the exceptional zero sets of nonzero coefficient polynomials are null by induction over the variables.
Use [iterated integration](../audits/literature/Tao11/Yin_U001.md#fubini) on these finite probability spaces.
In particular \(m(a)\ge0\).

Fix a large integer \(q>r\).
Choose an integer \(T\ge1\) polynomially bounded in \(q\) so large that all the base exponents in \(P_j\) for \(0\le j<q\), and all in \(F\), have maximum norm at most \(T/3\).
Put \(m=q^3 T\) and use at level \(0\le j<q\) the exponent box
\[
                I_j=[-m-(q-j)T,m+(q-j)T]^p\cap\mathbb Z^p .
\]
In the space spanned by the monomials \(Z^\alpha Y^j\), \(\alpha\in I_j\), use instead the basis \(Z^\alpha P_j\) with the same indices.
Such a substitution and its inverse are integral and triangular by degree, since the base exponents at every lower degree stay in their larger boxes.

In either basis, the rational relations divisible by \(F\) have a basis
\[
        Z^\beta Y^{j-r}F,\qquad
           r\le j<q,\qquad \beta\in J_j
               =\{\beta:\beta+\operatorname{supp}a\subset I_j\}.     \tag{7}
\]
All exponents are integral.
The \(J_j\) are rectangular boxes.
The lower levels fit by the choice of \(T\).
For completeness, in a multiple of \(F\) the leading \(Y\) coefficient is a multiple of \(a\).
In a product of two nonzero Laurent polynomials the coordinate minima and maxima add, since the extreme coefficient polynomials in that coordinate have nonzero product.
The multiplier at the top level is therefore supported in the corresponding \(J_j\).
Subtract the indicated combinations in descending order of the \(Y\) degree.
This proves spanning, and the same top level comparison gives independence.
Use [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) to pass from division over the rational function field to the Laurent polynomial ring.

Write \(R\) for the matrix of the columns (7) in the new basis.
Let \(n\) be the number of these columns, and \(s\) the number of remaining dimensions after subtracting \(n\) from the size of the new basis.
The columns stay independent modulo **every** prime, since the primitive integral \(F\) is nonzero modulo each prime and multiplication of distinct monomials by it is injective on their span.
The change of basis is invertible there as well.
Hence the gcd of the maximal minors of \(R\) is one.

Consider the block of rows at level \(j\) for the columns starting at this top level.
The block is unchanged by the replacement of the monomials by \(Z^\alpha P_j\).
It consists of the coefficient vectors of \(Z^\beta a\), \(\beta\in J_j\).
Its volume is at least \(\exp(|J_j|m(a))\).
Indeed order these columns lexicographically.
The distance from a column to the span of its predecessors is the coefficient two-norm of a product \(aU\) in which \(U\) is \(Z^\beta\) plus a linear combination of earlier monomials.
The norm of the product is its \(L^2\) norm on the torus by orthogonality.
It is at least the exponential of its Mahler measure, by integrating \(\log u\le u-1\) for the squared modulus divided by its mean.
The multiplier has nonnegative measure by its last coefficient one.
Multiplying the distance bounds gives the assertion.

By expanding the Gram determinant as the sum of the squares of all maximal minors, one of these minors in the block has absolute value at least
\[
                      \exp(|J_j|m(a))\binom{|I_j|}{|J_j|}^{-1/2}.
\]
This determinant expansion follows by multilinearity, retaining the choices of distinct rows and summing their permutations.
Choose such a row set in each block.
The combined minor \(D_R\) of \(R\) is block triangular and has these determinants as factors.
The estimates
\[
 \begin{split}
        |J_j|&\asymp m^p,\qquad |I_j|-|J_j|=O_F(m^{p-1}),\\
        n&\asymp q m^p,\qquad s=O_F(m^p+q m^{p-1})=O_F(m^p),\\
        \log |D_R|&\ge n m(a)-O_F(q m^{p-1}\log m)
 \end{split}                                                       \tag{8}
\]
follow from the bounded widths of \(a\), using \(\binom{u}{v}\le u^{u-v}\).
The comparison constants may depend on the fixed base dimension.

Choose \(s\) row points among conjugates so the evaluations of the complementary \(s\) basis polynomials have nonzero determinant \(\Delta\).
This is possible for all sufficiently late indices at each fixed \(q\), by the rank conclusion after (5).
Then \(\Delta/D_R\) is an algebraic integer.
Indeed the full \(s\) by \(n+s\) evaluation matrix \(E\) satisfies \(E R=0\).
Every pair of complementary maximal minors of \(E,R\) is proportional with the same scalar up to sign, with the minor of \(E\) equal to that scalar times the complementary minor of \(R\).
Permute rows of \(R\) so the chosen minor is on top and the corresponding columns of \(E\) first.
Normalize on the right and left respectively to get \(\binom{I}{B}\) and \((-B,I)\), where the binomial denotes stacking.
Expansion at the identity entries gives the same subdeterminant of \(B\) up to sign.
Undoing the normalizations gives scalar \(\Delta/D_R\).
Since an integer linear combination of the maximal minors of \(R\) is one, this scalar is an integer linear combination of minors of \(E\), as required.

The average over automorphisms now gives
\[
          \log |D_R|\le\limsup_i\mathbb E_\sigma\log|\sigma\Delta|
                         \le\log(s!)+O_C(s\log q)
\]
by (4) and (2) for the complementary basis polynomials.
Here the determinant and the chosen conjugates may change with \(i\).
Since \(\log m=O_C(\log q)\), (8) proves (6) on letting \(q\to\infty\).

<a id="branches"></a>
## A test for a branch missing from the limit set

Work on the extracted sequence with its own limit set, still denoted by \(\mathcal K\).
At a point \(z\in\mathbb T^p\) with \(a(z)\ne0\) and nonzero discriminant in \(Y\), all the \(r\) roots are simple.
These points have full measure since the characteristic is zero and \(F\) is irreducible over \(\mathbb Q(Z)\).
Suppose a root \(y_*\) above such a point is missing from \(\mathcal K\).
In a small open neighborhood in the torus this root has a smooth continuation \(b(z)\) and its graph avoids the compact set \(\mathcal K\).
Indeed a small disk around \(y_*\) containing just that root has the same root count throughout a smaller neighborhood by the [strict boundary comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
The integral of \(Y F_Y/F\) on its boundary divided by \(2\pi i\) is the enclosed root by factoring in \(Y\), as in the [local branch argument](Yin_C_G1020_v4.md#motion).
This expression is smooth in the angular variables by differentiation with denominators bounded away from zero.

Choose a nonnegative smooth function \(\phi\) with compact support in that neighborhood and positive integral.
For instance in a small angular box one may multiply rescaled copies of \(\exp(-1/(1-t^2))\) extended by zero at and beyond the endpoints.
The polynomial with smooth coefficient functions
\[
             \sum_{j=0}^{r-1}f_j(z)Y^j
                       =\phi(z)\frac{F(z,Y)}{a(z)(Y-b(z))}
\]
is extended by zero outside the neighborhood, and \(f_{r-1}=\phi\).
It vanishes on \(\mathcal K\) since all points in that set satisfy \(F=0\) and the missing branch avoids it.

Use Fourier coefficients at \(\alpha\in\mathbb Z^p\) by integrating against \(z^{-\alpha}\) in probability measure.
Truncate each \(f_j\) to \(\|\alpha\|_\infty\le m\), and call the resulting Laurent polynomial in all variables \(B_m\).
For every \(A>0\) we have
\[
                            \|B_m\|_{\mathcal K}=O_A(m^{-A}).       \tag{9}
\]
Indeed repeated integration by parts in a coordinate with largest frequency gives arbitrary polynomial decay.
The absolutely convergent series represents the function since the difference is continuous with zero coefficients.
To see the uniqueness directly, convolve in each angular coordinate with \(\left|1+\cdots+z^{n-1}\right|^2/n\), with all powers from zero through \(n-1\).
These nonnegative trigonometric polynomials have integral one and mass outside each fixed neighborhood of one tending to zero by the geometric sum.
The convolutions vanish and converge uniformly to the difference by uniform continuity.
Summing the coefficient tails and using boundedness of \(Y\) on \(\mathcal K\) proves (9).

Take all monomials \(Z^\alpha Y^j\) for \(\|\alpha\|_\infty\le 2m,\ 0\le j<r\).
They are independent modulo \(F\), so at this fixed \(m\) we can choose a nonzero evaluation determinant on sufficiently late tuples.
Let \(n=r(4m+1)^p\) be its size.
At \(j=r-1\) and \(\alpha\in L\mathbb Z^p,\ \|\alpha\|_\infty\le m\), replace those monomials by \(Z^\alpha B_m\).
The positive integer \(L\) is fixed sufficiently large that
\[
       \sum_{\beta\in L\mathbb Z^p\setminus\{0\}}|\widehat\phi(\beta)|
                                        \le\widehat\phi(0)/2 .
\]
This is possible by absolute convergence.
For large \(m\) the number \(s\) of replacements is at least \(c n\) for a fixed \(c>0\).
All replacements fit inside the box.
The determinant of the column transformation has modulus at least \((\widehat\phi(0)/2)^s\).
Indeed its submatrix on the replaced indices is Hermitian with diagonal \(\widehat\phi(0)>0\) and sums of the moduli of off-diagonal entries at most half that number in each row.
Use an entry of greatest modulus in an eigenvector to bound the deviation of each eigenvalue from the diagonal.
The other columns are columns of the identity.

The original determinant has mean conjugate log modulus at least zero.
As in (5), the changed determinant at the conjugate points uses the same fixed transformation, so its mean log modulus is at least \(s\log(\widehat\phi(0)/2)\).
But (4) and (9) bound the upper limit by
\[
                      \log(n!)-A s\log m+O_A(n).
\]
Choose \(A\) with \(Ac>p+1\) and then let \(m\) be large.
This is a contradiction, proving the assertion at the regular base points.

<a id="monic"></a>
## Removing the last denominator and taking limits

At regular base points all the roots have modulus at most \(M\).
The coefficient ratios \(a_j/a\) are therefore uniformly bounded there by the elementary symmetric expressions.
Since the regular points are dense, the inequalities
\[
                   |a_j(z)|\le C_{r,M}|a(z)|\qquad (z\in\mathbb T^p)
                                                                    \tag{10}
\]
extend everywhere.

If \(a\) has at least two terms, choose a coordinate in which it has positive width.
Except on a null set of values of the other coordinates, the section of \(a\) has the original positive width.
Removing the lowest monomial, its mean log modulus is bounded below by the log modulus of each of the two extreme coefficients.
Both coefficient polynomials are nonzero and integral, so both log means are nonnegative by the earlier leading coefficient bound.
As \(m(a)=0\), equality with both extremes holds in almost every section.
The root formula from the two ends puts all the roots of those sections on the unit circle.
Thus (10) gives a common nonzero root of all the \(a_j\) in almost every such section.

This is impossible since the \(a_j\) have no nonunit common factor in the rational Laurent ring.
Over the fraction field in the remaining variables, any nonconstant common factor other than the coordinate itself would descend by primitive factorization to such a factor of the original coefficients.
With the coordinate inverted the coefficients therefore generate the unit ideal over that field by the one variable division algorithm.
Clearing denominators gives a nonzero Laurent polynomial in the remaining variables as a combination, excluding a common root on almost every section.
This also covers \(p=1\), where the remaining field is just \(\mathbb Q\).

It follows that \(a\) is a Laurent monomial with coefficient \(1\) or \(-1\) by (6).
Divide it out to obtain (3).
At any remaining base point, every disk about a root with boundary free of other roots keeps its positive root count for sufficiently close regular base points by the same strict comparison.
Shrinking the disk and using compactness of \(\mathcal K\) gives the asserted membership for every root.
This proves the criterion.
It does not assert an equation for a neighboring variable without the two polynomial conditions, or that a limiting fiber contains a point from every individual finite orbit.

## Assessment history

### Decision all-fibers

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:02 |
| status | proved |
| reason | I accept (1) through (10) after R3143 and R3144. The integral basis changes preserve full rank at every prime and the determinant index controls the leading Mahler measure. The missing branch test replaces a fixed positive fraction of the columns with translates of a uniformly small polynomial. It applies to the actual subsequence, and the last denominator is excluded before taking exceptional fibers. This establishes a criterion with two distinct polynomial hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v3](#statement) | The fixed monic integral equation on a subsequence and inclusion of all its roots over every point of the unit torus in the simultaneous limit set. |
| argument | [Conjugate rows](#conjugates) | Mean determinant bounds and the fixed rational relations. |
| argument | [One factor](#relation) | The triangular replacement and the choice of the same irreducible polynomial. |
| argument | [Leading coefficient](#index) | The integral relation matrix, coprime minors and the logarithmic comparison. |
| argument | [Regular fibers](#branches) | The Fourier test for a branch missing on an open set. |
| argument | [Exceptional fibers](#monic) | Removal of the remaining denominator and continuity of root counts. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The height formula for units. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | The action on conjugates and the norm comparison. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive division over polynomial rings. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The measure on the product torus. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The formula including boundary roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen computation. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | The two orders by nonnegative integration. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | The strict comparison of root counts in disks. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#motion) | The contour formula for a local root. |
| support | [C904 v309](Yin_C_G0904_v309.md#statement) | The height and field conventions in the original comparison. |
| review | [R3143](../audits/reviews/Yin_R_G3143_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3144](../audits/reviews/Yin_R_G3144_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-fibers)
