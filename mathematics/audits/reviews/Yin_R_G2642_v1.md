---
author: Yin
---

# Rotations and the minimum measure of a multiple on two residue classes

<a id="finding"></a>
## Independent review of C972 v8

At 2026-12-29T10:57 UTC I found the full [statement and proof of C972 v8](../../claims/Yin_C_G0972_v8.md#statement) valid at SHA-256 `03560D36B2E4A22B65F35F3BFFDD040B9C8D66BC466A704CB6740225B054AB76`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I read the unassessed claim and the necessary mathematical inputs and reported my initial judgment before consulting earlier assessments and findings.
I received no development discussion, author defense or prior verdict.
I reread the text after the link to the five-term family was relabeled as a question and verified that only the link label changed.

### The uniform threshold

Write \(\delta_5\) for the uniform two-class threshold of C345 v910, \(\epsilon_2\) for the degree-two bound of C972 v7 and \(\epsilon\) for the rational bound of C345 v1036.
The positive minimum of \(\log 2,\delta_5,\epsilon_2/3,\epsilon/6\) works independently of the modulus, degrees and multiplicities.
After removal of the initial monomial the root formula bounds both extreme coefficient moduli by \(\exp m(F)<2\).
They are therefore one in absolute value, and all roots are algebraic integers.
The nonzero nontorsion roots form a Galois invariant multiset, so their monic product is integral.
Changing the sign and shifting the support leave this product and the measure unchanged.

For the normalized sum \(A+B\), the second row has initial exponent \(r\equiv\pm b\bmod d\), so \(\zeta=\xi^r\) has order \(n\).
The rotations \(F_j=A+\zeta^j B\) have roots \(\xi^{-j}\alpha\) with the original multiplicities.
They have the same measure by rotation of the circle and the same root height sum by invariance of all local absolute values under torsion factors.
The rational formula (2) of C972 v7 applies to the primitive \(F_0\), giving \(w(F_j)=m(F)\) without a degree factor.

For \(n=3,4\), the field of the coefficients is contained in the quadratic field \(\mathbb Q(\zeta)\) even for large \(d\).
The disjoint nonempty supports make \(A,B\) independent, and
\[
           F_2-(1+\zeta)F_1+\zeta F_0=0
\]
has no zero coefficient.
Division by the common gcd subtracts three times its nonnegative height sum.
The remaining sum is below \(\epsilon_2\), so all nonzero nontorsion multiplicities in the original triple coincide.
Comparing \(F_0\) with \(F_1\) and iterating gives the full orbit of order \(d\).
The rotated core is a scalar multiple of the core and its nonzero constant term fixes the scalar to one.
Coefficient comparison yields membership in \(\mathbb Z[z^d]\), which conversely gives equal multiplicities by substitution.

At order four the rational relation uses the three unscaled polynomials \((A+B)^2,(A-B)^2,A^2+B^2\).
The third is \((A+iB)(A-iB)\), so the total is \(6m(F)<\epsilon\).
At a nonzero nontorsion point the common multiplicity is \(2t\) by the square terms.
Both \(A+B\) and \(A-B\) have order \(t\), hence \(A,B\) have order at least \(t\).
Each of \(A\pm iB\) has order at least \(t\) and the two orders sum to \(2t\), establishing the same rotation conclusion.

At \(n\ge5\) the two-class consequence of C345 v910 applies with \(A(0)=1\) and \(r>0\) even for rows with a common factor.
It gives \(F=A(1\pm z^r)\), so the core comes entirely from \(A\in\mathbb Z[z^d]\).
For every order considered, the coefficient matrix of \(F_0,F_1\) in the two rows has determinant \(\zeta-1\ne0\).
Thus any nonzero nontorsion root of \(F\) is common to the rows, and in its absence the leading unit and the root formula give zero measure.

### The infimum and its endpoints

For each root \(\alpha\) of \(P\), the factor \(z^d-\alpha^d\) has \(d\) simple roots since \(\alpha\ne0\).
The lists are disjoint for distinct roots by the power hypothesis, and repeating a factor repeats its entire list with the prescribed multiplicity.
Galois invariance and integrality give \(L\in\mathbb Z[z^d]\), and each list contributes \(d\log^+|\alpha|\) to the measure.
Monic division gives \(P\mid L\) in \(\mathbb Z[z]\).
For any admissible \(F\) below the threshold the orbit argument similarly gives \(L\mid F\) there, so \(m(F)\ge d\mu\).
Every remaining \(F\) costs at least \(\delta\).

The two translates of \(L\) occupy disjoint nonempty residue classes, and the translating binomial has measure zero.
This attains \(d\mu\) whenever \(d\mu\le\delta\), including equality without requiring the orbit argument at the threshold.
For \(d\mu<\delta\) every minimizer has integral quotient \(F/L\) of measure zero.
Kronecker's theorem leaves only zero and torsion roots in the quotient, so the common core is \(L\).
Additivity gives the minimum \((d-1)\mu\) for the cofactor.

At a sufficiently late strict improvement, factorization and the endpoint bounds give a monic irreducible polynomial with unit constant term up to an overall sign.
If two distinct conjugates had a root of unity as their ratio, class compression would preserve the measure at a lower degree.
Thus distinct powers hold simultaneously for every positive \(d\), without assuming infinitely many records.
For \(0<\mu<\delta\) both lower-bound candidates exceed \(\mu\), excluding cyclotomic padding alone.
At modulus two the constant term supplies the even class and a missing odd class would force a distinct opposite pair, excluded by the same power condition.

### Sources and limits

I checked the selected decisions and independent findings below at the interfaces used here.
For C972 v7 and C345 v1036, v910, v912 and v903, the texts before assessment history with LF endings and a single final LF match the corresponding review digests.
I checked the order-three and order-four examples by multiplying the displayed factors and comparing the two rows, which are not signed translates.
The padding comparison concerns zero-cost factors, and the five-term question in C345 v356 has an open decision and supplies no premise.

The recorded sources support the Haar normalization, Jensen's formula with boundary zeros, the absolute height including its degree divisor and the zero case with repeated factors.
I found no outstanding source issue for these uses.
I relied on the earlier findings for the underlying theorems without repeating their full proofs, rerunning the order-five certificates or reopening the original publications.
This review establishes no general result at effective order two and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v8.md#statement) | All quantifiers, core equivalence, row condition, (1), endpoints, cofactor cost and strict records. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0972_v8.md#rotations) | Common threshold, normalization, heights, both low orders, alternative at four, all higher orders and common roots. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0972_v8.md#cost) | Integral orbit product, multiplicities, both bounds, attainment, minimizers, records, padding and order two. |
| [Finding](#finding) | [Root height sum](../../claims/Yin_C_G0972_v7.md#statement) | Absolute height with repetition, zero case and (1) at degree bound two. |
| [Finding](#finding) | [Rational normalization](../../claims/Yin_C_G0972_v7.md#inputs) | Formula (2) for the primitive unrotated polynomial over the rationals. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0972_v7.md#scope) | Gcd removal and equal nonzero nontorsion multiplicities. |
| [Finding](#finding) | [Rational gap](../../claims/Yin_C_G0345_v1036.md#statement) | Unscaled measures and common-factor consequence in the order-four alternative. |
| [Finding](#finding) | [Higher orders](../../claims/Yin_C_G0345_v910.md#statement) | Uniform two-class consequence from order five with unrestricted row gcd. |
| [Finding](#finding) | [Strict improvements](../../claims/Yin_C_G0901_v163.md#rows) | Minimal polynomials of algebraic units and simultaneous preservation of distinct conjugates under powers. |
| [Finding](#finding) | [Small orders](../../claims/Yin_C_G0345_v912.md#examples) | Zero-measure examples at three and four outside the signed translates. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0345_v903.md#consequences) | Comparison with multiplication by cyclotomic factors up to sign and monomial. |
| [Finding](#finding) | [Five-term family](../../claims/Yin_C_G0345_v356.md#statement) | Degree question for an explicit family, for comparison only. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 convention, probability arclength, natural logarithm and root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, formula (1.2) after monomial removal, including boundary zeros. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Local values, field extension, division by degree and torsion invariance. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with products and multiplicities for the zero-measure quotient. |
| [Finding](#finding) | [Field decision](../../claims/Yin_C_G0972_v7.md#decision-pencils) | Selected gap, normalization and gcd consequence. |
| [Finding](#finding) | [Rational decision](../../claims/Yin_C_G0345_v1036.md#decision-pencil) | Selected rational gap for the alternative proof. |
| [Finding](#finding) | [Higher-order decision](../../claims/Yin_C_G0345_v910.md#decision-five-rotations) | Selected uniform consequence and exception. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selected record reduction and power condition. |
| [Finding](#finding) | [Examples decision](../../claims/Yin_C_G0345_v912.md#decision-small-rotation-exceptions) | Selected explicit witnesses. |
| [Finding](#finding) | [Padding decision](../../claims/Yin_C_G0345_v903.md#decision-two-class-sharp-limit) | Selected padding comparison. |
| [Finding](#finding) | [Degree question](../../claims/Yin_C_G0345_v356.md#decision-lucas-cofactor-submitted) | Open status of the comparison. |
| [Finding](#finding) | [R2641](Yin_R_G2641_v1.md#finding) | Independent coverage of the height gap, (2) and the common gcd. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | Independent coverage of the rational gap and common factors. |
| [Finding](#finding) | [R1511](Yin_R_G1511_v1.md#finding) | Independent coverage of the uniform consequence, including larger orders. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Independent coverage of strict improvements and distinct powers. |
| [Finding](#finding) | [R1512](Yin_R_G1512_v1.md#finding) | Independent coverage of the small-order witnesses. |
| [Finding](#finding) | [R1494](Yin_R_G1494_v1.md#finding) | Independent coverage of the comparison with cyclotomic padding. |
