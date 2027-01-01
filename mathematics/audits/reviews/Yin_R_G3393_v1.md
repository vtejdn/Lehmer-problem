---
author: Yin
---

# Radical corrections to power sums modulo a prime

## Finding

At 2027-01-01T17:46 UTC I found no gap in the full proof of [C1036 v1](../../claims/Yin_C_G1036_v1.md#statement), including both bounds in (3) and both Frobenius comparisons.
The reviewed working file has SHA-256 `2EAEE7951F10685CD7D6F9432755FB7D38E2C6063DEBA36A430AA80FED150351`.
Sheng Yin is the human record author.
I acted as an isolated Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its fixed inputs before consulting their decisions, selected reviews and literature inspections.
I received no proof-development discussion or author defense.
This finding concerns the intermediate implication under (1) and (2) and makes no Task assessment.

### Records and the two actions on roots

Removing a power of \(X\) leaves the circle integral unchanged.
The centered Jensen formula adds the interior zero corrections to the logarithm of the remaining constant term, giving the full root sum with \(\log|c|\) and permitting zeros on the circle.
For units the sum of logarithms over all embeddings vanishes, so inversion preserves height and integer powers scale it by the absolute exponent.
In particular \(d h_0=\mu\).

The coefficient bound \(2\binom ji\) at measure at most \(\log 2\) gives finiteness at each bounded degree and the constant two gives attainment of a positive minimum.
Shrinking strict records consequently have degrees tending to infinity.
At a strict decrease below \(\log 2\) a minimizer is monic up to sign, has no removable zero and has constant coefficient of modulus one.
Additivity would give a smaller-degree positive competitor from a proper factorization.
Once \(e^\mu\) is below the positive root of \(X^3-X-1\), Smy71 applies to the resulting nonzero algebraic integer distinct from one.
This justifies eventual reciprocity.

For \(x\in\Omega\) and \(B_0=\mathbb Q(x^r)\) with \(r>0\), the extensions of each embedding of \(B_0\) give the same modulus on \(x\).
Thus the unit \(z=N_{\mathbb Q(x)/B_0}x\) satisfies \(\mu=[B_0:\mathbb Q(z)]m(P_z)\).
A proper subfield would violate strict decrease, even if \(m(P_z)=\mu\).
If two distinct conjugates had torsion quotient, taking the power given by its order would merge their images and lower the degree.
Applying this also to the inverse of one root shows that a torsion product occurs only within an inverse pair.
Positive measure and irreducibility exclude fixed points of inversion.

The compressed degree in C345 v270 is therefore \(d\), with two roots per label.
Its bound on \(u\) makes \(b=d/(2u)\ge9\) uniformly for large \(d\) at fixed \(M\), including \(u=1\).
I checked the passage from independent alternating actions on the labels to the following actions on the roots.

* If a kernel element has nonconstant signs on a block, choose a triple meeting both signs there.
  Its commutator with a lift of the cycle on that triple flips precisely two pairs.
  Conjugating gives every double flip supported on any one block.
  Subtracting a flipped relation meeting a nonzero coordinate would give a nonzero relation on at most two labels, contrary to the whole-block restriction.
* If every kernel sign is constant on each block, the fourth power of a lift of a three-cycle acts only on its three pairs.
  Two supported lifts differ by a kernel element with support smaller than a block and hence coincide.
  The square of the product of the lifts of \((1\,2\,i)\) and \((1\,2\,j)\) for distinct \(i,j>2\) is likewise trivial since its support is at most four.
  Following label \(1\) through this square gives the product of the two transport signs from \(1\) to \(2\), so they agree.
  These generators act by pure permutations in the resulting orientation and fix all roots over other blocks.

In the oriented case each half belongs to an orbit of size \(2u\), so its product \(\theta_B\) has degree at most \(2u<d\) and measure at most \(2ub h_0=\mu\).
Strict decrease forces measure zero and the nonzero unit is torsion.
Indeed its positive powers have bounded degree and measure zero, so coefficient finiteness forces repetition.
The resulting block relation has coefficient one on the omitted coordinate, which gives integral generation.
Any relation among retained classes extends by a zero on every block, so the equal absolute coefficients in C345 v270 force all coefficients to vanish.
This gives a basis over \(\mathbb Z\) in each alternative.
Consequently (1) gives a unique integer vector outside \(p\mathbb Z^s\), and the residual factor in (4) is torsion since its \(p\)-th power is torsion.
All points are units because the chosen radicals and their inverses satisfy monic integral equations.

### Extraction and coordinate estimates

For \(\beta^p=x_i\) and \(t=[K_i(\beta):K_i]\), the relative norm has positive height \(t h_0/p\) and degree at most \(d\).
Comparison even at degree \(d\) gives \(\mu\le t\mu/p\), so \(t=p\).
Since \([L:K_i]\) divides \(d!\), the tower through \(K_i(\beta)\) forces degree \(p\) over \(L\) as well.

Joint restriction to \(L\) and to the cyclotomic field embeds \(\operatorname{Gal}(F/K_i)\) into the product of the two restriction groups.
The kernel of restriction to \(L\) is central because the cyclotomic component is abelian.
If \(\beta\in F\), this kernel acts transitively on the roots of \(X^p-x_i\).
An element fixing \(K_i(\beta)\) commutes with the kernel and thus fixes the entire orbit of \(\beta\) and every ratio of two orbit elements.
The fixed field \(K_i(\beta)\) contains \(\zeta\), so \([K_i(\zeta):K_i]\) divides \(p\) and is at most \(p-1\).
This forces \(\zeta\in K_i\), contradicting \(p-1>d\).
The argument allows arbitrary common factors of the torsion orders with \(p\).

Every automorphism of \(L\) extends to \(F\) since the transformed minimal polynomial of \(\zeta_q\) divides \(X^q-1\).
The four conjugate factors give \(h(V)\le4h(U(a))\), and the extensions ensure \(V\in F^{\times p}\) whenever \(U(a)\in F^{\times p}\).
The overlapping flips leave precisely \(4a_i\) at \(i\).
In the oriented case the omitted exponent is zero and the two double transpositions cancel all remaining terms except \(2a_i\) at \(i\) and \(-2a_i\) at \(j\).
There are enough distinct labels for both choices.
The pure alternating subgroup fixing \(i\) carries \(x_i/x_j\) to each of the other ratios, whose product over all \(k\ne i\) is \(x_i^b/\theta_B\).
Their common height is at least \(b h_0/(b-1)\).
If \(U(a)\in F^{\times p}\) and \(p\nmid a_i\), coprimality with \(4a_i\) or \(2a_i\) gives \(x_i\in F^{\times p}\) in the flip case or makes every ratio a \(p\)-th power in the oriented case.
In the latter case \(F\) contains a \(p\)-th root of \(\theta_B\) and \(b<p\), again forcing \(x_i\in F^{\times p}\).
Thus (5) holds since the two formulas for \(V\) give respectively \(h(U(a))\ge |a_i|h_0\) and \(h(U(a))\ge |a_i|h_0/2\) for every retained coordinate.
Dividing by \(p\) and minimizing absolute values coordinatewise gives (6) for arbitrary signed lifts.

### Rotations, localization and finite differences

The rotation vectors form a linear subspace over \(\mathbb F_p\) since \(\zeta\) is fixed over \(F\).
A proper image would have a nonzero annihilating vector whose lifted exponents give a product of the radicals fixed by the entire splitting group of \(H/F\).
That product would belong to \(F\), contradicting (5) after taking its \(p\)-th power.
The negative sign in the chosen action gives the positive exponent in (7) for inverses.
The weights and the torsion factors lie in \(F\).

Each moment divided by \(p\) lies in \(H\) and is integral by (2) in \(K\), so the rotated congruences hold globally in \(\mathcal O_H\) without any inclusion assumption on \(K\) and \(H\).
At a single fixed prime above \(p\), every rotation multiplies each point by a factor reducing to one.
This argument requires no stability of the prime under rotation.
The polynomial discriminant is a unit there, so all original differences are units.
Inversion preserves separation because every point is a unit.

Each linear factor of \(U_g\) is comaximal with each linear factor of \(V_g\) over \(A\).
Multiplying the inverse identities first against one factor and then against the opposite product proves comaximality of the products even with collisions within either product.
Reduction of the separating polynomial modulo the monic product preserves its values and gives degree below \(n\).
Thus \(T e_g\) uses only powers \(1,\ldots,n\), and its possibly varying coefficients give (7) on the same set \(E_\gamma\) for every \(g\).

Condition (1) excludes every extra point from \(C_0\), leaving the single unit \(w_\gamma\gamma^{-1}\).
Each \((\zeta^t-1)/\pi\) for \(1\le t<p\) reduces to \(t\), and the product formula at one gives \(pA=\pi^{p-1}A\) even with further ramification.
Each forward difference multiplies the character by \(\zeta^{a_i}-1\).
Dividing the mixed difference at zero by \(\pi^{|\lambda|}\) leaves a positive power of \(\pi\) on the ideal side precisely for the required range \(|\lambda|<p-1\).
Reduction gives (8), including the constant moment and coordinates equal to zero.

### Support, constants and boundary cases

The indicator polynomial at zero has moment \(\bar C_0\ne0\) over \(k\).
The support lies in the prime field in each coordinate, so \(X_i^p=X_i\) there even if \(k\) is larger.
The first monomial with nonzero moment in graded lexicographic order has degree \(D\ge p-1\) and each exponent at most \(p-1\).
In a relation among its divisors, multiplying by the complementary monomial of the largest term takes every smaller term strictly below \(X^\nu\) in the same order.
Applying the functional rules out the relation and gives \(N\) independent evaluation rows.

On a slice of a coordinate of exponent \(m\), the rank is at most \(N/(m+1)\), including on the zero slice.
Every subset of the chosen rows is independent, so each value can occur at most that often.
Filling the \(m+1\le p\) smallest centered absolute values to capacity minimizes the sum under this constraint.
For \(m+1=2l\) and \(2l+1\) the respective sums before multiplication by the capacity are \(l^2\) and \(l(l+1)\).
This includes the endpoint \(m=p-1\) and gives \(\sum_{a\in S_0}\rho(a)\ge mN/4\).
The quadratic terms in the product for \(N\) contribute at least \(D(D-m)/2\) since \(\sum_i\nu_i^2\le mD\).
As \(m\ge1\), this gives \(mN\ge mD+D(D-m)/2\ge D^2/2\).

Each nonzero supported vector needs a distinct extra point, even when other coefficients cancel.
Since \(\rho(0)=0\), passing to the nonzero vectors preserves the sum.
There are at least \(N-1\ge D\ge p-1\) extra points per original residue, and (6) gives at least \(h_0D^2/(16p)\) in height there.
The \(d\) classes are disjoint, and any points outside them have nonnegative height.
Summation proves the total bound \(\mu(p-1)^2/(16p)\).
Only the block inputs and the size requirement on \(b\) enter the threshold in \(d\).

The traces \(T_j\) are rational algebraic integers, so the binomial identity in characteristic \(p\) gives \(T_{pj}\equiv T_j^p\equiv T_j\) modulo the full ideal.
The forward powers cost \(p\mu\) and have classes in \(\Gamma\), excluding them from (1).
One radical per root costs \(\mu/p\) and satisfies (1) since the retained basis vectors, the negative block sums and their negatives are all nonzero modulo \(p\).
Both constructions give distinct points disjoint from the original orbit by power preservation or extraction and the different positive heights.
Injectivity of Frobenius in each residue field gives cancellation for the second construction, while its \(d\) extra points fall short of \(d(p-1)\) for (2).

### Inputs and limits of verification

I found the cited source evidence adequate for these uses.
I checked the statement and applicability of the recorded passages, including the distinction between the Haar convention in Den09 and the centered identity in Hay59.
The degree divisor in the height comes from Smy08.
I used the finite splitting field and cyclotomic statements in Mil22 at the recorded scope.
I did not re-audit the original source proofs.

I checked the selected decisions and relevant findings for the fixed project inputs after the initial review.
For the structural theorem I used the reviewed primitive-action alternatives and classical exclusion underlying C345 v270.
At two independent labels the joint degree is at most \(2db\) and \(d^2\), and the exponent in AD99 is \(2(3(3!)^2-2)=212\).
The resulting block bound excludes a second minimal block system by the intersection count and excludes a diagonal linkage by equality of point stabilizers across linked blocks.
The frame argument on the smaller of the column and relation configurations bounds the internal relation space by one dimension.
A supported perfect lift fixes every outside root and acts trivially on any internal relation line.
Averaging lifts a fixed class to an invariant vector, so the restriction of a global relation has constant absolute coordinates throughout the block.
I checked these interfaces at the selected versions without repeating the underlying classification proofs.
The phase comparison supplies context only.
The estimates require the specified radical condition, root-of-unity weights and squarefree reduction of the polynomial at the indicated prime.
They give no general bound for arbitrary correcting points and no resolution of the unrestricted measure question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v1 statement](../../claims/Yin_C_G1036_v1.md#statement) | I checked all record, field, prime, weight and exponent hypotheses and both conclusions of (3). |
| [Finding](#finding) | [C1036 v1 context](../../claims/Yin_C_G1036_v1.md#origin) | I checked the two costs and the scope of the comparison with the earlier phase estimate. |
| [Finding](#finding) | [C1036 v1 basis](../../claims/Yin_C_G1036_v1.md#basis) | I checked the torsion quotient, both choices of representatives, integral generation, independence and (4). |
| [Finding](#finding) | [C1036 v1 extraction](../../claims/Yin_C_G1036_v1.md#powers) | I checked both degree towers, centrality in the compositum and the fixed field contradiction. |
| [Finding](#finding) | [C1036 v1 exponents](../../claims/Yin_C_G1036_v1.md#coordinates) | I checked the two supported quotients, the ratio product, coprimality and the factors in (5) and (6). |
| [Finding](#finding) | [C1036 v1 rotations](../../claims/Yin_C_G1036_v1.md#rotations) | I checked the full rotation group, transfer of integrality and the local polynomial test giving (7). |
| [Finding](#finding) | [C1036 v1 moments](../../claims/Yin_C_G1036_v1.md#moments) | I checked the unit at zero, the exact ideal identity and all mixed differences in (8). |
| [Finding](#finding) | [C1036 v1 support](../../claims/Yin_C_G1036_v1.md#support) | I checked divisor independence, slice capacities, the centered sums, (9) and the totals in (3). |
| [Finding](#finding) | [C1036 v1 Frobenius examples](../../claims/Yin_C_G1036_v1.md#boundary) | I checked both congruence domains, point counts, heights and eligibility under (1). |
| [Finding](#finding) | [C1036 v1 limits](../../claims/Yin_C_G1036_v1.md#limits) | I checked the stated restrictions and the independence of the degree threshold from the auxiliary data. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, the strict minimum through degree \(d\), eventual reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C1032 v1](../../claims/Yin_C_G1032_v1.md#blocks) | I checked the specialization of the block actions and half products to the original root set. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the singleton class products and the two roots per label. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the hypotheses for (1), the bound on the number of blocks and the independent alternating factors. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the block intersection count and the exclusion of linked factors in the action on labels. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked the whole-block restriction on the coefficients of a global relation and its use after omissions. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked reciprocity, torsion separation, the size threshold and least-degree hypothesis. |
| [Finding](#finding) | [C345 v274 supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the double flips and the compatible pure alternating permutations fixing all outside roots. |
| [Finding](#finding) | [C345 v274 products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the half stabilizers and the degree and height estimates for the selected products. |
| [Finding](#finding) | [C901 v84](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two coordinate kernels as corroboration of the basis calculation. |
| [Finding](#finding) | [C147 v315](../../claims/Yin_C_G0147_v315.md#extraction) | I checked (2) at extraction degree \(p\) and equality in the degree minimum. |
| [Finding](#finding) | [C1028 v21](../../claims/Yin_C_G1028_v21.md#phases) | I checked the small extra height hypothesis in (4) solely for the introductory comparison. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining multiplicities and the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, division by degree and the zero-height unit criterion in arXiv v2, pages 322–327. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant product in arXiv v2, Section 9, for separation at the chosen prime. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual record reduction. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting group, orbit and fixed field statements in the Kea Books edition, pages 31, 37, 42 and 44–46. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pages 83–84 for a primitive root of prime order over the rationals. |
| [Finding](#finding) | [C345 v264 block estimate](../../claims/Yin_C_G0345_v264.md#block) | I checked the ordered pair degree estimate used in the block count of v270. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the rank-two specialization of Theorem 1.6 in the published edition, pages 145–148, as used in v264. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | I checked the reviewed primitive alternatives at the compressed degree used in v270. |
| [Finding](#finding) | [C345 v268 simple factors](../../claims/Yin_C_G0345_v268.md#normal) | I checked the subdirect product induction used for the block kernel in v270. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | I checked that the reviewed exclusion covers all three remaining classical cases in v268. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | I used the recorded coverage of the uniform primitive alternatives. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | I used the recorded coverage of the classical exclusion required by the partition proof. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the coverage of the alternating product and global dependence restriction. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the coverage of the supported lifts and the least-degree descent for oriented products. |
