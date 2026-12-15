---
author: Yin
---

# Integral sign decompositions and the minimum expansion of a reciprocal unit

<a id="finding"></a>
## Independent finding on C926 v48

At 2026-12-15T11:37 UTC I found [the entire fixed claim](../../claims/Yin_C_G0926_v48.md#statement) mathematically supported, including (1)–(10), the two limits, the degree-ten calculation and the qualifications in the closing section.
I found no blocking defect or unresolved proof input.
The finite estimates require no power-degree condition.
The divergence in (3) uses that condition for every positive power at each input.
This finding concerns the candidate before any decision append and makes no Claim or Task decision.

I reviewed for Yin as a separate Codex agent outside all proof development, with no collaborator dialogue, defense or repair role.
I verified the working-file SHA-256 `1F4E5C80D3CCDD7BF6228A6846181AD764B818494DDBDC13948121F304CB7D09` before inspecting the text, lines 1–462.
I read the assignment, local rules, selected Task, joint contract and allocation, then the candidate, mathematical inputs and source evidence.
The candidate itself names earlier findings.
I formed my first mathematical findings before reading the dependency verdicts, then checked the relevant selections, relationships and bindings and compared the source passages.
There was no project erratum file.
Earlier reviews are used only for the portions identified below.

### The real minima and the cost of an integral involution

Reciprocity and monicity give constant term one, so the power basis gives a companion automorphism of determinant of modulus one.
Irreducibility gives a simple rational module and separability gives \(d\) distinct eigenlines.
The two nonincreasing log lists in (5) have total zero.
The wedge of the first \(k\) eigenvectors is nonzero and the operator norm in orthonormal singular bases is the product of the top \(k\) singular values.
Taking the largest partial sum gives the bound for \(\mathcal E\).
For \(\mathcal F\) the partial sums of \(\ell-a\) are nonnegative and the last vanishes, so summation against successive differences of the nonincreasing list \(\ell+a\) gives the claimed sign.
Equality for both holds in a normal metric, and each sign of the log moduli contributes at most \(\mu^2\) to the sum of squares.

One can orthogonalize the eigenlines with equal weights on conjugate lines and restrict to the real space.
In any normal metric \(g\), \(A^*SA=S\) implies that \(S\) carries the \(x\)-line to the line with label \(1/\bar x\), including the fixed labels of modulus one.
Thus \(S^2\) and its positive square root preserve each line.
The sign \(J_0=S|S|^{-1}\) is real, orthogonal and self-adjoint, and \(SJ_0=|S|>0\).
The resulting compatible metric keeps those lines orthogonal and attains both minima.
The construction supplies no lattice invariance of \(J_0\).

For any compatible \(H=BJ\), symmetry gives \(J^{\mathsf T}B=BJ\), so opposite eigenspaces are \(B\)-orthogonal and positivity gives the indicated signs.
Conversely the sign on such a decomposition gives a compatible metric.
Invariance gives \(A^{*H}=JA^{-1}J\).
For a lattice-preserving involution, \(C=JA^{-1}JA\) is a lattice automorphism, congruent to \(I\) modulo two when \(J\) is.
The congruence \(J\equiv I\bmod 2L\) is equivalent to integrality of \((I-J)/2\) on \(L\).
The operator \(C\) is positive and self-adjoint in \(H\), and \((C-I)/q\) is integral on \(L\).
In the characteristic polynomial of \((C-I)/q\), the coefficient at degree \(d-r\) is \((-1)^r\) times the product of its nonzero eigenvalues, a nonzero integer even when there is a kernel.
An isometry would give \(\mu=0\), so the zero sum of the singular logs forces both signs and \(r\ge2\).
In the product of \(\lvert e^{2\ell_i}-1\rvert\) over nonzero logs, the factors \(e^{\ell_i}\) cancel exactly.
Concavity of \(\log\sinh\) on positive arguments gives \(2\mathcal E/r\ge\operatorname{arsinh}(q/2)\).
Cauchy–Schwarz gives \(\mathcal F\ge(2\mathcal E)^2/r\).
For \(\mu<\operatorname{arsinh}(q/2)\) the two lower bounds exceed \(\mu\) and \(2\mu^2\), respectively.
No integrality of either form enters this argument.

### Projection in a separately chosen normal metric

For the given \(E\), \(T=I-2E\) preserves the lattice bijectively and gives \(q=2\).
The sign and orthogonality hypotheses give \(ST>0\) self-adjoint in \(g\).
Conjugating \(J_0T=|S|^{-1}ST\) by \(|S|^{1/2}\) gives a positive definite operator.
The determinant is positive of absolute value one, so the trace is at least \(d\).
In the orthogonal splitting by the range and its perpendicular, the upper right block of \(E\) has squared Hilbert–Schmidt norm \(h_g(E)^2\).
Consequently \(\|T\|_{\rm HS}^2=d+4h_g(E)^2\), and the cross term with \(J_0\) is \(2\operatorname{tr}(J_0T)\).
This gives (6) even for nonorthogonal \(E\).
Changing the sign of \(B\) handles the opposite signs on the two summands.

On a unit eigenvector the commutator of \(Q\) with \(A\) has length \(\lvert x-1/\bar x\rvert/2=\sinh\lvert\log|x|\rvert\).
Complexification counts each conjugate coordinate once and preserves the real Hilbert–Schmidt norm.
On each sign group superadditivity bounds the sum of these lengths by \(\sinh\mu\), giving the factor two in the squared estimate (7).
Here \(g\) need not be the compatible metric attached to \(T\).

The integral map \(Z=[E,A]\) cannot vanish, since \(EL\) spans a nonzero proper rational space which would then be invariant.
Its kernel lattice is primitive and spans the real kernel upon scalar extension.
On orthogonal representatives the map \(v+N\mapsto Zv\) has exactly the positive singular values of \(Z\) and takes a quotient basis to an image basis.
The lattice dual to the projected quotient is \(L^*\cap(\ker Z)^\perp\), since on this perpendicular space projection does not change the pairing with a lift.
Its covolume is the reciprocal of the quotient covolume.
Thus the exterior norm equals the product of the two rank-\(k\) covolumes in the claim, also for \(k=d\) and for a nonsaturated image.

Rescaling \(g\) to covolume one leaves endomorphism norms unchanged.
The Euclidean dual now has covolume one and \(A^*\) acts in its dual basis by the transpose integral matrix.
Irreducibility holds on the rational span of that lattice even if the metric identification does not preserve \(K\).
In each lattice the orbit of any nonzero vector is independent through exponent \(d-1\).
Its volume is at least one by index and equals \(\lvert\operatorname{disc}P\rvert^{1/2}\prod_x\lvert c_x\rvert\) by a unitary change of basis and the Vandermonde determinant.
The mean of the squared coordinates is therefore at least \(\lvert\operatorname{disc}P\rvert^{-1/d}\).
The open cube of side \(\sqrt{D_P/k}\) in either span has pairwise distances strictly below the minimum length.
Its translates cannot overlap, so each covolume is at least \((D_P/k)^{k/2}\).
This uses the polynomial discriminant on every invariant lattice.
The proof of v45 supplies this volume argument without any need to realize \(Z\) as its trace difference.

### Slope bounds and the Gram defect

I checked v1 (1) for a general lattice automorphism, which is essential in (4).
Minimizing at each rank is legitimate by discreteness of integral wedges and saturation.
Projection contracts quotient volumes and saturation can only decrease volume, giving submodularity.
Minimizers for supports strictly between adjacent slopes are unique by closure under sums and intersections, and comparison at two tilts gives nesting.
Lifting sublattices proves semistability on each segment.
The first slope bounds sublattice log volumes per rank from below, and subtracting the primitive kernel ordinate bounds quotient log volumes per rank from above by the last slope.

For the two rational flags, complements in the intersection rectangles give the two upper triangular factors and the permutation.
Each upward position counts exactly the cuts it crosses.
At the exterior degree counting all upward positions their joint weight increase is uniquely maximal, since any replacement loses a positive increase.
The triangular factors can preserve this increase only on their diagonal blocks.
The resulting rank-one component has decomposable factors and integral minors in the adapted integral lifts.
The tensor of primitive line generators is primitive by basis extension, leaving a nonzero integral scalar.
Changing to orthogonal lifts preserves the component because the changes have identity diagonal blocks.
Semistability bounds the primal wedge factors from below and duality with the projected quotient gives the inverse bounds for the covectors.
Their product bounds the norm below by the exponential of the sum of the crossed jumps with multiplicities.
The zero-crossing case is immediate.
Rational irreducibility crosses every proper vertex, so the extreme slope spread is at most the total expansion, including the one-segment case.

For \(Z\) both volumes in the ratio use the same polygon with spread at most \(\mu\) by normality.
This gives \(e^{-k\mu}\) alongside \((D_P/k)^k\) without the all-powers hypothesis of v32.
The quadratic mean of the positive singular values dominates their geometric mean, and \(\sqrt{k}\max(D_P/k,e^{-\mu})\ge e^{-\mu/2}\sqrt{D_P}\).
The two terms of \([E-Q,A]\) each cost at most \(e^\mu h_g(E)\) by (6).
Adding (7) proves (3), with no positivity assumption on its right side.

For (4) the target is the functional lattice \(L^\vee\) with the inverse Gram matrix in the dual basis.
The integral matrix \(A^{\mathsf T}HA-H\) maps \(L\) into this lattice.
The isometry \(v\mapsto H(\,\cdot\,,v)\) identifies the real defect with \(A^{*H}A-I\).
It is nonzero and \(-\varepsilon\le\ell_i\le\varepsilon\), giving (9) since \(1-e^{-2\varepsilon}\le e^{2\varepsilon}-1\).
The original covolumes are \(t^{d/2}\) and \(t^{-d/2}\).
Normalizing multiplies source lengths by \(t^{-1/2}\) and target lengths by \(t^{1/2}\), hence the norm of the **unchanged** defect by \(t\).
Integrality is used before this scaling.
The transpose action \(f\mapsto f\circ A\) has characteristic polynomial \(P\) and the original singular values in the dual metric.
Both normalized polygons have mean zero and spread at most \(\varepsilon\), independently of normality.
Thus the source quotient of rank \(k>0\) has volume at most \(e^{k\varepsilon}\) and the target image at least \(e^{-k\varepsilon}\).
The image volume divided by the quotient volume is at most the \(k\)-th power of the normalized operator norm by the isomorphism on orthogonal representatives.
This time two polygon bounds give \(e^{-2\varepsilon}\le t(e^{2\varepsilon}-1)\).
For \(x=e^{2\varepsilon}>1\) the increasing function \(x(x-1)\) gives the stated positive quadratic root.
Continuity at \(t=1\) gives the lower limit, including \(\log\det H=o(d)\) since \(\log t=(\log\det H)/d\).
There is no uniform square-sum conclusion here from the sum bound alone.

### Uniformity in the discriminant estimate

For v32 (6) I checked the one-orbit argument of v18 with \(N=d\), starting exponent one and \(M=\mu\).
By the power-degree hypothesis each powered list consists of the \(d\) distinct roots of the corresponding minimal polynomial.
Different exponents have different positive total measures, so their orbits are disjoint.
Reflection commutes with powering.
The series and differentiated series converge locally uniformly at positive depths by the bound \(d\) on each reflected power sum.
For depths \(0<t\le s\), the pair kernel ratio is maximal at equal phases and bounded by \(s/t\) by concavity of \(\tanh\), including coincident reflected points.
Using \(s=4/d\) and \(j e^{-2j/d}\le d/(2e)\) bounds \(-E_t'\) by \(2dX/t\), where \(X=1+E_{2/d}/d\).
Integration up to \(2/d\) gives the claimed logarithmic loss at smaller depths.

The reflected distance comparison costs \(t/2\) per ordered pair under damping.
For the rotations at depth \(t/p\), the equal-index product is \(p^d\) because the root product has modulus one.
The unequal-index product is the squared modulus of a nonzero integer, the change-of-columns determinant obtained by reduction of the powered monomials modulo the full monic polynomial.
This verifies the gain and both costs in v18 (5).
Frobenius on the full elementary symmetric functions gives \(P_{[p]}\equiv P\bmod p\) even with repeated residue roots.
The product of \((P_{[p]}-P)/p\) on the original list is a nonzero integer, giving the \(p^d\) resultant floor.
Between distinct prime lists the nonzero integral resultant suffices.

With \(J=\log(1/\mu)\), the binomial bounds of C219 v9 give \(\gg\mu^{-2/3}\) primes in a fixed-ratio interval starting at \(\mu^{-2/3}J\).
Each prime contributes at most \(2n\) to \(\binom{2n}{n}\ge 4^n/(2n+1)\), giving the lower count up to \(2n\).
Summing \(\sum_{n<p\le2n}\log p\le n\log4\) on dyadic intervals and splitting at the square root gives the upper count, so a sufficiently large fixed ratio works.
For \(\tau=\mu^{1/3}J\) and \(t=\tau/d\), both \(t\) and \(t/p\) lie in the depth range eventually.
Uniformly \(p\mu=O(\tau)\), \(\log p\gg J\) and \(\log(p/\tau)=O(J)\).
Thus the squared norms in v18 are \(O(dXJ)\), the real parts of the base-to-prime pairings are at most \(-c_1dJ\) and the real parts for distinct primes are bounded above by \(C_2d\tau\) with absolute \(C_2\).
Averaging over the same \(K'\) primes divides the diagonal contribution by \(K'\).
Cauchy–Schwarz gives \(1\ll X\mu^{1/3}+X^2\mu^{2/3}\), so \(E_{2/d}/d\gg\mu^{-1/3}\) for small positive \(\mu\).

The diagonal cost per root at depth \(2/d\) is at most \(\log d\) since \(1-e^{-2/d}\ge2/(d+2)\ge1/d\).
The \(d(d-1)\) ordered off-diagonal terms give the polynomial discriminant once, radial cost \(2(d-1)\mu/d\) and damping cost \((d-1)/d\) after division by \(d\).
This gives \(E_{2/d}/d\le\log D_P+2\mu+1\).
Consequently \(\log D_P\ge c\mu^{-1/3}-1-2\mu\) with an absolute \(c>0\).
The numerator in (3) tends to infinity and its denominator tends to two, uniformly in the remaining data.
No exchange of a degree limit with a series at depth zero is used.

### Exact check on Lehmer's polynomial

I expanded \(X^5f(X+X^{-1})\) by binomial coefficients and recovered all eleven coefficients in ascending order,
\[
 (1,1,0,-1,-1,-1,-1,-1,0,1,1).
\]
The displayed \(p_j\) also give \(p_5+p_4-p_2-p_1-1=f\).
The remainders modulo \(y,y+1,y^2+y+1\) over \(\mathbb F_2\) are \(1,1,y\).
They exclude every possible factor of degree at most two, sufficient for the monic quintic.
I checked the recurrence and recomputed all 35 entries by exact integer evaluation of \(\sum_{j=0}^i [y^{5-j}]f\,a^{i-j}b^j\) for \(1\le i\le5\).
The last column is \((-1,3,-1,3,-1,-1,6762031)\), with denominators \(32\) and \(24300000\) at the two nonintegral arguments.
The sign changes give the five disjoint intervals asserted, exhausting the degree.
A real embedding at any interior trace makes \(y_0^2-4\) negative, so the quadratic extension doubles degree five.
The four interior traces give eight unit-circle roots.
The positive exterior root is unique in its modulus, so each embedding fixing its \(n\)-th power fixes it.
Separability gives degree ten for every positive power.

Monotonicity above one and \(61/30=6/5+5/6\) give \(\alpha<6/5\) and \(\sinh\mu<11/60\), sufficient even for \(q=1\).
The Vandermonde row bound gives \(D_P\ge e^{-2(d-1)\mu/d}\ge e^{-2\mu}\).
Hence \(e^{-\mu/2}\sqrt{D_P}>25/36\) and \(\sqrt2\sinh\mu<11/40\).
The positive difference divided by \(2e^\mu\) exceeds \((25/36-11/40)5/12=151/864\).
At \(\varepsilon=\mu\) the quadratic product is strictly below \(396/625\), so even \(t=625/396\) forces \(\varepsilon>\mu\) in (4).

For the identity Gram matrix on the power order, the shifted first nine columns are orthonormal.
The last column is the negative coefficient vector below the leading term and has squared norm eight.
Its inner products with the first nine columns give the vector \(b=(-1,0,1,1,1,1,1,0,-1)^{\mathsf T}\), of squared norm seven.
Thus \(A^{\mathsf T}A\) fixes the eight-dimensional space \(b^\perp\) in the first nine coordinates pointwise.
The remaining block has trace nine and determinant one, giving logs of singular values \(\pm u\) with \(4\sinh^2u=7\).
The expansion is \(u=\operatorname{arsinh}(\sqrt7/2)>\tfrac12\log((1+\sqrt5)/2)\), since \(\operatorname{arsinh}(1/2)=\log((1+\sqrt5)/2)\).
These exact finite checks require no integral sign decomposition.

### Source checks and scope

I found the source identifications adequate at the uses checked.
I checked the indexed text of [Tro22, §4.2, Theorem 4.2, p. 31](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=44) for the ordered products and determinant equality on complex square matrices.
Invertibility permits the logarithms in (5).
I checked [Fuk19, §1.3, pp. 10–11](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf#page=14) for the strict part of the translate argument and the lattice extension stated with Problem 1.13.
The printed statements concern compact convex bodies and the project proves the open-cube case directly.
Gra84 Lemma 1.15 on p. 608 says finite-to-one, as the source recheck in R1491 records.
Tay92 Theorem 5.2 gives a common apartment after refining the rational flags.
The integral component estimate is proved in v1.
I used the recorded Kra99 square determinant and Tro22 exterior product checks for attribution.
The Mat96 comparison needs the nontorsion guard and full degrees.
The elementary prime count suffices independently of any asymptotic prime theorem.

I checked the polynomial on Leh33 p. 477, the discriminant normalization on Smy08 p. 336 and the different displays on Gar07 pp. 385 and 388 against the retained pages.
In the comparison for \(q=1\), \(\det(X^2I-C)\) is monic integral and has roots \(\pm s_i\).
Removing all roots at \(\pm1\) leaves degree \(2r\) and log measure \(2\mathcal E\).
Every irreducible factor has real fraction one and avoids \(0,\pm1\).
Garza's proof conclusion on p. 388 gives half the factor degree times \(\operatorname{arsinh}(1/2)\) in logarithmic measure.
Summing with multiplicities gives exactly the \(q=1\) expansion bound.
The introductory extra logarithm on p. 385 does not enter.
The trace forms in v43 are symmetric and invariant by the field involution, and nondegenerate by the nonzero multiplier and nondegenerate field trace.
I checked the ideal equation and signs of GM02 Theorems 4.1–4.2 only in their stated setting.
No realization theorem, unimodularity or index restriction from that comparison is assumed.
These source checks and comparisons supply no independent audit of entire external proofs.

The full lattice action recovers \(P\) by its characteristic polynomial.
Inversion has no fixed root, since a root at \(1\) or \(-1\) would contradict irreducibility and \(\mu>0\).
The companion column reads every free reciprocal pair and the middle coefficient, hence has rank \(d/2\) on the perturbation space of C910 v16.
This linear observation fact does not require extending its denominator theorem beyond its hypotheses.

For either functional, the strict small-measure separation in (2) rules out a compatible minimizer with integral sign in the indicated range.
The estimate does not exclude all integral sign decompositions away from the minima.
The definite summands in (3) are essential to the positivity argument, and (4) imposes an independent arithmetic condition on the metric.
The argument does not force the orthogonal splitting tested in v42 or a congruent identification as in v44 on hypothetical shrinking inputs.
The negation of a requirement that every shrinking sequence have witnesses on some subsequence needs an actual shrinking sequence with no witnessing subsequence.
The conditional exclusions and the single example establish neither that negation nor either alternative of the unrestricted Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v48 statement](../../claims/Yin_C_G0926_v48.md#statement) | Entire candidate, full invariant lattice, both functionals, all quantifiers and metric conventions. |
| [Finding](#finding) | [Compatible metrics](../../claims/Yin_C_G0926_v48.md#involutions) | Both minima in (1), the rank, both divisibility cases in (2) and the strict ranges. |
| [Finding](#finding) | [Definite summands](../../claims/Yin_C_G0926_v48.md#sign-projections) | Both sign choices, independent normal metric, (3) and its uniform conditional divergence. |
| [Finding](#finding) | [Integral metric](../../claims/Yin_C_G0926_v48.md#gram-bound) | Determinant convention, both forms of (4), lower limit and square-sum limitation. |
| [Finding](#finding) | [Real minima](../../claims/Yin_C_G0926_v48.md#proof) | Rational action, (5), summation, compatibility in each signature and real structure. |
| [Finding](#finding) | [Integral involution](../../claims/Yin_C_G0926_v48.md#integral-energy) | Sign spaces, adjoint, lattice product, congruence, nonzero coefficient, concavity and constants. |
| [Finding](#finding) | [Projection distance](../../claims/Yin_C_G0926_v48.md#projection-distance) | Positive product by similarity, trace, blocks, complex multiplicities and (6)–(7). |
| [Finding](#finding) | [Integral commutator](../../claims/Yin_C_G0926_v48.md#integral-commutator) | Nonvanishing, all positive ranks, quotient dual, both lower bounds, (8), upper bound and limit. |
| [Finding](#finding) | [Gram defect](../../claims/Yin_C_G0926_v48.md#dual-slopes) | Original map, functional dual, (9)–(10), normalized polygons, image, quotient and quadratic solution. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0926_v48.md#lehmer) | All coefficients, residues, integer table, root counts, field degrees, rational thresholds and companion Gram example. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0926_v48.md#scope) | All comparisons, Garza specialization, full observation, witness quantifiers and limits on G0001. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Volume conventions, exterior norm, general crossing bound (1) and normal specialization (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, submodularity, slopes, primal, quotient and dual bounds. |
| [Finding](#finding) | [C926 v1 crossing proof](../../claims/Yin_C_G0926_v1.md#crossings) | Two flags, simultaneous increases, integral component, orthogonal lifts and spread for arbitrary metrics. |
| [Finding](#finding) | [C926 v1 orbit](../../claims/Yin_C_G0926_v1.md#ranks) | Single normalized lattice and adjoint on its dual through the Vandermonde minimum only. |
| [Finding](#finding) | [C926 v32 hypotheses](../../claims/Yin_C_G0926_v32.md#statement) | Original order, power-degree restriction, polynomial discriminant and (6). |
| [Finding](#finding) | [C926 v32 (10)](../../claims/Yin_C_G0926_v32.md#volumes) | Singular product, cube, quotient pairing and spread arguments, checked anew for the present endomorphism. |
| [Finding](#finding) | [C926 v32 (6)](../../claims/Yin_C_G0926_v32.md#growth) | One orbit, absolute small-measure range, damping and discriminant normalization. |
| [Finding](#finding) | [C926 v45 hypotheses](../../claims/Yin_C_G0926_v45.md#statement) | Distinction between its trace difference and the map used here. |
| [Finding](#finding) | [C926 v45 volume](../../claims/Yin_C_G0926_v45.md#determinant) | Extension of the first lower bound to every invariant full lattice, with no rank estimate imported. |
| [Finding](#finding) | [C926 v18 (1)](../../claims/Yin_C_G0926_v18.md#statement) | Original single orbit at exponent one and all powers of full degree. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected coordinates, diagonal, series and depth \(2/d\). |
| [Finding](#finding) | [C926 v18 (2)](../../claims/Yin_C_G0926_v18.md#scales) | Pair kernel comparison, local uniform convergence and both sampling depths. |
| [Finding](#finding) | [C926 v18 (3)–(4)](../../claims/Yin_C_G0926_v18.md#distances) | Mixed real parts and ordered discriminant bound, including damping and radial costs. |
| [Finding](#finding) | [C926 v18 (5)](../../claims/Yin_C_G0926_v18.md#rotations) | Rotations, diagonal gain and integral determinant of the powered columns. |
| [Finding](#finding) | [C926 v18 (6) and averaging](../../claims/Yin_C_G0926_v18.md#primes) | Separation, resultant floors, one prime interval and uniform exponent. |
| [Finding](#finding) | [C926 v10 reflection](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar distance identities only, with the variable damping verified in v18. |
| [Finding](#finding) | [C147 v45 (2)](../../claims/Yin_C_G0147_v45.md#energy) | Conjugated convention and discriminant comparison only. |
| [Finding](#finding) | [C909 v2 rotations](../../claims/Yin_C_G0909_v2.md#rotation) | Single-orbit distance product only. |
| [Finding](#finding) | [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) | First digit at input exponent one on the whole polynomial. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient congruence with multiplicities only. |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | Binomial argument in the first paragraph only. |
| [Finding](#finding) | [C926 v36 obliqueness](../../claims/Yin_C_G0926_v36.md#statement) | Off-diagonal Hilbert–Schmidt norm in orthogonal coordinates only. |
| [Finding](#finding) | [C147 v72 trace](../../claims/Yin_C_G0147_v72.md#lehmer) | Original polynomial and first trace polynomial only. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal setting and the power-degree boundary of its denominator result. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and injectivity of the full coefficient column. |
| [Finding](#finding) | [C910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Distinction between full data and functions of a deficient observation. |
| [Finding](#finding) | [C926 v42](../../claims/Yin_C_G0926_v42.md#statement) | Orthogonality in a normal metric, comparison only. |
| [Finding](#finding) | [C926 v43 domain](../../claims/Yin_C_G0926_v43.md#statement) | Restrictions on its projection and metric, comparison only. |
| [Finding](#finding) | [C926 v43 index](../../claims/Yin_C_G0926_v43.md#criterion) | Adjoint criterion and small-index condition, comparison only. |
| [Finding](#finding) | [C926 v43 pairing](../../claims/Yin_C_G0926_v43.md#trace) | Symmetry, nondegeneracy and invariance of the trace examples only. |
| [Finding](#finding) | [C926 v44 hypotheses](../../claims/Yin_C_G0926_v44.md#statement) | Common normality and its small-measure conditions, comparison only. |
| [Finding](#finding) | [C926 v44 orders](../../claims/Yin_C_G0926_v44.md#orders) | Two distinct powers and the congruent identification, comparison only. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde identity on consecutive exponents and Kra99 (2.1) only. |
| [Finding](#finding) | [Tro22 and bibliography](../../literature/references.bib) | Registered source keys and [Tro22, Theorem 4.2, p. 31](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=44) at statement scope for (5). |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Log covolume slope, lower polygon and orthogonal quotient. |
| [Finding](#finding) | [Gra84 Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation, finite fibres and the corrected source reading. |
| [Finding](#finding) | [Gra84 scan](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, finite-to-one assertion and polygon. |
| [Finding](#finding) | [Tay92 edition](../literature/Tay92/readme.md#yins-source-edition) | April 2021 corrected edition and page offset. |
| [Finding](#finding) | [Tay92 Theorem 5.2](../../literature/pdf/Tay92--april2021.pdf#page=38) | Printed pp. 28–30, coordinate flags and common apartment. |
| [Finding](#finding) | [Fuk19 volume argument](../literature/Fuk19/readme.md#edition) | Spring 2019, Theorem 1.3.1 and Problem 1.13, strict translate argument only. |
| [Finding](#finding) | [Mat96 comparison](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) | Single orbit, powered discriminant, separation and divisibility at a degree-preserving prime. |
| [Finding](#finding) | [Mat96 domain](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Nontorsion guard on that comparison. |
| [Finding](#finding) | [Ked07 comparison](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one for qualitative prime supply only, no effective constant taken. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Original example and page mapping. |
| [Finding](#finding) | [Leh33 scan](../../literature/pdf/Leh33.pdf#page=17) | Section 13, printed p. 477, exact degree-ten polynomial. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/readme.md#coverage-and-inspection-depth) | Preprint v2 pagination and inspection boundary. |
| [Finding](#finding) | [Smy08 (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Mahler's polynomial discriminant inequality and row norm argument. |
| [Finding](#finding) | [Smy08 page](../../literature/pdf/Smy08.pdf#page=15) | Printed p. 336, §9.1, (33) only. |
| [Finding](#finding) | [Gar07 normalization](../literature/Gar07/Yin_U001.md#real-conjugates) | Fraction one, excluded roots and height conversion. |
| [Finding](#finding) | [Gar07 calculation](../literature/Gar07/Yin_U001.md#proof) | Quadratic root in the product-formula check. |
| [Finding](#finding) | [Gar07 introduction](../../literature/pdf/Gar07--journal.pdf#page=1) | Printed p. 385, hypotheses and surplus logarithm. |
| [Finding](#finding) | [Gar07 conclusion](../../literature/pdf/Gar07--journal.pdf#page=4) | Printed p. 388, end of §2 for the alternative \(q=1\) expansion estimate only. |
| [Finding](#finding) | [GM02 pairing](../literature/GM02/Yin_U001.md#ideal-trace-pairing) | Trace convention, exact ideal hypothesis and signs only. |
| [Finding](#finding) | [GM02 Theorem 4.1](../../literature/pdf/GM02--author-2002.pdf#page=11) | Printed p. 10, fractional ideal and multiplier. |
| [Finding](#finding) | [GM02 Theorem 4.2](../../literature/pdf/GM02--author-2002.pdf#page=12) | Printed p. 11, signs at real places becoming complex. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected slope and orbit arguments and the corrected source scope. |
| [Finding](#finding) | [C926 v32 decision](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Selection for (6) and (10). |
| [Finding](#finding) | [C926 v45 decision](../../claims/Yin_C_G0926_v45.md#decision-rank-over-inverse-pairs) | Selection for the arbitrary-lattice argument. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selection for the single-orbit estimate. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected first-digit proof and review. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selection for powering with repeated residues. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection for interval prime supply. |
| [Finding](#finding) | [C926 v36 decision](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Selection for the oblique projection convention. |
| [Finding](#finding) | [C147 v72 decision](../../claims/Yin_C_G0147_v72.md#decision-optimal-circle-interpolation) | Selection for the original trace example. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection for reciprocal observation ranks. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Filtration, crossing, orbit and cube arguments of v1 only. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding reading of Gra84 Lemma 1.15. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Two volume bounds and single-orbit growth at the scope of v32. |
| [Finding](#finding) | [R1852](Yin_R_G1852_v1.md#finding) | General lattice argument in v45 and its discriminant interface. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Single-orbit estimates and uniformity for v18. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full power polynomial congruence and resultant at exponent one. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | First coefficient digit only. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Elementary interval count only. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Range and perpendicular coordinates in v36. |
| [Finding](#finding) | [R1325 example](Yin_R_G1325_v1.md#example) | Trace identity and irreducibility check at the earlier example's scope. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation space and rank scope of C910 v16. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Square determinant attribution to Kra99, §2.1, (2.1). |
| [Finding](#finding) | [R1630 source check](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22, p. 18, exterior composition and singular products only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and unnormalized total log measure. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common contract only. |
| [Finding](#finding) | [December 15 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and scope of S16 only. |
| [Finding](#finding) | [Lattice question](../../strategies/Yin_S_G0016.md#threshold) | Missing existence implication and limits of the sign test only. |
