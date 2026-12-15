---
author: Yin
---

# Independent review of the periodic sign block in C345 v939

<a id="finding"></a>
## Finding on the whole argument

On 2026-12-15T13:25 UTC I found both the [integer assertion](../../claims/Yin_C_G0345_v939.md#statement) and the [general interval implication](../../claims/Yin_C_G0345_v939.md#intervals) supported as stated.
The latter permits negative offsets under the full saving (3).
The integer argument proves the required saving on the indicated positive interval and separately at zero.

I reviewed this for Yin in a separate agent context and took no part in developing or repairing v939 or v938.
I received the fixed target, the review questions and the Task and rule context without collaborator dialogue, defenses or prior verdicts.
Before inspection I verified the working file of v939 against SHA-256 `8EE5A472F8867DAC75791C3DF9198CF8CDFCF967082F693336BF99A6E5B2E90D`.
I read its statement and argument, the required mathematics of v938 (working SHA-256 `D2C05439E2737CE72C4590B290B82837F9C9208C097BCB7F6A9B77D2D8361292`), the relevant source units and the cited Breuer–Simon passages.
I formed my first findings before consulting prior project reviews.
I then compared the earlier marginal and Gaussian checks below and verified the background normalizations.
I used no verdict from the separate whole review of v938.
No project erratum file was present.
This finding covers the inspected mathematics before any later decision append.

### The exact integer inputs

Both uses of v938 concern the same sign word and monic integral \(H\) with the required divisibility and equality at zero.
I used the two prescribed simple exterior roots and the strict disk condition for all remaining roots.
For \(r=\sqrt2\), the strict bound \((r^d-1)/(r-1)<2^d\) allows the disk comparison for \(A\).
The winding counts give \(2d\) distinct interior roots of \(R\) and at least \(3d-2\) of \(P\), since the imaginary-axis crossings avoid the endpoints and each interior value of \(X\) occurs twice.
The negative endpoint values of \(P\), positive \(P(0)=R(0)\) and positive leading coefficient exhaust the two remaining roots in the stated exterior intervals.
Thus division yields a squarefree monic integral \(U\) of degree \(d\) with constant term one.
In the radial comparison, simultaneous zeros give \(t=h\).
Otherwise each interior factor has ratio greater than \(e^t\) and the opposite exterior factor has ratio greater than one.
The two cases in v938 bound the difference by \(2t e^{-(3d-2)t}\) or \((1-e^{-2t})/(e^{(3d-2)t}-1)\), both at most \(2/(3d-2)\).
Hence the two exceptional roots approach the endpoints as \(d\to\infty\) and \(\max(\eta_+,\eta_-)\to0\).

For v938 (5) I checked the factorization of \(K(s,u)K(s,u^{-1})\), including \(s=0,-1\).
The circle means apply for \(|y|\le1\), including boundary zeros, giving \(\log|s+2|\) after averaging over the two branches and \(\tfrac12\log x\) for the real potential on the support.
Each weak limit has logarithmic mean zero by the root product and eventual compact containment in \((0,\infty)\).
The ordered off-diagonal differences give the absolute discriminant, at least one.
Truncation at \(-M\) costs \(M/d\) on the diagonal, so passing first in degree and then in \(M\) gives nonnegative energy for the positive logarithm.
The mixed and reference energies are zero.
The two angular logarithms are separately integrable against the square of the sum of the measures by their upper bounds and integrable sum.
The lower bound with factor \(\sqrt\rho\) thus permits dominated convergence of the damped energies.
Their negative sum of squared cosine moments forces every nonconstant moment of the difference to vanish, and mass zero and polynomial density give uniqueness.
On each compact subdisk the factors \(K(s,u)\) stay uniformly away from zero even for the approaching exceptional roots.
The product representation and uniform continuity on the compact product give eventual nonvanishing and the uniform limit required in (2).

The \(s^{2d}U(X(s))\) term starts at degree \(d\).
Reflection of the remaining Laurent part \(s^{-d}G(s)\) doubles the constant and contributes \(2^{-j}p_{d-j}\) at degree \(1\le j<d\), giving exactly v938 (8) after comparison with \(\mathcal D H\).
The unit circle bound gives (4) for all coefficients.
For \(d/1000\le j\le d/200\) the exterior cost in each root product is at most \(e^{\eta_++\eta_-}\).
The binomial bound in the proof gives exponential base at most \(2^{3/2}(600e)^{1/200}<2^{311/200}<3\).
Also \(2^{-j}\le e^{-d(\log 2)/1000}\).
Strict slack in both exponents absorbs the sum and the uniform subexponential losses.

### Uniformity in the shifted words

The lower and upper estimates use the difference
\[
 (k/d-1)-(n/d-2/3)=k/d-n/d-1/3 .
\]
It is at most \(-\beta\) below the outer interval and at least \(\beta\) above it, regardless of the signs of the offsets.
Equality at an outer endpoint falls under (3), and powers outside the polynomial have zero coefficient.
The analytic logarithm of \(2+e^\lambda\) used to obtain (5) has derivative \(1/3\) at zero and bounded second derivative on the chosen disk.
The image under \(\lambda\mapsto e^\lambda\) stays strictly within radius \(\sqrt2\), so the division is holomorphic on both closed rectangles and their neighborhoods for all sufficiently late terms.

On either displaced side the quadratic radial cost and the remaining angular cost are each at most \(\beta\tau/4\), leaving decay \(\beta\tau/2\) before the uniform error.
On the connecting segments the radial contribution is nonpositive and the angular bound is \(C\delta^2-M\delta^2/4=-C\delta^2\), including at \(x=0\).
The central integral retains \(3\gamma/4\), and reserving half the Gaussian on the two tails gives the stated \(d\sqrt2 e^{-Md\delta^2/8}\) after normalization.
All four rates are positive independently of the center, so the uniform errors, at most \(3d\) summands and the square-root normalization leave a fixed positive rate in (7).
The multiplier in (8) follows with frequency \(k=j-n\), phase \(e^{iku}\) and exponent \(-k^2/(4Md)\).
The finite sum requires no infinite interchange at this step.

Both \(n\) and \(d-1-n\) grow uniformly since the inner interval has positive distance from the endpoints of \((-2/3,1/3)\).
Thus every sequence of centers admits a subsequence converging in every fixed window to genuine signs.
The summable bound for the test function coefficients dominates the damped sums, including the zero extension, proving (9) on the same arc for every limit.
Translation multiplies the test function by \(e^{-imu}\), and reflection preserves the symmetric arc.

In (10) the exterior expansion has a minus sign and uses precisely the strictly negative indices.
For \(|z|\ne1\) the cutoff changes the kernel by a test function supported inside the open arc.
On its retained support the denominator stays separated from zero near the continuation point, including for differentiation in the \(C^2\) norm.
Equality of the past therefore propagates from the exterior through the arc to the disk.
Compactness of pairs and discreteness at zero give one memory length \(m\) for the entire class, with reversal giving the inverse rule.
The occurring blocks form permutation cycles of length at most \(2^m\).
The arc depends only on \(\gamma,\beta\), so this bound has the required dependence.
An empty class would contradict extraction from any admissible infinite sequence.

The Fourier convention samples \(f\) at \(-2\pi\ell/p\).
Isolating zero recovers the period average, which vanishes, forcing even \(p\).
An offending sequence of blocks of length \(m+1\) would agree eventually with the corresponding limit block, a contradiction.
Positive interval length ensures an integer center eventually.
The least center has all \(m\) preceding signs available, and overlapping blocks propagate one translate up to and including the last center.
No wraparound or divisibility by the period is needed.

### Quantifiers and limits of the conclusion

The positive interval has both margins equal to \(\alpha\) and an absolute saving.
Fixing \(K\) first, failure of uniform thresholds would produce violating pairs with \(d\ge j\) and both parameters below \(1/j\), contradicting the sequential conclusion.
No uniform rate in (2) is assumed.
At zero, \(|p_d|=|h_0|\le2^{3d/2}e^{\eta_++\eta_-}\).
For \(1\le j<d\), solving instead for \(p_{d-j}\) multiplies the difference by \(2^j\), and for \(j=o(d)\) the forward suppression alone also lacks a fixed exponential rate.
There is no established two-sided saving near zero here.
The centered example in the statement explicitly assumes it.

This is a necessary condition on full integer inputs.
The exact quotient uses all coefficients of \(H\) and \(B\), with no claim that the sign block alone detects denominators.
Neither existence nor exclusion of the pairs follows.
The exact negation of the proposed supply would require some positive threshold and degree cutoff beyond which no eligible pair has both parameters below that threshold.
Even such an exclusion would settle only this construction.
This review makes no decision on either Task and covers no other conclusions of v938.

### Source coverage

I found the cited precedent accurate in [Breuer and Simon, arXiv:1002.0823v2](https://arxiv.org/abs/1002.0823).
The two series have the sign relation in (1.7), Theorem 2.2 uses a common arc and common bound, and Section 5 treats a finite alphabet for a single series.
The proof under review establishes the moving-word limit and finite-interval assertion directly.
I checked the source passages for attribution, without importing a natural-boundary theorem.

I accepted the disk comparison and circle formula at the recorded Sha23 and Den09 statement scopes.
I also checked the rectangular contour and identity theorems in Sha23 and the Fourier conventions in Tao09 at statement and application depth.
For Tao09, Theorem 21 applies on the circle with \(x=u/(2\pi)\) and on the cyclic group with normalized counting measure.
Absolute convergence here identifies the continuous Fourier sum everywhere.
Exercise 41 with dimension one, scale \(\sqrt{\pi/(Md)}\) and frequency \(-k/(2\pi)\) agrees with the local Gaussian calculation.
The earlier R786 check concerns that normalization in C589, and R1107 v75 covers the real marginal potential in L464 v33.
Neither supplies the new limit arguments.
I found no unresolved source dependency in this scope and did not audit the external works in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v939 statement](../../claims/Yin_C_G0345_v939.md#statement) | All integer hypotheses, absolute thresholds and period bound, exact block, balance and parity in (1). |
| [Finding](#finding) | [General statement](../../claims/Yin_C_G0345_v939.md#intervals) | All nested intervals, varying words and multipliers, (2)–(3), eventual quantifier, dependence of constants and centered example. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0345_v939.md#provenance) | Identification of the common quotient and the precise role of the analytic precedent. |
| [Finding](#finding) | [Coefficient argument](../../claims/Yin_C_G0345_v939.md#proof) | Uniform bound (4), root products, binomial estimate and positive-offset exponential saving. |
| [Finding](#finding) | [Contours](../../claims/Yin_C_G0345_v939.md#contours) | Shift, compact division, (5)–(7), both contour displacements, connectors, normalized tails and choice of constants. |
| [Finding](#finding) | [Arc](../../claims/Yin_C_G0345_v939.md#arc) | Gaussian transform (8), extraction at arbitrary centers and distributional convergence (9). |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0345_v939.md#prediction) | Continuation (10), determination, compactness, reversal, permutation bound and zero mean. |
| [Finding](#finding) | [Finite words](../../claims/Yin_C_G0345_v939.md#finite) | Uniform occurrence, boundary indices and extension by a single translated sequence. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0345_v939.md#application) | Uniform thresholds, the central coefficient, negative-offset limitation and scope of the necessary condition. |
| [Finding](#finding) | [C345 v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Scope of the conditional construction used in v939. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, interval, Laurent variables and reflection defining the polynomial transform. |
| [Finding](#finding) | [Integer inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Exact word, (1), root hypotheses, quotient and locations (2) for the same input. |
| [Finding](#finding) | [Sequence inputs](../../claims/Yin_C_G0345_v938.md#limits) | Simultaneous limits, root law and compact uniform formula (5) only. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G0345_v938.md#proof) | Integral monic division, constant term, distinct interior roots and both real exterior roots. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0345_v938.md#radial) | Both signs, coinciding zeros and both orders of the parameters in (2). |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Polynomial multiplier and reflected Laurent coefficients through (8), including the constant and strict index range. |
| [Finding](#finding) | [Limiting measure](../../claims/Yin_C_G0345_v938.md#law) | Paired factorization, circle potentials, discriminant, finite energies, uniqueness, zero avoidance and compact uniformity. |
| [Finding](#finding) | [Existence question](../../claims/Yin_C_G0345_v938.md#scope) | Quantifiers for the proposed supply of inputs and the scope of its negation. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on the circle for the monomial and sign perturbation with multiplicities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized logarithmic mean for the two linear factors, including unit-circle zeros and the constant case. |
| [Finding](#finding) | [BS11b p. 3](../../literature/pdf/BS11b--arxiv-v2.pdf#page=3) | Right limits and the signs of the two series in (1.5)–(1.7), for comparison. |
| [Finding](#finding) | [BS11b p. 9](../../literature/pdf/BS11b--arxiv-v2.pdf#page=9) | Fixed arc, common bound and past determination in Theorem 2.2. |
| [Finding](#finding) | [BS11b pp. 13–14](../../literature/pdf/BS11b--arxiv-v2.pdf#page=13) | Section 5 finite-alphabet precedent and its single-series scope. |
| [Finding](#finding) | [Sha23 p. 46](../../literature/pdf/Sha23.pdf#page=46) | Theorem 6.22 on each rectangle with holomorphy up to and across its boundary. |
| [Finding](#finding) | [Sha23 p. 70](../../literature/pdf/Sha23.pdf#page=70) | Corollary 7.18 on the common connected continuation domain. |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html) | Theorem 21 and its torus and cyclic cases, Exercise 41 and the one-dimensional Gaussian normalization. |
| [Finding](#finding) | [Tao09 source record](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Prior Gaussian source identification only. |
| [Finding](#finding) | [C589 v1](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Comparison of the scalar Gaussian formula and frequency convention. |
| [Finding](#finding) | [R786 v1](Yin_R_G0786_v1.md#primitive-model-current-independent) | Prior independent coverage of that formula within C589 only. |
| [Finding](#finding) | [L464 v33](../../ledger/Yin_L_G0464_v33.md#stationary-law) | Identification of the same two-branch marginal. |
| [Finding](#finding) | [Marginal potential](../../ledger/Yin_L_G0464_v33.md#marginal) | Comparison of the real potential on the support. |
| [Finding](#finding) | [R1107 v75](Yin_R_G1107_v75.md#stationary-law-review) | Prior independent coverage of that marginal and real potential only. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Comparison of the sign convention for logarithmic energy only. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#sources) | FMT24 sign reference only, with strictness checked directly in v938. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected mathematical objective for the scope comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both unrestricted alternatives for total logarithmic measure, without completion review. |
