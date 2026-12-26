---
author: Yin
---

# Rational approximation of a quotient at a fixed degree fraction

## Finding

At 2026-12-26T12:58 UTC I found **no mathematical gap** in [C345 v961](../../claims/Yin_C_G0345_v961.md#statement), including (1) for complex inputs, the integral extension, (2) and the concluding assertion about infima.
The estimates are uniform for each fixed fraction and the arithmetic conclusion is qualitative.
They supply no bounded approximant for a general pair of small measure.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I reviewed all 309 lines of the working candidate, SHA-256 `091ECC03099C15E7632906BD4F53AC37DE50C982FAC5CA07B7F22993CD5CF442`, as a separate Codex agent with no role in proof development or repair.
I received the fixed input, scope, suggested tests, governing instructions and the main agent's startup checks.
I formed my initial findings from the mathematics of the candidate and the necessary dependency passages before checking the input decisions, source evidence and the earlier input findings bound below.
I used no development discussion, author defense or other assessment of v961.

### Normalizations and energy

For \(C(0)=1\), writing \(C=\prod_x(1-xX)\) gives \(m(C)=\sum_x\log^+|x|\), the sum of the depths of the interior roots.
The same formula follows from the leading coefficient expression since \(|\operatorname{lc}C|=\prod_x|x|\).
Logarithmic singularities of finite multiplicity are integrable.
Taking the maximum pointwise gives \(2h=M+\|L\|_1\) and \(2k=m(A)+m(B)+\|V\|_1\), even with common zeros in a pair, by working almost everywhere.

I checked (3) directly from the root evaluations of C917 v87.
Write \(p=\deg P,\ l=\deg Q\) here and retain \(p_r,q_r,F_r\) for the smoothed logarithms.
For \(u=x/\max(1,|x|)^2\) the Fourier coefficient of the reflected logarithm at frequency \(j>0\) is \(-(e^{-r}u)^j/(2j)\).
Thus the pairing of \(g\) with \(p_r\) is \((p\bar g-\Sigma_Pg)/2\), using both signs and evaluating at \(e^{-r}\bar u\).
For a base \(w\) of \(Q\) with reflection \(v\), the evaluation of this factor of \(P\) uses
\[
 |1-e^{-2r}u\bar v|
 \ge e^{-r}|1-u\bar v|
 \ge e^{-r}\frac{|x-w|}{\max(1,|x|)\max(1,|w|)}.
\]
The second inequality uses \(|1-u\bar v|\ge|u-v|\) on the same side and equality with the normalized distance on opposite sides.
The actual-degree resultant has modulus \(\prod_{x,w}|x-w|\) by evaluation at \(1/x\), also for repetitions and empty lists.
The \(l\,m(P)\) from reflected constants cancels the \(x\)-normalization, giving
\(\Sigma_Qp_r\ge\log|\operatorname{Res}(P,Q)|-p\,m(Q)-rpl\).

Expanding the pairing of \(p_r-F_r,q_r-F_r\) adds
\(\big(\Sigma_P(F_r-q_r)+\Sigma_Q F_r+p\,m(Q)\big)/2\)
to \(\mathcal D(F_r)-(p+l)\overline{F_r}/2\).
Use \(F_r\ge q_r,p_r\) and the preceding lower bound.
The pairing is nonpositive because \(p_r-F_r\) increases and \(q_r-F_r\) decreases with \(p_r-q_r\).
In the double integral the multiplier is exactly \(|j|\) by the squared norm of the geometric sum against probability measure.
Consequently
\[
 2\mathcal D(F_r)\le(p+l)\overline{F_r}-\log|\operatorname{Res}(P,Q)|+rpl.
\]
For each fixed coprime pair the limiting squared norm has positive minimum, so uniform convergence of the moduli gives uniform convergence of \(F_r\).
Passing first on finite frequency sets proves (3) without any uniform lower bound on that minimum as the pair varies.
Only the negative part of the resultant logarithm costs \(db\).
The multiplier in (4) contributes \(\int_0^\infty j^2e^{-2|j|y}\,dy=|j|/2\) for \(j\ne0\).
Integrating the absolute derivative over \(0<r<y(t)\) and using Cauchy–Schwarz gives (5) with no derivative of \(y\).

### The scale and the return to the boundary

The pointwise bound \(L_C\le m(C)+\deg(C)\log2\) justifies both early exits and gives \(\gamma(\mathbb T)\le4h\le4(1+2\log2)d<10d\) in the remaining case.
In C345 v956 (3), summation over annuli at a positive crossing yields a ball of radius \(2^j b_\rho\) and mass at least \(\rho(2^j b_\rho)^2/(16(j+1)^2)\).
Otherwise the annular upper bound is strictly below \(\rho\).
The disjoint selection covers discarded centers within three chosen radii, with discarded radii at most twice the chosen ones.
Its integrated cost at level \(j\) is \(O(2^{-j}(j+1)^2\sigma(\mathbb T)/\rho)\), summable also for atoms.
An empty crossing contributes zero.
Every positive cone in the supremum for \(s\) forces the crossing at threshold \(\tau d/3\) at its evaluation point by the squared triangle inequality in the proof.
Thus the Lipschitz majorant retains (7), with the floor costing at most one.
The real kernel estimate has an absolute constant before \(\tau\) is chosen, and \(\tau(1+S)\to0\), giving (8).

For (9) the integration variable must be the output angle.
On \(D(t,u)\le a/\sqrt\epsilon\), \(a=\epsilon s(u)\), the relative change of radius is at most \(\sqrt\epsilon\).
The bound on \(r\partial_r\log K_r\) is uniform even at zero angular difference since \(r\sinh r/(\cosh r-1)=r\coth(r/2)\).
Integrating it in \(\log r\) loses \(O(\sqrt\epsilon)\) relatively for \(\epsilon S\le1\) and \(\sqrt\epsilon\le1/2\).
The discarded fixed-radius mass is at most \(C\int_{a/\sqrt\epsilon}^\infty a x^{-2}\,dx=C\sqrt\epsilon\).
This gives a lower bound uniform in \(u\), including where \(s(u)=1/d\).

For \(D_C=F-L_C\), positivity and that lower bound control \(\int(D_C-U_{D_C})\) from above by \(C_S\sqrt\epsilon(\bar F-m(C))\).
All variable-radius integrals are finite for fixed data since \(y\ge\epsilon/d\).
Now \(U_{L_C}-L_C=U_F-F+D_C-U_{D_C}\), and (5) costs at most
\(C_\delta\sqrt{\epsilon(1+h+b)(1+h)}\).
For \(|z|\le1,\ r=e^{-y}\), the identity
\(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\)
bounds the negative part of that signed error by \(dy/2\) after summing reflected factors.
Twice its integral costs at most \(\epsilon d\int s\,d\omega\).
This proves the absolute estimate for each entry, hence (10) by subtraction and the triangle inequality.
The argument needs no uniform upper bound for the column mass or estimate of either individual positive logarithmic moment in terms of \(h\).

### Poles, continuation and absorption

For an interior root \(\alpha=e^{-\lambda+i\phi}\), the contribution to \(G_C\) is \(\log|(1-\bar\alpha z)/(z-\alpha)|\).
In C345 v956 (6) the only singular regime has \(s/2\le\lambda\le4s\) and \(D(t,\phi)<s\).
There \(s\lambda/(s^2+D^2)\ge1/4\), and the integral of the majorant \(\tfrac12\log(1+4C_S/(v-\lambda/s)^2)\) is uniformly bounded, including at the endpoints.
Elsewhere the squared denominator controls \(s^2+D^2\) for bounded depths, and the bounded logarithmic derivative at depths above \(4S+1\) gives \(O_S(s)\).
The estimates add over all multiplicities before any passage to a limit.
In fact \(\lambda_*(\mathbb T)=M+2k\).

For a nonzero difference, removing \(X^q\) changes no boundary modulus.
The Poisson upper bound also holds when further powers of \(X\) remain, since those contribute nonpositively inside.
Restoring the power gives \(-qy\), and subtracting the two denominator logarithms cancels \(U_{L_Q}+U_{L_B}\) and leaves \(+G_Q+G_B\).
The zero difference satisfies the bound directly.
Neither this computation nor the radial integral requires coprimality, real coefficients or degree bounds for \(A,B\).

If (12) fails, take \(T=j,\eta_0=1/j\) and write \(W=ds\) along the resulting sequence.
The integral on \([1,2]\) of the four nonnegative root terms plus \(U_{|V|}\) is \(O_S(sJ_{\lambda_*})=o(W)\).
Outside sets of vanishing length their sum is at most \(\delta W/8\).
As \(\log2\le\delta W/8\) eventually, (8) and (11) give \(\log|Z-R|\le-5\delta W/8\) and \(|\log|R||\le\delta W/8\) there.
Thus \(|Z/R-1|\le e^{-\delta W/2}\).
Using convergence of the normalized sum to zero in measure now gives \(U_L(t,sv)/W\to0\) in measure.
The finitely many singular radii per datum need no common exceptional set.

On compact subsets of \(\Re v>0\), both factors \(1-e^{-sv\pm ix}\) are bounded below in modulus by a constant times \(s\).
For \(|x|\ge2s\sup|v|\) they are also bounded below by a constant times \(|x|\) by angular distance modulo \(2\pi\).
The numerator is \(O(s)\), so the normalized holomorphic integrals are bounded by a constant times \(J_{|L|\omega}(t,s)/d\le\tau\).
The disk in the proof contains \([1,2]\) and \(\epsilon\) in its interior.
The Taylor subsequence therefore has continuous limit zero on the segment by convergence in measure and vanishes at \(\epsilon\) by analyticity.
This proves the asserted uniform quantifiers for fixed \(\epsilon,\theta,\delta\).

The crude bound costs \(O_{\delta,\epsilon}(T)\) on \(W<T\).
On \(J_{\lambda_*}>\eta_0d\) it costs \(O_{\delta,\epsilon}((M+2k)/\eta_0)\) by the crossing estimate for the actual measure, irrespective of how \(s\) was chosen.
The remainder costs \(\theta d\int s\,d\omega\).
The coefficient of \(h\) in (10) is at most \(1/2\) for sufficiently small \(\epsilon\), and the coefficient in the last cost is at most \(1/2\) by (7) for sufficiently small \(\theta\).
Moving these two terms to the left of the bound for \(2h-M\) leaves at least \(h-M\) there.
The dependence of \(T,\eta_0\) affects only the term bounded by a constant times \(1+M+k\).
This closes (1).

### A correlated pair with moving poles

I tested the simultaneous losses in these estimates on the following family.
Take \(n\to\infty,\ N=n^4,\ d=N+n,\ q=N,\ \delta=1/2,\ \xi=e^{2\pi i/N}\) and put
\[
 A_0=(1-X)^n,\quad B_0=(1-\xi X)^n,\qquad
 P=A_0(1+iX^N),\quad Q=B_0(1-iX^N).
\]
Here \(M=0\) and the four cross resultants give \(|1-\xi|^{n^2}2^{n+N}>1\) eventually, so \(b=0\).
For \(f(t)=\log|1-e^{it}|\), the squared \(L^2\) translation error at \(2\pi/N\) is \(O(1/N)\) by summing \(O(\min(1,j^2/N^2)/j^2)\) over positive frequencies.
Thus \(V_0=L_{A_0}-L_{B_0}\) has norm \(\|V_0\|_1=O(1/n)\).
The remaining difference \(g_N=L-V_0=\log|(1+iX^N)/(1-iX^N)|\) has period \(2\pi/N\) and fixed positive \(L^1\) norm.
Hence \(h\) stays bounded above and away from zero, while both individual positive logarithmic moments are at least \(n\int f^+\,d\omega-\|f\|_1\).

Write \(s_*\) for the candidate's Lipschitz scale with \(A_0,B_0\), and \(u=-2\pi/N\), a zero angle of \(Q\).
On the arc \(t-u\in[\pi/(4N),\pi/(2N)]\) the ratio \(|1-e^{it}|/|1-\xi e^{it}|\) is at least two for large \(n\).
Since \(s_*(u)\ge1/d\), throughout this arc \(D(t,u)=O(s_*(u))\).
Thus \(\tau d\ge J_\gamma(u,s_*(u))\gg n/(N s_*(u)^2)\) by (7) and the contribution of \(|V_0|\), giving \(d s_*(u)\gg_\tau\sqrt n\).
Conversely \(|g_N|\omega\) has mass \(O(r+1/N)\) on any ball of radius \(r\) by periodicity.
Summing on doubling annuli gives \(J_{|g_N|\omega}(t,s)\ll1/s\) for \(s\ge1/d\).
Here \(\gamma\le(|g_N|+2|V_0|)\omega\).
Thus every crossing above the floor satisfies \(\tau d\le C/s+C/(ns^2)\), so \(\sup s_*\ll_\tau n^{-5/2}\) even after taking the Lipschitz majorant.

Set \(a=3s_*(u)/2,\ T_0=(1-e^{a-iu}X)^{n^2}\) and take
\[
 A=A_0(T_0+\rho X^{d^2}),\qquad B=B_0 T_0
\]
with \(\rho\ne0\) sufficiently small for each \(n\).
The difference \(PB-QA\) is divisible by \(X^N\).
Almost everywhere on the circle, \(V-V_0=\log|1+\rho X^{d^2}/T_0|\).
The right side tends uniformly to zero as \(\rho\to0\) at fixed \(n\) since \(T_0\) has no circle zeros.
This makes \(k=m(B)+\int V^+\,d\omega=o(1)\) on choosing the error below \(1/n\), since \(m(B)=n^2a=O_\tau(n^{-1/2})\).
For fixed \(n\) the crossings with the floor \(1/d\) converge uniformly in the center as \(\rho\to0\).
Indeed along any converging sequence of centers every subsequential limit of the bounded floored radii satisfies \(J\le\tau d\) with equality above the floor, by uniform convergence of the integrals for radii at least \(1/d\).
Strict decrease gives uniqueness, and taking the supremum of cones cannot increase a uniform error.
We may therefore also enforce \(a/s(u)\in[5/4,7/4]\).

Now \(A/B\) has a genuine pole of order \(n^2\) at \(e^{-a+iu}\) inside the averaging interval on this ray, with numerator zeros arbitrarily close as \(\rho\to0\).
Indeed \(T_0+\rho X^{d^2}\) factors into \(n^2\) perturbations \(1-e^{a-iu}X-\zeta X^{d^2/n^2}\) with \(\zeta^{n^2}=-\rho\), each retaining a root near the simple limiting root at fixed \(n\).
The atom of \(\sigma_B\) at \(u\) alone gives
\[
 J_{\lambda_*}(u,s(u))/d\ \ge\ n^2a/(d s(u)^2)\ \gg_\tau\sqrt n .
\]
Thus even with \(ds\to\infty\) a pole can invalidate pointwise smallness of the root terms.
The exceptional-angle estimate charges precisely this concentration, and (9)–(10) remain applicable to the integrable boundary singularities.

### The integer conclusion

Constant terms one give primitive inputs.
Products of primitive factors remain primitive by reduction modulo each prime, so clearing rational factors and fixing signs gives integral \(D,P_0,Q_0\) with constant terms one.
The common factor is a unit modulo \(X^q\), and the residual resultant is a nonzero integer, including the convention one for two constants.
Adding back \(m(D)\) in \(h\) and \(2m(D)\) in \(M\) proves the integral extension at the original degree bound.

For \(K\ge0\), put \(\delta'=\min(\delta,1)\) and take \(H=2C_{\delta'}(2+K)\) with the integral constant.
Under the agreement in (2), \(k\le K\) and \(M\le1\), the integral extension of (1) gives \(\|\log|P/Q|\|_1=2h-M\le H\) for the original pair.
C147 v198 (1) takes exactly this uncentered norm on circle probability, allows unequal degrees and common factors, and uses the strict bound on the sum of the two measures.
Thus \(\eta=\min(1,\delta(H))\) and \(J=C(H)\) in that theorem's notation work.
Negative \(K\) is vacuous.
The integral exponents are then finitely supported, so only cyclotomic factors survive in the quotient.
With \(A=B=1\) this gives the initial coefficient assertion.
The infimum is finite by \(A=P,B=Q\), and choosing within one on a bounded subsequence would contradict cancellation.

I checked the following two distinct obligations in the arithmetic input.

* For infinite formal products the common analytic divisor in v198 gives bounded numerator and denominator with common value \(e^{-(M+\|L\|_1)/2}\) at zero, uniformly separated from zero.
  Each stabilized nonzero exponent therefore gives a fixed lower bound on the translated cross coefficient if its frequency is new.
  At each fixed prefix the regularized denominator ratios are bounded by two per factor and tend to one almost everywhere, justifying removal before varying the prefix even in a non-Archimedean order.
  Translation continuity forces finite generation.
  In the first-block estimate, \(\|D-1\|_2^2=e^{2M}-1\) for the product of reflected inner factors normalized at zero.
  The bounded sum of germ coefficients through a fixed rank on a fixed scale makes the convolution error \(o(1)\).
  The localized derivative multipliers have uniform \(L^1\) kernel bounds from second differences, and the telescoping cutoffs followed by Möbius inversion recover exactly the occupied ranks before the taper.
  The ordered inequality applies to the whole polynomial.
  This bounds the length of every fixed tail prefix in a bounded \(\lambda\)-window uniformly, giving (6) of v198 without any growing-rank limit.
  Each tail step costs at least one in \(\lambda\), so damped multiplication holds even with a kernel of \(\lambda\).
  Jensen on translated circles for the finite Fejér means and Fatou on their negative logarithms give the required uniform integral bound.
  The real measures from \(-2\log|W_t|\) recover the symmetric divisor coefficients, with the factor two canceling the real-part factor.
* C147 v197 also gives the uniform bound for **finite** products, needed to obtain \(J\).
  Its ordered limit uses the harmonic tail bound by Cauchy–Schwarz at each fixed coefficient.
  After finite generation the first estimate in v134 forces cofinality by bounding every prefix in a fixed multiple of its first frequency.
  In both arguments the resulting measure has integral rows after multiplication by the nonzero row index.
  The coset representation gives periodic line transforms up to finite exceptions.
  A nonzero atomic part on a line of transverse coordinate \(s\) forces mass at least \((p-1)\|\nu_s^{\rm at}\|/p^2\) on disjoint sets of roots of unity for large primes \(p\), by the divisor congruence and common domination in v197 (7).
  This excludes infinite noncentral rows.
  With finite rows, disintegration gives the required real signed fibers because the singular part of the projected variation cannot contribute to the polynomial densities.
  The determinant estimate uses the two triangular blocks of determinant product \(B(0)^{2N}\) and squared off-diagonal norms \(o(N)\).
  Integrality holds for the Laurent determinants before specialization.
  Their nonnegative mean logarithms and the integrable upper bound for the normalized logarithms force eventual vanishing by Fatou.
  A first recurrence failure would give a larger nonzero leading determinant by the indicated anti-diagonal elimination.
  Rationality of bounded degree then gives \(O(1/l)\) logarithmic coefficients and \(O(1/\sqrt l)\) after inversion in each positive row \(l\).
  Integrality and symmetry force finite support in all coordinates.
  This rules out the infinite tail and, separately, unbounded total absolute exponent among the finite products.

### Source evidence and limits

I found no unresolved source issue at these interfaces.
I used the local inspections for Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2) with the boundary-zero argument, avoiding the malformed electronic Theorem 1 display.
I accepted JKS24, arXiv:2303.10919v2, Theorem 1.1(i), pp. 3–4, for increasing distinct frequencies and arbitrary coefficients with weights \(1/(26(j+1))\) on one period at integer frequencies.
San20, published §12, (12.2) and Corollary 12.4, covers the discrete lattices and lines since summable integer coset weights have finite support.
Can63, Theorem 1, p. 365, identifies the scalar method only.
I checked the recorded statements and applicability without reopening the originals or independently auditing their proofs.

The mathematical texts through the last mathematical line with a terminating LF in C147 v197 and v198 match the digests in R1471 and R1472 respectively.
The corresponding texts of C917 v87 and C345 v956 differ in digest from the working inputs in R1628 and R2163/R2164 respectively.
I checked the current mathematical passages directly, using those findings for comparison only.
In particular the new signed transfer and the two-denominator argument were checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | All normalizations, degree and height quantifiers, (1), (2) and the initial agreement assertion. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v961.md#energy) | Pairing, reflection, resultant loss, both Fourier signs, smoothing and (3)–(5). |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0345_v961.md#radius) | Early exits, crossing integral, Lipschitz majorant, kernel constants and (6)–(8). |
| [Finding](#finding) | [Boundary transfer](../../claims/Yin_C_G0345_v961.md#transfer) | Uniform mass in the input angle, signed mean, control of the negative part and (9)–(10). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v961.md#comparison) | Both denominators, arbitrary normalized complex approximants, moving poles, (11)–(12) and continuation. |
| [Finding](#finding) | [Absorption](../../claims/Yin_C_G0345_v961.md#absorption) | Exceptional sets, integral costs, order of choices and removal of the unknown height. |
| [Finding](#finding) | [Integral pairs](../../claims/Yin_C_G0345_v961.md#integer) | Primitive cancellation, comparison threshold, signed exponents, larger fractions and infima. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2), multiplicities, integrable circle zeros and the interior mass formula. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Reflected bases and scalar normalization. |
| [Finding](#finding) | [C917 v87 weights](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Singleton lists with unit weights, actual degrees and constants. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Two-sided Fourier energy and (3) for complex pairs. |
| [Finding](#finding) | [C917 v87 pairing](../../claims/Yin_C_G0917_v87.md#smooth) | Real bilinear pairing convention only. |
| [Finding](#finding) | [C917 v87 root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | Equations (9)–(11), cross distances, mean terms and limiting energy. |
| [Finding](#finding) | [C345 v956 statement](../../claims/Yin_C_G0345_v956.md#statement) | Comparison setting and joint height convention only. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | Equation (3) for arbitrary finite positive measures, including atoms and zero. |
| [Finding](#finding) | [C345 v956 radial estimates](../../claims/Yin_C_G0345_v956.md#radial) | Equations (5)–(7), arbitrary polynomial upper bound, interior roots and one-sided error. |
| [Finding](#finding) | [C345 v956 scale](../../claims/Yin_C_G0345_v956.md#scale) | Absolute real kernel bound on the averaging interval. |
| [Finding](#finding) | [C345 v956 propagation](../../claims/Yin_C_G0345_v956.md#propagation) | Complex kernel bounds and Taylor extraction on a compact disk for the normalized signed integral. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Equation (1) for the original integral pair and the formal product reduction. |
| [Finding](#finding) | [C147 v198 pair](../../claims/Yin_C_G0147_v198.md#pair) | Analytic division, fixed exponents, ordered limit and regularized finite prefixes. |
| [Finding](#finding) | [C147 v198 block](../../claims/Yin_C_G0147_v198.md#block) | Reflected derivative, multipliers, correction, inversion and first occupied ranks. |
| [Finding](#finding) | [C147 v198 damping](../../claims/Yin_C_G0147_v198.md#damping) | Tail estimate, coefficient identities, Jensen bound and lattice measure. |
| [Finding](#finding) | [C147 v197 endpoint](../../claims/Yin_C_G0147_v197.md#endpoint) | Uniform absolute exponent bound for finite signed products. |
| [Finding](#finding) | [C147 v197 limit](../../claims/Yin_C_G0147_v197.md#limit) | Haar and density limits, divisor coefficients and bounded analytic denominator. |
| [Finding](#finding) | [C147 v197 lattice](../../claims/Yin_C_G0147_v197.md#lattice) | Translation contradiction, finite generation and cofinality. |
| [Finding](#finding) | [C147 v197 slices](../../claims/Yin_C_G0147_v197.md#slices) | Integer transforms, periodic atoms and disjoint mass over primes. |
| [Finding](#finding) | [C147 v197 determinants](../../claims/Yin_C_G0147_v197.md#hankel) | Real fibers, determinant decay, recurrence and finite support in every coordinate. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier normalization and divisor inversion in (2). |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#scales) | First bound of (1) only, by a truncated inverse and an ordered frequency count. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual reflected factors, germ derivative and circle logarithm series without a degree matching requirement. |
| [Finding](#finding) | [C917 v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Unit boundary factors and positive scalar of the outer polynomial. |
| [Finding](#finding) | [C917 v86 Poisson integral](../../claims/Yin_C_G0917_v86.md#outer) | Kernel convention and radial passage for a single circle zero. |
| [Finding](#finding) | [C926 v10](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar reflected distance and damping only. |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) | Removal of degree padding in the absolute resultant. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Maximum identity (1) only, checked directly also for complex coefficients. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and normalized Haar convention used by C917 v87. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), arbitrary coefficients, increasing ranks and normalized period in both block estimates. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12 coset representation on discrete groups in both row and line arguments. |
| [Finding](#finding) | [Can63](../literature/Can63/Yin_U001.md#cantor-rationality) | Attribution of the scalar determinant method only. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Selection of the weighted energy and evaluation argument. |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Selection of the radius, radial and propagation inputs. |
| [Finding](#finding) | [C147 v198 decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Selected small-measure comparison (1) and its support. |
| [Finding](#finding) | [C147 v197 decision](../../claims/Yin_C_G0147_v197.md#decision-bounded-signed-products) | Selected finite endpoint and lattice arguments. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Compared C917 v87 root evaluations, energy normalization and the actual-degree resultant. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Compared C345 v956 radial estimates, scale and compact kernel argument. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Compared C345 v956 concentration, crossing estimate and treatment of poles. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Compared C147 v198 (1), finite prefixes, damping, lattice interfaces and source checks. |
| [Finding](#finding) | [R1471](Yin_R_G1471_v1.md#finding) | Compared C147 v197 endpoint, noncentral slices, rationality and source checks. |
