---
author: Yin
---

# Independent review of surviving roots of unity and the conjugate measures

## Finding

At 2026-12-30T08:18 UTC I found no mathematical gap in the [statement of C992 v3](../../claims/Yin_C_G0992_v3.md#statement), its entire argument through (14), the count or the spectral corollary.
I reviewed the working file with SHA-256 `DF4A3F02DE06E62DE50D759735C2A20368CA7DBCDD67DD92D3EC8861C9FBB1A3`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I received the fixed input, the mathematical scope and specific questions about the proof, with no development dialogue, defense or previous verdict on this candidate.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings with their bindings and local source evidence.
This finding covers the intermediate claim only.

### The pencil and the three logarithmic derivatives

Inversion of the roots gives \(P(X)=\prod_\alpha(1-\alpha X)\) and \(t_{-j}=t_j\).
The unit end coefficients make the recurrence invertible on finite residue tuples, and symmetry permits the same lift at opposite positions, including a singleton at \(T/2\) for even \(T\).
The coefficient at each positive multiple of \(T\) in \(Y/H\) is \(-2g=-r_0\).
Subtracting this series from \(\partial P/P-g\) gives coefficients \(r_j-t_j\) for \(j>0\) and constant zero.
Thus \(L/A\) has an integral expansion after division of the difference by \(D\), so multiplication by \(A\) gives integral \(L\).
The top coefficients in the numerator of \(L\) cancel, giving end coefficients \(1,-1\) for all three entries in degree \(n=T+d\).

Separability and positive measure for this irreducible \(P\) give \(DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0\) at every root.
At grid points \(DL=-PY\) with \(P\ne0\), so the simple common zeros are exactly the inactive points and the surviving grid zeros of the first row are indexed by \(S\).
In C147 v304 (2) take the rows \(L,A\), the identity matrix and the complete class of simple nontorsion poles, whose primitive polynomial is \(P\).
Common grid factors leave this class intact and \(m(A)=\mu\le1\), so \(\mu\gg e^{-24h}\) without a density restriction.
In that estimate the order difference selects whole classes in C147 v303 (2), and the parameter \(Z\) of C147 v304 satisfies \(Z\ll(1+h)e^{8h}\) and \(\log(2+Z)\ge1+h\), giving the exponent \(24\) after cubing.
The joint logarithm dominates \(\log|A|\) and is bounded above.
Reflection identifies the two conjugate means, and the unit constants and triangle inequality give \(0\le b\le h+\log 2\).

Since \(B_-/A=2-R\), the other two logarithmic derivatives in v2 are \(f_1=2f/(2-R)\) and \(f_2=-Rf/(2-R)\).
The pole at each root of \(P\) makes \(R\) nonconstant.
Almost everywhere the ratio \(\max(1,|R|)/|2-R|\) equals \(\max(|f_1|/2,|f_2|)/|f|\), and twice this ratio times \(|B_-|\) dominates \(\max(|A|,|L|)\).
Scale all three derivatives by \(n\).
Each root term on the circle is a signed conjugate of \(1/(1-\bar\gamma z)\) for \(|\gamma|\le1\), or a signed \(1-1/(1-z/\gamma)\) otherwise.
Grouping by sign and range and taking the absolute exterior constant gives at most five moduli of functions \(V\) with nonnegative real part and \(0\le V(0)\le2\).
For \(U=\log(1+V)\), the real part of the mean of \(U^2\) yields \(\int(\Re U)^2\le\log^2 3+\pi^2/4\) on each interior circle.
Convergence on compact arcs off the finite pole set and exhaustion give the boundary bound.
The inequalities \(1+|V|\le2|1+V|\) and \(1+\sum|V|\le\prod(1+|V|)\) control all three positive logarithms in \(L^2\).
Thus \(\int\log^-|f/n|\,d\nu=\log n-m(f)+O(1)\).
This gives (4) since \(m(f)=\log T+\int v\) and \(n/T\le2\), and \(|H|n/T\le4\) gives (5).
All logarithms of nonzero rational functions here are integrable.

### The denominator and the first scale

At a point \(\eta\) of signed order \(k\) for \(R\), the only possible singular term of \(f\) is \(kX/(X-\eta)\).
Thus \(H\) cancels every grid pole, even for higher orders, and \(k=-1\) on \(S\) gives \(Z(\xi_j)=-\xi_j H'(\xi_j)=T\).
Off the grid the poles lie among the roots of \(P B_+\).
The integral polynomial \(\Omega=P(A^2+L^2)\) has both end coefficients one, degree \(3d+2T\le5T\) and measure \(\mu+2b\).
Cyclotomic irreducibility makes the full grid multiplicities constant on each primitive order.
Monic division therefore leaves integral \(\Omega_0\) of unchanged measure, with no grid zero and all necessary factors off the grid.
The determinant of multiplication by \(\Omega_0\) modulo \(X^T-1\) is the nonzero integer product of its grid values.
Boundedness of \(f\) at infinity gives \(\deg N-\deg\Omega_0\le T\) for the nonzero polynomial \(N=\Omega_0 Z\).

For a nonzero root the boundary factor has logarithm \(\log^+|\gamma|+\log|1-e^{-u+i(\theta-\phi)}|\).
The Fourier modes of the second term acquire the multipliers \(e^{-|k|s}\).
At \(u=0\) radial approximation is justified for each fixed \(s>0\) by boundedness of the kernel and an integrable constant plus the absolute logarithm of angular distance.
The identity \(|1-e^{-u+iy}|^2=2e^{-u}(\cosh u-\cos y)\) gives precisely (6) after adding \(s/2\).
A zero at the origin leaves only that correction.
Each contribution is nonnegative and increasing, and preservation of the integral gives the stated total correction.
At active points both polynomials are nonzero and
\[
 E_s(N)-E_s(\Omega_0)=\mathcal P_s*v-v+\tfrac{s}{2}(\deg N-\deg\Omega_0).
\]
Dropping \(E_s(N)\) from the lower bound for \(\mathcal P_s*v\) gives (7) for every \(s>0\).
At \(s=1/T\) the grid product of the damped factors of one root has modulus \(|1-e^{-T(u+s)-iT\phi}|\le2\).
The unsmoothed sum is nonnegative by the determinant, so the average error is at most \(\mu+2b+5(\log2+1/2)\).
This proves (8) even when a remaining root approaches a grid point arbitrarily closely.

### Counting projections with multiplicity

Write \(u=|\log|\gamma||\) for the radial depth of a root.
The endpoints of \(\Omega\) give \(\sum u=2m(\Omega)\ll1+h\).
For \(s=c_1\lambda/T\le1\) the cells containing at least \(\lambda/2\) roots deeper than \(s\) number \(O((1+h)T/\lambda^2)\).
Let \(M\) count cells with at least \(\lambda/2\) roots of depth at most \(s\), and take the arc of radius \(s/2\) about each such cell's center.
For \(\lambda\ge4\pi/c_1\) every point of that arc lies within angular distance \(\pi/T+s/2\le3s/4\) of each indicated root.
The denominator in (6) is then \(O(s^2)\) and the increase is at least \(s^2/2\), giving a positive lower bound independent of \(c_1\).
A singularity at the root itself occupies a null set.
The half-open cells assign every root occurrence once, including endpoints and repetitions.
Each occurrence can be integrated over its assigned arc inside the union \(E\) by nonnegativity, giving \(c_2M\lambda s\) even with overlaps.

In the decomposition of \(\log|\Omega|\), each log ratio in \(U\) has mean \(b-\mu\), and the integral of its positive part is at most \(h+\log2-\mu\).
Hence \(\|U\|_1\ll1+h\), and the convolution difference costs at most twice that norm.
The degree corrections agree exactly.
Nonnegativity bounds the \(P\) term by \(3ds/2\), while \(\|\log|H|\|_1\le2\log2\) leaves only \(Ts\nu(E)\) beyond an absolute constant for the \(H\) term.
Since \(Ts\nu(E)\le c_1M\lambda s/(2\pi)\), one absolute choice of \(c_1\) permits absorption.
This leaves \(M\le C(1+h)T/\lambda^2+C'd/\lambda\).
For \(\lambda\le C_3d\) the last term is \(O(d^2/\lambda^2)\).
For larger \(\lambda\) take \(C_3>2C'\) and use \(M\ge1\) whenever a cell is counted to absorb it.
The bounded range below \(4\pi/c_1\) follows from \(K\ge1\).
After division by \(T\), summing the dyadic contributions \(O(K\lambda^{-1/4})\) gives \(\|a\|_{7/4}\ll K^{4/7}\).

### Variable radii and the cyclic sum

Write \(r\) for the cyclic distance of the indices and \(y\) for the angular distance to the root.
For \(r\ge2\) the circle triangle inequality gives \(y\ge2\pi(r-1)/T\) across the wrap as well.
For \(u\le1\) the derivative in (6) is \(O((u+s)/((u+s)^2+y^2))\) throughout \(1/T\le s\le t/T\).
At \(r<2\) integration of \(O(1/s)\) suffices even for arbitrarily small angular separation.
For \(2\le r\le2t\), the bound \(O(t/r)\) suffices since \(t/r\ge1/2\).
For \(r>2t\) combine \(O(t/r)\) and \(O(t(Tu+t)/r^2)\) with weights \(5/6,1/6\) and use \(Tu+t\le t(1+Tu)\).
For \(u>1\) the integral is \(O(t/T)\), covered by (11) since \(1+r\le T\), \(1+Tu\ge T\) and \(t\ge1\).
The difference vanishes at \(t=1\).

Including all roots only increases the majorant for the remaining ones.
We have \(\|c\|_1=\deg\Omega/T+\sum u\ll1+h\) and \(w_l\le a_l^{5/6}c_l^{1/6}\).
Hölder gives reciprocal exponent \((5/6)(4/7)+1/6=9/14\), hence an \(L^{14/9}\) bound of order \(K^{9/14}\) and the same \(L^{3/2}\) bound on the probability space.
At most two residues occur at each positive distance, so the unnormalized translate sum has norm multiplier at most \(1+2\sum_{r\ge1}(1+r)^{-7/6}\).
Hölder with \(3,3/2\) uses \(\|(t^*)^{7/6}\|_3=\|t^*\|_{7/2}^{7/6}\).
This proves (10) together with (8) for arbitrary simultaneous choices of radii in range.

### Intervals with few active points

Integrality of \(Y\) makes membership a function of the gcd with \(T\).
The empty-interval probability in C345 v933 (3) alone would leave the nonempty lower tail unchecked.
I verified the use of its conditional argument with \(y=K_1\rho^{-2}\log m\).
For fixed \(K_1\) and \(\rho\ge\rho_0\), eventually \(2<y\le\sqrt m\) and \(\log m/(\log y)^2\) is uniformly large.
Conditioning on the full powers of primes at most \(y\) leaves a function of the small-prime gcd with values in \([0,1]\) and uniform mean \(\rho\).
For \(V=\log y\) the \(1/V\) moment bounds the uniform mass above \(m^{1/4}\) by \(\exp(O(1+V)-(\log m)/(4V))\).
For the smaller divisors the odd truncation \(r\) just below or equal to \((\log m)/(4V)\) uses at most \(2m^{1/4}\) counts per divisor.
The total rounding error is at most \(2m^{-1/2}\), and the gap to the even upper estimate for the uniform proportions is at most
\[
 (1+\log m)\left(\frac{e(1+V)}{r+1}\right)^{r+1}.
\]
Both losses together with the discarded mass are eventually below \(\rho/2\), uniformly in the initial residue and modulus.

For each \(p>m^6\), replacing its valuation vector by independent entries preserves every marginal and changes any event probability by \(O(m^2/p^2)\) because the original vector has at most one hit.
The total change is \(O(m^{-4})\), and independence across primes preserves the conditional mean of the fraction.
For \(y<p\le m\) a changed residue affects at most two progressions, giving increment bound \(4/p\).
For \(m<p\le m^6\) the comparison with no hit costs at most \(1/m\) with probability \(m/p\), giving variance at most \(1/(mp)\) and centered increment at most \(2/m\).
The independent replacement groups by position add at most \(1/m\) in total variance.
This gives a common increment bound \(4/y\) and predictable variance \(O(1/y+(1+\log m)/m)\le C_1/y\) with absolute \(C_1\ge4\).

The event \(N_m<\rho m/4\) for the replaced law forces a centered drop of at least \(\rho/4\).
With \(\lambda=\rho y/(8C_1)\), one has \(\lambda|X_i|\le\rho/(2C_1)\le1\).
Conditional centering in \(e^u\le1+u+u^2\) and iteration give the exponent
\[
 -\lambda\rho/4+\lambda^2 C_1/y=-\rho^2y/(64C_1).
\]
Choose \(K_1\ge256C_1\) before the large-\(m\) threshold, then restore the original law and enlarge the constant for smaller lengths.
This proves (12) throughout the required range.

### From starting positions to a block average

Every reached block inherits density at least \(\rho/16\).
For a final block in \([R_0,2R_0)\) with \(R_0\) large, a rejected half has length \(R_0/3\le l\le R_0\).
For \(m=\lfloor l/2\rfloor\) we have \(m\ge l/4\), so every contained interval of length \(m\) has fewer than \(\rho m/4\) hits.
The \(l-m+1\ge l/2\) starts are distinct modulo \(T\) across the disjoint chosen halves.
At depth \(i\) the possible lengths are the floor and ceiling of \(T/2^i\), since halving either rounded value gives only the two possible roundings at the next depth.
Meeting the class requires \(R_0-1<T/2^i<2R_0\), hence only boundedly many depths and lengths \(m\asymp R_0\).
Each block contributes fewer than \(2R_0\) residues and at least \(R_0/6\) bad starts.
Applying (12) to each possible length proves (13) for a uniform residue with no extra power of \(R_0\).
Small classes including singletons are harmless, and the \(7/2\) moment costs a convergent dyadic sum of \(R_0^{-1/2}\).

At any active point in a block of length \(t\), angular distances in its arc are at most \(2\pi s\) for \(s=t/T\le1\).
The positive probability kernel is at least \(c/s\) there.
Averaging (7) costs at most \(16s/(\rho t)=16/(\rho T)\) apart from the kernel constant.
All terms on the right are nonnegative, so extending the sum in (14) needs no finite sample value of \(v\) at inactive points.
Put \(s_0=R_0/T\) within this class.
Moving a center by at most \(2\pi/T\le2\pi s_0\) and using \(s_0\le s<2s_0\) gives \(\mathcal P_s(\theta_j-y)\ll\mathcal P_{s_0}(\theta-y)\) for every \(y\) and every \(\theta\) in cell \(j\).
Integration over that cell supplies exactly the factor \(1/T\) on the sample side.
Contraction and Cauchy–Schwarz then cost \(O_{\rho_0}(R_0^{-2})\) per dyadic class by (5) and (13).
The mean of \(t\) is bounded and (10) applies to the whole assignment.
The resulting \(h\ll_{\rho_0}1+b+K^{9/14}\) gives (1) by subadditivity of the fractional power and absorption of the \(h^{9/14}\) term above a threshold depending only on \(\rho_0\).

### Periods, choices and the spectrum

The multiplication determinant of \(L\) modulo \(P\) is a nonzero integer.
Taking products at the roots and using \(\prod|\alpha|=1\) gives \(D^d\le2^d e^{T\mu}|\operatorname{disc}P|\).
C933 v233 (1) applies to these monic irreducible units without any assumption on power degrees.
For sufficiently small \(\mu>0\) this gives \(T\mu/d\ge\log(D/(2d))+c'\mu^{-1/3}x\) with absolute \(c'>0\), hence \(T/d\to\infty\) uniformly.
Bounded \(d\) would bound all coefficients by \(2^d e^\mu\), precluding a sequence of positive measures tending to zero.
Thus \(\log D\ge cd\) eventually gives \(d^2/T\le2\mu/c\), also for the least period in the test with \(D=5^d\).

The period hypothesis of (2) makes \((d^2/T)^{9/14}=o(x)\).
Any subsequence of density bounded below would contradict (1) when \(b=o(x)\).
Choosing a maximizer among the qualifying vectors at each nonempty stage therefore gives a uniform \(o(T)\) bound on their active sizes, with zero used for the empty family.
There are at most \(2^{\tau(T)}\le2^{2\sqrt T}\) unions of orders.
At the grid, \(2g=r_0\) makes \(-Y\) exactly the finite Fourier transform in the claim.
Invertibility gives a subspace of dimension \(|S|\) for support contained in \(S\).
A nonsingular row minor makes the corresponding coordinate projection injective, so each fixed support allows at most \(q^{|S|}\) choices even with symmetry and the fixed coordinate.
This proves (3) for fixed \(q\), including the three lifts per nonzero orbit in v1.
The Taylor rank estimate of v2 supplies context only, as its loss \((Q+t)\log T/T\) can be of logarithmic size when a positive fraction is lost.

For v1 (5), reversal makes \(W/P\) and \(Y/H\) imaginary on the regular circle.
The reflected kernel \(K\) of v1 has \(K(0)=1\), nonnegative real part and \(|W/P|=g|\Im K|\) there.
Cauchy–Schwarz with the real pair \((1-iY/(DH),\delta)\) bounds \(|B_+|\) by \(|P S_\delta|\,|1+gK/(D\delta)|\).
For \(\delta>0\) the last factor has logarithmic mean \(\log(1+g/(D\delta))\) by centered Jensen applied separately to the reduced numerator and denominator.
The cyclic inverse column is \(H^{-1}\sum_{j=0}^{T-1}X^je_j\).
Since \(I-XV=I-XU+iXe_0w^\top/(Dc_\delta)\), the rank-one term adds \(i\sum_{j=1}^T r_jX^j/D\) to \(c_\delta H\) in the scaled determinant, giving \(S_\delta\) since \(r_T=2g\).
Factoring counts eigenvalues with algebraic multiplicity and retains \(\log|c_\delta|\).
Both scalar costs tend to zero since \(g/D=\delta\,g/(D\delta)\to0\) and \(\delta\to0\).
The spectral sum \(o(x)\) therefore implies \(b=o(x)\) and gives (2) under its period hypothesis.
For \(D=5^d\), the choice \(\delta=\sqrt{g/D}\) gives \(g/(D\delta)=\delta\to0\) and the symmetric three-element menus meet (3).
The argument leaves open the existence of an individual low-cost choice with vanishing active density and the unrestricted gap question.

### Input evidence and limits

I checked the selected decisions for [C992 v1](../../claims/Yin_C_G0992_v1.md#decision-pencil-from-periodic-traces), [C992 v2](../../claims/Yin_C_G0992_v2.md#decision-rank-of-the-grid-conditions), [C345 v933](../../claims/Yin_C_G0345_v933.md#decision-positive-density-grid), [C147 v304](../../claims/Yin_C_G0147_v304.md#decision-bounded-pole-models) and [C933 v233](../../claims/Yin_C_G0933_v233.md#decision-descent).
Their bodies preceding assessment history with LF endings and one final newline match the respective hashes in R2829, R2830, R1833, R2547 and R2817.
I used the proved pole and discriminant bounds at their reviewed interfaces without repeating the full upstream chains.
I checked the adaptation of the conditional argument and the rational sampling estimates directly.

I found the local source evidence adequate for these uses.
I accepted the total measure convention of Den09, arXiv v1, Section 1, and the centered log-modulus formula in Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), including boundary zeros.
The calculation retains the leading scalar and uses no degree normalization.
Mil22, Kea Books edition, Theorem 5.10 applies over the rationals for every order dividing \(T\), and Hun74, III.6.11 applies over the integers.
KS20, arXiv v2, page 4 identifies the determinant formula, whose column expansion in v1 is valid over \(\mathbb C(X)\).
The concentration bound follows from the displayed conditional calculation.
I relied on the local source inspections without reopening original source proofs.
I made no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0992_v3.md#origin) | I checked the comparison with the Taylor loss and polynomial sampling. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v3.md#statement) | I checked the hypotheses, all quantifiers, (1) through (3), the period condition and the scope of the test. |
| [Finding](#finding) | [Logarithmic derivatives](../../claims/Yin_C_G0992_v3.md#comparison) | I checked the height, the quotient comparison, the active values and the uniform square integral in (4) and (5). |
| [Finding](#finding) | [Radial averaging](../../claims/Yin_C_G0992_v3.md#poisson) | I checked (6) through (8), the full removal of grid factors, the polynomial numerator and the signs for every radius. |
| [Finding](#finding) | [Cell counts](../../claims/Yin_C_G0992_v3.md#clusters) | I checked both parts of (9), including boundary roots, repeated roots, overlapping arcs and the integer count. |
| [Finding](#finding) | [Changing radii](../../claims/Yin_C_G0992_v3.md#larger) | I checked (10) and (11) in all distance and depth ranges and verified both norm exponents and the cyclic sum. |
| [Finding](#finding) | [Active fractions](../../claims/Yin_C_G0992_v3.md#blocks) | I checked the enlarged event in (12), the splitting rule, the length law (13) and its moment. |
| [Finding](#finding) | [Block sampling](../../claims/Yin_C_G0992_v3.md#sampling) | I checked (14), the change from samples to arclength, the dyadic sum and absorption in (1). |
| [Finding](#finding) | [Counting and spectrum](../../claims/Yin_C_G0992_v3.md#count) | I checked the shrinking limit, the exponential modulus, the Fourier count and the two small scalar costs. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#statement) | I checked (1) through (3) and (5), including the definition of the perturbed shift. |
| [Finding](#finding) | [Trace series](../../claims/Yin_C_G0992_v1.md#period) | I checked the endpoint of the period and formal divisibility. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G0992_v1.md#division) | I checked the grid and nontorsion evaluations and the effect of common division. |
| [Finding](#finding) | [Boundary bound](../../claims/Yin_C_G0992_v1.md#circle) | I checked the real pair, the reflected kernels and the logarithmic mean in (5). |
| [Finding](#finding) | [Cyclic determinant](../../claims/Yin_C_G0992_v1.md#matrix) | I checked the inverse column, rank-one sign, final trace and multiplicities. |
| [Finding](#finding) | [Three choices](../../claims/Yin_C_G0992_v1.md#limits) | I checked the specified modulus, least period, lifts and parameter regime of the open test. |
| [Finding](#finding) | [C992 v2](../../claims/Yin_C_G0992_v2.md#statement) | I checked the notation in (1) and the loss in (2) used for comparison. |
| [Finding](#finding) | [Period estimate](../../claims/Yin_C_G0992_v2.md#period) | I checked the end coefficients, poles, integer determinant and uniform discriminant contribution. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0992_v2.md#loss) | I checked the three derivative identities and the grouping in (5) used before v2 (6). |
| [Finding](#finding) | [Grid factors](../../claims/Yin_C_G0992_v2.md#grid) | I checked the primitive orders, multiplicities and multiplication determinant used for the new denominator. |
| [Finding](#finding) | [Taylor rank](../../claims/Yin_C_G0992_v2.md#rank) | I checked the role of the earlier affine conditions as context. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_G0992_v2.md#count) | I checked where the earlier argument passes from rank to a fraction of choices. |
| [Finding](#finding) | [C345 v933](../../claims/Yin_C_G0345_v933.md#statement) | I checked the gcd criterion for the arithmetic part of the proof. |
| [Finding](#finding) | [Interval definition](../../claims/Yin_C_G0345_v933.md#gaps) | I checked the cyclic starting law and the event originally bounded in (3). |
| [Finding](#finding) | [Conditional mean](../../claims/Yin_C_G0345_v933.md#sieve) | I checked uniformity in the small-prime residues and the choice of threshold after fixing the constant. |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_G0345_v933.md#tail) | I checked the total variation cost, variance and centering needed for the stronger event. |
| [Finding](#finding) | [Poisson kernel](../../claims/Yin_C_G0345_v933.md#sampling) | I checked the reflection, damping, radial limit and center comparisons used from (6) and (7). |
| [Finding](#finding) | [Analytic logarithm](../../claims/Yin_C_G0345_v933.md#application) | I checked the second moment argument in (8) as adapted to complex quotients. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the full simple pole class of the stated integer pair with identity change of coordinates. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I checked the scope and sign of (1) for the period bound through C992 v2. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked the class selection and lower bound in (2) underlying the pole estimate. |
| [Finding](#finding) | [C926 v21](../../claims/Yin_C_G0926_v21.md#poisson) | I checked the one-factor reflection and boundary damping in (12) used via C345 v933. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the local evidence for the measure convention and unit-circle factors on pages 1–2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with integrable boundary logarithms for the rational estimates. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 for complete primitive orders over the rationals, including repeated factors. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product statement in III.6.11 for monic integral factors in v1. |
| [Finding](#finding) | [KS20](../literature/KS20/readme.md#rank-one) | I checked the page 4 attribution for the determinant identity proved by expansion in v1. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the reviewed v1 input, division, spectral formula and test limits. |
| [Finding](#finding) | [R2830](Yin_R_G2830_v1.md#finding) | I checked the reviewed v2 input and coverage of the period, quotients and grid removal. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | I checked the reviewed C345 input and coverage of the conditional and analytic estimates. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked the reviewed C147 input and coverage of all nonconstant pole selections in (2). |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the reviewed C933 input and coverage of (1) for arbitrary power degrees. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated purpose of the pencil investigation as context. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the distinction between the claim and the unrestricted objective. |
