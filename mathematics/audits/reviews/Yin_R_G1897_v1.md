---
author: Yin
---

# Degree selection, circular heat flow and the two prescribed factors

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T14:54 UTC I found the full argument of [C917 v193](../../claims/Yin_C_G0917_v193.md#statement) supported at its stated scope.
This covers (A), the sharp simple-root estimate (3), the global estimates (4) and (B), the implication from either version of (C), the exclusions (5) with both signs, the quadratic extension and the necessary conditions (20).
Existence in (C) remains open.
The finite tests neither negate (C) nor resolve either alternative of the unrestricted Task.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `2B6296F7DC6219C57563BDD05DD9FB53DFFDA3CDD26A230CEE1D50FB2629E907` before inspecting the working file.
I reviewed all 595 lines (30,937 bytes) before any decision append.
I read the governing rules and Task context, examined the claim, mathematical inputs and source evidence, and formed my first findings before reading the earlier project verdicts.
I then compared the relevant decisions, findings and bindings with those uses and completed the primary-source and arithmetic cross-checks below.
There was no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Which records the penalty selects

The coefficient bound \(2\binom ji\) at degree \(j\) and \(M\le2\) gives finiteness including constants, and multiplication by a power of \(z\) preserves the minimum in exact degree.
At a strict drop below \(\log 2\), content and leading modulus are one.
Removing a zero root would contradict the drop, and the nonzero constant term has modulus at most \(M<2\).
A proper factorization would have a factor of smaller degree with positive logarithmic measure no greater than the minimum.
After a sign change if necessary, the resulting monic irreducible unit satisfies Smy71 below the plastic number, including at \(\mu=1/4\) by the displayed geometric tail bound and \(1.3^3-1.3-1<0\).
Neither fixed point of inversion is possible, so the reciprocal degree is even.

For the least attaining degree \(r\ge3\), the strict drop makes the individual minimal polynomial eligible for Vou96.
Its root is nonzero and nontorsion, and the total logarithm is \(r h(\alpha)\).
For \(r\ge R\ge3\) the ratio \(\mathfrak m_D^{-1/3}/\log D\) is at most \(4^{1/3}/\log\log R\).
Below the cutoff the numerator is bounded independently of \(D\), including \(r=0,1,2\).
Taking \(D\) large and then \(R\) large proves (6) without assuming that \(r\) increases.
The weaker Corollary 2 alone lacks this saving.

The penalized maxima therefore exist for every positive penalty.
Subtracting the two objective values gives (A), including ties at the same degree, and forces strict separation at every smaller positive degree.
When \(d>1\), multiplying a constant of positive logarithmic measure by \(z\) brings it into this comparison.
Under failure of the gap a fixed competitor with arbitrarily large inverse cube root forces the maximum to diverge as the penalty decreases to zero.
Every maximizing choice then has \(\mu\to0\) and escapes bounded degrees, hence eventually gives a nonterminal record up to sign.
The tangent bound \((1+x)^{-3}\ge1-3x\) for \(x\ge0\) gives the asserted loss through \(2d\).
A degree-preserving power with increased measure loses to its base at equal penalty.

### The differential inequality and its continuation

The coefficient generator is \(z^2\partial_{zz}-(N-1)z\partial_z\).
Implicit differentiation at a simple root gives (7), with the factor two from removing the linear factor before differentiating.
A simple unit root coincides locally with its reflected branch by uniqueness.
Thus only the exterior roots enter \(m_s'\), and their mutual interactions cancel in pairs.
The partner \(1/\bar a_i\) contributes \(\coth v_i\) exactly.
For each remaining pair the upper bound \(|a-b|\le |a|+|b|\) gives the lower bound on the real part in the claim.
The ordered off-diagonal sums of \(v_i+v_j\) total \(2(k-1)m_s\), and each argument lies in \([0,m_s]\).
The concavity estimate therefore contributes \(N-2k+2(k-1)=N-2\) copies of \(\tanh(m_s/2)\).
The partner sum dominates \(\coth m_s\) by monotonicity.
One positive inverse pair and distinct conjugate pairs approaching \(-1\) approach equality at each fixed \(m_s>0\), with equality for \(N=2\).

Since \(\sinh m\,\tanh(m/2)=\cosh m-1\), (8) has constant term one and rate \(N-1\).
The discriminant in \(e^{-s}\) is nonzero at zero because \(z^N+1\) is squarefree.
There are finitely many collision times, and bounded roots and uniqueness of the limiting multiset give continuity of the measure there.
On each positive component, continuity joins the monotonicity intervals of \(e^{(N-1)s}(Y+1/(N-1))\), including their finite endpoints.
If \(Y\) vanished at the left endpoint, the comparison would force \(Y<0\) immediately inside that component.
This proves the positive-part bound and persistence of zero even at an initial collision, without differentiating at any collision.
Monicity and constant term one then give preservation of the kernel class.
For \(m_0\le1\), (4) keeps \(m_s\le1\).
Here \(\cosh m_s\le2\) and \(e^{m_s}\ge1+m_s\) give the two hyperbolic comparisons, hence rate \(N/3\) on positive simple intervals and the weaker rate \(N/6\) in (B) globally.

### The arithmetic implication

Both padding rules give \(M(PC)=M(P)\) and real reciprocal coefficients.
In Pri08 take \(\lambda_j=k_j/\binom Nj\).
The leading and constant coefficients of the composition are one, its coefficients are symmetric and \(M(K)=1\), so its logarithmic measure lies in \([0,\mu]\).
The real quotient by a monic divisor is monic even when constant.
Additivity gives the upper bound for \(m(Q)\) and strict positivity forces the stated strict upper cutoff on \(s\) in (4).
Using (B) and \(e^x-1\ge x\) gives the gain \(\mu^{-1/3}Ns/18\ge\log(e/d)/360\).
Here \(e\) is the degree of the integral factor, so (A) contradicts this gain for \(\varepsilon<1/360\) and \(e>d\), independently of the size of \(N\).
This reasoning uses every integer competitor and imposes no integrality on the quotient.
Multiplication by fixed nonzero rational padding has zero kernel on the \(d/2\)-dimensional perturbation space, and real padding gives the corresponding real injection.
This checks full observation before convolution without assuming recovery from a kernel that kills coefficients.

### Record comparison and the two evaluations

I checked the catalogue header and coefficient rows through degree ten against C901 v377 and J194.
The sole row through degree nine is \(f(-z)\).
For lines 154–160 my exact root-squaring comparisons with \(6/5\) gave signs \(-,+,+,+,+,+,+\) after respectively \(8,8,7,6,7,6,5\) squarings.
For the polynomial after \(k\) squarings I used \(\sum_j |a_j|\) as an upper bound and \(\max_j (|a_j|/\binom{10}j)\) as a lower bound on its measure, raising the cutoff to the same power \(2^k\).
The trace polynomials change sign on successive intervals with endpoints \((-2,-1,0,1)\) for \(f\) and \((-2,-3/2,-1,-1/2,1)\) for \(g\).
Together with opposite signs at \(1.280,1.281\) and \(1.176,1.177\) respectively, this accounts for all roots and gives the claimed multiplicative intervals.
In particular \(M(g)<M(f)<1.281<e^{1/4}\).
Passing to a factor of positive logarithmic measure, applying the subplastic reduction and restoring both signs and \(M(S(z^k))=M(S)\) give the unrestricted degree comparison under the reported catalogue exhaustion.

Heat acts diagonally and can be absorbed in \(K\), and replacing that kernel by its value at \(-z\) handles the second sign since \(N\) is even.
Expanding the two Cayley transforms gives the displayed \(F,G\).
My rational substitutions give \(G(l)<-0.0095,\ G(h)>0.0216,\ G(-a)<-0.0931,\ G(-c)>0.1372\).
They yield both required roots away from the poles and from \(x=0\).
I get \(F(l)>-0.579,\ F(h)<-0.565,\ F(-c)<-9.063\) and the derivative lower bound \(381151/31250>0\) on the negative branch parametrized by \(t\), verifying (10).

The root product and even degree give even multiplicities at both real endpoints of a kernel.
A conjugate pair contributes \(1-\lambda+\lambda y\) with \(\lambda=(1+v)/2\), including both endpoint values and the converse construction.
Consecutive support persists under multiplication by each such factor.
The mixed coefficient in the log-concavity difference is \(v_jv_{j-1}-v_{j-2}v_{j+1}\ge0\), including zero extensions.
The elementary symmetric expansion gives (12) only where \(w_0>0\), as used.

The permutation argument averages each image subset with weight \(1/\binom Nm\) for size \(m\).
The overlap changes \(k+m\) by \(2r\), preserving its sign parity in the \(E_k\) basis.
Substitution gives the power \(x^p y^{i+j-r}\) and normalization \(2^8\) in (13)–(14).
I also compared coefficients directly for all 190 choices of \(N,p,j\) at the four displayed degrees, \(0\le p\le N-8\), \(0\le j\le N/2\), using \(K=E_{2j}\) and retaining \(x^p\) for odd \(p\).
Both evaluations in (15) use the same weights.
The subset vectors have squared norms given by the two binomial sums in (16).
The tensor matrix times its adjoint is \((1+t)^N I\), so dividing by \(t^{p/2}\) gives (16) and \(0.37<t<0.38\) justifies (17).

### Exact checks of the endpoint bounds

All decimal inequalities below use rational arithmetic.
For \(p=0\) the \(i=1,r=2\) term dominates \(b^j\) for every \(j\ge1\), so \(w_0>0\).
Including \(r=1\) at \(j=1\) gives the displayed denominator with positive coefficient of \(b\).
I obtained these strict upper bounds, using the claim's \(\rho\) in \(S\).

| \(N\) | Bound on \(w_1/w_0\) | \(A_0^2\) | \(S\) | \(A_0^2 S\) |
| --- | --- | --- | --- | --- |
| 10 | 0.371 | 4826 | 0.003235 | 16.17 |
| 12 | 0.533 | 4902 | 0.004462 | 22.5 |
| 14 | 0.720 | 5905 | 0.005929 | 36 |
| 16 | 0.930 | 7854 | 0.007474 | 60 |

The displayed ratio of consecutive terms follows by cancelling factorials and binomials.
Thus (12) and (16) bound the tail by less than \(8w_0\), insufficient to cancel the negative \(w_0 F(-t)\).

For \(p=N-8\) the matches for \(q=0,1,\ge2\) send \(r\) to \(r,r+1,r+2\) respectively within the available range.
For \(j\ge2\) I checked the three lower bounds \(1.248,16,340\) using \(r\ge4\) in the first case, the product bound in the second and \(q(q-1)\ge2\) in the third.
Each line is injective at fixed \(j\), and the sum of reciprocal bounds is \(45971/53040<1\).
There is always a nonzero negative term before matching, so the resulting positivity is strict.

Expanding (13) gave all four tuples for \(D_1(-t)\), including the common \(56t^4\) term.
The columns for \(D_1(b),D_2(b)\) give strict lower bounds from the retained terms in (18), and the columns to their right give strict upper bounds.
The ratio column uses the first bound of (19) when \(w_1\ge0.16w_0\).
I summed \(T_p\) from \(2,2,2,3\) respectively through \(n\).

| \(p\) | \(D_1(b)\) | \(D_2(b)\) | \(D_1(-t)\) | \(w_2/w_1\) | \(A_p^2\) | \(T_p\) | \(A_p^2T_p\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 5.267 | 62.235 | -5.065 | 0.061 | 33616 | 0.004794 | 163.2 |
| 4 | 0.668 | 265.822 | -4.846 | 0.015 | 247469 | 0.002028 | 525 |
| 6 | -5.547 | 337.895 | -3.447 | 0.031 | 2222322 | 0.001002 | 2530 |
| 8 | -11.746 | 215.310 | -1.746 | 0.075 | 22416427 | 0.000000803 | 18.63 |

Positivity gives \(w_0+w_1>0\), so this branch includes \(w_0=0\) and has \(w_1>0\).
In the other branch (12) gives \(w_2\le w_1^2/(2w_0)\), including \(w_1=0\).
Consecutive support and decreasing positive ratios now give the entire tail in (19).
The last column verifies the respective multipliers \(14,24,52,4.8\) by squaring.
For \(p=8\) I checked the separate \(v^4\) coefficients after multiplication by \(1820t^2\).
The stated substitutions give \(J_0>-17.494,\ J_1>17.83,\ J_2<226.604,\ J_3>724,\ J_4=1820\), hence \(D_2(-t)<18.167\) using the claim's coarser numerator.
This permits the combined upper multiplier \(25\).
Retaining the positive \(D_1(b)\) bounds in the first two rows, the four final coefficients of \(w_0\) are all below \(-8.7\), and those of \(w_1\) are \(-14/15,-36/625,-81/40,-19/70\).
Thus the second sum in (15) is strictly negative in every row.

### Quadratic padding, mixtures and the open quantifiers

In degree ten the leading term forces equality with the proposed divisor.
For any monic quadratic padding with unit-modulus roots, the modulus of the cubic coefficient of \(fC\) is one, even for complex coefficients.
Equality requires all \(\binom{10}3\) unit triple products of the absorbed kernel to agree.
Two common indices suffice to compare any two other indices, and reality forces the common parameter to be \(1\) or \(-1\).
The resulting substitution preserves \(M(f)>M(g)\), a contradiction.

For reciprocal padding the expansion by \(E_{2k}\) gives (20) with the same \(c_k,w_j\) at both roots.
For monic real torsion padding of even degree and constant term \(-1\), both endpoint multiplicities are odd.
Removing \(z^2-1\) leaves degree \(N-10\), giving the range through \(n-5\) and a common nonzero \(x\) in the odd version.
Alternating signs at \(-t\) preclude the proposed inference from separate endpoints to mixtures.
C872 concerns whole integral outputs, and the C904 comparison requires an integral compression with a root outside the segment for positive measure.
Neither comparison provides the factor in (C).

Failure of (C) needs one eligible nonterminal record for which every even \(N\), every \(d<e\le N\), every kernel and every time meeting the cost bound exclude every positive-measure monic integral divisor of degree \(e\).
Failure of the variable-padding version also quantifies over every allowed padding at that record.
Excluding \(g(\pm z)\) in four ambient degrees leaves these tests unresolved.
Even that universal exclusion at one record would give no sequence of positive total logarithmic measures tending to zero.

### Source completeness and prior evidence

I found the source identifications and applicability adequate for the stated uses.
I accepted Smy71, Vou96 and the de Bruijn–Springer inequality in Pri08 at statement scope and the reported catalogue exhaustion only through degree ten.
I checked the primary passages identified below and reused the Smy08 normalization.
I did not re-audit the external proofs or rerun the exhaustive searches.
For J194 I inspected the relevant program and helpers and checked the comparisons independently, without a new run of the whole verifier.
The degree-34 issue noted in MRW08-U001, the powered-resultant issue in Smy08-U001 and the coefficient-lemma endpoint in Smy71-U001 do not enter these uses.

[Tao18](https://terrytao.wordpress.com/2018/06/07/heat-flow-and-zeroes-of-polynomials-ii-zeroes-on-a-circle/) gives the squared exponent in the display before (2) and the simple-root identity before (3).
The intervening inline coefficient formula drops the square.
In Kab25, \(t=-2s\) and scalar \(e^{-sn^2}\) give \(e^{-sj(N-j)}\), with the two signs from (1.7) and the kernel after (2.19) cancelling.
These are attributions for the evolution and its representation.
The argument imports no asymptotic zero law or off-circle contraction from them.
Tok25 supplies no premise of this revision.

The first 438 lines of C933 v35 and the first 239 lines of C910 v16 match the digests in R1890 and R1668 respectively.
I used only the record reduction and observation conventions there.
The radical estimates, the finite pair's arithmetic quotients and the separate compression and multiplier results supply no premise for the heat estimate.
The bindings below distinguish the direct inputs from the comparison and review evidence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v193.md#statement) | Full degree comparison, total logarithm, attainment, all choices and conditional record limit. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Definitions, simple-root sharpness, all collision times, kernel preservation and (B). |
| [Finding](#finding) | [Condition](../../claims/Yin_C_G0917_v193.md#condition) | Quantifiers, cost, monic divisor over the reals and both sufficient assertions. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0917_v193.md#finite) | Both signs, both endpoints, four degrees, arbitrary time and the full quadratic case. |
| [Finding](#finding) | [Degree penalty](../../claims/Yin_C_G0917_v193.md#proof) | Record reduction, bounded degrees, (6), maximizing comparison, all limits and the loss estimate. |
| [Finding](#finding) | [Heat](../../claims/Yin_C_G0917_v193.md#heat) | Generator, (7), partner and ordered terms, sharpness, (8), continuation, extinction and rate. |
| [Finding](#finding) | [Factor transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Convolution inequality, quotient, strict time cutoff, (9), contradiction and rank before convolution. |
| [Finding](#finding) | [Cayley coordinates](../../claims/Yin_C_G0917_v193.md#cayley) | Record pair, sign and time absorption, transforms, rational intervals, (10)–(12) and both endpoint parameters. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0917_v193.md#weights) | Permutation and subset identities, signs, both evaluations and the tensor bound (13)–(17). |
| [Finding](#finding) | [Padding at minus one](../../claims/Yin_C_G0917_v193.md#plus) | All four first-weight and tail bounds for \(p=0\). |
| [Finding](#finding) | [Padding at plus one](../../claims/Yin_C_G0917_v193.md#minus) | All matches, (18)–(19), zero weights, four tails, exceptional coefficient and strict final signs. |
| [Finding](#finding) | [Mixed padding](../../claims/Yin_C_G0917_v193.md#mixed) | Quadratic equality, general necessary conditions (20), odd indices and common weights. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v193.md#remaining) | Comparison scope, both exact negations, untested factors and unrestricted alternatives. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement, for context only. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, constants, zero roots, multiplicativity, coefficient bound and absolute height. |
| [Finding](#finding) | [Smy08 qualification](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | No use of the degree-dropping resultant assertion. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), finite minima, strict decreases, units and reciprocity. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review of that record argument and its normalization only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the irreducible monic polynomial and positive reciprocity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Inspection scope and the unused constant endpoint. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant term, units and scope of the qualification. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and conclusion of the theorem. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Degree of the root, \(r h(\alpha)\), strict bound and comparison with Corollary 2. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1 and page mapping. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Minimal polynomial, leading coefficient and logarithmic height. |
| [Finding](#finding) | [Vou96 theorem](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Unnumbered Theorem, nontorsion hypothesis, degree and inverse cube root. |
| [Finding](#finding) | [Vou96 comparison](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Weaker Corollary 2 only. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | [Author-hosted text, pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=2), complex coefficients, (1.1) and Theorem 1.1, (1.2). |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, attribution, accepted statement and limit on proof inspection. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő coefficient rule with measure-one kernel. |
| [Finding](#finding) | [Tao18 citation](../../claims/Yin_C_G0917_v193.md#heat) | [7 June 2018 post](https://terrytao.wordpress.com/2018/06/07/heat-flow-and-zeroes-of-polynomials-ii-zeroes-on-a-circle/), displays around (2) and before (3), radius one and inline discrepancy. |
| [Finding](#finding) | [Kab25 convention](../../literature/pdf/Kab25--arxiv-v3.pdf#page=3) | arXiv:2203.05533v3, (1.7), signed convolution. |
| [Finding](#finding) | [Kab25 evolution](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Section 2.5.2, pp. 12–13, (2.17)–(2.19), time and scalar. |
| [Finding](#finding) | [Kab25 calculation](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | Kernel and sign cancellation following (2.19), without Theorem 2.16 as a premise. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and normalization for the observation comparison. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbations only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and rank boundary. |
| [Finding](#finding) | [Finite record pair](../../claims/Yin_C_G0901_v377.md#statement) | Identification of the two polynomials and the qualification on catalogue exhaustion. |
| [Finding](#finding) | [Record proof](../../claims/Yin_C_G0901_v377.md#records) | Degrees eight and ten, restoration of unrestricted inputs, single exterior pairs and intervals. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent coverage of catalogue scope, J194 comparisons and root intervals only. |
| [Finding](#finding) | [Earlier reduction](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic factorization and record minimality only. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Prior coverage of the strict-drop reduction only. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md#complete-small-cores) | 31 May 2026 full table, sign convention and reported coverage through the needed degrees. |
| [Finding](#finding) | [Catalogue](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, degree selection, line 152 and lines 154–160, coefficient halves only. |
| [Finding](#finding) | [Published coverage](../literature/MRW08/Yin_U001.md#mrw08-u001) | Scope of the classification through ten, primitivity and distinction between searches. |
| [Finding](#finding) | [MRW08 edition](../literature/MRW08/readme.md#edition) | November 2007 author manuscript and correspondence to the published result. |
| [Finding](#finding) | [MRW08 classification](../../literature/pdf/MRW08--author.pdf#page=2) | Earlier exhaustive range below 1.3 and substitution convention. |
| [Finding](#finding) | [MRW08 minima](../../literature/pdf/MRW08--author.pdf#page=3) | Theorem 1 and Table 1 at degrees eight and ten. |
| [Finding](#finding) | [MRW08 searches](../../literature/pdf/MRW08--author.pdf#page=9) | Section 3 and distinction between Tables 2 and 3. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Catalogue comparison and Salem signatures only. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Inputs and record portion of verify_records through the trace counts and endpoint evaluations. |
| [Finding](#finding) | [J188](../../computations/programs/Yin_J_G0188/radial_cores.py) | compare_measure, integer cutoff comparison after root squaring. |
| [Finding](#finding) | [J187](../../computations/programs/Yin_J_G0187/small_cores.py) | trace_from_half and the trace recurrence. |
| [Finding](#finding) | [J185](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | table_rows, native file selection and reciprocal reflection. |
| [Finding](#finding) | [J144](../../computations/programs/Yin_J_G0144/pilot.py) | graeffe, even and odd coefficient product only. |
| [Finding](#finding) | [Whole-output comparison](../../claims/Yin_C_G0872_v1.md#height-one-input-dependent-kernels) | Height-one and integrality restrictions and equality mechanism, for comparison. |
| [Finding](#finding) | [R1100](Yin_R_G1100_v1.md#binomial-gaps-and-multipliers) | Prior coverage of the whole-output equality case only. |
| [Finding](#finding) | [Compression comparison](../../claims/Yin_C_G0904_v122.md#signatures) | Lower degree, integrality and a trace outside the segment, for comparison. |
| [Finding](#finding) | [R562 v1775](Yin_R_G0562_v1775.md#finding) | Prior coverage of the compression criterion only. |
