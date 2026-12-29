---
author: Yin
---

# Conditional independence and height for several strict records

<a id="finding"></a>
## Independent review of the field construction, root actions and height inequalities

At 2026-12-29T09:57 UTC an agent outside the proof development independently reviewed the entire [fixed claim](../../claims/Yin_C_G0970_v3.md#statement) for Yin.
The input before assessment had SHA-256 `79D0F7864AA4782FA73EECB898596F1BDB28586E0DB0E0085FDD298B553922A0`.
The reviewer first examined the statement, proof and necessary mathematical passages in isolation and reported the initial findings before consulting the selected assessments and earlier reviews of the inputs.
No development discussion or author defense was supplied.

The conditional laws, both bounds in (2), monotonicity under deletion and the equality criterion follow as stated.
The degree cutoff depends only on the common measure ceiling, except for the illustrative interval with fixed exponent \(c\), where it may also depend on \(c\).
The result applies to every finite nonempty family of distinct record degrees at least the cutoff and to every normal base satisfying (1), including infinite bases.
Separation of the block sizes from the counts is sufficient for the proposed choice of base.
It plays no further role once (1) holds.

### Earlier fields and the surviving label groups

Beyond a fixed subplastic example, factorization and the endpoint coefficients give a unit minimum and Smyth's bound gives reciprocity.
Compression preserves positive total measure, so first attainment rules out any drop in degree.
The compressed labels are exactly the inverse pairs, and matching would equate the degrees by equality of the stabilizers of matched compressed roots.
Thus the records are pairwise unmatched and each is unmatched to every input of \(F\).
The ceiling \(M_0\) also covers all earlier records by comparison with \(X-2\).

The allowed towers are directed by base change, and rational conjugation preserves the defining classes of fields and steps.
For each target \(F\) lies in its unmatched compositum, each bounded single adjunction has degree below its block size, and the theorem also allows the solvable steps without a degree bound.
Consequently (3) holds simultaneously by restriction.
Fixing the blocks one at a time has successive indices at most \(u_i\), which puts \(B_i\) in \(F_*\) under separation.
Alternatively each restriction group for \(B_j\) over \(F_*\) is normal in the corresponding rational group.
Projection off one coordinate of their subdirect product leaves a kernel normal in that coordinate.
Induction therefore excludes all the forbidden composition factors, whereas a quotient supplying \(P_i\) would have the normal subgroup \(\Delta_i\) and hence the factor \(A_{b_i}\).

With two roots per label the explicit estimate gives \(b_i>d_i/(2C_M\log^{36}(8d_i))\).
The right side increases for \(\log(8d_i)>36\).
Raising the displayed restriction on the largest degree to power \(36\) bounds every \(u_i\) strictly below \(D/(2C_M\log^{36}(8D))\).
For \(0<c<1/36\) the term \(D^c+\log 8\) is \(o(D^{1/36}/\log(8D))\), as required.

### The exact group on actual roots

For each \(i\) the nontrivial restriction group over \(A\) is normal in the rational label group and contains its nonabelian minimal normal subgroup \(\Delta_i\).
A finite Galois subextension of \(K/A\) lies in a finite compositum of solvable Galois extensions of \(A\) and has solvable group.
Thus every \(P_i\) survives over \(K\).
Conjugation preserves \(K\), and the parity fields over the block fields enter \(K\) by abelian base change.
The joint label theorem with ceilings \(M_0,1\) now gives (4) over \(K\) itself.
This use allows unequal degrees in arbitrary ratios and needs no uniform bound on the number of records.

On the group fixing each block the extra sign in either model and the permutation parity are characters.
Their common kernel in the ambient block actions consists of even permutations and, where allowed, even sign changes.
The fields fixed by the character kernels over \(B_i\) enter \(K\), giving the upper inclusion in (5).
For the reverse inclusion lift a single supported three-cycle through (4).
The cube acts by signs, so the fourth power has order three, preserves the cycle and fixes every root outside its three pairs.
The common sign disappears in an oriented block.
In the other model conjugating a double flip by this fourth power moves its chosen label to the successor and fixes its spare label.
Normality over the rational base puts the resulting commutator in \(H\).
Even if the lift of the double flip acts elsewhere, the commutator fixes every other record since the fourth power fixes that entire splitting field.
The available block sizes are at least nine, so all pairs of labels can be reached with a spare.
The resulting double flips remove the even signs of the order-three lift.
The pure cycles generate all independent alternating factors, and restriction is faithful on the compositum.

### Conditioning, absolute moments and equality

For every admitted \(E\), restriction from \(EK/K\) has image \(\operatorname{Gal}(E/(E\cap K))\) on \(E\) and the product (5) on the source fields.
Equal preimage sizes give independent uniform coordinates on each coset after fixing its representative.
A positive power removes both the radical denominator and the root of unity, so the logarithm for a given coordinate depends only on that coordinate and the fixed representative.
Even flips balance each label separately.
In the oriented case transitivity averages the logarithms over a half whose product has degree at most \(2u_i<d_i\) and measure at most \(m(x_i)\), hence is torsion.
This proves centering after any coset representative, including for negative exponents and torsion coordinates.

The monomial powers are units, so all \(z_i\) have trivial finite valuations.
Adding the height formulas for a number and its inverse counts the absolute logarithms with the correct local degrees, leaving the same finite contribution \(f(w)\) after every deletion.
Conditionally on the retained terms and the fiber, the expectation of the full sum is the retained sum because the omitted terms are independent and centered.
Convexity proves monotonicity, also for deletion of every term.

For a fixed fiber the independent copy cancels its constant \(T\) on subtraction at cost at most \(2\mathbb E_0|S|\).
Independence gives invariance of the differences under separate sign changes.
The surviving fourth moment terms have coefficients \(1\) on fourth powers and \(6\) on unordered pairs of squares, giving the stated bound by \(3\|v\|_2^4\).
Hölder with exponents \(3/2,3\) on \(|R|^{2/3}|R|^{4/3}\) gives the claimed first moment bound, with zero handled separately.
Convexity first averages out the centered copy and then bounds \(\mathbb E\|X\|_2\) below by \(2\|(h(z_i))_i\|_2\).
Together with \(2\mathbb E|S|\le4h(y)\) this gives precisely the coefficient \(1/(2\sqrt3)\).

Each fiber has positive weight, so equality with \(h(w)\) requires equality in the absolute-value bound on every fiber.
When \(T\ne0\) the product of the conditional supports realizes all worst opposing signs simultaneously.
Each opposing maximum dominates the expectation of the positive part of \(-\operatorname{sgn}(T)X_i\), equal to \(\mathbb E_0|X_i|/2\) by centering.
When \(T=0\) the sum must vanish identically, and additivity of conditional variances forces every centered coordinate to vanish.
Averaging gives \(\sum_i h(z_i)\le\mathbb E|T|\le2h(w)\), allowing nonunits \(w\).

### Source checks and limits

The selected decisions for the earlier claims and their review bindings cover the cited mathematical passages.
The earlier prefix moments, two-source actions and total-measure bound have the stated comparison scopes.
The two-source comparison concerns separate actions, with additional tests in that source for inversion of the exterior products.
The height convention agrees with Smy08, equations (3)–(5), including the contributions for nonmonic minima.
I checked the recorded [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [Amoroso–Viada estimate](../literature/AV12/Yin_U001.md#av12-u001) at their uses in the reduction and block bound.
In the latter, ambient dimension two and curve dimension one give \(935\cdot2^5=29920\) and exponent \(18\), doubled on squaring.

For attribution, the elementary sign estimate is a nonsharp scalar case of the Khinchin inequality.
I checked the [published abstract and introduction, p. 101, formula (1)](https://matwbn.icm.edu.pl/ksiazki/sm/sm109/sm10917.pdf#page=6) of Latała and Oleszkiewicz, *Studia Mathematica* 109 (1994), 101–104.
Their normed-space estimate specializes to \(\|R\|_2\le\sqrt2\|R\|_1\) for the real sign sum, since the finite Rademacher system has the independent uniform sign law.
The local fourth moment argument proves the needed \(\sqrt3\) comparison without invoking that theorem.

This review checks the direct mathematical interfaces and uses existing evidence for their antecedents.
It does not repeat all earlier proofs, audit the original external proofs or assess completion of the Lehmer task.
The conclusion presupposes the multiplicative representation of \(y\) and supplies no criterion placing an arbitrary smaller-measure candidate in that group.
A label field already contained in the base has no surviving alternating coordinate in (4).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Height and conditional laws](../../claims/Yin_C_G0970_v3.md#statement) | Uniform record threshold, distinct degrees, normal base, radicals of conjugate monomials with torsion twists, nonzero base multiplier and every finite Galois field as specified. |
| [Finding](#finding) | [Earlier fields](../../claims/Yin_C_G0970_v3.md#base) | Normal towers, joint unmatchedness, strict separation, explicit interval and alternative composition-factor condition. |
| [Finding](#finding) | [Exact root actions](../../claims/Yin_C_G0970_v3.md#actions) | Solvable extension, survival, independent label factors, sign kernels, fourth powers and commutators on the full compositum. |
| [Finding](#finding) | [Laws and heights](../../claims/Yin_C_G0970_v3.md#laws) | Uniform restriction, radical powers, centering, finite places, arbitrary deletions, symmetrization and the numerical constant. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0970_v3.md#equality) | Fiberwise sign criterion, simultaneous extrema, zero conditional sum and the resulting sum of heights. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, normalized places, weights under extension and finite contributions. |
| [Finding](#finding) | [Strict decreases](../../claims/Yin_C_G0901_v163.md#rows) | Unit and reciprocity reduction and exclusion of nonsingleton torsion classes. |
| [Finding](#finding) | [Canonical blocks](../../claims/Yin_C_G0345_v270.md#statement) | Uniform threshold, inverse-pair action and alternating factors. |
| [Finding](#finding) | [Normal subgroups](../../claims/Yin_C_G0345_v270.md#partition) | Block size, independent support and uniqueness of the minimal nontrivial normal subgroup. |
| [Finding](#finding) | [Compression and matching](../../claims/Yin_C_G0901_v87.md#small) | Equality of compressed degrees for matches and application to the earlier fields. |
| [Finding](#finding) | [Relative alternating theorem](../../claims/Yin_C_G0901_v87.md#statement) | Intermediate normal bases, unmatched inputs and the allowed tower degrees. |
| [Finding](#finding) | [Tower argument](../../claims/Yin_C_G0901_v87.md#independence) | Base change and preservation of the alternating product in the union of towers. |
| [Finding](#finding) | [Block count](../../claims/Yin_C_G0901_v150.md#statement) | Unrestricted estimate (2) with two roots per label and the common ceiling. |
| [Finding](#finding) | [Explicit constants](../../claims/Yin_C_G0901_v150.md#curve) | Two independent labels in one block, the joint degree bound and the square giving exponent 36. |
| [Finding](#finding) | [Joint theorem hypotheses](../../claims/Yin_C_G0901_v106.md#statement) | Normal external field, unmatched sources, uniform thresholds and the surviving set. |
| [Finding](#finding) | [Joint label identity](../../claims/Yin_C_G0901_v106.md#independence) | Parity extension and identification of the whole restriction image in (3). |
| [Finding](#finding) | [Subdirect products](../../claims/Yin_C_G0901_v106.md#factors) | Inheritance of composition factors by a finite subdirect product from its coordinate images. |
| [Finding](#finding) | [Root alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Even flips or canonical inverse halves for reciprocal torsion-separated units. |
| [Finding](#finding) | [Supported permutations](../../claims/Yin_C_G0345_v274.md#cycles) | Availability of rational double flips and compatibility of the oriented choices. |
| [Finding](#finding) | [Oriented norm](../../claims/Yin_C_G0345_v274.md#fields) | Degree and total measure of each half-product before applying record minimality. |
| [Finding](#finding) | [Relative lifts](../../claims/Yin_C_G0901_v159.md#orbits) | Commutators, fourth powers and correction by even signs with other fields fixed. |
| [Finding](#finding) | [Oriented relations](../../claims/Yin_C_G0901_v84.md#modules) | Common block signs and torsion of every oriented half-product at a strict record. |
| [Finding](#finding) | [Comparison with prefix moments](../../claims/Yin_C_G0901_v159.md#moments) | Earlier conditional means and variance for powers of exterior products ordered by source degree. |
| [Finding](#finding) | [Comparison with two sources](../../claims/Yin_C_G0901_v244.md#block-inversions) | Separate block actions under separation and extra hypotheses for inversion of the actual measures. |
| [Finding](#finding) | [Comparison with total measure](../../claims/Yin_C_G0901_v103.md#statement) | Restriction to active noncoordinate mixtures and multiplication by the output degree. |
