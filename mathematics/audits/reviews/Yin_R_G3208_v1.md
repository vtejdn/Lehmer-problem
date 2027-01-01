---
author: Yin
---

# Partial sums between two hidden intervals in C990 v15

## Finding

At 2027-01-01T07:21 UTC I found no mathematical gap in the full statement and argument of [C990 v15](../../claims/Yin_C_G0990_v15.md#statement) for Sheng Yin.
The working file had SHA-256 `8DF15600CD797A9F8ED190A886486EB328870D3E0B9D829C7A405D20C4BB1DCD`.
I reviewed it as a delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting input decisions, earlier findings and source evidence.
I received no prior verdict or defense of this candidate.

The estimates give the asserted probability for each prescribed family, uniformly in the family and the fixed admissible signing.
They give simultaneous realizability on disjoint pairs within each assertion.
The stronger conclusion at a fixed aggregate uses \(H=m\) and \(\mu\log d\to0\).
This is an intermediate proof review and leaves existence of either shrinking sequence undecided.

### Normalization and the two support estimates

If a polynomial of degree \(d\) has logarithmic measure at most \(\log 2\), the absolute value of its coefficient of \(X^{d-i}\) is at most \(2\binom di\).
These bounds leave a finite set of integer polynomials through each degree bound, including the constant two.
Thus both shrinking sequences require \(d\to\infty\), and failure of a gap for all integer polynomials would give infinitely many strict decreases.
At a strict decrease below \(\log 2\) the leading coefficient has modulus one and removing a zero root would contradict minimality through the preceding degree.
The absolute constant term is therefore a positive integer bounded by \(e^\mu<2\).
Additivity and nonnegativity on integer factors exclude a proper factorization by giving a smaller degree with positive measure at most the minimum.
The Salem minimal polynomial has absolute constant term one by its conjugates.
Consequently every chosen root has degree \(d\) and an inverse in \(\mathbb Z[\alpha]\).
The length conditions allow arbitrarily large multiples at each input since \(\log(16n)/n\) tends to zero for fixed \(d,\mu\).

For the records, the binary specialization of C1018 v1 (9) gives at most \((16n)^d e^{n\mu}\) values, with at most \(n+1\) possible weights.
The sum of squared atom masses is at least the reciprocal of this joint bound, and \(d\log(16n)=o(n\mu)\) absorbs both prefactors.
The size of the difference support has law \(\mathrm{Bin}(n,1/2)\), and given that support the signs are independent and fair.
The estimate \(\cosh(z/2)\le e^{z^2/8}\) at \(z=4\mu^{1/4}\) makes the discarded mass at most \(e^{-2n\sqrt\mu}\).
Its ratio to the collision lower bound tends to zero since \(n\mu\to\infty\).
On some remaining support \(T\) the conditional probability \(A(T)/2^{|T|}\) therefore reaches at least \(\exp(-(1+o(1))n\mu)\).

For Salem inputs, \(\gamma=\beta\) in v11 gives \(\lambda=\mu\), \(\nu=0\) and \(\rho=\mu/L\) with \(L=\log(1/\mu)\).
Condition (2) is exactly the required small error, and irreducibility transfers equal sums to every chosen root.
I checked the simultaneous choice of \(h\) in v11.
In the notation of v11 the prefix intervals overlap for \(\beta\le2\), and \(\beta^p\ge2\) puts the initial tail in their range.
If the proposed error magnitude reaches two, it is below \(2\beta\) at the first crossing.
A mixed block in each \(2b\) steps forces a reversal within \(2b-1\) further steps of the extended suffix.
Subtracting two leaves magnitude below \(2(\beta^{2b}-1)\), so another reversal requires at least \(D\) steps and zero error persists.
Thus the controlled coordinate costs at most \(6n\) in radius and the remaining exponential factor is \(e^{n\nu}\).
The common fiber counts original words, even when the map to controlled words has repetitions.
For distance to that fiber each conditional increment has width at most one by coupling the remaining signs.
The iterated moment bound \(e^{nt^2/8}\) and fiber probability at least \(e^{-a}\) give mean distance at most \(\sqrt{na/2}\).
Negation preserves the law, so on at least half the cube the sum of both distances is at most \(2\sqrt{2na}\).
A zero coefficient then costs one and a changed occupied sign costs two in the comparison with opposite words.
This gives the multiplicity in v11 (4).
For its \(b=\lceil3L\rceil\), the prefix and constant block costs are \(o(n\rho)\), \(D\sim1/\rho\) and \(a=o(n\rho^2)\).
Hence \(E=(2+o(1))n\rho\), and weighting the binomial sum by powers of \(\rho\) costs at most \(n\rho+(E-h)\log(1/\rho)/2\) in the logarithm.
Replacing \(\log(1/\rho)\) by \(L\) here costs \(O(n\rho\log L)=o(n\mu)\), uniformly up to \(E\).
The largest summand therefore gives both bounds at the same \(h\).

Each ordered pair gives one distinct signing on its union, with \(n-h\) even.
The loss from selecting one union after crediting \(hL/2\) is at most \(h(\log(en/h)-L/2)\) for \(h>0\).
This increases through the allowed range since its derivative is positive below \(n\sqrt\mu\).
Its upper endpoint gives \((1+o(1))n\mu\), and at \(h=0\) the loss is zero.
Adding the original \(n\mu\) loss proves (4).
For either support the map from a second signing to its agreement set with \(\sigma\) gives a bijection onto the solutions of (5).
The half-sum gives both zero coordinates and reversing signs on the complement gives the inverse.
Equal and opposite signings give the full and empty sets.
Thus the uniform sample has exactly \(A(T)\) possibilities for every fixed signing.

### Counting disclosed data and completions

The \(2m/H\) candidate layouts partition each period for both allowed \(H\).
Maximization before sampling therefore gives \(w/N\ge |T|/n\), regardless of the positions of the holes.
For (11), the determinant on the power basis is an integer and the \(d\) distinct evaluations diagonalize multiplication.
A nonzero difference has absolute norm at least one, proving uniqueness for \(V<1\).
Otherwise translation and scaling preserve products of difference moduli, counting a complex factor twice.
Each of the \(d\) real coordinates needs at most \(\lceil4V^{1/d}\rceil\le8V^{1/d}\) intervals.
Two points in one cell differ by at most \(1/2\) in each real component and by at most \(\sqrt{2}/2\) at either member of a complex pair.
This contradicts the norm bound for distinct points, including at \(V=1\).

The exterior of \(D\) offers at most \(|T|-w\) free bits, with holes fixed.
Each signed block count has at most \(d+1\) values since the two sign populations sum to at most \(d\).
Shifting a tile to zero keeps all exponents below \(sb\), and each row difference has at most \(sd\) coefficients of absolute value at most one.
The product of radii is \((sd)^d e^{sb\mu}\), so (11) suffices for every one of the \(KH\) totals in (12).
The \(KsH\) counts cost \(o(N)\) bits.
The row totals cost at most \(N(1/8+o(1))\) bits since \(\log_2(16sd)/s\le1/16+o(1)\) and \(2m\mu/\log 2\le1/16\).
Converting the loss in (4) to bits per selected position multiplies its per-position natural logarithm by \(2m/(H\log 2)\).
This gives at most \(1/16+o(1)\) for records and \(1/8+o(1)\) for Salem inputs.
At most \(M2^{N/4}\) partitions lie in the small fibers.
After division by \(A(T)\) the base-two exponent per \(N\) is at most \(-w/N+1/8+1/4\) plus the corresponding signing loss and \(o(1)\).
The bounds \(w/N\ge1/2-o(1)\) and \(w/N\ge1-o(1)\) therefore give \(-1/16+o(1)\) and \(-1/2+o(1)\), respectively.

For realized \(\mathcal D\), the exterior bits are fixed and each block count and tile row total concerns only one tile and row.
These equalities already preserve both global coordinates in (5).
Every tuple of local fillings therefore extends uniquely, giving a uniform product law.
The disclosure at a node fixes all remaining bits except those in its own selected blocks.
Indeed \(t+g=x+qb/2\), and the last selected block ends at \(y\le n\).
The gap lies entirely off \(D\), including for \(q=2\) and either extreme placement of the layout.
Subtracting the known rest of the tile gives each node row sum, hence \(Z_{v,r}+Y_{v,r}\) after scaling.
The bits before \(x\) and from \(y\) onward give the two exterior carries, including \(c_0=c_n=0\) at the endpoints.
The left formula in (14) adds the known off-layout terms and \(S_v\) to \(\alpha^{x-t}c_x\).
The right formula subtracts those on \([t,y)\), including the gap, and all \(Y_{v,r}\) from \(\alpha^{y-t}c_y\).
This gives the claimed translation between \(S_v\) and \(c_t\), and subtraction from the full carry gives the complementary carry.
For \(H=1\) the vector has one coordinate and \(g=(2m-1)d\sim(\log 2)d/(16\mu)\).

### Conditional probabilities and list sizes

Given \(\mathcal D_v\), each of the \(F_v\) node fillings has exactly one extension with the observed exterior.
Fixing the vector determines all child sums by multiplying by \(\alpha^t\) and subtracting from the parent sums.
All child fillings then combine, giving the realized mass \(F_{v_-}F_{v_+}/F_v\).
At a leaf the row difference after removal of its initial monomial has degree below \(d\), so vanishing forces identical occupied bits.
Holes already agree, even in an empty block.
The product telescopes pointwise to \(1/F_{w_0}\) because each nonroot count occurs once in a numerator and each internal count once in a denominator.
This cancellation remains valid for overlapping node observations.

Each tile without a rare split costs at most \((s-1)Hd/8\) bits in the logarithm of its completion count, and any tile costs at most \(sHd\).
On \(F(\mathcal D)\ge2^{N/4}\) the fraction \(f\) with a rare split satisfies \(1/4\le1/8+7f/8\), giving \(f\ge1/7\).
Given the node data, the prescribed list and the \(L_0\) most probable feasible vectors with ties resolved in advance form a fixed list of at most \(2L_0\) vectors.
The enlargement includes every feasible vector if there are fewer than \(L_0\).
Every rare vector has mass at most \(2^{-Hd/8}\), including equality.
Summing these masses gives at most \(2L_0\,2^{-Hd/8}\le 2^{1-Hd/16}\) per node.
The expected fraction of tiles with any rare hit is at most \((s-1)2^{1-Hd/16}\), so reaching \(1/56\) has probability at most \(56(s-1)2^{1-Hd/16}=o(1)\).
This bound is independent of \(K\) and holds for arbitrary dependence of the prescribed rules on the permitted observations.
Outside these two exceptional events at least \((1/7-1/56)K=K/8\) tiles have a rare split outside its enlarged list.
A miss of the added feasible vectors forces at least \(\lfloor2^{Hd/16}\rfloor+1\) feasible values, strictly above the real threshold even at an integral threshold.

### Aggregates, simultaneous choices and limits

In row \(r\) the last possible normalized left exponent is \(-(H-r-1)d-1\) and the first possible right exponent is \(g+rd\).
Each side has at most \(qd/2\) terms per row.
With common observations the two aggregate differences are negatives of each other and belong to \(\mathbb Z[\alpha]\).
For \(R>1\) use the left expression, for \(R<1\) use the right expression, and for \(R=1\) sum absolute coefficients.
This gives \(B/R,BR^g,B\) respectively, since the signing stays fixed.
The contracting bound uses equality of the row totals and applies to differences even if individual left sums are large.
The products of expanding and contracting moduli are \(e^\mu\) and \(e^{-\mu}\), so (11) applies with \(V=B^d e^{-(g+1)\mu}\).

With \(H=m\), condition (10) gives \(\log d=o(m)\) and \(m\to\infty\).
Thus \(q\le s=O(\log d)\) gives \(\log_2(8B)=o(m)\) uniformly.
Including the uniqueness case, there are at most \(2^{o(md)}\) feasible aggregates.
For fixed \(\mathcal D_v\) take the union of the augmented lists for all these aggregates, ranking feasible vectors for each \(z\) under the law given \((\mathcal D_v,S_v=z)\).
Its size is at most \(2^{1+md/32+o(md)}\le2^{1+md/16}\).
Rarity still uses the original mass given \(\mathcal D_v\), so the probability of a rare hit in the union is at most \(2^{1-md/16}\).
The same fraction estimate applies and a miss leaves at least \(\lfloor2^{md/32}\rfloor+1\) vectors at the realized aggregate.
This discloses only the tested node's aggregate.
For \(H=1\) the aggregate determines the vector.
For \(H=m\) and \(\mu\log d\) bounded away from zero, the \(d\log d\) term in (20) need not be \(o(md)\), since the saving \((g+1)\mu\) is only \(O(d)\).

Each witness changes only selected bits at its node and preserves every block count and the total in each row over that node.
The changes in signed count and algebraic sum are both zero.
This preserves \(\mathcal D\) and leaves each carry in another selected tile unchanged because the modification lies entirely on one side of the cut.
One node per tile therefore permits all combinations of the witnessed vectors with any required local aggregates fixed.
For fixed nodes in different tiles, conditioning on \(\mathcal D\) and all bits outside their selected blocks fixes their separate row totals.
The fillings have a uniform product law and each feasible aggregate condition restricts only its own factor.
Adaptive selection guarantees the simultaneous choices and may introduce dependence.
Exterior lists can change under other replacements.
Ignoring some observations preserves the prediction bound and the same witnesses remain available.
The proof of joint realizability uses the feasible sets for the stated disclosures.
A finite union of exceptional events works for one prescribed family per applicable assertion on the same \(T,\sigma,U\), with each test using its own observations.

### Source evidence and scope

I checked the local source inspections at the passages bound below and accept the indicated inputs at that scope.
Den09 v1 supplies normalized Haar integration with natural logarithms.
After removing zeros at the origin, the polynomial is analytic on a neighborhood of the closed unit disk and nonzero at its center.
Hay59 (1.2) adds the interior corrections to the logarithm of the absolute constant term, leaving \(\log |a|\) and the positive logarithms of root moduli with multiplicity.
Boundary zeros are logarithmically integrable and the removed monomial has modulus one on the circle.
This also gives the empty root sum for constants.
Smy08 v2 gives the Salem convention with exactly one expanding conjugate.
The record tail calculation is the fair-bit case of Hoe63 (2.6) and follows directly from the displayed series estimate.
The use through v11 needs only the one-variable exponential moment at each fixed past.
I found no unresolved source premise at these interfaces and did not reinspect the original publications.

I checked the selected decisions and matching review passages after the mathematical check.
The current v11 prefix through the last mathematical line with its newline matches the SHA-256 in R2815.
I could not reproduce the earlier R3108 hash from the current C1018 v1 body before the assessment.
I verified (9) directly using the radii \(2n\max(1,R)^n\) and the integer norm separation above.
The argument for (19) uses the norm idea directly and requires no unique decoding assumption.
My finding covers the present passages and makes no claim of byte identity for C1018 v1.
The earlier sign and prediction arguments supply context for the bijection and the change in observations.
The strategy references and development chronology supply no mathematical premises.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v15.md#origin) | I checked the change from past observations to observations at both ends against L505. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v15.md#statement) | I checked (1)–(10), the order of choices, both shrinking regimes, the sample law, all disclosures and the joint conclusions. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0990_v15.md#support) | I checked strict minima, collisions, both losses in (4) and the bijection for every signing. |
| [Finding](#finding) | [Embedding bounds](../../claims/Yin_C_G0990_v15.md#boxes) | I checked (11) for both ranges of the product, including complex pairs and equality at one. |
| [Finding](#finding) | [Disclosure](../../claims/Yin_C_G0990_v15.md#fibers) | I checked the joint data count, the exponents in (12)–(13) and conditional uniformity by tile and row. |
| [Finding](#finding) | [Bisection](../../claims/Yin_C_G0990_v15.md#splits) | I checked the boundaries in (14), leaf uniqueness, the conditional ratios in (15) and the fraction in (16). |
| [Finding](#finding) | [List avoidance](../../claims/Yin_C_G0990_v15.md#lists) | I checked the conditional enlargement, (17), the fraction of discarded tiles and the strict cardinality threshold. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0990_v15.md#gap) | I checked the common cut, the two expressions for the same difference and the full product of radii in (18)–(20). |
| [Finding](#finding) | [Aggregate disclosure](../../claims/Yin_C_G0990_v15.md#aggregate) | I checked the uniform cost under (10), the union before testing rarity and the count with fixed carry. |
| [Finding](#finding) | [Joint choices](../../claims/Yin_C_G0990_v15.md#choices) | I checked preservation under disjoint changes and the difference between fixed and adaptively selected nodes. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0990_v15.md#limits) | I checked the role of record minimality, fewer observations, the scalar endpoint and the remaining growth regime. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the unrestricted quantifiers for the record implication only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decreases, degree growth, irreducibility and the unit condition. |
| [Finding](#finding) | [C1018 v1 digits](../../claims/Yin_C_G1018_v1.md#statement) | I matched the degree, measure and binary value set for a nonzero algebraic integer. |
| [Finding](#finding) | [C1018 v1 count](../../claims/Yin_C_G1018_v1.md#count) | I checked (9) with digit alphabet of size two and the coordinate count used in (11). |
| [Finding](#finding) | [C1018 v1 gap](../../claims/Yin_C_G1018_v1.md#decoding) | I compared the norm saving across a gap with the direct difference estimate in (19). |
| [Finding](#finding) | [C990 v11 count](../../claims/Yin_C_G0990_v11.md#statement) | I checked (1)–(2) for the real Salem root, arbitrary evaluation root and one common omission count. |
| [Finding](#finding) | [C990 v11 parameters](../../claims/Yin_C_G0990_v11.md#finite) | I checked the finite error terms and the weighted multiplicity in (3)–(4). |
| [Finding](#finding) | [C990 v11 control](../../claims/Yin_C_G0990_v11.md#control) | I checked prefix coverage, reversal spacing and the controlled radius in (5). |
| [Finding](#finding) | [C990 v11 pairs](../../claims/Yin_C_G0990_v11.md#opposite) | I checked the common fiber, the distance bound and the opposite signs giving (6) and (4). |
| [Finding](#finding) | [C990 v11 limit](../../claims/Yin_C_G0990_v11.md#scale) | I checked the loss uniformly in the chosen omission count through (2). |
| [Finding](#finding) | [C933 v89](../../claims/Yin_C_G0933_v89.md#products) | I checked the two color sums for a return and the absence of additive two-torsion. |
| [Finding](#finding) | [L505 signs](../../ledger/Yin_L_G0505_v1.md#test) | I checked the agreement set argument with the additional signed count at one. |
| [Finding](#finding) | [L505 prediction](../../ledger/Yin_L_G0505_v1.md#loss) | I compared the earlier use of the past with the present node observations. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#cells) | I checked the coordinate separation used for the conjugate radii in v11. |
| [Finding](#finding) | [C933 v37](../../claims/Yin_C_G0933_v37.md#sparsity) | I checked (13) for distance to a nonempty fiber of the sign cube. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm and Haar probability convention in §1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, monomial removal and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, §1.2, pages 3–4, (1.2) and the boundary argument. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the degree and conjugate convention in §8 and its consequence for the measure. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked the fair-bit specialization of (2.6) on page 16 and the moment estimate (4.11)–(4.16) on page 22. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the strict minimum argument for C933 v35. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | I checked the return hypothesis for the color identity in C933 v89. |
| [Finding](#finding) | [R3108](Yin_R_G3108_v1.md#finding) | I compared the recorded count and gap checks with the present C1018 v1 arguments. |
| [Finding](#finding) | [R2815](Yin_R_G2815_v1.md#finding) | I checked coverage of the v11 finite count and the two simultaneous asymptotic bounds. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | I checked coverage of conditional increments and the distance estimate in C933 v37. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | I checked coverage of real and complex cell separation in C933 v88. |
