---
author: Yin
---

# Sparse initial presentations over arbitrary number fields

<a id="finding"></a>
## Independent review of the finite Taylor segment

At 2026-12-29T11:10 UTC I found **no mathematical gap** in [C975 v3](../../claims/Yin_C_G0975_v3.md#statement), including (1), (2) and the equality of coefficient fields for the constructed pair.
This holds for every number field \(K\), every \(U,V\in K[z]\) with \(U(0)\ne0\), every integer \(n\ge1\) and every real \(s\ge0\).
The estimate depends on \(H(s)+(n-1)s\) and requires neither coprimality nor integrality.
This finding concerns the intermediate Claim alone and gives no Task completion verdict.

Sheng Yin is the human record author.
I worked in a separate Codex context with no role in developing or repairing the argument.
I received the fixed candidate and the review instructions without development dialogue, author defenses or prior verdicts.
I formed and reported initial findings from the candidate and the necessary mathematical inputs before consulting their decisions and R2221.
I checked the two clarified introductory comparisons against the same inputs and verified that the argument was unchanged.
The reviewed working file before assessment had SHA-256 `145EB2F12393D2B07F14A5F9E6D8220BFFF2FAEA8585673825A189826886A4EF`.

### Height and common translates

Write \(D=[K:\mathbb Q]\).
At a prime above \(\ell\) of ramification index \(e\) and residue degree \(f\), the local weight \(ef/D\) times \(\log|x|_v\) equals \(-\operatorname{ord}_v(x) f\log\ell/D\).
Summing and using the norm identity, extended to fractional elements by subtraction, gives the negative of the mean log modulus over all embeddings, counting conjugate embeddings separately.
This checks the product formula with signed finite terms.
Only the complex polynomials are dilated.
The joint logarithm is bounded above and dominates \(\log|U^\sigma(rz)|\), integrable even at circle zeros with mean at least \(\log|\sigma U(0)|\).
Since \(C_v\ge |U(0)|_v\), this proves \(H(s)\ge0\).

The real part of the analytic Poisson integral of the joint logarithm majorizes both polynomial log moduli.
For an interior root \(b\) use \(|1-\bar b z|^2-|z-b|^2=(1-|b|^2)(1-|z|^2)\).
Exterior factors have harmonic log moduli through the circle.
For a boundary factor the radial log moduli converge in \(L^2\) because the nonconstant Fourier coefficients are bounded by \(1/|k|\) at frequency \(k\).
The exponential denominator has no disk zero and takes value \(e^{L_\sigma}\) at zero.
Orthogonality on smaller circles and monotone convergence give squared coefficient sum at most one for each quotient.
This uses no reality condition on the coefficients.

One averaged mass of total at most two suffices, even with infinite support.
In C147 v203 each failed box adds a disjoint set of mass greater than \(\epsilon\), so there are at most \(d_0=\lceil 2/\epsilon\rceil\) enlargements.
Doubling the box costs at most \(2^{d_0}<(3/2)^J\) in cardinality, giving the required adjacent ratio in the \(J\) steps from \(Jb\) to \(2Jb\).
The final box parameter satisfies \(b\le(2J+1)^{d_0}\), hence \(2|S|\le2(4Jb+1)^{d_0}\le N(H)\).
Translating both sets preserves the mass bound and permits nonnegative shifts.
With \(J=2d_0+2\) this gives \(\log N(H)=O(d_0^2\log(2d_0))\) and the stated double exponential.

### The row bound and the determinant

Under the proposed failure of contact, dependence of the first \(j\) columns on rows \(0,\ldots,a_j+n-1\) would give a nontrivial combination of order at least \(a_j+n\ge a+n\) for its own least used shift \(a\).
Thus the full matrix already has rank at least \(j\) on this prefix, proving (2) even for repeated shifts.
An exact relation also contradicts the proposed failure.

Write \(R_i\) for the original row and \(D_r=\operatorname{diag}(r^{-a_k})\).
After dilation and before division, row \(i\) is \(r^i\sigma(R_i)D_r\).
All rows before \(i_j\) remain in the span of the earlier retained rows under these invertible scalings.
Division then acts on retained rows by a lower triangular matrix with diagonal \(e^{-L_\sigma}\).
This applies after restricting to any set of columns, with the column factors taken only over that set.
For the full nonzero determinant the finite bound and (2) give
\[
 \mathbb E_\sigma\log|M'_\sigma|
 \ge -p\gamma-p\mathbb E_\sigma L_\sigma-s\sum_j(i_j-a_j)
 \ge -pH .
\]
The mean squared norm of row \(i\) after division is precisely \(\sum_{a\in S}w(i-a)\), bounded by two because the shifts in \(S\) are distinct.
At least \(p/4\) of the distinct retained rows lie outside \(T\).
The determinant is nonzero at every embedding, so all these row norms are positive.
Bounding the determinant by the product of the norms and applying log concavity to their squares gives
\[
 p^{-1}\mathbb E_\sigma\log|M'_\sigma|
 \le \tfrac18\log\epsilon+\tfrac12\log2=-2(H+2)+\tfrac12\log2<-H .
\]
This contradiction requires no bound on the diameter of \(S\).

### Recovering a normalized pair

Keep the columns used by a successful combination, subtract the least shift and discard shifts now at least \(n\).
The relation survives through degree \(n-1\) and retains a nonzero coefficient at shift zero.
The constant row would rule out a lone unshifted \(U\) there.
Consequently the unshifted \(V\) lies in the span of the other columns.
The zero segment, including \(V=0\) or rank zero, allows \(A=1,B=0\).

For positive rank \(q\), a basis of the other columns together with this \(V\) has a one-dimensional kernel.
The signed minors annihilate the first \(q\) independent rows by expansion with a repeated row, hence also every row in their span.
The minor omitting this \(V\) is nonzero.
For each such minor the sum of retained indices minus the sum of its selected shifts is at most \(q(n-1)\).
The transformed columns have norm at most one, so undoing division and dilation gives \(e^{q(L_\sigma+(n-1)s)}\) as an upper bound for every minor at that embedding.
Together with \(C_v^q\) at finite places this gives height at most \(qH\), unchanged by normalizing the coefficient of \(V\) to one.
Distinct shifts within each type give at most \(q+1\le p\) terms without adding coefficients, and all exponents lie in \([0,n-1]\).
The estimates include \(n=1\), \(s=0\) and \(H=0\).

Multiplication by \(1/U\) on \(K[z]/(z^n)\) is invertible.
The new columns are defined over \(F=\mathbb Q([z^j](V/U):0\le j<n)\).
Ranks are preserved on extending \(F\) to \(K\), so uniqueness for this fixed selection and normalization gives the relation over \(F\).
Conversely \(B/A\) recovers the first \(n\) coefficients, proving equality of fields for this pair.

### Source coverage and limits

I found no unresolved source issue at the interfaces used here.
I checked the selected decisions and the relevant proofs in C904 v284 and C147 v199 and v203.
Their mathematical bodies through the last prose newline match the three digests in R2221.
I checked the external conventions and the centered Jensen formula using the recorded source inspections, including the qualification about the electronic theorem display in Hay59.
I did not re-audit the original external proofs.
C147 v319 uses integer input polynomials and C972 v3 uses integral inputs over a field of bounded degree with denominator constant one.
I checked these comparisons without rechecking the separate counting or trace theorems.
No multivariate lifting, relative degree test or full-chain review of Lehmer's problem enters this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C975 v3 statement](../../claims/Yin_C_G0975_v3.md#statement) | All quantifiers, radius, heights, (1), degree independence, comparisons and choice of coefficient field. |
| [Finding](#finding) | [C975 v3 pivots](../../claims/Yin_C_G0975_v3.md#pivots) | Averaged mass, simultaneous shifts, prefix ranks, (2), dilation, division and the two determinant estimates. |
| [Finding](#finding) | [C975 v3 relation](../../claims/Yin_C_G0975_v3.md#relation) | Least shift, truncation, constant term, minors, counts, height, zero segment and equality of fields. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | Joint and projective heights in (1), number field scope and the exact function in (3). |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | Analytic division for complex polynomials, squared sums and triangular action on minors. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | Common sets for the mean mass, sizes, exceptional rows and determinant bound. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization including circle zeros and the coefficient bound. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass, termination and translation in (2). |
| [Finding](#finding) | [C904 v279 heights](../../claims/Yin_C_G0904_v279.md#statement) | Formula (1) and projective convention only. |
| [Finding](#finding) | [C904 v275 local count](../../claims/Yin_C_G0904_v275.md#layers) | Local degree and norm identity (16) with extension by subtraction. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2), centered lower bound and boundary zeros. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, integral prime orders and normalized local weights. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, absolute values and embedding multiplicities. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8, sum of local degrees for number fields. |
| [Finding](#finding) | [C147 v319 rounding](../../claims/Yin_C_G0147_v319.md#local) | Integer inputs and truncation in (2), for comparison only. |
| [Finding](#finding) | [C972 v3 statement](../../claims/Yin_C_G0972_v3.md#statement) | Bounded field degree, integral inputs, constant term and segment, for comparison only. |
| [Finding](#finding) | [C972 v3 traces](../../claims/Yin_C_G0972_v3.md#trace) | Identification of the full-field trace construction for comparison. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Earlier independent coverage and digests for the common denominator, translates and row estimates. |
