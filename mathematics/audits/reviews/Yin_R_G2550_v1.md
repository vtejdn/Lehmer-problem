---
author: Yin
---

# Short representatives of traces and differences in reciprocal orders

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-29T01:51 UTC I found all the statements and arguments of [C926 v59](../../claims/Yin_C_G0926_v59.md#origin) supported at their stated scope, including (1)–(6), both examples and the two implications for the Salem count.
The separation is within each projected class.
The required bound across classes remains open, as does the unrestricted gap.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development and checked the supplied revision before any assessment, with SHA-256 **7E077479B213E4C11BE132C65039AF1466ECC6E3AA83831786A9EEFC55FACD9B**.
I formed and reported my initial findings from v59 and the relevant mathematical sections of C926 v54 and v56 and C933 v35 before consulting assessments or prior findings.
I then checked the cited decisions, review coverage, source records and applicability below.
I received no development discussion or defense and did not consult the draft.

### Recovering the product and separating the representatives

For either sign, the left side of the displayed identity in the proof of (1) equals \(xy\bar a-\varepsilon a\).
Subtracting \(\bar a-\varepsilon a\) gives \(\bar a(xy-1)\).
The scalar inequality for the mean square follows from \(t-1-\log t\ge0\) at \(t=|x|>0\) and the nonzero integer norm of \(w\).
The mean excess of \(M\) above one is at most the sum of the mean absolute deviations of \(|x|\) and \(|y|\) from one, hence at most \(2\sqrt\delta\).
The two arithmetic means bound separate geometric means, so this step requires no independence.
The bound is below \(0.842\) at \(\delta=0.01\) and defect \(0.3\).
The strict threshold forces the integral norm to vanish, and \(A\ne0\) permits cancellation in the field.

In an inverse pair with positive log modulus \(t\) for \(v\), the squared length excess is \(4\sinh^2 t\) and the sum of either defect's two contributions is at most \(8\sinh t\).
The addition formula gives superadditivity on the nonnegative axis, including for the square of the hyperbolic sine.
The first range in (2) gives \(4\sinh^2(k\mu)\le d/400\) and \(8\sinh(k\mu)/d\le1/(5\sqrt d)\).
In the second range, \(\cosh(1/20)-1<1/400\) and \(4\sinh(1/40)<1/4\).
In both cases equality at the endpoint of (2) is allowed.
The involution is an orthogonal permutation on the embedding coordinates.
Failure of (3) adds at most \(3d/400\) to the squared norm of the integral lift, leaving its unchanged nonzero coordinate available for (1).
The difference of the two squared field elements is then four, so the changed coordinate has the same square as before.
Expanding both translates by \(\pm2b\) gives the absolute inner product in (4), and the exceptional triples have excess \(8\|T_\varepsilon\|^2\ge8d\) by integrality.

### Counting classes and logarithms

The kernel of \(w\mapsto A_\varepsilon(w)\bmod 2L_\varepsilon\) contains \(L_++L_-\).
Conversely \(A_\varepsilon(w)=2b\) with \(b\in L_\varepsilon\) gives \(w-b\in L_{-\varepsilon}\).
The sum contains \(2O\), and the projected cosets are discrete with attained minima.
Independent changes of both minima lift by adding the two integral half-differences.
Orthogonality turns (5) into the required norm bound on \(w\), and either small defect suffices because neither projection vanishes.
After recovery of the product, the mean square of \(|\sigma w|-|\sigma w|^{-1}\) equals \(2(\|w\|^2/d-1)\).
Both defects are therefore below \(0.3\), allowing either coordinate to stay fixed while replacing the other by any tied minimum.
This proves uniqueness up to sign on each side.

For two units giving different vectors the quotient \(u\) has opposite logarithms in each selected pair and zero logarithms on all omitted pairs.
Their distance is exactly \([K:\mathbb Q(u)]m(u)>0\), where \(m(u)\) is the total logarithmic measure of its minimal polynomial.
Volume scaling for the disjoint open balls gives (6) for \(r\ge1\), even if some selected coordinates are dependent.
On the records with \(d\ge400e^2\), the full range \(1\le k\le1/\mu\) satisfies (2).
The two prescribed minima have squared lengths summing to \(4\|v\|^2\le4.01d\), meet the defect cutoff and exclude the zero class by (3).
The positive norms \(k\mu\) distinguish the vectors for different powers.
If records with \(\mu\to0\) exist at fixed \(r\), this lower count precludes a uniform bound there.
It need not force divergence of \(H^{1/r}\) for growing \(r\).

### Examples and the Salem restriction

For odd \(n\ge3\), \(x^n-x-1\) is negative for \(x\le1\) and increases strictly on \([1,\infty)\) to cross zero before two.
The sole real embedding of the trace field has negative quadratic discriminant, giving precisely the two embeddings where the involution acts by conjugation.
At \(s=1-(\log n)/n\) one has \(s^n\le1/n<1-s\) for large \(n\).
Together with the upper estimate this bounds every absolute radial logarithm by \(O((\log n)/n)\).
The unit norm cancels the linear term in the exponential expansion and \(d\le2n\) makes the remaining total tend to zero.
Here \(A_+(\beta)=2\beta\ne0\) but \(\beta^2\ne1\), independently of irreducibility of the displayed polynomial.

For even \(N\) the comparison uses the selected factor \(R_N\).
The scale of \(h\) permits all positive powers through \(cN/\log N\) for a sufficiently small fixed \(c>0\), while the ball requires \(k\,m(R_N)\le1\).
The uniform positive lower bound on that measure keeps the number of such powers bounded.

With one split real pair and conjugation exchanging every other pair, only the real embeddings can contribute to the defect.
For \(d\ge600\), Cauchy–Schwarz bounds it by \(2\sqrt{8.08/600}<1/4\) under the length cutoff.
Equality of the logarithms at the chosen real embedding determines the units up to sign and hence their class, since \(2O\) maps to zero.
A zero logarithm would give \(\pm1\) in the zero class.
The four sign choices yield just two opposite vectors, and exactly one embedding expands for each unit.
A proper subfield would repeat this expanding value, so the unit generates \(K\) and gives a Salem number after sign and inversion choices.
Conversely a Salem number of degree at least \(400e^2\) gives the same power count in its reciprocal order whenever \(k\mu\le1\).
Finiteness at bounded degree follows from the coefficient bound at bounded measure.
This proves both count implications without assuming strict minimality for the Salem input.

### Dependencies and source scope

For the unrestricted reduction I checked the strict drops of the attained degree minima, the removal of zero roots and proper factors, and the leading and constant coefficient bounds below measure two.
Smyth's strict threshold applies to these monic irreducible minimizers eventually.
The reduction uses only the record portion of R1890, independently of the code estimates.
The relative norm equation in v54 supplies context, and neither the Gaussian nor the theta estimates enter the argument.

For the comparison I checked the unique largest root in v54 (21), which precludes a power degree drop, and the relation length \(N\) for the specialization \((N-1,N)\).
The fixed integral in C345 v306 lies strictly below \(\log\theta\), so the selected factor eventually satisfies Smyth's hypothesis and its maximum absolute logarithm equals the positive exterior logarithm.
For even \(N\), substituting \(-z^2\) preserves the total measure and gives the fixed template \(a=z^2+1,\ b=z,\ M=2N-1\).
An irreducible rational factor of \(R_N(-z^2)\) with positive logarithmic measure therefore supplies the required lower bound by C879 v1.
I reused R1998 and the indicated earlier reviews at these interfaces, including the underlying factor bound.

I found the source evidence adequate for these uses.
I used the recorded source inspections for the Mahler convention, Lawton specialization and Smyth threshold, and the recorded Hironaka identification in R1998 for the polynomial only.
Smy15 gives the related fixed-field statement, while v59 proves the generation assertion here by counting embeddings.
I did not recheck original publications, the deeper arithmetic estimates behind C879, unrelated parts of the earlier proofs, or the draft history.
This finding concerns the intermediate Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v59 origin](../../claims/Yin_C_G0926_v59.md#origin) | Mathematical question, provenance links, comparisons and remaining count. |
| [Finding](#finding) | [C926 v59 product](../../claims/Yin_C_G0926_v59.md#product) | Both signs, all stable orders, nonzero coordinate, strict norm test (1) and constants. |
| [Finding](#finding) | [C926 v59 distance](../../claims/Yin_C_G0926_v59.md#distance) | Strict records, orthogonal lifts and equivalent inequalities (3) and (4) in either range of (2) including endpoints. |
| [Finding](#finding) | [C926 v59 classes](../../claims/Yin_C_G0926_v59.md#classes) | Linked projections, arbitrary shortest choices, uniqueness, packing and the power count in (5)–(6). |
| [Finding](#finding) | [C926 v59 control](../../claims/Yin_C_G0926_v59.md#control) | Odd and even families, one split real pair, degree cutoffs and both conditional conclusions. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Assignment context only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure and scope of the open gap. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases under failure of the unrestricted gap and eventual reciprocal units. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the records argument and R1890. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction only. |
| [Finding](#finding) | [C926 v54 statement](../../claims/Yin_C_G0926_v54.md#statement) | Reciprocal order, embedding convention, total logarithmic measure and maximum logarithm. |
| [Finding](#finding) | [C926 v54 relative units](../../claims/Yin_C_G0926_v54.md#pairing-results) | Relative norm equation as motivation. |
| [Finding](#finding) | [C926 v54 families](../../claims/Yin_C_G0926_v54.md#families) | Gaussian inverse as context and the eventual even-index factor bounds used in v59. |
| [Finding](#finding) | [C926 v54 counterfamily](../../claims/Yin_C_G0926_v54.md#counterfamily) | Largest root, asymptotic scale and preservation of degree at every positive power. |
| [Finding](#finding) | [C926 v54 specialization](../../claims/Yin_C_G0926_v54.md#specialization) | Fixed polynomial, direction, threshold and eventual reciprocity. |
| [Finding](#finding) | [C926 v54 quadratic](../../claims/Yin_C_G0926_v54.md#quadratic) | Substitution (22) and the uniform positive floor on the selected factor. |
| [Finding](#finding) | [C926 v54 decision](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | R1998 selection and attribution clarification. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | Independent coverage of the comparison family and identification in Hir10 (4) and Proposition 3.1. |
| [Finding](#finding) | [C926 v56 estimates](../../claims/Yin_C_G0926_v56.md#estimates) | Theta estimates for comparison only. |
| [Finding](#finding) | [C345 v306 integral](../../claims/Yin_C_G0345_v306.md#limit) | Quadratic fiber integral and strict comparison only. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Independent coverage of the integral and its normalization. |
| [Finding](#finding) | [C879 v1 statement](../../claims/Yin_C_G0879_v1.md#statement) | Fixed integral template and rational factors of positive measure for all large exponents. |
| [Finding](#finding) | [C879 v1 factor bounds](../../claims/Yin_C_G0879_v1.md#factor-bounds) | Positive floor for the rational factor using the actual degree. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | Independent coverage of the fixed-template factor estimate. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Jensen formula and total logarithmic measure. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 as inspected in arXiv:0905.0604v1, p. 12, including circle zeros. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded edition and scope of the coefficient endpoint qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169 for the two eventually small irreducible measures. |
| [Finding](#finding) | [Smy15 comparison](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 and Proposition 3 on degrees in a fixed Salem field, as background only. |
