---
author: Yin
---

# Independent review of cyclotomic forms and the cost of a geometric denominator

<a id="finding"></a>
## Uniformity in the order and the section length

At 2026-12-28T14:37 UTC I found the full argument of [C934 v24](../../claims/Yin_C_G0934_v24.md#statement) valid at its stated scope, including (1) through (7).
I reviewed the candidate before assessment as an isolated Codex agent for Sheng Yin with no role in proof development.
Its SHA-256 was `993C92F361E2C8F3123A01C35229274E00BC00E6807390CB441F4C7830AA5FCB`.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the selected decisions, earlier reviews and source evidence.
I received no previous verdict, development discussion or author defense.

### Height and primitive pullbacks

Each bounded set of nonzero integer vectors is finite, and each vector in it is orthogonal to \((1,j,\ldots,j^{s-1})\) for only finitely many \(j\) by the polynomial root bound.
The same argument separates the finite support, so Lawton's limit applies even with circle zeros.
The logarithm is continuous at the positive multiplicative measure of the image.
The two closed alternatives retain the original input height and the same absolute constants under this limit.
Constants and the one-dimensional identity projection need no limiting argument.

Each integral row has nonnegative measure by successive leading coefficient bounds, and a nonunit content costs at least \(\log 2\).
In a coprime univariate pair a nontorsion root of either row survives in the corresponding positive or negative part of the signed order.
The selected primitive polynomial divides that row over the integers, giving \(h\ge\exp(-C_0(1+h))\) by C147 v290.
For \(h<1\) the right side is at least \(\exp(-2C_0)\).
Below this threshold and \(\log 2\), the two primitive rows consist of signs, powers of the variable and cyclotomic factors.
The binomial expansion applies after removing the signs and powers.
For \(1/2\le\rho<1\) the logarithm in its radial approximation is bounded above by \(\log 2\) and below by \(\log|1-t^i|-\tfrac12\log 2\), an integrable function.
At the least active index \(\ell\) only the first harmonic of its own factor contributes, giving \(-a_\ell/2\).
Since both row means vanish, the absolute logarithmic difference has integral \(2h\), forcing \(h\ge1/4\) in this case.
This proves (3) including the constant and empty product cases.

For each prime power \(p^a\) the contribution to \(\varphi(d)^2/d\) is \(p^{a-2}(p-1)^2\), at least one except for \(2^1\).
Thus \(f\) and \(D=f/(1+\log(2f))\) tend to infinity.
For large orders the cyclotomic source is monic irreducible of degree \(f\ge2\), with unit constant term and zero measure.
The normalized nonconstant quotient meets C345 v995 (2), and \(M\le1\) eventually falls below its threshold uniformly in both rows.
The error then tends to zero independently of their degrees and the removed content.
Taking it below \(\gamma/2\) gives (4), while \(M>1\) already suffices.

### Entire images

For bounded orders the reduction of \(F_d(b,c)\) modulo any prime of \(b\) is \(\pm c^f\), also for \(d=1\).
The pointwise bound \(2^f\max(|b|,|c|)^f\) controls both new rows.
Thus C147 v292 (4) applies before substitution even if the second row later vanishes.
If there are no input variables, every surviving integral constant has measure zero or at least \(\log 2\).
For large orders and two nonzero rows, a common Laurent shift followed by an integral polynomial gcd leaves exactly the joint primitivity and rational coprimality required in (4).
The removed factors contribute nonnegative measure.
A nonconstant signed monomial preserves circle measure, including negative powers, leaving \(f m(N)\).
For unequal absolute values of the normalized nonzero integers, strict reverse triangle inequality holds at each nonreal primitive root, giving an integral product of modulus at least two.
Equal absolute values force both integers to be units.
With just one surviving row its full power remains, and two zero rows preclude any nonzero layer.
Additivity now proves (1) for every finite choice of multiplicities, including the empty product.

The divisor degrees sum to \(k\) including \(d=1\), so omitting the fixed small orders costs a bounded amount.
When the normalized constants differ in absolute value, \(Q^k-(Q-1)^k\ge Q^{k-1}\) and \(|U-V|\le2Q\), giving linear logarithmic growth uniformly for \(Q\ge2\).
Equal nonzero rows contribute at least \(\log k\), and opposite nonzero rows give the zero polynomial for even \(k\) and the full \((k-1)\)-fold row measure for odd \(k\).
This last measure formula also holds for a nonconstant signed monomial ratio or a single surviving row.
The row estimate and \(k-1\ge k/2\) suffice in these cases.
For the bounded remaining \(k\), enlarging the exponent constant by the logarithm of their maximum absorbs the factor \(k\) in (2).

### Fits, rotations and coefficient estimates

The denominator has degree \((k-1)s=r-t\), so the proposed numerator has degree at most \(r\).
The end coefficients exclude every common prime from \(R\), and the nonzero constant term excludes \(z\).
This proves coprimality against \(Jb^kz^r\) and hence against the numerator, which is nonzero by the lowest surviving coefficient of \(Dq\).
The error has exact order \(r+ks>2r\).
Every fit of length greater than \(2r\) has zero cross difference with this pair by its degree bound, hence differs only by a unit.
This proves both endpoints of the fit criterion, including \(A=0\) and \(s=r\).

Column subtraction removes both final terms from the determinant.
The successive leading coefficients in \(\lambda,\nu\) give \(-A(z)\), since \(\deg A<s\le r\).
Thus for \(A\ne0\) the degree in \(z\) is exactly \(d=\deg A\).
The circle root formula bounds the positive logarithm of each leading coefficient by the mean positive logarithm, trivially also at a vanishing coefficient.
The finite quadratic minimum varies continuously since its matrix on the free coordinates dominates the identity.
Rotation preserves the congruence, and truncating the trial product with constant coefficient one preserves admissibility and cannot increase its norm.
The torus automorphism \((z,\lambda,\nu)\mapsto(z,\lambda z,\nu z)\) preserves Haar measure.
Bounding the cofactors first avoids requiring independence of those cofactors from the rotated polynomials.
Cauchy–Schwarz bounds the integral of the squared output by \(3\cdot3\cdot 2^2\|v\|_2^2\|p\|_2^4\), and the input contributes \(\|p\|_2^6\).
Concavity of the logarithm gives \(H'\le3H+\tfrac12\log 37\) in the square root convention.
Since \(r\ge s+t>2t\), the exact integral fit \((Q,1)\) has \(n>4d\), so C934 v23 (2) gives (6) even for \(d=0\).
The case \(A=0\) needs no determinant.

The two subtractions expose \(B,C\) in orders \(r,r+s<n\) since \(p(0)=1\).
After removing these powers of \(z\), the constant coefficient inequality and the bounds \(\|p\|_1,\|v\|_1\le E\) give the two displayed estimates, with zero coefficients harmless.
Both positive logarithms are bounded by \(2a(x)+\log(12E^2)\).
Integration using (6) and subtraction of \(m(J)\ge0\) give exactly \(14H+2\log37+\log12\).
Adjoining and inverting \(z\) preserves the coprimality of \(b,c\), and multiplying by \(-z^s\) changes no modulus.
Thus (2) gives (7) for every surviving denominator image.
Eventually \(\mu^\alpha<\log 2\le\log k\), forcing the exponential branch to be at most \(\mu^\alpha\) and giving the stated necessary cost.
The sharp examples of v23 have \(r=\ell s,\ k=\ell+1,\ t=0,\ b=1,\ c=M^2\), so this conclusion applies even as their height ratio diverges.

### Sources and limits

I checked the selected decisions and the relevant reasoning and bindings of the five earlier independent findings below.
For C934 v23, C345 v995 and C147 v290 and v292 the text through the last prose newline before assessment matches each recorded candidate digest.
I checked the signed binomial identity of C345 v214 directly from the divisor product.
I accept the recorded Den09 v1 circle formula and Theorem 14 at the fixed Laurent polynomial scope, Bell's 2017 notes at pp. 3 and 6–7 including irreducibility at statement depth, and the Gauss lemma and localization argument recorded in C934 v1.
I found no unresolved source issue affecting these uses.
I did not re-audit the original publications, all upstream proofs or development history.
This finding covers the intermediate Claim and leaves individual factors within a specialized layer, numerator images of these fits, other coefficient patterns and Task completion outside its conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0934_v24.md#origin) | Mathematical comparison with the geometric denominators and the primitive estimate. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0934_v24.md#statement) | All input pairs, exponents, coefficient-one maps, surviving images, (1), (2) and the dimension reduction. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0934_v24.md#height) | Joint primitivity, order selection, Fourier limit and absolute threshold in (3). |
| [Finding](#finding) | [Large orders](../../claims/Yin_C_G0934_v24.md#large) | Primitive part, degree and uniformity of (4). |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0934_v24.md#substitution) | Small orders, gcd, content, vanishing rows and all quotient cases in (1). |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0934_v24.md#geometric) | Linear estimates, degeneracies and constants for every integer \(k\ge2\). |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0934_v24.md#sections) | Exact range, formula (5), reduction, uniqueness and maximal length. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0934_v24.md#rotations) | Determinant, degree, integrability, trial norms and all cases of (6). |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0934_v24.md#cost) | Both coefficients, common content, (7), sequence quantifiers and comparison limits. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, Laurent integrability and Jensen formula with boundary roots. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 and the shortest relation condition for each fixed image. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, degree, divisor factorization, integrality and irreducibility over the rationals. |
| [Finding](#finding) | [Laurent rings](../../claims/Yin_C_G0934_v1.md#identity) | Unique factorization and units under localization. |
| [Finding](#finding) | [Order convention](../../claims/Yin_C_G0147_v290.md#selection) | Primitive normalization of the selected nontorsion factors. |
| [Finding](#finding) | [Partners](../../claims/Yin_C_G0147_v290.md#partners) | Equation (3) for the positive or negative part of the signed order. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0345_v214.md#statement) | Finite signed expansion after removing monomials and signs. |
| [Finding](#finding) | [Binomial identity](../../claims/Yin_C_G0345_v214.md#length) | Möbius inversion and cancellation in the quotient. |
| [Finding](#finding) | [Pullback](../../claims/Yin_C_G0345_v995.md#statement) | Equation (2) with the full primitive output and \(M\le1\). |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G0147_v292.md#statement) | Coefficient-one maps, zero exponents and integer content. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G0147_v292.md#height) | Equation (4) applied to a reduced row before any substitution. |
| [Finding](#finding) | [Quadratic minima](../../claims/Yin_C_G0934_v23.md#statement) | Finite data, square root normalization and (2) for the exact fit of \(Q\). |
| [Finding](#finding) | [Sharp ratios](../../claims/Yin_C_G0934_v23.md#sharp) | Geometric family at positive excess length and scope of the height loss. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Unrestricted partner degree and the signed order estimate. |
| [Finding](#finding) | [R562 v214](Yin_R_G0562_v214.md#two-cyclotomic-blocks) | Normalized quotient and signed exponents. |
| [Finding](#finding) | [R2330](Yin_R_G2330_v1.md#finding) | Uniformity in map degree, primitive normalization and bounded output range. |
| [Finding](#finding) | [R2522](Yin_R_G2522_v1.md#finding) | Reduced rows, survival of only the selected image and content. |
| [Finding](#finding) | [R2525](Yin_R_G2525_v1.md#finding) | Finite inequality, degree zero and sharp examples. |
