---
author: Yin
---

# Odd orders in the difference of two powers

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test small distinct root costs for two power polynomials with a large first difference. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether circle factors can control odd orders while preserving a large first difference. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="odd"></a>
## Can a square absorb the uncontrolled zeros?

On 29 December 2026 UTC I separated this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate working on the [supply question in S54](Yin_S_G0054.md#supply) proposed using the large first difference given by [dyadic congruences](../claims/Yin_C_G0858_v4.md#construction).
Instead of requiring a small total measure for the difference, ask whether one can discard an arbitrary square and count the remaining distinct zeros inside the disk.
The first test is to justify a uniform bound on the leading difference when this cost and the distinct interior costs of the two inputs tend to zero.
Use the double cover at the value one and control the other two omitted values on a disk with finitely many points removed.

A usable construction would have to keep the large coefficient when introducing multipliers, preserve the two small costs and force the remaining odd orders to have small cost.
Test first whether rational factors with all roots on the circle can meet the three residue conditions in the corresponding trace equation for two powers of Lehmer's number.
Check the full equation and first difference if possible.
Then look for an argument with these properties on every shrinking sequence of [strict records](../claims/Yin_C_G0933_v35.md#records).
Real interlacing tests only address Salem inputs, and a fixed example tests compatibility rather than asymptotic coverage.
A method forcing a small first coefficient whenever it places the roots correctly would need a different source of arithmetic information.
If no method overcomes that loss, pause the construction and retain any obstruction to it.
The [cost in S53](../claims/Yin_C_G0966_v1.md#statement) counts the whole multiplier, so a large cost there is compatible with success here.
