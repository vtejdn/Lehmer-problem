---
author: Yin
---

# Independent review of logarithmic energy and distances over varying number fields

<a id="finding"></a>
## The two estimates for complete fibers

At 2026-12-29T11:33 UTC I completed the mathematical check for Sheng Yin as an isolated agent outside proof development.
I reviewed the entire [C976 v4](../../claims/Yin_C_G0976_v4.md#statement) before assessment at SHA-256 `F310FD5FD11E5689363AA8FE76D0FD4FA9EB9A9FE80E9A4F25798CEF472E7310`.
I formed and reported my first findings from the submitted text and the relevant mathematical passages before consulting earlier assessments, reviews or source records.
I received no development discussion, drafts or author defenses.
I find (1) and (2) proved for every sequence satisfying the stated hypotheses, with no bound on the field degrees or the orders \(b\).
In (2) the same absolute \(B\) works for each fixed \(0<\delta<1/4\), with the supremum taken separately at each embedding.

### The arithmetic normalization and the three-point estimate

In a splitting field, reduction after scaling to unit coefficient norm gives multiplicativity at each finite place.
The product formula cancels the leading coefficient of each actual polynomial, since the finite local degrees and the embeddings give the finite and infinite parts of its rational norm.
Grouping extensions of a place gives precisely the weights in the statement, counting both embeddings at a complex place.
This proves the height identity with multiplicity even for a degree drop, including a constant fiber.
The constant term one makes both the Jensen mean and every finite contribution nonnegative.
Taking minors of two fibers multiplies the original minors by \(y_i-y_j\) up to sign.
Averaging counts each row \(2(n-1)\) times, hence the finite sum of logarithms of the maximal minors is at most \(\mathbb E_\sigma E_\sigma+2\varepsilon\).
Column zero recovers \(V\), so \(\max(\|U\|_v,\|V\|_v)\le\|P_0\|_v\Delta_v\) since both factors are at least one.
The coefficient of degree \(b\) in \(P_0-P_i\) gives \(\sum_f\log^+|y_i|_v\le F_0+F_i\).
This proves (3) without using the discreteness argument for bounded degree.

Distinct parameters and coprimality rule out a common zero of any two fibers.
The reflected factors and Fejér mean in C345 v991 give its (6) for complex coefficients.
In its (8) the differentiated analytic kernel costs \(O(1/s)\) at depth \(s\), and each disk factor costs \(O((1-|\alpha|)/s)\) after radial averaging, summable by Jensen.
For the diameter endpoints the third fiber has both interpolation coefficients of modulus at most one.
The leading term of the endpoint determinant has modulus \(Db\) in degree \(b\), canceling the factor \(Db\) in the logarithmic estimate before iteration.
This gives (9) there with an absolute constant, including a possible constant fiber.

The largest negative logarithmic part is at most \(N\), so bounding \(\log(1+M+N)\) by \(M+N/6+O(1)\) proves (4).
A uniform triple contains each index with probability \(3/n\) and each unordered pair with probability \(6/(n(n-1))\).
Thus (5) follows with coefficient \(1/2\) on \(Z\) in the bound for \(X\).
For the chosen triple, a point outside the two unit disks adds no negative logarithmic part to the anchor pair.
Inside either disk the bound \(1+D\) suffices even for an anchor itself.
Using \(z_0=0\) and \(Z\le2A+12\mu-2E\) then proves (6).

### The single embedding and the return to all embeddings

Under (7), (5) bounds \(E\) above and the lower limit bounds it below eventually, so we may extract \(E\to e\ge0\).
The retained points therefore lie in an absolute disk by (6).
The discarded fraction is at most \(\mu/\eta\) and the discarded sum of measures is at most \(n\mu\).
Consequently their incident pairs contribute \(o(1)\) to the positive logarithms, sufficient for a lower bound on the retained energy.
For a fixed lower truncation the diagonal contributes \((\log r)/|\mathcal A|\), and the ratio \(n(n-1)/|\mathcal A|^2\) tends to one.
Weak convergence on the disk followed by monotone convergence from a constant upper bound gives \(\mathcal I(\lambda)\ge e\ge0\), absolute integrability and absence of atoms.

The rounded sample size \(p=\lfloor\eta^{-1/2}\rfloor\) tends to infinity, is at most \(\sqrt n\) and gives total measure at most \(p\eta\).
The grid has \(O(\sqrt p)\) cells, so rounding changes their masses by a total \(O(p^{-1/2})\) and respects the available counts.
Two separated support neighborhoods supply separated partners for the sample.
At \(J=b\) the Wronskian starts at \(bz^b\), giving the radial mean bound \(\log b-1\) on the required annuli.
In the contact estimate the largest disk mass bounds the fraction of active summands pointwise, and conditional concavity controls the remaining derivative terms.
One fixed truncation makes the coefficient in the annular iteration at most \(1/2\).
Only then does the truncation shrink slowly enough to approximate potentials uniformly, using the common \(\log|x|\) asymptotic outside large disks.
For the shrinking disk mass \(\beta\to0\), depth \(b^{-1}\exp(-1/\sqrt\beta)\) gives mean loss \(O(\sqrt\beta+\beta\log(1/\beta))\) and permits a radius avoiding all poles.
The constants here may depend on the extracted law, while the initial disk radius \(R\) is absolute.

Write \(\nu\) for the image law and \(I\) for the logarithmic pairing with the sign in v4.
For each input, compactness bounds the positive parts and Jensen bounds the image potential below by \(-q\), ensuring mutual integrability even against \(\nu\).
Circular smoothing increases the kernel, so \(0\le q+I(\nu,\lambda)\le o(1)\).
The Gaussian calculation for a real measure of mass zero gives
\[
 -q\le I(\nu,\nu)\le 2I(\nu,\lambda)-\mathcal I(\lambda)
                       \le -2q-\mathcal I(\lambda)+o(1).
\]
Since \(q\ge b\log\rho=o(1)\), this forces \(e=\mathcal I(\lambda)=0\), \(q\to0\) and \(I(\nu-\lambda,\nu-\lambda)\to0\).
Every fixed circle of positive radius has finite self and mutual integrals by circular truncation.
Cauchy–Schwarz for the negative pairing on differences of probabilities therefore passes the potential lower bound to the circle tests of \(\lambda\).
Decreasing the circle radius proves (8) for every fixed center without any further extraction.

Every subsequence satisfying (7) admits this argument, hence \(E\to0\) there.
A violation of uniform decay of \(E_+\) where \(\mu+\mu_0\le s\) would give a sequence satisfying (7).
On the complement, (5) bounds the contribution by \(2A\varepsilon/s+6\varepsilon\).
The lower bound \(\mathbb E_\sigma E_\sigma\ge-2\varepsilon\) controls the remaining negative part.
Now (3) gives \(\gamma\to0\), and averaging (6) for each index gives a common height bound because \(\mathbb E_\sigma\mu_i\le\varepsilon\) for every \(i\).

### Deletion and limits

The discarded fraction tends to zero, so the full empirical laws have the same projective limit.
Distinctness gives \(d_{k+1}>0\) even at a point of the sample, and continuity of the order statistics on the compact projective line permits maximizing targets.
If their \((k+1)\)-st distances approached zero along a subsequence, compactness away from the diagonal would force mass at least \(\delta\) at a limiting target, including infinity.
Thus a finite truncation suffices along the extraction, and uniform continuity handles the moving target.
Replacing the retained sum by all truncated positive parts gives an upper bound even when some distances exceed one.
For \(|x|\le2R\), (8) and \(d\le2\) bound the limiting integral by \(\log 2+\log(2R)+\log R\).
For the remaining targets, including infinity, \(d\ge1/(2R)\) on the support.
This proves the subsequential upper bound \(B=\log(4R^2)\).

For unit lifts the determinant identity gives the ordinary triangle bound \(d(p_i,p_j)\le2d_j\) for every cross pair.
The summands \(\log(2/d(p_i,p_j))\) are nonnegative, so even one orientation of the cross pairs covers \(k\) copies of the retained positive parts.
The full ordered sum counts each logarithmic norm \(2(n-1)\) times.
Division by \(kn\) and (6) give the claimed bound with factor \(\delta^{-1}\).
The exceptional contribution is therefore \(O(\delta^{-1}(a_n/(\sqrt{a_n}+1/n)+a_n))=o(1)\) for fixed \(\delta\).
Any failure of the uniform upper limit on the complement would contradict the preceding extraction under (7).
These arguments also allow \(\varepsilon=0\) and ties among positive distances.
They do not justify (2) for arbitrary \(\delta_n\to0\) or yield an estimate from the height of only one factor.

### Sources and limits of the review

After the initial findings I checked the relevant decisions and coverage in [R2643](Yin_R_G2643_v1.md#finding), [R2644](Yin_R_G2644_v1.md#finding), [R2646](Yin_R_G2646_v1.md#finding) and [R2318](Yin_R_G2318_v1.md#finding).
I accept the recorded height, Mahler measure, Jensen and compactness inputs at the scopes below.
The height normalization comes from BGH21 and Smy08, avoiding the separate height issue in Den09.
The centered formula in Hay59 suffices after removing powers at zero and includes boundary zeros.
The records for CGHR23 and FMT24 identify the method and sign convention, with the estimates and sign proved locally.
I found no unresolved source issue for these uses.
I did not newly inspect external originals or re-audit their proofs, check unrelated conclusions of the earlier claims, verify the development history or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v4 statement](../../claims/Yin_C_G0976_v4.md#statement) | All sequences, complete fibers, varying fields and orders, ordered energy, heights, targets and fixed deletion fractions in (1)–(2). |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0976_v4.md#finite) | Root heights, minor inequality, ordered pair counts, coefficient bounds and (3). |
| [Finding](#finding) | [Triples](../../claims/Yin_C_G0976_v4.md#triples) | Absolute constants, triple averages, anchor pair and the zero parameter in (4)–(6). |
| [Finding](#finding) | [One embedding](../../claims/Yin_C_G0976_v4.md#energy) | Extraction under (7), discarded pairs, sample, order \(b\), signed energy, circle tests and (8). |
| [Finding](#finding) | [Embedding averages](../../claims/Yin_C_G0976_v4.md#averages) | Uniform positive parts, exceptional contribution, mean absolute energy and both other conclusions of (1). |
| [Finding](#finding) | [Deletions](../../claims/Yin_C_G0976_v4.md#deletions) | Ordered distances, moving targets, infinity, truncation, absolute bound and exceptional embeddings in (2). |
| [Finding](#finding) | [C975 v1 distance](../../claims/Yin_C_G0975_v1.md#statement) | Maximum norm, projective representatives and ordering convention. |
| [Finding](#finding) | [C975 v1 identity](../../claims/Yin_C_G0975_v1.md#discriminant) | Unit lifts and the determinant identity with the complex triangle inequality. |
| [Finding](#finding) | [C975 v2 height](../../claims/Yin_C_G0975_v2.md#height) | Formula (2) for arbitrary nonzero polynomials, with local degree weights and constants. |
| [Finding](#finding) | [C976 v1 minors](../../claims/Yin_C_G0976_v1.md#minors) | Minor calculation and comparison with the discrete finite cost. |
| [Finding](#finding) | [C976 v1 diameters](../../claims/Yin_C_G0976_v1.md#diameters) | Complex hypotheses for the triple estimate and the lower truncation in (4). |
| [Finding](#finding) | [C976 v1 image comparison](../../claims/Yin_C_G0976_v1.md#energy) | Single embedding through the signed inequality and comparison with the bounded-degree summation. |
| [Finding](#finding) | [C345 v991 coefficients](../../claims/Yin_C_G0345_v991.md#coefficients) | Reflections and the centered first coefficient estimate (5)–(6). |
| [Finding](#finding) | [C345 v991 annulus](../../claims/Yin_C_G0345_v991.md#annulus) | Radial monotonicity and the analytic and disk factor integrals in (8). |
| [Finding](#finding) | [C345 v991 diameter](../../claims/Yin_C_G0345_v991.md#triple) | Interpolation, Wronskian and iteration in (9) at initial coefficient one. |
| [Finding](#finding) | [C345 v991 sample](../../claims/Yin_C_G0345_v991.md#sample) | Compact truncation and grid rounding in (11)–(12) for already bounded labels. |
| [Finding](#finding) | [C345 v991 derivatives](../../claims/Yin_C_G0345_v991.md#orders) | Separated partners and (13)–(15) only at \(J=b\). |
| [Finding](#finding) | [C345 v991 contacts](../../claims/Yin_C_G0345_v991.md#contacts) | Vanishing disk masses and conditional logarithmic averaging in (17)–(18). |
| [Finding](#finding) | [C345 v991 radii](../../claims/Yin_C_G0345_v991.md#radii) | Fixed iteration, moving truncation, pole avoidance and the smoothed mean in (19)–(20). |
| [Finding](#finding) | [C345 v991 energy](../../claims/Yin_C_G0345_v991.md#energy) | Integrability, Gaussian sign, comparison and fixed circle tests (21)–(25). |
| [Finding](#finding) | [C345 v991 sources](../../claims/Yin_C_G0345_v991.md#sources) | Analytic input scopes and method attribution. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | arXiv v5, §2, p. 4, local degree weights and absolute height in any containing field. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, §1, degree divisor, extension invariance, zero and multiplicities. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv v1, §1, pp. 1–2, Haar probability and the one-variable root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, §1.2, centered (1.2) and boundary zeros. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Notes of 4 January 2018, Proposition 7.2.4, printed pp. 64–65, weak compactness on a closed disk. |
| [Finding](#finding) | [CGHR23 method](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | Recorded differentiated Poisson–Jensen method in §4, pp. 154–155 and dependence on initial values on p. 152. |
| [Finding](#finding) | [FMT24 sign](Yin_R_G1530_v1.md#source-completeness-and-review-limits) | Recorded reciprocal logarithm and absolute integrability on pp. 685–686 and in Remark 3 on p. 695. |
