---
author: Yin
---

# Independent whole-proof review of exterior powers and pairing costs

<a id="finding"></a>
## Finding on Yin_C_G0855_v9

At 2026-12-12T22:03 UTC I completed this independent mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0855_v9.md), lines 1–285, SHA-256 `5CC43EE64ED6D23FA4E0484A6DB937B2303E4A2DBA570D211DF52DC9C7D279F1`.
I worked outside proof development and repair, with the specified candidate, review instructions and necessary mathematical inputs.
I received no proposer discussion, defense or earlier verdict on this candidate.
I checked the arguments and dependency premises and formed my findings before consulting the earlier reviews of those premises.

**I recommend a proved assessment of (3), (5), (6), (10) and the stated endpoint and convergence conclusions.**
These hold for the full quantifiers in the [statement](../../claims/Yin_C_G0855_v9.md#statement), including repeated labels and power collisions.
I found no blocking mathematical or source gap.
Line 284 needs a precise reading.
Dropping the common budget can destroy uniform decay in the upper bound and hence the equivalence.
I would reject a separate assertion that the lower estimate requires a budget.
I give both checks below.
This finding makes no adoption.

### Competitors and branching

For \(F\) as stated, \(0\le L(F)\le R\) since the unit disk has capacity one and the disk of radius \(e^R\) is admissible.
For simple locations \(a\), the radicand \(\prod_{a\in F}(1-a/z)\) has value one at infinity and logarithmic derivative with periods
\[
  2\pi i\sum_{a\in F}(\operatorname{ind}_\gamma a-\operatorname{ind}_\gamma 0).
\]
A simple zero or pole of the radicand cannot lie in the continuation domain of the square root.
On the root-free exterior, exponentiation of half the integrated logarithmic derivative from a base point gives the normalized germ independently of the path exactly for even corrected sums.
Signs of simple exponents disappear modulo two, and each point of the connected disk has the index at zero.
This accounts for odd exterior cardinality.
The definition for multisets retains exclusion of every location even when its multiplicity is even and its local sign is trivial.
Only winding on the unbounded complement is required.

### Signed energy and contact with the disk

I checked [v7, (5)–(6)](../../claims/Yin_C_G0855_v7.md#energy) with \(I\) the ordinary energy for \(\log(1/|z-w|)\).
The circle probability \(\lambda\) supplies a finite-energy competitor for every \(H\) here.
In the [v4 expectation argument](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces), each of the \(m(m-1)/2\) logarithmic distances has mean \(-I(\nu)\), giving \(I(\nu)\ge-\log\operatorname{cap}H\).
Conversely the empirical probability of a maximizing \(m\)-tuple, with the kernel capped above at \(N>0\), has energy at most
\[
    N/m-(1-1/m)\log D_m(H)
\]
where \(D_m\) is the maximum Vandermonde modulus raised to \(2/[m(m-1)]\).
The capped kernel is continuous on the compact square, including the diagonal.
Weak convergence along a subsequence and then monotone convergence after a lower shift give an equilibrium \(\omega\) of energy \(V=-l(H)\).

First variation gives \(I(\omega,\nu)\ge V\) for each finite-energy probability on \(H\), also if the mutual integral is infinite.
Testing normalized restrictions of \(\omega\) and taking its mean gives \(U^\omega=V\) almost everywhere for \(\omega\).
Lower semicontinuity gives \(U^\omega\le V\) on the support.
For \(z\) approaching a support point \(p\) from outside, a nearest support point \(y\) has \(|y-w|\le2|z-w|\) on the support.
The upper error relative to \(U^\omega(y)\) in a ball about \(p\) is at most \(\log 2\) times its mass, and off the ball the log ratio tends uniformly to zero.
Atomlessness and the maximum principle, with decay at infinity, give the global upper bound, hence equality in the mutual test.
The compact lower kernel bound now gives absolute integrability of the mutual pairings in v7.

For a measure of mass zero with absolute log integrability against the variation product, the Gaussian representation in v7 has the correct sign.
The constant kernel cancels, each Gaussian has nonnegative quadratic form by the uniformly convergent monomial expansion on a compact support at fixed parameter, and every truncated integral is dominated by the absolute logarithm.
The diagonal has zero variation product mass.
Thus \(I(\chi-\omega)\ge0\) for the signed trial of mass one.
The positive summand on \(H\) pairs with \(\omega\) at \(V\) times its mass, and the mutual integral of the subtracted measure with \(\omega\) is at most \(V\) times its mass.
It follows that \(I(\omega,\chi)\ge V\) and \(I(\chi)\ge V\).
There is no bound on the positive mass in this argument.

For fixed exterior \(w\) put \(v=1/\bar w\).
The [single-source sweep in v7, (10)](../../claims/Yin_C_G0855_v7.md#disk) has density \((|w|^2-1)/|u-w|^2\) against \(\lambda\) at \(|u|=1\).
Poisson integration gives \(U^{\beta_w}(z)=-\log|z-v|\) outside and \(-\log|1-\bar z v|\) inside, with matching circle limits by bounded density for that \(w\).
Since \(|z\bar w-1|=|w||z-v|\), the potential of original minus swept charge is \(G(z,w)-\log|w|\) outside and \(-\log|w|\) on the circle.
The squared numerator exceeds the squared denominator by \((|z|^2-1)(|w|^2-1)\), giving the stated positive kernel and factor \(1/2\).

For the trial in [v9, (5)](../../claims/Yin_C_G0855_v9.md#variation), first impose the cutoff \(1+\eta\).
The swept density is then bounded uniformly for the retained sources.
Finite Green energy implies finite ordinary energy since the log numerator is bounded there.
The circle singularity is integrable against bounded densities, and the separated mixed terms are finite.
The constant \(-M(\tau)\) integrates to zero against \(\tau-\beta\tau\) and to \(-M(\tau)\) against \(\lambda\).
Thus the mass-one trial \(\lambda+\tau-\beta\tau\), whose positive summand lies on \(H\), has energy \(I_G(\tau)-2M(\tau)\) since \(I(\lambda)=0\).
Both \(M\) and \(I_G\) increase separately to their uncut values as \(\eta\downarrow0\).
The moment stays finite by compactness, so infinite energy gives objective \(-\infty\).
No finite ordinary energy of an arbitrary uncut trial is assumed.

For the reverse inequality I checked [v8, (4)–(6)](../../claims/Yin_C_G0855_v8.md#disk) for general \(H\supset D\).
Area on the open disk has finite energy after normalization, so the global upper bound and mutual equality force equality area-almost everywhere.
The super-mean inequality averaged in radius gives equality at every interior center.
Subtracting the value at zero from the circular mean at \(r<1\) gives \(-\int_{|w|<r}\log(r/|w|)\,d\omega(w)=0\), excluding all open-disk mass.
The circle mean formula includes \(|w|=r\), and a lower shift permits interchange of the integrals.
Evaluation at zero now gives \(M(\sigma)=l(H)\).
On smaller disks the uniformly convergent logarithm series has constant real part, so all moments \(\int w^{-j}\,d\omega(w)\) vanish for \(j\ge1\).
These are the negative Fourier moments of the probability \(\omega|_D+\beta\sigma\) by Poisson integration.
Conjugation and density of trigonometric polynomials identify it with \(\lambda\).

Consequently \(\sigma\le\omega\) and \(\beta\sigma\le\lambda\).
The self-energies of \(\omega,\lambda\), their mutual energy \(-l(H)\) and the compact lower bound control every absolute logarithmic pairing of the two restrictions and sweeps.
This is exactly what the [identity in v8, lines 183–190](../../claims/Yin_C_G0855_v8.md#radial) needs, independently of any ray or distance selection there.
Integrating the single-source formula gives
\[
 I_G(\sigma)=I(\sigma-\beta\sigma)=I(\omega-\lambda)
             =-l(H)+2l(H)=l(H).
\]
It requires no uniform separation or boundary differentiation.
This proves attainment in (5), also for \(l(H)=0\).
A nonzero exterior measure has strictly positive Green energy, so maximizing over its nonnegative multiples gives \(M^2\le l(H)I_G\) for finite energy, with the zero measure immediate.

### The angular minimum and the coefficient in (6)

Factoring \(4e^{a+b}\) out of both squared moduli gives \((t_++X)/(t_-+X)\) as the exponential of \(2G\).
The powered ratio uses \(T(t_\pm)\) and \(Y\) because squaring the hyperbolic sine removes the sign of \(a-b\).
For \(t=\sinh^2u\), factoring \(e^{2ku}-1\) gives the product in [the kernel proof](../../claims/Yin_C_G0855_v9.md#kernel).
Each squared modulus is \(t+\sin^2(\pi j/k)\).
The \(j=0\) factor is \(t\), and \(T(t)/t\to k^2\) normalizes all remaining factors with their multiplicities.
Each reciprocal factor is positive, decreasing and convex, so the product has \(q'\le0,\ q''\ge0\).
The expansion \(T(t)=k^2t(1+(k^2-1)t/3+O_k(t^2))\) gives the asserted initial derivative.

For \(X>0\), multiplying \(B'\) by \((t+X)^2\) gives \(X-(Y/k^2)[q-(t+X)q']\), whose minimum is at zero since the bracket has derivative \(-(t+X)q''\).
For \(Y=0\) this is \(X\).
Otherwise its initial nonnegativity is equivalent to
\[
 k^2/Y-1/X\ge(k^2-1)/3.
\]
The distance to \((\pi/k)\mathbb Z\) is at most that to \(\pi\mathbb Z\).
Hence reducing to the signed nearest difference \(v_0\) preserves \(Y\) and decreases or preserves \(X\), so gives a lower bound for the left side.
Here \(0<|v_0|\le\pi/(2k)\), including either tie.
Twice differentiating the logarithm of the absolute sine product and removing the \(j=0\) term gives the sum of \(\csc^2(v_0+j\pi/k)\) for \(1\le j<k\).
The arguments stay inside \((0,\pi)\), where the second derivative of \(\csc^2 x\) is \(2\csc^2 x(1+3\cot^2 x)>0\).
Reflection \(j\mapsto k-j\) makes the sum even, including the middle term for even \(k\).
At zero its value is \((k^2-1)/3\) from \(\csc^2 x=x^{-2}+1/3+O(x^2)\).
This proves monotonicity of \(B\).

When \(z^k=w^k\), (6) compares extended values directly, including \(+\infty\ge+\infty\) on the original diagonal.
Otherwise \(B(t_-)>0\) for \(X>0\), since a zero requires both \(a=b\) and \(Y=0\).
The identity \((T+Y)/(t+X)=k^2B/q\) also holds at zero.
Taking half the log ratio adds the nonnegative \(B\)-term to
\[
 h(a,b)=f((a+b)/2)-f((a-b)/2).
\]
For \(X=0\) off the collision set \(a\ne b\), and direct cancellation gives \(h\) exactly.
For \(a=b\) and \(v\to0\) through noncollisions, \(B(0)=Y/(k^2 X)\to1\) and \(B(t_+)\to1\).
Thus the limiting minimum is \(f(a)\), with no subtraction of infinities.

Writing \(p(u)=u^3\cosh u/\sinh^3u\), I obtain \(f'''(u)=2[p(ku)-p(u)]/u^3\).
Negativity of \(p'\) is equivalent to positivity of \(u(3+2\sinh^2u)-3\sinh u\cosh u\).
Its derivative is \(4\sinh u(u\cosh u-\sinh u)>0\) since the inner difference starts at zero and has derivative \(u\sinh u\).
Evenness and smooth extension of \(f\) make both pure second derivatives of \(h\) equal to
\[
 \tfrac14\big(f''((a+b)/2)-f''((a-b)/2)\big)\le0
\]
on the closed square, including the diagonal.
The zero values on the axes give \(h(a,b)\ge(a/R)h(R,b)\ge ab f(R)/R^2\).
The same positive inner difference proves strict increase of \(\sinh u/u\).
Expansion gives \(A_k(R)=(k^2-1)/6-(k^4-1)R^2/180+O_k(R^4)\) for fixed \(k\).
The limit \(a=b=R,\ v\to0\) tests the coefficient in (6) at the endpoint.

### Lifting, filling and the winding condition in (3)

For the [lifting argument](../../claims/Yin_C_G0855_v9.md#power), a finite Borel partition of small mesh gives atomic approximations by placing each part's mass at one point of it.
Each such probability lifts by surjectivity.
Weak sequential compactness on the compact metric source and continuity of pushforward give a lift of the limit.
For \(z\mapsto z^k\), \(D\) maps onto \(D\) and its full preimage is \(D\).
Restricting the completed lift therefore commutes with pushforward even for boundary mass.
The lifted exterior \(\tau\) has moment \(l'/k\), and its product pushes to the product of the exterior equilibrium restriction.
Its image energy is \(l'\), so nonnegative integration of (6) gives \(I_G(\tau)\le l'-A_k(R)(l'/k)^2\), in particular finiteness.
The powered diagonal is null for that product by finite energy.
The scaling inequality now gives
\[
   (1+A_k(R)l(H))(l')^2\le k^2l(H)l'.
\]
For \(l'>0\) division gives the claimed direction, and for \(l'=0\) the bound holds by nonnegativity.

I checked the [v5 filling proof](../../claims/Yin_C_G0855_v5.md#argument) beyond its finite-graph setting at precisely the step used here.
Every bounded complementary component of a compact set has compact closure and boundary in that set.
Successive coordinatewise polynomial maximum modulus therefore preserves every maximal Vandermonde product under filling, also for infinitely many holes.
Only finitely many coordinates are moved.
The [v6 dyadic unions](../../claims/Yin_C_G0855_v6.md#argument) include all incident squares, decrease by the parent relation and lie within the mesh diagonal of \(H_0\).
For each fixed tuple size the maximum converges by compactness of maximizing tuples.
The finite diameters decrease in tuple size by multiplying all one-point deletions, each pair appearing \(m-1\) times for an \((m+1)\)-tuple.
The limiting capacity is bounded above by each \(D_m(H_0)\) and below by inclusion, giving convergence to \(\operatorname{cap}H_0\).
All capacities are at least one, so the log limit survives filling.

Each filled union contains all labels and inherits the winding condition by inclusion of the new exterior in the original one.
It has finitely many components since the union does and each filled face attaches to its boundary.
Distinct components are compact and positively separated.
A fine closed-square cover of one component contains it in its interior, including at grid vertices, and avoids the others.
After cancelling opposite edges the remaining directed graph is balanced, so decomposes into closed polygonal walks, also at point contacts.
Every remaining edge and vertex lies outside the filling and thus in the unbounded complement.
Off grid lines their total index is the sum of the oriented square indices, equal to one inside the cover and zero outside.
Local constancy extends these values to the covered component and the others.
For a component disjoint from \(D\) the summed index at zero vanishes, forcing even label count.

Radial clipping at \(e^R\) decreases or preserves both \(|r-s|\) and \(rs\) in the squared distance \((r-s)^2+2rs(1-\cos\theta)\).
Hence clipping cannot increase any finite diameter.
The clipping fixes the disk and all labels, including equality at the cutoff.
Under clipping and then powering, each original component has connected image and each test loop has constant index there.
The disk component contributes zero after correction and every other component contributes an even multiple of an integer.
This counts original labels even if images merge and proves both admissibilities.
Since \(x\mapsto k^2x/(1+A_k(R)x)\) is increasing and continuous on \(x\ge0\), the compact bound passes first to the log limit for \(H_0\), then to the infimum.
Neither attainment of \(L\) nor path connectivity of an arbitrary original compact component was used.

### The lower pairing bound

For \(\delta>0\) set \(s=s_0/4\) with \(s_0=\min(1,\delta)\).
The [graph argument](../../claims/Yin_C_G0855_v9.md#pairing) uses separate label vertices even at coincident locations.
Inductively an odd label subtree leaves only its own root and an even one leaves none.
Two unmatched child roots are within \(2s\) by the parent, and a last child can use the parent at cost at most \(s\).
At the disk root each remaining child can be a singleton of cost at most \(s\).
Without an odd component away from the disk this would give \(\delta\le2s=s_0/2<\delta\), including \(\delta\ge1\).

Write \(U\) for the distinct locations of such an odd component.
All copies at each location belong to it, and every outside label and the disk are more than \(s\) from \(U\).
The filling \(K\) of an arbitrary competitor contains every label and has only the original unbounded domain as complement.
The distance image of \(K\) is compact and contains zero.
A missing positive level up to and including \(s/2\) would give a missing open subinterval of \((0,s/2)\).
Only finitely many radii cause tangencies or triple intersections, by pair distances and circumradii of noncollinear triples.
At any other omitted radius the boundary arcs of the union meet in piecewise smooth loops outside \(K\).
With the interior on the left, including clockwise hole boundaries, their summed index equals the interior indicator away from the boundary.
This follows also by counting signed crossings on a generic ray to infinity.
Summing the winding conditions counts exactly the odd number of labels in the component, a contradiction.

Thus the distance map from the compact sublevel set onto \([0,s/2]\) lifts the arcsine probability.
The [interval energy in v4](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) is \(\log(4/d)\) for length \(d\) by the cosine parametrization and the circle logarithmic mean, including integrable endpoint singularities.
Here it is \(\log(8/s)\).
The distance to \(U\) is 1-Lipschitz, so original distances dominate projected distances and the projected diagonal is null by atomlessness.
The lifted probability \(\nu\) lies at radii between \(1+s/2\) and \(e^B+1\), since every center has log radius at most \(B\) and \(s\le1/4\).
The numerator bound \(1+(e^B+1)^2\) and (5) give
\[
 M(\nu)\ge\log(1+s_0/8)\ge s_0/9,\qquad
 l(K)\ge\frac{M(\nu)^2}{I_G(\nu)}
       \ge\frac{s_0^2}{81\log(32(1+(e^B+1)^2)/s_0)}.
\]
The middle moment estimate uses \(\log(1+x)\ge x/(1+x)\).
Thus \(c_B=1/81,\ C_B=32(1+(e^B+1)^2)\) work after taking the infimum, uniformly in label count.

### The upper bound and endpoints

A minimizing partial pairing exists by finiteness.
In the [segment competitor](../../claims/Yin_C_G0855_v9.md#segments) the two indices of each pair agree, and a singleton has the disk index.
Segments may intersect each other or the disk.
If \(\delta=0\) there are no exterior singletons and every pair is coincident.
The finite extra set carries no mass of a finite-energy probability, so \(l(H)=L(F)=0\), also for the empty list.

For \(0<\delta\le1/4\), the near part contributes at most \(\log(1+\sqrt\delta)\le\sqrt\delta\) to \(M(\sigma)\).
First membership in a finite ordered list of closed segments gives Borel pieces on the far part.
On each piece the numerator is at least \((1+\sqrt\delta)^2-1\ge2\sqrt\delta\) and the distance is at most \(\delta\).
With \(d_\delta=\log(1/\delta)>0\), this gives \(G\ge d_\delta/2+\log 2\).
Cross terms are nonnegative, so \(\sum_j w_j^2\le2l/d_\delta\).
Convexity of the modulus puts each segment maximum at an endpoint, and the contributing exterior endpoints use distinct labels, so \(\sum_j b_j\le B\).
Consequently
\[
 l=M(\sigma)\le\sqrt\delta+B\sqrt{2l/d_\delta}
    \le\sqrt\delta+l/2+B^2/d_\delta .
\]
This gives both factors of two in (10) for \(L(F)\le l\), with no division by \(l\) and no loss at \(\delta=1/4\).
For a common \(B\), the upper estimate tends to zero with \(\delta\).
The lower estimate is bounded away from zero whenever \(\delta\) is bounded away from zero, proving the converse and the exact zero criterion.

### What the budget controls

I tested [line 284](../../claims/Yin_C_G0855_v9.md#scope) separately from the displayed claims.
The lower bound alone can even use absolute constants.
For the same lift, \(|z\bar w-1|\le2|z||w|\) gives
\[
 I_G(\nu)\le\log(64/s_0)+2M(\nu).
\]
Since \(x^2/(c+2x)\) increases for \(x\ge0,\ c>0\), substitution of \(s_0/9\) for the moment gives the lower bound with \(c_B=1/81,\ C_B=64e^{2/9}\) for all lists.

For the upper estimate take \(2n\) real labels \(r_j=2+j/(2n)\), \(0\le j<2n\).
Adjacent pairing and the minimum separation give \(\delta=1/(2n)\).
Every filled competitor meets each radius in \(E=\bigcup_{j=0}^{n-1}[r_{2j},r_{2j+1}]\).
The endpoints are labels, and a missed interior circle would have an odd number of labels outside it, violating corrected winding.
The union has length \(1/2\), so \(2\,dr\) on \(E\) is a probability.
Lift it under the modulus map from the compact part of the filling with radii in \(E\).
The moment is at least \(\log 2\), the kernel numerator is at most \(10\), and the ordinary log energy is at most \(2\int_{-1}^1-\log|t|\,dt=4\) by radial projection.
Thus (5) gives \(L(F)\ge(\log 2)^2/(\log 10+4)\), even though all radii are below three and \(\delta\to0\).
This explains the need for a restriction for the two-sided conclusion on arbitrary lists.
It establishes no necessity of bounded total log radius for each particular family.

### Source completeness and limits

I checked the following primary passages at statement, normalization and applicability depth.
I accept the classical inputs at those scopes, without a complete external proof audit or a priority claim.

- [Dim19, arXiv:1912.12545v1, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) confirms the [v2 capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) on compact sets.
  Simple connectivity concerns the further mapping-radius assertion.
- [Saf10, arXiv:1010.3760v1](https://arxiv.org/pdf/1010.3760v1), pp. 171–174, Lemmas 1.6–1.7, Theorems 1.9 and 1.12 and Examples 1.10–1.11 match weak compactness, the energy sign, transfinite diameter, the global potential bound, circle mean and interval normalization.
  Theorem 3.1, p. 183, is a constant-potential criterion for a finite-energy probability with equality quasi-everywhere.
  The direct argument above needs no assumption of pointwise equality on an irregular compact set.
  Equations (2.3)–(2.4) and the super-mean discussion on pp. 179–180 justify the disk tests.
  Equations (3.14)–(3.22) and Example 3.8, pp. 188–189, give the sweep convention, with \(+\int\log|w|\,d\tau(w)\) for swept minus original on the disk.
  The project verifies the individual exterior identity and handles accumulation by integrability.
- [FMT24, pp. 685–686 and Remark 3 after Corollary 5, p. 695](https://link.springer.com/content/pdf/10.1007/s11118-024-10125-9.pdf#page=11) gives the nonnegative sign for zero mass with absolute log integrability against the variation product, here in dimension two.
  This confirms the [v7 attribution](../../claims/Yin_C_G0855_v7.md#sources).
  The local Gaussian argument already supplies the sign, reversing the log-distance convention of [C0858 v10](../../claims/Yin_C_G0858_v10.md#capacity).
- [Nat26, DLMF (4.21.35)](https://dlmf.nist.gov/4.21.E35) identifies the finite sine product for a positive integer multiplier and complex argument.
  At \(iu\) it gives the hyperbolic product after taking moduli and the factors in \(T\) after squaring.
  At real arguments away from the zeros it gives the differentiated identity.
  This is attribution for an elementary factorization derived locally, with the angular estimate checked separately.

After forming my findings I compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole), [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole), [R1530](Yin_R_G1530_v1.md#finding) and [R1533](Yin_R_G1533_v1.md#finding) on the interfaces listed below.
Their relevant checks agree with mine.
I used the arguments at the linked physical versions directly, including the general scope of the disk identities and the extension of the filling calculation.
The [one-ray formula](../../claims/Yin_C_G0858_v12.md#minimum) and [reciprocal application](../../claims/Yin_C_G0855_v8.md#powers) are motivation only.
No two-interval density, arithmetic realization, degree estimate or later application enters this proof.
This is an agent proof review of the specified revision, without proof-assistant verification or review of downstream claims.
These geometric results leave both [Yin's G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) and the [common unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v9.md#statement) | All finite exterior multisets, corrected parity, (3), the coefficient and its expansion, (5), (6), (10), endpoints and convergence under a common budget. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0855_v9.md#variation) | Every compact superset of the disk, unconstrained finite positive measures, cutoff, signed trial, attainment at contact and scaling. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0855_v9.md#kernel) | Whole proof of (6), both products, derivative signs, angular minimum, collisions, separate concavity and constants for every integer power at least two. |
| [Finding](#finding) | [Power](../../claims/Yin_C_G0855_v9.md#power) | Probability lift, compact image bound, zero case, grid approximation, filling, winding, radial clipping, merging and infimum in (3). |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0855_v9.md#pairing) | Odd label component, complete distance interval, level boundaries, arcsine lift and constants for the lower bound in (10). |
| [Finding](#finding) | [Segments](../../claims/Yin_C_G0855_v9.md#segments) | Admissibility, zero and empty cases, measurable partition and both upper constants through the closed endpoint. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0855_v9.md#scope) | Sources and limits, including the qualification to line 284 for the lower bound alone. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Equality with transfinite diameter for plane compact sets. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation and arcsine energy for positive length. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Coordinatewise maximum modulus only, including its validity for arbitrary compact fillings. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0855_v6.md#argument) | Closed dyadic unions, exterior inclusion, fixed-size maxima and decreasing capacity continuity. |
| [Finding](#finding) | [Signed energy](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium tests and (5)–(6) with absolute integrability, zero-mass sign and arbitrary negative support. |
| [Finding](#finding) | [Sweep](../../claims/Yin_C_G0855_v7.md#disk) | Green kernel and (10) for each exterior source, including the boundary constant. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0855_v7.md#sources) | Saf10 and FMT24 at the classical capacity, equilibrium, sweep and zero-mass interfaces. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G0855_v8.md#statement) | Exterior definition of the disk problem, with multiplicity extension and simple branching checked in v9. |
| [Finding](#finding) | [Circle](../../claims/Yin_C_G0855_v8.md#disk) | (4)–(6) for arbitrary compact supersets of the disk, including moments and domination at contact. |
| [Finding](#finding) | [Green energy](../../claims/Yin_C_G0855_v8.md#radial) | Lines 183–190 for the equilibrium exterior restriction, checked without a one-ray hypothesis. |
