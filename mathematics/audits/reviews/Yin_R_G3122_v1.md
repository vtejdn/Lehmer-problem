---
author: Yin
---

# Integral Lorentz isometries, shortening a negative cycle and prescribed factors

## Finding

At 2027-01-01T01:54 UTC I found no mathematical gap in the statement or proof of C1020 v3, including (1) through (5) and the application to a fixed even realization.
The dimension bound requires an integral orthogonal summand with the specified signed cycle.
The exponential lower bound concerns the prescribed polynomial \(G_j\).
This intermediate finding gives no Task verdict and leaves open the choice of arbitrary additional factors for a prescribed Salem number.

I conducted this isolated review for Sheng Yin as a separate agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1020_v3.md` with SHA-256 `17589C90AD19787385802724869F8A2BD2F865ABF93C612CFDC0912AB088F019`.
The assignment supplied the objective, the fixed candidate and the points requiring particular scrutiny.
I formed my initial findings from the candidate and the relevant mathematical passages of C1020 v1 and the cited source units with assessment histories withheld.
I then checked the selected v1 decision, the corresponding parts of R3115 v1, the source inspection evidence and the v2 statement cited for motivation.
The v1 text preceding its assessment history, ending with one newline, has the SHA-256 recorded in R3115.
I checked the v1 identities used here directly.
I used no development dialogue, drafts or author defense.

### Integral correspondence and spectrum

With \(N=n+1\), skew symmetry gives \(T^\top D=-DT\), so the two matrices \(T\pm I\) have equal Gram matrices for \(D\).
Since \(\det(I+T)=-2^n\), their quotient in (1) preserves the specified form.
Each minor of order \(n\) of \(I+T\) acquires \(n-1\) even rows by subtracting one fixed row from every other row, giving integrality of \(2(I+T)^{-1}\) also for \(n=1\).
Thus \(M\) is integral with inverse \(DM^\top D\) and \(\det(I-M)=2^N/(-2^n)=-2\).

Conversely, clearing the two factors \(I-M\) in the skew-adjointness identity gives \(2(D-M^\top DM)=0\).
Hence \(DT\) is skew and \(I+T=2(I-M)^{-1}=-\operatorname{adj}(I-M)\) is integral with diagonal one.
Modulo two the adjugate has rank at most one by the cofactor and kernel tests.
The diagonal forces both vectors of a rank-one factorization over \(\mathbb F_2\) to be all ones.
This proves every required parity, and \(\det(D+A)=-2^N/\det(I-M)=2^n\).
The inverse formulas recover the original matrices, and the factor multiplying \(\det(zI-M)\) in the pencil is \(2^{-n}\det(D)2^N/\det(I-M)=1\).

In v1 the image of doubling modulo \(B_0\mathbb Z^n\) has order \(\det(B_0)/2^{n-1}\) because \(B_0\) reduces to rank one modulo two.
The real determinant is positive by skew symmetry and continuity.
Elimination gives \(f(1)=1+2/q\).
For \(s=((z-1)/(z+1))^2\), the imaginary part of \(\sum_\theta c_\theta s/(1+\theta s)\) has the sign of \(\operatorname{Im}s\) away from singularities, since \(v\ne0\).
Singularities and negative real \(s\) can only give points on the circle, which also contains the excluded point \(-1\).
Strictly positive derivative on \(s\ge0\) gives the unique crossing at \(t^2\in(0,1)\) with two simple preimages, so \(t=1/r\).
The v1 vector \(x\) in (10) is \(\eta\) here.
Its mixed product satisfies \((1+t)w^\top\eta=1+t\|w\|^2\), giving the squared distance \(2/(\lambda q)\).

The Schur complement of \(B_0\) in \(I+T\) is \(-2/q\), and \(B_0^\top B_0^{-1}=-R\) gives the row sign in (7).
In particular \(Me_0=(q+1,qw)\) forces \(qw\) integral.
Subtracting the two scalar products in (6) bounds \(r-1\) by \(2/q+\sqrt{2/(\lambda q)}\|v\|\).
Since \(r-1\ge2/(\Lambda-1)\) and \(\|v\|\ge1\), this gives \(q\ll_\Lambda\|v\|^2\).
Also \(\|w\|^2\le3\) and \(\|C\|_{\rm op}\le nK\) give the bound for \(\|v\|\) in (8).
The Cayley eigenvalues are \(-r,r\) and \(i\cot(\theta/2)\) where applicable, so the operator norm bound in (2) needs no unit-circle root.

At \(0<x<1\) the pencil variable in v1 is \(-u\), and transposition preserves both the spatial determinant and the quadratic value.
The weights \(c_\theta/(r^2+\theta)\) sum to one.
Subtracting at \(1/r\) leaves the factor \(1-r^2u^2\) times a weighted average of \(1/(1+u^2\theta)\), bounded below by \(1/(1+u^2n^2K^2)\).
Every principal minor of even order of \(C\) is positive and odd because the reduction \(I+J\) squares to \(I\) and nonzero skew eigenvalues pair by conjugation.
Summing these terms including the empty minor and multiplying by \(2/(1+u)^{n+1}\) gives \((1+x^n)/(1+u)\) as the lower bound for the determinant factor.
The estimate also holds at \(u=1/r\).

### Realization and deletion

I accept GM02 Theorem 1.2 at the statement and signature scope documented in the cited author copy and U001.
The prescribed irreducible monic reciprocal \(S\) has both endpoint moduli one, \(2s=2\) roots off the circle and degree \(2(4k+1)\).
The signature \((8k+1,1)\) has the required sum, lower bounds, parity and difference divisible by eight.
The odd vector \(a\) has square \(-8k+8k+1=1\), so projection splits off its integral line and the characteristic congruence makes its complement even.
The orthogonal splitting gives unimodularity and the stated signature, allowing realization of \(S\) itself on this complement.
For \(k=0\) the polynomial hypotheses are vacuous since a monic reciprocal quadratic has endpoint values summing to four.
A negative cycle on the positive lines has characteristic polynomial \(z^\ell+1\) by its cyclic basis and \(\ell\)-th power, giving \(\det(I-M)=-2\) on the full lattice.

In the general case \(I-M_0\) is onto over the integers and all vectors in its image have even square.
At least one added vector has nonzero time coordinate since otherwise \(e_0\) would belong to the even lattice \(L_0\).
Every discarded vector is a signed spatial coordinate vector.
The geometric sum for \(2(I-Q_\ell)^{-1}\) gives (10), whose strictly lower entries are one and strictly upper entries minus one in the ordered basis with a single negative transition.
A principal compression to the survivors has exactly the shorter cycle transform, including zero for length one.
Sign changes restrict to the same diagonal conjugation, so the transition signs around the shorter cycle still multiply to minus one.
The complement has the retained integral Lorentz basis and the compression acts by the original transform on \(L_0\).
Inverting the transform therefore keeps the original isometry there and gives precisely \(S(z)(z^{\ell'}+1)\) on the new lattice.
The new \(C\) is a principal submatrix in the retained spatial coordinates, with no invariance assumption on the deleted lines.

### Dimension after deletion

Real eigenvectors for \(\lambda\) and \(\lambda^{-1}\) are null by isometry and span a nondegenerate plane since independent null vectors cannot be orthogonal in index one.
The sign of the pairing with a future null eigenvector distinguishes the timelike cones and is preserved by \(M\) and its inverse because the eigenvalue is positive.
On the plane skew-adjointness and \(T^2=r^2I\) give (9) with equality, and the invariant positive complement can only increase the difference between its two sides.
The \(L_0\) projection \(y\) of \(e_0\) has square \(-1-\sigma\).
Both \(Ty\) and \(My-y\) have nonnegative square by (9) and the equal-length timelike inequality in the same cone.
Removing these contributions from the squares of \(Te_0\) and \(Me_0-e_0\) gives the two bounds preceding (11).
The displacement bound holds also for the inverse cycle by orthogonality.
Pairing \((I-Q_\ell)^\top b\) with \((I+T_Q)b\) gives \(2\sigma\), and skew symmetry makes the squared norm of the second vector \(\sigma+\|T_Q b\|^2\).
Consequently \(4\sigma^2\le2q(\sigma+\|v\|^2)\), so (8) gives \(\sigma=O_{K,\Lambda}(n^2)\).

Unbounded shortened length relative to \(d\) at fixed \(K,\Lambda\) would give \(n/d\to\infty\) along a sequence and \(\ell=n-o(n)\).
The two exclusions in the group selection cost \(O(n^{1/2})\) and \(O(n^{7/8})\) members respectively.
Within a selected group, the differences from one member have square two and pairwise product one.
Their two-element supports meet in one coordinate with matching sign, and four distinct supports exclude a triangle.
The common signed coordinate gives (12), including the base member with the opposite sign.
An index shared by two groups would allow two differences meeting only there, contradicting their orthogonality.
Squaring (12) proves (13).
The identity \(X^\top X=I+bb^\top\) gives \(X^\top\xi=b\) and the displayed Gram matrix for \(X-\xi b^\top\).
Averaging over the group costs at most \(m_\beta^{-1/2}\) in norm for this contraction and the same for the signed coordinates, proving (14).

If groups with \(c_\beta\ne0\) contain a positive fraction along a subsequence, each of their indices has \(|\xi_i|\ge1/(2\beta)\) for large \(n\).
The unit norm bound on \(\xi\) and the bound on \(\sigma\) retain a positive fraction with \(a\sqrt n\le\beta\le A\sqrt n\) for suitable fixed \(a,A\), forcing \(\sigma\gg n^2\).
Uniform comparison by (14) makes \(s_*\) nonzero on this entire union of indices, with squared norm \(O(n)\).
Thus some bounded nonzero integer \(L\) occurs on at least \(\gamma n\) coordinates.
For each fixed \(D_1\), the norm error comparing \(s_\beta\) with \((\beta/\beta_*)s_*\) is uniformly \(o(1)\) over all large groups with \(\beta\le D_1\sqrt n\).
The repeated coordinates bound the distance of \(L\beta/\beta_*\) from an integer by \(o(n^{-1/2})\).
Multiplying by \(\beta_*=O(\sqrt n)\) forces exact equality \(L\beta=h_\beta\beta_*\).
The integral vector \(Ls_\beta-h_\beta s_*\) then has norm less than one and vanishes.
The remaining proportion outside the resulting line has upper limit \(O(D_1^{-2})\) for every fixed \(D_1\), proving \(|I^c|=o(n)\).

Orthogonality to the corresponding \(g_j\) puts the restrictions to \(I\) of all vectors in the real span of \(L_0\) in one line.
For \(y_0=y/\sqrt{1+\sigma}\), (9) gives \(b_0\ge r\), and \(Ty_0\) is orthogonal to \(e_0\) because it lies in that span and is orthogonal to \(y\).
Thus \(z=Ty_0/b_0\) is a spatial unit vector.
The component of \(Tz\) along \(y_0\) is \(b_0y_0\) and its time coordinate is \(b_0\sqrt{1+\sigma}\), giving \(\|Cz\|^2\ge b_0^2\sigma\).
Both \(z_I\) and \((Cz)_I\) lie on the line, so the projection of \(C_{I,I}z_I\) onto it vanishes by skew symmetry, including when \(z_I=0\).
The two remaining bounds \(K\sqrt{|I||I^c|}\) and \(K\sqrt{n|I^c|}\) give \(\|Cz\|=o(n)\), a contradiction.

### The null case

Discarding the null groups with \(m_\beta\beta<32n^{3/4}\) costs \(O(n^{3/4}\log n)\) members by summing reciprocals.
For two survivors (14) gives the bound \(8(1/32+1/32)=1/2\) on the nonnegative integer \(-2\langle u_\beta,u_{\beta'}\rangle\).
It vanishes, so all normalized spatial parts coincide.
Primitivity on the common future ray gives positive integer multiples \(k_j\), and (13) gives \(s_I=0\).
Hence \(H^2\ge |I|=n-o(n)\) and \(\sigma\ge a^2H^2\).

The two time coordinates equal \(p\) by isometry, and \(L_\pm>0\) by time orientation.
The component of \(d_\pm\) along \(s/a\) lies outside \(I\) and has signed length \(p-L_\pm/a\).
Subtracting its square from \(p^2-1\) bounds \(\|(d_\pm)_I\|^2\) by \(2pL_\pm/a\).
The projected displacement coefficients are \(k_j(a-L_\pm)+\epsilon_j(d_\pm)_{i_j}\).
The triangle inequality and \(q<p\) give \(aH|L_\pm/a-1|\le\sqrt{2p}(1+\sqrt{L_\pm/a})\), proving (17) for both signs.

The positive integer lower bound on \(c\) uses primitivity of \(Mu\) and the exclusion of eigenvalue one, since zero pairing would force equality of the two future primitive vectors.
In the extension by one positive line the null pair has negative mutual product \(-(p+1)\).
The squared norm of the perpendicular part of a null vector is \(2a_1a_2/(p+1)\).
Applying Cauchy–Schwarz to the two perpendicular parts with coefficient pairs \((a,L_+)\) and \((L_-,a)\) gives \(c(p+1)\le(a+\sqrt{L_+L_-})^2\).
By (17) this yields \(\sqrt p\le2a+2\sqrt{2p}/H+2p/(aH^2)\).
Absorbing the middle term for large \(H\) leaves either \(p\le64a^2\) or \(p\ge a^2H^4/64\).
In the first case (11) gives \(\|v\|^2\ge(1/32-H^{-2})\sigma^2/a^2\).
In the second \(q\ge p/2\) and (8) give \(\|v\|^2\gg_\Lambda a^2H^4\).
Both imply \(\|v\|^2\gg_\Lambda n^2\).

Using \(d_+=qw\) and (17) gives \(\|w_I\|\ll q^{-1/2}+(aH)^{-1}\).
For \(q\le a^2H^2\), integrality of \(qw\) gives \(\|w_I\|_1\le q\|w_I\|^2=O(1)\).
For \(q>a^2H^2\), Cauchy–Schwarz and \(\sqrt{|I|}\le H\) give the same bound.
The complement contributes \(o(\sqrt n)\) since \(\|w\|\le\sqrt3\).
Every entry of \(I+C\) is bounded by \(K\), so \(\|v\|^2\le nK^2\|w\|_1^2=o(n^2)\).
This contradiction proves (3) uniformly as \(\lambda\) decreases to one.
Now \(n=O_{K,\Lambda}(d)\) and \(ru\ge(\Lambda+1)(1-x_0)/((\Lambda-1)(1+x_0))>1\).
Equation (2) gives both parts of (4) after division of the value bound by \(1+x_0^{\ell'}\le2\).

### Numerical calibration and limits

The successive row differences give \(q=1\), \(w=e_1-e_2+e_j\), \(v^\top w=3\) and \(h=1\).
For the signed shift \(R\) and \(1\le i\le j\), the nonzero correlations \(w^\top R^i w\) at \(1,2,j-2,j-1,j\) are \(-2,1,-1,2,-3\).
These indices remain distinct at \(j=5\).
Substituting in the rank-one determinant expansion yields \(F_j\), with the identity extending across singular values by polynomial equality.
As a separate arithmetic check I evaluated the pencil by exact integer determinants at \(z=-2,-1,\ldots,j-1\) for \(5\le j\le12\), obtaining \(2^j F_j(z)\) before normalization.
The general argument uses the correlations for every \(j\ge5\).

The cubic pairs at \(3\) and \(7/2\) are \((-1,-11)\) and \((27/8,-153/8)\), giving opposite signs for \(F_j\).
The sign of \((1-\lambda_j)A_2(\lambda_j)\) is positive, so uniqueness puts \(\lambda_{j+1}\) strictly between \(3\) and \(\lambda_j\).
The minimal polynomial is monic with constant term of modulus one and must contain the sole interior root to balance the exterior root.
The remaining conjugates pair on the circle, and a quadratic would have integral trace strictly between three and four.
This gives distinct Salem numbers of degree at least four.

The two index-two inclusions give \(E\) covolume one, and the half-vector has square two and integral pairings with \(D_8\).
I checked \(J_4^\top=-J_4\), \(J_4^2=-3I\) and the column and row sums of \(H_4\), respectively \((-2,2,2,2)\) and \((4,0,0,0)\).
The equal block parities give one common coordinate class modulo one after applying \(U_8\), and the column sums preserve evenness of the total.
The row sums send \(u_8\) into \(D_8\).
Thus \(U_8\) preserves \(E\) in both directions since \(U_8^{-1}=I-U_8\), and orthogonality and the quadratic identity give characteristic polynomial \(\Phi_6^4\).
The nine spatial parts have squares eight for the first and two for the others, with mutual products three against the first and one between distinct others.
Subtracting the time products gives Gram matrix \(\operatorname{diag}(-1,I_8)\).
Integral orthogonal expansion proves that these vectors span the whole lattice.
Each addition therefore retains the standard integral form and multiplies the polynomial by \(\Phi_6^4\) with value one at one.

I used the cited local source inspections without rereading the original publications or independently auditing their proofs.
Den09 v1 supplies the natural logarithm and Haar probability convention.
Both polynomials are entire with constant term one, so Hay59 at radius one applies with a nonzero center value.
The centered formula (1.2) and boundary argument suffice despite the recorded defect in the general electronic display.
Adding the interior corrections to the logarithm of the absolute constant term leaves the logarithm of the absolute leading coefficient and the exterior root sum.
Boundary zeros are logarithmically integrable with zero correction.
Both leading coefficients are one, so both total measures equal \(\log\lambda_j\), with no division by degree.

For \(G_j\) the degree is \(9j+1\) and \(r<2\).
At \(x=1/2\) both cubics equal \(-3/8\) and \(\Phi_6(x)=3/4\).
Thus (2) gives
\[
 \frac{1}{24K^2j^2}\le\frac{5}{12(1+9K^2j^2)}
 \le |G_j(1/2)|=\frac38(1+2^{2-j})(3/4)^{4j}
 \le\frac{27}{64}(3/4)^{4j}.
\]
This proves (5) with constant \(2\sqrt2/9\) for every presentation.
For fixed \(S\) the augmented rank is \(d+8b\) and the determinant at one on the even part remains \(-1\).
At fixed \(0<x_0<1/\lambda\) the factor \(\Phi_6(x_0)^{4b}\) decays exponentially, contradicting (4) along any bounded-\(K\) subsequence even with freely varying cycle length.
The small-angle and small-value obstructions follow directly from (4) and \(\theta\cot(\theta/2)\to2\).
They remain conditional, and discarding the prescribed extra factors lies outside (5).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1020_v3.md#origin) | I distinguished the pencil inputs from the motivation for the inverse question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1020_v3.md#statement) | I checked the quantifiers, signs, uniformity, prescribed factors and conclusions (1) through (5). |
| [Finding](#finding) | [Integral correspondence](../../claims/Yin_C_G1020_v3.md#cayley) | I checked both integral maps, the form, parity, determinant and characteristic polynomial. |
| [Finding](#finding) | [Time displacement](../../claims/Yin_C_G1020_v3.md#estimates) | I checked the block inverse, the spectral bounds, preservation of the cone and (6) through (9). |
| [Finding](#finding) | [Interval estimate](../../claims/Yin_C_G1020_v3.md#values) | I checked the sign change, projected weights and principal minors in (2). |
| [Finding](#finding) | [Even complement](../../claims/Yin_C_G1020_v3.md#realization) | I checked the endpoint conditions, signature, integral splitting and realization of the specified polynomial. |
| [Finding](#finding) | [Cycle shortening](../../claims/Yin_C_G1020_v3.md#deletion) | I checked that a survivor exists and that compression gives the shorter signed cycle with the same bound on the spatial entries. |
| [Finding](#finding) | [Time coordinates](../../claims/Yin_C_G1020_v3.md#projection) | I checked the projected squares, both displacement bounds and the uniform consequence of (11). |
| [Finding](#finding) | [Equal times](../../claims/Yin_C_G1020_v3.md#groups) | I checked the exceptional counts, signed coordinates, disjoint supports and averaging in (12) through (14). |
| [Finding](#finding) | [Nonzero square](../../claims/Yin_C_G1020_v3.md#nonzero) | I checked exact proportionality, the limiting proportion and the contradiction using (15). |
| [Finding](#finding) | [Null direction](../../claims/Yin_C_G1020_v3.md#null) | I checked the harmonic sum, common primitive ray, vanishing spatial coordinates and both signs in (17). |
| [Finding](#finding) | [Null displacement](../../claims/Yin_C_G1020_v3.md#separation) | I checked (18), both ranges of the time coordinate, the integral norm estimate and the deductions of (3) and (4). |
| [Finding](#finding) | [Salem numbers](../../claims/Yin_C_G1020_v3.md#family) | I checked the signed shift, determinant expansion, interval, strict ordering and degree argument. |
| [Finding](#finding) | [Order six](../../claims/Yin_C_G1020_v3.md#six) | I checked the lattice automorphism, integral change of basis, polynomial, total measure and lower bound (5). |
| [Finding](#finding) | [Permitted stabilization](../../claims/Yin_C_G1020_v3.md#limits) | I checked the increasing even rank and the restrictions on both conditional obstructions. |
| [Finding](#finding) | [C1020 v1 statement](../../claims/Yin_C_G1020_v1.md#statement) | I matched the odd pencil, normalization, index and positive leading coefficient at \(h=1\). |
| [Finding](#finding) | [C1020 v1 index](../../claims/Yin_C_G1020_v1.md#index) | I checked the image of doubling and the sign of the Schur complement in (4) of v1. |
| [Finding](#finding) | [C1020 v1 roots](../../claims/Yin_C_G1020_v1.md#roots) | I checked (8) and (9) of v1, the singular points and the simple reciprocal pair. |
| [Finding](#finding) | [C1020 v1 mixed products](../../claims/Yin_C_G1020_v1.md#chains) | I checked the identities through (10) of v1 at \(t=1/r\). |
| [Finding](#finding) | [C1020 v1 decision](../../claims/Yin_C_G1020_v1.md#decision-rational-row-count) | I checked the selected support for the index, root count and mixed products. |
| [Finding](#finding) | [R3115 v1](Yin_R_G3115_v1.md#finding) | I verified the earlier review scope and the matching v1 body for those three inputs. |
| [Finding](#finding) | [C1020 v2 context](../../claims/Yin_C_G1020_v2.md#statement) | I checked the stated motivation only and used no estimate from v2. |
| [Finding](#finding) | [GM02 edition](../literature/GM02/readme.md#author-copy) | I matched the author copy dated 1 January 2002 and printed pages 1–2 to PDF pages 2–3. |
| [Finding](#finding) | [GM02 inspection](../literature/GM02/Yin_U001.md#gm02-u001) | I checked the recorded depth of the source reading for Theorem 1.2. |
| [Finding](#finding) | [GM02 endpoints](../literature/GM02/Yin_U001.md#unramified-reciprocal) | I checked the unramified condition on printed page 1. |
| [Finding](#finding) | [GM02 Theorem 1.2](../literature/GM02/Yin_U001.md#unimodular-realization) | I checked all signature and polynomial hypotheses for the unchanged characteristic polynomial. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#source-and-inspection) | I checked the inspection scope for Section 1 of arXiv v1, pages 1–2. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability measure. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, pages 3–4, (1.2) and the boundary argument. |
