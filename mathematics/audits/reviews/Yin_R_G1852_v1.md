---
author: Yin
---

# Common normality, rational completion and the integral commutator bound

<a id="finding"></a>
## Independent finding on C926 v45

At 2026-12-15T10:45 UTC I found the [whole statement](../../claims/Yin_C_G0926_v45.md#statement), proof and limiting assertions supported at their stated scopes.
Under the moving-label and large-degree hypotheses of (1) the completion has rational rank at most \(q\).
If the lattice hypotheses hold as well, every nonzero commutator satisfies
\[
             \frac{D_P}{4\cosh\mu}\le r\le 2q .
\]
Here the upper bound requires the large-degree hypotheses of (1).
The lower bound holds for every degree and either action of complex conjugation.
I read (3) and its corollary with both lattice hypotheses still in force.
I found no blocking mathematical defect or outstanding source issue for these conclusions.

I reviewed for Yin as a separate Codex agent outside all proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `FF72CD424812F8CBBD82B2F8F4A5740EAFC9F109C316C7CEE733274D731EABF0`.
The input comprises lines 1–344 before any assessment append.
I read the assignment, current rules, selected Task, common contract and allocation, then the candidate, its necessary mathematical arguments and the relevant source statements.
I formed my first findings before reading the earlier Claim assessments and project review conclusions.
I then compared the applicable decisions, findings, relationships, bindings and source evidence with the actual arguments used here.
There was no project erratum file.
This review covers the identified mathematics, without proof-assistant verification, adoption or a Task completion finding.

### The two normal operators

The powers \(1,\alpha,\ldots,\alpha^{d-1}\) give a rational basis and their evaluations give the invertible matrix \(V\).
With \(P_g e_x=e_{gx}\), row \(x\) of \(P_g^{-1}V\) is row \(gx\) of \(V\).
This gives (4) for a rational map without any congruence or integrality assumption.
Real conjugation on the complexification conjugates the entries and permutes coordinates by \(c\).
For a normal operator the shift by an eigenvalue and the adjoint of that shift have equal norms on each vector.
Thus the adjoint acts by the conjugate eigenvalue on each eigenline, giving orthogonality for distinct eigenvalues.
The two eigenbases are \(e_x\) and \(Be_x\) because \(B\) is invertible.
Their Gram matrices in a common metric are \(W\) and \(B^\dagger W B=Z\).
Conversely conjugation and simultaneous relabeling preserve this equation by (4).
It is linear in the two weight lists, so averaging preserves strict positivity and gives a real metric making both operators normal.
There is no covolume restriction at this step.

Transposition of (4a) gives \(\bar B=W^{-1}B^{-t}Z\).
For the descent of the diagonal factors, on each occupied edge the ratio of two solutions at the row is inverse to their ratio at the column.
Propagation from a normalized vertex on a spanning tree therefore recovers a solution over \(E\) satisfying even the omitted edges.
Components are independent and isolated vertices impose no equation.
Applying \(g\) to these algebraic factors and conjugating by \(P_g\) gives the formula at \(gcg^{-1}\) without acting on metric entries.
Inverse transpose is an involution respecting both diagonal equivalence and permutation conjugation, which gives (5) for every word.
Both parity conclusions hold if the same element has two parities, including the identity when \(c=1\).

The unitary \(U\) in (6) has \((U^{-1})_{yx}=\bar U_{xy}\).
The weight factors cancel in \(U_{xy}(U^{-1})_{yx}\), and inverse transpose interchanges the two factors of \(B_{xy}(B^{-1})_{yx}\).
This proves modulus invariance including zeros.
For an even word the moduli of the row and column factors multiply to one on every occupied entry, so removing their moduli preserves the equation.
The factors cancel on each occupied rectangle, also for the transpose.
Inverting the permutation interchanges the two directions of relabeling in (7).

### Inverse pairs and the product action

Reciprocity gives a unit and irreducibility with \(\mu>0\) rules out torsion, in particular both fixed points of inversion.
Equal powers at distinct roots would lower the degree of that power, so compression has singleton classes.
A torsion product forces the second root to be the inverse of the first by applying the quotient test to that inverse.
The automorphism exchanging \(\alpha\) and \(\alpha^{-1}\) fixes \(\tau\), and their quadratic over \(F\) gives \([K:F]=2\).
The fibers of \(x\mapsto x+x^{-1}\) are exactly these pairs.
In degree two \(H\) is scalar and \(r=0\).

I checked the first conclusion of C345 v270 with \(w=2\), the original \(d\) and any fixed \(M>0\).
Two roots on distinct labels are independent because a dependence would equate powers with equal absolute exponents by their common positive height \(\mu/d\).
For labels in one block the first image fixes its translate, giving absolute joint degree at most \(2db\) and at most \(d^2\).
AD99 Theorem 1.6 has product exponent \(2(3(3!)^2-2)=212\), giving \(b\gg_M d/\log^{212}(3d)\) for every nonsingleton block.
The quotient test makes the root permutation group over a block faithful on the lattice generated by its roots modulo torsion.
The binomial expansion at the first nonzero ternary digit excludes prime-order elements of the reduction kernel, including order three by keeping one extra digit.
If this lattice has rank \(s\), then \(b\le 3^{s^2}\), hence \(s\gg\sqrt{\log d}\).
For \(k\) independent roots the relative joint degree over \(\mathbb Q^{\rm ab}\) is at most \(2^k u\) times the induced block group order.
For \(k\) the integer part of a sufficiently small absolute multiple of \(\sqrt{\log\log(16d)/\log(2+\log\log(16d))}\), the explicit Del09 bounds give \(\log c_2(k),\kappa_2(k)\le(\log d)^{1/3}\) eventually.
An order at most \(d^{k/2}\) would give log degree at most \((3k/4)\log d\) and a further cost \(o(k\log d)\), contradicting \(k\log(d/\mu)\) in Theorem 1.6.
All thresholds are uniform at the fixed ceiling.

The finite projective configuration in v266 has an ordinary line by projection preserving the finitely many noncollinear triples and the planar minimum-distance argument.
At this pair every third label gives three independent roots.
The joint degree is at most \(4d^2\) times the size of its orbit under the pair stabilizer, so Del09 forces each such orbit to have size \(\gg_M d/\log^{K_3}(3d)\).
This rules out the short exchange orbits for nontrivial subset and Cartesian actions and sparse invariant graphs, with a matching excluded by the block bound.
A nontrivial solvable radical would yield an elementary abelian normal subgroup regular on a nontrivial subblock after passage to its image.
In odd characteristic a pair determines a third point.
In characteristic two, project from the origin and use distinct projected points on an ordinary line.
Translations of the four-point plane preserve ranks and are transitive on its triples, preventing the fourth point from projecting to either chosen point.
The independent quartet then has joint degree \(O(d^3)\), impossible by Del09.

In v268 proper projections of a minimal normal subgroup's point stabilizer give their direct product by maximality, excluding multiple factors by the Cartesian case.
Surjective projections give diagonal copies by the induction on simple factors.
With three or more factors the graph defined by moves in a single factor has valency \(O(b^{2/3}\log(2b))\).
With two linked factors or a single regular factor, the centralizer bound and GK00 give polynomial order, again impossible.
The remaining nonregular simple factor has trivial centralizer by primitivity.
LS99 Theorem 1.3 now applies to the almost simple group since a bounded base would give polynomial order.
For partitions of \(n=as\) letters into \(a\ge2\) parts of size \(s\ge2\), exchanging matched letters independently between paired parts gives at least \(2^{(s-1)\lfloor a/2\rfloor}\ge2^{n/6}\) partitions while transpositions give valency at most \(n(n-1)/2\).
The one-point actions are excluded by \(b\ge2\).
Only the natural action and the three classical subspace types remain.

I checked the separate exclusion in v269, which R562 v270 takes at statement scope.
For natural dimension \(n\), module field size \(Q\) and socle index \(e\), the faithful degree bound \(b\ge Q^{n/4}\) outside finitely many groups includes the unitary convention and the odd orthogonal model in characteristic two.
The outer factors give \(e\ll n\log(2Q)\), including the doubled field factor and triality.
Together with the order bound \(eQ^{n^2}\) these force \(n\to\infty\) and \(eQ^2=b^{o(1)}\) on a putative countersequence.
An independent configuration of \(j=3,4\) labels with at most \(b^{j-1}(Q^2+Q+1)\) images under the socle has joint degree \(O_j(d^{j-1}e(Q^2+Q+1))\).
Del09 excludes it at bounded measure.
Nontrivial fibers over a nontrivial quotient of the socle action are likewise excluded by AD99 at absolute degree at most \(ed^2\) divided by the quotient size, which is at least \(Q^{n/4}\).

For individual linear subspaces and nested or complementary pairs, determinant-one shears give the required translations with the companion fixed in the small-dimension case.
Large pair dimensions give at least \(Q^{k(n-k)}/2\) configurations for the smaller dimension \(k\ge n/4\), contradicting the order growth.
For forms with zero ambient radical, Witt extension on the indicated subspace preserves the full form, and commutators with elementary shears put the translations in the simple projective group.
The Witt indices give growing translation spaces unless a totally singular \(k\)-space is near maximal.
There the graph shears give at least \(Q^{k(k-1)/4}/(2(Q+1))\) images even after the isometry index loss, again bounding the log order to log degree ratio.
On the translation sets the rank grows by the same reduction modulo three.
An ordinary pair and a third parameter on its affine line give at most \(Q+1\) last choices for \(Q>2\).
The binary quartet has at most \(Q^2+Q+1\) last choices by the dimension-three quotient.
In either even-characteristic refinement action the transvections translate a totally singular parameter space and the fourth quadratic function is the sum of the first three.
For the odd orthogonal model the radical line is fixed, complements correspond to refinements, and every proper nonzero projected orbit has singleton fibers or violates the quotient bound.
The symplectic argument applies to the projected totally isotropic spaces and those whose restricted radical has dimension at most one.

Two different minimal block systems would have intersections of size at most one, giving \(bb'\le d/2\) in contradiction to the uniform block bound.
Thus \(u\ll_M\log^{212}(3d)\) and eventually \(b>u+2\) and \(b\ge9\).
On each block the kernel of the block action projects normally with index at most \(u!<b!/2\) in \(A_b\) or \(S_b\), so its derived group surjects on each simple \(A_b\).
In the subdirect decomposition, coordinate identifications preserve point stabilizers up to relabeling.
Indeed the single three-cycles have strictly largest centralizer among elements of order three by the ratios in v270.
Counting common disjoint triples distinguishes all three possible intersections of distinct triples at \(b\ge9\).
Maximal cliques of largest size recover pairs and then letters, and the action on triples is faithful.
Linked coordinates would thus give a block of equal stabilizers with size between two and \(u\), below the block bound.
This proves independent alternating actions.
Simplicity and transitivity on factors make their product minimal normal.
Its centralizer is trivial since each factor's support is preserved and its point stabilizer fixes only that point there.
This gives uniqueness also for \(u=1\).

### Even products and the two sign cases

If \(c\) fixes all labels, every nonreal root has modulus one, so there is a real pair.
At depth \(1/d\) the reflected distance comparison, the \(d\) diagonal terms and the nonzero integral discriminant give energy \(O_M(d\log(2d))\).
For \(t=d^{-1/2}\) the absolutely convergent even-index series pairs \(e^{-j/d}s_{2j}/\sqrt{2j}\) with \(\sqrt{2j}e^{-(t-1/d)j}\).
The squared norm of the second sequence is \(O(d)\) since \(t-1/d\ge t/2\) for \(d\ge4\).
Cauchy–Schwarz therefore bounds the sum of the real parts by \(O_M(d\sqrt{\log(2d)})\).
Each real part is nonnegative, and after discarding at most \(2M/t\) roots by reciprocity each remaining real root contributes at least \(1/(1-e^{-3t})\ge1/(3t)\).
The resulting \(O_M(\sqrt{d\log(2d)})\) count divided by \(b\) tends to zero.
Hence a block containing a real pair is mixed, even if several pairs are real.
The symmetric difference of the flip set and its image under a mixed three-cycle has exactly two labels independently of lift signs.
The product \(cgcg^{-1}\) is even in the conjugates of \(c\).
Transitivity on pairs within a block, transitivity on blocks and normality of \(N\) give every asserted double flip in \(N\).
Here \(N\subseteq\ker\rho\), so this argument gives no transport across labels.
In particular the argument need not produce a mixed block in small degrees.

If \(c\) moves a label, \(\rho(\mathcal C)\) is nontrivial and normal and therefore contains \(\mathcal A\).
The conjugates of \(c\) have a common image of order at most two in \(\mathcal C/N\).
The image quotient is abelian, so perfectness places \(\mathcal A\) inside \(\rho(N)\).
For a lift \(h\in N\) over a single three-cycle, \(h^3\) has order dividing two and \(h^4\) still induces the original cycle while killing all signs outside it.

If all blockwise even flips lie in \(G\), the commutator of this last lift with the flip at \(i,\ell\) gives the flip at \(i,j\) in \(N\) when the cycle sends \(i\) to \(j\) and misses \(\ell\).
There are enough unused labels to make these choices.
The cube condition makes the sign product along the cycle positive, so flipping the negative target positions gives the pure cycle for any prescribed orientation.
In particular all these flips belong to \(G'\), so testing membership in \(G\) in (1) agrees with v274.

If some blockwise even flip is missing from \(G\), a nonconstant kernel sign on even one block would give a double flip by a mixed rotation and hence all even flips by conjugation, a contradiction.
In this second case the kernel signs are constant on each block.
This kernel is the trace splitting kernel in C345 v274, distinct in definition from \(N\) here.

The product of one supported lift with the inverse of another for the same cycle has support on at most three labels and is trivial.
For the lifts \(g_i\) of \((1\,2\,i)\) in v274, \((g_i g_j)^2\) has trivial label action and support on at most four labels for \(i\ne j\), hence is also trivial.
With rightmost-first composition the sign starting at \(1\) is \(a_j b_i c_i=a_j a_i\).
This forces common transport from \(1\) to \(2\), and transport from \(2\) to each \(i\) gives consistent orientations.
The cycles generate \(A_b\) on each orientation, so uniqueness identifies the two orbits intrinsically and \(G\) permutes them, possibly interchanging them.
No independent global choice of a preferred sign is required.
These are exactly the \(2u\) classes in this case, compared with \(u\) full classes in the first case.

### Occupied entries, uniqueness and rational descent

For different row labels in one class, a three-cycle carrying one to the other can avoid both prescribed column labels whenever these are disjoint from the row labels.
In the full class a follow-up double flip at the target and the third label can correct the orientation.
For identical indices use the identity.
Distinct indices in the same class on one label occur only in a full class, where a double flip suffices.
All these maps belong to \(N\), fix the avoided roots individually and use at most three labels.
Thus one occupied off-label entry in a column forces all such entries for that class.
Moving the column label by supported cycles avoiding the original row gives at least \(b-1\) occupied labels when the blocks coincide and all \(b\) in the column block otherwise.

For (8) at most seven labels are excluded when choosing the fixed auxiliary row.
The rectangle has four nonzero entries and the fixed row's two factors cancel, giving \(B_{xy}/B_{x'y}=B_{xz}/B_{x'z}\).
This includes different columns above the same label, with identical row or column comparisons tautological.
When \(S_I\ne\varnothing\), a column in \(S_I\) avoiding any three specified row labels exists, so the ratios satisfy the cocycle identity and determine every row factor relative to the reference row.
With the reference factor set to one we have \(a_{xx'}=a_x/a_{x'}\), so \(B_{xy}/a_x\) is independent of the allowed row \(x\).
Every column factor is then forced using a row outside its label, including a forced zero for columns outside \(S_I\).
Consequently the completion is unique among matrices of rank at most one on that class.
For empty \(S_I\) uniqueness need not hold, but the specified zero choice is invariant since (4) gives \(S_{gI}=gS_I\).

The entries belong to \(E\) by construction.
Applying \(g\) to a completed class and relabeling into \(gI\) preserves the prescribed entries and the class rank.
Uniqueness or the zero convention therefore gives \(g(R)=P_g^{-1}RP_g\).
In power coordinates the factors cancel in
\[
 g(V^{-1}RV)=V^{-1}P_g(P_g^{-1}RP_g)P_g^{-1}V=V^{-1}RV .
\]
This matrix is rational since \(E^G=\mathbb Q\).
Rank is unchanged by scalar extension and the row spaces contribute at most \(q\) dimensions in total.
The difference \(D=B-R\) is supported on equal labels, precisely the commutant condition for diagonal \(H\).
Over \(\mathbb Q\) this means linearity over \(\mathbb Q[\tau]=F\).
Then \([B,H]=RH-HR\) has rank at most \(2q\).
Neither integrality of \(R\) nor invertibility of \(D\) is used.

### The integral lower bound and its strict threshold

The lattice endomorphism is \(C=BHB^{-1}-H=[B,H]B^{-1}\).
Indeed \(AL=L\) gives \(HL\subseteq L\), and the other inclusion is imposed on \(BHB^{-1}\).
For the order example \(BL=L\) gives the latter inclusion.
Right multiplication by \(B^{-1}\) preserves rank, even though neither \(B^{-1}\) nor \([B,H]\) need preserve the general lattice.
The two trace operators are diagonal in their respective orthogonal bases for the same metric.
Reciprocity gives \(\lvert\log |x|\rvert\le\mu\) and hence \(|x+x^{-1}|\le2\cosh\mu\), so \(\|C\|\le4\cosh\mu\) independently of \(\|B\|\).

After scaling to covolume one the endomorphism norms are unchanged.
The matrix of the adjoint of \(A\) in the dual basis is the transpose of its integral lattice matrix.
Thus on both covolume-one lattices the corresponding normal map has irreducible characteristic polynomial \(P\).
Every nonzero lattice vector is cyclic in the rational span of its lattice.
Its orbit volume is at least one by the lattice index and equals \(|\operatorname{disc}P|^{1/2}\prod_x|v_x|\) in an orthonormal complex eigenbasis.
The unitary change preserves the determinant modulus, counting both conjugate coordinates once each.
The arithmetic–geometric mean inequality on the \(d\) squared moduli gives \(\|v\|^2\ge d|\operatorname{disc}P|^{-1/d}=D_P\) for each lattice.
The discriminant here is the polynomial discriminant even for a different invariant lattice.

For \(r>0\), \(L_0=L\cap\ker C\) spans the real kernel upon extension and is primitive since \(L/L_0\simeq CL\) is torsion-free.
The isomorphism \(v+L_0\mapsto Cv\) on lattices uses orthogonal representatives, so its singular values are precisely the \(r\) positive ones.
Their product equals \(\|\wedge^r C\|\) and is the image covolume divided by the quotient covolume because a quotient lattice basis maps to an image lattice basis.
Pairing a perpendicular vector with an orthogonal representative gives its original pairing, proving \((L/L_0)^*=L^*\cap(\ker C)^\perp\).
The dual basis has reciprocal covolume, giving
\[
 \|\wedge^r C\|
 =\frac{\operatorname{vol}(CL)}{\operatorname{vol}(L/L_0)}
 =\operatorname{vol}(CL)\operatorname{vol}\big(L^*\cap(\ker C)^\perp\big).
\]
Both factors are rank-\(r\) covolumes in their spans, also for a nonsaturated image or \(r=d\).
Each lattice inherits minimum at least \(\sqrt{D_P}\).
An open cube of side \(\sqrt{D_P/r}\) has differences of length strictly less than that minimum.
Its distinct lattice translates are disjoint, so integration on a fundamental cell gives covolume at least \((D_P/r)^{r/2}\).
Multiplying and using \(\|\wedge^r C\|\le\|C\|^r\) gives both sides of (2).
The lower bound concerns the product of the positive singular values and makes no assertion about an individual one.

Taking \(r\)-th roots gives the rank inequality above.
For \(r=0\) the commutator vanishes directly, and an invertible rational map commuting with \(H\) is invertible over \(F\).
For \(r>0\) we get \(D_P\le8q\cosh\mu\) under (1), so (3) uses a strict threshold.
The sufficient threshold \(16u\cosh\mu\) follows from \(q\le2u\).
Equality in the numerical comparison alone does not force vanishing.

### Discriminant growth and the unrestricted question

For C926 v32 (6) the list in v18 is just the original orbit at exponent one, with \(N=d\) in its notation.
The damped series are absolutely convergent at every positive depth and locally uniformly differentiable there.
The ratio of geometric kernel values at \(t\le s\) is at most \(s/t\) by the maximum at equal phase and concavity of \(\tanh\) on the positive axis.
Integration gives the depth comparison from \(2/d\) down to the two sampling depths.
Reflection and damping give the ordered-pair bounds with each radial weight counted \(2(d-1)\) times off the diagonal and the discriminant subtracted once.
In the rotation product the diagonal contributes \(p^d\), and the remaining product is the square of a nonzero integer by the integral change of power columns.
Full degree makes each powered orbit simple and different exponents have different positive measures, hence disjoint orbits.
Frobenius on the full polynomial modulo \(p\) gives the base resultant divisible by \(p^d\), even at multiple residue roots.
Between the orbits of two different prime exponents only nonvanishing and integrality are needed.

With \(J=\log(1/\mu)\) and \(Y=\mu^{-2/3}J\), the elementary binomial estimates give \(\gg\mu^{-2/3}\) primes between \(Y\) and a fixed sufficiently large multiple of \(Y\).
For \(s=\mu^{1/3}J/d\) both \(s\) and \(s/p\) lie in the depth range eventually.
Writing \(X=1+E_{2/d}/d\), the vectors \(v_1,v_p\) of v18 at depth \(s\) have squared norms \(O(dXJ)\).
The real parts of their inner products satisfy \(\Re\langle v_1,v_p\rangle\le-c_1dJ\) and \(\Re\langle v_p,v_l\rangle\le c_2d\mu^{1/3}J\) for distinct sampled primes \(p,l\) and absolute \(c_1,c_2>0\).
For \(k\) sampled primes this gives \(\|k^{-1}\sum_p v_p\|^2=O(dXJ/k+d\mu^{1/3}J)\).
Cauchy–Schwarz gives \(1\ll X\mu^{1/3}+X^2\mu^{2/3}\), yielding the uniform lower bound after absorbing one.
At depth \(2/d\), \(1-e^{-2/d}\ge1/d\) for \(d\ge2\), so v18 (4) gives \(E_{2/d}/d\le\log D_P+2\mu+1\).
Thus \(\log D_P\ge c_0\mu^{-1/3}-1-2\mu\) for sufficiently small \(\mu>0\) with \(c_0>0\) absolute.

The orbit recovers every coefficient by \(P(X)=\prod_x(X-x)\), also the characteristic polynomial on the full lattice.
Reading all free reciprocal coefficients has rank \(d/2\) on the perturbations of C910 v16.
The small rank of \(B-D\) measures a different map and causes no loss of coefficient information in this argument.
On a shrinking sequence \(D_P\to\infty\) and \(D_P\le d\), so the large-degree hypotheses apply eventually at a fixed ceiling.
For bounded \(u\) we therefore have \(D_P>16u\cosh\mu\) eventually, giving \(F\)-linearity in the moving-label case with the two lattice hypotheses.
The polylogarithmic bound for variable \(u\) alone supplies no such comparison with \(D_P\).

To contradict the uniform assertion (1) would require a fixed \(M\) and admissible examples of arbitrarily large degree where no such \(D\) exists or the rank bound fails.
Failure of the bounded-\(u\) eventual conclusion would require a shrinking sequence satisfying all those hypotheses with noncommutation infinitely often.
Failure of (3) itself would require noncommutation despite the strict inequality and both lattice conditions in its domain.
Failure to construct a noncommuting \(B\) supplies none of these counterexamples.
In particular the proof does not force any such \(B\) on a hypothetical shrinking family.
It establishes neither alternative of the unrestricted integer-polynomial contract.

### Source completeness and prior evidence

I used the recorded primary-source inspections of AD99 and Del09 for the two different degree conventions and the latter's explicit constants, GK00 for two generators, LS99 for the primitive alternatives and least degree, Byo15 for outer automorphisms and Tay92 for the form arguments.
I accept these inputs at statement and applicability depth without a new audit of the original proofs.
The differing symplectic exceptions in Byo15 involve bounded groups and cannot affect the limiting estimate.
I checked the antecedent arguments in their current texts, including v269 separately from the review of v270.
Only the sign and orientation part of v274 is needed, independently of its rank, field and relative height conclusions.
The comparison with CM10 is confined to the Salem signature.
Neither its kernel classification nor the exclusion of splittings in C926 v42 is a premise here.

I checked the singular value decomposition and exterior power conventions in [Tro22, Winter 2022, p. xiii](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=13) and [Propositions 2.34(1) and 2.36, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) directly.
The dagger in v45 denotes the conjugate transpose.
The normal eigenline calculation uses the adjoint in the common metric.
The sources cited below for the Vandermonde determinant, ordinary line, reduction modulo three, subdirect decomposition and strict volume comparison identify calculations justified in the project arguments.
Fuk19's compact body statements require no equality case here.
The single-orbit comparison in Mat96 uses the explicit nontorsion guard.
The qualitative prime comparison in Ked07 supplies no effective threshold.
R515 records self-review for the powered order.
I checked that determinant directly and compared the independent rotation review.
Earlier findings apply only to their own inspected parts.
I infer no priority, general classification of sign kernels or new assessment from them.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v45 statement](../../claims/Yin_C_G0926_v45.md#statement) | Full hypotheses, all degrees for (2) and (5), both sign cases, (1), (3), the lattice example and the strict sufficient thresholds. |
| [Finding](#finding) | [Common metric](../../claims/Yin_C_G0926_v45.md#proof) | Embedding convention, covariance (4), orthogonality and both directions of (4a). |
| [Finding](#finding) | [Diagonal equivalence](../../claims/Yin_C_G0926_v45.md#diagonal) | Field of factors, all word parities, (5)–(7), phases, zero pattern and transpose. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G0926_v45.md#labels) | Unit, compression, trace fibers, block size, uniformity and unique minimal normal subgroup. |
| [Finding](#finding) | [Fixed labels](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Real roots for any fixed ceiling, mixed triple, parity in the normal closure and every double flip within one block. |
| [Finding](#finding) | [Moving labels](../../claims/Yin_C_G0926_v45.md#lifts) | Perfect product, fourth powers, commutators, orientations, both class counts and transport avoiding two labels. |
| [Finding](#finding) | [Row ratios](../../claims/Yin_C_G0926_v45.md#ratios) | All support alternatives, occupied labels, fixed auxiliary row, same-label columns, (8) and the three-row identity. |
| [Finding](#finding) | [Rank-one completion](../../claims/Yin_C_G0926_v45.md#completion) | Off-label agreement, forced rows and columns, uniqueness and the convention for empty support. |
| [Finding](#finding) | [Rational descent](../../claims/Yin_C_G0926_v45.md#descent) | Equivariance of classes and matrices, fixed rational coordinates, rank, commutation and proof of (1). |
| [Finding](#finding) | [Integral volume](../../claims/Yin_C_G0926_v45.md#determinant) | Arbitrary invariant lattice, both minima, quotient and dual, singular product, zero and full ranks, (2) and (3). |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0926_v45.md#scope) | Provenance, full observation, discriminant growth, bounded and unbounded block counts, and remaining existence question. |
| [Finding](#finding) | [C926 v1 normality](../../claims/Yin_C_G0926_v1.md#statement) | Real adjoint, lattice and quotient conventions and induced exterior norms. |
| [Finding](#finding) | [C926 v1 orbit minima](../../claims/Yin_C_G0926_v1.md#ranks) | Normalized primal and dual orbit determinants and strict cube argument only. |
| [Finding](#finding) | [C926 v6 trace embeddings](../../claims/Yin_C_G0926_v6.md#metrics) | Quadratic extension and inversion on the two roots over each trace. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#metrics) | Real structure and positive weights for a general monic irreducible input. |
| [Finding](#finding) | [C926 v10 normal metrics](../../claims/Yin_C_G0926_v10.md#trace) | Real and complex multiplicities and diagonal changes without a fixed covolume here. |
| [Finding](#finding) | [C926 v10 reflection](../../claims/Yin_C_G0926_v10.md#reflected) | Damping and normalized distances on the two sides of the circle. |
| [Finding](#finding) | [C926 v29 hypotheses](../../claims/Yin_C_G0926_v29.md#statement) | Original order and extra lift restrictions distinguished from covariance. |
| [Finding](#finding) | [C926 v29 embedding rows](../../claims/Yin_C_G0926_v29.md#coordinates) | Power-basis conjugation for every rational map, independent of the Frobenius hypotheses. |
| [Finding](#finding) | [C926 v32 setting](../../claims/Yin_C_G0926_v32.md#statement) | Original order, trace and discriminant notation and the absolute estimate (6). |
| [Finding](#finding) | [C926 v32 trace field](../../claims/Yin_C_G0926_v32.md#trace) | Involution, extension degree and multiplication by the trace only. |
| [Finding](#finding) | [C926 v32 volume bound](../../claims/Yin_C_G0926_v32.md#volumes) | Singular products, integral quotient and first lower bound of (10), with the general lattice extension checked in v45. |
| [Finding](#finding) | [C926 v32 discriminant](../../claims/Yin_C_G0926_v32.md#growth) | Single list at exponent one and depth twice the inverse degree for (6). |
| [Finding](#finding) | [C926 v42 hypotheses](../../claims/Yin_C_G0926_v42.md#statement) | Scope of the antecedent exclusion only. |
| [Finding](#finding) | [C926 v42 propagation](../../claims/Yin_C_G0926_v42.md#normal-closure) | Galois relabeling and the treatment of metric entries as precedent only. |
| [Finding](#finding) | [C926 v42 labels](../../claims/Yin_C_G0926_v42.md#labels) | Comparison of the earlier alternating actions and normal closure with the even subgroup. |
| [Finding](#finding) | [C926 v42 fixed labels](../../claims/Yin_C_G0926_v42.md#real) | Ceiling one, real-root count and mixed triples compared with the general ceiling and even subgroup here. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Preserved degree, reciprocity and the integral center of the comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free reciprocal coefficients and full-rank recovery. |
| [Finding](#finding) | [C910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Restriction to procedures factoring through the same observations. |
| [Finding](#finding) | [C345 v61 class products](../../claims/Yin_C_G0345_v61.md#fibers) | Common torsion class size, distinct products and the singleton specialization. |
| [Finding](#finding) | [C345 v68 inverse pairs](../../claims/Yin_C_G0345_v68.md#blocks) | Positive equal heights, independence and pair degree for reciprocal inputs. |
| [Finding](#finding) | [C345 v260 constants](../../claims/Yin_C_G0345_v260.md#intermediate) | Growth of the two dimension penalties in Del09 only. |
| [Finding](#finding) | [C345 v264 setting](../../claims/Yin_C_G0345_v264.md#statement) | Compressed parameters and the function controlling the choice of rank. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton compression, multiplicative independence, block stabilizers and primitivity. |
| [Finding](#finding) | [C345 v264 block bound](../../claims/Yin_C_G0345_v264.md#block) | Joint absolute degree, exponent 212, every nonsingleton block, integral rank and selected tuple degree. |
| [Finding](#finding) | [C345 v264 order](../../claims/Yin_C_G0345_v264.md#order) | Growing number of independent roots and uniform lower bound for the induced order. |
| [Finding](#finding) | [C345 v266 setting](../../claims/Yin_C_G0345_v266.md#statement) | Uniform two-point stabilizer orbit lower bound in (1). |
| [Finding](#finding) | [C345 v266 ordinary line](../../claims/Yin_C_G0345_v266.md#ordinary) | Projection, minimum-distance proof and all third-label orbits of one pair. |
| [Finding](#finding) | [C345 v266 exchange](../../claims/Yin_C_G0345_v266.md#pairs) | Short orbits for nontrivial subset and Cartesian actions. |
| [Finding](#finding) | [C345 v267 radical](../../claims/Yin_C_G0345_v267.md#statement) | Trivial radical for the induced group on every nonsingleton block. |
| [Finding](#finding) | [C345 v267 affine case](../../claims/Yin_C_G0345_v267.md#affine) | Odd fixed point and binary translated quartet after projection and removal of repeats. |
| [Finding](#finding) | [C345 v267 subblock](../../claims/Yin_C_G0345_v267.md#normal) | Regular action on a nontrivial orbit and normality in its induced stabilizer. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Natural or classical action on the actual minimal block at fixed measure ceiling. |
| [Finding](#finding) | [C345 v268 sparse graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Valency from the ordinary pair and the matching exception. |
| [Finding](#finding) | [C345 v268 simple factors](../../claims/Yin_C_G0345_v268.md#normal) | Stabilizer projections, subdirect induction, diagonal cases, order bounds and centralizers. |
| [Finding](#finding) | [C345 v268 bounded bases](../../claims/Yin_C_G0345_v268.md#standard) | Almost simple alternatives, excluded subsets and partitions of equal size. |
| [Finding](#finding) | [C345 v269 classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform exclusion of all three exceptional subspace actions. |
| [Finding](#finding) | [C345 v269 orbit degrees](../../claims/Yin_C_G0345_v269.md#degrees) | Field conventions, outer factors, socle orbits, projections and losses in the height estimates. |
| [Finding](#finding) | [C345 v269 configurations](../../claims/Yin_C_G0345_v269.md#patch) | Translation rank, ordinary triples and binary quartets with a bounded final choice. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Single spaces, both linear pairs, duality, Witt extension, commutators, graph counts and isometry indices. |
| [Finding](#finding) | [C345 v269 characteristic two](../../claims/Yin_C_G0345_v269.md#refinements) | Both quadratic refinement orbits, radical projection, fibers and complements. |
| [Finding](#finding) | [C345 v270 product](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion (1), block count, separate factors and unique minimal normal subgroup. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Competing blocks, kernel index, three-cycle supports, point stabilizers, no diagonal links and uniqueness. |
| [Finding](#finding) | [C345 v274 signs](../../claims/Yin_C_G0345_v274.md#statement) | Dichotomy on roots over each block under the reciprocal and torsion-quotient hypotheses. |
| [Finding](#finding) | [C345 v274 supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Kernel signs, double flips, uniqueness, sign calculation and intrinsic orientations only. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | The single orbit at exponent one for a unit retaining every power degree. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected moments, absolute convergence and (1) at small positive total measure. |
| [Finding](#finding) | [C926 v18 depths](../../claims/Yin_C_G0926_v18.md#scales) | Kernel ratio and integration down to both sample depths. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Mixed bound (3), ordered discriminant bound (4) and the two depths used in v45. |
| [Finding](#finding) | [C926 v18 rotation](../../claims/Yin_C_G0926_v18.md#rotations) | Diagonal power factor, integral squared determinant and damping in (5). |
| [Finding](#finding) | [C926 v18 average](../../claims/Yin_C_G0926_v18.md#primes) | Disjointness, both resultants, common interval, norm bounds and exponent in the single-list case. |
| [Finding](#finding) | [C926 v18 scope](../../claims/Yin_C_G0926_v18.md#limits) | Where integrality and distinctness are required in the energy application. |
| [Finding](#finding) | [C147 v45 discriminant](../../claims/Yin_C_G0147_v45.md#energy) | Equation (2) with the conjugated reflection convention. |
| [Finding](#finding) | [C909 v1 distance](../../claims/Yin_C_G0909_v1.md#transfer) | Pointwise comparison, including the opposite-side equality. |
| [Finding](#finding) | [C909 v2 product](../../claims/Yin_C_G0909_v2.md#rotation) | Single-orbit rotation product and squared power-basis index. |
| [Finding](#finding) | [C231 v1 power determinant](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full multiplicity polynomial and nonzero integral determinant at unchanged degree. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | First digit in (3) at exponent one only. |
| [Finding](#finding) | [C904 v244 powering](../../claims/Yin_C_G0904_v244.md#digits) | Reduction of the universal signed elementary symmetric functions, including repeated residues. |
| [Finding](#finding) | [C219 v9 prime supply](../../claims/Yin_C_G0219_v9.md#selection) | Elementary interval count in the first paragraph only. |
| [Finding](#finding) | [C147 v205 strict volume](../../claims/Yin_C_G0147_v205.md#application) | Translate integration on the unit lattice as the earlier strict-volume argument. |
| [Finding](#finding) | [AD99 Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) | Published pp. 145–148, product of two independent absolute heights, absolute joint degree and exponent 212. |
| [Finding](#finding) | [AD99 normalization](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | Individual height equals total logarithmic measure divided by degree. |
| [Finding](#finding) | [Del09 Theorem 1.6](../literature/Del09/Yin_U001.md#del09-u001) | Published pp. 981–984, strict contrapositive with the printed denominator and explicit dimension penalties. |
| [Finding](#finding) | [Del09 degrees](../literature/Del09/Yin_U001.md#relative-obstruction-and-torsion-conventions) | Relative joint degree over the maximal abelian field and exclusion of proper torsion translates by independence. |
| [Finding](#finding) | [AD22 Lemma 2.2](../literature/AD22/Yin_U001.md#power-field) | Author manuscript, finite integral group injection modulo three only, proved in v264. |
| [Finding](#finding) | [BCP82 simple groups](../literature/BCP82/Yin_U001.md#composition-factors) | The list on p. 161 includes alternating groups from degree five, used only for simplicity. |
| [Finding](#finding) | [Cox48 ordinary line](../literature/Cox48/readme.md#yin) | Kelly's planar minimum-distance argument, January 1948 issue, printed p. 28. |
| [Finding](#finding) | [GK00 generation](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and corollary, pp. 744–745, applied to nonabelian finite simple groups. |
| [Finding](#finding) | [LS99 base convention](../literature/LS99/Yin_U001.md#ls99-u001) | Pointwise stabilizer and base size for the actual permutation action. |
| [Finding](#finding) | [LS99 Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) | Published pp. 499–500, absolute bounded base outside the specified representations. |
| [Finding](#finding) | [LS99 classical actions](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, pp. 497–498, single subspace, graph-automorphism pairs and both orthogonal stabilizers. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Pages 501 and 508, faithful permutation degree, exceptions and unitary field conversion. |
| [Finding](#finding) | [Byo15 conventions](../literature/Byo15/Yin_U001.md#byo15-u001) | Section 5, projective simple groups and relevant parameter ranges. |
| [Finding](#finding) | [Byo15 outer factors](../literature/Byo15/Yin_U001.md#classical-outer) | Tables 1–2, pp. 893–894, uniform bound including triality, field factors and bounded exceptions. |
| [Finding](#finding) | [Tay92 forms](../literature/Tay92/Yin_U001.md#tay92-u001) | April 2021 corrected edition, polar radical and quadratic isometry conventions. |
| [Finding](#finding) | [Tay92 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4, pp. 57–58, restricted degeneracy allowed in the zero ambient radical case. |
| [Finding](#finding) | [Tay92 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Finite alternating, Hermitian and quadratic spaces, with both even-dimensional quadratic types. |
| [Finding](#finding) | [Tay92 isometry index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation and conjugacy, derived subgroup, exception and odd orthogonal identification in characteristic two. |
| [Finding](#finding) | [CM10 Salem signs](../literature/CM10/readme.md#cm10-salem-kernel-attribution) | Accepted manuscript, Proposition 2.3, pp. 4–5, comparison for one real pair only. |
| [Finding](#finding) | [Gra84 quotients](../literature/Gra84/Yin_U001.md#gra84-u001) | Section 1, covolume in the span and orthogonal projection for primitive quotients only. |
| [Finding](#finding) | [Fuk19 volume argument](../literature/Fuk19/readme.md#edition) | Spring 2019, §1.3, pp. 10–11, strict translate argument and lattice extension as distinguished in R1830. |
| [Finding](#finding) | [Mat96 divisibility](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) | Lemma 2 and finite product, pp. 416–417, for the one nontorsion orbit and degree-preserving primes. |
| [Finding](#finding) | [Mat96 domain](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Explicit exclusion of torsion, without relying on the unqualified single-prime assertion. |
| [Finding](#finding) | [Ked07 prime comparison](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and exponent two as a qualitative comparison only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent primal and dual cyclic determinant and strict cube checks for C926 v1. |
| [Finding](#finding) | [R1491 source correction](Yin_R_G1491_v1.md#source-recheck) | Its correction concerns only Gra84 Lemma 1.15, unused for the minima here. |
| [Finding](#finding) | [R1586](Yin_R_G1586_v1.md#finding) | Independent check of the reciprocal trace extension and embedding multiplicities in C926 v6. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Independent normal rescaling, real volume multiplicities and reflected scalar inequalities in C926 v10. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent energy bounds, prime interval, arithmetic floors and uniform constants in C926 v18. |
| [Finding](#finding) | [R1826](Yin_R_G1826_v1.md#finding) | Independent embedding covariance and product-action checks, including Byo15 p. 892 and [Ber22, Lemma 2.2.17, p. 11](https://publications.rwth-aachen.de/record/850253/files/850253.pdf#page=26) for the alternating automorphisms and Scott's lemma respectively. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Independent original-order quotient and orbit minima, trace field, discriminant growth and strict-volume source scope. |
| [Finding](#finding) | [R1846](Yin_R_G1846_v1.md#finding) | Independent check of the earlier propagation and fixed-label case with ceiling one, and of the separate classical exclusion. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent observation rank and distinction between input data and functions of those data. |
| [Finding](#finding) | [R562 v61](Yin_R_G0562_v61.md#four-exterior-radii) | Independent class product argument for reciprocal units. |
| [Finding](#finding) | [R562 v68](Yin_R_G0562_v68.md#permutation-blocks-review) | Independent off-label height and absolute joint-degree bound for an invariant partition. |
| [Finding](#finding) | [R562 v260](Yin_R_G0562_v260.md#finding) | Independent check of the explicit constants in Del09. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent class, block, rank, degree and induced order checks. |
| [Finding](#finding) | [R562 v266](Yin_R_G0562_v266.md#finding) | Independent ordinary line, simultaneous orbit bound and subset and Cartesian exclusions. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Independent projected quartet, affine action and normal subblock checks. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent primitive reduction, subdirect decomposition and bounded-base cases. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate independent proof check of the full classical exclusion and uniform field estimates. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent product and uniqueness argument with v269 used at statement scope. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Independent check of localized cycles, overlapping signs and canonical orbits. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Independent check of the discriminant normalization in C147 v45 (2). |
| [Finding](#finding) | [R1122](Yin_R_G1122_v1.md#finding) | Independent reflection check on both sides of the circle. |
| [Finding](#finding) | [R1125](Yin_R_G1125_v1.md#finding) | Independent diagonal and off-diagonal rotation products and power index. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the determinant in C231 v1, compared with the calculation here. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent signed first-digit check with multiplicities. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coefficient congruence and nonvanishing at the initial exponent. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent check of the elementary prime supply in C219 v9. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Independent strict-volume application and attribution in the unit lattice. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Square Vandermonde identity and its attribution to [Kra99, arXiv v3, §2.1, (2.1), p. 5](https://arxiv.org/pdf/math/9902004v3#page=5) only. |
| [Finding](#finding) | [R1630 and Tro22](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Recorded source scope for [Tro22, Winter 2022, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), Propositions 2.34(1) and 2.36, compared directly with the original and its [SVD and operator norm conventions, p. xiii](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=13). |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected orbit argument and R1491 findings. |
| [Finding](#finding) | [C926 v6 decision](../../claims/Yin_C_G0926_v6.md#decision-trace-order-gaussian-events) | Selection for the trace extension only. |
| [Finding](#finding) | [C926 v10 decision](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Selection for normal coordinates and reflection. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selection for the two energy bounds and arithmetic inputs. |
| [Finding](#finding) | [C926 v29 decision](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | Selected embedding formula and product argument. |
| [Finding](#finding) | [C926 v32 decision](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Selection for (6), the first part of (10) and the quadratic extension. |
| [Finding](#finding) | [C926 v42 decision](../../claims/Yin_C_G0926_v42.md#decision-orthogonal-exclusion) | Prior scope and review of conjugation and fixed labels. |
| [Finding](#finding) | [C345 v61 decision](../../claims/Yin_C_G0345_v61.md#decision-four-exterior-radii-reviewed) | Class-product argument selection. |
| [Finding](#finding) | [C345 v68 decision](../../claims/Yin_C_G0345_v68.md#decision-large-symmetric-blocks-reviewed) | Selection for the general pair estimate. |
| [Finding](#finding) | [C345 v260 decision](../../claims/Yin_C_G0345_v260.md#decision-intermediate-normal-closures-reviewed) | Explicit constants and review selection. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected label construction, height and order bounds. |
| [Finding](#finding) | [C345 v266 decision](../../claims/Yin_C_G0345_v266.md#decision-ordinary-lines-reviewed) | Selected ordinary pair and exchange estimates. |
| [Finding](#finding) | [C345 v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Selected affine and normal-orbit arguments. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selected primitive alternatives and subdirect argument. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Separate adoption and review of the classical exclusion. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selected partition proof, dependencies and independent review. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Selected sign alternative and cycle proof. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection for the observation threshold. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection for the binomial prime count. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selection for first-digit reduction. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection for (3) at the base exponent. |
| [Finding](#finding) | [C909 v1 decision](../../claims/Yin_C_G0909_v1.md#decision-finite-signed-band) | Selection for the reflected distance only. |
| [Finding](#finding) | [C909 v2 decision](../../claims/Yin_C_G0909_v2.md#decision-rotation-and-power-energy) | Selection for the rotation identity. |
| [Finding](#finding) | [C147 v45 decision](../../claims/Yin_C_G0147_v45.md#decision-farey-discriminant-transport) | Selection for ordered discriminant factors. |
| [Finding](#finding) | [C147 v205 decision](../../claims/Yin_C_G0147_v205.md#decision-volume-obstruction) | Selection for the strict-volume comparison. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the retained power determinant and self-review. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected continuing objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain, leading coefficient, multiplicities and total measure. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope and selection of the common contract. |
| [Finding](#finding) | [December 15 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and scope of the lattice question only. |
| [Finding](#finding) | [Lattice strategy](../../strategies/Yin_S_G0016.md#threshold) | Context of the exact equations and the missing existence implication. |
