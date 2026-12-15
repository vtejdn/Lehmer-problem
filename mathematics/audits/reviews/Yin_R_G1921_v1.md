---
author: Yin
---

# Independent review of weighted angular discrepancy and path perturbations in C917 v213

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T16:41 UTC I found the full argument of [C917 v213](../../claims/Yin_C_G0917_v213.md#statement) mathematically sufficient for (1)–(5) and their stated consequences.
The source checks support the necessary premises.
One attribution for the locally proved refinement of divided differences remains to be registered.

I worked for Yin as a separate reviewing agent with no role in proof development or repair and no collaborator dialogue.
Before inspecting the working file I verified SHA-256 `BC6F3424CEE70BFDD5ECCC9E237B262285FEE301BD00125A9C9E289919AACF7B`.
This finding covers that text before any decision append.
I received the fixed input, Task scope and requested checks, read the governing rules and allocation, and examined the statement, argument, necessary v209 mathematics and source passages.
I formed my first mathematical findings before consulting prior Claim verdicts and project review findings.
I then compared their precise bindings and completed the attribution checks.
The local erratum concerning v211 and the pending examination of v215 affect none of the steps used here.

### Signed Fourier coefficients and arithmetic

Put \(a=\nu\{0\}\), \(b=\nu\{\pi\}\) and \(I=\nu((0,\pi))\).
Since \(M=a+2I+b\), the right limit at zero is \(a/2\) and the left limit at \(\pi\) is \(-b/2\).
Odd periodic extension gives jumps \(a,b\), including negative masses, and the reflected interior jumps have the original signs.
The derivative consists of these atoms and the constant density \(-M/(2\pi)\).
Thus \(in\widehat D(n)=n c_n/(2\pi)\) for \(n\ne0\) by reflection symmetry, and oddness gives zero mean even when \(M=0\).
The multiplier in (8) takes forward differences.
Finite orthogonal projections followed by increasing the mode set give the stated inequality with the factor \((2\pi)^2\).
The \(n=0\) term for \(l=1\) is \(|c_1|^2\).

The trace of a companion matrix power counts algebraic multiplicity even for repeated roots.
The prime cycle orbits have size one exactly for constant index lists, so reduction of the diagonal powers proves (6) for each integral companion matrix and hence for the signed sum.
This uses the full polynomial before projection.
Reciprocity pairs every positive exterior root with its inverse, leaving exactly \(2(\cosh(nt_j)-1)\) per pair after subtracting the projected sum.
The bound \(\sum_j t_j^2\le\eta\mu\le\eta\) makes (7) uniform in degree and in both correcting multisets.

### Prime intervals and differences

I checked Guth and Maynard's Corollary 1.3 in the retained v2, pp. 2–3.
With \(\epsilon=1/10\), the exponent \(0.9\) lies between \(17/30+\epsilon\) and \(0.99\).
The relative error is \(O(\log y\exp(-(\log y)^{1/4}))=o(1)\) for every large start \(y\).
Each tile and the uncovered remainder have length at most \(\bigl(((l+2)L+1)/\eta\bigr)^{0.9}=o_l(1/\eta)\).
With \(\log y\le2L\), the prime count is eventually at least \(1/(8\eta L)\).
After rounding down there are at least \(1/(16(l+1)\eta L)\) lists.
At most \(1/(C_l\eta L)\) can have span exceeding \(C_lL\), so \(C_l=32(l+1)\) suffices before choosing \(\epsilon_l\) and \(X\).

Write \(B=l(l+1)/2\).
Differentiation is over finitely many compact intervals for each input.
The alternating hyperbolic factors give the asserted positive derivatives and the logarithmic derivative bound, since \(2u/(e^{2ux}-1)\le1/x\) for \(u>0\).
At the lower endpoint the derivative is \(O_l(\mu\eta^l)\).
At the upper endpoint the last segment of length \(1/x\) of a maximal summand has \(u\ge\eta/2\) and \(ux\ge(l+2)L-1\).
This gives a lower bound of order \(1/(\eta L)\).
Thus the chosen level is crossed, and the logarithmic derivative at most \(2\eta\) permits the factor \(e^2\) throughout the next \(1/\eta\).
When \(|c_1|\le\eta^{-1/2}\), the correction is bounded by \(l!(\eta^{-1/2}+O(\eta))\eta^{l+1}=o_l(L^{-B})\), proving (9).

The nodes are distinct and \(g\) is real and smooth on their closed span.
Interpolation and repeated applications of Rolle's theorem give the factor \(1/l!\).
Each signed nodal denominator divides \(V\), with \(1\le V\le(C_lL)^B\).
The choice \(2e^2\epsilon_l C_l^B/l!<1/4\) makes the scaled divided difference of \(g\) strictly between zero and \(1/4\).
By (7), \(V[p_0,\ldots,p_l]\,(c+g)\) is integral.
Thus the distance of \(V[p_0,\ldots,p_l]c\) to the integers equals \(V[p_0,\ldots,p_l]g\ge V\epsilon_l L^{-B}/(2l!)\).
Division by \(V\) gives (10) with no further loss.

For the inserted node \(y\), the coefficient at \(y\) cancels and the two terms at a common node \(x_i\) recover its old coefficient because
\[
 (y-x_0)(x_i-x_l)+(x_l-y)(x_i-x_0)=(x_l-x_0)(x_i-y).
\]
The surviving endpoint coefficients also agree, and both shorter spans have positive weights summing to one.
The consecutive coefficients are \((-1)^{l-i}\binom{l}{i}/l!\).
The disjoint spans therefore give distinct indices with \(|\Delta^l c_n|\ge\epsilon_l L^{-B}/2\).
The sum of their squares yields \(2B+1=l(l+1)+1\) as the logarithmic exponent.
In the complementary trace range \(|c_1|^2>1/\eta\) suffices, including for the sum in (8) itself when \(l=1\).
Taking the square root gives (2).
For any fixed higher singularity exponent, taking an integer \(l\) at least that large would bound \(E_l\) under the proposed pointwise control, contradicting (1) when \(c_1\) stays bounded.
No uniformity in growing \(l\) is used.

### Powers and path phases

Adding and subtracting the root \(-1\) in odd degree cancels before and after powering.
Even degree and product one give constant term one, and inversion symmetry survives collisions with multiplicity.
The powered companion matrix gives integrality, and the powered cyclotomic multisets still have equal multiplicities on each conjugacy orbit.
With \(t_j\) the logarithms of the moduli, the new parameters are \(q\mu\le1\) and \(q\eta\).
Projection commutes with powering and \(c'_n=q c_{qn}\) also holds at zero.
The lower bound just proved for the first differences of \(c'\), divided by \(q^2\), uses only starts \(qn\) in the sum of squared step-\(q\) differences.
The multiplier \(e^{-iq\theta}-1\) bounds that sum by the left side of (3).
This accounts for all three powers of \(q\) and permits varying \(q\) with the same smallness threshold on \(q\eta\), including both real signs for \(q=2\).

For the path, expansion gives the coefficient \(-w_j\) and precludes common zeros of successive minors.
Real symmetry, the endpoint recurrence and alternating signs give simple opposite pairs and one zero.
Removing zero leaves exactly the stated quadratics, with angles \(\pm2\arccos(\lambda/2)\) below two and two projections at \(1\) for each \(\lambda\ge2\).
At equality the quadratic is \((z-1)^2\).
Thus the polynomial is monic reciprocal with constant term one and positive measure ensures an exterior pair.

The imaginary part of \(R_j\) is \(\sin\alpha\,F_{j-1}\), giving the denominator estimate for \(0<\alpha\le\pi/2\).
If it vanishes then \(R_j=F_j\ne0\) by the recurrence.
The numerator and denominator of the phase ratio share imaginary part \(\sin\alpha\,F_j\).
When it vanishes the ratio is \(w_j>0\), so the principal argument stays continuous.
For relative error at most \(1/2\) the segment stays at distance at least \(1/2\) from zero.
Otherwise \(\sin\alpha<2|1-w_j|\) and \(\sin\alpha\le1\), giving the claimed \(2\pi\) bound with truncation.
The initial and final factors each contribute \(\alpha\), giving \((N+1)\alpha\) before the errors.
At \(\pi/2\) each ratio is \(w_j\) or one by parity.

At an eigenvalue the last resolvent residue is \(F_{N-1}/F_N'>0\) because a normalized eigenvector cannot vanish at the last vertex.
Differentiating the imaginary part and dividing by the real part \(-F_{N-1}\) gives the positive crossing derivative in the claim.
This includes the zero eigenvalue, so the floor immediately below \(\pi/2\) is \(r\).
Counting back through the simple crossings proves the floor formula without requiring global phase monotonicity.
Each \(\lambda\ge2\) contributes one via the half-mass at zero angle.
The other positive eigenvalues contribute precisely when their positive angle has been passed.
With \(M=2r\), rounding and the shift \(\theta/\pi\) cost at most two together.
Hence the norm in (2) is at most \(4+4\sum_j\min\{1,|w_j-1|\}\).
Its lower bound diverges, yielding (4) uniformly in the path length and the positive weights.

### Specialization and Task scope

I checked v209 directly through the steps needed for (5).
The two preceding recurrences, with \(xq_0=q_0G_1\) at \(i=2\), reduce the numerator times \(q_{i-1}^2\) to the negative divisibility expression times \(G_{i-1}\) modulo \(q_i\).
Adjacent coprimality permits cancellation, and \(q_1=q_N=1\) handles the initial division and final monicity.
The term \(z^r(2+z+z^{-1})^i\) has leading coefficient one at degree \(r+i\).
All \(r\) free coefficients are retained over the integers.
No deficient observation is used to infer integrality or irreducibility.

On \(v_c=0\) the remaining paths have Rayleigh quotients strictly below two, so at most one eigenvalue can reach two.
The two blocks of \(4k\) vertices use exactly the permitted neighboring weights.
The excess of the pivot over \(1+1/l\) increases by at most \(1/(25k^2)+1/(100k^2)=1/(20k^2)\) per step, giving final pivots at most \(1+9/(20k)\).
Their product is strictly below \(1+1/k\) for \(k\ge8\).
The negative direction and the geometric comparison vector give \(\sqrt{1+2/(5k)}<\xi\le\sqrt{1+\delta}\) for \(\rho=\xi+\xi^{-1}\), \(\xi>1\).
The sole exterior root is \(\xi^2\), giving both bounds in v209 (6).
Thus \(\eta=\mu\asymp k^{-1}\), \(L=\log k+O(1)\), and \(0<\mu\le1\).
The truncated cost is precisely the net loss plus \(2\delta\), with \(2\delta\le4/k\), negligible uniformly along every sequence with \(k\to\infty\).
The v209 text through its last substantive line, including its terminating newline, matches the pre-decision hash in R1917.
I used that independent coverage only for the indicated arithmetic and spectral interfaces.

The exact negation of the proposed construction requires some \(K\ge8\) excluding every admissible list and edge at every odd \(N\) for every integer \(k\ge K\).
Equation (5) excludes bounded net loss along such a sequence but leaves growing loss open.
Even the full negation would decide neither alternative of the unrestricted integer-polynomial contract.
This review makes no Claim or Task decision.

### Source completeness

I accept GM26 at the checked statement scope and Bin22 at the recorded finite spectral and Rayleigh scope.
I used Smy08 for total measure with multiplicity and Miy22 only for the unit-weight normalization.
I checked the cited AT09 passages in v2, including the equal off-diagonals hypothesis of Theorem 1.2.
Only the phase comparison is relevant.
The earlier discrepancy results motivate the argument, with the Euler formula specifically at [C904 v176, integral exponents](../../claims/Yin_C_G0904_v176.md#integrality).
None supplies the signed weighted estimate.
I did not re-audit external proofs.

The two cited DLMF formulas match the nodal sum and mean value step.
The further convex refinement at v213 lines 208–213 is also established in the literature.
[Carl de Boor, A comment on Ewald Quak's “About B-splines”](https://ictp.acad.ro/jnaat/journal/article/view/1101), J. Numer. Anal. Approx. Theory 45 (2016), 84–86, [p. 85, (4)–(5)](https://ftp.cs.wisc.edu/debooron/re_quak.pdf#page=2), gives precisely these weights with \(t_i=x_i\), \(\xi=y\) and the refinement consisting of every integer in the span.
I checked those formulas for attribution only.
The local proof is complete.
At inspection the Claim lacked this attribution and the bibliography lacked the article, DOI `10.33993/jnaat451-1101`.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted statement](../../claims/Yin_C_G0917_v213.md#statement) | All hypotheses, signed corrections, fixed orders, (1)–(2) and both singularity consequences. |
| [Finding](#finding) | [Exterior directions](../../claims/Yin_C_G0917_v213.md#rotations) | Equation (3), variable orders, the total measure constraint and the two real signs. |
| [Finding](#finding) | [Path statement](../../claims/Yin_C_G0917_v213.md#paths) | Equations (4)–(5) for arbitrary positive weights and for every indicated sequence. |
| [Finding](#finding) | [Prime congruence and Fourier estimate](../../claims/Yin_C_G0917_v213.md#congruence) | Equations (6)–(8), multiplicity, endpoint jumps, normalization and the initial coefficient. |
| [Finding](#finding) | [Short prime lists](../../claims/Yin_C_G0917_v213.md#prime-blocks) | Uniform tiling and grouping, choice of constants, derivative crossing and both bounds in (9). |
| [Finding](#finding) | [Divided differences](../../claims/Yin_C_G0917_v213.md#differences) | Integrality, (10), positive refinement, factorials, disjoint spans and the exponent in (1). |
| [Finding](#finding) | [Powered data](../../claims/Yin_C_G0917_v213.md#powers) | Parity, integrality, collisions, signed pushforward and the lower bound on the actual first differences. |
| [Finding](#finding) | [Path phase](../../claims/Yin_C_G0917_v213.md#phase) | Quadratics, phase lift, branch choice, edge errors and the value at the zero eigenvalue. |
| [Finding](#finding) | [Counting and loss](../../claims/Yin_C_G0917_v213.md#count) | Residue sign, floor count, endpoint masses, absorption and the specialization to net loss. |
| [Finding](#finding) | [Attribution and limits](../../claims/Yin_C_G0917_v213.md#scope) | Source roles, full polynomial input and limits on the construction and Task. |
| [Finding](#finding) | [Path hypotheses](../../claims/Yin_C_G0917_v209.md#statement) | Equations (1)–(6) only, including the sole strengthened edge and the exact measure bounds. |
| [Finding](#finding) | [Proposed lists](../../claims/Yin_C_G0917_v209.md#construction) | Quantifiers and the difference between bounded loss and failure of the construction. |
| [Finding](#finding) | [Exact division](../../claims/Yin_C_G0917_v209.md#proof) | Integral recurrence through both ends, parity and full recovery of the coefficients. |
| [Finding](#finding) | [Exterior contribution](../../claims/Yin_C_G0917_v209.md#transfer) | Compression, pivots, comparison vector and (6) for the full polynomial. |
| [Finding](#finding) | [Path source scope](../../claims/Yin_C_G0917_v209.md#scope) | Separation of the spectral input from the unused moment and weak-edge arguments. |
| [Finding](#finding) | [Path decision](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Selection of the integral construction and exterior estimates used in (5). |
| [Finding](#finding) | [Path review](Yin_R_G1917_v1.md#finding) | Independent input match for v209 (1)–(6) and the open existence question only. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicities and total natural logarithm. |
| [Finding](#finding) | [Prime count](../literature/GM26/Yin_U001.md#prime-count) | Every sufficiently large real start at exponent 0.90. |
| [Finding](#finding) | [Prime source edition](../literature/GM26/readme.md#edition) | Identity, digest and v2 pagination. |
| [Finding](#finding) | [Corollary 1.3](../../literature/pdf/GM26--arxiv-v2.pdf#page=2) | Pages 2–3, exponent range, error and uniformity at statement depth. |
| [Finding](#finding) | [Spectral theorem](../literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, finite real symmetric eigenbasis and Rayleigh extrema. |
| [Finding](#finding) | [Unit weights](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Monic recurrence for the unperturbed comparison only. |
| [Finding](#finding) | [Recurrence locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published p. 5, scalar initial values and normalization. |
| [Finding](#finding) | [Phase comparison](../../literature/pdf/AT09--arxiv-v2.pdf#page=3) | Pages 2–4, Theorem 1.2 and (2.1)–(2.7), comparison only. |
| [Finding](#finding) | [Lagrange basis](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Distinct real nodes and leading coefficients of the product basis. |
| [Finding](#finding) | [Interpolation citations](../../claims/Yin_C_G0917_v213.md#differences) | [DLMF (3.3.35)](https://dlmf.nist.gov/3.3.E35) and [(3.3.36)](https://dlmf.nist.gov/3.3.E36) for the distinct primes and smooth real function. |
| [Finding](#finding) | [Refinement attribution](../../claims/Yin_C_G0917_v213.md#differences) | [de Boor, p. 85, (4)–(5)](https://ftp.cs.wisc.edu/debooron/re_quak.pdf#page=2) for the inserted node and consecutive integer refinement, attribution only. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0904_v176.md#statement) | Original single-pair scope of the prime congruence comparison. |
| [Finding](#finding) | [Euler exponents](../../claims/Yin_C_G0904_v176.md#integrality) | Prime-index formula compared with (6). |
| [Finding](#finding) | [Earlier crossing](../../claims/Yin_C_G0904_v176.md#crossing) | Single-pair motivation only. |
| [Finding](#finding) | [Earlier energy](../../claims/Yin_C_G0904_v176.md#energy) | Unweighted normalization and arc discrepancy comparison. |
| [Finding](#finding) | [Projected roots](../../claims/Yin_C_G0904_v181.md#statement) | Scope of the earlier all-root comparison with restrictions on exterior data. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0883_v37.md#signed) | Signed cyclotomic products and the exterior-count restriction in the earlier result. |
| [Finding](#finding) | [Euler review](Yin_R_G0562_v1869.md#finding) | Independent coverage of the historical prime specialization, crossing and unweighted energy only. |
| [Finding](#finding) | [Projection review](Yin_R_G0562_v1876.md#finding) | Independent scope for the earlier circle and all-root discrepancies only. |
| [Finding](#finding) | [Signed review](Yin_R_G0562_v1884.md#finding) | Independent scope of the prior signed comparison only. |
| [Finding](#finding) | [Rank criterion](../../claims/Yin_C_G0910_v16.md#statement) | Limits of the deficient-rank result for comparison with the full polynomial. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the reciprocal coefficient space. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular substitution, with the additional shift by two checked directly. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison only. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Independent coverage of the full coordinate recovery used for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total measure. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials and the completion boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC full arithmetic input and weighted path test, for relevance only. |
