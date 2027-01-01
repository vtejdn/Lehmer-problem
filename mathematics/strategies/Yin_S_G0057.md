---
author: Yin
---

# Small polynomials related by rotations over number fields

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a small multiple of one shrinking input can have a short relation among its rotations. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | The [three-line gap](../claims/Yin_C_G0978_v8.md#statement) covers bounded relative degree over the field of roots of unity. The [test for a third line from one record](Yin_S_G0068.md#route) has been examined and paused pending an arithmetic construction. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Successive scales in an integral three-term relation](Yin_S_G0054.md#weights) | Absorbed on 2026-12-30 UTC together with the unrestricted rational three-line Mahler-gap theorem C345v1024 to v1036 and the cyclotomic/interlacing supply exclusions C968v1 to v3. |
| predecessor | [Odd orders in the difference of two powers](Yin_S_G0055.md#pause) | Absorbed on 2026-12-30 UTC together with the square-discarded odd-order root criterion and leading-difference loss bounds for power differences in C967v1 to v4. |

<a id="rotations"></a>
## Using rotations to obtain the missing relation

2026-12-30 UTC: Reparented under [S4](Yin_S_G0004.md#route) and consolidated with [S54](Yin_S_G0054.md#scales) ([C345v1036](../claims/Yin_C_G0345_v1036.md#statement), [C968v1](../claims/Yin_C_G0968_v1.md#powers) to [C968v3](../claims/Yin_C_G0968_v3.md#statement)) and [S55](Yin_S_G0055.md#odd) ([C967v1](../claims/Yin_C_G0967_v1.md#bound) to [C967v4](../claims/Yin_C_G0967_v4.md#statement)); genuine \(\mathbb Z[X]\)-specific candidate mechanisms to generate a third small-measure pencil line from a single shrinking record are staged in [S68](Yin_S_G0068.md#route).

On 29 December 2026 UTC I chose this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
One can obtain several small polynomials from a single input by replacing the variable with a root of unity times the variable.
The difficulty is to make the resulting polynomials linearly dependent with a small number of terms.
This depends on the exponents present in the input or in a multiple of small measure.
The [rational relation in S54](../claims/Yin_C_G0345_v1036.md#statement) does not by itself control a relation with nonreal coefficients.

In the case of two occupied classes the [large order estimate](../claims/Yin_C_G0345_v903.md#statement) leaves bounded orders.
The [five rotation test](../claims/Yin_C_G0345_v910.md#statement) and related bounds focus attention on orders three and four.
At order four compare the squares of the two opposite sums with the product of the other two.
At order three use the relation directly over the field of cube roots of unity.
The [integral Euler expansion](../claims/Yin_C_G0345_v1027.md#euler) is a difficulty even for this one field.
I will test an alternative using the indices of a logarithm that have no earlier occupied divisor.
I assigned a test of short rational presentations over varying fields using traces and the first coefficient at which embeddings differ.

The first decision is whether the argument gives one bound for all coefficient fields of bounded degree.
The next is whether a small multiple supported on the required classes can actually be produced on a shrinking sequence.
I will check this against the [cost of reducing the support](../claims/Yin_C_G0345_v356.md#statement).
If these tests only impose support restrictions and do not supply a multiple, a further application must explain what forces a relation on the original input.

<a id="fibers"></a>
## Complete inverse images over changing fields

The [three-line gap over fields of bounded degree](../claims/Yin_C_G0972_v7.md#statement) resolves the first test.
For the [two remaining orders](../claims/Yin_C_G0972_v8.md#rotations), all nonzero nontorsion roots in a sufficiently small input must occur in complete orbits.
For sufficiently small strict records this excludes cyclotomic padding into these supports.
The [cost of any padding](../claims/Yin_C_G0972_v8.md#cost) is exact when the product of the modulus with the input measure is sufficiently small.
Effective order two includes every late record at modulus two.

To increase the number of directions, take all conjugates of one line in a pencil over the field of the two generators.
All their root height sums agree.
The [field dependence](../claims/Yin_C_G0972_v7.md#scope) obstructs a direct use of three lines when their coefficients generate fields of unbounded degree.
The [rational height approximation](../claims/Yin_C_G0345_v995.md#statement) treats a moving rational map and a target of small absolute height that is an algebraic unit.
The [arbitrary integral source test](../claims/Yin_C_G0345_v991.md#statement) has different conditions on the generators.
I assigned the finite place calculation for torsion targets, the loss from all but a small number of the closest conjugates at each place for general targets and the removal of the integral normalizations.

I will test a positive lower bound for the sum of the root heights of a fiber when the field of the map has bounded degree, the target has large relative degree and its absolute height is small.
Signed powers and their root of unity multiples already show a necessary exception.
A further test is whether the absolute height condition can be dispensed with after a change of target coordinate.
Even a classification for complete fibers would need a way to control the rest of the fiber when only one small factor is given.

<a id="many"></a>
## Many directions over any field

On 29 December 2026 UTC I completed the two tests with complete inverse images.
For targets of small average height the [approximation by complete fibers](../claims/Yin_C_G0975_v5.md#statement) recovers the joint height and a short presentation even when the targets are unrelated and the field degree grows.
It uses [projective distances at every place](../claims/Yin_C_G0975_v1.md#statement) and [a short Taylor presentation](../claims/Yin_C_G0975_v3.md#statement).
For torsion targets the [finite calculation](../claims/Yin_C_G0975_v2.md#integer) also gives the exact content over the integers.

Without a target height assumption, the [absolute bound for many lines](../claims/Yin_C_G0976_v7.md#statement) leaves just the pencils spanned up to a common Laurent unit by
\[
                       1+\xi X^{2b},\qquad X^b .
\]
There is no restriction on the dimension or field degree.
Here \(\xi\) may have small positive height.
Independent changes of coordinates at each complex embedding in the [alternating determinant estimate](../claims/Yin_C_G0976_v3.md#invariant) make it possible to use the [mixed factor criterion](../claims/Yin_C_G0904_v292.md#statement).
The proof needs many **distinct** directions.
For a span over a field of bounded degree in one variable the [three-line form](../claims/Yin_C_G0976_v2.md#statement) already applies to any three directions of small total positive cost.
In this form \(\xi\) is zero or a root of unity.

The [complement inequality](../claims/Yin_C_G0976_v7.md#relative) charges the other factors and leaves one small preimage possible.
Also [two directions suffice on every hypothetical shrinking record](../claims/Yin_C_G0976_v2.md#records).
I asked a research delegate to check whether a partition of the roots of a strict record among a fixed number of directions in a single pencil can survive a permutation moving only a few roots.
This tests the intermediate range of three or more but boundedly many directions when the field of the pencil grows.
I will also test which towers of complete inverse images can arise from one shrinking polynomial, allowing arbitrary algebraic coefficients and arbitrary cyclotomic padding.

<a id="cyclotomic"></a>
## Complete products and three lines over a cyclotomic field

On 29 December 2026 UTC I found [the exact cost of completion](../claims/Yin_C_G0976_v8.md#statement) for powers and for the maps \(z^{-b}+\xi z^b\).
For a reciprocal record of degree \(d\) and logarithmic measure \(\mu\), the latter cost is \(b l\mu\) when the parameter has order \(l\).
For a nontorsion parameter it is at least \(d\log2\), and the admissible set can be empty.
The [bound on a tower](../claims/Yin_C_G0976_v9.md#statement) gives an absolute limit on the number of stages of degree at least two on shrinking records with arbitrary cyclotomic padding.
[Two of the degrees](../claims/Yin_C_G0976_v9.md#examples) can still grow arbitrarily.

For the unpadded record the [partition calculation](../claims/Yin_C_G0977_v1.md#statement) leaves single roots, inverse pairs and a bounded number of unions of canonical sets.
In all three cases [the rows have equal degrees](../claims/Yin_C_G0977_v1.md#degrees).
For a nontrivial partition the [space spanned by the conjugate rows](../claims/Yin_C_G0977_v2.md#count) must grow in dimension.
The [additional field constraint](../claims/Yin_C_G0977_v2.md#reflection) for a minimizing partition uses a lower bound on the number of roots on the circle.

I will test the [three-line proof](../claims/Yin_C_G0972_v7.md#rank) over growing cyclotomic fields with a uniform small measure at each embedding.
Rows of a partition have this measure bound since the conjugate rows again partition the roots of the same polynomial.
Their coefficient fields need not be cyclotomic.
The test would apply when those fields are cyclotomic or contained in cyclotomic fields, and to relations obtained by rotating a polynomial of small measure through rational multiples of a full turn.
I asked one delegate to control cyclotomic coefficients whose conjugates can grow like the negative logarithm of another coefficient and a second to handle rational reduction with variable coefficients.
I will check whether the logarithms still yield a finite set of generators and the required analytic functions at later discrepancies.
A successful extension would still need a mechanism forcing three such directions on a general record.

<a id="relative"></a>
## Growing conductors and bounded relative degree

On 29 December 2026 UTC I continued this strategy for Sheng Yin.
The [gap for a triple](../claims/Yin_C_G0978_v8.md#statement) now applies over the field of all roots of unity and extensions of any fixed relative degree, for normalized integral inputs and the maximum of the sums of measures over embeddings.
The threshold can depend on that degree.
The [linear example with units](../claims/Yin_C_G0978_v8.md#scope) rules out dropping the degree restriction altogether.

The two assigned steps yielded the [cyclotomic coefficient bound](../claims/Yin_C_G0978_v1.md#statement) and [rational reduction](../claims/Yin_C_G0978_v3.md#statement).
I extended them by [trace recovery](../claims/Yin_C_G0978_v2.md#construction) and [taking a relative norm](../claims/Yin_C_G0978_v4.md#relative).
For the analytic estimates the [three first discrepancies](../claims/Yin_C_G0978_v5.md#control) give one controlling integer even at embeddings where an individual discrepancy is very small.
The first extraction needs [a second logarithm](../claims/Yin_C_G0978_v6.md#second) to restore integrality after division by the first scalar.
For [the later extractions](../claims/Yin_C_G0978_v7.md#minima) I used three choices of center and averaged the logarithm of the resulting bound.
This leaves the [rank contradiction](../claims/Yin_C_G0978_v8.md#increase) independent of any growth of the group used to represent coefficients.

I assigned two applications while testing the gap.
For [three rotations with independent factors](../claims/Yin_C_G0979_v3.md#rotations), the minimum additional cost on a shrinking record is eventually six times its measure for polynomial factors or three times if both zeros and poles are charged and division is allowed.
Here the added factors are normalized and their joint degree over the field of roots of unity stays bounded.
For common padding there is also a result independent of the three-line gap.
[Reduction to a subgroup of bounded index](../claims/Yin_C_G0979_v1.md#statement) works for every modulus at a fixed number of occupied classes.
By [grouping terms in a determinant](../claims/Yin_C_G0979_v2.md#minor), a bounded rank of rotations of a small integer polynomial therefore [bounds the number of rotations](../claims/Yin_C_G0979_v2.md#statement) in proportion to the order of the stabilizer of its nonzero nontorsion roots counted with multiplicity.

For a shrinking record to a power with arbitrary cyclotomic and monomial padding, [at most two exceptional degrees](../claims/Yin_C_G0976_v10.md#statement) suffice when bounding the product of the other degrees in a tower.
Whenever at least three directions remain at a composite of degree above two, [every line of the pencil](../claims/Yin_C_G0976_v10.md#one) must have growing degree even over the field of roots of unity.
The key is to descend the common refinement of the conjugate pencils using just one rational function.
For an unpadded record this rules out every nontrivial partition in a pencil containing a line of bounded relative degree.

I assigned a test of the first case where the [component count](../claims/Yin_C_G0979_v2.md#rank) might lose strength, at rank three.
I also asked for a version of the weighted intersection argument from the earlier working draft (subsequently fixed in [C976v11](../claims/Yin_C_G0976_v11.md#overlap)) that allows extra nontorsion factors.
For the original padding its proposed concentration criterion would have an impossible premise by the new tower bound.
For general multiples the question is how much repeated mass must lie on extra nontorsion roots if three degrees are large.
I will test the supply of directions from the actual roots using the restriction on every line of a pencil.
The estimates still allow shrinking records with no such pencil.

<a id="weights"></a>
## Can the restrictions produce a relation on a single input?

On 29 December 2026 UTC I tested arbitrary additional factors in a tower, first differences under rotations and partitions on the canonical sets of roots.
The [weighted intersection bound](../claims/Yin_C_G0976_v11.md#overlap) works for all shrinking integral multiples \(F\) of a shrinking strict record \(P\).
The [concentration estimate](../claims/Yin_C_G0976_v11.md#concentration) by itself lets a small number of extra roots absorb large multiplicities.
The delegate who found this obstacle compared three groups of multiplicities with unrelated ratios.
The quotients of [their conjugate products](../claims/Yin_C_G0976_v12.md#ratios) have few distinct zeros and poles, yet at least one must have large degree.
Separating the terms of a determinant [by their orders of growth](../claims/Yin_C_G0976_v12.md#rank) excludes this case.
The [product of the remaining degrees](../claims/Yin_C_G0976_v12.md#statement) after two omissions is therefore at most an absolute multiple of \(m(F)/m(P)\).
The conditional example requiring both omissions already uses only a monomial as the extra factor.

On a single unpadded record, [evaluation on one canonical set](../claims/Yin_C_G0977_v3.md#evaluation) turns linear combinations of cell differences into a test for collinearity of three individual factors.
[An affine labeling](../claims/Yin_C_G0977_v4.md#statement) preserving lines would be impossible over fields of size at least three, and [cosets over the binary field](../claims/Yin_C_G0977_v4.md#characters) meeting the dual coverage and symmetry hypotheses would need many separate components.
The [finite group tests](../claims/Yin_C_G0977_v5.md#partition) also apply to cells which are not cosets.
They use a first moment, Fourier inversion of a weight on one line and projections for symplectic groups.
For the incidence question the delegate suggested passing to rank at most three and testing each line by counting the directions in two cells.
I checked the [point degree estimate of Kroeker and Lund](../audits/literature/KL26/readme.md#degree) and used the [ternary labeling](../claims/Yin_C_G0977_v6.md#code) to exclude the remaining configuration with all lines of size three.
If the group is transitive on unordered pairs, the [resulting test](../claims/Yin_C_G0977_v6.md#statement) now forbids even one coordinate difference in a local space.
For instance this conflicts with the [binary symplectic conclusion](../claims/Yin_C_G0977_v5.md#binary) under its hypotheses.
It still permits large rank with no such difference.

At rank three the [rotation obstruction](../claims/Yin_C_G0979_v4.md#axes) reduces to two coprime moduli with the support confined to two classes in the indicated union.
The [phase estimate](../claims/Yin_C_G0979_v4.md#energy) couples the first two changes in the projections.
It excludes a [third axis under the scale conditions](../claims/Yin_C_G0979_v4.md#third) and gives [three initial models](../claims/Yin_C_G0979_v4.md#statement) on the two axes.
The [early change estimate](../claims/Yin_C_G0979_v5.md#statement) allows common factors and signed multiplicities.
Even the [bound on all the first independent indices together](../claims/Yin_C_G0979_v5.md#pivots) does not exclude small indices and a late change from a model.

I am pausing this strategy.
Each conclusion about a tower, a nontrivial partition or a low-rank relation still requires one to exist for the given input.
No such structure follows from the present tests.
I asked for a separate strategy comparison of constructions with growing numbers of choices, including the possibility of producing small positive measures directly.
