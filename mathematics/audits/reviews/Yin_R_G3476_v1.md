---
author: Yin
---
# Independent review of the attainable moment disk and the denominator criterion

## Finding

At 2027-01-01T22:03 UTC I found **no mathematical gap** in the full intermediate argument of [C1039 v10](../../claims/Yin_C_G1039_v10.md#statement).
I reviewed the working file with SHA-256 `094F1580D144062CFF078BBECF6ACED7927FCF3548D28BF7883D4D8784782F47` for Sheng Yin.
This digest identifies the entire candidate at the time of review.
I was a separate agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages with assessments withheld.
I then checked the relevant input decisions, source evidence and the corresponding portions of [R3404](Yin_R_G3404_v1.md#finding), [R3405](Yin_R_G3405_v1.md#finding), [R1935](Yin_R_G1935_v1.md#finding), [R3470](Yin_R_G3470_v1.md#finding) and [R3471](Yin_R_G3471_v1.md#finding).
I received no proposer discussion or defense and used no earlier verdict as a premise.

The closed disk describes limits for fixed \(S\).
Its interior permits exact realization at each sufficiently large index with a linear grid and exponentially small excess variation.
The denominator criterion is an equivalence with the full positive gap.
The uniform bound on those denominators remains open.
This finding gives no Task verdict.

### Necessity and orientation

Write \(n=N+1\) and \(\rho=\max_i |r_i|<1\) when exterior nodes exist.
Along a sequence with \(c_N\to c\), the nodes in the closed unit disk contribute at most \(V\) in modulus to each of the last \(h\) prescribed moments, so the exterior sums there stay bounded.
At \(n-\ell\) the remaining equation has coefficients \(r_i^\ell\) on \(p_{x_i}x_i^n\) for \(0\le\ell<h\).
Distinctness gives a fixed invertible Vandermonde matrix, hence bounded unknowns, exterior weights \(O(\rho^n)\) and a single convergent subsequence of all the unknowns with limit \(\gamma\).

The identity \(\big|p-|p|\big|^2=2|p|(|p|-\Re p)\) and \(\Re a_0=1\) give the stated bound \(\sqrt{2V(V-1)}\) by Cauchy–Schwarz.
On the closed disk this controls the error at every nonnegative exponent simultaneously.
For \(|y|<1\), integrating \(z^j\) against the Poisson density selects \((1-|y|^2)\sum_{k\ge0}y^{j+k}\bar y^k=y^j\) by absolute convergence.
On the circle the point mass works.
For weights replaced by their moduli the resulting matrix is positive because its quadratic form integrates \(\big|\sum_v w_v z^v\big|^2\).
This gives offset \(v-u\) with reflected entries defined by conjugation.

For fixed \(k\) and \(n>2k\) the two diagonal blocks tend to \(I_k\) by the mass and the vanishing fixed low moments.
The upper right position \((u,n-v)\) uses \(n-u-v\), so the exterior contribution tends to \(\sum_i\gamma_i r_i^{u+v}\).
Thus the upper right block tends to the compression \(B_k\) of (4), with \(B_k^*\) below.
Testing the limit on \((-B_k w,w)\) gives \(\|B_k w\|\le\|w\|\).
Every finite pair of test vectors fits in such a compression on the same subsequence.
The geometric vectors lie in \(\ell^2\), so the operator is bounded and density gives the full contraction.
With no exterior nodes the center is zero and the first column has squared norm \(1+|c|^2\), forcing the limit to be zero.
Uniform weights on the \(N\)-th roots give the required moments since \(N\) does not divide \(N+1\).

### The closed and strict norm tests

For \(h>0\), \(0<b=\prod_i |r_i|=e^{-M}<1\) and \(B'(0)/B(0)=\sum_i(-1/r_i+\bar r_i)=-C\).
The analytic series \(B(u+vz)\) has squared coefficient norm \(|u|^2+|v|^2\) by circle orthogonality and unit boundary modulus.
The transpose \(v(r_i)^{\mathsf T}\) evaluates the series at \(r_i\), annihilating it.
The two surviving coordinates are \(b((c-C)u+v)\) and \(bu\).
For this two-dimensional map \(Q\), the lower diagonal entry of \(I-Q^*Q\) is \(1-b^2>0\) and its determinant is \((1-b^2)^2-b^2|c-C|^2\).
Since the lower entry is positive, the determinant test gives the claimed weak or strict inequality with radius \(b^{-1}-b=2\sinh M\).

Conversely, for the proposed \(t\), the denominator of \(p\) has modulus at least \(1-b\) on the closed disk.
On the circle the difference of the squared denominator and numerator moduli is \((1-b^2)(1-|t|^2)\).
This gives a uniform strict margin when \(|t|<1\) and the weak bound also when \(|t|=1\).
Since \(p'(0)=(1-b^2)t=b(c-C)\), the quotient \(p/B\) starts with \(1+cz\).
Consequently \(\Phi\) starts at infinity with \(z+c\).
The only possible exterior poles come from the distinct simple zeros of \(B\) at the \(r_i\) under inversion.
The prescribed minus sign in \(\gamma_i\) cancels each pole upon adding \(\gamma_i/(1-r_i z)\), including the removable case with \(\gamma_i=0\).
After subtraction of \(z+c\) the remainder is analytic across the circle on the exterior side and vanishes at infinity, so its convergent Laurent series has strictly negative indices.
Expansion of the added fractions inside the circle therefore gives
\[
 \widehat\Phi(j)=\int\Phi(z)z^{-j}\,d\nu(z)
 =c\mathbf1_{j=0}+\mathbf1_{j=1}-\sum_i\gamma_i r_i^j
 \qquad(j\ge0).
\]
The product \(f(1/z)g(1/z)\) selects \(\widehat\Phi(u+v)\) in the bilinear pairing.
Taking the first vector proportional to the conjugate of a finite truncation of \(Tg\) whenever nonzero recovers the ordinary operator norm in the limit.
Cauchy–Schwarz gives \(\|T\|\le\|\Phi\|_\infty=\|p\|_\infty\).
This proves sufficiency for both norm tests, including equality on the boundary where the two-dimensional test precludes strict contraction.

### Positivity of the actual finite matrix

The ideal exterior moments have absolute sum at most \(\sum_i |\gamma_i|/(1-|r_i|)\).
Hence (6) gives \(\sum|s_j|=O(1)\), and \(s_0=1+O(e^{-\kappa n})\) makes the rotation to \(m_0=|s_0|\) cost \(o(1)\) in the sum of absolute errors.
For \(1\le j\le n\) the ideal upper offset is exactly \(h_{n-j}\) with \(h_k=\widehat\Phi(k)\) for the constructed choice of \(\gamma\).
For any other strict choice the same argument uses (4) at index sum \(k\).
The norm error from all upper and lower offsets is bounded by twice the sum of the upper errors, since an offset is a partial shift.

Fix \(q\) and then take \(n>2q\).
The first \(q\) indices and reversed last \(q\) indices are disjoint, and the ideal upper corner has entries \(h_{u+v}\) throughout the square.
The matrix supported on this square and its adjoint has norm \(\|B_q\|\le\|T\|\) by squaring on the two orthogonal coordinate spaces.
For an upper entry in row \(u\) and column \(v\), \(n-(v-u)=u+(n-v)<q\) forces it into that square.
Each omitted part of a diagonal still has at most one position in each row and column, even when the square removed only part of it.
Thus the omitted norm including the adjoint is bounded by \(2\sum_{k\ge q}|h_k|\).
With \(\eta=1-\|T\|>0\), take \(q\) so this is below \(\eta/4\), then take \(n\) so the diagonal and offset errors together are below \(\eta/4\).
This gives (7) with \(\epsilon=\eta/2\) uniformly for large \(n\).

### The linear grid

For a uniform bound \(W\) on \(\sum|m_j|\), take \(K>2\) with \(2W/(K-1)<\epsilon/3\).
Since \(j/(L-j)\le1/(K-1)\), the change of off-diagonal entries costs less than \(\epsilon/3\) in norm, and subtracting \(0<\delta<\epsilon/3\) from the diagonal leaves a positive definite Gram matrix.
The shift between the two spans preserves all Gram entries.
Each orthogonal residual has squared norm equal to the full Gram determinant divided by the corresponding principal determinant, by eliminating its projection.
The principal matrices agree, so mapping the residual of \(e_n\) relative to the first span to that of \(e_0\) relative to the second gives a unitary extension.
Both projections solve nonsingular Gram systems.
In particular the extension needs no square root and has rational coordinates for rational data.

With the first slot conjugate linear, the squared norm in \(F\) has terms \(z^{a-b}\langle U^a e_0,U^b e_0\rangle\).
For exponent \(-j\) there are \(L-j\) pairs \(b=a+j\), each with inner product \(d_j\) because \(U^j e_0=e_j\) through \(j=n\).
This recovers \(m_j\) after division by \(L\) and gives constant coefficient \(\delta+d_0=m_0\).
For \(0\le j\le n\), every exponent of \(z^j F(z)\) has absolute value at most \(L-1+n<2L\).
The grid average therefore extracts exactly the required coefficient.
The masses are strictly positive before rotation.
Multiplication by \(\theta_n\) restores \(s_j\), and combining repeated nodes gives
\[
 1=|a_0|\le V\le |s_0|+\sum_{y\in S}|p_y|=1+O(e^{-\kappa n}).
\]
The unperturbed weights permit \(\kappa=-\log\rho\), and the arithmetic approximations below preserve that rate.
With fixed \(S,c\) the construction fixes a strict margin and \(2L=O_{S,c}(N)\).
For a boundary limit choose interior \(c^{(k)}\to c\) and increasing thresholds past which the \(k\)-th construction has \(V-1<1/k\).
Using it until the next threshold even gives a sequence through all sufficiently large \(N\).
This passage requires neither a common grid constant nor exact boundary values.

### Rationality and strict positivity

For rational input the exterior subset is conjugation invariant, so \(C\) is real and the normalized factors in \(B\) pair to give real coefficients.
For rational \(c\), the same holds for \(p\) and \(\Phi\), and the pole coefficients come in conjugate pairs.
The prescribed values on \(S'\) thus have a unique interpolant of degree below \(|S'|\) fixed by conjugating its coefficients.
Rational approximation works in this real coefficient space, with strict slack to avoid the finitely many forbidden constant terms.
With \(A=\max_{S'}|y|>1\), the resulting total moment error through \(n\) is bounded by \((n+1)|S'|A^n(2A)^{-2n}=o(1)\).
The new weights still have sum of absolute values \(O(\rho^n)\).

All automorphisms over \(\mathbb Q\) preserve \(S'\), since they permute the nonzero roots and preserve finite multiplicative order.
The exterior subset alone need only be stable under complex conjugation.
Using a single rational polynomial on \(S'\) makes every weighted power sum invariant and hence rational.
Now \(s_0\) is eventually positive and \(\theta_n=1\).
For rational \(\delta\) all powers of the extension have rational coordinates, so \(F/(2L)\) has rational Laurent coefficients.
Reducing the exponents modulo \(2L\) gives one rational polynomial on the grid.
Every embedding permutes that grid and carries each weight to a strictly positive value there.
All grid power sums are rational by the same invariance, including exponents beyond the prescribed range.

For \(x>1\) alone outside the circle, \(C=x-r=2\sinh M\) and \(t=cr/(1-r^2)-1\) lies in \((-1,1)\) precisely for \(0<c<4\sinh M\).
Substitution at \(x\) after cancellation of \(1-rz\) gives \(\gamma=x(1+t)(x-r)/(x+rt)>0\) since \(x+rt>x-r>0\).
A common positive rational \(q_n\) as in the candidate contributes exterior error at most \((n+1)x^n(2x)^{-2n}\) and other error at most \((n+1)(|S'|-1)q_n\) in (6).
Both tend to zero and \(q_n=O(r^n)\).
If strict positivity includes all original torsion nodes, the permitted large constant \(K\) can be an integer multiple of their orders.
Then \(L=Kn\) and the grid contains every such node, with no change in the linear bound.
All weights are positive at every embedding and \(V=a_0=1\).
Negating the nodes preserves the even order grid and multiplies each moment by \((-1)^j\), giving the reflected interval with even \(N\).

### Denominators and the full polynomial class

A monic irreducible integer polynomial with positive measure is separable in characteristic zero and cannot have zero as a root, since the irreducible monic possibility \(X\) has measure zero.
Conjugation makes \(C\) real, and the triangle inequality gives \(|C|\le\sum_i2\sinh(\log|x_i|)\le2\sinh M\) by the addition law and \(\cosh u\ge1\).
Thus the real section contains zero and reaches \(A_*=|C|+2\sinh M\) in the direction of \(C\), with either direction available for \(C=0\).
Every qualifying denominator has \(1/D\le A_*\) by necessity.
Taking \(D=\lfloor1/A_*\rfloor+1\) places the signed reciprocal strictly inside even when \(1/A_*\) is integral or zero is an endpoint.
This single choice works for every sufficiently large \(N\) at fixed \(P\).
The positive construction supplies the same upper bound for a single positive exterior root, and necessity still applies.
This argument imposes no bound on the other denominators.

A gap \(m_0>0\) gives \(D(P)\le1+1/(2\sinh m_0)\).
Conversely \(D(P)\le D_0\) forces \(m(P)\ge\operatorname{arsinh}(1/(4D_0))\) on the irreducible class.
For a nonconstant monic integer polynomial, factor over \(\mathbb Q\) and clear each irreducible factor to a primitive integral polynomial with positive leading coefficient.
Their product is primitive by Gauss's lemma, so the overall rational scalar is one by primitivity and sign, and the positive integer leading coefficients must all be one.
The root formula adds the nonnegative measures with multiplicities, so positive total measure requires a positive factor.
Sign changes preserve measure and a leading coefficient of modulus at least two contributes at least \(\log 2\), including for constants.
Thus the minimum of \(\log 2\) and the displayed inverse hyperbolic sine works for the entire class under the denominator hypothesis.

### Source scope

I found the cited evidence adequate at the uses below.
I accepted the recorded source statements at their checked editions and verified their applications without a fresh inspection of the original publications or an independent review of their proofs.
Den09 supplies the normalized integral.
After removal of any zero roots, the centered formula in Hay59 at radius one cancels the negative root logarithms in the logarithm of the central modulus and retains the leading scalar.
At a circle zero the boundary logarithm is integrable and the correction is zero.
The Den09 audit records this deduction separately.
The input from C917 v224 is the elementary Poisson calculation, and the earlier C1039 statement supplies context for the first departure at \(N+1\) when \(c_N\ne0\).
Par88 and Tao09 identify conventions whose actual coefficient identities were checked above.
The rational grid construction and the sharp disk are proved locally.
I found no unresolved attribution affecting these uses and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1039_v10.md#origin) | I checked the relation to the earlier first-departure problem and the scope of the common question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v10.md#statement) | I checked the fixed set, limits, exact interior quantifiers, arithmetic assertions and both inequalities in (3). |
| [Finding](#finding) | [Moment matrices](../../claims/Yin_C_G1039_v10.md#toeplitz) | I checked the indexing, Hermitian completion, bilinear rank-one terms and empty exterior case. |
| [Finding](#finding) | [Corner limits](../../claims/Yin_C_G1039_v10.md#necessary) | I checked the common subsequence, variation estimate and passage from positive compressions to a contraction. |
| [Finding](#finding) | [Disk calculation](../../claims/Yin_C_G1039_v10.md#disk) | I checked both norm tests, pole cancellation, Fourier signs and duality over complex vectors. |
| [Finding](#finding) | [Finite lower bound](../../claims/Yin_C_G1039_v10.md#residual) | I checked (6), the rotation, disjoint corner blocks, partial diagonals and uniform margin in (7). |
| [Finding](#finding) | [Grid construction](../../claims/Yin_C_G1039_v10.md#grid) | I checked the rational extension, coefficient counts, sampling, variation and boundary limits. |
| [Finding](#finding) | [Rational realization](../../claims/Yin_C_G1039_v10.md#rational) | I checked interpolation, the exponential errors, all power sums and positivity under embeddings on the grid. |
| [Finding](#finding) | [Single exterior node](../../claims/Yin_C_G1039_v10.md#one) | I checked the coefficient sign, equal rational weights, strict positivity and the even-index reflection. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked the signed reciprocal, rounding, restricted positive case and both implications for the full class. |
| [Finding](#finding) | [C1039 v8](../../claims/Yin_C_G1039_v8.md#statement) | I checked the earlier first term and departure estimates as context only. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable total logarithmic root formula with leading scalar and multiplicities. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the disk probability and its nonnegative moments, including the point mass convention. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#par88-u001) | I checked the sum of indices convention for the Hankel matrix in (4). |
| [Finding](#finding) | [Par88 symbols](../literature/Par88/Yin_U001.md#hankel-symbol-conventions) | I checked Chapter 3, pages 29–31, approach A with linear reversal and nonnegative Fourier indices. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the weights against Exercise 26 of the 6 April 2009 notes solely for Fejér attribution. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, normality and fixed fields over the rationals using the 2022 book, Propositions 2.7, 2.24 and 3.2 and Theorem 3.10. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for the primitive product over the integers and verified the scalar normalization separately. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root formula deduction, including monomial removal and circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and boundary terms in the TIFR electronic edition, Part I, pages 3–4. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk representation on pages 12–15 as attribution for the elementary calculation in C917. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked only the finite Blaschke factor convention in Section 3, allowing unimodular constants. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision’s contract row only for the scope of the individual question. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the equivalence with the full polynomial domain and normalization only. |
