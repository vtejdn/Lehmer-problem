---
author: Yin
---

# The disk of consecutive moments and the bounded denominator criterion

## Finding

At 2027-01-01T22:01 UTC I found no mathematical gap in the statement or complete argument of [C1039 v10](../../claims/Yin_C_G1039_v10.md#statement).
The disk describes exactly the limiting observations for fixed support with the permitted additions.
The arithmetic construction gives the claimed simultaneous rationality and the two bounds in (3).
The equivalence leaves the uniform bound on the denominators open.
This finding concerns the intermediate proof alone.

I reviewed the working file `mathematics/claims/Yin_C_G1039_v10.md` with whole-file SHA-256 `094F1580D144062CFF078BBECF6ACED7927FCF3548D28BF7883D4D8784782F47`.
I was the isolated Codex reviewer for Sheng Yin and had no role in developing the proof.
I received the fixed candidate, the scope of the common question and the requested checks.
I formed my initial findings from the mathematical text and the cited mathematical passages with assessment histories withheld.
Only then did I check the relevant input decisions, source evidence and earlier reviews at the interfaces identified below.
I used no development dialogue, author defense or prior verdict on this candidate.

### Necessity for complex support

With \(n=N+1\), the last \(h\) moments give the matrix \((r_i^k)_{0\le k<h,\,1\le i\le h}\) on \(p_{x_i}x_i^n\).
The remaining contribution at each of these indices is bounded by \(V\), even for a varying grid.
Distinctness and fixed support give a fixed inverse, hence bounded scaled weights and a single convergent subsequence usable for every compression size.
Each exterior weight is \(O(|x_i|^{-n})\).

The identity \(\big|p-|p|\big|^2=2|p|(|p|-\Re p)\) and \(\sum p_y=1\) give the stated \(\sqrt{2V(V-1)}\) bound.
On the closed disk this controls every nonnegative moment error at once.
For \(|y|<1\), multiplying the two absolutely convergent geometric expansions in the Poisson density gives moment \(y^j\) for \(j\ge0\), including mass one.
On the circle a point mass gives the same formula.
The resulting Gram matrix uses conjugate entries below the diagonal, so complex weights require no identification with their negative moments.

The two diagonal blocks tend to identities since fixed positive offsets eventually lie in the zero prefix and the exterior weights decay.
Reversing the second block gives the offset \(n-u-v\), hence the upper right block \(T_k\) is the leading compression of (4) in the limit.
Testing the limiting positive matrix on \((-T_k w,w)\) gives \(\|T_k w\|\le\|w\|\).
These bounds control all finite vector pairings and extend to the stated operator since each geometric vector lies in \(\ell^2\).
For \(h=0\) the first column has squared norm \(1+|c|^2\), and the uniform grid of order \(N\ge2\) realizes the sole possibility \(c=0\).

### The disk and the finite lower bound

The logarithmic derivative of each factor at zero is \(-1/r_i+\bar r_i\), giving \(B'(0)=-bC\) even for unrelated complex arguments.
The transpose in (4) evaluates at \(r_i\), so the vectors of \(B(z)(u+vz)\) annihilate every corresponding functional.
Boundary integration preserves their two-dimensional norm.
For \(h>0\) the lower diagonal entry \(1-b^2\) of the contraction test is positive, and its determinant is \((1-b^2)^2-b^2|c-C|^2\).
Thus the required radius is \(b^{-1}-b=2\sinh M\), with strict inequality for a strict contraction.

Conversely \(p'(0)=t(1-b^2)\), so \(p(w)/B(w)=1+cw+O(w^2)\).
This gives exactly \(z+c\) as the polynomial part at infinity.
The possible pole from \(p(1/z)\) lies at \(-bt\) inside the circle, and each exterior pole from \(1/B(1/z)\) is at most simple.
The minus sign in the definition of \(\gamma_i\) cancels the principal part upon adding \(\gamma_i/(1-r_i z)\), including zero residue for a removable pole.
The remainder vanishes at infinity and has a convergent expansion in strictly negative powers on the circle.
Expanding the subtracted fractions there gives the coefficients \(c\mathbf1_{j=0}+\mathbf1_{j=1}-\sum_i\gamma_i r_i^j\).
The bilinear integral recovers the operator norm bound because complex unit vectors in the first slot include the conjugate of any unit vector.
The boundary modulus calculation yields a uniform strict bound when \(|t|<1\).
The description of \(p\) as degree one in the rationality section admits the harmless exception \(t=0\), where \(p=b\) is constant and all the formulas still hold.

Under (6) the phase correction changes the list by at most \(|1-\theta_n|\sum_j|s_j|=o(1)\).
The norm error from the two sets of shifted diagonals is bounded by twice the sum of the offset errors.
The ideal corner matrix has norm at most \(\|T\|\) because its square has diagonal blocks \(T_kT_k^*\) and \(T_k^*T_k\).
Every omitted entry has index sum at least \(k\) in the reversed coordinates.
Each partially retained diagonal is a restriction of a shift and has norm at most one before multiplication by its coefficient.
Fixing \(k\) with \(2\sum_{j\ge k}|h_j|<(1-\|T\|)/2\) before taking \(n\) large proves (7) uniformly in \(n\).

### The grid and the limit

The diagonal subtraction costs \(\delta\) and inflating the other coefficients costs at most \(2\sum_{j=1}^n|m_j|/(K-1)\) in norm.
A fixed sufficiently large \(K\) therefore gives a positive definite Gram matrix.
The shift identifies two spans of codimension one isometrically.
The two complementary projection errors have equal positive squared lengths by the Gram determinant ratios, since the two smaller determinants agree.
Mapping one error to the other extends the shift to a unitary without extracting a square root.
Projection coefficients solve invertible Gram systems, so real rational data give a rational matrix in this basis, including all its powers.

For \(1\le j\le n\), unitarity identifies each of the \(L-j\) terms at exponent \(-j\) with \(\langle e_0,U^j e_0\rangle=d_j\).
The constant term is \(\delta+d_0=m_0\).
The sum of a Laurent exponent and a moment index has absolute value at most \(L-1+n<2L\), so only exponent \(-j\) survives averaging at moment \(j\).
The positive grid masses sum to \(m_0\) before rotation.
After rotation and combination, the total mass gives the lower bound one and the triangle inequality gives the upper bound \(|s_0|+\sum_{y\in S}|p_y|\).
The unperturbed decay rate can be taken from \(\min_i\log|x_i|>0\), independently of the interior point.

For an interior sequence approaching a boundary point, choose increasing thresholds so that the \(k\)-th construction works with \(V-1\le1/k\) for every \(N\) beyond its threshold.
Using it until the next threshold even permits a prescribed diverging sequence of indices.
This step requires neither a uniform grid constant across the sequence of interior points nor exact attainment at the boundary.

### Rationality and positivity

For a rational input, complex conjugation preserves the exterior set and pairs the factors of \(B\).
Thus \(C,t\) are real for real \(c\), and the residues and prescribed values on \(S'\) respect conjugation.
Uniqueness of interpolation gives real coefficients, which can be approximated simultaneously by rationals at this finite set with the required strict error and with all values nonzero.
The summed moment error is bounded by \((n+1)|S'|A^n(2A)^{-2n}\), which tends to zero, and the total size of the weights still decays exponentially.

Every automorphism of the splitting field permutes the nontorsion set, including its nonexpanding members.
Evaluation of one rational polynomial therefore makes every original power sum rational, with the same weights for all powers at each \(N\).
This gives \(s_0>0\) eventually and removes the rotation.
With rational \(\delta\), all Laurent coefficients of \(F\) are rational by the unitary construction.
Reducing the exponents of \(F/(2L)\) modulo \(2L\) gives one rational polynomial for the grid weights.
Every embedding permutes the grid and takes each weight to a strictly positive value there.
The full grid sums are rational for every power by this permutation or by the finite power average, including powers beyond the interpolation range.

The allowance of complex nontorsion weights matters even for rational input.
As a check, take \(S=\{2i,-2i\}\), \(c=1\) and odd \(N\), so \(C=0\), \(2\sinh M=15/4\) and \(n\) is even.
If both exterior weights were real, rationality of all moments would force them equal by comparing the list with its conjugate on the enlarged conjugation-invariant support and using Vandermonde uniqueness.
Along any such subsequence with \(V\to1\), the limiting scaled weights would then be equal, giving \(T_{01}=1\).
Contractivity forces \(T_{11}=(\gamma_1+\gamma_2)/4=0\) and hence \(T_{00}=1\), contradicting the first column bound.

For \(x>1\) the real diameter has endpoints \(0\) and \(4\sinh M\).
Substitution at \(x\) gives \(x(1+t)(x-r)/(x+rt)>0\) throughout the open interval.
One positive rational approximation \(q_n\) works on all nontorsion nodes because every other such node has modulus at most one and contributes at most \((n+1)q_n\) to the summed error.
The error at \(x\) is at most \((n+1)x^n(2x)^{-2n}\).
The grid multiplier \(K\) may be a sufficiently large integer multiple of all original torsion orders, so even those nodes can be included with strictly positive mass.
All embeddings preserve positivity and the variation equals the mass one.
Negation permutes the even-order grid and multiplies moment \(j\) by \((-1)^j\), giving the negative exterior case for even \(N\) and \(-4\sinh M<c<0\).

### The integer criterion and source scope

For a monic irreducible integer polynomial of positive measure, separability gives distinct roots and a zero root would force the excluded polynomial \(X\).
The exterior terms have moduli \(2\sinh(\log|x_i|)\), and the addition formula with \(\cosh u\ge1\) gives \(|C|\le2\sinh M\).
The center is real, so every positive distance strictly below \(A_*=|C|+2\sinh M\) lies inside the disk in the direction of the center, with either sign available at zero center.
Necessity bounds any admissible \(1/D\) by \(A_*\).
Taking \(D=\lfloor1/A_*\rfloor+1\) gives a strict interior point, hence one fixed sign, all sufficiently large \(N\) and a single linear grid bound for this input.
This proves existence and the integer bounds even when \(1/A_*\) is integral.
The positive construction supplies the same upper bound for the single positive exterior root, and necessity still applies.

A common lower bound \(m_0>0\) gives \(D(P)\le1+1/(2\sinh m_0)\).
A common upper bound \(D_0\) gives \(m(P)\ge\operatorname{arsinh}(1/(4D_0))\).
For leading coefficient of absolute value at least two the full measure is at least \(\log 2\), including for constants.
After a sign change when needed, a polynomial with unit leading coefficient is monic.
Clearing denominators in its rational factorization and using the product of primitive factors leaves a rational scalar of absolute value one by primitivity, so positive leading coefficients of the integral factors must all be one.
Additivity with multiplicity passes the bound from any positive factor to the product.
The reduction imposes no uniformity on other moment denominators, the grid constants or the starting indices.

I found the local source evidence sufficient for these uses.
I accepted the recorded Haar convention, centered Jensen formula, splitting field facts and primitive product property at the cited passages.
Removing powers of \(X\) before Jensen leaves the integral unchanged, and the interior corrections cancel precisely the negative root logarithms in the constant term.
The Hay59 inspection covers the integrable circle zeros and clarifies the electronic display.
The Hankel and Fejér references identify conventions, and the coefficient and norm calculations are local.
I checked the cited interfaces against the local records without reopening the external originals or reauditing the source proofs.
The earlier input reviews served only to check their recorded scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 v10 context](../../claims/Yin_C_G1039_v10.md#origin) | I checked which features of the earlier two observations motivate the consecutive indices. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v10.md#statement) | I checked the fixed support, limiting disk, exact interior quantifiers, arithmetic assertions and denominator bounds. |
| [Finding](#finding) | [Moment matrices](../../claims/Yin_C_G1039_v10.md#toeplitz) | I checked the Hermitian extension, the unconjugated rank terms and the empty exterior case. |
| [Finding](#finding) | [Two corners](../../claims/Yin_C_G1039_v10.md#necessary) | I checked the Vandermonde bound, variation estimate and passage from positive compressions to a contraction. |
| [Finding](#finding) | [Norm calculation](../../claims/Yin_C_G1039_v10.md#disk) | I checked the complex derivative, determinant, pole cancellation, Fourier signs and both norm thresholds. |
| [Finding](#finding) | [Finite lower bound](../../claims/Yin_C_G1039_v10.md#residual) | I checked the errors in (6), the phase correction and the uniform tail estimate proving (7). |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G1039_v10.md#grid) | I checked the unitary extension, coefficient recovery, variation, linear grid size and passage to the boundary. |
| [Finding](#finding) | [Rational moments](../../claims/Yin_C_G1039_v10.md#rational) | I checked the interpolation error, field invariance, simultaneous rationality and positivity of all grid conjugates. |
| [Finding](#finding) | [Single exterior node](../../claims/Yin_C_G1039_v10.md#one) | I checked the sharp diameter, the common rational weight and the parity restriction after negation. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked both integer inequalities, uniformity in the polynomial and the reduction to the full class. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable formula with natural logarithms, leading scalar and multiplicities. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the geometric expansions and boundary point mass giving the Poisson moments of closed disk nodes. |
| [Finding](#finding) | [C1039 v8](../../claims/Yin_C_G1039_v8.md#statement) | I compared the definitions of the first observation and first departure and their common ceiling in (2) as context only. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#par88-u001) | I checked the cited unit for the Hankel convention in the 2007 reissue of the 1988 book. |
| [Finding](#finding) | [Par88 matrix convention](../literature/Par88/Yin_U001.md#hankel-symbol-conventions) | I checked Chapter 3, pages 29–31, for index sums and the nonnegative Fourier coefficients of Approach A. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the attribution of the triangular coefficients to Exercise 26 of the 6 April 2009 notes. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the 2022 book, Propositions 2.7, 2.24 and 3.2 and Theorem 3.10, for separability and the fixed field over the rationals. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for content multiplicativity over the integers and its monic specialization. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 convention in Section 1, pages 1–2, for normalized Haar probability and the logarithm. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for zero, interior, boundary and exterior roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) in the TIFR electronic edition, Part I, pages 3–4, including boundary zeros. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the attribution for the disk kernel and harmonic reproduction on pages 12–15 against the direct moment computation. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I compared the finite Blaschke factor convention linked in the kernel passage with the simple factors in (5). |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure and unrestricted integer inputs solely to check the scope of the equivalence. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the recorded coverage of the C1036 v9 normalization and Jensen deduction. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the recorded coverage of the root formula and the boundary convention. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | I checked the recorded coverage of the Poisson averaging identity in C917 v224. |
