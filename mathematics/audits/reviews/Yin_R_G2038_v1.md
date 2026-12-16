---
author: Yin
---

# Joint moments and families of valid signs in C933 v89

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T03:40 UTC I found both theorems of [C933 v89](../../claims/Yin_C_G0933_v89.md#statement) supported at their stated scope.
I checked the opening comparison, (1)–(12), the conditional asymptotic, the examples and the arithmetic limitations.
The two logarithmic scales have leading ratio at most two.
The estimates give a necessary property of any shrinking sequence and leave both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or author defense.
I received the task and [allocation context](../../strategies/Yin_S_G0001.md#adaptive-allocation), the fixed paths and digests, and the questions to inspect.
Before inspection I verified the working-file SHA-256 `B071A24310CE504DB279C6B19E2D4C5D39B66B00256BA859123B7571028F8CB7` for all 19,691 bytes of v89, lines 1–323, before any assessment append.
I also verified v88 before inspection and again on its first 20,933 bytes, lines 1–336, after the assessment was appended.
That prefix has SHA-256 `1D6F613BE5D4F7DA45EAC84548D2BB5BFCF774E7AAF5B34B6945C6F17A99500F`.
I read the applicable rules and Task materials, inspected v89, the fixed mathematics of v88, the other necessary arguments and source units, and formed my first findings before consulting prior project verdicts.
I treated mentions of reviews in the fixed inputs as locators.
Then I compared the applicable decisions, actual findings, relationships and bindings and checked the remaining source and record interfaces.
I found no local `mathematics/erratum.md` or relevant outstanding source objection.
This finding records mathematical review without proof-assistant verification, adoption or Task completion.

### Every finite mask and every target

Monic division gives an additive copy of \(\mathbb Z^d\), including for multiple or zero roots.
The difference of two independent fair bits has characteristic function \(\cos^2(\pi u)\).
Averaging it over the fresh label at each site leaves a nonnegative factor, so dropping the target phase after taking absolute values works for every target.
Subtracting the mean squared sine from one and using \(\sin^2(\pi u)\ge4\|u\|_{\mathbb T}^2\) gives the exponential majorant.
By (1) its exponent equals the expectation of the exponent on a random basis with weight \(4/s\).
Convexity puts the basis average outside the exponential in the required upper direction.
The expectation of the exponent uses only the inclusion probabilities.

Almost surely the selected columns form a basis over \(\mathbb Q\), so the map on the \(s\) copies of the torus is induced by a nonsingular integer matrix.
Every target translation lifts, so the image of Haar probability is product Haar even when the determinant has modulus greater than one.
The integral is consequently \(J_{1/s}(I)^s\) for each basis.
The parameter in v68 (11) is \(1/s\), independent of the number of labels.

I checked the fixed-input limit in v68 against v66.
The two integral kernel bases give the same Gram determinant, and the successive determinant ratio is the minimum squared coefficient norm after multiplication by a real monic polynomial of the prescribed degree.
Shifting that multiplier gives monotonicity and reflecting exterior roots gives the lower bound \(e^{2\mu}\).
The invertible Taylor map, with one row per order below each multiplicity, gives the upper determinant bound with polynomial exponent \(\sum_\beta m_\beta^2\), including the single unit entries at a zero root.
Thus the leverage tends to \(1-e^{-2\mu}<1/2\).
Every omitted position advances the same matrix at unit mixing mass.
Keeping the central Gaussian on the tails in v68 (8) leaves a residual bounded by the old density times \(u(t+\theta)^2\) at parameter \(u=1/s\), using the local variables of v68 (8).
This factor \(u\) gives \(O(\mu e^{-c u/\mu})\) in the logarithm for \(u\ge\mu\) by (9)–(10).
For \(u<\mu\) the trivial integral bound suffices with a larger absolute constant.
The nonnegative mixtures are measurable on the indicated \(\sigma\)-finite spaces, and a fixed initial cutoff discards only boundedly many sites regardless of the gaps.

For \(a\) translated copies at spacing \(N>\max I\), the event of hitting \(z\) in every copy in its original coordinates has probability \(\Pr(Z=z)^a\).
It forces the single target \(\sum_{j=0}^{a-1}X^{jN}z\) on their union, even if multiplication has a kernel.
For a positive atom divide the log inequality by \(a\) and use v68 (11) on sets of size \(a|I|\) with \(P,s,I\) fixed.
A zero atom already satisfies (2).
This order of limits removes all initial costs before \(P\) or \(s\) varies.

For (3) fix the labels and use two independent binary words with those same labels.
At each conjugate the radius per row is \(R=Mn\max(1,|\beta|)^n\).
Intervals of width \(1/2\) use at most \(4R+2\le8R\) cells per real component.
A same-cell complex difference has modulus at most \(\sqrt{2}/2\), so distinct integral values in one cell would have a nonzero integer difference norm of modulus below one.
Counting complex places twice gives at most \(e^{n\mu+d\log(8Mn)}\) values per row.
The reciprocal joint support bound on the collision probability needs no row independence and survives averaging the labels.

### Colors, signs and the law of the word

The first-color tuple and the tuples changing one coordinate certify rank \(s=1+\sum_\ell(q_\ell-1)\).
The omitted indicator is recovered from the constant and the other indicators of that coordinate.
Independent color permutations act transitively and preserve the row space, so translating any basis uniformly gives (1).
Given \(W\), only the \(w\) occupied sites matter, and each map on them is uniform, with the empty map counted once.
The separate success probability is \(\prod_\ell a_{q_\ell}(W)\) and vanishes off \(\mathcal R\).
This proves (4) for all \(n\ge1\) in the irreducible interval setting.

Write \(A=n\mu\) and \(D=d\log(8n)\).
Using the one-row bounds for \(\Pr(\mathcal R)\), the negative log of the conditional moment lies between
\[
 (s-1)A-s\epsilon_s A-D
 \quad\text{and}\quad
 (s-1)A+sD+\epsilon_1 A.
\]
Both errors are \(o((s-1)A)\) since \(s\ge2\), \(s\mu\to0\) and \(D=o(A)\).
No estimate on the occupancy of any joint cell enters.

On a return, the two color sums have zero sum, and sign validity says their difference vanishes.
The additive group has no two-torsion, which gives the equivalence.
In (5) the empty product equals one, so the empty-set sum vanishes under the return condition.
Validity alone would only impose the singleton equations.
The original word has mass \(2^{-n-w}\).
Conditioning on \(\mathcal E\) multiplies that mass by \(\mathbf 1_{\mathcal R}a_2(W)^t/\Pr(\mathcal E)\).
Given this word, the \(t\) valid signs on its support are independent uniform choices with replacement.

Distinct sign characters are orthogonal by summing in a coordinate of the symmetric difference.
Translation of the sign labels multiplies each row by a fixed sign and acts transitively on columns.
Thus (1) applies to the \(s_0=t+1\) basic rows and to any augmentation by \(g\) distinct higher products.
The exponent in (10) uses \(s=s_0+g\) even if many of the \(2^t\) cells are empty.

### Counting the exceptional values

I checked v88 (7) and (9) at the deterministic interpolation scope.
For two distinct points of \(\mathcal S\) congruent in the integral power basis modulo \(p\), the absolute norm of their difference would be at least \(p^d\) and at most \((2n)^d e^A<p^d\).
The finite-field product indicators have unit denominators and at most \(p-1\) linear factors per coordinate, so their total degree is at most \(L=d(p-1)\).
A full row minor of the integer evaluation matrix survives over \(\mathbb C\), and the invertible Vandermonde change to the embeddings preserves the degree filtration.

On a chart of witnesses of actual degree \(l\), one nonzero rational coordinate can be normalized to one.
All embeddings use the same rational parameters, at most \(h-1\) in number.
The leading coefficient is nonzero at each embedding for the selected point, including when higher coefficients cancel.
In reducing the power \(i\ge l\), the term indexed by \(j<l\) has parameter degree at most \((i-l+j)+(l-j)=i\).
Scaling up to exponent \(L\) gives degree at most \(L\) per embedding.
The nonzero row scaling therefore leaves at most \(l^d\binom{dL+h-1}{h-1}\) spanning columns.
Summing over charts and actual degrees gives \(N(d,b,h)\), including \(h=1\).
A zero space or a nonzero constant gives no exceptional point.

At the first substitution killing a witness, its preceding image is nonzero.
Each new coefficient map detecting a remaining kernel vector decreases the rational dimension of that kernel.
At most \(h\) such maps suffice on the preceding image, also for the last variable where the suffix is empty.
With the other entries fixed, their univariate images thus allow at most \(hN(d,b,h)\) exceptional values at this step.
Every product sum has digits of modulus at most one, so each of the other \(g-1\) entries has at most \(e^{A+D}\) possibilities.
This gives (11) without an independence assumption on the sums.
The list and its spaces are fixed before the word and signs are sampled.
The rational coefficients of a witness within a space may depend on all observations.
This use of v88 requires neither its conditional probability estimate for label-dependent spaces nor its restriction on the number of cells.

Multiplying (10) by (11) and dividing by the lower bound on \(\Pr(\mathcal E)\) gives the log upper bound
\[
 -A+s\epsilon_s A+(s-1)D+\log(ghN(d,b,h)).
\]
The root is nonzero and nontorsion by irreducibility, \(d\ge2\) and \(\mu>0\).
Voutier gives \(A=d^2\mu>2d^2/\log^3(3d)\).
Hence \(s\le t+r+1=O(\log^3(3d))\), \(sD=o(A)\), and \(s\epsilon_s=o(1)\) by (6), uniformly in \(g\).
For \(x=2n e^{A/d}\), the modulus-one prime count on \((x,2x]\) has main term at least \(x/\log(2x)\) and error \(O(x/\log^2 x)\).
Consequently \(\log(dL+h)\le A/d+O(\log(2nd))\) eventually for \(h\le d\).
In v88 (9) this costs at most \((h-1)A/d+O(d\log(2nd)+d\log b)=o(A)\).
An integral degree bounded by real \(b\ge1\) also satisfies the bound with \(\lfloor b\rfloor\).

Replacing \(h\) by \(\max(h,r)\) preserves \(o(d)\).
The extra ordered lists have logarithmic count at most \(\log r+tr\log2=o(A)\), even when \(r\) exceeds the number of available products.
Their variable spans impose rational independence for distinct index sets, including nonvanishing for single sets.
Together with (7) this proves (12) simultaneously.

### Selecting one word and comparing the two sizes

The binomial weight tails have total probability at most \(2(2^{1/3}3/4)^n\), with cubed base \(27/32\).
Conditioning costs at most \(s_0(A+D)=o(n)\) in the logarithm.
Under the tilted law the low-\(a_2\) event in the proof costs at most \(1/4\) by summing the original masses over returns.
The other words satisfy
\[
 \log a_2(W)\ge -A-\frac{s_0D+\epsilon_1 A+\log4}{t}.
\]
Markov's inequality excludes at most another quarter for failure probability greater than four times the bound in (12).
Thus all requirements on the word coexist.
For this word \(\log|\mathcal A|\ge n(\log2)/3-o(n)\), so the upper bound \(\binom t2/|\mathcal A|\) on the probability of a repeat is negligible at the scale of (12).

For each ordered list of distinct sample indices the probability of bad values is at most \(p_*\), including repeats.
Linearity of expectation gives at most \(N_0^t p_*\le N_0/2\) bad lists on average.
Deleting one surviving index per surviving bad list creates no new bad list.
Since \(A/(t-1)\) dominates \(\log t+1\), the floor and halving cost \(o(A/(t-1))\) in the logarithm and \(N_0/t\to\infty\).
Any remaining repeat would extend to a bad list on \(t\) distinct indices.
This proves (8) with the required order of all quantifiers.

For (9), any two different \(l\)-subsets extend together to a \(t\)-tuple because \(2l\le t\le|\mathcal F|\).
Both products have order at least two, so pairwise independence for distinct index sets makes their values different even if the subsets overlap.
The same integral box gives \((|\mathcal F|/l)^l\le\binom{|\mathcal F|}l\le e^{A+D}\).
Here \(D+l\log l=o(A)\), so the upper scale is \((1+o(1))A/l=o(n)\).
This excludes taking the full valid family on the selected word.
The leading upper-to-lower ratio is \((t-1)/\lfloor t/2\rfloor\le2\), with equality for odd \(t\).
The finite estimates retain the additive errors in (9).

### Scope and source checks

For \(t=r=\lfloor\mu^{-1/2}\rfloor\), (6) holds eventually and \(\binom{r+b}{b}=o(d)\) at each fixed degree \(b\) by the height bound.
The calculation permits testing all such prescribed monomial spaces even when the argument gives no bound \(2^t\le d\).
It asserts no actual sequence with \(2^t>d\).

If the gap fails, bounded-degree finiteness at \(M(P)\le2\) forces infinitely many strict record decreases to zero.
Below \(\log2\), removal of content, zero roots and proper factors gives monic irreducible unit records up to sign.
Smyth gives reciprocity eventually and a degree drop for a power would give a lower-degree relative norm of positive measure at most \(\mu\), contradicting strict decrease.
In degree \(d=2k\) the column \(v_d=(-P_0,\ldots,-P_{d-1})^{\mathsf T}\) has rank \(k\) as a function of the reciprocal perturbations.
This concerns the original order and full power data, including the Gram sequence and the interval \(n=d^2\).
The experiment does not require the selected support to contain position \(d\) or an individual scalar sum to recover the polynomial.

Negating the simultaneous existence conclusion requires an admissible sequence with prescribed lists, a fixed \(\delta>0\) and a subsequence on which every return in the weight range and every valid family satisfying the tuple requirements obey
\[
  \log a_2(W)<-(1+\delta)A
  \quad\text{or}\quad
  |\mathcal F|<\exp((1-\delta)A/(t-1)).
\]
This negation already requires a genuine shrinking sequence among its hypotheses.
A bad sampled tuple or failure of the full family does not give that negation.
Separately, one eligible return violating \(D_{\ge8}(W)\le(8U^{-3/4})^w\) in the weight range of v87 negates that particular proposed bound.
Such a finite violation alone gives no sequence with \(m(P)\to0^+\).

R2035 binds the verified v88 prefix.
I reproduced the inputs of R2008 and R2010 in memory from v66 through line 472 with the earlier integration wording at line 171 and v68 through line 358 without the later attribution lines 277–278.
The added citations leave the used estimates unchanged.
I checked the Haar and norm-grid arguments directly, distinguishing the independent finding in R545 from the self-reviews in R537 and R535.
I accept Vou96 Corollary 2, Ked07 Theorem 4, Tao11 Theorem 1.7.15 and the Smy71 threshold at their recorded statement and application scopes.
I reused the source inspections and checked their hypotheses and normalization without independently auditing the external proofs.
The classical Lagrange formula supplies attribution, and the displayed finite-field products verify the needed version directly.
I found no unresolved premise for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v89 statement](../../claims/Yin_C_G0933_v89.md#statement) | The full finite experiment, (1)–(4), all lengths, the target quantifier and the conditional moment. |
| [Finding](#finding) | [C933 v89 provenance](../../claims/Yin_C_G0933_v89.md#origin) | Opening comparison, prior single coloring, individual-cell estimate and rank cost. |
| [Finding](#finding) | [C933 v89 products](../../claims/Yin_C_G0933_v89.md#products) | Return hypothesis, valid signs, (5)–(9), prescribed spaces, both family quantifiers and all parameter ranges. |
| [Finding](#finding) | [C933 v89 basis](../../claims/Yin_C_G0933_v89.md#basis) | Characteristic functions, averaging the exponent, product Haar, fixed-input replication and the lower collision estimate. |
| [Finding](#finding) | [C933 v89 moments](../../claims/Yin_C_G0933_v89.md#moments) | Both transitive actions, rank, support normalization, empty case and conditional error. |
| [Finding](#finding) | [C933 v89 tests](../../claims/Yin_C_G0933_v89.md#test) | Joint law, (10)–(12), deterministic interpolation count, uniform costs and both unions over tests. |
| [Finding](#finding) | [C933 v89 selection](../../claims/Yin_C_G0933_v89.md#choice) | Binomial tails, tilted law, simultaneous word, ordered lists, repetitions, floor and deletion in (8). |
| [Finding](#finding) | [C933 v89 upper bound](../../claims/Yin_C_G0933_v89.md#upper) | Pair condition for all index sets, extension to a tuple, injection and binomial estimate (9). |
| [Finding](#finding) | [C933 v89 limits](../../claims/Yin_C_G0933_v89.md#limits) | Growing example, monomial dimensions, record observations, leading ratio and limits for G0001. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#origin) | Context of the earlier individual-cell estimate and the two evaluation ranks. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#statement) | Integral order, box parameters, prime, \(L\), \(N(d,b,h)\) in (1) and the separate cell estimate for comparison. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#scale) | Cell-count restriction and label-dependent spaces in the comparison only. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#color) | Support convention and joint coloring law for comparison. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#interpolation) | Norm separation, finite grid, nonzero minor and change to all embeddings. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#elimination) | Univariate exceptional count (7), charts, residual powers, common rational parameters and row rank. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#cells) | Weighted embedding box and conditional collision lower bound only. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#free) | First zero substitution and at most \(h\) coefficient images, without the cell probability step. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#asymptotics) | Prime bound and (9) through the dimension term, independent of \(Q\). |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#margins) | Independent rows spanning the color requirements and their exact rank. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#scope) | Full power basis, source uses and restrictions on choosing the space. |
| [Finding](#finding) | [C933 v88](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Later selection of the same interpolation argument and R2035. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent evidence on the matching v88 prefix for the displayed counts, row rank, grid, rates and source uses. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#statement) | Nonsingular integral basis matrices in the original collision setting. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#argument) | Scope of the retained proof including its separate basis argument. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Fourier orthogonality and Haar pushforward for a rational basis of integer columns. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Selection of both reviews on this interface. |
| [Finding](#finding) | [R0545](Yin_R_G0545_v1.md#f-g288) | Independent C287 finding covering nonunimodular Haar pushforward. |
| [Finding](#finding) | [R0537](Yin_R_G0537_v1.md#current-posterior-gram-finding) | Self-review on the same C287 interface. |
| [Finding](#finding) | [C933 v68](../../claims/Yin_C_G0933_v68.md#statement) | Monic range, total logarithm, masks and absolute constants. |
| [Finding](#finding) | [C933 v68](../../claims/Yin_C_G0933_v68.md#proof) | Gaussian update (8), central term retained on both tails and residual coefficient. |
| [Finding](#finding) | [C933 v68](../../claims/Yin_C_G0933_v68.md#integrals) | Full sequence including omissions, (9)–(11) for each fixed input at \(u=1/s\). |
| [Finding](#finding) | [C933 v68](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selection of the integral argument, its Gaussian inputs and R2010. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent evidence for v68 (8)–(11) and the v66 updates, including the later integration citation. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#statement) | Multiplicities, zero roots, measure range and arbitrary masks. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#proof) | Normalization, leverage, center ratio and central comparison. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#omissions) | Mass-one identity (11), Borel shifts and integration of positive mixtures. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#gram) | Full observation sequence, kernel bases, reflection, determinant ratios and monotonicity. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#taylor) | Root multiplicities, row norms, determinant growth and leverage limit. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#iteration) | Initial cutoff and omitted indices at the fixed-input scope. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#masks) | Replication of disjoint translates using forward multiplication only. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#inputs) | Classical determinant and Gaussian conventions and finite-limit boundaries. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Gaussian, Gram and replication passages and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent review of the original v66 passages used above. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Earlier wording of v66 line 171 for the digest comparison only. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#statement) | Original integral binary support domain and (1). |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#argument) | Power basis and nonzero algebraic integer for that count. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Integer norm separation, counting complex places twice, with the radii and widths checked in v88. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selection of the norm grid and R535. |
| [Finding](#finding) | [R0535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review on the original norm grid. |
| [Finding](#finding) | [C933 v87](../../claims/Yin_C_G0933_v87.md#statement) | Inherited signs, support, empty word, \(U\), \(D_{\ge b}\) and the maximum defining \(B_b\). |
| [Finding](#finding) | [C933 v87](../../claims/Yin_C_G0933_v87.md#colors) | Single coloring, empty classes, original word masses and binomial weights. |
| [Finding](#finding) | [C933 v87](../../claims/Yin_C_G0933_v87.md#criterion) | Comparison only with the fixed numerical proposal and its exact single-witness negation. |
| [Finding](#finding) | [C933 v87](../../claims/Yin_C_G0933_v87.md#decision-partitions-of-one-signed-support) | Selection of these conventions, comparison and R2037. |
| [Finding](#finding) | [R2037](Yin_R_G2037_v1.md#finding) | Independent evidence on the fixed v87 sign law and the distinction between the proposal and the gap. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict record (9), bounded-degree attainment, irreducibility, units, reciprocity and the degree of powers. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record passage and R1890 only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent evidence on the strict records, including the relative norm argument. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D on nonzero nontorsion algebraic integers. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities and total logarithm in (17)–(19). |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the norm argument and R515. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review on norm descent, including possible equality when the relative norm generates the smaller field. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and power hypotheses of the comparison. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rank on rational reciprocal perturbations before compression. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank comparison and R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence on the observation definition and rank threshold. |
| [Finding](#finding) | [L462 v290](../../ledger/Yin_L_G0462_v290.md#shapes) | Earlier deletion of positions in minimal supports for comparison only. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Corollary 2 on total logarithmic measure for nonzero nontorsion inputs of degree at least two. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1, pp. 1, 3–4 as identified by the source record. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one and exponent two, used only eventually in v88 (9). |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture, printed p. 3 as identified by the source record. |
| [Finding](#finding) | [Nat26 attribution](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), classical formula only. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for both orders of nonnegative integration. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Positive definite determinant inequality with singleton blocks in v66. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and root formula with multiplicity. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the inaccurate normalized-height wording. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm versus absolute height and the complex weights. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and depth of the existing inspection. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for the irreducible monic record. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope of the constant-function endpoint qualification. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the eight source records above. |
| [Finding](#finding) | [T0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual objective and participation only. |
| [Finding](#finding) | [T0001](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and full completion boundary. |
| [Finding](#finding) | [T0002](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, normalization, unrestricted alternatives and completion limits. |
| [Finding](#finding) | [T0002](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
