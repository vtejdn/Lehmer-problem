---
author: Yin
---

# Independent review of angular coverage for several power maps and the mixed product

<a id="finding"></a>
## Whole-proof finding on C0917 v45

**I recommend acceptance of [C0917 v45](../../claims/Yin_C_G0917_v45.md#statement) at its stated scope.**
At 2026-12-12T23:48 UTC I found no mathematical gap in (1)–(6), the two sufficient conditions on the primes or the passage to the infimum.
The varying maps cost \(hW(\mathcal Q)\) in (5), and the divergence argument needs this cost to be \(o(\log b)\).
This review makes no adoption or Task decision.

Yin is the human record author.
I reviewed as a separate Codex agent with no role in developing or repairing the proof.
I received the fixed candidate and checking scope without proposer discussion, defense or a prior verdict on it.
I worked through the statements, proofs and required dependency premises before comparing the earlier project findings listed below.
My input was the 10,430-byte working text of Yin_C_G0917_v45.md, lines 1–196, SHA-256 `6385E249BCC557CB979B765F0EE71C88B853DB22E09D83FEF913522E91550EF5`.
The assessment is by mathematical reasoning, with the indicated reuse of checked inputs and no proof-assistant verification.

### What the contour supplies before any powering (lines 49–100)

The input in [v34 (1)](../../claims/Yin_C_G0917_v34.md#statement) is a finite signed list with repetitions, \(N\ge1\) integral and positive-frequency interpolation through \(N\) by a complex measure.
The angle is that of \(1/\gamma_j\), so the summand before division by \(bn\) is
\(\epsilon_j e(-n\theta_j)(e^{nu_j}-e^{-nu_j})\).
For a nonempty list \(M_0>0\).
No conjugation symmetry is needed in (5).

I checked [v34 through (11)](../../claims/Yin_C_G0917_v34.md#balance) with only this input.

* On retaining \(S=\{j:Nu_j\ge(\log b)/2\}\), the two Poisson modulations at \(\pm N\) in [v26 (8)](../../claims/Yin_C_G0917_v26.md#test) give \(e^{vn}+e^{-vn}\) at \(|n|\le N\) at cost at most \(2e^{vN}\).
  Integrating from zero to \(u_j\), translating by \(+\theta_j\) and weighting by \(\epsilon_j/b\) costs at most \(2(e^{Nu_j}-1)/(bN)\).
  Summing this over the omitted labels costs at most \(2M_0/\sqrt b\).
* For \(D_j=(z-z_j)/(1-\bar z_j z)\), the coefficient of \(z^n\) in \(zD_j'/D_j\) for \(n>0\) is \(-\gamma_j^n+\bar\gamma_j^{-n}\), and its boundary values form the Poisson kernel of mean one.
  Thus in [v34 (3)–(4)](../../claims/Yin_C_G0917_v34.md#meromorphic) the two series agree through \(N\), and the unsigned product \(B\) clears the interior poles of \(W\).
  The symbol \(t_+\eta(t)\) has derivative of bounded variation, so the sampled second differences sum absolutely to \(O(1/N)\) and the kernel has bounded integral norm.
  With \(|S|/(bN)\le 2M_0/(b\log b)\) this gives \(\|BW\|_1\ll H+M_0\).
  In \(-bN z^{N-1}W\) the only interior principal parts are \(\epsilon_j/(z-z_j)\) summed over \(S\).
  The contour therefore counts signed occurrences exactly, including at a removable pole after cancellation.
* In [v34 (5)–(8)](../../claims/Yin_C_G0917_v34.md#contour), disjoint witnessing arcs with triple enlargements give the weak bound \(3(\|BW\|_1+\sum_{j\in S}u_j)/A\).
  At density \(T(x)\le A\) and aperture \(C_*\), the Poisson integral and the sum of \(1-|D_l|^2\) are bounded by the same integral of \(O(u/(u^2+\|x-t\|^2))\) against the defining measure, with \(u=u_j\).
  Doubling the distance from \(u\) gives a summable geometric bound \(O(A)\), including the whole-circle case.
  Only nearby labels **in \(S\)** need counting, and their comparable masses in an arc of length \(O(u)\) give \(O(A)\) occurrences.
  The far factors are bounded away from zero on the smaller disk, so their negative logarithms sum to \(O(A)\).
  Averaging the near majorants \(\log(C_2/|t-s_l|)\) on \([\rho,2\rho]\) costs at most \(\log(C_2/\rho)+2\) per label by scaling.
  A radius avoiding the finite forbidden set thus gives v34 (6) on a whole circle with constants depending only on \(M_0,C_*\).

For \(y=Nu_j\ge L\ge(1+\varepsilon)\log b\), the center belongs to \(S\).
Assume \(\|x-\theta_j\|\le C_*u_j\) and \(T(x)\le A\) with \(A\ge1\).
The circle length is at most \(4\pi\rho u_j\) and \(|z|^{N-1}\le c_0^{-1}\exp(-y+2C_1\rho y)\).
The count is bounded in modulus by
\[
 C_3 A b y\exp\big(-y+C_3\rho y+C_3 A\log(2/\rho)\big).
\]
Here \(C_3\) may be enlarged independently of all map data.
For any \(\varepsilon>0\), \(\log b-y\le-\beta_* y\) with \(0<\beta_*=\varepsilon/(1+\varepsilon)<1\).
For \(0<\rho\le\min(\rho_0,\beta_* /(4C_3))\) and \(A\le\beta_* y/(4C_3\log(2/\rho))\) as in v34 (10), the two positive losses are at most \(\beta_*y/4\) each and \(A\le y\).
Thus \(C_3 y^2 e^{-\beta_* y/2}<1\) uniformly for \(y\ge L\) once \(L\) is sufficiently large.
This calculation also works directly for \(\varepsilon>1\).
The integer vanishes, forcing a negative occurrence within the error \(2C_1\rho u_j\) of each such positive center in log radius plus circular distance.
This is the last step borrowed from the v34 iteration.

### One exceptional set for each product and phase (lines 95–141)

Fix \(C_*=2C+2\) before choosing \(\rho_*\).
In addition to the stated pointwise restrictions we can impose \(2\sum_k\delta_k\le\log 2\), since \(\sum_{k\ge0}(k+1)^{-2}<\infty\).
Then \(-\log(1-\delta_k)\le2\delta_k\) gives the product bound.
Write
\[
 g(s)=\log(2/\rho_*)+2\log(1+\Omega(s)).
\]
We have \(g(s)\ll_{\rho_*}\log(2+\Omega(s))\) even at \(s=1\), and \(2^{\Omega(s)}\le s\) bounds \(g(s)/s\) uniformly.
Hence all \(A(s)=\beta_*sL/(8C_3g(s))\) are at least one for the same sufficiently large \(L\).

Every map on inverse angles is \(x\mapsto qx+a/h\) with \(e(a/h)=\bar\zeta\).
Composing it after \(x\mapsto sx+l/h\) gives multiplier \(qs\) and residue \(ql+a\bmod h\).
The original maximal function is the same at every step.
For each fixed pair \((s,l\bmod h)\) the inverse image preserves probability length by the \(s\) equal branches, regardless of \(\gcd(s,h)\).
Thus even choices made differently at each occurrence and at each angle cost at most
\[
 O_{M_0}(1+H)\sum_{s\in\mathcal S}\frac{h}{A(s)}
 \ll_{M_0,C,\varepsilon}\frac{(1+H)h}{L}
                 \sum_{s\in\mathcal S}\frac{\log(2+\Omega(s))}{s}.
\]
In particular a product reached by different words, even of different lengths, has one threshold for all those words and at most \(h\) phases.
The proof needs no independence or injectivity, and the implied constant is uniform in the sizes and number of the maps.

For a positive start take \(s=1,l=0\).
For a negative start one application of (4) gives \(s=q\), \(y\ge qL\) and \(c_0\le C\) because the circular distance increases by at most \(q\) while the depth multiplies by \(q\).
In both cases after \(k\) balance steps, \(\Omega(s)\ge k\) by additivity and \(q\ge2\).
Consequently \(g(s)\ge\log(2/\rho_k)\).
Since \(y\ge sL\prod_{a<k}(1-\delta_a)\ge sL/2\),
\[
  A(s)\le\frac{\beta_*y}{4 C_3\log(2/\rho_k)} .
\]
This verifies the factor eight and explains why revisiting a product at another depth incurs no additional exceptional set.

Outside the union the contour now gives the required negative partner.
Powering that partner multiplies the preceding depth by at least \(q(1-\delta_k)\ge3/2\), preserving \(y\ge L\) and the product lower bound with \(qs\).
The new distance is at most \(q(c_k+\delta_k)u_j\), so
\(1+c_{k+1}\le(1+c_k)/(1-\delta_k)\le2(1+C)\) by iteration from the start.
This stays within the fixed aperture and indefinite growth contradicts \(u_j\le M_0\).
An empty negative list precludes even the first partner, and an empty list has zero coverage.
If \(\mathcal Q\) is empty, (4) forces no negative labels and \(W=\log2\).
In all cases \(hW\ge\log2\), so length at most one covers bounded \(L\).
The union estimate alone gives no corresponding decay for the sum of lengths counted with multiplicity.

### The full integral root and the fixed ranks (lines 146–156)

I use [v41 (1)](../../claims/Yin_C_G0917_v41.md#statement) with its constant-one integer polynomials, positive integers \(b\to\infty\), \(G\in1+z\mathbb Z[[z]]\) and fixed strict measure bound.
The surviving nontorsion zero or pole makes \(X-Y\ne0\).
Failure of divergence gives a subsequence with \(m(X-Y)\le C_0 b\) for one finite \(C_0\).
No inequality between \(m(X)\) and \(m(Y)\) is needed here.
Common exterior factors count in both lists for the unsigned mass \(m(X)+m(Y)\).

Successive binomial division fixes each integer \(e_n\) as minus the remaining coefficient of order \(n\).
The exponents of \(X/Y\) are \(be_n\) and the coefficients of \(-\log G\) are \(l_n=\sum_{d\mid n} e_{n/d}/d\).
Finite support would identify the rational quotient to all orders at zero with a finite binomial quotient, impossible by the surviving divisor.
This uses integrality at every order, including for ranks chosen later and after any corrections.

For [v41's starting order](../../claims/Yin_C_G0917_v41.md#indices) I checked the following dependencies without the common power condition.

* At \(n_T\) the count for \(X/Y\) is exactly \(T\).
  The charge of \(X-Y\) away from zero is at most \(m(X-Y)\) because its first nonzero coefficient is a nonzero integer.
  By [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) the radial log maximum divided by \(b\) is \(O(C_0+(1+M_0)(1+T)^2/b)\).
  This is bounded independently of a fixed \(T\) after its own threshold.
  The successive discrepancy bound in [v24](../../claims/Yin_C_G0917_v24.md#conclusion) divided by \(b\) bounds total root exponent mass through this rank by some \(W_T\), allowed to depend on \(T\).
* At \(s=1/n_T\) the density \(-2b^{-1}\log|X/Y|\) on radius \(e^{-s}\) has absolute integral at most four times the radial log maximum divided by \(b\).
  Undamping through \(2n_T\) by [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) uses a bounded even cutoff.
  The subtracted exterior correction has phase \(e(-n\theta_j)\) and integral of \(e^{vn}\) from \(-u_j\) to \(-u_j+2\min(s,u_j)\), weighted by \(\epsilon_j/b\).
  The upper endpoint is at most \(s\) even at a crossing, and the lengths sum to at most \(2M_0\).
  Poisson probabilities for \(v\le0\) and the same cutoff for \(0<v\le s\) give bounded cost.
  Hence \(l_n=\widehat\sigma(n)+r_n\) through twice the endpoint with a single real even measure by conjugation symmetry.
  This agrees with [v28 (3), (6)](../../claims/Yin_C_G0917_v28.md#reflection), whose count test eventually holds at any fixed rank.
  In that proof [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) also gives the radial bound there, and [C0147 v213 (7)](../../claims/Yin_C_G0147_v213.md#pair) applies with weights \(\epsilon_j/b\), center bound \(e^{-M}/16\) for \(M=m(X)+m(Y)\), and no count hypothesis through twice the endpoint.
  The column at \(d\) has density \(-2\log|1-e(dx)|\), with coefficients \(1/j\) at \(jd\) and squared \(L^2\) norm \(2\sum_{j\ge1}j^{-2}\).
  Subtracting \(\sigma\) from the sum of columns weighted by \(e_d\) therefore interpolates \(r_n\) **through \(n_T\)** at cost \(O(1+W_T)\).
* In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) take \(\Lambda=e^{M_0}\) and the unsigned product \(B_S\) itself, of constant one and boundary modulus \(e^{M_S}\).
  I checked why its first bound allows one deletion count \(k_0\) for all fixed \(T>k_0\).
  With \(L_b=(\log b)/10\), the shallow bands telescope separately for each label at total integral cost \(O(M_0(1+L_b)^2e^{L_b}/b)\).
  The retained counts satisfy \(\sum_m |S_m|/m\le2M_0/L_b\) by geometric summation per label.
  The differentiated product costs \(O_{M_0}(|S_m|/(bm))\) after projection.
  Moving the multiplier costs two of the five powers of kernel decay and uses total variation \(2\pi e^{M_{S_m}}|S_m|\).
  Hence the integrated factors multiplying one maximal function sum to \(O_{M_0}(1/L_b)\).
  Its underlying measure has bounded mass at this fixed \(T\), so the smoothed exterior term tends to zero in measure.
  The full smoothed list has \(L^2\) norm \(O(W_T)\), making its integral on the exceptional set \(o_T(1)\).
  Off that set the reflected measure has rank-independent cost.
  This gives the first-quarter bound by [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation).
* After removal of that quarter, only harmonics one through three remain through \(n_T\), of total weight less than two per entry.
  In [v29 (17)](../../claims/Yin_C_G0917_v29.md#spacing) the weighted squared coefficient sum of the product is \(e^{2M_S}J\), \(J=|S|\).
  Its degree-\(d\) Fejér approximation thus has squared error at most \(e^{2M_S}J/(d+1)\).
  The conjugate multiplier needs coefficients only up to \(n+d\) at order \(n\).
  Through \(n_T-d\) the inverse cutoff then costs at most \(2W_T\|p_{\rm cut}\|_\infty\sqrt{J/(d+1)}\) per coefficient at a variation bound independent of \(T,d\).
  Fix [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) at that variation first, then choose \(d=C_T'J\) to meet the tolerance, with zero error if \(J=0\).
  Since \(J/n_T\le10M_0/\log b\), eventually \(d\le n_T/2\).
  Adding the first-quarter bound gives \(k_0\) independent of \(T\).

At \(N=n_{k_0+1}\) an empty retained list would bound \(k_0+1\) nonzero integer entries by \(k_0\) in absolute sum.
Thus \(N\ge(\log b)/(10M_0)\), taking a positive upper bound if necessary.
In particular \(D=N/\log b\ge1/(10M_0)>1\) because \(10\log2/8<1\).
At any fixed \(T>k_0\), [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) gives \(N>n_T(1-10C_T'M_0/\log b)\).
Eventually \(n_T\le2N\) and \(0\le n_T-N\le20 C_T'M_0 D\).
The interpolation cost \(H\) in (5) at \(N\) is now fixed independently of the maps and of the later choice of \(T\).

### Witnesses and every required scale (lines 156–162)

Write \(m_*=\lfloor\sqrt{ND}\rfloor\) for the horizon called \(h\) in [v41](../../claims/Yin_C_G0917_v41.md#witness).
It is unrelated to the rotation order \(h\) of v45.
Then \(m_*/D=\sqrt{\log b}+O(1/D)\to\infty\), \(m_*/N\to0\) and \(K=\sum_{l\ge0}e_{N+l}z^l\) is integral with \(K(0)\ne0\).
Subtract all harmonics of columns strictly before \(N\).
The remaining coefficients below \(N\) vanish and those from \(N\) through \(N+m_*-1<2N\) are \(e_n\).

For each fixed \(0<\alpha_0<1\) retain \(Nu_j\ge\alpha_0\log b\).
The Poisson calculation at \(N+m_*\) absorbs the rest at cost at most \(2M_0 b^{\alpha_0(1+m_*/N)-1}=o(1)\).
All removals respect conjugation and signs.
In v41 (8) the negative logarithmic derivative contributes the exterior coefficient multiplied by \(n/N\) and the smooth positive cutoff supplies the reflected part with that same weight.
After division by \(z^N\) the result is regular at zero and the coefficient at \(0\le l<m_*\) is exactly \((1+l/N)e_{N+l}\).
No analytic convergence of \(K\) is used.

The original witnesses take \(\alpha_0=1/2\).
The product \(B_*\) is inner with \(|B_*(0)|\ge e^{-M_0}\) and at most \(M_0D/\alpha_0\) factors.
The actual poles are at most simple even at coincidences and their total logarithmic mass is at most \(M_0<(\log2)/8\).
The product clears all poles, and both \(B_*\) and \(A_*=B_*F_*\) have real Taylor coefficients.
The cutoff kernel gives a bounded integral and the derivatives cost at most \(M_0/(\alpha_0 b\log b)\) on the boundary.
The shift preserves boundary moduli, giving a uniform \(H^1\) bound for \(A_*\).
These checks of [v40 (1)](../../claims/Yin_C_G0917_v40.md#statement) also hold for each other fixed cutoff.

On a compact rectangle \(v_-\le\Re s\le v_+\), \(|\Im s|\le T_0\), \(v_->0\), a pole after \(z=\exp(i\theta-s/R)\) requires
\[
 R u_j=\Re s,\qquad
 \|\theta/(2\pi)-\theta_j\|\le T_0/(2\pi R)\le T_0u_j/(2\pi v_-).
\]
This handles all lifts with the same probability normalization, using any fixed positive aperture at least \(T_0/(2\pi v_-)\).

1. On every subsequence with \(1\le R=o(D)\), take \(L=v_-N/R\).
   Then \(L/\log b=v_-D/R\to\infty\), so (5) with, for example, \(\varepsilon=1\) gives \(o(1)\) by (6).
   Such rectangles contain all required compact sets, and this condition is vacuous on bounded subsequences of \(D\).
2. At \(R=D\) and \(v_->1\), use \(L=v_-\log b\) and \(0<\varepsilon\le v_--1\).
   The probability is again \(o(1)\), even for bounded \(D\).
3. At \(R=D\) and \(v_+<1\), take \(v_+<\alpha_0<1\) for this rectangle only.
   Every retained point satisfies \(Du_j\ge\alpha_0\), so the probability is zero.
   These replacements preserve \(K,m_*,N\).
   No exclusion on the line itself or uniform estimate as the rectangle approaches it is needed.

### The constant independent of the multiple

I checked [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) with the preceding witnesses and the quantifiers just verified.
In particular its proof does not impose a common power through any auxiliary hypothesis.

* The simultaneous normalization for the entropy step preserves the quotient and gives a real pair with squared coefficient sum at most two and center denominator bounded below by \(c>0\).
  The [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) with parameter \(c/2\) costs at most \(c/8\) in rounding and less than \(c/4\) on restoring the tails.
  Hence the small combination has coefficients below \(c/2\) in modulus.
  Removing the common initial monomial and using the integer constant of \(K\) forces the denominator polynomial to have nonzero constant.
* At a first disagreement \(1\le j<\lfloor CD\rfloor\) one has \(j/N\to0\) for fixed \(C\).
  The smaller-scale condition passes to horizon \(j\) since \(j\le CD\).
  The binomial presentation in [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) through \(j-1\) suffices because the differentiated denominator has zero constant.
  Truncating differentiated factors at \(j\) leaves quadratic error \(O(j/N)\) in v40 (7), against an initial coefficient of modulus at least \(c\).
  For each regularized binomial ratio, \(\|1-(1-z^d)/(1-\rho z^d)\|_{H^2}^2=(1-\rho)/(1+\rho)\) uniformly in \(d\ge1\).
  Choosing \(\rho\) first and then the index gives losses at most \(c/8\) each and hence \(3c/4>c/2\).
  The pairs chosen before fixing \(C\) therefore work for every fixed \(C\).
* The capped first disagreement divided by \(D\) tends to infinity by testing successively larger fixed multiples.
  Shortening at the first discarded exponent with ratio tending to infinity preserves this property.
  After stabilization and reduction, [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) gives the initial unit and binomial divisibility of the zero-weight part using only the smaller scales.
  Its mean logarithm is zero by additivity and nonnegativity for integral factors.
  For [v37](../../claims/Yin_C_G0917_v37.md#statement), both the shortened horizon and \(N\) divided by \(D\) tend to infinity.
  The two open regions off the line use the rectangle exclusions, while the actual pole mass and boundary integral use the original witnesses.
  Thus the reduced denominator has logarithmic measure strictly below \((\log 2)/8\), and the quotient has absolute integral at most \(H_A=\sup\|A_*\|_{H^1}\).
  The eventual signs give the order and finite positivity in [v36, assertion 2](../../claims/Yin_C_G0917_v36.md#statement).
  Its arithmetic threshold uses a reciprocal minimum of degree \(d>1\) with half the roots expanding at the house \(e^w\ge2^{1/(4d)}\), forcing \(dw/2\ge(\log 2)/8\).
  The contradiction uses the strict upper bound and leaves only a constant sign as denominator.
* The reduced numerator has coefficient moduli at most \(H_A\).
  Its \(t\) nonzero integral terms specialize to distinct integer frequencies eventually.
  The circle integrals tend to the Haar integral since each fixed nontrivial character eventually has zero mean.
  [JKS24, Theorem 1.1(i), v2, pp. 3–4](../literature/JKS24/Yin_U001.md#jks24-u001) gives \(26H_A\ge\sum_{j=1}^t1/(j+1)\ge\log((t+2)/2)\) by periodicity.
  Hence \(L_*=2(1+H_A)e^{26H_A}\) in v40 (9) suffices after cancellation.
  The shortened horizon eventually exceeds \(CD\), covering every integer \(0\le j<CD\) also for nonintegral \(CD\).

Now choose one integer \(T>k_0+L_*\) and then one fixed \(C>1+20C_T'M_0\).
The orders \(n_{k_0+1},\ldots,n_T\) lie in \([N,N+CD)\) eventually and contribute at least \(T-k_0>L_*\) units of absolute mass.
This contradicts (4) of v40 as in [v41 (11)](../../claims/Yin_C_G0917_v41.md#exclusion).
It proves the general divergence under (4) and (6) of v45, with no switch to a growing tested rank.

### Multiplicative cost and sufficient conditions (lines 37, 51–59 and 167–181)

For a finite prime set the integers in the semigroup correspond once each to vectors of nonnegative prime valuations.
The geometric series give total reciprocal weight \(U\).
Under weights \(1/(sU)\), the exponent at \(p\) has probabilities \((1-1/p)p^{-a}\) for \(a\ge0\), hence mean \(1/(p-1)\).
Therefore
\[
 \mathbb E\Omega=\sum_{p\in\mathcal P}\frac1{p-1}
 \le2\sum_{p\in\mathcal P}\frac1p\le2\log U,\qquad
 W(\mathcal P)\le U\log(2+\mathbb E\Omega)\le U\log(2+2\log U).
\]
The mean is finite before concavity is applied, and the empty set gives equality with \(U=1\).
A composite generating set gives a subset of the semigroup on its prime divisors, proving finiteness in (3).
Since \(2+2t\le(2+t)^2\) for \(t\ge0\), (1) implies \(W(\mathcal P)=o(\log b)\) for the primes dividing \(n\).

Put \(k=\omega(n)\).
Each factor decreases with its prime, so use the first \(k\) primes.
[Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one and exponent three gives \(\pi(x)=\operatorname{li}(x)+O(x/\log^3 x)\).
In particular \(p_k\ll(1+k)^2\).
In \(\sum_{p\le x}1/p=\pi(x)/x+\int_2^x\pi(t)t^{-2}\,dt\) the error is bounded since \(\int_2^\infty dt/(t\log^3t)<\infty\), and the main term is \(\log\log x+O(1)\).
This is the [partial summation in C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility).
Here the logarithm of each factor is \(1/p+O(p^{-2})\), giving one power of \(\log(2+k)\) in \(U_n\).
For bounded \(k\) the cost is bounded.
If \(b\ge n^\eta\) for fixed \(\eta>0\), then \(k\le\log n/\log2\), \(U_n=O(\log(2+\log n))\) and \(U_n\log(2+\log U_n)=O(\log^2(2+\log n))=o(\log b)\).
Both implications concern the prime condition alone along \(b\to\infty\).

### Mixed product, all corrections and limits (lines 10–44 and 183–196)

The full \(F_j\) is the reversal of the characteristic polynomial of the \(j\)-th power of the integral companion matrix of \(P\).
It has constant one and integer coefficients.
Repeated powered roots keep every multiplicity, so \(m(F_j)=\sum_\beta j\log^+|\beta|=j\mu\) even after a drop in minimal degree.
Positivity of \(\mu\) agrees with [Kronecker's criterion for a nonzero minimum](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Indeed if all conjugates had modulus at most one, the full monic power polynomials of fixed degree would have bounded integral coefficients, leaving only finitely many possible powers of the nonzero unit.

For \(p\mid n\) pair \(d\mid r/p\) with \(pd\), and write \(m=n/(pd)\).
Then \(v_p(m)=v_p(n)-1\).
The [full characteristic congruence](../../claims/Yin_C_G0345_v206.md#congruence) at exponent parameter \(v_p(n)\), applied to the companion matrix raised to \(m/p^{v_p(m)}\), gives \(F_{pm}\equiv F_m\bmod p^{v_p(n)}\) after reversal.
Equivalently the [coefficient powering map](../../claims/Yin_C_G0911_v1.md#digits) fixes integral inputs modulo \(p\) and gains one digit on each further iteration.
Opposite Möbius signs give either orientation of the ratio, and inversion at constant one preserves the congruence.
Every divisor is paired for this prime.
Thus \(P_n/Q_n\equiv1\bmod p^{v_p(b)+1}\) for each \(p\mid b\).

For \(a=v_p(b)>0\) and \(l\ge1\) the valuation of \(p^{(a+1)l}\binom{1/b}{l}\) is \(l-v_p(l!)\ge1\), since every \(1-ib\) is a unit at \(p\) and \(\sum_{j\ge1}\lfloor l/p^j\rfloor<l\), including at two.
Writing \(P_n/Q_n=1+p^{a+1}Z\) gives \(Z\in z\mathbb Z_p[[z]]\), so each coefficient in the binomial expansion uses finitely many powers of \(Z\).
At \(p\nmid b\) the coefficient recursion divides by a unit.
Uniqueness over \(\mathbb Q\) identifies the roots at all primes, giving the integral constant-one root to **all orders** in [v25 (16)–(17)](../../claims/Yin_C_G0917_v25.md#mixed), trivially also at \(b=1\).
The corrected root is this series times \(A/B\), again integral with constant one.

The corrections contribute zero logarithmic measure.
Before cancellation the sum and difference for \(X=A^bP_n,\ Y=B^bQ_n\) are respectively
\[
 n\mu\sum_{d\mid r}1/d=M_n,\qquad
 n\mu\sum_{d\mid r}\mu_{\rm M}(d)/d
       =n\mu\prod_{p\mid n}(1-1/p)>0 .
\]
Thus some net exterior contribution survives, and \(X-Y\ne0\).
For each negative exterior occurrence \(\beta^{n/d}\), \(d\) has an odd number of distinct prime factors and any \(p\mid d\) gives the positive occurrence \(\beta^{n/(d/p)}\).
This verifies (4) on the original lists with \(h=1\), including coincident bases and primes dividing \(n\) only once.
No degree preservation, consistent choice of prime or distinctness of images is required.

The infima are finite and nonnegative since \(A=B=1\) is allowed and every difference is a nonzero integer polynomial.
A bounded normalized subsequence would give corrections within one of each unnormalized infimum, adding at most \(1/b\) after division.
The general divergence applies to these very choices, a contradiction.
This proves (2) also for moving prime sets and for \(M_n\) tending to zero, staying bounded away from zero or oscillating under the same strict bound.
The earlier v25 lower estimate uses \(\min(\log b,\log(1/M_n))\) and only gives a diverging factor when both arguments diverge.
No existence of a shrinking family is asserted.

For squarefree \(n\) the supplied \(b\) is one.
In the full lists for the quotient by the same product at \(-z\), a negative occurrence of maximal modulus \(\max_\beta|\beta|^n>1\) would require a still larger positive modulus in (4).
The rotations in (4) preserve moduli, so the obstruction persists.
There is no general conclusion here for that quotient, the threshold \(M_0=(\log2)/8\) or failure of (6).
The proof supplies no opposing upper comparison and leaves the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) open.

### Dependency evidence and source completeness

I found adequate identification and support for the invoked results at these scopes.
I accept the recorded external statements under their inspected hypotheses and normalizations.
I did not re-audit entire external proofs, determine priority or compute effective thresholds.

* I compared [R1557](Yin_R_G1557_v1.md#finding) for the signed residue and local contour and [R1563](Yin_R_G1563_v1.md#finding) for the fixed ranks, witnesses and final contradiction.
  The v41 proof before its assessment reproduces the R1563 digest.
  The v34 proof reproduces the R1557 digest on removing only the explicit restriction to \(S\) in the near count, which is the restriction used here.
  Neither earlier common-power conclusion supplies the new iteration.
* I used [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding) and [R1546](Yin_R_G1546_v1.md#finding) for the unchanged radial, finite interpolation, reflection and fixed-rank inputs.
  The proof prefixes of v24–v28 and C0147 v213 reproduce their respective review hashes.
  In particular I rely on the reviewed finite estimates of v25 at bounded interpolation cost, with the source qualifications in R1544, independently of its vanishing-measure consequence.
  For [R1548](Yin_R_G1548_v1.md#finding) I checked the current v29 rank argument directly.
  Its full-file digest `F9099CB386123EBCC79437364FC6A366A7AE6790D045C952428E62B0B1A8ED3B` agrees with [R1564](Yin_R_G1564_v1.md#finding) at the overlapping passages.
  I do not assume byte identity with R1548's earlier candidate.
* The v40 proof before assessment matches [R1562](Yin_R_G1562_v1.md#finding).
  I rely on that inspection and R1563 for the underlying ordered-group, meromorphic limit and denominator arguments at the interfaces checked above.
  The strict numerical input is [Dimitrov v1, Theorem 1, p. 1](../literature/Smy08/Yin_U001.md#smy08-house) after [Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) supplies reciprocity, with \(2^{1/8}<5/4<\theta\) for the real root \(\theta>1\) of \(x^3-x-1\).
  The corrected Ronkin locator in v37 is §2, p. 482, (1) of PR04b and concerns normalization only.
* The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) use integrable boundary logarithms and total measure with multiplicity.
  I used the [disk Poisson formulas](../literature/ABR01/readme.md#selected-poisson-attribution), [GMR18 v2, §7, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) as now cited in v29 and the circle covering proof there.
  For the prime estimate I compared [R1387](Yin_R_G1387_v1.md#finding) and Ked07 at the partial summation step only.
  For full powers I checked the local proofs and R1544's mixed-product application of Mazur–Petrenko, Theorem 1.1(ii), p. 184, and the [witness-one specialization of Pomerat–Straub v1, Theorem 1.1 and Proposition 1.2](../../claims/Yin_C_G0858_v4.md#root-test).
  No rotated estimate, minimal-degree descent or unrestricted gap is an input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v45 statement](../../claims/Yin_C_G0917_v45.md#statement) | Entire mixed-product statement (1)–(2), sequences, full lists, strict bound, two sufficient conditions, infima and comparison with v25. |
| [Finding](#finding) | [Power maps](../../claims/Yin_C_G0917_v45.md#maps) | All definitions and hypotheses of (3)–(5), signs, complex measures, rotations, uniformity, empty and repeated lists. |
| [Finding](#finding) | [Exceptional angles](../../claims/Yin_C_G0917_v45.md#iteration) | Full proof of (5), local contour input, constants, one threshold per integer product, phases, both starts, induction and bounded cutoffs. |
| [Finding](#finding) | [One difference](../../claims/Yin_C_G0917_v45.md#application) | Entire implication under (6), full root, fixed ranks, interpolation, witness construction, all scale and subsequence cases and uniform contradiction. |
| [Finding](#finding) | [Multiplicative sum and full powers](../../claims/Yin_C_G0917_v45.md#primes) | Geometric weights, concavity, prime asymptotics, (1) to (6), full extraction, mass identities, occurrence maps, uniform corrections, (2) and all limitations. |
| [Finding](#finding) | [C0917 v34 data](../../claims/Yin_C_G0917_v34.md#statement) | Finite occurrences, interpolation (1), inverse angles and arc normalization only. |
| [Finding](#finding) | [v34 residues](../../claims/Yin_C_G0917_v34.md#meromorphic) | Shallow removal, derivative signs, boundary norm and signed integer (4). |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | Maximal measure (5), near count in the retained list, geometry and uniform circle estimates (6)–(8). |
| [Finding](#finding) | [v34 balance](../../claims/Yin_C_G0917_v34.md#balance) | (9)–(11) without a power hypothesis, choice of aperture and summable relative errors. |
| [Finding](#finding) | [C0917 v41 hypotheses](../../claims/Yin_C_G0917_v41.md#statement) | Integer sequence, constant terms, full formal root, mass and surviving divisor, with the old common power hypothesis replaced. |
| [Finding](#finding) | [v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, estimates (5)–(6) and interpolation before the old angular invocation. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | (7)–(9) for every fixed cutoff, integer horizon, real coefficients, analytic norms, degree and pole mass. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Lifts (10), smaller scales, replacement witnesses below one and the rank contradiction in (11), with v45 (5) substituted. |
| [Finding](#finding) | [C0917 v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | All hypotheses for (4), original and replacement witnesses, bounded scales and order of quantifiers. |
| [Finding](#finding) | [v40 small combination](../../claims/Yin_C_G0917_v40.md#entropy) | Normalization and real collision to the strict coefficient threshold. |
| [Finding](#finding) | [v40 first error](../../claims/Yin_C_G0917_v40.md#error) | Prior horizon, differentiated product, truncated error and integer leading coefficient. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Uniform regularization and order of limits for pairs independent of the multiple. |
| [Finding](#finding) | [v40 reduced quotient](../../claims/Yin_C_G0917_v40.md#limit) | Diverging horizon, specialization, initial unit, mass, integral and one-line exclusion. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Bound (9), support estimate after cancellation and strict upper endpoint in (4). |
| [Finding](#finding) | [C0917 v39](../../claims/Yin_C_G0917_v39.md#statement) | Subsequence condition, hypotheses and scope of (6) and (7) in v40. |
| [Finding](#finding) | [C0917 v37](../../claims/Yin_C_G0917_v37.md#statement) | Scale ratios and distinct uses of the pole, mass and integral conclusions. |
| [Finding](#finding) | [C0917 v36](../../claims/Yin_C_G0917_v36.md#statement) | Assertion 2 at the reduced integral denominator with zero-weight divisibility, integrable quotient and strict threshold. |
| [Finding](#finding) | [v36 threshold](../../claims/Yin_C_G0917_v36.md#arithmetic) | Conjugate count, reciprocity, degree and house constant in (6). |
| [Finding](#finding) | [C0917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial recursion and multiplication of exponents only. |
| [Finding](#finding) | [C0917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer specialization of (1) at a fixed occupied order after corrections. |
| [Finding](#finding) | [v24 discrepancy](../../claims/Yin_C_G0917_v24.md#conclusion) | Scaled first coefficient and recursion for mass at a fixed rank. |
| [Finding](#finding) | [C0917 v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Kernel bound and exact finite interpolation (7) at rank-independent cost. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | Error tolerance in (9) at a fixed variation bound before the rank choice. |
| [Finding](#finding) | [v25 mixed products](../../claims/Yin_C_G0917_v25.md#mixed) | (16), paired divisors, composite root and full multiplicities, with (17) used for comparison only. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Undamping, exterior crossings and interpolation through the doubled endpoint. |
| [Finding](#finding) | [v26 modulation](../../claims/Yin_C_G0917_v26.md#test) | Identity (8), both frequency shifts and integrated cost with the inverse-angle convention. |
| [Finding](#finding) | [C0917 v27](../../claims/Yin_C_G0917_v27.md#statement) | Charge and rank hypotheses in (4) as used by v28. |
| [Finding](#finding) | [C0917 v28](../../claims/Yin_C_G0917_v28.md#statement) | Count (2) and fixed-rank mass in (3) only. |
| [Finding](#finding) | [v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Real even measure in (6) through twice the endpoint with no count at that longer range. |
| [Finding](#finding) | [C0917 v29 input](../../claims/Yin_C_G0917_v29.md#statement) | Actual bounded-cost quotient, integrality, infinite support and signs. |
| [Finding](#finding) | [v29 uniform deletion](../../claims/Yin_C_G0917_v29.md#bounds) | First bound of (A) for the unsigned product itself and the order of the constants. |
| [Finding](#finding) | [v29 interpolation](../../claims/Yin_C_G0917_v29.md#reflection) | Rank-independent reflected cost and rank-dependent exponent mass. |
| [Finding](#finding) | [v29 scales](../../claims/Yin_C_G0917_v29.md#scales) | Telescoping shallow bands and summing retained counts per label. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Poisson normalization, differentiated product, variation and band projection. |
| [Finding](#finding) | [v29 maximal estimate](../../claims/Yin_C_G0917_v29.md#commutator) | Weak bound for a circle measure and summable integrated factors in (C). |
| [Finding](#finding) | [v29 early indices](../../claims/Yin_C_G0917_v29.md#interior) | Fixed-rank exceptional integral and uniform first-quarter bound. |
| [Finding](#finding) | [v29 harmonic cutoff](../../claims/Yin_C_G0917_v29.md#endpoint) | Three harmonics, uniform variation and exact agreement through the endpoint. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | Fejér error, inclusive shortening and stability in the first part of (A). |
| [Finding](#finding) | [v29 fixed ranks](../../claims/Yin_C_G0917_v29.md#ranks) | Inequality (18), nonempty list at the starting rank and conversion to additive distance. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive harmonic columns and the factor two on the probability circle. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | The last-prime bound and partial summation for (3) only. |
| [Finding](#finding) | [C0147 v213](../../claims/Yin_C_G0147_v213.md#pair) | Signed weights, center lower bound and finite recursion (7) for prefix mass. |
| [Finding](#finding) | [C0147 v199](../../claims/Yin_C_G0147_v199.md#collision) | Real collision through tail restoration at line 119, before exactness. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full monic powering and the gain of one prime digit in (3). |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence, prime-power parameter and reversal including coincidences. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, local binomial integrality and coefficient recursion at all other primes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability integral, total measure, multiplicities and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros and initial monomial removed where necessary. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker criterion for the nonzero irreducible unit minimum and total measure. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke boundary derivative with repetitions and constant scaling. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, error exponent three, no numerical threshold. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), factor 1/26, indices starting at one and reduction to a period. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold and reciprocal conclusion at the arithmetic step of v36. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1 bound in degree greater than one at the stated scope. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective for scope comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted infimum and absence of a completion conclusion. |
