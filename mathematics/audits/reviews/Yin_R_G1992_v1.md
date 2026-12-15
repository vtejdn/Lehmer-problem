---
author: Yin
---

# Congruences at unequally spaced powers of a unit in C933 v52

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:31 UTC I found [C933 v52](../../claims/Yin_C_G0933_v52.md#statement) supported in full at its stated scope.
This includes (1)–(14), the mean cost of a **nonzero value**, the two systems of minima in all three rows, the count at arbitrary radii and the limits of the record test.
I found no blocking mathematical or attribution issue.
I accept the [relative Jacobian estimate (J)](../literature/Ope26u/Yin_U001.md#jacobian) as an external mathematical input at the depth specified below.
Neither a supply of the proposed collisions nor a shrinking sequence is established.
I made no Claim assessment or Task completion decision.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator and digest, the Task and allocation scope, the instruction on external literature and notice of a parallel v51 review.
Before inspecting v52 I verified SHA-256 `2FD09DEB053393AB9974C69E25700E4A300192973A2A4D21600BE66443E2001E`.
This finding covers those 20,687 working bytes through line 369, before any assessment append.
I read the applicable rules and Task materials, then v52, v51, the required mathematical inputs and the source statements and definitions.
The texts themselves identify earlier work and review references.
I formed my first mathematical findings before reading the earlier project verdicts.
I then compared the selected decisions, original findings and bindings, published verification evidence and relevant source details.
I found no `mathematics/erratum.md` at inspection.

### The source input to v51

I checked Ope26u at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` against the retained originals.
The inspected U001 has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
The proof term of `relativeJacobianBound` in `RelativeJacobian.lean`, lines 10–12, uses the rational Jacobian bound obtained from the joint radical bound and then relative transfer.
In `Transfer-JacobianInequalities.lean`, lines 42–65, take the fixed field to be \(L\) of v51, and the two number fields to be \(F_l=E_l=K_l\) with the identity algebra structure.
The relative degree is one, the relative ramification charge is zero and there is no absolute degree cap.
For the constant rate \(r_l=u>0\), each function in the cost hypothesis contributes just the fixed factor \(C(u)\) to \(d_l^u(1+\delta_{K_l})=o(H_l)\).
Neither the eventual set for that function nor the height bound for a fixed element must be common to all such inputs.
For the fixed finite nonempty list of tuples with nonzero logarithmic determinants and each fixed positive error, the conclusion holds on a member of the ultrafilter **for every** place assignment there.
This permits the maximizing assignment of v51 (6), depending on the index and place.

At \(\mathfrak p\mid p\) the Mathlib value raised to \(1/(e_v f_v)\) gives \(p^{-v_{\mathfrak p}(z)/e_v}\) for nonzero \(z\).
The weight \(e_v f_v/d\) times the step \(\log p/e_v\) is \(\log N\mathfrak p/d\).
The penalty is one such step if any selected entry is a nonunit and zero otherwise.
It vanishes at infinity, where multiplicities one and two give total weight one.
The pinned height definitions give local maxima and the reciprocal norm of the generated ideal for the finite product of a nonzero integral tuple, also with some zero entries.
The log height is divided by the degree once.
For the affine evaluation bound the source adjoins one and computes in the generated subfield.
Extension to \(K_l\) repeats each embedding with the relative degree and multiplies each total finite contribution by the same degree, since the relative \(ef\) sum to that degree.
This cancels the change of denominator and gives the same absolute height, with common scalings cancelling by the product formula.

### Specialization and the gap in v51 (1)–(9)

For a nonzero covector, testing a presentation on \(z\) with \(yz\ne0\) gives a positive lower bound for its cost by dividing the modulus of \(yz\) by \(\#\mathcal L_v\,\|z\|_v\).
Spanning gives finiteness.
Both local quantities are homogeneous, and outside the exceptional places both are coordinate maxima.
Hence the global sums have finite support for each input and are invariant under global rescaling.

The maximal proper extension of the cofinite filter in [Tao07, Proof 1](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/comment-page-1/) contains no finite set and selects a member of each finite cover.
One may fix ordinary pivots for all problems simultaneously.
Their matrix entries are signed ratios of minors, of height bounded by the corresponding projective height even when the numerator is zero.
Changing pivots is rational in both directions.
The generated field \(L\) is the fraction field of a finitely generated rational algebra, hence essentially of finite type in characteristic zero.
Representatives satisfy all four evaluation laws separately on members for the specified elements.
An inverse ensures eventual nonvanishing of every fixed nonzero denominator.
The sum, product and inverse height bounds give \(O_{x,\mathcal U}(H)\) for each fixed \(x\in L\).

By the [differential presentation in The26b](https://stacks.math.columbia.edu/tag/00RM), differentiating the generators suffices.
The restrictions of the two bases to the pivot and complementary coordinates are invertible, respectively.
Since the pivot rows have zero differential, inverting these restrictions recovers the differentials of the remaining entries from (3) after scalar extension.
For \(P'=PT\), the coordinate change cancels \(T\) and \(yP=0\) removes \(P\,dT\).
In (5) all chart changes, coefficients of differentials in the chosen basis, and zero and nonzero tests for minors, functions and determinants involve only finitely many identities.
The forms are rational, so their coefficients have zero differential.
Simultaneous specialization of these identities precedes arbitrary \(K_v\)-linear presentations of \(y\).
No evaluation of a differential by differentiating specialized algebraic numbers or local choices is required.
The determinant \(D_l\) of the chosen contractions is nonzero in \(K_l\) on a member because its class is nonzero in \(\mathscr K\).
Only the fixed functions and \(J_a\) must belong to \(L^\times\).
For \(m>0\) the ordinary charts and \(dG=G\,d\log G\) for \(G\ne0\) ensure that the list is nonempty.
Identically zero entries contribute zero differentials.
Transposition of the coordinate determinant does not change it.

The active restrictions span the dual of the space.
Replacing a row of a maximizing weighted minor multiplies its unweighted determinant by \(G^I_{ji}\), giving (7) with the ratio \(r_{v,j}/r_{v,I_i}\) even for redundant lists.
In (8) the factor \(r_{v,I_i}\) from the pivot evaluation and \(1/r_{v,j}\) from the presentation cancel this ratio.
Every surviving determinant term contains a listed Jacobian.
Outside \(S\) at a finite place each selected factor \(G^I_{ji}\) has modulus at most one and any nonunit supplies at least the full one-step saving.
Inside \(S\) at most one step is lost for the whole tuple, even across several problems.
The ultrametric maximum preserves this bound.
At infinity the number of terms is bounded in the fixed lists and dimensions.
Both \(D_l\) and (6) are independent of the presentations, so the positive infima can be approached simultaneously in the finitely many factors at each place, also for a repeated covector.
This proves (9) without assuming attainment or an operator norm interpretation.

At each index in the common member, all listed functions and Jacobians are units at almost all finite places.
The product formula for \(D_l\), (J) and the bounded total infinite-place error give (4) by using half the requested error in (J).
For one space \(m\Gamma-\rho\ge(m-1)\rho+m\eta H\) contradicts (4) when \(m>0\), even for unbounded \(\rho/H\).
On a subsequence of pairwise distinct spaces, \(m=0\) instead forces a finite separable extension by [The26b, Lemma 10.158.1](https://stacks.math.columbia.edu/tag/031U).
Finitely many chart entries then lie simultaneously in finite root sets on an infinite member, contradicting distinctness.
This proves finiteness with possible recurrence, and an algebraic chart contributes no nonzero contraction to a joint basis.

### From v50 to the unit corollary of v51

I checked v50 (6) in full dimension for both new kernels.
The real minimum numbered \((i-1)d+1\) already allows \(i\) independent vectors over \(K\), by restriction of scalars.
The embedding maximum is bounded by Euclidean length.
Averaging the ensuing blocks and applying Hen02, Theorem 1.3 to the ball containing the cube of side \(2/\sqrt{Nd}\) costs at most \((N/2)\log(Nd)\) after division by \(d\).
Conversely, minimizing columns at successive radii give a full sublattice by mapping \(O^N\) into the kernel.
Such columns can be chosen by extending independent sets at each radius, including ties.
At each embedding the determinant is bounded by the product of \(\sqrt N\) times each radius.
Complex pairs contribute its square, with matching \(\sqrt2\) real coordinate scalings.
The ambient log covolume is \(Nd\delta_K/2\).
Since \(\log d=O_u(d^u)\), the resulting error \(O_N(1+\log d+\delta_K)\) is \(o(H)\) under the v51 scale assumption, uniformly in the index, including \(d=1\) and \(N=2\).

For (11) in v51, the residue maps are onto by \(U_1=1\) and by setting \(a_1=0\), respectively.
The log indices divided by \(d\) are \(M\) and \((N-1)M\).
The pairing reduces to \(a_1 f(Dc)\) modulo \(A\).
Dimensions adding to \(N+1\) force a nonzero pairing, whence each complementary sum is at least \(M-\log N\).
Their total is \(NM+o(H)\), so fixed \(N\) gives the individual equalities of (11) without bounding \(M/H\).
These are the arguments of v50 (7) for the actual maps, including arbitrary units.

Subtracting (10) from the complementary estimate at \(k+1\) gives \(t_k+b_{N-k}\le M-\rho-\eta H+o(H)\).
All indicated cross pairings vanish, so the inverse diagonal change gives the full annihilator.
The Plücker height is \(O(H)\) by integrality, \(t_k=O(H)\), the bounded number of unit heights and expansion of minors.
The tolerances at infinity cancel the diagonal factors.
At primes of \(A\), the congruence bounds the vector norm of \(Dc\) in (1) by one.
In the presentation using \(f\), each \(U_i^{-1}a_i-a_1\) belongs to \(A\) and \(a_1\) is integral.
Thus the dual cost is at most \(q_v\) without primitivity and at most one at all other finite places.
Summing gives \(B(Dc)\le t_k\) and \(B^\vee((D^{-1}a)^t)\le b_{N-k}-M\) since \(\sum_{v\mid A} w_v\log q_v=-M\).
This gives (2) with half the margin.

If \(f|_Z\ne0\), extending this restriction by coordinate restrictions yields a nonzero signed sum of at most \(N\) minors, also for \(k=1\).
The sum belongs to \(A\) because the replaced row consists of values in \(A\).
The unit factors leave the common ideal unchanged.
The common ideal contains the principal ideal of any nonzero original minor, so its normalized log norm satisfies \(g\le\sum_{i\le k}t_i+\log(k!)\).
At infinity the signed sum gives \(M\le g+h([Z])+\log N\), with bounded height by finiteness.
The remaining nonnegative log minima each contribute at least \(\eta H\), contradicting (11).
This use of v50 (12)–(13) needs only a nonzero restriction, with no power-specific nonvanishing hypothesis.
It proves eventual exactness.

### Unequal spacings and the levels in v52 (1)–(10)

Put \(\theta=\kappa/(1+\kappa)\).
Since rational units are torsion, \(d\ge2\), and Vou96, Corollary 2 gives \(H>2n^\theta/\log^3(3n)\).
Also \(d^{\kappa/4}\le n^{\theta/4}\) and \(\mu/H=d/n\le n^{-\theta}\).
Hadamard's inequality for the power basis embedding matrix gives
\[
  \delta_K+2d^{-1}\log[O:R]\le\log d+2(d-1)h(\alpha).
\]
The real change at each complex pair preserves absolute determinant.
These estimates give the v51 field cost and \(1+\log n+\mu=o(H)\) using the full exponent only.
They allow bounded degree, degree loss on powering and unbounded \(\mu\).
For (5) taking the maximum over entries before averaging the pointwise power bound costs at most \(\log d+(d-1)h(\alpha)\).
A nonzero tuple has norm at least one in either convention.

For (6) the prefix at expanding embeddings costs \(n_i h(\alpha)\) in mean and the complementary sum at contracting ones gains \(n_{i+1}h(\alpha)\), since the unit has mean log modulus zero.
A nonzero partial sum has nonnegative mean log modulus by integrality.
The cut conclusion follows in the original order, also for zero entries.
The partial sums are independent coordinates on the exact kernel.
If \(i\) independent rows were all shorter in log size than \(g_i-\log N\), at most \(i-1\) of these coordinates could be active, including at ties.
For the upper bound each two-position row uses a scaled lattice of log covolume \(d(A_j+\delta_K/2)\), counting each complex multiplier twice.
The Euclidean first minimum costs at most another \((\log d)/2\) after division of log covolume by \(d\).
The distinct last positions give independence.
This proves (7) even for \(g_1=o(H)\).

Substitution of the successive differences identifies precisely the two kernels of v51 over \(O\), and \(h(U_i)\le H\).
Thus (8) holds.
A deficit of \(\eta H\) below \(\min(g_i,t_N)\) forces some gap from \(i\) onward of at least \(\eta H/(N-i)\).
Fix its index \(k<N\) on a subsequence.
Then \(t_k=O(H)\) by (7), and \(\rho=o(H)\) leaves half this margin for v51 (10).
Exactness of the first \(k\) rows forces \(t_i\ge e_i\), contradicting the deficit.
Together with \(t_i\le e_i\) and \(t_i\le t_N\) this gives (9).

The sum now gives \(C(t_N)=M+o(H)\).
The increments of \(C\) satisfy \(b-a\le C(b)-C(a)\le N(b-a)\) for \(b\ge a\ge0\), so (1) has a unique solution, and inversion and truncation give (10) with additive \(o(H)\) even for \(M/H\to\infty\).
The levels are ordered and their sums are \(M\) and \((N-1)M\).
For \(M=0\) they all vanish.
With equal spacings the two linear pieces give \(\tau=\max(M/N,M-sh_0)\), so the first levels are \(\min(h_0,M/N)\) and \(s\min(h_0,M/N)\) with v50's single-step height \(h_0\).
For fixed \(s\) the full height is \(s h_0\), so the little-oh hypotheses and errors agree on the two scales.
The lower bound on the step exponent in v50 implies the required lower bound on the full exponent.
For three entries the break values \(3g_1\) and \(g_1+2g_2\) reproduce the numerical regimes of v47.

### Mean costs, real minima and image counts

For v52 (11), a nonzero pairing generates an ideal contained in \(A\), while the triangle inequality at each embedding costs at most \(\log N\) beyond the two means.
By (8), eventually every nonzero row in the \(O\)-kernel with \(T(c)\le t_i-\eta H\) annihilates the first \(N+1-i\) primal vectors and hence lies in a fixed space of dimension \(i-1\) at that input.
The exchanged argument gives the primal bound.

For \(T(c)\le t_N-\eta H\) and \(c\ne0\), the case \(i=1\) forces \(t_1\le T(c)+\eta H/4\) eventually.
The interval in the proof has length \(\eta H/2\) and is covered by at most \(N-1\) consecutive gaps.
One has length at least \(\eta H/(2N)\) and upper endpoint at least \(T(c)+\eta H/4\).
On a countersequence fix its index \(k\) as above.
The first \(k\) rows are exact, and both they and \(c\) annihilate the first \(N-k\) primal vectors by the complementary estimate at \(k+1\).
The exact rows span this annihilator.
Consequently \(F(c)=0\), proving the asserted exclusion with \(\tau\) by shrinking the margin.

In either coefficient row \(I\subseteq A\) suffices for the lower bounds.
The dimension restriction and (5) bound the rational span below each level with fixed margin by \((i-1)d\).
Lattice coordinates identify rational and real independence, giving (12) uniformly by the first index of each group.
The row and successive differences are onto their residue targets, so the indices are \([S:I]\) and its \((N-1)\)-st power.
The contracted row loses \(d^{-1}\log[O:R+J]\le d^{-1}\log[O:R]=o(H)\) from \(M\), and neither other row loses anything.
The ambient covolumes in coefficient and embedding coordinates are respectively one and \(\exp(Nd\delta_K/2)\).
The same ball estimate costs \(o(dH)\), so the total upper bounds agree with the level sums times \(d\) up to this error.
By (12) all negative deviations total \(o(dH)\) in magnitude, and hence so do all positive deviations.
The first group averages supply the two first-minimum upper bounds in (2).

The absolute deviations leave \(Nd-o(d)>(N-1)d\) independent rows below \(\tau+\eta H\) in log size for every fixed positive margin, also for bounded \(d\).
The exact kernel has rational dimension \((N-1)d\), so some such row has nonzero value in the actual ideal, including \(qR\).
With (5) and the mean exclusion this gives both sides of (3), without needing attainment of the mean infimum.

For v47 (18) the independent-vector box loses at most \(r\log r\) in log count in dimension \(r=Nd\).
Hen02, Theorem 1.5 applies to each scaled symmetric norm ball.
Page 2 defines a ceiling in words using a floor glyph.
I checked pp. 3–5, including (2.4) and the strict interior test.
The ordinary floors of \(1+2e^t/s_i\) for minima \(s_i\) are nonincreasing and strictly exceed \(2e^t/s_i\), as needed there.
Either interpretation gives the stated \(O(r\log(2r))\) error.
Ambient log minima are nonnegative with negligible sum, and the positive part is one-Lipschitz.
Thus both count estimates are uniform even for unbounded \(t\) or bounded shifts about zero.
Subtracting a representative bounds each fiber by the doubled kernel box, while translating the kernel box by one representative per image gives disjoint sets in the doubled ambient box.
The log counts are \(Ndt+o(dH)\) and \(d\sum_i(t-u_i)_++o(dH)\), respectively, for the ambient and kernel boxes.
Their difference per degree gives \(\sum_i\min(t,u_i)=C(\min(t,\tau))\) up to \(o(H)\), proving (4).
The two strict margins absorb \(\log2\) for differences, with no transition assertion.

### Deep orders and the record proposal

For (13) the product of the full counted prime powers divides \(xO\).
Its normalized log norm is at most \(H+T+\log N=O(H)\) by the pointwise largest power, so \(\rho\le M/w=o(H)\) for any diverging real threshold, including a varying choice with empty support.
Now (3) implies \(\tau\le T+o(H)\) and the upper increment bound for \(C\) gives (13).
Conversely, for the asserted proper ideals with \(M=O(H)\), a row from (3) has \(T=\tau+o(H)=O(H)\).
A diverging threshold below or equal to every positive ideal order counts at least \(M\), while \(C(T)=M+o(H)\).
This is sharpness on the additive scale only.
The comparison with v48 is valid for fixed repeated orders, for instance its \(b_*=2\) case with even \(n\), middle exponent \(n/2\) and coefficients \(1,-2,1\).
The unit is nontorsion, no nonempty subsum vanishes and the coefficient heights are bounded.

I checked the record reduction in v35 directly.
At multiplicative measure at most two, the coefficient bounds \(2\binom ji\) in each degree \(j\) give attainment, with the constant two available.
Failure of the full gap forces infinitely many strict decreases to zero.
Below two a strict minimizer is primitive and monic up to sign.
A zero root would be removable, and the nonzero constant coefficient has modulus at most the measure, hence one.
Additivity rules out a proper factorization, and Smy71 gives reciprocity for this algebraic integer different from zero and one when \(M(P)<\theta_0\), the real root of \(X^3-X-1\).
The roots then pair without fixed points.
If \(L=\mathbb Q(\alpha^a)\) were proper in \(K\) for any positive \(a\), all extensions of an embedding of \(L\) would give equal moduli on \(\alpha\).
Thus for \(\gamma=N_{K/L}\alpha\) one has \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
This lower-degree unit contradicts strict minimality even at equality.

In (14) take \(\kappa=1\).
The difference digits have modulus at most one, so even with overlapping blocks \(T(c)\le t_0+\log(B+1)=t_0+o(H)\) whenever the value is nonzero.
For \(qO\), \(M=\log q\) and \(\rho\le\log2\) by the degree sum at the rational prime two.
Rounding up gives \(C(\tau)-C(t_0)\ge\eta H\), forcing \(\tau-t_0\ge\eta H/N\) in contradiction to (3).
Any failure of uniform exclusion would select a countersequence in the given window, where the full scale estimates apply.
The digit length may grow but \(N\) is fixed.
The last power basis multiplication column records every nonleading coefficient up to sign, of rank \(d/2\) on the reciprocal directions including the middle one.
Counting different lists alone cannot certify different algebraic values.

For prescribed \(N,\eta\) the negation of the supply property requires **one shrinking sequence** on which every sufficiently late member fails for every allowed choice of length, exponents and lists.
The exclusion gives this tail condition if such a sequence exists.
It does not produce that sequence.
If some fixed pair made infinitely many members of every shrinking sequence admit witnesses, the gap would follow by contradiction.
The exclusion alone decides neither alternative of G0001.

### Evidence and limits

The 21,859 bytes of v51 through line 358 have SHA-256 `5E1F555167A363A5AD38AB087092AFF24047E040B44E9CD29FF2C21BA148EC83`.
I checked (1)–(11) myself before consulting [R1990](Yin_R_G1990_v1.md#finding).
The [v51 decision](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) appended during this review selects that independent finding and preserves the reviewed bytes.
The mathematical prefixes of v35, v45, v47, v48, v49, v50 and C910 v16 also match the digests of the findings bound below.
I used these findings only for the indicated scopes.
R515 is self-review, and R1890 independently covers the strict-record descent.
I checked the corresponding substitutions and the changed uses of v50 directly.

I checked the source identifications separately from the deductions.
The cut estimate in (6) is proved locally.
The proof of AD22, Proposition 3.3 displays the individual gap comparison, whereas the [CZ11 appendix, Lemma 2](https://arxiv.org/pdf/0711.1487#page=19) gives a full-span bound with a term-count constant under nonvanishing initial sums.
No sharper reading of the journal lemma is needed.
[EF13, Theorem 16.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=58) concerns fixed data and supplies only a comparison.
I used the remaining established literature at the stated passage and applicability scope, without a general audit of its proofs.

The retained solution for relative Theorem B applies `HigherAbc.of_relativeJacobian` to `relativeJacobianBound`.
The two challenge copies have the same SHA-256 as recorded in U001.
The placeholder is in the challenge, and the solution supplies the proof term.
The Sut26 report identifies the revision, Lean v4.34.1 and the Mathlib pin consistent with the manifest.
Its Comparator configuration selects only `sharp_higher_abc` with `propext`, `Quot.sound` and `Classical.choice` permitted.
The judge log records four external kernel acceptances and the default kernel acceptance.
The standalone log includes package warnings, separate exports and a successful comparison.
The report distinguishes successful module replays from a bundled reader unable to handle that export version.
The separate rejection concerns `MinimalFourTermException`, unused here.
This evidence supports the solution invoking (J) and gives no independent challenge comparison for (J) itself.
I found no concrete objection to reliance at the checked statement, direct theorem use and applicability depth.
I undertook no local Lean replay, independent build verification or full transitive external proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v52.md#origin) | Relation to v47, v50 and v51 and the separate (J) input, without auditing development history. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v52.md#statement) | Full v52 hypotheses, all conclusions (1)–(14), fixed parameters, arbitrary spacings, costs, norms and sequential limits. |
| [Finding](#finding) | [Levels and minima](../../claims/Yin_C_G0933_v52.md#costs) | (1)–(2), ordered levels, both kernels, first and grouped real minima and all field minima. |
| [Finding](#finding) | [Nonzero values](../../claims/Yin_C_G0933_v52.md#nonzero) | Both costs in (3), uniform exclusion, cuts in original order and equal steps. |
| [Finding](#finding) | [Image sizes](../../claims/Yin_C_G0933_v52.md#images) | (4) for all varying radii and both strict collision margins. |
| [Finding](#finding) | [Exact rows](../../claims/Yin_C_G0933_v52.md#proof) | (5)–(7), full scale estimates, nonzero partial sums, independent coordinates and scaled lattices. |
| [Finding](#finding) | [Level formula](../../claims/Yin_C_G0933_v52.md#separation) | (8)–(10), substitution into v51, gap subsequence, inversion and equal spacings. |
| [Finding](#finding) | [Mean costs](../../claims/Yin_C_G0933_v52.md#mean) | (11), complementary dimensions, interval argument and exactness below the last level. |
| [Finding](#finding) | [All real minima](../../claims/Yin_C_G0933_v52.md#transfer) | (12), rational dimensions, both indices, volumes, absolute deviations and existence in (3). |
| [Finding](#finding) | [Image count proof](../../claims/Yin_C_G0933_v52.md#count) | Uniform lattice counts, both fiber bounds, (4) and doubled radii. |
| [Finding](#finding) | [Increasing prime orders](../../claims/Yin_C_G0933_v52.md#deep) | (13), full prime powers, arbitrary thresholds, fixed orders and sharpness with the stated restrictions. |
| [Finding](#finding) | [Record test](../../claims/Yin_C_G0933_v52.md#records) | (14), degree window, all digits and exponents, uniform exclusion, conditional implication, negation and full arithmetic observation. |
| [Finding](#finding) | [Input limits](../../claims/Yin_C_G0933_v52.md#inputs) | Prior coverage, where the direct Jacobian estimate enters and fixed versus varying parameters. |
| [Finding](#finding) | [v51 provenance](../../claims/Yin_C_G0933_v51.md#provenance) | Use of (J) independently of a higher abc exceptional equation. |
| [Finding](#finding) | [v51 theorem](../../claims/Yin_C_G0933_v51.md#statement) | Local lists and tolerances, infima (1), normalization, (2) and finiteness. |
| [Finding](#finding) | [v51 joint assertion](../../claims/Yin_C_G0933_v51.md#joint) | All contractions (3), spanning, simultaneous choices, basis quantifier and error in (4). |
| [Finding](#finding) | [Field of definition](../../claims/Yin_C_G0933_v51.md#proof) | Ultrafilter, evaluations, heights, finite generation, differentials and invariance. |
| [Finding](#finding) | [All charts](../../claims/Yin_C_G0933_v51.md#charts) | (5)–(6), specialization, nonzero tests, determinant fields and maximizing assignments. |
| [Finding](#finding) | [Local bounds](../../claims/Yin_C_G0933_v51.md#local) | (7)–(9), weighted replacement, arbitrary presentations, one tuple penalty and infima. |
| [Finding](#finding) | [Global estimate](../../claims/Yin_C_G0933_v51.md#sum) | Product formula, source quantifiers, both differential dimensions and distinct subsequence. |
| [Finding](#finding) | [Unit corollary](../../claims/Yin_C_G0933_v51.md#units) | Arbitrary units, kernels, (10), finite set and eventual exactness, with no bound on the ideal cost. |
| [Finding](#finding) | [Proof for units](../../claims/Yin_C_G0933_v51.md#unit-proof) | (11), complementary bases, height, dual costs, common ideal and last contradiction. |
| [Finding](#finding) | [v51 limits](../../claims/Yin_C_G0933_v51.md#limits) | Fixed lists, marked data and the comparison with fixed twisted heights. |
| [Finding](#finding) | [v51 decision](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Selection of the checked mathematical prefix, proof inputs and R1990. |
| [Finding](#finding) | [v50 statement](../../claims/Yin_C_G0933_v50.md#statement) | Full height equal to \(s\) times the single-step height and the resulting specialization to (1). |
| [Finding](#finding) | [v50 minima](../../claims/Yin_C_G0933_v50.md#dual) | The field independence convention, original kernels and comparison of (2). |
| [Finding](#finding) | [v50 obstruction](../../claims/Yin_C_G0933_v50.md#obstruction) | Equal-step failure (3) at fixed length and origin of the higher ranks only. |
| [Finding](#finding) | [v50 setup](../../claims/Yin_C_G0933_v50.md#proof) | Field error (5) and real embedding convention, with v51 assuming its own scale. |
| [Finding](#finding) | [v50 volumes](../../claims/Yin_C_G0933_v50.md#volumes) | Both directions of (6) at full dimension, uniformity in the index and complex factors. |
| [Finding](#finding) | [v50 pairing](../../claims/Yin_C_G0933_v50.md#pairing) | Argument of (7) with the actual maps of v51, including unbounded modulus cost. |
| [Finding](#finding) | [v50 minors](../../claims/Yin_C_G0933_v50.md#minors) | Unit scaling, determinant expansion and common ideal in (11)–(13) for nonzero sum restriction. |
| [Finding](#finding) | [v50 decision](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Selected proof passages and independent finding R1987. |
| [Finding](#finding) | [v45 conventions](../../claims/Yin_C_G0933_v45.md#statement) | Full marked input, total height scale, varying units and possible power degree drop. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Normalized order sum and one charge per prime ideal. |
| [Finding](#finding) | [Three rows](../../claims/Yin_C_G0933_v45.md#lattices) | Both orders, all three ideals, norms, inclusions and rational moduli. |
| [Finding](#finding) | [Heights and ideals](../../claims/Yin_C_G0933_v45.md#proof) | Generated ideal correction, principal norms and extension by the degree formula. |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G0933_v45.md#field) | (5)–(6) for the marked field, power basis index, real coordinates and full exponent. |
| [Finding](#finding) | [Coefficient bound](../../claims/Yin_C_G0933_v45.md#difference) | (7) for possibly zero components in either norm. |
| [Finding](#finding) | [Indices and covolumes](../../claims/Yin_C_G0933_v45.md#index) | (10)–(11), contraction loss, residue lifting, Euclidean product and scaling. |
| [Finding](#finding) | [v45 decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selection of these inputs and R1978 only. |
| [Finding](#finding) | [v47 setup](../../claims/Yin_C_G0933_v47.md#statement) | One intermediate power with unrestricted ratio. |
| [Finding](#finding) | [v47 primal levels](../../claims/Yin_C_G0933_v47.md#minima) | Numerical comparison at both breaks, including coincident breaks. |
| [Finding](#finding) | [v47 dual levels](../../claims/Yin_C_G0933_v47.md#dual) | Reverse complementary costs for three entries. |
| [Finding](#finding) | [v47 counting lemma](../../claims/Yin_C_G0933_v47.md#count) | Both bounds of (18), arbitrary log radii and comparison of (17). |
| [Finding](#finding) | [v47 decision](../../claims/Yin_C_G0933_v47.md#decision-two-steps-with-unequal-gaps) | Selected counting argument and R1986. |
| [Finding](#finding) | [v48 order classification](../../claims/Yin_C_G0933_v48.md#statement) | Hypotheses, compatibility at denominator two and second-order mass in (2) for comparison. |
| [Finding](#finding) | [v48 square divisor](../../claims/Yin_C_G0933_v48.md#square) | (11)–(14) at fixed denominator for the contrast with increasing orders. |
| [Finding](#finding) | [v48 decision](../../claims/Yin_C_G0933_v48.md#decision-prime-orders-of-three-terms) | Selection of the fixed-order comparison and R1988. |
| [Finding](#finding) | [Earlier cut argument](../../claims/Yin_C_G0933_v49.md#rounding) | Expanding and contracting estimates in the proof of (18b), for comparison. |
| [Finding](#finding) | [Gap attribution](../../claims/Yin_C_G0933_v49.md#inputs) | AD22 and CZ11 scope, including the distinction between the individual cut and the full span. |
| [Finding](#finding) | [v49 decision](../../claims/Yin_C_G0933_v49.md#decision-several-blocks-of-one-return) | Selected comparison passages and R1989. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | (9), all integer competitors, attainment, unit, reciprocity, all powers and shrinking sequences. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the strict-record reduction and R1890 only. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Degree and total measure at a power degree drop. |
| [Finding](#finding) | [Norm argument](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), common moduli, extension multiplicities and strict descent in degree. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of this argument with R515 at self-review depth. |
| [Finding](#finding) | [Reciprocal domain](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and all-power hypothesis on eligible records. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on every free reciprocal perturbation including the middle term. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the deficient-rank warning and R1668. |
| [Finding](#finding) | [Ultrafilter construction](../../claims/Yin_C_G0933_v51.md#proof) | [Tao07, Proof 1](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/comment-page-1/) for Zorn's lemma applied to proper filters extending the cofinite filter. |
| [Finding](#finding) | [Differential rules](../../claims/Yin_C_G0933_v51.md#proof) | [The26b, §10.131](https://stacks.math.columbia.edu/tag/00RM) through Definition 10.131.2 and Lemma 10.131.3 for generators, relations and the universal derivation. |
| [Finding](#finding) | [Zero differentials](../../claims/Yin_C_G0933_v51.md#sum) | [The26b, Lemma 10.158.1](https://stacks.math.columbia.edu/tag/031U) for finite separability of a finitely generated field extension with zero differentials. |
| [Finding](#finding) | [Fixed data comparison](../../claims/Yin_C_G0933_v51.md#limits) | [EF13, p. 570](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=58), Theorem 16.1, (16.2)–(16.3) only. |
| [Finding](#finding) | [Appendix comparison](../../claims/Yin_C_G0933_v49.md#inputs) | [CZ11, appendix to arXiv:0711.1487v2, Lemma 2, p. 19](https://arxiv.org/pdf/0711.1487#page=19) for the full-span statement only. |
| [Finding](#finding) | [Source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling text at the digest above for the following scoped uses. |
| [Finding](#finding) | [Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | Complete (J), fields, evaluations, determinant, fixed tuples and quantifiers over assignments. |
| [Finding](#finding) | [Substitution](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Essential finite type, constant rate, individual heights, finite steps and weights. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct source theorem and limits of reliance on the final comparison. |
| [Finding](#finding) | [Projective height](../literature/Ope26u/Yin_U001.md#normalization) | Height in (2), finite ideal, multiplicities and single normalization. |
| [Finding](#finding) | [Identity extension](../literature/Ope26u/Yin_U001.md#equal-field) | Base discriminant and zero relative charge, distinguished from the conclusion of Theorem B. |
| [Finding](#finding) | [Verification scope](../literature/Ope26u/Yin_U001.md#evidence) | Solution, challenge, kernels and external comparison limits. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Revision, family 383, module identification and pins. |
| [Finding](#finding) | [Mathlib edition](../literature/The26c/readme.md#edition) | Height modules at the manifest revision. |
| [Finding](#finding) | [Relative degrees](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for all primes in a finite separable extension. |
| [Finding](#finding) | [Prime orders](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations, absolute norms and the normalized absolute height. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicities, leading coefficient, absolute height and degree. |
| [Finding](#finding) | [Height floor](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nontorsion unit of degree at least two. |
| [Finding](#finding) | [Successive minima](../literature/Hen02/Yin_U001.md#minima) | Minkowski's product upper bound and the inscribed cube. |
| [Finding](#finding) | [Henk edition](../literature/Hen02/readme.md#edition) | Preprint numbering for the product and counting bounds. |
| [Finding](#finding) | [Individual gaps](../literature/AD22/Yin_U001.md#lacunary) | Cut estimate in the proof of Proposition 3.3 as attribution only. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the monic irreducible minimizer. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Report of 12 December 2026 at 21:39 UTC and corresponding evidence files. |
| [Finding](#finding) | [Direct theorem](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 3–12, imports and proof term for the relative Jacobian inequality. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and full conclusion including the placement of the selector. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four evaluation laws and the single step, distinguished from the bounded-degree result. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse factor and recovery of the ordinary differential. |
| [Finding](#finding) | [Field cost](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, division by absolute degree. |
| [Finding](#finding) | [Affine height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, generated field and adjoining one. |
| [Finding](#finding) | [Absolute values](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–126 and 170–186, primes, absolute values, degrees and weights. |
| [Finding](#finding) | [Projective convention](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple height and distinction of radical from the penalty in (J). |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, literal application of the relative Jacobian theorem. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, passage through the generic bound, extraction and reduction. |
| [Finding](#finding) | [Final proposition](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field and comparison to the solution statement. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, definitions and placeholder in the specification. |
| [Finding](#finding) | [Compiler pin](../../literature/pdf/Ope26u/lean-toolchain) | Lean v4.34.1. |
| [Finding](#finding) | [Mathlib pin](../../literature/pdf/Ope26u/lake-manifest.json) | Revision `d13f23b723b8a846827a245b89c10fc7d3f11612`. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, local maxima and logarithm. |
| [Finding](#finding) | [Place products](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133, 158–159 and 169–209, multiplicity, total weight and generated ideal. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6 with finite separable extension at a discrete valuation. |
| [Finding](#finding) | [Published report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Lines 54–75, 311–312 and 394–405, identified solution, reported checks and reader limitation. |
| [Finding](#finding) | [Checked challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | SHA-256 match to the retained specification. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Sole selected theorem, modules, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–17 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Standalone Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 1–46 and 68–69, package and challenge warnings, separate exports, acceptance and exit status. |
| [Finding](#finding) | [Measure and height](../../literature/pdf/Smy08.pdf#page=1) | Printed pp. 322–323, formulas (2)–(5) for the minimal polynomial. |
| [Finding](#finding) | [Norms and places](../../literature/pdf/BGH21.pdf#page=4) | Section 2, absolute ideal norms, local degrees and integer orders. |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7, field norm and multiplicativity. |
| [Finding](#finding) | [Extended ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for prime norms and extension. |
| [Finding](#finding) | [Additive indices](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for the ring of integers. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the positive generator and absolute principal norm. |
| [Finding](#finding) | [Determinant](../../literature/pdf/Mah64--reprint.pdf#page=2) | Original p. 257, Lemma 1 applied to the transpose. |
| [Finding](#finding) | [Voutier](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Theorem hypotheses on p. 3 and Corollary 2 on p. 4, using total logarithmic measure. |
| [Finding](#finding) | [Minima definition](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Full-dimensional symmetric bodies and Definition 1.1. |
| [Finding](#finding) | [Product](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Theorem 1.3 and the wording below Conjecture 1.4. |
| [Finding](#finding) | [Lattice count](../../literature/pdf/Hen02--arxiv-v1.pdf#page=3) | Theorem 1.5 and proof through p. 5, especially (2.4) and strict interior. |
| [Finding](#finding) | [Cut comparison](../../literature/pdf/AD22--author.pdf#page=9) | Printed p. 8, individual gap inequality in the proof of Proposition 3.3. |
| [Finding](#finding) | [Smyth](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, exact reciprocal conclusion and exclusions. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent whole-proof coverage of the v51 prefix and direct reliance on (J), consulted after my checks. |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent v50 evidence for (6), (7) and the original minor argument through (13). |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 evidence for the three rows, weights, (5)–(7) and (10)–(11). |
| [Finding](#finding) | [R1986](Yin_R_G1986_v1.md#finding) | Independent v47 evidence for the three levels, (18) and Henk's rounding convention. |
| [Finding](#finding) | [R1988](Yin_R_G1988_v1.md#finding) | Independent v48 evidence for the fixed repeated orders and the square divisor. |
| [Finding](#finding) | [R1989](Yin_R_G1989_v1.md#finding) | Independent v49 evidence for cuts and the limited comparison with CZ11. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review of v35 (9) within the original whole-proof finding. |
| [Finding](#finding) | [Record passage](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, strict decrease, reciprocal units and norm descent only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 including the embedding product, checked directly here. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the C910 rational perturbation convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope of the unrestricted question. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total logarithm and completion criteria for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives on all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and congruence scope of 15 December 2026 for context only. |
