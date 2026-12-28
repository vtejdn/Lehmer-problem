---
author: Yin
---

# Products of integral involutions for positive forms differing by a square

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test positive measure at arbitrarily small cost by constructing a pair of forms and integral involutions, or obtain a uniform obstruction to such pairs. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek an exterior eigenvalue when the relative cost of one additional square tends to zero. Test the arithmetic of two different column decompositions. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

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
