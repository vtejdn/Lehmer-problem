---
author: Yin
---

# Independent review of the signed matchings and the exterior square bound in C942 v1

## Finding

At 2026-12-27T18:25 UTC I independently reviewed the entire [working candidate](../../claims/Yin_C_G0942_v1.md#statement) for Sheng Yin in a fresh context.
The SHA-256 of the complete file was `6DB1C66D24357CD2BA48D2F89806A1256834C1C852D77FB7D5F42974AC078720`.
I took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of C926 v1, C147 v59 and the three cited source units before consulting the input decisions, source inspection reports or earlier findings.
I then compared the selected decisions and the relevant passages of R1491 v1 and R1312 v1 with the interfaces checked below.
I received no development discussion or defense.

**I found no mathematical gap in the stated intermediate result.**
The equality models preserve the prescribed measure, and their uniform gap question is equivalent to the original one for each fixed \(R>1\).
Under the strict exterior bound the reduction preserves the full characteristic polynomial, and a fixed operator norm bound gives the asserted gap.
This review makes no Task completion judgment.

### The two shifts and the threshold

Over \(\mathbb Q(z)\) the lower block operation gives \(H-z^2JH^{-1}D\), so right factorization and the rank-one determinant formula leave the scalar correction \(-z^2e_{N-1}^{\mathsf T}H^{-1}DH^{-1}e_0\).
The left shift power selects row \(N-1-a\) and the right power selects column \(b\).
Both denominators cancel against \((1-z^N)^2\), which proves the polynomial identity even at its apparent poles.
For \(N=1\) a single sign gives \(F_A=(1-z)^2-\sigma z^2\), including the degree drop for \(\sigma=1\).

Subtracting the old determinant from the new one puts the old signed monomials first.
Keeping signs on rows gives (2), and keeping them on columns gives \(z^2(z^a-z^{a'})(\sigma z^b-\tau z^{b'})\), also for opposite signs.
For equal signs at exponent \(c\) the change is \(-\varepsilon z^{c-t}(1-z^t)^2\), with the opposite change on reversing the exchange.
Disjoint pairs can be chosen independently since (1) is linear in the entries of \(D\).
In the odd example the lists of first and second row parameters cover the intervals from \(0\) to \((N-3)/2\) and from \((N-1)/2\) to \(N-2\).

The two directions between the orthogonal summands have singular values \(R\) once and \(R^{-1}\) per occupied column, giving expansion \(\log R\) and exterior norm one for \(D\ne0\).
The exterior norm vanishes for \(D=0\).
The bound \(|k_j|\le h\) keeps the row and column intervals disjoint within each list even at equality.
The contribution \(-k_j\) at \(2jh\) combines with the middle coefficient \(-2\) when \(2j=d\) to give \(p_j\).
The opposite signs at exponent three cancel when all \(k_j=0\), and the three assignments for the constant target cancel both terms of positive degree to give \(\chi_A=X^6\).
For \(d>0\) reciprocity gives \(\chi_A(X)=P(X^{2h})\) by reversal in degree \(2dh\), and the \(2h\) roots above each occurrence of \(\alpha\) contribute \(\log\max(1,|\alpha|)\) in total.

### The metric on each rational factor

The image of the lattice has index one since the isometry has absolute determinant one.
There are only finitely many possible basis images, so the isometry has finite order.
The intersections with the common rational flag are primitive, so projecting an extended basis gives the full quotient lattice even for irrational orthogonal representatives.
Maximality excludes a nonzero proper common invariant rational subspace in each factor by taking its preimage.
Restriction and projection contract the exterior norms, and \(U\) preserves the orthogonal differences because it preserves both adjacent real subspaces onto themselves.
For \(i<j\) and the two maximizing unit vectors, \(P_jBx=0\) removes the other term in the projection of \(Bx\wedge By\) onto \(E_i\wedge E_j\).
Thus the product in (6) is bounded by the original exterior norm.

The lattice proof in C926 obtains primitive minima from bounded basis wedges and saturation.
Projection contracts quotient volume and saturation can only decrease covolume, yielding submodularity of log covolume on rational subspaces.
Minimizers for a supporting slope strictly between adjacent slopes have one rank and are closed under sums and intersections, giving uniqueness.
Comparing two such minimizers at increasing slopes with their intersection and sum gives nesting.
It follows that \(U_i\) preserves all vertices.
Subtracting the ordinate at the initial vertex from the bound for a lift gives the lower slope bound, and subtracting the bound for a lifted kernel from the final ordinate gives the upper quotient bound.
Orthogonal projection through nested kernels gives the direct quotient metric.
In (7) the map on the kernel complement takes a quotient basis to a basis of the actual image, so its absolute determinant is precisely the product of the nonzero singular values.

### The slope width and the rank

For one segment (7) gives \(\|T\|\ge1\) for nonzero \(T\).
For \(b>1\), vanishing of the first-to-last map would imply \(TF\subseteq G\), already impossible for \(b=2\) since \(G=F\).
For \(b>2\) the inclusion makes \(H_1\) and \(H_2\) well defined.
Their vanishing would respectively make the rational span of \(F\) or \(G\) invariant under \(T\), contradicting common irreducibility.
Their norm lower bounds multiply to at least \(\exp((\lambda_2-\lambda_1)+(\lambda_b-\lambda_{b-1}))>1\).
The maximizing inputs in \(F_{\mathbb R}\) and \(M\) are orthogonal, and \(Tx\) has zero component in \(Z\), so the \(M\wedge Z\) projection has norm exactly \(\|H_1\|\,\|H_2\|\).
This contradicts the strict exterior bound.
The nonzero map from the first to the last segment therefore gives \(s_1(T)\ge e^w\) by (7).

When \(w>0\), that same map gives both \(u=\operatorname{rank}\pi_G I\ge1\) and \(v=\operatorname{rank}\rho F\ge1\).
Rationality identifies the real intersection with the span of \(I\cap G\).
Contracting the quotient of \(I\) onto \(\pi_G I\) gives \(\ell(I)\ge(r-u)\alpha+u\beta\) even for an unsaturated image.
In the source quotient, projection of \(F/(F\cap K)\) and then saturation both weakly decrease volume.
Thus \(\ell(J)\le v\alpha\), and the primitive preimage of \(J\) gives \(\ell(Q/J)\le(r-v)\beta\).
The two improvements each save at least \(w\) in (8), and the ordinary segment bounds suffice when \(w=0\).
For \(r\ge2\) the resulting product lower bound \(e^{(2-r)w}\) contradicts
\[
 \prod_{j=1}^r s_j\le s_1s_2^{r-1}<s_1^{2-r}\le e^{(2-r)w}.
\]
The strict step uses \(s_1s_2<1\) and still holds for \(r=2\), where both outside bounds are one.

Every nonzero diagonal map now has rank one and norm at least one, so (6) permits at most one.
The orthogonal sum preserves dimension and gives \(\|B'\|=\max_i\|B_i\|\le\|B\|\).
Block triangularity of the original sum gives \(\chi_{U+B}=\prod_i\chi_{U_i+B_i}=\chi_{U'+B'}\).
This retains every algebraic multiplicity, including that of zero.
If \(C<1\), every diagonal perturbation vanishes and only roots of unity remain.
The example \(B(x,y)=(y,0)\) has \(N\) singular values \(R^{-1}\) and a triangular unipotent sum with \(U=I\), confirming the scope of the rank conclusion.

### The complete parent and the two gap statements

The case \(Q_*=1\) uses the constant parent and includes \(B'=0\).
For nonconstant \(Q_*\) and nonsingular \(A'\), condition 3 of C147 v59 holds with \(r=1\), the direct sum metric and the same \(C\).
The nonzero constant coefficient required there excludes singular \(A'\).
The separate rank-one calculation applies in both cases.

In a lattice basis the traces \(b_j\) are integers, and \((U')^n=I\) makes them periodic.
In orthonormal coordinates for the invariant metric, averaging against \(\overline{\gamma(j)}\) gives \(\operatorname{tr}(B'P_\gamma)=v^*P_\gamma u=(P_\gamma v)^*P_\gamma u\).
Orthogonality and Cauchy–Schwarz bound the sum of their moduli by \(\|B'\|\), independently of the period.
Sanders's Theorem 1.1 at \(\max(1,C)\) therefore gives a bounded number \(l\) of signed cosets with repetitions allowed.
The rank-one determinant ratio has the minus sign from \(I-zA'\), and a class starting at \(a_k\) contributes \(z^{a_k+1}/(1-z^{t_k})\) after multiplication by \(z\).
Clearing every denominator occurrence gives \(V(0)=1\) and length at most \((1+l)2^l\), including the empty sum.

In \(VF_{U'}=D_*F_{A'}\), the polynomials \(F_{U'}\) and \(D_*\) have only torsion roots.
Zero eigenvalues contribute factors one, and the multiplicity at each reciprocal nonzero nontorsion eigenvalue survives exactly in \(V\).
Reversing in \(\deg V\) gives a monic parent with nonzero constant term and no extra noncyclotomic cofactor.
Its total logarithmic measure equals that of the original characteristic polynomial.
Its support is bounded by its integer coefficient length, so DS17, Theorem 2 applies to the whole parent with fixed \(K_C\).

To check the equivalence for the equality models, suppose a sequence of nonzero integer polynomials has positive measures tending to zero.
Below \(\log 2\) both nonzero endpoint coefficients after stripping zero roots have absolute value one by the root formula.
Choosing the sign to make \(g\) monic leaves a polynomial of positive degree since the measure is positive.
The factor \(g(0)\) corrects both endpoint signs of its product with its reversal.
This reciprocal polynomial has twice the original measure, which (3) preserves at any fixed \(R>1\).
Thus a failure of the unrestricted gap would also violate the model gap.
A gap for all integer polynomials applies directly to every model characteristic polynomial.
The larger root of \(z^2-kz+1\) tends to infinity independently of \(R\), so the equality construction supplies no upper bound from small expansion.

### Source scope

The selected input decisions cover the filtration and the nonsingular parent implication used here.
The correction in R1491 v1 agrees with Gra84, §1, pp. 605–610 as recorded locally.
The basis wedge determines a rational span, which suffices after saturation.
I accept San20, arXiv v5, §1, pp. 1–2 and DS17, arXiv v2, p. 2 at the statement and applicability level documented in the linked units.
I found no unresolved source issue for these uses.
I did not inspect the original articles or audit their foundational proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0942_v1.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0942_v1.md#statement) | I checked (1) through (4), the constant target, both norm regimes and the uniformity in the lattice and the dimension. |
| [Finding](#finding) | [Two shifts](../../claims/Yin_C_G0942_v1.md#det) | I checked block elimination, the sign of the rank-one term and cancellation at the poles. |
| [Finding](#finding) | [Exchanges](../../claims/Yin_C_G0942_v1.md#exchange) | I checked both sign conventions, the centered second differences and disjointness in the odd example. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0942_v1.md#target) | I checked the singular values, capacity of the intervals, coefficient signs, exceptional targets, reversal and root count. |
| [Finding](#finding) | [Composition factors](../../claims/Yin_C_G0942_v1.md#factors) | I checked integral quotients, the induced metrics, both exterior estimates and triangular factorization. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_G0942_v1.md#vol) | I checked the segment bounds, primitive kernels and the image determinant in (7). |
| [Finding](#finding) | [First and last segments](../../claims/Yin_C_G0942_v1.md#cuts) | I checked both intermediate maps, the projected wedge and the norm lower bound for every number of segments. |
| [Finding](#finding) | [Rank and characteristic polynomial](../../claims/Yin_C_G0942_v1.md#rank) | I checked both width corrections in (8), strictness at rank two and the orthogonal sum in (4). |
| [Finding](#finding) | [Complete parent](../../claims/Yin_C_G0942_v1.md#parent) | I checked the applicability of C147, the singular case, the Fourier estimate, length, multiplicities and the fixed-support gap. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0942_v1.md#limits) | I checked both directions of the gap equivalence, the quadratic family and the high-rank example. |
| [Finding](#finding) | [C926 v1 conventions](../../claims/Yin_C_G0926_v1.md#statement) | I checked the expansion, slope and quotient metric definitions. |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | I checked primitive minima, submodularity, unique nested vertices, semistable quotients and the endpoint bounds. |
| [Finding](#finding) | [C147 v59 criterion](../../claims/Yin_C_G0147_v59.md#equivalence) | I checked the implication from condition 3 to condition 1 at rank one with nonzero constant coefficient. |
| [Finding](#finding) | [C147 v59 determinant](../../claims/Yin_C_G0147_v59.md#slices) | I checked the rank-one trace expansion in the invariant metric and its validity at zero as a formal series. |
| [Finding](#finding) | [C147 v59 denominators](../../claims/Yin_C_G0147_v59.md#parent) | I checked the cyclic coset series, repeated denominators and reversal in the actual degree. |
| [Finding](#finding) | [Gra84 §1](../literature/Gra84/Yin_U001.md#gra84-u001) | I checked that the slope uses log covolume divided by rank and that the quotient uses the projected metric. |
| [Finding](#finding) | [Gra84 Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres) | I checked the finite fibres at fixed exterior lattice and the limited use of saturation in C926. |
| [Finding](#finding) | [San20 Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | I checked the integer-valued hypothesis and uniform signed coset count for the cyclic trace function. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the average on the finite cyclic group and the unweighted sum on the dual group. |
| [Finding](#finding) | [DS17 Theorem 2](../literature/DS17/Yin_U001.md#ds17-u001) | I checked isolation of zero for total logarithmic measure at fixed support and its application to the complete parent. |
| [Finding](#finding) | [R1491 v1 filtration check](Yin_R_G1491_v1.md#finding) | I compared the prior expansion and filtration checks with the specific C926 inputs used here. |
| [Finding](#finding) | [R1491 v1 source correction](Yin_R_G1491_v1.md#source-recheck) | I checked the scope of the correction about finite fibres in the printed Grayson argument. |
| [Finding](#finding) | [R1312 v1 parent check](Yin_R_G1312_v1.md#finding) | I compared the prior determinant and clearing checks with the nonsingular implication of C147 v59. |
