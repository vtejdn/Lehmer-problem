---
author: Yin
---

# Independent review of short relations in an irreducible support

## Finding

At 2026-12-28T06:05 UTC I independently reviewed the full argument of [C954 v3](../../claims/Yin_C_G0954_v3.md#statement) for Sheng Yin.
The undecided text had SHA-256 `2CF56884EFFCB3CB3090BC147ECBE5E48B70C48833B4276E00EF4F32DDA788FB`.
I was a separate Codex reviewer with no role in developing the argument.
I formed and reported my first findings from the text and the necessary mathematical passages before consulting any assessments, prior reviews or source inspections.

The proof establishes (2) and (3), the stated asymptotic consequence and the local conclusions at their respective thresholds.
It applies to the actual support of the given integral Laurent polynomial irreducible over \(\mathbb Q\).
In rank one it identifies the entire space of balanced relations and leaves the problem of small positive measure open.

### Transfer and irreducibility

The two rows of ones and of exponents have rank two, so \(\dim L\le k-2\).
Intersecting the rational subspace \(L\) with the integral sum-zero lattice gives a saturated subgroup of rank \(\dim L\).
Thus the free quotient has rank \(r\), and its generators together with zero have full affine span.
Evaluation descends to it and distinguishes all \(k\) points.
Any sum of at most \(N\) differences killed by evaluation lifts to a balanced relation of \(\ell^1\)-norm at most \(2N\), so its image is zero.
This is the kernel condition of C901 v61 with its regularization parameter equal to \(b\) here.
The specialization is \(X^{-a_k}P\), so the direction of transfer gives \(m(F)\le m(P)+\delta\).

The product of the two highest parts for \(\varphi\) is nonzero in the Laurent domain and equals the unique highest term of \(F\).
Since that term is a unit over \(\mathbb Q\), both parts are scalar monomials, and the same argument applies at the minimum.
Width zero therefore forces a unit, while both extremes of any nonunit factor survive at distinct powers under specialization.
Two such factors would contradict irreducibility of \(P\).
This verifies the hypothesis of (16) for integral \(F\) whenever \(r\ge2\).

### Width and rank

For \(r\ge2\) the right side of (2) is at most \(1/160\).
In the remaining range \(0<s<1/160\), the strict bound \(m(F)<\log\theta\) needed for central symmetry holds since \(e^{1/160}<160/159<5/4<\theta\).
At positive face width, (16) gives \((1-96s)W_u(Q)\le32sW_u(K)\).
The inequality also holds at zero face width and passes by scaling and continuity from integer to real functionals.
After centering, \(2\eta K\) has support function \(\eta W_u(K)\), which dominates \(u(q-v)\) for every \(q,v\in Q\).
Thus every boundary point lies in a translate of \(2\eta K\) centered at a vertex of \(K\).

Each fiber of the projection meeting \(K\) has a boundary endpoint, including a singleton fiber.
The image has positive \((r-1)\)-volume, so subadditivity over at most \(k\) translates gives \(1\le k(2\eta)^{r-1}\).
Equivalently \(1-96s\le64s k^{1/(r-1)}\), yielding (2).
Since \(0<2\eta<1\), taking logarithms gives (3), also valid directly at rank one.
Dividing by \(\log k\) gives the claimed little-oh bound as \(k\to\infty\), \(m(P)\to0\) and \(\delta\to0\) together, with the cutoff recomputed for each polynomial.
The earlier bound \(r\le\log_2 k\) used for comparison holds under the stated plastic-number threshold in C901 v78.

### Local conclusions

Assume \(r\ge2\) and \(s<1/160\).
A fiber direction in \(\ker\varphi\) preserves the level and produces a boundary point even at an extreme level.
The vertices of a containing proper face bracket this level within total width \(\eta d\), so a midpoint in a consecutive gap forces that gap to have length at most \(\eta d\).
Centering shifts all levels equally.
In the quotient by that fiber direction the homothetic copy with center at the prescribed level and ratio \(0<\lambda\le1\) stays in the image by convexity.
Its volume fraction is \(\lambda^{r-1}\), and every translate meeting it has vertex level within \((\lambda+\eta)d\) of the prescribed level.
Dividing by the volume fraction \((2\eta)^{r-1}\) of one translate proves the count even if some projections overlap.

A hyperplane strictly separating a chosen vertex from every other vertex cuts a section of dimension \(r-1\) by intersecting \(r\) independent segments from that vertex.
Only incident edges can carry section vertices, since a higher-dimensional minimal face supplies a segment parallel to the hyperplane.
Consequently the incident directions span, and each incident edge is proper even in dimension two.
Starting at a bracketing vertex gives \(r+1\) affinely independent points within \(2\eta d\), with radius \(\eta d\) at either extreme.
Their values determine the affine function associated with each annihilator of \(L\), hence all its coordinates.
If \(\eta d\le N\), any three of these independent points within \(\eta d\) of the minimum give the displayed nonzero relation of \(\ell^1\)-norm \(2(c-a)\le2N\), contradicting affine independence in the quotient.

Independently of the measure, \(d\le N\) forces \(r=1\).
The short relations involving both extremes and one intermediate point have distinct nonzero intermediate pivots, giving all \(k-2\) dimensions, including the empty family for \(k=2\).

### Source evidence and limits

I checked the selected decisions and reused the independent findings for [finite transfer](Yin_R_G0562_v1118.md#finding), [the quotient and symmetry](Yin_R_G0562_v1136.md#finding) and [proper face width](Yin_R_G2437_v1.md#finding) at the indicated fixed inputs.
The recorded BGMP24 Proposition 4.10 applies to the normalized specialized polynomial with the one-dimensional identity map, infinite kernel length and \(\alpha=1/2\).
Its cost \(24k^2 b^{1/(4(k-1))}=\delta/2\) and the series tail at most \((1+k^2/b)/(2(N+1))\le\delta/2\) suffice without the questioned later optimization.
For symmetry, the power specializations of each fixed support have divergent shortest relation, and eventually separate its union with the reflected support.
The recorded Lawton limit allows torus zeros, and Smyth applies after removing monomials and reducing to monic irreducible factors, allowing the sign for \(X-1\).
I found no unresolved source issue in the applications checked.
I did not re-audit the original literature proofs, the internal analytic estimates behind (16), development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0954_v3.md#origin) | Earlier comparison, asymptotic interpretation and rank restriction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0954_v3.md#statement) | Integral irreducibles, actual support, all cutoffs, (1)–(3) and varying parameters. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0954_v3.md#lift) | Free quotient, exact separation, measure transfer and both extreme terms of each factor. |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0954_v3.md#cover) | All proper faces, real directions, projection, volume and constants. |
| [Finding](#finding) | [Local conclusions](../../claims/Yin_C_G0954_v3.md#local) | Every level and scale, endpoints, affine determination and strict lower bound on \(\eta d\). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0954_v3.md#limits) | Rank one, small diameter and irreducibility restriction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the work only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and one-variable scope only. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_G0901_v78.md#statement) | Same relation cutoff and \(2^r\le k\) below the plastic-number threshold. |
| [Finding](#finding) | [Vertex count](../../claims/Yin_C_G0901_v78.md#zonotope) | Independent segment directions and the earlier vertex bound for comparison. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0901_v78.md#lift) | Saturation, generators, evaluation and sums of differences. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_G0901_v78.md#faces) | Central symmetry for the full integral lift below \(\log\theta\). |
| [Finding](#finding) | [Transfer parameters](../../claims/Yin_C_G0901_v61.md#statement) | Cutoff (2) and kernel condition (3) including zero differences. |
| [Finding](#finding) | [Finite transfer](../../claims/Yin_C_G0901_v61.md#transfer) | General Laurent input, coefficient normalization and one-sided error. |
| [Finding](#finding) | [Projected edge](../../claims/Yin_C_G0954_v1.md#width) | Irreducibility hypothesis and projected width in (14) used in (16). |
| [Finding](#finding) | [Proper face](../../claims/Yin_C_G0954_v1.md#face) | Integral polynomial of dimension at least two, image lattice and exact ratio in (16). |
| [Finding](#finding) | [Regularization](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Recorded Proposition 4.10 at the one-variable identity map. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Recorded Theorem 14 for fixed Laurent polynomials including torus zeros. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic irreducible factors and signed reciprocity. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula after clearing monomials, including boundary zeros. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Recorded primitive product lemma for passage to a fraction field in the projected estimate. |
