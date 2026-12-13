---
author: Yin
---

# Independent review of the finite Euler prefix with an additional exterior list

<a id="finding"></a>
## Whole-proof finding on C0917 v95

**I recommend acceptance of (2) and the stated infinite-list consequence under exactly the hypotheses of [v95](../../claims/Yin_C_G0917_v95.md#statement).**
I found no mathematical gap or unresolved necessary premise.
The locator at line 84 needs a minor correction described below.
This finding makes no adoption or Task decision.

At 2026-12-13T04:50 UTC I completed this review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed assignment without proposer discussion, defense or a prior verdict on v95.
I read the statement, proof, necessary dependency arguments and source material and formed my findings before consulting the earlier project review findings.
The v38 decision was visible after its proof during that reading.
I checked the actual algebra independently.
The later comparisons and source checks below concern the indicated scopes only.
The input is the complete working text of `mathematics/claims/Yin_C_G0917_v95.md`, lines 1–435, 25,757 bytes, SHA-256 `E5960B7A24F89598549C66CF3C9748124D04DBE5077F22F937DA2E9417C47F96`.

### Scope and quantifiers

The data are indexed by positive integers.
Both signs of a Fourier frequency occur in real even interpolation.
There is no assertion on a freely specified bi-infinite sequence of integers.
Indeed one could append arbitrary negative-index data to the zero positive list with empty exterior lists and zero measure without affecting (1).
The finite endpoint is inclusive, with the integer part of \(H-AH/\log b\) understood and an empty sum allowed.
The proof gives no bound on the omitted tail in an individual finite input.

The depths are summed over labels, including coincidences, zero auxiliary weights and cancellations.
A negative main label means \(\epsilon_j=-1\).
The proof pulls back the exceptional sets by a common power within each input and needs neither injectivity on labels nor a uniform upper bound for that power.
The two warnings at lines 58–60 are genuine even under (1).
For example take \(H=\lceil(\log b)^2\rceil\), the zero list, zero measure and no main labels.
Use \(\lfloor H/\sqrt{\log b}\rfloor\) cancelling pairs of real auxiliary bases of depth \(2/H\) and weights \(1,-1\).
Then \(\delta\to0\), while \(b\delta\to\infty\) and the count divided by \(H/\log b\) tends to infinity.

Failure of the uniform assertion at fixed \(C,M_0\) permits \(A=K=i\), \(b_0=\lfloor e^{2i}\rfloor+1\) and \(\delta_0=1/i\) simultaneously.
Thus (15) is the correct sequence for contradiction.
All eventual estimates may discard a finite prefix to have \(\delta\le1\).
Only the fixed bound \(M=M_0+1\) is used for crude analytic estimates.
The strict pole threshold will use the actual depths.

### Interpolation, signs and fixed ranks (lines 63–121)

In [v29](../../claims/Yin_C_G0917_v29.md#lists) the angle is that of \(\gamma\).
In v95 it is that of \(1/\gamma\), so the factor in the integral is \(e(-n\theta_j)\) and the point mass is at \(+\theta_j\).
For \(n>0\) the integral is \((e^{nu_j}-e^{-nu_j})/n\), unchanged by reversing \(n\) in the integrand.
For integer \(m\) the two modulations shift the Poisson coefficients to \(e^{-v|n\mp m|}\).
Their sum times \(e^{vm}\) gives the claimed identity even at \(|n|=m\).
Translation and summation over conjugate labels preserve reality and evenness.
The cost per label is at most \(2|w_j|(e^{mu_j}-1)/m\le 2|w_j|u_j e^{mu_j}\).
The two strict omission cutoffs give (3), including when a retained depth is exactly at threshold.

The factor here is \(-\gamma_j(z-z_j)/(1-\bar z_j z)\).
Its constant is one, its boundary modulus is \(e^{u_j}\), and \(\partial D_j/D_j\) on the circle is the positive Poisson kernel of integral one.
At zero the negative log derivative has coefficients \(\gamma_j^n-\bar\gamma_j^{-n}\) for \(n>0\).
The unsigned product over labels clears every interior pole even when several weights at one point combine to zero.
The sign in (4) consequently adds the exterior coefficients to those of the measure.
The sampled symbol \(t_+\eta(t)\) has bounded derivative variation, so the kernel has bounded absolute integral by two differences.
The other cost before multiplication is at most
\[
 \frac{J_m^I}{bm}+\frac{J_m^E}{m}
 \le \frac{10M_0}{b\log b}+\delta .
\]
This proves (4) with a fixed constant since multiplication costs at most \(e^M\).

The [harmonic column](../../claims/Yin_C_G0147_v130.md#coordinates) at index \(j\) has Fourier coefficients \(1/d\) at \(\pm dj\) for \(d\ge1\), zero elsewhere and squared norm \(2\sum_{d\ge1}d^{-2}\).
This follows by the radial logarithm in \(L^2\) and needs no polynomial quotient assumption.
Removing earlier columns leaves the divisor transform of the remaining integer list.
At its first occupied index \(m\), all lower coefficients vanish, so the coefficient of \(P_m\) there is exactly \(a_m\), with no division by a small number.
If the previous mass is \(W\), the new total is at most \(W+c(1+C+W)\) for a fixed \(c\).
Iteration gives (5) for every existing fixed rank.
Subtracting \(\sigma\) from the measure with density \(-2\sum_{j\le N}a_j\log|1-e(jx)|\) interpolates \(r_n\) through \(N\).
The interpolant cost may depend on \(T\).

### Smoothing and the first quarter (lines 123–186)

The new weights preclude a direct invocation of v29 (C).
For each occurrence the omitted dyadic scales form a terminal segment, so the sum of the symbols there is the low cutoff at its largest omitted scale.
Scales below one have no positive frequency and the telescoping needs no modulation by a nonintegral frequency.
For \(|v|m\le L\), two differences for the compact symbol cost \(O((1+L)^2 e^L)\), including the derivative jump for \(t_+\eta_0(t)e^{vmt}\).
For the shallow sum use both frequencies, subtract the constant and integrate over the symmetric interval of length \(2u_j\).
The main and extra costs are respectively \(O(M_0(1+\log b)^2 b^{-9/10})\) and \(O(\delta)\), with no factor for the number of bands.

A retained label contributes at most \(2u_j/L\) to the sum of reciprocal scales at threshold \(L\).
The two thresholds give precisely the bound \(20M_0/\log b+2\delta\) in (7).
On the positive band \(\eta_0=1\), and the coefficient of \(DZ_m\) at \(n\) uses \(Z_m\) only through order \(n\le m/2\).
The pole-cleared derivative therefore bounds \(\|T_m(DZ_m)\|_1\) by \(O(e^M J_m/m)\), using \(|w_j|\le1\).
For the commutator the single measure \(\omega\) of line 155 has mass \(O_T(1)\).
The omitted centered kernels are dominated per unit depth because \(|w_j|(1+L)^2e^L\) is bounded separately on each list.
Moving the center and summing the annuli gives the loss \((1+m\|x-y\|)^2\).
Five differences for the band symbol leave power three after this loss.
The integrated translation difference of \(D\) is at most \(2\pi e^M J_m\|t\|\), whose integral against \(m/(1+m\|t\|)^3\) is \(O_M(J_m/m)\).
The sum of these nonnegative errors before multiplication by \(\mathcal M\omega\) tends to zero in \(L^1\).
First bounding the maximal function outside a set of arbitrarily small measure by the weak estimate, then using (7), proves convergence of the product in measure.
The bound \(|D|\ge1\) works band by band even though \(D\) varies.
This proves (6).

On the set where the smoothed \(r\) exceeds one in modulus, Cauchy–Schwarz costs \(O(W_T)\) times the square root of its measure for the smoothed \(l\).
This tends to zero at each fixed \(T\).
Elsewhere the cost is at most one plus \(O(C)\), including deletion of the mean.
The resulting real even polynomial agrees exactly through \(\lfloor N/4\rfloor\), so v25 (7) gives a single \(K_0\) in (8) after a threshold depending on \(T\).
An empty first quarter costs zero.

### Finite interpolation inputs

I checked [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) and [its stability form (9)](../../claims/Yin_C_G0917_v25.md#approximation) for arbitrary finite integer lists, unrestricted mean and a measure allowed to change with the list.
The following are the operative checks on their [finite proof](../../claims/Yin_C_G0917_v25.md#finite), in its own notation.

* For cost \(H_0\) fix \(H=1+H_0\) and take \(L\) large with \(H\le L^{1/4}/(\log L)^3\).
  At the \(t=\lfloor e^{L/32}\rfloor\)-th occupied index the inverse-divisor tail beyond \(t^4\) costs at most \(2A/t\), by the quadratic norm bound \(2tA\) and distinct quotient indices.
  Absorbing it gives \(A\ll HL\).
  The full smooth cutoff of the measure minus its mean has norm \(O(H)\).
  The octave test has only positive frequencies and on the whole half-line through \(m\) the earlier columns cost \(O(A L\sqrt{t_{m/2}})\) in quadratic norm.
  The nonpositive damping spectrum in [C0147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) keeps the test frequencies at or below the last index of each block.
  The first block error is \(O(L^4/L^6)\), and a successor gives a damping error \(O((A+L^4)/L^6)\).
  The bounded telescoping test therefore allows \(O(H)\) full blocks.
  Counting the unfinished block and six integer halvings gives (5) of v25.
* The [two cutoffs](../../claims/Yin_C_G0147_v210.md#witnesses) act on the same polynomial.
  On the plateau, cancellation leaves only harmonics with every prime above the cutoff.
  The \(t^4\) sieve and smooth truncation cost \(O(HL)\) in \(L^1\).
  The degree \(O(L)\) cosine test for singleton prime-power failures costs \(O(HL^4)\), so independent signs give \(O(H^2L^8)\) witnesses.
  A maximal coprime family thus covers the relevant nontrivial divisors through \(t^3\) by \(O(H^2L^9)\) primes.
  The error \(O(HL/t^2+H^3L^{11}/Z)\) gives both accuracies in v25 (6) at \(Z=L^{100},e^{100L^{1/4}}\).
  These arguments start with the half-line and norm estimates of v25 and require no analytic primitive for a determinant.
* For [C0147 v211](../../claims/Yin_C_G0147_v211.md#inputs) the count \(s=t_{N/64}\) has \(\log(t/s)\ll H\log L\).
  Pairing with the occupied set, the four-edge walks and minimal-growth argument of [v208](../../claims/Yin_C_G0147_v208.md#energy) give a subset of size \(\gg s/K\) and doubling \(O(K^{20})\) for the energy parameter \(K\) of v211.
  The graph bound is \(|A-A|\ll K^9 s\), so squaring the resulting ratio gives exponent 20.
  A sufficiently large prime preserves the sums and gives the algebra norm by Riemann sampling.
  With \(X=L^{1/4}\), \(M=C_0H\log L\), \(B=\exp(10000X^2)\), both smoothing parameters \(1/(128M)\) and \(p_*=\lceil500X\rceil\), the logarithmic covering cost is
  \[
    O(\log B+M^4(\log L)^5+XM^3(\log L)^3)=o(L).
  \]
  The interval intersection keeps shifts below \(N/B^2\).
  The local errors \(1/128+1/64<1/32\) permit rounding, and the density lower bound exceeds \(4^{-p_*}\).
  Reordering signed steps toward the endpoint stays inside the larger interval, so the gcd gives a nonzero periodic list.
  The boundary loss on each progression of length at least \(N/(300Bh)\) is at most \(600/B\) for that gcd \(h\).
* In [the recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) the entire set of multiples of \(d\) first gives \(d^{-1}\Delta_d u\).
  For \(d\nmid k\), splitting modulo \(k\) gives step \(h\) after division and mean zero against the primitive characters.
  At \(d\le e^X\), \(J\ge e^{L/40}\) the tail, progression replacement and incomplete-period costs are \(o(1/d)\).
  Common primes of \(d,h\) give the commuting factors \(I-P_p\).
  The sum of conditional fiber entropies is at most the log support size, hence at most \(L\).
  Outside at most \(L^{11}\) exceptional primes each projected squared norm costs \(O(L^{-4})\) relatively for \(p>L^{100}\).
  This gives the \(1/(2d)\) lower bound, including \(h=1\).
  Squarefree orders with \(2^{\omega(d)}\le L^4\) retain reciprocal sum \(\gg X/\log L\) after the exclusions.
  Separation gives the opposing bound \((1+O(e^{4X}/J))\|U\|_1\ll X/(\log L)^2\).
  This contradiction bounds the occupation count and then the triangular recursion bounds the mass.
* For stability take a fixed rank exceeding the exact bound at \(H_0+1\).
  The recursion with error at most one bounds the mass through that rank by \(W_*\).
  The bounded-growth sets in v25 give an even probability kernel with at most \(|Q_k|^2\) frequencies and coefficients at least \(1-\delta\) on the first \(D\) harmonics of each occupied index there.
  The residual norm is at most \(2\delta W_*+W_*/\sqrt D+|Q_k|\varepsilon\), with parameters now local to v25.
  Choosing each term at most \(1/10\) costs at most \(3\sqrt2/10<1\) for the even correction.
  Thus both the tolerance and the mass bound can be fixed using the variation bound alone.

### Removing the auxiliary degree in the prefix (lines 188–236)

Here \(D_I',D_E'\) denote the two retained products.
The constant coefficient of \(D_E'\) is one, so
\[
 \|D_E'-1\|_2^2=e^{2M_{S_N\cap E}}-1\le e^{2\delta}-1 .
\]
For \(D_I'\) the two sums in v29 (17) are \(e^{2M_{S_N\cap I}}\) and \(e^{2M_{S_N\cap I}}J_N^I\).
The squared Fejér error multiplier is at most \(j/(d+1)\) at index \(j\).
The triangle inequality after writing \(D-Q_d=D_I'(D_E'-1)+(D_I'-Q_d)\) gives (9), with the supremum bound from the positive Fejér kernel.
This estimate permits arbitrary auxiliary multiplicity and growth.

After deleting \(n\le N/4\) each retained column has at most three harmonics, of total weight at most \(11/6\).
Put \(U=\sum_{n\le N}(n/N)k_n z^n\).
One must first replace \(P_N\) by \(DU\) at the coefficients used by \(\overline{Q_d}\), namely \(n,\ldots,n+d\) with \(1\le n\le N-d\).
Only then may one compare with \(\bar D DU\).
After scaling, the error is bounded by \(e^{-M_{S_N}}\|D-Q_d\|_2\|U\|_2\) per coefficient.
Multiplication by the symbol costs at most \(\|p_0\|_\infty\), and the even projection takes the real coefficient without doubling it.
The transition below \(N/4\) compares against zero.
This verifies the bound at line 214 and the inclusive endpoint, with variation independent of \(T,d,N\) by (8).

Fix the tolerance and \(K_1\) first.
For fixed \(T\), taking \(d=C_TJ_N^I\) makes the main error sufficiently small, and when \(J_N^I=0\) its contribution is zero even at \(d=0\).
The term \(O_M(W_T\sqrt\delta)\) then tends to zero without any rate relative to \(b,N\).
Eventually \(d\le N/2\), so stability applies through \(N-d\) to the transform of the residual integer list.
The integer \(K_*\ge\max(1,K_0+K_1)\) is independent of \(T\).
At \(N=n_{K_*+1}\) the case \(J_N^I=0\) contradicts (10), settling also \(M_0=0\).
Otherwise \(D_0\ge1/(10M_0)>1\) since \(10\log(2)/8<1\).
For \(T>K_*\) the shortened endpoint must be strictly below \(N\).
This gives \(n_T\le2N\) eventually and \(n_T-N<20 C_T M_0D_0\), as required in (11).

### Angular estimate (lines 238–328)

I checked (12) for integer \(N\) with the stated interpolation cost and a fixed finite depth ratio \(K'\).
The subtraction in \(W\) kills all orders through \(N\) before the shift.
For the retained list \(S_N(1/2)\), (3) and \(\sum_S|w_j|/N\le 2M_0/(b\log b)+\delta\) give the bounded absolute integral.
The product \(B_SW\) extends holomorphically past the closed disk.
In \(z^{N-1}W\) each log derivative contributes \(-w_jD'_j/(ND_j)\), so the positively oriented integral with the displayed multiplier counts exactly \(\sum b w_j\) over the enclosed retained labels.
No integrality holds in general at this point.

For the [v34 contour](../../claims/Yin_C_G0917_v34.md#contour), write \(u=u_j\).
On the small disk the radii stay bounded below, \(1-|z|\asymp_M u\), and a local logarithm controls both depth and angle.
The Poisson majorant for \(B_SW\) and the defect sum of the normalized factors are bounded by a constant times the integral of \(u/(u^2+\|x-y\|^2)\) against the measure at line 272.
Dyadic annuli bound this by \(O(A)\) when \(T(x)\le A\).
Each nearby retained label contributes depth comparable to \(u\) in an arc of radius \(O(u)\), so their number with multiplicity is \(O(A)\).
Only retained factors enter this count.
The remaining normalized factors have modulus bounded below and their negative logarithms sum to \(O(A)\) by the defect bound.
For each near factor put \(s_l=|z_l-z_j|/u\).
The mean of \(\log(C/|t-s_l|)\) over \(t\in[\rho,2\rho]\) is \(O(\log(2/\rho))\).
One common radius gives the desired bound for the sum and can avoid all finitely many forbidden radii.
The length is at most \(4\pi\rho u\), and \(|z|^{N-1}\ll_M\exp(-Nu+O_M(\rho Nu))\).
This gives (13) with the single prefactor \(b\) from the residue count.

For the iteration the choices at lines 294–301 are simultaneous since \(\sum (k+1)^{-2}<\infty\).
They ensure \(\prod(1+d_k)\le\prod(1-d_k)^{-1}\le2\) and \(\sum 1/A_k\ll 1/L\) by geometric decay against \(O(1+\log(k+1))\).
The \(A_k\) are all at least one for sufficiently large \(L\).
Bounded \(L\) can be covered by the trivial length bound.
The maximal exceptions pull back under \(x\mapsto p^k x\) without loss.

For any fixed auxiliary label, (14) requires
\[
 \frac{Nu_l}{4K'L}\le p^k\le\frac{4Nu_l}{L}.
\]
Thus at most \(1+\lfloor\log_2(16K')\rfloor\) values of \(k\) occur, including both endpoints.
The corresponding union costs at most \(4(B_*+1)(1+\lfloor\log_2(16K')\rfloor)\delta\) after summing all labels.
No factor depending on the iteration length or on \(p\) enters.
At step \(k\) with the stated invariants, an enclosed auxiliary label would satisfy
\[
 \tfrac38 p^kL\le Nu_l\le \tfrac52 K'p^kL,\qquad
 \|p^kx-\theta_l\|\le (B_*+d_k)u_{j_k}\le 2(B_*+1)u_l .
\]
This is inside the discarded set, even for an exact coincidence with the center.

The remaining count is an integer.
For \(y=Nu_{j_k}\ge(3/2)^kL\), the two positive exponential losses in (13) are each at most \(\beta y/4\) and \(\log b-y\le-\beta y\).
Since \(A_k=O(y)\), the bound \(O(y^2e^{-\beta y/2})<1\) holds uniformly for sufficiently large \(L\).
Zero count and a positive center force an enclosed negative main label.
Passing to its power multiplies its depth by \(p\) and its angle by \(p\) modulo one.
The depth increases by at least \(3/2\), and the cumulative products preserve the stated two-sided depth bounds.
The angle inequality follows from \(c_{k+1}\le(c_k+d_k)/(1-d_k)\), giving \(c_k\le2(1+B)-1<B_*\).
This would force unbounded depth in a bounded list.
For a negative start the map \(x\mapsto px\) takes its arc into a positive arc for the separately estimated interval \([pL,K'pL]\).
Its preimage costs at most the positive bound there.
This proves (12) with the finite ratio as claimed.
The direct bound \(2B\delta\) for the extra list needs no iteration.

### Regularization and the finite Laurent argument (lines 330–343)

I traced the [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) with the modified factor condition, keeping its other assumptions.
The following checks use its \(D_i,m_i,N_i,K_i\), before substitution of the translated list.

1. For the entropy step the analytic Poisson integral of the radial modulus of \(A_i\) has real coefficients by symmetry.
   Its real part dominates \(|A_i(rz)|\).
   Compact extraction of \(1/(1+g_r)\) for each \(i\) bounds both the multiplier and the multiplied numerator by one, and preserves a lower bound at zero of \(1/(1+\|A_i\|_{H^1})\) for the multiplier.
   After the common scaling, the two bounded analytic functions have combined squared coefficient sum at most two and \(|B_i(0)|\ge c>0\).
   This leaves the meromorphic function unchanged.
   The original witnesses are kept for the pole and boundary conclusions.
2. In [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy) use the parameter \(c/2\), hence rounding width \(q=c/8\).
   The second and fourth moment bounds give the two entropy estimates, respectively \(O_q(1)+\log M\) at energy at most two and \(O_{q,M}(v)\) at energy \(v\).
   Choose the digit size first, then the small energy band.
   Polynomial growth of the finite sumsets gives \(|S+\Lambda|\le3|S|/2\) at bounded size independently of the positions.
   The retained coefficients are finite, and outside these translates their total shifted energy is at most \(|S|\epsilon\).
   The strict entropy inequality forces two distinct digit pairs to collide.
   Restoration costs less than \(c/4\) per coefficient, so \(\sup_n|[z^n]W_i|<c/2\) for \(W_i=Q_i A_i-P_i B_i\).
   Removing the common monomial preserves the bound.
   At zero, \(|W_i(0)|<c/2\) and \(|B_i(0)|\ge c\) force the integer \(Q_i(0)K_i(0)-P_i(0)\) to vanish.
   At least one constant survives removal of the monomial, whence \(Q_i(0)\ne0\).
   Only the collision through line 119 of v199 is used.
3. If the first discrepancy is \(j_i<\lfloor CD_i\rfloor\) on a subsequence, then \(1\le j_i<m_i\) eventually and \(j_i/N_i\to0\).
   Every \(R_i=o(j_i)\) is \(o(D_i)\) there.
   The finite assertion [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) applies through \(j_i-1\), even for a bounded horizon or a pair with larger degrees.
   Its \(T_iK_i\equiv P_i^*\bmod z^{j_i}\) suffices in v40 (7) through \(j_i\) since \(\partial Q_i\) has zero constant.
   Truncating the differentiated polynomials first bounds the quadratic norm of the second line through \(j_i\) by \(O(j_i/N_i)\).
   The first line vanishes below \(j_i\) and its coefficient at \(j_i\) is \(B_i(0)(1+j_i/N_i)u_i\) of modulus at least \(c\).
4. For fixed \(0<\rho<1\), division by \(T_{i,\rho}\) preserves that leading term and costs at most \((1-\rho)^{-k_i}\) times the error norm at the coefficient tested.
   A single regularized ratio has supremum at most two and squared distance from one in \(H^2\) equal to \((1-\rho)/(1+\rho)\) for every positive exponent.
   Telescoping costs at most \((2^{k_i}-1)\sqrt{(1-\rho)/(1+\rho)}\) in \(H^2\).
   The \(k_i\) are bounded on this subsequence and \(\|W_i\|_{H^2}\) is uniformly bounded by the coefficient lengths and normalization.
   Choose \(\rho\) first to lose at most \(c/8\) in comparison with \(W_i\), then take \(i\) large to lose at most \(c/8\) from the error.
   The resulting \(3c/4\) contradicts the collision bound.
   Thus the same pair works for every fixed \(C\) with its own onset.

For the two uses of v39 I checked the following arguments.

* The ordered group comes from eventual signs of all integral combinations, including zero.
  Taking coordinates on a basis gives actual homomorphisms, with eventual strict comparisons for each fixed finite set.
  In [v38](../../claims/Yin_C_G0917_v38.md#statement) the positive weights generating the expansion have a positive minimum if present.
  Its bounded segments are finite even for dense image.
  For an irreducible \(\pi\) dividing no allowed binomial, some weight coefficient of \(Q\) is a unit at \((\pi)\), since otherwise the product with the integral series would force \(\pi\) to divide \(P\) as well.
  The independent Laurent parameters preserve that coefficient under grading and preserve coprimality by the invertible monomial change and localization.
  As \(Q^*(0)\ne0\), there is no common factor \(z\).
  Clearing the Bézout identity in the valuation ring and reducing successively in the residue power series domain gives \(1/Q^*\) integral there.
  Applying this at every such prime proves the asserted divisibility with multiplicities and initial scalar \(\pm1\), including integer content.
* For [v39 (9)–(10)](../../claims/Yin_C_G0917_v39.md#orders) the finite geometric remainder has denominators with nonzero constant and all remaining numerator weights strictly above the cut.
  This gives a positive margin in ordinary orders.
  Earlier localized coefficients give an integral Taylor series \(U_i^*/V_i^*\) with binomial denominator, bounded lengths and degrees \(O(R_i)\).
  Subtraction and division by \(z^{d_i}(1+d_i/N_i)\) on the analytic side change the derivative parameter to \(N_i+d_i\).
  The conditions \(d_i+h_i\le m_i\) and \(d_i+h_i-1\le(v+\eta)R_i\) keep the last coefficient inside both intervals.
  Clearing by \(B_i(V_i^*)^2\) preserves the bounds because \(R_i/N_i\to0\) in the applications, and removal of the vanishing monomial preserves the radial norm.
  No new disk pole occurs.
* For (5) the maximal basis scale is \(o(m_i)\) and has nonzero limiting map after extraction in positive rank.
  Inducting over the locally finite weights reduces to lower rank in the kernel, with \(h_i\asymp_v R_i\) on an unbounded scale tending to infinity.
  On a bounded scale the kernel is trivial by eventual integer separation and one coefficient suffices.
  Applying v38 to all coefficients gives the zero face.
  At this smaller scale v37 assertion 1 excludes zeros throughout the right half-plane and v36 assertion 1 gives the full binomial denominator.
  For (6) at \(R_i=D_i\) the translated intervals use only \(\mathcal P(D)\), and (5) is already available in all ranks, even if the limiting map vanishes.
  Only the zero face is classified there.
* For (7) truncate at the horizon, keeping its sequence as a group element.
  Bounded horizons use coefficient recursion with integral denominator constant of modulus at least one.
  Otherwise the normalized horizon has weight one.
  Groups of weight \(v<1\) take intervals of relative length below \(\min(1-v,\eta)/2\) and use (5).
  At weight one a missing group or \(d_i\ge m_i\) adds nothing.
  Otherwise the remaining length \(m_i-d_i=o(m_i)\) belongs to the kernel.
  Truncating at this new length leaves a subgroup of smaller rank containing the new horizon, or a bounded recursion.
  Recombination gives precisely the finite congruence.
  If the least cost tended to infinity on a subsequence, the construction on a further subsequence would contradict that divergence.

No step here requires a degree bound on the analytic witnesses.

### Pole mass, boundary integral and the final constant (lines 341–358)

Cap the first disagreement by \(m_i\).
The resulting agreement length divided by \(D_i\) tends to infinity by the common pair just checked.
After subselection retain terms with finite exponent ratios and shorten again at the first discarded order if necessary.
Both constants survive since \(K_i(0)\ne0\).
The new horizon \(l_i\) still satisfies \(l_i/D_i\to\infty\), \(l_i/N_i\to0\).
Removing the common integral Laurent gcd normalized to initial exponent zero preserves the quotient after specialization, since its constant survives.
The reduced pair has nonnegative support and degrees \(O(D_i)\) after specialization.
The limiting map \(\lambda\) is nondecreasing and additive.
By v39 (6) the initial scalar is a unit and \(Q'_0\) divides a finite product of binomials in the kernel ring.
Each binomial has logarithmic measure zero.
Separating the support by an integral direction and applying Jensen at an extreme coefficient gives nonnegative measure for the integral factors, hence \(m(Q'_0)=0\).

For [v37](../../claims/Yin_C_G0917_v37.md#proof) use \(R_i=D_i\), horizon \(l_i\) and derivative parameter \(N_i\).
The derivative preserves the congruence ideal.
Eventual nonvanishing of every fixed nonzero group element under specialization gives Haar convergence by the character test.
These facts apply also for bounded scales.

* In v36 the separating coordinate gives unit monomial leading coefficients after removing powers of that coordinate.
  The nonzero resultant stays nonzero over \(\mathbb C\).
  Choose the other coordinates in the neighborhood so the resultant is nonzero at time zero.
  Its restriction to the flow then has at most countably many zeros.
  Each such time forbids only finitely many last coordinates, so a simultaneous zero can be avoided in every neighborhood.
  The product of numerator values over the denominator zeros on a disk with zero-free boundary is holomorphic by contour power sums and Newton's identities.
  It is therefore nontrivial, with Haar null zero set on the phase arcs.
  Countably many disks and neighborhoods give simultaneous coprimality almost surely, including when some limiting weights coincide.
* Clearing the differentiated quotient uses \((Q'_i)^2\).
  The derivative correction costs \(O(D_i/N_i)\) and division of the cleared remainder by \(z^{l_i}\) preserves its bounded \(H^1\) norm.
  Thus the mean of \(|E_i|=|q_i^2 a_i-b_i p_i q_i|\) is \(O(e^{-v l_i/D_i}+D_i/N_i)\) at \(v=\Re s>0\) in the evaluation notation of v37.
  Disk averaging gives the compact supremum estimate.
  Jensen applied to \(B_i\) at radius \(e^{-1/D_i}\) bounds the probability of a small value at \(s=1\), so a retained compact limit of \(b_i\) is nontrivial.
  On a small disk around a denominator zero of order \(k\) with numerator zero-free, the limiting counts for \(b_i,q_i,q_i^2a_i\) are \(r,k,r+k\), with \(r\) the count for the limit of \(b_i\).
  The boundaries can avoid all limit zeros, so strict Rouché comparisons give \(r-k\) zeros of \(a_i\) in the disk and at least \(k\) actual poles after cancellation.
  The open phase neighborhoods and vanishing discarded probability give v37 (6) first for nonnegative count thresholds, then for expectations by integration.
  This permits separate witnesses for each exclusion rectangle.
* In the mass estimate each pole of depth \(u\) lifts at \(v=D_i u\).
  All vertical copies of a unit-integral test together have angular mean \(1/(2\pi D_i)\).
  The zero formula has factor \(2\pi\) per order, leaving weight at most \(u\) for \(0\le\phi(v)\le v\).
  The separated one-variable fibers have bounded degree and a fixed nonzero coefficient at the original zero exponent.
  Jensen and the uniform square integral of \(\log|1-r e^{it}|\) for \(0\le r\le1\) give uniform logarithmic integrability, including at the limiting face.
  The two cutoff second derivatives have integrals \(+1,-1\) with bounded absolute integrals.
  This gives \(m(Q')-m(Q'_0)\le\liminf M_i\) for actual pole mass \(M_i\), with no degree bound and no count of spurious zeros of \(B_i\).
* For the boundary estimate a zero of depth \(u\) contributes exactly \(\min(u,v/D_i)\) to the mean negative log modulus at radius \(e^{-v/D_i}\), including equality of the radii.
  The original product thus gives \(\mathbb E(1-|b_i(v)|)\le C_1v+\delta_i'\).
  For \(T_L(p,q)=\min(L,|pq|/(|q|^2+L^{-1}))\), the cleared residual yields
  \[
     \mathbb E T_L(p_i,q_i)\le\|A_i\|_{H^1}+L\mathbb E|E_i|+L(C_1v+\delta_i').
  \]
  Weak convergence with this bounded continuous test first takes \(i\to\infty\) at fixed \(v,L\).
  The term \(L\delta_i'\) disappears regardless of the number of additional factors.
  Let \(v\downarrow0\) next, then \(L\uparrow\infty\) by monotone convergence off the null denominator set.
  This proves \(\int |P'/Q'|\le\liminf_i\|A_i\|_{H^1}\).
  It replaces the sole use of the degree bound in the transfer.

I checked both [v36 implications](../../claims/Yin_C_G0917_v36.md#argument).
For the first, almost sure absence of right-half-plane zeros makes the averaged logarithm harmonic there and affine in the real coordinate.
This affine function is nonnegative by the initial unit coefficient and tends to zero by truncation and the face measure, so it vanishes.
The integral measure-one factorization then yields the asserted binomial divisibility.
For the second, the off-line exclusions just proved in v37's setting and the strict pole bound give the required line condition and \(m(Q')<(\log2)/8\).
Finite order separation is realized by the same homomorphisms.
The specialization upper limit follows by truncating the logarithm from below.
For all sufficiently late specializations the multiplicative measure is below the real root \(\theta>1\) of \(t^3-t-1\), since \(2^{1/8}<5/4<\theta\).
Jensen forces the leading coefficient to be a unit and Smyth gives reciprocity up to sign, allowing \(z-1\) separately.
Separation lifts this to the Laurent polynomial.
Reflection confines the left zeros to real part \(-1\), and integrability along the imaginary translates excludes an axis zero almost surely.
A zero off both lines for a nontrivial factor restriction would persist on an open set, contradicting the almost sure conclusion.

A zero-width factor divides a binomial and makes the absolute quotient nonintegrable in a primitive circle coordinate by coprimality.
For positive width \(w\) the two extreme exponential terms survive almost surely.
A zero-free restriction would have an entire logarithm with real part bounded above by \(C+w|s|\), hence affine by its circle coefficients, contradicting its two different limiting slopes.
Reflection in a line containing a persistent zero forces association by the common-zero result.
Comparing the two ordered extreme exponents gives last coefficient modulus \(e^{\pm w}\).
Reversing one separating specialization makes all normalized factors monic divisors of a monic integral polynomial, so their coefficients are algebraic integers.
Galois conjugation preserves the supports.
Distinct conjugates of the last coefficient require distinct factor occurrences and their positive logarithms sum to at most \(m(Q')\).
Some conjugate has modulus greater than one by the norm.
Its minimum is reciprocal by Smyth and has no unit-circle roots, so exactly half its \(d\ge2\) roots have modulus \(e^w\).
Dimitrov gives \(w\ge\log(2)/(4d)\), contradicting \(dw/2<\log(2)/8\).
Thus \(Q'=\pm1\).

Write \(H_A=\sup_i\|A_i\|_{H^1}\) for the original witnesses.
Every coefficient of \(P'\) has modulus at most \(H_A\).
For \(t\) nonzero terms the specialized frequencies are eventually distinct integers, and their absolute integrals converge to \(\int|P'|\).
JKS24 gives \(26H_A\ge\sum_{k=1}^t 1/(k+1)\ge\log((t+2)/2)\).
This verifies \(L_*=2(1+H_A)e^{26H_A}\) of v40 (9) independently of the fixed multiple.
The limit argument is on a hypothetical violating subsequence for that multiple.
The shortened agreement length \(l_i>CD_i\) eventually includes every integer \(j<CD_i\), even if \(\lfloor CD_i\rfloor\) alone would miss one.

### Applying the transfer on the finite interval (lines 360–435)

By (5) the unbounded mass in (15) forces every fixed rank eventually inside that prefix.
For \(N=n_{K_*+1}\) we have \((H-N)/D_0\ge iH/N\ge i\).
The chosen integer \(h\) satisfies
\[
 h/D_0\ge\min(i,\sqrt{\log b}-1/D_0)\longrightarrow\infty,\qquad
 h/N\le1/\sqrt{\log b}\longrightarrow0 .
\]
Thus \(K(0)\ne0\) and the orders \(0,\ldots,h-1\) correspond exactly to \(N,\ldots,N+h-1\), ending at most at \(H-1\) and strictly before \(2N\).
Removing columns strictly below \(N\) costs \(O(W_{K_*+1})\) and leaves no second harmonic on that interval.
Taking \(S\) to be exactly the two threshold sublists of line 384, the modulation estimate at \(N+h\) gives the displayed cost at line 389.
For fixed \(0<\alpha_0<1\) the main exponent is eventually at most \(-(1-\alpha_0)/2\).
The auxiliary cost is \(O(\delta)\).
No value beyond the prescribed interval is required.

Here the two terms in parentheses for \(F_*\) add the measure and exterior coefficients.
Their sum vanishes below \(N\) and at \(N+j\) gives \((1+j/N)a_{N+j}\) for \(0\le j<h\).
The cutoff is still one there.
The shift introduces no pole at zero and the real data and conjugation symmetry give real Taylor coefficients.
The analytic product has bounded \(H^1\) norm by the kernel estimate and \(\sum_S|w_j|/N\le M_0/(b\alpha_0\log b)+\delta\).
The normalized product has supremum one, value at zero at least \(e^{-M}\), main degree at most \(M_0D_0/\alpha_0\) and additional total depth at most \(\delta\).
The poles of the sum of log derivatives are at most simple even at coincidences.
Their total mass is at most \(M_0+\delta\), so the upper limit is strictly below \((\log 2)/8\).

With \(\alpha_0=1/2\), the lift of any pole in the stated rectangle requires \(Ru_j\in[v_-,v_+]\) and circle distance at most \(T_0/(2\pi R)\).
This is a necessary condition modulo full turns, allowing every lift.
Use any positive aperture at least \(T_0/(2\pi v_-)\).
For \(1\le R=o(D_0)\) on any subsequence, \(L/\log b=v_-D_0/R\to\infty\) and \(K'=v_+/v_-\) is fixed.
Thus (12) and the separate auxiliary bound give \(\mathcal P(D_0)\).
This condition is vacuous on bounded subsequences of \(D_0\).
At \(R=D_0\) the same reasoning works for \(v_->1\) with \(\varepsilon=v_--1\).
For \(v_+<1\), witnesses with \(v_+<\alpha_0<1\) keep the same \(K,h,N\) and exclude every retained main pole there.
The extra probability is still \(O(\delta)\).
These changes serve only the rectangle hypothesis.
No exclusion on the line itself is needed.

Now choose a fixed integer \(T>K_*+L_*\) and then \(C_2\ge1\) strictly greater than the constant in (11) for this rank.
Eventually \(C_2D_0<h\), and the half-open translated interval contains the \(T-K_*\) occupied indices from \(N\) through \(n_T\).
Their mass exceeds \(L_*\), proving the contradiction.
This establishes existence of the four constants depending only on \(C,M_0\), without an effective threshold or a prescribed rate for \(\delta\).
For a single infinite list with common data and \(\log b>A\), \(H(1-A/\log b)\) is unbounded on the supplied horizons.
Every finite partial sum is therefore at most \(K\), even if the measures change.
The argument supplies no general bound on the interpolation cost for an integer minimum and leaves the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract) open.

### Source completeness and prior evidence

**Locator at v95 line 84.**
The link for v29 (12) lands at `#interior`, which contains (10)–(11).
The intended formula and its proof are in [v29, lines 314–326](../../claims/Yin_C_G0917_v29.md#endpoint).
The version and equation number identify the input unambiguously and the computation is also given in v95.
This is a navigation correction only.
At v95 line 340 the link begins at the first discrepancy, and the division continues in [the next section](../../claims/Yin_C_G0917_v40.md#inverse).

I found adequate identification and support for the necessary mathematical sources.
I accept the established external inputs at statement and application depth with the following inspection limits.
I did not conduct new whole-source proof audits, a priority search or proof-assistant verification.

* I compared the column calculation with [R1383](Yin_R_G1383_v1.md#finding), the [modulus-one prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) with [R1387](Yin_R_G1387_v1.md#finding), and the ordered signs and entropy construction with [R1472](Yin_R_G1472_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding).
  Ked07 Theorem 4 with error exponent three gives the required bounded partial summation error.
  For finite interpolation I compared [R1526](Yin_R_G1526_v1.md#finding), [R1527](Yin_R_G1527_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding).
  The full v210–211 digests and the 35,016-byte v25 proof agree with the inputs in R1544.
  I retain its [attributions](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits) for the graph, minimal growth, primitive sums and conditional entropy calculations proved locally.
* I checked the [San20 v5 statements](../literature/San20/Yin_U001.md#local-regularity) against the original on pp. 5–7, 10–12, 15, 22 and 27, including Lemmas 2.4, 3.5, 3.7, 3.8, 4.2 and Propositions 7.1 and 8.1.
  They apply on the finite prime group before the near-integer iteration.
  I also checked selected steps on pp. 18–19, 25–26, 29–37 against the [R1516 qualifications](Yin_R_G1516_v1.md#source-checks-and-limits) and R1544.
  At \(\kappa=\delta\) the extra dilation in (7.6) fits the covering cost since the disjoint relative spectral masses sum to at most one.
  Using the upper growth bound \(K^{2r_{i+1}}\) in the choice of \(m_i\) preserves (8.5) and gives logarithmic cost \(O(s^2r_{i+1}^3\log^3(2K))\) per step in Sanders's notation.
  The last scale has \(m\asymp sr\log(2K)\) for \(r\asymp\log(2\log(2K))\), sufficient even with growth \(K^{6(m^2+1)r}\).
  The spectral threshold on p. 34 must use \(m_G(lX)\) for the p. 35 complement estimate.
  Lemma 5.4 applies with \((l-1)X,X\) at ratio at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) suffices for (8.6).
  Averaging uses \(J+1\) scales.
  The p. 37 argument needs positive mass of \(S=x+X\) and domination of the restricted difference law by \(\mu(S)^{-2}\mu*\widetilde\mu\), both valid without containment of that translate in the smaller Bohr set.
  The inclusion in \(4r(A-A)\) and the loss \(K^{8r+1}\) suffice for (8.1).
  These qualifications preserve the exponents used here.
* I checked [JKS24 v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11) for Notation 2.7 and Lemmas 2.8–2.11.
  The phase in Lemma 2.11(1) differs by a factor two from Notation 2.7, as recorded in R1526.
  The reversed spectral construction in v210 proves its own assertion with \(e(nx)\).
  I separately verified [Theorem 1.1(i) and the integer-period identity, pp. 3–4](../../literature/pdf/JKS24.pdf#page=3) against [JKS24-U001](../literature/JKS24/Yin_U001.md#jks24-u001).
  The constant \(1/26\) uses the long average with denominator \(k+1\), starting at \(k=1\).
* I compared [R1548](Yin_R_G1548_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding) at the product, contour and lifted-rectangle calculations.
  The present v29 cites [GMR18 v2, §7, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001).
  [Tao06, §1, Proposition 1.1 and Lemma 1.3](https://www.math.ucla.edu/~tao/247a.1.06f/notes3.pdf#page=1) supplies the density and covering comparison checked in R1548.
  The circle measure inequality follows by the disjoint-arc selection and triple enlargements in v29.
  I used [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) for the positive disk kernel and reproduction on the continuous harmonic components.
  The v34 nearby count now explicitly concerns \(S\).
  The polynomial and determinant hypotheses of v29 and v41 are unnecessary here.
  In particular v95 proves its own fixed-rank bounds and uses (1) only over the supplied interval.
* I compared [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) on the actual Laurent, disk and derivative arguments.
  I used the algebra source checks in [R1558](Yin_R_G1558_v1.md#source-completeness-and-inspection-limits) and [R1560](Yin_R_G1560_v1.md#scope-and-source-completeness) for Newton's identities, free integer modules, polynomial factorization and Bézout over a field.
  I verified [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134) for the one-variable normalization and [C0147 v201, lines 70–75](../../claims/Yin_C_G0147_v201.md#poles) for the direct proof method, now distinguished in v38.
  The v39 and v40 proof bodies match the R1561 and R1562 candidate digests.
  The new factor condition is checked here independently of those findings.
* I accept the [Haar and polynomial Jensen formulas](../literature/Den09/Yin_U001.md#mahler-measure), [centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001), [Blaschke convention](../literature/Smy71/Yin_U001.md#smy71-inner-products) and [disk counts with multiplicity](../literature/Sha23/Yin_U001.md#rouche-disk) at their recorded scopes.
  This includes integrable circle zeros in Jensen and strict boundary comparison for Rouché.
  I checked the factor \(2\pi\) in the local zero formula and compared [R1523's CE11 attribution](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance).
  The current v37 and [PR04b note](../literature/PR04b/readme.md#ronkin) give §2, p. 482, (1) for the Ronkin convention.
* I checked the published [Boy81, §3 (12), p. 457](../../literature/pdf/Boy81--published.pdf#page=5) for the upper estimate proved locally and [§5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) for the integral measure-one factorization after clearing Laurent monomials.
  The [Smy71 theorem, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) uses algebraic integers other than zero and one and the strict multiplicative threshold.
  I checked [Dim19 v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1) against the [house source record](../literature/Smy08/Yin_U001.md#smy08-house).
  Its input is the monic irreducible noncyclotomic minimum of degree \(d>1\).
  The measure throughout is total logarithmic measure, with no division by the degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | All hypotheses, (1)–(2), uniform constants, inclusive finite prefix, one infinite positive-index list and limits of both conclusions. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Inverse angles, weights, conjugation, labels, power quantifier, depth sums, asymptotic setup and both cutoffs. |
| [Finding](#finding) | [v95 interpolation](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(5), signs, shifts, real measures, harmonic columns, kernel, pole clearing, rank recursion and interpolation of the exterior data. |
| [Finding](#finding) | [v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | (6)–(8), telescoping, all dyadic scales, retained counts, common maximal function, commutator and variation independent of rank. |
| [Finding](#finding) | [v95 spacing](../../claims/Yin_C_G0917_v95.md#spacing) | (9)–(11), main-only Fejér degree, auxiliary error, projection, endpoints, stability, constant choices and zero main depth. |
| [Finding](#finding) | [v95 angles](../../claims/Yin_C_G0917_v95.md#angles) | (12)–(14), contour, weighted residue, exceptional depth ranges, integer count, cumulative bounds, both starting signs and uniformity in the power. |
| [Finding](#finding) | [v95 modified transfer](../../claims/Yin_C_G0917_v95.md#boundary) | Whole modification of v40 (4), unchanged arguments and hypotheses, original and replacement witnesses, degree use, extra depth and ordered limits. |
| [Finding](#finding) | [v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | (15) to the end, all horizon and derivative endpoints, pole mass, every scale and subsequence, rank contradiction, infinite conclusion and limitations. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier columns and inverse divisor formula in (2) only. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Hypotheses (3)–(4) through the two sieves and finite contradiction, including all frequency ranges used. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7)–(8), exact finite lists, second differences and measure convolution with free mean. |
| [Finding](#finding) | [v25 approximation](../../claims/Yin_C_G0917_v25.md#approximation) | (9), rank cutoff, bounded shifts, even correction and uniform tolerance. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Prime reciprocal sum by partial summation only. |
| [Finding](#finding) | [C0147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Pairing, graph and minimal growth through (3). |
| [Finding](#finding) | [C0147 v210 harmonic bound](../../claims/Yin_C_G0147_v210.md#prefix) | Sublist estimate (11) at the finite size and exponent bounds. |
| [Finding](#finding) | [v210 occupancy](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided tests from (12), reflected damping direction, block errors and six halvings. |
| [Finding](#finding) | [v210 witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | Smooth plateau sieve, singleton witnesses and (13)–(15). |
| [Finding](#finding) | [v210 sieve](../../claims/Yin_C_G0147_v210.md#sieve) | Divisor cover and pointwise errors at both cutoffs, including unoccupied indices. |
| [Finding](#finding) | [C0147 v211 inputs](../../claims/Yin_C_G0147_v211.md#inputs) | Finite data (2)–(3), common polynomial and occupancy supplied by v25. |
| [Finding](#finding) | [v211 energy](../../claims/Yin_C_G0147_v211.md#energy) | Small doubling and passage to the large finite prime group. |
| [Finding](#finding) | [v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Sanders estimates, interval intersection, covering cost, translations and (5)–(8). |
| [Finding](#finding) | [v211 period](../../claims/Yin_C_G0147_v211.md#period) | Rounding, integer gcd, nonzero period data and long progression errors. |
| [Finding](#finding) | [v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Exact regrouping, tails, step sizes, incomplete periods and all common primes in (13). |
| [Finding](#finding) | [v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Entropy, projection bounds, exceptional primes and (18). |
| [Finding](#finding) | [v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | (19)–(20), reciprocal density, separation and contradiction. |
| [Finding](#finding) | [v26 test](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulation identity (8) and translation convention only. |
| [Finding](#finding) | [v29 convention](../../claims/Yin_C_G0917_v29.md#statement) | Probability arclength and Fourier sign only. |
| [Finding](#finding) | [v29 lists](../../claims/Yin_C_G0917_v29.md#lists) | Comparison of angles, signed sums, unsigned factors and cost with the definitions in v95. |
| [Finding](#finding) | [v29 smoothing](../../claims/Yin_C_G0917_v29.md#smoothing) | Original scope of (C) and the need for the new weighted proof. |
| [Finding](#finding) | [v29 scales](../../claims/Yin_C_G0917_v29.md#scales) | Telescoping and reciprocal scales rechecked at both new thresholds. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | (8), normalization, multiplicities, variation and band restriction. |
| [Finding](#finding) | [v29 commutator](../../claims/Yin_C_G0917_v29.md#commutator) | Circle measure weak bound, kernel majorants and translation estimate. |
| [Finding](#finding) | [v29 first quarter](../../claims/Yin_C_G0917_v29.md#interior) | Exceptional set and rank-independent cost argument only. |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Actual (12) and the harmonic and projection computations adapted in v95. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | (17) for the main subproduct and the order of coefficient replacements. |
| [Finding](#finding) | [v34 statement](../../claims/Yin_C_G0917_v34.md#statement) | Signed-list scope compared with the bounded depth ratio in v95. |
| [Finding](#finding) | [v34 meromorphic calculation](../../claims/Yin_C_G0917_v34.md#meromorphic) | (3)–(4) after normalization and with real weighted residues. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | (5)–(8), retained factors, all forbidden radii and simultaneous estimates. |
| [Finding](#finding) | [v34 balance](../../claims/Yin_C_G0917_v34.md#balance) | Exponential bound, choices of radii and thresholds and the iteration after auxiliary exclusion. |
| [Finding](#finding) | [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair) | Eventual signs and binomial regularization as methods only. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Digit moments, rounding and (4)–(5). |
| [Finding](#finding) | [v199 supports](../../claims/Yin_C_G0147_v199.md#supports) | (6)–(7), bounded shifts and intermediate band. |
| [Finding](#finding) | [v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Collision and restoration through line 119, excluding its later exact relation. |
| [Finding](#finding) | [v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Both implications under their separate hypotheses. |
| [Finding](#finding) | [v36 proof](../../claims/Yin_C_G0917_v36.md#argument) | Whole argument through line 317, means, zero lines, integrability, reflection, algebraic integers and strict arithmetic threshold. |
| [Finding](#finding) | [v36 common zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex versions on the whole plane as used for pole transfer and reflection. |
| [Finding](#finding) | [v37 statement](../../claims/Yin_C_G0917_v37.md#statement) | All three interfaces, original degree condition isolated, rectangle choices and bounded scales. |
| [Finding](#finding) | [v37 proof](../../claims/Yin_C_G0917_v37.md#proof) | Phases, cleared derivative, compact comparison, actual pole counts, logarithmic means, periodic lifts and first moment through (2). |
| [Finding](#finding) | [v37 boundary](../../claims/Yin_C_G0917_v37.md#blaschke) | Single-zero mean, regularized quotient and limits in (3) with the added total-depth error. |
| [Finding](#finding) | [v38 statement](../../claims/Yin_C_G0917_v38.md#statement) | Ordered expansion, integer content, all weights and the initial sign in (2). |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite specialization, independent parameters and valuation extension. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Coprimality, Bézout descent and binomial divisibility. |
| [Finding](#finding) | [v39 statement](../../claims/Yin_C_G0917_v39.md#statement) | (1)–(7), full subsequence quantifiers and distinct horizon hypotheses. |
| [Finding](#finding) | [v39 orders](../../claims/Yin_C_G0917_v39.md#orders) | Normalized shifts and strict finite remainder margin in (9). |
| [Finding](#finding) | [v39 translation](../../claims/Yin_C_G0917_v39.md#translation) | Earlier localized groups, both endpoints, derivative parameter, bounds and inherited exclusions. |
| [Finding](#finding) | [v39 complete case](../../claims/Yin_C_G0917_v39.md#complete) | Induction on rank and weights, bounded scales and use of v36–v38 in (5). |
| [Finding](#finding) | [v39 zero face](../../claims/Yin_C_G0917_v39.md#zero-face) | (6) with only smaller-scale exclusion, including zero limiting map. |
| [Finding](#finding) | [v39 finite case](../../claims/Yin_C_G0917_v39.md#finite) | (7) at the first discrepancy, bounded and partial horizons, smaller subgroup and recombination. |
| [Finding](#finding) | [v40 statement](../../claims/Yin_C_G0917_v40.md#statement) | Real Taylor data, (1)–(4), strict actual mass, replacement witnesses and order of all quantifiers. |
| [Finding](#finding) | [v40 entropy](../../claims/Yin_C_G0917_v40.md#entropy) | Simultaneous normalization, uniform collision and constant coefficient. |
| [Finding](#finding) | [v40 error](../../claims/Yin_C_G0917_v40.md#error) | First disagreement, previous orders, derivative correction and leading coefficient. |
| [Finding](#finding) | [v40 inverse](../../claims/Yin_C_G0917_v40.md#inverse) | Both regularization estimates and the same pair for every fixed multiple. |
| [Finding](#finding) | [v40 limit](../../claims/Yin_C_G0917_v40.md#limit) | Shortening, homomorphisms, integral gcd, zero face, v37 transfer and v36 assertion 2. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | (9), support after cancellation, nonintegral endpoint and independence of the multiple. |
| [Finding](#finding) | [v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | Scope comparison and origin of the method only. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Comparison of the shift, cutoff and congruence with the finite-data replacement. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Geometry in (10), rectangle choices and order of the contradiction, rechecked for v95. |
| [Finding](#finding) | [Fourier normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Normalized finite transform and counting norm on the dual. |
| [Finding](#finding) | [San20 regularity](../literature/San20/Yin_U001.md#local-regularity) | Propositions 7.1 and 8.1 and the covering and translation interfaces with the source qualifications above. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, error exponent three. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), sorted distinct integer frequencies and one-period integral. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite-product boundary derivative and occurrence convention. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit integral and reproduction for functions harmonic past the closed disk. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability torus and one-variable polynomial formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, orders and circle zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison and order convention. |
| [Finding](#finding) | [Smy71 products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Unit boundary modulus, phase normalization and empty product. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict nonreciprocal gap and exclusions at both uses in v36. |
| [Finding](#finding) | [Boy81](../../literature/pdf/Boy81--published.pdf#page=7) | Published §5, p. 459, integral measure-one factorization. |
| [Finding](#finding) | [Dimitrov house bound](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1 Theorem 1 in degree greater than one at the stated minimum. |
