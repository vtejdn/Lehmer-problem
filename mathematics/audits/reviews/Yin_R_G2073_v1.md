---
author: Yin
---

# Independent review of Jacobi endpoints and dyadic angular energy in C917 v235

## Finding

At 2026-12-20T20:04 UTC I found the full [candidate](../../claims/Yin_C_G0917_v235.md#statement) mathematically supported, including the exclusion at either end, the uniform bound (4), the dyadic estimates (5)–(6) and the example with simultaneous denominator conditions.
I found no unresolved mathematical premise or source defect affecting these conclusions.
This is a key-step review with no Claim adoption or Task completion decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with the assigned proof, Task requirements, applicable rules and necessary fixed inputs.
I verified the working file through line 543 before any subsequent decision, with SHA-256 `F379A50546EC89FCFED26CEE01771419ED5DD4A16508913F3DA2D26391280489`.
The candidate identifies earlier findings in its account of dependencies.
I formed my initial findings from the mathematics before consulting prior verdicts, then checked the relevant selections, review bindings and source evidence.
I received no proposer discussion or defenses.

### Endpoint normalization and the obstruction at three

The two strict form inequalities imply positivity of \(G\), and the pairing for the last projection uses moments only through \(2m-1\).
The orthonormal off-diagonals are positive by comparison of leading terms, and expansion of the leading determinants gives the monic orthogonal recurrence with squared edges \(h_j/h_{j-1}\).
The Rayleigh quotients are in \((0,4)\), and recurrence from either end gives simple eigenvalues with nonzero endpoint coordinates.
The residues are the squared coordinates of the endpoint vector in an orthonormal eigenbasis and sum to one at each end.
The signed maximal minors give the coefficients of \(DQ_m\) by the system with right hand side \(-u\).
The primitive polynomial \(DQ_m\) and the last cofactor \(Q_{m-1}\) use the power basis and site order of v233.
The coefficient test of v233 and the strict signs at zero, four and the upper threshold apply to the same pair \(a,\beta\).
Each lifted quadratic has constant one, and only the larger exterior root contributes to the total logarithm.
The trace at \(1+1/q\) is exactly \(4+1/(q(q+1))\), giving the strict upper bound for \(\mu\).

The system of size \(m-1\) clears the last cofactor by \(D'\).
At the first end the moments of \(\sqrt{s_0}\,\mathbf e_0\) through order \(m-1\) are the prescribed \(s_j\), so the omitted terms after multiplication by \(g\) are \(O(X^{-1})\).
This gives the integral first numerator with the full factor \(Ds_0\).
For the matrix of successive powers applied to an endpoint vector, the squared Vandermonde cancels \(\prod_i\lvert Q_m'(\xi_i)\rvert\) in the spectral determinant.
The edge at \(j\) occurs \(j\) times from the last end and \(m-j\) times from the first end in the product of triangular diagonal entries.
The squared determinants are consequently \(D^{m-1}/(D')^m\) and \(D/s_0^m\).
The resultant contributes \(D^{m-1}\) and the numerator scaling to power \(m\), giving \(D^{2m-2}\) and \(D^{2m}\) respectively.
For \(m=1\) the cofactors are one and these values reduce to \(1,D^2\).

Evenness of \(t\) gives the leading terms in (2) for either sign of \(A(0)\).
The antisymmetric numerators vanish at both endpoints, and division by \(z^2-1\) leaves reciprocal integral polynomials of even degree.
Centering uses the monic recurrence for \(z^j+z^{-j}\).
A content prime of the first lift would preserve both degrees and force a constant quotient equal to its inverse, whose \(t\)-th power is one even in characteristic two.
This contradicts the defining quadratic for that power.
Translation preserves primitivity, so the first equality of (3) identifies \(D=c_t\), a unit modulo three.
The second equality then forces the translated integer numerator to be an integer multiple of the primitive part of \(k_t\).
The primitive part of \(U\) divides this part of \(UV\) and still has degree \(m/2\ge1\) modulo three because \(r^t+1\) is a unit there.
It divides the reduction of \(g_t\) by the square identity.
The complementary factor in the reduced monic modulus gives a nonzero kernel class for multiplication by the numerator, including when that numerator vanishes modulo three.
All entries reduce since \(3\nmid D\), so the resultant at the chosen end vanishes modulo three, contrary to (7).
This uses both prescribed identities and precedes any terminal choice.

### The dyadic progression and arc counts

Successive formal division preserves integral coefficients for every integer exponent, and reciprocal factorization counts all roots with multiplicity.
The logarithmic coefficient at \(k\) gives \(\sum_{j\mid k}j b_j\) for the full power sum, hence the factor \(j/k\) in (8).
For the larger crossing, \(\mu T=\log(T/2)\to\infty\), so \(T/k\to1\) uniformly on the stated interval.
The factors \(e^{\pm1/10}/2\) lie strictly between \(2/5\) and \(3/5\).
The inverse term costs at most \(1/k\), the possible half divisor costs \(O(k^{-1/2})\), and the other proper divisors cost at most \(2\sqrt{k}(k^{1/3}+1)/k\).
This leaves distance at least \(1/3\) from every integer throughout the interval for sufficiently small \(\mu\).

For reduced \(l/k=a/b\) the absolute Gram entry is bounded by \(2/(ab)\).
Off the diagonal, \(a\ge b/4\) and at most \(2\lfloor bL/k\rfloor\) numerators occur for each \(b\mid k\).
This gives \(2+16(L/k)(1+\log k)\) including the diagonal, uniformly bounded since \(L=1/(5\mu)\) and \(k/T\to1\).
The symmetric row bound controls the squared operator norm on every subset.
The interval contains at least \(1/(10B\mu)-1\ge1/(20B\mu)\) multiples of \(2B\) for \(B\mu\le1/20\).
A squarefree quotient removes at most one factor of two, so all contributing columns are multiples of \(B\) and are at most \(M\).
The resulting lower bound is uniform even with repeated circle roots and includes \(B=1\).

Integrating the initial-interval indicators gives the sign \(-ij\) in the moment formula because the total mass difference is zero.
Finite orthogonal projection in probability arclength bounds the sum over positive frequencies by \((2\pi E_0)^2\) after restoring angular measure.
The monotone secular function has one zero in each interval complementary to the poles, and only the zero above four is removed from the trace list.
The remaining lifts alternate on each open semicircle, so splitting a short arc or taking the complement of a long arc costs at most two counts.
The norm loss is at most \(4\pi\) on any progression.
Taking \(c_1\) below the absolute smallness threshold with the original lower norm at least \(8\pi\) preserves half that norm.
For \(B\le c_1 q\) one has \(B\mu<c_1\) and \(1/(B\mu)>q/B\), proving (6).

### Varying the cover and the full degree

Reversal and conjugation give disk factors even for repeated roots of \(A\).
Their argument derivatives add with multiplicity, and the geometric series gives mass one and moment \(w^j\) for each kernel.
The powered ratio makes \(nt=m\) turns and takes neither target at \(1,-1\).
The two targets give exactly \(2m\) simple preimages and at most two counts of error on each half-open arc.
The mass \(2m\) and moments \(2t p_j\) therefore enter (10) with discrepancy at most \(2+E+2\).

Failure of a uniform positive lower bound in (4) gives a sequence with \(\mu n(1+E)^2\to0\), hence \(\mu\to0\).
The exterior trace is an algebraic integer strictly between four and five, hence irrational with minimal degree \(d\ge2\).
An interior real embedding makes the quadratic discriminant negative, proving degree \(2d\) for the Salem lift.
In v234 the polynomial is \(H_*\) of degree \(d\) and the numerator \(H_*'\) is integral of degree \(d-1\) and nonzero at every root.
Every residue is one, so \(N=d,\ \alpha=1,\ s=0,\ B=d\) in that theorem.
Both little-oh conditions hold regardless of padding in \(H\).
In the determinant estimate of v234 the powered Salem orbits have full size and distinct exterior roots, with no torsion overlap or separator costs here.
With \(r=\lfloor2^{-1/3}\mu^{-2/3}\rfloor\) and \(k=\lceil\sqrt{2r}\rceil\) in v234, division by \(dr^{3/2}\log r\) gives limits \(2\sqrt2\) and \(1/\sqrt2\) for the prime and exterior terms, while \((k^2+r)/r\to3\).
The remaining factor \((2/3)2^{-1/6}\) converts \(1/\sqrt2\) to \(2^{1/3}/3\) in (11).
Thus \(m+1\ge d\) forces \(m\mu^K\to\infty\) for each fixed \(K>0\), while \(n\le\mu^{-1}\) and \(1+E\le\mu^{-1/2}\) eventually.

For (12) the full lift is squarefree because distinct traces give disjoint pairs and none is an endpoint.
Exactly \(4m+1\) unordered pairs involve \(\tau\) or \(\tau^{-1}\), each at distance at most three.
Removing their squared differences from the absolute discriminant, which is an integer at least one, leaves a product at least \(3^{-2(4m+1)}\).
The factor two in the ordered sum is required.
At \(s=e^{-1/m}\) the diagonal costs \(2m\log(1/(1-s))\), and the off-diagonal correction is at most \(-m(2m-1)\log s\).
Absolute convergence and \(s^j\ge e^{-1}\) through \(n\le m\) yield (12) for all circle roots together.

In (13) the weighted first moments cost \(\sqrt{\sum_{j\le n}1/j}\) times the square root of (12), and the error costs \(\sqrt n\) times the square root of (10), both divided by \(2t\).
Since \(\log n\) and \(\log(1+E)\) are both \(o(\log m)\), this yields \(\varepsilon\le m^{-1/2+o(1)}\).
The exponential estimate through the actual degree \(n\) bounds the sum of all nonconstant coefficient moduli by \(m^{-2/5}\) eventually.
The root equation gives the same bound on each \(\lvert w_i\rvert^n\), so \(2t\lvert p_j\rvert\le2m^{-1/5}\) uniformly from \(3n\) onward.
Summability of \(j^{-2}\) and (10) give (14).
The least dyadic \(B\ge3n\) satisfies \(B<6n\) and \(B\mu\to0\), so the entire finite sum in (5) lies in this tail.
The two bounds force \(\mu n(1+E)^2\) away from zero, a contradiction without a fixed-cover limit.

### Denominators at fixed measure

I obtained \(11,-1,1,-1,-1,1231/1296\) at the six test points of the quartic.
The four sign changes locate all its roots, including the exterior one strictly below \(13/6\) in \(Y\).
Modulo two there is no linear factor and the quadratic remainder is \(Y+1\), proving irreducibility.
The recurrence gives precisely the grid of order \(2(m-2)\) with both endpoints deleted.
The quartic cannot share a factor with the path polynomial since all path roots are interior.
Adding the six circle roots of the quartic to the reduced grid gives a bounded arc error against \(2m\nu\), and \(\sup\lvert P_{1/m}-1\rvert\le2/(m-1)\) gives the same uniform conclusion for \(\omega\).
Thus \(E=O(1)\) with \(q=2\) and the same positive \(\mu\) for all the stated lengths.

Strict positivity persists from the interior nodes for small positive exterior weight.
For each \(j<m\) the size-\(j\) system at \(j\) fixed nodes is invertible, so the coefficient error under the extra weight is \(O(\epsilon)\).
The fixed-node contribution is quadratic in that error and the extra node contributes to first order, giving that node as the limiting diagonal.
There are at least two possible extra nodes even for \(j=m-1\), and \(Q_0=1\) gives the same test for \(j=0\).
Thus the rational functions are nonconstant, and their finitely many forbidden levels in \((0,4)\) and the derivative-weight coincidences cannot exhaust the open set.
Interpolation at all distinct nodes, approximation and common positive scaling preserve the strict conditions.

The squared difference product \(N_0\) is a symmetric integral polynomial in the nodes, so it is an integer and reduces with multiplicities.
Every prime dividing \(N\) gives \(\bar F=1\), and every other prime preserves distinct values and hence distinct nodes, allowing at most one simple common root.
Monic remainders commute with reduction, and the column \(j=m-l\) detects every nonzero remainder of degree \(l\), including \(l=0\).
A left kernel would therefore require a nonzero polynomial of degree below \(m\) divisible by one of degree at least \(m\).
This proves simultaneous primitivity for the moments in (15).
The scaled weights converge for fixed \(m,F_0\), so the three positive leading growth rates have powers \(1,m,m-1\) of \(N\).
The actual diagonals are rational by the integral moments and avoid every reduced denominator at most \(R\).
The full positive Gram form gives the specified last diagonal and squared edge \(h_m/h_{m-1}>0\) and recovers \(H\).
Here \(s_0>R\ge2\) excludes the affine prefixes.
Shifting by two and changing signs of basis vectors preserve the diagonal denominators, which divide the respective \(\Lambda_{jj}\).
Common scaling of the two rational forms gives such a pencil and keeps its diagonal metric distinct from the power-basis Hankel matrix.

### Source coverage and limits

I matched the prefixes through lines 719 and 730 of C917 v233 and v234 and lines 294 and 647 of C147 v232 and v237, each with one final LF, to the digests in R2015, R2022, R2050 and R2056 respectively.
The earlier valuation attribution issue in R2050 concerns a pullback argument unused here.
The present pre-assessment body of C917 v80 differs from the digest in R1613, and its decision records later attribution additions.
I checked the current ordinary Vandermonde identity directly and used the earlier finding only for that identity and its citation.
I checked the actual v176 argument and the scope of R562 v1869 without assuming a historical byte match.
The dyadic restriction, use of the whole multiset and extension to even \(t\) and reducible covers are checked here.

I used the recorded source inspections at the precise scopes below, without a new audit of the original external proofs or a formal verification.
The mathematical inputs support the stated conclusions without a priority or contributor-history inquiry.
The restrictions allow growing \(n\) or growing discrepancy, and the example keeps the measure fixed.
Success at arbitrarily large \(q\) would supply small positive total logarithmic measures, whereas exclusion beyond a common threshold would cover the Salem signature alone.
Neither alternative of the unrestricted Task follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted quantifiers and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual objective and unchanged alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, with no degree normalization or completion claim. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v235.md#statement) | Entire claim, primitive prefix, site conventions, simultaneous parameters, strict roots, both lifts and total logarithm in (1). |
| [Finding](#finding) | [Endpoint statements](../../claims/Yin_C_G0917_v235.md#fibers) | Every expanding monic integral cover and even exponent, degrees and signs in (2), either end in (3), unnormalized counts and uniform (4). |
| [Finding](#finding) | [Dyadic statements](../../claims/Yin_C_G0917_v235.md#dyadic) | Multisets with repetitions, simple exceptional pair, cutoff, absolute thresholds, all admissible dyadic steps and both prefix conclusions. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0917_v235.md#proof) | Complete argument and division of hypotheses between the exact endpoint, dyadic and free endpoint assertions. |
| [Finding](#finding) | [Jacobi compression](../../claims/Yin_C_G0917_v235.md#the-jacobi-matrix-of-the-prefix) | Available moments, positivity, recurrence, determinants, simplicity, both endpoint residues and the primitive minors. |
| [Finding](#finding) | [Integer numerators](../../claims/Yin_C_G0917_v235.md#resultants) | Truncation at infinity, both Krylov determinants, scaling powers in (7) and the empty minor. |
| [Finding](#finding) | [Reduction at three](../../claims/Yin_C_G0917_v235.md#mod-three) | Centering, primitivity, identification of \(D\), primitive factors after division by content and the reduced multiplication map. |
| [Finding](#finding) | [Dyadic rows](../../claims/Yin_C_G0917_v235.md#crossing) | Formal integrality and (8), crossing, divisor errors, row sum, squared norm, row count and column support through \(M\). |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G0917_v235.md#arcs) | Signed differences of equal mass, normalization of (9), endpoints, alternation, loss \(4\pi\) and the choice of \(c_1\) in (5)–(6). |
| [Finding](#finding) | [Free endpoint](../../claims/Yin_C_G0917_v235.md#free) | Entire contradiction for (4) with simultaneous variation of every parameter and without (3). |
| [Finding](#finding) | [Argument counts](../../claims/Yin_C_G0917_v235.md#poisson) | Disk moments, multiplicities, two targets, full turns and the discrepancy \(E+4\) in (10). |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0917_v235.md#degree) | Trace minimum, quadratic degree, exact signed test, constant in (11), padding and growth on the contradicting sequence. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0917_v235.md#discriminant) | Squarefreeness, ordered pairs, smoothing scale, diagonal and off-diagonal costs and (12) on all circle roots. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0917_v235.md#tail) | Both terms of (13), varying-degree coefficient bound, powers from \(3n\), (14) and the final dyadic choice. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0917_v235.md#example) | Every dyadic \(m\ge4\), quartic tests, disjoint path grid, bounded discrepancy, \(q=2\) and fixed positive measure. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0917_v235.md#weights) | Every integer \(R\ge2\), nonconstant diagonals, open exclusions, (15), all primes simultaneously, determinant growth, completion and diagonal metric. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v235.md#scope) | Actual support and comparisons, dependence on the two identities, remaining quantifiers and the Salem restriction. |
| [Finding](#finding) | [C917 v233 statement](../../claims/Yin_C_G0917_v233.md#statement) | Identification of \(G^+\) with its \(B\), same primitive minors, last cofactor and shifted root window. |
| [Finding](#finding) | [C917 v233 compression](../../claims/Yin_C_G0917_v233.md#proof) | Finite pairing, \(h_{m-1}=D/D'\), last coordinate and squared coupling convention. |
| [Finding](#finding) | [C917 v233 coefficients](../../claims/Yin_C_G0917_v233.md#arithmetic) | Cyclic quotient and final moment give the whole translate (3) in both directions for \(\beta>0\). |
| [Finding](#finding) | [C917 v233 endpoints](../../claims/Yin_C_G0917_v233.md#transfer) | All three strict signs for the same pair and total measure of the lift. |
| [Finding](#finding) | [C917 v233 inverse](../../claims/Yin_C_G0917_v233.md#inverse) | Positive weights on a prescribed squarefree trace, reduction of value differences, rectangular rank and recovery of \(H\). |
| [Finding](#finding) | [C917 v233 calibration](../../claims/Yin_C_G0917_v233.md#calibration) | The first edge gives \(s_0=3w_1=2\), the only affine comparison used. |
| [Finding](#finding) | [C917 v233 scope](../../claims/Yin_C_G0917_v233.md#scope) | Both directions of the fixed-\(q\) Salem equivalence and exact negation of the unbounded supply. |
| [Finding](#finding) | [C917 v233 selection](../../claims/Yin_C_G0917_v233.md#decision-two-parameter-integral-completion) | Selected statement, arithmetic, spectral and inverse arguments and their adoption of R2015. |
| [Finding](#finding) | [R2015](Yin_R_G2015_v1.md#finding) | Independent coverage of those v233 inputs, including the affine starting moment and Salem scope, before the new denominator exclusions. |
| [Finding](#finding) | [C917 v234 hypotheses](../../claims/Yin_C_G0917_v234.md#statement) | Degree, strict exterior interval, shifted variable, total logarithm and asymptotic scale. |
| [Finding](#finding) | [C917 v234 signed test](../../claims/Yin_C_G0917_v234.md#sign-test) | Exact use of (1) with \(H_*,H_*'\), all \(d\) residues equal to one, zero changes, unit degree ratio and maximum \(d\). |
| [Finding](#finding) | [C917 v234 minimum](../../claims/Yin_C_G0917_v234.md#separators) | Real embedding and empty separator product on the full minimal orbit. |
| [Finding](#finding) | [C917 v234 powers](../../claims/Yin_C_G0917_v234.md#powers) | Distinct full degree orbits, no extra torsion nodes, multiplicities and prime factors of the determinant in this application. |
| [Finding](#finding) | [C917 v234 distances](../../claims/Yin_C_G0917_v234.md#distances) | Upper estimate (14) with no marked traces and \(\Pi=1\). |
| [Finding](#finding) | [C917 v234 rows](../../claims/Yin_C_G0917_v234.md#graph) | Empty graph, normalized derivative norms and total exterior logarithm. |
| [Finding](#finding) | [C917 v234 growth](../../claims/Yin_C_G0917_v234.md#finite) | Prime sums and scaling of (17) for \(\alpha=1,\ s=0\), including the exact liminf constant. |
| [Finding](#finding) | [C917 v234 source roles](../../claims/Yin_C_G0917_v234.md#sources) | Local determinant formulas and prime counting input relevant to this specialization. |
| [Finding](#finding) | [C917 v234 selection](../../claims/Yin_C_G0917_v234.md#decision-sign-changes-and-unweighted-lattice) | Selected sign theorem and its independent support, without importing the other lattice conclusions. |
| [Finding](#finding) | [R2022](Yin_R_G2022_v1.md#finding) | Independent coverage of v234 (1), the determinant, powering, prime asymptotics and limiting constant at the stated hypotheses. |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Taylor coefficients cancel the within-node factors before transposition in v234. |
| [Finding](#finding) | [C230 v1 arithmetic](../../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | Frobenius congruence and unsquared resultant for the full \(2d\) conjugates before raising to power \(k\). |
| [Finding](#finding) | [C230 v1 selection](../../claims/Yin_C_G0230_v1.md#decision-complete-retained-proof-adoption) | Finite formulas only, with the original relationship retained. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-review of the finite determinant and arithmetic factors, distinct from R2022's independent use. |
| [Finding](#finding) | [C904 v176 statement](../../claims/Yin_C_G0904_v176.md#statement) | Original angular energy for a Salem minimum without the new progression constraint. |
| [Finding](#finding) | [C904 v176 exponents](../../claims/Yin_C_G0904_v176.md#integrality) | Integer Euler product of the full reciprocal polynomial and the Möbius normalization. |
| [Finding](#finding) | [C904 v176 operator](../../claims/Yin_C_G0904_v176.md#operator) | Short-interval row bound on any subset, with the diagonal included. |
| [Finding](#finding) | [C904 v176 crossing](../../claims/Yin_C_G0904_v176.md#crossing) | Larger solution, interval width and bounds for proper divisors. |
| [Finding](#finding) | [C904 v176 selection](../../claims/Yin_C_G0904_v176.md#decision-integral-crossing-discrepancy-adopted) | Adopted single-minimum estimate and actual reviewed arguments. |
| [Finding](#finding) | [R562 v1869](Yin_R_G0562_v1869.md#finding) | Independent earlier crossing and row estimate only, with the new multiset and column restrictions checked here. |
| [Finding](#finding) | [C147 v232 fibers](../../claims/Yin_C_G0147_v232.md#fibers) | Reciprocal centering, content test, angular derivative and endpoint removal under the original hypotheses. |
| [Finding](#finding) | [C147 v232 selection](../../claims/Yin_C_G0147_v232.md#decision-real-resultants-and-torsion-orders) | Original dyadic fiber calculation only, excluding any reliance on eventual irreducibility. |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Independent coverage of primitivity and angle counting, with the valuation attribution outside the use here. |
| [Finding](#finding) | [C147 v237 endpoint](../../claims/Yin_C_G0147_v237.md#statement) | First resolvent in (3), positive orientation and diagonal metric convention after shifting by two. |
| [Finding](#finding) | [C147 v237 fiber](../../claims/Yin_C_G0147_v237.md#annular) | Original (4), leading coefficients and fixed irreducible cover with dyadic exponent. |
| [Finding](#finding) | [C147 v237 fixed cover](../../claims/Yin_C_G0147_v237.md#fixed-cover) | Cover-dependent threshold and prescribed companion in (7) for comparison only. |
| [Finding](#finding) | [C147 v237 pencil](../../claims/Yin_C_G0147_v237.md#proof) | Rational monic basis and simultaneous denominator clearing of the two forms. |
| [Finding](#finding) | [C147 v237 recurrence](../../claims/Yin_C_G0147_v237.md#transfer) | Ordinary path continuants with unit squared edge and zero diagonal. |
| [Finding](#finding) | [C147 v237 angles](../../claims/Yin_C_G0147_v237.md#inertia) | Two targets and unit count error per target on an interval, extended to arbitrary arcs locally. |
| [Finding](#finding) | [C147 v237 selection](../../claims/Yin_C_G0147_v237.md#decision-jacobi-and-bezout) | Distinction between the general Jacobi comparison and the fixed companion bound. |
| [Finding](#finding) | [R2056](Yin_R_G2056_v1.md#finding) | Independent earlier endpoint, metric, path and angle checks within the hypotheses of v237. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Ordinary square Vandermonde identity on distinct real eigenvalues, by alternation and coefficient comparison. |
| [Finding](#finding) | [C917 v80 selection](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Later attribution changes and precise extent of reuse. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent determinant calculation and Krattenthaler (2.1), page 5, at the square power matrix only. |
| [Finding](#finding) | [L167 discriminant](../../ledger/Yin_L_G0167_v1.md#actual-powered-salem-discriminant-energy) | Ordered circle differences for a powered minimum, with integrality checked separately here on the full squarefree lift. |
| [Finding](#finding) | [L167 regularization](../../ledger/Yin_L_G0167_v1.md#2-regularization-diagonal-energy-and-the-actual-product) | Logarithmic series, diagonal cost and off-diagonal correction in (3)–(4) for comparison. |
| [Finding](#finding) | [Smy08 total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Recorded product convention with multiplicities and leading coefficient, without the unrelated resultant assertion. |
| [Finding](#finding) | [Smy08 Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree at least four, one reciprocal pair off the circle and all remaining conjugates on the circle. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Squared unordered differences for a monic polynomial only. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | Recorded finite symmetric spectral theorem and Rayleigh extrema in orthonormal coordinates, with simplicity proved locally. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant normalization with leading coefficient raised to the degree of the second polynomial, including a constant second polynomial. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel with probability arclength and unit mass, with the moments verified by series. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 on distinct real nodes and leading coefficients of the product basis, without any spacing condition. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#ked07-u001) | Theorem 4 at modulus one with fixed error exponent above one in v234, at recorded statement scope without an effective threshold. |
