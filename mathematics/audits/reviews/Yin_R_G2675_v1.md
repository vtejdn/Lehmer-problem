---
author: Yin
---

# Two exceptional degrees for arbitrary small multiples

<a id="finding"></a>
## Independent review of C976 v12

At 2026-12-29T13:51 UTC I found the full statement and proof of [C976 v12](../../claims/Yin_C_G0976_v12.md#statement) valid under the stated sequence hypotheses.
The SHA-256 of the file before assessment was `F16214FCBA145AB1464472A13D8525D8CF06F48D5891FFBD2228E7412CD1AF33`.
Sheng Yin is the record author.
I worked in an isolated Codex context and had no part in developing the proof.
I received the fixed candidate and the review scope without earlier conclusions on the candidate, development discussions or author defenses.
I reported initial findings from the candidate and the necessary mathematical passages before consulting the input Claims' decisions and prior review findings.

### Uniformity and three products

Failure of an absolute bound permits a failure for each proposed integer \(Q\to\infty\) with \(m(F)<1/Q\), since for each such bound the failing representations occur arbitrarily late on some sequence.
The selected records still satisfy \(0<\mu\le m(F)\to0\).
Thus C976 v11 applies to the new sequence, with \(n<N,\ D\ge d/n\) and \(R=aD/(2B)\to\infty\).
This use of the hypotheses permits a different representation at every input.

Only finitely many reduced positive fractions have numerator and denominator below a given bound.
Successive subsequences therefore give fixed ratios or divergent maximum reduced entries for every pair of indices.
Within a class the vector obtained by dividing by the gcd is primitive and uniquely determined by the ratios.
At most two classes would eventually furnish the forbidden partition, even if the two gcds had unbounded ratio.

For three selected classes the exponents \(b r_i/b_j\) are integers summing to \(b\) in each product.
The disjoint degree-\(bD\) divisors of the products contribute separately with coefficients \(p,q,-p-q\), proving (3) also for negative exponents and \(p+q=0\).
The number of monomials of total degree at most \(2b\) in two variables exceeds \(2b^2+1\) by \(3b\).
Homogenizing with the third product gives the requisite dependence already on the target line.
The support can be fixed without fixing the coefficients.
A support on one affine line would yield a Laurent relation in one nonconstant function by (3), so \(s\ge3\).

### The small set of places and the weighted intersection

Once the support is fixed, the number of conjugations needed is fixed.
C976 v11 (2) applies with base field \(E\) and allows the identity among the representatives.
The rational homogenization \(G_0\) has the same order in every conjugate presentation, including at infinity.
For rows from different classes with reduced weight ratio \(A/B'\), their local multiplicities at a common point are \((hB',hA)\) for some positive integer \(h\).
Thus there are at most \(D/\max(A,B')=o(D)\) such points for this pair.
There are only boundedly many pairs, and within one class the orders of each selected product agree in the two presentations.
This proves the common support estimate for the quotients, with no bound on the individual multiplicities.

If both degrees in (5) were \(o(D)\) on a subsequence, taking positive and negative parts of the two divisors would give order differences of total absolute value \(o(D)\) for all three products, by disjointness and the Lipschitz bound.
For class \(C_l\) the positive part of the difference of the two product divisors consists exactly of points leaving the class.
At these points the order is \(b\operatorname{ord}G_0/(b_l t_{C_l})\).
Since \(b_l t_{C_l}=Q_{C_l}\) in C976 v11 (7), dividing the lost degree by \(bD\) gives exactly \(1-v_{C_l}^{\mathsf T}Xv_{C_l}\).
The three disjoint blocks would force \(W\ge3-o(1)\), incompatible with \(W\le2+O_N(1/R)\).
This proves pairwise separation without requiring either particular quotient in (5) to have large degree for every pair.

### Separate cancellation of the determinant terms

Conjugating (4) verifies the asserted kernel vector.
The degree bound \(2bD\) on every \(u_i,v_i\) gives bounded normalized degrees for each fixed exponent vector.
Countability permits simultaneous subsequential limits.
The product inequality gives the subgroup \(\Lambda\), and the power identity makes it saturated.
Clearing denominators then gives the claimed injection into a rational vector space, where a lexicographic order is translation invariant.
Distinct weights have a strictly positive limiting normalized quotient degree.
Only finitely many exponent differences can occur among the terms of all minors, so the positive lower bounds apply simultaneously on a tail.

For a minimally dependent list of terms, size two gives proportional functions even when two labels coincide in value.
For \(t\ge3\), scaling by the nonzero relation coefficients gives a zero sum with every proper sublist independent over \(\mathbb C\).
The genus-zero Brownawell–Masser bound applies with \(S=Z\cup\{0,\infty\}\).
I also checked the omitted-column argument for this general list.
Each omission gives a basis of the same space, hence the Euler Wronskians differ by nonzero constants and are nonzero by elimination to distinct Laurent orders and the Vandermonde determinant.
The Euler derivative preserves or raises order at zero and infinity.
At each point of \(Z\), omitting a column of minimum order costs at most \(0+1+\cdots+(t-2)\) in derivative losses, and elsewhere regular units incur no further loss.
The divisor sum therefore bounds \(-\sum_p\min_l\operatorname{ord}_p g_l\) by \(\binom{t-1}{2}|Z|\).
Summing \(\operatorname{ord}_p g_j-\min_l\operatorname{ord}_p g_l\) bounds the pole degree of every \(g_i/g_j\) by the same quantity.

As \(t\le s!\), each such minimal dependence lies within one weight on the common tail.
Eliminating a nonzero coefficient at each step decomposes any constant relation into these minimal relations on its own labels.
Thus a vanishing determinant has vanishing signed sum at each weight, including when there are proper vanishing subsums.

### Ranks and the contradiction

Separation in (5) makes the homomorphisms distinct by testing the two coordinate vectors.
The signs for all ordered column pairs use at most \(3^{s^2}\) colors on row pairs.
The second coloring has at most \((s+1)^{2^s}\) possibilities since every column subset has rank between zero and \(s\).
Choosing the second Ramsey threshold for \(s^2\) rows first and then the first threshold fixes \(M\) solely in terms of \(s\).
The second homogeneous set can vary with the input since cancellation already holds for every minor.
The common weak order is consistent on all ordered row pairs with \(i<j\).
Two independent differences within one tie would span a finite-index subgroup of \(\mathbb Z^2\), forcing the entire difference homomorphism to vanish by torsion-freeness.
Thus each tie lies in an affine line.

For each tie a row basis extends to \(s\) rows, so homogeneity gives its full rank on every assigned block of \(s\) rows.
There are enough rows since there are at most \(s\) ties.
In the combined minor, swaps inside a tie preserve weight and every inversion of two different ties admits a strictly increasing swap.
Sorting leaves precisely the assignments preserving the blocks, whose signed sum is the product of the selected nonzero minors in block order.
Separate cancellation proves the combined minor nonzero.
The reverse rank inequality is subadditivity, so the column spaces form a direct sum.
Restricting the kernel equation to one tie now gives a zero sum in every retained row.
A singleton has a nonzero term, and a larger tie gives distinct powers along a primitive integral direction.
The resulting nonzero Laurent polynomial cannot vanish on a conjugate of the nonconstant function in (3).
This proves (1).

### Towers and limits of the review

At the first stage \(b\) with fewer than \(N\) directions, the preceding stage gives \(D_{b-1}\le2B/a\).
Without a crossing the same bound holds for the entire tower, including the empty tower.
After the crossing, the steps ending with at least three directions have degree product at most \(N\) by telescoping.
At each step preserving one or two directions every selected fiber is totally ramified, so the product of those degrees divides the order \(a\) along a path from any root of \(P\).
Thus failure of (2) requires the two strict drops to two and one after the crossing, so \(n_b\ge3\) and \(aD_b>2B\) eventually.
Taking \(L=Q^{1/(N-1)}\) in C976 v11 (10)–(12) gives three weights with both successive ratios strictly above \(Q\).
Even the two nonconsecutive weights have ratio above \(Q\), whereas any pair from the same class in (1) has larger-to-smaller ratio at most \(Q\).
This proves (2) uniformly in the tower without the local multiplicity hypothesis of C976 v11 (9).

C976 v9 gives the comparison with three omissions on this tail.
In the example of C976 v10 with \(a=1\), the reduced pair after two stages is \(P,z^{d/2}\).
The next denominator \(z^{dv/2}+P^v\) is nonzero at zero and at the roots of \(P\), so the numerator adds only monomial padding and \(B=1\).
The degrees \(2,d/2,v\) with \(v\ge d\) leave an unbounded product after any one omission.
This conclusion assumes the shrinking sequence exists.
The proof gives neither a numerical \(Q\) nor a way to force a tower violating the estimate.

I checked the selected input decisions and the corresponding finding scopes.
For C976 v9–v11 and C345 v1000 the texts before assessment with one final LF match the recorded review digests.
I checked the direct mathematical interfaces without repeating the full proofs of earlier Claims.
For Brownawell–Masser I accept the retained inspection of the original hypotheses and the coefficient in Brownawell's polynomial statement A, since the article transcription omits the corollary display.
I verified the two uses of Ramsey's Theorem B against printed page 267 of the Maryland scan.
I found the source evidence adequate for these uses and did not re-audit the original literature proofs.
This finding covers the intermediate Claim alone and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v12 statement](../../claims/Yin_C_G0976_v12.md#statement) | All hypotheses and uniform tails, absolute integer \(Q\), (1)–(2), tower deduction and conditional sharpness. |
| [Finding](#finding) | [Three products](../../claims/Yin_C_G0976_v12.md#groups) | Diagonal choice, ratios, primitive vectors, disjoint supports, degree identity (3), dimension and fixed support in (4). |
| [Finding](#finding) | [Conjugate ratios](../../claims/Yin_C_G0976_v12.md#ratios) | Choice over \(E\), common places including infinity, both degrees in (5), lost multiplicities and three blocks. |
| [Finding](#finding) | [Determinant terms](../../claims/Yin_C_G0976_v12.md#cancellation) | Kernel, subsequential limits, ordered quotient, minimal dependences, height and simultaneous cancellation for all minors. |
| [Finding](#finding) | [Rank argument](../../claims/Yin_C_G0976_v12.md#rank) | Both finite choices, ties, ranks, determinant signs, (6), direct sum, Laurent contradiction and limitations. |
| [Finding](#finding) | [C976 v11 setup](../../claims/Yin_C_G0976_v11.md#setup) | Strict records, arbitrary multiples, degree growth, \(a,B\), rows, homogenization, \(N\) and (1). |
| [Finding](#finding) | [Conjugate maps](../../claims/Yin_C_G0976_v11.md#pair) | Divergence of \(R\) and (2) over \(E\) for any fixed number of representatives including the original. |
| [Finding](#finding) | [Weighted intersection](../../claims/Yin_C_G0976_v11.md#overlap) | Pair hypotheses, normalization and (5)–(7) for three disjoint classes. |
| [Finding](#finding) | [Tower steps](../../claims/Yin_C_G0976_v11.md#steps) | First crossing, endpoints, two strict drops, (10)–(12) and the absence of a local multiplicity restriction. |
| [Finding](#finding) | [C976 v9 comparison](../../claims/Yin_C_G0976_v9.md#statement) | Three omitted degrees under the hypotheses available on the shrinking tail. |
| [Finding](#finding) | [Tower conventions](../../claims/Yin_C_G0976_v9.md#directions) | Coprime homogeneous pairs, pullbacks and counting directions. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0976_v9.md#few) | Telescoping and the product of local degrees along a path. |
| [Finding](#finding) | [C976 v10 example](../../claims/Yin_C_G0976_v10.md#example) | Reduced pairs, \(a=1,\ v\ge d\), measure and the two unbounded degrees. |
| [Finding](#finding) | [C147 v158 Wronskian](../../claims/Yin_C_G0147_v158.md#implicit) | Extension of the omitted-column calculation to the common exceptional set of the determinant terms. |
| [Finding](#finding) | [C345 v1000 elimination](../../claims/Yin_C_G0345_v1000.md#constants) | Decomposition of a constant relation into minimal ones on its labels. |
| [Finding](#finding) | [Brownawell–Masser](../literature/BM86/Yin_U001.md#minimal-relation) | Corollary I in genus zero, minimal dependence, projective height and the coefficient with both endpoints included. |
| [Finding](#finding) | [BM86 edition](../literature/BM86/readme.md#edition) | The missing display in the transcription and the author's polynomial statement A on printed page 5. |
| [Finding](#finding) | [Ramsey](../literature/Ram30/readme.md#edition) | Theorem B, printed page 267, for pairs and \(s\)-element subsets with prescribed finite color counts and target sizes. |
| [Finding](#finding) | [R2674](Yin_R_G2674_v1.md#finding) | Coverage of C976 v11 for arbitrary small multiples, separated maps, weighted intersections and the two drops. |
| [Finding](#finding) | [R2660](Yin_R_G2660_v1.md#finding) | Earlier comparison, tower conventions and ramification. |
| [Finding](#finding) | [R2673](Yin_R_G2673_v1.md#finding) | Scope of the monomial padding example. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Omitted-column calculation and primary evidence for the genus-zero coefficient. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | Support elimination including repeated values. |
