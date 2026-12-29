---
author: Yin
---

# Independent review of small alternating determinants over number fields

<a id="finding"></a>
## Classification and sharp line costs

At 2026-12-29T11:43 UTC I found the full argument for (1)–(3) in [C976 v6](../../claims/Yin_C_G0976_v6.md#statement) valid.
The proof gives an absolute threshold without an explicit value.
The span in (1) descends to \(K\), while attainment in (3) concerns lines over \(\overline{\mathbb Q}\).
The result gives an intermediate classification and no conclusion on Task completion.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing or repairing the proof.
I inspected the entire 8,645-byte candidate at SHA-256 `C8FB09029B07FC4C047DC365D782F40821378397EF5B31B4ED586538006B5103`.
I formed and reported my initial findings from this candidate and the relevant mathematical inputs before consulting dependency decisions and earlier findings.
I received no development discussion, author defense or prior verdict on the candidate.

### The uniform threshold

For two independent coefficient columns with determinant \(\Delta\), the corresponding principal minor of the alternating matrix has determinant \(\Delta^2\).
The two outer products give the matching upper bound on rank.
The same columns recover both entries of the pencil from two \(Y\)-coefficients of \(W\) by an invertible linear transformation.
Thus even over the algebraic closure a divisor in \(X\) alone would divide both entries, and the argument also applies with the variables exchanged.
A factor projecting to one exponent in either group reduces to such a divisor after removing a Laurent unit.

For \(\mathfrak m(W)\le1\), C904 v289 (1) gives a term bound \(s_0=\lceil\exp(\exp(2C))\rceil\) independent of the field and the number of variables.
Its two separate nonzero multipliers meet exactly the hypothesis of C904 v292 (1), which bounds the height of the original polynomial.
Taking \(c_*=\min(1,c(s_0))\) therefore excludes every mixed nonbinomial geometric factor under the strict inequality in (1).
No height estimate on either multiplier is needed.
The integral classification in v289 (12) is a comparison only.
It concerns a unimodular basis and total measure, whereas the present determinant height is invariant under every invertible basis change over \(K\).

### The monomial and its symmetries

The diagonal specialization sends units to units and has a domain as target.
Since \(W\ne0\) vanishes there, a binomial factor must have opposite coefficients and opposite differences of the two exponent projections.
Its direction \(u\ne0\) is primitive by geometric irreducibility.
Completing \(u\) to an integral basis preserves the two variable groups and Laurent units.
With \(s=t\), a nonzero coefficient of \(V(t,Y')\) gives the rational quotient \(U/V\) over \(K(t)\), including when \(r=1\) and there are no other variables.
Write \(f=U/V=P/Q\) with \(P,Q\) coprime.
An identity \(AP+BQ=1\) gives the common multiplier \(AU+BV\) using \(UQ=VP\).
Coprimality makes it a Laurent unit.
The reduced pair has a nonzero constant coefficient in at least one entry and maximum degree \(d\ge1\).

Coordinate widths add, so each remaining factor has a representative \(t^js^k-c\) with both exponents nonzero and coprime.
The substitution \(t=z^k,\ s=\eta z^{-j}\), with \(\eta^k=c\), works for either sign of each exponent.
For an exponent \(-m<0\), clearing both entries by \(z^{md}\) turns a leading coefficient into a nonzero constant and a nonzero constant into a term of degree \(md\).
The pair has no common zero away from zero by coprimality before substitution.
The positive exponent case gives the same degree rule directly.
Equality of the rational functions thus forces \(d|j|=d|k|\), hence \(|j|=|k|=1\).

In the determinant over \(\overline{\mathbb Q}(t)\), independence prevents cancellation at either end of the range \(0,\ldots,d\) in \(s\).
At a root, \(Q(s)\ne0\) since \(Q(t)\ne0\) and \(P,Q\) are coprime.
A multiple root would be a zero of the nonzero rational derivative \(f'\), hence constant, contradicting \(f(s)=f(t)\).
All \(d\) distinct roots are therefore invertible maps of the two stated forms, and composition and inversion preserve the identity.

If there are \(e\) rotations, multiplying all their scalars by any one scalar \(\zeta\) permutes them, giving \(\zeta^e=1\) by taking products.
Thus they exhaust \(\mu_e\).
Equality of the reduced fractions forces their pairs to differ by a constant, fixed to one for rotations by a nonzero constant term.
The entries thus lie in \(K[Z]\) for \(Z=t^e\).
If \(d=e\), independence gives the full linear span of \(1,Z\), including \(d=1\).
Otherwise the inversion maps form one coset and \(d=2e\).
At least one linear coefficient in \(Z\) is nonzero, since its absence in both entries would give \(2e\) rotations.
Under the induced inversion \(Z\mapsto c_0/Z\), reversing the pair with the multiplier \(Z^2\) preserves coprimality by the same degree calculation.
Comparison of the linear terms gives the proportionality constant \(c_0\), so each coefficient triple satisfies \(p_0=c_0p_2\).
Taking an entry with \(p_0\ne0\) gives \(\xi=p_2/p_0\in K^\times\).
Independence gives the entire stated two-dimensional space over \(K\), and the common unit restores the shift with \(b=eu\ne0\).

### Heights and attainment

For a nonzero exponent vector, integration in one active coordinate gives a uniform circle character even for a nonprimitive vector.
For \(1-\alpha X^b\) the centered Jensen formula gives \(\log^+|\sigma\alpha|\) at each embedding, including the case of a boundary zero.
The distinct exponents give precisely the coefficient maximum \(\max(1,|\alpha|_{\mathfrak p})\) at each finite prime.
These terms sum with the stated degree normalization to \(h(\alpha)\).
The product formula cancels scalars, and reduction after division by maximal coefficients gives multiplicativity of the finite norms.
Thus \((Z'-Z)(1-\xi ZZ')\) costs \(0+h(\xi)\), including the constant second factor at zero.
Only the individual binomial calculation in C904 v290 (15) is used.

At most one of the \(n\) distinct lines can be the line of \(Z\).
For \(\xi\ne0\), each remaining line costs \(h(\alpha)+h(\beta)\ge h(\alpha\beta)=h(\xi)\) by the local maxima in a common finite extension.
Every root of unity \(\alpha\) gives equality with \(\beta=\xi/\alpha\).
For each fixed sum \(y\), the equation \(\alpha^2-y\alpha+\xi=0\) allows at most two choices, even at a repeated root.
This yields arbitrarily many distinct equality lines, from which one can choose \(n-1\) to accompany \(Z\).
For \(\xi=0\) every other line has a representative \(1-\alpha Z\) of nonnegative cost \(h(\alpha)\), and distinct roots of unity give distinct zero-cost lines.

### Evidence and limits

I checked the selected decisions and applicable independent findings for the four C904 inputs.
Their mathematical bodies through the last line before the assessment history, with LF endings and a single final newline, match the candidate hashes in the respective findings below.
I used those findings at the indicated interfaces without recursively reviewing every supporting claim.
The recorded Smy08 and Hay59 inspections establish the needed normalization and centered formula at the cited passages.
I found no unresolved source issue for these uses and did not re-audit the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v6 statement](../../claims/Yin_C_G0976_v6.md#statement) | All number fields, positive dimensions, independent geometrically coprime pairs, (1)–(3) and attainment for every integer \(n\ge2\). |
| [Finding](#finding) | [Mixed factors](../../claims/Yin_C_G0976_v6.md#mixed) | Rank, exclusion of pure factors and uniform choice of the threshold. |
| [Finding](#finding) | [Character](../../claims/Yin_C_G0976_v6.md#character) | Diagonal specialization, integral coordinates and removal of the common unit over \(K\). |
| [Finding](#finding) | [Symmetries](../../claims/Yin_C_G0976_v6.md#symmetries) | Signed substitutions, simple roots, group order, both cases and descent. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0976_v6.md#costs) | All places, both determinant factors, algebraic lines, zero parameter and equality. |
| [Finding](#finding) | [C904 v285](../../claims/Yin_C_G0904_v285.md#statement) | Absolute height (1), extension and unit invariance, additivity and the binomial calculation. |
| [Finding](#finding) | [C904 v289](../../claims/Yin_C_G0904_v289.md#statement) | Rank-two estimate (1) with separate multipliers over the original number field. |
| [Finding](#finding) | [C904 v289 integral case](../../claims/Yin_C_G0904_v289.md#integer-gap) | Comparison with (12) only, including the different basis and height conventions. |
| [Finding](#finding) | [C904 v292](../../claims/Yin_C_G0904_v292.md#statement) | Contrapositive of (1) at fixed term bound with arbitrary fields and dimensions. |
| [Finding](#finding) | [C904 v290](../../claims/Yin_C_G0904_v290.md#consequences) | Single character factor in (15), independent of the asymptotic pullback hypothesis. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv math/0701397v2, Sections 1–4, pp. 322–327, scalar height, finite contributions and the zero convention. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, pp. 1–4, centered (1.2) including circle zeros. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | C904 v285 height conventions and binomial identity. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | Independent coverage of the same normalization and binomial case. |
| [Finding](#finding) | [R2227](Yin_R_G2227_v1.md#finding) | C904 v289 uniform separate multiples and scope of the integral comparison. |
| [Finding](#finding) | [R2228](Yin_R_G2228_v1.md#finding) | Independent coverage of the rank-two bound and its lifting to arbitrary dimensions. |
| [Finding](#finding) | [R2229](Yin_R_G2229_v1.md#finding) | C904 v290 (15) and the projective height of a binomial. |
| [Finding](#finding) | [R2231](Yin_R_G2231_v1.md#finding) | C904 v292 uniformity of (1) for a fixed support bound on the separate multiple. |
