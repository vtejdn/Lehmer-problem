---
author: Yin
---

# First large projected octave and the two polygon perturbations in C917 v239

## Finding

**I recommend acceptance of the [statement](../../claims/Yin_C_G0917_v239.md#statement) at its stated scope.**
I found no mathematical gap or unresolved necessary input in the two tests.
The bound for each fixed threshold is unconditional under the full polynomial hypotheses.
The common finite horizon uses the additional small window and bounded projected norm.
The polygon comparison is a separate exterior construction, conditional on a suitable fixed \(Q\) for the small window.
This finding makes no Claim decision or Task verdict.

I reached this finding at 2026-12-26T16:21 UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I had no role in proof development or repair.
I checked the entire working [candidate](../../claims/Yin_C_G0917_v239.md), lines 1–544, 32,835 bytes, SHA-256 `18052F6A9EB7A77234419A124D3B409022C150692BAE2747F93DBC90C2F29061`.
The digest identifies the working input separately from the supplied project base `ac9fc24a`.
I received the fixed input, scope and checking instructions without proposer discussion or defense.
I formed my first findings from the candidate and the mathematical passages of its inputs before checking their decisions, source inspection evidence and earlier review findings.
I used the supplied startup checks and kept the review within the assigned inputs.

### Full polynomial, integral coordinates and the pole

For the record application I checked C933 v35 (9) with total natural logarithmic measure.
The coefficient bounds at measure at most \(\log 2\) give attainment at every degree bound, with the constant two available.
If the gap fails, strict decreases tend to zero.
Below \(\log 2\) the leading coefficient has modulus one, a zero root would be removable, and the nonzero constant coefficient has modulus less than two.
A proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Thus after normalization one has a monic irreducible unit polynomial with nontorsion roots.
If \(F=\mathbb Q(\alpha^k)\) were proper in \(E_0=\mathbb Q(\alpha)\), all extensions of a given embedding of \(F\) have equal moduli on \(\alpha\).
Consequently for \(u=N_{E_0/F}\alpha\),
\[
 m(P)=[F:\mathbb Q(u)]m(u)>0.
\]
The lower degree of \(u\) contradicts strict decrease even in the equality case.
This verifies the all-power assumption without needing reciprocity of the record.

In the actual v22 Euler recursion the residual series after division by earlier factors has the form \(1+a z^i+O(z^{i+1})\) with \(a\in\mathbb Z\).
The unique choice is \(f_i=-a\), since the coefficient in the factor is \(-f_i\).
Division preserves integral coefficients for either sign by the geometric series and multiplication.
This proves the formal assertion degree by degree for \(F_1=z^dP(1/z)\).
For \(A/B\), canceling common factors and applying the finite Möbius factorization of C147 v130 gives integral \(c_i\), with the overall sign fixed by the constant one.
Empty and repeated products are allowed, and \(V\) still counts both original degrees.

In \(-\log F_1\) the coefficient at \(k\) is \(t_k/k=\sum_{i\mid k}i f_i/k\).
For \(p\nmid n\), subtracting the divisors of \(n\) leaves precisely \(pi\) with \(i\mid n\) in \(t_{pn}-t_n\).
Division by \(pn\) gives the \(f_{pi}\) columns, and \(-\log(A/B)\) adds \(+Jc\).
The subtraction \(D_pJe/p\) removes exactly the terms with \(p\mid\ell\).
When \(p\mid n\) every remaining cofactor is deleted, which verifies (3) on the entire list.
Reflection replaces each exterior base by its inverse conjugate and commutes with powering.
The upper and lower differences in (4) have opposite signs and unsigned depths \(p\mu,\mu\).
This gives precisely the projected \(X\) of v137.
The identity uses neither integrality of a full formal root nor equality of \(Jc\) and \(K_pJc\) off the retained indices.
The norm tests prescribe the deleted zeros with the same positive Fourier convention and separate measures at every endpoint.

In v112 take \(j=p,\ \mathcal P=\{p\}\), so \(D=L=2,\ V'=V,\ M_j=M\).
For a primitive rotation \(\omega\), the function \(z(d/dz)(\log Z(z)-\log Z(\omega z))\) has a pole at the reciprocal of a largest powered base.
The lower layer has strictly smaller maximum modulus, the corrections are torsion, and a collision with another rotated powered base would identify conjugates after a further power.
An octave bound \(B\) would give \(|Y_n|\le2B\) by grouping harmonic divisors in successive doublings.
The derivative would then have coefficients \(O(nB)\), impossible for that pole inside the disk.
For the first occupied \(H_e\), \(Y_{H_e}=e_{H_e}\) and \(p\nmid H_e\).
One can choose \(|1-\omega^{H_e}|\ge\sqrt3\), also at \(p=2\).
The rotated quotient has first coefficient \(-(1-\omega^{H_e})e_{H_e}\), absolute weight \(2V\) and unweighted depth \(2M\).
Thus v112 (7) gives \(H_e|e_{H_e}|\le 2\sqrt{5/3}\exp(1+2M)V\).
This verifies (5) for every finite correction and gives \(V\gg_{M_*}1\).
Part 2 of v112 needs no small depth.
Part 1 counts multiples and supplies no fixed positive threshold crossing on this exact valuation class.

### Clearing and removing the multiplier

The reflected term costs \(V/m\) before rotation because the shift by \(m\) of the probability Fejér kernel has coefficient \(n/m\) through \(m\), with zero constant.
The extra \(1/m\) produces \(n/m^2\), as required after the logarithmic \(1/n\).
Rotation preserves the integral norm and the Poisson kernel contracts it under inward dilation.
Convolution of two shifted kernels squares their coefficients and costs at most one.
The reversed polynomial of degree at most \(2m\) has the same boundary norm, so at outward dilation \(e^v\) the bound is \(e^{2mv}\).
For \(m u_\gamma<(\log p)/10\) this gives a cost at most \(2u_\gamma p^{1/5}/p\) after integrating on \([-u_\gamma,u_\gamma]\) and applying the weight.

For each deep occurrence the two fractions have Taylor coefficients \(n\gamma^n\) and \(n\bar\gamma^{-n}\).
The common integral of their absolute values is \(e^{-u_\gamma}/(1-e^{-2u_\gamma})\).
Thus the pair costs at most \(1/(pm^2u_\gamma)\le u_\gamma/p\) for \(\log p\ge10\).
There are at most \(10Mm/\log p\) such occurrences.
Two rotations and double zeros give degree at most \(40Mm/\log p\), including coincidences.
Rotation subtraction costs at most twice the sum of the three bounds and kills all deleted frequencies.
The unit boundary product clears the poles at the indicated reciprocal points without increasing that cost.
This proves (6) even for the identity rotation, without using the vanishing-depth hypothesis of v113.

When \(N_b>1\), every real octave ending at or before \(m=N_b-1\) has mass at most \(b\) by rounding its endpoint down.
A crossing requires a nonzero new entry since the remaining indices lie in the preceding octave, or are absent at one.
For a unit column at \(i\le m\), the squared norm is at most \(4(i/m)^4\sum_{\ell\le m/i}\ell^2\le4i/m\).
The triangle inequality on successive halves costs at most \(2b\sum_{j\ge0}2^{-j/2}\), excluding the crossing entry.
For the analytic Blaschke product the integral of \(\overline D zD'\) equals its degree by summing the Poisson kernels, also for repeated zeros.
The Fejér error multiplier squared is bounded by \(j/(s+1)\), so (6) and \(s=\lfloor m/2\rfloor\) give squared error at most \(80M/\log p\).
The correction in the density leaves exactly \(\overline{Q_\omega}(U_\omega-D_\omega T_\omega)\) as error, with no frequency below \(m+1-s\).
Cauchy–Schwarz gives the last term of (8), and the average over all \(p\) choices recovers the retained coefficients with factor one.

### Inversion and the finite horizon

Failure of uniform (2) for fixed \(b,M_*\) permits \(p\to\infty\) with \(N_b/V\to\infty\).
The positive lower bound for \(V\) rules out bounded crossings, including one, so \(m\to\infty\) and (8) tends to zero.
The inverse divisor weights are \(\mu_{\rm M}(\ell)/\ell\) on \(p\nmid\ell\) by divisor convolution, including on the deleted positions.
For fixed \(0<\delta<1/2\) and \(\delta m\le n\le m/2\), the portion \(\ell\le R\) is bounded by the maximum in (8) times \(\delta^{-2}\sum_{\ell\le R}\ell\).
Expanding the rest gives at most \(\tau(q)\) terms per product \(q>R\) with weight \(1/q\).
Each block \(2^jR\le q<2^{j+1}R\) uses distinct indices in \(I_{n/(2^jR)}\), hence costs at most \(2b/\sqrt{2^jR}\).
Take \(R\) large for fixed \(b\), then the sequence index large for fixed \(\delta,R\).
The resulting absolute bound below one forces integral \(e_n=0\) throughout the interval.

Successive halves below \(\delta m\) now bound the entire weighted mass through \(m/2\) by \(2b\delta m\) eventually for each such \(\delta\), giving \(o(m)\).
The added exponent is \(-e_i\) at each earlier index through \(m/2\).
A positive \(e_i\) adds the binomial to the denominator with multiplicity \(e_i\), and a negative one adds it to the numerator with multiplicity \(-e_i\).
This costs exactly \(\sum_{i\le m/2} i|e_i|\) in added degree before cancellation.
It leaves every later Euler coordinate unchanged, including the nonzero \(e_{N_b}\).
The new first occupied index would exceed \(m/2\) yet be \(O_{M_*}(V+o(m))=o(m)\) by (5).
This proves (2) without a norm hypothesis.

For (9) the full exterior list is conjugation invariant and satisfies the depth bound of v136 only under the additional window used here.
Under \(W_\infty(X)\le C\) take an auxiliary horizon at input \(i\) large enough for an octave of mass exceeding \(i\) before \(\sigma H\).
The proof through v136 (7) permits unrestricted \(J_H\).
In particular its deletion length \(2\lceil(1+b)^2\rceil J_m\) is at most \(20\lceil(1+b)^2\rceil M_0m/\log p\).
For each fixed \(b\) this eventually fits in half of every prefix and makes the recovered norm bound independent of \(b\).
Lifting to \(p\)-th roots and rescaling by \(p\lfloor m/p\rfloor/m\) contracts the local norm, so inversion of \(K_p\) costs at most \(p/(p-1)\).
The v105 integer implication on the shortened prefix therefore gives one fixed \(K_0\).
For each fixed \(b>K_0\), (7) puts \(N=N_{K_0}\le N_b\) with \(N_b-N=O_{b,M_0}(N/\log p)\).
All these first crossings agree with the unrestricted ones once they occur.

Use (2) just at \(K_0\) to choose \(C_0\) with \(N\le C_0V\).
For every fixed \(b>K_0\), eventually \(N_b\le2N\le\sigma H_*\) for the same \(H_*=\lceil2C_0V/\sigma\rceil=O(V)\).
The onset may depend on \(b\).
This proves divergence of the supremum without substituting a growing threshold into either fixed-threshold estimate.
The norm bound persists at \(H_*\), so v138 (1) holds.

On the v138 extraction a fixed crossing gives \(D=O(V/\log p)\).
The positive degree and \(p\)-divisibility of the exponents give \(p\le\deg Q_i=O(D)\), hence \(p\log p\ll V\) there.
Also \(\sum_r\lceil k_r/2\rceil m(H_r)\ge m(Q)/2>0\) for the fixed Laurent denominator there, contradicting \(p\mu\to0\) by v138 (3).
Any subsequence tending to zero would allow the same argument.
The bound on the extracted polynomial lengths can depend on that extraction.

Under \(pV=o(d\log p)\), \(\deg Q_i(z^p)=O(pV/\log p)<d\) eventually, in particular for \(V=2d/p\).
Apply this polynomial to \(\beta^{-1}\).
Under just \(V=o(d\log p)\), apply \(Q_i\) to \(\beta^{-p}\), also of degree \(d\).
The constant one ensures a nonzero polynomial in both tests.
No such degree restriction follows for arbitrary corrections.
With nonvanishing, the product over all conjugates is a nonzero integer since \(\beta^{-p}\) is integral and the product is invariant.
The bound \(|Q_i(w)|\le\ell(Q_i)\max(1,|w|)^{\deg Q_i}\) and \(\sum_\beta\log^+|\beta^{-1}|=\mu\) give (10).
The v138 local counts in disks concern poles and lifts with multiplicities.
They supply no exact incidence or aggregate logarithmic loss beyond this budget here.

### Two exterior lists and the analytic tails

With \(Q\) fixed as in v139, reciprocity gives the stated factorization and there are \(q/2\) exterior roots.
The perturbations are closed under conjugation as multisets, with real odd roots available for real powered bases.
The bound \(|d_{a,c}|\le\sqrt2\,p^{-39}\) follows from \(\lambda L\ge40\log p\).
On the unit circle the positive margin \(|a|-1\) works eventually.
On \(|w|=4|d_{a,c}|\) the nonlinear binomial error is \(O(|w|^2)\), so the modulus of the unperturbed polynomial is at least \(2|d_{a,c}|>|d_{a,c}z|\).
Both comparisons use polynomials holomorphic on the closed disks and their neighborhoods.
The small radii \(4|\xi||d_{a,c}|/p\) are less than half the separation \(2|\xi|\sin(\pi/p)\) eventually.
Rouché counts all \(p\) zeros inside and one simple zero per small disk.
Repeated polygons still count twice.
The product of zero moduli is \(1/|a|\), giving precisely \(2m(Q)/p\) after lifting, independent of the branches.

For the reflected powered bases, telescoping costs \(O_Q(n|d_{a,c}|/p)\) per point since both endpoints lie in the closed disk.
The unperturbed sum vanishes at retained orders.
Summing \(p\) errors and dividing by \(pn\) gives \(O_Q(|d_{a,c}|/p)\) per order per polygon.
The total is \(O_Q(L\max|d_{a,c}|)=o(1)\).
For the lower pair the phase is common, \(H_2v_\beta=O_Q(\log p/p)\), and summing \(2v_\beta e^{nv_\beta}/p\) gives \(O_Q(H_2/p^2)=o(1)\) through the longer interval.

Factoring \(Z_{a,c}=(1-az^p)(1-cu_a)\) gives \(-p^{-1}\log(1-cu_a)=\sum_{k\ge1}c^ku_a^k/(pk)\), with the complex phases of \(c^k\) intact.
At \(\rho_a\) the absolute series norm of \(cu_a\) is \(t=L\rho_a|d_{a,c}|=o(1)\).
The tail starting at power \(k\) through \(H\) costs at most \(\rho_a^{-H}t^k/(p(1-t))\).
For \(H=\lfloor sN\rfloor\) with \(s=5/2,3/2\), the loss is \(\rho_a^{-H}\ll_Q|a|^{sL}\), since \(H/p\le sL+s/p\) and \((1-1/L)^{-H/p}\) stays bounded.
Thus \((s,k)=(5/2,3)\) costs \(O_Q(L^3p^{-18})\), and \((3/2,2)\) costs \(O_Q(L^2p^{-19})\).
This includes all higher powers returning to either residue class.

### The two second harmonics and the translated interval

Projection kills the unperturbed logarithm.
Both pairs have sum two, giving \(2\sum_{a\in E}a^{l-L}\) at \(1+pl\).
Before \(L\) the total costs at most \(2\sum_{a\in E}1/(|a|-1)\).
Starting at \(L\) the replacement by \(2T_{l-L}\) costs at most \(2\sum_{a\notin E}1/(1-|a|)\), including the discrepancy at \(l=L\).
The trace sums are integers by symmetry and integrality.

The **logarithmic quadratic term** is governed by \(\sum c^2\), which is zero for \(1\pm\mathrm i\) and two for \(1,1\).
In the latter case the double pole gives \(p(l+1)\sum_{a\in E}a^{l-2L}\) at \(2+pl\).
At \(2N\) the linear term is absent and \(l=2L\), giving \(p(2L+1)|E|\) versus zero before the \(o(1)\) errors.
The exact cancellation at \(k=2\) gives an \(o(1)\) bound for the full split coefficient at \(2N\) after the higher powers and reflected terms are included.

The **divisor contribution** of \(2T_j\) at \(2(N+pj)\) is \(T_j\) because \(p\) is odd.
The separate integer column \(-T_j\) cancels it in \(Y\) for both tests.
The two supports have distinct retained residues, and \(H_2<3N\) excludes a third harmonic of the first progression or a second of the doubled one.
Thus \(Y\) contains only the first progression through \(H_2\).
The preceding estimates prove both absolute sum bounds in (13), hence bounded local norms there by polynomial densities with weights at most one.
For the prescribed list, \(Y_{2N}=0\) gives \(W_{H_2}(X^{\rm equal})\ge |X^{\rm equal}_{2N}|=p(2L+1)|E|+o(1)\).
This is a test of those columns only.
Adding the integer \(p(2L+1)|E|\) to \(e_{2N}\) would remove that leading discrepancy at \(2N\) without changing earlier data.
There is no inference about the infimum over columns for this doubled model from v139 (3), which treats its single perturbation.

The distinct poles of \(\sum_a(1-az)^{-1}\) force infinitely many nonzero integer traces.
The octave ending at \(\lfloor5N/4\rfloor\) contains \(N+pj\) for \(0\le j\le L/4\), since \(4\mid L\), and ends before \(0.9H_1\) eventually.
For fixed \(b\), the finite \(j_b\) gives \(N_b=N+pj_b<2N\) eventually, with every earlier occupied term still in that octave.
Here \(D_b/p\to40/\lambda\), so \(D_b\ll h\), \(h/D_b\to\infty\) and \(h/N_b\to0\) with \(N_b+h<H_1\) eventually.
The translated coefficients through order \(h-1\) give exactly (15).
The numerator coefficients are rational by symmetry in all the roots and integral since the roots are algebraic integers.
At \(t=1/a\) only the nonzero summand with factor \(2a^{j_b}\) survives.
There is no pole cancellation after the substitution either.
The lengths are bounded for fixed \(Q,b\) and the substituted degrees are at most \(pq\).
This verifies identical numerator and denominator at each fixed crossing.

The depth is \(2(1+1/p)m(Q)\), so equality \(2m(Q)=M_0\) does not suffice.
The quartic trace roots both exceed two and the norm of \(x^2-4\) is \(1\cdot29=29\), a nonsquare.
This gives degree four, distinct exterior moduli and \(m(Q)>\log2\) by the larger trace.
It illustrates the comparison outside the small window.
No existence in that window or bound through arbitrarily long horizons follows.

### Arithmetic exclusion and scope of evidence

For (16) the compositum may strictly enlarge \(\mathbb Q(\beta)\).
The first sum counts \(m(u)\) with multiplicity \([K:\mathbb Q(u)]\).
For each embedding of \(K\), the positive part of the log modulus of the norm product is bounded by the sum of the positive parts over its extensions.
The second sum is therefore an upper bound and equals \([K(\beta):\mathbb Q(\beta)]m(\beta)\le k m(\beta)\).
A rational basis of \(K\) spans the compositum over \(\mathbb Q(\beta)\).
This uses units and allows any bounded-degree auxiliary fields, beyond the proper-subfield comparison in C345 v588.
The monic integer coefficient bound \(e\,2^k\) at \(m(u)\le1\) gives finitely many possibilities.
Hence \(m(u)\to0\) forces eventual zero, and the unit product makes every conjugate modulus one.
For the fixed splitting field with \(\mathrm i\) adjoined, even one exact equation in (11) would put every \(K\)-image of \(\beta^{-p}\) strictly inside, giving \(|u|>1\).
The argument covers the single \(c=1\) case as well.
Approximate pole positions do not supply such an equation or identify a complete orbit.
The sufficient contradictions at the end of v239 remain criteria.
The argument establishes neither bounded projected cost on shrinking records nor its exclusion in the remaining positive window, and gives no general unprojected estimate.

I checked the cited decisions and the earlier findings listed below at the indicated interfaces.
The proof texts preceding the assessments of C917 v105, v112, v136–v139 and C933 v35 reproduced their respective review digests with the corresponding line endings and terminal newline.
For v22 the present pre-assessment text did not reproduce either digest in R1522.
I checked the present Euler passage directly as above and used R1522 only to compare that recursion.
I rely on the existing reviewed results at their specified scopes, especially the integer implication of v105 and the extracted recurrence and measure bounds of v138.
I did not re-audit their entire upstream proofs.

For source completeness I found adequate evidence for the two direct external uses.
I used the retained Smy08 inspection (arXiv:math/0701397v2, §§1–4, pp. 322–327) for the root formula with leading coefficient and multiplicity, and Sha23 (14 May 2023, Corollary 7.44, pp. 83–84, with Theorem 7.43, p. 81) for strict disk comparison counting multiplicities.
I checked applicability from those units without a fresh inspection of the original proofs or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complete v239](../../claims/Yin_C_G0917_v239.md) | Entire 544-line working candidate at the stated digest, including the opening comparison and closing scope. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0917_v239.md#statement) | Hypotheses, normalization, uniformity in (1)–(2), additional assumptions for the application and conditional exterior conclusions. |
| [Finding](#finding) | [Complete powers](../../claims/Yin_C_G0917_v239.md#identity) | Euler signs, projection and reflection in (3)–(4), pole, (5), first crossing and prior estimate scopes. |
| [Finding](#finding) | [Deep poles](../../claims/Yin_C_G0917_v239.md#derivative) | Full construction of (6), shifted kernels, dilation, cutoff, double poles, degree and integral constants. |
| [Finding](#finding) | [Multiplier removal](../../claims/Yin_C_G0917_v239.md#removal) | Pre-crossing columns, (7), Fejér error, frequency support, rotation average and (8). |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0917_v239.md#crossing) | Uniform contradiction, divisor tail, integrality, signed correction, degree cost and proof of (2). |
| [Finding](#finding) | [Finite horizon and degree](../../claims/Yin_C_G0917_v239.md#lift) | Auxiliary horizons, fixed thresholds, (9), v138 extraction, both degree comparisons, nonvanishing and (10). |
| [Finding](#finding) | [Polygon data](../../claims/Yin_C_G0917_v239.md#polygons) | All assumptions, parameters, choices of roots, (11)–(13), strict depth window and quartic example. |
| [Finding](#finding) | [Roots and reflection](../../claims/Yin_C_G0917_v239.md#roots) | Both disk comparisons, multiplicities, exact total depths, reflected powers and lower pairs. |
| [Finding](#finding) | [Logarithm and columns](../../claims/Yin_C_G0917_v239.md#cancellation) | All terms of (14), uniform analytic tails, trace replacement, integer cancellation and both meanings of second harmonic in (13). |
| [Finding](#finding) | [Translated series](../../claims/Yin_C_G0917_v239.md#translation) | Growing mass, exact crossings for fixed thresholds, interval and scales, (15), numerator, poles and limits. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0917_v239.md#norm) | Embedding counts in (16), bounded-degree finiteness and exclusion of one exact label in either list and in the single perturbation. |
| [Finding](#finding) | [Remaining criteria](../../claims/Yin_C_G0917_v239.md#limits) | Sufficiency, actual orbit restrictions, missing bounds and limits for the unrestricted question. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases among integer polynomials, unit and irreducibility, degree of every power and embedding multiplicities. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Actual recursive sign, integrality, uniqueness in each finite order and factorization of finite corrections. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite Möbius factorization, constant sign and uniqueness after canceling common factors. |
| [Finding](#finding) | [v112 power products](../../claims/Yin_C_G0917_v112.md#data) | Full factors and depth of the prime specialization in (1). |
| [Finding](#finding) | [v112 exact valuations](../../claims/Yin_C_G0917_v112.md#classes) | Cofactor projection, (2), correction and weighted degree before cancellation. |
| [Finding](#finding) | [v112 bounds](../../claims/Yin_C_G0917_v112.md#statement) | Part 2, including (5) after further corrections, and the restriction of the comparison with (4). |
| [Finding](#finding) | [v112 real weights](../../claims/Yin_C_G0917_v112.md#coefficient) | First coefficient bound (7) for the rotated quotient with depth counted before weighting. |
| [Finding](#finding) | [v112 pole](../../claims/Yin_C_G0917_v112.md#rotation) | Identity (9), unique maximal contribution at the selected pole and unbounded octave masses. |
| [Finding](#finding) | [v112 first index](../../claims/Yin_C_G0917_v112.md#cover) | Primitive phase, first nonzero rotated coefficient and two copies in (5). |
| [Finding](#finding) | [v137 projected identity](../../claims/Yin_C_G0917_v137.md#arithmetic) | First two coefficient formulas through line 99 with independent corrections, signs and equality after projection. |
| [Finding](#finding) | [v137 finite criterion](../../claims/Yin_C_G0917_v137.md#cutoff) | Reflected list, prescribed zeros and the extra deep count for (4), for comparison. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Fourier sign, separate infima at integer endpoints and positive weighted data in (1). |
| [Finding](#finding) | [v105 inversion](../../claims/Yin_C_G0917_v105.md#indices) | Column and divisor tail estimates before (5), adapted to the restricted harmonics. |
| [Finding](#finding) | [v105 integer implication](../../claims/Yin_C_G0917_v105.md#statement) | Forward (2) for the shortened signed integer list inside v136 (7). |
| [Finding](#finding) | [v116 small depth](../../claims/Yin_C_G0917_v116.md#statement) | Regime of the finite norm estimate only. |
| [Finding](#finding) | [v116 conventions](../../claims/Yin_C_G0917_v116.md#projection) | Depth with one deletion, local norm and degree convention for that comparison. |
| [Finding](#finding) | [v113 depth](../../claims/Yin_C_G0917_v113.md#statement) | Vanishing-depth hypothesis of the earlier estimate. |
| [Finding](#finding) | [v113 second weight](../../claims/Yin_C_G0917_v113.md#derivative) | Reflected polynomial, shallow integral and double-pole method, with cutoff and normalization rechecked here. |
| [Finding](#finding) | [v29 Fejér estimate](../../claims/Yin_C_G0917_v29.md#spacing) | Equation (17) after normalization to boundary modulus one. |
| [Finding](#finding) | [v136 data](../../claims/Yin_C_G0917_v136.md#statement) | Equations (1)–(2), depth and norm hypotheses, including the distinction from the count condition of (3). |
| [Finding](#finding) | [v136 rotations](../../claims/Yin_C_G0917_v136.md#multipliers) | Input to the crossing argument through (5), with all rotations. |
| [Finding](#finding) | [v136 crossings](../../claims/Yin_C_G0917_v136.md#crossings) | Corrected density and (6)–(7) before any count hypothesis, uniform first threshold and separation for fixed later thresholds. |
| [Finding](#finding) | [v138 recurrence](../../claims/Yin_C_G0917_v138.md#statement) | Hypotheses (1), extracted degree, length and support in (2), positivity and joint bound (3), scope of the horizon. |
| [Finding](#finding) | [v138 witnesses](../../claims/Yin_C_G0917_v138.md#witness) | Crossing scale and meaning of the rotated poles used in the comparison. |
| [Finding](#finding) | [v138 local counts](../../claims/Yin_C_G0917_v138.md#local) | Generic disks, actual poles and strict signed counts, scope relative to the evaluations in (10). |
| [Finding](#finding) | [v138 measure](../../claims/Yin_C_G0917_v138.md#factor) | Joint charge with rounded half multiplicities and positivity used at vanishing depth. |
| [Finding](#finding) | [v138 scope](../../claims/Yin_C_G0917_v138.md#limits) | Remaining invariant denominator and role of the special perturbation. |
| [Finding](#finding) | [v139 model](../../claims/Yin_C_G0917_v139.md#statement) | Fixed polynomial, horizons, single perturbation, allowed columns and precise unequal-modulus divergence comparison. |
| [Finding](#finding) | [v139 root bounds](../../claims/Yin_C_G0917_v139.md#roots) | Location, powers, depths and reflection estimates adapted to two complex parameters. |
| [Finding](#finding) | [v139 expansion](../../claims/Yin_C_G0917_v139.md#expansion) | Formulas (4)–(5), weighted radius and trace error adapted and tested in (14). |
| [Finding](#finding) | [C345 v588 norm](../../claims/Yin_C_G0345_v588.md#norm) | Proper-subfield descent for comparison only, distinct from the compositum argument. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithmic measure, primitive minimum, multiplicities and fixed-degree coefficient bound. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict inequality on each boundary and multiplicity convention of Theorem 7.43. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record minima, lower-degree norm contradiction and field multiplicities in C933 v35 only. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion and finite binomial truncation in v22, compared with the current passage without assuming byte identity. |
| [Finding](#finding) | [R1701](Yin_R_G1701_v1.md#finding) | Real-weight estimate, pole, projection and first occupied position for v112 part 2. |
| [Finding](#finding) | [R1733](Yin_R_G1733_v1.md#finding) | Full power signs, cyclotomic correction and reflection through v137 line 99. |
| [Finding](#finding) | [R1689](Yin_R_G1689_v1.md#finding) | Norm convention, signed integer implication of v105 (2) and divisor inversion estimate. |
| [Finding](#finding) | [R1732](Yin_R_G1732_v1.md#finding) | Uniform shortened prefix and two crossings in v136 through (7) with unrestricted count. |
| [Finding](#finding) | [R1734](Yin_R_G1734_v1.md#finding) | Assumptions, subsequence, invariant denominator, local counts and positivity of the joint measure bound in v138. |
| [Finding](#finding) | [R1735](Yin_R_G1735_v1.md#finding) | Single-perturbation scope of v139, shorter interval, expansion, tail estimates and limits of its divergence comparison. |
