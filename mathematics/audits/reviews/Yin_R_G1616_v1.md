---
author: Yin
---

# Independent review of denominators and least slope on dyadic grids

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of the full mathematical result in [C345 v921](../../claims/Yin_C_G0345_v921.md#statement) at its stated scope.**
I found no missing mathematical premise, circularity or loss in (2)–(6), the square exclusion, the least-slope bound, the limits or the examples.
There is a defect in the author manuscript's proof of AD00, Lemma 1.
The local verification below resolves the exact input to Proposition 1, so the defect does not require a change to v921.

At 2026-12-13T02:52 UTC I reached this finding for Sheng Yin on lines 1–412, 24,178 bytes, SHA-256 `22032A3D295DDFC472EB40969E10FDE819CA49B269443915866956467FDCA78C`.
I am a separate Codex reviewer outside proof development and repair.
I received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict.
I checked the required premises in the mathematical texts and formed my findings before consulting the project reviews of those inputs.
This is a mathematical review without proof-assistant verification or an adoption decision.

### Field, metric and order at a root

For \(n=N,2N\) the translate \((1+Z)^n+1\) is monic Eisenstein at two.
The odd powers of \(e^{\pi i/n}\) give all \(n\) embeddings.
The power-basis discriminant has absolute value \(n^n\) by the derivative product, excluding every odd index divisor.
For \(\varpi=e^{\pi i/n}-1\), reduction at two gives positive valuation and the translated equation then forces \(v_2(\varpi)=1/n\) with \(v_2(2)=1\).
The nonzero terms of a rational linear combination of \(1,\varpi,\ldots,\varpi^{n-1}\) have distinct fractional parts of their valuations.
A negative coefficient valuation would force a negative minimum, impossible for an algebraic integer.
The integral triangular translation excludes two from the index as well.
This checks the [field calculation](../../claims/Yin_C_G0917_v42.md#field) independently of the size restriction on its polynomial application, including \(N=2\).
It matches [Conrad, Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) and Milne, *Algebraic Number Theory*, v3.08, [Proposition 3.53](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=68) and [Proposition 6.2](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=98) at conductor \(2n\).

The matrix \((\sigma(\zeta)^j/\sqrt N)_{\sigma,0\le j<N}\) is unitary by summing a geometric progression.
It takes the signed shift to multiplication by the embedding values and takes a field matrix to its embedding blocks on complexification.
Conjugation commutes with the odd-power automorphisms.
This gives the stated adjoint, trace, norm and determinant conventions, counting both conjugate blocks.
In particular \(q\) is a totally positive algebraic integer, \(V=\mu_K(q)\ge0\), and the positive mean \(q_0\) is an integer.

A putative square root in the field of \(\eta\) is integral by transitivity.
The same orthogonality at \(2N\) gives \(\sum b_j^2=q_0\), since each \(\xi^2\) occurs twice over the smaller grid, \(Q(\xi^2)>0\) and \(h<N\) by (A).
This bounds the number of occupied indices, with no bound on their largest exponent needed.
Clearing Laurent powers, dividing by the minimal polynomial and substituting \(\eta X\) produces modulus \(X^{2N}-1\), with the original phases \(b_j\eta^j\).
There are \(4^{|I|}+1\) parameter values in \(4^{|I|}\) boxes.
Two in one box give a positive parameter difference \(t\le4^{q_0}\) with strict residual size \(<N/2\), including when residues coincide.
Substitution by \(X^t\) preserves the congruence because \(X^{2N}-1\) divides \(X^{2Nt}-1\), including for even \(t\).
After combining any collisions, both the square and the other side have exponents strictly in \((-N,N)\) since \(2ht\le2h4^{q_0}<N\).
Reduction there is injective.
At a preimage of a nonzero root the derivative of \(\eta^2 X^{2t}\) is nonzero, so the odd order survives unchanged and contradicts a Laurent square.

### Scalar height and the source qualification

For \(u=x/\bar x\) every embedding has modulus one.
Torsion would give an integral power-basis vector of squared length one, hence \(u=\pm\zeta^j\), with square root \(w=\eta^j\) or \(\eta^{j+N}\).
Then \(q=(w/x)^2\) for \(x\bar x=1/q\) and \(q=(x/w)^2\) for \(x\bar x=q\), both excluded.
The [AD00 author manuscript](../../literature/pdf/AD00--author.pdf#page=4), printed pp. 2–4, uses \(m\ge3,\ m\not\equiv2\bmod 4\).
Here \(m=2N\) is divisible by four and \(7\nmid m\).
Proposition 1 applies to any nonzero nontorsion element of \(K_m\), including nonintegral elements in proper subfields.
Its first branch gives \(\log(7/2)/8=2a\).

I checked the proof for this branch, including its denominator step.
On printed p. 3 the proof of Lemma 1 prescribes approximation to \(\alpha^{-1}\) at \(\nu\) even if \(|\alpha|_\nu<1\).
For \(\alpha=7\) over \(\mathbb Q\) at seven, error less than one forces \(|\beta|_7=7\), whereas the lemma needs one.
The displayed bounds also leave an auxiliary finite place outside the approximation set uncontrolled when chosen there.
These objections concern the proof in that edition.
The lemma's required conclusion follows directly at each \(\mathfrak p\) from
\[
 I_\alpha=O\cap\alpha^{-1}O,\qquad
 (I_\alpha)_{\mathfrak p}=\pi_{\mathfrak p}^{(-v_{\mathfrak p}(\alpha))_+}O_{\mathfrak p}.
\]
Indeed localization commutes with this intersection by clearing both unit denominators.
Writing a local generator as \(\beta/s\) with \(\beta\in I_\alpha,\ s\notin\mathfrak p\) gives the exact valuation and global integrality of \(\beta,\alpha\beta\).
The choice may vary with the prime.

For clarity, the single automorphism \(\tau(\zeta)=\zeta^7\) satisfies \(b^7-\tau b\in7O\) for every \(b\in O\) by reduction of its integral polynomial.
Put \(g=u^7-\tau u\ne0\), since equality would give \(u^{7^{\operatorname{ord}\tau}-1}=1\) by iteration.
With the preceding \(\beta\) for \(u\), expand
\[
 \beta^7g=(\beta u)^7-\tau(\beta u)+(\tau\beta-\beta^7)\tau u .
\]
Thus at every finite prime
\[
 v_{\mathfrak p}(g)\ge v_{\mathfrak p}(7)
       -7(-v_{\mathfrak p}(u))_+-(-v_{\mathfrak p}(\tau u))_+ .
\]
Summation gives \(\log 7-8d_K(u)\le\mu_K(g)\le\log 2\), the last inequality by the two unit phases.
This verifies the cited bound throughout the required scope.
The issue with the approximation argument belongs with the AD00 source evidence on any subsequent source update.

The [product formula with prime norms and squared complex moduli](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=114) is Milne's Theorem 7.15, p. 112.
For a prime over \(p\) of ramification index \(e\) and residue degree \(f\), the absolute height weight gives \(ef(\log p)/e=\log N\mathfrak p\) per unit of denominator valuation before division by \(N\).
Thus \(h_{\rm abs}(u)=d_K(u)\).
Conjugation permutes primes with unchanged norms, and \(d_K(x^{-1})-d_K(x)=\mu_K(x)\).
Subadditivity gives \(2a\le 2d_K(x)+\mu_K(x)\), with \(\mu_K(x)=-V/2,+V/2\) respectively.
This gives both signs and the factor \(1/4\) in (3).
For \(x=A_0/B_0\) integral in numerator and denominator, \(v_{\mathfrak p}(B_0)\ge(-v_{\mathfrak p}(x))_+\) separately, even with common factors.

### Minors and rank, lines 169–212

The integer ring is finite free over \(\mathbb Z\), Noetherian and normal, and every nonzero prime is maximal since its quotient is a finite domain.
Thus [Stacks, 034X](https://stacks.math.columbia.edu/tag/034X) and [00PD](https://stacks.math.columbia.edu/tag/00PD) supply the local discrete valuation rings.
The finite quotient has a composition series with factors \(O/\mathfrak p\), and localization counts exactly \(\ell_{\mathfrak p}\) such factors.
This proves the index formula with no extra ramification weight.

A least-valuation nonzero entry divides the whole local generator matrix.
Invertible row and column operations split off that entry, and iteration gives \(k\) pivots by full rank.
After absorbing units the local basis is \(P\operatorname{diag}(\pi^{e_i})\), with nonnegative exponents summing to the length by the successive residue-field quotients.
This is a local assertion even for a nonfree global module.
For the cyclic decomposition of the finitely presented local quotient compare [Stacks, More on Algebra, Tags 0ASN and 0ASP, pp. 384–385](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=384).
The row and column operations here also give the required embedded lattice basis.
In \(C=(CP\operatorname{diag}(\pi^{e_i}))\operatorname{diag}(\pi^{-e_i})P^{-1}\) both outside factors are integral.
In any minor each chosen diagonal index occurs only once by [Cauchy–Binet, Stacks 0F0K](https://stacks.math.columbia.edu/tag/0F0K), applied after selecting the desired rows and columns.
The valuation is at least \(-\ell_{\mathfrak p}\) in every size, also after integral left multiplication.
For \(C^*TC\) an integral \(T\) costs nothing and the star contributes the bound at \(\bar{\mathfrak p}\).
This gives \(-\ell_{\mathfrak p}-\ell_{\bar{\mathfrak p}}\), also when the prime is fixed and both charges are required.
Expansion using the identity entries in \(H-I_k\) leaves signed smaller minors of \(H\), including order zero.
Summing with the prime weights bounds the log mean of each nonzero minor below by \(-c(L)\) for \(C\) and by \(-2c(L)\) for either \(H\) or \(H-I_k\).

Write \(E=E_K(H)\), \(c=c(L)\).
Positive definiteness at every embedding follows from full column rank and positivity of \(T\).
The determinant bound gives \(2E-\mu_K(\det H)\le2E+2c\le4D\) for the mean sum of absolute logarithms.
For \(s>0\) a single nonzero \(s\)-minor of \(H-I_k\) remains nonzero everywhere and all higher minors vanish.
Its modulus is bounded by the exterior norm, the product of the \(s\) positive singular values \(|\lambda-1|\).
The \(Ns\) numbers \(|\log\lambda|\) for these eigenvalues are positive, so \(D>0\).
The function \(\log(1-e^{-x})\) has decreasing positive derivative \(1/(e^x-1)\).
In the log product from line 204 the positive log terms contribute \(E\).
Concavity and monotonicity bound the remaining average using \(4D/s\) as an upper bound on the mean of the \(Ns\) arguments, giving
\[
 -2c\le E+s\log(1-e^{-4D/s}).
\]
For \(y=2D/s\) this says \(e^{-y}\le1-e^{-2y}\), hence \(e^y\ge(1+\sqrt5)/2\).
This proves (4), trivially also at \(s=0\), for the general integral positive Hermitian middle matrix without (A).

### Pivots, elimination and simultaneous valuations, lines 217–308

For the common columns \(J\), normalize an initial pair of disjoint bases on the right to \(I_t,R\).
If the first basis keeps the identity rows \(S\), expansion along columns \(S^c\) gives a set \(D'\) with both \(R_{D',S^c}\) and \(R_{(D')^c,S}\) nonsingular.
This yields complementary bases with \(2^t\) distinct first choices, distinguished by their labeled identity rows.
It is exactly the disjoint row-matroid case of [Goemans, Lecture 13, Theorem 2, p. 13-3](https://math.mit.edu/~goemans/18438F09/lec13.pdf#page=3).
The normalization only tests independence.
The determinants for the cost come from the original \(C\).
At each embedding apply the arithmetic-geometric mean inequality to the \(2^t\) squared minors in the Gram determinant.
After averaging, the mean of their log moduli is at least the minimum \(\mu_K(\Delta)\) for one fixed \(U\).
The principal determinant is bounded by the exterior norm of \(H\), at most the product of its eigenvalues above one.
Thus \(t(V+\log2)+2\mu_K(\Delta)\le E\), exactly (5).

For any extra column, nonzero residuals on distinct outside rows for the two pivots would give two enlarged determinants, each its old determinant times the indicated residual up to sign.
Maximality excludes this, forcing a common singleton support if both residuals are nonzero.
A zero residual can always be used when available.
Every correction, including zeroing the pivot columns, lies in the column space of \(C_{W,J}\).
Thus the change has rank at most \(t\), and every surviving column uses the same \(U\).
A nonzero minor of \(B\) can use only such columns.
Eliminating \(C_{U,J}\) in the corresponding enlarged submatrix of \(C\) therefore gives exactly \(\pm\Delta\) times that minor, with no power of \(\Delta\) depending on the size.

At each embedding \(qCC^*\) has the positive spectrum of \(H\) and \(r-k\) zeros.
Restriction to \(W\) cannot increase the defect rank \(r-k+s\).
Writing \(C_W=C_{W,*}\), the two terms in
\[
 BB^*-C_W C_W^*=(B-C_W)B^*+C_W(B-C_W)^*
\]
cost at most \(2t\) in rank.
The diagonal defect on \(r-2t\) rows leaves at least \(k-s-4t\) exact rows.
The count remains valid when that lower bound is negative, when \(W\) is empty or \(t=k\).
At \(t=0\) the determinant is one and there is no correction.

For each exact row the chosen entry is fixed by minimizing the logarithmic mean.
A singleton has denominator cost at least \(a+V/4\) by (3).
For \(b\ge2\) nonzero entries, averaging the arithmetic-geometric mean bound gives \(2\mu_K(d_i)\le-V-\log b\), so \(d_K(d_i)\ge-\mu_K(d_i)\ge(\log 2)/2\).
Disjoint supports give distinct chosen columns, and **every subset** gives a diagonal minor after reordering.
For each \(\mathfrak p\) take just the indices with \(v_{\mathfrak p}(d_i)<0\).
The enlarged minor has valuation \(v_{\mathfrak p}(\Delta)-\sum_i(-v_{\mathfrak p}(d_i))_+\ge-\ell_{\mathfrak p}\).
This includes the empty subset and allows negative pivot valuations.
Hence summation charges \(c+\mu_K(\Delta)\) only once.
Combining with (5) gives
\[
 D\ge a(k-s)+t\big((\log 2+V)/2-4a\big).
\]
The coefficient is positive since \(7/2<4\) and \(V\ge0\).
Now \(k\le D/a+2D/\gamma\) gives (6).
For the exact square matrix \(s=E=0\) and \(D=c(\Lambda_A)\), proving (2) after division by \(r\).

### Least slope, lines 313–343

An integer clearing \(A\) gives a full sublattice inside \(\Lambda_A\).
Multiplication by \(\zeta\) preserves the domain in both directions and is an isometry for \(M\).
The proposed \(H_{A,+}\) works since the spectral operation on each Hermitian block respects conjugation and dominates both the block and the identity.

I checked the [canonical polygon proof](../../claims/Yin_C_G0926_v1.md#filtration) for this Euclidean lattice.
Bounded integral wedges have finitely many possible values at each rank and determine rational spans, where saturation minimizes volume.
For two spans, projecting the second perpendicular to the first contracts the quotient by their intersection.
Saturating their sum can only lower its volume.
This proves submodularity of log covolume, also after subtraction of a linear rank term.
Choose a supporting slope strictly between the two adjacent slopes at the first nonzero vertex, or above the last slope if that vertex is the right endpoint.
All minimizers have the same rank and their sum also minimizes, so the vertex lattice \(J_0\) is unique.
Its slope is the least slope because the line of the first segment lies below every lattice point and is attained there.
This argument includes a single segment and ties along its interior.
It agrees with [Grayson, pp. 608–610](../../literature/pdf/Gra84.pdf#page=10), Lemma 1.15, Theorem 1.18, Remark 1.21 and Definition 1.23.

Uniqueness makes \(J_0\) invariant, hence an \(O\)-module whose rational span is stable under \(\mathbb Q[\zeta]=K\).
Its rank is \(kN\).
An invertible coordinate minor gives the stated \(K\)-isomorphism with inverse \(B_0\).
The image \(L\) spans \(K^k\) over \(\mathbb Q\) and lies in \(O^k\), so is full.
Then \(C=AB_0\) has full column rank and maps \(L\) into \(O^r\).

Since the shift is orthogonal, metric invariance implies commutation, allowing arbitrary conjugate-paired Hermitian blocks on the complexified shift eigenspaces.
For \(G_\sigma=B_\sigma^*M_\sigma B_\sigma\), domination gives \(G_\sigma\succeq B_\sigma^*B_\sigma\succeq I_k\) by the identity rows, and \(G_\sigma\succeq\sigma(C^*qC)\).
The two subspaces in line 332 have dimensions summing to \(k+1\).
Their common vector compares the ordered eigenvalues individually, without simultaneous diagonalization.
Thus \(\log\det G_\sigma\) dominates the sum of positive log eigenvalues of \(\sigma(C^*qC)\).
Complexification preserves the real determinant, so the covolume in the span is
\[
 [O^k:L]\left(\prod_{\sigma}\det G_\sigma\right)^{1/2}.
\]
There is no discriminant factor in the coefficient metric.
Taking logs and dividing by \(kN\) gives at least \(D_K(L,C^*qC)/k\ge\delta_0\).
The polygon then gives the same lower slope bound for every nonzero sublattice, including nonprimitive ones with no shift symmetry.

### Constants, limits and tests

I checked the square-root endpoints by rational squaring.
Integrating the geometric series for \(2/(1-u^2)\) through degree 40 gives the stated remainder bound starting with \(2u^{43}/43\).
Exact rational evaluation at all four inputs in lines 353–358, rounding outward, gives
\[
 \begin{aligned}
 0.0782976855309&<a<0.0782976855310,\\
 0.4812118249051&<\gamma<0.4812118252142,\\
 0.6931471805599&<\log 2<0.6931471805600.
 \end{aligned}
\]
The expression for \(\delta_0\) increases in both variables.
Even the candidate's wider bounds give \(0.05907391<\delta_0<0.05907393\), proving all stated margins.

For fixed strictly positive \(Q\), the cutoff in (A) is fixed and the embedding means are midpoint sums for the continuous logarithm.
Thus \(V\to m(Q)\), and (3) gives \(\liminf_{N\to\infty}d_K(x)\ge a-m(Q)/4\) along the grids with \(x\bar x=q\).
For fixed Laurent matrices, each nonzero determinant excludes only finitely many dyadic orders.
Specialization respects the involution and the domain contains \(Y(\zeta)O^r\) since its image lies in \(X(\zeta)O^r\).
The index of \(Y(\zeta)O^r\) in \(O^r\) is the absolute norm of \(\det Y(\zeta)\) and bounds the domain index from above.
Thus the grid mean of \(\log|\det Y|\) is at least \(ra\).
Continuous truncations from below dominate that mean and decrease in integral to \(m(\det Y)\), since the isolated logarithmic singularities are integrable.
This gives the required upper limit and \(m(\det Y)/r\ge a\), without assuming convergence of the untruncated averages or uniformity over matrices.

The rational test has minimum \(p^{-j}\) and roots solving \(z+z^{-1}=2+p^{-j}\).
The larger root decreases to one by strict increase of \(z+z^{-1}\) for \(z>1\).
Its logarithm is the stated archimedean measure, and scaling by \(p^j\) adds \(j\log p\).
For \(A=(1-\zeta)^{-1}\) the domain is \((1-\zeta)O\), of index two by \((Z^N+1)|_{Z=1}=2\), even for \(N=2\).
Consequently \(c=(\log 2)/N\) and all the conjugates of \(1+p^{-j}/|1-\zeta|^2\) exceed one, giving \(E=\mu_K(Q_j(\zeta))-2c\).
The log mean of \(H_A-1\) is \(-j\log p-2c\), violating the integral minor estimate also for \(p=2\).
Here \(A\Lambda_A=O\) and \(H_A\succeq I\), so the change of variables retains the full sum for that symbol.
The cost \(c+E/2=\mu_K(Q_j(\zeta))/2\) tends to \(m(Q_j)/2\) as \(N\to\infty\) first, then to zero as \(j\to\infty\).

For the reciprocal or antireciprocal polynomial \(P\), the symbol equals \(\pm z^{-\deg P}P^2\).
The domain for \(A=1/P(\zeta)\) is \(P(\zeta)O\) when defined, giving the asserted index, two for \(1-z\) and one for the constant example.
These controls drop the odd root, and the first also has a circle zero.
A fixed monic cyclotomic product has measure zero on the logarithmic scale and adds only circle zeros.
It preserves the odd order off the circle.
For large enough grids all values are nonzero and the padded symbol satisfies its own (A).
The finite argument only used positivity on those embeddings and the constant coefficient average.
Varying \(F=z^N+1\) defeats uniform grid avoidance.

I checked [v917, (8)](../../claims/Yin_C_G0345_v917.md#multipliers) also for these boundary zeros.
The real outer factor with half the boundary multiplicities has constant one after normalization, and \(e^{m(G)}\ge1\) for the integral symbol.
The triangular bound by centered Gaussian sums and sign averaging across consecutive blocks give bounded normalized logs and superadditivity of the logs, hence existence of pressure.
For a fixed monic multiplier of degree \(d\), monic division makes the multiplication lattice primitive, with projected complementary covolume \(1/\sqrt{D_n}\).
Here \(D_n\) is the Gram determinant of its columns.
The affine minimum above a projection \(w\) costs at least \(t_{n+d}\|w\|^2\), with polynomially bounded \(1/t_{n+d}\) by removing arcs of total probability at most \(1/(2(n+d))\) and using the coefficient Cauchy–Schwarz bound.
Poisson summation centers each fiber and bounds the projected sum by \(t_{n+d}^{-d/2}\sqrt{D_n}\,\vartheta^d\), since the dual injects by coordinate projection into \(\mathbb Z^d\) with lengths contracted.
Inclusion gives the other inequality.
For multiplier \(F\), [Den09, Theorem 2](../../literature/pdf/Den09.pdf#page=3) applies to bounded nonnegative \(|F|^2\) positive off finitely many points, giving \((\log D_n)/(2n)\to m(F)=0\).
The remaining log costs are \(o(n)\) for fixed inputs, proving pressure invariance without a strict-positivity limit for the padded symbol.

### Source completeness and scope of reliance

I find the sources sufficient at the checked uses, subject to the precise AD00 proof qualification above.
I checked the original statements cited above and the [Smy08 root and height formulas (1)–(5)](../../literature/pdf/Smy08.pdf#page=1) and [Den09 integral convention](../../literature/pdf/Den09.pdf#page=1).
The total logarithmic measure has no degree divisor.
The separate normalized-height sentence in Den09 is unused.
For the multiplier argument I checked [DR10, §1, p. 2](../../literature/pdf/DR10--author-survey.pdf#page=2) and [Tao09, §3, Exercises 41 and 54](../../literature/pdf/Tao09/fourier-transform-20090406.html).
The Gaussian after an invertible linear change and translation is Schwartz, and the Fourier transform has positive centered coefficients and the reciprocal covolume factor.
I accept the established statements at these interfaces without a recursive audit of their source proofs.

[Zan10, Theorem 2.1, p. 6](../../literature/pdf/Zan10--arxiv-v1.pdf#page=6) gives a finite exceptional set for this fixed one-dimensional base, since an odd order persists under every power pullback and excludes a square over the geometric function field.
It gives no cutoff used here.
[EPF26, p. 8](../../literature/pdf/EPF26.pdf#page=8) gives the simultaneous approximation scale with parameter four and coordinates \(j/(2N)\).
The strict inequalities come from the half-open boxes.
The square and compression arguments of [C917 v44](../../claims/Yin_C_G0917_v44.md#square) and [C345 v163](../../claims/Yin_C_G0345_v163.md#compression) are antecedents only.
Neither their cutoffs nor an invertible parameter are assumed.

After the independent checks I compared [R1565](Yin_R_G1565_v1.md#finding) for the field, [R1585](Yin_R_G1585_v1.md#finding) for the grid, [R1491](Yin_R_G1491_v1.md#finding) with its [source recheck](Yin_R_G1491_v1.md#source-recheck) and [R1584](Yin_R_G1584_v1.md#finding) for slopes, and [R1583](Yin_R_G1583_v1.md#finding) for the multiplier.
I also compared the method passages in [R1567](Yin_R_G1567_v1.md#finding) and [R562 v163](Yin_R_G0562_v163.md#whole-proof).
The v917 and v918 bodies through lines 312 and 252 match the respective reviewed hashes.
I checked the current field and filtration passages directly, without assuming byte identity with the earlier review inputs.
No prior verdict supplies a missing step.

The references to (1), (7) and (8) in [v922](../../claims/Yin_C_G0345_v922.md#statement) point downstream.
This review covers neither that Gaussian estimate nor the [decimated comparison](../../claims/Yin_C_G0345_v923.md#statement).
It establishes no existence of representations, unconditional pressure comparison, uniform cutoff over symbols or resolution of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v921 statement](../../claims/Yin_C_G0345_v921.md#statement) | Entire statement, hypotheses, (A), (2), (3), (6), least slope, varying ranks, domains and metrics, and limits of the claim. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0345_v921.md#grid-data) | Power bases, embeddings, coefficient metric, trace, adjoint, positivity and normalization of V. |
| [Finding](#finding) | [Field costs](../../claims/Yin_C_G0345_v921.md#field-costs) | Prime weights, product formula, height, reciprocal cost and all constants. |
| [Finding](#finding) | [Matrix costs](../../claims/Yin_C_G0345_v921.md#matrix-cost) | Rectangular full rank, full submodule without global freeness, spectral multiplicities and normalization. |
| [Finding](#finding) | [Comparison lattice](../../claims/Yin_C_G0345_v921.md#comparison-lattice) | Domain, invariant dominating metrics, spectral maximum and all four conclusions. |
| [Finding](#finding) | [Square](../../claims/Yin_C_G0345_v921.md#square) | Next grid, support, cutoff, phases, noninvertible substitutions, strict interval and odd order. |
| [Finding](#finding) | [Scalar](../../claims/Yin_C_G0345_v921.md#scalar) | Torsion exclusion, unramified branch at seven, both orientations of (3) and integral quotients. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0345_v921.md#minor-cost) | All orders, every finite prime, local lengths, integral left factors, star and identity subtraction. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0345_v921.md#rank) | General integral positive Hermitian middle matrix, determinant, exterior norm, concavity and (4). |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0345_v921.md#pivots) | Complement count, fixed minimum, Gram determinant and (5), including the empty pair. |
| [Finding](#finding) | [Sparse rows](../../claims/Yin_C_G0345_v921.md#sparse) | Maximality, zero residuals, common pivot for minors, both rank costs and exact row count. |
| [Finding](#finding) | [Simultaneous costs](../../claims/Yin_C_G0345_v921.md#simultaneous) | Both row types, prime-dependent subsets, one pivot charge, constants, (6) and (2). |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0345_v921.md#slope) | Invariant first vertex, field span, projection, block inequalities, volume and all sublattices. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0345_v921.md#constants) | Exact rational checks of the square-root endpoints, log series, remainder and every numerical interval. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v921.md#limits) | Scalar lower limit, Laurent matrix specialization, index, truncation and order of quantifiers. |
| [Finding](#finding) | [Rational test](../../claims/Yin_C_G0345_v921.md#rational) | All primes and positive exponents, index two, distortion, failed minor bound and ordered limits. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0345_v921.md#padding) | Reciprocal signs, both examples, fixed cyclotomic multipliers, grid avoidance and pressure limits. |
| [Finding](#finding) | [C917 v42](../../claims/Yin_C_G0917_v42.md#field) | Field calculation for every required dyadic size, with the full cyclotomic field used here. |
| [Finding](#finding) | [C345 v918 grid](../../claims/Yin_C_G0345_v918.md#grid) | Signed shift and fixed positive symbol limit (5). |
| [Finding](#finding) | [C345 v918 quotient](../../claims/Yin_C_G0345_v918.md#norm) | Scalar orientation, basis, transpose and norm conventions only. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, vertex uniqueness and the first segment bound for arbitrary Euclidean metrics. |
| [Finding](#finding) | [C926 v5](../../claims/Yin_C_G0926_v5.md#slope) | Definition of least slope over all nonzero sublattices only. |
| [Finding](#finding) | [C345 v917 statement](../../claims/Yin_C_G0345_v917.md#statement) | Pressure and the scope of the comparison in (2). |
| [Finding](#finding) | [C345 v917 translates](../../claims/Yin_C_G0345_v917.md#gaussian) | Gaussian transformation (3) and centered maximum. |
| [Finding](#finding) | [C345 v917 pressure](../../claims/Yin_C_G0345_v917.md#factor) | Outer factor and existence for nonnegative integral symbols. |
| [Finding](#finding) | [C345 v917 multipliers](../../claims/Yin_C_G0345_v917.md#multipliers) | Projection argument and (8) at fixed monic cyclotomic products, including circle zeros. |
| [Finding](#finding) | [AD00](../literature/AD00/Yin_U001.md#ad00-u001) | Height, conductor, Lemma 1 statement with proof qualification above, Lemma 2 and Proposition 1 at seven prime to the conductor. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U003.md#local-valuation-interface) | Tags 034X and 00PD at nonzero primes of the integer ring. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion at two. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean slope convention, attainment, uniqueness and isometries. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic integral and isolated circle zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root formula and absolute height weights. |
| [Finding](#finding) | [Den09 determinant](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 at the nonnegative square symbol in v917. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor and root selection in v917 only. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Gaussian transform attribution, with Exercise 54 checked separately in the original. |
| [Finding](#finding) | [Zan10](../literature/Zan10/Yin_U001.md#zan10-u001) | Qualitative comparison for a fixed degree-two cover only. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Simultaneous approximation attribution only. |
| [Finding](#finding) | [C917 v44](../../claims/Yin_C_G0917_v44.md#square) | Comparison of integral support and lifting to a Laurent square only. |
| [Finding](#finding) | [C345 v163](../../claims/Yin_C_G0345_v163.md#compression) | Comparison of residue compression only. |
