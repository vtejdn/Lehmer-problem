---
author: Yin
---

# Products of integral involutions for positive forms differing by a square

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded integral-involution subroute whose rank-one form-pair realizations and denominator growth bounds (C958v1 to v8, C933v197 to v198) are absorbed into [S41](Yin_S_G0041.md#route). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S41](Yin_S_G0041.md#route); retain this record for historical anchors and evidence links. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="denominators"></a>
## What a rational comparison can exclude

2026-12-30 UTC: Absorbed into [S41](Yin_S_G0041.md#route), which carries the bordered-pencil and form-pair small-measure realization and lattice-denominator barriers together.

On 28 December 2026 UTC I paused the test of pairs of involutions.
Changing one involution gives a [rational isometry of the second form](../claims/Yin_C_G0933_v198.md#involution) at a known rank one distance \(\sigma\).
For a positive measure tending to zero with the cost, the product \(q\sigma\) must [tend to infinity](../claims/Yin_C_G0958_v8.md#rankone), where \(q\) clears the characteristic polynomial of this isometry.
This holds with arbitrary extra factors and Jordan blocks.
With control of the extra degree and factors, the [long interval determinant](../claims/Yin_C_G0933_v198.md#statement) gives a [quantitative comparison](../claims/Yin_C_G0933_v198.md#comparison) without requiring powers to preserve degree.
The [polar factor test](../claims/Yin_C_G0958_v8.md#polar) is independent of the rank of the perturbation.

I have no upper bound on the same denominator for a presentation that can attain the spectral cost.
The [fixed pair construction](#fixed-spectra) still allows the arithmetic data to grow.
Resume on a way to control that denominator at the required cost, or a mechanism producing a varying positive spectrum.
The [standard lattice test](Yin_S_G0041.md#reverse) can continue without such an upper bound.

<a id="fixed-spectra"></a>
## What can be learned with the spectrum fixed?

On 28 December 2026 UTC I ended the test of complementary fixed lattices as a restriction on the spectrum.
They already allow [every monic reciprocal integral polynomial of positive even degree with constant term one](../claims/Yin_C_G0958_v7.md#blocks).
For a prescribed integral pair, the [Jordan criterion](../claims/Yin_C_G0958_v7.md#criterion) is exact.
Whenever feasible, one can approximate the spectral lower bound for the cost even in [any prescribed feasible residue classes](../claims/Yin_C_G0958_v7.md#residues).
One can also use [a common list](../claims/Yin_C_G0958_v7.md#orbit), separately from the residue assertion.
These operations hold the polynomial fixed throughout.

I retain one comparison with the [bordered pencil](Yin_S_G0041.md#tests).
When one changes a single involution to preserve the second form exactly, can the characteristic polynomial of the resulting rational isometry have a small denominator?
Test both a single irreducible input and the effect of cyclotomic factors.
I defer further choices of integral pairs without a mechanism to give a new exterior spectrum.

<a id="large-minors"></a>
## Which restrictions survive a change of columns?

On 28 December 2026 UTC I ended the first tests with common or separate short columns.
[Changing disjoint groups of four columns](../claims/Yin_C_G0958_v2.md#tree) can break a common permutation action at arbitrarily small cost.
The product in that construction is unipotent and [changing the second involution alone](../claims/Yin_C_G0958_v2.md#limit) cannot give the required eigenvalue at small cost.
For [graph incidences](../claims/Yin_C_G0958_v4.md#statement) positive measure requires \(h>2^{1/4}-1\).
The [completion theorem](../claims/Yin_C_G0958_v5.md#statement) permits an [orbit length bound](../claims/Yin_C_G0958_v6.md#statement) for all unimodular augmented lists, giving \(h>2^{1/5}-1\).
Here \(h=v^\top H^{-1}v\).
These are lower bounds on the cost of the presentation.

A [determinant estimate allowing power degree drops](../claims/Yin_C_G0933_v197.md#statement) and [the exterior norm comparison](../claims/Yin_C_G0958_v3.md#forms) also apply to either form separately, with positive weights and no permutation requirement.
If an irreducible factor of degree \(d\) has logarithmic measure \(\mu\to0^+\) and the cost stays bounded, the largest minor after restriction to its simple rational subspace has logarithm at least a constant times \(d\log(1/\mu)\).
For a reducible input one must account for [the lattice of the subspace](../claims/Yin_C_G0958_v3.md#subspace) or [a polynomial isolating the factor](../claims/Yin_C_G0958_v3.md#filter) before applying this to the original list.

The next test allows arbitrarily large minors.
Choose the two involutions first and vary the forms on the fixed lattice.
Start with complementary integral fixed spaces and check whether preserving the integral pair obstructs approximation to the spectral lower bound.
A second question is how much arithmetic information a rational isometry close to the product must retain.
Do not optimize the graph or unimodular constants without a way to pass to the unrestricted case.

<a id="mechanism"></a>
## Constructing the integer polynomial from the forms

On 28 December 2026 UTC I selected a proposal by a strategy delegate for Sheng Yin under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [decrease test of S39](Yin_S_G0039.md#mechanism) starts with the field of a strict record.
It still needs both integrality and positive logarithmic measure after the change.
Here one chooses positive definite integral forms \(H,H+vv^\top\) differing by one square and integral involutions \(S,T\) preserving the respective forms.
The characteristic polynomial of \(ST\) is automatically integral.
The [cost](../claims/Yin_C_G0958_v1.md#statement) bounds its entire logarithmic measure by \(\tfrac12\log(1+v^\top H^{-1}v)\).
The test for a counterexample to a uniform gap is to make this cost tend to zero while keeping at least one exterior eigenvalue.

The [reverse construction](../claims/Yin_C_G0958_v1.md#chain) realizes the infimum for each reciprocal unit polynomial by using a sufficiently long list of powers.
The length can depend on the input.
This explains why the [unrestricted infimum](../claims/Yin_C_G0958_v1.md#contract) has the desired meaning.
It supplies no input of small positive measure on its own.

<a id="tests"></a>
## Two different decompositions of the larger form

First test a list of integer columns representing \(H\) as a sum of squares, with \(S^\top\) permuting the columns up to signs.
On adjoining \(v\), allow an orthogonal change of the list preserving integrality before realizing the second signed permutation.
The [proposed changes on four columns](../claims/Yin_C_G0958_v1.md#test) impose only parity conditions for the changed columns themselves.
The two induced operations must still act on a single integral lattice.
Test whether these conditions force a common list or leave a genuine difference.
Use the [test at one](../claims/Yin_C_G0958_v1.md#sign) as one way to detect positive measure.
Its failure alone cannot exclude other exterior spectra.

For a [common list](../claims/Yin_C_G0958_v1.md#columns), the nonperiodic quotient is cyclic.
If the cost tends to zero, the list must be long compared with the quotient dimension.
[Power collisions](../claims/Yin_C_G0958_v1.md#collisions) or large minors are then necessary, and [the prediction bound](../claims/Yin_C_G0958_v1.md#records) forces much larger minors for irreducible quotients preserving all power degrees.
A bound for just one of these alternatives would still leave the other open.
In particular a construction adding many roots of unity must be tested before discarding them from the common list.

I will compare the two lists through the orthogonal action on the column indices.
The first question is whether the error at the added column forces a short relation, an arithmetic cost of clearing denominators or a length bound.
I also assign a direct test of the changed columns and the determinant sign, with the shared lattice and the value of the cost checked together.
