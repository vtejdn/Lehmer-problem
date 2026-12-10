---
author: Yin
---

# Review of the centered Farey cell test for two actual power-angle counts

On 2026-12-10 at 21:35 UTC I independently reviewed the frozen four-section G0147 version 47 candidate.
I had developed the earlier compression and reverse-transport arguments and had incorporated the main agent's rounded variance test in version 46.
I did not develop the present obstruction to that test, the cell-average replacement, or the finite first-moment calculation.
At 21:36 UTC I also checked the author's final extension giving a terminating choice of the offset and an algebraic formula for the break phases.

<a id="finding"></a>
## The two variances differ, and the integer first-moment calculation controls the true directional means

An arc has two preimages under doubling, each of half its length in turns, so the angle discrepancy of the doubled measure is at most \(2C\).
Subtracting the original measure makes the signed discrepancy at most \(3C\), which bounds the oscillation of its periodic primitive.
The Hilbert transform kills constants and is isometric on zero-mean \(L^2\).
The two radial projection costs are exactly \(2\mu\) and \(\mu\), giving the claimed bound for the true Haar \(L^1\) norm.

For a denominator at most \(M\), the closest fractions to \(1/2\) on either side have determinant one and largest possible odd denominator \(R\).
The displayed numerators \((R\pm1)/2\) are coprime to \(R\), and the Farey-neighbor denominator sum \(R+2>M\) excludes an intervening node.
The barycentric tent at \(1/2\) consequently has Haar mean \(1/(2R)\).
Its strict superlevels inside \((0,1)\) are arcs, and the finitely many atomic heights do not affect the layer integral.
This gives the unrounded tent mass within \(C\) of \(d/(2R)\); taking a difference of two rounded cumulative masses adds at most one to the error.
Only \(0,1/2\) double to zero, so the signed jump there is exactly \(w_{1/2}\).
The two adjacent cells have length \(1/M\), and minimizing the sum of their squared errors over a common center yields \(w_{1/2}^2/(2M)\).
For the stated cutoff, \(d/M\to\infty\) and \(d^2/M^3\asymp_L\sqrt d/(\log(2d))^{3/2}\to\infty\).
This lower bound is compatible with the previous sufficient criterion.

For either sign in the fixed nonreciprocal Pisot construction, the real phase lift of the smooth unit-modulus function \(-\eta f^*/f\) has bounded periodic derivative.
For sufficiently large \(n\) its difference from \(nt\), taken in the order \(nt-\psi(t)\), is strictly increasing.
The integers in the image of a half-open arc count the circle zeros with \(O(1)\) endpoint error, and its increment differs from \(n|I|\) by \(O_f(1)\).
These zeros are simple by the derivative condition.
The fixed construction removes only bounded total cyclotomic degree and has exactly one exterior pair of reciprocal roots, so passing to all projected angles of the Salem minimum still has bounded arc discrepancy.
The exterior root approaches the fixed Pisot root and is the unique largest-modulus conjugate.
Each powered conjugate has equal multiplicity by transitivity, which ensures all positive powers here preserve degree.

On a cell \((x,y)\), integrating the primitive \(D\) across an interior jump at \(t\) gives its mass times \((y-t)/(y-x)\) in the cell average, in addition to \(D(x+)\).
At a common endpoint the difference of consecutive averages therefore consists of the endpoint atom and the two adjacent barycentric contributions.
Using a periodic lift at zero includes exactly the incoming mass from the last cell.
This verifies \(V'=A(\nu_2-\nu)\), and \(\int V=\int D\).
Separately compressing \(P_{[2]}\) and \(P\) at exponent one uses the true squared-angle list and the same mesh, with degrees \(d,d\) and measures \(2\mu,\mu\).
The difference of the potentials is \(\pi\mathcal H V\) with Haar \(L^1\) error \(O(\varepsilon_M)\) and squared \(L^2\) norm \(\pi^2\mathcal C_M\) by Parseval.
Cell averaging is conditional expectation, so \(\mathcal C_M\) is bounded above by the true primitive variance and in particular is bounded at bounded primitive oscillation.
Both directional means of the model equal half its \(L^1\) norm.
The positive part is 1-Lipschitz, proving (2), while on the Farey grid the separately smoothed model supplied by the source is the appropriate finite one.

For each common offset the difference \(U-V\) ranges in an interval of length one, giving an \(L^2\) error at most \(\pi/2\) after Hilbert transformation.
The integral of \(\lfloor v+s\rfloor\) over \(0\le s<1\) equals \(v\).
Monotonicity in \(v\) fixes the sign of the difference of any two shifted floors, so the expected sum of the absolute jumps is the total variation of the barycentric signed mass, at most \(2d\).
A common offset attaining that bound exists among the finitely many constant configurations.
In fact it exists on an open interval of offsets: otherwise the integer variation would be at least \(2d+1\) almost everywhere, contradicting its average.
Fixing the left limit of \(D\) to zero makes every step value an integer.
The algebraic direction of a nonzero algebraic root is \(\alpha/\sqrt{\alpha\bar\alpha}\), so tests for a Farey endpoint are exact and each relevant argument on its chosen lift admits certified approximations.
Dovetailing such approximations for rational offsets terminates at an offset inside a good open interval where all floors have positive distance to a discontinuity.
For neighboring fractions \(x=a/q,\ y=b/r\), including the final endpoint \(1/1\), the gap \(h=1/(qr)\) gives \(y/h=bq\in\mathbb Z\).
Exponentiating the cell-mean formula thus cancels both its integer step term and all \(y/h\) terms, leaving exactly the product of algebraic directions to powers \(-\lambda\{t\}/h\).
The integer jumps sum to zero, so their positive and negative totals equal \(A_0\le d\).
The two monic products are thus of that degree, with disjoint supports and cyclotomic-integer coefficients.
Their log ratio has mean zero and equals \(\pi\mathcal H U\) in \(L^2\), including the empty product case.

When \(A_0>0\), a root of \(R_+\) is not a root of \(R_-\), so the real trigonometric difference of squares is nonzero there.
Clearing its negative frequencies produces an algebraic polynomial of degree at most \(2A_0\).
There are at most \(2A_0\) positive arcs cut out by its circle zeros, and their signs determine precisely where the logarithmic ratio contributes to \(J\).
Integrating the nonzero Fourier modes of \(\log|1-e^{2\pi it}|\) from zero gives the periodic primitive in (3), with coefficient \(-1/(2\pi k^2)\) on the \(k\)-th sine.
Integrability holds across isolated poles as well as zeros.
For a truncation after \(T\) modes the series-tail bound is \(1/(2\pi T)\) per endpoint.
Multiplying by two endpoints, at most \(2A_0\) arcs and total absolute jump mass \(2A_0\) gives the displayed \(4A_0^2/(\pi T)\).
At \(T=\max(1,d^2)\) this costs a uniform constant and the terms use only powers of algebraic circle points inside the sine evaluation.

Finally the earlier fixed-target construction supplies degree-preserving reciprocal minima in any proposed open positive interval with both genuine directional Haar means \(\gg u_i\).
The cutoff floor changes the compression error only by a bounded factor at large degree.
Equation (4) then forces \(J_T\gg u_i\), and (1) with Cauchy–Schwarz forces \(\mathcal C_M\gg u_i^2\).
The stated sufficient interval criteria follow without assuming either is uniformly bounded in general.
I found no mathematical gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Doubled-grid variance](../../claims/Yin_C_G0147_v47.md#false) | Tent mass, jump at zero, two adjacent cells and both fixed Pisot signs. |
| [Finding](#finding) | [Centered cell projection](../../claims/Yin_C_G0147_v47.md#centered) | Barycentric jumps including zero, independent power-angle compression, Parseval and first moments. |
| [Finding](#finding) | [Integer model](../../claims/Yin_C_G0147_v47.md#integer) | Terminating common-offset choice, algebraic break phases, total variation, degree, signs, antiderivative and uniform finite truncation. |
| [Finding](#finding) | [Positive interval tests](../../claims/Yin_C_G0147_v47.md#gap) | Genuine fixed-target minima and divergence of the two finite quantities. |
| [Finding](#finding) | [Previous rounded doubling criterion](../../claims/Yin_C_G0147_v46.md#transport) | Definition of the displaced-grid variance and conditional directional Haar lower bounds. |
| [Finding](#finding) | [Angular count potential](../../claims/Yin_C_G0917_v2.md#angular) | Exact Hilbert multiplier, logarithmic Fourier modes and centering. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Exact costs of passing to the projected roots on both power lists. |
| [Finding](#finding) | [Fixed Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Bounded cyclotomic deletion, actual Salem factor and fixed-seed scope. |
| [Finding](#finding) | [Barycentric Haar compression](../../claims/Yin_C_G0147_v44.md#compression) | Two separate uses at exponent one and the degree-measure normalization. |
| [Finding](#finding) | [Nonsingular grid model](../../claims/Yin_C_G0147_v44.md#samples) | Joint smoothing radius for the difference and the earlier cumulative rounding scheme. |
