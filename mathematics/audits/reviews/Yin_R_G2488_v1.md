---
author: Yin
---

# Independent review of the common cyclotomic multiple and the double exponential pole bound

<a id="finding"></a>
## Common support and total pole mass

At 2026-12-28T10:50 UTC I found the full argument of [C147 v288](../../claims/Yin_C_G0147_v288.md#box) valid for the stated hypotheses, with absolute implied constants.
The candidate before assessment had SHA-256 `BFE702DF4211593CAC163BF9C0D85CF7006F88FB89945FE270BA96BD2F5E855B`.
For every admissible pair and nonzero exponent vector there is one cyclotomic product for both primitive parts, on the original variable.
For every integral Taylor germ satisfying the radial bound with positive total pole mass, (5) controls the reciprocal of that sum, counting all multiplicities.
The multiplier and moment consequences retain their respective pole and variation hypotheses.

I was a separate Codex reviewer for Sheng Yin and took no part in developing the argument.
I received the fixed candidate and checking scope without a prior verdict on it, proposer discussion or defenses.
I formed and reported my initial findings from the candidate and mathematical inputs before consulting assessment histories and prior review records.
The earlier arguments themselves mention the coverage of v201 and the scope of the source method for v287.
I then compared the applicable earlier findings and source evidence listed below.

### Cancellation and the separating equation

Saturation gives split tori and the curve fills the final torus even for imprimitive \(a\), since a nonzero power map is surjective there.
A common geometric prime of the rational residuals would supply a common rational factor by multiplying distinct normalized conjugates.
Thus the final curve cannot be exceptional, covering \(n=1\) as well.
At the last exceptional level both residuals vanish at the chosen point and neither restricts identically to zero on the next torus.
The old common factor also restricts nontrivially, so removing the new gcd of the restricted residuals gives exactly the next residual pair up to units.
The new gcd must vanish at the point, or the next level would be exceptional.
Its geometric component \(Y\) through that point has codimension two in \(T_m\).

The two residuals supply distinct prime divisors through \(Y\).
The difference of the original orders is positive on the first and negative on the second, so at least one original polynomial has unequal orders.
This works even if each original vanishes on both divisors.
If its smaller order \(r\) is zero, the polynomial itself separates them.
Otherwise the cofactor kernel vectors span the rational space of one-parameter subgroups by their independent free coordinates.
Their entries are bounded by \(\prod_{i\le m}\lambda_i\le\lambda_j^m\) by the row norms, with the coordinate basis available for \(m=0\).

For a Laurent prime \(p\) defining \(X\), two distinct support characters differ on some spanning vector \(b\).
The derivative of \(p\) is then nonzero and cannot be divisible by \(p\).
Indeed the Newton polytope of a quotient would have support function everywhere at most zero by additivity, so the quotient would be scalar, contradicting unequal weights.
The only Leibniz term surviving modulo \(p\) after \(r\) derivatives differentiates each copy of \(p\) once.
It is nonzero in characteristic zero, whereas at \(X'\) the order stays at least one.
If there were at most \(r\) weight groups, the vanishing lower derivatives would annihilate every group modulo \(p\) by the invertible Vandermonde matrix, contradicting that surviving term.
There are at most \(S\) groups, giving \(r\le S-1\).
The weights on the original support have modulus at most \(nR\lambda_j^m\), so the coefficient bound \(H'\) and degree bound \(2nR\) require no estimate for the height of a residual.

### The two intersections and the height lower bound

The original \(J_0\) cuts \(T_m\) properly along \(X\).
The rational \(J_1\) vanishes on \(Y\subset X'\) and is nonzero generically on every conjugate of \(X\).
Dimension therefore makes \(Y\) a component of the second intersection.
Taking the respective full orbits gives rationally irreducible components, still components on projective closure since each meets the open torus.
In each step a rational hypersurface component containing the required orbit suffices.

The primitive reduced equation divides the cleared form over the integers up to content.
Its spherical logarithmic mean is bounded by the polytorus mean by radial monotonicity, and the integral cofactor has nonnegative polytorus mean.
This gives the stated \(H'+2n^2D\) bound with the projective correction.
The first mixed estimate adds \(4+2+3=9\) in units of \(n^2 D D_m\).
The second adds \(9+2+3=14\) in units of \(n^2 D^2 D_m\), with two terms \(H'DD_m\).
The degree bound \(E\le D^2D_m\) absorbs the normalized height correction with coefficient four.
All conjugates have the same essential minimum, proving (2).

A torsion coset in \(J_0=0\) through \(\xi^a\) would have every defining character equal to one there by infinite order, so would contain the entire curve.
Thus \(Y\) is a nontorsion hypersurface of \(T_j\).
I checked that the derivation of v287 (4) requires only this property and its full rational orbit, independently of how the component was selected.
For \(s=n-j\) the largest minor \(A\) gives a projection of degree \(A\) and an adjugate isogeny of degree \(A^{s-1}\).
When \(s\ge2\) the latter factor cancels in the line section count for the inverse image of the orbit, giving degree at most \(E\).
Projection of point heights gives \(A\nu(Z)\le\nu(Y)\) for a lifted component \(Z\) in every dimension.
For \(s\ge2\) no proper torsion coset contains \(Z\) by dimension and its image, so its conjugate union meets the rational hypersurface hypotheses of AV12.
For \(s=1\) the lift is a nontorsion point of degree at most \(E\), with the rational case bounded below by \(\log 2\) and all higher degrees covered by Vou96.
The factor \(2^n\) suffices since \(D_j\le\binom ns A\).

Dividing by \(D_m\) before inserting the successive minimum bounds leaves its size only inside the logarithm in (3).
For \(x=\log\lambda_j\), the logarithm of \(2H'+18n^2D\) is \(O(B+\log(1+B+x))\).
The logarithm in the brackets is \(O(n(1+B+x))\), giving the stated inequality for \(x\).
Since \(1+B\ge n\), one has \(n\log(1+B)\le n\log n+1+B\) and \(Cn\log(1+x/(1+B))\le x/2+O_C(n)\).
Thus \(x=O(B)\) and the prefix product gives \(\log D_j=O(nB)\).
With no exceptional level \(D_0=1\) already suffices.

### Counting and the one-variable estimates

Complementary primitive minors give \(A\le D_j\), also true with \(A=1\) at level zero.
Replacing a chosen row bounds each coordinate of every restricted ambient coordinate function in the chosen real basis by one in absolute value.
Each residual polytope fits in a translate of the restricted box by fixing one point in the cofactor polytope and using additivity.
The \(A\) lattice cosets each contribute at most \((2nR+1)^s\) points even after translation.
Restriction to the curve can combine terms and cannot increase their count.
After removing initial monomials the rational gcd consists of complete cyclotomic orbits with the minimum of the two orders at each nonzero root.
This includes any overlap with a cyclotomic factor of a primitive part.
Uniqueness of the reduced fraction up to scalars gives the same \(C_0\) in (1), since \(s\log(2nR+1)=O(nB)\).

For \(0<m(P_i)<\log 2\) the nonzero integer constant coefficient has modulus one by the circle formula.
A positive measure then forces an interior root.
After sign normalization v204 (2) applies with second input one, numerator correction \(C_0\) and empty denominator correction whenever the measure also lies below its absolute threshold.
Squaring the logarithmic inequality proves (4), with the complementary positive range absorbed since \(B\) is bounded below.
Lifting each distinct nonzero exponent to a separate variable costs at most \(k\) variables, including negative exponents in the specialization.
This gives the two displayed bounds at \(H=\log K\) and \(R=1\).
Two constant inputs have unit primitive parts and admit \(C_0=1\).

### Integral series and applications

Positive pole mass excludes the zero germ.
The radial assumption matches v201 (2) with normalized arclength, allowing an initially infinite pole list.
Rationality, coprimality and \(D_*(0)=1\) identify the full mass with \(m(D_*)\).
The finite pole sum tends to this value and Fatou's lemma for the positive logarithm gives \(h\le H_*\) even with boundary poles.
In the v203 construction each failed shift test adds disjoint mass greater than \(\epsilon\), so the number of generators is at most \(\lceil2/\epsilon\rceil\).
Both digit differences from the entropy collision use the same translated box and are nonzero since neither input vanishes identically.
The common lift of occupied exponents in v285 (B) gives \(n,H,\log(2+R)\le\exp(O(1+H_*))\).
A pole excludes a constant quotient, and integrality gives \(\log S\le H\) for the actual maximum support size.
The primitive denominator is \(\pm D_*\), even if the numerator vanishes at zero.
Thus \(nB\) and its square are singly exponential in \(1+H_*\), giving (5) and the asserted term bound by (4) and (1).

Under v285 (1) the radial estimate for the original integral series bounds the mean of the positive logarithm by \(O(1)+\Gamma(P)\) along admissible radii.
The sole simple pole contributes at most \(\mu\le1\).
For \(P=|R_0|^2\) on the circle, the monic circle-root hypothesis gives zero logarithmic mean and Parseval gives \(\exp\Gamma(P)=\sum_j|r_j|^2\).
Taking two logarithms of (5) proves the stated power bound without a degree restriction.
For the moment application, distinct exterior nodes with nonzero weights give the exact simple poles at their reciprocals by local normal convergence of the remaining terms.
The transform estimate gives \(H_*\le G+2\log(1+(1+8\sqrt2)\sqrt V)\), so \(0<G\le1\) gives the claimed polynomial bound on \(\log(1/G)\).

### Sources and limits

I found no unresolved substantive source input.
I used the recorded edition and passage checks for AAS25 v2, Lemmes 2.2–2.3, formulas (3.2)–(3.7) and Théorème 4.1, with the homogeneous sphere in \(n+1\) coordinates.
I also checked the retained statements and applicability of AV12 Corollaries 1.5 and 2.3, Vou96 Corollary 2, the centered Jensen formula in Hay59 and cyclotomic irreducibility in Bel17.
The argument does not require the general short character theorem in AAS25 or its dimension-one use of the essential minimum estimate.
I relied on the earlier independent findings below for unchanged inputs within their recorded scopes.
The attribution for denominator normalization identified in R1477 is present in v201, and v203 explicitly uses normalized arclength as required by R1480.
I did not re-audit the original external proofs or every transitive dependency of those earlier Claims.
I checked the mathematical comparison and Task locators in the origin, without inspecting the draft history or assessing Task completion.
None of these estimates gives a uniform bound on the required auxiliary quantities for arbitrary Lehmer inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v288 origin](../../claims/Yin_C_G0147_v288.md#origin) | Earlier triple exponential estimate, new objective and attribution at the mathematical scope. |
| [Finding](#finding) | [v288 box](../../claims/Yin_C_G0147_v288.md#box) | Full hypotheses, primitive normalization and uniform simultaneous bound (1) without powering. |
| [Finding](#finding) | [v288 flag](../../claims/Yin_C_G0147_v288.md#flag) | Saturated tori, residuals, last exceptional level, new gcd and orders of both divisors. |
| [Finding](#finding) | [v288 derivative](../../claims/Yin_C_G0147_v288.md#derivative) | Integral tangent vectors, derivative separation, zero-order case, group count and coefficient bounds. |
| [Finding](#finding) | [v288 height](../../claims/Yin_C_G0147_v288.md#height) | Rational components, both intersections, (2)–(3), nontorsion hypothesis and absorption of the logarithm. |
| [Finding](#finding) | [v288 count](../../claims/Yin_C_G0147_v288.md#count) | Maximal minor, translated polytopes, cosets and common multiplicities in (1). |
| [Finding](#finding) | [v288 sparse cases](../../claims/Yin_C_G0147_v288.md#sparse) | Small and remaining positive measures in (4), arbitrary exponents and the bounds for two Laurent polynomials. |
| [Finding](#finding) | [v288 poles](../../claims/Yin_C_G0147_v288.md#poles) | Entire statement and proof of (5), term count, multiplier, coefficient square sum and integral moments. |
| [Finding](#finding) | [v287 flag](../../claims/Yin_C_G0147_v287.md#flag) | Prefix lattices, degree bounds (2) and the image of the parametrized curve. |
| [Finding](#finding) | [v287 upper bounds](../../claims/Yin_C_G0147_v287.md#upper) | Reduced projective heights from coefficient lengths, torus height and comparison constants. |
| [Finding](#finding) | [v287 lower bound](../../claims/Yin_C_G0147_v287.md#lower) | Complementary minors and the derivation of (4) for a nontorsion hypersurface and its rational orbit in both dimension ranges. |
| [Finding](#finding) | [v287 constants](../../claims/Yin_C_G0147_v287.md#constants) | Degree ratio and upper prefix estimate only. |
| [Finding](#finding) | [v285 pole estimate](../../claims/Yin_C_G0147_v285.md#gap) | Comparison with (A), reduced pair height and radial limiting argument. |
| [Finding](#finding) | [v285 box](../../claims/Yin_C_G0147_v285.md#box) | Shared generators, signs, rank, support radius and lengths in (B). |
| [Finding](#finding) | [v285 multiplier](../../claims/Yin_C_G0147_v285.md#statement) | Identity (1), normalization of the cost, sole simple pole and monic circle-root case. |
| [Finding](#finding) | [v285 radial estimate](../../claims/Yin_C_G0147_v285.md#proof) | Formal continuation and (4) for the integral series, including the variation and logarithmic mean bounds. |
| [Finding](#finding) | [v204 separation](../../claims/Yin_C_G0147_v204.md#separation) | Support estimate (2) with one surviving nontorsion divisor and unrestricted cyclotomic corrections. |
| [Finding](#finding) | [v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Disjoint increments and size of the final translated box. |
| [Finding](#finding) | [v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Height parameters, entropy collision on a shared set and sizes of both differences. |
| [Finding](#finding) | [v201 meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Rationality, integral normalization and pole mass equality in (2)–(3). |
| [Finding](#finding) | [v201 moments](../../claims/Yin_C_G0147_v201.md#moments) | Integral moments, total variation budget, distinct nonzero exterior contributions and finite positive logarithmic sum. |
| [Finding](#finding) | [v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Actual poles, normal convergence and radial transform bound after (4). |
| [Finding](#finding) | [AAS25 U001](../literature/AAS25/Yin_U001.md#number-field) | Descent by normalized Galois conjugates of a common prime. |
| [Finding](#finding) | [AAS25 U002](../literature/AAS25/Yin_U002.md#inputs) | Lattice minors and covolumes, heights, nonnegativity and arithmetic Bézout over the same field. |
| [Finding](#finding) | [AV12 U003](../literature/AV12/Yin_U003.md#minimum) | Rational hypersurface obstruction index and essential minimum in ambient dimension at least two. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Nontorsion point of degree at least two on the one-dimensional lift. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros and multiplicities. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Complete rational orbits of roots of unity and monic integral cyclotomic factors. |
| [Finding](#finding) | [R2487](Yin_R_G2487_v1.md#finding) | Unchanged prefix, height and projection inputs of v287 and the source qualifications. |
| [Finding](#finding) | [R2485](Yin_R_G2485_v1.md#finding) | Reduced height, box and multiplier estimates in v285. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Support lower bound of v204 for arbitrary corrections and presentations. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Shifts and rounding in v203 for normalized arclength. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Meromorphic rationality, normalization and moment transform in v201. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Origin locator only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted question on total logarithmic measure. |
