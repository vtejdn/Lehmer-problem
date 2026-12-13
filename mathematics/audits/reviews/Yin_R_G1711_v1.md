---
author: Yin
---

# Independent review of Gaussian pressure and first-coordinate parity

<a id="finding"></a>
## Whole-proof finding

**The fixed argument supports (1)–(17), including (1a), (4a) and (11a), with the stated hypotheses, strict numerical margins and order of limits.**
I found no mathematical gap or unresolved source premise at this scope.
This finding supports adoption of the result in [C345 v924](../../claims/Yin_C_G0345_v924.md#statement).
It makes no assessment or adoption decision.

At 2026-12-13T09:56 UTC I completed this initial independent review as a separate reviewing agent for Sheng Yin.
I checked lines 1–451 of the 2026-12-13 candidate, SHA-256 `D32B81C134348ED7110302793DE6DFD783EAA950C14FE0C8DEA4FB466137E8DD`.
I had no part in proof development and received the fixed input and review instructions without proposer discussion, defense or a prior verdict on it.
I checked the mathematical premises and formed my findings before consulting the selected reviews of the dependencies.
The body of [v917](../../claims/Yin_C_G0345_v917.md#decision-loss-from-half-integral-coefficient) through line 312 matches the hash in [R1583](Yin_R_G1583_v1.md#finding), whose independent coverage includes the interfaces below.
[C209 v1](../../claims/Yin_C_G0209_v1.md#decision-complete-retained-proof-adoption) selects [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding), a self-review.
I independently checked the finite Gram and discriminant arguments used here.
Neither prior verdict supplies an inference about v924.

### Fixed symbols and the square

For nonzero symmetric integral \(G\ge0\) on the circle, the integral of \(G|x|^2\) is strictly positive for every nonzero coefficient vector, since the two zero sets are finite.
After clearing the Laurent power, conjugation preserves the exterior roots and the half multiplicities of circle roots, which have even order by nonnegativity.
These choices give the real \(F_G\) with constant one, including \(F_G=1\) for constants.
Each factor satisfies \(\int\log|1-\beta z|\,d\nu=0\) for \(|\beta|\le1\).
Thus the scalar is \(M_G=e^{m(G)}\ge1\) by the integral leading coefficient.
The energy is \(M_G\) times the squared coefficient norm of the full product.
The triangular truncation and the centered maximum bound \(\Theta_n\) by \(\vartheta^n\).
Averaging over the sign of a second consecutive block contributes a hyperbolic cosine at least one, so the log sums are superadditive.
Whole blocks and a remainder of nonnegative log mass give \(0\le p(G)=\sup_n n^{-1}\log\Theta_n(G)\le\log\vartheta\).

Both signs of \(q_h\) give end coefficients \(q_h^2=1\) in the reciprocal \(P\), with \(|P|=Q\), \(m(P)=m(Q)\) and \(0\le g\le m\).
In \(P/F^2\) all circle zeros cancel, the remaining poles are exterior and reciprocity excludes zeros in \(|z|<e^{-g}\).
The boundary modulus is \(M\) by continuity.
The Taylor series of the square root with value one at zero agrees with the formal quotient \(V\).
The maximum principle and Parseval at radius \(r<e^{-g}\) give \(1+\sum_{j=1}^k|v_j|^2r^{2j}\le M\).
Taking the radius limit in this finite sum proves the stated \(R_k\) bound, even for \(g=0\).

For [v917 (7)](../../claims/Yin_C_G0345_v917.md#multipliers) one needs only \(G=1,\ A=P\).
In \(N=n+d\) coordinates the shifts of \(P\) and the first \(d\) monomials form a unimodular basis by monic division.
The shifts have Gram determinant \(D_n(Q^2)\).
The complementary projection therefore has covolume \(D_n(Q^2)^{-1/2}\), and each fiber is a translate of the shift lattice.
The centered maximum bounds the fiber sum after removing the squared projection norm.
Pairing with the projected coordinate vectors identifies the dual as the integer points orthogonal to the shifts.
An injective projection on \(d\) coordinate positions contracts lengths, bounding its dual sum by \(\vartheta^d\).
Periodization at parameter one gives
\[
 \vartheta^{n+d}\le\Theta_n(Q^2)\sqrt{D_n(Q^2)}\,\vartheta^d .
\]
The fixed-symbol determinant limit is \(D_n(Q^2)^{1/n}\to e^{2m}\), giving \(p(Q^2)\ge\log\vartheta-m\).
This use allows circle zeros and supplies no uniform rate in \(d\).

### Conditioning and the two ratio directions

In Gaussian periodization the covolume and \(t^{-\dim L/2}\) cancel in the normalized translate, leaving dual weights with parameter \(1/t\).
Pairing signs in the primal sum gives the lower bound \(e^{-\pi t\|u\|^2}\), and the dual cosine gives the upper bound one.
The sum and difference of two lattice points run bijectively through pairs congruent modulo \(2L\), since their half-sum and half-difference then lie in \(L\).
The parallelogram identity gives the factor \(1/2\) in the exponent of \(h_c\).
Setting one shift to zero gives the stated squared norm of the vector of coset sums.
Cauchy–Schwarz followed by the arithmetic-geometric mean inequality yields the average of the two normalized translates.
On the dual this average is the expectation of the product of the cosines.
Rescaling and an invertible linear change preserve the assertion for arbitrary real linear functionals and positive definite precision.

Integration of a bounded cosine over a full period in its multiplier gives the zero indicator for integer \(J\).
The conditioning event has positive mass at the origin.
In length \(n+1\), setting the last integer to zero gives exactly the shorter Toeplitz law and weakly increases both the mean \(1-2\rho\) and the mass at first coordinate zero.
The latter is \(\Theta_{n-1}/\Theta_n\) in length \(n\), since deleting the first row and column leaves the shorter section.
Thus both \(\rho_n\) and \(A_n\) increase weakly.
The means of \(\log A_j\) telescope to \(n^{-1}\log\Theta_n\), forcing \(A_n\uparrow e^{p(G)}\).

For (6), fixing the first integer to \(a\) leaves the first output \(a\) and the tail \(a w_n(H)+L_n(H)\).
On the dual, the last coordinate is integral because the primal contains the last unit vector.
The primal projects onto \(L_{n-1}(H)\) in the first \(n-1\) coordinates, so the zero slice of the dual is exactly \(L_{n-1}(H)^*\times\{0\}\) with its centered Gaussian law.
The conditioned expectation for the shortened shift is at least the original cosine expectation.
Hence \(1\le r_{n+1}\le r_n\le r_1=\vartheta(t)\), including the zero-dimensional convention.
The log means now converge from above to the log of the ratio limit.
Truncation gives (7) for every fixed index, and \(Z_n(M_G,F_G)\ge e^{np(G)}\).

The dual basis is \(B_j(F_G)^{-\mathsf T}\).
Orthogonal coordinate reversal on both sides turns it into \(B_j(1/F_G)\), giving (8) with covolume one.
At \(1/M\le t\le1\), lowering the primal scalar from \(M\) to \(1/t\) increases the truncated sum weakly.
Dividing the two duality identities gives the factor \(\sqrt t\) in (9).
Multiplication by the integral unit series \(B\) changes neither of the dual lattices in that ratio, by integral triangular unimodularity.
No comparison of successive full Toeplitz sums was inferred by dividing pointwise upper bounds.

### The half shift and the pressure loss

At the first failure \(2b_k=[z^k]P-\sum_{i=1}^{k-1}b_i b_{k-i}\) is an odd integer.
Subtracting \(z^k/2\) in the truncation works for either sign of \(b_k\).
Since \(F(0)=1\), this changes the coefficient of degree \(k\) in \(V\) by \(-1/2\) and leaves the earlier coefficients unchanged.
Thus \(L_k(H)=L_k(V)\) while \(w_k(H)=v-e/2\).
The preceding shift has squared norm at most \(R_k\), giving \(r_k\ge\vartheta(t(1+R_k))\) by (6), also for \(k=1\).

For each prefix in \(L_{k-1}(H)\) the last coordinate runs once through \(b+\mathbb Z\).
Adding its half translate gives \(b+\tfrac12\mathbb Z\), of mass \(L_{t/4}(2b)\le\vartheta(t)+L_t(1/2)\).
Summing prefix weights and dividing by \(Z_k\) gives (10) with denominator \(r_k\).
For odd \(a\), the dual phase from \(-ae/2\) is \((-1)^{\langle Y,e\rangle}\) because the last dual coordinate is integral.
Thus the absolute change from the half translate is at most the expectation of \(1-\cos(2\pi\langle Y,av\rangle)\), bounded by \(1-e^{-\pi t a^2R_k}\).
Even \(a\) contribute at most \(\vartheta(4t)\).
Extending the nonnegative errors to all \(a\) gives exactly the last difference in (11).

At \(t=1\) the alternating dual sum is \(2\vartheta(4)-\vartheta\).
Differentiating the inversion identity gives \(2\vartheta'(1)=-\vartheta/2\), with two derivatives justified by uniform Gaussian tails on compact positive intervals.
For \(x=R_k/4<1\), convexity gives \(\vartheta(1+R_k)\ge\vartheta\cdot(1-x)>0\).
The zero-error expression in (11) is \(\vartheta[(1-\rho_*)+\rho_*(1-2\rho_*)]=C_*\).
Relative to the zero-error value the fraction increases by at most \(2(1-\rho_*)x/(1-x)\) and the last difference by at most \(\vartheta x\).
This gives (11a), then (1) by the square bound and continuity of the logarithm.
Bounded \(kg\) suffices as \(M-1\to0\).
The index \(k+1\) is selected separately at each fixed \(Q\), with no uniform bound on \(k\) or \(q_0\).
The loss improves v917 on its common range since \(\Delta(0)<2\beta^2<0.0032\).

### First-coordinate mass and the finite character

For the block decomposition in (12), completing the square leaves \(sa^2\) and the tail translated by \(aH^{-1}b\) in metric \(H\).
Here \(s=D_n/D_{n-1}\ge M_G\ge1\) by minimizing with first coefficient one and retaining the constant coefficient of \(F_Gx\).
The normalizing tail sum is \(\Theta_{n-1}\), which gives the factor \(A_n\) on the left.
The dual has metric \(H^{-1}\), and the phase is unchanged modulo integers by \(Y\mapsto Y+Hz\) because \(b^\top z\) is integral.
The quotient has order \(\det H=D_{n-1}\le D_n\) since \(s\ge1\), and the measure is the pushforward of the dual Gaussian.
Symmetry makes the average real and the primal translate gives \(0<f(a)\le1\).
For \(n=1\) the quotient is trivial, \(s=g_0\) and \(f=1\).

With \(v=e^{-\pi(s-1)}\), the integral multiple sine bound gives \(1-f(a)\le a^2(1-f(1))\).
For \(|a|\ge1\) one has \(1-v^{a^2}\le a^2(1-v)\) and \(v^{a^2}\le v\), hence
\[
 1-u_a\le a^2[(1-v)+v(1-f(1))]=a^2(1-u_1).
\]
At zero both sides vanish.
The two terms at \(\pm1\) give \(D\ge2w(1-u_1)\).
For \(D>0\), including all positive indices from two onwards after pairing signs gives \(E/D\le4w^3/(1-(9/4)w^5)<0.000341<1/2500\).
Indeed the successive ratios are \((1+1/j)^2w^{2j+1}\) and \(w<0.044\).
For \(D=0\) each loss vanishes.
The odd mass is \(\vartheta\rho_*-D+E\), giving the minus sign on \(E\) in \(A_n(\rho_*-\rho_n)=(1-\rho_*)D-E\).
This proves (2) also at infinity, with a strictly positive lower coefficient.
Since an odd integer excludes zero, \(\rho_n\le1-1/A_n\le1-e^{-p(G)}\), as used for (3) and the first line of (4a).

### Section lengths, multiplicities and limits

For \(0<K\preceq T=T_n(G)\), inversion gives \(T^{-1}\preceq K^{-1}\).
In the dual sums each term for \(T^{-1}\) is therefore at least that for \(K^{-1}\).
The primal prefactor ratio is \(\sqrt{\det K/\det T}\).
With the indicated truncation, \(\det K=M_G^n\) and
\[
 A_n^n\ge\Theta_n\ge Z_n(M_G,F_G)\sqrt{M_G^n/D_n}
       \ge e^{np(G)}\sqrt{M_G^n/D_n}.
\]
This proves (13) with \(A_n\le e^{p(G)}\).
For \(Q^2\), the \(+m\) from \(m(Q^2)/2\) cancels the \(-m\) in the square bound, giving (14).
Compressing multiplication by real \(Q\) drops precisely the energy outside the section, so \(T_n(Q)^2\preceq T_n(Q^2)\).
Conjugation by the inverse square root of the larger matrix proves \(D_n(Q)^2\le D_n(Q^2)\).

Along \(m\to0^+\) each root subproduct has modulus at most \(M\le2\) eventually.
The coefficient bound \(2\binom dj\) precludes even a bounded-degree subsequence by integrality and strict positivity of \(m\).
For squarefree \(P\) take \(N=n+d\) in C209.
The power-remainder matrix \([I_d\ B]\) has kernel basis \(\begin{pmatrix}-B\\ I_n\end{pmatrix}\).
The \(n\) shifts of the monic \(P\) give another integral basis by division, with Gram matrix \(T_n(Q^2)\).
The equal determinants of \(I_n+B^\top B\) and \(I_d+BB^\top\) thus identify the orbit determinant with \(D_n(Q^2)\).
Root evaluation multiplies it by the squared Vandermonde modulus \(|\operatorname{disc}P|\ge1\).
Each squared row norm is at most \(N\max(1,|\alpha|)^{2(N-1)}\).
Their product gives (15), with \(2m(N-1)\) and a **subtracted** logarithmic discriminant.
No irreducibility, finite search or fixed-degree convergence is needed here.

Put \(\ell=\log(2d)\).
At \(n=\lceil200d\ell\rceil\), \(\log(n+d)/\ell\to1\), \(d\ell/n\to1/200\) and \(m(n+d-1)/n\to0\).
Thus the upper limit of \(\eta_n=\log D_n(Q^2)/(2n)\) is at most \(1/400\).
By (2) and (14), \(\rho_n(Q^2)\ge1-(1-\rho_*)e^{\eta_n}\), proving (4).
For \(d\ge16\), \(1<\ell\le d/2\) follows at 16 and from \(1/d<1/2\).
The ceiling adds less than one, so \(n+d\le d(200\ell+2)\le d(100d+2)\le(2d)^3\).
Using \(n\ge200d\ell\) and \(m\le0.001\) gives \(\eta_n\le3/400+0.001(1+1/200)=0.008505<0.009\).
For \(u=n/d\) with \(u/\ell\to\infty\), both \((\log d)/u\) and \(\log(1+u)/u\) vanish, giving \(\eta_n\to0\) in this larger squarefree window.

With arbitrary multiplicities the outer factor \(F^2\) has degree \(d\) and \(d\) factors \(1-\beta_jz\) with \(|\beta_j|\le1\).
The coefficient sum in absolute value is at most \(2^d\), bounding the tail operator by summing shifted copies.
For the inverse triangular block the same argument gives the norm bound \(\sum_{j=0}^{n-1}\binom{j+d-1}{d-1}=\binom{n+d-1}d\) by geometric expansion.
Factoring \(B^\top B+E^\top E\) by \(B^\top,B\) leaves the identity plus \((EB^{-1})^\top EB^{-1}\), positive semidefinite of rank at most \(d\) and norm at most \(4^d\binom{n+d-1}{d}^{\,2}\).
This gives (16) with the full scalar \(M^{2n}\), also when \(n<d\).
At \(n=\lceil d^2\ell^2\rceil\), \(\log(n+d)=O(\ell)\), so the log excess is \(O(d^2\ell)=o(n)\).
Adding \(2m\) after division by \(n\) preserves the zero limit.

For either choice with \(\eta_n\to0\), (14) and \(A_n\le\vartheta\) squeeze \(A_n(Q^2)\) to \(\vartheta\).
Equation (13) and the compressed determinant comparison give \(0\le p(Q)-\log A_n(Q)\le \eta_n/2\).
Meanwhile \(p(Q^2)\to\log\vartheta\) at the level of the fixed-symbol pressures.
Consequently the pressure difference tends to zero exactly when \(A_n(Q)\to\vartheta\), equivalent by both sides of (2) to \(\rho_n(Q)\to\rho_*\).
The same comparison gives \(\rho_n(Q^2)\to\rho_*\).
At \(n=\infty\) use the already proved \(A_\infty=e^p\) directly.
This proves (5) without asserting convergence from the fixed factor \(200\).

### Character separation and scope

Since \(u_1=e^{-\pi(s-1)}\gamma_n\le\gamma_n\), the loss \(D\) is at least \(2w(1-\gamma_n)\).
For \(Q^2\), (14) bounds it above by \(\vartheta\cdot(1-e^{-\eta_n})\).
For \(Q\), appending zero preserves a competitor's energy, so successive Schur complements decrease weakly and their product is \(D_n(Q)\).
Hence \(s\le D_n(Q)^{1/n}\le e^{\eta_n}\).
The terms \(0,\pm1\) give \(\gamma_n(Q)\le(e^{p(Q)}-1)e^{\pi s}/2\).
These estimates yield (17) at the squarefree length of (4), with (1) additionally required for the upper bound on the original character.

On families in (1), \(\rho_n(Q)\le\rho_\infty(Q)\) at every length, so even a varying length attaining \(0.07\) on a subsequence would contradict (3).
In the squarefree case the lower limit of the parity difference at the common length exceeds \(0.07724-0.06776=0.00948\).
This is the reason \(0.009\) suffices.
The finite thresholds in (4a) alone give only \(0.071-0.06912=0.00188\).
Likewise the proposed lower bound \(0.85\) on the original character contradicts (17) under the joint assumptions.
No such opposing estimate is proved.
The determinant bounds control the group size and \(s\) but do not evaluate the weighted character.

For reciprocal monic \(A\) with constant one and positive degree, centering \(|A|^2=z^{-\deg A}A^2\) gives \(P=A^2\), so the chosen root is integral throughout.
A late first failure may also leave \(e^{2kg}(M-1)\) uncontrolled.
Thus these tests do not resolve the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).
The comparison with [v922](../../claims/Yin_C_G0345_v922.md#pressure) correctly distinguishes one equivariant contribution from the whole sum.
It supplies no premise here.

### Numerical checks

I compared the following rational endpoints by exact fraction arithmetic, with decimal bounds rounded outwards.
The denominator in the tangent addition identity is positive, and the two angles sum to \(\pi/4\).
Four times the sums of the 24-term and 25-term truncations at both arguments bracket \(\pi\) strictly inside \((p_-,p_+)\).
Writing \(J_+(z)=J(z)+z^{29}/(29!(1-z/30))\), the omitted ratios are at most \(z/30<1\) at both upper endpoints used.
I obtained \(lJ_+(p_+)<1-8\cdot10^{-11}\) and \(uJ(p_-)>1+14\cdot10^{-11}\).
The theta tails starting with \(u^9\) and \(u^4\) have ratios at most \(u^7\) and \(u^{12}\), respectively.
Using the unrounded lower and upper sums in opposite directions in \(\vartheta(4)/\vartheta\) gives
\[
 1.08643481120<\vartheta<1.08643481123,\qquad
 0.07955179236<\rho_*<0.07955179239 .
\]
In particular the candidate's coarser endpoints give \(C_*<1.072683834\).
The first five positive log-series terms at \(2(0.0795517923)^2\) exceed \(0.01273775718\).

For (11a), \(x\le1/800\) implies \(x/(1-x)\le1/799\), and \(\rho(1-\rho)\) increases on \(0\le\rho\le0.08\).
For (4) and (4a) use \(e^z<1/(1-z)\) at \(z=1/400,0.009\), respectively.
For (17) the cubic alternating upper bound on \(1-e^{-a}\) and the tail ratio \(a/3\) from degree two give the stated one-sided substitutions, with \(p_+b<3.15\).
Using the candidate's rounded inputs in each comparison gives these strict checks.

| Comparison | Bound on the comparison expression |
| --- | --- |
| (1a), right side of the numerical upper estimate | \(<1.07424204\) |
| (1a), \(1-1.07425/1.08643481-0.001\) by the logarithm tangent | \(>0.01021540\) |
| (3), \(1-1/1.07268384\) | \(<0.06775887\) |
| (4), \(1-(1-0.0795517923)400/399\) | \(>0.07724490\) |
| (4a), \(1-1/1.07425\) | \(<0.06911799\) |
| (4a), \(1-(1-0.0795517923)/0.991\) | \(>0.07119252\) |
| (17), square using the cubic and \(2l\) | \(>0.96861318\) |
| (17), original using \(0.07268384 J_+(p_+b)/2\) | \(<0.84761656\) |

### Source completeness

I checked [RS17, arXiv:1502.04796v3](https://arxiv.org/pdf/1502.04796#page=4), p. 1 and pp. 3–4, including the argument for Theorem 2.1 and Corollary 2.2 (4c), (4e).
The source scale for the primal mass is \(t^{-1/2}\).
Equation (4e) is exactly the centered two-cosine inequality, and v924 supplies the conditioning and both applications.
I also checked the retained Tao09 §3, [Exercises 41 and 54](../../literature/pdf/Tao09/fourier-transform-20090406.html), for the Gaussian transform and Poisson summation on Schwartz functions.
Translation and an invertible linear change preserve that class.
The recorded Nat26 formulas agree at scalar parameter \(\pi t\).

I checked the retained Den09 v1, pp. 1 and 3, Smy08 v2, p. 322 (1)–(2) and the following Jensen formula, and DR10 author survey, §1, p. 2.
I accept the stated total measure and nonnegative Toeplitz limit at those interfaces.
Den09 Theorem 2 applies to the bounded \(|P|^2\), positive outside finitely many points, and transposition preserves the determinant.
The real normalization of the scalar Fejér–Riesz factor is justified by the root selection above.
I found no missing substantive attribution for the inspected uses.
I did not re-audit the underlying classical proofs, assess priority, verify by proof assistant or review later versions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Pressure statement](../../claims/Yin_C_G0345_v924.md#statement) | All symbols, hypotheses, prefix estimate, (1), (1a) and fixed-symbol order of limits. |
| [Finding](#finding) | [First-coordinate test](../../claims/Yin_C_G0345_v924.md#test) | Definitions, monotonicities, (2)–(5), (4a), both directions of the equivalence and scope of the proposed exclusions. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0345_v924.md#correlation) | Translate bounds, RS17 v3 Theorem 2.1 and Corollary 2.2 (4e), integer conditioning, signs and ratio limit. |
| [Finding](#finding) | [Truncated multiplication](../../claims/Yin_C_G0345_v924.md#triangular) | (6)–(8), dual slices, monotonicity, truncation, reversal and integral lattice invariance. |
| [Finding](#finding) | [Half shift](../../claims/Yin_C_G0345_v924.md#half) | (9)–(11a), scalar interval, half translate, signed character error, convexity and passage to (1), (1a). |
| [Finding](#finding) | [Parity comparison](../../claims/Yin_C_G0345_v924.md#odd) | (12), Schur complement, quotient law, even loss, zero loss and probability bounds including infinity. |
| [Finding](#finding) | [Section lengths](../../claims/Yin_C_G0345_v924.md#length) | (13)–(16), determinant signs, degree growth, ceilings, squarefree and repeated-root windows and limits. |
| [Finding](#finding) | [Character test](../../claims/Yin_C_G0345_v924.md#character) | Statement and proof of (17), Schur ratios, joint hypotheses and subsequence criterion. |
| [Finding](#finding) | [Constants and limitations](../../claims/Yin_C_G0345_v924.md#constants) | All series remainders, rational bounds, strict thresholds, reciprocal example and remaining question. |
| [Finding](#finding) | [C345 v917 definitions](../../claims/Yin_C_G0345_v917.md#statement) | Gaussian normalization, pressure and matching symbol assumptions. |
| [Finding](#finding) | [C345 v917 translates](../../claims/Yin_C_G0345_v917.md#gaussian) | Formula (3), positive definite metrics, covolume and centered maximum. |
| [Finding](#finding) | [C345 v917 factorization](../../claims/Yin_C_G0345_v917.md#factor) | Real outer factor, positivity, upper bound and pressure existence including circle zeros. |
| [Finding](#finding) | [C345 v917 prefix](../../claims/Yin_C_G0345_v917.md#root) | First half-integer, analytic branch and (6) with the actual prefix norm. |
| [Finding](#finding) | [C345 v917 square](../../claims/Yin_C_G0345_v917.md#multipliers) | Projection argument for (7) with monic P and base symbol one at each fixed input. |
| [Finding](#finding) | [C345 v917 margins](../../claims/Yin_C_G0345_v917.md#constants) | Coarse Gaussian bound, numerical range and comparison with the earlier asymptotic loss. |
| [Finding](#finding) | [C209 v1 statement](../../claims/Yin_C_G0209_v1.md#statement) | Part A, finite kernel determinant and root bound only. |
| [Finding](#finding) | [C209 v1 Gram identity](../../claims/Yin_C_G0209_v1.md#argument) | Monic division, unimodular basis and (1) at trajectory length n+d. |
| [Finding](#finding) | [C209 v1 discriminant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with all distinct roots and the full dimension cost. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, Haar probability and integrable singularities. |
| [Finding](#finding) | [Den09-U002](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 at statement and application depth for the fixed square symbol. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen formula and root product with multiplicities. |
| [Finding](#finding) | [DR10-U001](../literature/DR10/Yin_U001.md#dr10-u001) | Nonzero scalar factor and root convention. |
| [Finding](#finding) | [Nat26-U003](../literature/Nat26/Yin_U003.md#nat26-u003) | Recorded DLMF 20.2.3 and 20.7.32 at positive Gaussian scale. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Gaussian transform attribution and direct check of Exercise 54 in the retained original. |
| [Finding](#finding) | [C345 v922 comparison](../../claims/Yin_C_G0345_v922.md#pressure) | Scope of a single retained contribution only, with no logical reliance. |
