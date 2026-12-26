---
author: Yin
---

# Integer rounding of coefficients after removing the outer factor

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the first nonzero integer coefficient is compatible with a normalized finite Blaschke product arbitrarily close to one in coefficient two-norm. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume only with a rule selecting an actual arithmetic pair with a controlled convolution at all interior times and both endpoints, or a new estimate on a single integral representative. |

<a id="mechanism"></a>
## Separation and the missing rounding

2026-12-26T03:43 UTC.
Assuming failure of the gap, take [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of total logarithmic measure \(\mu\), with \(P(0)=1\).
Divide \(P\) by its constant-one outer factor \(O\), reflecting the zeros strictly inside the disk.
The [normalized finite Blaschke product](../claims/Yin_C_G0475_v1.md#statement) \(A=P/O\) has constant term one and strictly positive Taylor indices of squared mass \(e^{2\mu}-1\).
The [first-coefficient argument](../claims/Yin_C_G0147_v199.md#separation) separates \(Q/O\) from \(A\mathbb Z[X]\) by at least one in coefficient supremum whenever \(P\nmid Q\) and \(Q\) is integral.
Both facts are at the original degree.
There is no subsequent charge for an auxiliary determinant.

The [unrestricted real rounding estimate fails](../claims/Yin_C_G0475_v2.md#rounding) even for a single disk zero.
Its counterexample has a small initial value that forces a long prefix before the terminal obstruction.
The signing comparison there controls every coefficient of the convolution tail, but restoring the diagonal still permits a discrepancy of one.

<a id="next"></a>
## Outcome of the simultaneous test

The [arithmetic approximation](../claims/Yin_C_G0475_v2.md#separation) and its shifts lead to large values in both orientations by [first crossings](../claims/Yin_C_G0475_v2.md#crossing).
The [single exterior root calculation](../claims/Yin_C_G0475_v2.md#single) retains the cost of returning the boundary phases.
The [probability at one time](../claims/Yin_C_G0475_v2.md#haar) is small to every fixed power of the measure.
An [observation with entropy rate below the measure](../claims/Yin_C_G0475_v2.md#code) can agree along two entire trajectories with matching past carries and two accurate endpoint buffers, while their difference still crosses the threshold in the interior.
This includes the indicator of the rare event on a hypothetical shrinking sequence.
It leaves the selection of one favorable pair open.

The [continuous representative and residue tests](../ledger/Yin_L_G0470_v1.md#real) remove the supremum threshold but leave the integrality of a particular polynomial part unpaid.
The [volume estimate](../claims/Yin_C_G0936_v1.md#covering) also excludes a guarantee covering every coefficient translate in high rank even if the integral directions and exceptional arcs are freely chosen.
Do not resume for just a stronger marginal tail estimate or another test of the same low-rate record.
