---
author: Yin
---

# Independent review of the capacity of unrotated Salem cuts

<a id="finding"></a>
## Whole proof of C0855 v7

At 2026-12-12T21:09 UTC I completed this independent mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0855_v7.md), SHA-256 `153A5E09F982636B71263D9D3363E4556F8BDC71BB6A5556C319EA7FBCD784DA`.
I did not participate in developing or repairing the proof and received no proposer discussion, defense or earlier verdict on v7.
I formed my findings from the candidate, its mathematical inputs and the relevant source passages before consulting the earlier project reviews of the inputs.

**I recommend a proved assessment of (1)–(4) and the stated sequence consequence.**
I found no blocking mathematical or source gap.
For each actual Salem input of degree \(d\ge4\) with \(0<\mu=\log M(P)\le1\), every member of each of the three classes satisfies (2).
It is the infimum in each class that lies in \([L(\mu)-\delta,L(\mu)]\).
The estimate \(\delta\le300(\log d)/d\) uses \(d\ge55\).
The expansion of \(L\) itself holds for real \(\mu\downarrow0\), independently of the existence of Salem inputs approaching one.

The fixed text declares `#statement` twice, through the explicit anchor on line 10 and the heading on line 11.
Both point to the same mathematical statement, but the repository checker requires a unique target.
The statement binding therefore uses the unique title anchor and specifies the statement through line 78 of the hashed input.

### Branch points and scope

The Salem conjugates occur in inverse pairs, since conjugation pairs the neutral roots and irreducibility excludes \(1,-1\).
Thus the polynomial is monic reciprocal of even degree with constant term one.
A collision at any positive power would persist under an automorphism sending one of the distinct conjugates to \(e^\mu\), forcing a second conjugate of that modulus.
Hence every power retains degree \(d\).
The squared and fourth-power orbits would coincide if they intersected, whereas their maximum moduli are different.
Their product polynomial in \(z\) is Galois invariant with algebraic integer coefficients and has the \(2d\) simple roots of \(\mathcal B\).
There are \(N=2d-4\) neutral roots and two expanding roots contributing \(2\mu+4\mu=6\mu\) in total.

In [C0858 v8](../../claims/Yin_C_G0858_v8.md#statement) the plus germ gives precisely \(F(z)\) after \(x=1/z\).
The factors \(z^{-d}\) cancel in \(F^2\), which has only the displayed simple zeros and poles, with neither zero nor infinity a branch point.
An exterior continuation still squares to this rational function by the identity theorem, so it avoids every such point and never vanishes.
Inversion of the germ therefore gives the equivalence with [C0855 v5](../../claims/Yin_C_G0855_v5.md#statement) for mask \(\{0\}\) in both directions.

The [nodal set comparison](../../claims/Yin_C_G0858_v10.md#harmonic) uses only the odd harmonic primitive on the connected double cover.
Simple branching makes the cover connected, and deleting the two poles leaves it connected.
The \(d-1\) holomorphic lower monomials have an injective real period map by constancy of a global harmonic primitive on the compact surface.
The target has real dimension \(2d-2\) by the lifted triangulation, so the real periods of the leading term can be cancelled.
Its residues \(-1,+1\) give opposite logarithms and the involution negates the differential.
Thus a disk in the projected zero set away from branch values would give zero on both lifts, contradicting unique continuation and those poles.
This verifies \(D_\mu\ne K_0\) without invoking an extremality or determinant theorem.

### The sign and support in (5)–(6)

For the kernel \(\log(1/r)\), integrating the exponential difference with \(dt/(2t)\) gives the sign in v7, the negative of the log-distance sign in [C0858 v10](../../claims/Yin_C_G0858_v10.md#capacity).
For each \(r>0\) the difference has constant sign, so every truncation is dominated by \(|\log r|\).
Absolute integrability excludes diagonal mass for the total variation product.
On finite truncations the constant kernel drops out for mass zero and the Gaussian expansion gives nonnegative multiples of squares of real weighted moments.
Uniform convergence on the compact support for fixed \(t\), followed by dominated convergence in the distance variables, proves the asserted nonnegativity.

For a compact \(H\) carrying a finite-energy probability, the kernel is bounded below and its increasing upper truncations are continuous including on the diagonal.
Weak compactness and convergence of probability products give a minimizer \(\omega\).
The expected log Vandermonde gives \(-I(\omega)\le\log\operatorname{cap}H\), in particular positive capacity.
For a maximizing \(l\)-tuple, the diagonal contributes \(M/l\) to the capped empirical energy and the off-diagonal part is at most \(-(1-1/l)\log D_l(H)\).
Taking a weak limit first and then increasing the cap \(M\) proves equality with \(V=-\log\operatorname{cap}H\).

The first variation against finite-energy probabilities on \(H\) gives mutual energy at least \(V\), also valid for an infinite mutual integral.
Normalized restrictions of \(\omega\) inherit finite energy, so \(U^\omega=V\) almost everywhere for \(\omega\) by this inequality and its mean.
Lower semicontinuity then gives \(U^\omega\le V\) on the support.
As \(z\) approaches a support point \(p\) from outside the support, a nearest support point \(y\) satisfies \(y\to p\) and \(|y-w|/|z-w|\le2\) on the support.
The upper error on \(B(p,h)\) is at most \(\omega(B(p,h))\log 2\), tending to zero by atomlessness, and the remaining log ratio tends uniformly to zero at fixed \(h\).
The maximum principle on all complementary components with decay at infinity gives the global upper bound and hence (5).

In particular, for \(m_\pm=\chi_\pm(\mathbb C)\),
\[
 I(\omega,\chi_+)=m_+ V,\qquad I(\omega,\chi_-)\le m_- V .
\]
The first formula uses support on \(H\) and normalization of the positive summand, with zero mass immediate.
The second holds on any compact support.
The lower kernel bound there and the global potential bound give absolute mutual integrability with \(\omega\).
Thus \(I(\omega,\chi)\ge V\) because \(m_+-m_-=1\), and \(I(\chi-\omega)\ge0\) implies \(I(\chi)\ge V\).
This verifies (6) even when the subtracted mass lies off \(H\).

### The comparison set and the swept measure

The inverse roots of \(J\) have product one and avoid the circle off \([-2,2]\), so exactly one lies outside.
There \(J'\ne0\), and \(J\) maps the detached segment increasingly onto \([a,b]\).
All four endpoints are distinct for \(\mu>0\).
The gap mean \(\xi\) is strictly between \(2\) and \(a\).
The normalized square root has upper values \(-i\sqrt{|R|}\) on the left and \(+i\sqrt{|R|}\) on the right, and is negative on the gap.
The lower minus upper jump of the quotient divided by \(2\pi i\) gives precisely (7).
The endpoint circles cost \(O_\mu(\sqrt r)\) and the coefficient at infinity gives unit mass.

The inverse square root endpoint bounds give ball masses \(O_\mu(\sqrt h)\) and uniformly vanishing logarithmic truncation error for each fixed \(\mu\).
The real tangential differential vanishes inside the intervals and the gap integral is zero by the definition of \(\xi\).
Continuity extends the common value \(\ell\) to all endpoints.
Thus \(\rho\) has finite energy, (5) identifies \(\ell=\log\operatorname{cap}E\), and \(g=p-\ell\) is nonnegative by the minimum principle.

The lift \(\sigma\) has mass \(\rho([a,b])\), with no renormalization.
For \(r\in S_\mu\), adding \(G(z,r)\) to \(\log|J(z)-J(r)|\) leaves
\[
  2\log|z-r^{-1}|+\log r-\log|z|.
\]
This holds under the integral also on the slit by the endpoint bounds and atomlessness.
The remaining terms are harmonic for \(|z|>1\), so the difference in (8) vanishes by inversion, removal of the bounded singularity at infinity and zero boundary values.
Since \(J(z)/z\to1\), the limit at infinity gives \(\ell=\int\log r\,d\sigma\) with no multiplicity factor.
On the slit \(G\sigma=\log r\), giving \(I_G(\sigma)=\ell\), and everywhere \(G\sigma\le\log^+|z|\).

For \(v=1/\overline w\), the Poisson formula yields the two potentials of \(\beta_w\) in v7.
The equalities \(|z\overline w-1|=|w||z-v|\) and \(|z-w|=|w||1-\overline z v|\) give the constant \(-\log|w|\) in (10), including the continuous circle limits.
No point mass is assigned finite self-energy.
Separation permits differentiation under the integral at the circle from outside.
The derivative of \(G(e^tu,r)\) at \(0+\) is \((r^2-1)/|u-r|^2\), so the contact inequality \(G\sigma(e^tu)\le t\) gives \(\beta\sigma\le\lambda\).
The measure \(\lambda-\beta\sigma+\sigma\) is positive of mass one and has constant potential \(-\ell\) on the entire disk and slit.
Its energy is finite, and (5) gives (11).

### The graph estimate and every term of (1)

I checked [DC5](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) on the full product polynomial.
Incoming nearest-neighbor directions in the plane are at least \(\pi/3\) apart, including ties.
The undirected degree is at most seven, so at most twelve neighboring edges forbid colors at each greedy step.
There are at most thirteen matchings and each edge occurs at most twice in the directed sum.
For each matching \(T\) restricted to lengths below one, the disjoint Vandermonde row differences divide out exactly the corresponding distances in absolute value.
With \(M_i=\max(1,|b_i|)\), the unchanged row norm is at most \(\sqrt n M_i^{n-1}\) and the divided row norm at most \(n^{3/2}\max(M_i,M_j)^{n-1}\) by the geometric sum.
Bounding both size factors by \((M_iM_j)^{n-1}\) and applying Hadamard gives
\[
  1\le |\operatorname{Vandermonde}|
   \le \prod_{\{i,j\}\in T}|b_i-b_j|\,
       n^{n/2+|T|}\exp(2(n-1)6\mu).
\]
Here the lower bound is the square root of the modulus of a nonzero integer discriminant.
Since \(|T|\le n/2\), the total nearest-distance cost is at most \(26n\log n+312n\mu\).

With nearest distances \(h_i\), the [DC6–DC8](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) radii \(r_i=\min(\mu,h_i)/(8n)\) are strictly below the distance to the other root on each chosen path.
Projection covers an interval of length \(r_i\) and first-hit sublevel sets are images of compact initial path segments intersected with this interval.
The arcsine energy is \(\log(4/r_i)\) by the cosine parametrization and the circle logarithmic mean, also matching Saf10, Example 1.11.
The Borel lift cannot decrease distances, so its energy is at most \(\log(4/r_i)\le\log(32n/\mu)+\log^+(1/h_i)\).
For distinct centers the relative displacement is at most \(1/(4n)\), costing at most \(1/(2n)\) in mutual energy.
The full ordered off-diagonal energy is \(-\log|\operatorname{disc}|\le0\).
Removing \(2\cdot4N+4\cdot3\) pairs costs at most \((8N+12)L_0\) since all distances are at most \(2e^4\).
The \(N\) self-terms, the full separation cost and this deletion cost divide by \(N^2\), while \(N(N-1)/N^2\le1\) bounds the multiplier of the displacement cost.
This gives [DC9](../../claims/Yin_C_G0855_v4.md#neutral-root-energy-for-the-original-rotated-polynomial) exactly as needed in (12), also for \(d=4\), with no discrepancy estimate or large-degree threshold.
The support lies in the claimed annulus by the radius bound.

The path from \(e^{4\mu}\) must reach radius at most \(e^{2\mu}\).
First hitting times are nonincreasing with the target radius by continuity, so the selected lift is Borel and its pushforward \(\tau\) is supported on the closed graph with radial marginal \(\sigma\).
For exterior points the kernel identity preceding (13) follows by subtracting \(|z-w|^2\) from \(|z\overline w-1|^2\).
Alignment minimizes distance, hence maximizes the Green kernel and the Poisson kernel at fixed radii.
Integration gives \(G\tau(z)\le G\sigma(|z|)\), \(I_G(\tau)\le L\) and \(d\beta\tau/d\lambda\le(d\beta\sigma/d\lambda)(1)\le1\).
The Green comparison allows an infinite diagonal by nonnegativity.

For each fixed \(\mu>0\), \(|z\overline w-1|\) on the transported support is between \(e^{4\mu}-1\) and \(e^{8\mu}+1\), so finite Green energy gives absolute logarithmic integrability there.
The neutral support is separated from it by at least \(e^{2\mu}-1-\mu/(8n)>0\).
For a bounded circle density, absolute log integrals are bounded on compact sets by the bounded positive part of \(\log|z-u|\) and its circle mean \(\log^+|z|\).
This covers even overlap of the neutral measure with the swept charge and the latter's self-pairing.

Thus \(\gamma=\tau-\beta\tau\) has mass zero and \(U^\gamma=G\tau-L\).
Integration against \(\gamma\) gives \(I_G(\tau)\) because \(G\tau\) vanishes on the circle.
Integration against \(\nu_0\) gives at most \(-L+\mu/(8n)\) by the annulus bound.
The positive summand \(\nu_0+\tau\) is supported on \(K\), and \(\nu_0\) already witnesses positive capacity.
Since each \(\beta_w\) is a probability, the swept term has mass \(\tau(\mathbb C)\), leaving total mass one.
The cross term occurs twice, giving \(I(\nu_0+\gamma)\le\epsilon-L+\mu/(4n)\).
Consequently (6) gives (2) in class 1 without assuming that \(K\) supports the circle probability.

### Exterior domains, compact limits and the infima

In [v5's filling argument](../../claims/Yin_C_G0855_v5.md#argument), moving one Vandermonde coordinate at a time to the face boundary preserves the maximum by maximum modulus.
Each component of the filling is full and the finitely many components are separated.
Indeed any bounded hole of one would contain points near its boundary outside all components, which could not reach infinity in the exterior.
A thin outer neighborhood loop isolates a component, so a singleton branch point there would give odd winding of \(F^2\) and impossible sign monodromy.

I checked the boundary case in the shortest-segment step.
The exposed boundary of each filled component is connected and lies in the original graph.
For instance, thicken the chosen filled component by finitely many overlapping disks centered on it with interiors covering it and radii tending uniformly to zero, avoiding tangencies and triple boundary intersections.
The outer boundary is a single simple loop.
It avoids the other components and excludes them for sufficiently thin thickenings, by fixing paths from one point of each to infinity in the complement of the chosen full component.
These loops approach the exposed boundary in Hausdorff distance.
Every limit point lies on that boundary, and arbitrarily near each boundary point an exterior point has a path to infinity staying a positive distance from the component, forcing a nearby loop crossing on the segment back to the boundary point.
Compactness gives the asserted convergence and hence connectedness.
Only one current graph component can meet this boundary, so at least one endpoint of a shortest join is interior.
Starting there, leaving the filled component would meet the graph in the open segment, contradicting minimal distance, as would any other interior contact with the graph in that component.
Adjoining the branch points and finitely many such joins gives class 1 at no capacity increase, proving (2) for class 2.

For [v6's AC3–AC4](../../claims/Yin_C_G0855_v6.md#argument) all incident closed dyadic squares are included.
The unions decrease to \(K\) by the mesh diameter bound.
Their polygonal boundaries have the same respective unbounded domains as the unions and hence inherit admissibility by restriction.
Coordinatewise maximum modulus gives equal capacities for boundary and union.
For each fixed \(l\), compactness of maximizing tuples gives convergence of \(D_l\) to \(D_l(K)\).
The limit of the capacities is at least \(\operatorname{cap}K\) by inclusion and at most every \(D_l(K)\), whose infimum is \(\operatorname{cap}K\) by the subtuple product inequality.
The bound \(\exp(L-\delta)>0\) is unchanged at every mesh, so positivity precedes taking the logarithm in class 3.

Each loop outside \(D_\mu\) has constant index on each component of \(D_\mu\).
The disk contains \(d-1\) zeros and \(d-1\) poles of \(F^2\), and the slit contains one of each.
The net winding vanishes, giving the normalized exterior square root.
The circle together with the exterior and contracting segments contains all branch points, grouped in counts \(N,2,2\), has this same exterior and is contained in \(D_\mu\).
These examples give the other inequality in (3) for all three infima without an attainment claim.
Class 1 itself imposes only the component condition on a graph containing all branch points.

### Arithmetic and the fourth-order term

I checked [Smy08, printed pp. 322 and 326, (2) and (11)](../../literature/pdf/Smy08.pdf#page=5) and [Dob79, Theorem 1 on p. 391 and the first sentence on p. 392](../../literature/pdf/Dob79--published.pdf#page=1).
The latter sentence supplies the effective \(1/1200\) specialization of the preceding asymptotic statement.
I accept this established bound at statement and applicability depth for the original nonzero nontorsion algebraic integer \(e^\mu\).
For \(d\ge55\), \(x=(\log\log d/\log d)^3/1200\) lies in \((0,1)\), so \(M(P)>1+x\) gives \(\mu>x/2\).
This is precisely the numerical use of [C0147 v5](../../claims/Yin_C_G0147_v5.md#reuse-and-source-scope) in DC4.
No normalization by the degree enters (15).
I did not rely on the resultant explanation questioned in [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) or audit Dobrowolski's original proof.

As \(32n\cdot2400=153600d\), \(153600<55^3\) and \(\log\log d>1\), the logarithm in (1) is at most \(4\log d+3\log\log d\le7\log d\).
Using \(N\ge d\), \(\log n\le2\log d\), \(8N+12\le9N\) and \(L_0<5\), I obtain
\[
 d\delta\le 7\log d+104\log d+624+45+(2+\mu)/8
    \le111\log d+670<300\log d
\]
since \(\log d>4\).
For every fixed \(j>0\), (15) bounds \(\delta/\mu^j\) by a constant depending only on \(j\) times \((\log d)^{1+3j}/d\).
In particular the error in transferring the expansion to each infimum is \(o(\mu^6)\) on the stated sequences.

With \(s=\mu^2\), the divided differences of \(X\) after division by \(s\) are at least one.
The majorant \(2j16^{j-1}/(2j)!\) controls the series tails after factoring out the relevant powers of \(s\) on \(0\le s\le1\).
Thus the two inverse square roots give the uniform linear coefficient \(-[(t+4)+(t+16)]/24=-(t+10)/12\) in \(W\), including at the removable endpoints.
The differential \(dX/\sqrt{X^2-4}=\mu\,dt/(2\sqrt t)\) gives the gap law in (17) after cancellation of common constants.
In \((X-2)W\) the \(s^2t^2\) terms cancel, leaving \(st-10s^2t/12+O(s^3)\).
Dividing its mean by \(1-s(q+10)/12+O(s^2)\) gives \(\xi-2=sq+s^2q^2/12+O(s^3)\).

On the outer interval, \(\log J^{-1}(X)=\mu\sqrt t\) multiplies the differential to \(s\,dt/2\).
The remaining square root contributes \(W/(s\sqrt{(t-4)(16-t)})\), proving the factor \(1/(2\pi)\) in (18).
Now
\[
 (X-\xi)W=(t-q)\left(s+\frac{q-10}{12}s^2\right)+O(s^3).
\]
Both fixed integration weights are integrable, so the uniform remainder survives integration.
The outer weight has mass \(\pi\) and mean \(10\), giving coefficients \((10-q)/2\) and \(-(10-q)^2/24\).
The gap substitution \(t=4\sin^2 u\) gives \(q=16(1-\mathbf E/\mathbf K)\) at modulus \(1/2\), since the squared modulus is \(1/4\).
Pairing \(t\) with \(4-t\) makes the increasing tilt of the symmetric law strict, so \(2<q<4\).
Thus \(3<c=8\mathbf E/\mathbf K-3<4\) and the quartic coefficient is \(-c^2/6\).

For the comparison with [AC2](../../claims/Yin_C_G0855_v6.md#statement), even away from zero one has \(s\le X'(t)\le s\sinh(4)/4\).
In (18) the integrand before the factor \(1/(2\pi)\) equals \(s(X-\xi)/\sqrt{(X-a)(b-X)}\).
Using \(\xi<a\) bounds it below by \(s\sqrt{4/\sinh(4)}\sqrt{(t-4)/(16-t)}\).
The last square root integrates to \(6\pi\), so \(L\ge 3s\sqrt{4/\sinh(4)}>s\).
Together with \(\delta=o(s)\) uniformly this confirms the eventual improvement over \(3s/(\log(4/\mu)+5)\).
The coefficient four in [v3, part D](../../claims/Yin_C_G0855_v3.md#statement) concerns the single radial hull including \([1,e^{4\mu}]\) on a hypothetical shrinking sequence.

### Source completeness and review limits

I found the indicated sources and checked their statements and conventions at the uses below.
The potential-theoretic special cases have local arguments in v7.

- [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) and [Saf10, arXiv:1010.3760v1](https://arxiv.org/pdf/1010.3760v1), Theorem 1.9, give the transfinite diameter convention.
  Saf10, Theorems 1.12 and 3.1, give the global potential inequality and constant-potential test for positive capacity, supplied here by finite-energy probabilities.
  Saf10 (3.1)–(3.2) and Example 3.6 match after doubling the interval coordinate.
  In (3.14)–(3.22) and Example 3.8 the disk formula uses the interior Poisson pole, while the exterior sweep adds \(\log|w|\) to the original potential off the exterior, in agreement with (10).
- [SS25, Lemma 4.1, Theorem 4.2 (4.6)–(4.9) and Remark 4.6](https://doi.org/10.1007/s00365-024-09702-3) give the branch signs, vanishing gap integral and equilibrium density with endpoints \(-2,2,a,b\).
  Their \(H\) is v7's \(R\) and their monic numerator is \(x-\xi\).
- [FMT24, pp. 685–686 and Remark 3 on p. 695 after Corollary 5](https://doi.org/10.1007/s11118-024-10125-9) uses the reciprocal-distance logarithm and absolute integrability against the variation product.
  The real mass-zero measures in (6) meet those conditions.

After the direct checks I compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v2](Yin_R_G1086_v2.md#salem-radial-hull-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) on the capacity convention, radial comparison, DC4–DC9, filled components and compact approximation respectively.
I also compared [R1521](Yin_R_G1521_v1.md#finding) and [R1525](Yin_R_G1525_v1.md#finding) on the germ, odd primitive and Gaussian sign.
These findings agree at those scopes.
[R0381](Yin_R_G0381_v1.md#cyclic-loglog-whole-independent-finding) has relationship `unknown` and supplies no independent verdict here.
The argument needs neither the cyclic norm theorem nor the later discrepancy and rotation estimates of v4.

This is a mathematical review of the fixed text, without a proof-assistant certificate or a full audit of external proofs.
The attribution of development roles is the candidate's account.
I make no adoption, finding about a height or determinant claim, assertion of an actual shrinking sequence, or completion judgment for the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v7.md#sharp-capacity-comparison-for-unrotated-salem-square-root-cuts) | Summary and entire Statement, lines 7–78 of the fixed input, including all hypotheses, cut classes, nodal set comparison, (1)–(4), the three infima and the conditional sequence assertion. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0855_v7.md#origin) | Mathematical comparison with AC2 and the unrotated radial hull. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_G0855_v7.md#argument) | Whole argument (5)–(18), including every quantitative constant, the supporting constructions and transfers to (1)–(4). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0855_v7.md#energy) | Gaussian sign, equilibrium and the signed inequality with unrestricted negative support. |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0855_v7.md#intervals) | Joukowski map, gap mean, jumps, mass, continuity and the Green function. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_G0855_v7.md#disk) | Lift, harmonic cancellation, balayage, contact derivative and capacity normalization. |
| [Finding](#finding) | [Signed trial](../../claims/Yin_C_G0855_v7.md#signed) | Actual roots, neutral and transported measures, absolute integrability, both supports and the class 1 estimate. |
| [Finding](#finding) | [Compact cuts](../../claims/Yin_C_G0855_v7.md#compact) | Reciprocal admissibility, filling, approximation, upper examples, (15) and uniform arithmetic error. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0855_v7.md#expansion) | Endpoints, both weights, elliptic modulus, coefficient bounds, fourth order and transfer of the remainder. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0855_v7.md#sources) | Cited classical formulas, statements, applicability and limits of reliance. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Equality with transfinite diameter only. |
| [Finding](#finding) | [Radial hull](../../claims/Yin_C_G0855_v3.md#statement) | Part D as a comparison on hypothetical sequences. |
| [Finding](#finding) | [Capacity and arithmetic](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation, interval energy and DC4 for the original degree. |
| [Finding](#finding) | [Nearest separations](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | DC5 for the full simple monic integer product. |
| [Finding](#finding) | [Local measures](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | DC6–DC8 and mutual displacement on paths. |
| [Finding](#finding) | [Neutral energy](../../claims/Yin_C_G0855_v4.md#neutral-root-energy-for-the-original-rotated-polynomial) | Power orbits and DC9 at the single rotation with total logarithmic measure \(6\mu\). |
| [Finding](#finding) | [Reciprocal germ](../../claims/Yin_C_G0855_v5.md#statement) | Mask consisting of zero, unbounded complementary component and bounded faces. |
| [Finding](#finding) | [Graph reduction](../../claims/Yin_C_G0855_v5.md#argument) | Filling, isolated components, monodromy and shortest joins before any degree threshold. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0855_v6.md#statement) | Unrotated AC2 for comparison only. |
| [Finding](#finding) | [Compact reduction](../../claims/Yin_C_G0855_v6.md#argument) | Dyadic exterior domains, AC3–AC4 and capacity continuity before quantitative specialization. |
| [Finding](#finding) | [Square convention](../../claims/Yin_C_G0858_v8.md#statement) | Original reciprocal input, degree preservation and plus germ only. |
| [Finding](#finding) | [Projected zero set](../../claims/Yin_C_G0858_v10.md#statement) | Definition of the cut and exterior coordinate only. |
| [Finding](#finding) | [Odd primitive](../../claims/Yin_C_G0858_v10.md#harmonic) | Period normalization and opposite poles for the empty-interior comparison. |
| [Finding](#finding) | [Gaussian argument](../../claims/Yin_C_G0858_v10.md#capacity) | Zero-mass sign after reversing the logarithm. |
| [Finding](#finding) | [Numerical premise](../../claims/Yin_C_G0147_v5.md#reuse-and-source-scope) | Effective Dobrowolski statement used to derive (15) only. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic Mahler measure of the original monic polynomial. |
| [Finding](#finding) | [Numerical source](../literature/Smy08/Yin_U001.md#smy08-u001) | Printed p. 326 (11) at statement and applicability depth, excluding the resultant explanation. |
