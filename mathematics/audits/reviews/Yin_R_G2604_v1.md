---
author: Yin
---

# Counting Taylor prefixes under three separate measure bounds

<a id="finding"></a>
## Independent review of C147 v319

At 2026-12-29T07:11 UTC I found the full statement and proof of [C147 v319](../../claims/Yin_C_G0147_v319.md#statement) valid at SHA-256 `E9741E0E9B1B32F46362E0FEE17060B512057E66C2706CF803B7C133A6F7F5AC`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the unassessed candidate and the necessary mathematical passages before consulting the dependencies' decisions and earlier reviews.
The candidate itself points to the integrality qualification in R1593.
I received no proposer discussion or defense.

### Height at the first discrepancy

For two selected representatives the determinant is the difference of the quotients times a power series unit, so its order is exactly \(j\).
When \(j>0\), both integral triples have a nonzero constant vector and the sum of their six costs is at most \(6M\).
This meets the individual integrality requirement in [R1593](Yin_R_G1593_v1.md#finding), even if some numerator or sum has zero constant.
Only the endpoint \(H=j\) of C917 v64 (2) is needed.
I checked it directly from C917 v20 (5) over \(\mathbb Q\).
Each of the three product maxima dominates half the modulus of the determinant, and one dominates half the product of the two row maxima by choosing distinct columns using the sum relation.
The sum of the two row heights is therefore at most the sum of the three product means plus \(\log 8+2\), since the log modulus of the determinant has mean at least \(-1\) after accounting for its initial \(z^j\).
Each row height is nonnegative by its denominator constant, so the bound for either is uniform in \(j\) and in both degrees.
No derivative model, normalized constant or common factor restriction enters.

### Finite presentation

On the rescaled circle the maximum of the two log moduli is even and integrable, including at a common zero.
Reflection of each interior root increases the modulus inside while preserving boundary modulus, and circle roots admit the radial logarithm limit in \(L^2\) by square summability of \(1/n\).
Thus the Poisson construction gives a zero-free holomorphic factor with real Taylor coefficients and value \(e^H\) at zero, and orthogonality on increasing radii gives combined coefficient energy at most two.
This argument works for real rescaled coefficients.

Here \(0<\tau\le1/4\), and C147 v310 (2) allows the set of at most \(2|S|\) independent rows to be chosen after \(S\).
I checked that the weighted choice of stage controls the early translates in integrated mass by \(O(\tau)\).
For later translates, close pairs come from equal or adjacent stages and cost at most \(4\tau v\) in the square, while the other pairs integrate to \(O(\tau^2)\) by the overlap decay in (5).
Dividing the latter bound by \(4\tau\) controls the excess, and truncation loses at most \(\tau/4\) of the integrated cardinality before translation.
This leaves the required box cost and an absolute bound in (3) for the actual rows.

The retained segment has \(r^{-m}\le e\), so independence and rounding give second moment at most \(64e^2v_x/\tau\).
For moment \(V\), comparison with the normalized integer Gaussian at parameter \(1/(1+V)\) costs at most \(1+\log(1+\sqrt{\pi(1+V)})\) in entropy.
There are at most \(|S|\) retained rows in \(S\), each costing at most \(2H+\log D_0+O(1)\).
Outside \(S\), (3) and the row count give \(O(|S|)\) in total with an absolute constant.
Since \(2L+1\ge D_0e^H\), one absolute choice of \(D_0\) gives a strict entropy deficit even at \(H=0\).

For a collision with least occupied difference index \(s_0\), both truncation errors after multiplication start at or beyond \(s_0+j+1\).
Any earlier first nonzero integer output would survive division with magnitude at least \(e^{-H}\).
The corresponding row increases rank because all earlier rows kill the difference vector, and a separation of at least four before rounding is impossible in a single cell.
Shifting down and cutting at \(j\) preserves the congruence and a nonzero initial pair.
As \(B(0)\ne0\), that pair has \(Q(0)\ne0\), including when \(P=0\).
Subtracting a representative of \(s_0\) removes the translation and at most doubles the radius, with coefficient bound \(2L\).

### Counting and scope

One representative per occupied position suffices for both coefficients.
The \(\exp(O(a^2))\) vectors in the padded box allow \(\exp(\exp(O(a^2)))\) labelings.
Each labeling fixes a rational basis of the occupied span, and the values in \([0,j]\cap\mathbb Z\) on this basis determine every occupied exponent by linearity.
The zero vector always maps to zero, including for an empty basis.
Invalid assignments only enlarge the bound, and each admissible pair determines the quotient segment uniquely since \(Q(0)\ne0\).

In any finite list of distinct prefixes the maximum agreement order singles out a member once its prefix through that order is specified.
At order zero the integer numerator and denominator constants lie in \([-e^M,e^M]\), with the latter nonzero.
The positive orders cost at most \(N(1+N)^a\) times the labeling bound.
Since \(a\ll e^{4C_3(1+M)}\), the choice \(K\ge a^2+a+1\) absorbs both powers and permits an absolute \(C_2\) in (1), including for \(M=0\).
Arbitrarily large finite selections would contradict this uniform bound.

Removing the common initial monomial and allowing inversion preserves the three measures and reduced degree.
Two regular reduced pairs of degree at most \(D\) have cross determinant of degree at most \(2\lfloor D\rfloor\), giving the asserted factor two for the possible orientations.
For triples, coprimality in \(\mathbb Z[z]\) excludes a common integer content as well as a nonconstant factor.
Gauss's lemma then gives coprimality over \(\mathbb Q[z]\), so two pairs representing the same quotient differ by a rational scalar whose denominator and numerator must both be units by the joint contents.
The sum fixes the third member.
For the lower bound the squared circle norms are \(q,1,q+1\), and concavity of the logarithm gives the required three bounds.
Different subsets give distinct prefixes and polynomials of degree at most \(N\).
Taking \(q=\lfloor e^{2M}\rfloor-1\) for large \(M\) and then letting \(N\) grow forces an exponent at least \(q\) even with an arbitrary finite prefactor depending on \(M\).

### Evidence and limits

I checked the application of the recorded Den09 convention, Hay59 centered formula including circle zeros, and Hun74 content lemma over \(\mathbb Z\).
For the analytic and Gaussian inputs I checked the indicated source evidence and the applications of positivity, lattice inclusion and change of scale.
I found no outstanding source issue at these interfaces.
I used existing source inspections without rereading the original publications.

The reviewed prefixes of C917 v20, C147 v293 and C147 v310 match the hashes in R1514, R2523 and R2554 respectively.
I relied on R1514 for the underlying disk estimates in v20 and checked the order split and contraction at the endpoint.
The current pre-assessment texts of C147 v199 and C917 v64 do not match the earlier whole-file hashes in R1473 and R1593.
I checked their relevant arguments directly as above and used those findings only for the corresponding mathematical comparisons.
The three-fiber theorem in C147 v317 serves only to compare the joint height hypothesis.
I did not recheck its proof, the unrelated applications in the dependencies, the strategy or task history, or any task for completion.
The construction bounds a segment through the first unequal coefficient and gives no uniform full-circle height or presentation of the whole triples.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v319.md#origin) | Joint versus separate bounds and the finite comparison at first discrepancy. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v319.md#statement) | All quantifiers, both bounds in (1), lower examples, exponent growth, inversion and coprime triples. |
| [Finding](#finding) | [Local presentation](../../claims/Yin_C_G0147_v319.md#local) | Real normalization, (2)–(3), entropy, shifts, rank, truncation through the first difference and initial coefficients. |
| [Finding](#finding) | [Positions](../../claims/Yin_C_G0147_v319.md#positions) | Padding, labeling, rational span, unbounded generators and (4). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v319.md#separation) | Finite selection, order zero, positive discrepancy, radial heights, summation and limits. |
| [Finding](#finding) | [Three fibers](../../claims/Yin_C_G0147_v317.md#statement) | Joint height in the degree comparison only. |
| [Finding](#finding) | [Poisson majorant](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficients, value at zero, boundary roots and square sum. |
| [Finding](#finding) | [Integer entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison at a free positive parameter. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0147_v293.md#rows) | First nonzero row, rounding, second moment and integer entropy bound. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v310.md#shifts) | Universal index set in (2), total mass, threshold and box bounds. |
| [Finding](#finding) | [Gaussian overlap](../../claims/Yin_C_G0147_v310.md#affinity) | Lattice inclusion, perpendicular shifts and scale change. |
| [Finding](#finding) | [Stage selection](../../claims/Yin_C_G0147_v310.md#stages) | Removed and residual masses, geometric weights and (4)–(6). |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0147_v310.md#bounds) | Early translates, close and distant pairs, nonnegative integration. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | Tail, nonempty intersection and translation. |
| [Finding](#finding) | [Radial convention](../../claims/Yin_C_G0917_v64.md#statement) | Means, costs and radius parameter only. |
| [Finding](#finding) | [Two integral triples](../../claims/Yin_C_G0917_v64.md#separate) | Equation (2) at \(H=j\), all three minors, row maxima and individual nonnegativity. |
| [Finding](#finding) | [Product estimates](../../claims/Yin_C_G0917_v20.md#determinant) | Equation (5) over the rationals at the determinant order. |
| [Finding](#finding) | [Radial input](../../claims/Yin_C_G0917_v20.md#radial) | Hypotheses of (12) in the two order cases. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High orders and low-order contraction giving the endpoint estimate. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, probability normalization and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered bounds and circle zeros. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and primitive divisibility. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Kernel positivity and harmonic reproduction for continuous data. |
| [Finding](#finding) | [Gaussian translates](../literature/RS17/readme.md#edition) | Width convention, Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3. |
| [Finding](#finding) | [R1593](Yin_R_G1593_v1.md#finding) | Integrality qualification and extraction of both heights at the common order. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Reviewed determinant comparison in v20, including the disk estimates for (12). |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Comparison of real majorization and Gaussian entropy only. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Review scope for rank selection and the rounded second moment. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Review scope for the shift set, Gaussian estimates and truncation. |
