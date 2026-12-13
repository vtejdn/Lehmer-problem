---
author: Yin
---

# Independent whole-proof review of cyclotomic traces and power quotients in C917 v142

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C917 v142](../../claims/Yin_C_G0917_v142.md#statement) in full at its stated scope.**
I found no mathematical gap or unresolved necessary source input.
One sequence of conductors works for both orbits, both seeds, every indicated power and both signs.
For each sign the large values occur among the roots of the collected factors taken together.
Their signs are unrestricted.
The two collections may overlap.

I reached this finding at 2026-12-13T11:43 UTC as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed candidate and assignment without proposer discussion or defense.
I examined the statement, proofs, original ledger arguments and mathematical inputs and formed my findings before consulting prior project reviews.
I reviewed lines 1–120 of the working file, 7,786 bytes, SHA-256 `446E997B6A9309289909DA427D258051E7E0D40BFB3CDB07B5E1CEF76B729016`, separately identified from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
This review makes no adoption or Task decision.

### Conductors and the size of the logarithm

In [L462 v225](../../ledger/Yin_L_G0462_v225.md#conductors) write \(d=2^s=B^2\) for the divisor count, reserving \(D\) for the seed, and fix \(T=d^2\) before choosing any primes.
The dyadic estimate in [C345 v363](../../claims/Yin_C_G0345_v363.md#primes) comes from [L462 v54](../../ledger/Yin_L_G0462_v54.md#all-units), lines 139–142.
Write \(\psi(x)=\sum_{p^k\le x,\ k\ge1}\log p\) over prime powers.
For \(l=\lfloor X\rfloor\), the logarithm of \(\binom{2l}l\) is at least \(2l\log 2-\log(2l+1)\).
The contribution at each prime power is zero or its base's logarithm, so summing the upper bound \(\psi(2l)-\psi(l)\le2l\log 2\) dyadically with rounding gives \(\psi(x)\le 2x\log 2+O(\log^2(2x))\).
Bases at most \(\sqrt{2l}\) cost \(O(\sqrt l\log(2l))\), and larger primes in \((2l/3,l]\) contribute zero.
Subtracting also \(\psi(2l/3)\) leaves at least \((2/3)l\log 2-o(l)\) in \((l,2l]\), giving \(\gg X/\log X\) primes in \([X,2X]\).
No degree-preserving prime for a nontorsion input is required.

For a new prime \(q\), grouping a proposed short relation gives \(u+qv=0\).
Within each group the old divisors are distinct even if a divisor occurs in both groups.
Each nonempty group has nonzero sum by induction with the same budget \(4T\).
Thus each choice excludes at most one \(q\), and there are at most \(\sum_{i=1}^4(16dT)^i=O(2^{12s})\) choices.
Taking \(X=e^{C_0s}\) with fixed \(C_0>12\log 2\) leaves choices after excluding the previous primes at every step.
Eventually all primes exceed three, \(\log n_0=C_0s^2+O(s)\) and \(\varphi(N)/N=1+O(s/X)\).

I checked [L462 v222](../../ledger/Yin_L_G0462_v222.md#energy) and [v225's moment argument](../../ledger/Yin_L_G0462_v225.md#moments) for probability arclength.
For \(f(t)=\log|1-e^{it}|\) the radial log series converges in \(L^2\) by square summability and pointwise away from zero, giving mean zero and coefficients \(-1/(2|k|)\) for \(k\ne0\).
The logarithmic singularity gives \(f\in L^4\).
The Fejér mean \(f_T\) is convolution with a nonnegative kernel of mass one, so \(\|f_T\|_4\le\|f\|_4\), and the modes \(k=\pm1\) give \(\|f_T\|_2^2\ge1/8\).
Orthogonality gives
\[
 \|f-f_T\|_2^2=\frac{T}{2(T+1)^2}+\frac12\sum_{k>T}k^{-2}\le T^{-1}.
\]
Möbius inversion expresses \(G\) almost everywhere as a sum of the \(d\) signed dilates \(f(bt)\), \(b\mid N\).
In the truncated sum \(S\), each constant term of a product of at most four summands must have zero frequency at each distinct divisor after collecting repetitions, by the bound \(4T\).
Only a quadruple or two pairs survive in the fourth moment, with positive signs.
Consequently
\[
 \|S\|_2^2=d\|f_T\|_2^2,\qquad
 \|S\|_4^4=d\|f_T\|_4^4+3d(d-1)\|f_T\|_2^4\le H d^2,
 \qquad H=\|f\|_4^4+3\|f\|_2^4 .
\]
Hölder gives \(\|S\|_1\ge\|S\|_2^3/\|S\|_4^2\ge 8^{-3/2}B/\sqrt H\).
Dilation preserves the measure, so the total \(L^1\) error is at most \(d/\sqrt T=1\).
This gives the lower bound in (2), and \(\|S\|_2+1\) suffices for the upper bound.
The signed mean of \(G\) is zero, so its positive part has integral \(\|G\|_1/2\).
In particular all primes in [the original window](../../claims/Yin_C_G0345_v363.md#statement) are eventually below \(X\) since \(2\lceil(\log(3\varphi(N)))^4\rceil=O(s^8)\).
They permute the primitive roots and division by any of these primes still leaves a divergent lower bound.

For the separate LS11 check, matching frequencies of \(f(bt),f(ct)\) gives inner product \(\pi^2\gcd(b,c)^2/(12bc)\).
In the signed divisor double sum each \(p\mid N\) contributes \(2-2/p\).
Thus \(\|G\|_2^2=(\pi^2/12)B^2\varphi(N)/N\).
The [mixed-formula error](../literature/LS11/Yin_U001.md#mixed) affects unequal positive valuations of the two cyclotomic orders, which coincide here.
For example the mixed value for \(\Phi_4,\Phi_2\) is \((\pi^2/12)(1/2-1/4-1+1/2)=-\pi^2/48\).
No mixed cyclotomic identity supplies the lower bound or the doubling estimate.

### Full powers and the two seeds

Negating a primitive \(N\)-th root gives a primitive \(2N\)-th root since \(N>1\) is odd, and the two sets have equal size.
Every \(3^r\) is a unit modulo both orders.
Squaring permutes the order-\(N\) set and sends the order-\(2N\) set bijectively onto it, since \((-\zeta)^2=\zeta^2\).
There is no multiplicity two in the powered list.
Each image is invariant under inversion without fixed points.
Hence each pair gives \(1-(\gamma+\gamma^{-1})z+z^2\), the reversed orbit product is monic, and \(C_a\) is \(\Phi_N(z)\) or \(\Phi_N(-z)\).
Rotation preserves the distribution in (2).

The quadratic contributes the extra pair \(\lambda^{\pm a}\).
Its trace \(t_a=\lambda^a+\lambda^{-a}\) satisfies \(t_0=2,\ t_1=3,\ t_{a+2}=3t_{a+1}-t_a\), so it is integral and strictly increasing for \(a\ge0\).
The two roots are distinct and off the circle.
Thus \(n=n_0\) or \(n_0+1\).
The centered integral Laurent polynomial \(z^{-n}F_a\) expands in \(1,z^l+z^{-l}\) with top coefficient one.
For \(l\ge1\) the latter expressions are monic integral in \(X=z+z^{-1}\) by the recurrence \(U_{l+1}=XU_l-U_{l-1}\) with \(U_0=2,\ U_1=X\).
Distinct inverse pairs have distinct traces since the trace determines the quadratic with constant term one.
The circle pairs give precisely the interior roots, and \(t_a>2\) is the only possible exterior trace.
Neither endpoint occurs, so the integer values \(Q_a(\pm2)\) have modulus at least one.
For the empty seed any rational factor of degree \(k\) lifts by multiplication by \(z^k\) after substitution to a polynomial of degree \(2k\).
A proper factorization would therefore split the irreducible \(C_a\).
These checks use the pairing in [v141](../../claims/Yin_C_G0917_v141.md#powers) without invoking its nontorsion or odd-power injectivity argument.

On the circle \(|D_a(e^{it})|=t_a-2\cos t\ge1\) in the quadratic case.
Its logarithm has \(L^1\) norm exactly \(a\log\lambda\) by the root formula, and is bounded above by \(a\log\lambda+2\log 2\).
For \(D=1\) both the logarithm and the measure vanish.
Thus
\[
 \tfrac12\|G\|_1\le A\le\tfrac12\|G\|_1+m(D_a),\qquad
 m(F_a)=m(D_a)\le B^{1/2}\log\lambda
\]
eventually, including \(a=1,2\) and the upper end of the range for \(3^r\).
This proves the stated Lipschitz comparison directly for the uncentered positive part.
The centered comparison in [L462 v225](../../ledger/Yin_L_G0462_v225.md#positive) costs \(O(e)\) for degree \(e\) by the reflected \(L^2\) bound per root.
Its prime and degree-preservation conditions are unnecessary here.
In particular the powers of three need no extension of a prime-window theorem.

### Component estimates and constants

I checked [v140 (1)–(2)](../../claims/Yin_C_G0917_v140.md#statement) through the level integration.
The trace coordinate is monotone on the open semicircle.
Strict concavity of \(\log|Q|\) between roots excludes rootless components with equal end levels and excludes an extra stationary point on an end segment below that level.
Interlacing gives \(k_I-1\) alternating critical points.
In the affine trace coordinate the outside roots contribute nonpositively to the chord deficit.
For an inside root \(q\), scaling \(x/q\) bounds its integral against \(dx/x\) by \(\int_0^\infty\log((1+v)/|1-v|)\,dv/v<\infty\).
Reflection treats \(dx/(1-x)\), and the sine chord costs at most two on each angular half.
This verifies both bounds in (3), including endpoint contact.

In (4) each unit lift has mass \(1/2\) and each exterior pair contributes one Poisson density, giving total mass \(n\).
The Fourier coefficient at \(l>0\) of \(\log|1-\gamma z|\) is \(-(\gamma^\flat)^l/(2l)\) by reflection and the radial limit above.
The density is bounded by \(\pi^2m/\operatorname{dist}(\theta,\{0,\pi\})^2\) in sum away from the endpoints.
Thus \(b_0=10\sqrt{m/n}\) suffices for the middle halves at distance at least \(b_0/2\), with zero density if \(m=0\).
Here \(b_0\to0\) uniformly.
The second-difference integral used for (6) has multiplier \(|l|\) with the stated \(1/(4\pi)\), since the squared geometric sum integrates to \(\pi|l|\) over the half circle.
It is nonpositive off the bump support and costs \(O(1/w_I)\) near it and \(O(w_I/\operatorname{dist}(y,I)^2)\) farther away.
Consequently (7) charges at most \(k_I/2\) in atoms and only sublevel deficits on the integral side.

The column kernel sum costs \(O(1/\operatorname{dist}(y,\partial J))\) by disjointness and integration off \(J\).
For a row, with \(D_*=w_I+\operatorname{dist}(I,J)\), widths \(w_J\le D_*\) give comparable kernel values.
For \(w_J>D_*\) the bound \(w_I/(D_*\operatorname{dist}(y,\partial J))\) and the mass at least \(w_I/(4D_*)\) on the nearest segment suffice by (3).
Thus the row and column sums are bounded independently of the level.
For rows of count at least \(q\), smaller columns cost \(O(q)\) per row, and large columns cost \(O(k_J)\) each in total.
This gives (8) with every column of count at least \(q\) on the right, including those near the endpoints.

The translated Fejér test of [C901 v46](../../claims/Yin_C_G0901_v46.md#rays), with the moment estimate of v140, gives \(O(n/D+DA)\) roots within \(1/D\) of an endpoint for integer \(D\ge1\).
The floor in (10) gives \(O(nx+\sqrt{nA})\), using the trivial count if \(\max(x,\sqrt{A/n})>1/2\).
Comparison with the nonnegative endpoint log costs \(O(b_0)\) per near root and \(O(b_0^3/x^2)\) per root at angular distance in \((x,2x]\) for \(x\ge4b_0\).
The far fraction removed is at most \(1/(4\cos^2 b_0)<1/2\).
Summing dyadically, including the \(O(nb_0^3)\) possible opposite exterior cost, gives \(O(m+\sqrt{mA})\) in (9).

Summing (8) over \(q\ge K\) with \(K-1\) extra copies at \(K\) gives the square weight.
For (11) reflection gives \(1/\pi\), and first components below count \(K\) are disjoint after removing duplicates, even at simultaneous splits since the sublevels are strict.
The integrated widths of each such component and its descendants cost \(O(k_Iw_I)\) by (3), hence \(O(K)\) altogether.
Larger components contain at least \(\lfloor(k_I-1)/2\rfloor\ge k_I/4\) extrema of each sign when \(K\ge4\).
Each contributes for at most \(-h-\log|Q(\xi)|\) units of level, giving the factor four separately for each sign.
Absorption of the square-root error therefore gives v140 (1) with an absolute constant \(C_*\ge1\).

Take \(c=8^{-3/2}/(4\sqrt H)\), so \(A\ge cB\) eventually.
For any fixed \(0<\tau\le c/(16C_*)\), eventually \(4\le K\le2\tau B\le A/(8C_*)\), \(h\le A/(8C_*)\) and \(m\le A/(4C_*)\).
Thus the minimum in v142 (1) is at least \(c_1nA\) with \(c_1=1/(2C_*)\).
All these comparisons are uniform in the indicated choices.

### Transfer within the derivative factors

For [v141 (7)](../../claims/Yin_C_G0917_v141.md#transfer) the exterior count is zero or one, independently of \(\omega(N)\).
Also \(m+\log(2n)=O(B^{1/2}+s^2)=o(A)\).
For a fixed sign take the primitive factors once each with positive leading coefficients \(b_V\).
The \(n-1\) real interlacing roots of \(Q_a'\) exhaust its degree and avoid \(Q_a=0\).
The product of the selected \(b_V\) is at most \(n\) after accounting for content.
The nonzero integer resultant has modulus \(b_V^n\prod_{V(y)=0}|Q_a(y)|\).
The full negative logs dominate the selected losses since \(h\ge0\), so the total positive logs on these factors are at least \(c_1nA-n\log n\).
This uses just the individual identity in [C904 v173 (3)](../../claims/Yin_C_G0904_v173.md#derivative).

For \(r=e^{-v}\) and \(|w|\le1\), \(|1-rw|^2-r|1-w|^2=(1-r)(1-r|w|^2)\ge0\).
The Poisson mean of the reflected log uses the same radial coefficients with the reflection constant unchanged.
Thus the boundary upper bound costs \(v/2\) per linear factor plus the Poisson mean.
With kernel maximum \(1+2/(e^v-1)\le1+2/v\) and \(v=\sqrt{A/n}\), this gives
\[
 0\le\log\|F_a\|_\infty\le A+3\sqrt{nA}\le5\sqrt{nA}
\]
eventually since \(F_a(0)=1\) and \(A\le2n\log2+m\).
At most one critical point lies outside the open interval, including the endpoints.
It can only be in the last gap with the quadratic seed, at \(y\ge2\) with \(u=\operatorname{arcosh}(y/2)\le a\log\lambda=m\).
The lift \(e^{-u}\) and the disk maximum principle bound its positive log by \(nm+5\sqrt{nA}=o(nA)\).
Thus at least \(c_1nA/2\) remains inside.
Discarding terms below \(c_1A/4\) leaves at least \(c_1nA/4\) on at least \((c_1/20)\sqrt{nA}\) distinct points.
This proves both conclusions with \(A\ge cB\), separately for each sign, without a lower bound for each individual factor.
Since \(\log(2n)\asymp s^2\), both kinds of sums divided by \(n\) dominate every fixed power of \(\log(2n)\).

### Cancellation and the limits of the tests

All quotient identities hold as rational functions and all boundary log identities hold almost everywhere.
At every allowed \(j=3^r\) with \(r\ge1\), \(C_j=C_{j/3}\) for either initial orbit.
The quotient log is zero for the empty seed.
For the quadratic it is nonnegative by monotonicity of \(t_a\), so its norm equals \((2j/3)\log\lambda=o(B)\) uniformly.
Both individual estimates hold at the same time.

At doubling with \(C=\Phi_{2N}\), the two primitive orders differ and \(\lambda^{\pm1},\lambda^{\pm2}\) are four distinct points off the circle when present.
This proves polynomial coprimality in characteristic zero.
Starting with \(\Phi_N\) instead would retain that factor.
The two disjoint orbits exhaust the simple preimages under squaring, giving \(\Phi_N(z^2)=\Phi_N(z)\Phi_{2N}(z)\) by monicity.
Thus the cyclotomic log is \(2G(z)-G(z^2)\).
Measure preservation and the two triangle inequalities put its norm between \(\|G\|_1\) and \(3\|G\|_1\).
The seed log has norm zero or exactly \(\log\lambda\), so the whole norm is \(\asymp B\).

In [v122 (7)](../../claims/Yin_C_G0917_v122.md#products) the rows at \(1,2\) have weights \(2,1\).
The constant-one products \(B_1=A_2=\Phi_N,\ A_1=B_2=1\) are independent and permitted, including common factors after substitution.
Their multiplier \(\Phi_N(z^2)/\Phi_N(z)^2\) leaves exactly \(D_2/D_1\).
Only the form of (7) is used.
The interpolation hypotheses of v122 are unnecessary for this cancellation.

I checked [v141's corrected bound](../../claims/Yin_C_G0917_v141.md#corrections) as a comparison at \(j=2\).
Under its hypotheses \(g\to0^+\) puts \(2\) in range and gives a lower bound \(\gg_{M_0}2\log(1/(2g))\), even after a constant shift.
Writing \(s_l=\sum_\beta(\beta^\flat)^l\) as in v141, the uncorrected coefficient is \(x_k=(s_{2k}-s_k)/(2k)\).
In the sum over odd \(d\mid k\) of \(\mu_{\rm M}(d)x_{k/d}/d\), these two terms account respectively for the squarefree divisors \(d,2d\) of \(2k\), giving \(y_{2k}\).
A binomial of exponent \(e\) and index \(l\) in row \(b\) contributes \(e/(bd)\) at \(k=bld\).
The inversion multiplies this by \(\sum_{q\mid d,\ q\text{ odd}}\mu_{\rm M}(q)\), retaining only powers of two for \(d\), so \(bd\mid2^{v_2(k)}\).
Successive integral binomial division gives the ordinary Euler integrality, and the measure in v130 divided by two supplies the required \(kx_k\) at valuation one.
The smooth multiplier bound \(O(M\|\widetilde H_2\|_1)\) follows from the kernel bound \(O(\min(M,1/(M\|t\|^2)))\) by two differences, with \(\|t\|\) distance to an integer.
Writing \(t_*\) for the crossing called \(t_0\) in [v134 (3)](../../claims/Yin_C_G0917_v134.md#scale), the lower bound \(2t_*\log(1/(2g))\ll_{M_0}\mathcal P_M(\widetilde H_2)\) and \(M\le2t_*\) give the comparison.
I checked the crossing, positive curvature, admissible prime rectangle and four moments in that argument against [R1730](Yin_R_G1730_v1.md#finding).
At \(j=2\) the denominator at \(2rs\) divides two, the bracket uses \(2rs,2r,2s,2\), and the curvature margins \(21/32-a\) and \(b-(21/16-a)/2\) are positive in both regimes.
Thus the comparison does not assume a coprimality condition on corrected products.

The empty seed has \(m=0\) and \(g=0\) initially.
The quadratic gives a reducible input with \(m=g=\log\lambda>0\) fixed initially.
Neither supplies a shrinking positive sequence.
The examples show the limits of the displayed separate lower bounds and of the uncorrected quotient test.
They do not exclude finer joint tests or resolve the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

I found the evidence sufficient at the actual uses.
I checked the following passages in the retained originals and accept the indicated statements and normalizations.
I did not audit the external works in full or perform proof-assistant verification.

* Bel17, author notes of 12 April 2017, pp. 1, 3, 5–7, gives the primitive orbit, Lemmas 1, 5–6, Theorem 7 and the irreducibility statement.
  I also checked the first proof of [Mil22, Kea Books 2022, Theorem 5.10, pp. 83–84](../../literature/pdf/Mil22.pdf#page=93), where reduction at a prime away from the order preserves separability.
  Mil22, Propositions 1.13–1.14 and 4.35, pp. 7–8 and 72, justify integral factors and both resultant orders.
  Integrality of the latter also follows by taking the determinant of multiplication by \(V\) on the free module \(\mathbb Z[X]/(Q_a)\), diagonalized over \(\mathbb C\) at the simple roots.
* LS11, journal edition, Definitions 1–2 and Theorem 5, pp. 257–259, and Theorem 21 through the prime evaluation, pp. 270–273, support the diagonal check above.
  Den09, arXiv:0905.0604v1, §1, pp. 1–2, supplies the Haar convention.
  [Hay59, TIFR electronic edition, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) applies at radius one with center value one and permits boundary zeros.
  No normalized height assertion is used.
* [Smy08, v2, §4.1, p. 325](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) gives the finite Fejér kernel after doubling the displayed weights.
  [Keh25, May 2025, pp. 36, 39–40, 55](../../literature/pdf/Keh25.pdf#page=36), Theorem 3.45, Remark 3.54, Proposition 3.57 and Lemma 5.27 cover nonnegative level integration by truncation, Hölder and orthogonality in the closed span of the modes.
  Each variable uses its own measure in the iterated integral.
  [MPV98, author version, §2.2, p. 4 after Lemma 2.4](../../literature/pdf/MPV98--author-ps.pdf#page=4) gives the Rolle count after scaling the full real root set into \((-1,1)\).
* ABR01, second edition, author PDF of 17 July 2020, pp. 5, 7, 12–15, supplies normalized surface measure, Corollary 1.9 for rotated real parts of the lift, and the disk kernel and mass by (1.15)–(1.16) and Proposition 1.20.
  The radial series handles logarithmic singularities directly.
  [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one with \(A=3,\epsilon=1\) also confirms the dyadic count by subtraction.
  For the comparison only, GM26, arXiv:2405.20552v2, Corollary 1.4, p. 3, at \(\epsilon=1/30\) permits the two separate lengths in \([X^{1/6},X^{0.99}]\) with \(o(X)\) exceptional integer starts at each scale.
  For attribution of the local Euler transform and curvature estimate I used [R1501's inspections](Yin_R_G1501_v1.md#finding) of BGW21 v4, §2.2, (2) and Lemma 2.6, and GK91, Theorem 2.2, p. 8.

The original ledger calculations agree with [R562 v482](Yin_R_G0562_v482.md#finding) at its conductor, moment and seed scopes.
I checked the journal LS11 text separately from that review's manuscript reference.
The proof bytes of v122 through line 203, v130 through 336, v134 through 269, v140 through 301 and v141 through 284 match the respective hashes in [R1713](Yin_R_G1713_v1.md#finding), [R1728](Yin_R_G1728_v1.md#finding), [R1730](Yin_R_G1730_v1.md#finding), [R1739](Yin_R_G1739_v1.md#finding) and [R1740](Yin_R_G1740_v1.md#finding).
Their applicable findings agree with the checks above.
The conductor and first absolute moment enter from the ledger, v140 supplies the component bounds, and v141 supplies the general transfer.
The quotient computation uses the row convention of v122 independently of the arithmetic lower bounds.
I found no circular dependence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v142 statement](../../claims/Yin_C_G0917_v142.md#statement) | Lines 7–39, both orbits and seeds, simultaneous powers, traces, thresholds, (1), derivative sums and counts. |
| [Finding](#finding) | [v142 orbit argument](../../claims/Yin_C_G0917_v142.md#orbits) | Lines 41–72, conductor sizes, both moments in (2), powering, reversal, endpoints, simplicity and irreducibility. |
| [Finding](#finding) | [v142 critical values](../../claims/Yin_C_G0917_v142.md#critical) | Lines 74–88, uncentered comparison, uniform constants, (1) and the transfer for each sign. |
| [Finding](#finding) | [v142 cancellation](../../claims/Yin_C_G0917_v142.md#cancellation) | Lines 90–120, successive powers, coprime doubling, both norms, allowed corrections, comparison and limits. |
| [Finding](#finding) | [L462 v225 window](../../ledger/Yin_L_G0462_v225.md#window) | Centered fluctuation and preserved primitive orbit in the original prime window. |
| [Finding](#finding) | [L462 v225 conductors](../../ledger/Yin_L_G0462_v225.md#conductors) | Prime supply, induction with repetitions across groups, exclusion budget and degree. |
| [Finding](#finding) | [L462 v225 moments](../../ledger/Yin_L_G0462_v225.md#moments) | Fourier truncation, constant terms through order four, absolute moment and diagonal evaluation. |
| [Finding](#finding) | [L462 v225 positive measure](../../ledger/Yin_L_G0462_v225.md#positive) | Per-root centered cost, degree preservation and original versus powered measure at the seed interface. |
| [Finding](#finding) | [L462 v222 energy](../../ledger/Yin_L_G0462_v222.md#energy) | Centered reflected logarithm, radial limit and uniform single-root norm only. |
| [Finding](#finding) | [L462 v54 primes](../../ledger/Yin_L_G0462_v54.md#all-units) | Lines 139–142, central binomial argument for the dyadic prime supply. |
| [Finding](#finding) | [C345 v363 primes](../../claims/Yin_C_G0345_v363.md#primes) | Total dyadic logarithmic weight only. |
| [Finding](#finding) | [v140 statement](../../claims/Yin_C_G0917_v140.md#statement) | Definitions, hypotheses, absolute (1), simultaneous (2) and the range of levels. |
| [Finding](#finding) | [v140 components](../../claims/Yin_C_G0917_v140.md#components) | Interlacing and the two weighted chord estimates. |
| [Finding](#finding) | [v140 circle](../../claims/Yin_C_G0917_v140.md#circle) | Distribution identity, exterior density and signed localization. |
| [Finding](#finding) | [v140 lengths](../../claims/Yin_C_G0917_v140.md#lengths) | Row and column sums, reflection and count thresholds. |
| [Finding](#finding) | [v140 endpoints](../../claims/Yin_C_G0917_v140.md#endpoints) | Fejér counts, endpoint ratios and summation over angular distances. |
| [Finding](#finding) | [v140 integration](../../claims/Yin_C_G0917_v140.md#integration) | Squares, descendants, strict levels, both signed losses and absorption. |
| [Finding](#finding) | [v141 pairing](../../claims/Yin_C_G0917_v141.md#powers) | Inverse pairs and integral Laurent recurrence only. |
| [Finding](#finding) | [v141 transfer](../../claims/Yin_C_G0917_v141.md#transfer) | All hypotheses of (7), factor cost (8), bound (9), exterior removal, threshold, sum and count. |
| [Finding](#finding) | [C904 v173 factors](../../claims/Yin_C_G0904_v173.md#derivative) | Identity (3) and content accounting for interlacing simple real roots. |
| [Finding](#finding) | [v122 products](../../claims/Yin_C_G0917_v122.md#products) | Formula (7), independent constant-one rows, weights and the reflected coefficient calculation. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | Reflection, circle limits and Poisson coefficients in (5), multiplier (6) for the comparison. |
| [Finding](#finding) | [v141 boundary](../../claims/Yin_C_G0917_v141.md#boundary) | Comparison only, even index in (5), reflected inversion and measure scaling. |
| [Finding](#finding) | [v141 corrections](../../claims/Yin_C_G0917_v141.md#corrections) | Comparison at doubling, arbitrary shift, independent rows and surviving denominators. |
| [Finding](#finding) | [v134 cutoff](../../claims/Yin_C_G0917_v134.md#scale) | Comparison only, (1)–(3) with real exterior list, integral ordinary exponents and valuation-one moments for doubling. |
| [Finding](#finding) | [v130 moments](../../claims/Yin_C_G0917_v130.md#moments) | Total variation and positive-frequency convention for the comparison. |
| [Finding](#finding) | [v120 integrality](../../claims/Yin_C_G0917_v120.md#arithmetic) | Euler exponents for constant-one integral reversal only. |
| [Finding](#finding) | [v22 division](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial division for the comparison. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed binomial expansion of cyclotomic quotients. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Monic integral primitive orbits, degree and rational irreducibility. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | Lemma 6 for odd order greater than one only. |
| [Finding](#finding) | [LS11 diagonal](../literature/LS11/Yin_U001.md#ls11-u001) | Journal Theorem 5, probability normalization and diagonal specialization only. |
| [Finding](#finding) | [LS11 limitation](../literature/LS11/Yin_U001.md#mixed) | Unequal valuations and the excluded mixed case. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention and one-variable root formula with circle zeros. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel at positive radial depth, probability normalization and mass. |
| [Finding](#finding) | [Mil22 resultants](../../literature/pdf/Mil22.pdf#page=82) | Proposition 4.35 over the rationals for each primitive factor. |
| [Finding](#finding) | [Mil22 cyclotomic theorem](../../literature/pdf/Mil22.pdf#page=93) | Theorem 5.10 for both possible image orders. |
| [Finding](#finding) | [GM26 U001](../literature/GM26/Yin_U001.md#most-starts) | Comparison only, Corollary 1.4 with integer starts at the two v134 scales. |
