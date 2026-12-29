---
author: Yin
---

# Independent review of the weight bound and infinite parity changes

<a id="finding"></a>
## Full argument and scope

I found the full argument of [C965 v2](../../claims/Yin_C_G0965_v2.md#statement) valid at its stated scope.
The height bound and fixed-weight finiteness hold for every monic integral trace of degree \(g\ge2\).
The classification assumes coprimality over \(\mathbb Q\), and the last finiteness conclusion concerns each fixed strict record of the indicated trace form.

I made this finding at 2026-12-29T04:07 UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I had no part in developing the argument.
I read the assigned version and necessary mathematical passages and reported my initial findings before consulting prior assessments and review conclusions.
I received no development discussion, draft or author defense.
The SHA-256 of the reviewed text before assessment was `09848BDD36940EEE618A12B3BD1D7E930FE1E0879F557500F7FCE3277567A065`.

### Height and finiteness

Since \(E'+E\) has leading term \(2t^g\) and \(O'\ne\pm O\), the nonzero even difference \(D_0\) has degree between \(g\) and \(2g-2\).
One nonzero coefficient fixes the rational weight, and its reduced denominator divides every coefficient of \(D_0\).
With \(t=z+z^{-1}\), the two factors for \(P\) are \(z^g(E(t)\pm O(t))\), regardless of the parity of \(g\).
Subtracting their product from the corresponding product for \(Q\) gives the positive multiplier \(1+\lambda\) on \(z^{2g}D_0(t)\).
The leading power \(z^{4g-2j}\) becomes index \(j\) in degree \(d=2g\) after replacing \(z^2\) by the polynomial variable.

For the squared roots with their original multiplicities, the first nonzero signed power sum is \(-j(a+b)u\) by logarithmic differentiation.
In the moment estimate the earlier vanishing forces independence through the \(j\)-th iterate, so the exterior volume of the first \(j\) vectors cancels even with coincident roots.
The diagonal exterior norm is at most the combined product of root moduli truncated below at one.
Squaring doubles both logarithmic measures and the signed list has length \(2d\), giving exactly (2).
The triangle \(a+b\le2de^{4M}\) counts \(O_M(d^2)\) pairs uniformly in both traces.
For fixed input and positive weight, bounded integer values at \(g+1\) nodes determine both output parts.

### Exhaustion and the infinite families

For \(\lambda\ge1\) the bound on \(O'\) is uniform.
In the v1 Laurent expansion, if \(H=2g-\deg D_0\) and \(k=\lfloor g/H\rfloor+1\), the negative degree \(g-kH\) receives a nonzero term of weight degree \(k\) and no higher one.
Testing its positive rational roots against the original identity is exhaustive without any assumption on the roots of \(E\).
For \(0<\lambda<1\) the uniform bound is on \(E'\), and \(C=0\) would force a trivial change.

In the independent case, (6) makes \(W\) unchanged on replacing \(O^2\) by \(O'^2\), whence \(O'\mid W\).
Here \(W\ne0\) and \(O'=0\) is impossible.
If \(J^2\) is proportional to \(C\), the equation for \(q,x\) has no solution by independence of \(O^2,C\).
Otherwise its two coefficients are unique when consistent.
The finite divisor search includes constant \(J\), and the square, sign, parity and integrality tests recover exactly the admissible outputs.
In the proportional case the rational ratio \(v\) lies in the lattice with spacing the reciprocal of the content of \(O\).
Negative \(\kappa\) restricts it to \((-1,1)\), including zero when admissible, while positive \(\kappa\) gives \(0<\lambda<1\) for all sufficiently large absolute values.

For positive \(\kappa\), any real zero of \(E\) would annihilate \(O\), and a common complex zero of \(E+E'\) and \(E-E'\) would do the same.
Hence \(g=2n\) and each coprime factor is a scalar times a square.
The leading coefficient two forces the squared denominator of the monic \(A\) to divide two, and primitivity of \(B^2\) then forces integral \(c\).
Reflection of each square fixes the parity of its root by the leading term.
Primitivity of \(AB\) forces both multipliers integral, and odd \(O\) forces the opposite parities.
Conversely (3) and (4) give exactly the required identity and degree, and every representation produces an enumerated \(E'\) by taking large \(|l|\).
The normalized square factors and \(O\) recover that representation uniquely from \(E'\).
The remaining changes are effectively finite after removing these families from both searches.
Since \(D_0=(h^2-l^2)A^2B^2\), its degree is \(2g-2r\) and (2) gives (5) with the stated \(b_0^2\).

### Strict records and source scope

The v1 exclusion of opposite roots follows from the degree of the square on small records.
Also, for any strict record in the present trace setting, a nontrivial integral factorization would give a lower-degree factor of positive measure at most \(m(P)\).
Thus \(T\) is irreducible by lifting, and a common factor of \(E,O\) would force \(O=0\) by degree.
Then \(P\) would be a polynomial in \(z^2\) with the same measure as its lower-degree base.
This confirms coprimality without extending a reciprocity threshold.

A square discriminant gives integral linear factors in \(A,B\) since the square root has the parity of \(h\).
For a negative discriminant both displayed decompositions have nonnegative remainders.
The retained two or three squares come from nonzero integral polynomials because \(B\ne0\) has lower degree than \(A\).
Their geometric mean has nonnegative mean logarithm by lifting, including integrable isolated zeros, so the respective factors \(2\) and \(3/2\) exclude both cases.
For a positive nonsquare discriminant, the separation of the two positive parameters exceeds one.
In the absence of circle roots, reflection gives nonvanishing at both parameter endpoints for the two differences of squares.
Their signs agree at zero by opposite parity and persist on the trace interval.
Affinity in \(x^2\) preserves the strict sign between the endpoints, yielding strict monotonicity of the integral since \(B\) vanishes only finitely often.
Each monic lift has positive degree, unit constant term and no circle roots, so at least one root has modulus greater than one.
The intervening integer therefore gives a positive measure below \(m(P)\) in degree \(2n<d\), contrary to (9).

I checked the applicable coverage of [R2574](Yin_R_G2574_v1.md#finding), [R562 v761](Yin_R_G0562_v761.md#finding), [R1890](Yin_R_G1890_v1.md#finding) and [R2382](Yin_R_G2382_v1.md#finding) after the initial review.
I accepted the recorded one-variable circle formula in Den09, Section 1 of the 2009 preprint, with the root normalization also checked against Smy08.
I found no missing source input at these interfaces and did not re-audit the original proof of Jensen's formula.
The cancellation comparison in [R562 v772](Yin_R_G0562_v772.md#finding) concerns a separate Laurent polynomial bound and supplies no step of the discriminant argument.
I did not verify development history, recheck unrelated conclusions of the cited works or review Task completion.
The argument leaves open the measure comparison for isolated changes and for families on records with circle roots.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v2.md#origin) | Mathematical scope of the extension beyond the real-node test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v2.md#statement) | All quantifiers, (1)–(5), fixed-input finiteness and both restrictions on the families. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0965_v2.md#height) | Squared roots, sign, index, multiplicities, constants, uniform count and interpolation. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0965_v2.md#pencil) | Both weight ranges, finite divisor search, content and proportional cases. |
| [Finding](#finding) | [Forms](../../claims/Yin_C_G0965_v2.md#forms) | Normalized factorization, integrality, parity, converse, exhaustion and (5). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0965_v2.md#records) | Discriminant cases, both logarithmic bounds, monotonicity, positivity and degree descent. |
| [Finding](#finding) | [Earlier identity](../../claims/Yin_C_G0965_v1.md#nodes) | Monic inputs, parity, trivial changes and the earlier simple real root condition. |
| [Finding](#finding) | [Coprimality](../../claims/Yin_C_G0965_v1.md#exchange) | Exclusion of simultaneous zeros for the small strict records. |
| [Finding](#finding) | [Formal test](../../claims/Yin_C_G0965_v1.md#weights) | Rational weights and exhaustive finite recovery at fixed nontrivial odd-index part. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0345_v624.md#moments) | Nonzero exterior volume and diagonal norm for signed lists with repetitions. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G0345_v624.md#coefficient) | First discrepancy in two monic polynomials of degree \(d\) and (4). |
| [Finding](#finding) | [Strict minimum](../../claims/Yin_C_G0933_v35.md#records) | All lower-degree integer competitors in (9), irreducibility and power degrees. |
| [Finding](#finding) | [Square images](../../claims/Yin_C_G0345_v1010.md#images) | Distinct conjugate squares in the earlier small-record setting. |
| [Finding](#finding) | [Circle formula](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, Laurent shifts, the total root formula and boundary zeros. |
| [Finding](#finding) | [Root normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Cross-check of multiplicities, leading coefficient and total logarithmic measure. |
| [Finding](#finding) | [Nonnegative summands](../../claims/Yin_C_G0345_v635.md#statement) | Comparison only, including cancellation above the degree of the sum. |
