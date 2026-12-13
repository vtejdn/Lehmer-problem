---
author: Yin
---

# Independent whole-proof review of the Taylor graph excess on the detached real slit

<a id="finding"></a>
## Finding on C858 v29

**I recommend a proved assessment of [C858 v29](../../claims/Yin_C_G0858_v29.md#statement) for (1) and (2) with the stated quantifiers.**
I found no failed implication, missing mathematical premise or blocking source issue.
The upper bound in (1) holds for every positive length.
The lower bound holds eventually along each allowed sequence of \(N,b,h\), with the threshold independent of the boundary datum \(u\).
The arithmetic conclusion is conditional on a shrinking Salem family, with arbitrary varying corrections and every allowed choice of lengths.
This finding makes no adoption or Task decision.

I completed this review at 2026-12-13T05:44 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I examined all 355 lines of the 18,258-byte working candidate, SHA-256 `9AFEC78D33C1AE3C367C8F945375C1A9F28C891F451A8AA0B16A9EA6764F85AB`.
I took no part in development or repair and received the fixed assignment without proposer discussion or defense.
I formed my findings from the candidate and the required mathematical passages before consulting prior project findings on the inputs.
I checked the actual arguments at the interfaces below and used the cited reviews for the indicated earlier work.
Development credits are the candidate's account.

### The two increments in (3), lines 82–131

For \(Q_H=I+D^*HD\), the determinant ratio for \(H+L,H\) is
\[
 \det(I+Q_H^{-1/2}D^*LDQ_H^{-1/2})
 =\det(I+L^{1/2}DQ_H^{-1}D^*L^{1/2}).
\]
Eliminating opposite identity blocks gives the interchange of factors.
Increasing \(H\) decreases \(Q_H^{-1}\) and hence the last matrix in positive order by congruence.
Conjugation by the inverse square root of the smaller positive definite matrix reduces inverse order reversal and determinant monotonicity to eigenvalues at least one.
Taking \(L=P_+-I\) at \(P_-\le I\) gives \(F(P)-F(P_-)\ge F(P_+)-F(I)\).
This includes a singular increment and singular values of \(W\) equal to one.

For the gain at \(I\),
\[
 I+D^*D=B^{-*}(B^*B+A^*A)B^{-1},\qquad
 DQ_I^{-1}D^*=A(B^*B+A^*A)^{-1}A^*\succeq AA^*/2.
\]
The two contraction bounds give \(B^*B+A^*A\preceq2I\).
For any \(R\succeq I\) the resulting gain is at least \(\log\det(I+A^*(R-I)A/2)\).
Twice the matrix inside this determinant is \(2I-A^*A+A^*RA\succeq I+A^*PA\) when \(R\succeq P\).
With \(R=P_+\) this gives \(2\Gamma(WA)-N\log2\).

Factoring the positive matrices \(D^*P_-D,D^*D\) leaves the determinant ratio \(\det P_-\) and the two factors involving their inverses.
Here the correct order is
\[
 (D^*P_-D)^{-1}=D^{-1}P_-^{-1}D^{-*},\quad
 D^{-1}=BA^{-1},\quad
 D^{-*}=(A^*)^{-1}B^*=B^*(A^*)^{-1}.
\]
The last equality uses \(AB=BA\).
The remaining log ratio is exactly the gain at \(I\) for the quotient \(D^{-*}\) of contractions \(B^*,A^*\) with \(R=P_-^{-1}\succeq I,P^{-1}\).
It is at least \(\log\det(I+BP^{-1}B^*)-N\log2\).
Since \(P^{-1}=W^{-1}W^{-*}\), this is \(2\Gamma(BW^{-1})-N\log2\).
No commutation with \(W\) or between a factor and the other factor's adjoint was used.
Finally \(\log\det P_-=\sum_j\log\min(1,s_j(W)^2)=-2\Lambda(W^{-1})\).
Using \(F(P)=2\Gamma(WD)\), \(F(I)=2\Gamma(D)\) and dividing by two yields precisely (3).

### Analytic factors and the upper bound, lines 10–52 and 133–144

Taylor multiplication modulo \(z^N\) preserves products and inverses of units, with determinant \(f(0)^N\).
The two graph conventions using \(C^*C\) and \(CC^*\) agree by the singular values.
The chosen \(w\) has value \(e^{-h/(2b)}\) at zero, and continuation around \(a\) has multiplier of exact order \(b\).
All uses of \(w,1/w,G\) in the matrices require only their germs.

For \(u\in L^1\) the analytic kernel has a locally uniformly convergent power series, real part equal to the Poisson kernel and center value one.
Thus \(b_0(0)=e^{-t}\), and \(\log|b_0|=-\mathcal P u_+\), \(\log|a_0|=-\mathcal P u_-\).
Conjugation invariance makes the normalized analytic logarithms real on the real diameter, by uniqueness after reflection and the positive center values.
Both multipliers are strictly positive there and bounded by one in modulus in the disk.
Integrating the squared modulus of a polynomial times either multiplier at radii increasing to one and using monomial orthogonality proves contractivity after truncation.
The diagonal values are nonzero and \(AB^{-1}=T_N(O)\).

In singular vector bases the norm of the \(j\)-th exterior power is the product of the largest \(j\) singular values.
Maximizing its logarithm over orders zero through \(N\) gives \(\Lambda\).
Thus \(\Lambda(D)\le\Lambda(A)+\Lambda(B^{-1})=-\log|\det B|=Nt\), as in C917 v86 (9).
Here \(DW=WD\) by multiplication of germs.
The map \(\operatorname{diag}(I,D)\) sends the columns of \(\binom{I}{W}\) to those of \(\binom{I}{WD}\).
Its top \(N\) singular values select exactly the factors above one from \(D\) and enough ones, so the ratio of volumes is at most \(e^{Nt}\).
This includes \(N=1\), \(t=0\) and \(u=0\), the last giving \(O=1\) and zero excess.

### Weighted moments and the law, lines 149–214

On \(a<x<c\) the upper and lower bank arguments of \(\phi_a\) are \(-\pi,+\pi\), and \(\phi_c\) is positive.
Beyond \(c\) the two argument changes cancel.
With the upper bank traversed from \(a\) to \(c\), the jump divided by \(2\pi i\) is the stated density with sign minus for \(w\) and plus for \(1/w\).
The signs reverse because the reciprocal negates the phase.
Multiplication by \(a_1\) supplies the same positive factor on both banks.
Endpoint arcs vanish at fixed data since \(1/b\le1/2\).
Row reversal sets \(n=N-1-i-j\) in \(z^{-n-1}\), giving \(x^{i+j-N}\) even when the small circle integral is zero for \(n<0\).

For \(a_1(\lambda z)\), the reversed outer compression has norm at most one by the circle modulus.
As \(\lambda\uparrow1\) the coefficients converge, and the multiplier converges uniformly on the compact slit with \(x^{-N}\) bounded there for fixed \(N\).
Thus the difference defining \(U\) is a norm limit of contractions.
For the unweighted pair the equal real outer means in C858 v23 give
\[
 \int (d\nu_w+d\nu_{1/w})/x=2\sinh(h/(2b)).
\]
Each mass is therefore at most \(2\sinh h\le3h\le3\).
No uniform boundary regularity of the multiplier is required.

The quadratic form of \(K_f(a_1)\) integrates the squared modulus of the coefficient polynomial against \(x^{-N}a_1\,d\nu_f\).
For either sign the singular values of the signed matrix are the eigenvalues of the positive matrix.
Intersecting the last \(N-j+1\) right singular directions of one matrix with the first \(j\) of the other, then interchanging them, gives \(|s_j-\lambda_j|\le1\).
Thus \(1+\lambda_j\le2+s_j\le3\sqrt{1+s_j^2}\) and \(\sqrt{1+s_j^2}\le1+s_j\le2(1+\lambda_j)\).
Summation gives (4) with the indicated single \(N\log3\).

For an index subset \(I\subset\{0,\ldots,N-1\}\) of size \(j\), the corresponding principal minor is
\[
 \frac1{j!}\int \left(\det[x_l^q]_{\substack{1\le l\le j\\q\in I}}\right)^2
       \prod_{l=1}^j x_l^{-N}a_1(x_l)\,d\nu_f(x_l),
\]
where the rows run over \(1\le l\le j\).
Expansion and relabeling reduce the two permutations to one relative permutation with exactly \(j!\) identical contributions.
All integrals are finite.
For the full real evaluation matrix \(V_{lq}=x_l^q\), \(0\le q<N\), Cauchy–Binet sums these squares to \(\det(VV^{\mathsf T})\).
The empty minor is one.
This proves normalization on ordered lists and the multiplicative identity with the unmodified \(Z_f\).
There is no second factorial.
For fixed data \(\log a_1\) is bounded on the slit and the list has at most \(N\) entries.
Applying \(\log\mathbb E Y\ge\mathbb E\log Y\) to \(Y=\prod_l a_1(x_l)>0\) gives the term \((N/2)\mathbb E_f\int\log a_1\,d\tau_N\).
Using (4) in opposite directions costs \(2N\log3\), proving (5).

### The two normalizing constants and the equilibrium measure, lines 219–282

For \(h\to h_0\in[h_*,1]\), C858 v23 (2) applies with \(\ell=h/2\) and either \(f\).
I checked its lower input at root order **two** in C858 v22, using the positive list \(\{e^h,e^{h/2}\}\), with \(M_+=3h/2,\ M_-=0\).
For \(v=(\phi_a\phi_c)^{1/2}\) the two row bounds are \(\sqrt2 e^{(k+1)C_2-3h/4}\) and \(\sqrt2 e^{k C_2}\).
The dual row combination retains the constant Laurent term and vanishes at the other lift.
The sum of the two unit-pole Green functions is \(-\log|z|\) in the disk coordinate.
The other function has value \(C_2\) at the chosen pole, leaving regular part \(-C_2\) for the function with that pole.
The odd difference in v21 gives the factor \(2C_2\) in log capacity.
The one-ray projection in C855 v8 uses parity of the two winding numbers, and the segment pairs the points, so \(2C_2=L(h,h/2)\) without an arithmetic hypothesis.

Writing \(E=N(N-1)L(h,h/2)/4\), the centered square-root log volume is between \(E+NC_2-3Nh/4\) and \(E\).
Inversion adds \(3Nh/4\).
The positive comparison of v23 (4) places both moment matrices between those of \(v,1/v\) scaled by \(\sin(\pi/b)\).
The clipped count \(10Nh\) from v23 (6) and \(\sin(\pi/b)\ge2/b\) cost at most \(10Nh\log b\) below.
The two transfers in (6a) each cost \(20Nh\), and the square-root error costs at most \(Nh\).
Thus the \(41Nh\) and \(10Nh\log b\) allowances in (2) suffice.
In particular, by v29 (4),
\[
 \left|\log Z_f-E-\tfrac N2\log2\right|
 \le N\log3+(41+10\log b)Nh=o(N^2).
\]
The affine segment map has slope tending to one and tends uniformly to the identity.
Cross distances to the fixed disk are bounded below by \(e^{h_*/2}-1\).
The resulting uniform distance-ratio bounds pass unchanged to every normalized Vandermonde maximum, then to capacity.
This proves \(4\log Z_f/N^2\to L_0\).
This use of the asymptotic only fixes the limiting law.

In C855 v7 take the real parameter \(h_0/4>0\).
The segment is \([e^{h_0/2},e^{h_0}]\).
The gap mean in the two-interval computation makes the log-distance potential constant on both components, including endpoints by the inverse square root density bound.
The Joukowski map gives one exterior lift of the outer interval, with no renormalization of its mass.
Its factorization cancels the diagonal logarithm in (8) of v7.
Evaluation on the segment gives (9), and the circle sweep in (10)–(11) identifies the constant with log capacity.
Indeed the exterior normal derivative at the circle bounds the swept density by one, so adding the exterior mass and subtracting the sweep from circle probability gives a probability of constant potential on the disk and on the segment.
For \(r=1/x,\ t'=1/y\) and \(x\ne y\), \((rt'-1)/|r-t'|=(1-xy)/|x-y|\).
The image of the exterior part therefore satisfies both identities of (7) everywhere on \(I_0\), with finite energy \(L_0\).
None of these steps uses the orbit or the small-parameter expansion of v7.

### Uniqueness and concentration, lines 234–292

The kernel is positive off the diagonal since \(1-xy>|x-y|\) on the common compact interval.
For a finite-energy competitor the mutual energy with \(\sigma\) equals \(\int l\,d\tau\), finite by compactness.
Thus the energy of \(\tau+\sigma\) is finite and \(L_0-\mathcal J(\tau)\) is precisely the energy of \(\tau-\sigma\).
Infinite energy gives \(\mathcal J=-\infty\).

In logarithmic coordinates the denominator of the kernel ratio is \(e^{-\min(s,v)}(1-e^{-|s-v|})\).
Expanding the two logs gives the series in v29.
The integral of \(2e^{-n(s-y')}e^{-n(v-y')}\) from zero to \(\min(s,v)\) equals \((e^{-n|s-v|}-e^{-n(s+v)})/n\).
Each quadratic form is thus an integral of squares, as is the term \(\min(s,v)\).
The partial sums are bounded by the kernel, integrable against \((\tau+\sigma)^{\otimes2}\), which dominates the product of total variations of \(\tau-\sigma\).
Zero energy forces the difference of the logarithmic-coordinate tail masses to vanish almost everywhere on the positive threshold axis.
This determines the measures at all continuity points and includes total mass since the support lies above zero.
There is no imposed probability constraint on \(\tau\).

For a nonempty list, adding the missing powers adds positive semidefinite rank-one matrices to the Gram matrix.
The infinite sum has entries \(1/(1-x_lx_m)\).
Its determinant is
\[
 \prod_l(1-x_l^2)^{-1}
 \prod_{l<m}\left(\frac{x_l-x_m}{1-x_lx_m}\right)^2 .
\]
This follows from the Cauchy determinant with variables \(1/x_l,-x_m\), multiplying row \(l\) by \(1/x_l\).
Coincident points give zero by continuity.
Write \(l(x)=-\log x\) as in v29.
Let \(H_N\) be the unnormalized integrand against the base measure \(\prod_i d\nu_f(x_i)/j!\) of v29.
In \(\log H_N\) the external field contributes \(N\sum_{i=1}^j l(x_i)\).
The interaction contributes at most \(-2\sum_{l<m}\mathcal G(x_l,x_m)\), apart from the one-point terms bounded by \(-j\log(1-e^{-h_*})\).
For \(g_K=\min(\mathcal G,K)\),
\[
 \frac{N^2}{4}\iint g_K\,d\tau_N\,d\tau_N
   =2\sum_{l<m}g_K(x_l,x_m)+jK,\qquad
 \frac{N^2}{2}\int l\,d\tau_N=N\sum_{i=1}^j l(x_i).
\]
Hence (8) holds with error at most \(j(K-\log(1-e^{-h_*}))\), including the empty list.

The base measure has total mass at most \(\sum_{j=0}^N3^j/j!\le e^3\).
A deviation event of probability at least \(\eta>0\) therefore contains a list with \(H_N\ge\eta Z_f/(2e^3)\).
Choose these lists before fixing the cap.
Their measures have mass at most two on a common compact interval, so a subsequence converges weakly, with limit supported on \(I_0\) by convergence of the endpoints.
The capped kernel is continuous even at the diagonal.
Integrals against the product measures converge, for instance by uniformly approximating the kernel on a rectangular grid by sums of products of continuous piecewise linear functions.
Passing in (8) first along this subsequence, then increasing \(K\) by monotone convergence, yields \(L_0\le\mathcal J(\tau)\).
Uniqueness forces \(\tau=\sigma\), contradicting the fixed deviation of the continuous test.
The integrals are bounded by twice the test supremum, so their expectations converge too.

### Endpoint and total analytic loss, lines 294–326

With \(0<s=h_0/2\le1/2\) and \(s<v\le2s\), the Green ratio is \(\sinh((v+s)/2)/\sinh((v-s)/2)\).
Its logarithm is \(2\operatorname{artanh} q\), where \(q=\tanh(s/2)/\tanh(v/2)\in[1/2,1)\) by concavity.
The first two series terms give \(\operatorname{artanh}q\ge13q/12\).
Integrating \(1-\tanh^2 x\ge1-x^2\) gives \(\tanh(s/2)\ge(47/48)s/2\).
Consequently the coefficient of \(s\coth(v/2)\) is at least \(13\cdot47/(12\cdot48)=611/576\).
At \(v=s\) the infinite left side preserves the inequality.
The potential at \(e^{-s}\) equals \(s\), giving the bound \(576/611<19/20\) since \(11520<11609\).
The test \((1+x)/(1-x)\) is continuous and bounded on the common compact interval.
If (6) failed infinitely often, we could extract a subsequence of failures with convergent depths and a fixed choice of sign, contradicting this strict margin.
This proves (6) independently of both multipliers.

The Poisson kernel at \(x\) is at most \((1+x)/(1-x)\).
Use \(w,a_0\) for \(\Gamma(WA)\) and \(1/w,b_0\) for \(\Gamma(BW^{-1})\), commuting the Taylor sections in the second product.
The two losses from the Poisson integrals are bounded by \(19N/40\) times \(\int u_-\,d\nu\) and \(\int u_+\,d\nu\), respectively.
Their sum is at most \(19N\delta/40\).
In (3), \(\Gamma(W^{-1})\ge\Lambda(W^{-1})\) follows termwise from \(\sqrt{1+s^2}\ge\max(1,s)\).
Subtracting the exact \(\Gamma(W)\) leaves the further loss \(N(4\log3+\log2)=N\log162<10N\), proving (1).
No error of order \(N\log b\) from the normalizing constants enters this subtraction.

### The Salem window and the finite lower estimate, lines 54–77 and 331–349

For the minimal polynomial \(P\) of the Salem number \(\alpha\), \(\mu=m(P)=\log\alpha\).
Bounded degree and bounded measure would bound each coefficient by \(\binom d k e^\mu\), leaving only finitely many integer polynomials.
Thus \(d\to\infty\).
Eventually \(b=2^k\) with \(k\ge1\), \(u_0\le b\mu<2u_0\), \(b\to\infty\), and \(2u_0\le h<4u_0<1\).
We can take \(h_*=2u_0\).
The number is nonzero, nontorsion and of degree at least four, so Voutier gives \(\mu>2/(\log(3d))^3\).
Hence \(b<u_0(\log(3d))^3\), and \(N\ge40d/b\) implies \(N\to\infty\) and \(\log b/N\le b\log b/(40d)\to0\).
No parity or upper restriction on \(N\) from C858 v24 is used.

The full \(F_j\) are integral by symmetry, with degree \(d\), constant one and measure \(j\mu\) counting multiplicities.
Only \(\alpha^j\) is exterior.
The two exterior bases of \(X,Y\) are \(e^h,e^{h/2}\), respectively, and their normalized disk factors are \(\phi_a,\phi_c\).
The cyclotomic products have measure zero and supply only boundary roots.
Thus \(w(0)=e^{-\mu}\), \(G(0)=1\) and \(O(0)=e^\mu\).
Reflection gives a ratio of zero-free disk polynomials raised to \(1/b\) with this normalization.
For a unit-modulus base \(\beta\), the bounds \(\sqrt\lambda|1-\beta\zeta|\le|1-\lambda\beta\zeta|\le2\) for \(1/2\le\lambda<1\) give convergence of the logarithms in \(L^1\).
Continuous harmonic reproduction passes to the limit at each interior point.
This proves the Poisson hypothesis even for boundary poles, and real coefficients give the required symmetry.
The displayed \(u\) in v29 has mean \((2b\mu-b\mu)/b=\mu\), so \(\delta=2t-\mu\).

Write \(X=HP_1,\ Y=HQ_1\) with the integral gcd and both cofactors normalized to constant one.
Primitivity and factorization over the integers permit this normalization, and \(P_1,Q_1\) have no common complex zero.
Common factors cancel from the reflected ratio and from \(u\) almost everywhere.
In C917 v87 use a single entry on each side with weights \(1/b\).
Then
\[
 V'=(\deg P_1+\deg Q_1)/b\le V,\quad
 0\le\bar q=m(Q_1)/b\le m(Y)/b=\mu,\quad
 \mathcal R=b^{-2}\log|\operatorname{Res}(P_1,Q_1)|\ge0.
\]
The resultant is a nonzero integer at the actual degrees.
The mean \(\bar F\) of the log Euclidean norm of the **weighted** reflected entries is at least \(\bar q+t\).
Using an unweighted norm before extracting the roots would change this comparison.

I checked the finite lower input of v87 through (11).
For the smooth logs, lower triangularity permits the compression of the row product in (6).
This row product is a contraction by the pointwise squared norm identity and is bounded below by the product of the invertible first multiplier and its adjoint.
Schur complementation therefore gives successive determinant ratios in \((0,1]\).
The factorization (7) uses the analytic right multiplier before compression on the full space of nonnegative modes.
In v87 notation, with the minus sign in \(M=-T(\alpha)^*\), the missing negative indices give \(+\sum_{l\ge1}\beta_{i+l}\overline{\alpha_{j+l}}\) in \(LM-ML\).
Exponential decay in \(i+j\) permits cyclic trace summation and makes the compression tails of the path difference from identity and its derivative uniformly summable.
The inverse products are uniformly bounded on the path, so the finite log absolute determinant derivatives converge under integration.
The trace counts \(k\) occurrences at index \(k\), and taking the real part and halving gives the pairing with both Fourier signs in (5).
Monotonicity then supplies the lower bound at every length.

Damping by \(r=e^{-s}\) evaluates a reflected factor at \(r\bar v\), giving \(1-r^2u\bar v\) for reflected bases \(u,v\).
Here \(|1-r^2u\bar v|^2-r^2|1-u\bar v|^2=(1-r^2)(1-r^2|u\bar v|^2)\ge0\).
The undamped comparison follows from \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\) on the same side of the circle and equality with the normalized original distance on opposite sides.
Summing costs \(sV_PV_Q\) and leaves \(\mathcal R-V_P\bar q\) in the crossing sum.
This cancels the \(V_P\bar q\) term in (11).
At fixed length the matrices converge, the log norm converges uniformly by absence of common boundary zeros, and the nonnegative energy series is lower semicontinuous.
The argument requires convergence only for each fixed input.

Now \(N-V'/2\ge0\), so v87 (1)–(2) give
\[
 \log J_N(O)\ge(N-V'/2)t-(V'/2)\bar q
                \ge(N-V/2)t-(V/2)\mu.
\]
In particular the denominator loss survives.
Substituting in (1) gives eventually
\[
 \frac{E_N(G,w)}N\ge
 \left(\frac1{20}-\frac V{2N}\right)t-10+
 \left(\frac{19}{40}-\frac V{2N}\right)\mu
 \ \ge\ \frac{t}{40}-10+\frac9{20}\mu .
\]
This implies the claimed lower bound even at \(V/(2N)=1/40\).

### Divergence and its limits, lines 351–355

Use C917 v41 (3)–(4) on the **original** \(X,Y\), with \(p=2\), power \(b\), and fixed \(M_0=6u_0<(\log2)/8\).
Their measure sum is \(3b\mu<M_0\).
The negative exterior base squares to the positive one, whose nontorsion divisor survives, so in particular \(X-Y\ne0\).
The companion-matrix congruence in C917 v25 (16) gives \(F_{2b}/F_b\equiv1\bmod 2^{k+1}\) as a formal unit, inverting if necessary.
For each \(l\ge1\),
\[
 v_2\left(2^{(k+1)l}\binom{1/2^k}{l}\right)=l-v_2(l!)\ge1 .
\]
At odd primes coefficient recursion divides by a unit.
Thus the rational constant-one formal root is integral at every prime and remains integral after multiplication by \(A_0/B_0\).
No integrality of \(O\) is needed.

I checked how v41 obtains uniformity over the corrections.
The integral Euler expansion of \(G\) has infinitely many nonzero exponents since a finite product allows only torsion divisors in the punctured plane.
If the normalized difference cost stayed bounded on a subsequence, C917 v29 (A) would give a single \(k_0\) independent of the tested rank.
Writing \(n=n_{k_0+1}\), \(D_0=n/\log b\), nonempty retained support gives \(D_0\ge1/(10M_0)>1\).
For each fixed \(T>k_0\), v29 (18) gives \(n_T-n\le C_TD_0\) eventually.
The fixed occupied count meets v28 (2), giving bounded earlier mass and interpolation through \(2n\).
Through \(n\), the bounded sum of the exponent columns interpolates the logarithmic coefficients, so subtracting the measure in v28 (6) gives the signed exterior interpolation required by v34.
Subtracting earlier harmonic columns leaves the translated exponents through \(n+m-1\) for \(m=\lfloor\sqrt{nD_0}\rfloor\), since \(m/n\to0\).
Omitting depths \(nu_j<\alpha_0\log b\) costs at most \(2M_0 b^{\alpha_0(1+m/n)-1}=o(1)\) for fixed \(0<\alpha_0<1\).

The logarithmic derivatives in v41 (8) then give precisely the weights \(1+l/n\) after shifting.
The retained product has degree at most \(M_0D_0/\alpha_0\), center modulus at least \(e^{-M_0}\) and clears the poles of total mass at most \(M_0\).
Conjugation gives real coefficients, the cutoff kernel has bounded integral norm and each boundary logarithmic derivative costs one before division by \(bn\).
Together with \(m/D_0\to\infty\), these are the analytic bounds of v40.
For \(1\le R=o(D_0)\), a pole in the test rectangle requires a label with radial depth at least \(v_-/R\) and angular distance at most \(T_0u_j/(2\pi v_-)\) in turns.
Thus the angular threshold \(v_-n/R\) divided by \(\log b\) tends to infinity on every such subsequence.
At \(R=D_0\) the ratio is \(v_->1\) for rectangles above one.
For rectangles below one v40 permits replacing the witnesses with \(v_+<\alpha_0<1\) while retaining the same coefficients and orders.
Thus v34 (2) and the empty pole set in the latter case give the required exclusions.
The bound \(L_*\) of v40 (4) is independent of the fixed multiple.
Choosing \(T>k_0+L_*\) first and then \(C>1+C_T\) contradicts the \(T-k_0\) occupied indices in that interval.
This uses no common threshold for all \(T\).

The infimum in v41 includes all the corrections here, so \(m(X-Y)/b\to\infty\).
Pointwise almost everywhere \(|X-Y|\le2|Y|\max(1,|X/Y|)\), hence
\[
 m(X-Y)/b\le(\log2)/b+\mu+t .
\]
It follows that \(t\to\infty\) and therefore \(E_N/N\to\infty\).
The argument covers arbitrary choices of \(N\ge20V\) along the sequence, since infinitely many exceptions would themselves give an allowed sequence.
A bound \(E_N=O(N)\) for one allowed choice on a subsequence of every shrinking Salem family would contradict this.
The upper estimate \(Nt\) supplies no such bounded coefficient.
No rational approximation estimate, existence of a shrinking family, result for unrestricted exterior signatures or resolution of the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) follows.

### Source completeness and scope of reliance

I checked [Smy08, pp. 322–323, (1)–(2) and (5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization), [Smy15, pp. 1–2, definition and Lemma 2](../../literature/pdf/Smy15.pdf#page=1) and [Vou96, author edition pp. 1, 3–4, Corollary 2](../literature/Vou96/Yin_U001.md#height) against the retained PDFs.
The latter bound is on \(d\) times absolute logarithmic height.
I accept it at statement and application depth.
For [Saf10, arXiv:1010.3760v1, pp. 171–172](../../literature/pdf/Saf10--arxiv-v1.pdf#page=7) I checked the product-measure passage in Lemma 1.6, compactness in the proof of Lemma 1.7 and the transfinite diameter convention in Theorem 1.9.
For the compactness step one can turn each \(\tau_N/2\) into a probability by putting the missing mass at one isolated point outside the interval and restrict back after extraction.
The concentration argument and the strict positivity proof for Green energy are local to v29.

I used the following existing source checks at their recorded scopes.

* [R1630](Yin_R_G1630_v1.md#finding) identifies the contour argument and Tropp, Winter 2022, Propositions 2.34 and 2.36, p. 18, and Corollary 9.9, p. 76, with Hermitian dilation for singular perturbation.
  The same square exterior norm formula applies to the \(2N\)-dimensional block operator here.
  [R1530](Yin_R_G1530_v1.md#finding) covers the interval and disk identities, including the exterior correction and the potential sign.
* [C858 v14 (10)](../../claims/Yin_C_G0858_v14.md#minors) and [R1536](Yin_R_G1536_v1.md#sources) identify Andréief's formula in For19 v1, (1.7), p. 2 and §2.2, p. 4.
  Only its permutation argument is needed.
  For Cauchy–Binet I used [R1643](Yin_R_G1643_v1.md#finding), Stacks 0F0K and Knill v3, Theorem 7 and Corollary 8, p. 16, with a real rectangular evaluation matrix.
  For the geometric Gram determinant I compared [R1327](Yin_R_G1327_v1.md#finding) and the [R1625 source check](Yin_R_G1625_v1.md#finding) of Krattenthaler, Kra99 v3, §2.1, (2.7), p. 6.
  These identifications require no arithmetic hypotheses on the nodes.
* [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) gives the probability kernel and continuous harmonic reproduction in dimension two.
  [Hay59, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) gives the centered polynomial means with boundary zeros.
  [R1626](Yin_R_G1626_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding) together check the primitive factorization, ordinary resultant, full-power congruence and extraction inputs used above.
  The commutator computation in v87 is local, with the DIK13 attribution checked in R1628.

I compared the selected decisions with their fixed findings after my direct inspection.
The pre-assessment proofs of C858 v23, C917 v41 and C917 v25 reproduce the respective digests of [R1630](Yin_R_G1630_v1.md#finding), [R1563](Yin_R_G1563_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding).
The two-sheet input of C858 v22 also matches the prefix reviewed in R1630.
I rely on R1630 for the earlier surface and capacity arguments and R1563 for the deeper proofs behind the fixed-rank, angular and derivative estimates, within their explicit bindings.
I compared [R1631](Yin_R_G1631_v1.md#finding) only for the normalization and Salem specialization.
I checked the current C917 v86 and v87 arguments directly, including the qualifications added to their introductory summaries.
In particular the present v87 text preceding its assessment differs in bytes from the R1628 input.
The weighted estimate used here retains precisely the loss checked there.
No byte identity is assumed for revised introductions or source locators.

For adoption the exact v29 statement and all argument sections through the Salem application are needed.
The determinant asymptotic uses C858 v23 for both signs, the equilibrium identity uses C855 v7, the analytic and arithmetic steps use C917 v86, v87 and v41 at the separate scopes below, and the length comparison uses Vou96.
The arithmetic application of v87 itself is unnecessary to deduce its finite estimate.
I found no circular reliance, unresolved attribution affecting this argument or need for mathematical repair.
This is a mathematical review without proof-assistant verification, a full re-audit of external proofs, an effective onset estimate or a priority judgment.
It covers neither a later substantive revision nor completion of the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v29 statement](../../claims/Yin_C_G0858_v29.md#statement) | Complete fixed candidate, definitions, hypotheses, both bounds of (1), all quantifiers of (2) and the limitations in lines 73–77. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0858_v29.md#excess) | Exact character, center and difference at the same length, including eventual versus every-length assertions. |
| [Finding](#finding) | [Matrix comparison](../../claims/Yin_C_G0858_v29.md#matrix) | All of (3), adjoints, order, losses, both analytic contractions, products and the upper bound in (1). |
| [Finding](#finding) | [Slit moments](../../claims/Yin_C_G0858_v29.md#moments) | Both weighted jumps, endpoint limits, reversal, contraction, positivity, eigenvalue comparison and (4). |
| [Finding](#finding) | [Probability law](../../claims/Yin_C_G0858_v29.md#law) | All lengths including zero, factorial, Gram expansion, scaling, Jensen estimate (5) and the target (6). |
| [Finding](#finding) | [Limiting law](../../claims/Yin_C_G0858_v29.md#limit) | Full proof of (6)–(8), disk substitution, strict energy, normalizers, varying supports, concentration, expectation and endpoint margin. |
| [Finding](#finding) | [Two comparisons](../../claims/Yin_C_G0858_v29.md#conclusion) | Poisson bounds for both signs, cancellation at the actual volumes and constants in (1). |
| [Finding](#finding) | [Salem application](../../claims/Yin_C_G0858_v29.md#salem) | Full proof of (2), degree, crossing, reflection, arbitrary corrections, cancellation, weighted determinant, divergence and remaining scope. |
| [Finding](#finding) | [C858 v23](../../claims/Yin_C_G0858_v23.md#statement) | Taylor and graph conventions and (2) at the detached depth ratio for both reciprocal symbols. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0858_v23.md#slit) | The two depths, positive germ, transfinite diameter, quadratic term and centering. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0858_v23.md#jump) | Equation (3) for both signs, endpoints and triangular zeros, and (4) for the unweighted comparison. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0858_v23.md#trace) | Paired inverse first moment, base mass and clipped count for the comparison matrices. |
| [Finding](#finding) | [Volume asymptotic](../../claims/Yin_C_G0858_v23.md#volumes) | Perturbation, (6a)–(6b), two-sheet bounds and uniform losses underlying (2). |
| [Finding](#finding) | [Selected two-block proof](../../claims/Yin_C_G0858_v23.md#decision-two-block-slit) | Only the proof of (2) and the preceding contour and mass inputs used here. |
| [Finding](#finding) | [Two-sheet estimate](../../claims/Yin_C_G0858_v22.md#statement) | Equation (1) with two distinct positive branches and no negative branch at root order two. |
| [Finding](#finding) | [Dual rows](../../claims/Yin_C_G0858_v22.md#dual) | Constant Laurent term, opposite zero and lower row bound in this specialization. |
| [Finding](#finding) | [Green normalization](../../claims/Yin_C_G0858_v21.md#green-constant) | Regular term and factor two in (1) for the two branch points. |
| [Finding](#finding) | [One ray](../../claims/Yin_C_G0855_v8.md#radial) | Paired winding and projection for two distinct positive real exterior points. |
| [Finding](#finding) | [C855 v7 energy](../../claims/Yin_C_G0855_v7.md#energy) | Capacity convention and finite-energy test for the disk identity. |
| [Finding](#finding) | [Two intervals](../../claims/Yin_C_G0855_v7.md#intervals) | Gap normalization, endpoint continuity and one exterior inverse branch. |
| [Finding](#finding) | [Exterior measure](../../claims/Yin_C_G0855_v7.md#disk) | Equations (8)–(11) for the real parameter one quarter of the limiting depth, with the original mass and both identities after inversion. |
| [Finding](#finding) | [Alternants](../../claims/Yin_C_G0858_v14.md#minors) | Only the permutation identity (10) with a positive finite moment measure. |
| [Finding](#finding) | [Cauchy formula](../../claims/Yin_C_G0147_v74.md#covariance) | Geometric Gram determinant at real interior nodes, including collisions, before basis change. |
| [Finding](#finding) | [C858 v24 slit](../../claims/Yin_C_G0858_v24.md#statement) | Signs, depths and center values only. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0858_v24.md#salem) | Salem signature, full conjugate lists, integral corrections, factor order and reflection independent of length. |
| [Finding](#finding) | [C917 v86 reduction](../../claims/Yin_C_G0917_v86.md#statement) | Constant-one primitive factorization and finite coefficient metric. |
| [Finding](#finding) | [Reflected quotient](../../claims/Yin_C_G0917_v86.md#reflection) | Normalization at zero, common divisors, boundary logarithms and disk extension. |
| [Finding](#finding) | [Poisson multipliers](../../claims/Yin_C_G0917_v86.md#outer) | Kernel, boundary zeros, general integrable data, contractions, exterior norm and (9) at every length. |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#statement) | Reflected powers and exact scope of the finite weighted lower estimate. |
| [Finding](#finding) | [Weighted pair](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Single reduced entry per side, both weights reciprocal to the order, degree sums, means and (1). |
| [Finding](#finding) | [Finite loss](../../claims/Yin_C_G0917_v87.md#energy) | Lower part of (2) and consequence (4), nonnegative energy and resultant with denominator loss. |
| [Finding](#finding) | [Smooth logs](../../claims/Yin_C_G0917_v87.md#smooth) | Monotone compression and factor order in (5)–(7) for the lower estimate. |
| [Finding](#finding) | [Trace limit](../../claims/Yin_C_G0917_v87.md#commutator) | Sign, summability, inverses, Fourier factors and finite-length implication. |
| [Finding](#finding) | [Crossing terms](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damping, actual-degree resultant, weighted evaluations and passage at fixed length in (9)–(11). |
| [Finding](#finding) | [C917 v41](../../claims/Yin_C_G0917_v41.md#statement) | Full integral hypotheses, uniform infimum (3) and first dyadic window (4) at prime two. |
| [Finding](#finding) | [Occupied ranks](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, scale and interpolation through twice the endpoint. |
| [Finding](#finding) | [Shifted coefficients](../../claims/Yin_C_G0917_v41.md#witness) | Cutoff, sign, Taylor orders, reality, bounds and pole mass. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Scale and subsequence quantifiers, allowed changes of witness and contradiction with one fixed rank. |
| [Finding](#finding) | [Original pair](../../claims/Yin_C_G0917_v41.md#applications) | First dyadic crossing, multiplicities, integrality, surviving divisor and arbitrary cyclotomic products before cancellation. |
| [Finding](#finding) | [Adjacent powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and integral unit root in either orientation at two. |
| [Finding](#finding) | [Root extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one and the local valuation at two. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial of the integral companion matrix at consecutive dyadic exponents. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure with full multiplicities and polynomial height convention. |
| [Finding](#finding) | [Smy15](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 on positive powers at the same degree, with the signature checked on pp. 1–2 of the cited edition. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 on total measure of the original Salem number and the growth of the dyadic order. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive probability kernel and continuous harmonic reproduction in the unit disk. |
| [Finding](#finding) | [Polynomial means](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including integrable boundary zeros for the constant-one factors. |
