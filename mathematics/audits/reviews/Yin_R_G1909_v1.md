---
author: Yin
---

# Binomial generators of equal signed sums and the remaining components on shrinking sequences

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:44 UTC I found the full [statement and argument of C917 v201](../../claims/Yin_C_G0917_v201.md#statement) supported, including (1)–(6) and both sufficient criteria on strict degree records.
The growth in (6) is necessary along a sequence with positive total logarithmic measures tending to zero.
The proof establishes neither proposed upper bound and leaves both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and scope and verified SHA-256 `EE34962FB55B408A5BA755F5FFB859F21787CFB23E74AAEB999E6D6CCD4AA440` before opening the working file.
This finding covers its 33,378 bytes through line 568 before any later decision.
I read the rules and Task context, examined the claim, its mathematical inputs and the relevant source passages, and formed my own findings before consulting prior project review verdicts.
The supplied texts identify the earlier methods and point to dependency reviews.
I then compared the selected decisions, findings, relationships and input bindings at the scopes below.
I found no local mathematics erratum file.
This is a mathematical review without a Claim assessment or Task completion decision.

### Generators and the finite comparison

Monic division gives the integral power basis of the order and determines the coordinates of \(v_d\) since \(d<d^2\).
A perturbation on the reciprocal space changes coordinates \(1,\ldots,g\) by the negatives of its \(g\) free coefficients.
This proves full rank at the input and makes no inference about recovering the polynomial from the output counts.
Nontorsion and nonvanishing distinguish the \(2n+1\) letters, giving singleton fibers at lengths zero and one.

The images \(u^k e_y\) separate multidegrees even for the variable of the zero letter.
Inside each fiber the kernel has coordinate sum zero.
An edge difference factors by a shared variable, and in the reverse direction each lower-length contribution in this multidegree has a nonconstant monomial multiplier.
Quotienting the fiber space by these differences therefore leaves one independent class per component, detected by its coefficient sum.
The remaining kernel has dimension \(c_k(y)-1\).
Tree differences span it and are independent.
A redundant image in this space would make a generator removable using the others and lower lengths, since higher lengths cannot contribute.
This checks minimality for each multidegree and the sum \(b_k\).

For (7), the excess of the truncated quotient series over \((1-t^q)H_R^{[N]}(t)\) is
\[
 t^q\left(H_R^{[N]}(t)-H_R^{[N-q]}(t)+H_{\operatorname{ann}_R(f)}^{[N-q]}(t)\right)\ge0 .
\]
This follows degree by degree from kernel and cokernel dimensions, including \(j<q\), and remains true for a zero image.
At the common cutoff \(n\) all factors are positive and the higher relations have no effect.
The three choices per exponent give distinct monomials of degree at most \(n\) in the initial ring.
Their contribution is \((1+2t)^n\).

Repetition and signs preserve the radius \(j\max(1,|\sigma\alpha|)^{n-1}\) for \(j\ge1\).
A common box bounds each difference by less than \(1/2\) at real embeddings and \(\sqrt{2}/2\) at complex ones, forcing equality by the integral norm.
The \(4R+2\le8R\) estimate in each real dimension counts a complex pair twice, yielding the total exponent \((n-1)\mu\), including conjugates on the circle.
The uniform bound with \(j=n\) includes \(Y_0\).
The geometric sum and logarithms give (1) and (2) with the stated sign of the error.

### Separated pairs and the equation count

At length at least three, replacing two padding zeros by an opposite pair keeps a letter of the padded vertex and reaches a vertex sharing the chosen letter with any given expansion.
Coincident vertices and the choice of zero cause no exception.
At length two the zero fiber has \(n+1\) isolated vertices, hence excess \(n\) and \(n(n+1)\) ordered distinct pairs.
The added star removes exactly that excess.
At larger lengths its excess is already zero.

In a disconnected nonzero fiber, deleting two zeros or a nonempty vanishing sum of nonzero letters would shorten the length by at least two.
This would imply connectivity at length at least three and force the sum to be zero at length two.
Separated endpoints share no letter, so together they have at most one zero.
An opposite pair within one or a common letter across them would be necessary for formal cancellation.
Thus the signed occurrence count in (9) is exact.
A proper nonempty vanishing submultiset would use both sides and leave nonempty complements on both sides, since the complementary sums agree and a one-sided vanishing sum is excluded.
Replacing the longer selected part by the shorter and padding retains a nonzero letter from the first complement and introduces a nonzero letter from the opposite endpoint.
This contradicts separation, including when both parts have equal size.

For (10) the pivot is nonzero, and every nonempty left zero subsum after division would give a forbidden proper subrelation.
With signs fixed, the Cartesian power of the infinite cyclic group has rank \(m=\ell-1\), even when particular coordinates coincide.
AV09 therefore gives exponent \(4m^4(2m+1)\) on base \(8m\).
Nontorsion recovers each exponent difference and the pivot has at most \(n\) positions.
Both lengths, all signs and the assignments of occurrences to ordered endpoints cost at most \(2^{4k+1}\) together, since padding is forced.
The power exponent is at most \(320k^5\), and \(\log(16k)\le(5/2)\log(2k)\).
The remaining \(224k^5\log(2k)\) in (10) covers the binary choices and adding \(n\).
Each nonzero fiber contributes at most its ordered count to \(b_k\).

### Counting all quotient supports

For a separated pair over \(y\ne0\) the nonzero \(F\) gives a nonzero integral quotient of degree at most \(n-1-d\).
On its proposed support the convolution system has diagonal \(P(0)=\pm1\), even at a position where the output coefficient vanishes.
The magnitudes of those output coefficients, with one slack variable, allow \(\binom{2k+s}{2k}\) lists.
At most \(2k\) nonzero entries need signs.
Recovering the full \(F\) and allowing the endpoint assignments gives (11), with no dependence on coefficient heights.

Disconnected translates of \(P\) would give nonzero multiples on disjoint supports, hence proper vanishing submultisets of the actual signed occurrences.
The tree walk thus covers all of \(H\) using an initial index and \(2(s-1)\) differences with at most \(p^2\) choices each.
For (12) one reference pair suffices for the whole nonempty class at fixed \(P,k,s\).
Intersections within each type as well as across types ensure disjoint unions of carried exponents for different components.
Thus coefficient comparison works separately in each component even with internal cancellations.
Cancelling \(Q_0\) gives \(F_E=P Q_E\).
Neither side can vanish since the component has a vertex with a nonzero coefficient.
A second component would again give a proper vanishing subrelation.

Pruning preserves every quotient vertex.
In the closed traversal the number of segments is the sum of degrees at those vertices, at most \(2(s+f-1)-2f=2s-2\).
A singleton has no segments.
The two endpoint terms in each displacement belong to \(D\), while each interior visit adds a difference from \(W\).
At most \(6k\) steps thus allow total absolute coefficient sum at most \(12k\) across at most \(2s^2\) array entries.
For a given segment count, padding, a slack variable and signs give the array count in (14).
The ordered endpoint choices cost at most \((2k)^{4s}\).
These data determine all successive quotient indices and their set, so there is no further factor for trees, internal paths or reference pairs.

In the logarithm of (14), the binomial contributes at most \(12k[1+\log(1+s^2/k)]\).
Writing \(s\log k=s\log(s^2/k)+2s\log(k/s)\) bounds the endpoint cost by \(4k\log(1+s^2/k)+O(k)\) for \(s\le k\).
This also holds for \(s^2<k\), when the first summand is negative.
The other factors including (11), apart from \(n\), cost \(O(k)\) in the logarithm.
This verifies both ranges of (3).
For (4) the geometric ratio \(2p^4\) costs at most \(4B k\) in the exponent up to \(Bk/\log(2p)\).
The square-root range has \(s^2/k\le B^2\), with at most \(k\) terms through \(k\).
Its portion above \(k\) requires \(k<B^2\), where (10) bounds the entire sum with a constant depending only on \(B\).

### Weighted loss, both tails and change of argument

Over nonzero sums only pairs from different original components can lower the count, and ordered pairs overcount the added undirected edges.
Together with the zero fiber this gives (15).
Taking the union of the two ranges in the maximum defining \(S_k\) covers all eligible support sizes.
The first bound in (3) costs at most \(4akL\) beyond \(O(k)\) in the logarithm after removing \(n\).
The second costs at most \(32akL\) since \(s^2/k\le\mu^{-2a}\) there.
The factor \(k\) from summing and the exceptional zero contribution are absorbed in the absolute exponential factor.
As \(32a=1/32\le1/8\), the normalized weighted sum is bounded by a geometric series starting at degree two with ratio \(e^{C''}\mu^{7/8}\), giving the uniform \(O(\mu^{7/4})\).

Vou96 applies to every root in the stated domain.
It forces \(d\to\infty\), \(L=O(\log\log(3d))\) and
\[
 \frac{d\log(8n)}{n\mu}=O\!\left(\frac{\log^4(3d)}d\right)=o(1).
\]
In particular \(n\mu\to\infty\).
The floor in \(K\) still gives \(K\to\infty\), while \(J\ge4d^2/(L\log^3(3d))\) dominates \(K\) and \(J/n\le2\mu/L+1/n\to0\).
At \(t=\mu\), (2) gives \(D_P(\mu)\ge(1-o(1))\mu\) since \(-\log(1-\mu)=O(\mu)\).
The upper comparison \(-\log(1-\mu^k)\le\mu^k/(1-\mu^2)\) gives a lower bound for the weighted \(b_k\) sum.
Subtracting the loss gives (16).

For \(2\le k\le K\), \(1024k^4\log(2k)\le L/64\le L/4\), so the lower tail is at most \(\sum_{k\ge2}\mu^{3k/4}=O(\mu^{3/2})\).
For \(J<k\le n\), components use disjoint nonempty letter sets, hence \(c_k(y)\le2n+1\).
Using (8) and \(\mu^{J+1}\le\mu e^{-2n\mu}\) bounds the upper tail by \(3\mu\exp(d\log(8n)-n\mu)/(1-\mu)=o(\mu)\).
Exactly \(K<k\le J\) remains eventually.
Nonnegativity and \(\tau>\mu\) eventually give the multiplier \((\tau/\mu)^{K+1}\).
For fixed \(\tau\in(0,1)\) and \(A\ge0\), the logarithm \((K-A)L+(K+1)\log\tau\) divided by \(KL\) tends to one.
This proves all of (6) without a limit interchange or a uniform assertion for varying \(\tau\).

### Strict records and the scope of the criteria

The ceiling supplied by the constant two bounds the degree-\(j\) coefficients by \(2\binom ji\), so the minima over all integer competitors exist.
Failure of the gap forces infinitely many strict drops tending to zero.
Below \(\log2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus at most \(M(P)<2\).
A proper factorization would give a lower-degree positive competitor by additivity.
After sign normalization the minimizer is an irreducible unit polynomial, and positivity excludes torsion and degree one.
Smy71 supplies reciprocity under the strict multiplicative threshold.
For a power lowering degree to the field \(E=\mathbb Q(\alpha^h)\), all extensions of each embedding of \(E\) give the same modulus of \(\alpha\).
For \(\gamma=\mathrm N_{\mathbb Q(\alpha)/E}\alpha\) this gives \(m(P)=[E:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit \(\gamma\) contradicts strict minimality even at equality of measures.
The counting argument itself requires neither reciprocity nor preservation of all power degrees.

At fixed \(t\), the error in (2) tends to zero, contradicting a positive margin on any infinite subsequence of shrinking records.
The second proposed estimate contradicts the divergence in (6) on any such subsequence at its fixed \(\tau\).
A uniform \(b_k\le nB^k\) gives the displayed geometric majorant of order \(t^2\), strictly below \(\log(1+2t)\) for one sufficiently small fixed \(t\).
Negating the first uniform estimate requires a record with \(D_P(t)>\log(1+2t)-\delta\) for each \(0<t<1\) and \(\delta>0\).
Negating the second requires a record with \(R_P(\tau)>C_0\mu^{-A}\) for each \(0<\tau<1\), \(A\ge0\) and \(C_0>0\).
The record can depend on all the chosen constants.
A single violation does not suffice, and neither negation imposes a shrinking-measure quantifier.
No refutation of G0001 follows.

### Source completeness and prior evidence

I found adequate identification and hypothesis matches for the uses reviewed here.
I checked the pointed grading, lower ideal, component graph and spanning trees in CKT07, arXiv:math/0607249v1, pp. 1–4.
The source graph completes each shared-letter component to a clique because membership of a difference in the lower ideal is equivalent to equality of its component classes.
In Mus22, Fall 2022, pp. 132–133, the length over the degree-zero field is dimension, and the shift and additivity agree with (7).
Corollary 13.29 assumes a non-zero-divisor.
The candidate supplies the annihilator and truncation arguments directly.

I checked the Torino AV09 definition of nondegeneracy and Theorem 6.2, the normalization and Corollary 2 in Vou96 arXiv:1211.3110v1, and the strict theorem on printed p. 169 of Smy71 against the cited source evidence.
I accept these external statements at the applications above without a new proof audit of those papers.
The Smy71 coefficient-lemma endpoint noted in the existing inspection does not affect the theorem.
The Mahler convention agrees with Smy08 throughout.

The pre-assessment prefixes of C933 v35, C917 v192, C917 v194 and C910 v16 match the digests recorded in R1890, R1893, R1898 and R1668 respectively.
R1890 covers the record argument independently.
I checked the norm product directly and treated R515 as self-review.
No radical-sum or code estimate enters the reduction.
The two earlier C345 reviews concern the box method and the tuple bound at their respective original inputs.
The signed multisets and single-base tuple rank were checked here.
The two-copy hypothesis and its failure supply motivation only.
I did not recheck the separate computational certificate for that failure or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v201 statement](../../claims/Yin_C_G0917_v201.md#statement) | Whole statement, monic irreducible unit domain, total measure, unbounded lengths in (3)–(4), shrinking sequences and both sufficient criteria. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0917_v201.md#fibers) | Signed multisets, zero letter, components, minimal generators and (1)–(2) for every fixed argument in the stated interval. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_G0917_v201.md#quotients) | Full observation, ordered separated pairs over nonzero sums and all support ranges of (3)–(4). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0917_v201.md#window) | Additional edges, zero star, empty sums, both cutoffs, all three estimates of (6) and divergence for every fixed power. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0917_v201.md#criterion) | Strict record class, both uniform hypotheses and the infinite-subsequence variants with fixed constants. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_G0917_v201.md#proof) | All steps from multidegrees through the unrestricted implications, including every intervening inequality and limit. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_G0917_v201.md#generators) | Pointed grading, lower ideal, component quotient, spanning trees and minimality for each multidegree. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0917_v201.md#hilbert) | Annihilator, boundary terms and sign in (7), finite products through degree n and initial monomial count. |
| [Finding](#finding) | [Embedding count](../../claims/Yin_C_G0917_v201.md#norm) | Integral norm, signed multiplicities, conjugate pairs, length zero, (8) and the upper and logarithmic comparisons. |
| [Finding](#finding) | [Zero and subsums](../../claims/Yin_C_G0917_v201.md#zero) | Padding, exceptional length two, zero-fiber excess, no cancellation, (9), proper signed subrelations and endpoint recovery. |
| [Finding](#finding) | [Short lengths](../../claims/Yin_C_G0917_v201.md#short) | Both lengths, ordered exponents, pivot, rank, nondegeneracy, constants and coverage of all support sizes and component excess in (10). |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0917_v201.md#support) | Degree range, triangular inversion with vanishing output positions allowed, and all factors in (11). |
| [Finding](#finding) | [Direct overlaps](../../claims/Yin_C_G0917_v201.md#direct) | Disjoint products, connectivity and the walk count for all positive support sizes. |
| [Finding](#finding) | [Cross multiplication](../../claims/Yin_C_G0917_v201.md#cross) | Common reference, both vertex types, within-type overlaps, componentwise cancellation in (12) and connectivity. |
| [Finding](#finding) | [Pruned walk](../../claims/Yin_C_G0917_v201.md#walk) | Singleton case, visits, signed arrays, decoding in (13)–(14), logarithmic constant 16 and both ranges of (4). |
| [Finding](#finding) | [Weighted loss](../../claims/Yin_C_G0917_v201.md#weighted) | Component decreases, the two ranges of (15), absolute constants and geometric summation from degree two. |
| [Finding](#finding) | [Two tails](../../claims/Yin_C_G0917_v201.md#tails) | Height bound, scales, (16), both discarded ranges, surviving endpoints, change of argument and fixed-power divergence. |
| [Finding](#finding) | [Unrestricted domain](../../claims/Yin_C_G0917_v201.md#domain) | Record descent, both sufficient implications, exponential majorant, subsequence quantifiers and exact negation of the second uniform estimate. |
| [Finding](#finding) | [Source roles](../../claims/Yin_C_G0917_v201.md#provenance) | Attribution, local adaptations, actual external inputs and separation of the two-copy motivation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and coefficients and the two completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and total measure, for scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full-coefficient requirement and limits of the earlier moment test, for context only. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, constants and the relation between height and total logarithmic measure. |
| [Finding](#finding) | [Reciprocal convention](../../claims/Yin_C_G0910_v16.md#statement) | Positive reciprocal symmetry in degree twice the number of free coordinates. |
| [Finding](#finding) | [Quotient convention](../../claims/Yin_C_G0917_v192.md#statement) | Unit, nontorsion and additive quotient conventions only. |
| [Finding](#finding) | [Original boxes](../../claims/Yin_C_G0345_v560.md#statement) | Nonzero algebraic integer and original fixed-weight input of the box method. |
| [Finding](#finding) | [Reciprocal space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the free coefficient space only. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0917_v192.md#arithmetic) | Integral quotient, last column, full rank and exact divisibility. |
| [Finding](#finding) | [Earlier hypothesis](../../claims/Yin_C_G0917_v192.md#operator) | Constant-eight moment premise for comparison only. |
| [Finding](#finding) | [Earlier failure](../../claims/Yin_C_G0917_v194.md#statement) | Scope of the full-domain violation for motivation only. |
| [Finding](#finding) | [Box method](../../claims/Yin_C_G0345_v560.md#count) | Order-zero embedding separation and radius factors, with signed repetitions checked anew. |
| [Finding](#finding) | [Tuple comparison](../../claims/Yin_C_G0345_v589.md#blocks) | Group rank and normalization method only, excluding the independent-embedding deductions. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decreases, irreducible unit minima, reciprocity, all powers and shrinking records. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for a degree-lowering power of a unit. |
| [Finding](#finding) | [Norm proof](../../claims/Yin_C_G0231_v1.md#argument) | Retained argument (17)–(19) only. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, extension multiplicities, degree loss and positive measure even with no strict measure decrease. |
| [Finding](#finding) | [CKT07](../../literature/pdf/CKT07--arxiv-v1.pdf#page=2) | Pointed configuration on p. 1 and §2, pp. 2–4, Definition 2.1, Proposition 2.2 and Theorems 2.6–2.7 for the homogeneous case. |
| [Finding](#finding) | [Mus22](../../literature/pdf/Mus22.pdf#page=138) | Printed pp. 132–133, PDF pp. 138–139, Definition 13.25, Example 13.27, Proposition 13.28 and the hypothesis of Corollary 13.29. |
| [Finding](#finding) | [AV09 edition](../literature/AV09/readme.md#torino) | Torino author-final version and pagination. |
| [Finding](#finding) | [AV09 definition](../../literature/pdf/AV09--Torino.pdf#page=6) | Internal p. 5, footnote 1 to (1.7), nonvanishing of left subsums. |
| [Finding](#finding) | [AV09 theorem](../../literature/pdf/AV09--Torino.pdf#page=27) | Internal p. 26, Theorem 6.2 and (6.24), algebraic closure, nonzero coefficients, tuple rank and precise exponent. |
| [Finding](#finding) | [AV09 formula](../literature/AV09/Yin_U001.md#av09-located-count) | Equation (1) and the repeated-exponent normalization in (2), compared with the Torino statement. |
| [Finding](#finding) | [AV09 inspection](../literature/AV09/Yin_U001.md#torino-recurrence) | Theorem 6.2 at statement depth only, excluding recurrence estimates. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript arXiv:1211.3110v1 and locators. |
| [Finding](#finding) | [Vou96 corollary](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Pages 1, 3 and 4, absolute height, degree and nontorsion assumptions and Corollary 2 for the total measure. |
| [Finding](#finding) | [Vou96 inspection](../literature/Vou96/Yin_U001.md#height) | Strict lower bound with numerator two and cubed logarithm of three times the degree. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses, multiplicative threshold and positive reciprocity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Extent and limits of the retained source check. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the irreducible monic record and product convention. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Coefficient-lemma endpoint and applicability to unit minima. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) and the norm and reciprocity arguments only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained norm argument in C231 v1, (17)–(19). |
| [Finding](#finding) | [R562 v697](Yin_R_G0562_v697.md#finding) | Independent coverage of the original C345 v560 embedding boxes. |
| [Finding](#finding) | [R562 v726](Yin_R_G0562_v726.md#finding) | Independent coverage of C345 v589 at the tuple-counting step and its stated external depth. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of C910 v16 observation conventions. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent coverage of C917 v192 quotient and full coefficient rank, with the moment estimate conditional. |
| [Finding](#finding) | [R1898](Yin_R_G1898_v1.md#finding) | Independent finding on C917 v194 consulted only to delimit the motivation. |
