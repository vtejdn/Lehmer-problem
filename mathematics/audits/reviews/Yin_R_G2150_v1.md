---
author: Yin
---

# Independent review of the finite decomposition by progressions of times in C933 v134

## Finding

At 2026-12-26T10:01 UTC I found the [decomposition](../../claims/Yin_C_G0933_v134.md#statement) and its full argument valid as stated.
For each fixed \(\zeta>0\) the same subsequence gives (1)–(3), including the unshifted angular bounds and the divergence for every pair of distinct groups.
I found no unresolved mathematical step or missing source support at this scope.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, startup facts and original objective.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v134.md`, lines 1–348, 19,569 bytes, SHA-256 `3D71B720C864F22117E4C6DFF8563366A5318FD5E7052950BF937DBF70A3F0C7`.
The candidate itself identifies the earlier selection of v129 and R2145.
I formed my initial findings from the candidate and the relevant mathematical arguments of its local inputs before opening their decisions, source evidence and prior findings.
I used the supplied objective for scope and treated the Task links as provenance.
I used no development dialogue or author defense.

### Normalization and uniformity of the removal

For a symmetric remainder \(R\), the zero at \(1/\bar\beta\) of the product in v129 has the full multiplicity in \(R\).
The differentiated evaluations therefore vanish for every index below that multiplicity, including the constant mode.
With \(Q=z^\ell\) in v129 (4), Cauchy–Schwarz, the identity \(|\Theta|=1\) on the circle and the constant term \(e^{-D(R)}\) give
\[
 |u_\ell|^2\le\|(1-\Theta)Q\|_2^2=2(1-e^{-D(R)})\le2D(R).
\]
Multiplying by \(|u_\ell|^2\), summing and taking the supremum gives \(\mathcal K(R)\le2D(R)/\mu\le2\), with the empty case by definition.
Restriction keeps initial segments of the multiplicity indices and permits extension by zero respecting conjugation.
This requires no decomposition of the past into a direct sum over the pieces.

For \(b_j>0\), the dyadic choice satisfies \(b_j/8<\kappa_j\le b_j/4\le1/2\).
Thus the hypothesis \(\mathcal K(R_j)\ge2\kappa_j\) holds eventually with the original \(\mu\), even if \(D(R_j)<\mu\).
I checked the uniformity of the selected depth in v129 as follows.
At fixed \(\kappa\) its spectral set has size comparable to \(1/\mu\) and ordered energy fraction at least \(\kappa\eta^4/32\), where \(\eta=\kappa^2/32\).
The two structure results in v129 give a subset \(S\) of positive relative size inside a proper progression of size \(WV\) and rank at most \(s_0(\kappa)\).
Here \(W\) counts the fixed labels and \(V\) the labels of diverging widths.
The most populated slice has fraction at least
\[
 \frac{|S|/W}{V}=\frac{|S|}{WV}\ge \delta_0(\kappa)>0 .
\]
In v129 (11) its terms have weight at least \(2^{-s_0}/V\) and squared Fourier coefficient at least \(\eta^2\).
Repeated frequencies outside the box contribute nonnegative terms.
Consequently the translate mass \(\lambda\) in v129 (12) can be taken as \(\delta_0 2^{-s_0}\eta^2/4\).
The absolute constant in (13) permits \(\tau\) depending only on \(\kappa\), since the integral of \(|1-\Theta|^2\) off the enlarged arcs is \(O(\tau D(R_j))\) before division by \(2\mu\).
Choosing the long-arc cutoff \(T_0\) first and then taking the minimum surviving width sufficiently large leaves mass at least \(\lambda/2\) on the selected enlarged arcs.
The density bound \(2/\mu\) and enlargement factor four give selected length at least \(\lambda\mu/16\) before enlargement.
The assigned depth is therefore at least \(\tau\lambda\mu/16\).
Taking the maximum of reflected multiplicities preserves this lower bound, stays within \(R_j\) and costs at most a factor two in the local depth bound.
Only the lower size constant in v129 (9) needs the factor \(1/W\).
The fixed positive lower size bound for each of finitely many retained progressions suffices later.

### Diagonal subsequence and discarded weight

Conjugate occurrences can be paired before removal, with individual choices at real points.
Each finite partial sum of the limiting relative depths is at most one by taking the limit on the last relevant nested subsequence.
If \(b_j\ge\epsilon>0\) infinitely often, the corresponding dyadic thresholds belong to a finite set and the minimum of their positive depth fractions contradicts summability.
Thus \(b_j\to0\) in the infinite construction.

The subsequence defining \(b_m\) already carries the first \(m\) removals and their depth limits.
The finitely many inequalities at stage \(m\) hold arbitrarily late there, so the original indices can increase strictly.
The diagonal eventually lies in each fixed stage, preserving its rank, width limits, positive size constants and angular estimates.
For a fixed prefix of length \(q\) as in the proof, the exact remaining list is \(B=R_m\), with
\[
 \mathcal K(B)\le b_m+1/m,\qquad
 \frac{D(Z)}{\mu}
 \le \sum_{a>q}\rho_a+\frac{m-q}{m^2}<\zeta/2+1/m .
\]
The bound on \(D(Z)\) holds after discarding a finite initial segment.
Restoring the later removals would give \(R_q\), whose normalized moment tends to \(b_q>0\) along this diagonal in the infinite case.
If extraction stops, the last remainder already has moment tending to zero and the discarded list is empty.
Both constructions allow \(q=0\), in which case all progression conditions are vacuous.

### Mixed sums and simultaneous differences

There are finitely many pairs, so all normalized mixed sizes have simultaneous limits in the extended half-line.
Properness gives \(|Q_a|=\prod_v(2M_{av}+1)\asymp1/\mu\).
Doubling the widths costs at most \(2^{s_a}\), even if doubled labels collide.
In (5), \(x-y\in X+Y\) by symmetry of \(Y\), and adding the two outputs recovers \(w\), hence its chosen \(x\) and then \(y\).
This gives transitivity because two bounds \(O(1/\mu)\) multiply and the divisor \(|Q_b|\) is bounded below by a positive constant times \(1/\mu\).
Doubling and commutativity give reflexivity and symmetry.
Every pair in different classes thus has limit \(+\infty\).

Each halved coordinate retains at least a third of its labels, including odd widths, so properness gives a domain of size \(\gg\mu^{-|J|}\) in the difference map.
Every target factor has size \(O(1/\mu)\) by symmetry and membership in the same class.
The image needs only the product upper bound \(O(\mu^{1-|J|})\).
In a fiber of size \(\gg1/\mu\), subtracting a fixed tuple produces one common integer in every coordinate.
Each label difference has modulus at most \(2\lfloor M_{av}/2\rfloor\le M_{av}\), and the common integer recovers the tuple by adding back the fixed tuple.
This proves (6) in the original boxes, also for one member when the target is a singleton.

### The lattice and its short vectors

At each input the unrestricted integer labels with the common-time equations are closed under subtraction.
A bounded region fixes finite ranges for the labels, then for the time, then for every \(p_a\).
Reduction by a maximal list of group elements linearly independent over \(\mathbb R\) leaves finitely many representatives in its bounded parallelepiped, giving a lattice in the actual span.
Changing the real representative of \(\alpha_a\) by an integer merely changes \(p_a\) by an integer multiple of \(t\).
The time formulas agree on the span because they agree on every lattice vector.
At time zero and norm below one, every label block is in its proper box and must equal the zero label.
The remaining integer coordinates vanish as well, proving (8).
Each common time in (6) lifts using nearest integers, with squared norm at most \(\sum_a s_a+|J|/4\).
A tie allows either choice and different times remain distinct under \(T\).

The dimension is bounded by the fixed number of coordinates and can be fixed on a subsequence.
Discreteness gives the shortest choice outside each preceding span.
Any \(j\) independent vectors include one outside \(V_{j-1}\), and the first \(j\) choices themselves realize the minimum, also at ties.
In the adapted orthonormal coordinates one can use \(\lceil4\sqrt d R/\lambda_j\rceil\) intervals in coordinate \(j\), assigning endpoints to one interval each.
At the last unequal coordinate \(j\) of two points in one cell, their difference lies outside \(V_{j-1}\) but has squared norm at most
\[
 \sum_{i\le j}\lambda_i^2/(4d)\le\lambda_j^2/4 .
\]
This proves the product upper count with no assumption that the chosen vectors generate the lattice.
After extracting limits, each nonvanishing minimum contributes a bounded factor, also if it diverges.
The count \(\gg1/\mu\) forces \(k\ge1\) and then \(\prod_{j\le k}\lambda_j\ll\mu\).

### Properness and the time scale

By (8) every short vector used eventually has nonzero integer time and can be oriented positively.
For fixed \(\delta=1/(4k)\), eventually \(\delta/(2\lambda_j)\le N_j\le\delta/\lambda_j\) for all \(j\le k\).
Every allowed sum has norm at most \(1/4\), so its labels belong to all the original boxes.
Equal times give a kernel difference of norm at most \(1/2\), which vanishes by (8).
Independence gives equality of the labels in the new box.
Thus
\[
 \frac1\mu\ll\prod_jN_j\asymp\prod_j(2N_j+1)=|P|\le |Q_a|\ll\frac1\mu
 \qquad(a\in J).
\]

In a maximizing coordinate of \(Q_a\), fixing the other labels leaves spacing \(g_{av}\).
Counting the labels in an interval of length \(2U\) and dividing by \(2M_{av}+1\) gives the fraction at most \(1/(2M_{av}+1)+U/H_a\).
The minimum width tends to infinity, so with \(U=kL\) the positive fraction occupied by \(P\) forces \(L/H_a\gg1\).
The one-coordinate endpoint \(L\) belongs to \(P\), giving \(L/H_a\le s_a\).
For a fixed maximizing index \(j\) of the new box on a further subsequence,
\[
  \frac{L}{\delta H_a}\le\frac{h_j}{\lambda_j H_a}
  =\frac{T(u_j/\lambda_j)}{H_a}\le s_a .
\]
The lower inequality uses \(N_j\lambda_j\le\delta\), and the upper one follows block by block from \(M_{av}g_{av}\le H_a\).
Compactness gives simultaneous convergence of the unit direction and these finitely many positive normalized times bounded away from zero.
This comparison is within one class only.

### Unshifted angles, local depth and separation

The single sign for each occurrence in (4) works in every coordinate.
For integer \(m\), multiplying a nearest integer by \(m\) gives \(\|mx\|_{\mathbb T}\le |m|\|x\|_{\mathbb T}\), and reflection preserves distance.
The translation coordinate bounds \(\|\varepsilon_\beta h_j\alpha_a\|_{\mathbb T}\) by \(\lambda_j\).
The other coordinates give
\[
 \|h_j\theta_\beta\|_{\mathbb T}
 \le\lambda_j+\sum_v |m^{(j)}_{av}|C_a/M_{av}
 \le(1+s_a C_a)\lambda_j\le(1+s_a C_a)\delta/N_j .
\]
For a multiple \(n h_j\) the same bound acquires a factor \(|n|\).
This works for both translates, their overlap, real angles and singleton classes.
Lifting a test arc to an interval, including across zero, gives the cover in the proof.
Its depth from \(F_a\) is at most
\[
 (1+\lceil H_a/L\rceil)C_a/H_a\le (1+2L/H_a)C_a/L .
\]
Summing over a fixed class preserves the bound with all repeated occurrences counted.
Each class contains a removal of positive limiting relative depth and its union is symmetric.

For representatives \(a,b\) of different classes, the two applications of (5) first bound \(|Q_a+Q_b|\) through \(|P_i+Q_b|\), then bound the latter through \(|P_i+P_j|\).
In particular
\[
 \frac{|Q_a+P_i|}{|P_i|}\le 2^{s_a}\frac{|Q_a|}{|P_i|}=O(1)
\]
and the same bound holds on the other side.
It follows that \(\mu|P_i+P_j|\to\infty\).
Only finitely many further subsequences and constants are needed, and merging changes neither \(B\) nor \(Z\).

### Input evidence and limits

The first 19,939 bytes of v129 match the candidate digest in R2145.
Its selected decision and that finding cover the uniform fraction used here.
I checked the cited external statements against the retained source inspections and the hypotheses at their actual uses.
Tao08, Lemma 3.2 gives (5) by symmetry, and the Hen02 definition applies to the Euclidean unit ball in the span.
The proof gives its own injection and lattice count.
For v129, Tao08, Theorem 5.4 applies to two copies of a finite subset of discrete \(\mathbb Z\), and Tao10b, Theorem A.10 with enlargement one gives the required uniform rank and size, with trivial finite subgroup.
The finite Fejér expansion, Tonelli for a nonnegative indicator measurable for the product of two finite Borel measures and the disk Poisson normalization suffice for the analytic steps.
Neither the Lipschitz rate questioned in Tao10 nor the repeated integration order in Tao11, Theorem 1.7.21(iii), is needed.
I reused these source checks at statement and definition depth without reopening the originals or auditing the external proofs.

The other local comparisons supply methods or conventions at the scopes below.
In particular no Gaussian row estimate, angular separation hypothesis, height inequality or covolume bound is needed for the decomposition.
The v130 heading change recorded before its decision preserves the inspected scope, as confirmed by matching the R2146 digest with the former heading restored in memory.

For a nonzero integer polynomial with leading coefficient \(a\), the total natural logarithmic measure is \(\log|a|+D(E)\), with \(\log|a|\ge0\).
Under the additional monic and nonzero constant term hypotheses of v130, each retained group satisfies its (1)–(2) with translation zero.
A separate estimate for each group repeats the pressure term and the allowance on the right, so it does not yield one estimate with all the depths added.
Joint recovery including the remainder remains outside this result.
This is an intermediate proof review and makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v134 origin and scope](../../claims/Yin_C_G0933_v134.md#origin) | Role of the v129 decision and R2145 in the uniform removal step. |
| [Finding](#finding) | [C933 v134 decomposition](../../claims/Yin_C_G0933_v134.md#statement) | Entire statement, ambient normalization, multiplicities, subsequence and conclusions (1)–(3). |
| [Finding](#finding) | [C933 v134 extraction](../../claims/Yin_C_G0933_v134.md#partition) | Monomial estimate, uniform dyadic thresholds, nested limits, diagonal remainder, discarded weight and finite stopping. |
| [Finding](#finding) | [C933 v134 mixed sums](../../claims/Yin_C_G0933_v134.md#classes) | Fixed ranks and sizes, common sign in (4), compactified limits, (5) and the equivalence relation. |
| [Finding](#finding) | [C933 v134 common times](../../claims/Yin_C_G0933_v134.md#intersection) | Half widths, simultaneous differences, fiber size and distinct times in (6), including a singleton. |
| [Finding](#finding) | [C933 v134 lattice](../../claims/Yin_C_G0933_v134.md#minima) | Discreteness in the span, all translation coordinates, kernel, lifted count, successive minima and (7)–(9). |
| [Finding](#finding) | [C933 v134 common progression](../../claims/Yin_C_G0933_v134.md#progression) | Orientation, rounding, kernel differences, properness, containment and both size bounds in (10). |
| [Finding](#finding) | [C933 v134 time scales](../../claims/Yin_C_G0933_v134.md#scale) | Slice counts, comparison in both directions and a simultaneous positive limiting time component. |
| [Finding](#finding) | [C933 v134 angles and depth](../../claims/Yin_C_G0933_v134.md#angles) | Common signs, integer multiples, reflections, removal of every translation and local depth at the new scale. |
| [Finding](#finding) | [C933 v134 separation](../../claims/Yin_C_G0933_v134.md#separation) | Two triangle inequalities, bounded ratios after replacement, finite merging and preservation of (1)–(3). |
| [Finding](#finding) | [C933 v134 application](../../claims/Yin_C_G0933_v134.md#scope) | Exterior depth for integer polynomials and the precise single-selection limitation of v130. |
| [Finding](#finding) | [C933 v129 inverse theorem](../../claims/Yin_C_G0933_v129.md#statement) | Real past, empty case, fixed threshold, symmetric sublist and the constants in (1)–(3). |
| [Finding](#finding) | [C933 v129 projection](../../claims/Yin_C_G0933_v129.md#projection) | Multiplicity pairing, (4)–(5) on monomials and normalized spectral bounds. |
| [Finding](#finding) | [C933 v129 energy](../../claims/Yin_C_G0933_v129.md#energy) | Ordered fourth power and uniform structure bounds at fixed threshold. |
| [Finding](#finding) | [C933 v129 fixed widths](../../claims/Yin_C_G0933_v129.md#slice) | Loss in (9) and cancellation of the same factor in the density in (10). |
| [Finding](#finding) | [C933 v129 translate mass](../../claims/Yin_C_G0933_v129.md#bohr) | Nonnegative expansion in (11) and the uniform lower bound in (12). |
| [Finding](#finding) | [C933 v129 depth transfer](../../claims/Yin_C_G0933_v129.md#transfer) | Disjoint arcs, (13)–(14) and normalization of the complement estimate for a sublist. |
| [Finding](#finding) | [C933 v129 depth fraction](../../claims/Yin_C_G0933_v129.md#selection) | Order of cutoffs, short arcs, retained depth, reflection and a common sign for every coordinate. |
| [Finding](#finding) | [C933 v129 shift estimates](../../claims/Yin_C_G0933_v129.md#limits) | Integer combination bound for one fixed sign per occurrence and limits of its use. |
| [Finding](#finding) | [C933 v129 selected decision](../../claims/Yin_C_G0933_v129.md#decision-large-fourth-moment-on-the-whole-past) | Exact accepted inverse result and its selection of R2145. |
| [Finding](#finding) | [R2145](Yin_R_G2145_v1.md#finding) | Independent coverage of v129, including uniform depth versus the subsequence-dependent lower size bound. |
| [Finding](#finding) | [C933 v125 omitted rows](../../claims/Yin_C_G0933_v125.md#statement) | Fixed weights in the loss term of (1) as an analogy only. |
| [Finding](#finding) | [C933 v125 weight estimate](../../claims/Yin_C_G0933_v125.md#weights) | Use of the original row weights in (5), without importing a Gaussian estimate. |
| [Finding](#finding) | [C933 v125 selected decision](../../claims/Yin_C_G0933_v125.md#decision-adaptive-row-lists) | Identification of the weight passage and R2141. |
| [Finding](#finding) | [R2141](Yin_R_G2141_v1.md#finding) | Scope of the compression estimate for the original weights in v125. |
| [Finding](#finding) | [C933 v121 removals](../../claims/Yin_C_G0933_v121.md#partition) | Successive thresholds and the diagonal truncation method, with fourth moment replacing label energy. |
| [Finding](#finding) | [C933 v121 sumset injection](../../claims/Yin_C_G0933_v121.md#separate) | Recovery from two coordinates in the finite triangle inequality. |
| [Finding](#finding) | [C933 v121 selected decision](../../claims/Yin_C_G0933_v121.md#decision-separation-by-differences) | Identification of the extraction and injection passages and R2137. |
| [Finding](#finding) | [R2137](Yin_R_G2137_v1.md#finding) | Diagonal errors and the injection in v121, without transferring its angular assumptions. |
| [Finding](#finding) | [C933 v120 small vectors](../../claims/Yin_C_G0933_v120.md#steps) | Successive choices, subsequences and positive orientation as a method. |
| [Finding](#finding) | [C933 v120 selected decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Identification of the lattice passage and R2136. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | Earlier selection of independent vectors at tied minima in v120. |
| [Finding](#finding) | [C933 v130 geometric hypotheses](../../claims/Yin_C_G0933_v130.md#statement) | Single symmetric selection, total measure, properness, angular and local conditions (1)–(2). |
| [Finding](#finding) | [C933 v130 translation coordinate](../../claims/Yin_C_G0933_v130.md#mesh) | One translation coordinate and the short kernel test compared with (7)–(8). |
| [Finding](#finding) | [C933 v130 single selection](../../claims/Yin_C_G0933_v130.md#scope) | Boundary on combining pressure estimates for different groups. |
| [Finding](#finding) | [C933 v130 selected decision](../../claims/Yin_C_G0933_v130.md#decision-recovery-on-a-bohr-neighborhood) | Single-selection scope and selection of R2146. |
| [Finding](#finding) | [R2146](Yin_R_G2146_v1.md#finding) | Integer-time kernel, limiting direction and single-selection restriction in v130. |
| [Finding](#finding) | [C345 v116 count](../../claims/Yin_C_G0345_v116.md#multiplicity) | Use of the last differing coordinate in an adapted basis as a comparison. |
| [Finding](#finding) | [C345 v116 decision](../../claims/Yin_C_G0345_v116.md#decision-bounded-rank-correspondence-reviewed) | Identification of the residue count and its review. |
| [Finding](#finding) | [R562 v116](Yin_R_G0562_v116.md#bounded-rank-descent) | Scope of the earlier last-coordinate argument for the residue count. |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#lattice) | One-norm estimate (7) for comparison with the direct Euclidean count. |
| [Finding](#finding) | [C147 v254 decision](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Identification of the lattice estimate and R2076. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Scope of the earlier counting estimate in the occupied span. |
| [Finding](#finding) | [Tao08 edition](../literature/Tao08/readme.md#edition) | Revised author preprint v3 and page numbering for the two distinct uses. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | Page 5, Definition 3.1 and Lemma 3.2 in additive notation, also proved directly in (5). |
| [Finding](#finding) | [Hen02 edition](../literature/Hen02/readme.md#edition) | Author preprint v1, page 1 for the definition. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#hen02-u001) | Full rank in the real span and distinction from the product theorem on page 2. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | Definition for the Euclidean unit ball used to identify the greedy lengths. |
| [Finding](#finding) | [Tao08 U001](../literature/Tao08/Yin_U001.md#energy) | Theorem 5.4 (i) to (iv), pp. 17–18, uniformly bounded doubling for a subset of positive relative size in the spectrum of v129. |
| [Finding](#finding) | [Tao10b U001 definitions](../literature/Tao10b/Yin_U001.md#properness) | Journal p. 173, Definitions A.7 and A.9, symmetric labels and injectivity at dilation one in v129. |
| [Finding](#finding) | [Tao10b U001 theorem](../literature/Tao10b/Yin_U001.md#proper-progression) | Journal p. 173, Theorem A.10, size and rank at constant enlargement one in v129. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | HTML proof of Proposition 9, finite kernel divided by its value at zero in v129. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition pp. 200–201, Theorem 1.7.15 for measurable sections in v129. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, disk normalization for the complement estimate of v129. |
