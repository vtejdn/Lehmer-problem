---
author: Yin
---

# Rank one and reversal for a mixed main term

<a id="finding"></a>
## Independent finding on C957 v9

At 2026-12-28T07:57 UTC an isolated agent for Sheng Yin completed the mathematical review of [C957 v9](../../claims/Yin_C_G0957_v9.md#origin) through [the rank-two case](../../claims/Yin_C_G0957_v9.md#boundary), before the assessment.
The SHA-256 digest of the reviewed file was `9560C90D150ECE54899077AC626CEFDA73F3770275870CF5BB1790D26F4CA234`.
The reviewer had no part in developing the argument and received no drafts, development discussion or prior findings on it.
The reviewer reported an initial judgment from the fixed text and the necessary mathematical passages before consulting the supporting decisions, their reviews and the source inspection.

Both exclusions of rank one hold under their respective hypotheses.
The adjugate identity and the description of ranks two and three require no integrality of \(Q\).
In rank two the specified reflection already gives reciprocal symmetry, so that symmetry alone cannot disqualify it.

### The metric and the adjoint

The hypotheses of C957 v4 include a monic irreducible reciprocal integer polynomial of sufficiently large degree, positive logarithmic measure below \(\log((1+\sqrt5)/2)\), full degree under every positive power and a nonreal trace conjugate.
The rational isometry \(U\) fails trace-field linearity and the metric makes \(A\) normal.
With \(ab\ne0\) the classification forces two orientations per block and determinant one on each inverse pair.
The class average \(\Pi\) is orthogonal and commutes with \(D\), so \(UD^{-1}\) equals \(V_0\) on \(L\) and the identity on the kernel of \(\Pi\).
This gives the rank equality in (2).

For each rational map, covariance follows by conjugating its rational matrix by the matrix of embeddings of a basis of \(L\).
An automorphism fixing the embedding \(i\) fixes \(i\circ J\), so each of \((X_{ii})_i\) and \((X_{i,Ji})_i\) is the list of embeddings of one element of \(L\).
This applies separately to \(X\) and its rational adjoint even if the metric weights are transcendental.
For elements conjugate at every embedding, ordinary conjugation exchanges the generators of their joint field at every embedding, since each embedding extends to \(L\).
A nontrivial exchange precludes any real embedding and fixes a totally real subfield of index two.
Thus C345 v612 applies in both the CM and totally real cases, with no prior stability assumption.
It gives the required diagonal exchange.

Off the diagonal, the entry of \(D^{-1}\) in row \(Ji\), column \(i\) is \(-b_{Ji}\).
The adjoint formula for that entry has the same factor \(w_i/w_{Ji}\) as the corresponding entry for \(X\).
Every \(b_i\) is nonzero, so division gives \((-J(t/b))_i=\overline{(s/b)_i}\), including when \(s=0\).
Compatibility now gives \(t=-s\), proving (1) on every pair.
For a rational orthogonal projection this forces equal diagonal entries and zero off-diagonal entries in the pair.
Positive trace for a nonzero projection makes the common field element nonzero, hence all these scalar compressions have rank two and are positive definite.

### Small ranks

For a rational polynomial in \(V_0\), normality makes its kernel and image orthogonal complements.
Both have rational bases, so projection along this decomposition is rational regardless of the metric coefficients.
Applied to \(V_0-I\) this excludes \(h=1\), and applied to either sign it excludes a simple real eigenvalue.
For a simple nonreal pair with rational quadratic factor the same reasoning gives a rational plane projection.
On the plane a nonzero rational \(v\) and \(V_0v\) are independent, and the Gram matrix divided by \(\|v\|^2\) has off-diagonal entry \(c/2\) for the factor \(z^2-cz+1\).
Projection to the first line has row \((1,c/2)\) in this basis, giving a forbidden rational rank-one projection on composition.
If the moving space of dimension \(h\in\{2,3\}\) contained a nonreal pair, its only possible remaining eigenvalue would be \(-1\), since the moving space has no fixed vectors.
Dividing its rational characteristic polynomial by \((z+1)^{h-2}\) would give precisely the rational quadratic just excluded.
Diagonalizability therefore forces \(-I\) on that space.

### Reversal in rank one

The second proof can start directly with the rational moving line and its orthogonal complement.
The nondegenerate trace pairing gives the row \((c_i)\) of the nonzero functional, with all entries nonzero.
Self-adjointness makes every \(v_i c_i\) real, so compatibility fixes \(vc\) under \(J\) and the diagonal weights agree on inverse classes.
This step does not use (1).

Each \(B_x\) has determinant one, giving the factor \(1-t_xz+z^2\) in \(P_B\).
The reflection changes the full determinant to \(-1\), and \(d=2un\) is even.
For integral \(Q\), its reversal is monic integral with nonzero constant term.
For \(k\) eigenvalues outside the unit circle counted with multiplicity, triangularization makes their product an eigenvalue of \(\wedge^k(UA)\), so its modulus is bounded by the corresponding operator norm.
The singular values of \(UA\) are those of \(A\), namely the root moduli, so each monic irreducible factor has multiplicative measure at most \(e^\mu<\theta_0\).
Smyth gives reciprocity except for \(z-1\), which also has inversion-stable roots.
The constant term one and leading coefficient \(-1\) of \(Q\) give the minus sign in (3).

Factoring \(I-zB\) gives \(1+2\lambda(R-I)v=2\lambda Rv-1\), hence the stated zero scalar sum under reversal.
For a determinant-one pair the numerator of the inverse is \(I-zB_x^{-1}\) and its denominator is \(z(w-t_x)\), giving (4).
A nonreal trace conjugate moves a label under conjugation, and each oriented block has at least nine labels in the stated degree range.
A supported three-cycle avoiding the second label fixes its two roots and all class embeddings of \(a\).
An equality of traces across distinct labels would therefore give three roots of one quadratic with leading coefficient \(a_i\ne0\).
The substitution \(w=z+z^{-1}\) embeds \(\mathbb C(w)\) in \(\mathbb C(z)\), so one can separate the distinct denominators in \(w\) without dividing by the derivative at \(z=\pm1\).
After averaging with factor \(1/n\), each residue must vanish separately.
The equal diagonal weights cancel the diagonal term, and multiplication by \(x\) leaves a quadratic with nonzero leading and constant coefficients vanishing on \(n>2\) distinct roots.

### Rank two and scope

In orthonormal coordinates a unit class vector has component \(1/\sqrt n\) at each of its \(n\) roots, so compression still averages each pair matrix with weight \(1/n\).
Interchanging the rectangular factors in the determinant reduces the quotient to \(\det_W(2P R|_W-I_W)\).
The positive scalar compression \(S_iS_i^*=p_iI_2\) makes the square map \(S_i\) invertible and implies \(S_i^*S_i=p_iI_W\).
Doubling the pair resolvent and subtracting the identity gives numerator \((z^{-1}-z)I+B_x-B_x^{-1}\) over \(w-t_x\), since \(B_x+B_x^{-1}=t_xI\).
Thus the part odd under reversal is scalar, with coefficient \(F(w)=n^{-1}\sum_{\{x,x^{-1}\}}p_i/(w-t_x)\) where \(i\) is the class of the chosen representative \(x\).
Cyclicity makes every summand of the even part traceless.
For a two-dimensional determinant the cross term vanishes, and \((z^{-1}-z)^2=w^2-4\) proves the symmetry as a rational identity and hence for \(Q\).
This gives neither an integral construction nor a general exclusion of larger ranks.

### Sources and limits

The direct inputs suffice at the stated scopes.
I checked the selected support for the [normal form](Yin_R_G2447_v1.md#finding), [subfield compatibility](Yin_R_G0562_v749.md#finding), [covariance and supported cycles](Yin_R_G1852_v1.md#finding) and [exterior norms](Yin_R_G1491_v1.md#finding) against the uses above.
The last use needs only the Euclidean exterior norm formula and involves no invariant lattice assumption.
I accept Smyth's theorem here on the [recorded inspection](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) of the [published 1971 edition](../literature/Smy71/readme.md#published-1971-edition), printed p. 169, including the strict inequality and the exceptions \(0,1\).
I found no outstanding source issue for these deductions.
I did not re-audit the original article or the full upstream proof chains, investigate the development history, or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 v9 question](../../claims/Yin_C_G0957_v9.md#origin) | Mixed main term, the two exclusions and the stated limitation of reversal. |
| [Finding](#finding) | [C957 v9 statement](../../claims/Yin_C_G0957_v9.md#statement) | All inherited hypotheses, every rational endomorphism with rational adjoint, (1), (2) and the conditional ranks two and three. |
| [Finding](#finding) | [C957 v9 adjoint](../../claims/Yin_C_G0957_v9.md#adjoint) | Joint field, covariance, weighted division, diagonal exchange, scalar compressions and projection rank. |
| [Finding](#finding) | [C957 v9 dimensions](../../claims/Yin_C_G0957_v9.md#dimensions) | Rational projections, both real signs, simple nonreal pairs, plane metric and reflection. |
| [Finding](#finding) | [C957 v9 reversal](../../claims/Yin_C_G0957_v9.md#reversal) | Extra arithmetic hypotheses, trace row, (3), (4), distinct poles and the quadratic contradiction. |
| [Finding](#finding) | [C957 v9 boundary](../../claims/Yin_C_G0957_v9.md#boundary) | Rank-two determinant and automatic reciprocity without integrality. |
| [Finding](#finding) | [C957 v4 statement](../../claims/Yin_C_G0957_v4.md#statement) | Degree, measure, powers, trace conjugate, isometry, class field and decomposition. |
| [Finding](#finding) | [C957 v4 normalization](../../claims/Yin_C_G0957_v4.md#normalization) | Class weights, averaging, pair isometry and commutation with the projection. |
| [Finding](#finding) | [C957 v4 alternatives](../../claims/Yin_C_G0957_v4.md#alternatives) | Two orientations, determinant one and conjugation of the diagonal coefficient in the mixed case. |
| [Finding](#finding) | [C345 v612 statement](../../claims/Yin_C_G0345_v612.md#statement) | Reciprocal nontorsion unit and the strict golden-ratio bound. |
| [Finding](#finding) | [C345 v612 compatibility](../../claims/Yin_C_G0345_v612.md#compatibility) | Canonical conjugation on arbitrary totally real or CM subfields. |
| [Finding](#finding) | [C926 v45 statement](../../claims/Yin_C_G0926_v45.md#statement) | Common normality, bounded measure and a moved label. |
| [Finding](#finding) | [C926 v45 coordinates](../../claims/Yin_C_G0926_v45.md#proof) | Covariance (4) specialized to the embeddings of the class field. |
| [Finding](#finding) | [C926 v45 labels](../../claims/Yin_C_G0926_v45.md#labels) | Size of the blocks for sufficiently large degree. |
| [Finding](#finding) | [C926 v45 lifts](../../claims/Yin_C_G0926_v45.md#lifts) | Class-preserving cycles fixing both roots over an avoided label. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms and singular values for Euclidean maps. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, monic irreducible factors, multiplicative measure, strict threshold and exceptional roots. |
