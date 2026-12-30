---
author: Yin
---

# Integral characteristic polynomials of weighted paths

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer the weighted path construction at the simultaneous integral completion condition for a non-affine prefix. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume on a candidate satisfying the moment constraints with growing diagonal denominators and a degree or discrepancy escaping the free-endpoint obstruction. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="construction"></a>
## Constructing the polynomial before choosing the roots

2026-12-26T02:57 UTC.
The endpoint and denominator obstructions below leave the whole characteristic polynomial to be constructed.
The [trace composition result](../claims/Yin_C_G0345_v952.md#statement) also excludes seeking a new strict record by a full nontrivial polynomial pullback of fixed or growing degree.
Set aside incremental changes to the distance or the number of prescribed moments until a candidate addresses the integral completion.

2026-12-20 UTC.
The [prescribed endpoint in C917 v235](../claims/Yin_C_G0917_v235.md#fibers) is incompatible with a primitive integer prefix at either end of the indicated torsion fibers.
For a free endpoint on a cover of degree \(n\), let \(E\) be the unnormalized arc count discrepancy of the prefix from the prescribed fiber, including both lifts.
A successful completion of measure \(\mu\) requires \(\mu n(1+E)^2\) bounded below by an absolute positive constant.
A search with \(\mu\to0\) therefore requires \(\max(n,E)\to\infty\).
The [dyadic energy bound](../claims/Yin_C_G0917_v235.md#dyadic) applies more generally to one simple exterior pair.

2026-12-16 UTC.
Under the [macro-strategic tightening](Yin_S_G0001.md#adaptive-allocation), S21 serves as the second surviving genuine-integer construction probe alongside [S19](Yin_S_G0019.md#prescribed-factor), strictly confined to non-affine primitive integer moment prefixes \(s_0,\ldots,s_{2m-1}\in\mathbb Z\) whose Hankel determinant \(D=\det G_m\) and diagonal denominators grow at least logarithmically with the spectral scale \(k\) ([C917v221](../claims/Yin_C_G0917_v221.md#path)), tested directly through the exact two-parameter affine-lattice completion congruence and spectral interval (3)--(4) of [C917v233](../claims/Yin_C_G0917_v233.md#statement) and filtered by the compact sign-change moment estimate of [C917v234](../claims/Yin_C_G0917_v234.md#finite).
Bounded-loss paths (\(\ll\sqrt k/(\log k)^{3/2}\), [C917v213](../claims/Yin_C_G0917_v213.md#paths)), fixed-modulus and distance-8/11 code lattices ([C917v220](../claims/Yin_C_G0917_v220.md#compression)--[C917v221](../claims/Yin_C_G0917_v221.md#codes)), and all affine prefixes ([C917v233](../claims/Yin_C_G0917_v233.md#exclusion)) remain permanently closed.

2026-12-16T03:02 UTC.
For a proposed prefix, apply the [compact comparison and sign test](../claims/Yin_C_G0917_v234.md#statement) after cancelling common factors.
When the surviving degree ratio and the number of sign changes are in the range of the [moment estimate](../claims/Yin_C_G0917_v234.md#finite), the first moments already incur a large cost.
For a [sparse multiplier](../claims/Yin_C_G0917_v234.md#multipliers) test how much cancellation leaves the sign pattern intact.
Keep the full integral polynomial in any new attempt to close a weighted path.

2026-12-16T01:23 UTC.
Use the [two-parameter inverse](../claims/Yin_C_G0917_v233.md#inverse) to seek new primitive lists of moments.
The [full criterion](../claims/Yin_C_G0917_v233.md#statement) covers the specified squarefree trace polynomials, with one root immediately above four.
Check the [translate of the lattice](../claims/Yin_C_G0917_v233.md#offset) before testing the size of the difference between two completions.
For the [affine prefixes](../claims/Yin_C_G0917_v233.md#calibration) even varying both real terminal parameters gives just the [sextic](../claims/Yin_C_G0917_v233.md#sextic) in the required ranges, by the [all-length calculation](../claims/Yin_C_G0917_v233.md#exclusion) verified in [R2015](../audits/reviews/Yin_R_G2015_v1.md#finding).
End the search over this family.
A constructive answer to the [remaining existence question](../claims/Yin_C_G0917_v233.md#scope) would give a negative answer to the full problem.
An exclusion for all prefixes would address the Salem signature.

2026-12-15T16:48 UTC.
The [weighted path test in S1](Yin_S_G0001.md#adaptive-allocation) has a separate existence problem.
Unlike [prescribed-factor interpolation](../claims/Yin_C_G0917_v208.md#records), the [local congruences](../claims/Yin_C_G0917_v209.md#statement) generate a complete integer polynomial without specifying a target.
The [required lists](../claims/Yin_C_G0917_v209.md#construction) must exist at arbitrarily large integer parameters \(k\).
One strengthened edge must lie between long almost unweighted segments, and every other squared weight must be at most one.
The [spectral comparison](../claims/Yin_C_G0917_v209.md#transfer) then places the entire positive measure between \(\log(1+2/(5k))\) and \(\log(1+2/k)\).

The [Hankel parametrization](../claims/Yin_C_G0917_v212.md#statement) permits an equivalent search using moments.
The final leading determinant must be one, and closing it needs a [quadratic residue](../claims/Yin_C_G0917_v212.md#closure).
For the same moments the [interval and local residue tests](../claims/Yin_C_G0917_v212.md#interval) must admit one common parameter.
Changing that parameter keeps the whole output polynomial fixed.
The [explicit two-ended family](../claims/Yin_C_G0917_v212.md#family) has zero measure and fails the required strengthened-edge conditions.
The [positive integral lattice](../claims/Yin_C_G0917_v212.md#lattice) acts by the squared spectral variable.
It supplies no integral orthogonal basis or small-expansion metric for the original reciprocal operator.

<a id="loss"></a>
## How much weakening is necessary

For Yin the [corrected endpoint estimate](../claims/Yin_C_G0917_v215.md#contradiction) and [independent review](../audits/reviews/Yin_R_G1922_v1.md#finding) resolve the [earlier objection](../audits/reviews/Yin_R_G1918_v1.md#finding) in the replacement version.
Use [v215](../claims/Yin_C_G0917_v215.md#decision-both-cuts) for the finite bound at \(k\ge50\).
The old [v211](../claims/Yin_C_G0917_v211.md#contradiction) remains unselected, with no adopted use of its endpoint calculation.

The [weighted angular estimate](../claims/Yin_C_G0917_v213.md#paths) forces net loss at least a constant times \(\sqrt{k}/(\log k)^{3/2}\) as \(k\to\infty\).
It uses [prime-index congruences](../claims/Yin_C_G0917_v213.md#congruence) on the full integer polynomial and [a phase bound](../claims/Yin_C_G0917_v213.md#count) for all the edges.
Stop attempts to attain the required window with bounded total loss, including a bounded number of nearly severed edges with bounded remaining loss.
For the growing-loss case, determine which distributions of the weak edges can satisfy exact evaluations of the characteristic polynomial at several integral spectral values, including possible vanishing and the resulting derivative equations.
A new construction must respect [divergence of the interior denominators](../claims/Yin_C_G0917_v209.md#moments) as well.

2026-12-15T17:04 UTC.
[Consecutive random cuts](../claims/Yin_C_G0917_v217.md#statement) give two further constraints at zero and one.
If losses grow faster than the logarithm of the number of vertices, [almost all the expected count of gaps](../claims/Yin_C_G0917_v217.md#limits) must come from lengths congruent to zero or four modulo six.
If a positive proportion comes from lengths congruent to two modulo three, the cyclotomic factor \(\Phi_3\) is forced and the number of vertices must be at least exponential in the net loss up to absolute factors in the exponent.
Use the [supported lower estimate](../claims/Yin_C_G0917_v213.md#decision-weighted-discrepancy) in that implication.
Test the remaining congruence classes with the same cut probabilities and look for restrictions that also apply when the number of vertices is very large.

A [simultaneous upper estimate for finitely many powered discrepancies](../claims/Yin_C_G0917_v216.md#statement) cannot in general control the original weighted discrepancy, even after allowing arbitrary signed cyclotomic corrections.
The Salem examples there allow large measure and the comparison with small measure loses integrality.
Keep both restrictions for any such descent.

<a id="lattice"></a>
## Bounded diagonal moments cannot supply the construction

2026-12-15T17:13 UTC.
[For a positive definite integral lattice](../claims/Yin_C_G0917_v221.md#operator), one vector detecting an exterior eigenvalue gives a bound in terms of its squared length.
The [new explicit constants for positive distributions](../claims/Yin_C_G0917_v221.md#statement) supplement the [qualitative real-rate estimate](../claims/Yin_C_G0904_v199.md#statement).
On a successful path both the [individual diagonal denominators and the necessary length in the Hankel lattice](../claims/Yin_C_G0917_v221.md#path) grow at least logarithmically in \(k\), with squared length used in the latter assertion.

Close the proposed [distance-eight construction](../claims/Yin_C_G0917_v220.md#construction).
Even without a distance restriction, [every fixed modulus](../claims/Yin_C_G0917_v221.md#codes) gives a positive gap because all diagonal moments have a common denominator.
For binary codes with minimum distance at least eleven on the intersection with the dual, [the first Chebyshev doubling](../claims/Yin_C_G0917_v220.md#compression) gives the much larger bound \(1/100\) through the integer symmetric matrix theorem.
The [zero-measure example](../claims/Yin_C_G0917_v220.md#example) at distance eight illustrates a limitation of that compression alone.
Leave the original path test open with growing diagonal denominators.

Ruling out the mechanism would require failure of every allowed list at every sufficiently large \(k\).
That conclusion would leave the unrestricted problem open.
