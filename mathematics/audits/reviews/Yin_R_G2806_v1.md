---
author: Yin
---

# Weighted second moments under a bound on logarithmic loss

<a id="finding"></a>
## Independent assessment

At 2026-12-30T01:25 UTC I found no mathematical gap in [C933 v226](../../claims/Yin_C_G0933_v226.md#statement), including (1) through (11) and the consequences for the first power.
The reviewed file had SHA-256 `6898F3FDAE81A3B721779393751F9C61564F6D7C9D0A16F2B2D004B8CBBA11A4`.
I worked as an isolated review agent for Yin without participating in proof development.
I formed initial findings from the fixed text before consulting the cited inputs, their decisions or earlier reviews.
I then checked the mathematical interfaces and the applicable source evidence.

### The finite bounds

I checked (1) and (2) for every monic irreducible integer \(P\) of positive logarithmic measure, integers \(D\ge d\) and \(n\ge1\), and \(0<t\le1\).
The constant numerator is allowed even at \(n=D=d=1\).
For \(C\ge1\) the proposed loss is dominated by \(2nf^-\) and tends to zero almost everywhere as \(C\to\infty\), while the integrand is bounded by \(C\).
Every admissible logarithm is integrable off a null set, including against \(p_R\) by its cap.
Ordinary Jensen gives the stated positive lower bound on the infimum.
For Jensen against \(p_R\), the numerator has order zero at \(P\) and span at most its degree, so the mixed estimate costs at most \(naA_R\).
The cap costs \(2n(R+1)t\) in the logarithmic integral and a factor \(R+1\) in the moment, giving (2) also when the moment is infinite.

The discriminant estimate leaves the nonpositive term \(-(a-1)\mu\) after subtraction.
Together with the constant competitor near zero, it forces each positive maximum into the interior.
The inequality \(\log u\le u/2\) for \(u>0\) gives (5) with an absolute constant, hence the logarithmic error in the lower bound.
Dividing \(F_R(a)\) by \(R+1\) gives the strict comparison with \(J(a)\), including zero rate at equality.
Since \(t'\ge t/2\), (5) at \(t'\) gives (7), with the zero case following from monotonicity.

When \(J(a)\le t'\), the infimum with \(b\le0\) allows the positive slack in (8).
At a positive maximum the two slopes bracket \(t'\), and their convex combination preserves the symmetric probability representation with coefficient \(ad=D\).
The bound by \(\delta_x-\delta_y\) forces the same combination of mean errors to tend to \(t'\).
The change in the left slope term is bounded by \(|F_R-F_{R-\eta}|\), so the affine functional tends to \(F_R-(R+1)t'\).
This only requires a choice of \(\eta\) for each fixed input.
Smoothing then gives a uniform density bound independent of that choice.
The increase \(D/(2M)=t/(8N)\) in the mean fits inside the remaining budget and pointwise increase can only lower \(b\).

On the small disk the variation cost is \(O(D/M)\), including the exterior reversal cost \(O(d/M^2)\).
At a boundary root the maximum principle bounds the polynomial quotient from the edge of the small disk, where the distance to the root is at least \(1/(10M^2)\).
At \(m>0\) the quantile error is bounded by the kernel variation plus \(mD\|q\|_\infty/(mDM)\), hence by \(O(\log(2M))\).
Conjugate pairing and reversal preserve the required real coefficients and give the evaluation term \(mL_\alpha\).
The constant polynomial handles \(m=0\).
The product of the radii in (11) of v213 without the factor three is \(|\operatorname{disc}P|\) since \(\sum_\alpha(L_\alpha+\beta)=0\).
This verifies the strict volume comparison for either sign of \(\beta\).
The interpolation estimate cancels the derivative and \(mL_\alpha\), leaving \(m\beta\le n\Lambda(a,t')+1\).
The real residue bases suffice for rounding into integral sublattices.
At level \(l\), \(lD\le nD-(n-l)d\) preserves the degree bound, so the final quotient has degree below \(n(D-d)\) and vanishes for \(D=d\).
All corrections preserve the nonzero class \(y_n\).
Since \(|P|e^{-g}\le1\), summing the terms and using \(\log(2M)=O(\log(2N/t))\) costs only the claimed error.
The chosen weight cancels the denominator almost everywhere, and \(n/N=1/D\) absorbs (7).
Thus (1) has an absolute error constant and the stated fixed and varying parameter limits follow by division.

### The shrinking sequences

I checked (3) for all real \(a\ge1\) and (4) for \(a=D/d\) and every \(n\ge1\), uniformly for \(c\mu\le t\le C\mu\) with \(0<c\le C\) fixed.
The record reduction supplies the reciprocal and even degree hypotheses on a tail, together with preservation of degree under every positive power by norm descent.
In v178 the remainder and shift determinants agree by the unit triangular block and \(\det(I+C^*C)=\det(I+CC^*)\).
For (9), v210 divides its energy by \(d\) in the objective, and the absolute error of \(h_R\) is exactly \(\delta_R\).
Rounding \(R\) down therefore gives the lower comparison.
For the other direction the real Fourier modes of both signs give \(2E(v)=A(b)\), and the penalty in twice the objective is \(R\sum_i s_i\).
Taking the allowed displacement infimum gives \(\mathcal B(dR)\).
The ceiling length is at least \(51200d\) since \(1536\cdot34>51200\), and its quotient by \(1536\) is at least \(dR\).

The decreasing nonnegative increments bound \(\gamma_h\) at any fixed multiple of \(d\) by a constant times \(G\).
Using angular projection at both ends of the length comparison gives (10), with the term \(2(h/d-1)\mu\) inside the ratio.
This yields the logarithmic growth bound, using monotonicity for \(R<34\).
Since \(G\gg k\) and \(\mu\sim2/k^3\), \(L=O(\log G)\).
At the moving lower length the logarithm of \(h/d\) is \(L-3\log L+o(1)\), and throughout the comparison interval the upper logarithm is at most \(L+3\log L+O(1)\).
The additive errors in (10) and (9) fit inside \(O(\varepsilon^2 Z)\).
The prime length satisfies \(H/(dR_0)=O(L)\), so (A) gives the lower bound on \(Z\) even if \(H<h\).
Both rounded lengths in (9) lie in the comparison interval throughout (11).

Beyond \(R_0L^2\) the ratio of \(2X_R\) to \(tR\) is \(O_c(1/L)\).
Below it monotonicity gives the upper estimate uniformly in \(a\).
For \(R=\varepsilon Z/\mu\) the bounds on \(Z/G\) put \(R/2\) and \(R\) in (11).
Concavity then gives \(R\delta_R=O(\varepsilon^2 Z)\), and \(a/R\le2/\varepsilon\) throughout the required lower range.
This controls both losses in (3), with the positive part giving the trivial lower bound beyond that range.
Since \(A_R>0\), strict positivity is equivalent to \(a<a_*(t)\), and the exhibited positive range and the upper cutoff give the two bounds on \(a_*(t)\).
At the chosen \(R\), \(\log(1+R)=O(L)=o(\varepsilon Z)\), so (2) gives the lower half of (4) uniformly for \(n\ge1\).
The upper conclusion at scale \(o(nZ)\) uses \(\log(2nD/t)=o(nZ)\).
The first power alone gives the necessary degree bound without this additional hypothesis.

### Sources and limits

The cited C933 versions each select a proved decision with independent coverage of the inputs used here.
I checked those selections and the relevant binding scopes after my initial findings.
I used the retained Den09 inspection for the total logarithmic measure and the Smy71 inspection through v35 for reciprocity once \(e^\mu<\theta_0\).
I found no unresolved source issue for these uses.
I did not re-audit the original publications or the full proofs of earlier Claims.
The strategy and Task references supply context only.
This review covers the intermediate result and makes no assessment of Task completion or the existence of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v226 origin](../../claims/Yin_C_G0933_v226.md#origin) | Mathematical comparison with joint height and the determinant inputs. |
| [Finding](#finding) | [v226 finite bounds](../../claims/Yin_C_G0933_v226.md#statement) | Admissibility, endpoints, all quantifiers, (1), (2) and both limits. |
| [Finding](#finding) | [v226 records](../../claims/Yin_C_G0933_v226.md#records) | Hypotheses, normalization, uniformity in (3) and (4), critical degree and first power. |
| [Finding](#finding) | [v226 lower bound](../../claims/Yin_C_G0933_v226.md#lower) | Capped Jensen estimate, attainment and (5). |
| [Finding](#finding) | [v226 secants](../../claims/Yin_C_G0933_v226.md#secant) | Both branches, convex mixing and slack in (6) through (8). |
| [Finding](#finding) | [v226 upper bound](../../claims/Yin_C_G0933_v226.md#upper) | Smoothing, interpolation, balancing, integral rounding and weight. |
| [Finding](#finding) | [v226 lengths](../../claims/Yin_C_G0933_v226.md#lengths) | Both comparisons, integer lengths and errors in (9) through (11). |
| [Finding](#finding) | [v226 optimization](../../claims/Yin_C_G0933_v226.md#rate) | Large penalties, derivative estimate, both threshold bounds and finite errors. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure, integrability and the root formula. |
| [Finding](#finding) | [v212 statement](../../claims/Yin_C_G0933_v212.md#statement) | Obstacle, energy, representative and cap. |
| [Finding](#finding) | [v212 contact](../../claims/Yin_C_G0933_v212.md#contact) | Density representation and pairing (2). |
| [Finding](#finding) | [v212 order](../../claims/Yin_C_G0933_v212.md#mixed) | Span and the nonzero resultant in (5) at order zero. |
| [Finding](#finding) | [v212 derivative](../../claims/Yin_C_G0933_v212.md#derivative) | Continuity of the mean error and differentiation. |
| [Finding](#finding) | [v213 statement](../../claims/Yin_C_G0933_v213.md#statement) | Comparison with the limiting joint height excess. |
| [Finding](#finding) | [v213 optimization](../../claims/Yin_C_G0933_v213.md#dual) | Averaged measure, affine functional and infimum (6). |
| [Finding](#finding) | [v213 secants](../../claims/Yin_C_G0933_v213.md#secant) | Admissible densities and both identities used from (7). |
| [Finding](#finding) | [v213 growth](../../claims/Yin_C_G0933_v213.md#scales) | Discriminant and uniform constants in (13). |
| [Finding](#finding) | [v213 smoothing](../../claims/Yin_C_G0933_v213.md#smooth) | Changing the smoothing scale while retaining the degree. |
| [Finding](#finding) | [v211 quantiles](../../claims/Yin_C_G0933_v211.md#envelope) | Variation, radial error, symmetry and reversal. |
| [Finding](#finding) | [v213 interpolation](../../claims/Yin_C_G0933_v213.md#lifts) | Nonzero class in (11) and the exponential factor for signed cost. |
| [Finding](#finding) | [v213 rounding](../../claims/Yin_C_G0933_v213.md#round) | Real bases, integral remainders and final quotient. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, reciprocity and all positive powers. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Multiplicative threshold and exceptions in the record reduction. |
| [Finding](#finding) | [v210 statement](../../claims/Yin_C_G0933_v210.md#statement) | Integer penalty and normalized objective in (3). |
| [Finding](#finding) | [v183 comparison](../../claims/Yin_C_G0933_v183.md#statement) | Allowed displacements, monotonicity and lower half of (2). |
| [Finding](#finding) | [v183 factors](../../claims/Yin_C_G0933_v183.md#compare) | Pointwise sign and mean logarithmic displacement. |
| [Finding](#finding) | [v181 statement](../../claims/Yin_C_G0933_v181.md#statement) | Angular bounds (1), (3) and arithmetic lower bound (7). |
| [Finding](#finding) | [v181 increments](../../claims/Yin_C_G0933_v181.md#shifts) | Positivity and nesting in (9). |
| [Finding](#finding) | [v178 length](../../claims/Yin_C_G0933_v178.md#statement) | Prime length, choice of even integer and first estimate of (A). |
| [Finding](#finding) | [v178 determinants](../../claims/Yin_C_G0933_v178.md#inputs) | Equality of remainder and shift determinants. |
