---
author: Yin
---

# Review of folded modulus levels with prescribed zero and pole regions

At 2026-12-10T18:19 UTC the reviewer independently examined the four sections prepared for G0910 physical version 12 and the sources listed below.
At 2026-12-10T18:22 UTC the reviewer checked the clarified nonzero-polynomial and disk-interior hypotheses in the final examples.
The reviewer had inspected other results on powers and traces, took no part in developing the disk or cone arguments, and received the candidate without its authors' development discussion.

<a id="finding"></a>
## Mass in the disks, the two cone estimates and the separating examples

The disk bound applies to one rational function at a time on the distinct conjugates of each number and is uniform as the function, its scalar and its multiplicities vary between numbers.
The empirical measures live on \(\mathbb C^\times\) before folding, so Bilu's theorem there applies to the continuous map \(z\mapsto z+z^{-1}\) by testing with bounded continuous functions after folding.
Nontorsion in dimension one ensures strictness.
Restricting the empirical measure to the matches preserves its original mass normalization even if two conjugates fold to one trace value.
Domination by the full folded probabilities gives tightness of the restricted pushforwards, and their subsequential limits have the limiting matching proportion as total mass and are dominated by the nonatomic arcsine law.

The rational function is nonconstant, hence it has a finite zero or pole and the normalization by the sum of absolute finite orders is positive.
Compactness gives limits of both sign measures with combined mass one.
The positive and negative supports are disjoint compact unions of disks, so this mass survives in total variation.
Reflection and averaging preserve that variation, since each conjugate disk has the same designation.
In particular a disk meeting the real axis also meets its reflection and must equal it by disjointness, including at a tangent point.
No separation from the real axis is required of such a disk.
The exterior derivative of the potential on the real line is the Cauchy transform of the reflected average, since complex conjugation turns \(1/(x-u)\) into \(1/(x-\bar u)\).
An interval of vanishing derivative would force this transform to vanish on the connected complement of the disks by the identity theorem.
A circle of sufficiently slightly larger radius about the center of each disk surrounds only that disk and stays in the complement.
Integration around it recovers \(2\pi i\) times the signed disk mass by the Cauchy formula and finite variation.
At least one such mass is nonzero, ruling out a constant potential on every open real component of the complement.

On compact subsets of the complement the logarithmic kernels converge after integration uniformly in their evaluation point, by uniform continuity and a finite net.
The scalar of each rational function contributes only an additive real constant to its normalized logarithmic modulus.
If any matching mass survived outside the disks, a ball whose closure stays there would contain actual matches eventually.
Its bounded potentials then bound the constants, so a subsequence determines a single real level on the complement.
All the limiting exterior mass must lie on this level.
Its real intersection on each complementary interval is discrete by real analyticity and nonconstancy, and the union has arcsine mass zero.
This proves the claimed mass cap including the real endpoints of the closed disks.
A fixed excess over it yields a positive height bound by contradiction on nontorsion points, and \(h(\alpha^k)=k\,m(\alpha)/\deg\alpha\) gives the stated power interpretation with the primitive leading coefficient included.

For the two cones the derivative in \(x\in(-2,2)\) of the distance to a left center is at least \(1/\sqrt{1+B^2}\).
The derivative for a right center is at most the negative of that value, with comparison to endpoints by continuity, also when a center is a cone vertex.
Writing \(z=e^{v+i\theta}\) with \(|v|\le\tau\), the two changes from unit radius sum in magnitude to at most \(2\sinh\tau\).
Thus a separation greater than \(4\sqrt{1+B^2}\sinh\tau\) between the two reference traces strictly orders every numerator distance and oppositely orders every denominator distance.
At least one factor occurs, so the two modulus values would differ for every common scalar, regardless of the phases.
Consequently the surviving reference values occupy an interval of width at most \(2\kappa s^2\) for \(\kappa=\sqrt{1+B^2}\), \(s=H^{1/4}\le1\) and \(\tau=s^2/4\).

The archimedean parts of the two height sums for \(\beta,\beta^{-1}\) bound the discarded fraction by \(2h(\beta)/\tau\le8s^2\).
For the actual interval width \(0\le w\le4\), its greatest possible arcsine mass is attained at an endpoint and is \(2\arcsin(\sqrt w/2)/\pi\le\sqrt w/2\).
The at most two inverse arcs have at most four ends, costing at most \(4\arcsin(s/2)/\pi\le s\) in normalized length under Euclidean enlargement.
The tent on that union has Lipschitz constant \(1/s\), disk support radius \(1+s\), and value at least \(1/2\) at each surviving match because \(e^\tau-1\le2\tau\le s/2\).
For the simple primitive integer minimum of degree \(D\ge55\), the logarithmic radicand in Pritsker's bound is exactly \(H=\max(h(\beta),\log D/D)\).
The remaining error in the test mean is at most \((3+2s)\sqrt H/s\le5s\).
Adding \(8s^2+2(\sqrt w/2+s+5s)\) gives \((20+\sqrt{2\kappa})s\), including the zero-width case.
The probability bound deals with \(H>1\).
Monotonicity of \(\log D/D\) on \(D\ge55\) removes that term above the chosen threshold, Voutier gives the declared smaller-degree bound on the absolute height, and rational nontorsion inputs have height at least \(\log2\).

For a nonzero \(J\in\mathbb Q[X]\), taking \(\deg A>\deg J\) and \(\gcd(A,J)=1\) gives a reduced nonconstant quotient of value one at every root of \(J\).
Simple rational roots in a real interval or rational quadratic conjugate pairs in disks with nonempty interiors can avoid any finite forbidden root set.
Sign preservation in disjoint real intervals or continuity in disjoint complex neighborhoods keeps every perturbed zero in a mixed region for large \(L\).
For opposite designations on reflected disks the stated single Möbius function has equal numerator and denominator distances at every real point.
All conjugates of the displayed Salem family fold to real values, its degrees tend to infinity and its positive Mahler measures remain bounded.
The resulting absolute heights tend to zero, verifying both separating examples at their stated scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Designated disks](../../claims/Yin_C_G0910_v12.md#disks) | Moving rational functions, possible real-axis intersections, orbit proportions and power heights. |
| [Finding](#finding) | [Signed potentials](../../claims/Yin_C_G0910_v12.md#potential) | Symmetrization, nonzero disk masses, connected complement, compact convergence and domination of the restricted orbit. |
| [Finding](#finding) | [Unbounded cones](../../claims/Yin_C_G0910_v12.md#cones) | Distance ordering, radial losses, arcsine width, tent estimate and effective height for every degree. |
| [Finding](#finding) | [Boundary examples](../../claims/Yin_C_G0910_v12.md#boundaries) | Mixed regions for nonzero polynomial constraints and failure of opposite reflected designations on actual small-height Salem orbits. |
| [Finding](#finding) | [Ordered support comparison](../../claims/Yin_C_G0910_v11.md#density) | Restriction before folding and domination by the full orbit measures. |
| [Finding](#finding) | [Bilu input](../literature/Bil97/Yin_U001.md#bil97-u001) | Strictness in dimension one and weak convergence of normalized complete conjugate orbits on the torus. |
| [Finding](#finding) | [Pritsker input](../literature/Pri11/Yin_U001.md#pri11-u001) | Global Euclidean Lipschitz norm, support radius, degree threshold and Mahler normalization. |
| [Finding](#finding) | [Voutier input](../literature/Vou96/Yin_U001.md#vou96-u001) | Effective degree-bounded lower bound after division by the actual degree. |
| [Finding](#finding) | [Plastic-limit Salem family](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Bounded positive logarithmic measures, distinct factors of unbounded degree and real folded conjugates. |
