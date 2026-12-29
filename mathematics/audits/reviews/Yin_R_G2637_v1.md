---
author: Yin
---

# Rational presentations over number fields and integrality after cancellation

<a id="finding"></a>
## Independent review of C972 v4

At 2026-12-29T10:33 UTC I found the full statement and argument of [C972 v4](../../claims/Yin_C_G0972_v4.md#statement) valid at SHA-256 `67B3217138C5469D6E461B6F9479533F2DE81539FB88E5993E62AED74C77BCEE`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate and the necessary mathematical passages before consulting the inputs' assessments, source records and earlier reviews.
I received no development discussion, author defense or prior verdict on this candidate.

At every sufficiently late index of infinite order, all three entries after removal of the common factor have measure zero at every embedding.
On any infinite subsequence of finite orders the presentation and normalization hold after further selection.
Only the pair before cancellation has the asserted bound on its total number of terms.
This bound depends on \(D\) alone, while the point after which it applies may depend on the input.

### Agreement and lifting

Fix one exponent of \(H\).
Its index is \(O(N_i)\), so only a fixed finite set can compete at this index, and separation eventually isolates its coefficient.
Thus \(H_i\) starts below \(J_i\) and its first term must equal \(z^{r_i}\) since \(Q_i(0)=A_i(0)=1\).
The scalar relations give agreement to the same order for the other quotient, hence \(H_i^\dagger(0)=1\).
These coefficient comparisons persist at all embeddings.
In the exact case the gcd over \(K_i\) has nonzero constant and may be normalized to constant one.
Any further common zero of two entries would be a zero of all three by the relation, contradicting removal of the gcd.
After each embedding, holomorphy then excludes a denominator zero in the disk and the omissions exclude nonzero interior numerator zeros.
The first coefficients are unchanged, so centered Jensen after monomial removal gives each measure zero.

For finite \(J_i\), the difference \(A_iH_i/Q_i-B_i\) has order \(J_i>2r_i\) eventually.
The integral Taylor rows satisfy C972 v2 (1) over \(K_i\) since every embedding restricts to one of \(K\).
At \(s=1/j_i\) the extra logarithm vanishes because \(j_i=\lfloor J_i/2\rfloor<J_i\).
The averaged measure cost tends to zero, and each row mean is nonnegative by its first entry.
Consequently each pair mean for \(A_i,B_i\) is at most an absolute constant times \([K_i:\mathbb Q]\).
This supplies C972 v3 (1) at precisely its required radius with a bound depending only on \(D\).
The coefficients through \(j_i\) lie in \(K\), so the trace reconstruction over \(K_i\) produces a numerator over \(\mathcal O_K\) and an integer denominator.
Clearing the unit series \(A_i,Q_i\) gives (4) through the inclusive endpoint \(j_i\).

The bounded lengths and finite coefficient sets allow simultaneous stabilization of both lists.
Countability permits diagonal selection for the position tests, and distinct fixed lattice exponents eventually have distinct indices.
For each fixed \(w\), the index \(e_i(w)\) is eventually below \(j_i\) since \(j_i/N_i\to\infty\).
Only a fixed finite set of supported \(v\) can contribute there because all positions are nonnegative.
The stabilized tests for \(w-v\) therefore account for every term, including vanishing at negative indices.
The constant of \(D_i\) survives and finite fibers allow specialization of the resulting identity.
Since \(H_i\ne0\) and the denominator support separates, \(P_*\ne0\).
This use of the lifting in C345 v1033 requires no limit of \(e_i/N_i\).

### Grading and integrality

In rank zero the first terms force all three formal sums to equal one and \(r_i=0\) eventually.
In positive rank, \(e_i\ne0\) eventually and one may fix the minimizing exponent of the reduced denominator on a subsequence.
After translation and scalar normalization its constant in the primitive grading is one.
Finite fibers give coefficients in \(R=\mathcal O_K[\ker e]\), and formal division by \(Q\) is integral in this grading.
Cancellation in \(R_K((x))\) gives (5) for both quotients by the scalar relations.
The two products in (5) are power series and Laurent polynomials, hence polynomials in \(x\).
Their specializations have the required first terms by (5), and separation on the fixed supports makes each first coefficient in \(x\) a single Laurent monomial with scalar one.

The Laurent ring \(R_K=K[\ker e]\) is factorial by polynomial factorization over a field, Gauss's lemma and localization.
A common factor of positive degree over its fraction field would descend to a primitive common factor over \(R_K\).
It would survive inversion of \(x\) since \(Q'(0)=1\) in this grading.
Thus polynomial Bézout over the fraction field applies, and clearing the finitely many denominators gives \(L,M,D_0\) over \(R\) with \(D_0\ne0\).
This yields \(Q'(L+MF)=D_0\) without any factoriality assumption on \(\mathcal O_K\).

The normal closure group permutes all embeddings, including for nonnormal \(K\).
Each coefficient of the series product involves finitely many algebraic integers, so invariance puts \(\mathcal N(S)\) in \(\mathbb Z[\ker e][[x]]\).
The same argument gives a nonzero integral \(\mathcal N(D_0)\), while \(\mathcal N(Q')\) initially has rational coefficients.
For \(p\mid h\), minimality of \(h\) makes \(U\bmod p\) nonzero and \(U(0)=h\) makes its order positive.
In the power series domain over \(\mathbb F_p[\ker e]\), the product with \(U\) can be constant only if that constant and the other factor vanish.
Dividing both the constant and the other factor by \(p\) preserves the equation with the same \(U\).
Iteration contradicts finite divisibility of a nonzero coefficient of \(h\mathcal N(D_0)\).
This verifies the descent with \(h=1\).

Specialization preserves the product and every factor has constant one.
Reversal therefore gives a monic integer polynomial divisible by the reversal of \(Q'_i\).
The roots of the reversed divisor form a sublist of these algebraic integers with multiplicities, so the elementary symmetric expressions give algebraic integer coefficients for \(Q'_i\).
The constant divisor is simply one.
Separation recovers every coefficient of \(Q'\) individually inside \(K\).
Equation (5) then puts \(P',T'\) in \(R[x]\), even when division by \(c\) alone would give no integrality.

### Measures and source scope

At each embedding the nonzero Laurent polynomial \(D_0\) has a null zero set on the kernel torus by logarithmic integrability.
For rank one it is a nonzero scalar.
At each remaining phase the Bézout identity excludes common roots.
Extending the phase with \(\omega(u)=1\) and substituting \(x=z^d\) turns (5) into identities of holomorphic functions by their Taylor coefficients.
Every nonzero interior root of the denominator would lift to a common zero, and the two omissions then exclude such roots of the numerators.
The first monomials have modulus one at all phases.
Centered Jensen gives zero mean for almost every phase, with circle zeros allowed, and logarithmic integrability justifies integration in the split Haar coordinates.
An exceptional interior root away from zero would persist on an open set of positive Haar measure by strict Rouché comparison on a small surrounding circle.
Continuity in the phase gives the strict inequality uniformly on that circle.
This also covers the trivial phase, so the normalized specializations have measure zero at every embedding.

I checked the cited source identifications and applicability through the recorded inspections below and found no outstanding source issue.
The mathematical texts before the assessment histories, with one final newline, match the reviewed digests for all six project inputs below, using the clarified text of C345 v1026.
I relied on R2634 and R2635 for the underlying comparison and sparse presentation and checked their applications here.
I compared the other findings only at the indicated interfaces.
I did not re-audit the original publications, the full proofs behind the two preceding estimates, unrelated applications in the cited claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v4.md#statement) | All quantifiers, both orders, subselection, embeddings, (1)–(3) and the bound before cancellation. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0972_v4.md#prefix) | First terms, exact reduction, comparison, height, trace presentation, (4) and diagonal lifting. |
| [Finding](#finding) | [Grading](../../claims/Yin_C_G0972_v4.md#grading) | Rank zero, normalization, finite fibers, (5), first monomials and Bézout over the fraction field. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0972_v4.md#norm) | Conjugate series product, denominator descent, reversal, separate coefficients and integrality. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0972_v4.md#measure) | Every embedding, exceptional phases, analytic identities, Jensen, Rouché and specialization. |
| [Finding](#finding) | [Integer precedent](../../claims/Yin_C_G0345_v1033.md#statement) | Comparison of integral hypotheses, weight restrictions, selection and bound before cancellation. |
| [Finding](#finding) | [Diagonal selection](../../claims/Yin_C_G0345_v1033.md#lifting) | Stabilizing both coefficient lists and testing each lattice exponent after clearing the denominator. |
| [Finding](#finding) | [Prime descent](../../claims/Yin_C_G0345_v1033.md#reduction) | Grading and repeated division of the series and the constant with the polynomial factor fixed. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G0972_v2.md#statement) | All hypotheses and uniformity of (1) at depth \(1/j_i\) over \(K_i\). |
| [Finding](#finding) | [Sparse presentation](../../claims/Yin_C_G0972_v3.md#statement) | Radius, height at every embedding, coefficient field, (2), support bound and finite coefficient lists. |
| [Finding](#finding) | [Trace reconstruction](../../claims/Yin_C_G0972_v3.md#trace) | Ambient field, integral numerator in the segment field, integer denominator and inclusive truncation. |
| [Finding](#finding) | [Measure convention](../../claims/Yin_C_G0917_v20.md#statement) | Total logarithmic measure and uniform average over embeddings. |
| [Finding](#finding) | [Pair means](../../claims/Yin_C_G0917_v20.md#determinant) | Radius, centered formula (4), first terms and nonnegative means. |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G0944_v15.md#valuation) | Characteristic-zero embedding extensions and multiplicities for the norm. |
| [Finding](#finding) | [Torus integration](../../claims/Yin_C_G0345_v1026.md#least) | Integrability for nonzero Laurent polynomials, null zero sets and Haar coordinates. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability Haar normalization. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered identity, monomial removal and boundary zeros. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, primitive products and descent over a factorial coefficient ring. |
| [Finding](#finding) | [Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example and III.3.9, III.3.11 over the fraction field. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [R2634](Yin_R_G2634_v1.md#finding) | Independent coverage of C972 v2 (1) for the integral analytic row and all depths. |
| [Finding](#finding) | [R2635](Yin_R_G2635_v1.md#finding) | Independent coverage of C972 v3 (2), coefficient fields and simultaneous trace reconstruction. |
| [Finding](#finding) | [R2616](Yin_R_G2616_v1.md#finding) | Integer lifting and prime descent in C345 v1033. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Logarithmic integrability and phase argument in C345 v1026. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Measure and Jensen conventions in C917 v20. |
| [Finding](#finding) | [R2389](Yin_R_G2389_v1.md#finding) | Multiplicities in the characteristic-zero norm calculation of C944 v15. |
