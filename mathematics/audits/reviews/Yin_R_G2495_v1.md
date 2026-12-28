---
author: Yin
---

# Independent review of multiplicity selection and circle domination

<a id="finding"></a>
## Multiplicities on one flag and estimates for powers

At 2026-12-28T11:29 UTC I found the full argument of [C147 v289](../../claims/Yin_C_G0147_v289.md#selection) valid, including the uniformity assertions and the extensions to integral forms and rational functions.
I reviewed this intermediate Claim for Sheng Yin as an isolated Codex agent outside proof development.
I formed and reported my first findings from the candidate and the mathematical portions of its Claim inputs before consulting their assessments, review findings and source evidence.
I saw no development discussion, author defenses or prior verdict on the candidate.
The reviewed text before assessment has SHA-256 `681F6216C26A1D7BBF69235905B2C61CD50CE21EADFC1A9622B271AFE3F71639`.
I checked that the sole change since the first reading specifies unit monomials \(\pm z^v\) in the denominator example.
Their logarithmic measure is zero, whereas a scalar coefficient \(c\ne0\) contributes \(\log|c|\) to the measure of \(cz^v\).

### The simultaneous choice

Each selected point is a nonzero algebraic root of some specialization in \(I\).
All orders, including zero orders in the other coordinates, are constant on each rational conjugacy orbit.
Taking primitive minimal polynomials with the prescribed exponents therefore gives \(P_w\), including the empty product.
The choice of level tests all nontorsion roots of all \(L\) equations before choosing \(I\) or \(w\).
Indeed each divisor through the image contributes a nonzero nonnegative vector in (2), and its specialized equation has finite positive order because every factor specializes nontrivially.
Two summands force some coordinate of one divisor to be strictly smaller than the sum, as does a single summand with coefficient greater than one.
Conversely a single summand of coefficient one gives equality in every coordinate.
The terminal power map has nonzero derivative throughout the torus even for imprimitive \(a\).
This handles \(n=1\), and when \(S=1\) there are no roots to test.

At the last exceptional level \(u\), the nonzero collected terms of \(f_i\) at \(\xi\) cannot be annihilated by all rows of the square Vandermonde matrix on their exponents.
Hence \(0\le r<s<S\).
The restricted factor \(p\) is nonzero on \(T_j\) as a function and has a divisor \(Y\) there through \(\alpha\).
Since \(Y\) divides the restriction of \(J_0\), uniqueness at \(j\) gives order \(s\) along \(Y\) for the chosen \(F_i\), even if \(r=0\).

For \(r>0\) the vectors of signed minors span the rational kernel of the first \(j\) relations.
The row lengths bound the absolute value of each entry by \(\lambda_j^j\).
Saturation preserves that kernel.
Two distinct characters surviving restriction of \(p\) to \(T_j\) have different weights for some such vector.
Their lifts already have different weights on \(T_u\).
If \(p\) divided its nonzero derivative there, additivity of Newton polytopes would force the quotient polytope to be \(\{0\}\), contradicting the weights.
In the derivative of order \(r\) only the terms differentiating each of the \(r\) copies of \(p\) once survive modulo \(p\).
Their sum is nonzero in characteristic zero.
The same derivation acts on \(T_j\) and sends the \(l\)-th power of the ideal of \(Y\) into its \((l-1)\)-st power for \(l\ge1\).
Thus at least \(s-r\) orders remain on \(Y\), also for a tangency with no second divisor at level \(u\).
At \(r=0\) the undifferentiated equation has the two required properties.

### The degree and support bounds

The degree and coefficient bounds use the original equations, with absolute weight at most \(nR\lambda_j^j\) for each differentiation.
The successive intersections over \(\mathbb Q\) have the required components because \(J_0\) is nonzero on the curve as a function, \(J_1\) is nonzero on every conjugate of \(X\) as a function, and \(Y\subset X\) has codimension two in \(T_u\).
The ambient torus is open in the chosen projective chart, so taking closures preserves these components.
The two projective height bounds contribute \(H'+9n^2D\) times \(D_u\) and \(2H'+14n^2D\) times \(DD_u\), respectively.
The degree bound \(E\le D^2D_u\) absorbs the normalization error \(4n^2E\), giving the coefficient \(18\) in the bound for \(E\nu(Y)\).

Every defining character of a torsion coset through \(\alpha\) takes value one there, so the coset contains the whole curve.
This precludes such a coset inside the zeros of \(J_0\).
The projection argument of v287 needs only the nontorsion hypersurface \(Y\) on \(T_j\) and its full rational orbit.
For \(d=n-j\ge2\) the pulled-back component has rational orbit of degree at most \(E\), and containment in a proper torsion coset would give equality by dimension.
The exponent \(2(d+1)\) is at most \(2n\).
For \(d=1\) the point has degree at most \(E\), and the height bound for a single number applies in degree at least two, with \(\log 2\) sufficient in degree one.

Dividing by \(D_u\) and using the successive minima bounds gives (3), including \(u=0\).
With \(x=\log\lambda_j\), the extra row affects \(H'\) through \(jx\le nx\).
The logarithm inside the bracket is \(O(n(1+B+x))\).
Taking the outer logarithm therefore leaves \(O(B)+O(n\log(1+B+x))\).
Splitting off \(n\log(1+B)=O(B)\) and using \(1+B\ge n\) bounds the remaining term by \(x/2+O(n)\).
Thus \(\log D_j=O(nB)\) independently of both \(L\) and \(w\).

Galois conjugacy permutes the normalized geometric factors with their full vectors of orders.
The inequality for \(w\) makes their selected product a divisor of the indicated product over \(I\).
At every nontorsion root (2) now gives the selected order exactly, and the remaining nonzero roots form complete cyclotomic orbits with their multiplicities.
In the maximal determinant basis each coordinate character has coefficients bounded by one by Cramer's rule.
Adding a fixed point of the cofactor polytope embeds the selected polytope into the box of radius \(\ell nR\).
The index is at most \(D_j\), and each coset contributes at most \((2\ell nR+1)^d\) points.
Specialization can only reduce the support size.
For \(0<m(P_w)<\log 2\) the circle formula forces the nonzero integer constant coefficient to have modulus one.
For sufficiently small such measures, v204 (2) applies with the sign normalized, denominator one and arbitrary cyclotomic correction, since a nontorsion root survives.
Squaring the logarithmic support estimate yields (1), and the other positive measures have bounded \(\log^+(1/m(P_w))\).

### Signed orders and domination

The logarithmic singularities of each nonzero Laurent polynomial on the circle are integrable, so the pair height is finite and dominates the nonnegative measure of either entry.
A common monomial shift preserves this height and the quotient.
For a nonempty selection the quotient is nonconstant, so the translated shift set cannot be a singleton in the collision of v203.
Both differences are nonzero and the same translation cancels.
The number of generators and the logarithm of the box radius are each bounded by \(\exp(O(1+h))\), since the iteration count is \(O(1/\epsilon)\) and \(\log(1/\epsilon)=O(1+h)\).
The coefficient length bound \(2M|S|\) of that construction gives the same scale for \(H\).
Lifting each occupied exponent once preserves the coefficient lengths.
This verifies the use of v285 (B) without a pole assumption.
The difference of the two orders is unchanged by any common factor, and \(\sigma(e_1-e_2)\le e_1+e_2\) gives (4) uniformly in \(\sigma\).

For \(N=A^k\) and \(D_*=P B_0^k\), with \(B_0=1\) allowed, the order modulo \(k\) is always the negative of that of \(P\).
The indicator of any chosen set of nonzero residues of this difference is bounded by the absolute order.
The primitive squarefree selection divides \(P\) over the integers after a Laurent shift, by the primitive content formula.
A nonempty selection has strictly positive measure by Kronecker's criterion and measure at most \(\mu\) by nonnegativity on the integral cofactor.
Splitting the logarithm of the maximum off the finite zero set gives pair height \(\mu+k\,m(B_0)+\Gamma_k(A/B_0,P)\).
This proves (5) and (8) with an absolute constant uniform in \(k\), even after complete pole cancellation.
At \(B_0=1\), taking logarithms and absorbing the bounded additive term for sufficiently small positive \(\mu\) gives (6) by monotonicity of \(\log^+\).
When \(P=R_0^k\) and \(A=R_0\) the selection is empty.

### Integral forms

The null space of the positive semidefinite matrix contains every coefficient vector preceding the first one with positive quadratic value \(q\).
Thus the projected polynomial has initial coefficient \(q\ge1\).
Cauchy's inequality in the semidefinite form and the circle formula give \(2\log q\le 2m(A)\le\log q+m(G_0)\), irrespective of rank.
For \(G=G_0/|B_0|^2\), this bounds \(\log q\) by \(\mu+\Gamma_G+2m(B_0)\).
The projected cost is at most \(\log q+\Gamma_G\).
Substitution in (8) gives (9), with (7) and the asserted domination consequence when \(B_0=1\).

In the integral case \(m(G)<\log 2\) forces \(q=1\).
If \(G-A^*A\) were nonzero, both nonnegative summands would be positive almost everywhere and their logarithms integrable.
The arithmetic and geometric mean inequality would give \(m(G)\ge\log 2\) by integrality.
The resulting equality \(G=A^*A\) excludes a shifted nonconstant irreducible polynomial with nonzero constant term, since localization at \(z\) preserves that irreducibility.
For strictly positive \(P\), scaling by \(b>0\) gives cost \(\log^+b\), including after clearing a rational matrix denominator.
For the monomial column the coefficient of \(z^s\) is the sum of the entries with column minus row index \(s\).
Positivity of the Toeplitz sections alone cannot impose these sums on an integral Gram matrix.
For example, \(P=3+z+z^{-1}\) is strictly positive and the coefficient Toeplitz section of size two has trace six instead of the required three.

### Sources and limits

I checked the selected Claim decisions and the relevant prior finding scopes against the cited passages.
I used the recorded source inspections listed below for the precise degree, height, lattice, factorization and measure inputs.
The one-dimensional estimate bypasses the dimension restriction in the higher-dimensional source.
The simplicity theorem for a fixed equation and the earlier pole bound are comparisons only.
I found no unresolved source issue affecting this argument.
I did not re-audit the underlying publications, the full proofs of earlier Claims, the development history or Task completion.
The estimates require the stated selections and costs and supply no general bounded-cost representation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v289.md#origin) | Cancellation, tangency and scope of both comparisons. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0147_v289.md#selection) | All admissible lists, index sets and order functions, including empty selections and absolute constants in (1). |
| [Finding](#finding) | [Exceptional levels](../../claims/Yin_C_G0147_v289.md#flag) | Full order vectors, uniqueness, terminal unramified map and common choice of level. |
| [Finding](#finding) | [Tangency](../../claims/Yin_C_G0147_v289.md#derivative) | Both cases of the order, spanning vectors, descent and preservation of a zero on the smaller torus. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0147_v289.md#height) | Rational components, intersection bounds, torsion exclusion, (3) and absorption. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0147_v289.md#count) | Rational selection, torsion multiplicities, lattice counting and the measure bound. |
| [Finding](#finding) | [Signed orders](../../claims/Yin_C_G0147_v289.md#layers) | Arbitrary unreduced Laurent pairs, every allowed selector and both estimates in (4). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v289.md#powers) | Nonzero classes, uniformity in the exponent, (5), (6) and the empty test. |
| [Finding](#finding) | [Integral forms](../../claims/Yin_C_G0147_v289.md#gram) | All finite ranks, projection, (7), small-measure rigidity, scaling and diagonal sums. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0147_v289.md#denominators) | Both extensions (8) and (9), unit monomials and repeated cyclotomic factors. |
| [Finding](#finding) | [Earlier pole bound](../../claims/Yin_C_G0147_v288.md#poles) | Positive total disk pole mass as a necessary hypothesis for this comparison. |
| [Finding](#finding) | [Earlier flag](../../claims/Yin_C_G0147_v288.md#flag) | Common residual zero and two distinct divisors in the comparison. |
| [Finding](#finding) | [Fixed equation](../../claims/Yin_C_G0345_v997.md#statement) | Direction hypotheses, rational irreducibility and positive limiting width for comparison. |
| [Finding](#finding) | [Eventual simplicity](../../claims/Yin_C_G0345_v997.md#kernel) | Derivative equation for a repeated nontorsion root in the comparison. |
| [Finding](#finding) | [Saturated prefixes](../../claims/Yin_C_G0147_v287.md#flag) | Successive minima and degree inequalities (2), including the terminal curve. |
| [Finding](#finding) | [Reduced degrees](../../claims/Yin_C_G0147_v287.md#upper) | Height of a reduced integral equation and of the torus in the same embedding. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v287.md#lower) | Complementary minors, degree transfer and (4) in both dimension ranges. |
| [Finding](#finding) | [Degree ratios](../../claims/Yin_C_G0147_v287.md#constants) | Ratio for successive prefixes and upper bound in terms of the next minimum. |
| [Finding](#finding) | [Euler derivatives](../../claims/Yin_C_G0147_v288.md#derivative) | Minor construction, Newton additivity and the derivative modulo the divisor. |
| [Finding](#finding) | [Two intersections](../../claims/Yin_C_G0147_v288.md#height) | Component hypotheses and height constants in (2) with the new coefficient length. |
| [Finding](#finding) | [Character lattice](../../claims/Yin_C_G0147_v288.md#count) | Determinant bound, Cramer coordinates and counting in translated boxes. |
| [Finding](#finding) | [Support lower bound](../../claims/Yin_C_G0147_v204.md#separation) | Estimate (2) for constant term one and a surviving nontorsion root with any cyclotomic correction. |
| [Finding](#finding) | [Pair normalization](../../claims/Yin_C_G0147_v203.md#estimate) | Nonzero integer pair and normalized arclength without coprimality. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0147_v203.md#shifts) | Number of generators, enlargement factor and terminal box. |
| [Finding](#finding) | [Integer collision](../../claims/Yin_C_G0147_v203.md#rounding) | Common support, signs, nonvanishing, scale and coefficient lengths. |
| [Finding](#finding) | [Box lift](../../claims/Yin_C_G0147_v285.md#box) | Shared lifts and (B), with nonconstancy sufficient for positive rank. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized logarithmic integral, integrability and circle formula. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, multiplicativity and the precise measure-one criterion. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products over the integers and clearing a rational cofactor. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral cyclotomic factors and rational conjugacy of primitive roots. |
| [Finding](#finding) | [Geometric factors](../literature/AAS25/Yin_U001.md#number-field) | Normalization and Galois descent of an orbit product. |
| [Finding](#finding) | [Degree and height inputs](../literature/AAS25/Yin_U002.md#inputs) | Saturated minor bounds, projective normalization and arithmetic Bézout over the rationals. |
| [Finding](#finding) | [Successive minima](../literature/Hen02/Yin_U001.md#minima) | Euclidean ball inequality in the real span of a saturated prefix. |
| [Finding](#finding) | [Essential minimum](../literature/AV12/Yin_U003.md#minimum) | Rational orbit in codimension one and dimension at least two for the ambient torus. |
| [Finding](#finding) | [Individual height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the one-dimensional parameter of degree at least two. |
| [Finding](#finding) | [Review of v287](Yin_R_G2487_v1.md#finding) | Degree estimates, projection, both dimension ranges and external source limits. |
| [Finding](#finding) | [Review of v288](Yin_R_G2488_v1.md#finding) | Derivative, two intersections, lattice count and scope of the earlier pole result. |
| [Finding](#finding) | [Review of v997](Yin_R_G2333_v1.md#finding) | Scope of the fixed-equation comparison. |
| [Finding](#finding) | [Review of v204](Yin_R_G1481_v1.md#finding) | Separation for a surviving nontorsion divisor and arbitrary cyclotomic products. |
| [Finding](#finding) | [Review of v203](Yin_R_G1480_v1.md#finding) | Haar normalization and the simultaneous translation and collision estimates. |
| [Finding](#finding) | [Review of v285](Yin_R_G2485_v1.md#finding) | Common generators and coefficient lengths in the box construction. |
