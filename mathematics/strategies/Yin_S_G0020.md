---
author: Yin
---

# Quadratic reciprocity and sign changes in dyadic trace fields

## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an absolute lower bound for positive total logarithmic Mahler measure from the cost of the odd prime ideals giving a prescribed real signature. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused after the degree-ten Lehmer exception refuted independent-prime threshold transfers (C933v16), zero-signature ideal models made distinct-prime weights arbitrarily small (C933v33), and Walsh-layer volume and pair-relation bounds stalled uniform cube selections (C933v38--v39); word-coloring Jacobian and involution tests are tracked separately in paused S23. Reopen only on an arithmetic lower bound for actual polynomial prime-ideal norms compatible with the degree-ten exception. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

<a id="pause-and-separation"></a>
## Pause of dyadic signature tower and separation of word-coloring route `S23`

2026-12-16 UTC.
Disposition `active` -> `paused` (this subroute has no child routes), while the multi-colored signed binary return-word and `Ope26u` relative-Jacobian line developed in [C933v46](../claims/Yin_C_G0933_v46.md#statement)--[C933v91](../claims/Yin_C_G0933_v91.md#statement) and [L466v1](../ledger/Yin_L_G0466_v1.md#question) is organized independently under [S23](Yin_S_G0023.md#colored-returns-and-involution).
On the dyadic trace-field quadratic-reciprocity mechanism itself ([C933v1](../claims/Yin_C_G0933_v1.md#statement)--[C933v39](../claims/Yin_C_G0933_v39.md#statement)):
1. Lehmer's degree-ten polynomial already achieves asymptotic cost strictly below the \(\log 2\) lower limit of the independent-prime projection-and-parity model ([C933v16](../claims/Yin_C_G0933_v16.md#arithmetic)), while abstract admissible zero-signature sequences make distinct rational-prime weight arbitrarily small ([C933v33](../claims/Yin_C_G0933_v33.md#examples)).
2. Bounded-variation dyadic signature classification reduces incomplete pairs to conductors \(f>4095\) with prime-order quotients ([C933v31](../claims/Yin_C_G0933_v31.md#alternative)), which leaves actual prime-ideal norm costs unproved even if completed, and binary-code cube transfers hit both the rank-independent Minkowski volume barrier on Walsh layers ([C933v38](../claims/Yin_C_G0933_v38.md#lattice)) and the vanishing-fraction barrier for fixed pair relations ([C933v39](../claims/Yin_C_G0933_v39.md#pairs)).
**Reconsideration condition:** reopen S20 only if an explicit arithmetic lower bound on the odd prime-ideal norm \(\log\mathrm N I\ge\delta D\) for actual trace evaluations of a single shrinking record tower (compatible with the degree-ten exception) or a vertex-varying cube code bypassing [C933v38](../claims/Yin_C_G0933_v38.md#lattice)--[C933v39](../claims/Yin_C_G0933_v39.md#pairs) is identified; primary arithmetic effort shifts to [S22](Yin_S_G0022.md#annular-resultant-cofactor-avoidance).

<a id="transfer"></a>
## From the original polynomial to quadratic characters

This route arose from a strategic discovery proposal for Yin.
It uses the [one-order trace data](../claims/Yin_C_G0933_v6.md#labels) from S4 and replaces the height comparison of [S8](Yin_S_G0008.md#signed-frobenius) by a signature condition.
Both earlier routes retain their own objectives.

For a fixed power-degree-preserving reciprocal input \(P\) of degree \(d\) and positive measure \(\mu\), keep the full observation \(Q_1(t_N)\) in the [real dyadic field](../claims/Yin_C_G0933_v9.md#transfer) of degree \(D=N/4\).
The quotient \(Q_8(t_N)/Q_4(t_N)\) is a [square at two](../claims/Yin_C_G0933_v9.md#dyadic) for all sufficiently large dyadic \(N\).
The product of odd prime ideals of odd valuation has [logarithmic norm](../claims/Yin_C_G0933_v9.md#weights) asymptotic to \(12D\mu\) for this fixed input.
The asymptotic uses the [relative height inequality](../audits/literature/Ope26u/Yin_U001.md#equal-field) at its [accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
[Quadratic reciprocity](../claims/Yin_C_G0933_v9.md#symbols) recovers the negative signs at infinity from the quadratic characters of circular units at these primes.
In angular order there are at most \(d\) sign changes.
These signs alone do not retain all coefficients.

<a id="test"></a>
## The missing uniform estimate

Seek one \(\delta>0\) such that, for every fixed \(k\ge1\), infinitely many dyadic \(N\) satisfy
\[
           \log\mathrm N I\ge\delta D
                \quad\text{for all }I\in\mathcal I_N(k)
\]
with precisely the [support, multiplicity and signature restrictions](../claims/Yin_C_G0933_v9.md#statement).
This is open.
It would imply the gap by [C933 v9, (2)](../claims/Yin_C_G0933_v9.md#gap), taking \(k=d\) after fixing the polynomial.
The conductors can depend on \(k\), whereas the positive constant must be independent of \(k\).
This estimate may be stronger than the original problem.

For a falsification test at one rational prime and constant signature, use the [complete fibers](../claims/Yin_C_G0933_v9.md#fibers) and [subgroup cliques](../claims/Yin_C_G0933_v9.md#comparison).
A violation by this mechanism needs the [full range of conductors](../claims/Yin_C_G0933_v9.md#limits) for each threshold with a fixed bound on the number of labels.
For several rational primes investigate how small their joint norm can be under cancellation of the character vectors.
Keep the positions of their prime ideals above the rational primes.
A construction allowing arbitrarily large prime factors without a cost estimate will not test the required threshold.

If the stronger estimate fails, isolate its failed hypothesis on ideals and return to the special values supplied by one fixed polynomial throughout the tower.
Counterexamples consisting only of ideals do not produce a sequence of positive Mahler measures tending to zero.

<a id="tower"></a>
## The estimate for a sequence with common sign data

2026-12-15T11:12 UTC.
Prioritize [the weaker estimate over all sufficiently high levels](../claims/Yin_C_G0933_v11.md#criterion).
One monic polynomial modulo two fixes the dyadic contribution and one real step function determines the [archimedean signs](../claims/Yin_C_G0933_v11.md#signs) for the entire sequence.
Keep the [global multiplicity and separation restrictions](../claims/Yin_C_G0933_v11.md#chains).
For a polynomial input a [unit equation](../claims/Yin_C_G0933_v11.md#unit-equation) forces nonempty odd support.
An [upper estimate](../claims/Yin_C_G0933_v11.md#prime-budget) suffices for the implication to the unrestricted gap, so this implication is independent of the higher \(abc\) inequality.
The asymptotic in the earlier transfer remains useful for finer questions about the distribution of prime factors.

Test first whether an admissible sequence can have zero signatures at costs below any fixed positive multiple of \(D_N\) for all sufficiently large \(N\).
At a single level the [identification by square classes](../claims/Yin_C_G0933_v10.md#classes) relates minimal cancellations to odd class numbers.
[Tuples of any fixed even length](../claims/Yin_C_G0933_v10.md#patterns) can require every rational prime in the tuple, even if labels on a proper subset may be chosen afresh.
For the [instance of four primes](../computations/programs/Yin_J_G0208/readme.md#outcome) and the general [cost comparison](../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation), minimize only among nonempty products satisfying the variation bound.
Investigate simultaneous residue character cancellation with a cost bound, including products of growing length, and test the effect of requiring the same sign data on all levels.

<a id="independence"></a>
## Actual prime characters and a comparison with independent vectors

2026-12-15T11:43 UTC.
Use the [binary transform](../claims/Yin_C_G0933_v12.md#transform) to evaluate the dyadic signs.
For compatible data the [first sign equations on all levels](../claims/Yin_C_G0933_v12.md#projection) imply the rest.
Keep the [common real function](../claims/Yin_C_G0933_v12.md#grids), the separation and the prime budget.
The [two split orbits at order seventeen](../computations/programs/Yin_J_G0209/readme.md#orbits) and [bounded searches](../computations/programs/Yin_J_G0209/readme.md#search) test only the specified finite ranges.

A constant signature over one rational prime in the tower yields a [zero signature one level down](../claims/Yin_C_G0933_v13.md#descent).
The [restricted equivalence](../claims/Yin_C_G0933_v13.md#tower) still requires a size estimate for the actual primes.
For many primes, zero signatures are attainable on every high level at a prescribed [positive limiting cost](../claims/Yin_C_G0933_v15.md#statement), even with every rational prime used at most once.
The construction with subexponential individual prime sizes attains \(2\log2\).
It does not establish a lower bound.

In the [independent assignment preserving projections and parities](../claims/Yin_C_G0933_v16.md#model), almost surely every admissible sequence has lower limiting cost at least \(\log2\) and this value is [attained](../claims/Yin_C_G0933_v16.md#attainment).
The [arithmetic exception in degree ten](../claims/Yin_C_G0933_v16.md#arithmetic) lies strictly below this threshold at every sufficiently large conductor.
Consequently the model's small-event estimates cannot be carried over uniformly to the actual primes.
Seek an arithmetic lower bound compatible with this exception, or a mechanism producing arbitrarily small eventual cost.

<a id="parities"></a>
## Parities of binary sums at actual primes

2026-12-15T12:28 UTC.
A [second moment for the actual labelled sums](../claims/Yin_C_G0933_v20.md#statement) detects the behavior of the [degree-ten input](../claims/Yin_C_G0933_v20.md#lehmer) without any assumption of independence among primes.
Study the [lower estimate on conditional biases](../claims/Yin_C_G0933_v20.md#criterion) at a fixed number of translates before increasing their number.
The sampling averages concern one tuple held fixed throughout each word.
The separate [mask when there are no unit-circle roots](../claims/Yin_C_G0933_v20.md#masks) uses a circular unit, since the paired ideal signs vanish.
An application using only the paired signs must retain that limitation.

<a id="classification"></a>
## Which dyadic signs have bounded variation

2026-12-15T12:34 UTC.
When the number of changes is bounded, [the surviving jumps have rational labels](../claims/Yin_C_G0933_v17.md#statement).
This supplies the hypothesis of the [fixed angular description](../claims/Yin_C_G0933_v19.md#statement).
The two corresponding finite sets remain paired after [raising roots to an odd prime power and folding the multiplied cuts](../claims/Yin_C_G0933_v22.md#pushforward), with multiplicities taken modulo two.
The [full fibers at a highest prime power](../claims/Yin_C_G0933_v24.md#denominators) then force equality of the least common denominator of the angles and the least common multiple of the orders of the residue roots of odd multiplicity.

In particular, the two separate order-seventeen trace factors each have [unbounded variation](../claims/Yin_C_G0933_v24.md#seventeen).
This conclusion uses only the row at conductor 128 as a finite witness.
More generally, the [exact denominator](../claims/Yin_C_G0933_v24.md#statement) supplies the fixed-grid hypothesis in [C933 v25](../claims/Yin_C_G0933_v25.md#variation).
For every odd least common multiple through 4095 the [rank test](../claims/Yin_C_G0933_v25.md#range) therefore forces complete cyclotomic parity classes away from \(X\) whenever variation is bounded.
Such classes give [bounded variation](../claims/Yin_C_G0933_v12.md#complete) without an order bound.
The converse at unbounded orders remains to be determined.

For the original fixed inputs the [signature is constant infinitely often](../claims/Yin_C_G0933_v24.md#actual) exactly when there are no unit-circle roots and reduction modulo two is a square.
In this case it vanishes on a tail.
On all other inputs a nonempty sign pattern alone still gives no exponential cost estimate.
Seek a relation between its actual arithmetic origin and the norm of the prime ideal product.

<a id="multipliers"></a>
## Separating the angular and residue conditions

2026-12-15T12:47 UTC.
The [four independent multipliers](../claims/Yin_C_G0933_v26.md#statement) test any proposed exact matching of the two finite sets at the odd denominator.
They remain available after [taking all odd inverse images](../claims/Yin_C_G0933_v26.md#extensions).
Use the freedom to vary both factors separately and take the span of their translates.
Test whether a nonconstant choice within an order would also give an exact matching on the cosets of a quotient of prime order.
This can reduce the number of cases in the classification.
Even a complete classification would leave the [arithmetic cost](#test) to be controlled, including inputs with no surviving changes.

<a id="quotients"></a>
## Reduction to a quotient of prime order

2026-12-15T13:19 UTC.
[Spanning by projected sine differences](../claims/Yin_C_G0933_v28.md#statement) and the bilinear identity now give [one compatible system of matching multipliers](../claims/Yin_C_G0933_v31.md#statement) for all pairs at all odd orders.
For each fixed base, the projection uses sufficiently large powers of exactly its primes.
The [exchanged Fourier transforms](../claims/Yin_C_G0933_v29.md#restriction) separate orders.
In particular, at every product of powers of \(3,5,17,257,65537\) one has the [full converse](../claims/Yin_C_G0933_v29.md#statement), by the character reduction and [seven finite witnesses](../computations/programs/Yin_J_G0212/readme.md#outcome).

In general the support of the isometry supplies [the projected hypothesis](../claims/Yin_C_G0933_v30.md#projected) for every fixed base that is a multiple of the relevant order.
Consequently [an incomplete pair exists at \(d\)](../claims/Yin_C_G0933_v31.md#alternative) exactly when some conductor \(f\mid d\) greater than 4095 supports a primitive quotient of prime order trivial on doubling and signs with a matching common to all its cosets on every dyadic level.
A failure for a single coset and level suffices to discard a proposed matching.
The [lifted tests](../claims/Yin_C_G0933_v30.md#statement) give an equivalent formulation using only dyadic ratios.
For quadratic quotients at prime conductor, the [test at sixteen](../claims/Yin_C_G0933_v32.md#statement) already discards a set of density \(1/16\) among primes.
Seek an argument treating unbounded conductors, including composite conductors, instead of testing successive denominators individually.
Keep the [uniform ideal estimate](#tower) as a separate objective.

At odd prime index use [the common-shift criterion](../claims/Yin_C_G0933_v34.md#criterion) including vanishing Fourier coefficients.
The [reflection test](../claims/Yin_C_G0933_v34.md#square) fails for [both tested prime squares](../computations/programs/Yin_J_G0213/readme.md#outcome).
General squarefree and mixed conductors remain in the problem.

<a id="independence-actual"></a>
## Independent square classes for one input

2026-12-15T13:49 UTC.
Suspend attempts to deduce a uniform bound on the distinct rational prime weight or on the relative discriminant per rank from the three abstract tower conditions alone.
The [admissible examples with zero signatures](../claims/Yin_C_G0933_v33.md#examples) can make those costs arbitrarily small, with the original ideal cost still bounded away from zero.
For an actual fixed polynomial the [simultaneous deletion at all earlier levels](../claims/Yin_C_G0933_v33.md#actual) leaves asymptotically full weight on previously unused singleton primes.
The weight asymptotic uses the stated higher \(abc\) input.
This yields [independence of the conjugate classes](../claims/Yin_C_G0933_v33.md#independence) after projection and [uniform costs on all their subspaces](../claims/Yin_C_G0933_v33.md#products).
Seek an estimate using the actual square-root representatives and their dyadic and archimedean values.

<a id="codes"></a>
## Sums indexed by binary codes

2026-12-15T14:13 UTC.
The [code transfer](../claims/Yin_C_G0933_v35.md#statement) uses independent changes of square-root signs at both the dyadic and the infinite places.
The extra gain in the norm comes from the distance to the dual.
Curtail the proposed simplex selection on every small input, since [raising the roots to suitable powers](../claims/Yin_C_G0933_v35.md#repowering) would defeat it on a hypothetical shrinking family.
The argument on [strict degree records](../claims/Yin_C_G0933_v35.md#records) still permits the [variable-rank criterion](../claims/Yin_C_G0933_v35.md#criterion).
The necessary estimate on the individual logarithms does not supply the required upper bound on the same assignment across all embeddings.
Seek a structural method of choosing the code and signs, or determine what forces all such choices to be expensive.

2026-12-15T15:07 UTC.
The [covering-radius calculation](../claims/Yin_C_G0933_v36.md#statement) bounds the allowed mean absolute logarithm for variable rank.
The [isolated geometric blocks](../claims/Yin_C_G0933_v36.md#blocks) cannot carry a positive fraction of the rank in the proposed upper estimate on a shrinking sequence.
The [angular example](../claims/Yin_C_G0933_v36.md#calibration) omits the original polynomial.
Curtail that block construction.

Allow [integer coefficients on the entire cube](../claims/Yin_C_G0933_v37.md#statement).
For each fixed input there are many [ternary choices meeting the energy estimate](../claims/Yin_C_G0933_v37.md#abundance).
The [Fourier support requirement](../claims/Yin_C_G0933_v37.md#obstruction) prevents inferring a sufficient gain at two from abundance.
Neither low degree alone nor using the [unsquared trace values on faces](../claims/Yin_C_G0933_v37.md#vanishing) solves the [joint selection problem](../claims/Yin_C_G0933_v37.md#criterion).
The selection is a contradiction target on a hypothetical shrinking sequence of records.
Finding vectors on a fixed polynomial that violate the proved norm inequality is impossible.

2026-12-15T15:22 UTC.
Stop testing complete Walsh layers for the [simultaneous selection](../claims/Yin_C_G0933_v37.md#criterion).
The [individual lower bound](../claims/Yin_C_G0933_v38.md#maximal) uses all maximal coefficients in any translation.
A [volume estimate independent of the lattice rank](../claims/Yin_C_G0933_v38.md#lattice) rules out a proof by reaching the Minkowski threshold inside the energy region, even allowing [actual cancellation at the dyadic places](../claims/Yin_C_G0933_v38.md#cancellation).
The lattice estimate gives no extra control of exceptional individual vectors.
Pursue irregular supports only with a specific argument for their energy across the same arithmetic embeddings.

2026-12-15T17:24 UTC.
The [signed translate separation](../claims/Yin_C_G0933_v39.md#statement) now grows in the limit of shrinking measure, with the conductor limit taken first for each fixed input.
Under the same degree and energy bounds, [fixed pair relations](../claims/Yin_C_G0933_v39.md#pairs) on the support of an array can cover only a vanishing fraction of the coordinates, even allowing overlap or arbitrary dependence among pairs.
This argument uses the elementary truncation estimate and requires no higher \(abc\) inequality.
Stop attempts to use a positive fraction of common pair relations.
For more general supports test relations that may vary with the vertex, subject to the same bounds on the degree, the energy and the distance.
