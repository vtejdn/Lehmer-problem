---
author: Yin
---

# Independent review of total logarithmic expansion and lattice slopes

<a id="finding"></a>
## Whole-proof finding for G0926 v1

At 2026-12-12T17:41 UTC I completed an independent mathematical review for Yin of the entire [fixed candidate](../../claims/Yin_C_G0926_v1.md#statement), SHA-256 `84DC0F2B2CA2C0CF7DD0E03C8E35132E99EAD60FC95334532B2AE0FF007E9CF3`.
I was the reviewing agent, outside proof development, with no proposer discussion, defense or development account.
I worked from the fixed text, the requested checks, the contracts and the necessary mathematical and source inputs.
I formed my findings on the proof and its dependency premises before consulting the project review findings identified below.

**The whole argument supports adoption at its stated scope.**
I found no mathematical gap, circular dependence or loss in the constants of (1)–(8).
The quartic rules out the proposed universal positive jump in the irreducible realization of a unit.
The universal sufficient condition for the gap remains unproved, and the rank estimate does not produce a destabilizing sublattice.
This finding makes no adoption decision and covers neither another revision nor Task completion.
The source qualifications below concern attribution and the distinction between primitive lattices and arbitrary subgroups.

### Filtration and expansion

At fixed rank a volume bound leaves only finitely many integral basis wedges by discreteness.
Each such wedge \(w\) determines the rational plane \(\{v\in V:v\wedge w=0\}\), and the saturation minimizes volume in that plane.
This gives attained minima and primitive vertices, including both endpoints.
For (3), project \(L\cap W\) orthogonally onto \(U_{\mathbb R}^{\perp}\) after quotienting by \(L\cap U\cap W\).
The resulting injection on the quotient contracts volume and gives the projected lattice of the sum of the two subgroups.
Multiplication by the volume of \(L\cap U\), followed by saturation of the sum, gives the claimed direction.
The dimension formula makes the tilted functional submodular as well.
For a supporting line touching a single vertex, all minimizers have the same rank, so closure under addition forces uniqueness.
Comparing the two minimizers with their intersection and sum gives \((c'-c)\dim(U/(U\cap W))\le0\), hence nesting for \(c<c'\).

Lifting a sublattice across a segment and subtracting the previous vertex ordinate gives semistability of the quotient.
The first slope bounds all initial averages from below and the last bounds all terminal averages from above.
For a quotient of rank \(k\) by a primitive kernel, subtracting the kernel ordinate from the total log volume gives at most the last \(k\) units of polygonal rise.
In particular a rank-\(k\) quotient of a semistable lattice of slope \(\lambda\) has volume at most \(e^{k\lambda}\).
For a decomposable integral wedge, extending a saturated basis identifies the primitive wedge on its line.
In the dual the saturated lattice on the chosen plane is exactly the dual of the quotient by its annihilator, with the dual quotient metric.
This proves both lower bounds \(e^{k\lambda}\) and \(e^{-k\lambda}\) in their respective spaces, including degree zero.

In singular bases the degree-\(k\) norm is the product of the \(k\) largest singular values up to the rank.
Degree zero covers a zero map or no expansion.
Unitary diagonalization of the complexification of a real normal map gives the eigenvalue moduli with both members of each nonreal pair counted.
The characteristic polynomial is monic, so the resulting expansion is the total logarithmic measure.

### One integral component across all cuts

The two preceding rectangles in \(H_{ij}\) intersect exactly in \(H_{i-1,j-1}\).
Induction thus gives a direct decomposition after adjoining the chosen complement.
The source basis and the reordered image basis give the two rational upper triangular factors relative to the blocks.
The rank at cut \(i\) is \(\dim V_i-\dim H_{ii}\), exactly the count of positions crossing upwards there.
A position from \(u\) to \(v>u\) contributes once at each cut from \(u\) through \(v-1\).
Telescoping gives the sum \(D\) in (1).

At exterior degree equal to the number of positive positions, every other selection loses a strictly positive summand and inserts a nonpositive one.
Neither triangular factor increases weight, and equality requires each wedge factor to stay in its own block.
Even coincident weights of different count vectors therefore cause no mixing at the maximum.
The unique maximizing permutation entry survives by invertibility of the diagonal actions.
It gives a nonzero rank-one map whose source covectors and target vectors are separately decomposable in each block, since each is obtained from a coordinate wedge by an exterior power or its dual.

In the adapted integral lifts the entire indicated block consists of minors of the integral operator.
The tensor of primitive generators of its rational factor lines is primitive in the integral Hom lattice by extending each generator to a basis.
Thus the scalar left over is an integer of absolute value at least one.
The changes to orthogonal lifts and their inverses are block upper triangular with identity diagonal blocks.
They cannot promote a term of smaller increase to \(D\) and leave the entire maximizing block unchanged.
Now the graded pieces are orthogonal with their quotient metrics.
The norm of the compressed rank-one map is the absolute scalar times the product of the factor norms, at least \(\exp(\sum_i(b_i-a_i)\lambda_i)=e^D\).
Orthogonal compression cannot enlarge the norm.
This proves (1) without a tensor semistability assumption.
With no positive positions the required bound is zero, and otherwise every noninvariant cut has integral rank at least one.
For normal \(T\), rational irreducibility therefore gives (2), also when there is just one segment.

### The quartic in every normal metric

The norm \(13\) of \(t^2-4\) excludes a square even in \(F\), and \(t=\alpha+\alpha^{-1}\) places \(F\) inside \(K\).
The two quadratic degrees multiply to four, so the conjugate quadratic product with coefficients \(1,-3,5,-3,1\) is the irreducible reciprocal minimum of a unit.
A real root or a unit-circle root would give a real trace.
The squared moduli of \(\alpha\pm\alpha^{-1}\) give the two displayed values by taking half their sum and half their difference.
The equal-modulus pairs have ratios \(\alpha/\bar\alpha\) or its inverse.
The sum of such a ratio and its inverse has conjugate \((3+\sqrt{13})/2>2\), impossible for a root of unity and its inverse under any embedding.
Unequal moduli stay unequal.
All positive powers have degree four.

The simple rational module is \(K\), and \(\alpha^{-1}\in O\) gives \(O=R\oplus R\alpha\).
Clearing denominators gives an ideal of finite index without requiring invertibility of the ideal or maximality of the order.
Common scaling shifts every slope equally.
Normality separates the two conjugate pairs orthogonally.
On either plane subtract the real part of its multiplier and divide by its nonzero imaginary part.
The resulting complex structure is normal with eigenvalues \(\pm i\), hence orthogonal.
This forces a scalar Euclidean metric on that plane, giving exactly the stated one-parameter family after scaling.
The order itself with \(s=1\) supplies a realization.

The two copies of \(R\), the real determinant of the embedding and the metric give \((3/4)\sqrt{13}\cdot4h=3\sqrt{13}\,h\) for the ideal volume.
For nonzero \(x\in I\), the index \([O:xO]=|x_1x_2|^2\) is divisible by \(h\), so \(\|x\|^2\ge4|x_1x_2|\ge4\sqrt h\), strictly above the square root of the volume.
The adjoint acts bijectively on the dual, is normal and has the same characteristic polynomial.
For a primitive rank-three lattice \(J\), the rank-one bound there gives \(\operatorname{vol}J/\operatorname{vol}I>(\operatorname{vol}I)^{-1/4}\), as needed.

For rank two, writing \(z_i=x_i\overline{y_i}\), the two mixed cross terms in \(A_0,B_0\) are \(-2\Re(z_1\bar z_2)\) and \(-2\Re(z_1z_2)\).
Their difference is \(-4u_1u_2\), and the mixed part of the Gram determinant is
\[
4\bigl(|x_1y_2|^2+|x_2y_1|^2-2\Re(z_1)\Re(z_2)\bigr)=2(A_0+B_0).
\]
The first two weighted squares contribute at least \(8|u_1u_2|=2|A_0-B_0|\) after the factor four.
For \(F\)-independent \(x,y\), the subgroup \(Rx+Ry\subseteq I\) has index \(A_0/\sqrt{13}\) in \(O\), giving squared area at least \(4\sqrt{13}\,h\).
For \(F\)-dependent \(x,y\), the first projection is an isomorphism on the real plane \(\{(x_1z,x_2z):z\in\mathbb C\}\), so the intersection lattice projects discretely.
Rounding in \(1,(1+\sqrt{-3})/2\) gives squared error at most \(3/4<1\).
Minimality of \(|c_1|\) forces both remainders to vanish.
Rational independence gives a nonzero integral coordinate determinant, so \(B_0\ge3h\).
Thus the common squared area bound \(12h>3\sqrt{13}\,h\) suffices.
Finite index only increases volume, completing every proper positive rank.
The counterexample concerns characteristic polynomial \(P\) itself and does not assert semistability for arbitrary multiple copies or all orders of powered units.

### Congruence lattice and the two power choices

The reduction \(y-Ax\) is onto by varying \(y\), even if \(A\) has denominators away from \(p\).
Thus the index and volume of \(\Gamma\) are \(q^d\).
The congruence gives \(S\Gamma\subseteq\Gamma\), and unimodularity gives equality.
Coprimality yields the rational polynomial projections, and simplicity leaves only the two summands as proper nonzero invariant subspaces.
Their primitive intersections are \(qL_i\) by local invertibility.
Each has slope \(\log q\), while every interior vertex has initial mean strictly below the overall \((\log q)/2\).
Consequently (1) bounds the full slope range by \(M\), including the vacuous single-segment case.
The two means over the first and last \(d\) horizontal units sum to \(\log q\) and differ by at most \(M\).
Since \(G_A\subseteq\Gamma\) has rank \(d\), its slope is at least the first mean, hence at least \((\log q-M)/2\).
Rationality gives full rank of \(D_A\), and the graph Jacobian is \(\sqrt{\det(\mathrm{Id}+A^*A)}\) on this domain of volume \(I_A\).
These facts give (4) and (5) with the stated factors of two.

For the unrestricted problem, content and leading or nonzero trailing coefficients of absolute value at least two cost at least \(\log 2\).
After removing zero roots, multiplicativity therefore gives a positive-measure unit factor on the small-measure tail.
In the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), the \(e\) extensions of each embedding of the power field have equal modulus on the unit.
The norm is a unit of degree \(d/(ef)\) and logarithmic measure \(\mu/f\), where \(e>1\) and \(f\) counts the repetitions of each norm conjugate.
This terminates and preserves positivity.
I accept [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at statement and applicability depth, having checked the original p. 169 and [Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number), without re-auditing the 1971 proof.
The endpoint differs from zero and one and lies eventually below \(\log\theta\) in logarithmic measure, where \(\theta^3-\theta-1=0\) and \(\theta>1\).
This gives reciprocity at the endpoint without assuming it survives each descent step.

For a nontorsion unit, zero logarithmic measure would bound all root-power coefficients by the degree's binomial coefficients, forcing repetition among its powers by finiteness.
This is the irreducible [Kronecker case](../literature/Smy08/Yin_U001.md#smy08-height-normalization), Smy08, p. 322.
Full degree makes each powered list the distinct roots of its minimum, with further powers still of full degree.
The total logarithms are \(a\mu,pa\mu\), hence distinct.
The [coefficient map](../../claims/Yin_C_G0904_v244.md#digits) has coordinates \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetric functions modulo \(p\).
The first step fixes the coefficients modulo \(p\), and each iteration raises the precision by one by the binomial expansion.
This gives \(q=p^{j+1}\) also for \(j=0\), \(p=2\) and repeated residue roots.
Unit constant terms give companion automorphisms, and identifying power bases gives the congruence.
In embedding coordinates the two maps act by real or complex scalar multiplication in orthogonal summands, so both remain normal after separate rescaling to covolume one.

For fixed \(p,u\) and \(0<\mu<u\), the least power reaching \(u\) satisfies \(u\le a\mu<pu\), hence \(M<p(p+1)u\) and \(q=pa\to\infty\) as \(\mu\to0^+\).
By (5) every admissible saving is at most \(M/2<p(p+1)u/2\).
On any actual shrinking sequence this excludes divergence even on a subsequence and in particular excludes \(H_g(A)\le(1/2-\varepsilon)\log q+O(1)\) for fixed \(\varepsilon>0\).
Thus the universal assertion in lines 284–289 contradicts gap failure by the reduction above.
Conversely a gap would make that assertion vacuous.
I read the final sentence of the candidate in this quantified sense.
The graph inequalities leave the universal assertion undecided, although they already exclude the saving on any given such sequence.
The basis identification supplies a lift only.
Integrality of characteristic coefficients excludes a genuine denominator, and extra cyclotomic summands can invalidate the invariant-subspace classification.

### Transversality and resultant

The block row subtraction gives diagonal blocks \(C,(Y^nA-AX^n)C\).
This proves the equivalence with complementarity and gives exactly the two factors \(I_A\) in the volume.
A full sublattice of \(\Gamma\) has volume at least \(q^d\).
Projection bounds the sum volume above by the product of graph volumes, and \(E(S^n)=nM\) by normality.
Hence this product is at most \(e^{nM}\operatorname{vol}(G_A)^2\), proving (6).
Taking logarithms gives the upper bound \(nM/(2d)\) on the saving.

The spectra are simple and disjoint, and the basis changes cancel in the determinant ratio.
Rank one gives \((y_j-x_i)A_{ji}=u_jv_i\), with no zero row or column factor since \(A\) is invertible.
After their cancellation the divided differences factor into two Vandermonde matrices with one power order reversed.
For the Cauchy matrix the cleared alternating polynomial has exactly the degree of the two Vandermondes, and specialization \(y_i=x_i\) after clearing gives the constant up to sign.
The ratio in absolute value is therefore the full nonzero resultant, proving (7) and transversality at \(d\).
The powered companions differ in precisely their last column.
In general \(I_A|\det A|=[L_2:AD_A]\), so no resultant factor is lost in (6) under the rank-one hypothesis.
For instance \(d=1\), \(X=1\), \(Y=-1\), \(A=1\), \(q=2\) on unit lattices gives \(M=0\), graph length \(\sqrt2\) and determinant magnitude two at \(n=1\), consistent with equality in (5)–(7).

### Rank and corank

Irreducibility makes every nonzero lattice vector cyclic.
The orbit determinant has modulus at least one in covolume-one coordinates.
The complex unitary basis change preserves its modulus, giving \(|\operatorname{disc}Q|^{1/2}\prod_i|v_i|\) with all \(d\) coordinates.
Arithmetic–geometric mean on the squared moduli gives \(d|\operatorname{disc}Q|^{-1/d}\) as a lower bound for squared length.
The same reasoning applies to \(R\) and both adjoints on the dual lattices.
Writing \(B=L_1\oplus L_2\), the scaled lattice lies in \(q^{-1/2}B\) and contains \(q^{1/2}B\), placing its dual in \(q^{-1/2}B^*\).
Both squared minima are at least \(D_*/q\).

The scaled volume is \(q^{-d}q^d=1\).
Ranks zero and \(2d\) cannot have volume below one.
The primitive annihilator has complementary rank and the same volume by duality of the quotient.
In either span the translate count for the open cube of side one has average strictly above one, so two points differ by a nonzero lattice vector of squared length strictly below the span dimension.
This proves both strict inequalities in (8).

For the smaller power choice, \(\sqrt\mu/p<a\mu\le\sqrt\mu\) and \(\sqrt\mu<pa\mu\le p\sqrt\mu\).
Both inputs of [the discriminant estimate](../../claims/Yin_C_G0219_v10.md#bound) are nontorsion algebraic integers, with \(D\) computed from their minimal polynomials \(Q,R\) respectively.
In fact every prime preserves degree for each, so the [full-degree determinant branch](../../claims/Yin_C_G0219_v9.md#determinant) suffices in the [shifted estimate](../../claims/Yin_C_G0219_v10.md#overshoot).
For bounded \(D\) a fixed prime above twice its bound gives a positive gap by the [one-prime inequality](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap).
For large \(L=\log D\), write \(s=\sqrt{\rho L}\), \(\rho=2\log 2/3\), \(x=s-\tfrac12\log s\) and \(k=\lceil 2L/x\rceil\).
The [prime interval](../../claims/Yin_C_G0219_v9.md#selection) supplies \(k^2\) distinct primes between \(e^x\) and a fixed multiple thereof.
In [Mat96, pp. 416–417, (5)–(7)](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) I checked the divided derivatives and finite formula against the original and the local extension to selected primes.
Nontorsion separates the exponent blocks, and the discriminant factors and Frobenius resultant factors occur separately in the determinant square.
The Hadamard bound thus gives numerator at least \(2k^2(kx-L-\log(k+k^2))=(2+o(1))k^2L\) and denominator \(O(e^x k^4)\).
Since \(L/k^2\to\rho/4\), the powered logarithmic measure is \(\gg e^{-x}\).
No twist or prime asymptotic from Mat96 is needed.
With \(U=\log(1/\mu)\) both \(\log(1/m(Q))\) and \(\log(1/m(R))\) are \(U/2+O_p(1)\), giving \(\liminf \log D_*/U^2\ge 1/(4\rho)\).
Subtracting \(\log q=U/2+O_p(1)\) leaves the claimed growth faster than every fixed power of \(1/\mu\).

### Source completeness and prior evidence

I checked [Grayson, §1, pp. 603–610](https://www.graysonfamily.org/dan/Papers/ReductionTheoryI.pdf#page=5) for the lattice conventions, quotient volume, submodularity, polygon and semistable pieces.
Observation 1.22 is the irreducible isometry case.
There is a caveat in the proof of Lemma 1.15 on p. 608.
The map \(J\mapsto\wedge^r J\) need not be injective on rank-\(r\) submodules, since \(2\mathbb Z\oplus\mathbb Z\) and \(\mathbb Z\oplus2\mathbb Z\) have the same top exterior lattice.
For given saturation and index \(m\) there are only finitely many possibilities since all contain \(m\) times the saturation.
The candidate needs only the saturation and makes no erroneous injectivity inference.

The two-flag step at lines 97–106 merits attribution to the common basis theorem.
I checked [Taylor, Tay92, April 2021 edition](../literature/Tay92/readme.md), Chapter 5, pp. 28–31, especially Theorem 5.2 and the intersection count in the proof of Theorem 5.4.
Refine the two rational flags to maximal flags and then forget the extra steps.
A common apartment gives the required coordinate lines, with the dimension-one case immediate.
The candidate proves this locally, and that theorem supplies no integral or metric estimate.
I also checked [Krattenthaler, §2.1, p. 6, (2.7)](https://arxiv.org/pdf/math/9902004v3#page=6) with lists \(y_j,-x_i\), and the [volume argument](../../claims/Yin_C_G0147_v205.md#application) against [Fukshansky, §1.3, Theorems 1.3.1–1.3.2](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf#page=14).
The latter statements use compact bodies on the unit lattice.
The direct strict-volume argument in the candidate covers its open cube on an arbitrary lattice.
These are attributions for locally justified steps.
The two-flag and Kronecker references above supply source identifications implicit in v1.
I make no priority claim.

After my calculations I compared [R1126](Yin_R_G1126_v1.md#finding) on reduction and digits, [R0562 v1967](Yin_R_G0562_v1967.md#finding) on contraction, [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) on descent, [R1463](Yin_R_G1463_v1.md#finding) and [R1457](Yin_R_G1457_v1.md#finding) on the discriminant estimate and determinant, and [R1482](Yin_R_G1482_v1.md#finding) on the volume argument.
The selected R0515 finding is self-review.
The other listed findings are independent at their recorded scopes.
The present check uses only the indicated interfaces and gives no fresh verdict on unrelated branches of those works.

<a id="source-recheck"></a>
## Grayson’s finite-to-one assertion in Lemma 1.15

At 2026-12-12T17:47 UTC I independently rechecked for Yin the source used in the [filtration argument](../../claims/Yin_C_G0926_v1.md#filtration), lines 58–64.
I am the same reviewer, outside proof development, and knew the disputed wording and my [original finding](#finding) before this targeted check.
I verified SHA-256 `C485D1FDEA08C2E6E9B686273247C977296C4D2BAC151BDCBDFAA59F8BDF0E1E` for the retained Gra84 PDF and visually compared the supplied image with a fresh rendering of [§1, printed p. 608, PDF p. 10](../../literature/pdf/Gra84.pdf#page=10).
Both read “The assignment \(L_1\mapsto\Lambda^r L_1\) is finite-to-one” in the proof of Lemma 1.15.
The scan makes no injectivity claim here.

Indeed the exterior lattice determines the rational span and thus the saturation \(S=L\cap(L_1\otimes\mathbb Q)\).
It also determines \(m=[S:L_1]\) by \(\Lambda^r L_1=m\Lambda^r S\).
Each possible \(L_1\) contains \(mS\), so there are only finitely many choices inside the finite quotient \(S/mS\).
The two index-two subgroups in the earlier finding illustrate a fibre with more than one element, fully consistent with Grayson’s proof.

**I withdraw the earlier attribution of an injectivity error to Lemma 1.15.**
This correction supersedes only the source caveat in the original finding.
The candidate uses the rational span and saturation correctly, and the whole-proof verdict for the fixed v1 is unchanged.
The wording verified here is specific to the identified SEALS scan of the 1984 article.
I have no byte comparison with the earlier online copy and infer no difference between editions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Source recheck](#source-recheck) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v1.md#statement) | All definitions and conclusions, total expansion, (1) and (2), and the two applications. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Minima, (3), strict vertices, nesting, subquotients and both decomposable bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | All cuts simultaneously, extremal block, integral scalar, orthogonal lifts and norm. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0926_v1.md#quartic) | Degree of every power, all rank-four realizations of the stated polynomial, all normal metrics and all proper ranks. |
| [Finding](#finding) | [Congruence graph](../../claims/Yin_C_G0926_v1.md#graph) | Rational lifts, local hypotheses, graph index, invariant cuts, means and constants in (4)–(5). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0926_v1.md#powers) | Normal realizations, unrestricted reduction, fixed prime and threshold, subsequence quantifier and limits. |
| [Finding](#finding) | [Transverse iterates](../../claims/Yin_C_G0926_v1.md#transverse) | Complementarity, determinants, all indices, saving, rank-one identity and companion case in (6)–(7). |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0926_v1.md#ranks) | Primal and dual minima, strict rank and corank in (8), smaller powers and asymptotic growth. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v1.md#scope) | Actual inputs, attribution and the distinction between the universal conditional and a saving on an existing sequence. |
| [Finding](#finding) | [Reduction and congruence](../../claims/Yin_C_G0911_v1.md#digits) | Full powered lists, precision, factor selection and all-power reciprocal endpoint only. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | Minimal-polynomial discriminant estimate applied separately to both powered units. |
| [Finding](#finding) | [Shifted estimate](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded parameter and full-degree branch at the two inputs only. |
| [Finding](#finding) | [Volume argument](../../claims/Yin_C_G0147_v205.md#application) | Strict lattice translate argument and attribution only. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | All residue multiplicities and primes. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree drop, unit property, measure and termination in existence scope. |
| [Finding](#finding) | [Smyth bound](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Nonreciprocal gap and normalization for the descended unit. |
| [Finding](#finding) | [Primary statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict reciprocal threshold and hypotheses. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Bounded parameter on the degree-preserving inputs. |
| [Finding](#finding) | [Prime supply](../../claims/Yin_C_G0219_v9.md#selection) | Fixed-ratio interval count only. |
| [Finding](#finding) | [Full-degree determinant](../../claims/Yin_C_G0219_v9.md#determinant) | Finite inequality with the shifted scale of v10. |
| [Finding](#finding) | [Matveev formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Selected distinct degree-preserving primes, nontorsion guard and exact finite constants. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Definition and full polynomial domain only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison to the unrestricted objective only. |
| [Source recheck](#source-recheck) | [Gra84, printed p. 608](../../literature/pdf/Gra84.pdf#page=10) | Lemma 1.15, exact wording and finite fibres of the exterior lattice assignment in the hash-identified scan. |
| [Source recheck](#source-recheck) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Lines 58–64 only, attribution and the use of rational spans and saturation to attain minima. |
| [Source recheck](#source-recheck) | [Original finding](#finding) | Correction of my own attribution concerning Lemma 1.15 in the source discussion only. |
