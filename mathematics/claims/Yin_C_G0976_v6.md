---
author: Yin
---

# Small alternating determinants over arbitrary number fields

<a id="statement"></a>
## Recognizing two pencils in any number of variables

On 29 December 2026 UTC I investigated [the classification of inverse images](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
We need a version of [the integral determinant test](Yin_C_G0904_v289.md#statement) for algebraic coefficients.
Two results from [the test for relations of low height](../strategies/Yin_S_G0027.md#mechanism) reduce this to a classification of binomial factors.

Take independent Laurent polynomials \(U,V\) in \(r\ge1\) variables \(X\) over a number field \(K\), coprime over \(\overline{\mathbb Q}\).
Write
\[
           W=U(X)V(Y)-V(X)U(Y)
\]
for a second copy \(Y\) of the variables.
Use [absolute logarithmic Mahler height](Yin_C_G0904_v285.md#statement) \(\mathfrak m\) and [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
There is an absolute \(c_*>0\) such that
\[
   \mathfrak m(W)<c_*
     \quad\Longrightarrow\quad
     \boxed{\quad
       \operatorname{span}_K\{U,V\}
           = X^a\operatorname{span}_K\{1+\xi X^{2b}, X^b\}
                 \quad}                                               \tag{1}
\]
for \(a,b\in\mathbb Z^r,\ b\ne0,\ \xi\in K\).
Here \(\xi\) need not be a root of unity.
For every pencil of this form,
\[
                  \mathfrak m(W)=h(\xi),\qquad h(0)=0 .              \tag{2}
\]
Moreover, if \(n\ge2\) distinct algebraic lines in this pencil have representatives \(P_i\) over \(\overline{\mathbb Q}\), then
\[
           \frac1n\sum_i\mathfrak m(P_i)
                                  \ \ge\ \frac{n-1}{n}h(\xi),        \tag{3}
\]
and equality is attainable for every \(n\).

<a id="mixed"></a>
## Removing all mixed factors except binomials

The matrix of coefficients of \(W\) in the two groups of variables has rank two.
Indeed it is the difference of the outer products in the two orders of the two independent coefficient vectors, and the principal submatrix on two independent columns of the original pair has nonzero determinant.
No nonunit Laurent factor depends only on \(X\).
Such a factor would divide every coefficient in \(Y\), hence both \(U(X),V(X)\) by the same independence.
The two groups are interchangeable.

By [C904 v289, (1)](Yin_C_G0904_v289.md#statement), when \(\mathfrak m(W)\le1\) there is a multiple of \(W\) by separate Laurent polynomials in \(X\) and in \(Y\) with at most \(s_0\) terms for an absolute \(s_0\).
Take \(c_*\) at most one and at most the constant \(c(s_0)\) in [C904 v292, (1)](Yin_C_G0904_v292.md#statement).
Below \(c_*\), every mixed geometric irreducible Laurent factor is a binomial.
We just saw that all geometric irreducible factors are mixed.

<a id="character"></a>
## Reduction to one monomial

Since \(W(X,X)=0\), some binomial factor vanishes on the diagonal, by the domain property.
Up to a scalar and a Laurent monomial this factor is \(X^u-Y^u\) with \(0\ne u\in\mathbb Z^r\).
The vector \(u\) is primitive by irreducibility, since otherwise a difference of powers factors over \(\overline{\mathbb Q}\).
Take \(t=X^u\) as one Laurent variable, writing \(X'\) for the other coordinates, and likewise \(s=Y^u\) and \(Y'\).
This is an invertible monomial change over the integers, since the Euclidean algorithm takes a primitive vector to a coordinate vector by swaps, sign changes and integer shear operations.

Setting \(s=t\) now gives
\[
           U(t,X') V(t,Y')= V(t,X') U(t,Y').
\]
Comparing at a nonzero coefficient of \(V(t,Y')\) in \(Y'\) shows \(U/V=f(t)\in K(t)\).
Write \(f=P/Q\) with coprime \(P,Q\in K[t]\).
Their Bézout identity and \(UQ=VP\) give \(U=HP,\ V=HQ\) for a common Laurent polynomial over \(K\).
The assumed coprimality makes \(H\) a unit, a scalar times a Laurent monomial.
Indeed a product with one-term support forces both factors to have width zero in each variable by multiplying the two extreme coefficients.
Thus up to this common unit the pair consists of ordinary polynomials in \(t\), of maximum degree \(d\ge1\), one of which has nonzero constant term.

<a id="symmetries"></a>
## The finite symmetries of the one-variable function

In the changed coordinates \(P(t)Q(s)-Q(t)P(s)\) is a product of binomials up to a unit.
It has width zero in all other variables, so each factor also has width zero there.
Every factor, up to a Laurent unit, has the form
\[
                        t^j s^k-c,\qquad
                   jk\ne0,\quad\gcd(j,k)=1,\quad c\ne0
\]
over \(\overline{\mathbb Q}\).
The restriction on the indices again follows by factoring a difference of powers.
Choose \(\eta^k=c\) and substitute \(t=z^k,\ s=\eta z^{-j}\).
We obtain \(f(z^k)=f(\eta z^{-j})\), hence \(d|k|=d|j|\).
In fact the two substituted polynomials of a reduced pair remain coprime at every nonzero point.
On clearing negative powers together, one has nonzero constant term and one has degree \(d\) times the absolute exponent, also for inversion.
Thus \(|j|=|k|=1\), and each factor gives an identity \(f(t)=f(g(t))\) for \(g(t)=\eta' t\) or \(\eta'/t\), \(\eta'\ne0\).

Over \(\overline{\mathbb Q}(t)\) the determinant has degree \(d\) in \(s\) and nonzero constant coefficient, since its two coefficient polynomials \(P,Q\) are independent.
It has simple roots.
Indeed \(Q(s)\ne0\) at a root by coprimality, and a repeated root would satisfy \(f'(s)=0\).
The derivative of the nonconstant rational function is nonzero in characteristic zero, so such an \(s\) would be constant over \(\overline{\mathbb Q}\), contrary to \(f(s)=f(t)\).
Consequently the maps \(g\) just found form a group of order \(d\), since composition and inversion preserve the identity and every such identity gives one of the \(d\) distinct roots.

Let \(e\) be the number of rotations in this group, counting the identity.
Their scalars form the full set of \(e\)-th roots of unity, since multiplication by any member permutes the set and hence its product is unchanged.
For each such scalar \(\zeta\), the pair \(P(\zeta t),Q(\zeta t)\) must be a scalar multiple of \(P,Q\) by equality of the fractions and coprimality.
The nonzero constant term fixes the scalar to one.
Thus both are polynomials in \(Z=t^e\).
If all maps are rotations then \(e=d\), giving the span of \(1,Z\).

Otherwise the remaining maps form one coset of the rotations and \(d=2e\).
The reduced pair in \(Z\) consists of polynomials \(P_0,Q_0\) of degree at most two and is invariant as a fraction under \(Z\mapsto c_0/Z\) for some \(c_0\ne0\).
The reversed pair \(Z^2P_0(c_0/Z), Z^2Q_0(c_0/Z)\) is coprime by the same argument as for inversion and hence proportional to \(P_0,Q_0\) by a constant.
Some coefficient of \(Z\) is nonzero, since otherwise all rotations of order dividing \(2e\) in \(t\) would preserve the fraction.
Thus the scalar is \(c_0\).
Comparing the quadratic coefficients shows that in both entries the quadratic coefficient equals \(1/c_0\) times the constant.
As one constant is nonzero, \(\xi=1/c_0\) belongs to \(K\).
The two-dimensional span is exactly that of \(1+\xi Z^2,Z\).
This gives (1) with \(b=eu\) after restoring the common Laurent unit.

<a id="costs"></a>
## The exact costs for the two forms

Multiplying both entries by a Laurent unit or changing the basis over the number field only multiplies \(W\) by a Laurent unit.
Its height is unchanged.
For the displayed basis in (1), put \(Z=X^b,\ Z'=Y^b\).
Ignoring the common monomials, the determinant is
\[
                            (Z'-Z)(1-\xi Z Z').
\]
Every nonconstant character of the torus has uniform distribution on the unit circle, by integrating first in a coordinate with nonzero exponent.
Thus the [binomial height calculation](Yin_C_G0904_v290.md#consequences) gives (2) by additivity, using the constant one for the second factor when \(\xi=0\).

The line of \(Z\) has cost zero.
For \(\xi\ne0\) each other representative is up to a unit
\[
              1-y Z+\xi Z^2=(1-\alpha Z)(1-\beta Z),
                         \qquad \alpha\beta=\xi .
\]
Thus its cost is \(h(\alpha)+h(\beta)\ge h(\xi)\) by the local maximum formula for height.
Equality holds for every root of unity \(\alpha\) and \(\beta=\xi/\alpha\).
Since each \(y\) has at most two such choices, the line of \(Z\) and any \(n-1\) distinct equality lines give attainment.
For \(\xi=0\) use the line of \(Z\) and \(1-\alpha Z\) with distinct roots of unity \(\alpha\).
This proves (3).

## Assessment history

### Decision symmetries

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:45 |
| status | proved |
| reason | I accept the absolute threshold and the exact costs. The factor vanishing on the diagonal determines the monomial, and the symmetries of the reduced fraction give the two possible spans over the original coefficient field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v6 statement](#statement) | All number fields, positive dimensions, independent geometrically coprime pairs, (1)–(3) and attainment for every integer \(n\ge2\). |
| argument | [Mixed factors](#mixed) | Rank, exclusion of pure factors and uniform choice of the threshold. |
| argument | [Character](#character) | Diagonal specialization, integral coordinates and removal of the common unit over \(K\). |
| argument | [Symmetries](#symmetries) | Signed substitutions, simple roots, group order, both cases and descent. |
| argument | [Costs](#costs) | All places, both determinant factors, algebraic lines, zero parameter and equality. |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | Absolute height (1), extension and unit invariance, additivity and the binomial calculation. |
| dependency | [C904 v289](Yin_C_G0904_v289.md#statement) | Rank-two estimate (1) with separate multipliers over the original number field. |
| dependency | [C904 v292](Yin_C_G0904_v292.md#statement) | Contrapositive of (1) at fixed term bound with arbitrary fields and dimensions. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#consequences) | Single character factor in (15), independent of the asymptotic pullback hypothesis. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv math/0701397v2, Sections 1–4, pp. 322–327, scalar height, finite contributions and the zero convention. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, pp. 1–4, centered (1.2) including circle zeros. |
| review | [R2653](../audits/reviews/Yin_R_G2653_v1.md#finding) | Isolated independent review of the factor test, reduction, symmetries, descent to the field and the height formulas. |

## Current assessment

[Selected decision](#decision-symmetries)
