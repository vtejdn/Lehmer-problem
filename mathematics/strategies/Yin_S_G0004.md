---
author: Yin
---

# Arithmetic heights, rational substitutions and three-line pencil rigidity

<a id="arithmetic-resultant-route"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Single Lehmer Task](../tasks/Yin_T_G0001_v1.md#contract) | Use S68 to test simultaneous root counts for an integral perturbation of a shrinking record. Other height and resultant constructions remain deferred. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether a single record supplies a common delay or integral direction with few exterior roots for both signs. |

## Breakthrough Target and Subroute Architecture

This trunk seeks a uniform Mahler-measure gap by combining global height inequalities, resultant/discriminant valuations at finite primes, and rational or bivariate eliminations on degree-preserving [shrinking strict records](../claims/Yin_C_G0933_v35.md#records).
The [three-line test](Yin_S_G0057.md#relative) uses [C345 v1036](../claims/Yin_C_G0345_v1036.md#statement) for primitive rational lines and [C978 v8](../claims/Yin_C_G0978_v8.md#statement) over extensions of the field of roots of unity.
For three distinct lines in a pencil with no common nonconstant factor, the maximum over embeddings of their summed measures is either zero or at least \(\epsilon_D>0\), provided the representatives have algebraic integer coefficients with first nonzero coefficient one and generate relative degree at most \(D\).
The zero case includes three cyclotomic lines and gives no contradiction.

Alongside the test of third-line supply [S68](Yin_S_G0068.md#route) and [S57](Yin_S_G0057.md#route), this trunk coordinates:
- Joint-height partner bounds, sumset/box presentations and three-fiber degree control: [S48](Yin_S_G0048.md#route) (absorbing [S49](Yin_S_G0049.md#route); [C147v290](../claims/Yin_C_G0147_v290.md#partners), [C147v317](../claims/Yin_C_G0147_v317.md#statement), [C944v28](../claims/Yin_C_G0944_v28.md#statement)).
- Complete rational pullbacks, indecomposable record traces and variable-bidegree parent exclusions: [S19](Yin_S_G0019.md#pullbacks) ([C345v952](../claims/Yin_C_G0345_v952.md#records), [C345v953](../claims/Yin_C_G0345_v953.md#trace), [C944v27](../claims/Yin_C_G0944_v27.md#statement), [L498v1](../ledger/Yin_L_G0498_v1.md#rectangle)).
- Annular resultant cofactor avoidance and twisted rational-power short multiples: [S22](Yin_S_G0022.md#mechanism-and-duality) ([C147v284](../claims/Yin_C_G0147_v284.md#comparison)) and dyadic cyclic-norm radical bounds [S8](Yin_S_G0008.md#signed-frobenius) ([C917v218](../claims/Yin_C_G0917_v218.md#shrinking)).
- Projected-exponent hypersurface heights and Newton-polytope face-width limits: [S27](Yin_S_G0027.md#route), [S38](Yin_S_G0038.md#route), plus diagnostic/tower subroutes [S10](Yin_S_G0010.md#route) and [S20](Yin_S_G0020.md#route).

## Central Obstruction and Key Open Points

1. **Single-record supply of a third small-measure pencil direction.**
   Every shrinking record supplies two small lines trivially ([C976v2](../claims/Yin_C_G0976_v2.md#records)), whereas purely geometric rotations, cyclotomic power identities and type IV interlacings either collapse to two lines or retain an uncontrolled third factor ([C968v3](../claims/Yin_C_G0968_v3.md#statement), [C979v3](../claims/Yin_C_G0979_v3.md#rotations), [C979v5](../claims/Yin_C_G0979_v5.md#statement)).
   Crossing this barrier requires an operation specific to \(\mathbb Z[X]\) coefficients ([S68](Yin_S_G0068.md#obstruction)).
2. **Dimension-scale bidegree gap and missing low-height partners.**
   Variable-bidegree coordinate matching ([C944v27](../claims/Yin_C_G0944_v27.md#statement), [R2426](../audits/reviews/Yin_R_G2426_v1.md#finding)) reaches partial degrees up to a small fixed fractional power of \(d\) but leaves a gap to unrestricted dense rectangles ([L498v1](../ledger/Yin_L_G0498_v1.md#upper)), while single-exponential and iterated-logarithm partner height lower bounds ([C147v290](../claims/Yin_C_G0147_v290.md#poles), [C944v28](../claims/Yin_C_G0944_v28.md#applications)) have no opposing partner construction on general records.
3. **Two-row prime-power ceiling.**
   On the growing rows in [C948 v5](../claims/Yin_C_G0948_v5.md#statement), [R2418](../audits/reviews/Yin_R_G2418_v1.md#finding) checks the bound \(l^{1+o(1)}\) for full prime power detection.
   For a fixed detected fraction \(\delta>1/2\), the product of primes instead has bound \(l^{1/(2\delta-1)+o(1)}\).
   The separate [two-interval test](../claims/Yin_C_G0901_v634.md#statement) requires short affine relations on both occupied sides under its size and width hypotheses, as checked by [R2419](../audits/reviews/Yin_R_G2419_v1.md#finding).

## Next Discriminating Step and Resumption Conditions

2026-12-30T06:02 UTC.
I resume the [single-record test](Yin_S_G0068.md#next-step) under the [new decision](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
A third line must have small normalized measure through an estimate using integrality, with a noncyclotomic term still present after division by the common polynomial.
By [C990 v14](../claims/Yin_C_G0990_v14.md#limits), abundance in the same interval gives no selection of two such generators among the ternary multiples.
The [test of two rotations](Yin_S_G0068.md#product-order) now requires simultaneous control of crowded dyadic intervals and an unbounded number of occupied scales.
The [periodic trace pencil](Yin_S_G0068.md#trace-pencils) avoids a restriction on the number of exterior roots and turns the upper estimate into a question on the total logarithmic expansion of a cyclic shift with a changed row.
Test the actual distribution of surviving orders under the trace recurrence.
The [negative Fourier samples](../claims/Yin_C_G0992_v6.md#statement) alone leave the sum of the exterior logarithms uncontrolled.
For [products of conjugate roots](Yin_S_G0068.md#surviving-factors), the first tests now concern a common source of torsion factors and a surviving nontorsion root after normalization.
I end the two-output test for real reciprocal Szegő kernels after [C999 v10](../claims/Yin_C_G0999_v10.md#statement).
For monic reciprocal integer inputs of even degree, integrality at every coefficient and the prescribed realizations of the two additional directions at all embeddings imply an absolute gap.
This allows arbitrary field degrees and multiplicities of factors.
The [separate single-output test](Yin_S_G0068.md#kernel-outputs) has a different integrality condition and supplies no third line on its own.

I resume the [construction of partners in S48](Yin_S_G0048.md#selected-poles) at a new threshold.
The new selection and a formula for the correction on a subset of conjugates make it possible to test the origin of the poles separately from the mean size.
At bounded height I now use the [reduction to whole blocks](../claims/Yin_C_G0904_v313.md#statement) for the subset question.
For periodic corrections, [control of both parts of the product](Yin_S_G0068.md#full-grid) would let the trace estimate use a dense multiplier.
Keep the bivariate-parent and dyadic-radical subroutes paused until a mechanism supplies dimension-scale bidegrees on shrinking records or forces residue cancellation on a common multiplier.

On 30 December 2026 UTC I select the signed sum test after the [degree bound at the original poles](Yin_S_G0048.md#residue-sums).
The [determinant on the tensor square](Yin_S_G0068.md#tensor) supplies three normalized entries by cancelling the mixed factors.
The simultaneous control of the remaining factors still needs an upper estimate.
In the [periodic trace construction](Yin_S_G0068.md#partial-primes) the determinant on the actual support absorbs the loss at primes dividing the modulus.
This leaves the denominators at primes dividing the period.
I select the test of a lift with those denominators and the full integral inverse identity.
For the [sum over all poles](Yin_S_G0048.md#residue-sums), an arbitrary squarefree unit denominator of small total measure now forces a large sum of absolute residues if the nontorsion fraction stays bounded below.
The construction must allow for signed cancellation or include enough additional poles.
A low-height partner on the record itself remains to be constructed.

On 30 December 2026 UTC I close the test of adding an integral inverse to a full periodic lift as an independent obstruction to small circle cost.
The [constant coefficient adjustment](Yin_S_G0068.md#one-coefficient) imposes this condition at bounded additional cost over finite extensions of unrestricted degree.
Obtaining the initial lift is still necessary.
For the Fourier estimate I select the [exceptional moduli](Yin_S_G0068.md#moduli) left by the two sampling tests.
For the original poles I select the effect of a common weight across embeddings with different surviving roots.

The [common-weight conclusion](Yin_S_G0048.md#weights) now applies even when the fraction of surviving roots tends to zero.
For an actual mean of individual logarithms, the [small subset estimate](Yin_S_G0048.md#signed-subsets) gives a sharp leading cost for a short numerator.
I select the remaining questions on the occupied parts of a long numerator, including noncentered periodic representations.
I close the centered choice of separate traces and the common scalar at [S68](Yin_S_G0068.md#moduli).

On 30 December 2026 UTC I defer this route with its subroutes.
The [linear dimension estimate](Yin_S_G0048.md#signed-subsets) permits arbitrary exponent gaps.
The [short-period estimates](Yin_S_G0068.md#moduli) now constrain all primes of the integer contraction and isolate a possible loss at shared prime powers.
Neither estimate supplies a small integral partner or a third direction.
The [subsequent exclusion of two nonscalar inputs](Yin_S_G0070.md#decision) leaves this arithmetic question open.
Resume the arithmetic construction for a new way to control an actual integral completion, a joint estimate on both parts of the nonperiodic correction, or a mechanism supplying the required three lines after division.
The earlier conditions for other deferred subroutes remain in force.

## Preserved Sub-Mechanisms and Historical Milestone Anchors

<a id="periodic-lifts"></a>
<a id="fiber-products"></a>
<a id="section-conjugates"></a>
### Periodic quotients, residue fiber products and section embeddings

Short multiples in periodic quotients ([C147v226](../claims/Yin_C_G0147_v226.md#records) to [C147v228](../claims/Yin_C_G0147_v228.md#statement)), two-order conductor roundings ([C147v227](../claims/Yin_C_G0147_v227.md#conductor)), labelled Frobenius prime-power products ([C933v79](../claims/Yin_C_G0933_v79.md#frobenius), [C933v84](../claims/Yin_C_G0933_v84.md#statement)), and single-prime rational power-inequality countermodels ([C910v15](../claims/Yin_C_G0910_v15.md#statement), [VG24-U001](../audits/literature/VG24/Yin_U001.md#vg24-u001)) establish why cofactor avoidance of \(P\) and multi-prime integrality cannot be dropped.

<a id="cyclic-commutator-first-test"></a>
<a id="post-commutator-allocation"></a>
<a id="unrestricted-integer-supply-allocation"></a>
### Transvection-commutator and unrestricted-supply checkpoints

The fixed-transvection-count gap [C885v8](../claims/Yin_C_G0885_v8.md#decision-fixed-transvection-count-gap) and growing-cycle tests [L462v15](../ledger/Yin_L_G0462_v15.md#candidate) closed fixed-count commutator models and returned allocation to unrestricted integer inputs.

<a id="periodic-resultant-interface"></a>
<a id="new-window-closeout-2026-10-13"></a>
<a id="resumed-frontier-2026-10-13"></a>
<a id="pause-handoff-2026-10-13"></a>
### Periodic-point resultant interface and October 2026 checkpoints

For \(A\in GL_d(\mathbb Z)\) without torsion eigenvalues, periodic-orbit counts \(|\det(A^n-I)|=|\operatorname{Res}(P,X^n-1)|\) recover \(m(P)\) asymptotically while allowing \(|\operatorname{Res}(\Phi_Q,X^m-1)|=1\) on short windows; earlier October 13 handoff notes remain indexed through these anchors.

<a id="effective-short-period-coefficient-frontier"></a>
<a id="fixed-denominator-scalar-energy-frontier"></a>
<a id="uniform-varying-seed-phase-frontier"></a>
<a id="unbounded-period-energy-frontier"></a>
<a id="finite-support-phase-frontier"></a>
<a id="fixed-bivariate-template-frontier"></a>
<a id="finite-fourier-budget-frontier"></a>
### Fixed-template and bounded-period exclusions (C842 to C851)

Adopted Claims [C842](../claims/Yin_C_G0842_v1.md#decision-whole-reviewed-2026-10-28), [C844](../claims/Yin_C_G0844_v1.md#decision-whole-reviewed-2026-10-28), [C845](../claims/Yin_C_G0845_v1.md#decision-whole-reviewed-2026-10-28), [C847](../claims/Yin_C_G0847_v1.md#decision-whole-reviewed-2026-10-28), [C848](../claims/Yin_C_G0848_v1.md#decision-whole-reviewed-2026-10-28), [C849](../claims/Yin_C_G0849_v1.md#decision-whole-reviewed-2026-10-28) and [C851](../claims/Yin_C_G0851_v1.md#decision-whole-reviewed-2026-10-28) establish uniform Mahler gaps on supplied fixed-period, fixed-denominator, low-energy seed and fixed-bivariate template classes, leaving automatic coverage of unrestricted degree-growing records as the sole open barrier.

<a id="root-counts"></a>
## From a single record to a third line by controlling two counts

I reopen this route for [S68](Yin_S_G0068.md#two-signs) under the unchanged [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [perturbation theorem](../claims/Yin_C_G0961_v11.md#statement) applies to both real and nonreal traces.
It uses the original [rational three-line gap](../claims/Yin_C_G0345_v1036.md#statement) after checking the common divisor.
The new input to test is a pair of shorter sums obtained from the two ends of the same polynomial.
An estimate on the two exterior counts could force both measures to be small without already having to assume the measure bound for either shorter sum.
I give this test priority over the [positive moment route](Yin_S_G0104.md#denominators), where the single bounded denominator still has to be supplied.
No other deferred branch of S4 is restarted by this choice.
