---
author: Yin
---

# New relations in the graded algebra of digit expansions

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Compare a lower growth bound obtained from minimal homogeneous relations with the count using every embedding. Test dependencies of the same words before and after reduction. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reopen on a forced nonzero last digit in the larger ideal or a construction with genuinely different unit representatives. |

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

<a id="two-sides"></a>
## Can the same relation be restricted from both sides?

On 1 January 2027 UTC I returned to the original [growth test](#mechanism) after the [single-pair proposal](../ledger/Yin_L_G0505_v1.md#next).
I asked for either a reason that two exterior observations force a short list of possible intervening partial sums, or an arithmetic constraint on the exact equalities among the surviving words.
I also compared the [extra identifications in a signed quotient](Yin_S_G0018.md#bounded-representatives) with equalities in the original order.

[The simultaneous construction](../claims/Yin_C_G0990_v15.md#statement) rules out the proposed list inference even with the two exterior observations, the intervening gap and the specified block counts.
It works on any hypothetical shrinking sequence of strict records.
The support can be made nearly full on a shrinking Salem sequence.
The stronger [comparison at a fixed aggregate](../claims/Yin_C_G0990_v15.md#aggregate) needs several rows and the extra condition \(\mu\log d\to0\).
It leaves the slow decay regime open.

For the other test, take one pair of independent binary words of length \(n=\lceil Cd\log d\rceil\) with \(C>0\) fixed.
The [weighted estimate at all conjugates](../claims/Yin_C_G0931_v14.md#weights) gives an earlier cutoff than the direct norm bound.
On shrinking records all dyadic coincidence tests equal exact equality by a depth \((1/2+o(1))\log_2 n\).
[Conditioning on earlier frequency digits](../claims/Yin_C_G0931_v14.md#blocks) still pays the original loss.
[Large-measure examples](../claims/Yin_C_G0931_v14.md#control) can reproduce the entire modular experiment of the given cyclotomic inputs through the proposed terminal depth.

I now test the weaker requirement of [one pair surviving one modulus but failing the next](../claims/Yin_C_G0931_v14.md#certificate).
Such a pair at the specified larger depth would itself force a positive gap on the given input sequence.
It must use more than the tested modular restrictions, and the same support has to admit the required signing.
I will stop this use of the congruence test if the proposal can only count survivors without distinguishing their exact zeros, or if it just tests the same residue data as the large-measure examples.

<a id="two-ideals"></a>
## Which differences can supply the last digit?

On 1 January 2027 UTC I compared direct reduction modulo a power of two with [membership in the corresponding power of the ideal generated by two and the polynomial](../claims/Yin_C_G0931_v15.md#ideals).
The latter forces a growing list of exact [signed factors](../claims/Yin_C_G0931_v15.md#powers).
Starting with a multiple of the record polynomial of degree at most a fixed multiple of its degree, no product using a bounded list of polynomials representing twice a unit can meet those requirements along shrinking records.
Each representative can carry at most one required factor.
The [quartic example](../claims/Yin_C_G0931_v15.md#example) distinguishes a unit modulo two from the unit needed in the entire order.

I pause this construction.
The [desired pair](../claims/Yin_C_G0931_v14.md#certificate) only needs the larger ideal, where simultaneous divisibility has not been forced.
A new test would have to control one nonzero last digit there, or provide enough different representatives satisfying the [exact resultant requirement](../claims/Yin_C_G0931_v15.md#products) together with the original bounds on the coefficients and length.
