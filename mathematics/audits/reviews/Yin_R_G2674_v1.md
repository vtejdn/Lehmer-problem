---
author: Yin
---

# Weighted intersections in towers of arbitrary small multiples

<a id="finding"></a>
## Independent review of C976 v11

At 2026-12-29T13:43 UTC I found the full statement and argument of [C976 v11](../../claims/Yin_C_G0976_v11.md#setup) valid under the stated sequence hypotheses.
The SHA-256 of the file before assessment was `FF869654517B4BEA195000CEE3BE80746D2A6808192EEEBBACC896B42FAB3D8E`.
Sheng Yin is the record author.
I worked in a separate Codex context outside proof development.
I received the fixed candidate and review instructions without prior verdicts on the candidate, development discussions or author defenses.
I reported initial findings from the candidate and the necessary mathematical passages before consulting the earlier assessments, reviews and source records.

### Two bounds for pencils of small measure

Coefficient finiteness forces \(d\to\infty\), and the strict record condition excludes reducibility and a zero root.
The endpoint bounds give a unit, Smyth's strict threshold gives reciprocity, and a collision of positive powers would give a norm of smaller degree and positive measure at most \(\mu\).
Both endpoint coefficients of \(F\) after removing the initial monomial have modulus one, since either larger modulus would cost at least \(\log 2\).
Consequently \(F\) is primitive with all nonzero roots units.
Additivity and Voutier's Corollary 2 for a root of \(P\) give \(1\le a\le B< m(F)\log^3(3d)/2\).

The reduced homogeneous pair has no base point, so each fiber has degree \(D\) and distinct fibers are disjoint, including at infinity.
This gives the order formula and \(d\le nD\).
The homogenization of \(F\) to the specified degree is rational even when its degree exceeds \(\deg F\).
For \(n\ge N\), the strict bound \(m(F)<cN\) forces the exceptional forms.
Ordinary coprimality removes the common Laurent shift, and a nonzero nontorsion parameter would preclude an integral multiple or cost at least \(d\log 2\).
In either remaining form \(F\in k[z^v]\), so rotations of the roots of \(P\) occur with multiplicity at least \(a\).
Distinct powers make the rotation divisor squarefree with measure \(v\mu\), giving \(aD\le 2av\le2B\) whenever the form is known.

Now let \(n\ge3\) and fix \(M\) before taking the tail.
For a pencil over \(K\) with \([K:E]\le M\), a finite ratio of relative degree at least \(N\) has at least this degree over a number field in \(K\) containing the chosen basis.
The row height is at most \(m(F)\) by the root height formula, with constants and infinity costing zero.
All conjugate lines over that number field have the same height, so \(m(F)<c\) suffices for the relative classification.
Otherwise three ratios give joint degree at most \(M(N-1)^3\) over \(E\), allowing an infinite ratio with no extension.
Dehomogenization is injective at fixed homogeneous degree, and normalization by the first nonzero coefficient gives integral coefficients by the unit property.
The three distinct lines give a relation of full support and have no common nonconstant factor.
Every embedding preserves divisibility of their product into the rational \(F\), and the normalized complement leaves only a sign.
The three measures and the measure of the complement are nonnegative by the root formula after removing initial monomials.
Thus the maximum over embeddings of the sum of the three measures is at most \(m(F)\), uniformly even when the fields vary.
The zero case of the fixed relative degree gap contradicts a row meeting \(P\).

### Separation of conjugates and the field of a line

When \(n\ge3\) and \(aD>2B\), we have \(n<N\), so \(D\ge d/n\) gives \(R=aD/(2B)\to\infty\).
Successive applications of the two-generator calculation yield \(k(T)\) for any finite compositum, with outer degree \(e\) over the first map field and \(\deg T=D/e\).
The conjugate product still gives \(F\), and ramification loss at most \(2e-2\) gives at least \(2+e(n-2)\) directions after pullback.
Thus \(e\ge N\) implies \(e\ge R\).
Equal indices \(D\) give symmetry of the pair degrees.
A spanning set over the middle field still spans after adjoining the first, so the endpoint degree of two successive pairs of degree less than \(N\) is less than \(N^2<R\).
This gives transitivity, and the same bound at a first crossing gives degree less than \(N\) for the full compositum of any class.

The action on classes is transitive, so a bounded class count along a subsequence would bound the stabilizer index.
A generator of the class compositum changes by a fractional linear map under its stabilizer, fixing the pencil and hence its unique reduced echelon basis.
Use a finite normal closure over \(K\) containing the conjugate coefficients and that basis.
Its automorphisms extend to \(k\) by successive adjunction of roots, with surjectivity since they permute each finite set of conjugates.
For a primitive generator of this closure the polynomial of its orbit under the stabilizer has coefficients in the fixed field.
Its degree is the stabilizer order, and all those distinct images must be roots of the minimal polynomial over the fixed field.
The tower law therefore gives the asserted index as the fixed field degree over \(K\).
This would define the new pencil over an extension of \(E\) of bounded degree with at least three directions and \(D/e>2B/a\).
The contradiction proves (2) for every fixed \(M\) and fixed requested number of representatives, including the original map.

A finite nonzero nontorsion root has degree at least two by the unit condition and at most \(nD\) by rationality and the distinct root count.
Voutier's bound applied with its own degree and its full multiplicity in \(F\) gives (4), with
\[
  H^2/R\le m(F)^3\log^9(3nD)/(4aD)=o(1).
\]
Two rows supported on zero, infinity and torsion would define the pencil over \(E\).
After removing at most one such row with its full multiplicity, the product descends up to scalar and has at least two disjoint fibers with total weight \(r\le nH\).
For any pencil line \(A\), cancellation cannot make \(M_0/A^r\) constant and only decreases the degree in \(S\).
A bounded field for the line would fix the quotient after scaling and put it in every conjugate map field over that field with degree at most \(r\).
Extending the base from the field generated by the quotient to \(k(S)\) would give pair degree at most \(r<R\), contradicting (2).
This excludes even the removed row, giving \(q_i\le H\) for all rows.

### Intersections and orbit weights

At each common point put \(w=\sqrt{m_i m'_l}\).
The equality of the two orders in \(G_0\) gives \(m_i=\alpha w\) and \(m'_l=w/\alpha\) for \(\alpha=\sqrt{q_l/q_i}\).
Summing over a cell gives \(X_{il}\le\min(\alpha,1/\alpha)\), and summing the common orders along rows and columns gives the two margins of \(B_{il}\).
In particular \(X\sqrt q=\sqrt q\), whence \(1\le W\le n^2\).
Consequently \(T\gg_N R\) and eventually \(0\le p<R\).

For \(h=T X_{il}\), summing the allowed counts of \(t\) over \(0\le s<h/\alpha\) gives at most \(h^2/2+\alpha h+h/\alpha+1\le h^2/2+2T+1\) conditions.
The integral of the decreasing linear bound supplies the quadratic term and its initial value covers the left endpoint.
Every surviving local monomial pulls back with order at least \(hw\), including in charts at infinity.
Summing once over all points gives \(TDW>2pD\), so the pulled-back section vanishes.
A nonzero original form would then give a polynomial relation in the second map of degree at most \(p\) over the first map field, since the first map is transcendental over \(k\).
This violates (2), so the imposed conditions have trivial kernel.
The dimension \((p+1)^2=\lfloor TW/2\rfloor^2\) now gives \(W(W-2)\le 4W/T+4n^2(2T+1)/T^2\), proving (5).
The margins give the first identity in (7), and the matrices \(v_Cv_C^{\mathsf T}\) have norm one and disjoint supports for disjoint groups, proving the second bound.

A component contains whole \(E\)-orbits with their original multiplicities, so its product is defined up to scalar over \(E\).
Two components of weights \(r,s\) give a nonconstant quotient of equal-degree products, with degree in \(S\) at most \(rs\le n^2H^2<R\), contradicting (2) as before.
A shortest path from a row missing \(P\) to one meeting it has length at most \(n-1\).
Every edge has a witness outside \(P\), since all rows before the last miss \(P\) and its roots are closed under conjugation.
Points fixed over \(E\) cannot witness an edge between distinct rows.
The orders at conjugate witnesses agree, so the ratio of weights in either direction is at most \(L\) under the local hypothesis.
Starting from weight at most \(a\) gives (8) even with several orbits of roots of \(P\).

### The two drops and concentration

The initial count is at least \(d\), so the first crossing \(b\), when present, occurs after the identity.
Without a crossing, (1) covers the entire tower, including the empty tower.
Otherwise \(D_{b-1}\le2B/a\) and \(D_b\ge d/n_b>2B/a\) eventually.
For \(n_b\ge3\), \(\deg G_b/\deg G_h\) is the degree product after \(b\), and (8) gives (9) since \(\deg G_h\ge1\).

After \(b\) the steps ending with at least three directions telescope to a product at most \(N\).
At a step preserving one or two directions each fiber over a selected direction has a unique point of local degree equal to the full step degree.
These degrees occur as separate factors in the local order product along any fixed path from \(P\), so their product is at most \(a\).
If at most one strict drop to two or fewer directions remained, omitting any such drop and \(b\) would give at most \(2NB\), contrary to (10).
Hence \(n_b\ge3\) and the two drops end at two and one, respectively.
Omitting the larger drop degree and \(b\) gives (11), also when some intervening products are empty.
The single weight \(Zg\) at \(j\) pulls back to weights \(m=VZgr\le a\) and \(m'=VZg(e_j-r)\) at \(i\), allowing a permutation of the two paths.
Thus \(e_j/r\ge VZge_j/a>4NL^{N-1}\).
Also \(Ue_i m/(Na)>4Ugr L^{N-1}\), and \(q_*\le Ue_i m\) while \(q^*\ge Ue_i m'/N\).
These give (12) along with a third weight at most \(a\) from \(P\).

There are at most \(N-1\) consecutive ratios in either interval of (12), even with the auxiliary endpoint \(a\).
Replacing that endpoint by the largest actual weight at most \(a\) preserves the first gap, giving three nonempty groups separated by ratios greater than \(L\).
For a group \(C\), the lower columns together have weight at most \(nQ_C/L\).
In a higher column the common point has \(m_i=(q_l/q_i)m'_l>L\) and \(q_l>a\) excludes a root of \(P\).
A point fixed over \(E\) belongs to its original indexed row in the conjugate representation and cannot occur across groups.
Thus the higher columns cost at most \(\delta_L Q_C\), with no such loss in the top group.
Using \((1-n/L)_+^2\ge 1-2n/L\) in (7) and (5) gives \(2(1-n/L-\delta_L)_+^2\le 1+O_N(1/L+1/R)\).
Taking square roots gives (13) with \(1/R=2B/(aD)\), uniformly for the indicated real \(L>1\).
If \(\Delta_2/B\to\infty\), one may take \(L=(\Delta_2/(16N^2B))^{1/(N-1)}\) eventually.
The resulting lower bound controls the fraction of a row's degree carried by these points and allows their number to be small relative to \(D\).

### Evidence and limits

For the padding of C976 v10, \(B=a\) and \(\Delta_2\le a(N-1)\) exclude (10).
For arbitrary multiples the field and interpolation arguments use the new multiplicity estimates checked above.
The concentration estimate leaves open the unconditional bound \(\Delta_2=O_N(B)\) for unrestricted additional roots.

I checked the cited project passages against their selected decisions and applicable finding scopes.
The condition on C978 v7 in [R2671](Yin_R_G2671_v1.md#finding) is met by the [selected extraction](../../claims/Yin_C_G0978_v7.md#decision-increase) and [R2670](Yin_R_G2670_v1.md#finding).
Both pre-assessment texts of C978 v7 and v8 with a single final LF match the reviewed digests.
I found the source evidence adequate for the stated uses, accepting the retained statements and editions without a new audit of the original literature proofs.
I checked the direct interfaces without re-auditing the full proofs of the input Claims.
This review covers the intermediate result only and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v11 setup](../../claims/Yin_C_G0976_v11.md#setup) | Sequence hypotheses, tails, uniformity, coefficients, roots, orders, directions and (1). |
| [Finding](#finding) | [Bounded fields](../../claims/Yin_C_G0976_v11.md#fields) | Every fixed relative degree bound, high orbit, triple normalization, all embeddings and the gap. |
| [Finding](#finding) | [Pair separation](../../claims/Yin_C_G0976_v11.md#pair) | Quantifiers of (2), refinement, (3), equivalence classes, first crossing and stabilizer descent. |
| [Finding](#finding) | [Individual lines](../../claims/Yin_C_G0976_v11.md#one) | Both degree bounds, (4), removal, quotient, cancellation and uniform divergence. |
| [Finding](#finding) | [Weighted intersections](../../claims/Yin_C_G0976_v11.md#overlap) | All local orders, (5)–(7), constraint count, degree and dimension bounds, margins and blocks. |
| [Finding](#finding) | [Orbit graph](../../claims/Yin_C_G0976_v11.md#orbits) | Descent of components, connectedness, additional roots, shortest paths and (8). |
| [Finding](#finding) | [Tower steps](../../claims/Yin_C_G0976_v11.md#steps) | First crossing, empty cases, (9)–(12), two drops, paths and three separated weights. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0976_v11.md#concentration) | Two cuts, both crossing sums, fixed points, positive parts, uniform error, (13) and its limits. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), all integer competitors, degree growth and norm descent. |
| [Finding](#finding) | [C901 v163 rows](../../claims/Yin_C_G0901_v163.md#rows) | Monic irreducible reciprocal units and distinct positive powers on the tail. |
| [Finding](#finding) | [C972 v7 heights](../../claims/Yin_C_G0972_v7.md#inputs) | Primitive integer polynomial, sum over all roots with multiplicity and unit normalization. |
| [Finding](#finding) | [C975 v2 root formula](../../claims/Yin_C_G0975_v2.md#height) | Absolute line height, finite places, actual degree, constants and infinity. |
| [Finding](#finding) | [C976 v7 classification](../../claims/Yin_C_G0976_v7.md#statement) | Absolute constants, independent coprime basis and both Laurent forms in one variable. |
| [Finding](#finding) | [Relative classification](../../claims/Yin_C_G0976_v7.md#relative) | Orbit of a line over a number field and the common height threshold. |
| [Finding](#finding) | [C976 v8 costs](../../claims/Yin_C_G0976_v8.md#statement) | Assumptions on the record, admissibility, target changes, classification and lower bounds. |
| [Finding](#finding) | [Ordinary reduction](../../claims/Yin_C_G0976_v8.md#reduction) | Laurent shifts, signed exponents, rotation polynomial and its measure. |
| [Finding](#finding) | [Nontorsion parameter](../../claims/Yin_C_G0976_v8.md#rational) | No rational power or extra cost at least \(d\log 2\). |
| [Finding](#finding) | [C976 v9 comparison](../../claims/Yin_C_G0976_v9.md#statement) | Previous three omissions for arbitrary integral multiples and the integer threshold. |
| [Finding](#finding) | [Homogeneous conventions](../../claims/Yin_C_G0976_v9.md#directions) | Reduced pairs, pullbacks, projective directions and rotation divisor with multiplicity. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0976_v9.md#few) | Jacobian count including infinity, telescoping and product of totally ramified degrees. |
| [Finding](#finding) | [C976 v10 comparison](../../claims/Yin_C_G0976_v10.md#statement) | Two omissions for monomial and cyclotomic padding with arbitrary allowed exponent. |
| [Finding](#finding) | [Field argument](../../claims/Yin_C_G0976_v10.md#fields) | Comparison of the high relative degree case and the normalized triple in the padded setting. |
| [Finding](#finding) | [One-line argument](../../claims/Yin_C_G0976_v10.md#one) | Comparison of full removal and the quotient with a general pencil line. |
| [Finding](#finding) | [C977 v1 parameter](../../claims/Yin_C_G0977_v1.md#parameter) | Degree formula and rational generator for two nonconstant maps of possibly different degrees. |
| [Finding](#finding) | [Simple intersections](../../claims/Yin_C_G0977_v1.md#overlap) | Comparison with the bidegree interpolation and dimension argument for simple roots. |
| [Finding](#finding) | [C977 v2 refinement](../../claims/Yin_C_G0977_v2.md#common) | Comparison of successive field adjunctions and the first crossing only. |
| [Finding](#finding) | [C978 v8 gap](../../claims/Yin_C_G0978_v8.md#statement) | Joint relative degree, integral normalization, full relation, gcd, maximum and zero case. |
| [Finding](#finding) | [Zero cost](../../claims/Yin_C_G0978_v8.md#scope) | Reversal and the torsion conclusion for nonzero roots. |
| [Finding](#finding) | [C944 v15 embeddings](../../claims/Yin_C_G0944_v15.md#valuation) | Successive adjunction by transported minimal polynomials in characteristic zero. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, logarithmic convention, probability measure and root product. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Author preprint v1, §1, Corollary 2 on p. 4 for each individual degree at least two. |
| [Finding](#finding) | [Mil22 descent](../literature/Mil22/readme.md#finite-splitting-field) | Kea Books edition, Propositions 2.7, 2.24, 3.2, Theorem 3.10 and Remark 3.14 over any characteristic zero field. |
| [Finding](#finding) | [Mil22 generator](../literature/Mil22/readme.md#simple-extension) | Theorem 5.1 on p. 78 for a finite separable extension. |
| [Finding](#finding) | [Mil22 parameter](../literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 on pp. 153–154 for attribution of the field calculation. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the plastic number for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, absolute height of an algebraic number and Kronecker's criterion for an irreducible polynomial. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary zeros after removal of monomials. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | Coverage of the three-line gap and its dependence on the extraction. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | Adoption of the extraction at the revision required by R2671. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | Independent coverage of the extraction and the revision checked in R2671. |
