---
author: Yin
---

# Ordinary high lags and nonzero quotients on colored returns in C933 v93

## Finding

At 2026-12-20T17:44 UTC I found the full [statement and proof of C933 v93](../../claims/Yin_C_G0933_v93.md#statement) mathematically supported, including (1)–(10), the examples and the conditional implication at the end.
The logarithmic rate for the nonzero quotient concerns the joint event (3) given the return, with \(D\ge1\).
The estimate gives no mechanism forcing extra restrictions on this quotient and settles neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context outside proof development and repair.
I received the fixed locator and digest, Task requirements, scope and review instructions, without proposer dialogue or defenses.
I checked the entire working file through line 298, 19,585 bytes with SHA-256 `36AB91AABC2182F3441CBDE51922512976192EB673F300A91581BD4E8EFC409C`, before any later decision.
I formed my initial findings from the candidate and the necessary mathematical passages before consulting the selected assessments and earlier project findings.
I then compared the relevant arguments with their review relationships and bindings and checked the external statement against the retained edition.
This is an independent mathematical review of a key step, without adoption, formal verification or a completion assessment.

### Fixed tests and the triangular equations

Full row rank identifies a rank drop on deletion with a nonzero row combination supported at the deleted coordinate.
In the product experiment the one-coordinate indicators span all functions for one coloring.
For two or more colorings, each alphabet has at least two elements, so a rectangle through any point distinguishes its indicator from every sum of one-coordinate functions.

A rational solution scales to a primitive integral matrix because the test is homogeneous.
At least one entry then survives modulo two, and any independent list of reduced integral test vectors has a minor with odd determinant in a lift.
Thus their span has dimension at most \(L-m\), and its enlargement can be fixed in advance.
The binary equations may have arbitrary prescribed right sides for each binary matrix.
This argument gives no corresponding assertion for a general rational affine test.

The difference law has masses \(1/2,1/4,1/4\) at \(0,1,-1\), so the support bits are fair and the independent signs disappear in (4).
For lag \(n-1-t\), the left site \(i\) pairs with right offset \(t-i\), with the right label indexing the row of \(B\).
The two endpoint blocks are disjoint through \(2L=n\), including when \(j=k\).
Fix a putative \(r\) before exposing any bits for that case.
The right marks must all vanish since \(B_{jk}=1\), after which the complete right block tests the value of \(r\).
For a pivot \(t\ge r\) whose left site \(t-r\) has label \(k\), its coefficient is one and each term with index below \(t\) in the equation uses an offset below \(r\) or omits that site.
The same vanishing holds for all later left marks.
Increasing pivot order therefore leaves at most one assignment of all marks, even when some eligible sites have other labels.
The count \(p=r+m_r\) lies between \(m\) and \(L\) because at most \(r\) pivots precede \(r\) and at most \(L-r\) remain.
This includes \(r=0\) and \(r=L\), with no left marks in the latter case.

### Cost of the return equations

For each candidate \(r\) the split at \(s=n-r\) puts all eligible left sites in \(U\).
A basis can avoid its interval's indicated column unless deletion lowers rank, hence \(w\le\delta p\).
On a return the normalized suffix expression for \(y\) has only nonnegative exponents and proves integrality without any reciprocity assumption from v59.
The normalized prefix bounds expanding and unit embeddings and the suffix bounds contracting embeddings by \(Mn\) per row.
Each real component needs at most \(4Mn+2\le8Mn\) half-unit cells.
Even at complex places a same-cell difference has modulus below one, contradicting the nonzero integral norm if distinct.
Thus the deterministic list of size at most \(e^{Db}\) prescribes both interval sums without conditioning the signs on a random cut value.

After the support test, fixing all signs outside the unmarked active pivot sets retains independent signs on those disjoint sets.
For each listed value, inversion of the two bases specifies the individual sums, whose atom bounds agree with the fair-bit maxima by translation and scaling by two.
These maxima ignore all marked bits, so the bound for any surviving assignment combines with its probability \(2^{-K}\) to give (5).
An inconsistent prescription has probability zero.
Averaging the unmarked bits leaves one nonnegative decreasing function per label, since a new eligible site halves its factor and elsewhere convolution cannot increase a maximum.
Under the original exclusive label law the one-site comparison \(1-\sum_l t_l/Q\le\prod_l(1-t_l/Q)\) for \(0\le t_l\le1\) gives the product of marginal upper bounds.
No independence of labels after the test or return is needed.

Each eligible site contributes \(1-1/(2Q)=\rho\) in its indicated marginal.
Outside those sites the pivot mask on each interval has independent retention \(1/(2Q)\), with disjoint intervals independent for that label.
Monic division and irreducibility identify the quotient in v68 with \(\mathbb Z[\alpha]\).
The maximum is taken before averaging over the mask, and the exponent counts the positions of \(R\setminus T_l\) before thinning, including arbitrary gaps.
An empty domain contributes one.
The trivial mass bound permits clipping the exponent at zero, and capping it at \(-\log\rho\) ensures \(\rho e^{\delta u}\le1\).
The total length for the mask estimate is \(Dn-w\), so (6) follows for every \(p\ge m\).
One interval with target zero needs no enumeration and gives the upper side of (7).
For the lower side, v88 counts at most \(e^{a+b}\) binary observations per row and Cauchy–Schwarz bounds the joint collision probability below by the reciprocal support size.
Division thus costs at most \(e^{D(a+b)}\), yielding the exponent \(D(2b+n(\mu-u))\) in (1) after (6).
There are \(L+1\) choices of \(r\), \(2^{Q^2}-1\) nonzero binary matrices and at most \(J\) prescribed tests per list.
The calculation covers \(Q=1\), both extreme ranks, the empty suffix and \(u=0\).

### Matching rate and quotient restrictions

The event \(G\) has probability \(\rho^L\) and kills every tested coefficient of a matrix supported on column \(k\).
Given the labels and \(G\), deleting the forced zeros from both words realizes precisely the remaining difference law.
When \(\delta=1\), replacing one original row by \(e_k^{\mathsf T}\) in a basis preserves the collision event.
The observation in that row admits a factor \(\alpha^L\), so the row count uses \(n-L\) in the term involving the measure and the original upper bound \(b\) for the logarithmic overhead.
For \(\delta=0\) the original counts suffice.
The joint collision bound holds for every label assignment, so the change of label law under \(G\) causes no loss in (8).

Irreducibility and \(d\ge2\) exclude zero, while \(\mu>0\) excludes a root of unity.
Voutier gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\).
Hence \(a\to\infty\), \(Q=O(\log^3(3d))\), \(Db/a=O(\log^7(3d)/d)\) and \((Q^2+\log(n+1))/a=o(1)\).
Since \(\log(2Q)=o(1/(Q\mu))\), the cap is eventually inactive and \(D(\mu-u)/\mu\le CQe^{-c/(2Q\mu)}=o(1)\).
For \(m=L\), replacing \(\delta Lu\) by \(\delta L\mu\) in the upper estimate costs at most \(n(\mu-u)=o(a)\).
Together with (8) this proves (2) uniformly for \(1\le L\le\lfloor n/2\rfloor\).
The inequalities \(\log\rho\le-1/(2Q)\) and \(\delta L\mu\le a/2\) suffice for the proposed bound in L466 with \(c=1/2\).
For \(L\asymp n\) the ratio \(L/(2Qa)\) diverges, while the error need not resolve the scale \(L/Q\) for short blocks.

Multiplication by \(X^{n-1}\) clears all negative powers and preserves vanishing at \(\alpha\), giving the asserted divisibility by minimality.
Reversal about degree \(2n-2=d+N\) pairs \(h_t\) with the coefficient at degree \(N-t\) of the quotient through a triangular map with diagonal one.
For \(N\ge L-1\) this preserves codimension, with the zero block equivalent to \(\deg T\le N-L\), including the zero polynomial.
Monic division of an integral dividend with zero remainder gives an integral quotient, and the triangular map remains invertible modulo two.
The union of prescribed lags uses distinct coordinate equations, and a list of \(s\) pairs of half-open endpoints, padded by empty intervals, costs at most \((L+1)^{2s}\) choices even if only \(m\) positions per union are tested.

In (3), \(n=d^2\) ensures \(N\ge L\).
For \(D\ge1\) the row construction gives divisibility on every return and the required degree loss on \(G\).
If all labels occur on the support, the chosen nonzero row has a nonzero Laurent sum by disjointness of sites, and the other factor is nonzero as well.
For a globally missing label the single-interval estimate before division is \(\rho^n e^{-u(Dn-w)}\) with \(w\le\delta n\), giving (10).
The logarithm of the ratio of \(Q\) times (10) to the lower bound (8) is at most
\[
 -(n-L)/(2Q)+\delta(n-L)\mu+2D(b+n(\mu-u))+\log Q .
\]
This tends uniformly to \(-\infty\) because \(n-L\ge n/2\) and \(n/Q\) dominates \(a\).
Removing all such outcomes preserves the lower logarithmic rate, and (9) gives the upper inclusion in \(F_L\).

For prescribed quotient tests, (1) gives a log probability at most \(\log J-m\tau_Q+o(a)\) since \(u\le\mu\).
The claimed positive margin \(\eta a\) would contradict the proposed lower probability along a subsequence.
The row construction alone yields no such lower bound for additional restrictions.
The final example uses distinct sites even at \(n=3\) and gives \(X^{-1}(X^n-1)\), so cyclic vanishing does not force the ordinary top coefficient to vanish.

### Sources and limits

I found no unresolved source requirement for the mathematical uses above.
The selected decisions for v59, v68, v69 and v88 cite independent findings R2000, R2010, R2013 and R2035 respectively.
I reproduced the reviewed digests from the first 500, 358, 815 and 336 lines respectively, omitting only the two subsequent attribution lines 277–278 in v68 for this comparison.
Those citations concern a different part of v68.
The v59 count supplies the comparison at a cut, and the proof in v93 checks its extension to the current digits and hypotheses directly.

For v68 (1) I checked the Gaussian estimate, advance through gaps, fixed-input limit, binary averaging and replication.
In v66 the omitted update integrates to mass one and the decreasing Gram ratios converge to \(e^{2\mu}\) by reflection and the Taylor determinant bound.
The central Gaussian kept on the tails in v68 leaves a factor \(r\) in the residual, giving the absolute error \(O(\mu e^{-c r/\mu})\) for \(r\ge\mu\).
For smaller \(r\) the trivial integral bound suffices after increasing the constant.
The binary amplitude uses \(r\) equal to half the retention probability.
Independent translated copies give a lower bound by the product of their maxima after averaging, removing the initial constant at each fixed input before any parameters vary.
For v69 (12) the direct one-site argument suffices, with the general negative association theorem used only for attribution.
The v88 uses require neither its evaluation theorem nor its prime count.
I accepted Voutier's Corollary 2 at statement scope after checking the author edition, without re-auditing its proof.
The ordinary-lag convention is motivational only.
This review excludes strategy choices, later changes and any inference of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v93 statement](../../claims/Yin_C_G0933_v93.md#statement) | Entire experiment, rank criterion, product colorings, (1)–(3), quantifiers, interval and cofactor tests. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v93.md#origin) | Opening claims, ordinary-lag question, method and distinction between motivation and premises. |
| [Finding](#finding) | [Triangular equations](../../claims/Yin_C_G0933_v93.md#proof) | Primitive reduction, codimension, (4), pivot order, marks, endpoints and uniqueness. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0933_v93.md#conditioning) | Bases, integral cut values, sign law, original label average, (5)–(7) and the factors in (1). |
| [Finding](#finding) | [Matching probability](../../claims/Yin_C_G0933_v93.md#sharpness) | Deleted sites, special row, collision count, (8), all scale errors, uniformity and L466 comparison. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_G0933_v93.md#cofactor) | Minimality, reversal (9), binary reduction, nonzero product, (10), relative error and endpoint lists. |
| [Finding](#finding) | [Remaining implication](../../claims/Yin_C_G0933_v93.md#scope) | Actual inputs, quantitative threshold, missing forcing step and cyclic counterexample. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, unrestricted alternatives and separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active objective and ordinary coefficient question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two completion criteria compared with the conditional result. |
| [Finding](#finding) | [L466 question](../../ledger/Yin_L_G0466_v1.md#autocorrelation) | Ordinary lags, adaptive matrix, label notation and proposed exponent only. |
| [Finding](#finding) | [BF04 convention](../literature/BF04/readme.md#edition) | Recorded ordinary overlap convention in section 1 only, without using the classification or rechecking the paper. |
| [Finding](#finding) | [v59 domain](../../claims/Yin_C_G0933_v59.md#statement) | Reciprocal input there and the distinction from the present hypotheses. |
| [Finding](#finding) | [v59 cut](../../claims/Yin_C_G0933_v59.md#upper) | Prefix and suffix bounds, integral grid and deterministic union only. |
| [Finding](#finding) | [v59 decision](../../claims/Yin_C_G0933_v59.md#decision-norm-fibers-and-frequency-costs) | Selection of the cut argument and R2000. |
| [Finding](#finding) | [R2000](Yin_R_G2000_v1.md#finding) | Independent coverage of the v59 integral starts under its original hypotheses. |
| [Finding](#finding) | [v68 theorem](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1 (1) for the expected maximum on any finite nonempty set at retention \(1/(2Q)\). |
| [Finding](#finding) | [v68 Gaussian estimate](../../claims/Yin_C_G0933_v68.md#proof) | Central density and factor in the two tails of (8). |
| [Finding](#finding) | [v68 integral](../../claims/Yin_C_G0933_v68.md#integrals) | Arbitrary gaps, constants and fixed-input limit in (9)–(11). |
| [Finding](#finding) | [v68 binary estimate](../../claims/Yin_C_G0933_v68.md#random) | Fourier maximum, retention averaging and disjoint replication. |
| [Finding](#finding) | [v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selected proof of (1) and R2010. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent coverage of the arbitrary-set estimate and the v66 updates behind it. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic inputs and measure range for the underlying updates. |
| [Finding](#finding) | [v66 density](../../claims/Yin_C_G0933_v66.md#proof) | Normalization and parameters for the change of center. |
| [Finding](#finding) | [v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Identity (11) and positive mixtures of total mass one. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Monic kernel, monotonicity and reflection bound in (12). |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Invertibility and logarithmic cumulative excess giving the leverage limit. |
| [Finding](#finding) | [v69 experiment](../../claims/Yin_C_G0933_v69.md#statement) | Finite independent masks, including full retention with reindexed sites. |
| [Finding](#finding) | [v69 assignment](../../claims/Yin_C_G0933_v69.md#colors) | Inequality (12) and the replacement argument for nonnegative decreasing functions only. |
| [Finding](#finding) | [v69 sources](../../claims/Yin_C_G0933_v69.md#inputs) | BBL09 attribution for (12) via the recorded inspection only. |
| [Finding](#finding) | [v69 decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selection of the color argument and R2013. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent evidence for (12) and the attribution boundary. |
| [Finding](#finding) | [v88 experiment](../../claims/Yin_C_G0933_v88.md#statement) | Joint sampling, row hypotheses and the lower side of (2) at all ranks. |
| [Finding](#finding) | [v88 regime](../../claims/Yin_C_G0933_v88.md#scale) | Only the hypotheses on \(d,\mu,n,Q,M\) used in v93. |
| [Finding](#finding) | [v88 colorings](../../claims/Yin_C_G0933_v88.md#color) | Product alphabets and simultaneous return law. |
| [Finding](#finding) | [v88 cells](../../claims/Yin_C_G0933_v88.md#cells) | Weighted embedding count and joint collision lower bound with deletions. |
| [Finding](#finding) | [C281 cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Underlying norm separation and counting both components of complex places. |
| [Finding](#finding) | [v88 rates](../../claims/Yin_C_G0933_v88.md#asymptotics) | Height bound and degree and label estimates only. |
| [Finding](#finding) | [v88 row span](../../claims/Yin_C_G0933_v88.md#margins) | Rank and span of constant and coordinate indicators. |
| [Finding](#finding) | [v88 decision](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Selected return and counting arguments and R2035. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent evidence for the original joint law, cell count, degree estimates and product row span. |
| [Finding](#finding) | [Voutier unit](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at statement scope for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1 and page locations. |
| [Finding](#finding) | [Normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Minimal polynomial and relation between height and total logarithmic measure. |
| [Finding](#finding) | [Theorem domain](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Degree and exclusions in the preceding theorem. |
| [Finding](#finding) | [Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | First strict inequality, constant two and cube of the logarithm, without proof review. |
