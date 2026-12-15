---
author: Yin
---

# Independent review of power relations and exterior roots of the aligned products

<a id="finding"></a>
## Power separation and the exterior estimates hold

At 2026-12-15T07:00 UTC I found the full [statement](../../claims/Yin_C_G0345_v931.md#statement) and the [bounded-measure conclusions](../../claims/Yin_C_G0345_v931.md#bounded) mathematically supported, with one citation qualification at line 466.
I checked the argument through (14), both directions of (1), the field equalities and the final degree and independence consequences.
The thresholds in (1)–(3) are absolute.
The conclusions concerning alternating blocks, relative degree and joint independence use a threshold depending only on \(C\).

I was the separate reviewing agent for Yin, outside all development and repair of this proof.
I received the fixed input, questions and Task constraints without collaborator dialogue, author defenses or a prior verdict.
Before inspecting C345 v931 I verified the working file's SHA-256 as `E7373CBD56A414F8FFD2C603B41A0C1A26C143AD1425B96989B124C08DDEADBF`.
This finding covers that text before any decision append.
I formed my first mathematical findings from the candidate, its necessary arguments and source statements before consulting earlier project review conclusions.
I then compared the selected dependency evidence and checked the original passages specified below.
I found no local `mathematics/erratum.md`.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### The orbit estimates and contact with the grid

The rounding in v928 agrees with v901 (13), including ties.
Even slow multiplicities give monic reciprocal factors with constant term one, and \(D_U-D_V=2n(n^{59}-1)\) leaves a positive integral delay after the slow degree correction.
Thus the parent is monic reciprocal and all its roots are units.
Averaging over the embeddings of a common field gives uniform conjugate marginals with \(E r_+=E r_-=\mu/d\), including before reciprocity of \(Q\) is known.

I checked the inputs to (5)–(6) against v928 and its independent review R1806.
The text of v928 before the assessment, ending with one newline, reproduces the digest in R1806.
For v901 I checked the current construction, grid and estimates directly without assuming identity with the earlier working bytes in R1490.
The house bound applies to both radial signs by parent inversion.
The square bound of C855 v2 applies at the original degree by ordinary norm descent, giving \(1/10\le d^2\max |r|^2\) and hence the stated lower bound for \(d\).
It assumes no power-field conclusion about this \(Q\).

The signed Möbius weights in the slow quotient give \(\mathcal F_n-1\).
In v928 the regularized log error is controlled on both sides by the upper pointwise bound and the nonnegative mean from the integral norm.
Squaring the truncated difference uses frequencies through \(2n^{22}\), where the full discriminant estimate gives \(O(n^{-8})\) per nonconstant moment.
The absolute coefficient sum of the square is \(O(n^2\log^4 n)\), consistent with the error in (6) after taking the square root.
The disjoint fast grids control the larger binomial correction when \(|r|<1/M\), and both corrections are bounded termwise otherwise.
For the upper resultant bound the exceptional row \(i=n/2\) contributes at most \(2u_{n/2}h+\log 2\).
Removing common roots with \(B\) first costs \(O(n^{14})\), and the other retained rows cost \(O((n^{35}\log n+n^4)/d)=o(1)\) in total.
This gives the two-sided height estimate with the stated normalization since \(2u_{n/2}/D_U=O(1/n)\).
The proof uses the complete integer minimum, its discriminant and nonzero norms, and divisibility in the specified parent.
The low frequencies alone would not give these arithmetic inputs.

The negative-part comparison gives \(E\min(1,\mathcal F_n)=O(n^{-1/2})\).
Discarding an error above \(n^{-2}\) in the slow logarithm costs \(O(n^{-1}\log^2 n)\).
On the retained set \(L<0\), hence \(M|r|\ll n\log n\) and \(D_U r_+\ll n^2\log n\).
The tolerance \(K n^{-2}=n^{18}\) thus suffices in (7).
One binomial has modulus at most \(\exp(-K/(2n))\).
This places \(-\alpha^p\) in the logarithm branch at one, and exponentiating gives the asserted nearby zero within \(\exp(-K/(3n))\).
For \(1\le k\le n^{13}\) the mean of \(\log^-|1-\alpha^k|\) is at most \(\log 2+kh(x)=O(1)\).
A contact of order dividing \(k\) costs at least \(K/(4n)\) in that logarithm, so all such exclusions together cost \(O(n^{-6})\) in probability.

The order now exceeds \(n^{13}\), whereas a slow zero has order at most \(n^{13}\) and a shared \(U\)-node has order dividing \(4|i-j|\) for two distinct indices.
Parity excludes a common zero with \(V\).
The denominators at most \(8M\) give separation \(\gg M^{-2}\) between distinct zeros.
Every other fast factor in \(U\) has value \(\gg M^{-1}\) at \(\zeta\), with change \(O(M|\alpha-\zeta|)=o(M^{-1})\).
The selected factor has modulus \(p|\alpha-\zeta|(1+o(1))\).
The total logarithmic correction is \(O(n\log n)\), giving (2) and uniqueness of the grid point.

### Exact circle roots and both counts

After the simple factor is removed, the logarithmic derivative on the larger disk is bounded by the combined degree times \(O(M^2)\), hence by \(O(n^{181})\).
The diameter times this bound tends to zero.
Since \(H(\alpha)=\alpha-\zeta\), the modulus comparison gives \(\sup |H'|=o(1)\).
Convexity then gives uniqueness of a solution in the disk.
The reflected root has distance \(|\alpha-\zeta|/|\alpha|\) from the same center, so it coincides with \(\alpha\).
This gives the upper count and at least one circle conjugate per factor.
Conjugation supplies its inverse, irreducibility gives invariance under inversion, and exclusion of \(\pm1\) pairs every root and forces constant term one.

For the lower count the indicator of \(r>0\) leaves exactly \((D_U-D_V-\ell)h\) on the left before division by \(K\).
On the right the kernel contributes at most \(nJ/d\) after division, with the original orbit denominator throughout.
Thus
\[
 \frac{1+O(n^{-1/2})}{2n}
 \le nJ/d+O(n^{-3}\log^2 n+n^{-19}\log n).
\]
The additive error on the right is \(o(n^{-3/2})\), proving the lower side of (3) with an absolute constant.

### Arbitrary powers and the equal-index comparison

Inverting as in (8) preserves the hypotheses, and dividing out a common exponent preserves torsion.
For \(qu+pv=1\) the unit \(x^u y^v\) has \(q\)-th and \(p\)-th powers \(x\xi^{-v}\) and \(y\xi^u\).
It is nontorsion and cannot have degree one.
Voutier's Corollary 2 at its own degree, bounded above by \(f\), gives \(p,q\ll f\log^3(3f)\).
For \(n\le m\le n^2\), \(f\ll n^{183}\), and \(\varphi(w)\le f\) gives \(w\le2 f^2\), including \(w=1\).
The two grid orders contribute \(O(n^{180})\) in product.
Thus the torsion side has order \(O(n^{546})\), while \(|p\theta-q\psi|\ll n^{183}\log^3 n\,e^{-n^{19}/3}\).
The latter is smaller than the nontrivial chord spacing and tends to zero, forcing equality of the real angles after multiplication.
Neither displacement vanishes.
The ratio of their absolute values is \(q/p\), giving the sign of the logarithm in line 268 and the uniform error in (10).
The sum of the two exceptional proportions bounds their union under the common embedding measure, regardless of dependence.

For \(m=n\), (10) bounds the kernel difference by \(O(n^{-2})\).
Multiplying by \(n(1-\cos t)(1-\cos s)\) gives \(W=O(n^{-1})\) there, and boundedness elsewhere gives (11).
I checked the expansion by first writing
\[
 W\cos t=\cos^2t-\cos t\cos s-\cos t\cos nt+\cos t\cos ns
              +\cos t\cos nt\cos s-\cos^2t\cos ns .
\]
This gives constant \(1/2\), coefficient \(-1/2\) at each of \(C_{1,\pm1}\), four terms \(C_{n\pm1,\pm1}/4\), and the last two terms \(-C_{0,n}/2-\sum_{\pm} C_{2,\pm n}/4\), with the other frequencies as displayed.
All nonconstant pure powers are nontorsion.
For mixed torsion one needs \(|k|h(x)=|l|h(y)\), so the ratio \(1+O(n^{-1/2})\) excludes every remaining unequal absolute frequency pair for large \(n\).

For each nontorsion monomial the height is \(O(n^{-40})\) and its degree \(e_z\le f\ll n^{122}\) satisfies \(e_z\gg n^{40}/\log^3 n\) by Voutier.
The smoothed discriminant sum uses its \(e_z\) distinct conjugates once each.
The ordered off-diagonal radial cost divided by \(e_z^2\) is \(2(1-1/e_z)h(z)\), the smoothing cost is \(O(1/e_z)\), and the diagonal adds at most \(\log(e_z)/e_z\).
The series converges absolutely for the chosen \(\rho<1\).
Taking the first term, then restoring phases at cost at most \(2h(z)\), gives (12) even if the monomial generates a proper subfield.
This verifies the adaptation of C901 v36 without any Gaussian field assumption.

The expansion of \(W\cos t\) has a bounded number of terms.
Removing the nontorsion terms by (12) in (11) gives \(E C_{1,1}+E C_{1,-1}=1+O(n^{-1/2})\), as in (13).
At most one of \(xy\) and \(x/y\) can be torsion since their product is \(x^2\).
For a nonidentity torsion value \(\eta\), the geometric mean of \(|1-\sigma\eta|^2\) is at least one by the integral norm, so \(E\Re(\sigma\eta)\le1/2\).
This forces \(xy=1\) or \(x/y=1\).
Returning to the original roots, nontorsion gives exactly \(a=b\) for inverses and \(a=-b\) for equal roots.
Both give product one.
Distinct conjugates consequently have nontorsion quotient and remain distinct under every nonzero power, proving the field equality by degree.

### Different parents

Only now is the upper restriction on \(m\) removed.
Raising the original relation to its torsion order and using the single-parent field equality twice gives equal root fields.
For \(m>n\), (5) now gives \(m^{38}\ll n^{61}\) eventually, hence \(m\le n^2\) and (10) applies without circularity.
The first two marginal moments give the tail bound \((1/2+4/9)/(3/4+2/3)^2=8/17\) up to \(O(n^{-8})\).
After both exclusions and both contact losses, probability at least \(1/17-O(n^{-1/2})\) remains.
There the kernels are at most \(8/n\) and \(8/m\).
The least even spacing gives the lower bound \(m^{20}-8m^{19}-(m-2)^{20}=32m^{19}+O(m^{18})\), incompatible with (10).
Symmetry covers the opposite ordering.
No bound on the original exponent sizes or on either total measure entered this proof.

### Alternating blocks and the exterior product

For \(0<\mu\le C\), compression leaves degree \(d\) since all quotient classes are singletons.
Reciprocity and (1) make the labels exactly inverse pairs.
I traced v270 through the uniform block estimates and the primitive alternatives.
For two distinct labels in a block of size \(B_Q\), the absolute joint degree is at most \(2dB_Q\).
Amoroso and David's rank-two exponent is \(2(3(3!)^2-2)=212\).
The lattice rank bound permits the growing number of independent roots in v264.
For \(k\) such roots the relative joint degree is at most \(2^k u_Q\) times the induced block group order.
The stated choice of \(k\) keeps both \(\log c_2(k)\) and \(\kappa_2(k)\) in Delsinne's inequality below \((\log d)^{1/3}\), forcing superpolynomial group order.
The ordinary pair and the binary quartet exclude the short orbits and affine cases used in the primitive reduction.
The separate review of v269 covers the classical exclusions left to it by the review of v270, including the graph pairs and both even-characteristic refinement actions.
For the remaining natural actions the derived block kernel projects onto every alternating factor.
The diagonal argument uses the identification of natural point stabilizers by three-cycle supports for \(B_Q\ge9\).
A diagonal linkage would give a block of equal point stabilizers of size between two and \(u_Q\), below the uniform block bound.
In the rank argument a three-cycle away from a projective frame excludes intermediate rank in the configuration or its dual.
The perfect lift fixes the other blocks, forcing constant absolute coefficients on each block of any relation.
These inputs apply to the actual labels here.

We have \(B_Q=d/(2u_Q)\) and \(J/B_Q\ll_C n^{-1/2}(\log n)^{212}=o(1)\), so no block is full.
Each exterior root occupies its own label.
Their product is real by conjugation and differs from \(\delta_Q\) by at most a sign.
Any different subset of cardinality \(J\) strictly lowers the product modulus, proving the stabilizer equality.
Restriction over \(F\) gives the commutator subgroup, whose label image contains the perfect alternating product.
Its independent subset orbits survive projection even when lifts interchange representatives.
A transposition inside the target subset or its complement corrects parity since \(B_Q\ge9\).
Blocks with \(j_i=0\) contribute one and each other binomial is at least \((B_Q/j_i)^{j_i}\ge (B_Q/J)^{j_i}\).
The occupancy bound gives \(B_Q/J\ge n^{1/4}\) eventually, and (3) gives \(J\ge d/(4n^2)\).
Thus \(\log[F(\delta_Q):F]\ge J\log(B_Q/J)\ge d\log n/(16n^2)\) eventually in terms of \(C\).
By (5) this lower bound dominates \(\log d\), so the product lies outside every individual root field.

### Joint independence and limits

In a putative nonzero relation take just the participating factors.
By (1) any dependence between conjugates from two of them would identify their irreducible polynomials, since each factor is reciprocal.
Apply v279, part 1, with \(M=C,\ N=1\) only to those with maximal block size \(b_*\).
Then \(\min B_Q=b_*>\max u_Q\) within this group, and the degree threshold is independent of its cardinality.
The two-field alternative in v278 excludes containment by the cross-factor hypothesis and this strict inequality.
The pair projections and simple-group product argument in v279 therefore supply the full normal product, including when several factors have equal block size.

For the other factors both permutation degrees in each wreath product are below \(b_*\).
Filtering the block image and the within-block kernel separately bounds every composition factor order by \((b_*-1)!<|A_{b_*}|\), also on the intersection field.
A nontrivial image of the normal product would contribute \(A_{b_*}\) as a composition factor there.
Galois restriction over the intersection thus allows a supported three-cycle fixing the smaller fields, including when their compositum is rational.
Squaring a lift fixes every root on a fixed pair and still cycles the three moved pairs.
The difference of the signed exponent vectors gives a torsion relation supported on at most three labels in one factor.
It vanishes by the omission conclusion of v270 since \(b_*\ge9\).
Absolute coefficients are constant on every triple, hence zero on each maximal block by its unoccupied label.
This contradicts participation and proves independence for arbitrary finite families.
Clearing denominators and exponentiating a rational relation among the totals now gives only a torsion sign on disjoint nonempty exterior sets.
All coefficients must vanish.

Write \(d_{\min}(n)\) for the least degree among the nontorsion factors, which exist eventually by the positive parent measure.
Uniformly \(\mu=(d/(2n^{41}))(1+O(n^{-1/2}))\).
The exact negation of a shrinking selection along unbounded even indices is \(d_{\min}(n)\ge c n^{41}\) eventually for some \(c>0\).
Excluding even a bounded-measure subsequence would require \(d_{\min}(n)/n^{41}\to\infty\).
The lower bound in v929 still allows the ratio to tend to zero.
Neither alternative for these degrees is decided here.
A shrinking selection would answer G0001, while excluding this construction would leave the unrestricted problem open.

### Source qualification

I checked the cited editions of Voutier and Bell directly for Corollary 2 and the cyclotomic degree formula.
Both apply at the individual degrees used above.
I accepted the external results at their recorded statement and applicability scopes without a new audit of the original proofs.
The earlier arguments in v801 and v538 supply methods whose hypotheses for these parents were checked here.
The fixed curve of v251 and the critical sections of v527 supply no separation premise.

Line 466 of v931 attributes the root formula to Den09, §1, pp. 1–2.
I checked those pages and Smy08, pp. 322–323, in the retained originals.
Den09 gives the probability integral, integrability and a reference to Jensen's formula.
The linked source unit gives the resulting root formula, which is explicit in Smy08 (1)–(2).
Smy08 (3)–(5) gives the height normalization used throughout.
The attribution at line 466 should distinguish the printed formula from the deduction in the unit.
The disputed height sentence in Den09 is unused.
This is a citation qualification only, with no unresolved mathematical input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation and contact](../../claims/Yin_C_G0345_v931.md#statement) | All large even indices, arbitrary nonzero exponents, both directions, power fields, (2), reciprocity and (3). |
| [Finding](#finding) | [Bounded total measure](../../claims/Yin_C_G0345_v931.md#bounded) | Equation (4), absolute constant after the threshold, finite collections and rational independence. |
| [Finding](#finding) | [Scope of the deduction](../../claims/Yin_C_G0345_v931.md#provenance) | Project origins, earlier comparisons and the two adapted arguments. |
| [Finding](#finding) | [Full orbits](../../claims/Yin_C_G0345_v931.md#orbit) | Units, marginal multiplicities, (5)–(6), both radial coefficients and complete arithmetic inputs. |
| [Finding](#finding) | [Simple zeros](../../claims/Yin_C_G0345_v931.md#contact) | Discarded proportions, logarithm branch, order cutoff, grid spacing, linearization and (7). |
| [Finding](#finding) | [Circle and exterior count](../../claims/Yin_C_G0345_v931.md#circle) | Logarithmic derivative on the enlarged disk, reflection, reciprocal factors and both sides of (3). |
| [Finding](#finding) | [Power comparison](../../claims/Yin_C_G0345_v931.md#powers) | Signs, primitive exponents, Bézout unit, degree bounds, torsion spacing, real angles and (8)–(10). |
| [Finding](#finding) | [One parent](../../claims/Yin_C_G0345_v931.md#characters) | All terms and signs in the expansion, monomial discriminants, torsion cases, (11)–(13) and degree preservation. |
| [Finding](#finding) | [Two parents](../../claims/Yin_C_G0345_v931.md#different) | Order of the degree reduction, joint contact probability, minimal spacing and uniform contradiction. |
| [Finding](#finding) | [Exterior product](../../claims/Yin_C_G0345_v931.md#degree) | Single-root classes, occupancy, (14), stabilizer, commutator orbit, subset count and (4). |
| [Finding](#finding) | [Several factors](../../claims/Yin_C_G0345_v931.md#independence) | Maximal blocks, intersection quotient, signed lifts, omissions, uniformity and exponentiation. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0345_v931.md#limits) | Line 466 qualification, actual height inputs, remaining degree scales and exclusion from root fields. |
| [Finding](#finding) | [Aligned polynomial](../../claims/Yin_C_G0345_v901.md#construction) | Equation (13), ties, parity, multiplicities, degrees, delay and the measure and house in (14). |
| [Finding](#finding) | [Fast grids](../../claims/Yin_C_G0345_v901.md#circle-roots) | Denominators, coincident nodes and spacing of distinct points only. |
| [Finding](#finding) | [Factor hypotheses](../../claims/Yin_C_G0345_v928.md#statement) | Same rounding, all monic nontorsion factors, total measure, absolute height and degree ranges. |
| [Finding](#finding) | [Selected factor estimates](../../claims/Yin_C_G0345_v928.md#decision-factorwise-aligned-profile) | Adopted version and R1806 evidence for the inputs to (5)–(6). |
| [Finding](#finding) | [Degree, phases and norms](../../claims/Yin_C_G0345_v928.md#orbit) | Equations (3)–(6), both radial signs, degree bounds, first two frequencies and the full discriminant calculation. |
| [Finding](#finding) | [Slow logarithm](../../claims/Yin_C_G0345_v928.md#transfer) | Mean absolute error (7), regularization, negative part (9) and the shared main term. |
| [Finding](#finding) | [Fast logarithms](../../claims/Yin_C_G0345_v928.md#fast) | Pointwise comparison (12)–(13) and mean lower estimate (14) at the same roots. |
| [Finding](#finding) | [Upper resultant](../../claims/Yin_C_G0345_v928.md#resultant) | Exceptional row, removal of common roots, integral remaining factors and (15)–(17). |
| [Finding](#finding) | [Height asymptotic](../../claims/Yin_C_G0345_v928.md#comparison) | Uniform squeeze for (1) with original degree and the error in (5). |
| [Finding](#finding) | [Selections](../../claims/Yin_C_G0345_v928.md#tests) | Only the equivalents for bounded and shrinking measure, with the least degree. |
| [Finding](#finding) | [Gaussian parameters](../../claims/Yin_C_G0901_v36.md#statement) | Original quadratic norm-one setting, for comparison with the full-orbit calculation only. |
| [Finding](#finding) | [Discriminant inequality](../../claims/Yin_C_G0901_v36.md#arch) | Equation (2), ordered pairs, smoothing and diagonal term adapted to each full integral orbit. |
| [Finding](#finding) | [Class products and blocks](../../claims/Yin_C_G0345_v264.md#labels) | Compression, multiplicative labels, inverse pairs, block definition and primitivity. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Fixed positive measure ceiling, large compressed degree, independent alternating groups and omission rule. |
| [Finding](#finding) | [Selected block theorem](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Adoption and division of coverage between the block and classical-action reviews. |
| [Finding](#finding) | [Minimal blocks](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, independent actions, natural stabilizers, exclusion of diagonal links and minimal normality. |
| [Finding](#finding) | [Abelian base](../../claims/Yin_C_G0345_v270.md#degree) | Restriction to the commutator and projection onto the perfect alternating product. |
| [Finding](#finding) | [Signed relations](../../claims/Yin_C_G0345_v270.md#rank) | Dual configurations, frame, perfect lifts and omission in every block. |
| [Finding](#finding) | [Compositum theorem](../../claims/Yin_C_G0345_v279.md#statement) | Part 1 for the maximal subfamily with \(M=C,\ N=1\) and a cardinality-independent degree threshold. |
| [Finding](#finding) | [Independent factors](../../claims/Yin_C_G0345_v279.md#socles) | Pair kernels, parity quotients, full simple product and normality. |
| [Finding](#finding) | [Selected compositum result](../../claims/Yin_C_G0345_v279.md#decision-compositum-spectrum-reviewed) | Earlier assessment and review only for part 1. |
| [Finding](#finding) | [Earlier exterior theorem](../../claims/Yin_C_G0345_v801.md#statement) | Only the original quadratic-section and steep-slope restrictions for comparison. |
| [Finding](#finding) | [Exterior-set argument](../../claims/Yin_C_G0345_v801.md#degree) | Stabilizer and binomial orbit method only, with occupancy established in v931. |
| [Finding](#finding) | [Earlier family result](../../claims/Yin_C_G0345_v538.md#statement) | Only the original critical hypotheses and scope of the support assertion. |
| [Finding](#finding) | [Maximal-block argument](../../claims/Yin_C_G0345_v538.md#largest) | Restriction across the intersection of label fields, with the hypotheses rechecked for this family. |
| [Finding](#finding) | [Three-cycle argument](../../claims/Yin_C_G0345_v538.md#relations) | Squaring lifts, signed differences and equal absolute coefficients only. |
| [Finding](#finding) | [Six-term sections](../../claims/Yin_C_G0345_v527.md#statement) | Comparison only with the different critical hypotheses. |
| [Finding](#finding) | [Fixed curve](../../claims/Yin_C_G0345_v251.md#statement) | Comparison only with a threshold depending on the fixed Laurent polynomial. |
| [Finding](#finding) | [Moving sections](../../claims/Yin_C_G0345_v929.md#statement) | Scope of (4) for individual factors, for comparison only. |
| [Finding](#finding) | [Earlier degree bound](../../claims/Yin_C_G0345_v929.md#individual) | The lower degree bound after (18) still permits a vanishing degree ratio. |
| [Finding](#finding) | [Open degree question](../../claims/Yin_C_G0345_v929.md#limits) | Comparison only with the unresolved factor selections. |
| [Finding](#finding) | [Earlier citation distinction](../../claims/Yin_C_G0345_v929.md#sources) | Den09 integral and Smy08 explicit root product in the current text. |
| [Finding](#finding) | [Observation threshold](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the rational affine rank obstruction only. |
| [Finding](#finding) | [Coefficient observations](../../claims/Yin_C_G0910_v16.md#observations) | Complete integer input versus a map of rank below half the reciprocal degree. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, logarithmic integrability and the unit's one-variable Jensen consequence. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | The disputed sentence on p. 1 is excluded. |
| [Finding](#finding) | [Root product and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Equations (1)–(5), primitive minimum, degree divisor and unit normalization. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the Bézout unit and each nontorsion Fourier monomial of degree at least two. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of unity for every order, including one. |
| [Finding](#finding) | [Deninger original](../../literature/pdf/Den09.pdf#page=1) | Preprint v1, §1, pp. 1–2, exact scope of the integral and reference to Jensen. |
| [Finding](#finding) | [Smyth original](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, pp. 322–323, integral, explicit product and absolute height. |
| [Finding](#finding) | [Voutier normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Author v1, pp. 1 and 3, degree, height and hypotheses. |
| [Finding](#finding) | [Voutier lower bound](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2, the strict bound \(d h>2/\log^3(3d)\). |
| [Finding](#finding) | [Bell original](../../literature/pdf/Bel17--author-2017.pdf#page=6) | 2017 notes, pp. 6–7, irreducibility statement and degree \(\varphi(w)\). |
| [Finding](#finding) | [Parent hypotheses](../../claims/Yin_C_G0345_v901.md#statement) | Alignment with common factors and the boundary inequality (2) used in v928. |
| [Finding](#finding) | [Parent cancellation](../../claims/Yin_C_G0345_v901.md#identity) | Identity (3) on the circle, counting logarithmic singularities. |
| [Finding](#finding) | [Choice of center](../../claims/Yin_C_G0345_v901.md#centering) | Boundary limit of (6), including the Jensen case \(N=\ell\). |
| [Finding](#finding) | [Boundary estimate](../../claims/Yin_C_G0345_v901.md#boundary) | Normalized logarithmic derivatives and the \(O(\log n)\) loss. |
| [Finding](#finding) | [Slow circle profile](../../claims/Yin_C_G0345_v901.md#profile) | Covariance, Möbius sign, tail and rounding through (16) and the parent measure. |
| [Finding](#finding) | [House bound](../../claims/Yin_C_G0345_v901.md#house) | Interior equation, both radial ranges and inversion of the parent. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial limit and Fourier coefficient at positive frequencies only. |
| [Finding](#finding) | [Resultant identity](../../claims/Yin_C_G0345_v215.md#factors) | Integral multiplication determinant with multiplicities only. |
| [Finding](#finding) | [Square mass](../../claims/Yin_C_G0855_v2.md#statement) | Part A for every nontorsion algebraic unit. |
| [Finding](#finding) | [Capacity conventions](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Dim19 normalization and scope of the unconditional arithmetic inputs to Part A. |
| [Finding](#finding) | [Reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | Common disk estimate, shifted determinant, fixed-input contour limit and (SC9), (SC14)–(SC15). |
| [Finding](#finding) | [Original degree](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Norm scaling and the two endpoint cases through (SC20). |
| [Finding](#finding) | [Ordinary norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equal-modulus fibers, strictly decreasing degree and nontorsion unit preservation. |
| [Finding](#finding) | [Hankel criterion](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | BNZ22 v3, §2.2, Corollary 2.3 applied to the shifted series. |
| [Finding](#finding) | [Shifted determinants](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | Index convention and nonrationality interface used by C855. |
| [Finding](#finding) | [Powered endpoints](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | Height obstruction to a collision between squares and fourth powers. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0860_v2.md#statement) | Only the modulo-four assertion at the reciprocal power-stable endpoint. |
| [Finding](#finding) | [Congruence source](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Dim19 v1, Lemma 2.1, pp. 3–4, on the original monic input. |
| [Finding](#finding) | [Reciprocity convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Nonreciprocal endpoint in C855, including reversal sign. |
| [Finding](#finding) | [Nonreciprocal bound](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169 for the nonreciprocal algebraic integer endpoint. |
| [Finding](#finding) | [Block size and rank](../../claims/Yin_C_G0345_v264.md#block) | Joint degree, exponent 212, injection modulo three and independent tuples. |
| [Finding](#finding) | [Block order](../../claims/Yin_C_G0345_v264.md#order) | Relative degree and dimension choice giving superpolynomial order. |
| [Finding](#finding) | [Height constants](../../claims/Yin_C_G0345_v260.md#intermediate) | Growth of Delsinne's two constants only. |
| [Finding](#finding) | [Ordinary line](../../claims/Yin_C_G0345_v266.md#ordinary) | Projection, independent triples and the simultaneous bound on third orbits. |
| [Finding](#finding) | [Short orbits](../../claims/Yin_C_G0345_v266.md#pairs) | Subset exchanges and Cartesian actions used in v268. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G0345_v267.md#statement) | Trivial solvable radical for induced block actions. |
| [Finding](#finding) | [Affine actions](../../claims/Yin_C_G0345_v267.md#affine) | Odd fixed point and independent binary quartet. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G0345_v267.md#normal) | Normal subblock and solvability above the label field. |
| [Finding](#finding) | [Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Large compressed degree at fixed measure bound. |
| [Finding](#finding) | [Invariant graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Sparse valency and matching exclusion. |
| [Finding](#finding) | [Simple factors](../../claims/Yin_C_G0345_v268.md#normal) | Cartesian and diagonal cases, subdirect decomposition and almost simple reduction. |
| [Finding](#finding) | [Bounded bases](../../claims/Yin_C_G0345_v268.md#standard) | Standard actions, transposition graph and the equal-partition count. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | All three subspace cases at the same hypotheses as v268. |
| [Finding](#finding) | [Group sizes](../../claims/Yin_C_G0345_v269.md#degrees) | Outer automorphisms, field convention, tuple orbits and projection loss. |
| [Finding](#finding) | [Subspace configurations](../../claims/Yin_C_G0345_v269.md#patch) | Translations and the independent triple or binary quartet. |
| [Finding](#finding) | [Single spaces and pairs](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear configurations, extensions to isometries, commutators and graph counts. |
| [Finding](#finding) | [Characteristic two](../../claims/Yin_C_G0345_v269.md#refinements) | Quadratic refinements and the symplectic quotient of the odd orthogonal model. |
| [Finding](#finding) | [Two-field comparison](../../claims/Yin_C_G0345_v278.md#statement) | The alternatives used for a pair of coordinates in v279. |
| [Finding](#finding) | [Proper quotient](../../claims/Yin_C_G0345_v278.md#quotient) | Solvable kernels, block parity and the bound on the smaller block. |
| [Finding](#finding) | [Equal fields](../../claims/Yin_C_G0345_v278.md#letters) | Point stabilizer matching, absolute joint degree and forced dependence. |
| [Finding](#finding) | [Two heights](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent coordinates with absolute joint degree and exponent 212. |
| [Finding](#finding) | [Relative heights](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6, explicit dimension costs and relative joint degree for independent coordinates. |
| [Finding](#finding) | [Ordinary-line attribution](../literature/Cox48/readme.md#yin) | Coxeter, pp. 26–28, Kelly's minimum-distance argument as identified in R1611. |
| [Finding](#finding) | [Two generators](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and its corollary at a nonabelian finite simple group. |
| [Finding](#finding) | [Primitive group theorem](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3, the bounded-base alternative. |
| [Finding](#finding) | [Subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, including both linear configurations and orthogonal stabilizers. |
| [Finding](#finding) | [Least faithful degree](../literature/LS99/Yin_U001.md#least-degree) | Pages 501 and 508, finite exceptions and the unitary field convention. |
| [Finding](#finding) | [Outer index](../literature/Byo15/Yin_U001.md#classical-outer) | Tables 1–2 and the uniform bound including triality. |
| [Finding](#finding) | [Isometries](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 at zero ambient radical and the orthogonal derived group. |
| [Finding](#finding) | [Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Finite alternating, Hermitian and quadratic spaces at the stated dimensions. |
| [Finding](#finding) | [Orthogonal index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation in large dimension and the odd-dimensional model in characteristic two. |
| [Finding](#finding) | [Factorwise review](Yin_R_G1806_v1.md#finding) | Independent v928 coverage of (1), (3)–(9), (12)–(17) and the bounded and shrinking selections. |
| [Finding](#finding) | [Parent review](Yin_R_G1490_v1.md#finding) | Independent v901 construction, profile, house, grid and boundary estimate at the recorded scope. |
| [Finding](#finding) | [Smoothed moments](Yin_R_G0562_v1093.md#finding) | Independent Gaussian-fiber calculation (2), with the full-orbit application checked here. |
| [Finding](#finding) | [Logarithmic coefficients](Yin_R_G1383_v1.md#finding) | Independent radial Fourier coefficient check for C147 v130. |
| [Finding](#finding) | [Determinant review](Yin_R_G0562_v215.md#two-grid-quotients) | Independent multiplication determinant with multiplicities in v215. |
| [Finding](#finding) | [Square-mass review](Yin_R_G1086_v1.md#raw-p2-whole) | Independent Part A including the unconditional endpoint and ordinary norm descent. |
| [Finding](#finding) | [Norm evidence](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 existence descent only. |
| [Finding](#finding) | [Hankel evidence](Yin_R_G1074_v1.md#hankel-all-place-whole) | Independent C858 noncollision and shifted rationality check at the BNZ22 scope. |
| [Finding](#finding) | [Congruence evidence](Yin_R_G1076_v2.md#mask-depth-whole) | Independent check of the C860 v2 input from Dim19, Lemma 2.1. |
| [Finding](#finding) | [Constants review](Yin_R_G0562_v260.md#finding) | Independent check of the dimension dependence in Delsinne's theorem. |
| [Finding](#finding) | [Block estimates review](Yin_R_G0562_v264.md#finding) | Independent label, block size, rank and order checks. |
| [Finding](#finding) | [Ordinary pair review](Yin_R_G0562_v266.md#finding) | Independent projective selection and third-orbit estimate. |
| [Finding](#finding) | [Radical review](Yin_R_G0562_v267.md#finding) | Independent affine exclusions, projections and solvable kernels. |
| [Finding](#finding) | [Primitive reduction review](Yin_R_G0562_v268.md#finding) | Independent minimal normal subgroup, diagonal and bounded-base arguments. |
| [Finding](#finding) | [Classical actions review](Yin_R_G0562_v269.md#finding) | Separate independent proof coverage for all three types required in v270. |
| [Finding](#finding) | [Block theorem review](Yin_R_G0562_v270.md#finding) | Independent block structure, commutator and rank checks, with v269 used at statement scope there. |
| [Finding](#finding) | [Additional source checks](Yin_R_G1611_v1.md#finding) | Only the independent checks of the antecedents of v270 and the Kelly attribution in the uniform arithmetic input. |
| [Finding](#finding) | [Pair comparison review](Yin_R_G0562_v278.md#finding) | Independent proper quotient and matched-field alternatives. |
| [Finding](#finding) | [Compositum review](Yin_R_G0562_v279.md#finding) | Independent proof of part 1, pair projections and uniformity in family size. |
| [Finding](#finding) | [Exterior orbit review](Yin_R_G0562_v942.md#finding) | Independent stabilizer and binomial argument in v801 at its original hypotheses. |
| [Finding](#finding) | [Mixed support review](Yin_R_G0562_v672.md#finding) | Independent largest-block and signed-cycle argument in v538 for critical sections. |
| [Finding](#finding) | [Moving-curve comparison](Yin_R_G1808_v1.md#finding) | Earlier degree limits and the Den09 citation observation, with the latter checked against the original pages here. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active unrestricted question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for scope comparison only. |
| [Finding](#finding) | [Allocation of 2026-12-15](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and scope of the individual-factor investigation. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Individual reciprocal factors with large nontorsion complements, as context only. |
