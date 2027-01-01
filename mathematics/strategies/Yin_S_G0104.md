---
author: Yin
---

# Algebraic Hermitian matrices with integral principal minors

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer positive matrix and moment realizations until there is an arithmetic supply at a bounded single denominator or an actual integral representation. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Seek a new argument for the first nonzero rational target across different polynomials before spending further effort on later denominators. |
| parent | [Integral constructions](Yin_S_G0041.md#principal) |

<a id="mechanism"></a>
## Which arithmetic data of a matrix force a gap?

On 1 January 2027 UTC a strategy delegate for Sheng Yin compared the counterexample routes under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The earlier comparison through S103 and the new check of the construction routes left no untested proposed root.
After the [exact coefficient tests](Yin_S_G0103.md#arithmetic) and the [cost of a prescribed pole](Yin_S_G0100.md#exact-order), I selected a new test permitting arbitrary connected graphs and coefficient fields.
The [weighted paths](Yin_S_G0021.md#construction) impose a different condition on a characteristic polynomial.

Require every conjugate of the matrix to be Hermitian and all its principal minors to be algebraic integers.
The norm of the reciprocal characteristic polynomial then supplies an integral polynomial without having to prescribe any target number.
One needs some conjugate with spectral radius greater than two and the sum of all the resulting logarithmic expansions tending to zero.
The [diagonal moment obstruction](../claims/Yin_C_G0917_v221.md#operator) applies when the field needed for those moments is fixed.
Allowing that field to vary leaves an arithmetic question about cycle products in addition to the squared edge moduli.

I asked the delegate to test both unbounded cycle length and bounded length with growing cycle degree.
The test requires all the embeddings at once, including at the attachments of a cycle to the remaining graph.
A comparison using only the characteristic polynomial and deletions of one coordinate should identify which additional integral data are necessary.
Hermitian examples have real trace spectrum, and excluding this construction would still leave other signatures and representations open.

<a id="moments"></a>
## A probability measure at a single coordinate

The [principal minor argument](../claims/Yin_C_G1039_v1.md#statement) gives a uniform spectral gap above two for connected matrices of order at least three, with no bound on the field degree.
The [short cycle and local estimates](../claims/Yin_C_G1039_v3.md#statement) retain that spectral conclusion using only principal minors of order at most 1024.
The full characteristic polynomial then needs its own integrality hypothesis for the measure conclusion.

The [deletion argument](../claims/Yin_C_G1039_v2.md#statement) starts with the characteristic polynomials after deleting up to two coordinates.
It uses products of opposite cofactor coefficients and recovers the rational functions of the two ends of a long path.
The [four-vertex minor](../claims/Yin_C_G1039_v2.md#example) and [three diamonds](../claims/Yin_C_G1039_v3.md#diamonds) show why this is a different condition from integrality of all small principal minors.

I next retained only the diagonal moments of one coordinate.
The [probability measure theorem](../claims/Yin_C_G1039_v4.md#statement) forces a point mass for a visible expansion just beyond the upper endpoint when the lower endpoint is fixed at minus two.
In the symmetric interval it forces the square of the spectral variable to be constant.
The proof first recovers a finite list of short moments.
The masses of the atoms in the limiting circle measures constrain a long interval of the original moments around the first small increase in their exterior contributions.
A uniform bound on the remaining Fourier coefficients in mean square permits a single index to work at the maximizing embedding and for the embedding average.
The resulting [double angle contradiction](../claims/Yin_C_G1039_v4.md#crossing) is independent of the number of embeddings.

For connected matrices having these integral diagonal moments at all vertices, the only possible expansion sufficiently close to two has zero diagonal and scalar square.
The two eigenvalues have equal multiplicity.
The [single-deletion construction](../claims/Yin_C_G1039_v1.md#deletions) shows why the underlying scalar trace problem remains.
I end the search for more graph restrictions of the same kind.

I selected a test for a positive representation of a real trace polynomial by partial fractions, allowing the coefficient field to vary and the numerator to cancel some of the roots.
The degree and leading coefficient must give mass one, and all embeddings must give positive measures after cancellation.
I also assigned a separate test of varying supports among the roots of an unrestricted record with algebraically integral moments.
The latter test cannot presume that a nonreal trace is in the support of a positive measure on a real interval.

<a id="denominators"></a>
## The first arithmetic requirement after a long zero prefix

The [interlacer comparison](../claims/Yin_C_G1039_v5.md#statement) tests the missing integrality on a real trace grid.
Even with the other coefficients free, strict interlacing in that model imposes a large finite height on the constant when the indicated expansion is small.
For a shrinking record with a nonreal trace, [permutations fixing all positive weights](../claims/Yin_C_G1039_v6.md#statement) and [reflection of the first observation](../claims/Yin_C_G1039_v7.md#statement) instead give a [sharp finite height bound](../claims/Yin_C_G1039_v9.md#statement) for that observation without torsion padding.
Adding arbitrary roots of unity changes the support question.
The [first departure estimate](../claims/Yin_C_G1039_v8.md#statement) works with complex weights as well.

For any fixed monic irreducible integer input of positive measure, the [exact disk](../claims/Yin_C_G1039_v10.md#statement) measures the allowed next moment after the long zero prefix and a moment equal to one.
The [denominator criterion](../claims/Yin_C_G1039_v10.md#criterion) is equivalent to the full gap when the variation tends to one.
The [field restriction on totally positive weights](../claims/Yin_C_G1039_v11.md#statement) gives a counterexample to the proposed strengthening to exact positivity.
The [sharp intervals for real exterior roots](../claims/Yin_C_G1039_v14.md#statement) give a separation even with all traces real.
These examples have measures bounded away from zero.

A [long recurrence](../claims/Yin_C_G1039_v12.md#statement) makes the number of neutral roots decisive in the denominator cost.
Without the recurrence there is a [variation threshold](../claims/Yin_C_G1039_v13.md#statement) for bounded common denominators and a [stronger lower bound using successive scales](../claims/Yin_C_G1039_v15.md#statement).
For an interior target and fixed irreducible reciprocal input with a circle root, the last result also realizes every moment with one denominator at most a fixed power of the logarithm of the initial index.
It permits exact total positivity for a single positive expanding root.
The denominator in the target itself is given in advance in these constructions.

The partial support test also led to [a counting bound](../claims/Yin_C_G0933_v253.md#statement) and [a reduction to unions of complete groups](../claims/Yin_C_G0933_v254.md#statement).
The [determinant of two coefficient maps](../claims/Yin_C_G0933_v255.md#statement) and [minimum slope argument](../claims/Yin_C_G0933_v256.md#statement) isolate sufficient conditions for growth of deficits.
Even divergence on every growing support would need a further argument linking these estimates to an integral representation of the input.

I pause this search.
The initial bounded denominator remains unsupplied, and optimizing the later denominators would not supply it.
I would resume for a direct arithmetic source of a bounded target at variation tending to one or for a nontrivial integral representation applicable to the actual small inputs.
The [alternative perturbation test](Yin_S_G0068.md#two-signs) starts with two integer polynomials supplied by the input itself.
