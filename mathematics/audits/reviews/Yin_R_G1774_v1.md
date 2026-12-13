---
author: Yin
---

# Independent whole-proof review of exceptional grid values in G0917 v176

<a id="finding"></a>
## Finding on the fixed proof

**The argument supports (1), (2) for both signs, the simultaneous power application and the entire sequence assertion on the stated allowed grids.**
I found no mathematical gap or unresolved premise at this scope.
In particular the exceptional sets have the claimed lower bounds separately for each sign, even with arbitrary finite real corrections of the indicated cost.
The estimates for moving powers use a choice of degree after the data at each prime are fixed.
This finding supports a separate decision on the [candidate](../../claims/Yin_C_G0917_v176.md#statement) and makes no adoption or Task decision.

I reviewed the working text for Sheng Yin at 2026-12-13T13:22 UTC as a separate Codex reviewer outside proof development.
The SHA-256 of G0917 v176 through [the sequence](../../claims/Yin_C_G0917_v176.md#sequence) was `0651F8F08F3C56E6C69FDD5880D02082B1A91C2F8FB183A8958CF0753DAFE5AD`.
I received the fixed input and scope without proposer discussion or defenses.
I checked the argument, the mathematical premises and their uses before consulting the earlier project findings.
The [v175 proof](../../claims/Yin_C_G0917_v175.md#statement) through its transfer had SHA-256 `2D3D657448AE207ED983153B4183F108E04AA8110CDF96127D5A03502E222871`, matching [R1773](Yin_R_G1773_v1.md#finding).
The G0910 v13–v15 proof texts before their assessment histories, with LF endings and one final newline, match the three hashes in [R1664](Yin_R_G1664_v1.md#finding).

### Products, cancellation and the conductor tail

The probability space has all \(n\) roots, each of mass \(1/n\).
I read the deterministic consequence with the standing finite support and allowed-grid convention of lines 14–17.
Grid admissibility is necessary for \(E\) to be a real grid function.
If an occupied \(m\) divides \(n\), at a primitive \(m\)-th root precisely that occupied factor vanishes, and the finite norm argument is unavailable.

For each occupied \(m\nmid n\),
\[
 \prod_{\zeta^n=1}|\Phi_m(\zeta)|
 =|\operatorname{Res}(z^n-1,\Phi_m)|
 =\prod_{\operatorname{ord}\xi=m}|1-\xi^n|
 \in[1,2^{\varphi(m)}].
\]
The lower bound uses coprimality and integer coefficients.
Taking logs and dividing by \(n\) proves the mean bounds, hence \(|\langle V_u\rangle_n|\le C\log 2\) by absolute weighting.
No integrality of a product with real exponents is used.

At a sample of order \(t\mid n\), the coefficient of \(\log(1-r)\) in one radial expansion is
\[
 \sum_{h\mid m,\ t\mid h}\mu_{\rm ar}(m/h)=\mathbf1_{t=m}=0.
\]
Indeed the sum is empty if \(t\nmid m\), and otherwise it is the divisor sum of the Möbius function at \(m/t\).
For \(t\mid h\), the quotient \((1-r^h)/(1-r)\) tends to \(h\), including \(h=1\).
Otherwise the chord is between \(2\sin(\pi/n)\ge4/n\) and \(2\).
Thus the finite replacements are \(\log h\) and \(\log|1-\zeta^h|\), respectively.
Each radial limit is taken in a finite sum before making any uniform estimate.

For \(m>n^4\), take \(\tau(m)\le A_8 m^{1/8}\) from the prime-power proof in G0147 v7.
Since \(m/\varphi(m)\le 2^{\omega(m)}\le\tau(m)\), where \(\omega\) counts distinct primes,
\[
 \frac{\|\log|\Phi_m|\|_{\infty,n}}{\varphi(m)}
 \le \frac{\tau(m)^2\log(2mn)}m
 \le K_t m^{-1/2}\le K_t n^{-2},
 \qquad K_t=8A_8^2/e.
\]
Here \(\log(2mn)\le2\log m\) and \(\log m\le (4/e)m^{1/4}\).
Consequently \(\|V_u-V\|_{\infty,n}\le K_t C/n\) regardless of the number or size of the omitted conductors.
The endpoint \(m=n^4\) stays in \(V\).

### The maximum in (1)

The Fourier coefficient of \(\log|1-r e^{2\pi i t}|\) at each positive frequency \(k\) is \(-r^k/(2k)\).
The coefficients converge in square sum as \(r\uparrow1\), and the pointwise limit away from the singularity identifies the \(L^2\) limit.
Dilation by \(h\) places this coefficient at \(hk\).
Thus extending \(a\) by zero and multiplying by \(-2\) gives the divisor convolution of line 61.
Its inverse follows by summing \(\mu_{\rm ar}\) over the divisors of each combined index.
These operations use finite real linear combinations of integrable logarithms.
The integral multiplicity inequalities of G0147 v130 play no role.
With \(M=\|V\|_1\) on the probability circle, \(|b_k|\le2M\), so the small-index sum is bounded by \(2MH\sum_{d\ge1}d^{-2}\le4MH\).

For the other sum, a prime power \(q^b\Vert m\) contributes \((1-q^{-b-1})/(1-q^{-1})^2\) to \(\sum_{h\mid m}h/\varphi(m)\).
Dropping the numerator gives precisely the two products in line 73.
The reciprocal-square product is at most \(\sum_{k\ge1}k^{-2}\).
For the other product the factors decrease, so the first \(\omega(m)\) primes suffice.
Ked07, Theorem 4 at modulus one with exponent three, places the \(i\)-th prime at \(O((1+i)^2)\) and gives \(\sum_{q\le x,\ q\ {\rm prime}}1/q=\log\log x+O(1)\) by partial summation.
The integrated error converges, and \(\log((q+1)/(q-1))=2/q+O(q^{-2})\).
This verifies G0147 v134 (3) and hence an absolute bound \(K_b l^2\) for the divisor ratio since \(\omega(m)\le4L/\log2\) and \(l\ge1\) for \(n\ge16\).
Reversing the finite sums now gives \(\sum_h h|a_h|\le K_b C n l^2\).

For interpolation, use G0147 v52 (1) with \(\xi=1\) and each base \(b=\bar\xi_m\) for a primitive root \(\xi_m\) of order \(m\).
Then \(b^n\ne1\).
The resultant bound gives \(\sum_b\log^-|1-b^n|\le\varphi(m)\log2\) since every positive part is at most \(\log2\).
I checked the affine estimate also against [R1751](Yin_R_G1751_v1.md#finding).
On cells meeting the \(1/n\) neighborhood of the singular angle, subtract \(\log(1/n)\) from the kernel.
Scaling bounds the integral of its absolute value after subtraction by \(6/n\) per cell.
The centered endpoint logs cost at most \(3+\log^-|1-b^n|\) by the geometric sum.
There are at most four such cells, and the second derivative bound \(16\pi^2 n^2/j^2\) on the remaining layers at distances at least \(j/n\) gives a total further cost at most \(8\pi^2\sum_{j\ge1}j^{-2}/n\).
Thus \(200(1+\log^-|1-b^n|)/n\) suffices per base.
Affine interpolation is linear, and convexity gives each endpoint integrated weight \(1/n\) in the upper bound for the norm of the interpolant.
Applying these facts to the truncated combination with absolute weights on the errors gives
\[
 M\le\|V\|_{1,n}+200(1+\log2)C
 \le\|V_u\|_{1,n}+C\big(200(1+\log2)+K_t/n\big).
\]
This direction needs no comparison at a grid zero of a binomial.

For \(H=l\sqrt{n/(1+M)}\),
\[
 \sum_h|a_h|\le4MH+K_b C n l^2/H
 \le(4+K_b C)l\sqrt{n(1+M)}.
\]
The split works also for \(H<1\), \(M=0\) or an empty list.
After cancellation every retained binomial logarithm has magnitude at most \(4L\).
Adding the omitted tail proves (1), for example with constant
\[
 K(C)=4(4+K_b C)\sqrt{1+C(200(1+\log2)+K_t)}+K_t C .
\]

### Both strict exceptional sets in (2)

Once \(cL/l\ge4C(1+\log2)\), we have \(|\langle E\rangle_n|\le T/4\).
For each \(\rho=\pm1\), \(\langle(\rho E)_+\rangle_n=(T+\rho\langle E\rangle_n)/2\ge3T/8\).
The complement of \(S_\rho=\{\rho E>T/8\}\), including equality, contributes at most \(T/8\).
Hence \(\#S_\rho\,\|E\|_{\infty,n}\ge nT/4\).

From \(1+\|V_u\|_{1,n}\le(1+C)(T+L)\) the maximum is at most \(K_E L l\sqrt{n(T+L)}\), where \(K_E=C+\sqrt{1+C}\,K(C)\).
The derivative of \(T/\sqrt{T+L}\) is \((L+T/2)/(T+L)^{3/2}>0\).
At \(T=cL/l\) this ratio equals \(c\sqrt L/(l\sqrt{1+c/l})\).
Consequently
\[
 \# S_\rho\ge \frac{c}{4K_E\sqrt{1+c}}\,
               \frac{\sqrt n}{\sqrt L\,l^2}.
\]
Both bounds hold on the same grid for the same correction, with disjoint sets.
The argument counts individual grid points, including conjugate samples separately.

### The single polynomial supplied by v175

I checked the following features of the construction against the arguments in G0917 v175 and G0910 v13–v15, then compared R1773 and R1664 at their respective scopes.
The change of frequencies in v175 requires the estimates of that version.
Here \(L_d=\log d,\ l_d=\log\log d\) and \(\mu=\log\lambda_P\).

* In v175 notation, write \(L_D=\log D,\ l_D=\log L_D\).
  The fixed-ratio prime supply of G0219 v9 and subdivision give \(\gg H_*/\log R\) primes in one interval, enough for \(N\) pairs per fixed vector after losing at most \(L_0\) primes.
  The paired weights cancel at the protected points and recover \(S\) since the two quadratic weights sum to one per pair before division by \(N\).
  In v13 the relative row remainder is \(O(K^{-1/4}\log^2(2+K))\) for the fixed preliminary data, giving strict positivity on all the divisor coordinates, including \(1,\ldots,J_0\).
  Removing the common phase leaves frequencies at most \(H_*\) for all three sign tests.
  Squared coefficient sums \(O(N)\), a tail \(O(H_*^{-6})\) per mesh test and derivative error \(O(N/H_*^3)\) suffice simultaneously.
  This bounds the density perturbation by \(O(l_D/L_D)\) and the potential by \(O(L_D)\).
* The new coefficient size is \(M_*\asymp D\sqrt{l_D}/L_D^{A+6}\).
  A selected prime \(q\mid r\) gives \(\tau(r)/\varphi(r)\ll1/q\) uniformly in its exponent by separating its prime power.
  With no selected prime in the dilated indices, the added linear terms cancel and the quadratic high terms pair only at the same prime.
  Otherwise there are at most \(|\mathcal I|\) hits in the affected sum.
  Thus the linear primitive error relative to \(\varphi(r)\) is \(O(M_*/R)=o(1)\).
  The quadratic error relative to \(m\varphi(r)\), with \(m\) the larger power, is \(O(D^{-1}+N^{-1})\) since the exceptional terms of size \(O(R/N)\) require \(m>R\) or a selected divisor of \(r\).
  On the untwisted diagonal \(O(1+a/N)\) is absorbed by \(2as\) for large \(a,D\), and the omitted diagonal gain covers bounded \(a\).
  The variation and reserved-coordinate estimates in v14 need only \(M_*L_D=o(D)\) in place of the old unnormalized error.
  The cell masses, conditional densities, clipping and fixed prefix remain available.
* The bounded cumulative discrepancy gives v175 (4) by integration by parts and orthogonality.
  The matched-root error \(O_s(akd^{-1999})\) gives (5) with squared error \(O_s(a^2+a^2 QRd^{-3998})\) for \(a\le J_0\).
  The frequency support \(O(R)\) lies below \(d/\sqrt{\log d}\), so the fixed-power energy limits persist with the factor \(1/2\) for the union of two lists.
  The trace mesh preserves the prefix and protected evaluations and uses an irreducible reduction with unit residue at a fixed auxiliary prime different from \(\ell\).
  The separated sign intervals and the fixed trace sum preserve the signature, and an interior real embedding makes the quadratic lift irreducible.
  The unique exterior root excludes coincidences \(x^a=\xi y^b\) for torsion \(\xi\) except \(x=y,\ a=b,\ \xi=1\), by embedding \(x\) at that root.
* For the unbounded product ranges, the absolute height is \((J\log\ell+\mu)/d=O(\log d/d)\) for fixed data.
  The nonzero forms for neutral ratios use at most three arguments including \(-1\), field degree at most \(d^2\) and coefficients \(O(mv)\) at a divisor \(v\mid r\).
  The Wus02 constant is \(O(d^{10}\log(2d))\), sufficient for the loose \(d^{18}\log(2mv)\) bound.
  An identical powered neutral root in both positions contributes \(\log\Phi_r(1)\ge0\) for \(r>1\) and is omitted for \(r=1\).
  After primitive summation and degree normalization the relative loss in v15 (7) is \(O_s(d^{19}(mr)^{-9/10}\log(2mr))=o(1)\) for \(mr>d^{100}\), also for single products with \(m=1\).
  The extracted main coefficient is at least \((1-6/d)\mu\) relative to \(m\varphi(r)\) for pairs and \(\mu\) for single products.
  The finite box covers the rest since movements of powered neutral roots are \(O(d^{-1900})\) against separation \(d^{-1000}\).
  These are full primitive sums, with the ordered-pair convention of v15.

For each zero-extended Euclidean unit direction in the dual test, at least one of the \(b\) vectors has projection of magnitude at least \(\sqrt{\lambda_{\min}(S)/b}\) on that direction.
Only the test needs to vary with the direction.
Reflection gives cosine coefficient \(-b_{ak}(P)/k\) by the factor calculation, valid over the rational orbit.
The two matching signs in a pair reinforce each other, and the cosine square integral contributes \(1/2\).
With the bounded test this gives a signal \(\gg\sqrt{D/(R\log H_*)}\asymp L_d/l_d\) against bounded moment error.
At frequency \(q\) only dilations \(1,q\) of the binomial logarithm contribute, and the terms from dilation \(1\) cancel in each pair.
If \(k\ge1\) selected primes divide a conductor \(m\), then \(\varphi(m)\ge(R-1)^k\gg kR\).
Thus the correction costs \(O(D(u)/(R\sqrt{N\log H_*}))=o(1)\) throughout the fixed \(O(dL_d^A)\) budget.

For each \(a\le J_0\) and each indicated grid, \(an<d^{100}\) eventually.
Each \(a\)-th root of a sample is therefore separated from the neutral roots before perturbation.
The total change of their logarithms is \(O(d^{-999})\), and the positive roots stay away from the circle for fixed \(s\).
The separated bound of v14 (4) and \(\prod_{w^a=z}P(w)=F_a(z)\) give the simultaneous \(O(L_d)\) maximum.
For the norm transfer the product lower bound below permits a total reflected negative part at most \(d\log2+na\mu\) for \(F_a\).
The same affine argument as above, with \(\sum|\lambda_a|\le\sqrt{J_0}\), therefore loses \(O(1+D(u)/n)\) in the required direction.
No integer-coefficient hypothesis on \(P\) enters this step.

### The two powers and the correction budget

Denote the original two grid constants of v175 by \(c,C\).
To cover the requested range one can use
\[
 c'=\min(c,c_0),\qquad C'=\max(C,C_0,\sqrt2 J_0 C_0^2)
\]
in v175 before choosing \(P\).
Enlarging the range at its lower end means decreasing the lower coefficient when necessary.
Uniformly in that range \(L/L_d\to1\) and \(l/l_d\to1\), since \(A,c',C'\) are fixed.
If \(J_0=1\) there is no prime power to test.

For \(j=p^b\le J_0\) and \(a=j/p\), \((p,n)=1\) makes \(\sigma\) an isometry for both norms and preserves the mean.
The geometric inverse has norm at most \(1/(j-a)\) since \(a/j=1/p\le1/2\).
For \(r=a,j\) we have
\[
 0\le \sum_{v\mid rn} R_v(P)
 =\sum_{P(x)=0}\log|1-x^{rn}|
 =n\langle\log|F_r|\rangle_n
 \le nr\mu+d\log2 .
\]
The lower bound uses v15 (1) on this same polynomial, and the upper bound extracts the exterior radius.
Thus \(|\langle h\rangle_n|\le(j\mu+d\log2/n)/(j-a)\le2\mu+(\log2)/c_0\).
If \(K_F L_d\) bounds the v175 grid maximum, then \(\|h\|_{\infty,n}\le2K_F L_d/(j-a)\le4K_F L\) eventually.

The preimage orders of \(m\) under powering by \(p\) are \(mp\) and, only if \(p\nmid m\), also \(m\).
All roots are simple, the degrees total \(p\varphi(m)\), and a preimage order dividing \(n\) would force \(m\mid n\).
Combining coefficients can only reduce the absolute cost.
Hence \(V_w=(jI-a\sigma)V_u\) is allowed, and
\[
 D(w)\le(j+ap)D(u)=2jD(u),\qquad
 D(w/\sqrt2)\le\sqrt2 J_0 C_0 n\le C'd L_d^A .
\]
The distinct indices \(j,a\) give the unit direction \((e_j-e_a)/\sqrt2\) in the standard basis.
Applying v175 (2) to this direction and \(w/\sqrt2\), then undoing the normalization, gives
\[
 (j+a)T\ge\|(jI-a\sigma)E\|_{1,n}
 \ge \sqrt2 c_1 L_d/l_d-C_1(\sqrt2+2J_0 C_0).
\]
For large degree the loss is at most half the first term.
Using \(j+a\le2J_0\) and \(L_d/l_d\ge L/(2l)\) gives \(T\ge c_1 L/(4\sqrt2 J_0 l)\).
Thus (2) applies with this lower coefficient and upper constant \(\max(C_0,4K_F,2+(\log2)/c_0)\), since \(\mu<1\) eventually.
All thresholds may depend on the fixed data.
The inverse and cost calculations include \(p=2\), \(b=1\) and higher powers.

### Growing primes, exceptional counts and integrality

At the stage indexed by an odd prime \(p\), fix the prescribed \(B,h_0,H_0\) and all the other data of lines 141–144 first.
In particular \(j=p,\ a=1,\ J_0=p,\ A=p\) and the budget is \(pn\).
Write \(c_p,k_p>0\) for the resulting lower constants for \(T\) and the count in (2).
Choose \(N_p\ge p\) above the grid thresholds so that for every \(n\ge N_p\)
\[
 c_p L/l\ge8p,\qquad
 k_p\, n^{1/p}/(\sqrt L\,l^2)\ge1.
\]
Both functions tend to infinity for each fixed \(p\).
Choose an even \(d\) beyond the degree thresholds with \(d\ge p^2 N_p\) and \((p+1)/d<\min(\alpha/2,M_0-\alpha,1/p)\).
Then \(|(p+1)\mu-\alpha|<(p+1)/d\), giving all three assertions in line 147.
Every indicated grid now has \(n\ge N_p\), and \(\rho E>T/8\) implies \(\rho E>p\), even if \(T=8p\).
This gives at least \(n^{1/2-1/p}\) such samples for each sign on every grid.

The least power of two at least \(d/p\) lies in \([d/p,2d/p)\), within the stated range and coprime to \(p\).
Every fixed cost multiplier is eventually at most \(p\), and every fixed error threshold is eventually below \(p\).
For each fixed \(\delta>0\) the ratio to \(n^{1/2-\delta}\) is at least \(n^{\delta-1/p}\ge n^{\delta/2}\to\infty\) uniformly since \(n\ge p\) eventually.
The constants \(c_p,k_p\) may deteriorate with \(p\) because the degree is chosen separately at each stage.

For \(r_V\) protected trace values, the valuation of their trace polynomial at \(\zeta+\zeta^{-1}\) for \(\operatorname{ord}\zeta>H_0\) is at most \(2r_V/(\ell-1)\) by the two differences of roots of unity per value.
The last mesh term dominates once \(J-b_0>2r_V/(\ell-1)\) in v15 notation, even at orders divisible by \(\ell\).
Thus the negative valuation in v15 (3) persists at every order above \(H_0\).
The exact denominator \(\ell^J\) makes \(\ell^J P\) primitive with total logarithmic measure \(J\log\ell+\mu\ge\log\ell\).
The [v169 test](../../claims/Yin_C_G0917_v169.md#multiplicities) motivates the scale and [v167](../../claims/Yin_C_G0917_v167.md#correction) supplies notation.
Their arithmetic conclusions for integral inputs are unnecessary here.
This example supplies no shrinking family for the [integer-polynomial contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and review limits

The recorded sources suffice for the results used here.
I compared the particular divisor, kernel, Fourier and prime-product steps with [R1257](Yin_R_G1257_v1.md#finding), [R1304](Yin_R_G1304_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding).
Bell, pp. 3, 6–8, supplies the cyclotomic factorization, integrality and value at one.
Kedlaya, Theorem 4, p. 3, is used at modulus one, with no numerical threshold required.

I compared the [v175 decision](../../claims/Yin_C_G0917_v175.md#decision-clustered-prime-separation) and R1773 with the exact simultaneous construction after checking the interfaces above.
The appended decision leaves the inspected proof hash unchanged.
For its predecessor inputs I used the recorded source checks in [R1662](Yin_R_G1662_v1.md#finding), [R1663](Yin_R_G1663_v1.md#finding) and R1664 for the congruences, primitive sums, inverse charts, change of variables and concentration.
I checked the Hoe63 widths and conditional exponential moment, GS20 fixed modulus and prescribed leading coefficients, Wus02 logarithmic form assumptions and Smy08 primitive height convention against the source units below.
The earlier bibliography issue about the chart and concentration references is covered by the entries TayInv, Hun09 and Zha22 in the [bibliography](../../literature/references.bib).
I accept the external statements at these recorded scopes without a new inspection of the original proofs.
I found no circular use of v176 or outstanding source issue affecting this argument.
This is a mathematical review of the fixed prose proof, without proof-assistant verification, coverage of later changes or a completion review for G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v176 statement](../../claims/Yin_C_G0917_v176.md#statement) | Both bounds in (1), real finite support, allowed full grids, normalization and arbitrary conductors. |
| [Finding](#finding) | [Largest conductors](../../claims/Yin_C_G0917_v176.md#large) | Resultant, signed mean, pointwise radial cancellation, chord bounds and total tail above the fourth power. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0917_v176.md#coordinates) | Fourier inversion, both sums, divisor product, affine transfer, cutoff and maximum including the tail. |
| [Finding](#finding) | [Deterministic consequence](../../claims/Yin_C_G0917_v176.md#spread) | Hypotheses, strict threshold, means, maximum, monotonicity and both counts in (2). |
| [Finding](#finding) | [Linked powers](../../claims/Yin_C_G0917_v176.md#linked) | One polynomial for the full range, inverse, sample means, real substitution, cost, normalization, uniform lower bound and both signs. |
| [Finding](#finding) | [Shrinking measures](../../claims/Yin_C_G0917_v176.md#sequence) | Order of choices, all thresholds and grids, dyadic sample size, exceptional exponents, arbitrary fixed budgets, primitive products and valuation loss. |
| [Finding](#finding) | [G0917 v175](../../claims/Yin_C_G0917_v175.md#statement) | Definitions, common polynomial, fixed data, unit directions, enlarged cost and grid ranges, both assertions of (2) and retained G0910 v15 conclusions. |
| [Finding](#finding) | [Prime pairs](../../claims/Yin_C_G0917_v175.md#cluster) | Availability for each fixed exponent, paired weights and size. |
| [Finding](#finding) | [Common signs](../../claims/Yin_C_G0917_v175.md#signs) | Three tests, frequency shift, mesh and uniform bounds. |
| [Finding](#finding) | [Primitive weights](../../claims/Yin_C_G0917_v175.md#weights) | All dilations and orders, diagonal cost and replacement rates. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0917_v175.md#sampling) | Changed estimates through the real and rational constructions, moment errors and simultaneous sample maximum. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0917_v175.md#dual) | Fixed positive direction bound, prime test and conductor-independent correction cost. |
| [Finding](#finding) | [Grid transfer](../../claims/Yin_C_G0917_v175.md#transfer) | Nonnegative products and signed interpolation with the stated additive error. |
| [Finding](#finding) | [G0910 v13](../../claims/Yin_C_G0910_v13.md#notation) | Primitive logarithms, Möbius expansion and normalization, including the radial use via polynomial factorization. |
| [Finding](#finding) | [G0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Divisor bound for each positive exponent. |
| [Finding](#finding) | [G0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial Fourier coefficient and both identities in (2) at the linear level. |
| [Finding](#finding) | [G0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Product bound (3) for arbitrary distinct primes, including the cutoff in v176. |
| [Finding](#finding) | [G0147 v52](../../claims/Yin_C_G0147_v52.md#interpolation) | Affine part of (1) for nonvanishing kernels, including roots on the circle. |
| [Finding](#finding) | [G0910 v15](../../claims/Yin_C_G0910_v15.md#statement) | Fixed parameters, rational signature, exterior measure accuracy, prefix, protected orders, all primitive products and fixed energy ranges. |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G0910_v15.md#mesh) | Reduction at the auxiliary prime and precision with the modified sampling input. |
| [Finding](#finding) | [Root transfer](../../claims/Yin_C_G0910_v15.md#roots) | Perturbations, irreducibility, preservation under powers and finite comparisons. |
| [Finding](#finding) | [Exact denominator](../../claims/Yin_C_G0910_v15.md#valuation) | Content, extra log measure and (3) at every unprotected order. |
| [Finding](#finding) | [Unbounded comparisons](../../claims/Yin_C_G0910_v15.md#large) | Height, noncoincidence, primitive losses and uniformity outside the finite box. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0910_v15.md#energy) | Matched moments and the fixed-power scope for single and paired lists. |
| [Finding](#finding) | [G0917 v167](../../claims/Yin_C_G0917_v167.md#correction) | Definition of the inverse and sign convention only. |
| [Finding](#finding) | [G0917 v169](../../claims/Yin_C_G0917_v169.md#multiplicities) | Motivating one-sided scale only. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, factorization, integral coefficients and values at one. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count at modulus one with exponent three. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign tails and exponential moment for the sampling estimates. |
| [Finding](#finding) | [Prescribed irreducibles](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | Fixed field, prefix length, monic modulus and unit residue for every large trace degree. |
| [Finding](#finding) | [Logarithmic forms](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero forms with at most three arguments and explicit degree and height dependence. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive leading coefficient and absolute height. |
| [Finding](#finding) | [R1773](Yin_R_G1773_v1.md#finding) | Prior independent coverage of the exact v175 proof including the modified construction. |
| [Finding](#finding) | [R1664](Yin_R_G1664_v1.md#finding) | Prior coverage of the unchanged G0910 v13–v15 inputs and external statement scopes. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Explicit affine interpolation constant for a single kernel. |
