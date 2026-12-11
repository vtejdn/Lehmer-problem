---
author: Yin
---

# Independent review of the compression cost of powered Salem trace minima

A separate agent acting for Sheng Yin examined the three sections prepared for G0147 v124 on 2026-12-11 at 04:21 UTC, with fixed SHA-256 `354EAC4271A1A6480EEFA26234261DF2DFFF5CAA36CD5E0DB5868D2BA6B00196`.
The reviewer had previously examined related trace-compression results and consulted the specified interlacer interface before receiving the fixed text, took no part in developing the present family and received no author explanation or previous findings on it.

<a id="finding"></a>
## Both sides of each grid center and the uniform cost inequalities

I find (1) valid for the three indicated optimal costs at the full trace denominator of \(\lambda_n^r\).
The lower estimate accounts for every possible integral complement, and the second-kind Chebyshev polynomial realizes the upper estimate in the strict negative-constant class.
The constants in (1) are absolute, while the measure window and the bound on the genuine dyadic data may depend on the chosen parameters.

The two roots of \(h\) are \(\theta_A>1\) and \(-1/\theta_A\), and \(A^2+4\) is strictly between the consecutive squares \(A^2,(A+1)^2\) for \(A\ge5\).
The fixed nonreciprocal Pisot completion theorem therefore applies to the minus sign.
The polynomial \(z^n h-h^*\) factors as \((z^2-1)P_n\) by direct multiplication, since \(n\) is even.
On the unit circle, \(h(z)/z=-A+2i\sin t\) and \(h^*(z)/z=-A-2i\sin t\).
The resulting equation gives \(|z^n-1|=4|\sin t|/|{-A+2i\sin t}|\le4/A\).
For a torsion root every cyclotomic conjugate obeys the same strict bound below one, so the algebraic integer \(z^n-1\) has norm zero.
Substitution gives \(\sin t=0\), and \(P_n(1)=2-An/2\), \(P_n(-1)=2+An/2\) show both endpoint factors occur just once.
This leaves exactly the Salem minimum for sufficiently large \(n\), subject to the fixed-seed threshold.
Its positive exterior root approaches \(\theta_A\).
An automorphism taking one member of a putative collision of \(r\)-th powers to \(\lambda_n\) would produce a second conjugate of its maximal modulus.
Thus the full power still has degree \(n\), and pairing each conjugate with its reciprocal gives \(d=n/2\) trace nodes, of which \(d-1\) are compact.
The logarithmic measure of the powered Salem number is \(r\log\lambda_n\).

For an original turn \(t/(2\pi)\) and its powered turn \(x\) folded to \([0,1/2]\), the distance \(\|Qx\|\) equals \(\|nt/(2\pi)\|\) since \(n=rQ\) and folding preserves distance to the integers.
Equation (2) gives this distance as \(|\arctan(2\sin t/A)|/\pi<1/A\).
The \(Q/2+1\) intervals are centered at \(l/Q\), \(0\le l\le Q/2\), with radius \(1/(AQ)\) and truncation at the endpoints.
There are at most \(Q/2\) transitions between different intervals along consecutive compact nodes, including when some intervals are empty.
There is only one more gap, between the largest compact trace and the exterior trace.
Each such gap can contain at most one complementary root.
In a same-interval gap there can be at most one occupant on its exact center, and any center can be used in at most one gap of a given complement.
The other occupants lie at strictly positive distance at most \(1/A\) in the multiplied coordinate.
Absorbing the exceptional directions leaves a monic integral complementary polynomial of degree \(d-k\) with simple torsion traces in distinct open gaps, also for either sign of a seed at an individual norm.
Its reciprocal lift consists of complete primitive orbits with \(2(d-k)\) roots counted with multiplicity, allowing a double lift at an endpoint.
The complete-orbit estimate thus counts at most \(2Cd/\sqrt A\) lifts in the nonzero strip, and each remaining occupant contributes at least one such lift.
Adding the three counts gives \(d-k\le Q+2+2Cd/\sqrt A\).
This proves the lower estimate because \(Q=2d/r\), with no restriction on the choice of complement from one denominator to another.
For the full-space presentation the complement has degree zero and the same bound is automatic.

The ratio in (2) equals \(\exp(2i\arctan(2\sin t/A))\), giving the minus sign in \(f(t)=nt-2\arctan(2\sin t/A)\).
Its derivative differs from \(n\) by at most \(4/A\), and it advances by \(2\pi n\) per turn.
At \(t_j^0=2\pi j/n\), the sign of \(2\pi j-f(t_j^0)\) is the sign of \(\sin t_j^0\), so monotonicity gives precisely the claimed sign for \(t_j-t_j^0\).
The defining equation bounds the powered displacement in turns by \(2/(\pi AQ)<1/(2Q)\).
The \(r\) preimages of each center are equally spaced and the longest arc omitting them has length \(2\pi/r<\pi\).
Consequently both open sine half-circles contain an original direction.
Exactly these nonzero sine choices move the resulting roots to opposite sides of the center.
They cannot produce an endpoint root because \(f(0)=0\) and \(f(\pi)=n\pi\), with unique solutions for those indices modulo \(n\).
The displacements stay shorter than the adjoining half-grid intervals.
At the centers \(0\) and \(1/2\) use the inward neighbor, and at every interior center use both neighbors.
This gives a compact node in each of the \(Q\) upper-semicircle open half-grid arcs.
As a separate numerical check, at \(A=5,r=3,Q=8\) solving the strictly monotone phase equation gives eleven compact points, with one or two in each of those eight arcs.

The \(Q-1\) interior half-grid points have distinct traces under the strictly monotone map \(x\mapsto2\cos(2\pi x)\), and their traces are the zeros of \(U_{Q-1}(y/2)\) by the sine formula.
The monic integer recurrence gives the required polynomial with each root simple.
No such trace is a node, since its two reciprocal lifts are torsion.
The occupied half-grid arcs separate every consecutive pair of proposed roots and put a compact node past each of the extreme roots.
Hence the \(Q-1\) complementary roots occupy distinct internal gaps, and the last gap leading to the exterior trace is empty.
Taking plane dimension \(d-Q+1\) gives \(1\le d-Q+1<d\) since \(r\ge3\) and \(Q\ge2\).
The specified-interlacer construction therefore gives a strict negative-constant seed at every sufficiently large integer absolute norm for this denominator.
The threshold may depend on the denominator, which is sufficient for the bound on the optimal costs.

For a fixed \(\epsilon\), \(r=\lceil8/\epsilon\rceil\) bounds \(2/r\) by \(\epsilon/4\), and a large absolute factor in \(A\asymp\epsilon^{-2}\) bounds the orbit-count loss by another \(\epsilon/4\).
The absolute additive loss is then absorbed for large \(d\).
The limit \(r\log\theta_A\) is positive and \(O(\epsilon^{-1}\log(2/\epsilon))\), so a compact interval around that limit covers the eventual sequence with the asserted upper endpoint.
The limit assertion at fixed \(r\) takes \(Q\) large at each fixed \(A\) before sending \(A\) to infinity.
Multiplication of the \(r\) rotated copies of the complete polynomial bounds the coefficient length after powering by \((2(A+2))^r\).
The two endpoint roots contribute a cofactor of degree two even when they power to the same root.
Subtracting its bounded boundary logarithm, then applying the power transfer and the first-coefficient bound, gives bounded genuine dyadic data at fixed \(A,r\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Grid fractions](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Grid fractions](#finding) | [The Salem family](../../claims/Yin_C_G0147_v124.md#family) | Quadratic seed, completion, norm argument excluding further torsion, power degrees and measure limit. |
| [Grid fractions](#finding) | [Orbit clusters](../../claims/Yin_C_G0147_v124.md#clusters) | Folded phase tolerance, all three gap counts, complete primitive orbits and the lower bound for every admissible presentation. |
| [Grid fractions](#finding) | [Doubled grid density](../../claims/Yin_C_G0147_v124.md#interlacer) | Signed phase displacement, endpoint arcs, Chebyshev complement, strict seed costs, dependence on the parameters and bounded dyadic data. |
| [Grid fractions](#finding) | [Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Fixed nonreciprocal Pisot seed, sufficiently large delays, unique Salem factor and the exterior limit. |
| [Grid fractions](#finding) | [Three optimal costs](../../claims/Yin_C_G0147_v110.md#costs) | Absorption, integral complement of degree \(d-k\), distinct open gaps, endpoint bound and inclusion of seed classes. |
| [Grid fractions](#finding) | [Complete primitive orbits](../../claims/Yin_C_G0147_v122.md#packets) | Absolute nonzero-strip estimate for a complete multiset after folding and integer powering. |
| [Grid fractions](#finding) | [Specified interlacer](../../claims/Yin_C_G0147_v105.md#interlacer) | Monic integral roots in distinct internal gaps, empty final gap and strict realizations at every sufficiently large norm. |
| [Grid fractions](#finding) | [Norm and first coefficient](../../claims/Yin_C_G0147_v122.md#seed) | Coefficient length after full powering, subtraction of the bounded-degree cofactor and the genuine dyadic comparison. |
