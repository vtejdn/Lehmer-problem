---
author: Yin
---

# Independent review of the first difference from the golden ratio model

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-29T05:26 UTC I found the full [statement and argument of C965 v15](../../claims/Yin_C_G0965_v15.md#statement) mathematically valid at their stated scope.
I reviewed the text before assessment with SHA-256 `23AAD31B8E6DB535D2777DF24C24CAF63C7ABAAE5A8929482CFC0A2F1D654B48`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial finding from the fixed text, the necessary mathematical passages and my own arithmetic before reading previous assessments, reviews, source inspections or the background in S52.

For complex polynomial pairs with \(A_0(0)=1\) and odd \(h=B_0/A_0\) having integral Taylor coefficients and finite positive order \(b\), the four total means cannot tend to zero with a finite first difference \(N\) from \(f(z^b)\) satisfying \(N/b\to\infty\).
Negating \(B_0\) permutes the four means and handles the other sign.
The rates are independent and \(b\) may stay bounded.
The application to irreducible reverse forms requires eventual agreement through every fixed multiple of \(b\), with the onset allowed to depend on that multiple.
The general question about strict records, identification of the integral maps in v11 and completion of Lehmer's problem remain open in this argument.

### From the reverse form to the coefficient comparison

The parity conditions make \(A_0\) even with constant term one and \(B_0\) odd and nonzero.
The product of \(A_0+\alpha B_0\) and \(A_0-\beta B_0\) is \(P\), and reflection supplies the opposite pair.
Jensen gives nonnegative means, so each is at most \(m(P)\).
For \(A=t,B=1\) direct multiplication gives \(\Phi_5\), and \(\alpha<2\) puts this example outside v12.
In the exact model the coprime components divide the corresponding integral polynomials with the same integral multiplier by monic division.
Its square divides \(P\), leaving \(\Phi_5(\pm z^b)\) with all roots on the circle.
Irreducibility and positive measure therefore force a finite difference.

The punctures are closed under reciprocation, and each \(1+t^2-yt\) has two distinct unit roots because \(|y|<2\).
The model lift \(G\) exists on the disk, and the derivative of the inverse germ along it is \(J\), finite and nonzero since the model is finite there.
Terms of order at least two in the increment \(h-h_0\) start at degree \(2N\).
This gives (2) exactly on the required range, since \(N+Lb<2N\) eventually for each fixed \(L\).

I checked the transfer against v13 and the underlying C345 v915 arguments.
Uniform angle makes the probability of distance below \(s\) from a fixed unit root \(O(s)\), since the projected unit point is then within \(2s\) of the root.
The numerator in the height ratio after clearing \(1+t^2\) is at most eight.
The finitely many logarithms of inverse distances therefore have exponentially decaying upper tails.
This suffices for both height bounds with no theta estimates.

Jensen counts common interior roots separately with total cost \(\sigma\le4\mu\) and charges circle roots zero.
Away from those interior roots the ratios are valid spherical coordinates even at poles.
The integrated density excess costs \(O(\sigma)\), and the based lifts preserve contact through degree \(N-1\).
The radial distance bound and the logarithmic cusp coordinates thus transfer uniform integrability of the logarithm of the height.
Multiplication by the Blaschke product cancels all possible logarithmic poles, and the common Poisson majorant gives an excess measure of mass \(o(1)\).
With \(T_*=(\sigma+1/N)^{-1/2}\), the two cut estimates use \(T_*\sigma=o(1)\) and give \(-N\log\rho=o(1)\).
The separating circles and contour neighborhoods use only the source zeros and this majorant.
The error \(O(Nd e^{-0.4Nd})\) tends uniformly to zero at depths \(Nd>T_*\).

For collapsing model contours two nonvanishing forms force collapse of the actual images, with zero winding at a limiting puncture.
Otherwise two distinct regular model limits force regular actual limits by the relative ratio estimates.
The limiting diagonal map preserves the projective line and fixes four distinct points on it, so it acts identically.
The resulting homotopy permits filling before restriction to the cut domain.
The cutoff removes a neighborhood of the filled set, where only continuity of the lift is known.
The layer gradient bound \(O(\sqrt{N\sigma t})\) still applies.
For both signs of \(j\) the exponent \(500\lfloor N/100\rfloor-2N-1\ge 3N-501\) gives the common weight \(e^{-Nt}\) eventually.
The dyadic errors sum to \(O(\sqrt{\sigma})\), \(D(0)=e^{-500\sigma}\to1\), and \(e^{j/N^2}=1+O(1/N)\) uniformly.
With no interior zeros the based lift itself is a contraction and the same radial estimate suffices.

### The two blocks and the polynomial

Since \(\varphi\) fixes zero, composition by \(\varphi\) contracts \(H^2\) by the harmonic majorant argument, and multiplication by \(D\) is contractive.
Through \(2N\) each off-diagonal row norm is at most \(\sqrt{1-|D(0)|^2\rho^{4N}}=o(1)\).
The fixed lift has square-summable coefficients, so the model contributes \(o(1)\) uniformly at \(N+O_L(b)\), including when \(b\mid N\).
The actual lift is needed only as a germ.

In the induction for (4) the terms with positive shifts in \(J\) use the preceding window only.
That window has bounded length and hence bounded support by integrality.
At any fixed number of successive occupied offsets the previous coefficient length in (5) is bounded inductively, including those shifted terms.
The diagonal tends to one, so each new integer is bounded before the next row is used.
Beyond the shifted support each occupied offset costs at least \((1/R-o(1))^2\) in the squared Fourier norm.
The fixed count \(\lfloor R^2\rfloor+1\) exceeds the budget even when \(R^2\) is an integer.
This proves the length bound and the uniform additive error on every fixed window.

A common subsequence stabilizes the integer coefficients at every fixed offset \(kb\).
Both \(b\) and \(N\) are odd, so odd \(k\) give zero and \(H_0\ne0\).
For fixed \(L\) the lists are disjoint eventually and all their differences lie in the tested interval.
Negative indices give vanishing upper right entries in the limit.
The lower left entries at negative offsets from \(N\) vanish by agreement and model decay, while the other entries there give the convolution \(JH\).
The diagonal blocks recover \(G\).
The first column bounds all partial sums of squared coefficients, and increasing output truncations give a contraction first on finite sequences and then by density.
Evaluation against the geometric sequence gives (6), whose Gram determinant inequality is \((1-|G|^2)^2-|K|^2\ge0\).
Division by \(J\) now gives a holomorphic \(H\) with the stabilized series.

The centered covering derivative is \(2/\lambda_X\), attained by the cover, and scales under inversion by \(1/|f(t)|^2\).
The logarithmic cusp coordinate gives \(R_X=O(d\log(1/d))\) at distance \(d\) from each puncture.
This justifies continuity in (7) on the compact image of the closed outer annulus after extending the radius.
The integer coefficients of the bounded holomorphic \(Q\) are square summable by integration on smaller circles and passage to the limit.
Only finitely many survive, so (8) holds everywhere by continuity.

### Metric bounds and integer support

On all three open intervals \(W(x)<0\), \(W(c)=1\) and \(|W'/W|=1/M\).
The composition with \(w/(w-1)\) thus has the prescribed base value, and differentiation in \(u\) gives a lift derivative of modulus \(g'(u)R_X(x)/M\).
The inverse triangle normalization uses \(4|V'(0)|=2L\) at \(V(0)=1/2\) by transforming to the covering based at \(-1\).
I checked the Schwarzian equation and the comparison \(1\le Y(u)\le\cosh(u/4)\) from v7, including evenness.
Integrating the derivative bounds gives the stated estimates on \(|g|\) on both half axes.
Since \(1-(2/4.4)^2<0.8\) and \(4\sinh^2(u/4)=s\), squaring gives (10) with \(8.8^2/10=7.744\).
The quartic extends to the puncture endpoints by continuity.

I checked the nine integrals with rational intervals.
I enclosed \(\pi\) by the two alternating arctangent sums through twelve terms and the first omitted terms, and checked the radical endpoints by squaring using \(\sin^2(\pi/5)=(5-\sqrt5)/8\) and \(\sin^2(2\pi/5)=(5+\sqrt5)/8\).
Expanding each quartic against each indicated weight and applying the integration by parts recurrence through degree eight gave upper bounds
\[
 \begin{pmatrix}
 3.863323&0.446997&1.552936\\
 1.141538&1.498566&1.930472\\
 0.808729&1.594205&0.089835
 \end{pmatrix}.
\]
Reflection and negation reduce the full means to the normalized quadrant integrals.
The quartic for the first interval gives \(U(2)<17.615\).
On \(0\le z\le0.205\) the three terms increase since their first positive turning points are \(1/2,1/4,3/4\).
The endpoint with the stated separate coefficient bounds gives \(U<2.840\).

At \(6/5\) I obtained \(2.01473<D_*<2.01474\) and \(U<4.818\).
The fourth image is \(4\alpha\beta/(\alpha+\beta)^2=4/5\), sent to \(-4\).
Reflection gives both omitted lifts \(\pm1+is\) with \(d=-\log4\).
The first negative logarithm omits \(h_1+i\omega\), which after centering has modulus \(q\).
Applying the punctured disk bound to this second omission yields exactly the two multipliers in v15.
The triangle construction, global comparison and logarithm argument in v10 apply independently of its two parameter ranges.

I checked the bounds for \(u,d,t,s,v,h_1\) with the degree sixteen exponential sums and geometric tails in v10.
For example \(s>0.72509\) and \(s<0.73689\) follow by taking the upper and lower bounds on \(|g(d)|\), respectively.
The largest tangent allowed by the stated rectangle is below \(0.267\), with positive numerator throughout.
After inserting \(h_1=0.21,\omega=0.27\), the numerator of \(q^2\) minus \(0.57^2\) times its denominator is \(-0.00924797\) and \(-0.00062546\) at \(v=0.61,0.64\), respectively.
Convexity proves the strict bound between them.
Finally \(0.57e^{0.54}<1\), and the two lower bounds for \(\sinh z/z\) give \(R_X(6/5)<1.976\).

Squaring the eight tenth roots other than \(\pm1\) gives all four nontrivial fifth roots.
Thus \(5\mid q_*(1)\), and \(R_X(2)<5\) forces the remaining root at one.
Reduction modulo \(z^5-1\) gives balance separately in every residue class.
The squared coefficient sum is positive, even and below six, so only two or four unit entries with balanced signs are possible.
With four entries the two strict weighted bounds force positive correlations at distances one and two.
The two pairs of equal sign must realize these distances, yet balance forces their differences to agree up to sign modulo five.
With two entries the constant term forces the form \(\pm(1-t^{10m})\).
For \(m\ge2\) the chosen angle is at most \(\pi/4\), including equality at two, and gives modulus two where (9) is strict.
For \(m=1\) the imaginary part of \(((3+4i)/5)^5\) has absolute value \(3116/3125\), giving \(1.99424>1.98\).

### Source scope and limits

I checked the relevant decisions, findings and bindings after my initial mathematical review.
The texts before assessment of C965 v4, v7, v8, v10–v13, C933 v35 and C345 v915 reproduce the recorded review hashes with one final newline.
For C345 v914, omitting the standalone `**Definition.**` label at line 125 of the present text through line 221 reproduces the 220-line hash in R1531.
The subordination argument is unchanged.
The record definition, the second form in v8, the alternatives in v11 and the parameter restriction in v12 provide comparisons.
The strategy and Task references supply context only.

I accept the recorded Den09 probability convention and Hay59 centered formula with multiplicities and boundary zeros for the normalized polynomials.
I used the source checks in R1532 for McMullen on disk covers and Schwarz contraction, Hat02 on lifts and winding, ABR01 on the Poisson kernel, boundary maxima and Green's formula, and the indicated local analysis, change of variables and Hilbert space bounds.
The lifts have simply connected source after passing to the appropriate cover or filling, and the annular integrand is continuously differentiable away from zero.
Shapiro §6.9 as checked in R1531 applies to the self-map fixing zero, and v914 also proves the required contraction.
For the triangle I accept KRS11 arXiv v1 pages 5–6 at three infinite orders and the equality after Corollary 2.7 at base value \(-1\).
The beta and gamma evaluations checked in R2577 apply at positive arguments in the series for \(L\).
I found no unresolved source dependency or attribution issue for these uses.
I did not reread external originals, re-audit their proofs, reproduce unrelated earlier computations, or review the other conclusions of the comparison materials.
This finding concerns the intermediate Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reverse form](../../claims/Yin_C_G0965_v15.md#question) | Parity, factorization, measures, record question and cyclotomic example. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0965_v15.md#statement) | Complex polynomial pairs, odd integral germ, both signs, finite difference, independent rates and exact-model exception. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0965_v15.md#transfer) | Germ expansion (2), new height estimate, all transfer interfaces and both signs of the Fourier index in (3). |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0965_v15.md#limit) | Length induction, moving coefficients, parity, stabilization, all four blocks, operator limit and determinant in (4)–(6). |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_G0965_v15.md#metric) | Extremal derivative, inversion, puncture limits, bounded integer series and all boundary points in (7)–(8). |
| [Finding](#finding) | [Three punctures](../../claims/Yin_C_G0965_v15.md#three) | All intervals, chart derivatives, quartic, endpoints and nine rational integral estimates in (9)–(10). |
| [Finding](#finding) | [Fourth puncture](../../claims/Yin_C_G0965_v15.md#four) | Reflections, coordinate normalizations, logarithms, all numerical ranges and strict inequality (11). |
| [Finding](#finding) | [Integer support](../../claims/Yin_C_G0965_v15.md#support) | Divisibility, parity, residue balances, correlations and both binomial cases. |
| [Finding](#finding) | [Second form](../../claims/Yin_C_G0965_v8.md#reduction) | Comparison with the polynomial having negative square term and mixed coefficient one. |
| [Finding](#finding) | [Strict record](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) with all degrees through the given degree. |
| [Finding](#finding) | [Parameter test](../../claims/Yin_C_G0965_v12.md#statement) | The larger parameter must exceed two in that test. |
| [Finding](#finding) | [Integral maps](../../claims/Yin_C_G0965_v11.md#statement) | Scope of the alternatives compared to the extra model agreement here. |
| [Finding](#finding) | [Earlier transfer](../../claims/Yin_C_G0965_v13.md#transfer) | Jensen cost, metric estimates, cuts, contours, filled lift, transition energy and annular argument for four distinct forms. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0965_v13.md#height) | Definition and required uniform integrability only. |
| [Finding](#finding) | [Earlier induction](../../claims/Yin_C_G0965_v11.md#prefix) | Successive occupied offsets and counting by a squared norm bound. |
| [Finding](#finding) | [Coefficient rows](../../claims/Yin_C_G0965_v13.md#corner) | Subordination, diagonal estimate and decay for a fixed lifted model. |
| [Finding](#finding) | [Subordination](../../claims/Yin_C_G0345_v914.md#compression) | Hardy norm contraction and triangular coefficient rows. |
| [Finding](#finding) | [Cusp](../../claims/Yin_C_G0345_v905.md#cover) | Cyclic deck group and logarithmic coordinate at any one puncture. |
| [Finding](#finding) | [Integrated metric](../../claims/Yin_C_G0345_v915.md#metric) | Normalization, slit bound and integrated excess (6)–(7). |
| [Finding](#finding) | [Lifted distance](../../claims/Yin_C_G0345_v915.md#distance) | Agreement, radial distance, density and differential bounds (8)–(10). |
| [Finding](#finding) | [Logarithmic derivatives](../../claims/Yin_C_G0345_v915.md#derivatives) | Cancellation, common truncation and Poisson bound (11). |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0345_v915.md#caps) | Marking, two interval selections and cost in conformal radius. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0345_v915.md#separation) | Reverse marking estimate and depth bounds (13)–(15). |
| [Finding](#finding) | [Contours](../../claims/Yin_C_G0345_v915.md#loops) | Relative errors (16)–(17) uniformly over all retained curves. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0345_v915.md#topology) | Both diameter cases, homotopy, collars and restriction to the cut domain. |
| [Finding](#finding) | [Layer estimate](../../claims/Yin_C_G0345_v915.md#energy) | Circular means, truncated Dirichlet integral and conformal change of variables (18)–(20). |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_G0345_v915.md#coefficients) | Cutoff, weight and Green formula (21) with the modified power and index range. |
| [Finding](#finding) | [Triangle coordinate](../../claims/Yin_C_G0965_v7.md#inverse) | Side, symmetry, base derivative, Schwarzian and differential equation. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0965_v7.md#bounds) | Global bounds on the auxiliary solution. |
| [Finding](#finding) | [Constant](../../claims/Yin_C_G0965_v7.md#numbers) | Positive series bound for the covering constant. |
| [Finding](#finding) | [Beta integral](../../claims/Yin_C_G0965_v4.md#three) | Series normalization and coefficient recurrence. |
| [Finding](#finding) | [One omitted lift](../../claims/Yin_C_G0965_v4.md#four) | Vertex correspondence and derivative estimate for the punctured disk. |
| [Finding](#finding) | [Triangle estimates](../../claims/Yin_C_G0965_v10.md#bounds) | Global derivative and height bounds, monotonicities and exponential tails. |
| [Finding](#finding) | [Arctangent identity](../../claims/Yin_C_G0965_v12.md#intervals) | Doubling and subtraction formula for the circle constant only. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G0965_v10.md#triangle) | Reflection and normalized derivative in half-plane and disk coordinates. |
| [Finding](#finding) | [Two logarithms](../../claims/Yin_C_G0965_v10.md#log) | Omitted point, complex argument, centering and both derivative factors. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula at unit radius including boundary zeros. |
| [Finding](#finding) | [Triangle covering](../literature/KRS11/Yin_U001.md#cover) | Reflected ideal triangle and inverse on open sides. |
| [Finding](#finding) | [Hempel equality](../literature/KRS11/Yin_U001.md#hempel) | Universal covering based at minus one and its derivative. |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | Preprint edition, accepted statements and recorded limits. |
| [Finding](#finding) | [Review of v13](Yin_R_G2585_v1.md#finding) | Transfer, row bounds and underlying source evidence only. |
| [Finding](#finding) | [Review of v915](Yin_R_G1532_v1.md#finding) | Inspected transfer steps and classical sources at their recorded scopes. |
| [Finding](#finding) | [Review of v914](Yin_R_G1531_v1.md#finding) | Composition by a self-map fixing zero and the Shapiro reference. |
| [Finding](#finding) | [Review of v905](Yin_R_G1504_v1.md#finding) | Deck group, cusp coordinate and lifting evidence. |
| [Finding](#finding) | [Review of v10](Yin_R_G2583_v1.md#finding) | Two reflected lifts, logarithm estimates and triangle comparison. |
| [Finding](#finding) | [Review of v7](Yin_R_G2580_v1.md#finding) | Normalization, Schwarzian, global bounds and beta series estimate. |
| [Finding](#finding) | [Classical inputs](Yin_R_G2577_v1.md#sources-and-limits) | Lifting, Schwarz lemma, beta and gamma evaluations for v4. |
| [Finding](#finding) | [Review of v11](Yin_R_G2584_v1.md#finding) | Scope of alternatives and prefix induction only. |
| [Finding](#finding) | [Review of v12](Yin_R_G2586_v1.md#finding) | Threshold and arctangent formula only. |
| [Finding](#finding) | [Review of v8](Yin_R_G2581_v1.md#finding) | Scope of the algebraic reduction only. |
| [Finding](#finding) | [Review of v35](Yin_R_G1890_v1.md#finding) | Scope of the strict record definition only. |
