---
author: Yin
---

# Independent review of the Mahler bound from a face

## Finding

At 2026-12-28T05:54 UTC I independently checked the full statement and argument of [C954 v1](../../claims/Yin_C_G0954_v1.md#origin) for Sheng Yin.
I was a separate Codex reviewer with no role in the development.
I formed and reported my first findings from the undecided text before consulting the cited results, their assessments or the source records.
The initial SHA-256 was `45AF41792904DDDC769A9FE8D4B35A3AA607BF07C19772942129A35918DC59E7`.
I read (16) under the integral Laurent hypothesis of (14) and asked that it be explicit because rational rescaling changes the measure.
I verified that making this hypothesis explicit in the first sentence of the face section was the sole change to the reviewed text, whose final SHA-256 was `7D2F61A475EE69EB197F5340E37CB61AB9A38FC215CBA0992E69F4B3F0A6DE0D`.

**Conclusion.**
The argument establishes (1)–(16), the stated tests and the finite transfer within their respective hypotheses.
In particular (16) holds for each nonempty proper face of positive width in the chosen integral direction, without a bound on dimension, coefficients or support size.
This is an intermediate result.
It gives no positive-width proper face for a segment and no conclusion for arbitrary one-variable collisions.

### Traces and torsion components

On the torus the symmetric trace is real, so Jensen for the reciprocal quadratic gives the claimed integrand, zero also at both double-root endpoints.
After the Haar change the distinguished vertex coefficient is \(T-c\).
A functional separating an independent point from both ends of that vertex pair exposes an unchanged integral coefficient after a small generic perturbation.
This gives \(H(T)\ge0\), so for a unit vertex coefficient the conditional measure dominates \(\log^+|T-c|\).
The substitution \(|1-e^{i\theta}|=2|\sin(\theta/2)|\) gives the displayed integral, and for larger coefficients the first bound integrates to \(\log|c|\).
For two independent pairs in the trace, the conditioned amplitudes are \(|T-1|\) and \(1\).
Integrating in the variable with larger amplitude gives its log exactly, since the remaining real shift has modulus at most twice that amplitude.
This verifies sharpness directly.

For (3) the radial lower bound on squared modulus and the constant upper bound give dominated convergence at circle roots.
The reflected factor ratio is smallest at \(b=-1\), and replacing the number of factors by the upper width bound weakens the estimate.
At surviving centers the product is nonzero and integral by Galois invariance.
This gives the sign in (4) only after summation.
Almost every translated slice is nonzero at \(1\), and logarithmic integrability on the product torus permits the rotations and integration with the fixed bounded Poisson kernel.
The power map changes \(r\) to \(r^q\), and \(W\log r/2=-Rx/2\).
Jensen in an exposing direction gives a nonnegative difference, so extending its average to all centers costs at most \(1/p\).
Only multiples of \(g\) survive the average of the densities, giving the maximum \(\coth(x/2)\).
This proves (2), with \(p=0\) covered by integrality.
The extra \(b\) reflected factors in (6) contribute at most \((b/g)\log(1+e^{-x})\) beyond \(m(B)\), whose net coefficient is nonpositive.
The edge alone has width \(q(g+b)\), which verifies the uniformity statement for bounded \(R\).

The trace edge has width ratio two and its vanishing restriction leaves exactly the stated torsion product.
A power substitution and a sign rotation preserve the two-pair example with remainder \(-1\).
In the dense square the sum of the \(n-1\) powers at a nonidentity component is \(-1\), including at imprimitive roots.
Every nonzero integral projection moves at least one row or column through \(n-1\) distinct values.
The opposite coefficients agree, and the all-unit choice gives \(K(F_n)=4+(n-1)^2\).
A disappearing component forces a cyclotomic divisor by the primitive coordinate and conjugation, excluding that case for an irreducible of positive measure.
When all restrictions vanish, the product example retains the measure of the other factor.

### The conditional comparison

Over the fraction field coprimality makes the square resultant map injective by the degree bounds.
The successive monic products of linear factors give the asserted triangular action modulo \(E\), also for repeated roots.
This includes \(W=0\), when the resultant is \(A^n\).
Outside the null sets for both end coefficients and the nonzero resultant, each root is nonzero and each specialized polynomial in \(Z\) is nonzero.
The integrals are finite by the leading-coefficient induction from Jensen, which also proves nonnegativity for nonzero integral Laurent inputs by iteration to a vertex.
Empty parameter or integration tuples cause no change.

The nonnegative series for \(B\) and the linear penalty bound each coordinate from above on an objective sublevel.
The logarithmic diagonal divergence and the lower bounds on the other finitely many summands keep each coordinate away from zero.
Counting the diagonal twice in differentiation gives the derivative \(M-f_i\) of the objective.
It is nonnegative at a constrained minimum and zero on free coordinates.
The diagonal yields \(nt_iM\ge1\), and comparison with the nearest \(z_i\) bounds the full density by \(4M\).
The ratio of dilated Poisson kernels is minimized at angle zero and is at least \(1/a\) for \(1\le a\le2\).
The free coordinates have weight at least \(S-Y_0\), which gives (9) by integration along this dilation.

In (11) the total error from (10) is at most \((S-Y_0)/2\).
In (12) the disk comparison follows from the squared-modulus difference \((1-|\omega|^2)(1-|\beta_i|^2)\).
The reversed polynomial of degree bound \(W\) pays exactly \(W\log|\beta_i|\) outside the disk even if the actual degree drops.
After integration the leading coefficient in the resultant cancels against the Jensen sum, giving (13).
Combining the inequalities leaves \(M/2-1-(R+1)/2=M/4\) times \(S\), hence at least \(1/4\).
At this point the radii have disappeared, and the identity for \(Y_0\) eliminates the root choices before integration.
The discarded terms on the left are \(-M(m(a)+m(b))/2-m(D)/n\), all nonpositive.
This proves (7), and under the pointwise majorization \(I=m(A)-m(E)\) gives (8).

### Projections and transfer

Localization preserves a rationally irreducible Laurent polynomial of projected dimension at least two as a nonunit irreducible.
A common nonzero root of its coefficient polynomials in the primitive edge character would give their common minimal polynomial and a nontrivial complementary factor.
The power and shear substitution preserves Haar measure and distinguishes exponents.
An exposing functional annihilates the edge character, so the projected edge polynomial gives the lower conditional bound after the shear.
At each root of that polynomial the remaining shear is invertible, excluding common roots with \(A\).
Thus (8) applies with \(\deg_T E=u\cdot e\) and \(T\)-width \(W_u\) for \(A\).
Summing increments along any path between opposite extrema gives (15), including paths with decreasing steps.
For (16) the two retained basis vectors span the image lattice even when it is a proper sublattice of \(\mathbb Z^2\).
The image face is an edge with its exact first-coordinate width.
A subsequence with relative widths bounded below would contradict convergence to zero, proving the uniform assertion.

For the transfer the zero difference pads shorter sums, preserving individual coefficients and every retained constant term.
After normalization the coefficient length is at most \(k\).
The logarithmic tail is at most \((1+k^2/\eta)/(2(N+1))\), and the one-variable regularization cost is at most \(24k^2\eta^{1/(4(k-1))}\).
Each is at most \(\delta/2\).
The finite forbidden set can be separated by successive integer powers for each input.
The stated diagonal gives \(-1\), so positivity need not survive a collision.

### Sources and limits

I checked the cited comparison statements at their indicated uses and the direct arguments for integrability, face extraction and finite transfer.
The earlier kernels and compression take the target as input and supply context only.
I used the recorded source inspections for Jensen with boundary zeros, Gauss over a unique factorization domain and BGMP24 Proposition 4.10.
The latter applies to the normalized specialized polynomial with the one-dimensional identity matrix, infinite relation length and \(\alpha=1/2\).
The questioned later optimization is unused.
I found no unresolved source issue for these applications.
I did not re-audit the original source proofs, the full chains behind comparison results, development history or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0954_v1.md#origin) | Mathematical scope and prescribed-target comparisons. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0954_v1.md#trace) | Excursion integral, independent directions, sharp constant and comparisons. |
| [Finding](#finding) | [Edge](../../claims/Yin_C_G0954_v1.md#edge) | Survival proportion, all positive parameters and factor exceptions. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G0954_v1.md#smoothing) | Poisson means, Galois product, averaged density and (2)–(5). |
| [Finding](#finding) | [Divisor](../../claims/Yin_C_G0954_v1.md#divisor) | Full survival, reflected factors and (6). |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0954_v1.md#controls) | Trace and dense examples, vanished components and bounded ratios. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0954_v1.md#comparison) | Coprime inputs, conditional positive part, resultant and (7)–(8). |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0954_v1.md#radii) | Existence, constrained derivatives, density and dilation in (9). |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0954_v1.md#averages) | Reflections, (10)–(13), integration and constants. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0954_v1.md#width) | Projected factors, substitution, path and polygon bounds (14)–(15). |
| [Finding](#finding) | [Face](../../claims/Yin_C_G0954_v1.md#face) | Integral hypothesis, image lattice, (16) and uniform consequence. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0954_v1.md#transfer) | Input-dependent separation, cost, existence and limits. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the stated research question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Original one-variable scope and measure normalization only. |
| [Finding](#finding) | [Rational kernel](../../claims/Yin_C_G0949_v2.md#rational) | Prescribed target in the rational construction. |
| [Finding](#finding) | [Integral kernel](../../claims/Yin_C_G0949_v4.md#realization) | Prescribed target in the embedding constraints. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0951_v1.md#assembly) | Target roots used to build the isometry. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary roots after clearing monomials. |
| [Finding](#finding) | [Face inequality](../../claims/Yin_C_G0901_v78.md#faces) | Leading coefficient estimate and symmetry obstruction. |
| [Finding](#finding) | [Three pairs](../../claims/Yin_C_G0901_v61.md#statement) | Independent pairs with zero shift and the transfer parameters. |
| [Finding](#finding) | [Partial degree](../../claims/Yin_C_G0345_v156.md#statement) | Monic degree-two gap in the independent trace variable. |
| [Finding](#finding) | [Integrability](../../claims/Yin_C_G0345_v156.md#grid) | Jensen induction for nonzero Laurent polynomials. |
| [Finding](#finding) | [Two pairs](../../claims/Yin_C_G0901_v69.md#statement) | Constant unit remainder after the power map. |
| [Finding](#finding) | [Projected support](../../claims/Yin_C_G0345_v338.md#statement) | Number of occupied powers in every nonzero projection. |
| [Finding](#finding) | [Directional estimate](../../claims/Yin_C_G0345_v542.md#statement) | Effective term count for the dense family. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Primitive products and passage to the fraction field. |
| [Finding](#finding) | [Finite transfer](../../claims/Yin_C_G0901_v61.md#transfer) | General Laurent input, constant coefficients and truncation. |
| [Finding](#finding) | [Regularization](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Proposition 4.10 for the one-variable identity map. |
