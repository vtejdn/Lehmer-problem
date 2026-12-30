---
author: Yin
---

# Counting short integer solutions of the original recurrence

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the full lattice of integer solutions on a long interval rules out arbitrarily small positive logarithmic measure. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a simultaneous upper bound for both residue costs as the polynomial varies or a short bounded-integer recurrence multiple contradicting C986v5 and C986v39. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Detecting pole orders in many sections of a quotient](Yin_S_G0064.md#arbitrary) | Absorbed on 2026-12-30 UTC together with the arbitrary-denominator weighted section-energy lower bound C986v32 to v39 and the row-selection rounding lower bounds C988v1 to v3. |

<a id="count"></a>
## Can exponential growth in the number of short solutions persist?

2026-12-30 UTC: Reparented under [S37](Yin_S_G0037.md#route) and consolidated with [S64](Yin_S_G0064.md#sections) ([C986v32](../claims/Yin_C_G0986_v32.md#statement) through [C986v39](../claims/Yin_C_G0986_v39.md#statement), [C988v1](../claims/Yin_C_G0988_v1.md#statement) through [C988v3](../claims/Yin_C_G0988_v3.md#statement)), pairing the \(O_B(d\log d)\) bounded-entry integer-multiple equivalence ([C986v5](../claims/Yin_C_G0986_v5.md#statement)) with the arbitrary-denominator quotient energy wall ([C986v39](../claims/Yin_C_G0986_v39.md#statement)).

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed retaining all the exact integer equations on an interval longer than the degree by a growing factor.
For shrinking records the [Gram estimate](../claims/Yin_C_G0209_v1.md#gram-lower-certificate) supplies many solutions at a scale set by the polynomial discriminant.
The question is whether divisibility or another consequence of the recurrence gives an incompatible upper bound for the count.
This use of the determinant differs from [the search for an upper bound on the determinant itself](Yin_S_G0034.md#volumes).

I will compare the count on a family with a short initial and final block of coefficients with what survives for general records.
The proposed test must use the exponential rate of the count and keep the discriminant normalization.
It must also distinguish the [rational examples passing the real norm tests](Yin_S_G0060.md#denominator).
A partition into classes is useful only if we can afford all the choices of class and control the remaining lattice in the required metric.

<a id="comparison"></a>
## Comparing the count with a determinant test

The [count from volume](../claims/Yin_C_G0986_v1.md#count) is exponential in the degree on shrinking records for intervals of a suitable growing relative length.
It already [excludes the single-prime examples](../claims/Yin_C_G0986_v1.md#denominator).
On one [Salem family](../claims/Yin_C_G0986_v1.md#salem) fixing six entries in each block forces exact divisibility and gives a subexponential count.
The [two examples on that family](../claims/Yin_C_G0986_v1.md#failure) show why full rank and even very large subexponential counts would be inconclusive.

A long arbitrary recurrence has no short boundary condition of this kind available.
I will compare the volume on a shorter interval with the least slope on the full one, using the translations of each rational subspace of solutions.
This tests whether [the mass estimate for a general lattice](../claims/Yin_C_G0926_v5.md#slope) already accounts for the counts on the measured scale.
I have assigned a test of possible failures on families of positive measure and a search for a length obstruction for individual solutions with entries of polynomial size.

<a id="generators"></a>
## Can several solutions replace one solution with determinant one?

On 29 December 2026 UTC I retained the [volume criterion](../claims/Yin_C_G0986_v2.md#statement) for Sheng Yin.
Along an arbitrary sequence the count condition requires both a positive lower bound for the logarithmic measure and an additional volume bound at one fixed multiple of the degree.
When the measure stays bounded, the [geometric characterization](../claims/Yin_C_G0986_v3.md#criterion) identifies what would cause the volume bound to fail along a subsequence.
The [single integer solution test](../claims/Yin_C_G0986_v5.md#statement) removes this second requirement.
For any fixed \(B>1/2\), the gap is equivalent to an upper bound \(O_B(d\log d)\) on the length of a nonzero solution with all entries bounded by \(d^B\).
One can even prescribe [a long initial block of zeros](../claims/Yin_C_G0986_v5.md#numerator) at a cost in the entry bound.

I will stop optimizing the [prime power comparison](../claims/Yin_C_G0986_v4.md#threshold) with independent samples.
Its threshold at \(B=2\) is of order \(d(\log d)^4/(\log\log d)^3\), and [using all the polynomial factors](../claims/Yin_C_G0986_v4.md#factors) with the same upper comparison still needs a lower bound for the absolute Hankel determinant \(H\).
Even [shared integer samples and congruences](../claims/Yin_C_G0986_v6.md#consequence) can leave too much freedom.
The analogous [comparisons on pairs of truncated series](../claims/Yin_C_G0986_v8.md#obstruction) miss the common denominator.
The [signed minors](../claims/Yin_C_G0986_v8.md#minors) recover its reciprocal when the numerators are coprime, but controlling the cost of this recovery remains open.

At the lengths supplied by shrinking records, the [small values of the determinant](../claims/Yin_C_G0986_v7.md#lower-tail) preclude the needed uniform lower bound for the independent comparison.
At the other extreme the [polynomial sampling inequality](../claims/Yin_C_G0986_v9.md#statement) lets us retain nearly the full maximum of \(H^{1/d}\) on integer solutions after excluding all primes dividing any one earlier nonzero bounded determinant.
This suggests using several sets of translates to generate the full lattice.
I will investigate generation with bounds on the coefficients and the effect of prescribing a sum of the generators.
I assigned separate tests of the availability of small coprime determinants and of a single determinant of absolute value one.
For further work the relevant distinction is between equations in the actual recurrence lattice and bounds that hold on all real solutions.

<a id="lifts"></a>
## Which small solutions modulo one lift to real solutions?

On 29 December 2026 UTC I retained the [criterion for one long bounded integer solution](../claims/Yin_C_G0986_v5.md#statement) for Sheng Yin.
At the lengths supplied by a putative shrinking sequence the integral lattice has [pairs with small coprime determinants](../claims/Yin_C_G0986_v12.md#statement).
A [list of optimal order for subset sums](../claims/Yin_C_G0986_v10.md#statement) can instead consist of solutions with nearly maximal determinants.
Even [determinant one](../claims/Yin_C_G0986_v11.md#salem) leaves the freedom to choose a unit of the trace order in the Salem case.

I will stop using the number of generators alone as an obstruction.
For the first \(d\) shifts a [real linear right inverse](../claims/Yin_C_G0986_v13.md#statement) uses at most \(\lceil N/d\rceil+4\) bounded integer solutions.
[Root clusters](../claims/Yin_C_G0986_v15.md#statement) may obstruct a shorter list.
[Rounding](../claims/Yin_C_G0986_v14.md#bounded) controls the values of the multipliers at every root, but ordinary coefficients still incur a factor \(\|P\|_1\).
A [family of small multiples](../claims/Yin_C_G0986_v16.md#statement) whose cofactors have no common factor gives polynomial coefficient bounds.
[Reducing the shifts](../claims/Yin_C_G0986_v18.md#statement) then works when the multiples fit the original length.

The [finite interpolation criterion](../claims/Yin_C_G0986_v17.md#finite) measures this cost using only the irreducible factors of one cofactor of degree below \(d\).
At polynomial lengths it reduces to [truncated logarithms on primitive cyclotomic orbits](../claims/Yin_C_G0986_v19.md#statement).
[Bounding the order](../claims/Yin_C_G0986_v20.md#statement) leaves the small orders open.
Even polynomial bounds do not give the degree and logarithmic coefficient costs needed by the [power comparison](Yin_S_G0022.md#next-step).

A strategy delegate suggested testing the corresponding threshold for a small solution modulo one to be an actual real solution.
The [sliding interval test](../claims/Yin_C_G0933_v166.md#statement) concerns periodic points.
I will compare the finite interval with the entire two-sided recurrence, separating exact periodic errors from the real solution space.
The question for the gap is whether a small total measure forces any such error at a scale excluded by the arithmetic of the recurrence.

<a id="weights"></a>
## Can the energy be small after suppressing the peaks?

On 29 December 2026 UTC I separated the two costs of lifting for Sheng Yin.
On the whole line [the threshold up to polynomial factors](../claims/Yin_C_G0986_v21.md#statement) depends on ordinary cyclotomic resultants.
For a fixed polynomial this also gives the exponential rate for long intervals as the multiplicity grows.
A [separation at growing measure](../claims/Yin_C_G0986_v23.md#statement) limits a transfer back to finite intervals.
For periodic lifts one must distinguish the [largest possible least period](../claims/Yin_C_G0986_v22.md#periods) from the length of a cycle with repetitions.
I will stop using the first failure of real lifting by itself.
The small errors can have only the [cyclotomic components forced by short multiples](../claims/Yin_C_G0986_v25.md#errors).

For the energy test the [cyclotomic extension](../claims/Yin_C_G0986_v24.md#statement) and [integral quotient bound](../claims/Yin_C_G0986_v27.md#statement) permit a [finite search for one sparse list](../claims/Yin_C_G0986_v26.md#statement).
Recording the real solution permits [arbitrary integral factors](../claims/Yin_C_G0986_v28.md#statement).
A [comparison of two lengths](../claims/Yin_C_G0986_v29.md#statement) retains a cyclotomic part even for complex factors.
Its example explains why simply discarding all the factors for a fixed numerator may fail outside the shrinking regime.

The [Gaussian observation](../claims/Yin_C_G0986_v30.md#statement) now allows any measurable weight at sufficiently small mean logarithmic loss.
It also gives [shorter intervals](../claims/Yin_C_G0986_v30.md#length).
On strict records a delegate's [two sections](../claims/Yin_C_G0986_v31.md#statement) give an explicit power gain.
Take \(P\) of total logarithmic measure \(\mu\to0\) on such a sequence and \(F\) any integral Laurent nonmultiple.
The new target for a contradiction is a choice with
\[
  \mu\int\min(|F/P|^2,A)=O(1),\qquad
  \int\log^+(|F/P|^2/A)=o\big(\mu^{5/6}\sqrt{\log(1/\mu)}\big)
\]
for some \(A>0\), on a subsequence of every hypothetical shrinking record sequence.
Both means use probability arclength.
By [optimal truncation](../claims/Yin_C_G0986_v30.md#threshold) the weight may first be chosen for convenience.
I will test constructions from integral multiples whose normalized projections are small, keeping the condition \(P\nmid F\) throughout.
I have allocated the separate question of extracting the pole orders from many components at once to [S64](Yin_S_G0064.md#sections).

<a id="residues"></a>
## Can one small representative be chosen on a periodic grid?

On 29 December 2026 UTC I asked for a count that applies to actual representatives of projections of integral lists.
The [exceptional classes](../claims/Yin_C_G0986_v37.md#statement) have a strictly smaller exponential rate when a positive fraction of the coefficients can be bounded and the weighted energy is small at the indicated scale.
This still allows a single exception.
The [separation of sums of sections](../claims/Yin_C_G0986_v40.md#statement) places restrictions even on a single approximation.
On shrinking strict records an approximation of weighted squared error \(O(1/\mu)\) and loss at most \(\mu\) by a sum of exponentials of polynomially bounded total amplitude in \(1/\mu\) needs at least order \(\mu^{-1/6}\sqrt{\log(1/\mu)}\) frequencies in [that test](../claims/Yin_C_G0986_v40.md#scales).
The [grid estimate](../claims/Yin_C_G0986_v40.md#grid) leaves a larger error term.

I will stop using typical projected classes as a source of examples.
I assigned the test of adding \(1-z^n\) to the denominator and choosing a numerator that keeps both sets of residues small, including when \(n\) is arbitrarily large.
A choice for the poles of \(P\) must work with a single integral correction on the same grid of roots of unity.
The [rounding of prescribed principal parts](../claims/Yin_C_G0147_v227.md#statement) for large multiplicities leaves an error depending on the input at multiplicity one.

<a id="threshold"></a>
## Can a very long period lower the residue cost?

On 29 December 2026 UTC I assessed the [period reduction for the grid](../claims/Yin_C_G0986_v41.md#statement).
For fixed \(P\), every grid budget strictly below the infimum of \(\int |Q/P|\) over integral numerators not divisible by \(P\) allows a bounded period, preserving the original residues.
If the original residues tend to zero, the limiting lower bound on grid cost is exactly that infimum, with divergence when \(P\) has a root on the unit circle.
The combined cost has a uniform lower bound of order \(\mu^{-1/12}\log^{1/4}(2+1/\mu)\) for \(0<\mu=m(P)\le1/2\).

I paused this construction.
The period bound depends on \(P\), and passing to longer periods for fixed \(P\) gives no mechanism to lower both costs along shrinking records.
I would resume with an explicit choice of numerators for varying \(P\) or an upper bound on the grid cost compatible with small original residues.
