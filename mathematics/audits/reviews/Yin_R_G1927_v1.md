---
author: Yin
---

# Independent review of the diagonal moment gap in C917 v221

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T17:09 UTC I found the full [claim](../../claims/Yin_C_G0917_v221.md#statement) supported, including (1)–(6), the fixed-modulus exclusion and both path restrictions.
The general lattice conclusion uses real spanning in the space on which the norm is taken.
There is no bound here for an unseen orthogonal summand.

I reviewed for Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspecting the working file I verified SHA-256 `D61B7536C08F7EC44C774C26E2ADB663DC9FFDB4A935233CDA8B90B2E13EE6C3`.
This finding covers that revision before any assessment append.
I read the assignment, current rules, selected contracts and allocation, then the candidate, its mathematical inputs and the relevant source conventions.
I formed my first findings before reading the earlier review findings and dependency assessments, then checked their bindings and the additional attributions below.
The candidate itself identifies R1453 as an earlier review of the single-rate argument.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Arbitrary positive rate measures

Outside \(g\le1/16,\ Wg\le1/32\) the corresponding entry of the minimum suffices.
On \(0\le x\le R\) the integrands for derivatives of orders \(j=0,1,2\) are bounded in modulus by \(2g^j e^{gR}\), integrable for finite \(\tau\).
The curvature increases continuously from \(F''(0)\le2Wg^2\le g/16\).
The intervals \([g/m,g]\) for positive integers \(m\) exhaust \((0,g]\), so one has mass \(c>0\).
Its contribution is at least \(c(g/m)^2 e^{gx/m}\), so even a nonatomic measure with rates accumulating at zero gives a finite crossing, possibly at zero.
There is no need to bound the crossing time uniformly.
For \(y\ge0\) each positive summand grows by a factor at most \(e^{gy}\) under translation by \(y\).
Rounding up and taking \(M=\lfloor1/g\rfloor\) costs at most \(1+2g\le9/8\) in the exponent through \(n_0+M+1\), giving the stated curvature interval.

The second difference averages \(F''\) over two unit steps and is independent of the twist.
Thus the \(M\) increments have spacing at least \(g/16\) and span at most \((M-1)g/4\le1/4\).
Enlargement by \(\epsilon=\sqrt g/4\le1/16\) at both ends meets at most one integer.
This costs at most \(1+32\epsilon/g\) terms and leaves at most two blocks between consecutive integers, also if a step skips the deleted interval.
On each block the multiplier is \(-1/2-(i/2)\cot(\pi d_n)\).
Its modulus is at most \(1/(4\epsilon)\) by the sine bound, and monotonicity on one vertical line bounds its total variation by \(1/(2\epsilon)\).
The two endpoint terms together cost at most another \(1/(2\epsilon)\), including a singleton block.
Even charging three blocks gives
\[
 \frac{1+32\epsilon/g+3/\epsilon}{M}
 \le \sqrt g\,\frac{20+\sqrt g}{1-g}<32\sqrt g .
\]
This verifies (4) for all real twists and all allowed starting indices.

Multiplication on the circle sends product measures to convolution, with variation bounded by the product of the norms.
The exponential series therefore converges absolutely in variation with norm at most \(e^{2\pi V}\), including the unit atom at order zero.
Each monomial has modulus one and its integral multiplies under convolution, so the series gives exactly \(e(\widehat\rho(n))\) even for complex \(\rho\).
Integrality gives the constant one before taking the finite average.
Integrating the uniform twist estimate with \(z=e(\theta)\) gives \(1\le32\sqrt g\,e^{2\pi V}\).
Squaring gives \(2^{-10}e^{-4\pi V}\) in (1), with no interchange of an asymptotic limit and an integral.

### Spectral and arithmetic consequences

The order-zero moment makes \(B\) a positive integer.
The recurrence gives integral polynomials \(D_j\) with the stated Laurent expression, including \(D_0=2\).
In an orthonormal eigenbasis the squared projection weights sum to \(B\).
Taking \(D_{2n}\) eliminates the exterior sign and assigns the rate \(2\operatorname{arcosh}(|\lambda|/2)\) to each visible exterior eigenspace.
Equal rates add, so \(0<W\le B\) and \(g=2a(v)\).
The two unit-circle lifts contribute twice their weight even when they coincide at \(\lambda=0,\pm2\).
Thus \(V=2(B-W)\le2B\), including the case \(V=0\).
Since \(e^{8\pi B}\ge B\), each entry of the minimum is at least \(2^{-10}e^{-8\pi B}\).
Halving gives (2).

An invariant integral lattice pairs each of its vectors integrally with every forward iterate.
A real spanning set cannot be orthogonal to a nonzero extremal eigenspace, and the bound decreases with squared length.
The same visibility argument applies to the coordinate vectors scaled by \(\sqrt q\), whose moments are exactly \(q(A^l)_{ii}\).
Each quadratic contributes zero for \(|\lambda|\le2\), including double roots at the endpoints, and one logarithmic radius \(\operatorname{arcosh}(|\lambda|/2)\) otherwise.
The determinant repeats each quadratic with the eigenspace dimension, so the maximum is a lower bound for the full sum in (3).
A single coordinate can miss other factors entirely.
For example, \(\operatorname{diag}(3,0)\) and \(\operatorname{diag}(3,1/2)\) have identical first-coordinate moments.
The latter has nonintegral trace and cannot preserve a full lattice.

The inverse image of the additive subgroup lies between \(q\mathbb Z^n\) and \(\mathbb Z^n\), so it has a basis of rank \(n\), also for composite \(q\) and either extreme subgroup.
Scaling that basis gives a lattice basis in which \(A\) is integral, preserving the determinant polynomial by similarity.
Every iterate of \(\sqrt q\,e_i\) lies in \(q^{-1/2}\mathbb Z^n\), hence pairs integrally with that starting vector even without integrality of all lattice pairings.
For \(q=2\), the exceptional eigenvalue of \(H\) gives \(1<|\lambda(A)|/2\le1+1/(2k^2)\le\cosh(1/k)\).
All other contributions vanish, so \(0<m(P_A)\le1/k\) contradicts (3) once \(k>2^{11}e^{16\pi}\).
For every such \(k\), no binary code in any dimension admits a lattice-preserving \(A=H/2\) with the prescribed spectrum of \(H\), regardless of minimum distance.

### The weighted path and its Hankel lattice

I used (1)–(5) of v209 together, including \(k\ge8\), both ends, \(4k\) vertices on each side and the stated weight window.
The prefix recurrence clears denominators because the numerator times \(q_{i-1}^2\) reduces modulo \(q_i\) to the negative dividend in (1) times \(G_{i-1}\), with \(xG_0=q_0G_1\) at \(i=2\).
Adjacent coprimality permits cancellation.
The same congruence propagates the gcd at distance two on each parity, so dividing the even entries by their common gcd preserves the weights and divisibilities.
Reversal gives the suffix multipliers.
Thus the deleted characteristic polynomial has integral numerator after multiplication by \(q_2,q_{N-1}\) at the respective ends and \(q_{i-1}q_{i+1}\) in the interior, all normalized.
The cofactor quotient (14) has monic integral denominator, hence integral Laurent coefficients at infinity for every power.
Only that diagonal identity is needed from the moment argument, independently of the signed asymptotic theorem there.

Positive couplings give simplicity by the endpoint recurrence and a strictly positive top eigenvector by absolute values and propagation of zeros.
Alternating signs pair the nonzero eigenvalues.
Compression to \(v_c=0\) has strict upper Rayleigh bound two, so at most one eigenvalue can reach two.
At \(x=s+s^{-1}\), \(s^2=1+2/(5k)\), the pivot excess over \(1+1/l\) grows by at most \(1/(25k^2)+1/(100k^2)\) per step.
The two final pivots are positive and at most \(1+9/(20k)\), whose square is strictly below \(1+1/k\) for \(k\ge8\).
The negative determinant and the comparison vector decreasing by \(1/\sqrt{w_c}\) give \(s<\xi\le\sqrt{w_c}\) where \(\rho_J=\xi+\xi^{-1}\).
Only the square \(\rho_J^2\) gives an exterior root of \(P\), namely \(\xi^2\).
Hence \(0<\mu=2\log\xi\le\log(1+2/k)\le2/k\).
Each scaled coordinate sees \(a(v)=\mu/2\), giving \(\mu\ge2^{-10}e^{-8\pi\kappa_i}\) and the subtraction of \(11\log2\) in (5).

For v212 the reversed recurrence gives \(xR_1-bR_0=aR_2\), so division of \(R_2\) by the monic \(R_0\) at infinity gives integer \(n_s=(b/a)(J^{2s+2})_{11}\).
Triangularity of the odd powers applied to \(e_1\) gives \(D_j=q_{2j+1}>0\), with \(D_r=q_N=1\).
Thus the Gram form is positive integral and unimodular.
The shifted Hankel columns give \(MC_0=C_0^{\mathsf T}M=B_r\), with the last column fixed by (5) of v212.
The characteristic polynomial is \(H\), so the shift by two leaves precisely one exterior eigenvalue \(\rho_J^2-2=2\cosh\mu\) and all others in \((-2,2)\).
Every lattice vector seeing that line has integral moments for \(C_0-2I\) and now \(a(v)=\mu\).
Combining (2) with \(2/k\) subtracts \(12\log2\) in (6).
The lower bounds can be vacuous for small \(k\) but diverge uniformly as \(k\to\infty\), without a bound on total loss.
Some vector of every real spanning set sees the line, with no conclusion about lengths in its orthogonal complement.

The construction retains all coefficients because \(z^r(2+z+z^{-1})^j=z^{r-j}(z+1)^{2j}\) has leading term \(z^{r+j}\).
This gives integral triangular recovery of all \(r\) free coefficients even for reducible output.
No deficient-rank test or assumption of irreducibility is used.
The negation of the path proposal requires an integer \(K\ge8\) such that for every integer \(k\ge K\) no allowed odd \(N\), edge and common integer list satisfy the conditions together.
Neither (5) nor (6) excludes lists with growing parameters and lengths.
Even exclusion of every such list would leave the unrestricted Lehmer alternatives undecided.

### Sources and review limits

I found the source evidence adequate for these uses.
I used the recorded inspections of Bin22 for finite symmetric spectral decomposition and Rayleigh extrema, Smy08 for the total root product, Hun74 for freeness over \(\mathbb Z\), and the DLMF first-kind identity \(D_j(X)=2T_j(X/2)\) recorded in C43 v2.
Mas05 identifies the binary inverse image before scaling.
MS12 concerns integer symmetric matrices and supplies only a comparison, as does the fixed count of complex frequencies in C147 v188.
I did not audit the external works in full.

I checked the web text of the publisher's excerpt for Graham and Kolesnik, [GK91, §2.1, pp. 6–8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=7).
The proof of Theorem 2.1 uses precisely the monotone increments and cotangent telescoping after subtracting one integer.
Here the increments are controlled directly on each block.
For Theorem 2.2 the real twisted phase has continuous second derivative with lower bound \(g/16\) and ratio at most four, giving order \(M\sqrt g+g^{-1/2}\) with at most one endpoint separated.
These are attributions for the method.
The constant \(32\) follows from the local calculation.
R1453 covers the one-rate proof, leaving the measure crossing to be checked here.

The pre-assessment texts of v209, v212 and C910 v16 match the hashes in R1917, R1920 and R1668 respectively.
Their evidence applies only at the interfaces below.
No local mathematics erratum file was present.
The objection in R1918 concerns the endpoint estimate after (16) of v211, which plays no part here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Positive rates](../../claims/Yin_C_G0917_v221.md#statement) | Full hypotheses, all nonnegative indices, minimum in (1), arbitrary positive distributions and complex circle measures. |
| [Finding](#finding) | [Operator](../../claims/Yin_C_G0917_v221.md#operator) | Every moment, visible spectrum, real spanning, total measure, multiplicities and bounds (2)–(3). |
| [Finding](#finding) | [Codes](../../claims/Yin_C_G0917_v221.md#codes) | Every additive subgroup, fixed integer modulus, polynomial integrality and the binary exclusion for unbounded \(k\). |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v221.md#curvature) | Differentiation, first crossing, interval endpoints, all twists, block count, (4), variation convergence and (1). |
| [Finding](#finding) | [Spectral argument](../../claims/Yin_C_G0917_v221.md#spectral) | Trace polynomials, both exterior signs, coincident lifts, constants, lattice and coordinate tests, quadratic factors and codes. |
| [Finding](#finding) | [Path restrictions](../../claims/Yin_C_G0917_v221.md#path) | Both path applications, normalized multipliers, spectral shift, (5)–(6), uniform divergence and its visibility limit. |
| [Finding](#finding) | [Source and scope](../../claims/Yin_C_G0917_v221.md#scope) | Attribution, comparisons, full arithmetic observation, invisible factors and outstanding questions. |
| [Finding](#finding) | [Single rate](../../claims/Yin_C_G0147_v186.md#gap) | Curvature interval, increment estimate and convolution exponential underlying (4). |
| [Finding](#finding) | [Single-rate selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Selection of (1) and R1453 only. |
| [Finding](#finding) | [Several frequencies](../../claims/Yin_C_G0147_v188.md#bound) | Complex angles and weights at fixed count, for comparison only. |
| [Finding](#finding) | [Several-frequency selection](../../claims/Yin_C_G0147_v188.md#decision-curvature-of-expanding-modes) | Scope of the comparison and selected review. |
| [Finding](#finding) | [Path data](../../claims/Yin_C_G0917_v209.md#statement) | Conditions (1)–(5), normalized integers and entire output measure (6). |
| [Finding](#finding) | [Existence](../../claims/Yin_C_G0917_v209.md#construction) | Common-list quantifier, its negation and conditional implication. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0917_v209.md#proof) | Exact recurrence through the monic odd determinant and triangular recovery. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0917_v209.md#reciprocity) | Even scaling, reversal and all deletion multipliers in (10). |
| [Finding](#finding) | [Exterior pair](../../claims/Yin_C_G0917_v209.md#transfer) | Simplicity, positivity, compression, pivots, upper comparison and all roots in (6). |
| [Finding](#finding) | [Diagonal moments](../../claims/Yin_C_G0917_v209.md#moments) | Trace recurrence and diagonal cofactor (14) at every vertex through all powers. |
| [Finding](#finding) | [Path inputs](../../claims/Yin_C_G0917_v209.md#scope) | Conventions and separation of the unused signed gap. |
| [Finding](#finding) | [Path selection](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Selection of the arithmetic and spectral arguments and R1917. |
| [Finding](#finding) | [Hankel data](../../claims/Yin_C_G0917_v212.md#statement) | Same path, moments (4), equation (5) and lattice hypotheses. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_G0917_v212.md#proof) | Telescoping products and odd powers giving the leading Gram determinants. |
| [Finding](#finding) | [Integer moments](../../claims/Yin_C_G0917_v212.md#integrality) | Forward path to integral moments and identification of \(H\). |
| [Finding](#finding) | [Integral action](../../claims/Yin_C_G0917_v212.md#lattice) | Positive unimodular Gram form, multiplication, characteristic polynomial and identification with the squared spectrum. |
| [Finding](#finding) | [Hankel selection](../../claims/Yin_C_G0917_v212.md#decision-hankel-parametrization) | Selection of the forward map and lattice argument with R1920. |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the perturbation theorem only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the reciprocal coefficient space. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular change of variables, with the shift checked here. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Distinction between full and compressed data. |
| [Finding](#finding) | [Excluded estimate](../../claims/Yin_C_G0917_v211.md#contradiction) | Location of the unrelated endpoint error following (16). |
| [Finding](#finding) | [Earlier increment method](../../claims/Yin_C_G0917_v16.md#progression) | Difference summation and convolution construction only. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G0917_v18.md#curvature) | Earlier (8) and the GK91 attribution only. |
| [Finding](#finding) | [First-kind identity](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, symmetric Laurent normalization only. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent coverage of the v186 one-rate interval and convolution, with no continuous-rate extension. |
| [Finding](#finding) | [R1458](Yin_R_G1458_v1.md#finding) | Independent coverage of the fixed-count comparison in v188. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | Independent coverage of the selected v209 division, normalization, spectral comparison and cofactor argument. |
| [Finding](#finding) | [R1920](Yin_R_G1920_v1.md#finding) | Independent coverage of the matching v212 path data, integer moments and lattice. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the reciprocal observation space and triangular coordinates. |
| [Finding](#finding) | [R1918](Yin_R_G1918_v1.md#finding) | Identification of the v211 endpoint objection only. |
| [Finding](#finding) | [R1501](Yin_R_G1501_v1.md#finding) | Earlier v18 increment method and GK91 endpoint convention. |
| [Finding](#finding) | [R1502](Yin_R_G1502_v1.md#finding) | Recorded publisher check of GK91, Theorem 2.2 at fixed curvature ratio. |
| [Finding](#finding) | [Spectral facts](../literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, pp. 1 and 3–4, finite orthogonal decomposition and Rayleigh extrema. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm of the full root product with multiplicities and leading scalar. |
| [Finding](#finding) | [Construction A](../literature/Mas05/readme.md#construction-a-selected-attribution) | Handout 23, p. 1, Problem 10.1(a), binary definition before scaling only. |
| [Finding](#finding) | [Integer symmetric case](../literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2, p. 3, comparison under the integer-entry hypothesis. |
| [Finding](#finding) | [Lattice basis](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.1, pp. 218–219, applied to the inverse image as a submodule over the integers. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bin22, Smy08, Mas05, MS12, Hun74 and Nat26 at the stated scopes. |
| [Finding](#finding) | [GK91](../../literature/references.bib) | Graham and Kolesnik, Cambridge 1991, registered publisher excerpt, pp. 6–8, Theorem 2.1 proof and Theorem 2.2 statement for attribution. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and review scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC path conditions and full arithmetic observation only. |
| [Finding](#finding) | [Path proposal](../../strategies/Yin_S_G0021.md#construction) | Simultaneous construction and unbounded parameter. |
| [Finding](#finding) | [Loss question](../../strategies/Yin_S_G0021.md#loss) | Growing-loss scope and separation from the disputed endpoint calculation. |
