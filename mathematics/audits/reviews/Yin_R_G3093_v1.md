---
author: Yin
---

# Degree of the map defined by two products of derivative ratios in C1013 v8

## Finding

At 2026-12-31T09:55 UTC I independently reviewed the entire working [C1013 v8](../../claims/Yin_C_G1013_v8.md#statement) for Sheng Yin.
The SHA-256 of the full file was `07ED44867937605E5E10125DC25A6B144CE63B90ABB2CAFCF16A7FED988B5F1B`.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment supplied the object, research context and adoption history of earlier inputs.
I formed my initial findings from the candidate and the cited mathematical sections of C1013 v1, v2 and v6 with assessment histories excluded.
I then compared the relevant input decisions, review evidence and cited sources.
I received no proof development dialogue or defense of this candidate.

I find the uniform estimate \(e=o(p^2)\), the family with \(e=(p-1)/8\), its infinitude and the stated support property proved under the given hypotheses.
I found no unresolved mathematical or source dependency within that scope.
The estimate gives no explicit rate, and the example leaves the optimal growth open.
This finding concerns the intermediate degree question only and makes no Task assessment.

### The covering and the four fibers

For the marking \(\tau/p\), lattice scaling sends the point to the first row divided by \(p\) in the basis \((\tau,1)\).
Right translation changes the second entry by the first, so even after quotienting by the central sign the periods are \(p\) and one according as the first entry is nonzero or zero modulo \(p\).
The \(n\) cusps of each type account for \(n(p+1)=(p^2-1)/2\) effective cosets.
The elliptic derivative has zeros only at the nonzero points of order two and its pole at the origin.
The theta quotient in v1 has this same divisor, and its common scalar cancels in the ratios.
All nonzero marked multiples here have odd prime order.
At width one the limiting arguments avoid \(1,-1\), and at width \(p\) the two positive indices \(u,2u<p\) in the theta products give precisely the claimed orders and leading signs.

The order matrix in v1 acts on every list on \(T\), including the entry at one.
In the full residue norm the two equal modes at \(\pm1\) leave a lower multiplier of at least \((4/\pi^2-1/4)p\) after subtraction of the other modes.
The input transform has norm \(2\sqrt p\|x\|_2\), and the order column \(B(x)\) of v1 satisfies \(\|2B(x)\|_{\ell^2(\mathbb F_p)}=4\|B(x)\|_{\ell^2(T)}\) since each label in \(T\) gives four residues of equal absolute order.
Thus the lower bound is uniform for both lists and every transversal.
It preserves their rank two and excludes a constant nontrivial monomial.
For \(p=5\) no independent pair exists.

I checked the valence argument for a general nonconstant \(f\).
With \(D_f\) regular points the two divisors in the evaluation argument of v1 both have degree greater than \(2g_0-2\), and their spaces differ in dimension by \(D_f\).
Evaluation is onto, and a separating function gives a basis through degree \(D_f-1\) by interpolation with symmetric coefficients after clearing the discriminant.
This gives \([K:\mathbb C(f)]=D_f\).
Allowing \(g\) to have poles over additional base values still gives Laurent expansions with finite principal parts for every symmetric coefficient.
Each monic irreducible factor of the fiber product vanishes at \((f,g)\) on infinitely many points, hence equals the minimal polynomial.
The tower law gives exponent \(e\), and separability gives exactly \(e\) sheets above a regular graph.

In the coordinate \(w=s^h\), a stabilizer of size \(r\) under rotation forces every Laurent index of \(g\) to be divisible by \(r\).
Conversely the resulting germ in \(u=s^r\) has all \(h/r\) rotations distinct over the punctured base.
Comparison in a common root of \(w\) separates different orbits by their first differing terms, even at a shared limiting value or pole.
Each orbit therefore adds one disk, and different choices of a germ change its parameter by a root of unity.
The resulting surface is Hausdorff and is the continuous image of the compact connected source.
A nearby point on this disk counts \(r\) sheets for each point above its center, giving (3).
Orders multiply by \(r\), and the logarithm of the normalized unit \(f^{-B}g^A\) is a local pullback with first nonzero index divisible by \(r\).
Its coefficients are the determinants against \((A,B)\).
Two independent rows and their negatives give four distinct oriented rays, and every preimage of their four image points must be a width \(p\) cusp.

### Orders, norms and support

For \(D_\eta\) the zero sum removes the common scaling and the sign of a simultaneous change of marking.
The classes \(\pm as\) contribute exponent \(-4\eta_s\), and the doubled classes give the shifted term \(+\eta_{s/2}\) at label \(s\).
This verifies (4) for arbitrary integral arrays of sum zero.
The two halves of the Bernoulli identity give \(W=-\mathcal A J\) after cancellation of the constant.
The permutation in \(J\) leaves a lower norm bound of three.
For \(\mathcal A\) the constant eigenvalue is \(-(p-1)/24\), and on the invariant space of mean zero the equal first modes leave a positive multiplier at least \(2/\pi^2-1/6\) before the factor \(p/4\) in v6.
The even extension and Fourier transform multiply the input norm by \(\sqrt{2p}\), and the output extension multiplies it by \(\sqrt2\).
Consequently inversion works over the rationals on the full space and on the space of sum zero.
For any nonzero meromorphic function whose divisor is supported on these cusps the quotient of its \(L\)-th power by the matching integral product is constant.
Taking absolute values proves equality of all leading magnitudes, including the values at order zero.

The product of \(s^j\) over the \(r\) roots of \(u\) is a constant times \(u^j\), and the unit product remains a unit by rotation invariance.
This sums upstairs orders once in the norm, giving \(Le\Delta_D\) by (3), so \(U^e\) is a constant times the pulled back norm.
At either of the two opposite base points the norm is finite and nonzero.
The norm varies since its divisor is nonzero, and taking a positive power preserves the first varying index at a unit in characteristic zero.
In (4) only one label contributes at the least eligible degree, with nonzero coefficient after clearing denominators.
This proves (7) with one positive integer \(l_i\) for the entire fiber, regardless of the choice of clearing integer.

A failure of uniformity supplies a single sequence with fixed \(0<\varepsilon<1/4\) and \(e\ge\varepsilon p^2\).
Then \(l_i e\le n^2\), and each fiber retains at least \(\varepsilon p^2-n\varepsilon p\) in multiplicity from indices with \(r_a\ge\varepsilon p\).
Each contributes at most \(n\), giving at least \(\varepsilon p\) such labels.
For \(p>R\) each pair of nonzero Fejér frequencies and one label determine at most one matching representative by the congruence in the mean square.
All weights are bounded by one, and on the separated labels the deviation has magnitude at least \(|S|/2\).
Averaging over the full field gives \(\varepsilon |S|^2/4\le(2R-2)^2|S|\).
Applying this to the opposite supports gives (8) with dependence only on \(\varepsilon\).

### Constancy of the coefficient lists

Passing diagonally over the countable character lattice fixes eventual membership in the relation group.
Primality makes the group saturated because each fixed nonzero multiplier is eventually invertible.
Splitting off a primitive vector by integer operations leaves a saturated subgroup on the remaining coordinates, which proves the asserted basis extension.
The annihilator torus is connected of dimension \(h-\operatorname{rank}\Lambda\), positive since no individual coordinate character is trivial.
A finite basis puts every sample on that same torus eventually.
The character averages converge by the congruence test, and the product kernels of integral one concentrate at zero by the geometric sum bound.
Uniform continuity thus gives convergence for every continuous test function and eventual sampling of every fixed nonempty relative neighborhood.

Distinct labels modulo sign exclude triviality of the difference and sum characters for two different coordinates.
All cuts are consequently proper in the torus, and the odd prime and nonzero multiplier \(a\) keep the samples off them.
The finitely many integer translates meeting the cube give rational polyhedra in affine spaces of the stated dimension.
On each open cell the two expressions in (9) have degree at most six and vanish at all samples by (5)–(7).
A basis of evaluations on the open cell stays independent under small simultaneous perturbations by continuity of its determinant.
Every sufficiently large level meets all the chosen neighborhoods on every cell.
This establishes the polynomial identities even for varying coefficients.
The domain property gives a vanishing factor for each product on each cell.
A single subsequence fixes these finitely many choices.

The resulting systems are rational and linear because the minima have fixed affine expressions on each cell.
A difference of solutions vanishes in the Bernoulli combination on the dense open cells and hence on the entire torus.
Testing the nonzero samples at any one sufficiently large level then kills the extended difference by invertibility of \(\mathcal A\).
Both lists are therefore fixed rational vectors in their enumerated positions.
A single \(M>0\) makes both exponent arrays even and integral throughout the subsequence.

### Exact phases, descent and the equation

Expanding \(\mathcal A_1(E)=MW_1^D\) gives \(\sum s^2E_s/p=2MW_1^D+\sum sE_s\), an even integer since the orders are integral.
Together with \(\sum E_s=0\) this satisfies both conditions of Str23 for odd \(p\).
I checked the printed formulas for the row action and translation.
The row \((s/p,0)\) becomes \((as/p,s)\), and applying Lemma 2.13(3) with shift \((0,s)\) gives the sign \((-1)^s\) and the phase \(\exp(\pi ias^2/p)\).
The reduced first coordinate \(d(as)/p\) lies strictly between zero and \(1/2\).
All intervening signs disappear by evenness, the exponential product is one by (10), and the common multiplier and the factors \(i\) cancel by the zero sum.
Thus (11) has leading coefficient exactly one in the indicated parameter at every such cusp.
Comparing the germs at \(c_1\) after taking the power \(L\) gives the global identity with the signed \(M\)-th power of \(D_{L\eta^D}\).
This also excludes any extra divisor at width one.

For each fixed level the entire opposite fiber has value one.
The complement of the inverse image of a sufficiently small neighborhood of one is compact, and its image under \(\pi\) misses the chosen base point.
On nearby fibers equality of the \(e\)-th powers therefore gives equality of the values by local injectivity.
The average over \(e\) sheets extends meromorphically because the rotation sum at each point retains only multiples of its local index.
Its pullback agrees on an open set and hence globally.
Pullback of divisors is injective by surjectivity and positive local indices, giving the two divisors \(M\Delta_D\) downstairs.

Each pole divisor has degree \(M\), so the symmetric product on \(Y\) bounds the minimal degree in either order by \(M\).
Primitive divisibility over the unique factorization domain \(\mathbb C[X]\) identifies the kernel, and interchanging variables gives the same generator up to a scalar.
Both degrees are positive because both functions are nonconstant.
Conjugating coefficients in the real Laurent expansions gives another relation, and normalization of the same coefficient forces the generator to be real.

### Specialization and the four values

The positive and negative samples from \(E_1,E_2\) force a boundary of the positive set of \(Q_A\) by connectedness.
Density and finiteness of cells give a positive cell with a zero in its lifted closure.
There \(Q_A\) extends affinely, and \(Q_B\) vanishes on the cell and its closure by density of the samples in \(E_1\).
The two progressions in (12) enumerate each eligible positive index once, including when a label is replaced by its negative.
Their binomial coefficients are fixed because \(M\) and both arrays are fixed.
On a compact relative neighborhood in the cell the increments have a positive common lower bound and grow uniformly with \(l\).
With nonnegative initial orders this bounds both the number of eligible indices and each multiplicity below any fixed cutoff.
In particular each affine group has a finite row.

A countable union of proper affine coincidence sets has measure zero in the affine span, whose dimension is positive.
Choose a point in the cell outside this union.
The nearest samples in the cell converge to it by eventual sampling of every neighborhood.
For a fixed group only finitely many competitors can meet its range on a compact neighborhood there, and shrinking the neighborhood separates all of them from that group.
At these samples the coefficient at the integral exponent \(pF(u)\) in the substituted equation therefore gives the exact row equation eventually.
A basis has at most \((M+1)^2\) rows, so taking the largest threshold for this basis suffices for every row and the same polynomial column at that level.
No boundedness of the coefficients of \(P_p\) is needed.

Both the zero face and the cell have rational points by solving the active rational equalities and retaining the strict inequalities.
At the face point \(u_0\) each summand is nonnegative, so only zero increments with \(l=0\) and the corresponding endpoint coordinate can survive with positive multiplicity.
At \(u_1\) these increments become positive integers after scaling by \(N\).
Equality on the affine span implies equality at both points, and the bound at \(u_1\) makes every regrouping at a fixed new degree finite.
The surviving series are exactly (13) with integral product exponents.
All coefficients of the substituted polynomial vanish, giving (14) as a rational identity.
The initial order of \(R_A\) is strictly positive and its remaining factor is a unit.

Transcendence of \(R_A\) transports the irreducible polynomial over \(\mathbb C(X)\) to the field \(\mathbb C(R_A)\).
Its root \(R_B\) therefore gives exactly the same primitive kernel.
Intersecting both kernels with the real polynomial ring and taking fraction fields gives the asserted real field isomorphism.
Lüroth applies over \(\mathbb R\) since the field contains \(R_A\) and is inside \(\mathbb R(z_0)\).
The transported generator is a nonconstant meromorphic function on \(\mathcal X\).
Its Laurent series at the indicated cusps are real even when a denominator vanishes there, by division in the Laurent field.

Surjectivity and disjoint divisors make the two chosen zeros and two poles on the parameter sphere distinct.
All preimages are width \(p\) cusps, so their parameter values are real or infinity.
After the real fractional linear change, the zeros and poles of both \(R\) and \(R-1\) remain supported there.
At order zero the leading magnitudes of \(R\) above \(1,c\) force \(c=-1\) by reality and distinctness.
Those of \(R-1\) above \(0,-1\) would then be one and two.
This contradiction excludes every sequence witnessing failure of the uniform estimate.

### The coset family and local degree

The exponent of the finite multiplicative group is attained by combining its prime power parts and is at least \(p-1\) by the root count, giving cyclicity.
In the quotient of order \(4m\), odd \(m\) puts the involution \(k\) outside \(H\) and in \(\rho^2H\).
Thus the proposed \(T\) is a transversal.
A lift with first row \((b,0)\) modulo \(p\) normalizes the effective group and multiplies the first row of a cusp chart by \(b\) modulo \(p\).
This gives the automorphism of the compact curve with the asserted action on labels.
Oddness gives \(H_{-s}=H_s\) and \(H_{ks}=-1/H_s\).
The two products are invariant under \(H\), and \(\rho\) takes them to \((h_z,(-1)^m/h_x)\).
The four order vectors are successive quarter turns of a nonzero vector, since a zero vector would annihilate both order columns everywhere.
Invariance fixes the map to the normalized image on the regular graphs and hence everywhere.
The rays exclude any further cusp in the fiber of \(c_1\), and its nonzero orders exclude every other type of point.
Transitivity on the \(m\) cusps equalizes the local indices, proving \(e=mr\).

For \(v\) of order eight, \(v^2+v^{-2}=0\) gives \((v+v^{-1})^2=2\), so \(2\in G^2=H\cup kH\).
Consequently the permutation \(s\mapsto s/2\) acts by the same sign \(\sigma\) on both extended arrays.
At the identity the first logarithmic vector is \((-(4-\sigma),0)=(c,0)\).
If \(B\ne0\), then \(\det((A,B),(c,0))=-Bc\ne0\) forces \(r=1\).

If \(B=0\), then \(A\ne0\) and the first label of the other support has \(1<j\le n\).
Since \(j+1<p\) and \(2j>j+1\), the two coefficients are the indicated array entries, with \(b\ne0\) and \(b'/b\in\{0,1,-1\}\).
Taking a local root of a unit works also for a negative \(A\).
The equality of the first function in the two coordinates implies that \((w\circ\pi)/u^r\) has \((A/r)\)-th power one, so is constant.
Hence \(r>1\) would divide \(j\) and force the next coefficient \(\zeta(b'-jcb/A)\) to vanish.
On \(T\) the squared norm equals \(m(A^2+B^2)\), and division by \(\|x\|_2=\sqrt m\) in the lower bound of v1 gives \(|A|\gg p^{3/2}\).
As \(j\le n\) and \(|c|\le5\), the resulting ratio \(jc/A\) has magnitude strictly between zero and one for sufficiently large \(p\).
This excludes ramification in the second case as well.

Disjoint supports of size \(m\) give the asserted lower bound for each nonzero integral combination.
The required multiple \(a\equiv3\bmod8\) exists because the excluded product is odd.
Then \(a^4\equiv17\bmod32\), so \((a^4+1)/2\) is \(9\bmod16\) and avoids every excluded prime.
Each prime divisor gives order eight for \(a\), so it is \(1\) or \(9\bmod16\), with at least one of the latter type.
This proves infinitude.

### Source evidence and limits

I checked the cited decisions and the relevant scopes of R3071–R3074 and R3086–R3087 after forming my findings.
With one final LF the mathematical bodies preceding the assessment histories match the recorded digests for v1, the display check of v2 and the clarified v6.
My use of v1 extends its generic fiber calculation to arbitrary independent lists by the argument above.
I use only the progression calculation from v2 and the order matrix and progression indexing from v6.
The lower bound for full equations plays no role in the degree comparison.

I accept the surface statements in Mil97 version 1.31, pp. 18–22, and the quotient and derivative facts at the cited source units' scope.
I checked the valence, symmetric product and dimension statements on pp. 19–22.
For Str23 I checked the published convention, the sufficient direction of Theorem 1.2 and the exact transformation statements on pp. 96–97 and 102–104, including the rendered signs.
The definition on p. 102 applies because the first coordinate always remains nonintegral.
The alternative sign mentioned in the source audit cancels in the zero sum product.
For Mil22 I checked Theorem 9.19 over an arbitrary field and 9.20–9.23 on printed pp. 153–154 in the Kea Books edition.
I accept these external results at statement and applicability depth without a full review of their source proofs.
I also checked the cited finite group attribution, integer Smith form statement and retained Fejér kernel formulas.
The local arguments prove the cyclicity and lattice assertions directly and use only qualitative convergence, avoiding the quantitative error identified in the Tao10 audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v8 Question](../../claims/Yin_C_G1013_v8.md#origin) | I checked the distinction between generic degree and the cost of the full equation. |
| [Finding](#finding) | [C1013 v8 Statement](../../claims/Yin_C_G1013_v8.md#statement) | I checked uniformity in both lists, the root and the transversal, both degree conclusions, infinitude and support. |
| [Finding](#finding) | [C1013 v8 Branches](../../claims/Yin_C_G1013_v8.md#branches) | I checked the field degree, orbit disks, multiplicities and four distinct rays. |
| [Finding](#finding) | [C1013 v8 Orders](../../claims/Yin_C_G1013_v8.md#orders) | I checked the rational inverse, the progression signs and the leading magnitudes. |
| [Finding](#finding) | [C1013 v8 Norm](../../claims/Yin_C_G1013_v8.md#descent) | I checked the norm orders and the common first varying index factors in (7). |
| [Finding](#finding) | [C1013 v8 Supports](../../claims/Yin_C_G1013_v8.md#support) | I checked the large indices and the full field mean square in (8). |
| [Finding](#finding) | [C1013 v8 Torus](../../claims/Yin_C_G1013_v8.md#torus) | I checked saturation, dimension, eventual containment and convergence. |
| [Finding](#finding) | [C1013 v8 Coefficients](../../claims/Yin_C_G1013_v8.md#coefficients) | I checked the cuts, degree six interpolation and uniqueness of both rational lists. |
| [Finding](#finding) | [C1013 v8 Phases](../../claims/Yin_C_G1013_v8.md#phase) | I checked (10), the exact constants in (11), the divisor and descent of each function. |
| [Finding](#finding) | [C1013 v8 Equation](../../claims/Yin_C_G1013_v8.md#equation) | I checked both degree bounds, primitivity and reality of the normalized generator. |
| [Finding](#finding) | [C1013 v8 Series](../../claims/Yin_C_G1013_v8.md#series) | I checked the lifted cell, local finiteness, separation and finite row basis. |
| [Finding](#finding) | [C1013 v8 Specialization](../../claims/Yin_C_G1013_v8.md#specialization) | I checked rational points, nonnegative face orders and the coefficient sums in (14). |
| [Finding](#finding) | [C1013 v8 Parameter](../../claims/Yin_C_G1013_v8.md#values) | I checked the real field identification and the contradiction at four values. |
| [Finding](#finding) | [C1013 v8 Cosets](../../claims/Yin_C_G1013_v8.md#diamonds) | I checked the action, the entire fiber and its common index. |
| [Finding](#finding) | [C1013 v8 Local index](../../claims/Yin_C_G1013_v8.md#linear) | I checked both cases, the norm estimate, the support count and the prime construction. |
| [Finding](#finding) | [C1013 v8 Scope](../../claims/Yin_C_G1013_v8.md#limits) | I checked the qualitative scope and the remaining gap in growth rates. |
| [Finding](#finding) | [C1013 v1 Notation](../../claims/Yin_C_G1013_v1.md#statement) | I checked the derivative ratios and the original restricted pair. |
| [Finding](#finding) | [C1013 v1 Charts](../../claims/Yin_C_G1013_v1.md#charts) | I checked the marking, effective row action, cusp widths and parameters. |
| [Finding](#finding) | [C1013 v1 Products](../../claims/Yin_C_G1013_v1.md#products) | I checked (7) and its extension to ratios of arbitrary marked derivatives. |
| [Finding](#finding) | [C1013 v1 Valence](../../claims/Yin_C_G1013_v1.md#degree) | I checked the field basis for a general nonconstant meromorphic function. |
| [Finding](#finding) | [C1013 v1 Generic product](../../claims/Yin_C_G1013_v1.md#integral) | I checked the minimal factor power allowing extra exceptional values. |
| [Finding](#finding) | [C1013 v1 Order columns](../../claims/Yin_C_G1013_v1.md#matrix) | I checked (9) on all lists and its use on the coset indicators. |
| [Finding](#finding) | [C1013 v2 Progressions](../../claims/Yin_C_G1013_v2.md#products) | I checked the two signed progressions and the shifted exponent. |
| [Finding](#finding) | [C1013 v6 Bernoulli matrix](../../claims/Yin_C_G1013_v6.md#matrix) | I checked (7)–(8), including the eigenvalue on constants and invertibility. |
| [Finding](#finding) | [C1013 v6 Comparison](../../claims/Yin_C_G1013_v6.md#applications) | I checked the derivative ratio application as context for the separate equation bound. |
| [Finding](#finding) | [C1013 v1 Decision](../../claims/Yin_C_G1013_v1.md#decision-modular-products) | I checked the selected charts, field degree and order estimate. |
| [Finding](#finding) | [C1013 v2 Decision](../../claims/Yin_C_G1013_v2.md#decision-radial-projections) | I checked the selected product calculation. |
| [Finding](#finding) | [C1013 v6 Decision](../../claims/Yin_C_G1013_v6.md#decision-prime-level-units) | I checked the selected matrix and cusp scope. |
| [Finding](#finding) | [Str23 marking](../literature/Str23/readme.md#marked) | I checked the model with the upper right congruence and the marking at infinity. |
| [Finding](#finding) | [Str23 units](../literature/Str23/Yin_U001.md#units) | I checked the sufficient congruences for the odd prime level. |
| [Finding](#finding) | [Str23 expansions](../literature/Str23/Yin_U001.md#expansion) | I checked the row reduction and the scope of the unspecified phase. |
| [Finding](#finding) | [Str23 scope](../literature/Str23/Yin_U001.md#scope) | I checked the sign qualification and depth of the unit theorem. |
| [Finding](#finding) | [Str23 p. 97](../../literature/pdf/Str23.pdf#page=3) | I checked (1.2)–(1.4) and Theorem 1.2. |
| [Finding](#finding) | [Str23 p. 102](../../literature/pdf/Str23.pdf#page=8) | I checked the domain of the rational rows. |
| [Finding](#finding) | [Str23 p. 103](../../literature/pdf/Str23.pdf#page=9) | I checked Lemma 2.13(1)–(4) and (6) for the exact phase. |
| [Finding](#finding) | [Str23 p. 104](../../literature/pdf/Str23.pdf#page=10) | I checked (2.7) and the alternate marking in Remark 2.14. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked the order sum, valence and symmetric product on compact connected surfaces. |
| [Finding](#finding) | [Mil97 cusps](../literature/Mil97/Yin_U001.md#cusps) | I checked the quotient and the effective period in the local parameter. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked oddness, scaling and the elliptic divisor used in the ratios. |
| [Finding](#finding) | [Mil97 p. 19](../../literature/pdf/Mil97.pdf#page=19) | I checked Proposition 1.12(a), Corollary 1.13 and Proposition 1.14. |
| [Finding](#finding) | [Mil97 p. 20](../../literature/pdf/Mil97.pdf#page=20) | I checked Proposition 1.16 for each order of the two functions. |
| [Finding](#finding) | [Mil97 pp. 21–22](../../literature/pdf/Mil97.pdf#page=21) | I checked Theorem 1.20 and Corollaries 1.21–1.22 for evaluation in v1. |
| [Finding](#finding) | [Tao10 kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked the multiplier and the restriction to qualitative approximation. |
| [Finding](#finding) | [Tao10 Proposition 9](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | I checked the product formula and normalization in the proof. |
| [Finding](#finding) | [Sta16b Smith form](../literature/Sta16b/readme.md#smith) | I checked the attribution and the limited scope of the recorded integer case. |
| [Finding](#finding) | [Sta16b v2 p. 2](../../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) | I checked Theorem 2.1(4) for the integer ring. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | I checked the cited one variable field theorem. |
| [Finding](#finding) | [Mil22 p. 153](../../literature/pdf/Mil22.pdf#page=163) | I checked Theorem 9.19 with real constants. |
| [Finding](#finding) | [Mil22 p. 154](../../literature/pdf/Mil22.pdf#page=164) | I checked 9.20–9.23 for both primitive kernels. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the attribution for cyclicity. |
| [Finding](#finding) | [Mil22 p. 65](../../literature/pdf/Mil22.pdf#page=75) | I checked the invocation in the proof of Proposition 4.19. |
| [Finding](#finding) | [Construction](../../strategies/Yin_S_G0077.md#mechanism) | I checked the origin of the derivative ratios only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited research context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the distinction from the unrestricted measure question. |
| [Finding](#finding) | [R3071](Yin_R_G3071_v1.md#finding) | I compared the prior scope for the charts, field degree and order matrix. |
| [Finding](#finding) | [R3072](Yin_R_G3072_v1.md#finding) | I compared the input digest and the same three interfaces. |
| [Finding](#finding) | [R3073](Yin_R_G3073_v1.md#finding) | I compared the prior check of the theta progressions. |
| [Finding](#finding) | [R3074](Yin_R_G3074_v1.md#finding) | I compared the prior check of the shifted index. |
| [Finding](#finding) | [R3073 layout](Yin_R_G3073_v1.md#display-layout) | I matched the v2 body digest after the display edit. |
| [Finding](#finding) | [R3074 layout](Yin_R_G3074_v1.md#display-layout) | I checked the same input identification. |
| [Finding](#finding) | [R3086](Yin_R_G3086_v1.md#finding) | I compared the prior row and order checks. |
| [Finding](#finding) | [R3087](Yin_R_G3087_v1.md#finding) | I compared the prior Fourier norm calculation. |
| [Finding](#finding) | [R3086 clarification](Yin_R_G3086_v1.md#clarified-inputs) | I matched the revised v6 digest and cusp scope. |
| [Finding](#finding) | [R3087 clarification](Yin_R_G3087_v1.md#clarified-inputs) | I checked the same revision and restriction. |
