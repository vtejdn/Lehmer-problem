---
author: Yin
---

# Strict contraction of Mahler measure under composition with a circle polynomial

<a id="origin"></a>
## The equality question for one additional output

I developed this argument on 30 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate asked whether an extremal root can survive coefficientwise composition and proposed fixing boundary variables successively in the polarization.
I instead test the loss in the full circle mean.
I keep two parameters on opposite sides of the circle in the [proof by averaging parameters](Yin_C_G0999_v2.md#composition).
The specialization to two variables retains a nonzero quadratic discriminant almost everywhere, even with repeated parameters.
This gives a strict integral inequality and a bound in terms of the first two normalized kernel coefficients.

<a id="statement"></a>
## Equality and a two-coefficient bound

Use probability arclength \(\nu\) on the unit circle, natural logarithms, \(\log^+t=\log\max(1,t)\) for \(t\ge0\), and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                 m(F)=\int\log|F|\,d\nu
                     =\log|b|+\sum_j\log^+|\gamma_j|
\]
for \(F(X)=b\prod_j(X-\gamma_j)\ne0\), with multiplicities.
Take \(N\ge2\) and
\[
  K(X)=\prod_{j=1}^N(1+\xi_j X),\qquad |\xi_j|=1,\qquad
  R(X)=\prod_{j=1}^N(1+a_j X),\qquad a_j\in\mathbb C .
\]
Zero parameters permit \(\deg R<N\).
Use the [Szegő composition](../audits/literature/Pri08/readme.md#composition)
\[
        \beta_j=\binom Nj^{-1}[X^j]K,\qquad
        R\star_N K=\sum_{j=0}^N \beta_j\big([X^j]R\big) X^j .
\]
Then
\[
 \boxed{\quad m(R\star_N K)\le m(R)=\sum_{j=1}^N\log^+|a_j|.\quad}     \tag{1}
\]
Equality holds exactly in the union of the following three cases.
* All \(|a_j|\le1\).
* All \(|a_j|\ge1\).
* All \(\xi_j\) are equal.

For any pair \(a,b\) among the \(a_j\) with \(|a|>1>|b|\),
\[
 \boxed{\quad
           m(R)-m(R\star_N K)
               \ge\frac{(1-|a|^{-2})(1-|b|^2)}{32}
                          |\beta_2-\beta_1^2|.\quad}                 \tag{2}
\]
The right side can vanish even when (1) is strict.
A further bound in the proof uses the mean normalized modulus of one fourth of the discriminant after the other parameters are moved to the circle as in (7).
For a monic real reciprocal \(R\) of degree \(N\) with constant one and positive measure, the two radial cases above are impossible.
Hence the only real kernels of [C917 v193](Yin_C_G0917_v193.md#operators) giving equality are \((1\pm X)^N\) at even \(N\).
On a [strict record](Yin_C_G0933_v35.md#records) of this kind, any other such kernel giving integral coefficients gives an output of measure zero.
The record comparison here uses no padding.
With arbitrary cyclotomic padding a nontrivial kernel still strictly decreases the measure, so an output cannot retain the whole record as a factor.

<a id="polarization"></a>
## Boundary specializations of the polarization

Use the [polarization in C917 v203](Yin_C_G0917_v203.md#polarization),
\[
           \mathcal K(z_1,\ldots,z_N)
                  =\sum_{j=0}^N\beta_j e_j(z_1,\ldots,z_N)
\]
where \(e_j\) are elementary symmetric functions and \(e_0=1\).
It is affine in each variable and symmetric, has diagonal \(K\), and
\(\mathcal K(a_1 X,\ldots,a_N X)=(R\star_N K)(X)\).
A symmetric polynomial affine in each of \(m\) variables is determined by its diagonal, since the elementary symmetric functions form a basis with diagonals \(\binom mj z^j\).
If the diagonal is \(Q\), fixing one variable at \(u\) replaces it by
\[
                   Q_u(z)=Q(z)+(u-z)Q'(z)/m.                       \tag{3}
\]
The diagonal derivatives of the \(m\) slots agree and sum to \(Q'\).

Suppose \(m\ge3\), \(Q\) has degree \(m\) and all its roots lie on the circle, with at least two distinct roots.
Take \(|u|=1,\ Q(u)\ne0\).
We claim \(Q_u\) has degree \(m-1\), all its roots lie on the circle and at least two are distinct.
For \(|z|<1\), a zero of \(Q_u\) would give
\[
                 \frac1{z-u}=\frac1m\sum_{Q(v)=0}\frac1{z-v}.
\]
All the points in this equality lie on the circle \(|z w-1|=|w|\) in the \(w\) plane.
The equation defines a genuine circle because \(1-|z|^2>0\).
Distinct \(v\)'s give distinct points.
Their average is strictly inside that circle, a contradiction.

For a polynomial \(D\) of degree at most \(k\) let \(D^{*k}(z)=z^k\overline{D(1/\bar z)}\).
Since \(Q\) has all roots on the circle, \(Q^{*m}=\eta Q\) for some unimodular \(\eta\).
By (3),
\[
   Q_u^{*(m-1)}=\bar u\,\eta Q_u .
\]
Indeed the coefficient of \(z^j\) in \(Q_u\) is
\((m-j)[z^j]Q/m+u(j+1)[z^{j+1}]Q/m\), and the corresponding reverse conjugate gives the identity.
As \(Q_u(0)\ne0\), the degree is \(m-1\) and absence of zeros inside excludes zeros outside as well.

If \(Q_u=c(z-v)^{m-1}\), then \(u\ne v\) by evaluation at \(u\).
The general solution of (3) in polynomials would be
\[
                      Q=\frac{c}{u-v}(z-v)^m+C(z-u)^m.
\]
Subtraction of the displayed particular solution reduces to \((z-u)Q'=mQ\), with only the stated pure powers as solutions.
Here \(C\ne0\) since \(Q\) has distinct roots.
The fractional linear map \((z-v)/(z-u)\) sends the circle except \(u\) into a line through zero, since there it equals \(v/u\) times its complex conjugate.
At the roots of \(Q\) its \(m\)-th power has one fixed nonzero value.
There are \(m\) distinct values solving that equation, and none is one since \(Q\) has full degree.
Each corresponds to a finite root of \(Q\).
At most two of the values lie on the line, a contradiction.
This proves the claim.

<a id="quadratic"></a>
## Two free variables on opposite sides of the circle

Assume \(K\) has at least two distinct roots.
Fix arbitrary \(c_1,\ldots,c_{N-2}\) on the circle, allowing repetitions, and write
\[
           \mathcal K(c_1 X,\ldots,c_{N-2} X,z,w)
                 =A(X)+B(X)(z+w)+C(X)zw .                          \tag{4}
\]
For all but finitely many \(X\) on the circle, \(A+2Bz+Cz^2\) has degree two and two distinct circle roots.
Indeed, in the successive applications of (3) the omitted case \(Q(u)=0\) at step \(j\) is the vanishing of
\(\mathcal K(c_1 X,\ldots,c_{j-1} X,c_j X,\ldots,c_j X)\).
This is a polynomial in \(X\) of constant term one, so only finitely many exceptions occur.
For \(N=2\) the assertion is the hypothesis on \(K\).

At the remaining \(X\), factoring this quadratic gives
\[
         |C|=|A|>0,\quad |B|<|A|,\quad
          \bar A B=\bar B C,\quad |AC-B^2|=|A|^2-|B|^2 .             \tag{5}
\]
Indeed its normalized factors are \(1+\zeta z,\ 1+\zeta' z\) with distinct unimodular parameters, so \(B/A=(\zeta+\zeta')/2,\ C/A=\zeta\zeta'\).
In particular \(AC-B^2\) is a nonzero polynomial.
As \(A=\mathcal K(c_1X,\ldots,c_{N-2}X,0,0)\), (1) for the radial case \(|a_j|\le1\) gives \(m(A)=0\).
This use of the non-strict estimate follows directly from [C999 v2, (10)](Yin_C_G0999_v2.md#composition) and \(A(0)=1\).

Take \(|b|<1\), put \(w=bX\), and regard (4) at \(z=aX\) as \(U+Va\) with
\[
                 U=A+B w,\qquad V=X(B+C w).
\]
Since \(|X|=1\), (5) gives
\[
           |U|^2-|V|^2=(|A|^2-|B|^2)(1-|b|^2)>0.
\]
Let \(v=1/a\) for the chosen \(|a|>1\).
The reversed affine polynomial \(V+U z\) has zero \(\omega=-V/U\) in the disk.
Use the probability \(\pi_v\) on the boundary obtained by sending a uniform circle variable \(Z\) to \(w'=(v+Z)/(1+\bar v Z)\).
For \(v\ne\omega\),
\[
 \begin{aligned}
   \log|U+Va|&=\log|a|+\int\log|U+V/w'|\,d\pi_v(w')-\mathcal G,\\
   \mathcal G&=-\log\left|\frac{v-\omega}{1-\bar v\omega}\right| .
 \end{aligned}                                                       \tag{6}
\]
In fact the mean of \(\log|V+Uw'|\) is \(\log|U|+\log|1-\bar v\omega|\), by applying [centered Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) to the numerator and denominator after the change of variable.
On the boundary \(|V+Uw'|=|U+V/w'|\).
At \(v=\omega\) use the limit with \(\mathcal G=+\infty\), which is needed on at most finitely many \(X\) for fixed parameters since the input to the logarithm on the left has constant one as a polynomial of \(X\).

By the difference of the two squared moduli in (6),
\[
 \mathcal G\ge
    \frac{(1-|v|^2)(1-|\omega|^2)}{2|1-\bar v\omega|^2}
       \ge\frac{(1-|a|^{-2})(1-|b|^2)}{32}
                           \frac{|AC-B^2|}{|A|^2}.
\]
Here \(-\log(1-u)\ge u\) for \(0\le u<1\), \(|1-\bar v\omega|\le2\) and \(|U|\le2|A|\).
At each boundary choice of \(w'\), the polynomial in \(X\) on the right of (6) inside the logarithm has measure zero, since all its parameters \(c_j,1/w',b\) have modulus at most one.
Integration in \(X\) therefore gives
\[
 \begin{aligned}
 \log|a|-m\big(\mathcal K(c_1X,\ldots,c_{N-2}X,aX,bX)\big)
      &\ge\frac{(1-|a|^{-2})(1-|b|^2)}{32}
                    \int\frac{|AC-B^2|}{|A|^2}\,d\nu\\
      &\ge\frac{(1-|a|^{-2})(1-|b|^2)}{32}\exp(m(AC-B^2)).
 \end{aligned}                                                       \tag{7}
\]
The integrand is bounded by one almost everywhere by (5).
The last step uses the arithmetic and geometric mean comparison and \(m(A)=0\).
The last exponential is strictly positive.
It is at least \(|\beta_2-\beta_1^2|\) by evaluation at zero since \(A(0)=1,\ B(0)=\beta_1,\ C(0)=\beta_2\).

<a id="averaging"></a>
## Averaging the other parameters and the equality cases

The non-strict estimate (1) follows from the [complex coefficient inequality](Yin_C_G0999_v2.md#composition).
All output polynomials here have constant one.
If all \(|a_j|\le1\), their measure is also at least zero, proving equality.
If all \(|a_j|\ge1\), the modulus of the leading coefficient is \(\prod_j|a_j|\), so the root formula gives the other radial equality.
When all \(\xi_j\) are the same \(\xi\), the output is \(R(\xi X)\) and has measure \(m(R)\).

In every remaining case select any indicated pair \(a,b\) and keep them fixed.
Average each of the other parameters of \(\mathcal K(a_1X,\ldots,a_N X)\) to the circle as in [C999 v2](Yin_C_G0999_v2.md#composition).
For a parameter \(a_j\) strictly inside use the boundary image measure \(\pi_{a_j}\).
For one outside use the inverse of the boundary point with law \(\pi_{1/a_j}\), paying \(\log|a_j|\) after reversing the affine function.
Keep boundary parameters fixed.
The inequality for each step is Jensen for an affine function, allowing a zero at the evaluation point by an upper bound for \(-\infty\).
All log integrals over \(X\) and the parameters can be interchanged.
The positive parts are uniformly bounded on the compact domains at each step, and every polynomial in \(X\) has constant one, so the integrals of the negative parts in \(X\) are at most the corresponding positive integrals.
This also justifies the interchange in (6).

The measure of the original output is bounded by the accumulated cost
\(\sum_{j\ {\rm outside\ the\ chosen\ pair}}\log^+|a_j|\)
plus the probability average of the measure on the left of (7).
Thus the loss is bounded below by the average of the first right side of (7).
That quantity is positive for every list of the moved parameters by the quadratic argument and is measurable by the integral formula, so its average is positive.
The bound at zero gives (2) uniformly and the equality classification follows.

For instance \(K=1+X^N\) with \(N\ge3\) has \(\beta_2=\beta_1^2=0\) and distinct roots, so (7) gives strictness in a case left out of the positive numerical bound in (2).
For the reciprocal application with \(m(R)>0\) the constant and leading coefficients are one, so roots occur inside and outside the circle.
A repeated single parameter giving a real kernel has to be \(1\) or \(-1\) by the linear coefficient.
If \(R\) is a strict degree record and the convolution has integer coefficients, the defining minimum through degree \(N\) excludes a positive measure strictly below \(m(R)\).
For \(R=P C\) with \(P\) a monic integral record and \(C\) a monic reciprocal cyclotomic product such that \(R\) is reciprocal with constant one, \(m(R)=m(P)\).
An output divisible by \(P\) would have a monic quotient and therefore measure at least \(m(P)\).
Thus no whole \(P\) survives as a factor of the output under strict contraction.
This does not require simplicity of the remaining roots and gives no uniform decrease independent of their radii.

## Assessment history

### Decision equality-cases

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:44 |
| status | proved |
| reason | I adopt (1), the equality cases, (2) and the record consequences after R2856. I checked that losing the quadratic coefficient at one choice of parameters does not imply identically vanishing discriminant, and that averaging on both sides of the circle handles repetitions. A strict decrease has no uniform size here. Only the unpadded record allows the comparison with the minimum through the original degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v6](#statement) | Strict contraction for a mixed list of root radii, a lower bound for the loss and two consequences for integral coefficients. |
| argument | [Partial specialization](#polarization) | Preservation of at least two directions for a permissible specialization. |
| argument | [Two parameters](#quadratic) | The strict loss when one modulus is above one and one is below. |
| argument | [Remaining parameters](#averaging) | Averaging the strict inequality and verification of all equality cases. |
| dependency | [C917 v203](Yin_C_G0917_v203.md#polarization) | The symmetric multi-affine polynomial. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#composition) | The averaging inequality with the remaining parameters free. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula for a centered disk. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict minimum by degree. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | The real reciprocal kernel convention. |
| support | [Pri08](../audits/literature/Pri08/readme.md#composition) | The general composition estimate and normalization. |
| review | [R2856](../audits/reviews/Yin_R_G2856_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-equality-cases)
