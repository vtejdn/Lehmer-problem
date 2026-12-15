---
author: Yin
---

# Independent review of the exclusion of orthogonal integral splittings in C926 v42

<a id="finding"></a>
## Whole-proof finding for C926 v42

At 2026-12-15T10:16 UTC I found the [whole claim](../../claims/Yin_C_G0926_v42.md#statement) mathematically supported, including the stronger exclusion (2), its implication for (1) and the uniform threshold.
For every monic irreducible reciprocal integer polynomial in the statement whose root retains its degree under every positive power, one absolute \(\mu_*>0\) works whenever \(0<\mu<\mu_*\).
On every full \(A\)-invariant lattice and in every Euclidean metric making \(A\) normal, a nontrivial integral idempotent with \(h(E)\le10^{-3}\) satisfies
\[
 E^\dagger\notin\{WEW^{-1},W(I-E)W^{-1}\}
 \qquad\text{for every invertible complex diagonal }W.
\]
In particular there is no nontrivial orthogonal integral splitting.
I found no unresolved premise at this scope.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `5C6E2C4DA30C4DF20B6615D941B2666C2B5D33ECD0041975519737F72142E6A1`.
This finding covers lines 1–304 before any assessment append.

I read the assignment, applicable rules, selected Task, joint contract and allocation instructions, then the candidate and the necessary mathematical inputs.
The candidate identifies earlier review locators.
I formed my first findings before consulting prior mathematical verdicts, then checked the earlier decisions, review texts, bindings and source evidence and compared the full allocation context.
There was no project erratum file.
This is a mathematical review of the fixed input, with no formal verification, adoption or Task completion decision.

### Metrics, lattices and return pairs

Reciprocity and monicity give constant coefficient one and \(\alpha^{-1}\in\mathbb Z[\alpha]\).
This proves invariance in both directions for every full fractional ideal of that order, with no invertibility assumption on the ideal.
The argument needs only a full lattice in \(K\) with \(AL=L\).
The characteristic polynomial is \(P\) since the rational power basis is cyclic.
Every lattice endomorphism is rational in that basis, even if its entries there have denominators.

For each real Euclidean metric making \(A\) normal, the complexification has a Hermitian metric and mutually orthogonal eigenlines for the distinct roots.
Indeed \(A-xI\) and its adjoint have equal norms on each vector by normality, so the \(x\)-eigenline is also the \(\bar x\)-eigenline of the adjoint.
In unweighted embedding coordinates the Gram matrix is positive diagonal, with equal weights on conjugate lines and no covolume constraint.
Singular values count every root once, giving \(\mathcal E(A)=\mu\) and \(\|A^{\pm1}\|\le e^\mu\) since the signed logarithms sum to zero.
For an orthogonal integral sum the projection along the other summand preserves \(L\), has \(h=0\) and satisfies \(E^\dagger W=WE\) for this Gram matrix.
The proof of (2) permits any invertible complex diagonal \(W\), independently of the metric used for \(h\), and also allows the complementary idempotent on the right.

With \(E\) written in its range and orthogonal complement as in v36, the off-diagonal block \(D\) has Hilbert–Schmidt norm \(h\).
Expanding the squared norm and using \(\operatorname{tr}E=\operatorname{rank}E\) gives the same cost for \(I-E\).
Both integral ranges are the intersections with their rational spans by idempotence.
At \(0<\mu\le10^{-3}\) and \(0\le h\le10^{-3}\) the v36 parameter is
\[
 \lambda=\mu+2h+h^2/2\le0.0030005<1/100.
\]
I checked the irreducible case in both orders.
In v36 the auxiliary contraction has determinant \(e^{-\mathcal E(A)}\) on the auxiliary block.
The feedback equation clears the transfer denominator by the adjugate.
For the feedback term \(\Phi\) in v36 put \(t=\|\Phi\|_{\rm HS}\) on the circle.
Replacing one row costs at most \(2t\) in the exponent, with mean square of \(t\) at most \(h^2\) by telescoping.
The analytic trace has zero mean and \(2t\le h+t^2/h\) for \(h>0\), with zero perturbation at \(h=0\).
Thus the two multipliers have the common constant \(e^{-\lambda}\), since inversion preserves total expansion here.
The graph volume gives \(2\Delta(E)=\log\det(I+D^*D)\le h^2\).
Extending a nonzero integral summand endomorphism by its projection costs at most a factor \(e^{\Delta(E)}\) in norm.
The lattice bound below therefore gives a lower bound \(e^{-\mu-\Delta(E)}\ge e^{-\lambda}>0.99\) for its norm on either summand.

This verifies the separate algebraic criterion of v35.
With \(1-e^{-2\lambda}\le1/50\) its off-diagonal product bound (13) is strictly below \(0.99\), so integrality gives vanishing in both orders.
The rational inverse identities then give finitely many return idempotents summing to the identity.
On a nonzero return lattice the later zero coefficients keep the residual in the other summand under every forward iterate, so irreducibility kills it.
Thus each rational range contains \(v,\alpha^a v\) with \(0\ne v\in L\) and \(a=i+1\ge1\), possibly different for the two ranges.
No irreducibility of a return map is needed.

At distinct embeddings \(x,y\) the determinant \(v_xv_y(y^a-x^a)\) is nonzero by injectivity and degree preservation for every positive power.
Each range therefore projects onto every coordinate pair and hence every single coordinate.
Its unweighted orthogonal complement contains no nonzero vector supported on at most two coordinates.
The ranges of \(E^\dagger,I-E^\dagger\) are the complements of the original kernel and image respectively.
Either similarity in (2) sends the original ranges to these two spaces in some order, preserving exact support.
This verifies (4) under the assumed similarity.

### The commutators and complex conjugation

In v1 the first slope bounds sublattice log volumes per rank from below and the last bounds primitive quotient log volumes per rank from above.
The crossing estimate counts all positive slope increases in one exterior power.
Only the diagonal blocks of the triangular changes survive at maximal increase, preserving the integral rank-one component under passage to orthogonal representatives.
Its primitive decomposable factors and their duals give the required lower bound on the norm.
Every proper cut is crossed by irreducibility, so the extreme slopes differ by at most \(\mu\), also for a single slope.
For a nonzero lattice endomorphism \(Z\) of rank \(q\), the kernel is primitive by torsion-freeness of the image.
The ratio of image volume to quotient volume lies between \(e^{-q\mu}\) and \(\|Z\|^q\) by using orthogonal representatives for the induced isomorphism.
This checks the use of v27 (4) for arbitrary \(L\), including nonsaturated images.

The involution \(2E-I\) has norm at most \(1+2h\) by comparison with the reflection in the range.
The two commutator terms and the factor \(1/4\) give the bound
\[
 \tfrac12(1+2h)^2e^{2a\mu}\le\tfrac12(1.002)^2 e^{0.072}<0.54<e^{-\mu}
 \qquad(1\le a\le36).
\]
Since \(A^{-1}\) preserves \(L\), the commutator in (5) is integral and vanishes.
Neither (3) nor (5) uses the diagonal similarity.

At fixed \(a\), conjugating the rational power-basis matrix into the embedding basis gives \(g(E_{xy})=E_{gx,gy}\).
Applying \(g\) to the commutation equation and relabeling indices replaces \(\pi\) by \(g\pi g^{-1}\).
Taking the conjugate transpose reverses the order and gives the diagonal \(D_{c\pi}\) with exponents \(-a,a\) around \(E^\dagger\).
Conjugation by \(W^{-1}\) cancels \(W\) because it commutes with the diagonals.
Complementing both arguments preserves their commutator.
Conjugating by \(D_{c\pi}^a\) and reversing the arguments therefore gives the equation at \(c\pi\).
Conjugate first by \(g^{-1}\) on permutations, multiply on the left by \(c\), then conjugate by \(g\).
This gives left multiplication by \(gcg^{-1}\), so starting at the identity gives all of \(H\), since the generators are involutions or the identity.
This reasoning never applies a field automorphism to \(W\).

### The alternating groups and independence of the ratios

The degree hypothesis makes every torsion-quotient class a singleton, so the compressed root and degree in C345 are \(\alpha,d\).
A torsion product forces the second root to equal the first root's inverse by applying the same test to that inverse.
Irreducibility and positive measure exclude \(1,-1\).
Thus \(w=2\), the number of labels is \(d/2\), and v270 applies with \(M=1\) without minimality of the measure or a signature restriction.

I checked the following inputs to the independent action on separate blocks.
For two distinct labels in a block of size \(b\), equality of positive heights would force the exponents in a dependence to agree in absolute value, identifying the labels.
The roots are therefore independent.
The first image fixes the translated block, so the absolute joint degree is at most \(2db\) and at most \(d^2\).
At height \(\mu/d\), AD99 Theorem 1.6 gives the exponent \(2(3(3!)^2-2)=212\) and \(b\gg d/\log^{212}(3d)\).
This holds for every nonsingleton block.
The faithful finite lattice image modulo three gives rank \(\gg\sqrt{\log d}\).
For \(k\) independent roots over this block the relative joint degree over \(\mathbb Q^{\rm ab}\) is at most \(2^k u\) times the induced group order, where \(u=d/(2b)\) counts the translates.
With \(k\) the integer part of a sufficiently small positive constant times \(\sqrt{\log\log(16d)/\log(2+\log\log(16d))}\), both \(\log c_2(k)\) and \(\kappa_2(k)\) in Del09 Theorem 1.6 are at most \((\log d)^{1/3}\) eventually.
An order at most \(d^{k/2}\) would cost at most \((3k/4)\log d\) in log degree plus \(o(k\log d)\) from these constants, short of \(k\log(d/\mu)\).
This verifies uniform superpolynomial growth for the primitive reduction.

The ordinary pair and affine exclusions of v266–v267 give the sparse graph and radical restrictions of v268.
The simple-factor argument and the bounded-base alternative leave the natural alternating or symmetric actions and the classical subspace cases.
R562 v270 checks the interface to v269 and leaves its exclusion proof to separate review.
I checked R562 v269 and the matching argument for individual subspaces, nested and complementary linear pairs, both types of symplectic refinement in even characteristic and the odd orthogonal model.
For natural dimension \(n\) and module field size \(Q\), the weaker faithful degree bound \(Q^{n/4}\) holds also in the unitary case.
A bounded \(n\) would bound the ratio of log order to log degree, so \(n\to\infty\) along any putative countersequence.
The index \(e\) of the simple socle is \(O(n\log(2Q))\), hence \(eQ^2=b^{o(1)}\).
For \(j=3,4\) the orbit bounds in v269 (1) would then give \(\mu^j\gg_j d/(e(Q^2+Q+1)\log^{K_j}(3d))\), impossible uniformly at bounded measure.
In the large-subspace cases the orbit counts bound \(\log |H_{\rm loc}|/\log b\) for the induced group \(H_{\rm loc}\).
These alternatives concern the actual permutation representation.

Two competing minimal block systems would have \(bb'\le d/2\), violating the size bound.
Thus \(u\ll\log^{212}(3d)\), and eventually \(b=d/(2u)\ge30\) and \(b>u+2\).
The block kernel projects with index at most \(u!<b!/2\) on each block, so its derived subgroup projects onto every \(A_b\).
The subdirect decomposition and the identification of natural point stabilizers for \(b\ge9\) rule out diagonal links, since equal stabilizers would give a block of size between two and \(u\).
The product of the separate factors is minimal normal by simplicity and transitivity, and its trivial centralizer gives uniqueness, including \(u=1\).

I checked the distinct rank input of v270 as well.
Subset transitivity gives independence of every basis-sized subset within one block, and complementary projection gives the dual assertion on relations.
An intermediate rank from two through \(b-2\) would give a projective frame of size at most \(b/2+1\) fixed pointwise by a lift of a three-cycle on the remaining letters, impossible since the latter moves distinct projective points.
The eventual derived subgroup above one alternating factor still surjects and fixes roots outside the block because their sign group is abelian.
In the signed coordinate space each invariant vector has constant absolute value across the block and the invariant subspace has dimension at most one.
A nonzero internal relation line is fixed by perfectness, exhausting this space, so averaging gives zero invariants in the quotient in that case.
With no internal relation the column map is injective.
In either case a global relation restricts on each block to a vector of constant absolute value, because the other blocks contribute a fixed vector.
Omission of one label in every block forces the relation to vanish.
This gives independence for any representatives of at most four distinct labels, also across blocks.

### Moved sets and the real-root estimate

If \(c\) moves a label, the image of \(H\) is nontrivial and normal in the finite label group, hence contains its unique minimal nontrivial normal subgroup.
A lift in \(H\) of a single supported three-cycle can only flip pairs elsewhere.
Its square kills those flips and still moves all six roots above the triple.

Otherwise every nonreal root has modulus one and positive measure forces a real pair.
For \(u_x=x/\max(1,|x|)^2\) and \(b_j=\sum_x u_x^j\), the reflected distance comparison and damping in v18 give
\[
 \sum_{j\ge1}e^{-j/d}|b_j|^2/j
 \le d\log(2d)+2(d-1)\mu+(d-1)/2.
\]
Indeed the \(d\) diagonal factors are at least \(1-e^{-1/d}\ge1/(2d)\).
The off-diagonal ordered distances give the absolute nonzero integral discriminant, and each radial weight occurs \(2(d-1)\) times.
This uses (4) of v18 at \(1/d\), independently of its lower bound or the depth range of its (2).

At \(s=d^{-1/2}\) all geometric series in (7) converge absolutely since \(|u_x|\le1\).
Each real part is nonnegative by the disk formula.
For the even indices, Cauchy–Schwarz pairs \(e^{-j/d}b_{2j}/\sqrt{2j}\) with \(\sqrt{2j}e^{-(s-1/d)j}\).
The second squared norm is \(O(d)\) since \(s-1/d\ge s/2\) for \(d\ge4\).
This gives (7) uniformly.
At most \(2\mu/s\) roots have absolute log modulus above \(s\).
For every other real root, \(e^{-s}u_x^2\ge e^{-3s}\) gives a contribution at least \(1/(1-e^{-3s})\ge1/(3s)\).
The real root count is \(O(\sqrt{d\log(2d)})\), whose ratio to \(b\) is \(O(\log^{212+1/2}(3d)/\sqrt d)=o(1)\).

A block containing a real pair therefore contains both types.
Conjugating \(c\) by a lift of a three-cycle on a mixed triple permutes its flip positions independently of signs in the lift.
The symmetric difference on that triple has size two and is empty elsewhere.
Thus \(cgcg^{-1}\in H\) moves exactly four roots.
Parity adjustment on two unused labels and transitivity on blocks give any requested pair of labels in any block by normality.
In both cases the same support size works throughout.

### Two differences and the final support calculation

Surjectivity on each pair means the corresponding two rows of \(E\) have rank two.
If \(E\) were block diagonal by inverse pairs, every block would be an invertible idempotent and \(E=I\).
For an occupied position \(x,y\) on different labels, the squares of lifts of three-cycles in the block of \(\lambda(y)\) avoiding \(\lambda(x)\) fix \(x\) and act transitively on the available labels.
Galois covariance therefore supplies an occupied column above each such label, with no choice of its sign required.
A moved set \(S\) through \(x\) and three further sets \(T_j\) in the target block can all be disjoint even in the same block, since at most twelve labels are needed.
Each \(T_j\) supplies \(z_j\) with \(E_{xz_j}\ne0\).

For disjoint supports, the diagonal changes for \(\sigma\tau\) add in each of the two powers separately.
In the mixed difference of the four commutators only the two products of changes with \(E\) between them survive.
The coefficient of \(u^{\pm a}\) in the first change is \(I_{\sigma^{-1}u}-I_u\), and likewise for \(\tau\).
Equality of two ratios \(u/v=u'/v'\) would give a relation on at most four labels.
Disjointness separates the numerator and denominator labels, and independence forces both the labels and their signs to agree.
The reverse ratios reindex by simultaneous inversion since each support contains whole pairs.
Thus the coefficient at \(u/v\) is exactly \([E,B_u E C_v+C_{v^{-1}} E B_{u^{-1}}]\).
For \(N=|S||T|\) equal to \(36\) or \(16\), powers \(1,\ldots,N\) give a transposed Vandermonde matrix times an invertible diagonal.
All these coefficients vanish.

At \(u=x,v=z_j\) the second term of \(M\) kills \(e_{z_j}\) and \(C_{z_j}e_{z_j}=-e_{z_j}\).
Hence \(v_j=M e_{z_j}\) has coordinate \(E_{xz_j}\ne0\) at \(x\) and only one other possible coordinate, \(-E_{\sigma^{-1}x,z_j}\) at \(\sigma^{-1}x\).
The latter index differs from \(x\) even in the flip case.
The image of \(M\) lies in \(U+\mathbb C^{T_j}\), so commutation puts \(Ev_j\) there too.
For any nonzero coefficient in a dependence among the three vectors in the same plane \(U\), restricting the image relation to its own \(T_j\) kills every other term.
Consequently \(Ev_j\in U\).
If this is zero then \(v_j\) is nonzero in the complementary range, and otherwise \(Ev_j\) is nonzero in the first range.
Both violate (4).

### Uniformity, source scope and the remaining question

All large-degree requirements use the one fixed ceiling \(M=1\).
At the remaining bounded degrees the coefficient bound \(2^d e^{10^{-3}}\) leaves finitely many monic integer polynomials.
Choose \(0<\mu_*\le10^{-3}\) strictly smaller than every positive measure in this finite set, with no further restriction if there are none.
It is independent of \(P,L\), the metric, the ranks, the exterior signature and \(W\).

The full orbit recovers \(P=\prod_x(X-x)\), also the characteristic polynomial of the integral action on any such \(L\).
Thus the proof retains all reciprocal coefficients and uses global integrality in the lattice and discriminant steps.
On the reciprocal coefficient space of C910 v16, reading every free coefficient has rank \(d/2\), so the argument goes beyond the deficient linear observations in that comparison.
Negating the uniform exclusion (2) would require admissible examples at arbitrarily small positive total measure with \(h\le10^{-3}\) and at least one of the two exact diagonal similarities.
Negating (1) would require actual orthogonal integral sums at arbitrarily small positive measure.
The proof excludes both kinds of examples at sufficiently small positive measure.
It neither deduces the similarity from small \(h\) alone nor supplies a splitting on any hypothetical shrinking sequence.
Neither alternative of the unrestricted polynomial contract follows.

I found no missing substantive source input.
I used the recorded source inspections at statement and applicability depth for the two height products, generation, primitive actions and classical group estimates, without a new audit of the original proofs.
R1491's source recheck supersedes only its initial caveat about Grayson's finite-to-one assignment.
R1835's qualifications on the Fourier references leave the full-circle, absolutely convergent calculation intact.
R1826 checks the row argument and the alternating product, while R562 v270 supplies the separate signed rank check.
The attribution of the subdirect calculation in R1826 now has the bibliography entry Ber22.
For the transposed Vandermonde determinant I checked the identity recorded from Krattenthaler, Kra99, arXiv:math/9902004v3, §2.1, (2.1), p. 5.
The Salem calculation in C383 and CM10, accepted manuscript, Proposition 2.3, pp. 4–5, concerns the single real pair.
The trace-field calculation in v32 assumes the original order and commutation with multiplication by \(\alpha+\alpha^{-1}\).
These are comparisons only.
I draw no novelty conclusion from the reported search.

The pre-assessment prefixes of C926 v27, v29, v35 and v36 through lines 464, 397, 418 and 391 respectively match their independent review hashes.
I did not obtain matching prefixes for v1, v10, v18 or C917 v80.
I checked the needed present arguments directly and compared the earlier findings at their stated scopes without assuming byte identity or extending an old finding to v42.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v42 statement](../../claims/Yin_C_G0926_v42.md#statement) | All hypotheses, (1), every full invariant lattice and normal metric, fractional ideals and unrestricted root signatures. |
| [Finding](#finding) | [C926 v42 adjoint](../../claims/Yin_C_G0926_v42.md#adjoint) | The definition and endpoint for \(h\), unweighted adjoint, both alternatives for every invertible complex diagonal \(W\) and (2) implying (1). |
| [Finding](#finding) | [C926 v42 returns](../../claims/Yin_C_G0926_v42.md#return-pairs) | Both ranges, parameter bound, (3), all two-coordinate determinants and the conditional support exclusion (4). |
| [Finding](#finding) | [C926 v42 short powers](../../claims/Yin_C_G0926_v42.md#short-powers) | Spread, quotient norm, involution estimate, integrality and every exponent in (5). |
| [Finding](#finding) | [C926 v42 propagation](../../claims/Yin_C_G0926_v42.md#normal-closure) | Entrywise Galois action, adjoint, complementary case and generation of every equation in (6). |
| [Finding](#finding) | [C926 v42 labels](../../claims/Yin_C_G0926_v42.md#labels) | Compression, product action, independence, unique minimal normal subgroup and six-root supports. |
| [Finding](#finding) | [C926 v42 fixed labels](../../claims/Yin_C_G0926_v42.md#real) | Energy, (7), uniform real-root count, mixed triples, exact flips and four-root supports in every block. |
| [Finding](#finding) | [C926 v42 row support](../../claims/Yin_C_G0926_v42.md#occupied) | Choice of a nonzero entry across labels, squared lifts, disjoint supports and occupied columns in both block cases. |
| [Finding](#finding) | [C926 v42 differences](../../claims/Yin_C_G0926_v42.md#difference) | Both mixed terms, all distinct ratios, inversion, ranks of the systems and the signs and supports in (8)–(11). |
| [Finding](#finding) | [C926 v42 conclusion](../../claims/Yin_C_G0926_v42.md#contradiction) | Plane dependence, both possible ranges, bounded degrees and one absolute positive threshold. |
| [Finding](#finding) | [C926 v42 scope](../../claims/Yin_C_G0926_v42.md#scope) | Provenance, earlier evidence, comparison limits, full arithmetic information and lack of an argument forcing a first splitting. |
| [Finding](#finding) | [C926 v36 scalar assertion](../../claims/Yin_C_G0926_v36.md#statement) | Orthogonal block coordinates, oblique projection cost and equal costs upon exchange. |
| [Finding](#finding) | [C926 v36 lattice assertion](../../claims/Yin_C_G0926_v36.md#lattice) | Both orders at the irreducible threshold, return idempotents and (2)–(3) for general lattices. |
| [Finding](#finding) | [C926 v36 contraction](../../claims/Yin_C_G0926_v36.md#enlargement) | Auxiliary determinant, continuation and the integrated bound (5). |
| [Finding](#finding) | [C926 v36 feedback](../../claims/Yin_C_G0926_v36.md#feedback) | Algebraic splitting and clearing the inverse in (6). |
| [Finding](#finding) | [C926 v36 row replacement](../../claims/Yin_C_G0926_v36.md#rows) | Determinant bound (7) with loss independent of dimension. |
| [Finding](#finding) | [C926 v36 normalization](../../claims/Yin_C_G0926_v36.md#multiplier) | Trace, full-circle coefficients, common constant, zero angle and complementary cost. |
| [Finding](#finding) | [C926 v36 application](../../claims/Yin_C_G0926_v36.md#criterion) | Extension of integral maps, both norm bounds and the irreducible application of v35. |
| [Finding](#finding) | [C926 v36 attribution](../../claims/Yin_C_G0926_v36.md#sources) | Roles of the projection, contraction, determinant and Fourier references. |
| [Finding](#finding) | [C926 v35 return maps](../../claims/Yin_C_G0926_v35.md#statement) | Germ convention, integral projections and the return-time meaning of (2)–(3). |
| [Finding](#finding) | [C926 v35 algebraic criterion](../../claims/Yin_C_G0926_v35.md#criterion) | First pair of bounds on the common constant and summand endomorphisms. |
| [Finding](#finding) | [C926 v35 inverse](../../claims/Yin_C_G0926_v35.md#inverse) | Rational inverse, integrated adjoint comparison and unequal-index bound. |
| [Finding](#finding) | [C926 v35 induction](../../claims/Yin_C_G0926_v35.md#induction) | Strict inequality in (13), vanishing in both orders, finiteness and sums of projections. |
| [Finding](#finding) | [C926 v35 levels](../../claims/Yin_C_G0926_v35.md#tower) | Irreducible residual argument and the actual positive return at step i+1. |
| [Finding](#finding) | [C926 v31 angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Covolume convention on both summands. |
| [Finding](#finding) | [C926 v31 graph calculation](../../claims/Yin_C_G0926_v31.md#metric) | Graph lift, (6), projection and involution blocks. |
| [Finding](#finding) | [C926 v1 slopes](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total singular expansion, all cuts in (1) and the irreducible bound (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, quotient and sublattice bounds and decomposable wedges. |
| [Finding](#finding) | [C926 v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Common flag bases, maximal integral component, orthogonal lifts and slope spread. |
| [Finding](#finding) | [C926 v27 setting](../../claims/Yin_C_G0926_v27.md#statement) | Original order and normal metric as the setting of the earlier claim. |
| [Finding](#finding) | [C926 v27 map norm](../../claims/Yin_C_G0926_v27.md#integrality) | Volume argument for (4) and its applicability to arbitrary invariant lattices. |
| [Finding](#finding) | [C926 v29 setting](../../claims/Yin_C_G0926_v29.md#statement) | Original Frobenius hypotheses distinguished from the two rational-map arguments. |
| [Finding](#finding) | [C926 v29 embedding matrix](../../claims/Yin_C_G0926_v29.md#coordinates) | Galois covariance and row supports for any rational map on the field. |
| [Finding](#finding) | [C926 v29 stabilizer](../../claims/Yin_C_G0926_v29.md#blocks) | Inverse labels, transitivity after squaring lifts and the two block cases. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#metrics) | Real structure and multiplicity convention. |
| [Finding](#finding) | [C926 v10 rescaling](../../claims/Yin_C_G0926_v10.md#trace) | Orthogonality of distinct eigenlines only, without imposing unit covolume. |
| [Finding](#finding) | [C926 v10 distances](../../claims/Yin_C_G0926_v10.md#reflected) | Pointwise damping and same-side and opposite-side reflection at the degree scale. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | Single list at the original degree with a unit of positive measure. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected coordinates, ordered pairs and arbitrary positive depth. |
| [Finding](#finding) | [C926 v18 discriminant](../../claims/Yin_C_G0926_v18.md#distances) | Equation (4) for a monic separable integer polynomial at depth 1/d. |
| [Finding](#finding) | [C926 v18 series](../../claims/Yin_C_G0926_v18.md#scales) | Geometric kernel calculation only, with the larger depth estimate in v42 checked directly. |
| [Finding](#finding) | [C147 v45 reflection](../../claims/Yin_C_G0147_v45.md#energy) | Conjugated convention and discriminant normalization in (2). |
| [Finding](#finding) | [C917 v80 Vandermonde identity](../../claims/Yin_C_G0917_v80.md#determinant) | Square determinant polynomial and Kra99 locator only, valid for arbitrary distinct complex nodes. |
| [Finding](#finding) | [C345 v270 bounded measure](../../claims/Yin_C_G0345_v270.md#statement) | Fixed ceiling one, uncompressed degree here, separate alternating factors and independence after omissions. |
| [Finding](#finding) | [C345 v270 product action](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, exclusion of diagonal links, point stabilizers and unique minimal normal subgroup. |
| [Finding](#finding) | [C345 v270 independence](../../claims/Yin_C_G0345_v270.md#rank) | Projective frames, duality, perfect lifts and the cross-block relation condition for any representatives. |
| [Finding](#finding) | [C345 v264 class products](../../claims/Yin_C_G0345_v264.md#labels) | Torsion equivalence, pair independence, block stabilizers and compressed parameters. |
| [Finding](#finding) | [C345 v264 block estimates](../../claims/Yin_C_G0345_v264.md#block) | Two-coordinate degree, exponent 212, rank via reduction and the tuple degree bound. |
| [Finding](#finding) | [C345 v264 local order](../../claims/Yin_C_G0345_v264.md#order) | Growing choice of independent coordinates and superpolynomial order in every block. |
| [Finding](#finding) | [C345 v260 constants](../../claims/Yin_C_G0345_v260.md#intermediate) | Dimension dependence of the two explicit Delsinne penalties only. |
| [Finding](#finding) | [C345 v266 uniform pair](../../claims/Yin_C_G0345_v266.md#statement) | One pair chosen before the third label and the scope of the excluded actions. |
| [Finding](#finding) | [C345 v266 ordinary line](../../claims/Yin_C_G0345_v266.md#ordinary) | Rational projective points, ordinary pairs and relative joint degree for triples. |
| [Finding](#finding) | [C345 v266 small orbits](../../claims/Yin_C_G0345_v266.md#pairs) | Subset exchanges and Cartesian powers for the primitive reduction. |
| [Finding](#finding) | [C345 v267 solvable radical](../../claims/Yin_C_G0345_v267.md#statement) | Trivial radical for the induced action on every nonsingleton block. |
| [Finding](#finding) | [C345 v267 translations](../../claims/Yin_C_G0345_v267.md#affine) | Odd-characteristic fixed point and binary independent quartet after projection. |
| [Finding](#finding) | [C345 v267 normal orbits](../../claims/Yin_C_G0345_v267.md#normal) | Reduction to an elementary abelian subblock with its full stabilizer. |
| [Finding](#finding) | [C345 v268 primitive actions](../../claims/Yin_C_G0345_v268.md#statement) | Uniform alternatives for minimal blocks of the same compressed labels. |
| [Finding](#finding) | [C345 v268 graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Valency bound and matching case. |
| [Finding](#finding) | [C345 v268 normal subgroups](../../claims/Yin_C_G0345_v268.md#normal) | Primitive reduction, subdirect induction, diagonal action and order comparisons. |
| [Finding](#finding) | [C345 v268 bounded bases](../../claims/Yin_C_G0345_v268.md#standard) | Almost simple exceptions, subset and partition exclusions. |
| [Finding](#finding) | [C345 v269 classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | All classical subspace alternatives with variable field and dimensions. |
| [Finding](#finding) | [C345 v269 degrees](../../claims/Yin_C_G0345_v269.md#degrees) | Faithful degree, outer index, configuration degrees and fiber exclusion. |
| [Finding](#finding) | [C345 v269 configurations](../../claims/Yin_C_G0345_v269.md#patch) | Translation rank, independent triples and binary quartets with their orbit costs. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Single subspaces, graph pairs, isometry extensions, commutators and graph counts. |
| [Finding](#finding) | [C345 v269 characteristic two](../../claims/Yin_C_G0345_v269.md#refinements) | Both refinement types, radical projection and complements in the odd orthogonal model. |
| [Finding](#finding) | [AD99 Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) | Published pp. 145–148, independent coordinates at rank two, absolute joint degree and logarithmic exponent. |
| [Finding](#finding) | [Del09 Theorem 1.6](../literature/Del09/Yin_U001.md#del09-u001) | Published pp. 981–984, relative degree, strict contrapositive and constants for growing and fixed ranks. |
| [Finding](#finding) | [GK00 generation](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and corollary on pp. 744–745 for nonabelian simple factors in v268. |
| [Finding](#finding) | [LS99 base theorem](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3, pp. 499–500, exceptions for almost simple primitive groups. |
| [Finding](#finding) | [LS99 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, pp. 497–498, all three cases matched to v269. |
| [Finding](#finding) | [LS99 permutation degree](../literature/LS99/Yin_U001.md#least-degree) | Pages 501 and 508, group invariant and natural field convention. |
| [Finding](#finding) | [Byo15 outer factors](../literature/Byo15/Yin_U001.md#classical-outer) | Section 5, Tables 1–2 and bounded exceptions in the index estimate. |
| [Finding](#finding) | [Tay92 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 and ambient radical condition for the isometry extensions. |
| [Finding](#finding) | [Tay92 index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation, derived subgroup and odd-dimensional identification. |
| [Finding](#finding) | [Tay92 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Finite field dimensions, including both even quadratic types. |
| [Finding](#finding) | [BCP82 simple groups](../literature/BCP82/Yin_U001.md#composition-factors) | Page 161 list for alternating groups of degree at least five only. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Sign of the slopes and primitive quotient metric. |
| [Finding](#finding) | [Gra84 Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres) | Finite fibres and the use of saturation on printed p. 608. |
| [Finding](#finding) | [Cox48 ordinary lines](../literature/Cox48/readme.md#yin) | Kelly attribution for the planar minimum-distance argument, printed p. 28. |
| [Finding](#finding) | [CM10 Salem kernel](../literature/CM10/readme.md#cm10-salem-kernel-attribution) | Accepted manuscript, Proposition 2.3, pp. 4–5, comparison under the Salem signature only. |
| [Finding](#finding) | [C383 v1 Salem signs](../../claims/Yin_C_G0383_v1.md#salem-kernel-class-population) | Differences of conjugation vectors with exactly one real pair, comparison only. |
| [Finding](#finding) | [C926 v32 trace hypothesis](../../claims/Yin_C_G0926_v32.md#statement) | Original order and extra commutation hypothesis in (1). |
| [Finding](#finding) | [C926 v32 trace-field comparison](../../claims/Yin_C_G0926_v32.md#trace) | Linearity over the trace field and scope of the order decomposition only. |
| [Finding](#finding) | [C910 v16 perturbations](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and power preservation. |
| [Finding](#finding) | [C910 v16 linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank threshold and full coefficient recovery. |
| [Finding](#finding) | [C910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Scope of tests determined by deficient data and additional arithmetic inputs. |
| [Finding](#finding) | [R1491 v1 finding](Yin_R_G1491_v1.md#finding) | Independent normal expansion, filtration and simultaneous crossings, including the common flag basis attribution. |
| [Finding](#finding) | [R1491 v1 source recheck](Yin_R_G1491_v1.md#source-recheck) | Independent correction limited to the finite-to-one assertion of Grayson, with the original mathematical conclusion unchanged. |
| [Finding](#finding) | [R1807 v1 finding](Yin_R_G1807_v1.md#finding) | Independent rank and volume check for v27 (4) in its original setting. |
| [Finding](#finding) | [R1827 v1 finding](Yin_R_G1827_v1.md#finding) | Independent graph, singular-value and involution checks for v31 (6)–(8). |
| [Finding](#finding) | [R1834 v1 finding](Yin_R_G1834_v1.md#finding) | Independent check of the v35 algebraic criterion, convolution thresholds, integral levels and limits of exchanging summands. |
| [Finding](#finding) | [R1835 v1 finding](Yin_R_G1835_v1.md#finding) | Independent oblique multipliers, both orders in the irreducible case and Fourier source qualifications. |
| [Finding](#finding) | [R1620 v1 finding](Yin_R_G1620_v1.md#finding) | Earlier independent checks of real multiplicities, allowable diagonal changes and reflected distances. |
| [Finding](#finding) | [R1297 v1 finding](Yin_R_G1297_v1.md#finding) | Independent discriminant sign, diagonal terms and conjugate convention for C147 v45 (2). |
| [Finding](#finding) | [R1642 v1 finding](Yin_R_G1642_v1.md#finding) | Independent geometric series, ordered distances and sampling estimate for v18 (4) only. |
| [Finding](#finding) | [R1826 v1 finding](Yin_R_G1826_v1.md#finding) | Independent Galois covariance, row stabilizer and product action, including source attributions for Kelly, Scott and the alternating automorphisms. |
| [Finding](#finding) | [R562 v260 finding](Yin_R_G0562_v260.md#finding) | Independent check of the explicit dimension penalties in Del09. |
| [Finding](#finding) | [R562 v264 finding](Yin_R_G0562_v264.md#finding) | Independent compression, independence, rank, two heights, joint degrees and uniform induced order. |
| [Finding](#finding) | [R562 v266 finding](Yin_R_G0562_v266.md#finding) | Independent check of the ordinary pair and the orbit bounds in subset and Cartesian actions. |
| [Finding](#finding) | [R562 v267 finding](Yin_R_G0562_v267.md#finding) | Independent affine exclusion, projected coincidences, translations and normal subblocks. |
| [Finding](#finding) | [R562 v268 finding](Yin_R_G0562_v268.md#finding) | Independent primitive reduction, simple products, generation, bounded bases and equal partitions. |
| [Finding](#finding) | [R562 v269 finding](Yin_R_G0562_v269.md#finding) | Separate independent proof check of all classical exclusions and uniform field and dimension estimates. |
| [Finding](#finding) | [R562 v270 finding](Yin_R_G0562_v270.md#finding) | Independent partition, simple factors, uniqueness and signed rank argument, with v269 used at statement scope. |
| [Finding](#finding) | [R1613 v1 finding](Yin_R_G1613_v1.md#finding) | Independent square Vandermonde formula and Kra99 (2.1) identification only. |
| [Finding](#finding) | [R1830 v1 finding](Yin_R_G1830_v1.md#finding) | Independent check of the trace-field setting in v32 for comparison. |
| [Finding](#finding) | [R588 v1 finding](Yin_R_G0588_v1.md#current-matching-average-kernel-union-finding) | Self-review of the Salem conjugation-vector comparison, with no reliance on a general sign kernel. |
| [Finding](#finding) | [R1668 v1 finding](Yin_R_G1668_v1.md#finding) | Independent check of the rank convention and its limits for functions of the observed data. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected crossing argument and both R1491 findings. |
| [Finding](#finding) | [C926 v10 decision](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Earlier selection for normal coordinates and reflection. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Scope of the energy argument and selected finding. |
| [Finding](#finding) | [C926 v27 decision](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Selected argument containing the integral-map bound. |
| [Finding](#finding) | [C926 v29 decision](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | Selected embedding and block calculations. |
| [Finding](#finding) | [C926 v31 decision](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Selection of the graph and angle calculation. |
| [Finding](#finding) | [C926 v32 decision](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Scope of the trace-field comparison only. |
| [Finding](#finding) | [C926 v35 decision](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Selection of the general criterion and integral tower. |
| [Finding](#finding) | [C926 v36 decision](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Selection of the two-order lattice conclusion and analytic proof. |
| [Finding](#finding) | [C345 v260 decision](../../claims/Yin_C_G0345_v260.md#decision-intermediate-normal-closures-reviewed) | Selection of the constants calculation only. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Block bounds and selected review. |
| [Finding](#finding) | [C345 v266 decision](../../claims/Yin_C_G0345_v266.md#decision-ordinary-lines-reviewed) | Ordinary-pair argument and selected review. |
| [Finding](#finding) | [C345 v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Affine and radical exclusions and selected review. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Primitive alternatives and selected review. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Adoption of the separately reviewed classical exclusion. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Adopted partition and independence, direct inputs and selected review. |
| [Finding](#finding) | [C147 v45 decision](../../claims/Yin_C_G0147_v45.md#decision-farey-discriminant-transport) | Selection for the discriminant comparison. |
| [Finding](#finding) | [C917 v80 decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Selection for the square determinant identity and attribution. |
| [Finding](#finding) | [C383 v1 decision](../../claims/Yin_C_G0383_v1.md#decision-complete-current-self-adoption) | Historical self-review relationship for the Salem comparison. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected finding on the scope of the observation limitation. |
| [Finding](#finding) | [T0001 v1 selected decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Individual active objective and scope only. |
| [Finding](#finding) | [T0001 v1 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive gap and criteria for a shrinking family. |
| [Finding](#finding) | [T0002 v1 joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, total measure and both alternatives. |
| [Finding](#finding) | [T0002 v1 decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Joint contract selection and participation boundary. |
| [Finding](#finding) | [S0001 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full arithmetic requirement and the first-splitting question. |
| [Finding](#finding) | [S16 lattice route](../../strategies/Yin_S_G0016.md#threshold) | Context of the first splitting and limitations of descent only. |
