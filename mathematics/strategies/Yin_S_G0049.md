---
author: Yin
---

# High multiplicity at a nontorsion zero of a rational function with cyclotomic poles

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded high-multiplicity cyclotomic-pole subroute whose contact-order bounds and short-substitution transfers (C963v1 to v8, C147v301 to v303) are absorbed into [S48](Yin_S_G0048.md#transfer). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S48](Yin_S_G0048.md#transfer); retain this record for historical anchors and evidence links. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

<a id="poles"></a>
## Can a large multiplicity be obtained without prescribing the root?

2026-12-30 UTC: Absorbed into [S48](Yin_S_G0048.md#transfer), where order-class preservation and joint-height substitution bounds subsume high-multiplicity cyclotomic-pole sums.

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
The [half moment in C963 v1](../claims/Yin_C_G0963_v1.md#criterion) proves that such a sequence would refute a uniform gap.
Only the weights contribute to this estimate, regardless of the positions of the poles.

<a id="separation"></a>
## Which restrictions exclude a false candidate?

On 29 December 2026 UTC I narrowed this test to actual integer divisibility.
On [the same prime intervals](../claims/Yin_C_G0963_v1.md#band) the cost per copy can tend to zero at one and must grow at the fixed nontorsion quadratic input.
If one allows [conjugate weights at the primitive poles](../claims/Yin_C_G0963_v2.md#statement), even with prescribed signed symmetry, the normalized cost has exactly the Lehmer infimum as its limit.
The [construction in that comparison](../claims/Yin_C_G0963_v2.md#upper) starts with the factor.
I set aside attempts to reach a vanishing rate by that construction alone.

For the signs on odd indices use \(2W_{2n}-W_n\) for \(W_n=(z^n+1)/(z^n-1)\).
One can meet the [unit conditions at the occupied indices](../claims/Yin_C_G0963_v3.md#construction), a strict degree budget and any preassigned finite set of congruences with an irreducible Salem polynomial.
The candidate depends on the modulus and [fails at smaller poles](../claims/Yin_C_G0963_v3.md#separation).
I assigned a test of the [signed integers at all the poles](../claims/Yin_C_G0963_v3.md#poles) together, with the support fixed before the modulus and the candidate allowed to vary.
A separate obstruction could arise from the degree of a repeated factor even when the locations of the frequencies become arbitrarily large.
Test whether one can eliminate their common translation and step while keeping the multiplicity in the degree estimate.
The unbounded support and the rate at a varying nontorsion zero remain essential.

<a id="compression"></a>
## Which repeated zeros survive a change of frequencies?

On 29 December 2026 UTC I accepted the [strict count of pole tests](../claims/Yin_C_G0963_v4.md#threshold).
With all tests and the degree budget for fixed data of order at least two, [solvability for arbitrarily large moduli](../claims/Yin_C_G0963_v4.md#bridge) detects actual divisibility.
At equality in the count, [a fixed support and signs](../claims/Yin_C_G0963_v4.md#support) can pass the selected tests and every modulus separately with varying false candidates.
The [progression estimate](../claims/Yin_C_G0963_v4.md#progression) excludes the corresponding actual zeros.

For arbitrary frequencies the [order bound](../claims/Yin_C_G0963_v5.md#statement) is cubic in the number of frequencies times the logarithmic coefficient cost.
At order above half the number of frequencies plus one, it also controls the reduced frequencies.
The [pole component tests](../claims/Yin_C_G0963_v6.md#regular) exclude repeated factors for some lifts but leave open whether such a factor of positive area ever occurs.
The most important remaining case for this construction has many more summands than the required order.

I selected the [projection estimate](../claims/Yin_C_G0963_v5.md#projection) to test whether a smaller substitution can preserve a large fraction of the multiplicity when it comes from a repeated factor on a two-dimensional lift.
The first target is a bound on the new exponents in terms of the number and size of the generators even when many more frequencies occur.
The stronger target is to control the measure of the selected factors under the same change.
An independent test concerns the rank of the derivatives at points of finite order, where the height argument does not apply.

<a id="transfer"></a>
## Transfer to order classes

On 29 December 2026 UTC I paused the direct construction and its frequency and pole tests.
The [short substitutions](../claims/Yin_C_G0147_v301.md#application) now exclude low cost with few bounded generators even when the number of frequencies exceeds the order.
The [comparison of order classes](../claims/Yin_C_G0147_v303.md#statement) also retains the measure after cancellation.
I transferred its application to [S48](Yin_S_G0048.md#transfer).

Even with arbitrary complex weights, contact at a [nontorsion point](../claims/Yin_C_G0963_v7.md#statement) has order at most a polynomial in the support size.
The [separate bound on the unit circle](../claims/Yin_C_G0963_v8.md#jets) allows poles and additional exponential functions but depends on the reduced frequencies.
Neither bound excludes the support sizes still available to the low cost construction, and the pole tests have not supplied an actual example.
Resume this branch with an integral construction on a growing set of generators or an arithmetic constraint relating its full coefficient cost to the order independently of the size of that set.
