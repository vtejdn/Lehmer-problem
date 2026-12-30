---
author: Yin
---

# Independent review of sampling on arbitrary grids after common division

## Finding

At 2026-12-30T08:31 UTC I found no mathematical gap in the [statement of C992 v5](../../claims/Yin_C_G0992_v5.md#statement) or its proof through (11), including the counting and orbit consequences.
I checked the entire 18,189-byte working file with SHA-256 `10FBF3B0548181597DECDD18748FCCE6487F6AD218327D49215F9F5CA727E9F7`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the mathematical objective, the scope of delegation and specific questions about the argument.
I formed my initial findings from the candidate and the mathematical bodies of its dependencies with assessment histories withheld, before consulting decisions, review findings or source audits.
I received no development dialogue or author defense.
This review concerns an intermediate implication and makes no Task decision.

### The reduced pencil and the two height inequalities

Reciprocity gives the formal coefficients \(-t_j\) of \(\partial P/P\) in positive degrees.
The coefficient of \(-Y/H\) at each positive multiple of \(T\) is \(2g=d\), so \(L/A\) has the integral series of v1 even when \(T\le d\).
The end coefficients in \(H(\partial P-gP)-PY\) cancel.
At every root \(\alpha\) of \(P\), irreducibility and \(\mu>0\) give a simple nonzero nontorsion root and \(DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0\).
At a root of \(H\) the value is \(DL=-PY\), so the common divisor is precisely the indicated factor \(G\) of the squarefree \(H\).
Its constant and leading coefficients are units, giving integral division and leaving \(A_0,C_+,C_-\) of degree \(n=N+d\) with constant one and unit leading coefficients.
The weights \(-Y(\xi)/T\) sum to \(r_0=d\) by finite orthogonality, hence \(N\ge1\).
Repeating the representatives over \(kT\) multiplies \(H,Y,A,L\) by \((1-X^{kT})/(1-X^T)\), preserving the reduced quotient and dividing the surviving fraction by \(k\).

The common logarithmic contribution is \(m(G)=0\), including in the joint height.
Conjugation preserves \(b\), and \(\mu\le h\) and \(0\le b\le h+\log 2\) follow from the integral and the endpoint values.
For C147 v304 (2) take the identity matrix and the integer pair \(L_0,A_0\).
The quotient is nonconstant, the denominator has measure \(\mu\le1\), and its entire class of simple nontorsion poles has primitive polynomial \(P\).
Thus \(\mu\gg e^{-24h}\), giving the first inequality of (1) with an absolute constant for every permitted input.

Assume now \(J\le CM\) and \(\lvert\mathcal A\cap\boldsymbol\mu_M\rvert\ge\rho M\), with \(M\ge2\), fixed \(C\ge1\) and \(0<\rho\le1\).
We have \(\rho M\le N\le n\le CM\) and \(dE\le CM\).
The logarithmic derivatives of \(C_+/C_-\) and \(C_-/A_0\) are \(2f/(2-R)\) and \(-Rf/(2-R)\).
Their maximum modulus divided by \(|f|\) dominates \(\max(1,|R|)/|2-R|\) almost everywhere.
This gives the comparison of v2 with \(h\le b+\log n-m(f)+O(1)\).
For each derivative divided by \(n\), the two signs and the two radial ranges give four groups plus the absolute constant from exterior roots.
Their moduli are bounded using functions \(V\) with nonnegative real part and \(0\le V(0)\le2\).
The analytic logarithm of \(1+V\) has imaginary part bounded by \(\pi/2\), so taking the real part of the mean of its square bounds the second moment of its real part by \(\log^2 3+\pi^2/4\).
The boundary bound follows by exhaustion away from the finite pole set.
This controls the positive logarithms in the comparison and gives \(\|v_+\|_2\ll_C1\) since \(|1-X^M|\le2\) and \(n/M\le C\).
As \(m(1-X^M)=0\), substituting \(m(f)=\log M+\int v\,d\nu\) leaves at most \(\log C+\int v_-\,d\nu\) from \(\log n-m(f)\).
These estimates establish (4) without using a lower bound on \(T/d\).

### Grid values and remaining poles

At a surviving point \(\xi\) of the new grid the term \(-X/(X-\xi)\) in \(f\) combines with the derivative \(-M/\xi\) of \(1-X^M\) to give \(Z(\xi)=M\).
Every grid pole of \(f\) is at most simple.
All finite poles left in \(Z\), including those at roots of \(Q\) outside the grid, occur in \(A_0C_+\).
The integral polynomial \(\Omega=A_0(A_0^2+L_0^2)\) has degree \(3n\), unit endpoints and measure \(\mu+2b\).
Removing every grid root with its full multiplicity divides out monic integral cyclotomic factors and preserves the measure and leading sign.
The determinant of multiplication by \(\Omega_0\) modulo \(X^M-1\) is a nonzero integer, giving the product bound over all \(M\) points.
The remaining poles cancel in \(\Omega_0 Z\), whose degree excess over \(\Omega_0\) is at most \(M\) since \(f\) is bounded at infinity.

At a sample in \(S\) both polynomials are nonzero and \(v=0\).
Subtracting their radial errors therefore gives \(\mathcal P_s*v\ge-E_s(\Omega_0)-Ms/2\) there.
For a root of depth \(u\) and argument \(\phi\), the additional grid mean after smoothing at \(1/M\) is \(M^{-1}\log|1-e^{-Mu-1-iM\phi}|\le M^{-1}\log 2\).
The unsmoothed mean is nonnegative by the determinant, and the degree correction is at most \(3C/2\).
This gives both parts of (5) with no relation between \(M\) and \(T\).

### Reflected roots and the dyadic sum

For two exterior roots the distance of their reflections equals the original distance divided by the product of their moduli.
For two points in the closed disk the difference of the squared moduli in the disk distance inequality is \((1-|v|^2)(1-|w|^2)\).
The mixed case in (7) gives equality before radial damping.
Also \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0\) for \(|z|\le1\).
The logarithm series converges absolutely for the damped products.
Ordered distinct pairs contribute \(-\log\Delta(P)\), the two normalization factors cost \(2(d-1)\mu\), and the damping costs \(d(d-1)/(2R_0)\).
Each diagonal costs at most \(\log(2R_0)\) by \(1-r\ge1/(2R_0)\).

The inequality \(-\log\Delta(P)\le dE-d\log d\) also holds when the deficit is truncated to zero.
Since \(d\log(2M/d)\le2M/e\) and \(d^2/R_0\le C^2 M\), (7) bounds \(\sum_{k\le R_0}|p_k|^2/k\) by \(O_C(M+d\log(R_0/M))\) for every \(R_0\ge M\).
Here \(r^k\ge e^{-1}\) on the partial sum.
For positive frequency \(k\), the logarithmic coefficient of \(P\) is \(-\overline{p_k}/(2k)\), including roots on the circle by the square integrable radial limit.
Centering removes \(sd/2\) and the two frequency signs give the factor \(1/2\) in Parseval.
Through \(M\) the extra weight \((1-e^{-sk})^2/k\) is at most \(s\).
Above \(M\) the block ending at \(2^{j+1}M\) costs \(O_C(2^{-j}(1+j))\) by the partial sum at that endpoint and the weight \(2^{-j}/M\).
The total tail is \(O_C(1)\), absorbed by \(Ms\ge1\) throughout (6).

### Complete orbits and all radii

The surviving orders form a finite nonempty set and contribute exactly one copy of each primitive fraction, including the point zero if order one occurs.
C345 v934 (3) applies to any such set with \(N=\sum_q\varphi(q)\).
For \(a\le1/(2\max q)\) the finite KMY25 count has mean \(2Na\) with disjoint interiors at each order, including the wrap at one.
For larger \(a\) the proof in v934 sums translated triangular overlaps for every numerator pair, with the zero lift contributing \(2Na\).
This remains valid at \(a=1/2\) and includes pairs of equal denominators.
Only the weighted pair estimates use \(\psi(q)=aq\) beyond \(1/2\).
They allow nonnegative weights.
On the dyadic band ending at \(Y_0\) the ordinary excess after summation costs \(O_\eta(Y_0^{-\eta/2}(Na)^{1+\eta})\).
With cutoff \(4Y_0^2\) the three exceptional classes gain the inverse square of the cutoff, \(e^{-4Y_0}\) and \(e^{-4Y_0^2}\) respectively, enough for summability even with the remaining polynomial and logarithmic factors.
Restricting both vertex sets to positive weight preserves every weighted sum and keeps the later subgraphs on that support.
A failing vertex then has relative mass \(0<x<1\) and deletion increases quality strictly by the concavity estimate in v934.
I retained the valuation conclusions only on the retained vertices as in R1836.

At \(\eta=1/8\) taking square roots gives the exponents \(1/2,9/16\) with a fixed constant even for \(Na<1\).
For \(0<a\le1/2\), differentiation of \(W_s\) gives
\[
 -W_s'(a)=\frac{\pi\cos(\pi a)\sinh^2(s/2)}
 {\sin(\pi a)(\sin^2(\pi a)+\sinh^2(s/2))}
 \ll\min(a^{-1},s^2a^{-3}).
\]
The nonnegative integral before centering has finite mean since \(\mathbb E X_a=2Na\).
Subtracting the mean cancels the value at \(1/2\) and leaves the centered formula in (8) almost everywhere.
For each exponent \(\beta\) the norm integral after \(a=sy\) is at most a constant times \((Ns)^\beta\int_0^\infty\min(y^{\beta-1},y^{\beta-3})\,dy\).
Both exponents lie strictly between zero and two, so this also covers \(s>1/2\).
Squaring and using \(N\le CM\) and \(Ms\ge1\) yields (8).

### Cell counts and the threshold in (9)

The unit endpoints give total depth \(2\mu+4b\ll1+h\) with multiplicity.
Take \(c_1>0\) with \(3Cc_1\le1\) and \(3Cc_1/(4\pi)\le c_2/4\), where the lower bound constant \(c_2\) below is absolute.
Below \(4\pi/c_1\) the trivial fraction one suffices with a constant depending on \(C\), and above \(3CM\) the count vanishes.
In the remaining closed range \(s=c_1\lambda/M\) lies in \([1/M,1]\).
The fraction of cells with at least \(\lambda/2\) roots deeper than \(s\) is \(O((1+h)/(M\lambda s))\).
For a shallow root the indicated arc has distance at most \(\pi/M+s/2\le3s/4\) from its argument.
In the radial error formula the denominator is \(O(s^2)\) and the numerator exceeds it by at least \(s^2/2\).
This gives an absolute positive contribution per root almost everywhere on that arc.
Each occurrence belongs to one cell, so overlapping arcs still give \(c_2 B\lambda s\) as a lower bound for the integral on their union.

Each logarithmic ratio in \(U\) has mean \(b-\mu\) and its positive part has integral at most \(h+\log2-\mu\), giving \(\|U\|_1\ll1+h\).
The convolution difference costs at most twice this norm.
The degree term is bounded by \(3CMs\,Bs/(4\pi)\), absorbed by the second restriction on \(c_1\).
The centered terms have integral \(O_C((Ms)^{9/16}\sqrt{Bs})\) by (6), (8) and the measure of the union.
Against \(c_2 B\lambda s/4\) this costs \(O_C((Ms)^{9/8}/\lambda)=O_C(\lambda^{1/8})\).
Division by \(M\lambda s=c_1\lambda^2\) gives the two tails in (9).
Both decay exponents exceed \(7/4\), so the dyadic moment is \(O_C(1+h)\).

### Variable radii and block sampling

For a root of \(\Omega_0\) let \(r\) be the cyclic distance between its cell and the sample index and write \(t=t_j^*\).
For \(u\le1\) and angular separation \(y\) the derivative of its radial error is \(O((u+s)/((u+s)^2+y^2))\).
Integration from \(1/M\) to \(t/M\) costs \(O(\log(2t))\) for \(r<2\).
For \(r\ge2\) we have \(y\ge2\pi(r-1)/M\), giving \(O(t/r)\), sufficient when \(r\le2t\).
For \(r>2t\) interpolation with \(O(t(Mu+t)/r^2)\) at weights \(5/6,1/6\) gives the required bound since \(Mu+t\le t(1+Mu)\).
For \(u>1\) the cost \(O(t/M)\) fits the same bound since \(1+r\le M\) and \(1+Mu\ge M\).
This verifies the transfer of v3 (11) for arbitrary simultaneous \(1\le t_j^*\le M\).

Counting all roots of \(\Omega\) only enlarges the majorant.
The probability norm satisfies \(\|c\|_1=3n/M+\sum u\ll_C1+h\).
From \(w_l\le a_l^{5/6}c_l^{1/6}\) the reciprocal exponent is \((5/6)(4/7)+1/6=9/14<2/3\), giving the asserted \(L^{3/2}\) bound.
There are at most two indices at each positive distance, so the sum of translates with weights \((1+r)^{-7/6}\) has a bounded norm multiplier without any factor of \(M\).
Pairing with \((t^*)^{7/6}\) in \(L^3\) and adding the initial scale of (5) proves (10).

Write \(\delta=|S|/M\ge\rho\).
The order \(M/\gcd(j,M)\) determines membership, which suffices for the block proof of v3.
For large interval length \(m\), conditioning at primes through \(y=K_1\delta^{-2}\log m\) leaves mean fraction at least \(\delta/2\) uniformly as \(\delta\ge\rho\).
The replacement at primes above \(m^6\) preserves the mean and costs \(O(m^{-4})\).
The increment and variance bounds \(4/y,C_1/y\) give the lower tail below \(\delta/4\) with exponent \(-\delta^2 y/(64C_1)\) using \(\delta y/(8C_1)\) in the exponential.
Thus \(K_1\ge256C_1\) suffices even for nonempty deficient intervals.
A stopped block of length in \([R_0,2R_0)\) for large dyadic \(R_0\) supplies \(\gg R_0\) distinct deficient starts inside its rejected half.
Halving with rounding permits only boundedly many lengths comparable to \(R_0\) in this class.
The starts from different blocks are disjoint, giving probability \(O_\rho(R_0^{-4})\) for a uniform residue and a bounded \(7/2\) moment.

A block of length \(t\) has at least \(\rho t/16\) samples and the kernel there is bounded below by a constant times \(M/t\).
After averaging, the factor is \(O_\rho(1/M)\) and nonnegativity permits summation over the full block.
Moving the center within one cell and taking scale \(R_0/M\) changes the kernel by a bounded factor.
Contraction and (4) then bound the positive part by \(O_{C,\rho}(R_0^{-2})\) per dyadic class.
The length term has bounded mean and (10) handles the errors.
This gives \(h\ll_{C,\rho}1+b+(1+h)^{9/14}\).
Above a threshold depending only on \(C,\rho\) the last term with its constant is at most \(h/2\), and below it \(b\ge0\) suffices.
This proves (1).

### Limits, counting and the reduced product

Bounded degree and \(\mu\le1\) bound each coefficient by \(e\binom dj\), so integrality forces \(d\to\infty\) along any sequence with \(\mu\to0^+\).
If the supremum in (2) fails to vanish, some fixed \(0<\eta\le1\) and a subsequence admit grid orders with intersection size at least \(\eta\max(J,M)\).
Then \(M\ge\eta J\to\infty\), excluding \(M=1\) eventually, and (1) with \(C=1/\eta,\rho=\eta\) contradicts \(b=o(x)\).
This reasoning allows every input parameter and every lift to vary.

Taking the nonzero integer product of \(L(\alpha)\) gives \(D^d\le2^d e^{T\mu}\Delta(P)\).
Since \(D>2d\), this gives \(dE\le T\mu\) even when the untruncated deficit is negative.
C933 v233 (1) forces that deficit to infinity for the stated units, with no hypothesis on power degrees.
Hence \(T/d\to\infty\) and \(J\le T+d+T\mu=O(T)\), so (2) at \(M=T\) gives \(N/T\to0\).
For \(\epsilon\ge0\) tending to zero, the largest qualifying support has size \(o(T)\) by subsequence selection, taking size zero for an empty family.
There are at most \(2^{2\sqrt T}\) unions of primitive orders.
For each support, Fourier inversion places the lifts in a subspace of its dimension, with an injective projection to that many coordinates.
For any fixed finite upper bound \(q\ge1\) on the options per nonzero orbit this gives at most \(2^{2\sqrt T}q^{o(T)}=\exp(o(T))\) choices, including the fixed coordinate at zero and the possible singleton at \(T/2\).

Since \(G(\alpha)\ne0\), the reduced identity gives \(D^d\le\Delta(P)\prod_\alpha|Q(\alpha)|\) by the same integer determinant for \(L_0\) and \(\prod_\alpha|\alpha|=1\).
Squaring and separating the cross distances gives exactly \(\Delta(P)\Delta(PQ)/\Delta(Q)\) on the right.
The denominator is at least one, also for \(N=1\).
The polynomials \(P\) and \(PQ\) are squarefree of the same total measure \(\mu\), and a leading sign change preserves the absolute discriminant.
Squaring the Vandermonde row norm bound in degree \(k\) gives \(k\log k+2(k-1)\mu\) as the logarithmic upper bound, implying (11).

If \(n<d^2\) then (11) gives \(d\log D\ll n\log(2d)\), so \(\log D\ge c\log^2(2d)\) forces \(n\gg_c d\log(2d)\).
For \(n\ge d^2\) this conclusion is immediate on a tail.
Subtracting \(d\) leaves the same lower order for \(N\), so \(E\le\log d\) gives \(J\ll_c N\).
This growth condition holds for \(D=5^d\).
The denominators in (2) and (3) are now comparable uniformly in \(M\).
A bounded cover by grids of orders \(O(N)\) would violate (3) on at least one grid.
An orbit carrying a fixed positive fraction forces \(m/N\to\infty\) on that subsequence by testing \(M=m\), and \(\varphi(m)\le N\) gives the asserted divergence.
These restrictions allow sparse intersections and supply no construction or upper bound ensuring \(b=o(x)\).

### Evidence and limits

I checked the selected decisions of the cited Claim versions.
With LF endings and a single final newline before assessment history, the mathematical bodies of C992 v1 through v3, C147 v304, C345 v933 and v934 and C933 v233 match the respective digests in R2829, R2830, R2832, R2547, R1833, R1836 and R2817.
I used the polar and unit estimates at their reviewed scope and checked the adaptations of the grid, reflection, variance and sampling arguments directly.
I found the local source evidence sufficient for the uses below.
In particular I accepted the finite KMY25 estimates at the qualified scope checked in R1836 for the August 2024 author manuscript and arXiv v2.
The local zero-weight note refers back to v934 for the deletion argument.
I checked that calculation in v934 itself.
I did not reopen the original source proofs, audit the full graph iteration or recheck all upstream chains.
This review establishes no conclusion about the unrestricted infimum in the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0992_v5.md#origin) | I checked the repetition of a period and the change in the surviving fraction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v5.md#statement) | I checked all parameters, the uniformity of (1), the limits in (2) and (3), the count and the two orbit consequences. |
| [Finding](#finding) | [New grid](../../claims/Yin_C_G0992_v5.md#reduction) | I checked common division, both height comparisons, exact sample values and cancellation at and away from the grid in (4) and (5). |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0992_v5.md#discriminant) | I checked the ordered product, diagonal and radial factors, Parseval and the complete dyadic sum in (6) and (7). |
| [Finding](#finding) | [Cyclotomic variation](../../claims/Yin_C_G0992_v5.md#cyclotomic) | I checked the all-radius variance input, centering, integrability and both powers leading to (8). |
| [Finding](#finding) | [Cell counts](../../claims/Yin_C_G0992_v5.md#clusters) | I checked both thresholds, depth, multiplicities, overlapping arcs, absorption and the moment in (9). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0992_v5.md#sampling) | I checked (10) for every choice of scales, the block tail, averaging and absorption in (1). |
| [Finding](#finding) | [Period and reduced degree](../../claims/Yin_C_G0992_v5.md#periods) | I checked both products, the uniform supremum argument, counting, (11) and both ranges of the reduced degree. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated context for the pencil question only. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the scope of the intermediate result with the original question. |
| [Finding](#finding) | [C992 v1 pencil](../../claims/Yin_C_G0992_v1.md#statement) | I checked (1) through (3) and the Fourier weights for arbitrary periods. |
| [Finding](#finding) | [Integral series](../../claims/Yin_C_G0992_v1.md#period) | I checked the end of each period and both vanishing coefficients of the numerator. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G0992_v1.md#division) | I checked the root evaluations, the gcd, the endpoint units and preservation of the measure. |
| [Finding](#finding) | [Fourier sum](../../claims/Yin_C_G0992_v1.md#crossings) | I used the inversion and total weight in (11) to check nonemptiness. |
| [Finding](#finding) | [C992 v2 conventions](../../claims/Yin_C_G0992_v2.md#statement) | I checked the polynomial and measure definitions in (1). |
| [Finding](#finding) | [Period product](../../claims/Yin_C_G0992_v2.md#period) | I checked (4), the integer determinant and the discriminant inequality for all allowed periods. |
| [Finding](#finding) | [Derivative comparison](../../claims/Yin_C_G0992_v2.md#loss) | I checked the polar substitution, the five groups and the inequalities leading to (5) and (6). |
| [Finding](#finding) | [Integral grid division](../../claims/Yin_C_G0992_v2.md#grid) | I checked full multiplicities and the remaining nonzero product at the new modulus. |
| [Finding](#finding) | [C992 v3 height and count](../../claims/Yin_C_G0992_v3.md#statement) | I checked the height convention and the scope of the earlier period restriction and option count. |
| [Finding](#finding) | [Three quotients](../../claims/Yin_C_G0992_v3.md#comparison) | I checked (4) and (5) at reduced degree with the new normalization. |
| [Finding](#finding) | [Radial error](../../claims/Yin_C_G0992_v3.md#poisson) | I checked (6) through (8), including the correction, the root formula and the first scale. |
| [Finding](#finding) | [Projection argument](../../claims/Yin_C_G0992_v3.md#clusters) | I checked how the arc lower bound and the signed logarithms apply to the new polynomial. |
| [Finding](#finding) | [Variable scales](../../claims/Yin_C_G0992_v3.md#larger) | I checked the distance and depth ranges of (11) and the probability norms in (10). |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0992_v3.md#blocks) | I checked the nonempty lower tail in (12), splitting and the moment from (13) for the new modulus. |
| [Finding](#finding) | [Block averages](../../claims/Yin_C_G0992_v3.md#sampling) | I checked (14), enlargement to all points, kernel comparisons and the sum over lengths. |
| [Finding](#finding) | [Fourier count](../../claims/Yin_C_G0992_v3.md#count) | I checked degree divergence, maximal support and injective coordinate projection for bounded options. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I used (2) for the complete simple nontorsion pole class with denominator measure at most one. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the reflected distance and the change of damping and discriminant term in (3). |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked the square integrable limit and the coefficient at each positive frequency. |
| [Finding](#finding) | [C345 v934 orders](../../claims/Yin_C_G0345_v934.md#orders) | I checked the general finite nonempty order set convention including order one. |
| [Finding](#finding) | [Arc variance](../../claims/Yin_C_G0345_v934.md#variance) | I used the first bound of (3) at exponent one eighth for all radii in turns. |
| [Finding](#finding) | [Finite KMY25 estimates](../../claims/Yin_C_G0345_v934.md#kmy) | I checked the small-radius count and the arbitrary nonnegative weight range in (4). |
| [Finding](#finding) | [Graph qualification](../../claims/Yin_C_G0345_v934.md#positive-support) | I checked preservation of the weighted sums and strict deletion on positive support. |
| [Finding](#finding) | [All numerator pairs](../../claims/Yin_C_G0345_v934.md#large-radii) | I checked periodization, the diagonal, equal orders and the role of the two overlap bounds. |
| [Finding](#finding) | [Separated orders](../../claims/Yin_C_G0345_v934.md#all-orders) | I checked the summable ordinary and exceptional pair bounds without a restriction on the orders. |
| [Finding](#finding) | [C345 v933 conditional mean](../../claims/Yin_C_G0345_v933.md#sieve) | I checked the uniform mean after fixing the small prime powers in the block argument. |
| [Finding](#finding) | [Conditional deviations](../../claims/Yin_C_G0345_v933.md#tail) | I checked the replacements, increments and variance used for the enlarged lower tail. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for irreducible units with all power degrees allowed and sufficiently small positive measure. |
| [Finding](#finding) | [C904 v55](../../claims/Yin_C_G0904_v55.md#index) | I checked (4) for monic separable polynomials after normalization of the leading sign. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv v1 for probability Haar measure and the natural logarithm with the leading scalar retained. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention in the TIFR electronic edition, Part I, Section 1.2, (1.2), including boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the use of Gauss’s lemma III.6.11 over the integers for the normalized common factor. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 of the Kea Books edition over the rationals for complete orbits and their multiplicities. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized finite transform in arXiv v5, Section 1, for the weights of v1. |
| [Finding](#finding) | [KMY25 author manuscript](../literature/KMY25/readme.md#author-version) | I checked the edition and locators for Theorem 2 on page 3 and Propositions 7.1 through 7.3 on page 10. |
| [Finding](#finding) | [KMY25 preprint](../literature/KMY25/readme.md#arxiv-version) | I checked the identity of the September 2024 v2 text used in the comparison. |
| [Finding](#finding) | [KMY25 graph note](../literature/KMY25/Yin_U001.md#defect) | I checked the obstruction to Lemma 10.1 and the scope of the positive support restriction in both editions. |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | I checked the independent evidence for the finite source estimates, retained vertices and all-radius variance in C345 v934. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I matched the reviewed body and coverage of the v1 division and weights. |
| [Finding](#finding) | [R2830](Yin_R_G2830_v1.md#finding) | I matched the reviewed body and coverage of the v2 product and derivative arguments. |
| [Finding](#finding) | [R2832](Yin_R_G2832_v1.md#finding) | I checked the reviewed v3 inputs and the scope of the block, variable radius and averaging arguments. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | I matched the C345 v933 body and bindings for the conditional mean and increments. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked independent coverage of C147 v304 (2) for the whole pole class. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked independent coverage of C933 v233 (1) with absolute constants across power degrees. |
