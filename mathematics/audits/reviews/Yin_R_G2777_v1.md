---
author: Yin
---

# Independent review of the bounds for alternating paths with mixed block lengths

<a id="finding"></a>
## Both bounds hold uniformly over the stated paths

At 2026-12-29T22:48 UTC an isolated agent for Yin reviewed the complete statement and argument of [C989 v4](../../claims/Yin_C_G0989_v4.md#statement) before assessment, at SHA-256 `47ACB27FF2E413B4FB0978AC393136B10B31CAFB060EFBD08E37487AF0542596`.
The reviewer took no part in development and reported initial findings from v4 before reading the dependencies, their assessments or earlier reviews.
The subsequent check included the [v3 decision](../../claims/Yin_C_G0989_v3.md#decision-joins), the [v2 decision](../../claims/Yin_C_G0989_v2.md#decision-endpoints) and the applicable source units.
The mathematical texts of v3 and v2 through their final proof lines match the respective revisions identified in [R2774](Yin_R_G2774_v1.md#finding) and [R2772](Yin_R_G2772_v1.md#finding).

### The determinant of a part

The paths retain the endpoint diagonals and all choices of signs in v3.
In v2 the internal edge product gives the positive second term in the continuant recurrence, and restoring the last diagonal gives \(u_m+u_{m-2}=tu_{m-1}\).
The diagonal cofactors are \(u_{m-1}+h_j u_{m-2}\) at the respective ends, and the upper right and lower left entries of the inverse have numerators \(1,(-1)^{m-1}\), also for \(m=2\).
Substitution gives the zero-free block lift \((1+z^2)(1-z^{2m})/(1-z^2)\) in the disk and the inverse entries in v3 (5).
On \(|z|\le R<1\), one has \(|zp_m|\le R^m(1+R^2)/(1-R^4)\) and \(r_m-z=-z^mp_m\).
These bounds give the stated row error because each row of \(B\) has at most one nonzero entry, of modulus one.

The selected rows of each full block can reach only columns in the part, since the free ends have zero joining rows.
Replacing the flank rows removes their only possible couplings outside the part.
For adjacent ends the numerator has absolute leading coefficient \(2\) in degrees \(4\) and \(3\), and \(3\) in degree \(2\), giving the cost \(v\).
In every other case the retained flank block is the identity.
Its Schur complement subtracts from the full-block matrix the endpoint columns of the unjoined resolvent multiplied by the respective diagonal additions \(bg_h,cg_k\).
Each sign is the product of the opposite joining entries, unchanged on reflection.
The rectangular determinant identity in v3 (6) permits these diagonal terms, and expansion in the two distinct endpoint positions gives (4), including \(Q_{LR}=1\) for \(l=2\).

With \(j>0\) flank factors the powers of \(z\) in the cleared expression lie between \(2j\) and \(2l+2s-j\).
Thus \(D\) is monic with constant term one, and its reversal acts on \(Q_e\) by replacing \(z\) by \(1/z\) at fixed \(t\).
For one flank the difference contains the nonzero factor \(h(z-z^{-1})Q_L/t\).
For two flanks the product difference gives (5), where \(bh+ck=0\) is necessary in degree \(l\).
The traces after endpoint deletion then give the even coefficient \(bh(a_1-a_l)\) in degree \(l-1\), which cannot equal \(bchk=\pm1\).
If every irreducible factor were reciprocal up to sign, \(D\) would be reciprocal up to sign and the two unit end coefficients would force the positive sign.
Hence a monic irreducible factor meets Smyth's theorem, with neither zero nor one as a root.
Multiplicativity gives \(m(D)\ge u\).
For every numerator here the constant term is one, so the total logarithmic measure is precisely the sum over its interior roots, which the denominator leaves unchanged.

### Uniform local counting

For a fixed list the number of rows in each group is bounded.
In the expansion of its maximal minors, every term using an error row has total absolute contribution \(O(R^{l_i})\) across column sets, since the injective column assignments are a subset of all assignments in the product of row sums.
The error-free rows have just one possible full set of columns.
Factoring the zero at \(w\) gives the exponent \(e_{p_i}L\), including order zero, while the error gives \(-l_i\log R\).
Dropping column disjointness after taking absolute values bounds the full determinant by the product of the group estimates and the remaining row sums.
The logarithms of their constant factors sum to \(O(r)\).
There are \(2r\) rows, even when two occurrences use opposite ends of one flank.

Jensen's formula for \(F(0)=1\) bounds the number of zeros inside \(R_0\) by \(C_5r/\log(R/R_0)\), including multiplicities.
The removed factors have unit boundary modulus and modulus \(|\xi|/R_0\) at zero, so the maximum modulus principle gives \(\log|H|\le C_5r\) inside and \(\log|H(0)|\ge0\).
Zeros on the \(R_0\) circle do not affect the interior mean equality for \(C_5r-\log|H|\).
Integrating circular means gives disk means, so disk inclusion and the area ratio four bound the value at \(w\) by a fixed multiple of \(r\).
Each removed factor has modulus at least \(|z-\xi|/(2R_0)\).
The circle mean of \(\log|z-\xi|\) is \(\log\max(e^{-L},|w-\xi|)\), so each factor costs at most \(L+O(1)\) for zeros within \(\eta\) and \(O_\eta(1)\) otherwise, even for zeros on the averaging circle.
The entire \(\eta\) disk lies inside \(R_0\), and (3) identifies its zeros with those of \(P\).
This proves (7) uniformly in all lengths and signs.

### Transfer and quantifiers

For (2), a single chosen interior root for each pattern gives a positive exclusion threshold \(-\log(|w|+\eta)\).
With no nearby zero of \(P\), letting \(L\) grow on each finite path leaves \(\lambda\sum_i l_i\) on the left of (7).
Adjacent joins have distinct retained ends even at length two.
For a fixed sequence of \(j\) intervening blocks the residue classes modulo \(j+2\) give disjoint occurrences within each class.
Taking the minimum threshold and summing the bounds over finitely many signs and classes gives the asserted constants.

For (9), at fixed list and fixed disjoint disks, \(e_p\sqrt{M'}\le\lambda M'\) eventually at every center.
Thus \(n_w/r\ge\sum_p e_pa_p/r-O(1/\sqrt{M'})\), also for bounded \(r\).
Coincident roots are counted at one center with their full orders.
The bound \(\sum_p a_p\le2r\) permits shrinking the disks after the lower limit since all centers are nonzero and the orders are bounded.
Failure of a uniform threshold for a fixed list and fixed positive error would contradict (9) along a sequence of increasing minimum flank lengths.

At each step the earlier cutoff bounds the full block lengths, so the list is finite before the next cutoff is chosen.
The \(J_0\) half-open intervals are disjoint, so one contains at most \(r/J_0\) lengths counted with multiplicity.
Each full block belongs to only one part, giving at most \(r/T_0+r/J_0\) omissions at that interval.
The loss in the desired lower bound is at most \(v\) per omission because \(0<u<v\).
Declaring another block long increases \(N_M\) by one and removes at most one end contribution when \(N_M\) was positive.
The first long block gives \(D_M\ge1\) since \(r\ge2\).
Increasing the cutoff to \(M_{J_0}\) cannot increase either \(D_M\) or \(A_M\), proving (1) including the empty case.
Each part accounts for at most two incident joins, giving the claimed \(B_M\) bound.
For bounded \(r\), diverging \(d\) ensures a long block at every fixed cutoff eventually and the error tends to zero as \(\epsilon\) decreases.
Bounded dimensions have only finitely many paths, so positive measures tending to zero force diverging \(d\) and exclude every bounded subsequence of \(r\).
For \(\mu=o(r)\) and \(r\to\infty\), \(N_M\le D_M+1\) gives the stated eventual proportion by choosing \(\epsilon<u\eta\).

### Evidence and limits

The reviewer accepts the cited source units for the total measure formula, Smyth's theorem on printed page 169 with its polynomial reduction, and Hayman's centered corollary (1.2) with integrable boundary zeros.
The qualification on the coefficient lemma in Smy71 and the defective electronic theorem display in Hay59 do not affect these uses.
The reviewer found no unresolved premise or substantive attribution gap and did not re-audit the original editions, the unrelated spectral and circle counts in earlier versions or the development history.
The strategy and Task references give context only.
This finding concerns the intermediate inequalities, with no bound on the proportion of vertices in long blocks and no conclusion on Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v4.md#origin) | Comparison with the separated joins in v3, intervening patterns and the role of local counts. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0989_v4.md#statement) | All lengths at least two, at least two blocks, independent signs, counts, (1), (2), fixed intervening sequences and all stated consequences. |
| [Finding](#finding) | [Parts](../../claims/Yin_C_G0989_v4.md#parts) | Normalization, row errors, both orientations, adjacent ends, flank elimination and (3)–(4). |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0989_v4.md#reversal) | Degree, end coefficients, both flank counts, parity in (5), factor reduction and (6). |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0989_v4.md#local) | Every fixed finite list, center and admissible disk, disjoint rows, uniformity in the path and large real L, (7)–(8). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0989_v4.md#transfer) | Exclusion thresholds, overlapping patterns, multiplicities, bounded or varying block counts and limits in (9). |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0989_v4.md#thresholds) | Order of finite lists and cutoffs, omissions, monotonicity, universal threshold and sequence conclusions. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0989_v3.md#statement) | Same path family and the lower bound for each adjacent numerator in (1). |
| [Finding](#finding) | [Separated ends](../../claims/Yin_C_G0989_v3.md#determinant) | Explicit block inverse, determinant identity, limiting pairs and leading coefficients in (5)–(7). |
| [Finding](#finding) | [Signed blocks](../../claims/Yin_C_G0989_v2.md#statement) | Underlying diagonal and edge conventions for the v3 input. |
| [Finding](#finding) | [Endpoint minors](../../claims/Yin_C_G0989_v2.md#endpoints) | Restored continuant and all four endpoint cofactors used in v3. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicativity, leading coefficients and circle means with multiplicity. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic irreducible case, exceptional roots, reversal convention and cubic constant. |
| [Finding](#finding) | [Smy71 reduction](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant term and reduction to a nonreciprocal irreducible factor. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, translated zero-free disks, multiplicities and possible boundary zeros. |
