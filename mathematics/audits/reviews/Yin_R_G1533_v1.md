---
author: Yin
---

# Independent whole-proof review of adjoining the unit disk to an algebraic branch cut

<a id="finding"></a>
## Finding on C0855 v8

At 2026-12-12T21:31 UTC I completed the independent mathematical examination for Yin of the [fixed candidate](../../claims/Yin_C_G0855_v8.md), lines 1–239, SHA-256 `FF4BE589482B9834E50877BB0C94837FBD5C550720F209AFA9685CADE5456FFF`.
I was the reviewing agent and participated in neither development nor repair.
I received the fixed input and the requested tests without proposer discussion, defense or a prior verdict on v8.
I examined the statements, proofs and necessary mathematical premises and formed my findings before comparing the earlier project reviews of those premises.

**I recommend a proved assessment for (1)–(3), the supporting identities (4)–(7) and the stated application to each positive full power.**
I found no blocking mathematical gap.
The comparison is additive, uniform in the compact cut for given \(n,u\), with the full \(u\)-dependence in (1).
The source and notation issues below do not require a change of proof.
This finding makes no adoption and covers no height assertion, later revision or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

### Equilibrium and the circle charge

I checked [v7 (5)–(6)](../../claims/Yin_C_G0855_v7.md#energy) for any compact \(H\) carrying a finite-energy probability.
For \(V=-\log\operatorname{cap}H\), expectation of the log Vandermonde gives \(I(\nu)\ge V\).
Conversely an empirical maximizing \(q\)-tuple has energy for the kernel capped at \(M\) at most \(M/q-(1-1/q)\log D_q(H)\), where \(D_q\) is the finite transfinite diameter.
Weak compactness, continuity of the capped product integrals and then increasing \(M\) give a minimizer of energy \(V\).
First variation against a finite-energy probability on \(H\) gives mutual energy at least \(V\), automatically so if infinite.
Normalized restrictions of the minimizer \(\omega\) inherit finite energy, hence \(U^\omega=V\) almost everywhere for \(\omega\).
Lower semicontinuity gives \(U^\omega\le V\) on its support.
For exterior approaches \(z\to p\) to the support, a nearest support point \(y\) satisfies \(|y-w|\le2|z-w|\) for every support point \(w\).
The excess over \(U^\omega(y)\) near \(p\) is bounded above by \(\log 2\) times the mass of that neighborhood, and the remaining log ratio tends uniformly to zero off any fixed neighborhood.
Atomlessness and the maximum principle on all complementary components, with decay at infinity, give the global bound and thus equality in the mutual integral.

For the reciprocal-distance logarithm the truncated Gaussian integral in v7 is dominated by the absolute logarithm because its integrand has constant sign at each distance.
The constant kernel cancels for mass zero and expansion of the Gaussian on compact supports gives a sum of squares with nonnegative coefficients.
Absolute integrability against the variation product permits passage to the limit and excludes diagonal mass.
For \(\chi=\chi_+-\chi_-\) of mass one the mutual energy with \(\omega\) is at least \(V\), since the positive part on \(H\) gives its mass times \(V\) and the subtracted part anywhere gives at most its mass times \(V\).
The kernel has a common lower bound on the compact supports.
Thus \(I(\chi-\omega)\ge0\) gives \(I(\chi)\ge V\) with the required sign.

For \(H\supset D\), normalized area has finite energy by local integrability, so its mutual equality and the global upper bound give equality area-almost everywhere in the open disk.
The disk mean inequality gives equality at every interior center.
The circle mean of the kernel at radius \(r\) is \(-\log\max(r,|w|)\), including contact.
Subtracting the finite value at zero gives exactly the nonpositive integral in line 77, forcing zero mass on every \(|w|<r<1\).
A lower bound permits the integrations after shifting the kernel.
Evaluation at zero now gives (5).
On \(|z|\le a<1\) the real part of the analytic series with coefficients \(\int w^{-j}\,d\omega(w)/j\) vanishes, and its constant coefficient is zero.
Uniform absolute convergence follows from \(\sum a^j/j<\infty\), so every coefficient vanishes.
The Poisson mean of \(v^{-j}=\overline v^{\,j}\) at \(1/\overline w\) is \(w^{-j}\).
Mass one, conjugation and uniform density give (6), including any charge on the circle itself.

### Signed trial and numerical error

For arbitrary compact \(K'\) carrying the chosen \(\nu\), the exterior restriction \(\sigma\) of the equilibrium on \(K'\cup D\) is carried by \(K'\), and \(\beta\sigma\le\lambda\).
The two summands of the signed trial are dominated in sum by \(\nu+\omega+\lambda\).
Their absolute pairings are finite by (4), the self-energies, the bounded circle potential on the compact union and the lower kernel bound.
The signed inequality applies at \(K'\) even if it misses the circle.
In the expansion \(I(\omega-\lambda)=l\) and \(I(\nu,\omega-\lambda)=-l+\int\log^+|z|\,d\nu\), proving (7).
Here \(\log^+0=0\).

I rechecked [DC5](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) for the full simple monic integer polynomial, with no Salem hypothesis.
For incoming nearest-neighbor edges of lengths \(r\ge t\), the opposite side is at least \(r\), so the angle has cosine at most \(t/(2r)\).
There are at most six incoming edges even with ties, hence degree at most seven and at most twelve forbidden colors per edge in greedy coloring.
Keep only edges shorter than one.
For a matching of size \(h\) the disjoint Vandermonde row differences divided by their separations have norms at most \(n^{3/2}\max(1,|b|,|c|)^{n-1}\) for endpoints \(b,c\).
An unchanged row costs at most \(\sqrt n\max(1,|b|)^{n-1}\).
The product bound for the transformed determinant is \(n^{n/2+h}\exp(2(n-1)u)\).
The original absolute determinant is at least one by the nonzero integer discriminant.
Since \(h\le n/2\), thirteen matchings and at most two orientations give \(\sum_i\log^+(1/\delta_i)\le26n\log n+52nu\), where \(\delta_i\) is nearest separation.

In [DC6–DC8](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) the auxiliary cap is one even for \(u=0\).
The second root is farther than \(r_i\), and first hitting the boundary gives a path projecting onto an interval of length \(r_i\).
The first-hit parameter is Borel since its sublevel sets are projected compact initial paths intersected with this interval.
The lift expands distances, so its energy is at most \(\log(4/r_i)=\log(32n)+\log^+(1/\delta_i)\).
For \(i\ne j\) the two radii together cost at most \(1/(4n)\) of the center distance, giving a log loss at most \(1/(2n)\).
The ordered center sum is \(-\log|\operatorname{disc}S|\le0\), including roots at zero and on the circle.
Weights \(1/n^2\) thus give
\[
 I(\nu)\le\frac{\log(32n)+26\log n+52u}{n}
              +\frac{n-1}{2n^2}.
\]
The function \(\log\max(1,|z|)\) is 1-Lipschitz and the mean displacement is at most \(1/(8n)\).
Twice its integral adds at most \(2u/n+1/(4n)\).
This gives exactly the advertised allowance \(54u+3/4\) in the numerator after rounding up, valid already at \(n=2\).

### Arbitrary cuts and global monodromy

Writing the rational function as \(\prod_i(z-\beta_i)^{s_i}\) gives \(s_i=\pm1\), \(\sum s_i=0\) and leading ratio one.
A holomorphic continuation squares to that function by meromorphic identity on the connected exterior.
It excludes every simple zero and pole there, ruling out the empty cut.
A sufficiently large closed disk is admissible, so the infima have competitors.

The closed dyadic unions decrease to \(K\) by parent inclusion and the square diagonal bound, including all squares at grid contacts.
Their polygonal boundaries have the same unbounded complements as the unions, contained in the original continuation domain.
After filling, each root lies in a finite polygonal component.
The outer loop in [v5](../../claims/Yin_C_G0855_v5.md#argument) can isolate each such component, including at vertex contacts.
In a sufficiently small thickening one avoids the other components and one path from each to infinity in the complement of the chosen full component, so filling the thickening encloses none of the others.
The resulting exterior loop forces even root count in each component.
The closest-component joins stay inside the filling because the exposed boundary lies in one outer graph component, so at least one endpoint is interior and any exit would meet the existing graph strictly between the endpoints, contradicting minimal distance.
Equivalently, within a connected union of filled grid squares one can join the finitely many roots along polygonal paths and subdivide at intersections.
Only this finite stage needs paths.

Writing \(F(A)\) for filling, the boundary \(B_j=\partial K_j\), the graph and \(K_j\) all have filling \(F(B_j)\).
For any \(B_j\subset A\subset F(B_j)\) one has
\[
 B_j\cup D\subset A\cup D\subset F(B_j\cup D).
\]
Polynomial maximum modulus in each Vandermonde coordinate preserves every finite diameter under filling, also for arbitrary bounded complementary domains.
This proves both capacity transfers, even when \(D\) closes a channel.
For any decreasing compact sequence, fixed tuple maxima converge by subsequences in the first compact power.
The finite diameters decrease in tuple size by multiplying all one-point deletions.
Taking their infimum after the fixed-size limit gives decreasing continuity, including a possible zero limit.
The multiplicative inequality passes to \(K\) and \(K\cup D\), giving \(\operatorname{cap}K\ge e^{-\epsilon(n,u)}\) since the disk has capacity one.
Monotonicity supplies the other side of (1).

For a curve in the exterior of a disk-containing competitor let \(i_a\) denote its index at \(a\).
The sign exponent is
\[
 \sum_i s_i i_{\beta_i}
 \equiv \sum_{\beta\in\mathcal E}i_\beta+(n-|\mathcal E|)i_0
 \equiv \sum_{\beta\in\mathcal E}(i_\beta-i_0)\pmod2.
\]
The index is constant on the connected closed disk.
This includes a root at zero, ramification on the circle and odd exterior count.
On the root-free unbounded domain polygonal paths reach every point from a fixed exterior base point.
Exponentiating half the path integral of the logarithmic derivative with the prescribed initial value is independent of path precisely under this parity condition, also for multiply connected domains.
No extension on bounded faces enters.
With no exterior points \(D\) itself works and \(L=0\).
For \(S=z(z-2)\) and radicand \(z/(z-2)\), \(D\cup\{2\}\) fails on a circle of radius between one and two, while \(D\cup[1,2]\) works.
A large circle has zero corrected sum even in this odd case.
The disk competitors are exactly the admissible supersets of \(D\), and adjoining \(D\) preserves admissibility.
Thus \(C\le L\le C+\epsilon(n,u)\) by infima without assuming attainment.

### Projection, contact and the one-ray case

Fill an arbitrary competitor \(H\).
A missed intermediate circle in a strict paired gap has corrected sum \(-(2j-1)\) in positive orientation, counting exactly the points farther out.
Every listed endpoint is realized by a root or by the disk at one.
This argument permits ties, collapsed intervals and a final interval attached to the disk.
On one ray the rotated \(T\) connects each pair, so the two indices coincide, and any unpaired index equals \(i_0\).
It is a competitor of the same capacity as \(T\).

For the equilibrium on \(T\), (5)–(6) give the asserted decomposition and log moment \(l_T\), and \(I(\omega_T-\lambda)=-l_T+2l_T=l_T\).
The least-angle selection has relatively closed sublevel sets by compactness of the angular interval and closedness of the filled set.
Its pushforward \(\tau\) preserves radius and mass, and distances cannot decrease.
Thus \(\tau\) has finite energy, as does the restriction \(\sigma\), by the common lower kernel bound.
The density
\[
 p(u)=\int_{r>1}\frac{r^2-1}{|u-r|^2}\,d\sigma(r)
\]
is lower semicontinuous by Fatou for nonnegative kernels.
By (6) it is at most one almost everywhere, hence everywhere since every open arc has positive arclength.
In particular \(p(1)=\int(r+1)/(r-1)\,d\sigma(r)\le1\).
This controls the density after any angular selection pointwise.
No separation or differentiation at contact is used.

For each fixed exterior \(w\), the Poisson formula at \(v=1/\overline w\) gives the swept potential \(-\log|z-v|\) outside and \(-\log|1-\overline z v|\) inside, with circle limits by bounded density for that fixed \(w\).
Subtracting gives [v7 (10)](../../claims/Yin_C_G0855_v7.md#disk), with correction \(-\log|w|\).
For \(\rho=\sigma,\tau\), domination of \(\beta\rho\) by \(\lambda\) bounds all needed pairings with the sweep, including at contact.
The constant integrates to zero against \(\rho-\beta\rho\), and the Green kernel vanishes on the circle.
The difference \(|z\overline w-1|^2-|z-w|^2=(|z|^2-1)(|w|^2-1)\) gives the factor \(1/2\) in the displayed energy.
The diagonal has product measure zero.
The kernel decreases with distance at fixed radii, giving \(I(\tau-\beta\tau)\le l_T\).
The trial \(\lambda-\beta\tau+\tau\) is a positive probability on the filling, with cross term \(-2l_T\) against \(\lambda\), so its energy is at most \(-l_T\).
This proves the first inequality in (3) and, with the rotated competitor, the asserted equality.
When all radii occur evenly the exterior intervals are points, invisible to finite-energy probabilities.
For instance \(S=z^2+4\) gives zero on the right, with no assertion that its two distinct exterior points can be discarded in \(L\).

### The real image and the length bound

For \(|z|,|w|\ge1\),
\[
 J(z)-J(w)=(z-w)(1-1/(zw)).
\]
Taking moduli gives line 205 exactly, with \(1/z\) and denominator \(|w|\).
Thus the integrated correction is \(+l_T\), yielding the stated upper bound on the image potential throughout \(E\).
The logarithms are bounded below in the potential convention on compact supports and (4) makes each potential on the right finite.
This also gives finite energy of \(\rho=J_*\omega_T\), without assuming injectivity on the circle.
The indicated section over \(E\) is Borel and takes values in \(T\).
For its lift \(\nu\) of the real equilibrium, the bound \(|J(z)-J(w)|\le2|z-w|\) adds at most \(\log 2\) to the energy under lifting.
Inversion adds at most \(2\log\max_T|z|\).
Both lifted probabilities therefore test (4) on \(T\), giving \(-2l_T+l_T\).
The other side is the mutual energy of \(\rho\) and the equilibrium of \(E\), equal to \(-\log\operatorname{cap}E\).

Line 219 abbreviates the last invocation as “(4) on \(E\)”.
The local setup of (4) assumes \(H\supset D\), which \(E\) fails.
The general [v7 (5)](../../claims/Yin_C_G0855_v7.md#energy) explicitly invoked at line 65 applies because \(E\) contains \([-2,2]\) and carries its finite-energy arcsine probability.
This resolves the reference without any regularity assumption at \(2\) or any isolated point.
The ordered inverse translation across gaps expands distances, including either choice at the finitely many junctions.
The arcsine density on an interval of length \(a\) has energy \(\log(4/a)\) by the cosine parametrization and the circle mean.
The disjoint interiors give \(a=4+2\sum_j(\cosh b_{2j-1}-\cosh b_{2j})\), hence the factor \(1/2\) inside the logarithm.
With a single exterior logarithm \(b\), the joined interval has length \(2+2\cosh b\), giving capacity \(\cosh^2(b/2)\), consistent with the normalization.

### Positive powers and limits

I used exactly the monic irreducible reciprocal integer polynomial of [C0858 v8](../../claims/Yin_C_G0858_v8.md#statement) with constant term one, \(\mu=m(P)>0\) and degree \(d\) preserved by every positive power of a root.
For each integer \(k\ge1\), the two lists \(\alpha_i^{2k}\) and \(\alpha_i^{4k}\) are full simple orbits.
An intersection would identify them despite their distinct total measures \(2k\mu,4k\mu\).
The reversed product is monic integral by symmetry and integrality, of degree \(2d\), with no root at zero.
The ratio of the two monic products is \(P_{2k}(1/z)/P_{4k}(1/z)\), with value one at infinity, so its plus square root is precisely the required germ.
Thus \(u=6k\mu\), the exterior logs are \(2k,4k\) times each positive original log, and arguments are multiplied by the corresponding exponents modulo \(2\pi\).
The exterior count is even in this application.
No simplicity across different applications is needed.

Line 234 uses \(C_X\) without introducing the symbol in the linked v10 statement.
It means the minimum in [C0858 v10 (1)](../../claims/Yin_C_G0858_v10.md#statement), explicitly named in [v11, line 19](../../claims/Yin_C_G0858_v11.md#statement).
Only the notation is taken from v11.
For each \(k\) one uses the corresponding powered curve and germ.
The powered minimal polynomial is again reciprocal by inversion, with no fixed root under inversion, and retains full degree under subsequent powers.
The admissible classes and coordinate \(z=1/x\) coincide, so the infimum equals that minimum.
For attainment I rely on the unchanged [v10 decision](../../claims/Yin_C_G0858_v10.md#decision-extremal-cut) and [R1525](Yin_R_G1525_v1.md#finding).
I checked the interface through the positive sheet, the expansion \(g_0=\log|z|+c+o(1)\) giving log capacity \(-c\), the exponent \(-(2m+1)c\) per adjacent step summing to \(-m^2c\), the nonzero returning jets and the contour comparison.
The first \(2m\) rows leave \(a_{i+j+1}\) after reversal, with two Vandermondes and coefficient \(1/4\) on \((2m)^2\).
This uses fixed data at each power and no uniform return time.
No part of (1)–(3) needs determinant growth or attainment.

The displayed allowance at power \(k\) is
\[
 \epsilon(2d,6k\mu)=
 \frac{\log(64d)+26\log(2d)+324k\mu+3/4}{2d}.
\]
Line 238 is a scale warning.
The allowance is \(O((\log d)/d)\) when \(k\mu=O(\log d)\), with no such estimate uniform in unrestricted powers.
It does not estimate the discrepancy from below.

I tested both limitations within the reciprocal class.
For \(P=x^4-x^3+3x^2-x+1\), \(t=x+x^{-1}\) satisfies \(t^2-t+1=0\).
The norm of \(t^2-4=t-5\) is \(21\), so the quadratic over the trace field is irreducible.
No root is real or on the circle.
For an exterior root \(x=Re^{i\theta}\), \(A=(R+R^{-1})^2>4\) satisfies \(4\cos^2\theta=1/A\) and \(1=|t|^2=A-4+1/A\).
For \(v=x/\overline x\), the number \(v+v^{-1}=1/A-2=(1-\sqrt{21})/2\) has a conjugate above two, excluding torsion.
The only equal-modulus pairs are conjugates and their inverses, so every power keeps degree four, but each exterior radius in (3) occurs evenly.

For the scale test let \(q\ge2\) be a power of two and take
\[
 P(x)=x^{2q}+2x^{q+1}-8x^q+2x^{q-1}+1 .
\]
The translate \(P(x+1)\) is \(x^{2q}\) modulo two with constant term \(-2\), so [Eisenstein's criterion](../literature/Con26d/Yin_U001.md#con26d-u001) applies.
The equation \(x^q+x^{-q}+2(x+x^{-1})=8\) excludes unit roots and has a positive solution \(R>1\).
Equality in the triangle inequality at modulus \(R\) forces every term positive real, hence only \(R\) has that modulus.
A torsion quotient of distinct roots would persist after sending the first to \(R\) by a field automorphism, which is impossible.
All powers retain degree \(d=2q\).
For each exterior modulus \(r\), \(r^q\le8+1+2r+2\le13r\).
Thus the \(q\) positive logs are at most \(\log(13)/(q-1)\), their sum is bounded, and their square sum is \(O(1/d)\).
The displayed allowance at \(k=1\) is of order \((\log d)/d\), larger even than the corresponding doubled and quadrupled square sum for large \(d\).
These are checks of the limitations only.

### Source completeness and prior evidence

I checked the following sources at statement and applicability depth, without a full external proof audit or a priority search.

- [Den09, arXiv:0905.0604v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) gives the Haar convention.
  The [source unit](../literature/Den09/Yin_U001.md#mahler-measure) gives the one-variable conversion, also obtained by integrating the circle mean for each factor.
- [Dim19, arXiv:1912.12545v1, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) identifies transfinite diameter with capacity for compact sets.
  Its simple-connectivity condition concerns the additional mapping-radius formula.
  [Saf10, arXiv:1010.3760v1](https://arxiv.org/pdf/1010.3760v1), Lemma 1.7, Theorems 1.9 and 1.12, Examples 1.10–1.11, (2.3)–(2.4), (3.14)–(3.22) and Example 3.8 match the minimum, circle and interval normalizations, Frostman bound and Poisson sweep.
  The exterior correction for original minus swept charge has negative sign.
  Example 3.6 uses \(J/2\).
  [FMT24, pp. 685–686 and Remark 3, p. 695](https://link.springer.com/content/pdf/10.1007/s11118-024-10125-9.pdf#page=11) matches the variation-integrable mass-zero sign in v7.
- For the two analytic steps in lines 93 and 179 I checked the density statement in [Tao, Higher order Fourier analysis, proof of Proposition 1.1.2](https://terrytao.wordpress.com/wp-content/uploads/2011/03/higher-book.pdf#page=14) for the one-dimensional torus and [Tao, 245A Notes 3, Corollary 16](https://terrytao.wordpress.com/2010/09/25/245a-notes-3-integration-on-abstract-measure-spaces-and-the-convergence-theorems/) for nonnegative measurable functions of \(r\) on the finite measure space of \(\sigma\).
  I accept these standard inputs at those scopes.

The candidate lacks precise attribution for three classical comparisons proved locally.
[Baernstein and Solynin, *Monotonicity and comparison results for conformal invariants*, 2013, Theorem A (6.3), p. 106 and Lemma 1 (6.9), p. 108](https://ems.press/content/serial-article-files/38410#page=16) identify the Pólya–Szegő symmetrization inequality and the real-set bound.
Circular symmetrization of a closed thickening of the filling retains the disk and contains every prescribed positive radius, since the thickening meets each such circle in a positive-length arc.
Decreasing continuity removes the thickening.
For the length bound translate \(E\) into the positive half-line and take the one-copy case of the lemma.
Only the inequalities are relevant.
[Rubin, *Chebyshev polynomials. Complexities in the complex plane*, Lund thesis, 2024, (36)](https://lucris.lub.lu.se/ws/portalfiles/portal/196743672/Avhandling_Olof_Rubin_LUCRIS.pdf#page=47) records the conformal capacity transformation, citing Ransford, Theorem 5.2.3.
I checked Rubin's statement directly.
The Joukowski map bijects the exterior of the disk onto the complement of \([-2,2]\) by the reciprocal quadratic roots.
Removing the additional radial intervals removes exactly their real images, and the leading coefficient at infinity is one.
These references identify the classical steps independently of the local proofs.
The parity obstruction and the all-root error are separate deductions.
I found no entries for the two Tao references, Baernstein–Solynin or Rubin in the inspected bibliography.
The responsible author can carry these locators and registrations forward under separate writing authority.
This is source follow-up only.

After my own checks I compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole), [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) and [R1530](Yin_R_G1530_v1.md#finding) for the normalization, separations, paths, topology, compact limits, signed energy and individual sweeps.
I compared [R1497](Yin_R_G1497_v1.md#finding), [R1499](Yin_R_G1499_v1.md#finding), [R1521](Yin_R_G1521_v1.md#finding) and [R1525](Yin_R_G1525_v1.md#finding) at the powered orbits, contours, germ and fixed-input minimum.
Their relevant findings agree.
I used no Salem degree threshold, discrepancy bound, detached-slit differentiation, arithmetic lower bound or conclusion from a downstream application.
This is an agent proof review, without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v8.md#statement) | Entire fixed statement, all quantifiers and constants in (1)–(3), both infima, ray equality, degeneracies and the application specified under Powers. |
| [Finding](#finding) | [Circle charge](../../claims/Yin_C_G0855_v8.md#disk) | (4)–(6), interior constancy, vanishing interior mass, moments, Fourier determination and contacts. |
| [Finding](#finding) | [All-root trial](../../claims/Yin_C_G0855_v8.md#trial) | (7), every error term, graph transfer, compact limits, global monodromy and (1)–(2). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0855_v8.md#radial) | Forced radii, ray equality, selection, sweep domination at contact and energy comparison in (3). |
| [Finding](#finding) | [Real image](../../claims/Yin_C_G0855_v8.md#real) | Joukowski identity, both lifts, general equilibrium test, length and final constant in (3). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0855_v8.md#powers) | Whole application and its limitations for each positive full power, with the explicit measure-dependent error. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural total log measure, monic root sum including zero and circle roots. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Equality with transfinite diameter for plane compacta. |
| [Finding](#finding) | [Interval energy](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation and arcsine energy only. |
| [Finding](#finding) | [DC5](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | Nearest separations for any monic simple integer polynomial of degree at least two. |
| [Finding](#finding) | [DC6–DC8](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | Paths, Borel lifts, self and mutual estimates with numerator cap one. |
| [Finding](#finding) | [Filled graphs](../../claims/Yin_C_G0855_v5.md#argument) | Filling, component loops and joins for finite polygonal graphs with simple radical branching. |
| [Finding](#finding) | [Compact approximation](../../claims/Yin_C_G0855_v6.md#argument) | Dyadic unions, boundary domains and decreasing capacity continuity including zero. |
| [Finding](#finding) | [General equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | Mass-zero positivity, (5) for arbitrary compacta carrying a finite-energy probability, and (6) with unrestricted negative support. |
| [Finding](#finding) | [Single sweep](../../claims/Yin_C_G0855_v7.md#disk) | Exterior Green kernel, Poisson probability and (10) for each exterior source. |
| [Finding](#finding) | [Classical sources](../../claims/Yin_C_G0855_v7.md#sources) | Saf10 and FMT24 at the stated energy and sweep interfaces. |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | Distinct simple orbits at levels one and two of each powered input. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Reciprocal input, degree hypothesis, reversed power products and plus germ. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0858_v10.md#statement) | Same unbounded domain, coordinate and minimum in (1) at each fixed input. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0858_v10.md#decision-extremal-cut) | Existing proof and R1525 coverage for attainment of that minimum only. |
| [Finding](#finding) | [Notation](../../claims/Yin_C_G0858_v11.md#statement) | Line 19 definition of the minimum symbol only. |
| [Finding](#finding) | [Irreducibility test](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on the monic translate at two for the reviewer's scale test only. |
