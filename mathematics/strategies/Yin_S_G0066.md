---
author: Yin
---

# Correcting divided power traces by measures on roots of unity

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the support needed for an integral correction of the traces can contradict the arithmetic of a shrinking sequence. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Compare local multiplicities and the derivative at primes dividing the denominator, and test the availability of small corrections on actual records. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="support"></a>
## How many roots of unity are needed at the degree denominator?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For an irreducible monic polynomial \(P\) of a nontorsion unit of degree \(d\), divide the power traces by a positive integer \(N\).
How large must the support of a measure on the circle be if adding its moments makes every divided trace integral?
The [atomic reduction](../claims/Yin_C_G0147_v190.md#atomic) gives a finite correction on roots of unity.
We allow different weights within each orbit.
Here the input is the full sequence of traces, and the cost is the number of atoms.
The [period reduction in S62](Yin_S_G0062.md#threshold) concerns a bound on total absolute residues at a fixed polynomial.

A strategy delegate proposed comparing the images of entire primitive orders under many powers at once.
I asked for a comparison using the [minimum support at a prime of squarefree reduction](../claims/Yin_C_G0147_v192.md#cost) for arbitrary weights.
The [Taylor coefficient test](../claims/Yin_C_G0904_v62.md#flags) retains the multiplicity of each residue at several precisions.
The relevant archimedean cost is the loss
\[
           \Delta=\max(0,\log d-d^{-1}\log|\operatorname{disc}P|)
\]
in the discriminant bound.

The [average over divisors of each order](../claims/Yin_C_G0904_v302.md#divisors) removes the logarithmic loss from the [bound for many orders at once](../claims/Yin_C_G0904_v302.md#coverage).
For bounded logarithmic Mahler measure, a correction with at most a constant times \(d\) atoms forces the [part of the denominator at odd primes of squarefree reduction](../claims/Yin_C_G0904_v302.md#growth) to be \(d^{o(1)}\).
This leaves the primes at which distinct conjugates coincide on reduction.

At \(N=d\), the derivative has leading coefficient equal to the denominator.
The [content estimate](../claims/Yin_C_G0904_v48.md#statement) strongly restricts divisibility of all its coefficients.
I assigned the test of corresponding local restrictions when the measure can compensate at roots of repeated reduction.
I will compare the remaining loss with the [lower bound on \(\Delta\)](../claims/Yin_C_G0147_v268.md#statement) and examine whether small corrections can be obtained from the input.
An obstruction to corrections of linear size by itself allows all shrinking sequences for which such corrections are more expensive.
