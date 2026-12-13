---
author: Yin
---

# Independent review of Taylor coefficients for exterior roots in short arcs

## Finding

**I recommend acceptance of (2) in [C917 v124](../../claims/Yin_C_G0917_v124.md#statement) for the retained sum defined in (1).**
Both assertions hold uniformly for the full joint limit in the statement, with one step for all the selected starts and orders of each input.
I found no missing mathematical premise or necessary proof repair.
The sign in the interpretation of (1) is specified below.
This finding makes no adoption or Task decision.

At 2026-12-13T10:16 UTC I completed this review as an independent Codex reviewer for Yin, the human record author.
I checked the entire working candidate, lines 1–306, SHA-256 `5C83C0BEEAF48680768703492FD3CF5134F5D416241E2E116185C0DF1348E95C`.
I had no role in development or repair and no discussion with the proposer.
I received the fixed candidate and checking instructions, reconstructed the argument and checked its mathematical inputs before consulting prior project verdicts.
I then compared the relevant scopes of [R1704](Yin_R_G1704_v1.md#finding), [R1708](Yin_R_G1708_v1.md#finding), [R1709](Yin_R_G1709_v1.md#finding) and [R1720](Yin_R_G1720_v1.md#finding).
None supplies the new uniform estimate.

### Scope, sign and scale

For a trace list \(w\) write \(C_b(w)=b^{-1}\sum_{d\mid b}\mu_{\rm M}(d)w_{b/d}\).
The reflection in [v123](../../claims/Yin_C_G0917_v123.md#powers) changes each exterior radius from \(e^{u_i}\) to \(e^{-u_i}\) before taking the power \(b/d\), preserving its argument.
Thus (1) is \(C_{an}(t_I-s_I)\), the contribution of \(I\) to the ordinary minus reflected primitive coefficient, as in [v120 (2)](../../claims/Yin_C_G0917_v120.md#multiples).
Read line 54 with the outer minus in v123 (3) still to be applied.
For the full exterior list of that polynomial, \(C_{an}(t)\) is integral and \(\theta_{an}=\rho(-R_I(n))\), including ties.
Indeed, after removing the factors of lower order from the reversal, choose \(f_b\) to be the negative of the residual coefficient of \(z^b\).
Division by \((1-z^b)^{f_b}\) preserves integrality and clears that coefficient without changing the lower ones.
Logarithmic differentiation gives \(t_b=\sum_{l\mid b}l f_l\) for the integer exponents, whence \(C_b(t)=f_b\).
The difference is additive over sublists before rounding, whereas the rounded remainders need not add.
No integrality or rounding identity for arbitrary exterior data is needed in (2).

The range of \(a\) gives \(G\le g^\delta\), \(\log a\le(1-\delta)L/\delta\) and \(\log N=L+\log T\).
In particular \(\log(an)\le L/\delta+\log T=o(T)\) for \(1\le n\le N\).
The [prime bound in v123](../../claims/Yin_C_G0917_v123.md#means) yields \(\log M\ll Y+\omega(a)\log D\), with no repeated cost for common primes.
Since \(\log D=O(\log L)\), the stated sufficient conditions give \(o(L)\).
The proof uses only the eventual bound \(\log M\le\sigma L/2\), without any separate bound on the number of prime factors.

### One step and the Taylor error

With \(Q=\lceil e^{4\sigma L}\rceil\) and \(r\le m\) centers, \(Q^r+1\) multiples in \(Q^r\) half-open boxes give \(1\le q_0\le Q^r\) and errors at most \(2\pi/Q\) in radians.
The cost of passing from centers to labels is at most \(q_0 B_0/N\) simultaneously, including at the circular cut.
Thus \(q=Mq_0\) satisfies
\[
 \log q\le(4m+1/2)\sigma L+o(1)<L/4,\qquad
 \max_i|\varphi_i|\le2\pi e^{-7\sigma L/2}+B_0 e^{-3L/4}/T\le e^{-3\sigma L}.
\]
Also \(qH^2/N\le e^{-(3/4-2h_0)L}/T=o(1)\).
Before multiplication by \(M\) each nearest multiple of \(2\pi\) is unique, so conjugate residuals are opposite independently of arc assignment.
A multiple of \(\pi\) within this error has zero residual.
For a negative real label the initial phase remains \((-1)^{an/d}\), even when the powered base is positive.

For \(d\mid M\), adding \(aqs\) to \(an\) preserves divisibility by \(d\), and \(M l_i s/d\) is integral for integral \(s\).
This explains both the fixed divisor set and the factor \(e^{\mathrm i s\varphi_i/d}\) in (4).
The initial phase uses the integer \(an/d\) on the original lift, including when \(d\nmid n\).
Integrating in (4) and retaining \(1/a\) gives the denominator \(a(n+qs)\) at each prescribed shift.
The integral is entire in \(s\) even at \(-n/q\), by the locally uniformly convergent exponential series on each finite integration interval.
Conjugation for real \(s\) makes the Taylor section real.

On the entire disk of radius \(R=e^{\sigma L}\) the additional exponential cost in modulus is at most \(\exp(R(e^{-3L/4}+e^{-3\sigma L}))=e^{o(1)}\).
The lengths sum after division by \(a\) to at most \(2M_0(1+\log D)\), and \(nG\le T\).
The Taylor tail therefore costs at most
\[
 2M_0(1+\log D)e^{T+o(1)}
       \frac{(H^2/R)^{k+1}}{1-H^2/R}
 \ll_{M_0}(1+\log D)e^{-7T}=O(e^{-3T}),
\]
since \((\sigma-2h_0)Lk\ge8T\).
This bound uses no cardinality estimate.

### Aligned starts and the common orders

The second box argument gives at least \(b_0 N/24^m-1\) distinct positive differences by subtracting a single least index.
Each center error is at most \(\pi/12\) and \(b_0 B_0<\pi/12\).
With \(c=b_0/(4\cdot24^m)\), removing differences below \(cN\) leaves at least \(2cN\) eventually.
Use \(K=\lceil\log(b_0/c)/\log(1+\zeta)\rceil\) successive intervals of the stated ratio starting at \(c\).
One common \(\mathcal J\) contains at least \(A N\) aligned indices, where \(A=2c/K\), and \((1+\zeta)b_0<1\).
These choices also work for zero radius, overlapping arcs and repeated centers.

The floor on \(\Lambda_i\) and (3) give \(2\sigma\le\alpha_i\le1+\log(4/\sigma)/L\).
Since some \(t_i=1\) and \(\alpha_i-h_0\ge1.9\sigma\), the bounds \(2/3\le B_*\le1/\sigma\) follow eventually.
The orders in (5) lie between \(2cU/3\) and \(U/\sigma\) and number at least \(2\zeta cU/3-1\).
With \(k\le11U/\sigma\) and \(U\to\infty\), both their count and their minimum are at least \(\eta k\) for \(\eta=\zeta c\sigma/33\).

For (6), \(B_*(\alpha_i-h_0)\ge t_i\) bounds every normalized expression by \(\zeta x_0 t_i\), and equality in this comparison for a maximizing ratio gives the lower bound \(-\zeta x_0\) for the maximum.
At \(t_i<\sigma/4\) the upper bound is \(x_0\sigma((1+\zeta)/4-1.9(2/3))<-\sigma x_0/2\).
As \(\zeta=\sigma/1000\), this leaves at least \(\sigma x_0T/3\) of logarithmic loss relative to \(M_j(n)\).
At and above the cutoff \(|\lambda_i|\ge qG\sigma/4\), so the floor does not alter any leading mass.
All maximizers survive and
\[
 0\le \log(\mathcal M_j(n)/M_j(n))
 \le\log|E|\le\log(4M_0/\sigma)+L/\delta=o(T)
\]
by summing \(u_i\ge\sigma g/4\) on \(E\).

### Coefficient extraction and residual terms

Multiplication by \(an\,j!\) after extracting order \(j\) in (4) gives the displayed integral of v124 with the factor \(n\), the original phase and the Möbius sign.
Throughout its interval \(|qt+\mathrm i\varphi_i/d|\le|\lambda_i|/d\).
At \(d=1\) integration by parts gives the upper endpoint \(e^{nU_i}\lambda_i^j\) with positive sign.
On \(E\) the lower endpoint and differentiated factor cost, relative to \(e^{nU_i}|\lambda_i|^j\), at most
\[
 e^{-2nU_i}+\frac{jq}{n|\lambda_i|}
 \le e^{-c\sigma T/2}+\frac{4j}{\sigma cT}.
\]
Here \(nG\ge cT\) and \(j=O_m(T/L)\).
For \(d\ge2\), integrating \(ne^{nt}\) gives a bound \(e^{nU_i/d}\), so the total relative cost on \(E\) is at most
\(\sum_{d\ge2}d^{-j}\le 2^{-j}(1+2/(j-1))=o(1)\).
This works even for arbitrarily slow divergence of \(T/L\).
Dividing by the sum \(\mathcal M_j(n)\) averages these relative errors with total weight one.

Outside \(E\) use the length \(2U_i/d\) instead.
After normalization the bound is
\[
 2na\mu_I e^{-\sigma x_0 T/3}\sum_{d\ge1}d^{-1-j}=o(1)
\]
because \(x_0\ge c\) and \(\log(na)=o(T)\).
This requires the approximation (3) for the shallow labels as well.
It places no restriction on their number.
Thus the error in (7) is uniformly additive, including at a zero of \(S_j(n)\).

### Variation, orientation and the quadratic average

Fix any one of the indicated orders.
Differentiating the normalized positive masses gives the two derivative identities preceding (8), with
\(\bar t'=T(\sum_i p_i t_i^2-\bar t^2)\).
The pair formula for the variance follows by expansion.
Since \(\bar t\in[0,1]\), the integrated variance is at most \(1/T\).
The weighted absolute deviation is at most the square root of the variance, so integration over length at most one gives total variation at most \(\sqrt T\) summed over labels.
The cells for \(\mathcal J\) have combined length at most \(\zeta b_0+1/N<1\).
On each cell \(|(\log p_i)'|\le T\) compares each left endpoint product \(p_i p_l\) to its values in the cell with factor \(e^{2T/N}=e^{2G}\).
The pair summands are nonnegative, giving the discrete bound through the last cell.

For each fixed arc assignment the derivative of its amplitude in \(x\) has modulus at most the sum of \(|p_i'|+B_0 p_i\) over that arc, since \(N|\Delta_i|\le B_0\).
Each amplitude has modulus at most one, so a product with another conjugated amplitude has variation at most \(2(\sqrt T+B_0)\).
For center difference \(\theta\) between distinct components every partial geometric sum has modulus at most \(\pi/|\theta|_{2\pi}\le\pi N/D_0\).
Summation by parts on **all** of \(\mathcal J\) therefore costs in total
\(O(m^2(1+B_0+\sqrt T)/D_0)=O_{m,B_0}(L^{-1/8})\) after division by \(N\).
Restricting that cancellation to aligned starts would lack this justification.

Within a component a path of at most \(m-1\) edges gives the stated circular bound on \(\Delta_{il}\).
Both \(q\Delta_{il}\) and \(\varphi_i-\varphi_l\) are uniformly \(o(1)\) and congruent modulo \(2\pi\), hence equal.
In particular
\[
 |\lambda_i-\lambda_l|\le qG\left(|t_i-t_l|+(mD_0+2B_0)/T\right).
\]
The triangle inequality bounds the distance of the unit directions by \(2|\lambda_i-\lambda_l|/(\sigma qG/4)\), and telescoping the powers costs a factor \(j\).
In the squared estimate the weighted depth term over the indicated pairs is bounded by twice the full variance and their total weight is at most one.
Consequently the left side of (10) is
\[
 O_{m,B_0}\!\left(j^2(e^{2G}/T+D_0^2/T^2)\right)
 =O_{m,B_0}(T/L^2+L^{-1/4})=o(1).
\]
This controls the orientations in weighted mean, without pointwise agreement of all labels.

Expanding \(|S_C|^2\) uses \(\xi_i^j\overline{\xi_l^j}\) with \(e^{\mathrm i n(\Phi_i-\Phi_l)}\).
Replacing \(\xi_i^j\overline{\xi_l^j}\) by one costs exactly \(|\xi_i^j-\xi_l^j|\) in modulus before weighting.
On aligned starts the remaining real part is at least \(\cos(\pi/3)=1/2\).
The component masses sum to one, so their squares sum to at least \(1/m\).
By Cauchy–Schwarz the normalized linear error on the aligned subset is at most the square root of (10), since \(\#\mathcal J\le N\).
Keeping only nonnegativity of the component squares elsewhere and using the full interval cross term estimate gives
\[
 N^{-1}\sum_{n\in\mathcal J}|S_j(n)|^2\ge A/(2m)-o(1)\ge b,\qquad b=A/(4m).
\]
All bounds are uniform in the order, with no summation of an uncontrolled error over orders.

### Density and final coefficient bounds

Since \(|S_j|\le1\), at least \(bN/2\) starts per order have \(|S_j|\ge\sqrt{b/2}\).
Set \(\gamma=b\eta/4\).
There are at least \(2\gamma Nk\) such pairs, so removing starts with fewer than \(\gamma k\) pairs leaves at least \(\gamma Nk\) pairs on at least \(\gamma N\) starts.
At a counted pair the modulus on the left of (7) lies between \(\sqrt{b/2}/2\) and \(2\) eventually.
By (6) and the mass comparison,
\[
 \big|\log |a_j(n)|+j\log H\big|
 \le \zeta x_0T+\log |E|+\log(an)+\log(j!)+O_{m,B_0}(1)+O(je^{-h_0L}).
\]
Here \(\log(j!)=O_m(T\log L/L)\), and the last error accounts for the floor in \(H\).
All terms after the first are uniformly \(o(T)\).
The allowed half-width is at least \((h_0/3-o(1))x_0T\) since \(Lj\ge2x_0T/3\).
This exceeds the bound because \(x_0\ge c\) and \(\zeta=h_0/100\).
Every counted order qualifies, each contributing at least \(\eta k\).
Thus \(c_1=\gamma\) and \(\rho_1=\min(1/2,\gamma\eta)\) suffice.
The shift bound places every final index in \([cN,2N]\).

### Dependency and source findings

I checked [v123, powers](../../claims/Yin_C_G0917_v123.md#powers) and [the prime estimate](../../claims/Yin_C_G0917_v123.md#means) directly in the working version with SHA-256 `186B40B79DE4A4BD8ECD4CB756503BCBFBBE39B94D2494A30CC452CC7DA05C3C`.
Its conventions and prime estimate agree with the corresponding bindings of R1720.
The polynomial interpretation uses only reflection and integral Euler inversion.
For the auxiliary assertion on the cost of primes, I checked [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) against the [source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
Modulus one and residue one are admissible.
With \(A=3\) and \(\epsilon=1\) there, \(\pi(Y)\ll Y/\log Y\), hence \(\sum_{p\le Y}\log p\ll Y\).
I accept this at statement scope.
The main argument assumes the bound on \(\log M\) directly and is independent of the counting and energy results in v123.

I checked the [EPF26 simultaneous Dirichlet statement](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) on [PDF p. 8](../../literature/pdf/EPF26.pdf#page=8).
In turns with parameter \(Q\) and dimension \(r\) it gives denominator at most \(Q^r\) and residual at most \(1/Q\) before multiplication by \(M\).
This identifies the method of the first box argument, which is proved directly.
The count of many aligned starts uses the separate finite subtraction argument.
I also checked and accept [Shapiro, Sha23, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) for Cauchy's estimate.
The bound above holds on the closed disk and division by the derivative factorial gives exactly the Taylor coefficient bound.
The source evidence is sufficient at these uses.
I did not audit the external proofs in full.

The calculations in v119 and the lifts in v120 supply provenance.
The proof uses none of their bounded-list compactness, divisor tail estimates or density conclusions.
The window in [v115 (1)](../../claims/Yin_C_G0917_v115.md#statement) matches exactly with \(\rho=\rho_1\) and real coefficients.
Its product estimate is a possible subsequent use, with the extra degree condition essential for that invocation.
In fact \(k^2/\log H=(1000/\sigma^3+o_m(1))T^2/L^3\), which exceeds one at \(T=L^{3/2}\) eventually.
There is no circular dependence.

The constants are uniform for fixed \(m,B_0,M_0,\delta\) as both \(L\) and \(T/L\) tend to infinity under the stated restrictions.
The step and successful indices may depend on the input.
Positive masses are essential in the variance and aligned pair arguments, and repeated or coinciding labels cause no loss.
This review gives no control of omitted divisors, unrestricted signed cancellation, a growing number of arcs, later applications or completion of the [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v124 data](../../claims/Yin_C_G0917_v124.md#data) | Opening comparisons, full list and arc hypotheses, scales, modulus cost, primitive difference (1), sign and retained divisors. |
| [Finding](#finding) | [v124 statement](../../claims/Yin_C_G0917_v124.md#statement) | All quantifiers and constants in (2), common step, simultaneous integer shifts, reality, coefficient weight, range and limitations. |
| [Finding](#finding) | [v124 shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Box approximation (3), actual lifts, conjugation, divisibility, entire integral (4), normalization and absolute Taylor tail. |
| [Finding](#finding) | [v124 interval](../../claims/Yin_C_G0917_v124.md#interval) | Positive density of aligned starts, common interval, order count (5), maxima (6) and depth cutoff. |
| [Finding](#finding) | [v124 normalization](../../claims/Yin_C_G0917_v124.md#normalization) | Sum of masses, coefficient extraction (7), boundary terms, all retained divisors and arbitrarily many shallow occurrences. |
| [Finding](#finding) | [v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Both derivative identities, integrated variance and variation (8), discrete weighted pair estimate through the final cell. |
| [Finding](#finding) | [v124 components](../../claims/Yin_C_G0917_v124.md#components) | Full interval cancellation, circular paths, normalized powers, weighted quadratic error (10), positivity and uniform mean square (9). |
| [Finding](#finding) | [v124 orders](../../claims/Yin_C_G0917_v124.md#orders) | Pair counts, uniform logarithmic errors, coefficient endpoints, total weight, positive sign and final limits. |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Reflection, primitive inversion and the outer minus in (3) for the polynomial interpretation only. |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Prime logarithm sum at the cutoff in v124, lines 127–130 of v123 only. |
| [Finding](#finding) | [Ked07 prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the sufficient condition on the modulus cost. |
| [Finding](#finding) | [v111 reflection](../../claims/Yin_C_G0917_v111.md#statement) | Original and reflected traces and multiplicities only. |
| [Finding](#finding) | [v111 integrality](../../claims/Yin_C_G0917_v111.md#identity) | Euler exponents and the original trace identity at lines 128–129. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial removal and uniqueness for the reversal. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Ordinary minus reflected coefficient and rounding sign only. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Formula (2), divisors of the original multiple, phase lifts and negative real bases. |
| [Finding](#finding) | [v119 orders](../../claims/Yin_C_G0917_v119.md#orders) | Comparison of order selection and normalization only. |
| [Finding](#finding) | [v119 phases](../../claims/Yin_C_G0917_v119.md#phases) | Identification of the bounded-list argument replaced in v124. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Exact coefficient hypothesis and separate degree restriction only. |
| [Finding](#finding) | [EPF26 simultaneous approximation](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Slide 8 in turns for the centers before multiplication by the modulus, for attribution only. |
| [Finding](#finding) | [Sha23 Cauchy estimate](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 on the closed disk for the entire integral in (4), at statement scope. |
