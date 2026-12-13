---
author: Yin
---

# Independent whole-proof review of real cyclotomic separation in G0917 v178

<a id="finding"></a>
## Finding on the fixed candidate

**The proof supports (1), the simultaneous conclusions of G0910 v15, the linked prime-power assertion and the stated sequence.**
I found no mathematical gap or unresolved premise at this scope.
For each prime \(\ell\), \(0<s<1\), \(B\ge1\), integers \(h,H_0,J_0\ge1\), \(c_0>0\) and \(H\ge1\), one monic rational polynomial in every sufficiently large even degree works for all the indicated tests.
The constants \(\gamma,\delta>0\) are common to every real Euclidean unit direction, every finitely supported real list with \(D(u)\le\gamma d^{3/2}\), and every deletion of mass at most \(\delta\).
The measure is probability arclength or uniform on any \(\Omega_n\) with \(n\ge c_0d\) and \(m\nmid n\) for every occupied \(m\).
The strict lower bound \(H\) uses the original measure on the complement, including the empty deletion.
This finding supports a separate decision on the [fixed proof](../../claims/Yin_C_G0917_v178.md#statement).
I make no adoption or Task decision.

I reviewed the working text through [the linked application](../../claims/Yin_C_G0917_v178.md#linked) for Yin at 2026-12-13T13:44 UTC as a separate Codex reviewer outside proof development.
Its SHA-256 was `A8CC0FE45BE254409D2888F9ABAD270BCD3C4B9B670A0FF430D14FC90BBC2236`.
I received the fixed input and scope without proposer discussion or defenses.
I checked the mathematical premises and their uses and formed my findings before consulting prior project reviews.
I checked the needed parts of [G0917 v177](../../claims/Yin_C_G0917_v177.md#statement), SHA-256 `53AC592C3FAFC1313907908CCDA4DF4B8950B94DA61FEB2F920547531176CDAB`, directly, without assuming an assessment of that version.
Its lower covering estimate (2) is unnecessary.

### Baseline and choice of signs

Write \(l=h+r_*+2\) with \(r_*\) the number of distinct protected traces, and \(D=d-2-2l\).
Below \(r\) denotes a conductor and \(r_0\ne\ell\) the auxiliary prime.
Choose the chart and its baseline traces first.
For \(1\le k\le h\) the required expectation of the sampled power sum is \(2-e^{ks}-e^{-ks}-\sum_i C_k(y_i^*)\).
The chart tolerance, single-sum errors and conditional separation constants in G0910 v14 use only these fixed data and the bounds \(1/2\le w\le3/2\).
They permit choosing \(U\) before the density.

I checked the G0910 v13 input with \(4B,U+1\).
In its matrix construction, the ratio of the absolute row remainder to the positive diagonal contribution is \(O(C_0H_{\rm mat}^3K^{-1/4}\log^2(2+K))\) for the fixed cutoff \(H_{\rm mat}\) of that construction.
Thus the inverted matrix is positive definite for large \(K\).
The inversion has coefficient \(\sum_{v\mid u}\mu_{\rm ar}(v)\) at scale \(u\).
When both indices times \(r\) divide the least common multiple, the ratio indicator is constant in the primitive difference.
The divisor count then retains precisely \(t\le H_{\rm mat}\) with \(t/\gcd(t,\gcd(a,a'))=r\).
The positive diagonal term cancels except at \(a=a',r=1\).
For \(mr\le H_{\rm mat}\), the ratio test holds and \(t=r\gcd(a,a')\) contributes, giving the required positive margin outside this exception.
Outside the divisibility range \(mr>K\) and the relative error is \(O((K^{1/4}+C_0H_{\rm mat})(mr)^{-9/10})\), where \(m=\max(a,a')\).
On divisors of the least common multiple the linear construction uses \(r^{7/10}\) against \(r^{2/3}\).
On nondivisors the \(O(r^{3/4}\tau(r))\) bound is \(o(\varphi(r))\) as \(K\) grows since \(r>K\).
Averaging unit classes fixes the protected point bounds, with arbitrarily small normalized change at other orders by using many pairwise coprime dilations with large prime factors.

For the baseline scale \(R\asymp D/\log D\), the prime supply \(\gg R/\log R\) suffices for a fixed number of groups of \(\lfloor\sqrt D\rfloor\) pairs even after pairing by residue.
Opposite weights divided by their prime labels cancel at protected points, while the two outer-product weights add to one.
Below \(R\) a prime label must divide the summation index, so the fixed-power array is \(T+O(D^{-1})\) there.
At a moving power at least \(R\) there is at most one possible label, giving the \(O(D^{1/2})=O(a^{2/3})\) diagonal bound for \(a\ge R\).
The large linear and quadratic transform errors relative to their scales are \(O(D^{3/4}R^{-9/10})\) and \(O(D^{1/2}R^{-9/10})\).
Both vanish.
The sign choice bounds the unweighted cosine sum by \(D/8\) before the fixed part, so the factor \(2/D\) gives the claimed \(3/4-o(1),5/4+o(1)\) bounds.
The baseline choice of the proportionality constant in \(R\) is independent of the new \(\kappa\).

Take \(b=2J_0+3\), for instance.
Expanding the square defining \(K_N\) gives the weights \(1-|u|/N\) for \(|u|<N\).
The average over all translates is one, so \(\|G_\xi\|_\infty\le1\).
Reflection makes the discrete Fourier coefficients real.
Modulation contributes half at each translated frequency and conversion to cosines restores the factor two.
The squared weights in each residue class sum to a number in \([1/2,1]\), including the singleton at zero.
Orthogonality therefore proves v177 (7) for arbitrary reflected real vectors.
The map from the \(N/2+1\) independent entries to the full vector has squared norm at most two.
After dilation by \(M\) and scaling by \(\eta\sqrt{DN}/2\), the squared norm of the coefficient map and its transpose is at most \(\eta^2D/2\).
This gives (2) even for correlated output coordinates.
All positive frequencies lie in the indicated band of multiples of \(M\), above the old support and prefix for large \(D\) at fixed \(\kappa>0\).

For squared sign coefficient sum \(V>0\), multiplying the bounds \(\cosh(tx)\le e^{t^2x^2/2}\) and optimizing gives the two-sided tail \(2e^{-y^2/(2V)}\).
Zero variance is harmless.
The coordinate and potential tests have \(V\ll\eta^2D\) and \(V\ll\eta^2D/N\) respectively, since there are \(O(N)\) indices comparable to \(N\).
The thresholds in (3) give failure \(O(D^{-6})\) per test with sufficiently large fixed multipliers.
This covers the frequencies and the mesh.
The additional potential error is \(O(\eta N\sqrt{DL}/D^4)\) by differentiation on the coordinate event.

Integrating the tail gives \(\mathbb E|z_k|^8\ll\eta^8D^4\).
The band divided by \(a\) has bounded endpoint ratio, so the sum of \(1/k\) over its positive integer points is bounded even when the lower endpoint is below one.
The triangle inequality gives \(\|Z_a\|_{L^4}\ll\eta^2\) and the exceptional probabilities are \(O(C^{-4}a^{-2})\).
For \(F(v)\), the squared weights sum to \(O(v/N)\) by the tail of \(\sum k^{-2}\) for \(v<N\) and the full sum otherwise.
The exponent at the last threshold is at least \(cC^2\sqrt v\).
Both series of probabilities can be made smaller than \(1/8\) separately, with constants independent of \(\eta,\kappa\).
Together with the mesh tests this leaves at least half the cube for all large \(D\).

### Primitive comparisons and the size of the family

The difference of two perturbations has zero mean, zero prefix and supremum at most \(2\eta\), so \(\eta\le1/16\) suffices for the density bounds.
The new maximum moment is \(O(D^{3/4})\), and summing \(1/k\) up to \(O(D)\) still gives the normalized radial estimate \(O(D^{-1/4}\log D)\), including radius one by integrability.
The potential increment is \(O(\eta\sqrt{(D/N)L})\).
For each fixed \(\kappa\) this is even \(o(L)\).
Thus the coefficient and denominator exponents later can be kept independent of \(\kappa\) by increasing the degree threshold.

The old vectors \((\beta^0_{ak}/\sqrt{Dk})_k\) have norms \(O(a^{1/3})\), and the difference vectors have norms \(O(\eta a^{1/4})\) by (3).
The two cross terms and the square of the change cost \(O(\eta m^{7/12}+\eta^2m^{1/2})\).
The transform is the negative Möbius difference at multiples of both indices.
After division by \(m\varphi(r)\) its change is bounded by
\[
 C\eta m^{-5/12}r^{-5/12}\tau(r)^2\ll\eta
\]
using \(\tau(r)\ll r^{1/20}\).
One can therefore fix \(\eta>0\) before \(\kappa\) to pay at most \(s/32\) on this scale.
The old \(s/8\) loss becomes \(5s/32\), and the exceptional diagonal remains \(O(1+a^{2/3})\).

For the linear transform the normalized change is \(O_\kappa(r^{-1/4}\tau(r)^2)=O_\kappa(r^{-3/20})\).
Only finitely many conductors need binning once \(\kappa\) is fixed.
For those the individual increments before subtraction are \(O_\kappa(1)\), and the finitely many protected point values cost \(O_\kappa(\sqrt L)\).
Unit intervals give at most \(C_\kappa(1+L)^{A_\kappa}\) cells with fixed exponent.
In the largest cell, subtraction from any one member costs at most one on these tests.
The spare \(r^{2/3}\ge1\) and one unit at each protected point absorb this cost.
At larger orders the loss adds \(s/32\) to \(s/16\), giving exactly the two lower bounds in v178 after (3).

A ball with at most \(N/32\) mismatches among the free signs forces the sum of their products with the center to be at least \(7N/16\).
Its fraction in the cube is at most \(2e^{-49N/384}\), since \(N/2+1\le3N/4\).
The chosen cell has fraction at least \(\exp(-o(N))\) because \(N\sim\kappa D\).
Greedy removal thus permits \(c_1=1/16\) for large \(D\), with at least the same Hamming distance in the full lists.
The reference list need not itself be selected.

### One polynomial per selected list

I checked the G0910 v14 argument with the changed density.
Restrict the chart differential to any \(h+r_*\) columns.
Multiplying a linear combination of rows that vanishes on those columns by the protected trace polynomial gives a polynomial of degree at most \(h+r_*-1\) vanishing on \(h+r_*\) distinct points.
Its values at the poles eliminate the residue coefficients and the successive degrees of \(C_k'\) eliminate the rest.
The finitely many inverse charts therefore give bounded densities for each one- and two-angle projection on the common compact rectangle, by the Jacobian ratios.
This is conditional on the requested target and requires no independence of the reserved angles.

Each sampling interval in the positive half-circle has mass \(1/D\) and length between \(2/(3D)\) and \(2/D\).
Reflection gives expected counting measure \(Dw(t)\,dt\) and the prefix variances are \(O_k(D^{-1})\).
For a dilation \(k<D/20\) there are \(O(k)\) near cells with bounded centered moments by scaling, then \(O(k)\) cells per distance layer \(j\) with oscillation \(O(1/j)\).
For larger \(k\) the image density is bounded and there are \(O(k)\) cells.
Independence and centering leave at most eight distinct indices in the sixteenth moment, giving \(O(k^8)\).
The threshold proportional to \(k^{5/8}\) costs a summable multiple of \(k^{-2}\).
The fixed protected shifts also admit a common constant.
Large \(U\) makes the evaluation lattice rounding error small relative to every protected value, so the signs persist and the logarithmic changes and trace discrepancies fit the same chart.
This gives exact traces and the signed residue \(U_0\bmod V\), with \(U_0\equiv1\bmod r_0\).
The reserved densities also give the simultaneous \(c_4 k^{-2}\) distance bound with conditional failure below \(1/10\) for small \(c_4\), by summing \(O(lc_4 k^{-2})\).

There are \(O(d^{402})\) single and paired distances in the box through \(d^{100}\).
A nonzero slope has density \(O(D)\) or better, including conditional reserved comparisons, so the failure at \(d^{-1000}\) is \(O(d^{-597})\).
In the pair tests a zero slope is omitted at the identity or separated by at least \(4/r\).
For the clipped sample sum the count \(O(Dv+a')\) in an arc of radius \(v\) follows by taking the preimage under multiplication by \(a'\).
The near terms cost \(O(m\log d)\) per changed cell and the doubling layers cost \(O(m)\) each, with the direct \(O(D\log d)\) bound sufficient for \(m\ge D/40\).
Conditional exponential moments at these widths give failure \(2e^{-c\sqrt d}\) at \(d^{3/4}m\log d\), sufficient for \(O(d^{400})\) tests.
Clipping raises the expectation, which gives the required lower bound on the no-clipping event.

For nonzero slopes in a common cell, the averaged original phase has bounded density and the independent copy costs \(O(\log d)\) conditionally.
Splitting at distance \(\sqrt{m/D}\) gives error \(O(\sqrt{m/D}\log d)=o(1)\) for \(m\le d^{1/4}\), and \(O(\log d)=o(m)\) suffices above it.
For zero slopes at \(r>1\), the actual primitive logarithm is \(\log\Phi_r(1)\ge0\).
When \(m,r\le d^{1/4}\) the error per rotation is \(O(rm/D)\), and otherwise the primitive copy cost \(O(\tau(r)\log d)=o(m\varphi(r))\) suffices.
At \(a=a',r=1\) exactly \(D\) copies are omitted, gaining at least \(D\log(D/(4\pi a))\) for \(a\le d^{1/4}\) and losing at most \(D\log2\) otherwise.
The independent comparison before division by \(d\) is \(DG_w\).
These estimates justify (10) of v14 without a smoothness bound for the new density.

For the single primitive sum, \(U r^{2/3}\) covers \(O(r^{5/8}\tau(r)+\tau(r)\log(2r))\) since \(5/8+1/48<2/3\).
Restoring the positive roots leaves at least \(8B+(29s/32)\varphi(r)\).
In the pair sum, variation and the normalized radial estimate give error \(O_s(m\log d+D^{3/4}\log D)=o(dm)\) per rotation for the interactions with the additional fixed list after extracting radii.
The two orientations contribute \((a+a')s\) per sampled point and rotation.
Outside the exceptional diagonal the resulting lower bound is
\[
 \frac Dd\left[2(4B+\log(2mr))+\frac{27s}{32}m\varphi(r)\right]-o(m\varphi(r)).
\]
Already \(D/d\ge7/8\) leaves slack for both coefficients of v14 (3).
On the exceptional diagonal \(2as\) dominates \(O(1+a^{2/3})\) and the logarithmic target for large \(a\), and the omitted-copy gain diverges on the remaining finite set.
The all-frequency and protected-shift failures each cost less than \(1/10\) with fixed large multipliers.
Together with the reserved test and the vanishing failure probabilities, this gives a joint choice for each list with uniform thresholds.
Existence for every member of this finite family requires no union bound over the family.

### Rational realization, products and size

Clipping at \(-E\log d\) costs \(O_E(\log d)\) in variation and \(O(Dd^{-E})\) in the weighted integral.
Together with the potential bound this proves the circle upper and separated lower bounds of v14 (4), in particular at \(E=2001\).
The specified power sums fix the leading block of \(P_0\) to that of \(z^{d-2}(z-1)^2\) by the logarithmic expansion at infinity.
The trace lift, monic division by \(V\) and change to \(1,C_1,C_2,\ldots\) preserve integrality of this block by triangularity.
There is a free constant since \(g-r_*>h\), \(g=d/2\).

For \(q=r_0\) and the fixed modulus \(\bar V\), the unit class with residue one and the required leading coefficients exists even if \(\bar V\) has repeated factors.
With class count \(K=q^h\Phi(\bar V)\) in GS20 notation, the number of degree-\(g\) irreducibles in this class multiplied by \(g\) is \(q^g/K+O_{q,h,V}(q^{g/2})\), uniformly in the block.
Indeed the omitted Euler factors have reciprocal roots of modulus one and the proper powers cost at most \(2q^{g/2}\).
The prescribed irreducible reduction gives trace irreducibility because monic rational factors are integral at \(r_0\).
For \(A>C_{2001}+2\), the step \(r_0\ell^{-b_0}\), \(b_0=\lceil(A+4)\log d/\log\ell\rceil\), and the final constant adjustment \(r_0\ell^{-J}\), \(J=2b_0+1\), cost \(O(d\ell^{-b_0}+\ell^{-J})\le d^{-A}\) on the trace interval.
They preserve the residue, reduction and prefix.

The disjoint intervals of angular radius \(d^{-2000}\) avoid both endpoints and their boundaries are separated by \(d^{-2001}\) from every neutral root.
Opposite real signs persist, locating \(g-1\) trace roots.
The fixed sum forces the last trace to be \(2\cosh s+O(d^{-1999})>2\), giving \(\sigma_P=\log\lambda_P=s+O_s(d^{-1999})\).
The quadratic discriminant is negative at a real embedding into \((-2,2)\), so the reciprocal lift is irreducible of degree \(d\).
An embedding sending \(x\) to the unique exterior root forces \(y\) there too in any relation \(x^a=\xi y^{a'}\) with torsion \(\xi\).
Only \(x=y,a=a',\xi=1\) remains, proving all power degrees and noncoincidences.
Inside the finite box the neutral chord changes by at most \(2d^{-1900}\) against \(d^{-1000}\), hence the logarithm by \(O(d^{-900})\).
Unequal radii after extraction have ratio at most \(e^{-s/2}\), costing \(O_s(md^{-1999})\) per logarithm, and equal real radii have fixed angular factor or are omitted.
Even \(d^{102}\) terms cost \(o(1)\), preserving both required margins.

At trace degree \(r_*\) the last adjustment times \(V\) has valuation \(-J<-b_0\), so the exact denominator survives the integral triangular lift and \(\ell^JP\) is primitive.
The circle supremum controls the coefficients and \(\ell^J\le\ell^3 d^{2A+8}\).
Protected values are integral by the residue equation.
At every order \(r>H_0\) the two root-of-unity differences per trace factor are nonzero.
Each has valuation at most \(1/(\ell-1)\) since only a quotient of pure \(\ell\)-power order can reduce to one and its primitive conjugate differences from one have equal valuations summing to one.
Thus \(J-b_0>2r_*/(\ell-1)\) gives strict dominance at every such evaluation.
Summation yields \(v_\ell(\operatorname{Res}(P,\Phi_r))\le-(J-2r_*/(\ell-1))\varphi(r)<0\), also for \(\ell=2\).

The absolute root height is \((J\log\ell+\sigma_P)/d=O((\log d)/d)\).
For the nonexceptional neutral ratios, the logarithmic form with coefficients \(av,-a'v,-2k\) uses at most three arguments, including \(-1\), of joint degree at most \(d^2\).
Reducing the angle gives \(|2k|\le 3mv\), and noncoincidence makes the form nonzero.
The Wus02 constant is \(O(d^{10}\log(2d))\), the modified argument heights are bounded and the form height is \(O(\log(2mv))\).
The chord comparison gives v15 (6) within \(d^{18}\log(2mv)\), also for a single neutral root.
In the primitive sum the equal neutral diagonal is omitted or nonnegative.
For unequal radii Möbius inversion bounds the absolute residual primitive sum by \(O_s(\tau(r))\) per pair.
The \(d^2\) ordered pairs with the factor \(1/d\) cost at most \(O_s(d^{19}\tau(r)\log(2mr))\) in total errors.
The extracted mixed radii total \((d-2)(a+a')\sigma_P\varphi(r)\) before normalization and the real pairs lose at most \(4m\sigma_P\varphi(r)\).
The normalized main coefficient is at least \((1-6/d)\sigma_P\) on scale \(m\varphi(r)\).
For \(mr>d^{100}\) the relative error is
\[
 O_s(d^{19}(mr)^{-9/10}\log(2mr))=O_s(d^{-71}\log d),
\]
and \(B+\log(2mr)=o(m\varphi(r))\) uniformly there.
For the single sum use \(m=1\) and extracted radius \(\sigma_P\varphi(r)\).
This covers every remaining index with room for \(s/8\), without dividing the primitive sums by \(\varphi(r)\).

The numerical prime floor follows from \(p^{1+v_p(a)}\le pa\).
The four comparisons between the union at \(a,2a\) and its odd prime power have normalization \(1/2\) relative to their individual \(L\)'s.
In the rotation identity the diagonal contributes \(q^d\) since the absolute product of roots is one, giving the subtraction of \(\log q\) and leaving a positive difference by the order-\(q\) term alone.
Powered single products factor over the orders \(t\) satisfying \(t/(t,a)=n\), and reduction away from \(\ell\) permits the ordinary prime powering congruence.
The separate evaluation criterion of v15 assumes integral evaluations at all roots of unity of order up to \(T\).
If a prime divides the least denominator, the cleared polynomial is nonzero modulo that prime and vanishes at the reductions of all these roots of orders prime to it.
Those reductions are distinct, and for \(T\) a sufficiently large multiple of \(\sqrt d\) the orders in \((T/2,T]\) prime to it contribute \(\gg T^2\) roots by Cauchy–Schwarz and \(\sum_{n\le T}n/\varphi(n)\ll T\).
For a large enough multiple the number exceeds \(d\), contradicting the degree bound.
This does not follow from a fixed \(H_0\) or from real product floors.

### Prefix energy and comparison of the realized inputs

The sample discrepancy has total mass zero and cumulative mass bounded by one from the single unfinished cell.
Integration by parts and orthogonality bound its squared moment error with weights \(1/k^2\) by \(4\pi^2\).
The \(2l+2\) remaining reflected points have moduli at most one.
Moving one reflected point by \(\epsilon\le1\) costs \(O(\sqrt\epsilon)\) in this norm by splitting \(\sum_k\min(\epsilon,2/k)^2\) at \(2/\epsilon\).
The total perturbation is \(O_s(d\sqrt{d^{-1999}})=o(1)\).
Thus in (4) the norm itself is at most \(C_\Delta=2\pi+(2l+2)\pi/\sqrt6+1\) eventually, independently of \(\kappa\).

Write \(T_d=\lfloor d/\sqrt{\log d}\rfloor\).
On \(k\le T_d\) the squared error at \(ak\) with weights \(1/(dk)\) is at most \(a^2C_\Delta^2T_d/d=o(1)\) for fixed \(a\).
All old frequencies lie below \(T_d\), and the new ones exceed \(2J_0T_d\) eventually, since \(N/D\to\kappa>0\).
The same exclusion holds for every fixed pair once the degree is large enough for that pair.
Only the old array multiplied by \(D/d\) enters on the prefix.
Bounded diagonal norms and Cauchy–Schwarz give the cross limits, and \(1-e^{-2k/|Z|}\le2T_d/|Z|=o(1)\) uniformly there.
The normalized limits are \(T_{aa}\ge4B\) for the single list and \((T_{aa}+T_{2a,2a}+2T_{a,2a})/2\ge2B\) for the union of size \(2d\).
Nonnegative summands extend the lower bounds to the full energies.
This uses neither convergence of the perturbed full array nor uniform limits for growing powers.

For \(\log|F_a|\) reflection contributes the mean \(a\sigma_P\) and cosine coefficient \(-b_{ak}(P)/k\).
Indeed the positive complex coefficient of a reflected factor of base \(x\) is \(-x^k/(2k)\) for \(|x|\le1\), including the square-summable radial limit, and conjugation symmetry doubles the real coefficient.
Taking powers commutes with reflection.
The baseline and the common reference cancel between lists, giving (5).
Restriction in (4) to multiples of \(a\) costs at most \(a\) in norm, so the error in (5), including both means, is bounded by \(2(1+C_\Delta)J_0^{3/2}\) for large \(d\).

The intervals are disjoint since \(2a<b-1\) for adjacent indices, and \(M/a\) is integral.
By v177 (7), the squared coefficient sum of a difference lies between \(1/16\) and \(4\), using at least \(N/32\) mismatches.
A coordinate with \(|\lambda_a|\ge J_0^{-1/2}\) exists.
Pairing against the indicated difference of the two \(G\)'s gives the factor \(1/2\) from cosine orthogonality in addition to the \(1/2\) in (5).
The pairing contains \(\sum_h c_h^2/h\ge1/(16(b+1)N)\).
Dividing by the test supremum bound two for the lower estimate and using orthogonality in (5) for the upper estimate give
\[
 \|Z_\lambda\|_1\ge
 \frac{\eta\sqrt{D/N}}{128 M(b+1)\sqrt{J_0}},\qquad
 \|Z_\lambda\|_2^2\le
 \frac{\eta^2 D J_0^2}{2N M^2(b-1)^2}.
\]
As \(\kappa D/2\le N\le\kappa D\) eventually, (6) holds with \(c_2=1/(128 M(b+1)\sqrt{J_0})\) and \(C_2=2(1+C_\Delta)J_0^{3/2}+1\).
In particular the realized inputs are distinct once the separation threshold is imposed.

### Interpolation, deletion and order of choices

For every \(n\), the log product of \(|F_a|\) on \(\Omega_n\) is \(\sum_{r\mid an}R_r(P)\ge0\).
For \(m\nmid n\) the product for \(\Phi_m\) is the absolute value of a nonzero integer resultant.
These are individual products before applying real weights.
For a polynomial of degree \(t\) with such a product and circle log mean \(\mu\), the reflected bases \(x\) satisfy
\[
 \sum_x\log^-|1-x^n|\le t\log2+n\mu .
\]
This follows by subtracting \(n\mu\) and bounding each positive part by \(\log2\).

I checked the affine part of G0147 v52 (1), including the numerical bound in [R1751](Yin_R_G1751_v1.md#finding).
With \(h_n=1/n\), subtract \(\log(1-|x|+h_n)\) on the at most four cells meeting the \(h_n\)-neighborhood of the singular angle.
The integrated centered kernel there costs at most \(6h_n\) per cell by the sine bound and integration of the scaled logarithm.
At the nodes \(|1-x^n|\le n|1-xz|\) gives the centered bound \(3+\log^-|1-x^n|\).
On the other cells at minimum distance in \([jh_n,(j+1)h_n)\), the absolute second derivative of the kernel is bounded by \(16\pi^2/(jh_n)^2\).
There are at most four per layer and the affine error factor is \(h_n^2/8\).
Since \(36+8\pi^2\sum j^{-2}<200\), the total integrated absolute error for this logarithm is at most
\[
 200\big(\mu+(1+\log2)t/n\big).
\]
No integer coefficient assumption on \(P\) enters this application.

For \(W\) this permits \(C_3=400((s+1)J_0^{3/2}+(1+\log2)\sqrt{J_0}/c_0)\) throughout \(n\ge c_0d\).
For \(Y_\lambda-V_u\), \(n>d^2\), \(\gamma\le1\), a sufficient choice is
\[
 C_5=200\left((s+1)J_0^{3/2}+(1+\log2)(\sqrt{J_0}+1)\right).
\]
Indeed \(d/n<1/d\), \(D(u)/n\le d^{-1/2}\) and each allowed cyclotomic factor costs only its degree term, even for arbitrarily large conductors.
The mean term for the powered polynomials need not vanish.
Thus one can start with \(H'=H+2C_5+1\) independently of \(\kappa,\gamma,d,n\).

Choose \(\delta>0\) with \(8\delta<1\) and \(\sqrt{8\delta}C_2<c_2/2\).
A circle deletion of mass at most \(8\delta\) costs at most \(\sqrt{8\delta}\|W\|_2\).
At most \(2\delta n\) deleted nodes remove incident cells of length at most \(4\delta\) in total.
Convexity on the remaining cells gives each retained endpoint weight at most \(1/n\), including the wrapped cell.
Thus both surviving distances are bounded below by
\[
 (c_2/2)\eta/\sqrt\kappa-2C_2-C_3 .
\]
Taking \(0<\kappa\le1\) with \(\sqrt\kappa<c_2\eta/(2(10H'+2C_2+C_3))\) makes the lower bound strictly greater than \(10H'\).
All conductor cutoffs, bin counts and large-degree requirements which depend on \(\kappa\) can be imposed afterwards.

### Uniform covering input and simultaneous count

I checked v177 (1) at \(Z=B_{\rm cov}/\epsilon\ge1\) after rescaling to radius one.
For a grid point of order \(t\mid n\), the coefficient of \(\log(1-\rho)\) in the radial binomial expansion of an allowed \(\log|\Phi_m|\) is \(\sum_{h\mid m,\ t\mid h}\mu_{\rm ar}(m/h)=\mathbf1_{m=t}=0\).
At a vanishing binomial the remaining value is \(\log h\).
The prime-power sum of \(w_h=\varphi(h)^2/h\) is \(\varphi(p^e)+1/p\) over \(h\mid p^e\).
The extra relative factors have convergent product, giving \(\sum_h w_h|a_h|\ll Z\) for the binomial coefficients.
For \(v_h=h/w_h\), expansion over squarefree divisors gives \(\sum_{h\le X}v_h^k\ll_k X\) because the prime increments \(O_k(1/p)\) acquire a further factor \(1/p\) on averaging.

The bound \(O(\tau(m)\log(2mn))\) per allowed factor follows from the radial values and nonzero chords at least \(4/n\).
For \(n<\sqrt Z\) the coordinate box has radius \(O(Z\log(2n))\), hence a unit mesh costs \(O(\sqrt Z\log(2Z))=O(Z^{2/3})\) in log cardinality.
Otherwise \(\tau(m)\log(2mn)/\varphi(m)\ll m^{-1/2}\) for \(m>Kn^{10}\), by \(\tau(m)\ll m^{1/8}\) and \(\log(2mn)\ll m^{1/4}\).
The discarded terms cost \(O(ZK^{-1/2}n^{-5})\le1/4\) for sufficiently large absolute \(K\) since \(Z\le n^2\).
The retained binomial vectors satisfy \(\|f_h\|_2^2\ll1+((h,n)/n)\log^2 h\) by averaging on the image grid, counting the identity separately.
The other points are bounded in mean square by summing \(1+\log^2(b/j)\) on a grid of length \(b=n/(h,n)\).
For \(M_h=\max(1,\|f_h\|_2)\) this gives \(\sum_{h\le X} M_h^4\ll X\) on the retained indices since \(\sum_{h\le X}(h,n)\le X\tau(n)\) and \(\tau(n)\log^4(2n)/n\ll1\).
On the circle the binomial norm is constant and no truncation is needed.

Cauchy–Schwarz gives \(\sum_{h\le X}(v_h M_h)^2\ll X\).
For \(\lambda_h=w_h/M_h\), counting \(h\le t\) directly and the remaining dyadic intervals by \(v_h M_h\ge2^j\) gives \(\#\{h:\lambda_h\le t\}\ll t\).
Round the coefficients \(a_h M_h\) of the vectors \(f_h/M_h\) independently and without bias at spacing \(\rho_*=c Z^{-1/3}\).
For fractional part \(x\) in spacing units the variance is \(\rho_*^2 x(1-x)\le\min(\rho_*^2,\rho_* |a_h| M_h)\).
The expected squared norm error is \(O(\rho_*^2 Z^{2/3}+\rho_*Z/Z^{2/3})=O(c^2+c)\) by the variance minimum in v177 and cancellation of cross terms.
The expected integer cost is \(O(Z/\rho_*)\) since the two rounded values have the same weak sign.
For sufficiently small absolute \(c\), the two Markov bounds allow error at most \(1/2\) and cost \(B_*=O(Z^{4/3})\) together.
The count of signed integer lists has logarithm at most \(yB_*+O(1/y)\) by expanding the product and using \(\sum_h e^{-ry\lambda_h}\ll1/(ry)\).
The bound holds first on every finite initial segment and then on their increasing union by zero extension.
Taking \(y=B_*^{-1/2}\) proves the claimed absolute \(O(Z^{2/3})\) log cardinality bound, with total error at most \(3/4\) in \(L^2\), hence in \(L^1\) on each probability space.
The centers can be arbitrary ambient functions.

A net of mesh \(d^{-2}\) uses \(O_{J_0}(d^{2J_0})\) occupied cubes with a unit representative in each.
Each powered logarithm has nonnegative mean by the individual products on grids and by reflection on the circle, and upper bound \(a\sigma_P+d\log2\).
Twice this bound controls its mean absolute value, giving uniform direction error \(O_{J_0}(d^{-1})\), also on any retained subset with the original normalization.

For each net direction and space use \(B_{\rm cov}=\gamma d^{3/2}\), \(\epsilon=H'\), so \(Z\ge1\) eventually for fixed \(\gamma>0\).
Two successful inputs using corrections in one ball would differ by at most \(2H'+H'+H'+2H'=6H'\) off the union of the discarded sets.
The union costs at most \(4\delta\) on the circle or \(2\delta\) on a grid.
This contradicts the strict separation just proved.
For the circle and all integers \(c_0d\le n\le d^2\) together, the log count of possibly successful inputs is at most
\[
 C_4(\gamma/H')^{2/3}d+(2J_0+2)\log d+O_{J_0}(1).
\]
Choose \(0<\gamma\le1\) with \(C_4(\gamma/H')^{2/3}<c_1\kappa/4\).
The family has log size at least \(c_1 N=c_1\kappa d+O(1)\).
A single member therefore avoids every success, and the net error below \(H'/2\) gives distance strictly greater than \(3H'/2\) even after deletion of \(2\delta\) on the circle or \(\delta\) on these grids.
For each remaining \(n>d^2\), removing the incident intervals at \(\delta n\) or fewer nodes costs at most \(2\delta\) on the circle.
The same endpoint inequality and the full interpolation error give surviving grid distance greater than \(3H'/2-C_5>H\).
This handles the infinite range without counting an infinite union or assuming any upper bound on the support of \(u\).

### Linked errors and shrinking measures

For \(j=p^b\le J_0\), \(b\ge1\), \(a=j/p\), the map \(z\mapsto z^p\) permutes \(\Omega_n\) when \((p,n)=1\).
Thus the inverse is \(j^{-1}\sum_{k\ge0}p^{-k}\sigma^k\) in operator norm.
The simple roots of \(\Phi_m(z^p)\) have orders \(v\) with \(v/(v,p)=m\), of total degree \(p\varphi(m)\).
None can divide \(n\) for an allowed \(m\).
The correction after applying \(jI-a\sigma\) costs at most \((j+ap)D(u)=2jD(u)\), including any cancellations.
If the original error integral is at most \(H\) off \(E\), the transformed integral off \(E\cup\sigma^{-1}E\) is at most \((j+a)H\), with the inverse image taken under the point permutation.
This uses measure preservation and costs at most twice the deletion fraction.

Use the whole result with target \(2J_0H\) and reduce its cost and deletion constants by factors \(2J_0\) and two.
The direction \((e_j-e_a)/\sqrt2\) has norm one and the transformed correction divided by \(\sqrt2\) fits the original budget.
The resulting bound \((j+a)H/\sqrt2<2J_0H\) contradicts (1).
The same polynomial still works for the original directions.
The lower cutoff \(n\ge c_0d\) remains in force, and \(J_0=1\) has no linked test.

Fix \(0<\alpha<(\log2)/8\) and the denominator prime.
For each odd prime first fix the other data with \(s=\alpha/(p+1)\), \(J_0=j=p\), \(c_0=1/p\), \(H=p\).
After both reduced constants are positive and fixed one can choose an even degree beyond all thresholds with \(d>p^2\) and \(d^{-1/p}<\min(\gamma,\delta)\) for these reduced constants.
Then \(|(p+1)m(P)-\alpha|<(p+1)/d\to0\).
The linked error integral therefore exceeds \(p\) for cost at most \(d^{3/2-1/p}\) and deleted fraction at most \(d^{-1/p}\), simultaneously for every allowed \(n\ge d/p\) prime to \(p\).
For every fixed \(\epsilon>0\) and \(C>0\), the inequality \(C d^{3/2-\epsilon}\le d^{3/2-1/p}\) holds eventually since then \(\epsilon-1/p\ge\epsilon/2\).
The power saving is in the degree, with no claim for a budget growing arbitrarily with \(n\).
The constants may deteriorate with the target and the prime.
The proof gives no divergence at a prescribed fixed positive multiple of \(d^{3/2}\).

### Source completeness and scope

The source evidence suffices for the stated uses.
The G0910 v13–v15 proof texts before their assessment histories, with LF endings and one final newline, match the three hashes in [R1664](Yin_R_G1664_v1.md#finding).
The same comparison for G0917 v175 and v176 matches [R1773](Yin_R_G1773_v1.md#finding) and [R1774](Yin_R_G1774_v1.md#finding) respectively.
I used the earlier findings only for the unchanged scopes indicated below.

* I compared the density calculations with [R1662](Yin_R_G1662_v1.md#finding), including its checks of Hungerford III.2.26 and the attribution to Tóth v2, p. 1, (1)–(2).
  Ked07 Theorem 4 at modulus one with exponent three gives the needed prime product by partial summation of the reciprocal primes.
  The fixed-ratio interval follows already from the central binomial estimates of G0219 v9.
  These applications agree with [R1257](Yin_R_G1257_v1.md#finding), [R1387](Yin_R_G1387_v1.md#finding) and [R1457](Yin_R_G1457_v1.md#finding).
* I used [R1663](Yin_R_G1663_v1.md#finding) for Taylor Theorem 1 on the open chart, Hunter Theorem 1.38 for its inverse transitions and Zhao Theorem 9.1.1 for the bounded differences attribution.
  TayInv, Hun09 and Zha22 are present in the [bibliography](../../literature/references.bib).
  Hoe63 Theorem 2 has sign widths twice the coefficient magnitudes, and (4.15)–(4.16) give the conditional exponential bound with factor \(1/8\) in the squared range.
* I accept the GS20 v2 §2.1 primitive character estimate, Wus02 §5 logarithmic form bound and Smy08 height convention at the recorded statement scopes of their source units and R1664.
  I checked the induced character, counting, height and distance applications above.
  The cyclotomic inputs use the primitive root description, integrality and value at one in Bel17.
  The factorwise reflection agrees with [R1545](Yin_R_G1545_v1.md#finding) and [R1483](Yin_R_G1483_v1.md#finding), and the affine estimate with [R1304](Yin_R_G1304_v1.md#finding) and R1751.
  I relied on the recorded source inspections without a new audit of the general external proofs.

I also compared [R1787](Yin_R_G1787_v1.md#finding) after checking v177 (1) and (7).
Omitting just the newly added Fejér attribution and assessment history in a comparison of the updated v177 text restores the inspected hash above with the same newline convention.
The added locator is Smy08 §4.1, p. 325, display before (10), as checked in R1787 and consistent with the source unit.
Twice that identity at length \(N\) and angle \(2\pi t\) gives the kernel used here.
Neither the statement nor the proof estimates changed.

The proof uses the notation and transfer calculation of v175 and the radial cancellation, substitution and parameter conventions of v176.
It does not assume their separation rates for these new inputs.
The grid proposal and [integral criterion](../../claims/Yin_C_G0917_v167.md#criterion) motivate the comparison only.
I found no circular dependency.
The primitive integer minimum has log measure \(J\log\ell+\sigma_P\), with \(J>0\).
The negative valuation beyond the protected orders prevents carrying the shrinking monic normalization over to integer minima.
This is a mathematical review of the fixed prose proof, without proof-assistant verification, adoption, coverage of subsequent changes or a completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v178 statement](../../claims/Yin_C_G0917_v178.md#statement) | All fixed data, common polynomial, (1), full quantifiers, original mass, finitely supported real lists and limitations. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0917_v178.md#perturbation) | Chart, prefix, baseline, order of choices, scaled band, support and normalization. |
| [Finding](#finding) | [Sign estimates](../../claims/Yin_C_G0917_v178.md#probability) | Transpose bound (2), four simultaneous inequalities (3), tails, derivatives, moments and uniform constants. |
| [Finding](#finding) | [Primitive comparisons](../../claims/Yin_C_G0917_v178.md#products) | Both transforms, diagonal exception, slack, binning, reference list and exponential selection. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0917_v178.md#realization) | Changed density through all sampling, size, arithmetic, product and energy conclusions on every selected input. |
| [Finding](#finding) | [Pairwise separation](../../claims/Yin_C_G0917_v178.md#comparison) | Discrepancy (4), reflected coefficient, cancellation, disjoint bands, (5), pairing and constants in (6). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0917_v178.md#separation) | Retained integrals with the original normalization, affine error, incident intervals and the strict choice of the band scale. |
| [Finding](#finding) | [Simultaneous count](../../claims/Yin_C_G0917_v178.md#count) | Direction net, uniform covers, two deletions, family size, target increase and every grid beyond the finite count. |
| [Finding](#finding) | [Linked application](../../claims/Yin_C_G0917_v178.md#linked) | Permutation, inverse, substitution, cost, deletion, unit direction, simultaneous prime powers and the entire sequence. |
| [Finding](#finding) | [G0917 v177 upper bound](../../claims/Yin_C_G0917_v177.md#statement) | Definition and (1) on the probability circle and every complete grid, with ambient centers. |
| [Finding](#finding) | [Binomial weights](../../claims/Yin_C_G0917_v177.md#weights) | Scaling, radial replacement, weighted divisor sum and moment bounds. |
| [Finding](#finding) | [Uniform norms](../../claims/Yin_C_G0917_v177.md#norms) | Small grids, tail at unrestricted conductors, image grids, fourth moments and (6). |
| [Finding](#finding) | [Cover construction](../../claims/Yin_C_G0917_v177.md#rounding) | Variance, simultaneous rounding, weighted integer lists and log cardinality. |
| [Finding](#finding) | [Sign polynomials](../../claims/Yin_C_G0917_v177.md#band) | Supremum, triangular coefficients, (7) for arbitrary reflected vectors and size of each Hamming neighborhood. |
| [Finding](#finding) | [G0917 v175 conventions](../../claims/Yin_C_G0917_v175.md#statement) | Cost of a real finite list, allowed grids, probability normalization and unit directions. |
| [Finding](#finding) | [Individual products](../../claims/Yin_C_G0917_v175.md#transfer) | Signed affine interpolation before any restriction to the earlier degree window. |
| [Finding](#finding) | [G0917 v176 radial values](../../claims/Yin_C_G0917_v176.md#large) | Finite radial cancellation and pointwise bound on a single allowed conductor. |
| [Finding](#finding) | [Power substitution](../../claims/Yin_C_G0917_v176.md#linked) | Inverse and transformation of allowed real lists before any bound tied to the period. |
| [Finding](#finding) | [Growing primes](../../claims/Yin_C_G0917_v176.md#sequence) | Order of choices and rational measure convention only. |
| [Finding](#finding) | [G0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise Fourier normalization of (2) only, also valid for the present real coefficients. |
| [Finding](#finding) | [G0909 v7 factors](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected bases and positive complex coefficients on the boundary. |
| [Finding](#finding) | [G0147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Affine part of (1) with rotation one, for each reflected base nonvanishing on the selected grid. |
| [Finding](#finding) | [G0917 v152 grid product](../../claims/Yin_C_G0917_v152.md#grid) | Negative parts after reflection with the necessary lower bounds supplied separately. |
| [Finding](#finding) | [G0910 v13 conventions](../../claims/Yin_C_G0910_v13.md#notation) | Even probability density, primitive sums and quadratic normalization. |
| [Finding](#finding) | [Common density](../../claims/Yin_C_G0910_v13.md#statement) | All baseline bounds with the enlarged margins, arbitrary fixed prefix and fixed-pair limits. |
| [Finding](#finding) | [Transforms](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, Fourier factors, Möbius differences, Ramanujan sums and divisor estimates. |
| [Finding](#finding) | [Positive matrix](../../claims/Yin_C_G0910_v13.md#matrix) | Inversion, divisibility ranges, exceptional diagonal and both energy bounds. |
| [Finding](#finding) | [Fixed potential](../../claims/Yin_C_G0910_v13.md#linear) | Prescribed moments, protected values and simultaneous primitive slack. |
| [Finding](#finding) | [Paired primes](../../claims/Yin_C_G0910_v13.md#realization) | Prime supply, cancellation, weighted outer products, support and both power ranges. |
| [Finding](#finding) | [Baseline signs](../../claims/Yin_C_G0910_v13.md#signs) | Concentration, stronger density bounds from the construction and logarithmic potential. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0910_v13.md#uniform) | Normalized (14) at all shifts, powers and radii with the changed support. |
| [Finding](#finding) | [G0910 v14 products](../../claims/Yin_C_G0910_v14.md#products) | Ordered pairs, omission only on the identity diagonal and all protected trace values. |
| [Finding](#finding) | [Real polynomial](../../claims/Yin_C_G0910_v14.md#statement) | Common real input at four times the original margin, (2)–(5) and both separations. |
| [Finding](#finding) | [Inverse charts](../../claims/Yin_C_G0910_v14.md#coordinates) | Complementary minors, fixed chart, conditional one- and two-angle densities. |
| [Finding](#finding) | [Sample](../../claims/Yin_C_G0910_v14.md#sample) | Exact prefix targets, equal mass, variance and discrepancy for the paired sample. |
| [Finding](#finding) | [Single sums](../../claims/Yin_C_G0910_v14.md#single) | Uniform moment bounds, countable tests, primitive loss and fixed protected shifts. |
| [Finding](#finding) | [Pair sums](../../claims/Yin_C_G0910_v14.md#pairs) | Clipping, separation, row and column estimates, probability and lower direction. |
| [Finding](#finding) | [Copy comparison](../../claims/Yin_C_G0910_v14.md#same-cell) | All slopes, size regimes, diagonal gain and normalization in (10). |
| [Finding](#finding) | [Exact interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | Vandermonde rounding, signs, conditional tests and one simultaneous choice per list. |
| [Finding](#finding) | [Real margins](../../claims/Yin_C_G0910_v14.md#margins) | Restored factors, single sums at all orders and pair bounds in the box with the modified losses. |
| [Finding](#finding) | [Circle size and moments](../../claims/Yin_C_G0910_v14.md#potential) | Clipping including depth 2001, (13), weighted prefix and restriction to the old frequencies. |
| [Finding](#finding) | [G0910 v15 rational orbit](../../claims/Yin_C_G0910_v15.md#statement) | All conclusions on the individual inputs, including (1)–(3), powers, heights and both energy normalizations. |
| [Finding](#finding) | [Rational mesh](../../claims/Yin_C_G0910_v15.md#mesh) | Integral leading block, compatible reduction and uniform accuracy in the trace interval. |
| [Finding](#finding) | [Root transfer](../../claims/Yin_C_G0910_v15.md#roots) | Signature, irreducibility, degree preservation, noncoincidence and all finite product errors. |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0910_v15.md#valuation) | Exact denominator and content, polynomial bounds, protected values and every larger order. |
| [Finding](#finding) | [Unbounded range](../../claims/Yin_C_G0910_v15.md#large) | Modified heights, nonzero forms, primitive summation, extracted radii and uniform tail. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0910_v15.md#energy) | Matched reflected moments, fixed powers, damping, cross terms, both cardinalities and full sums. |
| [Finding](#finding) | [Product consequences](../../claims/Yin_C_G0910_v15.md#consequences) | Powered single products, mixed and rotation floors and limits of the arithmetic conclusions. |
| [Finding](#finding) | [Individual evaluations](../../claims/Yin_C_G0910_v15.md#detection) | Separate degree-dependent integrality test and distinction from the fixed protected orders. |
| [Finding](#finding) | [G0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Arbitrary positive exponent divisor bound, primitive sum formula and reciprocal totient mean. |
| [Finding](#finding) | [G0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Prime product estimate (3) for the fixed least common multiple. |
| [Finding](#finding) | [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Opening fixed-ratio prime interval argument alone. |
| [Finding](#finding) | [G0926 v18](../../claims/Yin_C_G0926_v18.md#energy) | Reflected moments and smoothing for arbitrary finite lists only. |
| [Finding](#finding) | [G0910 v5 kernel](../../claims/Yin_C_G0910_v5.md#energy) | Sign and normalization for the circle interaction. |
| [Finding](#finding) | [G0910 v5 lift](../../claims/Yin_C_G0910_v5.md#arithmetic) | Negative quadratic discriminant at a compact real embedding. |
| [Finding](#finding) | [G0910 v10 prefix](../../claims/Yin_C_G0910_v10.md#interpolation) | Integral triangular transfer only. |
| [Finding](#finding) | [G0917 v2 primitive](../../claims/Yin_C_G0917_v2.md#angular) | Counting derivative and kernel coefficient conventions only. |
| [Finding](#finding) | [G0917 v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Linked grid definition, reduced integral cost and nonvanishing convention as context. |
| [Finding](#finding) | [Integral criterion](../../claims/Yin_C_G0917_v167.md#criterion) | Distinction between the integral sufficient condition and the rational tests only. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root sets, factorization, integral coefficients and value at one. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one with exponent three in the baseline matrix product. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Independent sign exponent and endpoint interpolation for conditional increments. |
| [Finding](#finding) | [Hayes characters](../literature/GS20/Yin_U001.md#hayes-characters) | Class size, primitive estimate and the omitted finite factors. |
| [Finding](#finding) | [Prescribed irreducibles](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | Every large trace degree, unit residue, possibly repeated modulus factors and varying leading block. |
| [Finding](#finding) | [Baker–Wüstholz](../literature/Wus02/Yin_U001.md#logarithmic-form) | Arguments, nonvanishing, field degree, constants and both modified heights. |
| [Finding](#finding) | [Smyth height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, leading coefficient and absolute height per degree. |
| [Finding](#finding) | [Smyth kernel](../literature/Smy08/Yin_U001.md#smy08-u001) | Finite Fejér expansion in section 4.1 with length equal to the sign list length. |
| [Finding](#finding) | [Upper cover and band](Yin_R_G1787_v1.md#finding) | Comparison after independent inspection of the original v177 proof and verification of the added source identification. |
| [Finding](#finding) | [Earlier grid transfer](Yin_R_G1773_v1.md#finding) | Unchanged v175 definitions and per-polynomial interpolation only. |
| [Finding](#finding) | [Earlier substitution](Yin_R_G1774_v1.md#finding) | Unchanged v176 radial values, inverse and order calculation only. |
| [Finding](#finding) | [Baseline review](Yin_R_G1662_v1.md#finding) | Comparison of the fixed v13 construction and use of the congruence and primitive sum source checks. |
| [Finding](#finding) | [Sampling review](Yin_R_G1663_v1.md#finding) | Comparison of the fixed v14 argument and source checks for the charts, change of variables and concentration. |
| [Finding](#finding) | [Arithmetic review](Yin_R_G1664_v1.md#finding) | Comparison of v13–v15 inputs, rational proof, external theorem scopes and unchanged consequences. |
| [Finding](#finding) | [Affine constant](Yin_R_G1751_v1.md#finding) | Numerical single-kernel estimate for the periodic affine interpolant. |
