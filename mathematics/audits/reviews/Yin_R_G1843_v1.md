---
author: Yin
---

# Independent review of rational first returns and common stable lattices

<a id="finding"></a>
## Whole-proof finding for C926 v41

At 2026-12-15T10:13 UTC I found the [whole claim](../../claims/Yin_C_G0926_v41.md#statement) mathematically supported at its stated scope.
The prescribed projection separates all unequal return indices on \(W\), yet has a small nonzero product on \(K\) and a denominator divisible by \(B\) on every lattice in (7).
These conclusions concern that projection and leave the existence of other integral splittings open.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified working-file SHA-256 `5BCF92B054CDBD7E980D6C1BF4C33BE608484687E12D1950FCC3F31583F000DB` of lines 1–416, before any decision append.
I read the assignment, applicable rules, selected Task, adopted contract and allocation, then v41, its mathematical inputs and the cited source passages.
The candidate itself mentions the example in R1840.
I formed my first findings before opening prior review findings or consulting the dependency verdicts.
I then compared the relevant decisions, review arguments, relationships and bindings, including the earlier objection and its scope.
There was no `mathematics/erratum.md` at inspection.
This is a mathematical review of the fixed text, without proof-assistant verification, adoption or Task completion.

### Which lattice is required

Irreducibility gives the power basis and the unit constant term gives determinant of modulus one, also for every signed power.
A lattice inclusion under such a power is equality by the integral inverse.
For a rational idempotent the denominators are finite in a lattice basis and the sets of clearing integers for \(F\) and \(I-F\) coincide.
In the forward implication of (1), clearing the coordinates of a rational basis of \(K\) shows that \(L\cap K\) has full rank there.
The same intersection works for every compressed power because \(A^t L\subseteq L\) for \(t\ge0\).
Conversely the sum of the first \(d\) translates of a single \(\Lambda\) lies in a fixed rational multiple of \(O\) and contains the translates of any one nonzero \(x\in\Lambda\).
These form a basis since multiplication by \(x\) is invertible.
The monic integral recurrence closes the last translate, and \(bF\) sends the sum into the original lattice \(\Lambda\).
For \(b=1\) idempotence gives the integral direct sum with images of \(F\) and \(I-F\).
There is no need to identify the original \(\Lambda\) with the full intersection for general \(b\).

The \(k\) blocks of \(6N+1\) indices cover \(0,\ldots,H-1\) without repetition, including the endpoints of every negative translate.
The center vectors are independent, and the prescribed columns fix them and land in their span.
Thus every extension into \(K\) satisfies (2), even when \(H=d\) and there is nothing to extend.
For (7) the exponent \(m|q|\) belongs to \((N,2N]\) if \(|q|\le N\) and equals \(|q|\) otherwise.
Repeated stability under \(A^q\) therefore makes \((b/B)I\) preserve \(L\cap K\).
An integral matrix of this scalar on a lattice of positive rank forces \(B\mid b\), with all prime multiplicities.
This uses neither stability under \(A\) itself nor a field generation condition on \(\alpha^q\).

### Metric and error bounds

The positive weights in (9) coincide on conjugate pairs.
The weighted embedding matrix on the full power basis is invertible by separability and gives a real inner product for which the complexified embedding diagonalizes \(A\) isometrically.
The identity \(\lvert N_{V/\mathbb Q}(\alpha)\rvert=1\) gives \(\sum |s_\sigma|=2\mu\).
For the reflected roots, the same-side normalized distance is the distance of the two reflected points, and the mixed distance is \(\lvert1-w_\sigma\overline{w_\tau}\rvert\).
The disk identity covers boundary roots as well.
After insertion of \(R\), the \(d(d-1)\) ordered distinct pairs contribute a factor at least \(R^{d(d-1)/2}\) times the absolute discriminant divided by \(e^{2(d-1)\mu}\).
Each diagonal factor is at least \(1-R\).
The discriminant is up to sign the resultant with the derivative, a nonzero integer, so \(-\log\lvert\operatorname{disc}P\rvert\le0\) in (10).
Absolute convergence for each \(0<R<1\) justifies summation before choosing \(R=e^{-1/d}\).
Then \((1-R)^{-1}\le d+1\) and \(R^m\ge e^{-1}\) through \(H\le d\), giving (11) uniformly for \(\mu\le C\).

In the Gram comparison the phases agree also for negative differences.
The two exponents lie between \(-4H|s_\sigma|\) and zero, so their exponentials differ by at most \(4H|s_\sigma|\).
Averaging and taking the Hilbert–Schmidt norm over \(H^2\) entries costs at most \(8H^2\mu/d\).
The squared error for the off-diagonal terms counts \(2(H-m)\) entries at distance \(m\), with \(m(H-m)\le H^2\).
This gives (12), since (3) implies \(H^2/d\to0\) for bounded measure.

In range and perpendicular coordinates the difference \(Q-Q^*\) for an idempotent has two off-diagonal blocks of equal Hilbert–Schmidt norm.
This proves (13), including the complementary cost.
Once the Gram spectrum lies in \([1/2,3/2]\), conjugation to the metric costs at most \(\sqrt3\).
The commutator with \(J\) costs at most \(2\|G-I\|_{\rm HS}\) before multiplication by \(G^{-1}\), whose norm is at most two.
The \(4Nk\) changed entries have size \(1/B\), and the orthogonal projection onto the common image cancels when comparing \(F_D\) and \(J\).
Extension by zero on the orthogonal complement preserves this estimate.

For the other columns the sum of the rank-one norm errors is at most \(T/D_0\).
The dual norms use the entire power basis and \(T\) is finite independently of \(B\).
Taking a sufficiently large multiple of \(B\) gives the \(1/d\) bound without needing uniform conditioning of that basis.
The centers stay fixed and the image is unchanged, so (4) follows with all four terms tending to zero.
For \(B\ge dT\) one may take \(D_0=B\), and the column at \(c_0+N+1\) gives a primitive basis vector divided by \(B\).
This proves exactness on \(O\), including \(T=0\) when \(H=d\).
The growth assumption \(B\ge d\) in (8) alone supplies no such rounding guarantee.

### The two orders and the finite interval

For either sign of \(n\), (2) gives \(FU^{\pm1}F=0\).
Both \(FU\) and \(FU^{-1}\) thus square to zero on \(V\), killing every coefficient of index at least two on \(W\).
In \(S_0T_1\) the terms contain \(EF\) or \(FU^{-1}F\), and in \(S_1T_0\) they contain \(F|_W\) or \(FUF\).
Inversion supplies the two reverse products.
Also \(U^{-1}K\subseteq W\) maps onto \(K\) by \(FU\), verifying the exit rank.

On \(K\) the earliest projection to \(K\) at step \(a\) acts first, leaving \(C_{m-a}\) on the left in (14).
For \(m<j\) all positive compressions through \(m\) vanish.
At \(j\) and \(j+1\) the exponents in modulus lie in \((N,3N]\), including \(3N\) when \(|n|=N\).
The only extra term at \(j+1\) is \(C_j\widetilde S_0=0\) since \(j\ge2\) and \(\widetilde S_0=C_1=0\).
The same argument for the inverse gives the four scalar coefficients in (6).
The product has operator norm \(B^{-2}\le1/4\) in any metric.
On exchange the internal dimension is \(d-k\), and \(j\le N+1\le 2(d-k)\) since \(d-k\ge6Nk\).
The lower bound on nonzero products is vacuous on \(W\) and violated on \(K\) within that square.

For (8), \(H\le7d^{3/8}\) gives (3) and both ranks diverge.
Positive measure excludes roots of unity and degree-one units.
Voutier's bound gives \(1/(100\mu)<(\log(3d))^3/200=o(d^{1/8})\), implying the floor inclusion and forcing \(d\to\infty\) whenever \(\mu\to0^+\).
When the shorter choice of \(N\) is positive, it only decreases \(H\) for large \(d\), so (3) still holds.
The empty shorter interval gives no positive power, and (8) uses no division when \(\mu=0\).
One chooses \(N\) before \(F\), as a longer zero interval would contradict (2) at \(N+1\).

Normality and the zero sum of the signed logarithms give total expansion \(|n|\mu\) with conjugate multiplicities for both signs.
On a shrinking sequence \(2h+h^2/2\) is eventually at most \(1/200\), independently of \(n\).
This gives the asserted inner interval, while any exponent passing the test has \(|n|\le1/(100\mu)\).
Only the numerical test transfers.
Equation (7) excludes integrality for these projections even on the original order, so neither the trace conclusion of v36 nor the rank estimate of v39 is invoked.

### Arithmetic and logical scope

The final companion column contains all lower coefficients with reversed sign.
On the reciprocal perturbations the \(d/2-1\) pairs and the middle coefficient have disjoint supports, giving rank \(d/2\).
The recurrence and integer discriminant use the original polynomial.
There is no inference of coefficient recovery from the initial compressed powers.

For integral projections the graph lift from the orthogonal quotient has Gram operator \(I+D^*D\), so \(2\delta=\sum_i\log(1+t_i^2)\) for singular values \(t_i\) of \(D\).
The logarithmic bound and the linear terms in the determinant give \(2\delta\le h^2\le e^{2\delta}-1\), uniformly in rank.
Thus the two vanishing conditions agree in the supply question.
Its negation requires one genuine shrinking sequence with degree preserved under every positive power and one positive lower bound for all eligible metrics, lattices and nontrivial projections eventually.
Failure of every such eventual bound on a fixed sequence permits strictly increasing indices with \(h<1/j\), and the converse follows immediately.
Failure for the particular projections in (2) cannot give that universal lower bound.
No shrinking sequence or uniform Mahler gap follows from this argument.

### Sources and prior evidence

I verified the retained author editions visually at the pages bound below.
Voutier's Corollary 2 applies to the nonzero nontorsion root of degree \(d\ge2\), with \(d\,h(\alpha)=\mu\) and numerator \(2\) over \((\log(3d))^3\).
I accept this external input at statement and applicability depth without auditing its proof.
In AJL16 the substitution \(1/z\) gives the direct block plus \(z\) times the output block, resolvent \((I-zFU|_K)^{-1}\) and input block in that order.
Only the realization convention is relevant.
I found no unresolved source use.

The reflected-pair estimate was checked anew for one polynomial without requiring reciprocity or a second set of traces.
I could not match the pre-decision text of C926 v1 to the candidate digest in R1491, so I checked the current singular-value formula directly and compared it with the precise scope covered by R1835.
The R1491 source correction concerns the filtration only.
The full pre-decision texts of v31, v35, v36 and v39 match the respective digests in their reviews.
I used prior findings only within the scopes below.

For the historical comparison in R1840, the polynomial divides \(t^6-1\) and the orthogonal action has \(U^{\pm1}w\in W\).
The same square-zero calculation gives separation on \(W\).
The exit reads the \(e_2\) coordinate, giving complementary coefficients \(-1/2,-3/4\) at indices one and three from \(Uw\) and \((EU|_W)^2Uw\).
Orthogonality gives the reverse coefficient by adjunction and hence the product \(3/8\).
The failed implication in v38 and the restricted replacement in v40 supply no premise of v41.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v41 Statement](../../claims/Yin_C_G0926_v41.md#statement) | Full domain, unit and lattice conventions, rational idempotent, both quantifiers in (1) and denominator. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_G0926_v41.md#parameters) | Dimensions, (2)–(4), dependence on the measure bound and the separate exact denominator assertion. |
| [Finding](#finding) | [Return assertions](../../claims/Yin_C_G0926_v41.md#returns) | Both summands, both directions, all indices, signed powers, operator norm and all lattice quantifiers in (5)–(7). |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0926_v41.md#windows) | Fixed choice before constructing the projection, (8), both ranks, positive short choice and inclusion. |
| [Finding](#finding) | [Lattice equivalence](../../claims/Yin_C_G0926_v41.md#proof) | Full intersection, cyclicity, discreteness, integral recurrence and simultaneous inclusions in (1). |
| [Finding](#finding) | [Monomial blocks](../../claims/Yin_C_G0926_v41.md#monomials) | All translates and endpoints, basis independence, fixed centers and arbitrary rational extension. |
| [Finding](#finding) | [Normal metric](../../claims/Yin_C_G0926_v41.md#gram) | Positive definiteness, normality, reflection, logarithmic series, ordered discriminant, radial and Hilbert–Schmidt estimates in (9)–(12). |
| [Finding](#finding) | [Extension and rounding](../../claims/Yin_C_G0926_v41.md#rounding) | Identity (13), commutator and metric constants, common image, dual norms, error, threshold and exactness on the order. |
| [Finding](#finding) | [Return calculation](../../claims/Yin_C_G0926_v41.md#products) | Square-zero factors, mixed products, exit rank, order of (14), endpoints, exchange and cutoff. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0926_v41.md#divisibility) | Both exponent ranges, signed powers, scalar integrality, prime multiplicity and fractional ideals. |
| [Finding](#finding) | [Power range](../../claims/Yin_C_G0926_v41.md#range) | Both limits, floor cases, degree growth, total expansion, numerical smallness and missing lattice hypothesis. |
| [Finding](#finding) | [Provenance and sources](../../claims/Yin_C_G0926_v41.md#sources) | Project method, historical comparison, transfer convention and single external bound. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0926_v41.md#scope) | Full coefficient rank, comparison with integral results, diagonal selection, exact negation and limits for G0001. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Total expansion, singular values of a normal operator and counting multiplicities. |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Location of the historical source correction only. |
| [Finding](#finding) | [C926 v31 costs](../../claims/Yin_C_G0926_v31.md#angle-cost) | Covolume convention for an integral projection on its own lattice. |
| [Finding](#finding) | [C926 v31 graph lift](../../claims/Yin_C_G0926_v31.md#metric) | Orthogonal quotient and determinant identity (6) for the angle. |
| [Finding](#finding) | [C926 v31 question](../../claims/Yin_C_G0926_v31.md#scope) | Separate roles of the splitting supply and exclusion questions. |
| [Finding](#finding) | [C926 v35 returns](../../claims/Yin_C_G0926_v35.md#statement) | Block order, coefficient formula (1) and index versus time only. |
| [Finding](#finding) | [C926 v35 convention](../../claims/Yin_C_G0926_v35.md#origins) | Realization convention and limits of the comparison. |
| [Finding](#finding) | [C926 v35 criterion](../../claims/Yin_C_G0926_v35.md#criterion) | Distinct integral endomorphism norm hypotheses for comparison only. |
| [Finding](#finding) | [C926 v36 obliqueness](../../claims/Yin_C_G0926_v36.md#statement) | Orthogonal range coordinates, Hilbert–Schmidt cost, scalar penalty and algebraic return coordinates. |
| [Finding](#finding) | [C926 v36 angle](../../claims/Yin_C_G0926_v36.md#lattice) | Integral decomposition and both inequalities in (2). |
| [Finding](#finding) | [C926 v36 trace test](../../claims/Yin_C_G0926_v36.md#powers) | Precise signed threshold and missing integrality hypothesis of (4). |
| [Finding](#finding) | [C926 v36 cost proof](../../claims/Yin_C_G0926_v36.md#criterion) | Graph singular values and dimension-free comparison in (2) only. |
| [Finding](#finding) | [C926 v36 power proof](../../claims/Yin_C_G0926_v36.md#trace) | Normal expansion, degree condition and need for the same integral projection. |
| [Finding](#finding) | [C926 v36 sources](../../claims/Yin_C_G0926_v36.md#sources) | Block and transfer conventions only. |
| [Finding](#finding) | [C926 v36 scope](../../claims/Yin_C_G0926_v36.md#scope) | Distinction between the two splitting questions. |
| [Finding](#finding) | [C926 v39 domain](../../claims/Yin_C_G0926_v39.md#statement) | Original order, metric and integrality requirements only. |
| [Finding](#finding) | [C926 v39 rank](../../claims/Yin_C_G0926_v39.md#rank-statement) | Domain of (4) and reason it cannot be applied here. |
| [Finding](#finding) | [C910 v4 hypotheses](../../claims/Yin_C_G0910_v4.md#upper) | Scope of the two-polynomial statement, which is not assumed. |
| [Finding](#finding) | [C910 v4 discriminant](../../claims/Yin_C_G0910_v4.md#tail) | Reflected distances, radial regularization, ordered pair product and logarithmic expansion only. |
| [Finding](#finding) | [C345 v280 reflection](../../claims/Yin_C_G0345_v280.md#reflection) | Folding and the disk identity underlying the distance comparison. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and monic normalization. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free coefficient directions and rational affine rank, without use of the perturbation conclusion. |
| [Finding](#finding) | [C926 v38 graph](../../claims/Yin_C_G0926_v38.md#statement) | Historical indexing and two norm thresholds only. |
| [Finding](#finding) | [C926 v38 square](../../claims/Yin_C_G0926_v38.md#one-sided) | Finite product condition in the example cited by v41. |
| [Finding](#finding) | [C926 v38 old implication](../../claims/Yin_C_G0926_v38.md#rank-one) | Scope of the failed assertion (8) and the overlap in (9) only. |
| [Finding](#finding) | [C926 v38 correction](../../claims/Yin_C_G0926_v38.md#correction) | Disposition of the old objection and boundary of the comparison. |
| [Finding](#finding) | [C926 v40 graph](../../claims/Yin_C_G0926_v40.md#statement) | Operator norm and threshold convention only. |
| [Finding](#finding) | [C926 v40 square](../../claims/Yin_C_G0926_v40.md#one-sided) | Internal dimension after exchange and range of the lower bound in (2). |
| [Finding](#finding) | [C926 v40 restriction](../../claims/Yin_C_G0926_v40.md#rank-one) | Additional hypotheses of the revised implication, for comparison only. |
| [Finding](#finding) | [C926 v40 denominator](../../claims/Yin_C_G0926_v40.md#denominator) | Earlier denominator on a specified lattice, for comparison only. |
| [Finding](#finding) | [Voutier source unit](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict constant and degree normalization at statement depth. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Identification of the author edition and page numbering. |
| [Finding](#finding) | [Voutier p. 1](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Direct inspection of arXiv:1211.3110v1 and the height and minimal polynomial conventions. |
| [Finding](#finding) | [Voutier p. 3](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Theorem hypotheses and normalization, distinct from the bound used. |
| [Finding](#finding) | [Voutier p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Direct inspection of Corollary 2, first bound with the cube outside the logarithm. |
| [Finding](#finding) | [AJL16 source unit](../literature/AJL16/Yin_U001.md#ajl16-u001) | Edition and the distinct scope of the Section 3 comparison. |
| [Finding](#finding) | [AJL16 p. 1](../../literature/pdf/AJL16--arxiv-v2.pdf#page=1) | Author and version identification for arXiv:1410.0283v2. |
| [Finding](#finding) | [AJL16 p. 4](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Direct inspection of Section 2.1, (2.1)–(2.2), block positions and reciprocal variable. |
| [Finding](#finding) | [R562 v280](Yin_R_G0562_v280.md#finding) | Independent disk folding check only. |
| [Finding](#finding) | [R1167](Yin_R_G1167_v1.md#finding) | Independent reflected-pair and discriminant calculation under the earlier hypotheses. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent singular-value and normal expansion check at the earlier input. |
| [Finding](#finding) | [R1491 source correction](Yin_R_G1491_v1.md#source-recheck) | Scope of the finite-fibre correction only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the reciprocal observation space and rank. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent graph volume calculation and original splitting scope. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent transfer convention and return indexing. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Independent angle comparison, complementary cost, normal expansion and signed power hypotheses. |
| [Finding](#finding) | [R1839](Yin_R_G1839_v1.md#finding) | Independent check of the domain of the integral rank bound. |
| [Finding](#finding) | [R1840](Yin_R_G1840_v1.md#finding) | Four-dimensional example of zero logarithmic measure, products at distinct indices on both summands and the earlier objection. |
| [Finding](#finding) | [R1842](Yin_R_G1842_v1.md#finding) | Independent comparison of the old example with the corrected restrictions and finite index convention. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and review scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion criteria for comparison. |
| [Finding](#finding) | [Adopted joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, polynomial domain and both alternatives. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15, 2026 requirement to observe the full arithmetic input and scope of the return question. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | First splitting and angle-cost question only. |
