---
author: Yin
---

# Root contributions to the two measures of a rational approximation

## Finding

At 2026-12-27T08:25 UTC I found **no mathematical gap** in the two finite bounds (3) or the sufficient condition (4) of [C345 v986](../../claims/Yin_C_G0345_v986.md#statement).
The constants depend only on \(\delta,K\).
The conclusion assumes coprimality of \(PD,A\) and leaves the selection of roots with the required costs open.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I checked the entire 270-line working candidate with SHA-256 `00D4DFDB46C50E09619DEC45B6C564D175D1D204CDE8CC5177F60E326ADFAA09`, including its final scope paragraph.
I received the fixed input, the review questions, the governing instructions and the main agent's startup information.
I formed my initial findings from the candidate and the necessary mathematical passages of its inputs before consulting their decisions, local source inspections, relevant earlier findings and the historical approximation in L493.
I used no development discussion, author defense or prior assessment of v986.

### The common norm and the order of agreement

Write \(r=\deg A\), \(e=\deg X\) and \(a=A(0)\).
Since \(n>r\) and \(B\ne0\), we have \(X(0)=a\ne0\) and \(r<n\le e=n+\deg B\le(1+K)d\).
In particular \(n/e\ge\delta/(1+K)\).
All measures here are total natural logarithmic measures with probability arclength.
The root formula gives \(0\le\log|a|\le\min(m(X),m(A))\), \(m(X)=m(P)+m(D)\) and \(T\ge1\).

In C345 v961 (1) the two entries are \(X/a,A/a\), both with constant term one, the auxiliary entries are \(1,1\), the order is \(n\) and the degree bound is \(e\).
The auxiliary height is zero and the sum of normalized measures is \(T-1-2\log|a|\).
Coprimality gives a nonzero integral resultant before scaling.
The actual degrees give
\[
 \frac{\log^-|\operatorname{Res}(X/a,A/a)|}{e}
 \le \frac{e+r}{e}\log|a|\le 2\log|a|.
\]
This includes \(r=0\).
Restoring \(\log|a|\) and adding at most \(\tfrac12\log 2\) gives \(\bar F\ll_{\delta,K} T\), with \(\bar F\ge m(X)\).

I checked the continuity and uniformity needed from the comparison in v961.
Its energy controls the integral of the squared radial derivative with factor \(1/2\) by integrating \(j^2e^{-2|j|y}\) in \(y\).
At radius \(\epsilon s(t)\), the Lipschitz bound keeps the relative change within \(\sqrt\epsilon\) on the arc of radius \(\epsilon s(u)/\sqrt\epsilon\) about the input angle \(u\).
The omitted fixed-radius kernel mass is \(O(\sqrt\epsilon)\), giving the lower mass bound used for the nonnegative differences \(F-L_C\) there.
The one-sided loss per reflected factor is at most \(\epsilon s(t)/2\).
In the continuation step the averaged interior-root errors are bounded by the crossing integral even at a singular radius, since the singularity in the scaled variable is logarithmic.
The normalized Poisson integrals are locally bounded on the right half-plane by the complex kernel estimate and the crossing threshold.
Convergence in measure to zero on the real segment thus forces every locally uniform subsequential limit to vanish at the fixed \(\epsilon\).
Choosing \(\epsilon\) and then the small coefficient in the last integral before fixing the exceptional-set constants gives dependence only on the agreement fraction in (1).

For C917 v87 the lists have one entry each, of weight one, with nonzero constant terms and no common root.
In (11) there the two differences from the smoothed log norm have opposite monotonicities in the log ratio, so their energy pairing is nonpositive.
Smoothing the first factor and evaluating it at the second smoothed point introduce damping \(e^{-2t}\) at smoothing depth \(t\), costing at most \(t\) per cross pair by the squared distance identity.
In (10) the reflected scalar of the first polynomial cancels the normalization of its bases, leaving the subtraction of \(e\,m(A)\) from the log resultant.
This gives \(2\mathcal D(F_t)\le(e+r)\overline{F_t}-\log|\operatorname{Res}(X,A)|+ter\).
The moduli converge uniformly for each pair and the limiting squared norm has positive minimum.
Passing first on finite frequency sets and using integrality gives (5) with both Fourier signs, without a uniform lower bound on that minimum.

### Poisson sampling and the denominator

For \(M_j=\sum_{x\in S}w(x)^j\) we have \(|M_j|\le |S|\), hence \(E_d(S)\le-|S|^2\log(1-\rho^2)\).
The series at the sampled points converges absolutely since \(\rho<1\).
The discrepancy is \(2\Re\sum_{j>0}\widehat f(j)\rho^j M_j\).
Cauchy–Schwarz with \(\sum_{j>0}j|\widehat f(j)|^2=\mathcal D(f)/2\) gives exactly (6).
Reality of \(f\) supplies the conjugate negative frequencies for every choice of \(S\).
No symmetry or separation of the points is needed.

For an interior zero \(\alpha\), the squared modulus of \(1-\bar\alpha z\) exceeds that of \(z-\alpha\) by \((1-|\alpha|^2)(1-|z|^2)\).
Reflection therefore gives the stated majorant with multiplicities.
Circle factors have the boundary logarithm series in \(L^2\) by square summability and radial convergence.
A scalar adds its log modulus and an initial power of \(z\) contributes a nonpositive term in the disk.

Put \(g=n-r\ge\delta d\).
Every denominator root satisfies \(x\ne0\) and \(x^nB(x)=-A(x)\ne0\).
For an interior root use the majorant for \(B\) and the circle inequality \(|B|\le\sqrt2\exp F\) to get (7).
At a circle root \(|B(x)|=|A(x)|=\exp F(x)\).
For \(|x|>1\), the left side of (7) is \(\log|A(x)|-r\log|x|\), the log modulus of the reversed conjugate polynomial at \(1/\bar x=w(x)\).
Its boundary logarithm is \(L_A\le F\).
At a finite place with \(|x|_v\le1\) integrality bounds \(|B(x)|_v\) by one.
For \(|x|_v>1\), integrality gives \(|A(x)|_v\le |x|_v^r\) and the same identity makes the local left side nonpositive.

The strictly positive Laurent polynomial \(|X|^2+|A|^2\) has frequencies in \([-e,e]\).
The scalar Fejér–Riesz factor can be chosen of degree at most \(e\) with no zeros in the open disk.
Strict positivity excludes circle zeros as well.
After normalization its constant modulus at zero is \(\exp\bar F\) by the root formula.
For each factor the inequality \(|1-\rho v|^2\ge\rho|1-v|^2\) on \(|v|\le1\) loses at most \(1/(2d)\) in passing from \(U_F(\rho z)\) to the upper bound for \(U_F(z)\).
This works on the closed disk even for parameters arbitrarily near the circle.

For a primitive irreducible factor \(Q\) take one root \(x\) and the field \(\mathbb Q(x)\).
With \(|p|_p=p^{-1}\), the weight \(e_v f_v\) times \(\log|B(x)|_v\) is \(-\operatorname{ord}_v(B(x))\log\mathrm N v\).
The product formula cancels these terms with the sum over all complex embeddings, counting both conjugates of a nonreal pair.
The remaining weighted sum of \(\log^+|x|_v\) is \((\deg Q)h(x)=m(Q)\), including \(\log|\operatorname{lc}Q|\) from the finite places.
Adding with the exponents in \(D_1\) accounts for every root and leaves only a unit scalar by primitivity.
Thus, with \(N=\deg D_1\),
\[
 g m(D_1)\le N\big(\bar F+\tfrac12\log2+e/(2d)\big)
                   +\sqrt{2\mathcal D(F) E_d(D_1)}.
\]
Division by \(g\) gives the second bound of (3), including \(D_1=\pm1\).

### The variable radius and its harmonic extension

The boundary logarithms are integrable even at repeated zeros.
Almost everywhere \(0\le f\le F+\tfrac12\log2-L_X\), since \(F\ge L_X\).
Hence \(\bar f\ll_{\delta,K} T\).
The measure in the crossing estimate is \(f\,d\nu\).
At a positive crossing continuity and strict decrease give equality, and \(s_0\le\sqrt{\bar f/(c_0 n)}\).
For zero mass the crossing is empty.
In v956 the dyadic ball of radius \(2^j s_0\) carries at least \(c_0n(2^j s_0)^2/(16(j+1)^2)\) for some \(j\), since otherwise the annular sum is below threshold.
Disjoint selection at each \(j\) covers the discarded centers within three chosen radii, giving a summable cost \(O(2^{-j}(j+1)^2\bar f/(c_0n))\).
The same bound with threshold divided by three controls the Lipschitz majorant.
Indeed for \(D(t,u)<r_0=s_0(u)\) we have \(r_0^2+D(t,v)^2\le3(r_0^2+D(u,v)^2)\) for every \(v\).
Consequently \(\bar s_1\ll 1/d+\bar f/n\) for fixed \(c_0\).

Parseval at fixed difference gives the double integral for \(\mathcal D\) since the squared geometric sum has integral \(|j|\) for frequency \(j\).
Nonnegative integration permits this calculation for \(s_1\).
On \(s_1(t)\ge s_1(u)\), the squared difference divided by the squared chord is at most \(C\min(1,s_1(t)^2/D(t,u)^2)\).
Integration over distances up to \(\pi\) costs \(O(s_1(t))\), also for \(s_1(t)>\pi\).
Symmetry gives \(\mathcal D(s_1)\ll\bar s_1\).
The added constant in \(s\) changes only the mean, so \(\bar s+\mathcal D(s)\ll_{\delta,K} T/d\).

For \(s_1(t)\le y\le1\) the crossing integral at \(y\) is at most \(c_0n\).
The kernel bound gives \(U_f(z)\le C_0c_0ny\le ny\).
For \(0<y\le1\) and \(y<s_1(t)\), put \(b=y+1/d\le\min(2,2s_1(t))\).
The arc \(D(t,u)\le b/4\) has probability \(b/(4\pi)\), \(s_1(u)\ge s_1(t)/2\) there and \(K_b\ge c_1/b\) by its explicit formula.
Thus \(c_2=c_1/(8\pi)\) suffices and \(y>U_s(\rho z)\) is impossible in this case.
For \(y\ge1\) use \(K_y\le\coth(1/2)\) and the constant part of \(s\).
These choices prove (8) with absolute kernel constants and no upper restriction on \(T/d\).

### The positive part and the signs of the logarithmic masses

For \(v(z)>0\) away from zero, \(U_{L_B}-U_{L_X}\le U_f\le ny\).
The two polynomial majorants and \(A=X-z^n B\) give \(u\le\log 2\) there, also at a zero of \(A\) in the extended sense.
At zero, \(u(0)=\log|a|-m(X)\le0\).
The positive floor of \(s\) makes \(v<0\) near the boundary and \(U_s(\rho z)\) is smooth and harmonic across the closed disk.
This argument needs no regularity or radial parametrization of the level set \(v=0\).

Write \(q=\chi_\epsilon(v)\).
It has compact support in the disk and equals \(-\log|z|\) plus a smooth harmonic function near zero.
The chain rule away from zero and the outward flux of the singular term give
\[
 \Delta q/(2\pi)=-\delta_0+\mu_\epsilon,\qquad
 d\mu_\epsilon=\chi_\epsilon''(v)|\nabla v|^2\,dA/(2\pi).
\]
Testing against a cutoff equal to one near the support gives \(\mu_\epsilon(\mathbb D)=1\).
This positive density is supported in \(0<v<\epsilon\) and vanishes at critical points.
At each distinct interior root \(x\) of multiplicity \(k_x\), \(u=k_x\log|z-x|\) plus a smooth harmonic function.
Its mass in \(\Delta u/(2\pi)\) is \(+k_x\).
The two singular sets are disjoint because \(a\ne0\).

On the punctured region use the boundary integrand \(u\partial_\nu q-q\partial_\nu u\) with normals pointing into the removed disks.
Dividing by \(2\pi\), the inner boundary at zero contributes \(u(0)\), and the one at \(x\) contributes \(k_x q(x)\).
The remaining terms vanish as \(O(r'|\log r'|)\) for hole radius \(r'\).
For fixed \(\epsilon\) the density is smooth near all roots, so logarithms are locally integrable against it even when a root lies in the transition region.
It follows that
\[
 \sum_x k_x q(x)=\int u\,d\mu_\epsilon-u(0)\le\log 2-u(0).
\]
One can shrink the holes separately for each fixed polynomial.
The sum is finite and the error per occurrence in replacing \(q\) by \(v_+\) is at most \(\epsilon\).
This proves (9) for arbitrary clusters and multiplicities, including roots exactly on the zero level.

### Selection, absorption and scope

For a selected interior root of depth \(y\) we have \(y=(y-U_s(\rho x))_++\min(y,U_s(\rho x))\).
The first terms are nonnegative and their sum is bounded by (9).
The other terms are bounded by the positive samples, so extra folded points can be included before applying (6) to the entire selected multiset.
This order permits cancellation in the power sums even when the selection omits conjugates.
The mean and energy in (8) give a cost \(O_{\delta,K}(|S|T/d+\sqrt{T E_d(S)/d})\), proving the first bound of (3).
The empty selection is allowed since \(u(0)\le0\).

Let \(J\) be the total omitted interior depth.
The root formula gives \(m(A)=\log|a|+L_A(S)+J\).
Using \(m(D)=m(D_1)+m(D/D_1)\) twice gives
\[
 T\le 1+\log 2+2m(P)+2m(D/D_1)+J+C\big(R(S)+2R(D_1)\big).
\]
Under (4) this is at most \(1+\log 2+5H+3C(c+\sqrt c)T\).
The indicated choice of \(c\) absorbs the last term independently of the degrees and heights.

For L493 write \(d=2k\ge2\).
The coefficient system has \(2k+2\) unknowns and \(2k+1\) equations.
A nonzero solution has two nonzero entries of the same initial order \(b\le k\) because \(P(0)=1\).
Removing \(z^b\) leaves \(n=2k+1-b\) and \(\deg A\le k-b\), giving \(g\ge k+1\).
The residual common factor of \(A,D\) is invertible at zero, so its removal preserves the agreement.
Every prime dividing all coefficients of \(D\) divides those of \(A\) by agreement through degree \(n-1\).
Joint primitivity therefore gives primitive \(D\).

Coprimality with \(P\) still needs checking for reducible inputs.
For example \(P=(1-z)(1-z^2+z^3)\), \(D=1+z+z^2\) and \(A=1-z^2\) give \(PD-A=z^5(1-z)\).
These data satisfy L493 (1) with \(d=4\) and \(\gcd(A,D)=1\).
The polynomials \(PD,A\) share \(1-z\).
The candidate claims the order and primitivity observations at this point.
Its explicit coprimality hypothesis holds for a reduced pair when \(P\) is irreducible and \(\deg A<d\).

I also tested repeated roots in the automatic degree range.
For \(k\) a power of two take \(A=(1-2z)^k\), \(D=(1+3z)^k\) and \(P\) the Taylor polynomial of \(A/D\) through degree \(2k\).
The coefficients are integral and modulo two the truncation is \(1+z^k+z^{2k}\), so \(\deg P=2k\) and its odd leading coefficient excludes a root at \(1/2\).
Thus (1) holds with \(n=2k+1\) and \(\delta=1/2\).
The full energies are \(-k^2\log(1-\rho^2/4)\) and \(-k^2\log(1-\rho^2/9)\) respectively.
Here the denominator measure \(k\log 3\) comes entirely from finite places.
Bounded omissions require all but boundedly many copies on each side.
This test illustrates the possible costs and makes no assertion about inputs with measures tending to zero.

### Source evidence and review limits

I checked the cited local source inspections and accepted their statements at the indicated interfaces without reopening originals or auditing the original proofs.
Den09 v1, §1, supplies the circle and root conventions.
For absolute height I used Smy08 v2, pp. 322–327, with the local weights of BGH21 v5, §2, p. 4.
The degree factor identified in the Den09 inspection is essential here.
Hay59, electronic edition, Part I §1.2, centered (1.2), covers boundary zeros.
DR10, author survey, §1, p. 2, supplies the complex scalar factorization for the strictly positive weight.
I found no unresolved source issue in these uses.

I checked the current input passages directly and compared the listed earlier findings only at their applicable interfaces.
The mathematical text of v961 through its last prose newline matches the working digest in R2168.
I used the normalization in the open v379 solely for comparison and derived both flux signs directly.
The single circle in v984 and the automatic construction in L493 give context.
No conclusion here assumes the other results of those materials or supplies an unrestricted choice satisfying (4).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0345_v986.md#origin) | I checked the role of the earlier single circle and the scope of selection. |
| [Finding](#finding) | [C345 v986](../../claims/Yin_C_G0345_v986.md#statement) | I checked every hypothesis, both inequalities, the omitted costs and the quantifiers in (4). |
| [Finding](#finding) | [Common norm](../../claims/Yin_C_G0345_v986.md#joint) | I checked scaling, the agreement fraction, the resultant and both estimates in (5). |
| [Finding](#finding) | [Poisson sampling](../../claims/Yin_C_G0345_v986.md#sampling) | I checked the Fourier signs, arbitrary multisets, the factor in (6) and the polynomial majorant. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0345_v986.md#denominator) | I checked (7), radial damping, local weights, nonmonic factors and multiplicities. |
| [Finding](#finding) | [Variable radius](../../claims/Yin_C_G0345_v986.md#barrier) | I checked the crossing integral, Lipschitz bound, energy and all three ranges in (8). |
| [Finding](#finding) | [Variable region](../../claims/Yin_C_G0345_v986.md#jensen) | I checked the positive part, both flux signs, limiting sum, minimum and numerator estimate. |
| [Finding](#finding) | [Remaining input](../../claims/Yin_C_G0345_v986.md#scope) | I checked the agreement order, primitivity and limits of automatic application. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the probability integral, natural logarithm, integrability and total root formula. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the distinction between absolute height and the total measure. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, local degrees and leading coefficient. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | I checked the scalar statement, degree bound and zero-free choice for positive data. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula with multiplicities and circle zeros. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the prime ideal order, ramification index and residue degree. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#statement) | I applied (1) to the normalized complex pair with both auxiliary entries one. |
| [Finding](#finding) | [Common logarithmic norm](../../claims/Yin_C_G0345_v961.md#energy) | I checked the signed pairing, kernel multiplier and radial derivative integral. |
| [Finding](#finding) | [Lipschitz radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the threshold change by the triangle inequality and the real kernel bound. |
| [Finding](#finding) | [Boundary comparison](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the lower bound on mass and the signed and absolute errors used in (1). |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_G0345_v961.md#comparison) | I checked the root errors and continuation at the fixed small radius. |
| [Finding](#finding) | [Height bound](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the dependence of the constants in the comparison used for (5). |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#statement) | I checked the reflected factors and the mean of their logarithms. |
| [Finding](#finding) | [Two entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked unit weights, constants and the actual degrees of the resultant. |
| [Finding](#finding) | [Boundary energy](../../claims/Yin_C_G0917_v87.md#energy) | I checked (3) for the integral pair and the scaled complex pair. |
| [Finding](#finding) | [Root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked (9) through (11), damping, the sign and passage to the limit. |
| [Finding](#finding) | [C345 v956 crossing](../../claims/Yin_C_G0345_v956.md#radius) | I checked (3) for finite positive measures and both thresholds in the proof. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v956.md#radial) | I checked (5) through (7), including the majorant for initial powers and scalars. |
| [Finding](#finding) | [Real kernel](../../claims/Yin_C_G0345_v956.md#scale) | I checked the bound on the averaging segment used in v961. |
| [Finding](#finding) | [Complex kernel](../../claims/Yin_C_G0345_v956.md#propagation) | I checked the compact bounds and the Taylor subsequence used in v961. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the single-factor logarithm series at circle zeros. |
| [Finding](#finding) | [C147 v96 weight](../../claims/Yin_C_G0147_v96.md#projection) | I checked the weight, maximum degree and scalar normalization. |
| [Finding](#finding) | [C147 v96 factor](../../claims/Yin_C_G0147_v96.md#sections) | I checked the spectral factor and padding by zero parameters. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked only the product formula and the absolute height convention. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local weights in (16) and their extension to a quotient. |
| [Finding](#finding) | [C345 v379](../../claims/Yin_C_G0345_v379.md#identity) | I compared the normalization of the planar Laplacian only. |
| [Finding](#finding) | [C345 v984](../../claims/Yin_C_G0345_v984.md#cost) | I compared the use of a single interior circle and a uniform maximum. |
| [Finding](#finding) | [L493](../../ledger/Yin_L_G0493_v1.md#question) | I checked (1), removal of the common power and factor, and joint primitive normalization. |
| [Finding](#finding) | [C345 v961 decision](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) | I checked the selection of the complex comparison (1). |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | I checked selection of the radius and Poisson estimates. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | I checked selection of the energy inequality and its arithmetic term. |
| [Finding](#finding) | [C147 v96 decision](../../claims/Yin_C_G0147_v96.md#decision-weighted-bezout-prediction) | I checked the scalar factorization input. |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | I checked the selected height and valuation conventions. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | I checked the selected embedding normalization. |
| [Finding](#finding) | [C917 v5 decision](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | I checked the selection for the boundary series. |
| [Finding](#finding) | [C345 v379 decision](../../claims/Yin_C_G0345_v379.md#decision-row-dirichlet-submitted) | I checked the open status of the comparison. |
| [Finding](#finding) | [C345 v984 decision](../../claims/Yin_C_G0345_v984.md#decision-initial-rational-agreement) | I checked the scope of the earlier estimate. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I compared the inspected v961 comparison, radial transfer and uniformity. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | I compared the crossing and reflection checks in v956. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | I compared the resultant and energy calculations in v87. |
| [Finding](#finding) | [R1349](Yin_R_G1349_v1.md#finding) | I compared the degree and closed disk normalization in v96. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I compared the local degrees and product formula in v279. |
