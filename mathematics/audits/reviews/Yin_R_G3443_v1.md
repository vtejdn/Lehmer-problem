---
author: Yin
---

# Independent review of the spectral gap for Hermitian matrices with integral principal minors

## Finding

At 2027-01-01T20:18 UTC I found the full argument of [C1039 v1](../../claims/Yin_C_G1039_v1.md#statement) correct under its stated hypotheses.
The gap is uniform in the size and entry field for connected matrices of order at least three, with Hermitian image at every embedding and every principal minor integral over \(\mathbb Z\).
The conclusion for total logarithmic measure applies to the whole polynomial norm over any permitted coefficient field.
The single-deletion construction gives a conditional implication from a supply of shrinking traces.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, the research objective, the points to test, startup facts and the locations of the comparison papers.
I checked the entire working file `mathematics/claims/Yin_C_G1039_v1.md` with SHA-256 `9FD38B7E8D0D280F24B2D6E1BBD3005F3A04EA37169C989952D93304AF0D4A43`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input selections, earlier findings, source evidence and comparison passages.
I received no proof-development dialogue or defense.

### Norm and arithmetic

Hermitian symmetry on the generators of \(L\) gives \(\sigma(\bar b)=\overline{\sigma b}\) for every \(b\in L\).
Realification preserves the norm, and orthogonality to a complex eigenspace for the real inner product implies complex orthogonality by testing also against \(iw\) for each vector \(w\) in that space.
A single adjunction has as many extensions of an embedding as its degree by separability, so passing to any common finite extension preserves the embedding averages.
Restriction from \(KL\) reaches every embedding of either field, even when \(K\) omits matrix entries.
Thus the real spectra obtained from the conjugate characteristic polynomials attain the maximum defining \(R(A)\).

The signed minor sums are integral, so the coefficients of the product over embeddings are algebraic integers fixed by the Galois group of a normal closure and hence rational integers.
Each quadratic \(z^2-\lambda z+1\) is monic reciprocal and contributes \(\operatorname{arcosh}(|\lambda|/2)\) for \(|\lambda|>2\) by its larger root modulus.
For \(|\lambda|\le2\) both roots are on the circle, including the double roots at the endpoints.
The root formula retains \(\log|c|\) for a general leading coefficient \(c\), and here \(c=1\).
All contributions add with multiplicities and without degree normalization, giving the zero criterion and (2) from (1).

In the cycle induction a differing successor gives a return path of length at most \(k-2\).
Removing the resulting cycle preserves balance, and the residual edge count permits at most one more cycle of length \(k\).
This gives closure of the span of \(1\) and the full cycle products under mixed products.
The common determinant sign gives their integral sum, which supplies the squares in the same span, including the single permutation for \(k=2\).
Reduction by monic equations makes the coefficient ring finite over \(\mathbb Z\).
Multiplication on the resulting finite module gives an integer matrix with the nonzero generating column as eigenvector, even for dependent generators.
The argument involves no division by a possible zero entry.
Pairing walks with reversed walks proves integrality of squared moduli of sums, and diagonal phases cancel on every closed walk.
Division along a path of algebraic units is therefore legitimate.

### Moment estimates and minimality

I checked (3) of C904 v271 over \(\mathbb Q\).
For distinct conjugates \(a_i,a_j\) of a number \(a\) of degree \(d\), I obtained \(\mathbb E\log\bigl(|\sigma a_i-\sigma a_j|/(\max(1,|\sigma a_i|)\max(1,|\sigma a_j|))\bigr)\ge-2h(a)\).
Indeed each finite valuation satisfies \(v(a_i-a_j)\ge\min(0,v(a_i))+\min(0,v(a_j))\), and each extension transports the entire ordered list.
For the units used here the difference already has nonzero integer norm.
Reflection in the unit circle gives the disk kernel bound also for one point on each side.
At \(t=1-1/d\) for \(d\ge2\), the diagonal logarithms and the off-diagonal factor \(\sqrt t\) cost at most \((2\log d+1)/d\) after division by \(t\).
The height term is then \(2h(a)\), and replacing the reflected mean by the phase mean costs at most \(4h(a)\) in squared modulus.
This gives the stated constants, with \(d=1\) immediate.

Both lifts of \(t=z+z^{-1}\) are integral units with all logarithmic moduli tending uniformly to zero in the setting of (4).
For each fixed nonzero \(k\), the degree of \(z^k\) is at least \(d_t/|k|\), and its height tends to zero.
The embedding means of the first and second powers and their inverses therefore tend to zero.
The constant term in \(t^2=z^2+2+z^{-2}\) gives the second moment two in the limit.

A nonzero squared entry modulus has mean at least one by its norm, so each row has at most four nonzero entries.
For a growing-degree squared modulus \(x\), all conjugates of \(x-2\) lie in \([-2,2+\eta]\).
If \(s=4-x-y\ne0\) occurs infinitely often with \(y\ne0\), the means of \(y\) and \(|s|\) both approach one since their sum is bounded above in mean by \(4-\mathbb E\sigma x+2\eta\).
On \((0,5]\) the second derivative of \(v-1-\log v\) is at least \(1/25\).
The two nonnegative mean logarithms thus force both mean square deviations from one to vanish.
The negative part of \(\sigma s\) is at most \(\eta\), contradicting the second moment of \(x-2\).
Hence \(x+y=4\) eventually, and the remaining squared moduli vanish by integrality and the bound \(\eta\) at all embeddings.

Positivity on two coordinates of \((4+\eta)I-H^2\) bounds every squared off-diagonal entry in column \(i\) of \(H^2\) by \((4+\eta)\eta\).
The walk argument makes each integral, so \(H^2e_i=4e_i\) eventually.
At an expanding embedding every eigenvector for \(|\lambda|>2\) is orthogonal to \(e_i\).
Its surviving coordinates solve the same eigenvalue equation after deletion, which contradicts inclusion minimality even when the deleted matrix has a smaller entry field.
Interlacing alone would allow the extreme eigenvalue to move inward.
A growing-degree edge can be tested at either endpoint.
The only remaining connected minimal blocks containing a growing-degree squared modulus are a singleton or a lone edge with both diagonal entries zero.
In each case expansion requires the squared modulus to exceed four at some embedding, while connectedness in the original order at least three supplies a shared row forcing \(x+y=4\).
Bounded degree and bounded conjugates now give finite lists of squared moduli and diagonal entries.

### A fixed field for diagonal moments

Splitting at a chord divides the product of two shorter cycles by the nonzero squared chord modulus.
The reverse orientation is also available by dividing the product of squared edge moduli by the original cycle product.
Thus a fixed field \(F\) as in the proof contains every diagonal moment, which is independently integral by the walk argument.
For each matrix I can retain the expanding embedding on extending to the compositum and take just one extension over each other embedding of \(F\).
With one copy of \(e_i\) in each summand the moment is precisely the integer field trace for every power, including power zero.
The real squared length is \([F:\mathbb Q]\), with no factor from realification or the varying entry-field degree.
Choosing a coordinate with nonzero projection in the retained summand gives a visible expanding eigenvalue in the direct sum.

I checked the bound in C917 v221 for this use.
The even trace polynomials give positive exterior weights of total mass \(0<W\le B=\|v\|^2\), rate bound \(g=2a(v)\), and circle mass \(V\le2B\) with coincident lifts counted twice.
In the small-rate range the crossing of \(F''=g/16\) in that claim exists by positive mass away from zero.
Rounding and extending the interval cost at most \(e^{1+2g}<4\).
The increments have spacing at least \(g/16\) and span at most \(1/4\).
Removing the increments within \(\sqrt g/4\) of an integer and summing by parts on the other blocks gives the normalized bound \((1+20/\sqrt g)/\lfloor1/g\rfloor\le32\sqrt g\).
The convolution exponential has variation at most \(e^{2\pi V}\), so integer moments imply \(1\le32\sqrt g\,e^{2\pi V}\).
The other two entries in the minimum of C917 (1) also dominate \(2^{-10}e^{-8\pi B}\) for \(B\ge1\).
Consequently \(\operatorname{arcosh}(\rho/2)\ge a(v)\ge2^{-11}e^{-8\pi[F:\mathbb Q]}\), a fixed contradiction.

Bounded lengths and bounded product degrees would yield only finitely many chordless products by the conjugate bounds, also covering forests.
Otherwise one can pass to lengths tending to infinity or to a fixed length with unbounded degrees and then degrees tending to infinity.

### The induced cycle and its attachments

For a fixed chordless cycle even at length three, the only determinant terms beyond matchings and fixed points are the two orientations, each with sign \(-1\).
The quadratic for \(u\) over \(F_0(\lambda)\) forces the degree of every eigenvalue to grow.
Averaging in a common splitting field counts all \(\ell\) eigenvalues with multiplicity, so the trace of the square has mean \(2\ell+o(1)\).
The edges alone contribute at least \(2\ell\).
A nonzero diagonal costs at least one, and the finite list of squared moduli separates all larger edge means from one.
An edge mean of one forces equality in the arithmetic and geometric mean inequality by the integer norm, giving modulus one at each embedding.

For growing length the arc fits strictly inside a path, so the phase choice and alternating signs also work on odd cycles.
Subtracting the two forms and using the first-difference energy \(2/R\) gives (6).
The centered edge has weight \(1-1/R\), and the right side is at most \(2R\eta/(\rho+2)+2/R\).
The means of the positive square roots depend only on the finite list of squared moduli.
This proves simultaneous unit modulus on every edge by moving the center.
Averaging the two squared image norms cancels the diagonal cross terms also at the support boundary.
The two-step energy is at most four times the first-difference energy, giving the uniform bound \(2\eta R+8/R\) which forces diagonal vanishing.

After cutting the cycle the product \(u\) is an integral root of unity by the bounded powers argument.
The unitary shift gives \(D^*D=DD^*=4I-C^2\), and testing on the cycle subspace gives (7).
Closing through the path of ones gives integral \(b_j\overline{b_k}\) even when the entries themselves have denominators.
This proves the squared-modulus assertion for every linear combination with integral coefficients in \(L\).
Changing the cut multiplies a representing row scalar by a phase of modulus one at all embeddings, preserving (8).

For fixed length, \(D=S^{-1}(S^2-I)\) gives the two factors in (9).
The odd case uses \(v=u^2\) with exponent \(2\), and the even case uses \(v=u\) with exponent \(4\).
Growing degree excludes zeros of \(h=\det D\) eventually.
Each cofactor has modulus at most \((\ell-1)!\), giving the operator bound \(\ell!\) at every embedding.
Applying (7) to the adjugate yields (10) uniformly in the chosen row.
For each fixed \(0<r<1\), the logarithm series for \(1-rv\) has absolutely summable uniform tails, and every fixed positive power of \(v\) has growing degree and height zero.
Thus its mean log modulus tends to zero.
The upper limit of the mean log of the bound in (10) is at most \(-a\log r\), while the norm of \(h\) gives a lower bound of zero.
Taking \(r\) to one last proves convergence without any lower bound on individual conjugates of \(h\).

Two nonzero coordinates of \(b\operatorname{adj}D\) would give a mean log squared norm at least \(\log 2\) by the geometric mean inequality and the two integer norms.
Invertibility leaves precisely one coordinate \(c\) for each nonzero row.
Multiplication by \(D\) gives the scalar \(q=c/h\).
The ratio of the right side of (10) to \(|h|^2\) bounds both one and \(|q|^2\).
Its mean logarithm tends to zero, so the finite list of possible squared entry moduli forces zero mean positive logarithm for \(|q|^2\).
Its nonzero integer norm then forces modulus one at every embedding.

For growing length a single offending row along a subsequence suffices.
With at most four occupied positions the largest gap admits a cut receding from the support, including for a singleton.
After fixing bounded gaps and separating the others, the taper length \(T\) tends to infinity with \(\eta T\to0\).
Each parity test has two ramps of \(T\) differences of size \(1/T\), so (7) bounds the integral squared modulus of the group sum strictly below one at every embedding.
Vanishing excludes each singleton group.
For prescribed differences \(w\), backward summation from zero gives the stated partial sums as coefficients of \(bx\).
The left taper costs \(\left|\sum_t w_{\gamma,t}\right|^2/T\) per group.
Distinct intervals have disjoint neighborhoods and opposite parities give disjoint output parities for \(D\).
Cauchy–Schwarz bounds the two squared norms by \((1+P/T)\|w\|^2\) and \(P(P+1+T)\|w\|^2\), respectively.
Duality in (7) bounds the sum of squared partial sums by \(1+o(1)\) at every embedding.
Each nonzero partial sum costs at least one in mean square, so exactly one remains.
This gives a single difference two positions apart and hence (8) by finiteness and the norm of its squared coefficient.
The contradiction permits the number of outside rows to grow.

### Completion by compression

The row phases can be removed in the entry field because \(q\) is a quotient of nonzero entries.
For (11) the adjugate column works at fixed length, and the long one-sided ramp has one difference equal to one and \(R\) further differences of modulus \(1/R\).
Fixing the phase at \(i\) transports the latter test back with \(h=1\).
Both errors tend to zero uniformly in the selected index and embedding.
Duplicate selection of \(i\) would force \(|\sigma h|^2=o(1)\) simultaneously, impossible for a nonzero algebraic integer.
Thus \(J^*J\) projects onto selected coordinates and \(JJ^*\) onto attached vertices.

The inequality \(Q^2\le(4+\eta)Q\) bounds the lower block of \(Qy\) by the square root of the error in (11) times \(\sqrt{4+\eta}\).
Commutation gives \((BC+EB)x=(JC+EJ)Dx\), and the operator bound \(2+\rho\) controls the residual term.
At attached vertices the relevant entries of \(E\) are integral by closure along unit paths, including diagonal integrality from loops.
At an unattached vertex the coordinate is a single entry of \(E\) times \(h\).
In either case its squared modulus in (12) is integral.
The uniform estimate forces exact zero before cancelling \(h\).
The identity on selected columns gives \(EJJ^*=-JCJ^*\) because \(J^*\) takes values in their span.
There are no edges from attached to unattached vertices, and the latter have no edges to the cycle.
Connectedness eliminates them, with the empty attachment case already giving \(H=C\).
Now \(JJ^*=I\), so \(\operatorname{diag}(I,J^*)\) is an isometry and the compression has blocks \(C,D^*J^*,JD,-JCJ^*\).
The larger matrix squares to \(4I\) at every embedding, contradicting expansion.
This excludes every sequence with \(R(A)>2\) tending to two and establishes existence of an absolute gap.

### The deletion condition and scope

Only the distinguished embedding of \(K=\mathbb Q(t)\) contributes to \(m(P_t)=\operatorname{arcosh}(t/2)\).
Every conjugate of \(r=2+t\) lies in \((0,5)\).
The singleton and the two-vertex block give respectively \(P_t(z)\) and \(P_t(z^2)\) after taking norms, and each isolated zero vertex adds only circle roots.
For \(n\ge5\) all entries of the symmetric reflection \(U\) are nonzero and \(U^2=I\).
Thus the support is complete bipartite, and squaring and zero trace give multiplicities \(n,n\).
The diagonal resolvent entry \(X/(X^2-r)\) gives the same cofactor \(X(X^2-r)^{n-1}\) at every vertex.
The opposite-part minor with distinct indices has value \(-4r/n^2\) of nonzero modulus below one at every embedding.
Hence full and single-deletion characteristic integrality can coexist with failure of principal-minor integrality.

Substitution into the reciprocal determinant gives \(z^4-tz^2+1\) for each quadratic block, and deletion adds \(1+z^2\) while removing one block.
The circle doubling map preserves probability arclength, so the full and deleted costs over \(K\) are \(n\,m(P_t)\) and \((n-1)m(P_t)\).
If \(m(P_t)\) tends to zero through positive values, the proposed floor gives growing order and full cost at most \(\sqrt{m(P_t)}\).
The existence of such traces remains an assumption.
All roots of the norm construction have real \(z+z^{-1}\), and a lower bound on the full product allows a smaller contribution from a prescribed factor.
No representation of general shrinking inputs with controlled total cost follows.

### Source checks

I verified the selected decisions and the relevant bindings in R2177 and R1927 after the mathematical check.
For each of C904 v271 and C917 v221 the proof body from the author header through its final line matches the SHA-256 recorded by its reviewer.
The earlier coverage applies to the phase estimate and the visible operator bound used here.
I checked the normalization, Jensen boundary convention, separability, real spectral statements and height conventions against the cited source records at their recorded editions.
The root sum follows by removing zero roots and applying the centered formula with the interior correction and integrable boundary logarithms.
The division by degree applies to the absolute logarithmic height alone.
I accepted these established inputs at the stated interfaces without re-auditing their full original proofs.

I checked the comparison locators directly in the local originals.
Greaves and Taylor use a multiplicative measure and a Laurent reciprocal expression differing from the cleared expression by a monomial.
Lin and Sturmfels give cycle sums and integrality over the complex principal-minor algebra.
The local arithmetic proof permits one remaining full cycle and establishes the required integral dependence over \(\mathbb Z\) directly.
The Stacks Project passages match the finite module argument.
I found no unresolved source issue affecting these uses.
The comparison checks cover the identified passages only and imply no priority judgment or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction and comparisons](../../claims/Yin_C_G1039_v1.md#origin) | I checked the cited mathematical comparisons and distinguished them from proof inputs. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G1039_v1.md#statement) | I checked both alternatives, the zero criterion, the quantifiers on fields and size, and the normalization. |
| [Finding](#finding) | [Norm polynomial](../../claims/Yin_C_G1039_v1.md#norm) | I checked extension counts, realification, coefficient integrality and every spectral contribution. |
| [Finding](#finding) | [Closed walks](../../claims/Yin_C_G1039_v1.md#cycles) | I checked the finite module induction, squared walk sums and unit paths. |
| [Finding](#finding) | [Two moments](../../claims/Yin_C_G1039_v1.md#means) | I checked the phase estimate, degree growth of powers and the two limits. |
| [Finding](#finding) | [Minimal matrices](../../claims/Yin_C_G1039_v1.md#rows) | I checked the row count, norm rigidity, exact eigenvector restriction and small blocks. |
| [Finding](#finding) | [Diagonal moments](../../claims/Yin_C_G1039_v1.md#field) | I checked the fixed field, trace, retained projection and subsequence alternatives. |
| [Finding](#finding) | [Fixed length](../../claims/Yin_C_G1039_v1.md#short) | I checked the cycle determinant, eigenvalue degrees and averaged trace of the square. |
| [Finding](#finding) | [Growing length](../../claims/Yin_C_G1039_v1.md#long) | I checked both arc tests, boundary terms and uniformity in the center. |
| [Finding](#finding) | [Cycle shift](../../claims/Yin_C_G1039_v1.md#shift) | I checked the unitary change, (7), the row products and invariance under changing the cut. |
| [Finding](#finding) | [Fixed-length rows](../../claims/Yin_C_G1039_v1.md#adjugate) | I checked both determinant parities, the limiting logarithms and the single coordinate in (10). |
| [Finding](#finding) | [Growing-length rows](../../claims/Yin_C_G1039_v1.md#differences) | I checked the gap selection, parity tests, difference norms and partial sums. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G1039_v1.md#compression) | I checked (11)–(12), distinct selection, vanishing, connectedness and the isometric compression. |
| [Finding](#finding) | [One deletion](../../claims/Yin_C_G1039_v1.md#deletions) | I checked the two small examples, reflection, all cofactors, failed minor and conditional costs. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1039_v1.md#scope) | I checked the real trace restriction and the extent of the total measure conclusion. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3)–(4) for the absolute base field and the powers used here. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I verified the selection of the phase argument and R2177. |
| [Finding](#finding) | [C933 v4 place weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked the height and product formula conventions underlying the phase argument. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the prior coverage of conjugate averaging, reflection and height costs. |
| [Finding](#finding) | [C917 v221 rates](../../claims/Yin_C_G0917_v221.md#statement) | I checked the positive mass hypothesis and the minimum in (1). |
| [Finding](#finding) | [C917 v221 operator](../../claims/Yin_C_G0917_v221.md#operator) | I checked (2) with one real vector and a visible expanding eigenspace. |
| [Finding](#finding) | [C917 v221 curvature](../../claims/Yin_C_G0917_v221.md#curvature) | I checked the crossing, increment estimate and convolution bound. |
| [Finding](#finding) | [C917 v221 spectral weights](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the even recurrence, masses and constants through (2). |
| [Finding](#finding) | [C917 selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | I verified the selection of the operator conclusion and R1927. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | I checked prior coverage of the curvature estimate and the visible operator bound. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading scalar and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention and boundary zeros in the TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2). |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic-zero separability and conjugacy statements in the book edition, pages 37, 42 and 44–46. |
| [Finding](#finding) | [Bin22 U001](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked finite real orthogonal decomposition and Rayleigh extrema in §§1–2, pages 1 and 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, total measure and unit case of Kronecker in arXiv v2, pages 322–327. |
| [Finding](#finding) | [The26b finite module](../../literature/pdf/The26b--algebra-20261002.pdf#page=76) | I checked Lemmas 36.2–36.4 of Commutative Algebra, revision ed88ff78, on pages 76–77. |
| [Finding](#finding) | [The26b integrality](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | I checked Lemmas 36.5–36.7 on finiteness, transitivity and closure in the same revision. |
| [Finding](#finding) | [GT13 comparison](../../literature/pdf/GT13--arxiv-v1.pdf#page=1) | I checked the matrix rings and reciprocal convention at Theorem 1.1 in arXiv 1206.1734v1. |
| [Finding](#finding) | [LS09 cycle sums](../../literature/pdf/LS09--arxiv-v3.pdf#page=3) | I checked Proposition 4 in §2 of arXiv 0812.0601v3 for the comparison with principal minors. |
| [Finding](#finding) | [LS09 smaller cycles](../../literature/pdf/LS09--arxiv-v3.pdf#page=4) | I checked the statement of Lemma 6 on distinct cycles of equal support for comparison. |
| [Finding](#finding) | [LS09 cycle algebra](../../literature/pdf/LS09--arxiv-v3.pdf#page=5) | I checked the complex algebra statement of Proposition 7 for comparison. |
| [Finding](#finding) | [C934 v1 torus](../../claims/Yin_C_G0934_v1.md#statement) | I checked the variables and torus integral for the introductory comparison. |
| [Finding](#finding) | [C934 v1 determinant](../../claims/Yin_C_G0934_v1.md#pencil) | I checked the independent variable and Laurent determinant in (1) for comparison. |
| [Finding](#finding) | [S104 construction](../../strategies/Yin_S_G0104.md#mechanism) | I checked the stated matrix hypotheses and single-deletion question as context. |
| [Finding](#finding) | [S41 construction](../../strategies/Yin_S_G0041.md#principal) | I checked the varying-field norm construction as context. |
| [Finding](#finding) | [S21 construction](../../strategies/Yin_S_G0021.md#construction) | I checked the aim of constructing the whole characteristic polynomial as context. |
