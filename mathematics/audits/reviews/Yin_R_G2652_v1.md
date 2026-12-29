---
author: Yin
---

# Independent review of the joint height bound from many small lines

<a id="finding"></a>
## The height threshold and the fraction of deleted targets

At 2026-12-29T11:38 UTC I found no mathematical gap in the full statement and proof of [C976 v5](../../claims/Yin_C_G0976_v5.md#statement) for Sheng Yin.
I checked the file before assessment at SHA-256 `191DE0E597FFE674868CC7B3D601C3D5C8172F49C9443246CE8313F3CD3481D8`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed candidate and the review instructions without drafts, development discussion, author defenses or prior verdicts.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessments, earlier reviews or source records.

The constants in (1) can be chosen simultaneously for all number fields, all coprime pairs with \(U(0)=1\) and \(V=z^b C\) for \(b\ge1,\ C(0)=1\), and all distinct lists including \(y_0=0\).
Failure would give a sequence by taking \(c=1/m,\ H_1=m,\ n_0=m\) for successive integers \(m\ge3\).
The smallness assumption concerns the sum over every root of each complete fiber, with multiplicity.
For the translation example, the joint mean of \(1+tz,z\) on the unit circle is at least \(\log(|t|-1)\) for integers \(|t|>2\).
Thus the specified choice of representative matters.

### Uniformity in the circle and in the approximation

The constant term one of each \(P_i\) makes its finite contribution nonnegative and ensures that its mean log modulus at depth \(s\) lies between zero and the full circle mean.
The height identity uses actual degrees and includes constant fibers.
The omitted mean of \(\log^+|y_i|\) has the required sign.
Coprimality makes \((U,V)\) a projective point at every angle, including those with \(V=0\).
The loss is exactly the negative log distance to that point.
Ties resolved by index give measurable sets, and zeros of nonzero polynomials on a circle cause only integrable logarithmic singularities.
The supremum in C976 v4 bounds the sum outside the deleted set after division by \(n\), even if some losses are negative.
It is taken separately at each embedding, so the resulting error is uniform over all angles and depths for fixed \(\delta\).
The loss at \(i=0\) is nonnegative and its full mean divided by \(n\) is at most \((H(s)-\gamma)/n\) by Jensen for \(U\).
This proves (2).

The absolute constant in the target height bound follows by averaging (6) of C976 v4 and adding the finite bound \(F_0+F_i\).
For each nonzero target the embedding mean of \(\log(1+|\sigma y_i|)\) is at most \(\log 2+h(y_i)\), and that of \(\log^+(1/|\sigma y_i|)\) is at most \(h(y_i)\) by the product formula.
This suffices for the use of (6) of C975 v4 even when its smallness hypothesis on \(\tau\) for the final theorem fails.
Indeed the boundary integral and the sum of interior depths there have a common majorant of mean \(O(1+H_*)\) since \(P_i(0)=1\).
The strip integral and the count of zeros near the circle then give the same tails for the disk average and the inverse radius.
Integrating \(\min(\beta,C(1+H_*)e^{-v})\) over \(v\ge0\) gives \(\beta(1+\log(C(1+H_*)/\beta))\) for \(C\ge1\).
The event can depend on all three coordinates.
Its probability on the nonzero list lies between \((k-1)/(n-1)\) and \(k/(n-1)\), hence is comparable to \(\delta\) eventually with absolute constants.
Returning to all indices multiplies its integral by \((n-1)/n\).

The operator kills both rows of the approximation, and the coefficient at order \(J\) of \(W\) is the contact coefficient times \(l\) factors in \([1/L,1]\).
The finite norm bound applies to the contact coefficient before these factors enter.
The product formula and Jensen therefore cost at most \(\gamma+\gamma_0+l\log L+Js\), where \(\gamma_0\) is the finite part of \(H_0\).
In the upper bound on the mean of \(X\) this leaves the nonpositive term \(-l\gamma\).
Moving a monomial of \(A\) across the operator costs at most \(2^l\) in the derivative expansion since every exponent difference has modulus at most \(J\).
The resulting inequalities (8) of C975 v4 apply almost everywhere for \(i\ne0\).
Applying the derivative bound on the whole nonzero list controls \(X_-\), using \(H(s)\le H_*\) and \(\log(1+H_*)\le H_*\).
At each embedding and angle the fraction contributing \(X_+\) is at most \(2\delta\), since \(X\) does not depend on the index.
Paying the inverse target term on the entire nonzero list costs an absolute constant.
Absorbing \(H(s)/n\) now gives (3) simultaneously for every admissible approximation and depth.

### The order of choices

For \(q=C_1l\delta\le1/2\) all the depths \(s/4^j\) remain admissible.
The remainder \(q^jH(0)\) tends to zero separately for each input.
Both \(\sum q^j\) and \(\sum jq^j\) are at most two, giving (4) with \(C_2\) independent of \(\delta\).
Hence \(T_*\) and the uniform bound \(L\) from C975 v3 can both be fixed before choosing \(\delta\), since \(\delta\log(1/\delta)\to0\).
Only the starting index of the estimates needs to depend on this choice.

The test \(A=1,B=0\) gives \(J=b\) and \(Js=1\) at \(s=1/b\).
Thus continuity gives the required intermediate depth \(t\), and \((d-1)t\le1<dt\) covers integral \(1/t\) as well.
The support union begins at zero and appending \(d\) produces at most \(L\) gaps.
Truncation preserves agreement modulo \(z^v\), leaves the constant term of \(A\) intact and cannot increase any coefficient maximum.
In the nonidentity case \(J\ge v\ge d/L\), so every retained exponent is at most \(v-d/L\le(1-1/L)J\).
At \(s=\min(t,1/J)\) we have \(Js\ge1/L\) and \(s<1/b\).
Consequently (4) gives \(T_*\le H(s)\le C_2+1\), a contradiction even if the second row has vanished.

Exact agreement forces \(U\mid A\) by coprimality, so both rows have the same polynomial multiplier \(P\ne0\).
The joint logarithm gains the mean log modulus of \(P\) at infinity and the log Gauss norm of \(P\) at each finite place.
Their sum is \(w(P)\ge0\), while the triangle inequality gives \(T(A,B)\le H_0+\log L\).
This excludes the proposed sequence.
With \(H(0)\) bounded, C904 v284 applies over the original field to give the asserted presentation.

### Evidence and limits

I checked the selected decisions and the relevant coverage in the six reviews below.
For each of those inputs the SHA-256 digest of the text before assessment agrees with the digest in its review.
I accept the recorded absolute height convention, root formula and centered Jensen formula at the stated scopes, including the treatment of circle zeros in Hay59.
I did not reopen the original publications, repeat the full proofs of earlier claims or assess Task completion.
The argument gives no bound from the height of a single factor of each fiber and uses no deletion estimate with \(\delta\) tending to zero along the sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v5 statement](../../claims/Yin_C_G0976_v5.md#statement) | All quantifiers, normalization, (1), presentation, translations and sequence of counterexamples. |
| [Finding](#finding) | [C976 v5 losses](../../claims/Yin_C_G0976_v5.md#loss) | Radial means, uniform deletion, zero index, signs and (2). |
| [Finding](#finding) | [C976 v5 contact](../../claims/Yin_C_G0976_v5.md#contact) | Every admissible approximation and depth, nonzero list, derivative and operator estimates, (3) and iteration to (4). |
| [Finding](#finding) | [C976 v5 threshold](../../claims/Yin_C_G0976_v5.md#threshold) | Order of choices, first test, continuity, initial presentation, truncation and both contradictions. |
| [Finding](#finding) | [C976 v4 statement](../../claims/Yin_C_G0976_v4.md#statement) | Sequence hypotheses, weights, maximum norm and the uniform constants in (1) and (2). |
| [Finding](#finding) | [C976 v4 finite terms](../../claims/Yin_C_G0976_v4.md#finite) | Finite target bound, minor estimate and constant terms. |
| [Finding](#finding) | [C976 v4 triples](../../claims/Yin_C_G0976_v4.md#triples) | Absolute constant and individual target bound in (6). |
| [Finding](#finding) | [C976 v4 averages](../../claims/Yin_C_G0976_v4.md#averages) | Vanishing finite contribution and uniform target heights. |
| [Finding](#finding) | [C976 v4 deletions](../../claims/Yin_C_G0976_v4.md#deletions) | Supremum at each embedding, ordering, positive part and fixed fraction limit. |
| [Finding](#finding) | [C975 v2 heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), constants, actual degree and multiplicities for fibers and the common multiplier. |
| [Finding](#finding) | [C975 v3 initial presentation](../../claims/Yin_C_G0975_v3.md#statement) | Joint and coefficient heights, order, support and both uniform bounds in (1). |
| [Finding](#finding) | [C975 v4 statement](../../claims/Yin_C_G0975_v4.md#statement) | Radial continuity and monotonicity, first order and separate smallness hypothesis for the earlier theorem. |
| [Finding](#finding) | [C975 v4 derivatives](../../claims/Yin_C_G0975_v4.md#derivatives) | Boundary data, strip and disk estimates and arbitrary events in (6) under the modified mean bound. |
| [Finding](#finding) | [C975 v4 operator](../../claims/Yin_C_G0975_v4.md#operator) | First coefficient, finite and infinite terms, substitutions and inverse target cost in (7) and (8). |
| [Finding](#finding) | [C975 v5 truncation](../../claims/Yin_C_G0975_v5.md#threshold) | Gap construction, coefficient maxima, relative separation and depth only. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | Full circle normalization, (2) and (3) over the given number field. |
| [Finding](#finding) | [C904 v284 lists](../../claims/Yin_C_G0904_v284.md#lists) | Common factor additivity and the upper bound from support and coefficient height. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, centered (1.2), circle zeros and the qualification on the theorem display. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, local degree weights and height in any containing field. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, §1, root formula, constants, zero and height convention. |
| [Finding](#finding) | [R2651](Yin_R_G2651_v1.md#finding) | Independent coverage of C976 v4, especially the order of the limits. |
| [Finding](#finding) | [R2644](Yin_R_G2644_v1.md#finding) | Independent coverage of the height identity in C975 v2. |
| [Finding](#finding) | [R2645](Yin_R_G2645_v1.md#finding) | Independent coverage of C975 v3 including the uniform bounds for the Taylor segment. |
| [Finding](#finding) | [R2647](Yin_R_G2647_v1.md#finding) | Independent coverage of the radial means, derivatives and operator in C975 v4. |
| [Finding](#finding) | [R2648](Yin_R_G2648_v1.md#finding) | Independent coverage of the truncation in C975 v5. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Independent coverage of the presentation and common factor estimates in C904 v284. |
