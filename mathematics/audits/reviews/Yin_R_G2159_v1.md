---
author: Yin
---

# Independent review of the local energy bound for a Salem error block

## Finding

At 2026-12-26T11:21 UTC I found the full [C933 v142 proposition](../../claims/Yin_C_G0933_v142.md#statement), its proof and its stated consequences supported.
I found no gap, including for arbitrarily close neutral roots and overlapping quiet intervals.
The separated pulses give an order \(d^2\) lower bound for the energy of the specified unrounded lift.
The argument leaves open the cost after a general integral correction and makes no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I checked the entire working candidate, lines 1–407, all 20,735 bytes, with SHA-256 `443217D366DBC30B06BC725A676A0A57B0A62D766B6A954F4F4C364F83386114`.
The review covers this text before any assessment.
I received the fixed input, the original objective, the questions to check and the main agent's startup and allocation facts.
I formed my initial findings from the candidate and the relevant mathematical passages of its local inputs before reading source inspection evidence, input decisions or earlier reviews.
I used no development dialogue, author defense, drafts, profiles, coordination lists or other routes.

### The two observations and the interpolating polynomials

For the forward shift, multiplying \(A_\beta(j+1)-\beta A_\beta(j)=w_j\) by \(\beta^{t-1-j}\) cancels every interior observation on summation.
The first error has weight \(\beta^{t-1}\) and the last has weight one.
The \(L\) zeros starting at \(a=-L\) or \(t\) give the powers through index \(L\), since the last step uses \(w_{a+L-1}\).
Thus the contribution of time \(0\) in (4) carries the phase \(z^{t+L}\) at \(-L\), and every multiplier of degree at most \(L\) evaluates at \(z\) on the observation at \(a\).
This uses the original errors of the given lift throughout.

With the inner product linear in the first variable the residual is \(b(z)-F_q(z/v)b(v)\).
Its first two coordinates cannot both vanish for \(z\ne v\).
Pairing \(b(X)\) with the normalized residual gives a polynomial, zero at \(v\), bounded by one on the circle and equal at \(z\) to the positive residual norm.
In particular the divisor \(X-v\) is exact even when \(z\) and \(v\) are very close.
For \(d=4\), \(q=2\) and \(p_{z,v}(z)=|z-v|/2\), so the normalized quotient in (6) is constant one and \(B_z=2\).
In general the degree is bounded by
\[
  2(K-1)+(d-3)(q-2)
  \le (L+d^2)/2-7d/2+4\le L.
\]
At \(z\) all normalized factors are one.
In \(T_zR_z\) the \(d-3\) other neutral linear factors cancel the divisors, leaving the two real factors bounded together by \(2(1+e)\) and giving (7).

### The product and the sampling weights

For \(qs\ge4\) the excess in (9) is \(s^2|F_q|^2/(1-|F_q|^2)\le16/(3q^2)\).
For \(qs<4\), each \(1\le h\le\lfloor q/2\rfloor\) has \(h|\theta|\le\pi\), so the chord of the \(h\)-th power is at least \(2hs/\pi\).
The \(q-h\) pairs at distance \(h\) in the squared sum contribute \((q-h)|1-\xi^h|^2/q^2\) to the deficit.
Summing just this range gives \(1-|F_q|^2\ge 2q^2s^2/(81\pi^2)\), sufficient since \(81\pi^2/2<64\pi^2\).
There is no lower cutoff on \(s>0\).

For every ordered pair \(z\ne v\) the squared comparison factor is
\[
 r^{-1}|1-rz\overline v|^2=s^2+(1-r)^2/r,\qquad (1-r)/\sqrt r\ge A/d.
\]
The bound from (9) on the squared cost is \(s^2+4C_0/d^2\), at most \(A^2/(4d^2)\) for \(s\le 1/L\).
Each such neighbor therefore saves a factor \(1/2\) in the unsquared cost.
Exactly \(M_z-1\) neighbors qualify, which absorbs \(\sqrt{M_z}\) also when \(M_z=1\).
The absolutely convergent logarithmic expansion over all ordered pairs has terms \(-r^h|\sum_z z^h|^2/h\).
Removing the diagonal costs \((1-r)^{-m}\), and the \(m(m-1)\) remaining radial factors contribute \(r^{-(m-1)/2}\) after taking the \(m\)-th root.
Thus the bound in (8) is at most \(e^A(1+d/A)=O(d)\) with an absolute constant.

The real coefficients of \(U_a\) ensure that pairing with \(\overline{U_a}\) gives \(\sum_k [X^k]\,(T_zR_z)u_{a+k}\) with the correct direction of the shift.
Splitting \(|F_K|^2\) between the two Cauchy–Schwarz factors gives exactly \(J_{a,z}/K\) in the squared estimate apart from the factor in (7).
In one angular interval of width \(1/L\) on one side of \(\xi\), all \(b\) occupants count one another and themselves, so the total weight is at most one.
In interval \(j\ge1\) the chord to \(\xi\) is at least \(2j/(\pi L)\), so the geometric sum gives \(|F_K(\xi/z)|\le \pi L/(Kj)\le8\pi/j\).
Assigning angle zero and the antipode once, the two sides together cost at most \(2(1+\sum_{j\ge1}(8\pi/j)^2)\).

Each list has length \(L+d\le n\).
Its Parseval sum is at most \(E_I\), even if both lists cover the entire period, as can happen at \(n=L+d\) and \(t\le d\).
The two sums together cost at most \(2E_I\), independently of the separate factor two in squaring the difference (4).
The condition \(n\ge L+t\) keeps the error block outside each quiet interval while allowing the quiet intervals to coincide.
Consequently
\[
 \sum_z\frac{|W(z)|^2}{B_z^2M_z}
 \ll K^{-1}\sum_z\frac{J_{-L,z}+J_{t,z}}{M_z}\ll E_I/L .
\]
Applying the arithmetic–geometric mean inequality to the \(m\) weighted squares and restoring the product costs gives \(O(d^2 E_I/(mL))=O(d E_I/L)\) in (12).
For \(t=1\) all \(m\) evaluations are \(w_0\), giving the stronger estimate directly.

### Integrality, centering and cyclic covers

For either real embedding, \(\sum_k|[X^k]R_\beta|\le\prod_{\gamma\ne\beta}(1+|\gamma|)\le2^{d-1}e^\mu\), with at most one exterior factor.
Both endpoint observations use entries of modulus at most \(\sqrt{E_I}\).
The two endpoint differences cost \((1+e^{\mu t})(1+e^{-\mu t})\le4e^{\mu t}\) together, giving (13).
The power basis makes multiplication by \(W\) integral modulo monic \(P\), and irreducibility makes it invertible over \(\mathbb Q\) when \(P\nmid W\).
Evaluation over \(\mathbb C\) yields its determinant as the product over all \(d\) roots, including both members of each neutral pair.
The exponent of \(E_I\) is \(1+m/2=d/2\).
If \(C\ge1\) is the absolute constant in (12), then \(2^{-4}e^{-4\mu/d}C^{-m/d}\ge 1/(16eC)\) after rearrangement.
This proves (2) with the stated power of the resultant and the loss \(e^{-2\mu t/d}\).
The union convention gives \(E_I\le E(u)\).

For \(|u|\le1/2\), the chord and tangent bounds for sine give \(2|u|\le|\sin(\pi u)|\le\pi|u|\).
The identity \(1-\cos(2\pi u)=2\sin^2(\pi u)\) gives both bounds in (14) for centered coordinates, including ties.
Only the upper bound holds for every lift.
Changing the sign at a tie preserves the energy and changes the errors because \(P(S)\) is invertible over the reals.
Indeed no root of \(P\) is a root of unity by irreducibility and \(\alpha>1\).
At \(L=d^2\) the power of \(L/d\) is \(d\,d^{-2/d}\), with \(d^{-2/d}\) uniformly positive.
The length in (15) costs at most a factor \(d^{1-\delta}\), giving the stated \(d^\delta\), in particular \(\sqrt d\) for \(\delta=1/2\).
A nonzero single error has \(|w_0|\ge1\) and costs at least a constant times \(d\).

Each covered block has \(n-t\ge L\), including the case of one block.
In (16) the term for \(w_{a+j}\) acts by \(S^{-j}e_a=e_{a+j}\).
When all block polynomials are divisible by \(P\), summing the shifted integral quotients gives an integral vector \(v\) with \(P(S)(u-v)=0\), forcing \(x=0\).
The empty sum gives the same conclusion.
Thus a nonzero point has at least one applicable block.
For \(u=e_d\), the errors are \([X^{d-j}]P\) at \(0\le j\le d\) and zero elsewhere when \(n\ge L+d+1\).
Here \(W=P\) and \(E(u)=1\) for arbitrarily large \(L\), so quiet intervals alone cannot give the positive bound obtained by replacing the resultant modulus by one.
For addition, if the next start is \(a+t+g\), its enclosing interval starts at \(a+t+g-L\), strictly after \(a+t+L+d-1\) when \(g\ge2L+d\).
This also checks the cyclic last gap.
The covering argument for a single applicable block requires no additivity.

I accept the stated Vou96 Corollary 2 from the cited inspection of the author manuscript, §1, pp. 1, 3–4.
The degree is that of the nonzero nontorsion number \(\alpha\), and \(d\,h(\alpha)=\log M(P)=\mu\) in the total natural logarithmic convention.
Hence \(\mu>2/\log^3(3d)\) forces \(d\to\infty\) along any hypothetical shrinking sequence and gives
\[
  \log(1/\mu)/\mu=O\big(\log^3(3d)\log\log(3d)\big)=o(d^\delta)
\]
for every fixed \(\delta>0\).
For a centered nonzero point under the stated cover and common length bound, (14) gives \(D(x)\ge8E_I\gg d^\delta\) from just one block.
This proves the claimed divergent ratio without a bound on the number of blocks.

### Cyclic order and separated pulses

Translation commutes with the shift.
At index \(rj\) both \(S^r\Pi_r u\) and \(\Pi_r S u\) give \(u_{j+1}\).
Coprimality alone makes the powers of \(S^r\) exhaust the shifts and preserves the generated subgroup under this permutation.
The point, energies, cosine sum and windows correspond in step \(r\).
With unit steps \(P(X^r)\) has \(r\) exterior roots for a positive representative \(r>1\), so the Salem estimate cannot be inferred for newly contiguous positions.
For reversal the reciprocal identity gives \(w'_j=w_{-j-d}\).
The start \(-a-t+1-d\) reverses the order within the block and the two windows exchange under reflection.
The factor \(X^{t-1}\) in the reversed polynomial has absolute norm one and inversion permutes the roots, preserving the absolute resultant.

At \(N=4d^3\) the height bound gives \(d\log(2N)/(N\mu)=O(\log^4(d)/d^2)\).
In C219 v9 the power of each prime dividing \(\binom{2k}{k}\) is at most \(2k\), since the valuation has one floor difference of zero or one for each prime power up to \(2k\).
The lower bound \(4^k/(2k+1)\) therefore gives \(\pi(v)\gg v/\log v\) at \(k=\lfloor v/2\rfloor\).
Divisibility by the primes in \((k,2k]\) gives the upper count by dyadic summation of their logarithms and splitting at the square root.
For sufficiently large fixed \(Q\), subtraction gives \(\pi(QN)-\pi(N)\gg N/\log N\), eventually more than \(d\) primes.

For C933 v113 (7), nonzero fractions for distinct prime denominators have circular spacing at least \(1/(Q^2N^2)\), so a radius \(1/(10Q^2N^2)\) excludes at most one prime per root.
Writing \(\rho=\min(|\beta|,|\beta|^{-1})\) and \(\theta=\arg(\beta)/(2\pi)\), the reduced factor \(|1-\rho^n e^{2\pi i n\theta}|\) for angles outside that radius around every grid point is \(\gg_Q1/N\) by the sine bound when \(\rho^n>1/2\), and at least \(1/2\) otherwise.
Near zero, \(\|n\theta\|_{\mathbb T}=n\|\theta\|_{\mathbb T}\) and \(1-\rho^n\ge1-\rho\) control \(|1-\rho e^{2\pi i\theta}|\) up to an absolute factor, also for the real roots.
The comparison factors multiply to \(e^{-\mu}|P(1)|\ge e^{-\mu}\).
Each reduced factor is at most two, giving the upper bound \(\log|K_n(P)|\le n\mu+d\log 2\).
Thus \(\log|K_n(P)|\sim n\mu\) for a remaining prime without a pressure assumption.

The inverse of \(P(S)\) commutes with every shift, so shifting the class of \(P(S)^{-1}e_0\) generates the entire quotient and \(H_x=Y(S)K_n(P)\).
The geometric sum identity yields \((1-S^{db})K_n(P)\subseteq H_x\).
Since the prime \(n\) divides neither \(d\) nor \(b\), the shift by \(db\) has one cycle.
The kernel therefore consists exactly of the \(|P(1)|\) constant points killed by \(P(1)\).
The logarithmic loss is at most \(d\log 2+\mu=o(n\mu)\), giving the claimed subgroup order and a nonzero point eventually.

The pulses are at \(-jb\) with least spacing \(b\ge4d^2\), including the remaining spacing \(n-(d-1)b\).
Thus the zero gaps are at least \(4d^2-1\ge2d^2+d\).
The \(d\) disjoint windows with \(W_a=1\) give \(E(v)\gg d^2\).
If a centered lift agreed on even one complete window, its energy would be \(\gg d\) there.
Since \(\log(1/\mu)/\mu=o(\sqrt d)\), the hypothesis \(D(x)=o(\log(1/\mu)/\mu)\) forces a change on every window eventually by (14).
A nonzero corrected error with \(d^2\) zeros on each side would itself give the single-error bound, again impossible.
These implications neither supply such a small cost nor transfer the sum of the unrounded lower bounds through the correction.

### Scope of the cited evidence

The LS05 inspection identifies arXiv:math/0409257v2, (2.17) on p. 7 and the positive-time branch of (4.8) on p. 12.
The Salem polynomial is irreducible, noncyclotomic and has unit-circle roots, and the periodic digits are bounded.
Shifting \(z^{\ell-1}/P'(z)\) by \(t-j\) gives the coefficient \(z^{t-1-j}/P'(z)\) of \(z^\ell\).
Thus summation against the digits gives \(W(z)/P'(z)\) with precisely the order of (3).
This is motivation only.
I used the two cited U records for their source evidence and did not open the original PDFs or audit the original proofs.

After the independent derivations I checked the selected decisions and the relevant portions and bindings of R2128, R2130 and R1457.
The first 12,705 bytes of v113 and first 7,904 bytes of v115 match their respective reviewed SHA-256 digests.
The applicable parts are the determinant and generator calculations, the permutation identity and the elementary prime count.
The product-of-differences hypothesis of the prime-period consequence in v113 is unnecessary for the image calculation with this \(Y\).
The prime and strict-record hypotheses in v115 are unnecessary for the permutation identity once coprimality is given.

The comparisons in the closing section correctly distinguish the long recurrence bound, the interval restriction and the trace multiplier norm from the block estimate.
In v127 (18) one integral correction changes the representative while preserving the class, and v137 (20) minimizes over those corrections.
Here subtraction of \(k\) changes the errors by \(-P(S)k\), so the support need not persist.
I checked these comparisons at their cited interfaces only.
The allocation and authorship history supply no mathematical premise.
This review covers the intermediate result and does not assess completion of the original Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v142 statement](../../claims/Yin_C_G0933_v142.md#statement) | Salem signature, total measure, arbitrary lift, interval and period hypotheses, (1)–(2) and the one-error bound. |
| [Finding](#finding) | [Endpoint powers](../../claims/Yin_C_G0933_v142.md#powers) | Forward telescoping, all L steps, boundary phase, multiplier evaluation and the source comparison in (3)–(4). |
| [Finding](#finding) | [Individual interpolation](../../claims/Yin_C_G0933_v142.md#interpolation) | Projection convention, exact division, degree including d = 4, normalization and (5)–(7). |
| [Finding](#finding) | [Product bound](../../claims/Yin_C_G0933_v142.md#product) | Both regimes of (9), close neighbors, ordered pairs, diagonal factors and the absolute constant in (8). |
| [Finding](#finding) | [Neutral energy](../../claims/Yin_C_G0933_v142.md#energy) | Fourier pairing, (10)–(12), weighted angular sampling, repeated windows, geometric mean and a single error. |
| [Finding](#finding) | [Real embeddings and determinant](../../claims/Yin_C_G0933_v142.md#resultant) | Endpoint bounds, integrality, nonvanishing, all root multiplicities and exponents in (2). |
| [Finding](#finding) | [Centered consequences](../../claims/Yin_C_G0933_v142.md#centered) | Both directions in (14), ties, (15)–(16), cyclic coverage, divisible example, addition and the shrinking-sequence limits. |
| [Finding](#finding) | [Cyclic order](../../claims/Yin_C_G0933_v142.md#permutation) | Translations, coprime steps, subgroup, unit-step restriction and reversal with the same absolute resultant. |
| [Finding](#finding) | [Separated pulses](../../claims/Yin_C_G0933_v142.md#example) | Prime selection, order, generator, spacings, unrounded energy and both necessary conditions after centering. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0933_v142.md#scope) | Mathematical comparisons, correction, benchmark and limits of the isolated-block estimate. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Natural logarithm of total Mahler measure, full polynomial scope and distinction from a restricted estimate. |
| [Finding](#finding) | [C933 v113 conventions](../../claims/Yin_C_G0933_v113.md#statement) | Forward periodic shift, group, generated subgroup and cosine normalization. |
| [Finding](#finding) | [LS05 edition](../literature/LS05/Yin_U001.md#ls05-u001) | Identified preprint and reported inspection of the central basis and positive-time formula. |
| [Finding](#finding) | [LS05 coordinate](../literature/LS05/Yin_U001.md#exact-central-coordinate) | Equations (2.17) and (4.8), shift direction, phase and derivative in the motivation only. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 with the degree factor restored, applied to the Salem root for both asymptotic comparisons. |
| [Finding](#finding) | [C933 v115 permutation](../../claims/Yin_C_G0933_v115.md#permutation) | Shift intertwining and generated subgroup for a multiplier invertible modulo the period. |
| [Finding](#finding) | [C219 v9 prime count](../../claims/Yin_C_G0219_v9.md#selection) | Only the elementary lower count in a sufficiently large fixed multiplicative interval. |
| [Finding](#finding) | [C933 v113 determinant](../../claims/Yin_C_G0933_v113.md#order) | Lattice order, factorization (6), near-zero factors, exceptional prime count and (7). |
| [Finding](#finding) | [C933 v113 generator](../../claims/Yin_C_G0933_v113.md#index) | Image for an arbitrary integral numerator and constant kernel for a single difference. |
| [Finding](#finding) | [C933 v113 prime specialization](../../claims/Yin_C_G0933_v113.md#prime) | Distinction between the restricted numerator family in (3) and the general image identity. |
| [Finding](#finding) | [C933 v114 comparison](../../claims/Yin_C_G0933_v114.md#statement) | One real recurrence and the subgroup term in (1). |
| [Finding](#finding) | [C933 v115 comparison](../../claims/Yin_C_G0933_v115.md#statement) | Scope of the interval restriction under the prime, growth, record, pressure and energy hypotheses. |
| [Finding](#finding) | [C933 v118 comparison](../../claims/Yin_C_G0933_v118.md#index) | Embedding product and index of the trace multiplier annihilator. |
| [Finding](#finding) | [C933 v127 comparison](../../claims/Yin_C_G0933_v127.md#pressure) | Common corrected representative and unchanged quotient class in (18). |
| [Finding](#finding) | [C933 v137 comparison](../../claims/Yin_C_G0933_v137.md#correction) | Minimum over integral corrections in (20) and distinction from uncorrected cost. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected order and generator arguments and their review. |
| [Finding](#finding) | [C933 v115 decision](../../claims/Yin_C_G0933_v115.md#decision-number-of-error-intervals) | Selection of the permutation argument and its review. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection of the prime-count passage and its review. |
| [Finding](#finding) | [R2128 v1](Yin_R_G2128_v1.md#finding) | Earlier independent coverage of v113 conventions, (6)–(7), image generation and difference kernel. |
| [Finding](#finding) | [R2130 v1](Yin_R_G2130_v1.md#finding) | Earlier independent coverage of the v115 shift and subgroup identities. |
| [Finding](#finding) | [R1457 v1](Yin_R_G1457_v1.md#finding) | Earlier independent coverage of the elementary prime-count bounds in C219 v9. |
