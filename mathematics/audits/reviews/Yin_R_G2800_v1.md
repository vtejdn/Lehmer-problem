---
author: Yin
---

# Equal positive sums with sparse exclusions across two sides

<a id="finding"></a>
## Independent review of the positive and signed counts

At 2026-12-30T00:47 UTC I found the full statement and argument of [C990 v4](../../claims/Yin_C_G0990_v4.md#statement) valid at SHA-256 `AF42E39657F560C44B9594A9D83223662727DC2FD63FE36091C6C2292517670A`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the argument.
I first inspected the fixed candidate and reported my initial findings before reading the cited mathematical inputs, assessments, prior reviews, source evidence or origin links.
I received no proposer discussion or defense.
The origin correctly distinguishes the signed question from the comparison with positive sums.
I checked the linked setting without investigating the personal history of the suggestion.
All conclusions concern the specified sequences of shrinking strict records.
This review neither establishes their existence nor assesses completion of Lehmer's problem.

### Upper estimates and the deletion bound

Strict decrease excludes zero roots and any lower-degree factor of positive measure.
Eventually \(e^\mu<2\) forces both extreme coefficients to have modulus one, and \(e^\mu\) also falls below Smyth's strict multiplicative threshold.
Thus the monic irreducible reciprocal input and the ascending integer basis have the required meanings.
For each fixed polynomial, concatenation of two zero residues makes the logarithm of the unnormalized cosine integral superadditive.
The exponential factor converting the return probability into that integral is multiplicative in length.
The accepted pressure theorem therefore bounds its logarithm by \(N p_P(\mu)=o(N\mu)\) at both \(N=n\) and \(N=m\), with no lower cutoff on \(N\) from a varying polynomial.

Each term contributing to the constant coefficient after rotation has the unrotated weight times a phase of modulus one.
Absolute convergence permits comparison term by term, and the \(\lceil a\rceil\) equally spaced phases lose \(O(1/a)\) in the exponent and \(O(\log a)\) in the logarithm of the sum.
Maximizing \(b\log y-ay\) gives \(-aF(b/a)\) also at \(b=a\).
The offset characters have modulus one, and omitting any coordinate from the zero-sum torus leaves product Haar probability.
Each factor occurs in \(r-1\) omission products, giving the stated moment exponents.
Continuity of \(F\) gives the same error bound for all lengths in any prescribed \(o(a)\) window around \(L\).

For a set of \(j\) targets, orthogonality and the supremum bound give the character sum norm at most \(j^{1/t}\) in \(L^{t/(t-1)}\) for \(1<t\le2\).
Consequently the \(j\)-th largest mass is bounded by \(j^{1/t-1}\exp(-aF(\lambda t)/t+o(a))\), uniformly in \(j\).
The complex phase of the positive sum disappears under Hölder's inequality.
Summing the \(r\)-th powers for fixed \(1<t<t_0=r/(r-1)\) gives the exponent in v1 with \(h=\theta-\eta\).
At \(t_0\) it equals \(-C\) and its left derivative is \(r\eta/t_0^2>0\), including \(r=2\) and \(s=1\).
This gives a fixed positive saving depending only on \(r,\lambda,\eta\).
For a prefix sum, the embedding radius is \(L\max(1,|\sigma\alpha|)^m\).
Cells of width \(1/2\) in each real component force a same-cell difference to have modulus below one at every embedding, hence zero by its integral norm.
Counting a complex place twice gives the upper bound \((8L)^d e^{m\mu}\), with \(d\log(8L)=o(a)\).
A fixed deficit from \(\theta\) in the logarithmic size divided by \(a\) along a subsequence would contradict (1) by (2).

Write \(q=\log(1/w)\).
The diagonal gives \(q\le\log(1/\mu)=o(a)\), and \(q\to\infty\).
A maximal matching covers all conflicts by its endpoints, so the exceptional event forces \(b=\lceil\varepsilon a/(2q)\rceil=o(a)\) disjoint edges.
Conditioning on their labels changes only the offsets and removes at most \(2b\) terms per group.
The matching count and independence on disjoint slots give a further factor at most \((O_{r,\lambda,\varepsilon}(wq))^b\), whose logarithm is at most \(-\varepsilon a/2+o(a)\).
For the diagonal, each class of equal labels requires deletion of all but one member.
Applying the bound also to \(H\) and taking successively smaller fixed \(\varepsilon\) proves both little-oh restrictions simultaneously on configurations still attaining (1).
The equality is imposed before deletion.

### Graph expansion and the signed extension

The component of the chosen slot factors from its complement by independence after expanding the product.
On each realized graph, toggling the first eligible edge is an involution because the path of earlier edges persists and eligibility of earlier edges is unchanged.
Connectivity is preserved, and a cycle in an unpaired graph would make its last edge eligible.
The remaining terms are therefore indexed by a subset of the spanning trees.
For \(j\) other vertices, choosing the vertices and their parents and exposing each child after its parent gives a total absolute bound \((2eK\Delta/n)^j\).
This includes relations with diagonal pairs since the vertices are distinct slots.

Dividing by the truncated means costs at most \(\delta^{-j-1}\) for such a component.
For the positive lower bound, removing \(j\) slots from the singleton complement costs at most \((2/\delta)^j\) by induction on smaller sets, and dividing by the singleton mean costs at most \(1/\delta\).
The displayed \(\rho\) dominates both series and tends to zero.
Starting with the empty set, the lower induction keeps every denominator positive and proves the ratio bound for every choice of slot.
Multiplication gives the two logarithmic errors \(O_\delta(K^2\Delta/n)\).
For the diagonal relation the normalization here equals the injection sum of v1 divided by \(n^K\).

Trimming removes at most \(n\sqrt v\) further labels and leaves \(K\Delta/n=O(\sqrt v)\) for \(K=O(a)\).
The loss in each prefix mean is \(o(1)\), uniformly in the torus variables.
On the free ellipsoids the omitted variable uses the shortest prefix, so its vector of forms has norm at most \((r-1)/4\).
The positive limiting means and the volume cost in v1 are preserved, with \(\sum_{i\ne i_0}\theta_i=\sum_i p_i\theta_i\) because all positive omission weights occur at the minimum fraction.
Evenness of each signed length preserves the product when negative means are reversed.
A single small mean costs at most \(\delta^{\min_i L_i}\exp(o(a))\), negligible for the fixed threshold of v1.
Taking the full-interval avoidance indicator in (5) gives a lower bound \(\exp(-o(a))\) for the conditioning probability, even with the extra trimming.
This verifies the signed rates for arbitrary fixed positive limiting ratios and the target conclusions at equal lengths.

### From a pair to two sides

Since \(m/n\to\theta>0\) and \(d\log(2n)=o(a)\), eventually \(m\ge d\) and \(d\log(2m)=o(m\mu)\).
For the prefix matrix \(V\), evaluation at the distinct roots and the Gram determinant bound give
\[
 |\operatorname{disc}P|\det(VV^{\mathsf T})\le m^d e^{2(m-1)\mu}.
\]
The discriminant is a nonzero integer and the first \(d\) columns are the identity.
Thus the radius \(1/4\) ellipsoid projects injectively and the inscribed cube in the transformed ball gives measure at least \(\exp(-m\mu-O(d\log(2n)))\).
The extra interval for \(y\) costs \(O(\log m)=o(a)\) in negative log measure.
Its shift adds at most \(1/4\) to the norm of the forms, so the cosine loss summed over the prefix is bounded before trimming.

The trimmed common mean is \(m/n+o(1)\) uniformly there.
Wherever the mean has modulus at least \(\delta\), reversing all \(2L\) functions if necessary preserves \(R(A)\) and makes (5) applicable with positive means.
The strict margin \(2\lambda\log(\theta/\delta)>\theta\) makes the complementary contribution negligible.
Orthogonality in the extra coordinate forces \(L\) signs of each kind even for odd \(L\).
The probability of balanced signs is at most one, and conditioning on the prefix costs exactly \((m/n)^{2L}\).
Relaxing the trimming to the original forbidden set then gives (6) in the stated direction.
The reverse estimate (7) uses the modulus moment on the prefix at \(2L/(m\mu)\to 2\lambda/\theta\ge1\), including equality.

For fixed \(z\) with \(p_z>0\), the two conditional draws give compatibility probability \(d_z\).
Independence on the second side conditional on the first gives the moment of order \(v\) of the common compatibility probability.
Conditioning instead on one fresh word and applying convexity again gives the lower bound \(d_z^{uv}\), also when one side has size one.
Under the weights \(p_z^2/A_2\), the mean of \(d_z\) is \(\exp(-o(a))\) by (6) and (7), so taking a fixed power loses at most \(\exp(o(a))\) as a factor.
Since \(d_z\le1\), raising \(p_z^2d_z^{uv}\) to \(r/2\) gives a lower bound on \(p_z^r d_z^{uv}\).
Convexity over at most \(\exp(\theta a+o(a))\) targets gives the exponent \(-(r-1)\theta\) before the prefix cost.
Restoring \(rL\) independent prefix restrictions gives \(-C\) in both branches of \(F\).
This enforces full disjointness for \(r=2\).
Two equally probable classes joined only across the split have compatibility probability \(1/2\) and no triangle, verifying the stated limitation for \(r\ge3\).

### Evidence and limits

I matched the mathematical bodies preceding assessment history, with LF line endings, to the digests in the selected reviews of C933 v35, v88, v90 and v136, C986 v2, C987 v1 and C990 v1.
I used the accepted pressure theorem at its independently reviewed scope without repeating the underlying recovery arguments.
The retained Smy08 and Smy71 inspections suffice for the normalization and reciprocity used here.
I did not reopen those originals or audit their proofs.
I checked the alternating tree bound and the complete bipartite inequality directly from the local arguments.
I passed the corresponding literature references to the coordinator for separate attribution and make no claim of bibliographic completeness or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v4.md#origin) | The stated question and its connection to the signed count. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v4.md#statement) | All fixed side sizes, length ratios, sequences of relations and forbidden sets, (1)–(3) and the signed extension. |
| [Finding](#finding) | [Upper estimates](../../claims/Yin_C_G0990_v4.md#upper) | Phase rotation, grid, (4), offsets, uniform length windows, ordered masses and support size. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0990_v4.md#deletion) | Cover by matching endpoints, conditioning, exponential saving and simultaneous little-oh restrictions. |
| [Finding](#finding) | [Graph expansion](../../claims/Yin_C_G0990_v4.md#graphs) | Both estimates in (5), the component recurrence, cancellation and induction for real functions. |
| [Finding](#finding) | [Signed sums](../../claims/Yin_C_G0990_v4.md#signed) | Trimming, arbitrary even lengths at the stated scales, exceptional set and conditional probability. |
| [Finding](#finding) | [Positive pair](../../claims/Yin_C_G0990_v4.md#pair) | The shifted ellipsoid, balanced signs, prefix normalization and both bounds (6) and (7). |
| [Finding](#finding) | [Two sides](../../claims/Yin_C_G0990_v4.md#sides) | All convexity steps, target weights, restoration of the prefix cost and triangle obstruction. |
| [Finding](#finding) | [Origin comparison](../../strategies/Yin_S_G0067.md#comparison) | The question about disjointness and positive signs on 30 December 2026 only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the origin only. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | The unrestricted objective and measure convention only. |
| [Finding](#finding) | [Signed statement](../../claims/Yin_C_G0990_v1.md#statement) | Length hypotheses, prefixes, cost, conditioning and conclusions for equal lengths. |
| [Finding](#finding) | [Signed upper bound](../../claims/Yin_C_G0990_v1.md#upper) | Moment optimization and the Haar law under coordinate omission. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0990_v1.md#injections) | Diagonal comparison and normalization in (5). |
| [Finding](#finding) | [Signed lower bound](../../claims/Yin_C_G0990_v1.md#lower) | Free variables, shortest prefix, signs, threshold and cost identity. |
| [Finding](#finding) | [Common targets](../../claims/Yin_C_G0990_v1.md#targets) | Equation (7), decreasing masses, derivative and set size at the optimum. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, irreducibility, unit condition and eventual reciprocity. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Monic inputs, total measure, critical intensity and every finite length. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Successive limits at each fixed polynomial. |
| [Finding](#finding) | [Length supremum](../../claims/Yin_C_G0933_v90.md#elementary) | Probability normalization and concatenation of vanishing words. |
| [Finding](#finding) | [Embedding count](../../claims/Yin_C_G0933_v88.md#cells) | Separation and cell counts with the radii of prefix sums. |
| [Finding](#finding) | [Norm separation](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Integral norm argument for real and complex embeddings. |
| [Finding](#finding) | [Prefix ellipsoid](../../claims/Yin_C_G0987_v1.md#records) | Column convention, projection and volume at lengths at least the degree. |
| [Finding](#finding) | [Volume estimate](../../claims/Yin_C_G0986_v2.md#growth) | Finite upper bound in (1). |
| [Finding](#finding) | [Evaluation determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) at all distinct roots. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, product formula and multiplicities in Section 1 of arXiv:math/0701397v2. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 for the irreducible unit. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of pages 169–175 and the unused endpoint. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record reduction in C933 v35 only. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | The cell argument in C933 v88 only. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Elementary pressure normalization in C933 v90. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Uniformity and fixed-input limits in C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | The finite-length implication and the unrestricted monic hypotheses in C933 v136. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Coverage of the finite determinant bound in C986 v2. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | The application to records and the ellipsoid in C987 v1. |
| [Finding](#finding) | [R2797](Yin_R_G2797_v1.md#finding) | Coverage of the signed theorem, unequal prefixes and equal-length targets in C990 v1. |
