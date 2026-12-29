---
author: Yin
---

# Unit norms and bounded words of determinant one

<a id="finding"></a>
## Independent review of C986 v11

At 2026-12-29T18:52 UTC I completed the mathematical check as a separate review agent for Yin with no role in developing the argument.
I checked the entire statement and proof of C986 v11, including (1)–(14), the comparisons and the final example, at SHA-256 DE128D716FD296646C346B3DCA5BB5522E8B4C52B3B86F164F11E00A907F5788.
I read the fixed text in isolation and sent an initial finding before consulting dependency decisions and source evidence.
No development discussion, author defense or earlier review of this argument entered the check.

**The conclusions follow with the stated hypotheses.**
The results concern individual unit words, with separate sufficient conditions for existence and for exclusion.
The existence of a suitable unit on shrinking records remains open.

### Trace representation and growth

Reciprocity puts the inverse in the order and gives the nontrivial involution since neither fixed root is possible.
Reduction by the quadratic over the trace field gives the indicated direct sum, and the coefficients of a fixed element then force its second coordinate to vanish.
The interpolation pairing with the powers divided by the derivative has determinant of modulus one.
Multiplication by any integral power of the root preserves this basis property, so the trace parameter is unique even at length \(N=d\).
Differentiating reciprocity gives \(P'(z^{-1})=-z^{2-d}P'(z)\) at a root.
This yields both \(F^*=-F\) and the parameter \(z^k Q(z^{-1})\) by matching the residue at \(z^{-1}\).
The two Vandermonde factors cancel the absolute norm of \(F\), and multiplication by \(a\) has determinant a unit in \(\mathbb Z\) exactly when \(a\) is invertible in \(R\).
These computations require no hypothesis about the degrees of powers.

Each coefficient of the quotient by \(X-z\) is a sum with weights of modulus at most one when the division starts at the appropriate end.
Evaluation against a block leaves just \(a_z z^{l+k-1}\).
The endpoint product eliminates both the initial index and \(k-1\), leaving the exponent \(N-d\), also for a translated word.
For each subfield containing \(\eta\), the quantity \(|\eta_t|\) is constant on each fiber, and \(\eta\) and its inverse are integral there.
This permits taking the largest radius in each fiber before multiplying.
The product counts conjugate embeddings separately.
In (4) the logarithm is positive since \(H=1\) forces \(U\ge1\).

The divided derivatives in (5) give a block with diagonal \(P(z)\) and no factorials.
In the column bound, division by \(q\) makes both the dimension term and the derivative cost \(O(\sqrt d\log d)\) for \(\mu\le1\).
The circle maximum bounds every coefficient, including when some roots lie on the circle.
In the regime of (6), \(N-d\sim N\) and \(U=d^2\).
Thus the degree lower bound diverges if \(\liminf\sqrt d\,g>0\), excluding every unit of relative norm one and every translate for \(Q=1\).
With all positive power degrees preserved, C147 v283 gives \(\mu\gg(\log\log d/\log d)^3\).
For \(b=d^{o(1)}\), the inequality \(g\ge\mu/b\) therefore gives the claimed strict bound for each fixed positive \(\epsilon\) eventually.
On shrinking Salem records, \(N\mu\) dominates both \(d\mu\) and \(\sqrt d\log d\), as required for the real-place estimate.
The separate polynomial coefficient case uses \(g\ge(\log 2)/(4d)\) and needs no power hypothesis.

### Classification and minimization

For a strict Salem record the residual unit after rounding has unit modulus off the two real places.
The sum of the positive logarithms over the field is at most \(\mu/2\), and removing repetitions can only decrease that sum when passing to the minimal polynomial.
Minimality includes competitors of degree \(d\) itself, so the residual real value is \(1\) or \(-1\).
Injectivity and \(\alpha>1\) give the sign and exponent uniquely, and applying the involution to the trace gives the minus sign in (7).

After replacing \(a\) by \(a\alpha^{-l}\), the odd exponent condition gives \(y=\epsilon x\) in the order basis.
For the even exponent and negative sign, the unit reduces to its own negative in both endpoint quotients.
Their characteristics divide two, and parity leaves only \((1,1)\) and \((2,2)\) for the absolute values.
Conversely \(2\in(\alpha-1)R\) gives integrality of the quotient representative and equality of the endpoint values gives absolute norm one.
Dividing by the representative in each row leaves a fixed unit.
Pairing the two terms over each trace embedding now gives (8) in both directions.
For fixed data (2) bounds the conjugates of the fixed unit, and the separate real endpoint inequalities bound the translation from opposite sides.

In (9) the sum of \(\log|F_\lambda|\) over the pairs is \(k\log\delta\).
The zero sums bound every coordinate below once the maximum excess is bounded above.
Finiteness applies to the actual units in \(A\) or to their relative norm values, so both minima exist.
Taking square roots of (2) leaves the factor \(\exp((d-1)r_t/2)\) when passing to (9).
Rounding at \(-L\), or at \(-L-e/2\) for the Salem representative, costs at most \(\exp(g/2)\) before summing the \(d\) terms.
These checks give both sides of (10).
The order \(A\) has full rank \(k\), and splitting each doubled complex coordinate into equal halves preserves cocompactness, including in dimension zero.
This proves (11) for fixed \(P\) only.
Substitution of \(U=d^2\) gives (14) with a weak inequality and the exclusion test with a strict inequality.

### Reflection and example

For (12) the geometric sum vanishes away from reciprocal pairs, and the surviving multiplier after division by \(F_v\) is \(-v^k\).
This gives \(i-j-k\) with the displayed overall sign even for a nonunit parameter.
The new determinant is the square of the old one.
The index interval and its negative meet at zero already for \(N=3k\), so the coefficient sum proves (13) on the full stated interval.
Restriction preserves the determinant by translation and unique continuation.
The equivalence allows a change in the fixed polynomial exponent and uses the polynomial coefficient bound.

In the example the residue \(9\bmod120\) misses all five cyclotomic conditions in C248 v1.
The unique exterior root tends to the real root of \(f\) above one.
The disjoint blocks in C986 v4 have coefficient sums in absolute value at most \(3^{r-1}\), and evaluation at the roots of \(h\) gives absolute resultant one.
Substitution of \(h(\alpha^{-1})=-\alpha^{-d}h(\alpha)\) gives the displayed ratio and the norm estimate since \(rd-N=3r\) and \(\log|h(\alpha)|\) stays bounded.
The endpoint values are both two in modulus, and the intervals selecting \(r\) eventually have length greater than 120.
For odd \(r\) the exponent is even and the sign negative without assuming record minimality.

### Source scope and limits

The selected internal inputs have proved decisions at the cited versions.
I checked the applications and comparisons below, taking the established degree bound and counting results at their indicated scopes without repeating their full upstream proofs.
The small determinant count does not isolate one, and the nonzero word count makes no unit assertion.
The recorded primary statement of Dimitrov, Dim19 v1 Theorem 1, applies since \(d>1\) and positive measure excludes cyclotomic \(P\).
For the unit lattice I used Conrad's order-level statement and the signature conventions checked in Section 3, pages 3–7.
I found no missing source input in this scope.
I relied on the recorded source inspections without a new audit of the original proofs.
This review makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace and endpoints](../../claims/Yin_C_G0986_v11.md#units) | Full hypotheses, all integral intervals of length at least the degree, (1)–(2), translation and determinant. |
| [Finding](#finding) | [Norm fields](../../claims/Yin_C_G0986_v11.md#fibers) | Every indicated subfield, (3)–(6), coefficient estimate and all conditional degree and real-place consequences. |
| [Finding](#finding) | [Salem units](../../claims/Yin_C_G0986_v11.md#salem) | Strict minimality, (7), all four classes, both directions and finiteness of (8). |
| [Finding](#finding) | [Logarithmic approximation](../../claims/Yin_C_G0986_v11.md#balance) | Existence of both minima, (9)–(11), Salem improvement and fixed-polynomial limit. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0986_v11.md#reflection) | Arbitrary integral words in (12), range and cost in (13) and both directions with variable exponent. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0986_v11.md#scope) | Sufficiency in (14), exclusion threshold and limits on existence. |
| [Finding](#finding) | [Long example](../../claims/Yin_C_G0986_v11.md#example) | Entire progression for sufficiently large indices, unit ratio, norm, parity of the block count and scale. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v7.md#setting) | Integral continuation, determinant conventions and the length regime in (2). |
| [Finding](#finding) | [Small determinants](../../claims/Yin_C_G0986_v7.md#lower-tail) | Ranges and limits of (13)–(15) as a comparison. |
| [Finding](#finding) | [Trace dual](../../claims/Yin_C_G0345_v626.md#conductor) | Interpolation pairing for the monogenic order only. |
| [Finding](#finding) | [Hankel identity](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde factorization for distinct roots only. |
| [Finding](#finding) | [Partial fractions and word](../../claims/Yin_C_G0986_v4.md#example) | Numerator normalization, unimodularity, coefficient sizes and length. |
| [Finding](#finding) | [Confluent determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized derivative columns at a multiple node and simple nodes. |
| [Finding](#finding) | [Measure bound](../../claims/Yin_C_G0147_v283.md#statement) | Asymptotic (3) for nontorsion units retaining all positive power degrees. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Same-degree competitors in (9) and the norm argument preserving degrees. |
| [Finding](#finding) | [Relative units](../../claims/Yin_C_G0454_v1.md#actual-order-relative-unit-generator) | Comparison of the generator in the actual order with the direct minimality argument. |
| [Finding](#finding) | [Single word criterion](../../claims/Yin_C_G0986_v5.md#statement) | Count at exponent two on shrinking sequences and its determinant limitation. |
| [Finding](#finding) | [Length choice](../../claims/Yin_C_G0986_v5.md#records) | Compatibility of the displayed lengths with the shrinking hypotheses. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G0248_v1.md#excess-three-family) | Unique expanding root, boundedness and positive limiting measure for the example. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | Application of the five congruence exclusions to the selected progression. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1 Theorem 1 at recorded statement scope for the separate polynomial coefficient corollary. |
| [Finding](#finding) | [Unit lattice](../literature/Con26/Yin_U002.md#con26-u002) | Cocompactness in every signature for a full order and the complex weights in (11). |
