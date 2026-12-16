---
author: Yin
---

# Gaussian carry weights and prescribed relative norms in C933 v71

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T01:15 UTC I found [Theorem 1](../../claims/Yin_C_G0933_v71.md#statement) and [Theorem 2](../../claims/Yin_C_G0933_v71.md#hits) supported at their full stated scopes.
This covers (1)–(12), both digit laws separately, the weighted variant and all stated limits.
The extra cost in (4) applies to a joint event with prescribed times and one fixed endpoint.
There is no lower estimate here for the frequency of nonzero targets in a return.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development briefing or an author defense.
I received the task and allocation scope, the fixed path and digest, and the questions to check.
Before inspection I verified working-file SHA-256 `90200D819D2F36D13106BC157F10C8C1B8C3C7366490C0FFC80A221EF3A57630` for the 16,646 bytes on lines 1–302 before any decision append.
I read the applicable rules and Task materials, then the candidate and the mathematical passages it uses.
I treated mentions of reviews in the text as locators and formed my first findings before reading the earlier project verdicts.
I then checked the relevant decisions, findings, relationships, bindings and source evidence.
I found no local erratum or pending objection affecting these inputs.
This mathematical review makes no adoption or completion decision and claims no proof-assistant verification.

### Uniformity in the imaginary argument

The triangle inequality and (1) at \(-2y\) give \(F_y(x)\le e^{-2\sigma^2\eta y^2}\) for all \(x,y\).
The tilted coefficients are real, so the modulus is even in \(x\) without symmetry of the digit law.
Near the origin the transform is nonzero and the second \(x\)-derivative of its log modulus at zero is \(-4\sigma^2<-2a\).
On a sufficiently small square of half-width \(\delta\), integration from \(x=0\) therefore gives the local Gaussian bound since \(F_y(0)\le1\) and the first derivative vanishes there.
Choosing \(2r\le\delta\) and \(4ar^2\le2\sigma^2\eta\delta^2\) gives the same bound on \(|x|\le2r\) outside that \(y\)-range.

At \(y=0\), equality of the phases requires \(x\in\pi\mathbb Z\) by the support differences.
The uniform decay for large \(|y|\) and compactness on a bounded strip modulo \(\pi\) give a supremum strictly below one at distance at least \(r/2\) from \(\pi\mathbb Z\).
For \(b_0<r/2\) the last range of (6) stays at that distance even across the half-period boundary.
Shrinking \(b_0\) makes \(e^{-a b_0^2}\) at least this supremum.
All choices depend only on the law and \(\eta\).

### Shift, order of multiplication and mass

Subtracting \(T^{L-i}t\) from the trajectory preserves the recurrence and replaces its start by \(s-T^Lt\).
With target zero, multiplication by the successive powers of \(T\) gives (7).
In particular \(W_i-W_{i+1}=T^i(I-TT^{\mathsf T})(T^i)^{\mathsf T}\), and \(W_L^{-1}=(T^{-L})^{\mathsf T}T^{-L}\).
These identities use no commutation of \(T\) with its transpose.

In (8) the real change of variables \((T^L)^{\mathsf T}x\) has absolute Jacobian \(e^{-L\mu}\).
The one-dimensional integral with phase \(2ux\) has value \(\sqrt{\pi\tau}\,e^{-\tau u^2}\) by the stated differential equation and its value at zero.
For \(z=x+i\zeta\) the bilinear square gives the real multiplier \(e^{\zeta^{\mathsf T}W_L\zeta/\tau-2\zeta^{\mathsf T}b}\) and replaces \(b\) by \(b-W_L\zeta/\tau\) in the real formula.
Expanding the latter Gaussian cancels the multiplier.
Positive definiteness at each finite \(L\) gives absolute integrability for every fixed shift and the digit average is finite.
Independence gives the product of transforms, with imaginary arguments \(u_i^{\mathsf T}\zeta\).
Extracting the factors in (6) restores \(W_L+\sum_{i<L}u_i u_i^{\mathsf T}=I\).
The choice \(+\tau s\) for \(\zeta\) leaves exponent \(-\tau\|s\|^2\), and \(1/\tau\ge a\) gives (9).

In reverse order \(W'=W_i=W_{i+1}+u_i u_i^{\mathsf T}\), so \((T^i)^{-1}u_i=v\) gives \(p_*=\|v\|^2=1-e^{-2\mu}\).
The determinant ratio \(\det W_{i+1}/\det W_i=e^{-2\mu}\) contributes \(e^{-\mu}\) per step.
For \(q=(W')^{-1}u_i\), the relations \(W'q=u_i\) and \(q^{\mathsf T}W'q=p_*\) give exactly \(t^2-2zt+p_*z^2\) in (10).
On \(|t|\le b_0\) with \(|\theta|\le r\), the choice \(z=-\theta\) leaves exponent \(-a(1-p_*)\theta^2\) after (6).
For the remaining central range \(z=0\) cancels the bound \(e^{-at^2}\).
In each signed tail, \(|t|\le(j+1)b_0\le j b_0/p_*\) for \(p_*\le1/2\).
The maximum of the quadratic there is \(-j^2 b_0^2/(e^{2\mu}-1)\) at the inner endpoint.
Shared endpoints only add positive majorants.

Each branch has a fixed center given its predecessor and branch label.
The half-open representative is measurable.
The finite iteration uses nonnegative Borel functions on Euclidean space and countable branch sets, so Tonelli applies with Lebesgue and counting measures.
For \(c=ab_0^2/6\) the tail sum including both signs is at most \(2e^{-2c/\mu}/(1-e^{-2c/\mu})\le e^{-c/\mu}\) for sufficiently small \(\mu>0\).
This gives (11) by \(1+x\le e^x\).
The initial density multiplier \((\pi/a)^{m/2}e^{L\mu}\) cancels the determinant in (8) and leaves \((a\tau)^{-m/2}=C_\eta^m\) before the \(L\) successive costs.
No limit in dimension, time or spectral radius enters this estimate.
For \(L=0\) the prefactor is at least one, and \(\log C_\eta\to0\) as \(\eta\downarrow0\) with the allowed dependence of the constants.

### Digit laws and algebraic inputs

Both laws are centered and have support differences containing one.
For \(p\) the variance is \(1/2\) and integrating \(\tanh x\le x\) for \(x\ge0\) gives \(\cosh^2(z/2)\le e^{z^2/4}\).
Here \(\tau=1/(1+\eta)\), so a nonzero digit contributes at most \(e/4\) after weighting and zero contributes \(1/2\).
For \(\widetilde p\) all positive even moments are \(1/3\), including the variance.
The even moments corresponding to \(e^{z^2/6}\) agree at orders two and four and thereafter increase by successive ratios \((2j+1)/3\) from order \(2j\).
The convergent series give (1) for every real \(z\).
Now \(\tau=3/(2(1+\eta))\), so the bounds are \(e^{3/2}/6\) and \(2/3\).
Even the larger nonzero bound is below \(3/4\) since \(e<2.72\) and \(2.72^3<(9/2)^2\).
One can take common small-measure constants by taking minima for the two laws, using each law's own weight.

Reciprocity and irreducibility give the field involution, \(Q(\alpha)=1\) and unit constant term.
The product of the interior moduli is \(e^{-\mu}<1\), so the interior factor is nonconstant and its multiplication matrix is invertible.
In v69 the powers decay for each fixed input and the first \(m\) cyclic vectors span, making the convergent Gram sum positive definite.
Subtracting the shifted sum after normalization gives (2).
No uniform decay rate for those powers is needed.
Divisibility of \(P\) by the interior factor over \(\mathbb R\) makes reduction well defined for every rational polynomial representative in \(K\), including for nonintegral starting and ending values.
It intertwines multiplication by \(\alpha\) with \(T\) and takes one to \(v\).

For a third-kind interval starting at \(i\), multiplication by \(\alpha^u\) removes the inverse powers without changing \(Q\).
The fixed translate is \(y_i\) and the length-\(u\) strings correspond one-to-one to integer polynomials of degree below \(u\) with coefficients in \([-1,1]\), including zero.
I checked v59 Theorem 1 for arbitrary field translates and targets.
At rank below two the differences lie on a fixed-field line unless all vanish, and the quadratic there has nonzero leading norm.
At rank two the determinant clears the translate, giving an injective expression supported in \([-(u-1),2(u-1)]\) of coefficient length at most \(16u^3\).
The autocorrelation difference clears to degree at most \(6(u-1)<d\), hence vanishes identically.
A zero autocorrelation forces the Laurent polynomial to vanish, giving a singleton.
Otherwise each distinct reciprocal pair of total multiplicity \(n\) gives at most \(n+1\le2^n\) choices.
The other multiplicities are fixed, with at most two signs and \(3(u-1)+1\) possible least exponents.
Each paired primitive factor has measure at least \(\theta\) by its leading coefficient or Smyth's theorem, since monomials are units and \(X-1\) is self-associated under reversal.
The circle bound and multiplicativity give the claimed \(D(u,1)\), uniformly even at \(u=1\).
Only the translated count enters here.

### Histories, endpoint and separation

For any fixed \(y_*\) the shifted states satisfy \(s_i=T s_{i+1}-v\xi_i\) on every path.
Reaching the endpoint forces \(w(s_L)=1\), which suffices for the indicator bound.
The rows of \([T,-v]\) are orthonormal, giving (12) in the stated direction.
For each fixed prefix the sum over continuations is bounded backwards by a constant times the weight at the cut.
A free block uses (3) with target zero on the shifted trajectory.
For a prescribed block (12) charges the sum of the individual weighted exponential factors, bounded uniformly by its \(M\), including lists and zero weights.
For a norm constraint the prefix fixes both \(y_i\) and \(\lambda\), so at most \(D(u,1)\) terms remain, each costing at most \((3/4)^u\).
The bounds are independent of the prefix and \(w(s_0)\le1\).
This proves (5) for the fixed partition and kinds, including the unit cost of the prescribed zero string and the empty word with empty products.

In (4) the admissible prefix ends strictly before \(j_k-h\).
It can include an earlier complete block, also when the blocks touch.
Fixing a whole independent second word preserves the tested law.
No digit of the block being tested may be used to select its target, and the estimate does not condition on reaching \(y_*\).
It applies also for \(j_1=h\) or \(j_b=L\).
The case \(b=0\) has no assertion in (4).

For fixed \(0<\gamma<1/6\), eventually \(h>0\), \(6(h-1)<d\) and \(h/d\to\gamma\).
The \(b\) disjoint intervals leave \(l=L-bh\) and \(f\le b+1\le2b\) when \(b\ge1\).
Choose \(\eta\) from \(\gamma\) so \(2d\log C_\eta\le h/32\) eventually.
Since \(\log D(h,1)=O(1+\log h)\), the dimension cost, the count and the restored \(bh(\mu-e^{-c/\mu})\) cost at most \(bh/32\) each for large enough \(d\) and \(\mu_0\le1/32\).
Thus the remaining log bound is at most \((3/32-\log(4/3))bh\le-5bh/32\), sufficient for (4) uniformly in the times, endpoints and length.

### Earlier evidence, source checks and limits

The mathematical prefixes of v59, v63, v69, v70 and C910 v16 match the digests in R2000, R2007, R2013, R2014 and R1668 respectively.
For v66 I reproduced the R2008 digest in memory by restoring the earlier clause on line 171 identified in R2011.
The subsequent Tonelli citation leaves the density ratio unchanged.
I checked that ratio directly for the matrices here and used R786 only for the scope of C589's scalar Gaussian calculation.

I found the source identifications adequate at the uses below.
I checked the retained Tao09 HTML at Exercise 41 with \(r=\sqrt{\pi\tau}\) and frequency \(-u/\pi\) in dimension one.
The sign is immaterial for this even transform.
I accept Tao11 Theorem 1.7.15 at the recorded statement scope for the nonnegative sums, independently of the duplicated order in Theorem 1.7.21.
I used the recorded Den09 total measure formula, Smy71 strict threshold and Hun74 primitive factorization at their stated scopes.
The height warning in Den09 and the coefficient-lemma endpoint in Smy71 do not affect these uses.
KRW25 identifies the reciprocal allocation and BV20 the cyclic contraction construction.
Neither supplies the shifted estimate.
I reused the recorded primary inspections of these print and preprint sources without re-auditing their proofs.

For \(d=2g\) the last column of multiplication by \(\alpha\) in the original power basis consists of the negatives of all nonleading coefficients.
It determines each of the \(g\) free coefficients on the reciprocal perturbation space of C910 v16 and hence has observation rank \(g\).
The norm tests stay in \(K\) and the contracting coordinates are used for the weight.
No recovery from a deficient list of observations is presumed.
For a fixed class of returns and a specified frequency \(\rho\) of nonzero targets, the negation of a uniform positive lower bound is that for every \(\varepsilon>0\) some admissible return has \(\rho<\varepsilon\).
An upper bound for a prescribed event alone gives no such conclusion.
Even failure of that frequency mechanism would require a further argument to give integer polynomials with positive total logarithmic measures tending to zero.
Neither alternative of G0001 follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v71.md#statement) | Theorem 1, (1)–(3), all systems, lengths, vectors, constants and prefactor limit. |
| [Finding](#finding) | [Visits](../../claims/Yin_C_G0933_v71.md#hits) | Theorem 2, both laws, (4) and (5), fixed endpoint, histories, string lists, weights and empty cases. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v71.md#origin) | Opening claims, isolated hits, propagation across intervening lengths and Task scope. |
| [Finding](#finding) | [Digit transform](../../claims/Yin_C_G0933_v71.md#proof) | All three ranges of (6), periodicity, support span, compactness and uniformity for unbounded imaginary parts. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_G0933_v71.md#shift) | Trajectory, (7)–(9), Jacobian, signs, absolute integrability, finite averaging and the restored weight. |
| [Finding](#finding) | [Gaussian propagation](../../claims/Yin_C_G0933_v71.md#integral) | Reverse order, ratio (10), centers, signed tails, summability, (11), iteration and normalization. |
| [Finding](#finding) | [Interval product](../../claims/Yin_C_G0933_v71.md#intervals) | Two separate moment and digit estimates, field map, (12), arbitrary endpoint, norm counts and backward summation. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v71.md#separation) | Admissible disjoint blocks, floor, free gaps, constants depending on gamma and full length in (4). |
| [Finding](#finding) | [Evidence and limits](../../claims/Yin_C_G0933_v71.md#scope) | Earlier inspections, source roles, full arithmetic observation and absence of a frequency lower bound. |
| [Finding](#finding) | [v59 translated fibers](../../claims/Yin_C_G0933_v59.md#statement) | Theorem 1 and (1) at height one for every field translate and target with the strict length condition. |
| [Finding](#finding) | [v59 differences](../../claims/Yin_C_G0933_v59.md#proof) | Involution, line case, determinants, support, coefficient length, injection and the exact identity (8). |
| [Finding](#finding) | [v59 allocations](../../claims/Yin_C_G0933_v59.md#allocation) | Laurent units, scalar, paired factors and the polynomial bound for the number of strings. |
| [Finding](#finding) | [v59 decision](../../claims/Yin_C_G0933_v59.md#decision-norm-fibers-and-frequency-costs) | Selection of Theorem 1 and its proof and review only. |
| [Finding](#finding) | [R2000](Yin_R_G2000_v1.md#finding) | Independent coverage and original digest of v59 through the translated count. |
| [Finding](#finding) | [R2000 factor check](Yin_R_G2000_v1.md#translates-and-factor-multiplicities) | Arbitrary shifts, zero and both ranks, prime factor allocations and height. |
| [Finding](#finding) | [R2000 sources](Yin_R_G2000_v1.md#source-completeness-and-extent-of-reliance) | Recorded KRW25 and Hun74 checks and limits of reliance. |
| [Finding](#finding) | [v63 digit conventions](../../claims/Yin_C_G0933_v63.md#proof) | The two probability vectors before (5), without the mixed-mask estimate. |
| [Finding](#finding) | [v63 marked intervals](../../claims/Yin_C_G0933_v63.md#groups) | Isolated hits missed in (10), as motivation only. |
| [Finding](#finding) | [v63 decision](../../claims/Yin_C_G0933_v63.md#decision-first-correction-to-two-segment-costs) | Selection of the law and marking passages. |
| [Finding](#finding) | [R2007](Yin_R_G2007_v1.md#finding) | Independent evidence for the v63 digit normalization and missing marks only. |
| [Finding](#finding) | [v66 moving centers](../../claims/Yin_C_G0933_v66.md#proof) | Density normalization, (8), prediction shift and tail method for comparison with the new transform. |
| [Finding](#finding) | [v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Line 171 and scope of the later product-integral citation. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Gaussian argument and date of attribution relative to R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage of the v66 density identity and moving centers at the earlier revision. |
| [Finding](#finding) | [R2011 comparison](Yin_R_G2011_v1.md#dependency-evidence-and-source-qualifications) | Earlier clause used to identify the v66 text checked in R2008. |
| [Finding](#finding) | [v69 order](../../claims/Yin_C_G0933_v69.md#statement) | Power basis, full multiplication column and observation rank. |
| [Finding](#finding) | [v69 normalization](../../claims/Yin_C_G0933_v69.md#contraction) | Interior quotient, convergence, spanning, change of basis and (14). |
| [Finding](#finding) | [v69 sources](../../claims/Yin_C_G0933_v69.md#inputs) | Provenance of (14) and scope of the BV20 comparison. |
| [Finding](#finding) | [v69 decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selected normalization and scope of R2013. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent verification of the quotient and (14) in v69. |
| [Finding](#finding) | [R2013 source check](Yin_R_G2013_v1.md#dependencies-and-source-completeness) | Recorded inspection of BV20 v4, proof of Proposition 13. |
| [Finding](#finding) | [v70 density ratio](../../claims/Yin_C_G0933_v70.md#matrix) | Equation (10) with any positive definite starting matrix and real center displacement. |
| [Finding](#finding) | [v70 decision](../../claims/Yin_C_G0933_v70.md#decision-finite-rank-and-relation-costs) | Selection of the density calculation and its review. |
| [Finding](#finding) | [R2014](Yin_R_G2014_v1.md#finding) | Independent coverage of (10) in v70, determinant and signs of the displacement. |
| [Finding](#finding) | [C589 scalar integral](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional Gaussian transform and differentiation argument in the proof of Proposition 1. |
| [Finding](#finding) | [C589 decision](../../claims/Yin_C_G0589_v1.md#decision-complete-isolated-whole-adoption) | Location of the scalar calculation within the adopted proof. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Independent C589 finding covering the transform within the complete argument. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and limits of the perturbation theorem. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Definition of rational rank and all coordinates of the multiplication column. |
| [Finding](#finding) | [C910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Distinction between a low-dimensional output and a calculation using deficient input data. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and its limitations. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm, root product, multiplicities and invariance under Laurent monomials. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on printed p. 169 for monic irreducible factors in distinct reciprocal pairs. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Primary inspection and range of the coefficient-lemma issue. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant terms and the nonmonic alternative. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6, printed pp. 162–164, Lemmas 6.11–6.13 and Theorem 6.14, via v59 and R2000. |
| [Finding](#finding) | [KRW25 edition](../literature/KRW25/readme.md#edition) | Recorded v3 check, rational coefficients and proportionality convention. |
| [Finding](#finding) | [KRW25 allocation](../../literature/pdf/KRW25--arxiv-v3.pdf#page=5) | Theorem 1.1 at the recorded reciprocal factor scope. |
| [Finding](#finding) | [KRW25 proof](../../literature/pdf/KRW25--arxiv-v3.pdf#page=13) | Section 3, pp. 13–14, allocation up to associates as checked in R2000. |
| [Finding](#finding) | [BV20 comparison](../../literature/pdf/BV20.pdf#page=15) | Version 4, pp. 15–16, alternative construction in Proposition 13 as checked in R2013. |
| [Finding](#finding) | [BV20 inspection](../literature/BV20/Yin_U001.md#bv20-u001) | Version and extent of prior source reading. |
| [Finding](#finding) | [BV20 contraction](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | Cyclic quadratic form and the single exceptional singular value. |
| [Finding](#finding) | [BV20 qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Separate conditioning and smoothing issues excluded from this use. |
| [Finding](#finding) | [Tao09 Gaussian](../../literature/pdf/Tao09/fourier-transform-20090406.html#ft2) | Author HTML, §3, Exercise 41, transform and scaling for attribution. |
| [Finding](#finding) | [Tao09 record](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Edition and Fourier sign in the C589 attribution. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary version and printed page correspondence. |
| [Finding](#finding) | [Tao11 Tonelli](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15, printed pp. 200–201, nonnegative measurable functions on sigma-finite products. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of BV20, Den09, Hun74, KRW25, Smy71, Tao09 and Tao11. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the two alternatives, for scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC research scope and arithmetic observation requirement only. |
