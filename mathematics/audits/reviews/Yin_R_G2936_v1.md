---
author: Yin
---

# Independent review of the signed relation in C939 v3

## Finding

I found no gap in the implication from (1) and (2) to (3) for every \(k\ge 1\), \(1\le m\le 4k\), rational \(m\)-by-\(k\) matrix \(R\) and number field \(K\subset\mathbb C\).
The conclusion gives a nonzero ternary vector \(x\) with every coordinate of \(Rx\) at distance strictly less than \(1/16\) from an integer.
The estimates use \(\eta=10^{-11}\) and are independent of the field degree.

At 2026-12-30T18:16 UTC I completed this review as an isolated Codex delegate for Sheng Yin (Yin), with no role in developing the proof.
I checked the entire working [C939 v3](../../claims/Yin_C_G0939_v3.md#statement) with SHA-256 `DB0874CFABABCD8F5751BDD2BDC9E0806391A1E60EAFACCFF4C27647476D213A`.
The delegation supplied the fixed object, scope and round context.
I formed my initial finding from the proof and relevant mathematical passages before checking the source records and cited editions in detail.
I consulted no earlier review verdict, Claim assessment, development dialogue or author defense for the candidate.

### Graph estimates and height

In (4) a choice of rows from the identity block leaves the complementary columns of \(A\) for the chosen lower rows.
Each minor thus occurs once up to sign, and the empty minor contributes one.
Unitary basis changes preserve the Gram determinant, so restriction and orthogonal projection discard terms in adapted coordinates.
For (5), factoring \(I+X\) leaves a determinant with positive semidefinite increment \(Y^{1/2}(I+X)^{-1}Y^{1/2}\preceq Y\).
Applying this to \(X=2A^*A\), \(Y=2B^*B\) and using \(\log(1+t^2u)\le t^2\log(1+u)\) gives both bounds.

For (6) the \(2^r\) subsets of independent columns give distinct indexed minors that stay nonzero at every embedding.
The arithmetic-geometric mean applied to their squared moduli contributes \(r\log 2\) to the lower bound for \(2q\), plus an average of logarithms whose embedding mean is nonnegative by the integer norms.
One nonzero maximal minor scales by \(t^r\), giving (7) with \(t\) outside the embeddings.
The empty minor covers rank zero.

In (8) the finite logarithm for a nonzero scalar at \(\mathfrak p\mid p\) equals \(-f\operatorname{ord}_{\mathfrak p}(a)\log p\), where \(f\) is the residue degree.
Indeed the local degree \(ef\) multiplies the usual logarithm \(-\operatorname{ord}_{\mathfrak p}(a)\log p/e\).
Counting conjugate embeddings separately and dividing both sums by \(n=[K:\mathbb Q]\) gives the product formula with no extra multiplicity.
It removes the basis determinant and gives nonnegativity by comparison with any nonzero coordinate.

For (9) the common intersection volume occurs twice on each side after factoring the intersection from both lists.
At infinity the remaining inequality follows by projecting the second list off the first in the orthogonal complement.
At a finite prime integral invertible row operations preserve the exterior maximum norm in both directions.
At each step a largest coordinate of a remaining intersection vector can be scaled to one, allowing integral elimination in the remaining coordinates.
In the quotient, Laplace expansion bounds every combined minor by the product of the two maximum norms by ultrametricity.
These arguments also apply to empty lists.

With one exterior coordinate normalized to one, every local summand is nonnegative.
A bound \(h\le H\) bounds each conjugate modulus and each coordinate's denominator ideal norm by \(e^{nH}\).
Multiplication by that ideal norm clears the denominator, leaving algebraic integers of bounded degree with all conjugates bounded and hence finitely many possible minimal polynomials.
This proves finiteness for the individual field and dimensions, which is all that existence requires.

### Choice and the two averages

Passing to a finite Galois closure repeats every original embedding equally often and preserves both laws in (2).
For fixed \(U\), the intersection dimension is supermodular by inclusion of the sum of the two intersections in the intersection with the sum.
Thus \(d\) is submodular, and each invertible shear preserves sums and intersections for (9).
A sublevel of (10) containing \(\Gamma_F\) bounds \(h(S_{-F}W)\) by the sublevel bound times the group order.
It is finite by invertibility, so the real objective attains its minimum.
Submodularity closes the minimizers under sums and intersections, making a maximal dimension minimizer the unique greatest one.
Galois action permutes the graph terms, the embeddings and the finite primes with their norms.
It fixes this minimizer, whose unique reduced row echelon basis therefore has rational entries.

For fixed \(\tau\), \(A_\tau=F-F^\tau\) is integral by (1) and rationality of \(R\).
The translated competitor has graph height \(h_\tau=\mathbb E_\sigma q(F^\sigma-F^{\sigma\tau})\) because its integral graph wedge has a unit coordinate.
The graph intersection is parametrized by \(\ker A_\tau\), so the distance is \(2\operatorname{rank}A_\tau\le 4h_\tau/\log 2\) by (6).
Only after averaging over \(\tau\) does the bijection \((\sigma,\tau)\mapsto(\sigma,\sigma\tau)\) give \(\mathbb E_\tau h_\tau=D_F\).
For rational \(W\) all summands of its objective equal the identity summand by Galois invariance.
This yields (11) since \(1+4/\log 2<7\).

### Residues and real volume

Write \(s=\dim(W\cap\Gamma_F)\) over the enlarged field.
The distance is \((k-s)+(\dim W-s)\), and injection of the intersection into the first coordinates gives \(b\ge s\) and \(v=\dim W-b\le\dim W-s\).
These dimensions persist under scalar extension, giving (12) for the rational projection and kernel realized over \(\mathbb R\).

The lattice \(S_{-R}L\) is the full integer intersection in a rational space, hence spans it and is saturated.
Dependence of a lattice basis modulo a rational prime would give an ambient integral point after division with nonintegral basis coefficients, contradicting saturation and the basis property.
Thus some maximal minor is a unit above each rational prime, including at ramified places.
Composing with \(S_{R-F}\) preserves the finite norms because both this shear and its inverse are integral.

Lifting a basis of \(D\) and adjoining a vertical basis of \(V\) gives a nonzero exterior component of bidegree \((b,v)\).
A shear preserves it because no component has more than \(b\) first coordinates.
It has integer coordinates after applying \(S_{-R}\), so \(a\ge0\).
For orthonormal bases of \(D,V\) this component has unit norm in the model graph basis, fixing the multiplier of the rational lattice wedge at modulus \(e^a\).
At each embedding one can subtract the complex vertical components using the last \(v\) columns.
The real projection \(\Pi\) extends to the Hermitian orthogonal projection onto the complexification of \(V^\perp\).
Thus the remaining graph contributes exactly \(q(B-\Pi F^\sigma|_D)\), with the same real \(B\) throughout, including when \(v=0\).

The mean of this nonnegative term is at most \(7\eta k-a\), so \(a\le7\eta k\).
Conditioning on the first event of (2) bounds the conditional mean by \(14\eta k\), so one embedding satisfies both bounds even at probability \(1/2\).
Restriction and projection give \(q(\Pi F^\sigma|_D)\le\eta k\) there.
Adding this projected map back to the difference recovers the real map \(B\), so (5) gives \(q(B)\le2(14+1)\eta k\), proving (13).

### Scaling and the strict box bound

With \(t=8\) and \(u=1/256\), scaling the graph basis contributes \(t^{-b}u^{-v}\) to the volume factor and changes the slope to \((t/u)B=2048B\).
In (14) the excess per \(k\) above \(-\log 8\) is at most \(\eta[7(1+\log 8+\log 256)+30\cdot2048^2]<0.002<1/8<\log(8/7)\).
The scaled covolume is therefore less than \(7^{-k}\).
Nonnegative summation and tiling integrate the translated Gaussian sum to one on a fundamental cell in \(JW\), giving mean greater than \(7^k\) in its intrinsic dimension \(b+v\).

Pulling a translate back by \(J^{-1}\) makes every point difference lie in \(L\).
The half-open widths \(2\) and \(1/16\) force an integral ternary first difference and a second difference of sup norm strictly below \(1/16\).
The latter represents \(Rx\) modulo integers and is integral when \(x=0\), forcing coincidence in that case.
Failure of (3) thus allows at most one point per box.
The two first-coordinate intervals adjacent to zero each have supremum one, and the two tails contribute at most \(2\int_0^\infty e^{-\pi(2s/8)^2}\,ds=4\).
The centered second-coordinate interval contributes one and the tails contribute at most \(2\sum_{j\ge1}e^{-64\pi j}<0.01\) since \(16(j-1/2)\ge8j\).
Consequently every translate has sum at most \(6^k(1.01)^m\le(6.24362406)^k<7^k\), the required contradiction.

### Source scope and limits

I checked [Kni14 v3, Theorem 7 and Corollary 8, p. 16](../../literature/pdf/Kni14--arxiv-v3.pdf#page=16) with first matrix \(\overline A\) and second matrix \(A\) to convert the transpose to the adjoint.
I checked [BGH21 v5, Section 2, p. 4](../../literature/pdf/BGH21.pdf#page=4) for the scalar normalization used in (8).
The subspace height and its inequalities are justified locally.
I checked [PR26 v1, Theorem 3.1, pp. 6-7](../../literature/pdf/PR26--arxiv-v1.pdf#page=6) for the greatest minimizer argument in its proof.
The added height requires the separate attainment and invariance checks above.
C926 v2 supplies a comparison for the selection argument and C939 v2 describes a different lifting conclusion.
Both passages serve only as context.
I checked these source passages and conventions without auditing the full external proofs.
This finding establishes the intermediate implication and leaves the existence of lifts satisfying its hypotheses and the Lehmer objective outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C939 v3 statement](../../claims/Yin_C_G0939_v3.md#statement) | I checked the full implication (1) through (3) with both embedding laws and no degree bound. |
| [Finding](#finding) | [C939 v3 graph estimates](../../claims/Yin_C_G0939_v3.md#graphs) | I checked the complex minors, contraction, scaling and integral rank estimates (4) through (7). |
| [Finding](#finding) | [C939 v3 height](../../claims/Yin_C_G0939_v3.md#height) | I checked (8), (9), both local norms and finiteness at bounded height. |
| [Finding](#finding) | [C939 v3 subspace selection](../../claims/Yin_C_G0939_v3.md#choice) | I checked attainment, greatest minimizer, descent and both averages in (10) and (11). |
| [Finding](#finding) | [C939 v3 residue lattice](../../claims/Yin_C_G0939_v3.md#residues) | I checked (12), primitivity, the volume formula, real projection and the simultaneous bounds in (13). |
| [Finding](#finding) | [C939 v3 Gaussian argument](../../claims/Yin_C_G0939_v3.md#volume) | I checked (14), intrinsic integration, half-open widths, tails and strict contradiction. |
| [Finding](#finding) | [C939 v3 context](../../claims/Yin_C_G0939_v3.md#origin) | I distinguished the attributed selection method and the earlier lifting problem from the present hypotheses. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the cited v3 all-minors convention against the Hermitian expansion in (4). |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the valuation, absolute ideal norm and embedding weights used in (8). |
| [Finding](#finding) | [PR26 v1 selection](../../literature/pdf/PR26--arxiv-v1.pdf#page=7) | I checked the greatest minimizer step in the proof of Theorem 3.1 as attribution for (10). |
| [Finding](#finding) | [C926 v2 comparison](../../claims/Yin_C_G0926_v2.md#window) | I checked the finite list comparison for closure under sums and greatest dimension. |
| [Finding](#finding) | [C939 v2 comparison](../../claims/Yin_C_G0939_v2.md#statement) | I checked the earlier relative degree and moment hypotheses solely for context. |
