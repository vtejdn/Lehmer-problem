---
author: Yin
---

# Small-measure counterexample constructions and bordered integral pencils

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Defer the construction and positive moment branches pending a supply of integer observations or simultaneous integral data with small total expansion. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume only with actual arithmetic input for the representation or a different integral construction. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Lowering the measure of a degree record by a rational isometry](Yin_S_G0039.md#endpoints) | Absorbed on 2026-12-30 UTC together with the rational-isometry Krylov-span, trace-coordinate rotation, and multiplier-modulus bounds in C957v1 to v10. |
| predecessor | [Products of integral involutions for positive forms differing by a square](Yin_S_G0040.md#denominators) | Absorbed on 2026-12-30 UTC together with the rank-one form-pair involution realization and rational-isometry clearing-denominator lower bounds in C958v1 to v8 and C933v197 to v198. |
| predecessor | [Clearing denominators in the trace of a cyclic matrix product](Yin_S_G0061.md#separate) | Absorbed on 2026-12-30 UTC together with the dihedral orbit-sum and second-moment denominator bounds for cyclic 2x2 matrix products in C985v1 to v8. |

<a id="circulant"></a>
## What an integral reflection must achieve

On 30 December 2026 UTC I tested a proposed construction using an integral circulant form of negative index one, a reflection on a positive coordinate space and a cyclic shift.
[The displacement estimate](../claims/Yin_C_G0991_v1.md#statement) controls the total expansion, and nonvanishing of the characteristic polynomial at one suffices for positive measure.
The choice of the form precedes the choice of the spectrum.
In the scalar family the [sharp denominator examples](../claims/Yin_C_G0991_v1.md#equality) attain shrinking displacement and positive measure, but the cost of clearing the polynomial is the logarithm of its growing denominator.

With an integral reflection, boundedly many crossing positions for a shift moving the negative line are impossible along a shrinking sequence.
[Nonpositive off-diagonal entries](../claims/Yin_C_G0991_v1.md#crossings) force such a shift on a component.
For signed entries the graph of nonzero squares on two layers still fails by [the projection onto layer sums](../claims/Yin_C_G0991_v2.md#statement).
This argument includes all the specified unbalanced graphs with a bounded common divisor of the two populations.
The [general projection test](../claims/Yin_C_G0991_v2.md#general) needs a weight giving both integral moments and bounded mass.

I keep the construction route paused.
Reconsider it for a choice giving an integral characteristic polynomial, exterior spectrum and vanishing displacement together or for a uniform transfer of integrality to such a weight.
Failure of the displacement test supplies no general lower bound on measure.

<a id="lattice-choice"></a>
## Why the lattice must be selected from the spectrum

2026-12-30 UTC: Promoted to the independent counterexample and matrix-pencil construction root trunk, coordinating paused construction subroutes ([S21](Yin_S_G0021.md#route), [S31](Yin_S_G0031.md#route), [S36](Yin_S_G0036.md#route), [S50](Yin_S_G0050.md#route), [S56](Yin_S_G0056.md#route), [S58](Yin_S_G0058.md#route), [S65](Yin_S_G0065.md#route)) and absorbing the closely related matrix/operator routes [S39](Yin_S_G0039.md#endpoints) ([C957v10](../claims/Yin_C_G0957_v10.md#statement)), [S40](Yin_S_G0040.md#denominators) ([C958v8](../claims/Yin_C_G0958_v8.md#rankone)) and [S61](Yin_S_G0061.md#separate) ([C985v8](../claims/Yin_C_G0985_v8.md#statement)).
Across all four absorbed matrix models, target-first realizations achieve the infimum on any supplied reciprocal spectrum, whereas target-free integral coefficient or denominator clearing incurs unbounded lattice or orbit-sum growth without a new global cancellation mechanism.

On 28 December 2026 UTC I paused the route and its branches after both tests of the large entries.
For a [fixed spectrum with an auxiliary prime cyclotomic factor](../claims/Yin_C_G0959_v10.md#statement), even polynomial bounds on the initial matrices permit distinct lattices with sharply different requirements on the entries in standard coordinates.
The [irreducible comparison](../claims/Yin_C_G0959_v11.md#statement) does the same on the Salem lattice itself.
A shift and one indefinite plane admit small coordinates, but a change of integral lattice at three forces large entries in every extension, even in arbitrarily high dimension.
The numbers tend to seven.
This rules out an upper estimate from the initial matrix bounds alone and leaves selection from the spectrum open.

For the direct construction, one can [eliminate the kernel of the bordering covector](../claims/Yin_C_G0959_v12.md#proposal).
When the exterior root approaches one there are [at most two effective blocks](../claims/Yin_C_G0959_v12.md#bound) eventually.
Two effective blocks and vanishing cost would force unbounded logarithmic determinant per visible pole on at least one of them.
A [single dominant affine skew entry](../claims/Yin_C_G0959_v12.md#slope) also has a uniform restriction.
These tests leave arbitrary coupling in one large block.
Resume for a method of choosing the lattice from a putative small spectrum with an upper estimate on the required entries, or for a construction controlling the integer border equation and the positive cost together in that remaining range.

<a id="reverse"></a>
## Can the large coordinates be forced or used?

On 28 December 2026 UTC I chose two tests of the remaining obstruction.
The [standard integral form](../claims/Yin_C_G0959_v7.md#test) permits either projection away from the fixed space or up to four powers on each coordinate.
The [size bound](../claims/Yin_C_G0959_v7.md#size) for two copies needs only scalar extra factors.
For every such presentation at cost at most three times the logarithmic measure, the [sparse sums argument](../claims/Yin_C_G0959_v9.md#application) forces large Euclidean expansion as the measure tends to zero.
Both the lattice estimate independent of the basis and the estimate using the given coordinate vectors are available.
In particular, for a bounded number of exterior roots, a polynomial upper bound on entries in this model would contradict a shrinking sequence.
I assign the search for an upper bound obtained from the input itself, allowing a first test with one exterior root.
The integral changes of basis in the existence proof can have arbitrarily large entries.

In the opposite direction I assign a direct search for a varying positive form and skew part under the [integer border equation](../claims/Yin_C_G0959_v1.md#construction).
The desired construction must give the exterior root and small cost together.
For a fixed Salem number of degree \(2g\), projecting onto the Salem orbit gives the [optimal error order](../claims/Yin_C_G0959_v8.md#statement) \(d^{-1/(g-1)}\) at bounded projected index with clearing divisor \(d=\det B\).
One can make all additional poles disappear by [choosing the negative vector in the Salem space](../claims/Yin_C_G0959_v8.md#sharp).
The construction starts with the number and its constants depend on the input.
Merely achieving a smaller error on a fixed spectrum cannot produce the desired sequence.
I defer further restrictions on the shape of the positive form without a reason the restriction should permit a construction or cover the original problem.

<a id="full-cost"></a>
## The complete cost and the remaining construction

On 28 December 2026 UTC I accepted the [least negative index realization](../claims/Yin_C_G0959_v5.md#statement) and the [compression test](../claims/Yin_C_G0959_v6.md#statement).
Every monic irreducible reciprocal input of positive measure can be retained once, together with a cyclotomic part.
Its exterior roots use all the negative directions.
The trace test counts these roots and the singular values of a smaller matrix bound their total logarithmic measure.
One can approach equality on the fixed spectrum.
The [determinant of the negative lattice](../claims/Yin_C_G0959_v6.md#bound) must grow in any family with cost tending to zero, including after saturation.
The construction allows arbitrary changes of integral coordinates, so this growth alone does not exclude small positive spectra.

I will try to remove the arbitrary positive form from this test by passing to a standard integral lattice with additional fixed directions.
The aim is to use the coordinates of a negative plane relative to unit vectors.
I assign the obstruction question in that setting separately from the realization.
A constraint that can always be met by increasing the entries while preserving the original spectrum requires another ingredient before it affects the gap.

I end the narrower test on a path.
The [cutwidth estimate](../claims/Yin_C_G0959_v4.md#statement) gives a uniform gap for bounded cutwidth irrespective of coefficients.
Even with arbitrary cutwidth, [short vectors with a small residue](../claims/Yin_C_G0959_v4.md#short) must all lie in a subspace of specified codimension.
I have no reduction of all potential counterexamples to a path of bounded cutwidth.
Resume the path test on finding a way to control those residues for unrestricted presentations, or a mechanism producing actual small positive outputs.

<a id="mechanism"></a>
## Certifying positive measure

On 28 December 2026 UTC I chose a construction proposed by a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common question](../tasks/Yin_T_G0002_v1.md#contract).
The [two positive forms](Yin_S_G0040.md#mechanism) give an upper estimate but still require an exterior eigenvalue.
Here an [integral border](../claims/Yin_C_G0959_v1.md#construction) with \(u^\top\operatorname{adj}(B)u=k\det B+1\), \(k\ge1\), produces exactly one real exterior root.
The symmetric part of \(B\) must be positive definite.
The [weighted pole test](../claims/Yin_C_G0959_v1.md#poles) determines the exterior root.
It suffices for a counterexample to achieve \(\ell=o(d)\) with \(d=\det B\) and \(\ell\) the energy of the sum of the two adjugate images.

The [realization theorem](../claims/Yin_C_G0959_v3.md#statement) shows that the infimum of \(\ell/d\) for any Salem number \(\lambda\) is exactly \(\lambda+\lambda^{-1}-2\).
One can fix the negative entry at \(-1\) and, for each input, even fix the positive form after adding the stated cyclotomic factors.
Thus the [existence of such a sequence](../claims/Yin_C_G0959_v3.md#limits) is equivalent to accumulation of Salem numbers at one.
The argument starts with the number and does not provide that sequence.

<a id="tests"></a>
## Which restrictions can address this question?

The [tridiagonal case](../claims/Yin_C_G0959_v1.md#path) and [all matching perturbations](../claims/Yin_C_G0959_v2.md#statement) of the standard path have a uniform gap.
For arbitrary skew part on the path, the [lattice index comparison](../claims/Yin_C_G0960_v1.md#pencil) requires \(\log d\gg m(P)^{-1/2}\) in any shrinking family.
I assign a test of whether congruences and the support of the skew part can overcome this growth even with unbounded coefficients and shared endpoints.
Retain a path restriction only if it tests a determinant mechanism that can extend beyond the matching case.
In parallel, compare the cost of clearing the rational orthogonal polynomial with the [denominator question for two forms](Yin_S_G0040.md#fixed-spectra).
The aim is an obstruction independent of the path lattice, or a way to make the large denominator compatible with the pole test.

<a id="several"></a>
## Beyond one exterior root

For the unrestricted problem I assign the realization question at the least possible negative index for a given reciprocal polynomial.
Independently I will test whether a small number of matrix powers applied to the negative basis vectors can yield an upper estimate whose infimum is the full logarithmic measure.
The real and complex expanding pairs must be treated together, and the number of such pairs can grow.
The test must also specify how to exclude outputs of zero measure and what is lost if extra copies of the input are required.
An obstruction specific to a single exterior root cannot close the unrestricted contract.

<a id="principal"></a>
## A construction over a varying field

The comparison through S103 left no untested proposed root.
I resume the construction question for the [new test on integral principal minors](Yin_S_G0104.md#mechanism).
It starts with algebraic matrices and takes a norm to obtain a monic integer polynomial.
A growing field can make the elementary trace of diagonal moments expensive even on a connected graph.
The first question is whether cycle products can realize arbitrarily small positive expansion at their actual arithmetic cost.
The existing path and pencil restrictions have not acquired a new supply of inputs and remain paused.

<a id="probability"></a>
## From the matrix construction to a representation of the input

The [spectral gap for the construction](../claims/Yin_C_G1039_v1.md#statement) and [the structural exception with only one deletion](../claims/Yin_C_G1039_v4.md#statement) settle the selected matrix tests at their respective scopes.
I retain the one-coordinate question in [S104](Yin_S_G0104.md#moments).
A representation of a general small polynomial would have to provide positive measures at every embedding and make some expansion visible without collapsing the coordinate to the exceptional support.
The arguments to date have supplied no such representation.
The unrestricted objective still includes nonreal traces, and the original problem of producing or excluding an integer input of arbitrarily small positive total measure is open.

<a id="moment-limit"></a>
## What the two-observation formulation leaves open

I pause the integral construction search, including [S104](Yin_S_G0104.md#denominators).
The [disk criterion](../claims/Yin_C_G1039_v10.md#criterion) turns the full question into a bounded denominator condition after a long zero prefix.
The rational realizations and limits on all later denominators do not supply that one bound uniformly over the original polynomials.
Requiring exact positive weights would fail already on the [irreducible family with a unique largest root](../claims/Yin_C_G1039_v11.md#comparison).
I would reconsider the representation with a construction giving a bounded initial denominator at variation tending to one, or a mechanism forcing the required integral observations on an actual small input.
The other deferred constructions remain paused.
The new comparison selects [a two-sign test on S68](Yin_S_G0068.md#two-signs), which starts directly with a splitting of the polynomial.
