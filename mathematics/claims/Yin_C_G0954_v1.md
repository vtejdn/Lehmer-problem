---
author: Yin
---

# A Mahler lower bound from the relative width of a face

<a id="origin"></a>
## Can a rare excursion past a cyclotomic edge produce small measure?

A research delegate for Sheng Yin investigated the trace and binomial constructions in working draft D49 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I suggested testing all the interior coefficients after conditioning on a character of the edge.
I then developed the comparison by minimizing over the radii, and a second research delegate proposed retaining extra variables as parameters in the resultant.
The resulting [bound (16)](#face) applies to every proper face of positive width for irreducible polynomials of support dimension at least two.

The [rational kernel](Yin_C_G0949_v2.md#rational), [integral kernel](Yin_C_G0949_v4.md#realization) and [compression](Yin_C_G0951_v1.md#assembly) start with a prescribed smaller polynomial.
An alternative would choose integer coefficients directly, with many independent phases, and force a reciprocal pair to leave the circle only on a set of small measure.
The first test below gives the sharp floor for a trace with at least two independent directions.
The second tests dense polynomials of unbounded degree in every direction by evaluating all their interior terms together on the torsion components of an edge.

<a id="trace"></a>
## A trace in at least two directions

Use probability Haar measure on every compact torus, and write \(m\) for the integral of the logarithm of the modulus.
Let \(G(X)\) be a symmetric integral Laurent polynomial in any number of variables, so \(G(X^{-1})=G(X)\), and let \(Y\) be independent.
For \(F=Y+Y^{-1}-G(X)\), the quadratic root formula and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) give
\[
  m(F)=\int_{|G|>2}\operatorname{arcosh}(|G|/2).
\]
Thus one would need a positive integral tending to zero, including the full cost of all excursions.

Suppose the support of \(G\) spans a space of dimension at least two.
Choose a vertex \(v\) with coefficient \(c\), and set \(Y=T X^v\), a change of variables preserving Haar measure.
At each fixed \(T\) on the circle outside a null set write \(H(T)=m_X(F(X,T X^v))\).
An integral linear functional uniquely maximizing on \(v\) in the support of \(G\) gives the coefficient \(T-c\) at the maximum in the substituted polynomial.
Its value on \(v\) is positive by symmetry.
Jensen in this direction gives \(H(T)\ge\log|T-c|\), as in the [face inequality](Yin_C_G0901_v78.md#faces).
There is also a functional strictly larger on another point than on both \(v\) and \(-v\).
Start with a functional vanishing on \(v\) and positive on a point independent of \(v\), then perturb to a rational functional separating all support points and clear denominators.
The new maximum has a nonzero integer coefficient, giving \(H(T)\ge0\).
For \(|c|=1\) these two bounds give
\[
          m(F)\ge c_3=\int_{\mathbb T}\log^+|1-T|\,dT
                =\frac2\pi\int_0^{\pi/3}\log(2\cos v)\,dv.             \tag{1}
\]
For \(|c|>1\) the first bound alone gives at least \(\log 2\).
The [three independent pairs](Yin_C_G0901_v61.md#statement) give equality in (1) with \(G=X_1+X_1^{-1}+X_2+X_2^{-1}\), after rotations.
The inequality permits arbitrary dependencies among all the other terms of \(G\).

The qualitative gap for this trace already follows from the [bounded partial degree theorem](Yin_C_G0345_v156.md#statement).
In rank at least two, the [face symmetry obstruction](Yin_C_G0901_v78.md#faces) also applies since adjoining the two apices to the centrally symmetric base produces triangular faces over edges of the base.
The conditional maximum gives the sharp constant and will be replaced below by a local mean when no second vertex can be exposed.

<a id="edge"></a>
## An edge with many torsion components

Let \(F\) be a nonzero integral Laurent polynomial on a finite-dimensional torus.
Suppose one proper edge of its Newton polytope has polynomial, up to a signed monomial,
\[
           E(T)=1-\sigma T^g,\qquad T=X^v,\qquad
           \sigma\in\{1,-1\},\quad g\ge1,
\]
where \(v\) is a primitive integer vector.
Complete \(T\) to Laurent coordinates \((T,Z)\) by a unimodular change.
Write \(H(T)=m_Z(F(T,Z))\) whenever the polynomial in the remaining variables is nonzero.
Let \(S\) consist of those \(\zeta\) with \(\zeta^g=\sigma\) for which \(F(\zeta,Z)\) is nonzero as a Laurent polynomial.
Put \(p=|S|/g\).
For any integral vector \(u\) with \(q=u\cdot v>0\), put
\[
  W=\max_{a\in\operatorname{supp}F} u\cdot a
      -\min_{a\in\operatorname{supp}F} u\cdot a,\qquad
  R=W/(qg)\ge1.
\]
Then for every \(x>0\),
\[
 \boxed{\quad m(F)\ \ge
     p\,\tanh(x/2)\left\{-\log(1-e^{-x})-\frac{Rx}{2}\right\}.\quad}      \tag{2}
\]
In particular a fixed positive proportion of surviving components and a bounded ratio \(R\) give a uniform positive lower bound.
Taking \(x=1/(2R)\) gives a bracket at least \(\log(2R)-1/4>0\).
If \(F\) has no torsion hypersurface factor, then \(p=1\), since a vanishing restriction is equivalent to divisibility by \(T-\zeta\) over the cyclotomic field.
This also gives the test for an irreducible integral polynomial of positive measure, since a vanishing restriction would imply divisibility over the integers by the cyclotomic polynomial of \(\zeta\).

<a id="smoothing"></a>
## The price of averaging near all the surviving components

For \(0<r<1\) put \(P_r(z)=(1-r^2)/|1-rz|^2\) on the circle.
For a nonzero one-variable Laurent polynomial \(A\) of width at most \(W\) with \(A(1)\ne0\),
\[
          \int P_r(z)\log|A(z)|\,dz
             \ \ge\ \log|A(1)|+W\log((1+r)/2).                      \tag{3}
\]
Indeed on the circle each linear factor has modulus a constant times \(|1-bz|\) with \(|b|\le1\), by reflection across the circle when necessary.
Its normalized logarithm has Poisson mean \(\log|1-rb|\) by the power series and the Fourier series of \(P_r\).
For \(|b|=1\) use radial limits, since \(|1-sbz|^2\ge s|1-bz|^2\) for \(0<s<1\) and the limiting logarithm is integrable.
The ratio \(|1-rb|/|1-b|\) is at least \((1+r)/2\).
This follows by applying the maximum modulus principle to \((1-b)/(1-rb)\) and taking its maximum on the circle at \(-1\).
Multiplication of the factors proves (3), since the Laurent monomial has modulus one.

Assume \(p>0\), as otherwise (2) follows from nonnegativity of the measure.
The product of \(F(\zeta,Z)\) for \(\zeta\in S\) is a nonzero integral Laurent polynomial in \(Z\).
Indeed the set is Galois stable and the coefficients of the product are algebraic integers fixed by the Galois group.
Consequently
\[
                    \frac{1}{|S|}\sum_{\zeta\in S}H(\zeta)\ge0.       \tag{4}
\]
This sign is required only for the average over the surviving components.

In the coordinates \((T,Z)\) write the action \(X\mapsto X z^u\) as \((T,Z)\mapsto(T z^q,Z z^w)\) for the corresponding integer vector \(w\).
At \(T=\zeta\in S\), for almost every \(Z\) the polynomial \(A(z)=F(\zeta z^q,Z z^w)\) has \(A(1)\ne0\) and width at most \(W\).
Apply (3) and integrate in \(Z\), using invariance under the rotation \(Z\mapsto Z z^w\).
The logarithms are integrable by the [Laurent polynomial integrability argument](Yin_C_G0345_v156.md#grid), and \(P_r\) is bounded for each \(r<1\).
Set \(r=e^{-x/(qg)}\) and \(s=r^q\).
Pushing the Poisson probability forward by \(z\mapsto z^q\) gives the Poisson probability with parameter \(s\), by its Fourier coefficients.
Writing
\[
    \mathcal A(f)=\frac{1}{|S|}\sum_{\zeta\in S}
                         \int_{\mathbb T}P_s(z) f(\zeta z)\,dz ,
\]
we obtain from (4) and \((1+r)/2\ge\sqrt r\) that
\[
                       \mathcal A(H)\ge -Rx/2.                      \tag{5}
\]

The integral functional exposing the given edge annihilates \(v\), hence acts in the remaining coordinates with \(T\) fixed.
Jensen gives \(H(T)\ge\log|E(T)|\) almost everywhere.
Put \(D(T)=H(T)-\log|E(T)|\), so \(D\ge0\) and \(\int D=m(F)\).
At every selected center the Poisson mean of \(\log|E|\) equals \(\log(1-s^g)=\log(1-e^{-x})\), by the same power map.
For \(D\) we may enlarge the sum to all \(g\) centers and divide the resulting average by \(p\).
The uniform average of the rotated Poisson densities over those centers equals \(P_{s^g}(\sigma T^g)\) by the Fourier series.
Its maximum is \((1+e^{-x})/(1-e^{-x})\).
It follows that
\[
 -Rx/2\ \le\ \mathcal A(H)
    \le\ \log(1-e^{-x})+p^{-1}\coth(x/2)\,m(F),
\]
which proves (2).
No separate estimate for any one interior coefficient is needed.

<a id="divisor"></a>
## When only part of the edge is binomial

Suppose instead that \(E(T)=(1-\sigma T^g)B(T)\) up to a signed monomial, where \(B\) is a nonzero integral Laurent polynomial of width \(b\).
Assume all \(g\) restrictions survive.
With the same notation one has
\[
 m(F)\ge \tanh(x/2)\left\{-\log(1-e^{-x})-\frac{Rx}{2}
                         -\frac b g\log(1+e^{-x})\right\}.            \tag{6}
\]
Indeed \(D=H-\log|E|\ge0\) now has mean \(m(F)-m(B)\).
For a reflected linear factor \(|1-cT|\), \(|c|\le1\), the average of its smoothed logarithm over the \(g\) centers equals
\[
 \frac1g\log|1-\sigma (sc)^g|\le\frac1g\log(1+e^{-x}).
\]
The constants outside these factors contribute \(m(B)\).
Thus (5) gives
\[
 -Rx/2\le\log(1-e^{-x})+m(B)+(b/g)\log(1+e^{-x})
                     +\coth(x/2)(m(F)-m(B)).
\]
Dropping the nonpositive net term in \(m(B)\) gives (6).
Since \(b/g\le R-1\), a bounded \(R\) still gives a uniform gap by taking \(x\) sufficiently small.

<a id="controls"></a>
## Scope and tests

For a nonconstant trace \(G\) above with a vertex coefficient \(c=\pm1\), the edge between \(Y\) and \(X^v\) has binomial character \(Y X^{-v}\).
To expose it, extend a functional uniquely maximizing on \(v\) by assigning the \(Y\) exponent the same positive weight as \(v\).
Here \(g=1\), the direction changing only \(Y\) gives \(R=2\), and the restriction at \(Y=c X^v\) tests precisely \(G-c(X^v+X^{-v})\).
If it vanishes the polynomial is a product of two torsion binomials up to a monomial.
Otherwise (2) applies, including in rank one with arbitrarily many interior coefficients.
If a vertex coefficient has larger modulus, Jensen already gives at least \(\log 2\).
Constant traces give zero for absolute value at most two and at least \(\operatorname{arcosh}(3/2)\) otherwise.
For example \(G=X^n+X^{-n}+1\) gives the same [fixed positive two-pair measure](Yin_C_G0901_v69.md#statement) for every \(n\ge1\), while omitting the constant gives the torsion case.

For a dense test let \(n\ge3\) and take
\[
 F_n=(1-X^n)(1-Y^n)+
       \sum_{1\le i,j<n} c_{ij} X^iY^j,\qquad
 c_{ij}=c_{n-i,n-j}\in\mathbb Z\setminus\{0\},\qquad c_{i1}=1 .
\]
On \(X^n=1\) the coefficient of \(Y\) is \(n-1\) at \(X=1\) and \(-1\) at every other component.
Thus \(p=1\), and \(R=1\) in the \(X\) direction for the lower edge.
Every nonzero integral projection to a line takes at least \(n-1\) distinct values, by varying just one coordinate of the interior square.
Every face is signed reciprocal up to a monomial, including the full square.
This family shows the distinction from the [bounded projected support test](Yin_C_G0345_v338.md#statement), the [asymmetric face test](Yin_C_G0901_v78.md#faces) and the [coefficient-dependent directional estimate](Yin_C_G0345_v542.md#statement), whose effective term count grows for the choice \(c_{ij}=1\).

If every restriction vanishes, a product \((1-X^n)K(Y)\) with \(K\) monic integral of positive degree already permits any such measure \(m(K)\).
That operation simply retains the input.
An irreducible family of shrinking positive measure must have \(R\to\infty\) for every sequence of the indicated binomial divisors of edges, whenever they exist.
The following comparison treats dense edges with no such divisor.
A separate argument would be needed for arbitrary univariate inputs.

<a id="comparison"></a>
## A lower bound for the positive part of a conditional difference

I now dispense with the binomial assumption entirely.
The proof chooses a different Poisson radius at each root of a reference polynomial, including repeated roots.
The radii keep the combined density bounded even when roots occur in large clusters.

Let \(A(U,T,Z)\) be a nonzero integral Laurent polynomial in a variable \(T\) and two possibly empty tuples \(U,Z\).
Normalize its \(T\) exponents by a monomial so that their minimum is zero and their maximum is \(W\).
Put \(H_U(T)=m_Z(A(U,T,Z))\), interpreted as \(\log|A(U,T)|\) if there is no \(Z\).
Let \(E(U,T)\) be an integral Laurent polynomial in \(U\), polynomial of degree \(n\ge1\) in \(T\) with nonzero constant coefficient in the Laurent ring.
Assume \(A,E\) are coprime as polynomials in \(T\) over \(\mathbb Q(U,Z)\).
Define
\[
 R=W/n,\qquad M=2R+6,\qquad
 I=\int\big(H_U(T)-\log|E(U,T)|\big)_+\,dU\,dT .
\]
Then
\[
        4M I+(R+1+M)m(E)\ \ge\ 1/4 .                               \tag{7}
\]
In particular, when \(H_U(T)\ge\log|E(U,T)|\) almost everywhere,
\[
                     m(A)\ge\frac{1}{32(R+3)}.                       \tag{8}
\]
Indeed \(I=m(A)-m(E)\) in this case and \(R+1+M\le4M\).

Write \(a(U),b(U)\) for the leading and constant coefficients of \(E\).
For almost every \(U\) both are nonzero.
List the roots of \(E(U,\cdot)\) with multiplicities as \(\beta_i\), write \(\xi_i=\beta_i/|\beta_i|\), \(y_i=|\log|\beta_i||\) and \(Y_0=\sum_i y_i\).
The resultant
\[
             D(U,Z)=a(U)^W\prod_{i=1}^n A(U,\beta_i,Z)
\]
is a nonzero integral Laurent polynomial.
Indeed it is, up to sign, the determinant of \((P,Q)\mapsto PE+QA\) on polynomials of respective degrees less than \(W,n\), with target of degree less than \(W+n\).
Coprimality makes the kernel zero over the rational function field.
Using the first \(W\) monomial multiples of \(E\) and the monomials of degree less than \(n\) as target basis contributes the factor \(a^W\) up to sign.
The remaining determinant is that of multiplication by \(A\) modulo \(E\).
In the basis \(\prod_{j=1}^k(T-\beta_j)\), \(0\le k<n\), that operator is triangular with diagonal \(A(U,\beta_{k+1},Z)\) even at repeated roots.
Thus for almost every \(U\), \(D(U,\cdot)\ne0\) and every \(H_U(\beta_i)\) is finite.

Fix such a parameter, abbreviate \(E_U=E(U,\cdot)\) and let \(I_U\) be the conditional integral in \(T\) defining \(I\).
We will use positive real numbers \(t_i\ge y_i\) and the probability average
\[
        \mathcal B(f)=\frac1n\sum_i\int_{\mathbb T}
                                P_{e^{-t_i}}(T/\xi_i) f(T)\,dT .
\]

<a id="radii"></a>
## Choosing the radii by minimization

For \(t=(t_1,\ldots,t_n)\) put \(z_i=e^{-t_i}\xi_i\) and
\[
 B(t)=-\frac1n\sum_{i,j}\log|1-z_i\overline{z_j}|
     =\frac1n\sum_{k\ge1}\frac{|\sum_i z_i^k|^2}{k}\ \ge\ 0 .
\]
The series follows from the power series for the logarithm.
Choose a minimizer of
\[
                   B(t)+(M-1)\sum_i t_i,\qquad t_i\ge y_i,\quad t_i>0 .
\]
It exists since the linear term bounds each coordinate on sublevel sets and a diagonal term of \(B\) tends to infinity if a coordinate tends to zero.
All other terms are bounded below for this fixed \(n\).
Write
\[
    f_i(t)=\frac1n\sum_j
       \frac{1-|z_i z_j|^2}{|1-z_i\overline{z_j}|^2}.
\]
Differentiating the finite sum gives \(\partial B/\partial t_i=1-f_i(t)\), including both occurrences in the diagonal term.
The minimizing condition is therefore
\[
         f_i(t)\le M,\qquad f_i(t)=M\quad\text{if }t_i>y_i .
\]
The diagonal summand implies \(M\ge\coth(t_i)/n\ge1/(nt_i)\).
In particular \(S=\sum_i t_i\ge1/M\).

The probability density defining \(\mathcal B\) is at most \(4M\) everywhere.
For \(T\) on the circle, choose \(i\) minimizing \(|T-z_i|\).
For every \(j\),
\[
 |1-z_i\overline{z_j}|
 \le |1-T\overline{z_j}|+|T-z_i|\,|z_j|
 \le 2|T-z_j|,\qquad 1-|z_j|^2\le1-|z_i z_j|^2 .
\]
The density is at most \(4 f_i(t)\) by summing these comparisons.

For \(1\le a\le2\) one has \(f_i(at)\ge f_i(t)/2\).
In fact the ratio of \(P_{e^{-au}}\) to \(P_{e^{-u}}\) for \(u>0\) is smallest at angle zero, by the explicit denominators, and there it equals \(\tanh(u/2)/\tanh(au/2)\ge1/a\) by concavity.
Integrate the radial derivative, using \(B(2t)\ge0\), to get
\[
 B(t)\ \ge\ B(t)-B(2t)
       =\int_1^2\sum_i t_i(f_i(at)-1)\,da
       \ \ge\ (M/2)(S-Y_0)-S .                                     \tag{9}
\]
In the last inequality the indices constrained by \(t_i=y_i\) have total weight at most \(Y_0\).

<a id="averages"></a>
## Comparing the two logarithms at the selected radii

For any complex \(w\) with \(|w|\le1\) and \(a\ge b\ge0\) one has
\[
    \log|1-e^{-a}w|\ge\log|1-e^{-b}w|-(a-b)/2 .                     \tag{10}
\]
Indeed \(e^a|1-e^{-a}w|^2=e^a+e^{-a}|w|^2-2\Re w\) is nondecreasing.

The reflected factorization on the circle gives
\[
 \log|E_U(T)|=m(E_U)+\sum_j\log|1-e^{-y_j}T/\xi_j|.
\]
Its average in \(\mathcal B\) uses the logarithm with \(T=e^{-t_i}\xi_i\) in each term, by the Poisson formula proved for (3).
Replacing \(y_j\) by \(t_j\) and applying (10) yields
\[
                  \mathcal B(\log|E_U|)\le m(E_U)-B(t)+S/2.              \tag{11}
\]

For a nonzero polynomial \(C\) of degree at most \(W\), the same Poisson calculation gives
\[
 \int P_{e^{-t_i}}(T/\xi_i)\log|C(T)|\,dT
 \ \ge\ \log|C(\beta_i)|-W\log^+|\beta_i|-Wt_i/2 .                  \tag{12}
\]
To see this first take \(|\beta_i|\le1\).
At radius \(|\beta_i|\) the Poisson mean is at least \(\log|C(\beta_i)|\).
For a root \(\omega\) in the disk this is the inequality \(|1-\bar\omega\beta_i|\ge|\beta_i-\omega|\), obtained by squaring, and for exterior roots it is equality.
At radius one take the boundary value itself.
Moving the reflected factors to radius \(e^{-t_i}\) costs at most \((t_i-y_i)/2\) per factor by (10).
For \(|\beta_i|>1\) apply the disk case at \(1/\overline{\beta_i}\) to \(T^W\overline{C(1/\bar T)}\), which has the same modulus on the circle.

Use (12) with \(C(T)=A(U,T,Z)\) and integrate in \(Z\).
The specialization conditions and logarithmic integrability justify the integrations as for (5).
Since \(\sum_i\log^+|\beta_i|=m(E_U)-\log|a(U)|\), the resultant gives
\[
          \mathcal B(H_U)\ge \frac1n m_Z(D(U,Z))-R m(E_U)-RS/2.      \tag{13}
\]
On the other hand \(\mathcal B(H_U)\le\mathcal B(\log|E_U|)+4M I_U\) by the density bound.
Combining (9), (11) and (13) gives
\[
 4M I_U+(R+1)m(E_U)+M Y_0/2-\frac1n m_Z(D(U,Z))
       \ \ge\ \left(\frac M2-1-\frac{R+1}{2}\right)S
       =\frac M4 S\ \ge\ 1/4 .
\]
Jensen in both directions gives \(Y_0=2m(E_U)-\log|a(U)|-\log|b(U)|\).
Integrate the outer two sides in \(U\) and use nonnegativity of \(m(a),m(b),m(D)\) for nonzero integral Laurent polynomials.
This proves (7) without requiring a measurable choice of minimizers.

<a id="width"></a>
## Arbitrary edges after projection

Let \(F(U,X)\) be an integral Laurent polynomial.
Allow any unimodular choice of monomial coordinates before grouping them as \(U,X\), including the choice of no \(U\).
Project the support to the \(X\) exponents, retaining \(U\) as independent variables in the coefficients.
Suppose the projected polytope has dimension at least two.
Choose a proper edge of that polytope, with vector \(e=g v\) for \(g\ge1\) and \(v\) primitive.
Suppose no nonunit Laurent factor depending only on \(X^v\) divides \(F\) over the algebraic closure of \(\mathbb Q(U)\).

In particular the hypothesis holds for \(F\) irreducible over \(\mathbb Q\).
Indeed the integral basis extension of the primitive \(v\) follows by the Euclidean algorithm.
Complete \(X^v\) to Laurent coordinates and extract the coefficient polynomials in that coordinate, one for each monomial in the other \(X\) coordinates.
A common nonzero root would give a common minimal polynomial over \(\mathbb Q(U)\), and a factorization over that field since the projected support is at least two-dimensional.
Irreducibility survives adjoining these fractions by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), or by localizing the Laurent unique factorization domain at the nonzero \(U\) polynomials.
The polynomial stays a nonunit by its projected dimension.

For any integral vector \(u\) in the projected coordinates with \(u\cdot e>0\), write \(W_u\) for the full width of \(F\) in this direction.
Then
\[
                \boxed{\quad m(F)\ \ge\
                \frac{1}{32\big(3+W_u/(u\cdot e)\big)} .\quad}        \tag{14}
\]
Thus a single edge of fixed positive relative width suffices regardless of its coefficients, subject to the factor hypothesis.

To prove this choose Laurent coordinates \(X^v,Z_1,\ldots,Z_{r-1}\), writing \(Z_i=X^{v_i}\).
Substitute
\[
       X^v=T^q,\qquad Z_i=Z'_i T^{u\cdot v_i},\qquad q=u\cdot v>0 .
\]
This map preserves probability Haar measure by integration in \(Z'\) followed by the power map on \(T\).
Leave \(U\) fixed and normalize the lowest power of \(T\) to zero.
The resulting \(A(U,T,Z')\) has \(T\)-width \(W_u\), since the map of exponents is injective and each projected exponent \(a\) has \(T\)-exponent \(u\cdot a\).
Along the edge the coefficient up to a monomial is \(E_0(U,X^v)\) of degree \(g\) with nonzero constant term.
An integral functional exposing the edge vanishes on \(v\), so it exposes just that coefficient in the remaining variables.
Thus for almost every \((U,T)\), Jensen in \(Z'\) gives \(H_U(T)\ge\log|E_0(U,T^q)|\).
The polynomial \(E(U,T)=E_0(U,T^q)\) has \(T\)-degree \(qg=u\cdot e\).
At any root \(\beta\) of \(E\) over \(\mathbb Q(U)\), the substitution in the remaining variables is invertible and \(X^v=\beta^q\).
The factor hypothesis implies \(A(U,\beta,Z')\ne0\) as a polynomial in the remaining variables, giving coprimality.
Use (8) to obtain (14).

For an irreducible input, join a vertex minimizing \(u\cdot a\) to one maximizing it in the projected polytope by any path of \(l\) edges, where \(W_u>0\).
Some directed edge of the path has increment at least \(W_u/l\), so
\[
                      m(F)\ge\frac1{32(3+l)} .                       \tag{15}
\]
This lower bound depends on the number of edges in the path alone.
In particular a sequence of irreducibles of support dimension at least two with measure tending to zero requires every such path length to tend to infinity, allowing the dimension, directions and endpoints to vary.
For a polygon with \(k\) vertices one may take \(l\le\lfloor k/2\rfloor\) by using the shorter boundary path.

<a id="face"></a>
## The width of any proper face

Let \(F\) be an integral Laurent polynomial irreducible over \(\mathbb Q\) with exponent support of affine dimension at least two.
Write \(P\) for its Newton polytope.
For any nonempty proper face \(Q\) and integral functional \(u\) with \(W_u(Q)>0\),
\[
                 m(F)\ge
                 \frac{1}{32\big(3+W_u(P)/W_u(Q)\big)} .             \tag{16}
\]
Choose an integral supporting functional \(h\) exposing \(Q\).
Such a functional exists because the equalities and strict inequalities specifying the face have rational coefficients.
The projection \(a\mapsto(u\cdot a,h\cdot a)\) has two-dimensional image on \(P\), since \(Q\) has positive width in the first coordinate and the second coordinate is strictly smaller somewhere else.
Use the image lattice as the lattice of the projected exponents.
To see that this is a projection of the form above, divide \(h\) by its content, take a basis of its kernel and complete it by a vector on which the primitive functional is one.
On the kernel use the Euclidean algorithm again so that \(u\) is nonzero on just one basis vector.
The two retained coordinates map isomorphically to the image lattice.
All other coordinates serve as \(U\).
The image of \(Q\) is a proper edge and the first coordinate functional has the stated widths on the polygon and on that edge.
Apply (14).
In particular, on any putative shrinking sequence of such irreducible polynomials the ratio \(W_u(Q)/W_u(P)\) must tend to zero uniformly in the face and direction wherever the denominator is positive.
A one-dimensional support has no proper face of positive width, so this conclusion supplies no direct restriction there.

<a id="transfer"></a>
## What passes to one variable

For any of these integral Laurent polynomials with at least two terms let \(A\) be its actual exponent support and \(k=|A|\).
For \(0<\delta<1\) set
\[
 \eta=(\delta/(48k^2))^{4(k-1)},\qquad
 N=\left\lceil(1+k^2/\eta)/\delta\right\rceil .
\]
By the [finite transfer in C901 v61](Yin_C_G0901_v61.md#transfer), an integer linear map \(L\) to the exponent line satisfies \(m(F_L)\ge m(F)-\delta\) if its kernel contains no nonzero sum of \(N\) differences from \(A-A\).
This uses the [regularization estimate in Proposition 4.10](../audits/literature/BGMP24/Yin_U001.md#bgmp24-u001) at its inspected scope.
The test uses the current support at each input and allows arbitrary coefficient growth and dimension.
Such maps exist separately for every finite support, by taking successive powers of a large integer to separate the finitely many nonzero differences of sums.
The required separation grows with \(k\).
There is no uniform conclusion for arbitrary diagonals or for a single factor with a cofactor of positive measure.
For instance \(Y+Y^{-1}-X-X^{-1}-1\) has positive measure but becomes the constant \(-1\) at \(Y=X\).
A construction using such collisions would need direct control of the full diagonal measure.

## Assessment history

### Decision relative-width

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:56 |
| status | proved |
| reason | I accept (1) through (16) and the finite transfer at the given separation. The conditional comparison survives projection while retaining the other variables as parameters. An arbitrary univariate polynomial has no proper face of positive width. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Trace](#trace) | Sharp constant (1) with arbitrary dependence among the remaining terms. |
| argument | [Trace](#trace) | Two maxima on each fiber and the equality example. |
| statement | [Binomial edge](#edge) | Inequality (2), allowing a subset of surviving components. |
| argument | [Smoothing](#smoothing) | One-variable cost, arithmetic average and combined kernel. |
| statement | [Divisor](#divisor) | Inequality (6) with an additional factor on the edge. |
| argument | [Divisor](#divisor) | Reflected linear factors and their averages. |
| argument | [Controls](#controls) | Trace cases, dense square, vanishing restrictions and comparisons. |
| statement | [Comparison](#comparison) | Positive part estimate (7) for a coprime pair with parameters and consequence (8). |
| argument | [Comparison](#comparison) | Nonzero resultant, leading factors and repeated roots. |
| argument | [Radii](#radii) | Existence of the constrained minimizer, density bound and energy drop. |
| argument | [Averages](#averages) | Reflection, both radial directions, integration of the resultant and constants. |
| statement | [Projected edges](#width) | Relative width (14) and path length (15). |
| argument | [Projected edges](#width) | Localization, change of coordinates, coprimality and the path argument. |
| statement | [Faces](#face) | All proper faces of integral irreducibles with support dimension at least two. |
| argument | [Faces](#face) | Two-dimensional projection using the image lattice and uniformity in (16). |
| statement | [Transfer](#transfer) | Explicit separation condition for a whole univariate specialization. |
| argument | [Transfer](#transfer) | Application of the finite estimate and the collision example. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with zeros on the circle. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#faces) | Leading coefficient estimate and symmetry test. |
| dependency | [C901 v61](Yin_C_G0901_v61.md#statement) | Equality example in (1). |
| dependency | [C345 v156](Yin_C_G0345_v156.md#grid) | Logarithmic integrability on tori. |
| dependency | [C901 v69](Yin_C_G0901_v69.md#statement) | Two-pair example with a unit remainder. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Gauss's lemma for the projected variables. |
| dependency | [C901 v61](Yin_C_G0901_v61.md#transfer) | Finite transfer for general support. |
| dependency | [BGMP24](../audits/literature/BGMP24/Yin_U001.md#bgmp24-u001) | One-variable regularization in Proposition 4.10. |
| support | [C345 v156](Yin_C_G0345_v156.md#statement) | Comparison with bounded partial degree. |
| support | [C345 v338](Yin_C_G0345_v338.md#statement) | Comparison with bounded projected support. |
| support | [C345 v542](Yin_C_G0345_v542.md#statement) | Effective term count in the dense family. |
| review | [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding) | Independent review of the complete argument, including the explicit integral hypothesis in (16), comparison statements and direct inputs. |

## Current assessment

[Selected decision](#decision-relative-width)
