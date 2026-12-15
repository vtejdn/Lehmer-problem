---
author: Yin
---

# Independent review of the initial coefficient condition for aligned cyclotomic quotients

<a id="finding"></a>
## The radial lower bound and its consequence for the whole aligned polynomial

At 2026-12-15T06:00 UTC I found (2)–(4) of [G0345 v927](../../claims/Yin_C_G0345_v927.md#statement) and the theta application supported under the stated hypotheses.
I checked the whole 221-line working file before any assessment append, verifying SHA-256 `1AE9AFFEFED9512EF6A3D76A82E5F65662A57E655F90465CE289E78ADD3F03B3` before reading it.
Yin is the human author of this record.
I was a separate reviewing agent outside proof development and repair, with the fixed input, Task scope and checking instructions, without collaborator dialogue or a prior verdict on v927.
I read v927 first and checked the necessary arguments in G0345 v926 and v901 and G0147 v198.
The v926 read also displayed its appended assessment and reference to R1802 before I finished forming my first findings.
After reaching my own conclusions I opened the earlier R findings and compared their bindings and reasoning with the passages used here.
No local `mathematics/erratum.md` was present.

### The oscillation in (5)

The first gap in the ordered lengths gives \(n_*/n\ge(100B)^{1-B}\), including the case with no gap.
In v926, excluding multiples of at most \(B-1\) primes makes the other first harmonics orthogonal to the selected one over the lifts.
Removing the excluded prime parts costs at most \(2^{B-1}\) in the harmonic sum through \(H\).
The subsequent loss from weighting the admissible terms by \(\varphi(h)/h\) is at most the fraction \(\sum_p p^{-2}\le3/4\) by summing over multiples of each remaining prime.
This works for \(H=2\), for the single row with \(L=1\) and for primes varying with the input.

I checked the restriction of v926 (8) to the smaller denominator range.
The Fourier tail of one log distance has squared norm \(\tfrac12\sum_{d>J_0}d^{-2}\).
The zeroth term of each progression uses the global bound, avoiding division by a possibly small \(r_i/L\).
For index \(j\ge1\) the slope in \(\delta\) is at least \(j\).
Counting periods and using the lift average gives total error
\(O_B(J_0^{-1/2}(1+H^2(n^\rho+\log(2n))))=o(1)\).
Since \(J_0Hv=o(1)\), the nonmultiples of \(h\) stay at distance at least \(1/(2h)\) from resonance.
For the multiples the leading geometric term is \(i/(2\pi d\delta)\), with bounded error even for \(r_i=L\).
The remaining integrated error is \(O_B(H^3v\log(2J_0))=o(1)\).
These estimates use \(\rho\le1/8\) and the same \(V\) on each retained arc.

The plateau exists eventually since \(v/u=n^{\rho/2}\to\infty\), and \(J_\chi\gg_\eta\log n\).
At frequency \(hn_*\), \(J_0\ge h\) and the imaginary part contributes the factor \(1/(2i)\).
The minus sign in the endpoint and the phase of the test give exactly \(-c_*J_\chi/(4\pi i h^2)\) after the \(L\) lifts cancel the Jacobian \(1/L\).
These terms add in one direction, even for negative \(c_*\).
For \(i\ne t\) the character sum over lifts vanishes at the positive first harmonic even for tied lengths.
Constants and conjugate endpoints have shifted frequency of modulus at least \(hn_*\).
Positive harmonics of order at least two have separation at least \(hn_*\) on long rows and at least \(hn_*/2\) through order \(50B\) on short rows.
The variation of \(\chi/\delta\) is \(O(1/u)\) by the two ramps and monotonicity of \(1/\delta\).
Integration by parts therefore costs \(O_B((nu)^{-1}\sum_h\varphi(h)/h^3)=o(1)\) in total.
Even exact coincidences in the remaining short rows cost at most \(1/50\) of the main modulus since \(B\sum_{j>50B}j^{-2}\le1/50\).
The admissible sum proves (5) with uniform onset for fixed \(B,\eta\).

### The cutoff and the two radial endpoints

For \(0\le aM\le1\) the symbol \(w(t)e^{aM|t|}\) is continuous and supported on \([-2,2]\).
The integrals of the absolute second derivatives on the smooth pieces and the derivative jumps at \(0,\pm1,\pm2\) are uniformly bounded.
The sampled second differences thus have absolute sum \(O(1/M)\) by the variation estimate in G0147 v198.
Two summations by parts give the stated decay, and the trivial \(O(M)\) bound handles distances below \(1/M\).
This gives a uniform integral norm and absolute tail \(O(1/(M\lambda))\) beyond \(\lambda\).

Distinct lifted centers have circular separation at least \(1/(LH^2)\), also across zero.
The bound \(H^{-2}\ge n^{-\rho/2}\) makes \(H^{-2}-v>2L\lambda\) eventually.
The local frequency \(-hn_*L\) is an integer in the interval of exact reproduction, even at \(-M\).
After removing its exponential, the remaining constant phase times the extended ramp is \(O(L/u)\)-Lipschitz across the arc endpoints.
Subtracting the exponential with amplitude frozen at \(x\) leaves a difference bounded by \(O(\lambda L/u)\) nearby and by two elsewhere.
Here \(\lambda L/u=n^{-\rho/4}\) and \(M\lambda=Hn^{\rho/4}\), which verifies (6) independently of the size of \(L\).

The full-circle truncation at \(n^2\) in v926 costs \(O_B(1)\), and each geometric sum has integral \(O(\log(2n))\) before the harmonic summation.
Thus the error for \(F_R\) is \(O_B(n^{-\rho/4}\log^2(2n))=o(1)\).
For \(F_S\) the measure of every translate of \(E\) is at most \(n^{-1+3\rho/2}\).
The negative log tail of each binomial has probability at most \(e^{-y}/2\) at depth \(y\ge0\), unchanged by integer dilation or a half-turn.
Integrating the smaller of this bound and the set measure and bounding the positive part by \(\log 2\) justify the translated estimate and absolute integration in the convolution.
The cost is \(O(n^{-\eta/4}\log(2n))=o(1)\), allowing repetitions, inverse factors and \(W=0\).

For each fixed quotient the linear factors have unit-modulus roots, and their normalized logarithms have square-summable coefficients.
Taking real parts gives half the analytic coefficients at positive frequencies, their conjugates at negative frequencies and zero mean.
The radial limit in \(L^2\) agrees almost everywhere with the boundary logarithm by pointwise convergence off the finite singular set.
This step requires no degree-uniform limit.
Since \(Q/(RS)=1+O(z^{2M+1})\) at zero, its normalized logarithm vanishes through degree \(2M\).
The multiplier cancels the radial damping \(e^{-a|m|}\) on the support of \(w(m/M)\), including at \(a=1/M\).
This verifies the convolution identity at every allowed radius.
Evenness transfers the kernel in the bilinear pairing without conjugating the test.
The uniform kernel norm and (5)–(6) now give (2).

### Transfer to total Mahler measure

I checked the radial proof of G0345 v901 (1) directly.
The texts of v926 and G0147 v198 up to the final newline of the mathematical body before each assessment match the hashes in R1802 and R1472.
The corresponding prefix of v901 did not reproduce R1490's working-file hash.
I compared R1490 with the current argument but rely on my examination of the radial sections at the supplied repository revision `6c612ede108739dbeb6fe668bc5aa6ff27e14834`.
The boundary comparison in v926 uses v901 (2) with a degree loss and cannot supply the radial step here.

In the notation of v901 take \(\ell=b,\ s=a\) and identify angular probability with \(dx\) by the change of angle \(2\pi x\).
The aligned degree difference gives \(1\le r\le\deg X\), and the first coefficient \(c\) of \(Q-1\) is a nonzero integer by division by \(X(0)=1\).
Both rows have zero log mean on every radius through one.
Poisson convolution contracts the norm of their difference, including from the boundary by the radial series.
For \(F=1-R\) in v901 the derivative identities give \(\max(|L|,|L-G|)=|G|\max(1,|R|)/|F|\) almost everywhere.
Jensen gives \(0\le m_t(F)\le m(P)\) and \(m_t(G)\ge\log b\).
The left side of v901 (3) is at least \(B(s)-bs\) on the annulus, where \(B(s)=\tfrac12\|F_{Q,s}\|_1\).

The normalized function \(G(tz)/b\) has first nonconstant coefficient \(rct^r/b\).
The scaled Blaschke product for its interior zeros has value one at zero and boundary modulus \(e^{m_t(G)}/b\).
The Fejér weights \(1-j/r\) arise after dividing the derivative coefficient by \(r\), and their polynomial has degree below \(r\), so any constant center drops out.
The kernel \(r^{-1}|\sum_{j=0}^{r-1}e^{iju}|^2\) has mass one in angular probability.
This checks v901 (4) without applying an equal-degree theorem to the two rows.
For the auxiliary scale \(A\) in v901, write \(d=\log A-m_t(G)\) and \(v'=\log(A/N)\).
If \(N=b\) Jensen gives \(d\le v'\).
When \(N=r\) and \(d>0\), the absolute centered norm is \(d+2\int(g_t-\log A)_+\,d\nu\).
Using \(t^r\ge e^{-1}\) and (5) there yields \(e^d\ll e^{v'}(1+d)\), first \(d\le2v'+O(1)\) and then (6) there.

For the auxiliary radius \(\rho'\) of v901 the ratio \(t/\rho'\) stays at distance comparable to \(s\) below one.
The differentiated Poisson kernel has absolute angular integral \(2(t/\rho')/(1-(t/\rho')^2)\).
The boundary log norms for \(Q\) and the zero-free part of \(F\) at \(\rho'\) cost at most \(2B(s/4)\) and \(2(\log2+B(s/4))\), respectively.
Jensen bounds the sum of \(1-|a_j|\) over the removed disk zeros by \(\log2+B(s/4)\).
For a zero of modulus at least \(1/4\), outside angular distance \(s\) the reciprocal distance product integrates as \(O(\int_s^\pi u^{-2}\,du)\).
Inside, the reflected distance is \(\gg s\) and the inverse of the other distance has integral \(O(s)\) over the radial and angular rectangle by polar integration about the zero.
Dividing by the radial length gives \(O(1/s)\) for the normalized average, and both denominator distances are bounded below by positive constants when \(|a_j|<1/4\).
The numerator costs \(O(1-|a_j|)\).
This verifies the joint average for \(L\), whose angular absolute integral alone can diverge at a zero radius, and the separate supremum bound for \(G\).

With \(A=C_1(1+B(s/4))/s\) the joint average of \(|L|+|G|\) is at most \(A\), so concavity bounds the mean logarithm of the maximum in (3) there by \(\log A\).
The supremum bound for \(G\) alone gives the positive log estimate used in centering.
The finitely many exceptional radii do not affect that average.
In the half-weight iteration the scale loss at step \(j\) is \(\log(1/(sN))+j\log4\).
The residual \(2^{-j}B(0)\) vanishes for each fixed input before using the uniform bound from the other terms.
Reinsertion at \(s/4\) gives the two logarithmic terms of v901 (1) with absolute constants.

Taking \(a=1/\max(M,N)\) meets both radius conditions, with \(\Lambda=\log^+(M/N)=0\) when \(M\le N\).
Monicity gives \(m(P)\ge0\), so the logarithmic terms are bounded by a constant times \(1+m(P)+\Lambda\), proving (3).
Under \(N\ge L/n^A\) the bound \(1+\Lambda\le(2+A+\rho/4)\log n\) for \(n\ge e\) allows precisely the stated choice of \(H_0\).
Absorption leaves a constant depending only on \(B,\eta\) in (4), for either sign and with common or repeated factors allowed.

### Theta rows, arithmetic scope and sources

The four residues in v926 (16) are \(k,k+4b,3k+4b,3k+8b\), strictly increasing below \(L\).
The two pairs each sum to \(L\), and the extra factors at \(Ln\) and \(Ln+2b\) give the prescribed degree difference.
The first coefficient of the quotient after the constant is \(-\epsilon\) at \(k<2HnL\).
Both congruences preserve it, and \(2+\tfrac12 n^{1-\eta}\le n^{1-\eta}\) eventually.
Thus \(N=\max(k,b)\ge L/12\), so \(A=1\) works uniformly for \(n\ge12\).
A fixed sufficiently large \(H\) forces at least logarithmic growth, and \(\log\lfloor n^{\rho/4}\rfloor\sim(\rho/4)\log n\) gives the squared logarithm in the lower bound at the largest allowed integer.
Any finite number of additional signed binomials above \(2HnL\) preserves the congruence, subject to the full row hypotheses.

Consequently a bounded-measure sequence of these whole aligned polynomials with \(n\to\infty\) must eventually fail the specified theta congruence for every fixed sufficiently large \(H\) and fixed \(\eta\), if the other hypotheses persist.
This conclusion concerns agreement with the finite truncation.
Agreement with the infinite product alone gives no such inference.
The cutoff observes only a prefix of \(Q\).
The arithmetic application presupposes the actual complete cyclotomic products and uses the total measure of their full aligned difference.
It does not recover the remaining coefficients or certify integrality from the prefix under G0910 v16.
If an individual factor has bounded measure, additivity forces the cofactor's measure to diverge.
No separate lower bound of this order for that factor follows.
Neither alternative of the unrestricted Lehmer contract is established.

I found no unresolved source reliance at these uses.
I accepted the recorded inspections of Den09 for total measure, Hay59 for centered Jensen, Bel17 for cyclotomic integrality and ABR01 for disk Poisson reproduction at their indicated scopes.
The height issue in Den09 and the general display issue in Hay59 do not affect these formulas.
R1490 checks the attribution to CGHR23, Theorem 3.1 and §4, whose general estimate permits dependence on initial values.
The absolute constants used here come from the local calculation.
I used R1802 for the scope of the earlier source comparisons and R1529 only for the product context of v913 (3).
I did not re-audit external proofs, reproduce historical searches, assess priority or perform proof-assistant verification.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Entire candidate](../../claims/Yin_C_G0345_v927.md) | All 221 lines at the verified working-file hash, including the scope of the comparison and the continuation example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v927.md#statement) | The full data, congruence (1), bounds (2)–(4), all parameter ranges, uniformity and dependence of the threshold. |
| [Finding](#finding) | [Continuous test](../../claims/Yin_C_G0345_v927.md#test) | The restricted arcs, weighted projection, all signs, endpoint interference and summation in (5). |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0345_v927.md#cutoff) | Uniform kernel estimates, (6), the two different error controls, logarithm congruence, radial endpoints, pairing and (2). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0345_v927.md#measure) | Alignment, radius, both orders of M and N, the loss in (3) and uniform absorption in (4). |
| [Finding](#finding) | [Theta application](../../claims/Yin_C_G0345_v927.md#theta) | Both congruences, factor budget, first coefficient, both growth rates, arbitrary later factors and the cofactor limitation. |
| [Finding](#finding) | [Signed data](../../claims/Yin_C_G0345_v926.md#statement) | The definitions of R and S, positive indices, weights, repetitions, probability measure and total logarithmic measure. |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_G0345_v926.md#fourier) | The squared tail in (3), integer dilations and the full-circle upper bound for R. |
| [Finding](#finding) | [Endpoint choice](../../claims/Yin_C_G0345_v926.md#endpoint) | Length gap, admissibility and uniform totient sum (4)–(5) through the chosen H. |
| [Finding](#finding) | [Major arcs](../../claims/Yin_C_G0345_v926.md#arcs) | Spacing, Jacobian, truncated sum and integrated absolute error in (6)–(8) on the restricted union. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0345_v926.md#projection) | The phase, lifting, harmonic separation and high harmonic bound of (9)–(10) with the changed weight checked in v927. |
| [Finding](#finding) | [Additional factors](../../claims/Yin_C_G0345_v926.md#tails) | The distribution estimate (12) for every translate of the arc union and either sign. |
| [Finding](#finding) | [Earlier alignment](../../claims/Yin_C_G0345_v926.md#aligned) | Whole-quotient identity and degree-dependent loss in (13)–(14) for comparison only. |
| [Finding](#finding) | [Finite theta rows](../../claims/Yin_C_G0345_v926.md#theta) | Equation (16), residues, signs, lengths, alignment binomials and initial term of the ratio. |
| [Finding](#finding) | [Source comparisons](../../claims/Yin_C_G0345_v926.md#sources) | The recorded Bor24, Bel13 and Nat26 comparisons as context, with the inspection in R1802. |
| [Finding](#finding) | [Sampled multiplier](../../claims/Yin_C_G0147_v198.md#block) | Only the second-difference and kernel estimates following (5), including corners of the symbol. |
| [Finding](#finding) | [Radial inequality](../../claims/Yin_C_G0345_v901.md#statement) | Hypotheses, mean zero, monotonicity and (1) with absolute constants for both signs. |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G0345_v901.md#identity) | The rational logarithmic derivatives, Jensen bounds and annular side of (3). |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0345_v901.md#centering) | Integrality, normalized disk factors, arbitrary center and the two cases of (4)–(6). |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v901.md#annulus) | The differentiated Poisson calculation, zero contributions, normalization and (7)–(8). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v901.md#iteration) | The averaged inequality (9), summable scale losses, pointwise vanishing remainder and final substitution for (1). |
| [Finding](#finding) | [Boundary comparison](../../claims/Yin_C_G0345_v901.md#boundary) | The origin of the degree loss in (2) for comparison with v926 only. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | The probability Fourier convention and square-integrable radial limit just before (2). |
| [Finding](#finding) | [Coefficient method](../../claims/Yin_C_G0917_v5.md#coefficient) | The inner factors, analytic logarithm and Fejér weights adapted locally in v901. |
| [Finding](#finding) | [Infinite product](../../claims/Yin_C_G0345_v913.md#theta) | The four factors in (3) for the comparison with the finite truncation only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, probability normalization, root formula, multiplicities and circle singularities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) for nonzero center values and rational means by separate numerator and denominator formulas. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6, cyclotomic factorization, roots and integrality of the rows. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Pages 12–15, disk kernel, mass and reproduction for harmonic data continuous up to the boundary. |
| [Finding](#finding) | [R1802](Yin_R_G1802_v1.md#finding) | Independent coverage of the v926 arc calculation, binomial error, finite rows and source comparisons. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Independent check of the sampled second differences in G0147 v198 only. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Independent reasoning on v901 (1), the boundary comparison and CGHR23 attribution, with the revision qualification above. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Earlier normalization check for the radial Fourier expansion in G0147 v130. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Earlier independent coefficient and Fejér normalization check for G0917 v5. |
| [Finding](#finding) | [R1529](Yin_R_G1529_v1.md#finding) | Product formula in G0345 v913 (3) and Nat26 convention for context only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rank and domain of the rational observation test for scope comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and retained objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and scope of the original question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers, both alternatives and the limit of the present exclusion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15T05:42 UTC arithmetic observation requirement for scope only. |
| [Finding](#finding) | [Construction scope](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | The 2026-12-15T05:39 UTC distinction between whole products and individual factors only. |
