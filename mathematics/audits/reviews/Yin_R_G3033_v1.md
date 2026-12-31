---
author: Yin
---

# Independent review of the degree and denominator bounds at small house

## Finding

At 2026-12-31T03:57 UTC I found the full argument of [C1010 v3](../../claims/Yin_C_G1010_v3.md#statement) sound under its stated hypotheses, including both choices of support in (2), the ranges in (3)–(5) and the application in (6).
I checked the entire 14,476-byte working file with SHA-256 `8C1CD79E315C19961BAA7F5290D853E75855FF1FADAA6B887F6E878A694E2640`.
The source attribution in the scope discussion needs one correction.
This finding concerns an intermediate necessary condition and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh context and had no role in developing or repairing the proof.
The assignment supplied the fixed candidate, review questions, project context and notices of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical passages of C1005 v2 and Den09 U001 with assessment histories withheld.
I then checked the selected C1005 v2 decision, the applicable finding and bindings in R3020 and the source inspection and normalization caveat in Den09 U001.
I used no development dialogue or author defense.

### Dilation and support

Each trace root contributes \(z^2-y_i z+1\), including a double root when \(y_i=\pm2\).
Choosing one root from each pair gives \(Q(z_1,\ldots,z_g)=H(c)\) by the coefficient formulas for \(F_c\).
This value has modulus at least one by integrality and nonvanishing.
The unit torus maps onto \(K_g\) because the traces independently cover \([-2,2]\) and the signed elementary symmetric functions recover the coefficients.
Thus \(Q\ne0\), and \(t=0\) would contradict the strict norm bound.

Every chosen radius lies in \([e^{-t},e^t]\) by reciprocal pairing.
In each variable the first nonconstant Taylor term can be made positive relative to the value at a putative positive interior maximum, and a constant slice already attains its maximum on the boundary.
Moving one coordinate at a time and inverting the inner boundary circles therefore gives the product of the outer circles.
For fixed unit phases the common dilation sends the term indexed by \(k\) in \(w^WQ(\zeta_1/w,\ldots,\zeta_g/w)\) to a multiple of \(w^{W-\sum_i k_i}\).
The exponent is nonnegative since \(\sum_i k_i\le w(k)\le W\), and individual inversions take a weight maximizer to a frequency with signed sum \(W\).
This use of the maximum weight requires no homogeneity of \(Q\) or of \(H\).
The disk estimate at \(e^{-t}\) now gives \(1\le e^{tW-\eta L}\).
Each elementary symmetric function uses each trace at most once in any monomial, so ordinary total degree gives \(|k_i|\le L\).
Consequently every weight maximizer satisfies \(W/L\le s(k)\le R\), which also proves the bound for \(r=R\) without requiring a simultaneous maximizer.

### Integrality and multiplicities

The binomial products have distinct top monomials with nonzero coefficients and exhaust the monomials of total degree at most \(L\).
On the lattice simplex the evaluation matrix ordered by total degree is triangular with diagonal one, since a coordinatewise smaller index of the same total degree must be equal.
Successive subtraction gives integral expansion coefficients, and \(\prod_i a_i!\mid(\sum_i a_i)!\mid L!\) gives \(D\mid L!\).
The integral Laurent substitution then gives \(|b_k|\ge D^{-1}\) for each nonzero coefficient.
One placement on each support and all sign choices give at least \(2^s\binom gs\) distinct indices even with repeated magnitudes.
Orthogonality under probability arclength bounds their squared mass by \(\|H\|_{K_g}^2\), including the singleton case \(s=0\).

For (7), \(r\ge1\) and the sum of the signed cosines has absolute value at most \(r\), so the density is nonnegative with mass one.
After multiplying by the product of the signs, a surviving term has each label count \(n_j\) odd.
Its support is \(\sum_j n_j\) because every selected cosine forces a nonzero exponent and every constant selection forces zero.
For \(r=R\) the support cap gives \(n_j=1\) for all \(j\).
For a weight maximizer the inequality \(\sum_j(n_j-1)k_j\le0\) gives the same conclusion since all \(k_j>0\).
For each injection the \(2^r\) signed indices have the same coefficient \(b\) and cancel the product of the cosine factors \(2^{-r}\).
Swapping labels with equal \(k_j\) gives different density terms even when the resulting Laurent index is identical.
Thus the expansion counts all \((g)_r\) injections, with no division by multiplicity factorials.
The absolute bound on (7) gives \((g)_r/(D r^r)\le e^{-\eta L}\), as required.

### Degree ranges and scope

With \(t\le B/g\) both support choices satisfy \(ug\le r\le g\), forcing \(0<u\le1\).
The square root bound gives \(\log D-\eta L\ge r(\log 2)/2\) throughout.
For \(u\le1/64\) and \(r<g/4\), the falling factorial gives at least \(r\log(3g/(4r))\) for the same difference.
The derivative of \(v\log(3/(4v))\) is at least \(\log 3-1>0\) on \(0<v\le1/4\), so substitution of \(u\le r/g\) is valid there.
At \(r\ge g/4\) the square root gives at least \(g(\log 2)/8\), which covers the small branch through its endpoint since \(48<2^8\).
The other branch uses only the square root estimate.

For \(M\ge e\), \(L\ge M\) suffices directly, while \(L<M\) gives \(M\le L\log L<L\log M\).
For fixed \(u>0\) in range one has \(\log M=\log g+\log f(u)\), giving (4).
For \(u=g^{-a}\) with fixed \(0<a<1\), \(M=g^{1-a}(a\log g+\log(3/4))\) tends to infinity and \(\log M/\log g\to1-a\), giving the constant in (5).
For fixed \(A>0\) and fixed admissible rates the lower bounds therefore require degree at least of order \(g/\log g\) and denominator at least \(\exp(\eta L+g f(u))\) even with \(L\le Ag\).
Linearity extends forced vanishing to the span of excluded tests.
At \(L=\lfloor Ag\rfloor\) the lower estimate \((L/2)\log(L/2)\) for \(\log(L!)\) eventually exceeds \(\eta L+g f(u)\).
This comparison leaves existence of a separating test through that degree undecided in general.

### The selected family

The first 15,086 bytes of C1005 v2 end at the last line of the proof and have the SHA-256 recorded in [R3020](Yin_R_G3020_v1.md#finding).
Its selected decision and that review cover (1) for every sufficiently large positive multiple \(N\) of six.
At an exterior root of radius \(e^t\) the two reverse triangle inequalities in the factored parent equation give \(4\sinh((2N-1)t/2)\sinh((2N+1)t/2)\le1\).
This product increases strictly to infinity and equals one at the positive root, which belongs to the selected factor.
Hence the house of the factor is exactly \(\alpha_N\).
I used the reviewed reciprocity, degree bounds and uniform positive measure bound for this individual monic minimal polynomial.
The assertions about higher powers, orders and divided differences play no role here.

Irreducibility and \(\alpha_N>1\) exclude the two fixed points of inversion, so \(d=2g\) with \(g\asymp N\) and \(g\le2N\).
Pairing symmetric coefficients after division by \(z^g\) and using the stated recurrence gives a monic trace polynomial of degree \(g\) with integral coefficients.
The parent equation yields \(2\cosh(2Nt)=1+2\cosh t\) and \(e^{(2N-1)t}\le3\).
Thus \(t\to0\) and \(2Nt\to\operatorname{arcosh}(3/2)<1\) since \(\cosh 1>3/2\).
It follows that \(gt\le1\) eventually, so \(B=1\) applies whenever the remaining test hypotheses hold.

### Source attribution

At 2026-12-31T03:58 UTC I rechecked the revised [Den09 U001 source note](../literature/Den09/Yin_U001.md#root-formula-scope) and the [Hay59 U001 inspection](../literature/Hay59/Yin_U001.md#hay59-u001) that it cites.
The link text at [C1010 v3, line 269](../../claims/Yin_C_G1010_v3.md#limits) overstates what appears on pp. 1–2 of Den09, arXiv:0905.0604v1.
Section 1 there gives the Haar probability normalization and mentions Jensen's formula.
The explicit root sum is a deduction in the linked audit.
The citation should credit Den09 for the definition and Hay59, Part I, Section 1.2, pp. 3–4, (1.2), for the centered Jensen formula used in that deduction.

Here \(P_c\) is entire with \(P_c(0)=1\), so the centered formula applies at radius one.
For a leading coefficient \(a\), adding the interior corrections \(\log(1/|\alpha_j|)\) to \(\log|P_c(0)|=\log|a|+\sum_j\log|\alpha_j|\) cancels exactly the negative logarithmic radii, counting multiplicities.
Boundary zeros have integrable logarithms and contribute zero to the correction.
This gives the total logarithmic measure used here, with \(\log|a|=0\) for the monic factor.
The normalized height caveat in Den09 U001 does not affect this identity.
The source evidence suffices for the mathematics, and the attribution issue is confined to the citation wording.
I reused the recorded source inspections and the reviewed C1005 v2 inputs at their stated scope without reauditing the underlying external proofs.

The selected factors have total measure bounded away from zero.
For general monic inputs \(t\le m(P_c)\) alone supplies no \(1/g\) factor, so the small house hypothesis remains essential to this application of (3)–(5).

### Confirmation of the source clarification

At 2026-12-31T04:00 UTC I confirmed that the revised [C1010 v3, line 269](../../claims/Yin_C_G1010_v3.md#limits) resolves the attribution concern above.
The working file has SHA-256 `B61100F9E26953209D6BBD72A8469C30055A614383D994605D5ACE8AAFDA0342`.
Reversing the single specified replacement in memory reproduced the original SHA-256 `8C1CD79E315C19961BAA7F5290D853E75855FF1FADAA6B887F6E878A694E2640`.
The revised wording credits [Den09, Section 1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) for the normalization and links the [derivation of the root sum](../literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, Section 1.2, pp. 3–4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), including the treatment of boundary zeros.
The mathematical argument and my finding on its validity remain unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v3 context](../../claims/Yin_C_G1010_v3.md#origin) | I checked how the prescribed separation rate and the choice of factor enter the obstruction. |
| [Finding](#finding) | [C1010 v3 statement](../../claims/Yin_C_G1010_v3.md#statement) | I checked (1)–(6), the two choices of support, the universal square root bound and the stated parameter ranges. |
| [Finding](#finding) | [C1010 v3 dilation](../../claims/Yin_C_G1010_v3.md#dilation) | I checked reciprocal pairs with multiplicities, the torus norm, both maximum arguments and the weight and support inequalities. |
| [Finding](#finding) | [C1010 v3 coefficients](../../claims/Yin_C_G1010_v3.md#coefficients) | I checked factorial divisibility, integrality after substitution and the orbit estimate for arbitrary nonzero coefficients. |
| [Finding](#finding) | [C1010 v3 signs](../../claims/Yin_C_G1010_v3.md#signs) | I checked the probability measures, odd label counts, both extremal cases and the exact injection count with repeated frequencies. |
| [Finding](#finding) | [C1010 v3 rates](../../claims/Yin_C_G1010_v3.md#rates) | I checked both branches and their endpoints, inversion of the factorial estimate and both asymptotic regimes. |
| [Finding](#finding) | [C1010 v3 family](../../claims/Yin_C_G1010_v3.md#family) | I checked the integral trace representation, the house limit and the eventual choice of \(B=1\). |
| [Finding](#finding) | [C1010 v3 limits](../../claims/Yin_C_G1010_v3.md#limits) | I checked the span argument, the comparison at linear degree and the distinction between house and total measure. |
| [Finding](#finding) | [C1005 v2 statement](../../claims/Yin_C_G1005_v2.md#statement) | I used (1) for the particular irreducible reciprocal factor at sufficiently large multiples of six. |
| [Finding](#finding) | [C1005 v2 root](../../claims/Yin_C_G1005_v2.md#root) | I checked the maximal radius on the parent and its attainment on the factor. |
| [Finding](#finding) | [C1005 v2 measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked the scope of the linear degree bounds, reciprocity and the uniform positive lower bound on total measure. |
| [Finding](#finding) | [C1005 v2 selection](../../claims/Yin_C_G1005_v2.md#decision-powers-and-units) | I verified that the decision adopts (1) with R3020 for this version. |
| [Finding](#finding) | [R3020 v1](Yin_R_G3020_v1.md#finding) | I matched the proof digest, independent relationship and bindings for the root and factor estimates. |
| [Finding](#finding) | [Den09 U001 inspection](../literature/Den09/Yin_U001.md#source-and-inspection) | I checked the retained preprint edition and the coverage of Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic measure convention including the leading coefficient and unit circle zeros. |
| [Finding](#finding) | [Den09 U001 height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed normalization of absolute height is unused. |
| [Finding](#finding) | [Den09 U001 attribution](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the revised distinction between the definition in the preprint and the root sum derived in the audit. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula at radius one, the nonzero center value and the treatment of boundary zeros. |
