---
author: Yin
---

# Independent review of typical prime exponents in C0917 v144

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [v144 (2)–(4)](../../claims/Yin_C_G0917_v144.md#statement) with the stated conditional integrality, real exterior bases and separate range for (4).**
I found no mathematical gap or unresolved proof input.
There is one minor citation correction at line 185, detailed below.
This finding makes no adoption decision.

I reached this finding at 2026-12-13T11:28 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I checked the entire working candidate, lines 1–262, 12,454 bytes, SHA-256 `CC07E4549F49F23B2B79250CBCDABB07508907044F0A05C3869F31B69B6E0E60`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed text separately from that base.
I worked outside proof development and repair, with the fixed text, instructions, rules and necessary inputs, without proposer discussion, defense or a prior verdict on v144.
I checked the argument and the premises in the mathematical texts, including both v143 covers, the v134 increment argument and the original Ked07 statement, before consulting the source unit and earlier findings.

### Parameters and crossing, lines 10–106

Fix the list and \(Y\) for the whole interval of primes at each stage.
The list may vary between stages, with multiplicity and no cardinality bound.
From (1), \(\log Y=L+\log G=L+o(L)\) and \(N\to\infty\).
For \(G\ge1\), \(H=N\) and \(M=2H+O(1)\).
For \(G<1\), \(H=L\) and \(\log M=\log(2L)+\log(1/G)+o(1)=o(H)\).
Thus in both cases \(H\to\infty\), \(H\le L\), \(\log M=o(H)\), \(Y>M\) eventually and
\[
 Q_0=\log(2M/H)\ge\log4,\qquad Q_0=o(H),\qquad V^2=H/Q_0\to\infty .
\]
This allows switching regimes and arbitrarily slow divergence of \(N\) in the first one.

The positive integration measure defining \(E\) has mass \(2\mu\) and support in \([-g,g]\).
One interval reaches \(g>0\), so pairing the signs gives strict increase for positive arguments and the function is unbounded.
At \(gs=L/5\) the upper bound \(2M_0e^{L/5}\) is below the target eventually.
At \(gs=7L/5\) the top interval contributes \((e^{2L/5}-e^{-12L/5})/(7L/5)\), above the target.
This gives the unique crossing and (5).

The starting point \(T/(gZ)\) lies in \([N/10,1.4N]\).
The band therefore ends by \(1.407N\) and has at least \(N/4000-1\) even integers, independently of the length of the last \(J\).
The factor \(1.005^2\) costs at most \(0.014035L\) in \(gnw-T\).
Integrating \(|E'|/E\le g\) gives (6).
Throughout the full intervening real band the mass weighted by \(e^{sv}\) below \(g/10\) is at most \(2M_0e^{0.142L}\).
Its fraction of \(E(s)\) tends to zero exponentially, even allowing the adverse sign of an odd derivative.
For \(1\le a\le3\), differentiation of the finite integrals therefore gives eventually
\[
 \tfrac12\,10^{-a}g^aE(s)\le E^{(a)}(s)\le g^aE(s).
\]
In particular the logarithmic derivative is at least \(g/20\).

### Power sums, signed interpolation and lifts, lines 38–59 and 108–130

Write \(t_l=\sum_i\beta_i^l\) and \(s_l=\sum_i(\beta_i^\flat)^l\), both real by conjugation.
Only the [v120 reflected convention](../../claims/Yin_C_G0917_v120.md#statement) is used.
Since \(p>M\), splitting divisors as \(d,pd\) with \(d\mid n\) gives
\[
 f_{pn}=\frac1{pn}\sum_{d\mid n}\mu_{\rm M}(d)(t_{pn/d}-t_{n/d}),
 \qquad
 y_{pn}=\frac1{pn}\sum_{d\mid n}\mu_{\rm M}(d)(s_{pn/d}-s_{n/d}).
\]
In particular \(x_l=(s_{pl}-s_l)/(pl)\) realizes \(Kx=y_{p\,\cdot}\) through \(M\).
The proof allows every real lift, with no bound or compatibility assumption on its integral errors.
Integrality of the ordinary Euler coefficients at the specified multiples is a hypothesis.
No integrality of arbitrary complex-list power sums, polynomial realization, bound on interior powers or density theorem of v120 is used.

The interior and unit contributions subtract to zero exactly.
At a positive integer \(l\) the exterior difference is \(lE_l(l)\).
The prime is odd, so \(pn/d\) and \(n/d\) give identical signs even for negative bases.
Dividing by \(pn\) gives the coefficients \(1/d\) and \(-1/(pd)\) before the Möbius factor, proving (8) with its subtraction.
The sign is fixed before varying the real variable \(w\).
At even \(n\) the leading term is \(E(nw)\).

For \(a=2,3\) the other differentiated terms together cost at most
\[
 (ng)^a E(nw/2)\sum_{d\ge2}d^{-1-a},
 \qquad E(nw/2)^2\le 2\mu E(nw).
\]
Here \(|E_j^{(a)}(t)|\le g^a E(t)\) for every sign index \(j\).
Using \(ng\asymp L/Y\), the bound on \(F_n(1)\) follows by summing \(1/d\) through \(M\).
Relative to \(n^a E^{(a)}(nw)\), the two errors in (9) are respectively
\[
 O_{M_0}(e^{-L/8}),\qquad
 O_{M_0}\!\left(\frac{1+\log M}{Y L^a e^{L/4}}\right).
\]
Both are uniform in the band and the full list.

### Spacing and cancellation on multiples, lines 135–179

One admissible bound for \(\sum_{d\mid n}1/d\) is \(10^5\).
For large \(N\) the band has at least \(N/5000\) even integers and the reciprocal divisor sums through \(M\) total less than \(2M\le6N\).
At least \(N/10000\) eligible indices remain.
Put \(S=\max(1,1/G)\).
Spacing \(240S\) deletes at most \(241S\) candidates per greedy choice, including the chosen one.
Since \(N/S=H\), \(D_0=240\) and \(\kappa=10^{-7}\) suffice eventually.

Indeed (7) and (9) give the derivative ratio in the text with constant at most \(8000\) for both orders, using relative errors at most \(1/2\) and \(n/m\le1\).
Integrate \(E'/E\) between \(nw\) and \(mw\) and use \(gw\ge G\).
The sum of the ratios is bounded by \(8000/(e^{12}-1)<1/2\).
Negating the phase conjugates the exponential sum.
With the last sign positive, domination at orders two and three makes \(P''\) positive and increasing, giving (10) with constants independent of the number of signs.

After \(v=q l\), the curvature is \(q^2P''(ql)\).
Its upper bound is \(\exp((-1.71+o(1))L)\) for \(q\le e^{L/100}\), and its range has ratio \(O(e^{0.02L})\).
Monotonicity gives \(O(1+L)\) disjoint dyadic pieces.
I checked the [v134 calculation, lines 200–217](../../claims/Yin_C_G0917_v134.md#cancellation) for these pieces.
On a piece of length \(U\) with curvature between \(\lambda\) and \(2\lambda\), successive increments differ by an integral of the curvature over a unit square, hence by a number in that same range.
There are \(O(1+U\lambda)\) relevant integers, each with \(O(\lambda^{-1/2})\) increments within \(\sqrt\lambda\).
On each remaining segment between integers, the reciprocal of \(\mathrm e(t)-1\) has supremum and variation \(O(\lambda^{-1/2})\) by integrating the inverse squared distance bound for its derivative.
Telescoping and summation by parts give \(O((1+U)\sqrt\lambda+\lambda^{-1/2})\) in total, including endpoints and singleton pieces.

Summing lengths for the first term and using the lower curvature bound for the second gives, with \(\mathrm e(t)=\exp(2\pi\mathrm i t)\),
\[
 \frac qY\left|\sum_{\substack{v\in J\cap\mathbb Z\\q\mid v}}\mathrm e(P(v))\right|
 \ll (1+Lq/Y)(qL/Y)e^{0.135L}+e^{-L/8}
 \ll e^{(-0.855+o(1))L}+e^{-L/8}.
\]
This proves (11) uniformly, also for short \(J\).
Only this local estimate is taken from v134.
Its individual theorem has \(j\le1/(gL^2)\) in v144 notation and a different cutoff.
Neither that theorem nor its prime rectangle or short-interval input is needed here.

### Sieve and the prime test, lines 184–233

The count of squarefree integers through \(t\) is at least \(\lfloor t\rfloor-t\sum_{j\ge2}j^{-2}\gg t\) for large \(t\).
Partial summation and \(\varphi(l)\le l\) give \(R\gg\log D\asymp\log Y\).
Only squarefree multiples contribute to \(\lambda_d\), so \(\lambda_1=1\) and \(|\lambda_d|\le d\).
In \(\sum_{l\mid d,\,d\le D}\lambda_d/d\) the coefficient of \(\mu_{\rm M}(m)/(R\varphi(m))\) for \(l\mid m\) is \(\sum_{l\mid d\mid m}\mu_{\rm M}(m/d)=\mathbf1_{m=l}\).
Expanding \((d,e)=\sum_{l\mid d,\,l\mid e}\varphi(l)\) in \(1/[d,e]=(d,e)/(de)\) now gives (12), including the factor \(1/R\).

The weight is a real square and is one at every prime in \(J\) since \(Y>D\).
Counting multiples of \([d,e]\) gives total mass \(|J|/R+O(D^4)\) with \(|J|\) the real length.
Indeed \(\sum_{d\le D}|\lambda_d|=O(D^2)\), and \(D^4\le e^{0.004L}=o(Y/\log Y)\).
For the nonconstant terms \([d,e]\le D^2\le e^{0.002L}\), well within (11).
Each cosine factor gives coefficients of moduli \(1,1/4,1/4\) for frequencies \(0,1,-1\).
Every nonzero choice has the curvature just checked.
Since \(k\le L/1000\), the nonconstant terms in (13) satisfy
\[
 \left|\sum_{v\in J\cap\mathbb Z} W(v)(U_b(v)-1)\right|
 \ll Y\exp\!\left[\left(-0.1+0.004+\frac{\log(3/2)}{1000}\right)L\right]
 \ll Ye^{-0.095L}=o(Y/\log Y).
\]
The bound is uniform in the center, which can be chosen separately for each \(J\).
Positivity of the product and of \(W\) passes the upper bound to primes.
This is cancellation on integer multiples and in the weighted expansion.
There is no inference that an individual unweighted signed exponential sum over primes has the saving in (11).

### The two covers and their applicability, lines 244–249

I checked [v143 (1)](../../claims/Yin_C_G0917_v143.md#statement) through line 138, SHA-256 `5CFE18434BAA85C903A3B42BD0717E79B72918F7A6D7D6CC3BA435B5A175BFBF`, including the following bounds.
Both \(B_a\) allow complex measures with only the specified positive frequencies fixed.
A polynomial density realizes any list, and twice a positive cost threshold gives a common scale without assuming attainment.
For the [grid](../../claims/Yin_C_G0917_v143.md#grid), the fixed smooth cutoff has \(O(M)\) absolute coefficient sum and \(O(1/M)\) absolute second-difference sum as in [v113](../../claims/Yin_C_G0917_v113.md#weights).
Multiplication by \((1-\mathrm e(t))^2\) gives the claimed decay.
At step \(1/(5M)\) the normalized absolute kernel sum is bounded by a constant times \(\sum_{j\ge0}(1+j^2/25)^{-1}\).
Grid orthogonality leaves only the prescribed frequency since possible differences have modulus at most \(3M\).
Splitting complex weights into signed real and imaginary parts and adding zero gives a convex hull of \(O(M)\) uniformly bounded real sine and cosine vectors.
For atoms of norm at most \(R_*\) and scale \(B\), independence bounds the mean square error of \(s\) samples by \(B^2R_*^2/s\).
Counting multiplicities gives at most \([e(1+O(M)/s)]^s\) centers.

For [row one](../../claims/Yin_C_G0917_v143.md#value) the full transform followed by restriction has atom norm \(O(\sqrt A)\) in \(d_I\) by the squared divisor average.
With \(Q=\log(2M/k)=o(k)\), \(s=\lfloor\delta k/Q\rfloor\) is eventually at least \(\delta k/(2Q)\).
Since \(M/k=e^Q/2\) and \(Q\ge\log2\), the log count is \(O(\delta\log(2/\delta)k)\), even for unbounded \(M/k\).
At threshold \(c_0\sqrt{k/Q}\) the error is \(O(c_0\sqrt{A/\delta})\).

For [row two](../../claims/Yin_C_G0917_v143.md#derivative), \(M\le Ak\) and \(s=\lfloor\delta k\rfloor\) make the first log count \(O_A(\delta\log(2/\delta)k)\).
At threshold \(c_1\sqrt k\) the full Euclidean error in \(v_l=(l/M)x_l\) is at most \(r\sqrt k\) with \(r=O_A(c_1/\sqrt\delta)\).
Undoing this weight gives exactly \(T_{nl}=(M/n)\mu_{\rm M}(n/l)\) on \(l\mid n\) and zero elsewhere.
Pairing with the singular-vector partial isometry bounds the singular value sum by the column norm sum, at most \(\eta^{-1}\sum_{l\le M}\sqrt{M/l}\le2M/\eta\).
In normalized coordinates the error ellipsoid has axes \(rs_i\).
The discarded axes together cost at most \(\epsilon/2\) by the unit ball constraint on relative coordinates.
On the remaining axes packing balls of radius \(\epsilon/4\) inside the \(3/2\) dilate yields an \(\epsilon/2\)-net with log count at most
\(\sum_{rs_i>\epsilon/2}\log(6rs_i/\epsilon)\le12rM/(\eta\epsilon)\), also valid for an empty sum.
Choose \(\delta\) first, then the thresholds small enough for radius \(\epsilon\) and log count at most \(\epsilon k\) per row, splitting that budget in half for row two.

Here \(n\ge N/10>M/40\) eventually and row one permits \(A=10^{10}\) by the selection above.
Since \(k\ge\kappa H/2\) eventually,
\[
 Q_0\le Q=Q_0+\log(H/k)\le Q_0+\log(2/\kappa),\qquad
 Q=o(k),\qquad \sqrt{k/Q}\asymp_\kappa V .
\]
For \(G\ge b>0\), \(M/k\le(6/\kappa)\max(1,1/b)\), giving row two and \(\sqrt k\asymp_{b,\kappa}\sqrt M\).
In terms of the two admissible cover constants above we may take
\[
 c=c_0\sqrt{\frac{\kappa}{2(1+\log(2/\kappa)/\log4)}},
 \qquad
 c_b=c_1\sqrt{\frac{\kappa\min(1,b)}{6}}.
\]
Here \(c_0\) is independent of \(b\) and \(c_1\) uses the displayed bound on \(M/k\) for the fixed \(b\).
The centers for each band cover all eligible lists at the same cutoff, independently of \(p\).

### Simultaneity and limits, lines 238–262

For any failure with the stipulated integrality,
\[
 P_n(p)+(Kx)_n=f_{pn}+((Kx)_n-y_{pn})\in\mathbb Z .
\]
For a net center \((b_n)_{n\in I}\) approximating \((Kx)|_I\), the coordinate error bounds the distance of \(P_n(p)+b_n\) to the integers.
The mean squared distance over \(I\) is at most \(\epsilon^2\).
The loss from \(3/2\) in each factor is \(\sin^2(\pi t)\le\pi^2\|t\|^2\), and the logarithm has derivative at most two on the factor range.
With \(\epsilon=1/100\), \(\log(3/2)-2\pi^2\epsilon^2>1/3\).
Thus (13) counts at most \(O(e^{-k/3}Y/\log Y)\) primes per center.
The two nets and boundedly many intervals give
\[
 O\!\left(e^{-(1/3-1/100)k}Y/\log Y\right)
   =O\!\left(e^{-\kappa H/4}Y/\log Y\right)
\]
by \(k\ge\kappa H-1\).
No power of \(L\) or \(\log Y\) must be absorbed by \(e^{c'H}\).
The eventual thresholds may depend on the convergence in (1).
The exceptional set is obtained by testing the fixed centers against \(P_n\), hence can be chosen from the exterior data and parameters alone, simultaneously for both conclusions when applicable and for all lifts.

The result gives no assertion at a prescribed prime beyond the individual range and no uniform (4) as \(G\to0\).
Reality of the exterior bases matters even for even indices.
For example, the list \(e^g\{1,-1,\mathrm i,-\mathrm i\}\) gives vanishing ordinary and reflected power sums whenever \(4\nmid l\), hence zero displacement at \(pn\) for \(n\equiv2\bmod4\) and odd \(p\), despite positive \(E\).
This illustrates the lost leading sign outside the hypotheses.
No downstream application or completion of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract) was reviewed.

### Dependency checks and source completeness

I compared the checks above with [R1736](Yin_R_G1736_v1.md#finding) and [R1730](Yin_R_G1730_v1.md#finding).
The first 7,578 bytes of v143 still match the reviewed digest after addition of its [decision](../../claims/Yin_C_G0917_v143.md#decision-two-moment-covers).
The v134 text through line 269 matches the digest in R1730.
The specific kernel and reflection calculations agree with [R1702](Yin_R_G1702_v1.md#finding) and [R1709](Yin_R_G1709_v1.md#finding).
I checked the current passages directly, without transferring whole-proof verdicts to changed files.
There is no circular dependence on the prime test.

I verified [Tro21, corrected March 2023, Proposition 9.15 and proof, pp. 76–77](https://tropp.caltech.edu/notes/Tro21-Probability-High-LN-corr.pdf#page=86) as attribution for empirical approximation in the finite real span after rescaling.
The variance bound and the unordered count needed here are proved in v143.
For the second derivative attribution via [v18](../../claims/Yin_C_G0917_v18.md#curvature), I used the source checks in [R1501](Yin_R_G1501_v1.md#finding) and [R1502](Yin_R_G1502_v1.md#finding) for [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8).
The phases on the pieces are real and smooth with curvature ratio at most two.
The local proof covers any number of increment crossings.

**Citation correction, v144 line 185.**
I checked [For23, Spring 2023, §4, pp. 43–45](https://ford126.web.illinois.edu/sieve2023.pdf#page=43).
The square and the optimizing coefficients are in §4, especially (4.1)–(4.4), before Theorem 4.1 on p. 45.
Section 4.1 begins the subsequent Brun–Titchmarsh application.
The precise locator for the weights should read “§4, (4.1)–(4.4) and Theorem 4.1, pp. 43–45”.
With Ford's density \(g(p)=1/p\), \(z=D\) and level \(D^2\), his \(h(l)=1/\varphi(l)\) on squarefree \(l\le D\) and \(J=R\).
For \(d\mid l\) there, \(\mu_{\rm M}(l/d)\mu_{\rm M}(l)=\mu_{\rm M}(d)\), matching (4.4).
The existing page range and theorem identify the source, and the proof of (12)–(13) is local.
The locator correction affects attribution only.

I accept the [Ked07 Theorem 4 statement](../literature/Ked07/Yin_U001.md#siegel-walfisz) for the comparison at line 67.
I checked the definitions and theorem in the [Spring 2007 original, p. 3](../../literature/pdf/Ked07.pdf#page=3), without auditing its proof.
Modulus one, residue one and \(A=2\) give the count on \([Y,2Y]\) as
\(\int_Y^{2Y}dt/\log t+O(Y/\log^2Y)+O(1)\sim Y/\log Y\), including either endpoint convention.
No effective threshold or short-interval prime asymptotic enters (2).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v144 statement](../../claims/Yin_C_G0917_v144.md#statement) | Entire claim, (1)–(4), list and prime quantifiers, all lifts, common exceptional set, constants, prime count and limits. |
| [Finding](#finding) | [v144 data](../../claims/Yin_C_G0917_v144.md#data) | Multiplicities, scales, both growth regimes, reflection, power sums, integrality, transform and interpolation hypotheses. |
| [Finding](#finding) | [v144 scale](../../claims/Yin_C_G0917_v144.md#scale) | (5)–(9), crossing, intervals, signs including negative bases, exact divisor split, derivative bounds and errors. |
| [Finding](#finding) | [v144 separation](../../claims/Yin_C_G0917_v144.md#separation) | Selection, spacing, simultaneous domination, (10)–(11), dyadic curvature, all moduli and endpoint costs. |
| [Finding](#finding) | [v144 sieve](../../claims/Yin_C_G0917_v144.md#sieve) | (12)–(13), squarefree sum, inversion, mass, oscillatory error, positivity, center uniformity and Ford locator correction. |
| [Finding](#finding) | [v144 lifts](../../claims/Yin_C_G0917_v144.md#lifts) | Both entropy thresholds, arithmetic transfer, logarithmic test, count (2), slow lengths, exterior dependence and final limitations. |
| [Finding](#finding) | [v143 covers](../../claims/Yin_C_G0917_v143.md#statement) | Both rows of (1) with separate hypotheses at the fixed observed set for each interval. |
| [Finding](#finding) | [v143 definitions](../../claims/Yin_C_G0917_v143.md#costs) | Real lists, complex measures, free frequencies, final cutoff, Möbius normalization and normalized distance. |
| [Finding](#finding) | [v143 grid](../../claims/Yin_C_G0917_v143.md#grid) | Discrete kernel, real convex hull, common scaling, sampling and multiset count. |
| [Finding](#finding) | [v143 first cover](../../claims/Yin_C_G0917_v143.md#value) | Squared divisor bound, floor, radius and count uniformly for unbounded aspect ratio. |
| [Finding](#finding) | [v143 second cover](../../claims/Yin_C_G0917_v143.md#derivative) | Weighted columns, Euclidean normalization, singular values, packing, cardinality and density restriction. |
| [Finding](#finding) | [v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | Second derivative estimate on one interval, lines 200–217, including multiple increment crossings. |
| [Finding](#finding) | [v134 statement](../../claims/Yin_C_G0917_v134.md#statement) | Comparison of individual exponent range and cutoff only. |
| [Finding](#finding) | [v120 reflection](../../claims/Yin_C_G0917_v120.md#statement) | Reflected power sums and Euler coefficient convention only. |
| [Finding](#finding) | [v113 kernel](../../claims/Yin_C_G0917_v113.md#weights) | Second-difference bound for the fixed smooth cutoff in v143 and normalization of the final first weight. |
| [Finding](#finding) | [v18 curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Earlier increment argument and GK91 attribution only. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4, p. 3, modulus one at statement scope and the dyadic prime count only. |
