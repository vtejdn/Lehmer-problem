---
author: Yin
---

# Strict Pick interpolation of a reciprocal factor under circular heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:06 UTC I found the full statement and argument of [C917 v205](../../claims/Yin_C_G0917_v205.md#statement) supported for fixed \(P,Q,t\) and fixed interpolation data.
The construction gives (3) at precisely \(s=t/N\) for every sufficiently large even \(N\), including neutral targets whose inverse images are unmatched roots of \(P\).
The conclusion \(m(R_N)=0\) uses exhaustive matching or the strict extension in (4).
I found no blocking mathematical or source issue.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I verified SHA-256 `6DC8C705EECFEA6D740BFBE49AF6D8DE246A7F517310E53547A7C416D36FB1B8` before inspecting the candidate.
I reviewed the entire working file as it stood before any assessment append, comprising 35,716 bytes and 600 lines.
The assignment and the required allocation flagged the degree qualification concerning v202 in advance.
I read the governing rules and Task context, examined v205, the mathematical inputs and source evidence, and formed my findings on v205 before opening earlier project reviews or consulting the dependency assessments.
I then compared the applicable decisions, findings and bindings with the precise uses below.
There was no local `mathematics/erratum.md` or relevant pending source issue.
This review makes no Claim or Task decision.

### Interpolation data and the larger disk

The constant terms exclude zero as a polynomial root.
The symmetry in (1) fixes the real lifts, and distinctness prevents a conjugate pair from using one real source.
The positive diagonal in (2) forces positive real parts, so the Cayley values lie in the open disk.
The transpose of McC03 (2) is the congruence by the diagonal entries \(2/(1+h_i)\) in the claim.
Strict positivity survives the simultaneous perturbation of nodes and values, also for the enlarged finite list when (4) is used.
The node zero still has value one.

With the first variable linear, subtracting \(v_0\) in both slots subtracts exactly \((h_i'+\overline{h_j'})/2\) from the Gram entry.
The result is the original entry times \(r^2p_i\bar p_j\).
Hence the lists \(rp_i v_i\) and \(v_i-v_0\) have the same linear relations, including the zero vector at index zero, and their spans have equal codimension.
The isometry extends to a unitary \(U\), and \(\|rp_iU\|<1\) gives the inverse of \(I-rp_iU\).
The squared projection norms of \(v_0\) sum to one, and \(2/(1-rp_i\zeta)-1=K_{r\zeta}(p_i)\).
Conjugate averaging preserves the data before restoring the scale and the constant.
This proves (5) with a common \(r<1\) and a positive lower bound \(\delta\) throughout \(|w|<1/r\).
For the converse, constant Fourier coefficients at \(\rho<1\) give the displayed integral by absolute convergence.
The degree-zero through degree-\((q-1)\) terms for \(q\) distinct nodes already give a positive definite Vandermonde Gram matrix.
The lower bound by \(c\) times that matrix survives the entrywise limit, with no boundary regularity assumed for \(H_*\).

The floors preserve conjugation and leave \(N-m_N\ge\delta N\).
Each discrepancy in (6) has magnitude below one and the list is fixed.
In v193 the simple-root identity cancels exterior pairs and gives \(-Y'\ge1+(N-1)Y\) on positive simple intervals for \(Y=\cosh m_s-1\).
The discriminant has nonzero constant term in \(e^{-s}\) and continuity joins the intervals across the finitely many collisions.
A positive component cannot start at zero.
Thus the initial multiple root at \(-1\) is allowed, and \(\Lambda_N\) has measure one in the multiplicative convention.

Both inputs to Pri08 have degree \(N\).
The zero roots of \(T_N\) contribute one and the others have modulus one.
The unsigned multipliers of \(\Lambda_N\) are \(e^{-uj(N-j)/N}\), with no condition that the constant of \(T_N\) be nonzero.
Symmetry sends its coefficient at \(N-j\) to \(r^{-j}[Z^j]A_N\) times that multiplier.
The heated reversal is monic of multiplicative measure at most one, so each nonzero root has modulus at most one.
Since \(B_N(u,0)=1\), reversal excludes all its zeros from \(|z|<1/r\).
The logarithmic derivative of its factors gives (7), with uniform derivative bounds on \(|z|\le R<1/r\) from \(1-rR>0\).

### The inverse and both first corrections

On \(|W|=R>|z|\) inside the larger disk, \(|ze^{-uH(W)}|\le |z|e^{-u\delta}<R\).
Rouché counts one zero with multiplicity and every possible solution in the larger disk lies within this circle.
Thus \(\Delta\) is nonzero, including at \(u=0\) and \(z=0\).
The local implicit solutions agree by uniqueness, so compactness bounds \(1/\Delta\) uniformly on every indicated closed subdisk for \(0\le u\le t\).
Differentiation gives (9), with nonzero spatial derivative.
The identity \(z=w e^{uH(w)}\) gives injectivity in \(z\), and uniqueness gives conjugation symmetry and the matched values.
Along \(Z(v)\) the modulus never exceeds the endpoint modulus and the inverse stays equal to \(w\).
Applying \(\Delta_v^{-1}D_w\) to \(DH/\Delta_v\) gives the third power of \(\Delta_v\) in (10).

The coefficient generator is \(D^2/N-D\).
In the equation for \(q=D\log B_N\) the quadratic term contributes \(2qDq/N\), giving the sign and factor of (11).
The logarithm is well defined by (7) and normalization at zero.
Subtracting the inviscid equation along \(Z(v)\) leaves coefficient \(DG_N\) on \(Y_N\) and forcing \(D^2G_N/N\).
The integrating factor and its inverse are bounded on the full time interval and (6) gives initial value \(E_N(w)/N\).
This gives \(O(N^{-1})\) on every such subdisk.
Cauchy's estimate with any fixed positive margin to a larger subdisk gives the same order through two spatial derivatives.
Thus replacing the coefficient and forcing numerator in the equation for \(NY_N\) costs \(O(N^{-1})\).
The integrating factor is now \(\Delta_v\), and the main integral is \(D^2H(w)\,u/\Delta_u\).
Division by \(\Delta_u\) gives both terms in (12), including \(E_N(w)/\Delta_u\), with error \(O(N^{-2})\) for \(G_N\).
The same disk margins control fixed derivatives of this holomorphic remainder.

The index shift in (14) contributes \(2tjl/N\) to the exponent at index \(l\) of \(A_N\).
The integration path of length \(2tj/N\) in logarithmic radius stays in a larger compact subdisk for fixed \(j\).
The quadratic contribution to the logarithm is \(-t^2j^2DG_N/N\), and the integrated remainder is \(O(N(2tj/N)^3)\).
Combining with the prefactor gives \(w_z^j\) and the correction \(t(j^2/\Delta_z-jc_N)/N\), since \(1-tDG=1/\Delta_z\).
This includes the constant monomial and extends to zero without division by \(z\).
Finite summation proves (13) uniformly for bounded coefficients at fixed degree, including the derivative estimates on smaller disks.

### Reflection and a single real solution

Reality permits the conjugate permutation in the denominator of (15).
The squared-modulus identity bounds the unshifted ratio by one and the shift adds at most \(r(e^{2tj/N}-1)/(1-r)=O(N^{-1})\) per factor.
Their product stays bounded, and the remaining power is at least \(\delta N-j\).
Even after multiplication by \(N\) this gives exponential decay at every fixed interior target, with reversal defined polynomially at zero.
It gives no such decay on the circle.
Reciprocity of \(P\) supplies the full exponent \(N\) in (16), and the symmetric heat coefficients preserve that reversal even if coefficient intervals overlap.

The centered reciprocal expression at either real unit point is even in the local parameter, so squarefreeness excludes both points from \(Q\).
All samples \(w_z\) are distinct, nonzero and strictly interior, including those from unit targets.
Conjugation and injectivity give the asserted real nodes.
The interior row uses both summands.
At a unit target in \(\mathcal I\) the forward summand vanishes and reality kills its reflection.
At a target in \(\mathcal J\) the centered forward value is \(i\,\operatorname{sgn}(\Im z)|B_N(z)|\), purely imaginary with compatible conjugate data.
This proves all the desired zero equations by (17), inversion and reality.

At \(p=w_z\) with \(P(p)=0\), the cross term of \(D^2(PF)\) is \(2p^2P'(p)F'(p)\).
The value terms from (13) give precisely \(\beta_{N,z}\) in (19), including the negative sign on \(tc_NpP'\).
After scaling, the error is \(O(N^{-1})\) also at a neutral collision, where the imposed row uses just the forward value.
Simplicity in the open disk gives fixed \(\alpha_z\ne0\) even at negative real sources.
The \(\beta_{N,z}\) are uniformly bounded and need not converge.

Counting conjugate members separately gives \(m+1\) real coordinates including zero, also for an empty \(\mathcal J\).
The ordinary interpolation kernel requires \(m+1\) zeros with multiplicity in degree at most \(m\).
Conjugation gives the real inverse on compatible data.
For the principal rows the only divisions are by fixed nonzero \(\alpha_z\) and \(P(w_z)\) on their respective sets.
Subtracting the bounded multiple of the prescribed value at each derivative node therefore gives a uniformly bounded family of inverses.
On each fixed degree space the monomial estimates give \(\|\mathcal A_N-\mathcal A_N^0\|=O(N^{-1})\).

In (20) every real node requires value one after exponentiation.
At nonreal pairs one can choose opposite arguments even for negative real logarithm inputs.
The moduli of those inputs are fixed and positive, so \(J_N,J_N'\) are uniformly bounded on the closed disk and \(|\exp J_N|\) has a common positive lower bound.
The exponential has the requested derivatives because \(J_N\) vanishes at those nodes.
The Taylor tails for values and derivatives tend uniformly to zero, and correction by the principal inverse costs a uniformly vanishing amount in disk norm.
Fixing the truncation then fixes \(M\) and gives bounded coefficients with the lower bound \(c_0/2\).
Composition of the exact restriction in degree \(m\) with the principal inverse is \(I+O(N^{-1})\).
Its inverse stays bounded, so the residual in degree \(M\) costs \(O(N^{-1})\) in coefficients and in disk norm.
This preserves \(c_0/4\) and gives (21) without passing to a subsequence of phases or rounding errors.

### Padding, limit and unmatched roots

Eventually \(d+M<\delta N\), so \(A_NF_N\) has degree less than \(n=N-d\), constant one and no zeros in the closed disk.
This gives the monic reciprocal padding and the power \(n-l_N\) in (22).
Each disk factor contributes the positive Poisson derivative of integral \(2\pi\), with the conjugate permutation justified by reality.
The phase has positive derivative and total change \(2\pi n\).
Counting a half-open turn gives \(n\) simple crossings of \(-1\), hence all padding roots.
Squarefreeness now yields divisibility and the extreme coefficients give a real monic quotient.

On any arc the counting discrepancy is at most two and the \(F_N\) factors contribute at most \(2\pi M\) in argument.
Dividing by \(n\) leaves the constant weight \(\delta\) and the weights \(a_\ell\) on the kernels with parameters \(\lambda_\ell\).
This gives weak convergence by arc approximation.
Analyticity beyond the circle and \(H(0)=1\) give mass one and the positive-index Fourier coefficients of \(\Re H\) equal to half the corresponding coefficients of \(H\).
This verifies the conjugation and normalization in (23) and its transform.

The complementary-factor argument uses exhaustive matching or the strict extension at all remaining interior roots.
Indeed \(w_z\) lies strictly inside for \(|z|\le1\), and (4) places every unmatched image strictly outside.
Thus \(P(w_z)\) has just the \(k\) simple interior zeros and a positive minimum modulus on the circle.
By (21) this gives a uniform boundary lower bound for the comparison product in (13).
Rouché applies to \(L_N\), and the nonvanishing of \(B_N\) transfers the count to \(b\).
The derivative bound for \(L_N\) and its boundary lower bound give \(DL_N/L_N=O(1)\) there.
The argument of \(b\) changes by \(2\pi k\), while (7) gives \(\phi_N'\ge N\delta-O(1)>0\).
The \(N-2k\) distinct unit crossings together with the \(2k\) prescribed off-circle roots exhaust the degree.
This proves the zero logarithmic measure conclusion, including the monic constant convention.
A neutral image of an unmatched root in the general construction does not justify this extra count.

### Sources, earlier reviews and arithmetic scope

I accepted the de Bruijn–Springer inequality at statement scope from the Pri08 reading in L461 and the disk comparison with multiplicities from Sha23-U001.
I also checked Sha23, Theorem 6.30 on p. 53, directly for the derivative estimates.
I reused the Smy08 root product, Mat96 divided derivatives of orders zero and one and the GMR18 boundary formula at their recorded scopes.
The local multiplicity count and logarithmic differentiation suffice for the last two calculations.
No source result about powered algebraic numbers enters them.

I checked the cited pages of McC03, Kab25 and Zho15 directly for comparison.
McC03 uses the opposite order of conjugation.
Kab25 at time \(-2t/N\) gives the centered exponent \(t(j-N/2)^2/N\), from which subtracting \(tN/4\) gives the required exponent.
Zho15 uses \(\xi\) in the kernel, so conjugating the symmetric measure in (23) and taking source time \(2t\) gives \(w e^{tH(w)}\) in the non-Haar case.
The constant transform case follows directly.
No external convergence or subordination result is required and I did not re-audit the original source proofs.

The reviewed prefixes for v193, v195, v199 and C910 v16, and the full v202 file, matched the digests in the respective earlier findings.
For v197 the R1904 digest is recovered by reverting only the line 321 locator from `#cayley` to `#proof` in memory.
That locator lies outside the interpolation comparison.
I used R1897 for the unchanged kernel and factor interfaces and checked the application to \(T_N\) directly.
The other reviews concern comparisons or definitions.
Equation (11) has the transport and second derivative terms of v195 without its angular error.
Setting \(A_N=1\) gives the fixed-time specialization of v197 (8), and v199 supplies the earlier single-pair comparison.
The comparison with v202 (1) is for \(N\to\infty\) only.
R1910's repeated-degree objection concerns v202 (4), whose degree quantifier is explicit in the separate v206.
Neither version supplies a premise of (3).

For fixed padding, multiplication is injective by cancellation and the heat diagonal is invertible.
Their composition retains every coefficient in degree at most \(d\), hence all \(d/2\) reciprocal perturbation coordinates.
No recovery from \(Q\) alone follows.
For an eligible record \(P\), suppose the integral target \(Q\) in (3) has degree \(e>d\).
Its exterior root guarantees \(m(Q)>0\).
With the identity kernel and \(Ns=t\ge m(P)^{1/3}\log(e/d)/20\), (3) gives precisely the variable-padding witness.
The padding can be real, the degree threshold depends on the fixed data, and existence of suitable integer targets and lifts for all records remains open.

Failure of strict Pick interpolation for given data would not exclude all witnesses.
Negating the variable-padding assertion requires one nonterminal record with \(0<m(P)\le1/4\) excluding every positive-measure monic integral divisor of degree \(e\) for every even \(N\), every integer \(d<e\le N\), every allowed padding and kernel and every time meeting the cost for \(e\).
Even this exclusion would give no sequence of positive total logarithmic measures tending to zero.
Neither alternative of the unrestricted Task is resolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v205.md#statement) | The entire theorem, fixed real reciprocal inputs, multiplicities, operators, measure, exact time and quantifiers in (1)–(4). |
| [Finding](#finding) | [Pick data](../../claims/Yin_C_G0917_v205.md#pick-data) | Matching, lifts, conjugation, normalized point, strict matrix, both conclusions and all unmatched roots. |
| [Finding](#finding) | [Finite representation](../../claims/Yin_C_G0917_v205.md#proof) | Cayley congruence, strict perturbation, Gram isometry, unitary extension, positive weights, conjugation and converse. |
| [Finding](#finding) | [Rounded product](../../claims/Yin_C_G0917_v205.md#base) | Floors, degree reserve, (6), reversed polynomial, kernel inequality, disk exclusion and (7). |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0917_v205.md#inverse) | Existence, multiplicity, uniform nonvanishing, injectivity, derivatives, characteristics and (8)–(10). |
| [Finding](#finding) | [First correction](../../claims/Yin_C_G0917_v205.md#correction) | Exact evolution (11), derivative estimates, rounding contribution and uniform remainder in (12). |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_G0917_v205.md#multipliers) | Shift (14), integrated logarithm, (13) and spatial derivatives in fixed degree. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v205.md#reflection) | Product estimate (15), decay range, reversal, reality and the exact boundary identity (16)–(17). |
| [Finding](#finding) | [Equations](../../claims/Yin_C_G0917_v205.md#equations) | All sample types, neutral collisions, real symmetry, phases, scaling and the two coefficients in (18)–(19). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v205.md#interpolation) | Real dimensions, both varying maps, logarithms, exponential approximation, corrections and uniform lower bound (20)–(21). |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0917_v205.md#padding) | Degree, simple roots, divisibility, arc counts, weak convergence and transform (22)–(23). |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0917_v205.md#complement) | Both sufficient hypotheses, strict disk count, phase derivative, total winding and zero logarithmic measure. |
| [Finding](#finding) | [Source comparisons](../../claims/Yin_C_G0917_v205.md#sources) | External conventions and earlier project formulas, with the indicated limits of reliance. |
| [Finding](#finding) | [Integer factor](../../claims/Yin_C_G0917_v205.md#limits) | Full coefficient observation, the conditional witness, cost, exact negation and unrestricted scope. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and scope of resumption only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two completion alternatives, for scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 instructions on complete arithmetic observation, multiple pairs and increasing degree. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, leading coefficient, multiplicities, zero roots and constants. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0917_v193.md#statement) | Strict degree drop and nonterminal record definition. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Unsigned convolution, identity kernel, time in (2) and preservation in (4). |
| [Finding](#finding) | [Heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Simple-root evolution, continuation through collisions and preservation from the multiple root at minus one. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Unsigned multipliers and real quotient scope, with the zero constant of the new input checked separately. |
| [Finding](#finding) | [Factor condition](../../claims/Yin_C_G0917_v193.md#condition) | Both padding choices, degree and scaled time in (C). |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v193.md#remaining) | All allowed data and divisors at one eligible record. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Author-hosted chapter, printed pp. 255–256, (1.1) and Theorem 1.1 at statement scope. |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md) | Sources and scope, lines 14–21, precise reading and proof limits. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | General unsigned inequality for degree-N inputs before the signed conversion. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, multiplicities, holomorphic neighborhoods and both strict boundary comparisons. |
| [Finding](#finding) | [Derivative estimates](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 in the May 2023 notes, with fixed disk margins for (12) and (13). |
| [Finding](#finding) | [Confluent evaluation](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pp. 416–417, Lemma 4, factorial normalization for multiplicities one and two only. |
| [Finding](#finding) | [Mat96 qualification](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | The separate torsion objection to Theorem 2 is outside this use. |
| [Finding](#finding) | [Circle derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | arXiv:1512.05444v2, p. 14, (7.2)–(7.3), boundary logarithmic derivative and conjugates. |
| [Finding](#finding) | [Pick criterion](../../literature/pdf/McC03.pdf#page=1) | McCarthy, printed p. 36, Theorem 1 and (2) for distinct disk nodes and interior values. |
| [Finding](#finding) | [Rescaling](../../literature/pdf/McC03.pdf#page=2) | Printed pp. 36–37, perturbing strict data for comparison only. |
| [Finding](#finding) | [Heat convention](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | arXiv:2203.05533v3, section 2.5.2, centered frequency and (2.17). |
| [Finding](#finding) | [Heat multiplier](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | (2.18)–(2.19) and the displayed polynomial following them, time and scalar only. |
| [Finding](#finding) | [Transform](../../literature/pdf/Zho15--arxiv-v3.pdf#page=3) | arXiv:1211.3160v3, Lemma 2.2, (2.2), non-Haar hypothesis, conjugation and time. |
| [Finding](#finding) | [Inverse comparison](../../literature/pdf/Zho15--arxiv-v3.pdf#page=4) | Definition of the map and Proposition 2.3, disk inverse convention only. |
| [Finding](#finding) | [Perturbation setting](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and scope of the comparison. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_G0910_v16.md#observations) | Rational dimension and rank on the indicated space, with real injectivity checked directly. |
| [Finding](#finding) | [Time convention](../../claims/Yin_C_G0917_v195.md#statement) | Ambient degree and time convention for the angular comparison. |
| [Finding](#finding) | [Angular equation](../../claims/Yin_C_G0917_v195.md#angular) | Equation (7), transport and second derivative terms only. |
| [Finding](#finding) | [Two intervals](../../claims/Yin_C_G0917_v197.md#statement) | Fixed squarefree setting and common radial displacement. |
| [Finding](#finding) | [Two-interval operator](../../claims/Yin_C_G0917_v197.md#split) | Fixed-degree multipliers and reversal in (7). |
| [Finding](#finding) | [Earlier rows](../../claims/Yin_C_G0917_v197.md#jets) | Fixed-time specialization of (8) and the neutral collision rows. |
| [Finding](#finding) | [Earlier correction](../../claims/Yin_C_G0917_v197.md#exact) | Exponential interpolation and bounded corrections for comparison. |
| [Finding](#finding) | [Earlier winding](../../claims/Yin_C_G0917_v197.md#complement) | Phase count and its additional hypotheses. |
| [Finding](#finding) | [Single pair](../../claims/Yin_C_G0917_v199.md#statement) | Positive exterior pair and single Poisson kernel. |
| [Finding](#finding) | [Single-pair rows](../../claims/Yin_C_G0917_v199.md#interpolation) | Earlier phase and derivative data in (17)–(18). |
| [Finding](#finding) | [Single-pair approximation](../../claims/Yin_C_G0917_v199.md#zero-free) | Exponential approximation and two corrections. |
| [Finding](#finding) | [Single-pair padding](../../claims/Yin_C_G0917_v199.md#padding) | Boundary phase, simple crossings and limiting density. |
| [Finding](#finding) | [Degree limit](../../claims/Yin_C_G0917_v202.md#statement) | Transform and interior sample in (1) only as ambient degree tends to infinity. |
| [Finding](#finding) | [Earlier wording](../../claims/Yin_C_G0917_v202.md#time) | Scope of the degree ambiguity in (4), excluded from reliance. |
| [Finding](#finding) | [Separate formulation](../../claims/Yin_C_G0917_v206.md#statement) | Unchanged transform convention in (1) only. |
| [Finding](#finding) | [Degree clarification](../../claims/Yin_C_G0917_v206.md#time) | Explicit condition that the degree tends to infinity in (4) only, without a proof review of v206. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent v193 coverage of kernel preservation, Pri08 normalization, (C) and its negations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 coverage of the perturbation space and rank definition. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent v195 coverage of the signs and normalization in (7). |
| [Finding](#finding) | [R1904](Yin_R_G1904_v1.md#finding) | Independent v197 coverage of jets, interpolation and winding, with the isolated locator change checked. |
| [Finding](#finding) | [R1905](Yin_R_G1905_v1.md#finding) | Independent v199 coverage of the single-pair rows, corrections and circle count. |
| [Finding](#finding) | [R1910](Yin_R_G1910_v1.md#finding) | Independent v202 coverage of (1) and the separate degree qualification on (4). |
