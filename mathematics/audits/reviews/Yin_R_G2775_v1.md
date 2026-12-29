---
author: Yin
---

# Independent review of the largest atom of a shifted sum

<a id="finding"></a>
## The two experiments and the uniform exceptional set

At 2026-12-29T22:42 UTC I found the full mathematical statement and argument of [C987 v11](../../claims/Yin_C_G0987_v11.md#statement) valid at their stated scope.
I checked the 8,276 bytes with SHA-256 `49616BDD6BFA24B2576C6873A63C6BE219B6BED67393A579B3A98AA4AC0464D0`.
I worked as an isolated Codex reviewer for Sheng Yin outside development and repair of the proof.
I formed and reported my initial findings from this text before consulting the inputs, their assessments and the earlier reviews.
I received no development discussion or author defense.
This finding concerns an intermediate Claim and gives no Task completion judgment.

### Maximizing before averaging

In the power basis each character integral detects equality to a specified element of \(O\).
The target contributes just a factor of modulus one, so the integral of the absolute product bounds all target probabilities at once.
The conditional support is finite for every word, and the empty word gives a maximum of one.
Repeated labels still give separate factors because the draws are independent by occurrence.
Changing the sign conjugates a factor and preserves its modulus.

In the first experiment the squared modulus is the transform for \(u-u'\).
In the second, the length is known from \(Y\) and the fresh inverse list given \(W,B\) has product law depending on these data only through the length.
Thus the sum given \(W,B\) has law \(q_Y\).
The target can be chosen after observing \(W,B\), since the integral bound holds before averaging over the forward choices.
The expectation of the product of moduli then factors over occurrences.
For each factor its mean square uses one common forward choice and two independent inverse choices, giving the transform for \(\alpha^D(\alpha^{-E}-\alpha^{-F})\).
Cauchy–Schwarz bounds the mean modulus by the square root of that transform, proving (2).
The unit property allows all negative powers and infinite order makes the inverse difference zero exactly when \(E=F\).
Both difference laws therefore assign mass \(\rho\) to zero and have nonnegative transforms.

### Inputs to the comparison

The margin \(\kappa=1/4\) in v9 suffices throughout.
In its modified law half the mass is at zero and the remaining half is shared among nonzero values.
The two-equation comparison of v5 applies at the endpoint because the antipodal coupling separates values even for half-open intervals of length \(1/2\).
Subtracting the two argument rows leaves the transpose of multiplication by a nonzero difference, nonsingular over \(\mathbb Q\).
The integral map is consequently surjective on the product torus and preserves Haar probability.
The weight \(2^K\) changes the numerator to intensity \(2\mu\), giving at most \(Z(\mu)^2\) before division by \(Z(\mu)\).
This argument imposes no representation condition on the support.

The squared chord at frequency \(s-t\) costs at most \(L^2\) times the squared chord at frequency one.
Conditioning off zero costs at most two, giving the first estimate in (3).
For the exponential integral in v9 one may use a single nonzero multiplier for all labels by Jensen's inequality.
The transpose of its multiplication matrix preserves Haar probability by the same surjectivity argument.
In v7 (10) the constant kernel coefficient yields \(e^{a/L}\) and the remaining cosine weights sum to \(1-1/L\).
Adding weight \(1/L\) at exponent zero and using the Haar law of each positive multiple gives the remaining bound \(Z(\mu)\).
This use is independent of the doubling hypothesis in v7.

The first count of v9 (7) follows by increasing the individual fields, with each cosine at most one.
In the second count, summing over signs cancels \(S\) on admissible lists.
Including all other lists and dropping the divisor \(Z(\mu)\ge1\) gives the exponential series at intensity \(\mu/2\).
The endpoint chords in the two counts give coefficient \(\omega^2+(1-\omega)(1+\omega)=1\) on \(\mu\sum_j z_j\) after Hölder.
The exponent on the word is \(gN-(1-\omega)t(K-N)\), as required in (4).
Thus (4) uses v9 (8) for every integer \(L\ge2\) and every \(t>0\), independently of the choice of \(\tau\) in v9 (6).

### The square root and the exceptional probability

For \(0\le y<1\), applying \(\log u\le u-1\) to \(u=(1-y)/\psi_j\) gives the upper bound
\[
   -\frac{y^2}{2(1-\rho)\psi_j}+\frac{\rho y}{(1-\rho)\psi_j}
       \le -y^2/2+4\rho y .
\]
Here \(1/4\le(1-\rho)\psi_j\le1\).
Also \(1-\phi_j=y(2-y)\le2y\), so the added phase cost is at most \(\tau A y\).
Since \(4\rho\le\tau A\), completing the square gives an upper bound \(2\tau^2 A^2\le\tau\Delta/4\).
The passage to \(\psi_j^{1-\tau}\) enlarges the bound and at \(y=1\) the left side of (5) vanishes.
All constants can be fixed in the indicated order, since \(\Delta>0\) allows first making \(\epsilon\le\Delta/16\) with finite \(L,t\).

The factor \(e^{B_0K}/S^{\tau(1-\omega)}\) is measurable given the word, so (2) applies with this weight even in the inverse experiment.
The equality \(B_0+\tau\Delta/4=(1-\tau)b+\tau g\) gives exactly the weighted product of the integrands in (3) and (4).
The functions are nonnegative and all fixed exponential moments of \(K\) are finite by the unrestricted word series.
For two valid signings the agreement and disagreement positions give two separate returns by addition and subtraction in the torsion-free group.
Their interleavings supply the binomial factor that converts \(1/K!\) to the product of the two reciprocal factorials.
Thus the two-signing weight totals \(Z(\mu)^2\) and \(\mathbb E S=Z(\mu)\).
Since \(\beta\tau(1-\omega)=1-\beta\), the second Hölder step yields \(\mathbb E[(e^{B_0K}R)^\beta]\le Z(\mu)e^{\beta\tau\epsilon a}\).

On the event in (1), \(B_0-b-\delta=\tau\Delta/2\) and \(K\ge a/2\).
The probability is therefore at most \(Z(\mu)e^{-3\beta\tau\Delta a/16}\).
The fixed-polynomial supremum in C933 v136 gives \(\log Z(\mu)\le n p_P(\mu)=o(a)\) along every allowed sequence.
This leaves the stated \(c=\beta\tau\Delta/8\) eventually with no dependence on the chosen finite law, its support or the target.

For even \(k\sim a\), the index \(b=1\) of v5 gives a coefficient \(C_1(k)\) independent of any multiplier because \(f^0=1\).
One may therefore use the fair auxiliary law on \(\{0,1\}\) with \(H_*=0\) and \(B_*=1\) in v5 (1).
The ratio \(k/a\) stays in a compact subinterval of \((0,\infty)\) and \(\mathcal I_+(k/a)\to0\).
Thus \(C_1(k)/Z(\mu)=\exp(o(a))\), positive also by paired returns, and \(k\ge a/2\) eventually.
Dividing (1) by this mass gives the claimed conditional bound.
For \(q\) uniform choices, \(\rho=1/q\) and the counted masks each have fresh inverse probability \(q^{-K}\).
Their union lies inside the zero event since the latter drops the window constraint.
The result controls this count and all target atoms for sufficiently large \(q\).
It gives no such conclusion for three uniform choices, whose collision probability is \(1/3>\rho_*\).

### Evidence and limits

I found the source evidence adequate for these uses.
I matched the mathematical bodies before assessment of C987 v1, v5, v7, v9 and C933 v35, v136 to the digests and applicable independent findings selected by their proved decisions, using the final LF variant for v5.
I relied on the accepted pressure theorem and the scalar coefficient estimate within the scopes checked below, without repeating the audits of their underlying results.
I used the recorded source inspections for the measure convention, finite kernel and nonnegative product integrals without reopening the original sources or auditing their proofs.
No kernel approximation rate enters the argument.
I excluded strategy and Task history, attribution of development, other results of the cited Claims and deductions about the posterior law of the actual mask.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0987_v11.md#origin) | Comparison to collision entropy, the role of a large fixed alphabet and adaptive choice of the target, excluding development and Task history. |
| [Finding](#finding) | [Maximum atoms](../../claims/Yin_C_G0987_v11.md#statement) | Every indicated shrinking sequence, both experiments, every eligible finite law chosen in advance, absolute constants, (1), uniform masks, counts and all even \(k\sim a\). |
| [Finding](#finding) | [Common integral](../../claims/Yin_C_G0987_v11.md#inverse) | Conditional laws, signs, arbitrary targets, repeated occurrences, forward averaging in (2) and the window restriction in the count. |
| [Finding](#finding) | [Square root](../../claims/Yin_C_G0987_v11.md#comparison) | Both inputs (3)–(4), order of parameter choices, quadratic estimate, endpoints and uniformity of (5). |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0987_v11.md#tail) | Both Hölder steps, normalization, exponent, even conditioning and the limitation for three shifts. |
| [Finding](#finding) | [Collision bound](../../claims/Yin_C_G0987_v9.md#statement) | Record regime, return probabilities, collision comparison, two experiments, fixed margin and the three-shift example. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0987_v9.md#differences) | Mass at zero, symmetry, nonnegative transforms and shared forward displacement. |
| [Finding](#finding) | [Phase estimates](../../claims/Yin_C_G0987_v9.md#phase) | Modified law, Haar maps, (4) and both parts of (5) at \(\kappa=1/4\). |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G0987_v9.md#fields) | Two counts (7), the signing divisor and (8) for every integer \(L\ge2\) and real \(t>0\). |
| [Finding](#finding) | [Moment comparison](../../claims/Yin_C_G0987_v9.md#moment) | The two Hölder operations in (9)–(10) with the altered exponent and the random maximum in v11. |
| [Finding](#finding) | [Return law](../../claims/Yin_C_G0987_v1.md#statement) | Equation (1), signed lists with repeated labels, empty word, two colors and absolute convergence. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, critical pressure and ellipsoid in the coefficient bound. |
| [Finding](#finding) | [Signing identity](../../claims/Yin_C_G0987_v1.md#weights) | Interleaving and the equal-intensity two-signing normalization in (7). |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0987_v1.md#counts) | Separate nonnegative field increments in the integral. |
| [Finding](#finding) | [Even lengths](../../claims/Yin_C_G0987_v5.md#statement) | Representation condition and first line of (2) with index one, \(k\) even and \(k/a\to1\). |
| [Finding](#finding) | [Two equations](../../claims/Yin_C_G0987_v5.md#basis) | Full label set and index two in (3) at the endpoint of the atom bound, independent of (1). |
| [Finding](#finding) | [Coefficient argument](../../claims/Yin_C_G0987_v5.md#even) | Even scalar power, admissible interval lengths and normalization of the lower estimate. |
| [Finding](#finding) | [Kernel setting](../../claims/Yin_C_G0987_v7.md#statement) | Integral columns and Haar normalization in (1). |
| [Finding](#finding) | [Kernel estimate](../../claims/Yin_C_G0987_v7.md#differences) | Equation (10) for every integer \(L\ge2\) without small doubling. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), monic irreducibility and the unit condition below \(\log 2\). |
| [Finding](#finding) | [Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1) and the fixed-input supremum over all positive lengths. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Successive length limits at each late fixed input. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithmic measure of a monic polynomial without degree division. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Finite one-dimensional kernel in the proof of Proposition 9 divided by \(L\). |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for nonnegative functions on the word and torus probability spaces. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of v1 on records, fields and equal-intensity signings. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Independent coverage of v5 on the two-equation bound and the scalar coefficient. |
| [Finding](#finding) | [R2769](Yin_R_G2769_v1.md#finding) | Independent coverage of the finite kernel inequality of v7. |
| [Finding](#finding) | [R2771](Yin_R_G2771_v1.md#finding) | Independent coverage of the two differences, phase and field estimates, and signing comparison in v9. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict record assumptions in C933 v35. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of the pressure normalization and limits in C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of all monic inputs and every length in C933 v136. |
