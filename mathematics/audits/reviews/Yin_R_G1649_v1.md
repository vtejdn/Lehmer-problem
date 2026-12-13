---
author: Yin
---

# Independent review of vanishing-measure corrections and Taylor agreement in C0917 v96

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v96](../../claims/Yin_C_G0917_v96.md#statement) at its stated scope, with the finite and infinite conclusions of [v95](../../claims/Yin_C_G0917_v95.md#statement) as proved inputs.**
I found no mathematical gap, erroneous constant or unresolved source premise in (1)–(9), the corollaries or the sufficient criterion.
The necessary dependency and adoption scopes are [specified below](#adoption).
This finding makes no Claim or Task decision.

At 2026-12-13T04:57 UTC I made this review as a separate Codex agent for Sheng Yin, the human record author.
I took no part in developing or repairing the proof.
I received the fixed input, digest and scope without proposer discussion, development dialogue, defense or earlier verdict.
I formed my findings from the candidate and the requisite mathematics, including the argument of v95, before comparing earlier project findings on the supporting results.
I do not rely on a separate verdict on v95.

| Inspected working text | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| [C0917 v96](../../claims/Yin_C_G0917_v96.md#statement) | 1–268 | 15703 | 8E4BC20DF42FFF63CAAB388E4B85CCFAC0BD6117B48D13DE1A2F3EEBBB47593D |
| [C0917 v95](../../claims/Yin_C_G0917_v95.md#statement) | 1–435 | 25757 | E5960B7A24F89598549C66CF3C9748124D04DBE5077F22F937DA2E9417C47F96 |

### The germ, signs and infinite support (v96 lines 10–85)

Each polynomial has a logarithm vanishing at zero as a germ.
For a root \(x=1/\gamma\) with exponent \(w\) the contribution to \(Z'/Z\) is \(w/(z-x)\).
Thus residues add with multiplicity, even when a power has no single-valued continuation around \(x\).
A finite binomial presentation would give a rational logarithmic derivative with only torsion poles.
Equality of the germs would give equality of those rational functions, contradicting the surviving residue.
The assumption on this residue applies to the combined list.

Division by the previously fixed binomial powers preserves \(1+z\mathbb Z[[z]]\), also for negative exponents.
Negating the next coefficient determines the unique next integer in [v22](../../claims/Yin_C_G0917_v22.md#euler).
Taking the negative formal log gives \(l_n=\sum_{d\mid n}a_{n/d}/d\), and the first coefficient of \(Z-1\) is \(-a_{n_1}\) at \(n_1\).
Integrality in (1) is required throughout the series for this use.

For \(n>0\), the Fourier coefficient with multiplier \(z^{-n}\) of \(\log|1-\gamma z|\) is \(-(\gamma^\flat)^n/(2n)\).
For \(|\gamma|=1\) the radial coefficients converge in square sum and the functions converge pointwise away from the zero.
For \(|\gamma|>1\) the modulus on the circle is \(|\gamma|\,|1-z/\bar\gamma|\).
The formal negative logarithm contributes \(+\gamma^n/n\), so the correction to \(-2\widehat u(n)\) is precisely
\(w(\gamma^n-\bar\gamma^{-n})/n\) on exterior bases and zero elsewhere.
This proves (5) with the sign of v95, where \(\theta_j\) is the argument of the reciprocal base in turns.
Real coefficients and real weights give a real even density.
No boundary determination of a fractional power is necessary.

For constant-one entries Jensen gives the sum of exterior depths with all polynomial multiplicities.
In v95 the main list retains both original signs \(+1/b,-1/b\) and its powering condition before any cancellations.
The additional list has one weight \(c_i\) per exterior occurrence of \(P_i\) and depth sum \(\delta=\sum_i m(P_i)\), without that weight.
The two lists separately have conjugation symmetry.
On any subsequence with \(\|u\|_1\le B\), the measure \(-2u\,d\nu\) works at **all** horizons at cost at most \(2B\).
Eventually \(b\ge b_0,\ \log b>A,\ \delta\le\delta_0\).
At each such input, letting the horizon increase in v95 bounds the absolute mass of the infinite list, impossible for infinitely many nonzero integers.
This proves divergence in (3), including the case of empty main lists, for which \(b\) may tend to infinity arbitrarily and the power condition is vacuous.
The same reasoning allows an empty additional list.

### The two-list prefix bound (v95 lines 10–236)

I checked the finite result itself since v96 (4) needs a uniform estimate even when interpolation of bounded cost is available only on a finite interval.

* For depth \(u_j\) the expression in v95 is \(w_j e(-n\theta_j)\int_{-u_j}^{u_j} e^{vn}\,dv\).
  The two modulations at \(\pm m\) of the Poisson law of radius \(e^{-v}\) have combined cost at most \(2e^{vm}\) after scaling.
  Integrating and translating gives the omitted cost \(2M_0 b^{\alpha-1}+2e\delta\), including either sign.
  Each retained \(D_j\) has value one at zero and modulus \(e^{u_j}\) on the circle.
  The coefficient of \(-\sum w_j\partial D_j/D_j\) is \(n r_{S,n}\), and the unsigned boundary kernel for each occurrence has integral one.
  The product clears the poles even at coincident labels.
  The weighted count divided by \(m\) is at most \(10M_0/(b\log b)+\delta\).
  The positive-frequency derivative cutoff has bounded kernel norm by two differences, including the first derivative jump at zero.
  Each deleted column has density \(-2\log|1-e(nx)|\) of uniformly bounded quadratic norm.
  This proves v95 (4) at cost \(O(1+C+W)\).
  At an occupied \(m\), deletion of all earlier columns leaves \(a_m\) as the first coefficient, unchanged by multiplication by \(D_{S_m}\).
  Iteration bounds the absolute mass through each fixed \(T\) by \(W_T\), and subtraction of the interpolant in (1) from the column sum interpolates \(r_n\) through \(N=n_T\).

* On scales \(m=N2^{-j}\ge1\) the omitted bands for each label telescope.
  The two-sided symbol with exponential parameter \(|v|m\le L\) costs \(O((1+L)^2 e^L)\) by the same kernel estimate.
  The constant mode is removed, giving total cost \(O(M_0(1+\log b)^2 b^{-9/10}+\delta)\).
  For retained bands, each label contributes at most twice the reciprocal of its threshold scale to the sum of \(J_m/m\).
  This gives \(20M_0/\log b+2\delta\), with no division of the second term by \(b\).
  In \(T_m(D Z_m)\) only coefficients through \(m/2\) matter, where the pole-cleared derivative is exact, with integral cost \(O(J_m/m)\).
  For the commutator the measure of v95 line 155 has bounded mass at fixed \(T\).
  Moving the center of the second-difference kernel costs \((1+m\|x-y\|)^2\), leaving exponent three from the five differences in \(T_m\).
  The integrated translation difference of \(D\) is at most \(2\pi e^{M_S}J_m\|t\|\), so the sum of the remaining integrals tends to zero in \(L^1\).
  Multiplication by the common maximal function preserves convergence in measure by its weak estimate.
  Division by the boundary modulus of \(D\) costs at most one.
  This proves v95 (6).

* The smoothed \(l\) has \(L^2\) norm \(O(W_T)\).
  On the exceptional set in (6) Cauchy–Schwarz thus costs \(o_T(1)\), and on its complement one pays at most one plus the smoothed measure cost \(O(C)\).
  The resulting eventual bound is independent of \(T\).
  The exact finite interpolation theorem [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) applies through \(\lfloor N/4\rfloor\), trivially if zero.
  After deleting these columns the norm in v95 (4) is uniform in \(T\).
  The sum of the remaining absolute coefficients through \(N\) is bounded by \(2W_T\) since each surviving column contributes at most three harmonics and \(1+1/2+1/3<2\).

* For the main product the squared Fejér error is at most \(e^{2M}J_N^I/(d+1)\) by weighting each squared Taylor coefficient by its index divided by \(d+1\).
  The additional product has constant one and squared distance from one at most \(e^{2\delta}-1\).
  Hence v95 (9) pays only \(O_M(\sqrt\delta)\) for that part.
  Multiplication by \(\overline{Q_d}\) through \(N-d\) uses the known coefficients through \(N\) inclusively.
  Replacing \(Q_d\) by \(D\) **after** inserting the truncated model cancels \(e^{-2M_S}|D|^2\) to one.
  The multiplier inverts \(n/N\) where needed and the two real parts retain the real part of each positive coefficient with factor one.
  The error is at most \(2W_T\|p_0\|_\infty\|D-Q_d\|_2\), whereas the variation bound is independent of \(T,d\).
  Thus the tolerance and mass bound in [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) are fixed before choosing \(d=C_TJ_N^I\).
  The main error can be made small also when \(J_N^I=0\), and for fixed \(T\) the additional error tends to zero.
  This gives a common integer \(K_*\) in v95 (10).
  At \(N=n_{K_*+1}\) a main label is necessary, so \(M_0=0\) already excludes that rank.
  Otherwise \(D_0=N/\log b\ge1/(10M_0)>1\).
  For each fixed \(T>K_*\), \(n_T-C_T J_{n_T}^I<N\) and \(J_{n_T}^I\le10M_0 n_T/\log b\) first give \(n_T\le2N\) eventually and then \(n_T-N=O_T(D_0)\).

### Angular exclusion and transfer (v95 lines 238–435)

For \(S=S_N(1/2)\) the subtracted derivative agrees through \(N\) and \(B_SW\) is analytic with bounded boundary integral.
The residue of \(z^{N-1}W\) for each enclosed label is \(-w_l/N\), giving the factor \(-bN/(2\pi\mathrm i)\) in the count.
Only retained labels enter this count and the inverse product estimate.
The [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) uses the Poisson bound for \(B_SW\), one depth atom per retained occurrence and \(O(A)\) nearby retained factors when \(T(x)\le A\).
The distant log losses sum to \(O(A)\) by the squared modulus deficits.
Averaging the nearby log distances over radii in \([\rho_0 u_j,2\rho_0 u_j]\) costs \(O(A\log(2/\rho_0))\).
The length is \(O(\rho_0 u_j)\) and \(|z|^{N-1}\ll\exp(-Nu_j+O(\rho_0Nu_j))\), giving (13) with \(y=Nu_j\).
This estimate has no integrality requirement on the additional weights.

The exceptional maximal sets cost \(O(\sum_k A_k^{-1})=O(1/L)\) since \(p^k\) preserves the circle law.
For each additional occurrence (14) permits at most \(1+\lfloor\log_2(16K')\rfloor\) values of \(k\), hence a combined cost \(O_{K',B}(\delta)\).
At a positive step with relative error \(d_k\le1/4\), every enclosed additional label would satisfy (14), by the retained depth interval and \((B_*+d_k)/(1-d_k)\le2(B_*+1)\).
The count is therefore integral.
The two positive exponent errors in (13) cost at most \(\beta y/4\) each and \(\log b-y\le-\beta y\).
The bound \(O(y^2e^{-\beta y/2})<1\) forces a negative main label inside.
Its positive image has depth ratio in \(p[1-d_k,1+d_k]\), at least \(3/2\).
The product bounds preserve the interval in (14) with the stated slack and give \(1+c_k\le2(1+B)\).
This contradicts bounded depth.
A negative start maps to the positive estimate on \([pL,K'pL]\), with the exceptional sets estimated on that interval.
This proves (12) uniformly in the common integer power without requiring distinct images.

The modification of [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) is valid.
The entropy collision uses a real normalized pair with squared coefficient sum at most two and denominator bounded below at zero.
It selects the pair before the fixed scale multiple.
At the first failed coefficient \(j_i=O(D_i)\), [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) uses only agreement modulo \(z^{j_i}\) and smaller-scale exclusion, which follows from \(\mathcal P(D)\).
The differentiated denominator has zero constant, so the error after clearing has quadratic norm \(O(j_i/N_i)\) through \(j_i\).
Regularized division first fixes the radial parameter near one and then sends \(i\) to infinity, preserving the leading lower bound against the collision estimate.
Thus the same pair agrees to a length divided by \(D_i\) tending to infinity.
Discarding terms of divergent normalized order preserves this property.
The ordered specializations retain strict comparisons on each fixed finite set.
After gcd removal [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) gives initial scalar \(\pm1\) and shows that the zero face \(Q'_0\) divides a finite product of the stated binomials.
This gives \(m(Q'_0)=0\).

The first two conclusions of [v37](../../claims/Yin_C_G0917_v37.md#statement) use no degree bound on the witnesses.
Indeed the cleared residual at depth \(v/D_i\) has expected modulus \(O(e^{-v l_i/D_i}+D_i/N_i)\) for retained agreement length \(l_i\).
The local zero count for \(q_i^2 a_i\) against its subsequential limit \(b p_\chi q_\chi\) leaves at least the denominator multiplicity in actual poles after cancellation.
Averaging all lifts gives the factor \(1/(2\pi D_i)\) per pole and the first moment bounds \(m(Q')-m(Q'_0)\) by the lower limit of pole mass.
Rectangle-dependent witnesses suffice for exclusion alone.
In [v37's boundary estimate](../../claims/Yin_C_G0917_v37.md#blaschke) a zero \(a\) costs exactly \(\min(v/D_i,\log(1/|a|))\) in the mean negative log.
Hence the two products cost at most \(C_1v+\delta'_i\).
For a fixed truncation level \(L\) the extra error \(L\delta'_i\) vanishes first, before \(v\downarrow0\) and then \(L\to\infty\).
This gives \(\int |P'/Q'|\le H\) for the original numerator bound \(H\).
With the line restriction and \(m(Q')<(\log2)/8\), [v36, part 2](../../claims/Yin_C_G0917_v36.md#statement) yields \(Q'=\pm1\).
Here zero-width factors violate integrability and a positive width \(w\) would give a reciprocal minimum of degree \(d>1\) with \(dw/2\ge(\log2)/8\).
Finally [JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) gives \(26H\ge\log((t+2)/2)\) for the \(t\) nonzero integral numerator terms by specialization and Haar convergence.
Each coefficient has modulus at most \(H\), so \(2(1+H)e^{26H}\) suffices independently of the fixed multiple.

Failure of v95 (2) permits \(A=K=i,\ \log b>2i,\ \delta\le1/i\).
The mass in (15) then forces every fixed rank eventually in that interval by (5), even if the occupied coefficients are large.
At \(N=n_{K_*+1}\) this gives \(H-N\ge iD_0\), now writing \(H\) for the horizon.
Thus \(h/D_0\to\infty,\ h/N\to0\) with the stated floor.
Removing earlier columns leaves the raw integer coefficients from \(N\) through \(N+h-1<2N\).
The omitted cost tends to zero for each fixed \(\alpha_0<1\) in \((0,1)\).
After shifting, the factor \(n/N\) becomes \(1+j/N\) at \(n=N+j\).
The witnesses are real in Taylor coefficients, regular at zero, with \(|B_*(0)|=e^{-M_S}\) bounded below and bounded numerator norm by the cutoff estimate.
There are at most \(M_0D_0/\alpha_0\) main zeros.
The remaining depths sum to at most \(\delta\) and actual poles, all simple, have mass at most \(M_0+\delta\).
The strict upper limit required by v40 follows.

For \(1\le R=o(D_0)\), \(L=v_-N/R\) satisfies \(L/\log b\to\infty\).
At \(R=D_0\) above the line the ratio is \(v_->1\).
In both cases (12) uses the fixed-rank interpolation of \(r_n\) through \(N\) and aperture \(T_0/(2\pi v_-)\), enlarged if needed.
Below the line the replacement cutoff \(\alpha_0>v_+\) excludes main poles.
Additional arcs always cost \(O(\delta)\).
This checks every required subsequence, including the vacuous smaller-scale condition on bounded \(D_0\).
Choose \(T>K_*+L_*\) first, then a fixed \(C_2\) placing \(n_T<N+C_2D_0\) by (11).
The interval contains at least \(T-K_*\) units of mass, contradicting the transfer.
The infinite consequence follows whenever the shortened endpoints tend to infinity.
There is no uniform bound through the unshortened finite endpoint in this deduction.

### The finite contact estimate (v96 lines 87–143)

I used the real-weight argument in [v94](../../claims/Yin_C_G0917_v94.md#discrepancy) directly.
For a root \(x\) the contribution to \(R=\partial\log Z\), with \(\partial=z\,d/dz\), is \(wz/(z-x)\).
At scale \(t>0\), use \(J_0(s)=(1+s)/(1-s)\).
The unweighted term on the circle is \((1-J_0(z/x))/2\) for \(|x|\ge1\) and \((1+\overline{J_0(\bar x z)})/2\) for \(|x|<1\).
Separate signs and radial ranges.
After removing the outside signs and conjugations the four analytic groups have nonnegative real parts and total center value \(V/(2t)\).
The absolute constant adds \(|\sum_i w_i\deg R_i|/(2t)\le V/(2t)\).
Writing \(Z_l\) for these five functions with nonnegative real part, we obtain by Cauchy–Schwarz
\[
 \max(1,|R/t|)^2\le 1+5\sum_l|Z_l|^2
       \le\prod_l |1+\sqrt5 Z_l|^2 .
\]
Each factor inside the absolute value has no open-disk zero or pole.
Jensen on numerator and denominator and concavity give
\[
 \int\log^+|R/t|\,d\nu\le5\log(1+V/(\sqrt5 t))\le\sqrt5 V/t.
\]
At \(t=N\) the weaker \(5\log(1+V/N)\) suffices for (6).

The order of \(R\) is at least \(N\) when nonzero.
Let \(s=\log(1/|z|)\) and \(U\) be the v94 majorant including one Green function per **distinct** interior point, even at cancellations.
Then \(U(0)\le B_N:=1+L+5\log(1+V/N)\) by the full unweighted multiplicities in \(L\).
Choose a regular level as in v94 with \(1/4<\tau<1/2\).
The component of \(g=s-U/(\tau N)>0\) containing zero by extension avoids those points even on its closure.
The v94 construction works also for \(R=0\).
The outward sign gives \(d\omega=-\partial_{\mathbf n}g\,d\ell/(2\pi)\), so harmonic reproduction yields \(\int s\,d\omega\le4B_N/N\).
For the single-valued real log \(u\) on this region one has \(u(0)=0,\ \Delta u^2=2|R/z|^2\).
Using \(g\le s,\ |R|\le N e^{-Ns/2}\) in Green's identity gives at most \(2N^2\int_0^1\log(1/r)r^{N-1}\,dr=2\) for the second moment, also at \(N=1\).

For every interior occurrence the reflected log exceeds the original log by \(G_x=\log|(1-\bar x z)/(z-x)|\) before weighting.
Thus \(\log|O|=u+\sum w_i G_x\) with repetitions.
Since \(G_x\ge0\) has mean \(\log(1/|x|)\) under \(\omega\), this time the cost is the **weighted** \(M_1\).
Cauchy–Schwarz gives \(\int|\log|O||\,d\omega\le\sqrt2+M_1\).
The disk logs of the reflected entries give holomorphic \(O,1/O\) with the prescribed positive center values.
For either \(f=O,1/O\) the [last-row formula](../../claims/Yin_C_G0917_v94.md#row) tests the value at zero of \((P+fQ)/z^{j-1}\) after vanishing of the first \(j-1\) coefficients.
Reversing the row differences gives the same complex Euclidean minimum as in v87.
The regularized submean costs \((j-1)\int s\,d\omega+\int|\log|O||\,d\omega\) plus at most \(\tfrac12\log(2+\epsilon)\) by the unit squared norm constraint and harmonic majorization of the polynomial squares.
Letting \(\epsilon\downarrow0\) proves the common upper estimate for every \(j\).

Constant one implies primitivity and permits each irreducible factor to have constant one after normalization.
For each such factor \(D\) the new weight is \(\sum_i w_i\operatorname{ord}_D R_i\).
Its absolute value is at most \(\sum_i |w_i|\operatorname{ord}_D R_i\).
Multiplicativity of reflection and the normalized logarithms preserves \(u,O\), while nonnegative degrees and measures give \(V'\le V,\ M'_1\le M_1\).
Removing zero totals leaves positive weights on each side and no common root across the two sides.
All cross resultants of the underlying integral factors are nonzero integers.
Their log moduli are multiplied by positive real products, so the weighted cross term is nonnegative.

With \(j=\max(1,\lceil V\rceil)\), the [v87 (2) lower estimate](../../claims/Yin_C_G0917_v87.md#energy) gives
\[
 \log\rho_j(O)\ge
 (1-V'/(2j))\bar F-\bar q_0
          +(\mathcal R/2+\mathcal D(F))/j .
\]
Here \(F=\tfrac12\log(e^{2p_0}+e^{2q_0})\) and
\(\bar F\ge\int\max(p_0,q_0)\,d\nu=(\|u\|_1+M'_1)/2\ge0\).
Thus the first term is at least \((\|u\|_1+M'_1)/4\).
The reciprocal interchanges the losses \(-\bar q_0,-\bar p_0\).
Averaging retains \((\|u\|_1-M'_1)/4\) on the lower side.
Consequently
\[
 \|u\|_1\le2\log2+4\sqrt2+4M_1+M'_1+16(j-1)B_N/N .
\]
This gives precisely (6) by \(j-1\le V\).
Empty sides, complete cancellation and \(V=0\) are allowed.
No Taylor integrality or restriction on the magnitude of the real weights enters (6).

### Coefficients and successive orders (v96 lines 145–180)

In line 157 take \(D=\prod_x(1-z/x)\) over the actual distinct finite poles of \(R\).
This is the minimal constant-one choice implicit in the argument.
Allowing extra zeros of positive depth would not justify \(m(D)\le L\).
For the specified choice all poles are simple, \(DR\) is polynomial, and the leading term at zero is \(+nc z^n\).
Jensen after removing \(z^n\) gives
\[
 \log(n|c|/t)\le m(DR/t)\le L+\sqrt5 V/t .
\]
Taking \(t=\sqrt5 V>0\) proves (7).
Only the upper estimate is asserted for general real weights.
The [v91 comparison](../../claims/Yin_C_G0917_v91.md#corrections) uses integrality for its separate lower bound.

For (1) the unweighted sum is bounded and \(M_1\le M_0/b+\delta=o(1)\).
A subsequence with \(V/n_1\) bounded would contradict divergence by (6), so \(n_1=o(V)\) and \(V\to\infty\).
At step \(i\) the quotient has leading discrepancy \(-a_{n_i}z^{n_i}\).
Dividing by that binomial power adds \(|a_{n_i}|\) copies of weight \(-\operatorname{sgn}(a_{n_i})\) and degree \(n_i\) each.
These preserve integrality of the entire unit series, all exterior data, \(L,M_1\) and the nontorsion residue.
By (7),
\(V_{i+1}=V_i+n_i|a_{n_i}|\le(1+\sqrt5 e^{1+L})V_i\).
For each fixed \(j\) this gives \(V_j=O_j(V)\).
Apply the already proved divergence to the \(j\)-th quotient and (6) with \(N=n_j\).
This gives \(n_j=o(V_j)=o(V)\) at that rank alone, with no bound uniform in growing ranks.

### The cleared difference (v96 lines 52–59 and 182–217)

Multiplying the exponents by \(k\) gives a ratio of constant-one integer polynomials, with \(X,Y\) each occurring \(k/b\) times and each \(P_i\) occurring \(|kc_i|\) times on its prescribed side.
If \(X=Y=1\) omit those entries, so no divisibility by \(b\) is needed.
Equality of the rational germs is equality of the rational functions.
By primitive factorization a reduced constant-one pair divides the corresponding entries of every such presentation.
Writing the original pair as \(DU,DW\) for the reduced \(U,W\), the difference has measure \(m(D)+m(U-W)\ge m(U-W)\).
The reduced difference is nonzero since the logarithmic derivative of the ratio has the surviving residue multiplied by \(k\).
This gives
\[
 0\le M'=m(U)+m(W)\le k M_1=o(k).
\]
This estimate allows \(M'\) to grow.

Suppose the reduced normalized cost is at most \(B\) along a subsequence.
For \(N=n_T\), uniqueness multiplies every exponent by \(k\) without changing its support, so \(t_N=T\) in [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement).
That estimate has an absolute constant for arbitrary degrees, sizes of exponents and \(M'\).
In particular its proof absorbs the terms involving the sum of absolute exponents via a logarithm bounded by \(O((1+T)(1+M')+\log(2+h_{1/N}))\).
The residual \(O((1+T)\log(2+h_{1/N}))\) is absorbed at cost \(O((1+T)^2)\).
The leading nonzero coefficient of the integral difference has modulus at least one.
Thus
\[
 \frac{h_{1/N}(U,W)}k
 \le C_1\left(B+(1+T)^2(1/k+M_1)\right).
\]
For every fixed \(T\) the last summand in parentheses is eventually at most one.

On the unit circle \(k u=\log|U/W|\) almost everywhere by the cleared presentation.
The [v26 (2)–(3) calculation](../../claims/Yin_C_G0917_v26.md#reflection) uses denominator \(k\) and operates at any positive integer \(N\).
At \(s=1/N\) the radial log density has norm at most \(4h_s/k\).
Undoing the damping through \(2N\) uses a bounded kernel, and subtracting the change of reflected exterior terms costs \(O(M'/k)\), since the individual integration lengths are at most twice their depths and the upper endpoints at most \(s\).
Thus the **positive-frequency** data \(-2\widehat u(n)\) admit real even interpolation of cost at most \(C_2(h_s+M')/k\).
There is no sign condition on those coefficients.

After division by \(k\) each cleared signed multiplicity gives its original weight, and a common factor contributes zero to the exterior difference at every base.
Hence (5) holds through \(H=2N\) with this new interpolant and the **original** v95 lists.
Neither \(M'\) nor a count of the \(|kc_i|\) copies replaces the small unweighted depth \(\delta\) there.
For example \(C=C_2(C_1(B+1)+1)\) works eventually for each fixed \(T\), with onset allowed to depend on \(T\).
Fix \(A,K,b_0,\delta_0\) from this one \(C,M_0\), then take an integer \(T>K\).
Eventually \(\log b\ge2A\) and the other thresholds hold, so the shortened endpoint is at least \(N\).
The first \(N\) exponents of \(Z\) have absolute mass at least \(T\).
This contradiction proves (4) for all presentations.
In particular \(A/B\) as a correction to the root gives \(XA^b,YB^b\) at \(k=b\) with the stated germ assumptions and no degree bound, even if \(b(m(A)+m(B))\to\infty\).

### Full powers, rational approximation and sufficiency (v96 lines 219–268)

Use the [v41 full lists](../../claims/Yin_C_G0917_v41.md#applications) from a monic irreducible unit minimum \(P\) of degree \(d\) and measure \(\mu>0\).
The products \(F_r\) are the reversed characteristic polynomials of the \(r\)-th powers of its integral companion matrix.
They have degree \(d\), constant one and measure \(r\mu\) even if some conjugates coalesce.
Every negative exterior label \(\beta^b\) has positive image \(\beta^{pb}\), and the main depth is \((p+1)b\mu\).
For \(b=p^j,\ j\ge1\), [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) gives
\(F_{pb}/F_b\equiv1\bmod p^{j+1}\) by reversal and unit division, also by inversion of the orientation in v25.
For \(\ell\ge1\) the scaled binomial coefficient has valuation
\[
 v_p\!\left(p^{(j+1)\ell}\binom{1/b}{\ell}\right)
   =\ell-v_p(\ell!)\ge1
\]
since every \(1-i b\) is a unit at \(p\).
At all other primes recursion divides by a unit.
This proves integrality of \(G\) for the entire formal series, including \(p=2\), with no degree or uniform prime restriction in this calculation.

Preservation of both field degrees makes the reversed full polynomials irreducible with simple roots.
Their measures differ, so they have no common zero.
All roots are nontorsion and the respective residues of \(G'/G\) are \(+1/b,-1/b\).
Since \(b\ge2\), addition of any integer order from a nonzero rational correction cannot cancel such a residue.
For the approximant \(A/B\) the required quotient is \(Z=GB/A\), with weights \(+1\) on \(B\) and \(-1\) on \(A\).
It is integral by unit inversion.
The multiplier \(B/A\) preserves the order of \(G-A/B\) in \(Z-1\).
Thus the original weighted degree is \(2d/b+\deg A+\deg B\), and the cleared difference in this orientation is \(B^bF_{pb}-A^bF_b\), proving both parts of (8).
Without degree preservation the same argument requires survival **after** correction.
At a root with signed full multiplicity \(r\) the new residue is \(r/b+\operatorname{ord}_x B-\operatorname{ord}_x A\).
Unequal power measures ensure a nontorsion divisor before correction.
The cyclotomic special case of v41 introduces no such cancellation at nontorsion roots.

If (9) fails for fixed \(c,C,M_0\), take thresholds \(b_0=s,\ \eta=1/s\).
This gives a sequence with \(b\ge s,\ m(A)+m(B)<1/s,\ \deg A+\deg B\le CN\) and order at least \(N=\lceil cd/b\rceil\) by \(BG\equiv A\bmod z^N\).
Since \(d/b\le N/c\), the ratio in (8) would be at least \(1/(2/c+C)>0\).
This proves existence of \(\eta,b_0\) depending only on \(c,C,M_0\), without an effective value or a coefficient bound.
The earlier pair height in [v94](../../claims/Yin_C_G0917_v94.md#arithmetic) is
\((m(A)+m(B)+\|\log|A/B|\|_1)/2\).
A lower bound for that height alone does not give (9).

Distinct nontorsion irreducibles of constant one are coprime, so \(P/Q\) with empty main lists gives the asserted order for \(P-Q\).
For \(1-z,1-z/2\) the absolute resultant is \(1/2\), so a single denominator prime allows a negative log resultant.
A shared nontorsion factor in a reducible pair can disappear entirely.
For instance the pure quotient \(Z=1-z^n\) with empty main lists has measure zero, bounded log norm and \(n_1=V=n\), illustrating why survival matters.

If the [unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract) fails, discard zero roots and take polynomials with positive log measures tending to zero.
Below \(\log2\) the leading and nonzero constant coefficients have modulus one.
A positive-measure irreducible factor supplies a shrinking nontorsion unit by additivity.
For [C0345 v421](../../claims/Yin_C_G0345_v421.md#norm), choose \(m_*\) killing torsion ratios of conjugates and set \(z=\alpha^{m_*},\ F=\mathbb Q(z),\ s=[\mathbb Q(\alpha):F]\).
Distinct conjugates of \(z\) never collide under positive powers.
The relative norm \(\xi\) is a unit with \(\xi^{m_*}=z^s\), so every positive power of \(\xi\) generates \(F\).
The absolute log height multiplies by \(s\) and degree divides by \(s\), preserving the total log measure exactly.
Use the degree of this representative in (8).
At the [first dyadic crossing](../../claims/Yin_C_G0917_v87.md#powers) for fixed \(0<u_0<(\log2)/48\) we have \(b\to\infty,\ u_0\le b\mu<2u_0\) eventually and \(3b\mu<6u_0<(\log2)/8\).
Thus on a subsequence of every such shrinking family, vanishing-cost models with order bounded below by a fixed positive fraction of the displayed degree, or with bounded normalized difference, would suffice by contradiction.
The construction is missing.
This gives no completion finding on [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the common problem.

### Source completeness and scope of reuse

I found the source identifications adequate for these uses.
I accept the established inputs at statement and applicability depth, using the recorded source inspections where indicated.
I made no new whole-source proof audit, priority determination or proof-assistant verification.

* I visually checked [Hungerford, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) for content, associates, primitive irreducibility over the fraction field and unique factorization over \(\mathbb Z\).
  I checked [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for integral matrices with exponent parameter \(j+1\).
  The [closed-walk argument](../../claims/Yin_C_G0345_v206.md#congruence) also works coefficientwise by applying the trace argument to each exterior power.
  I checked the direct [witness-one root calculation](../../claims/Yin_C_G0858_v4.md#root-test) and used the PS24 v1 identification there, Theorem 1.1 and Proposition 1.2, pp. 1–2.
  I compared [R1563](Yin_R_G1563_v1.md#finding) for the full-power orientation and [R0562 v541](Yin_R_G0562_v541.md#finding) for the norm argument with the [total measure normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization).

* I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) for Haar probability and total log measure and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for centered Jensen including boundary zeros.
  For the radial estimate I compared [R1543](Yin_R_G1543_v1.md#finding) and the [v20 disk calculation](../../claims/Yin_C_G0917_v20.md#ahlfors).
  Ahlfors (1935), §21 (B₁) and §26, counts distinct interior preimages of \(0,1,\infty\) with area counted with multiplicity and normalized by \(4\pi\) for the unit sphere.
  Integration to the doubled radius has absolute cost.
  The cylinder averaging charges \(M'\) and the nonzero-root part of \(m(U-W)\) once up to absolute factors.
  I compared [R1522](Yin_R_G1522_v1.md#finding) at the Euler recursion and [R1545](Yin_R_G1545_v1.md#finding) at the unrestricted radial interpolation.
  The concentration and degree assumptions of the main v26 application play no role.

* For the exact and stable v25 implications I checked the finite argument, including the one-sided occupancy bound, the two cutoffs acting on the same polynomial and the [finite hypotheses of C0147 v211](../../claims/Yin_C_G0147_v211.md#inputs).
  The harmonic columns give the requisite quadratic estimate and the free mean is removed by subtracting the constant mode.
  The two sieve errors hold in the interior.
  In the Ramanujan sum argument all dilation indices divisible by \(d\) must be regrouped before truncation, yielding \(d^{-1}\Delta_d u\).
  The progression estimates and fiber projections then give the reciprocal sum contradiction.
  For stability, smoothing on the bounded shift set in v25 leaves an even correction of norm at most \(3\sqrt2/10<1\), so the tolerance depends only on the variation bound.
  I used the independent coverage of [R1544](Yin_R_G1544_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding) and [R1527](Yin_R_G1527_v1.md#finding) for the unchanged finite estimates, including graph extraction and the stated [San20 v5](../literature/San20/Yin_U001.md#local-regularity) qualifications.
  The two propositions there apply before any global near-integrality hypothesis.

* I compared [R1548](Yin_R_G1548_v1.md#finding) and [R1557](Yin_R_G1557_v1.md#finding) for the kernels, variation and contour argument.
  The present v29 gives the [GMR18 derivative attribution](../literature/GMR18/Yin_U001.md#gmr18-u001), and v34 restricts its nearby count to retained occurrences.
  For the unchanged algebra and transfer I compared [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding).
  I used their source coverage of the Laurent factorization, disk zero counts and [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [Dimitrov](../literature/Smy08/Yin_U001.md#smy08-house) thresholds.
  The [v38 argument](../../claims/Yin_C_G0917_v38.md#coprime) preserves coprimality by independent Laurent parameters and descends the Bézout identity in the valuation ring.
  The v39 translations multiply the witness by a squared binomial denominator, preserve the smaller-scale exclusion and change the derivative parameter to \(N_i+d_i\).
  Neither step requires a bound on the number of witness zeros.

* I checked the relevant current v79, v86, v87, v91 and v94 arguments and compared [R1609](Yin_R_G1609_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding), [R1628](Yin_R_G1628_v1.md#finding), [R1639](Yin_R_G1639_v1.md#finding) and [R1647](Yin_R_G1647_v1.md#finding).
  The [disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) and Green identity of ABR01, p. 4, (1.1)–(1.2), apply with the smooth component and a small circle about zero removed as in v94.
  In v87 the normalized compression has log determinant twice the centered log volume.
  The trace limit pairs the two Fourier signs, and the crossing estimate uses the actual-degree resultant with damping loss \(sV_P V_Q\) before the factor \(1/2\).
  Passage at fixed length by lower semicontinuity preserves the lower bound, and reverse column elimination gives the product of minima.
  I retained the denominator loss and the v94 qualifications on order and division by \(N\).
  I do not assume byte identity for earlier findings after explanatory edits.

<a id="adoption"></a>
### Adoption and limitations

I verified the pre-assessment proof digests of v24, v25, v26, v39, v40 and v41 against R1543, R1544, R1545, R1561, R1562 and R1563 respectively.
After my substantive check of v95 I compared [R1648](Yin_R_G1648_v1.md#finding) and the newly selected [v95 decision](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list).
The adopted proof points to [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint) at line 84 and separates [first disagreement](../../claims/Yin_C_G0917_v40.md#error) from [regularized division](../../claims/Yin_C_G0917_v40.md#inverse) at line 340.
Reversing only those links in memory in the pre-assessment text reproduces the exact v95 digest above.
Both corrections preserve the inspected mathematics.
The [C0345 v422 proved decision](../../claims/Yin_C_G0345_v422.md#decision-all-exponents-count-reviewed) already selects [v421's norm argument](../../claims/Yin_C_G0345_v421.md#norm), despite the earlier submission in v421 being open.

No further mathematical repair or upstream adoption is required for these uses.
For acceptance the responsible agent should select the v96 statement and all five argument sections below, explicitly record the applicable dependencies and select this finding.
The two uses of v95 have different horizons.
The actual finite inputs are the v94 real-weight domain and row arguments, the v87 lower estimate and the v24 and v26 radial estimates.
The arithmetic application uses v41 with v25 for the full root, v86 for the unit reduction, the v87 crossing and the C0345 norm argument.
The earlier v41 difference theorem, v91 coefficient estimate and v94 pair-height comparison provide context at the indicated scopes.
No downstream version, stronger assertion about nonintegral polynomials, uniformity in growing rank or construction of approximating models is certified here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v96 statement](../../claims/Yin_C_G0917_v96.md#statement) | Whole fixed candidate, (1)–(9), hypotheses, all variants, applications, quantifiers and sufficient criterion. |
| [Finding](#finding) | [v96 costs](../../claims/Yin_C_G0917_v96.md#costs) | Germ and boundary conventions, raw weighted degree, support, clearing, arbitrary presentations and both empty-list cases. |
| [Finding](#finding) | [v96 boundary](../../claims/Yin_C_G0917_v96.md#boundary) | Euler integrality, all signs in (5), multiplicities, symmetry, exterior depths and the infinite-list proof of divergence. |
| [Finding](#finding) | [v96 contact](../../claims/Yin_C_G0917_v96.md#contact) | Complete proof of (6), both degree and measure conventions, real weights, domain, reciprocal, cross resultants and every constant. |
| [Finding](#finding) | [v96 ranks](../../claims/Yin_C_G0917_v96.md#ranks) | First order, (7) at every scale, minimal pole denominator, successive divisions and all fixed ranks in (3). |
| [Finding](#finding) | [v96 difference](../../claims/Yin_C_G0917_v96.md#difference) | Complete proof of (4), cancellation, growing cleared measure, radial cost through twice the endpoint and choice of rank. |
| [Finding](#finding) | [v96 approximation](../../claims/Yin_C_G0917_v96.md#approximation) | Both parts of (8), degree preservation and its replacement, (9), original-variable corollary, limitations and conditional gap reduction. |
| [Finding](#finding) | [v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | Uniform finite (2) and its infinite consequence under (1), constants, endpoints and range used in v96. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Signed labelled occurrences, inverse phases, small unweighted depth, power condition and infinite-list quantifiers. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Shallow interpolation, derivative, pole clearing and rank-dependent bound (3)–(5). |
| [Finding](#finding) | [v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | Both depth cutoffs, summability, commutator and uniform first-quarter conclusion (6)–(8). |
| [Finding](#finding) | [v95 spacing](../../claims/Yin_C_G0917_v95.md#spacing) | Main Fejér approximation, auxiliary error, stability and fixed-rank spacing (9)–(11). |
| [Finding](#finding) | [v95 angles](../../claims/Yin_C_G0917_v95.md#angles) | Restricted contour, exclusion of additional labels, integer count, iteration and both signs (12)–(14). |
| [Finding](#finding) | [v95 boundary](../../claims/Yin_C_G0917_v95.md#boundary) | Modification of v40 (4), exact dependence on the zero count, mass and limits. |
| [Finding](#finding) | [v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | Failure sequence, horizon, witness construction, all scales, fixed-rank contradiction and passage to the infinite list. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and multiplication by the clearing power. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | (1) for distinct constant-one integral polynomials at any endpoint, counting occupied indices only. |
| [Finding](#finding) | [v24 absorption](../../claims/Yin_C_G0917_v24.md#conclusion) | Independence of absolute exponents and linear dependence on total measure. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Finite lists, (7), free mean and kernel estimates. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | Fixed tolerance (9) chosen at a uniform variation bound. |
| [Finding](#finding) | [v25 full powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16), full coefficient congruence and integral root for the inverse ratio at any prime power. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4), signed frequencies and interpolation through twice the endpoint for arbitrary total measure. |
| [Finding](#finding) | [v29 kernels](../../claims/Yin_C_G0917_v29.md#commutator) | Maximal function for measures, kernel and translation bounds with the changed weights in v95. |
| [Finding](#finding) | [v29 approximation](../../claims/Yin_C_G0917_v29.md#spacing) | Both Parseval identities and the main degree only. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | Maximal estimates and simultaneous circle choice on retained labels before sign balance. |
| [Finding](#finding) | [v36 denominator](../../claims/Yin_C_G0917_v36.md#statement) | Ordered specialization, zero face, line restriction, absolute integrability and strict threshold in part 2. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#statement) | Analytic bounds, replacement witnesses and actual pole counts in parts 1 and 2. |
| [Finding](#finding) | [v37 integral](../../claims/Yin_C_G0917_v37.md#blaschke) | Only degree-sensitive step of part 3 and its replacement by the additional depth term. |
| [Finding](#finding) | [v39 zero face](../../claims/Yin_C_G0917_v39.md#zero-face) | (6) with exclusion strictly below the chosen scale. |
| [Finding](#finding) | [v39 finite agreement](../../claims/Yin_C_G0917_v39.md#finite) | (7) before the first failed coefficient, including bounded horizons. |
| [Finding](#finding) | [v40 derivative transfer](../../claims/Yin_C_G0917_v40.md#statement) | (1)–(4), unchanged proof steps and uniformity in each fixed scale multiple with the v95 modification. |
| [Finding](#finding) | [v41 power setup](../../claims/Yin_C_G0917_v41.md#statement) | Full multiplicities, exterior power rule and cyclotomic comparison. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Integral root, power measures, original degree and dyadic crossing. |
| [Finding](#finding) | [v79 five groups](../../claims/Yin_C_G0917_v79.md#actual) | Kernel signs, conjugation on the circle and scale for v94 and (7). |
| [Finding](#finding) | [v86 normalization](../../claims/Yin_C_G0917_v86.md#statement) | Primitive cancellation over the integers and constant-one normalization. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#outer) | Positive-center logarithms and passage at boundary zeros. |
| [Finding](#finding) | [v86 reduction](../../claims/Yin_C_G0917_v86.md#criterion) | Shrinking unit minima from failure of the unrestricted positive gap. |
| [Finding](#finding) | [v87 entries](../../claims/Yin_C_G0917_v87.md#statement) | Multiplicative reflection, positive branches, real weights, empty sides and coprimality. |
| [Finding](#finding) | [v87 lower estimate](../../claims/Yin_C_G0917_v87.md#energy) | (2) at finite length on both orientations, actual resultant, energy sign and denominator loss. |
| [Finding](#finding) | [v87 crossing](../../claims/Yin_C_G0917_v87.md#powers) | Fixed dyadic threshold and length for the new representative degree. |
| [Finding](#finding) | [v91 comparison](../../claims/Yin_C_G0917_v91.md#corrections) | Upper estimate of (6) and separate integrality premise for its lower estimate. |
| [Finding](#finding) | [v94 domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | (4)–(5) for individual real exponents, all distinct singularities and regular domain. |
| [Finding](#finding) | [v94 moments](../../claims/Yin_C_G0917_v94.md#green) | Green identity, probability, second moment and (7) including the sharper real-scale bound. |
| [Finding](#finding) | [v94 logarithm](../../claims/Yin_C_G0917_v94.md#transfer) | Green signs, absolute weights and multiplicities with no approximant. |
| [Finding](#finding) | [v94 row](../../claims/Yin_C_G0917_v94.md#row) | Complex Euclidean minimum and regularized submean for the reflected product and its inverse. |
| [Finding](#finding) | [v94 comparison](../../claims/Yin_C_G0917_v94.md#arithmetic) | Pair height and its scope relative to (9). |
| [Finding](#finding) | [C0345 v421 norm](../../claims/Yin_C_G0345_v421.md#norm) | Exact total measure for a unit generating the same field under all positive powers. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, probability normalization and multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen after monomial removal and integrable circle zeros. |
