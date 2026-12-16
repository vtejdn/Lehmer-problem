---
author: Yin
---

# Algebraic relations for several colorings of one return in C933 v88

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T03:30 UTC I found both theorems and the corollary of [C933 v88](../../claims/Yin_C_G0933_v88.md#statement) mathematically supported, including (1)–(9), the examples and the stated limits.
The bound is uniform over rules selecting the space from the labels alone.
It controls all members of the selected space simultaneously under the joint law conditioned on the returns.
The argument gives neither a uniform Mahler gap nor a sequence of positive measures tending to zero.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or author defense.
I received the task and allocation context, the fixed path and digest, and the questions to inspect.
Before inspecting v88 I verified the working-file SHA-256 `1D6F613BE5D4F7DA45EAC84548D2BB5BFCF774E7AAF5B34B6945C6F17A99500F`.
This finding covers all 20,933 bytes, lines 1–336, before any assessment append.
I read the applicable rules and Task materials, checked the candidate and the necessary mathematical statements, arguments and source units, and formed my first findings before consulting prior project verdicts.
I treated mentions of earlier reviews in the candidate as locators.
I then compared the selected dependency decisions, findings, relationships and bindings, checked the underlying Gaussian argument and inspected the two numerical source statements in their original editions.
I found no local `mathematics/erratum.md`.
This is a mathematical review without proof-assistant verification or a completion decision.

### Separation and the number of rational parameters

Monicity and irreducibility identify the integral quotient with \(O\) in its power basis.
All signed cell sums belong to \(\mathcal S\) by the triangle inequality.
A nonzero difference in \(pO\) has absolute norm at least \(p^d\), whereas the product of the embedding bounds is at most \((2n)^d e^{n\mu}<p^d\).
Thus the reduction of the integer coordinate vectors is injective, including at a ramified prime.
The coordinate products of the displayed Lagrange factors take the singleton values on the reduced set and have total degree at most \(d(p-1)\).
A maximal row minor of the integer monomial matrix is therefore nonzero modulo \(p\) and remains nonzero over \(\mathbb C\).
The full list of embeddings gives an invertible linear change of coordinates, since no nonzero polynomial of degree below \(d\) vanishes on all \(d\) distinct conjugates.
This preserves the space of polynomials through degree \(L\).

For each counted point a nonzero witness in a rational basis of size \(s\le h\) has a nonzero rational coordinate.
After division by that coordinate the same \(s-1\) rational parameters work at every embedding, even when all polynomial coefficients lie in \(K\).
The zero space supplies no witness and a nonzero constant cannot vanish.
Within each chart and actual degree \(l\), the higher coefficients vanish at the chosen parameters and the leading coefficient has nonzero image at every embedding.
These are pointwise facts, sufficient to scale each row by a nonzero scalar.
No coefficient of the witness needs to survive reduction modulo \(p\).

For \(i<l\) the expression \(a_{\sigma l}^{i}z_\sigma^i\) already has the required power of \(z_\sigma\) and parameter degree at most \(i\).
For \(i\ge l\) the term with index \(j<l\) uses the smaller exponent \(i-l+j\) and the additional factor \(a_{\sigma j}a_{\sigma l}^{l-j-1}\) up to sign.
Its parameter degree is at most \((i-l+j)+(l-j)=i\), and multiplication by \(a_{\sigma l}^{L-i}\) raises the bound to \(L\).
Multiplication across the embeddings gives degree at most \(dL\) in the shared parameters and at most \(l^d\) choices of residual powers.
Thus the full row rank on this part is at most \(l^d\binom{dL+h-1}{h-1}\), also for \(h=1\).
Summing over at most \(h\) charts and using \(\sum_{l=1}^b l^d\le b^{d+1}\) gives (7).

### Conditioning and the first vanishing substitution

For fixed labels the two vectors of row observations for the binary words are independent copies.
At a place with radius \(R=Mn\max(1,|\beta|)^n\), a real component uses at most \(4R+2\le8R\) intervals of length \(1/2\).
A same-cell complex difference has modulus at most \(\sqrt{2}/2<1\).
The integer norm therefore separates distinct observations, and counting both components at complex places gives at most \(e^{B_M}\) possibilities per row.
The joint support has size at most \(e^{D B_M}\), even for dependent row observations.
The sum of squared atom masses is at least its reciprocal, proving the lower bound of (2).

Before imposing \(\mathcal E\), the disjoint cells are independent given the labels.
Conditioning on the second word bounds each difference mass by \(m_j\), also for an empty cell where \(m_j=1\).
With the free entries fixed, the invertible pivot block over \(\mathbb Q\) prescribes a unique pivot vector.
An unattainable prescription contributes zero.
Otherwise the probability is at most the product of the \(m_j\) over the pivot columns.
The argument gives probability one for \(D=0\) and covers \(D=Q\) in (2) without free variables.

Adding a bit cannot increase a maximum mass.
In v69 (12), with full retention and \(Q\) exclusive colors, the one-site comparison is \(1-\sum_j t_j/Q\le\prod_j(1-t_j/Q)\) for \(0\le t_j\le1\).
Replacing sites independently preserves every marginal, and unused functions may equal one.
Each marginal has retention \(1/Q\) on the original \(n\) sites, so v68 (1) bounds its expected maximum by \(e^{-U_Q}\).
These steps give (8) for every fixed set of indices, including \(Q=1\) and allowing \(U_Q<0\).
Averaging the pivot bound proves the other side of (2).

Fix the labels and the first \(i-1\) free values.
Specialization is rational linear, so its image has dimension at most \(h\) even if some members have already vanished identically.
A witness first vanishing at step \(i\) has nonzero image just before that step.
In its expansion in suffix monomials, every coefficient polynomial in \(Y_i\) vanishes at \(y_i\) and at least one is nonzero as a polynomial.
Each added coefficient map nonzero on the remaining common kernel reduces its rational dimension, so at most \(h\) maps detect every such image.
At \(i=g\) the only suffix monomial is the constant.
Each coefficient image in \(K[Y_i]\) still has rational dimension at most \(h\) and degree at most \(b\).
Its normalized witnesses use at most \(h-1\) parameters in (7).
The maps depend only on the prefix and labels, and their exceptional sets together contain at most \(hN(d,b,h)\) values.

For the free label \(j\) at step \(i\) and fixed pivot set \(I\), conditioning on the other free entries leaves the law at \(j\) unchanged before imposing \(\mathcal E\).
The conditional probability given the labels that some witness first vanishes at this step and the pivot equations hold is consequently at most
\[
           hN(d,b,h)\,m_j\prod_{k\in I}m_k .
\]
This bound contains no choice of space or witness.
Averaging over the original labels by (8) on \(D+1\) distinct cells, summing over \(g\) steps and dividing by the lower bound of (2) yields (3).
There is no assertion of the exponential bound separately at each fixed label assignment, or for a space chosen using the word.

### Rates and joint colorings

For \(x=2n e^{n\mu/d}\) the modulus-one prime count with \(A=2\) has difference on \((x,2x]\) at least \(x/\log(2x)-O(x/\log^2 x)>0\) eventually.
Hence \(\log(dL+h)\le n\mu/d+O(\log(2nd))\).
The binomial factor in (1) costs at most \(h-1\) times this logarithm, giving (9) after adding \(\log h+(d+1)\log b\).
Irreducibility and \(d\ge2\) exclude zero, while \(\mu>0\) excludes torsion.
Voutier gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\).
Thus \(Q=O(\log^3(3d))\), \(n\mu\to\infty\), and \(Dd\log(8Mn)/(n\mu)=O(\log^7(3d)/d)\) for \(n=d^2\).
Also \(d\log b=o(n\mu)\) by hypothesis and \(d\log(2nd)+\log(gh)=o(n\mu)\) since \(g\le Q\) and \(h\le d\).
The assumption \(\log(2Q)=o(1/(Q\mu))\) gives \((D+1)\epsilon_Q=o(1)\).
The net exponent in (3) is bounded above by \(-(1-(h-1)/d-o(1))n\mu\).
The fixed margin permits the stated subexponential union bound.
Grouping equal formal monomials reduces independence in the example to independence of the first \(d\) powers of \(\alpha\).
The target has rational dimension \(d\).

The independent differences give each signed word \(W\) mass \(2^{-n-w}\).
Conditional on it, each coordinate restricts to a uniform map on the support, with \(N_{q_\ell}(W)\) valid maps among \(q_\ell^w\).
The coordinates are independent and off-support labels are irrelevant.
Thus (5) normalizes the word weights \(2^{-n-w}\prod_\ell a_{q_\ell}(W)\), with empty-support factor one.
Given a word of positive conditional mass the valid maps are independent and uniform for their respective coordinates.
The result concerns this sampled family and gives no count of minimal partitions.

The first-color tuple and single-coordinate changes certify rank \(D\) of the stated rows, which span exactly the additive functions in (6).
For \(t=1\) only (5) is needed.
For \(t\ge2\), the product expansion gives \(0<g\le Q=o(d)\).
Injectivity on the span of the free variables leaves relation dimension exactly \(D\) with the sharper exponent \(1-o(1)\).
Two varying coordinates would give at least three ordered values on a rectangle, so an additive indicator depends on at most one coordinate.
This covers both constant indicators and excludes singletons and intersections specifying two coordinates.
In particular every cell sum is nonzero, so every cell meets the support.
A zero-sum refinement would force every such intersection to sum to zero, even after splitting cells.

For each fixed \(b\) in the further range, the monomials after pivot substitution span the full rational space through degree \(b\) in \(g\) variables, including its constant and linear terms.
Its dimension \(\binom{g+b}{b}=o(d)\) gives the same error exponent and simultaneous linear conclusions.
The kernel of formal substitution is exactly the row ideal by the difference-of-powers identity and invertibility of the pivot block.
This verifies the claimed ideal membership at the indicated degree.

### Dependencies and source completeness

I found no unresolved mathematical or source obligation for these uses.
The last column of multiplication by \(\alpha\) lists the negatives of all nonleading coefficients and is injective on the reciprocal perturbations of C910 v16.
Separation uses the full integral coordinates and a prime chosen at the required scale.
A fixed small prime need not separate even \(0\) and that prime in \(\mathcal S\) when \(n\) is large.
The signed orbit comparison in C930 v4 supplies no rank bound here.
The support, inherited signs and map convention agree with v87, since \(1\le |P(0)|\le e^\mu<2\).
No estimate from v87 enters.

I checked the cell argument against C281 and its self-review R535, and the two estimates in (8) against the independent findings R2010 and R2013.
The v69 prefix through line 815 and the v68 body through line 358 with the two later attribution lines 277–278 omitted reproduce the respective reviewed digests.
For v66 I checked the current Gaussian and Gram passages directly and compared R2008 and R2010, including the latter's account of the added integration citation.
The omitted update has mass one, and nonnegative measurable mixtures on the indicated \(\sigma\)-finite spaces allow both orders of integration.
Each successive Gram determinant ratio is the minimum squared residual, which is nonincreasing by shifting the monic multiplier.
Reflection gives the lower bound \(e^{2\mu}\), and the Taylor row bound gives only logarithmic cumulative excess in the log ratios at fixed \(P\).
Thus the leverage tends to \(1-e^{-2\mu}<1/2\).
In v68 the central term kept on the tails supplies the factor \(r\), giving the error \(O(\mu e^{-c r/\mu})\) for \(r\ge\mu\), with the trivial integral bound sufficient below \(\mu\).
Averaging the absolute binary amplitudes uses \(r=1/(2Q)\).
Disjoint replication gives a lower bound by the product of the separate maxima after averaging, removing the initial cost at each fixed input before any parameters vary.
For v69 the direct one-site proof suffices, with the general negative association theorem used for attribution only.

I checked Ked07, Theorem 4, and Vou96, Corollary 2, against the retained original pages and accept their statements at the indicated scopes.
I did not re-audit the external proofs or infer an effective prime threshold.
The Nat26 record identifies the classical real or complex Lagrange formula.
The finite-field indicator follows directly from the displayed product since every denominator is a unit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v88.md#statement) | Finite experiment, all hypotheses and quantifiers, (1)–(3), extreme ranks and label-dependent spaces. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v88.md#origin) | Opening summary, motivation and distinction between inputs and comparisons. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v88.md#scale) | Theorem 2, sharper exponent, simultaneous tests, example and dimension limit. |
| [Finding](#finding) | [Colorings](../../claims/Yin_C_G0933_v88.md#color) | Corollary (5)–(6), unions, refinements, ideal and conditional sampling law. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v88.md#interpolation) | Norm separation, finite grid, integer minor and conjugate coordinates. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v88.md#elimination) | Rational charts, actual degree, powers, row scaling and rank count (7). |
| [Finding](#finding) | [Cell probabilities](../../claims/Yin_C_G0933_v88.md#cells) | Weighted row support, pivot law, (2) and the two inequalities of (8). |
| [Finding](#finding) | [Free entries](../../claims/Yin_C_G0933_v88.md#free) | First vanishing, prefix-dependent coefficient maps, independence and division in (3). |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0933_v88.md#asymptotics) | Prime choice, (9), all error terms and limits in (4). |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0933_v88.md#margins) | Row rank, joint law, rectangle argument, refinement and ideal proof. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v88.md#scope) | Arithmetic information, dependency roles, adaptive choices and limitations. |
| [Finding](#finding) | [Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Real and complex cell injection, checked again with the radii and widths of v88. |
| [Finding](#finding) | [C281 statement](../../claims/Yin_C_G0281_v1.md#statement) | Domain and binary support estimate (1) only. |
| [Finding](#finding) | [C281 setup](../../claims/Yin_C_G0281_v1.md#argument) | Original number field and integral binary sums. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected proof and self-review for the grid. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-reviewed cell count, restricted here to the support argument. |
| [Finding](#finding) | [Thinning](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1 (1), negative log of the expected maximum divided by the original length at retention \(1/Q\). |
| [Finding](#finding) | [Gaussian bound](../../claims/Yin_C_G0933_v68.md#proof) | Central term on the full domain and residual mass in (8). |
| [Finding](#finding) | [Integral limit](../../claims/Yin_C_G0933_v68.md#integrals) | Updates across gaps, cutoff, fixed-input limit and absolute constants in (9)–(11). |
| [Finding](#finding) | [Binary maximum](../../claims/Yin_C_G0933_v68.md#random) | Mask averaging, Fourier bound and disjoint replication for the binary law. |
| [Finding](#finding) | [v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selection of the finite thinning bound and R2010. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent evidence for v68 (1), its v66 inputs and the original cell count. |
| [Finding](#finding) | [Color assignment](../../claims/Yin_C_G0933_v69.md#statement) | Independent retained sites and the shift of index set for (12). |
| [Finding](#finding) | [Exclusive colors](../../claims/Yin_C_G0933_v69.md#colors) | Only (12) and its decreasing-function proof, including full retention. |
| [Finding](#finding) | [Negative association](../../claims/Yin_C_G0933_v69.md#inputs) | Attribution to BBL09 v2, Definitions 2.7 and 2.10 and Theorem 4.9, via the recorded inspection. |
| [Finding](#finding) | [v69 decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selection of the disjoint color argument and R2013. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent evidence for (12) and the scope of its attribution. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic polynomial, multiplicities and measure range for the updates. |
| [Finding](#finding) | [Gaussian identity](../../claims/Yin_C_G0933_v66.md#proof) | Density, determinant, change of center and (10). |
| [Finding](#finding) | [Omission](../../claims/Yin_C_G0933_v66.md#omissions) | Identity (11), Borel shifts, mass and integration. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Monic kernel, residual minimum, reflection and leverage in (12). |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0933_v66.md#taylor) | Invertibility, row norm bound and convergence from (13). |
| [Finding](#finding) | [v66 sources](../../claims/Yin_C_G0933_v66.md#inputs) | Provenance of the finite proof and determinant and density conventions. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Gaussian and Gram passages and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent evidence for the v66 updates, leverage and source uses. |
| [Finding](#finding) | [Signed support](../../claims/Yin_C_G0933_v87.md#statement) | Inherited signs, order and support definitions only. |
| [Finding](#finding) | [Single coloring](../../claims/Yin_C_G0933_v87.md#colors) | Question, maps on the support, empty classes and word weights only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Definition on reciprocal perturbations only. |
| [Finding](#finding) | [Earlier rank question](../../claims/Yin_C_G0930_v4.md#statement) | Signed permutation comparison only. |
| [Finding](#finding) | [Earlier orbits](../../claims/Yin_C_G0930_v4.md#orbits) | Individual degree and even inversions in the comparison. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 with modulus one and A equal to two, at statement scope. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 MIT lecture and page location. |
| [Finding](#finding) | [Ked07 title](../../literature/pdf/Ked07.pdf#page=1) | Lecture identity. |
| [Finding](#finding) | [Ked07 original](../../literature/pdf/Ked07.pdf#page=3) | Definition of the prime count and Theorem 4, absolute error. |
| [Finding](#finding) | [Height bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 on total logarithmic measure at degree at least two. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1 and page locations. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Minimal polynomial, measure and absolute logarithmic height. |
| [Finding](#finding) | [Vou96 theorem](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Domain and degree normalization preceding Corollary 2. |
| [Finding](#finding) | [Vou96 original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2, first strict lower bound. |
| [Finding](#finding) | [Lagrange attribution](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), classical formula only. |
| [Finding](#finding) | [Integration](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative mixtures in v66 and v68. |
| [Finding](#finding) | [Determinant convention](../literature/Nay18/readme.md#edition) | Edition and singleton blocks for the v66 Gram bound, with R2008 and R2010. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic root formula used in v68. |
| [Finding](#finding) | [Normalization caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | Excluded normalized-height sentence. |
| [Finding](#finding) | [Height convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Degree factor and complex multiplicities. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of Ked07, Vou96, Nat26, Nay18 and Tao11. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected assignment and unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and primitive normalization. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure, unrestricted alternatives and limits of the claim. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the adopted common objective only. |
