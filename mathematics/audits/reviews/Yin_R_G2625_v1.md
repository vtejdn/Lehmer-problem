---
author: Yin
---

# Independent review of the rank cost of polynomial identities

<a id="finding"></a>
## Rank, surviving arrays and simultaneous substitutions

At 2026-12-29T09:21 UTC an isolated review agent for Yin independently checked the full statement and argument of [G0969 v1](../../claims/Yin_C_G0969_v1.md#question) before its first assessment.
The reviewed file had SHA-256 4E49C794EFFCBBBA2C128DDD58B7D2EEA5D54B8C4FB8CC35233CAAE7C3A531B2.
The reviewer had no role in developing the proof and formed and reported initial findings from the fixed text and necessary mathematics before checking dependency decisions, source evidence and the two strategy comparisons.
No earlier review verdict supplied a step of this check.

The proof establishes (1), (1a), (2), the derivative criterion and the claimed obstruction and existence ranges.
The obstruction concerns divisibility on the entire preceding integral kernel with control of the row norm.
It leaves open extra savings for selected columns and gives no conclusion about the existence of shrinking records.

### Rank and volume

In the matrix of Laurent rows, separate variables let one prescribed product of monomials select the full extension of a basis at every prefix.
The complementary columns of the inverse unimodular matrix are integral annihilators, so the part outside the preceding space is divisible by \(Q_j\).
In reverse order the earlier rows still span that space over the function field, making the subtraction valid for every minor at once.
After division by \(\prod_j Q_j^{k_j}\), the minor vector is a scalar times the primitive vector of the final lattice.
Bézout's identity makes that scalar an integral Laurent polynomial.
After shifting exponents, integrating one variable at a time bounds its logarithmic measure below by the logarithm of a nonzero integer's absolute value.
The leading coefficients vanish only on null sets and the logarithms of the moduli of nonzero Laurent polynomials are integrable.
This proves the lower volume estimate even for rows with zeros on the torus.

Almost everywhere the rows through step \(j-1\) span the complexification of \(V_{j-1}\), by the nonzero prefix minors.
Consequently each projected block uses a fixed orthogonal complement.
The log modulus of its normalized determinant is integrable by subtracting the log lengths from the log modulus of the unnormalized nonzero Laurent determinant.
In the squared determinant expansion independence gives one second moment determinant per first permutation.
The trace-one eigenvalue bound and concavity of the logarithm give a loss of at least \(\tfrac12\log(k^k/k!)\), at least \(k\log(2)/6\) for \(k\ge2\).
Zero increments use no copies and the coordinate example attains zero loss for \(k=1\).

For (2) each class admits at most the ball volume divided by \(|\det B|\) disjoint cells.
Multiplication by the integral index \(|\det C|\) gives the height factor with positive exponent in the image count.
The Gaussian majorant integrates to \((2\pi e n/s)^{s/2}\), and subtraction in a single fiber is injective.
The estimate includes full rank and the zero space is handled separately.

### Application and limits

Bounded degree and measure at most \(\log 2\) give finitely many integer polynomials by the coefficient bounds.
A strict decrease below that ceiling forces the degree and a unit leading coefficient, which suffices after a sign change.
Counting powers with multiplicity gives \(m(F_e)=e\mu\) directly.
The coefficient map for squaring fixes integral inputs modulo two and gains one digit on each congruent pair, giving successive moduli two, four and eight.
No degree preservation or reciprocity is needed for these uses.

Overlapping sign and difference indices can only lower the degree on the cube.
Survival therefore requires \(u+v\ge r\), giving \(3u+v\ge3r-2|J|\).
The triangular sign expansion has nonzero diagonal and the clearing factors are nonzero in the function field even for repeated substitutions.
Multiaffinity handles repeated derivatives.
For the full rank example, positive measure separates the two monic polynomials and base \(d+1\) preserves the tensor monomials without carries.
Then \(h(V)=0\), and dividing (1) with the replacement (1a) by \(n-\ell>0\) gives the displayed lower bound on \(H_a\) since projection can only shorten a row.

With \(D\ell=o(n)\), the initial height is \(o(n)\).
A fixed positive projected margin bounds the total rank increase by \(h(V_0)/g\).
At zero margin the same sublinear conclusion requires the stated \(o(n)\) single increments in addition to the loss for larger blocks.
Finite spanning subfamilies or stabilized prefixes suffice, and \(s\log(n/s)=o(n)\) gives the claimed abundance.

Fix \(P\) and the family sequence before passing to large \(D\).
At each fixed accuracy the total net size is subexponential, while each nonconstant bounded sign sum has an exponentially small failure probability.
Powering preserves probability arclength, so the sum of the absolute truncation errors controls the integral even after taking the maximum over retained vertices.
Diagonal thresholds give one common support, and the common log term integrates to \(6\mu D\).
The binomial tail gives \(D\ell=o(n)\).
The floors in \(3r-2q\) cost at most a constant and the term \(3D^{2/3}\) is sublinear, giving a lower limit of at least \(2\delta\log2\) for the margin per coordinate.

For the direct construction each real or imaginary normalized sign sum has squared interval widths summing to at most four.
The threshold \(t/\sqrt2\) gives the two-component bound \(4e^{-t^2/4}\).
The exponential moment is at most \(1+\int_0^\infty t e^{-t^2/8}\,dt=5\), so the probability of any failed row is at most five times the row count times \(e^{-CD}\).
Taking \(C\) sufficiently large and differencing within a largest class preserves the normalized bound after division by two.
The resulting logarithmic error is \(O(\log D)\), below the linear margin.
The limiting relative order exceeds the cited trace cutoff by \(1/4-\delta\) in the stated overlap, for different arrays and substitutions.

### Source coverage

The retained passages below support the normalizations, determinant convention and probability inequalities used here.
In particular the height warning in Den09 concerns absolute Weil height, whereas this proof uses total logarithmic measure.
The source checks used existing edition and passage evidence without a new inspection of the original proofs.
The comparison arguments were checked only for the indicated distinctions and cutoff.
This review covers neither the other results of those papers and project claims nor completion of the general gap problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0969_v1.md#question) | Proposed simultaneous test and its distinction from the two comparisons. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0969_v1.md#rank) | Saturation, every finite sequence, prefix ranks, integral quotient and both bounds in (1). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0969_v1.md#projection) | Complex projection, independent rows, (1a), zero increments and the single direction exception. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0969_v1.md#fiber) | Index, cell radius, Gaussian bound, injectivity and both endpoint ranks in (2). |
| [Finding](#finding) | [Identities](../../claims/Yin_C_G0969_v1.md#identities) | Record input, initial height, cube moments, (3) and both directions through order \(q\). |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0969_v1.md#test) | Quantifiers in (4), infinite families, projected margins and full rank cost. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0969_v1.md#range) | Common support, (5), floors, both concentration arguments, direct forcing and relative order. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0969_v1.md#boundary) | Scope of linear divisibility and remaining possibilities for selected columns. |
| [Finding](#finding) | [General contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and meaning of gap failure only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases and monicity below the ceiling. |
| [Finding](#finding) | [Power polynomials](../../claims/Yin_C_G0933_v8.md#powers) | Root product and measure at exponents four and eight. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) at \(p=2\) and \(a=4\). |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Integral symmetric coefficients and contraction under squaring. |
| [Finding](#finding) | [Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, probability normalization, Laurent integrability and Jensen's formula. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322, root formula with multiplicity and circle zeros. |
| [Finding](#finding) | [Minors](../literature/Kni14/readme.md#edition) | Equation (1) on p. 1 of v3, transpose and complex conjugation in Gram products. |
| [Finding](#finding) | [Jensen's inequality](../literature/BV04/Yin_U002.md#jensen-probability) | Equation (3.5) on printed p. 77 for integrable logarithms and the exponential moment. |
| [Finding](#finding) | [Hoeffding's inequality](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, printed p. 16, (2.6), independent bounded summands, both tails and constant cases. |
| [Finding](#finding) | [Faces](../../claims/Yin_C_G0933_v37.md#faces) | Comparison of sign expansion and parity cancellation. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0933_v37.md#tails) | Clipping, union bound and diagonal choice compared with continuous integration. |
| [Finding](#finding) | [Trace cutoff](../../claims/Yin_C_G0933_v37.md#vanishing) | Range of \(\mu,\gamma\) for (7) and (8) and the different array hypothesis. |
| [Finding](#finding) | [Conjugate sums](../../claims/Yin_C_G0933_v38.md#minor) | Comparison with the nonzero ordered minor in (14) and (15). |
| [Finding](#finding) | [Gram volumes](../../claims/Yin_C_G0933_v38.md#gram) | Role of translated minors in that volume comparison. |
| [Finding](#finding) | [Three lines](../../strategies/Yin_S_G0054.md#weights) | Context of the rational pencil comparison only. |
| [Finding](#finding) | [Third line](../../claims/Yin_C_G0345_v1036.md#scope) | Need for a third small primitive combination in that test. |
| [Finding](#finding) | [Exceptional arrays](../../strategies/Yin_S_G0051.md#pause) | Context of the exceptional selection question only. |
| [Finding](#finding) | [Radical sum](../../claims/Yin_C_G0933_v37.md#norm) | Role of nonvanishing in the earlier norm argument. |
