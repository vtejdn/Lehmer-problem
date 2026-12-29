---
author: Yin
---

# Independent review of binary shifts of several sparse returns

<a id="finding"></a>
## The four entropy bounds, hidden colors and independent samples

At 2026-12-29T21:28 UTC I found the full statement and argument of [C987 v4](../../claims/Yin_C_G0987_v4.md#statement) valid at their stated scope.
I checked the 306 lines before any assessment, with SHA-256 `173140282080B808BE867E6E809C938FB73BAE13D1F4D6DACA57AD26929C32B2` on the 18,847 bytes supplied.
Replacing only the final CRLF by LF gives the same mathematics in 18,846 bytes with SHA-256 `960653C5739B6DF5ACEE11A4E1D523E4E958F862C626D1D5A94BDD18CF73E351`.
I worked as an isolated Codex reviewer for Sheng Yin outside development and repair of the proof.
I formed and reported my initial findings from the fixed text before checking the cited inputs, their assessments and earlier findings.
I received no development discussion or author defense.
This review concerns an intermediate result and makes no Task completion judgment.

### The random basis and the four tests

Clearing denominators acts by an invertible diagonal map over \(F\).
In the character expansion each signed occurrence contributes its original power in one word block and the same signed power times \(c_i u\) in the \(b\) extra blocks.
The factorials apply separately to the ordered words, including repeated positions and empty words.
Independent sampling of \(u\) at each occurrence gives the mean of \(G(T_{i,u})\) inside the exponent.
Since \(\sum_i\pi_i=b\), the absolute majorant is \(\exp((s+b)a)\).

Conditionally on the basis, one sample always has the prescribed marginal and a second has it at every selected index.
The antipodal coupling separates even masses equal to \(1/2\) by using half-open arcs.
Thus the expected number of samples for word \(i\) is \(1+\pi_i\), including zero columns with \(\pi_i=0\).
For each realization, subtracting at the doubled indices leaves the chosen basis columns multiplied by nonzero field elements.
The other \(s\) columns still project to the standard basis.
Restriction of scalars gives an invertible rational map with integral matrix on the power basis.
Its transpose lifts all torus translations, which gives product Haar probability without a determinant factor.
Convexity bounds the integral by \(Z(\mu)^{s+b}\), and division by the \(s\) original normalizations gives (4).
This adapts the method of C933 v89 without importing its digit law, uniform inclusion probabilities or small measure assumption.

Given \(W,B\), each fresh inverse array is uniform on the \(2^K\) masks and its sum law depends only on \(Y\).
For the inverse collision the two arrays share the forward bit and have independent inverse bits.
This gives \(\theta^D(\theta^{-E}-\theta^{-J})\) at an occurrence, whereas targeting zero needs only \(\theta^{D-E}\).
For the forward collision one subtracts two independent forward powers, and targeting zero needs one power.
In each case varying the indicated fair bit with the others fixed gives distinct values since \(\theta\ne1\).
All powers, including negative powers, lie in \(O\) by the unit hypothesis.
These four experiments give exactly the conditional means of \(e^{-T}\) in (5).

The true mask reaches zero in the inverse experiment and the all-zero mask does so in the forward experiment.
Both zero probabilities and both collision probabilities are at least \(2^{-K}\), and all four equal one for \(K=0\).
Thus \(L-T\) is integrable under \(P\).
The conditional bits cancel from the density ratio, so concavity of the logarithm on the support of \(P\) gives \(\mathbb E_P(L-T)\le\Delta\).
On \(T<L-z\) the integrand in (5) exceeds \(e^z\), giving the tail bound by density comparison, vacuous for infinite \(D_\infty\).
All true masks belong to the zero fiber even when additional masks leave the window.
The identity \(\log N_0=K\log2+\log q_Y(0)\) now gives (2).
For rank one and all columns nonzero, uniform selection of one column and additivity for independent words give (3).

### Embeddings, saturation and disclosure

The exponents in either sum lie between \(-H_*\) and \(n-1+H_*\).
Multiplication by \(\alpha^{H_*}\) and the row scalars preserves cardinalities and places all entries in \(O\).
The stated radii follow by the triangle inequality.
A common cell bounds the difference by \(1/2\) at real embeddings and by \(\sqrt{2}/2\) at complex ones, impossible for a nonzero algebraic integer by its norm.
At radius \(R\ge1\) at most \(4R+2\le8R\) intervals suffice per real component.
Counting two real components per conjugate pair recovers the total measure and \(A_*\).
Both conditioning variables determine \(K\), so concavity gives (6) after averaging.

Under (7), the lower and upper bounds agree to \(o(ba)\) for both collision means and both conditional Shannon entropies.
The two masks each have entropy \(M_\Sigma\log2\) under their respective conditioning before observing the sum.
Subtracting the conditional sum entropy gives the two expressions for the remaining mask entropies in (8).
A uniform fresh mask remains uniform on the fiber of its sampled sum.
For the prescribed target zero the conclusion on the mean log count is only an upper bound.

For the independent words, a uniform basis on any prescribed \(l\) remaining indices gives \(lM\log(1+b/l)\sim ba\) when \(b=o(l)\).
The relative entropy cost and all size costs can only decrease on restriction with the same row scalars.
Given the words, each disclosed forward mask contributes a known translation and leaves the other bits independent and fair.
Given the shifted words the same holds for disclosed fresh inverse masks.
The remaining sums depend only on the remaining conditioning data and masks, so each loss is \(o(ba)\).
The Vandermonde columns have the required independence since a polynomial of degree below \(b\) vanishing at \(b\) distinct indices is zero.
Summing row degrees gives the stated \(db(b-1)\log s/2\) bound.

### The joint weighted laws

In the two equal-intensity tests the joint ratio before weighting is \(e^{uK}Z(\mu)^2/Z(\mu e^u)^2\).
The common interleaving kernel cancels, even when the subsequent restriction depends on the interleaving.
On the event in v1 this ratio is at most \(\exp(2\delta a+2Ea)\).
The restricted second moment is continuous on the compact interval by the finite length cutoff.
The integral has width \(2\delta\le2\) eventually, and both weights are at most \(4a^2\).
The normalizations in v1 (4) grow at least as fast as \(m\) and \(a/(2r^2)\), respectively, leaving \(O(\log(2+a))\) in the logarithm for the integral and for every maximizer.
In the third law the symmetric event in v1 (5) keeps both signs of the difference.
Cauchy–Schwarz in the positive return series gives \(Z(\mu)^2\le Z(\mu e^\delta)Z(\mu e^{-\delta})\), hence the unscaled normalization is at least \((1-o(1))a\).
The weight is at most \(2a\exp(2\delta a)\) there.

Projection preserves a pointwise density bound by summation, and each strictly sorted pair has two possible orders of equal reference mass.
All ties have zero weight.
The rate in v1 (3) gives \(Ea+\log(2+a)=o(r^{24}a)\), while \(r^4a=o(r^3a)\).
The lower length cutoffs for the first two laws and \(M_L\sim a\) for the third therefore give (9), including \(\log Z(\mu)\).

With equal steps, interleaving permutes the masks bijectively and preserves the single equation with coefficients \((1,1)\).
Even without the colors every possible true mask satisfies that equation.
Taking the longer column with probability one in (2) bounds the mean log count by \(M_S\log2+o(M_L)\).
The bits are uniform conditional on the original mixed word because each possible interleaving gives the same uniform distribution.
The invertible change retaining these bits gives the entropy difference in (10), with finite entropies by the cutoffs.
Only the third set of cutoffs forces the displayed negligible short length.
For example, lengths \(2m,\lfloor m/2\rfloor\) obey the first two tests' length and difference restrictions eventually, since \(r^5a\to\infty\).

### Independent pairs and the record specialization

Each longer column is included with probability \(b/\ell\) and each shorter column with probability zero.
Independence between pairs gives the sum of their relative entropies without assuming independence inside a pair.
Since \(b\le\ell\), the displayed density condition bounds \(\Delta\) by \(o(M_L)\).
The expansion of \(\log(1+b/\ell)\) then gives all four lower bounds for \(b=o(\ell)\).
For the third law \(M_\Sigma\sim\ell a\), so the stated size assumptions imply (7).
For the step-one example repeating each column within a pair leaves the row maxima unchanged.
For any fixed \(\ell\), both \(\ell(D_\infty(P_{LS}\Vert R^{\otimes2})+\log Z(\mu))/M_L\) and \(d\ell\log(2\ell)/a\) tend to zero by (9) and the record length condition.
A diagonal choice therefore permits \(\ell\to\infty\) before choosing \(b=o(\ell)\).
The remaining logarithmic cost follows from \(a\le n\) eventually and \(d\log(2n)=o(a)\).

Matching steps and columns preserve the two sums and zero count under permutations within pairs.
The entropies in (8) still condition on the separate data.
Projection to just the longer words preserves the density bound and cannot enlarge the size costs.
For the identity matrix the two length terms in (2) cancel exactly and the remaining cost is at most \(\ell(D_\infty(P_{LS}\Vert R^{\otimes2})+\log Z(\mu))=o(M_L)\).
With one longer word, (1) and (9) give the lower bound \(M_L\log2-o(M_L)\) for the conditional entropy of its shifted sum, and the mask entropy gives the upper bound \(M_L\log2\).
The saturation conclusion uses independent samples and yields neither an estimate for successive moves on one word nor either arithmetic upper bound in v1.

### Evidence and limits

I matched the mathematical prefixes of C987 v1 and v3 and C933 v89 and v88 to the digests and applicable independent findings selected by their proved decisions.
I found no unresolved premise or source deficiency for these uses.
I used the accepted restricted moments and record specialization in v1 and checked the adaptations of the multiplication, basis and cell arguments directly.
For the record specialization the strict decrease supplies nontorsion units, the fixed-polynomial pressure supremum bounds every chosen length, and the volume estimate loses only \(O(d\log(2n))\) beyond \(n\mu\) in the logarithm.
The recorded Smyth and Voutier inspections cover the strict reciprocity threshold and the optional length example in v1.
I did not reopen the literature, repeat the underlying pressure proof or review the unrelated estimates in the cited claims.
I did not assess the development history or any strategy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C987 v4 finite bounds](../../claims/Yin_C_G0987_v4.md#statement) | All joint laws with finite means and relative entropy, fixed nonzero steps, rank and basis choices, all four means and tails in (1), the count in (2) and the specialization (3). |
| [Finding](#finding) | [Random basis](../../claims/Yin_C_G0987_v4.md#basis) | Integral matrices, series, arbitrary inclusion probabilities, coupled values, product Haar and (4). |
| [Finding](#finding) | [Four tests](../../claims/Yin_C_G0987_v4.md#targets) | Conditional inverse law, all multipliers, empty words, fixed zero, integrability, density transfer and (5). |
| [Finding](#finding) | [Size and disclosure](../../claims/Yin_C_G0987_v4.md#size) | Any admissible row scalars, both signs of steps, embedding counts, (6)–(8), Vandermonde example and each prescribed subset with \(b=o(l)\). |
| [Finding](#finding) | [Weighted pairs](../../claims/Yin_C_G0987_v4.md#weights) | Every prescribed family, admissible rate and maximizer, all three joint densities, sorting and both assertions of (10) with a common nonzero step. |
| [Finding](#finding) | [Independent samples](../../claims/Yin_C_G0987_v4.md#copies) | All ranks through \(\ell\), the slow growth condition, arbitrary shorter columns, record specialization, identical columns and steps within pairs, projection and separate zero equations. |
| [Finding](#finding) | [C987 v1 laws](../../claims/Yin_C_G0987_v1.md#statement) | Ordered signed returns, normalization, pressure, rate, both restrictions, (4) and (5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, total measure, allowable lengths and pressure approximation. |
| [Finding](#finding) | [Interleaving](../../claims/Yin_C_G0987_v1.md#weights) | Positions, common kernel, law (7) and the covariance normalization in (8). |
| [Finding](#finding) | [Tail bounds](../../claims/Yin_C_G0987_v1.md#counts) | Uniform count and repetition bounds used for the restricted moments. |
| [Finding](#finding) | [Endpoint estimates](../../claims/Yin_C_G0987_v1.md#ends) | Length restrictions and the two differences of means in (11). |
| [Finding](#finding) | [Equal intensities](../../claims/Yin_C_G0987_v1.md#equal) | The truncated integral and lower bound for the restricted supremum in (4). |
| [Finding](#finding) | [Unequal intensities](../../claims/Yin_C_G0987_v1.md#unequal) | Symmetric restriction, change of weights and direction of the partition ratio in (5). |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | The two distinct upper estimates left open. |
| [Finding](#finding) | [C987 v3 laws](../../claims/Yin_C_G0987_v3.md#statement) | Entropy conventions, the single-word conclusion and the three weighted pair experiments. |
| [Finding](#finding) | [Marginal density](../../claims/Yin_C_G0987_v3.md#weights) | Cutoffs, continuity, maximizers and all three normalization bounds before adapting to joint densities. |
| [Finding](#finding) | [One extra equation](../../claims/Yin_C_G0987_v3.md#basis) | Support in (6), multiplication matrices, orthogonality and the half-turn construction in (7). |
| [Finding](#finding) | [Single word](../../claims/Yin_C_G0987_v3.md#binary) | Conditional masks, window restriction and the invertible change in (8) for comparison. |
| [Finding](#finding) | [C933 v89 setting](../../claims/Yin_C_G0933_v89.md#statement) | Original digit law and uniform random basis condition for comparison only. |
| [Finding](#finding) | [Basis comparison](../../claims/Yin_C_G0933_v89.md#basis) | Convexity and Haar pushforward for nonsingular integer matrices only. |
| [Finding](#finding) | [C933 v88 setting](../../claims/Yin_C_G0933_v88.md#statement) | The integral order and normalization of the logarithmic measure. |
| [Finding](#finding) | [Embedding cells](../../claims/Yin_C_G0933_v88.md#cells) | Norm separation and the number of cells per real component with the radii of v4. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 tests, endpoint and count estimates, and record application. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Independent coverage of the v3 single equation, binary shifts and weights. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent coverage of the basis averaging and product Haar argument. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the v88 weighted support count. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, irreducibility, units and the reciprocity threshold in v1. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Fixed-polynomial length supremum and total logarithmic measure in the accepted v1 application. |
| [Finding](#finding) | [Volume conventions](../../claims/Yin_C_G0986_v1.md#count) | Reciprocal input, length, discriminant root and the matrix of powers in v1. |
| [Finding](#finding) | [Volume notation](../../claims/Yin_C_G0986_v2.md#statement) | Identification of the log covolume with half the log Gram determinant. |
| [Finding](#finding) | [Volume estimate](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound of (1) with discriminant root at least one. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict multiplicative threshold in the v1 record reduction. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version, Section 1, Corollary 2 on page 4, total measure in the optional length example of v1. |
