---
author: Yin
---
# Genuine-integer fixed-window falsification and escaping-radius multiscale constructions

<a id="window-falsification-and-multiscale"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether genuine irreducible reciprocal integer inputs have unbounded absolute logarithmic means in a specified fixed measure window, or yield a sequence with positive total measure tending to zero. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test growing-width perturbations and reciprocal factors with large nontorsion cofactors. Revisit type IV only for an invariant of the target or an independent construction of the targets themselves. |
| parent | [Arithmetic heights and resultant route](Yin_S_G0004.md#route) |

<a id="split-lineage"></a>
## Split lineage, exact negation targets and excluded templates

2026-12-15 UTC.
Split from [parent S4](Yin_S_G0004.md#arithmetic-resultant-route) under the [proof-and-refutation organization rule](../../framework/rules/strategies.md#proof-and-refutation-direction) so that genuine-\(\mathbb Z[z]\) refutation and counterexample testing is managed independently of [S4](Yin_S_G0004.md#arithmetic-resultant-route)'s positive fixed-\(r\) torus height bounds and [S8](Yin_S_G0008.md#signed-frobenius)'s rank-\(\ge d/2\) upper-bound derivations.

The two tests have different quantifiers.

1. For a fixed \(u>0\), seek monic irreducible reciprocal nontorsion units \(Q_i\) with \(m(Q_i)\in[u,2u)\) and \(\|\log|Q_i|\|_1\to\infty\).
   This disproves the [equivalent uniform bounds](../claims/Yin_C_G0147_v200.md#window) and the [single-orbit height bound](../claims/Yin_C_G0147_v202.md#equivalence) on that family.
   It leaves other windows open.
   The same window may still admit a bound on the special dyadic powers arising from shrinking degree-preserving minima.
   In particular the [counterexample with cyclotomic factors](../claims/Yin_C_G0147_v214.md#countertest) settles only the enlarged squarefree class.
2. A sequence of nonzero integer polynomials with \(0<m(P_i)\to0\) would answer the [Task](../tasks/Yin_T_G0002_v1.md#contract) by counterexample, subject to [validation](../../framework/rules/computations.md#counterexample-validation) and independent review.
   Conversely a proof covering even one appropriate window of the required powers would establish the gap.

The cost of [clipping all individual distances below the mesh](../claims/Yin_C_G0147_v214.md#clipping) is bounded on these integral grids at bounded measure.
Divergence does not by itself challenge [Dimitrov–Habegger Conjecture 1.5](../audits/literature/DH24b/Yin_U001.md#dh24b-u001).

**Suspended templates (do not rerun):**
- Fixed-sparsity and bounded-term-count scans ([C147v171](../claims/Yin_C_G0147_v171.md#bounds)), bounded-Boyd-seed completions ([C147v184](../claims/Yin_C_G0147_v184.md#ratio)), bounded nonreciprocal Pisot seeds with torsion-only complement ([C147v199](../claims/Yin_C_G0147_v199.md#returns)), irreducible perturbations of bounded exponent span ([C345v900](../claims/Yin_C_G0345_v900.md#gap)), bounded-prime-count central shifts ([L457v2](../ledger/Yin_L_G0457_v2.md#bounded-prime-count-completion)), and bounded-parameter Type IV triples ([C147v200](../claims/Yin_C_G0147_v200.md#radii)).

<a id="unexcluded-corridors"></a>
## Candidate constructions and the condition for returning to type IV

2026-12-15T05:39 UTC.
The first two constructions below remain active.
They provide tests of the bounds, with no claim that every possible failure belongs to these classes.

2026-12-15T06:04 UTC.
Exclude the [two aligned truncations of the theta product](../claims/Yin_C_G0345_v926.md#theta) and the [continuations with the specified initial agreement](../claims/Yin_C_G0345_v927.md#theta) as sources of bounded total measure for the whole polynomial.
The first calculation gives growth of order \((\log n)^2\).
In the second, even a fixed sufficiently long multiple of the last progression exponent forces growth with no restriction on the eventual degree.
This leaves changes within the required coefficient range, or the extraction of an irreducible factor with a large nontorsion complement.
Prioritize the latter question for the [parent with many expanding roots in a shrinking arc](../claims/Yin_C_G0345_v901.md#construction).

1. **Growing-width irreducible perturbations of multiscale cyclotomic products:**
   Allow both the perturbation exponent span and the number of active prime conductors to grow with \(d\) (escaping the bounded-width derivative control of [C345v900](../claims/Yin_C_G0345_v900.md#arithmetic) and the two-class / order-\(\ge 5\) rigidity of [C345v903](../claims/Yin_C_G0345_v903.md#consequences), [C345v910](../claims/Yin_C_G0345_v910.md#statement)), testing whether arc fluctuations of [C905v7](../claims/Yin_C_G0905_v7.md#cost) can be held inside a fixed measure window \(m(Q)\in[u,2u)\) while \(\|\log|Q|\|_{L^1(S^1)}\) or \(h(Q(\zeta_{2n}))\) grows.
2. **Individual irreducible reciprocal factors with large-nontorsion-measure cofactors ([C913v1](../claims/Yin_C_G0913_v1.md#cofactor-price)):**
   In [C147v199](../claims/Yin_C_G0147_v199.md#returns), boundedness of \(L_Q\) relied on the complement of the Salem factor being purely cyclotomic.
   Construct integer parents \(A(z)=Q(z)R(z)\in\mathbb Z[z]\) of controlled sparse or interlaced shape whose cofactor \(R(z)\) carries growing nontorsion Mahler measure while the isolated irreducible reciprocal factor \(Q(z)\) stays in \(m(Q)\in[u,2u)\) (or shrinks toward \(0\)), and test whether division by \(R(z)\) breaks the pair-height bound on \(Q\) alone.
3. **Type IV with growing radii.**
   The [necessary escape](../claims/Yin_C_G0147_v200.md#radii) for shrinking outputs remains valid.
   But [both irreducibilities and the escape asymptote](../claims/Yin_C_G0901_v616.md#statement) hold along integral rays over every fixed Salem number.
   Even a prescribed lower bound on the radii can be met separately for each target without changing its polynomial or its boundary logarithm.
   Suspend this selection test.
   A [bound on the least cost](../claims/Yin_C_G0901_v616.md#consequence) or a construction that varies the Salem output independently could justify another test.

For any proposed factorization, account for the Mahler measure left after removing the full cyclotomic part.
A bound for a parent with a large nontorsion cofactor needs an argument isolating the designated irreducible factor.
A uniform bound confined to the sampled constructions cannot be used for [S8](Yin_S_G0008.md#signed-frobenius) without a reduction to them.
