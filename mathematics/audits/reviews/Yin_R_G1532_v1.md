---
author: Yin
---

# Independent review of the positive-measure comparison at order four

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T21:17 UTC I found the [fixed G0345 v915 candidate](../../claims/Yin_C_G0345_v915.md) mathematically valid and recommend acceptance at its stated scope.
I reviewed lines 1–674, SHA-256 `8FE08A47B52888E4CE40D4D90E8F8C2D743AC8D9B723971D27216FE5D3168A55`.
I found no blocking proof or source gap.
I made no adoption or Task decision.

**With \(A(0)=1\), \(b>0\), \(u=\pm1\), and \(B\ne uz^b A\) as in the statement, the four total means cannot all tend to zero while \(b/J\to0\).**
In particular the proposed transfer supplies v914 (6) even for positive means with no upper bound on \(N/J\) and no condition \(N\sigma=o(1)\).
The proof uses the germ at zero, a continuous lift after filling, and a single bounded function for the whole interval of Fourier tests.
It requires neither an analytic lift of the actual map across the omitted-value preimages nor convergence in norm of an increasing matrix.

I was a separate Codex reviewer for Yin, outside proof development and repair.
I received the fixed input and the inspection instructions without proposer discussion, development summaries, defenses or prior verdicts on v915.
I formed my findings from the candidate, the dependency arguments and my calculations before consulting project findings on those arguments.
I then compared [R1529](Yin_R_G1529_v1.md#finding) and [R1531](Yin_R_G1531_v1.md#finding) for the unchanged prefix and late comparisons and the earlier source checks identified below.
I take the development credit as attribution in the supplied materials.
The following hashes specify the working inputs used for the two comparisons.

| Input | SHA-256 |
| --- | --- |
| [G0345 v913, lines 1–453](../../claims/Yin_C_G0345_v913.md#statement) | `7C3EA1C1133AC9818CCF2B9C29A7B2B722674B6AFB3741793E6CE96E2650B519` |
| [G0345 v914, lines 1–220](../../claims/Yin_C_G0345_v914.md#statement) | `3A38B6FBB50343616C839CB0B0A5B114738B1ACF404AC3C2EFAA1562BA557910` |
| [J0203 specification](../../computations/programs/Yin_J_G0203/readme.md) with the interpolation qualification | `F30417A656F577E5685E119C0A4A21D01AAC83097C44483F5B7BDB52599E1CF0` |
| [Stationary program](../../computations/programs/Yin_J_G0203/stationary.py) | `9087ACC42A5DB7159A0AA2529C71AE0131EB35A18D1876AF5341280AF091A828` |
| [Late program](../../computations/programs/Yin_J_G0203/late.py) | `89B85D8AAD0BF4908809D2670BB0EBB3B9D636DEF4499541FB0D308F9A7AC30B` |

### Starting data and the two earlier comparisons

I use \(m\) with probability arclength and the natural logarithm.
Every \(P_\zeta\) has value one at zero, so centered Jensen gives a nonnegative mean equal to its sum of interior log costs, with multiplicity and zero weight for circle zeros.
This proves the identity and bound for \(\sigma\), gives \(\sum d_a\le\sigma\) and \(|a|\ge e^{-\sigma}\), and gives \(\mathcal B(0)=e^{-\sigma}\) with the printed phases.
Vanishing of the maximum in the limit is equivalent to simultaneous vanishing of the four means.
Failure of the uniform implication yields (1) with both thresholds \(1/j\), and (1) violates any fixed positive thresholds eventually.
The exclusion of \(uz^b A\) ensures finite \(k\ge1\).
Division at the unit constant gives an integral series, and \(b\ge1\) forces \(J\to\infty\), \(k/J\to1\), \(k/(4b)\to\infty\).

I checked the following points in the [bounded-range premise](../../claims/Yin_C_G0345_v913.md#statement), using R1529's whole finding at the same mathematical input for its supporting chain.

* The stationary argument uses [v909's law](../../claims/Yin_C_G0345_v909.md#law) and [prefix bound](../../claims/Yin_C_G0345_v909.md#prefix).
  In [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) any two of three distinct fixed forms control the two coordinates.
  In the normalized mass contradiction each pair gives the same limiting maximum of harmonic functions in local \(L^1\), since the individual potential errors have norms bounded by a constant times the normalized zero counts.
  Two of the finite limits attain this maximum together on an open set and hence agree throughout, making the common maximum harmonic and contradicting the retained unit mass.
  The doubled cutoff in [v906](../../claims/Yin_C_G0345_v906.md#area) accounts for the factor 16, and the common factor contributes its zeros.
  The bad layer costs \((1+H_0)/(Jt)\) sum to \(O((1+H_0)/K)\) for \(Jt>K\), allowing absorption.
  The central exponentially small bound and \(Jt\ge S/4\) on the surviving outer layers give the upper limit \(O(1/S)\) at fixed large \(S\).
  The rectangle loss is \(O(\mu L^2)\), with \(L\) increasing sufficiently slowly, and the additional dyadic loss is \(O(S_0^{-1/2})\).
  At ratio zero one exhausts regular arcs of the uniform center.
  These estimates and the original phase law apply at four independently of the large-order exclusions and of the positive-ratio test in v907.
* The [cleared prefix estimate](../../claims/Yin_C_G0345_v907.md#laws) uses vanishing to order \(b+l\), followed by division on the good angles and the factor \(e^{bs/J}\).
  The stationary lift and shifted delay estimate then bound the remainder uniformly by \(O(e^{-\lambda s})\) for the given bounded prefix.
  In v909 (8) the lower prefix is subtracted before extraction and the divided rows are bounded at fixed \(s\).
  The radial bound gives squared error \(O(1/s)\) for the denominator row relative to one in the limit.
  Thus the scaled replacement costs \(O(s^{-1/2})\), taking the input limit first.
  Bessel for distinct original phases bounds the number of occupied terms on each enlarged fixed range, and successive extraction bounds their integer sizes.
  Neither estimate is needed uniformly in the range.
* In v913 (5) the extra two units of normalized length and the finite gap above the chosen cutoff suffice for a strictly later error.
  The vertical averages isolate each frequency, since the horizontal edges cost \(O(1/T')\) at fixed right edge and the shifted remainder decays there.
  Normality and omission force convergence of the centered covering maps to the limiting puncture on compact subdisks, so the positive-frequency amplitudes vanish as \(x\to1\).
  Testing against every fixed power of \(x=\eta_{4b}\) preserves conditional orthogonality between groups with no eventually fixed displacement in multiples of \(4b\).
  This gives division by \(1-x\) groupwise and the even squared norm bound.
  A nonzero difference of norm squared below four must be a signed binomial with essential supremum two.
* For the arc calculation the Schwarzian in \(t\) is \(1/32+1/(8s^2)\).
  Reflection places the lift on a geodesic, and the adjacent ends are distinct by rotation and the radial limit.
  With \(p'=s/4\), the Wronskian at \(1/2\) is \(b_0\) after multiplication by \(p(1-p)\).
  Thus \(L=f/(2f')\) gives \(\ell=U(p)U(1-p)/(4b_0)\), and differentiation gives \(a\) in (7).
  The logarithmic solution has the subtraction sign for \(E\) since the forcing is \(U-2(1-p)U'\).
  Log convexity from the positive beta integral justifies both endpoint hulls.
  The mean bounds \(3.712<4\) and \(5.759<6\) limit \(C/(1-x)\) to at most three unit terms and force same-sign adjacency for three.
  The conditional root test at \(i\), cancellation at \(-1\), and the alignment and endpoint tests for third exponents \(3,4,5,6\) and all larger exponents leave only the two proposed binomials.
  At \(t=\pi/3\), \((1-x^2)^2/x^2=-3\), so the projected disk for the second binomial has center \(3\mathcal K\) and radius below \(0.035\).
  The indicated imaginary interval at real part \(-3/2\) misses every odd multiple of \(\sqrt3/2\) by more than that radius.
  This fixes \(c=\pm1\) and both original positions \(k,k+4b\).
* I checked the centered Schwarzian by substituting \(vY\) into \(8z^2/(1-z^4)^2\).
  The denominator before squaring reduces to \(1-6U_*^2+8rU_*^3+(1-4r^2)U_*^4\).
  The theta rows at \(j=0,1,-1,2\) give the stated coordinate through degree seven.
  For a first difference of order \(\lambda\), the response at delay \(\lambda-1\) has modulus \(|E_\lambda|/L\).
  Earlier integral orders cannot create the first nonintegral delay, even after the cubic change.
  The two-frequency test applies there, and at integer orders each common Schur step divides the response by \(1-|\sigma_i|^2\) and reduces the delay by one.
  Division by \(q\) on the half-plane uses [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay), whose quadrant damping gives the full norm after taking the exponential rate up to the delay.
  Seven steps suffice for all \(j\ge8\), including the constant response at eight.
* The bounds in v913 (14) are below two except at three.
  The restricted cubic second moment is at most \(3.715675<4\), and \(t=\pi/m\) excludes a binomial separation \(m\ge2\).
  In (15) the real shift is positive and \(b_3\le\ell-1/\ell<1\) on the indicated half arc.
  Zero conditional mean is impossible by the squared modulus, and the evaluations at \(\pi\) and \(\pi-\pi/(2|d|)\) leave only \(\Delta=-1\).
  In the fourth disk the factor \(\omega^{-3}\xi^{-4}\) leaves an Eisenstein integer after projection at \(2\pi/3\).
  The center exceeds the radius by more than \(0.01084\), and their sum is below one.
  Thus v913 supplies agreement through each fixed \(\lfloor MJ\rfloor\) under exactly the hypotheses here.

For the model the even and \(1-2j\) terms in the bilateral sum have fourth-root factors one and \(\zeta\) respectively, giving [v913 (4)](../../claims/Yin_C_G0345_v913.md#theta) with the minus sign on \(\zeta^2v^2T\).
The product factors are nonzero for \(0<|v|<1,\ 0<|T|<1\) because the base has modulus smaller than \(|v|\).
The axes follow from the series, and \(A_0\) itself is zero-free by its product.
In the specialization \(v=-uz^b,\ X=z^{4b},\ T=-cz^k\), multiplying a difference of quotients by \(v\) adds \(b\) to its order.
Consequently \(N/J\to\infty\) follows one fixed \(M\) at a time.
For each input, with \(K'=k+2b\), the two exponents are \(2K'j^2-kj\) and \(2K'j^2-(k+4b)j\).
The successive gaps from \(j\) to \(-j\) and from \(-j\) to \(j+1\) are \(2jk\) and \((2j+1)k\).
After clearing a putative rational denominator with nonzero constant, the earlier term of the positive \(j\) pair has a nonzero coefficient and cannot cancel for large \(j\).
This verifies [v914 (1)](../../claims/Yin_C_G0345_v914.md#disagreement), including finite \(N\) and a nonzero integer \(\Delta=[z^N]\bigl(F-F_0\bigr)\).

The ratio \(F\) after cancellation omits the punctures on \(\Omega\), since a hit at \(\zeta^{-1}\) forces \(P_\zeta=0\).
Poles map to the regular point infinity.
Counting every common zero in every form can only enlarge the deleted set or its cost.
If the multiset is empty, the normalized lift is already a disk contraction and the test below applies with \(D=1,\ \varphi(w)=w\).
A positive cost may even come solely from common factors.
The transfer needs no converse from a positive cost to a target hit.

### Heights, radial paths and the analytic majorant

At \(r_N=e^{-1/N}\) the imaginary parts in the theta substitution are \(y_0=(k+2b)/(2\pi N)\to0\) and \(0<y_1=b/(2\pi N)<y_0\).
The model base is the square of the Jacobi nome.
In the sine product the initial factor has modulus \(2e^{-\pi y_1}|\sin\pi Z|\), and removing the nome power costs \(e^{\pi y_0/4}\).
This gives exactly the common additive correction in lines 117–119.
Lattice translation multiplies the theta modulus by \(e^{\pi n^2 y_0+2\pi n y_1}\), canceled by the Gaussian.
Period translation changes only phase.
Inversion contributes \(|\tau|^{1/2}e^{-\pi\Im(Z^2/\tau)}\) to the transformed modulus, canceled by the height and the printed imaginary-part identity.
These checks also cover the sign of the transformed argument.

The primitive shortest denominator can be completed to determinant one.
Dividing the lattice by that denominator preserves normalized distance, and a real translation followed by the maximal-height test gives \(Y_*\ge\sqrt3/2\).
In the reduced rectangle the shifted factors \(1-a_j^\pm\) satisfy \(|a_j^\pm|\le e^{-(2j-1)\pi Y_*}\), so their absolute logarithmic costs sum uniformly.
The identity \(|\sin \pi Z'|^2=\sin^2(\pi\Re Z')+\sinh^2(\pi\Im Z')\) gives the lower bound by a constant times \(|Z'|\), which dominates \(\sqrt{Y_*}\delta_*\).
This verifies (5) for the absolute logarithm.

For \(Y_*>U\ge2\) the denominator index \(m=0\) is excluded eventually.
There are at most \(2/\sqrt{y_0U}\) possible nonzero \(m\), each with probability at most \(2\sqrt{y_0/U}\).
For \(\delta_*<\epsilon\) there are at most \(1+2\epsilon/\sqrt{y_0}\) possible integers and each costs at most \(2\epsilon\sqrt{y_0}\).
These are one-dimensional bounds at nonzero integer frequencies \(m(k+2b)\) and \(b-m(k+2b)\).
In particular no equidistribution in a growing dimension or independence is required.
The mean square of the four \(|1-\zeta F_0|\) is \(1+|F_0|^2\).
The resulting range bound on \(H_{\mathcal X}\), (5) and a union bound give an \(O(e^{-s})\) upper tail for \(\log H_{\mathcal X}(F_0)\) at large \(s\), sufficient for uniform integrability.
There is no need for a bounded mean of \(Y_*\).

For (6)–(7), after moving the evaluation point to zero let \(\delta=\min_a\delta_a\).
Inclusion and the embedded radius give a density ratio between one and \(1/\delta\).
The map \(z/(1+z)^2\) has derivative one at zero and takes the disk onto the plane cut from \(1/4\) to infinity.
Removing the radial slit \([d,1)\) moves the starting point of that cut to \(d/(1+d)^2\).
The dilation factor \(4d/(1+d)^2=1-((1-d)/(1+d))^2\) agrees with the reciprocal of [G0855 v2 (SC1)](../../claims/Yin_C_G0855_v2.md#argument) at \(r=1,\ e^v=1/d\).
Successive preimages move no closer to zero by Schwarz, and skipped points or repetitions only decrease the proposed lower product.
For \(\delta\ge1/2\) the logarithmic bound thus costs \(O(\sum(1-\delta_a)^2)\) and the ratio is at most two.
For \(\delta<1/2\) the term for the nearest point bounds the excess up to a factor four.

Writing \(d=d_a\), the far part after angular integration costs \(O(td^2/(t+d)^3)\) including the disk density, with integral \(O(d)\) by scaling \(t=du\).
The near part has \(t\asymp d\), \(|z-a|=O(d)\), and \(|1-\bar a z|\asymp d\).
Its \(O(1/|z-a|)\) bound is integrable with cost \(O(d)\) in polar product measure there.
Thus the nonnegative radial excess has \(L^1\) norm \(O(\sigma)\).
The discarded rays through points form a null set for each input.

For (8), writing \(s=\sinh(d_{\mathbb D}(U,V)/2)\) gives \(h=s/(1+\sqrt{1+s^2})\).
Differentiation in \(\log r\) for \(U=ru,\ V=rv\) gives the printed derivative of \(\log h\).
The lower bound one follows from \((1-|U||V|)^2-(1-|U|^2)(1-|V|^2)=(|U|-|V|)^2\) and the triangle inequality.
Integrating gives the factor \(r\).
The common automorphism at each step preserves contact order, and division by the variable reduces it by one.
Equality of the points is harmless.
An early boundary constant forces both divided maps equal, and at the final division simultaneous inward scaling suffices since the preceding multiplier has modulus less than one.

Composing with the source cover and taking the two based lifts preserves the order by local univalence.
The lifted radial length gives \(1-|w|=2/(1+e^{d_{\mathbb D}(0,w)})\gg N^{-1}e^{-\Delta_\theta}\).
Thus \(4\operatorname{arctanh}(\exp(-c_1e^{-\Delta_\theta}))=O(1+\Delta_\theta)\), giving (9) after projection.
This estimate does not identify sheets along different paths.

The [puncture argument in v905](../../claims/Yin_C_G0345_v905.md#cover) applies at four.
Winding about a puncture gives infinite order.
A nontrivial freely acting deck transformation cannot be elliptic, and a hyperbolic cyclic quotient would give a bounded annulus coordinate bounded away from zero with nonzero winding at a removable point.
The parabolic quotient coordinate vanishes simply by the generator condition.
In its upper half-plane logarithm the derivative has size comparable to \(1/d\) and the imaginary part to \(\log(1/d)\).
Hence the density is comparable to \(1/(d\log(1/d))\).
Near each cusp the maximizing singular term gives the same derivative bound for \(\log H_{\mathcal X}\), and the ratio logarithmic differential costs \(O(1/d)\).
Finite maxima on the remaining compact part are locally Lipschitz, including in \(1/y\) near infinity.
This proves (10).
The bound by the model logarithm plus \(C(1+\Delta_\theta)\) gives uniform integrability for the actual logarithm since the excess tends to zero in \(L^1\).

The pair ratios cancel the row denominators, including at a pole by a homogeneous chart.
Their logarithmic derivatives have only simple poles with signed multiplicities as residues.
The full Blaschke product removes every such pole, and \(R_{\zeta\tau}=1+O(z^N)\) gives the removable quotient by \(z^{N-1}\).
Since \(|\mathcal B|\le\delta\), multiplication compensates the density ratio without any dependence on the multiplicities.
On \(r_N\), \(\lambda_{\mathbb D}/N=O(1)\) and \(r_N^{1-N}\le e\).
The maximum of the positive logarithms in lines 308–316 is therefore bounded almost everywhere by a constant plus the two uniformly integrable height logarithms.
The holomorphic quotients also make the positive logarithm data continuous on this circle, using zero at a zero.

For \(T_*=(\sigma+1/N)^{-1/2}\), we have \(T_*\to\infty\), \(T_*/N\le N^{-1/2}\), \(T_*\sigma\le\sqrt{\sigma}\) and \(M=\sqrt{T_*}=o(T_*)\).
The excess measure above \(M\) has mass \(o(1)\) by uniform integrability.
Harmonic majorization on the radius \(r_N\) gives (11) for all pairs with this same measure.
Equivalently one can multiply each quotient by the exponential of minus the analytic completion of the majorant and use the boundary modulus bound.

### Cost of the cuts and localization of the remaining points

For shallow points \(N\sum d_a^2\le T_*\sigma\).
For deeper marked points, the first disjoint selection covers the discarded bases after tripling and covers their depths.
If the displayed dyadic mass threshold failed at every \(l\), the integral in (12) would be at most \(4c_2\eta N/(1-2^{-1/2})\), strictly below \(\eta N\) for \(c_2=1/32\).
At fixed \(l\), each second selection of original radius \(d\) accounts for disjoint original intervals of total length at most \(6\cdot2^l d\), each of radius at most \(d\).
The sum of their squared radii is at most \(3\cdot2^l d^2\).
This bound also holds when the enlarged arc wraps around the whole circle.
Charging the selected disjoint expanded arcs by their mass gives a summable \(O(\eta^{-1}2^{-l/2}\|\Lambda\|)\) after multiplication by \(N\), up to the fixed tripling cost.
Thus \(N\sum s_i^2=o(1)\), even with overlaps between cuts from different scales.

The cut complement is open, star-shaped and contains a neighborhood of zero.
The inverse quotient has a removable nonzero value \(1/\rho\) there.
At any boundary point inside the original disk, an angular window of radius equal to its depth lies in an expanded cut interval.
The Poisson mass on that window is bounded below independently of depth and \(\log(1/|z|)\le2s_i\).
At the outer circle the upper limit is nonpositive.
The boundary maximum principle and evaluation at zero therefore give \(0\le1-\rho\le-\log\rho\ll\sum s_i^2\).
This step needs no boundary extension theorem or separation between cuts.

For an unmarked \(a\) of depth \(d\), \(Nd>T_*\) places its half-depth disk strictly inside \(r_N\) with \(r_N-|z|\asymp d\).
The change of angle is \(O(d)\), giving (13) by the reverse of (12).
Within \(d/2\) of \(a\) each point mass contributes at least a constant times \(1/d\) to that test.
The resulting \(O(\eta Nd)\) terms have bounded mean supremum cost on the radii \([d/8,d/4]\) by scaling the integrable logarithm of the radial separation.
For the other terms, \(|z-b'|\ge |a-b'|/2\gg d+\operatorname{dist}(\arg b',\arg a)\) on these circles.
The identity for the squared denominator minus the squared numerator of a Blaschke factor gives exactly the half logarithm in lines 418–419.
This proves (14) with multiplicity.
Both constants precede the choice of \(\eta\), so a fixed choice makes both costs at most \(Nd/1000\).

On the separating circle \(m_0\log(1/|z|)\ge3d(N/100-1)/4\), strictly larger than that bound eventually.
The closure of the component of \(\{Q>1\}\) containing \(a\) is confined inside the separating circle by continuity and the strict level gap.
There are only finitely many selected components, all compactly contained after closure, and (15) follows.
This selection leaves all unmarked points inside, regardless of earlier cut intersections.
If none remain, the selected union is empty and the subsequent cutoff is identically one.

### Contours, branches and holes

The rational function \(\mathcal B/z^{m_0}\) has a pole at zero for late inputs and finitely many critical points.
On a regular level \(2<\xi<3\) it is finite and nonzero.
The level stays away from zero, the zeros and the unit circle.
Local inverse coordinates make it a smooth compact union of circles, finite by a finite cover by single-arc charts.
Each circle belongs to just one component of \(\{Q>1\}\).
The selected components have boundary at one, so \(K\) is compact with precisely the retained regular boundaries and all unmarked points in its interior.

For a contour in a selected disk, \(-\log|z|\le(5/4+o(1))d\), whence \(V\le3+0.015Nd\).
On its \(5d e^{-Nd/20}\) neighborhood the Blaschke derivative is \(O(1/d)\) by interior disks of radius comparable to \(d\).
The change relative to the contour lower bound is \(O(e^{3-0.035Nd})\), tending uniformly to zero.
Thus \(V\le0.03Nd\) there eventually and no form vanishes there.
The neighborhood has depth at least \(2d/3\) and stays in the half-depth disk.
After removing \(\mathcal B\) in (11), the exponent beyond the factor \(N\) is at most
\[
 -\tfrac23(N-1)d+M+0.001Nd+0.03Nd\le-Nd/2 .
\]
This proves (17).
A maximal separated set at spacing \(\lambda_0=d e^{-Nd/20}\) has at most \(C e^{0.1Nd}\) points.
Connectedness forces the intersection graph of the covering disks to be connected.
Joining centers along a simple path and adding endpoint segments stays in the neighborhood and costs at most \(Cd e^{0.1Nd}\).
The resulting variation of a continued logarithm is \(O(Nd e^{-0.4Nd})\) uniformly for \(Nd>T_*\).
Exponentiation proves (16) without summing errors over contours or assuming any global branch of this logarithm.

There is a genuine distinction between zero coordinate windings and contractibility in a four-punctured sphere.
The proof of [the loop assertion](../../claims/Yin_C_G0345_v915.md#topology) makes the needed additional argument.

* If the model loops collapse, a quotient of two forms nonvanishing at the limit tends uniformly to a finite nonzero constant.
  By (16) the actual quotient is a contour-dependent scalar times \(1+o(1)\).
  Even if the scalar tends to zero or infinity this gives spherical collapse along a subsequence.
  A regular limit gives a small disk.
  At a puncture use a quotient vanishing there.
  Its winding is the sum of the model winding, zero by disk omission, and the winding of the relative ratio, zero by (16) after division by one value.
  Within this single punctured coordinate disk that suffices.
* Otherwise compactness and two intermediate distances avoiding the punctures give two distinct regular model limits.
  If one actual limit were a puncture, the corresponding vanishing quotient would force the same second actual limit by (16).
  A quotient regular and nonzero there separates the two model limits, contradicting (16).
  Thus the two actual limits are regular, possibly including infinity.
  Dividing by the same coordinate, the limiting relative quotients define an invertible diagonal map taking the two distinct model points into the same projective line.
  Their images are distinct by invertibility, so the line is preserved.
  Its four coordinate intersections are fixed individually.
  This forces the identity on the line and then all diagonal entries equal by a regular point.
  Normalization makes them one.
  Applying (16) again gives uniform relative convergence to one, even at points tending to punctures.
  With one puncture at infinity, the difference from each finite puncture along the straight segment equals the model difference times a segment contained in a disk centered at one with radius less than one.
  This is a homotopy to the contractible model loop.

Either case contradicts a sequence of failing contours.
The proof only needs eventual contractibility, so no quantitative lower bound on the model diameter is being imposed.

Filling in the original disk is essential for the stated construction.
On a small regular band, local logarithms of \(\mathcal B/z^{m_0}\) give coordinates with real part \(-Q\).
Translation toward larger \(Q\) at fixed imaginary coordinate gives exactly the inward flow used in the proof.
The translations agree on overlaps since branches differ by constants in \(2\pi i\mathbb Z\).
Compactness permits a common short collar for a given input, and reversing translation gives uniqueness.
This works on inner boundaries as well as outer ones.
Using a null-homotopy on each disjoint collar with the same final value zero and setting the remaining part of \(K\) to zero is continuous.
No value in a complementary hole has to be changed.
Every hit outside \(K\) is among the marked points omitted from the domain of this extension.
Only now is the map restricted to \(\Omega_*\) and composed with \(\varphi\).
It thus has a single continuous based lift on the disk even if a cut splits a filled portion or removes it entirely.
Outside \(\varphi^{-1}(K)\) the lift is holomorphic by local inversion.
Near zero it is \(g\circ\varphi\) by uniqueness.
No agreement of separately chosen lifts around the removed points has been assumed.

### Energy, weights and all late coefficients

For a single Blaschke factor the denominator has mean log modulus zero and the numerator has mean \(\log\max(r,|a|)\), including the integrable equality case.
This gives (18).
On any layer meeting \(\mathcal U\), \(Nt>3T_*/8\) and \(t=o(1)\) uniformly.
In \(E_t\), \(Nt/200\le V\le2+4Nt/100\le6Nt\) eventually.
Integration of (18) on the enlargement gives \(O(t\sigma)\) and hence area \(O(\sigma/N)\) on \(E_t\).
The radial term has gradient \(m_0/|z|=O(N)\) there.

The concave truncation is constant near the finitely many singularities and smooth superharmonic elsewhere.
It agrees with \(V\) on the band.
For the compactly supported radial cutoff the two terms in the energy identity are bounded above by
\(8Nt\int u_t|\Delta\psi|\,dA\) and \(4Nt\int u_t|\Delta\psi|\,dA\), respectively.
The first uses \(-\Delta u_t\ge0\) before moving the Laplacian off \(u_t\).
The sum is \(O(Nt\cdot t^{-2}\cdot t\sigma)=O(N\sigma)\).
Combining the two gradients proves (19) on the whole indicated band.
The real derivative of \(\varphi\) scales lengths by \(|\varphi'|\) and area by \(|\varphi'|^2\), with multiplicity one.
Thus the energy on the preimage equals the energy on \(E_t\cap\Omega_*\).
Schwarz places that preimage in the outer annulus of width \(2t\), of area at most \(4\pi t\).
Cauchy–Schwarz gives (20), without a bound on the derivative of the inverse at any cut.

At a component boundary \(Q=1\), the cubic cutoff has value one and derivative zero.
The error from the constant side is \(O((Q-1)^2)\) and the gradients tend to zero even at a critical point of that level.
At each singularity of \(V\) and at zero the chosen cutoff is locally constant.
Since \(\xi>2\), it vanishes on an open neighborhood of all of \(K\).
Hence \(G\) is \(C^1\) throughout the disk, with no derivative of a merely continuous lift required.
Its modulus is bounded by one and it agrees with the transformed germ at zero.
The analytic weight has \(D(0)=e^{-300\sigma}\to1\).

For every \(-N\le j\le N\), including the negative indices, on the transition band with \(z=\varphi(w)\) we have
\[
 |D(w)|\,|w|^{-j-1}
 \le e^{-300Q(z)}|z|^{300m_0-N-1}
 \le e^{-Nt}.
\]
Indeed \(|w|^{-j-1}\le |w|^{-N-1}\le |z|^{-N-1}\), and \(300m_0-N-1\ge2N-301\ge N\) eventually.
The entire integral in (21) is bounded by a constant times
\(\sqrt{\sigma}\sum_{Nt>3T_*/8}\sqrt{Nt}\,e^{-Nt}\) over dyadic \(t\).
The sum is uniformly bounded, by geometric summation below one and exponential decay on doublings above one.
In particular even arbitrarily many deep layers and arbitrarily slow decay of \(\sigma\) are covered.

For \(h=G(w)w^{-j-1}\) on a closed annulus with positive inner radius, \(d(h\,dw)=2i\bar\partial h\,dA\).
With the inner circle subtracted and division by \(2\pi i\), the error has factor \(1/\pi\).
The inner integral gives exactly the germ coefficient, zero if \(j<0\).
The outer integral at \(R_N=e^{-1/N^2}\) gives \(R_N^{-j}\widehat f_N(j)\) for one and the same function \(f_N\).
Since \(|j|/N^2\le1/N\), removing that radial factor costs at most \(e^{1/N}-1\).
This verifies (3)–(4) uniformly through the actual \(N\), without an interchange of a boundary limit and an increasing coefficient index.

### Why the resulting comparison contradicts v914

The [normalized covering calculation](../../claims/Yin_C_G0345_v905.md#cover) through (4) applies at \(q=1/4\) by [v907](../../claims/Yin_C_G0345_v907.md#statement).
Here \(1/2-q>0\), \(2q<1\), and infinity is regular.
The Schwarzian double coefficients in \(x\) at zero, one and infinity are \(15/32,1/2,15/32\), fixing the simple terms.
The quotient \(x^q H_+/H_-\) solves the same Schwarzian problem, and rotation and the zero value leave only the scalar.
The limiting ratio of the divergent unnormalized integrals at one is one, fixing the scalar \(1/R\) with \(R=\Gamma(1+q)\Gamma(1/2-q)/(\Gamma(1-q)\Gamma(1/2+q))\).
No numerical bound restricted to \(n\ge7\) enters.
The inverse germ therefore changes the leading discrepancy to \(\Delta/R\), since higher powers acquire at least one further vanishing factor.

The bidisk omission gives a holomorphic lift zero along \(v=0\) by discreteness of the fiber.
Schwarz in \(v\) and rotation equivariance give the contraction \(\mathcal F(X,T)\) after division by \(v\).
Its germ in v914 (3) has real coefficients.
For \(h=4b\) each difference \(ha+kd\) after removing the initial shift \(b\) in the early block has contributions from \(hp+kl=ha+kd\), \(p,l\ge0\).
Since \(k/h\to\infty\), \(l>d\) is eventually impossible, \(l=d\) gives the displayed bidegree exactly when admissible, and each of the boundedly many smaller \(l\) forces \(p\to\infty\) when integral.
Parseval on smaller tori and passage up to radius one give square summability for the single bidisk contraction.
Thus even exact resonances have vanishing extra contribution.
The limit is \(-uD_\alpha M D_\alpha\), since \(\alpha^{j-j'}=\alpha^{j+j'}\).

Each [list in v914 (5)](../../claims/Yin_C_G0345_v914.md#compression) consists of 968 distinct nonnegative indices at most \(N\) eventually.
The first 484 are distinct within their grid by \(k/h\to\infty\), and the reflected part is disjoint by \(N/J\to\infty\).
Every output minus input is in the interval of (4).
The matrix of multiplication by \(f_N\) between the two orthonormal lists has norm at most one.
The error in operator norm is at most 968 times the maximum entry error, so this is precisely v914 (6).

For the transformed model the global disk contraction gives norm at most one.
Inserting \(D\) costs at most \(\sqrt{2(1-\Re D(0))}\) in Hardy norm.
Composition by \(\varphi\) is contractive on \(H^2\), with diagonal \(\rho^j\) in row \(j\) and remaining squared row norm at most \(1-\rho^{2j}\).
Thus for \(j=O(J)\) the change under composition tends uniformly to zero on the \(H^2\) unit ball by (3).
At \(N\) the difference has modulus \(|\Delta||D(0)|\rho^N/R\ge 1/R-o(1)\) because \(1-\rho^N\le N(1-\rho)\).
This lower bound does not require bounded \(\Delta\).

In [v914 (8)](../../claims/Yin_C_G0345_v914.md#matrix) the upper right indices are negative, the lower right ones transpose the upper left, and only the lower left entry at \(N-0-0\) can differ.
For real \(p\) with \(p_{00}=1\) and \(y=A_*p\), the two chosen vectors have equal squared norm \(\|p\|^2+\|y\|^2\).
Conjugating the output gives \(2\beta\|y\|^2+p^tB_i p+o(1)\) uniformly in the aligning phase, even for complex transformed coefficients.
Aligning the phase bounds \(|p^tB_i p|\) by \(\|p\|^2-\|A_*p\|^2+o(1)\) for each block.
The two quadratic forms differ by exactly the corner discrepancy since \(p_{00}=1\).
The triangle inequality and replacement of \(p\) by \(D_\alpha p\) therefore force \(1/R\le2(\|p\|^2-\|Mp\|^2)\).

### Finite certificates

I inspected both native programs and ran the two [J0203 commands](../../computations/programs/Yin_J_G0203/readme.md#reproduction) from the project root using Python 3.13.15 with `-B`.
Both completed and reproduced the recorded outputs.
In the stationary check I verified the degree-26 positive tails \(2^{-26}(1,56,5)\) for \(U,U',E\), the logarithm remainder below \(10^{-14}\) at \(|z|\le1/3\), outward integer rounding, the half-angle endpoints and the first-arc bound from \(p\ge(t/(2\pi))^2\).
The \(p\le1/1024\) estimate gives \(2L<0.8\).
The 1022 contiguous cells cover \([2/2048,1024/2048]\), with positive divisors in the seven Schur steps.
The upper endpoints for orders two through seven and the remaining response were
\[
 1.78889355307216,\quad2.12366027291239,\quad1.16989887149212,\quad
 1.36515307207560,\quad1.19144565407028,\quad1.59872959851867,\quad1.81194627384481 .
\]
The restricted cubic bounds were \(1.40357424061295\) and \(1.90646038190213\).
Selecting cells by left endpoints at most \(0.039,0.147\) covers the respective required angles, and the two special-angle checks use the correct \(p=(2-\sqrt3)/4,1/4\).

The initial [interpolation explanation](../../computations/programs/Yin_J_G0203/readme.md#disks) at SHA-256 `B467455704E4C7EEF5AC9969F80CF8854DF2283F985B3477878BAEB00C22F1DD` overstated closure under composition, as identified in R1529.
For instance composing \(rq\) with itself gives \(r^2q\).
For the actual theta coordinate and \(q-2q^3\), the coefficient at positive order \(j\) has degree at most \(j-1\) in \(r\).
Thus the \(i\)-th power has degree at most \(j-i\) at order \(j\), leaving room for the degree \(i\) of the outer coefficient from the differential recurrence and division.
Eight rational values suffice through order seven.
I checked the revised explanation at the hash in the table and verified that replacing just those five lines by the original sentence recovers the initial hash.
Both programs and the late specification are unchanged.
This qualification is resolved for the inputs used here.

For the [late witness](../../computations/programs/Yin_J_G0203/readme.md#late), the odd log series at \(q=1/4\) starts with \(\log 2\).
The zeta remainder after the cutoff 100 is bounded by \(100^{1-j}/(j-1)\) for each included odd \(j\).
From \(j=19\) onward the coefficient including zeta is at most \(2^{-j}\), giving the stated \(4/(3\cdot2^{19})\).
The positive log series through degree 27 has the printed geometric tail.
The rational comparisons give \(2.1884<R<2.1885\).
The beta ratios in the code are the successive coefficients' ratios for \(H_\pm\) at \(1/4\).
The formal division and substitution stop at 21 since \(XH_0^4\) is divisible by \(X\).
Reversing both axes on the square conjugates real truncated convolution to its transpose.
The integer update implements floor after adding \(1/2\), including at negative values, with the reset after each simultaneous step.

I also reconstructed the witness separately with exact arithmetic, using the sparse bilateral rows and direct matrix entries.
In the quotient by \(X^{22},T^{22}\) I started with \(W_0=1\) and solved \(A_0 W_{m+1}=B_0 W_m\) by triangular coefficient subtraction through \(m+1=85\).
Apart from \(j=0\), only \(j=\pm1,\pm2,\pm3\) of the bilateral rows can contribute.
For \(d_s=[x^s]\bigl(H_+(x)/H_-(x)\bigr)\) obtained by division using the rising-factorial products, I formed
\[
 J_*=\sum_{s=0}^{21}d_s X^s W_{4s+1}.
\]
I cleared a common denominator and used each allowed row and column difference directly in the matrix and transposed sums.
With the printed scales \(10^6,10^4\), rounding radius \(2.18845\) and 80 updates I obtained \(\|P\|^2=273284461\) and \(\|M_*P\|^2=251049408032082551198\).
For \(p=P/10^4\) the exact unrounded product gives
\[
 0.444923620620
 \ \le\ \frac{2}{10^8}\left(\|P\|^2-\frac{\|J_*P\|^2}{2.1885^2}\right)
 \ <\ 0.444923620621 .
\]
This gives the reported floor \(222461810\) after scaling the single defect bound by \(10^9\).
The upper bound on twice the true defect is below \(0.446<0.456<1/R\).
It contradicts the necessary inequality irrespective of convergence of the search iteration.
The computations certify only these finite tests.

### Source completeness and limits

I accept the following established inputs at statement and applicability depth.
I checked the indicated passages directly except where prior source inspections are specified.
I did not re-audit the original source proofs or perform proof-assistant verification.

* [Den09 §1, p. 1](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 Part I §1.2, (1.2), printed p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) give the probability normalization and centered zero count used here.
  The four polynomials are analytic across the circle and normalized at the center.
  The linear factor mean in (18) follows by the same formula.
* In Nat26, DLMF release 1.2.8, I checked the retained original [notation](../../literature/pdf/Nat26/section-20-1-20261103.html), [20.2.1 and 20.2.6](../../literature/pdf/Nat26/section-20-2-20261103.html#E1), [20.5.1](../../literature/pdf/Nat26/section-20-5.html#E1), [20.7.26 and 20.7.30](../../literature/pdf/Nat26/section-20-7-20261103.html#E26) and [17.8.1](../../literature/pdf/Nat26/section-17-8.html#E1), with [17.2.4–6](https://dlmf.nist.gov/17.2#E4) for the products.
  The period is in the upper half-plane and the Jacobi nome is \(e^{i\pi\tau}\).
  The bilateral base has modulus strictly between zero and one and the argument is nonzero at the testing radius.
  Only absolute values enter the modular calculation, so the root phase has no effect.
* [McMullen, Advanced Complex Analysis, 2 December 2025](https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/213a/course/course.pdf), Theorems 2.1, 2.27 and 4.39 and Corollary 2.28, support uniformization, the Schwarz bound and metric decrease.
  Each spherical region used for a disk cover omits at least three points.
  [Hat02, Theorem 1.7](../../literature/pdf/Hat02--author-electronic.pdf#page=38) applies after radial retraction in the punctured coordinate disk.
  [Propositions 1.30 and 1.33–1.34](../../literature/pdf/Hat02--author-electronic.pdf#page=69) cover the based path, disk and bidisk lifts, including the continuous filled map.
  The path interval, disk and bidisk are connected and locally path-connected with trivial fundamental group.
  I also used [R1505's source checks](Yin_R_G1505_v1.md#finding) of the cyclic covering facts in Hat02 §1.3 and the gamma identities at \(2q<1\).
* In [ABR01, second edition, 17 July 2020 copy](../../literature/pdf/ABR01.pdf#page=12), (1.1)–(1.2) justify the integrations by parts and the annular formula.
  For the latter the vector field \((ih,-h)\) has divergence \(2i\bar\partial h\) and its outward flux equals \(h\,dw\) in positive boundary orientation.
  The annulus has smooth boundary and the field is \(C^1\) on a neighborhood of its closure.
  Corollary 1.10 handles the boundary upper limits on the cut domain.
  ABR01 1.15–1.18 and 1.20–1.21 give harmonic extension for the continuous majorant with probability normalization.
  For arc indicators interior harmonicity follows by integrating the kernel locally with its bounded derivatives.
* [Sha23, Theorem 6.30](../../literature/pdf/Sha23.pdf#page=53) applies on closed interior disks to \(\mathcal B\).
  [Theorem 7.49 and Corollary 7.52](../../literature/pdf/Sha23.pdf#page=87) and [Lemma 9.2](../../literature/pdf/Sha23.pdf#page=113) apply to the maximum bound and local inverse coordinates.
  At a regular point \(z_0\) the local logarithm \(L\) has \(L'(z_0)\ne0\).
  On a small disk where \(|L'-L'(z_0)|<|L'(z_0)|/2\), integration along a segment gives \(|L(z)-L(z')|\ge |L'(z_0)||z-z'|/2\).
  This verifies the implicit-function and collar uses directly in these coordinates.
  [Wal18, Theorem 4.3.1](../../literature/pdf/Wal18.pdf#page=41) applies to the conformal diffeomorphism and the integrable squared gradient restricted to the Borel band by (19).
  [Keh25, Proposition 5.3](../../literature/pdf/Keh25.pdf#page=49) and [Lemmas 5.20, 5.24 and 5.27](../../literature/pdf/Keh25.pdf#page=54) give Cauchy–Schwarz and the Hilbert space bounds, using orthonormal monomials and their closed spans.
* For the earlier comparisons I checked [Cherry–Eremenko §3, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743v2#page=5) for \(\Delta/(2\pi)=2dd^c\) on the extended disks with finite mass.
  I checked DLMF [15.10.1](https://dlmf.nist.gov/15.10#E1), [15.6.1](https://dlmf.nist.gov/15.6#E1), [5.12.1](https://dlmf.nist.gov/5.12#E1) and [15.8.10](https://dlmf.nist.gov/15.8#E10) with \(a=1/4,\ b=3/4,\ c=1\), positive beta parameters and \(m=0,\ z=1-p\) in the logarithmic formula.
  The regularized series agrees here since \(\Gamma(1)=1\).
  The [duplication formula](https://dlmf.nist.gov/5.5#E5) and [log gamma expansion](https://dlmf.nist.gov/5.7#E3) apply at the arguments in v905 with \(2q=1/2\).
  [Li–Sugawa, arXiv:1902.02000v1, §2](https://arxiv.org/pdf/1902.02000v1#page=3) gives the disk Schur iteration at interior parameters.
  [Shapiro, Notes on the Dynamics of Linear Operators, §6.9](https://users.math.msu.edu/users/shapiro/Pubvit/Downloads/LinDynamics/lindynamics.pdf#page=42) gives the composition bound for a disk self-map fixing zero, which v914 also proves locally.
  I used the remaining applicable source inspections in [R1510](Yin_R_G1510_v1.md#finding), [R1513](Yin_R_G1513_v1.md#finding) and R1529 for the stationary law, normal families, half-plane estimates, Fourier projections and arc computations.
  The v904–v907 and G0147 v199 hashes match R1510's table, and the mathematical portions through lines 272 of v909 and 377 of v911 match R1510 and R1513 respectively.

The appended decisions in [v913](../../claims/Yin_C_G0345_v913.md#decision-stationary-theta) and [v914](../../claims/Yin_C_G0345_v914.md#decision-late-compression) leave the inspected proof portions unchanged.
Their conclusions are used only for the stated prefix, omission, discrepancy and conditional compression results.
Neither earlier proof assumes the transfer under review.
The [order-four zero example](../../claims/Yin_C_G0345_v912.md#examples) has \(H=1-z^4+\cdots\) and \(b/J=1/5\), outside this limit.
I found no counterexample to v915 or unresolved source reliance.
The proof gives no explicit pair of thresholds, no result at general positive limiting ratios or for \(|u|\ge2\), and no completion of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v915](../../claims/Yin_C_G0345_v915.md) | Whole fixed candidate at the specified hash, lines 1–674, all statements, proofs, constants, sources and limitations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v915.md#statement) | Class of pairs, all four means, sequential exclusion (1), uniform implication and their exact scope. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G0345_v915.md#goal) | Signs, model, finite late disagreement, germ, (2)–(4), common factors, Jensen cost and the empty multiset. |
| [Finding](#finding) | [Model heights](../../claims/Yin_C_G0345_v915.md#height) | Theta normalization and transformations, lattice reduction, (5), both tail probabilities and uniform integrability. |
| [Finding](#finding) | [Missing points](../../claims/Yin_C_G0345_v915.md#metric) | Disk density, slit product, (6)–(7), both radial regions and multiplicity. |
| [Finding](#finding) | [Distance comparison](../../claims/Yin_C_G0345_v915.md#distance) | Scaling, Schur iteration, based radial lifts, cusp estimates and uniform integrability in (8)–(10). |
| [Finding](#finding) | [Logarithmic derivatives](../../claims/Yin_C_G0345_v915.md#derivatives) | Cancellation, high-order zeros, common boundary data, truncation and (11) at arbitrary rates. |
| [Finding](#finding) | [Boundary cuts](../../claims/Yin_C_G0345_v915.md#caps) | Threshold (12), both interval selections, summable squared radii, star-shaped domain and conformal radius. |
| [Finding](#finding) | [Unmarked points](../../claims/Yin_C_G0345_v915.md#separation) | Poisson bound, averaged circle, fixed constants, closed-component localization and (13)–(15). |
| [Finding](#finding) | [Contour bounds](../../claims/Yin_C_G0345_v915.md#loops) | Regular levels, compact set, Blaschke lower bound, (16)–(17) and paths independent of contour lengths. |
| [Finding](#finding) | [Topological extension](../../claims/Yin_C_G0345_v915.md#topology) | Both diameter cases, winding, diagonal action, homotopy, inner and outer collars, cut intersections and based lift. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v915.md#energy) | (18)–(20), all dyadic layers, truncation, Dirichlet integral and preimage area. |
| [Finding](#finding) | [Simultaneous transfer](../../claims/Yin_C_G0345_v915.md#coefficients) | Cutoff regularity, power 300, (21), both signs of the Fourier index, annular orientation and outer radius. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0345_v915.md#conclusion) | Fixed-size compression, contradiction at the actual late coefficient, rates and remaining exclusions. |
| [Finding](#finding) | [v914 hypotheses](../../claims/Yin_C_G0345_v914.md#statement) | Conditional obstruction and zero-measure scope used at four. |
| [Finding](#finding) | [v914 discrepancy](../../claims/Yin_C_G0345_v914.md#disagreement) | Both exponent gaps, nonrationality, nonzero integer and absence of an upper growth condition in (1). |
| [Finding](#finding) | [v914 lift](../../claims/Yin_C_G0345_v914.md#lift) | Germ response, independent bidisk lift, real coefficients and possible resonances in (2)–(4). |
| [Finding](#finding) | [v914 compression](../../claims/Yin_C_G0345_v914.md#compression) | Lists (5), precise norm requirement (6), subordination and the transformed difference (7). |
| [Finding](#finding) | [v914 corner](../../claims/Yin_C_G0345_v914.md#matrix) | Transpose blocks, unique entry, phase test, signs, inequality (9) and exact witness. |
| [Finding](#finding) | [v914 zero case](../../claims/Yin_C_G0345_v914.md#zero) | Disk omission and contraction on every simultaneous-zero subsequence. |
| [Finding](#finding) | [v913 premise](../../claims/Yin_C_G0345_v913.md#statement) | Exact stationary hypotheses, eventual signs, separate eventual agreement for each fixed range. |
| [Finding](#finding) | [v913 theta quotient](../../claims/Yin_C_G0345_v913.md#theta) | Both rows, product, integer coefficients, (4), bidisk and specialized omission. |
| [Finding](#finding) | [v913 phases](../../claims/Yin_C_G0345_v913.md#phases) | Stationary expansion and remainder, conditional groups, divisibility and norm test. |
| [Finding](#finding) | [v913 arc](../../claims/Yin_C_G0345_v913.md#arc) | Geodesic, Schwarzian, Wronskian, logarithmic solution, monotonicity and probability bounds. |
| [Finding](#finding) | [v913 initial group](../../claims/Yin_C_G0345_v913.md#first) | Integer alternatives and sixth-root projection fixing the two initial indices. |
| [Finding](#finding) | [v913 series](../../claims/Yin_C_G0345_v913.md#series) | Centered Schwarzian, theta coordinate and degree-seven calculation. |
| [Finding](#finding) | [v913 comparison](../../claims/Yin_C_G0345_v913.md#comparison) | All first mismatch cases, nonintegral delays and seven common steps for higher integer orders. |
| [Finding](#finding) | [v913 exceptional case](../../claims/Yin_C_G0345_v913.md#cubic) | Restricted mean, possible cubic sign and fourth-order Eisenstein projection. |
| [Finding](#finding) | [v913 quantifiers](../../claims/Yin_C_G0345_v913.md#limits) | Dependence on the fixed cutoff and the remaining possibility of late disagreement. |
| [Finding](#finding) | [v911 disk](../../claims/Yin_C_G0345_v911.md#disk) | General disk and two-frequency argument, including the angular derivative, at four only. |
| [Finding](#finding) | [v911 projection](../../claims/Yin_C_G0345_v911.md#projection) | Conditional integer Laurent projection for the proposed binomial. |
| [Finding](#finding) | [v909 law](../../claims/Yin_C_G0345_v909.md#law) | Stationary regular center, choice of lift and bounded analytic chart on a shifted half-plane. |
| [Finding](#finding) | [v909 prefixes](../../claims/Yin_C_G0345_v909.md#prefix) | Cleared recovery with one denominator, orders of limits, Bessel and fixed-range length bound. |
| [Finding](#finding) | [v907 extension](../../claims/Yin_C_G0345_v907.md#statement) | Order-four applicability of the covering and delay calculations only. |
| [Finding](#finding) | [v907 translated charts](../../claims/Yin_C_G0345_v907.md#laws) | Original phase orthogonality, translated law and cleared order adapted at zero limiting ratio. |
| [Finding](#finding) | [v907 lifting](../../claims/Yin_C_G0345_v907.md#lift) | Measurable continuation and averaging argument as used at a regular stationary center. |
| [Finding](#finding) | [v907 denominator](../../claims/Yin_C_G0345_v907.md#recovery) | Radial row bounds and the extraction mechanism needed by v909. |
| [Finding](#finding) | [v906 models](../../claims/Yin_C_G0345_v906.md#models) | Monomial case and radial bounds (4) at four. |
| [Finding](#finding) | [v906 area argument](../../claims/Yin_C_G0345_v906.md#area) | Common factors, central bound, bad layers and absorption. |
| [Finding](#finding) | [v906 good angles](../../claims/Yin_C_G0345_v906.md#charts) | Rectangle and dyadic losses, regular arcs at zero limiting ratio. |
| [Finding](#finding) | [v905 normalization](../../claims/Yin_C_G0345_v905.md#test) | Target including infinity and the expression for the covering derivative. |
| [Finding](#finding) | [v905 cover](../../claims/Yin_C_G0345_v905.md#cover) | Logarithmic puncture coordinates, Schwarzian, beta quotient and log radius at order four. |
| [Finding](#finding) | [v905 delay](../../claims/Yin_C_G0345_v905.md#decay) | Bound (6) with the full norm on shifted and unshifted half-planes. |
| [Finding](#finding) | [v905 regular arcs](../../claims/Yin_C_G0345_v905.md#stationary) | Uniform centered family bounds used by the stationary law. |
| [Finding](#finding) | [v904 local mass](../../claims/Yin_C_G0345_v904.md#area) | Estimate (A) for three fixed forms and two coordinates only. |
| [Finding](#finding) | [v904 centered identity](../../claims/Yin_C_G0345_v904.md#height) | Subharmonic Jensen normalization in (6). |
| [Finding](#finding) | [G0147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization in the common denominator construction, including boundary zeros. |
| [Finding](#finding) | [G0855 v2](../../claims/Yin_C_G0855_v2.md#argument) | Inverted single slit in (SC1) for comparison only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, multiplicities and integrable circle zeros. |
| [Finding](#finding) | [J0203](../../computations/programs/Yin_J_G0203/readme.md#scope) | Two finite roles and separation from the analytic implications. |
| [Finding](#finding) | [J0203 enclosures](../../computations/programs/Yin_J_G0203/readme.md#enclosures) | Series, tails and directed interval operations at the stationary inputs. |
| [Finding](#finding) | [J0203 integrals](../../computations/programs/Yin_J_G0203/readme.md#integrals) | Half-angle bounds and mean-square bounds. |
| [Finding](#finding) | [J0203 disks](../../computations/programs/Yin_J_G0203/readme.md#disks) | Actual interpolation degrees, interval coverage, divisors and numerical inequalities. |
| [Finding](#finding) | [J0203 special angles](../../computations/programs/Yin_J_G0203/readme.md#special) | Both lattice tests and the alternate fourth disk. |
| [Finding](#finding) | [J0203 stationary code](../../computations/programs/Yin_J_G0203/stationary.py) | Inspected and reproduced the stationary certificates at the stated hash. |
| [Finding](#finding) | [J0203 late witness](../../computations/programs/Yin_J_G0203/readme.md#late) | Radius, two-variable coefficients, construction of the vector and exact unrounded bound. |
| [Finding](#finding) | [J0203 late code](../../computations/programs/Yin_J_G0203/late.py) | Inspected, reran and independently reconstructed the coefficient matrix and witness. |
| [Finding](#finding) | [J0203 results](../../computations/programs/Yin_J_G0203/readme.md#results) | Stationary maxima, squared norms, exact defect floor and limits. |
| [Finding](#finding) | [R1505 source locators](Yin_R_G1505_v1.md#finding) | Classical inputs to the covering, puncture and harmonic estimates only. |
| [Finding](#finding) | [R1529](Yin_R_G1529_v1.md#finding) | Independent coverage of the fixed v913 prefix and relevant source and interpolation checks. |
| [Finding](#finding) | [R1531](Yin_R_G1531_v1.md#finding) | Independent coverage of the fixed v914 conditional comparison and zero case. |
| [Finding](#finding) | [v912 boundary example](../../claims/Yin_C_G0345_v912.md#examples) | Order-four ratio for comparison only. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Scope comparison only. |
| [Finding](#finding) | [Common Task](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted question only, without completion review. |
