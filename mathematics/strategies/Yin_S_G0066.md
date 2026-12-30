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
| disposition | paused |
| priority | Resume with a source of corrections and a conflicting residue distribution on shrinking records, or with a different way of exploiting the weighted local information. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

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

<a id="denominator"></a>
## Which primes can account for the degree?

On 30 December 2026 UTC I assessed the two tests with \(N=d\).
Write \(H=\log d\) and \(\mu=\log M(P)\).
Suppose \(\mu\to0\) on records and the number of correcting atoms is at most \(Ad\) with \(A\) fixed.
The [truncation in valuation balls](../claims/Yin_C_G0904_v303.md#balls) controls the part of the denominator left by the derivative.
It gives [a bound on the discriminant deficit](../claims/Yin_C_G0904_v303.md#integration) of order at most \((\mu H^2)^{1/3}\).
Combining this with the determinant estimate gives \(\mu\gg_A(\log H)^{3/2}/H\) and [little room in the discriminant](../claims/Yin_C_G0904_v303.md#boundary) for primes outside the degree.

The [local congruence of power sums](../claims/Yin_C_G0904_v304.md#newton) also gives an estimate for each class even if the derivative already supplies the full divisibility there.
A [comparison under Frobenius](../claims/Yin_C_G0904_v304.md#pairing) limits the contribution of any one prime.
I used the local estimate in the full discriminant of a product of power images, keeping all differences within each power.
Sample \(p^e\parallel d\) with probability \(e\log p/H\) and choose a conjugate uniformly.
The probability that the residue has [multiplicity at most \(L\)](../claims/Yin_C_G0904_v305.md#statement) tends to zero for every \(L=o(\sqrt{H/\mu})\).

At two neighboring powers of the same prime, a [block of displacement sums](../claims/Yin_C_G0904_v307.md#local) controls proximity to the original lift.
The lower power then gives an [index bound](../claims/Yin_C_G0904_v307.md#index) on the contribution of the large classes.
If the primes up to \(H\) account for a fixed positive fraction of \(H\), the [combined estimate](../claims/Yin_C_G0904_v307.md#statement) forces \(\mu\gg(\log H)^{2/3}/H^{1/3}\).
Even under the hypothesis on the correction, this still allows slow decay and gives less information when large primes dominate.

<a id="choice"></a>
## Can the choice of denominator and shifts supply a cheap correction?

For the [Salem family from the cubic \(X^3-X-1\)](../claims/Yin_C_G0345_v286.md#statement), even with coefficient height one and measure strictly below the plastic number, dividing the unmodified traces by any \(N\ge2\) costs \(\gg d^{4/3}\) atoms.
I asked for a test allowing rational combinations of \(T_{j(n+b)}\) with \(1\le j\le k\) and \(b\) in an interval of width \(B\).
The [universal congruences](../claims/Yin_C_G0904_v306.md#statement) identify those combinations that are integral on every monic integer polynomial with unit constant term.
If one of them fails, a [comparison before specialization](../claims/Yin_C_G0904_v308.md#aligned) gives a cost \(\gg d^{4/3}/k^{2/3}\) on this family when \(k^3+kB=o(d)\).

Arbitrary shifts \(T_{jn+t}\) allow [another cancellation at denominator four](../claims/Yin_C_G0904_v308.md#example).
In the stated range of short shifts, [tests on the complete polynomial](../claims/Yin_C_G0904_v308.md#statement) decide between corrections on the fifth roots of unity and the large lower bound.
This family has positive limiting logarithmic measure.
A low cost on shrinking records would therefore need a further property of those records.
The supported residue roots and the valuations of the derivative are both unknown on these inputs.

I am pausing this strategy.
Control of the correction even at \(N=d\) would still need a mechanism excluding slowly decreasing measures or forcing an incompatible prime or residue distribution.
I requested a fresh comparison of approaches that impose restrictions directly on a record.
