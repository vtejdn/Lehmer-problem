---
author: Yin
---

# Independent whole-proof review of reciprocal sampling and interpolation in G0910 v14

<a id="finding"></a>
## Finding on the real polynomial construction

At 2026-12-13T09:41 UTC I completed this review for Yin as a separate Codex reviewer with no role in developing the proof.
I received the fixed mathematical input and review scope without proposer discussion or defenses.
I checked the [candidate](../../claims/Yin_C_G0910_v14.md#statement) from (1) through (13), SHA-256 `E91AC1878CDA9B20CA223EF5489722494FDEB8F88CC880E229B274DC4ADB3918`.
I examined the underlying arguments and source units and formed my findings before consulting the earlier reviews of the premises.

**The whole proof supports (2)–(5) and both separation assertions as stated.**
I found no mathematical gap or unresolved premise for this conclusion.
For each fixed set of data, one choice for each sufficiently large even degree satisfies the simultaneous estimates and the limits for every fixed pair of powers.
The first inequality of (3) covers every conductor, while the second and the separations have the specified finite range.
This finding is available for a separate assessment of the fixed proof.
It makes no adoption and gives no conclusion about arithmetic perturbations, larger paired tests or completion of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Inputs and normalization

In (1) the resultant uses monicity, and the two orders of each distinct pair of indices give exactly the squared differences in the absolute discriminant.
A zero factor would give an extended logarithm of \(-\infty\).
The construction excludes every such zero in the asserted lower bounds.
The rotations are summed with no division by \(\varphi(n)\).
For example, for \(P=z-1\) and \(a=b=1\) the order-five distances at turns \(1/5\) and \(2/5\) differ.
The distinct traces \(\gamma_j\) form a Galois-stable set of algebraic integers, so the coefficients of \(V\) are rational algebraic integers.
In particular the traces \(2\) and, when present, \(-2\) each occur only once.
The [earlier trace window](../../claims/Yin_C_G0910_v10.md#window) is motivation only.

I checked [v13](../../claims/Yin_C_G0910_v13.md#statement), SHA-256 `90A368D21B5C744AA36A9D3990A52EA3B88B6E64CABE3B0EF4C1631BD5316CE9`, including its construction and (14), then compared [R1662](Yin_R_G1662_v1.md#finding).
Its independent bindings cover this same density argument.
No assessment of another version is needed to infer the estimates.
In particular, \(D=d-2-2l\) is even, tends to infinity and satisfies \(D/d\to1\).
The prescribed \(q_k\) are fixed arbitrary real data allowed there.
The following checks matter for using all estimates on the same density.

* The radial identity \(|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2\) permits integration up to \(\rho=1\) by logarithmic domination.
  Evenness gives the real moment \(\beta_j/D\) at either frequency \(\pm j\), so v13 (5) has a single \(D^{-1}\) in the quadratic form and the negative sign in both transforms.
  The harmonic sum through \(O(D/\log D)\) gives \(O(D^{-1/4}\log D)\) in (14) for the normalized integral, uniformly in frequency, shift and radius.
* In v13 (7) the divisor coefficient is \(\sum_{v\mid u}\mu_{\rm ar}(v)=\mathbf1_{u=1}\).
  The absolute row remainder relative to the positive diagonal is \(O(C_0H^3K^{-1/4}\log^2(2+K))\), hence the factorization is legitimate.
  In (8) the condition is \(r/\gcd(r,g)=n\) for \(g=\gcd(a,b)\), with witness \(ng\) when \(mn\le H\).
  The diagonal constant survives only for \(a=b,n=1\) under full divisibility.
  Failure of divisibility forces \(mn>K\), giving relative error \(O((K^{1/4}+C_0H)(mn)^{-9/10})\).
  This leaves the stated slack in (3), and \(a,2a\mid W\) for \(a\le J_0\) gives both inequalities in (4).
* The linear inversion gives \(v\sum_j u_{vj}=F_0(v)\).
  The exponent \(7/10>2/3\) permits \(C_1\) before \(K\), and (10) holds eventually since \(3/4+1/20<19/20\).
  Equal representation of unit classes gives the individual protected values, including order one.
  Coprimality leaves the primitive sum unchanged for \(n\mid W\).
  For one or several intersecting dilations the respective normalized losses are bounded by \(2\sum|u_j|/J_1\) or \(2\sum|u_j|/(P_*-1)\), since in the latter case each frequency misses a large prime.
* The supply \(R/\log R\) dominates the fixed multiple of \(\sqrt D\) needed even after losing at most \(L_0\) primes.
  The paired coefficients cancel after division by their primes, including at the protected angles, and their quadratic weights add to one per pair before the \(1/T_*\) factor.
  For \(a,b<R\) the common large prime must divide \(k\), excluding mixed terms with the fixed support and giving v13 (13).
  A power at least \(R\) can hit just one prime label and at most \(|\mathcal I|\) frequencies.
  Thus the large-range relative errors are \(O(D^{3/4}R^{-9/10})\) and \(O(D^{1/2}R^{-9/10})\), both vanishing, with \(D^{1/2}=O(R^{2/3})\) on the high diagonal.
  For the two sign sums the squared coefficient bounds \(CDR,CD/R\) give tail exponents at least \(\log D/(512C\kappa)\) and \((C')^2\kappa\log D/(2C)\).
  Choosing \(\kappa\) small and then \(C'\) large covers the common \(D^5\) mesh with derivative error \(O(D^{-2})\).
  The factor \(2/D\) in \(w\) gives the claimed bounds and exact prefix.

### The chart, sampling and single logarithms

The recurrence gives \(C_k(2\cos\theta)=2\cos(k\theta)\) and makes \(C_k(Y)\) monic integral of degree \(k\) for \(k\ge1\).
Multiplying a row relation on any \(h+r\) columns of \(D\Psi\) by \(V\) gives a polynomial of degree at most \(h+r-1\) vanishing at all those distinct nodes.
At each pole the surviving coefficient is multiplied by \(V'(\gamma_j)\ne0\).
The remaining derivatives have degrees \(0,\ldots,h-1\), so the relation is zero.
All maps \(A_{ij}=(\Psi,y_i,y_j)\) with \(i\ne j\) are therefore locally invertible.
On the common neighborhood let \(A=A_{l-1,l}\).
The derivative of \(A_{ij}\circ A^{-1}\) is block triangular with identity on the target, so the absolute two-dimensional determinant on the fibre is \(|\det DA_{ij}/\det DA|\).
It has a uniform positive lower bound on the compact product in chart coordinates.
Injectivity and change of variables bound the projected density by the reciprocal of this lower bound times the reciprocal rectangle area.
Marginalizing over \((-2,2)\) and multiplying by \(|dy/dt|\le4\pi\) for each angle preserve uniform bounds.

The \(D\) signed cells each have \(w\)-mass \(1/D\) and length between \(2/(3D)\) and \(2/D\).
Summing their oscillations proves (6) for any placements.
The independent variables are the \(D/2\) positive representatives.
Evenness and the cell densities give expected counting measure \(Dw(t)\,dt\), hence mean \(\beta_k=q_k\) for the sample power sum through \(h\).
Each paired trace varies by \(O(k/D)\), so the sum has variance \(O(k^2/D)\).
For fixed \(h\) the probability of missing a fixed positive tolerance in any of these coordinates tends to zero.

For either sign the phase density modulo one is bounded by \((3D/2)(1+2k/D)/k\).
This is bounded absolutely for \(k\ge D/20\), when there are \(O(k)\) cells.
For smaller \(k\) there are \(O(k)\) cells within \(4/D\) of a singularity.
Every point of such a cell is within \(6/D\) of that singularity, so subtracting \(\log(k/D)\) leaves the logarithm of a bounded rescaled distance with bounded density, up to \(O(1)\).
This has bounded absolute moments through order 16.
Each remaining shell of minimum distances in \([j'/D,(j'+1)/D)\) has \(O(k)\) cells by the lower length bound and oscillation \(O(1/j')\) per cell.
Summing powers of order at least two, centering and adding the two signs give the first bound of (7).
Only partitions with every multiplicity at least two survive in the sixteenth moment, giving at most eight factors \(O(k)\).
The threshold in (8) thus costs \(O(C_2^{-16}k^{-2})\).
The finite protected list uses the shifted bound at \(k=1\), independently of \(U\).
The countable union of the single collision events has probability zero.
Möbius inversion costs at most \(C_2 n^{5/8}\tau(n)\) simultaneously for every \(n\).

### Paired logarithms and the diagonal

For each retained random phase a nonzero integer slope on a sample variable gives density \(O(D)\), conditioning on the other index when distinct.
Zero slope means equal signs and powers on one index, omitted at \(n=1\) and otherwise at chord distance at least \(4/n\).
There are \(O(d^{400})\) choices including individual twists and \(O(d^{402})\) distances including the single tests.
Since \(|1-e(t)|\ge4\|t\|_{\mathbb R/\mathbb Z}\), the clipping failure probability is \(O(d^{-597})\).

For a moving row the preimage under multiplication by \(b\) has length \(2v\) and \(O(b)\) components, giving \(O(Dv+b)\) entries.
When \(m<D/40\), the motion is at most \(2m/D\), so the \(8m/D\) neighborhood costs \(O(m\log d)\) and each doubling shell costs \(O((Dv+b)m/(Dv))=O(m)\).
The columns obey the same bound, and at most four retained entries have both indices moving, at total cost \(O(\log d)\).
For larger \(m\), \(O(D\log d)\) suffices.
With conditional range length \(c=Cm\log d\), the centered exponential moment per reveal is at most \(\exp(t^2c^2/8)\).
For \(x=d^{3/4}m\log d\) the two tails cost at most \(2\exp(-4x^2/(Dc^2))\), still summable over these tests as \(d\) grows.
Clipping increases the expectation, so removing it on the good event gives the lower direction (9) with relative error \(O(d^{-1/4}\log d)\) on scale \(dm\).

Independent copies give \(D^2\) times the integral per twist, hence \(DG_w\) after primitive summation.
Only the four sign choices per common index change.
For nonzero slope the mixture over indices has density \(2w\) on the positive half, bounded by three even after integer dilation modulo one.
The copy phase conditional on the original has density \(O(D)\), so its expected absolute logarithm is \(O(\log d)\) by the exponential tail of the logarithmic singularity.
For \(m\le d^{1/4}\), the window \(\eta=\sqrt{m/D}\) costs \(O(\eta\log d)\) in averaged absolute expectation for each term, using that conditional bound for the copy.
Outside the window the shift \(2m/D\) is eventually below \(\eta/2\) and costs \(O(m/(D\eta))\).
Both errors tend uniformly to zero.
For larger \(m\), \(O(\log d)=o(m)\) suffices.

There are exactly \(D\) equal-sign zero slopes when \(a=b\).
For \(n>1\) their actual primitive sum per occurrence is \(\log\Phi_n(1)\ge0\), since the value is a positive integer by conjugate pairing and the order-two factor.
When \(m,n\le d^{1/4}\), the initial distance in turns is at least \(1/n\), so the change per twist is \(O(nm/D)\).
Otherwise Möbius inversion on the copy, with each nonzero slope \(va\), costs \(O(\tau(n)\log d)\) per occurrence for the whole primitive sum.
Relative to \(m\varphi(n)\) this is \(O(\log d/(mn^{9/10}))=o(1)\) in that range.
For \(n=1\) the omitted copies have logarithms at most \(\min(\log 2,\log(4\pi a/D))\).
Removing them gives the positive logarithm in (10) for \(a\le d^{1/4}\) and loses at most \(D\log2=o(da)\) otherwise.
The opposite signs still have slope of magnitude \(2a\).
These counts give precisely \(D/d\) in both main terms of (10).

### Interpolation and the common choice

Each inverse pair contributes \(z(z+z^{-1}-y)\).
Thus \(F_*\) is monic of degree \(g\), and evaluating at \(\gamma_j\) costs no phase in absolute value since \(|\zeta_j^g|=1\).
The sampled contribution is the protected sum of \(f(x-u_j)\).
Write \(M\) for the minimum over \(j\) of the fixed positive products
\[
 |\gamma_j-e^s-e^{-s}|\prod_i|\gamma_j-y_i^*|.
\]
Then \(|F_*(\gamma_j)|\ge M e^{U-C_3}\), also at the endpoints.
Rounding the inverse Vandermonde coordinates to the required residue classes costs at most
\[
 A_0'=(r_0/2)\max_j\sum_{k=0}^{r-1}|\gamma_j|^k
\]
in each value.
Once \(A_0'e^{C_3-U}/M<1/2\), signs agree and each logarithm changes by at most \(2A_0'e^{C_3-U}/M\).
Both this and the prefix tolerance can be made smaller than the target radius divided by \(2\sqrt{h+r}\).
The prefix corrections are exactly \(q_k-\sum_{x\in\mathcal B}e(kx)\).
Keeping the signs of all reserved factors converts the solved log equations to equalities \(F_0(\gamma_j)=U_0(\gamma_j)\).
The nodes are distinct, giving real divisibility by \(V\) and precisely the coefficient condition on \(U_0\) in (2).

Conditional on the sample, a nonzero integer coefficient \(j\) in a one- or two-angle expression contributes at most \(1+|j|/2\) inverse branches with Jacobian \(1/|j|\).
For two angles one integrates the joint density over the second coordinate.
No independence of reserved coordinates is required.
The additional finite tests therefore cost \(o(1)\), with the same deterministic zero slopes as before.
The all-\(k\) failures for the \(l\) reserved angles cost \(O(lc_4\sum k^{-2})<1/10\) for small fixed \(c_4\).
The two sample failures below \(1/10\) each and the vanishing errors still leave positive probability, first for the sample and then conditionally for the chart.
The single tests exclude \(1,-1\), the paired test at \(a=b=n=1\) ensures distinct neutral roots, and \(s>0\) separates the two positive roots from each other and the circle.
The monic reciprocal polynomial is real and has the claimed degree and traces.

### Lower bounds after restoring every root

Each reserved pair costs at most \(O(\tau(n)\log(2n))\) by its bound for every multiple.
The positive roots together contribute
\[
 s\sum_{v\mid n}v\mu_{\rm ar}(n/v)
 +2\sum_{v\mid n}\mu_{\rm ar}(n/v)\log(1-e^{-vs})
 =s\varphi(n)+O_s(\tau(n)).
\]
The two copies of the last logarithm include the interior root.
Since \(5/8+1/48=31/48<2/3\), the supremum of the total error allowance in v14 divided by \(n^{2/3}\) is finite.
The chart, \(C_2,C_3,c_4\) and the resulting \(C_5\) can all be fixed before \(U\).
A single \(U\) covers that supremum and the interpolation accuracy before selecting \(w\).
With v13 (2) this gives \(R_n\ge2B+(15s/16)\varphi(n)\), stronger than required even at \(n=1\).

Clipping at \(-E\log d\) costs \(O(d^{-E})\) in unweighted integral by integrating the tail, and gives variation \(O(E\log d)\).
Integer dilation preserves the integral and multiplies variation by at most its frequency.
Thus (6) and v13 (14) give (11), including the factor \(D\) on the normalized integral.
Separation permits the actual logarithms for both orders of sampled and reserved comparisons.
The retained terms with both roots reserved cost \(O(\log d)\) in total per twist since there are at most \(4l^2\) of them.

For a sampled angle \(x\), summing over the positive roots in the first position gives exactly
\[
 as+2\log|1-e^{-as}e(bx+u)|.
\]
Putting them in the second position gives \(bs+2\log|1-e^{-bs}e(ax-u)|\).
The doubled remainders have variation \(O_s(b)\) and \(O_s(a)\), respectively.
Their sums are \(O_s(m+D^{3/4}\log D)=o(dm)\) per twist, uniformly in the shift.
Thus each order contributes just one radial term per sampled point.
For unequal radii involving the remaining positive-root comparisons the log distance is at least \(-ms+\log(1-e^{-s})\).
Equal positive radii require the same root and exponent.
They are omitted at \(n=1\), and otherwise give \(\pm as\varphi(n)+\log\Phi_n(1)\) each, with cancellation of the two radial terms.
There are only \(O_l(1)\) of these remaining comparisons per twist, so their possible loss after normalization is \(O_{s,l}(m\varphi(n)/d)\).

Consequently (12) off \(a=b,n=1\) is at least
\[
 \frac Dd\left(2(B+\log(2mn))+\frac{7s}{8}m\varphi(n)\right)-o(m\varphi(n)).
\]
For \(D/d\ge7/8\) both coefficients leave fixed slack over (3).
On the exceptional diagonal \(2as-C(1+a^{2/3})\) suffices for all \(a\) beyond a fixed threshold since \(\log(2a)=o(a)\) and \(s>0\).
The extra logarithm is nonnegative whenever included for large \(d\), and tends uniformly to infinity on the remaining finite set.
This proves both margins for the same choice.

### Precision on the circle and in the moments

For each fixed \(E\ge1000\), (6) gives error \(O_E(\log d+Dd^{-E})\) from \(P_w\) for the clipped sampled logarithm.
This bounds the true log from above everywhere and agrees with it under the distance hypothesis of (4).
The \(2l\) reserved terms are bounded above and each is then at least \(-E\log d\).
The positive roots stay fixed distances from the circle.
Exponentiating proves (4) without changing the sample.

The difference between sampled counting measure and \(Dw(t)\,dt\) has total mass zero and cumulative mass bounded by one away from cell boundaries, since a complete cell contributes zero.
Integration by parts gives the difference at frequency \(k\) as \(-2\pi i k\) times the integral of the cumulative mass against \(e(kt)\).
Orthogonal projection onto finite exponential sets bounds the sum of squared coefficients by the squared \(L^2\) norm, and increasing those sets gives the claimed \(4\pi^2\) bound.
Reflection leaves the neutral roots fixed and sends both positive roots to \(e^{-s}\).
The bounded number of added terms therefore preserves (13).
For \(\delta_j=b_j(P_0)-\beta_j\) and the stated \(J\),
\[
 \frac1d\sum_{k\le J}\frac{|\delta_{ak}|^2}{k}
 \le \frac{a^2J}{d}\sum_{j\ge1}\frac{|\delta_j|^2}{j^2}=o(1)
\]
for each fixed \(a\).
Eventually \(\deg w<J\), so the density sum through \(J\) is the entire sum in v13 (4) multiplied by \(D/d\) after normalization.
Its diagonal norms are bounded for fixed powers.
Cauchy–Schwarz removes both mixed errors and the error product, proving (5) with the same \(T\) and both required inequalities through \(J_0\).
This deterministic argument works for every fixed pair along one sequence and asserts no uniform convergence for moving powers.

### Source findings and limits

I verified the cited [Taylor, Theorem 1, p. 1](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/invfn.pdf#page=1) for the \(C^1\) square maps on the open set avoiding the poles.
For the change of variables invoked without a locator in v14, I checked [Hunter, Math 218A, Fall 2009, Chapter 1, §1.11, Theorem 1.38, p. 16](https://www.math.ucdavis.edu/~hunter/m218a_09/ch1.pdf#page=16).
Apply it to the inverse transition on an open neighborhood of the projected rectangle with the appropriate measurable indicators.
I accept both results at statement scope.

I checked [Zhao, MIT 18.226, Fall 2022, §9.1, Theorem 9.1.1, p. 129](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=1) as attribution for the bounded differences argument.
Division by \(c\) gives the unit change bound with \(D/2\) independent inputs.
I checked [Hoeffding, p. 22, (4.12)–(4.16)](../../literature/pdf/Hoe63.pdf#page=11) and [Theorem 2, p. 16](../../literature/pdf/Hoe63.pdf#page=5).
Endpoint interpolation has log second derivative at most \(1/4\) in the parameter scaled by the interval length, giving \(1/8\) in the conditional bound, with zero-width increments trivial.
Iteration uses conditional expectation and does not presume independent martingale increments.
The independent sign use in v13 has widths twice the absolute coefficients.

For v13 I verified the circle coefficient and primitive character sum by radial expansion and divisor inversion, and \(\tau(n)/\varphi(n)\le\tau(n)^2/n\) by prime factors.
These agree with [R1143](Yin_R_G1143_v1.md#finding), [R1237](Yin_R_G1237_v1.md#finding) and [R1257](Yin_R_G1257_v1.md#finding) at the cited interfaces.
I checked [Kedlaya, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at modulus one, \(A=3,\epsilon=1\).
Partial summation gives \(\sum_{p\le x}1/p=\log\log x+O(1)\), yielding the product bound for \(p\mid W\) by summing \(2/p+O(p^{-2})\) through \(K\).
The central binomial coefficient has prime-power contributions at most \(2N\) and contains the product of primes in \((N,2N]\).
Comparison with \(4^N/(2N+1)\) and dyadic summation give the lower and upper prime counts needed for a sufficiently large fixed interval ratio.
These checks agree with [R1387](Yin_R_G1387_v1.md#finding) and [R1457](Yin_R_G1457_v1.md#finding).
I reuse R1662's recorded source checks for the integer Chinese remainder theorem and Ramanujan sum attribution.
I did not re-audit the general external proofs.
The reflected moments use only the general list definition, and the counting primitive is verified here directly.

The mathematical source support is sufficient at this scope.
I found no corresponding bibliography entries for the Taylor and Zhao notes or the Hunter reference supplied here.
Their registration and any related source maintenance remain with the coordinating agent under the one-file review restriction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0910_v14.md#products) | Ordered pairs, diagonal convention, discriminant, primitive rotations and trace nodes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v14.md#statement) | All fixed data, all sufficiently large even degrees, signature, prefix, (2)–(5), both separations and common choice. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | Trace recurrence, every complementary minor, inverse charts and conditional projection bounds. |
| [Finding](#finding) | [Sample](../../claims/Yin_C_G0910_v14.md#sample) | Density specialization, signed cells, (6), prefix fluctuations and order of choices. |
| [Finding](#finding) | [Single logarithms](../../claims/Yin_C_G0910_v14.md#single) | (7)–(8), all frequencies, protected shifts and primitive error. |
| [Finding](#finding) | [Double sums](../../claims/Yin_C_G0910_v14.md#pairs) | Clipping, finite separation, row and column changes, conditional tails and (9). |
| [Finding](#finding) | [Common indices](../../claims/Yin_C_G0910_v14.md#same-cell) | All slopes and ranges, independent copies, primitive cancellation, omissions and (10). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | Lattice precision, signs, exact prefix and residue, joint selection and nontorsion. |
| [Finding](#finding) | [Margins](../../claims/Yin_C_G0910_v14.md#margins) | All conductors in the first bound, (11)–(12), every added factor and both cases of the second bound. |
| [Finding](#finding) | [Circle and energy](../../claims/Yin_C_G0910_v14.md#potential) | (4), cumulative discrepancy, (13), weighted truncation and the fixed-pair limits in (5). |
| [Finding](#finding) | [Circle conventions](../../claims/Yin_C_G0910_v13.md#notation) | Normalization of the densities, logarithms, primitive sums and quadratic integrals. |
| [Finding](#finding) | [Common density](../../claims/Yin_C_G0910_v13.md#statement) | Simultaneous (1)–(4) for the selected data and arbitrary fixed prefix. |
| [Finding](#finding) | [Transforms](../../claims/Yin_C_G0910_v13.md#identities) | Fourier and divisor formulas, including the divisor and totient estimates used directly in v14. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0910_v13.md#matrix) | Positive factorization, primitive differences and fixed lower bounds for the array. |
| [Finding](#finding) | [Linear correction](../../claims/Yin_C_G0910_v13.md#linear) | Uniform primitive margins, protected angles and the prefix. |
| [Finding](#finding) | [Frequency construction](../../claims/Yin_C_G0910_v13.md#realization) | Paired primes, cancellation, both power ranges, diagonal cost and limit. |
| [Finding](#finding) | [Sign choice](../../claims/Yin_C_G0910_v13.md#signs) | Common density, moment normalization and uniform potential. |
| [Finding](#finding) | [Dilations](../../claims/Yin_C_G0910_v13.md#uniform) | Normalized (14) including the unit radius and all shifts. |
| [Finding](#finding) | [Conditional estimate](../literature/Hoe63/Yin_U001.md#independent-sum) | Endpoint interpolation on each conditional interval and sign-sum attribution. |
| [Finding](#finding) | [Reflected moments](../../claims/Yin_C_G0926_v18.md#energy) | Definition for finite nonzero lists only. |
| [Finding](#finding) | [Counting primitive](../../claims/Yin_C_G0917_v2.md#angular) | Counting derivative and circle Fourier normalization only. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0910_v5.md#energy) | Real-moment coefficient calculation only. |
| [Finding](#finding) | [Divisor estimates](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive character inversion and arbitrary positive exponent in the divisor bound. |
| [Finding](#finding) | [Prime product](../../claims/Yin_C_G0147_v134.md#divisibility) | Equation (3) for the primes dividing the least common multiple. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and exponent three in the prime product. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial argument for the supply of pairs only. |
| [Finding](#finding) | [Density review](Yin_R_G1662_v1.md#finding) | Comparison after independent verification and reuse of the stated source checks for v13. |
