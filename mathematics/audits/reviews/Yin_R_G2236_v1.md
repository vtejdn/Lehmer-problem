---
author: Yin
---

# Independent review of integral sign interpolation at conjugate roots

## Finding

At 2026-12-26T21:09 UTC I independently reviewed the whole working text of [C904 v296](../../claims/Yin_C_G0904_v296.md#statement) for Sheng Yin.
The SHA-256 of the file as reviewed is `B35E53E1A7D5E636494CE84987497F2F5F8C701EB33CE2BE789E479C28B5A665`.
I worked as a separate agent in a fresh context and took no part in developing the statement or proof.
I formed my initial findings from the candidate and the cited mathematical passages of C904 v288 and v283, C345 v970 and v383, and the original ILR12 preprint.
Only then did I compare the indicated passage of R2194 and the ILR12 source note.
I used no assessment history, proposer discussion, author defense or earlier verdict as evidence.

**I find the classification, the invariant partition identity and the supporting estimates proved at their stated scopes.**
In particular the nonconstant case requires \(i\) in the order \(\mathbb Z[a]\) and, for prescribed \(E\), in \(E\).
I found no mathematical gap or unresolved premise.
This review concerns sign interpolation alone.
It gives no decision on general time shifts, the proposed integral lift or either alternative of the Lehmer problem.

### Realizability and the orbit of the signs

Division by the monic \(P\) keeps the remainder in \(\mathcal O_E[X]\).
The distinct roots give an invertible interpolation system over \(L\) with a rational right-hand side.
Uniqueness over \(\mathbb C\) thus puts each coefficient in \(E\cap L\), integral there.
Consequently \(g\in G\) can act on the remainder without acting on the prescribed coefficient field.
The evaluation at \(x\) is \(s(g^{-1}x)\), since the values are rational.
Products realize the whole finite group \(\mathcal H\), with the empty product realizing its identity.
Translation permutes the tests defining a row, so the resulting partition is \(G\)-invariant.

For fixed \(x,h\), divide \(F_h+h(x)\) by the monic product over opposite signs.
The remainder vanishes at every root of the divisor and has smaller degree, so it is zero.
This proves simultaneous divisibility even when root differences are nonunits.
At \(x\) the dividend is \(2h(x)\), so absolute norms followed by division of the logarithm by \(|G|\) give (2).
Each \(c(x,y)\) is nonnegative because a nonzero integral difference has nonzero integer norm.
Each factor between different blocks divides \(2\) by choosing a separating test.
For such a pair the homomorphism \(h\mapsto h(x)h(y)\) has fibers of equal size, whereas pairs in one block contribute zero.
The identity has empty opposite set, which saves \(\log 2/|\mathcal H|\) in (3) and makes the bound strict even for the trivial group.

I read the eight-row observation after the theorem under the realizability assumption in the proof.
That qualification matters.
For example \(X^9-2\) is Eisenstein at \(2\), and transitivity moves a lone minus sign to each of the nine positions, giving nine distinct rows for those unrestricted data.

### The product for any invariant partition

Equation (4) uses no interpolant.
Transitivity gives \(G_a\subseteq H\) and \(Ha=B(a)\), since a translate meeting the original block equals it.
Thus \(J\subseteq K\), the cosets \(gH\) index both the embeddings of \(J\) and the blocks, and \([K:J]=n\).
The \(H\)-orbit gives the monic polynomial \(f\) over \(J\) with integral coefficients, and its conjugates describe the blocks even for nonnormal \(J\).
Each first root occurs \(|G|/d\) times in the row average, with every root outside its block counted once on each occurrence.
This gives \(\log|D_\times|\) after multiplication by \(d\).
The ordered pairs inside the blocks account for exactly \(|N_{J/\mathbb Q}(\operatorname{disc} f)|\) in the absolute discriminant product.
Galois invariance and integrality give \(D_\times\in\mathbb Z\setminus\{0\}\).

For a rational basis of algebraic integers, the integer span lies in \(\mathcal O_J\) and its trace dual contains \(\mathcal O_J\) by integrality of traces.
The nondegenerate pairing makes the dual free of rank \(m\), justifying the integral basis used here.
Monic reduction and independence over \(J\) give the product basis of \(\mathcal O_J[a]\).
Removing the within-block Vandermonde matrices on the left leaves \(n\) copies of the embedding matrix \(U\), up to permutations.
Ordinary transpose gives the trace matrix \(U^{\mathsf T}U\), so the squared absolute determinant before removal is \(\Delta_J^n |N_{J/\mathbb Q}(\operatorname{disc} f)|\).
Passing to the sublattice \(\mathbb Z[a]\) multiplies that squared determinant by \(I^2\).
This verifies both the exponent and the direction of the index in (4).

One block gives \(J=\mathbb Q\), \(I=1\), \(f=P\) and \(D_\times=1\).
Singletons give \(J=K\), \(f=X-a\) and the full power basis discriminant, including its index factor.
The cases agree for \(d=1\).
As a check with a proper partition, take \(a^2=3i\), so \(\mathbb Q(i)\subseteq K\).
A square root of \(3i\) in \(\mathbb Q(i)\) would have equal rational real and imaginary parts \(x\) with \(2x^2=3\), which is impossible.
Thus \([K:\mathbb Q]=4\) and \(P=X^4+9\) is irreducible.
Grouping roots by their square gives \(J=\mathbb Q(i)\), since preserving the block of \(a\) is equivalent to fixing \(3i\).
Comparing \(1,a,3i,3ia\) with \(1,a,i,ia\) gives \(I=9\).
Each row product outside its block is \(\pm6i\), giving \(|D_\times|=6^4=4^2\cdot9^2\).
This also illustrates why the power-of-two conclusion needs the sign argument.

### The discriminant cutoff

For realizable signs, multiplying the individual divisibilities yields \(2^{d(d-n)}/D_\times\in\mathcal O_L\cap\mathbb Q=\mathbb Z\).
Hence both positive integers \(\Delta_J\) and \(I\) are powers of two.
Equations (3) and (4) give \(\log\Delta_J/m+2\log I/d<2\log 2\).
In particular \(\Delta_J=2^e\) with \(e\le 2m-1\).

Replacing each complex conjugate pair by real and imaginary parts contributes \(1/2\) to the covolume factor.
For \(u=2|z|\) the polar area element after angular integration is \((\pi/2)u\,du\).
Together with the real signs and the simplex integral this gives \(2^{r_1}(\pi/2)^{r_2}t^m/m!\) for the volume.
If two distinct points of \(C_{t/2}\) coincide modulo the lattice, their difference lies in \(C_t\) and represents a nonzero algebraic integer.
Counting each complex modulus twice bounds its absolute norm by \((t/m)^m<1\) for \(0<t<m\), a contradiction.
Hence \(2^{-m}\operatorname{vol}(C_t)\) is at most the covolume, and the limit gives (6) for every signature.

I checked the constants by exact rational arithmetic.
The two positive arctangents sum to an angle in \((0,\pi/2)\) with tangent one.
Subtracting the polynomial \(1-u^2+u^4-u^6\) from the integrand leaves \(u^8/(1+u^2)>0\) for \(u>0\).
The stated rational sum exceeds \(157/200\) by \(10417/48988800\).
For \(m=9,10,11,12\), integer division of \(157^{\lfloor m/2\rfloor}m^m\) by \(200^{\lfloor m/2\rfloor}m!\) gives respectively \(405,821,2130,4355\), all with positive remainder.
The first two squares exceed \(2^{17},2^{19}\) by \(32953,149753\) respectively, which excludes these degrees using the integral exponent \(e\).
The last two bounds exceed \(2^{11},2^{12}\) by \(82,259\), with at most five complex pairs in degree eleven.
From \(A_{12}>1\) the binomial estimate gives \(A_{m+1}/A_m>(157/800)(12/5)^2=1413/1250>1\) for \(m\ge12\).
Thus \(m\le8\) in all degrees.

### Tensor rank and length

The quotient by \(P\) is free over \(\mathcal O_L\) on the power basis.
The remainder of \(F_0^2-1\) has degree less than \(d\) and vanishes at all \(d\) roots.
This gives the square identity in the tensor ring itself.
The normalized embedding forms are real by conjugate pairing and positive definite by invertibility of the embedding matrices.
The geometric mean of the squared absolute values gives the required minimum bound for both integral lattices, including the possibly nonmaximal order \(R\).
Expanding the product inner product uses all \(d|G|\) pairs independently, including repetitions of a translate.
Every entry is a sign, so (7) gives squared norm one.
Invertible multiplication by the two embedding matrices preserves rank over \(\mathbb C\), and nonzero minors give the same rank for the rational coefficient matrix.
Repeated rows therefore bound its rank by \(m\).

A basis of the integral column subgroup gives an integral factorization with \(r\) summands.
In those coordinates the columns generate \(\mathbb Z^r\), so the rows are independent, and both lists have real rank \(r\).
Conversely each pure summand has matrix rank at most one.
This proves the rank convention and ensures integral factors when \(r=1\).
A shortest vector of length \(\lambda\) is primitive and extends to a basis.
Projecting the other vectors gives a lattice basis in the orthogonal complement within the span.
Rounding a lift along the shortest vector leaves length at most \(\lambda/2\) in that direction, hence projected minimum at least \(\sqrt3\,\lambda/2\).
The covolume recursion adds \(r-1\) to the preceding exponent of \(\sqrt3/2\), giving (10).
Each Gram determinant is consequently at least \((3/4)^{r(r-1)/2}\).
Since \(\|v\|^2=\operatorname{Tr}(AB)\), the arithmetic and geometric means of the positive eigenvalues of \(A^{1/2}BA^{1/2}\) give the lower bound \(r(\det A\det B)^{1/r}\ge r(3/4)^{r-1}\).
The successive ratios cross one downwards, so the endpoint values \(3/2\) and \(2187/2048\) exclude every rank from two through eight.
The same numerical bound at rank nine is only \(59049/65536\), so the cutoff is material.

### The two factors and the converse

For \(v=u\otimes w\), applying the normalized trace on \(L\) to \(u^2\otimes w^2=1\otimes1\) forces the trace scalar to be nonzero and \(u^2=t\in\mathbb Q^\times\).
The normalized trace on \(K\) then yields \(w^2=t^{-1}\).
Both are rational integers, giving precisely the two cases \(t=\pm1\).
For \(t=1\) both factors are signs.
For \(t=-1\) both are square roots of \(-1\), so \(i\in R\).
Every power coefficient of \(F_0\) is the corresponding integer coefficient of \(u\) times \(w\).
One such integer is nonzero, proving \(w\in E\) and hence \(i\in E\).
The identity column divided by its value at \(a\) gives \(\sigma(i)/i\), with the single global sign \(s(a)\).

Conversely \(Q(a)=i\) with \(Q\in\mathbb Z[X]\) gives integral coefficients for \(s(a)Q(X)/i\) over any allowed field containing \(i\).
Inclusion and its complex conjugate give opposite signs, and the choice at \(a\) distinguishes the two assignments.
Constants work over every field.
Degree one, including \(P=X\), permits only constants.
The examples \(X^2+1\) and \(X^2+4\) correctly distinguish the order from the field, since \(2/(4i)\) is not a Gaussian integer.

### Sources and limits of reliance

The row average and change of basis agree with the cited passages of C904 v288 and v283.
Only transitivity and invariance enter the restricted average, and the determinant comparison applies to any inclusion of full lattices.
No special hypothesis of the surrounding claims is imported.
C345 v970 gives the logarithmic form of (6), and v383 gives the body and covolume.
R2194 checks the half-sized body argument for arbitrary discriminant.
I verified these steps directly.
The cited passages identify Minkowski's discriminant bound internally but give no checked external edition and passage for that named estimate.
For bibliographic completeness the responsible author should link such a reference or retain that attribution check as pending.
The full local derivation resolves its mathematical use.

I checked ILR12, arXiv:1211.1356v1, against the local PDF.
Its tensor rank is the minimum number of integral pure summands, and \(\lambda_1\) denotes minimum nonzero length.
Theorem 3 uses \(\sqrt{r/\gamma_r^2}\,\lambda_1(\Lambda\otimes\Gamma)\).
Lemma 4 gives the trace inequality and equation (2) gives the Gram determinant step.
The comparison is accurate and supplies attribution only.
The local proof uses separate factor minima and proves its own covolume bound.
The cited ILR12 record is a source note with PDF locators and has no numbered U for this use.
I made no wider source or priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v296 scope](../../claims/Yin_C_G0904_v296.md#origin) | Sign data and limits of the application. |
| [Finding](#finding) | [C904 v296 statement](../../claims/Yin_C_G0904_v296.md#statement) | Both directions, arbitrary monic irreducible input, prescribed coefficient field and realizability qualification on the table. |
| [Finding](#finding) | [Products of translates](../../claims/Yin_C_G0904_v296.md#products) | Integral remainder, Galois action, products, separation, divisibility and strict averaging in (2)–(3). |
| [Finding](#finding) | [Arbitrary invariant partition](../../claims/Yin_C_G0904_v296.md#cross) | Field and block correspondence, both equalities in (4), integer product, index and extremes. |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_G0904_v296.md#degree) | Powers of two, volume and norm proof of (6), exact comparisons in degrees nine through twelve and all larger degrees. |
| [Finding](#finding) | [Tensor of the interpolant](../../claims/Yin_C_G0904_v296.md#tensor) | Square identity, normalized forms, minimum lengths, full table and matrix ranks in (7)–(8). |
| [Finding](#finding) | [Lattice estimate](../../claims/Yin_C_G0904_v296.md#lattice) | Integral decomposition, projected minimum, determinants, (9)–(10), rank cutoff and ILR12 comparison. |
| [Finding](#finding) | [Rank one and converse](../../claims/Yin_C_G0904_v296.md#rank-one) | Rational squares, recovery of the order and field conditions, assignments, construction and examples. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#blocks) | Uniform row average in (10) and simultaneous invariance of the summands only. |
| [Finding](#finding) | [C904 v283](../../claims/Yin_C_G0904_v283.md#powers) | Trace matrix, Vandermonde and squared index under a basis change only. |
| [Finding](#finding) | [C345 v970](../../claims/Yin_C_G0345_v970.md#selection) | Finite degree logarithmic discriminant bound with the actual number of complex places. |
| [Finding](#finding) | [C345 v383](../../claims/Yin_C_G0345_v383.md#subfields) | Weighted body, volume, covolume and absolute norm test. |
| [Finding](#finding) | [R2194 v1 finding](Yin_R_G2194_v1.md#finding) | Scope of its comparison of C345 v383 and v970 for the discriminant estimate only. |
| [Finding](#finding) | [R2194 v1 volume argument](Yin_R_G2194_v1.md#the-local-comparison-and-the-discriminant-restriction) | Comparison after initial findings, limited to half-sized body injection and the bound for arbitrary discriminant. |
| [Finding](#finding) | [ILR12 source note](../literature/ILR12/readme.md#tensors) | Attribution and scope of the integral tensor comparison. |
| [Finding](#finding) | [ILR12 v1 p. 2](../../literature/pdf/ILR12--arxiv-v1.pdf#page=2) | Lattice norm, minimum length, Hermite constant and tensor inner product. |
| [Finding](#finding) | [ILR12 v1 p. 3](../../literature/pdf/ILR12--arxiv-v1.pdf#page=3) | Rank in (1), Theorem 3, Lemma 4 and the Gram inequality (2). |
| [Finding](#finding) | [ILR12 v1 p. 4](../../literature/pdf/ILR12--arxiv-v1.pdf#page=4) | End of the argument using the two Gram determinants and the Hermite constant. |
