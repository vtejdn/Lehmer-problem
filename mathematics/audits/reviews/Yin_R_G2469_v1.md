---
author: Yin
---

# Cutwidth and short approximate congruences for bordered path pencils

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:02 UTC I found no gap in [C959 v4](../../claims/Yin_C_G0959_v4.md#statement), including the subspace assertion and residue test in [the final section](../../claims/Yin_C_G0959_v4.md#short).
The constants in (1) are absolute for every \(n\ge1\), integral skew part \(E\), integral border \(u\) and integer \(k\ge1\) satisfying \(u^\top\operatorname{adj}(B)u=kd+1\).
The estimate concerns the full logarithmic measure with multiplicity.
The short vector test requires \(m(P)\le\log 2\) and imposes no cutwidth restriction.

I reviewed the entire argument for Sheng Yin in a separate agent context and took no part in its development.
I formed and reported my first findings from the submitted text and its direct mathematical inputs before consulting prior findings, assessments or source notes.
I received no draft, development discussion or defense of the proof.
The final text before assessment had SHA-256 107A53A24A9F5D149E502E05A7CEF9D8D8E4D2DF3AD2CACA50F12AFD71D3CA50.
I reread the projection argument and verified that specifying the eigenlines for \(\lambda,\lambda^{-1}\) was the only change from the first reading.

### Counting nonintegral rows

Partial sums invert \(\Delta\) on its image and \(\Delta^\top\) maps the integral lattice onto \(\mathbb Z^n\).
Thus \(Ry\) is integral for integral \(y\) exactly when \(\Delta^\top y\in B\mathbb Z^n\), of index \(d\).
The symmetric part identity gives orthogonality and \(R\mathbf1=\mathbf1\).
The rank estimate of C960 v1 therefore gives \(r\le C_0\log d\), including \(r=0\) at \(d=1\).
An integral row must be a positive coordinate row, paired with a unique integral column, and conversely.

Across each cut both off-diagonal blocks of \(B\) have rank at most \(c\), counting the possible shift entry.
Every principal submatrix has positive definite symmetric part, so block inversion preserves each of these ranks.
The difference map costs at most one extra column or row, including at the last cut.
Consequently each direction across a cut contains at most \(h=c+1+r\) nonzero entries of \(J\).
For the selected columns of \(C\), adjacent differences of \(X\) are the corresponding entries of \(B\).
The cuts on either side of a vertex bound its degree by \(2(c-1)\), giving at most \(2c\) changes per selected column of \(X\).
Together with the changes of \(\Delta\) this gives \(O(1+cr)\) intervals and \(O(crh)\) rows crossing intervals.
On a nonsingleton interval the selected difference columns vanish.
The selected entries determine every row of \(C\) by column dependence, even for an empty selection.
A remaining positive row annihilates \(X\) under \(R-J\), so the row of \(R-J\) vanishes by the span of \(X\) and its zero row sum.

The remaining negative rows in one interval agree on all of \(C\).
For separated pairs their difference gives \(U^\top B=\Delta_p-\Delta_q\), also when one index is \(N\) since \(X_N=0\).
Truncation after \(j\) gives squared difference norm \(6\) for distinct left starts and \(8\) for coincident starts.
The value at \(p\) is respectively \(1\) or \(2\), and at \(q\) it is zero.
Hence \(U_R^\top B U_L=-2\) in both cases.
Only the skew edges contribute across this lower left block, and even values at all their endpoints would give a multiple of four.
The odd coordinates of \(U\) are precisely the union of the two half-open intervals in (4).
At a median cut each crossing edge has two endpoints, each straddled by at most \(2h\) pairs.
Excluding these pairs, those crossing the cut and those meeting \(j+1\) costs at most \(4(c-1)h+2h+2\) rows.
Above the stated threshold a pair remains on each side with the required separation, a contradiction.
Small groups, singleton intervals and discarded rows all fit the resulting \(O((1+cr)ch)\) bound.

### Determinant and border

Telescoping \(\Delta^\top\mathbf1_{[1,p]}=e_p\) gives (5) after replacing the second prefix by its complement using the row sums.
The contributing coordinate rows are independent across the cut, and Cauchy–Schwarz on the two indicator vectors bounds the remaining sum by \(m\).
Transposition gives the entries below the diagonal.

For \(T>1\), the two chosen vertices, their skew neighbors and at most four path neighbors give \(s\le g+5\).
Changing only the indicated rows and columns costs rank at most \(2s\), also after inversion.
The new path matrix has determinant \(d'\) by block triangularity, so C960 applies independently of the original border.
The unchanged two-dimensional minor of \(F\) has determinant at least \(T^2-T+1\ge T^2/2\).
It is a matrix entry of \(\wedge^2 F\), whose norm is the product of the two largest singular values in singular vector bases.
The inverse norm is at most \(s(m+c+1)\) by (5), and \(\det F=d/d'>0\).
This yields (6) even for an empty complementary block or \(s=2\), since \(g\le4c\) and \(m\) is polynomially bounded in \(c+r\).
At \(T=1\) the original index estimate suffices.

The border Schur complement is \(1/d\), giving \(\det K=1\) and the displayed blocks of \(K^{-1}\).
The upper left block of (7) is integral on the full lattice by the inverse formula, so (8) holds entrywise.
Summing differences recovers \(v,w\), both pairing with \(u\) to \(kd+1\).
Thus the coordinates of each of \(a,b\) generate the unit ideal together with \(d\), giving the two support restrictions modulo \(d\).
The positive weights of C959 v1 give a simple exterior root and \(x^\top Hx/d\le\lambda+\lambda^{-1}+2\le9/2\) for \(1<\lambda\le2\).
For \(d>9\) every coordinate of \(z\) is strictly smaller than \(d\) in modulus, so the union of the two exceptional sets gives \(\|z\|_1\le3\sqrt{2md}\).
In the sum of \(B^\top x=\Delta^\top a\) through \(j\), an internal edge contributes \(E_{qp}(x_q-x_p)\) and a crossing edge contributes \(E_{qp}x_q\).
Each difference \(z_i\) in the first sum uses only edges across \(i-1\).
This bounds all \(a_1-a_{j+1}\) by \(O(cT\|z\|_1)\), and zero sum bounds each \(a_i\).
Either a coordinate has modulus at least \(d\), or at most \(m\) coordinates contribute to \(\|a\|^2=2dq>2d^2\).
Both cases and \(d\le9\) give \(d/T^2\ll c^2(1+m)^2\).
In combining this with (6), one has \(\log(2+c+r)\le\log(2+5c)+\log(1+r/g)\).
Absorbing the last logarithm after dividing by \(g\), and using the corresponding bound with \(g=1\) for the original index inequality, gives both rank estimates.

### Comparison and short vectors

The extended form pulls back to \(K+K^\top\), preserved by \(-K^{-1}K^\top\).
The extra fixed line contributes only \(z-1\) to the characteristic polynomial.
The comparison \(\operatorname{diag}(J,1)\) has finite order on the whole space and preserves the same form.
In C904 v185 the exterior count is one, the form difference is zero and the parameter \(K\) of that estimate is at most \(7+3(r+1)\) by (7).
The exponential alternative is absolute, giving \(m(P)\gg(1+r)^{-2}\).
Both logarithmic quantities in (1) are at least \(\log2\), so the larger measure range also satisfies (1).
At bandwidth \(b\) at most \(\ell\) edges of each length \(\ell\le b\) cross a cut.
The degree, polynomial weight and varying basis conclusions follow with the stated uniformity in the chosen order.

The two simple off-circle lines are isotropic and pair nontrivially by nondegeneracy, leaving a positive definite invariant complement.
The monic integral factors have unit constant terms, so the expanding root and its inverse are conjugate.
For rational vectors the two spectral components vanish together, and the same vanishing holds on their full orbit of \(s\) simple roots.
The sum of the orbit projectors is rational of rank \(s\), giving one kernel for all the pairs after the invertible rational scaling of \(j\).
In the irreducible case only the added fixed line remains.

Writing \(t=b^\top f-jd\), the last column of \(I-M\) is divisible by \(2k\), so \((I-M)y\) is integral.
Substituting \(j=(b^\top f-t)/d\) in the pairing gives the cross term \(-2t z^\top f/d\) and the term \(2t^2/d\).
For \(u_0=\|f\|\) and \(v_0=|t|/\sqrt d\) the upper bound is \(4u_0^2+6u_0v_0+2v_0^2\le7A_f\).
On the split plane \(I-M\) multiplies the square by \(2-\lambda-\lambda^{-1}<0\).
Thus a nonzero projection gives positive projected square for one of the two choices of \(Y\).
For the rational choice, telescoping gives \(M^hy-y\) integral for every integer \(h\ge0\), and \(y\) pairs integrally with that lattice.
One constant in \([0,1)\) therefore suffices for all moments, including the zeroth.
This adds a positive atom at one when needed.
The split plane gives one weight \(W>0\) equal to half its projected square and the rotations give a positive circle measure of mass \(V\) including the correction.
With \(D=1+7A_f\ge1\), one has \(V+2W\le D\).
Each entry in the minimum of C917 v221 is at least \(2^{-10}e^{-4\pi D}\), since \(1/(32W)\ge1/(16D)\).
Taking logarithms contradicts precisely the strict inequality (9), which is vacuous for \(L_\mu\le0\).
In the residue example every consecutive difference has cost at most \(2+C_1^2\), including repeated residues and both endpoints.
For fixed \(C_1\) this is eventually below \(L_\mu\) as \(\mu\to0\), but the sum has scaled square \(-1/(2k)<0\) and cannot lie in the kernel.

### Inputs and limits

I checked the selected decisions and the relevant independent coverage of [C959 v1](Yin_R_G2464_v1.md#finding), [C960 v1](Yin_R_G2467_v1.md#finding), [C904 v185](Yin_R_G0562_v1886.md#finding) and [C917 v221](Yin_R_G1927_v1.md#finding).
In C960 the orthogonal case has zero transfer error and a congruence class of entropy deficit at most the logarithm of the respective index \(d\) or \(d'\).
The strict entropy saving on independent rows gives the rank estimate for both path matrices.
In C904 the inertia comparison controls arc counts and multiplication by full polygons accounts for finite order multiplicities before applying the accepted [discrepancy bound](../../claims/Yin_C_G0904_v181.md#statement) with its [independent review](Yin_R_G0562_v1876.md#finding).
In C917 the curvature interval and convolution estimate give \(1\le32\sqrt{\mu}\,e^{2\pi V}\) in the small-rate branch, which explains the constants used here.
I found no missing substantive source for the new argument.
I used the existing source checks for the entropy and exponential sum methods and did not repeat the primary literature inspections or the earlier discrepancy proof chain.
I checked the matching comparison only at its statement, the exterior power norm directly and the projection argument without the reflection hypotheses of C904 v198.
This review establishes neither an unrestricted cutwidth bound nor a residue chain for every border and does not assess priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0959_v4.md#statement) | All admissible integral data, both absolute bounds, bandwidth, degree, weight and varying basis conclusions. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0959_v4.md#rank) | Index, both cut ranks, selected columns and positive rows. |
| [Finding](#finding) | [Negative signs](../../claims/Yin_C_G0959_v4.md#negative) | Truncation, parity, median deletions and (2) including coincident starts. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0959_v4.md#determinant) | Both inverse triangles, modified matrix, minor and singular values in (5) and (6). |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0959_v4.md#congruences) | Extended integral matrix, support, energy, telescoping and logarithm absorption. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0959_v4.md#comparison) | Same Lorentz form, rank, exterior count and both measure ranges. |
| [Finding](#finding) | [Short vectors](../../claims/Yin_C_G0959_v4.md#short) | Rational kernel, signs, all moments, strict threshold, irreducibility and residue gaps. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0959_v1.md#construction) | Border, positive symmetric part, determinant, normalization and (1). |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0959_v1.md#poles) | Interlacing, unique exterior root with multiplicity and energy bound. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0959_v2.md#statement) | Arbitrary interleaving and weights on disjoint pairs, for comparison. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0960_v1.md#statement) | Equation (1) for rational orthogonal matrices, including index one. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0960_v1.md#entropy) | Two-sided concentration and the bounded operator estimate used in transfer. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0960_v1.md#transfer) | Orthogonal case of (9)–(12), including the entropy cost for independent rows. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0960_v1.md#index) | Initial partition and vanishing cost because every singular value is one. |
| [Finding](#finding) | [Path realization](../../claims/Yin_C_G0960_v1.md#pencil) | Unbordered index computation and extension of the bordered isometry. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Singular value formula in degree two only. |
| [Finding](#finding) | [Finite order estimate](../../claims/Yin_C_G0904_v185.md#statement) | Negative indices one, identical forms, a single exterior root and uniformity in order. |
| [Finding](#finding) | [Pencils](../../claims/Yin_C_G0904_v185.md#cayley) | Inertia and arc counts for the comparison. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0904_v185.md#division) | Full polygons, reciprocal sign and discrepancy interface. |
| [Finding](#finding) | [Discrepancy](../../claims/Yin_C_G0904_v181.md#statement) | Accepted (1) at exterior count one and sufficiently large logarithmic parameter. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0904_v198.md#moments) | Conjugate projectors, split plane and rotation weights for comparison. |
| [Finding](#finding) | [Moment bound](../../claims/Yin_C_G0917_v221.md#statement) | All three entries of (1) for a single positive weight and the corrected circle measure. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v221.md#curvature) | Interval, increment estimate and convolution constants in the single-rate application. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the unrestricted question. |
