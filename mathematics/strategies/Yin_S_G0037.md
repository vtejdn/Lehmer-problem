---
author: Yin
---
# Upper-bound invariants separating shrinking reciprocal units from fixed-measure controls

<a id="upper-bound-separation"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Construct an arithmetic upper bound on degree-preserving reciprocal integer units with total logarithmic Mahler measure tending to zero that separates them from fixed-measure binomial and Salem controls and opposes the proved lower-bound walls. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Use the total logarithmic radii, integrality and reciprocity together. Test the integer trace form against the Gram matrix of the phases and seek an upper bound on the real prediction cost or a sufficiently cheap family of modular relations. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Macro-strategic rebalancing in S1](Yin_S_G0001.md#adaptive-allocation) | Opened on 2026-12-28 UTC after C345v1016--v1017, C948v5, C933v178 and C147v284 isolated the shared missing-upper-construction barrier and showed that fixed-positive-measure binomial controls already attain the leading return-degree lower bounds. |

<a id="mechanisms"></a>
## Breakthrough Target and Mechanism

2026-12-28T04:31 UTC.
For a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records) of degree \(d=2g\) and logarithmic measure \(\mu\), every [power preserves degree](../claims/Yin_C_G0345_v1010.md#images).
For each inverse pair write \(w_i=\beta_i^q+\beta_i^{-q}\).
Then [the full radial identity](../claims/Yin_C_G0948_v6.md#traces) gives
\[
  \sum_{i=1}^{g}\operatorname{arcosh}
             \frac{|w_i-2|+|w_i+2|}{4}=q\mu .
\]
This stays bounded for \(q\asymp1/\mu\) and tends to zero if \(q=o(1/\mu)\).
It grows at every unbounded power for fixed positive measure Salem units, and the inverse pairing is absent for the [binomial controls](../claims/Yin_C_G0345_v1017.md#sharp).

The [reciprocal controls](../claims/Yin_C_G0948_v6.md#statement) have a vanishing sum after keeping only the moduli of the traces and a trace return of degree \(g/q\).
Yet their mean root return degree approaches \(d/2\), and at dyadic inputs of logarithmic size the full modulus is \(l^{o(1)}\) for every \(l\to\infty\) with \(l=o(d)\).
This [independently reviewed comparison](../audits/reviews/Yin_R_G2425_v1.md#finding) excludes recovery from the weaker data at these inputs.
It leaves open the use of the full sum, strict minimality or other exponents.
The [Salem comparison](../computations/programs/Yin_J_G0219/readme.md#results) also separates the adjusted degree question from the full modulus test.

I retain the search for an upper bound opposing the [degree sum](../claims/Yin_C_G0345_v1017.md#records), the [modulus bound](../claims/Yin_C_G0948_v5.md#statement) or the [prediction bound](../claims/Yin_C_G0933_v178.md#statement).
I defer the two-row tests based solely on trace magnitudes and recovery of a single lower trace.

<a id="obstruction"></a>
## Central Obstruction and Key Open Points

The missing step is an arithmetic consequence of the full radial information for dense inputs.
At \(l=o(d)\) mere dimension counting does not force local relations on \(2(l+1)\) columns.
The absence of a common rational lift is allowed in the modulus test.
Control of the real prediction cost may use real coefficients, but must reach the original long interval or the joint comparison with the same prime powers.
A bound for a short initial interval alone leaves the long interval open.

<a id="next-step"></a>
## Next Discriminating Step and Decision Conditions

1. Compare the integral form with entries \(\operatorname{Tr}(\alpha^{i-j})\) to the positive Gram form obtained by replacing every root by its phase.
   Test whether one can control the error on a full set of independent columns, including at the lengths needed by [S34](Yin_S_G0034.md#volumes).
   If early moment accuracy loses the full dimension, seek a different integral or determinant test using the total radii.
2. The separate search for a way to use strict minimality suggested averaging contractions of the traces over permutations of real translations.
   Check whether the contracted polynomial can retain a monic integer factor with a root outside the real interval \([-2,2]\).
   Test the integrality requirement even for contractions close to the identity and distinguish the whole polynomial from a single factor.
3. Reopen the two-row construction when a mechanism using the stronger data forces local agreement above one half at enough primes, or a full modulus above \(l^{1+\varepsilon}\) with independent longer rows.
   Transfer a genuine prediction upper bound to [S34](Yin_S_G0034.md#volumes).

<a id="evidence"></a>
## Evidence Pointers

- Sharp multi-target return-degree count, sum lower bound and fixed-measure binomial equality controls: [C345v1016](../claims/Yin_C_G0345_v1016.md#statement) ([R2421](../audits/reviews/Yin_R_G2421_v1.md#finding)), [C345v1017](../claims/Yin_C_G0345_v1017.md#statement) ([R2422](../audits/reviews/Yin_R_G2422_v1.md#finding)).
- Prime-decoupled two-row modular product and partial-gcd ceiling \(Q\le l^{1+o(1)}\): [C948v5](../claims/Yin_C_G0948_v5.md#statement) ([R2418](../audits/reviews/Yin_R_G2418_v1.md#finding)), using [Che26c-U001](../audits/literature/Che26c/Yin_U001.md#multiplicity).
- Shift-Gram determinant and prime-power prediction lower bounds awaiting an opposing upper bound: [C933v178](../claims/Yin_C_G0933_v178.md#statement) in [S34](Yin_S_G0034.md#volumes).
- Twisted rational-power short-multiple criterion and missing residue-concentration upper bound: [C147v284](../claims/Yin_C_G0147_v284.md#comparison) in [S22](Yin_S_G0022.md#mechanism-and-duality).
