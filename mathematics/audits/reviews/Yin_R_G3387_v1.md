---
author: Yin
---

# Radical corrections to weighted power sums at a strict degree record

## Finding

At 2027-01-01T17:35 UTC I completed an isolated independent review for Sheng Yin of the entire working version of [C1036 v1](../../claims/Yin_C_G1036_v1.md#statement) with SHA-256 `2EAEE7951F10685CD7D6F9432755FB7D38E2C6063DEBA36A430AA80FED150351`.
I found no mathematical gap in either bound in (3), the stated uniformity or the two Frobenius examples.
I had no role in developing the proof.
I formed my initial findings from the candidate and the cited mathematical sections with the assessment histories and selectors withheld.
I then checked the selected decisions, the relevant portions of the input reviews and the cited local source inspections.
I received no proof-development discussion or author defense.
This finding covers the intermediate claim at the specified hash and makes no Task assessment.

### Records and a basis modulo torsion

The Haar probability integral uses natural logarithms.
After removing the zero roots, the centered Jensen correction cancels the negative root logarithms in the logarithm of the absolute constant term.
The logarithmic singularities at boundary zeros are integrable and contribute zero correction, so the sum retains \(\log|c|\) and counts multiplicities.
The absolute height is the total measure of the primitive minimal polynomial divided by its degree.
For a unit, extensions of embeddings repeat each logarithm equally and the mean logarithm of the modulus is zero.
This gives \(h(z^a)=|a|h(z)\) for every integer \(a\), and subadditivity of the positive part of the logarithm gives \(h(zz')\le h(z)+h(z')\) for units.

The constant two and the coefficient bound \(2\binom ji\) at measure at most \(\log 2\) give attainment and exclude shrinking measures in bounded degree.
At a strict decrease below \(\log 2\) the minimizer has degree \(d\), unit content and leading coefficient of modulus one.
Removing a zero root preserves measure, and a proper factorization would have a factor of smaller degree with positive measure at most \(\mu\).
The nonzero constant coefficient has modulus at most \(e^\mu<2\).
After the sign choice the root is an algebraic integer distinct from zero and one, so Smy71 applies eventually with \(e^\mu<\theta_0\), where \(\theta_0^3-\theta_0-1=0\) and \(\theta_0>1\).

For \(x\in\Omega\) and \(D=\mathbb Q(x^j)\) with \(j>0\), all extensions of a given embedding of \(D\) give the same modulus on \(x\).
Thus \(z=\mathrm N_{\mathbb Q(x)/D}x\) satisfies \(\mu=[D:\mathbb Q(z)]m(P_z)\).
If \(D\) were a proper subfield of \(\mathbb Q(x)\), the smaller degree of \(z\) would violate strict decrease even at equality of measures.
Consequently no two distinct conjugates have torsion quotient, so compression preserves \(d\) and the labels are precisely the inverse pairs.
The bound on the number of blocks gives \(b=d/(2u)\to\infty\) uniformly at fixed \(M\), including the single-block case.
The two structural thresholds and \(b\ge9\) depend only on \(M\).

In the sign case a relation modulo torsion would become an exact relation after multiplication of its exponents by the torsion order.
The independence in C345 v274 excludes this for a nonzero vector.
In the oriented case each half product has degree at most \(2u<d\) and height at most \(b h_0\), hence total measure at most \(2ub h_0=\mu\).
Strict decrease forces zero measure and the product is a torsion unit.
Its relation expresses the omitted class with integral coefficients all equal to \(-1\) on the retained part of that block.
The whole-block restriction of C345 v270 kills every relation with a zero in every block, including relations across several blocks.
These facts give a basis over \(\mathbb Z\) in each case.
In (4) the vector is therefore unique and nonzero modulo \(p\) exactly as required by (1).
The remaining factor has torsion \(p\)-th power and hence finite order.
The equations for each \(\beta_i\) and its inverse show that all points are units, even with negative exponents.

### Extraction and simultaneous rotations

For \(\beta^p=x_i\) put \(t=[K_i(\beta):K_i]\).
The norm \(z\) of \(\beta\) to \(K_i\) satisfies \(z^p=x_i^t\), whence \(0<m(P_z)=[\mathbb Q(z):\mathbb Q]t\mu/(dp)\le t\mu/p\).
Minimality through degree \(d\), including degree \(d\) itself, gives \(t=p\) since \(t\le p\).
The faithful action on the \(d\) roots makes \([L:K_i]\) prime to \(p\).
The two towers up to \(L(\beta)\) therefore force degree \(p\) over \(L\) as well.

Every automorphism of \(L\) extends to \(F\) since the transformed minimal polynomial of \(\zeta_q\) divides \(X^q-1\).
Both \(L\) and the cyclotomic field are stable under \(\operatorname{Gal}(F/K_i)\), and restriction to the two fields is injective.
The subgroup fixing \(L\) is central because its first component is trivial and the cyclotomic group is abelian.
If \(\beta\in F\), its orbit under that subgroup consists of all \(p\) roots.
Centrality makes the stabilizer of \(\beta\) over \(K_i\) fix the entire orbit pointwise, hence also the ratio \(\zeta\).
The fixed field gives \(\zeta\in K_i(\beta)\), so its degree over \(K_i\) divides \(p\) and is at most \(p-1\).
This would put \(\zeta\) in \(K_i\), impossible since \(p-1>d\).
Thus no single \(x_i\) is a \(p\)-th power in \(F\), for every allowed \(q\).

The four factors of \(V\) give \(h(V)\le4h(U(a))\), and the extended automorphisms preserve membership in \(F^{\times p}\).
For the two double flips only \(i\) changes sign twice, so \(V=x_i^{4a_i}\).
This gives \(h(U(a))\ge |a_i|h_0\), and if \(p\nmid a_i\), coprimality of \(4a_i\) with \(p\) rules out \(V\in F^{\times p}\).

In the oriented case the supported lifts act as pure permutations on the chosen half and fix every other block pointwise.
With \(a_j=0\) at the omitted label, the quotient by the \(\tau\)-image has exponents \(a_i,-a_i\) at \(i,j\) and its only other possible support is \(r,t\).
Taking the quotient by its \(\sigma\)-image cancels that support and doubles the first two exponents.
Thus \(V=(x_i/x_j)^{2a_i}\).
The even stabilizer of \(i\) is transitive on the other \(b-1\) labels, and the product of those conjugate ratios is \(x_i^b/\theta_B\).
It follows that \((b-1)h(x_i/x_j)\ge b h_0\), giving \(h(U(a))\ge |a_i|h_0/2\).
If \(p\nmid a_i\) and \(V\in F^{\times p}\), Bézout's identity for \(2a_i,p\) puts the ratio and then all its indicated conjugates in \(F^{\times p}\).
The choice of \(q\) supplies a \(p\)-th root of \(\theta_B\) in \(F\), so \(x_i^b\) and hence \(x_i\) would be \(p\)-th powers there since \(b<p\).

Testing every retained coordinate proves (5) for arbitrary products across blocks.
The actual lift \(a_y\) has maximum norm at least \(\rho(a(y))\), so dividing the height bound by \(p\) gives (6).
The splitting field \(H/F\) contains all points and weights and its rotation image is an additive subspace since \(\zeta\in F\).
A nonzero annihilator of a proper image would give a fixed monomial in the \(\beta_i\), whose \(p\)-th power contradicts (5).
This proves full Kummer independence with all weights fixed, including weights of order divisible by \(p\).

### Weighted moments in the local ring

The divided moments belong to \(H\) and are algebraic integers in \(K\), hence lie in \(\mathcal O_H\) even if \(K\) and \(H\) are incomparable.
Applying each rotation globally preserves this integrality.
At a single chosen prime above \(p\), all the factors \(\zeta^{g\cdot a(y)}\) reduce to one.
Thus the rotated inverse points retain their residue classes even if a rotation moves the prime.
The monic discriminant product is a local unit, so different original roots have different reductions.

For each \(g\), roots from opposite sides of the partition defining \(U_g,V_g\) have unit difference.
The linear factors across the partition are pairwise comaximal in \(A[T]\), and multiplying the corresponding inverses gives comaximality of the products.
No differences within one class need be inverted.
Remainder modulo the monic product gives the exact indicator \(e_g\) of degree below \(n\).
The polynomial \(Te_g\) has zero constant coefficient and degree at most \(n\), so the supplied congruences give (7) in \(pA\) for each \(g\).
The coefficients \(C_a\) after grouping are independent of \(g\), because the weights are fixed and the residue partition is unchanged.
Only \(\gamma\) contributes at zero, making \(C_0=w_\gamma\gamma^{-1}\) a unit.

Each \((\zeta^t-1)/\pi\) for \(1\le t<p\) has nonzero reduction \(t\), and \(\Phi_p(1)=p\) gives \(pA=\pi^{p-1}A\) even under further ramification.
Every coordinate difference multiplies a character by \(\zeta^{a_i}-1\), including at wraparound.
After \(|\lambda|\) differences the sum remains in \(pA\).
Division by \(\pi^{|\lambda|}\) in this domain leaves a multiple of \(\pi\) whenever \(|\lambda|<p-1\).
Reduction gives exactly (8), including the constant moment and coordinates with \(a_i=0\).
This argument requires no assertion that \(\pi\) generates the maximal ideal.

### Support, constants and examples

The indicator polynomial at zero has nonzero moment \(\bar C_0\), so the first nonzero monomial moment exists.
Its degree \(D\) is at least \(p-1\) and \(X_i^p=X_i\) on the support forces \(\nu_i\le p-1\) by minimality.
In a putative relation among divisors, multiplying by the complementary monomial of the largest term places that term at \(X^\nu\) and every other term strictly earlier in the same order.
Applying the functional rules out the relation over the residue field.
Thus \(N=\prod_i(\nu_i+1)\ge D+1\) independent rows can be selected.

In a coordinate of maximum exponent \(m\), any slice has rank at most \(N/(m+1)\), including the zero slice.
The same bound holds for the number of selected rows there.
Filling the \(m+1\le p\) smallest centered absolute values to that capacity minimizes the sum under this constraint.
For \(m+1=2l\) their sum is \(l^2\), and for \(m+1=2l+1\) it is \(l(l+1)\).
Both give \(\sum_{a\in S_0}\rho(a)\ge mN/4\).
The degree-two terms in \(N\) contribute at least \(D(D-m)/2\) since \(\sum_i\nu_i^2\le mD\).
As \(m\ge1\), this gives \(mN\ge mD+D(D-m)/2\ge D^2/2\).

Each nonzero support vector requires a distinct extra point, even when some grouped weights cancel.
The zero vector costs zero in the centered sum.
Each original class therefore needs at least \(N-1\ge p-1\) extra points of combined height at least \(h_0D^2/(16p)\) by (6).
The \(d\) classes are disjoint, and any points outside them have nonnegative height.
Summing gives \(d(p-1)\) and \(\mu(p-1)^2/(16p)\), using \(d h_0=\mu\).

The forward powers are distinct by degree preservation and disjoint by height.
Galois invariance and integrality give \(T_j\in\mathbb Z\).
The traces satisfy \(T_{pj}\equiv T_j^p\equiv T_j\) modulo the full ideal by multinomial expansion and integer reduction.
The cost is \(p\mu\) and the extra classes already belong to \(\Gamma\), so their \(p\)-th powers violate (1).
The backward choices are distinct, of height \(h_0/p\), and have nonzero exponent vectors modulo \(p\) even for the omitted labels and inverses.
Injectivity of Frobenius in each residue field gives cancellation there for every \(j\).
Their count \(d<d(p-1)\) excludes (2), pinpointing the loss of information in residue-field reduction.

### Evidence and limits

I accept the recorded Den09 v1 normalization, the centered formula in the Hay59 electronic edition and the Smy08 v2 height and discriminant formulas at the scopes below.
The degree divisor in Smy08 avoids the height issue recorded for Den09.
The Smy71 theorem on printed page 169 supplies only the eventual reciprocity step.
I accept the finite splitting-field, orbit and fixed-field statements in the 2022 Kea Books edition of Mil22 for the indicated characteristic-zero splitting fields, also over intermediate fields.
Lemma 5.9 and Theorem 5.10 give the cyclotomic degree over \(\mathbb Q\) with \(n=p\).
I used the local source inspections and did not re-audit the original source proofs.

The selected decisions for the cited Claim inputs cover the indicated sections.
I used C345 v270 and v274 at their established structural scope and checked the passage from label actions to actions on the actual roots.
The earlier reviews below concern only the specified input interfaces.
This review does not repeat the underlying classification of primitive actions or extend the earlier findings to new inputs.
The phase estimate in C1028 v21 supplies context only.
The hypotheses include the radical condition, root-of-unity weights, the indicated prime and full ideal divisibility.
The degree threshold is independent of the prime, field, exponents, phases and number of points.
The two estimates give no general bound for unrestricted corrections and leave the unrestricted measure question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1036_v1.md#origin) | I checked the phase comparison and the stated use of the original root actions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v1.md#statement) | I checked the normalization, strict degree minimum, prime restrictions, full quantifiers in (1) and (2), and both bounds in (3). |
| [Finding](#finding) | [Conjugate classes](../../claims/Yin_C_G1036_v1.md#basis) | I checked the integral generators, independence, omitted coordinates, units and both directions of (4). |
| [Finding](#finding) | [Cyclotomic extension](../../claims/Yin_C_G1036_v1.md#powers) | I checked the norm obstruction, both degree towers, centrality and the fixed-field argument for all allowed orders. |
| [Finding](#finding) | [Individual exponents](../../claims/Yin_C_G1036_v1.md#coordinates) | I checked (5) and (6) for both kinds of supported actions and for arbitrary integer lifts. |
| [Finding](#finding) | [Rotations and projection](../../claims/Yin_C_G1036_v1.md#rotations) | I checked the full rotation group, transfer between fields, local separation and the degree range giving (7). |
| [Finding](#finding) | [Polynomial moments](../../claims/Yin_C_G1036_v1.md#moments) | I checked the unit at zero, the ideal identity and all mixed differences through total order \(p-2\). |
| [Finding](#finding) | [Support and height](../../claims/Yin_C_G1036_v1.md#support) | I checked the evaluation rank, slice capacity, centered sums, (9) and the two global constants. |
| [Finding](#finding) | [Frobenius examples](../../claims/Yin_C_G1036_v1.md#boundary) | I checked the distinctness, costs, weights, vector conditions and precise divisibility for both examples. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v1.md#limits) | I checked the dependence on the structural and source inputs and the scope of the obstruction. |
| [Finding](#finding) | [C0933 v35 Degree records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), all degree competitors, the shrinking sequence and the power degree descent. |
| [Finding](#finding) | [C0345 v264 Conjugate labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the singleton compression and identification of the two roots at each label. |
| [Finding](#finding) | [C0345 v270 Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded measure and original degree hypotheses for the uniform block count and (1). |
| [Finding](#finding) | [C0345 v270 Canonical partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the size and support of the alternating factors used in lifting the label action. |
| [Finding](#finding) | [C0345 v270 Global relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked independence after one omission per block for relations modulo torsion. |
| [Finding](#finding) | [C0345 v274 Structural alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked applicability to the reciprocal unit, the independent representatives and the least-degree qualification. |
| [Finding](#finding) | [C0345 v274 Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the localized double flips and pure even permutations on either canonical half. |
| [Finding](#finding) | [C0345 v274 Oriented products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height of each half product and the resulting torsion relation. |
| [Finding](#finding) | [C0901 v84 Block representations](../../claims/Yin_C_G0901_v84.md#modules) | I compared the ranks and block-sum kernel with the integral choice of representatives. |
| [Finding](#finding) | [C0147 v315 Root extraction](../../claims/Yin_C_G0147_v315.md#extraction) | I checked (2) with extraction degree \(p\) and equality at the degree minimum. |
| [Finding](#finding) | [C1032 v1 Original root actions](../../claims/Yin_C_G1032_v1.md#blocks) | I checked the common record hypotheses, degree preservation and the two actions on actual roots. |
| [Finding](#finding) | [C1028 v21 Phase comparison](../../claims/Yin_C_G1028_v21.md#phases) | I checked the contextual comparison with general units under the small extra height hypothesis. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and natural logarithm in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor required by the recorded qualification on page 1. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the application of Part I, Section 1.2, pages 3–4, (1.2) after removing zeros at the center, including boundary zeros. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, degree divisor, unit convention and zero-height criterion in the v2 inspection of Sections 1–4. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 product formula at a monic polynomial and a prime avoiding its discriminant. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and exclusions for reciprocity of shrinking monic records. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked Chapters 2–3, pages 31, 37, 42 and 44–46 for separability, finite Galois groups, orbits and fixed fields. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pages 83–84 for a primitive root of prime order over the rationals. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the scope of the record and norm descent finding for C933 v35. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | I checked coverage of class products and the label convention. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | I checked the scope of the alternating factor and rank findings and their stated reliance on the classical action exclusion. |
| [Finding](#finding) | [R0562 v274](Yin_R_G0562_v274.md#finding) | I checked coverage of the lifts, transported orientations and degree descent. |
| [Finding](#finding) | [R0562 v1144](Yin_R_G0562_v1144.md#finding) | I checked the kernel in each alternative for the map from the formal coordinates to the rational span of conjugate classes. |
| [Finding](#finding) | [R2559 v1](Yin_R_G2559_v1.md#finding) | I checked the norm and equality case covered by the extraction finding. |
| [Finding](#finding) | [R3357 v1](Yin_R_G3357_v1.md#finding) | I checked the original root action and oriented product scope for C1032 v1. |
| [Finding](#finding) | [R3360 v1](Yin_R_G3360_v1.md#finding) | I checked the matching record and label hypotheses for C1032 v1. |
