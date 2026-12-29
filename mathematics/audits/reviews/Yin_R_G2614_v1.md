---
author: Yin
---

# An absolute gap for coprime triples with zero signed sum

<a id="finding"></a>
## Independent review of the gap and its scope

At 2026-12-29T08:02 UTC I found the full statement and argument of [C345 v1031](../../claims/Yin_C_G0345_v1031.md#statement) valid at SHA-256 `DB622BF2B72CD936DC36BB67E3D1011E9F04D7540AA8374A903E391C0658E81E`.
The same positive constant works for all nonzero \(A,B,C\in\mathbb Z[z]\) with \(A+B=C\) and \(\gcd(A,B)=1\) in \(\mathbb Z[z]\).
The result requires no bound on degrees or multiplicities.

I worked for Yin as an isolated Codex reviewer outside proof development.
I read the unassessed claim and the mathematical texts of v1027–v1030 and reported my initial findings before consulting assessments, reviews or source inspections.
I received no development discussion or defense.
I then checked the arguments and uses below against the selected decisions and their independent findings.

### Normalization and rank

Jensen after removing the initial monomial gives a lower bound of zero on each measure and of \(\log 2\) if the first nonzero integer coefficient has modulus at least two.
Thus on a sequence of positive sums tending to zero all three initial coefficients are eventually units.
The three signed constants cannot all be units by parity, and two zero constants would make \(z\) divide all three entries.
The other two signed constants are opposite.
Moving one to the right and choosing the common sign gives the stated normalization since every pair has the same gcd up to sign.

For a nonempty support finite below each weight bound, the minimum exists by considering the terms up to any one occupied weight.
The minima of two factors bound the individual weights in any product coefficient.
The lowest parts multiply in the Laurent domain, proving the domain assertion and allowing the coefficientwise derivations to extend to fractions.
If all exponent differences of a presentation lie in a proper rational subspace, a nonzero rational form annihilating the subspace acts by the same scalar on numerator and denominator.
It therefore kills the quotient.
Consequently for a function satisfying (2) the lattice rank is at most the size of the union of the supports minus one, bounded as in (3) by integrality.

For \(f=f_0U\), clearing the denominator of its derivative gives (4).
The weight-zero term of \(U\) is exactly one and the derivative of that term vanishes.
The weight-zero equation forces \(u|_{\Lambda_0}=0\) by the old hypothesis.
Then \(PQD_uU=0\) forces \(u\) to vanish on the entire support of \(U\) since the coefficient field has characteristic zero.
Generation is sufficient here even when the old subgroup is unsaturated.
This tests the function itself and permits the two presentations used at a given step to have different supports.

### First scale

I checked the construction in v1027 starting from the integral Euler recursion.
The comparison with \((1,0,1)\) has order \(b_i\), and reflection leaves squared error \(O(\mu_i)\).
The dyadic symbols of v904 telescope through \(Lb_i\) and reversing the damping costs at most \(e\) on this prefix.
After correcting through the first \(h\) occupied indices, Möbius inversion misses no divisor since each contributing Euler index costs at least \(b_i\).
The ordered inequality permits the arbitrary later coefficients.
The sum of the first \(h\) absolute Euler exponents is at most \(h+1\) times the weighted sum.
Fixing the harmonic cutoff before taking \(i\) large thus absorbs the error and gives the subexponential range bound.

The resulting logarithm tails converge at every positive depth.
For a proposed isolated zero, one finite cylinder has positive limiting mass independently of the subsequent truncation.
The excluded angles cost \(O(\mu_i)\) by Jensen, and the denominator bound and harmonic estimate on the smaller disk leave a positive lower bound independent of the truncation.
Taking the truncation large before taking \(i\) late makes the cleared error strictly smaller on the boundary and forces an excluded zero.
This also works for bounded \(b_i\).

The two double covers remove all critical points, and the lift matching the imaginary axis gives a positive dilation.
The leading terms at the cusp give dilation two and \(J'(0)=16\).
Orthogonality uses eventual equality of indices, including for different classes at the same weight.
The inverse germ fixes each bounded lift at large depth, so continuity also holds at an identically zero limit by compactness and uniqueness.
Continuation of the Fourier integrals precedes the finite Bessel bounds at depths tending to zero.
Only the linear term contributes at a primitive class.
Equality in the sum of squares bound of 256 would give a finite polynomial of constant modulus with at least two terms, since the first coefficient before inversion is a unit.
The extreme difference has a unique contributing pair, ruling out equality.

Each decomposition lowers the weight of each summand by at least one.
Thus the primitive exponents generate the support, and the lattice in v1027 is generated by that support itself.
All relevant words and all representations of their classes form a finite list at each fixed cutoff.
Their eventual equalities preserve actual cancellations at endpoints.
This gives a single subsequence on which (5) holds for each fixed multiple, since a discrepancy after degree \(\lfloor Lb_i\rfloor\) has order greater than \(Lb_i\).
The first occupied class ensures positive rank and coefficientwise differentiation gives (2).

### The larger lattice and its full specializations

For the data in (6) the fixed old support gives \(1\le b_i\ll_P\|e_i\|_\infty=o(J_i)\) for the order of \(P_i\).
The determinant against \((Q_i,-P_i,T_i)\) is \(A_iQ_i(f_i-f_{0,i})\).
The two relative changes in v1028 begin after their constants at \(J_i-b_i\) and \(J_i\).
Both orders are eventually at least \(J_i/2\), so the same Euler argument applies with twice the cutoff and requires only nonzero integral discrepancies.
Stabilizing all finite signed relations includes the old coordinates and identifies the two marked terms modulo the old subgroup.
Both Euler products have absolutely convergent logarithms at every positive depth and never vanish.
Finite word collection survives fixed old shifts by enlarging the cutoff, giving (7).

I checked the counting step also for a quotient with torsion.
Each old phase extends by taking roots when a positive multiple first enters the subgroup.
Finite character grids on the free part and all characters on the finite part distinguish each finite test list, giving orthogonality in the weak limit.
At each regular old phase the three lifts give the primitive coefficients of \(U,V,U/V\) by their linear terms.
After clearing \(Q\), choosing the largest multiplier leaves the log difference of the other two moduli in Hempel's estimate.
For \(k\) selected primitive classes the geometric mean bound and nonnegative logarithmic means of their nonzero integral differences give \(\sqrt{k}e^H\le2(L_0+3H)\).
The beta bound \(L_0<9/2\) gives \(k<81\), and the class of \(J_i\) has weight one.
The formal logarithm argument in v1028 recovers every Euler label by induction from the two supports.
In each occupied coset the identity \(P U_\alpha=-T V_\alpha\) forces both polynomials to be nonzero.
Thus actual exponents of \(U\) suffice with the old lattice to generate the full free abelian group of finite rank.
Positive weight gives a strict rank increase.

In v1029 saturation preserves the old measures by Haar pushforward.
A separating direction gives unit monomial extreme coefficients by Jensen from both ends.
Root persistence extends the circle conclusion to every phase.
The lowest order occurs exactly twice by the relation and the unit coefficients.
At each regular boundary phase the three choices for \(1-BW\) are \(TV/Q,PU/Q,-TV/(PU)\), all nonzero.
For the inverse case the formal geometric expansion is needed only far to the right.
The slow lift fixes the inverse germ, and continuing each fast Fourier integral from large depth gives the Bessel bound including the constant index.
At a minimum in v1029 (6), the nonlinear terms have order at least \(kb+h_a>b+h_a\) even at ties.
Cauchy's estimate for the lifted inverse gives polynomial growth at the exceptional boundary points.
The damping factors have modulus at most one since the squared distance difference is \(2\epsilon(1-\Re(x\bar\zeta))+\epsilon^2\).
Averaging at zero and removing the damping gives a sum of squares at most 255 for the leading polynomials after subtracting the constant contribution.
Integration and integrality bound the number of minima.
The descending weight induction controls fast norms and slow lower orders, also under formal inversion.
The fixed shift between the orders of the two series is absorbed by weight at least one.
Using both signs of a separating dual basis gives the asserted cone.

Basis representatives of the new group agree eventually with the old maps on a finite old basis and separate every fixed nonzero class eventually.
Convergence in the dual norm now gives \(d_i(g)\ge J_i\lambda(g)/2\) simultaneously throughout the cone.
Hence only exponents of weight at most \(2L\) can contribute through \(LJ_i\).
The truncation of v1028 at \(2L+1\) covers them all, and the finitely many representatives agree eventually.
Multiplication by \(f_{0,i}\), regular at zero, cannot lower the order of agreement.
This gives \(K_i/J_i\to\infty\) without any uniform choice of onset in \(L\).

### The same length bound at every scale

At the first scale v1030 applies with \(Q=1\) and \(N_i=b_i\).
I checked the change to positive coordinates in v1026 and the use of both logarithms for the negative model.
The common power multiplies discrepancy and scale equally, and the transpose map supplies every phase.
The reflected coefficient estimates need only arbitrarily long finite congruences relative to the scale.
In the exact case the first translated error is zero and the gap beyond the least weight still controls the second.
Resolving the finitely many least-weight ties gives measure zero by successive harmonic means and reverse Fatou.
A missing root multiplicity would produce a nonconstant zero-free exponential sum on the plane with a finite nonzero limit on the positive ray.
Its log modulus has at most linear upper growth, forcing an affine harmonic function by the disk coefficient bounds and hence a constant sum.
Thus division by the least part retains full multiplicities.
The second logarithm converges in its strict cone for all twists, giving the other omission.

At a later scale use \(H=PU\) and \(N_i=J_i\).
Holomorphic continuation from large depth gives v1030 (10) for the Fourier coefficients of the analytic reciprocal of each correction at every positive depth.
At radius \(e^{-r}\), taking depth \(rJ_i/4\) leaves a summable majorant proportional to \(e^{-rJ_i\delta\|g\|_1/4}\) for the series and its inverse.
This proves nonvanishing after twisting and specialization.
The old factors have no punctured disk zeros by separation in the old lattice.
Positive shifts from \(P\) preserve finite fibers and the finite initial ranges required for \(H\).
Thus the two omissions apply here as well.

At either scale exact agreement along an infinite subsequence excludes poles of the quotient and nonzero interior zeros of the reduced triple.
Its initial coefficients have modulus one, so Jensen would give \(\mu_i=0\) eventually there by coprimality.
For finite discrepancy the determinant has a nonzero integral leading coefficient and \(K_i>2b_i\) eventually.
The dilation in v1026 keeps normalized difference coefficients of modulus at least \(e^{-1}\).
Averaging the three Jensen bounds gives a factor \(1/3\) against the radial coefficient arbitrarily close to two, and dilation makes the iterated remainder vanish.
The resulting absolute height bound at depth \(2/K_i\) applies also at \(1/\lfloor K_i/2\rfloor\).
The box size and coefficient bound in C147 v319 (2) are then absolute.
Clearing \(Q_i\) before stabilizing the two short lists preserves this bound.
At each fixed exponent only finitely many possible terms of \(H\) enter the coefficient test.
The constant term of the short denominator survives, and \(Q_*PU=P_*Q\) in the later case is an identity in the formal domain used in (4).

After Laurent cancellation, fixing the minimizing term and sign of the denominator costs one subselection.
In the primitive grading of v1030 (6) a prime dividing all denominator coefficients would also divide the numerator by the integral expansion, contradicting cancellation.
If a prime divided its initial coefficient, the nonzero reduction would have positive order and the Bézout identity (7) would force both \(D\) and \(S\) to vanish modulo that prime.
Repeated division would contradict \(D\ne0\).
Thus the initial coefficient is one.
Outside the null set \(D(\eta)=0\), the two omissions and coprimality exclude all nonzero interior roots of the three polynomials.
Jensen and Fubini give their three zero measures, and separation from both ends gives the conclusion at every phase, including the trivial one.
The normalized presentation keeps the same discrepancy and \(d_i=O(N_i)=o(K_i)\).

Consequently (6) is restored with a larger rank and the original absolute bound on the length before cancellation.
The finite nonempty set of attainable ranks would have a maximum, contradicted by applying this step at that maximum.
There is no need for one subsequence to survive infinitely many steps.

### Source evidence and limits

I checked the selected proved decisions of v1027–v1030 and the independent findings R2610–R2613 including their bindings.
The texts before assessment history with LF endings and a single final LF match the four reviewed SHA-256 digests.
I accept the recorded source evidence at the uses below.
Den09 supplies the logarithmic convention, Hay59 includes circle zeros, and Smy08 gives the measure-one characterization with the recorded multiplicity qualification.
For a gcd \(G\), the original sum equals the reduced sum plus the nonnegative term \(3m(G)\).
Below the gap the reduced sum must vanish, so every irreducible factor having a nonzero nontorsion root occurs in each entry with exactly its multiplicity in \(G\).
The example reduces to \(1,z,1+z\) for any nonzero \(G\).
The proof supplies neither an explicit gap nor an implication from an arbitrary small individual factor to a positive small reduced sum.

I found no unresolved source issue for these applications.
I used the established radial and finite presentation estimates at their reviewed scopes.
I did not repeat all underlying area and Gaussian estimates, reopen the original publications, verify priority or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0345_v1031.md#statement) | All quantifiers, coprimality in the integral ring, zero case and common factors. |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0345_v1031.md#directions) | Rational rank bound, formal domain, quotient rule and transfer in (2)–(4). |
| [Finding](#finding) | [Initial model](../../claims/Yin_C_G0345_v1031.md#first) | Normalization, (5), both branches and the simultaneous data in (6). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0345_v1031.md#next) | Lattice embeddings, (7), truncation, full specializations, absolute bound and maximal rank. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1031.md#scope) | Gcd, multiplicities, example and limits of the implication. |
| [Finding](#finding) | [First scale](../../claims/Yin_C_G0345_v1027.md#statement) | All hypotheses, one subsequence for every fixed multiple and the nonzero model. |
| [Finding](#finding) | [Euler range](../../claims/Yin_C_G0345_v1027.md#euler) | Reflection, multipliers, correction, inversion and absorption in (4). |
| [Finding](#finding) | [Phase law](../../claims/Yin_C_G0345_v1027.md#phases) | Stabilization, integer combinations, summability and orthogonality in (5)–(8). |
| [Finding](#finding) | [Isolated zeros](../../claims/Yin_C_G0345_v1027.md#zero) | Uniform cylinder, translated errors and angular losses in (9)–(10). |
| [Finding](#finding) | [Cusp](../../claims/Yin_C_G0345_v1027.md#cover) | Axis normalization, double coverings and derivative in (11). |
| [Finding](#finding) | [Primitive coefficients](../../claims/Yin_C_G0345_v1027.md#bessel) | Inverse branch, continuity, projection and strictness in (12)–(14). |
| [Finding](#finding) | [First lattice](../../claims/Yin_C_G0345_v1027.md#lattice) | Generation by occupied exponents, positive rank, cone, endpoint transfer and primitivity. |
| [Finding](#finding) | [Comparison of branches](../../claims/Yin_C_G0345_v1027.md#outcomes) | Finite and exact discrepancies compared with the use of v1030. |
| [Finding](#finding) | [Relative model](../../claims/Yin_C_G0345_v1028.md#statement) | Old hypotheses, common subsequence, (1)–(4), truncations and rank. |
| [Finding](#finding) | [Relative products](../../claims/Yin_C_G0345_v1028.md#relative) | Orders, signs, denominator constants, determinant height and Euler bounds. |
| [Finding](#finding) | [Larger group](../../claims/Yin_C_G0345_v1028.md#group) | Old embedding, marked class, order, local finiteness and (6)–(7). |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0345_v1028.md#transfer) | Cancellations, old shifts, simultaneous nonvanishing in (8) and generation from the support of U. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0345_v1028.md#fiber) | Extension, torsion, finite grids and the three changes in (9)–(10). |
| [Finding](#finding) | [Lifted coefficients](../../claims/Yin_C_G0345_v1028.md#bessel) | Primitive linear terms, continuation, orthogonality and (11)–(12). |
| [Finding](#finding) | [Rank increase](../../claims/Yin_C_G0345_v1028.md#count) | Phase selection, integrability, bound on primitive classes, generation and positive new weight. |
| [Finding](#finding) | [Cone hypotheses](../../claims/Yin_C_G0345_v1029.md#statement) | Both series, all characters and depths, zero old measures and arbitrary norm. |
| [Finding](#finding) | [Slow variable](../../claims/Yin_C_G0345_v1029.md#end) | Saturation, unit extremes, three order cases and the formal inverse. |
| [Finding](#finding) | [Inverse germs](../../claims/Yin_C_G0345_v1029.md#lift) | Slow branch, boundary continuation, fast lift and projection in (4)–(5). |
| [Finding](#finding) | [Minimum orders](../../claims/Yin_C_G0345_v1029.md#orders) | Nonlinear terms, growth, damping and integrated integer sum of squares. |
| [Finding](#finding) | [Uniform cone](../../claims/Yin_C_G0345_v1029.md#cone) | Induction, both signs, inverse, transfer, dual norm and cutoff for every fixed multiple. |
| [Finding](#finding) | [Short quotient](../../claims/Yin_C_G0345_v1030.md#statement) | Both alternatives, exact agreement after gcd removal and length before cancellation. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_G0345_v1030.md#lifting) | Signs, dilation, truncation, clearing the denominator and stabilization in (3) and (5). |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0345_v1030.md#reduction) | Laurent cancellation, prime descent, general phases, all three measures and preservation of order. |
| [Finding](#finding) | [Slow denominator](../../claims/Yin_C_G0345_v1030.md#slow) | Twisted inverse, local finiteness, old factors and both omissions in (9)–(10). |
| [Finding](#finding) | [Initial application](../../claims/Yin_C_G0345_v1030.md#first) | Integral change of variables, both logarithms under infinite agreement and all twists. |
| [Finding](#finding) | [First decision](../../claims/Yin_C_G0345_v1027.md#decision-primitive) | Selected proof and independent finding for the initial subsequence. |
| [Finding](#finding) | [Relative decision](../../claims/Yin_C_G0345_v1028.md#decision-relative) | Selected proof and independent finding at bounded truncations. |
| [Finding](#finding) | [Cone decision](../../claims/Yin_C_G0345_v1029.md#decision-directions) | Selected proof and independent finding for both corrections. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0345_v1030.md#decision-reduction) | Selected proof and independent finding for both applications and both branches. |
| [Finding](#finding) | [R2610](Yin_R_G2610_v1.md#finding) | Reviewed text, relationship and coverage of the first scale and lattice. |
| [Finding](#finding) | [R2611](Yin_R_G2611_v1.md#finding) | Reviewed text, relationship and coverage of relative products, transfers and rank. |
| [Finding](#finding) | [R2612](Yin_R_G2612_v1.md#finding) | Reviewed text, relationship and coverage of the cone and specialization. |
| [Finding](#finding) | [R2613](Yin_R_G2613_v1.md#finding) | Reviewed text, relationship and coverage of the uniform length, reduction and omissions. |
| [Finding](#finding) | [Earlier criterion](../../claims/Yin_C_G0345_v1026.md#statement) | Finite discrepancy hypotheses and comparison with exact agreement. |
| [Finding](#finding) | [Initial order](../../claims/Yin_C_G0345_v1026.md#initial) | Choice of minimum, ties and the gap in (4). |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0345_v1026.md#coefficients) | Finite congruences, reflection and both uses of (6). |
| [Finding](#finding) | [Translated comparison](../../claims/Yin_C_G0345_v1026.md#disks) | Both translated scales, errors and exact agreement. |
| [Finding](#finding) | [Least weight](../../claims/Yin_C_G0345_v1026.md#least) | Harmonic means, circle roots and separating directions for every phase. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v1026.md#division) | Multiplicity, tail control, limiting exponential sum and integral quotient. |
| [Finding](#finding) | [Second logarithm](../../claims/Yin_C_G0345_v1026.md#second) | Positive cone after division, absolute convergence and twisting. |
| [Finding](#finding) | [Dilation](../../claims/Yin_C_G0345_v1026.md#comparison) | Order, coefficient loss, contraction, remainder and absolute heights. |
| [Finding](#finding) | [Lifting comparison](../../claims/Yin_C_G0345_v1026.md#rationality) | Local presentation and diagonal tests for (12). |
| [Finding](#finding) | [Signed cone](../../claims/Yin_C_G0345_v1026.md#limits) | Transverse simplex, common power, integral substitution and separation. |
| [Finding](#finding) | [Cusp normalization](../../claims/Yin_C_G0345_v1025.md#lift) | Period, real interval and simple zero. |
| [Finding](#finding) | [Analytic rows](../../claims/Yin_C_G0345_v1024.md#comparison) | Conditions in (5), averaging over three differences and contraction. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0345_v904.md#prefix) | Reflection identity, cutoffs, inversion and ordered estimate (9)–(15). |
| [Finding](#finding) | [Integral products](../../claims/Yin_C_G0917_v22.md#euler) | Recursion for a constant-one integral series. |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0917_v64.md#separate) | Estimate (2) against both kinds of rows and pointwise product inequality. |
| [Finding](#finding) | [Area comparison](../../claims/Yin_C_G0917_v20.md#ahlfors) | Three-value disk normalization and scope of (6)–(7). |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization and coefficient energy for scaled polynomials. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v319.md#local) | Height, truncation, entropy, rank, support box and coefficients in (2)–(3). |
| [Finding](#finding) | [Beta bound](../../claims/Yin_C_G0965_v4.md#three) | Positive arguments, series and strict constant bound. |
| [Finding](#finding) | [Triangle](../../claims/Yin_C_G0965_v4.md#four) | Vertex order and real intervals for the cusp. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered formula after monomial removal including boundary zeros. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322, signed products with monomials and all multiplicities. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), pp. 3–4, integer period and arbitrary later coefficients. |
| [Finding](#finding) | [Covering](../literature/KRS11/Yin_U001.md#cover) | Section 2.3, p. 5, ideal triangle and three punctures. |
| [Finding](#finding) | [Hempel](../literature/KRS11/Yin_U001.md#hempel) | Page 6 after Corollary 2.7, disk derivative bound at complex centers. |
| [Finding](#finding) | [Inspection](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and statement-level coverage. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict disk inequalities and multiplicity. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel and harmonic reproduction. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and primitive divisibility. |
| [Finding](#finding) | [Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial Euclidean algorithm over a field and coefficient identity in III.3.9 and III.3.11. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 §1.3 lifting, ABR01 p. 123 Schwarz lemma and Nat26 (5.12.1) beta integral. |
