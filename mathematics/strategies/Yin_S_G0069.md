---
author: Yin
---

# Near-full ternary multiples, dyadic cyclotomic perturbations and multi-root sign control

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Candidate combinatorial-arithmetic mechanism extending the o(n*mu)-omission ternary-multiple theorem C990v11 from single real exterior roots to general shrinking strict records and testing 2-adic / resultant rigidity of ultra-sparse hole perturbations of (X^n-1)/(X-1). |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a restriction specific to exact vanishing or for a way to select the exceptional pairs of C990 v14. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Disjoint representations of the same sum of powers](Yin_S_G0067.md#signs) | Builds directly on C990v11 (exponentially many ternary multiples of P(X)(X-1) with at most (2+o(1))*n*mu/log(1/mu) zero coefficients on Salem records) to target multi-root coverage and 2-adic cyclotomic perturbation obstructions. |

<a id="mechanism"></a>
## Many nearly full multiples at one common size

For a hypothetical sequence of Salem numbers tending to one let \(P\) be the monic minimal polynomial of degree \(d\), \(\mu=m(P)>0\) the total logarithmic Mahler measure, and \(\rho=\mu/\log(1/\mu)\).
Suppose \(d\log(2n)=o(n\rho^2)\).
By [C990 v11](../claims/Yin_C_G0990_v11.md#statement) there is a number \(h\le(2+o(1))n\rho\) of holes at which at least
\[
           \exp(n\log2-n\mu+(h/2)\log(1/\mu)-o(n\mu))
\]
ternary words of length \(n\) are divisible by \(W=(X-1)P\) over the integers.
For such a word \(F\) with hole set \(Z(F)\) we have
\[
       F(X)\equiv\frac{X^n-1}{X-1}-\sum_{j\in Z(F)}X^j\pmod2 .
\]
I tested whether the arithmetic of this identity, differences between the words or the availability of partners for [S68](Yin_S_G0068.md#next-step) forces a contradiction already in this case.
The unrestricted objective would also require an argument covering [general shrinking records](../claims/Yin_C_G0933_v35.md#records).

<a id="obstruction"></a>
## Which properties persist at other values?

I began with the arithmetic test on 30 December 2026 UTC under [the renewed authority](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
[Balanced signs modulo finite integers](../claims/Yin_C_G0990_v12.md#salem) already attain the needed lower count in the indicated range of moduli.
That count chooses supports and counts separately at each modulus.

For the actual supports used by the multiples, [C990 v13](../claims/Yin_C_G0990_v13.md#statement) reaches indices of ideals up to \(\exp((1-\delta)n\mu)\) for fixed \(0<\delta<1\).
Even changing signs only on a common set of \(o(n)\) positions gives many nonzero values at a root \(\alpha\) of \(P\).
For each of many such values the [matched outputs](../claims/Yin_C_G0990_v13.md#salem) still meet the lower count to within \(o(n\mu)\) in its logarithm.
They use supports of actual multiples, have coefficient sum zero and all pairwise differences divisible by \(W\).
For integer moduli the simultaneous guarantee uses the [least common multiple](../claims/Yin_C_G0990_v13.md#arithmetic) in the allowed range.
This comparison uses the exact zero family as an input.
It leaves open restrictions coupling individual values to all embeddings or requiring more than the stated counts and congruences.

Deleting an exponentially small fraction from the full family [preserves the lower count at the same size](../claims/Yin_C_G0990_v14.md#salem).
After that deletion, every remaining first word has positive measure bounded away from zero after cancellation against any rotated ternary partner in the same interval whose normalized trimmed polynomial is different.
The bound uses the embedding average and thus also the maximum.
The [exceptions and endpoints](../claims/Yin_C_G0990_v14.md#limits) matter for a proposed selection of partners.

<a id="next-step"></a>
## When to return to this test

I pause the route after these comparisons.
Resume if a condition on an individual exact value excludes the other large families, or a method selects an exceptional pair with two small surviving factors and a route to the third measure estimate.
For example, the norm bound distinguishes zero once the index exceeds \(n^d e^{(n-1)\mu}\), but we have no opposing count there.

The bounded probe of [two nearby expanding coordinates](../ledger/Yin_L_G0504_v1.md#word) also explains why waiting for the first large error and then correcting an angular sector needs further hypotheses.
The example gives no realization by conjugate roots and no estimate on typical words.
Defer a general extension of the real-root argument until an arithmetic obstruction at its actual scale or a new selection principle is available.

<a id="evidence"></a>
## Evidence Pointers

- Near-full ternary multiples with \(h\le (2+o(1))n\mu/\log(1/\mu)\) holes on Salem records and multi-conjugate cost barrier: [C990v11](../claims/Yin_C_G0990_v11.md#statement), [C990v11 finite conjugates](../claims/Yin_C_G0990_v11.md#finite).
- Exact prescribed-length disjoint power-sum rates and rank-block coverage near full occupancy: [C990v8](../claims/Yin_C_G0990_v8.md#statement), [C990v9](../claims/Yin_C_G0990_v9.md#statement), [C990v10](../claims/Yin_C_G0990_v10.md#statement), [C990v10 limits](../claims/Yin_C_G0990_v10.md#limits), using [Ope26ad-U001](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001).
- Short bounded-integer recurrence-solution equivalence and arbitrary-denominator quotient energy lower bound: [C986v5](../claims/Yin_C_G0986_v5.md#statement), [C986v39](../claims/Yin_C_G0986_v39.md#statement) in [S62](Yin_S_G0062.md#route).
