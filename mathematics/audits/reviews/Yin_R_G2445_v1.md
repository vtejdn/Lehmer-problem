---
author: Yin
---

# Independent review of the lattice isometry group for a totally real trace

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-28T06:47 UTC I found the full [statement and argument of C957 v2](../../claims/Yin_C_G0957_v2.md#statement) supported, including the converse lattice construction.
I read \(G\) as the linear isometry group of the lattice and the unique line as the one realizing the normalized action of all its members when some member is not \(F\)-linear.
For each fixed bound on \(k\), the smallness threshold is uniform in the polynomial, the lattice, the metric and the isometry.
Only the zero measures of the two lifts use the strict record condition.
The separate sign changes and the resulting group size estimate use odd \(S(0)\).

I reviewed for Sheng Yin in an isolated agent context and took no part in developing either proof.
I verified the pre-assessment SHA-256 values `5F322AC1680DAF7CE924D24FA86DC05E64FD6F9964380F4AD7549AD4823D8098` for v2 and `4C50C99545EFF09B48EDB7CA5450275A01087B341B9C6A974589F927EE88D309` for v1.
I formed and reported my initial findings from the fixed mathematics and its necessary inputs before consulting dependency decisions, prior findings, source evidence or the allocation.
The following checks of v1 cover the steps used in v2 independently of any assessment of v1.

### A uniform perturbation estimate

The right polar factor \(S_A=(A^*A)^{1/2}\) is unchanged by left multiplication by \(V\), even though \(VA\) need not be normal.
Normality of \(A\) gives singular expansion \(\mu\), and both determinants have modulus one.
Thus C950 v1 (1) gives the two logarithmic errors \(\mu,2\mu\) as upper bounds and \(0\le m(\chi_{VA})\le\mu\).

The Hermitian parts of any common rotation of \(U,VU\) differ by a sum of two matrices of rank at most \(h\) each.
Intersecting the positive subspace above a threshold with the kernel of this difference preserves strict positivity at a cost of at most \(2h\) dimensions in either direction.
This proves the arc estimate with multiplicities, also after moving endpoints off the spectra or inverting the points.
Each normalized logarithm of a unitary linear factor has boundary argument of slope \(1/2\) and a jump of \(-\pi\) at its zero.
Equal degrees cancel the slopes, so between any two regular points the argument of the quotient changes by at most \(2\pi h\) in absolute value.
The \(1/j\) coefficient magnitudes give \(L^2\) boundary convergence for each factor.
The quotient logarithm has constant zero and no negative frequencies, so its real and imaginary parts have equal \(L^2\) norms and zero means.
The oscillation therefore bounds the real part in \(L^1\).

For \(h\le h_0\) take the fixed norm bound \(3+2\pi h_0\) in C147 v198 (1) and require \(\mu\le1\) and \(2\mu<\delta(3+2\pi h_0)\).
Reversal gives two integral polynomials with constant one and unchanged measures.
Common roots pose no restriction, and every factor in the finite signed product has mean log modulus zero.
This proves (3) without any invariant lattice or bound on the degree.

### Normal form, strict decrease and the square

Bounded degrees and bounded measure give only finitely many monic integral coefficient lists, so one can meet the degree threshold of C926 v47 with measure ceiling one.
Positive measure supplies a real exterior embedding since the trace is totally real.
If all embeddings were real, \(e^\mu<\sqrt 2\) would make every factor of the nonzero integral norm of \(\alpha^2-1\) smaller than one in modulus.
At a nonreal pair conjugation exchanges the two coordinates and the normal metric gives them equal weights.
The two columns for an \(F\)-linear map \(M_a+M_bJ\) then force \(a=0\) or \(b=0\).
An isometric multiplier has real image \(1\) or \(-1\) at the real embedding, and the square of \(M_bJ\) has positive multiplier at the nonreal pair.
Hence this square is the identity and the product of any two such maps is a scalar sign.

For a rational isometry, \(A\) and its conjugate are normal in the same metric.
In the classification of C926 v47 the source and target weights before rescaling therefore coincide.
In v1 the quadratic terms in \(b\) give \(p_s=p_t\) because no \(\delta_x\) vanishes.
A nonzero cross term would make one row of \(T\) diagonal and hence all rows by Galois covariance of the rational map in embedding coordinates.
This would give an \(F\)-linear map.
Thus the rescaled weights agree within each real pair and automatically within each nonreal pair.
At a real embedding the resulting equality of moduli forces \(t/s=\pm1\), giving the asserted orthogonal splitting and normalization.

For the strict inequality in v1, multiplication verifies that \(A\) preserves the form with blocks \(I,4I-H^2\) in the two copies with trace weights.
The diagonal action of \(T,I\) preserves it as well.
The exterior generalized subspace is totally isotropic by decay of inverse powers, so its dimension is at most the number \(\ell>0\) of exterior roots of \(P\).
In the positive metric equality of measures would require the exterior subspace to have dimension \(\ell\), since a smaller wedge omits a singular value above one.
The strict gap after them forces the maximizing wedge to span the exterior wedge line of \(A\).
The recovered exterior subspace would therefore be invariant under the diagonal action.
Its vectors \((\delta_x e_i,e_i)\) are determined by their second coordinates, so \(T\) would fix at least one coordinate vector and by rationality all of them.
This excludes equality for any \(T\ne I\), including the square when nonidentity.

The rational intersection \(\Lambda\) is full in \(X\) and primitive in \(L\), so its reduction injects and intertwines \(H\).
On a cyclic reduction of \(L\), the dimension \(2n\) and the annihilating polynomial \(\bar P\) identify the module with \(\mathbb F_2[z]/(\bar P)\).
Multiplication by \(z^{-1}(z+1)^2\) has nullity \(\deg\gcd(\bar P,(z+1)^2)\), including at repeated factors.
On arbitrary \(L\), (4) follows from \((B-I)L\subseteq\Lambda\) and \(B|_{\delta X}=I\).
It bounds the reduced rank of \(I-T\) by \(k\).
Orthogonality makes \(T\) semisimple, so the sum of order \(a\) principal minors of \(I-T\) is the nonzero product \(\prod_{\lambda\ne1}(1-\lambda)\) over the spectrum of \(T\) with multiplicity.
Reduction of each minor gives at least \(\max(0,a-k)\) even rows after integral row operations.
After both signs are removed, the residual monic integral factor evaluated at \(-1\) has modulus at least one.
For \(b>0\) the mean square of \(|1+\lambda|\) on this list is at least one, so the mean square of \(|1-\lambda|\) is at most three.
The resulting bound \(2^{a-k}\le 2^{a-b}3^{b/2}\) also holds for the empty list.
Thus (5) gives a fixed rank bound for \(B^2-I\), and lattice preservation gives integrality for \(B^2A\).
Equation (3) contradicts strict decrease unless \(B^2=I\).
Applying the involution identity to products proves commutativity.

### The common line and both compressions

The normalized minus space of a non-\(F\)-linear member has dimension strictly between zero and \(n\), since either endpoint would give scalar actions on both lines.
Its nonzero vectors determine \(X\), and the fixed space of the normalized member contains exactly one \(F\)-line, \(\delta X\).
If two moving lines differed, their minus spaces would intersect trivially and the commuting projections onto them would have product zero.
The product involution would then have minus space meeting both lines nontrivially and fixed space containing no \(F\)-line.
This rules out both normalizations and the \(F\)-linear case.
Commutativity makes every \(F\)-linear member preserve the minus space and hence its \(F\)-span.
The two scalar signs on the orthogonal lines give the stated direct product, and (4) with \(T=I-2E\) gives (1).

Both \(EH\) and \((I-E)H\) preserve \(\Lambda\) by inclusion.
Factoring off the zero action on the corresponding quotient gives each integral compression polynomial.
In v1 the Schur complement multiplied on the right by \(zI-H/2\) gives \(z^2I-z(I+T)H/2+T\) without commuting \(H\) and \(T\).
The identity extends from generic \(z\) by polynomial equality.
The minus rows for \(I-2D\) contribute \(z^2-1\) each and the remaining diagonal block is \(z^2I-zH_{\ker D}+I\), proving (6) for either choice.
The complementary reflection needs only this integral output for (3).
Each lift has degree below \(2n\) and measure strictly below \(\mu\), forcing zero on a strict record.
Taking \(D\) of the smaller rank contradicts (3) along any subsequence with that rank bounded.
This gives uniform divergence over the splittings.
Conversely the \(F\)-basis \(1,\alpha\) makes \(L'=\Lambda\oplus\alpha\Lambda\) a full lattice.
Multiplication by \(\alpha\) and its inverse preserves this lattice since \(H\Lambda\subseteq\Lambda\), \(\alpha^2=\tau\alpha-1\) and \(\alpha^{-1}=\tau-\alpha\).
The involution changes \(a+\alpha b\) by \(-2Ea-EHb\in\Lambda\) and is orthogonal for the equal pair weights.
This construction requires no nullity bound.

### Characters and scope

Odd \(S(0)\) makes \(H\) invertible modulo two on \(\Lambda\), so (1) on \(H\Lambda+2\Lambda\) gives \(E\Lambda\subseteq\Lambda\).
For any nontrivial occurring character of \(G_0\), one minus projection acts first and sends \(2L\) into \(\Lambda\).
The other factors preserve \(\Lambda\), giving the separate sign change on the original lattice.
These changes test the independence of the characters one by one.
The characters have trivial joint kernel by faithfulness on \(X\), so their number equals \(\log_2|G_0|\).
With at least two such characters, each separate minus rank is proper and the sum of all these ranks is at most \(n\).
Uniform divergence makes their number \(o(n)\).
With at most one character or only \(F\)-linear members the group has order at most four.

I found no missing source input in this use of the fixed arguments.
I used the accepted classification and logarithmic quotient theorem at the scopes of R1854 and R1472, without reauditing the earlier group theory or harmonic analysis on which they depend.
The recorded inspection of Hay59 covers Jensen's formula for these polynomials, including zeros on the circle.
I checked the polar estimate, single-factor phase and record definition against the cited passages and their review bindings.
I did not recheck original external proofs, the remainder of C957 v1 or Task completion.
The result excludes the skew-adjoint term for the normalized lattice action in this range and gives no existence claim for a nontrivial splitting or an integral output without a common lattice.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 v2 origin](../../claims/Yin_C_G0957_v2.md#origin) | Provenance and distinction between lattice preservation and integral characteristic polynomial. |
| [Finding](#finding) | [C957 v2 theorem](../../claims/Yin_C_G0957_v2.md#statement) | All four assertions, cyclic reductions, uniformity in bounded nullity, record and parity qualifications. |
| [Finding](#finding) | [C957 v2 perturbation](../../claims/Yin_C_G0957_v2.md#rank) | Equation (3) for arbitrary signatures, arc counts, boundary norms and the fixed comparison threshold. |
| [Finding](#finding) | [C957 v2 square](../../claims/Yin_C_G0957_v2.md#square) | Real and nonreal embeddings, both types of maps, (4)–(5), strict decrease and commutativity. |
| [Finding](#finding) | [C957 v2 common line](../../claims/Yin_C_G0957_v2.md#line) | Uniqueness for the normalized action, direct product, commuting projections and (1). |
| [Finding](#finding) | [C957 v2 compressions](../../claims/Yin_C_G0957_v2.md#compressions) | Both complementary outputs, (6), uniform dimension conclusion and converse construction. |
| [Finding](#finding) | [C957 v2 characters](../../claims/Yin_C_G0957_v2.md#characters) | Separate signs, independence, (2), bounded cases and limit of the exclusion. |
| [Finding](#finding) | [C957 v1 origin](../../claims/Yin_C_G0957_v1.md#origin) | Comparison of the rational output problem and the common lattice question. |
| [Finding](#finding) | [C957 v1 conventions](../../claims/Yin_C_G0957_v1.md#selection) | Normal metrics, embedding weights and characteristic polynomial convention. |
| [Finding](#finding) | [C957 v1 singular values](../../claims/Yin_C_G0957_v1.md#proof) | Exterior power bound and covariance of rational maps only. |
| [Finding](#finding) | [C957 v1 inverse pairs](../../claims/Yin_C_G0957_v1.md#degeneracy) | Two columns at a nonreal pair, independently of the record hypotheses. |
| [Finding](#finding) | [C957 v1 real trace](../../claims/Yin_C_G0957_v1.md#real) | Isometry specialization, equality of rescaled weights, sign and converse metric. |
| [Finding](#finding) | [C957 v1 descent](../../claims/Yin_C_G0957_v1.md#strict) | Entire strict inequality for every nonidentity rational orthogonal trace map, without integrality. |
| [Finding](#finding) | [C957 v1 determinant](../../claims/Yin_C_G0957_v1.md#test) | Schur complement, minus factor, vanishing skew-adjoint term for an involution and the resulting compression. |
| [Finding](#finding) | [C926 v47 classification](../../claims/Yin_C_G0926_v47.md#statement) | Necessity in (1)–(2) at ceiling one for an isometric conjugacy. |
| [Finding](#finding) | [C926 v47 metrics](../../claims/Yin_C_G0926_v47.md#weights) | Equal rescaled weights in (12) and scalar cases. |
| [Finding](#finding) | [C926 v47 reduction](../../claims/Yin_C_G0926_v47.md#binary) | Primitive intersection, cyclic quotient and principal minors adapted to \(I-T\). |
| [Finding](#finding) | [C950 v1 polar estimate](../../claims/Yin_C_G0950_v1.md#polar) | Equation (1) for both matrices of determinant modulus one. |
| [Finding](#finding) | [C934 v15 phase](../../claims/Yin_C_G0934_v15.md#phase) | Individual normalized logarithms, jumps and radial convergence only. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Finite signed quotient in (1) for each fixed rank bound. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Degree minimum in (9) applied to each integral reciprocal lift. |
| [Finding](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula (1.2) with integrable boundary zeros. |
| [Finding](#finding) | [R1854](Yin_R_G1854_v1.md#finding) | Independent classification and integral reduction at the stated measure ceiling. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Independent coverage of the bounded quotient theorem for general constant-one inputs. |
| [Finding](#finding) | [R2428](Yin_R_G2428_v1.md#finding) | Polar determinant comparison and its source scope. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Boundary argument and convergence scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record definition with all integer competitors. |
| [Finding](#finding) | [S39 allocation](../../strategies/Yin_S_G0039.md#allocation) | Provenance of the common lattice test only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the intermediate result only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the unrestricted question. |
