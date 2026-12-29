---
author: Yin
---

# Affine lines among the canonical factors

<a id="finding"></a>
## Independent review of C977 v4

At 2026-12-29T14:12 UTC I found all three assertions of [C977 v4](../../claims/Yin_C_G0977_v4.md#statement) supported by the complete argument at SHA-256 `A198BF09D1EC693A05410DA42D55977B35BB0B0CEB2D7495720D78CC30EF5FE6` before assessment.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the fixed text and its mathematical inputs before reading earlier assessments, review findings and source notes.
I received no earlier verdict on this version or discussion of its development.

### Uniformity and selection

I checked the [selected decision of C977 v3](../../claims/Yin_C_G0977_v3.md#decision-local) and the coverage of [R2676](Yin_R_G2676_v1.md#finding) for the stated record and family hypotheses, the local test and both cardinality bounds.
For a nonempty family the number \(t\) of labels tends to infinity and the same absolute \(N\) works for all choices.
Each generator at a label uses two cells of the same partition, both avoiding the label.
Restriction to a subfamily thus preserves the implication to collinearity and the bound \(N-2\) on class sizes.
No invariance under the Galois group is needed for these inputs.

Any sequence of offending labelings eventually has positive dimension, so a line already forces \(q<N\).
A constant \(q\) subsequence has dimension tending to infinity and eventually admits the indicated affine injections.
Extending independent differences to bases gives the same number of extensions for every ordered noncollinear triple.
After fixing two images the third thus has \(t-q\) equally likely positions, fewer than \(N\) on the unwanted projective line.
The union bound over at most \(q^{12}\) triples tends to zero.
This subsequence argument covers varying fields, dimensions, families and labelings.

Independence of representatives survives extension to \(\mathbb C\).
For each independent pair or triple one can map its vectors to distinct coordinate vectors, so a corresponding minor is a nonzero polynomial.
Avoiding the zero set of their product preserves every required rank, and linearity preserves the original collinearities.
The comparison with [C345 v266](../../claims/Yin_C_G0345_v266.md#ordinary) concerns only the finite projection argument over an infinite field.

### Five classes of lines

For \(q\ge4\), the \(q^2\) selected points in an affine plane and any five parallel classes give five disjoint sets of \(q\) distinct projective lines.
Two affine lines with the same projective image would supply two points on one and a third off it with collinear images.
The same test excludes any extra incidence at a marked point.
Each pair from different classes therefore meets in the unique prescribed point with exactly one incident line of each class, including when \(q=4\).

I accept [Korchmáros, Nagy and Pace, arXiv:1306.5779v1](../literature/KNP15/readme.md#edition) for this complex application.
I checked the [definition on pp. 1–2](../../literature/pdf/KNP15--arxiv-v1.pdf#page=1) and [Theorem 5.2 on p. 9](../../literature/pdf/KNP15--arxiv-v1.pdf#page=9) directly, including the following checks on the proof in characteristic zero.
The assertion of no common components just before [(1) on p. 3](../../literature/pdf/KNP15--arxiv-v1.pdf#page=3) is incompatible with the asserted \(n^2+1\) common points.
For the required identity, restrict the products \(T,W\) to each line \(r_i=0\) of the first class.
They have the same \(n\) distinct zeros there and are proportional.
At each intersection of two first-class lines \(W\ne0\), so the proportionality constants agree.
The difference \(T-cW\) is then divisible by the product \(R\) of all first-class forms, giving (1) by degree with nonzero coefficients.

Using [(3) on p. 4](../../literature/pdf/KNP15--arxiv-v1.pdf#page=4), the linear terms at a grid point give \(\kappa=(\omega_{ij}/\delta_{ij})/(\tau_{ij}/\sigma_{ij})\), the reciprocal of the ratio printed just before [(11) on p. 6](../../literature/pdf/KNP15--arxiv-v1.pdf#page=6).
Multiplying in this order and dividing (10) by (9) gives \(\kappa^{n^2}=\kappa^n\) as required.
Permuting the classes gives the same identity for \(1-\kappa\).
Since \(n=q\ge4\), both have absolute value one, giving \(\kappa^2-\kappa+1=0\) as in [Theorem 4.2 on p. 7](../../literature/pdf/KNP15--arxiv-v1.pdf#page=7).
With three directions normalized to \(\infty,0,1\), the two other directions must be the distinct roots \(\kappa,1-\kappa\).
Their ratio \((1-\kappa)/\kappa=-\kappa\) violates the same quadratic for the four directions omitting \(1\).
These checks resolve the source issues for the complex plane.
I did not audit the positive characteristic argument, compare editions or review the papers cited there.

### Ternary labels

The two coefficients expressing \(2v_0\) in the representatives of an opposite pair are nonzero by distinctness.
After rescaling, the independence of \(v_0,z_x,z_y\) for independent labels makes comparison of the two opposite sums legitimate.
The resulting affine coordinates of \(x+y,x-y,y-x\) are \((-a,a-1),(-c,1-c),(c,c-1)\).
Subtracting \((1,0)\) from the first two and \((0,1)\) from the first and third gives determinants \(2(ac-1)\) and \(2(a+c-ac)\), respectively.
Thus \(ac=a+c=1\), so \(-a,-c\) are the two distinct primitive cube roots.

The kernel of \(\phi\) is exactly the span of \(v_0,z_x\).
Outside \(\langle x\rangle\) the coefficients just computed for the ordered pair \(y,x\) give the three distinct multiples of \(w_y\) by cube roots.
For independent classes of \(y,z\), the sum class is nonzero and two equal \(h_j\) with different \(b_j\) yield distinct cube roots \(u,v\) with \(w_y+u w_z=\eta(w_y+v w_z)\) for some \(\eta\in\mu_3\setminus\{1\}\).
Then \(w_y/w_z=(\eta v-u)/(1-\eta)\) is a quotient of nonzero differences and lies in \(\mu_6\).
For dependent nonzero classes, translation along \(x\) and negation suffice.
Thus each form takes at most seven values including zero.
Two forms from independent labels have common kernel \(\mathbb C v_0\).
Modulo this kernel zero is distinct from every nonzero label, independent labels have independent images and opposite labels give opposite nonzero images.
The resulting injection of 81 labels into at most 49 pairs is impossible.

### Collisions and character components

The linear action transports the hypothesized collision to every nonzero direction with the same scalar \(a\).
Translation then supplies the test at every base point.
For any two distinct labels on a fixed projective line this puts their affine combination with weights \(1-a,a\) on that line.
After translating this set of labels to contain zero, multiplication by either weight is an injection of the finite set into itself and hence surjective.
Applying the combination to the two inverse images gives closure under addition, and finiteness gives additive inverses.
The resulting space is closed under the subfield generated by \(a\), of size at least three even in characteristic two.
This contradicts the first assertion for the restricted scalars.

For one coset partition, the differences avoiding zero span the zero-sum subspace of cell values vanishing on the zero coset.
Equal cell sizes ensure that zero sum over the cells is equivalent to zero sum over all labels.
Orthogonality of additive characters identifies its complexification with coefficients on the nontrivial annihilator members summing to zero.
Edge differences span this space for the clique and path sums give exactly the component conditions for the family.
The original coordinate matrix is rational, so consistency for a rational right hand side descends by elimination.
With the coefficient \(\overline{\chi(x)}/t\) of \(e_x\), equal component sums thus put two labels in one class.

Under coverage every nontrivial character and its precomposition by a nonzero scalar belong to the same annihilator clique.
Consequently all nonzero directions already give scalar collisions, and translations of the cosets give collinearity along every affine line if \(q>2\).
This use of the first assertion needs no transitive linear action.
Connectivity would give a single class of size \(t-1>N-2\) eventually, since the nontrivial character sum equals \(-1\) off zero.

Each additive automorphism is prime-field linear, and its dual has the same fixed dimension by transposition and inversion.
Summing stabilizer sizes counts one group order per orbit, so transitivity off zero transfers to the nontrivial characters.
The invariant union of annihilators contains such a character because each partition has at least three cells.
The group permutes components, giving at most \(c!\) lists of component sums off zero.
Each list has at most \(N-2\) preimages, proving \(t-1\le(N-2)c!\) and hence \(c\to\infty\) under this symmetry.

I found no unresolved mathematical or source dependency within this scope.
I relied on the reviewed C977 v3 inputs without repeating their full antecedent chain.
The existence of the assumed records and partitions and the remaining binary case are open here.
I did not assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C977 v4 statement](../../claims/Yin_C_G0977_v4.md#statement) | All three assertions on a uniform tail, varying fields and dimensions, family and subfamily hypotheses, coverage and divergence. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0977_v4.md#selection) | Subsequence, affine sampling, complex projection and all incidences of the five-net of order at least four. |
| [Finding](#finding) | [Ternary case](../../claims/Yin_C_G0977_v4.md#three) | Representatives, determinants, all coset cases, sixth roots and injectivity modulo the span of \(v_0\). |
| [Finding](#finding) | [Closure](../../claims/Yin_C_G0977_v4.md#closure) | Transport of differences, finite additive closure and restriction to the generated subfield. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0977_v4.md#characters) | Complex span, rational descent, scalar action, connectivity, dual orbits and the factorial bound. |
| [Finding](#finding) | [C977 v3 statement](../../claims/Yin_C_G0977_v3.md#statement) | Record and family quantifiers, rational generators, local test, line and class bounds. |
| [Finding](#finding) | [C977 v3 evaluation](../../claims/Yin_C_G0977_v3.md#evaluation) | Use of (1) and the absolute bounds for arbitrary families and their subfamilies. |
| [Finding](#finding) | [R2676](Yin_R_G2676_v1.md#finding) | Independent coverage of the preceding C977 v3 inputs. |
| [Finding](#finding) | [C345 v266 comparison](../../claims/Yin_C_G0345_v266.md#ordinary) | Projection preserving the finite incidence data only. |
| [Finding](#finding) | [KNP15 edition](../literature/KNP15/readme.md#edition) | arXiv v1, definition on pp. 1–2 and Theorem 5.2 on p. 9 for the complex plane with the checks on pp. 3–7 above. |
