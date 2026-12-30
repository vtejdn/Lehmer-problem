---
author: Yin
---

# Linear dimension required by prescribed orders at record roots

## Finding

I find the full argument of C904 v341 valid on the stated tail of shrinking strict records.
The constant in (1) is absolute and works for every real \(t>0\), every integer vector of orders and every nonzero presentation, including \(H=0\) and \(r=1\).
The integral specialization, the lower bound (3) and the derivative example follow with the stated scopes.
This is a necessary condition on the data of a hypothetical record sequence and leaves the unrestricted Lehmer problem open.

At 2026-12-30T20:29 UTC I completed this independent review for Sheng Yin as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v341.md` with SHA-256 `FDF9D278E335534A320C08B47494B4D6E8E50445EAF28BFB5486D0B14A525C95`.
The delegation supplied the research scope, earlier adoption identifiers and specific checks to make.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories excluded.
I then checked the relevant decisions, earlier findings, source evidence and the stated context.
I received no proof-development dialogue or author defense.
This review makes no adoption or Task decision.

### Record hypotheses and the linear representation

Finiteness at bounded degree and bounded measure forces \(d\to\infty\).
Strict decrease excludes a zero root, since removing it leaves the measure unchanged.
Any proper factorization would give a lower-degree factor of positive measure at most \(\mu\), also contradicting strict decrease.
Below \(\log 2\) the monic minimum has constant coefficient of modulus one, and Smyth's strict threshold gives reciprocity eventually.
A degree drop to \(F_0=\mathbb Q(\alpha^n)\) would give a unit \(\gamma=N_{\mathbb Q(\alpha)/F_0}\alpha\) of smaller degree with \(m(\gamma)=\mu/[F_0:\mathbb Q(\gamma)]>0\), since the moduli agree above each embedding of \(F_0\).
This contradicts strictness even at equality.
Consequently the compressed labels are inverse pairs, and the unrestricted block estimate with two roots per label gives \(u\ll(\log(3d))^{36}\) blocks and \(b=d/(2u)\ge d^{2/3}\) eventually.
The supported cycles preserve the chosen halves in the oriented case.
In the other case the fourth power of a lift localizes a three-cycle, and even flips remove its remaining signs.
The pure alternating factors are perfect, and commuting a cycle \((i\,j\,k)\) with the double flip at \(i,l\) gives the double flip at \(i,j\) for distinct labels.
Thus the specified \(J\) is perfect in both cases.

Finite solvable Galois extensions are directed under compositum, and \(L\cap E\) for the splitting field \(L\) is Galois and contained in one such extension by taking a finite basis.
Its group is solvable, so \(J\) fixes this intersection.
Restriction from \(LE/E\) has fixed field \(L\cap E\) in \(L\) and therefore contains \(J\) in its image.
For a finite Galois \(K/\mathbb Q\) containing \(L\) and the finitely many coefficients used, \(KE/E\) and \(LE/E\) are finite Galois even though \(E\) is infinite.
Restriction onto the latter group is surjective, and each lift preserves \(K\) by normality.
The monic denominator of \(A\) has finitely many conjugates over \(E\) whose product clears it, so \(1\le r<\infty\).
Both multiplication by a nonzero algebraic scalar and multiplication by a nonzero element of \(E(X)\) preserve the minimum by applying the operation and its inverse.
In a minimal representation each lift fixes all coefficients of the \(B_i\), giving the same \(r\) spanning functions after any one fixed \(\sigma\).

### Changes and heights

Split \(D_t\) into contributions \(D_{\rm diff}\) from different labels and \(D_{\rm same}\) from the same label.
In each triple the successor label is uniform among the other \(b-1\) labels conditional on inclusion.
Exactly two of the four even flip sets flip that successor, so in the flip case both roots over it are equally likely.
The conditional target count is \(b-1\) or \(2(b-1)\), at most the corresponding orbit size.
Each label is included with probability \(3\lfloor b/3\rfloor/b\ge1/2\) for \(b\ge6\).
Counting a change at the image of each starting root thus gives expectation at least \(D_{\rm diff}/2\).
For \(t>0\) same-label contributions can only come from inverse partners in a single orbit.
The separate double flips send each included root to its partner, with inclusion probability at least \(1/2\), giving expectation at least \(D_{\rm same}/2\).
The better family admits a realization with at least \(D_t/4\) qualifying entries.
Each operation accounts for at most six, so \(D_t\le24M\), including the empty case.
The marks are distinct, and disjoint supports give the additive formula for the changes with the inverse permutation in the subscript.

A Laurent shift preserves all relevant moduli and coefficient maxima and permits Jensen's formula with nonzero constant term.
For either entry the mean circle logarithm dominates the mean log modulus of its leading coefficient.
The finite maxima dominate the corresponding finite moduli, whose logarithms cancel the archimedean sum for that coefficient by the principal ideal norm.
Extension repeats the embeddings uniformly and multiplies the finite sum by the relative degree through the ramification and residue degrees.
Subtracting the two single-entry totals separately from \(H\) bounds each of \(\mathbb E_\sigma\int\log^+|f^\sigma|\,d\nu\) and \(\mathbb E_\sigma\int\log^+|1/f^\sigma|\,d\nu\) by \(H\).
This proves nonnegativity and (5), since the lifts are fixed before averaging over \(\sigma\) and each permutes the embeddings.
Common factors and boundary zeros leave only integrable logarithmic singularities.

### Reflection and choice of embedding

For two exterior roots the reflected difference has modulus \(|x_i-x_l|/(|x_i||x_l|)\).
For two interior roots it is the original difference.
In each case the square correction \((1-|z_i|^2)(1-|z_l|^2)\) is nonnegative, and opposite sides give equality in the candidate's comparison by direct division.
The absolute value of the field norm of \(\beta_i-\beta_l\) is at least one for distinct marks.
The mean logarithmic cost of the two denominators is \(2\mu/d\).
With \(\rho=1-1/k\) the additional loss is at most \(-\log(\rho)/2\le1/k\), and each diagonal contribution is at most \(\log k\).
Absolute convergence at radius \(\rho<1\) allows summation of the real logarithm series over all ordered pairs, giving precisely
\[
 \mathbb E_\sigma\sum_{h\ge1}\frac{\rho^h}{h}
       \left|\sum_i z_i^h\right|^2
 \le M\log k+M(M-1)(2\mu/d+1/k).
\]
Under (6) we have \(k\le M\le d\), so the second term is \(O(M^2/k)\).

For \(k\ge32\) the boundary square and harmonic minimum principle give \(B_l\ge0\) throughout the disk.
On a close pair in one interval the phase differences after powering are at most \(\pi/4\) and the radial factors are at least \(e^{-2l/k}\).
The weights sum to \((l-1)/2\), giving a lower bound of order \(k\).
For \(1\le h<l\) the weights \(\rho^h/h\) are bounded below by an absolute multiple of \(1/k\).
This proves (7) after division by \(k\), and \(\sum_j N_j^2\le M^2\) suffices for \(2\le k<32\).

The unit property gives mean absolute log radius \(2\mu/d\), so radial failure has probability at most \(2\mu\) in this branch.
Fix \(\delta\) so that \(5\log4/\log(1/\delta)\le1/32\).
Eventually \(e^\mu-e^{-\mu}\le2\delta\) and \(e^\mu\le2\), giving distances at most \(4\delta\) in the angular exception and at most four everywhere.
Nonnegativity of the mean log distance bounds each such probability by \(\log4/\log(1/\delta)\).
Taking \(2\mu\le1/32\) gives at most \(M/16\) expected unusable marks.
Condition (6) absorbs \(M\log(2k)\) into \(O(M^2/k)\).
The three exceptional probabilities for usability, concentration and the mean error in (8) can each be bounded by \(1/8\) by Markov's inequality.
At \(H=0\) the last mean vanishes automatically.
These choices give a common \(\sigma\) with tail requirements independent of the auxiliary data.

### Local comparison and the coupled rows

After discarding light intervals the remaining usable count is at least \(M/4\).
Its square divided by \(\sum_j N_j^2\) gives at least a constant times \(k\) occupied intervals.
Grouping midpoints in arcs of length at most \(\delta/8\) puts the selected whole intervals in an arc of length \(\delta/4\) for sufficiently large \(k\).
After retaining every \(B\)-th interval, angular separation for index difference \(n\ge1\) is at least \(2\pi(Bn-1)/k\) in the unwrapped arc.
The marked radius lies in \([e^{-1/k},e^{1/k}]\), so the distance formula gives an upper bound \(C/k\) in its own interval and a lower bound \(cBn/k\) in the other for \(B\ge2\).
Orienting the coefficient as \(-w\) gives the logarithm of the far distance divided by the near distance, multiplied by \(w\).
There are at most five other changed roots, each at angular distance at least \(3\delta/4\) from both test points and with coefficient of modulus at most \(w\).
After division by \(w\) the lower bound is \(\log(Bn)-C_\delta\).
Choosing \(B\ge3\exp(C_\delta)\) proves (9) since \(2+n\le3n\).
The retained count satisfies \(a\ge c_0 k\) for an absolute \(c_0>0\) once \(k\) exceeds a fixed threshold.

Conditional on this \(\sigma\), the groups and orientations are fixed, and each complemented bit relabels the original choices and their assigned lifts.
For \(s\) positions a prescribed subset of size \(j\) has probability \(\binom{s}{j}2^{-s}/\binom{s}{j}=2^{-s}\) under either prefix rule.
The other groups and unused bits retain their independent uniform laws within each row.
With \(Z=s-2N\) the fourth moment is \(s+6\binom{s}{2}=3s^2-2s\).
Cauchy–Schwarz gives \(\Pr(|Z|\ge\sqrt{s}/2)\ge(3s/4)^2/(3s^2)=3/16\), and symmetry gives \(p=3/32\) on the positive side.
The prefixes are nested, so every changed bit then increases.
The bound \(\sqrt{s_i}/2\ge\sqrt{M/k}/4\) proves (10).

Choose the column points independently of the bits and exclude the finite union of singularities, zeros of the evaluated functions and poles of the spanning functions.
For each column the expected absolute error in every row is \(k\mathbb E_x\int_{I_j}|e_x|\,d\nu\).
At distances at most \(\sqrt k\) the reciprocal logarithms sum to \(O(\sqrt k)\).
At larger distances there are at most \(k\) terms, each \(O(1/\log(2k))\).
Since the intervals are disjoint, (8) gives \(\mathbb E\sum_i R_i\le C_1 k^2H/\log(2k)\).
For \(H>0\) take \(K_0\ge2C_1/(pc_0)\), so the expected number exceeding \(U\) is at most \(pa/2\).
For \(H=0\) all errors vanish almost surely.
Subtracting the bad count from the favorable count gives a realization with at least \(pa/2\) usable favorable rows.
This calculation uses the unconditional row marginals at the fixed embedding and allows dependence between rows and between favorability and errors.

### Rank and uniformity

Choose \(k=C_2r\) with an absolute integer \(C_2\) larger than the geometric thresholds and \(2/(pc_0)\).
When (6) holds, the selected principal matrix has more than \(r\) rows and factors through the evaluations of the \(r\) common functions.
Both diagonal scalings are invertible, and the scaled log modulus is \(L_i(u_j)-L_i(u_i)+e_{ij}\).
At distance \(n\ge1\), (11) gives \(|e_{ij}|+|e_{ii}|\le U(\log(2+n)+\log2)\le2U\log(2+n)\).
If \(t\sqrt{M/k}/4\ge2U+3\), the absolute off-diagonal row sum divided by the diagonal modulus is at most \(2\sum_{m\ge3}m^{-3}\le1/4\).
A maximal coordinate of a nonzero kernel vector would contradict this strict dominance.
Thus \(M<16k(2U+3)^2/t^2\).
When (6) fails, \(M<C_*k\log(2k)\), which also covers \(k>d\) and \(M=0\).
Together with \(D_t\le24M\) and \(\log(2k)\asymp\log(2r)\) this gives (1).
The auxiliary choices can vary with the data, while the constants and record tail work simultaneously for all \(t>0\) and \(r\ge1\).
There is no upper bound required on \(H\), the multiplicities or the coefficient field degree.

### Integral specialization and example

For (2) the monic integral \(DC\) gives joint finite maxima one.
Each selected root contributes \(\mu/d\) by transitivity, and each torsion factor has zero measure at every embedding.
Factoring \(|DC|\) out of the pointwise maximum almost everywhere gives the claimed height even for empty \(S\) or complete cancellation.
A common cyclotomic splitting field puts \(C\) in \(E[X]\).
A basis of the coefficients of \(Y\) gives a representation with that many terms, and taking Laurent coefficients at zero in any representation gives the reverse inequality since \(E(X)\subset E((X))\).

In an orbit of size \(h\) with \(s\) selected roots there are \(2s(h-s)\) ordered crossings.
After division by \(h\) this lies between \(\min(s,h-s)\) and \(2\min(s,h-s)\).
When \(q=o(b)\), every \(s/h\le2q/b=o(1)\), so \(D_1\sim2|S|\) for growing \(q\).
Since \(q\le|S|\le2q\), (1) at \(t=1\) yields \(Q=q/(1+H)^2\ll r^3/\log^2(2r)\) using \(\log^3(2r)\ll r^2\).
Hence \(\log(2+Q)\ll\log(2r)\) even for bounded \(Q\), proving (3).
At bounded cost the implied lower bound for both dimension and support can depend on that cost bound.

For \(n=2q\ge2\) and \(Y=D'\) there are at most \(n\) terms and the derivative is nonzero at the simple roots.
For \(D^\sigma\) the inside and outside fractions in the normalized logarithmic derivative use averages with real part at least \(1/2\) in the disk and value one at zero.
Taking means of the real part of their principal square roots and using Fatou gives half moments at most \(\sqrt2\) per nonempty group.
Including the exterior constant gives at most \(1+2\sqrt2\le4\), so concavity applied to one plus the square root gives \(H\le n\mu/d+\log n+2\log5\).
Thus \(Q\gg q/\log^2(2q)\) and \(\log(2+Q)\gg\log(2q)\) for growing \(q\), giving the asserted \(r\gg q^{1/3}\).
The estimate gives no cost obstruction for orbitwise constant orders and no construction of a small quotient.

### Source scope

I found the recorded sources sufficient for the interfaces used here.
I used the total root formula from Den09 v1 with the degree correction documented for normalized height, the centered formula (1.2) and boundary treatment in Hay59, and the norm conventions of BGH21 v5.
The Smy71 coefficient lemma endpoint is outside the reciprocity application.
The Mil22 note supplies statement checks for finite splitting fields in characteristic zero.
I checked the cited local evidence and deductions at these interfaces without rereading the original publications, independently reauditing the earlier proofs in full or performing formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v341 context](../../claims/Yin_C_G0904_v341.md#origin) | I checked the distinction between coefficient field degree and dimension. |
| [Finding](#finding) | [C904 v341 statement](../../claims/Yin_C_G0904_v341.md#statement) | I checked the hypotheses, the minimum, (1)–(3), cancellation, support and the distance to a union of orbits. |
| [Finding](#finding) | [C904 v341 changes](../../claims/Yin_C_G0904_v341.md#switches) | I checked both switch families, (4), the lifts, disjoint supports and (5). |
| [Finding](#finding) | [C904 v341 arcs](../../claims/Yin_C_G0904_v341.md#arcs) | I checked (6)–(8), norm weights, reflection, concentration and the common embedding. |
| [Finding](#finding) | [C904 v341 columns](../../claims/Yin_C_G0904_v341.md#columns) | I checked the interval selection, orientation and the uniform comparison in (9). |
| [Finding](#finding) | [C904 v341 rows](../../claims/Yin_C_G0904_v341.md#rows) | I checked both prefix laws, the probability, (10), the weighted error sum and (11). |
| [Finding](#finding) | [C904 v341 rank](../../claims/Yin_C_G0904_v341.md#rank) | I checked the rank contradiction, all parameter ranges, the derivative example and the limits. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum through the current degree, reciprocity, units and power degrees. |
| [Finding](#finding) | [C904 v340 setup](../../claims/Yin_C_G0904_v340.md#statement) | I checked the solvable base, block sizes, perfect subgroup and its orbits. |
| [Finding](#finding) | [C904 v340 integral formula](../../claims/Yin_C_G0904_v340.md#degree) | I checked (6) for the stated presentation and the distinct role of field degree. |
| [Finding](#finding) | [C904 v340 heights and lifts](../../claims/Yin_C_G0904_v340.md#height) | I checked (10) and the restriction and lifting arguments over the solvable base. |
| [Finding](#finding) | [C904 v340 integral calculation](../../claims/Yin_C_G0904_v340.md#attainment) | I checked the proof of (6) and the derivative presentation. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint Laurent height on the given pair and its extension invariance. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I checked the record assumptions for the action and the distinction between the two base fields. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the supported alternating factors, even flips, perfection and restriction. |
| [Finding](#finding) | [C904 v334 linear factors](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected radii and the interior logarithm expansion. |
| [Finding](#finding) | [C904 v337 cost](../../claims/Yin_C_G0904_v337.md#statement) | I checked the normalization of the mean positive logarithm in the example. |
| [Finding](#finding) | [C904 v337 derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment and the resulting uniform upper bound for the derivative. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#statement) | I checked the ceiling and independent alternating actions on the compressed labels. |
| [Finding](#finding) | [C901 v150 block count](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted estimate (2) for two roots per label. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the oriented halves and the independent even sign groups. |
| [Finding](#finding) | [C904 v281 pure lifts](../../claims/Yin_C_G0904_v281.md#action) | I checked localization by the fourth power and sign correction. |
| [Finding](#finding) | [C904 v298 commutators](../../claims/Yin_C_G0904_v298.md#actions) | I checked the commutator producing a double flip. |
| [Finding](#finding) | [C904 v331 transitivity](../../claims/Yin_C_G0904_v331.md#subset) | I checked the embedding mean of the measure on the chosen subset. |
| [Finding](#finding) | [C904 v333 half moment](../../claims/Yin_C_G0904_v333.md#weights) | I checked (9) with equal weights and possible circle roots. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the leading coefficient, Laurent shifts and logarithmic integrability. |
| [Finding](#finding) | [Den09 U001 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree correction to the normalized height on page 1. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity and boundary zeros against the electronic display qualification. |
| [Finding](#finding) | [BGH21 U001 norms](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal exponents, norm weights and absolute height in the v5 conventions. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure and its conversion to absolute logarithmic height. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the published edition, inspection scope and endpoint qualification. |
| [Finding](#finding) | [Smy71 U001 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Smy71 U001 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the applicability limits for the irreducible monic minimum. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded statements for finite splitting fields, fixed fields and conjugate orbits. |
| [Finding](#finding) | [R1890 evidence](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of the degree descent and reciprocal tail in C933 v35. |
| [Finding](#finding) | [R2840 evidence](Yin_R_G2840_v1.md#finding) | I checked the earlier coverage of the supported root actions in C995 v1. |
| [Finding](#finding) | [R2861 evidence](Yin_R_G2861_v1.md#finding) | I checked the earlier coverage of the height convention in C904 v309. |
| [Finding](#finding) | [R2941 evidence](Yin_R_G2941_v1.md#finding) | I checked the earlier coverage of the reflected factor identity in C904 v334. |
| [Finding](#finding) | [R2945 evidence](Yin_R_G2945_v1.md#finding) | I checked the earlier coverage of the derivative estimate in C904 v337. |
| [Finding](#finding) | [R2953 evidence](Yin_R_G2953_v1.md#finding) | I checked the earlier coverage of the integral formula, solvable restriction and height estimate in C904 v340. |
| [Finding](#finding) | [Signed subsets](../../strategies/Yin_S_G0048.md#signed-subsets) | I checked the motivating subset and numerator question as context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the resumed scope as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted polynomial domain and total logarithmic normalization as context only. |
