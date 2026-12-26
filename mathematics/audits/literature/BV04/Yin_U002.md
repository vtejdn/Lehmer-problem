---
author: Yin
---

# BV04-U002: original quadratic, weak-duality and tangent method inspections

<a id="bv04-u002"></a>

## Source and inspection

Source edition: Boyd and Vandenberghe, Convex Optimization, published2004; existing retained author-hosted seventh printing with corrections2009, [BV04.pdf](../../../literature/pdf/BV04.pdf), with unchanged identity/acquisition. No new source bytes or retrieval.

Passages: Distinct original selected scopes: Example3.22 printed92/PDF106; AppendixA.5.5 printed650--651/PDF664--665; Sections5.1.1--5.1.3 printed215--219/PDF229--233, exact5.2 at printed216/PDF230; Sections3.1.3 printed68--71/PDF82--85, exact3.2 at printed69.

Inspection: Original2026-10-10 inspections only. Quadratic/Schur selected displayed calculations were checked; root text-read weak duality at 2026-10-10T11:22 and visually checkedPDF230; the tangent author text-read at 2026-10-10T13:01 without rendered-page inspection. The full original reader/depth/failed-tool and nontransfer boundaries are retained separately below.


This source home retains the original accounts from the [existing entrance](readme.md), with their original dates and scope.
Retaining these accounts performs no new original-PDF inspection or mathematical revalidation.
U001 sufficiently owns the distinct2026-10-12 separation/support inspection and remains unchanged.
The three earlier scopes below are not retroactively included in that later unit.

## Scope and actual inspection

Selected passages were read on 2026-10-10.
This is a contextual source reading, not a whole-book audit or acceptance of a general optimization algorithm for affine determinant functionals.
The title and copyright pages identify the authors, edition, publication year and seventh printing.

- Section 3.3, Example 3.22, printed p.92 (PDF p.106), computes the conjugate of a strictly positive quadratic form.
  On the real Hilbert space of Hermitian matrices, a quadratic form with strictly positive operator `C_c+eta`, where `C_c(x)=cxc` and `c>0`, has its square completion expressed by the inverse of that operator.
  Strict positivity is a necessary separate hypothesis.
  Neither attainment of a remaining infimum nor interchange of extrema follows from this conjugacy.
- Appendix A.5.5, printed pp.650--651 (PDF pp.664--665), derives Schur elimination of a variable from a quadratic form.
  Eliminating a maximizing variable gives the reduced Hessian by this block operation, with its sign determined by the negative Hessian in that variable.
  Positive-definiteness and global conclusions require separate arguments.

The displayed elementary calculations and their quadratic-form specializations were checked.
No surrounding algorithmic or complexity results were reviewed or transferred.
Other chapters remain outside the present scope.
No source prose was reused.


<a id="selected-weak-duality-attribution"></a>
## Bounded weak-duality method attribution for G0001

At 2026-10-10T11:22, root AI for Yin directly text-read the existing BV04.pdf at printed215--219 (PDF229--233).
The exact consumed passage is Section5.1.3, printed216/PDF230, equation(5.2) and its complete displayed proof, with the Lagrangian definitions from Sections5.1.1--5.1.2.
Root visually inspected rendered PDF230 to confirm the componentwise nonnegative multiplier condition which text extraction encoded ambiguously.
The standard-form linear-program illustration on printed219 was also read, as a comparison only.
The prior quadratic-form inspection above is unchanged.

The source proves that each feasible dual lower bound lies below every primal feasible objective, for inequality multipliers nonnegative and equality multipliers unrestricted.
This bound does not require convexity.
The [D195 arithmetic bundle investigation](../../../ledger/Yin_L_G0328_v1.md) uses precisely this weak-duality certificate method: its own finite coefficient inequality is multiplied by nonnegative weights and combined with its exact normalization and surplus constraint.
The local argument proves that inequality directly with its actual H,r,v,y and scalar parameters; source notation for multipliers is not imported as a change of convention.

No strong-duality theorem, existence/attainment of an optimal pair, simplex correctness, solver termination or floating-point certificate is adopted from this source.
Matching actual rational feasible upper and lower witnesses can establish optimality by the elementary lower-bound implication; failure to find such witnesses proves no obstruction.
This is bounded classical-method attribution and hypothesis inspection, not a whole-book review or new source acquisition.
The complete local proof and all native numerical certificates retain their own independent-review obligations.

<a id="selected-tangent-method-attribution"></a>
## Bounded first-order tangent method attribution for full-surplus geometry

On 2026-10-10T13:01, joint_boundary_research AI for Yin directly text-read the existing canonical BV04.pdf at printed68--71 (PDF82--85), using pdftotext with explicit page limits and layout preservation.
The precise consumed method is Section3.1.3 at printed69, equation(3.2): on an open convex domain a differentiable convex function lies above each affine first-order approximation.
The complete proof at printed70 was read, including the one-variable limiting argument, its converse and the line restriction giving the multivariate condition.
The concave reversal at printed70 and the logarithm example at printed71 were also read as adjacent context.
This is a bounded text inspection, not a rendered-page or whole-book audit.
Two attempted optional Python PDF libraries were unavailable; their import failures supplied no source evidence.
The available pdftotext extraction then produced the actual selected text.

The [D213 full-surplus argument](../../../ledger/Yin_L_G0347_v1.md#exact-tangent-union) uses the classical first-order tangent method with the ACTUAL scalar function f(S)=S log(S/2), on the open interval S>0.
Its derivative is 1+log(S/2), and its second derivative is 1/S>0.
Its tangent at s is therefore [1+log(s/2)]S-s.
Adding the exact linear term 2L gives the halfspace family used there.
D213 directly proves the precise difference S[(s/S)-1-log(s/S)] and its nonnegativity, so no general convex-optimization theorem or new regularity assumption is needed as an external premise.
Root's contribution of the tangent family and elementary logarithmic proof remains explicitly attributed in D213; this source note supplies classical method attribution and does not alter that contribution boundary.

No source statement about superlevel convexity, exact nonlinear optimization, finite-grid boundary completeness, parametric LP convergence or solver guarantees is imported.
Those matters are separately proved or explicitly limited in D213.
In particular convexity of f does not make its superlevel feasible set convex.
The prior weak-duality and Schur inspections above remain unchanged; this does not upgrade their scope or constitute a new source acquisition.


## Retention and applicability boundary

The actual local finite inequalities and matrix identities are proved in their responsible C/L homes.
No standard-theorem Claim, new proof contribution, new independent project review, solver guarantee or source-acquisition event is created by retaining these actual earlier readings.

<a id="jensen-probability"></a>
## Expectation inequality for a convex function

On 2026-12-26 UTC the coordinating researcher for Yin read the general statement in the [retained seventh printing](readme.md), §3.1.8, [printed p. 77, PDF p. 91](../../../literature/pdf/BV04.pdf#page=91), equation (3.5), and the continuation on printed p. 78.
I checked the displayed formula and its hypotheses on the rendered page.
I accept the inequality for a convex function of a random variable in its domain almost surely, when the expectations exist.
In [C933 v102](../../../claims/Yin_C_G0933_v102.md#digits) use the convex function \(-\log\) on the positive half-line.
For the fixed real argument in the estimate, each of the finitely many factors eventually lies in \([1/2,1]\), so the product and its logarithm are integrable before taking a limit.
This check concerns the statement and its application, without a new proof audit of convexity theory.
