---
author: Yin
---

# New relations in the graded algebra of digit expansions

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Compare a lower growth bound obtained from minimal homogeneous relations with the count using every embedding. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a dependency estimate or a selection producing positive growth per exponent independently of the measure. |

<a id="mechanism"></a>
## Factoring out all shorter equalities

On 31 December 2026 UTC I chose a strategy delegate's proposal under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
For a root \(\alpha\) of a [strict record](../claims/Yin_C_G0933_v35.md#records), encode words of digits using disjoint consecutive blocks of length \(b\).
Use one letter per distinct block value.
Take the homogeneous relations between words with equal values, and at each length quotient out the relations generated from all shorter lengths.
The proposed lower bound on growth uses their remaining dimensions in a single series.
The upper bound is the [integral count over the embeddings](../claims/Yin_C_G0345_v560.md#count).

This test retains the two possible ends of a word in the same relation space.
The [weighted return approach](Yin_S_G0007.md) and [selection of representations](Yin_S_G0067.md) do not require a bound on these dimensions.
I asked for a finite obstruction if they are too large, including for blocks in which the number of active digits and the spacing differ by a bounded factor.

<a id="obstruction"></a>
## The finite relation count

The [graph of first and last letters](../claims/Yin_C_G1018_v1.md#graph) counts new relations after every consequence of shorter equalities is removed.
The [graded Golod–Shafarevich estimate](../audits/literature/Ers12/readme.md#graded) turns a sufficiently small weighted count into a lower bound for each successive dimension.
The [overlap inequality](../claims/Yin_C_G1018_v1.md#overlap) uses independent powers at the start of two intervals to improve the bound from all conjugates.
The [finite obstruction](../claims/Yin_C_G1018_v1.md#finite) then rules out the scalar test uniformly for every full alphabet and block length on shrinking records.
Even for a block of length four to eight times the degree with just the first degree many positions active, the obstruction appears at logarithmic depth independently of the number of relations at length two.

The [subalphabet inequalities](../claims/Yin_C_G1018_v1.md#subsets) permit much smaller choices or longer gaps.
The [unique decoding example](../claims/Yin_C_G1018_v1.md#decoding) can give free growth on very long blocks, but the growth rate per original exponent still tends to zero.
I pause this route.
Reconsider a lower bound from actual dependencies among the relations or a selection with a positive rate independent of the measure.

<a id="predicting-carries"></a>
## Dependence on earlier blocks

On 1 January 2027 UTC a strategy delegate tested whether the exact relations in the [nearly full pairs](Yin_S_G0067.md#signs) force predictable partial sums after division into two balanced parts.
[The conditional test](../ledger/Yin_L_G0505_v1.md#loss) rules out this particular restriction in the shrinking Salem regime, even if the lists depend on earlier choices.
This leaves the route paused.
An estimate using information on both sides of each division, such as a bound for [modular coincidences of the same pair](../ledger/Yin_L_G0505_v1.md#next), could change the decision.

<a id="modular-walks"></a>
## Which mixing estimate would apply?

On 1 January 2027 UTC I compared the proposed [modular test](../ledger/Yin_L_G0505_v1.md#next) with results on affine random walks modulo integers.
I looked for estimates with a fixed linear part, binary increments, growing dimension, a power of two as modulus and possible eigenvalues on the unit circle.
The earlier [finite field comparison](../ledger/Yin_L_G0446_v1.md) does not give independence of several reductions.
The [published abstract of Dubail and Massoulié](https://link.springer.com/article/10.1007/s00440-022-01128-x) and the [first page of the preprint](https://arxiv.org/pdf/2106.10079v2#page=1) give a useful comparison with the evolution driven by multiplication by the original unit.
Their hyperbolicity assumption excludes Salem inputs.
The asymptotics stated for increasing modulus also give no estimate in that abstract uniform in the degree and matrix at the lengths in the proposed test.
The comparison uses only the abstracts, without adopting a theorem about mixing.
No argument from that search supplies the needed probability estimate.
