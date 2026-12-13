---
author: Yin
---

# Independent whole-proof review of the real and integral correction tests in G0917 v182

## Finding

**I recommend acceptance of (1)–(6) and the period conclusions with the nontorsion restriction of [v167 (3)](../../claims/Yin_C_G0917_v167.md#criterion) explicit in the divergence statement.**
I found no missing mathematical step at that scope.
I reject a reading of line 142 that includes torsion units.
The counterexample below also explains why the upper bound on the measure alone cannot specify the class.
This finding makes no adoption or Task decision.

I reached this finding at 2026-12-13T13:52 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion, defense or a prior verdict on it.
I checked all 148 lines of the [working candidate](../../claims/Yin_C_G0917_v182.md#statement), 8,689 bytes, SHA-256 `895ACEB0C445296C8F500603ECD0E7933671AA2D0FA6D29E5CEEE34AE4C7CBB1`.
The digest identifies this input separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the proof and mathematical inputs before consulting the earlier project review files.
The v179 assessment and its attribution note were visible with the end of that proof.
The strategy credit in lines 7–9 supplies no mathematical premise.

### Domain and duality (lines 14–40)

I used the monic squarefree integral \(P\) of degree \(d\ge2\) and constant term \(\pm1\), \(j=p^b\) for a prime \(p\) and \(b\ge1\), \(a=j/p\), distinct \(j\)-th powers, and \(j\mu\le B\) with \(B\ge1\).
Here \(\mu\) is total logarithmic measure.
A collision at \(a\) would persist at \(j\).
The full \(F_l\) for \(l=a,j\) are integral by symmetry, have degree \(d\), and have measure \(l\mu\) by the root formula.
Neither vanishes on an allowed grid since a zero implies \(\beta^{jn}=1\).
The map \(\sigma\) preserves circle probability and permutes \(\Omega_n\) by \((p,n)=1\).
Thus the inverse series \(j^{-1}\sum_{i\ge0}p^{-i}\sigma^i\) has norm at most \(1/(j-a)\) on the spaces used.
The grid inverse acts on actual samples of the input logarithm.

Write \(L_m=\log|\Phi_m|\).
At a point of order \(t\mid n\), the coefficient of \(\log(1-r)\) as \(r\uparrow1\) in the radial expansion of [v176](../../claims/Yin_C_G0917_v176.md#large) is
\(\sum_{h\mid m,\ t\mid h}\mu_{\rm M}(m/h)=\mathbf1_{t=m}=0\) for \(m\nmid n\).
The corresponding finite terms use \(\log h\) when \(t\mid h\) and chords between \(4/n\) and \(2\) otherwise.
The latter case is empty for \(n=1\).
Hence \(\|L_m\|_{\infty,n}\le\tau(m)\log(2mn)\) without a cost restriction or lower threshold on \(n\).
For \(m>n^4\), \(m/\varphi(m)\le\tau(m)\), \(2n\le m\) and \(\log m\le4m^{1/4}/\exp(1)\).
One effective choice in \(\tau(m)\le A_8 m^{1/8}\) is \(A_8=\prod_{q<256,\ q\ {\rm prime}}(1-q^{-1/8})^{-2}\), by the geometric derivative sum at each small prime and \(v+1\le 2^v\) at all others.
Thus \(\|L_m\|_{\infty,n}/\varphi(m)\le K_0/\sqrt m\) with \(K_0=8A_8^2/\exp(1)\).
Taking \(C=\max(1,K_0^2/16)\) gives at most \(1/n\) beyond \(C(2n)^4\).
The increase in residual norm on deletion is therefore at most the deleted cost divided by \(n\).

The remaining objective dominates \(\sum_m |u_m|/n\), so continuity gives a minimizer even with linearly dependent columns.
As a function of the input its minimum is homogeneous in absolute value and vanishes only at zero.
Its unit ball is the stated compact convex hull by allocating weight \(\|f-V_u\|_{1,n}\) to the normalized residual and \(\varphi(m)|u_m|/n\) to each signed column, putting any slack at zero.
Conversely collecting signed weights cannot increase their total absolute cost.
For \(f\ne0\) the normalized input is on the boundary and any supporting nonzero normal has strictly positive supporting value because zero is interior.
Upon normalization in the probability pairing, testing the grid ball at the signed coordinate vectors of size \(n\) gives \(\|\psi\|_\infty\le1\).
Testing the signed columns gives exactly \(|\langle\psi,L_m\rangle_n|\le\varphi(m)/n\).
Every such functional is bounded by one on the hull and the supporting functional attains equality there at the normalized input.
The zero input admits both zero optimizers.
This proves (1).
If the maximum is at most \(H\), a minimizing list gives residual at most \(H\) and cost at most \(nH\) simultaneously.
The converse follows by adding the two bounds in the objective.
The list may depend on the prescribed grid.

### Reflected coefficients and integer coordinates (lines 45–90)

Successive removal of \(1-z^m\) to the power given by the negative residual coefficient preserves integral series of constant one.
Logarithmic differentiation of \(F_1\) thus gives \(t_m=\sum_{i\mid m}i b_i\) for integers \(b_i\), and inversion gives \(b_m=g_m+u_m^*\) even for reducible \(P\).
The period-one function \(\rho\) takes every half-integer to \(-1/2\), so (2) holds with the stated tie convention.
The exponent of \(1-z^k\) in the quotient of v114 is \(-r_k\), giving \(+r_k\) in the \(B/A\) convention of v167.

Reflection replaces an exterior \(\beta\) by \(1/\bar\beta\) and adds \(\log|\beta|\) to the boundary logarithm.
It commutes with powering, and conjugation symmetry makes the reflected sums real.
For a reflected base \(w\) the radial series with coefficients \(w^k/k\) converges in the quadratic norm, including \(|w|=1\), and identifies the negative log modulus by its real part away from the zero.
Thus \(h\) has constant \(\mu\) and cosine coefficients \(-x_k\) as in v179, also when the two powers share factors.
From \(s_m/m=(Jg)_m\) the \(s_{ak}/(jk)\) terms have divisor indices \(p l\) for \(l\mid ak\).
They remove exactly the \(p\)-divisible indices in \(s_{jk}/(jk)\).
Every remaining index divides \(k\) since \(j\) is a power of \(p\).
Writing each divisor of \(k\) uniquely as \(p^i l\) with \(p\nmid l\) in the inverse series gives
\[
 x_k=\sum_{p^i\mid k}p^{-i}
       \sum_{\substack{l\mid k/p^i\\p\nmid l}}\frac{e_{k/(p^i l)}}l
     =(Je)_k .
\]
Each \(f_k\) has mean zero and cosine coefficient \(-1/l\) at \(kl\).
The squared norm of each cosine is \(1/2\), proving (3) with the factor \(\sqrt2\).
The divisor bounds at exponents \(1/4\) and \(1/8\) give
\((J|e|)_m\ll_{d,j}m^{-3/4}\sum_{l\mid m}l^{-1/4}\ll_{d,j}m^{-5/8}\).
Its square is summable.
No uniform tail rate in the input is needed.

For finite binomial coefficients put \(w_m=\sum_{m\mid k}c_k\).
The inverse \(c_k=\sum_{l\ge1}\mu_{\rm M}(l)w_{kl}\) preserves finiteness and integrality.
The normalization \(1-z\) at order one leaves log moduli unchanged.
For \(m\mid n\),
\[
 w_m=\sum_{m\mid g\mid n}\ \sum_{\gcd(k,n)=g} c_k .
\]
Inversion on the divisor set gives exactly (4), including \(g=1,n\).
Grid values here are those of the collected cyclotomic expression, since individual binomials can vanish there.

### Repair and quantitative bounds (lines 95–121)

The coordinate \(g\mid n\) belongs to its own gcd class, so subtracting \(s_g'\) there makes that class sum zero and changes no other.
Write \(L_J=(\sum_{l\ge1}l^{-2})^{1/2}\) and \(L_K=(\sum_{l\ge1}l^{-6/5})^{5/6}\).
Each \(J\)-column has norm \(L_J\), giving
\[
 Q_n\le\|J(e-c^*)\|_2\le\|J\theta\|_2+L_J S_n .
\]
For \(v=e-c\) we have \(v_k-\theta_k=r_k-c_k\), which vanishes for \(|v_k|<1/2\) and otherwise has modulus at most \(2|v_k|\le8|v_k|^3\).
Every row and column of \(K\) has \(\ell^{6/5}\) norm at most \(L_K\).
The general matrix argument of v48 uses Hölder exponents \(3,2,6\) here.
For a prefix and input \(z\), cubing and summing gives a bound \(L_K^{9/5+6/5}\|z\|_2^3\) for the cubed output norm.
The row bound gives the first exponent and the column bound gives the second.
The triangular identity \(KJv=v\) on each prefix follows from the divisor sum of \(\mu_{\rm M}\).
Passing to increasing prefixes yields \(\|r-c\|_1\le8L_K^3\|Jv\|_2^3\) with counting measure.
By (4), \(S_n\le\|r-c\|_1\), and \(\|J\theta\|_2\le\|Jv\|_2+L_J\|r-c\|_1\).
Consequently
\[
 A_n\le Q_n+8(1+L_J)L_K^3 Q_n^3 .
\]
Continuity and monotonicity justify taking the infimum, including \(Q_n=0\).
This proves (5) without a bounded \(\ell^2\)-operator assumption on \(J\) or an optimizer for \(Q_n\).

Since \(\sum_{m\mid k}\varphi(m)=k\), for the list of \(c^*\) we have
\[
 D(w)\le\sum_k k|c^*_k|
 \le\sum_k k|r_k|+\sum_{g\mid n}g|s_g'|
 \le 2\sum_k k|r_k|.
\]
The last step uses \(\gcd(k,n)\le k\), independently of the size or factorization of \(n\).
The bounds \(|s_m|\le d\) and \(\tau(m)\le2\sqrt m\) give \(|e_k|\le2d/\sqrt{jk}\).
A nonzero \(r_k\) requires \(|e_k|\ge1/2\) and satisfies \(|r_k|\le2|e_k|\le4|e_k|^2\).
Thus \(k\le16d^2/j\) on its support, so \(T=16d^2\) suffices.
Applying Cauchy–Schwarz to \(e=Kx\) and writing \(k=lm\) gives
\[
 \sum_{k\le T} k|e_k|^2
 \le \max_{k\le T}\tau(k)\sum_{m\le T}m|x_m|^2\sum_{l\le T/m}1/l .
\]

I checked the weighted estimate in v179 (4) separately for both powered lists.
For \(l=j,a\) their monic polynomials have nonzero integer discriminants, even if the two lists intersect.
In [G0926 v18 (4)](../../claims/Yin_C_G0926_v18.md#distances), damping by \(t=1/\max(d,T)\) costs at most \(td(d-1)/2\) on the off-diagonal pairs.
The reflected distance bound subtracts the logarithm of the absolute discriminant and adds \(2(d-1)l\mu\).
Each diagonal contributes at most \(\log(2/t)\).
Since \(\exp(-tk)\ge\exp(-1)\) through \(T\), this bounds \(\sum_{k\le T}|s_{lk}|^2/k\) by \(\exp(1)d H_T\), where \(H_T=\log(2\max(d,T))+2B+1/2\).
The difference divided by \(j\) in the weighted norm costs a factor \(2/j\), and insertion at multiples of \(p^i\) with weight \(p^{-i}\) costs at most \(p^{-i/2}\).
Thus
\[
 \sum_{k\le T} k|x_k|^2
 \le \frac{4\exp(1)}{(1-2^{-1/2})^2}\frac{dH_T}{j^2}
 \le 128\,\frac{dH_T}{j^2}.
\]
It follows that \(2\sum k|r_k|\le1024\max_{k\le T}\tau(k)(1+\log T)d H_T/j^2\).
The divisor exponent \(\epsilon/4\) costs \(O_\epsilon(d^{\epsilon/2})\) and the two logarithmic factors fit in \(O_{B,\epsilon}(d^{\epsilon/2})\).
This proves (6).
At \(n\asymp d/j\) the resulting bound for \(D(w)/n\) is \(O_{B,\epsilon}(d^\epsilon/j)\), which gives no uniform constant for arbitrary \(j\) in this range.

### Sampling and real approximation (lines 126–140)

For a polynomial \(W\) used individually in the transfer, write the boundary log modulus as its mean plus the sum of reflected kernels with bases \(w\).
The nonzero integer grid product gives \(\sum_w\log^-|1-w^n|\le\deg(W)\log2+nm(W)\).
In G0147 v52 (1) one may take \(40(1+\log^-|1-w^n|)/n\) for each of the centered and affine errors.
Indeed with \(s=1-|w|\), \(h_0=1/n\) and angular distance \(\delta\) in turns, the modulus lies between \((s+\delta)/2\) and \(s+2\pi\delta\).
On at most four cells meeting \(\delta\le h_0\), subtract \(\log(s+h_0)\).
The shifted absolute integral per cell is at most \(6h_0\) by integrating \(\log^+(h_0/\delta)\), and a shifted sample costs at most \(3+\log^-|1-w^n|\) by the geometric sum.
On the other cells the second derivative is bounded by \(\pi^2/(4\delta^2)\).
The Taylor error is at most \(h_0^2/8\) times the supremum of this bound for either rule.
Summing at most four cells in each distance layer of width \(h_0\) costs less than \(3h_0\) after weighting.
This includes \(n=1\), and a zero base contributes zero.

Put \(E=\|h-\mu-V_u\|_2\) and \(Z=Y-(jI-a\sigma)V_u\) in the notation of v179.
Then \(\|Z\|_1\le(j+a)E+(j-a)\mu\).
The centered cells bound the grid mean of \(|Z|\) from above by this integral plus the individual errors.
Both \(\Phi_m\) and \(\Phi_m(z^p)\) are nonzero on the grid for an occupied order.
Their degrees are \(\varphi(m),p\varphi(m)\), and both have measure zero.
The absolute weights therefore cost \((j+ap)D(u)=2jD(u)\) in degree, with no resultant taken at real exponents.
The two inputs contribute degree \(2d\) and measure sum \((j+a)\mu\).
Dividing by \(j-a\) gives the absolute bound
\[
 \|h_{j,n}-V_u\|_{1,n}
 \le 3E+121\mu+160(1+\log2)\left(\frac d{jn}+\frac{D(u)}n\right).
\]
For \(c^*\), (3) and (5) bound \(E\) by \(L_J A_n/\sqrt2\).
Thus the two bounds in line 131 suffice at the same admissible period.

For the free real infimum, the \(J\)-image of the discarded tail converges coordinatewise to zero and is dominated by \(J|e|\) in \(\ell^2\).
Fix the input and take the truncation before choosing the average.
If its coefficient sum is \(S\), each \(f_v\) has order-one coefficient one, so subtracting \(S M^{-1}\sum_{v\le M} f_v\) cancels that order.
Matching the frequencies \(lvw/\gcd(v,w)\) gives the inner product \((\pi^2/12)\gcd(v,w)^2/(vw)\).
The sum of these ratios without the constant is at most \(\sum_{g\le M}(1+\log(M/g))^2\le5M\) by grouping and integration.
The norm cost is at most \(|S|\pi\sqrt{5/(12M)}\), arbitrarily small at this stage.
The resulting real cyclotomic list has finite cost.
With no torsion roots, a prime \(n\ne p\) above the support excludes no remaining order and can be taken so large that \((d/j+D(u))/n\le\delta\).
Taking both norm errors below \(\delta\) and letting \(\delta\) decrease gives the asserted infimum, even with upper bound \(121\mu\).
The period can depend on the input, truncation and accuracy.
If \(\beta^j=1\) for even one root there is no admissible period, so merely having some nontorsion root would not suffice.

### The integral obstruction and the remaining hypothesis (lines 142–148)

I read “the sequences of unit minima” with the nontorsion condition of line 132 and the two cited statements.
Specifically these are minimal polynomials of nontorsion algebraic units, with \(\mu>0\), \(j=p^b\to\infty\) and \((j+a)\mu\le M_0\) for one fixed \(M_0<(\log2)/8\).
The divergence arguments themselves need no distinctness of the powered roots.
**The restriction to nontorsion units is essential.**
For \(P=\Phi_3\) and \(j=2^b\), both powers permute the two primitive roots, so \(F_j=F_a\), \(\mu=0\) and \(h=h_{j,n}=0\) on their respective domains.
Arbitrarily large primes \(n>3\) are allowed and the empty correction gives free integral infimum zero.
Also \(Je=0\) implies \(e=\theta=0\).
These inputs meet the displayed upper bound and the stated distinctness condition, refuting both divergences if line 142 is detached from its nontorsion context.

For the specified nontorsion class, an integral list splits into constant-one products \(B'/A'\) of cost \(D(u)\) by separating the signs.
Conversely canceling a common factor in an admissible pair preserves the error and weakly lowers the cost.
Thus the free integral quantity is exactly the infimum in v167 (3), including \(d/(jn)\).
For
\[
 X=A'(z)^j B'(z^p)^a F_j,\qquad
 Y'=B'(z)^j A'(z^p)^a F_a
\]
the degrees before cancellation are \(d+jD\) with \(D=\deg A'+\deg B'\).
The measures are \(j\mu,a\mu\), so the difference is nonzero.
The grid function \(\log|X/Y'|\) is \((jI-a\sigma)(h_{j,n}-\log|B'/A'|)\).
The affine half of the preceding sampling calculation bounds its circle first moment by the grid first moment plus
\(40((j+a)\mu+2(1+\log2)(d+jD)/n)\).
Using \(|X-Y'|\le2\max(|X|,|Y'|)\) and the identity for the maximum of two real logarithms gives v167 (2).
A bounded free integral infimum on a subsequence would therefore give bounded \(m(X-Y')/j\) by choosing periods and pairs of total cost at most the infimum plus one.

For the second assertion take \(B'/A'=\prod_k(1-z^k)^{r_k}\), allowing order one and every degree as in v111 (3).
No grid admissibility is required here.
On the circle,
\[
 j^{-1}\log|X/Y'|=(I-\sigma/p)\left(h-\sum_k r_k f_k\right).
\]
Its first moment is at most \((1-1/p)\mu+(1+1/p)\|J\theta\|_2/\sqrt2\) by (3).
The same maximum bound gives
\[
 \frac{m(X-Y')}{j}
 \le\frac{\log2}{j}+\mu+\frac{1+1/p}{2\sqrt2}\|J\theta\|_2 .
\]
Hence v111 (3) forces \(\|J\theta\|_2\to\infty\) even before repair.
This use of the linked substitutions requires neither a circle lower bound inferred from grid samples nor an inverse to the difference inequality.

I checked the difference branch of v111 at both prime regimes.
In its notation take \(\mathcal L=\{p\}\) and normalization \(b'=j\) when \(p\to\infty\).
For a fixed prime take \(\mathcal L=\varnothing\), \(b'=j/p\to\infty\) and the two cyclotomic products \(A'(z)^p B'(z^p),B'(z)^p A'(z^p)\) raised to \(b'\).
Substitution preserves cyclotomic products by the orders of the preimages.
Dividing by the fixed \(p\) recovers the required normalization.
Every failing subsequence admits one of these two further subsequences.

In v111 (7) the integer list \(q\), denoted by \(a\) there, satisfies \(-[z^m]\log(X/Y')/b'=(K_{\mathcal L}Jq)_m\).
Thus the actual Euler list of \(X/Y'\) is \(b'K_{\mathcal L}q\).
The index calculation above applied to the integral traces gives the harmonic restriction, with \(pI-D_p\) absorbed into the integer list for fixed \(p\), where \(D_p\) inserts at multiples of \(p\).
The exterior weights are \(\pm1/b'\), the unweighted depth is \((j+a)\mu\), and every negative occurrence powers to a positive one.
Positive signed depth leaves an interior pole in the generating function of the exterior coefficients multiplied by their indices.
The reflected Fourier coefficients are bounded at each input, so \(q\) cannot be finitely supported.
At its \(T\)-th occupied index \(N\) the actual Euler support through \(N\) has size at most \(2T\).
Under bounded normalized difference, v24 (1) and v26 (2)–(3) give a common variation bound through \(2N\) eventually for each fixed \(T\), since the extra cost is \(O_{M_0}((1+2T)^2/b')\).
For growing \(p>2\) the omitted columns through \(2N\) come only from \(i<N\) and cost \(O(\sum_{i<N}|q_i|/p)\) by summing the squares at multiples of \(p\).
For fixed \(p\) this error is zero.
Deleting earlier columns costs \(O(\sum_{i<N}|q_i|)\).
In v95 (4) the residual vanishes below \(N\), so the constant-one multiplier leaves coefficient \(q_N\) at \(N\), bounded by a constant times one plus the earlier mass.
Induction bounds that mass at each fixed rank, making the omitted cost tend to zero.
Thus v110 (2) applies with one common bound, singleton prime budget \(p\le b'\) eventually and \(H=2N\).
Its trimmed endpoint includes \(N\) for \(\log b'\ge2A\) in that estimate.
Taking \(T\) larger than its uniform mass bound before increasing \(b'\) gives the contradiction.
This check uses the single-measure estimate and no separate weighted-prefix conclusion.

The sufficient hypothesis in [v167](../../claims/Yin_C_G0917_v167.md#criterion) asks for a subsequence of **every** shrinking family of reciprocal nontorsion unit minima preserving degree under every positive power.
On that subsequence the same growing odd primes \(j=p\), with \(d/p\ge1\) and the fixed strict budget above, must give admissible integral corrections with both \(D=O(n)\) and grid error \(O(1)\) at the dyadic \(d/p\le n<2d/p\).
Then \(d/(pn)\le1\), contradicting the divergence.
The reduction in G0911 v1 takes a positive-measure unit factor below \(\log2\), descends by relative norms at degree drops and uses Smyth's bound for reciprocity at sufficiently small measure.
The norm divides the total logarithmic measure by the positive embedding multiplicity and strictly lowers the degree, so positivity and convergence to zero survive.
This explains the quantifiers without presuming existence of a shrinking family.
The real optimum, the degree estimate alone and the sufficient circle test supply no such simultaneous choices.
In particular (5) gives no necessity for bounded grid first moments.
Neither alternative of the unrestricted problem is established here.

### Source completeness and prior coverage

I found adequate identification and support for the invoked results at these scopes.
I inspected the retained Boyd and Vandenberghe seventh printing, §2.5.2, printed pp. 50–51, for a nonzero supporting normal at a boundary point of a nonempty finite-dimensional convex set.
I checked Lalín and Sinha, Theorem 21, printed p. 270, for the two binomials and verified the normalization by matching harmonics.
The issue with their mixed cyclotomic formula does not enter.
I used the source units below for the total measure convention, centered Jensen formula including boundary zeros, primitive factors and the nonreciprocal bound.
I did not re-audit entire external proofs.

After the direct mathematical checks I compared [R1774](Yin_R_G1774_v1.md#finding), [R1789](Yin_R_G1789_v1.md#finding), [R1763](Yin_R_G1763_v1.md#finding) and [R1693](Yin_R_G1693_v1.md#finding).
With LF and one final newline before assessment history, the v176 and v167 proof digests match R1774 and R1763.
Omitting only the LS11 attribution at v179 line 208 in memory reproduces the input of R1789.
The current v111 proof through line 283 matches the digest checked in R1763, including the earlier-mass qualification to R1693 at line 53.
For the underlying estimates I used the independent coverage of [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding) and [R1692](Yin_R_G1692_v1.md#finding) at the scopes applied above.
The v24 and v26 proof digests match the first two findings and v110 matches the selected proof inspected in R1693.
I checked the present v95 coefficient argument directly, and the v110 clarification about separate measures is outside this use.
I found no circular reliance.
This is a mathematical review of v182 with dependency checks at the uses specified below, without a new full audit of every antecedent, proof-assistant verification or Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v182 statement](../../claims/Yin_C_G0917_v182.md#statement) | Entire fixed candidate at the scope above, including both infima, (1)–(6), the period conclusions and the restriction at line 142. Lines 14–40 include the complete proof of duality, cutoff and attainment. |
| [Finding](#finding) | [G0917 v182 coefficients](../../claims/Yin_C_G0917_v182.md#rounding) | Lines 45–90, full definitions, signs, ties, (2)–(4), summability, both coordinate systems and the circle infimum in (5) subject to (4) with no degree bound. |
| [Finding](#finding) | [G0917 v182 repair](../../claims/Yin_C_G0917_v182.md#degree) | Lines 95–121, construction, both bounds of (5), prefix limit, (6), all constants and loss at natural lengths. |
| [Finding](#finding) | [G0917 v182 periods](../../claims/Yin_C_G0917_v182.md#scope) | Lines 126–148, arbitrary admissible transfer, sufficient integral test, free real approximation, both divergences for nontorsion unit minima, counterexample to an unrestricted reading and open error hypothesis. |
| [Finding](#finding) | [G0917 v179 hypotheses](../../claims/Yin_C_G0917_v179.md#statement) | Full input, distinct powers, budget, forbidden orders, norms, inverse and degree convention. |
| [Finding](#finding) | [G0917 v179 Fourier estimates](../../claims/Yin_C_G0917_v179.md#frequencies) | Reflection, mean and (3)–(4) for all prefixes, both separate discriminants and uniform dilation loss. |
| [Finding](#finding) | [G0917 v179 averaging and sampling](../../claims/Yin_C_G0917_v179.md#order-one) | Average in (7) for arbitrary finite sum and length, centered-cell argument with the actual error for any admissible list. |
| [Finding](#finding) | [G0917 v176 large orders](../../claims/Yin_C_G0917_v176.md#large) | Radial cancellation and single-factor tail for all positive periods without any aggregate budget. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U001.md#bv04-u001) | Seventh printing, §2.5.2, pp. 50–51, supporting hyperplane for the real hull. |
| [Finding](#finding) | [G0917 v32 operators](../../claims/Yin_C_G0917_v32.md#statement) | Full divisor transforms, counting norms and inversion on prefixes only. |
| [Finding](#finding) | [G0917 v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | (3) at indices \(jk\), full prime support, half-integers and reciprocal orientation. |
| [Finding](#finding) | [G0917 v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and logarithmic coefficients for every constant-one integral series. |
| [Finding](#finding) | [G0147 v7 divisor bound](../../claims/Yin_C_G0147_v7.md#sampling) | Effective estimate for arbitrary positive exponent, including \(1/4,1/8,\epsilon/4\). |
| [Finding](#finding) | [G0147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Inversion over multiples, integral lists, cosine coefficients and linear extension to finite real sums. |
| [Finding](#finding) | [G0917 v48 matrix estimate](../../claims/Yin_C_G0917_v48.md#operator) | General row and column Hölder argument at output exponent three, independent of the dyadic matrix. |
| [Finding](#finding) | [G0926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected damped quadratic sum and all diagonal terms. |
| [Finding](#finding) | [G0926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Upper estimate (4) at each separable integral powered list, without the lower estimate. |
| [Finding](#finding) | [G0917 v152 powers](../../claims/Yin_C_G0917_v152.md#transfer) | Full multiplicities, integrality, degrees, means and absence of grid zeros. |
| [Finding](#finding) | [G0917 v175 real costs](../../claims/Yin_C_G0917_v175.md#statement) | Finite real list and totient-weighted cost convention only. |
| [Finding](#finding) | [G0917 v46 matching](../../claims/Yin_C_G0917_v46.md#signs) | Integer harmonics in (5) with both denominators one. |
| [Finding](#finding) | [LS11](../literature/LS11/Yin_U001.md#definitions) | Theorem 21, printed p. 270, identification of the binomial inner product on probability arclength. |
| [Finding](#finding) | [G0147 v52 cells](../../claims/Yin_C_G0147_v52.md#interpolation) | Both errors in (1) on one complete grid for each nonsingular sampled base. |
| [Finding](#finding) | [G0147 v52 comparison](../../claims/Yin_C_G0147_v52.md#convex) | Resultant and convexity arguments restricted to that grid, permitting torsion elsewhere. |
| [Finding](#finding) | [G0917 v167 hypotheses](../../claims/Yin_C_G0917_v167.md#statement) | Full powers and positive total measure on the nontorsion class. |
| [Finding](#finding) | [G0917 v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Reduced cost, grid exclusions, sign, substitutions and (1)–(2). |
| [Finding](#finding) | [G0917 v167 grid proof](../../claims/Yin_C_G0917_v167.md#grid) | Actual degrees, first moments, transfer direction and one-sided inequality for the difference. |
| [Finding](#finding) | [G0917 v167 criterion](../../claims/Yin_C_G0917_v167.md#criterion) | (3) with all three costs, every allowed period and the simultaneous sufficient subsequence hypothesis. |
| [Finding](#finding) | [G0917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | (1) and (3) for nontorsion unit minima, both substitutions, order one, unrestricted degree and fixed strict budget. |
| [Finding](#finding) | [G0917 v111 data](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5) for one prime in both regimes. |
| [Finding](#finding) | [G0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | (7), integral list, harmonic restriction, signed depth and pole in the prime-power case. |
| [Finding](#finding) | [G0917 v111 missing terms](../../claims/Yin_C_G0917_v111.md#missing) | First estimate of (8) through twice the occupied index with a single or absent prime. |
| [Finding](#finding) | [G0917 v111 radial proof](../../claims/Yin_C_G0917_v111.md#radial) | True Euler count, fixed-rank induction, common bound and contradiction for the actual linked pair. |
| [Finding](#finding) | [G0917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Fixed and growing primes, normalization by \(j\) in (3). |
| [Finding](#finding) | [G0917 v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integral (1) for the actual nonidentical pair with at most \(2T\) occupied indices through \(N\). |
| [Finding](#finding) | [G0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise Fourier signs and radial interpolation (2)–(3) through \(2N\). |
| [Finding](#finding) | [G0917 v95 coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(4) for the residual at \(N\) with empty additional list. |
| [Finding](#finding) | [G0917 v110 list](../../claims/Yin_C_G0917_v110.md#statement) | Conjugation, signed weights and unweighted depth. |
| [Finding](#finding) | [G0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Singleton choice, prime budget and uniformity of (2). |
| [Finding](#finding) | [G0917 v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Use of (2) at \(H=2N\) with a rank-independent variation bound. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | §1, pp. 1–2, total natural logarithm and probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered polynomial means with boundary zeros and removal of an initial monomial. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6, primitive orders, degrees, factorization and integrality. |
| [Finding](#finding) | [G0911 v1 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Passage to reciprocal degree-preserving minima for the conditional implication only. |
| [Finding](#finding) | [G0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree decrease and total log measure under relative norm. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 for the eventual reciprocity of the reduced units. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) | Original unrestricted question and limits of this implication only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and two alternatives for the scope comparison only. |
