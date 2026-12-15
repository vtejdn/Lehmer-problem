---
author: Yin
---

# Independent review of the corrected ordering test for Salem powers

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:33 UTC I found the full [statement of C934 v11](../../claims/Yin_C_G0934_v11.md#statement) supported, including (1), (2) and the finite assertions.
The upper bound permits choosing both corrections after seeing the entire pair of lists, without any prescribed degree bound.
The degree-ten example rules out universal success at the first multiplier.
Neither this failure nor the density bounds decide the unrestricted Mahler gap.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or proposer defense.
I received the assignment and three working-file digests and verified all three before inspecting their contents.
I read the current rules, contracts and allocation, then the candidate, J216 and the mathematical inputs.
The candidate itself cites R562 v52.
I formed my first findings from the arguments and the assertion-enabled computation before consulting the dependencies' assessment decisions, earlier review conclusions and bindings.
I then compared the applicable source evidence and checked the enumeration again as described below.
No local mathematics erratum file was present.

| Working input on 2026-12-15 UTC | SHA-256 |
| --- | --- |
| C934 v11 before any assessment append | `C68054073B636E1845639CF2CD816D0FBD293DBAE69912E639B2641DA0ED6299` |
| J216 readme.md | `EC07200FBA3C65645AE073235CAAA5E685229E269234C5D2BD7EBDDC8103C451` |
| J216 corrections.py | `2CB6E9C786DB158C918DDB064297D87E4D57A2FC847DF058F2AE44945172E701` |

### Powers, ordering and density

An automorphism sending one neutral representative to \(\lambda\) also sends its inverse to \(\lambda^{-1}\).
No other chosen pair can map off the circle.
Taking absolute values in a torsion relation therefore shows that each exponent vanishes.
This excludes collisions, torsion and endpoints at every positive power, and transitivity gives all \(2k+2\) distinct conjugates of each power.
A trace factorization would lift, so the two irreducible trace lists with different exterior roots are disjoint.
For \(a=2h\), repeated squaring from the odd part gives \(1+v_2(a)\ge2\) digits in C911 (3).
Indeed each new coefficient is its old square plus twice an integral polynomial in the coefficients, which gains a digit on congruent inputs modulo \(2^s\) for \(s\ge1\).
The distinct highest exponents in the trace basis preserve this congruence in both directions.

The geometric sums for every nontrivial character of the squared representatives have vanishing averages.
Folding product Haar probability gives independent uniforms \(x_i\), with the other list determined by \(L(x_i)\).
The locations of the two opposite jumps from a single coordinate are coupled.
The descending prefix just after a trace equals the negative of the ascending count difference strictly below it, by equality of the total counts and cancellation of the two exterior contributions.
Both sides of every jump are tested, including the value at \(-2\) and the limit from below at \(2\).

I checked the reduction of v10 for these comparisons.
Removing the common monic divisor preserves congruence even modulo four and subtracts identical counts.
The odd-part factors are disjoint modulo two, giving weights \(1,1,2,4,\ldots\) in the signed multiplicity relation.
In the triangular quotient basis of v10, an odd coordinate forces an odd exponent of some \((1-X^m)/(1+X^m)\) by divisor inversion.
The least such \(m\) survives at degree \(m\) after subtraction of one and division by two modulo two, including for negative exponents.
Thus all signed lift multiplicities are even.
The interior jump bound is two and the endpoint bound is one with doubled lift multiplicity.
The last nonzero weight equals the sum of all earlier weights, forcing exactly the opposite signs in v10 (2).
Conversely the squared quotients have congruent equal-degree lifts and descend uniquely.
Distinct odd parts have disjoint nodes, so no additional group can cancel an interior jump.

In the first two gaps the raw counts have opposite parity, also for \(k=1\).
One gap must have corrected count identically zero, hence no reduced node.
This argument uses only the original jumps and the arithmetic of the corrections.
For a good configuration the two gap widths in turns \(t=x/2\) have a common strictly positive local lower bound.
The resulting uniform local order cutoff leaves finitely many reduced pairs, whose nodes the given configuration avoids.
Shrinking the neighborhood fixes all comparisons, including failure for all pairs.
Ties, endpoints and rational contacts lie in a countable union of null affine sections on the linearity regions.
Thus the two indicators have null boundaries and their orbit averages converge for each fixed Salem input.
No uniform rate in the input or interchange with the degree limit is used.

Doubling permutes nonzero classes modulo \(2k+1\) up to sign even for composite modulus.
The enlarged intervals about the indicated centers stay disjoint and internal.
One original point per small interval therefore puts one jump of each sign in every enlarged interval.
The probability is \(k!/[5(2k+1)]^k\ge(15e)^{-k}\) since \(k!\ge(k/e)^k\).
This gives the lower bound without corrections.

### Choices made after observing the lists

For each subinterval of \(I\), the two inverse branches of \(L\) give disjoint preimages outside \(I\), each of half the subinterval's length.
Conditioning only on contributing labels and their jump locations leaves independent fair signs.
Conditioning also on the incoming count could destroy this property.
For each of its three possible values separately, an odd count forces the next random sign on every surviving history.
Earlier failures cannot increase the number of surviving sign strings.
Intervening correction jumps are even, so at most \(2^{M-\lfloor M/2\rfloor}\) strings survive per starting value.
The union over those values and the binomial generating function give (3).

For \(a=1,2\), the nonnegative squarefree expansion costs at most \(X\prod_p(1+v_p/p)\), finite since \(v_p=O(1/p)\).
The dyadic interval above \(2^jY\) contributes at most \(2K2^{-j}Y\) to (4), with no orders for \(Y<1\).
This agrees with the second-moment calculation in C147 v23.
Assigning absent, positive or negative to every eligible top order overcounts the possible reduced pairs.
Thus choosing \(\epsilon\) once with \(K_1\epsilon\log3<c_0/2\) absorbs all such choices in (3).

For any larger top order \(m>2\), the jumps at every primitive point have magnitude two.
The total count must switch between opposite odd values there.
Consequently every interval bounded by two such points has even raw count, irrespective of all other groups and signs.
In an open interval of length \(u\) in turns, counting multiples gives error at most one per squarefree divisor, including integer endpoints.
The three possible losses in \(\varphi(m)/(2^{\omega(m)}\sqrt m)\) at \(2,3,5\) multiply to \(1/\sqrt{30}\).
Since \(I\) has length \(1/10\) in turns and \(m\ge\varphi(m)>\epsilon k\), the claimed \(\varphi(m)/20\) supply follows uniformly for large \(k\).

For a positive label difference \(h\), each prime removes two residue classes unless it divides \(h\), when it removes one.
The prime two can give zero choices.
Lifting and multiplying over prime powers gives the displayed pair bound with factor at most \(h/\varphi(h)\).
Counting both orientations costs two, canceled by the cutoff \(m/(2k)\) on positive differences.
The first moment above gives the claimed sum of squares including the diagonal.
Cauchy–Schwarz now gives at least \(k/[400(\epsilon^{-1}+K)]\) occupied bins.
Keeping the occupied bins of the more frequent index parity ensures separation \(1/k\).

These points can be fixed from \(m,k\) alone.
In their intervening intervals each coordinate contributes at most once, so the parity character for any subset \(J\) has expectation \((1-2\sum_{i\in J}p_i)^k\).
The base lies in \([1/5,1]\), and \(kp_i\ge2\) gives the summand bound \(e^{-4\operatorname{card}(J)}\).
The number of intervals grows at least linearly for fixed \(\epsilon\), so the union over at most \(10^5k^2\) orders still costs exponentially little.
No independence between orders is needed.

For \(m>10^5k^2\) the ratio \(\varphi(m)/2^{\omega(m)}\) exceeds \(30k\).
Every outer third, of length \(1/(30k)\) in turns, therefore contains a primitive point for every such order.
A single middle jump with empty outer thirds contradicts parity for all of them at once.
With the partition fixed, the Poisson mass times the conditional multinomial mass factors over the \(3k\) cells and the unused category of probability \(3/5\).
The means are \(2/15\) per cell and \(3k/5\) for the unused count.
This gives independent block events of probability \((2/15)e^{-2/5}\).
Markov's inequality places at least half the mass of the total on the \(2k+1\) integers from zero to \(2k\).
The mass at \(k\) is maximal by the consecutive ratios and hence at least \(1/(4k+2)\).
Conditioning back on \(k\) thus preserves exponential decay.
Enlarging the absolute prefactor covers all bounded \(k\), including cases where order two would meet the large-totient threshold.

### The measure bound and the scope of the inputs

I checked v9 (9) on \(\lambda^h\), every further power of which has full degree.
The corrected lists have equal degrees, congruent coefficients and distinct nontorsion parts.
The two added endpoints put the count between zero and two, including ties and the interval between exterior traces.
Coloring the arrivals and departures gives two weakly interlacing lists.
The strict residues are positive and sum to one, and compactness after separating ties gives nonnegative weights in the cleared identity.
Equal weights on the two inverse coordinates of each arrival give the compression determinant \(T/S\) for the corrected lists in the notation of v9.
The monic endpoint factor and triangular trace lift preserve the integrality test in (5).

For unit rotation parameter the exterior power norm is the largest product of the corresponding diagonal moduli, since the rotation acts unitarily.
Triangularization bounds the expanding eigenvalue product by that norm, including degree zero.
Jensen and logarithmic integrability give \(m(F)\le4h\log\lambda\).
Suppose \(4h\log\lambda<\log(11/4)/12\).
Signed reciprocity follows for the fixed polynomial by Lawton's limit along \((1,L)\), whose least relation has supremum norm \(L\), and Smyth's strict bound with the root one handled separately.
An infinite subsequence with a fixed signed matching lifts reversal to the two variables.
The angle exponents then make \(2+B/H\) real on the circle off its poles when \(H\ne0\).
The quadratic fiber retains \(m(H)\).
At prime eleven the nonzero cleared difference in v1 would have logarithmic measure at least \(\log 11\) and at most \(\log4+12m(F)<\log11\).
In the identity case powering forces zero integral, and divisibility of \(V_0(X^{11})\) by \(V_0(X)^{11}\) forces a constant quotient by the extreme exponents.
A second term in the denominator would contribute a skipped exponent, and the remaining content is a unit by the strict bound.
The alternating samples of the resulting bounded symmetric Laurent polynomial force the two extreme terms alone as in v9.
Thus the two evaluations at \(1,-1\) can differ only by torsion factors, also when \(H=0\).
The distinct exterior roots exclude this, giving (2) with equality allowed.

The first 13,860 bytes of v10 and 18,666 bytes of v1 reproduce the digests in R1944 and R1932.
The current v9 has expanded source notes and its first 15,495 bytes do not reproduce the digest in R1943.
I checked the needed argument directly in the current v9 with SHA-256 `CC73C2AD6FB3149C5D789ECF4091F11EC358800FB69FC0CA20D12F1A8CEA986C` and compared it with R1943 and R1944 at their recorded scopes.
The direct exterior norm calculation avoids transferring a verdict between revisions of C926.
The bibliography now contains BTY14, the attribution previously flagged in those reviews.

I used the source inspections below for their statements and applicability, without re-auditing original proofs.
The character criterion is qualitative, the specialization limit concerns a fixed polynomial even with zeros, and the Mahler measure includes the leading coefficient with no division by degree.
The record designation uses the reported catalogue exhaustion only through degree ten.
Neither that exhaustion nor any estimate of the first successful multiplier enters the density proof.

### Exact computation and limits

I expanded the two trace lifts and recovered both coefficient vectors in C901 v377.
As a check on irreducibility, each trace polynomial modulo two has no linear factor and its remainder modulo \(y^2+y+1\) is respectively \(1\) or \(y\).
In degrees four and five this suffices.
An interior real embedding makes the quadratic discriminant \(y^2-4\) negative, so lifting doubles each degree.
The exact sign changes in J216 exhaust the possible real roots and certify the required Salem signatures.

Homogeneous Horner evaluation has positive denominator throughout.
Each squaring uses an interval strictly on one side of zero and rounds both extrema outwards.
The 56 inverse branches halve the initial width \(1/2\) successively.
The strict final bounds after reduction and folding reject any crossing of a branch endpoint.
The disjoint intervals therefore certify the order of every powered trace.

For the two parities the forbidden gaps are precisely those with even corrected count.
The rational width \(w\) in turns yields \(m\le30/w^2\) directly by the open interval estimate.
The first and last integers tested in a gap exclude both endpoints.
For \(m=2^a n\) the interior labels coprime to \(n\) have top order exactly at odd labels.
At even labels they have smaller binary level, giving the opposite jump.
The endpoint jumps for \(n=1\) are halved and the two endpoint signs differ exactly when \(a=1\).
The node sets are nested by doubling labels, so rejection of an order on a forbidden gap excludes every higher level at that odd part.
For retained nodes the strict comparisons justify sorting by lower endpoints.
The product permits omission of each optional odd part and requires \(n=1\) exactly in the odd case.
The tuple limit is an assertion and never truncates the search.

I ran the following command at the repository root with assertions enabled and observed exit code zero.

~~~text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0216/corrections.py
~~~

| Degree | Maximum bound | Tuples checked | Empty pair works | Nonempty pair required | No solution | Successful reduced pairs |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 54246 | 147698 | 25 | 27 | 12 | 73 |
| 10 | 48846 | 592 | 19 | 21 | 24 | 45 |

I also cross-checked all 128 inputs in memory using J216's initial angle enclosures.
I scaled them by \(2^{57}\), powered and folded the integer intervals, examined each even order separately up to the parity bound without stopping at a failed lower level, and scanned each tuple from trace \(-2\) upwards.
I compared nodes by integer products within each gap.
Both complete multiplier partitions, the table above and the singled-out solutions agreed.
This comparison shares the initial enclosures and does not reproduce the historical development run mentioned in J216.

At \(h=1\) degree eight has only \((1,1,-1)\), giving \(C=y+2,D=y-2\), and degree ten has only the empty pair.
Degree eight fails at \(11\).
Degree ten first needs a nonempty pair at \(12\), uniquely \((1,1,1),(3,1,-1)\), and fails already at \(2\).
Consequently for the degree-ten Salem number \(\lambda_{10}^2\) at \(h=1\), every admissible pair has some \(y\in[-2,2)\) with absolute count difference at least two.
Its lists are exactly the original lists at \(h=2\).
This leaves strict degree records open.
The finite tests use all coefficients and all neutral traces of the specified inputs.
The densities concern each fixed Salem number and give no uniform bound on the first successful multiplier.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v11 statement](../../claims/Yin_C_G0934_v11.md#statement) | Every Salem degree \(2k+2\), both sets, arbitrary congruent corrections, (1), (2) and the finite assertions. |
| [Finding](#finding) | [Folded coordinates](../../claims/Yin_C_G0934_v11.md#law) | Joint folding, endpoints, reversal, generic and actual configurations, local finiteness, null boundaries and natural densities. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0934_v11.md#lower) | Permutation, interval occupancy, absolute rate, \(k=1\) and application of v9 to \(\lambda^h\). |
| [Finding](#finding) | [Fixed corrections](../../claims/Yin_C_G0934_v11.md#fixed) | Single contribution on \(I\), conditional sign law, all starting values and (3). |
| [Finding](#finding) | [Small orders](../../claims/Yin_C_G0934_v11.md#few) | Both moments, (4), all reduced choices and a fixed positive \(\epsilon\). |
| [Finding](#finding) | [Large primitive sets](../../claims/Yin_C_G0934_v11.md#primitive) | Odd counts at every primitive node, separation, the pair estimate, both orientations and uniform constants. |
| [Finding](#finding) | [Bounded range of large orders](../../claims/Yin_C_G0934_v11.md#probability) | Multinomial parity identity, sign of every base in (5), fixed subsets of points and the union through \(10^5k^2\). |
| [Finding](#finding) | [Unbounded range](../../claims/Yin_C_G0934_v11.md#unbounded) | Simultaneous obstruction, block widths, independent Poisson cells, conditioning, exponential rate and bounded degrees. |
| [Finding](#finding) | [Finite comparisons](../../claims/Yin_C_G0934_v11.md#records) | All 128 inputs, counts, uniqueness, failures and the degree-ten square. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0934_v11.md#scope) | Comparison with a single list, all corrections chosen together, first success and the unrestricted alternatives. |
| [Finding](#finding) | [J216 inputs](../../computations/programs/Yin_J_G0216/readme.md#statement) | Both trace polynomials, all exponents, signs, modulus and the full coefficient lifts. |
| [Finding](#finding) | [J216 comparisons](../../computations/programs/Yin_J_G0216/readme.md#method) | Rational isolation, certified itinerary, folding, separation and exterior roots. |
| [Finding](#finding) | [J216 exhaustion](../../computations/programs/Yin_J_G0216/readme.md#enumeration) | Widths in turns, two parities, endpoint weights, forbidden nodes, nested levels, signs and Cartesian product. |
| [Finding](#finding) | [J216 results](../../computations/programs/Yin_J_G0216/readme.md#outcome) | Assertion-enabled reproduction, table and named multipliers at the specified working revision. |
| [Finding](#finding) | [J216 program](../../computations/programs/Yin_J_G0216/corrections.py) | All functions and constants, exact comparisons, bounds, enumeration and actual execution of corrections.py for both degrees through multiplier 64. |
| [Finding](#finding) | [C345 v52 statement](../../claims/Yin_C_G0345_v52.md#statement) | Salem powers of unchanged degree and scope of the earlier single-list comparison. |
| [Finding](#finding) | [Neutral phases](../../claims/Yin_C_G0345_v52.md#powers) | Galois isolation, transitivity at every exponent, geometric sums and folded product probability. |
| [Finding](#finding) | [Power selection](../../claims/Yin_C_G0345_v52.md#decision-power-interlacing-density-reviewed) | Selected proof and review for the preceding power argument only. |
| [Finding](#finding) | [R562 v52](Yin_R_G0562_v52.md#power-interlacing-density) | Independent verification of the full-degree and character arguments, without importing a density for coupled lists. |
| [Finding](#finding) | [Tao10 inspection](../../claims/Yin_C_G0174_v1.md#narrow-contact-source-interface) | Proposition 1 and Exercise 5 of the 2010 notes on qualitative linear equidistribution. |
| [Finding](#finding) | [R434](Yin_R_G0434_v1.md#narrow-contact-whole-independent-finding) | Earlier source comparison for that criterion only, with relationship recorded as unknown. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at \(p=2,a=2h\), with no restriction on the valuation. |
| [Finding](#finding) | [C911 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Identification of the selected coefficient argument. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent review of the first digit and iteration on full lists. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient formulas, signs and gain of one digit with repeated residues allowed. |
| [Finding](#finding) | [Contraction selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected proof and review for coefficient contraction. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent check of the coefficient argument including characteristic two. |
| [Finding](#finding) | [C934 v10 test](../../claims/Yin_C_G0934_v10.md#statement) | Hypotheses, (1), both directions of (2) for modulus four and reduction by common factors. |
| [Finding](#finding) | [Cyclotomic quotient](../../claims/Yin_C_G0934_v10.md#arithmetic) | Monic cancellation, triangular lift, odd parts and the weighted basis. |
| [Finding](#finding) | [Binary precision](../../claims/Yin_C_G0934_v10.md#precision) | Criterion (4) at modulus four including negative powers and the empty quotient. |
| [Finding](#finding) | [Groups of orders](../../claims/Yin_C_G0934_v10.md#orders) | Ramification, multiplicities, forced signs, unique reduced pair and converse. |
| [Finding](#finding) | [Free interval](../../claims/Yin_C_G0934_v10.md#parity) | The two gap parities, order cutoff, error constant and applicability to lists with real entries. |
| [Finding](#finding) | [Power application](../../claims/Yin_C_G0934_v10.md#scope) | Fourth and second powers, full-degree assumption and conditional use of (9). |
| [Finding](#finding) | [Correction selection](../../claims/Yin_C_G0934_v10.md#decision-congruent-cyclotomic-corrections) | Adopted classification, bound and selected evidence at modulus four. |
| [Finding](#finding) | [R1944](Yin_R_G1944_v1.md#finding) | Independent check of those v10 arguments and comparison of the power corollary. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, degree, integrality, irreducibility and product on pp. 3 and 6–7, with the local order-one sign. |
| [Finding](#finding) | [R1753](Yin_R_G1753_v1.md#finding) | Recorded Bell source inspection for finite divisor inversion and totients. |
| [Finding](#finding) | [Bell, pp. 1–3](../../literature/pdf/Bel17--author-2017.pdf#page=2) | Divisor inversion and factorization at the recorded R1753 scope. |
| [Finding](#finding) | [Primitive labels](../../claims/Yin_C_G0901_v541.md#one-conductor) | Earlier inclusion-exclusion estimate in turns, with the exact error checked in v10. |
| [Finding](#finding) | [R562 v1723](Yin_R_G0562_v1723.md#finding) | Earlier independent grid estimate up to an absolute factor. |
| [Finding](#finding) | [C147 v23](../../claims/Yin_C_G0147_v23.md#density) | Comparison with the existing second-moment proof of the linear count in (4). |
| [Finding](#finding) | [R1275](Yin_R_G1275_v1.md#finding) | Independent check of that expansion and dyadic summation only. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, p. 131, pairwise comaximal prime powers in the integers as checked in R1833. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | Source scope for simultaneous residue coordinates only. |
| [Finding](#finding) | [Markov inequality](../../literature/pdf/Tao11--author-preliminary.pdf#page=251) | Preliminary edition, p. 235, Exercise 1.4.36(vi), applied to the nonnegative total of mean \(k\). |
| [Finding](#finding) | [R1866](Yin_R_G1866_v1.md#finding) | Recorded source identification of the probability inequality only. |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G0345_v84.md#regimes) | Earlier equal-bin conditioning, distinct from the present unused category. |
| [Finding](#finding) | [R562 v84](Yin_R_G0562_v84.md#bounded-field-power-density) | Independent review of that equal-bin comparison only. |
| [Finding](#finding) | [C934 v9 powers](../../claims/Yin_C_G0934_v9.md#powers) | All assumptions and full implication (9) with the same corrections at the power \(\lambda^h\). |
| [Finding](#finding) | [Trace comparison](../../claims/Yin_C_G0934_v9.md#trace) | Counts (4)–(6), endpoints, congruence and distinct nontorsion parts. |
| [Finding](#finding) | [Rotation threshold](../../claims/Yin_C_G0934_v9.md#statement) | Normalization, angle, integrality and necessary direction of (1)–(3). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0934_v9.md#plane) | Determinant identity (7), expansion, unitary rotation, exterior bound and integration. |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G0934_v9.md#classification) | Real quotient, prime eleven, alternating samples and preservation of nontorsion factors. |
| [Finding](#finding) | [Inverse construction](../../claims/Yin_C_G0934_v9.md#inverse) | Weak interlacing, perturbation limit, inverse coordinates, determinant and two evaluations. |
| [Finding](#finding) | [Attribution notes](../../claims/Yin_C_G0934_v9.md#origin) | Current scope of the classical comparisons and the observation of all coefficients. |
| [Finding](#finding) | [Rotation selection](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Selected proof of the power implication and scope of subsequent attribution changes. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Earlier independent review of (1)–(9) at its own revision, including source limits. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Orthonormal exterior bases and zeroth power convention, checked directly here for the complex diagonal and unitary product. |
| [Finding](#finding) | [Laurent conventions](../../claims/Yin_C_G0934_v1.md#statement) | Involution, fraction field and Haar probability over all variables. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_G0934_v1.md#scalar) | Logarithmic integrability, real quadratic fibers and (5) with \(p=11,V=H\). |
| [Finding](#finding) | [Rational identity](../../claims/Yin_C_G0934_v1.md#identity) | Zero integral, denominator divisibility, support, content and continuity. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0934_v1.md#reciprocity) | Fixed two-variable specialization and signed pairing under strict smallness. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | The scalar and reversal proof versions and sources only. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent review of those scalar arguments and their source interfaces. |
| [Finding](#finding) | [Haar normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, one-variable root product and circle zeros. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 as reported on p. 12, fixed polynomial and growing least relation, zeros allowed. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, strict threshold for monic irreducibles excluding roots zero and one. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula including zeros on the bounding circle. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, constants and additivity. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the nonnegative parts of the logarithm, through R1932 and R1943. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6, pp. 162–164, content and primitive irreducibility through the scalar reviews. |
| [Finding](#finding) | [Polynomial ring](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 before inverting the variable, through those reviews. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Hun74.pdf#page=280) | V.2, Proposition 2.20 and the integral monic reduction in R1943. |
| [Finding](#finding) | [C901 v377 polynomials](../../claims/Yin_C_G0901_v377.md#statement) | Exact coefficient lists and the two positive exterior roots only. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Salem signatures and scope of the strict degree records under reported exhaustion. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selected evidence identifying the two inputs only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent check of coefficient rows, signatures, irreducibility and catalogue limits. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Earlier input and record comparison through R562 v1494, without a new J194 run. |
| [Finding](#finding) | [Classification](../literature/MRW08/Yin_U001.md#mrw08-u001) | Published range, primitivity convention and Table 1 at degrees eight and ten. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | Reported completeness below 1.3 and sign convention only. |
| [Finding](#finding) | [Source registration](../../literature/references.bib) | Current BTY14 entry for the exterior product comparison. |
| [Finding](#finding) | [Observation scope](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal input degree and the linear rank restriction for comparison only. |
| [Finding](#finding) | [Observation domain](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data, without treating nonlinear ordering as a coefficient reconstruction. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rank comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial question, total measure and limits of the example. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the adopted common objective. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation and scope of the matrix comparison. |
