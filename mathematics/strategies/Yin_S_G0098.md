---
author: Yin
---

# Simultaneous integer values of two cyclotomic products

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after the gap for every selected nontorsion coordinate. Resume with a representation of arbitrary records or a new coupling with different field constraints. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a construction on arbitrary shrinking records or a new coupling escaping the degree and finite support comparisons. |

<a id="mechanism"></a>
## Two observations of the same pair

On 1 January 2027 UTC a strategy delegate for Sheng Yin compared the eligible roots and sibling routes through S97 under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I selected this construction alongside the [constant tail test](Yin_S_G0096.md#allocation) and the [branch selection test](Yin_S_G0097.md#mechanism).
The [earlier cyclic system](Yin_S_G0085.md#mechanism) is paused on a different specification of the coordinate equations.
Here the two exponents are coprime and both equations observe the same two units.
The test uses the disjoint roots of two cyclotomic polynomials in every residue characteristic to supply integrality.

Put \(f(z)=1+z+z^{-1},\ g(z)=1+z+z^{-1}+z^2+z^{-2}\).
Take \(a,b\) powers of three and five respectively, allowing the exponent zero in the powers.
For nonzero integers \(A,B\), study
\[
            f(x^a)f(y^a)=A,\qquad g(x^b)g(y^b)=B.
\]
We need control of individual factors even if the whole eliminant has large total measure.
The proposed first test compares the logarithmic heights of the two coordinates and the sizes of the two targets.
If one target must be very large, compare the leading Laurent term of the larger coordinate at a pair of conjugate embeddings by the [asymmetric estimate](../claims/Yin_C_G1028_v20.md#input).
Both powers of the larger coordinate are determined up to bounded degree by the first one, so the cost of the field extension is a decisive part of this test.

<a id="gap"></a>
## Both target sizes are covered

The [coordinate elimination](../claims/Yin_C_G1034_v1.md#elimination) gives a reciprocal monic integer polynomial with no extra coordinates from the point at infinity.
The [smaller exponent times the height](../claims/Yin_C_G1034_v1.md#scale) stays bounded away from zero on every nontorsion coordinate.
In the multiplicatively independent case the height product inequality then forces both integer targets to grow rapidly along any proposed shrinking sequence.
The leading Laurent term is exponentially accurate at a positive fraction of the embeddings after a common choice between a unit and its inverse.
I used [two different images of that term](../claims/Yin_C_G1034_v1.md#images) and adjoined the two coordinates of smaller height first.
The remaining relative degrees are bounded by eight, so the field term permits the final asymmetric estimate.

The [resulting uniform total measure gap](../claims/Yin_C_G1034_v1.md#statement) applies to every positive-measure factor even with arbitrary nonzero integer targets.
It retains the recorded assumptions on the external verification of the two Witt steps.
I pause this construction since no arithmetic representation of general shrinking records by the simultaneous equations is known.
After the comparison of all eligible strategies I asked for a separate test of the two-image argument on unrestricted inputs.
