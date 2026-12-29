---
author: Yin
---

# Independent review of parity conditions on dyadic vertex supports

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-29T03:21 UTC I found the full [C933 v215 argument](../../claims/Yin_C_G0933_v215.md#test) valid, including the uniform estimates (2) and (3) and both exclusions for covers.
I reviewed the 15,906 bytes before assessment with SHA-256 `93F5FDBA00A25F6D042EC0AA4E9489CF967301B4633A9946BA1EB6848F4F5B0A` as an isolated Codex agent for Sheng Yin outside proof development.
I received the fixed input, scope and assignment context without development discussion or prior verdicts.
I formed and reported my initial findings from the candidate and the mathematical parts of its direct inputs before consulting their assessments, reviews and source evidence.

### Separation on the odd grid

No powered root is torsion, so the grid values are finite.
For large dyadic levels the two lifts of a class at half the conductor are distinct opposite classes.
Multiplying the two even-degree root products gives the power product at the squared argument, with no division by the fiber size in the signed sum.
The map on averaging labels has constant fibers.
The new polynomial has the same degree and power property, and halving the number of terms compensates exactly for doubling the measure.
For fixed \(k\) there are only finitely many possible depths of this reduction.

Use \(P,N,k,\mu\) for the data after any such reduction.
After normalization the box argument gives \(q\max_i|j_i|\le\max(M^{k-1},N/M)=o(N)\) for \(k>1\), since all residues have the same order at two as the nonzero index difference.
For a reduced denominator \(s\ge4\), \(N/(2s)\) is integral on the tail.
The odd numerator and odd \(j_i\) contribute two half turns under the corresponding shift, leaving an error at most \(q|j_i|/(2N)\).
All shifts are even and preserve the odd grid.
Their normalized differences commute and contract both the mean absolute value and the supremum norm, so each eliminated term can be treated with its own shift first.
For the remaining denominators the phase is constant on odd residues and each shift acts up to uniform error by a half turn \(T\).
Since \(T^2=I\), repeating \((I-T)/2\) costs no further factor.
At frequency \(h\) the only possible contributors are the target and its opposite, by invertibility of \(h\) modulo \(N\).
Thus \(c_h\) is \(\sigma_1\) or \(2\sigma_1\), also covering the one-term case.

For fixed truncation the midpoint error tends to zero uniformly in the moving frequencies because \(\max |j_i|/N\to0\).
Each odd multiplier permutes the grid and each positive frequency preserves circle probability.
Consequently the two restorations together cost at most \(6k\mu+2k\eta_K\) in upper limit with the truncation error of v39, and only then does \(K\) tend to infinity.
The factor \(1/4\) comes from the definition of the weight and the normalized half difference.

Write \(\mathcal R=A/B\) for the resulting unreduced quotient.
If \(\lambda\) is the smallest positive logarithmic radius among roots of \(P\), the largest surviving frequency \(n\) gives a root of \(F_4(z^n)\) of logarithmic radius \(4\lambda/n\).
No smaller index or eighth power reaches this positive minimum, and an opposite fourth power would contradict distinctness at exponent eight.
The absolute signed orders therefore select a nonempty divisor of \(AB\) with positive measure, bounded by \(m(A)+m(B)\le24k\mu\).
The joint height is at most \(24k\mu+\int|\log|\mathcal R||\).
Equation (3) of C147 v290 gives \(\int|\log|\mathcal R||\ge c\log(1/(24k\mu))-1-24k\mu\) with an absolute constant.
This absorbs the grid loss for small \(k\mu\), uniformly in the choice of labels and signs.

### Parity rank and simultaneous reversals

The left sides of the common equations annihilate the span of support differences, giving exactly the affine codimension.
Multiplying by their characters changes the array only by a sign.
In every translated Walsh orbit each active bit is balanced, so the largest active size is at least \(a/2\).
The choice of \(T\) bounds every slice degree by \(t\), and divisibility gives the integral nonzero \(f\).
In v39 (14) the factor \(2^{-m}2^{2(m-t)}=2^{m-2t}\) accounts for the added \(\log 2\) in \(H\).
Summing over the active variables before taking logs includes zero slices safely.
One fixed nonzero entry gives \(E_f\ge-a|\bar w|\), and \(m-2t=D-2R(c)+2g\) gives both stated upper estimates.
The cases of no active or no inactive variables use the one-point empty cube.

At fixed \(P\), v39 (7) bounds \(H\) above and the one-term separation eventually bounds it below by a constant times \(L\).
Thus \(\eta_N H\to0\), uniformly over the arrays for the prescribed degree error.
The basis characters determine \(y\) bijectively and all other nonzero columns use at least two of them.
Taking expectations gives \(p\sum_{\mathcal B}|b_v|\le2g+p^2 D\), proving (4) even for zero imbalances.
Any one occurring Walsh word bounds the number of odd basis blocks, while the estimate for all words controls the degree after reversal.
Indeed the exponent after the twist is congruent to \(-b_v/2\) modulo two on each even block.
The restricted array remains integral and is nonzero at the all-positive choice.

On the subcube the coefficient at a maximal index \(J\) has absolute value at least \(2^{|I|-|J|}\) in unnormalized units.
The frozen signs contribute at least \(-a|\bar w|\) after averaging, giving the claimed lower bound for \(E_f\).
At fixed \(P\) one can take a common tail for all \(k\le\lceil\sqrt L\rceil\), since \(\log(1/(k\mu))=L-\log k\gg L\) in this range.
Each interval \([B,2B)\) then costs at most \(O_C(D/B)+4M\) columns.
Summing gives \(O_C(D/L+M\log(2+H))\), with at most \(O_C(D/\sqrt H+D/\sqrt L)\) discarded.
The eventual decrease of \(\log(2+x)/\sqrt x\) gives (2) uniformly, including along subsequences with the stated empty-family convention.

### Covers and scope

A minimal subcover has a private supported vertex for each member.
The indicators excluding all other members preserve that vertex, increase degree by at most the sum of the widths and can only decrease energy.
For the second exclusion we may assume \(0<\delta\le1\).
Disjointness gives at most \(D\) equations per system and independence of the coordinate selections on its violated equations.
The expected eliminated fraction is therefore \(\gg\theta^2\), while \(1/(pD)=D^{-1+1/B}=o(\theta^2)\) since \(\theta^2\ge D^{-1/(2B)}\) and \(B\ge2\).
Discarding oversized draws still permits the required elimination at each step.
The iteration retains a nonempty covered support and costs \(O(D\theta^2)\) in degree.

At termination the per-draw violation probability for each remaining vertex is at most \(\theta/\delta\).
The logarithm of the union bound is at most \((D+n)\log2-3D\), and the expected number of intersecting pairs is at most \(n(n-1)B/(2\delta D)\le n/16\).
Hence both requirements hold for some sample even with repeated draws.
After deleting intersections, preserving the violations of a vertex with the largest number of violations forces every other retained equation to hold.
The nonempty disjoint left sides are independent and give rank at least \(n/2-t\) at extra degree at most \(Bt\).
All losses in degree are \(o_P(D)\), so (2) contradicts this rank for sufficiently small \(\mu\) depending only on \(C,\delta,B\).
Taking \(B=2\) gives the claimed range for signed pairs.

The comparison with v37 uses \(R(c)=D/2+D^{2/3}+O(1)\) for its ternary family and \(\mathcal L(c)/D\le\log2+o_P(1)\), allowing \(C=1\) with the corresponding vanishing degree error.
The first two selection inequalities also fit this choice for small \(\mu\).
The common parity rank concerns vertex support and supplies no required lower bound on distance to Walsh support.
The level limit precedes any shrinking of \(\mu\), and the argument leaves unrestricted nonlinear supports and larger covers open.

### Sources and limits of inspection

The pre-assessment bodies of C933 v37, C933 v39 and C147 v290 match the digests in R1896, R1930 and R2519 respectively.
I checked their selected decisions and the relevant independent findings and bindings at the scopes below.
The grid estimate uses the elementary resultant bound, with the stronger signed convergence input confined to the earlier comparisons.
The recorded Den09 and Smy08 passages support integrability and total measure including circle zeros.
The EPFL lecture and the biased product basis references checked in R1930 identify the methods used for simultaneous approximation and weighted coefficients.
The finite box and coefficient calculations suffice locally.
I found no unresolved source issue for these uses.
I did not re-audit the original external proofs, the entire upstream chains or development history.
This is a review of the intermediate Claim without formal verification or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v215.md#origin) | Mathematical comparison with the three tests and fixed pairs. |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0933_v215.md#test) | All input hypotheses, normalization, (1) and (2), empty families and order of limits. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v215.md#separation) | Uniform (3), descent, simultaneous approximation, shifts, truncation, surviving orders and height. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0933_v215.md#rank) | Parity space, translated Walsh orbits, integral slice, energy and uniform (4). |
| [Finding](#finding) | [Flips](../../claims/Yin_C_G0933_v215.md#flips) | All restricted cubes, parity twist, weighted coefficient, simultaneous tail and summation for (2). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v215.md#limits) | Both cover exclusions, sample sizes, degree costs, thresholds, pairings and limits for selection. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Individual assignment context only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and unrestricted problem for comparison only. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0933_v37.md#statement) | Sign convention, transforms and mean distance. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0933_v37.md#criterion) | All three tests in (9) on a common array and the record quantifiers. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0933_v37.md#degree) | Integer interpolation and the power of two in every unnormalized transform. |
| [Finding](#finding) | [Ternary arrays](../../claims/Yin_C_G0933_v37.md#abundance) | Exact degree and common energy error in (3) for comparison. |
| [Finding](#finding) | [Fourier support](../../claims/Yin_C_G0933_v37.md#obstruction) | Distance, termwise valuation and the cancellation qualification for comparison. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v39.md#statement) | Power hypotheses, dyadic grids, quotient weights and changed normalization of H. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0933_v39.md#pairs) | Fixed common pair relations and degree and energy restrictions. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0933_v39.md#grid) | Resultant and signed means (6)–(7), continuous truncation and grid loss (8). |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0933_v39.md#multipliers) | Box argument, order at two and midpoint estimates for moving arguments. |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G0933_v39.md#displacement) | Even shifts and continuity errors underlying the new simultaneous differences. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0933_v39.md#energy) | Equations (14)–(15) with arbitrary real weights, zero slices and empty cubes. |
| [Finding](#finding) | [Order convention](../../claims/Yin_C_G0147_v290.md#selection) | Primitive normalization of the selected nontorsion points. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v290.md#partners) | Equation (3) with full absolute signed orders and unrestricted unreduced degrees. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1 on Haar probability and integrable logarithms only. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322 of v2 on the total root product, multiplicities and circle integral. |
| [Finding](#finding) | [Dirichlet approximation](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | DISOPT Lecture 10, p. 8, for the method only. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Divisibility, ternary comparison, Fourier obstruction and scope of selection. |
| [Finding](#finding) | [R1930](Yin_R_G1930_v1.md#finding) | Trace weights, truncation, shifts, pairs and the unequal-bias coefficient calculation with its source checks. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Signed selection on all integral Laurent pairs at the joint height in v290 (3). |
