---
author: Yin
---

# Independent whole-proof review of the exterior capacity bound in C0855 v12

## Finding

At 2026-12-13T14:09 UTC I completed this review for Yin of the [fixed candidate](../../claims/Yin_C_G0855_v12.md), lines 1–216, SHA-256 `991F530AF3FC82F4B0DC7CA15E601B6DDCBE2498FDE9D90D5179A2A2966E4E08`.
I was the independent reviewing agent and took no part in development or repair.
I received the specified candidate, review instructions and work context without proposer discussion, defense or a prior verdict.
I formed my findings from the argument and the mathematical inputs before consulting their review findings.

**I recommend a proved assessment of (6) and its liminf consequence at precisely the stated scope.**
I found no missing mathematical premise or loss in the leading constant two.
Line 211 needs the distinction between the sets decreasing to the competitor and the sets having the same capacities, detailed below.
There is also a source attribution to add for (13).
Neither qualification changes the mathematical conclusion.
This finding makes no adoption.

### Scope and normalization

The polynomial is monic, irreducible, reciprocal and integral, of positive degree, with constant one, no circle roots and distinct squared roots.
Odd degree would force a root at \(-1\).
Conjugation and reciprocity pair the roots across the circle by \(\iota z=1/\bar z\), with no fixed point.
There are \(d/2\) exterior roots.
The monic one-variable [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) gives \(m=\sum_{|\alpha|>1}\log|\alpha|>0\).
Thus \(F\) has \(d\) occurrences, \(\sum_F\log|\beta|=6m\), and \(1<|\beta|\le e^{4m}\).
The full root list of \(S\) is \(F\) together with \(\iota F\), including all fourth-power multiplicities.
Only the unbounded complement is tested in the [v9 winding condition](../../claims/Yin_C_G0855_v9.md#statement), and it must exclude all label locations, including those of even multiplicity.
The disk of radius \(e^{4m}\) is a competitor, so \(0\le L(F)\le4m\).
The positive trace factors in [C0917 v58](../../claims/Yin_C_G0917_v58.md#statement) motivate the question.
An application to an individual factor still requires the additional square condition and the smallness range.

### Green energy and the cost of a box

I checked [v9 (5)](../../claims/Yin_C_G0855_v9.md#variation) for arbitrary compact supersets of the disk.
For the kernel \(\log(1/|z-w|)\), the [Vandermonde expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) gives \(I\ge-l(H)\) for probabilities on \(H\).
Capping the kernel above at \(N\) on a maximizing \(k\)-tuple gives empirical energy at most \(N/k-(1-1/k)\log D_k(H)\), where \(D_k\) is the maximum Vandermonde modulus to the power \(2/[k(k-1)]\).
Weak convergence along a subsequence and then increasing \(N\) give the reverse bound for the minimum.
In [v7 (5)–(6)](../../claims/Yin_C_G0855_v7.md#energy), first variation and tests on restrictions give \(U^\omega=-l(H)\) almost everywhere for the equilibrium \(\omega\).
Lower semicontinuity gives the upper bound on its support.
The nearest-point comparison bounds the possible local excess by \(\log 2\) times the mass near the limit point, tending to zero by atomlessness.
The maximum principle extends the bound globally, so every finite-energy probability on \(H\) pairs with \(\omega\) at \(-l(H)\).
For signed trials the truncated Gaussian integral is dominated by the absolute logarithm and has nonnegative quadratic form at mass zero.
Thus a compactly supported mass-one signed trial with positive part on \(H\) and absolutely integrable logarithmic pairings has energy at least \(-l(H)\).

Write \(\lambda\) for circle probability and \(\beta\tau\) for the Poisson sweep in [v7 (10)](../../claims/Yin_C_G0855_v7.md#disk).
For each source \(w\) the Poisson center is \(1/\bar w\), so the potential of original minus swept charge is \(G(z,w)-\log|w|\) outside and \(-\log|w|\) on the circle.
Cutting off at \(|w|\ge1+\eta\) bounds the swept density and the log numerator of \(G\).
For a finite Green energy trial this justifies all pairings and gives \(I(\lambda+\tau-\beta\tau)=I_G(\tau)-2M(\tau)\) on the cutoff.
Both nonnegative integrals converge separately by monotone convergence as the cutoff is removed.
An infinite energy gives objective \(-\infty\).

In [v8 (4)–(6)](../../claims/Yin_C_G0855_v8.md#disk), area testing and the disk mean inequality give constant potential throughout the open disk.
The circular mean minus the central value is \(-\int_{|w|<r}\log(r/|w|)\,d\omega(w)=0\) for \(r<1\), excluding open-disk mass.
Evaluation at zero gives the log-radius mean \(l(H)\).
Expansion on smaller disks gives \(\int w^{-k}d\omega=0\) for \(k>0\).
For the exterior part \(\sigma\), these Fourier moments give \(\omega|_D+\beta\sigma=\lambda\).
Domination by \(\omega,\lambda\) and their finite mutual energy justify the [swept energy identity](../../claims/Yin_C_G0855_v8.md#radial) even at contact, independently of any one-ray hypothesis.
Thus \(I_G(\sigma)=I(\omega-\lambda)=l(H)=M(\sigma)\), proving attainment.
Scaling a nonzero finite-energy trial gives \(M^2\le l(H)I_G\) since \(G>0\) outside, and zero is immediate.
First membership in a finite list of closed sets is Borel.
Restricting to these pieces preserves the moment sum and discards nonnegative cross energies, proving (13).

For \(x=\iota z\) under \(\omega\), the positive moments vanish by conjugating the inverse moments.
For a unit center \(c\), the real part of \(u/(1+u-\bar c x)\) has mean \(u/(1+u)\) for \(u>0\) by the uniformly convergent geometric series.
It is nonnegative everywhere on the disk and at least \(1/2\) on \(|x-c|\le u\), by \(2\Re(1/(1+v))-1=(1-|v|^2)/|1+v|^2\) with \(v=(1-\bar c x)/u\).
Since \(|\iota z-c|=|z-c|/|z|\), [v10 (6)](../../claims/Yin_C_G0855_v10.md#balls) bounds the mass of either measure and their average by \(2u/(1+u)\).
The proof for \(\omega\) requires only \(H\supset D\).
The set \(V(I,t)\setminus D\) lies within \((2+\pi)t\) of the unit midpoint of \(I\).
Its log radius is at most \(2t\), giving \(l(V(I,t))\le4(2+\pi)t^2\) in (14).

### Competitors, fillings and paths

Let \(U_n\) be the unions of all closed dyadic squares meeting \(H_0\), \(B_n\) their fillings and \(H_n\) the projections of \(B_n\) onto the radius-two disk.
In [v6 AC3–AC4](../../claims/Yin_C_G0855_v6.md#argument) the parent relation and mesh diagonal give \(U_n\downarrow H_0\).
At fixed tuple size, compactness of maximizing tuples gives \(D_k(U_n)\downarrow D_k(H_0)\).
Taking the infimum in \(k\) after this limit proves decreasing capacity continuity.
The [v5 maximum-modulus argument](../../claims/Yin_C_G0855_v5.md#argument) moves each coordinate in a filled hole to its boundary without decreasing the Vandermonde product.
Lift each tuple in \(H_n\) to \(B_n\).
Clipping the lifted radii at two can only decrease the two terms \((r-s)^2\) and \(2rs(1-\cos\theta)\) in each squared distance.
Consequently
\[
           l(H_n)\le l(B_n)=l(U_n)\downarrow l(H_0).
\]
This is the upper comparison used in lines 76, 84 and 211.
Only \(U_n\) needs to decrease to \(H_0\).
For example, with labels inside radius two, \(D\cup\{|z|=2\}\) is admissible and every filling contains the entire radius-two disk.
A reading of line 211 asserting set convergence of the fillings to that competitor would be false.

The complement of \(B_n\) lies in the original unbounded component, so \(B_n\) contains every label.
Each bounded grid face is filled by adjoining closures of missing grid cells, leaving a finite union of closed squares.
Each connected component is path connected by chains of intersecting squares, including corner contacts.
For a component away from \(D\), a finer closed-square cover isolates it by positive separation.
After edge cancellation its boundary splits into walks outside \(B_n\), with summed index one on that component and zero on the others by local constancy, including grid vertices in the interior.
Thus the [v9 index test](../../claims/Yin_C_G0855_v9.md#power) gives even multiplicity there.
The disk component requires no parity restriction.
The stated pairings, constant paths and first contacts with the circle exist before projection.
For \(e^{4m}<2\) clipping fixes their endpoints and keeps every strictly exterior point strictly exterior.
No path connectivity of \(H_0\) is assumed.

### Packing and transfer of the integrals

The boxes have area \(\pi t^2(2+3t)\) and diameter at most \((1+4\pi)t\).
Each touches only finitely many others at scales \(t/2,t,2t\), and chains to the top level connect the graph.
Every exterior label marks finitely many boxes, including all incident boxes on a seam.
For angular distance \(\delta\le1/2\) in turns, radii at least one give distance at least \(2\sin(\pi\delta)\ge4\delta\).
A label closer to \(z_Q\) than \(t/16\) would therefore lie at height between \(15t/16\) and \(33t/16\) and within \(t/64\) turns.
An available scale among \(t/2,t,2t\) covers that height and touches the height range of \(Q\), also at the top level.
The corresponding closed angular intervals must intersect since the endpoints lie on the grid of step \(t/2\) modulo one.
This contradicts \(a(Q)\ge2\).

Following the path from an occurrence of \(z_Q\) toward a label reaches distance \(t/16\), possibly just at the endpoint.
Up to the first such time the compact image has heights in \([15t/16,33t/16]\) and its distance image is the full interval \([0,t/16]\).
Lifting atomic approximations to uniform probability and passing to a weak subsequence on the compact image gives exactly the desired pushforward by continuity.
No rectifiability or multiplicity bound enters.
Since the heights are at most one, \(M(\nu_Q)\ge15t/32\).

For \(z\) in that image and \(0<|w|-1\le3t\), the two factors in the numerator of \(G\) are at most \(99t/16\) and \(21t/2\), respectively.
Their geometric mean is less than \(9t\).
Use \(\sqrt{1+b^2}\le1+b\) for \(b\ge0\) and reverse triangle inequality before pushing forward.
Taking \(C_1=9\), \(u=16|z-z_Q|/t\) and \(a=16|w-z_Q|/t\) bounds the right-hand integral with its prefactor in (16) by
\[
 \int_0^1\log(1+144/|u-a|)\,du
 \le \log145+\int_{-1}^1\log(1/|v|)\,dv=\log145+2 .
\]
This follows by splitting at \(|u-a|=1\).
The exceptional radius \(u=a\) has zero measure, and nonnegativity permits integration in \(w\) even for overlapping supports and the diagonal.

In (17) every point of a counted box has angular distance at most \(R/4+t\le5R/4\) from \(z_Q\).
The full strip has area \(4\pi t(1+t)\le6\pi t\), and the angular fraction is at most \(\min(1,5R/2)\).
Disjoint interiors and area at least \(2\pi s^2\) give \(\sum s^2\le8Rt\).
The chosen points can be anywhere in their boxes.

Fix the larger scale \(t\) and include weights \(ts\) in the following sums.

- Within \(4t\), \(\sum s^2\le32t^2\).
  The scales \(s>t/4\) satisfy \(s\ge t/2\) by dyadicity, so at most 128 boxes contribute at most \(128(\log145+2)t^2\) in total by (16).
- Within \(4t\) and for \(s\le t/4\), the height gap is at least \((15/16-33/64)t=27t/64\).
  Using \(\log(1+x)\le x\) and the numerator bound \((99/16)^2ts\) gives \(G\le108s/t\).
  Thus the weighted sum is at most \(108\cdot32t^2\).
- On the shell from \(R\) to \(2R\), \(R\ge4t\), the two support radii total at most \(t/8\le R/32\).
  Hence \(G\le21ts/R^2\) and the cost is at most \(21t^2(16Rt)/R^2\).
  Summing from \(R=4t\) by doubling gives at most \(168t^2\).

For \(A=\sum_{\mathcal A}t_Q^2\), doubling these bounds covers both orders, including any equal-scale overcount.
It gives \(I_G(\tau)\le10^4 A\), while \(M(\tau)\ge15A/32\).
When \(A>0\), (15) follows with \(10^4(32/15)^2<46000\), and \(A=0\) needs no division.

### The common layer and the new cut

The finite graph ball of radius \(2J\) contains all \(J+1\) layers under consideration.
Apply (15) once to their used boxes, so some layer costs at most \(46000\,l(H)/(J+1)\), even if layers are empty.
On the strip \(0<y\le1\) the unions at distances below and above \(j\) are relatively closed by local finiteness and disjoint since touching changes distance by at most one.
A label starts below \(j\) in graph distance.
A path to the disk passes below the minimum positive height of that finite lower collection while still exterior.
It must meet the layer, whose closedness gives a first time.
For a paired path meeting the layer, the two stopping times in the original parametrization are the minimum and maximum of the contact set.
They may agree.
If there is no contact the whole path stays in the lower collection.
All retained points before the additions therefore belong to boxes at distance at most \(j\).

A radial addition lies in its contact sector \(V(I,t)\).
The reflected pieces lie in \(D\), so \(D\cup K\) lies in \(H\) together with the sectors for distinct contact boxes.
Even if many paths stop in one box its cost enters once.
Thus (13), (14) and (18) give (19) with \(C_2=10^6\), since \(4(2+\pi)46000<10^6\).
The finite cut is compact in \(1/2\le|z|\le2\) and invariant under \(\iota\).
A whole path and its reflection supply two pairs.
Each stopped end connects to its own reflection through the fixed circle point.
This exhausts the root occurrences even when paths overlap or the two locations in a pair coincide.

For a chain of length \(n\le j\) from a marked box containing \(\beta\), the sum of the scales is at most \(2^{n+1}(|\beta|-1)\).
Including the distance from the unit center to \(\beta\), all diameters along the chain and the final segment of length at most \(2^{n+1}(|\beta|-1)\) costs at most
\[
        (3+2(1+4\pi))\,2^j(|\beta|-1)<32\,2^j(|\beta|-1).
\]
Reflection preserves this upper bound by the unit-center identity.
A different label may supply the chain at different points of a retained path.
Using all \(d\) labels simultaneously covers \(K\) with positive radii \(32\,2^{2J}(|\beta|-1)\), even with duplicates.
The inequality \(e^u-1\le ue^{4m}\) for \(0<u\le4m\) gives \(S_0\le32\,2^{2J}6me^{4m}\).

### The two expansions on this cut

I checked [v10](../../claims/Yin_C_G0855_v10.md#cuts), SHA-256 `F5897DC8DFA2C59B7D42863B453F12D7EC0F870FB6F09403DC50A18873E4ED80`, through (7) at the required generality.
Symmetric functions give integral powered polynomials and the inverse pairs give reciprocity with constant one.
The squared and fourth-powered sets are Galois orbits and cannot coincide because their maximum moduli are \(e^{2g}<e^{4g}\) with \(g=\max_\alpha\log|\alpha|>0\).
Thus the squared roots are simple zeros of \(S\) and \(T=1/\sqrt S\) is nonrational.
For a monic integral polynomial \(U=A(z^2)+zC(z^2)\) of even degree, multiplication at opposite arguments gives \(U_{[2]}=A(z)^2-zC(z)^2\equiv U\bmod2\).
The corresponding parts for \(P_{[2]}\) and \(P\) agree modulo two, hence their squares agree modulo four.
This gives \(P_{[4]}\equiv P_{[2]}\bmod4\) and \(S=P_{[2]}^2(1+4V)\) with \(V\in z\mathbb Z[[z]]\).
The recursive solution \(L+L^2=V\) of zero constant term makes \(P_{[2]}(1+2L)\) an integral series with constant one, as is its inverse.

Each loop off \(K\) has equal indices at the two ends of each connected pair, hence even total index.
Thus the branch exists on every complementary component.
For \(h=d/2\), reciprocity gives \(z^{-h}T(1/z)\) at infinity and \(\epsilon z^h T(z)\) near zero, with either fixed sign allowed.
Taking all closed grid squares meeting the cut keeps their outer and inner boundary walks off \(K\) and, for fine mesh, away from zero.
Summing the complementary contour integrals gives the large counterclockwise circle minus the small one, including the contributions of holes.
The two Laurent coefficients give \(a_j=b_{j-h}\) for \(j\ge h\), \(a_j=-\epsilon b_{-j-h}\) for \(j\le-h\), and zero between.

For the first singular extension of a nonsingular size \(n\), the two end blocks force nullity one and \(p_0p_n\ne0\).
Transposition and reversal both multiply the matrix by \(-\epsilon\), so the reversed null polynomial is proportional to \(p\).
If all \(\mathcal B(p,z^k)\) for \(k>n\) vanished, multiplication by \(p\) would truncate the positive series \(z^hT\), impossible.
The first nonzero pairing to the right at \(n+r\) therefore exists, and reversal gives the matching one at \(-r\).
All differences between middle exponents and shifts in the new basis lie in the vanishing interval \([1-r,n+r-1]\).
The two end coefficient systems are triangular with diagonals \(p_0,p_n\).
In the translate block the two diagonal blocks vanish and the off-diagonal triangular blocks have diagonal \(p_n\mathcal B(p,z^{n+r})\ne0\) and its signed counterpart.
This gives size \(n+2r\), including \(n=0,p=1,r=h\).
Together with nonsingular one-step extensions it gives unbounded sizes.

Expansion and permutation in the finite contour product integral give \(n!\Delta_n\).
The two Vandermondes contribute \(|z_i-z_j|^2/(|z_i||z_j|)\) per unordered pair, so the negative logarithm counts the weighted kernel once per ordered pair.
Since nonzero integer determinants have modulus at least one, the normalized off-diagonal sum at a maximizer is at most \((n\log A_\Gamma-\log(n!))/n^2=o(1)\) on the fixed contour.
The maximizing points are distinct.
Capping above at \(N\) adds only \(N/n\) on the diagonal, and continuous product tests pass to the weak limit by uniform approximation by sums of separated functions.
A common lower bound on a compact annulus permits increasing the cap.
Taking a second weak limit as the mesh tends to zero puts the probability on \(K\) with \(W(\nu)\le0\) by the same truncation.
Its ordinary energy is finite.
No bound on \(A_\Gamma\) uniform in the mesh, degree or paths is required.

### Weighted energy and the final constant

Write \(l=l(D\cup K)\), let \(\omega\) be the equilibrium of \(D\cup K\), and put \(\rho=(\omega+\iota_*\omega)/2\) and \(q=\int\log|z|\,d\nu\).
Inversion adds the two log-radius means to mutual energy.
Since \(\iota_*\omega\) is carried by \(D\) and \(\iota_*\nu\) by \(K\), the equilibrium pairings give
\[
 I(\iota_*\omega)=l,\qquad I(\omega,\iota_*\omega)=-l,\qquad
 I(\nu,\iota_*\omega)=-l-q+l=-q .
\]
Thus \(I(\rho)=-l/2\) and \(0\le I(\nu-\rho)=W(\nu)+l/2\le l/2\).
The common compact lower kernel bound and finiteness of these pairings give absolute integrability against the variation product.

For this mass-zero difference the [C0345 v172 Dirichlet identity](../../claims/Yin_C_G0345_v172.md#disk) gives the test factor \(1/(2\pi)\).
Indeed radial probability mollification of the charges averages the kernel twice, bounded above by the original by the circle mean and bounded below uniformly on the compact difference set.
Dominated convergence applies off the null diagonal.
For smooth charges the potential and gradient decay as \(O(1/|z|)\) and \(O(1/|z|^2)\) by zero mass.
Integration by parts with \(-\Delta U=2\pi(\nu-\rho)\) at the smoothed level and Cauchy–Schwarz give the test inequality on passage to the limit.
Smoothing the compact Lipschitz test preserves uniform convergence and does not increase its gradient norm.

For \(R=1/(4S_0)>e\) each annular cutoff has normalized gradient cost \(1/\log R\).
Their maximum equals one on \(K\) and has an active gradient almost everywhere, since distinct sloping pieces tie only on circles or lines and constant regions have zero gradient.
The ball bound integrated over \([r_j,Rr_j]\) with weight \(du/(u\log R)\) gives \(\int f\,d\rho\le2(R-1)S_0/\log R<1/(2\log R)\).
The test difference is positive before squaring.
Thus \(dl/2\ge\log R(1-1/(2\log R))^2\ge\log R-1\), and for \(R\le e\) nonnegativity suffices.
This checks [v10 (7)](../../claims/Yin_C_G0855_v10.md#cover) with exactly \(d\) disks.

Set \(X=\log(1/m)\ge4\), so \(e^{4m}<2\), and put \(b=1+\log(48\cdot32)\).
Using (19) and then the grid comparison gives for every \(n\)
\[
 \frac d2(1+10^6/J)l(U_n)\ge X-2J\log 2-b .
\]
The right side is independent of \(H_0,n\), the chosen layer and all paths.
Pass to the capacity limit and then the infimum, without assuming attainment.
For \(J=\lfloor\sqrt X\rfloor\) we have \(\sqrt X/2\le J\le\sqrt X\) and \(J\ge2\).
Consequently
\[
 2X-dL(F)\le
 \frac{2(10^6X/J+2J\log 2+b)}{1+10^6/J}
 \le (4\cdot10^6+4\log 2+b)\sqrt X .
\]
This verifies (6) with an absolute threshold and constant.
Dividing by \(X\) proves the stated liminf on every such shrinking sequence, without asserting existence.
The invariance of \(dE_2\) in the radial descent of v10 supplies no corresponding identity for this infimum.
The result gives no degree-independent positive lower bound for \(m\) and no completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted question cited in v12](../../tasks/Yin_T_G0002_v1.md#contract).

### Dependency evidence, sources and limits

After the mathematical checks I compared [R1540](Yin_R_G1540_v1.md#finding) for the variational formula, lift and grid reduction, [R1533](Yin_R_G1533_v1.md#finding) and [R1530](Yin_R_G1530_v1.md#finding) for the disk, sweep and equilibrium arguments, and [R1086 v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) for filling and continuity.
I checked the operative passages of v9 directly, including the general scope of its Green identity.
No power comparison, Salem estimate or pairing budget from those claims is needed.
I compared [R0562 v172](Yin_R_G0562_v172.md#finding) for the energy sign and [R1775](Yin_R_G1775_v1.md#finding) for all the applicable v10 arguments.
The latter covers the original v10 hash above.
I also read the updated [v10 assessment](../../claims/Yin_C_G0855_v10.md#decision-squared-depth-logarithm) and the relevant passages again, SHA-256 `3BD99CB612DCD0B529969B6D92149529FE76D95208FA92D8A7F3DE4E70F5B55A`.
Omitting the appended assessment material and the four new lines in the Toeplitz and determinant sections from that text in memory reproduced the original hash.
The mathematical interfaces are unchanged.
There is no use of v12 to establish them.

I accept the classical capacity normalization at [v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) and the [v7 source locators](../../claims/Yin_C_G0855_v7.md#sources) at the scope checked in R1540.
Dim19 §3, pp. 12–13 and Saf10 Theorems 1.9 and 1.12 identify compact-set capacity and the potential bound.
Saf10 (3.14)–(3.22) and FMT24 Remark 3 after Corollary 5 match the sweep and zero-mass signs.
For v10 I used the source comparisons in R1775, including Dim19 Lemma 2.1, Pri22 (arXiv:2101.06710v1, pp. 3–7) with Robinson reported through Pritsker, [For19 (1.7)](../literature/For19/readme.md#edition) and Iok68 §4 (17) and §5.
The local proof supplies the congruence, determinant argument and limiting measure.
It imports no restriction on connectivity from Pritsker.

I checked two further primary statements for attribution and scope.

- Equation (13) is a special case of Heinz Renggli, [*An inequality for logarithmic capacities*](https://msp.org/pjm/1961/11-1/pjm-v11-n1-p26-s.pdf#page=2), Pacific J. Math. 11 (1961), 313–314, theorem on p. 313.
  The product of capacities of union and intersection is bounded by the product for the two compact sets.
  The intersection here contains \(D\) and has capacity at least one, so taking logarithms and iterating gives (13).
  For the exterior-domain comparison in §2 one must in general take the unbounded component of the intersection of the two exteriors.
  Two proper closed arcs covering a circle with overlaps leave its center in both separate exteriors but outside the exterior of their union.
  The direct proof in v12 avoids this issue.
- For comparison with (14)–(15), Steffen Rohde and Carto Wong, [*Half-plane capacity and conformal radius*](https://arxiv.org/pdf/1201.5878v1#page=3), arXiv:1201.5878v1, Theorem 1.2 and the dyadic discussion on pp. 3–4, compare the negative log conformal radius with hyperbolic neighborhood area.
  Their disk complement must be simply connected and the removed set in \(1/2<|z|<1\).
  Inversion of the detached paths here need not give such a domain, and clipping permits equality at \(1/2\).
  That theorem supplies no general substitute for the packing proof.

The Renggli attribution is absent from the fixed candidate.
Both source entries were absent from the bibliography at inspection.
These are citation and comparison matters only, with the local mathematical proofs checked above.
I did not audit the original external proofs, establish priority, perform proof-assistant verification or assess later claim versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v12.md#statement) | All hypotheses, occurrence counts, exterior parity, unrestricted compact competitors, (6) and the liminf. |
| [Finding](#finding) | [Green energy](../../claims/Yin_C_G0855_v12.md#green) | Admissible trials and scaling, (13), (14) and the full compact-set equilibrium scope. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_G0855_v12.md#paths) | Decreasing square unions, fillings, parity, path existence, clipping and capacity comparison. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_G0855_v12.md#boxes) | Entire graph, boundary incidences, scales and finite-family estimate (15). |
| [Finding](#finding) | [Local measures](../../claims/Yin_C_G0855_v12.md#local) | Separation, first exit, lift, moment and uniform integral (16) including singularities. |
| [Finding](#finding) | [Energy sum](../../claims/Yin_C_G0855_v12.md#sum) | Area bound (17), all interaction ranges, diagonal, ordered pairs and constants in (15). |
| [Finding](#finding) | [Cutting](../../claims/Yin_C_G0855_v12.md#truncate) | Common layer, first contacts, multiplicities, reflected pairs, (18)–(19), chain radii and total cover. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0855_v12.md#conclusion) | Both v10 applications, limit and infimum, absolute threshold and error, descent and scope limits. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_G0855_v10.md#statement) | Reciprocal input and total measure with distinct squares imposed by v12. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0855_v10.md#source) | Powered polynomials, orbit separation, congruence, integrality and nonrationality. |
| [Finding](#finding) | [Whole cuts](../../claims/Yin_C_G0855_v10.md#cuts) | All complementary components, connected pairs and (3) for the constructed compact cut. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0855_v10.md#signs) | Orientation and both Laurent expansions in (4). |
| [Finding](#finding) | [Toeplitz sections](../../claims/Yin_C_G0855_v10.md#extension) | Both signs, recurrence obstruction and unbounded nonsingular sizes. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0855_v10.md#limit) | Product integral, factorial, kernel normalization and both weak limits. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0855_v10.md#reflection) | Support, absolute integrability, inversion and (5). |
| [Finding](#finding) | [Ball mass](../../claims/Yin_C_G0855_v10.md#balls) | (6) for the equilibrium of any compact superset of the disk and its reflected average. |
| [Finding](#finding) | [Disk cover](../../claims/Yin_C_G0855_v10.md#cover) | (7) for positive radii, arbitrary overlaps and both ranges of the dilation. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0855_v10.md#descent) | Scope comparison only, invariance of the radial quantity does not transfer the infimum. |
| [Finding](#finding) | [Exterior data](../../claims/Yin_C_G0855_v9.md#statement) | Capacity, excluded locations, winding and multiplicity convention. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0855_v9.md#variation) | Both directions of (5), cutoff, attainment and mass scaling. |
| [Finding](#finding) | [Lifting and grids](../../claims/Yin_C_G0855_v9.md#power) | Probability lift, grid winding, containment and nonexpansion only. |
| [Finding](#finding) | [Disk equilibrium](../../claims/Yin_C_G0855_v8.md#disk) | (4)–(6), support, log mean and moments for all compact supersets of the disk. |
| [Finding](#finding) | [Swept energy](../../claims/Yin_C_G0855_v8.md#radial) | Lines 183–190 at contact under sweep domination, without radial selection. |
| [Finding](#finding) | [Equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | Minimum, mutual tests, zero-mass sign and signed trial inequality. |
| [Finding](#finding) | [Sweep](../../claims/Yin_C_G0855_v7.md#disk) | Kernel and single-source constant in (10). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0855_v6.md#argument) | Nested square unions and finite-diameter continuity through AC3–AC4. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Coordinatewise maximum modulus in bounded faces only. |
| [Finding](#finding) | [Expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation for a finite-energy probability. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter convention for plane compact sets. |
| [Finding](#finding) | [Determinant model](../../claims/Yin_C_G0855_v2.md#argument) | SC6 expansion only, with the two different monomial families checked in v10. |
| [Finding](#finding) | [Dirichlet energy](../../claims/Yin_C_G0345_v172.md#disk) | Mass-zero test inequality only, including smoothing and normalization. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Dim19 Lemma 2.1 attribution only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Monic one-variable total logarithmic measure. |
