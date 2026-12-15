---
author: Yin
---

# Independent review of clipped distances and signed dyadic averages in G0147 v214

<a id="finding"></a>
## The estimates hold, with a counterexample on the larger class

At 2026-12-15T05:27 UTC I found the full [statement and argument](../../claims/Yin_C_G0147_v214.md#statement) mathematically supported, including (1)–(11) and the concluding implications.
The construction rules out a uniform bound for the least uncorrected pair height on the stated squarefree class in one window.
The signed estimate gives a sufficient test on shrinking minima and leaves its required upper bound open.
I found one source attribution to carry forward below.

I was a separate Codex reviewer for Yin, the human record author, and took no part in developing or repairing the proof.
I received the fixed input, scope and instructions without collaborator dialogue, a development account, an author defense or a prior verdict on this candidate.
Before opening the claim I verified the supplied SHA-256 `95B7D5CE0F980CFE42FBE84CEA2E5621F56669760B78D85D50F4A47ED61A261B`.
It identifies the 29,410-byte working file, lines 1–492, before any assessment append.
I read the rules and Task scope, checked the mathematics and necessary inputs, and formed my first findings before consulting the earlier project review findings.
I then compared the applicable bindings and arguments, checked the outstanding objection against the original passages and verified the additional attribution.
I make no Claim or Task decision.

### Clipping, exact observations and exceptional nodes

Reflection of an exterior root uses \(1/\bar\alpha\), so its distance on the unit circle is divided by \(|\alpha|\).
This accounts for exactly \(nM\) in the grid product.
Nonvanishing gives a nonzero integer resultant, and subtracting the signed sum from the positive sum of the root logarithms gives the budget \(d\log 2+nM-nV_n(Q)\).
A disk of radius \(1/n\) meets at most one node by the chord bound, with just one node available at \(n=1\).
At that node \(|1+x_i^n|\le n|\zeta-x_i|\) bounds the clipping error by \(\log^-|1+x_i^n|\).
For \(\delta=|\zeta-\alpha_i|\le(2n)^{-2}\) the inequality \(\log(1/\delta)\ge2\log n\) makes the full logarithm at most twice the clipping error.
Zero roots contribute nothing.
Full powers retain degree with multiplicities and have measures \(eM\).
Absolute row weights therefore give (3), including either positive part and the maximum, even with an empty product on one side.

For dyadic \(n\ge2\), the translated monic polynomial reduces to \(z^n\) modulo two and its constant two has valuation one.
The \(n\) embeddings count each conjugate equally even in a proper subfield.
For a quotient the finite-place contribution lies between zero and the normalized negative finite-place sum for the integral denominator, equal to \(V_n(B)\) by the product formula.
Adding this upper allowance to \(E_n X_+\) gives exactly \(h_n(A,B)\).
This checks (4) also for common factors and monomials.

After subtracting \(1+\zeta^d\), the remaining powers of \(\zeta\) have indices below \(n\) even at \(n=d\).
The integral basis of the order \(\mathbb Z[\zeta]\) therefore reads off every free rational coefficient and detects its integrality.
The reciprocal space has dimension \(d/2\), and a smaller dyadic grid gives \(\varphi(2n)/2=n/2\) by the inverse pairs.
The preimage product has sign \((-1)^{d(e+1)}=1\) and its full input grid has \(en\ge d\) distinct nodes.
The rank statement for each power concerns its own coefficient space.
Even the replacement \(z\mapsto-z\) permutes this even grid and preserves the scalar height.
Recovery of the original uses its retained exact value or all the preimages.
No injectivity of a height or denominator perturbation theorem at a reducible center enters.

For (5), the ordered off-diagonal distances give precisely \(\log|\operatorname{disc}Q|\) and each reflection denominator occurs \(2(d-1)\) times.
The disk inequality follows from
\[
 |1-\rho v|^2-\rho|1-v|^2=(1-\rho)(1-\rho|v|^2).
\]
For one exterior root and one in the closed disk the reflection bound is an equality.
Reflection divides the distance between two exterior roots by the product of their moduli.
Thus the energy at \(\rho=e^{-1/d}\) is \(O_{M_*}(d\log(2d))\) by the original squarefree discriminant, including torsion roots.
The series is absolutely convergent at this radius.
Restricting to multiples of \(e\) costs at most a factor \(e\) in the first squared norm, and the other squared norm is \(O(\log(2d))\).
The difference \(u_e-f_{Q_{[e]}}\) is at least \(-e/2\) and has mean at most \(eM+(d/n)\log 2\).
Adding twice the mean of its negative part gives \(E_n|u_e-f_{Q_{[e]}}|\le eM+(d/n)\log2+e\).
Only the smoothed supremum is charged on \(S\), which gives the claimed dependence on \(\#S/n\) without assuming squarefreeness of any power.

### Uniformity in the row and grid

A common divisor of \(m_j,m_k\) is prime to \(D\), so it divides \(j-k\).
For \(j\ne k\) this forces the divisor to be one since \(|j-k|\) divides \(L!\).
The order equation \(h/(h,m_j)=s\) for \(s\mid t\) gives precisely \(h=sa\), \(a\mid m_j\).
Deleting \(a=1\) removes all denominator roots, including the root one when \(s=1\).
For \(s=t\) the remaining orders are distinct across the indices and exceed two, giving squarefreeness and reciprocal pairs.
The real pair is disjoint and fixes \(m(Q_L)=\log\lambda\in[1/2,1)\).

Reduction of units modulo \(s_e\) is onto with equal fibers, and powering by \(e\) is bijective on the corresponding \(m_j\)-th root lists since \((e,m_j)=1\).
This gives (9) with multiplicity \(r_e\).
Each remaining torsion order has gcd \(s_e\) with \(t\), and the real pair also determines \(e\).
Thus the powers are pairwise coprime even when one has multiple roots.
Since \(d_L\asymp_E Lm_L\), the chord bound \(2/(ns_e a)\) is \(\gg_E L/n^2\) uniformly for \(n\ge d_L\).
The odd \(m_j\) permute the grid, so the cyclotomic log means cancel exactly once \(2n>t\).
The real factors contribute \(n^{-1}\log((1+\lambda^{en})(1+\lambda^{-en}))\), as in (7).

The radial linear-factor series converges in \(L^2\) by square summability and agrees almost everywhere with the boundary logarithm.
Thus \(g_c\) has zero mean and coefficient bound \(\varphi(t)R/(2|k|)\) at nonzero frequency \(k\).
In the common circle variable, coprimality forces the paired frequencies to be \(m_k v,m_j v\).
The off-diagonal total is \(O_E(R^2(\sum_j1/m_j)^2)=O_E(R^2)\), against \(O_E(LR^2)\) on the diagonal.
This gives the \(L^1\) error without an independence assumption.

For \(Y\) the auxiliary pair has measures zero and degrees \(O_E(Rd_L)\).
The upper sampling inequality allows these degrees to exceed \(n\), and both grid means are nonnegative.
It costs \(O_E(R)\) to transfer the bound to the grid.
For \(g_c\) the degrees are at most \(R\varphi(t)\), so both sampling inequalities and the individual grid means give error \(O_E(R/n)\).
In the upper inequality the phase average of the pencil allows a null identically zero specialization by subtraction from a common upper bound.
In the reverse inequality the near-cell integral is \(O(1/n)\) per root by rescaling the logarithm, and the far-cell errors sum at the same rate by the second derivative bound.
Convexity of the maximum gives the stated direction with \(m-V_n\) for each entry.
Common roots are harmless in the circle identity.
Consequently (10) costs \(O_E(R\sqrt L)\) before division by \(L\), including the sampling error \(O_E(LR/n)\).
The signed means of the two products and the finite-place allowance are \(O_E(R)\), as is the sum \(W\log\lambda\) of their circle means.
The maximum identity and \(2(\pm X)_+=|X|\pm X\) give all the asserted main terms.

At a primitive root of each active \(s_e\) only its own logarithm is singular.
Hence a nonzero real row gives a nonconstant mean-zero function.
Compactness after normalizing \(R=1\) supplies finitely many pairs of arcs with a common positive length and sign margin.
This yields the two-sided norm estimate and positive node proportions since each arc count differs from its expected count by \(O(1)\).
The exceptional fraction from (7) is \(O_E(L^{-1/2})\) and clipping adds \(O_E(1/L)\) at that margin.
The signs reverse between \(g_c\) and \(X\).
The arcs can depend on the row, while the constants and threshold do not.
This includes adaptive integer rows and the \(E=2\) example, where \(r_2=1\) and the ratio of the two linear distances is \(|\tan(\theta/2)|\).

### The signed coefficient and its transfer

Positive measure and irreducibility exclude torsion, and reciprocal pairing gives even degree and unit product.
By degree preservation each full list gives an irreducible polynomial, and different exponents give different measures.
For \(F,G\) the common degree is \(dR\) and the measure sum is \(3MW\).
Only the side containing the doubled last exponent has a root of modulus \(\Lambda^{2e_0}\).
This ensures a first discrepancy even if the two products share factors.
The map on coefficient vectors induced by squaring roots fixes integral vectors modulo two and raises an existing positive congruence precision by at least one.
Starting with the odd part of \(be\) gives \(2^{1+v_2(be)}\), a multiple of \(2b\).
Products preserve the common modulus, so \(a\) is real and \(|a|\ge2b\).

Near zero, \(\mathcal B z(\log(G/F))'\) starts with \(sa z^s\).
The two derivatives of \(B_F,B_G\) give weights \(1-2j/s\) after division by \(s\), hence a combined bound \(e^J\) by the boundary norms and Cauchy–Schwarz.
For the remaining analytic logarithm the coefficient at \(s-j>0\) is twice the positive Fourier coefficient of \(\log|G/F|\).
The constant boundary moduli disappear in these frequencies.
The same radial \(L^2\) limit handles shared circle zeros.
This gives the positive sign and factor \(2e^J\) in front of the integral with \(K\).
Convolution with \(s^{-1}|\sum_{i=0}^{s-1}z^i|^2\) gives exactly the triangular weights with mass one.
After multiplication by \(z^{-s}\) there is no constant frequency, also at \(s=1\).

The doubled factors contribute \(\sum_{\xi^2=z} X(\xi)\) to \(\log|G/F|\) and the undoubled factors contribute \(-X(z)\).
Integration against \(K\) consequently pairs \(X\) with \(2K(z^2)-K(z)\), of mean zero and supremum at most three.
The affine basis partitions unity with mass \(1/n\) per node, proving the weight bounds.
In the interpolation estimate the parameter is \(\bar x_i^e\) and the rotation is \(-1\).
The near-cell cost uses \(\log^-|1+x_i^{en}|\), and the far-cell Taylor errors sum as \(n^{-1}\sum_{j\ge1}j^{-2}\).
The complete product therefore gives \(O(eM+d/n)\) per power.
Using the interpolant against the bounded kernel gives exactly \(E_n(wX)\), with error \(O(MW+Rd/n)\) independent of \(s\).
Dividing by \(2e^J\) leaves at most \(1/2\) from the derivatives.
Equation (3) gives the same order of error after clipping.

### Quantifiers and earlier results

Multiplication by \(\operatorname{sgn}(a)\) gives the lower bound with \(b e^{-3MW}\).
The relation \(|E_n(wX)|\le3E_n|X|\le6h_n(A,B)\) gives the factor \(1/6\).
Below \(\log2\), removing content and zero roots and taking a positive-measure irreducible factor supplies a unit.
In the norm descent put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L}(\alpha)\).
All extensions of a given embedding of \(L\) give the same modulus for \(\alpha\), so the root product gives \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]\).
Each replacement lowers degree and preserves the unit property.
Smyth's strict threshold gives reciprocity at the endpoint.
For any fixed \(u>0\) the least dyadic multiplier eventually satisfies \(u\le b\mu<2u\) and tends to infinity.
Thus for \(W\le W_0\) we have \(\operatorname{sgn}(a)E_n(wX)/b\ge e^{-6uW_0}-o(1)\) uniformly over the allowed choices.
The proposed \(o(b)\) upper bound would have to hold on a subsequence of every such shrinking family.
Its negation at fixed \(u\) would require a shrinking family on which, for every fixed \(W_0\ge1\), the infimum of \(|E_n(wX)|/b\) over all eligible grids and rows of weight at most \(W_0\) has positive lower limit.
The estimate supplies this obstruction conditionally and supplies no such family.
The one-sided variant uses its stated relative error condition to absorb the entire additive loss.

For the comparison with C0917 v111 take \(j=2b,\ p=2\) and require \(3M\le M_0<(\log2)/8\).
The fixed-prime proof uses the empty prime subset, normalization \(j/p=b\), and no omitted harmonics.
The negative exterior labels square to positive ones, the unweighted depth is \(3M\), and the positive signed depth leaves a pole.
At the \(T\)-th occupied index \(N\) the integral Euler list has at most \(T\) occupied entries through \(N\).
Under bounded normalized difference cost the radial and reflection estimates give a single variation bound through \(2N\) eventually for each fixed \(T\), with threshold allowed to depend on \(T\).
The trimmed range in v110 (2) includes \(N\) eventually, contradicting integral mass at least \(T\) for \(T\) above the uniform bound.
Returning from \(b\) to \(j\) costs only a factor two.
Reciprocity identifies the reversed power polynomials with \(Q,Q_{[2]}\), and \(m(F_{2b}-F_b)\le h(Q,Q_{[2]})+\log 2\).
The reverse sampling loss is at most \(3M+C_0d/n\).
This gives the stated divergence of \(h_n/b\) only in that small window.

For each fixed \(W_*\ge1\), every eligible exponent is at most \(\lfloor W_*\rfloor\) and \(R\ge1\).
The uniform positive main term in (7) dominates its error for large \(L\), proving the infimum bound simultaneously over all allowed rows and grids.
This negates the uniform uncorrected bound on the enlarged class in \([1/2,1)\).
The examples retain a fixed positive measure and their entire cyclotomic part can be canceled.
They do not test the needed upper bound on irreducible shrinking minima or disprove the criterion with arbitrary torsion corrections.
Neither alternative of G0001 follows.

### Source checks and limits of reuse

I checked the objection in `mathematics/erratum.md` concerning torsion averages against the retained DH24b preprint, arXiv:1909.06051v2, pp. 7 and 18–20.
Page 18 uses \(1/\bar w\).
Proposition 4.5 excludes nontorsion circle zeros and retains the coefficient height in the error for a signed mean.
The exceptional term in (4.9)–(4.10) uses \(N^{-2}\) and the subgroup size.
Here \(N=2n\) and the full group has size \(n\), so (2) bounds that term directly without invoking the proposition or the individual bound conjectured on p. 7.
No assertion about a proper subgroup, the varying auxiliary in (8.4) or loss of rank by padding is needed.
This review leaves the separate strategy questions in the erratum untouched.

The power congruence in the dyadic argument is proved in the cited project chain.
Its attribution to Mazur and Petrenko is missing at this use.
I verified [MP10, Theorem 1.1(ii), printed p. 184](../../literature/pdf/MP10.pdf#page=2) against [the earlier identification](../../claims/Yin_C_G0345_v206.md#congruence).
For \(be=2^v q\) with \(q\) odd, take the integral companion matrix of \(P_{[q]}\), prime two and parameter \(v+1\).
The two characteristic polynomials are exactly \(P_{[2be]},P_{[be]}\) with full multiplicities.
This supplies the source credit to carry into the claim without adding an unresolved proof premise.

I accepted the remaining established inputs at the statements and applications recorded below.
I rechecked the current pair identity and both sampling inequalities directly, since the current proof prefixes of C0147 v199 and v202 did not reproduce the earlier review digests.
For v206 the proof through line 138 reproduces R1486's digest on omission of just the added MP10 attribution line.
For C0917 v111 the current proof through line 283 matches R1763's digest, including the qualification about earlier mass in R1693.
I used prior findings only on the indicated unchanged mathematics and relied on their deeper checks at that scope.
The arithmetic norm finding in R0515 is a self-review.
I checked the descent directly and compared R1126's independent application.
I found no other unresolved source issue affecting this use.
I did not repeat whole external proofs, re-audit unrelated conclusions of the earlier claims or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v214.md#statement) | All hypotheses, norms, multiplicities, clipping and signed rows in (1)–(3), including empty sides. |
| [Finding](#finding) | [Root distances](../../claims/Yin_C_G0147_v214.md#clipping) | Complete product, spacing, full exceptional logarithm and exact DH24b comparison. |
| [Finding](#finding) | [Exact values](../../claims/Yin_C_G0147_v214.md#rank) | Primitive orbit, quotient places in (4), coefficient recovery, joint and smaller grids. |
| [Finding](#finding) | [Exceptional evaluations](../../claims/Yin_C_G0147_v214.md#outliers) | All of (5), original discriminant, powered repetitions and dependence on the subset. |
| [Finding](#finding) | [Integral family](../../claims/Yin_C_G0147_v214.md#countertest) | Every assertion of (6)–(8), all quantifiers on powers, rows, signs and grids. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0147_v214.md#powered) | Orders, squarefreeness, multiplicities in (9), separation and signed means. |
| [Finding](#finding) | [Logarithmic profile](../../claims/Yin_C_G0147_v214.md#profile) | Equation (10), Fourier limits, correlations, both sampling applications and all height asymptotics. |
| [Finding](#finding) | [Two signs](../../claims/Yin_C_G0147_v214.md#signs) | Uniform finite arc selection, both proportions, clipping and the two-power example. |
| [Finding](#finding) | [Dyadic inputs](../../claims/Yin_C_G0147_v214.md#tower) | Irreducibility, degrees, means, nonidentity, divisibility and sign of the first discrepancy. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0147_v214.md#weights) | Every definition and bound through (11), including mean, supremum and clipping. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0147_v214.md#signed) | Derivative signs, Fourier and Fejér factors, square preimages, interpolation and absolute errors. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v214.md#scope) | Both lower bounds, sufficient tests, small-window divergence and exact extent of falsification. |
| [Finding](#finding) | [C0147 v21 spectrum](../../claims/Yin_C_G0147_v21.md#spectrum) | Integral primitive evaluation and embedding multiplicities in (1). |
| [Finding](#finding) | [C0147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | Reflected discriminant estimate (2) only, with the torsion extension checked in v214. |
| [Finding](#finding) | [C0147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Affine error in (1) at rotation minus one, including near cells and boundary singularities. |
| [Finding](#finding) | [C0147 v52 convex](../../claims/Yin_C_G0147_v52.md#convex) | Single-grid product only, with nonvanishing on this grid sufficient. |
| [Finding](#finding) | [C0147 v52 orbit](../../claims/Yin_C_G0147_v52.md#orbit) | Finite-place calculation for integral numerator and denominator only. |
| [Finding](#finding) | [C0147 v89 product](../../claims/Yin_C_G0147_v89.md#product) | Comparison of (1) at prime two and dyadic exponent with the absolute moment. |
| [Finding](#finding) | [C0147 v189 profile](../../claims/Yin_C_G0147_v189.md#profile) | Comparison of unit resultants, large one-sided means and invariance under coprime powers. |
| [Finding](#finding) | [C0147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Circle pair identity (1), including common roots, without the length theorem. |
| [Finding](#finding) | [C0147 v200 window](../../claims/Yin_C_G0147_v200.md#window) | Least dyadic multiplier, half-open window and hypotheses on the shrinking inputs. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Definitions and both inequalities in (1), including large degrees and common factors. |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided error (2) and the sign of the reverse sampling loss. |
| [Finding](#finding) | [C0147 v206 corrections](../../claims/Yin_C_G0147_v206.md#corrections) | Scope of the comparison allowing arbitrary torsion factors. |
| [Finding](#finding) | [C0147 v206 alternative](../../claims/Yin_C_G0147_v206.md#alternative) | Quantifier on the subsequence and absence of a common dyadic restriction. |
| [Finding](#finding) | [C0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm descent (17)–(19), degree, positive measure and unit preservation. |
| [Finding](#finding) | [C0345 v206 congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Source identification of the prime-power characteristic-polynomial congruence. |
| [Finding](#finding) | [C0904 v244 digits](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction, also at two and for repeated roots. |
| [Finding](#finding) | [C0910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the center for the deficient-rank perturbation only. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational reciprocal perturbations, field coordinates and combined rank. |
| [Finding](#finding) | [C0910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Formula (2) with values alone at order twice the grid size. |
| [Finding](#finding) | [C0911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Full power conventions, (3), positive unit extraction, descent and reciprocity. |
| [Finding](#finding) | [C0917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Identity (2) before absolute values, linear factors, boundary logs and the two coefficient sums. |
| [Finding](#finding) | [C0917 v7 transfer](../../claims/Yin_C_G0917_v7.md#transfer) | Signed power factorization and Haar averaging at the square power. |
| [Finding](#finding) | [C0917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | First divergence in (2) under (1), including the exact strict depth threshold. |
| [Finding](#finding) | [C0917 v111 data](../../claims/Yin_C_G0917_v111.md#data) | Uncorrected one-prime products and the difference assertion of (5). |
| [Finding](#finding) | [C0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral Euler list, exterior labels, positive depth and surviving pole in (7). |
| [Finding](#finding) | [C0917 v111 missing](../../claims/Yin_C_G0917_v111.md#missing) | Vanishing omitted term for the empty subset. |
| [Finding](#finding) | [C0917 v111 radial](../../claims/Yin_C_G0917_v111.md#radial) | Occupied count, uniform variation at fixed rank and order of limits. |
| [Finding](#finding) | [C0917 v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Fixed prime two and normalization by the whole exponent. |
| [Finding](#finding) | [C0917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Integral constant-one recursion used in the fixed-prime comparison. |
| [Finding](#finding) | [C0917 v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Radial estimate (1) with integral constant-one inputs and the actual occupied count. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflection (2) and one real even interpolant in (3) through twice the endpoint. |
| [Finding](#finding) | [C0917 v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Fixed-rank coefficient extraction (4) and the earlier-mass qualification. |
| [Finding](#finding) | [C0917 v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure implication (2), strict depth and uniform constants. |
| [Finding](#finding) | [C0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Negative occurrences square to positive occurrences with prime set consisting of two. |
| [Finding](#finding) | [C0917 v110 single](../../claims/Yin_C_G0917_v110.md#single) | Trimmed endpoint in (2) and the fixed-rank argument at the scope of v111. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#contract) | Full integer-polynomial question, content reduction and limits of a special-class result. |
| [Finding](#finding) | [Selected decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the continued individual Task only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for total logarithmic measure, for scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement of 2026-12-15. |
| [Finding](#finding) | [Window question](../../strategies/Yin_S_G0008.md#signed-frobenius) | Positive mean and pair-height question only, without relying on the route estimates. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, multiplicities and total measure in one variable. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) after removing zero roots, including integrable boundary zeros. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 for the monic translate at two. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, places, field extension and all conjugate multiplicities. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Survey §5.1, (15), as cited in the descent. |
| [Finding](#finding) | [Smy08 U002 conventions](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocal convention for the nonzero irreducible unit endpoint. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original theorem on p. 169 below the plastic number, with zero and one excluded. |
| [Finding](#finding) | [Sil12 U001](../literature/Sil12/Yin_U001.md#sil12-u001) | Triangular weights and nonnegative Fejér kernel in §6, pp. 769–771. |
| [Finding](#finding) | [Ope26k U001](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Scalar product formula with normalized local degrees in the totally imaginary cyclotomic field only. |
| [Finding](#finding) | [DH24b U001](../literature/DH24b/Yin_U001.md#dh24b-u001) | Univariate hypotheses and distinctions between coefficient height, signed mean and individual distance. |
| [Finding](#finding) | [DH24b p. 7](../../literature/pdf/DH24b.pdf#page=7) | Conjecture 1.5 as an individual distance comparison only. |
| [Finding](#finding) | [DH24b p. 18](../../literature/pdf/DH24b.pdf#page=18) | Conjugation in reflection and the projective coefficient height in the erratum check. |
| [Finding](#finding) | [DH24b p. 19](../../literature/pdf/DH24b.pdf#page=19) | Proposition 4.5, (4.8), group, excluded roots, coefficient height and exceptional scale. |
| [Finding](#finding) | [DH24b p. 20](../../literature/pdf/DH24b.pdf#page=20) | Equations (4.9)–(4.10), exceptional sum and subgroup normalization. |
| [Finding](#finding) | [MP10 p. 184](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) on integral matrices for prime two, used for attribution. |
| [Finding](#finding) | [R1273](Yin_R_G1273_v1.md#finding) | Primitive height identity only. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Original discriminant and reflected energy at the earlier hypotheses. |
| [Finding](#finding) | [R1304](Yin_R_G1304_v1.md#finding) | Regular-grid interpolation, arithmetic product and finite places only. |
| [Finding](#finding) | [R1342](Yin_R_G1342_v1.md#finding) | Prime valuation scale in the absolute comparison. |
| [Finding](#finding) | [R1460](Yin_R_G1460_v1.md#finding) | Earlier cyclotomic family and permutation by coprime powers. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Comparison of the circle identity with the current direct check. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | Endpoint quantifiers and degree-preserving dyadic placement. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Comparison of both directions of sampling and primitive evaluation with the direct check. |
| [Finding](#finding) | [R1486](Yin_R_G1486_v1.md#finding) | Scope of the general alternative and the source credit identified for the power congruence. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm descent in C0231, compared with the direct calculation. |
| [Finding](#finding) | [R0562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Characteristic-polynomial congruence and MP10 attribution. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Universal coefficient contraction with repeated roots. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rational coordinates and rank count, including saturation. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the coefficient lift, descent and small-measure unit reduction. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Pre-estimate coefficient identity, signs, Fejér weights and boundary limits. |
| [Finding](#finding) | [R1214](Yin_R_G1214_v1.md#finding) | Preimage product, signed multiplicities and averaging. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier review of the difference assertion, including its qualification on earlier mass. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 difference proof at a fixed prime with trivial corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Constant-one Euler recursion. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Integer radial estimate at an occupied index, including multiplicity control. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection signs, scaled-circle bound and interpolation through twice the endpoint. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Coefficient at the first remaining occupied index and dependence on prior mass. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate and uniformity for the fixed-prime application. |
