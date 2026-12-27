---
author: Yin
---

# Independent review of the common Laurent factors in C944 v26

## Finding

I found no mathematical gap in (1)–(4) of [C944 v26](../../claims/Yin_C_G0944_v26.md#statement), including the exact exceptional gcd and absolute irreducibility for \(r\ge4\).
I completed this review for Sheng Yin at `2026-12-27T22:42` UTC.
I checked the entire working file with SHA-256 `A161CDE4D34A3BBD6A4500A67B8BF7731AC684354AF6984B47B1F36CC9499AAF`.
I was the isolated reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages before consulting the selected input decisions and earlier review findings.
I used no development dialogue or author defense.
This review concerns an intermediate Laurent polynomial statement and gives no Task verdict.

### Products and linear forms

Deleting the last coordinate identifies \(\Lambda\) with the full exponent lattice, so ordered pairs \((i,j)\) with \(i\ne j\) give distinct nonconstant monomials even when one index is \(r\).
The terms of maximum weight in each factor have nonzero product over both fields.
Thus the maximum weights add even when some coefficients cancel, and nearest-point separation recovers both comparisons in (5) for convex polytopes.
In particular, \(D+E\subseteq D\) forces every linear functional to be nonpositive on \(E\), hence \(E=\{0\}\) for nonempty \(E\).
The product rule makes a singleton support necessary for a Laurent unit, and every nonzero scalar monomial is invertible.
Reduction modulo each prime preserves a nonzero product of primitive polynomials, giving the content argument for unique factorization by induction from polynomials over a field.
Localization discards exactly the variable primes and their associates.

The affine linear form \(A\) survives localization since its constant term is nonzero.
Inversion gives the other prime \(B\).
Association would pair the \(r\) vertices of the simplex about a center, requiring at least \(r-1\) pairs to span its direction space.
This is impossible for \(r\ge3\).
If \(A\) divided \(P_n\), equality of their Newton polytopes would give a scalar quotient, contradicting distinctness.
Reduction modulo \(A\) now leaves the nonzero class of \(P_nB\), and inversion proves the assertion for \(B\).

In (6) the diagonal contributes twice each \(v_i a_i^2\), and the ordered exponent \(\rho_{ij}\) receives \(a_i a_j(v_i+v_j)\).
Three pair sums recover twice any selected coordinate.
A nonzero rational minor of \((n,h)\) stays nonzero in either field, so \(Q_h\) is nonzero and independent of \(Q_n\).
Positivity of \(n\) retains every \(\rho_{ij}\) in the support of \(Q_n\), and the constant exponent already lies in their convex hull \(D\).
Equation (7) and cancellation exclude \(Q_n\mid Q_h\), including when entries or pair sums of \(h\) vanish.

### Lattice summands

A functional exposing a vertex of \(D\) gives two singleton faces and fixes its decomposition.
Conversely a uniquely exposing functional for a summand vertex can be perturbed within its strict inequalities to avoid the finitely many ties in the other summand.
This recovers every summand vertex, including a point summand.
Nonconstant weights give disjoint extreme sets and independent simplex directions, hence dimension \(|I|+|J|-2\).
Constant weights expose all of \(D\), of dimension \(r-1\ge2\).
The edges therefore have exactly one index fixed and displacement a primitive difference of coordinate vectors.
Translating either summand face by a lattice vertex of the other puts it inside that edge.
Every positive length then equals the full length, which can occur only once.
This proves (8) and the zero sum around every cycle.

For \(r=3\) the successive steps in (9) come in opposite pairs three positions apart.
Up to exchange the only possible sizes are \(0+6,2+4,3+3\), since a single step cannot close.
Two steps must cancel, leaving \(p,q,-p,-q\) cyclically with \(p,q\) independent.
Three closing steps take one of each pair, and their coefficients along \(u,w,w-u\) satisfy \(\eta_1=\eta_3=-\eta_2\).
The alternating partial sums give vertex sets \(\{0,w-u,-u\}\) and \(\{0,-u,-w\}\) up to translation.
Adding \(u\) to the first gives \(\{u,w,0\}\).
Vertex recovery makes this list exhaustive.

### Inversion and the line criterion

Inversion preserves each polynomial and therefore the entire gcd up to a unit, even if it permutes prime factors.
Its Newton polytope is centrally symmetric, excluding a triangle.
A point for the complementary summand would force the excluded divisibility.
For a parallelogram gcd, cancellation of its polytope from (7) places the support of \(V\) in the very same primitive segment as \(U\).
After removing the common monomial, invariance of \(V/U\) yields \((dp-cq)(T-T^{-1})=0\).
The character \(T\) has infinite order, so \(dp=cq\) and \(pq\ne0\) imply \((c,d)=(c/p)(p,q)\), ruling out even a single missing endpoint for nonzero \(V\).
This would make \(Q_h\) proportional to \(Q_n\), contrary to injectivity and independence.
Thus the only nonunit possibility is a primitive segment.
It has exactly two lattice points and admits no decomposition into two positive lengths with lattice endpoints.
This also excludes higher multiplicity in the gcd.

For any ordering, \(b=b_i\rho_{ij}-b_k\rho_{jk}\) proves the asserted basis, and division after clearing powers of \(T\) gives the evaluation kernel.
The pairs with exactly one index equal to \(k\) give the coefficients of \(Z^{\pm1}\) in (11) since \(X_i/X_k=TZ\).
Their difference for \(n\) forces \(t=t^{-1}\).
At \(t=-\sigma\), each equals \(-\sigma a_k(a_i v_i-\sigma a_j v_j+d v_k)\).
Half the constant coefficient is
\[
a_i d v_i-\sigma a_j d v_j+a_k^2 v_k
=d(s'\cdot v)+(a_k^2-d^2)v_k .
\]
Thus \(n_k>0\) forces \(a_k^2=d^2\) after orthogonality, and (12) kills all three coefficients for each vector.
The equality of absolute coordinates with those of \(a\) makes \(s'\) primitive.
An integral linear combination of the entries of \(s\) equals one, so an integral vector on the rational perpendicular line is an integral multiple of \(s\).
Primitivity now gives \(s'=\pm s\).
This gives both directions of (3), with \(X_j(T+\sigma)=X_i+\sigma X_j\), and forces equality of the two norms whenever the gcd is nontrivial.

For the stated \(b,c\), the first two coordinates give minor \(c-b\ne0\), and \(2+b-(b+2)=2+c-(c+2)=0\).
Order \(1,3,2\) with \(\sigma=1\) gives \(d=1\), \(s=(2,1,-1)\) in natural order and gcd \(X_1+1\) up to units.
Both norms are two, so replacing the strict inequality in (2) by a weak one fails.
As a sign check, changing \(a_3\) to \(-1\) and taking \(\sigma=-1\) preserves the normal and gives \(X_1-1\).

### Four or more indices

Every row and column has at least three vertices.
On each triangle no proper nonempty subset of the boundary steps closes.
A connecting edge links any disjoint edges in the same row or column, so the choices are constant there.
The four-cycle contributes \((\alpha_i-\alpha_k)(e_j-e_l)+(\beta_l-\beta_j)(e_k-e_i)\).
The two disjoint supports force both coefficients to vanish, and every pair has the required two spare indices already at \(r=4\).
A column outside two row indices connects those rows, so equal edge differences give exactly the common translation in (13).
Equal choices leave a point.
For unequal choices the translations are opposite, and \(b+e_r\in\Lambda\) makes the two normalizing monomials legitimate.

Each normalized simplex has only its vertices as lattice points.
Every vertex must occur, so the off-diagonal entries after division by \(a_i a_j\) must factor as a column times a row on every submatrix avoiding the diagonal.
For four distinct indices the determinant is \((n_i-n_k)(n_l-n_j)\), nonzero in both fields.
This excludes any factorization into nonunits over \(\overline{\mathbb Q}\).
Together with (7) it gives (4).

### Input and source limits

I checked the elementary initial form, vertex and inversion arguments directly at the passages bound below.
They require no block hypotheses, specialization theorem or strictly convex projection.
I compared the selected decisions and the corresponding parts of R2005 v1, R562 v236 and R562 v897 after the initial check.
No earlier verdict supplies a step of this proof.

The GL01 edition note and R2005 identify Ostrowski's product rule in Gao and Lauder, §2.1, Lemma 1, p. 3 of the author copy.
The current GL01 bibliography entry includes that copy's URL and the journal DOI, resolving the earlier report of a missing entry.
Clearing Laurent powers translates the two polytopes additively, and the local leading form proof establishes the rule directly.
I used the recorded source inspection for attribution and did not recheck the original PDF, its proof or journal pagination.

The two-direction result in C901 v628 supplies context only.
For instance, \(X_1-1\) and \(X_2-1\) are coprime, share the torus point \((1,1)\) and acquire a common factor under \(X_1=T,\ X_2=T^2\).
The reviewed argument provides no specialization estimate or unrestricted Mahler measure conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0944_v26.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v26.md#statement) | I checked (1)–(4) over both fields with the stated assumptions on all three vectors. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0944_v26.md#newton) | I checked the lattice, exposed products, convex cancellation in (5), units and factorization. |
| [Finding](#finding) | [Linear forms](../../claims/Yin_C_G0944_v26.md#forms) | I checked the two primes, (6), injectivity, (7) and the exclusion of divisibility. |
| [Finding](#finding) | [Edges](../../claims/Yin_C_G0944_v26.md#edges) | I checked the face dimensions, vertex correspondence, primitivity and the closed path rule (8). |
| [Finding](#finding) | [Hexagon](../../claims/Yin_C_G0944_v26.md#hexagon) | I checked every complementary pair of zero-sum selections in (9) and the resulting summands. |
| [Finding](#finding) | [Whole gcd](../../claims/Yin_C_G0944_v26.md#common) | I checked inversion, the common placement in (10), the invariant quotient and multiplicity. |
| [Finding](#finding) | [Line test](../../claims/Yin_C_G0944_v26.md#binomial) | I checked the basis, (11)–(12), both signs, both implications of (3) and equality in the norm bound. |
| [Finding](#finding) | [Higher dimensions](../../claims/Yin_C_G0944_v26.md#higher) | I checked the triangles, four-cycles, translations in (13) and the off-diagonal minor for every \(r\ge4\). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v26.md#limits) | I checked the boundary between the Laurent conclusions and specialization. |
| [Finding](#finding) | [Two directions](../../claims/Yin_C_G0901_v628.md#statement) | I identified the earlier specialization result solely as context. |
| [Finding](#finding) | [Leading forms](../../claims/Yin_C_G0933_v65.md#faces) | I checked multiplication of the initial forms in a Laurent domain. |
| [Finding](#finding) | [Summand vertices](../../claims/Yin_C_G0345_v236.md#rank) | I checked the vertex count, generic exposure and uniqueness of the decomposition. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0345_v757.md#projection) | I checked how inversion and association act on a Newton polytope. |
| [Finding](#finding) | [GL01 author copy](../literature/GL01/readme.md#edition) | I checked the recorded attribution to Ostrowski and the edition of §2.1, Lemma 1, PDF p. 3. |
| [Finding](#finding) | [C933 v65 decision](../../claims/Yin_C_G0933_v65.md#decision-rectangular-minors-and-exclusive-primes) | I checked the selection of the leading forms and the scope of the product attribution. |
| [Finding](#finding) | [C345 v236 decision](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | I checked the selection of the vertex argument. |
| [Finding](#finding) | [C345 v757 decision](../../claims/Yin_C_G0345_v757.md#decision-translated-polynomial-powers-reviewed) | I checked the selection of the inversion argument. |
| [Finding](#finding) | [R2005 v1](Yin_R_G2005_v1.md#finding) | I compared the initial form check and the historical bibliographic qualification. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | I compared the exposure and symmetry checks at the cited rank argument. |
| [Finding](#finding) | [R562 v897](Yin_R_G0562_v897.md#finding) | I compared the check of association under inversion. |
