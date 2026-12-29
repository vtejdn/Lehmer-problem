---
author: Yin
---

# Contact with a constant at a nontorsion point

<a id="finding"></a>
## Independent review of the order bounds

At 2026-12-29T01:29 UTC an isolated Codex reviewer for Yin, outside proof development, found the full argument of [C963 v7](../../claims/Yin_C_G0963_v7.md#statement) valid at its stated scope.
The reviewed text before assessment had SHA-256 `A3A42DB6E5A924C13D4B9443409D835CA504E2B1563098A882238E30CE95E1D0`.
I formed and communicated my initial finding from that text and the relevant mathematical passages of C963 v1, C963 v5 and C345 v1000 before consulting earlier assessments and source evidence.
I used no development discussion, draft, strategy or earlier review verdict to establish the argument.
The origin links to the research assignment supply context only.

The bound \(k\ll s^6\log(2s)\) holds for every nonzero combination with arbitrary complex coefficients, distinct positive frequencies, either sign at each frequency and every nonzero point of infinite multiplicative order.
The additional bound on \(\log(2N)\) uses \(k>s(s-1)+1\) and the reduced frequencies of the actual support.
Dropping zero coefficients and using monotonicity in \(s\) gives the full column rank formulation, since the first nonzero derivative in the exponential coordinate has index \(k\).
The result still permits growing support in the low-cost criterion of C963 v1.

### The first determinant

Powering by the common divisor preserves the local order and infinite multiplicative order.
At zero the least occupied exponent gives a nonvanishing coefficient in the nonconstant part, and the leading column terms of the derivative matrix give a Vandermonde determinant times nonzero factors.
The recursion increases the degree by at most one and multiplies coefficient length by at most \(2j+(j+1)\).
Including \(n_i^j\), the clearing powers and the determinant permutations gives (2).
For \(k>s\), replacing an occupied column scales the determinant by a nonzero constant and gives at least \(k-s\) orders of vanishing.
The original cleared determinant is integral regardless of the replacement coefficients, so separability and primitivity give the asserted power of \(P\).

### Relations over the curve

After a monomial shift, divisibility of \(\Delta Q\) by \(Q\) would force a single weight, inconsistent with the two specialization conditions even when \(\Delta Q=0\).
The tangent derivation therefore exists in the localization and is nonzero on at least one coordinate since \(g>0\).
Width additivity and separability give transcendence degree one and constant field \(\mathbb C\).
The ratios \(v_i/n_i\) separate the parallel groups, and their positive primitive weights give (5) with derivatives taken before reduction.

Within a group the basis expansion of the coefficients retains a nonzero combination for each basis element.
Distinct positive exponents make each such function nonconstant by its least term, and regularity at zero and infinity forces a finite nonzero pole, necessarily simple.
On each shifted term the two occurrences of \(A\) cancel before the next differentiation, giving (7) without treating \(A\) as constant.
In the determinant expansion the smallest possible sum of the derivative orders requires distinct orders starting at zero in every group.
The coefficient there factors into the interpolation determinant for those orders at the distinct ratios and the individual Wronskians.
Interpolation also works at ratio zero.
If a Wronskian vanished, a plateau in the successive row spans would give a stable proper span whose normalized pivot rows have zero derivatives, contradicting independence over the constants.
This proves the exact degree in (8).

In the adjugate multiplication the cofactor for row \(l\) consumes at most \(T-l\) shifts of the available \(L-l\) equations.
Thus \(L-T\ge T+1\ge d+1\) provides the entire square system for the coefficients of the recurrence, including \(d=0\).
For a nonconstant primitive monomial the substitution into the function field is injective.
At a simple pole the leading determinant reduces after row and column scaling to the evaluation of monic polynomials \((j+l)!/j!\) of consecutive degrees at distinct positive integers \(j\).
It cannot vanish, excluding every nonconstant group from the relation.

Two independent constant monomials would make both coordinates algebraic, so at most one group is exceptional.
At the specified point its primitive value is nontorsion.
Every column can be deleted without losing the point rank \(r\) because all coefficients on the support are nonzero.
The minors transfer this fact to each conjugate without conjugating the coefficients.
The surviving minors give rank at least \(r\) after each deletion over the function field.
Equality for the whole matrix would give a relation using a nonconstant column, proving the required strict increase of rank at the generic point.

### Projection and estimates

The box count in (11) gives the claimed strict approximation even for \(B_0=1\).
The inverse modulo \(g\) makes the lift integral, and the common divisor condition forces a nonzero vertical coordinate in addition to the horizontal last vector.
Clearing and shifting bound the vertical degree by \((L+1)V\), and the entry lengths and at most \(2^s L^s\) determinant terms give (12).
The first \(r+1\) rows give a nonzero specialization, so a common factor through a specified point would satisfy both curve hypotheses and contradict the rank increase.
This also excludes \(M=0\) and an identically zero family on any specified vertical fiber.

Distinct powers of the indeterminate separate the remainders modulo each power of a primitive factor of \(F\).
Consequently the primitive gcd \(H\) divides all the polynomials and is nonzero at the specified points.
The kernel consists of the stated coprime pair times a polynomial of degree below \(h\), giving rank \(q_0=2M-h\).
On a fiber the \(r_{x_0}\le M\) different second coordinates follow from coprimality and the existence of a nonzero specialized polynomial.
Evaluation at them gives independent conditions on \(H(x_0,Y)K[Y]_{<q_0}\) even if the degree of \(H\) drops.
Constant row reduction makes at least \(r_{x_0}\) rows of each maximal square block divisible by \(X-x_0\).
The monic rational product therefore divides each coefficient of the selected nonzero minor in the auxiliary indeterminate.
Its primitive normalization counts every embedding with the required repetition, so the measure is \(g\,m(P)\), including finite places.
The determinant length bound with \(q_0\le 2(L+1)sg/B_0\) gives (13).

In (3) the degree bound gives \(\log\deg P=O(x)\), and \(y/\log y\) increases for \(y>e\).
Voutier's theorem thus gives the stated reciprocal bound for large degrees.
Corollary 2 covers bounded degrees at least two, and the rational case has measure at least \(\log 2\).
After canceling \(g\), (13) gives the first inequality in (14).
Taking logarithms with \(N\le 1+(B_0+1)^{s-1}\) leaves a term \(O(\log(1+x/s))\) absorbable for large \(x/s\).
Substituting \(x\ll s\log(2s)\) into the increasing function in the last estimate retains the single logarithm in (1).
The cases \(k\le L\) and \(s=1\) require no projection.

For the further order estimate, the formal substitution measures the \(Q\)-valuation because its linear term on \(Q\) is nonzero.
Full column rank in the first \(L\) rows permits distinct positive initial orders at most \(L\) after removing constants and changing columns.
The falling factorial determinant is nonzero and the sum of the largest \(s\) allowed orders minus \(s(s+1)/2\) is \(s(L-s)\).
Applying (1) to the exceptional group after the main proof supplies full rank and hence the stated \(O(s^7\log(2s))\) bound without circularity.

### Sources and limits

The recorded source passages below support the inputs used here.
I checked their normalizations, degree ranges and applicability, without rereading the original publications or auditing their proofs.
The earlier project arguments were compared at the indicated passages only, and the adaptations were checked directly.
No independent conclusion about the rest of those claims, the existence of low-cost zeros or completion of Lehmer's problem follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0963_v7.md#origin) | Comparison with the earlier bound in terms of the weights and the change in the projection argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0963_v7.md#statement) | All quantifiers, both bounds, the actual support restriction and rank equivalence. |
| [Finding](#finding) | [First determinant](../../claims/Yin_C_G0963_v7.md#first) | Frequency reduction, nonvanishing, divisibility, length and height in (2) and (3). |
| [Finding](#finding) | [Curve](../../claims/Yin_C_G0963_v7.md#curve) | Tangent derivation, parallel groups, shift elimination, exact degree and pole contradiction in (4) through (9). |
| [Finding](#finding) | [Constant group](../../claims/Yin_C_G0963_v7.md#constant) | Exceptional value, deletion ranks, conjugation, strict rank increase and determinant valuation. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0963_v7.md#projection) | Lift, common zeros, gcd, maximal minors, repeated powered conjugates and estimates (11) through (13). |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0963_v7.md#bounds) | Absorption, derivative order, small cases and valuation with an exceptional group. |
| [Finding](#finding) | [Low-cost criterion](../../claims/Yin_C_G0963_v1.md#criterion) | Scope of the unresolved construction with growing support. |
| [Finding](#finding) | [Integer weights](../../claims/Yin_C_G0963_v5.md#statement) | Earlier order estimate compared with the current coefficient independence. |
| [Finding](#finding) | [Earlier projection](../../claims/Yin_C_G0963_v5.md#projection) | Comparison of factor hypotheses and primitive gcd construction. |
| [Finding](#finding) | [Earlier singular minor](../../claims/Yin_C_G0963_v5.md#minor) | Kernel and rank calculation and the role of powered root repetitions. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0963_v5.md#approximation) | Box count, coprime projection and rank two lift. |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0345_v1000.md#derivations) | Width and separability argument for the constant field. |
| [Finding](#finding) | [Wronskians](../../claims/Yin_C_G0345_v1000.md#minors) | Stable row spans and the pivot normalization argument. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 on content over unique factorization domains and its divisibility consequences. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula, integral factors and scaling in all places under powering. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Theorem and Corollary 2 for nonzero nontorsion algebraic numbers of degree at least two, including nonintegral numbers. |
