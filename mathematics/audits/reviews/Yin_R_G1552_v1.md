---
author: Yin
---

# Independent whole-proof review of finite cyclotomic corrections in C917 v33

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T22:52 UTC I found the [fixed candidate](../../claims/Yin_C_G0917_v33.md#statement) mathematically sound at the stated scope and recommend adoption of its results.
I checked all 20,392 bytes, lines 1–311, SHA-256 `3D692CCBDFF5D62E073E7AC6C760A2EC7A076723F15F74F5A182E7E35164D805`.
The upper estimates in (5) are uniform in the indicated range, the equalities in (6) are fixed-input limits, and (14) gives attainment for the first moment.
There is one wording qualification at line 246 concerning the role of integrality in (9), detailed below.
I found no missing proof step or unresolved necessary dependency.
This finding makes no adoption decision and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or its [adopted common question](../../tasks/Yin_T_G0002_v1.md#contract).

Yin is the human record author.
I am a separate Codex reviewer with no role in developing or repairing the proof.
I received the fixed input and scope without proposer discussion, defense or a prior verdict.
I formed my findings from v33 and the required mathematical passages before consulting the earlier project findings.
I checked the v32 interfaces directly, including the discriminant argument, and then compared [R1551](Yin_R_G1551_v1.md#finding).
The [v32 assessment](../../claims/Yin_C_G0917_v32.md#decision-dyadic-exterior-rounding) was appended during this review.
The first 15,475 bytes still match the proof I inspected and the hash in R1551, `7AB6611B92A09CCE70D607C098CF723336AB2F29AEA636BB73B8D919D4FC4232`.
The [v25 decision](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) selects [R1544](Yin_R_G1544_v1.md#finding).
Its reviewed 35,016-byte argument is the unchanged prefix of v25, SHA-256 `409BF6724F7420016CE2C2B980D2D2E00BE4176BC7A7157929FDE72FA36BD6B3`.
I use that independent coverage for the underlying finite and radial estimates only at the interfaces checked below.

### The data, signs and integer lift (lines 10–70 and 115–123)

The full conjugate lists give integral constant-one polynomials and real power sums.
The largest conjugate modulus \(b\) exceeds one.
A zero from a base of modulus \(b^{2a}\) in \(F_{2a}(z)\) cannot come from a torsion factor or a power at \(a\).
An opposite base at \(2a\) would identify distinct conjugates at \(4a\), excluded by degree preservation.
Thus even with common factors the two terms differ, as required in [v22](../../claims/Yin_C_G0917_v22.md#criterion).
Each determinant has zero constant term but is a nonzero integer polynomial, so its total logarithmic measure is finite and nonnegative.

With numerator occurrences positive, the signed sum of \(n\)-th powers is
\((1-(-1)^n)(t_{2an}-t_{an})\).
Reflection commutes with powering and negation.
Replacing \(t\) by \(s\) gives the reflected sum, so division by \(an\) gives \(x_n+r_n\) before reflection and \(x_n\) afterwards.
Only exterior occurrences contribute to the difference.
Each quotient in (1) before taking its sign has circle modulus \(|\gamma|\), since \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) there.
The two log moduli sum separately to \(a\mu+2a\mu\), giving \(|\mathcal B|=1\), with no circle zero or pole.
Expanding the factors at zero gives coefficients \(+r_n\) for \(-a^{-1}\log\mathcal B\).
No convergence of this germ on the circle is required.

For either composition of \(J,K\) the weight at divisor \(q\) is \(q^{-1}\sum_{l\mid q}\mu_{\rm M}(l)=\mathbf1_{q=1}\).
In [v32 (7)](../../claims/Yin_C_G0917_v32.md#layer) put \(v=K((t_j/j)_j)\).
Successive removal of the first residual term of \(F_1\) gives integral \(v\), since the coefficient of \(z^j\) in \((1-z^j)^c\) is \(-c\).
For odd \(m\), pairing divisors \(l,2l\) with \(l\mid m\) in \(4v_{2am}\) gives
\[
 \frac{2}{am}\sum_{l\mid m}\mu_{\rm M}(l)(t_{2am/l}-t_{am/l})=e_m .
\]
Here \(a\) is dyadic, including \(a=1\).
At \(2m\) only the even divisors contribute, giving \(e_{2m}=-e_m/2=-2v_{2am}\), and at multiples of four all divisors leaving odd quotient have zero Möbius weight.
This proves integrality and the formal root identity by \(Je=x+r\).
It agrees with \(G(-z)/G(z)\) for \(G^a=F_a/F_{2a}\), reversing the uncorrected orientation of [v22 (5)](../../claims/Yin_C_G0917_v22.md#power).

For a given list, \(J(h-e)=y-x\) through \(N\).
Triangularity gives exactly the truncated \(K(y-x)\) in line 122, with zero extension of the input and truncation of the output.
Positive and negative entries of \(k\) give the numerator and denominator respectively.
Conversely cancel common factors, use divisor inversion of \(z^n-1=\prod_{j\mid n}\Phi_j(z)\) and fix the sign at zero as in [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates).
This includes the empty list and accounts for its coprime monic convention.
The energy cap gives \(|y_n|\le N^{(1-\delta)/2}/\sqrt n\), hence finitely many integer choices at each stage.
The objectives use only the exterior data and the stipulated parameters.
Both integrands are continuous on the circle, with a strictly positive regularizer in the logarithm.
The lift to actual products also uses \(e\).

### Uniform estimates and the rounding example (lines 72–85 and 97–146)

I checked [v32 (8)](../../claims/Yin_C_G0917_v32.md#energy) before using its consequence in v33.
Write \(D_*=\max(d,H)\) and \(\rho=\exp(-1/D_*)\).
For either \(j=a,2a\), the actual powered list \(\alpha_i=\beta_i^j\) is distinct with nonzero integral discriminant.
For its reflections \(w_i\), the radial comparison follows from
\(|1-\rho u|^2-\rho|1-u|^2=(1-\rho)(1-\rho|u|^2)\ge0\) for \(|u|\le1\).
The disk comparison uses \(|1-w_i\bar w_l|^2-|w_i-w_l|^2=(1-|w_i|^2)(1-|w_l|^2)\ge0\).
Reflecting both exterior points divides their distance by both moduli.
For a mixed pair \(|1-w_i\bar w_l|\) equals the original distance divided by the exterior modulus.

In the absolutely convergent logarithmic series for \(\sum_n\rho^n|s_{jn}|^2/n\), the diagonal costs at most \(d\log(2D_*)\).
The ordered off-diagonal distances contribute minus the log absolute discriminant, the radial factors cost \(d(d-1)/(2D_*)\), and the denominators cost \(2(d-1)j\mu\).
Using \(\rho^n\ge e^{-1}\) through \(H\) and the squared difference bound for the two sums gives
\[
 \sum_{n\le H} n|x_n|^2
 \le \frac{8\exp(1)}{a^2}
 \left(2d\log(2D_*)+\frac{d(d-1)}{D_*}+6(d-1)a\mu\right).
\]
Thus for \(a\mu\le1\) the first bound of (8) holds with an absolute constant \(C\).
Summing on successive dyadic intervals gives the second with a constant depending only on \(s>0\).
For \(h=e\) on the prefix we have \(y=x\), so under (4) it suffices to have \(C(1+\log N)\le N^\delta\).
This holds for all sufficiently large \(N\) depending only on \(\delta\).

For (7), Cauchy–Schwarz costs \(\tau(n)\) for either operator since \(|\mu_{\rm M}(l)|\le1\).
The large-prime estimate in [C909 v8](../../claims/Yin_C_G0909_v8.md#arithmetic) leaves only finitely many factors \(\sup_{j\ge0}(j+1)p^{-js/2}<\infty\).
After using \(\tau(n)\ll_s n^{s/2}\), substitution \(n=lm\) leaves \(l^{-1-s/2}m^{1-s/2}\), summable in \(l\).
All sums of squares allow nonnegative summation.

Take \(s=\delta/2\).
Applying (7) to \(J\) and then to \(K\) at \(s/2\) leaves the weight \(n^{1-s/4}\) on \(y-x\) through \(N\).
The intervening truncation can only decrease the weighted norm.
The \(x\) contribution uses (8) at \(s/4\) and the \(y\) contribution is at most the cap, proving (9).
The tail in (10) is bounded in squared norm by
\[
 O_\delta\!\left(N^{-1+\delta/2}(N^{1-2\delta}+N^{1-\delta})\right)
 =O_\delta(N^{-3\delta/2}+N^{-\delta/2}).
\]
For the separate v32 rounding, \(Kr=e-Kx\) gives \(|\theta_n|\le |(Kx)_n|\), also at ties.
Indeed \(|(Kx)_n|\le4d\tau(n)/(an)\to0\), so that rounding eventually returns \(e_n\).
The same two weighted bounds give \(\sum n^{1-s}|(J\theta)_n|^2\ll_\delta R^2\).
Its prefix energy is at most \(C_\delta N^{1-3\delta/2}\) under (4), admissible once \(N^{\delta/2}\ge C_\delta\).
Only the prefix of this rounding is extended.
No constant in the two error estimates requires a bound on the number or size of the cyclotomic factors.

### Complex cancellation and the two minima (lines 148–182)

For each reflected or binomial logarithm, the coefficients before finite summation are square summable, including for a base on the circle.
Radial limits off the finite exceptional set identify those \(L^2\) boundary values.
Exponentiating the analytic factor identity there gives
\[
 \frac{A^aX}{B^aY}=\mathcal B e^{-aS_\infty},\qquad
 g_{A,B}=-\Re S_\infty,\qquad -2\widehat g_{A,B}(n)=y^\infty_n\quad(n>0).
\]
In particular \(g_{A,B}\) is real, even and mean zero.
This argument uses the complex phase of \(\mathcal B\) and the imaginary part of \(S_\infty\).
It requires no continuity of exponentiation on \(L^2\).
Factoring \(B^aY\) out of \(D_{A,B}\) and taking absolute values gives (11) exactly, with \(+3\mu\) after division by \(a\).
The remaining logarithm is the difference of two integrable polynomial logarithms even at shared circle zeros, as an almost everywhere identity.

For \(b_0=|u-v|\), the exponential difference is bounded by \(ab_0e^{ab_0}\) by integration along the segment.
After division by \(|1-we^{-av}|+\epsilon\), the regularized modulus ratio is at most \(e^{ab_0}(1+ab_0/\epsilon)\).
Exchanging the arguments proves (12) with constant \(1+1/\epsilon\) after division by \(a\).
Regularization increases the true logarithm, which is the direction needed for the upper estimate.
Replacing \(S_\infty\) by \(S_N\) in the regularized integral then costs at most
\[
 (1+N^{\delta/8}/a)\|S_\infty-S_N\|_2
 \ll_\delta N^{-\delta/4}+a^{-1}N^{-\delta/8}
 \ll_\delta N^{-\delta/8}.
\]
This holds even when \(\epsilon_N>1\).
The reverse triangle inequality for the real cost and probability normalization give error \(O_\delta(N^{-\delta/4})\).
Both estimates hold for the same lift of every admissible list, so separate minimization is valid.

As a check of the distinction in line 182, the two objectives of (3) can actually select different lists.
Consider \(a=N=1\) and \(P_m(z)=z^m-2z^{m-1}-1\) for large \(m\).
The function \(x^{m-1}(x-2)\) increases from zero to a value greater than one on \([2,2+2^{1-m}]\), with positive derivative.
Thus there is a simple root \(2<\lambda_m<2+2^{1-m}\), with \(\mu=\log\lambda_m<1\) once the other roots are shown to be interior.
A root with \(1\le |z|\le3/2\) would satisfy \(1=|z|^{m-1}|2-z|\ge |z|^{m-1}(2-|z|)\), impossible by strict increase of the last expression from one and exclusion of \(z=1\).
For \(|z|,|w|>3/2\), the difference of their inverse \((m-1)\)-st powers is bounded by \((m-1)(2/3)^m|z-w|\) by factoring.
Thus \(z=2+z^{1-m}\) has at most one such root.
A nonconstant monic integral factor missing \(\lambda_m\) would have nonzero constant term of modulus below one.
This proves irreducibility, and a degree drop would repeat the unique exterior power in the full list, which is impossible.

Put \(u=\lambda_m-\lambda_m^{-1}\), \(v=\lambda_m^2-\lambda_m^{-2}\).
Then \(r_1=2(v-u)\to9/2\) from above, so only \(4,5\) are feasible and \(U_1\) selects \(5\) by the cost \(2|h_1-r_1|/\pi\).
For \(z=e^{it}\), \(s_0=\sin t\), (1) gives \(\mathcal B(z)=e^{-ib(t)}\) with
\(b(t)=2(\arctan(2s_0/u)-\arctan(2s_0/v))\).
At the limiting parameter \(\lambda=2\), compare \(h_1=5\) at \(z\) with \(h_1=4\) at \(-\bar z\).
The exponential moduli coincide at \(p=\exp(-\cos(t)/2)\), and the first squared difference modulus in (3) minus the second is \(4p\sin b(t)\sin(s_0/2)>0\) for \(s_0\ne0\).
The transformation preserves arclength, and the regularized logarithms vary continuously on the compact circle as \(\lambda_m\to2\).
Thus \(J_1\) selects \(4\) eventually.
This check concerns the finite objectives themselves, outside (4), and no separation of minimizers is needed for (5).

### Limits and infima (lines 85–92 and 184–206)

For fixed \(P,a,\delta\) in (6), \(1-2\delta>0\) makes (4) eventual.
Rearranging (5) yields
\(\liminf J_N\ge\mathcal D_a(P)/a-3\mu\) and \(\liminf U_N\ge\mathcal H_a(P)\).
For the opposite bounds first fix an arbitrary allowed pair with finite binomial list \(k\).
The bound \(|s_j|\le d\) and \(n(Jk)_n=\sum_{j\mid n}j k_j\) give exactly \(n|y^\infty_n|\le4d/a+\sum_j j|k_j|\).
Hence its prefix energy is at most the square of this constant times \(1+\log N\).
The list \(e+k\) is eventually feasible on every prefix, and the extension recovers the same quotient once \(N\) contains the support.
Different representatives contribute only common torsion factors of zero measure.

For this fixed quotient (10) gives convergence of the real costs.
By (12) the replacement of \(S_N\) by the fixed \(S_\infty\) in the varying regularized cost has error tending to zero.
Now \(\epsilon_N\downarrow0\).
At a fixed starting index \(N_0\) the regularized logarithm lies between \(\log\epsilon_{N_0}\) and \(\log(2+\epsilon_{N_0})+a|S_\infty|\).
Subtracting the decreasing logarithms from the integrable logarithm at \(N_0\) permits monotone convergence with finite endpoint by (11).
Each fixed pair thus bounds both limit superiors by its corresponding cost, with \(3\mu\) subtracted for the normalized determinant.
Taking the infima last proves (6).
There is no assertion of determinant attainment or a uniform upper bound for the reverse approximation error.

### Exact first-moment interpolation (lines 208–241)

For every genuine pair, \(-2g_{A,B}\nu\) satisfies (13) with the prefix of \(e+k\), including mass zero.
Thus \(I_N\le2\mathcal H_a(P)\), and prefix restriction gives monotonicity.
A bounded variation budget \(T\) restricts \((Jh)_n\) to \([r_n-T,r_n+T]\).
Triangularity gives finitely many possible lists through each fixed index even as the optimization length grows.

For the compactness used in [C147 v175](../../claims/Yin_C_G0147_v175.md#rigidity), I checked [Wal18, §7.2, Theorem 7.2.1 and Proposition 7.2.4, pp. 62–65](../literature/Wal18/Yin_U001.md#wal18-u001).
Apply probability compactness on the compact metric circle to the normalized positive and negative parts after extracting converging masses, using any probability for a zero part.
Their weighted difference gives the required weak limit on all continuous tests.
Variation is lower semicontinuous by the continuous unit ball formula, also seen by taking the sum of the limiting masses along a subsequence realizing the lower limit.
This proves attainment at fixed \(N\) after stabilizing the list in a bounded minimizing sequence.
For optimizers with \(N\to\infty\), diagonal stabilization followed by compactness preserves all prefix equations, reality, symmetry and mass, with \(\|\sigma\|_{\rm TV}\le\sup_N I_N\).

The reference \(\sigma_0=-2g_{1,1}\nu\) has coefficients \(x_n\) at positive frequencies.
Subtracting gives \(Jh-r-x=J(h-e)\) on every prefix.
This matches [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) for an integral list and a real even measure with the same finite budget \(H_0=\sup_N I_N+\|\sigma_0\|_{\rm TV}\) at every length.
There is no additional condition on the other frequencies or on the size of \(a\mu\).
I checked the order of choices there.
After fixing \(H=1+H_0\), take \(L\) sufficiently large with \(H\le L^{1/4}/(\log L)^3\).
Shortening at the \(t=\lfloor e^{L/32}\rfloor\)-th occupied entry keeps the interpolated coefficients.
The inverse tail past \(t^4\) costs at most \(2A/t\) for maximum entry modulus \(A\), absorbable against \(A\), and the remaining sum costs \(O(HL)\).
The tapered measure minus its mean controls the real cutoff, and the positive band has zero nonpositive coefficients and only first harmonics from \((m/2,m]\) through \(m\).
The earlier entries cost \(O(A L\sqrt{t_{m/2}})\), within the entire lower-half-line error allowance of v25 (4).
These are the finite contradiction hypotheses reviewed in R1544, including the use of both sieves on the same polynomial.
The contradiction excludes \(t\) or more nonzero entries.
Adding an occupied entry increases the absolute sum from \(w\) to at most \(2w+H_0\).

Thus the prefix sums of \(|h-e|\) are bounded independently of length.
Integrality forces finite support, with no bound here on the largest occupied index.
For the resulting correction the coefficients of \(-2g_{A,B}\nu\) and \(\sigma\) agree at positive frequencies by construction, at negative frequencies by symmetry and at zero by mass.
Continuous approximation by trigonometric polynomials gives equality of the measures.
Consequently \(2\mathcal H_a(P)\le2\|g_{A,B}\|_1=\|\sigma\|_{\rm TV}\le\sup_N I_N\), proving (14) and attainment.

### Rational and cyclotomic controls (lines 243–293)

**Qualification on line 246.**
Integrality is essential to the genuine cyclotomic lift estimated in (9) and to applying the integral-list theorem in (14).
Taken as a necessity claim about the numerical inequality (9) alone, the wording is too strong.
The weighted argument works for real \(k\) given the same estimates on \(x,y\).
For integral \(h\), the prefix of \(k=h-e\) is integral exactly when the corresponding prefix of \(e\) is integral.
The [local congruences in v23](../../claims/Yin_C_G0917_v23.md#residues) over \(\mathbb Z_{(2)}\) allow odd denominators despite the integral initial segment.
This is the distinction used by the examples.

In the quadratic example the discriminant is \((4q+1)/q^2\).
A square would require \(q=l(l+1)\) with \(l\ge0\), impossible for an odd prime.
The two distinct positive reciprocal roots stay distinct under powering and tend to one as \(q\to\infty\).
For \(T_j=q^j t_j\) the recurrence becomes \(T_{j+2}=(2q+1)T_{j+1}-q^2T_j\) with \(T_1=2q+1\).
Thus \(T_j\equiv1\bmod q\) for \(j\ge1\).
The valuations of \(t_{2a},t_a\) are different, giving \(v_q(e_1)=-2a\) since \(q\nmid 2a\).
Expanding \(F_j=1-t_jz+z^2\) gives \(D_{1,1}=2(t_a-t_{2a})z(1+z^2)\).
Only the scalar contributes to its logarithmic measure, and all four polynomial logarithms are integrable.
These are archimedean costs of rational polynomials.

Any finite real prefix \(y\) has an interpolating density \(2\sum_{n\le N}y_n\Re(z^n)\).
If \(I_N\) were bounded, the same compactness argument would supply a single \(\sigma,h\).
The coefficient bound gives a holomorphic exponential with no zeros throughout the open disk.
The germ satisfies
\[
 \log V=-a\sum_{n\ge1}(r_n+\widehat\sigma(n))z^n
       =-a\sum_{n\ge1}(Jh)_nz^n .
\]
Thus the binomial powers are \(+ah_n\), and each Taylor coefficient is integral by a finite formal product.
The real part of the positive-frequency series is half the Poisson extension because the mass vanishes.
The exponential's mean positive logarithm is bounded by \(a\|\sigma\|_{\rm TV}/2\).
The [analytic criterion](../literature/Can63/Yin_U001.md#bounded-characteristic) applies to that exponential.
Multiplication by the rational \(\mathcal B\) preserves the quotient class, so [Cantor's Theorem 1](../literature/Can63/Yin_U001.md#cantor-rationality) applies to the meromorphic \(V\), regular at zero.

For the resulting rational series normalize a complex denominator at zero and fix bounds for the numerator and denominator degrees from this representation.
The vanishing tail equations and normalization have rational entries and finite row rank, so a basis of the augmented rows yields a consistent rational solution.
For the reduced fraction with primitive integral denominator \(D\), the numerator \(DV\) is integral by the Taylor series.
An integral polynomial combination equal to a nonzero integer \(c\) gives \(c/D\in\mathbb Z[[z]]\).
Reducing \(D(c/D)=c\) modulo each prime dividing \(c\) permits division of all coefficients of \(c/D\) by that prime, since \(D\) remains nonzero and the residue series ring is a domain.
Iteration gives integral \(1/D\) and \(D(0)=\pm1\), normalized to one.
This checks precisely the [C147 v201 argument](../../claims/Yin_C_G0147_v201.md#poles).

The interior zeros from \(B_X\) are \(-\lambda^{-a},\lambda^{-2a}\), and those from \(B_Y\) are \(\lambda^{-a},-\lambda^{-2a}\).
Thus \(-\lambda^{-2a}\) remains a pole.
Its reciprocal would satisfy the monic integral reversal of \(D\), contradicting its nonintegral trace \(-t_{2a}\).
This proves unboundedness for fixed \(q,a\) outside the integral hypotheses.

For an appended cyclotomic product the reversed binomial list is finite.
The layer factors \(4,-2,0\) applied to this additional list still give finite integral exponents with repeated powered roots.
All added bases are torsion, so (1) is unchanged.
The extra \(a\)-th power in \(X/Y\) translates the group of allowed quotients bijectively.
The added factors have zero mean log modulus, hence (11), the real cost and the exterior optimizations give the same infima and objectives.
This includes the factors \(\Phi_\ell(z^s)\) in [v23](../../claims/Yin_C_G0917_v23.md#reducible).
Only the original orbit supplies the discriminants.

### Quantifiers and scope of the reduction (lines 295–311)

I checked [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) with its \(X,Y\) equal to the two **corrected** terms here.
The root order is \(a\), the integral root is multiplied by \(A/B\), and the combined measure is \(6a\mu\).
The maximal nontorsion divisor survives for every pair.
For \(L_a=\min(\log a,\log(1/(6a\mu)))\) both \(6a\mu\le e^{-L_a}\) and \(L_a\le\log a\) hold.
In v25 the endpoint is chosen after correction at the \(t=\lfloor e^{L_a/32}\rfloor\)-th occupied exponent.
Powering multiplies each exponent by \(a\), preserving this count.
The real radial estimate there gives height at least \(a\Psi(L_a)/4\) for large \(L_a\), where \(\Psi(L)=L^{1/4}/(\log L)^3\).
The [v24 error](../../claims/Yin_C_G0917_v24.md#statement) is \(O((1+6a\mu)(1+t)^2)=O(a^{1/16})\), absorbable uniformly.
That endpoint has no required relation to the \(N\) in (4).
Thus \(\mathcal D_a(P)/a\gg\Psi(L_a)\to\infty\) whenever \(a\to\infty\) and \(a\mu\to0\).

Below \(\log 2\), removing content and zero roots and taking a positive-measure irreducible factor gives a unit of no greater positive measure by the endpoint coefficient bounds.
At a degree drop, the [relative norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) sends \(\alpha\) to \(\gamma=N_{K/E}\alpha\) for \(K=\mathbb Q(\alpha)\), \(E=\mathbb Q(\alpha^j)\).
The extensions over each embedding of \(E\) have equal moduli, so \(m(\gamma)=m(\alpha)/[E:\mathbb Q(\gamma)]>0\).
The degree strictly decreases and the unit property persists, giving all-power preservation after finitely many steps.
The [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) also gives reciprocity eventually.
Thus failure of the full gap would supply the required shrinking family.

Fix \(\delta\) and suppose that on a subsequence of every shrinking family one can choose dyadic \(a\to\infty\) with \(a\mu\to0\), one \(N\ge N_0(\delta)\) satisfying (4) per input and an admissible list with uniformly bounded \(\Phi_N\) there.
Then \(a\mu\le1\) eventually and (5) contradicts this divergence.
Conversely, if \(\mathcal D_a(P)/a\) were bounded there, so would be \(\mathcal D_a(P)/a-3\mu\).
For each fixed input separately choose \(N\) satisfying both cutoffs with \(J_N\) within one of that limit by (6), and take its minimizing list.
There is no uniform convergence rate supplied by that argument.
For every pair the pointwise maximum bound and equal means give
\[
 m(D_{A,B})/a\le3\mu+(\log2)/a+\tfrac12\|g_{A,B}\|_1 .
\]
Taking infima verifies sufficiency of bounded \(U_N\) under the same conditions.
For the rounding in v32, \(\|g\|_2^2=\|J\theta\|_2^2/2\) by both frequency signs, giving the quoted coefficient \(1/(2\sqrt2)\).

In v33 (14) one needs a common bound across all prefixes and all selected inputs.
For \(u=\log|\gamma|>0\) the individual difference modulus is \(e^{nu}-e^{-nu}\le2nu e^{nu}\).
The unsigned sum of \(u\) is \(6a\mu\) and its maximum is at most \(2a\mu\), giving exactly \(12\mu e^{2an\mu}\) as a bound for \(|r_n|\).
The density in line 309 has coefficients \(-r_n\) at frequencies \(1\le n\le N\), zero mean and variation at most \(2\sum_{n\le N}|r_n|\).
This tends to zero for each fixed \(N\) as \(\mu\to0\) and \(a\mu\to0\), with no control of the supremum over \(N\).
The uniform selection remains open.

### Sources and limits of review

I found the source evidence sufficient at the actual uses.
I used [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) for total logarithmic measure with probability arclength.
I checked the centered [Hay59 (1.2), printed p. 4](../literature/Hay59/Yin_U001.md#hay59-u001), removing any initial monomial before evaluation at zero.
Circle zeros contribute zero weight and logarithmically integrable singularities.
I checked the retained copies of Can63, pp. 362 and 365, and [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134).
I accept Cantor's criterion and theorem at statement and applicability depth.
BR10 identifies the normalization also proved locally.
I checked the compactness argument in Wal18 with the positive-functional representation theorem accepted at statement depth.

I verified that the v24 argument and C147 v210–211 inputs match the corresponding hashes in R1544, using the first 14,112 bytes for v24.
I checked the finite estimates from the one-sided pairing through the period and primitive-character summation, and the radial argument through the absorption used above.
I retain R1544's external-source limits and the [R1543 disk check](Yin_R_G1543_v1.md#finding) for Ahlfors with distinct interior preimages.
I also compared the relevant passages of [R1522](Yin_R_G1522_v1.md#finding), [R1523](Yin_R_G1523_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1430](Yin_R_G1430_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding) and [R1484](Yin_R_G1484_v1.md#finding).
The earlier BR10 attribution issue is covered in the inspected text, and the singleton converse discussed in R1484 is unused.
The [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) is motivation only.
Neither the sharper summation nor the abstract sharpness assertion of v32 is needed.
This is a mathematical proof review without proof-assistant verification, a new audit of the full external proofs or coverage of later substantive changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v33 statement](../../claims/Yin_C_G0917_v33.md#statement) | All assumptions, definitions, (1)–(6), empty sets, per-list and optimized estimates, thresholds and fixed-input scope. |
| [Finding](#finding) | [v33 extension](../../claims/Yin_C_G0917_v33.md#extension) | Entire proof of (7)–(10), nonemptiness, integral lift, both truncations, rounding example and all weight losses. |
| [Finding](#finding) | [v33 cancellation](../../claims/Yin_C_G0917_v33.md#certificate) | (11)–(12), actual complex phase, integrability, both error exponents, uniformity and separate minimization. |
| [Finding](#finding) | [v33 limits](../../claims/Yin_C_G0917_v33.md#limits) | Both directions of (6), prefix feasibility, common factors, regularizer limit and infima. |
| [Finding](#finding) | [v33 interpolation](../../claims/Yin_C_G0917_v33.md#interpolation) | (13)–(14), signed compactness, finite and infinite selections, exact normalization, finite support and attainment. |
| [Finding](#finding) | [v33 controls](../../claims/Yin_C_G0917_v33.md#controls) | Full quadratic example, rationality, pole obstruction and torsion invariance, with the line 246 qualification on (9). |
| [Finding](#finding) | [v33 quantifiers](../../claims/Yin_C_G0917_v33.md#quantifiers) | Both conditional implications, first-moment sufficiency, fixed-prefix estimate and unresolved uniformity. |
| [Finding](#finding) | [v32 setup](../../claims/Yin_C_G0917_v32.md#statement) | Full orbit, (1), determinant, products and normalization in (2). |
| [Finding](#finding) | [v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates) | (4)–(6), integral root, rounding, all ratios, radial limits, maximum and quadratic constants. |
| [Finding](#finding) | [v32 layer](../../claims/Yin_C_G0917_v32.md#layer) | Divisor calculation (7) for the original traces and extra finite torsion list, including multiplicities. |
| [Finding](#finding) | [v32 discriminants](../../claims/Yin_C_G0917_v32.md#energy) | Full (8) at arbitrary cutoff, both powered lists, diagonal, ordered pairs and smoothing. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Finite hypotheses sufficient for the contradiction used in (7) and the radial estimate. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Exact (7), integral list, free mean, common variation bound, shortening and support recursion. |
| [Finding](#finding) | [v25 lower bound](../../claims/Yin_C_G0917_v25.md#statement) | Hypotheses, root order, occupied endpoint and uniform correction scope of (1)–(2). |
| [Finding](#finding) | [v25 radial logarithm](../../claims/Yin_C_G0917_v25.md#radical) | Scaled germ, analytic estimates and one-sided errors used for (1). |
| [Finding](#finding) | [v25 real cutoff](../../claims/Yin_C_G0917_v25.md#real) | Real norm, undamping and lower height at the occupied endpoint. |
| [Finding](#finding) | [v25 determinant](../../claims/Yin_C_G0917_v25.md#determinant) | Root multiplicity, use of v24 and uniform absorption at the additional threshold. |
| [Finding](#finding) | [v25 dyadic application](../../claims/Yin_C_G0917_v25.md#dyadic) | Rotated (14), total measure, divergence and the sufficient subsequence criterion only. |
| [Finding](#finding) | [v24 radial input](../../claims/Yin_C_G0917_v24.md#statement) | Absolute (1) for the integer pair at the chosen occupancy, including common factors. |
| [Finding](#finding) | [v22 root](../../claims/Yin_C_G0917_v22.md#power) | Root orientation, dyadic integrality and maximal modulus. |
| [Finding](#finding) | [v22 exponents](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal recursion and uniqueness only. |
| [Finding](#finding) | [v22 determinant](../../claims/Yin_C_G0917_v22.md#criterion) | Independent products, sign and nonvanishing. |
| [Finding](#finding) | [Divisor estimate](../../claims/Yin_C_G0909_v8.md#arithmetic) | Small and large prime factors for the divisor count only. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite inversion, sign, logarithm and Fourier coefficients. |
| [Finding](#finding) | [Measure ball](../../claims/Yin_C_G0147_v175.md#rigidity) | Compactness of signed measures with bounded variation on the circle only. |
| [Finding](#finding) | [Maximum identity](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) for the two corrected terms. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0147_v201.md#poles) | Primitive-denominator proof of integral normalization after rationality only. |
| [Finding](#finding) | [Local digits](../../claims/Yin_C_G0917_v23.md#residues) | Comparison of dyadic congruences with global integrality only. |
| [Finding](#finding) | [Reducible example](../../claims/Yin_C_G0917_v23.md#reducible) | Form of the appended factors and applicability of the invariance argument. |
| [Finding](#finding) | [Unit reduction](../../claims/Yin_C_G0911_v1.md#digits) | Full power congruence at two and selection of a positive-measure unit factor. |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), degree, unit and total measure under relative norm. |
| [Finding](#finding) | [Measure convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm and Haar probability. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered polynomial formula, initial monomial and boundary zeros. |
| [Finding](#finding) | [Compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Probability compactness on a compact metric space and its use for both parts of a signed measure. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Analytic logarithmic means and meromorphic quotient convention on p. 362. |
| [Finding](#finding) | [Cantor rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 on p. 365 for the integral Taylor germ of the meromorphic function in the quadratic example. |
| [Finding](#finding) | [Reciprocal reduction](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The threshold on p. 169 at the nontorsion unit endpoint. |
