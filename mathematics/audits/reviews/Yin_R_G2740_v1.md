---
author: Yin
---

# Small lifts, integral errors and two notions of period

<a id="finding"></a>
## Independent review of the line, cycle and window arguments

At 2026-12-29T19:56 UTC I found the full mathematical argument of [C986 v22](../../claims/Yin_C_G0986_v22.md#origin) valid at its stated scope.
I reviewed it as a separate agent for Yin with no role in developing the proof.
I formed and reported my first findings from the supplied text before consulting input decisions, earlier findings or source records.
I received no proof development discussion.
The initial text left the object of the minimum on the line implicit.
I checked that the only edit made it explicit as \(\|u\|_2^2\), with no change of argument.
This finding covers the clarified working file with SHA-256 `060AD5477835522E8208786570227636C4E1D971E54BB2E62CB69A8A968084ED`.
It concerns the intermediate Claim and gives no Task verdict.

### The line and the centered lift

For fixed \(P\), finite convolution preserves square summability, so the integer output has finite support.
With the exponents \(-i\), shifting the summation index by \(j\) gives the multiplier \(\alpha^j\).
Only the boundary terms remain, tending to zero since \(|\alpha|=1\) and each input tail tends to zero.
Monic division after a monomial shift gives an integral Laurent quotient, and injectivity on the bilateral space identifies the input with its coefficient list.
Applying this successively to \(P(S)^{k-1}u,\ldots,u\) works for every \(k\ge1\).
A coordinate vector has nonzero integral output and realizes the minimum one.
The unit circle root is needed here alone.

On the cycle, positive measure and irreducibility exclude torsion roots.
The inverse of the integral matrix is rational, and multiplication by \(P(\zeta)\) preserves the occupied frequencies.
The sign change from the Fourier convention of C933 v152 permutes roots by inversion and leaves their orders and the real rank unchanged.
Voutier gives \(\mu>2/\lambda^3\) for the degree \(d\) minimal polynomial of any root.
Thus the rounded threshold in (1) is at most \(d^2\) eventually and is at most \(n\).
The zero fit bounds \(\mu R_L(u)\) by \(C\), so C933 v167 bounds the order of the very subgroup used in C933 v152.
The latter with \(\max(1,CB)\) yields (6) even at ties.
Fourier inversion gives \(\|u\|_\infty^2\le rE/n=o(1)\), removing ties before identifying the period modulo one with the least common multiple of the occupied orders.

For (7), a nontrivial column relation restricted to the first \(r\) rows of \(W\) would extend under \(Q\) to every row, forcing a nonzero polynomial of degree below \(r\) to vanish at \(r\) distinct roots.
The initial determinant therefore has absolute value at least one.
If \(F\) is the square evaluation matrix, then \((VF)^*VF=nI\) and \(|\det F|^2\le r^r\), giving the stated lower bound.
On the other side \(W=YT(DD^{\mathsf T})^{1/2}\), and projection costs at most \((r+d)E\) in squared Frobenius norm even when columns wrap.
The integral kernel identity with \(r\) rows and the simple roots of \(P\) give the denominator \(|\operatorname{disc}P|\) in the upper determinant bound.
Taking the mean of the \(r\) Gram eigenvalues gives (7).
By (6) the left logarithm exceeds \(h-O(1)\) since \(B^\eta/\log^2(2B)\to\infty\).
At \(n\ge d^{1+\delta}\) it exceeds \(\delta\lambda/2\) eventually because \((r+d)E\le d\lambda^{O(1)}\).
Subtracting \(2\mu\) from either lower bound leaves the required order of magnitude.

Every positive power preserves all frequencies, so \(r\) consecutive zeros would force the entire sequence to vanish.
Counting these intervals with multiplicity gives at least \(n/r\) occupied entries.
Each of \(q\) changes to the lift costs at least \(1/4\) in the new squared norm and affects at most \(kd+1\) consecutive positions.
A gap outside the affected intervals consists of at most \(q+1\) pieces, also when a removed arc cuts off both ends.
This proves (4) for all \(k\), with the limit \(o(n)\) asserted for fixed \(k\).

### Maximal orders and weighted constructions

For every maximal \(m\), the orders \(mp^a\) with \(p^a\mid n/m\), \(p\) prime and \(a\ge1\), are distinct and absent from the support.
Thus the product of their monic cyclotomic polynomials divides the integer Fourier polynomial.
Each contributes \(p^{\varphi(m)}\) to the absolute orbit product of the integer Fourier polynomial, including when \(p\mid m\).
At \(m=1\) this follows by evaluation at one.
The quotient has nonzero integral norm, so the orbit alone contributes at least \(\varphi(m)(n/m)^2/(nb_m^2)\), exactly (8).
Taking \(b=|P|\) gives the centered energy with no further factor of \(n\).

In C986 v20 the choices \(a=1,m\) give (9) on sending the truncation exponent to infinity at fixed \(P,m,K\).
All sums used in this passage are finite.
From \(m\le2r^2\) one gets \(R_m\ll h\), including bounded orders, and hence \(m\ll d\lambda\).
The logarithm in (2) is then at least \(2h-\log h+(1+\eta)\log B-O(1)\) for maximal orders.
Dividing by \(2R_m\) gives a fixed positive lower bound, increasing to a bound of order \(\lambda/h\) under the extra length hypothesis.
For either lower bound \(t=c\) or \(c_\delta\lambda/h\), taking \(K=\lfloor tB/4\rfloor\) leaves \(m\ll d\log K/(t^2B)\).
This gives both order estimates, since \(\log K=O_\delta(h)\) in the second case and every order divides a maximal one.

For (5), \(Z\le4\lambda\) is covered by \(Z_0\le Z\) and Voutier.
Otherwise \(\log(mR_m E)\le\lambda+O(h)\) implies \(j_m\ge Z/4\) for every maximal order.
For \(K=\lceil\sqrt{d\lambda/\mu}\rceil\), the first estimate in (9) costs \(O(\sqrt{d\mu\lambda})\) when all maximal orders are at most \(K/2\).
Then \(Z_0\le\lambda|\mathcal M|\) suffices.
If one exceeds \(K/2\), the new length in the individual estimate is comparable to \(\sqrt{d\lambda/(K\mu)}\), diverges and has logarithm \(O(\lambda)\).
Squaring the resulting bound on \(Z\) costs \(O(h^2\sqrt{d\lambda}\,\mu^{3/2})\), within (5) since \(h\mu/\lambda\) is bounded.

In (10) reduction modulo a prime power on which the subsets differ separates their translates.
The primitive support and the degree test give a basis of the real orbit space from the first \(\varphi(m)\) shifts, including the one-dimensional cases \(m=1,2\).
The length product bounds the covolume and the positive conjugation-invariant weights multiply it by \(b_m^{-\varphi(m)}\).
The half cube has strictly larger volume, so two points in it are congruent modulo the transformed lattice.
Their difference yields the claimed squared norm after multiplying the squared radius by the dimension.
Rationality restores the entire orbit and repetition multiplies cost by \(n/m\).
The last estimate uses \(2^{\omega(m)}\le m\).

### The two maxima and the sliding residual

Below the threshold with \(\eta=1\), \(\log n=O(\log d)\).
Above it (2) bounds each maximal order by \(d\) eventually and gives \(\log n\le2j_m+O(\log d)\) for each of them.
These estimates apply uniformly over points and lengths by choosing a violating pair on a subsequence if necessary.
For the first lower bound in (11), the floor loses at most a factor two when its argument is at least one and (10) gives squared norm at most \(1/8\).
For the second, the first crossing of the reduced target loses at most \(\log d\) to overshoot, giving \(n\le e^T/(32d^2)\).
The squared norms of at most \(d\) disjoint orbits sum to at most \(4nd^2 e^{-T}\le1/8\).
The resulting sum is nonzero and strictly centered, so reduction preserves its least period.
The adjoined one covers both small targets.

The evaluation functional on the coefficient space with Gram matrix \(G\) has squared norm \(v_\zeta^*G^{-1}v_\zeta\) by real symmetry.
Summing the projected squared norms over all starts cancels distinct frequencies and leaves \(1/n\) times the weighted sum, giving \(LR_L\) in (13).
A fixed block of length \(6N\) has at least \(L/2\) distinct containing starts even for \(L=n\), giving squared residual at most \(2q_0\).
Under the given polynomial hypotheses the local argument of C933 v167 needs only \(P(S)y\) integral and this block estimate.
The binary residue count has logarithm at most \(d\log(4N)+(N-1)\mu<N/5\) eventually.
The variance bound \(N\cdot10^{-5}/4\) puts at least half the words within squared distance \(N\cdot10^{-5}/2\) of the mean.
Within each residue, differences from one selected observation are integral since the word difference is divisible by \(P\) and kills the fit.
Their absolute sums are bounded by their squared norms, at most \(2N\cdot10^{-5}\).
With \(s=\lfloor2N\cdot10^{-5}\rfloor\), their count is at most \(2^s\binom{5N+s}{s}\le e^{N/100}\).
Together these bounds force a collision.
Removing an initial shift below \(N\) retains the middle \(4N\) starts, and the extension on consecutive blocks agrees on \(4N-1\) entries, exceeding the degree of the product recurrence.
Hence the periodic extension has fewer than \(N\) frequencies even when \(y\) is integral.

Thus \(m\le2N^2\) in (14).
For \(\varphi(m)>d\), the short cofactor of C986 v17 cannot vanish anywhere on the orbit, and its nonzero integral norm bounds \(A_\ell(\Phi_m)\) by \(O(d)\).
All losses in this upper bound are polynomial in \(d\) independently of \(L\).
For the reverse inequality \(T\ge2\max(m,L)\) ensures \(n\ge T/2\ge L\), while (10) gives \(R_L\le q_0/2\).
Otherwise \(A^2<(16/q_0)\max(m/L,1)\) and \(m\le2d^2\), so the adjoined length suffices.
This proves (12) also for superpolynomial lengths.

In (15), \(1/L\ge d^{-C-2}\) eventually and \(\ell>124d^{C+1}\) dominates the upper test.
Nonnegativity of the truncated means allows the positive part in (12).
Polynomial growth for one fixed \(C\) implies \(J_{C+2}(P)=O_C(\log d)\), and \(J_C(P)=O(\log d)\) gives polynomial growth at that \(C\).
This is exactly the existential quantifier needed for the gcd criterion.
Since \(m\le d\) implies \(\varphi(m)\le d\), the criterion also bounds \(N_E\) by (11).
The window construction permits \(w\in P(S)\mathbb Z^n\), so it need not give a nonzero torus point.
If every prime divisor of \(n\) exceeds \(d\), only order one survives (2).
The strict record reduction makes the proposed construction sufficient for a gap, but neither that construction nor the converse from \(N_E\) is proved here.

### Evidence and limits

I checked the cited mathematical passages, their selected decisions and the applicable findings and bindings for the project inputs after my initial assessment.
The direct Claim inputs are adopted as proved.
I checked their use at the scopes below without repeating the full reviews of their dependency chains.
The interval comparisons use the hypotheses of their own statements and supply no step of the new estimates.
I accepted the source statements at the recorded inspection scopes, including the absolute resultant with its linear case and the total logarithmic measure in Voutier's corollary.
The strict volume argument is supplied locally and Fukshansky gives attribution.
I found no unresolved source or applicability issue at these interfaces.
I did not recheck original publications or formalize the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Line and hypotheses](../../claims/Yin_C_G0986_v22.md#origin) | The polynomial class, extra unit circle hypothesis, every positive power, finite support and the minimum for the lift. |
| [Finding](#finding) | [Cycle theorem](../../claims/Yin_C_G0986_v22.md#statement) | All periods, nonzero points, centered choices, (1)–(5), fixed parameters, arbitrary lifts, powers and least periods. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0986_v22.md#rank) | Both bounds in (6), the period, determinant (7), both rank estimates and cyclic gaps. |
| [Finding](#finding) | [Maximal orders](../../claims/Yin_C_G0986_v22.md#frequency) | All positive conjugation-invariant weights, nonzero integral lists, (8) and the energy specialization. |
| [Finding](#finding) | [Order estimates](../../claims/Yin_C_G0986_v22.md#orders) | Both inequalities in (9), all cutoffs, nonmaximal orders and the three cases for (5). |
| [Finding](#finding) | [One orbit](../../claims/Yin_C_G0986_v22.md#construction) | All divisors including one, the real lattice, strict volume inequality, integral inverse image and both estimates in (10). |
| [Finding](#finding) | [Extremal periods](../../claims/Yin_C_G0986_v22.md#periods) | Finiteness, both directions in (11), uniformity, rounding and least periods after reduction. |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G0986_v22.md#windows) | Fixed lift, unrestricted nonzero integer output, (12)–(14), overlaps, discarded orders and uniformity for every allowed length. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0986_v22.md#comparison) | Both sides of (15), existence of a fixed exponent, one implication for centered energy and the conditional strict record test. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum in natural logarithms including roots on the circle. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Irreducibility and primitive orbit degree over the rationals for every positive order. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic resultant product with absolute values, including the cofactor test. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of degree \(d\), with total measure \(d\,h(\alpha)\). |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | Prime power quotient, argument reversal in absolute value and evaluation at one. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Attribution for the strict volume argument in Section 1.3, Theorems 1.3.1–1.3.2, pages 10–11. |
| [Finding](#finding) | [C933 v113](../../claims/Yin_C_G0933_v113.md#order) | Cyclic eigenvalues in (6) for arbitrary length, before the prime specialization. |
| [Finding](#finding) | [C933 v114](../../claims/Yin_C_G0933_v114.md#cost) | Comparison with (4) concerning a containing interval under the pressure and size assumptions. |
| [Finding](#finding) | [C933 v146](../../claims/Yin_C_G0933_v146.md#statement) | Comparison with the interval-only energy budget in (2) at prime periods. |
| [Finding](#finding) | [C933 v167 cycle theorem](../../claims/Yin_C_G0933_v167.md#statement) | The bound on \(\log\lvert H_x\rvert\) in (3) at the rounded threshold with \(U=L\). |
| [Finding](#finding) | [C933 v167 determinant](../../claims/Yin_C_G0933_v167.md#cycle) | Factorization of the error matrix through the shifted coefficient rows. |
| [Finding](#finding) | [C933 v167 local collision](../../claims/Yin_C_G0933_v167.md#local) | Class count, variance, integral differences, shifted starts and sliding extensions with no condition on the reduction of \(y\). |
| [Finding](#finding) | [C281 binary count](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | The conjugate box bound for length \(N\) used by the local collision. |
| [Finding](#finding) | [C933 v152 rank](../../claims/Yin_C_G0933_v152.md#statement) | The general bound (1) for the rational point, centered lift and parameter \(\max(1,CB)\). |
| [Finding](#finding) | [C933 v152 Fourier calculation](../../claims/Yin_C_G0933_v152.md#primitive) | Rank by complexification and inversion of the root convention. |
| [Finding](#finding) | [C933 v66 integral kernel](../../claims/Yin_C_G0933_v66.md#gram) | The unimodular kernel bases give the same determinant at length \(r+d\). |
| [Finding](#finding) | [C933 v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Equation (13) with simple roots and squared Vandermonde determinant. |
| [Finding](#finding) | [C986 v20 average](../../claims/Yin_C_G0986_v20.md#statement) | Equation (1) at \(a=1\) for each fixed integer \(K\ge2\) as truncation is removed. |
| [Finding](#finding) | [C986 v20 individual orders](../../claims/Yin_C_G0986_v20.md#orders) | Equation (5) at \(a=m\), all positive \(m\), and the elementary totient bound. |
| [Finding](#finding) | [C901 v511](../../claims/Yin_C_G0901_v511.md#average) | The elementary prime product argument for the reciprocal totient ratio alone. |
| [Finding](#finding) | [C933 v166 residual](../../claims/Yin_C_G0933_v166.md#statement) | One periodic lift and a separate real fit at each start, normalized by \(L\). |
| [Finding](#finding) | [C933 v166 projection](../../claims/Yin_C_G0933_v166.md#forcing) | Equation (20) for every integer input and \(d<L\le n\). |
| [Finding](#finding) | [C986 v17 evaluation norm](../../claims/Yin_C_G0986_v17.md#statement) | Complex coefficient metric, reciprocal evaluation norm and monic orbit mean. |
| [Finding](#finding) | [C986 v17 short cofactor](../../claims/Yin_C_G0986_v17.md#finite) | Equation (5) at \(\mu\le1\) with degree below \(d\) and product norm \(O(d)\). |
| [Finding](#finding) | [C986 v1 polynomial class](../../claims/Yin_C_G0986_v1.md#count) | The monic reciprocal irreducible hypotheses recalled by the short cofactor result. |
| [Finding](#finding) | [C986 v19 truncated means](../../claims/Yin_C_G0986_v19.md#statement) | The cutoff \(\varphi(m)\le d\), nonnegativity and the uniform polynomial growth conditions. |
| [Finding](#finding) | [C986 v19 interpolation](../../claims/Yin_C_G0986_v19.md#circle) | Both bounds at \(r=L-d\), with \(1/(d+r)=1/L\) and the upper radius \(d^{-C}\). |
| [Finding](#finding) | [C986 v19 criterion](../../claims/Yin_C_G0986_v19.md#criterion) | Equivalence with finite families of bounded degree and height having coprime cofactors over the rationals. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Failure of an unrestricted gap supplies a sequence of strict records eventually satisfying the hypotheses. |
