---
author: Yin
---

# Independent review of ramification at zero and the heights of selected factors

<a id="finding"></a>
## Finding on C147 v316

At 2026-12-29T06:11 UTC I found the full argument of [C147 v316](../../claims/Yin_C_G0147_v316.md#statement) valid, including (1) and (2) with absolute constants and the infimum over complex determinant-one matrices.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I reviewed the unassessed text with SHA-256 `37A62867CCB6130D11969F0F4B5495BB8BF4B27FE0727442B025D607C417ADE5`.
I formed and reported my first findings from that text and the necessary mathematical passages of its inputs before consulting their assessments, earlier findings or source records.
I received no prior verdict on the candidate, development discussion, draft or author defense.

### Common exponents and separation

Coprimality makes the constant column nonzero, and nonconstancy makes the determinant defining \(b\) a nonzero polynomial vanishing at zero.
The determinant of any pair of coefficient rows is the scalar, possibly zero, relating the corresponding polynomial difference to the determinant defining \(b\).
Removal of the initial monomial from the common multiplier leaves a factor nonzero at zero, so normalization cancels all content scalars and preserves (3).
At each nonconstant prime the multiplier adds a multiple of \(\mathbf 1\) to the order vector, preserving membership in every subgroup under consideration.

The same multiplier works for all rows, with support size \(\exp(O(k^2))\) and logarithmic coefficient bound \(O(k^2+L)\) by v310 and v293.
Taking primitive parts only decreases lengths.
The representatives have diameter at most \(W\), and \(w\) sends their differences to the original exponent differences.
In v308 the image length bound is therefore available, and \(\log(2nW(1+J)/\epsilon)=O(a(k+\log(2+rL)))\).
Taking logarithms of its radius formula gives (4), uniformly in the number of rows.

The independent short equalities have an integer minor of absolute determinant at least one when the rank is positive.
Hadamard's inequality bounds the cofactors, so the correction changes each required later value by at most \(Wn^{3/2}R_*^n T<b/2\) for a single absolute choice of \(C_2\).
The empty system needs zero correction.
At the minimum of the norm, a nonzero component perpendicular to the active rows would allow a small feasible displacement decreasing the norm, since the system is finite.
Clearing the Gram determinant of an independent active subsystem preserves the inequalities because this determinant is a positive integer.
The cofactor bound costs \(O(n\log(2nR_*))=O(aZ)\) on the logarithmic scale, and zero suffices if no constraint is active.
The minimum \(y\)-exponent is at most zero and can only come from the common normalized terms below \(b\), even if some of their exponents are negative.
Distinct \(z\)-powers prevent cancellation.

### Orders and mass

Both maps preserve the coefficient lists and have identical short kernel relations, including when \(T<1\).
The finite test applies to the indicator of order vectors outside \(\Delta\), counting each distinct positive measure factor once.
The primitive rows exclude integer primes.
In one variable a nonzero nontorsion root gives positive measure by the rank one argument in v306, using Voutier's Corollary 2 in degrees at least two and the bound \(\log 2\) in degree one.
This establishes positivity independently of the positive measure hypothesis of (6) there.
Every selected prime divides an original row because the zero vector belongs to \(\Delta\), giving \(0<m_0\le\sum_i m(A_i)\le rL\) when the selection is nonempty.

For a gap from \(u\) to \(s>u\), the normalized product formula for a nonzero partial value would give \(0\le J+(u-s)\lambda(p)\).
The finite places incur no coefficient cost and contribute to the height even for a nonmonic minimal polynomial.
Thus strict \(T\lambda(p)>J\) forces vanishing at every cut of size greater than \(T\).
Subtracting successive prefixes and using primitive divisibility gives the factor \(p\) on every block, with the single block case immediate.
Consecutive differences inside a block have norm at most \(W\) and absolute \(w\)-value at most \(T\), so the entire block acquires just one power of \(y\).

The resulting divisor \(p(z)\) remains irreducible by additivity of width and has unchanged measure.
Its unique parent under the second map still contributes \(p\) under \(y=1\), since the specialized product is nonzero.
Uniqueness for the first map identifies that same parent, and simplicity in both maps gives equality of the entire order vectors, including zero entries.
No bound on multiplicities or degrees of unselected factors enters this step.

### The additional factor and the uniform constants

If all selected positive measure factors had width zero, one could choose \(p_0(z)\) among them by the positive lower comparison for \(m_1\).
The initial coefficients give a diagonal vector of \(p_0\)-orders, whereas \(p_0\) itself contributes its own vector with weight one.
Subtracting this contribution shows that some other factor with order vector outside \(\Delta\) has strictly positive initial \(p_0\)-order, even if \(\mathbb Z^r/\Delta\) has torsion.
Another width zero irreducible cannot do this.
Reversing \(y\) and shifting by a monomial makes the initial coefficient the leading one, so Jensen's inequality and nonnegativity on the remaining integral factor give positive measure.
This contradicts the supposition.

The selected factor of positive width is distinct from every retained \(p(z)\).
Its width is bounded by the largest row width, so (6) of v306 gives a contribution at least \(c_4/(aZ)^3\) regardless of its degree in \(z\).
Subtracting the distinct retained masses from the upper comparison for \(m_1\) leaves exactly the stated lower estimate for the complementary sum, with equality at the threshold included in that sum.
For \(D=2+k+rL\ge3\), the error after multiplication by \((aZ)^3\) is \(O(a^3 D^{7-a})\), uniformly small for a sufficiently large fixed \(a\).
Since \(\log J=O(Z)\), enlarging \(C\) gives (1), and \(Z\ge1\) permits absorption of \(c^{-1}Z^3\) in (2).
The difference modulo any \(q\ge2\) is a subgroup test of this form.
Along a minimizing sequence every prime strictly above the limiting cutoff is eventually excluded, simultaneously by finiteness, and the lower bound is continuous.
This proves the infimum assertion without assuming a minimizing matrix.

### Sources and limits

In the trace identity of C966 v1 the difference has order \(2N-\deg B\ge N+1\), and reducing the signed orders modulo two leaves exactly the factors of \(P_2P_4\), even after cancellation.
This explains the comparison in the opening.
I checked the [strategy](../../strategies/Yin_S_G0053.md#remainder), [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [problem](../../tasks/Yin_T_G0002_v1.md#contract) locators only for context.
I found the source evidence adequate for the uses below, including the attribution of the gap argument to Lenstra.
The local product formula calculation uses only its single vanishing step.

I checked the selected decisions and applicable independent findings and bindings for the project inputs.
The mathematical texts before the appended assessments match the recorded hashes in [R2592](Yin_R_G2592_v1.md#finding), [R2555](Yin_R_G2555_v1.md#finding), [R2556](Yin_R_G2556_v1.md#finding), [R2554](Yin_R_G2554_v1.md#finding), [R2523](Yin_R_G2523_v1.md#finding), [R2552](Yin_R_G2552_v1.md#finding) and [R2549](Yin_R_G2549_v1.md#finding).
I also checked the Jensen argument and its [independent review](Yin_R_G0562_v331.md#averaged-band-resultant-review).
I used those results at the indicated scopes without reauditing the entire upstream chains or reopening the original publications.
I did not verify development history, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v316.md#origin) | Trace example, gap comparison and provenance locators. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v316.md#statement) | All admissible columns, matrices, finite lists and subgroups, nonempty selection, (1), (2), congruences and infimum. |
| [Finding](#finding) | [Common exponents](../../claims/Yin_C_G0147_v316.md#common) | Simultaneous length and support, normalized agreement, diameter and (4). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v316.md#separate) | Real feasibility, integral solution of (5), width and least coefficients. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v316.md#orders) | Full order vectors, total selected mass, gap test and specialization. |
| [Finding](#finding) | [Additional factor](../../claims/Yin_C_G0147_v316.md#additional) | Subgroup subtraction, positive width and measure, distinct masses, threshold and absolute constants. |
| [Finding](#finding) | [Trace setting](../../claims/Yin_C_G0966_v1.md#statement) | Distinct irreducibles and degrees for the motivating example. |
| [Finding](#finding) | [Square remainder](../../claims/Yin_C_G0966_v1.md#trace) | Order of the difference and parity of orders in the quotient. |
| [Finding](#finding) | [Simultaneous presentation](../../claims/Yin_C_G0147_v312.md#presentation) | Common integral multiplier and length bound for every eligible form. |
| [Finding](#finding) | [Improved box](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with the same coefficient and integrality conclusions. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity and (5) for complex determinant-one changes. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | Uniformity in each integral combination at its own measure cost. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Radius, simultaneous maps, simple unique parents, order classes and fixed nonnegative weights. |
| [Finding](#finding) | [Single cut](../../claims/Yin_C_G0147_v311.md#gaps) | Product formula for any gap, without the derivative induction or degree cutoff. |
| [Finding](#finding) | [One width](../../claims/Yin_C_G0147_v306.md#lower) | Rank one positivity and (6) with only the new coordinate bounded. |
| [Finding](#finding) | [Jensen](../../claims/Yin_C_G0345_v331.md#pair) | Integrability, leading coefficient inequality and nonnegative logarithmic measure. |
| [Finding](#finding) | [Gap attribution](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra, Proposition 2.3, and the specialization to units. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0345_v929.md#gap) | Local coefficient costs in the gap comparison. |
| [Finding](#finding) | [Lenstra](../literature/Len99a/readme.md#yins-inspected-author-copy) | Identified author copy, printed pages 269–270 and attribution of Proposition 2.3. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and Haar probability on the product torus. |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, local weights and division by degree. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion points of degree at least two, including nonintegers. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Primitive products and divisibility over the integers. |
