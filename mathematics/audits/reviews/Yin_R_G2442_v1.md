---
author: Yin
---

# Independent review of determinants with partial torsion orbits

## Finding

At 2026-12-28T06:23 UTC an isolated review agent for Sheng Yin checked the full statement and argument of [the mixed determinant comparison](../../claims/Yin_C_G0955_v2.md#test) at SHA-256 `5E276A81935A0CF26D06D754EE5AFA12F71E2B4B2FE8852578C12B7EDAB83E69`.
The reviewer had no part in developing the proof and communicated an initial finding from the fixed text before checking the cited comparisons and source evidence.
No prior verdict, working draft or development discussion entered the review.
The argument establishes (1), the assertions about products and both scalar consequences under the stated nonvanishing hypothesis.
Its obstruction concerns the specified determinant estimates and leaves the unrestricted question open.

### The quantifiers in the comparison

Expanding the product of the two rectangular matrices by multilinearity kills repeated intermediate indices by alternation.
For a surviving set, the first minor needs exactly \(k_i\) indices over each base and the second needs exactly \(n_\chi\) over each character.
Reordering therefore gives the stated signed products, and \(D\ne0\) ensures at least one such product survives.
At each infinite place the same expansion against the complex adjoint squares the absolute minor values.
All the \(G_{i,v}\) are positive because a surviving product supplies a nonzero minor at every base.
If the weights bound the individual row segments, each block volume is at most \(G_{i,v}\) by termwise monotonicity.
Orthogonalizing the rows against earlier blocks can only shorten their successive perpendicular components, proving the bound for the full volume.

With the specified local degrees, both expressions for \(b(a)\) equal \(\log|N_{K/\mathbb Q}(a)|/[K:\mathbb Q]\) by factoring the principal fractional ideal and counting embeddings with multiplicity.
The ultrametric minimum uses every surviving product at each finite place, so it is bounded above there by the contribution of any one fixed \(s\).
Summing and applying the norm identity to \(f_s\) gives
\[
 e^{2(B-U-R_s)}
 \le \prod_{v\mid\infty}q_{s,v}^{\lambda_v}
 \le \sum_{v\mid\infty}\lambda_v q_{s,v}.
\]
The last step uses \(\sum_{v\mid\infty}\lambda_v=1\), including complex places with their local degree two.
At each embedding distinct assignments select distinct summands of the expanded denominator, so the sum of the right sides over \(s\) is at most one.
This proves (1) even for positive trial weights without any norm bound.
In particular \(B-U\le\min_s R_s\), and if every \(R_s\le0\) the upper bound is at most \(-\tfrac12\log|\mathcal S|\).
Strict improvement past zero needs more than that loss, with the corresponding weighted sum of losses for nonnegative combinations.

### Coefficients and scalar orbits

The monomial in the independent variables records every \(S_i\), hence its coefficient is the entire signed product.
After division by a coefficient of maximal local modulus each polynomial reduces to a nonzero polynomial over the residue field.
Their product is nonzero even with shared variables, proving additivity for exact coefficient minima.
The argument holds in a common normal extension for conjugate factors, since extending the field preserves the summed local weights over each original place.
Permuting variables preserves distinct monomials within each factor, whereas identifying them or evaluating at one can merge terms.

The scalar multiplier depends only on the exponent pairing modulo \(p\), even when that pairing vanishes identically.
The degrees in a nonempty class are \(c+ph\) for \(0\le h<n_c\), giving the asserted row prefactor and ordinary Vandermonde.
The alternating character determinant contains every row difference over the integers, and each difference has finite contribution \(\log p/(p-1)\) by the cyclotomic product and the unit quotients.
Distinct \(p\)-th powers make all singleton allocations survive, giving the multinomial count.
Full orbits force all characters at each base, with one Fourier modulus \(p^{p/2}\) per base and row exponent \(\sum_{c=0}^{p-1}c=p(p-1)/2\).
Coincident powered bases for complete orbits would give zero determinant and are excluded.
The character count alone forces uniqueness for full orbits of any finite abelian group under \(D\ne0\).

### Total measure and scope

Counting extensions of each conjugate gives the mean positive logarithm \(\mu/d\), unchanged by inversion because the unit has zero mean logarithm.
Subadditivity bounds the mean positive logarithm of \(z_i\) by \(L_i\mu/d\) without any independence assumption.
Multiplying all weights at one base by a common scalar multiplies its volume by the scalar to power \(k_i\).
Thus the trial weights give precisely the proposed numerical threshold for \(U\).
If \(B\) exceeds it, every assignment has positive \(R_s\), hence a positive component for some class that may depend on \(s\).
Replacing \(N-1\) by \(p(n_c-1)\) weakens that strict test since \(t\ge0\).
In the untwisted minor the prefactor is a unit at every finite place, and the remaining row norm is at most \(\sqrt{n_c}\max(1,|z_i|_v)^{p(n_c-1)}\).
Hadamard and the same mean estimate contradict \(\mu\le t\).
A class with \(n_c=1\) cannot pass the strict test because its unit minor has zero finite contribution.
For the irreducible quadratic in the example the two unit terms sum with signs to \(-(x+x^{-1})=-2^k\), while the larger root exceeds \(2^{k-1}\).
This verifies the possibility of unbounded cancellation with growing measure.

### Source scope

The recorded Bilu–Gun–Hong normalization matches the absolute values and weights throughout.
The Knill and Smyth source records corroborate the elementary determinant conventions used above.
The earlier project comparisons motivate the construction and supply no unproved estimate here.
I checked those interfaces and the recorded source passages at the scopes below without reauditing the earlier theorems, reopening the original PDFs or verifying the draft history.
I found no missing substantive source input.
This review covers neither a general bound on cancellation nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0955_v2.md#origin) | Motivation, comparison classes and limitation of the obstruction. |
| [Finding](#finding) | [Determinant test](../../claims/Yin_C_G0955_v2.md#test) | Full hypotheses, expansion, finite minima, block volumes, inequality (1) and consequences. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0955_v2.md#products) | Exact coefficient minima, overlapping variables, conjugates, permutations and specialization. |
| [Finding](#finding) | [Scalar orbits](../../claims/Yin_C_G0955_v2.md#univariate) | Residue minors, local factors, counts and full orbit formula. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0955_v2.md#measure) | Trial threshold, individual residue tests and quadratic cancellation example. |
| [Finding](#finding) | [Local weights](../literature/BGH21/Yin_U001.md#normalization) | Absolute values, local degrees and normalized height in the recorded v5 convention. |
| [Finding](#finding) | [Minor expansion](../literature/Kni14/readme.md#edition) | Ordinary Cauchy–Binet and the conjugation needed for a complex Gram matrix. |
| [Finding](#finding) | [Vandermonde estimate](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Row norm mechanism of (33) for degree at least two, with one column checked directly. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0954_v4.md#translation) | Coordinatewise torsion action as motivation only. |
| [Finding](#finding) | [Weighted powers](../../claims/Yin_C_G0147_v280.md#statement) | Single unit and specified prime contributions in the comparison. |
| [Finding](#finding) | [Rational powers](../../claims/Yin_C_G0147_v284.md#comparison) | Complete orbits over one base orbit and the selected local terms. |
| [Finding](#finding) | [Complete Fourier determinant](../../claims/Yin_C_G0345_v404.md#determinant) | Fourier evaluation in (2) as a comparison only. |
| [Finding](#finding) | [Projected minors](../../claims/Yin_C_G0226_v1.md#projection-cost-identity) | Real minor squares and projection compared with the complex block calculation. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and distinction from the unrestricted gap. |
