---
author: Yin
---

# Independent review of complete polynomial parents for symmetric integer matrices

A separate agent acting for Sheng Yin inspected all four sections prepared for G0147 v127, SHA-256 `73E5EEFE3AB970DE94DB58ECA0CF95BD2CCB7EAF53C9EEBE4F4EE568C6DD2A62`, and the new MS12 source unit on 2026-12-11 at 04:46 UTC.
The reviewer had worked on sparse cyclotomic corrections and received this fixed matrix argument and source unit without participation in their development, author explanations or previous findings on them.

<a id="finding"></a>
## The obstruction catalogue, the periodic resolvent and the complete noncyclotomic product

I find the bounded-length parent, both estimates on coordinate deletion and the consequences for the full nontorsion trace product valid as stated.
The order bound of ten used in (1) follows from the classified matrices and their catalogue, including examples with signs, diagonal charges and entries of magnitude above one.

I checked the title, authors and date on the retained arXiv v1 manuscript, the definition of principal deletion on p. 6, Theorem 1 on p. 2, and the size groups in Section 6 on pp. 16–22.
The theorem gives four infinite families and 125 sporadic examples up to equivalence.
The singleton has \(n>2\), and the displayed two-dimensional families have the diagonal pairs and bounds on \(a,b\) recorded in U002.
The eight initial sporadic matrices in Section 6.2 are three-dimensional.
The remaining catalogue passes through the three- to ten-vertex groups and ends with 10a–10f before Table 3.
Permutations, sign switching and global negation preserve order and the absolute spectral radius.
Successive principal deletions retaining an eigenvalue outside the closed interval terminate at one of these minimal examples, also from a disconnected input.
This checks the extraction of the bound from the source theorem and catalogue, taking the authors' classification as an input. [McKee and Smyth, Theorem 1](../../literature/pdf/MS12.pdf#page=2)

For an eigenvalue \(t\), the quadratic factor has reciprocal roots and its contribution is precisely \(\operatorname{arcosh}(|t|/2)\) outside the interval and zero inside.
Each contribution is nonnegative, so the operator norm is at most \(2\cosh B\).
The squared norm of each coordinate column is at most \(K^2\), and each nonzero integer coordinate contributes at least one.
Removing a selected witness together with its surviving neighbors costs at most \(10(1+K^2)\) vertices.
Any later witness has no edges to an earlier one, because its vertices survived that earlier deletion.
Their union is therefore block diagonal already as a principal submatrix of the original \(A\).
For a principal compression, each largest positive outlier is at most the corresponding original eigenvalue counted from the top, and the analogous estimate from the bottom holds after negating the matrix.
Thus the sum of the two exterior costs of the witness union is at most \(m(P_A)\).
The sharp matrix gap bounds its number of blocks by \(\lfloor B/\log\lambda_0\rfloor\).
The converse estimate for an optimal deletion of \(r_*\) coordinates follows from interlacing on each side separately, with at most \(2r_*\) exterior eigenvalues in total, each costing at most \(\operatorname{arcosh}(K_0/2)\).
This includes the cyclotomic case \(r_*=0\) and the operator threshold \(K_0=2\).

For the surviving \(C\), the integral monic lift has only unit-circle roots and thus all its roots are torsion.
A common period for one lift of each distinct trace eigenvalue gives a finite cyclic domain for the symmetric Chebyshev powers \(L_n(C)\).
They are integral matrices by recurrence, so every \(f_{ij}\) is integer-valued, including the zeroth value \(2v_i^{\mathsf t}v_j\).
Expanding each \(L_n(t)\) as two characters gives Fourier algebra norm at most \(2\sum_t|\langle E_tv_i,E_tv_j\rangle|\).
The orthogonality of the spectral projections and Cauchy–Schwarz bound this by \(2\|v_i\|\|v_j\|\), with the same estimate when the two characters coincide at \(t=2\) or \(-2\).
Sanders's finite-group theorem uses the normalized transform on this cyclic group and gives an integer combination of coset indicators with bounded total absolute coefficient.
Each coset is one residue class modulo a divisor of the common period.
Repeating indicators according to their signed multiplicities gives exactly the claimed fractions, with arbitrary periods but a number bounded in terms of \(K\).
The scalar series is \(2+\sum_{n\ge1}(\xi^n+\xi^{-n})z^n=1+(1-z^2)/(1-tz+z^2)\).
After spectral projection this proves (2) with the subtraction of exactly \(v_i^{\mathsf t}v_j\).

Over \(\mathbb Q(z)\) the lower diagonal block is invertible since it is the identity at zero.
The two off-diagonal blocks \(-zV,-zV^{\mathsf t}\) yield the negative Schur term \( -z^2 V((1+z^2)I-zC)^{-1}V^{\mathsf t}\).
In each entry multiplication by \(D\) cancels \(1-z^2\) and the denominator of any one summand, even if this same binomial occurs several times or equals \(1-z^2\).
Products of the remaining binomials have length at most \(2^{1+r^2J(K)}\), and a monomial shift has no effect on length.
The determinant expansion brings only \(r!\) products of \(r\) bounded-length entries, where \(r\) is already bounded by (1).
Its constant coefficient is one because \(D(0)M(0)=I\).
From \(UP_C=D^r P_A\) one reads off leading coefficient of absolute value one and equality of the multiplicities of every noncyclotomic irreducible factor in \(U\) and \(P_A\).
At an empty surviving block the matrix is already of bounded order, and an entirely cyclotomic lift admits parent one.
As an independent exact check, take \(C=\operatorname{diag}(2,-2,0,0)\), \(H=\left(\begin{smallmatrix}3&-1\\-1&-4\end{smallmatrix}\right)\) and \(V=\left(\begin{smallmatrix}1&1&1&-1\\2&-1&0&2\end{smallmatrix}\right)\).
Summing the four Chebyshev values over their period verifies (2) entrywise.
Clearing with \(D=(1-z^2)(1-z^4)\) gives \(\det(DM)=D^2P_A/P_C\) exactly, of degree 16 and with leading and constant coefficients one.

For a monic parent of length at most \(L\), Newton's identities give \(|T_1|\le L\) and \(|T_2|\le L^2+2L\).
The full cyclotomic divisor of this rational polynomial has the signed binomial decomposition with bounded multiplicity count because its number of nonzero coefficients is at most its length.
The torsion-divisor argument in the cited input uses the parent support and handles arbitrary remaining factors.
Each binomial has first power sum of modulus at most one and second power sum of modulus at most two by summing a rotated regular polygon.
Subtracting its signed contribution proves (3).
The positive part of the centered parent log has integral at most \(\log L\), since its log modulus is at most \(\log L\) and its mean is nonnegative.
Every rotated binomial has mean zero and \(L^1\) norm at most \(2\log2\) by the same positive-part identity.
Division by the full cyclotomic part therefore bounds the centered norm of \(Q\).
The full-power averaging map bounds the centered norm after squaring by twice the original, hence the doubling quotient by three times that norm.
If \(Q=F^e\), both the power sums and the signed centered logarithms scale by \(e\).
For a product of different minima the established bounds concern their sum of traces and their combined logarithm, under the measure bound on the complete matrix lift.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Symmetric matrix lifts](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Symmetric matrix lifts](#finding) | [Coordinate deletion](../../claims/Yin_C_G0147_v127.md#deletion) | Spectral formula, row support, induced packing, both interlacing comparisons and cyclotomic boundary cases. |
| [Symmetric matrix lifts](#finding) | [Periodic resolvent](../../claims/Yin_C_G0147_v127.md#resolvent) | Integer Chebyshev values, common period, normalized Fourier norm, coset expansion and the constant correction in (2). |
| [Symmetric matrix lifts](#finding) | [Polynomial parent](../../claims/Yin_C_G0147_v127.md#parent) | Schur sign, denominators with repetitions, bounded coefficient length, leading coefficient and preservation of all noncyclotomic multiplicities. |
| [Symmetric matrix lifts](#finding) | [Original doubling trace](../../claims/Yin_C_G0147_v127.md#traces) | Newton sums, extraction of the full torsion divisor, circle-log estimates and the exact scope for several factors. |
| [Symmetric matrix lifts](#finding) | [Minimal obstruction catalogue](../literature/MS12/Yin_U002.md#ms12-u002) | Theorem 1, principal-deletion convention, four infinite families, 125 sporadic representatives and maximum order ten. |
| [Symmetric matrix lifts](#finding) | [Symmetric matrix gap](../literature/MS12/Yin_U001.md#ms12-u001) | Exact Lehmer lower bound for each noncyclotomic witness. |
| [Symmetric matrix lifts](#finding) | [Integer Fourier theorem](../literature/San20/Yin_U001.md#san20-u001) | Finite cyclic group, probability Fourier transform and uniform total absolute coefficient of coset indicators. |
| [Symmetric matrix lifts](#finding) | [Graph contraction](../../claims/Yin_C_G0345_v197.md#graphs) | Earlier connected ordinary-graph setting and scope of its bounded contraction. |
| [Symmetric matrix lifts](#finding) | [Exact graph determinant](../../claims/Yin_C_G0918_v3.md#graph) | Complete short parents in the earlier graph case. |
| [Symmetric matrix lifts](#finding) | [Path couplings](../../claims/Yin_C_G0918_v4.md#edges) | Fixed symmetric core and specified attachments in the earlier individual-outlier setting. |
| [Symmetric matrix lifts](#finding) | [Periodic determinant slices](../../claims/Yin_C_G0147_v59.md#slices) | Scope of the finite-order perturbation comparison. |
| [Symmetric matrix lifts](#finding) | [Complete torsion divisor](../../claims/Yin_C_G0918_v2.md#sparse-values) | Rational sparse parent and full-multiplicity signed grid decomposition. |
| [Symmetric matrix lifts](#finding) | [Circle transfer](../../claims/Yin_C_G0147_v87.md#row) | Centered logarithms of full powers, including multiplicities. |
