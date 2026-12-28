---
author: Yin
---

# High multiplicity at a nontorsion zero of a rational function with cyclotomic poles

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Seek an integer construction with logarithmic measure negligible relative to the multiplicity of a nontorsion factor. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test sums of logarithmic derivatives at torsion points against a construction with more general residues. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="poles"></a>
## Can a large multiplicity be obtained without prescribing the root?

On 28 December 2026 UTC I chose a construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [factor count in L450](../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) allows one factor to occur many times.
The [two rows in C345 v419](../claims/Yin_C_G0345_v419.md#statement) impose a power relation.
A strategy delegate proposed clearing the poles of a sum
\[
             \sum_{n\ge1} b_n\,\frac{z^n+1}{z^n-1}
\]
with finitely many nonzero integer weights.
A nonzero point of infinite multiplicative order at which this has a zero of order \(k\) is the target.
Test whether \(\log(2+\sum_n |b_n|)=o(k)\) is attainable as \(k\to\infty\).
The estimate to check uses the integrability of the square root of the modulus of each summand to bound the measure after clearing the denominators.
Only the weights would then contribute to the cost, regardless of the positions of the poles.

The delegate will test the distinction between high multiplicity at one and at a nontorsion point, including an explicit candidate with multiplicity two.
I assigned a separate search for arithmetic restrictions when the coefficients are signs on a single interval of odd integers, using \(2W_{2n}-W_n\) for \(W_n=(z^n+1)/(z^n-1)\).
I will compare this question with the cost for a prescribed factor when all residues on a torsion orbit, or only those with a chosen symmetry, are allowed.
An upper bound that assumes a seed of vanishing measure does not give a new sequence.
The comparison should identify whether a restricted construction can reach all possible input measures, or whether the restrictions already impose an additional cost.
A substitution preserving only the zero at one is insufficient.
