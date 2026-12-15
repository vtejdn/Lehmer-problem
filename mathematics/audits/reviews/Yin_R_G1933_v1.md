---
author: Yin
---

# Independent review of the cost of separating the trace variable

<a id="finding"></a>
## Whole-proof finding on C934 v2

At 2026-12-15T17:37 UTC I found the full statement and argument of [C934 v2](../../claims/Yin_C_G0934_v2.md#statement) supported, including (1)–(4) and the limits on transfer.
I verified the working file's SHA-256 `59BA377E86BA48C4676E21391C05FDCAE611BD5AB78DD2445F64118D156E8F13` before reading it.
This finding covers lines 1–310 before any assessment append.

I worked for Sheng Yin as a separate reviewing agent outside proof development and repair, without collaborator dialogue.
I received the task scope, fixed input and requested checks, read the governing rules and contracts and formed my first findings from v2 before consulting prior findings.
I then compared the source units, cited context, applicable review evidence and local editions identified below.
I found no local erratum affecting these inputs.
No result of v1 enters the proof.

### Cancellation, integration and the two levels

At \(z=t^N\) the identity \(t^Ny_N=1+t^{2N}\) cancels the entire scalar part, giving the factor \((-t^N)^n\).
Clearing Laurent powers costs zero on the circle, and the absolute leading coefficient of the resulting nonzero integer polynomial is at least one.
Thus \(\mu\ge0\), including constants.
On the circle the inversion and transpose condition gives a Hermitian matrix.
The two subspaces in the comparison have dimensions summing to \(n+1\), so their common unit vector gives the ordered eigenvalue bound in both directions, including at ties.

The constant term in \(z\) is one, and the logarithm of the modulus is integrable on the product torus.
Thus the iterated integral in (5) is legitimate.
Each monic reciprocal quadratic contributes the logarithm of the maximum root modulus.
This contribution vanishes for \(-2\le s\le2\), including the double roots at the endpoints.
Off the finite zero set of \(\det H\) the eigenvalue logarithms sum to its log modulus.
Their bounded positive parts and integrable sum imply integrability of every negative part.
In (6) the strict indicator vanishes at \(\lvert\lambda\rvert=1/2\), and \(-\log 2+\log 8=\log 4\) suffices for \(1/2<\lvert\lambda\rvert\le4\).
For \(\lvert\lambda\rvert>4\) the larger root modulus exceeds \(\lvert\lambda\rvert/4\) even for the opposing shift.
This yields (7) with the full term \(n\log 2\).

### Crossings and period endpoints

Modulo two each threshold determinant is one, so no eigenvalue can persist at either threshold on an arc.
Multiplication by \(t^{nD}\) gives a polynomial of degree at most \(2nD\) without changing any order on the circle.
At a circle zero, a constant kernel basis completed to an invertible matrix gives one vanishing column per kernel dimension.
The local order is therefore at least the nullity, which bounds the absolute change in count even for simultaneous crossings.
The right limits remove isolated tangencies without altering the integrals.
The seam counts once and has no jump since \(Q_\sigma(1)\) is odd.
This proves (8) separately for each sign, including \(D=0\).

On a half-open period a jump at the left endpoint has already taken effect and the value at the right endpoint is excluded.
Interior variation alone bounds oscillation, including when a threshold falls exactly on the grid.
Each sign occupies length \(p/N\) there, so replacing its count by the infimum costs at most \(p v_{\sigma,\ell}/N\) relative to \(p\) times the period integral.
The two sets are disjoint and the matched absolute spectral value exceeds \(9/4\) almost everywhere for counted indices.
Summing the two bounds \(V_\sigma\le2nD\) gives the loss \(4pcnD/N\) in (9).
Combining (7) and (9) gives
\[
 (\log 8+pc)L\ge pc\bigl(\mu+n\log 2-4nD\log 8/N\bigr).
\]
No positivity of the parentheses is required.
For \(N\ge24D\) the loss inside them is at most \(n\log 2/2\), giving a positive lower bound uniform even in the matrix size.

### All delays and the cost comparison

For \(H_P\) the negative determinant sign survives specialization and inversion preserves the integral, giving exactly \(2m(P)\).
The lowest exponent is at least \(2N-\deg P\), so the stated clearing factor suffices even with zero roots.
The entry retains every coefficient, including the leading scalar.
The product alone can lose a monomial factor, but for monic reciprocal inputs of prescribed degree \(2d\) it gives \(P^2\) after multiplication by \(t^{2d}\), with a unique monic square root.
This verifies the [15 December observation requirement](../../strategies/Yin_S_G0001.md#adaptive-allocation) directly.

The two shifted eigenvalues have maximum absolute value \(\lvert y\rvert+\lvert P\rvert\), so their total contribution dominates \(h\).
Even at \(h=0\), \(2\cosh h\) bounds that maximum from above.
The factorization of \(w\) gives minimum \(1/12\), and \(y^2/2\le\lvert y\rvert\) gives the required majorization.
The twelve terms in the geometric sum are each at least one, proving \(\lvert P\rvert\le w e^{12h}\).
The factor \(1-\tfrac23t^{2N}\) has value one at zero and all roots of modulus \((3/2)^{1/(2N)}>1\).
Hence the mean of \(\log w\) is \(\log(3/4)\).
The possible zeros of \(P\) do not obstruct integration, and (3) follows for every nonzero integer input and every \(N\ge1\).

In (4) the factor \(2-t\) contributes \(\log 2\) and the repeated boundary root contributes zero.
The arc of length \(1/3\) gives \(\lvert P_k\rvert\ge3^{k/2}\), and \(g(s)\ge\log(s/2)\) for \(s>0\) gives the claimed lower bound and its weaker variant.
For any \(C,R>0\), all sufficiently large \(k\) satisfy both \(N_k/\deg P_k=(k^2+1)/(k+1)>R\) and \(m(F_{N_k,P_k})>C\,m(F_{N_k,P_k}(t^{N_k},t))\).
The specialized log measure stays at \(2\log 2\).

### Transfer and source scope

For a fixed \(Q\ne0\) the relations are the multiples of \((1,-N)\), giving minimum nonzero sup norm \(N\).
The positive exponential limit ensures eventual nonzero specializations and permits taking logarithms.
The varying determinant falls outside this quantifier, as \(P=1\) already shows.
Given the hypothesized independent gap, a positive output tending to zero on a subsequence of every hypothetical shrinking input sequence would rule out such inputs.
In particular \(0<m(\mathcal F_{A_j})\le m(\text{specialization})+\varepsilon_j\le C m(P_{i_j})+\varepsilon_j\) suffices for fixed \(0<C<\infty\) along the subsequence and \(\varepsilon_j\to0\).
Equation (3) excludes every choice of delays for this representation, and (2) excludes the stated general shifts with nonzero determinant of \(H\) and \(N\ge24D\).
Neither exclusion settles other representations or either alternative of the unrestricted contract.

I accept the integral and Jensen inputs at the scopes below.
The normalized-height issue in Den09, the resultant issue in Smy08 and the malformed general display in Hay59 do not enter these uses.
I checked the centered formula in Hay59 and the fixed-polynomial statement in Den09 directly.
I used the recorded matrix and quadratic source checks for identification and checked the local deductions independently.
I found no unresolved mathematical premise.
I did not audit Lawton's original proof or certify a proof-assistant formalization.
Den09 p. 24 identifies Wayne M. Lawton's 1983 paper in *Journal of Number Theory* 16, 356–362.
I found no separate entry for it in the project bibliography.
This registration matter leaves the comparison through Den09 intact.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0934_v2.md#origin) | Distinction between the earlier comparisons and the argument reviewed here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v2.md#statement) | Entire statement, normalizations, all matrix and integer parameters, (1)–(4) and the large-delay consequence. |
| [Finding](#finding) | [Polynomial statement](../../claims/Yin_C_G0934_v2.md#polynomial) | All nonzero integer polynomials, every positive delay, fixed positive specialization and both divergences. |
| [Finding](#finding) | [Spectral integral](../../claims/Yin_C_G0934_v2.md#proof) | Exact cancellation, sign, nonnegativity, continuity, quadratic factors and integrability in (1) and (5). |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0934_v2.md#levels) | Three ranges, threshold equalities and integration in (6)–(7). |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0934_v2.md#crossings) | Nonvanishing, root multiplicity, nullity, simultaneous crossings, tangency, seam and constant case in (8). |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0934_v2.md#periods) | Half-open intervals, both signs, variation cost, (9), elimination and the constant in (2). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0934_v2.md#arithmetic) | Full input, reciprocal recovery, Laurent powers, maximum, positive weight and Jensen bound in (3). |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0934_v2.md#loss) | Fixed specialized value, arc estimate, delay ratio and failure of a uniform multiplicative bound in (4). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0934_v2.md#transfer) | Fixed versus varying input, zero control, hypothetical gap, subsequence quantifiers, upper errors and precise exclusions. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0934_v2.md#inputs) | Source roles, inspection limits and absence of logical dependence on v1 or the contextual examples. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral, Laurent monomials and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root formula including multiplicity, leading coefficient, zeros and constant case. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary zeros and the zero-free factor of the weight. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed complex Laurent input only, used for comparison. |
| [Finding](#finding) | [Den09 preprint](../../literature/pdf/Den09.pdf#page=1) | Direct inspection of arXiv:0905.0604v1, pp. 1–2, for normalization and stated integrability. |
| [Finding](#finding) | [Den09 Theorem 14](../../literature/pdf/Den09.pdf#page=12) | Direct statement check of relation norm and exponential limit. |
| [Finding](#finding) | [Den09 references](../../literature/pdf/Den09.pdf#page=24) | Bibliographic identification of Lawton's paper only. |
| [Finding](#finding) | [Smy08 preprint](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) and the linear factor mean for nonconstant polynomials. |
| [Finding](#finding) | [Hay59 electronic edition](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Part I §1.2, printed pp. 1–4, especially the centered corollary (1.2). |
| [Finding](#finding) | [R1630 source check](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22 Corollary 9.9, p. 76, positive order under the two scalar shifts only. |
| [Finding](#finding) | [R1717 source check](Yin_R_G1717_v1.md#evidence-source-completeness-and-limits) | Nat26 §1.3(iv) for an orthonormal eigenbasis of a finite Hermitian matrix only. |
| [Finding](#finding) | [BM05 U001](../literature/BM05/Yin_U001.md#source-quadratic-families) | Section 3, pp. 406–407, related quadratic Jensen calculation only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities and separate Lawton registration check. |
| [Finding](#finding) | [Earlier scalar proposal](../../claims/Yin_C_G0934_v1.md#scalar) | Context only, with no reliance on a scalar estimate from v1. |
| [Finding](#finding) | [Earlier specialization](../../claims/Yin_C_G0934_v1.md#scope) | Comparison of the displayed substitution only, with no adoption of a v1 gap. |
| [Finding](#finding) | [L133 v7](../../ledger/Yin_L_G0133_v7.md#universal-central-split-endpoint) | Endpoint cancellation in (33)–(35) for comparison only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Fixed-degree reciprocal observation problem for comparison only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rank on reciprocal perturbations versus the full entry. |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Restriction to functions of deficient linear data. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier observation and rank coverage checked for context only. |
| [Finding](#finding) | [15 December allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Scope of the coefficient observation and transfer questions only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual task and unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and scope of the two alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain and sequence quantifiers for comparison, without a completion review. |
