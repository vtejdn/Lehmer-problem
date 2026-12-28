---
author: Yin
---

# Independent review of disjoint arcs and signed grid multipliers

<a id="finding"></a>
## Exceptional crossings, small values and pole signs

At 2026-12-28T11:06 UTC I found all the mathematical assertions of [C961 v6](../../claims/Yin_C_G0961_v6.md#statement) and [C961 v7](../../claims/Yin_C_G0961_v7.md#local) supported at their stated quantifiers.
In particular the large occupancy in v7 (15) persists after all shallow grid points have been removed.
The further arbitrary deletions still incur the stated quadratic cost.
These are necessary conditions on intermediate constructions and leave the unrestricted Mahler measure problem open.

I reviewed both arguments for Yin as an isolated Codex reviewer with no role in developing either proof.
The supplied files before assessment had SHA-256 digests `0B222005C2FC4346ED08FEC800903E33CE25772BC327DCD21BAF96F6454BD862` for v6 and `FF2632865E9D6B47DB84BC918AAFADE16D086953FB029265B24725D09AB2B2EB` for v7.
I formed and reported initial findings from the candidates and their mathematical inputs before consulting assessment decisions and earlier review files.
The comparison in C147 v285 mentions existing coverage of its meromorphic input.
I checked that input separately and used no earlier verdict on either candidate.
I then checked the exact seed construction, the selected dependency evidence and the source attributions.

### The logarithmic estimate in v6

Removing the seed's circle factors leaves a monic output with constant coefficient of modulus one and preserves both the quotient and the measure.
Every nonzero disk pole is covered by the prescribed order, including any multiplicity remaining after further common factors.
At a circle zero of order \(l\), a nonnegative multiplier can leave a pole only at an odd positive crossing with multiplier order \(l-1\).
The leading term \(-iu/(c_\xi x)\) with \(u,c_\xi>0\) gives the sign in the principal part since \(1-e^{ix}\sim-ix\).
These facts from v4 require no upper bound on the multiplier.

Normalize \(H\) to have mean one.
The smallest exponent of \(z^nH\) is at least \(1-t\).
Thus the first \(t\) Taylor terms determine the nonpositive projection even at \(t=0\), when that projection is zero.
The integral of \(|T|\) is at most \(A_t\) by nonnegativity.
For \(j>0\) the coefficient at index \(j\) in the Cauchy transform of \(\overline T\,d\sigma\) is \(\overline{\widehat T(-j)}\), giving precisely \(U^\dagger\) after subtraction of the constant.
The correction \(-U+U^\dagger\) has zero real part on the circle.
The centered kernel reproduces half the real boundary density as real part and has purely imaginary boundary values for each point mass off its pole.
Removing these terms from \(V\) and fixing the imaginary constant leaves zero by the maximum principle.
At zero this gives \(\sum a_\xi=1-2\Re V(0)\), so the total variations and the remaining constants are \(O(1+A_t)\).

On each smaller circle, a transform of a positive measure of mass \(b>0\) has positive real part and value \(b\) at zero.
Taking its principal square root bounds the integral of the square root of its modulus by \(\sqrt{2b}\).
Splitting a complex measure into four positive pieces and applying Fatou's lemma to the rational boundary values gives the asserted bounds for \(V,U^\dagger\), hence for \(G\).
The positive logarithmic integral of \(G\) is therefore at most \(\log(1+A_t)+O(1)\).
The cost of division by \(H\) is bounded by \(\int\log^+(1/H)\,d\sigma=\Gamma(H)+\int\log^+ H\,d\sigma\le\Gamma(H)+\log2\) by concavity applied to \(\log(1+H)\).
This proves (3) for arbitrary prefix length.

### Determinants, multiplicities and degree in v6

For \(0<r<M\) distinct nonzero nodes, the nonconstant coefficient matrix has full row rank by its first \(r\) columns.
The minimum squared norm is \(1+\mathbf1^*(U_\ell U_\ell^*)^{-1}\mathbf1\).
Adding the constant column and retaining the factor \(\prod|\beta_i|^2=e^{-2A}\) in the old determinant gives \(X_\ell=e^{2A}\Delta_{\ell+1}/\Delta_\ell\).
The least norm is nonincreasing in \(\ell\), so summing from \(M\) to \(J-1\) and using the positive Gram increments gives (5) with \(J-M\) terms.

The polynomial in \(w\) for the rotation has constant term of modulus one even with repeated projections.
A permanently unused grid point exists and cuts the cyclic assignment into disjoint runs.
Each projected node lies strictly after the preceding unused point and before its assigned grid point in the lifted run.
Thus equal projections stay in one run and \(r\le K\le\mathcal P_M(Z)\).
Appending the unused rows costs at most \(M^{(M-r)/2}\) in volume.
For distances outside a run the radial comparison loses at most \((M-1)A/2\) in logarithmic volume since each radius enters at most \(M-1\) pairs.
Expanding the grid products removes both mixed factors of each assigned pair and restores exactly its designated distance, without dividing by the separation of two projections.
For different runs the cyclic order makes the numerator the product of the diagonals, giving a factor at least one by Ptolemy's identity.

For a gap \(j\) in a run of length \(k\), the chord is at least \(4\min(j,M-j)/M\), hence at least \(4\min(j,k-j)/M\).
Each mixed distance is at most \(2\pi k/M\), and at most \(2k\) pairs have a given value of the smaller gap.
The logarithmic losses after extracting \(W\) are bounded by \(2k\sum_{j=1}^k\log(k/j)+O(k^2)\), including the individual denominators.
This proves (8) even when \(k>M/2\).
In the upper bound the divided difference of order \(j\) of the monomial of degree \(p\) has at most \(\binom pj\) terms of modulus at most one by the displayed generating series.
Restoring the triangular determinant and using \(\prod_{j<k}j!=\prod_{p<q}(q-p)\) on the \(k\) positions gives the same \(W\) and the upper cost \(2k^2\) per run.
Squaring the volume ratio gives \(O(K)+(M-1)A\) in the logarithm, as required in (4).

Keeping every angle fixed in the inward perturbations fixes the occupancy and sends the radial sum to \(A\).
Bounded coefficient norms give a convergent subsequence, and continuity of monic division retains every prescribed multiplicity.
The empty list gives the constant one, covering also \(M=1\).
Jensen's formula at zero gives \(m(R)\ge A\), including circle roots.
For positive \(a\), the gap \(L-M\) is at least four, so \(a<s\), \(s\gg L-M\) and \(M<J\le2M\).
The individual factors of v4 work on the deleted sublist alone.
Multiplying by them adds orders, keeps the degree below \(L\) and increases the loss by at most their negative logarithmic mean since the mean of the product cannot increase.
With no deletions take \(J=L\).
The bound \(A\le m(D)\) now proves (1).

### Arithmetic consequences in v6

Integrality before circle cancellation gives \(A_t\le b B_t^2\) term by term.
If (2) fails for fixed \(\delta\) and a fixed bound on \(a/\sqrt L\), take a bounded subsequence of \(\mathcal P_M(Z)/L\).
The full circle gives \(M^2\) whenever at least \(M\) nodes remain, so the subsequence eventually has fewer than \(M\) and meets the deletion constraint.
Equation (1) then bounds the boundary integral for \(bQ/D\) uniformly.
Radial logarithms of this rational function converge in \(L^1\) by factoring, using \(|1-re^{ix}|^2\ge r|1-e^{ix}|^2\) at a circle factor.
The radii in the meromorphic theorem can depend on the input while its height bound stays uniform.
The visible pole makes the pole sum positive, and reciprocity bounds it by \(m(D)\), contradicting the uniform gap.
Arcs with \(k_I\le C\) account for at most \(CM\) by disjointness.

The two coefficient choices of C345 v1 give integral seeds of degree \(n+1\) and constant term \(\pm1\), with both middle output coefficients equal to that of \((z+1)P\) at index \(n\).
Irreducibility and \(n+1<2n\) retain the full orbit of nontorsion units in the denominator.
The original pair height is exactly \(\mu+\int\log^+|Q/D|\,d\sigma\), even with common factors.
The integer presentation length bounds its term count \(k\), while the reduced degree is at most \(2n+1\).
Hence C147 v158 gives \(\mu\gg k^{-3}\) and C147 v203 gives \(\log\log(1/\mu)\ll1+h\).
For fewer than \(M\) retained occurrences, (1) and \(A_1=1\) imply (9) by absorption for small enough \(\mu\).
Otherwise \(1/P\) itself has at most \(2n+2\) terms in its presentation, so \(\mu\gg n^{-3}\) and \(M^2\) suffices.

### Local logarithms and the runs in v7

The constant term condition gives equality of the total interior and exterior radial logarithms, each equal to \(\mu\).
For \(s=0\) the log sine is concave between cuts and has an integrable singularity at the cut.
For \(s\ge1/4\) the constant majorant costs at most \(\log 2\ll s\).
In the remaining range the derivative of \(\arccos(1/\cosh s)\) is \(1/\cosh s\), so the contact at \(2s\) lies on the concave part.
The endpoint increase lies between \(\tfrac12\log17\) and \(\tfrac12\log(1+16\pi^2)\).
It exceeds the tangent drop, and convexity on the initial segment extends the majorization to zero.
The slope bound persists along the tangent, and the bounded error has support of length at most \(4s\).
Summation gives a single \(u\) independent of the tests.

For an interior cut the endpoint interpolation is at most the value at distance \(\min(h,1/2)\).
The derivative bound limits the positive excess by the indicated log distance ratio, with integral at most \(2h\).
Cuts outside the open arc give no excess.
This also handles a coincident pair of endpoints, with infinite endpoint deficit giving a trivial bound.
For the Poisson alternative one integrates the interpolation inequality before applying convexity to the two endpoint deficits of the total logarithm.
The logarithmic kernel is integrable against the reflected probabilities away from circle atoms at the evaluation point.
The disjoint adjacent intervals charge each root probability by at most one in total, and each grid endpoint receives two half weights, yielding the error \(2d/N\).

The discarded radial contributions to (3) sum to at most \(2\mu\).
For a wholly small grid one has \(H\le d\log2\), and each omitted root has \(s_\beta>1\).
On the unrotated integral grid without zeros the nonzero integer resultant excludes that case.
For (4), a sign normalizes the integral constant term and positive measure ensures a surviving nontorsion zero.
The single-polynomial bound with center zero therefore applies, and \(2H=\int|f|-\mu\).
Uniformly for \(0\le B\le H/2\), one can absorb both \(O(\mu)\) and the short-arc cost \(O(cH)\).
Then \(Nh_i\ge2\) gives (5) with \(k_i\ge Nh_i/2\), including the full circle.
Eventually \(N\ge d\) suffices since \(H\) diverges.

### Alternation, concentration and the negative coefficients

The reversal of \(Q_\eta\) is \(P+\eta z^{m+g}\), giving the asserted output and (7).
No seed zero occurs at a polynomial zero or a small grid sample, so cancellation elsewhere leaves the open-arc count unchanged.
At a pole of order \(l\) the leading sign in (7) gives \(\operatorname{sgn}c_\xi=\eta p_+\) in the crossing convention.
Since \(p_-=(-1)^l p_+\), the alternating block begins with \(-\eta p_-\) and ends with \(\eta p_+\).
Its negative count is exactly the prescribed crossing multiplicity, including common grid and polynomial zeros.
The blocks concatenate across each interval of constant sign and also around a wholly small circle.
Off-circle pairs add two to \(T\) and one to each exceptional count.
This proves both assertions of (6), and for \(N>d\) the uniform growth of \(k_i\) gives \(E_\eta(I_i)^2\gg k_iT_0(I_i)\) and (8) simultaneously.

Under the extra squarefree and torsion-free assumptions the reflected Fourier factors are \(e^{-s_\beta}e(-x_\beta)\).
Smoothing at \(e^{-1/d}\) squares to the parameter \(e^{-2/d}\) in the discriminant estimate.
The two frequency signs give a factor two, and the nonzero integer discriminant and the Vandermonde bound give \(d\le U\ll d\log(2d)\).
For \(v=s_\beta+1/d\le2h_i\), the kernel numerator \(1-e^{-2v}\gg v\) and the denominator is \(O(v^2)\) within \(v/4\) turns.
Thus a fixed positive fraction of the probability sees \(\psi_i\ge a_i\), also for a full circle.
Original arcs are disjoint, so the lower bound may sum over their separate roots despite overlaps of the tests.
In the double integral a character of index \(k\) contributes \(|k|\) by the geometric sum.
Taking the maximum costs at most the sum of the individual squared differences.
The support and slope bounds give \(\|\psi_i\|_2\|\psi_i'\|_2\ll a_i^2\).
Consequently Fourier Cauchy–Schwarz with \(a_i=T_0(I_i)\) yields \(\|T_0\|_2\ll d\|h\|_2+\sqrt U\), with the zero vector immediate.
This gives (9) and the first inequality in (10).
A retained contribution \(\gg H\) forces \(S\gg\min(H/d,H^2/U)\), giving the second inequality by (5).

With (11), discarded arcs have \(h_i<2T_0(I_i)/(\varepsilon N)\).
Equation (9) thus absorbs the term proportional to \(d^2V/(\varepsilon N)^2\).
The discarded cost is \(O(U/(\varepsilon N))\), smaller than half the lower bound in (5) for a sufficiently large absolute constant in (11).
This choice is independent of the sign.
At a grid point off the polynomial zeros, expanding \(z^N-1\) gives the displayed \(a_j^\eta\), the ordinary residue divided by \(\xi\).
Inside the retained arcs its sign is that of \(\eta(-1)^jP_c\), and a negative coefficient has modulus \((1/|P|-1)/N\).
At most \(T_0(I_i)\) adjacent pairs fail to alternate because every failure needs an intervening circle zero.
The discrepancy of the negative count from half the run is therefore at most \((1+\varepsilon k_i)/2\).
Equations (5) and (11) give \(\varepsilon k_i\gg H\), absorbing the endpoint error uniformly in \(\varepsilon\) and proving (12).

### Signed tests and further deletions

Normalize \(\int |W|=1\).
The frequency bound and the unit constant terms give \(|G(0)|\le1\) even at degree \(n\).
The boundary identity \(\Re G=W/2\) excludes a nonreal principal coefficient at a simple pole.
The centered kernel argument gives \(\sum c_\xi=\int W-2\Re G(0)\), so the absolute sum is at most \(3+2F(W)\).
The square root argument above then bounds the positive logarithmic integral of \(G/(1+F(W))\) by an absolute constant.
Division by \(|W|\) costs at most \(\Gamma(W)+\log2\).
Where \(|P|\le1/2\), the lower bound on \(|Q_\eta|\) and \(|D|\le2|P|\) lose at most \(\log4\) in the truncated comparison.
Elsewhere the deficit is at most \(\log2\).
This gives (13) with no arithmetic or discriminant input.

For (14) only shallow grid points can contribute negatively, and their coefficients have modulus at most \((1+e^B)|W(\xi)|/N\).
The Fourier coefficients of \(K_q\) are \((1-|j|/q)_+\).
Thus \(2K_{2N}-K_N\) reproduces the entire range through \(n=m+g<N\).
For a translation by \(x\) the grid averages of \(K_{2N}\) and \(K_N\) are \(1+\cos(2\pi Nx)\) and one, respectively.
Integrating the absolute convolution gives the claimed factor five, hence \(\log(1+F(W))\le B+\log11\).
The decreasing, unit Lipschitz function \(b\mapsto H_b\) proves (14).
For the proposed example \(z^n W=\eta P(z)(z^{2m}+1)/2\).
Cancellation gives \(c_\xi=1/N\) at any common zero regardless of multiplicity, and the remaining coefficients have the claimed signs at small points.
The mean of \(\log|\cos(m\theta)|\) is \(-\log2\) by the circle formula for \(1+z^{2m}\), giving the stated upper bound for the infimum.

For (15), the construction in v6 applies to the shortened list because only the prescribed orders and the sum of the interior radial logarithms enter it.
All disk roots remain covered, and the latter sum is at most \(\mu\).
The frequency bound is \(L-1=n\), so zero is regular.
The v4 sign calculation applies at every circle root of \(P\) and every deep grid point, while an omitted grid point is off the polynomial zeros and already has order at most one.
Consequently (14) gives (15) since \(L-M\ge\delta L\) and \(\mu\le1\).
For at least \(M\) remaining points the full-circle bound suffices by \(H_B\le d\log2\) and \(d\le2L\).
For \(B\le H/2\), the lower bound \(H_B\ge H/2\) absorbs the additive \(L\) on shrinking integral sequences.
This last argument needs neither the fine mesh in (11) nor a prescribed location of the occupied arcs.

### Dependency evidence and source scope

I checked the current crossing and prediction arguments directly, including the use of \(r<M\) in place of the older \(2r\le M\).
The comparisons to C961 v5, C147 v285 and C147 v282 concern the cost of the old test, the scale invariant loss and the use of a maximum, respectively.
The new estimates do not assume the previous spacing, pole count or weighted orbit hypotheses.
I used [R1613](Yin_R_G1613_v1.md#finding) for the recorded classical attributions in the current C917 v80, whose proof text now includes those citations.
I checked the two seed formulas directly, independently of the self-review selected in C345 v1.

For the earlier arithmetic theorems I used [R1477](Yin_R_G1477_v1.md#finding), [R1480](Yin_R_G1480_v1.md#finding), [R1412](Yin_R_G1412_v1.md#finding) and [R1527](Yin_R_G1527_v1.md#finding) within their recorded scopes.
The v201 and v203 proof bodies reproduce the earlier digests on removing the added normalization attribution and reverting the opening measure convention, respectively.
The current v203 explicitly uses the Haar probability required by R1480.
The v211 body matches the 27,339-byte version in R1527.
I also checked the Fourier series for reflected roots and the seminorm identity against the current v45 proof.
The Den09, Hay59 and ABR01 records support the total measure convention, integrable boundary zeros and normalized disk kernel.

One attribution can be supplied for the sampling step of the inspected v7.
I checked [Dũng, Temlyakov and Ullrich, Hyperbolic Cross Approximation, arXiv:1601.03978v3, §2.1, pp. 15–16](https://arxiv.org/pdf/1601.03978v3#page=15), including Theorem 2.2.
Here \(K_q(x)=\mathcal K_{q-1}(2\pi x)\) in their notation and the reproducing kernel is their de la Vallée Poussin kernel \(\mathcal V_N\).
Their formula (2.10) uses \(4N\) samples.
The translated \(N\)-point estimate with constant five follows from the local calculation above.
This attribution leaves no mathematical premise unresolved.

I did not re-audit the full earlier theorem chains, the original proofs behind the source units, unrelated results in the cited papers or the development history.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v6 comparisons](../../claims/Yin_C_G0961_v6.md#origin) | Single-scale cost and the disjoint-arc approach, excluding development history. |
| [Finding](#finding) | [v6 assertions](../../claims/Yin_C_G0961_v6.md#statement) | Real reduced pairs, all prefixes, counts with multiplicity, (1)–(2), the full circle and every permitted deletion. |
| [Finding](#finding) | [Mean loss](../../claims/Yin_C_G0961_v6.md#logarithmic) | All multiplier orders, Fourier projections, centered kernel, boundary values and (3). |
| [Finding](#finding) | [Disk prediction](../../claims/Yin_C_G0961_v6.md#prediction) | Degree ranges, the empty list, minima, radial normalization and (4)–(5). |
| [Finding](#finding) | [Lower determinant](../../claims/Yin_C_G0961_v6.md#runs) | Rotation, equal directions, all run lengths, mixed distances and (6)–(8). |
| [Finding](#finding) | [Upper determinant](../../claims/Yin_C_G0961_v6.md#upper) | Divided differences on the disk, cancellation and repeated nodes by monic division. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G0961_v6.md#assembly) | All degree budgets, split multiplicities, radial sum and loss of the product. |
| [Finding](#finding) | [Half-degree seeds](../../claims/Yin_C_G0961_v6.md#canonical) | Both signs, visibility, integer presentations, reduced degrees and both cases of (9). |
| [Finding](#finding) | [v7 comparisons](../../claims/Yin_C_G0961_v7.md#origin) | Projected counts, Poisson formulation and separation of the signed test from the discriminant argument. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0961_v7.md#local) | All radii, common integrable error, cuts, coincident endpoints, (1)–(2) and the rotated-grid inequality. |
| [Finding](#finding) | [Small samples](../../claims/Yin_C_G0961_v7.md#grid) | Every rotation, exceptional full circle, resultant, thresholds, constants and (3)–(5). |
| [Finding](#finding) | [Two seeds](../../claims/Yin_C_G0961_v7.md#alternation) | Identities (6)–(8), cancellation, common grid zeros, multiplicities and simultaneous signs. |
| [Finding](#finding) | [Run lengths](../../claims/Yin_C_G0961_v7.md#energy) | Discriminant and Fourier normalizations, variable disjoint arcs, maximum test and (9)–(10). |
| [Finding](#finding) | [Grid coefficients](../../claims/Yin_C_G0961_v7.md#residues) | Common subfamily, both signs, uniform mesh requirement, adjacency failures and (11)–(12). |
| [Finding](#finding) | [Signed tests](../../claims/Yin_C_G0961_v7.md#signed) | Orders, signs, all real multipliers in the prescribed range, sampling, (13)–(14) and the example. |
| [Finding](#finding) | [Shallow deletions](../../claims/Yin_C_G0961_v7.md#retained) | All \(m>g\), both signs, arbitrary additional deletions, (15) and its uniform consequence. |
| [Finding](#finding) | [Reduced pair](../../claims/Yin_C_G0961_v4.md#statement) | Circle cancellation, crossing signs, orders, disk list and prefix convention. |
| [Finding](#finding) | [Local pole calculation](../../claims/Yin_C_G0961_v4.md#majorant) | Surviving simple poles, signs and Laurent corrections without the supremum bound. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0961_v4.md#universal) | Construction on any list of nonzero nodes shorter than the allotted length, with repetitions. |
| [Finding](#finding) | [Visible pole](../../claims/Yin_C_G0961_v4.md#arithmetic) | Original integral germ and radial passage for rational functions with boundary singularities. |
| [Finding](#finding) | [Short-arc comparison](../../claims/Yin_C_G0961_v5.md#statement) | Separate treatment of interior nodes and the common parameter charging the circle list. |
| [Finding](#finding) | [Prediction comparison](../../claims/Yin_C_G0917_v80.md#comparison) | Original distinct circle nodes, scales and restriction on the upper determinant estimate. |
| [Finding](#finding) | [Arc functional](../../claims/Yin_C_G0917_v80.md#occupancy) | Agreement of the half-open arc definitions for circle sets of size at most the scale. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_G0917_v80.md#determinant) | Least norm, constant column, square determinant and the change off the unit circle. |
| [Finding](#finding) | [Rotated assignment](../../claims/Yin_C_G0917_v80.md#grid) | Unused cut, product identity and Ptolemy comparison between runs. |
| [Finding](#finding) | [Triangular transformation](../../claims/Yin_C_G0917_v80.md#differences) | Generating series, factorial estimate and upper volume bound. |
| [Finding](#finding) | [Seed formulas](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Equations (9)–(10), integrality, constant terms and the degree restriction for both choices. |
| [Finding](#finding) | [Integral meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Uniform positive alternative for the actual disk pole sum at bounded radial height. |
| [Finding](#finding) | [Transform bound](../../claims/Yin_C_G0147_v201.md#transform) | Positive square root, finite complex measures and scaling to inner circles. |
| [Finding](#finding) | [Integer presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Length in (1) at the joint Haar height with common factors allowed. |
| [Finding](#finding) | [Term lower bound](../../claims/Yin_C_G0147_v158.md#bounds) | First estimate for the full unit orbit and arbitrary presentation at the reduced degree. |
| [Finding](#finding) | [Scale invariant loss](../../claims/Yin_C_G0147_v285.md#proof) | Comparison with the return to an integral series and the reciprocal multiplier cost. |
| [Finding](#finding) | [Root probabilities](../../claims/Yin_C_G0147_v255.md#density) | Boundary formula for reflected roots and point masses at circle roots. |
| [Finding](#finding) | [Absolute logarithmic moment](../../claims/Yin_C_G0147_v211.md#statement) | Single polynomial with unit constant term up to sign, zero center and small positive measure. |
| [Finding](#finding) | [Reflected discriminant](../../claims/Yin_C_G0147_v45.md#energy) | Deficit and (2) at \(r=e^{-2/d}\) with the full original root list. |
| [Finding](#finding) | [Double integral](../../claims/Yin_C_G0147_v45.md#transport) | Exact seminorm identity for normalized circle measure only. |
| [Finding](#finding) | [Localized maximum](../../claims/Yin_C_G0147_v282.md#proof) | Comparison with controlling overlapping tests by their maximum. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic normalization and one-variable root product. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered corollary (1.2) with zeros of any order on the circle. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability normalization and the kernel used for the local mass bound. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Attributions for the Vandermonde, Ptolemy, monomial divided differences and Gram estimates. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Earlier proof coverage of the uniform gap and complex transform, including normalization. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Earlier proof coverage of the double exponential presentation for Haar probability. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Linear compression and full-orbit term bound. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | Later of the two inspected v211 proof texts and the single-polynomial consequence. |
