---
author: Yin
---

# Mahler measure of integral multiples of translated Laurent polynomials

<a id="origin"></a>
## Translating the two functions

On 31 December 2026 UTC the main research agent for Sheng Yin proposed using edge roots to detect the translation and averaging over conjugates to compare the two measures.
I developed this argument as a proof delegate for [the products in S77](../strategies/Yin_S_G0077.md#mechanism) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether multiplying two meromorphic functions by arbitrary nonzero complex constants can give an integral equation of smaller positive measure.
The argument applies also when only the characters in a proper subspace of the exponent space occur in the equation.
I use the cited external statements at the indicated scope without a separate review of their proofs.

<a id="statement"></a>
## The lower bound and the characters of the translation

Let \(n\ge1\), let \(A\subset\mathbb Z^n\) be finite and nonempty and let
\[
 P_0(X)=\sum_{u\in A}a_u X^u,\qquad
 0\ne a_u\in\mathbb Z,\qquad \gcd_{u\in A}a_u=1,\qquad
 V=\operatorname{span}_{\mathbb Q}(A-A).
\]
Write \(z^u=\prod_i z_i^{u_i}\) for the corresponding character and use componentwise multiplication and division.
Let \(c\in(\mathbb C^\times)^n\) and suppose that a nonzero integral Laurent polynomial \(P\) is divisible by \(P_0(X/c)\) in \(\mathbb C[X_1^{\pm1},\ldots,X_n^{\pm1}]\).
We use total logarithmic Mahler measure
\[
                 m(F)=\int_{\mathbb T^n}\log|F(z)|\,dz
\]
with natural logarithms and Haar probability, retaining all scalar factors.

For an edge of \(\operatorname{conv}(A)\) with endpoints \(v,v+ld\), where \(l>0\) is integral and \(d\) is primitive integral, write the terms on the edge as \(X^v E(X^d)\).
Here \(E\) has degree \(l\) and nonzero constant term.
Reversing the orientation replaces the roots by their inverses.
We include a segment itself as an edge when the polytope has dimension one.
An algebraic unit is a nonzero number for which both it and its inverse are algebraic integers.

Suppose the directions \(d\) for which \(E\) has at least one algebraic unit root span \(V\) over \(\mathbb Q\).
Then
\[
 \boxed{\quad m(P)\ge\min\{\log 2,m(P_0)\}.\quad}                    \tag{1}
\]
If \(m(P)<\log 2\), then \(c^w\) is an algebraic unit for every \(w\in V\cap\mathbb Z^n\) and \(m(P)\ge m(P_0)\).
In particular full dimension forces every \(c_i\) to be an algebraic unit in this range.
The same conclusions hold if all vertex coefficients of \(P_0\) have the same absolute value, with no hypothesis on the edge roots.
Under either hypothesis \(m(P)<\log 2\) also forces all vertex coefficients of \(P_0\) to be signs.
Neither assertion requires irreducibility.

More generally, suppose \(c^w\) is an algebraic unit for each \(w\in A-A\).
This condition alone gives \(m(P)\ge m(P_0)\) at every measure.
For \(b\in A\) put \(G=X^{-b}P_0\) and \(H_c=G(X/c)=c^b X^{-b}P_0(X/c)\).
The quotient \(P/H_c\) has algebraic integer coefficients.
When \(P_0\) is absolutely irreducible as a Laurent polynomial, one has
\[
 \boxed{\quad m(P)\ge [K_0:\mathbb Q]\,m(P_0),\qquad
             K_0=\mathbb Q(c^w:w\in A-A).\quad}                      \tag{2}
\]
The field in (2) uses the actual support differences.
The [changes of exponents](#powers) and [curve application](#curves) below allow the exponents and the dimension of the support to vary.

<a id="means"></a>
## Convexity of the integral

We use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral convention and logarithmic integrability of a nonzero Laurent polynomial.
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) is the deduction from [Hay59, Part I, §1.2, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including integrability at circle zeros.
For a nonzero complex Laurent polynomial \(F\) define
\[
             R_F(x)=\int_{\mathbb T^n}\log|F(e^x z)|\,dz,
                         \qquad x\in\mathbb R^n .
\]
I checked the [Ronkin convention](../audits/literature/PR04b/readme.md#ronkin) in [PR04b, journal edition, §2, (1), p. 482](../literature/pdf/PR04b.pdf#page=2) and the [unnumbered theorem on p. 483](../literature/pdf/PR04b.pdf#page=3).
Passare and Rullgård attribute convexity to Ronkin for holomorphic functions over a convex open set of logarithmic radii, here all of \(\mathbb R^n\).
This is attribution for the following direct proof in the Laurent case.

Fix \(x\) and \(h\in\mathbb Z^n\).
For \(z\in\mathbb T^n\) set \(L_z(T)=F((e^{x_i}z_iT^{h_i})_i)\).
Almost every \(L_z\) is nonzero since \(L_z(1)\ne0\) almost everywhere.
Write \(L_z(T)=aT^q\prod_j(T-\alpha_j)\) with \(q\in\mathbb Z\), \(a\ne0\) and nonzero roots counted with multiplicity.
The circle mean of \(\log|L_z(e^t Z)|\) in \(Z\) is
\[
             \log|a|+qt+\sum_j\max\{t,\log|\alpha_j|\}.              \tag{3}
\]
For each \(t\), integrating the absolute logarithm first in \(z\) gives a finite integral independent of \(Z\) by rotation invariance.
Thus the mean of (3) in \(z\) equals \(R_F(x+th)\).
It is convex in \(t\), with all secant slopes between the minimum and maximum of \(h\cdot u\) over the support of \(F\), since the least and greatest exponents of \(L_z\) lie in this interval.
Taking the coordinate directions yields a global Lipschitz bound in each coordinate and hence continuity.
Convexity along rational directions follows by changing the scale of \(t\), and approximation by rational directions gives convexity on \(\mathbb R^n\).

If \(v\) is a vertex of the support polytope of \(F\), take an integral \(h\) strictly maximizing \(h\cdot u\) at \(v\).
Such a choice follows by rational approximation and scaling in the open set of strict comparisons.
At \(x=0\) the leading coefficient of \(L_z\) has modulus \(|F_v|\), where \(F_v\) is the coefficient at \(v\).
Equation (3) at zero gives
\[
                             m(F)\ge\log|F_v|.                      \tag{4}
\]
This is the vertex case of the [face bound in C901 v78](Yin_C_G0901_v78.md#faces).
In particular every nonzero integral Laurent polynomial has nonnegative measure and every vertex coefficient of \(P\) is a sign when \(m(P)<\log 2\).

<a id="edges"></a>
## Which characters must be units

Suppose \(m(P)<\log 2\) and write \(P=P_0(X/c)D\).
For a real linear functional the part of a product of maximal weight is the product of the parts of maximal weight, since the latter product is nonzero in the Laurent domain.
Fix an edge as in the statement.
The functionals exposing exactly that edge form a nonempty relatively open subset of \(d^\perp\), given by strict inequalities against the points of \(A\) off the edge.
Choose one avoiding ties between any two exponents of \(D\) whose difference is not parallel to \(d\).
Each forbidden tie cuts out a proper subspace of \(d^\perp\).
When \(n=1\) the zero functional suffices and there are no forbidden ties.

On this face the first factor is \(c^{-v}X^v E(X^d/c^d)\), and the terms of \(D\) on its exposed face are a monomial times a polynomial in \(X^d\) with nonzero constant term.
Indeed lattice points on any line parallel to \(d\) differ by integral multiples of \(d\) by primitivity.
The exposed face of \(P\) is therefore an edge in this same direction, since both extreme terms of the one-variable product survive.
Its polynomial has integral coefficients with constant and leading coefficients in \(\{1,-1\}\) by (4).
Every root is an algebraic unit by applying the monic equations in both orientations.
Thus \(c^d\xi\) is an algebraic unit for every root \(\xi\) of \(E\).
One algebraic unit root suffices to make \(c^d\) a unit.

Products and sums of algebraic integers are integral by [The26b, Commutative Algebra, revision ed88ff78, Lemma 36.7, p. 77, Tag 00GO](../literature/pdf/The26b--algebra-20261002.pdf#page=77).
If \(z^k\) is a unit with \(k>0\), substituting \(T^k\) in monic integral equations for \(z^k\) and \(z^{-k}\) gives the same conclusion for \(z\).
Clearing denominators in a rational expression for \(w\in V\cap\mathbb Z^n\) in the specified edge directions therefore gives the assertion for \(c^w\).

For the vertex calculation we still assume \(m(P)<\log 2\) and initially impose no condition on the edge roots or vertex coefficients of \(P_0\).
Fix a vertex \(v\) of \(P_0\).
Choose an integral functional \(h\) exposing \(v\) and separating the exponents within each of \(P_0,D,P\), by avoiding finitely many hyperplanes.
Substitute \(X_i=T^{h_i}\) and remove the lowest power of \(T\) from each resulting Laurent polynomial.
The product identity persists because lowest exponents add.
The polynomial from \(P\) has both extreme coefficients equal to signs, so every root of the polynomial from \(P_0(X/c)\) is a unit.
Dividing the latter polynomial by its leading coefficient gives algebraic integer coefficients by the elementary symmetric expressions in its roots.
In particular
\[
                     (a_u/a_v)c^{v-u}
        \quad\text{is an algebraic integer for all }u\in A .         \tag{5}
\]
When \(u\) is another vertex, applying (5) with the roles of \(u\) and \(v\) exchanged shows that the inverse is integral too.
If \(|a_u|=|a_v|\) for every pair of vertices, the characters of all vertex differences are units.
Those differences span \(V\) since the vertices affinely span the polytope and their coordinates are rational.
The same clearing of denominators finishes this case.
In either case (5) now implies that \(a_u/a_v\) is a rational algebraic integer for every \(u\in A\), hence an integer by clearing a reduced denominator in its monic equation.
Primitivity forces \(|a_v|=1\).

<a id="quotient"></a>
## Integrality after removing a monomial

Assume only that \(c^w\) is a unit for \(w\in A-A\).
Then
\[
              H_c=\sum_{u\in A}a_u c^{b-u} X^{u-b}
\]
has algebraic integer coefficients and divides \(P\).
Take a finite splitting field \(K\subset\mathbb C\) over \(\mathbb Q\) containing all the indicated units, with group \(\Gamma\) over \(\mathbb Q\) and ring of algebraic integers \(\mathcal O\).
We use the [characteristic zero splitting field and fixed field statements in Mil22, Kea Books, pp. 31, 37, 42, 44–45](../audits/literature/Mil22/readme.md#finite-splitting-field) for the product of their minimal polynomials with repetitions removed.
The quotient \(Q=P/H_c\) belongs to the Laurent ring over \(K\).
Indeed the largest term in lexicographic order of a product is the product of the largest terms.
This determines the largest term of the quotient over \(K\), and subtracting its multiple of \(H_c\) repeats the argument on one fewer term.

More generally, let \(B\mid P\) be a product of finitely many normalized translates of this \(P_0\), each with unit characters on \(A-A\).
Enlarge \(K\) to a common finite splitting field as needed and apply the same leading term argument to \(Q=P/B\).
With \(\sigma\) acting on coefficients put
\[
                       N=\prod_{\sigma\in\Gamma}\sigma B .
\]
Its coefficients are rational by invariance and belong to \(\mathcal O\) by closure under sums and products, so they lie in \(\mathbb Z\).
For every rational prime \(p\) take a prime ideal of \(\mathcal O\) above \(p\) by [The26b, same revision, Lemma 36.17, p. 79, Tag 00GQ](../literature/pdf/The26b--algebra-20261002.pdf#page=79), applied to the integral inclusion \(\mathbb Z\subset\mathcal O\).
By primitivity we can choose \(u\) with \(p\nmid a_u\), so in each conjugate translate the coefficient at \(u-b\) is \(a_u\) times a unit.
All factors therefore survive reduction to the same domain and their product is nonzero there.
Thus \(N\) is primitive.

The identity \(NQ=P\prod_{\sigma\ne1}\sigma B\) has right side in \(\mathcal O[X_1^{\pm1},\ldots,X_n^{\pm1}]\).
Take the least positive integer \(s\) for which all coefficients of \(sQ\) belong to \(\mathcal O\).
Such an integer exists because if \(r>0\) clears the denominators of a monic rational equation \(U(T)\) for a coefficient \(\alpha\), then \(r^{\deg U}U(T/r)\) is a monic integral equation for \(r\alpha\).
If a prime \(p\) divides \(s\), reduction of \(N(sQ)\) modulo \(p\mathcal O\) gives zero.
The largest surviving coefficient of \(N\) in lexicographic order is invertible modulo \(p\mathcal O\), since it is an integer prime to \(p\).
Consequently a nonzero reduction of \(sQ\) would give a nonzero leading term in the product, even over this quotient ring.
Hence all coefficients of \(sQ\) belong to \(p\mathcal O\), contradicting minimality of \(s\).
This proves integrality, in particular for \(B=H_c\).
For full dimension under the edge hypothesis and \(m(P)<\log 2\), the factor \(c^b\) is a unit as well, so the quotient by \(P_0(X/c)\) itself has algebraic integer coefficients.

<a id="average"></a>
## Averaging the conjugates

For each \(\sigma\in\Gamma\), the rule
\[
           w\longmapsto \sigma(c^{-w})
             \qquad(w\in\Lambda=\operatorname{span}_{\mathbb Z}(A-A))
\]
is a homomorphism to \(\mathbb C^\times\).
Extend it to \(\mathbb Z^n\) by adjoining the coordinate vectors one at a time.
If a least positive multiple \(k e_i\) lies in the existing subgroup, take any \(k\)-th root of its value as the value at \(e_i\).
This respects every relation since the multiples in the subgroup have indices in \(k\mathbb Z\).
If no such multiple exists, take the value one.
Write \(z_\sigma\) for the tuple of values at the coordinate vectors and \(x_\sigma=\log|z_\sigma|\) componentwise.
Rotation invariance gives
\[
              \sigma H_c=G(z_\sigma X),\qquad
              m(\sigma H_c)=R_G(x_\sigma).
\]
For \(w\in\Lambda\), the product \(\prod_\sigma\sigma(c^{-w})\) is a rational algebraic unit by invariance and hence a sign.
Thus \(w\cdot\sum_\sigma x_\sigma=0\).
The mean \(\bar x\) of the \(x_\sigma\) annihilates the support of \(G\), so \(G(e^{\bar x}X)=G(X)\).
By [convexity](#means),
\[
             \frac1{|\Gamma|}\sum_\sigma m(\sigma H_c)
                      \ge R_G(\bar x)=m(P_0).                       \tag{6}
\]

For \(Q=P/B\) as above, any vertex coefficient \(\beta\) is a nonzero algebraic integer.
Its product over \(\Gamma\) is a nonzero rational integer.
Applying (4) to the same vertex in every conjugate gives
\[
          \sum_\sigma m(\sigma Q)\ge
                   \log\left|\prod_\sigma \sigma\beta\right|\ge0.
\]
Every \(\sigma B\) divides \(P=\sigma P\).
Logarithmic integrability gives additivity, so averaging \(m(P)=m(\sigma B)+m(\sigma Q)\) and applying (6) to each factor yields
\[
             m(P)\ge j\,m(P_0)                                    \tag{7}
\]
whenever \(B\) is a product of \(j\) normalized translates of this \(P_0\) with unit characters and \(B\mid P\).
Taking \(j=1\) proves the unconditional comparison under the character condition.
Together with the [unit calculation](#edges) this proves (1).

<a id="orbit"></a>
## Counting distinct equations

Continue to assume that the characters on \(A-A\) are units and suppose \(P_0\) is absolutely irreducible.
Then \(H_c\) is prime in the complex Laurent ring.
Indeed translation is an automorphism and monomials are units.
After clearing the least exponent in each variable the irreducible Laurent polynomial gives an irreducible polynomial, since no variable divides it.
It is prime by [The26b, revision ed88ff78, Lemmas 120.5 and 120.10, pp. 288–290, Tags 034T and 0BC1](../literature/pdf/The26b--algebra-20261002.pdf#page=288) over the field \(\mathbb C\).
Inverting the variables keeps its quotient a domain because no monomial vanishes in that quotient.

By the character extension in [the averaging argument](#average), every \(\sigma H_c\) is also a translate of \(G\) with unit characters on \(\Lambda\).
Two distinct such polynomials cannot be associates.
A Laurent unit is a scalar times a monomial, since in each coordinate the difference of the largest and smallest exponents adds under products.
A translation of the same finite support by a lattice vector preserves it only for the zero vector, and the coefficient at zero is always \(a_b\).
Consequently the product of all distinct \(\sigma H_c\) divides \(P\), by successive prime divisibility.

The coefficients of \(H_c\) generate \(K_0\), since dividing by the \(a_u\) recovers \(c^{b-u}\) and their ratios recover the other differences.
Its stabilizer consists of the automorphisms fixing \(K_0\), of order \([K:K_0]\) by the same [splitting field calculation](../audits/literature/Mil22/readme.md#finite-splitting-field) over \(K_0\).
The fibers of \(\sigma\mapsto\sigma H_c\) are the cosets of this stabilizer.
The number of distinct factors is therefore \([K_0:\mathbb Q]\), giving (2) by (7).

<a id="powers"></a>
## Changes of the exponents

First let \(L:\mathbb Z^n\to\mathbb Z^s\) be integral and injective on \(V\) after rational extension.
Replace every exponent \(u\) of \(P_0\) by \(Lu\) to obtain \(P_L\).
The map on the affine span of the support is an affine isomorphism onto its image, so primitivity is preserved and the edges correspond.
If \(Ld=k d'\) with \(k>0\) and \(d'\) primitive, the corresponding edge polynomial becomes \(E(T^k)\).
A unit root of \(E\) gives unit roots of \(E(T^k)\) by the power argument above.
Hence the spanning hypothesis passes to \(LV\).

Also \(m(P_L)=m(P_0)\).
Remove the monomial at \(b\) on both sides.
Choose an integer matrix \(J\) and an integer \(q>0\) such that \(JLw=qw\) on \(V\), by extending a rational inverse on \(LV\) and clearing denominators.
For \(Z\in\mathbb T^s\) and \(Y\in\mathbb T^n\) average the log modulus of
\[
                    \sum_{u\in A} a_u Z^{L(u-b)}Y^{q(u-b)}.
\]
For fixed \(Y\) the extra phases rotate \(Z\) by the tuple with entries \(Y^{Je_i}\).
For fixed \(Z\) the expression is \(G\) evaluated at \(Y^q\) rotated by the tuple with entries \(Z^{Le_i}\).
Each positive integral power of a uniform circle variable is uniform by direct angular integration.
The first order of integration also gives absolute integrability, so the two means agree.
Under either hypothesis of (1) on \(P_0\), the same lower bound therefore holds for any nonzero integral Laurent polynomial divisible over \(\mathbb C\) by a translate of \(P_L\), even when the image has smaller dimension than the ambient space.
Irreducibility of \(P_L\) is unnecessary here.

<a id="curves"></a>
## Rational Laurent series and boundary orders

Let \(f,g\in\mathbb Q((t))^\times\), at least one nonconstant, satisfy a nontrivial complex Laurent relation.
Then the complex ideal of relations is generated by a primitive integral absolutely irreducible equation \(F\), unique up to sign and monomial.
For meromorphic functions on a connected Riemann surface it suffices to have the indicated rational expansions in one local parameter.
Suppose in addition that \(F(f_i,g_i)=0\) for two pairs of nonzero complex Laurent series whose order vectors \((h_i,k_i)\) are linearly independent and whose initial coefficients are roots of unity.
Then the edge hypothesis holds in dimension two.
In particular, for any nonzero integral Laurent polynomial \(P\) satisfying \(P(c_1 f,c_2 g)=0\), (1) holds with \(P_0=F\), and below \(\log 2\) both constants are algebraic units and (2) applies.

To prove this, adapt the [finite support argument of C1012 v1](Yin_C_G1012_v1.md#equation).
For a fixed finite set of Laurent monomials, the coefficients in each degree of \(t\) after substitution give a row of a matrix over \(\mathbb Q\).
A finite subset of the rows spans all the rows over \(\mathbb Q\) because the number of columns is finite.
Solving this finite system by rational elimination gives a basis of rational relations which remains a basis over \(\mathbb C\).
Thus the given complex relation yields a nonzero rational relation, and every complex relation is a complex linear combination of rational relations on its own support.

Interchange the series if necessary so that \(f\) is nonconstant.
It is transcendental over \(\mathbb C\), since a nonzero polynomial over \(\mathbb C\) splits into linear factors and \(\mathbb C((t))\) is a field.
Thus \(g\) is algebraic over \(\mathbb Q(f)\).
Identify \(X\) with \(f\) and clear the denominators and remove the content in \(\mathbb Q[X]\) of the minimal polynomial of \(g\) over \(\mathbb Q(X)\).
Scale the result by a rational constant to give a primitive integral \(F(X,Y)\).
For any relation \(R\in\mathbb Q[X,Y]\), division over \(\mathbb Q(X)\) as in [C1012 v2](Yin_C_G1012_v2.md#equation) gives \(DR=FS\) with \(0\ne D\in\mathbb Q[X]\) and \(S\in\mathbb Q[X,Y]\).
Reduction modulo each irreducible divisor of \(D\) leaves \(F\) nonzero and forces that divisor to divide \(S\).
Canceling successively gives \(F\mid R\).
This uses [Hun74, III.3.9 and III.3.11, pp. 139–140](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) for polynomials over a field and the argument of [Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) over \(\mathbb Q[X]\).
Clearing a monomial gives the Laurent assertion since \(f,g\ne0\).
The finite systems above extend the principal ideal to the whole complex kernel, which is prime because evaluation lands in a field.
The description of Laurent units and integral primitivity give uniqueness.
For meromorphic ratios the same kernel describes global identities, since a meromorphic function vanishing on a nonempty open set vanishes everywhere on a connected surface.
Indeed the set where its germ vanishes is open and closed, as any nonzero meromorphic germ has an isolated zero, a pole or a nonzero value.
In particular this applies to rational functions in \(\mathbb Q(t)^\times\) by expansion at zero.
For a nonconstant first function on a compact connected surface the existence of a complex relation follows from [Mil97, version 1.31, Proposition 1.16, p. 20](../audits/literature/Mil97/Yin_U001.md#surface) by clearing rational denominators.

For either local parametrization write \(f_i=\alpha t_i^h(1+O(t_i))\) and \(g_i=\beta t_i^k(1+O(t_i))\) in its own parameter.
The minimizing face for the functional \((h,k)\) contains at least two support points, since the terms of least order must cancel.
The two independent functionals force dimension two, since a segment could have this property only for functionals orthogonal to its direction.
Thus both faces are edges.
As in the [boundary calculation of C1012 v2](Yin_C_G1012_v2.md#faces), take \(d=(-k,h)/\gcd(|h|,|k|)\).
After division by the endpoint monomial, evaluation of the terms of order zero gives
\[
                            E(\alpha^{d_1}\beta^{d_2})=0 .
\]
This value of the character is a root of unity, and the two directions are independent.
The same reasoning only needs these two character values to be algebraic units.
Finally \(F\mid P(c_1 X,c_2 Y)\) by the kernel just computed, which gives \(F(X/c_1,Y/c_2)\mid P(X,Y)\) by substitution.

<a id="images"></a>
## Equations after taking products and powers

Keep the curve hypotheses with the two independent orders.
For any nonsingular \(2\times2\) integer matrix \(M\), let \(\Phi_M\) have coordinates given by the monomials with exponent rows of \(M\).
Let \(P\) be a nonzero integral Laurent polynomial satisfying
\[
             P\bigl(c\,\Phi_M(f,g)\bigr)=0,\qquad
                   c\in(\mathbb C^\times)^2 .
\]
Then \(m(P)\ge\min\{\log 2,m(F)\}\).
If \(m(P)<\log 2\), all the solutions \(d\) of \(\Phi_M(d)=c\) have algebraic unit coordinates, as does \(c\).
In this case, or whenever \(c\) already has unit coordinates, let \(j\) count the distinct polynomials
\[
                     G(X/d_1,Y/d_2),\qquad \Phi_M(d)=c ,
\]
where \(G\) is \(F\) with a fixed support monomial removed as in (2).
Then \(m(P)\ge j\,m(F)\).

Indeed a lift \(d\) exists by taking complex logarithms, solving the linear system and exponentiating.
The adjugate matrix expresses each \(d_i^{\det M}\) as a monomial in \(c\), proving finiteness of the set of lifts and the unit assertion when \(c\) has unit coordinates.
The integral Laurent polynomial \(Q=P\circ\Phi_M\) is nonzero and has \(m(Q)=m(P)\) by the [exponent change calculation](#powers) for \(L=M^{\mathsf T}\).
For every lift \(d\), the relation \(Q(d_1 f,d_2 g)=0\) gives the translated divisor of \(Q\).
Apply (1) to \(Q\) and each lift, and use \(c=\Phi_M(d)\) for the asserted implication at small measure.
The distinct normalized translates are nonassociate primes by the [same support argument](#orbit), so their product divides \(Q\).
Equation (7) proves the bound with \(j\).
There is no bound required on the entries or on the nonzero determinant of \(M\).

<a id="products"></a>
## Application to the two independent products in S77

Use the prime level, representatives \(T\), modular curve and functions \(H_s\) of [C1013 v1](Yin_C_G1013_v1.md#statement).
For independent \(u,v\in\mathbb Z^T\) put \(h_x=\prod_{s\in T}H_s^{x_s}\) and write \(F_{u,v}\) for the primitive integral equation of \(h_u,h_v\).
Indeed the [expansions (7) in C1013 v1](Yin_C_G1013_v1.md#products) give rational Laurent series with initial signs at each width \(p\) cusp, including for negative exponents.
The two columns of orders on the cusps indexed by \(T\) are the images of \(u,v\) under the [invertible matrix of (9) in C1013 v1](Yin_C_G1013_v1.md#matrix).
Hence two rows are independent, and both functions are nonconstant.
The [compact surface in C1013 v1](Yin_C_G1013_v1.md#charts) gives a complex relation as above.
These are precisely the inputs for the [curve argument](#curves).

Thus every nonzero integral Laurent equation \(P(c_1h_u,c_2h_v)=0\) satisfies
\[
                 m(P)\ge\min\{\log 2,m(F_{u,v})\}.                  \tag{8}
\]
By [the preceding argument](#images), the bound with this same \(F_{u,v}\) persists after replacing \(u,v\) by any two independent integral combinations of them.
If the rational plane contains a nonzero vector supported on at most \(r\) labels, apply [C1013 v3, (1)](Yin_C_G1013_v3.md#statement) to the integral relation \(F_{u,v}\) before translation.
This gives the uniform bound \(\min\{\log 2,\eta_r\}\) in (8).

<a id="limits"></a>
## Scope and boundary cases

Without the hypotheses on edges or vertices the comparison can fail even on a rational line.
For \(P_0=1-2X-Y\), \(c=(2,1)\) and \(P=1-X-Y=P_0(X/2,Y)\), only the edge joining the constant and \(Y\) terms has a unit root.
The circle formula in \(X\) gives \(m(P_0)=\log 2\) since \(|1-Y|\le2\) on the circle, whereas \(m(P)\) is the mean of \(\log\max\{1,|1-Y|\}\), strictly between zero and \(\log 2\).
In lower dimension \(P_0=P=1-X\) in two variables allows \(c=(1,z)\) for every \(z\ne0\), so unrestricted coordinates outside the support cannot be controlled.
The exponent calculation for \(P_L\) requires divisibility by the whole translated polynomial and gives no such comparison for an arbitrary component of it.
For S77 a shrinking sequence of translated equations would require the corresponding untranslated measures to tend to zero.
This argument gives no uniform positive lower bound for all planes with growing minimum support and no resolution of the unrestricted Lehmer problem.

## Assessment history

### Decision translation

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:20 |
| status | proved |
| reason | I adopt (1), (2), (7), the substitutions and (8) after R3085. I checked the rational span of the characters, reduction of a product at one common prime ideal, the conjugate average, and the distinction between the number of normalized factors and the number of lifts. The comparison with the untranslated equation persists for arbitrary nonsingular integral changes of the two exponents. The uniform consequence proved in this version requires a direction of bounded support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v7](#statement) | Translations of a primitive Laurent divisor cannot reduce the measure below the stated minimum under either the edge condition or the vertex condition. Unit characters give the stronger product bound and absolute irreducibility gives an orbit degree factor. |
| argument | [Integral](#means) | Convexity in logarithmic radii. |
| argument | [Characters](#edges) | Two criteria forcing units at small measure. |
| argument | [Integrality](#quotient) | The normalized factors and the remaining coefficients. |
| argument | [Conjugate average](#average) | Comparison for products of translates. |
| argument | [Distinct factors](#orbit) | Orbit size in the absolutely irreducible case. |
| argument | [Exponent changes](#powers) | Invariance of the torus integral. |
| argument | [Curve equations](#curves) | Integral descent and two independent directions. |
| argument | [Products and powers](#images) | Counting distinct equations among the lifts. |
| argument | [Application](#products) | Independent derivative ratio products after translation. |
| argument | [Scope](#limits) | Examples at the boundary. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [PR04b](../audits/literature/PR04b/readme.md#ronkin) | Convexity and normalization. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#faces) | Face bound. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite splitting fields and the fixed field. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=77) | Closure of integral elements, Lemma 36.7. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=79) | Prime ideals above rational primes, Lemma 36.17. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=288) | Factorization in the polynomial ring, Lemmas 120.5 and 120.10. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Principal ideals over a field. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive polynomials. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#surface) | Algebraic dependence on the compact curve. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#equation) | Descent of the equation. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#equation) | Monomial coordinates. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#faces) | Boundary orders. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#statement) | The curve and the functions. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#charts) | Cusp parameters. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#products) | Rational Laurent expansions. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#matrix) | Independence of the order columns. |
| dependency | [C1013 v3](Yin_C_G1013_v3.md#statement) | Bound for sparse directions. |
| review | [R3085](../audits/reviews/Yin_R_G3085_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-translation)
