---
author: Yin
---

# Independent whole-proof review of small and large critical values in G0917 v141

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [G0917 v141](../../claims/Yin_C_G0917_v141.md#statement) at its stated scope.**
I found no mathematical gap in (1)–(9), the consequences for real levels and uniform gaps, or the final range of powers.
Both signs work for the same selected trace.
For each sign the lower bound counts large absolute values at roots of the selected derivative factors taken together.
The signs of those large values are unrestricted, and there is no assertion of a separate lower bound for each factor.

At 2026-12-13T11:40 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in proof development or repair and received the fixed input and scope without proposer discussion or defense.
I read the statement, argument and necessary mathematical inputs and formed my findings before consulting prior project reviews.
I inspected all 284 lines of the working candidate, SHA-256 `8DF60C1D73B841A6822215204626279F96C2AD9B38CF1963347C7ED3ED10735F`, separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
This finding makes no adoption or Task decision.

### Powers, degree and normalization

Reciprocity and monicity give constant term one and inverse pairs.
A torsion root would force every conjugate to be torsion and the measure to vanish.
The coefficients of each full power product are integral symmetric polynomials in the original roots, and each pair contributes
\[
 (1-\beta^a z)(1-\beta^{-a}z)
       =z\big(z+z^{-1}-(\beta^a+\beta^{-a})\big).
\]
Thus the lift is monic reciprocal of degree \(2n\).
The recurrence \(D_0=2,\ D_1=X,\ D_{l+1}=XD_l-D_{l-1}\) for \(z^l+z^{-l}\) makes \(S_a\) integral and monic of degree \(n\).
Off the circle both members of every pair are real.
On the circle the pair is conjugate, so all traces are real.
Neither endpoint can occur since \(\beta^a=\pm1\) is impossible, giving \(|S_a(\pm2)|\ge1\).

If two powers coincide, transitivity sends the first base to an exterior conjugate and the second to another exterior conjugate with the same power.
Distinctness is preserved by the automorphism and odd powering is injective on the reals.
Equality of traces would mean equality of powers up to inversion, hence equality of the original inverse pairs for odd \(a\).
This proves simplicity, preserves the exterior count and places the exterior lift angles at \(0,\pi\).
The estimate imposes no extra restriction on the interior root angles in \((0,\pi)\).
For even powers only the full list with multiplicities is used in (5).

With probability arclength the linear factors have mean log modulus \(\log^+|\gamma|\) and coefficient \(-(\gamma^\flat)^k/(2k)\) against \(z^{-k}\) for \(k>0\).
Indeed the exterior factor has modulus \(|\gamma||1-z/\bar\gamma|\) on the circle, and at radius one the radial series converges in \(L^2\) by square summability, with the pointwise limit off the zero.
This also justifies finite signed combinations almost everywhere at common zeros or poles.
Consequently \(m(F_a)=a\mu\) and \(\|\log|F_a|\|_1=2A_a-a\mu\).
The variable \(\theta=2\pi t\) gives the same probability and Fourier signs in v134 and v140.

### Arithmetic and the linked bounds

In \(1+z\mathbb Z[[z]]\), divide \(F_1\) successively by \((1-z^l)^{e_l}\), where \(e_l\) is the negative of the current coefficient of \(z^l\).
Both signs of the exponent preserve integrality.
Comparing coefficients of \(-zF_1'/F_1\) gives \(\sum_\beta\beta^k=\sum_{d\mid k}d e_d\), hence \(f_k=e_k\) by inversion at every index regardless of degree or exterior count.
The reflected coefficients are real by conjugation and reflection commutes with powers.
For \(x_k=-2\widehat H_j(k)/j\) each summand in the inversion at \(k\) has weight \(\mu_{\rm M}(d)\mu_{\rm M}(\ell)/(jk)\) on \(s_{jk/(d\ell)}\).
The prime factors of a squarefree divisor of \(jk\) that divide \(j\) determine \(\ell\) uniquely, leaving exactly \(d\mid k,\ (d,j)=1\).
This proves equality with \(y_{jk}\), including \(j=1\).

For [the corrections](../../claims/Yin_C_G0917_v141.md#corrections), cancel common factors or invert the factorization of \(1-z^s\) with order-one factor \(1-z\).
The finite integral exponents may be signed.
At \(k=bsd\), harmonic \(d\) of a binomial of exponent \(e\) contributes \(e/(bd)\) because the scaling is \((j/b)/j\).
In the inversion at \(k\) the term for \(q\mid d,\ (q,j)=1\) has harmonic \(d/q\), so its extra factor \(q\) cancels \(1/q\).
The remaining Möbius sum kills the term unless every prime of \(d\) divides \(j\).
Then \(bd\mid k\) is supported on those primes, hence divides \(k_{\mathcal Q}\) of v134 even with common prime factors of \(b,d\).
This gives its full congruence for all independent rows, including empty rows.
The real constant changes no positive moment.

For either logarithm \(H\), dividing any measure admissible for \(\mathcal P_M(H)\) by \(j\) gives moments \(kx_k\) at **every** \(1\le k\le M\).
In particular the measure covers \(4\nmid k,\ (k,j)=(2,j)\) for either parity of \(j\).
For a smooth compactly supported cutoff equal to one on \([-1,1]\), the symbol \(u\chi(u)\) sampled at \(k/M\) has absolute sum \(O(M)\) and absolute second differences summing to \(O(1/M)\).
Thus the kernel is \(O(\min(M,1/(M\|t\|^2)))\), using distance to the nearest integer, so its integral in absolute value is \(O(1)\) by splitting at \(1/M\).
Convolution times \(-2M\) therefore supplies a measure of variation \(O(M\|H\|_1)\) for every \(M\ge1\).
Taking the infimum gives
\[
 jt_0L\ll_{M_0}\mathcal P_M(H)\ll M\|H\|_1\le 2t_0\|H\|_1 .
\]
This proves the first bound of (5) uniformly even after correction.
Only the uncorrected sum and the triangle inequality give the second bound here.
The argument uses the coefficient and kernel calculations of v120, v122 and v130 independently of their more restrictive interpolation theorems.

### The interpolation premise

I checked [v134](../../claims/Yin_C_G0917_v134.md#statement) through line 269 against the original list, with no restriction on its length, the number of real exterior entries, their two signs or the interior radii.
The first 14,468 bytes have SHA-256 `43752F53AEDA60AF45AD8FC199AED490C5C4360AB9018FFA638170F599CEFD7C`, matching [R1730](Yin_R_G1730_v1.md#finding) selected in [the v134 decision](../../claims/Yin_C_G0917_v134.md#decision-real-prime-rectangle).
I used that independent coverage for the unchanged interpolation theorem and checked the following points in its proof.

Write \(B=Gt_0\) temporarily, with \(G=jg\).
Throughout (1), \(L_0\le e^{L/2}\) and \(L\ge2\log L_0\to\infty\).
The strictly increasing crossing function of v134 is at most \(2M_0 e^{-7L/4}\) at \(Gt=L/4\) and at least \(9e^{2L_0-2L}/64\) at \(Gt=4L_0\) from a maximal label.
These bracket \(e^{-21L/16}\), so \(M=\lfloor2t_0\rfloor\) is positive and the use of \(M\le2t_0\) loses no degree factor.
At \(2rs\) with distinct primes avoiding \(2j\), the parity of \(2jrs/d\) is that of \(2j/d\) for \(d\mid2j\) and odd primes \(r,s\).
The main sign is positive for both exterior rays.
Pairing the two integration signs and rescaling bounds the relative derivative errors of orders two through four by \(\sum_{d\ge2}d^{-3}\le1/4\).
This gives the curvature and its two monotonicity properties.

For the two rectangles of v134, \(\min(R,S)/L_0\to\infty\), making the omitted divisors in its (5) negligible even with \(1+\log(2j)\) in the numerator.
The exponential decay margins of \(BY_s/S,BY_r/R\), apart from powers of \(L\), are respectively \((0.18,0.05)\) and \((0.005,0.015)\).
At \(X=S,R/2\) the lengths lie strictly between \(X^{1/6}\) and \(X^{0.99}\) eventually, since \(\log S/L=a+o(1)\) and \(\log(R/2)/L\) lies between \(1/2-o(1)\) and \(7/8+o(1)\).
[GM26, Corollary 1.4](../literature/GM26/Yin_U001.md#most-starts) with \(\epsilon=1/30\) gives at least \(y/(2\log X)\) primes for all but \(o(X)\) integer starts at the chosen length on each scale.
Excluded primes cost at most \((y+1)\log(2j)/\log X\) incidences, so a loss above \(y/(4\log X)\) costs only \(O(\log(2j))=o(X)\) starts.
Pulling the exceptional unit cells back under \(z\mapsto RS/z\) costs \(o(R)O(S/R)=o(S)\) length.
The simultaneous choice and floors therefore give \(G|2rs-t_0|=o(1)\) on the rectangle and every required index lies through \(M\).

The mixed linear twist disappears on differentiating the off-diagonal phase twice.
For \(s>s'\), increasing positive second and third derivatives and positive fourth derivative give nondecreasing curvature between constant multiples of \(S e^{-21L/16}\) and \(S^2 e^{-21L/16}\).
On a dyadic piece \([\lambda,2\lambda]\) of curvature and length \(V\), the increment spacing is between \(\lambda\) and \(2\lambda\).
The \(O(1+V\lambda)\) possible integer crossings each cost \(O(\lambda^{-1/2})\) by counting near increments and telescoping away from distance \(\sqrt\lambda\).
After summation over \(O(L)\) pieces and division by the row length, the bounds \(O(S e^{-21L/32}+L Y_r^{-1}S^{-1/2} e^{21L/32})\) have positive exponent margins \((5/32,7/160)\) and \((1/32,13/800)\) in the two regimes.
The diagonal costs \(O(1/Y_s)\) in the squared estimate, leaving exponential decay after taking the square root.

For distinct selected primes the denominator at \(2rs\) divides two.
The four indices \(2rs/b,2r/b,2s/b,2/b\) for \(b\mid2,\ (b,j)=1\) all meet the required valuation conditions.
The signs \(+,-,-,+\) with prefactor \(\mu_{\rm M}(b)/(rs)\) give \(Z-2y_{2jrs}\in\mathbb Z\), so \(2F(2rs)+Z\) is integral up to \(o(1)\) in v134's notation.
Variation \(o(t_0 L)\) would cost \(o(L)\) after division by \(RS=t_0/2\).
The exponential series then costs \(\exp(o(L))\) since separate weights and mixed characters multiply within the same class.
This contradicts prime density \(\gg L^{-2}\) using the exponential bound, even after the real diagonal of density at most \(1/\max(|\mathcal I|,|\mathcal J|)\).
No hypothesis relating the cutoff to the trace degree \(n\) is needed.

### The angular premise and both signs

I checked [v140](../../claims/Yin_C_G0917_v140.md#statement), lines 1–301, SHA-256 `158BF1FE472DF86F9D7DCD0FCC1356E2ABD3A03CB65CA9B12C2FB6AC0F149C74`, directly through its component and count estimates.
For a real monic polynomial of degree \(n\ge1\) with simple real roots and \(|Q(\pm2)|\ge1\), the logarithm has level \(-t\) at both ends of each strict component, including any semicircle endpoint.
Strict concavity in the trace coordinate between roots excludes rootless components and additional extrema in the two end segments.
Each intervening gap contains exactly one simple derivative root by interlacing and degree.
Hence \(k\) roots in a component give \(k-1\) consecutive alternating extrema, at least \(\lfloor(k-1)/2\rfloor\ge k/4\) of each sign for \(k\ge4\).

In the rescaled cosine coordinate the chord deficit from roots outside the component is nonpositive.
For an interior root \(q\), the arithmetic mean bound on \(q^{1-x}(1-q)^x\) gives the excess \(2\min(x,q)(1-\max(x,q))\) over \(|x-q|\).
The resulting upper logarithm integrates uniformly against \(dx/x\) by setting \(v=x/q\), with bounded integrand at zero, a logarithmic singularity at one and \(O(v^{-2})\) tail.
Reflection treats \(dx/(1-x)\).
Concavity of sine on the semicircle gives the stated factor two in passing to angular distance on the respective halves.
This proves both estimates of v140 (3) even next to \(0,\pi\).

In the circle identity each neutral lift contributes an atom of mass \(1/2\), and each exterior pair contributes one Poisson density centered at its real ray.
The two subtracted measures have combined mass \(n\), and applying the multiplier \(|l|\) to the nonzero log coefficients gives exactly v140 (4).
For \(b_0=C_0\sqrt{m/n}\le1/16\) the middle half of each retained interval lies at distance at least \(b_0/2\) from the endpoints.
The bound \(O(m/\operatorname{dist}^2)\) therefore gives density at most \(n/2\) there for large absolute \(C_0\).
At \(m=0\) the exterior density vanishes, and for \(b_0>1/16\) the trivial \(A\le2n\log2+m\) suffices.
No separation assumption is imposed on the neutral angles.

The symmetric difference formula has multiplier \(|l|\) since the squared geometric sum integrates to \(\pi|l|\) over \([0,\pi]\).
It gives the sign off the support and the bounds \(O(1/w_I)\) near the bump and \(O(w_I/\operatorname{dist}^2)\) far away.
Testing with \(f+t\), the nonnegative part contributes at most zero and the atom cost is at most \(k_I/2\).
This gives v140 (7).
For a column the disjoint off-diagonal kernels sum to \(O(1/\operatorname{dist}(y,\partial J))\) by integrating inverse squared circular distance outside \(J\).
The diagonal obeys the same bound.
For a row, with \(D=w_I+\operatorname{dist}(I,J)\), intervals of length at most \(D\) have comparable kernel values.
For longer ones the weighted integral divided by \(k_J\) is \(O(w_I/D)\) by the distance estimate in (3), while the closest segment of length \(D\) has kernel integral at least \(w_I/(4D)\).
The diagonal follows from the unweighted estimate.
These two bounds prove the row and column summability and hence (8) by charging columns below \(q\) to rows with \(k_I\ge q\).
Reflection cancels on both sides.

For the omitted strips, the nonnegative trigonometric kernel of order \(D\) has mass one, height \(\gg D\) within \(1/D\) and \(\|\Lambda H_D\|_\infty=O(D^2)\).
Thus (4) and \(\|f\|_1=2A-m\) bound the near count by \(O(n/D+DA)\), giving (10) with \(D=\lfloor1/\max(x,\sqrt{A/n})\rfloor\) when the maximum is at most \(1/2\) and the trivial count otherwise.
Comparison with \(|Q(2)|\) costs \(O(b_0)\) per neutral angle within \(4b_0\) by integrating the scaled logarithm.
For larger \(\varphi\) the subtracted fraction is at most \(1/(4\cos^2 b_0)<1\), with integral \(O(b_0^3/\varphi^2)\).
Summing dyadically with (10), adding \(O(nb_0^3)\) for opposite exterior traces and reflecting gives \(O(nb_0^2+b_0\sqrt{nA})=O(m+\sqrt{mA})\).

Summing (8) for \(q\ge K\) with \(K-1\) extra copies at \(K\) gives weight \(k_I\) on widths and \(k_J^2\) on counts.
For the signed bounds the layer integral has factor \(1/\pi\) by symmetry and nonnegativity permits integration in either order.
Strict sublevels split at equality.
The first components below count \(K\) along the root branches are disjoint after removing duplicates, by nesting.
Their descendant widths integrate to \(O(k_Iw_I)\) each, costing \(O(K)\) altogether.
Larger components have at least \(k_J/4\) extrema of each sign and lie in a qualifying component at \(h\).
Each extremum contributes for a length of levels at most \(-\log|Q(\xi)|-h\).
This yields the bound \(4E_\sigma\) separately for both signs.
Absorbing the endpoint term by \(C'\sqrt{mA}\le A/2+(C')^2m/2\) gives v140 (1) with an absolute constant \(C\ge1\).

### Selection, constants and level consequences

Write the uncorrected first bound in (5) as \(\|H_j\|_1\ge d_0 jL\) with \(d_0>0\) depending only on \(M_0\).
Then \(\sum A_{j/\ell}\ge d_0 jL/2\).
There is one term for \(j=1\), and the two terms for \(p^r\) come from the difference at \(j,j/p\), so either maximizer in a tie works.
With \(b=d_0/4\) this gives \(A_a\ge bT\) and \(a\mu/A_a\le M_0/(bL)\to0\).

For [the composite choice](../../claims/Yin_C_G0917_v141.md#composite) the weights \(T_*+aL/J\) sum to \(2jL\).
Thus a single index has \(A_a\ge b(T_*+aL/J)\), establishing the two lower bounds together.
Here \(D\le j\) gives \(T_*\ge L\), and \(a\mu/A_a\le\mu J/(bL)\).
The smallness condition follows for bounded \(\omega(j)\) since \(J\le D\).
For \(x=\log(3j)\) the [modulus-one estimate](../../claims/Yin_C_G0917_v123.md#means) with error exponent three gives \(\sum_{p\le x}1/p=\log\log(3x)+O(1)\) by partial summation, since \(\int_2^\infty dt/(t\log^3t)<\infty\).
Bounded \(x\ge1\) is absorbed in the constant.
Larger prime divisors contribute at most \(\log j/(x\log2)\).
Thus \(J=\prod_{p\mid j}(1+1/p)\ll\log(3x)\ll L\) by \(x\le L_0+\log3\) and (1), sufficient whenever \(\mu\to0\).

Use \(B=T\) or \(T_*\) in the corresponding case and choose \(0<\tau\le b/(8C)\).
Then \(h+K\le2\tau B+1\le A_a/(4C)+1\), \(K\ge4\) eventually and \(a\mu+1\le A_a/(4C)\) eventually.
Applying v140 with \(m=a\mu\) gives the minimum in (3) at least \(nA_a/(2C)\).
Each sign occurs at least \(\sum k_I/4\ge\sqrt{R_a}/4\) times in the selected intervals.
One can therefore take \(c=\min\{1/(2C),1/(4\sqrt{2C})\}\).
At \(j=1\), \(B=L_0\) and \(e^{-h}=g^\tau\), so \(A_1\ge bL_0\) gives \(\gg\sqrt{nL_0}\) extrema of each sign strictly below this magnitude.
Each lies in a run of at least \(K-1=\lceil\tau L_0\rceil-1\) consecutive alternating extrema satisfying the same bound.

If a class in [the gap criteria](../../claims/Yin_C_G0917_v141.md#gap) had infimum zero, then \(g\le\mu\to0\) along a sequence with \(M_0=1\) eventually.
Enlargement to level one and \(K=1\) preserves all counted points, adds \(h\) to each old loss and can only increase the sum of squares under mergers.
The lower bounds divided by \(\sqrt n\) or \(n\) diverge even for a varying choice of sign.
Now let \(b>0\) denote the magnitude of the shifted level.
For \(\sigma b\), each bounded gap of that sign supplies two real intersections until its extremum is exceeded, with a double root at equality.
Each compatible outer ray always supplies one.
Counting from a sufficiently small level with \(n\) simple real intersections shows the exact loss of two per strictly exceeded extremum, including gaps outside the compact interval.
This verifies the extension of the level count to either sign, all real \(b\ge e^{-h}\) and multiplicities, even for coincident critical values.

### Transfer to large values within the selected factors

I checked [the general transfer](../../claims/Yin_C_G0917_v141.md#transfer) for every monic integral \(Q\) under v140 and (7), with \(h\ge0,\ K\ge1\).
Here the signed loss is assumed, so the restriction \(K\ge4\) for proving that loss is unnecessary.
All \(n-1\) derivative roots are simple, real and disjoint from the roots of \(Q\).
The primitive irreducible integral factors of \(Q'\) with positive leading coefficients therefore occur once and their leading coefficients multiply to \(n/\operatorname{cont}(Q')\).
For a subcollection the product is at most \(n\).
The absolute resultant is also \(\prod_{Q(x)=0}|V(x)|\) by monicity, a nonzero integer by symmetry before taking absolute values.
Computing it in the opposite order gives \(b_V^n\prod_{V(y)=0}|Q(y)|\).
Thus the sum of positive logs in that factor is at least its full negative loss minus \(n\log b_V\).
Each selected point contributes at least its loss in \(E_\sigma\), proving (8) with a single \(n\log n\) cost.
Neither a monic derivative factor nor irreducibility of \(Q\) is needed.

For \(r=e^{-v}\) and \(|w|\le1\), subtracting \(r|1-w|^2\) from \(|1-rw|^2\) gives \((1-r)(1-r|w|^2)\).
This costs at most \(v/2\) per reflected linear factor in bounding its boundary log above by its Poisson mean plus the error.
The radial coefficient formula gives that mean also at unit bases, with the reflection constant unchanged.
Since \(\|P_v\|_\infty=1+2/(e^v-1)\le1+2/v\), the total bound is \((1+2/v)A+nv\).
Under (7), \(A\to\infty\) and \(A\le2n\log2+m\le4n\log2\) eventually.
Taking \(v=\sqrt{A/n}\) gives \(\log\|W\|_\infty\le A+3\sqrt{nA}\le5\sqrt{nA}\).
The supremum is at least one since \(W(0)=1\).

For each \(|y|\ge2\), the lift of modulus \(e^{-u(y)}\) gives \(\log^+|Q(y)|\le nu(y)+\log\|W\|_\infty\) by the disk maximum principle.
The right root of a gap containing \(y\ge2\) lies strictly above two, and the left root for \(y\le-2\) lies strictly below minus two.
These choices are injective by interlacing, including \(y=\pm2\), and their depths dominate \(u(y)\).
The discarded cost is at most \(nm+5s\sqrt{nA}=o(nA)\).
Together with \(n\log n=o(nA)\), this leaves a sum of positive logarithms of at least \(c_1nA/2\) in \((-2,2)\).
There are fewer than \(n\) points, so removing logs below \(c_1 A/4\) still leaves \(c_1nA/4\).
One can take \(c_2=c_1/4\), with at least \((c_1/20)\sqrt{nA}\) retained points by (9).
Factors common to the two signs may be reused in their separate estimates.

### Original exterior count, power range and limitations

For [C901 v46 (3)](../../claims/Yin_C_G0901_v46.md#rays) the original minimal polynomial has degree \(d=2n\), constant term one, distinct roots and nonzero integral discriminant.
In [the reflected product](../../claims/Yin_C_G0901_v36.md#arch) the ordered off-diagonal radial cost is \(2(d-1)\mu\).
Smoothing at \(\rho=1-1/d\) adds at most \(d(d-1)\log(2/(1+\rho))=O(d)\), and the diagonal adds at most \(d\log d\).
Expanding the logarithm gives energy \(O(d(\mu+\log(2d)))\) for the reflected sums with weights \(\rho^k/k\).
The nonnegative harmonic Fejér test of order \(N=\lfloor\sqrt d\rfloor\) on a rotated ray has height at least \(N/e\) on retained radii.
At most \(2\mu N\) labels are lost by the unit norm, and Cauchy–Schwarz costs \(O(N\sqrt{d(\mu+\log(2d))})\) before division by the height, since \(\rho^{-k}\le4\) through \(N\).
The two rays therefore give \(s\ll_{M_0}\sqrt{n\log(2n)}\) at every selected odd power, with the original \(\mu\) throughout.
This arithmetic estimate is distinct from the direct trigonometric test in v140 for a general real \(Q\).

Thus \(T/\log(2n)\to\infty\) gives both \(\log(2n)=o(A_a)\) and \(s=o(\sqrt{nA_a})\).
Together with (2)–(3) this proves (4) for each sign, including the sum assertion.
For (6) the transfer requires \(\mu J=o(L)\) **and** \(T_*/\log(2n)\to\infty\).
Neither the real-rooted transfer alone nor the choice by weights supplies those hypotheses.

The largest admissible power of three is at most \(1/(gL_0^2)\) and eventually strictly above \(1/(3gL_0^2)\), giving exactly the indicated half-open interval for \(L\) and the displayed order of \(T\).
The bounds \(A_1\gg L_0\) and \(A_1\le 2n\log2+\mu\) force \(n\to\infty\).
For \(X=\log(2n)\) the last ratio condition gives \(g\le M_0 X^{-1-\eta}\).
The derivative of \(x\log^2(1/x)\) is \(\log(1/x)(\log(1/x)-2)>0\) on the cited interval, so \(g L_0^2 X=O_{M_0,\eta}(X^{-\eta}\log^2 X)=o(1)\).
This suffices for \(g L_0^2 X=o(\log L_0)\), equivalently \(T/X\to\infty\) for this choice.
An \(o(nT)\) upper bound for one sign at each of the two powers would include the chosen power and contradict its \(\gg nA_a\) lower bound.
No such upper bound, existence of a shrinking sequence, extension to nonreal exterior roots or resolution of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) follows.

### Source completeness and prior coverage

I found the evidence sufficient at the actual uses, with no unresolved external premise or circular reliance.
I accepted the following statements at the indicated scopes after checking the retained source passages.
I did not audit the original external proofs in full or perform proof-assistant verification.

* [Guth and Maynard, arXiv:2405.20552v2, Corollary 1.4, p. 3](../../literature/pdf/GM26--arxiv-v2.pdf#page=3) gives the almost-all bound for one length per scale.
  The error relative to \(y/\log x\) tends to zero uniformly over the nonexceptional integer starts in \([X,2X]\).
  [Kedlaya, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) applies with modulus and residue one, \(A=3,\epsilon=1\).
  Neither use requires an effective threshold.
* [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) supplies the Haar probability convention and [Hay59, Part I, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) confirms the mean at radius one with center value one and boundary roots allowed.
  Neither the normalized height wording nor the defective general display is used.
  [ABR01, pp. 12, 14–15](../literature/ABR01/readme.md#selected-poisson-attribution) gives the disk kernel and mass.
  Its [Corollary 1.9, p. 7](../../literature/pdf/ABR01.pdf#page=15) applies to rotated real parts of \(W\) continuous on the closed disk.
  The log singularities in the Poisson step are handled by the coefficient calculation above.
* In J. S. Milne, *Fields and Galois Theory*, the retained Kea Books 2022 edition, I checked [Proposition 1.13, pp. 7–8](../../literature/pdf/Mil22.pdf#page=17) for passage to integral factors, [Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) for transitivity in characteristic zero, [Propositions 4.35–4.36, pp. 72–73](../../literature/pdf/Mil22.pdf#page=82) for both orders of the resultant and the discriminant, and [Theorem 5.36, p. 100](../../literature/pdf/Mil22.pdf#page=110) over \(\mathbb Z\) for symmetric polynomials.
  Primitive factors have primitive product since reduction modulo each prime preserves a nonzero product.

After my direct checks I compared [R1730](Yin_R_G1730_v1.md#finding) and [R1731](Yin_R_G1731_v1.md#finding) on v134 and [R1739](Yin_R_G1739_v1.md#finding) on v140.
The [v140 decision](../../claims/Yin_C_G0917_v140.md#decision-both-critical-signs) appended during this review selects R1739 and preserves the 15,763 proof bytes identified above.
For attribution of the local Euler transform and second derivative argument I used the inspections in [R1501](Yin_R_G1501_v1.md#finding) of BGW21 v4, §2.2, (2) and Lemma 2.6, and GK91, Theorem 2.2, p. 8, with curvature ratio two on each piece.
For the angular integration I used R1739's source checks for the finite Fejér identity, interlacing and nonnegative iterated integrals.

The relevant calculations agree with [R1522](Yin_R_G1522_v1.md#finding) and [R1709](Yin_R_G1709_v1.md#finding) on integral exponents, [R1383](Yin_R_G1383_v1.md#finding) and [R1713](Yin_R_G1713_v1.md#finding) on signed coordinates and divisor rows, [R1728](Yin_R_G1728_v1.md#finding) on (5)–(6) of v130 and [R1720](Yin_R_G1720_v1.md#finding) on the prime estimate.
The current proof prefixes of v120 and v123 differ in digest from the original R1709 and R1720 inputs.
I checked the current recursion and prime sum directly, using those reviews for comparison only.
I compared [R562 v1093](Yin_R_G0562_v1093.md#finding) and [v1103](Yin_R_G0562_v1103.md#finding) on the energy and ray estimates, [v125](Yin_R_G0562_v125.md#subcritical-salem-trace-levels) on real intersections and [v1861](Yin_R_G0562_v1861.md#finding) on derivative factors.
From the two Salem applications I used only the local counting and resultant arguments.
I checked the new selection and transfer in v141 itself.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v141 statement](../../claims/Yin_C_G0917_v141.md#statement) | Entire statement (1)–(4), all quantifiers, ties, both signs, strict runs, aggregate factor conclusion and limits. |
| [Finding](#finding) | [v141 powers](../../claims/Yin_C_G0917_v141.md#powers) | Full power products, multiplicities, integrality, odd injectivity, degree, endpoint values and trace angles. |
| [Finding](#finding) | [v141 boundary integrals](../../claims/Yin_C_G0917_v141.md#boundary) | All of (5), even indices, normalization, cutoff, inversion, selection, (2)–(3), rounding and counts. |
| [Finding](#finding) | [v141 corrections](../../claims/Yin_C_G0917_v141.md#corrections) | Arbitrary real shift and independent integral rows at every divisor, with full prime valuations. |
| [Finding](#finding) | [v141 gaps](../../claims/Yin_C_G0917_v141.md#gap) | All three uniform criteria and both real levels for original and selected traces, including equality and multiplicities. |
| [Finding](#finding) | [v141 composite indices](../../claims/Yin_C_G0917_v141.md#composite) | Simultaneous (6), both regimes for the divisor sum, loss condition, counts and extra transfer hypothesis. |
| [Finding](#finding) | [v141 transfer](../../claims/Yin_C_G0917_v141.md#transfer) | General (7)–(9), factor allocation, supremum, endpoints, exterior costs, threshold, sum and count constants. |
| [Finding](#finding) | [v141 exterior count](../../claims/Yin_C_G0917_v141.md#many) | Original two rays, both applications of (7), power of three, many escaping pairs, conditional contradiction and remaining scope. |
| [Finding](#finding) | [v134 statement](../../claims/Yin_C_G0917_v134.md#statement) | Real exterior entries, bounded total depth, all integer indices in range, unrestricted degree and prescribed moment classes. |
| [Finding](#finding) | [v134 scale](../../claims/Yin_C_G0917_v134.md#scale) | Crossing, cutoff, reflected convention, congruence, Fourier normalization and total variation in (1)–(3). |
| [Finding](#finding) | [v134 phase](../../claims/Yin_C_G0917_v134.md#phase) | Bracketing, parity, omitted divisors and derivative signs for the interpolation premise. |
| [Finding](#finding) | [v134 rectangle](../../claims/Yin_C_G0917_v134.md#rectangle) | Both prime intervals, deletion, simultaneous starts, floors and endpoint margins. |
| [Finding](#finding) | [v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | Curvature pieces, real mixed twist, exponent margins and diagonal. |
| [Finding](#finding) | [v134 arithmetic](../../claims/Yin_C_G0917_v134.md#arithmetic) | Allowed divisor moments, valuation at two, sign of the phase, superposition and contradiction. |
| [Finding](#finding) | [v140 statement](../../claims/Yin_C_G0917_v140.md#statement) | Degree, simple real roots, endpoints, angular normalization, sublevel definitions, (1)–(2) and both counts. |
| [Finding](#finding) | [v140 components](../../claims/Yin_C_G0917_v140.md#components) | Chords, angular weights, endpoint contact and exact alternating gaps. |
| [Finding](#finding) | [v140 circle](../../claims/Yin_C_G0917_v140.md#circle) | Fourier pairing, exterior density, middle half and localization with the correct sign. |
| [Finding](#finding) | [v140 lengths](../../claims/Yin_C_G0917_v140.md#lengths) | Row and column sums and all root thresholds in (8). |
| [Finding](#finding) | [v140 endpoints](../../claims/Yin_C_G0917_v140.md#endpoints) | Fejér test, rounding, both endpoint strips and absorption cost. |
| [Finding](#finding) | [v140 integration](../../claims/Yin_C_G0917_v140.md#integration) | Squared counts, first small components, signed level durations and constants. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral coefficients in successive binomial division. |
| [Finding](#finding) | [v120 integral exponents](../../claims/Yin_C_G0917_v120.md#arithmetic) | Identification with the ordinary Möbius transform for the entire reversal. |
| [Finding](#finding) | [v122 products](../../claims/Yin_C_G0917_v122.md#products) | Only the reflected coefficient identity and the independent corrections in (7). |
| [Finding](#finding) | [v130 moments](../../claims/Yin_C_G0917_v130.md#moments) | Complex measures with all positive coefficients through the cutoff and their infimum. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | Equations (5)–(6), unit roots, reflection, Poisson coefficients and general multiplier bound. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed binomial expansion after cancellation, including order one. |
| [Finding](#finding) | [v123 prime estimates](../../claims/Yin_C_G0917_v123.md#means) | Reciprocal-prime sum by partial summation at modulus one. |
| [Finding](#finding) | [C345 v125 levels](../../claims/Yin_C_G0345_v125.md#factors) | Monotone branch count at critical equality and strict loss only. |
| [Finding](#finding) | [C904 v173 factors](../../claims/Yin_C_G0904_v173.md#derivative) | Primitive content and single-factor identity (3) for interlacing simple real roots. |
| [Finding](#finding) | [C901 v46 rays](../../claims/Yin_C_G0901_v46.md#rays) | Ray bound (3) on the original degree and measure, and the finite trigonometric kernel. |
| [Finding](#finding) | [C901 v36 energy](../../claims/Yin_C_G0901_v36.md#arch) | Reflected discriminant calculation for the full set of distinct conjugates. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength and total logarithmic measure with circle roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with center value one. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability kernel and its mass for positive radial depth. |
| [Finding](#finding) | [ABR01 maximum principle](../../literature/pdf/ABR01.pdf#page=15) | Corollary 1.9 for rotated real parts of a polynomial on the closed disk. |
| [Finding](#finding) | [GM26 U001](../literature/GM26/Yin_U001.md#most-starts) | Corollary 1.4, retained v2, p. 3, at both selected lengths with integer starts. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3, at modulus one with logarithmic error exponent three. |
| [Finding](#finding) | [Milne on factors](../../literature/pdf/Mil22.pdf#page=17) | Proposition 1.13 for factorization over the integers and rationals. |
| [Finding](#finding) | [Milne on conjugates](../../literature/pdf/Mil22.pdf#page=69) | Proposition 4.5 on the original separable irreducible polynomial. |
| [Finding](#finding) | [Milne on resultants](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35–4.36 on leading terms, order and discriminants. |
| [Finding](#finding) | [Milne on symmetry](../../literature/pdf/Mil22.pdf#page=110) | Theorem 5.36 over the integers for full powers and root products. |
