---
author: Yin
---

# Coordinate readings of two colored returns in C933 v94

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-20T17:56 UTC I found (2)–(8) and the stated consequences of [C933 v94](../../claims/Yin_C_G0933_v94.md#statement) supported at their respective scopes.
The mean and distance estimates require items 1–3, and the join estimate also requires the stated hypotheses on copies, pair laws, order and trace.
The estimates for the two products of signs hold without any flag hypothesis.
I found no mathematical gap or unresolved source dependency in these assertions.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with the assigned proof, Task requirements, applicable rules and necessary fixed inputs.
I verified the working file of 23,344 bytes, lines 1–371, with SHA-256 `CF76CEF048CB82A92A90A9066DE878B2CE94053ABF67C43E5F7DB8E088B0A747` before any appended decision.
I formed my initial findings from the candidate and the mathematical passages of v89 and v88 before reading earlier findings.
I then compared the relevant decisions, review relationships, bindings, underlying estimates and source passages.
I excluded proposer discussions, defenses and strategy materials.

### The shared bit and the mean

Surjectivity gives equal fibers of size \(D^{n-d}\) for \(q\), including size one at \(n=d\).
For fixed \(z,b\) the translated image is still uniform on the full product, so the \(d\) readings \(T_{r,i}\) and \(b\) occupy disjoint blocks in one bijective recoding for each \(r\).
The tuple equal to \(F[T_{r,i}]\) at the places of coordinate \(i\) and zero elsewhere has mean within \(\|F[T_{r,i}]\|/d\) of zero and within \((1-1/d)\|F[T_{r,i}]\|\) of \(F[T_{r,i}]\).
The bounds sum to the distance between those two points, so equality and the unique radial segment locate that mean exactly at \(F[T_{r,i}]/d\).
Disjoint additivity now gives \(L_r=d^{-1}\sum_i F[T_{r,i}]=d^{-1}F[T_r]\) in the same Euclidean coordinates, where iteration of the sum is justified.
The joint readings with \(b\) have identical fibers before and after the shift.
The common digit therefore enters the root once by diagonal preservation, and its orthogonality to the translated coordinates gives unit distance after division by \(\sqrt\gamma\).
This also works for \(d=1\).

For \(r\ne s\), the order of \(r-s\) is even, including when it is two.
Alternation on each cycle gives a balanced bit of \(T_s\) whose value on \(T_r\) differs by \(b\) modulo two.
The bit on either side is independent of the full opposite reading because each full reading is independent of the fair digit.
Each bit flag pairs to \(\gamma\) with its own vector flag by refinement and to zero with the other vector flag by independence.
The two bit flags are therefore at distance \(\sqrt{2\gamma}\) by recoding the independent bits together.
Thus (1) gives a lower distance of \(\sqrt{2\gamma}\) between the vector flags, while the common joint reading with the digit gives the upper distance \(2\sqrt\gamma\).
The factor \(1/(d\sqrt\gamma)\) gives (3), and (1) with a zero fourth flag gives the asserted pairing bound.

In the recoding \((U,K,b)\), \(T_r\) and \(U\) are supported on the same block \((U,b)\).
The product isometry removes exactly \(\|F[K]\|^2\) from the squared distance to \(F[X,z]\) when passing to \(F[U]\), leaving their pairings with \(F[T_r]\) equal.
Pairing with the full reading gives \(dh\) because \((T_r,K,b)\) is another bijective recoding.
Polarization gives half the squared distance as the increment, with \(h\) replacing \(dh\) for the corresponding single-coordinate calculation.
An unchanged coordinate contributes zero and a changed coordinate contributes at least \(\gamma\).
Homogeneity gives the factor \(1/d\) in (4), hence zero mean response at zero and the interval \([\gamma/d,2\gamma/d]\) elsewhere.
The comparison for two directions evaluates the response at their difference.

### The join estimate

Disjoint additivity and homogeneity move each fixed weighted sum across \(\Phi\) before taking joins.
A single recoding for a fixed place and direction across the copies puts the local weighted endpoint and root in common Gaussian coordinates.
The local endpoint score minus the root score is the negative weighted sum of the normalized digit scores, of variance \(\sum_j w_j^2=B_0\), including the point mass at zero for zero weights.
The same coordinate value \(r_{i(v)}\) determines the local endpoint across all copies, leaving at most \(D\) distinct choices even for the full set of directions.

For every real \(u\) the mean of the local joins with the translated roots dominates each weighted endpoint and the translated mean root.
Trace averaging also applies to the translated roots being subtracted.
Valuation expresses the increase on adjoining one endpoint as its trace minus the trace of its meet with the current join.
Since that join dominates the translated root, the increase is bounded above by the single-endpoint positive-part expectation.
The place weights \(\omega_v\) sum to one, so the factor remains \(D\) after averaging regardless of the copy weights \(w_j\).
Integration uses a nonnegative measurable function of a real score difference and \(u\), allowing either order for the probability law and Lebesgue measure.
The scalar integral gives \(e^t\) at difference \(t\), and the Gaussian expectation gives \(e^{B_0/2}\), proving (5) for every nonempty \(S\).
No joint law across distinct directions enters this argument.
For \(S=\Gamma^d\), \(\log |S|=dh\) gives the comparison \(2h/\log |S|=2/d\).

### The arithmetic law and its uniformity

Monic irreducibility gives the integral power basis of the order, so changing a lift changes the sum by an element of \(DO\) and the first \(d\) powers give surjectivity.
The box includes all product sums because the coefficients have modulus at most one.
A nonzero difference in \(DO\) has absolute norm at least \(D^d\), whereas multiplying the radii of the difference box over all embeddings gives at most \((2n)^d e^{n\mu}<D^d\).
This proves recovery of each product separately, including at a composite modulus, without assuming the difference itself has a unique lift from the original box.

Before conditioning, the five and seven distinct sign characters on the sixteen labels are orthogonal by summation in a differing sign.
Translations preserve column independence and act transitively, so a randomly translated basis has inclusion probabilities \(5/16\) and \(7/16\), respectively.
The difference digits are independent of these fresh labels.
The lower bound of v89 (3) uses entry bound one and the full interval, giving \(e^{-5B_n}\) for the five zeros.
The upper bound of v89 (2) applies to every prescribed pair of product values together with the zeros, giving \(e^{-7a(1-\epsilon_7)}\).
Injectivity transfers this bound to one residue pair, and counting the first vector and the Hamming ball around it gives exactly the upper bound in (6).

The zero total and the four zero signed sums force both color sums to vanish for each sign because the additive group of \(O\) has no two-torsion.
Given a word of positive conditional mass, the four sign constraints restrict separate independent draws to the same set of valid signs.
This includes the empty support and allows repetitions.
The two products consequently give independent, identically distributed vectors conditional on that word and the returns.
The sum of squared probabilities of their first \(d-k\) coordinates is at least \(D^{-(d-k)}\), with no uniformity assumption on their law.
The test requires full equality at \(k=0\) and is certain at \(k=d\).
Averaging over the word under the return condition preserves this lower bound.

The degree and positivity hypotheses exclude zero and roots of unity.
Voutier's bound on the total logarithm gives \(d\log(8d^2)/a=O((\log d)^4/d)\) at \(n=d^2\), so \(a\to\infty\).
Strict upward rounding to a power of two gives \(0<h-a/d-\log(2n)\le\log 2\).
In the upper logarithm the terms \((d+k)a/d+5a-7a\) sum to \(-(1-k/d)a\).
The ball bound \(2^dD^k\) and \(k\le d\) leave a uniform error \(O(d\log(8n)+a\epsilon_7)=o(a)\), and the lower logarithm has the same main term.
Thus (7) holds also at the endpoints.
Taking a fixed fractional threshold below one gives conditional convergence and the claimed local response at \(r-s\) on fresh bits.
For (8), rounding \(\theta d\) down costs at most \(a/d=o(a)\) in the exponent, and dividing by the stipulated conditional probability costs at most \((\kappa+o(1))a\).
No independence of the further event is needed.

### Review evidence and limits

I matched the first 19,691 bytes of v89 and 20,933 bytes of v88 to the digests in R2038 and R2035 for the uses below.
In v89 the nonnegative cosine-square factors bound every target after removing its phase.
Convexity puts the random basis average outside the exponential, and nonsingular integral matrices preserve torus Haar probability even when their determinants are nonunits.
The resulting integral is \(J_{1/s}^s\) for the row count \(s\).
Replication at fixed polynomial and row count precedes variation of the degree, so v68 (11) gives the stated absolute constants with \(s=7\).
For the lower bound, a fixed label assignment uses the same labels on two independent binary words.
The real and complex components of their possible observations use at most \(8R\) half-unit intervals per component at radius \(R\ge1\).
Distinct integral values in one cell would have a nonzero norm of modulus below one, giving the required support bound with complex embeddings counted twice.

I checked the Gaussian estimate at \(1/7\) and the Gram and omission formulas it uses.
Shifting the monic multiplier shows that the Gram determinant ratios are nonincreasing.
Reflection bounds them below by \(e^{2\mu}\), and the Taylor determinant bound forces convergence to this value.
The leverage thus tends to \(1-e^{-2\mu}<1/2\), with every omitted index advancing the same matrix at unit mass.
Keeping the central term on the tails supplies the prefactor in v68 (8), and the summable tails in (9)–(10) give the exponentially small relative error after the fixed initial cutoff.
I reproduced the reviewed digests of v68 and v66 in memory using the earlier text before the two attribution lines in v68 and the integration citation in v66.
Those citation changes do not alter the invoked estimates.

I verified the primary statements and applications of Voutier's Corollary 2 and Tonelli's theorem at the recorded editions and accept them as established inputs without reauditing their proofs.
I checked the cited Ope26z passages against the finite hypotheses and the adapted trace calculation.
Theorem 21.3 assumes a full model with a grid budget and two active primes and permits a different output model.
The equal coordinate masses and joint surjectivity here are explicit hypotheses of the comparison.
The finite calculation does not establish the full register conditions of Definition 4.1.
I did not verify the arithmetic-square construction, the proof of Theorem 21.3, the underlying packing theorem or any Lean code.
No realization on a Lehmer order is required for the conditional implications.

The result gives neither the probability premise for the proposed relative-norm event at \(\kappa=1/2\) nor a bound on its residual quotient.
It leaves both alternatives for unrestricted positive total logarithmic Mahler measure open.
This finding covers the fixed intermediate argument only and makes no adoption or completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v94 origin](../../claims/Yin_C_G0933_v94.md#origin) | Opening comparison, the two word products and the finite translation question, excluding strategy history. |
| [Finding](#finding) | [v94 statement](../../claims/Yin_C_G0933_v94.md#statement) | Complete statement, natural logarithms, dyadic group, surjection, independent inputs and the tag for a lifted direction. |
| [Finding](#finding) | [v94 axioms](../../claims/Yin_C_G0933_v94.md#axioms) | Items 1–3, (1), common space, recodings, allowed block sums, coordinate weights and contraction. |
| [Finding](#finding) | [v94 averaging](../../claims/Yin_C_G0933_v94.md#averaging) | Definitions of both normalizations and the increment, (2)–(4), all directions, zero case and pairing comparison. |
| [Finding](#finding) | [v94 join](../../claims/Yin_C_G0933_v94.md#join) | Items 4–5 on the specified copies, all nonnegative weights, nonempty subsets, (5) and full-set scale. |
| [Finding](#finding) | [v94 words](../../claims/Yin_C_G0933_v94.md#words) | All arithmetic hypotheses, reductions, return law, (6)–(8), uniform and conditional consequences and the fresh flag inputs. |
| [Finding](#finding) | [v94 proof](../../claims/Yin_C_G0933_v94.md#proof) | Complete derivation and the separation between flag hypotheses and the arithmetic probability estimates. |
| [Finding](#finding) | [v94 recoding](../../claims/Yin_C_G0933_v94.md#recoding) | Joint uniformity, forced fraction on a geodesic, addition within one recoding and common root. |
| [Finding](#finding) | [v94 distance](../../claims/Yin_C_G0933_v94.md#distance) | Even cycles, both crossed pairings, four-point constants, unused bits and the two increment formulas. |
| [Finding](#finding) | [v94 moment](../../claims/Yin_C_G0933_v94.md#moment) | Weighted sums, Gaussian variance, order, translation, trace increments, local count and nonnegative integration. |
| [Finding](#finding) | [v94 separation](../../claims/Yin_C_G0933_v94.md#separation) | Norm injectivity, two character lists, conditional collision, ball count, logarithmic errors and extra conditioning. |
| [Finding](#finding) | [v94 sources](../../claims/Yin_C_G0933_v94.md#sources) | Source attributions, finite hypotheses, comparison with packing, arithmetic inputs and unresolved applications. |
| [Finding](#finding) | [v89 statement](../../claims/Yin_C_G0933_v89.md#statement) | Theorem 1 (1)–(3) for ranks five and seven, every target, unit entry bound and absolute constants. |
| [Finding](#finding) | [v89 products](../../claims/Yin_C_G0933_v89.md#products) | Valid signs and (5) on one return for four signs, excluding the large family conclusions. |
| [Finding](#finding) | [v89 basis](../../claims/Yin_C_G0933_v89.md#basis) | Fourier majorant, convexity, product Haar, fixed-input replication and lower collision count. |
| [Finding](#finding) | [v89 moments](../../claims/Yin_C_G0933_v89.md#moments) | Orthogonality and transitive action on sign labels for the two specified lists. |
| [Finding](#finding) | [v89 conditional law](../../claims/Yin_C_G0933_v89.md#test) | Weighting by four successes, independence given the word, replacement and the augmented atom bound. |
| [Finding](#finding) | [v89 decision](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Selection of Theorem 1, the sign experiment, their proof and R2038. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent coverage of the matching v89 body for the atom, zero, sign and conditional law estimates. |
| [Finding](#finding) | [v88 separation](../../claims/Yin_C_G0933_v88.md#interpolation) | Embedding box and norm argument only, independently checked here for dyadic reduction without field interpolation. |
| [Finding](#finding) | [v88 cells](../../claims/Yin_C_G0933_v88.md#cells) | Half-unit grid and fixed-label collision lower bound used in v89. |
| [Finding](#finding) | [v88 decision](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Selection of the norm and counting passages and R2035. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the matching v88 norm and cell estimates at their original scope. |
| [Finding](#finding) | [v68 statement](../../claims/Yin_C_G0933_v68.md#statement) | Monic range, power basis and total logarithm for the integral estimate. |
| [Finding](#finding) | [v68 Gaussian estimate](../../claims/Yin_C_G0933_v68.md#proof) | Central majorant and residual with its small coefficient in (8). |
| [Finding](#finding) | [v68 integral](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed polynomial, parameter \(1/7\), arbitrary growing masks and absolute constants in (9)–(11). |
| [Finding](#finding) | [v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selection of the integral proof and R2010, excluding the later entropy application. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent coverage of the Gaussian argument and limiting estimate before the unrelated attribution additions. |
| [Finding](#finding) | [v66 statement](../../claims/Yin_C_G0933_v66.md#statement) | Measure range and monic remainder convention in the Gaussian inputs. |
| [Finding](#finding) | [v66 density](../../claims/Yin_C_G0933_v66.md#proof) | Normalization, leverage, determinant ratio, shifted density and central term. |
| [Finding](#finding) | [v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Exact mixture (11), measurability and preservation of mass. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Two kernel bases, monotonicity and the lower bound by reflection. |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Determinant upper bound and convergence of leverage at fixed polynomial. |
| [Finding](#finding) | [v66 copies](../../claims/Yin_C_G0933_v66.md#masks) | Disjoint translates and forward multiplication in the replication step. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of these inputs and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage of the Gaussian, Gram, omission and replication steps before the integration citation. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Earlier wording of v66 line 171 for the digest comparison only. |
| [Finding](#finding) | [C287 basis](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Fourier orthogonality and pushforward by a nonsingular integer matrix only. |
| [Finding](#finding) | [C287 decision](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Selection of the Haar argument and both relationships. |
| [Finding](#finding) | [R0545](Yin_R_G0545_v1.md#f-g288) | Independent finding on the torus map including nonunit determinant. |
| [Finding](#finding) | [R0537](Yin_R_G0537_v1.md#current-posterior-gram-finding) | Self-review on the same Haar calculation. |
| [Finding](#finding) | [Vou96 source](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of degree at least two, with the factor of degree retained. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1 and its publication identity. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Minimal polynomial, measure and absolute logarithmic height on page 1. |
| [Finding](#finding) | [Vou96 Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict total logarithmic lower bound on page 4 at statement scope. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative hinge integral and the earlier mixtures. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary edition and offset of sixteen pages. |
| [Finding](#finding) | [Tao11 statement](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pages 200–201, both orders for nonnegative product-measurable functions on sigma-finite spaces. |
| [Finding](#finding) | [Ope26z edition](../literature/Ope26z/readme.md#edition) | Retained 19 December 2026 preprint, page correspondence and scope of the comparison. |
| [Finding](#finding) | [Ope26z readings](../literature/Ope26z/Yin_U001.md#gaussian-reading-flags) | Probability units, balanced partitions and Gaussian pair calculations in a common recoding. |
| [Finding](#finding) | [Ope26z packing](../literature/Ope26z/Yin_U001.md#sharp-flag-packing) | The comparison scale and additional array conditions only. |
| [Finding](#finding) | [Ope26z averaging](../literature/Ope26z/Yin_U001.md#flag-averaging) | Placewise contraction and addition on disjoint blocks compared with the primary statement. |
| [Finding](#finding) | [Ope26z limits](../literature/Ope26z/Yin_U001.md#audit-scope) | Boundaries of the prior inspection, including the packing, model, tensorization and formalization limits. |
| [Finding](#finding) | [Ope26z rank](../../literature/pdf/Ope26z.pdf#page=43) | Definitions 3.1 and 3.3 on rank units and two-score laws. |
| [Finding](#finding) | [Ope26z geometry](../../literature/pdf/Ope26z.pdf#page=44) | Flag operations and Proposition 3.7 on segments, valuation and pair calculus, without auditing the cited foundations. |
| [Finding](#finding) | [Ope26z four-point bound](../../literature/pdf/Ope26z.pdf#page=46) | Lemma 3.12 and its subdivision argument for the product constant in (1). |
| [Finding](#finding) | [Ope26z recoding](../../literature/pdf/Ope26z.pdf#page=49) | Definitions 3.19–3.21 and Lemma 3.22 on pages 49–50, including the common Gaussian coordinates. |
| [Finding](#finding) | [Ope26z arrays](../../literature/pdf/Ope26z.pdf#page=51) | Definition 4.1 and Theorem 4.2 on pages 51–53, including cross-register classicality and independence. |
| [Finding](#finding) | [Ope26z states](../../literature/pdf/Ope26z.pdf#page=98) | Definition 5.64 and closure of height-zero states under the flag operations. |
| [Finding](#finding) | [Ope26z means](../../literature/pdf/Ope26z.pdf#page=516) | Pages 516–517, hypotheses and conclusions (i)–(ii) of Theorem 21.3, including diagonal preservation and the product isometry. |
| [Finding](#finding) | [Ope26z tags](../../literature/pdf/Ope26z.pdf#page=527) | Definition 22.1, Theorem 22.2 and the separate independence step in Lemma 22.3 on pages 527–530. |
| [Finding](#finding) | [Ope26z translation](../../literature/pdf/Ope26z.pdf#page=530) | Section 22.2, root normalization and the box boundary errors absent from the finite cyclic recoding. |
| [Finding](#finding) | [Ope26z join](../../literature/pdf/Ope26z.pdf#page=531) | Local Gaussian difference, trace comparison, counting by local values and integration adapted in (5). |
| [Finding](#finding) | [Ope26z increment](../../literature/pdf/Ope26z.pdf#page=532) | Definition 23.1 and the order of subtraction in the pairing increment. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Vou96 and Ope26z entries only. |
| [Finding](#finding) | [L466 products](../../ledger/Yin_L_G0466_v1.md#residual) | The two products and the proposed relative-norm event, excluding the proposed probability and residual estimates as inputs. |
| [Finding](#finding) | [L467 normalization](../../ledger/Yin_L_G0467_v1.md#flag-packing-and-scaling) | Motivation from probability units and the packing scale only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Objective, total logarithm and distinct key-step and completion review requirements. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Applicable individual objective and scope of the colored return question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure, two alternatives and limits on completion. |
