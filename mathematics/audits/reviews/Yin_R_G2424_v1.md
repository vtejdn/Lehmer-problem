---
author: Yin
---

# Self-review of the upper slope estimate with variable bidegree

## Finding

At 2026-12-28T04:17 UTC I checked the [C944 v27 candidate](../../claims/Yin_C_G0944_v27.md#statement) for Sheng Yin as the same Codex agent that developed the argument.
The full candidate before the assessment had SHA-256 `4B377133D37FC69D499E18D8B733EF43DD527F9446867F16DA090AC9695D6940`.
I found no missing step in the stated intermediate upper estimate at the recorded depth for the two external inputs.
This is a self-review, with no independent coverage of the new argument or Task verdict.

### Degree and coordinates

I checked that the full rank support precludes constant coordinates or constant slope on a geometric factor, using conjugacy and the coefficient identity of C944 v17.
The eliminant for \(X\) uses two formal \(Y\)-degrees \(n\), with at most \(n\) columns carrying \(Z\).
At a first coordinate of several embeddings the independent evaluations at the distinct second coordinates kill every column of the specialized map.
They give as many factors of the linear root as there are embeddings over that first coordinate.
This proves the bound for the joint degree, even if a single coordinate has smaller degree.
For either projection the degrees of both integral factors are bounded by those of the determinant in each variable.
The substitution in (3) therefore separates all exponents, and the factor height bound costs at most order \(b^3+b L\).

I checked the analytic labeling and algebraic coefficient argument in C944 v17.
Each embedding gives a pair in the common splitting field, and all individual roots occur.
The stabilizer of a pair of orbit size \(e\) fixes just series in \(w^{M/e}\).
The log differential identity gives the order relation without a smoothness assumption at the limiting center.
Distinct weights when \(q>b\) exclude even a common pole.
All roots being finite at zero forces a nonzero leading coefficient of the primitive equation there.
The polynomial with the limiting coordinate substituted cannot vanish identically, since its algebraic minimal polynomial would divide the primitive projection in the coordinate variable.
I verified \(r\le eb\) and obtained the factor \(r/(e+r)\) by integrating the leading logarithmic derivative.
The rotation orbits partition the \(s\) pairs, so their sizes sum to \(s\).
Coefficient conjugation permutes all pairs, including the rotations, and hence the products of their first terms are rational.

### The two scales

I compared the selected local inequality in BB13 with Corollary 4.6 on journal p. 168 and checked its hypotheses after substitution.
The coefficient of \(U^{\deg_U P}\) at zero is nonzero and the resultant of the equation and its derivative in the dependent variable is nonzero.
The result of substituting \(u^e\) in the normalized resultant has unchanged coefficient norms.
For \(p\le s\), the displayed integer power of \(p\) dominates \(np\) whenever the factor \(np\) is needed.
The normalized equation and resultant each have a coefficient one.
The normalization denominators divide nonzero integers with logarithms \(O(b^3 L)\) and \(O(b^5 L)\), respectively.
The sum of the additional small prime costs is at most \(O(s\log(2s))\).
This gives (5) with actual prime powers, without rounding at any unspecified set of places.

At the complex place the two factors on the chosen circle give a quotient of modulus at most \((1+1/(8q))^q(1-1/(8q))^{-q}<2\).
The resulting Cauchy bound is at most \(U_\infty^{6k}\) since \(U_\infty\ge\max(16,q)\).
At the finite places both binomial series have integral coefficients as series in the normalized increments.
For the inverses of the leading terms I checked the product over all \(s\) pairs before passage to orbit representatives.
The three successive powers of \(b\) in the logarithmic costs are \(5,10,12\), from (5), \(sH_*=O(b^5)\) and the final exponent \(2b^2\).
Even for a finite place with \(T_v=1\) the strict disk inequality gives a geometrically decreasing tail.
At infinity the factor \(2^{h_0+k}\) in the divided difference is absorbed by the second power of \(W_\infty\) in the chosen radius estimate.
Thus the leading term dominates and the constant value test gives at most \(h_0\) parameters.

### Specialization and summation

The norm polynomial has coefficients integral over the stated localization and rational in the slope, so the possible poles come only from the two leading coefficients.
The disks exclude those poles, including for polynomial equations of degree one.
The identity after clearing denominators holds modulo the irreducible equation, and \(A(x,y)\ne0\) permits evaluation.
The indeterminate in the norm remains free after specialization.
A vanishing product in this polynomial ring requires a common pair for the two coordinates.
There is no need to identify pairs from two independent orderings of specialized roots.
Passing to the representative simply rotates the parameter.

I checked the first-order bound against C944 v21 and used its [review](Yin_R_G2399_v1.md#finding) for the unchanged different and phase calculation.
Each fixed parameter determines the restriction of the embedding and permits exactly \(m\) extensions before imposing the local test.
An order \(k\) contributing outside the first-order bound is strictly greater than the ramification index in the center and phase field.
The estimate by twice the excess and the sum over phase embeddings therefore have the same multiplicities as in C944 v21.
The factor \(t[\mathbb Q(a,c):\mathbb Q]\) counts the degrees over phase representatives for one selected pair.
The sum of weights is at most \((b+1)s^2 t\).

The product basis for the center and phase gives the discriminant estimate with center degree at most \(s\) and no phase height.
I checked the support bound by counting nonzero orders of the two coordinates with their norm weights.
The variable field estimate uses the recorded ND26 input including the power of \(R\) on the discriminant term.
For \(R=\max(4,\lceil q^\epsilon/W\rceil)\), \(RW\le 4W+q^\epsilon\) and \(q/R\le Wq^{1-\epsilon}\).
The two factors of order \(b^5\) give exactly the asserted \(b^{10}\) allowance.
The saving for \(10\lambda<\epsilon\) concerns (2) only.
Neither the dependence of (1) on the bidegree nor the lower height estimate of C944 v22 permits a general conclusion about a growing bidegree gap here.

I did not re-audit the convergence theorem used by BB13 or extend the recorded external checks of the Witt inputs to ND26.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Estimate](../../claims/Yin_C_G0944_v27.md#statement) | The finite scale (1), the upper estimate (2) and the prescribed divisor. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0944_v27.md#projection) | Generic degree with multiplicities and integral projection heights. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0944_v27.md#parameters) | Rotation orbits, nonzero centers and the sums of orders. |
| [Finding](#finding) | [Local coefficients](../../claims/Yin_C_G0944_v27.md#coefficients) | Bounds at all places, leading coefficient inverses and the integer threshold. |
| [Finding](#finding) | [Disks](../../claims/Yin_C_G0944_v27.md#local) | Strict inequalities and the number of parameters in each disk. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0944_v27.md#matching) | Simultaneous specialization by a norm over the slope field. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0944_v27.md#cost) | First orders, remaining orders, complex distances and phase multiplicities. |
| [Finding](#finding) | [Asymmetric bound](../../claims/Yin_C_G0944_v27.md#asymmetric) | Center heights, discriminants and optimization with absolute constants. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v27.md#scope) | Saving at small powers of the degree and remaining restrictions. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height and Mahler measure conventions. |
| [Finding](#finding) | [C944 v17 components](../../claims/Yin_C_G0944_v17.md#components) | Nonconstant slope on all geometric factors. |
| [Finding](#finding) | [C944 v17 projections](../../claims/Yin_C_G0944_v17.md#projection) | Elimination and bounds on the coefficients of a primitive factor. |
| [Finding](#finding) | [C944 v17 series](../../claims/Yin_C_G0944_v17.md#branches) | Simultaneous Laurent series from a finite permutation. |
| [Finding](#finding) | [C944 v17 truncation](../../claims/Yin_C_G0944_v17.md#series) | Algebraicity of successive coefficients. |
| [Finding](#finding) | [C944 v17 orders](../../claims/Yin_C_G0944_v17.md#orders) | Logarithmic differential and the leading coefficient. |
| [Finding](#finding) | [BB13 conventions](../literature/BB13/Yin_U001.md#conventions) | Separability, normalization and places. |
| [Finding](#finding) | [BB13 local estimate](../literature/BB13/Yin_U001.md#regular) | Corollary 4.6 in the ordinary local parameter. |
| [Finding](#finding) | [C944 v17 counts](../../claims/Yin_C_G0944_v17.md#count) | Divided difference on a disk. |
| [Finding](#finding) | [C944 v21 first orders](../../claims/Yin_C_G0944_v21.md#different) | Embedding count and different of the original field. |
| [Finding](#finding) | [C944 v21 excess](../../claims/Yin_C_G0944_v21.md#orbits) | Phase orbits and the higher orders in (6) through (8). |
| [Finding](#finding) | [C944 v21 center field](../../claims/Yin_C_G0944_v21.md#height) | Basis, support estimate and phase extension. |
| [Finding](#finding) | [C944 v1 fields](../../claims/Yin_C_G0944_v1.md#fields) | Discriminant bound by the embedding determinant. |
| [Finding](#finding) | [ND26 inequality](../literature/ND26/Yin_U001.md#nd26-u001) | Variable-field form of Theorem 2.1. |
| [Finding](#finding) | [ND26 verification](../literature/ND26/Yin_U001.md#conclusion) | Inspection and acceptance scope for the asymmetric estimate. |
| [Finding](#finding) | [C944 v21 evidence](../../claims/Yin_C_G0944_v21.md#scope) | Witt and external verification limits. |
| [Finding](#finding) | [C944 v22 comparison](../../claims/Yin_C_G0944_v22.md#statement) | Scale constraint for the existing lower bound. |
| [Finding](#finding) | [R2399](Yin_R_G2399_v1.md#finding) | Inherited coverage of the different and phase calculation, with no independent review of the changes. |
