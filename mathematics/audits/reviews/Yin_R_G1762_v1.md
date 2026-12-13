---
author: Yin
---

# Independent whole-proof review of the delay cost at Lehmer's Salem number

## Finding

At 2026-12-13T13:07 UTC I completed an independent review for Yin of the [statement](../../claims/Yin_C_G0917_v166.md#statement) and all four proof sections of Yin_C_G0917_v166, SHA-256 `3CEBF68F5395DDC4BB40A0EAF6F416A4DB6B184298BA560E2F19F63EC102A724`.
**I support (1), (2) and the example in full for the defined minimum \(M_s(u)\).**
There is one quantifier distinction in the last sentence of the statement (line 61).
At the greedy delay \(v_s\), every eventually periodic integer replacement needs height at least \(cR^{-k_s}\), and some finite replacement has height at most \(CR^{-k_s}\).
I read “required digit height” as this optimal cost.
I reject a two-sided estimate on the actual height of *every* replacement.
The counterexample below applies even with the first nonzero position prescribed exactly.

I was a separate Codex reviewer with no role in developing the proof and no proposer discussion.
I received the fixed candidate, review instructions and administrative context.
I checked the mathematical inputs, the finite arithmetic and the full argument before consulting the corresponding project review findings.
I used the later findings for comparison only.
This finding makes no adoption decision.

### The algebraic input and the digits

The polynomial in [C226](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) agrees with [Leh33, p. 477](../../literature/pdf/Leh33.pdf#page=17) and [VG24, (1.6)](../../literature/pdf/VG24--arxiv-v1.pdf#page=3).
I independently checked the full signature by expanding
\[
 P(z)=z^5 h_0(z+z^{-1}),\qquad h_0(t)=t^5+t^4-5t^3-5t^2+4t+3.
\]
At \(-2,-3/2,-1,0,1,2,3\) the values of \(h_0\) are \(-1,3/32,-1,3,-1,-1,159\).
These isolate four distinct roots in \((-2,2)\) and one in \((2,3)\).
Modulo two the remainders by \(t,t+1,t^2+t+1\) are \(1,1,t\).
A reducible quintic would have a factor of degree at most two, so the monic \(h_0\) is irreducible modulo two and hence over \(\mathbb Q\).
For its root \(t>2\), the totally real field \(\mathbb Q(t)\) has an embedding under which \(t^2-4<0\), precluding a square in this field.
Thus \(z^2-tz+1\) gives degree two over it, and \(t=z+1/z\) gives degree ten over \(\mathbb Q\) for the expanding root.
The other four traces give eight unit-circle roots, leaving the simple positive reciprocal pair and only \(x\) in the open unit disk.
I also multiplied out \((z^2-z+1)P=z^{12}-z^7-z^6-z^5+1\), matching [C247](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) and [MS26-U001](../literature/MS26/Yin_U001.md#ms26-u001).
This agrees with [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) and [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) at the identification alone.
Neither the matrix computation nor the full length-five classification is needed here.

I used exact integer, rational and finite-field arithmetic throughout the certificate checks.
With \(a_0=0.85,\ b_0=0.851\), Horner evaluation gives
\[
  0.0009281<P(a_0)<0.0009282,\qquad
  -0.0058459<P(b_0)<-0.0058458 .
\]
The signature therefore gives \(a_0<x<b_0\).
Integer long division of \(T\) and \((1-z)(1-z^{74})\) by \(P\) gives the same remainder with ascending coefficient vector
\[
 (-998,-1846,-1568,-336,712,1603,2360,3004,2553,1172).
\]
Thus \(F(x)=0\), so \(1=x+T(x)/(1-x^{74})\).
The four exponents of \(T\) are \(12,31,44,63\).
After the initial one the repeated block is \(0^{10}1\,0^{18}1\,0^{12}1\,0^{18}1\,0^{12}\), of length \(74\), as in [VG24, Table 2, p. 11](../../literature/pdf/VG24--arxiv-v1.pdf#page=11).
The initial gap from position one to twelve is \(11\).
Within the tail starting at position \(12\) the gaps cycle through \(19,13,19,23\), including the wrap to \(86\).
Every proper shift therefore has value in \((0,x/(1-x^{13})]\), with \(b_0/(1-b_0^{13})<0.971\).
Multiplying the preceding value by \(\beta\) gives the removed digit plus this remainder, precisely the floor recursion starting at unity.
Also \(a_0+a_0^{11}>1.017\) and \(b_0+b_0^{12}<0.996\).
Hence \(\theta_{11}<x<\theta_{12}\) and the dynamical degree is twelve under [VG24, pp. 5–6](../../literature/pdf/VG24--arxiv-v1.pdf#page=5).
The signs give \(D=-F/(1-z^{74})\) and \(D_s=-S_s\) in the section notation of [VG24, p. 19](../../literature/pdf/VG24--arxiv-v1.pdf#page=19).

### Positive section root and greedy delay

For every \(s\ge12\), the last exponent \(d_s\) satisfies \(s-22\le d_s\le s\), and \(1\le k_s-s\le23\).
This includes repeated sections and equality at the longest gap.
We have \(D_s(0)=1,\ D_s(1)\le-1\) and \(D_s(0.86)\le1-0.86-0.86^{12}<0\).
Since \(-D_s'(t)\ge1\) for \(t\ge0\) and the omitted tail at \(x\) is positive, the unique positive zero satisfies \(x<x_s<0.86\).
On \([x,x_s]\), \(1\le-D_s'\le(1-0.9)^{-2}=100\), so
\[
 x^{k_s}/100\le x_s-x\le D_s(x)\le x^{k_s}/(1-x).
\]
Simplicity of \(x\) uses separability of \(P\), since uniqueness and a sign change alone would allow higher odd multiplicity.
Directly, bounding positive and negative derivative monomials separately at the endpoints gives \(-8<P'(t)<-6\) for \(0.85\le t\le0.86\).
Thus \(0<y_s=-P(x_s)<0.08\).
Since \(0\le k_s\log(x_s/x)\le k_s(x_s-x)/x\to0\), eventually \(x_s^{k_s}\le2x^{k_s}\).
In particular (4) holds with
\[
 c_0x_s^{k_s}\le y_s\le C_0x_s^{k_s},\qquad c_0=3/100,\quad C_0=8/(1-x).
\]
For \(1<\gamma_s<\beta<2\), all the greedy digits are binary and the bounded remainder times \(x_s^j\) tends to zero as \(j\to\infty\).
Until the first digit one, each step multiplies the remainder by \(\gamma_s\).
Thus \(v_s=\lceil-\log y_s/\log\gamma_s\rceil\), including equality at the threshold.
The comparison with \(x_s^{k_s}\) and \(\gamma_s\to\beta>1\) give \(v_s=k_s+O(1)\).

### Disk and squarefreeness certificates

Expansion of \(F\) gives exactly the eight listed coefficients, negative at \(0,75\) and positive elsewhere on \(J\).
I evaluated \(F,F'\) by Horner iteration on rational pairs at \(b=(843+365i)/1000\) and compared with successive Gaussian integer powers of \(843+365i\).
The latter give the same real and imaginary parts after scaling by \(1000^{75}\) and \(1000^{74}\), respectively, confirming both squared divisors.
Exact comparisons give
\[
 6207305<10^{12}|F(b)|^2<6207306,\qquad
 492346<10^4|F'(b)|^2<492347 .
\]
Thus \(|F(b)|^2<7\cdot10^{-6}\) and \(|F'(b)|^2>49\).
We have \(|b|^2=0.843874<0.919^2\) and \(\Im b-0.001=0.364>0\).
For \(j=12,31,44,63,74,75\), summing \(j(j-1)(23/25)^{j-2}\) gives a rational strictly between \(247.3134\) and \(247.3135\).
Integrating twice along the radius bounds the nonlinear remainder by \(250(0.001)^2/2\).
The linear term on the circle exceeds \(0.007\), while the other terms together are below \(0.003125\).
Rouché gives exactly one zero counted with multiplicity inside, also a zero of \(D\) since the denominator cannot vanish there.

I divided \(F,F'\) over \(\mathbb F_7\) by successive leading-term cancellation, both with and without monic normalization.
All 55 degrees on lines 130–132 agree, including both inputs and the final constant, which was \(5\) without normalization.
Independently, elimination modulo seven gave determinant \(5\) for the \(149\times149\) matrix with the 74 successive shifts of descending \(F\) coefficients followed by the 75 shifts for \(F'\).
A common nonconstant rational factor could be taken monic integral since \(-F\) is monic integral.
Division of \(F'\) by that monic polynomial is integral too, so reduction preserves a nonconstant common divisor, contrary to both tests.
This proves simplicity over \(\mathbb C\), hence also for the zeros of \(D\) in the disk.

For either series the tail after the linear term at \(-t\) has modulus at most \(t^{12}/(1-t^{13})\), increasing to less than \(0.686\) at \(0.93\).
It cannot cancel \(1+t\).
At a zero of modulus at most the positive root, equality is necessary in both triangle and radial comparisons with the sum \(1\).
Every nonzero summand must be positive real, including \(z\) itself.
Thus the positive root alone realizes the smallest modulus.
The disk certificate and finiteness of the zeros inside the unit disk give \(x<R<0.92\).
The certificate need not single out a nearest zero.

### Motion of the zeros and the field maps

Fix \(\rho\in(0.92,0.93)\) avoiding the finitely many zero moduli of \(D\), and let \(\Xi\) be its zeros inside this circle.
Choose disjoint closed disks inside it about these zeros, keeping the nonreal disks off the real axis.
The uniform error \(\rho^{s+1}/(1-\rho)\) is eventually smaller than the positive minimum of \(|D|\) on all the boundaries, including the outer circle.
Rouché gives one simple zero \(w_s(\xi)\) in each small disk and exactly \(\#\Xi\) overall, with none on the boundaries.
At this zero the nonvanishing extended quotient \(D(z)/(z-\xi)\) gives \(|w_s(\xi)-\xi|=O(\rho^s)\) uniformly over the finite set.
The real branch is \(x_s\).
Taking the minimum over the nonreal branches changes the radius by at most the largest displacement, even at a tie.
All roots outside the circle have greater modulus than these, so \(x_s<R_s<0.92\) eventually and \(R_s-R=O(\rho^s)\).
A fixed branch at any nearest nonreal \(\omega\) suffices for convergence.
The differentiated tail is bounded by \(\sum_{j>s}j\rho^{j-1}=o(1)\), giving convergence of \(D_s'(w_s(\xi))\) to \(D'(\xi)\ne0\).
Since only \(x\) is a root of \(P\) in the open unit disk, \(P(\omega)\ne0\) and all nonreal branches stay uniformly away from zeros of \(P\).

I checked the finite criterion of [v163](../../claims/Yin_C_G0917_v163.md#statement) from its proof.
For \(S=-D_s=CH\) with \(C\) the monic minimal factor of \(x_s\), both monic factors are integral with unit constant terms.
Writing \(W=CH^*\), reversal gives \(WW^*=SS^*\) and \(W(1)=S(1)\).
The endpoints of \(W\) are opposite units, and the middle product coefficient gives the sum of squares.
Subtracting the endpoint contributions gives \(\sum_{0<j<d_s}w_j(w_j-1)=0\), forcing binary interiors.
The orientation with constant term one would give \(W(x_s)\ge1-x_s^{d_s}>0\).
At each lag \(1\le\ell\le10\) the product coefficient counts positive pairs at distance \(\ell\) minus the indicator of exponent \(\ell\) in the positive support.
The lag-one coefficient \(-1\) therefore forces exponent one and excludes adjacent positive exponents.
For lags \(2\) through \(10\), the lag itself cannot be a positive exponent by the excluded distance from one.
The vanishing coefficient at each of these lags then excludes every positive pair at that distance.
Here the input gaps are at least \(11\), including the initial gap.
Thus the reversed positive exponents start at zero with gaps at least \(11\), and the negative term at \(d_s\) is separate.
For \(|z|\le\rho\) and \(s\ge31\), we have \(d_s\ge31\) and
\[
 q=|z|^{11}<0.93^{11}<0.451<0.46,\qquad
 |W^*(z)-1|\le q/(1-q)+|z|^{d_s}
 \le 23/27+0.93^{31}<0.958.
\]
Consequently \(W^*=C^*H\) excludes a zero of \(H\), even if the full section has other factors.
Each section zero here belongs to \(C\), and evaluation at \(x_s\) and at that zero identifies the same quotient field \(\mathbb Q[X]/(C)\) with the two images.
This includes the closed radius \(0.92\) without any assumption about zeros exactly on that circle.
The [v163 decision](../../claims/Yin_C_G0917_v163.md#decision-finite-section-conjugacy) was appended after the proof.
The SHA-256 of the original 5124 bytes matches [R1759](Yin_R_G1759_v1.md#finding).
Its independent finite criterion agrees with this check.
The disk estimates at \(n\ge32\) play no role.

### Both estimates for arbitrary \(u\)

The [lower argument](../../claims/Yin_C_G0917_v164.md#lower) and [finite construction](../../claims/Yin_C_G0917_v164.md#upper) of v164 supply methods.
The theorem there assumes \(n\ge32\) and its two-sided estimate has \(u\le k_s+B\) for fixed \(B\).
I checked the adaptations directly.
The SHA-256 of the 14430 bytes preceding the appended [v164 assessment](../../claims/Yin_C_G0917_v164.md#decision-periodic-digit-height) matches [R1760](Yin_R_G1760_v1.md#finding), which agrees on these two methods.
Neither that result nor a comparison of \(R_s^{-u}\) with \(R^{-u}\) for unbounded \(u/s\) is used.

For any allowed sequence of height \(B\), its generating function is a polynomial plus \(z^L A(z)/(1-z^\ell)\) with \(L\ge u,\ \ell\ge1\) and integer coefficients.
The period may consist of zeros.
The denominator is nonzero at \(x_s\) and at each selected conjugate \(w\).
Apply the embedding to the value of the rational function at \(x_s\), then expand at \(w\) to obtain the same digits and
\[
 |P(w)|\le B|w|^u/(1-|w|).
\]
No continuity of a field embedding is required.
Put \(p_*=\min_{\xi\in\Xi\setminus\{x\}}|P(\xi)|>0\).
Using \(x_s\) and a minimizer for \(R_s\) gives (5) and the lower constant \((1-\rho)\min(c_0,p_*/2)\) in (1) for all large \(s\), independently of the period, preperiod and delay.

Since \(D_s(0)=1\), recursive division gives integer coefficients for \(P/D_s\).
Its truncation \(A_{s,u}\) at \(u-1\) gives \(Q_{s,u}=-P+D_sA_{s,u}\) divisible by \(z^u\) with \(Q_{s,u}(x_s)=-P(x_s)\).
This works from \(s=12\) onward and gives \(A_{s,1}=1\) at the smallest delay.
Every eventually periodic integer word has a finite nonnegative integer height, so the nonempty set has a minimum.

For explicit uniform control set
\[
 N=\#\Xi,\quad m=\min_{|z|=\rho}|D(z)|,\quad d=\min_{\xi\in\Xi}|D'(\xi)|,\quad
 h=(\rho-\max_{\xi\in\Xi}|\xi|)/2,\quad K=\max_{|z|\le\rho}|P(z)|.
\]
All are fixed and positive.
Eventually the corresponding boundary modulus of \(D_s\) is at least \(m/2\), the derivative moduli at the listed roots are at least \(d/2\), and their distances to the circle are at least \(h\).
Since each listed zero is simple, the principal part at \(w\) is \(P(w)/(D_s'(w)(z-w))\).
The remainder \(B_s\) is holomorphic on a neighborhood of the closed disk and on its boundary satisfies
\[
 |B_s|\le L:=2K/m+2NK/(dh).
\]
Integration of \(B_s(\rho z)z^{-j}\) against normalized arclength on the unit circle gives \(\rho^j[z^j]B_s\).
Each simple fraction contributes \(-P(w)w^{-j-1}/D_s'(w)\).
All the poles under consideration satisfy \(|w|\ge x\), and the real residue has modulus at most \(2C_0 x_s^{k_s}/d\).
Every other pole has modulus at least \(R_s\).
Since \(\rho^{-j}\le R_s^{-j}\) for every \(j\ge0\), this gives
\[
 \left|[z^j]\,\frac{P}{D_s}\right|
 \le \frac{2C_0}{dx}x_s^{k_s-j}
     +\left(L+\frac{2(N-1)K}{dx}\right)R_s^{-j}.
\]
In each sum over \(0\le j<u\), the identity \(\sum_{j=0}^{u-1}r^{-j}=r^{1-u}(1-r^u)/(1-r)\) for \(r=x_s,R_s\) bounds the sum by \(r^{-u}/(1-\rho)\).
Convolution with \(D_s\) costs at most the absolute coefficient sum of \(A_{s,u}\) for each output coefficient.
Adding the height one of \(P\) gives a valid upper constant
\[
 1+\frac{L+2(C_0+(N-1)K)/(dx)}{1-\rho}
\]
against the maximum in (1), which is at least one.
All thresholds were chosen independently of \(j,u\).
This gives a finite representative of the claimed order without asserting that a finite representative realizes the exact minimum.

### Limits and the scope of line 61

Taking logarithms of (1) and dividing by \(s\) gives, up to \(O(1/s)\), the maximum of \((u/s-k_s/s)\log\gamma_s\) and \((u/s)\log(1/R_s)\).
This proves (2) for every finite \(a\ge0\), including zero and equality of the two limiting terms.
At \(u=k_s+O(1)\) the first term of the maximum in (1) is bounded and \(|u\log(R_s/R)|=O(k_s\rho^s)=o(1)\).
Thus \(M_s(v_s)\asymp R^{-k_s}\).
In fact (5) forces height at least a fixed positive multiple of \(\rho^{-u}\) at every delay for all sufficiently large \(s\).
At \(v_s\to\infty\) this rules out eventual periodicity of the greedy binary word, including termination.
Along any diverging delays it rules out eventually periodic replacements over a common bounded signed integer alphabet.

If an actual first nonzero digit at \(u\) is required, the [v164 construction](../../claims/Yin_C_G0917_v164.md#upper) adds \(z^uD_s\) when the coefficient at \(u\) vanishes, increasing height by at most one.
This preserves the optimal order.
For \(u=v_s\) and any prescribed positive integer \(A_s\), the finite polynomial
\[
 Q_{s,u}+\big(A_s-[z^u]Q_{s,u}\big)z^uD_s
\]
still represents the same value and has leading digit \(A_s\) at \(u\).
Taking \(A_s=\lceil sR^{-k_s}\rceil\) rules out any uniform upper constant for individual replacements.
An adoption citing this finding should identify the last sentence with the minimum in (1).
The stronger universal reading fails independently of all analytic estimates.

### Source completeness and limits

I found no unresolved source premise at this scope.
I checked [Hun74, III.6.11–13, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188), including the primitive product and associate arguments over \(\mathbb Z\) with fraction field \(\mathbb Q\).
I checked [Sha23, Corollary 7.44, pp. 83–84](../../literature/pdf/Sha23.pdf#page=83) and its homotopy proof with the order convention of [Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81).
Both applications have strict boundary comparison and holomorphic functions on neighborhoods of the closed disks.
For the coefficient integral I checked [Sha23, Theorem 6.26, (6.12), p. 50](../../literature/pdf/Sha23.pdf#page=50) with center zero and a positively oriented circle inside a slightly larger disk of holomorphy for each \(B_s\).
I accept the argument principle and Cauchy formula at their statements without a fresh audit of their foundations.

I checked the retained [VG24, arXiv:2401.05843v1, pp. 21–25](../../literature/pdf/VG24--arxiv-v1.pdf#page=21), especially (4.25)–(4.33), against the [source inspection](../literature/VG24/Yin_U001.md#vg24-u001).
The example tests simultaneous bounded height and diverging delay in the same eventually periodic representation.
The occurrence of \(-P(\gamma_s)\) on p. 24 changes indices by ten since \(-P(\gamma_s)=x_s^{-10}y_s\).
A fixed shift preserves the obstruction.
The example lies above \(\theta_{12}^{-1}>\theta_{31}^{-1}\), outside the \(n\ge32\) argument on p. 11.
It neither establishes nor contradicts [VG24, Theorem 1.1, p. 4](../../literature/pdf/VG24--arxiv-v1.pdf#page=4).
This mathematical review covers the specified candidate and its actual interfaces only.
It supplies no whole-paper verdict, proof-assistant verification or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v166 statement](../../claims/Yin_C_G0917_v166.md#statement) | Entire degree-ten example, section and limiting zeros, (1) for all delays, (2), greedy nonperiodicity and optimal height at the greedy delay. Line 61 has the minimum interpretation specified above. |
| [Finding](#finding) | [v166 digits](../../claims/Yin_C_G0917_v166.md#digits) | Exact remainders, floor recursion, (3), dynamical degree, all sections, (4) and greedy threshold. |
| [Finding](#finding) | [v166 interior zeros](../../claims/Yin_C_G0917_v166.md#interior) | Both rational norm tests, disk comparison, all modular degrees, squarefreeness and real and radial exclusions. |
| [Finding](#finding) | [v166 poles](../../claims/Yin_C_G0917_v166.md#poles) | Counts, simplicity, rates, uniform separation, finite conjugacy, nonconjugate limit and (5) at both radii. |
| [Finding](#finding) | [v166 upper estimate and conclusions](../../claims/Yin_C_G0917_v166.md#upper) | Existence, finite construction, all principal parts, coefficient and height constants uniform in both variables, logarithmic limit and alphabet obstruction. |
| [Finding](#finding) | [C226 control](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Exact polynomial, irreducibility and Salem signature only. |
| [Finding](#finding) | [C247 identification](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Degree-ten factor in the displayed cyclotomic completion only. |
| [Finding](#finding) | [v163 test](../../claims/Yin_C_G0917_v163.md#statement) | Finite criterion (1) for the actual last exponent at dynamical degree twelve. |
| [Finding](#finding) | [v163 reversal](../../claims/Yin_C_G0917_v163.md#flip) | Integral factors, endpoint orientation and binary interiors. |
| [Finding](#finding) | [v163 lags](../../claims/Yin_C_G0917_v163.md#lags) | Short distances, complementary factor exclusion and evaluation maps. |
| [Finding](#finding) | [v163 decision](../../claims/Yin_C_G0917_v163.md#decision-finite-section-conjugacy) | Unchanged proof and selected review for the finite criterion alone. |
| [Finding](#finding) | [v164 lower method](../../claims/Yin_C_G0917_v164.md#lower) | Rational conjugation and height inequality only. |
| [Finding](#finding) | [v164 upper method](../../claims/Yin_C_G0917_v164.md#upper) | Integral truncation, coefficient summation and optional leading digit, without importing the restricted estimate. |
| [Finding](#finding) | [v164 decision](../../claims/Yin_C_G0917_v164.md#decision-periodic-digit-height) | Inspected proof version and scope of the selected lower and upper arguments only. |
| [Finding](#finding) | [Sha23 disk statement](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison with multiplicities for the rational disk and all moving-zero counts. |
| [Finding](#finding) | [VG24 source comparison](../literature/VG24/Yin_U001.md#vg24-u001) | Joint alphabet and delay requirement after conjugation, used for scope only. |
| [Finding](#finding) | [VG24 height comparison](../literature/VG24/Yin_U001.md#height) | Fixed shift between the two residuals and distinction between individual and common alphabets. |
| [Finding](#finding) | [VG24 leading position](../literature/VG24/Yin_U001.md#start) | Need for a diverging start in the same representation, without invoking any general representation theorem. |
