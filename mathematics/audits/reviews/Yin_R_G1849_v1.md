---
author: Yin
---

# Oblique projections, dual lattices and invariant symmetric forms

<a id="finding"></a>
## Independent review of C926 v43

At 2026-12-15T10:33 UTC I found the [whole claim](../../claims/Yin_C_G0926_v43.md#statement) mathematically supported at its stated scope.
This includes both conclusions in (1), the full range of the [commutator criterion](../../claims/Yin_C_G0926_v43.md#criterion), its smaller-index version, the strict bound (9) and the separate conclusion for arbitrary normal weights.
I found no unresolved mathematical premise or missing substantive attribution.
This mathematical review makes no Claim or Task decision and does not claim proof-assistant verification.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `5307B290FF622263225E6D658D64C1F9A665BF59ACA53623C6A397232A253255`.
My review covers lines 1–375 before any assessment append.
I read the assignment, applicable rules, selected Task, common contract and allocation instructions, then the candidate, necessary mathematical arguments and trace-pairing source units.
The candidate itself names earlier reviews.
I formed my first findings before consulting prior verdicts, then checked the applicable decisions, review texts and bindings, the fuller route context and the cited trace-form passages.
There was no `mathematics/erratum.md` at inspection.

### Slopes, angle costs and first returns

I checked the estimates on a general Euclidean lattice, since the argument also needs the dual and the later products of projections.
In C926 v1, saturation and discreteness of the exterior lattice give attained primitive minima.
Projecting the second subspace perpendicular to the first contracts the quotient volume, and saturating the sum only decreases its volume.
This gives submodularity of log covolume and nesting of the minimizing subspaces for increasing supporting slopes.
The polygon bounds the covolume of a rank-\(q\) sublattice below by \(e^{q\lambda_1}\) and that of a rank-\(q\) quotient by a primitive kernel above by \(e^{q\lambda_b}\).
The latter follows by subtracting the kernel ordinate from the total.
On each semistable piece these bounds give the primal and dual decomposable wedge estimates by taking the saturated plane and the quotient by its annihilator, respectively.

For the two rational flags the intersection complements give a common adapted basis.
Each upward permutation entry contributes exactly the slope jumps at the cuts it crosses.
At the exterior degree counting all upward entries, taking all of them is the unique maximizing choice.
Triangular changes cannot raise weight, so only diagonal blocks act at this maximum.
The resulting rank-one block has decomposable factors and integral entries in the original adapted lifts.
The tensor of primitive generators is primitive, so its scalar has absolute value at least one.
Orthogonal lifts preserve this block, and the wedge bounds give at least the exponential of the sum of the crossed jumps for its norm.
Every proper cut is crossed by irreducibility, giving \(\lambda_b-\lambda_1\le\mathcal E(A)\), including the one-slope case.
For a nonzero integral \(Z\), its image is torsion-free, hence its kernel is primitive.
On orthogonal quotient representatives the absolute determinant of the induced map onto its image in rank \(q\) is at most \(\|Z\|^q\).
The volume bounds thus give \(\|Z\|\ge e^{-\mathcal E(A)}\) even for an unsaturated image, exactly the use of v27 (4).

For an integral projection \(H\) the graph lift of the kernel from the orthogonal quotient has Gram matrix \(I+D^*D\) in the notation of v36.
The nonzero squared singular values of \(H\) are the eigenvalues of \(I+DD^*\).
This verifies v31 (6) and
\[
  2\Delta(H)=2\mathcal E(H)=\sum_j\log(1+t_j^2)
  \le h(H)^2=\sum_j t_j^2\le e^{2\Delta(H)}-1
\]
for the positive singular values \(t_j\) of \(D\), including the empty list.
Extending a nonzero integral endomorphism of \(HL\) by composition with \(H\) costs at most \(e^{\Delta(H)}\) in operator norm.
Consequently the norm on that summand is bounded below by \(e^{-\mathcal E(A)-\Delta(H)}\).

I checked the oblique case of v36 through the separate criterion in v35.
Setting the auxiliary output to zero recovers each expanding singular value \(1/a\) and gives auxiliary determinant \(e^{-\mathcal E(U)}\).
The feedback input \(x+z(-Dy,y)\) gives the algebraic return germ after the auxiliary output is eliminated.
The adjugate clears its denominator.
The contraction bounds exclude circle poles even for the internal response, whose radial growth is at most \((1-r^2)^{-1/2}\).
Telescoping \(GG^*\le I-CC^*\) gives mean squared Hilbert–Schmidt norm at most \(h^2\) for the perturbation \(\Phi\).
With \(t=\|\Phi\|_{\rm HS}\), deleting one row loses at most \(t\) in the exponent and inserting its replacement costs at most another \(t\).
The analytic trace has zero mean.
Absolute convergence on the full circle and \(2t\le h+t^2/h\) for \(h>0\) give the scalar cost \(2h+h^2/2\), with zero perturbation at \(h=0\).
The direct power-series maximum argument applies to every scalar matrix element.

Inversion preserves total expansion for a lattice automorphism.
Thus for \(\lambda=\mathcal E(U)+2h+h^2/2\le1/100\) the multipliers have common constant \(c=e^{-\lambda}\), and the preceding integral norm bound on the summand is at least \(c>0.99\).
The inverse transfer uses the reciprocal variable since internal input and output exchange roles.
For \(b=1-c^2\le0.02\), integration gives the squared coefficient difference bound \(4b\) in v35 (11).
Two coefficients at distinct indices stacked in a column form a contraction, so subtracting half the identity from its product with its adjoint bounds the off-diagonal block by \(1/2\).
In the convolution only earlier equal indices survive, with diagonal bound \((1-2b)^{-1}\).
The unequal-index estimate (13) is at most \((0.784+0.162/0.96)/0.98<0.99\), forcing vanishing in both orders by integrality.
The one-term identities at zero and infinity extend rationally before multiplication.
They give the mutually annihilating return projections, finitely many by directness, summing to the identity.
On level zero of a nonzero return lattice of index \(i\), earlier zeros put levels \(1,\ldots,i\) in the complementary summand.
Later zeros keep the residual at step \(i+1\) there under every forward iterate, so irreducibility kills it.
The levels span by invariance, and applying \(HU^{-j}\) at the lowest remaining level \(j\) followed by the return projections recovers its coefficients integrally.
Thus the complementary compression shifts the positive levels to zero and is nilpotent.
This uses the original metric and requires no orthogonality of the integral splitting.

### The four ranges in (1)

The rational power basis and the simple roots give the evaluation isomorphism.
Normality makes the eigenlines orthogonal in the Hermitian complexification, with equal positive weights on conjugate lines.
There is no covolume restriction.
Each root counts once, and the sum of the signed log moduli vanishes since \(P(0)=1\).
This gives (4), including the inverse powers and the adjoint, which has entries \(\bar x\) at the original indices \(x\).

In dual lattice bases the adjoints act by the transposed matrices.
In particular \(A^*\) acts invertibly and \(E^*\) acts integrally on \(L^*\).
The rational space here is \(\mathbb Q L^*\), with no identification inside \(V\) with the original field required.
For either operator \(U=A,A^*\), the characteristic polynomial of \(U^a\) has \(\alpha^a\) among its roots and degree \(d\).
It equals the minimal polynomial by the power hypothesis.
Adjunction preserves rank and Hilbert–Schmidt norm, and complementation preserves \(\|H\|_{\rm HS}^2-\operatorname{rank}H\) by \(\operatorname{tr}H=\operatorname{rank}H\).
All four applications have \(\lambda\le0.0030005\).

A nonzero return vector \(v\) and its iterate \(U^{i+1}v\) lie in the same range.
Its rational forward span is full, so a zero coordinate, which would stay zero on that span and its complexification, is impossible.
With \(z_x=x\) or \(\bar x\) respectively, the determinant \(v_xv_y(z_y^{i+1}-z_x^{i+1})\) is nonzero even for conjugate indices.
The four surjections follow, with possibly different return times.
The orthogonal complements of \(\ker E^*\) and \(\operatorname{im}E^*\) are \(\operatorname{im}E\) and \(\ker E\), respectively.
Testing a vector supported on the pair against the two coordinate preimages in the appropriate dual range kills both weighted coordinates.
This proves the support assertion without a diagonal similarity or any invariant form.

### Mixed commutators and the number of summands

Assume \(k(\mu+h^2)\le10^{-6}\) and put \(n=2k\).
The block form gives \(\|2E-I\|\le1+2h\).
Replacing both maps by their involutions multiplies the commutator by four.
For \(|j|<n\) the two powers cost at most \(e^{4k\mu}\), so (5) with \(\|2X-I\|\le1.9\) is bounded by
\[
  \tfrac12(1.002)(1.9)e^{4\cdot10^{-6}}<0.96<e^{-\mu}.
\]
Thus under this norm bound every integral commutator in the window vanishes.
For \(X=E\) the bound holds and \(AL=L\) gives integrality, hence pairwise commutation of the \(E_i\).
The \(F_i\) commute by adjunction since \(A^\sharp=A^{-1}\).

Extend the conjugate notation to negative indices.
Symmetry of \(B\) gives \(F^\sharp=E\), and adjunction reverses products, so
\[
 [E,F_j]^\sharp=[E_j,F],\qquad
 A^{-j}[E_j,F]A^j=[E,F_{-j}],\qquad
 [E_i,F_l]=A^i[E,F_{l-i}]A^{-i}.
\]
Consequently vanishing for \(0\le j<n\) would give every mixed commutation for \(0\le i,l<n\), including equal indices.
This deduction needs neither a norm bound on \(F\) nor rationality of \(B\).

The commuting integral factors give \(P_uP_v=0\) for distinct words of equal length and \(\sum_uP_u=I\) at each length.
The two shorter windows are translates, and the longer one refines both.
Equality of the counts at successive lengths would identify both shorter decompositions with the refinement, since every nonzero summand must have a nonzero child.
A positive power of \(A\) would then fix each member of a nontrivial rational decomposition.
This contradicts power irreducibility, so \(p_1=2\) gives \(p_n\ge2k+1\).
For \(2k\ge d\) this already exceeds the dimension.

Every surviving word gives a proper nonzero integral projection since it refines the initial splitting.
Both initial projections have equal angle cost.
Telescoping leaves \(n-1\) copies of \(A\) and the final \(A^{-(n-1)}\).
Exterior submultiplicativity including degree zero gives
\[
 \Delta(P_u)\le n h^2/2+2(n-1)\mu
 \le k h^2+4k\mu\le4\cdot10^{-6}.
\]
Hence \(h(P_u)^2\le e^{8\cdot10^{-6}}-1<9\cdot10^{-6}\).
As \(k\ge1\), the return parameter for \(P_u\) is less than \(10^{-6}+0.006+4.5\cdot10^{-6}<1/100\).
This bound is uniform even when \(k\) varies.

### The real decomposition and the contradiction

Under the assumed mixed commutations the real projections \(Q_{uv}\) sum to the identity and annihilate one another for different ordered pairs.
The equality \(Q_{uv}^\sharp=Q_{vu}\) makes \(V_{vu}\) the only possible partner of \(V_{uv}\).
Nondegeneracy on the whole space makes this pairing perfect, including on each diagonal block.
For each nonzero unordered off-diagonal pair the two isotropic spaces give a negative vector by subtracting vectors paired to one.
Each diagonal block failing positive definiteness also contributes a negative vector by nondegeneracy.
These choices are mutually orthogonal for \(B\), so there are at most \(k\) such blocks or pairs and at most \(2k\) involved indices.

For an omitted index \(u\), both row and column sums reduce to \(Q_{uu}\).
Thus \(Q=P_u=P_u^\sharp\) has nonzero positive definite image.
It is the original integral word projection even though the finer real projections need not be rational.
Its kernel contains a negative vector because \(k\ge1\).
On that kernel \(D_0=(I-Q)A\) satisfies
\[
 B(D_0y,D_0y)=B(y,y)-B(QAy,QAy)\le B(y,y).
\]
Every iterate of the chosen vector therefore has strictly negative square, contradicting nilpotence of this very compression by v36 and (7).
This proves (2).
Under the extra norm bound each nonzero commutator in the window fails to preserve \(L\) by (5), which precludes \(FL\subseteq L\) and proves the incompatibility in (3).
Negating the form leaves the adjoint unchanged and exchanges the indices, so the entire argument applies with the smaller index.

### The trace pairings and arbitrary real weights

Reciprocity and irreducibility give the field involution \(\iota\) by evaluation at \(\alpha^{-1}\), which generates the same field.
Applying it inside the trace gives symmetry for \(\iota(\xi)=\xi\), and \(\alpha\iota(\alpha)=1\) gives invariance.
In evaluation coordinates the trace sums all embeddings.
For \(\tau x=1/\bar x\), the map \(J\) respects conjugate coordinates and \(\overline{v_{\tau x}}=v_{x^{-1}}\) on \(V\).
Thus the conjugated numerator in \(J\) gives exactly \(g(u,Jv)=B_\xi(u,v)\).
Since \(\xi_{\tau x}=\overline{\xi_x}\), the coefficient of \(J^2\) is \(|\xi_x|^2/(w_xw_{x^{-1}})=1\).
Symmetry gives self-adjointness, hence orthogonality.
The choice \(w_x=|\xi_x|\) indeed satisfies (8).

Complexifying a real eigenspace preserves its dimension over the new scalar field.
Each of the \(s\) two-element orbits of \(\tau\) contributes one eigenvalue of each sign since the block has trace zero and squares to the identity.
In particular a nonreal quartet off the circle gives two negative dimensions.
At a fixed point \(\xi_x\) is real and \(w_x=|\xi_x|\), so a negative unit-circle pair contributes both negative dimensions.
This gives \(k_\xi\) exactly, with \(s\ge1\) by positive measure and \(s\le d/2\) by reciprocity.
For Salem root shape and positive signs on the circle the smaller index is one.

The rational nonsingular trace and \(B_\xi\) matrices put both dual lattices in \(K\).
The bijection \(v\mapsto\xi\iota(v)\) takes the \(B_\xi\)-dual onto \(L^\vee\).
For an invertible fractional ideal, \(\mathcal O_K L=L\) gives \(z\in L^\vee\) exactly when \(zL\subseteq\mathcal O_K^\vee\).
Thus \(L^\vee=\mathcal O_K^\vee L^{-1}\), and self-duality is equivalent to \(L\iota(L)(\xi)=\mathcal O_K^\vee\).
No such ideal structure is required for the dual equality on a general lattice.
If \(L\) is self-dual for \(B_\xi\), then \(B_\xi(u,Fv)=B_\xi(Eu,v)\) for \(u,v\in L\) forces \(Fv\in L\).
Also \(E^*J=JF\), so \(F=JE^*J\) and \(\|2F-I\|=\|2E-I\|\le1.002\).
The smaller-index version of (3) therefore forces \(r_\xi(\mu+h^2)>10^{-6}\), including the exclusion of equality in the metric measuring \(h\).

For arbitrary normal weights the positive \(b_x=\sqrt{w_xw_{x^{-1}}}\) have both symmetries, giving a real symmetric invariant form and the same orthogonal involution calculation.
All fixed points now have positive sign, so the negative index is \(s\).
Under \(s(\mu+h^2)\le10^{-6}\), (2) and (5) force a nonzero commutator failing to preserve \(L\) at some \(0\le j<2s\).
If \(JE^*J\) preserved \(L\), every such commutator would preserve it.
This calculation supplies no trace multiplier or unimodularity on \(L\).

### Source checks, earlier evidence and limits

I visually checked the retained author copies against the source units.
Gross, preprint pp. 4–5, uses inversion on the generator, unramified polynomials, roots on the circle or positive real axis and a signature congruence.
Equations (1.8)–(1.9) give the ideal equation and pairing there.
Gross and McMullen, 1 January 2002, §4, printed pp. 10–12, give the fractional ideal hypothesis and dual calculation in Theorem 4.1 and the unit-circle sign in Theorem 4.2.
The factor two on a real plane agrees with counting both embeddings.
These passages supply attribution for the formulas proved locally.
I relied on no existence, evenness or classification assertion and did not audit the papers in full.

The prefixes through lines 464, 437, 418, 391 and 304 of C926 v27, v31, v35, v36 and v42 respectively match the candidate digests in R1807, R1827, R1834, R1835 and R1846.
The prefix through line 239 of C910 v16 matches R1668.
I checked the needed present passages of C926 v1, v10 and v11 directly, since I did not establish prefix identity with R1491, R1620 and R1621.
I used R1491's corrected reading of Grayson's finite-to-one assertion and the recorded source checks in R1827 and R1835 at their stated scopes.
The Fourier qualifications in R1835 do not affect the absolutely convergent full-circle calculation.
The comparison with v11 concerns a pairing without \(\iota\).
The v42 comparison concerns the former similarity hypothesis and propagation argument only.
No earlier verdict covers the new dual or signature arguments.

The full integral action determines \(P\) by its characteristic polynomial.
Inversion has no fixed root, since either sign of one would force degree one and zero measure.
Thus \(d\) is even and the last column in the rational power basis detects every reciprocal coefficient pair and the middle coefficient, giving rank \(d/2\).
This does not require the power basis to be a lattice basis.

Negating uniform exclusion in this class requires actual admissible data with \(0<\mu<\epsilon\) and \(h(E)<\epsilon\) for every \(\epsilon>0\), equivalently a sequence with both parameters tending to zero.
The angle inequalities give the same vanishing condition for \(\Delta(E)\), and the order version additionally fixes \(L=\mathbb Z[\alpha]\).
Such a sequence would itself rule out the uniform Mahler gap.
Failure of the dual equality, weight condition or index bound supplies no such sequence.
The argument does not infer a diagonal similarity from (1) or commutation for permuted eigenvalues from (2).
Both a general exclusion of small oblique splittings and a way to produce a first such splitting on a subsequence of every hypothetical shrinking family remain open.
It settles neither alternative of the unrestricted common contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v43 statement](../../claims/Yin_C_G0926_v43.md#statement) | All standing hypotheses, every invariant full lattice and normal metric, the two ranges and both assertions in (1). |
| [Finding](#finding) | [C926 v43 criterion](../../claims/Yin_C_G0926_v43.md#criterion) | Every real invariant symmetric form of the stated signature, (2)–(3), both endpoints, the norm condition and smaller index. |
| [Finding](#finding) | [C926 v43 dual argument](../../claims/Yin_C_G0926_v43.md#proof) | Evaluation, (4), the two rational spaces, transposed actions, four returns, determinants and orthogonal complements. |
| [Finding](#finding) | [C926 v43 commutators](../../claims/Yin_C_G0926_v43.md#commutation) | Volume estimate, (5), integral vanishing, nonintegrality, adjoint reversal and the signed difference of indices. |
| [Finding](#finding) | [C926 v43 words](../../claims/Yin_C_G0926_v43.md#words) | Integral products, refinement of both windows, growth (6), the dimension obstruction, telescoping and (7). |
| [Finding](#finding) | [C926 v43 signature](../../claims/Yin_C_G0926_v43.md#signature) | Real joint idempotents, perfect pairings, negative directions, the isolated integral summand and nilpotence contradiction. |
| [Finding](#finding) | [C926 v43 trace forms](../../claims/Yin_C_G0926_v43.md#trace) | Involution, (8), multiplicities, both indices, Salem case, adjoint norm, unimodularity and (9). |
| [Finding](#finding) | [C926 v43 dual condition](../../claims/Yin_C_G0926_v43.md#dual-condition) | Rationality of the duals, exact lattice equality and the invertible fractional ideal case. |
| [Finding](#finding) | [C926 v43 real form](../../claims/Yin_C_G0926_v43.md#real-form) | All normal weights, symmetric coefficients, index, range of exponents and failure of lattice preservation. |
| [Finding](#finding) | [C926 v43 sources](../../claims/Yin_C_G0926_v43.md#sources) | Project deductions, earlier interfaces, edition and passage matches, comparisons and limits of reliance. |
| [Finding](#finding) | [C926 v43 limits](../../claims/Yin_C_G0926_v43.md#scope) | Full polynomial recovery, exact negation of uniform exclusion, restrictions on the trace test and unresolved Task alternatives. |
| [Finding](#finding) | [C926 v36 obliqueness](../../claims/Yin_C_G0926_v36.md#statement) | Block decomposition, Hilbert–Schmidt cost, transfer germ and complementary projection. |
| [Finding](#finding) | [C926 v36 lattice](../../claims/Yin_C_G0926_v36.md#lattice) | Angle inequalities and the irreducible case of (2)–(3) for arbitrary lattices, both orders and the word projections. |
| [Finding](#finding) | [C926 v36 contraction](../../claims/Yin_C_G0926_v36.md#enlargement) | Auxiliary determinant, exclusion of boundary poles and integrated bound (5). |
| [Finding](#finding) | [C926 v36 feedback](../../claims/Yin_C_G0926_v36.md#feedback) | Oblique input and output signs, germ and adjugate continuation. |
| [Finding](#finding) | [C926 v36 determinant](../../claims/Yin_C_G0926_v36.md#rows) | Unitary row choice, cofactor identity and the two linear losses in (7). |
| [Finding](#finding) | [C926 v36 scalar factor](../../claims/Yin_C_G0926_v36.md#multiplier) | Full-circle coefficients, mean bound, zero angle, normalization, maximum argument and equality of complementary costs. |
| [Finding](#finding) | [C926 v36 criterion](../../claims/Yin_C_G0926_v36.md#criterion) | Common scalar constant, summand norm threshold, first returns and nilpotence of the complementary block. |
| [Finding](#finding) | [C926 v36 attribution](../../claims/Yin_C_G0926_v36.md#sources) | Locally justified analytic steps and the scope of the earlier source checks. |
| [Finding](#finding) | [C926 v35 notation](../../claims/Yin_C_G0926_v35.md#statement) | Transfer coefficients and conclusions (2)–(3) used under the separate algebraic criterion. |
| [Finding](#finding) | [C926 v35 algebraic criterion](../../claims/Yin_C_G0926_v35.md#criterion) | Nonorthogonal direct sum with the first pair of bounds on the scalar constant and integral norm. |
| [Finding](#finding) | [C926 v35 inverse](../../claims/Yin_C_G0926_v35.md#inverse) | Reciprocal variable, both orders, circle product, coefficient difference and column estimate. |
| [Finding](#finding) | [C926 v35 induction](../../claims/Yin_C_G0926_v35.md#induction) | Unequal-index threshold, both product orders, rational identities, finite support and integral projections. |
| [Finding](#finding) | [C926 v35 levels](../../claims/Yin_C_G0926_v35.md#tower) | Irreducibility, vanishing residual, return at step \(i+1\), integral directness and nilpotent compression. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Degree zero, total singular expansion, inequality (1) and the irreducible normal bound (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, polygon, extremal slope bounds and decomposable wedges. |
| [Finding](#finding) | [C926 v1 cuts](../../claims/Yin_C_G0926_v1.md#crossings) | Common basis, all crossed jumps, integral extremal component and orthogonal lifts. |
| [Finding](#finding) | [C926 v27 integral maps](../../claims/Yin_C_G0926_v27.md#integrality) | Rank and quotient-volume proof of (4) and its use for an arbitrary full invariant lattice. |
| [Finding](#finding) | [C926 v31 angle](../../claims/Yin_C_G0926_v31.md#angle-cost) | Covolume ratio for the two integral summands and symmetry. |
| [Finding](#finding) | [C926 v31 graph](../../claims/Yin_C_G0926_v31.md#metric) | Graph lift, singular values and exact identity (6) only. |
| [Finding](#finding) | [C926 v31 companion](../../claims/Yin_C_G0926_v31.md#companion) | Original order, metric and power-degree hypotheses for the comparison. |
| [Finding](#finding) | [C926 v31 translation](../../claims/Yin_C_G0926_v31.md#window) | Rational products, shift of consecutive windows and impossibility of a nontrivial permuted decomposition. |
| [Finding](#finding) | [C926 v31 exclusion](../../claims/Yin_C_G0926_v31.md#scope) | Small-angle quantifiers and separate requirement to produce a splitting. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#trace) | Hermitian complexification, normality and paired rescalings without a covolume normalization here. |
| [Finding](#finding) | [C926 v11 pairing](../../claims/Yin_C_G0926_v11.md#paired-metric) | Absolute weights for a trace pairing without the field involution, comparison only. |
| [Finding](#finding) | [C926 v42 hypotheses](../../claims/Yin_C_G0926_v42.md#statement) | Original invariant-lattice scope and threshold for comparison only. |
| [Finding](#finding) | [C926 v42 similarity](../../claims/Yin_C_G0926_v42.md#adjoint) | Unweighted adjoint and the two diagonal relations, neither assumed here. |
| [Finding](#finding) | [C926 v42 two coordinates](../../claims/Yin_C_G0926_v42.md#return-pairs) | Earlier surjectivity and use of similarity for support exclusion (4). |
| [Finding](#finding) | [C926 v42 propagation](../../claims/Yin_C_G0926_v42.md#normal-closure) | Dependence of the permuted-diagonal argument on similarity, comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal convention, even degree and power preservation. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rational affine rank of the full column. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective and authority for context. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted measure question and completion limits only. |
| [Finding](#finding) | [Participation](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Adoption of the exact common contract. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selected full contract, for scope only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain, total logarithmic measure and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement and scope of the splitting question. |
| [Finding](#finding) | [Lattice route](../../strategies/Yin_S_G0016.md#threshold) | 15 December 2026 comparison with the similarity test and the missing first splitting only. |
| [Finding](#finding) | [Gro02 edition](../literature/Gro02/readme.md#coxeter-half-lattice-selected-inspection) | Identity and pagination of the author preprint. |
| [Finding](#finding) | [Gro02 inspection](../literature/Gro02/Yin_U001.md#gro02-u001) | Scope of the additional visual source reading. |
| [Finding](#finding) | [Gro02 multiplier](../literature/Gro02/Yin_U001.md#trace-multiplier-interface) | Involution, fractional ideal equation, positivity convention and trace formula. |
| [Finding](#finding) | [Gross preprint](../../literature/pdf/Gro02.pdf#page=4) | Title page and pp. 4–5, setting of §1 and equations (1.8)–(1.9) on p. 5, checked visually. |
| [Finding](#finding) | [GM02 edition](../literature/GM02/readme.md#author-copy) | Author copy dated 1 January 2002 and printed to PDF page correspondence. |
| [Finding](#finding) | [GM02 inspection](../literature/GM02/Yin_U001.md#gm02-u001) | Edition and scope of the selected source reading. |
| [Finding](#finding) | [GM02 pairing](../literature/GM02/Yin_U001.md#ideal-trace-pairing) | Involution, trace dual, ideal hypothesis, unit-circle signs and Salem specialization. |
| [Finding](#finding) | [GM02 terminology](../literature/GM02/Yin_U001.md#unramified-reciprocal) | Unramified endpoint convention only, outside the hypotheses of v43. |
| [Finding](#finding) | [GM02 comparison](../literature/GM02/Yin_U001.md#unimodular-realization) | Scope of the separate existence result, unused in v43. |
| [Finding](#finding) | [Gross and McMullen, Theorem 4.1](../../literature/pdf/GM02--author-2002.pdf#page=11) | Title page and printed pp. 10–11, PDF pp. 11–12, fractional ideal, (4.1)–(4.2) and dual calculation, checked visually. |
| [Finding](#finding) | [Gross and McMullen, Theorem 4.2](../../literature/pdf/GM02--author-2002.pdf#page=12) | Printed pp. 11–12, PDF pp. 12–13, invariance and sign on the real two-plane, checked visually. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Slope sign, lower polygon and orthogonal quotient metric from the recorded inspection. |
| [Finding](#finding) | [Gra84 finiteness](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15, saturation and index in the recorded source correction. |
| [Finding](#finding) | [C926 v1 assessment](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selection of the crossing proof and both R1491 findings. |
| [Finding](#finding) | [C926 v10 assessment](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Earlier review selection for the coordinate convention. |
| [Finding](#finding) | [C926 v11 assessment](../../claims/Yin_C_G0926_v11.md#decision-finite-fourier-controls) | Earlier review selection for the trace comparison. |
| [Finding](#finding) | [C926 v27 assessment](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Selection of R1807 for the integral-map argument. |
| [Finding](#finding) | [C926 v31 assessment](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Selection of the graph and window arguments and R1827. |
| [Finding](#finding) | [C926 v35 assessment](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Selection of R1834 for the criterion and integral levels. |
| [Finding](#finding) | [C926 v36 assessment](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Selection of the oblique argument, criterion, source limits and R1835. |
| [Finding](#finding) | [C926 v42 assessment](../../claims/Yin_C_G0926_v42.md#decision-orthogonal-exclusion) | Review selection for the earlier conditional support calculation. |
| [Finding](#finding) | [C910 v16 assessment](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of R1668 for the observation comparison. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent filtration and crossing checks and common basis attribution, subject to the source correction. |
| [Finding](#finding) | [R1491 source recheck](Yin_R_G1491_v1.md#source-recheck) | Superseding reading of Grayson, printed p. 608, Lemma 1.15 only. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent review of the rank and volume argument in v27 (4). |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent graph identity, translation, scope of uniform exclusion and relevant source checks. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent review of the separate criterion, inverse identities, induction and integral levels. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Independent oblique multiplier and irreducible lattice checks, including the limits of the Fourier references. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Comparison of the earlier normal-coordinate convention only. |
| [Finding](#finding) | [R1621](Yin_R_G1621_v1.md#finding) | Comparison of the earlier trace pairing and metric only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the reciprocal observation space and full rank. |
| [Finding](#finding) | [R1846](Yin_R_G1846_v1.md#finding) | Independent v42 review at its own similarity and support hypotheses only. |
