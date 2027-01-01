---
author: Yin
---

# Independent review of the denominator bound and the variation threshold in C1039 v13

## Finding

I find the finite inequality (2) and both strict sides of the variation threshold valid under the stated hypotheses.
The proof gives the claimed denominator growth as variation tends to one and a common denominator for all orders above the threshold.
The only outstanding issue I identified concerns attribution of the lacunary estimate.

I conducted this isolated review for Sheng Yin at `2027-01-01T22:37` UTC as a fresh Codex reviewer with no role in developing the proof.
I checked the entire working file [C1039 v13](../../claims/Yin_C_G1039_v13.md#statement) with SHA-256 `740055B2D2A28F58B6997DABCDD392800E5C764EA3D128D2BDBCFFBF61E85363`.
The assignment supplied the scope, the hash and notice of the adoption of v10 with a clarification at the center.
I formed my initial findings from the candidate and the mathematical passages of C1036 v9 and C1039 v10 with assessment histories withheld.
I then checked the relevant decisions, the source evidence and the limited passages of R3405 and R3477 identified below.
I used no proposer dialogue, defense or earlier assessment of v13.
This review concerns the fixed intermediate argument only.

### The filtered moments and separated indices

The smallest index in (3) is \(N-L-d\ge1\), even at the largest allowed window.
Thus the zero prefix handles every term below \(N\) without introducing \(a_0\).
Reciprocity gives \(D=P\), and \(D(1/x)=0\) kills each original root.
Irreducibility and positive measure exclude torsion among those roots.
The remaining coefficient at \(z_y^{-j}\) is \(p_y y^N D(z_y)\), with \(|y^N|=1\).
This gives (4) and \(|h_j|\le A\), while integrality of \(D\) gives \(Bh_j\in\mathbb Z\).
The prefix gives \(h_0=1\), \(h_1=D_1+c\) and vanishing at all the indicated negative indices.
In the gap, taking the constant coefficient of \(H_KT\) therefore reproduces the pairing even when \(K=R\).

The translates of \(\mathcal F_{L+1}\) reproduce both signs of the Fourier indices with the taper in \(U\).
The negative coefficients vanish, and unit mass bounds the integral of \(|U|\) by \(A\).
Since \(U(0)=1\), the excluded radii form a finite set even if \(U\) is constant.
Reflection preserves boundary modulus and puts every remaining zero outside the closed disk.
The resulting square root and the removed ratios have absolutely convergent Taylor series on the circle.
Their product construction gives \(uv=U(rz)\) and equal squared coefficient norms \(I_r=\int |U(rz)|\,d\nu\).

For each \(j_i\), split the convolution at \(l=j_i/2\), assigning equality to the first sum.
Cauchy–Schwarz bounds the squared modulus of the coefficient by \(2I_r\) times the sum of the two squared coefficient norms restricted to \([j_i/2,j_i]\).
Strict doubling makes those intervals disjoint, so the sum of the squares is at most \(4I_r^2\).
Polynomial convergence as \(r\uparrow1\) is uniform and gives convergence of the integrals and every selected coefficient.
Each limiting selected coefficient has modulus at least \(1/(2B)\), since \(j_i\le L/2\) and \(Bh_{j_i}\) is a nonzero integer.
Hence \(b\le16A^2B^2\), including the empty selection.

### Both gap estimates

When \(H_K=DF\), coefficient comparison forces \(F_0=1\) and \(F_1=c\), including when \(h_1=0\).
For \(|c|<2\), expansion at \(t=c/2\) gives the pairing \(1-t^2+ct=1+c^2/4\).
Discarding high positive powers with uniform error \(\eta\) leaves the pairing intact, and division by \(1+\eta\) preserves a strict margin once \(W(c)/(1+\eta)>V_0\).
For \(|c|\ge2\) the signed monomial gives \(|c|\), agreeing with the other formula at both endpoints.
The margin and the test degree are independent of \(K,B,N\).

All roots are simple and nonzero, so multiplying \(J_m\) by \(z^{dm}\) gives a polynomial divisible by \(D\).
Before the shift the product has exponents in \([-dm,dm]\), and comparison of the extreme powers using \(D_0=D_d=1\) gives the same bounds for \(J_m/D\).
Each circle factor is in \([0,1]\) and its mean defect is \(1/m\).
The finitely many other factors have uniformly exponentially small defects for fixed \(P\).
Telescoping the product gives the stated \(L^1\) defect and the supremum bound.

By coefficient extraction \(\|F\|_\infty\le(K+1)\|F\|_1\) for the circle norms.
Even with overlaps the removed arcs carry at most half the integral.
Away from the zeros, the ratio of \(|D|\) to the distance from its circle zero set has a positive lower bound by simplicity and compactness.
Off the arcs this gives \(|D|\gg_P(K+1)^{-1}\), hence \(|F|\ll_P A(K+1)^2\) there.
Doubling the remaining integral and applying the coefficient bound gives the required cubic supremum estimate.
Thus the errors in testing with \(T_0J_m/D\) are bounded by a fixed multiple of \((K+1)^3/m\).
Choosing the multiplier in \(m=\lceil C(K+1)^3\rceil\) large enough makes the error smaller than the fixed margin and forces \(R<dm+\deg_{\pm}T_0\).

When divisibility fails, the geometric sum gives \(\mathcal F_m(z/\lambda)\le\min(m,4/(mu^2))\) for \(u=|z-\lambda|>0\).
Multiplication by \(|D(z)|\ll_P u\) gives two summable geometric tails, and the product vanishes at \(u=0\).
For \(m>K\) the pairing is exactly \(\sum_{j=0}^K(1-j/m)h_j\lambda^j\).
The reciprocal dyadic sum is at most \(2/K\), so the total taper error is at most \(A(K+1)\).
This proves (7) for every circle root with a common constant.

Irreducibility over the rationals precludes a common root of \(D\) and \(BH_K\) in this case.
The monomial basis modulo the monic \(D\) gives an integral multiplication matrix, and evaluation at the distinct roots gives its eigenvalues \(BH_K(\lambda)\).
The determinant therefore has absolute value at least one.
For \(b>0\), (7) at the \(s\ge1\) circle roots and the trivial bounds elsewhere yield \(b^s\ll B^d(K+1)^d e^{K m(P)}\).
The count is \(b=\lfloor\log_2 R\rfloor-\lfloor\log_2 K\rfloor\), so \(R/K<2^{b+1}\) even for \(b=0\).
This gives (8).
In both branches \(\log(R+1)\le\log(2K)+\log(R/K)\) is bounded by \(\exp(C_1(B+K))\) after enlarging the fixed constant, proving (9).

### Iterating the bound

Each replacement uses a valid gap, including \(j=2k+1\), and the new indices alone satisfy (5).
The starting index needs no nonvanishing hypothesis, so the argument also covers \(h_1=0\).
With \(x=\max(B,k)\), one has \(B+2k\le3x\).
Thus (9) increases \(\log^* x\) by a bounded amount because \(e^x\ge2x\) absorbs any fixed multiplier in a fixed number of iterations.
At termination either \(L\le2(\lfloor L/2\rfloor+1)\) with (9) available at \(R=\lfloor L/2\rfloor\), or \(L<4k+2\).
Both cost at most a fixed number of additional iterations.
Since \(\log x\le x-1\) for \(x\ge1\), the initial cost is at most \(B\).
This gives (2) also for \(B=1\), and \(L=1,2,3\) have costs \(0,1,2\).
For \(c\ne0\) one may fix \(V_0=(1+W(c))/2>1\) along any sequence with \(V\to1\) and apply (2) eventually to the least common denominator.

### Rational realization and the limiting variation

For \(0<|c|\le2\), the two moduli are \(|1+tz|^2\) with mean \(1+t^2\).
At \(t=\pm1\), \(G=z^{-2}F\) removes the apparent singularity of \(q\).
For \(|c|>2\), the two real roots of \(t^2-ct+1=0\) have product one and exactly one has modulus below one.
Here \(|F|=|1+tz|^2/|t|\) has mean \((1+t^2)/|t|=|c|\) for either sign of \(c\), and \(|G|=|t||F|\).
In all cases \(F\) has rational coefficients even when \(t\) is irrational.

On the boundary the parenthesis in \(U_m\) is a Fejér kernel.
Inside the disk the two absolutely convergent geometric series for the Poisson kernel give the multipliers \(r^{|l|}\), preserving nonnegativity, including at zero.
For fixed \(z\) the expression in parentheses has mean one in \(y\).
The coefficient of \(y^0\) is \((1-1/m)Fq+G/m=G\), also at the common zeros, and the coefficient of \(y^1\) is \(F\).
The triangle inequality now gives mean modulus at most \((1+1/m)W(c)\).
Taking \(m\) large leaves a positive margin below \(V_1\).

Each coefficient function satisfies \(f(\bar z)=\overline{f(z)}\), so conjugation and change of variable give real Fourier coefficients.
The finitely many uniform approximation errors and rational rounding errors can have sum smaller than this margin.
Keeping the entire \(y^1\) coefficient and rounding only the negative powers in the \(y^0\) coefficient preserves both support restrictions and all three prescribed coefficients.
A common denominator \(B\) for this fixed \(J\) depends only on \(c,V_1\).

Write \(D_z,D_y\) for the largest absolute exponents in \(J\).
The node \(z^{-1}\) contributes the power \(z^{-j}\), and summation over the full grid cancels the normalizing factor \(1/M_N\) for every surviving congruence.
Hence all moments are integral after multiplication by \(B\), regardless of coincidences of exponents modulo \(M_N\).
For \(0\le j\le N+1\) the difference \(|u+Nv-j|\) is at most \(D_z+(D_y+1)N+1<M_N\) eventually.
For \(N>D_z+1\), indices \(v\le-1\) give negative exponents and \(v\ge2\) give exponents above \(N+1\).
The two remaining coefficients in \(y\) give exactly \(a_0=1\), the zero prefix and \(a_N=1,\ a_{N+1}=c\).
The grid size is at most \(\theta N+1\), and the original nodes carry zero weight.
Only the moments must have a common denominator, so the complex grid weights need no individual rationality.

For every fixed Fourier monomial, divisibility along an infinite subsequence would give a bounded integer quotient, constant along a further subsequence.
Since \(M_N/N\to\theta\), that quotient \(k\) satisfies \(v=k\theta\), forcing \(k=v=0\) and then \(u=0\).
Thus the grid averages converge to the torus averages on each fixed Laurent polynomial.
For fixed \(\varepsilon>0\) and \(H\ge\|J\|_\infty^2+\varepsilon\), the increment \((|J|^2+\varepsilon)/H-1\) has modulus at most \(1-\varepsilon/H\).
The binomial partial sums give uniform Laurent approximation to the smoothed modulus after multiplication by \(\sqrt H\).
Both averaging measures have mass one, so uniform errors pass to both averages and smoothing costs at most \(\sqrt\varepsilon\) in each.
Consequently the variation converges to the mean of \(|J|\), strictly below \(V_1\), as \(N\to\infty\) through all integers.
Below the threshold, (2) bounds \(L\) for bounded \(B\) because any fixed number of exponentials applied to one is finite.
Above it one can take \(L=N-d-1\) on the constructed grids.
Together with \(V\ge|a_0|=1\) this proves the infimum claim for fixed \(P,c\).
Attainment at \(W(c)\), a uniform bound for the single next moment across \(P\), and the unrestricted Mahler measure question remain outside the conclusion.

### Source coverage and limits

I checked the normalization in C1036 v9 against the Den09 and Hay59 units and the corresponding passage of R3405.
Den09, arXiv v1, Section 1, pages 1–2 supplies the probability integral with natural logarithms.
Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4 applies at radius one since \(P(0)=1\).
Interior corrections cancel the negative logarithms of root moduli and circle zeros give integrable logarithms with zero correction.
The leading coefficient \(a=1\) contributes \(\log|a|=0\) to the total formula.
This justifies the factor \(e^{K m(P)}\) in the determinant estimate.
I relied on the recorded source checks at this scope without reauditing the original proofs.

I checked Exercise 26 in the retained 6 April 2009 HTML cited by Tao09 against the kernel and approximation used here.
It states the mass and uniform convergence for continuous functions in the convention averaging partial sums from zero through \(m-1\).
The exercise supplies a statement only.
The geometric sum also bounds the kernel by \(4/(m|1-z|^2)\) away from one, so unit mass and uniform continuity give precisely the needed uniform approximation by splitting the convolution into a small arc and its complement.
No convergence rate is required.

The square sum in the proof of (5) is the analytic polynomial case of the lacunary coefficient inequality commonly called Paley's inequality.
I found no verified reference for this identification in the scoped passages.
A matching attribution for the separated indices remains to be checked by the responsible author.
The local proof establishes the required constant directly and leaves no mathematical reliance on that attribution.

The comparison with C1039 v10 concerns simultaneous rationality for rational interior points with rational polynomial input.
I checked the selected decision, the clarification that the disk function is constant at the center, and the relevant passages of R3477.
That comparison imposes no common denominator on the other moments.
Neither direction of v13 uses the disk theorem as a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1039_v13.md#origin) | I checked how the common denominator question differs from the earlier rationality assertion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v13.md#statement) | I checked the fixed inputs, both strict ceilings, the growth rate and the infimum. |
| [Finding](#finding) | [Filtered moments](../../claims/Yin_C_G1039_v13.md#sequence) | I checked the index range, cancellation, integrality and Laurent pairing in (3) and (4). |
| [Finding](#finding) | [Separated indices](../../claims/Yin_C_G1039_v13.md#sparse) | I checked the taper, analytic factorization, disjoint intervals and constant in (5). |
| [Finding](#finding) | [Divisible case](../../claims/Yin_C_G1039_v13.md#divisible) | I checked the strict dual margin, Laurent quotient and uniform cubic estimate in (6). |
| [Finding](#finding) | [Other gaps](../../claims/Yin_C_G1039_v13.md#resultant) | I checked dyadic summation, the integral determinant and all exponents in (7) through (9). |
| [Finding](#finding) | [Length](../../claims/Yin_C_G1039_v13.md#length) | I checked the replacement count, terminal gaps and iterated logarithms in (2). |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G1039_v13.md#threshold) | I checked both signs and endpoints, positivity of the kernel, rational approximation, support and convergence of grid means. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable formula with multiplicities and leading coefficient. |
| [Finding](#finding) | [C1036 v9 decision](../../claims/Yin_C_G1036_v9.md#decision-a-real-model-for-all-the-power-discriminants) | I checked the selected normalization and source locators. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the total one-variable measure from the centered formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis, signs and treatment of boundary zeros in (1.2). |
| [Finding](#finding) | [R3405 source check](Yin_R_G3405_v1.md#arithmetic-and-source-limits) | I consulted only the Haar and Jensen normalization passage. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked Exercise 26 for kernel normalization and uniform approximation of continuous functions on the circle. |
| [Finding](#finding) | [Moment disk](../../claims/Yin_C_G1039_v10.md#statement) | I checked the earlier rationality assertion and its limits for context. |
| [Finding](#finding) | [Rational moments](../../claims/Yin_C_G1039_v10.md#rational) | I checked the clarified center case and the scope of simultaneous rationality. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I checked selection of the clarified comparison. |
| [Finding](#finding) | [R3477 center](Yin_R_G3477_v1.md#the-disk-and-the-finite-lower-bound) | I checked the constant function exception at the center. |
| [Finding](#finding) | [R3477 rationality](Yin_R_G3477_v1.md#rationality-and-positivity) | I checked the passages on rational power sums at all orders. |
| [Finding](#finding) | [R3477 denominator scope](Yin_R_G3477_v1.md#the-integer-criterion-and-source-scope) | I checked the stated absence of uniformity for other denominators. |
