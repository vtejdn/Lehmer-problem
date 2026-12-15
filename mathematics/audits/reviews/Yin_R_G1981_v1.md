---
author: Yin
---

# Low-rank spectral realizations and the common exterior cost in C926 v53

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T21:31 UTC I found the full [statement and argument of C926 v53](../../claims/Yin_C_G0926_v53.md#statement) supported at their stated scopes.
This includes the realization and converse, the weighted minimum and both endpoint criteria, the two rank estimates, the Toeplitz test, the rational example and the conditional arithmetic implications through (34).
The rank-three assertion (30) bounds the two total expansions separately.
That direct sum allows an expanding singular value on each of two blocks, so I read the introductory rank comparison at the scope of (29)–(30) without imposing (5) after the allowance.
The proposed uniform arithmetic bounds remain open, and the argument establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the task scope, fixed path and expected digest and verified SHA-256 `0CF841668D3B3666BAF434E337FB0657963170F9E4B8E41C9C57676FF861D805` before opening the claim.
The input was the working file of 58,405 bytes, lines 1–937, before any assessment append.
I read the applicable rules and Task context, the candidate, its necessary mathematical inputs and source evidence.
The candidate itself points to earlier reviews.
I formed my first findings from the mathematics before consulting prior project verdicts, then checked the relevant decisions, findings, relationships and bindings.
There was no local `mathematics/erratum.md`.
This is a mathematical review of that input only, with no proof-assistant verification, adoption decision or Task completion review.

### Disk comparisons and one changed column

The product of the root moduli of each target is one.
Thus the positive and negative logarithmic depths balance and the sum of absolute depths is \(2m(F)\).
Dividing each squared distance by the root modulus gives the expression with \(\cosh\ell_x\) in (8).
The error in replacing the mean direction by \(\zeta_J\) is at most the modulus of their difference.
The arithmetic and geometric mean comparison remains valid when a distance vanishes.
The phase constraint and the radial product give the exact positive constant \(e^{-2h}\), including for unequal displacements at repeated roots.
The singleton case gives equality at zero displacement.
The singular product in (1) follows in orthonormal singular bases, and the exterior eigenvalue product includes all expanding eigenvalues with multiplicity, with degree zero available.

The boundary inequality forces divisibility by the entire circle part \(W\) by comparing orders along the circle.
At \(\delta=1\) every root of \(D\) is fixed, so monicity gives \(D=F\).
Otherwise cancellation leaves \(b=W(0)D_0/D_0^*\).
The constant phase disappears on differentiation and each interior occurrence contributes a strictly positive Poisson density of mean one.
Thus the moving equation winds \(n\) times with nonzero derivative and has \(n\) simple roots.
At a coincidence with \(W\) one line of the unitary eigenspace supplies the moving occurrence.
The quotient identity for \(C_0'\) gives the common argument of \(D_0(\xi)/(\xi C_0'(\xi))\), since the denominator \(\xi b'(\xi)/b(\xi)\) in that expression is positive.
The value at zero in the partial fractions therefore gives precisely \(Z=|1-\delta/c|>0\).

The squared coordinates of \(v\) in (14) sum to one.
The negative sign in the rank-one determinant formula cancels the minus sign in (14) and gives the partial fractions of \(F_0/C_0\), including removable poles.
Continuity after cancellation gives (15) also at fixed nodes.
If two singular values exceeded one, their right singular plane would intersect the isometric hyperplane nontrivially.
The same contradiction excludes two singular values below one.
The determinant modulus forces reciprocal singular values, and the determinant ratio \(1/c\) gives the cross term \(2\Re(1/c-1)\) in the squared Hilbert–Schmidt norm of \(A\).
With \(e^{2h}\delta=1\) this gives (16) and the desired bound by monotonicity on nonnegative costs.
A common \(D\) permits the identical splitting and vector \(v\), including when a target residue vanishes.

### Counts, logarithmic height and the converse

For a normal pair the disk spectral subspace intersected with the kernel of the difference loses at most the rank.
Projection onto the other disk subspace is injective there because every nonzero vector in its orthogonal complement gives a strict reverse norm inequality.
For the two finite circle lists the disk and half-open arc maxima coincide by moving endpoints into gaps, keeping coincident copies together.
After common copies cancel, a minimum cut for the count difference gives a path of height \(k\) equal to the arc discrepancy.
At any one node its steps have only one sign and cross each level at most once.
Consequently each level gives distinct alternating nodes with equal counts.
The Cayley coordinate is \(-\cot(\theta/2)\), increasing from the cut.
At \(a_j\) the numerator has one more negative factor than the derivative of the denominator, giving the positive update weights.
Inverting the Cayley map preserves rank by the resolvent identity.
The orthogonal sum has rank difference \(k\), including \(k=0\).

For each arc the phase increment counts moving points by the difference of two floors, excluding the initial endpoint and including the final one.
Fixed multiplicities add integers even at simultaneous jumps.
A moving point at the cut enters at the end of the turn.
The cumulative difference \(f\) has oscillation \(\Delta\) by equality of the total masses.
Choosing the two offsets to make \(\inf f+a_P-a_Q\) integral bounds the oscillation of the rounded difference by \(\lceil\Delta\rceil\) without assuming an attained extremum.
Two further changes of rank at most one suffice in the same ambient space.

For the exterior logarithm, the squared coefficient tails are bounded for each factor by \(\sum_{j>N}j^{-2}\), uniformly up to the boundary.
This justifies the radial \(L^2\) limit and convergence of the squares in \(L^1\).
The absence of nonnegative modes gives zero mean for both the logarithm and its square, hence equal real and imaginary \(L^2\) norms.
An interior factor contributes half the Poisson density minus \(1/2\) to the angular derivative of the argument.
A boundary factor has slope \(-1/2\) and jump \(+\pi\), the opposite sign to the interior logarithm in C934 v15.
The constant slopes cancel, so the right-continuous increments give exactly (18) with probability arclength.
The zero mean and range \(\pi\Delta\) give \(\|v\|_2\le\pi\Delta/2\).
Both disk polynomials have zero measure, so their height is \(\|u\|_1/2\).
Applying (2) gives (6) including common zeros.

In the two exceptional singular directions the prescribed unit vector and its image both have norm one.
The phase on the remaining line therefore realizes any determinant of modulus one while keeping the other \(d-1\) images fixed.
For \(s>1\), every rank-one unitary completion has at most simple poles in \(F/C\), hence also in \(D/C\) because the circle multiplicities agree.
The boundary equality gives the residue modulus ratio \(s\) by limits.
The endpoints of (20) agree since \(s^{-2}\|A-U\|_{\rm HS}^2=1+s^{-4}-2s^{-2}\Re(1/c)\).
Consequently the residues divided by their nodes align, with normalized nonnegative weights summing to one.
Conjugation on the circle gives \(D^*/C=\delta-(\bar c-\delta)T\), so eliminating \(T\) yields (19) and (11).
The phase map covers the circle because \(0<\delta<1\).

For each fixed arc both extreme rounded counts are available, with mean equal to its mass under uniform moving phase.
For \(s=1\) the fixed unitary alone supplies the integral count.
The two choices can be made separately for each arc and ordering before applying the rank bound.
This yields \(L\le r_*+2\), while the integer \(L\) dominates every absolute mass difference.
The undamped construction and \(E\ge m\) give the upper bound in (10).
With one exterior and one interior root, testing \(A\) and \(A^{-1}\) forces both extreme singular values, since their total expansions agree.
Each norm-attaining eigenline reduces the operator, and the orthogonal complement of the two lines is unitary.
Thus the exact-cost normality used in (29) holds without an additional singular-list hypothesis.

### Weighted minimum and endpoint attainment

The companion pair gives a nonempty isometric class.
A bound on the maximum cost bounds both operator norms, and convergence of a subsequence of unit normals preserves the equality and isometry conditions via the corresponding projections.
Together with the closed characteristic and rank conditions this proves compactness of bounded sublevels in both classes.

The multiplicities at both real circle points are even by the root product and parity of \(d\).
Taking the smaller common multiplicities gives a real reciprocal \(W\) of even degree and constant one.
For \(0<t<1\), cancellation leaves \(tP_0^2+(1-t)Q_0^2\) strictly positive after removing its phase on the circle.
The inner half is conjugation invariant, and the leading coefficient of \(K^2D_0D_0^*\) gives \(K^2D_0(0)=1\).
Integration gives \(K=e^{J_t}\) even with the removed zeros restored.
In degree zero the remaining factor is one.
The pointwise common majorant at equal weights costs the additional factor \(\sqrt2\).
The weighted identity itself suffices for (22).

An isometric restriction extends to a unitary of determinant one, giving (25) from (16) with a single normal \(v\).
At a node of multiplicity \(l\) in \(C\), both targets vanish to order at least \(l-1\), so the common factor makes \(D/C\) have at most a simple pole.
Taking limits in (24) after multiplying by \(|z-\xi|/|C(z)|\) gives the weighted residue norm even at a removable pole.
Evaluation at zero then gives the lower bound \(e^{J_t}(1-e^{-2J_t})\) before the two Cauchy–Schwarz estimates in (26).
Orthogonality sums the squared projected norms over distinct eigenspaces.
At \(\eta=1\) the common vector in (14) attains the squared bound \(e^{2J_t}Z^2\) by the weighted identity after division by \(|W|\).
If \(J_t=0\) in the interior there are no moving roots, so both targets equal \(W\).

The sum \(\big|\log |P|\big|+\big|\log |Q|\big|\) gives an integrable envelope for \(\log w_t\) off finitely many zeros.
On a compact interior interval the ratio of \(|P|^2+|Q|^2\) to \(w_t^2\) is uniformly bounded there.
This justifies continuity up to the endpoints and interior differentiation.
The affine costs have concave lower envelope \(f(t)=4\sinh^2 J_t\).
At zero the lower bound for \(X(B)\) and the upper bound \(f(t)/(1-t)\) for interior minimizers give the claimed infimum, with the reversed argument at one.
At an interior contact point the affine cost has slope \(f'(t)=X(A)-X(B)\).
An interior maximum equalizes the costs.
A maximum at zero gives \(X(A)\le X(B)\) along the approach, so both are bounded and compactness yields a minimizing limit.
At one the reversed inequality works.
This proves the minimax equality without assuming compactness of sublevels of a single endpoint cost.

For \(m(P)>0\) and attainment at one, a moving node coincident with a fixed node increases its multiplicity in \(C\) by one.
The simple-pole condition on \(Q/C\) then forces all copies in \(W_P\).
At a purely fixed node, the residue for \(P/C\) vanishes.
Equality in (20) forces the two sequences of projected norms to be proportional with positive factor and each projected Cauchy–Schwarz inequality to be sharp.
Thus the projected normal vanishes there, and \(Q/C\) is regular.
Conversely divisibility by \(W_P\) permits prescription of the second quotient on every moving line.
For \(m(P)=0\), exact zero cost makes \(A\) unitary by the determinant modulus.
A vector nonzero in each distinct eigenspace can prescribe all the simple residues of \(Q/P\), and the value at infinity fixes the constant.
The same reasoning with exchanged targets covers the other endpoint.

### Unrestricted changes and the Toeplitz test

Every minor in the rank-one pencil is affine by column multilinearity.
The coefficients in the complex combination sum to one after normalization and the denominator has modulus one.
After removal of \(z^{d/2}\) the two values are real, so the relative factor \(i\) eliminates the mixed term and the absolute coefficient sum is at most \(\sqrt2\).
Taking exterior norms, including degree zero, gives the loss \((\log 2)/2\) relative to \(e_{\rm iso}\).
Comparison of \(w_{1/2}\) and \(w_t\) with the pointwise maximum gives the other bounds in (23).

For (27), a \(k\)-plane has an orthonormal basis with at most \(r\) vectors outside the kernel of the difference.
Only those images need expansion.
Projection off the span of one sublist bounds each mixed volume by the product of the two exterior bounds, also for empty or dependent lists.
The coefficient sum is at most \(2^{r/2}\).
Testing the leading right singular plane for each \(k\) therefore bounds \(m(\chi_{T_w})\) uniformly.
The two-circle logarithm has bounded positive part and nonnegative mean in \(z\) for each \(w\) by monicity.
This bounds the integral of the negative part as well, justifying the interchange.
An identically zero slice in \(w\) requires a zero of \(\chi_A\).
For every other slice, including degree zero, the root formula bounds both endpoint logs by its mean plus \(r\log 2\).
The two losses sum to \(3r\log 2/2\), with no invertibility assumption.

For coprime inputs the difference has rank exactly one in the class of rank at most one.
The common nullspace of the \(d-1\) rows contains a nonzero \(x\).
A first dependence among its first \(d\) iterates would yield an invariant nonzero span inside the hyperplane of agreement and hence a common eigenvalue.
The resulting basis gives the required two last columns and identifies that hyperplane exactly.
Equality of the shifted Gram entries is precisely the Toeplitz condition.
Conjugation by the positive square root transports the norm inequalities, and (5) makes each norm bound equivalent to the exterior bound.
A semidefinite solution has common invariant kernel.
Suppose the kernel is nonzero and proper.
If the difference vanishes on it, the restrictions coincide.
Otherwise the full image of the difference lies in the kernel and the quotient maps coincide.
Either would force a common eigenvalue.
Normalization rules out the entire space as kernel, so no singular witness is lost at the exact threshold.
Conjugate averaging preserves the inequalities for the real companions.

### The rational comparison and its limits

I checked the input from v51 with its monic rational normalization.
At each fixed \(t\), coefficient approximation with mesh \(4/\ell\) preserves the prescribed congruence and the simple roots in separate disks.
The transformed polynomial is monic integral, reduces to \(z^d\) modulo two and has constant two modulo four.
Conjugation and reciprocal conjugation preserve the indicated real and circle roots by local uniqueness.
The value \(0<|P(1)|<1\) forces the exact denominator \(\ell\).
Thus clearing coefficients costs \(\log\ell\).
Since \(\mu\sim 1/(64t)\), the prime asymptotic gives \(p_0\sim t\log 2\), so \(p\asymp t\) and \(p\le 2t\) eventually throughout the window.

The neutral roots in the first list lie strictly within the disk of radius \(2\epsilon\) about one.
In the second list \(p\theta_j=o(1)\) uniformly and the chord length is at least \(2p\theta_j/\pi>2\epsilon\).
The real roots are at distance at least \(1-e^{-\mu}\asymp t^{-1}\), much larger than \(\epsilon\).
Normality proves (29), and only the second measure's two units of continuous mass can reduce the atom excess, giving \(\Delta_0\ge d-4\).
The two ratios in the calibration tend to one by the upper bound \(d\) for each.

For both neutral lists the error from direction one is \(1-\cos\phi\le a^2/2\le\cosh a-1\).
Thus the common block costs at most \((d-2)a/2=O(d^{-1/2})\) and contributes rank at most one.
The real blocks contribute rank at most two and add costs of exactly \(\mu,p\mu\) respectively.
The alternative single comparison at depth \(p\mu\) on the real pair gives rank at most one with the larger common bound only.

The comparisons in v51 use distinct tests.
The neutral translation cost is \(O(dp\epsilon\log(e/(p\epsilon)))=o(1)\), and the two radial costs sum to \(O(1)\).
In the mixed trace the even chain length makes all ends odd, while the top remainder coefficients have common sign by (23)–(24) there.
The middle binomial term dominates \(p d^{3p}+O(d^2)=e^{o(d)}\) uniformly in the order.
For the different powers \(4h,2h\), the plateau has length \(9h\epsilon/5\) and height in modulus \(d/2-1\).
The congruent corrections alone give the integral square waves.
On the improving sublevel the inversion bound with \(L=\lceil 2\|U\|_2+1\rceil\) gives total coefficient mass \(O_K(\sqrt d\log^2 d)=o(d)\) for \(h\le Kt\).
The parity subtraction costs at most one pointwise, giving the stated order \(h\sqrt d/t\).
Neither calculation restricts arbitrary complex identifications to chain permutations.

### Original integer inputs and the conditional transfer

At degree at most \(j\), the constant two and the coefficient bounds \(2\binom{k}{i}\) in degree \(k\le j\) give attainment.
Failure of the full gap forces strict drops tending to zero.
Below the stated threshold the leading coefficient and content are units up to sign, zero roots are removable, and a proper factorization would give a lower-degree positive competitor.
The absolute constant term is one by the root product.
Smyth's strict threshold gives reciprocity, hence constant one and even degree since neither fixed point of inversion can occur.
For \(L=\mathbb Q(\alpha^n)\subseteq K=\mathbb Q(\alpha)\) the extensions of any given embedding of \(L\) agree on the modulus of \(\alpha\).
Consequently \(\gamma=N_{K/L}\alpha\) is a unit with \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper subfield would contradict strict decrease even if \(m(\gamma)=m(P)\).

The full powered list is therefore simple and gives an irreducible polynomial of measure \(p\mu\ne\mu\), coprime to \(P\).
Separate diagonalizations justify the simultaneous description with one free complex similarity and the transported common metric.
The last column of \(A_P\) recovers each of the \(d/2\) free rational coordinates up to sign, hence all denominators.
No injectivity of any optimized scalar follows.

Under (31), (23) and (28) take a height bound to the Toeplitz test and then to a rank-one realization.
Doubling the constant suffices for the sum of expansions and the rank bound since \(p\ge2\).
Equation (27) closes the implication with a uniform change of constant.
Rounding \(2C/\log 2\) upward gives an integer exponent for the matrix data.
Reflection commutes with powering because \(\max(1,|x^p|)=\max(1,|x|)^p\).
The singleton costs in (32) add \((1+p)\mu\) and half the total displacement.
This gives (33) after a uniform enlargement, and the ceiling and additive two in (4) are absorbed since \(p\ge2\).
Both tests are sufficient, with no necessity asserted.

At modulus one the error with exponent two in Ked07 is smaller than the main term \(\sim\varepsilon x/\log x\) for each fixed relative interval.
Thus \(p_0\mu\to u\) along shrinking records.
Every window choice tends to infinity and satisfies \((p+1)\mu\le2u+o(1)<4u=(\log 2)/16\) eventually.
Reciprocity and the two end coefficients identify \(F_p=Q\) and \(F_1=P\) exactly in C917 v111.
I checked the first divergence with \(j=b=R=p\), \(j/p=h=1\), \(\mathcal Q=\mathcal L=\{p\}\), \(A_0=1\), \(M_0=(\log 2)/16<(\log 2)/8\) and both corrections one.

In that specialization the unsigned exterior depth is \((p+1)\mu\) and the signed depth \((p-1)\mu>0\) leaves a pole inside the disk for the series of \(nr_n\).
Each negative exterior label has a corresponding positive \(p\)-th power label.
Subtracting the two trace sums and dividing by \(pn\) gives \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\) for Euler exponents \(f_i\) of \(F_1\).
Thus \(a_i=f_{pi}\) is integral and the quotient exponents are \(pa-D_pa\).
Finite support of \(a\) would bound its harmonic transform, contradicting the pole since the reflected coefficients are bounded at each input.

Under a putative bounded difference cost divided by \(p\), at the \(T\)-th occupied index \(N\) there are at most \(2T\) occupied quotient exponents through \(N\).
The radial error divided by \(p\) is \(O((1+2T)^2/p)\), so reflection gives one common variation bound through \(2N\) eventually for each fixed \(T\).
For \(p>2\) the omitted columns use only \(i<N\) there and cost \(O(p^{-1/2}\sum_{i<N}|a_i|)\).
Deleting earlier columns leaves the first nonzero coefficient \(a_N\) unchanged by the constant-one multiplier in v95 (4).
Its bound by a constant times one plus the earlier mass gives bounded mass inductively at each fixed rank.
Only now is the omission negligible.
Thus v110 (2) applies with one rank-independent variation bound.
Its trimmed range from \(2N\) reaches \(N\) once \(\log p\ge2A\) in that estimate.
Choosing \(T\) above the resulting uniform mass bound and then \(p\) sufficiently large contradicts integrality.

This gives (34) with divisor \(p\), since the nonzero difference has measure at most \(H+\log 2\).
Choosing a minimizing prime in each finite window is permitted by the result for every sequence of choices.
The fixed additive losses in (23) vanish after division, and (6) also excludes a bounded subsequence for the two sufficient tests.
The full-space positive map bound (B) of v51 applies at the actual rank and gives the additional conditional implication.
For every \(\lambda>\rho(\Phi)\) the adjoint resolvent gives one metric for all \(T_w=(A+B)/2+w(B-A)/2\) with \(|w|=1\).
In that metric all singular values of \(T_w\) are at most \(\sqrt{2\lambda}\) and all but at most \(r\) are at most \(\sqrt\lambda\).
The determinant slice and passage down to the spectral radius give the stated coefficients even at radius zero.

The negations require, for every \(C>0\), some record with strict failure at every window prime for every permitted witness.
For (28) this is infeasibility at \(b=Cp\), and for (32) and (33) it is a strict excess for every pair of lists or admissible group choices.
For the second test failure means at least one of the two bounds fails for each realization.
For the positive map only realizations meeting the rank cap need fail the spectral bound.
There is no requirement that the selected records shrink.
Failure of a certificate alone supplies no sequence answering G0001.

### Evidence and source limits

I found adequate source evidence for the uses above.
I checked the extracted primary text of [Glebsky and Rivera, p. 305](https://journals.uwyo.edu/index.php/ela/article/download/631/631#page=4), Theorems 2.4 and 2.6 and Corollary 2.5, and the [disk and interlacing arguments in §§4.2–4.3](https://journals.uwyo.edu/index.php/ela/article/download/631/631#page=12).
The necessary inequality is for normal matrices and the attainment statement used here is for unitary matrices with finite multisets.
I checked the extracted text of [Beukers and Heckman, Definitions 2.9 and 3.1](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=6), [Proposition 3.3 and Theorem 3.5 with their basis argument](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=7) and [Lemma 4.2](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=9).
Here \(h_\infty=A,\ h_1=A^{-1}B,\ h_0=B^{-1}\) have product one in that order.
The rank condition gives a reflection even with determinant one, and disjoint nonzero parameter lists suffice despite repetitions within a list.
The invariant-form lemma concerns equality on the whole space and is only a comparison.
The local arguments prove the required matrix facts directly.

I used the recorded source inspections below for the other statements and attributions.
The degree-normalized height issue in Den09, the constant-function endpoint in Smy71 and the duplicated order of integration in Tao11, Theorem 1.7.21, do not enter.
The two nonnegative parts use Theorem 1.7.15.
The forward Weyl product comparison and the rectangular determinant identity have the identifications in C934 v9 and R1943.
The scalar factorization and finite Blaschke calculation are also proved in the candidate.
I did not re-audit entire external proofs, determine priority or repeat the author's literature search.

I matched the pre-assessment proof digests of C926 v51, C933 v35, C917 v214 and v226, C910 v16 and C934 v10 and v15 to the independent findings below.
The first 283 lines of C917 v111 match the digest in R1923.
R1693 concerns the earlier overview and identifies the earlier-mass qualification now explicit in line 53.
The v110 text through line 211 matches the selected revision checked in R1693, whose clarification concerns the separate-measure branch.
The v24 and v26 proof prefixes match R1543 and R1545.
I checked the current v95 coefficient argument directly and used R1648 at that scope.
I used prior coverage of the underlying estimates at the listed interfaces without a new recursive review of every antecedent.
R515 is self-review only.
I checked the norm identity directly and compared R1890.
R1325 covers the equal-weight minimum and separate metric infima, leaving the common-vector optimization to the present review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v53 statement](../../claims/Yin_C_G0926_v53.md#statement) | Entire domain and conclusions, (1)–(6), multiplicities, metric, costs, atoms and arc conventions. |
| [Finding](#finding) | [Damping and grouping](../../claims/Yin_C_G0926_v53.md#damping) | All displacements, phase and depth constraints, comparison at zeros and undamped equality in (7)–(9). |
| [Finding](#finding) | [Exact-cost rank](../../claims/Yin_C_G0926_v53.md#reverse) | Minimum rank under (5), the rounded bounds (10) and the one-pair specialization under exact costs alone. |
| [Finding](#finding) | [Unitary reference](../../claims/Yin_C_G0926_v53.md#proof) | All phases in (11)–(16), cancellation, coincidences, residue signs, determinant, trace and common restriction. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0926_v53.md#counting) | Normal bound, disk and arc conventions, optimal unitary rank, phase offsets and (17) through ties and the cut. |
| [Finding](#finding) | [Logarithmic integral](../../claims/Yin_C_G0926_v53.md#height) | Boundary convergence, signs in (18), mean, oscillation, variance and (6). |
| [Finding](#finding) | [Unitary completions](../../claims/Yin_C_G0926_v53.md#completions) | Existence for every phase, all equality conditions in (20), inverse map (19), arcwise choices and normality. |
| [Finding](#finding) | [Weighted and maximum costs](../../claims/Yin_C_G0926_v53.md#minimax) | Definitions, compactness, (21)–(23) with all endpoint and rank restrictions. |
| [Finding](#finding) | [Common factor](../../claims/Yin_C_G0926_v53.md#factor) | Common circle multiplicities, reciprocal factorization, degree zero, (24) and the pointwise majorant. |
| [Finding](#finding) | [Common normal](../../claims/Yin_C_G0926_v53.md#weighted) | Determinant-one extension, projected residues, (25)–(26) and simultaneous attainment of (22) in the interior. |
| [Finding](#finding) | [Optimization and attainment](../../claims/Yin_C_G0926_v53.md#endpoints) | Continuity, differentiation, concavity, minimax limits and both exact endpoint criteria. |
| [Finding](#finding) | [Rank estimates](../../claims/Yin_C_G0926_v53.md#unrestricted) | Complex pencil, exterior minors, general mixed volumes, slice integrability and constants in (23) and (27). |
| [Finding](#finding) | [Companion criterion](../../claims/Yin_C_G0926_v53.md#toeplitz) | Coprimality, simultaneous basis, Gram conditions, real averaging, kernel and exact equivalence (28). |
| [Finding](#finding) | [Rational example](../../claims/Yin_C_G0926_v53.md#calibration) | All sufficiently large parameters, every window prime, (29)–(30), both limits, separate costs and denominator qualification. |
| [Finding](#finding) | [Arithmetic tests](../../claims/Yin_C_G0926_v53.md#criterion) | Exact record and prime quantifiers, full power, similarity, four equivalent bounds, integer data, sufficient tests and observation rank. |
| [Finding](#finding) | [Consequence and failure](../../claims/Yin_C_G0926_v53.md#transfer) | Uniform divergence (34), subsequences, exact negations, full positive map and limits for G0001. |
| [Finding](#finding) | [Source account](../../claims/Yin_C_G0926_v53.md#sources) | Source identification, roles, local derivations and limits of the selected dependencies and comparisons. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active unrestricted question and scope of this assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and unrestricted alternatives. |
| [Finding](#finding) | [Participation](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Adoption of the common contract and treatment of content. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both completion alternatives, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of that common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC original coefficient requirement and exceptional eigenvalues, as context only. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norm and empty product, extended here to complex singular bases. |
| [Finding](#finding) | [Expansion decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Scope of the convention only. |
| [Finding](#finding) | [C926 v51](../../claims/Yin_C_G0926_v51.md#statement) | Positive map on the full complex matrix space and (B) for arbitrary rank. |
| [Finding](#finding) | [Chain pair](../../claims/Yin_C_G0926_v51.md#companion) | All increasing chains and permutation identifications in (5). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0926_v51.md#criterion) | Strict class, constant, prime interval and the restriction in (A). |
| [Finding](#finding) | [Map and slices](../../claims/Yin_C_G0926_v51.md#proof) | Positive resolvent, exterior bound (8), determinant degree, integral and spectral limit. |
| [Finding](#finding) | [Chain columns](../../claims/Yin_C_G0926_v51.md#coefficients) | Formula (10a) at the equal even chain lengths. |
| [Finding](#finding) | [Theorem 4](../../claims/Yin_C_G0926_v51.md#directions) | Monic rational input, root intervals, degree, window and exact scope of (21)–(22). |
| [Finding](#finding) | [Single denominator](../../claims/Yin_C_G0926_v51.md#rational) | Approximation, monic translate, root control, degree preservation and cost of clearing. |
| [Finding](#finding) | [Window and counts](../../claims/Yin_C_G0926_v51.md#angle) | Prime asymptotic, height bound and corrected count at the separate powers. |
| [Finding](#finding) | [Mixed trace](../../claims/Yin_C_G0926_v51.md#mixed) | Signs, index ranges, common chain length and uniform exponential domination. |
| [Finding](#finding) | [C926 v51 decision](../../claims/Yin_C_G0926_v51.md#decision-mean-square-returns) | Adoption of (B) and Theorem 4 with (A) left open. |
| [Finding](#finding) | [C147 v63](../../claims/Yin_C_G0147_v63.md#metric) | Rank-one determinant ratio and residues of a signed cycle. |
| [Finding](#finding) | [Signed-cycle decision](../../claims/Yin_C_G0147_v63.md#decision-salem-cyclic-padding) | Selection of that calculation only. |
| [Finding](#finding) | [C147 v72](../../claims/Yin_C_G0147_v72.md#minimum) | Equal weights, inner roots, level minus one and residue equality without common circle zeros. |
| [Finding](#finding) | [Separate infima](../../claims/Yin_C_G0147_v72.md#padding) | Individual companion weights and limits when residues vanish. |
| [Finding](#finding) | [Interpolation decision](../../claims/Yin_C_G0147_v72.md#decision-optimal-circle-interpolation) | Earlier minimum and the two separate infima. |
| [Finding](#finding) | [C917 v214](../../claims/Yin_C_G0917_v214.md#costs) | Increasing power coordinates, column companions and rank-one row. |
| [Finding](#finding) | [Exterior volumes](../../claims/Yin_C_G0917_v214.md#metric) | Singular product on orthonormal frames, including degree zero. |
| [Finding](#finding) | [Companion decision](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Selection of the metric calculation only. |
| [Finding](#finding) | [C917 v226](../../claims/Yin_C_G0917_v226.md#statement) | Complex pair height and total logarithmic measure. |
| [Finding](#finding) | [Prime comparison](../../claims/Yin_C_G0917_v226.md#criterion) | Same moving window and unit normalization. |
| [Finding](#finding) | [Pairing decision](../../claims/Yin_C_G0917_v226.md#decision-local-pairing) | Scope of the earlier conditional specialization. |
| [Finding](#finding) | [C934 v15](../../claims/Yin_C_G0934_v15.md#statement) | Radial projection and the two-variable pencil for comparison. |
| [Finding](#finding) | [Projected count](../../claims/Yin_C_G0934_v15.md#angular-cost) | Folded inverse pairs, parity subtraction, distinct objective and admissible corrections. |
| [Finding](#finding) | [Interior logarithm](../../claims/Yin_C_G0934_v15.md#phase) | Boundary sign, simultaneous jumps and normalization in (5). |
| [Finding](#finding) | [Radial increments](../../claims/Yin_C_G0934_v15.md#proof) | Nonnegative log ratios and their means for v51. |
| [Finding](#finding) | [Square waves](../../claims/Yin_C_G0934_v15.md#waves) | Correction products, signed generators and sine coefficients in (12). |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0934_v15.md#support) | Truncated odd inversion in (14) with the smaller sublevel bound in v51. |
| [Finding](#finding) | [Projection decision](../../claims/Yin_C_G0934_v15.md#decision-projected-angles) | Selected comparison and correction results without the integral-pencil lower bound. |
| [Finding](#finding) | [C934 v10](../../claims/Yin_C_G0934_v10.md#arithmetic) | Signed cyclotomic quotients and triangular coordinates in (3). |
| [Finding](#finding) | [Binary precision](../../claims/Yin_C_G0934_v10.md#precision) | Criterion (4) at precision two and the odd-divisor expansion. |
| [Finding](#finding) | [Congruence decision](../../claims/Yin_C_G0934_v10.md#decision-congruent-cyclotomic-corrections) | Unrestricted signed arrays at precision two only. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | Forward product comparison in complex coordinates and determinant exchange. |
| [Finding](#finding) | [Classical identifications](../../claims/Yin_C_G0934_v9.md#origin) | Weyl product inequality in BTY14, Theorem 1.1, p. 94 and Knill v3, Corollary 8, p. 16, at attribution scope. |
| [Finding](#finding) | [Plane calculation decision](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Selection of the unchanged exterior and determinant calculations with the later attribution notes. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space, rank and full coefficient observation. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Threshold and distinction between input and processed data. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full power polynomial with every occurrence. |
| [Finding](#finding) | [Power decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Definition and integral powered lists only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), finite attainment, strict decreases, Smyth threshold, all powers and shrinking records. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected strict-record reduction alone. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, embedding counts, unit and total-measure equality (17)–(19). |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adopted norm descent at self-reviewed scope. |
| [Finding](#finding) | [C917 v111](../../claims/Yin_C_G0917_v111.md#statement) | First limit of (2) under (1), varying minima, growing primes, exponent one and trivial corrections. |
| [Finding](#finding) | [Compressed product](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5) with both prime sets the same singleton. |
| [Finding](#finding) | [Euler list](../../claims/Yin_C_G0917_v111.md#identity) | Trace subtraction, powers, signed depth, surviving pole and infinite support. |
| [Finding](#finding) | [Omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index. |
| [Finding](#finding) | [Difference limit](../../claims/Yin_C_G0917_v111.md#radial) | Exponent count, rank induction, common variation bound and order of choices. |
| [Finding](#finding) | [Prime specialization](../../claims/Yin_C_G0917_v111.md#prime) | Full denominator equal to the growing prime and comparison index one. |
| [Finding](#finding) | [Divergence decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference limit including the earlier-mass qualification. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial removal at constant one. |
| [Finding](#finding) | [Euler decision](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Integral recursion only. |
| [Finding](#finding) | [C917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer estimate (1) with occupied count at most twice the fixed rank. |
| [Finding](#finding) | [Radial decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Uniform endpoint estimate for the actual integral pair. |
| [Finding](#finding) | [C917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflected list and one even interpolant in (2)–(4) through twice the cutoff. |
| [Finding](#finding) | [Reflection decision](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | General radial interpolation only. |
| [Finding](#finding) | [C917 v95](../../claims/Yin_C_G0917_v95.md#lists) | Signed bases, conjugation, depth and empty additional list. |
| [Finding](#finding) | [Coefficient extraction](../../claims/Yin_C_G0917_v95.md#cutoff) | Omission and multiplier (3)–(5) after deleting the earlier columns. |
| [Finding](#finding) | [Coefficient decision](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | First occupied coefficient estimate only. |
| [Finding](#finding) | [C917 v110](../../claims/Yin_C_G0917_v110.md#statement) | One-measure implication (2), constants, depth and trimmed range. |
| [Finding](#finding) | [Power matching](../../claims/Yin_C_G0917_v110.md#powers) | Single prime with logarithmic budget (1) and preservation of labels. |
| [Finding](#finding) | [Single interpolant](../../claims/Yin_C_G0917_v110.md#single) | Application with one measure through twice the occupied index. |
| [Finding](#finding) | [Single-measure decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected implication (2), excluding the separate-measure branch. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, pp. 1–2, probability Haar measure, total logarithm, root formula and circle zeros. |
| [Finding](#finding) | [Den09 scope](../literature/Den09/Yin_U001.md#den09-u001) | Version and exclusion of the normalized-height statement. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | arXiv v2, §7, p. 14, (7.2)–(7.4), strictly inner factors with multiplicities and arbitrary constant phase. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey, §1, p. 2, scalar factor and reciprocal-conjugate pairing for the nonzero branch. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3, modulus one and fixed positive relative intervals without effective thresholds. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the algebraic integer and total product. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | Inspection of pp. 169–175 and the inapplicable constant-function endpoint. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion, Theorem 4.1, pp. 3–4, at two in the rational construction. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict boundary comparison with multiplicities. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15, pp. 200–201, both orders for the two nonnegative parts. |
| [Finding](#finding) | [GR09](../../literature/references.bib) | [Printed p. 305](https://journals.uwyo.edu/index.php/ela/article/download/631/631#page=4), Theorems 2.4 and 2.6, Corollary 2.5 and [pp. 313–315](https://journals.uwyo.edu/index.php/ela/article/download/631/631#page=12), normal disk bound and unitary attainment. |
| [Finding](#finding) | [BH89](../../literature/references.bib) | [Printed pp. 330–332](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=6), Definitions 2.9 and 3.1, Proposition 3.3 and Theorem 3.5 including (3.8)–(3.9), with [Lemma 4.2](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=9) for comparison. |
| [Finding](#finding) | [R1974](Yin_R_G1974_v1.md#finding) | Independent v51 coverage of (B), the determinant slice and Theorem 4 including all window and chain choices. |
| [Finding](#finding) | [R1325](Yin_R_G1325_v1.md#finding) | Independent equal-weight interpolation and separate metric infima only. |
| [Finding](#finding) | [R1316](Yin_R_G1316_v1.md#finding) | Signed-cycle determinant ratio and residue interpretation. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Exterior norm convention and singular product, without lattice conclusions. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Companion coordinates, volume bound and current v111 proof digest for the growing prime. |
| [Finding](#finding) | [R1966](Yin_R_G1966_v1.md#finding) | Independent comparison of the record inputs, moving prime and order of limits. |
| [Finding](#finding) | [R1966 specialization](Yin_R_G1966_v1.md#strict-records-and-the-moving-prime) | Growing prime at exponent one, both corrections one and the full normalization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction only. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All competitors, degree descent and the possible equality in the norm step. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and degree descent. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation rank and retention of the reciprocal coordinates. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full powers and degree-preserving lists. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Classical product and determinant attributions, including their complex matrix scope. |
| [Finding](#finding) | [R1944](Yin_R_G1944_v1.md#finding) | Signed products, odd orders and precision two. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Radial ratios, interior sign, folded angular cost, correction products and inversion bound. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Independent difference proof, earlier-mass qualification, current v110 input and growing-prime branch. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Integral Euler recursion only. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Absolute radial estimate with the actual occupied count and integral leading discrepancy. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection signs, radial compensation and variation bound. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | First coefficient, constant-one multiplier and fixed-rank induction. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate and its trimmed interval, excluding the separate-measure clarification. |
