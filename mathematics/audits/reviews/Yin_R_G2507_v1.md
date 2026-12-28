---
author: Yin
---

# Independent review of the error at the first exterior energy crossing

<a id="finding"></a>
## Finding on the full argument of C917 v245

At 2026-12-28T12:37 UTC I found the full argument of [C917 v245](../../claims/Yin_C_G0917_v245.md#statement) valid at its stated scope, including (1)–(13) and their consequences.
For each fixed \(0<\eta<1\), every integral list through the first crossing incurs error at least a constant times \(H\mu^{-1+\eta}\) there.
The constant and the smallness threshold are uniform in the exterior multiset.
The argument permits arbitrary earlier errors and gives necessary conditions for the finite extraction test.
It leaves open the existence of qualifying families and the unrestricted Lehmer problem.

I reviewed the candidate in a separate Codex context for Sheng Yin, the human record author, without participating in proof development.
I formed and reported my initial findings from the fixed text and necessary mathematical passages before consulting dependency assessments or review findings.
I received no development discussion, draft, defense or earlier verdict on the candidate.
The sole intervening change corrected the link for the crossing estimate to [C956 v2, after (6)](../../claims/Yin_C_G0956_v2.md#energy).
Reversing that locator change in memory reproduced the original digest.
The reviewed text after correction comprises lines 1–361 before assessment, SHA-256 `D2B8175A3384928A08DCA8404E73ABD69F18996C5160E811BE8F1A4C2D5B7FC2`.

### Crossing and stopping estimates

Unit weights make every distinct exterior base survive in v104, and the total unsigned depth of the list equals \(\mu\).
In particular the rational generating function for \(m r_m\) has an interior pole, which rules out bounded \(R(m)/m\).
Before and at \(H\), the sum in v104 (4) is at most \(R(m-1)/m<K\), including the empty sum at one.
Thus \(\mu+\sqrt{\mu K}\ll\mu^{\eta/2}\) bounds the maximum and the last squared coefficient adds \(O(\mu^\eta)\) to the normalized energy.
The earlier result on the infimum of a maximum is used only for comparison.

For (4) take \(F=L+2\) and fix \(B>8F+4\) sufficiently large.
There are at most \(s^{2F}\le Y\) extra primes, and every tested index divided by the endpoint is at most one.
In v88 (9) restrict the input to the prefix, since the divisor operators only use indices up to the output.
Together with v88 (10) this bounds both the weighted square sum of \(z\) and the weighted absolute discrepancy by \(D=C s^{o(1)}\), with the loss independent of \(C\).
For the occupied weight in v245 the inequality \(W\le D+\sqrt{WD}\) gives \(W\le3D\), so the first absolute moment is at most \(4D\).
The empty set costs zero, and \(C=0\) forces the zero prefix.

The terms that never stop have at most \(s^{1/2}\) multipliers per input and \(w_s(i)/l\le(i/l)/T\).
Pairing them with the small entries therefore costs \(C s^{-1/2+o(1)}\).
At a first stop the unrestricted later factors cancel their inverses before the output restriction in v101 (9).
Each remaining input is \(i/k\) with \(k>s^{1/4}\), and conjugation by \(\sqrt{w_s}\) gives the majorant \(\tau(k)k^{-1/2+1/\log s}\).
The logarithms of the norm bounds after the first band are at most \(O_{L,B}(2^{j/2}(j+1))-c2^j/(4j(j+1))\) for \(j\ge1\).
The norms are summable independently of \(C,s,T\).
Absorbing half the output energy and bounding the residual by \(O_L(C s^{-1/3})\) proves the stated uniform version.

### Recursion, support and the last coefficient

When \(Q(T)>8KT\), the reverse triangle inequality gives \(Q(T)\le4E(T)\).
Otherwise the large entries of \(y\) cost at most \(4E(T)\) because \(2s_0\max|r_i|\to0\) through \(H\).
In each remaining band above \(\theta T\), the cardinality is at most \(8K s^4/\theta\), polynomial in \(s\) for fixed \(\eta\).
The half-open bands partition the nonzero amplitudes up to \(s_0^{-1}\), and \(w_s(i)/(i/T)\ge e^{-1/2}\) there.
For fixed input \(m\), the contributing scales satisfy \(\log(T/m)/\log s\ge1/4\).
The ratios double backwards, bounding the summed weights by \((m/T)\sum_{j\ge0}\exp(-2^j/2)\).
The total residual after multiplication by \(T\) is \(O_\eta(Q(T)s_0^{-1/3})\), absorbable uniformly.
Rounding a positive cutoff down preserves the estimate by monotonicity of the shortened sum, with both sides zero below one.
At \(H\), substitution into \(HK\le2Q(H)+2E(H)\) gives \(HK\le(6A_\eta+2)E(H)+8A_\eta\theta HK\), proving (2).
The zero list attains the claimed order by (1).

Iteration uses \(E(x)\le E(T)\) at all shorter cutoffs and \(K\theta^{\lceil32/\eta\rceil}\le\mu^{1+\eta}\).
For \(E\le1/16\) a first nonzero integer would contradict \(|y_i|<1\).
For larger \(E\) the ceiling satisfies \(PE\le U\le(P+16)E\).
When \(U\ge T\), (7) gives \(Q(T)\ll_\eta E\) and every index is already at most \((P+16)E\).
Otherwise choose \(P\) using only \(B_\eta\) and the absolute fourth-norm constant, then shrink \(\mu\) to ensure \(Q(U)\le2B_\eta E\).
The extension by zero has tail supremum below \(1/4\) by v88 (3).
At the first later nonzero exponent the integer shift forces modulus above \(3/4\), whereas \(|r_i|+\sqrt{E/i}<1/2\).
This proves the support bound with no restriction on the signs.

The sharp octave estimate in v103 bounds the contribution from \((VU,2VU]\) to the second moment divided by \(T\) by \(O_\eta(VU^2/T)\).
Summing dyadically through \(V<T/U\) costs \(O_\eta(U)\), and the prefix and error cost at most \(Q(U)\) and \(E\), respectively.
For the exterior product every pole has modulus greater than one, so multiplication of the absolutely convergent boundary series gives both coefficient identities, including the term \(d_T\overline{d_0}\) at lag \(T\).
Cauchy–Schwarz bounds the remaining lag sum by \(e^{2\mu}-1\).
The coefficient of \(-zB'\) is \(-Td_T=Tr_T+\sum_{i<T}i r_i d_{T-i}\).
This gives the last bound of (3) since \(e^{2\mu}-1=O(\mu)\), also for \(T=1\).

### Degree and length of a possible observation

In (8) the small-error case has zero integer list.
Otherwise \(E/T\to0\) ensures \(U<T\) eventually, and the extension agrees through \(T\).
Partitioning roots by exact order gives \(j y_j^0=\sum_d m_d c_d(j)\) in v103 notation, with \(|c_d(j)|\le\varphi(d)\).
Distinct orders have disjoint roots, so the reduced degree sum is \(\sum_d\varphi(d)|m_d|\le M\) by integrality.
The normalized prefix is bounded solely in terms of \(\eta\), hence \(M\ll_\eta U\).
At \(Z=\min(T,E/\mu)\), (7) gives \(Q(Z)\ll_\eta E\), and \(\log(Z/U)=\log\min(T/E,1/\mu)+O_\eta(1)\to\infty\).
The comparison in v103 holds at each real length \(V\ge C_0(U+M)\), with the zero multiplicity case immediate.
Discarding a bounded number of initial dyadic lengths still leaves \(\gg_\eta\log(Z/U)\) tests.
The sums of \(V\) below \(i\) and \(i^2/V\) above it cost \(O(i)\) together for \(i\le Z\).
Above \(Z\) the cost is \(O(Z)\) per squared coefficient and the octave tail sums to \(O_\eta(U/Z)\).
This proves the logarithmic gain for both the degree and the maximum, including cancellation in the reduced quotient.

For \(N=2n-1\) with \(n\) a positive integer, \(j|h_j|\le\sqrt{jE(N)}\) verifies the sufficient comparison with \(r_j\).
Under the growth alternative of v14, \(q=\lfloor n/|\Lambda|\rfloor\ge1\) and the Newton recurrence gives a power sum of modulus at least \((e^{qg}-1)/2\) at some \(j\le n\), where \(g\) is the largest depth.
Subtracting \(|\Lambda|+\sqrt{nE(N)}\) still leaves more than \(2n>2D_*\) eventually.
The enlarged observation range through \(N\) is used only for necessity.
On a subsequence \(N\le H\), (8) contradicts (9) since \(2D_*\ge2E(N)/\log2\), and zero error would force \(y=0\).
Hence \(E(N)\gg_\eta HK\), so \(H/E(N)\to0\) and \(E(N)=o(n)\) forces \(N/(HK)\to\infty\).
The bound \(H\max_{i\le H}|r_i|+\sqrt{HE(N)}=o(E(N))\) excludes every \(j\le H\).
Finally \(|r_i|\le2\mu e^{m\mu}\) for \(i\le m\) follows by integrating the real exponential at each depth.
Through \(\log(1/\mu)/(2\mu)\) this gives \(R(m)/m=O(\log(1/\mu))=o(K)\) for every fixed \(\eta<1\), proving the last length restriction without polynomial assumptions.

### The two arc counts

At power one and depth cutoff zero, \(g\le\mu\to0\), the product budget in v124 costs \(O(L/\sqrt{\log L})=o(L)\), and the two transfer quantities in v133 are \(\mu/\lceil2T\rceil\) and zero.
Both choices of \(T\) have \(L=o(T)\), \(Z=T/g\le X\) and \(2Z\le N\).
The original cover is therefore sufficient at both scales.
The second choice meets \(T\le c_*L^{3/2}/\sqrt{\log L}\) eventually.
In the corrected proof the mass in v133 (14) remains on \(\mathcal G_q\) until the omitted small divisors are excluded, so the retained count applies.

Divisor inversion gives \(\mathcal K h=\mathcal K r-k\), and v124 (1) is \((\mathcal K r)_i\) at power one.
The sign in v133 leaves the distance unchanged even at half-integer ties.
For the first count, the squared harmonic weights cost \(O(Z\sum_{j\ge0}2^{-j}(1+j)^2)=O(X)\), and \(Z=c_*X\).
For the second, use exactly \(\mathcal R_Z(c,1)\) in both counts.
The real list \(s_i=i h_i\) gives \(g_i=(\mathcal K h)_i\) and \(E_1(2Z)=E(2Z)\) in v123.
Dividing the lower first moment by the upper factor \(B^{-\beta/2+o(1)}\) and squaring gives \(Z^2 B^{-\beta-o(1)}\).
Here \(B\sim L\) and \((\log L)^2=L^{o(1)}\), as needed for (11).
For the positive singleton, (10) at \(\eta=1/2\) forces \(N/(2X)\to\infty\), and \(E(N)=o(n)\) gives the stated consequence for \(N\).

### Parameter intervals

For positive integer horizons the nearest-integer cells have width \(1/4\) in \(h_i\), and a nonzero code requires \(|h_i|\ge1/8\).
Thus (13) holds even at ties.
Bounding the finite product by its infinite extension uses nonnegative terms and \(2\sum_{b\ge1}b^{-2}<4\), so \(C=68\) suffices for \(W>0\).
Zero budget allows at most one code.
The first range has length at most \(2a\cosh(2a)<1/4\), and integrating the derivative ratio gives the increment factor \(e^{2a}\).
Agreement through \(i\) fixes all proper-divisor terms at \(i+1\).
The next integer difference has modulus at most \((1+e^{2a})/4<1\) for equal codes.
Equality through \(N\) and \(r'_N\ge e^{aN}\) give the asserted interval diameter for each code.
When \(0<M<N\), \(64W<M+1\le2M\) gives \(2\sqrt{W/M}<1/2\).
All later codes vanish, so \(e^{2a}/2+1/4<1\) starts the same induction.
At \(M=0\) all codes vanish and at \(M=N\) the conclusion is immediate.

The two shrinking-parameter regimes give \(\sqrt W/(aN)\to0\), using the eventual decrease of \(\log N/\sqrt N\) in the second.
At fixed \(a\) the stated choice of \(c\) makes the interval lengths summable over \(N\) with the displayed geometric tail.
The set occurring infinitely often has measure zero and \(E(N)\le N\sum_{i\le N}|h_i|^2\) gives the unweighted conclusion for the same parameters.
This measure estimate permits exceptional choices.

### Inputs and source scope

I found the source evidence adequate for these uses.
I checked the selected decisions and the relevant independent findings [R1686](Yin_R_G1686_v1.md#finding), [R1636](Yin_R_G1636_v1.md#finding), [R1665](Yin_R_G1665_v1.md#finding) and [R1667](Yin_R_G1667_v1.md#finding) for the crossing, arithmetic tests, stopping argument and multiplicity comparison.
The proof bodies of v104, v101 and v103 match the recorded digests, and omitting only the two attribution lines in v88 reproduces the R1636 digest.
I used the recorded modulus-one prime estimates in [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) and [Wil74](../literature/Wil74/Yin_U001.md#prime-product) and the finite overlap verification in [v103](../../claims/Yin_C_G0917_v103.md#sources) and R1667 at their stated scopes.
In particular \(V\ge C_0(U+M)\) permits \(M/V\le1/2\) with no positive lower bound on this ratio.

For the arc counts I used [R1720](Yin_R_G1720_v1.md#finding), [R1721](Yin_R_G1721_v1.md#finding) and [R1725](Yin_R_G1725_v1.md#finding) at the real-list upper bound, arc data and repaired lower counts.
The proof bodies of v124 and v133 match the reviewed digests.
The population in this application comes from v133, independently of the conditional sharpness example in v123.
I compared [R1483](Yin_R_G1483_v1.md#finding), [R1484](Yin_R_G1484_v1.md#finding), [R2504](Yin_R_G2504_v1.md#finding) and [R2449](Yin_R_G2449_v1.md#finding) at the inverse operators, normalized product, finite test and elementary crossing comparison.
The qualified singleton converse in R1484 is unused.
I checked the invoked interfaces and the new deductions, relying on the earlier findings for the internal proofs of the established estimates.
I did not re-audit the full external papers, all transitive proofs or any Task completion argument.
This review makes no adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v245 statement](../../claims/Yin_C_G0917_v245.md#statement) | Exterior domain, every signed integer prefix, (1)–(3), uniformity and zero choice. |
| [Finding](#finding) | [v245 stopping](../../claims/Yin_C_G0917_v245.md#stopping) | Full (4)–(5), varying energy including zero, test set sizes, first stop and residual. |
| [Finding](#finding) | [v245 recursion](../../claims/Yin_C_G0917_v245.md#recursion) | All cutoffs of (6), band endpoints, summation, absorption and (2). |
| [Finding](#finding) | [v245 support](../../claims/Yin_C_G0917_v245.md#support) | Iteration (7), both small and large error, order of choices, support and weighted second moment. |
| [Finding](#finding) | [v245 coefficient](../../claims/Yin_C_G0917_v245.md#coefficient) | Boundary coefficients, logarithmic derivative and last assertion of (3). |
| [Finding](#finding) | [v245 degree](../../claims/Yin_C_G0917_v245.md#degree) | Multiplicities, all comparison lengths, tail and logarithmic gain (8) for both quantities. |
| [Finding](#finding) | [v245 threshold](../../claims/Yin_C_G0917_v245.md#threshold) | Observations (9), growth alternative, all subsequences, (10) and explicit lower scale. |
| [Finding](#finding) | [v245 arcs](../../claims/Yin_C_G0917_v245.md#arcs) | Both scales, transfer of distances, real-list bound, (11) and singleton consequence. |
| [Finding](#finding) | [v245 parameters](../../claims/Yin_C_G0917_v245.md#parameters) | Full (12)–(13), uniqueness, endpoint cases, length estimates and almost-everywhere limits. |
| [Finding](#finding) | [v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Unsigned depths, first crossing, unit weights, maximum and comparison with the earlier infimum. |
| [Finding](#finding) | [v104 crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Pole, prefix bound and overshoot under the specialization. |
| [Finding](#finding) | [v88 estimates](../../claims/Yin_C_G0917_v88.md#statement) | Signed extension, normalized energy and (3) at exponent four. |
| [Finding](#finding) | [v88 rows](../../claims/Yin_C_G0917_v88.md#rows) | Restricted matrix (9) on the prefix and loss uniform in the energy. |
| [Finding](#finding) | [v88 tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Separation, target range and linear dependence in (10). |
| [Finding](#finding) | [v88 tail](../../claims/Yin_C_G0917_v88.md#tail) | Uniform fourth norm for the zero extension. |
| [Finding](#finding) | [v101 matrix](../../claims/Yin_C_G0917_v101.md#matrix) | Entry restrictions, additional primes and norm dependence in (3). |
| [Finding](#finding) | [v101 test](../../claims/Yin_C_G0917_v101.md#test) | Prime choice, integral occupancy and refinement of (5). |
| [Finding](#finding) | [v101 stopping](../../claims/Yin_C_G0917_v101.md#stopping) | Factorization (8)–(9), weighted norm and summability independent of the first moment. |
| [Finding](#finding) | [v101 scales](../../claims/Yin_C_G0917_v101.md#summation) | Geometric majorant in (10) with variable starting scale. |
| [Finding](#finding) | [v103 multiplicities](../../claims/Yin_C_G0917_v103.md#multiplicities) | Reduced degree, primitive power sums and both conclusions of (1). |
| [Finding](#finding) | [v103 overlap inputs](../../claims/Yin_C_G0917_v103.md#sources) | Recorded KMY25 v2 estimates for small mass and finite lengths. |
| [Finding](#finding) | [v103 moment](../../claims/Yin_C_G0917_v103.md#moment) | Signed multiplicities and absolute length threshold in (6). |
| [Finding](#finding) | [v103 Fourier comparison](../../claims/Yin_C_G0917_v103.md#fourier) | Lower comparison at each length and sharp octave bound. |
| [Finding](#finding) | [C909 v8 product](../../claims/Yin_C_G0909_v8.md#arithmetic) | Analytic product and boundary normalization alone. |
| [Finding](#finding) | [C909 v14 test](../../claims/Yin_C_G0909_v14.md#test) | Original observation range, error normalization and strict inequalities (1) and (3). |
| [Finding](#finding) | [C909 v14 positivity](../../claims/Yin_C_G0909_v14.md#positive) | Newton sum implication from growth to an integer observation through \(n\). |
| [Finding](#finding) | [C956 v2 energy](../../claims/Yin_C_G0956_v2.md#energy) | Integration and first crossing comparison after (6). |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected power sums and inverse divisor operators on prefixes. |
| [Finding](#finding) | [v123 rows](../../claims/Yin_C_G0917_v123.md#rows) | Exact exponent and restricted index set (1). |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Real primitive coefficients and energy at power one. |
| [Finding](#finding) | [v123 upper count](../../claims/Yin_C_G0917_v123.md#statement) | Both inequalities in (4) for arbitrary real lists. |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Modulus-one prime bound for the product constraint. |
| [Finding](#finding) | [v124 data](../../claims/Yin_C_G0917_v124.md#data) | All scale, angle, modulus and power conditions and the sign in (1). |
| [Finding](#finding) | [v133 data](../../claims/Yin_C_G0917_v133.md#data) | Full retained list, rounding, transfer quantities (2)–(3) and constants. |
| [Finding](#finding) | [v133 counts](../../claims/Yin_C_G0917_v133.md#statement) | Both ranges in (4) for arbitrary exterior multisets. |
| [Finding](#finding) | [v133 retained mass](../../claims/Yin_C_G0917_v133.md#sieve) | Actual restriction on the mass in (14). |
| [Finding](#finding) | [v133 transfer](../../claims/Yin_C_G0917_v133.md#tails) | Divisor exclusion before enlargement, and transfer at depth zero. |
| [Finding](#finding) | [v133 decision](../../claims/Yin_C_G0917_v133.md#decision-count-on-retained-outputs) | Selection of the corrected count and its reviewed scope. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Recorded prime count at modulus one, with logarithmic error exponent three. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Recorded finite prime product at modulus one. |
