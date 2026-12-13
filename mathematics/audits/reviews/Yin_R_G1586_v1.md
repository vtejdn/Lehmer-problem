---
author: Yin
---

# Independent review of the two trace-order congruences modulo 1024

<a id="finding"></a>
## Whole-proof finding for G0926 v6

At 2026-12-13T01:07 UTC I completed this review for Yin as an independent agent outside proof development.
I checked the [fixed candidate](../../claims/Yin_C_G0926_v6.md#statement), lines 1–246, SHA-256 `B1A5302784128BCAC65C61EE67C10ABD07A178B457757DD75D57769C1B9BA68A`.
I received the review scope and fixed input without proposer discussion, development notes or a prior verdict on v6.
I worked through the statement, proof and necessary dependency arguments before consulting their R findings.
The assessment of v5 was visible with its text.
I checked the premises from the mathematical sections themselves.

**I recommend adoption of (4) and the stated mean bound at the exact scope of v6.**
For every nontorsion reciprocal algebraic unit of degree \(2n\) with \(0<\mu=m(P)\le3/10\), the two indices are \(1024^n\) and the proof gives
\[
 \frac35\mu<\frac{283}{460}\mu
 <\frac12\int_{-1}^{1}D_{g_r}\,dr\le\sup_{g}D_g\le\mu .
\]
I found no gap in the proof or its required inputs.
This finding makes no assessment decision and supplies no absolute gap for Lehmer's problem.

### Original order and variation of the mass

The conjugate \(\alpha^{-1}\) generates the same field, so inversion on the generator defines a nontrivial automorphism fixing \(\tau\).
Together with the quadratic equation this gives \([K:F]=2\).
The unit equation puts \(\alpha^{-1}\) in \(O\), so \(\tau\) is integral and \(S\) is monic integral of degree \(n\).
The monic polynomial \(z^nS(z+z^{-1})\) has degree \(2n\) and root \(\alpha\), hence equals \(P\).
Reduction by the quadratic and independence over \(F\) give the integral direct sum \(O=R\oplus\alpha R\).
In these coordinates \(M=R\oplus q\alpha R\) and \(TM=qR\oplus\alpha R\), since \(TO=O\).
Each of \(O/M\) and \(O/TM\) is additively \(R/qR\), of order \(q^n\).
The subgroups \(M\) and \(TM\) are the respective preimages of the images of \(R\) and \(\alpha R\) modulo \(qO\).
Each contains zero, so both probabilities are positive and the common denominator \(\Theta_{1,g}(O)\) cancels.
The calculation survives arbitrary multiplicities modulo two and uses no powered generator.

For \(J\subseteq O\), the derivative of \(\log\Theta_1(e^{tH}J)\) is \(-2\pi\mathbb E\langle HX,X\rangle=-\operatorname{tr}(HC(e^{tH}J))\) for the centered law there.
The orthogonal factor in \(T=Ue^H\) identifies the terminal mass with \(\Theta_1(TJ)\), giving the sign in (5).
The compact interval gives Gaussian domination also for lower rank, and rank zero gives zero on both sides.
Multiplication has characteristic polynomial \(P\).
For any normal metric the logarithmic singular values count all embeddings with real multiplicities.
Their positive sum is \(\mu\), and their sum is zero by unimodularity.
Both \(\operatorname{tr}(H_\pm C)\) lie in \([0,\mu]\) by covariance duality.
This proves the absolute bound in (5) for every allowed scale.

### Real and complex places

The two extensions of each trace embedding send \(\alpha\) to distinct reciprocal values, so \(b_j>0\), and separability of \(S\) gives \(d_j>0\).
A unit-modulus root gives a real trace.
Over a real trace the extensions are real and distinct or form a neutral conjugate pair.
The trace endpoints \(\pm2\) would force a conjugate of \(\alpha\) to equal \(\pm1\), excluded by nontorsion.
Over conjugate nonreal traces the expanding labels correspond by conjugation, as do the contracting labels.
Thus \(\sum_j\ell_j=\mu\), with two terms for a nonreal trace pair.

I read the equal weights in line 75 in the stated conjugation-compatible coordinates.
A diagonal scaling on those coordinates must scale conjugate entries alike.
For a neutral pair, splitting its squared norm into two redundant summands would determine only their sum on the real space.
The choice \(p_j=1/2\) gives precisely the compatible scaling used in the columns below.
At a nonreal trace the two weights \(9/10,1/10\) distinguish the extensions and are repeated at the conjugate trace.
Consequently (6) is positive definite, each real plane for a complex embedding carries a scalar metric, and \(H\) acts by \(\ell_j,-\ell_j\).
The same count gives \(\sum_jw_j=r(n\sum_j\ell_j/\mu-n)=0\).

### Both rank-\(n\) lattices

The trace embedding spans the compatible real space by the invertible power-basis matrix.
After inserting the metric square roots, \(B_t\) is the first column in each block applied to \(\sigma(R)\), with length factor \(c_j u_j\).
The direct sum for \(M\) makes \(B_t\) primitive with \(L_t\cap W_t=B_t\).

For \(h\) of degree below \(n\), the coefficient of \(X^{n-1}\) in \(X^i h\bmod S\) is \(h_{n-1-i}\) plus an integral combination of higher coefficients, for \(0\le i<n\).
Interpolation identifies it with \(\operatorname{Tr}(\tau^i h(\tau)/S'(\tau))\).
Every field element has the form \(h(\tau)/S'(\tau)\), and the triangular test makes its integral trace pairings equivalent to \(h\in\mathbb Z[X]\).
This extends the calculation of [L0462 v135](../../ledger/Yin_L_G0462_v135.md#minimum) beyond its real Salem setting.
In the real Euclidean pairing, \(\langle\sigma(z),\overline{\sigma(y)}\rangle=\operatorname{Tr}(zy)\), since a nonreal pair contributes twice the real part.
Every integral functional extends rationally and hence comes from the trace pairing.
Conjugating coordinates back and removing the phases of \(1/S'(x_j)\) are blockwise isometries.
There is no need for conjugation to preserve \(R\).
The resulting factor for \(B_t^*\) is
\[
 (c_j u_j d_j)^{-1}=\frac{e^{-w_j}}{u_j}\sqrt{\frac{q a_j b_j}{d_j}} .
\]

For \(Y_t\) the determinant of the two columns is \(c_j^2a_j(\alpha_j^--\alpha_j^+)\).
Both time factors cancel.
At split real places this is the usual area calculation in absolute value.
At a neutral place the columns have real Hermitian Gram matrix, so its determinant is also the squared real area.
At a nonreal trace the real span for the paired places corresponds to a complex line for the first column.
Real orthogonality to that line tests both a vector and its multiple by \(i\), hence is Hermitian orthogonality.
The doubled squared norm occurs on both the trace parameter and its image, so the length multiplier uses the single complex column calculation.
Projection of \(q\) times the second column therefore has factor
\[
 \frac{q c_j^2a_j b_j}{c_j u_j}
 =\frac{e^{w_j}}{u_j}\sqrt{\frac{q a_j b_j}{d_j}} .
\]
The factors are positive and the image of \(q\alpha R\) is a full lattice in \(W_t^\perp\).
Both identifications in (7) respect the place blocks, which will also identify the weighted traces.

### Covolumes and the slope input

For the unweighted embedding matrix \(V\) of the power basis, \(V^*V\) is real and is its real Gram matrix.
The covolume is \(|\det V|\).
For roots \(z\) above \(x_i\), evaluation of the other quadratic gives \(z^2-x_jz+1=(x_i-x_j)z\).
The product over the two roots gives \((x_i-x_j)^2\).
Thus the Vandermonde product is \(\prod_j b_j d_j\) in absolute value, including all conjugate places.
For each sign the real volume multiplier is \(\prod_j \big(e^{\pm2w_j}/(b_jd_j)\big)\), counting each complex plane in two real dimensions.
Both auxiliary copies of \(O\) have covolume one.

I checked the slope sign and the proof of [G0926 v1, (2)](../../claims/Yin_C_G0926_v1.md#statement).
Bounded integral wedges and saturation give primitive minima.
Projecting one subspace modulo the other contracts quotient volume, giving submodularity after saturation.
The tilted minima between adjacent slopes are unique by closure under sum and intersection and nested by comparing the two tilts.
The polygon therefore bounds every sublattice slope below by the first slope and gives semistable successive quotients.
Basis extension on a saturated plane and duality with the quotient by its annihilator give the decomposable wedge bounds \(e^{k\lambda}\) and \(e^{-k\lambda}\) on a piece of slope \(\lambda\) and its dual.

The intersections of the original flag with its inverse image under \(T\) split over \(\mathbb Q\) by choosing complements to the sum of the two preceding intersections.
In the resulting two-flag decomposition, the sum of positive increases equals the sum of jumps weighted by crossing ranks, since a position counts once at each cut it crosses upwards.
At exterior degree equal to the number of positive increases their full set is the unique maximizing choice.
Upper triangular changes cannot increase weight, and a weight-preserving term stays within each block.
The maximal block is consequently rank one with decomposable rational factors.
In integral lifts its entries are minors of the integral matrix of \(T\).
The tensor of primitive generators of the factor lines is primitive by basis extension, so its scalar coefficient is a nonzero integer.
Passing to orthogonal lifts leaves this block unchanged.
The wedge bounds give its norm at least the exponential of the weighted sum, bounded above by the exterior norm.
This also covers the zero sum by degree zero.
Here the two auxiliary metrics are normal, and a rational invariant subspace is closed under \(\mathbb Q[\alpha]=K\).
Hence every proper cut has crossing rank at least one, or there is just one slope.
The range is at most \(\mu\), so mean zero gives the required lower bound \(-\mu\) on every nonzero sublattice.

Multiplication by \(\alpha-\alpha^{-1}\) injects \(R\) into \(O\) with length factors \(e^{\pm w_j}\sqrt{2b_j/d_j}\), since both extensions give modulus \(b_j\).
Each sublattice in (7) pulls back to one in this copy of \(R\) with the matching sign.
The remaining map has minimum singular value at least \(\sqrt{3q/20}\,e^{-\mu}\) by \(a_j\ge3/10\) and \(0<u_j\le e^{t\ell_j}\le e^\mu\).
Taking its \(k\)-th exterior power gives a lower volume factor \((\sqrt{3q/20}\,e^{-\mu})^k\) in every rank \(k\).
Adding the slope bound gives \(\log\gamma=\tfrac12\log(3q/20)-2\mu\).
At the worst endpoint,
\[
 e^{6/5}\le\sum_{k=0}^6\frac{(6/5)^k}{k!}
 +\frac{(6/5)^7}{7!(1-3/20)}
 =\frac{30866737}{9296875}<\frac{10}{3},
\]
since the ratio after term seven is at most \(3/20\).
Thus \(\gamma^2=(3q/20)e^{-4\mu}>1152/25>46\).

### Gaussian inputs and the two covariance errors

I checked [G0926 v5](../../claims/Yin_C_G0926_v5.md#gaussians) on the real span with zero extension.
Unfolding the Gaussian gives Fourier coefficient \(s^m e^{-\pi s^2\|y\|^2}/\operatorname{vol}L\) in rank \(m\), using the one-dimensional transform at parameter \(s^{-2}\).
Gaussian decay justifies the differentiated series.
At zero, equating the log Hessians \(4\pi^2\operatorname{Cov}_L-2\pi I\) and \(-4\pi^2\operatorname{Cov}_{L^*}\) at scale one gives \(C(L)+C(L^*)=P_{\operatorname{span}L}\).
For \(f(x)=\Theta_1(L+x)\), the sum and difference bijection onto pairs congruent modulo \(2L\) gives the two width-\(\sqrt2\) sums.
Cauchy–Schwarz gives \(f(x)^2 f(y)^2\le f(0)^2 f(x+y)f(x-y)\).
The log Hessian in \(y\) at equality \(y=0\) compares shifted centered covariances from below with the unshifted one.
This transports to positive definite forms by changing coordinates.
Conditioning on cosets fixes the perpendicular component, and the covariance of the conditional means is positive semidefinite.
Thus inclusion is valid even for different ranks and infinite index.

For the upper bounds in v5 (3), the matrix mass objective attains a positive maximum \(\Phi\).
The variational formula for the exponent gives upper semicontinuity of the weights at singular matrices, with a summable Gaussian majorant on bounded trace sets.
For fixed \(L\) and trace \(a\), the log mass divided by \(a\) tends uniformly in the matrix to zero as \(a\downarrow0\) by the shortest length and as \(a\to\infty\) by the dual bound \(a^{m/2}\Theta_1(L)\) on mass for \(a\ge1\).
On the maximizing image \(E\), both signs of every small symmetric variation are available.
Stationarity gives \(\pi A^+\operatorname{Cov}(D_{B,A})A^+=\Phi I_E\), forcing \(B=L\cap E\) to span \(E\).
The density in [v5](../../claims/Yin_C_G0926_v5.md#optimization) integrates to one by summing its translates on a cell of \(B\).
Its negative log Hessian is at least \(4\pi\Phi I_E\) by shifted covariance.
Evenness and its value at zero give \(1\le e^{-k\lambda(L)}(2\Phi)^{-k/2}\) in dimension \(k=\dim E>0\).
Thus \(\Phi\le e^{-2\lambda(L)}/2\) for any positive covolume.
The scalar test \(A=s^2I\) gives \(\log\Theta_s(L)\le ms^2/(2\gamma^2)\) when \(\lambda(L)\ge\log\gamma\).
For \(F(a)=\log\Theta_1(\sqrt a L)\), the second derivative is the variance of \(\pi\|x\|^2\) under the tilted law.
The tangent bound at one, \(F(1)\ge0\) and \(F(1/2)=\log\Theta_{\sqrt2}(L)\) give
\[
 \operatorname{tr}C(L)=-2F'(1)\le4(F(1/2)-F(1))\le4m/\gamma^2 .
\]

In (9), inclusion of \(B_t\) supplies the lower bound.
A vector in \(W_t^\perp\) pairs integrally with \(Y_t\) exactly when it pairs integrally with \(L_t\).
Thus \(Y_t^*=L_t^*\cap W_t^\perp\), and inclusion on the dual side followed by duality in the two spans supplies the upper bound.
Testing separately against \(H_+\) and \(H_-\) costs at most the two displayed \(|H|\)-weighted traces by positivity of the trace of a product of positive semidefinite matrices.
No commutation with covariance is required.
The compression of \(H\) to the normalized first column contributes \(\ell_j(A_j-B_j)/(A_j+B_j)\), with \(A_j=p_je^{2t\ell_j}\) and \(B_j=(1-p_j)e^{-2t\ell_j}\).
For positive \(\ell_j\) the fraction starts at \(4/5\) and has derivative \(8\ell_j A_jB_j/(A_j+B_j)^2\).
Neutral terms vanish and complex trace pairs contribute twice, giving at least \(4\mu/5\).

### Averaging, uniformity and limits

On each place block \(|H|\) is the scalar \(\ell_j\), including on the perpendicular space.
The isometries of (7) therefore intertwine its restriction with \(D\) on the trace model.
For sign \(\varepsilon=+1\) on \(Y_t\) and \(-1\) on \(B_t^*\), the model has logarithmic derivative \(\varepsilon(nD/\mu-I)\) in \(r\).
There is no differentiation of a moving projection.
For \(G=\log\Theta_1(Z_r)\) this gives
\[
 \operatorname{tr}(DC(Z_r))=\frac{\mu}{n}
 \left(\operatorname{tr}C(Z_r)-\varepsilon G'(r)\right).
\]
For each input, the positive continuous scales on the compact rectangle are bounded above and away from zero.
The differentiated sums are dominated by polynomial multiples of summable Gaussians, also for the full lattice in (5).
Integration in either order is valid without a common dominating function over all inputs.

Both models have real rank \(n\), and \(0\le G\le n/(2\gamma^2)\).
Hence the absolute endpoint contribution for \(dr/2\) is at most \(n/(4\gamma^2)\) before multiplication by \(\mu/n\).
Adding \(4n/\gamma^2\) gives at most \(17\mu/(4\gamma^2)\) per error uniformly in \(t\), even for expansion on one pair.
Integration in (5) leaves the coefficient \(4/5-17/(2\gamma^2)>4/5-17/92=283/460\), exceeding \(3/5\) by more than \(7/460\).
Every metric on the segment is admissible, so the mean of \(D_{g_r}\) gives the lower bound for the supremum without requiring attainment.

The full-law example in v5 is motivation only.
For the law \(P_g\) on \(O\), one has \((T_*P_g)(TM)=P_g(M)\).
Small total variation therefore bounds the absolute difference of the two event probabilities, which is compatible with a substantial log ratio on small events.
For the conditional observation in line 245, any shrinking sequence of positive total measures eventually lies below \(\min(3/10,\log 2,\log\theta)\), where \(\theta>1\) solves \(\theta^3-\theta-1=0\).
Removing zeros and factoring selects a positive-measure unit factor of no larger measure, since content, leading and nonzero constant coefficients of magnitude at least two would already cost \(\log 2\).
In the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) over a degree-lowering power, all extensions of a given embedding have equal modulus on the generator.
Their product gives \(m(\alpha)=f\,m(\operatorname{Norm}\alpha)\), with \(f\) the degree of the power field over the norm field.
The norm is a unit of strictly smaller degree, so iteration preserves positivity and terminates.
Smyth's strict threshold gives reciprocity at the endpoint, and inversion pairs its conjugates without fixed points.
Thus [G0911 v1](../../claims/Yin_C_G0911_v1.md#digits) supplies a shrinking family eligible for (4).
Even a family-dependent positive lower bound for \(\sup_g D_g\) along a subsequence of each such family would contradict \(\sup_g D_g\le\mu\to0\).
The bound \(3\mu/5\) itself tends to zero.
Neither degree preservation nor the Frobenius congruence enters the proof of (4).

### Sources and review limits

The trace-dual calculation is proved in v6.
For attribution beyond the cited ledger I checked Keith Conrad, [Con26g, Theorem 3.7, pp. 6–7](../../literature/pdf/Con26g--author.pdf#page=6), including the triangular basis argument, with \(F,\tau,S\) in place of his field, generator and minimum.
This applies to the power order without a maximal-order hypothesis.
I checked [Tay92, April 2021 edition, Theorem 5.2, p. 30](../../literature/pdf/Tay92--april2021.pdf#page=38) for two maximal flags after refinement, and used [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) for the slope convention.
The integral exterior estimate is proved in v1.
I compared [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck) on finite fibres.

For the Gaussian source identifications I used the exact inspections in [R1584](Yin_R_G1584_v1.md#finding), lines 39–59, for RS17, arXiv:1502.04796v3, Theorem 2.1, Proposition 3.1 and Corollary 3.2, and LRR26, arXiv:2610.29238v2, Lemmas 3.2–3.4 and pp. 14–15.
I checked the local adaptations above, including why the determinant restriction of LRR26 Lemma 3.4 is unnecessary here.
The comparisons concern the specific mathematical passages used from v1 and v5, without assuming byte identity with the earlier review inputs.
I also compared the [transform](Yin_R_G0786_v1.md#primitive-model-current-independent) and [periodization](Yin_R_G1462_v1.md#finding) findings.
For the endpoint I accept Smy71, printed p. 169, at the statement and applicability level through the primary inspection below.
I compared [R1126](Yin_R_G1126_v1.md#finding) and the [R0515 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) at the reduction only.
I found no unresolved source premise at these scopes.
I did not freshly audit the original Gaussian papers or Smyth's proof, the unrelated examples and entropy comparisons, other candidate versions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole proof](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole proof](#finding) | [Statement](../../claims/Yin_C_G0926_v6.md#statement) | All hypotheses, original orders, events, indices, (4), mean, scales, residues and powers. |
| [Whole proof](#finding) | [Variation](../../claims/Yin_C_G0926_v6.md#variation) | Every sublattice, (5), sign, differentiation, real traces and upper bound. |
| [Whole proof](#finding) | [Metrics](../../claims/Yin_C_G0926_v6.md#metrics) | Inversion, quadratic extension, direct sum, all place types, multiplicities and (6). |
| [Whole proof](#finding) | [Projection](../../claims/Yin_C_G0926_v6.md#projection) | Primitivity, trace pairing, interpolation, conjugation, Gram areas and both blockwise isometries in (7). |
| [Whole proof](#finding) | [Least slopes](../../claims/Yin_C_G0926_v6.md#error-lattices) | Both volume normalizations, irreducibility, transfer in every rank, exponential tail and (8). |
| [Whole proof](#finding) | [Averaging](../../claims/Yin_C_G0926_v6.md#averaging) | (9), compression, both signs, endpoint contributions, integration, uniform constants and strict margin. |
| [Whole proof](#finding) | [Scope](../../claims/Yin_C_G0926_v6.md#scope) | Actual inputs, motivating comparison, conditional subsequence implication and remaining gap. |
| [Whole proof](#finding) | [Normal slope bound](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total expansion and (2) for the two auxiliary metrics on the original order. |
| [Whole proof](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, polygon signs, sublattice and dual quotient bounds. |
| [Whole proof](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Two flags, maximum increase, integral component, orthogonal lifts and norm proving (1)–(2). |
| [Whole proof](#finding) | [Gaussian definitions](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual in the span, width, centered covariance, zero extension and zero rank. |
| [Whole proof](#finding) | [Covariance](../../claims/Yin_C_G0926_v5.md#duality) | Fourier normalization, dual Hessians, shifted comparison and arbitrary-rank inclusion. |
| [Whole proof](#finding) | [Mass bounds](../../claims/Yin_C_G0926_v5.md#slope) | Least slope and both inequalities in (3) for rank \(n\). |
| [Whole proof](#finding) | [Gaussian optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Attainment, support, density, upper half of (2) and derivation of (3) at arbitrary covolume. |
| [Whole proof](#finding) | [Full-law example](../../claims/Yin_C_G0926_v5.md#family) | Comparison with additive displacement only, with no family theorem needed for (4). |
| [Whole proof](#finding) | [Trace dual](../../ledger/Yin_L_G0462_v135.md#minimum) | Lines 21–24, remainder coefficient argument only, generalized locally in v6. |
| [Whole proof](#finding) | [Power basis](../../literature/pdf/Con26g--author.pdf#page=6) | Theorem 3.7, pp. 6–7, attribution for the trace dual of the power order. |
| [Whole proof](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Lines 192–202, scale and exponent in the one-dimensional integral. |
| [Whole proof](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Lines 157–159, unfolding and covolume normalization only. |
| [Whole proof](#finding) | [Reciprocal reduction](../../claims/Yin_C_G0911_v1.md#digits) | Lines 53–58, small unit factor, descent and reciprocity for the conditional implication. |
| [Whole proof](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, measure relation, strict degree decrease and termination in existence scope. |
| [Whole proof](#finding) | [Smy08](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1, (15), total measure and nonreciprocal convention. |
| [Whole proof](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 for the nonzero nontorsion integral endpoint below the strict threshold. |
| [Whole proof](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Definition, multiplicity, content and full polynomial domain only. |
| [Whole proof](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison of the conditional consequence with the unrestricted question only. |
