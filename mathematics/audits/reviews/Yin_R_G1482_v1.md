---
author: Yin
---

# Independent review of the volume obstruction for integral meromorphic functions

<a id="finding"></a>
## Whole proof and range of the obstruction

At 2026-12-12T15:29 UTC I found **no mathematical gap** in the [full working candidate](../../claims/Yin_C_G0147_v205.md#volume), SHA-256 `B9A478449DE8BAE3990AEA28BFDFC6D447A2EA4DB764777A95A2F281EE0211A0`.
Both estimates in (1), convex sharpness for \(H\ge1\) and both applications hold at the stated scope.
Two source attributions for locally proved steps are missing from the candidate and are identified below.

I was the separate Codex reviewer for Yin and took no part in developing the argument.
I received the fixed candidate, review instructions and intended scope without proposer discussion, defenses or prior findings on this candidate.
I checked the proof and the required premises directly before comparing [R1473](Yin_R_G1473_v1.md#finding) on the height convention and [R1477](Yin_R_G1477_v1.md#finding) on the transform.
I checked the extensions to real combinations here.

### Integral directions and the weighted determinant

The Taylor columns span dimension \(r\), since a nonzero annihilator would give a zero germ and hence a meromorphic identity on the disk.
The columns are real, so real and complex rank agree.
For the selected integer matrix \(A\), the transformed column at \(j_i\) is \(e_i\) and every earlier one belongs to the span of \(e_1,\ldots,e_{i-1}\).
The transformation by \(A^{-1}\) divides the Gram determinant by \(|\det A|^2\ge1\).
This needs neither consecutive degrees nor a primitive lattice basis.
The volume stays in the original parameter coordinates.

There are finitely many poles on each closed subdisk.
At each pole the coefficient of maximal order is a nonzero real-linear functional with complex values on the parameters.
Its kernel is null, so the sum with maximal orders equals the pole sum almost everywhere, simultaneously along the countable sequence.
It bounds the pole sum even for the complex coefficients used in the projections.

A continuous combination vanishing in the weighted circle norm vanishes on the circle and hence identically.
Reverse orthogonalization is therefore nonsingular and preserves the determinant by unit triangular operations.
The projection coefficients at a fixed radius give constant linear combinations of germs, and all subtracted terms vanish to higher order.
Dividing the residual by \(z^{j_i}\) and clearing its actual interior poles as in the candidate gives a holomorphic function near the closed disk with value one at zero.
Its mean logarithm is nonnegative, and the clearing factors cost at most \(N\).
The arithmetic and geometric mean inequality on the probability circle therefore bounds the logarithm of the weighted norm below by \(j_i\log\rho-N-\int v\,d\nu\).
The product of residual norms gives (2), including when a residual has circle zeros.

In the two determinant expansions each relative permutation occurs \(r!\) times with its own sign and the corresponding product of Gram entries.
The average is taken against \(\nu^r\) with the weight **inside** the integrand, so taking a maximum and a square root restores \(+\sum_j v(z_j)\) in the exponent.
For the complex evaluation matrix \(D\), choosing \(e^{i\theta_j}D_{j,\cdot}/2\) in every row is the unique contribution to frequency \((1,\ldots,1)\).
Its determinant coefficient has modulus \(2^{-r}|\det D|\), bounded by the supremum of the real determinant in modulus.
This proves (3) and makes every row of \(M\) nonzero.

### Volume and sharpness

For bounded \(K\) of positive volume, uniform boundedness on the chosen circle gives continuity of \(t\) by dominated convergence, including at zeros.
Averaging the hypothesis gives \(N+\int t\,d\nu\le H\).
For \(q(y)=\prod_jp_j(y_j)\) the change of variables gives
\[
 |K|\,|\det M|\,\mathbb E q(MX)=\int_{MK}q(y)\,dy\le1 .
\]
Concavity of the logarithm yields (4) without coordinate independence.
Both choices have finite log expectations on this bounded image.
Whenever the summands in (4) are bounded by \(v(z_j)+c\), (3) gives
\[
 |K|^{1/r}\le 2(r!)^{-1/(2r)}\rho^{-J/r}
           \exp\left(c+N+\int v\,d\nu\right).
\]
The two tails of the first unnormalized density contribute \(2/\epsilon\) and its center contributes two.
The real projections are bounded in modulus by the complex evaluations, so \(c=\log(2+2/\epsilon)\) suffices for \(v=(1+\epsilon)t\).
Here \(N+\int v\,d\nu\le H+\epsilon H\le H+1\), also for \(H=0\).
For fixed rank and list, \(\rho^{-J/r}\to1\) regardless of the size of \(J\).
No limit of the chosen matrices is required.
Integrating \(\log u\) from 1 to \(r\) gives the factorial bound, and increasing intersections with balls exhaust arbitrary measurable \(K\).
Null sets satisfy (1) directly.

For the symmetric convex body, projection followed by scaling gives an even log-concave density \(f\) for each row, with \(0<b=f(0)<\infty\).
In rank one this is the uniform interval law.
If \(1/b\) is interior to the support, monotonicity on the positive half-line gives \(f(1/b)/b\le\int_0^{1/b} f(y)\,dy\le1/2\).
The secant slope of \(\log f\) from zero to any more distant positive interior point is then at most \(-b\log 2\).
If the support ends by \(1/b\), the tail vanishes almost everywhere.
Integrating \(2yf(y)\) using \(b\) up to \(1/b\) and \(b\,2^{-by}\) beyond gives \(\mathbb E|Y|\ll b^{-1}\).
Since \(f\le b\), integrating \(\Pr(b|Y|<e^{-u})\le2e^{-u}\) for \(u\ge0\) gives \(\mathbb E(-\log(b|Y|))_+\le2\).
Consequently \(b^{-1}\le e^2\exp(\mathbb E\log^+|Y|)\le e^2s_j\).
The Laplace comparison costs \(\log(2s_j)+\mathbb E|Y|/s_j\), giving absolute \(c\) with \(v=t\) and the sharper bound.
For the monomials, circle orthogonality gives \(\sum_i x_i^2\rho^{2(i-1)}\le\|x\|_2^2\) for the mean square.
Concavity then gives the claimed characteristic on the cube, whose volume to power \(1/r\) is \(2\sqrt{e^{2H}-1}/\sqrt r\asymp e^H/\sqrt r\) for \(H\ge1\).

### Numerators, moments and the lattice criterion

Only the integral defining height in v199 is used.
The integral makes sense for real \(Q_x\), including zero, since its integrand is bounded above and bounded below by the integrable \(\log|P|\) almost everywhere.
Division by \(P\) preserves independence, and \(P(0)=1\) gives integral Taylor coefficients recursively for each direction.
Choose radii avoiding all root moduli of \(P\).
The mean of \(\log|P(\rho z)|\) is the sum of \(\log(\rho/|a|)\) over the roots \(|a|<\rho\) with multiplicity and dominates the pole sum after any cancellations.
Adding the proximity term therefore bounds \(T_\rho\) by the radial log maximum averaged over the circle.
Averaging \(\log|P+yQ_x|\) over the phase \(y\) gives this same log maximum, including the integrable singularity when the two moduli coincide and are positive.
For each nonzero polynomial \(P+yQ_x\), each linear factor with root \(a\) contributes \(\log\max(\rho,|a|)\), increasing weakly up to the boundary.
At most one phase gives the zero polynomial.
Subtracting the log modulus from a common upper bound permits Tonelli's theorem even at common zeros.
This proves the height comparison without applying v199's integer-pair theorem to real coefficients.

For v201 the analytic estimate stops before rationality or any arithmetic gap.
The common sum \(G\) gives \(|\alpha_j|\le e^G\), so geometric expansion inside radius \(e^{-G}\) recovers the moments absolutely.
For every \(0<R<1\) choose \(s>1\) with \(Rs<1\).
Only finitely many moduli exceed \(s\), and the other terms are dominated on the closed subdisk by \(|w_j|/(1-Rs)\).
The disk integral is holomorphic there.
Each surviving exterior weight gives residue \(-w_j/\alpha_j\) at its own reciprocal, so cancellations remove poles and the sum of the surviving \(\log(\rho|\alpha_j|)\) for \(\rho|\alpha_j|>1\) is at most \(G\).
The common countable set of forbidden moduli allows a single sequence for all combinations.

At each admissible radius \(\rho\), the same cutoff bounds the moduli of all but finitely many scaled nodes by \(\rho s<1\).
Among the exceptions, those inside the circle and the reciprocals of those outside it still lie in a strictly smaller disk, which may depend on \(\rho\).
For \(u=\rho\alpha_j z\) on the circle, \(1-(1-u^{-1})^{-1}=(1-u)^{-1}\) and \(u^{-1}=(\rho\alpha_j)^{-1}\bar z\).
The constant has modulus at most \(B\), and each of the two transform measures has variation at most \(B\).
Their real and imaginary parts yield at most eight positive pieces of mass at most \(B\) each.
For a nonzero piece of mass \(b\), positivity of the real part of its kernel on the closed disk puts the principal square root of the transform in the sector of angle at most \(\pi/4\) from the positive axis.
Taking its real-part mean gives the half-power bound \(\sqrt{2b}\), unchanged under reflection.
The integral of \(|F_x(\rho z)|^{1/2}\) is therefore at most \(\sqrt B+8\sqrt{2B}\) by subadditivity.
Concavity of the logarithm then gives the stated \(H\) with \(C=1+8\sqrt2\), since \(\log^+ u\le2\log(1+\sqrt u)\) for \(u\ge0\).
No nonempty surviving list or integrality of a real combination is needed.
Torsion mass counts within the disk variation.

For \(|K|>2^r\) in the symmetric convex case, the sharper estimate forces \(H\ge\tfrac12\log r-O(1)\).
Since \((1+C\sqrt B)^2\le(1+C^2)(1+B)\), this gives \(1+B\gg e^{-G}\sqrt r\) in the moment setting.
The multiplicity of translates of \(K/2\) by \(\mathbb Z^r\) integrates over a unit cube to \(|K|/2^r>1\).
Two distinct representatives therefore give a nonzero lattice difference in \(K/2-K/2=K\).
This use of the threshold requires symmetry and convexity, and the rank counts independent germs.
Independence of measures alone would be insufficient.
The obstruction concerns containment of the whole body in the specified sublevel set.
It leaves open individual short vectors, bounded rank and tests confined to lattice points, and gives no conclusion on the unrestricted Lehmer gap.

### Source completeness

I checked Hayman's [centered formula (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) in Part I, §1.2, pp. 1–4, including the signs and the treatment of boundary zeros.
The center is nonzero after normalization, and the boundary logarithmic singularities are integrable.
I also checked [Klartag's second Minerva lecture, 4 November 2022, p. 1, Corollary 1](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/minerva_lecture2.pdf#page=1).
Section volumes divided by \(|K|\) give the probability density before scaling.
The stated multiplicative Brunn–Minkowski inequality applies to the translated parallel sections for each convex weight, extending the displayed midpoint calculation.
I accept these inputs at statement and applicability depth, without a new full audit of their underlying proofs.

The determinant integral after (2) should credit Andréief's integration formula.
I checked [Forrester, arXiv:1806.10411v1, p. 2, (1.7)](https://arxiv.org/pdf/1806.10411v1#page=2) with the two lists \(e^{-v}F_i(\rho z)\) and their conjugates, parametrizing the probability circle by \(z=e^{2\pi i u}\) on the unit interval.
The final volume argument should credit Blichfeldt's theorem and Minkowski's convex body theorem.
I checked [Fukshansky, Geometric Number Theory, §1.3, Theorems 1.3.1–1.3.2](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf#page=14) for the compact half-body and the symmetric body in the unit lattice, where the candidate uses strict inequalities.
These references identify results proved locally.
The omissions leave no mathematical premise unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0147_v205.md#volume) | Full statement (1), arbitrary independent integral germs, almost-everywhere radial hypothesis, absolute constants, parameter lattice and height threshold. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0147_v205.md#evaluation) | Generic and maximal pole counts, Taylor minor, orthogonalization, weighted Jensen estimate (2), determinant integral and real phases in (3). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0147_v205.md#density) | Averaging, change of variables (4), power tails, cancellation, radial limit and measurable exhaustion. |
| [Finding](#finding) | [Convex body](../../claims/Yin_C_G0147_v205.md#convex) | Projection, both tails, first moment, Laplace densities, second bound and sharpness for \(H\ge1\). |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0147_v205.md#application) | Both statements and proofs, radial comparison, variation and pole estimates, torsion, volume criterion and limits. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered log mean with multiplicities and circle zeros for normalized residuals, factors and polynomial means. |
| [Finding](#finding) | [Projection](../literature/Kla22/readme.md#edition) | Corollary 1 for a uniform convex body projected onto a line, with normalization and nonzero row scaling. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Probability-circle log maximum in (1) only, extended here to real and zero numerators. |
| [Finding](#finding) | [Moment data](../../claims/Yin_C_G0147_v201.md#moments) | Integral directions, complex disk measure, distinct exterior nodes, total variation and finite positive-log sum. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v201.md#transform) | From (4) through the radial pole and proximity bounds, including real combinations with vanishing weights. |
