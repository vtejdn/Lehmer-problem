---
author: Yin
---

# Absolute Mahler height of a relation with few projected exponents

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether every sequence of shrinking records forces an algebraic relation of vanishing absolute Mahler height with a bounded number of projected exponents and a component other than a translate of a subtorus. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with an actual relation and a full height estimate reaching the mixed-factor test, or a mechanism producing such an estimate. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

<a id="mechanism"></a>
## Passing from a scalar to a hypersurface

2026-12-26 UTC.
The [conjugate interpolation test](Yin_S_G0026.md#evaluation) measures the value at a prescribed tuple.
Here the coefficients can lie in the splitting field or a larger field and a set of variables remains free.
Use the sum over embeddings of the logarithmic Mahler integrals and the finite log coefficient maxima, divided by the degree of the field as in [C904 v279, (1)](../claims/Yin_C_G0904_v279.md#statement) for a single polynomial.
Seek a uniform positive lower bound when the support projects to at most \(k\) different exponents in a nonempty set of variables and some geometric irreducible factor involving those variables is not a binomial.
The integer coefficient [projected support gap](../claims/Yin_C_G0345_v338.md#statement) allows a different exception involving torsion.
A scalar of very small positive height already prevents that conclusion over varying number fields.
For two projected exponents compare the [sharp joint lower bound](../claims/Yin_C_G0904_v282.md#statement).
For more exponents try a short common presentation for the coefficient rows and a [relative rank test](../claims/Yin_C_G0904_v271.md#statement) on the specialized equation.
Use the full variable orbit before averaging the point heights.

<a id="test"></a>
## What has to be produced

Failure of the [positive gap](../tasks/Yin_T_G0001_v1.md#contract) supplies [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\) and logarithmic measure \(\mu\), with a root of height \(\mu/d\).
The missing step is to construct on some subsequence such polynomials of height \(o(1)\), keeping \(k\) fixed, or proving a gain relative to the actual bound when \(k\) grows.
This would contradict the proposed height threshold.
The separate denominator norms and a limit at one complex embedding do not give that height.
A product of factors \(1-\alpha_i X^{u_i}\) varies all the conjugates and has height at most \(\mu\) if each occurs once, by Jensen and the product formula.
It has only binomial factors.
Any modification must retain the small height while changing this property.
First test the possibility of such a modification and the cost of the same expression at all embeddings.
Do not optimize the support dependence without a construction using it.

<a id="rank"></a>
## From a projection to the rank of the coefficient matrix

2026-12-26T20:10 UTC.
The [estimate for sparse projections](../claims/Yin_C_G0904_v285.md#statement) now applies even over the full splitting field.
The [joint height bound and presentation](../claims/Yin_C_G0904_v284.md#lists) exclude a cheap family of arbitrary partial products by the [zero count](../claims/Yin_C_G0904_v287.md#simultaneous).
One can even [choose a power](../claims/Yin_C_G0904_v286.md#lists) before arbitrary degrees and torsion specializations are considered, subject to the stated scalar height bound.
The height of one block after this selection can tend to zero without a corresponding estimate on the total measure over the rationals.

The phase on a subspace [keeps the infinite cost small](../claims/Yin_C_G0904_v288.md#phase), but the [finite cost](../claims/Yin_C_G0904_v288.md#corollary) diverges on growing subsets of active conjugates of bounded rank.
Even [arbitrary torsion parts](../claims/Yin_C_G0904_v288.md#unrestricted) leave a positive cost when an original root is mixed.
Set aside this construction.

A different test is a polynomial dense in both sets of variables, of bounded rank as a matrix of coefficients.
One example is \(W(z,w)=U(z)V(w)-V(z)U(w)\).
The [four rotations](../claims/Yin_C_G0345_v953.md#rotations) give a pair for every strict record, with a large minimum joint height.
Determine whether the determinant must also have large measure.
Use the [first coefficient estimate](../claims/Yin_C_G0917_v5.md#coefficient) on two slices, allowing transformations of determinant one at each infinite place.
For a positive gap on the original sequence one would still need a small upper bound for a relation with a nonbinomial factor involving both sets of variables.
In particular products of univariate factors can have large joint cost between generators without a lower bound for the product from this test.
A comparison of all fibers of one substitution should keep the actual coefficient field and the degree cost of that substitution.

<a id="determinant"></a>
## The determinant and the full substitution

2026-12-26T20:42 UTC.
The [translation estimate](../claims/Yin_C_G0904_v289.md#determinant) forces the measure of the four-rotation determinant to diverge even if an arbitrary integral translation is allowed before testing the joint height.
The [complete substitution estimate](../claims/Yin_C_G0904_v290.md#statement) gives at least linear growth with the degree of the input outside scalar monomial maps, even if the substitution uses the whole splitting field and has no degree limit.
This leaves the question of an individual selected preimage open.

There is a positive lower bound for the absolute Mahler height of a polynomial of coefficient rank two having a nonbinomial geometric factor involving both groups.
Indeed remove pure factors, which preserves the rank and can only decrease the height.
If the original height is at most one, the [separate presentation](../claims/Yin_C_G0904_v289.md#statement) gives an absolute term bound after two separate multiplications.
Apply the [mixed-factor theorem](../claims/Yin_C_G0904_v292.md#statement) to the polynomial after removal.
The two multipliers need no height estimate.
This proof uses both height comparisons in the same specialization, since taking out only one of the multipliers can leave an arbitrarily large cost from the other.

The rank test has not produced the required small upper estimate on a strict record.
For a family of ranks the new difficulty is the interaction of the first independent rows and columns when the corresponding initial submatrix is singular.
Examine whether one can control the whole quotient of the polynomial by the product of two extreme coefficient polynomials, without charging the ratio of successive orders.
Use this only to address the obstruction to an integral construction.

<a id="height"></a>
## The rank-three estimate and the missing construction

2026-12-26T20:58 UTC.
The [rank-three estimate](../claims/Yin_C_G0904_v293.md#statement) bounds the joint height by a constant times one plus the absolute Mahler height.
It handles a singular initial submatrix by [eliminating the last direction](../claims/Yin_C_G0904_v293.md#elimination) at separated orders and [linearizing the logarithm](../claims/Yin_C_G0904_v293.md#cluster) at nearby orders.
The [absolute lower bound](../claims/Yin_C_G0904_v293.md#gap) now covers arbitrary coefficient fields and both ranks two and three.
The construction on a shrinking sequence is the missing step even for those ranks.
Neither increasing the rank in the estimate nor comparing the available lower constants supplies a small upper bound.
Pause this approach pending a mechanism for the construction or a relation already meeting the height requirement.
