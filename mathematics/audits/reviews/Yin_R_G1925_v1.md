---
author: Yin
---

# Independent review of consecutive cuts of an integral weighted path in C917 v217

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T16:57 UTC I found the full [statement of C917 v217](../../claims/Yin_C_G0917_v217.md#statement) mathematically supported, including (1)–(11), both conditional sign estimates and all limiting consequences.
Only the final lower bound for \(\log N\) in terms of \(k\) uses v213.
The restrictions leave existence of the proposed lists open.

I reviewed for Sheng Yin as a separate agent outside proof development and repair, without collaborator dialogue.
Before inspecting v217 I verified the working file's SHA-256 as `4C6BE57DE524E5385F66365BCF7C61C5E17CF41CB0BA7C8964898187CCD06319`.
This finding covers that text before any decision append.
The assignment identified the Task, checks and the existence of independent support for v213 in R1921.
I read the rules, selected contracts and allocation, then the candidate, mathematical inputs and source conventions.
I formed my first findings before reading the dependency assessments and earlier review texts.
I then compared the actual findings and bindings and checked the additional attribution below.
There was no local mathematics erratum file at inspection.
The disputed end-cut estimate in v211 plays no role.

### Arithmetic and the cut distribution

Oddness gives \(N\ge8k+1\), and \(0<\delta\le1/4\).
The divisibilities and adjacent coprimalities in v209 apply to this same list without rescaling.
The first division uses \(q_1=1\).
For \(i\ge2\) the two previous recurrences reduce the numerator for \(G_{i+1}\) times \(q_{i-1}^2\) modulo \(q_i\) to
\[
 -(q_{i-2}q_{i+1}^2+q_{i-1}^2q_{i+2})G_{i-1},
\]
using \(xG_0=q_0G_1\) at \(i=2\).
This vanishes and the multiplier cancels, with modulus one automatic.
Reversal interchanges the summands and gives multiplier \(q_u\) for the suffix of length \(N+1-u\).
In particular both evaluations \(u,v\) in (9) are integers.
The final multiplier \(q_N=1\) and odd parity give monic integral \(H\).
The top term of \(z^{r-j}(z+1)^{2j}\) is \(z^{r+j}\) even at \(j=0\).
Thus the upper coefficients recover all \(r\) free coefficients integrally before specialization.
No claim of full recovery from just the evaluations or of irreducibility is needed.

Each gap requires its two cuts and no intervening cut, with the empty product for adjacent indices.
Telescoping \(h_{t+1}/h_t\) removes exactly one factor \(1+\delta\) when \(i<c<j\).
On one side the factors are \(d_i/h_{i+1}=h_{i+1}^{-1}-h_i^{-1}\) and \(d_jh_j=h_j-h_{j+1}\).
Exactly one gap crosses the uncut edge \(c\), and every other gap avoids both \(c,c+1\), including boundary gaps.
This gives the loss of at most one in the starred counts.

Disjoint transpositions supply one factor \(-w_i\) each, so independence restores each product of squared weights off \(c\).
The coefficient of \(w_c\) is the negative determinant with both endpoints deleted.
The remaining blocks involve disjoint edges, giving both identities in (7).
The recurrence returns to its initial pair after six steps at one and four at zero, with the stated values.
All differentiated expectations are finite sums of polynomials.

### Avoidance and signs

When avoidance has positive probability all conditioning events have positive probability.
Given \(S_{i-1}\), a cut at \(i\) still has probability \(d_i\), and a marked ending there is a subset of that event of conditional probability \(p_i\).
This gives \(d_i-p_i\) for a permissible starting cut, independently of the remaining cuts.
For fixed \(j\) the possible first marked gaps ending there are disjoint.
Division by \(\Pr(S_{j-1})\) introduces factors \(\Pr(S_{i-1})/\Pr(S_{j-1})\ge1\).
The total subtracted in the lower bound for \(\sum_j p_j\) is at most \(\sum_{i:d_i>0}p_i\), since the marked outgoing mass at \(i\) is at most \(d_i\).
Thus \(2\sum_j p_j\ge M\), proving (8) by the conditional product.
Zero avoidance is immediate, zero-probability starts are dispensable, and \(p_0=0\) and the certain final cut are allowed.
The gaps containing a fixed vertex partition the sample space, so removing such marks costs at most one in \(M\).

At one a zero factor occurs exactly at lengths \(2\bmod3\).
For \(Y_1\) every such gap outside the crossing gap still forces zero.
Hence \(|H(1)|\le(1+\delta)e^{-B_3^*/2}<2\).
In the nonzero case integrality gives \(s=\pm1\) and \(B_3^*\le2\log(1+\delta)\).
For either sign the error \(1-sX_1\) takes values \(0,1,2\) on \(s,0,-s\), respectively.
Equation (7) gives
\[
 A=-\delta s\,\mathbb E Y_1=-\delta s\,uv/(q_{c-1}q_{c+2}),\qquad
 0\le A\le\delta e^{-B_3^*/2}.
\]
Thus \(suv\le0\), strictly if any forbidden gap has positive probability.
Also \(1-\delta\le1-A\le\Pr(X_1=s)\le e^{-B_3/2}\), proving the second bound of (2).
The weighted errors are \(A+\delta(1+s\mathbb E Y_1)=\delta\) and, since \(Z_1=X_1+Y_1\), \((1+\delta)A+\delta(1+s\mathbb E Z_1)=2\delta\).
The signs in the deleted and additionally cut terms are therefore correct.

With no zero factor the sign exponent is \((N-n_1)/3\).
Even parity gives \(n_1\equiv N\pmod6\) and odd parity gives \(n_1\equiv N-3\pmod6\).
The lifted product acquires precisely \(\xi^N\) because the lengths sum to \(N\).
Conditioning on prescribed cuts of probability \(p>A\) leaves independent interval values.
Their means have product of sign \(s\) and magnitude at least \(1-A/p>0\) by nonnegativity of the error.
Each absolute mean is at most one and bounds its own correct-sign probability from below.
Multiplying gives simultaneous success with probability at least \(1-A/p\), without a factor for the number of intervals.

### Derivatives and parity

When \(H(1)=0\), division by \(T-1\) produces the factor \(z^2+z+1\) with the remaining power \(z^{r-1}\) clearing all negative exponents.
Positive connecting entries determine an eigenvector from its first coordinate.
Real symmetric diagonalization gives simplicity, so \(F'(1)=2H'(1)\ne0\) and \(|H'(1)|\ge1\).
Differentiation gives a sum over single vertex deletions by multilinearity in the diagonal entries.
For \(X,Y\) each remaining graph is a disjoint union of unit paths, so each summand has magnitude at most one at zero and at one.
For \(X'(1)\) the deletion can affect just the gap containing that vertex.
For \(Y'(1)\) the same reasoning applies to the starred marks on the \(N-2\) remaining vertices.
The bounds for \(\mathbb E|X'(1)|\) and \(\mathbb E|Y'(1)|\) are \(N e^{(1-B_3)/2}\) and \((N-2)e^{(1-B_3^*)/2}\), respectively.
Multiplication of the second by \(\delta\) and \(B_3\ge B_3^*\) give (4), including the factor two in the denominator.

At zero every remaining vertex must be paired with the opposite parity.
Removing \(c,c+1\) preserves the excess of one odd vertex.
Only odd deletions contribute, leaving \(r+1\) possible terms for \(X'\) and \(r\) for \(Y'\), as in (10).
For the original weights the deletion \(2l+1\) forces the two matchings in \(I_l\) with common sign \((-1)^r\).
The odd product telescopes to \(q_0q_{2l+1}/q_{2l}\) and the even product to \(q_{N+1}q_{2l+1}/q_{2l+2}\).
The corresponding empty products are one at \(l=0,r\) by \(q_1=q_N=1\).
The positive sum is integral because it equals \((-1)^r F'(0)=(-1)^r H(0)\).

The matching survives exactly when no edge in \(I_l\) is cut.
Its probability is at most \(e^{-L_l}\) after removing the factor \(1+\delta\) from \(a_l\) when present.
An odd \(c=2j-1\) occurs in \(r-j+1\) products and an even \(c=2j\) in \(j\), each at most \(r\).
This gives the numerator \(r+1+r\delta\) in (5).
The ordered cut parities start even and end odd, so \(m\) odd-to-even transitions give \(2m+1\) odd gaps.
The odd-to-even pairs have disjoint endpoints and each has an odd start before \(2l+1\) or an even end after it, including a start equal to the pivot in the latter case.
Thus \(m\) is bounded by the count of cuts in \(I_l\) for each fixed \(l\).
Taking expectations before minimizing proves all of (5).

### Combined estimates and limits

The expected gap count is \(1+D+\delta\).
Residues \(1,2,3,5\bmod6\) are covered by the two tests, with residue five counted twice, yielding (6).
Subtracting the unit in (5) leaves the error \(2\log(1/(1-\delta))\) besides \(2\min_l L_l\) when \(H(1)\ne0\).
In the zero case the extra two units are one from (4) and one from the crossing gap.
The integers \(|H(0)|,|H'(1)|\) where used are at least one.
Thus \(D-R\ge-1-\delta\) and \(D-R\le C\log N\) for an absolute \(C\), giving \(R/D\to1\) under \(D/\log N\to\infty\).

For fixed \(\epsilon>0\) and \(D\to\infty\), either proportion contradicts (2) eventually unless \(H(1)=0\).
In (4) use \(N+\delta(N-2)\le(1+\delta)N\).
The lower bounds for \(B_3^*\) are \(\epsilon D\) and \(\epsilon D-1\), respectively, giving the common prefactor \(2|H'(1)|/(1+\delta)\) and exponents \((\epsilon D-1)/2\) and \((\epsilon D-2)/2\).
The net loss in v213 (5) therefore gives the stated growth of \(\log N\) as \(k\to\infty\) in either case.

The argument leaves lengths \(0,4\bmod6\) and arbitrarily large \(N\) available.
Negating the v209 construction requires one \(K\ge8\) excluding every admissible list and edge at every odd \(N\) for all integers \(k\ge K\).
Even that exclusion would settle neither alternative for unrestricted integer polynomials.
This review makes no Claim or Task decision.

### Dependency evidence and source completeness

I matched the pre-decision texts of C917 v209, C917 v212 and C910 v16 to the hashes in R1917, R1920 and R1668.
I used v209 for exact division and simplicity, with its spectral bounds also entering v213.
The v212 identifications \(q_{2j+1}=D_j,\ q_{2j}=E_j\) include both ends, but that parametrization is optional and its weight window still requires checking.
C910 v16 supplies a rank comparison only.
Neither comparison is a premise of the gap bounds.

R1921 covers the path specialization (5) and the angular estimate it needs.
The current v213 text through its last substantive line with one final LF has SHA-256 `D1FF2C1812181E01BB373B2B7E0C706E5955F6BAC7C789C8010BD22D02D66618`, different from the pre-decision digest in R1921.
I checked the current reasoning needed for (5) against the explicit steps and scopes of R1921 without assuming byte identity.
At order one, the integral prime congruence and Fourier projection bound apply to the entire monic reciprocal polynomial.
The difference starting at zero equals \(c_1\), so \(|c_1|>\eta^{-1/2}\) already gives the required energy.
Otherwise the trace correction to the first derivative is \(O(\eta^{3/2})\).
The prime count at exponent \(0.9\) for every sufficiently large start gives at least a fixed multiple of \(1/(\eta L)\) disjoint short prime pairs in the selected interval.
On it the first derivative in v213 (9) is bounded above and below by positive multiples of \(1/L\), with the upper constant making each pair increment less than \(1/4\).
The congruence therefore forces a consecutive difference of magnitude at least a constant times \(1/L\) per pair.
Squaring and summing yields the exponent three in the energy bound.

For the path the phase ratio has shared imaginary part in numerator and denominator and is positive real when that part vanishes.
The last-coordinate resolvent residue is positive by the backward recurrence, so the crossings have positive derivative.
Counting from \(\pi/2\) includes the half-mass at angle zero and gives the stated phase bound with the truncated edge cost.
The two final pivots in v209 are each at most \(1+9/(20k)\), whose square is strictly below \(1+1/k\) for \(k\ge8\).
The resulting negative direction, comparison vector and strict compression bound give just one exterior root with \(\log(1+2/(5k))<\eta=\mu\le\log(1+\delta)\).
Thus \(L=\log k+O(1)\), and the cost is exactly \(D+2\delta\), with \(2\delta\le4/k\).
This verifies the needed specialization uniformly in \(N\).
No higher difference order or powered-direction estimate is required.

I used the existing source inspections for finite symmetric diagonalization and Rayleigh extrema in Bin22, the monic scalar recurrence in Miy22, total measure in Smy08 and Corollary 1.3 of GM26 at statement depth.
I found no unresolved mathematical premise and did not re-audit those external proofs.
The attribution to de Boor noted by R1921 is present in the v213 decision and bibliography.

For attribution I also checked Brouwer and Haemers, *Spectra of Graphs* (BH12), author manuscript of 1 February 2011, [Proposition 5.1.1(i), (vii) and (viii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91), printed pp. 81–82 (PDF 91–92), including the corresponding proof steps.
These give the edge deletion, derivative and matching formulas for ordinary tree adjacency, extending to forests by products.
This covers the unit components of \(X,Y\).
The weighted identities and probability estimates are derived locally.
The fixed candidate omits this attribution, which can be recorded on adoption without a mathematical repair.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v217.md#statement) | All hypotheses, boundary and internal gap laws, signed and vanishing cases, (1)–(6) and the uniform quantifiers. |
| [Finding](#finding) | [Full polynomial](../../claims/Yin_C_G0917_v217.md#proof) | Arithmetic in both directions along the path, coefficient recovery, cut expansion (7) and both periods. |
| [Finding](#finding) | [Avoidance](../../claims/Yin_C_G0917_v217.md#avoidance) | First marked gap, zero probabilities, deterministic endpoints, (8) and the fixed-vertex exception. |
| [Finding](#finding) | [Signs at one](../../claims/Yin_C_G0917_v217.md#signs) | Both bounds in (2), congruences (3), (9), both weighted errors, lifted values and simultaneous conditional signs. |
| [Finding](#finding) | [Simple root at one](../../claims/Yin_C_G0917_v217.md#derivative) | Cyclotomic division, simplicity, derivative factor, deletion counts and (4). |
| [Finding](#finding) | [Derivative at zero](../../claims/Yin_C_G0917_v217.md#parity) | Odd deletions, (10)–(11), endpoint telescoping, survival, both parities of \(c\), transition count and all of (5). |
| [Finding](#finding) | [Combined consequences](../../claims/Yin_C_G0917_v217.md#limits) | Both combined bounds, uniform error, ratio limit, two exponential estimates, specialization and exact negation. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G0917_v217.md#sources) | Logical inputs, optional parametrization, recurrence convention and local probability proof. |
| [Finding](#finding) | [Edge deletion and matchings](../../claims/Yin_C_G0917_v217.md#proof) | [BH12, Proposition 5.1.1(i), (viii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91), ordinary trees and component products only. |
| [Finding](#finding) | [Derivative attribution](../../claims/Yin_C_G0917_v217.md#derivative) | [BH12, Proposition 5.1.1(vii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=92), sum of vertex deletions for unit trees, also used at zero. |
| [Finding](#finding) | [Path hypotheses](../../claims/Yin_C_G0917_v209.md#statement) | Exact list, recurrence, squared weights, window, net loss and (1)–(6). |
| [Finding](#finding) | [Proposed construction](../../claims/Yin_C_G0917_v209.md#construction) | Unbounded integer parameter, unrestricted allowed lengths and negation. |
| [Finding](#finding) | [Exact division](../../claims/Yin_C_G0917_v209.md#proof) | Modular induction, initial case, leading term, parity and full recovery. |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_G0917_v209.md#transfer) | Simple eigenvalues and, for v213, compression, pivots, comparison vector and total measure. |
| [Finding](#finding) | [Path sources](../../claims/Yin_C_G0917_v209.md#scope) | Spectral and normalization conventions separated from unused moment inputs. |
| [Finding](#finding) | [Path assessment](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Selection of division, spectral argument and independent review. |
| [Finding](#finding) | [Path review](Yin_R_G1917_v1.md#finding) | Independent evidence on v209 (1)–(6), reversal, full coefficients and construction quantifiers. |
| [Finding](#finding) | [Net loss](../../claims/Yin_C_G0917_v213.md#paths) | Equation (5) with the same \(D\) for every sequence satisfying v209 (1)–(5) and \(k\to\infty\). |
| [Finding](#finding) | [Angular input](../../claims/Yin_C_G0917_v213.md#statement) | Equation (2) at order one for the full polynomial without corrections. |
| [Finding](#finding) | [Prime and Fourier inputs](../../claims/Yin_C_G0917_v213.md#congruence) | Trace congruence, projected pair correction and normalized first differences. |
| [Finding](#finding) | [Prime pairs](../../claims/Yin_C_G0917_v213.md#prime-blocks) | Uniform interval counts and first derivative estimates with \(l=1\). |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0917_v213.md#differences) | Distance to integers, consecutive increments and energy exponent at order one. |
| [Finding](#finding) | [Path phase](../../claims/Yin_C_G0917_v213.md#phase) | Positive weights, continuous argument, error and endpoint normalization. |
| [Finding](#finding) | [Path count](../../claims/Yin_C_G0917_v213.md#count) | Positive crossings, floor count, truncation and the conversion from (4) to (5). |
| [Finding](#finding) | [Angular sources](../../claims/Yin_C_G0917_v213.md#scope) | Scope of the source inputs and comparison with earlier work. |
| [Finding](#finding) | [Angular assessment](../../claims/Yin_C_G0917_v213.md#decision-weighted-discrepancy) | Adopted path estimate, R1921 and the added divided-difference attribution. |
| [Finding](#finding) | [Angular review](Yin_R_G1921_v1.md#finding) | Independent coverage for the order-one argument and path specialization compared with the current proof at the indicated scope. |
| [Finding](#finding) | [Alternative parameters](../../claims/Yin_C_G0917_v212.md#statement) | Equations (2)–(4) for the same integer list, with the window imposed separately. |
| [Finding](#finding) | [Determinant recovery](../../claims/Yin_C_G0917_v212.md#proof) | Both parity lists and last moment as a comparison. |
| [Finding](#finding) | [Parameter correspondence](../../claims/Yin_C_G0917_v212.md#integrality) | Divisibilities and adjacent gcd tests for the optional determinant description. |
| [Finding](#finding) | [Parameter assessment](../../claims/Yin_C_G0917_v212.md#decision-hankel-parametrization) | Selection of the two maps only. |
| [Finding](#finding) | [Parameter review](Yin_R_G1920_v1.md#finding) | Independent evidence on those maps and the two endpoint indices. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Scope of deficient-rank perturbations and of full identification. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension \(r\) of the monic reciprocal variation space. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular change of coordinates with the added shift by two checked directly. |
| [Finding](#finding) | [Rank assessment](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Comparison only, without invoking perturbations of this path. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Independent evidence on the reciprocal coefficient space and triangular recovery. |
| [Finding](#finding) | [Earlier tree attribution](../../claims/Yin_C_G0917_v215.md#cubic) | BH12 for ordinary adjacency and matching signs only, excluding the endpoint estimate. |
| [Finding](#finding) | [Earlier source check](Yin_R_G1922_v1.md#finding) | BH12 manuscript identity and prior scope for part (viii) only. |
| [Finding](#finding) | [Spectral facts](../literature/Bin22/Yin_U001.md#bin22-u001) | Section 1, p. 1 for diagonalization and Section 2, pp. 3–4 for the v209 extrema. |
| [Finding](#finding) | [Recurrence](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Monic scalar Chebyshev initial values and normalization only. |
| [Finding](#finding) | [Recurrence locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published Section 2.1, p. 5. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicity and natural logarithm without degree normalization. |
| [Finding](#finding) | [Prime count](../literature/GM26/Yin_U001.md#prime-count) | Corollary 1.3 with exponent \(0.90\) at every sufficiently large real start, via the source unit. |
| [Finding](#finding) | [Prime source edition](../literature/GM26/readme.md#edition) | Preprint v2, pp. 2–3, as identified in the retained source record. |
| [Finding](#finding) | [Interpolation convention](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Distinct-node product formula for the first divided difference only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adoption of the common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation and scope of the path investigation. |
| [Finding](#finding) | [Path strategy](../../strategies/Yin_S_G0021.md#construction) | Relevance of the simultaneous list and weight conditions only. |
| [Finding](#finding) | [Loss strategy](../../strategies/Yin_S_G0021.md#loss) | Scope of growing loss and separation from the earlier endpoint issue. |
