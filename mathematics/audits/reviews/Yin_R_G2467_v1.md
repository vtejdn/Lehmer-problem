---
author: Yin
---

# Rank distance to a signed permutation and the determinant bound for a bordered path

<a id="finding"></a>
## Independent finding

At 2026-12-28T08:55 UTC I found no gap in [C960 v1](../../claims/Yin_C_G0960_v1.md#statement), including the application to every integral splitting of the path form with the prescribed border.
The estimates have absolute constants, with no restriction to a polynomial fraction of the cube or to bounded index.
The application imposes a necessary growth condition on the determinant along a sequence of vanishing positive measures.
It leaves the existence of such a sequence open.

I reviewed the entire submitted text for Sheng Yin in a separate agent context and took no part in developing the proof.
The SHA-256 digest before assessment was BA8ED91EEA89A9C43262B05D05B4DFD39E0F5E8082D591C89E32274E96A8113D.
I formed and reported my first findings from that text and the relevant mathematical sections of the cited Claims before consulting assessments, prior reviews or source notes.
I received no draft, development discussion or defense of the argument.

### From concentration to rank

Jensen's inequality on the support gives (4) even for a law with zeros, since extending the exponential sum to the whole space only increases it.
The two-point entropy is convex by weighted Cauchy–Schwarz, so iterating the conditional entropy identity gives tensorization.
The covariance estimate for a flip bounds the full entropy of \(e^{tZ}\) by
\[
  \frac{t^2}{2}\mathbb E\left[e^{tZ}\sum_i(Z(X)-Z(X^{(i)}))^2\right].
\]
Both values of each coordinate have equal weight, and the squared difference is the same at both ends.
Thus (5) controls the sum at the vertex carrying the exponential weight.
For \(t<0\), integrating up to zero gives \(\mathbb E Z-\psi(t)/t\le-C\psi(t)\), which yields the same upper bound (6) as for positive \(t\).
Using both signs in (4) proves (7).
For \(F=\|BX\|^2\), the operator norm bound controls \(\|B^\top BX\|^2\) by \(4F\) and \(\sum_i\|Be_i\|^4\) by \(4\|B\|_F^2\).
A fixed admissible \(s\) gives (8) for every cube law.

Under (9) the argument \(UX-b+c\) of the periodic potential agrees modulo two with the negative of the error \((A-U)X-c\).
For a unit row, the sum \(a\) of squared distances to the integers lies in \([0,1]\), so the lower bound \((1-e^{-2a})/2\) controls \(a\) uniformly in the shift.
A strict threshold \(1/\sqrt2\) gives disjoint assignments by both row and column norms.
Entries at equality still satisfy the distance bound with factor \(\sqrt2-1\).
On an assigned row with chosen entry of modulus \(v\), the squared error \(2(1-v)\) is at most twice the sum \(1-v^2\) of the remaining squares.
Every unassigned row contributes a fixed positive lower bound to the expectation.
This proves (11) for any completion of the partial assignment.

Subtracting \(PX\) and adding \({\bf1}\) preserves the potential on the cube.
The smooth extension then uses \(B=U-P\), so the squared gradient costs \(O(F)\) and the squared Taylor remainders together cost \(O(\|B\|_F^2)\).
By (11) a single absolute choice of \(s\) absorbs the expectation term in (7).
Combining (8) with (9) gives (12) for the same permutation.
For \(r\) independent rows, conditioning on the output leaves at most \(2^{n-r}\) possible inputs by an invertible minor.
The output lies in one translate of \(2\mathbb Z^r\) since \(PX\) has all entries odd.
The one-dimensional normalizing sum is at most \(1+2e^{-4}/(1-e^{-4})<2\).
The resulting positive entropy difference per row gives (10) even for arbitrary fixed shifts, including the zero-cost case.

### Index and exact score

The image of \(A\mathbb Z^n\) modulo \(\mathbb Z^n\) has order \(D\) by the kernel formula.
Writing a sign vector as \({\bf1}+2z\) shows why the initial label costs at most \(\log D\).
For each \(s_i>2\), rounding down gives a second moment at most \(2(s_i-1)^2+2\) under uniform signs.
The Gaussian sum in the entropy estimate is at most \(1+\sqrt\pi s_i\).
Subadditivity needs no independence of these rounded coordinates.
The expected conditional deficit is precisely the entropy of the complete label.
Orthogonality of the left singular vectors eliminates all cross terms, giving the small singular value costs after averaging and at most one unit per rounded term.
Selecting a class by the combined cost is therefore valid for every full choice of singular vectors, including zero singular values and \(s_i=2\).
This gives (2) and its specialization (1), and shows that an orthogonal matrix of index one is a signed permutation.
For an invertible integral input, \(|\det A|\ge1\) bounds the negative logarithmic sum by the positive one.

For a symmetric contraction \(D\), the flip calculation applied to the tilted law uses (8) with \(B=D\).
This bounds its entropy deficit \(h_t\) by \(O(t^2)(h_t+\operatorname{tr}D^2)\) without assuming the quadratic form positive.
Absorption for both signs of \(t\), integration at zero and (4) give (14).
The eigenvalues of \(T\) lie in \([-1,1]\), including \(-1\) on the kernel of \(M\).
The trace difference \(J\) dominates both \(\operatorname{tr}T^2\) and \(\|M^{1/2}-I\|_F^2\) term by term, giving (13) with an absolute choice of \(s\).

Injectivity makes the two uniform laws have the same deficit \(\log(1/p)\).
If \(AM^{1/2}=V\Sigma W^\top\) in a full decomposition, then \(N^{1/2}=V\Sigma V^\top\) and \(U=VW^\top\) works even for singular \(M\).
Inserting \(U\) between the two terms in the Frobenius difference bounds its square by twice the sum of the two costs in (13).
Applying (10) with \(b={\bf1}\) and \(c=0\) gives (3), and taking \(U=A\) for an orthogonal input gives the simultaneous Frobenius bound.
Projection onto independent coordinate functionals on the kernel shows that choosing one input per image increases the deficit by at most \((\dim\ker A)\log 2\).
In particular \(p=1\) forces equality to a signed permutation in the injective case.
The two block examples have index \(5^m\) and exact score \(2^{-m}\), respectively, by reduction modulo five and enumeration by sign sum.
Even a signed permutation mixing blocks has row error squared at least \(2/5\), and each singular value of the difference is at most two, giving the asserted linear rank lower bounds.

### The bordered path

Here \(n\ge1\), \(B+B^\top=\Delta^\top\Delta\), \(u\) is integral and \(u^\top\operatorname{adj}(B)u=kd+1\) with integral \(k\ge1\).
Positive definiteness gives \(d>0\), and the border gives \(\det K=1\).
The Schur complement in [C959 v1](../../claims/Yin_C_G0959_v1.md#poles) uses only positivity of the symmetric part and the border condition.
At least one weight is positive, the poles are in \([-2,2)\), and the strictly increasing last branch goes from \(-kd\) at \(2\) to \(1\) at infinity.
Interlacing accounts for the other zeros, and the factors cleared have only circle roots.
Thus for every skew part there is exactly one exterior root, of multiplicity one.

Multiplying out \(RR^\top\) gives the identity by \(B+B^\top=\Delta^\top\Delta\).
Partial sums recover integer \(x\) from integral \(\Delta x\), and successive differences realize every integral value of \(\Delta^\top y\).
The preimage of \(B\mathbb Z^n\) thus has index \(d\), including \(d=1\).
On the sum-zero hyperplane \(R\Delta=\Delta(-B^{-1}B^\top)\), and \(R\) fixes its orthogonal complement.
The pullback of \(\operatorname{diag}(I_{n+1},-2k)\) to the old space is twice the symmetric part of \(K\), preserved by \(-K^{-1}K^\top\).
Extending by the identity on the extra line multiplies the characteristic polynomial by \(z-1\).
The change of the border has rank at most two and subtracting the inverse products costs at most four.
Consequently the extended isometry has rank distance \(\rho\le4+\operatorname{rank}(R-P_0)\) from the finite order matrix \(\operatorname{diag}(P_0,-1)\).
Both characteristic polynomials are monic integral on this full space, irrespective of how \(P_0\) acts on the sum-zero hyperplane.
The [two-form estimate](../../claims/Yin_C_G0904_v185.md#statement) has \(J=1\), negative indices \(1,0\), form difference of rank one and scalar parameter \(7+3\rho\).
The fixed exponential alternative and the inverse square alternative both imply (15), uniformly in dimension, period and border.
Along a sequence with \(m(P)\to0\), the additive one in \(1+\log d\gg m(P)^{-1/2}\) can eventually be absorbed.

### Evidence and limits

I checked the selected decisions and the independent findings for [the bordered construction](Yin_R_G2464_v1.md#finding) and [the finite order estimate](Yin_R_G0562_v1886.md#finding).
In the latter proof I checked how the primary-space inertia bound and the multiplicity correction by full polygons supply the discrepancy bound.
I relied on the accepted [circle discrepancy estimate](../../claims/Yin_C_G0904_v181.md#statement) and its [review](Yin_R_G0562_v1876.md#finding) for the arithmetic input, without repeating the earlier proof chain.
The earlier matching, congruence and bounded differences arguments serve only as comparisons.

I checked the exact score and submatrix statements in [AN16, arXiv v2](../literature/AN16/readme.md#edition), pp. 2, 5 and 7.
Theorem 2.6 allows deletion in both dimensions, and Theorem 2.10 keeps all rows while allowing column deletion.
Both assume a polynomial lower bound for the score and describe additive structure beyond the rank question.
I verified the tensorization attribution in [BBLM05, arXiv v1](../literature/BBLM05/readme.md#edition), §3.1, pp. 9–11, including the induction from (3.1) and the choice \(\phi(x)=x\log x\).
The related [remark on quadratic forms on p. 36](../../literature/pdf/BBLM05--arxiv-v1.pdf#page=36) concerns an upper tail for a supremum of absolute quadratic forms with zero diagonal.
For a single quadratic form the diagonal of \(D\) drops out of \(X^\top D X-\operatorname{tr}D\).
The submitted proof derives (14) directly from entropy.
I found no missing substantive source for the proof.
I did not audit the papers' general results, compare journal versions, reproduce the author's search or assess priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0960_v1.md#origin) | Motivation, cited comparisons and distinction between rank and additive structure. |
| [Finding](#finding) | [Statements](../../claims/Yin_C_G0960_v1.md#statement) | All three estimates, singular and integral cases, loss without injectivity and both lower-bound examples. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0960_v1.md#entropy) | Equations (4)–(8), pointwise flip bounds, both signs and arbitrary cube laws. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0960_v1.md#transfer) | Fixed shifts, assignment, Taylor errors, absorption, fiber sizes and the strict entropy difference in (10). |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0960_v1.md#index) | Congruence labels, large singular values and joint averaging for any full polar choice. |
| [Finding](#finding) | [Score](../../claims/Yin_C_G0960_v1.md#score) | Quadratic tilt, singular second moments and transfer for every positive fraction with injective images. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0960_v1.md#pencil) | Exact index, extension, forms, ranks and (15) for every admissible border and skew part. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0959_v1.md#construction) | Border hypotheses, determinant one and characteristic polynomial. |
| [Finding](#finding) | [Path form](../../claims/Yin_C_G0959_v1.md#path) | Symmetric form and boundary differences only. |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0959_v1.md#poles) | Positive weights, trace interlacing and exterior multiplicity for the general construction. |
| [Finding](#finding) | [Isometry](../../claims/Yin_C_G0959_v1.md#comparison) | Preservation of the symmetric part, characteristic polynomial and inverse-product rank bound. |
| [Finding](#finding) | [Finite order estimate](../../claims/Yin_C_G0904_v185.md#statement) | Two distinct invariant forms, full exterior count and constants independent of dimension and period. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0959_v2.md#comparison) | Earlier finite order comparison for disjoint edges. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0926_v7.md#statement) | Hypotheses on lattice automorphisms and scope of the overlap estimates. |
| [Finding](#finding) | [Bounded differences](../../claims/Yin_C_G0910_v14.md#pairs) | Use of separate coordinate ranges in the sampling argument. |
| [Finding](#finding) | [AN16](../literature/AN16/readme.md#edition) | Exact score on p. 2 and Theorems 2.6 and 2.10 in arXiv v2 for comparison. |
| [Finding](#finding) | [BBLM05](../literature/BBLM05/readme.md#edition) | Ordinary entropy in §3.1 of arXiv v1 and the related quadratic estimate on p. 36. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited decision only. |
| [Finding](#finding) | [Joint problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities and distinction from the unrestricted gap. |
