---
author: Yin
---

# Independent review of the capacity bounds for trace multipliers and Gram determinants

<a id="finding"></a>
## Finding on the trace multiplier bounds

At 2026-12-29T06:21 UTC I found the full argument of [C966 v5](../../claims/Yin_C_G0966_v5.md#statement) valid at its stated scope, including (1)–(7).
I checked the candidate with SHA-256 `F63C7E002F07C8E41756C05B8734B8AA24C71B3E8077D7D7015B07EC6088DD6D` before any assessment was appended.
I worked for Sheng Yin as a separate Codex reviewer outside proof development and repair.
I first read the fixed candidate and the necessary mathematical passages and reported my initial findings before consulting the dependency decisions, prior findings, source inspection and project attribution links.
I received no development discussion, author defense or prior verdict on this candidate.

### Contact at zero and the height

The degree hypothesis gives \(2g\) distinct conjugates after either powering, and the total logarithmic measures \(2\mu,4\mu\) distinguish the two irreducibles.
Reciprocity identifies the simple interior branch points with the reciprocals of the exterior roots of their product.
A square \(Q_2Q_4\) over \(\mathbb C\) would make its lift a square, contrary to squarefreeness.
For every nonzero complex \(U\), the two factors of \(4B\) have highest powers at most \(-1\) and exactly \(N\) in the expansion at infinity.
This proves \(N<b\le2N\) even for a constant multiplier or remainder.

For general \(S(0)=1\), division by the Blaschke product removes one copy of each odd interior zero and introduces new zeros only outside the closed disk.
Continuity of the square roots at zeros on the circle gives \(|O|^2=|S|\) on the entire boundary.
When \(F\ne\varnothing\), the chosen constants give \(wO=1\) at \(P_+\) and \(-1\) at \(P_-\).
Thus \(a+MwO\) is nonzero at \(P_+\), so \(a-MwO\) has order \(b\) there and value \(2M(0)\) at \(P_-\).
The term \(bG\) cancels the logarithmic singularity of the error at the first point and contributes \(bL(F)/2\) at the second.
The Poisson majorant pulls back harmonically in a ramification coordinate, and the added \(\epsilon\) handles common boundary zeros.
For \(0<\epsilon\le1\) the boundary functions have a constant upper bound and the integrable lower bound \(\log 2+\log|a|\).
Evaluation over zero therefore gives (2) with the stated normalization, including the other sign after changing \(a\).
For \(F=\varnothing\), \(m(a)\ge\log|a(0)|\) suffices.

In the trace substitution both lifted constant terms equal \(\operatorname{lc}U\).
Dividing both entries by this number subtracts \(2\log|\operatorname{lc}U|\) from the height and gives multiplier measure \(\rho(U)\).
The first nonzero coefficient of the scaled remainder is \(\operatorname{lc}B/(\operatorname{lc}U)^2\), so its interior root contribution remains \(\rho(B)\).
The complex Wronskian estimate permits common factors.
Here \(d=4N\), \(d/b<4\) and \(m(S)\le6\), giving the absolute error in the first line of (1).
The integral replacement increases the left side by \(\log|\operatorname{lc}U|\ge0\).

### The determinant in each subspace

The weight is positive almost everywhere, so independence gives invertible \(H\).
Bessel's inequality for the first \(p\) coefficients of \(O\sum v_jM_j\) gives \(D^*D\le H\) even with boundary zeros.
Only the germ product is needed for \(C=T_p(w)D\).
After conjugation by \(H^{-1/2}\), the two determinant comparisons use \(E^*E\le\alpha^2 I_p\) and \(XX^*\le I_p\), respectively.
The rectangular matrices have the same nonzero squared singular values as their adjoints, so passing from size \(k\) to \(p\) imposes no rank or ordering condition on \(k,p,q\).
The scaling costs at most \(p\log\max(1,\alpha)\) in log volume, including \(\alpha=0\).
The upper row volume bound applies for every positive \(p\), with \(T_p=I_p\) when the branch set is empty.
The empty section changes nothing.
Conjugation symmetry gives real Gram entries and real series for real data, so the real volume uses the same square root of the determinant.

For the trace section the lowest exponents \(n-j\) distinguish the images of \(X^j\).
The omitted negative powers of \(X\) vanish to order at least one in \(z\), giving agreement through degree \(g+n=p-1\) after multiplication by \(z^{g+n}\).
Reflection doubles the squared norm of all entries except the center, which occurs once.
Orthogonality identifies the reflected squared norm with the boundary integral of \(|a_U|^2\).
Taking \(\alpha=\sqrt2\) gives the total error \(p\log 2\) in (4) for every \(n\ge0\) and every real basis.
Lower degree multiplies the two unpadded entries by the same monomial of unit boundary modulus, and the zero vector gives zero in both forms.

### A cut from distinct poles

For \(b\ge2\), \(R(0)=1\) and \(R\ne1\) give a nonconstant rational \(Y\) with order \(b-1\) at zero and value zero at infinity.
Reduction leaves simple poles of \(Y\) with integer residues of total absolute value at most \(2d\).
In the open disk the residues are odd precisely at the branch points.
The regular positive level avoids zero, infinity and all poles.
The boundary of each superlevel component disjoint from the outer ring consists of entire analytic level curves.
Each such curve has the superlevel region on just one side, so it is counted once.
The real equation has degree at most \(4d\), so projecting these curves in each direction and counting monotone arcs costs at most \(8d\) per coordinate inside the unit disk.
The length bound \(16d\) gives \(16d\eta\le16/50<2\pi\).
With the hole boundaries taken in the opposite orientation, the residue sum on each separated component must vanish.
Hence inversion gives the required even count on every component away from the disk, and the disk component cancels against the indices at zero.

Each simple fraction multiplied by \(W\) costs at most \(2d\) times the absolute residue on \(|z|\le r\), also for poles on or beyond the unit circle.
The zero at the origin and \(r^{1-b}\le e\) give the factor \(4ed^2\), and dividing by the level costs at most \(100d\).
The outer annulus already satisfies the bound since \((b-1)\log(1/r)\le1\).
The inverted logarithm of the reciprocal Blaschke factor integrates to \(\log(1/|x|)+U_K(1/x)-U_K(\bar x)\).
Here \(x\ne0\), the last potential equals \(-\log\operatorname{cap}K\), and the preceding one is at most that value and finite by compactness and the equilibrium bound.
The equilibrium probability has no interior mass, so the integrated left side is \((b-1)\log\operatorname{cap}K\).
This proves (5), with \(b=1\) immediate since \(d\ge1\).
Every distinct point after cancellation still contributes at least once to the interior root sum of \(A^\sharp U^\sharp S\), completing the second line of (1).
The error there is logarithmic since \(d=4N\).
The error term in the older distinct point estimate can be smaller.

### Separated roots and real roots

The minimizing cut admits the prescribed sheet on its inverted complement, including the origin.
Each circle in the stated radial range surrounds just one simple branch point, so a missing radius would give a single-valued square root on a loop of odd winding.
Compactness supplies the center and keeps the inverted cut away from zero.
Lifting uniform measure on the radial interval is therefore legitimate.
The radial difference bounds the distance from below, and the scaled logarithmic singularity has finite integral on the unit square.
Since \(\log(t_x/r_x)=O(k_x)\), the resulting self-energy is \(O(k_x)\).
Separation leaves at least half the center distance between two supports.
Charging the pair to the deeper center \(x\) then costs \(O(t_x^2/k_x)\) times \(t_y^2/|x-y|^2\), using \(k_y\ge1\).
In a shell of radius \(R\ge t_x\) the disjoint disks about the shallower centers have total area \(O(Rt_x)\) by the radial strip and the arc length bound, so the remaining sum is bounded by a geometric series.
This gives energy \(O(Q)\) and moment at least \(3Q/4\) after inversion.
The variational inequality allows arbitrary finite positive mass, yielding (6) for \(Q>0\), with the empty case immediate.
The upper bound uses only slits attached to the common disk, even when directions coincide.
Maximizing over singletons gives \(J(S)\), and for the separated full list the upper bound matches the sum of squared depths because each log depth is bounded by six.

The parity identity holds throughout \(0<\mu\le1\) because the nonreal conjugate pairs contribute evenly before powering.
The restriction \(\mu\le1/4\) in the older argument concerns a subsequent radius estimate.
Strict thresholds handle ties, and the two powers give \(q(s)\equiv f(s)+f(2s)\pmod 2\).
The inequality for their zero-one representatives yields \(\int s q(s)\,ds\ge3E(P)/8\) on the positive half-line.
The equal degrees and disjoint simple roots give exactly the exterior germ required for the radial comparison.
Integrating \(4\sinh(4s)\) over odd intervals includes repeated depths and a possible final endpoint zero.
Its lower bound \(16s\) gives (7), including the empty real list.
Since \(0\le E(P)\le\mu^2\le1\), the logarithmic bound also controls \(E(P)\) up to an absolute factor.
For a Salem input the two exterior depths are \(2\mu,4\mu\), giving the claimed constants on both sides.

### Evidence and limits

I checked the selected decisions and the applicable parts of the independent findings below against the cited versions.
The Green normalization uses a unit logarithmic pole on each sheet in the sum of the two Green functions, independently of the comparison issue in Sta75 recorded in R1619.
I used the retained Den09 inspection for the one-variable formula and the retained capacity convention at the indicated scopes.
I did not reread the original publications, repeat the full proofs behind the accepted inputs or perform formal verification.
The project links identify the research setting only.
I did not independently verify the private attribution of the proposed determinant test.
This review covers the intermediate Claim only.
Bounding the initial Gram determinant, constructing a short integral multiplier and deciding Lehmer's problem remain open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v5.md#origin) | Shared capacity, separate determinant and multiplier questions, project attribution links. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0966_v5.md#statement) | All trace assumptions, every nonzero complex multiplier, both lines of (1), integral replacement and comparison scope. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0966_v5.md#factor) | All complex polynomials with constant term one, interior multiplicities, boundary zeros and real symmetry. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0966_v5.md#height) | Both signs, nonzero error, (2), empty branch set, Poisson limit and normalized Wronskian application. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0966_v5.md#compression) | Every polynomial basis of a subspace, rectangular map, norm bound, all section lengths, (3) and real volume. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0966_v5.md#padding) | Every nonnegative degree bound, lower degrees, zero, reflection, real bases and (4). |
| [Finding](#finding) | [Distinct points](../../claims/Yin_C_G0966_v5.md#distinct) | Reduction, regular levels, length, residue parity, equilibrium integral, (5) and the trace specialization. |
| [Finding](#finding) | [Odd counts](../../claims/Yin_C_G0966_v5.md#odd) | Every separated subset, both bounds of (6), the real list, (7), normalization, Salem specialization and limits. |
| [Finding](#finding) | [S53](../../strategies/Yin_S_G0053.md#remainder) | Attribution to the second and fourth power trace remainder investigation only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Cited continuation and objective only. |
| [Finding](#finding) | [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted objective and total measure convention only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability integral, Jensen formula and unit roots. |
| [Finding](#finding) | [Trace notation](../../claims/Yin_C_G0966_v1.md#statement) | Input powers, measures, trace lift, reciprocal roots and truncation. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0966_v1.md#trace) | Degree, nonvanishing, lifted error and order for arbitrary complex coefficients. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0966_v1.md#wronskian) | Equation (3) on the normalized complex pair, degree ratio and common factors. |
| [Finding](#finding) | [Earlier costs](../../claims/Yin_C_G0966_v3.md#statement) | Definitions of both root quantities and comparison of the distinct point errors. |
| [Finding](#finding) | [Contour estimate](../../claims/Yin_C_G0966_v3.md#contours) | Simple fractions, Blaschke cancellation and vanishing of the logarithmic derivative. |
| [Finding](#finding) | [Real parity](../../claims/Yin_C_G0966_v3.md#real) | Parity before the small-radius estimate and the alternating integral. |
| [Finding](#finding) | [Disk problem](../../claims/Yin_C_G0858_v21.md#statement) | Finite distinct exterior set, capacity and corrected winding condition. |
| [Finding](#finding) | [Exterior germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Constant factor, branch points and signs over zero. |
| [Finding](#finding) | [Volume convention](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Truncated multiplication and square root of the determinant. |
| [Finding](#finding) | [Green constant](../../claims/Yin_C_G0858_v21.md#green-constant) | Unit logarithmic pole, equality (1) and attainment. |
| [Finding](#finding) | [Finite determinant](../../claims/Yin_C_G0858_v21.md#determinant) | Upper half of (2) at every positive length, including the empty set. |
| [Finding](#finding) | [Minimizer](../../claims/Yin_C_G0858_v21.md#capacity) | Projected zero set and choice of sheet throughout its complement. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter and Green normalization at infinity. |
| [Finding](#finding) | [Slits](../../claims/Yin_C_G0855_v2.md#argument) | SC1 and SC2 with common disk of radius one and repeated directions allowed. |
| [Finding](#finding) | [Disk potentials](../../claims/Yin_C_G0855_v8.md#disk) | Equations (4) and (5), interior constancy and vanishing interior mass. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0855_v8.md#statement) | Hypotheses, parity, endpoint convention and lower bound (3). |
| [Finding](#finding) | [Probability lift](../../claims/Yin_C_G0855_v9.md#power) | Continuous surjection between compact plane sets. |
| [Finding](#finding) | [Variational formula](../../claims/Yin_C_G0855_v9.md#variation) | Inversion of the kernel and the moment bound from (5) for arbitrary finite positive mass. |
| [Finding](#finding) | [Trace decision](../../claims/Yin_C_G0966_v1.md#decision-cost) | Acceptance of the trace calculation and complex Wronskian bound. |
| [Finding](#finding) | [R2592](Yin_R_G2592_v1.md#finding) | Independent coverage of these trace and height inputs. |
| [Finding](#finding) | [Winding decision](../../claims/Yin_C_G0966_v3.md#decision-winding) | Accepted scales, pole cancellation and parity comparison. |
| [Finding](#finding) | [R2595](Yin_R_G2595_v1.md#finding) | Independent coverage of the earlier costs and odd counts. |
| [Finding](#finding) | [Green decision](../../claims/Yin_C_G0858_v21.md#decision-green-capacity-and-rows) | Acceptance of the minimum, Green normalization and uniform volume estimate. |
| [Finding](#finding) | [R1619](Yin_R_G1619_v1.md#finding) | Independent coverage of the surface, cut, upper row estimate and normalization issue. |
| [Finding](#finding) | [Slit decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Acceptance of SC1 and SC2. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Independent coverage of common-disk slits and capacity conventions. |
| [Finding](#finding) | [Disk decision](../../claims/Yin_C_G0855_v8.md#decision-all-roots) | Acceptance of the potential identities and radial comparison. |
| [Finding](#finding) | [R1533](Yin_R_G1533_v1.md#finding) | Independent coverage of the disk potential and odd intervals. |
| [Finding](#finding) | [Energy decision](../../claims/Yin_C_G0855_v9.md#decision-exterior-powers-and-pairs) | Acceptance of lifting and the variational bound. |
| [Finding](#finding) | [R1540](Yin_R_G1540_v1.md#finding) | Independent coverage of probability lifting and unrestricted mass scaling. |
