---
author: Yin
---

# Cut polynomials with an exceptional edge

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Construct integral reciprocal polynomials from weighted cuts, with a sign change and a vanishing upper bound for the full positive measure. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with control of all coefficients at the actual graph size or an obstruction for general networks. |

<a id="mechanism"></a>
## Two terminals in a connected graph

On 31 December 2026 UTC I chose a construction proposed by a strategy delegate for [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The comparison of the available routes left the [inverse multiplication](Yin_S_G0075.md#scattered) dependent on the desired polynomial and the [rational node construction](Yin_S_G0076.md#uniform) excluded.
The [modular functions](Yin_S_G0077.md#mechanism) have a local lower bound test.
The [power substitutions](Yin_S_G0078.md#mechanism) require control of coefficient length.
I also requested a direct construction of a counterexample from data independent of a small measure input.

Assign positive integer weights to the vertices of a connected graph and rational numbers strictly between zero and one to its edges.
Use the weight of each subset as an exponent and the product of the edge numbers on its cut as its coefficient.
Split this sum into \(A,B\) according as two fixed distinct terminals are together or separated.
Test \(F=A-\lambda B\) with \(\lambda>1\).
The proposed argument uses a circle of zeros for \(A+sB\) for the entire interval \(-1\le s\le1\) and [the interval estimate](../claims/Yin_C_G0980_v9.md#interval).
The sign at one must ensure positive measure.

The [stable reciprocal sums](Yin_S_G0058.md#stable) also use a perturbation outside an interval.
Here the coefficients are obtained by summing over cuts with interacting edges.
Paths can overlap and the vertex degrees, weights and number of vertices can all grow.
The arithmetic constraint is simultaneous divisibility in every sum of cuts of the same weight.
It can be tested independently of choosing a stable factor or prescribing the output.

<a id="test"></a>
## A test with one common rational edge number

I assigned the full analytic bound, the first obstructions for regular bipartite graphs and the sign and integrality tests when the common edge number is \(q=(b-1)/b\) and \(\lambda=q^{-r}\), with \(r\) the regular degree and \(r/b\to0\).
The denominator at a largest cut interacts with the minimum terminal cuts in this case.
The next test allows arbitrarily many such cuts and arbitrary positive integer vertex weights.
It must address all coefficients at once, including the lowest degrees of the nonterminal vertices.
A bound for a single prescribed graph size or for equal vertex weights alone would leave the main test open.

<a id="precision"></a>
## How much divisibility does a graph require?

The [interval bound and sign](../claims/Yin_C_G1015_v1.md#statement) hold for the entire cut polynomial.
In a regular bipartite graph with the stated terminal connectivity, the maximum cut controls the prime valuations of the exceptional parameter.
The [first two coefficients](../claims/Yin_C_G1015_v1.md#pairs) and the [residual cases](../claims/Yin_C_G1015_v1.md#residues) exclude equal vertex weights.
When every nonterminal degree is odd the [second modulus](../claims/Yin_C_G1015_v2.md#statement) already forces the parameter to exceed \(1+1/16\) under integrality and the strict sign at one.
I chose even regular degree and unrestricted positive integer weights as the next test.

The [two branch constructions](../claims/Yin_C_G1015_v3.md#statement) admit simultaneous cancellation at every prescribed finite precision and any prescribed number of initial integral coefficients, with a failure at the next coefficient.
They allow nested and crossing minimum cuts.
The scalar congruence includes a factor of two from the two terminal assignments.
The [required precision](../claims/Yin_C_G1015_v3.md#limits) for full integrality grows linearly with the length chosen in the construction.
This suggested applying a valuation estimate to a transfer matrix on that very same graph.

At the other end, the [least nonterminal weight](../claims/Yin_C_G1015_v4.md#statement) imposes divisibilities on the individual components of an induced graph even after allowing contributions from the other weights.
There is an extra term when the terminal weights sum to twice this least weight.
The [lift by ladder polynomials](../claims/Yin_C_G1015_v4.md#lift) shows how congruences at fixed precision can still be met.
I assigned the [uniform bound proposed for individual components](../claims/Yin_C_G1015_v4.md#limits) and the scalar test without a repeated block assumption as separate investigations.

<a id="repetition"></a>
## Comparing full precision with the number of copies

The [repeated branch estimate](../claims/Yin_C_G1015_v5.md#statement) now addresses the length chosen on the same graph.
The difference at two consecutive lengths gives an [exact valuation of the ratio of the two leading eigenvalues minus one](../claims/Yin_C_G1015_v5.md#local).
The [controlled residue field](../claims/Yin_C_G1015_v5.md#field) allows the use of [Yu's estimate](../audits/literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound) with all field and matrix costs retained.
Integrality at one bounds the repetition count, and integrality at the first nonterminal weight gives a competing lower bound.
This [excludes the nested and crossing families](../claims/Yin_C_G1015_v5.md#application) for unbounded denominators, even with arbitrary changes of vertex weights.
The successful lifting at any prescribed fixed precision cannot give the required integral output in those families.

I retain the tests for nonidentical blocks and the weights on connected components.
The repeated branch calculation does not apply to arbitrary networks, and another fixed number of denominator layers would not decide that case.

<a id="deletions"></a>
## Connected components and scalar factors

The [cyclic graphs of maximum degree six](../claims/Yin_C_G1015_v6.md#statement) disprove the proposed linear bound for the integer in [the component test](../claims/Yin_C_G1015_v4.md#limits).
Their [unique minimizing coefficient](../claims/Yin_C_G1015_v6.md#slope) allows powers of two growing exponentially in the size of the graph.
However the [necessary cancellation by deletions](../claims/Yin_C_G1015_v6.md#deletion) and the [loss per affected block](../claims/Yin_C_G1015_v6.md#exclusion) exclude every denominator at least three for those components under the specified weight gap.
Both [initial and Laurent conditions at any prescribed precision](../claims/Yin_C_G1015_v6.md#correction) can hold together on larger graphs.

The [factor estimate at one](../claims/Yin_C_G1015_v7.md#statement) requires almost all of the degree to come from factors whose cleared evaluations have a large part supported at primes of the denominator.
In particular a factor of degree at least a constant times \(n/\log n\) must contribute, where \(n\) is the number of vertices.
The [two conditional sums of a subgraph](../claims/Yin_C_G1015_v7.md#local) can force a common monic factor excluding integrality.
The [correction networks of different sizes](../claims/Yin_C_G1015_v7.md#lift) retain this obstruction after any prescribed scalar precision is attained.
They still allow repeated copies in the subgraph.

I pause this route.
No estimate on the required large irreducible factor for general graphs, or on all deletion losses, follows from these examples.
Reconsider a construction controlling the simultaneous coefficient conditions at its actual size or an obstruction to them for general networks.
