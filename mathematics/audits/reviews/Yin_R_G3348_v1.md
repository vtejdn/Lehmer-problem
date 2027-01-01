---
author: Yin
---

# Independent review of the leading coefficient at one algebraic point in C1028 v20

## Finding

I found no mathematical gap in (2), its consequence (3), or the intermediate estimate (4) at the source scope stated below.
The argument uses the leading term at one chosen point and allows arbitrary degrees for both the original coefficient field and the nonzero multiplier.
It gives no existence assertion for a quotient of small joint height and makes no decision on either Task.

I completed this review for Sheng Yin at 2027-01-01T14:38 UTC as an isolated Codex reviewer with no role in developing the proof.
I checked the entire working [C1028 v20](../../claims/Yin_C_G1028_v20.md#statement) at SHA-256 `B6844D2761589603F79BE5A1CD6483004D75F5AE813E05AE2D6810932DDF4C8F`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant decisions, earlier review bindings and source evidence for the inputs used here.
I received no proof-development discussion or author defense.
The earlier reviews concern their own inputs, and I checked the changes in field, coefficients and averaging in v20 independently.

### From the leading term to two rows over the field of the chosen point

With probability arclength, removing zeros at zero by a monomial shift allows centered Jensen at radius one.
Boundary zeros have integrable logarithms and contribute zero to the correction, so the root sum retains the logarithm of the leading modulus and all multiplicities.
Using one leading coefficient at every place gives nonnegativity of the absolute polynomial height and hence of \(H\).
When \(\varepsilon=-1\), inverting the quotient negates \(a\), replaces \(\beta\) by its inverse and preserves both heights.
For a constant quotient \(F/G=c\) after this choice, factoring out \(G\) gives \(H=\mathcal M(G)+h(c)\), where \(\mathcal M\) is the absolute polynomial height.
In this case \(a=0\) and \(m=c/\beta\) gives \(\log m\le H+h(\beta)\).

For the nonconstant case I checked the common box of C904 v309 at the actual joint height.
Dividing the columns by the common analytic denominator at each embedding gives a single averaged mass of total at most two, so C147 v310 (2) applies with \(\tau=c e^{-4H}\) to the indices of the first independent rows.
At full rank at least \(s\) of the \(2s\) indices are outside the shift set.
With exterior sum bound \(C\tau s\), concavity and the row determinant bound give mean log modulus at most \(-2sH+(s/2)\log(2Cc)\).
This contradicts the product formula lower bound \(-2sH\) for \(2Cc<1\), including at \(H=0\).
Triangular division on the retained rows, the unit norm bound on each divided column and the finite determinant bound give the signed relation of height at most \(2sH\) over \(K\).
Both rows are nonzero since the shifts are distinct and \(F,G\) are nonzero.
The dimension and log radius are \(O(e^{4H})\), giving \(\log(2s)=O(k^2)\) for the chosen \(k\).

The equal rational functions have the same order and leading term even if a presentation has common zeros.
At \(\alpha\ne0\), the nonzero column factors in the Euler derivative matrix are powers of \(\alpha\), and the remaining Vandermonde matrix on the distinct exponents is invertible.
Thus \(i,j<s\) and \(i-j=a\).
For a row \(P_1\) of order \(r\), its leading coefficient in \(t\) is \(\theta^r P_1(\alpha)/r!\) since \(\theta=(1+t)d/dt\).
Consequently the left factor in (13) is \(j!\) and the right factor multiplying \(m\) is \(i!\beta\).

The degree cutoff gives \(d>10\), and positive measure excludes torsion.
Vou96 gives \(d h_0>2/\log^3(3d)\), so \(T_1h_0\gg C_1J_0^2\log^4(3dJ_0)\) exceeds the right side of (14) uniformly for large absolute \(C_1\).
In the expansion of \((b_l+\theta)^tD_l\), every term of order below \(t\) vanishes at the point by induction.
The surviving coefficients acquire integer factors of modulus at most \((1+sT_1)^t\), while deletion can only enlarge the gaps between surviving blocks.
For \(t<r\) the gap bound forces zero prefixes and hence zero block values, including the case of missing blocks by disjointness.
At \(t=r\) the same expansion removes all costs from the possibly large \(b_l\).
This also covers \(r=0\) with empty induction.
The factorials cost at most \(\log(s!)\) jointly and the factor on the second side costs \(h(\beta)\) by the local maxima with one, including finite primes.
Thus (15) holds with the original box and two distinct sets of coefficient labels.

In a finite Galois extension \(E/\mathbb Q\) containing all the data, the span over \(E\) of the conjugates under \(\operatorname{Gal}(E/K_0)\) is stable, where \(K_0=\mathbb Q(\alpha)\).
Each conjugation moves the entire vector after absorption of \(\beta\) and preserves the equation \(B(\alpha)-mA(\alpha)=0\).
Projection onto pivot columns is an isomorphism on this span, so the unique lifts of the standard vectors are fixed by the subgroup and have coefficients in \(K_0\).
Evaluation of \(A\) is a nonzero linear functional on the span by (15), hence some lift has both evaluations nonzero.
For rank \(p\le2s\), the maximal minors have joint projective height at most \(pJ_1+\log(p!)\) by conjugation invariance and the local determinant bounds.
Each lift uses a sublist of these minors up to signs, zeros and common scaling.
This proves the claimed bound for \(J\) since \(q_0\le2s\), independently of \([E:\mathbb Q]\).

### Sparse values and the first logarithmic mean

Failure of an absolute bound in (4) gives an unbounded ratio and hence (5).
A partition into minimal zero sums has a mixed part since \(A(\alpha)\ne0\).
Row labels handle coincident exponents, and each nonempty selection within one retained row remains nonzero at every embedding when its coefficients move with the point.
Deleting terms cannot increase the local maxima, and the product formula preserves the projective sum under common scaling.
Normalizing a retained coefficient to one makes every local budget nonnegative and gives (6) since \(q\le q_0\).

After shifting the common minimum, the value pair has projective height \(h(m)=x\) and local bounds giving \(x\le J+Wh_0\).
For a gap from \(a'\) to \(a'+b'\), the nonzero prefix at \(\tau\) has log modulus at most
\[
 J_\tau+x+a'\log|\tau\alpha|+b'\min(0,\log|\tau\alpha|).
\]
This follows from the prefix for modulus at least one and the negative suffix otherwise.
Multiplication by \(m\) cannot increase a finite maximum, and the unit condition gives \(\mathbb E\log^+|\tau\alpha|=\mathbb E\log^-|\tau\alpha|=h_0\).
The product formula gives \(b'h_0\le J+x\), proving (7) on summation.
In particular \(W\ge x-J>0\) eventually since \(h_0\le1\).

The ratio \(e^{20k}L/\log x=L^{-9}\) tends to zero and controls the largest log scale since \(10^{2n+1}(k+1)^3\ll e^{20k}\).
The bound \(\log q=O(k^2)\) gives \(q=S_0^{o(1)}\).
The cube argument approximates the \(n\) generators, with error at most \(2nR/M_0\le\eta\) for each shifted exponent after scaling.
It gives \(T^2/\eta=x^{o(1)}=o(W)\), which absorbs the additional rounding error \(T/2\) and gives \(TM_1\le2W\).
The nonempty group with \(b_i=0\) gives \(U(0)\ne0\) by minimality, and the whole row gives \(U(\alpha^{M_1})\ne0\).

At each embedding the log length costs at most \(J_\tau+(2\eta W/T)|\log|\tau\alpha||\).
The mean absolute log radius is \(2h_0\), and the finite cost is bounded by \(J_{\mathfrak p}\) even with negative remainders.
These nonnegative upper bounds control \(h(U(0))\) by \(H_1\).
Jensen and finite Gauss multiplicativity cancel the leading coefficient globally and bound the sum of the root heights by \(H_1\) with multiplicity.
There is no integrality requirement on the new coefficients.

In (8) the excess equals the infinite mean plus the normalized finite sum of \((\operatorname{ord}_{\mathfrak p}(z-1)-1)_+\log\mathrm N\mathfrak p\), by applying the height formula to \(1/(z-1)\).
This gives the required upper bound on the infinite mean.
Counting positive and negative orders of \(z\) gives \(\rho_M(z)\le2h(z)\), and applying the height bound to \(1/z\) controls the mean negative logarithm of \(|\tau z|\).
For relative degree \(b\), the power basis has projective height \((b-1)h(\xi)\).
The fractional ideal calculation in C944 v5 includes the finite maxima with sign \(-\log\mathrm N\mathfrak a\), giving the second inequality in (8) even for a nonintegral generator.

The splitting field in the factorization of \(U\) serves to average the negative parts of the individual factors.
Each embedding of a subfield extends equally often, so a summand for \(\xi\) uses only \(M_\xi=K_0(\xi)\).
The two nonzero evaluations exclude \(\xi=0,\alpha^{M_1}\), and \(\deg U\le T\) gives \(d_{M_\xi}\le dT\).
The successive generators \(\alpha,\xi\) cost at most \(D+2\mu+\log T+2T h(\xi)\) in normalized log discriminant.
Since \(\alpha\) is a unit the finite support of \(z_\xi\) equals that of \(\xi\).
Summation costs at most \(2Wh_0+H_1\) in heights, \(2H_1\) in radicals and \(2TH_1\) in the root-dependent part of the discriminants.
For \(r=\lceil S_0\rceil\), \(S_0^{a_*}TH_1=S_0^{a_*}TJ+4S_0^{-6}Wh_0=o(x)\) also controls \(S_0^3H_1\).
The remaining field term is \(x^{o(1)}\) at most and \(Wh_0/S_0\le2qx/S_0=o(x)\).
This proves (9), with just the constant term needed when \(U\) is constant.

### Transport and the second logarithmic mean

When \(|\log|\gamma||\le x/(4W)\) and \(J_\tau\le x/4\), the negative part in (9) is at least \(x/2\).
The exceptional fraction from the coefficient bound is at most \(4J/x\).
After also discarding the fraction at most \(1/8\) above \(16h_0\), one sign gives at least \(d/3\) embeddings on a tail.
Simultaneous inversion of the point and the variable preserves the field, equation and box, so (7) gives (10) with the positive sign.

If all \(n+1\) indicated intervals were occupied, signed minors of a maximal rank submatrix of a minimal dependent selection give integer coefficients bounded by \((2nR)^n\).
The ratio of successive sizes exceeds \(S_0^9\), which dominates \((n+1)(2nR)^n\), precluding cancellation.
The empty interval includes its upper endpoint and excludes its lower endpoint, giving the strict gap for the omitted terms.
Each retained part is nonzero by minimality and has height at most \(H_2\) since all its exponents lie between \(-x/(h_0S^{10})\) and zero and the mean of \(\log^-|\tau\alpha|\) is \(h_0\).
Since \(H_2/\lambda=100qSJ/x+100q/S^9=o(1)\), the two lower bounds and the common upper coefficient bound remove at most \(d(2H_2+J)/\lambda=o(d)\) embeddings.
On the remaining set of at least \(d/4\) embeddings each omitted part divided by its retained part is bounded by \(e^{2\lambda-12.5\lambda}\) since \(x/(8qS)=12.5\lambda\).
Thus the exact ratio gives (11), and \(u\log|\gamma|\ge x-2\lambda-o(1)\) forces \(u>0\) and \(uh_0\ge x/32\).

For every \(\gamma=\tau\alpha\), both transported values \(\tau(T_A(\alpha)),\tau(T_B(\alpha))\) belong to \(\mathbb Q(\gamma)\) and have heights at most \(H_2\).
Consequently \(\gamma\mapsto\tau z_0\) is equivariant even outside the good set.
Transitivity gives equal fibers, and the product in a fiber of size \(b\) is a unit of degree at most \(d/b\) and height at most \(bh_0\).
If \(b\ge d/10\), its total logarithmic measure is at most \(\mu_0\) in degree at most ten, so its height vanishes.
The cutoff exists by the bounded coefficients of monic polynomials of bounded degree and measure at most one.
Within a fiber the ratio of \(u\)-th powers is a quotient of products of four transported values.
Multiplication over the fiber gives \(buh_0\le4bH_2\) since multiplication by a height-zero number preserves height, contradicting (11).

At least \((d/4)(d/4-d/10)=3d^2/80\) good ordered pairs have distinct images.
Some orbit of such distinct-image pairs therefore has good fraction at least \(1/40\).
The ordered pair generates \(M_2=\mathbb Q(\gamma,\gamma')\), and its embeddings enumerate that orbit once each by extension to the normal closure.
The ratio \(z\) lies in \(M_2\) and differs from zero and one.
Even if the ratios repeat, on the good pairs \(|1-\sigma z|\ll e^{-10\lambda}\), so the mean negative part is at least \((10\lambda-O(1))/40\).

Each generator has degree at most \(d\) at its adjoining step and absolute height \(h_0\), so \(d_{M_2}\le d^2\) and \(\delta_{M_2}\le2D+4\mu\).
The two unit powers cost at most \(2uh_0\) in height and contribute no finite support.
The four transported factors add at most \(4H_2\) in height and \(8H_2\) in radical in this field.
For \(r=\lceil S^2\rceil\), dividing the upper bound by \(\lambda\) gives \(O(q^2/S+q/S^3)+x^{-1+o(1)}=o(1)\), since \(S,D,J,q\le x^{o(1)}\) and \(q=S_0^{o(1)}\).
Both choices of \(r\) eventually exceed four, and the fixed exponent \(a_*\) preserves these estimates under rounding.
This proves (4) without charging the original field in either application.

Finally \(\log(2+T_1)=O(D+k^2)\) enters \(J_1\) through a logarithm of \(1+sT_1\).
Bounding the factorials by powers of their arguments gives \(\log(2+J)=O(k^2+\log(2+D)+\log(2+h(\beta)))\).
Thus \(k\ll e^{4H}\) yields (2).
Under (3) the two additive logarithms are \(o((\log d)^\delta)\), so two successive logarithms give \(4H\ge\log\log\log d-O_{\delta,A}(1)\).

### Source evidence and limits

I found the evidence sufficient for the mathematical uses in v20.
I used the cited local inspections and fixed reviews without reopening the original publications or formal files.
The mathematical bodies of the seven directly cited Claim versions through their final prose newlines match the digests in their selected reviews.
For the common box I used the reviewed shift statement of C147 v310 at (1)–(2) and checked the retained row and minor arguments of C904 v284 used by v309.
The earlier integer and whole-orbit hypotheses in C1028 v8 serve as comparisons and supply no extra hypothesis here.

Den09 supplies the probability normalization, Hay59 supplies centered Jensen including boundary zeros, and Smy08 and BGH21 give the degree and finite-place conventions.
The monic minimal polynomial of \(\alpha\) has total measure \(d h_0\).
The finite Galois statements recorded for Mil22 suffice since the common normal closure is a splitting field also over each intermediate field, and a restriction fiber has the order of its fixing subgroup.
I accepted Vou96 Corollary 2 at statement scope, with its determinant proof and numerical verification outside this review.

For Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, the term \(r^{32^{18}}\) multiplies the normalized log discriminant as well as the degree term.
ND26 U001, Ser26 U001 and R2334 match the digests recorded in R2337.
The substitute covering estimate in ND26 U001 suffices independently of the unverified attribution of the sharper bound on page 7.
The two tests use one Witt point and valuation sets fixed before choosing the tests.
The first family gives decay for the auxiliary polynomials, and elimination bounds the first coordinate so the second family can test the constant one.
The threshold in the range lemma allows arbitrary number fields, and the elementary cases of small height or bounded parameter complete the uniform estimate.

I used the transcription at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` and the selected export comparisons in R2334 at their recorded scope.
The range and vanishing declarations are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
Reliance on the reported build and external checks retains the assumptions on export fidelity, correspondence to that release and the checkers' trusted foundations.
I did not compile the formalization, compare the export directly, replay kernels or independently prove the underlying vanishing theorem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v20 context](../../claims/Yin_C_G1028_v20.md#origin) | I checked the change from an orbit condition to one leading term and the order of differentiation and descent. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v20.md#statement) | I checked (1)–(3), both signs, all orders, the total measure, joint height and unrestricted coefficient and multiplier degrees. |
| [Finding](#finding) | [Point field](../../claims/Yin_C_G1028_v20.md#field) | I checked the hypotheses of (4), the contradiction scales, labelled minimality, local budgets and both span bounds. |
| [Finding](#finding) | [Asymmetric estimate](../../claims/Yin_C_G1028_v20.md#input) | I checked the two bounds in (8), the prime weights and the field dependence. |
| [Finding](#finding) | [Auxiliary roots](../../claims/Yin_C_G1028_v20.md#row) | I checked the rounded exponents, the two nonzero values, the root sum and the separate fields giving (9). |
| [Finding](#finding) | [Offsets](../../claims/Yin_C_G1028_v20.md#offsets) | I checked the exceptional fractions, inversion, common empty interval and transported truncation in (10)–(11). |
| [Finding](#finding) | [Conjugate pairs](../../claims/Yin_C_G1028_v20.md#images) | I checked the fiber products, ordered pair counts, embedding weights and second use of (8) proving (4). |
| [Finding](#finding) | [Leading derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked (12)–(15), the constant case, Euler derivatives, block induction and absorption of the multiplier. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked the subgroup, pivot heights, nonzero evaluation and both final growth estimates. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, the product formula, scalar invariance and nonnegativity in one variable. |
| [Finding](#finding) | [C1028 v8 statement](../../claims/Yin_C_G1028_v8.md#statement) | I compared the prior common value on every conjugate with the one-point hypothesis. |
| [Finding](#finding) | [C1028 v8 cutoff](../../claims/Yin_C_G1028_v8.md#integer) | I checked the choice of the absolute cutoff through degree ten and the earlier sparse hypotheses. |
| [Finding](#finding) | [C1028 v8 scales](../../claims/Yin_C_G1028_v8.md#parameters) | I checked the largest scale and the role of the common exponent box. |
| [Finding](#finding) | [C1028 v8 inputs](../../claims/Yin_C_G1028_v8.md#inputs) | I matched (8)–(9) to the excess and the power basis, including denominators. |
| [Finding](#finding) | [C1028 v8 row](../../claims/Yin_C_G1028_v8.md#row) | I checked how generator rounding and summation over individual fields extend to variable local costs. |
| [Finding](#finding) | [C1028 v8 separation](../../claims/Yin_C_G1028_v8.md#separation) | I checked the dependence by signed minors and the simultaneous gap for both rows. |
| [Finding](#finding) | [C1028 v7 approximation](../../claims/Yin_C_G1028_v7.md#approximation) | I checked the half-open cube and rounding argument with the generators as coordinates. |
| [Finding](#finding) | [C1028 v7 sources](../../claims/Yin_C_G1028_v7.md#sources) | I checked the evidence used for the asymmetric estimate and its two Witt steps. |
| [Finding](#finding) | [C904 v286](../../claims/Yin_C_G0904_v286.md#cut) | I checked the unit gap inequality for labelled terms and for differentiated blocks over the enlarged field. |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) with the finite fractional ideal term and its application to power bases. |
| [Finding](#finding) | [C944 v5 roots](../../claims/Yin_C_G0944_v5.md#minor) | I checked the height sum with multiplicities for nonintegral coefficients, including the empty sum. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) for a general number field and the sign of the discarded finite excess. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the shared shift set, rank contradiction and coefficient height at the actual joint height. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the maximal minor bound (5) and pivot uniqueness for the point stabilizer. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular effect of division on the retained rows and bounds (4)–(5). |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed minors yielding two nonzero polynomials on the same shift set. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I used (1)–(2) for the averaged mass and an arbitrary set of at most twice the shift count. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and integrable logarithmic singularities in Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading modulus and removing zeros at zero. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4, for the centered formula and boundary zeros. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the division by the degree of the primitive minimal polynomial and multiplicities in Sections 1–4. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I matched Section 2, page 4, to integer valuations, residue norms and complex multiplicities. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the 2022 book, pages 42–46, for fixed fields, conjugate orbits and restriction counts. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the hypotheses and normalization of Corollary 2 in the author manuscript, Section 1, pages 1 and 3–4. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the attribution for simultaneous approximation on Lecture 10, PDF page 8, as used in C1028 v7. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I used only the degree weights of the discriminant tower identity in C944 v5. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1 on page 6 for the excess, radical, variable field and integer parameter. |
| [Finding](#finding) | [ND26 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the recorded alternative bound and its effect on the auxiliary height. |
| [Finding](#finding) | [ND26 Witt tests](../literature/ND26/Yin_U001.md#witt) | I matched the two steps to the polynomial tests on pages 8–9. |
| [Finding](#finding) | [ND26 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the exponent on page 10, the uniform constant and the small-height case. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I identified the pinned range and vanishing declarations in Range.lean and Main.lean. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the range specialization, local conventions and degree dependence. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the width and size conditions for the two families. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the order of the quantifiers, decay and the constant test in the transcription. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the reported kernel evidence and the remaining trust assumptions. |
| [Finding](#finding) | [Sut26b](../literature/Sut26b/readme.md#edition) | I checked the recorded release and distinction between the solution and whole-environment exports. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the recorded declaration identifiers and the limits of the reference traversal. |
| [Finding](#finding) | [R2334 range](Yin_R_G2334_v1.md#range-and-input-point) | I checked the prior identification of the number-field instance and threshold for this release. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the recorded simultaneous tests at depth two and their quantifiers. |
| [Finding](#finding) | [R2334 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I used the selected export comparisons with their stated assumptions and limits. |
| [Finding](#finding) | [R2337 covering](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the scope of the substitute covering estimate on page 7. |
| [Finding](#finding) | [R2337 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked uniformity for every number field and the precise reliance on R2334. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I compared the reviewed root sum and relative basis bound with the two uses in v20. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I used the reviewed Gaussian shift bound for the mass and box in C904 v309. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I checked the prior coverage of the shift and determinant estimates at the one-variable height. |
