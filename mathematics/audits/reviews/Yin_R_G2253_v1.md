---
author: Yin
---

# Independent review of the centered cost of a jump in C933 v153

## Finding

At 2026-12-27T04:01 UTC I found no mathematical gap in the [proposition](../../claims/Yin_C_G0933_v153.md#statement), the finite estimate (18), either period choice or the cyclic consequences (22)–(24).
For a genuine jump the scaled sum of the two real interval energies and the centered gap energy tends to infinity under (2).
For a periodic lift the total cost in (23) grows faster than \(h/\mu\) when the number \(h\) of genuine jumps is positive, even when it varies.
These conclusions leave gaps comparable to the interval length untreated and give no verdict on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in proof development or repair.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v153.md`, lines 1–472, all 23,425 bytes, SHA-256 `087A0DD23A038165EA0653388A4CF92FF61FF863D809F1C1486F2699070CF903`.
I received the fixed input, the original question, the review scope and the main agent's startup and allocation facts.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories excluded.
Only then did I consult the applicable input decisions, earlier findings and source evidence.
I used no proposer dialogue, author defense, other research route or prior conclusion on this candidate.

### The two continuations and the integral numerator

The two end coefficients of \(P\) allow unique propagation in both directions over the reals and modulo one, starting with any \(d\) successive entries.
This includes \(L=d\), when no real equation is imposed inside an interval.
Both continuations therefore reduce to the same bilateral \(x\), even if the initial lists visit a residue several times.
Irreducibility in characteristic zero gives simple roots, and a torsion root would force \(\mu=0\).
The Vandermonde expansion is unique since starting at index \(j\) multiplies the column for \(b\) by \(b^j\ne0\).

For \(k\ge0\), the sum \(\sum_b b^k/P'(b)\) is the coefficient of \(X^{d-1}\) in the remainder of \(X^k\) by interpolation.
It is integral, zero before \(k=d-1\) and one there.
Reversing the columns of the pairing matrix thus gives a triangular integer matrix of determinant one.
The first \(d\) integral differences give exactly one \(r\in R\), and bilateral propagation followed by uniqueness gives both identities in (6).
In particular \(r\ne0\) exactly for a genuine jump.

Writing \(A_j=(R_b(S)u)_j\), the weighted sum of \(A_{j+1}-bA_j\) over the \(g+d\) starts gives \(A_g-b^{g+d}A_{-d}\).
The two endpoint windows give \(P'(b)c_b^+b^g\) and \(P'(b)c_b^-b^{-d}\), respectively.
This gives the sign and factor \(-b^g\) in (7), independently of the gap filling, also for \(g=0\).
The block vanishes at all roots precisely for \(r=0\), and monic division gives the asserted divisibility in \(\mathbb Z[X]\).
With separate choices on repeated residues this calculation concerns the integer list.
It gives cyclic errors when the entries come from one periodic lift.

### Root estimates and the order of the new point

Each exterior \(b\) has inner partner \(1/\bar b\).
For a nonreal exterior root, its conjugate gives a second disjoint pair and contributes separately to \(\mu\).
For \(v=\log|b|>0\), subtracting the inner row from the outer Vandermonde row scaled by \(e^{-(d-1)v}\) bounds every difference by \(\min(1,(d-1)v)\).
Since \(1-e^{-2v}\ge d^{-1}\min(1,(d-1)v)\), the determinant floor and at most \(d/2\) disjoint pairs give
\[
 \prod_{|b|>1}(1-|b|^{-2})\ge d^{-d}e^{-(d-1)\mu}\ge e^{-2B}.
\]
Each factor dominates the product and is at most \(2v\), proving (8) for both radii and for \(\mu\).
Deleting one root from the full Vandermonde leaves a determinant bounded by the product of \(d-1\) row norms, giving exactly \(\Gamma\) as an upper bound for \(1/|P'(b)|\).
The bound \(M\) follows by multiplying the coefficient norms of the other linear factors.

For (10) each fixed coefficient of \(R_b\) multiplies a sublist of length \(L-d+1\) and norm at most \(\sqrt E\).
The triangle inequality costs \(M\sqrt E\) for the whole vector of starts.
Every neutral evaluation on the left has the same modulus, giving the square root saving with no independence assumption.
The starts \(-d,g\) in (9) give the factors \(|b|^d,|b|^{-g}\) in (11).
The product of their maxima is \(e^{(d+g)\mu}\) since the constant term has modulus one.
All \(d\) embeddings count, and \(|N_Kr|\ge1\) also rules out \(E=0\).

In (13) every denominator is nonzero and \(y_{j+p}-y_j=z_j\), so the real trace reduces to a point of \(K_p(P)\) for any such \(p\).
For \(v=r/(a^p-1)\), the image of \(u=Q(a)\) under the map to \(H_Y\) vanishes exactly when \(\operatorname{Tr}_K(vua^j/P'(a))\) is integral for every \(j\).
The pairing above identifies this condition with \(vu\in R\).
Thus the surjection induces \(R/I\simeq H_Y\), with \((a^p-1)R\subseteq I\).
Multiplication by the nonzero field element \(v\) has determinant \(N_Kv\), giving
\[
  1\le [R:vI]=\frac{|N_Kr|}{|N_K(a^p-1)|}|H_Y|,
  \qquad |H_Y|\le |N_K(a^p-1)|.
\]
The index calculation holds for this order in every signature.
Under (12) the norm in the denominator is between \(2^{-(d-s)}\kappa_p^{-s}e^{p\mu}\) and \(2^de^{p\mu}\).
Combining with (11) and increasing \(\log E\) to \(\log^+ E\) gives (14) with one term per neutral root.

### Comparing the periods and charging the finite error

The endpoints of \(J_p\) give exactly \(p\) successive integers for both parities.
They include \(G\) and stay inside the two intervals and their gap.
Each observation counts once modulo \(p\), and the comparison with \(x\) retains every occurrence modulo \(n\), giving \(C_p\le E+F\) without any relation between the periods.
Subtracting the full right continuation in (13) cancels the unshifted right term and leaves \(-c_b^+b^{j+p}\) in the numerator of (15).

For an interior root the starting indices \(-L,g\) give exponents \(j+L\ge p/2\) and \(j+p-g\ge p/4\).
The inverse denominator has modulus at most two.
For an exterior root the starts \(-d,g+L-d\) and the factor \(2|b|^{-p}\) give exponents \(j+d-p,j-g-L+d\le-p/4\).
Thus each off-circle term costs at most \(4M\Gamma\sqrt E\,e^{-\lambda p/4}\).
Each neutral term uses (10) twice and costs at most \(2M\Gamma\kappa_p\sqrt{E/(L-d+1)}\).
Adding over the roots and multiplying by \(\sqrt p\) proves (16).
The torus distance to \(x_j\) is at most \(|y_j-f_j^+|\) everywhere, including the gap.
The triangle inequality on this same list proves (17) without controlling the real continuation on the gap.

I checked v113 (1) with \(n\) there replaced by \(p\) and its point by \(Y\).
The character test on the shifts detects exactly the kernel of the polynomial action.
Two independent copies of the Poisson differences with individual Poisson means \(\mu/4\) give the collision factor \(e^{-\mu D}\), and one copy gives \(e^{-\mu D/2}\).
Writing \(T=\sum_{w\in H_Y}e^{\mu(p-D(w))}\), convexity and Cauchy–Schwarz give
\[
 p\mu e^{-\mu D(Y)/2}\le -p\mu-\log|H_Y|+2\log T.
\]
The \(p+d\) observations separate translated ellipsoids since the integral coordinate differences have modulus at most \(4/16\).
Evaluation at all roots bounds the square root of the Gram determinant by \((p+d)^{d/2}e^{(p+d)\mu}\).
The cube of side \(1/(8\sqrt d)\) and the symmetric cosine loss \(\pi^2/128\) give \(\log T\le p\,p_P(\mu)+p\mu+B_{p,d}\) with exactly the four terms in the candidate.
Here the nonnegative Fourier expansion and concatenation make the fixed-polynomial pressure the supremum of the normalized log integrals.
This verifies the coefficient two on \(B_{p,d}\) for every admissible period, including a point of smaller least period.
By (17), \(D(Y)\le2\pi^2(\sqrt{C_p}+\eta_p\sqrt E)^2\), so the exponential in (18) is at most the one in v113.
The minus sign on the log order makes (14) an upper bound on its contribution after substitution, yielding (18).

### Selection and uniformity

For one neutral root two bad choices in \([N,N+d]\) would have a difference \(1\le t\le d\) with \(|b^t-1|<2^{1-d}e^{-d\mu}\).
The other \(d-1\) norm factors cost at most \(2^{d-1}e^{t\mu}\), contradicting the nonzero integer norm.
At most \(s\) choices are lost among \(d+1\), and \(2^de^{d\mu}\le(2d)^d\) since \(d\ge3\) when neutral roots occur.
For \(s=0\) the definition gives \(\kappa_p=1\) and \(p=N\) works.

The optional prime choice uses v146 (16) with its absolute threshold and \(\log N\ge8B\).
The product at one gives \(\|\theta\|\ge2^{1-d}e^{-\mu}/(2\pi)\ge1/(8N)\) for \(b=e^{2\pi i\theta}\).
For each angle at most one prime has \(\|p\theta\|<1/(8N)\), since two nearest fractions with distinct prime denominators would be reduced and have cross difference of modulus less than one.
Their union costs \(O(d\log N/N)=o(1)\) in logarithmic prime weight.
On the surviving primes the truncated average in C901 v29 (2) bounds the sum of neutral losses by \(O(s)\) for some prime.
The radial estimate bounds each off-circle logarithmic error by an absolute constant.
Adding \(\log|P(1)|\ge0\) to the cyclotomic log norm in v146 (16) gives \(\log|N_K(a^p-1)|\ge p\mu-O(d)\).
Isolating each neutral factor using the upper bound \(2^{d-1}e^{p\mu}\) on the other factors gives \(\log\kappa_p=O(d)\le B\) eventually.
The proof of (3) already works with (19).

By (8), \(\mu\to0\) forces \(d\to\infty\).
In (20) the ceiling of \(Le^{-8B}\) lies between the stated bounds and \(g/N\to0\).
For (5) with \(0<\delta\le1\), \(L^{\delta/2}\ge e^{8B}\) and \(1-\delta/2\ge\delta/2\) give the same bounds after rounding \(L^{1-\delta/2}\) up, with \(g/N\le L^{-\delta/2}\).
For \(\delta>1\) the zero gap observation uses the stated size condition for \(\delta=1\).

Both choices give \(p/L\le4e^{-8B}\), \(g/p\to0\) and \(p\min(\lambda,\mu)\ge p^{3/4}/2\) since \(e^{2B}\le p^{1/4}\).
Thus (12) holds eventually.
The formula for \(\log(dM\Gamma)\) is bounded by \(B+d\) using \(\log d+\frac{d-1}{2}\log(d-1)\le d\log d\).
With \(L-d+1\ge L/2\) and \(\kappa_p\le e^B\), the two contributions to \(\eta_p\) in (16) are bounded by \(4\sqrt2 e^{-B}\) and \(4p^{3/4}e^{-p^{3/4}/8}\).
Both tend to zero uniformly in the chosen lists.

On a subsequence with \(\mu(E+F)\le C\), one has \(\log^+ E\le\log^+(2C)+2B\).
The term \((d+g)\mu\) in (14) costs \((d+g)/p\) after division.
All remaining terms of \(Q_p(E)+2B_{p,d}\) cost \(O_C((dB+d\log p)/p^{3/4})=o(1)\) after division since \(d\le B\le(\log p)/8\).
The upper index bound then gives the claimed order ratio together with (14).
The first conclusion of v136 (1) applies to these monic inputs with the same total natural logarithm, ascending remainder columns, \(2\pi\) phases and Haar probability.
Its length limit is taken at each fixed \(P\), so no rate of convergence at the chosen \(p\) is needed.
The right side of (18) tends to zero, contradicting the lower limit of at least \(e^{-\pi^2 C}>0\) on its left.
This proves (3), including the inference about \(F\) when \(\mu E\) stays bounded.
Centering gives (4), and \(2L+g\le2n\) for \(n\ge L+g\) bounds the cost of the list by twice that of its residue image.

### Cyclic multiplicities and the comparisons

Every length \(L\) end segment determines the continuation of its full recurrence interval.
Translating a minimizing genuine gap to zero preserves the recurrence and gives (2) by the bound on the maximum gap.
Even for varying \(k,h\), a bounded subsequence of minima in (22) would therefore contradict (3).
Each interval entry occurs at most once in a first segment and once in a last segment, and each gap entry occurs at most once overall.
Writing \(A\) for the total real interval energy and \(F_*\) for the total centered gap energy gives
\[
 h\min_{i\in\mathcal J}\mu(E_i+F_i)
 \le \mu\sum_{i\in\mathcal J}(E_i+F_i)
 \le\mu(2A+F_*)\le2\mu(A+F_*).
\]
This proves (23), gives (24) for actual centered interval choices and forces \(\mu F_*/h\to\infty\) when \(A=O(h/\mu)\).
Replacing \(h\) by \(k\) is justified when every jump is genuine.

For \(k=1\) the preceding continuation is \(f^+_{j+n}\).
The first and last lists in the interval of length \(m\) share \(\max(0,2L-m)\) residues, including the entire interval when \(m=L\).
Equality across every gap, including the wrap, would identify a single real solution with its \(n\)-translate.
Every coefficient would vanish since \(b^n-1\ne0\), forcing \(x=0\) also in the gaps.
The initial vector \((1,0,\ldots,0)\) extends integrally to a nonzero real solution.
Repeating its restriction to the interval with zeros in the gap gives a periodic lift of zero with a genuine jump.
Centering this lift erases the jump, and signs at ties matter for the real equations.

For v142 translate the start \(-d\) to zero and take \(t=g+d\) and quiet length \(L'=L-d\).
The zero starts are \([-L,-d-1]\) and \([g,g+L-d-1]\), and \(L'+\max(d,t)=L+g\).
The Salem bound applies to the single periodic lift when \(L'\ge d^2\) and the stated period condition holds, with shared coordinates counted once there.
For \(g=\lfloor L^{1/3}\rfloor\) and \(L\ge e^{24B}\), (8) gives \(2\mu g/d\ge L^{1/4}/(2d)\) eventually.
Since \(d\le(\log L)/24\), this exponent divided by \(\log L\) tends to infinity.
The exponential loss hence dominates the polynomial prefactor when only the unit lower bound for the resultant is used.
The comparison with v146 (20) concerns the centered complement of its constructed prefix at the original prime period.
In v140 the fixed hyperbolic quotient has summable exponential tails on both sides, allowing the folding period to grow at that fixed input.
Here the neutral summands in (16) require the stated joint control of \(p/L\) and \(\kappa_p\).

### Fixed inputs and source evidence

I checked the selected proved decisions and the applicable independent findings for the six cited versions of C933.
The mathematical prefixes of v113, v118, v136, v142 and v146 reproduce the digests in their selected findings.
For v140 I reproduced the R2157 digest in memory by reversing the clarification of the prime hypothesis beside (5).
The hyperbolic passage is unchanged.
I used the two independent reviews of v136 for the general pressure theorem, including its order of limits, without repeating the reviews of its underlying recovery lemmas.

I found the local source evidence sufficient for the uses checked here.
Smy08 fixes the total measure including multiplicities.
For the product densities in v136, Tao11, Theorem 1.7.15, applies to nonnegative functions on the finite products of Haar probability and finite-dimensional Lebesgue spaces.
For the optional prime estimate I checked the reduced approximation error \(1/(qQ)\le q^{-2}\) in the Vaughan range of C901 v29 and the reduced classes in its small denominator range.
With \(\ell=\log N\), Vaughan's logarithmic loss leaves \(O(N\ell^{-40})\) per mode for \(\ell^{100}\le q\le N/\ell^{100}\).
The absolute Siegel–Walfisz error at exponent 400 absorbs \(O(\ell^{112})\) classes and variation \(O(\ell^{103})\) after normalization.
I accept these external inputs at the recorded statement and application scope, with no effective prime threshold required.
The local telescoping and concatenation calculations suffice for the identities associated with LS05 and DGB16.
I used the cited local inspections without reopening external originals or re-auditing their full proofs.
This review covers the intermediate argument and its stated interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v153 Question](../../claims/Yin_C_G0933_v153.md#origin) | I checked the proposed use of the difference at a single jump under bounded scaled local energy. |
| [Finding](#finding) | [C933 v153 Two continuations](../../claims/Yin_C_G0933_v153.md#statement) | I checked the polynomial hypotheses, actual lifts, multiplicities, scale conditions and conclusions (1)–(5). |
| [Finding](#finding) | [C933 v153 Integral difference](../../claims/Yin_C_G0933_v153.md#difference) | I checked propagation, trace duality, genuineness, the sign in (7) and independence of the filling. |
| [Finding](#finding) | [C933 v153 Interval estimates](../../claims/Yin_C_G0933_v153.md#observations) | I checked both radial floors, the derivative bound, the vector norm over starts and all factors in (11). |
| [Finding](#finding) | [C933 v153 Auxiliary point](../../claims/Yin_C_G0933_v153.md#period) | I checked the translation difference, kernel, fractional index and both bounds on the group order. |
| [Finding](#finding) | [C933 v153 Coordinate comparison](../../claims/Yin_C_G0933_v153.md#comparison) | I checked the whole period for both parities, repeated indices and all three root ranges in (15)–(17). |
| [Finding](#finding) | [C933 v153 Finite inequality](../../claims/Yin_C_G0933_v153.md#pressure) | I checked both substitutions, the pressure normalization and every finite error term in (18). |
| [Finding](#finding) | [C933 v153 Choice of period](../../claims/Yin_C_G0933_v153.md#selection) | I checked the exclusion count in (19), the empty neutral set and the optional dyadic prime argument. |
| [Finding](#finding) | [C933 v153 Divergence](../../claims/Yin_C_G0933_v153.md#limits) | I checked rounding, the uniform losses in (21), the normalized logarithmic errors and the subsequence contradiction. |
| [Finding](#finding) | [C933 v153 Several jumps](../../claims/Yin_C_G0933_v153.md#cyclic) | I checked selection of a minimizing gap, both multiplicities and the precise divisor in (22)–(24). |
| [Finding](#finding) | [C933 v153 One interval](../../claims/Yin_C_G0933_v153.md#wrap) | I checked the translated solution, exact overlaps, nonzero points and the integral lift of zero. |
| [Finding](#finding) | [C933 v153 Range and comparisons](../../claims/Yin_C_G0933_v153.md#scope) | I checked the transferred hypotheses, decay in the Salem example and the limits of the three comparisons. |
| [Finding](#finding) | [C933 v146 Measure and root set](../../claims/Yin_C_G0933_v146.md#statement) | I matched the reciprocal unit hypotheses, total measure, root count and degree parameter. |
| [Finding](#finding) | [C933 v146 Trace pairing](../../claims/Yin_C_G0933_v146.md#quotient) | I verified the dual of the power basis and the norm as a multiplication determinant. |
| [Finding](#finding) | [C933 v146 Reciprocal pairs](../../claims/Yin_C_G0933_v146.md#radial) | I verified (7)–(8) and the lower bounds for every off-circle logarithmic radius and the total measure. |
| [Finding](#finding) | [C933 v146 Product at one](../../claims/Yin_C_G0933_v146.md#construction) | I checked the conversion between the two log norms in (9). |
| [Finding](#finding) | [C933 v146 Prime selection](../../claims/Yin_C_G0933_v146.md#primes) | I verified the threshold, discarded weight and absolute error in (16)–(17). |
| [Finding](#finding) | [C933 v146 Centered complement](../../claims/Yin_C_G0933_v146.md#centered) | I checked the original period, prefix and tail cost in (20) for the comparison. |
| [Finding](#finding) | [C933 v142 Isolated Salem block](../../claims/Yin_C_G0933_v142.md#statement) | I checked the quiet length, period, union of residues and resultant factor in (2). |
| [Finding](#finding) | [C933 v142 Forward error polynomial](../../claims/Yin_C_G0933_v142.md#powers) | I checked the order and weights in (3) after translating the start. |
| [Finding](#finding) | [C933 v142 Real embeddings](../../claims/Yin_C_G0933_v142.md#resultant) | I checked the origin of the exponential loss and the unit determinant lower bound. |
| [Finding](#finding) | [C933 v118 Index calculation](../../claims/Yin_C_G0933_v118.md#index) | I checked the kernel and covolume argument for its extension beyond the Salem setting. |
| [Finding](#finding) | [C933 v113 Finite pressure bound](../../claims/Yin_C_G0933_v113.md#statement) | I matched the arbitrary period, generated subgroup, cosine cost and constants in (1). |
| [Finding](#finding) | [C933 v113 Character average](../../claims/Yin_C_G0933_v113.md#dual) | I checked the Poisson means, indicator, collision identity and the two copies of the exponential sum. |
| [Finding](#finding) | [C933 v113 Packing estimate](../../claims/Yin_C_G0933_v113.md#volume) | I checked the additional observations, determinant, cube and symmetric cosine loss. |
| [Finding](#finding) | [C933 v136 Pressure at the total measure](../../claims/Yin_C_G0933_v136.md#statement) | I used the first conclusion of (1) at fixed-polynomial pressure with unrestricted exterior multiplicity. |
| [Finding](#finding) | [C933 v136 Product integration](../../claims/Yin_C_G0933_v136.md#comparison) | I checked the normalization of the comparison density and the fixed-input cost in (10). |
| [Finding](#finding) | [C933 v136 Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the order of the two length limits and the unrestricted pressure conclusion. |
| [Finding](#finding) | [C933 v140 Hyperbolic setting](../../claims/Yin_C_G0933_v140.md#statement) | I checked the fixed pair and root restrictions attached to (6). |
| [Finding](#finding) | [C933 v140 Folding a quotient](../../claims/Yin_C_G0933_v140.md#hyperbolic) | I checked the two tails and freedom to increase the period at each fixed pair. |
| [Finding](#finding) | [C933 v111 Laurent coefficients](../../claims/Yin_C_G0933_v111.md#quotients) | I checked the geometric expansions and dependence of the decay rate on the input. |
| [Finding](#finding) | [C933 v90 Length limit](../../claims/Yin_C_G0933_v90.md#elementary) | I checked the exponential normalization and concatenation of vanishing words. |
| [Finding](#finding) | [C345 v626 Dual basis](../../claims/Yin_C_G0345_v626.md#conductor) | I checked the interpolation moments and antidiagonal entries used in v146. |
| [Finding](#finding) | [C904 v295 Monic interpolation](../../claims/Yin_C_G0904_v295.md#moments) | I checked the recovery of coefficients from the Laurent expansion at infinity. |
| [Finding](#finding) | [C345 v280 Paired rows](../../claims/Yin_C_G0345_v280.md#radial) | I checked row subtraction for disjoint reciprocal conjugate pairs. |
| [Finding](#finding) | [C933 v1 Polynomial discriminant](../../claims/Yin_C_G0933_v1.md#discriminants) | I checked the derivative product and the local Vandermonde bound in (16) attributed to Mah64. |
| [Finding](#finding) | [C901 v29 Truncated prime average](../../claims/Yin_C_G0901_v29.md#prime) | I checked (2), its logarithmic weights, two denominator ranges and removal of truncation in v146. |
| [Finding](#finding) | [R2243](Yin_R_G2243_v1.md#finding) | I checked its coverage of v146 trace duality, radial estimates, the optional prime choice and (20). |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | I checked its coverage of v113 (1) at arbitrary periods with the stated finite constants. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked its coverage of v136 (1), the unrestricted monic hypotheses and fixed-input limiting argument. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the second independent finding on the order of limits and absence of an exterior multiplicity bound. |
| [Finding](#finding) | [R562 v1086](Yin_R_G0562_v1086.md#finding) | I checked the scope of the prime average and the two external prime estimates used for the optional choice. |
| [Finding](#finding) | [R2159](Yin_R_G2159_v1.md#finding) | I checked the error order, overlap convention and loss in the comparison with v142. |
| [Finding](#finding) | [R2157](Yin_R_G2157_v1.md#finding) | I checked the unchanged hyperbolic argument and the separate clarification of the prime condition. |
| [Finding](#finding) | [R2133](Yin_R_G2133_v1.md#finding) | I checked the scope of the earlier fractional index argument in v118. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total natural log convention with multiplicities in Section 1 of the recorded second preprint version. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 of the preliminary edition for nonnegative densities on sigma-finite products in v136. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 for the absolute error uniform over reduced residue classes. |
| [Finding](#finding) | [Vau77](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | I checked Theorem 1 on page 136 at one frequency with a reduced approximant and the seventh logarithmic power. |
| [Finding](#finding) | [LS05](../literature/LS05/Yin_U001.md#exact-central-coordinate) | I matched the positive-time weights of (2.17) and (4.8) in the second preprint version as context for v142. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#entropy-trajectory) | I checked the subadditive limit comparison cited in v90 at the level of the block argument. |
