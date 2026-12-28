---
author: Yin
---

# Independent review of relative widths after specialization at prescribed radii

<a id="finding"></a>
## Finding on the two specialization tests

At 2026-12-28T06:01 UTC I independently reviewed the full statement and argument of [C954 v2](../../claims/Yin_C_G0954_v2.md#origin) for Sheng Yin.
The undecided text had SHA-256 `CEEAAA952CC7302FCE64BA738A289069572A43B65775CAA8B647143653F2720D`.
I was a separate Codex reviewer with no role in proof development.
I formed and reported my initial findings from the fixed text and the relevant mathematical passages of its inputs before consulting prior assessments, reviews or source inspections.
I received no development discussion or author defense.

The proof establishes (1)–(3) and their stated consequences, allowing the formula, dimensions, profiles and directions to vary.
The width estimate requires preservation of the projected polytopes of the contributing factors.
The logarithmic test dispenses with this condition at the stated degree-dependent rate.
Both are obstructions to constructions, and the unrestricted one-variable problem remains open.

### Averages and preservation of vertices

For each reciprocal record the two roots in a pair contribute \(r_i\) in total, including zero on the circle.
Replacing the pairs by formal inverse pairs gives integral Laurent coefficients and preserves inversion symmetry.
The argument treats control at independent phases as an additional hypothesis.

Rescaling a nonzero Laurent polynomial by positive radii preserves its support.
The zero-fiber exceptions are null by induction on a nonzero coefficient, and Jensen's lower bound by an extreme coefficient controls the negative part by induction since the positive part is bounded.
This proves joint integrability and justifies the iterated averages, including empty tuples.
The same upper bound makes the exponential moment finite, and its integrand is positive off the null set.

Along an integral direction the added Laurent polynomial in one variable is nonzero for almost every choice of the other phases, as evaluation at one already suffices there.
Clearing its lowest power adds a linear term to Jensen's root formula, with circle roots allowed.
The resulting directional mean is convex and its coordinate slopes lie between the corresponding extreme exponents even if some terms cancel.
The coordinate bounds give continuity by changing one coordinate at a time, so approximation by rational directions proves convexity everywhere.
An exposed integral coefficient gives \(M(0)\ge0\), proving (1) for every finite positive weighted family of barycenter zero.
Inversion and permutation preserve Haar probability and transport both means as claimed.
The monomial substitution case applies these arguments anew to the nonzero polynomial in the remaining independent variables.

Jensen at a projected vertex and orthogonality bound the weighted sums of squared coefficients at each profile.
In Hölder's inequality the product of their exponential weights for each exponent \(b\) is \(\exp(2b\cdot\sum_j\lambda_js_j)=1\).
Thus the nonzero integral coefficient vector has squared norm one when \(B_*<2\).
At unit radius \(U-1\) has logarithmic measure zero by Jensen and second moment two by orthogonality, yet vanishes at one.
The exposing cone of a vertex has interior, so one can avoid all tie hyperplanes of the other factors.
Their selected coefficients multiply to a Laurent unit, forcing every selected coefficient to be a unit.
No projected vertex can then disappear at any input in \((\mathbb C^\times)^g\).

### Proper faces and multiplicity

The normalized geometric factors of the rational irreducible \(F\) have a single Galois orbit because an orbit product and its complementary quotient descend to the rationals.
Conjugation preserves support, hence every such factor has the same normalized polytope and every proper exposing functional for \(F\) is nonconstant on it.
Each retained occurrence contains one such factor after specialization, so its projected polytope has dimension at least two and its lifted exposed face is proper.
The occurrence has positive output width in some direction and is primitive over the integers by irreducibility, so Gauss's lemma gives rational irreducibility as required in (16).

Removing only occurrences geometrically coprime to \(F\) preserves the full divisibility by \(F^k\).
The product of initial forms is nonzero, so the exposed widths of the specialized product add and total at least \(kW_u(Q)\).
The full widths sum to \(W_u(N_X(K))\) by the preservation hypothesis.
Zero full widths have zero face width and can be omitted from this weighted average.
Consequently one occurrence has \(q_i/w_i\ge x=kW_u(Q)/W_u(N_X(K))>0\).
Applying (16) to that integral occurrence and using additivity and nonnegativity on the generic factors gives \(\delta\ge x/(32(1+3x))\ge x/128\) since \(x\le1\).
This proves (2) and the stated loss for a face of relative width at least \(\rho>0\).
For a pure power output the omitted product specializes to a unit, giving the asserted equality of full widths.
Extra geometrically coprime factors leave \(K\) unchanged up to units.

### The rate in the logarithmic test

For any input width \(1\le R\le D\), the nonmonic lower bound \(c_R\) is at least the threshold in (3).
In its proof the torsion exclusion is for each fixed hypersurface, and the orbit over the maximal abelian extension contributes \(D_{\rm ab}\) roots of equal height in the same fiber.
By the Gauss norm and the product formula the mean log modulus of the leading coefficient dominates the finite-place contribution.
The continuous majorants \(\max(\log|H|,-N)\) decrease to the logarithm in the grid argument, bounding the grid limsup from above by the torus integral.
These steps retain the exponent \(48\) and denominator constant \(2\exp(16384)\) independently of the number of variables.

By (1) and strict inequality in (3), each rational irreducible factor of positive input width is therefore cyclotomic in a monomial up to a unit.
Such a factor specializes to a nonzero scalar or a product of binomials up to a unit, since the total output is nonzero.
Every geometric divisor of one of these binomials has support dimension at most one by width additivity in directions annihilating the segment.
Thus all geometric factors of a rational irreducible of dimension at least two must divide the input-independent part, and the quotient descends to the rationals.
If \(\delta=0\) the same exclusion works for every output coordinate of positive width with its own finite threshold.

The two opposite displacements at each input coordinate expose integral extreme coefficients of nonnegative logarithmic measure.
Adding the two Jensen bounds gives \(\mu(b_+-b_-)\le2\epsilon(\mu)\), so \(D\le\max(1,2\epsilon(\mu)/\mu)\) including the zero-width convention.
Hence \(\log(3D)=O(\log(1/\mu))\) and the assumed rate forces \(\delta(\log(3D))^{48}\to0\) for any selected two-point profile.
No second moment is needed here.

### Applicability and limits

I checked the use of (16) against the projection and resultant argument and compared the applicable independent findings for (16) and the nonmonic partial-degree bound after my initial report.
The recorded primary-source inspections support Jensen with boundary zeros, Gauss's lemma, the reciprocal tail, Delsinne's one-coordinate estimate and finiteness of maximal torsion translates at the scopes below.
The Ronkin function with the output log radii fixed at zero has the normalization recorded in PR04b, and the proof here derives convexity directly.
I found no unresolved source issue for these uses.

The earlier universal test concerns a monic one-variable output with a degree restriction.
The present zero-measure conclusion concerns factors of support dimension at least two and imposes no such degree restriction.
The rotation comparisons require further small values on the same pair, and the sparse projection comparison retains the unrestricted base content.
I checked these comparisons at their stated interfaces only.
I did not re-audit the original source proofs, the complete proofs behind the comparisons, development history or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0954_v2.md#origin) | Reciprocal tail, formal coefficients, additional phase hypothesis and both targets. |
| [Finding](#finding) | [Means](../../claims/Yin_C_G0954_v2.md#means) | Integrability, convexity, (1), finite profiles, symmetries and substitutions. |
| [Finding](#finding) | [Vertices](../../claims/Yin_C_G0954_v2.md#vertices) | Moment threshold, endpoint example and preservation for every integral factor. |
| [Finding](#finding) | [Face](../../claims/Yin_C_G0954_v2.md#face) | All stated specializations, geometric multiplicities, lifted proper faces, (2) and relative loss. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0954_v2.md#degree) | Strict threshold (3), specialization, zero-measure case and two-point rate. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0954_v2.md#scope) | Comparisons and limits on implications for records. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Original quantifiers and normalization only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Monicity, strict minimality, reciprocity, even degree and pairing on the shrinking tail. |
| [Finding](#finding) | [Projected edges](../../claims/Yin_C_G0954_v1.md#width) | Projected dimension, localization, retained parameters and reduction to (8). |
| [Finding](#finding) | [Proper faces](../../claims/Yin_C_G0954_v1.md#face) | Integral irreducibles, image lattice, exact width ratio and constant in (16). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0954_v1.md#comparison) | Resultant and conditional majorization in (7)–(8). |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0954_v1.md#radii) | Density bound and constrained minimization used in (9). |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0954_v1.md#averages) | Integrated comparison and constants in the input to (14). |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0901_v78.md#faces) | Jensen in a primitive exposing direction for nonzero complex fibers. |
| [Finding](#finding) | [Partial degree](../../claims/Yin_C_G0345_v156.md#statement) | Nonmonic alternative for every positive distinguished width. |
| [Finding](#finding) | [Relative degree](../../claims/Yin_C_G0345_v156.md#trace) | One-coordinate constants in (3) of that input. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0345_v156.md#grid) | Logarithmic integrability, relative orbit, finite places and truncation. |
| [Finding](#finding) | [Horizontal components](../../claims/Yin_C_G0345_v156.md#horizontal) | Torsion exclusion, cyclotomic factors and residual base content. |
| [Finding](#finding) | [Universal formulas](../../ledger/Yin_L_G0501_v1.md#universal) | Unit phases, monic output, original degree restriction and difference of targets. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Same polynomial pair and cost of the two rotated products. |
| [Finding](#finding) | [Five values](../../claims/Yin_C_G0345_v1018.md#rotations) | Additional regions in (8) on the same pair. |
| [Finding](#finding) | [Sparse projection](../../claims/Yin_C_G0345_v338.md#statement) | Bounded number of occupied powers and unrestricted base factor. |
| [Finding](#finding) | [Face review](Yin_R_G2437_v1.md#finding) | Prior independent coverage of the comparison, projection and integral (16). |
| [Finding](#finding) | [Fiber review](Yin_R_G0562_v156.md#monic-fiber-mahler-gap) | Prior independent coverage of the grid and nonmonic alternative. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, logarithm and zero convention. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm and absolute height normalization. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the tail argument. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after monomial normalization, including boundary zeros. |
| [Finding](#finding) | [Ronkin function](../literature/PR04b/readme.md#ronkin) | Section 2, equation (1), terminology and normalization only. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Primitive products and passage to the rational Laurent ring. |
| [Finding](#finding) | [Delsinne](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6 for one nontorsion coordinate and the printed constant. |
| [Finding](#finding) | [Bilu](../literature/Bil97/Yin_U001.md#bil97-u001) | Theorem 5.1 for each fixed nontorsion hypersurface. |
