---
author: Yin
---

# Independent review of the spectral gap from minors of order at most 1024

## Finding

At 2027-01-01T20:55 UTC I found no mathematical gap in the [statement and complete argument of C1039 v3](../../claims/Yin_C_G1039_v3.md#statement), including both examples.
The spectral alternative holds with \(\delta=\min\{10^{-7},\delta_1\}\) for the stated connected matrices of order at least three, uniformly in the size and entry field.
The extra integrality of the characteristic coefficients gives the total measure alternative for every permitted coefficient field.
The value of \(\delta_1\) comes from the existence theorem in C1039 v1.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the assigned working file, the objective, the points to test and the main agent's startup facts.
I reviewed `mathematics/claims/Yin_C_G1039_v3.md` at SHA-256 `F769913E89B03815337E98638627AB92DEF98A7D2F679C9183DAC166216BCAFC`.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld.
I then checked the v1 decision, the two cited findings and the source evidence at their actual uses.
I received no proof-development dialogue or author defense.

### Fixed inputs and applicability

The SHA-256 of C1039 v1 including its [selected decision](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) is `A031559F97EA5B22165B5CDCCBCC2373A54FD2841C369098DD9FF5E18A22C2B6`.
The bytes through the last mathematical line with its terminating LF have SHA-256 `9FD38B7E8D0D280F24B2D6E1BBD3005F3A04EA37169C989952D93304AF0D4A43`.
This matches the inputs of [R3442](Yin_R_G3442_v1.md#finding) and [R3443](Yin_R_G3443_v1.md#finding).
Both findings cover the uniform gap (1) of v1, including its moment estimates, reduction to chordless cycles and compression.
I rely on that reviewed theorem for the two applications with all principal minors integral.
I rechecked the local calculations used from v1 and the changes in v3.
A fresh review of the entire proof of v1 lies outside this finding.

I checked the cited local source evidence at `fe88bf32525f5681d2ba87e8424fb9c196d1f4b5` and accept the statements at the passages bound below.
Mil22 records the separability, conjugate and fixed field statements in characteristic zero.
Bin22 supplies the finite real symmetric spectral theorem and Rayleigh extrema.
Den09 gives Haar probability and the natural logarithm.
The explicit root sum follows in its local audit from the centered formula (1.2) and boundary analysis in Hay59.
This use avoids the malformed general display recorded there.
I checked applicability from those records without a new review of the original source proofs.

### Embeddings and total measure

By successive separable adjunctions the number of extensions of each embedding equals the relative degree.
Thus restriction preserves maxima and uniform averages, with both members of every complex pair counted.
Each embedding of the smaller field indexes a factor repeated once for each extension, so taking the corresponding power and using additivity gives (3).
The determinant substitution gives a reciprocal polynomial of degree \(2n\) with both end coefficients one.
Under the extra hypothesis its coefficients are integral over \(\mathbb Z\), and the product over embeddings is fixed by the Galois group of a normal closure of \(K\).
Its rational algebraic integer coefficients belong to \(\mathbb Z\).

Realification preserves the norm, and testing orthogonality also against \(iw\) in each invariant eigenspace recovers the complex orthogonal decomposition.
Restrictions from \(KL\) reach every embedding of either field, so the real roots of the conjugate characteristic polynomials attain maximum absolute value \(R(A)\) even for incomparable fields.
After stripping powers of \(z\), the polynomial is analytic across the closed unit disk and nonzero at zero.
Adding the interior corrections \(\log(1/|\alpha|)\) to the logarithm of the center modulus gives \(\log|c|+\sum_\alpha\log\max(1,|\alpha|)\) with multiplicities and integrable boundary logarithms.
Each quadratic contributes zero through \(|\lambda|=2\), including the repeated roots, and contributes \(\operatorname{arcosh}(|\lambda|/2)\) above it by the larger modulus.
One extremal factor therefore suffices for (2), and nonnegativity gives the zero criterion without division by degree.

### Local arithmetic and minimality

Conjugation exchanges opposite entries under every embedding, hence commutes with embeddings on the whole entry field.
The integer norm of a nonzero algebraic integer gives a nonnegative mean log modulus and lower bounds of one for both absolute moments of orders one and two.
These conclusions apply to squared edge moduli even when the entries have denominators.

I checked the cycle induction of v1 on each prescribed vertex set.
Removing the shorter terms from the determinant and accounting for the common sign of the full cycles gives their integral sum.
For distinct full cycles a differing successor and the return path of length at most \(k-2\) in the other cycle remove a shorter cycle from the union.
The balanced remainder decomposes into cycles and has fewer than \(2k\) edges, so at most one full cycle remains.
This places mixed products in the span of one and the full products over the ring generated by the sum and shorter products.
Multiplying the sum by one product and subtracting the mixed products handles its square, also for the sole transposition.
Reduction by monic equations makes this span finitely generated over \(\mathbb Z\), and the multiplication matrix on a generating list has the nonzero generating column as eigenvector.
This proves integrality, including the ring closure used here.
Loops start the induction and splitting at repetitions handles all walks on the set, regardless of connectivity.
Each summand in \(|(H^2)_{ij}|^2\) closes through \(i,k,j,l\) and uses at most four vertices.
Diagonal phases telescope on every closed walk.

For \(2<\rho<2+\delta\) one has \(0<\eta<4\cdot10^{-7}+10^{-14}<10^{-6}\).
Compression at each embedding bounds all submatrix norms by \(\rho\).
An expanding component of a disconnected minimal \(H\) would be a smaller witness.
For order one or two, connectedness of \(A\) permits enlargement to a connected triple retaining expansion and having every minor required by v1.
Every embedding of each smaller entry field extends to \(L\), so v1 excludes this triple.

If \(s=0\), positivity of \(Q\) bounds the off-diagonal squared moduli in column \(i\) of \(H^2\) by \(\eta(4+\eta)<1\) at all embeddings.
Their integrality forces \(H^2e_i=4e_i\).
At an expanding embedding the eigenvector equation for \(H^2\) then forces \(v_i=0\), so deleting \(i\) preserves the nonzero eigenvector on the remaining coordinates with the same eigenvalue of \(H\).
This contradicts minimality.
For \(s\ne0\), the lower bound \(\sigma s\ge-\eta\) gives \(1\le\mathbb E|\sigma s|\le4-\sum_j\mathbb E\sigma x_j+2\eta\).
Thus at most three entries occur, counting the diagonal, and in a triple each mean is at most \(1+2\eta\).
The second derivative \(1/v^2\) on the segment from one to \(v\) gives (5).
With \(M=5\) and nonnegative mean logarithm it bounds the mean square deviation by \(50(2\eta)<1\), forcing \(x_j=1\) by the norm of \(x_j-1\).

Every chord endpoint already has two distinct cycle neighbors, so the squared chord modulus is one.
The opposite closing edges therefore cancel exactly in multiplying the two shorter products.
If all chordless cycles have length at most \(1024\), induction and permutation expansion give integral minors of every order in \(H\).
The connected \(H\) now satisfies all hypotheses of v1, which contradicts \(2<R(H)\le\rho<2+\delta_1\).

### The long cycle and its attachments

For \(\ell>1024\) the \(803\) indices from \(-401\) to \(401\) are distinct.
The positive edge gauge used before proving unit moduli is chosen separately at each embedding and used only in the quadratic forms.
The support and its neighbors stay on the path, so odd length causes no sign conflict.
The tent has squared norm \((2T^2+1)/(3T)\le2T\) and energy \(2/T\).
Subtracting the alternating form doubles both edge contributions and cancels the diagonal.
With \(T=400\) and \(\rho-2=\eta/(\rho+2)\), the right side of (6) is bounded by \(200\eta+0.005<0.0052\).

For \(t=\sqrt{\sigma x}\), the norm of \(x\) gives \(\mathbb E\log t\ge0\), so every summand on the left is nonnegative.
If \(x\ne1\), (5) with \(M=\sqrt5\), the identity \(\sigma x-1=(t-1)(t+1)\) and the norm of \(x-1\) give \(\mathbb E t-1\ge1/[10(1+\sqrt5)^2]>1/110\).
The centered edge alone would contribute more than \(2(399/400)/110>0.018\).
With unit edges, averaging the two squared image norms cancels the diagonal cross terms, including at the support boundary.
The two-step energy is at most four times the one-step energy by squaring a sum of two differences.
Thus each centered squared diagonal modulus is at most \(800\eta+8/400<0.0208\) at every embedding and vanishes by integrality.

The unitary shift gives \(D^*D=DD^*=4I-C^2\) by multiplying out, and \(C\) commutes with \(D\).
Testing \(H\) on \((x,0)\) gives (7), with the output at \(j+1\) giving exactly the difference in (8).
If \(B=0\), connectedness leaves \(H=C\) of norm at most two.
Each nonzero row of \(B\) has at most three positions and every occupied entry has unit modulus at all embeddings by the triple at its cycle endpoint.

On a proper arc the recursion \(w_{j+1}=w_j\bar a_j\) now stays in \(L\) with all conjugate moduli one.
It transforms \(D\) to \(W^*DW\) and \(B\) to \(BW\), preserving (7).
For odd \(\ell\) the step of two gives one cycle of length at least \(1025\), and for even \(\ell\) both cycles have length at least \(513\).
The longest test for the support of a row spans ten steps between zeros and hence only twenty consecutive original edges.
This makes every active difference ordinary in one gauge.

The linear extension in (9) adds energy \(|z|^2/p\) and squared norm \(|z|^2(p-1)(2p-1)/(6p)\) by summing squares.
A largest gap has at least \(171\) steps.
At either endpoint, if the other gap has at least two steps, the ramps of lengths four and two isolate that endpoint, also for a singleton.
Their squared norm including the center is \(17/8\), giving the impossible bound \(1\le3/4+6\eta<1\).
Every occupied cycle thus has at least two positions, forcing a single occupied cycle, and the unit gaps at both ends leave two or three consecutive positions.
For three positions the conjugate outer values and zero middle give squared row value four, energy \(5/2\) and squared norm \(15/4\).
This violates (7) since \(5/2+10\eta<4\).

For two positions the equal values give energy \(1/2\) and squared norm \(15/4\), so the squared row sum is at most \(1/2+10\eta<1\).
The same gauge works at every embedding.
The cross term closes via the two transformed edges of weight one and the outside vertex, so the squared modulus is integral by a four-vertex walk and its reverse.
Vanishing forces opposite coefficients.
The transformed row of \(D\) at \(i\) has signs \((-1,1)\), and multiplication by \(W^*\) gives exactly \(q=b'_{i+1}\bar w_i\) in (10).

### Completion on the selected coordinates

Two rows selecting the same \(i\) would give \(i-1\) four neighbors.
Conjugating at the outside vertices by the phases \(q\) multiplies the corresponding rows by \(\bar q\), giving \(B=JD\) with distinct selected coordinates.
The arc through \(i+202\) fits without repetition and \(w_i=1\) preserves the leading difference.
The one-sided vector has squared norm \(1+99\cdot199/600=33.835\).
Its differences are one at \(i\) and \(-1/100\) at the next hundred even offsets in the transformed coordinates, giving \(\|r\|^2=1/100\) and \(r_i=0\) after transport.

Selection yields \(\|JDx\|^2\ge1\), so \(y^*Qy\le1/100+100\eta\).
The inequality \(Q^2\le\rho^2Q\) controls the lower block of \(-Qy\), which is \((JC+EJ)Dx\) by commutation.
Since \(\|JC+EJ\|\le2+\rho\), the bound in (12) is less than \(2.0000001\sqrt{0.0101}+4.0000001/10<0.601<0.61\).

At an unattached vertex or at an attached \(v_j\) with \(C_{ji}=0\), the coordinate equals a single entry of \(E\) and has integral squared modulus.
For neighboring \(j,i\) the path from \(v_j\) through \(i,j\) to \(v_i\) has product \(D_{ji}C_{ij}\overline{D_{ij}}=-C_{ji}^2\overline{C_{ji}}=-C_{ji}\).
Closing with \(E_{v_i,v_j}\) gives the negative of one cross term, with reversal giving the other up to the same sign.
A zero closing entry gives zero directly.
Thus the squared modulus of each coordinate is integral and smaller than one at every embedding, proving vanishing on the selected columns.
The range of \(J^*\) is the span of the selected coordinate vectors, giving \(EJJ^*=-JCJ^*\).
It removes every edge from an unattached vertex to an attached one, and connectedness gives \(JJ^*=I\).
Compression by \(\operatorname{diag}(I,J^*)\) now gives the blocks \(C,D^*J^*,JD,-JCJ^*\) even for a proper selected subset.
The larger Hermitian matrix squares to \(4I\) by the two shift identities and commutation, contradicting expansion.

### The two examples and the scope of the bound

The three paths have \(3h-1\) vertices and every simple cycle of length greater than two uses two complete paths of total length \(2h\ge1026\).
Hence all required small minors are sums of signed matching products.
Endpoint expansion gives (13) since each transposition has product one and negative sign.
The choices of transposing neither endpoint, one endpoint, both on the same path or both on distinct paths have counts \(1,6,3,6\).
The residual interiors give \(X^2p^3-6Xbp^2+3cp^2+6b^2p\).
Each longer cycle contributes the negative of its weight times the remaining \(p\).
The products \(\bar q,-\bar q,-1\) and their reversals sum to \(-2\), giving \(+2p\) and integral coefficients.
The first two paths alone have even order and determinant equal to an integer minus \(6/5\).
After gauging the initial tree, the test has squared norm \(29/8\) and quadratic form \(15/2\), giving \(2(29/8)-15/2=-1/4\).
Expansion therefore gives positive total measure already over \(\mathbb Q\).

For the diamonds, traversal of a joining edge forces the other joining edge at that diamond and a single internal path.
A local cycle has weight \(-1\), and the nine vertices using all \(u_j\) give a bare odd cycle with two positive permutation signs and determinant \(6/5\).
Whenever a global cycle survives at most two deletions, all endpoints remain and some diamond has both internal vertices.
Fixing that diamond for the deletion set makes the exchange a fixed-point-free involution on the global cycle terms.
The unused internal vertices are forced fixed points, so the power of \(X\) and permutation sign agree while the weights cancel in either orientation.
The orthonormal sum and difference vectors split the matrix into three paths with squared edge moduli \(2,1,2\).
The determinant recurrence gives \(X^2-2\), then \(X^3-3X\), then \((X^2-1)(X^2-4)\).
Both embeddings have norm two and the quadratic root calculation gives zero measure directly.

The first example separates local minor integrality plus integral characteristic coefficients from integrality of all minors.
The second shows that characteristic polynomials after up to two deletions can miss even an order-nine obstruction.
All traces \(z+z^{-1}\) in the norm construction are real.
A lower bound for the sum of factor contributions leaves the contribution of any prescribed factor uncontrolled.
No realization of arbitrary shrinking strict records with these minors and controlled total measure is established.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Use of the earlier theorem](../../claims/Yin_C_G1039_v3.md#origin) | I checked which submatrices require the full hypothesis of v1. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G1039_v3.md#statement) | I checked the quantifiers, both alternatives, the zero criterion and the two examples. |
| [Finding](#finding) | [Embeddings and measure](../../claims/Yin_C_G1039_v3.md#norm) | I checked the tower recurrence, coefficient norm, realification and total root contributions. |
| [Finding](#finding) | [Products on prescribed sets](../../claims/Yin_C_G1039_v3.md#local) | I checked local walk integrality, the four-index expansion and phase invariance. |
| [Finding](#finding) | [Minimal submatrix](../../claims/Yin_C_G1039_v3.md#rows) | I checked enlargement, exact eigenvector deletion, the moment bounds and all three-entry rows. |
| [Finding](#finding) | [Chords](../../claims/Yin_C_G1039_v3.md#chords) | I checked the chord factor and the recovery of all principal minors in the short-cycle case. |
| [Finding](#finding) | [Long arc](../../claims/Yin_C_G1039_v3.md#arc) | I checked both tent estimates with their constants and boundary terms for either parity. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G1039_v3.md#shift) | I checked the shift identities, inequality (7), the local gauges and formula (9). |
| [Finding](#finding) | [Attached rows](../../claims/Yin_C_G1039_v3.md#attachments) | I checked every gap configuration, both phase tests and the return to the original coordinates. |
| [Finding](#finding) | [Remaining block](../../claims/Yin_C_G1039_v3.md#completion) | I checked the residual bound, four-vertex cross terms, selected columns and isometric compression. |
| [Finding](#finding) | [Three paths](../../claims/Yin_C_G1039_v3.md#theta) | I checked all permutation counts, the nonintegral larger minor and the strict Rayleigh inequality. |
| [Finding](#finding) | [Three diamonds](../../claims/Yin_C_G1039_v3.md#diamonds) | I checked the order-nine minor, cancellation for every allowed deletion and the path spectra. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1039_v3.md#scope) | I checked the real trace restriction and the distinction between a factor and the whole product. |
| [Finding](#finding) | [C1039 v1 (1)](../../claims/Yin_C_G1039_v1.md#statement) | I checked the uniform theorem's hypotheses for the connected triple and for the minimal matrix with integral minors of every order. |
| [Finding](#finding) | [C1039 v1 embeddings](../../claims/Yin_C_G1039_v1.md#norm) | I checked the common extension argument and the multiplicities in the product. |
| [Finding](#finding) | [C1039 v1 closed walks](../../claims/Yin_C_G1039_v1.md#cycles) | I checked the finite module proof on arbitrary prescribed sets, including orders one and two. |
| [Finding](#finding) | [C1039 v1 arc calculation](../../claims/Yin_C_G1039_v1.md#long) | I checked the two identities used with fixed radius and the new quantitative separation in v3. |
| [Finding](#finding) | [C1039 v1 compression](../../claims/Yin_C_G1039_v1.md#compression) | I checked the block calculation with the finite vector and local arithmetic of v3. |
| [Finding](#finding) | [C1039 v1 decision](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I checked the selection of (1), its proof and the two findings at the identified revision. |
| [Finding](#finding) | [R3442](Yin_R_G3442_v1.md#finding) | I verified the earlier proof digest, independent relationship and coverage of the v1 spectral argument. |
| [Finding](#finding) | [R3443](Yin_R_G3443_v1.md#finding) | I verified the earlier proof digest, independent relationship and coverage of the v1 spectral argument. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the book statements on pages 37, 42 and 44–46 used for separability, conjugates and the fixed field. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction of the root sum with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the application of the TIFR electronic edition, Part I, Section 1.2, pages 3–4, formula (1.2), including boundary zeros. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked the use of the finite symmetric spectral and Rayleigh statements in Sections 1–2, pages 1 and 3–4. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the meaning of strict degree minima in (9) solely for the scope discussion. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure convention and unrestricted polynomial domain solely to delimit this intermediate result. |
