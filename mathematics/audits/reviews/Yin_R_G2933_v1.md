---
author: Yin
---

# Independent review of large values on the full grid of a periodic trace lift

## Finding

At 2026-12-30T17:49 UTC I found **no mathematical gap** in the [statement of C992 v19](../../claims/Yin_C_G0992_v19.md#statement) or its complete argument, including the example and the conditional calculation for shorter periods.
I checked the entire working file at SHA-256 `D6B6711DEE70258C0ED0C44DBC721359FC78094CD609BCC08AEBB3295C058F2F`.
The conclusion covers arbitrary number fields containing the grid, with the full coefficient congruence in (1).
The stronger finite-place assertions use the integral inverse where specified.
Estimate (17) remains a sufficient hypothesis, and this intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the object, digest, scope and round context, including adoption information about earlier work.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories excluded.
Only then did I consult the applicable fixed decisions, review findings and local source evidence.
I used no development dialogue or author defense.

### Local orders and complementary minors

The roots of the monic polynomial with constant one are units, so negative powers reduce along with positive ones.
The trace differences for a period give a Vandermonde system on the distinct visible residues with unknowns \(m_z(z^T-1)\).
This forces \(z^T=1\) even for a nonminimal period.
At each prime above \(p\) the grid reduces bijectively since \(p\nmid T\).
In the cyclotomic field the trace congruence holds at each prime over \(p\), all of which are unramified, so its extension to the local ring of \(L\) holds through the full exponent of \(p\).
Summing against \(\xi^{-j}\) over the period therefore gives \(\gamma_\xi\equiv Tm_{\xi\bmod\mathfrak P}\) at that precision.

Evaluation on the grid diagonalizes multiplication modulo \(X^T-1\).
Full support gives the unique representative of \(p/E\) of degree below \(T\), and division by \(1-X^T\) preserves integrality when \(D\) is integral.
Then \(\gamma_\xi D(\xi^{-1})=p\) makes both factors units away from \(p\), giving the exact orders of \(w_\xi=\gamma_\xi/T\) over \(T\).
At each prime over \(p\) exactly \(r\) values of \(\gamma_\xi\) are units and each remaining value has order exactly \(\operatorname{ord}_{\mathfrak P}(p)\).
Thus the product of the values divided by \(p^{T-r}\) is a global unit.

In the expansion of \([MF_J,F_{I^c}]\) the last columns force the first columns to use rows \(I\).
After extracting \(M\), the coordinate columns \(F_J\) force rows \(J\), leaving rows \(J^c\) and columns \(I^c\) of \(M^{-1}\).
The two zero-based expansion exponents each include \(r(r-1)/2\), so their difference gives precisely the parity in (3).
The complementary determinant contributes \(p^{-(T-r)}\) since \(M^{-1}=B/p\).
This also works for \(r=T\) with the empty determinant, and the common unit has mean log modulus zero.

### Counting and weighting the minors

In each Fourier matrix the \(r\) consecutive rows starting at any index form a rescaled Vandermonde matrix, including across the end of the period.
Counting incidences with all \(T\) indexed windows gives at most \(jT/r\) indexed rows in any \(j\)-dimensional subspace.
The product of \(T(r-j)/r\) for \(0\le j<r\) divided by \(r!\) equals \((T/r)^r\).
The diagonal multiplicities are invertible, so a trace minor survives precisely when both row selections are bases for their respective signs.
This gives \(N\ge(T/r)^{2r}\) even with repeated indexed rows.
Every surviving determinant reduces to a nonzero prime-field element at every prime above \(p\).
The absolute value of its field norm is a positive integer, hence \(n_L(b_{IJ})\ge0\).
These arguments include \(r=1\) and \(T=1\) when allowed, with no admissible positive \(k<r\) for \(r=1\).

At each embedding the orthonormal columns with entries \((\sigma\xi)^i/\sqrt T\) give singular values \(p x_{\sigma,\xi}\).
Expanding the principal minors of the Gram matrix by Cauchy–Binet conjugates the first determinant and counts each ordered pair of index sets once.
Replacing the selected \(x\)'s by the largest \(r\) values and raising any value below one to one gives (8) after squaring.
Applying log concavity on the positive support of \(\rho\) gives (9), with omitted terms only increasing its left side.
The choices \(y=1\) and \(y_{IJ}=\exp(2n_L(b_{IJ}))\) give nonnegative cost and the exact optimizer \(\rho=y/\sum y\), respectively.
For uniform weight on \(N'\) pairs the cost is \(\log(N/N')/(2r)\).
Keeping the weights fixed over embeddings turns the mean weighted log squares into \(2r a_\rho\).
Consequently (8) gives the first inequality of (4) after optimization, and \(\binom Tr\le(eT/r)^r\) gives the second with the loss \(r\log p\).

### Phase integration and exceptional sets

The grid interpolation polynomials \(G/(1-\lambda_\xi X)\) have value \(T\) at their own inverse point and zero at all other grid points.
Thus \(R_v\) has samples \(-v\) on \(S\) and \(z_\xi\) elsewhere.
Its degree below \(T\) makes the grid and circle mean squares equal, and the sample bound is \((k+(T-k)e^{2b})/T\le e^{2b}\).
Concavity applied to \(\tfrac12\log(1+|R_v|^2)\) bounds \(\int\log^+|R_v|\,d\nu\) by \(\tfrac12\log(1+e^{2b})\le b+\tfrac12\log2\).
Jensen gives \(m(G)=0\), so the reciprocal costs at most \(\log2\), and subtraction costs another \(\log2\).
This accounts for \(C_0=\tfrac52\log2\) in (10).

Outside finitely many cancelling phases the residues are nonzero and the distinct poles give a coprime numerator and denominator.
The complex part of C992 v14 applies before any algebraic specialization of the coefficients.
Its two triangular contractions give the determinant bound \(e^{nJ}\) by completing the output frame and using the first contraction's determinant of modulus \(e^{-nJ}\).
Here \(J\) is the integrated positive logarithm of \(f_v\).
Rows \(k-1+i\) and columns \(k-1-j\) in length \(2k-1\) give the coefficient at \(i+j\) even for \(k=1\).
The ordinary transpose in the Hankel factorization gives absolute determinant \(\Delta_\sigma(S)T^{-k}\prod_{\xi\in S}|z_\xi+v|\).
Each phase logarithm has mean \(\log^+|z_\xi|\) by Jensen, including the integrable boundary zero when \(|z_\xi|=1\).
The common phase therefore gives (11) by linearity.

For a moving set of the largest \(k\) values the distance bound \(2\sin(\pi/T)\ge4/T\) costs at most \(k(k-1)\log T\) for the squared differences.
Together with \(k\log T\) and the remaining \(r-k\) terms this gives \(k^2\log T\) and coefficient \(r+k-1\) in (5), including ties.
For fixed algebraic indices, each difference is a nonzero algebraic integer, so its mean log modulus is nonnegative over all embeddings.
At most \(r\) outside terms are needed, yielding \(k\log T\) and coefficient \(r+2k-1\) in (6).
Only the fixed-set calculation uses this norm average.

### Sizes and quantifiers

In (12) the geometric cost and the integral cost are each at most \(\lambda rU/4\), using \(2k-1\le2r\).
Both remaining coefficients are at most \(3r\), leaving the lower bound \(\lambda U/6\).
Writing \(q=\lambda rU/(4\log T)\), the largest integers allowed by these sufficient tests are \(\lfloor\sqrt q\rfloor\) and \(\lfloor q\rfloor\) respectively, subject to \(1\le k<r\).
Shrinking a fixed set increases the outside maximum weakly, covering the empty set as well.

Strict decrease against all integer competitors excludes zero roots and proper factors, and bounded degree gives only finitely many competitors below \(\log2\).
The strict-record reduction gives eventual reciprocal units of even degree.
If a power generated a proper subfield, all extensions of a given embedding of that subfield would have the same modulus on the root.
The relative norm would then have lower degree and positive total measure at most \(\mu\), contradicting strict decrease.
In the given prime range C992 v10 gives \(r\log p/d\to\infty\), hence \(r\to\infty\).
For \(U=\log T\) and \(\lambda=\delta/(4(1+\delta))\), (4) gives \(L_r/r\ge2\lambda U-1/2\), eventually at least \(\lambda U\).
Also \(U\ge2(1+\delta)\log p\) makes \(H_E+C_0=o(U)\).
With \(c_\delta=\lambda/6\), both \(c_\delta^2\le\lambda/4\) and \(c_\delta\le\lambda/4\) hold, so the two floors in (7) are eventually admissible.
An embedding attaining at least the first mean supplies the simultaneous count including the extra point.
If at most \(\lfloor c_\delta r\rfloor\) points ever reached the threshold, removing all of them would give a strictly smaller outside logarithm at every embedding, contrary to (7).
The second count allows different embeddings for different points and gives no uniform positive lower bound on the proportion of witnessing embeddings.
The threshold for \(|\sigma(w_\xi)|\) is \(pT^{c_\delta-1}\).
All bounds use the complete embedding average without a field degree restriction, with a uniform tail for a fixed record sequence and the stated common envelope for \(H_E\).

### The inverse and the two examples of period length

For every prime \(p\ge5\), even \(d=p-1\) makes both prescriptions reciprocal, so coefficientwise Chinese remaindering preserves both endpoints.
Translation by one gives a monic polynomial congruent to \(X^d\) modulo two with constant term two modulo four, exactly the monic Eisenstein hypotheses.
The perturbation by a multiple of \(4p\) preserves them.
Taking \(A_0(2^{d-1}-2)\) larger than the maximum modulus of the initial polynomial on the circle of radius two gives the strict Rouché comparison with \(A_0X^{d-1}\).
There are \(d-1\) interior zeros with multiplicity and a unique exterior root, so \(\mu>\log2\).
A collision of positive powers persists under an automorphism carrying one root to that exterior root and would give two distinct exterior roots.
Transitivity therefore gives degree \(d\) for every positive power.

The \(r\)-th roots have multiplicity two modulo \(p\), so the trace is minus the indicator of multiples of \(r\) for all integer indices and has least period \(r\).
For every \(\ell\ge1\) we have \(pn=h+1\) and \(p\nmid rh\).
The top exponent \(p(n-1)=h+1-p<h\) in the first sum gives \(\deg E<T\), and reduction leaves exactly \(-S_h(X^r)\) with the required coefficients.
Multiplying out using \(Y^jS_h=S_h-GS_j\) gives quotient \(\sum_{j=0}^{p-1}S_j-p\) in \(ES_p-p\) upon division by \(G\).
For \(\ell=1\) the term \(Y^h\) reduces to one, so \(D=S_p+G=1+S_h\) adds exactly \(E\) to this quotient.
For \(\ell\ge2\) one already has \(p-1<h\).

At every grid point with \(y=\xi^{-r}=1\), the actual values are \(E(\xi^{-1})=pn-h=1\) and \(D(\xi^{-1})=p\).
For every other \(y\in\boldsymbol\mu_h\), coprimality gives \(y^p\ne1\), and \(D(\xi^{-1})=(1-y^p)/(1-y)\).
Each \(y\) has \(r\) preimages, the added \(G\) vanishes everywhere on the grid, and the product equals \(p\) at all points under every embedding.
This checks full support, (14), exact denominator orders over \(T\) and integrality of \(w_\xi\) elsewhere.

The two geometric sums give (15) as an ordinary rational identity.
Each reciprocal binomial costs at most \(\log2\) by Jensen, so the two terms and subtraction cost at most \((3+1+1)\log2\).
For \(\ell=1\), \(y^p=y\) gives normalized moduli \(1/p\) or one and \(T/(r\log p)=(p-1)/\log p\to\infty\).
For \(\ell=3\), \(T/(rp^2)^{1+\delta}\) grows as a positive constant times \(p^{1-3\delta}\) for each fixed \(0<\delta<1/3\).
The chosen phase has \(p^2/h<1/2\) and \(p^3\equiv1\bmod h\), giving numerator at least \(4p^2/h\) and denominator at most \(2\pi/h\).
Thus the lower bound \(2p^2/\pi\) is compatible with the uniform circle estimate.

### The short-period limit

For \(\ell=1\), each residue block reduces to a rank-one matrix with every entry equal to \(-1\).
A surviving minor must take one row and one column per block, giving exactly \(h^{2r}\) pairs.
The independent matches under uniform sampling each have probability \(1/h\), with determinant factor of modulus \(h\) on a match and one otherwise.
The mean log per block is \((\log h)/h\), and the mean square per block is \(h+1-1/h\).
The integer minors therefore give exactly (16) after optimizing over all common weights.
Support on the \(h^r\) fully matched pairs costs at least \(\log h/2\) by the entropy bound.
The right side of (17) minus this optimum is \(\epsilon\log h+\log(1+1/h)-\tfrac12\log(1+1/h-1/h^2)\).
Here \(K=r\) since all orders dividing \(r\) occur.
Shrinking records in the stated prime range satisfy \(r/K\to0\).

On those records \(p^r\) divides the nonzero determinant of multiplication by \(X^T-1\) modulo \(P\) because the reduced kernel has dimension at least \(r\).
The root product is bounded by \(2^d e^{T\mu}\), so \(T/(r\log p)\ge(1-d\log2/(r\log p))/\mu\to\infty\).
For \(U=\log(T/r)\) this gives \(U\ge\log\log p\) eventually, \(H_E+C_0=o(U)\) and \(\log T/(rU)=1/r+\log r/(rU)\to0\).
If the same \(0<\epsilon<1/2\) in (17) holds throughout the specified family on the tail, substitution in (4) gives \(L_r/r\ge\epsilon U-1/2\).
For \(\lambda=\epsilon/2\) this supplies (12) eventually, and \(q=\epsilon rU/(8\log T)\to\infty\) gives both asserted growing sizes.
The optimum may depend on the input subject to the common choice across embeddings.
The additional estimate on records and a construction controlling \(H_E\) both remain open.

### Source evidence and scope

I found the source evidence sufficient for the uses listed below.
I accepted the cited established statements and conventions at the recorded editions and checked their applicability without re-auditing original source proofs.
Den09 supplies the probability normalization and integrability.
The linked unit gives the leading-coefficient formula as a Jensen consequence, with no division by the degree.
The general root product is not displayed on the cited pages of Den09.
I used Hay59's centered formula (1.2) with nonzero center values and the recorded treatment of boundary zeros.

For C992 v10, v12, v14, v18 and C933 v35 the mathematical texts before assessment history, normalized to one final newline, matched the digests in their selected findings.
I used those findings only at the indicated interfaces.
The digest in R1808 differs from the present C345 v929 body, whose decision records a source clarification.
I used its complementary-minor discussion as context and checked both expansions in v19 directly.
I did not repeat the entire upstream proof chain or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v19 statement](../../claims/Yin_C_G0992_v19.md#statement) | I checked (1)–(7), all field and period choices, the smallness condition and both witness quantifiers. |
| [Finding](#finding) | [C992 v19 context](../../claims/Yin_C_G0992_v19.md#origin) | I checked the roles of the minimum, cyclic inverse and earlier determinant comparison. |
| [Finding](#finding) | [C992 v19 inverse and minors](../../claims/Yin_C_G0992_v19.md#cyclic) | I checked the quotient, valuations, common unit, complementary indices and signs. |
| [Finding](#finding) | [C992 v19 bases](../../claims/Yin_C_G0992_v19.md#bases) | I checked cyclic windows, both basis counts and nonvanishing at every prime above the modulus. |
| [Finding](#finding) | [C992 v19 optimization](../../claims/Yin_C_G0992_v19.md#weights) | I checked (8)–(9), the embedding average and the exact optimizer in (4). |
| [Finding](#finding) | [C992 v19 phase](../../claims/Yin_C_G0992_v19.md#phase) | I checked interpolation, logarithmic costs, compression and phase integration in (10)–(11). |
| [Finding](#finding) | [C992 v19 sets](../../claims/Yin_C_G0992_v19.md#sets) | I checked both separation estimates and the distinct coefficients in (5) and (6). |
| [Finding](#finding) | [C992 v19 counts](../../claims/Yin_C_G0992_v19.md#counts) | I checked (12), the floors in (7), uniform tails and the two counts of witnesses. |
| [Finding](#finding) | [C992 v19 examples](../../claims/Yin_C_G0992_v19.md#example) | I checked irreducibility, power degrees, (13)–(15) at every allowed length and both specializations. |
| [Finding](#finding) | [C992 v19 short example](../../claims/Yin_C_G0992_v19.md#cost) | I checked the exact block count, both values in (16) and the concentration cost. |
| [Finding](#finding) | [C992 v19 shorter periods](../../claims/Yin_C_G0992_v19.md#limits) | I checked the conditional use of (17), the size scales and the failure of (17) in the example. |
| [Finding](#finding) | [C992 v10 definitions](../../claims/Yin_C_G0992_v10.md#statement) | I checked the full grid, compulsory orders, support size and normalization of the lift. |
| [Finding](#finding) | [C992 v10 period](../../claims/Yin_C_G0992_v10.md#period) | I checked the trace period and (12) through the full ramification exponents. |
| [Finding](#finding) | [C992 v10 norms](../../claims/Yin_C_G0992_v10.md#norm) | I checked (15) for integral elements, units and pairs of conjugate embeddings. |
| [Finding](#finding) | [C992 v10 growth](../../claims/Yin_C_G0992_v10.md#loss) | I checked the divergence following (17) and the vanishing visible fraction on strict records. |
| [Finding](#finding) | [C992 v10 attainment](../../claims/Yin_C_G0992_v10.md#minimum) | I checked the contextual assertion of attainment over extensions at the finite places. |
| [Finding](#finding) | [C992 v12 inverse](../../claims/Yin_C_G0992_v12.md#inverse) | I checked the value orders in (12) and their complementary relation to visibility. |
| [Finding](#finding) | [C992 v12 period bound](../../claims/Yin_C_G0992_v12.md#records) | I checked the determinant bound and the divergence of \(T/(r\log p)\). |
| [Finding](#finding) | [C992 v14 compression](../../claims/Yin_C_G0992_v14.md#rectangle) | I checked (14) and the square Hankel specialization with arbitrary nonzero complex coefficients. |
| [Finding](#finding) | [C992 v18 comparison](../../claims/Yin_C_G0992_v18.md#limits) | I checked the earlier comparison's remaining denominator cost as context. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors and the eventual unit, reciprocity and power hypotheses. |
| [Finding](#finding) | [C345 v929 minors](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the precedent for complementary minors and the extent of the adaptation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization in arXiv v1, §1, pp. 1–2 and the unit's Jensen consequence. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal exponents and norm convention of arXiv v5, §2, p. 4. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the transpose convention of arXiv v3, (1), p. 1 and Theorem 7 and Corollary 8, p. 16 for the complex Gram product. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized finite transform in arXiv v5, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary zeros in the TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic translated polynomial against Theorem 4.1, pp. 3–4 of the author notes. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk comparison and multiplicities in Corollary 7.44, pp. 83–84 of the May 2023 notes. |
| [Finding](#finding) | [Mil22 book](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Galois orbit description in Chapter 3, Remark 3.14, p. 46 for roots and powers. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked prior coverage of the v10 local exponents, norm formula, minimum and record growth. |
| [Finding](#finding) | [R2874](Yin_R_G2874_v1.md#finding) | I checked prior coverage of the v12 period determinant and inverse values. |
| [Finding](#finding) | [R2906](Yin_R_G2906_v1.md#finding) | I checked prior coverage of the v14 complex compression before averaging. |
| [Finding](#finding) | [R2926](Yin_R_G2926_v1.md#finding) | I checked the contextual distinction in v18 between coefficients and Fourier weights. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of the strict-record reduction in C933 v35. |
| [Finding](#finding) | [R1808](Yin_R_G1808_v1.md#finding) | I checked the earlier complementary-minor discussion and citation qualification at their historical scope. |
