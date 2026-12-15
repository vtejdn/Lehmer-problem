---
author: Yin
---

# Independent review of sign recovery at a fixed quotient in C345 v942

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T13:35 UTC I found all three assertions of [C345 v942](../../claims/Yin_C_G0345_v942.md#statement) supported, including the integer procedure and the uniformity in the quotient.
The count concerns one fixed \(U\) at a time.
The list contains every admissible word on the asserted tail and can contain other words.

Yin is the human record author.
I reviewed the argument as a separate Codex agent outside proof development and repair, with no collaborator dialogue or author defense.
I received the task context, review scope, fixed path and digest without prior verdicts.
Before inspection I verified the working file against SHA-256 `7C9C7074934CEE76147CF6699125EE266B16E38ACBBD3DA5AAAD630A561072DC`.
I read the applicable rules and Task materials, then v942 and the necessary arguments of v938, v940 and v939.
I formed my first findings before reading the earlier reviews.
I then compared the bindings and findings of R1881 and R1882, checked the rank comparison and source evidence, and consulted R1883 when available.
After the three dependency decisions were appended I verified that their preceding texts still matched the hashes recorded by those reviewers and checked the selected scopes and the Kedlaya source units.
The target is the mathematical text of v942 before any decision append.
There was no project erratum file.

### Reconstruction and separation for every sign word

I used even \(d\ge20\) from v938 and the same monic integral \(U\) of degree \(d\) with \(U(0)=1\) for the words compared.
The term \(s^{2d}U(X(s))\) starts in degree \(d\) and ends with \(s^{3d}\).
All negative terms of \(A(s)U(X(s))\) therefore come from \(s^{-d}B(s)L(s)\).
Replacing \(p_{d-i}s^{-i}\) by \(2^{-i}p_{d-i}s^i\) preserves the reflected sum and leaves the constant \(p_d\) unchanged.
The sum determines every positive coefficient of \(H\) and twice its constant, proving uniqueness.
The correction has degree at most \(d\) in positive powers, preserving monicity.
The identity \(P=RU\) gives \(P(0)=R(0)\).
Admissibility adds exactly the root hypotheses of v938, since both specified roots are strictly exterior and no boundary root is left.

For \(1\le i\le d\), the sign \(b_j\) contributes \(b_j u_{-i-j}=2^{i+j}b_j u_{i+j}\) to \(p_{d-i}\) for \(0\le j\le d-i\), and zero otherwise.
This proves the divisibility for integral reconstruction and leaves the factor \(2^j\) in v942.
The divided differences obey the recurrence with sum \(X-3\) and product \(2\).
Only \(i=d-j\) supplies the highest term of \(W_j\), with coefficient \(u_d=1\), including \(W_{d-1}=1\).
Consequently \(5^{d-j-1}W_j(1/5)\) is integral with residue one modulo five.
The common factor \(5^{d-1}\) leaves \(5^j\) beside \(2^j\), giving exactly (1).
In particular \(T_B\equiv b_0\bmod 5\).
For a first difference at \(j\), division of the difference by \(2\cdot10^j\) leaves \(\pm C_j\) plus a multiple of ten, so the difference cannot vanish.
None of these calculations uses a root condition.

### The boundary value and the uniform thresholds

I checked the passage from v938 to (6) of v940 along arbitrary admissible inputs with \(d\to\infty\) and \(\max(\eta_+,\eta_-)\to0\), allowing \(U,B,H\) to vary.
The strict disk comparison for \(A\) and the winding counts for \(A,H\) give \(2d\) distinct interior roots of \(R\) and at least \(3d-2\) of \(P\) in the real interval of v938.
The negative endpoint values of \(P\), positive \(P(0)=R(0)\) and monicity exhaust the two remaining roots and force simplicity.
For either sign the radial comparison gives equality of the parameters at simultaneous zeros, and otherwise bounds their distance by \(2/(3d-2)\) in both orders.
Thus the two exceptional roots of \(U\) approach the respective endpoints.

In the limiting law the reciprocal-pair product gives two logarithmic circle means of zero, including boundary zeros, and the factor \((s+2)^2\) is averaged with weight \(1/2\).
The support potential is \(\tfrac12\log x\), and the root product gives zero logarithmic mean for every weak limit.
The nonzero integral discriminant gives the lower bound \(-M/d\) for energy truncated below at \(-M\).
Passing first in degree and then in \(M\) gives nonnegative energy, while the reference and mixed energies vanish.
The separate angular logarithms are integrable by their bounded positive parts and integrable sum.
The damped lower bound by \(\sqrt{\rho}\) times the undamped modulus permits dominated convergence, so the negative squares of the cosine moments force equality of measures by polynomial density.
The factors of \(L\) stay uniformly away from zero on each compact subdisk, which justifies the uniform interior limit.

For fixed \(r<t<2\), reflection gives the exterior rate \(\log|1+s|\) for \(U(X(s))\) on \(|s|=t\).
Conjugation in the reflected value of \(H\) gives a ratio at most \(r/t\) for each interior factor and bounded ratios for the two exceptional factors.
Thus the reflected term is negligible there and \(R(X(s))/s^{2d}\to1\) uniformly.
The maximum principle applies to both \(L/(s+2)^d\) and \(H/(s+2)^d\).
Taking the degree upper limit before \(t\downarrow r\) gives the two closed-disk upper bounds, since \(|s+2|=r|s+1|\) on the circle.

At \(s=(-7+i)/5\) I obtain \(|s|^2=2\), \(X(s)=1/5\), \(|s-2/s|=2/5\) and \(|2+s|^2=2/5\).
The bound \(|A(s)U(X(s))|\le(d+1)r^d|L(s)|\) gives the same upper rate \(\log(2/\sqrt5)\) as for \(H(s)\).
The triangle inequality preserves it for the difference.
The exact modulus multiplier from that difference to \(T_B\) is \(5^d/2\), giving upper rate \(\log(2\sqrt5)\).
For fixed \(\tau>\sigma\), failure of joint thresholds would yield \(d\ge n\), both parameters below \(1/n\) and rate at least \(\tau\log 10\) for every \(n\), a contradiction even with varying quotients.
The inequalities \(\lambda_*<3/5\), \(20^5>10^6\) and \(20^3<10^4\) verify the strict order of the constants.

### The periodic interval used for recovery

I checked the centered application of v939 separately from its positive-offset example.
In v940 the reflected difference \(Z\) has rate at most \(\log3\) on \(1<|s|<2\) by coefficient extraction on the unit circle.
The strict saving near \(-r\) follows from \(r(2-r)<1\) and antisymmetry.
Logarithmic interpolation propagates strictness on compact subsets, in particular on \(|s|=r\).
The negative coefficients give (8) of v940.
For small fixed \(\delta>0\), \(r^{\delta d}\) costs less than the saving there.
Extraction of \(H\) at \(t_0\) with \(r(2+t_0)<3\) absorbs \(t_0^{-\delta d}\) after decreasing \(\delta\).
The identities below degree \(d\), including \(H(0)=p_d\), therefore give (9) on both sides of zero.

This is the outer interval \([-\delta,\delta]\) required for the inner interval \([-\delta/2,\delta/2]\).
The logarithmic derivative \(1/3\) in the contour estimate of v939 leaves opposite margins of size \(\delta/2\) after shifting by the center.
The two displacements, their connectors and the normalized Gaussian tails all have strictly negative upper rates uniformly in those centers.
The multiplier \(e^{-k^2/(4Md)}e^{iku}\) tends to the undamped mode for fixed \(k\), and summable test coefficients justify the common open arc for every limit.
Continuation of the two series across it gives determination from the past.
Compactness and reversal make the finite block transitions a permutation.
The zero frequency gives balance, and eventual occurrence of every required overlapping block propagates one translate through the inner interval.

For the enlargement in v940 the two extreme coefficients survive and the discrepancy in the projected product is supported in \([-k,k]\).
Its bound follows by interpolation at \(2k+1\) fixed points of the decaying arc.
Projections onto the negative or nonnegative powers use the corresponding exterior or interior bound.
Powers moved across the cutoff need only be controlled on fixed compact annuli.
The normalized ends have subsequential power series with nonzero constant term, giving the matching lower rates in the open ranges of (11) by approaching the positive radius away from isolated zeros.
The derivative \(x-2/(2+t)\) gives the minima in (12), including the limiting infimum \(\log2<A_l\) at \(\nu=1\).
A strict saving at a fixed larger radius has interpolation weight of order \(x\) against a loss \(O(x^2)\) at a radius scaled by \(e^{-x}\).
Thus \(A_h>A_l\) contradicts the upper end's exact rate just below its minimizing radius.
With \(A_h\le A_l\), the same comparison for the full product contradicts \(\lambda>\lambda_*\), including a tie of the rates.
This yields \(\lambda\le\lambda_*\) and \(\nu\ge\nu_*>2/3\).
A sequence violating successively increasing period caps with \(d\to\infty\) and both parameters tending to zero admits a subsequence of fixed initial period and converging endpoint ratios.
Inside the limiting gap, \(c_j=0\) forces both neighboring signs at distance \(k\) to equal \(b_j\).
Stepping from the central block in every residue class contradicts the violations on any fixed closed interval strictly inside the thresholds.
This gives the required uniform period bound without using either limiting endpoint.

### Integer recovery and list coverage

For \(m=\lceil\rho d\rceil\) and \(\sigma<\tau<\rho<1\), the suffix contributes zero modulo \(10^m\).
Eventually \(10^m>2\cdot10^{\tau d}\), so an admissible target has to be the centered representative, with equality at half the modulus excluded.
After subtracting \(\sum_{i<j}10^i C_i b_i\) from that representative, the quotient by \(10^j\) must be integral and reduce to \(b_j\) modulo five.
The two residues are distinct even for negative targets.
The rejection steps and final equality lose no admissible word and leave at most one candidate.
Testing the magnitude is optional for containment and for rational \(\tau=p/q\), \(q>0\), amounts to comparing \(|T|^q\) with \(10^{pd}\).

For \(\lambda_*<a<\min(\alpha,2/3)\) the known part of the periodic interval has indices
\[
 \lceil ad\rceil \le j\le \min\{\lceil\alpha d\rceil-1,\lfloor 2d/3\rfloor\}.
\]
Its length is \((\min(\alpha,2/3)-a)d+O(1)\), hence eventually at least \(K^2\).
A period \(p\le K\) of an admissible extension occurs among the tested lengths.
The least matching length \(q\) is at most \(p\), and the corresponding repeated block agrees with the true extension for at least \(pq\) consecutive entries.
Since \(pq\) is a common period, the extensions agree everywhere, regardless of phase or divisibility of the block length.
This also proves uniqueness between any two admissible extensions.
Together with the prefix this covers all indices through \(\lfloor 2d/3\rfloor\), enough for any fixed \(\sigma<\tau<\rho<2/3\).
If the prefix already covers those needed indices, the same integer recovery applies directly.
Taking the larger degree cutoffs and smaller positive tolerance works simultaneously for every quotient.
Enumeration produces at most one candidate per prefix and covers all admissible words, giving the stated \(2^{\lceil\alpha d\rceil}\) bound.
Neither a numerical \(K\) nor a test of (2) is needed to form the list.
The guarantee is eventual, with no numerical starting degree, tolerance or certification of the root condition.

### Sources and limits of the finding

I found no unresolved source dependency in this scope.
I used the recorded disk comparison and circle formula, and checked the indicated Sha23 passages at statement and application depth.
For the three-circle attribution I checked [McM25, Theorem 3.5, printed pp. 83–84, PDF pp. 84–85](https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/213a/course/course.pdf#page=84) online in the 2 December 2025 notes.
The annular statement applies after translating the center, and v940 proves the needed interpolation by rational slopes.
I used the matching earlier reviews for the other background source checks, including the compactness and integration inputs, the Gaussian and Fourier conventions and the limits of the Kedlaya and Breuer–Simon precedents.
Only the equal-index algebraic formula of Ked26 is needed for the transform.
The crossing count uses \(\pi/2+j\pi\), and the Laurent inverse uses no contested source display.
The three dependency reviews cover the inputs just used, and I checked the applications to v942 directly.
I did not re-audit the external proofs.

The procedure uses the complete integer quotient throughout and recovers signs for that quotient alone.
The argument establishes no denominator test for a varying unknown polynomial and no bound on the number of quotients.
The exact negation of the proposed supply in v938 would require some \(\varepsilon_0>0,D_0\) such that at every eligible even \(d>D_0\) no pair satisfies the integer hypotheses with both exterior parameters below \(\varepsilon_0\).
The list bound proves neither this exclusion nor the existence of shrinking pairs.
Even such an exclusion would rule out only this construction.
This finding makes no Claim decision and establishes neither alternative for the unrestricted total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v942 theorem](../../claims/Yin_C_G0345_v942.md#statement) | All three assertions, hypotheses, fixed quotient, admissibility, constants and quantifiers. |
| [Finding](#finding) | [v942 coefficients](../../claims/Yin_C_G0345_v942.md#digits) | For every word, the divided differences, exact powers of two and five, (1) and first-difference separation. |
| [Finding](#finding) | [v942 evaluation](../../claims/Yin_C_G0345_v942.md#value) | Complex point, boundary rates, scaling, simultaneous limits and uniform strict bound (2). |
| [Finding](#finding) | [v942 suffix and list](../../claims/Yin_C_G0345_v942.md#recovery) | Centered representative, residue tests, ceilings, bounded-period overlap, least period, uniform thresholds and list coverage. |
| [Finding](#finding) | [v942 scope](../../claims/Yin_C_G0345_v942.md#scope) | Actual dependencies, full integer information, quotient restriction and open existence question. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional nature of the proposed supply. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, trace variable, real interval and reflected sum. |
| [Finding](#finding) | [v938 integer hypotheses](../../claims/Yin_C_G0345_v938.md#inputs) | Even degree at least twenty, signs, monicity, (1), equality at zero and the exact exceptional pair. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Existence and uniqueness for every word, (7)–(8), negative powers, constant and top terms, integrality and triangular coefficients. |
| [Finding](#finding) | [v938 limit statement](../../claims/Yin_C_G0345_v938.md#limits) | Simultaneous shrinking parameters, empirical root masses and locally uniform (5). |
| [Finding](#finding) | [v938 root count](../../claims/Yin_C_G0345_v938.md#proof) | Strict disk comparison, crossings, degree exhaustion, locations and simplicity of the quotient roots. |
| [Finding](#finding) | [v938 radial argument](../../claims/Yin_C_G0345_v938.md#radial) | Coincident zeros, both signs and the two orders in the bound (2). |
| [Finding](#finding) | [v938 potential](../../claims/Yin_C_G0345_v938.md#law) | Paired factors, boundary potential, discriminant truncation, uniqueness and compact uniformity for (5). |
| [Finding](#finding) | [v938 precedents](../../claims/Yin_C_G0345_v938.md#provenance) | Scope of the reflected transform and winding comparison only. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Consequence of a shrinking pair sequence for total logarithmic measure, for scope only. |
| [Finding](#finding) | [v938 existence](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous supply, its exact negation and limits on implications for the Task. |
| [Finding](#finding) | [v940 periodic interval](../../claims/Yin_C_G0345_v940.md#statement) | One extension on a fixed closed interval, both strict endpoints and constants independent of the input. |
| [Finding](#finding) | [v940 disk bounds](../../claims/Yin_C_G0345_v940.md#bounds) | Equations (3)–(7), exterior comparison, order of limits, uniform bounds on the boundary and decay near the negative endpoint. |
| [Finding](#finding) | [v940 endpoints](../../claims/Yin_C_G0345_v940.md#ends) | Fixed period, nonzero extremes, subsequential limits and (2) as used for extension. |
| [Finding](#finding) | [v940 interpolation](../../claims/Yin_C_G0345_v940.md#rates) | Logarithmic convexity, propagation, stationary radius and domains of coefficient projection. |
| [Finding](#finding) | [v940 initial block](../../claims/Yin_C_G0345_v940.md#start) | Savings (8)–(9) through zero and application to the nested intervals. |
| [Finding](#finding) | [v940 decomposition](../../claims/Yin_C_G0345_v940.md#split) | Cutoff correction, support, bounds and interior equalities in (10)–(11). |
| [Finding](#finding) | [v940 minima](../../claims/Yin_C_G0345_v940.md#comparison) | Endpoint cases of (12) and finite interpolation of the correction. |
| [Finding](#finding) | [v940 upper end](../../claims/Yin_C_G0345_v940.md#large-end) | Strict bound near the minimizing radius when the upper rate is greater. |
| [Finding](#finding) | [v940 lower end](../../claims/Yin_C_G0345_v940.md#small-end) | Full product in the remaining case, including equal rates and the limiting radii. |
| [Finding](#finding) | [v940 finite conclusion](../../claims/Yin_C_G0345_v940.md#uniform) | Increasing period caps, subsequences, sign propagation in each residue class and uniformity. |
| [Finding](#finding) | [v940 applicability](../../claims/Yin_C_G0345_v940.md#scope) | Source attribution, excluded endpoints and necessity only. |
| [Finding](#finding) | [v939 conventions](../../claims/Yin_C_G0345_v939.md#statement) | Two-sided extension and period sum in (1). |
| [Finding](#finding) | [v939 nested intervals](../../claims/Yin_C_G0345_v939.md#intervals) | General implication (2)–(3), both margins and sequence-dependent starting index for the centered application. |
| [Finding](#finding) | [v939 precedent](../../claims/Yin_C_G0345_v939.md#provenance) | Role of the fixed-arc comparison only. |
| [Finding](#finding) | [v939 global estimate](../../claims/Yin_C_G0345_v939.md#proof) | Only (4) from the compact limit in (2) for the general implication. |
| [Finding](#finding) | [v939 division](../../claims/Yin_C_G0345_v939.md#contours) | Offset signs, nonvanishing, uniform rectangle estimates and normalized tails in (7). |
| [Finding](#finding) | [v939 limit words](../../claims/Yin_C_G0345_v939.md#arc) | Gaussian normalization, Fourier signs, arbitrary centers and summable domination in (8)–(9). |
| [Finding](#finding) | [v939 finite memory](../../claims/Yin_C_G0345_v939.md#prediction) | Analytic continuation, compactness, reversal, period bound and zero frequency. |
| [Finding](#finding) | [v939 finite extension](../../claims/Yin_C_G0345_v939.md#finite) | Uniform occurrence and one translate through all centers. |
| [Finding](#finding) | [v939 scope limit](../../claims/Yin_C_G0345_v939.md#application) | Distinction between the positive-offset application and the centered saving needed by v940. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Match of the selected reconstruction and limiting argument to R1881 after the append. |
| [Finding](#finding) | [v939 decision](../../claims/Yin_C_G0345_v939.md#decision-periodic-block) | Match of the general implication to R1882, including the conditional centered hypothesis. |
| [Finding](#finding) | [v940 decision](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Match of (1) and (6) to R1883, including the compact-annulus qualification. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent evidence for the matching v938 reconstruction, roots, limiting law and source qualifications. |
| [Finding](#finding) | [R1882](Yin_R_G1882_v1.md#finding) | Independent evidence for the general interval implication of v939, its source checks and limits. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Independent evidence for the matching v940 disk and periodicity arguments, their dependencies and source scopes. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on the disk for the monomial and sign perturbation with multiplicities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized logarithmic circle mean and integrability of the two linear factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with value one at zero, including boundary zeros. |
| [Finding](#finding) | [Sha23 contours](../../literature/pdf/Sha23.pdf#page=46) | 14 May 2023 notes, Theorem 6.22 on the rectangles of holomorphy. |
| [Finding](#finding) | [Sha23 uniqueness](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16 and Corollary 7.18, pp. 69–70, isolated zeros and analytic continuation on connected domains. |
| [Finding](#finding) | [Sha23 maximum principle](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on connected disk and annulus interiors, with constants treated separately. |
| [Finding](#finding) | [Sha23 coefficients](../../literature/pdf/Sha23.pdf#page=97) | Full-circle normalization at the top of p. 97 only. |
| [Finding](#finding) | [McM25](../../literature/pdf/McM25.pdf#page=84) | Online edition linked above, printed pp. 83–84, Theorem 3.5 for annular attribution only. |
| [Finding](#finding) | [Ked24 angle](../literature/Ked24/Yin_U001.md#angle) | Scope of the angle issue, outside the local parametrization. |
| [Finding](#finding) | [Ked24 phase](../literature/Ked24/Yin_U001.md#phase) | Correct real-part zero levels for the comparison with the direct count. |
| [Finding](#finding) | [Ked26 equal indices](../literature/Ked26/Yin_U001.md#ked26-u001) | Algebraic specialization of (4.3) and (5.2) and the open-disk restriction. |
| [Finding](#finding) | [Ked26 phase](../literature/Ked26/Yin_U001.md#phase) | Dependence of the source proof on the angle and levels absent from the local proof. |
| [Finding](#finding) | [Ked26 display](../literature/Ked26/Yin_U001.md#specialization) | Independence of the Laurent reconstruction from the display after (5.7). |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Seed assumptions for comparison only. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank of rational affine observations compared with retaining the full quotient. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of that rank distinction only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion criteria for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full domain, total measure with multiplicity and leading coefficient, and both alternatives for comparison. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the complete arithmetic information, as context only. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Genuine integer construction and scope of factor separation only. |
