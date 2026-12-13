---
author: Yin
---

# Independent whole-proof review of concentration of conjugate products in a cyclic group

<a id="finding"></a>
## Whole-proof finding

**The complete argument supports adoption of [C345 v916](../../claims/Yin_C_G0345_v916.md#statement) at its stated scope.**
I found no unresolved mathematical gap in (1)–(6), the applications or the required dependency interfaces.
The extra assumption for counting all pairs is sufficient and can be dispensed with for exact products, as explained below.
This finding makes no assessment or adoption decision.

Yin is the human record author of this review conducted at 2026-12-13T00:32 UTC.
I reviewed the fixed file with SHA-256 `C4F354892BC682B0FE1971FFD99755F1608E69C76254D4ACC3EA64065966135F` as a separate agent outside proof development, with no proposer discussion or defense.
The assignment identified C855 v2 as an adopted input.
I formed my findings from the candidate, its mathematical inputs and the original question before reading the earlier independent finding on that input.

### Units and the quadratic bound

All members of \(X\) are nonzero units.
For any one pair, both \(\kappa^{w_j}\) and \(\kappa^{-w_j}\) are algebraic integers.
Substituting \(T^{w_j}\) in their monic integral equations proves integrality of \(\kappa\) and its inverse, without a gcd condition or membership in the splitting field of \(\alpha\).
The norms of \(\alpha\) and \(\kappa\) have absolute value one, so each log sum vanishes and \(\sum_x |u_x|=2\mu\).

I checked [C855 v2, part A](../../claims/Yin_C_G0855_v2.md#statement) and [SC17–SC20](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) against both uses.
For a nontorsion unit \(\beta\) of degree \(n\), the finite-place terms vanish and the squared raw norm is \(n\sum_{i=1}^n\log^2|\beta_i|\ge 1/10\), counting both embeddings at every complex place.
In the [ordinary norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) the common modulus in each fiber gives the square sum factor \(e/f\) and degree factor \(1/(ef)\).
Thus each degree drop multiplies the squared norm by \(1/f^2\le1\), possibly leaving it unchanged, and both reciprocal and nonreciprocal endpoints are covered.
This justifies using the original \(D,d\) even with torsion quotients, without power stability, a restricted operator norm or any conditional total-measure bound.
In particular \(\mu>0\) and \(\max_b|b|>1\) by nonvanishing of the two square sums and the zero log sums.
The [adopted decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) and [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) cover this exact input.
I relied on that review for the underlying proof, including the reciprocal capacity estimate and accepted source inputs.

### Galois averages and constants

In the common finite normal extension, transitivity and equal stabilizer coset sizes give each prescribed image probability \(1/d\) on \(X\) and \(1/D\) on the orbit of \(\kappa\).
For fixed \(\sigma\), each list uses each conjugate at most once, even if the lists overlap.
Summing with the sign of \(v_{\sigma\kappa}\) costs at most \(\mu\) per list, giving \(S|v_{\sigma\kappa}|\le2\mu\), also for a neutral image.
Fixing a single index of weight \(W\) before averaging costs at most \(2\mu/d\) per coordinate in absolute value.
Thus \(\sum_b|v_b|\le4D\mu/(dW)\), and multiplication by \(D\max_b|v_b|\) gives the upper bound \(8D^2\mu^2/(dSW)\) in (4).
Comparison with \(1/10\) gives \(D\ge\sqrt{dSW}/(\sqrt{80}\,\mu)\).

Summing \(B\) over either coordinate leaves \(D\sum_j 1/(dw_j)=r\).
For each occupied entry the conjugates of \(xy=b^w\) are precisely the images \((b')^w\), with repetitions discarded.
Their maximum modulus fixes the positive exponent \(w\) since \(\max_b|b|>1\).
There are at most \(w\) roots of \(T^w-xy\) in the orbit of \(\kappa\), including all possible collisions from torsion quotients.
At each \(\sigma\) at most one index contributes, so \(0\le B_{xy}\le (D/w)(w/D)=1\).
No independence between the images is required.

Since \(SH\ge\ell^2\) by Cauchy–Schwarz and \(W\ge S/\ell\), one has \(H\sqrt{SW}\ge SH/\sqrt{\ell}\ge\ell^{3/2}\), proving (5) with (4).
Choose \(\epsilon u_x=|u_x|\), with either sign admissible at zero.
Writing \(|u_x|=\epsilon(u_x+u_y)-\epsilon u_y\) gives the row inequality, and \(B_{xy}\le1\) bounds the row sum of \(B_{xy}(-\epsilon u_y)_+\) by the full sign mass \(\mu\).
On each contributing event \(w_j^{-1}|u_x+u_y|=|v_{\sigma\kappa}|\).
Bounding this by \(2\mu/S\) before averaging the row indicators gives \(D(2\mu/S)(\ell/d)\), without assuming a uniform conditional distribution of \(\sigma\kappa\).
Division by \(r\) gives \(|u_x|\le2\ell\mu/(SH)+\mu/r\le2\mu/\ell+\mu/r\) as in (6).
With \(t=\mu\sqrt{d/\ell}\), (5) gives \(1/r\le\sqrt{80}\,t/\ell\), so
\[
 \frac1{10}\le d\sum_xu_x^2\le2d\mu\max_x|u_x|
 \le 2t^2(2+\sqrt{80}\,t).
\]
The last polynomial is strictly increasing for \(t>0\) and at \(1/8\) equals \((4+\sqrt5)/64<1/10\) since \(5\sqrt5<12\).
Hence \(t>1/8\), giving the strict inequality (2) also for \(\ell=1\).

### Applications and scope

Clearing denominators relative to one positive log in a finite rational class gives \(h>0\) and all \(w_j>0\) integral.
Complex conjugation permutes \(X\), so the second list is injective even with real roots, coincident moduli or torsion quotients.
The exact products are \(e^{2hw_j}\), making \(e^{2h}>1\) algebraic by any one power.
Reciprocity without neutral roots pairs exterior and interior roots by inversion, so \(d/(2s)\le\ell<64d\mu^2\) for the largest class, giving \(\mu>1/\sqrt{128s}\) in (3).

At fixed \(z\), division determines either coordinate from the other, including diagonal pairs.
For every nontorsion \(z\in XX\) this gives \(N(z)<64d\mu^2\).
Multiplying by \(N(z)\) and summing preserves strictness since \(\alpha^2\) occurs and is nontorsion.
The sum of these multiplicities is at most \(d^2\), giving \(64d^3\mu^2\) as a strict upper bound for the stated square sum.
All torsion products are excluded, including \(1\) of multiplicity \(d\) in the reciprocal case.

For all pairs at fixed \(\kappa\), the group \(\Gamma\) generated by \(X\) and the whole orbit of \(\kappa\) is finitely generated abelian.
Galois automorphisms permute the generators and preserve torsion.
The quotient is torsion-free since \(g^n\) torsion for \(n>0\) forces \(g\) torsion.
It is free of finite rank, so its map into \((\Gamma/\Gamma_{\rm tors})\otimes_{\mathbb Z}\mathbb R\) is injective.
Thus \([\kappa]\ne0\), and \([x]=[y]\) exactly when \(x/y\) is torsion.
The group average of a positive definite form is positive definite and invariant by reindexing, hence all vectors from \(X\) have equal length.
The equation for a partner reduces to
\[
 w\big(w\|[\kappa]\|^2-2\langle[\kappa],[x]\rangle\big)=0.
\]
At most one positive \(w\) is possible.
The stated restriction makes the resulting vector determine \(y\), and symmetry gives the other injection.
In fact the exact equation already gives \(y=\kappa^w/x\) once \(w\) is fixed, even within a torsion class.
This observation concerns distinct ordered pairs and gives no count with arbitrary pair-dependent torsion multipliers.
An empty family satisfies the bound trivially.

I read the closing limitation as compatibility of the estimates with small measures, without an existence or converse assertion.
If \(\mu\to0\), even the largest eligible family has size \(o(d)\), uniformly by (2).
Vanishing relative sizes of the radial classes alone do not establish such a sequence.
No uniform lower bound on class size relative to degree or on the exterior fraction for unrestricted inputs is supplied, so the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) remains open.

### Source coverage

The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) gives the monic root sum including unit-circle zeros, with no division by degree.
Only the positive rational ratio definition is needed from [C917 v52](../../claims/Yin_C_G0917_v52.md#statement).
I checked the [weighted count](../../claims/Yin_C_G0917_v52.md#products), [two-circle count](../../claims/Yin_C_G0345_v587.md#degree) and [reflection construction](../../claims/Yin_C_G0345_v63.md#reflection) as antecedents.
Their conclusions and special hypotheses are absent from the logical inputs of v916.
For freeness I checked [Hungerford IV.6.5–6, p. 221](../literature/Hun74/Yin_U005.md#main-proof-chain) at the retained source-unit scope over the PID \(\mathbb Z\).
I found no unresolved source issue for these uses.
This review uses the existing source inspections and supplies no new audit of the originals, priority determination or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v916 statement](../../claims/Yin_C_G0345_v916.md#statement) | All hypotheses and conclusions (1)–(3), including neutral roots, torsion quotients, overlapping lists, class sizes and multiplicities. |
| [Finding](#finding) | [C345 v916 degree estimate](../../claims/Yin_C_G0345_v916.md#degree) | Entire first argument through (4), unit property, sign masses, orbit averages and the first raw quadratic bound. |
| [Finding](#finding) | [C345 v916 row estimates](../../claims/Yin_C_G0345_v916.md#rows) | Complete matrix and row argument, both marginals, collisions, (5)–(6), second raw bound and strict constant in (2). |
| [Finding](#finding) | [C345 v916 applications](../../claims/Yin_C_G0345_v916.md#applications) | All deductions including (3), ordered multiplicities, nontorsion square sum, all-pairs restriction, averaged form and closing limits. |
| [Finding](#finding) | [C855 v2 statement](../../claims/Yin_C_G0855_v2.md#statement) | Adopted part A for both nontorsion units at their actual degrees. |
| [Finding](#finding) | [C855 v2 raw norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | SC17–SC20 normalization, power collisions, descent and applicability of the squared floor at both invocations. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure of a monic polynomial. |
| [Finding](#finding) | [C917 v52 definition](../../claims/Yin_C_G0917_v52.md#statement) | Equivalence of positive log moduli by positive rational ratio only. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.5–6 for the quotient of the finitely generated abelian group by its torsion subgroup. |
