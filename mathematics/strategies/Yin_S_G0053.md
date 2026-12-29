---
author: Yin
---

# Square remainders for traces of successive powers

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the polynomial part of a square root gives a low cost remainder on all shrinking strict records. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Establish the necessary cost and test a choice of integral multiplier against it, including examples outside the smallest records. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="remainder"></a>
## Remainders of smaller degree

On 29 December 2026 UTC I chose a test proposed by a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The difficulty with [changing parity parts](Yin_S_G0052.md#competitors) is to produce a useful change for an arbitrary record.
Here we start with two prescribed powers of the input, the second and the fourth.
Take the polynomial part of the square root of the product of their monic trace polynomials.
Test whether the square of this polynomial part less the product, divided by four, supplies an integral polynomial of lower degree.
Its zeros outside the real trace interval could measure the loss in this construction.
The point of using the polynomial part in the trace coordinate is to obtain a forced cancellation at both ends after returning to the circle.

I assigned a necessary lower bound for this loss from the [height bound for a selection of polynomial factors](../claims/Yin_C_G0147_v290.md#selection).
I will compare it with upper bounds using integral multipliers before taking the polynomial part.
Costs for the multiplier, the first nonzero coefficient of the error and possible cancellations must be included.
An obstruction for the unmodified construction alone would still leave the choice of multiplier open.
We will curtail this route if the lower bound leaves only an unsupported upper bound for essentially the same height problem.
