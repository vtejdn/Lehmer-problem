---
author: Yin
---

# Independent review of the determinant height bound from many fibers

<a id="finding"></a>
## The uniform bound

At 2026-12-29T11:32 UTC I found no mathematical gap in [C976 v3](../../claims/Yin_C_G0976_v3.md#statement), including (1)–(6).
I reviewed the entire working text with SHA-256 `BF4F0FFF99F79593A9CD8E765250633B397892195F58AC68402A8EF2F3EA75B6` before its assessment.
I was an isolated Codex reviewer for Yin and took no part in developing the proof.
I formed and reported my initial findings from the claim and the relevant mathematical passages before consulting prior assessments, reviews or source findings.
I then checked the cited inputs and their recorded evidence at the scopes below.

### Places and changes of coordinates

The estimate holds for every \(r\ge1\), every \(n\ge2\) and any \(n\) distinct algebraic directions.
The only size parameter of the quotient is the upper bound \(s\) on the union of supports in one presentation.
Independence gives a nonconstant quotient and rank two for both coefficient matrices, so \(s\ge2\), all the fibers are nonzero and a coefficient of \(W\) is a nonzero minor.
No cancellation of common factors is needed.

At a place over \(p\), the local degree \(ef\) times \(\log|x|_v\) is \(-f\operatorname{ord}_{\mathfrak p}(x)\log p\), as required by C904 v285.
The extension multiplicities at infinity and sums of relative local degrees at finite places both cancel the change in global degree.
For a univariate polynomial the Gauss norm of a product is multiplicative by reduction after scaling, and the complex root formula gives the corresponding sum of logarithms.
The leading coefficient then cancels by the product formula in a splitting field, counting roots with multiplicity and giving zero for a constant or any extra roots at zero.

For each ordered pair the coefficient bound at a finite place follows directly from the two products in disjoint variables.
Their average charges each fiber \(2/n\), exactly the weight canceled by rescaling its row in the determinant sum.
The inverse action on rows cancels the determinant of every basis change.
Only the original algebraic determinants \(\Delta_{ij}\ne0\) enter the global product formula, so the subsequent complex coordinates can vary freely with the embedding.

### Uniform local estimate

By Cramer's rule every normalized coefficient of the presenting pair is a ratio of two minors with denominator of maximal modulus.
The same invertible change on both pairs preserves their proportionality over the rational function field and cannot introduce a new exponent.
For \(b_i\ne0\) the shear gives \(y_i=-b_i/(a_i-tb_i)\).
A disk of radius \(c/n<1\) meets the unit circle in at most a minor arc, whose chord bound gives length at most \(\pi c/n\).
Choosing \(0<c<1\) leaves a direction \(t\) outside all these disks, including when \(n=2\).
Rows with \(b_i=0\) yield \(y_i=0\), and all normalized rows remain distinct.
The two distinguished coefficients satisfy \(1\le |1-ty_i|+|y_i|\), while \(B'\) has at most \(s\) terms, each with coefficient modulus at most two.

An integral vector outside the finitely many hyperplanes of exponent collisions separates the support.
On every translated circle the corresponding Fourier coefficient still has modulus at least \(1/2\).
For \(k\ge2\) surviving terms, BS13, Theorem 2.1, bounds the relative measure of the sublevel set in (3) by \(A_0e^{-u/(k-1)}\) with \(A_0\) absolute.
Indeed the interval is \([0,2\pi]\), the frequencies have zero real part and the supremum on any positive-measure sublevel set is at most \(e^{-u}/2\).
The one-term event is empty.
Since \(k\le s\), averaging over the translating point gives (3) with no dimension or degree loss.
In (4) the threshold \(2s\rho e^{-x}\) equals \(\tfrac12 e^{-s\log n-x}\), giving the integral bound \(A_0\int_0^\infty n^{-1}e^{-x/s}\,dx=A_0s/n\) for each row.

### Energy and summation

The sublevel induction in C904 v276 preserves a specified coefficient while removing a term on an intersection of measure at least half the squared sublevel measure.
Its resulting positive power bound after scaling gives null zero sets and integrable logarithms for every fixed nonzero complex Laurent polynomial here.
Thus the factorizations of \(W'\) and \(P_i'\) give absolute integrability of the logarithms of \(R(X)-R(Y)\) and \(R-y_i\) even with poles on the torus.
The positive part for a product involving a target circle is integrable by compactness of the circle and integrability of \(\log^+|R|\).
The centered Jensen formula gives the circle mean \(\log\max(\rho,|x-y_i|)\), including boundary zeros, with the case \(x=y_i\) immediate from constant distance.
The lower bound \(\log\rho\) controls the negative part and justifies (5).
For distinct circles, dropping the first truncation and averaging over the second gives at least the log distance of their centers even for intersecting circles.
Each diagonal circle contributes exactly \(\log\rho\) before weighting, giving (6).

I checked the sign in C345 v991, (21), by the Gaussian integral for \(-\log r\).
On compact sets the exponential series expresses the Gaussian quadratic form as a sum of squares with nonnegative weights.
The constant kernel integrates to zero by total mass zero, and each integral truncation is dominated by \(|\log r|\).
For the probability obtained by restricting \(\nu\) to a disk of mass at least \(1/2\) and normalizing, the variation of its difference from \(\lambda\) is bounded by \(2\nu+\lambda\).
The product of this bound with itself integrates the absolute logarithm by the preceding checks.
Dominated convergence therefore gives the stated energy inequality on increasing disks without a common compact support.

After cancellation of \(2q\), the coefficient of \(D_*\) is \(1/[n(n-1)]-1/n^2=1/[n^2(n-1)]>0\).
Thus no lower bound on the separation is required, and (2) gives an upper bound of \(\log(2Cn)/n\) for this term.
The diagonal costs \((\log(4s)+s\log n)/n\).
Together with twice the mean error in (4), this gives the claimed absolute bound at each embedding, hence globally since their weights sum to one and the finite contributions are nonpositive.

### Sources and limits

I found no unresolved source issue at these interfaces.
I used the recorded statement of BS13, p. 556, and the centered corollary (1.2) in Hay59, Part I, §1.2, whose boundary convention is confirmed by the recorded proof inspection.
I checked the height conventions against the source records for Smy08 and BGH21 and the reciprocal-distance sign attribution against R1530.
I did not recheck original source proofs or the unrelated parts of the supporting claims.
The mixed nonbinomial factor test in C904 v292 is a prospective application.
The present estimate supplies an upper bound and alone establishes neither that factor hypothesis nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Determinant bound](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Determinant bound](#finding) | [C976 v3 statement](../../claims/Yin_C_G0976_v3.md#statement) | All quantifiers, arbitrary common factors, height conventions and the absolute error in (1). |
| [Determinant bound](#finding) | [C976 v3 invariance](../../claims/Yin_C_G0976_v3.md#invariant) | Ordered pair weights, finite estimates, product formula and both local actions. |
| [Determinant bound](#finding) | [C976 v3 coordinates](../../claims/Yin_C_G0976_v3.md#coordinates) | Maximal minor, shear, support, coefficient and sublevel bounds, including (2)–(4). |
| [Determinant bound](#finding) | [C976 v3 energy](../../claims/Yin_C_G0976_v3.md#energy) | Absolute integrability, (5)–(6), disk limit, signed energy and final summation. |
| [Determinant bound](#finding) | [C904 v285 height](../../claims/Yin_C_G0904_v285.md#statement) | Definition (1), normalized finite valuations and Laurent monomials. |
| [Determinant bound](#finding) | [C904 v290 places](../../claims/Yin_C_G0904_v290.md#statement) | Multiplicities in field extension for the absolute height. |
| [Determinant bound](#finding) | [C975 v2 root heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), constants, root multiplicities and actual degree. |
| [Determinant bound](#finding) | [C975 v5 sublevels](../../claims/Yin_C_G0975_v5.md#boundary) | Separating circles and averaging in (6) for the normalized complex rows. |
| [Determinant bound](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable sets, imaginary frequencies and the absolute constant. |
| [Determinant bound](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with zeros on the bounding circle. |
| [Determinant bound](#finding) | [C904 v276 logarithms](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction in (5), complex scaling, null sets and absolute integrability. |
| [Determinant bound](#finding) | [C345 v991 signed energy](../../claims/Yin_C_G0345_v991.md#energy) | Gaussian proof and hypotheses of (21) for compactly supported real measures of mass zero. |
| [Determinant bound](#finding) | [C904 v292 comparison](../../claims/Yin_C_G0904_v292.md#statement) | Mixed nonbinomial factor and separate multiplier hypotheses of the proposed application only. |
| [Determinant bound](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Complex root formula and absolute logarithmic heights including zero. |
| [Determinant bound](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Local degree weights and finite valuation conventions. |
| [Determinant bound](#finding) | [R1530 on FMT24](Yin_R_G1530_v1.md#source-completeness-and-review-limits) | Sign convention for the reciprocal-distance logarithm in Remark 3 on p. 695. |
