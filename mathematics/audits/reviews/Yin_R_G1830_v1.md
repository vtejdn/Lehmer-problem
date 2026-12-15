---
author: Yin
---

# Independent review of trace-field splittings and the first noncommuting conjugate

<a id="finding"></a>
## Whole-proof finding on G0926 v32

At 2026-12-15T08:39 UTC I found the [fixed claim](../../claims/Yin_C_G0926_v32.md#statement) supported throughout its stated scope, including the [binary assertions](../../claims/Yin_C_G0926_v32.md#binary-statement), (1)–(13) and the limiting statements.
I found no blocking mathematical defect or unresolved premise in the argument.
The proof gives no transfer of the two rank bounds in (2) to the commutator rank in (4).
The argument leaves open both the existence of small-cost splittings on a subsequence of every shrinking family and the exclusion of nonzero nilpotent commutators on genuine shrinking sequences.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `2D37699157C3D7281BDA3492CFE22E7306724614325F3E960581804E98A0BA15`.
The review covers lines 1–509 before any decision append.
I read the assignment, applicable rules, selected contracts and allocation, then the candidate and the relevant mathematical arguments.
The fixed text names earlier reviews and a source correction.
I formed my first findings before reading the earlier verdicts, then checked the applicable decisions, review bindings and source evidence.
There was no project erratum file.
This finding makes no Claim or Task decision and covers no subsequent change to the argument.

### The two lattice bounds

The constant coefficient is one, so multiplication by the generator and its inverse preserve the original order.
Normality gives the moduli of all \(d\) conjugates as singular values in the Hermitian complexification, with real multiplicities unchanged.
Inversion permutes the list and the sum of the positive log moduli is \(\mu\), giving both power identities in (9), including \(j=0\).
In orthonormal singular bases a wedge with a kernel factor maps to zero and the other basis wedges map to orthogonal wedges weighted by their singular products.
This gives the norm formula also for rectangular maps, with norm one in degree zero.

For a nonzero integral \(T\) of rank \(k\), its kernel lattice \(N\) is primitive because the image is torsion-free.
The map \(x+N\mapsto Tx\) identifies a quotient basis with an image basis, and restriction to \(N_{\mathbb R}^{\perp}\) retains exactly the positive singular values.
Thus the top nonzero exterior norm is the product of the covolumes of \(TL\) and \((L/N)^*\).
Scaling lengths by one common factor leaves this product unchanged since the two factors scale with opposite exponents \(k,-k\).

After normalizing \(L\) to covolume one, \(L^*\) also has covolume one.
The adjoint acts by the transpose integral matrix in the dual basis and is normal with the same irreducible characteristic polynomial \(P\).
In each ambient lattice every nonzero vector is cyclic, and the absolute determinant of its orbit is at least one.
The unitary change to eigenvectors preserves this determinant modulus, which is \(\lvert\operatorname{disc}P\rvert^{1/2}\prod_\sigma\lvert v_\sigma\rvert\).
Arithmetic–geometric mean on the squared moduli therefore gives squared length at least \(D_P\) in **both** lattices.
This uses the power-basis discriminant throughout, without assuming that either order is maximal.

The image lies in \(L\), while \((L/N)^*=L^*\cap N_{\mathbb R}^{\perp}\) because pairing against an orthogonal representative there equals pairing against any lift.
Both have rank \(k\).
In each span the open cube in the claim has diameter at most \(\sqrt{D_P}\) with every pairwise distance strictly smaller.
If its volume exceeded the covolume, the mean translate count over a cell would exceed one.
Thus each covolume is at least \((D_P/k)^{k/2}\), yielding the full exponent \(k\) in (10), also for \(k=1,d\).

For the other term in (10) I checked the lower polygon and the simultaneous crossing argument of v1.
Projection and saturation give submodularity, the vertex minimizers are nested, and each segment quotient is semistable by lifting sublattices.
In the two adapted flags the positive weight increases count the jumps with their crossing multiplicities.
At the exterior degree counting those increases only the selection of all positive positions attains their sum.
The triangular factors can preserve that weight only within the blocks.
In the adapted lifts the entries of the resulting rank-one component are integral minors, so extracting primitive decomposable factors leaves a nonzero integral scalar.
Orthogonal lifts preserve this component, so the primal and dual segment bounds give the exponential of the sum as a lower bound for its norm.
Irreducibility crosses every proper cut and (9) gives \(\lambda_s-\lambda_1\le\mu\), including the one-segment case.
The image has log volume at least \(k\lambda_1\) even without saturation, and subtracting the primitive kernel ordinate bounds the quotient log volume by \(k\lambda_s\).
One spread suffices for \(e^{-k\mu}\) and hence \(\|T\|\ge e^{-\mu}\).

### The trace field and both directions

Positive measure and irreducibility exclude the two fixed points of inversion.
The nontrivial involution and the quadratic equation give \([K:F]=2\), so the minimal polynomial \(S\) of \(\tau\) has degree \(\ell=d/2\) and the monic degree-\(d\) substitution gives \(P\).
Integrality of the inverse puts \(\tau\) in \(L\).
The same equation reduces every power into \(R+\alpha R\), and independence over \(F\) makes this sum direct over \(R=\mathbb Z[\tau]\).

Commuting with \(H\) is precisely linearity over \(\mathbb Q[\tau]=F\).
Both summands of a nontrivial commuting idempotent thus have \(F\)-dimension one and rational rank \(\ell\).
Solving on \(1,\alpha\) gives the displayed \(u,v\) and \((\alpha-\alpha^{-1})u\in L\).
Each of the \(\ell\) trace embeddings gives a rank-one block with trace one, so \(u\ne0\).
This counts both complex conjugate trace embeddings when distinct.
Normality allows diagonal rescaling within the evaluation coordinates, preserving each diagonal entry.
For a rank-one block \(xy^*\) the sum of the absolute values of its diagonal entries is at most \(\|x\|\|y\|\), its single positive singular value.
Multiplying the two-term arithmetic–geometric means gives \(2^\ell\lvert N_{K/\mathbb Q}u\rvert^{1/2}\) as a lower bound for the singular product.
The integral numerator has absolute norm at least one and the denominator has absolute norm \(\lvert P(1)P(-1)\rvert\).

The graph of the kernel in orthogonal range coordinates and the integral direct sum give \(e^{2\delta}=\det(I+Y^*Y)\).
The positive singular values of \(E\) are at least one, so their product controls every exterior degree and \(b\le\delta\le b\operatorname{rank}E\).
The complementary idempotent has the same cost and norm since both summands are nonzero.
The largest involution block has norm \(\sqrt{1+\|Y\|^2}+\|Y\|\), also giving one when \(Y=0\).
These facts give (11) and the upper side of (1).

In v29 the Vandermonde determinant on \(1,z,\ldots,z^{N-1}\) contains \(\binom N2\) factors of \(1-z\) integrally and is nonzero for \(z=\alpha^2\).
Averaging its row bounds over embeddings and dividing by \(\binom N2\) gives \(\log N/(N-1)+(N-1)2\mu/d\).
Every embedding has the same number of extensions, so this normalization is unchanged in the splitting field.
The normalized log norm in (12) is nonnegative.
Taking the upper limit for fixed \(N\) and then increasing \(N\) proves the \(o(d)\) assertion.
At \(N=4\), (1) and (12) yield \(b\ge(\log2)/3-6\mu/d>1/100\) when \(\mu\le1/100\) and the idempotent commutes with \(H\).

Now assume \(\mu,b\le1/100\).
If one off-diagonal block vanishes, the corresponding rational summand is invariant under \(H\).
Interpolation onto the distinct eigenspaces of the normal \(H\) shows that the orthogonal projection onto this summand commutes with \(H\), even with repeated eigenvalues.
For the range, \(\|E-Q\|=\sqrt{e^{2b}-1}\le1/7\), hence \(\|[E,H]\|\le4e^\mu/7<e^{-\mu}\).
Integrality and (10) force commutation, contradicting the preceding bound.
Using \(I-E\) gives the kernel case, so neither summand can be an \(F\)-line with any integral complement satisfying the small-norm hypothesis.

For either positive rank \(q\), the operator norm bound costs \(2e^{2b+\mu}\) per factor in the singular product.
Alternatively the projections cost at most \(e^{2\delta}\) together, and any \(q\) eigenvalues of \(H\) have absolute product at most \(2^q e^{2\mu}\) since the sum of absolute log moduli for \(A\) is \(2\mu\).
Comparison with (10) gives precisely the minimum in (2).
The quotient maps \(x+W\mapsto(I-E)x\) for the range and \(x+W\mapsto Ex\) for the kernel identify each indicated quotient of \(W+HW\) with the corresponding image.
The two blocks have complementary input and output summands, giving rank \(q_++q_-\) for \([E,H]\).
Expanding \([E-G,H]\) proves (3) for every commuting \(G\).
The first exponent in (2) suffices for all three asymptotic rank bounds under \(\mu,b\to0\).

### Exterior powers and the first lag

If all positive lags commuted, the simultaneous decompositions for all integer indices would stabilize since each strict refinement increases the number of nonzero summands.
Translation by \(A\) would permute the final summands, and a positive power \(A^j\) would fix each.
A nonzero invariant rational subspace for that power contains \(x\mathbb Q[\alpha^j]=K\) for any nonzero member \(x\).
This contradicts the nontrivial initial splitting.

For any nonzero commutator at a positive lag, \(4C=UU_n-U_nU\) gives \(\|C\|\le e^{2\eta+2ng}/2\), proving \(2ng\ge a\) by (10).
The diagonal inclusion and difference map in the proof have norm one in each exterior degree through \(d\).
Their two normalizations give \(p(T_1\oplus T_2)i=2C\), so the compression contributes \(2^{-r}\).
For either product, each \(U\) costs at most \(e^{k\eta}\) and each \(A^{\pm n}\) at most \(e^{n\mu}\) in degree \(k\).
The orthogonal direct sum collects the two singular lists with multiplicity.
For every \(1\le r\le d\), the maximum uses \(k\) entries from the first and \(r-k\) from the second for some \(0\le k\le r\).
The bound \(e^{2k\eta+2n\mu}\) remains valid at \(k=0\) since the empty product is one.
Thus even at either endpoint, or at \(r=d\), the upper bound is \(2^{-r}e^{2r\eta+4n\mu}\), without a combinatorial factor.
The integral map in (10) is now \(C\) itself.
Taking logs of the maximum on the lower side and using \(D=e^\mu D_P\) gives (5) with exactly one subtraction of \(\mu\) inside \(a\).

For \(\mu,\delta\le1/100\), the displayed estimates give \(\eta<1/5\) and \(a>2/3-2/5-1/100>1/4\).
The objective is increasing for \(x\ge D\) and concave below \(D\).
For \(D\le1\) the minimum is \(a\), and otherwise the only necessary integer candidates are \(1,\min(d,\lfloor D\rfloor)\) and its successor if allowed.
This includes integral \(D\) and \(D>d\).
For \(D\ge16\), \(\log D<(D-1)/4\) gives \(aD>a+\log D\), so the unrestricted integer minimum is attained at one.
This does not require rank one to occur.
Cancelling \(\mu\) in \(a+\log D\) gives (13) together with the house estimate, and \(r\ge c_0D_P\) would give \(n\mu\ge c_0D_P/16\).

Minimality of the lag is needed for the nilpotence invocation.
In v31 each endpoint preserves the middle atoms and the two windows differ by one application of \(A\).
The simultaneous refinement bound follows from the four submodular inequalities and the two crossed samples with independent child bits.
At bias \(1/2\) a designated first split contributes half its mean quotient cost, so on each atom some quotient costs at most \(2\delta+4\mu\) for the last endpoint and at most \(\delta\) for the first.
The quotient identifies that atom by similarity and hence bounds the spectrum separately there, also for the empty middle window.
The sum of the two inverse hyperbolic cosines is below \(3/5<\log2\).
A nonzero eigenvalue would leave a nonzero integer constant term of modulus below one after removing zero roots.
This proves the cited nilpotence conclusion.
The example in v31 has only \(u\mapsto y\) nonzero in its commutator and different ranks for middle and endpoint idempotents, precluding a single list of conjugates.

### Growth, reduction and logical scope

For v18 take just the orbit at exponent one, so \(N=d\), \(M=\mu\) and \(t=2/d\).
All powered lists are separable and distinct exponents give disjoint orbits by their different positive total measures.
The rotation product uses the squared absolute Vandermonde quotient, an integer at least one by the integral change of power columns.
The congruence of the full powered polynomial with \(P\) modulo \(p\) gives the \(p^d\) resultant lower bound, with the distinct-prime products bounded below by one.
The depth comparison applies at both sampling depths, and the elementary prime count supplies \(\gg\mu^{-2/3}\) primes in the selected interval.
In the average the diagonal terms retain the reciprocal prime count and the cross terms use only upper bounds on real parts.
This gives \(1\ll X+X^2\) for \(X=(1+E_{2/d}/d)\mu^{1/3}\) and the uniform lower bound for sufficiently small \(\mu\).

The ordered off-diagonal distances contribute exactly \(-\log\lvert\operatorname{disc}P\rvert\) to the energy upper bound.
After division by \(d\) the damping cost is \((d-1)/d\), the radial cost is \(2(d-1)\mu/d\), and the diagonal cost is at most \(\log d\) since \(1-e^{-2/d}\ge2/(d+2)\ge1/d\).
This proves (6).
Along every sequence with \(\mu\to0^+\), (6) forces \(D_P\to\infty\), hence \(d\to\infty\) by \(D_P\le d\) and eventually \(D\ge16\).
Thus (13) yields the stated growth of \(n\mu\) for bounded \(\delta\le1/100\), while (2) gives growth faster than any fixed power of \(1/\mu\) for both ranks when \(b\to0\).

The kernel of \(x\mapsto x-Jx+2L\) is exactly the sum of the two eigensublattices by taking the half-sum and half-difference when \(x-Jx\in2L\).
In the direct order basis the image is \(\bar\tau(R/2R)\) in the first component.
In a polynomial quotient by \(G\), the kernel of multiplication by \(f\) consists of the multiples of \(G/\gcd(f,G)\) and has dimension \(\deg\gcd(f,G)\), including repeated factors.
This proves (7) and the index obstruction.
For a lattice automorphism \(M_zJ\), the identity \(BA=A^{-1}B\) and invertibility modulo two reduce the rank in (8) to that of multiplication by \((X+1)^2\) modulo \(\bar P\).
The exclusion of powers and hence of \(2E-I\) uses \(d>2\).
Neither calculation passes to a residue field or to the maximal order.

Full degree for every power excludes a torsion quotient of distinct conjugates.
A field automorphism sending \(\alpha\) off its inverse pair would give two multiplicatively independent elements of \(K\), since a dependence and equal positive heights force equal absolute exponents.
Their joint degree is \(d\).
The rank-two height bound gives \(\mu^2\gg d/(\log(3d))^{212}\), impossible along the shrinking sequence.
This part of C345 v78 requires no degree record.
An automorphism of the order extends to its fraction field, and both remaining field automorphisms preserve the order.
For a general integral \(B=I+2Z\) in the last assertion, \((B^2-I)/4=Z+Z^2\) has norm eventually below \(e^{-\mu}\), so (10) forces it to vanish.
Excluding \(\pm I\) gives a nontrivial integral idempotent and its norm is squeezed between one and \((1+\|B\|)/2\).
This squeeze gives \(b\to0\) and leaves \(\delta\) uncontrolled in growing rank.

The last companion column contains all coefficients below the leading one, so the reciprocal pairs and central coordinate give rank \(\ell\) and any denominator is visible there.
For a hypothetical shrinking family, remove zero roots and use multiplicativity to select a positive-measure unit factor below \(\log2\).
At a degree drop the norm replacement has degree \(d/(ef)\) and log measure divided by \(f\) in the notation of C231, since the \(e\) extensions of each intermediate embedding have the same modulus on the generator.
It stays a unit of positive measure and descent terminates.
Smyth's strict threshold gives reciprocity at the endpoint without assuming that descent preserves it.

The embedding metric and any nontrivial power-basis coordinate projection show that the infimum defining \(s(P)\) ranges over a nonempty set.
Since the costs are nonnegative, \(\liminf_j s(P_j)=0\) is equivalent to vanishing costs on a subsequence, using approximation within \(1/j\) at the \(j\)-th choice.
The exact negation of the proposed existence step is therefore a genuine sequence with \(m(P_j)\to0^+\) and \(\liminf_j s(P_j)>0\).
Such a witness would itself settle the small-measure alternative of the joint contract.
Ruling out particular splittings gives no witness, and the lower bound on the lag supplies no incompatible upper bound.
Neither alternative of G0001 is established.

### Source and review limits

I checked the retained published AD99, pp. 145–148, including Theorem 1.6 with \(2\kappa(2)=212\), and Smy71, p. 169, with the strict product threshold and the exclusion of zero and one.
I accept these external theorems at statement and applicability depth without a new review of their proofs.
I checked the retained FH24 blocks with \(t=\tan\psi_j\), giving \(\sec\psi_j\) and \(\tan(\pi/4+\psi_j/2)\), and Smy08 (33) at the discriminant normalization used before squaring in v29.
Gra84, p. 608, says finite-to-one, consistent with the superseding correction in R1491.
For the [Fuk19 argument](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf#page=14) I checked the strict part of Theorem 1.3.1 and the lattice extension stated with Problem 1.13 on p. 11.
The printed statements use compact convex bodies and the candidate supplies the strict open-cube calculation.
For [Tro22, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) I checked Proposition 2.34(1) and used the recorded inspection of Proposition 2.36 for square singular products.
The direct singular-basis calculation covers the rectangular maps too.
The Gro02 comparison uses different pairings and supplies no positive normal metric estimate.

The earlier R findings below concern their own inputs only.
R0515 records self-review of the retained norm argument, which I checked directly.
R1126 uses the later survey for reciprocity, and I checked the original theorem for this application.
I found no circular use of the proposed splitting or a height gap in the required inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v32.md#statement) | All hypotheses, normalizations, inequalities (1)–(6), quantifiers, thresholds and consequences. |
| [Finding](#finding) | [Binary assertions](../../claims/Yin_C_G0926_v32.md#binary-statement) | Both full reductions, (7)–(8), degree exception, eventual automorphisms and general integral lifts. |
| [Finding](#finding) | [Volume proof](../../claims/Yin_C_G0926_v32.md#volumes) | All exterior degrees, quotient isometry, primal and dual determinants, strict cube and one spread in (9)–(10). |
| [Finding](#finding) | [Trace-field estimate](../../claims/Yin_C_G0926_v32.md#trace) | Order basis, all embedding pairs, (11), norm divisor, (12), (1) and the two successive limits. |
| [Finding](#finding) | [Off-diagonal ranks](../../claims/Yin_C_G0926_v32.md#directions) | Each invariant summand, both upper bounds, quotient maps, (2)–(3) and asymptotic ranks. |
| [Finding](#finding) | [First lag and compression](../../claims/Yin_C_G0926_v32.md#commutator) | Existence and (4)–(5) at all positive lags with nonzero commutator, the factor of two, every rank and both endpoints. |
| [Finding](#finding) | [Rank minimum](../../claims/Yin_C_G0926_v32.md#minimization) | All parameter ranges in the minimization, integer endpoints, constants, (13) and conditional rank gain. |
| [Finding](#finding) | [Discriminant growth](../../claims/Yin_C_G0926_v32.md#growth) | Single orbit, damping, all multiplicities, (6), diverging degree and rank growth. |
| [Finding](#finding) | [Reduction proof](../../claims/Yin_C_G0926_v32.md#binary) | Exact index, both kernel dimensions, repeated factors, field restriction, order automorphisms and near-isometries. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v32.md#scope) | Full coefficient observation, descent, infimum, negation, remaining obligations and both Task alternatives. |
| [Finding](#finding) | [Input roles](../../claims/Yin_C_G0926_v32.md#origin) | Distinction between prior results, comparisons and the new deductions, without a priority finding. |
| [Finding](#finding) | [Normality and slopes](../../claims/Yin_C_G0926_v1.md#statement) | Metric conventions, expansion, lower polygon and (1)–(2) for the original companion. |
| [Finding](#finding) | [Quotient bounds](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, semistable segments, quotient and sublattice bounds and duality. |
| [Finding](#finding) | [Crossing proof](../../claims/Yin_C_G0926_v1.md#crossings) | All cuts, maximal weight, primitive tensor, orthogonal lifts and spread. |
| [Finding](#finding) | [Orbit minima](../../claims/Yin_C_G0926_v1.md#ranks) | Vandermonde argument for a normalized lattice and its dual, separate from the scaled pair. |
| [Finding](#finding) | [Trace order](../../claims/Yin_C_G0926_v6.md#metrics) | Quadratic extension, integral direct sum and embedding multiplicities only. |
| [Finding](#finding) | [Normal metrics](../../claims/Yin_C_G0926_v10.md#trace) | Hermitian complexification, conjugate coordinates and diagonal changes of metric. |
| [Finding](#finding) | [Reflected distance](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar identities used in the energy bound. |
| [Finding](#finding) | [Energy bound](../../claims/Yin_C_G0926_v18.md#statement) | Single list at exponent one, all powers of full degree and absolute small-measure constants. |
| [Finding](#finding) | [Energy definition](../../claims/Yin_C_G0926_v18.md#energy) | Reflection, diagonal, ordered pairs and depth \(2/d\). |
| [Finding](#finding) | [Depth comparison](../../claims/Yin_C_G0926_v18.md#scales) | Poisson kernel ratio, integration and uniformity at the two sampling depths. |
| [Finding](#finding) | [Energy upper bound](../../claims/Yin_C_G0926_v18.md#distances) | Mixed resultants, multiplicities and discriminant in (3)–(4). |
| [Finding](#finding) | [Powered energy](../../claims/Yin_C_G0926_v18.md#rotations) | Rotation product, diagonal gain and integral Vandermonde quotient in (5). |
| [Finding](#finding) | [Prime averaging](../../claims/Yin_C_G0926_v18.md#primes) | Separation, floors, interval, diagonal and cross terms and the uniform exponent in (1). |
| [Finding](#finding) | [Integral defects](../../claims/Yin_C_G0926_v27.md#integrality) | Primitive kernel, nonsaturated image, one spread in (4) and divisibility by four. |
| [Finding](#finding) | [Binary lift comparison](../../claims/Yin_C_G0926_v28.md#statement) | Full residue ring, exponent classes and distinction from conjugation. |
| [Finding](#finding) | [Two metrics](../../claims/Yin_C_G0926_v28.md#metrics) | Two mean slopes in (5) for comparison only. |
| [Finding](#finding) | [Chord parameters](../../claims/Yin_C_G0926_v29.md#statement) | Definition of the majorant for every integer \(N\ge2\). |
| [Finding](#finding) | [Unit height](../../claims/Yin_C_G0926_v29.md#coordinates) | Normalized embedding average and vanishing finite terms. |
| [Finding](#finding) | [Difference norm](../../claims/Yin_C_G0926_v29.md#chord) | Nontorsion unit, integral divisor and Vandermonde row estimate in (8). |
| [Finding](#finding) | [Two-metric product](../../claims/Yin_C_G0926_v30.md#metrics) | Positive singular product and two means in (6) for comparison. |
| [Finding](#finding) | [Splitting problem](../../claims/Yin_C_G0926_v31.md#statement) | Question concerning a rational decomposition permuted by the companion. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Log covolumes in their spans and the quotient convention. |
| [Finding](#finding) | [Refinement setting](../../claims/Yin_C_G0926_v31.md#bernoulli) | Integral decompositions, sampling and (1)–(2) as used for nilpotence. |
| [Finding](#finding) | [Companion theorem](../../claims/Yin_C_G0926_v31.md#companion) | Power hypotheses, first lag and (3)–(4) including the strict threshold. |
| [Finding](#finding) | [Projection blocks](../../claims/Yin_C_G0926_v31.md#metric) | Graph determinant, quotient compression and involution bound in (6)–(8). |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G0926_v31.md#transport) | One shift and the cost of the designated first split. |
| [Finding](#finding) | [Simultaneous refinement](../../claims/Yin_C_G0926_v31.md#crossing) | Crossed sample marginals, submodularity and (9) on the quotient. |
| [Finding](#finding) | [Commuting windows](../../claims/Yin_C_G0926_v31.md#window) | Stabilization, translation and the bound \(\delta+2\mu\). |
| [Finding](#finding) | [First commutator](../../claims/Yin_C_G0926_v31.md#nilpotence) | Separate quotients, spectral comparison and integrality at the stated threshold. |
| [Finding](#finding) | [Square-zero example](../../claims/Yin_C_G0926_v31.md#example) | Rank one, square zero and obstruction to realizing the list by conjugation. |
| [Finding](#finding) | [Splitting criterion](../../claims/Yin_C_G0926_v31.md#scope) | Subsequence existence question and remaining nilpotence obstruction. |
| [Finding](#finding) | [Distinct inverse pairs](../../claims/Yin_C_G0345_v68.md#blocks) | Multiplicative independence under torsion separation only. |
| [Finding](#finding) | [Field hypotheses](../../claims/Yin_C_G0345_v78.md#statement) | Bounded total logarithmic measure and growing degree without minimality. |
| [Finding](#finding) | [Field automorphisms](../../claims/Yin_C_G0345_v78.md#subfields) | Joint degree \(d\), absolute height product and eventual exclusion of other images. |
| [Finding](#finding) | [Reciprocal convention](../../claims/Yin_C_G0910_v16.md#statement) | Even degree, fixed monic and constant coefficients. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal pairs and central coordinate. |
| [Finding](#finding) | [Powering and reduction](../../claims/Yin_C_G0911_v1.md#digits) | First Frobenius digit, factor selection, all-power endpoint and strict reciprocity cutoff. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit preservation and nonincrease of the strictly positive log measure. |
| [Finding](#finding) | [Coefficient reduction](../../claims/Yin_C_G0904_v244.md#digits) | Universal first digit over the prime field with multiplicities. |
| [Finding](#finding) | [Elementary prime interval](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, uniform prime supply at real lower endpoints. |
| [Finding](#finding) | [Volume comparison](../../claims/Yin_C_G0147_v205.md#application) | Strict translate argument on the integer lattice for comparison. |
| [Finding](#finding) | [v1 selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Slope and orbit estimates with the corrected source finding. |
| [Finding](#finding) | [v6 selection](../../claims/Yin_C_G0926_v6.md#decision-trace-order-gaussian-events) | Order basis and selected review only. |
| [Finding](#finding) | [v10 selection](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Normal coordinates and selected review only. |
| [Finding](#finding) | [v18 selection](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Single-orbit estimate, prime inputs and selected review. |
| [Finding](#finding) | [v27 selection](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Integrality argument and selected review. |
| [Finding](#finding) | [v28 selection](../../claims/Yin_C_G0926_v28.md#decision-two-normal-metrics) | Two-metric comparison and selected review. |
| [Finding](#finding) | [v29 selection](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | Unit difference bound and selected review. |
| [Finding](#finding) | [v30 selection](../../claims/Yin_C_G0926_v30.md#decision-four-binary-products) | Two-metric singular product and selected review. |
| [Finding](#finding) | [v31 selection](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Companion theorem, angle estimates, example and selected review. |
| [Finding](#finding) | [C345 v68 selection](../../claims/Yin_C_G0345_v68.md#decision-large-symmetric-blocks-reviewed) | Independence argument and selected review. |
| [Finding](#finding) | [C345 v78 selection](../../claims/Yin_C_G0345_v78.md#decision-record-field-structure-reviewed) | Field automorphisms, required inputs and selected review. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Reciprocal observation setting and selected review. |
| [Finding](#finding) | [C911 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | First digit, reduction and selected review. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm descent within the retained proof and actual review relationship. |
| [Finding](#finding) | [C219 v9 selection](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Elementary interval argument and selected review. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Coefficient reduction and selected review. |
| [Finding](#finding) | [C147 v205 selection](../../claims/Yin_C_G0147_v205.md#decision-volume-obstruction) | Volume argument comparison and selected review. |
| [Finding](#finding) | [Height product](../literature/AD99/Yin_U001.md#ad99-u001) | Published Theorem 1.6 at rank two with actual joint degree. |
| [Finding](#finding) | [Height convention](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | Absolute coordinate heights and product exponent. |
| [Finding](#finding) | [AD99](../../literature/pdf/AD99--published.pdf#page=4) | Printed pp. 145–148, height, joint field and Theorem 1.6 at statement depth. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Original edition and scope of the existing inspection. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and exact polynomial sign. |
| [Finding](#finding) | [Endpoint qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma qualification does not enter the theorem application. |
| [Finding](#finding) | [Smy71](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and conclusion for the nontorsion integral endpoint. |
| [Finding](#finding) | [Survey reduction](../literature/Smy08/Yin_U002.md#smy08-u002) | Earlier source role in C911, with Smy71 used directly in v32. |
| [Finding](#finding) | [Survey convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Sign convention in the older reduction only. |
| [Finding](#finding) | [Survey edition](../literature/Smy08/Yin_U003.md#smy08-u003) | Author preprint and printed page mapping for (33). |
| [Finding](#finding) | [Vandermonde estimate](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Hadamard row argument for (33) before squaring. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=15) | Printed p. 336, equation (33) for complex polynomials. |
| [Finding](#finding) | [Normalized places](../literature/Xia24/Yin_U001.md#almost) | Height convention on units only. |
| [Finding](#finding) | [Grayson conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Log covolume slope, quotient and lower polygon. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index for arbitrary subgroups. |
| [Finding](#finding) | [Gra84](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, Lemma 1.15 and polygon discussion. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Spring 2019, §1.3, pp. 10–11, strict translate proof and lattice extension. |
| [Finding](#finding) | [FH24 idempotent](../../literature/pdf/FH24.pdf#page=3) | ArXiv v1, pp. 3–4, Lemma 2.2 and Theorem 2.3, positive block singular values. |
| [Finding](#finding) | [FH24 involution](../../literature/pdf/FH24.pdf#page=5) | Section 3, pp. 5–7, positive tangent parameter and reciprocal singular pair. |
| [Finding](#finding) | [Gross edition](../literature/Gro02/readme.md#coxeter-half-lattice-selected-inspection) | Identification of the author preprint and comparison scope. |
| [Finding](#finding) | [Gross inspection](../literature/Gro02/Yin_U001.md#gro02-u001) | Scope of the recorded definitions and formulas. |
| [Finding](#finding) | [Coxeter comparison](../literature/Gro02/Yin_U001.md#coxeter-decomposition) | Additive decomposition with prescribed restricted forms only. |
| [Finding](#finding) | [Trace comparison](../literature/Gro02/Yin_U001.md#trace-multiplier-interface) | Trace forms and ideals in the source construction only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 evidence on the filtration, crossing proof, two flags, orbit minima and strict cube argument. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding interpretation of Lemma 1.15 at the same lattice interface. |
| [Finding](#finding) | [R1586](Yin_R_G1586_v1.md#finding) | Independent v6 check of the order decomposition and embedding counts. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Independent v10 check of normal coordinates and reflected distance. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent v18 evidence on the single orbit, both energy bounds and their uniform constants. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent v27 evidence on the common-metric bound and integral binary defects. |
| [Finding](#finding) | [R1823](Yin_R_G1823_v1.md#finding) | Independent v28 comparison of the two slopes and the residue-ring setting. |
| [Finding](#finding) | [R1825](Yin_R_G1825_v1.md#finding) | Independent v30 comparison of image and quotient in two metrics. |
| [Finding](#finding) | [R1826](Yin_R_G1826_v1.md#finding) | Independent v29 evidence on unit heights and the difference estimate. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent v31 evidence on angle, transport, first lag, nilpotence and example. |
| [Finding](#finding) | [R1827 source scope](Yin_R_G1827_v1.md#attribution-and-prior-evidence) | Identification of FH24 blocks and the v1 source conventions. |
| [Finding](#finding) | [R562 v68](Yin_R_G0562_v68.md#permutation-blocks-review) | Independent evidence on independence of roots on distinct inverse pairs. |
| [Finding](#finding) | [R562 v78](Yin_R_G0562_v78.md#record-field-restrictions) | Independent evidence for the automorphism argument alone. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 check of rational rank and recovery at full rank. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent evidence on the first digit, factor reduction and endpoint. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed C231 argument, restricted here to norm descent. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent check of universal first-digit reduction. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent check of the elementary prime count. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Strict volume attribution in the unit-lattice application only. |
| [Finding](#finding) | [R1630](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | [Tro22, Winter 2022, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), Propositions 2.34(1) and 2.36 for square operators. |
| [Finding](#finding) | [R1615](Yin_R_G1615_v1.md#review-correspondence-and-source-completeness) | Direct source check recorded for the distinct-index singular products in Tro22, Proposition 2.36. |
| [Finding](#finding) | [R1624](Yin_R_G1624_v1.md#attribution-comparison-and-limits) | Same singular-product locator for attribution only. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#evidence-and-source-completeness) | Scope of the earlier square singular-product comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion limits for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain, total measure and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 observation requirement and route limits only. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Route context only. |
