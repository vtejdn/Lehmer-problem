---
author: Yin
---

# Repeated nontorsion factors of signed monomial determinants

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek a counterexample by producing multiplicity faster than the logarithmic measure upper bound for a signed determinant. Test whether the required multiplicity is impossible for this mechanism. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the total order at a nontorsion zero when the exponents have coupled scales and arbitrary signs. |

<a id="mechanism"></a>
## Comparing multiplicity with the row norm bound

On 31 December 2026 UTC I chose a construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [adjugate calculation](../claims/Yin_C_G1008_v1.md#statement) gives a sharp expanding fraction for a prescribed polynomial.
Its limit depends on the very measure the construction would need to make small.
A strategy delegate proposed the [signed determinant test](../claims/Yin_C_G1008_v1.md#limits).
It starts with two lists of nonnegative integers and signs and asks for high multiplicity among the factors that emerge.
For
\[
           D_n(z)=\det(\epsilon_{ij}z^{a_i b_j})_{1\le i,j\le n}\ne0
           \qquad(\epsilon_{ij}\in\{-1,1\}),
\]
a zero of infinite multiplicative order with multiplicity \(k\) supplies a positive logarithmic measure at most \(n\log n/(2k)\).
Thus \(k/(n\log n)\to\infty\) suffices for the counterexample alternative of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
There is no requirement that the growing order be concentrated at a prescribed algebraic number.
An upper bound of order \(n\log n\) would exclude this construction by that estimate.
It would leave the full objective open.

The earlier [group determinant comparison](Yin_S_G0003.md#route) starts with an input and needs a uniform gain after normalization.
The [integral pencil construction](Yin_S_G0041.md#route) requires control of all exterior contributions of a moving spectrum.
Here one nontorsion factor of an integral scalar determinant suffices if its order is large enough.
The cost of all other factors has already been included in the row norm bound.
I manage this multiplicity question separately.

<a id="first"></a>
## Separating the exponent scales

I asked for a direct test of the largest multiplicity permitted by the [short relations of the exponent matrix](../claims/Yin_C_G0147_v308.md#statement), including examples with coincidences of permutation exponents.
A reason to test this first is that an exposed integral direction of small width limits the exponent of an actual factor before specialization.
An expansion in well separated digits might supply many such directions.
With dependent digits they may all collapse to the same direction.
The second test concerns the local orders of all the invariant factors of the matrix at once.
A single large order may still give too small a total.
I will compare an upper estimate on the number of large orders with explicit families and also test whether signs and repeated exponents can force many large orders together.
