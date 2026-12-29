---
author: Yin
---

# Constructing reciprocal polynomials from integer paths with signed couplings

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Seek integral examples of shrinking positive measure by combining paths with different signs in their three-term recurrences. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test mixtures of short and long blocks through the limiting determinants and low traces. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="inertia"></a>
## Can the crossings be counted without positive weights?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate proposed integral tridiagonal matrices with upper entries one and lower entries of either sign.
We can check the spectrum through the changes of inertia of a real symmetric pencil.
This allows an indefinite form, so the [obstruction for a short vector in a positive definite lattice](../claims/Yin_C_G0917_v221.md#operator) needs a separate way to recover positivity.
The [weighted paths of S21](Yin_S_G0021.md#construction) impose positivity and face an integral completion condition.
That route retains its previous disposition.

The first test uses paths whose individual trace spectra lie in \([-2,2]\).
I will test how many crossings in this interval the joined path can keep while moving a trace from two to just above two.
All remaining traces need to be accounted for, including any nonreal pairs.
If a construction always recovers a positive definite form with short generators, I will set it aside.

<a id="mixtures"></a>
## Can many short blocks keep the nonreal traces close to the interval?

On 29 December 2026 UTC I assessed [the inertia test and three examples](../claims/Yin_C_G0989_v1.md#statement).
These paths include a representation of Lehmer's degree-ten polynomial.
The sum of absolute residues of the endpoint resolvent must grow if the spectrum is simple and the positive measure tends to zero.
Fixed rational cuts separating the two signs on a simple real spectrum also preclude this limit for bounded diagonal entries.

I asked for a construction using alternating blocks, leaving their endpoint entries unchanged at every join.
[Every trace has modulus less than two](../claims/Yin_C_G0989_v2.md#statement), so the real trace sought above two is impossible.
I then estimated the cost of the nonreal pairs by [separating the ends of the long blocks](../claims/Yin_C_G0989_v3.md#statement).
When the fraction of blocks below every fixed length tends to zero, the limiting lower bound on total logarithmic measure per join is \(\log 2\).
If all lengths are at least 256 we also have an exact count of the roots of modulus below \(9/10\).

I will test the effect of inserting several short blocks between long ones.
The determinants at these joins and the contribution of cyclotomic factors to low traces give separate ways to check the remaining mixtures.
A lower bound for this family would leave other diagonal choices open.
