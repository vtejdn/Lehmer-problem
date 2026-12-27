---
author: Yin
---

# Coefficient heights on a hypersurface and the reciprocal derivative of a five-term equation

<a id="origin"></a>
## Recovering large coefficients

I developed these estimates on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
A strategy delegate proposed the quadratic equation for a reciprocal derivative and the use of rectangular minors to retain its coefficient height after scaling at exceptional places.
Here I give a finite inequality over arbitrary number fields, treat several coordinates of small height and verify the derivative application separately.
The proof uses the [shift volumes](Yin_C_G0345_v997.md#volume) and [complementary minors](Yin_C_G0345_v997.md#minors) for an equation at a point.
The [list estimate in C904 v279](Yin_C_G0904_v279.md#statement) concerns evaluations of polynomials in independent monomials.
In the present application one coordinate is only known to satisfy a quadratic over the other coordinate, which prevents applying that independence condition to the whole tuple.

<a id="statement"></a>
## A finite bound and a specialization

Use natural logarithms and the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
For a nonzero polynomial \(G\) over a number field \(K\), write \(h_{\rm pr}(G)\) for the absolute projective height of its coefficient vector.
Use the [local conventions of C904 v279, (1)](Yin_C_G0904_v279.md#statement).
Thus a nonzero vector has height \(\sum_\nu n_\nu\log\max_i|c_i|_\nu\), with the usual real or complex modulus at infinity and \(|p|_\nu=p^{-1}\) at \(\nu\mid p\).
The weights are local degrees over the corresponding completions of \(\mathbb Q\) divided by the global degree.
Write \(\mathfrak m(G)\) for the same sum with each infinite-place term \(\log\max_i|c_i|_\nu\) replaced by the integral of \(\log|G^\nu|\) over the unit torus with Haar probability.
This uses one polynomial, with the finite terms retained.
The [product formula and local degree count](Yin_C_G0904_v275.md#layers) give invariance under extending the field or scaling the polynomial.

Let \(G\in K[T_1,\ldots,T_l]\) be nonconstant, with \(r_i=\deg_{T_i}G\), and let \(t=(t_1,\ldots,t_l)\) be an algebraic point of \(G=0\).
Take integers \(M_i\ge r_i\) and put
\[
           J=\prod_i(M_i+1),\qquad k=\prod_i(M_i-r_i+1),\qquad s=J-k.
\]
Assume that every polynomial over \(K\) of partial degrees at most \(M_i\) vanishing at \(t\) is a multiple of \(G\).
Then
\[
 \boxed{
 h_{\rm pr}(G)-\sum_i r_i\log2\ \le\ \mathfrak m(G)
 \ \le\ \frac{s}{k}
        \left(\sum_i M_i h(t_i)+\tfrac12\log J\right).}                  \tag{1}
\]

Now use \(G(\mathbf X,Z)\) irreducible over \(K\) of bounded partial degrees in a fixed number of variables with at least one base coordinate and \(n=\deg_ZG\ge1\).
Let \(K,G,\mathbf x,\zeta\) vary along a sequence with \(G(\mathbf x,\zeta)=0\), \(L\to\infty\),
\[
                \max_i h(x_i)=o(L),\qquad h(\zeta)=O(L).
\]
Assume that for each fixed \(B\ge1\), eventually no nonzero polynomial over \(K\) of partial degrees at most \(B\) vanishes at \(\mathbf x\).
For one base coordinate this is just \([K(x):K]\to\infty\).
Then
\[
               \boxed{\quad h_{\rm pr}(G)\le n h(\zeta)+o(L).\quad}      \tag{2}
\]
The condition is over the actual varying coefficient field.
The estimate needs no upper bound on its degree.

**Application to five powers.**
Let \(v>u>0\) be integers, \(w=v-u\) and \(a,b,c\) nonzero integers with \(\gcd(a,b)=1\).
Take
\[
 \begin{split}
 f(T)&=a(T^v+T^{-v})+b(T^u+T^{-u})+c,\qquad
 L=\log\max(|a|,|b|,|c|),\\
 A&=aX+b,\qquad B=aX^{-1}+b,\qquad
 P=vaX+ub,\qquad P^*=vaX^{-1}+ub,\\
 Q&=(PB+P^*A)^2-c^2PP^*,\qquad C_Q=\operatorname{cont}(X^2Q).
 \end{split}
\]
Here \(\operatorname{cont}\) is the positive gcd of the integer coefficients and \(\|\cdot\|_\infty\) below is their maximum absolute value.
Let \(\beta\ne0\) be algebraic with
\[
              f(\beta)=0,\qquad R=\beta f'(\beta)\ne0,\qquad
              x=\beta^w,\qquad y=\beta^u.
\]
Assume \(L\to\infty\), \(\log v=O(L)\), \(vh(\beta)=O(L)\), \(wh(\beta)=o(L)\) and \([\mathbb Q(x):\mathbb Q]\to\infty\).
For any coprime positive integers \(J_0,q\) with \(\log(J_0q)=O(L)\),
\[
 \boxed{
 h\left(\frac{J_0}{qR}\right)-\log q
       \ \ge\ \frac12\left(\log\|X^2Q\|_\infty-\log C_Q\right)-o(L).
 }                                                                       \tag{3}
\]
The two scales are free within the stated bound.
In particular the numerator may contain a prescribed set of prime powers whose product has logarithm \(O(L)\).

<a id="evaluation"></a>
## Evaluation on the box

Let \(\mathcal E\) be the space of coefficient vectors in the box \(0\le e_i\le M_i\).
Under the hypothesis of (1) the \(K\)-kernel of evaluation in \(K(t)\) is spanned by the \(k\) independent columns of the matrix \(C\) whose columns represent
\[
                      \mathbf T^eG,\qquad 0\le e_i\le M_i-r_i .
\]
Partial degrees add in a product and multiplication by \(G\) is injective.
Take a common finite normal field over \(\mathbb Q\) containing \(K(t)\).
Over that field the same columns span the kernel of the rows evaluating at all \(K\)-conjugates of \(t\).
Indeed expansion in a \(K\)-basis of \(K(t)\) gives a matrix of linear conditions over \(K\), and multiplying it by the matrix of the embeddings on that basis gives the evaluation rows.
The embedding matrix is invertible by the Vandermonde determinant on a power basis of the separable extension.
Select \(s\) independent evaluation rows, forming a matrix \(E\).

The maximal minors of \(E\) agree up to complementary signs and a common nonzero factor with the complementary maximal minors of \(C\).
To see this permute the coordinates and use the bases \([I\ D]\) and \(\binom{-D}{I}\).
Expanding along the identity entries in complementary minors gives the same minor of \(D\) up to sign, and a basis change multiplies the whole list by its determinant.
This is the [calculation in C345 v929](Yin_C_G0345_v929.md#determinant).
Take the Euclidean norm on the list of minors at infinity and the maximum at finite places.
The sums of the weighted log norms of the two lists agree by the product formula.

At infinity the Euclidean norm of the minors of \(E\) is at most the product of the row norms by Cauchy–Binet and Hadamard.
The row at a conjugate \(\tau t\) has norm at most
\[
                    \sqrt J\prod_i\max(1,|\tau t_i|_\nu)^{M_i}.
\]
At finite places use the same product without \(\sqrt J\) and the ultrametric determinant bound.
The height of each conjugate coordinate is unchanged under \(\tau\).
Thus the common sum of weighted log norms is at most
\[
                       s\left(\sum_i M_i h(t_i)+\tfrac12\log J\right).
\]

<a id="volume"></a>
## Local lower bounds for the shifts

At a finite place normalize \(G\) by a coefficient of largest modulus.
The normalized reduction is nonzero.
Its distinct monomial translates in the box are independent over the residue field, since multiplication by that reduction is injective.
Hence at least one maximal minor of the normalized columns is a unit.
Undoing the scaling gives the \(k\)-th power of the local maximum coefficient modulus for the norm of the minors of \(C\).

At an infinite place order the shifts lexicographically with the greatest last.
Use the coefficient inner product and orthogonalize in this order.
Each residual is the product of \(G^\nu\) with a polynomial with lexicographic leading coefficient one.
The latter has nonnegative logarithmic measure by successive applications of [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), keeping the leading coefficient in each successive variable.
Here we use [logarithmic integrability on the torus](../audits/literature/Den09/Yin_U001.md#mahler-measure).
By orthogonality of the torus characters the coefficient norm is the \(L^2\) norm.
Its logarithm is at least the mean log modulus by concavity.
The log of the product of the residual norms is therefore at least \(k\) times the mean log modulus of \(G^\nu\).
By Cauchy–Binet that product is the Euclidean norm of the maximal minors.
Summing gives a lower bound \(k\mathfrak m(G)\) for the common sum, proving the upper bound in (1).

At each infinite place a coefficient in one variable of degree at most \(r\) has absolute value at most \(2^r\) times the exponential of the one-variable log measure by the elementary symmetric sums in the root formula.
For a chosen nonzero multivariate coefficient, take the indicated one-variable coefficient polynomial first, integrate the log bound over the other variables and repeat.
Those coefficient polynomials are nonzero since they still contain the chosen coefficient.
This gives the first inequality of (1) by choosing a largest coefficient separately at every infinite place.

<a id="kernel"></a>
## When the last coordinate is algebraic on the hypersurface

Pass to any subsequence with the partial degrees fixed, writing \(r_i\) for the base degrees, \(i\le l-1\).
Fix a box with all base limits \(M\ge\max_i r_i\) and last limit \(N\ge n\).
If \(D\) in that box vanishes at \((\mathbf x,\zeta)\) but is not divisible by \(G\), the two polynomials are coprime over \(K(\mathbf X)\) in \(Z\).
Indeed \(G\) is primitive in \(Z\) and remains irreducible by Gauss's lemma.
As in the [plane calculation of C345 v929](Yin_C_G0345_v929.md#kernel), the Sylvester determinant in \(Z\) is nonzero, of partial degrees at most \(nM+Nr_i\) in the base.
It is the determinant of the coefficient map \((U,V)\mapsto UG+VD\) with \(\deg_Z U<\deg_Z D,\ \deg_Z V<n\).
Coprimality makes the map injective, and the degree bounds count the columns of the two kinds.
Applying the adjugate to the constant coordinate puts this determinant in the ideal of \(G,D\), also for \(D\) independent of \(Z\).
It must vanish at \(\mathbf x\).
The assumed independence excludes this for each fixed box eventually.

Consequently (1) applies with
\[
  \frac{s}{k}=
       \frac{N+1}{N+1-n}\prod_{i<l}\frac{M+1}{M+1-r_i}-1.
\]
Let \(H\) be an upper bound on \(h(\zeta)/L\).
For this box the upper limit of \((h_{\rm pr}(G)-n h(\zeta))/L\) is at most \((Ns/k-n)H\), since \(Ns/k\ge n\), the base contribution is \(o(L)\) and the displayed degrees are fixed.
First let \(M\to\infty\), giving \((Nn/(N+1-n)-n)H\), and then let \(N\to\infty\).
The last expression tends to zero.
There are only finitely many partial degree tuples, proving (2).

<a id="quadratic"></a>
## The equation of the derivative

Work first in \(\mathbb Q(X)\).
The quadratic \(AY^2+cY+B\) is irreducible since its discriminant \(c^2-4AB\) has a simple pole at zero.
For its two roots \(Y_1,Y_2\), the values \(R_i=PY_i-P^*/Y_i\) satisfy
\[
 R_1-R_2=(Y_1-Y_2)(P+P^*A/B).
\]
Here \(PB+P^*A=2(va^2+ub^2)+(u+v)ab(X+X^{-1})\ne0\).
Thus the two values are distinct conjugates.
Using \(Y_1+Y_2=-c/A\) and \(Y_1Y_2=B/A\) gives
\[
 \begin{split}
 AB(R_1+R_2)&=-c(PB-P^*A)=-cwab(X-X^{-1}),\\
 ABR_1R_2&=P^2B^2+(P^*)^2A^2-PP^*(c^2-2AB)=Q .
 \end{split}
\]
At the point under consideration \(A(x)y+c+B(x)/y=0\) and \(R=P(x)y-P^*(x)/y\).
Eventually \(A(x)B(x)\ne0\) by the degree of \(x\).
Thus
\[
           A(x)B(x)R^2+cwab(x-x^{-1})R+Q(x)=0 .
\]
In particular \(\zeta=J_0/(qR)\) satisfies at \(x\) the polynomial
\[
 G_0(X,Z)=X^2\big(q^2QZ^2+J_0q\,cwab(X-X^{-1})Z+J_0^2 AB\big).
\]
It is irreducible over \(\mathbb Q(X)\) since at the generic point its roots are the distinct conjugates \(J_0/(qR_i)\).
The coefficient of \(X^{-2}\) in \(Q\) is \((u+v)^2a^2b^2\), so there is no common factor \(X\) after clearing the Laurent powers.
Any other common factor in \(X\) would yield a common zero of \(AB,X-X^{-1},Q\) at \(X=\epsilon=\pm1\).
There \(AB=0\) would imply \(a\epsilon+b=0\), giving
\(Q=-c^2 w^2 b^2\ne0\).
This proves irreducibility over \(\mathbb Q[X,Z]\).

<a id="scales"></a>
## The two integer scales

The content of \(X^2AB\) is one, since \(\gcd(a^2+b^2,ab)=1\) by coprimality.
At each prime dividing \(q\) the constant coefficient in \(Z\) of \(G_0\) has a coefficient unit at that prime because \(\gcd(J_0,q)=1\).
At every other prime the valuation of the content of \(G_0\) is bounded by the valuation of \(C_Q\) using the coefficient of \(Z^2\).
Consequently
\[
 h_{\rm pr}(G_0)\ \ge\
                 2\log q+\log\|X^2Q\|_\infty-\log C_Q .
\]
The two partial degrees are at most four and two.
The base coordinate has height \(wh(\beta)=o(L)\).
The expression for \(R\) as the sum of four terms gives
\[
  h(R)\le 4(\log v+L+v h(\beta))+\log 4=O(L)
\]
by the local triangle inequalities and the product formula.
Thus \(h(\zeta)\le\log(J_0q)+h(R)=O(L)\).
Applying (2) to \(G_0\) with last degree two proves (3).

<a id="limits"></a>
## Degree and coefficient tests

The leading factor \(n\) in (2) cannot in general be decreased.
For \(G=Z^n-A X\) with a positive integer \(A\to\infty\), take \(x\) a root of unity of increasing degree over \(\mathbb Q\), \(K=\mathbb Q\), \(L=\log A\) and \(\zeta^n=Ax\).
This polynomial is irreducible since it is linear in \(X\) with constant nonzero leading coefficient.
We have \(h_{\rm pr}(G)=L=n h(\zeta)\).
At the other extreme \(G=Z-1+A(X-1)\) vanishes at \((1,1)\) with unbounded coefficient height and both point heights zero.
There the extra relation \(X-1\) violates the box hypothesis.

The application bounds a height from below.
Using it on a shrinking sequence also requires an upper bound with the same two scales and a bound for the content loss at its actual primes.
It alone gives no gap for the factors of a five-term polynomial.

## Assessment history

### Decision height-at-a-dependent-coordinate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:07 |
| status | proved |
| reason | I accept (1) through (3) after R2374. The two matrices have complementary maximal minors over the field of the embeddings, and at finite places the columns stay independent after a single coefficient normalization. I checked the order of the limits in (2), irreducibility over the rational function field in (3) and the content after both integer scalings. The remaining content in (3) must still be paid for in a separate application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v8](#statement) | A finite multidegree estimate, its specialization with one dependent coordinate and the lower bound for the scaled reciprocal derivative. |
| argument | [Conjugate rows](#evaluation) | Exact evaluation kernel and complementary minors. |
| argument | [Local norms](#volume) | Full rank after reduction, shift volumes and coefficient estimates. |
| argument | [Last coordinate](#kernel) | The degree bound on the eliminant and the order of the limits. |
| argument | [Derivative](#quadratic) | Irreducibility of the equation of the scaled reciprocal derivative. |
| argument | [Content](#scales) | Integer content at the chosen coprime scales. |
| argument | [Boundary cases](#limits) | Sharp dependence on the last degree and necessity of the relation condition. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Coefficient and integral height conventions. |
| dependency | [C904 v275](Yin_C_G0904_v275.md#layers) | Product formula and invariance under field extension. |
| dependency | [C345 v929](Yin_C_G0345_v929.md#determinant) | The identity of complementary minors. |
| dependency | [C345 v929](Yin_C_G0345_v929.md#kernel) | The Sylvester determinant applied to the base variables. |
| dependency | [C345 v997](Yin_C_G0345_v997.md#volume) | The volume of shifts on the torus. |
| dependency | [C345 v997](Yin_C_G0345_v997.md#minors) | The two local norms on maximal minors. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula in one variable. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integrability on the torus. |
| review | [R2374](../audits/reviews/Yin_R_G2374_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-height-at-a-dependent-coordinate)
