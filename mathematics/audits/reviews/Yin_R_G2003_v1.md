---
author: Yin
---

# Independent review of the individual fiber and quotient estimates in C933 v62

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T23:53 UTC I found [C933 v62](../../claims/Yin_C_G0933_v62.md#statement) mathematically supported throughout (1)–(16), including both laws, arbitrary finite masks, the three limiting rates and the conditional strict-record application.
There is one minor citation qualification in (2) at \(P=X\), explained below.
The argument establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or defense.
I received the fixed path and digest, Task and allocation context, review scope, questions to test and the locator of R2001.
Before reading the candidate I verified working-file SHA-256 `5A586A5FF642A3152B829BD8563C7BCA7101DFD7FC3C03450007770506CBE6A4`.
This finding covers lines 1–495, all 25,302 bytes before any assessment append.
I read the applicable rules and Task materials, checked the candidate against the mathematical inputs and relevant source evidence, and formed my first findings before consulting prior project verdicts.
I then compared the applicable selections, review relationships and bindings and checked further source attributions.
The mathematical prefixes of v61, v55 and v35 match the respective digests in R2001, R1995 and R1890.
I found no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Conditioning and the two digit laws

On every positive-mass string, \(x_i=T^{-i}(x_0-\sum_{j<i}T^jv\xi_j)\) is known before digit \(i\), and (3) makes \(x_L=0\).
The inverse quadratic form is \((TT^{\mathsf T})^{-1}=I+vv^{\mathsf T}/(1-p)\).
Its expansion gives the stated energy difference with coefficient \(1/(1-p)\) on the square.
Summing gives \(-(1-p)\|x_0\|^2=pR-U+\sum_i\mathbb E(t_i-y_i)^2\), exactly (7).
At an omitted time \(t_i=s_i=\xi_i=0\), but the discrepancy still contributes \(\mathbb E y_i^2\).
Factoring the probabilities gives the entropy chain rule on the active coordinates.
For signs \(U/N=p+(1-p)G/N\le1\), and the positive series gives convexity in the squared bias including the endpoints, proving (5).

For differences the two independent biased signs used to define the comparison law have common mean \(t/\sqrt2\).
The sum divided by \(\sqrt2\) has second moment \(1+t^2/2\), and the likelihood ratio is constant on each sum class.
The affine log ratio in the interior thus contributes \(2g(t/\sqrt2)\) for any law of that mean.
The nonzero indicator has probabilities \(s_i/2\) and \((1+t^2/2)/2\).
The binary divergence has second derivative at least four in its first argument, giving the squared penalty in (8).
After subtraction of \(t^2/2\) the series leaves at least \(t^4/24\).
Continuity handles zero indicator masses and the extreme means force point masses.
For signs the corresponding quartic coefficient is \(1/12\).
For each fixed past the entropy of the conditional digit law plus \(K_i\) equals its cross entropy relative to \(q\) minus \(t_i^2/2\).
For differences its lower bound \(\log 2+(\log 2-1)s_i/2\) is smallest at \(s_i=2\), and for signs \(t_i^2\le1\) suffices.
This proves both charges in (9).
The strict margin follows from \(\log 2>2/3\).
For a consecutive block the conditional chain rule counts only strings possible given the past, so the stated \(\log D_0\) bound applies.

### The order of the estimates and the mask

If \(V>N\mu+G/8\), (9) already suffices.
Otherwise (8) and the sign estimate control \(t_i^4+(s_i-1)^2\) on \(F\) with an absolute positive coefficient.
Absorbing \(p(s_i-1)/2\) there spends at most half that coefficient and \(O(p^2)\) per index.
Dropping \(ps_i/2\) on \(J\) loses at most \(pk/2\) from the baseline \(Np/2\).
Subtracting \(G/8\) leaves a coefficient of at least \(3/8-1/8=1/4\) on \(G\).
This gives the first line of (10) before any fourth-moment lower estimate.
Bounded digits give the second line, (7) gives \(U\ll Np\) since \(k\le N\), and Cauchy–Schwarz gives the bound on \(R-N\).
There is no circular dependence on (14).

The identity \(T^{-1}=T^{\mathsf T}+T^{-1}vv^{\mathsf T}\) gives the displayed forced recurrence.
An error at \(j\) enters \(x'_{j+1}\) and undergoes exactly \(i-1-j\) more steps before observation at \(i\).
The squared coefficients over all exponents \(i-1-j\ge0\) sum to \(\|T^{-1}v\|^2=p/(1-p)\) by telescoping and decay.
Each row and column uses a subset of those lags, and contraction bounds each absolute entry by \(p/\sqrt{1-p}\).
For the difference state the cross term uses \(\langle T^{\mathsf T}u_i,T^{-1}v\rangle=w_i\).
Thus the left side of (11) equals \(G-\mathbb E\|u_L\|^2\).
Both energy identities sum over every time, however long the gaps.
Indices of \(J\) remain active in the states and errors even when their \(K_i\) terms have been set aside.

### Centered errors and the cubic remainder

For \(l<j\), \(\eta_l\) is measurable at time \(j\) and \(\mathbb E(\eta_j\mid\mathcal F_j)=0\).
Thus \(\mathbb E z_i^2=\sum_{j<i,\ j\in A} b_{ij}^2\mathbb E\sigma_j^2\le2a_i\).
Equation (10) bounds \(\sum e_j^2\) by \(O(Np^2+k)\) and \(\sum f_j^2=U\).
The column estimate costs \(O(p\sum e_j)\) in replacing the second moments by \(a_i\).
The difference of the summed second moments of \(z_i\) and \(t_i\) costs \(O(\sqrt{NpG})\) by (11).
Together with \(U\ge pR\) this gives (12) even when its lower bound is negative.

For fixed \(i\), \(M_j\) contains only terms strictly before \(j\).
Conditional interpolation on \([-2\sqrt2,2\sqrt2]\) and the hyperbolic cosine series give the exponential bound at each step.
Iteration at the two parameters \(\pm p^{-1/2}\) costs at most \(\exp(4a_i/p)\le\exp(16/3)\) in each partial sum.
This proves (13) through order six independently of the fourth-moment comparison.
In the fourth-power recursion the linear term vanishes.
The quadratic error uses the earlier variance errors with \(l<j\) and the separate bound \(|\mathbb E[M_j^2(\sigma_j^2-1)]|\le\|M_j^2\|_2 e_j\ll p e_j\).
The conditional third moment equals \(t_j(\lambda-3s_j+2t_j^2)\) with \(\lambda=1\) for signs and \(2\) for differences.
Hence the cubic term costs \(O(|b_{ij}|^3\sqrt p\, f_j)\) after conditioning and averaging.
No independence among the errors is used.

Summing the off-diagonal main terms gives \(3a_i^2-3\sum_j b_{ij}^4\), losing \(O(p^3)\) per active row when the nonnegative fourth term is dropped.
For each earlier \(l\) the sum over \(j>l\) costs one row bound and the sum over \(i\) one column bound.
The quadratic errors therefore total \(O(p^2\sum e_j)\).
The cubic column sums are \(O(p^2)\), so the cubic errors total \(O(p^{5/2}\sum f_j)=O(Np^3)\).
Using the tangent to the square at \(p\) in (12) gives main term \(3Np^2\).
Removing \(J\) now costs \(O(kp^2)\) by (13).
The quartic tangent at \(z_i\) uses the sixth moment and (11), costing \(O(\sqrt{Np^3G})\).
Since \(2p^2\sqrt{Nk}\le Np^3+pk\), this proves (14) also for empty \(F\) or empty \(J\).

For signs \(R=N\) and \(3/12=1/4\).
For differences completing the square around \(s_i=1+t_i^2/2-p/2\) gives the displayed free-index bound.
Removing \(J\) from \(U\) costs at most \(2k\), and multiplying the remaining second-moment error by \(p/4\) costs \(O(Np^3+pk)\).
The same error covers the \(k\) missing constant terms of size \(O(p)\).
Thus the quadratic coefficient is \(-1/8+1/4+3/24=1/4\) again.
Absorbing the mixed term spends \(G/4+O(Np^3)\) and leaves at least \(G/8\).
The expansion \(-\tfrac12\log(1-p)=p/2+p^2/4+O(p^3)\) is uniform on \([0,1/4]\), and \(p\le2\mu\) converts both errors in (6) with absolute constants independent of dimension, mask and conditioned law.

### Polynomial residues and the three rates

For \(\mu>0\) the inverse exterior roots form a nonempty conjugation-invariant multiset of nonzero points in the open disk.
The complex local remainders preserve multiplicities and give exponential decay at fixed \(P\).
The cyclic orbit makes \(W\) positive definite, and the indicated similarity gives \(I-TT^{\mathsf T}=vv^{\mathsf T}\) and \(1-p=(\det T)^2=e^{-2\mu}\).
No uniform decay rate or condition number enters (5) or (6).
Reversal preserves vanishing orders at the corresponding nonzero inverse roots, even with padding and zero roots of \(P\).
Thus a residue fiber maps into a single state on the reflected mask.
Reciprocity permits the original order.
The same implication holds for scaled word differences with prescribed residue.
A single root evaluation determines that residue under the stated irreducibility condition.
No such determination for an arbitrary factor of a reducible polynomial is used.

The affine change from bits to signs is injective on residues because monic division gives a free abelian quotient.
Conditioning on any nonempty fiber costs minus the logarithm of its probability, even if several fibers give the same state.
Equation (5) supplies \(B(\mu)\) and (6) with \(J\) empty supplies the small-\(p\) estimate.
For \(p>1/4\), \(\mu\) is bounded away from zero, so enlarging \(C\) suffices.
At \(\mu=0\) both lower terms vanish.
The root product gives the stated multiplicity factor.

The grid argument of C281 uses half-open real cells of width one and complex coordinate widths \(1/\sqrt2\).
A nonzero same-cell difference would have absolute norm below one.
Centering at half the orbit sum and counting both real coordinates at a complex place gives \((4N)^d e^{(N-1)\mu}\).
The cited statement assumes a nonzero algebraic integer.
The only additional irreducible case in (2) is \(P=X\), where the full-interval residue is the first bit and each entropy per digit equals \((\log 2)/N\).
This is a harmless scope qualification on the citation.
Each entropy lies between minus the log of the largest mass and the log of the support size.
Concatenating maximal classes, imposing the two independent piece collisions and taking the deterministic image of two independent piece values give the respective subadditivities.
The bounded remainder at fixed block length gives convergence to the infimum of the normalized entropies.
The upper error vanishes at fixed \(P\), and only then does division by \(\mu>0\) give the relative \(O(\mu^2)\) estimate for the rates.

### Quotients and the two signs

In the power basis of \(R_0\), the last column of multiplication by \(\alpha\) lists the negatives of all nonleading coefficients of \(P\).
This has rank \(g\) on the reciprocal perturbations at degree \(2g\) before taking any quotient.
For \(0\ne a\in I\), the determinant gives \([R_0:aR_0]=|N_{K/\mathbb Q}(a)|\) in \(K=\mathbb Q(\alpha)\).
Containment gives the claimed finite index and lower bound even for a nonprincipal ideal.
The support count scales each radius by \(b\), and the quotient itself supplies the other upper bound.

For \(x>0\), \(1\le l\le N\), \((l-1)\mu<x\) even at integral \(x/\mu\), and \(l\mu\ge M-d\log(2N)\).
The conjugate bound for the difference of two first pieces therefore gives strict norm separation.
Given all remaining bits, the first piece of one summand still has its original independent fair law.
Each prescribed quotient value permits at most one actual evaluation of that piece, possibly many words.
Averaging the resulting uniform maximum-mass bound gives \(H\ge(1-C\mu^2)l\mu\) when the multiplier is positive.
This implies (15) for all three entropies without a lower-bound cost depending on \(b\).
The other cases, including \(I=R_0\), follow by nonnegativity.

Each refinement splits a class into at most \([I_{j-1}:I_j]=e^{v_j}\) pieces.
The two bounds on the sum of their squared masses give \(0\le u_j\le v_j\).
Thus \(H_j-m_j\) decreases weakly up to the threshold and increases weakly afterwards, with at most one strict crossing.
Its total variation is bounded by an absolute multiple of the endpoint error bound in (15), also for equal ideals, exact hits and chains ending below the threshold.
This proves (16) uniformly on every finite prefix.

For \(b=2\) the collision event is precisely the four-word event of v61.
Strict minimality excludes zero roots and proper factorizations, and \(e^\mu<\theta<\sqrt2\) forces unit constant term.
For either sign \(s\), each \(z=s\sigma\alpha\) satisfies \(|2-z|^2>2|1-z|^2\) and \(|2-z|<4\).
The integer norm of \(1-s\alpha\) is nonzero.
Multiplying verifies v61 (13) and hence the two bounds on \(v_j\) without a coprimality assumption.
With \(N=3d^2\) the complete step count lies between \(\lfloor3d\mu/\log4\rfloor\) and \(6d\mu/\log2\).
Each exception on either side of the threshold costs at least \(\epsilon d(\log2)/2\) in (16).
Dividing its error bound by this quantity gives \(O_\epsilon(d\mu^3+\log(4d))\) for \(b=2\).
Voutier gives \(d\mu>2d/(\log(3d))^3\) eventually, so \(\log(4d)=o(d\mu)\) and \(d\mu^3=o(d\mu)\) along the assumed sequence.
The finite-prefix bound therefore gives the stated counts even for indefinite paths chosen from earlier probabilities.

The comparison \(p_{B_s I}\le(2/M_s+2^{-N})K_{I,s}\) cannot turn an upper bound on the left into an upper bound on \(K_{I,s}\).
The exact negation of the eventual linear-depth proposal of v61 requires, for every \(\eta>0\), \(0\le\rho<1\) and cutoff \(d_0\), an eligible record of degree \(d\ge d_0\) and one pair \(a,h\ge0\) of integers with \(a+h<\eta d\) for which \(K_{I_{a,h},s}>M_s^\rho p_{I_{a,h}}\) for both signs.
The present conditional counts assert no such witnesses.
A failure of a proposed sufficient test alone would not give positive total logarithmic measures tending to zero.

### Source completeness and review limits

I checked the total logarithm against Den09 and its conversion to absolute height against Smy08.
I used C281 at its nonzero-input scope with R535's self-review and checked the cells directly.
I used the independent record checks of R1995 and R1890 for the relevant v55 and v35 interfaces.
No power descent or coloring theorem is needed for the estimate.
I checked the applicable v61 decision and R2001 for the order, laws, strict separation, direction of (1) and both signs in (13).
Its Fourier, catalogue and family results are outside this use.

I checked Vou96, arXiv:1211.3110v1, pp. 1, 3–4, against the retained source unit.
Corollary 2 applies to the nonzero nontorsion root of degree \(d\ge2\) with \(\mu=d h(\alpha)\).
I accept the stated height bound without re-auditing its proof.
The alternative construction in BV20, arXiv:1510.04043v4, proof of Proposition 13, pp. 14–16, confirms the singular-value attribution.
C345 v570 treats multiplicities, while v62 proves its own input-vector normalization.
C287, C290, the density statements and the earlier run costs serve as comparisons only.

For attribution, the binary curvature calculation in (8) agrees with [van Erven and Harremoës, EH14, arXiv:1206.2459v2, Theorem 31, p. 17](https://arxiv.org/pdf/1206.2459#page=17).
I checked Theorems 5 and 9 on pp. 6 and 8 and (34) on p. 11 as well.
At order one, restriction to the nonzero indicator gives the binary divergence in nats, with variation \(2|a-b|\) in their convention.
The conditional secant estimate is the one-variable case of Hoe63, p. 22, (4.16), at width \(4\sqrt2\).
The rate argument is the nonnegative subadditive case of DGB16, Lemma 2.2.
These identifications supplement the local derivations and import no independent-sum hypothesis or external proof.
I found no unresolved source premise at the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Binary residues](../../claims/Yin_C_G0933_v62.md#statement) | All hypotheses, (1) and (2), repeated factors, arbitrary masks, entropy conventions and limiting assertions. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v62.md#origin) | Opening assertions, origin, earlier comparisons and scope of the proposed improvement. |
| [Finding](#finding) | [Conditional law](../../claims/Yin_C_G0933_v62.md#law) | Both reference laws, arbitrary single-state law, (3), (4), filtration and omissions. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v62.md#cost) | All of (5) and (6), the ranges of \(p,J\), sequential entropy, block cost and strict margin. |
| [Finding](#finding) | [Energy identity](../../claims/Yin_C_G0933_v62.md#proof) | Terminal condition, inverse quadratic form, (7), the entropy chain rule and convexity through the endpoints. |
| [Finding](#finding) | [One-digit bounds](../../claims/Yin_C_G0933_v62.md#digits) | Tilt, extreme means, indicator projection, both coefficients in (8) and charges in (9). |
| [Finding](#finding) | [Deviation bounds](../../claims/Yin_C_G0933_v62.md#budget) | Both cases for \(V\), free and selected indices and every bound in (10). |
| [Finding](#finding) | [State comparison](../../claims/Yin_C_G0933_v62.md#errors) | Transpose recurrence, signs, lags, row and column estimates and full-interval (11). |
| [Finding](#finding) | [Second moments](../../claims/Yin_C_G0933_v62.md#variance) | Predictable variances, orthogonality, error sums and lower estimate (12). |
| [Finding](#finding) | [Fourth moments](../../claims/Yin_C_G0933_v62.md#fourth) | Conditional iteration, (13), fourth-power recursion, summed errors, deletion and tangent estimate (14). |
| [Finding](#finding) | [Cubic errors](../../claims/Yin_C_G0933_v62.md#combine) | Both quadratic coefficients, square completion, mixed term, \(c=1/8\) and absolute constants. |
| [Finding](#finding) | [Residue proof](../../claims/Yin_C_G0933_v62.md#application) | Decay, multiplicities, normalization, reversal, all endpoints of (1) and (2), support and rate limits. |
| [Finding](#finding) | [Finite quotients](../../claims/Yin_C_G0933_v62.md#quotients) | All assumptions and both bounds of (15), arbitrary nonzero ideals, rounding and conditioning on the other bits. |
| [Finding](#finding) | [Nested ideals](../../claims/Yin_C_G0933_v62.md#chain) | All of (16), threshold cases, two signs, counts on conditional record sequences and carry limitation. |
| [Finding](#finding) | [Input limits](../../claims/Yin_C_G0933_v62.md#scope) | Local proof versus comparisons, dependence of errors and precise use of the record and height inputs. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Support of binary sums at every positive length for nonzero algebraic integers. |
| [Finding](#finding) | [C281 argument](../../claims/Yin_C_G0281_v1.md#argument) | Initial hypotheses and support notation only. |
| [Finding](#finding) | [C281 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Norm separation and exact centered cell counts, including the scaling in (15). |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected proof and nonzero-input limitation of the grid estimate. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-reviewed strict cells and real and complex factors in the support count. |
| [Finding](#finding) | [v61 comparison](../../claims/Yin_C_G0933_v61.md#statement) | Unit and measure hypotheses and the direction of (1) for both signs. |
| [Finding](#finding) | [v61 laws](../../claims/Yin_C_G0933_v61.md#laws) | Principal indices, four fair words, \(p_I\), \(K_{I,s}\) and depth. |
| [Finding](#finding) | [v61 coupling](../../claims/Yin_C_G0933_v61.md#proof) | The two terminal subprobabilities and the one-sided collision inequality only. |
| [Finding](#finding) | [v61 separation](../../claims/Yin_C_G0933_v61.md#faithful) | Strict norm comparison for sums in principal ideals and scope of the adaptation to one piece. |
| [Finding](#finding) | [v61 transfer](../../claims/Yin_C_G0933_v61.md#transfer) | Both signs in (13), \(N=3d^2\), the quantifiers of (14) and its conditional use. |
| [Finding](#finding) | [v61 selection](../../claims/Yin_C_G0933_v61.md#decision-carry-chain-and-two-sign-tests) | Selected comparison, separation, sign bounds and R2001. |
| [Finding](#finding) | [R2001](Yin_R_G2001_v1.md#finding) | Independent input identity and bindings for v61 at the cited interfaces. |
| [Finding](#finding) | [R2001 coupling](Yin_R_G2001_v1.md#the-two-signs-and-the-terminal-carry) | Order index, four words and direction of the carry bound. |
| [Finding](#finding) | [R2001 transfer](Yin_R_G2001_v1.md#faithfulness-and-the-conditional-saving) | Strict norm threshold, sign estimates and conditional scope of the linear-depth proposal. |
| [Finding](#finding) | [Eligible records](../../claims/Yin_C_G0933_v55.md#records) | Strict decrease through degree \(d\), threshold, irreducibility, units and hypothetical shrinking sequence. |
| [Finding](#finding) | [v55 selection](../../claims/Yin_C_G0933_v55.md#decision-incidences-on-one-return) | Adoption of the strict-record reduction and identification of the largest-fiber comparison. |
| [Finding](#finding) | [R1995](Yin_R_G1995_v1.md#finding) | Independent v55 finding and bindings on the support and record interfaces. |
| [Finding](#finding) | [R1995 support](Yin_R_G1995_v1.md#the-two-sampling-laws) | Full coefficient observation and the centered norm count. |
| [Finding](#finding) | [R1995 records](Yin_R_G1995_v1.md#strict-records-and-the-scope-of-the-equivalence) | Strict minima and exclusion of lower-degree positive factors. |
| [Finding](#finding) | [v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | Attainment, extreme coefficients, irreducibility and strict degree decreases. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review and binding to the v35 record argument. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Fixed-degree finiteness, strict decreases and unit reduction only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithm, multiplicities, zero and unit-circle roots. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure versus absolute height and the convention in v61. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for reciprocity in the background record reduction only. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at statement scope and the degree factor in the shrinking-record specialization. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript and printed page mapping. |
| [Finding](#finding) | [Voutier normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Author v1 pp. 1 and 3, degree, height and nontorsion assumptions. |
| [Finding](#finding) | [Voutier bound](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2, strict inequality for total log measure only. |
| [Finding](#finding) | [Largest fiber in v55](../../claims/Yin_C_G0933_v55.md#largest) | Definitions and comparison with (29) only. |
| [Finding](#finding) | [R1995 comparison](Yin_R_G1995_v1.md#the-exact-coloring-rate) | Earlier all-length largest-fiber estimate as background only. |
| [Finding](#finding) | [Run cost in v59](../../claims/Yin_C_G0933_v59.md#runs) | Earlier use of forced digits and complementary disjoint gaps only. |
| [Finding](#finding) | [v59 selection](../../claims/Yin_C_G0933_v59.md#decision-norm-fibers-and-frequency-costs) | Identification of the reviewed run argument. |
| [Finding](#finding) | [R2000](Yin_R_G2000_v1.md#finding) | Independent coverage of the v59 run comparison only. |
| [Finding](#finding) | [C287 posterior](../../claims/Yin_C_G0287_v1.md#posterior-covariance-leverage) | Unconditioned fair cube and posterior bias for comparison. |
| [Finding](#finding) | [C287 (14)](../../claims/Yin_C_G0287_v1.md#endpoint-gram-mahler-entropy) | Identity of the Shannon comparison \(B\). |
| [Finding](#finding) | [C287 (17)](../../claims/Yin_C_G0287_v1.md#explicit-mahler-binary-comparison) | Earlier factor one half for the largest mass and collision. |
| [Finding](#finding) | [C287 selection](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Selected finite comparison and independent finding. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g288) | Scope of the posterior, Shannon and half-Shannon comparisons. |
| [Finding](#finding) | [C290 posterior](../../claims/Yin_C_G0290_v1.md#fourth-posterior-moment) | Mixed fourth moment under independent fair signs only. |
| [Finding](#finding) | [C290 cubic comparison](../../claims/Yin_C_G0290_v1.md#cubic-mahler-comparison-error) | Shannon expansion and distinction from a prescribed fiber. |
| [Finding](#finding) | [C290 selection](../../claims/Yin_C_G0290_v1.md#decision-isolated-whole-review-adoption) | Earlier posterior proof and review only. |
| [Finding](#finding) | [R547](Yin_R_G0547_v1.md#f-g291) | Scope of the earlier independent Shannon comparison. |
| [Finding](#finding) | [C345 v570](../../claims/Yin_C_G0345_v570.md#matrix) | Cyclic contracting quotient with multiplicity and one deficient singular value. |
| [Finding](#finding) | [C345 v570 selection](../../claims/Yin_C_G0345_v570.md#decision-unrestricted-density-reviewed) | Identification of the repeated-root argument for comparison. |
| [Finding](#finding) | [R562 v707](Yin_R_G0562_v707.md#finding) | Independent coverage of the older rank-one calculation only. |
| [Finding](#finding) | [C345 v577](../../claims/Yin_C_G0345_v577.md#statement) | Fixed exterior count, radial balance and density comparison. |
| [Finding](#finding) | [C345 v577 selection](../../claims/Yin_C_G0345_v577.md#decision-exterior-phase-density-reviewed) | Scope of the earlier density statement. |
| [Finding](#finding) | [R562 v714](Yin_R_G0562_v714.md#finding) | Earlier hypotheses and periodic-mask conclusions only. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#bv20-u001) | Author v4 and the alternative quadratic form in the proof of Proposition 13. |
| [Finding](#finding) | [Gaussian comparison](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Only attribution and separation from Gaussian entropy estimates. |
| [Finding](#finding) | [Rate conventions](../literature/BV20/Yin_U001.md#bv20-random-walk-entropy) | Full-interval independent signs, block decomposition and zero input for comparison. |
| [Finding](#finding) | [BV20 original](../../literature/pdf/BV20.pdf#page=14) | Proposition 13, pp. 14–16, especially the alternative construction on pp. 15–16. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Attribution of the single-variable exponential bound on p. 22, (4.11)–(4.16). |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#dgb16-u001) | Lemma 2.2 at the nonnegative subadditive sequence scope. |
| [Finding](#finding) | [Binary divergence](../../ledger/Yin_L_G0220_v1.md#stationary-neutral-concentration-cost) | Local precedent for the binary curvature calculation only. |
| [Finding](#finding) | [EH14 locator](Yin_R_G1677_v1.md#inputs-attribution-and-limits) | Earlier attribution at reference probability one half, checked here for general binary probabilities. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Edition identities for BV20, Den09, Vou96, Hoe63, DGB16 and EH14. For EH14 I directly checked arXiv:1206.2459v2, pp. 6, 8, 11 and 17, Theorems 5, 9 and 31 and (34), for attribution only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, adoption of the common objective and limits of a sufficient test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both completion alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation and two-sign question for context. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational dimension and rank of the uncompressed coefficient observation. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation requirement only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rank convention only. |
