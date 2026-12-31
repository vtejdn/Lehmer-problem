---
author: Yin
---

# Independent review of simultaneous constraints at positive rational nodes

## Finding

At 2026-12-31T06:06 UTC I independently reviewed the entire working [C1012 v2](../../claims/Yin_C_G1012_v2.md#statement) for Sheng Yin.
The SHA-256 digest of the complete file was `35EE5A060B60776D573A8E46F6B7F72C14D6B1AF5B11A60AC4B3C6CD283B5035`.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment supplied the scope, hash and coordination context.
I formed my initial findings from the mathematical text, the cited valuation argument and the relevant Mil22 statements before consulting the valuation decision, its review or the literature audit findings.
I used no development dialogue, author defense or prior verdict on the candidate.

I find the argument complete for the stated intermediate results, including the primewise assertion under (3) alone.
The proof assumes the node equations for the global deductions.
It leaves open the number of directions possible under (1) and gives no estimate tending to zero for the measure of the full equation.
This review makes no Task determination.

### Voltages and the comparison of grounded trees

After common scaling, each distinct pair of signed nodes contributes its integral common path length to the leaf formula.
The opposite node of the same index subtracts $v_p(2r_i)w_i$ from $Nw_i$.
Equation (3) makes the sum over other indices a fixed multiple of $w_i$ independent of $N$, so one depth makes all terminal multipliers positive.
In the determinant sum for a disc, the charges below any further edge sum to its slope, annihilating the contribution of that edge.
Applying the identity at a child and subtracting its own slope gives collinearity with the parent voltage whenever that voltage is nonzero.

Subdivision preserves the slope balance with conductances equal to reciprocal lengths.
A component with nonzero voltage lies on one oriented ray since every sign change crosses a zero.
Without a leaf, a positive maximum along that ray would propagate to a grounded boundary vertex on the path to the root.
Thus each such component contains a leaf pointing along its ray.
At $3$ the valuations $(1,1,2)$ and determinants $(2,-2,1)$ cancel in every row.
The child containing $4,13$ adds $(1,1)$ to $(-1,-1)$, allowing independent slopes at the next split.
The first global product is $49/100$.

The Dirichlet energy on grounded potentials is positive definite because the tree is connected to the fixed root.
The maximizing potential solves (5), and summation against that potential gives the value in (4) without a factor of two.
A unit source gives the common path length with just the root grounded.
Adding grounds restricts the feasible potentials, so the maximum cannot increase for any source.
For $x$ the potential $\ell(V)$ already vanishes at every added ground, giving equality with the same solution.
For a positive unit source the minimum principle first gives nonnegativity and then applies to the old solution minus the new solution.
Uniqueness gives zero on every separated component, so a surviving entry joins leaves on the same oriented ray.

For $m=\min(d_+,d_-)$ the congruence $2r_i\equiv0\bmod p^m$ follows by adding the sum and difference.
Negation fixes every ancestor through depth $m$, so all those slopes cancel, also at $p=2$.
Grounding just the root and this vertex leaves the shared length $d_+-m$ in the subtree.
Further grounding gives (6), including $m=0$ and $d_+=m$.

For opposite projections the two equal-sign choices and their reversals contribute $8|c_ic_j|d_-$ to the change on the left of (7).
The opposite-sign choices contribute $-8|c_ic_j|d_+$.
Same-index terms and pairs with a zero projection cancel.
On the right the negative contributions require antiparallel vectors, and (6) bounds their total magnitude by $8|c_ic_j|[-\nu_{ij}]_+$ per pair.
Moving that bound to the left gives $[\nu_{ij}]_+$ on parallel pairs.
The reduced fraction gives the prime sums $\log(A_{ij}/B_{ij})$ and $\log A_{ij}$ with weights $\log p$ and finite support, proving (2).

### Lines and opposite pairs

A functional with kernel the sole possible contributing line makes the right side vanish.
If no line contributes, any represented line serves as the kernel.
A determinant row from the kernel line forces both signs among the remaining projections because all logarithmic weights are positive.
If every opposite-sign pair there were parallel, all those vectors would occupy one line.
With just two lines, each row forces both orientations on the other line.
The proposed perturbation therefore gives a strictly positive linear term against a fixed quadratic term for all sufficiently small positive $\varepsilon$.

For common product $C$, the differences and sums of the transformed nodes factor as $(x_i-x_j)(1+C/(x_ix_j))$ and $(x_i+x_j)(1-C/(x_ix_j))$.
The chosen representatives exceed $\sqrt C$, so the transformed nodes are positive and distinct and the quotient of the two ratios is exactly their new ratio.
The reduced system retains the distinct spanning lines, contradicting the preceding result.
When pair $j$ is exceptional, dividing the rows of a common-product pair $i$ gives the factor $|H_i(x_l)/H_i(y_l)|^{\det(u_i,u_l)}$ for each $l\ne i$ because the exponents reverse.
The other common-product pairs cancel by invariance of $T$.
The exceptional determinant is nonzero and the two exceptional $T$ values differ.
Equality of absolute values therefore forces opposite signed values and the same squared sum for each common-product pair.
Positivity fixes the sum, so two such pairs would repeat the roots of the same quadratic.

In the separated construction $2+1/M<3$ gives the required separation and $q\ge1/7$ across pairs.
Within a pair the common divisor divides two, so the numerator exceeds $7^{k-1}$ after reduction.
Exactly two cross terms survive for each nonzero pair of projections, and the quadratic bound counts each square $k-1$ times.
This proves (2) even with zero projections.
In the row at $x_1$, each grouped ratio $q(x_1,x_j)/q(x_1,y_j)$ for $j>1$ is strictly below one and its exponent $j-1$ is positive, so (1) fails.

### Equation, lifting and valuations

The orders at the marked points detect every nontrivial monomial by spanning.
Clearing a minimal polynomial gives a relation primitive over $\mathbb Q[U]$.
Reduction modulo each irreducible factor of a cleared denominator leaves that relation nonzero in a polynomial ring over a field, so the factor cancels from the multiplier, including repeated occurrences.
This proves generation of the prime kernel.
Localization preserves the generator up to a Laurent unit, and additive widths force that unit to be a scalar times a monomial.
The unimodular substitution preserves the coefficient list, so integer primitivity leaves only a sign.
Collinear support would contradict transcendence of the monomial in a primitive direction of that line.

For any finite target, excluding poles and the finite fiber over $\xi$ leaves a rational $t_0$.
In the new parameter the coefficient of degree $m$ in $P-\xi Q$ is the leading coefficient of $Q$ times $\phi(t_0)-\xi$, hence nonzero.
The product in the proof is a symmetric polynomial in formal roots over $\mathbb Q[V]$.
Substitution of the signed monic coefficients introduces only powers of $L(U)$ in denominators.
Thus the cleared product specializes correctly with multiple roots and even if the second polynomial drops degree.
The generic substitution has the root $s$ itself, placing the cleared product in the kernel.
At the target a zero factor supplies a common root over a finite extension.
The coprime identity for each pair ensures that its denominator is nonzero at that root.
This covers $s=0$, a zero target coordinate and each monomial chart without a degree-one parametrization assumption.

I checked the extension argument in C944 v15 over $\mathbb Q_p$.
In the proposed reduction $Z^r Q$, inversion modulo $Z^r$ fixes the correction of degree below $r$ and the remaining quotient has degree at most $d-r$.
The complete lift would factor the irreducible polynomial even if the reduced degree dropped.
The resulting unit endpoint and the characteristic polynomial norm identities give the ultrametric inequality.
Applying the unit bound to $x^s/N(x)$ and its inverse forces uniqueness, hence compatibility in the tower and the normalization $v(p)=1$.

At infinity both values are one, and marked parameters are excluded for torus points by their nonzero order vectors.
Negative parameter valuation gives cancellation of all charges after scaling.
For a nearest signed node, maximality gives equality in the tied case of the minimum formula.
Choosing $N>D$ gives exactly the interpolated voltage at depth $D$, including fractional depths, so every nonzero valuation vector lies on a represented line.
A rational vector in the open vertex cone outside the finitely many forbidden and tie lines scales to an integral vector with the same properties.
The resulting specialization retains every coefficient and has nonzero constant term after shifting.
A prime dividing the leading coefficient leaves some other coefficient a unit.
The elementary symmetric identities then force a nonzero root of negative valuation, contradicting (10) on the chosen line.

### Edges and source scope

The exponent matrix has determinant $-1$ and the second exponent in the new basis is the pairing with the inward normal.
Removing the lowest power on the minimizing edge leaves positive degree and nonzero constant term.
Lifting any root at $V=0$ forces a marked parameter, with orders $(0,m)$ in the new chart and $\sigma w_i=m\mathbf n$ for $m>0$.
The vanishing exponent removes the singular factor, leaving a rational value whose absolute value is the positive $m$-th root of the product in (1) since $\sigma\det(\mathbf n,w_j)=D_{ij}/m$.
Thus every root is a sign, and the vertex coefficient fixes the leading sign with all multiplicities retained.
Conversely each signed node gives a nonzero root on its minimizing face, excluding a single monomial and proving the reverse inclusion of rays.

I checked the cited local source passages and accept the following inputs at statement and applicability scope.
In the Springer printing of Hun74 the polynomial example on page 139 and III.3.9 and III.3.11 give Euclidean division and the coprime identities.
Lemma III.6.11 on pages 162–163 identifies the primitive product argument over the unique factorization domain $\mathbb Q[U]$.
In Mil22, Kea Books 2022, Proposition 4.35(b) applies over $\mathbb Q(U,V)$ with first polynomial monic, Theorem 5.36 allows the indicated coefficient ring, and Proposition 2.7 supplies finite splitting fields.
I checked the specialization independently of the resultant notation.

Den09 arXiv v1 supplies the natural logarithm and Haar probability convention.
The root sum in its audit follows from Hay59, TIFR electronic text, Part I, §1.2, pages 3–4, formula (1.2).
The edge polynomial after monomial removal is nonzero at the center, with unit leading modulus and all zeros on the circle.
Each boundary zero gives an integrable logarithmic singularity and zero Jensen correction.
A nonzero exponent in the edge monomial preserves circle probability under the corresponding power map and rotation.
Applying this also to the absolute logarithm justifies integration in either order, and vertex monomials have modulus one.
I found no missing source input at these interfaces and did not undertake a full audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1012_v2.md#origin) | I distinguished the assumed node equations from the motivating parametrization and width question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1012_v2.md#statement) | I checked all hypotheses, local and global quantifiers, pair restrictions and conclusions for the primitive equation. |
| [Finding](#finding) | [Tree](../../claims/Yin_C_G1012_v2.md#tree) | I checked the terminal signs, determinant sums, subdivision and existence of a leaf on each nonzero component. |
| [Finding](#finding) | [Return](../../claims/Yin_C_G1012_v2.md#return) | I verified the valuations, cancellation, independent descendants and failure of the global row. |
| [Finding](#finding) | [Grounded comparison](../../claims/Yin_C_G1012_v2.md#energy) | I checked (4) through (6), the two comparison arguments and the common ground at every prime. |
| [Finding](#finding) | [Prime sums](../../claims/Yin_C_G1012_v2.md#sum) | I checked the factor eight, the positive part in (8) and the finite prime sums leading to (2). |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G1012_v2.md#lines) | I checked the kernel choice for three or more lines and the small perturbation for two. |
| [Finding](#finding) | [Common products](../../claims/Yin_C_G1012_v2.md#pairs) | I checked the transformed ratios, the exceptional row quotient and the repeated quadratic contradiction. |
| [Finding](#finding) | [Separated pairs](../../claims/Yin_C_G1012_v2.md#separated) | I checked distinctness, the uniform projection estimate and the failed first row for every allowed size. |
| [Finding](#finding) | [Equation](../../claims/Yin_C_G1012_v2.md#equation) | I checked the prime kernel, integral normalization under chart changes and dimension of the support. |
| [Finding](#finding) | [Projective lifting](../../claims/Yin_C_G1012_v2.md#lift) | I checked specialization with multiplicities, nonvanishing denominators and coverage of all finite target points. |
| [Finding](#finding) | [Torus valuations](../../claims/Yin_C_G1012_v2.md#values) | I checked extension compatibility, the nearest node formula and the interpolated path giving (10). |
| [Finding](#finding) | [Vertex coefficients](../../claims/Yin_C_G1012_v2.md#vertices) | I checked the separating exponent choice and the forced negative valuation for a nonunit leading coefficient. |
| [Finding](#finding) | [Faces](../../claims/Yin_C_G1012_v2.md#faces) | I checked both normal inclusions, root signs and multiplicities, normalization and integrability. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1012_v2.md#limits) | I checked the restrictions on the pair argument and the absence of a full measure conclusion. |
| [Finding](#finding) | [C944 v15 valuation](../../claims/Yin_C_G0944_v15.md#valuation) | I checked the existence, norm formula and uniqueness of the valuation for finite extensions of the rational p-adic field. |
| [Finding](#finding) | [C944 v15 decision](../../claims/Yin_C_G0944_v15.md#decision-gauss-derivatives) | I verified the selection of the finite extension argument after my initial inspection. |
| [Finding](#finding) | [R2389 v1](Yin_R_G2389_v1.md#finding) | I checked the earlier coverage of the unit endpoint and norm argument only after my own check. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the attribution to III.6.11 and its scope for a polynomial coefficient ring. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the field polynomial example and III.3.9 and III.3.11 for division and the coprime identities. |
| [Finding](#finding) | [Mil22 Proposition 4.35(b)](../../literature/pdf/Mil22.pdf#page=82) | I checked the monic product formula on printed page 72 in the 2022 edition. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the ring hypothesis on page 99 and Theorem 5.36 on page 100 for polynomial coefficients in the target variable. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked Proposition 2.7 on page 31 for the splitting fields used in lifting and the vertex and edge arguments. |
| [Finding](#finding) | [Den09 U001 definition](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithm convention of arXiv v1, section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit deduction including the leading coefficient and removal of monomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary zero argument for the edge factors. |
