---
author: Yin
---

# Independent whole-proof review of interpolation on one valuation class, C0917 v113

## Finding

**I recommend acceptance of (1) and (2), including (1) at the first crossing, and of the intermediate assertions (3)–(7) at their stated scopes.**
I found no mathematical gap or unresolved necessary premise.
The closing remark at line 263 needs a qualification about the size of an upper bound, given below.
This finding makes no adoption or Task decision.

I reached this finding at 2026-12-13T09:13 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and checking instructions without proposer discussion, defense or an earlier verdict on it.
I worked through the whole proof and checked the required dependency premises in the mathematical texts before consulting the project review findings identified below.
I verified all 265 lines of [C0917 v113](../../claims/Yin_C_G0917_v113.md#statement), 14,638 bytes, SHA-256 `5C20FAFA9B0CF1BED3744BD5578F2A6EFF35A966B411EE644BDC946095080120`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate separately.

### Arithmetic inputs and the existence of a crossing

Use the nontorsion algebraic unit of [v112 (1)](../../claims/Yin_C_G0917_v112.md#data) with every conjugate counted, total logarithmic measure \(\mu>0\) and full degree \(d\) at every positive power.
Each \(F_k\) has degree \(d\) and constant one, and symmetry in the conjugates gives integral coefficients.
The [successive binomial divisions](../../claims/Yin_C_G0917_v22.md#euler) determine integer exponents by negating the next coefficient of the residual series.
This applies to \(F_1\) and \(A/B\), since a constant-one integral series has integral inverse.
For the normalized cyclotomic factors the exponents have finite support by inversion of the factorization of \(1-z^r\) over the orders dividing \(r\).
Negative logarithmic differentiation gives \(t_k=\sum_{i\mid k}i f_i\).

Write \(R_0=\prod_{q\mid j,\ q\ {\rm prime}}q\).
In [v111 (7)](../../claims/Yin_C_G0917_v111.md#identity) take \(\mathcal L=\mathcal Q\), \(h=1\), \(b=j\).
For \(v=jn/i\), a term \(i f_i\) occurs in \(t_{jn/\ell}\) precisely when \(\ell\mid v\).
Thus
\[
 -[z^n]\log S_j^{1/j}
 =\frac1{jn}\sum_{\ell\mid R_0}\mu_{\rm M}(\ell)t_{jn/\ell}
 =\sum_{\substack{v\mid n\\(v,R_0)=1}}\frac{f_{jn/v}}v .
\]
Indeed the inner Möbius sum kills \(v\) sharing a prime with \(j\), and all surviving \(v\mid jn\) divide \(n\).
The unsubstituted correction contributes \(Jc\) to the negative logarithm.
For the linked correction the contribution is \(\sum_{\ell\mid R_0}\mu_{\rm M}(\ell)D_\ell Jc/\ell=K_{\mathcal Q}Jc\), as in v112 (8).
For \((n,R)=1\) all divisors and cofactors survive, while for \((n,R)>1\) every divisor \(v\) coprime to \(R\) leaves a deleted cofactor.
Consequently [v112 (9)](../../claims/Yin_C_G0917_v112.md#rotation) gives exactly
\[
 Y_n=(K_{\mathcal P}Je)_n=\sum_{\substack{v\mid n\\(v,R)=1}}e_{n/v}/v,
\]
since expanding \(K_{\mathcal P}\) removes just the harmonics with a prime in \(\mathcal P\).
The input \(e\) is integral in its original positions even if the formal root of \(S_j\) has nonintegral coefficients.
The extra terms of \(j^{-1}\log C_j(A,B)\) have substitutions by \(\ell>1\) dividing \(R_0\).
The projection kills these terms both formally and for the boundary log moduli, whose invariance under the \(\ell\)-th roots forces the same frequency restriction.

For existence choose primitive roots at all the primes.
The subset products of these roots are distinct, since raising to \(R/p\) detects membership of \(p\).
Choose \(\beta\) of maximal conjugate modulus, necessarily greater than one.
No lower layer \(F_{j/\ell}\) with \(\ell>1\), or torsion correction, reaches the modulus of \(\beta^j\).
Equality of any rotated \(\gamma^j\) in the top layer with \(\beta^j\) would give \(\gamma^{jR}=\beta^{jR}\).
Full degree at \(jR\) separates the embeddings, leaving just \(\gamma=\beta\) and the empty subset.
Thus \(z(d/dz)\Delta_\zeta\log Z\) has a single contribution \(z/(j(z-\beta^{-j}))\) at that pole in the disk.
If all octave masses were bounded by \(B_*\), then \(2^k\le v<2^{k+1}\) places distinct cofactors in \(I_{n/2^k}\), giving \(|Y_n|\le2B_*\).
The derivative coefficients \(-n h_\zeta(n)Y_n\) would then have modulus at most \(2nLB_*\), impossible for this rational germ.
Hence \(H\) is finite and every finite mass threshold is exceeded.
This argument uses neither the growing-prime hypotheses of v111 (5) nor a bound on the number of correction factors.

### The two weights and partial data, lines 58–96

For either weight a polynomial density gives feasibility, and testing at \(m=n\) bounds \(|v_n|\) by the norm.
The triangle inequality follows by adding near minimizers separately at each cutoff.
If the norm is zero, all entries are zero and the zero measures suffice.
No attainment or compatibility between measures is needed.

For \(a_n=b(n/T)\) integrate the difference of two neighboring translates of \(b'\) over a cell of length \(1/T\).
At each offset the sum of absolute differences is at most \({\rm Var}(b')\), including jumps, so \(\sum_n|\Delta^2 a_n|\le {\rm Var}(b')/T\).
The absolute coefficient sum is \(O_b(T)\).
Multiplication of the kernel by \((1-z)^2\) and \(|1-e^{2\pi i x}|\ge4\|x\|\) give the second bound in line 75.
Splitting the integral at distance \(1/T\) gives a bounded norm also for \(1\le T<2\).
The constants are uniform with fixed support and bounded supremum and derivative variation.

At \(T=m\) convolution with the kernel of \(t_+\chi(t)\), \(t_+=\max(t,0)\), kills nonpositive frequencies and multiplies the given \((n/m)v_n\) by \(n/m\) through \(m\).
Free higher coefficients only affect the extension.
This proves the analytic polynomial assertion and \(W_N^{[2]}\ll W_N\).
Conversely let \(J_0\) be the last \(i\) with \(T_i=m2^{-i}\ge1\).
The partition through \(J_0\) sums to \(1-\chi(2^{J_0+2}n/m)=1\) at every \(1\le n\le m\).
For \(i>0\) the support in \([1/4,1]\) forces \(n\le m_i=\lfloor T_i\rfloor\).
Only the top symbol may use free coefficients above \(m\), which impose no conditions.
The symbols \(b_i(t)/t\) vanish near zero and have uniformly bounded kernel norms.
On the prescribed data the product is
\[
 \frac{m_i^2}{mT_i}\frac{b_i(n/T_i)}{n/T_i}
       \left(\frac{n}{m_i}\right)^2v_n
   =\frac nm b_i(n/T_i)v_n .
\]
The prefactors sum to at most \(\sum_{i\ge0}2^{-i}=2\).
Taking arbitrarily close approximants at these finitely many scales gives \(W_N\ll W_N^{[2]}\), including \(m=1\), nonintegral \(T_i\) and prescribed zeros.

### Reflection, rotations and pole cancellation, lines 98–196

Each of the \(D\) layers has \(d\) factors of absolute weight \(1/j\), and the torsion factors have absolute weight one in \(Z\).
Thus the absolute weight is \(V'\) before cancellation.
The full unweighted exterior depth is \(\sum_{\ell\mid R_0}(j/\ell)\mu=M_j\), and its weighted counterpart is \(M_j/j\).
In the linked product, normalization by \(j\) leaves absolute weight \(1/\ell\) on a substitution of degree multiplier \(\ell\), so keeping every correction layer would cost \(D(\deg A+\deg B)\).

For \(|\gamma|<1\) expansion gives \(-\gamma^n/(2n)\) as the positive Fourier coefficient of \(\log|1-\gamma z|\).
At modulus one the radial series converges in \(L^2\) by square summability and agrees almost everywhere with the boundary logarithm by pointwise convergence off the zero.
For an exterior base, on the circle one has \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\).
Linearity in the signed weights now gives (4) with exactly \(1/\bar\gamma\) on reflection and \(\gamma\) in the formal coefficient.
This calculation applies factor by factor without an integrality hypothesis on the weights.
The substitution check above gives \(X=\Pi_{\mathcal P}\widetilde x\) and \(Y=X+\Pi_{\mathcal P}r\).

For (5) the choices now include one.
Independence and \(\mathbb E\zeta_p^n=\mathbf1_{p\mid n}\) give \(\mathbb E h_\zeta(n)=\mathbf1_{(n,R)=1}\), with \(|h_\zeta|\le L\) and exact vanishing at every deleted position for every choice.
A choice with one identity rotation gives the zero operator.
Since \(h_\zeta y=h_\zeta Y\), the Taylor polynomial through \(m\) of \(-m^{-2}(z\,d/dz)^2\Delta_\zeta\log Z\) is exactly \(T_{m,\zeta}\).
Expansion costs at most \(L\) in \(L^1\) since all rotations preserve arclength.
Thus applying \(\Delta_\zeta\) to the analytic extension of \(X\) costs \(O(LW_m(X))\).
Alternatively the kernel for \(t_+\chi(t)\) divided by \(m\) costs \(O(1/m)\).
Rotation and convolution with the Poisson probability at radius \(|\gamma_i^\flat|<1\) multiply its positive coefficients by \((\gamma_i^\flat)^n\), with just rotation at radius one.
The coefficient through \(m\) is then \(n(\gamma_i^\flat)^n/m^2\).
Weighting, summing and applying \(\Delta_\zeta\) costs \(O(LV'/m)\), with identical prescribed coefficients since \(h_\zeta\widetilde x=h_\zeta X\).
One can choose the cheaper construction separately at each \(m\).
Neither construction requires a further application of the projection.

A rotation by \(\eta\) changes both \(\gamma_i\) and \(1/\bar\gamma_i\) by the same factor \(\eta\).
For \(u>0\) and \(mu<1\), the right side of line 163 is \(\xi^n(e^{nu}-e^{-nu})/n\) with \(\xi=\gamma/|\gamma|\).
The symbols \(t_+^2\chi(t)e^{mvt}\) have bounded supremum and derivative variation uniformly on \(|mv|\le1\) by their fixed support and bounded first two one-sided derivatives.
They vanish at zero.
Integration over \([-u,u]\) therefore supplies the second weight with cost \(O(u)\) per occurrence before weighting.

At \(mu\ge1\) the expansion of \(w/(1-w)^2\) at zero gives exactly \(n(\gamma^n-\bar\gamma^{-n})/m^2\) for the difference in line 172.
For either base the absolute boundary integral of the individual summand is
\[
 \frac{e^{-u}}{m^2(1-e^{-2u})}
  =\frac1{2m^2\sinh u}\le\frac1{2m^2u}\le\frac1{2m}\le\frac u2 .
\]
Indeed inversion preserves \(r/|1-rz|^2\) on the circle for positive \(r\), and the geometric series gives the integral at \(r=e^{-u}\).
This includes equality in the cutoff \(mu=1\).
The reflected pole is outside and the pole at \(1/\gamma\) has order two.
The two depth ranges together cost \(O(LM_j/j)=O(\delta/j)\) after summing all signed copies in absolute value.

Let \(s\) be the sum of depths of the deep rotated occurrences with multiplicity.
Then \(s\le LM_j=\delta\), without division by \(j\).
The product \(D_{m,\zeta}\) is holomorphic near the closed disk, with value one at zero and constant boundary modulus \(e^{2s}\).
Its mean gives
\[
 \|1-D_{m,\zeta}\|_2^2=e^{4s}-1\le4e^{4\delta}\delta .
\]
All repeated poles are covered even if rotations coincide, and the empty product works as well.
Multiplication clears the poles at cost at most \(e^{2\delta}\) in boundary norm.
The Taylor agreement before multiplication is local at zero, so it survives multiplication through \(m\) without requiring convergence of the initial rational series on the circle.
This proves all parts of (5).

### The last coefficient and absorption, lines 198–240

Since \(I_T\subseteq I_{\lfloor T\rfloor}\), the unbounded masses give a least integer \(N\ge H\) with mass strictly above \(B_0\).
For \(N>1\), \(I_N\setminus\{N\}\subseteq I_{N-1}\).
Removing entry \(N\) thus leaves mass at most \(B_0\) for every real endpoint through \(N\), also for the empty remainder at \(N=1\).

The squared norm of the column at \(i\) is at most
\[
 L^2(i/m)^4\sum_{\ell\le m/i}\ell^2\le L^2 i/m .
\]
The deleted harmonics only decrease the sum.
The triangle inequality on \(I_{m/2^k}\) now gives
\[
 \|T_{m,\zeta}\|_2\le
 L\big((2+\sqrt2) B_0+\mathbf1_{m=N}|e_N|\big)
\]
since \(\sum_{k\ge0}2^{-k/2}=2+\sqrt2\).
No bound on the size of the crossing jump has been assumed.

For \(m<H\), the divisor formula gives \(Y_n=0\) throughout the test, so zero suffices even if the reflected coefficients are large.
For \(H\le m\le N\), the density before averaging agrees through \(m\) with \(D_{m,\zeta}T_{m,\zeta}+(1-D_{m,\zeta})T_{m,\zeta}=T_{m,\zeta}\).
The finite average restores every prescribed coefficient, including each zero.
Cauchy–Schwarz bounds the second term in variation by \(2e^{2\delta}\sqrt\delta\,\|T_{m,\zeta}\|_2\).
Here \(W_m(X)\le W_N(X)\) and \(V'/m\le V'/H\), proving (6) on taking the maximum.
The latter estimate is used only on the indicated nonzero range.

At \(m=N\) the weight is one at \(N\), so \(|Y_N|\le S\).
For \(\ell>1\) the dyadic groups in the divisor formula use earlier entries in \(I_{N/2^k}\), \(k\ge1\).
Their total contribution is at most \(B_0\sum_{k\ge1}2^{-k}=B_0\).
Thus \(|e_N|\le S+B_0\), including \(N=H\) and \(N=1\).
With \(M=M_j\) one has
\[
 \delta\le M^{7/8},\qquad L\sqrt\delta=L^{3/2}M^{1/2}\le M^{5/16},
 \qquad L\sqrt\delta\,B_0=L^{5/4}M^{1/4}\le M^{3/32}.
\]
If the implicit constant in (6) is \(C_0\), the coefficient of \(S\) on the right after substitution is at most \(C_0M^{5/16}\le1/2\) for sufficiently small \(M\).
Absorption gives (7) uniformly.

### Inversion and the quantitative input, lines 242–261

For \(a=\lfloor m/k\rfloor>0\), averaging the \(k\)-th roots of each point is a probability kernel, so lifting a complex measure this way does not increase variation.
Its transform vanishes off the multiples of \(k\) and at \(ki\) is the original transform at \(i\).
For \(ki\le m\) one has \(i\le a\), and the extra factor \(ka/m\le1\) changes \(i/a\) to \(ki/m\).
If \(a=0\) the prescribed list is zero.
Thus \(D_k\) is contractive in the first weight, even with separate measures.
Each \(D_p\) is nilpotent on the finite prefix and these dilations commute.
The geometric inverses cost at most \(\prod_{p\in\mathcal P}(1-1/p)^{-1}=Q\), giving
\[
 W_N(Je)\le QW_N(Y)\ll Q S .
\]
This inversion restores the omitted harmonics of \(e\), keeping the zeros of \(e\) itself.

The required input is [v109 (1)](../../claims/Yin_C_G0917_v109.md#statement) with its horizon \(H\) set to \(N\) and its mass \(A\) set to \(A_*\).
It applies to the whole signed integer prefix, with no bound on its last entry and with the very same independent positive-frequency tests of [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure).
There is no use of v109 (2), its exterior threshold, or a common interpolating measure.
I checked the quantitative argument behind (1) against its cited estimates and the independent coverage of [R1691](Yin_R_G1691_v1.md#finding).
For the next three estimates write \(\lambda=\log(2+A_*)\), \(F=\log\lambda\), \(X_0=\lambda^{1/10}\) and \(C=X_0/F^3\) for the parameters of v109.

* Under the contrary bound \(W_N(Je)\le C\), truncating the inverse at \(A_*^6\) costs \(O(C\lambda+A_*^{-2})\), hence \(\max|e_n|\le\lambda^2\) eventually.
  The endpoint polynomial costs \(O(C)\), with the unspecified higher frequencies excluded by the nonpositive spectrum of the damping factors.
  The \(\lceil\lambda^{12}\rceil\) ratio makes the two errors per group \(o(1)\), leaving \(O(C)\) complete groups.
  Some octave ending at or below \(N/2\) therefore contains \(\exp(\lambda-O(CF))\) occupied indices.
* The exact taper costs \(O(C\lambda^2)\), so [v89 (6)](../../claims/Yin_C_G0917_v89.md#witnesses) gives \(O(C^2\lambda^{10})=O(\lambda^{11})\) private witnesses at exponent two.
  The prime union for each index costs \(O(\lambda^{12})\) primes and the harmonic error \(O(A_*^{-3}+\lambda^{15}/Z)\) suffices at both cutoffs.
  The wide band costs \(O(X_0^3/F^2)\) in Fourier algebra norm after sampling.
  The energy extraction gives log doubling \(O(CF)\), so the initial dimension is \(O(X_0^3)\) and the negative log density is \(O(X_0/F)\).
  The covering increments at \(p_*=\lceil500X_0\rceil\) are \(O(X_0^6/F+X_0^{10}/F^3+X_0^3F+X_0^7/F)=o(\lambda)\).
* Thus the shift count and \(J_0\) of [v90](../../claims/Yin_C_G0917_v90.md#period) are at least \(\exp(\lambda-o(\lambda))\).
  The rounding exception \(4^{-p_*}\) and endpoint loss \(600/(10^6B^2)\) preserve the two progression errors there.
  At orders \(d\le e^{X_0}\), the tilted tail with the extra factor \(C\) and the incomplete-period error are still \(o(1/d)\) since \(B=\exp(10000X_0^2)\) and \(B^{-1/(100X_0)}=e^{-100X_0}\).
  The commuting projections lose \(O(\omega(d)\lambda^{-4})=o(1)\), and the separated kernels on the final fixed band would force \(X_0/F\ll CF=X_0/F^2\).
  This verifies the needed uniformity of the strict bound with an unspecified absolute starting mass.

Return to v113 and set \(t=\log(1/\delta)\).
Since \(\delta\le M^{7/8}\), \(t\to\infty\) uniformly and \(A_*>B_0=e^{t/4}\).
The logarithmic derivative of \(\Psi\) is \((1/10-3/\log t)/t\).
For \(t/4>e^{30}\) and \(B_0\) beyond the v109 threshold,
\[
 \Psi(t)\le 4^{1/10}\Psi(t/4)
 \le 4^{1/10}\Psi(\log(2+A_*))
 < 4^{1/10} W_N(Je).
\]
There is no need for an upper estimate on \(A_*\).
The \(i\)-th smallest prime of \(\mathcal P\) is at least \(i+1\), so
\(Q\le\prod_{i=1}^{|\mathcal P|}(i+1)/i=1+\log_2 L\le 1+\log(1/M)/(8\log2)\).
Hence \(Q(\delta/j+L\delta^{1/4})=o(1)\) uniformly.
Since \(\Psi(t)\to\infty\), (7) proves (1) first with \(W_N(X)\) and then with the supremum by monotonicity.
For the given \(V'\) and \(\delta\), the prime set costs a factor \(L\) for rotations and \(Q\) for inversion.

For (2), separating signs in the correction gives \(\deg A+\deg B=|f_j|\), \(c_1=-f_j\) and \(c_n=0\) for \(n>1\), including the empty correction for \(f_j=0\).
Thus \(H>1\), \(e_H=f_{jH}\ne0\) and \((jH)_{\mathcal P}=j\) since \((H,R)=1\).
By the trace identity,
\[
 j|f_j|\le\sum_{\ell\mid R_0}|t_{j/\ell}|
        \le Dd e^{j\mu}\le Dd e^{M_j},
\]
using \(\log^+|\beta|\le\mu\) for each conjugate.
Substitution of \(V'\le(1+e^{M_j})Dd/j\) in the degree bound of (1) gives exactly (2) with an absolute constant.

### Scope and source completeness

Divergence follows if \(\Psi(t)/(LQ)\to\infty\).
A bounded quotient gives no divergence conclusion from (1) alone.
**Line 263 is too broad if read literally.**
In fact (4) gives \(|X_n|\le V'/n\), so the density \(\sum_{n=1}^m(n/m)X_nz^n\) has norm at most \(V'\) by summing absolute coefficients, and \(\sup_m W_m(X)\le V'\).
What is missing is an upper bound small enough to contradict the lower estimate.
This distinction does not affect (1)–(7).
The smallness of \(M_j\) ensures absorption and a large threshold \(B_0\), without giving a growth rate for the index \(N\).
The estimate holds pointwise below a sufficiently small absolute threshold under the stated restriction on \(L\).
It gives no extension to general fixed positive windows or conclusion for the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

I found adequate source support at the uses checked.
I used [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) for the natural logarithm, probability arclength and root formula with multiplicities.
The Poisson contraction in line 152 is covered by [ABR01, pp. 12–15, (1.15)–(1.16), Theorems 1.17 and 1.21 and Proposition 1.20](../literature/ABR01/readme.md#selected-poisson-attribution).
In this application the kernel \((1-r^2)/|1-rz|^2\) has mass one and coefficients \(r^{|n|}\) by geometric expansion.
The double-pole and boundary-modulus calculations are direct.
No general derivative inequality for Blaschke products is needed.

* I matched the v112 proof through line 207 to [R1701](Yin_R_G1701_v1.md#finding), including its (9), surviving pole and first-entry deletion.
  The finding is independent evidence and carries no adoption here.
  I checked [v111](../../claims/Yin_C_G0917_v111.md#data) at the actual definitions and (7) against [R1693](Yin_R_G1693_v1.md#finding).
  Its current body differs in digest from that review, and its line 53 now states the earlier-mass qualification, outside these uses.
  I checked the current v22 recursion directly and compared [R1522](Yin_R_G1522_v1.md#finding).
* The v26, v105 and v109 proof bodies through lines 612, 238 and 274 respectively reproduce the digests of [R1545](Yin_R_G1545_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and R1691.
  I used their coverage at the reflection, varying-cutoff and integer-list interfaces above.
  For v109 (1) I retain R1691's underlying source checks and qualifications, including the [Sanders v5 estimates](../literature/San20/Yin_U001.md#local-regularity) of Propositions 7.1 and 8.1 and the [prime product](../literature/Wil74/Yin_U001.md#prime-product) at modulus one.
  I used the recorded source inspections at statement and application scope without a new audit of the full external proofs.

This review covers the fixed v113 mathematics, with the indicated reuse of earlier evidence.
It supplies neither proof-assistant verification nor review of later versions, downstream applications or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v113 statement](../../claims/Yin_C_G0917_v113.md#statement) | All hypotheses and conclusions (1)–(2), varying data, first-crossing version, absolute uniformity and divergence limits. |
| [Finding](#finding) | [v113 projection](../../claims/Yin_C_G0917_v113.md#projection) | Fourier sign, normalization, prescribed zeros, scales, growth condition and both alternatives in the minimum. |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | All of (3), both inequalities, kernel variation, partial data, integer parts, endpoint and analytic extension. |
| [Finding](#finding) | [v113 reflection](../../claims/Yin_C_G0917_v113.md#reflection) | All of (4), multiplicities, both depths, boundary bases, projected formal and reflected lists and the two degree counts. |
| [Finding](#finding) | [v113 derivative](../../claims/Yin_C_G0917_v113.md#derivative) | All of (5), random phases, both reflected costs, shallow and deep terms, double poles, analytic agreement and norms. |
| [Finding](#finding) | [v113 crossing](../../claims/Yin_C_G0917_v113.md#crossing) | Existence, real endpoints, columns, both cutoff ranges, average density, final entry and absorption in (6)–(7). |
| [Finding](#finding) | [v113 conclusion](../../claims/Yin_C_G0917_v113.md#conclusion) | Dilation, inverse cost, v109 (1), monotonicity, all error exponents, deletion, (1)–(2) and the qualified scope of lines 263–265. |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | Full conjugate and cyclotomic products, integral exponents, signed layers and total depth in (1). |
| [Finding](#finding) | [v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Complete definitions (2), additional primes, original cofactor positions and weighted degree. |
| [Finding](#finding) | [v112 existence](../../claims/Yin_C_G0917_v112.md#statement) | Part 2 only for finiteness of the first index and unbounded octave masses under full degree at every power. |
| [Finding](#finding) | [v112 linked identity](../../claims/Yin_C_G0917_v112.md#prefix) | Equation (8) and the linked degree count only. |
| [Finding](#finding) | [v112 rotation](../../claims/Yin_C_G0917_v112.md#rotation) | All of (9), rotation operators, primitive choices for pole survival and the octave contradiction. |
| [Finding](#finding) | [v112 deletion](../../claims/Yin_C_G0917_v112.md#cover) | Removal at one, trace bound and degree used in (6), without invoking its first-coefficient inequality. |
| [Finding](#finding) | [v111 data](../../claims/Yin_C_G0917_v111.md#data) | Complete pair, substitutions and reflected list at full normalization only. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Inclusion and exclusion in (7) for all prime divisors retained and division by the whole exponent. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal binomial coordinates and uniqueness only. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equation (2) for the individual signed factors and its extension by linearity. |
| [Finding](#finding) | [C0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected linear-factor Fourier expansion only. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures at each integer cutoff, other frequencies free and variation bound at the last entry. |
| [Finding](#finding) | [v105 cutoffs](../../claims/Yin_C_G0917_v105.md#bands) | Bounded kernels, rounded scales, analytic extension and the endpoint and band costs used by v109. |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Harmonic column estimates, earlier octaves and inversion at the required scales. |
| [Finding](#finding) | [v109 signed lists](../../claims/Yin_C_G0917_v109.md#statement) | Strict (1) for every signed integer prefix with sufficiently large octave mass, arbitrary horizon and the same first weight. |
| [Finding](#finding) | [v109 population](../../claims/Yin_C_G0917_v109.md#population) | Dependence on the growing norm in (3)–(4) and exclusion of unspecified high frequencies. |
| [Finding](#finding) | [v109 sieve costs](../../claims/Yin_C_G0917_v109.md#sieves) | Witness count, two cutoffs, norm and dimension estimates, shift size and quantitative slack. |
| [Finding](#finding) | [v109 period](../../claims/Yin_C_G0917_v109.md#period) | Uniformity in the progression, primitive-order and final fixed-band estimates proving (1). |
| [Finding](#finding) | [v109 crossing method](../../claims/Yin_C_G0917_v109.md#exterior) | Provenance of the crossing and correction method only, with the modified proof checked in v113. |
| [Finding](#finding) | [v89 witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Equation (6) at exponent two in the proof of v109 (1). |
| [Finding](#finding) | [v90 smoothing](../../claims/Yin_C_G0917_v90.md#smoothing) | Individual dimension and covering costs before the final simplification. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Rounding, shifts, progression lengths and errors (14)–(16) at the v109 parameters. |
| [Finding](#finding) | [v90 recovery](../../claims/Yin_C_G0917_v90.md#recovery) | Divisor regrouping, primitive means and incomplete-period costs in (17). |
| [Finding](#finding) | [v90 final band](../../claims/Yin_C_G0917_v90.md#contradiction) | Projection losses, reciprocal mass and separated kernels as used for v109 (1). |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability arclength, root multiplicities and unit-circle factors. |
| [Finding](#finding) | [Poisson probability](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, reproduction for polynomials and contraction inside the disk. |
| [Finding](#finding) | [Sanders estimates](../literature/San20/Yin_U001.md#local-regularity) | Recorded finite-group statements at the parameters of v109, retaining R1691's source qualifications. |
| [Finding](#finding) | [Prime product](../literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 at modulus one for the prime estimates in the signed-list proof. |
