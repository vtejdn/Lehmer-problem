---
author: Yin
---

# Integral sign interpolation and the discriminant of a block partition in C904 v296

## Finding

At 2026-12-26T21:08 UTC I independently reviewed the entire [working candidate](../../claims/Yin_C_G0904_v296.md#statement) for Sheng Yin.
The SHA-256 of the full file was `B35E53E1A7D5E636494CE84987497F2F5F8C701EB33CE2BE789E479C28B5A665`.
I was the Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages in C904 v288 and v283 and C345 v970 and v383 before consulting the volume comparison in R2194 or the ILR12 source evidence.
I used no assessment history, development discussion or prior verdict to establish a step.

**Mathematical conclusion.**
I found no gap in the classification for any monic irreducible integer polynomial of positive degree, including the assertion for a prescribed number field \(E\subset\mathbb C\).
The separate identity (4) holds for every invariant partition.
The eight-row bound in the proof outline concerns realizable signs, as assumed at the start of the argument.
Indeed an arbitrary assignment with just one negative sign has translates distinguishing every root by transitivity.
This review makes no decision on the Lehmer problem or on interpolation of general time shifts.

### Integral translates and strict averaging

Division by the monic \(P\) gives \(F_0\in\mathcal O_E[X]\).
Solving the same square system on the distinct roots over \(L\) places each remainder coefficient in \(E\cap L\), hence in \(\mathcal O_L\) by its integrality over \(\mathbb Z\).
Conjugating those coefficients realizes the inverse permutation on the input because each output is rational.
Products therefore realize the whole finite group \(\mathcal H\), with the empty product available.
Equality of the translate rows is invariant under \(G\) and coincides with equality on \(\mathcal H\).

For each \(h,x\), division of \(F_h+h(x)\) by the full monic product over opposite signs leaves a remainder with more distinct zeros than its degree unless it is zero.
Thus the product evaluated at \(x\) divides \(2h(x)\), even when the individual factors have common prime divisors.
Taking absolute norms and dividing the logarithm by \([L:\mathbb Q]=|G|\) gives (2).
For each \(y\notin B(x)\), the map \(h\mapsto h(x)h(y)\) is a nontrivial character, so exactly half the group separates that pair.
The identity has an empty sum, so its contribution to the upper bound can be taken to be zero.
Thus \(\sum_{y\notin B(x)}c(x,y)\le 2(1-1/|\mathcal H|)\log 2<2\log 2\), also for constant signs and \(d=1\).

### The ordered product and both indices

For the arbitrary partition, fixing \(a\) fixes its block, so \(G_a\subseteq H\) and \(J=L^H\subseteq L^{G_a}=K\).
Every root of that block is \(ga\) for some \(g\) sending the block to itself.
Thus \(Ha=B(a)\), \([G:H]=m\) and \([H:G_a]=n=d/m\).
Restriction identifies the cosets \(gH\) with the embeddings of \(J\), so the conjugates of the monic integral polynomial \(f\) have exactly the indicated blocks as their root sets.
This uses no normality of \(J\) over \(\mathbb Q\).

For each possible \(ga=x\) there are \(|G|/d\) choices of \(g\), each carrying the complement of \(B(a)\) bijectively to the complement of \(B(x)\).
Consequently \(d\) times the mean row sum counts each ordered cross pair once.
The product is an invariant nonzero algebraic integer, hence a nonzero rational integer.
Both orientations already occur in the absolute discriminant product.
Removing the within-block products divides it by \(\prod_\tau|\tau(\operatorname{disc}f)|\), with no further square or square root.

The trace dual argument supplies the integral basis of \(J\) since the trace pairing is nonsingular and the dual contains \(\mathcal O_J\) above a full lattice.
Monic reduction and independence over \(J\) give the \(mn\) basis vectors \(u_j a^k\) of \(\mathcal O_J[a]\).
After applying \(V_\tau^{-1}\) to each row block, the entry indexed by \((\tau,l),(k,j)\) is \(\delta_{lk}\tau(u_j)\).
There are therefore \(n\) copies of \(U\), each contributing \(|\det U|^2=\Delta_J\) by the trace matrix with ordinary transpose.
Restoring the Vandermonde blocks contributes exactly the removed norm.
The power basis spans the sublattice, so its absolute determinant gains the factor \(I=[\mathcal O_J[a]:\mathbb Z[a]]\).
Squaring and cancelling gives \(|D_\times|=\Delta_J^n I^2\), including the empty cross product when \(m=1\) and the empty within-block products when \(m=d\).

As a check with \(m\ne n\) and \(I>1\), take \(P=X^6-12\) (Eisenstein at \(3\)) and \(a^3=2\sqrt3\).
The two blocks are the fibers of the cube map, with \(J=\mathbb Q(\sqrt3)\).
For an integral \(x+y\sqrt3\) with rational \(x,y\), trace and norm give \(2x,12y^2\in\mathbb Z\), hence \(2y\in\mathbb Z\).
Then \((2x)^2\equiv3(2y)^2\bmod 4\) forces both even, giving the basis \(1,\sqrt3\) and \(\Delta_J=12\).
The powers \(a^{3+k}=2\sqrt3\,a^k\) for \(0\le k<3\) give \(I=8\).
At each root the other cubic evaluates to \(\pm4\sqrt3\), giving \(|D_\times|=(4\sqrt3)^6=12^3\cdot8^2\).

### The degree cutoff

For realizable signs, all \(d(d-n)\) ordered cross differences divide \(2\).
The quotient of \(2^{d(d-n)}\) by their product is a rational algebraic integer, so \(\Delta_J\) and \(I\) have no odd prime divisor.
Dividing (4) by \(d\) and retaining the strict inequality in (3) gives
\[
  \frac{e}{m}\log 2+\frac{2}{d}\log I<2\log 2,
  \qquad \Delta_J=2^e.
\]
Thus \(e\le 2m-1\).

Each complex pair divides the embedding covolume by two on passage to real coordinates and contributes \((\pi/2)u\,du\) for \(u=2|z|\) in the body.
Splitting \(u\) into two nonnegative coordinates gives the stated simplex volume.
The norm estimate counts each complex modulus twice.
For \(t<m\) the difference of two points of \(C_{t/2}\) belongs to \(C_t\), so a nonzero lattice difference would have absolute norm below one.
The volume comparison has factor \(2^{-m}2^{r_1}(\pi/2)^{r_2}2^{r_2}=(\pi/4)^{r_2}\).
Taking the limit from below proves (6) without requiring injectivity at equality.

I checked the arithmetic with exact fractions.
The tangent addition uses two positive angles of sum less than \(\pi/2\), and the omitted integrand is \(u^8/(1+u^2)>0\) for \(u>0\).
The integrated lower estimate exceeds \(157/200\) by \(10417/48988800\).
For \(q=157/200\) the integer parts of \(q^{\lfloor m/2\rfloor}m^m/m!\) for \(m=9,10,11,12\) are \(405,821,2130,4355\).
The first two squares exceed \(2^{17},2^{19}\) by \(32953,149753\) respectively, contradicting the integer exponent bound.
The last two integer parts exceed \(2^{11},2^{12}\) before squaring, using at most five complex pairs in degree eleven.
In particular \(A_{12}>1\).
For \(m\ge12\) the first three binomial terms sum to \(2+(m-1)/(2m)>12/5\), so \(A_{m+1}/A_m\) exceeds \(q(12/5)^2/4=1413/1250>1\).
Since \(2r_2\le m\) and \(0<q<\pi/4<1\), (6) gives \(\Delta_J\ge4^m A_m>4^m\) throughout this range.
This excludes every \(m\ge9\) without imposing a bound on \(d\).

### Independent embeddings and tensor rank

The power basis identifies \(R\otimes_{\mathbb Z}\mathcal O_L\) with \(\mathcal O_L[X]/(P)\) by monic reduction.
The square of the class of \(F_0\) is the identity because the reduced difference vanishes on all \(d\) roots.
The real forms are positive definite by invertibility of the embedding matrices, and the normalized sum of squared moduli dominates the geometric mean.
Thus every nonzero vector in either integral lattice has length at least one.

For each pair \((\sigma,g)\), the point \(g^{-1}(\sigma a)\) lies in \(\Omega\).
Applying \(g\) to \(F_0\) evaluated there fixes the output sign and gives \(\sum_k(\sigma a)^k g(b_k)\).
These evaluations pair two independent factor maps over \(\mathbb Q\).
They need not agree on \(K\cap L\), since the operation is on the tensor product over the base field.
For example \(a=i,\ F_0=X/i\) gives the table
\(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\) in inclusion and conjugation order, whereas the two diagonal evaluations alone both give \(1\).
Expanding the full average of the squared moduli separates the two embedding sums and yields the tensor norm squared \(1\).
The matrix identity \(T=W_K C W_L^{\mathsf T}\) uses ordinary transpose.
Invertibility on each side and the minor criterion identify the complex rank of the table with the rational rank of \(C\).
Repeated columns from different \(g\) cause no difficulty, and the row classes give \(1\le r\le m\).

### The length estimate

Taking a basis of the actual integral column subgroup gives an integral factorization with \(r\) columns in the first factor and coordinate columns generating \(\mathbb Z^r\) in the second matrix.
The latter has independent rows, and both lists remain independent over \(\mathbb R\) by nonzero minors in lattice coordinates.
Thus the least integral summand count is \(r\), including the integral factorization when \(r=1\).

A shortest vector of length \(\lambda\) is primitive and extends to a lattice basis.
Projecting the remaining basis vectors gives a lattice in the orthogonal complement inside the span.
Reducing a lift along the primitive vector leaves a component of length at most \(\lambda/2\), so every nonzero projection has length at least \(\sqrt3\,\lambda/2\).
The factor \(\lambda\) in the covolume recursion and the exponent sum \((r-1)+(r-1)(r-2)/2=r(r-1)/2\) give (10).
Each Gram determinant is consequently at least \((3/4)^{r(r-1)/2}\).
Symmetry gives the contraction \(\operatorname{Tr}(AB)\), and applying the arithmetic-geometric mean to \(A^{1/2}BA^{1/2}\) takes the \(r\)-th root of the product of those two determinants.
This proves (9) in every positive rank.
The successive ratios \(3(r+1)/(4r)\) decrease and equal one at \(r=3\), giving the minimum on ranks two through eight at an endpoint.
The endpoint bounds are \(3/2\) and \(2187/2048\), whereas rank nine would give only \(59049/65536\).
Thus the degree argument reaches precisely the range needed for this exclusion.

### The order and the coefficient field

Rank one supplies \(u\in\mathbb Z[a]\) and \(w\in\mathcal O_L\) with \(v=u\otimes w\).
Applying the normalized trace in the second factor to \(u^2\otimes w^2=1\otimes1\) forces the trace of \(w^2\) to be nonzero and \(u^2=t\in\mathbb Q^\times\).
Applying the normalized trace in the first factor gives \(w^2=t^{-1}\).
Both are rational integers by integrality, so \(t=\pm1\).
The positive case yields constants.
In the negative case \(u,w\in\{i,-i\}\), hence \(i\in\mathbb Z[a]\), and a nonzero power coefficient \(c_k\in\mathbb Z\) of \(u\) gives \(w=b_k/c_k\in E\).
The identity column and the row of \(a\) give \(s(\sigma a)/s(a)=\sigma(i)/i\), fixing one common sign.

Conversely \(Q(a)=i\) with \(Q\in\mathbb Z[X]\) gives \(\epsilon Q(X)/i\) over \(\mathbb Z[i]\subseteq\mathcal O_E\) whenever \(i\in E\).
For a free choice of \(E\) one can take \(\mathbb Q(i)\).
Inclusion and conjugation restrict to embeddings taking opposite values on \(i\), so both assignments are nonconstant and their values at \(a\) distinguish them.
Constants work over every field.
For \(X^2+1\) the nonconstant examples work over \(\mathbb Q(i)\) and fail over \(\mathbb Q\).
For \(X^2+4\) even \(E=\mathbb Q(i)\) cannot help, since \(2/(4i)\) is nonintegral and the generated order omits \(i\).
A larger coefficient field cannot change integrality of this quotient.

### Input and attribution limits

I checked the averaging in C904 v288 (10) directly for integral roots, without the unit or permutation estimates surrounding that identity.
The determinant comparison in v283 applies to the intermediate order by the explicit basis computation above.
The signature normalization in C345 v970 and the body in v383 agree with (6).
The SHA-256 of the text of v970 preceding the assessment history, with LF endings and a single final newline, matches the hash recorded by R2194.
I compared only the relevant volume argument of that finding after my own derivation.
All these steps have complete local arguments in v296, so no earlier acceptance decision is needed as a premise.
The cited passages give no external bibliographic locator for the named Minkowski bound.
Checking a published statement with the constants in (6) remains an attribution follow-up outside the supplied sources.

I checked Ivanyos, Lelkes and Rónyai, ILR12, arXiv:1211.1356v1, pp. 2–4, against the local PDF.
The tensor norm, minimal integral summand count, Theorem 3, Lemma 4 and equation (2) agree with the comparison.
Theorem 3 uses \(\lambda_1(\Lambda\otimes\Gamma)\), whereas (9) follows here from the two factor minima and the proved covolume estimate.
The ILR12 citation serves attribution only.
The candidate links the [ILR12 source note](../literature/ILR12/readme.md#tensors) and the original PDF.
No numbered external source unit is invoked by this candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v296 classification](../../claims/Yin_C_G0904_v296.md#statement) | Classification with a free or prescribed coefficient field and the hypotheses of the row bound. |
| [Finding](#finding) | [Products of translates](../../claims/Yin_C_G0904_v296.md#products) | Integral reduction, translated signs, divisibility and strict averaging in (2)–(3). |
| [Finding](#finding) | [Invariant partitions](../../claims/Yin_C_G0904_v296.md#cross) | All block systems, field degrees, ordered products, index and determinant in (4). |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0904_v296.md#degree) | Powers of two, volume comparison, exact constants and exclusion from degree nine onward. |
| [Finding](#finding) | [Tensor of the interpolant](../../claims/Yin_C_G0904_v296.md#tensor) | Integral class, square, independent embedding evaluations, norm and ranks in (7)–(8). |
| [Finding](#finding) | [Length estimate](../../claims/Yin_C_G0904_v296.md#lattice) | Integral rank, projected covolumes, Gram inequality, cutoffs in (9)–(10) and attribution. |
| [Finding](#finding) | [Rank one and converse](../../claims/Yin_C_G0904_v296.md#rank-one) | Trace argument, order membership, necessity and sufficiency over prescribed fields and both examples. |
| [Finding](#finding) | [C904 v288 normalization](../../claims/Yin_C_G0904_v288.md#statement) | Definition of the normalized log discriminant used in (10). |
| [Finding](#finding) | [C904 v288 differences](../../claims/Yin_C_G0904_v288.md#finite) | Definition of the mean log difference and its extension from units to algebraic integers. |
| [Finding](#finding) | [C904 v288 row average](../../claims/Yin_C_G0904_v288.md#blocks) | Only (10) and the uniform counting argument adapted to an invariant set of ordered pairs. |
| [Finding](#finding) | [C904 v283 basis change](../../claims/Yin_C_G0904_v283.md#powers) | Absolute determinant of a power basis and direction of the squared index factor. |
| [Finding](#finding) | [C345 v970 normalization](../../claims/Yin_C_G0345_v970.md#statement) | Absolute field discriminant and its logarithm divided by field degree. |
| [Finding](#finding) | [C345 v970 signature estimate](../../claims/Yin_C_G0345_v970.md#selection) | Finite-degree inequality before its asymptotic use, with degree equal to the block count. |
| [Finding](#finding) | [C345 v383 body](../../claims/Yin_C_G0345_v383.md#subfields) | Archimedean coordinates, volume, covolume and norm obstruction. |
| [Finding](#finding) | [R2194 finding](Yin_R_G2194_v1.md#finding) | Identification of the reviewed v970 revision for the volume comparison only. |
| [Finding](#finding) | [R2194 volume comparison](Yin_R_G2194_v1.md#the-local-comparison-and-the-discriminant-restriction) | Injection of the half-sized body and limiting constant for arbitrary absolute discriminant. |
| [Finding](#finding) | [ILR12 source note](../literature/ILR12/readme.md#tensors) | Attribution of the integral tensor rank estimate and Gram inequality. |
| [Finding](#finding) | [ILR12 p. 2](../../literature/pdf/ILR12--arxiv-v1.pdf#page=2) | Lattice minimum, Hermite constant and inner product on pure tensors. |
| [Finding](#finding) | [ILR12 p. 3](../../literature/pdf/ILR12--arxiv-v1.pdf#page=3) | Rank definition (1), Theorem 3, Lemma 4 and formula (2) for the comparison. |
| [Finding](#finding) | [ILR12 p. 4](../../literature/pdf/ILR12--arxiv-v1.pdf#page=4) | Conclusion of the cited argument using the two Gram determinants. |
