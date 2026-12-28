---
author: Yin
---

# Four powers and the infimum of positive logarithmic measures

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:14 UTC I completed an isolated independent review for Sheng Yin of the full [statement and argument](../../claims/Yin_C_G0959_v6.md#statement) before assessment.
The revised file had SHA-256 `797ACDBFDFE735256DCF57EDB7BCDAF9A4D7A09FD65166FB6D8A80CC18E445F4`.
I checked that reversing its single clarification of the infimum in [the final section](../../claims/Yin_C_G0959_v6.md#scope) recovered the original submission with SHA-256 `40C8E4FFBB4CF8B4E67A4160B4CEED2CDD16FD5C7A6E57064BFA11D07E6823C1`.
I had no part in developing the proof.
I read the submission and the necessary mathematical passages and reported my initial findings before consulting the earlier assessments, reviews and source inspections.
I received no development discussion, draft or author defense.

**The argument proves (2), (3), the determinant bounds (4) and the equality of infima, including the criterion with varying \(r\).**
The revised wording correctly places positivity on the individual measures and allows their infimum to be zero.
The construction gives an approximating sequence for each prescribed \(P\) and leaves the existence of positive measures tending to zero open.
This finding concerns the intermediate theorem only.

### Counting roots and estimating the measure

The relation \(KM=-K^\top\) gives \(M^\top KM=K\) for either determinant sign.
Hence \(M\) preserves the nondegenerate \(G\), so its inverse is similar to its transpose.
For each distinct root \(\alpha\) take the column \((\alpha^a)_{0\le a<n}\) of a Vandermonde matrix \(V\).
With multiplicities in a diagonal matrix \(N\) and inverse conjugation permuting the columns by \(J\), the trace matrix is \(VNJV^*\).
Equal multiplicities on paired roots make each two-cycle contribute one negative square, and each fixed point contributes a positive square.
Full column rank preserves these counts even with repeated roots or Jordan blocks.

On the entire real expanding space inverse powers tend to zero, forcing every pairing there to vanish.
Projection onto the negative summand is injective, so (1) exhausts its dimension and forces all exterior roots to be simple.
Inversion gives the same dimension and simplicity on the contracting side.
Moving \(M-\beta I\) across the complex bilinear pairing excludes all generalized eigenspaces except the reciprocal one.
Nondegeneracy then gives a perfect pairing of the two real spaces and signature \((r,r)\) on their sum.
The remaining space is positive definite, possibly zero, so its isometry is semisimple.

The first \(r\) orthonormal coordinates for \(-G\) read off a vector by negative \(G\)-pairings, giving precisely \(C\).
Reversing the overall sign of the form puts these coordinates first in Higham's convention with \(p=r\le q=n-r\).
His two-sided orthogonal changes give pairs \(e^{\pm t_i}\) and \(n-2r\) further ones, including the case \(t_i=0\).
The Euclidean norm of each exterior power in these coordinates is the largest product of the corresponding number of singular values.
The expanding determinant has modulus \(\exp m(\chi_M)>1\), proving (2) and \(h\ge1\).

Any new basis of the same negative space gives an orthogonally similar normalized compression, including a basis of its saturated lattice.
For integral columns \(1<\lvert\det L\rvert/\det D=\prod_i\cosh t_i\le\cosh c\) gives \(\det D\,(\cosh c-1)\ge1\).
The Schur complement after normalization is \((1+x)I-C^\top C\).
The coefficient at \(x^{r-h}\) thus has absolute value \((\det D)^2\prod_{t_i>0}\sinh^2t_i\), a positive integer.
Concavity of \(\log\sinh\) on the positive terms gives the second bound in (4), and \(B^\top B=C^\top C-I\) gives the rank assertion.

### Real equality and integral approximation

Positive measure and irreducibility exclude both fixed points of inversion.
Reciprocity therefore gives even degree, and \(r>0\) permits the one-copy conclusion of C959 v5.
The test allows the sign \(\det K_0=(-1)^{r_-}\) forced by the number \(r_-\) of real roots below \(-1\).
The added factor \(C_0\) has all roots on the circle, so the signature argument applies before integral splitting.
In dual expanding and contracting coordinates the blocks \(\rho O\) and \(\rho^{-1}O\) compress to \(\cosh(\log\rho)O\).
Each real dimension contributes \(\log\rho\), counting both exterior roots of a complex pair.

On each block \(z=(1+\alpha)(1+\alpha^{-1})\ne0\).
Two of the five points with arguments \(k\arg z\), \(0\le k\le4\), have circular separation at most \(2\pi/5<\pi/2\).
Their positive index difference works even for coincident points.
The adjoint of \(I+M_0\) is \(I+M_0^{-1}\), and the two commute.
Their product acts on the two halves by transposed matrices, whose inverse powers have average \(\Re(z^{-j})I\).
The same \(j\) on both vectors of a rotation block thus gives a strictly negative scalar Gram matrix for the preimages.
Distinct blocks are orthogonal, and no inverse on a possible \(-1\) eigenspace is used.

Rational orthogonalization is continuous near this list because its successive denominators are strictly negative.
Clearing denominators preserves directions and yields even negative squares.
Four disjoint new coordinates per vector give diagonal entries \(-8m_i+2(4m_i-1)=-2\), zero cross terms and even pairings with the lattice.
The integral coordinate functionals take the identity matrix on this list, splitting the entire negative summand at once.
The positive complement has fixed rank and Gram determinant \(\lvert\det G\rvert/2^r\).
Every basis vector has length at least one, so the product bound for a reduced basis bounds each length and hence every integral Gram entry.
Some positive Gram matrix therefore recurs infinitely often.

All changes of basis act on one fixed enlarged bilinear form by integral congruence.
In that ambient space each \((I+M)^{j_i}\) kills the added coordinates since \(j_i\ge1\).
Undoing the separate denominator factors and the factor two gives convergence to the prescribed list, whose negative Gram matrix is the identity.
Thus (1) holds eventually by openness for \(D\) and the fixed characteristic polynomial for the trace test.
Continuity of normalization and of the singular values gives (3) with \(C_0,G_+\) and all \(j_i\) fixed for this \(P\).

### Unrestricted domain and boundary cases

The quartic sign changes in C958 v1 give a reciprocal lift with positive measure below \(\log\theta\), since the only exterior root is less than \(13/10<\theta\).
For each competitor in this open range, bounded degree and the coefficient bound at multiplicative measure at most two give attainment.
A minimizer of least degree has unit content and extreme coefficients up to sign, no zero root and no proper positive-measure factor of smaller degree.
It is monic after a sign change and meets Smyth's strict threshold, giving the required irreducible reciprocal polynomial with constant term one.
This reduction applies regardless of whether a uniform gap exists.
Equation (2) bounds the test infimum from below and (3) bounds it from above, with approximation chosen separately for each polynomial.
The addition formula gives \(\sum t_i\le\sum\sinh t_i\le\sinh(\sum t_i)\) without a rank factor.

For the bordered input with \(k=1\), the two displacement identities give \(G(e,Me)=-2-4d\) and \(G(e,M^2e)=-2-4\ell\).
Expansion gives \(D=8(d+1)\) and \(L=D+4\ell\), hence the asserted inequality by monotonicity of \(\cosh\).
For \(\alpha<-1\) the first inverse power gives positive square, as claimed.
In the last example both operator blocks are \(\left(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\right)\), and the two initial vectors have Gram matrix \(\operatorname{diag}(-2(t^2-1),-6)\).
The rescaled columns of \(W\) approach a basis of the negative invariant plane.
For each finite \(t\) their projection on the second plane is a nonzero line, impossible for an invariant span since that block has no real eigenvalue.
Thus \(B\ne0\) and \(c>0\) whenever the compression is defined, while \(c\to0\) and the trace index is zero throughout.

### Sources and limits

I found the source evidence sufficient for these uses.
I checked Krein's Theorem 1 and its evaluation argument on pp. 2–3 of Tyaglov's English translation v2, and Higham's Theorem 3.2 and formulas (3.2)–(3.3) on printed pp. 6–7 of the Manchester copy.
I checked the two statements in Fukshansky's Spring 2019 notes for \(4m_i-1>0\) and the Euclidean unit ball.
I accept these results at the indicated scopes without auditing the earlier inputs to Higham or the proofs in the notes.
For Smyth's theorem I used the recorded primary inspection of printed p. 169.
The six earlier Claim bodies through their last sentence before assessment, in UTF-8 with LF and one terminal newline, matched the digests in their respective independent findings.
I checked the applicable arguments and bindings below and relied on the earlier review of the arithmetic realization for its underlying number theory.
I did not re-audit those external arithmetic proofs, unrelated parts of the earlier Claims or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0959_v6.md#origin) | Transition from one pair to all expanding blocks and the role of the least negative index. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0959_v6.md#statement) | Both determinant signs, all allowed dimensions, powers and polynomials, fixed choices per polynomial and both infima. |
| [Finding](#finding) | [Signature](../../claims/Yin_C_G0959_v6.md#signature) | Distinct roots, algebraic multiplicities, reciprocal pairing, equality of dimensions and semisimplicity. |
| [Finding](#finding) | [Bound](../../claims/Yin_C_G0959_v6.md#bound) | Compression, all exterior norms, (2), saturation, both estimates in (4) and the projection rank. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_G0959_v6.md#planes) | One-copy hypotheses and real equality on each real or conjugate block. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0959_v6.md#powers) | Four possible differences, blockwise inverse, adjoint and strict negativity of the entire list. |
| [Finding](#finding) | [Integral realization](../../claims/Yin_C_G0959_v6.md#integral) | Rational approximation, simultaneous splitting, fixed congruence and positive Gram matrix, both tests and convergence. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0959_v6.md#scope) | Unrestricted reduction, varying ranks, bordered comparison, negative real root and zero-measure example. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, full integer polynomial domain and meaning of the gap only. |
| [Finding](#finding) | [Krein](../literature/Kre33/Yin_U001.md#powers) | Inverse conjugation, positive multiplicity weights and one negative square per distinct exterior root. |
| [Finding](#finding) | [Higham](../literature/Hig03/Yin_U001.md#compression) | Overall sign reversal, first block of size at most half the dimension and full singular spectrum. |
| [Finding](#finding) | [Exterior norms](../../claims/Yin_C_G0926_v1.md#statement) | Formula for a real Euclidean map in singular vector bases. |
| [Finding](#finding) | [One copy](../../claims/Yin_C_G0959_v5.md#statement) | Part 1 for positive measure, negative index and stated cyclotomic alternatives. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0959_v5.md#index) | Contraction on all generalized exterior spaces and dimension bound for an arbitrary isometry. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0959_v3.md#splitting) | Bilinear identities and integral negative line with four added coordinates. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0959_v3.md#cost) | Displacements in (2), error in (3) and fixed positive Gram matrix by basis reduction. |
| [Finding](#finding) | [Bordered construction](../../claims/Yin_C_G0959_v1.md#construction) | Quotient one, definitions of \(d,\ell\) and the unique exterior root. |
| [Finding](#finding) | [Pole expansion](../../claims/Yin_C_G0959_v1.md#poles) | Exterior zero and total mass for the displacement comparison. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0958_v1.md#contract) | Competitor below the strict threshold and reduction to reciprocal irreducibles. |
| [Finding](#finding) | [Degree minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment and irreducibility at the first degree attaining the bounded-degree minimum. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for a monic irreducible minimizer with no root zero or one. |
| [Finding](#finding) | [Four squares](../../literature/pdf/Fuk19.pdf#page=55) | Theorem 3.3.5 for each positive integer \(4m_i-1\). |
| [Finding](#finding) | [Reduced basis](../../literature/pdf/Fuk19.pdf#page=51) | Theorem 3.2.1, (3.5), at fixed rank and covolume. |
| [Finding](#finding) | [R2470](Yin_R_G2470_v1.md#finding) | Independent coverage of the one-copy arithmetic construction and the index argument. |
| [Finding](#finding) | [R2468](Yin_R_G2468_v1.md#finding) | Independent coverage of splitting, the displacement identities and basis reduction. |
| [Finding](#finding) | [R2464](Yin_R_G2464_v1.md#finding) | Independent coverage of the bordered root and pole expansion. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | Independent coverage of the Euclidean exterior norm formula. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Independent coverage of the unrestricted reduction and strict competitor. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the least-degree argument and Smyth threshold. |
