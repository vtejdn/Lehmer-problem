---
author: Yin
---

# Independent review of the determinant loss for a periodic trace lift

## Finding

At 2026-12-30T17:23 UTC I found no mathematical gap in (1) or (2) of [C992 v18](../../claims/Yin_C_G0992_v18.md#statement) at the stated scope.
I reviewed the entire working file `mathematics/claims/Yin_C_G0992_v18.md` with SHA-256 `5D3C2A9ABFE9D698408E0BB0D92FF87F4D51D1A84EFC91ECF297B1FC2150F457`.
The loss \(r_0b\) is negligible relative to \(\mathcal D_{2s}(S)\) uniformly over all permitted supersets of the visible frequencies.
For an actual lift with integral \(w_\xi\) before division by \(a\), this gives \(H_E\ge(c/4-o(1))\log\log s\) with the absolute constant of C992 v16.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the digest, review questions, startup facts and adoption information for earlier inputs, including the selection of R2922 for v17.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source inspections and the proof of the general determinant formula following the assessment in C230 v1.
I used no development dialogue or author defense.
This finding covers the intermediate Claim only and makes no Task determination.

### Records, local orders and embeddings

The strict minimum includes the leading coefficient and all smaller degrees.
At bounded degree the coefficient bounds at measure at most \(\log 2\) give finiteness, so \(d\to\infty\).
Strictness excludes a removable zero or a factor of smaller degree and positive measure, and small measure forces unit end coefficients.
C933 v35 supplies reciprocity on this tail and inversion pairs the roots without fixed points, giving even degree and \(P(0)=1\).
If \(F=\mathbb Q(\alpha^n)\) were a proper subfield of \(\mathbb Q(\alpha)\), all extensions of a given embedding of \(F\) would give the same modulus on \(\alpha\).
The relative norm \(\beta\) would then have total measure \(\mu/[F:\mathbb Q(\beta)]>0\) in smaller degree, contradicting strictness.
This checks the power hypothesis for C904 v302.
Every \(t_j\) is integral and invariant under conjugation, also for negative \(j\).

Write \(D_L=[L:\mathbb Q]\).
For a nonzero rational integer the local order at \(v\mid p\) is \(e_v\) times the rational \(p\)-order.
Hence the contraction gives \(h=\max_{v\mid p}\lceil u_v/e_v\rceil\ge1\).
The norm identities for \(p\) and \(a\) give \(\sum\lambda_v=1\) and \(\sum\lambda_v\theta_v=b/W\), with \(0\le\theta_v\le1\).
Under extension the two exponents \(u_v,e_v\) scale by the same relative ramification index, the visible sets above a fixed prime agree and each embedding has equally many extensions.
Thus passage to the Galois closure preserves \(h,S_*,b\) and all the embedding means, counting both members of each complex pair.

Reduction gives the exponential sum with coefficients \(m_z\bmod p\).
The \(r\) consecutive period differences starting at zero have an invertible Vandermonde matrix on the visible roots, so each satisfies \(z^T=1\).
The reduction of the entire grid is bijective onto the \(T\)-th roots in the residue closure since \(p\nmid T\).
It preserves orders, and Frobenius preserves multiplicities.
Averaging \(t_j\xi^{-j}\) over one period gives \(u_\xi^t\bmod v=m_{\xi\bmod v}\) by the geometric sum.
At \(v\mid(a)\) the coefficient congruences give \(w_\xi-u_\xi^t\in a\mathcal O_{L,v}\), forcing every frequency of \(S_v\) into the support.

In the Galois closure the proposed Chinese remainder element would have norm zero modulo \(p\) and one modulo \(v_0\), proving transitivity on primes.
Invariance of \(e_v\) and \(\mathrm N v\) identifies the image of the uniform group measure with \(\lambda_v\).
Equivariance of \(S_v\) and transitivity on \(O_\ell\) give a constant average of the indicators with total \(r_\ell\) there.
Inserting \(\theta_v\) bounds this average pointwise by \(\rho_\ell\) and gives mass \(br_\ell/W\) supported on \(S_*\).
Cancellation gives \(s\ge bK/W\), and any prime of \((a)\) gives \(s\ge r\).
This permits a proper subset of the primes above \(p\) and unequal exponents on it.

### Precision, occupation and the median

The integer period gives inversion modulo \(p^h\mathcal O_{L,v}\) at every \(v\mid p\), including those with \(u_v=0\).
The forward recurrence multiplies the coefficient of \(\xi^j\) by \(P(\xi)\), so a second inversion gives \(P(\xi)u_\xi^t\equiv0\) at that precision.
Discarding frequencies where \(P(\xi)\) is a unit leaves at most \(r_0\) rank one terms in the trace matrix modulo \(p^h\).
In the determinant expansion at least \(d-r_0\) columns must come from the error.
The matrix is the Vandermonde matrix times its ordinary transpose, so this gives the claimed rational divisibility of the polynomial discriminant even when invisible roots occur.

C933 v233 (1) gives \(\epsilon_P\to\infty\).
Since \(r_0-r\le d/p\) and \(W\ge\log p\), the discriminant bound gives \(\epsilon_P-X_p\le\log(d/p)+(\log p)/p\le C(c_0)\).
Thus \(X_p\to\infty\).
For \(W\le2\log d\) this gives \(r\ge d/(2\log d)\) eventually.
For \(W>2\log d\) it follows from \((d-r_0)W<d\log d\) that \(r>d/2-1/c_0\).
In particular empty visibility is excluded eventually, \(r_0/r\to1\) and every allowed \(s\) tends to infinity.

In C904 v302 choose just \(p\), multiplicity index one and precision one.
Every selected residue is a zero modulo \(p\) of order prime to \(p\).
The two sums in that estimate become \(X_p\) and \(X_p\sum_\ell r_\ell\rho_\ell/r\), and the positive part of the deficit equals \(\epsilon_P\) eventually.
For each fixed \(j\) division by \(jX_p\) bounds the upper limit of the weighted mean by \(2C/j\).
Taking \(j\to\infty\) afterwards proves (5).
For every collection carrying at least half the visible roots, Cauchy–Schwarz gives \(K_{\mathcal B}/r\ge r/(4\sum_\ell r_\ell\rho_\ell)\to\infty\) uniformly.

At one fixed prime above \(p\), exactly \(r_{\mathcal B}\) roots of \(Q_{\mathcal B}\) have unit trace coefficient.
Each corresponding \(P(\xi)\) has order at least \(he_v\), and the remaining factors are integral.
The monic resultant is a nonzero rational integer since \(P\) has no torsion root.
Dividing its local order by \(e_v\) proves (6) even for a ramified prime with \(u_v<he_v\).
The normalized Taylor columns in C230 v1 cancel the within-node Vandermonde factors, leaving powers \(q^2,1,2q\) on the two absolute discriminants and the absolute resultant in the squared determinant.
Both absolute discriminants are at least one, including the case of degree one.
The squared column bound contributes \((2j+1)\log n+2n\log^+|\alpha|\) to the logarithmic upper bound at derivative index \(j\).
Summing and including the torsion columns gives \((K_{\mathcal B}+q^2d)\log n+2qn\mu\).
For \(x=K_{\mathcal B}/d\ge1\), division by \(2qK_{\mathcal B}\) with \(q=\lfloor\sqrt x\rfloor\ge\sqrt x/2\) and \(n\le2K_{\mathcal B}\) gives (7).

Including ties in each half gives \(r_-,r_+\ge r/2\) even if every density equals the median.
The two inequalities \(r_-\le\gamma K_-\) and \(\gamma r_+\le\sum_\ell r_\ell\rho_\ell\) give \(\gamma^{-1}\le2K/r\) and \(\gamma=o(1)\).
This suffices for \(W\le2\log d\).
For larger \(W\), \(K_+/d\to\infty\) and \(r_+\ge\gamma K_+\), so (7) on the upper half gives \(W\gamma=o(\log d)\) since \(\log(2x)/\sqrt x\) is bounded.
The two half estimates never require disjointness.

### The full set and the prime average

Failure of uniformity would select a subsequence and data with \(\mathcal D_{2s}(S)\le C_0r_0 b\) since the determinant mean is eventually positive.
C992 v16 (1) then gives \(sB_s\ll rb\), and (3) gives \(rW/K\ge rb/s\gg B_s\).
For \(W\le2\log d\) this bounds \(K\) by \(O(d\log d)\).
Otherwise \(x=K/d\to\infty\), and (7) for all orders gives \(B_s\ll(\log d)/\sqrt x+O(1)\).
As \(B_s\to\infty\), we have \(x\ll(\log d/B_s)^2\) and \(K/r\ll x\).
Multiplying (7) by \(K/r\) gives \(W\ll\sqrt x\log d+x\mu\ll(\log d)^2\).
In both ranges \(d/(2\log d)\le s\ll d(\log d)^2\), so \(L_s\sim\log d\), \(K\ll sL_s^3\) and \(\gamma^{-1}\ll L_s^3\).
For every visible order, C992 v15 (5) gives \(\ell\ll K^2\ll s^2L_s^6=o(s^3)\) for \(\ell\ge2\), and order one is immediate.
There is no order condition on extra points of \(S\).

The arc law of v16 uses the same common embedding and independent uniform left endpoint.
The linear part bounds \(\mathbb E g_\lambda(X)\) in its notation by \(2st\), so \(F\) is finite.
Its first inequality in (4) has \(D=\mathcal D_s(S)/s\).
Multiplying through by \(s\) gives (11), and the ordered pairs in v17 (3) give \(\mathcal D_s(S)\ge0\).
These estimates all use the full set \(S\).

On \(O_\ell\subseteq\Omega_-\) the fixed real vector \(y\) has entries between zero and \(\rho_\ell/\gamma\le1\).
Every prime contributing a positive weight divides \((a)\), so the entire mass \(R_y=br_-/(W\gamma)>0\) lies on \(S\).
Since \(rb/(R_yL_s)\le2W\gamma/L_s\to0\), we obtain \(\mathcal D_s(S)+sB_s+sF=o(R_y L_s)\).

Choosing \(v_0\mid(a)\) ensures \(A\subseteq S\).
For every fixed embedding \(\sigma\), the same \(\tau\) sends \(v_0\) to \(\tau v_0\) and \(A\) to \(S_{\tau v_0}\cap\Omega_-\).
Primes outside \((a)\) have zero multiplier even when their sets extend outside \(S\).
Averaging with \(\theta_{\tau v_0}\) thus gives exactly \(\gamma Y_k(\sigma)\).
Cauchy–Schwarz bounds its squared modulus by \(\mathbb E_\tau\theta_{\tau v_0}^2\,\mathbb E_\tau|A_k(\sigma\circ\tau)|^2\le\mathbb E_{\sigma'}|A_k(\sigma')|^2\).
The second mean is uniform because composition is a bijection onto the embeddings in the Galois closure.
No independence of the prime weight and the moved points is required.

### The mixed sums and the arc test

C992 v17 (1) allows unrestricted orders in the first vector and requires orders at most \(s^3\) wherever the second vector is nonzero.
All three pairs in (14) are fixed over embeddings and satisfy the entry and order bounds on the same ambient set.
The cutoff has mass \(1/32\), height at most one and support in \([5/64,11/64]\), giving \(H_s=L_s/32+O(1)\) and \(k<s^{1/4}\).
The first diagonal sum is \(R_y\), the second is \(\sum y_\xi^2\le R_y\) and the third is \(\lvert A\rvert=r_-\le s\).
The common error is \(o(R_yL_s)\), giving all three bounds in (14), including the positive lower bound for \(\lvert\mathcal M\rvert\).

For a point at angle \(\alpha\), the left endpoint is \(\alpha-u\) with \(0\le u<t\) modulo one.
Thus integration against \(e(kx)\) contributes \(e(k\alpha)\overline{\psi_t(k)}\), where \(\psi_t(k)=e(kt/2)\sin(\pi kt)/(\pi k)\).
The constant mean vanishes for \(k\ge1\).
Conjugating \(Z_J\) supplies \(e(kx)\) and \(1/\overline{\psi_t(k)}\), leaving exactly \(t(g_k/k)X_k\overline{Y_k}\) after integration for that frequency.
The intervals have disjoint interiors and \(\int_{I_J}dt/t=\log 2\).
This gives (15) with \(dt/t^2\) and no factor from negative frequencies.

On each block \(1/8\le kt\le1/2\) implies \(t/|\psi_t(k)|\le\pi/2\).
There are \(J\) terms and \(\sum g_k/k\le1\) on the block.
Weighted Cauchy–Schwarz followed by (13) and the last bound in (14) gives \(|Z_J|^2\ll\gamma^{-2}s L_s\) pointwise.
Dividing by \((st)^2\) and using \(t\ge1/(8J)\) and \(J<s^{1/4}\) gives \(\eta_s\ll s^{-1/4}L_s^{7/2}\to0\).
For the square mean, orthogonality leaves \(t^2g_k^2|Y_k|^2/(k^2|\psi_t(k)|^2)\).
The integral \(\int_{I_J}dt/t^2=4J\) and \(Jg_k^2/k^2\le g_k/k\) reduce the block sum to the middle bound in (14), proving (17).

On \(|X-\lambda|\le\lambda\) the quadratic minimum in \(F\) includes equality.
With measure \(dt/t\) the second squared factor is \(\lambda|Z_J|^2/t^2=s|Z_J|^2/t\).
Disjointness and (17) therefore bound this contribution to (15) by \(O(\sqrt{sF R_yL_s})\).
On the complementary event the linear minimum gives at most \(\eta_s sF\).
Both are \(o(R_yL_s)\), contradicting (14).
All sums in the test are finite for each \(s\), and the argument excludes every failing subsequence for fixed \(c_0>0\).

### The integral and the limits of the result

Fourier inversion yields \(E_j=\sum_\xi w_\xi\xi^j\), so summing the periodic series gives precisely the displayed fraction.
Each nonzero weight gives a distinct simple pole, and the logarithmic singularities are integrable.
In the rectangular comparison the Hankel matrix has the form \(V_m\operatorname{diag}(c_\xi)V_m^{\mathsf T}\) at a fixed embedding with \(c_\xi=\sigma(w_\xi/a)\) and the embedded \(V_m\).
The conjugated second frame gives \(\det(V_m^*V_m)\prod_\xi|c_\xi|\) in absolute value.
The triangular multiplication matrix has length \(2m-1\), so \(m=2s\) gives \(4s-1\) with no further factor of two.

For integral \(w_\xi\), only \(v\mid(a)\) can give a negative order after division.
At every such prime a unit \(P(\xi)\) forces \(u_\xi^t\) into \(p^h\mathcal O_{L,v}\subseteq a\mathcal O_{L,v}\), and the coefficient congruences give \(w_\xi\in a\mathcal O_{L,v}\).
Injectivity leaves at most \(r_0\) exceptions at this prime, each of order at least \(-u_v\) after division.
Summing with \(\log\mathrm N v/D_L\) gives \(\sum_{\xi\in S}n_L(w_\xi/a)\ge-r_0b\) even when the exceptions vary with \(v\).
Thus (1) absorbs the loss in (18), and \(s/(4s-1)\to1/4\) gives (2) with an absolute lower constant on a sufficiently late tail.

For \(T>1\) the permissible change from \(E\) to \(E+a\) shifts every weight by \(a/T\), of negative order above every prime divisor of \(T\) since \(p\nmid T\).
Hence integral coefficients alone do not ensure integral weights.
For general weights the support comparison and the first inequality of (18) survive with the entire norm sum.
The proof leaves open the same lower bound for \(H_E\) in that case, the estimate \(r_0 b/s=o(\log\log s)\) and a uniform \(s\log s\) determinant bound for arbitrary torsion sets.

### Evidence and scope

The selected decisions for C992 v10, v14–v17, C933 v35 and v233, C904 v302 and C230 v1 cover the uses below.
For each of the first eight inputs the mathematical body before the assessment history, ending with one newline, matches the SHA-256 recorded in its selected finding.
In particular R2922 covers v17 at `9DFA666F0B95F8F1C9F6BC90619B5EC901F9B2347764325A88E5C5E7202EC297` and leaves the trace application to be checked here.
R515 records self-review for C230, whose normalized determinant argument I checked directly.
I used the existing findings for the indicated earlier results and checked their applicability without repeating their complete dependency chains.

The local source evidence suffices for the stated uses.
Den09 supplies the total logarithmic measure, BGH21 the integer ideal exponent and absolute norm, Smy08 the polynomial discriminant and JT26 the monic resultant convention.
Mil22 supplies the finite splitting field statements and the inspected first proof of cyclotomic irreducibility over the rationals.
I used the recorded editions and inspection scopes without reopening the primary works or independently reviewing their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0992_v18.md#origin) | I checked the earlier loss and the distinction between the two available scales. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v18.md#statement) | I checked the strict records, all choices of data and supersets, and the hypotheses and conclusions of (1) and (2). |
| [Finding](#finding) | [Primes and visible roots](../../claims/Yin_C_G0992_v18.md#places) | I checked local units, Galois closure, equivariance and both support bounds in (3). |
| [Finding](#finding) | [Visible proportions](../../claims/Yin_C_G0992_v18.md#density) | I checked (4), the occupation inputs, the order of limits in (5) and the bound for varying collections. |
| [Finding](#finding) | [Rational precision](../../claims/Yin_C_G0992_v18.md#precision) | I checked both inversions, rational divisibility in (6) and the normalized determinant estimate (7). |
| [Finding](#finding) | [Median orders](../../claims/Yin_C_G0992_v18.md#median) | I checked both inclusive halves, the inequalities in (8) and the large precision case. |
| [Finding](#finding) | [Range under failure](../../claims/Yin_C_G0992_v18.md#range) | I checked (9)–(11), growth of the parameters, the order bound and the discrepancy normalization. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G0992_v18.md#weights) | I checked the fixed vector, its total mass, the selected prime and the uniform bound in (12)–(13). |
| [Finding](#finding) | [Mixed sums](../../claims/Yin_C_G0992_v18.md#mixed) | I checked all three vector pairs, the error on the full support and the lower bound in (14). |
| [Finding](#finding) | [Arc tests](../../claims/Yin_C_G0992_v18.md#arcs) | I checked the phases, integration measure, dyadic endpoints and the two norms in (15)–(17). |
| [Finding](#finding) | [Discrepancy](../../claims/Yin_C_G0992_v18.md#comparison) | I checked the two ranges of the minimum, their combined contradiction and uniformity. |
| [Finding](#finding) | [Circle integral](../../claims/Yin_C_G0992_v18.md#integral) | I checked the compression length, the finite loss prime by prime and the constant in (2). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0992_v18.md#limits) | I checked the perturbation by the modulus and the remaining limitations for general weights and sets. |
| [Finding](#finding) | [C992 v17 mixed estimate](../../claims/Yin_C_G0992_v17.md#statement) | I matched both order ranges, real bounded entries, the full determinant error and uniformity in the field. |
| [Finding](#finding) | [C992 v17 cutoff](../../claims/Yin_C_G0992_v17.md#cutoff) | I checked support, supremum, decay, mass and the harmonic normalization. |
| [Finding](#finding) | [C992 v17 ordered pairs](../../claims/Yin_C_G0992_v17.md#orders) | I checked positivity, the squared determinant convention and the treatment of large orders on the first side. |
| [Finding](#finding) | [C992 v17 scope](../../claims/Yin_C_G0992_v17.md#scope) | I checked which comparisons with the actual weights remained necessary. |
| [Finding](#finding) | [C992 v16 rectangular bound](../../claims/Yin_C_G0992_v16.md#statement) | I checked applicability of (1) to every permitted superset with an absolute constant. |
| [Finding](#finding) | [C992 v16 arc law](../../claims/Yin_C_G0992_v16.md#arcs) | I matched the joint distribution, the minimum and the factor of the support size in (3)–(4). |
| [Finding](#finding) | [C992 v16 discrepancy estimate](../../claims/Yin_C_G0992_v16.md#reversal) | I checked the direction of the first estimate in (4) and its passage to the embedding mean. |
| [Finding](#finding) | [C992 v16 trace application](../../claims/Yin_C_G0992_v16.md#lifts) | I checked the earlier finite loss and the remaining comparison with the double logarithm. |
| [Finding](#finding) | [C992 v15 totient estimate](../../claims/Yin_C_G0992_v15.md#angles) | I checked how (5) bounds each visible order using its totient. |
| [Finding](#finding) | [C992 v14 trace convention](../../claims/Yin_C_G0992_v14.md#statement) | I checked the period criterion, the signs of the transform, the lift and the normalization of (9)–(10). |
| [Finding](#finding) | [C992 v14 local exponents](../../claims/Yin_C_G0992_v14.md#places) | I checked the contraction, extension invariance and the prime averages in (11). |
| [Finding](#finding) | [C992 v14 trace recurrence](../../claims/Yin_C_G0992_v14.md#precision) | I checked (12) at every prime over the rational prime and the discriminant divisibility in (3). |
| [Finding](#finding) | [C992 v14 large moduli](../../claims/Yin_C_G0992_v14.md#growth) | I checked the earlier comparison and its restriction to selected complete orders in (7). |
| [Finding](#finding) | [C992 v14 compression](../../claims/Yin_C_G0992_v14.md#rectangle) | I checked both frames, the Gram determinant and the finite loss in (9)–(10). |
| [Finding](#finding) | [C992 v10 occupation argument](../../claims/Yin_C_G0992_v10.md#loss) | I checked the deficit comparison and the sum over orders before Cauchy–Schwarz. |
| [Finding](#finding) | [C992 v10 norm formula](../../claims/Yin_C_G0992_v10.md#norm) | I checked (15) for fractional ideals and its normalization by the degree of the field. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum over integer polynomials, reciprocity on the tail and degree preservation for every positive power. |
| [Finding](#finding) | [C933 v233 discriminant deficit](../../claims/Yin_C_G0933_v233.md#statement) | I checked that (1) gives divergence for the irreducible units of positive shrinking measure. |
| [Finding](#finding) | [C904 v302 occupation](../../claims/Yin_C_G0904_v302.md#statement) | I checked the single prime selection at multiplicity and precision one and the absolute constant for all positive integers in (1). |
| [Finding](#finding) | [C230 v1 normalized derivatives](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the general identity (2) for two disjoint node sets with the prescribed multiplicities. |
| [Finding](#finding) | [Den09, arXiv v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability length, multiplicities and the leading coefficient. |
| [Finding](#finding) | [Mil22, Kea Books, Chapters 2–3, pp. 31, 37, 42–46](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded statements for the Galois closure and the conjugate orbits. |
| [Finding](#finding) | [Mil22, Kea Books, Theorem 5.10, pp. 83–84](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded irreducibility argument for transitivity at each primitive order. |
| [Finding](#finding) | [BGH21, arXiv v5, §2, p. 4](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation, the ramification factor and the absolute ideal norm. |
| [Finding](#finding) | [Smy08, arXiv v2, §9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the signed polynomial discriminant before taking the absolute value. |
| [Finding](#finding) | [JT26, arXiv v1, §2, pp. 5–10](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product formula with the monic cyclotomic product in the first position. |
| [Finding](#finding) | [R2922](Yin_R_G2922_v1.md#finding) | I verified the adopted independent coverage of v17 for the cutoff, ordered pairs and asymmetric order hypothesis. |
| [Finding](#finding) | [R2912](Yin_R_G2912_v1.md#finding) | I verified prior coverage of the v16 rectangular lower bound and both normalizations in the arc comparison. |
| [Finding](#finding) | [R2909](Yin_R_G2909_v1.md#finding) | I checked prior coverage of the elementary totient estimate in v15. |
| [Finding](#finding) | [R2906](Yin_R_G2906_v1.md#finding) | I checked prior coverage of the local precision, modulus ranges and rectangular compression in v14. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked prior coverage of the norm convention and occupation argument in v10. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of strict records and the degree descent for powers. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked prior coverage of the uniform discriminant deficit in C933 v233 (1). |
| [Finding](#finding) | [R2790](Yin_R_G2790_v1.md#finding) | I checked prior coverage of the occupation inequality and its quantifiers in C904 v302 (1). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | I checked the scope of the self-review for the general normalized determinant formula. |
