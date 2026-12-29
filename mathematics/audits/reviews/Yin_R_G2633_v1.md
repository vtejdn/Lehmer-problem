---
author: Yin
---

# Independent review of the logarithm coefficient bound over number fields

<a id="finding"></a>
## The bound and the finite coefficient sets

At 2026-12-29T10:19 UTC an isolated review agent for Yin checked the full statement and argument of [C972 v1](../../claims/Yin_C_G0972_v1.md#statement) before its initial assessment.
The inspected file had SHA-256 6A280BDE9003F8E4316FF092BD7082EA0BADFC8C8EB387604887F5BE9CD3FBE0.
The reviewer had no part in developing the proof and received no development discussion, author defense or prior verdict.
The reviewer formed and reported an initial judgment from the claim and the needed mathematical passages before consulting source records and the assessments of the cited claims.

The argument proves (1) with an absolute constant for each fixed integer \(L\ge2\) on a sufficiently late tail, together with the asserted finiteness and the conditional statement about the common field.
The onset can depend on \(L\) and on the sequence with its fixed bounds \(D,A\).
There is no requirement that \(b_i\) tend to infinity.

### Algebra and the exceptional positions

The first nonzero coefficient of \(X-Y\) survives division by \(Y\) and passage to the logarithm, so \(H_0=1\) even for \(b=1\).
Dividing by successive factors \(1-u_mz^m\) preserves integrality and fixes the next \(u_m\) uniquely.
The formal logarithm gives (2) coefficient by coefficient.
When all proper divisor coefficients vanish, induction in increasing divisor order kills every earlier factor contributing to (2).
At an occupied position of this kind the product of the absolute conjugates over the embeddings is at least one, so their arithmetic mean is at least one.
For all positions up to \(Lb\) the denominators divide \(\operatorname{lcm}(1,\ldots,L)\).

The comparison with integer Euler exponents concerns allowing algebraic integer coefficients.
For instance, take \(X=1-\omega z^b\) and \(Y=1\) with \(\omega\) a primitive cube root of unity.
The exponent at \(2b\) in the expansion using powers of \(1-z^m\) is \((\omega^2-\omega)/2\), of norm \(3/4\).
This example has zero Mahler cost and radial log maximum at most \(\log 2\).

### The ordered estimate

Jensen's formula gives nonnegative radial means bounded by the means at radius one.
Their sum at one embedding is therefore at most \(D\mu_i\), whereas averaging the identity for the absolute difference of the two log moduli gives \(\mathbb E\|G\|_1\le 2A\log(2L)\).
Common zeros cause no problem since both logarithms are integrable.
Each reflection quotient has constant one and constant boundary modulus equal to the exponential of the corresponding radial mean.
Orthogonality gives the claimed bound for \(\|B-1\|_2^2\).

I checked the derivative and multiplier argument in (11)–(13) of C345 v904 for the scaled pair used here.
Writing \(B=D_XD_Y\) and \(\partial=z\,d/dz\), the two terms from the reflection quotients are \(D_Y\partial D_X-D_X\partial D_Y\).
The remaining term is \(B\partial g\), where the reflected logarithm \(g\) satisfies \([z^n]g=2\widehat G(n)\) for \(n>0\) since its real part differs from \(G\) by a constant.
The identity extends to circle roots by the square summability of \(1/n\).
At scale \(M\), truncating each analytic factor above \(2M\) with a smooth cutoff leaves all required coefficients unchanged.
The bounded factors stay uniformly bounded, also after differentiation divided by \(M\).
The symbol \(x_+\eta(x)\) on \(2G\) controls the truncated \(\partial g/M\) in \(L^1\).
Its derivative has bounded variation, so the kernel estimate by two differences applies even at the corner at zero.
Applying the symbol \(\phi(x)/x\) to the truncated derivative expression divided by \(M\) gives \(\phi(n/M)c_n\).
The telescoping sum covers both endpoints \(b,N\), and the last smooth multiplier restores \(R^{-n}\) there and throughout the interval.
This gives the stated \(W_0\) bound with absolute constants.

Through \(n_h\) the correction is a sum of shifts of the coefficients of \(B-1\), one per earlier logarithm term, with weights bounded by \(e\) times its absolute value.
The triangle inequality in \(\ell^2\) and probability arclength give the stated \(L^1\) cost.
Correcting the whole prefix includes every intervening zero.
Injectivity of the embeddings makes the first \(h\) ranks identical for every embedding.
Applying the inequality to the entire corrected polynomial and discarding later ranks from the lower bound gives (3) after averaging, with the same \(26e\sqrt{e^{2D\mu_i}-1}\) for all \(h\).

### Doubling and stabilization

At \(L=2^k\) an occupied proper divisor is at most \(Lb/2\) and has multiplier at most \(L\).
Thus the induction bounds the number of exceptions in the entire list by \(M_k\).
Choose \(B_k\) first, then take \(i\) late enough for the induction hypothesis, the radial estimate and absorption through rank \(B_k\).
At \(h=B_k\) losing the first \(M_k\) weights would leave at least \(\log((B_k+2)/(M_k+2))\), strictly greater than the absorbed upper bound.
Hence \(H_k<B_k\), and the same absorption at the actual count controls the full sum by multiplying the weighted bound by \(H_k+1\).
The ceiling and \(M_k=2^k B_{k-1}\) cost \(O(A(k+1)^2)\) in the logarithm per step.
Summing gives (1), including its counting term, and the bound at the next power of two covers any intermediate \(L\) after enlarging the absolute constant.

Each conjugate occurs with weight at least \(1/D\), so clearing the fixed denominators gives bounded integral minimal polynomial coefficients in degrees at most \(D\).
In either exponential, at most \(L\) nonconstant factors enter a term and the number of choices is bounded by the support bound in (1).
The resulting coefficients belong to a finite set and are integral by division in \(\mathcal O_K[[z]]\).
Along a subsequence stabilizing the lists of values, each finite subset of their union lies in every sufficiently late field of that subsequence.
A finite subset generating a field of maximal degree therefore generates the union's field and witnesses its eventual containment.
This leaves the ambient fields free to vary.

### Sources and limits

The recorded source checks suffice for all substantive external inputs used here.
I used Den09 for the measure convention and Hay59, Part I, §1.2, (1.2) for the centered formula with multiplicities and circle zeros.
The latter use avoids the defective general theorem display noted in the electronic edition.
JKS24, arXiv:2303.10919v2, Theorem 1.1(i) on page 3 and the specialization on page 4 give the required \(1/26\) bound with denominators \(j+1\) for increasing integer frequencies and arbitrary complex coefficients.
Periodicity identifies the long mean with probability arclength.
I checked applicability against the source units without rereading the original publications or auditing their proofs.
I checked the cited local passages at the scopes below without relying on the global conclusions of the earlier claims.
This review covers the intermediate claim only and leaves Task completion outside its scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v1.md#statement) | All field, order, measure and radial hypotheses, eventual bound (1) and finite coefficient sets. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0972_v1.md#divisors) | Integral recursion, formula (2), norm lower bound and common denominator. |
| [Finding](#finding) | [Ordered estimate](../../claims/Yin_C_G0972_v1.md#ordered) | Reflection, cutoff, full prefix correction, ordering and uniform error in (3). |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0972_v1.md#doubling) | Exceptional ranks, absorption, growth, rounding and order of choices. |
| [Finding](#finding) | [Coefficient sets](../../claims/Yin_C_G0972_v1.md#labels) | Both exponentials, integrality, finiteness and eventual field containment on the selected subsequence. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0917_v20.md#determinant) | Definitions of the means over embeddings and circles and the constant-one case of (4). |
| [Finding](#finding) | [Euler comparison and cutoff](../../claims/Yin_C_G0345_v1027.md#euler) | Integer exponents for comparison and the whole-quotient cutoff through the construction of the analytic polynomial. |
| [Finding](#finding) | [Integer recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integer Euler product convention for the comparison only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual rational factors and derivative identity (2), independent of any matching of roots. |
| [Finding](#finding) | [Analytic cutoffs](../../claims/Yin_C_G0345_v904.md#prefix) | Formulas (11)–(13), kernel bounds, telescoping and radial multiplier for complex polynomials. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability arclength. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered disk formula, nonnegative radial means, multiplicities and boundary zeros. |
| [Finding](#finding) | [Ordered Littlewood inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Complex coefficients, rank weights, constant and normalized single period. |
