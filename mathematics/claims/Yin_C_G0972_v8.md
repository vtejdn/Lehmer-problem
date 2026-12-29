---
author: Yin
---

# Two occupied residue classes and the least cost of a polynomial multiple

<a id="statement"></a>
## The gap at every effective order above two

On 29 December 2026 UTC I tested [rotations of one polynomial](../strategies/Yin_S_G0057.md#rotations) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The missing orders in the [five-rotation result](Yin_C_G0345_v910.md#statement) have [genuine examples of zero measure](Yin_C_G0345_v912.md#examples) outside the translated binomials.
We can now separate zero from positive measure at both orders, and compute the least cost of imposing two residue classes on certain small inputs.

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.
For a nonzero integer polynomial \(F\), call its core the monic product over all nonzero roots which are not roots of unity, with their multiplicities.
Fix a modulus \(d\) and a difference \(b\) of two distinct residue classes modulo \(d\).
The effective order of this difference is \(n=d/\gcd(d,b)\).
The occupied classes are those containing exponents of nonzero coefficients.

There is an absolute \(\delta>0\) such that whenever
\[
  F\in\mathbb Z[z]\setminus\{0\},\quad
  \operatorname{supp}F\bmod d=\{a,a+b\},\qquad n\ge3,\qquad
                            m(F)<\delta,
\]
the core belongs to \(\mathbb Z[z^d]\).
Equivalently, every nonzero nontorsion root in this range occurs together with its entire orbit under \(d\)-th root rotations, with equal multiplicity.
In particular, if the two parts on the two classes have no common nonzero root, \(m(F)=0\).

Take a nonconstant monic integer polynomial \(P\) with all roots nonzero and nontorsion, such that distinct roots have distinct \(d\)-th powers.
Write \(\mu=m(P)\).
For fixed classes as above with \(n\ge3\), let \(I(P)\) be the infimum of \(m(F)\) among nonzero integer multiples of \(P\) occupying exactly those two classes.
Then
\[
           \boxed{\quad \min(\delta,d\mu)\le I(P)\le d\mu .\quad}     \tag{1}
\]
When \(d\mu\le\delta\), equality with \(d\mu\) is attained.
When \(d\mu<\delta\), all minimizing multiples have the same core, and the least cost of the cofactor \(F/P\) is \((d-1)\mu\).
The hypotheses on \(P\) hold simultaneously for every \(d\) at sufficiently late [strict degree records](Yin_C_G0901_v163.md#rows).

<a id="rotations"></a>
## Reduction to three directions

Choose \(\delta\le\log 2\).
A polynomial of measure less than \(\delta\) has leading and first nonzero coefficients of absolute value one by the root formula.
Thus the core has integer coefficients by monicity and Galois invariance, and the removed factors have zero measure.
After multiplication by a sign and removal of the initial monomial, write
\[
 F=A+B,\quad A(0)=1,\quad r=\operatorname{ord}_0 B>0,\quad
          A\in\mathbb Z[z^d],\quad B\in z^r\mathbb Z[z^d].
\]
The two classes have difference \(r\equiv\pm b\bmod d\), of order \(n\).
For a primitive \(d\)-th root \(\xi\), put \(\zeta=\xi^r\).
Then \(F(\xi^j z)=A+\zeta^j B\).
All have measure \(m(F)\).
Each also has [root height sum](Yin_C_G0972_v7.md#statement) equal to \(m(F)\).
Indeed \(F\) is primitive, so use [the rational case of (2)](Yin_C_G0972_v7.md#inputs) and invariance of height under multiplication by roots of unity, whose absolute values are one at every place.

For \(n=3,4\) the polynomials \(F(z),F(\xi z),F(\xi^2z)\) give three distinct lines over the quadratic field \(\mathbb Q(\zeta)\) in the span of \(A,B\).
They are distinct since the two supports are disjoint and the three coefficients of \(B\) are different.
If \(3\delta\le\epsilon_2\) in [C972 v7](Yin_C_G0972_v7.md#statement), the [common factor conclusion](Yin_C_G0972_v7.md#scope) gives identical multiplicities of every nonzero nontorsion root.
In particular the core is invariant under rotation by \(\xi\).
The constant term of the core is nonzero, so substitution of \(\xi z\) leaves the polynomial itself fixed, proving the assertion.

For \(n=4\) one may instead use
\[
             (A+B)^2+(A-B)^2=2(A^2+B^2).
\]
Each of these three unscaled polynomials has logarithmic measure \(2m(F)\), the last by multiplication of the other two rotations \(A\pm iB\).
Taking \(6\delta\) at most the [rational threshold](Yin_C_G0345_v1036.md#statement) forces equal nontorsion multiplicities.
Indeed at any root the order in \(A^2+B^2\) is the sum of the orders in \(A+iB,A-iB\).
If \(A+B,A-B\) both have order \(t\), then both \(A,B\) have order at least \(t\).
The two other rotations have orders at least \(t\), so their sum \(2t\) forces equality in both.

For \(n\ge5\) take \(\delta\) at most the uniform threshold for [two occupied classes in C345 v910](Yin_C_G0345_v910.md#statement).
It gives \(B=\pm z^r A\).
Here every nonzero nontorsion root belongs to \(A\) with the same multiplicity since \(1\pm z^r\) has only torsion roots.
The conclusion follows from \(A\in\mathbb Z[z^d]\).
In all cases \(F(z),F(\xi z)\) span the two rows, so any nonzero nontorsion root must belong to both \(A,B\).
If no such root exists, the root formula gives zero measure.
A common factor carrying a positive measure cannot be ignored when testing the unreduced polynomial.

<a id="cost"></a>
## Completion of all orbits at minimum cost

With the original \(P\) in (1), put
\[
          L(z)=\prod_{P(\alpha)=0}(z^d-\alpha^d)
\]
using multiplicities.
This is a monic polynomial in \(\mathbb Z[z^d]\), by algebraic integrality and invariance under conjugation.
Its measure is \(d\mu\) by the root formula.
All roots of each displayed factor are distinct and the lists for distinct roots of \(P\) are disjoint by hypothesis.
Hence \(L\) contains each root of \(P\) with its required multiplicity and \(P\mid L\) over the integers by monic division.

Every admissible \(F\) of measure below \(\delta\) contains every such rotation with multiplicity at least that in \(P\), so \(L\mid F\) over the integers.
Nonnegativity and additivity give the lower estimate of (1).
For representatives \(0\le a_0,a_1<d\) of the required classes use
\[
                         F=(z^{a_0}+z^{a_1})L .
\]
This has the required support and measure \(d\mu\), giving the upper estimate and attainment in the stated range.
If \(d\mu<\delta\), a minimizing multiple has \(L\) as its core because \(F/L\) then has measure zero and all roots of \(L\) are nonzero and nontorsion.
Subtracting \(m(P)\) gives the cofactor assertion.

At sufficiently late [strict records](Yin_C_G0901_v163.md#rows), the minimizing polynomial is up to sign a monic irreducible unit polynomial with no two distinct conjugates differing by a root of unity as a ratio.
This gives the required distinct powers at every \(d\).
When \(\mu<\delta\), the lower estimate of (1) is strictly greater than \(\mu\), excluding [cyclotomic padding](Yin_C_G0345_v903.md#consequences) alone even if \(d\mu\) is large.
The estimate concerns measure in the small input range, complementary to the [degree question posed for a specific five-term family](Yin_C_G0345_v356.md#statement).

The case of effective order two would include every such record with \(d=2\).
Indeed the constant term is nonzero and a polynomial containing only even powers would have two distinct opposite roots.
Thus the two-class condition alone at this order supplies no additional constraint on these records.

## Assessment history

### Decision classes

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:57 |
| status | proved |
| reason | I accept the orbit condition and the bounds. Three rotations over a quadratic field suffice at orders three and four, and completing the orbits attains the lower bound in the specified range. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, core equivalence, row condition, (1), endpoints, cofactor cost and strict records. |
| argument | [Rotations](#rotations) | Common threshold, normalization, heights, both low orders, alternative at four, all higher orders and common roots. |
| argument | [Cost](#cost) | Integral orbit product, multiplicities, both bounds, attainment, minimizers, records, padding and order two. |
| dependency | [Root height sum](Yin_C_G0972_v7.md#statement) | Absolute height with repetition, zero case and (1) at degree bound two. |
| dependency | [Rational normalization](Yin_C_G0972_v7.md#inputs) | Formula (2) for the primitive unrotated polynomial over the rationals. |
| dependency | [Common factors](Yin_C_G0972_v7.md#scope) | Gcd removal and equal nonzero nontorsion multiplicities. |
| dependency | [Rational gap](Yin_C_G0345_v1036.md#statement) | Unscaled measures and common-factor consequence in the order-four alternative. |
| dependency | [Higher orders](Yin_C_G0345_v910.md#statement) | Uniform two-class consequence from order five with unrestricted row gcd. |
| dependency | [Strict improvements](Yin_C_G0901_v163.md#rows) | Monic irreducible units and simultaneous preservation of distinct conjugates under powers. |
| dependency | [Small orders](Yin_C_G0345_v912.md#examples) | Zero-measure examples at three and four outside the signed translates. |
| dependency | [Padding](Yin_C_G0345_v903.md#consequences) | Comparison with multiplication by cyclotomic factors up to sign and monomial. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1 convention, probability arclength, natural logarithm and root formula. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, formula (1.2) after monomial removal, including boundary zeros. |
| dependency | [Absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Local values, field extension, division by degree and torsion invariance. |
| dependency | [Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with products and multiplicities for the zero-measure quotient. |
| review | [R2642](../audits/reviews/Yin_R_G2642_v1.md#finding) | Isolated independent review of both small orders, the general reduction, the cost and its endpoints. |

## Current assessment

[Selected decision](#decision-classes)
