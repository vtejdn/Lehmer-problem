---
author: Yin
---

# Independent review of rigidity for monic trace compositions

## Finding

At 2026-12-26T02:25 UTC I found no proof gap in [C345 v952](../../claims/Yin_C_G0345_v952.md#statement), including the corollary over \(\mathbb C\).
The absolute threshold applies to the positive total logarithmic measure of the full lift.
The proof gives no threshold for one selected factor with uncontrolled remaining factors and makes no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the argument.
I checked the entire 21,165-byte working candidate with SHA-256 `49DDAF18DFF41AC22577D142C495ACE6B306456C90F6029AAAAB5E204157A7C5`.
I first read the text through the corollary and checked the mathematical statements and passages used there, without development dialogue, defenses or prior project verdicts on the argument.
Only after forming initial findings did I read the [final input account](../../claims/Yin_C_G0345_v952.md#inputs), compare the relevant decisions, source evidence and earlier reviews, and check the correspondence of the inputs below.
This finding covers the fixed intermediate proof and its interfaces.
It supplies no Claim assessment or Task completion review.

### Lifts, positivity and the two uses of the gap

The recurrence gives \(C_j(z+z^{-1})=z^j+z^{-j}\), including the value \(2\) at \(j=0\).
Taking \(z=e^{u/n}\) verifies the exterior branch in the introduction.
Each quadratic in the lift has product of roots one, so even for complex trace it contributes the log of the larger modulus.
For \(U=C_n+c\) the factor \(z^{ns}\) gives exactly \(S_c^\sharp(z^n)\).
Powering preserves Haar probability and the smaller lift has degree \(2s\).
A sole distinct outer root is rational by the next coefficient and integral by monicity, giving the asserted power of a degree \(2n\) lift.
The four preimages in the example lie in \([-2,2]\) and \(U-C_2=X+2\), so dropping strict positivity would invalidate (1).

In C147 v198 take \(Q=1\) and \(H=2K\).
The positive and negative logarithmic parts have integrals \(J(P)\) and \(J(P)-m(P)\).
The norm bound follows from \(m(P)\ge0\), and the finite signed product has integrable logarithm of mean zero since each binomial does.
Thus (3) is uniform for each fixed \(K\).
It applies to the integral constant-one polynomials \(F\) and \(D_N\) under their respective bounds, without any integrality assumption on individual fibers.

Failure of an absolute threshold gives the stated sequence since a constant \(U-C_n\) would already be integral.
Every \(P_y\) is monic with constant term one, so none has negative measure.
The sum with multiplicities is strictly positive by hypothesis, so some distinct fiber has positive measure.
Removing repeated irreducible factors over \(\mathbb Z\) therefore preserves positivity and the limit in (4).

### Uniform height and moving levels

The ordered product of distances equals the absolute discriminant, hence \(D\ge1\).
Conjugacy gives \(2|\Im a|\le D\).
Translating by the nearest integer to \(\Re a\) leaves the differences \(V-y\) unchanged and gives \(|a|^2\le(1+D^2)/4\le D^2\).
For \(X=P_a,Y=P_b\) the difference is \((b-a)z^n\), so the normalized cost in the radial theorem is \(m(X-Y)-\log D=0\) even for large diameter \(D\).
The first coefficient of \(X/Y-1\) is \(b-a\) at order \(n\), so the sole exponent through \(N=n\) is \(a-b\).
C917 v27 (4) allows this complex value and \(M\le\mu\le1\), giving the asserted absolute bound.

A common zero of the pair would have to be zero, where both values are one.
At fixed radius the phase average of the log modulus is therefore bounded below uniformly in the angle, while the positive part is bounded above.
This controls the absolute integral and justifies averaging first in the angle.
Even the exceptional phase \(-1\) gives a nonzero monomial, whose mean increases with radius.
The other means are nondecreasing by the linear-factor formula.
Inversion of the circle in the degree \(2n\) reciprocity identity adds \(2n/n=2\) to the inner mean.
Writing \(M_z=\max(|P_a(z)|,|P_b(z)|)\) on the unit circle gives \(2M_z\ge D\ge1\) and \(|V|\le M_z+D\).
This verifies (6)–(7), including the uniform upper bound for \(D\).
A bounded subsequence of \(r\) would bound \(J(F)\) by the displayed sum in the candidate and contradict (3)–(4).

For \((z^nV,1)\) the joint height is exactly \(J(V)\).
The common length bound in C147 v199 is independent of the support locations.
Clearing the denominator gives \(W_y=CP_y\) identically, including at zeros of \(C\).
Its leading coefficient is that of \(C\), so the Fourier coefficient bound gives \(\sup_{\mathbb T}|W_y|\ge1\).
It has at most \(2L\) terms even after cancellation.
On the measurable sublevel set, \(|W_y|\le Lt\).
The exponents in the angular variable are purely imaginary, so BS13 gives no exponential loss.
For \(Lt<1\) and \(k\ge2\) terms, \(1/(k-1)\ge1/(2L-1)=\eta\) gives the upper bound \(A_*(Lt)^\eta\) for the normalized length.
Zero length, one term and \(Lt\ge1\) satisfy (9) with an enlarged constant.
The truncation error at distance \(d\) is \(\int_0^\epsilon \mathbf 1_{d<t}\,dt/t\).
Tonelli's theorem and (9) give (10) uniformly in complex \(y\) and the input.
This also excludes atoms and proves continuity of \(\Phi\) by uniform approximation for each input.

### Signed energy and the order of the limits

For each input the compact supports bound the positive part of the kernel.
Against \(\nu\) the negative part is bounded by (9) integrated up to one.
Against a radius-\(\epsilon\) circle finiteness follows from the lower bound \(\log\epsilon\) on the mean and the upper bound on the positive part.
As \(|\nu-\sigma|\le\nu+\sigma\), this proves absolute integrability for the product of the total variations of \(\tau=\nu-\sigma\) as well.

Averaging first on the circles gives the mean of the truncated potentials, with error at most \(K_1 r^{-\eta}/\eta\) from \(\mu/r\).
The \(r\) diagonal circle pairs contribute \((\log\epsilon)/r\) to \(E(\sigma)\).
For every off-diagonal pair the first averaging can only increase the log distance from the first center, and the second gives at least the log distance between centers.
Overlap thus needs no separation estimate.
The ordered sum gives exactly the discriminant term of (12) as a lower bound.

In C345 v172 the nonnegative form is \(-E(\tau)\), since \(\tau\) is real, compactly supported, of mass zero and of finite energy.
The smoothing argument there applies as follows.
Convolution with a smooth radial probability supported in a disk of radius \(t\) replaces the log kernel at distance \(d>0\) by an average of \(\log\max(d,\rho)\) for \(0\le\rho\le2t\).
This converges to \(\log d\) with an integrable majorant on the compact product by the preceding absolute bounds.
The diagonal has zero mass for the product of the total variations.
For the smoothed charge the negative-log potential and its gradient decay as \(O(1/R)\) and \(O(1/R^2)\) at radius \(R\) by cancellation of the total mass.
Integration by parts therefore gives the stated nonnegative Dirichlet integral without a boundary term.
Passing to the limit confirms the sign for the difference used here.
Expanding yields \(0\le\int\Phi\,d\nu=E(\nu)\le2E(\nu,\sigma)-E(\sigma)\), proving (13).

The two extreme terms of \(V(z^N)\) survive subtraction for every \(N\ge2\).
Consequently \(D_N(0)=1\) and its leading coefficient is one.
The pointwise product bound and Haar invariance yield the same \(K=\log 2+2K_0\) for all inputs and all such \(N\).
For a fixed \(V\), the nonzero Laurent difference has logarithmic measure \(E(\nu)\) by the absolute integrability already checked.
All relations on \((1,N)\) are multiples of \((-N,1)\), so Lawton's parameter is \(N\).
The monomial changes no modulus, and the multiplicative measures have positive limit \(\exp E(\nu)\).
The logarithmic limit therefore belongs to the same closed set \(\{0\}\cup[\delta_*,\infty)\) for every fixed input.
Only then does (13) force eventual exact vanishing.
No uniform specialization rate or interchange of the two limits is used.

### Equality and the record corollary

The continuous image of the circle is a nondegenerate interval and every relative neighborhood in it has positive image mass.
Continuity and nonnegativity force \(\Phi=0\) throughout this interval.
For the arcsine average the scaled quadratic is \(z^2-4(x-c)z/l+1\), with both roots on the circle even at the endpoints.
The bounded positive part and constant finite inner mean justify Fubini, giving \(0=\log(l/4)\).
At the decreasing Chebyshev nodes the denominators in the interpolation identity have signs \((-1)^j\).
The weak alternating inequalities make every summand nonpositive, hence zero.
Thus \(U-c-C_n\) vanishes identically.
The constant coefficient gives \(c\in\mathbb Z\), and reversing the translation adds an integer.
This contradicts the counterexample sequence.

At each bounded degree only finitely many nonzero integer polynomials have measure at most \(\log 2\), since C933 v35 bounds the coefficient of degree \(j-i\) in degree \(j\) by \(2\binom ji\).
The constant two guarantees attainment.
Content of modulus at least two costs at least \(\log 2\), so using all integer competitors preserves the question about a gap for primitive inputs.
If the unrestricted infimum is zero, infinitely many strict drops give minima tending to zero.
At a strict drop below \(\log\theta_0<\log2\), a minimizer has the full new degree and can be made monic.
A zero root could be removed without changing the measure, and the nonzero constant coefficient has modulus at most \(e^{m(P)}<2\).
In a proper factorization at least one factor would have positive measure at most the minimum by nonnegativity and additivity, contradicting the strict drop.
Smyth applies to an irreducible monic polynomial with \(e^{m(P)}<\theta_0\), since neither zero nor one is a root.
The polynomial equals its reciprocal and neither inversion fixed point can occur, so its degree is even.
Triangularity of the monic \(C_j\) gives the unique integral trace polynomial.

Normalizing a complex decomposition makes the inner constant zero and both leading coefficients one.
At degree \(sn-j\) for \(1\le j<n\), all lower powers of \(U\) are absent.
The coefficient of \(X^{n-j}\) in \(U\) appears with multiplier \(s\) and every other term involves only higher coefficients.
This proves rationality by descent.
For any outer root \(y\), all roots of \(U-y\) are algebraic integers as roots of \(H\).
Its nonconstant coefficients are therefore rational algebraic integers.
Since \(U(0)=0\), all its coefficients are integers, and successive leading subtractions of powers of \(U\) recover integral \(S\).
One distinct outer root gives a forbidden proper power.
Otherwise (2) gives the same positive measure in degree \(2s<2sn\), contrary to strict minimality.
This proves the corollary and the conditional assertion about shrinking records.

### Input correspondence and limits

I compared the selected decisions and the applicable findings and bindings in R1472, R1547, R1473, R562 v172 and R1890 with the uses above.
The pre-assessment texts of C147 v198 and C933 v35 through their last sentence with one final newline reproduce the respective review digests.
The analogous prefixes of C917 v27 (19,311 bytes) and C147 v199 (10,880 bytes) do not reproduce the digests in R1547 and R1473.
This comparison does not locate or explain the byte differences.
I checked the current reasoning needed from those two versions against the detailed findings, without assuming byte identity or extending the earlier findings to other revisions.

* In C917 v27 the common powering preserves the radial mean and the normalized difference cost.
  In this application after powering the only occupied order is the new last order \(N'\).
  For \(a\ge8/N'\) the model before that order is zero.
  On retained rectangles (12) then gives \(R^\#\le e^{-aN'/2}/a\), so the weighted area per slab is \(O(e^{-aN'})\).
  The discarded zero costs sum to \(O(M+Z_D)\) by bounded overlap.
  The losses in (11) sum geometrically over \(aN'\ge A\), and the terminal scales cost \(O(1+\log A)\).
  With \(A=64(1+M+\log(2+h))\), the remaining height dependence is absorbed as in (15).
  The local area bound is used at the covering-theorem scope recorded in R1547.
* In C147 v199 the first nonzero coefficient of an integral combination has modulus at least one, so after division by the common analytic denominator its modulus is at least \(e^{-H}\).
  Parseval bounds the combined squared weights by two.
  The fourth-moment estimate makes the entropy cost outside the enlarged shift set at most \(C_{q,M}|S|\epsilon\).
  The thresholds in (7) are chosen using uniform bounds for the sumsets before either polynomial is given.
  With \(q=e^{-H}/4\), (5) forces a collision, and restoring the tails leaves the coefficient bound \(q+4M|S|t_{j+1}<e^{-H}\).
  The resulting exact relation has two nonzero components of uniformly bounded length, as required in (8).

I found no mismatch of mathematical hypotheses or conclusions at these interfaces.
For the external inputs I used the local source inspections at the passages bound below.
I accept the stated conventions, Jensen's formula, measurable-set inequality, specialization theorem and strict reciprocity threshold at their indicated scopes.
Hay59's centered formula is used with the real log modulus, removing powers at the center when needed.
The normalized-height issue in Den09 does not affect the total measure, and the constant-function endpoint in Smy71 does not enter the theorem here.
I did not reread external originals, re-audit their proofs, or review the full transitive chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Introduction](../../claims/Yin_C_G0345_v952.md#rigidity-of-monic-trace-compositions-at-small-positive-mahler-measure) | Inverse branch, counting all branches and the two comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v952.md#statement) | Natural total measure, multiplicities, (1)–(2), the single-root case and the zero-measure example. |
| [Finding](#finding) | [Distinct fibers](../../claims/Yin_C_G0345_v952.md#fibers) | Derivation of (3) and the strictly positive squarefree reduction (4). |
| [Finding](#finding) | [Two fibers](../../claims/Yin_C_G0345_v952.md#height) | Translation, radial comparison, phase averaging, reciprocity, (5)–(7) and divergence of the number of roots. |
| [Finding](#finding) | [Moving levels](../../claims/Yin_C_G0345_v952.md#concentration) | Short quotient, sublevel estimate (9), uniform error (10) and continuity. |
| [Finding](#finding) | [Circle energy](../../claims/Yin_C_G0345_v952.md#energy) | Absolute convergence, both mixed and self energies, overlap, discriminant and sign in (11)–(13). |
| [Finding](#finding) | [Integral difference](../../claims/Yin_C_G0345_v952.md#difference) | Extreme coefficients, common gap (14), fixed-input specialization and eventual exact equality. |
| [Finding](#finding) | [Interval equality](../../claims/Yin_C_G0345_v952.md#interval) | Full support, arcsine averaging, alternating interpolation, integrality and undoing the translation. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0345_v952.md#records) | All degree competitors, trace, descent from complex decomposition, corollary and conditional sequence conclusion. |
| [Finding](#finding) | [Input account](../../claims/Yin_C_G0345_v952.md#inputs) | Correspondence to the selected results, earlier review scopes and source limitations. |
| [Finding](#finding) | [C147 v198](../../claims/Yin_C_G0147_v198.md#gap) | Equation (1) with denominator one and twice the positive-part bound for both uses of (3). |
| [Finding](#finding) | [Comparison decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Selection of the constant-one comparison at every finite fixed norm bound. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Independent evidence and bindings for the comparison, including the finite signed product and case of a zero norm bound. |
| [Finding](#finding) | [C917 v27](../../claims/Yin_C_G0917_v27.md#statement) | Equations (3)–(4) for a complex pair with one occupied order, normalized difference cost zero and bounded total measure. |
| [Finding](#finding) | [Radial area](../../claims/Yin_C_G0917_v27.md#area) | Powering, Jensen weights and the local area cost of rectangles with zeros. |
| [Finding](#finding) | [Logarithmic derivative](../../claims/Yin_C_G0917_v27.md#logarithm) | Scaled factors and the mean estimate (8) used to bound discarded rectangles. |
| [Finding](#finding) | [Slab comparison](../../claims/Yin_C_G0917_v27.md#normalized) | Zero model, discarded cost (11) and relative bound (12) up to the last order. |
| [Finding](#finding) | [Zero model](../../claims/Yin_C_G0917_v27.md#direction) | Spherical derivative and the zero-field case of (14). |
| [Finding](#finding) | [Radial summation](../../claims/Yin_C_G0917_v27.md#sum) | Occupied endpoint, geometric sums and absorption in (15) giving (4). |
| [Finding](#finding) | [Radial decision](../../claims/Yin_C_G0917_v27.md#decision-logarithmic-derivative-comparison) | Selected complex estimate with absolute constants. |
| [Finding](#finding) | [R1547](Yin_R_G1547_v1.md#finding) | Independent checks and bindings for normalized cost, local area, zero model, last order and uniformity. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Joint height (1) and presentation (2) for the integral pair with denominator one. |
| [Finding](#finding) | [Coefficient separation](../../claims/Yin_C_G0147_v199.md#separation) | Poisson normalization and first nonzero coefficient in (3). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Entropy estimates (4) and choice of parameters in (5). |
| [Finding](#finding) | [Shift set](../../claims/Yin_C_G0147_v199.md#supports) | Uniform sumset size and thresholds (6)–(7) for retaining coefficients. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit and restoration of all coefficients giving the exact ratio. |
| [Finding](#finding) | [Pair decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the bound for all nonzero integer pairs. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent checks and bindings for the length bound with unrestricted support locations. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Negative logarithm and the Dirichlet form for compact real signed measures of mass zero and finite energy. |
| [Finding](#finding) | [Disk decision](../../claims/Yin_C_G0345_v172.md#decision-disk-and-endpoint-reviewed) | Selection of the disk argument containing the energy identity. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | Independent energy sign check and binding for the disk argument. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#sources) | FMT24, Remark 3 following Corollary 5, as a check of the negative-log sign only. |
| [Finding](#finding) | [C855 v7 selection](../../claims/Yin_C_G0855_v7.md#decision-detached-segment) | Compared scope only, with no use of the detached-segment estimate. |
| [Finding](#finding) | [C855 v4](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Interval potential with the sign reversed here, also computed directly in v952. |
| [Finding](#finding) | [C855 v4 selection](../../claims/Yin_C_G0855_v4.md#decision-whole-independent-review-2026-11-04) | Compared the location of the interval calculation within the selected capacity argument. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict drops, irreducibility, reciprocity and parity only. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the argument for minima over all degrees up to a bound. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent evidence and bindings for the record reduction through reciprocity and shrinking minima. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Deninger v1, §1, pp. 1–2, total logarithm, product formula, circle zeros and monomial invariance. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#source-and-inspection) | Identification and recorded inspection of arXiv:0905.0604v1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, pp. 1–4, centered (1.2) with integrable boundary zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Author-hosted journal edition, Theorem 2.1, printed p. 556, measurable subsets of positive length. |
| [Finding](#finding) | [BS13 formula](../literature/BS13/Yin_U001.md#source-and-inspection) | Complex coefficients, purely imaginary exponents, absolute constant and exponent one less than the number of terms. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, printed p. 12, full Laurent specialization with zeros and the supremum norm of the shortest relation. |
| [Finding](#finding) | [Specialization evidence](../literature/Den09/Yin_U002.md#source-and-inspection) | Deninger v1, recorded statement recheck and limits on Lawton proof inspection. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169, strict multiplicative threshold and equality to the reciprocal. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of pp. 169–175 and its scope. |
| [Finding](#finding) | [Smyth qualifications](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant-function endpoint and applicability for monic irreducible inputs with nonzero constant term. |
| [Finding](#finding) | [L458 v1](../../ledger/Yin_L_G0458_v1.md#rational-and-reciprocal-chebyshev-boundaries) | Comparison only with the fixed inner polynomial in (23)–(24). |
| [Finding](#finding) | [C345 v122](../../claims/Yin_C_G0345_v122.md#statement) | Comparison only with a rational map whose numerator degree exceeds its denominator degree by one. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Meaning of the unrestricted positive gap in the closing conditional only. |
