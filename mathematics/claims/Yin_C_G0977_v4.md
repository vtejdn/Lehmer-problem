---
author: Yin
---

# Obstructions from affine lines among the canonical factors

<a id="statement"></a>
## Affine lines and the linear test

On 29 December 2026 UTC I investigated [the constraints on partitions of one record](../strategies/Yin_S_G0057.md#relative) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether partitions can arise from the cosets of subspaces in a large finite vector space.
The argument also works for some families of partitions with no such description.

Use [the notation and hypotheses of C977 v3](Yin_C_G0977_v3.md#statement).
In particular \(t=|\Omega|\to\infty\), the \(f_j\) are distinct projective points, each line contains fewer than \(N\) of them, and \(e_x-e_y\in V_j\) for distinct \(x,y\) implies collinearity of \(f_j,f_x,f_y\).
On a tail the following hold.

1. There cannot be a labeling of \(\Omega\) by a vector space over a finite field \(\mathbb F_q\), \(q\ge3\), taking every affine line of labels to collinear projective points.
   Both \(q\) and the vector space dimension may vary with the record.
2. Suppose the family of partitions is invariant under translations and a group of linear maps transitive on the nonzero vectors of \(\Omega\) over a finite field.
   Then \(V_0\) contains no \(e_x-e_{a x}\) for \(x\ne0\) and \(a\ne0,1\) in that field.
3. Suppose \(\Omega\) is a vector space over \(\mathbb F_q\) and every partition in a nonempty subfamily consists of all cosets of a linear subspace.
   If the corresponding annihilators cover the nontrivial additive characters, then \(q=2\) and the [graph on those characters](#characters) is disconnected.
   Invariance of this subfamily under a group of additive automorphisms transitive on nonzero vectors suffices for coverage, and under this invariance the number of components tends to infinity.

<a id="selection"></a>
## Retaining a fixed affine subspace with no extra collinear triples

Suppose the first assertion fails along a subsequence.
The bound on projective lines forces \(q<N\), so we can fix \(q\) and let the dimension tend to infinity.
Choose a uniformly random affine injection of \(\mathbb F_q^4\) into \(\Omega\).
The image of any fixed ordered noncollinear triple is uniform on the ordered noncollinear triples, since an affine frame on three noncollinear points can be extended to a full affine frame.
Conditional on the images of the first two points, there are \(t-q\) choices for the third, fewer than \(N\) causing collinearity of the corresponding projective points.
Thus with probability at least \(1-q^{12}N/(t-q)>0\) the selected points have no extra collinear triples.

We may work in the complex projective plane.
Indeed use a complex linear map to three coordinates preserving independence of each independent pair and triple of chosen representatives.
Each such condition contains the nonvanishing locus of a nonzero minor polynomial in the entries of the map.
The product of finitely many such polynomials is nonzero and cannot vanish everywhere over an infinite field.
This is the projection step used over the reals in [C345 v266](Yin_C_G0345_v266.md#ordinary).
All collinearities are preserved as well.

For \(q\ge4\), take a two-dimensional affine subspace in this selected copy.
The \(q+1\) parallel classes of its lines give distinct projective lines with \(q\) per class.
Distinctness follows from the absence of extra collinearities.
Every pair of lines from different classes intersects in the image of their unique common point, through which exactly one line of each class passes.
Taking five classes gives an embedded five-net of order \(q\), contrary to [Korchmáros, Nagy and Pace, Theorem 5.2](../audits/literature/KNP15/readme.md#edition) in characteristic zero.

<a id="three"></a>
## Projecting the pairs in a ternary affine space

It remains to exclude \(\mathbb F_3^4\) with exactly its prescribed collinear triples.
For its planar realization choose a nonzero vector \(v_0\in\mathbb C^3\) representing the point with label zero.
For each pair \(x,-x\) with \(x\ne0\) choose representatives such that
\[
                            v_x+v_{-x}=2v_0.
\]
This is possible since the three distinct points are collinear.
Write \(z_x=v_x-v_0\), so \(z_{-x}=-z_x\).
For linearly independent labels \(x,y\), the vectors \(v_0,z_x,z_y\) form a basis.
The triple \(x+y,-x,-y\) is collinear, as is its negative.
Write \(v_{x+y}=a v_{-x}+b v_{-y}\) and \(v_{-x-y}=a'v_x+b'v_y\).
Adding shows \(a'=a,\ b'=b,\ a+b=1\).
Repeating this with \(y\) replaced by \(-y\) gives
\[
             z_{x+y}=-a z_x-(1-a)z_y,\qquad
             z_{x-y}=-c z_x+(1-c)z_y .
\]
In the coordinates of \(z_x,z_y\) these are affine points with \(v_0\) as origin.
The triples \(x,x+y,x-y\) and \(y,x+y,y-x\) are collinear.
Taking the two determinants of the coordinate differences gives
\[
                 2(ac-1)=0,\qquad 2(a+c-ac)=0 .
\]
Thus \(\{-a,-c\}=\{\xi,\xi^2\}\) for a fixed primitive cube root of unity \(\xi\).
In particular \(z_{x+y}\) is \(\xi^h z_x+\xi^{-h}z_y\) for \(h=1\) or \(2\), and the other exponent occurs on \(z_x\) in \(z_{x-y}\).

Fix \(x\ne0\) and a nonzero complex linear form \(\phi\) killing \(v_0,z_x\).
Put \(w_y=\phi(z_y)\).
It vanishes exactly for \(y\in\langle x\rangle\) by the absence of extra collinearities.
For every other \(y\) the three values \(w_{y+jx}\), \(j=0,1,2\), form \(w_y\mu_3\), where \(\mu_s\) denotes the group of complex \(s\)-th roots of unity.
Indeed use the two expressions just proved with \(y,x\) as the ordered pair.

If \(y,z\) are independent modulo \(\langle x\rangle\), write \(w_{y+jx}=\xi^{b_j}w_y\).
For \(j=0,1,2\) we have
\[
        w_{y+z+jx}=\xi^{h_j+b_j}w_y+\xi^{-h_j}w_z,\qquad
        h_j\in\{1,2\}.
\]
It follows that
\[
                       w_y+\xi^{-2h_j-b_j}w_z\in w_{y+z}\mu_3 .
\]
The exponents \(-2h_j-b_j\) cannot all agree modulo three, since two \(h_j\) agree and the \(b_j\) are distinct modulo three.
Thus two distinct nonzero sums differ by multiplication by a nontrivial cube root.
Solving for \(w_y/w_z\) gives a quotient of two nonzero differences of cube roots.
This belongs to \(\mu_6\), since each difference is \(1-\xi\) times a signed cube root.
The same conclusion holds when the two classes modulo \(\langle x\rangle\) are nonzero and dependent, by the three values on a coset and the sign under negation.
Hence \(\phi\) gives at most seven distinct values on all the \(z_y\).

Two independent choices of label \(x\) give two forms whose kernels intersect in just \(\mathbb C v_0\).
The \(z_y\) are distinct modulo \(\mathbb C v_0\).
For independent labels this follows from the basis property, and opposite nonzero labels give opposite nonzero images.
We obtain \(81\le7^2\), a contradiction.
This proves the first assertion.

<a id="closure"></a>
## One collision and all the affine lines over a subfield

Under the symmetry in the second assertion, a collision \(e_x-e_{a x}\in V_0\) gives
\[
                        e_{u+v}-e_{u+a v}\in V_u
              \qquad(u\in\Omega,\ v\ne0)
\]
by transporting the generators of the rational spaces.
Take any two labels \(u,u+v\), and let \(T\) consist of all labels whose projective points lie on the line through their images.
By the local test \(T\) is closed under \((s,t)\mapsto(1-a)s+a t\), also for equal arguments.
Translate \(T\) to contain zero.
It is then stable under multiplication by \(a,1-a\) and their inverses, by finiteness.
It is closed under addition by applying the operation to \(s/(1-a),t/a\).
Consequently it is an additive subgroup stable under the field \(\mathbb F_p[a]\), where \(p\) is the characteristic.
Indeed all polynomials in \(a\) over the prime field preserve it, and they form a finite integral domain.
Thus every affine line over this subfield maps to collinear points, which is impossible since the subfield has at least three elements.

<a id="characters"></a>
## Components in the character group

For the third assertion use just the specified subfamily in forming \(V_0\), writing \(V'_0\) for the resulting subspace.
Identify the additive character group with the dual over \(\mathbb F_p\) by composing each linear functional with \(b\mapsto\exp(2\pi i b/p)\).
The characters form a basis over \(\mathbb C\), since a nontrivial character sums to zero by translation and there are \(t\) characters.
For a partition by cosets of \(U\), its annihilator consists of the characters trivial on \(U\).
Join two distinct nontrivial characters if they lie together in one such annihilator.
For this single partition, the complex span of differences avoiding zero consists of the functions constant on cosets, of sum zero and vanishing at zero.
Equivalently the character coefficients are supported on the nontrivial members of this annihilator and sum to zero.
Here the support condition follows by invariance under \(U\) and vanishing of the trivial coefficient, and evaluation at zero sums the coefficients.
Therefore under coverage the complexification of \(V'_0\) consists exactly of the coefficient vectors with zero trivial entry and sum zero on each component.
Indeed the differences on edges generate all differences within each component by addition along paths.
Membership of a rational-valued function on the finite set in this complexification implies membership in \(V'_0\) by rational row reduction in the original coordinate basis.

For each component \(D\) put \(s_D(x)=\sum_{\chi\in D}\overline{\chi(x)}\).
The coefficient at \(\chi\) of \(e_x\) is \(\overline{\chi(x)}/t\), so equality of all \(s_D\) at \(x,y\ne0\) gives \(e_x-e_y\in V'_0\).
Since each annihilator comes from an \(\mathbb F_q\)-subspace, every component is preserved by precomposition with any nonzero scalar.
It follows that \(e_x-e_{a x}\in V'_0\) for every \(a\in\mathbb F_q^\times\).
Translations preserve these partitions, hence the first assertion gives \(q=2\).
A connected graph would give a single class of \(t-1\) nonzero labels since the sum over all nontrivial characters is \(-1\) at each such label.
This contradicts the class bound in C977 v3.

Finally suppose a group of additive automorphisms preserving the subfamily acts transitively on nonzero vectors.
It acts transitively on nontrivial characters as well.
For each element the number of fixed vectors equals the number of fixed characters by equality of the ranks of a matrix minus the identity and its transpose over \(\mathbb F_p\).
For a finite group the average of these fixed point counts equals the number of orbits, by summing stabilizer sizes over points.
Thus there are two orbits also on the dual group.
The union of the annihilators is invariant and contains nontrivial characters since each partition has at least three cells, proving coverage.
The same group permutes the components.
If there are \(c\) components then the lists \((s_D(x))_D\) for \(x\ne0\) differ only by permutations, so
\[
                               t-1\le (N-2)c!.
\]
This proves the asserted divergence.
It leaves open the binary case with many components and does not require that a shrinking record admit any nontrivial partition.

## Assessment history

### Decision affine

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:15 |
| status | proved |
| reason | I accept all three assertions. Random selection preserves the required triples, and the two projections separate the selected ternary points. I checked the complex application of Theorem 5.2 directly, including the restriction to lines and the consistent choice of ratio. The separate issue in positive characteristic has no bearing on the use here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C977 v4 statement](#statement) | All three assertions on a uniform tail, varying fields and dimensions, family and subfamily hypotheses, coverage and divergence. |
| argument | [Selection](#selection) | Subsequence, affine sampling, complex projection and all incidences of the five-net of order at least four. |
| argument | [Ternary case](#three) | Representatives, determinants, all coset cases, sixth roots and injectivity modulo the span of \(v_0\). |
| argument | [Closure](#closure) | Transport of differences, finite additive closure and restriction to the generated subfield. |
| argument | [Characters](#characters) | Complex span, rational descent, scalar action, connectivity, dual orbits and the factorial bound. |
| dependency | [C977 v3 statement](Yin_C_G0977_v3.md#statement) | Record and family quantifiers, rational generators, local test, line and class bounds. |
| dependency | [C977 v3 evaluation](Yin_C_G0977_v3.md#evaluation) | Use of (1) and the absolute bounds for arbitrary families and their subfamilies. |
| support | [C345 v266 comparison](Yin_C_G0345_v266.md#ordinary) | Projection preserving the finite incidence data only. |
| dependency | [KNP15 edition](../audits/literature/KNP15/readme.md#edition) | arXiv v1, definition on pp. 1–2 and Theorem 5.2 on p. 9 for the complex plane with the checks on pp. 3–7 above. |
| support | [KNP15 pencil](../audits/literature/KNP15/Yin_U001.md#pencil) | Separate record of the restriction argument at the common-component issue on p. 3. |
| support | [KNP15 ratio](../audits/literature/KNP15/Yin_U001.md#ratio) | Separate check of the reciprocal convention and complex comparison for Theorem 5.2. |
| review | [R2677](../audits/reviews/Yin_R_G2677_v1.md#finding) | Independent review of all three assertions, their proofs and the original source interface with independent checks of the complex case. The later source unit records my separate reading. |

## Current assessment

[Selected decision](#decision-affine)
