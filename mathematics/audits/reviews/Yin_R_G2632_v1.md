---
author: Yin
---

# Independent review of the minimum measure with all prescribed record projections

<a id="finding"></a>
## Relative action, successive removal and attainment

At 2026-12-29T10:00 UTC an isolated agent for Yin reviewed the complete [statement and proof of C971 v2](../../claims/Yin_C_G0971_v2.md#statement) before assessment, at SHA-256 `162D63DA35FB6F950F44CA33F78FC23471251758ABEF04437E0467187DBE8D17`.
The reviewer had no role in proof development and received the fixed mathematics without development discussion, author defenses or prior verdicts.
The reviewer formed and reported initial findings from the argument and its mathematical inputs before consulting dependency decisions and earlier reviews.

The proof establishes the direct sum, both inequalities in (1), the uniform asymptotic (2) and attainment in both stated families.
For each fixed \(M\ge\log 2\), the lower threshold for \(D\) is independent of \(k\ge1\), the spacing of the strictly increasing record degrees above \(D\), the nonzero rational projections and the radical degrees.
The second family requires a specified strict record at \(D\).
In both families the earlier projection must be nonzero.

### The relative group

The strict decreases give \(0<\mu_i<u_D\le\log 2\).
An [earlier example](../../claims/Yin_C_G0901_v152.md#statement) below the plastic number puts every sufficiently late strict minimum below Smyth's threshold.
Factorization and the endpoint coefficients give irreducible unit polynomials, to which Smyth's reciprocity conclusion applies.
A torsion class of size greater than one would attain the record measure in a smaller degree.
Thus each compressed degree is the original \(d_i\), and the labels are inverse pairs.
Every defining input of \(E_{i-1}\) has measure at most \(M\) and smaller compressed degree, whereas matching would give equal compressed degrees by equality of the stabilizers of proportional nonzero classes.
The relative alternating theorem therefore applies over this entire normal field, including the possibly infinite base \(F\).

On the roots of \(a_i\), the image of the subgroup fixing \(E_{i-1}\) is normal in the full action.
The fourth power of a lift of a supported three-cycle fixes every stationary pair pointwise and has order three on the moving pairs.
Its signs are trivial in the oriented model and have even parity in the signed model.
In the latter model the commutator with a full-group flip on one moved and one spare position flips precisely the moved position and its image.
Normality places this commutator in the relative image, so varying the cycle gives all the double flips needed to remove the signs.
The resulting \(J_i\) has zero fixed space on \(V_i\), by the double flips or by transitivity on each block of sum-zero coordinates.
All earlier rational classes are fixed, so the last component of any relation vanishes and descending induction gives uniqueness.

### Compression and the extension to nonunits

The product \(\gamma\) of the conjugates in the class of \(x\) has degree \(\deg(x)/f\) and height \(fh(x)\), where \(f\) is the class size.
Its conjugates have distinct classes.
Clearing denominators in the finitely many earlier contributions and taking the normal closure inside \(E_{k-1}\) gives the finite \(L_0\).
Fixing \(L\) then fixes the class of \(x\) and permutes the factors of \(\gamma\), placing the actual product in \(L\).
Restriction of automorphisms fixing \(E_{k-1}\) supplies \(J_k\) over \(L_0\), and \(\operatorname{Gal}(L/L_0)\) fixes the scaled earlier sum.

I checked the extension of C971 v1 separately because that statement assumes a unit.
The first difference removes the earlier sum, so its class is a rational combination of unit classes.
Some positive power is a unit up to torsion, and hence every finite valuation of the difference vanishes.
The second difference is again a unit.
The adjustments of the point stabilizers and the killing of torsion by a perfect group use only the class decomposition and the relative action.
Thus the isolated coefficients in the signed case and the transported ordered differences in the oriented case retain their actual unit representatives in the indicated fields.
The primitivity, norm and plane-curve arguments bounding their denominators are unchanged.
Writing \(H=(29920\log(8d^{3/2}))^{36}\) at \(d=d_k\), the orbit size \(n\ge b\) gives \(n/Q\ge d/(72\mu_k^2H)\) for \(Q=2s\) in the oriented case and \(n/Q\ge d/(128\mu_k^2H)\) for \(Q=4\) in the signed case.

Equivariance of the unit monomial \(Z\) gives \(w=\gamma^Q/Z\in\mathbb Q(\gamma)\).
Perfection makes \(J_k\) fix \(w\) itself, while the \(n\) distinct last projections give at least \(n\) images of \(\gamma\) over \(\mathbb Q(w)\).
For each embedding \(\sigma\), the mean of \(\log|\sigma j\gamma|\) over \(j\in J_k\) equals \(\log|\sigma w|/Q\) because the mean of the last projection vanishes.
Taking positive parts by convexity and averaging over all embeddings gives the required archimedean inequality.
At each finite place \(v\) of \(L\), one has \(\log^+|w|_v=Q\log^+|\gamma|_v\) since \(Z\) is a unit.
The common local weights give \(h(w)\le Qh(\gamma)\), so multiplying by the degrees gives (3).

Each surviving component is multiplied by \(Qf>0\), and fresh compression preserves total measure at every step.
For \(k=1\) the first removal already gives the terminal class.
In general the terminal nonzero class lies in \(V_0\), so its class product belongs to \(F\) by the same permutation argument.
Up to ceiling \(M\), stability forces its compressed degree to be at most \(D\), hence its positive measure is at least \(u_D\).
Above that ceiling the same bound follows from \(M\ge\log 2\).
This yields the product lower bound without a bound on any intermediate measure.

### The upper bound and the minimum

Below \(\log 2\) an irreducible factor of positive measure in a minimizing polynomial realizes \(u_D\), and at equality \(2\) suffices.
In the restricted family the prescribed record realizes \(u_D\).
Each such \(a_0\) lies in \(F\), and the product with the \(k\) records has all projections nonzero.
Every factor has height at most \(u_D/d_0\) since \(d_0\le D<d_i\).
The degree bound \(d_0\prod_i d_i\) gives the claimed upper estimate.
Relative to \(\sum_i\log d_i\), the lower and upper logarithmic errors are bounded respectively by \(\sup_{d>D}\log(C(d)M^2)/\log d\) and \(1/\log D\) for large \(D\).
Both tend to zero independently of the length.

For each fixed family, increase the ceiling to \(\Lambda\) covering \(M\) and the upper estimate, then choose \(D'\ge d_k\) large enough for stability at this new ceiling.
The enlarged base contains every defining splitting field of \(E_k\).
Every class product belongs to \(E_k\), retains all nonzero projections in the same family and has degree equal to its compressed degree.
Below or at \(\Lambda\) these degrees are therefore at most \(D'\).
The coefficient bound \(e^\Lambda\binom ji\) at degree \(j\le D'\) gives only finitely many primitive minimal polynomials.
The upper witness ensures this finite set of measures is nonempty, and its least value is attained.
No uniform bound on \(D'\) is used in (2).

### Source coverage and limits

The cited sources and project inputs support their stated uses.
I checked the selected decisions and applicable review bindings for the direct inputs, including [the relative theorem](Yin_R_G0562_v1147.md#finding) and [the unit removal proof](Yin_R_G2629_v1.md#finding).
The body of C971 v1 before its assessment reproduces the digest in that review.
I used the recorded inspection of Smyth's survey, arXiv version 2, pp. 322–327, for the normalization, including the finite places.
For the record threshold and the denominator bound I checked the relevant hypotheses against the recorded [Smyth theorem on p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [Amoroso and Viada theorem on p. 357](../literature/AV12/Yin_U001.md#av12-u001), including the [degree convention on p. 360](../literature/AV12/Yin_U001.md#degree-of-definition).
The two earlier estimates cited for comparison describe different choices of support and powers.
I used prior coverage for the underlying project results at their checked scopes, without a fresh audit of every transitive proof or the original papers.
This review covers the intermediate claim only and gives no reduction of an individual shrinking record to a mixed product.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C971 v2 statement](../../claims/Yin_C_G0971_v2.md#statement) | Both families, all nonzero projections, fixed ceiling, degree threshold, (1), (2), uniformity and attainment. |
| [Finding](#finding) | [Relative action](../../claims/Yin_C_G0971_v2.md#relative) | All earlier fields, supported lifts in both models and the direct sum. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0971_v2.md#iteration) | Finite descent, nonunit extension, constants in (3), repeated compression and the terminal lower bound. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0971_v2.md#upper) | Witnesses, relative logarithmic errors, enlarged ceiling, finite compressed set and both minima. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, local weights, invariance under field extension and coefficient bounds. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Through-degree minimum, strictness in (9), factorization and bounded coefficients. |
| [Finding](#finding) | [Late records](../../claims/Yin_C_G0901_v163.md#rows) | Reciprocal units and separation of conjugate classes at sufficiently late strict decreases. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Degree, height, torsion separation and measure preservation for nonunits as well as units. |
| [Finding](#finding) | [Block models](../../claims/Yin_C_G0901_v84.md#modules) | Signed basis, even flips, oriented halves, common signs and blockwise zero sums. |
| [Finding](#finding) | [Alternating action](../../claims/Yin_C_G0901_v87.md#statement) | Independent alternating factors over the full unmatched base at a fixed ceiling. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0901_v87.md#small) | Matching implies equality of compressed degrees, excluding each earlier defining input. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0901_v87.md#filtration) | Normal bases and exclusion of larger compressed degrees at the original and the increased ceilings. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0901_v159.md#orbits) | Relative normal image, fourth powers, commutators and correction of signs. |
| [Finding](#finding) | [Unit estimate](../../claims/Yin_C_G0971_v1.md#statement) | Relative group, nonzero last component, \(Q\), orbit size and numerical estimate (2) under its unit hypothesis. |
| [Finding](#finding) | [Two differences](../../claims/Yin_C_G0971_v1.md#stabilizers) | Both stabilizer arguments, torsion removal and unit representatives after the first difference. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0971_v1.md#oriented) | Transport, primitivity, norm and independent coordinates for the curve bound. |
| [Finding](#finding) | [Projected representative](../../claims/Yin_C_G0971_v1.md#removal) | Equivariant unit monomial, relative degree, orbit constants and adaptation of the height average. |
| [Finding](#finding) | [Largest degree](../../claims/Yin_C_G0901_v103.md#statement) | Comparison only with the arbitrary finite support bound and its coordinate exception. |
| [Finding](#finding) | [Products of Mahler values](../../claims/Yin_C_G0901_v159.md#statement) | Comparison only with the degree product for the specified values and positive integral powers. |
