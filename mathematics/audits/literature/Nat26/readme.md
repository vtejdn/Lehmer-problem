---
author: Yin
---

# Nat26: supplemental source inspection

<a id="overview"></a>
## Unaudited discovery overview

The NIST Digital Library of Mathematical Functions is an online reference covering special functions, their defining series, transformations and applications.
Selected [original pages](#retained-selected-pages) locate the earlier uses in orthogonal polynomials and theta functions.
The following inspections concern the finite binomial theorem with a variable base and the elliptic modular lambda function at a cusp.

<a id="finite-q-binomial"></a>
### The finite product with one marked variable

On 1 January 2027 UTC I checked the statements of four formulas on the [official section](https://dlmf.nist.gov/17.2) for Sheng Yin after the attribution question in [R3278](../../reviews/Yin_R_G3278_v1.md#finding).
The [retained HTML](../../../literature/pdf/Nat26/section-17-2-20270101.html) displays release 1.2.9 of 15 December 2026.
It is the original UTF-8 response with embedded MathML, formula text and native equation anchors.
The 420293 bytes have SHA-256 `1eb99663052e81478b5eeeeeebb0679ee3553f4734ea7f7ff72ec785b5917cd2`.
The three referenced stylesheets are already in the same work group.
The [section contents](../../../literature/contents/Nat26/section-17-2-20270101.html.md) list all six subsections.
I used the mathematical text and equation data, without executing the page scripts or checking the rest of the chapter.

With base \(q=z\), [17.2.1](../../../literature/pdf/Nat26/section-17-2-20270101.html#E1) and [17.2.27](../../../literature/pdf/Nat26/section-17-2-20270101.html#E27) give the product defining \(G(N,k,z)\) in [C1027 v1](../../../claims/Yin_C_G1027_v1.md#quotient) by taking \(n=N,m=k\) in the coefficient formula.
Equation [17.2.32](../../../literature/pdf/Nat26/section-17-2-20270101.html#E32) uses the weight \(z^{N-k}\) for the term with lower index \(k-1\).
In [17.2.35](../../../literature/pdf/Nat26/section-17-2-20270101.html#E35) set the marked variable to \(-Y\) and \(n=N\).
The coefficient of \(Y^k\) in the finite product is then \(z^{\binom{k}{2}}G(N,k,z)\).
This supplies the attribution for the identity and the precise recurrence used in the local proof.
The local recurrence proves the polynomial identity even at specializations where a displayed quotient has zero denominator.

<a id="modular-lambda"></a>
### The first term in the elliptic nome

On 29 December 2026 UTC I checked the indicated formulas in [DLMF release 1.2.9](https://dlmf.nist.gov/), dated 15 December 2026, for Yin.
With \(q=e^{\pi i\tau}\), \(\Im\tau>0\), [§23.15(i) and (23.15.6)](../../../literature/pdf/Nat26/section-23-15-20261229.html#E6) give the nome convention and the fourth power of the ratio of two theta constants.
The series in [(23.17.4)](../../../literature/pdf/Nat26/section-23-17-20261229.html#E4) starts with \(16q\).
The [theta series (20.2.2)–(20.2.3)](../../../literature/pdf/Nat26/section-20-2-20261229.html#E2) and the [identities (20.7.12) and (20.7.14)](../../../literature/pdf/Nat26/section-20-7-20261229.html#E12) relate the values at \(q\) and \(q^2\).
The [normalization check in R2610](../../reviews/Yin_R_G2610_v1.md#finding) uses these formulas for attribution.
The [covering argument in C345 v1027](../../../claims/Yin_C_G0345_v1027.md#cover) derives the coefficient independently.
I checked the formulas and retained the four HTML sections with embedded mathematical markup.
The inspection did not extend to the underlying references or to offline rendering of the site.

The fixed U001 retains its original scope.
[U001](Yin_U001.md#nat26-u001) retains the original2026-10-07 finite-grid Hahn weight, norm and leading-coefficient normalization at statement/formula depth.

<a id="orthogonal-zeros-attribution-20261010"></a>
## Positive orthogonality and zeros, 2026-10-10

The G0001 actual-column author and coordinator independently read the official [DLMF18.2(i)](https://dlmf.nist.gov/18.2.i), equations18.2.1/18.2.1_5, and the first paragraph of [18.2(vi)](https://dlmf.nist.gov/18.2.vi), version1.2.8, release2026-09-15.
The former specifies integrable nonnegative weights with positive mass and finite absolute moments; the latter locates the simple zeros of positive-weight orthogonal polynomials inside the interval.
Inspection is statement/applicability depth.
The cited book proofs were not read.

This is classical attribution for the actual-column consumer's elementary sign-product argument.
Its partially orthogonal polynomial has a signed factor, so the full positive-weight conclusion does not cover that general argument.
The quadratic specialization has a positive weight and fits the classical scope.
The consumer supplies its full proof and precise remaining degree/content costs; this source note establishes no arithmetic income or gap theorem.

<a id="gaussian-theta-attribution-20261010"></a>
## Gaussian theta transformation, 2026-10-10

The theta formulas, complete local specialization, distinct original author/reviewer readings and their statement/application limits belong to [Nat26-U003](Yin_U003.md#nat26-u003).
The exact whole project review scope and unknown initial arrangement belong to [R_G653's historical comparison](../../reviews/Yin_R_G0653_v1.md#return-projection-isolated-whole).
The [retained page editions](#retained-selected-pages) do not enlarge those earlier reviews or establish a source-book proof audit.


<a id="christoffel-darboux-attribution-20261010"></a>
## Christoffel--Darboux telescoping attribution, 2026-10-10

The G0001 selected-column author and coordinator directly read [Nat26, DLMF18.2(v)/(18.2.12)](https://dlmf.nist.gov/18.2.E12) and the squared-norm and leading-coefficient conventions18.2.5/18.2.7, version1.2.8, release2026-09-15.
For x!=y the finite sum of p_l(x)p_l(y)/h_l equals the endpoint antisymmetric numerator divided by x-y, multiplied by k_n/(h_n k_(n+1)).
This is a classical source statement at definition/formula reading depth.
The cited book proof was not inspected.

The consuming argument proves its own finite recurrence telescope modulo Q(x),Q(y), without positive-weight, real-root or orthogonality assumptions on that quotient.
Nat26 attributes the mechanism; it supplies no missing theorem premise for the actual integer Gram commutator or selected primitive edge.
No classical priority or source-wide audit is asserted.
Acquisition for this scope returned HTTP 403; no local artifact was retained.

<a id="lagrange-interpolation-attribution-20261012"></a>
## Finite Lagrange interpolation attribution, 2026-10-12

The G0001 root author directly read the official [Nat26 DLMF3.3(i)](https://dlmf.nist.gov/3.3#i), equations [3.3.1](https://dlmf.nist.gov/3.3.E1) and [3.3.2](https://dlmf.nist.gov/3.3.E2), in online version1.2.8, release2026-09-15.
For n+1 DISTINCT real or complex nodes, these give the unique degree-at-most-n interpolating polynomial as the sum of nodal values times the finite product basis.
This is checked classical attribution and exact statement/applicability reading; the cited Davis book and historical proofs were not read.

The consuming argument uses distinct positive equally spaced rational nodes and evaluation at0, outside their interval.
The polynomial identity has no requirement that the evaluation point lie in the interval.
Its local proof and finite product/factorial estimates are supplied directly by the consumer; no interpolation error theorem, derivative-remainder formula or optimal extremal theorem is imported.
Existing fixed Nat26 units and their scopes are unchanged.
The bounded download for this additional scope failed; no local bytes were retained.

<a id="original-selected-source-use-homes"></a>
## Original selected source and project-use homes

These are source-only locators in Yin's original experimental-math-ai repository at fixed commit `f1ab0a38da990d7e62f5f79acff1dd2312149ca9`, checked against its local Git tree.
Remote access to that snapshot is unconfirmed; the links do not assert public availability, local receipt, a new mathematical adoption or an expanded historical review.

The earlier source descriptions have the following exact original homes; the project arguments remain distinct from their classical source attributions.

| Original source account | Particular source/use scope | Original project proof |
| --- | --- | --- |
| [U003](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U003.md) | q-Hermite I, positive real-base norm and terminating q-Chu--Vandermonde; project signed/complex continuation is separate. | [C_W0383](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/claims/Yin_C_W0383_v1.md) |
| [U004](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U004.md) | Wall weight identification; complete signed physical-functional equalities are a project deduction. | [C_W0385](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/claims/Yin_C_W0385_v1.md#d4d4-orthogonal-reweighting-wall-interface) |
| [U005](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U005.md) | Polynomial-discriminant normalization, with the project critical-value and degree/content bounds separate. | [C_W0333](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/claims/Yin_C_W0333_v1.md#t_w0004-higher-v-source-bound) |
| [U006](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U006.md) | Positive orthogonality/moments; the quartic Gaussian positivity and integration argument is local to the consumer. | [C_W0427](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/claims/Yin_C_W0427_v1.md#t_w0004-quartic-positivity-interface) |
| [U010](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U010.md#nat26-u010) | DLMF 15.4.24/15.2.4 finite Chu--Vandermonde with termination fixed before the nonpositive denominator limit. | [C_W0476](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/claims/Yin_C_W0476_v1.md#argument) |

The current U003 is Gaussian theta, corresponding to [original U009](https://github.com/vtejdn/experimental-math-ai/blob/f1ab0a38da990d7e62f5f79acff1dd2312149ca9/mathematics/audits/literature/Nat26/Yin_U009.md); it supplies none of the distinct U003--U006/U010 scopes above.
No current mathematical consumer in this repository was located for those former W-family source/use accounts.
They remain source-only background here, without a new adoption or automatic recovery of their other dependencies.
A future use must select the particular source statement and complete project argument with their actual hypotheses, edition and review limits.

The original author and separate reviewer readings of DLMF18.12.9 belong to [Nat26-U002](Yin_U002.md#nat26-u002), with their exact formula/attribution depth and unrecorded page-version limits.

The [located original U010/C_W0476 account](#original-selected-source-use-homes) separates classical attribution from the consumer's complete finite inclusion-exclusion proof.
The original sections 15.4 and 15.2 and their terminating-limit convention are not replaced by current U003 or a new local specialization.

<a id="retained-selected-pages"></a>
## Yin: retained editions for the selected formulas

These original official HTML pages display DLMF version 1.2.8, released 15 September 2026.
They retain native anchors, embedded MathML and TeX alternate text, with the directly referenced stylesheets and Section 20.2's two page figures in the same local work group.
The selection supplies these pages and their mathematical reading resources, without mirroring other chapters or the site's interactive services.

- [Section 18.19](../../../literature/pdf/Nat26/section-18-19-20261103.html#T1) contains Tables 18.19.1 and 18.19.2 used by [U001](Yin_U001.md#retained-original-check).
- [Section 18.12](../../../literature/pdf/Nat26/section-18-12-20261103.html#E9) contains equation 18.12.9 and its Szegő source note, checked in [U002](Yin_U002.md#retained-original-check).
  This retained page's displayed release does not identify the unrecorded release of the original U002 readings.
- [Section 20.2](../../../literature/pdf/Nat26/section-20-2-20261103.html#E3), [Section 20.7](../../../literature/pdf/Nat26/section-20-7-20261103.html#E32) and [Section 20.1](../../../literature/pdf/Nat26/section-20-1-20261103.html) supply the theta formulas and notation checked in [U003](Yin_U003.md#retained-original-check).

The supplied section contents are transcribed for [20.2](../../../literature/contents/Nat26/section-20-2-20261103.html.md) and [20.7](../../../literature/contents/Nat26/section-20-7-20261103.html.md).
