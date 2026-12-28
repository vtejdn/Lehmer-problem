---
author: Yin
---

# Independent review of the simultaneous slope bound and its arithmetic applications

<a id="finding"></a>
## The simultaneous estimate and both power scales

At 2026-12-28T08:15 UTC I completed an independent mathematical examination for Yin of the entire [argument on invariant lattices](../../claims/Yin_C_G0926_v1.md#statement) through [its scope](../../claims/Yin_C_G0926_v1.md#scope) at commit `992364f722410e21f24de1b1db5ff310b0133e6c`.
The text before the assessment history has SHA-256 `9D54A29AFF365B3CA4FD923CEB6D3D9E5080960766294EB1D7C9D1047AAC16D4` in UTF-8 without a byte order mark, with LF line endings and a single terminal LF.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed mathematical text with the history removed and reported my first findings before consulting the assessment, earlier reviews or their source findings.
I then checked the relevant contracts, arguments, source records and the applicability of the earlier evidence.
I received no proof discussions or author defenses.

**The argument establishes (1)–(8), the quartic example and the stated conditional implication.**
The graph criterion would exclude every sequence of the specified kind.
The proof gives neither that criterion nor a construction of a destabilizing sublattice.
This finding addresses the intermediate result alone.

### Why the contributions of all cuts can be added

At each rank the discrete exterior lattice has only finitely many vectors in any bounded ball.
A nonzero basis wedge determines its rational span, where saturation minimizes covolume.
Thus the lower ordinates are attained and the vertices are primitive.
The projection of the lattice on \(W\) perpendicular to \(U\) factors through its quotient by the lattice on \(U\cap W\).
The resulting injection has norm at most one with the quotient metric.
Multiplication by the volume on \(U\) gives the volume of the subgroup sum, and saturation can only decrease this, proving (3).

Subtracting \(c\dim W\) preserves submodularity.
At a strict supporting slope all minimizers have the same rank and their sum is again a minimizer, hence they coincide.
The two comparisons at \(c<c'\) give \((c'-c)\dim(U/(U\cap W))\le0\), including the exterior choices of supporting slopes for the endpoints.
The vertices therefore form a flag.
Lifting from a graded quotient and subtracting the preceding ordinate gives semistability on each segment.
The last \(k\) units of polygonal rise bound the log volume of every primitive rank-\(k\) quotient from above.
On a semistable piece of slope \(\lambda\), basis extension in a saturated plane identifies the primitive wedge on its line, giving the lower bound \(e^{k\lambda}\).
The corresponding bound in the dual is \(e^{-k\lambda}\), since a saturated dual plane lattice is the dual of the quotient by its annihilator.
Both bounds give one in exterior degree zero.

For the two rational flags the overlap of the two preceding rectangles is exactly \(H_{i-1,j-1}\).
Induction using this overlap and a rational complement gives the direct sum in the proof.
Ordering the same basis lines in the two ways gives the triangular factors with the required orientation.
At cut \(i\) the rank equals \(\dim V_i-\dim H_{ii}\), the number of permutation arrows leaving the first \(i\) blocks.
Summing the jump sizes along each such arrow gives the total positive increase \(D\).

Let \(k\) count the positive arrows.
The unique minor of the permutation matrix attaining the maximum weight increase in degree \(k\) uses exactly those arrows, since every replacement loses positive weight.
Each triangular action can only lower individual block indices.
Thus a term preserving weight must preserve every block index even if two distinct count vectors have equal weight.
This leaves just the invertible diagonal actions on the maximizing entry and gives one nonzero rank-one block with separately decomposable factors.
Its entries in integral lifts are minors of the original integral matrix.
Primitive generators of the rational factor lines extend to integral bases, so their tensor is primitive and the scalar multiplying it is a nonzero integer.
Passing to orthogonal lifts introduces triangular maps with identity diagonal blocks on both sides, which leave this block unchanged.
It now acts between orthogonal components with the quotient tensor metrics.
The product of the primal and dual bounds gives norm at least \(e^{w(\mathbf b)-w(\mathbf a)}=e^D\).
Compression cannot increase the operator norm, which proves (1) without assuming semistability of a tensor product.

The singular value decomposition gives the stated maximum over exterior degrees, including zero for the logarithmic expansion when there is no growth.
For \(k=0\) the cut sum vanishes.
Every noninvariant cut contributes with rank at least one, so rational irreducibility bounds the full spread, also for a single segment.
For a normal automorphism the complex eigenvalue moduli give all singular values with multiplicity.
Monicity then identifies the expansion with the total logarithmic measure in (2).

### The quartic in every normal metric

The norm \(13\) of \(t^2-4\) excludes a square in \(F\), and \(\alpha+\alpha^{-1}=t\) puts \(F\) in the generated field.
The product of the two quadratic factors is the stated reciprocal quartic.
The trace is nonreal, so the two reciprocal moduli differ.
The two squared absolute values \(3,\sqrt{13}\) give the displayed sum for the phase ratio, whose other conjugate exceeds two.
This excludes a root of unity as the ratio of either pair of distinct equal-modulus roots, proving preservation of degree under every positive power.

Irreducibility identifies the rational module with \(K\), and an integer rescaling gives an ideal of the order \(O=R+R\alpha\) because \(\alpha^{-1}\in O\).
No maximal-order hypothesis is needed.
Normality separates the two distinct real spectral planes orthogonally and forces the metric on each to be scalar in its complex coordinate.
A common rescaling preserves all slope comparisons.
The two copies of \(R\) contribute \(3/4\) to volume, the embedding determinant contributes \(\sqrt{13}\), and the metric contributes \(4\), independently of \(s\).
The volume is therefore \(3\sqrt{13}\,h\).
For \(x\ne0\) in the ideal, \([O:xO]=|N(x)|\ge h\), so the squared norm is at least \(4\sqrt h\), strictly above the square root of that volume.
The adjoint acts integrally and normally on the dual with the same characteristic polynomial, giving the strict rank-three bound by the volume of the annihilator.

Expanding the two mixed squares gives \(A_0-B_0=-4u_1u_2\).
The two weighted squares in the Gram determinant contribute at least \(8|u_1u_2|\) after multiplication by four, giving the claimed lower bound \(4\max(A_0,B_0)\).
For an \(F\)-independent pair, the index of its \(R\)-span in \(O\) is \(A_0/\sqrt{13}\ge h\).
On one \(F\)-line, projection to the first embedding identifies its real span with a complex plane because the other embedding is a fixed multiple there.
The projected lattice is discrete, and rounding the two coordinates in \(R\) gives error at most \(\sqrt3/2<1\).
Choose \(c\) with shortest nonzero projection.
Rounding either ratio \(x/c,y/c\) leaves a remainder which, after multiplication by \(c\), must vanish by minimality.
Their two coefficients have nonzero integer coordinate determinant, giving \(B_0\ge3|N(c)|\ge3h\).
Thus the squared area is at least \(12h>3\sqrt{13}\,h\) in either case.
Finite-index sublattices only raise volume.
This proves semistability in every realization with this characteristic polynomial, with no assertion for higher multiplicities.

### Graph volume, powering and transversality

Reduction of \(y-Ax\) is onto by varying \(y\), even with denominators away from \(p\).
This gives index \(q^d\), and the congruence and unimodularity give \(S\Gamma=\Gamma\).
Coprime irreducible polynomials supply rational coordinate projections and simple summands.
The only proper nonzero invariant subspaces therefore intersect \(\Gamma\) in \(qL_i\), using local invertibility of \(A\).
Their slopes \(\log q\) exceed the overall slope \((\log q)/2\), whereas an interior vertex has smaller initial mean.
Hence (1) bounds the spread by \(M\).
The means over the two halves sum to \(\log q\) and differ by at most \(M\).
The first mean bounds the slope of the rank-\(d\) graph from below.
Its domain has volume \(I_A\) by rationality and the graph adds the factor \(\sqrt{\det(1+A^*A)}\), proving (4)–(5).

After removing zero roots, an absolute value of at least two for the content, leading coefficient or constant coefficient forces logarithmic measure at least \(\log 2\).
Multiplicativity then supplies a positive-measure unit factor on the small-measure tail.
At a degree drop with \(e=[\mathbb Q(\alpha):\mathbb Q(\alpha^n)]>1\), the relative norm \(\gamma\) remains a unit.
The \(e\) extensions of each embedding of the power field agree in modulus on \(\alpha\).
Writing \(f=[\mathbb Q(\alpha^n):\mathbb Q(\gamma)]\) gives degree \(d/(ef)\) and positive measure \(\mu/f\) for the norm.
This descent terminates and the strict Smyth threshold gives reciprocity at the endpoint.
It suffices to replace each term of a shrinking sequence this way.

The minimal polynomial of the unit is monic with nonzero constant coefficient, so zero logarithmic measure would keep all iterated root squarings in a finite coefficient box and force torsion.
Full degree makes each powered list the full set of conjugates, with measures \(a\mu\) and \(pa\mu\).
They are distinct and each power again preserves degree.
In coefficient coordinates the Frobenius operation has entries \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetric functions modulo \(p\).
It fixes integral inputs modulo \(p\) and raises the precision of a congruence modulo \(p^s\) by one for \(s\ge1\) by the binomial formula.
This gives \(q=p^{j+1}\) even at \(p=2\), \(j=0\) or with repeated residue roots.
The companion maps are unimodular and the identification of the power bases gives the congruence.
Embedding metrics make these maps normal and separate rescalings give covolume one.

For fixed \(p,u\) and \(0<\mu<u\), minimality gives \(u\le a\mu<pu\).
Thus as \(\mu\to0^+\) we have \(q=pa\to\infty\) but \((\log q)/2-H_g(A)\le M/2<p(p+1)u/2\) for every admissible lift.
Divergence even along a subsequence of every hypothetical shrinking sequence would contradict gap failure.
A fixed positive saving in the coefficient would imply such divergence.
The companion lift alone does not establish this universal criterion.
The invariant-subspace calculation needs the two irreducible cores, and a monic polynomial with a genuine denominator cannot arise from an integral automorphism.

Subtracting \(A\) times the first block row leaves the two diagonal blocks \(C\) and \((Y^nA-AX^n)C\).
This proves the complementarity criterion and accounts for both index factors in (6).
In the transverse case inclusion in \(\Gamma\) gives the lower bound and orthogonal projection bounds volume above by the product of the two graph volumes.
The iterate contributes at most \(e^{nM}\) by normality, yielding the bound \(nM/(2d)\) on the saving.
The spectra are simple and disjoint because the two irreducible polynomials are distinct in characteristic zero.
Rank one of \(YA-AX\) therefore gives \(A_{ji}=u_jv_i/(y_j-x_i)\) in eigenbases.
The factors \(u_j,v_i\) are nonzero since otherwise \(A\) would have a zero row or column in the eigenbases.
The changes of basis and these factors cancel in the determinant ratio.
At \(n=d\) the divided differences factor into two Vandermonde matrices with one order reversed.
For the Cauchy determinant, clearing denominators gives an alternating polynomial in both lists of precisely the combined Vandermonde degree.
Specializing \(y_i=x_i\) after clearing leaves the identity permutation, fixing the constant up to sign.
The ratio thus gives the absolute resultant in (7), which is positive.
The companion difference has just one nonzero column, and \(I_A|\det A|=[L_2:AD_A]\) prevents loss in the lower bound.
For \(d=1\), the choice \(X=1\), \(Y=-1\), \(q=2\), \(A=1\) on unit lattices gives equality in (5)–(7) at the first iterate.

### Ranks at the smaller power

Cyclicity gives an orbit determinant of absolute value at least one.
A unitary change to the complex eigenbasis preserves this modulus, so the Vandermonde formula and arithmetic–geometric mean on the \(d\) squared coordinates give \(\|v\|^2\ge d/|\operatorname{disc}Q|^{1/d}\).
The same reasoning applies to \(R\) and both adjoints on the dual lattices.
For \(B=L_1\oplus L_2\), the scaled lattice lies between \(q^{1/2}B\) and \(q^{-1/2}B\), so its dual lies in \(q^{-1/2}B^*\).
Both squared minima are at least \(D_*/q\).
The ambient volume is one, excluding ranks zero and \(2d\) and making the primitive annihilator's volume equal to the sublattice volume.
For either rank \(r\), the translate count of the open unit cube has average strictly above one when the covolume is below one.
The difference of two representatives has squared length strictly below \(r\), giving both strict inequalities in (8).

For \(a\le\mu^{-1/2}<pa\), put \(U=\log(1/\mu)\).
Both powered logarithmic measures \(m'\) satisfy \(\log(1/m')=U/2+O_p(1)\).
The cited estimate uses the discriminant of the minimal polynomial of each powered unit.
Only its degree-preserving branch is needed.
If the corresponding \(D\) stayed bounded by \(B_0\) on a subsequence, a fixed prime \(\ell>2B_0\) would give \(m'\ge\log(\ell/(2B_0))/(2(\ell+1))\) by the two-block Vandermonde bound.

For large \(L=\log D\), write \(\rho=2\log 2/3\), \(s=\sqrt{\rho L}\), \(x=s-\tfrac12\log s\) and \(k=\lceil 2L/x\rceil\).
The fixed-ratio interval starting at \(e^x\) supplies \(k^2\) distinct primes, all preserving degree.
Nontorsion separates the exponent blocks.
In the squared confluent determinant the discriminants and the Frobenius resultant divisibilities occur in separate factors.
The divided derivatives give the finite estimate with numerator at least \(2k^2(kx-L-\log(k+k^2))=(2+o(1))k^2L\) and denominator \(O(e^x k^4)\).
Since \(L/k^2\to\rho/4\), this gives \(m'\gg e^{-x}\).
Consequently \(\liminf \log D_*/U^2\ge1/(4\rho)\), and subtracting \(\log q=U/2+O_p(1)\) leaves growth of \(D_*/q\) faster than every fixed power of \(1/\mu\).

### Source evidence and limits

I found the source evidence adequate for these uses.
I matched the stated conventions to Grayson, §1, pp. 605–610, including the [recorded correction](Yin_R_G1491_v1.md#source-recheck) on Lemma 1.15.
A fixed top exterior lattice determines a saturation and an index \(m\), leaving only finitely many subgroups between \(m\) times the saturation and the saturation.
The proof needs only the minimum on each rational plane.
Observation 1.22 is the irreducible isometry case.
For Taylor's corrected April 2021 edition, [Chapter 5, pp. 28–31](../../literature/pdf/Tay92--april2021.pdf#page=36), I used the [earlier passage check](Yin_R_G1491_v1.md#finding) of Theorem 5.2 on maximal flags, which applies by refinement and forgetting extra steps.
Krattenthaler (2.7) applies with lists \(y_j,-x_i\), and the Fukshansky attribution concerns the translate argument, whose strict open-cube form was verified above.
These are attributions for locally proved steps.

I used the recorded source inspections of Kronecker's theorem, Smyth's strict threshold and Matveev's finite determinant with the stated nontorsion guard.
I checked the pertinent hypotheses, constants and specializations against those records without a new inspection of original editions or a full audit of their proofs.
I compared the prior findings on [powering](Yin_R_G1126_v1.md#finding), [coefficients](Yin_R_G0562_v1967.md#finding), [descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding), [volume](Yin_R_G1482_v1.md#finding), [bounded discriminant parameter](Yin_R_G0509_v1.md#current-finite-prime-finding), [prime selection](Yin_R_G1457_v1.md#finding) and [the shifted estimate](Yin_R_G1463_v1.md#finding) at the interfaces checked above.
The descent and bounded-parameter findings are self-reviews and the other five are independent at their recorded scopes.
The present check excludes the unrelated analytic applications, partial-prime and twist arguments, historical authorship and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v1.md#statement) | All ranks, automorphisms, expansion normalization and hypotheses of (1)–(2). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, (3), nesting, graded pieces, quotient and dual estimates. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Rational factors, all cut ranks, unique extremal block, integral scalar, orthogonal lifts and norm. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0926_v1.md#quartic) | Every positive power and all proper ranks for all normal realizations of the specified quartic. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G0926_v1.md#graph) | Rational lifts, local congruences, indices, invariant subspaces, graph metric and both means in (4)–(5). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0926_v1.md#powers) | Normal companion realizations, unrestricted reduction, fixed prime and threshold, universal sequence and subsequence quantifiers. |
| [Finding](#finding) | [Transversality](../../claims/Yin_C_G0926_v1.md#transverse) | Every positive iterate in (6), rank-one determinant at \(n=d\) in (7), indices and companion case. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0926_v1.md#ranks) | Orbit determinant, dual and primal minima, strict rank and corank bounds in (8) and growth at the smaller scale. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v1.md#scope) | Mathematical dependencies, attribution and remaining existence question. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial class, multiplicities and uniform positive gap only. |
| [Finding](#finding) | [Original objective](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted polynomial gap only. |
| [Finding](#finding) | [Lattice conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Sign, primitive quotients, canonical polygon and isometry scope. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 and the distinction between primitive and arbitrary subgroups. |
| [Finding](#finding) | [Earlier finding](Yin_R_G1491_v1.md#finding) | Comparison after first findings and Taylor's common basis attribution in the corrected edition. |
| [Finding](#finding) | [Common basis theorem](../../literature/pdf/Tay92--april2021.pdf#page=36) | Chapter 5, pp. 28–31, Theorem 5.2 as identified by the earlier passage check, with refinement to maximal flags. |
| [Finding](#finding) | [Source correction](Yin_R_G1491_v1.md#source-recheck) | Grayson, printed p. 608, finite-to-one wording in the journal scan. |
| [Finding](#finding) | [Double alternant](../literature/Kra99/readme.md#cauchy) | Formula (2.7) with disjoint spectral lists and the second list negated. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Finite coefficient argument for the minimal polynomial of a unit only. |
| [Finding](#finding) | [Power comparison](../../claims/Yin_C_G0911_v1.md#digits) | Integral coefficient congruence, positive unit factor and reciprocal degree-preserving endpoint. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | All primes and multiplicities for the full power lists. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree drop, positive measure, unit property and termination for existence. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Survey §5.1, (15) and measure conventions. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original strict threshold at the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Volume argument](../../claims/Yin_C_G0147_v205.md#application) | Translate count under strict volume inequality only. |
| [Finding](#finding) | [Volume attribution](../literature/Fuk19/readme.md#edition) | Theorems 1.3.1–1.3.2 and strict inequality on the unit lattice. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | Minimal-polynomial discriminant of each of the two smaller-scale powers. |
| [Finding](#finding) | [Shifted scale](../../claims/Yin_C_G0219_v10.md#overshoot) | Full-degree branch and logarithmic inversion only. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Exclusion of bounded discriminant parameter with full degree. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0219_v9.md#selection) | Supply of distinct primes in a fixed-ratio interval. |
| [Finding](#finding) | [Determinant estimate](../../claims/Yin_C_G0219_v9.md#determinant) | Full-degree finite estimate with the shifted scale. |
| [Finding](#finding) | [Divided derivatives](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Confluent determinant normalization and multiplicities. |
| [Finding](#finding) | [Finite formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Selected primes under degree preservation, separate divisibilities and Hadamard bound. |
| [Finding](#finding) | [Torsion guard](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Exclusion of cross-block collisions in both finite estimates. |
| [Finding](#finding) | [Power comparison review](Yin_R_G1126_v1.md#finding) | Earlier evidence for the unrestricted reduction and full polynomial congruence. |
| [Finding](#finding) | [Coefficient review](Yin_R_G0562_v1967.md#finding) | Earlier evidence for the iterated congruence at every prime. |
| [Finding](#finding) | [Descent review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the existence descent, including unit and degree conditions. |
| [Finding](#finding) | [Volume review](Yin_R_G1482_v1.md#finding) | Earlier evidence for the translate proof and its attribution. |
| [Finding](#finding) | [One-prime review](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-review of the fixed-prime lower bound for bounded parameter. |
| [Finding](#finding) | [Prime and determinant review](Yin_R_G1457_v1.md#finding) | Earlier evidence for the interval count and full-degree determinant. |
| [Finding](#finding) | [Shifted estimate review](Yin_R_G1463_v1.md#finding) | Earlier evidence for the full-degree case at the shifted threshold. |
