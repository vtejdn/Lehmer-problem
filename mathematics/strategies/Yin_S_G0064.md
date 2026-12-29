---
author: Yin
---

# Detecting pole orders in many sections of a quotient

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Determine whether joint information from the sections of an integral quotient can force a gap for its pole polynomial. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Recover a nontorsion pole with a cost independent of the number of rotated copies, and test which shifts are needed for that recovery. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="sections"></a>
## Can the joint presentation cost less than the separate ones?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [lifting test](Yin_S_G0062.md#weights) led to a [quantitative obstruction](../claims/Yin_C_G0986_v31.md#statement) for arbitrary span by recovering an original pole from two sections indexed by residue classes.
That proof uses a unique pole of highest order in one fiber.
The [general pressure estimate](../claims/Yin_C_G0986_v30.md#statement) allows arbitrary fibers with a weaker conclusion.
The [cost of one presentation](Yin_S_G0048.md#selection-result) already obstructs cheap partners on individual records.

My target is to use many related equations while paying only their average complexity.
A first test uses the denominator \(P(X^m)\) for any \(m\), with \(P\) a shrinking strict record.
The total measure is unchanged and we may choose \(m\) freely.
A useful estimate must survive cancellation of artificial factors and retain an actual pole.
It would give a contradiction if a suitable quotient could be obtained by distributing the coefficients among the \(m\) classes at a cost below the resulting lower bound.
This leaves open both the estimate and the supply of inputs.
I assigned the test on rotated poles and the cost of the [common set of shifts](../claims/Yin_C_G0147_v310.md#shifts) separately.
The latter enters through the [bound for selected orders](../claims/Yin_C_G0147_v303.md#statement), which permits simultaneous equations without paying for the number of rows.
I will test how much of the cost remains after changing the basis of the sections.
