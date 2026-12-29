---
author: Yin
---

# Recovering several maximal poles from Fourier sections

<a id="finding"></a>
## Independent review of C986 v36

At 2026-12-29T21:32 UTC I found the full statement and proof of [C986 v36](../../claims/Yin_C_G0986_v36.md#statement) supported, including (1)–(11), the examples and the two comparisons.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development.
I verified the unassessed file at SHA-256 `171E56138B0F598CE7BDA11B462DC1062EAF6C3EA0DC4FACDF5CBA7B3497533F` and reported my first findings from that text before consulting the cited mathematics, decisions, reviews, source evidence or research context.
I received no development discussion, draft or author defense.

### The selected points

The integral rotation product and Fourier projection in v31 give (3) before any uniqueness hypothesis on poles enters.
Both local changes of variable in (4) have nonzero derivative at \(x\ne0\).
In a cyclic interval the exponents reduce to \(0,\ldots,2s-1\) after a nonzero rescaling of each column, even across a wrap.
For prime \(q\), Lemma 1.3 of Tao's preprint applies with rows \(i\) and columns \(-t\bmod q\).
Every smaller collection of columns extends to \(2s\) columns, so subtracting two representations with at most \(s\) nonzero terms proves uniqueness.

Over \(\beta\) the \(s\) nonzero leading terms cannot cancel as a vector.
On any fiber admitting a selection, rotation by \(\zeta^k\) moves index \(t\) to \(t-k\), so the selected points correspond exactly to the support of the unique sparse representation.
This already bounds the count by \(m_y\) if \(m_y\ge s\), even if some selected points are regular for \(Y\).
If \(m_y<s\), a higher maximum would survive in the sample by independence, a lower maximum or a regular fiber would fail the order test, and at maximum \(l\) the actual \(m_y\) terms give the representation.
Thus no restriction on the other fibers is needed, although \(u\) sums the heights of all distinct nonzero nontorsion poles meeting the threshold.
Conjugation fixes the distinguished column and permutes the others.
The finite selected set therefore gives a primitive squarefree polynomial, and summing \(h_{\rm abs}(x)=h_{\rm abs}(y)/q\) proves (5) without identifying selected points with poles on every fiber.
The prescribed fiber gives positivity, and multiplicity in \(T\) gives \(lu\le\mu\) even after cancellation.

### The integer order tests

The indices in \(I_0\) give nonconstant quotients after every allowed monomial shift, and at least one such index exists.
The adapted integral row of v31 can be chosen separately for each \(H_i\), with measure at most \(2H_i+O(1)\).
The improved box and coefficient bound, with \(m(D_0)\le1\), give logarithmic length \(O(B_i^2)\).
A nonzero two-column minor divisible by \(\lambda_i\) gives the same bound for \(\log|\lambda_i|\).
The offset contributes only a Laurent monomial to the quotient difference.
Zero rows outside \(I_0\) leave all principal parts unchanged at nonzero points.
Hence (7) holds in both directions even with common zeros, and the factor multiplying \(a_l(x)\) is the initial coefficient of \(D\) times \((qx^{q-1})^{-l}\).

Since \(q-1\ge s\), a representation omitting column zero can always be extended to an \(s\)-element set omitting zero.
This justifies both the positive span test and the exclusion test.
In (8) conjugation acts on the Fourier entries while the integral last column stays fixed.
After removing order \(h\) in each factor and evaluating at \(x\), distinct powers of \(T'\) separate the minors.
The product vanishes in \(\mathbb C[T']\) exactly when one factor vanishes, and full rank of its first \(s\) columns gives precisely the corresponding conjugate span.
Each family of sets tested is stable under conjugation.
Discarding identically zero coefficients preserves the strict order test, and \(v\ge l\) excludes the zero order vector.
Thus the rule selects entire classes in C147 v303.

### Size and moments

Each term of a minor uses just one \(P_i\), hence at most one entry per presentation and one added shift.
The norm uses at most \(q\) factors, so the proposed common radius suffices.
The extra generator \(1\) guarantees a nonzero substitution vector, and choosing one lift per exponent preserves the specialized lengths.
The logarithmic cost of the minor count and signed terms per factor is \(O(s\log(2s))\).
Together with \(O(sB^2)\) for the last column this gives the stated \(J_*\), independently of the number of sets tested.
Since \(n\ll A\le 2sB\le qB\), the logarithm in \(Z\) is \(O(B+\log(2q))\).
The nonempty selection bound first gives \(Z\gg u^{-1/3}\), then \(Z\gg L^4\).
Now \(qu\le1\) gives \(\log(2q)\ll L^2\), so (6) and \(B\le A\) imply \(A\gg L^2\).
Using \(A\le2sB\) in (6) gives \(B^2\gg L^4/s\) or \(B\log(2q)\gg L^4/s\).
Since \(\log(2q)\ll\log(2+1/u)\) and \(B\ge1\), this proves the second bound of (9).

For finite \(E_p\), the fiber minimum has loss at most \(q\delta\).
Parseval followed by concavity and subadditivity at exponent \(p/2\) costs \(q^{1-p}\) on each fiber and another factor \(q\) on integration.
Every \(r_i\) used in scaling is positive because a retained pole prevents equality with a Laurent polynomial.
Jensen's bound gives \(e^{2pH_i}\le4e^4 r_i e^{2q\delta}\), uniform even as \(p\) decreases to zero.
Subadditivity and the maximum then give both parts of (11).
Each ineligible index removes at most \(2s\) starts, and each eligible index contributes at most \(2s\) times, including when \(2s=q\).
For prime \(q\) the largest of the \(2s\) smallest eligible moments contributes once and bounds every omitted eligible moment from below.
This gives the exact positive parts in (1)–(2), including ties, \(q=2\), too few eligible indices and zero correction.
Infinite \(E_p\) is immediate.

For \(p=2\), \(b=0\) and \(q\delta\le1\), the exponential factor is at least \(e^{-2}\), and \(4s\le q\) gives \(q-2s+1\ge q/2\).
The further threshold \(s\le u^{-1/3}/\log(2+1/u)\) makes \(L^2/\sqrt{s}\le u^{-1/3}/s\).
For \(s=1\) the earlier ceiling improves the odd case.
For \(2s>q\) the separate quadratic comparison uses \(C=0\) and \(\mu\le1/2\).
The single quotient argument permits selecting all classes of pole order at least \(l\) once, with measure \(u\), regardless of the number of maximal poles.

### Sources and limits

I found the direct source evidence adequate.
I used Smy08 U001 for the primitive height normalization and checked Tao05 U001's proof of the Fourier minor statement against the required sign and range.
The sign \((-1)^{n(n-1)/2}\) in the differentiated alternant is a unit modulo the prime and does not change nonvanishing.
I relied on the recorded preprint inspections without reopening the PDFs or checking priority.
The six project inputs below have selected proved decisions, and their texts before assessment match the hashes in their respective independent findings.
I checked those bindings and the interfaces used here without repeating the full upstream proof audits.
This review covers the intermediate estimates only and makes no determination of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0986_v36.md#origin) | Comparison of recovering one point, a product and the individual maximal poles. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0986_v36.md#statement) | All hypotheses and conclusions (1)–(2), absolute constants, examples and comparisons. |
| [Finding](#finding) | [Samples](../../claims/Yin_C_G0986_v36.md#samples) | Equations (3)–(4), cyclic and prime minor conditions and uniqueness. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0986_v36.md#selection) | Both tests, all fibers, Galois invariance and (5). |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0986_v36.md#cost) | Individual changes of rows, integral lengths, common zeros, (6) and (7). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0986_v36.md#orders) | Both span families, integral norm (8), strict threshold and full order classes. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_G0986_v36.md#boxes) | Common lift, uniform lengths, (6) and both parts of (9). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0986_v36.md#moments) | Equations (10)–(11) for every allowed exponent, both counts and limiting cases. |
| [Finding](#finding) | [One maximum](../../claims/Yin_C_G0986_v31.md#statement) | Equation (1) with the restricted height sum and ceiling. |
| [Finding](#finding) | [Two-section selection](../../claims/Yin_C_G0986_v31.md#selection) | Single-point comparison by the ratio of leading terms. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0986_v31.md#sections) | Integral rotation product, total measure and (8) before the uniqueness step. |
| [Finding](#finding) | [Integer rows](../../claims/Yin_C_G0986_v31.md#rows) | Individual construction, measure of the combination, lengths and divisibility. |
| [Finding](#finding) | [Fiber estimates](../../claims/Yin_C_G0986_v31.md#moments) | Minimum weight, (10) and the Jensen estimate with separate scales. |
| [Finding](#finding) | [Single quotient](../../claims/Yin_C_G0986_v32.md#individual) | Quadratic part of (5) with the restricted choice of classes. |
| [Finding](#finding) | [Height threshold](../../claims/Yin_C_G0986_v33.md#statement) | Definition and multiplicity bound independent of the two-pole restriction. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0986_v33.md#principal) | Restricted single quotient argument and the product in (5). |
| [Finding](#finding) | [Four-section selection](../../claims/Yin_C_G0986_v33.md#selection) | Recovery of a product via the two determinants and the ratio test. |
| [Finding](#finding) | [Height and coefficients](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity and (4)–(5) for complex determinant-one changes. |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity and the individual row measure in (6). |
| [Finding](#finding) | [Order classes](../../claims/Yin_C_G0147_v303.md#statement) | Equation (2) for arbitrary finite lists with a common box and specialized length bound. |
| [Finding](#finding) | [Nonempty selection](../../claims/Yin_C_G0147_v303.md#iteration) | Absolute lower bound for nonempty unions of whole classes. |
| [Finding](#finding) | [Improved radius](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with coefficient and integrality conclusions preserved. |
| [Finding](#finding) | [Pole classes](../../claims/Yin_C_G0147_v310.md#poles) | Nonconstant products at denominator measure at most one. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, primitive factors, positivity and height under powers. |
| [Finding](#finding) | [Tao05 U001](../literature/Tao05/Yin_U001.md#tao05-u001) | Preprint v6, pp. 3–4, Lemmas 1.2–1.3, sign correction and distinct residues. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Coverage of v31's integer rows, selection, projection, moments and rounding. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Coverage of v32's individual estimate. |
| [Finding](#finding) | [R2756](Yin_R_G2756_v1.md#finding) | Coverage of v33's threshold, principal parts and selection. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Coverage of the complex height, coefficient bounds and adapted basis of C147 v293. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Coverage of C147 v303 for arbitrary finite lists. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Coverage of C147 v310's radius and pole class bound. |
