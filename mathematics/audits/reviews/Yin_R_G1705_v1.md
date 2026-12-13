---
author: Yin
---

# Independent whole-proof review of the projected prime differences in C0917 v116

<a id="finding"></a>
## Finding on the two projected estimates

**I recommend acceptance of (2) and (3) at their stated scopes.**
I found no gap in (1)–(9), no incorrect constant and no unresolved necessary premise.
For (2) the deletion set is empty or a singleton.
For (3) it may grow, subject to \(Q\le Q_0\) and \(\delta\to0\).
The crossing in (3) is independent of the cyclotomic products once \(\eta\) is fixed.
This finding makes no adoption or Task decision.

I reached this conclusion at 2026-12-13T09:16 UTC for Yin, the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed assignment, applicable rules and mathematical inputs, without proposer discussion or defense.
I formed my findings on the proof and its necessary premises before consulting the earlier project findings discussed below.
I inspected the entire [working candidate](../../claims/Yin_C_G0917_v116.md#statement), lines 1–267, 15,356 bytes, SHA-256 `8C61C5AADA70C8F174A03CBC2ACE394A7E798BDEF55B44288613E6285D658575`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed text separately from that base.

### The two normalizations and the retained indices, lines 7–101

The monic minimum gives \(\mu=\sum_{|\beta|>1}\log|\beta|\), with all multiplicities and natural logs.
Each \(F_j\) is integral by symmetry and integrality of the conjugates, with constant one and degree \(d\) since the bases are nonzero.
The stated positivity of \(\mu\) also follows from [Kronecker's criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
If every modulus were at most one, the integer coefficients of all full power polynomials would be bounded by the same binomial coefficients, forcing repetition among the nonzero powers of \(\alpha\).
Successive removal of binomials in \(F_1\) determines the next exponent as minus the residual coefficient, an integer even after dividing by earlier factors.
For \(A/B\), factoring \(1-z^i\) by exact orders and inverting gives finite signed integral coordinates.
Common factors cancel in these coordinates and the convention \(1-z\) fixes the sign at zero.

For \(t_k=\sum_\beta\beta^k=\sum_{i\mid k}i f_i\), the difference \(t_{pn}-t_n\) keeps precisely those divisors of \(pn\) carrying the full \(p\)-part of \(pn\).
Consequently
\[
 \frac{t_{pn}-t_n}{pn}
   =\sum_{\substack{l\mid n\\p\nmid l}}\frac{f_{pn/l}}{l}.
\]
This covers \(p\mid n\) as well.
At \(j=b=p\) the correction in \(U/W\) is \((A/B)^p(B/A)(z^p)\).
Its negative formal log divided by \(p\) contributes \(Jc-D_pJc/p\).
These are the finite identities of v111 (7), with no growth condition on \(p\) and no assertion that a \(p\)-th root is integral.

On probability arclength the coefficient at \(n>0\) of \(\log|1-\gamma z|\) is \(-(\gamma^\flat)^n/(2n)\).
Taking real parts of the log series gives this for \(|\gamma|<1\), and square summability gives the same formula in the radial \(L^2\) limit for \(|\gamma|=1\).
For \(|\gamma|>1\) the boundary modulus is \(|\gamma||1-z/\bar\gamma|\).
Reflection commutes with powering and leaves the cyclotomic bases unchanged.
Thus the factor \(-2/p\) in (4) gives \(x\), and adding precisely \(r\) recovers the negative formal log divided by \(p\).

Expanding \(K_{\mathcal L}J\) leaves the harmonics \(l\) prime to every member of \(\mathcal L\).
For a retained \(n\), no divisor has a prime factor in \(S\), so imposing coprimality with \(S\) in the sum over \(p\nmid l\) makes no further change.
For a deleted \(n\), a prime of \(S\) dividing \(n\) still divides \(n/l\) in every remaining term, forcing \(e_{n/l}=0\).
This proves (4) with prescribed zeros at the original positions.
When \(p\notin S\), the cofactor can carry arbitrary \(p\)-valuation and the substituted correction must be kept.
When \(p\in S\), \(K_p\) occurs just once, including \(S=\{p\}\).
The comparison with [v112 (2)](../../claims/Yin_C_G0917_v112.md#classes) uses its definition only.

### Rotation average and pole, lines 103–125

The expectation of \(\omega_q^n\) is \(\mathbf1_{q\mid n}\) because the uniform choice includes one.
Independence gives \(\mathbb E h_\omega(n)=\mathbf1_{n\ {\rm retained}}\), and \(h_\omega\) vanishes on the deleted indices for every choice.
Both terms in a reflected pair acquire the same rotation phase.
The empty product gives the identity throughout.

If a rotated \(\beta^p\) equals \(\beta_0^p\), raising to the rotation order makes two conjugate powers equal.
The full degree at that further power forces equality of the original conjugates.
All lower powers have strictly smaller modulus than \(|\beta_0|^p>1\), as do the reflections.
For the remaining base, a subset product equals one exactly when every selected root is one, by coprimality of their possible orders.
Thus its expected signed weight is
\[
 a=\frac1p\sum_{T\subseteq S}(-1)^{|T|}\prod_{q\in T}q^{-1}
   =\frac1p\prod_{q\in S}(1-1/q)>0 .
\]
The term \(a\beta_0^p z/(1-\beta_0^p z)\) has residue \(-a\beta_0^{-p}\).
Bounded \(\rho_n\) would give a series for \(n\rho_n\) holomorphic throughout the open disk, contradicting this pole.
No lower bound uniform in \(p,S\) on the residue or on the spacing of the poles is used.
The reflected list \(X\) is bounded at each input, so \(Y\) is unbounded.
For \(2^j\le l<2^{j+1}\) the cofactors belong to \(I_{n/2^j}\) when present, giving the proposed \(2B_*\) bound if every octave had mass at most \(B_*\).
This proves existence of the mass crossing.
Also \(|\rho_m|^2\le B_m(\rho)\), giving existence of the energy crossing.

### The analytic estimate for each rotation, lines 127–164

Keep every labeled copy before cancellation, including coincident rotations.
The weights have magnitude \(1/p\), while the sum of depths is \(2^{|S|}(p+1)\mu=\delta\) with no weight factor.
For \(a_i=1/\gamma_i\) the factor is \(-\gamma_i(z-a_i)/(1-\bar a_i z)\).
It has constant one and boundary modulus \(e^{u_i}\).
Hence \(\|D-1\|_2^2=e^{2\sum_E u_i}-1\le(e^2-1)\delta\) for \(0<\delta<1\).

The negative logarithmic derivative \(-\partial D_i/D_i\) has Taylor coefficient \(\gamma_i^n-\bar\gamma_i^{-n}\) at \(n>0\) and zero constant.
On the circle \(\partial D_i/D_i\) equals \((1-|a_i|^2)/|z-a_i|^2\), of integral one.
The unsigned product clears every interior pole even with repetitions.
Since \(m u_i\ge1\) on \(E\), the deep part after multiplication costs at most \(e^\delta |E|/m\le e\delta\).

For an omitted label the integral of \(e^{nv}\) over \([-u_i,u_i]\) supplies \((e^{nu_i}-e^{-nu_i})/n\).
Modulation by \(z^{\pm m}\) of the Poisson probability of radius \(e^{-v}\) gives coefficients \(e^{-v|n\mp m|}\), including the point mass at \(v=0\).
Their sum times \(e^{mv}\) gives \(e^{nv}+e^{-nv}\) for \(1\le n\le m\).
Translating by the inverse phase supplies \((\gamma_i/|\gamma_i|)^n\) in the stated Fourier convention.
The cost is at most \(2|w_i|u_i e^{mu_i}\), hence at most \(2e\delta\) in total.
For the compact cutoff times \(t_+\), the derivative has bounded variation even at zero.
Absolute second differences sum to \(O(1/m)\), giving kernel bound \(O(\min(m,1/(m\|t\|_{\mathbb T}^2)))\) in the circle coordinate \(t\), of bounded integral.
The resulting polynomial kills the constant and negative frequencies and has the required \(n/m\) weights through \(m\).
Multiplication costs at most \(e^\delta\).
This proves (6) with an absolute constant for complex lists, without imposing conjugation symmetry on the rotations.

### Weighted interpolation through the mass crossing, lines 166–209

Here \(L\le2\) and \(Q\le3\), so the stated bound four suffices.
The largest product for two distinct primes is attained at two and three.
Write \(V_0=\delta^{-1/2}\), \(C=1+W_\infty(X)\).
If \(C>V_0\), \(V_0-1\) already dominates the desired asymptotic rate at the infinite horizon.
Otherwise take the first \(N\) in the proof, which may depend on \(A,B\).
Real endpoints are covered by \(I_T\subseteq I_{\lfloor T\rfloor}\).

For v105 (3) the scales \(T_j=m2^{-j}\ge1\) use separate measures at \(r_j=\lfloor T_j\rfloor\).
The positive smooth pieces telescope to one through \(m\), with frequencies above \(m\) free only in the top piece.
Each multiplier \(r_j/m\) restores \(n/m\) and their sum is at most two.
The kernels have bounded integral as above, so the extension has zero constant and cost \(O(C)\), with no consistency or attainment of infima required.
Rotation differences cost at most \(L\).
Since \(h_\omega r=h_\omega\rho\), multiplication by \(D\) and addition of (6) give (7) for the full weighted \(h_\omega Y\).

Erase \(e_i\) for \(i\ge m\) when \(m\le N\).
Each octave of the remaining list has mass at most \(V_0\), since for \(T\ge m-1\) its occupied part lies in \(I_{m-1}\) if \(m>1\), and for \(m=1\) the list is empty.
A column on \(I_T\) has squared norm at most \(\sum_{l>T/(2i)}l^{-2}\ll i/T\) for \(i\le T\).
Summing over \(i\) in successive halves costs \(O(V_0\sum_{j\ge0}2^{-j/2})\) per output octave.
The squared weights of the output octaves sum to at most \(\sum_{j\ge0}4^{-j}=4/3\) using their upper endpoints relative to \(m\).
Thus the earlier contribution has norm \(O(V_0)\), including the multiplier \(|h_\omega|\le2\).

At \(N\) the earlier mass alone cannot cause a crossing, so \(e_N\ne0\) and \(N\) is retained.
The diagonal and \(D(0)\) both equal one.
Taking the last coefficient in (7) costs \(O(C)\) on the left and at most \(e^\delta O(V_0)\) for the earlier terms on the right by Cauchy–Schwarz.
Averaging isolates \(e_N\) since \(\mathbb E h_\omega(N)=1\), even though \(D\) varies with the rotations.
This gives \(|e_N|\ll V_0\), the same \(O(V_0)\) bound for each full polynomial through \(N\), and maximum octave mass \(V_0<A_*\ll V_0\) on this prefix.

Adding \((1-D)Y_{\omega,m}\) to (7) recovers the required coefficients at cost \(O(\sqrt\delta V_0)=O(1)\).
Averaging now preserves \(Y\) because it already vanishes at all deleted indices.
The resulting densities give \(W_N(Y)\ll C\).
For \(m\ge l\), put \(b=\lfloor m/l\rfloor\).
Uniform lifting through \(z\mapsto z^l\) kills nonmultiples and multiplication by \(lb/m\le1\) changes the test at \(k\le b\) to \(lk/m\) times the entry at \(k\).
For \(m<l\) zero suffices.
Thus \(D_l\) contracts \(W_N\), and the geometric inverse of each prime factor costs at most \((1-1/l)^{-1}\), with finite sums on a prefix.
Consequently \(W_N(Je)\le QW_N(Y)\ll C\).

The integer-list assertion [v109 (1)](../../claims/Yin_C_G0917_v109.md#statement) applies to these signed entries, with zeros allowed and a threshold independent of \(N\).
Here \(\log(2+A_*)=\tfrac12\log(1/\delta)+O(1)\), so the ratio of its \(\Psi\) to that in (2) tends to \(2^{-1/10}\).
The rate tends to infinity and absorbs the one in \(C\).
This use of v109 requires neither its exterior horizon nor a common measure.

### The finite scale, lines 211–221

In v106 the low part for \(m>H\) uses the measure at \(H\) multiplied in frequency by \((H/m)\chi(n/H)\).
For the high part at \(D_0=2^jH\), the symbol \(D_0^{-1}(\chi(t/2)-\chi(t))/t\), \(t=n/D_0>0\), extends by zero to a smooth band away from zero.
Its kernel costs \(O(1/D_0)\).
The series converges in \(L^1\) and telescopes to \((1-\chi(n/H))/n\).
Rotation and Poisson convolution give the factor \(\lambda^n\), with only rotation at modulus one and zero contribution at zero.
The derivative cutoff costs a bounded factor at every \(m\), and \(m\le H\) uses the existing tests.
This verifies (8) for the asserted representations, including complex weights.

Before cancellation the two powered lists contribute \(2d/p\).
Each of \(A,B\) contributes its degree once from the ordinary \(p\)-th power and once from substitution, since substitution multiplies degree by \(p\) before division by \(p\).
Thus \((\deg U+\deg W)/p=V\).
Averaging rotation differences gives weight at most \(LV\), even when roots coincide.
For \(H=\lceil c_0V\rceil\ge1\) the tail costs \(O(LV/H)=O(1/c_0)\).
Absorbing this fixed loss proves (2) by (8) and monotonicity of the prefix norm.
The smallness threshold may depend on \(c_0\).
The same reasoning uses any smaller positive available weight at its corresponding scale.

### Energy through the exterior crossing, lines 223–267

At a retained \(m\), powering by \(m\) permutes each group of \(q\)-th roots.
For \(q=2\) choose \(-1\), giving normalized chord one.
For odd \(q\) the closest angle differs from \(\pi\) by \(\pi/q\).
The product of normalized chords is at least
\[
 1-\frac{\pi^2}{8}\sum_{j\ge3} j^{-2}\ \ge\ 1-\frac{\pi^2}{16}>1/3 .
\]
Thus \(|h_\omega(m)|\ge L/3\), with no exclusion of \(q=p\) or \(p=2\).
A new choice for each \(m\) suffices.
Taking coefficient \(m\) of (6) bounds \(|h_\omega(m)\rho_m|\) by
\[
 O(\delta)+\sqrt{(e^2-1)\delta}\,L
     \left(\sum_{n<m}(n/m)^2|\rho_n|^2\right)^{1/2}.
\]
Division proves (9), which holds trivially at deleted \(m\).

For fixed \(0<\eta<1\), \(K=\delta^{-1+\eta}\) and \(H\) in line 239 use only the exterior data and \(p,S\).
The sum in (9) is zero at one and at most \((m-1)B_{m-1}(\rho)/m<K\) for \(2\le m\le H\).
Since \(\delta/L\le\delta^{\eta/2}=\sqrt{\delta K}\), the maximum is \(O(\delta^{\eta/2})\).
The last summand in \(B_H\) is \(|\rho_H|^2\), so \(K\le B_H(\rho)=A_H(\rho)\le K+O(\delta^\eta)\).
This needs minimality only, and the crossing cannot be at a deleted index.

If \(A_H(X)>K\), (3) follows directly.
Otherwise the triangle inequality for \(A_H^{1/2}\) gives \(A_H(Y)\ll K\).
Substitution \(n=lk\) gives \(B_T(D_lw)=B_{T/l}(w)\) for \(T\ge l\) and zero below.
For \(t\ge1\), \(B_t=(\lfloor t\rfloor/t)B_{\lfloor t\rfloor}\) on the same list.
Thus inversion gives \(A_H(Je)\le Q^2 A_H(Y)\ll_{Q_0}K\).

Zero extension of \(e\) after \(H\) leaves \(Je\) unchanged through \(H\).
At each real \(1\le T\le H\), [v88 (1)](../../claims/Yin_C_G0917_v88.md#statement) bounds the octave mass by \(O_\epsilon(B_T(Je)(1+B_T(Je))^\epsilon)\).
With \(\epsilon=\eta/8\) this gives \(O_{\eta,Q_0}(K^{1+\epsilon})\).
The full maximum over cutoffs is essential here.

For the column at \(i\), the surviving indices \(il\le H\) have weight \(il/H\) in the inner product and entry \(1/l\).
Taking absolute values bounds its pairing by \((i/H)\lfloor H/i\rfloor\max_{n\le H}|\rho_n|\).
Its squared norm is at most \((i/H)(1+\log(H/i))\ll(1+j)2^{-j}\) on \(I_{H2^{-j}}\).
Both estimates allow all the specified deletions.
For \(J_0=\lceil4\log_2 K\rceil\) the tail sum of the column bounds in norm costs \(O(2^{-J_0/2}\sqrt{1+J_0})\) before the octave mass factor.
This also covers an empty tail.
Using the individual pairings for \(j<J_0\) and Cauchy–Schwarz with \(\sqrt{B_H(\rho)}\) for the rest gives
\[
 \frac{|\langle Y,\rho\rangle_H|}{K}
 \ll_{\eta,Q_0}
 (1+\log K)\delta^{\eta(3+\eta)/8}
   + K^{-3/2+\eta/8}\sqrt{1+\log K}
 =o_{\eta,Q_0}(1).
\]
Here \(\eta/2-(1-\eta)\epsilon=\eta(3+\eta)/8>0\).
Expanding \(B_H(X)\) subtracts twice the real part of this pairing from \(B_H(Y)+B_H(\rho)\).
This proves (3) in the remaining case, with no loss depending on \(\log H\).
The expansion is conditional on \(A_H(X)\le K\).
The unconditional conclusion is the lower bound for the maximum.

### Dependency checks, source completeness and limits

I found adequate identification and support for the results used here.
I used the following earlier evidence only at its recorded scope after checking the relevant arguments.

* For [v109 (1)](../../claims/Yin_C_G0917_v109.md#population) I checked the quantitative argument through the final band against [R1691](Yin_R_G1691_v1.md#finding).
  Write \(u=\log(2+A_*)\), \(F=\log u\), \(x_*=u^{1/10}\) and \(C_*=x_*/F^3\) in that argument.
  The one-sided tests with block size ratio \(\lceil u^{12}\rceil\) see no free upper frequencies.
  Each complete block contributes at least \(1-o(1)\) to a pairing bounded by \(O(C_*)\), leaving an earlier octave with log population \(u-O(C_*F)\).
  The private witnesses use odd primes above the auxiliary cutoffs.
  At each index the full covering set contains \(O(u^{12})\) primes after taking all prime factors of the maximal coprime subfamily.
  The two errors \(O(A_*^{-3}+u^{15}/Z)\) suffice at \(Z=u^{100},e^{100x_*}\).
  The wide band has norm bound \(M=O(x_*^3/F^2)\), whereas the initial dimension is \(O(x_*^3)\) from the extracted doubling bound.
  The logarithmic covering costs, including the scale change, are \(O(x_*^6 F+x_*^{10}/F^3)=o(u)\).
  Thus the progression length dominates fixed powers of both auxiliary cutoffs \(B=e^{10000x_*^2},R=e^{x_*}\).
  In [v90 (17)](../../claims/Yin_C_G0917_v90.md#recovery) regrouping all multiples of the tested squarefree order before truncation allows shared primes with the period.
  The separate entropy exclusion of at most \(u^{11}\) primes costs \(O((1+x_*)(1+u^{11})/u^{100})\) together with squares.
  The remaining projection losses are \(O(x_*u^{-4})\), and the last fixed band would force \(x_*/F\ll C_*F=x_*/F^2\).
  These auxiliary prime exclusions impose no condition on \(p\) or \(S\).
* For [v88 (1)](../../claims/Yin_C_G0917_v88.md#simultaneous) I checked the proof through the occupied-index estimate and compared [R1636](Yin_R_G1636_v1.md#finding).
  The large-prime strip in (5) has limiting reciprocal mass \(\log(3/2)\) before additional exclusions costing at most \(Y/\sqrt B\).
  The capped-square argument uses odd primes above \(Y\), with conditional inclusion at most \(1/p\) in its own notation.
  Summing reciprocals over integers supported on primes of \(k\) gives \(k/\varphi(k)\), so the coefficient bound in (8) uses \(\varphi(k)(k/\varphi(k))(a'/k)^2/a'=a'/k\).
  The conditioning strips charge each pair with bounded total weight.
  At \(s\) occupied targets, \(Y\asymp(2+s)^2\) allows at most \(\binom{s}{2}\) extra separating primes.
  The reduced fractions for each target and the distinct smooth parts across targets keep the weighted tests disjoint.
  At \(\alpha=1/2\) in v88, the row estimate costs a subpower of \(s\), yielding \(s\le W\ll_\theta C' s^\theta+\sqrt{C'}s^{(1+\theta)/2}\) for octave mass \(W\) and terminal energy \(C'\).
  For \(s>0\) this implies \(s^{1-\theta}\ll_\theta C'\), and \(\theta/(1-\theta)\le\epsilon\) suffices with \(0<\theta<1\).
  Empty support costs zero and flooring a real endpoint costs at most two in energy.
* I matched the pre-assessment proofs of v109, v105, v106, v104, v25 and v26 to the digests in R1691, [R1689](Yin_R_G1689_v1.md#finding), [R1690](Yin_R_G1690_v1.md#finding), [R1686](Yin_R_G1686_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding), respectively.
  Omitting only the two attribution lines 84 and 276 of v88 in memory reproduced the R1636 digest.
  The v111 proof body differs in digest from [R1693](Yin_R_G1693_v1.md#finding).
  Its line 53 qualification concerns an earlier-mass bound in a different argument.
  I checked its present (7) directly above.
  The current Euler recursion, binomial inversion, single-label calculation and chord choice agree with [R1522](Yin_R_G1522_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding) and [R1177](Yin_R_G1177_v1.md#finding) at those interfaces.
  I found no cycle or reliance on the divergence or exterior-list theorems under their additional hypotheses.

I accept the recorded primary-source inspections for [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for total measure and integrable boundary zeros.
The height issue in Den09 does not enter.
The derivative formula agrees with [GMR18 v2 §7 (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) since constant scaling cancels, and the disk probability convention agrees with [ABR01 pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution).
For the integer estimates I used [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) and [Wil74 Theorem 1](../literature/Wil74/Yin_U001.md#prime-product) at modulus one, and [Hoe63 (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum) at width \(2h\).
Partial summation with count error \(O(t/\log^3 t)\) gives a convergent reciprocal-sum error, as needed for the strip difference.
I used the estimates of [Sanders v5](../literature/San20/Yin_U001.md#local-regularity) at Propositions 7.1 and 8.1 and the covering and translation bounds, with the [source qualifications in R1691](Yin_R_G1691_v1.md#source-completeness-and-prior-evidence), including the corrected spectral threshold and the translated restriction.
The one-sided damping proof establishes its own frequency signs despite the JKS24 phase discrepancy recorded there.
I did not re-audit the external originals or perform proof-assistant verification.

The proof gives no explicit numerical threshold for smallness of the depth.
The bounds are uniform over the allowed corrections and prime choices for the fixed parameters of each assertion.
They give no projected conclusion at \(p\mu\) bounded away from zero, no general multi-prime version of (2) and no resolution of the [unrestricted Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v116 statement](../../claims/Yin_C_G0917_v116.md#statement) | Entire fixed statement, hypotheses, both estimates, quantifiers, fixed parameters and limitations. |
| [Finding](#finding) | [v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | All of (1)–(3), linked corrections, retained cofactor conditions, prescribed zeros, degree, weights and norm conventions. |
| [Finding](#finding) | [v116 integral identity and pole](../../claims/Yin_C_G0917_v116.md#pole) | All of (4)–(5), signs, projection, multiplicities, rotations, exact residue and both existence arguments. |
| [Finding](#finding) | [v116 rotations](../../claims/Yin_C_G0917_v116.md#rotations) | All of (6), depth, boundary and Taylor identities, threshold equality, complex interpolation and uniform constants. |
| [Finding](#finding) | [v116 mass crossing](../../claims/Yin_C_G0917_v116.md#weighted) | Entire argument through (7) and the infinite-horizon rate, including the final coefficient, averaging, inverse and v109 input. |
| [Finding](#finding) | [v116 finite cutoff](../../claims/Yin_C_G0917_v116.md#cutoff) | (8), all correction degrees, alternative representations, ceiling and dependence on the fixed cutoff factor in (2). |
| [Finding](#finding) | [v116 energy crossing](../../claims/Yin_C_G0917_v116.md#energy) | Entire proof of (9) and (3), exceptional primes, threshold choice, overshoot, inverse norm, every earlier prefix and both correlation errors. |
| [Finding](#finding) | [C917 v111 lists](../../claims/Yin_C_G0917_v111.md#statement) | Full power and reflection conventions, normalization and introductory comparison only. |
| [Finding](#finding) | [v111 products](../../claims/Yin_C_G0917_v111.md#data) | Actual numerator and denominator at a single prime before cancellation. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Divisor operators and (7) at \(j=b=p\) with the full singleton prime set. |
| [Finding](#finding) | [v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Definition (2) and cofactor comparison only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial coordinates and positive Fourier convention with common factors canceled as needed. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal exponents for constant-one series. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed occurrences and the formal versus reflected coefficients in (2). |
| [Finding](#finding) | [v95 factors](../../claims/Yin_C_G0917_v95.md#cutoff) | Individual Poisson derivatives and modulations before (4), without carrying over the symmetry requirement. |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Two differences for symbols with derivative of bounded variation after (7). |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures and positive coefficients at each integer cutoff. |
| [Finding](#finding) | [v105 extension](../../claims/Yin_C_G0917_v105.md#bands) | (3) and linear kernel costs on the necessary bands. |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Quadratic column bound before (5) and summation over earlier octaves. |
| [Finding](#finding) | [v106 derivative](../../claims/Yin_C_G0917_v106.md#bounds) | Analytic multiplication in (2) and endpoint calculation, with complex rotations checked locally. |
| [Finding](#finding) | [v106 tail](../../claims/Yin_C_G0917_v106.md#application) | Smooth tail and weighted degree argument at lines 339–356 only. |
| [Finding](#finding) | [v109 quantitative bound](../../claims/Yin_C_G0917_v109.md#statement) | (1) for arbitrary signed integer prefixes with an absolute threshold. |
| [Finding](#finding) | [v109 occupation](../../claims/Yin_C_G0917_v109.md#population) | Growing norm, one-sided tests and earlier octave size for (1). |
| [Finding](#finding) | [v109 sieve costs](../../claims/Yin_C_G0917_v109.md#sieves) | Prime ranges, band norms, dimension and covering losses for (1). |
| [Finding](#finding) | [v109 final band](../../claims/Yin_C_G0917_v109.md#period) | Period, character recovery, exclusions and quantitative contradiction for (1). |
| [Finding](#finding) | [v109 exterior test](../../claims/Yin_C_G0917_v109.md#exterior) | Comparison of the two mass arguments and horizons only. |
| [Finding](#finding) | [v90 recovery](../../claims/Yin_C_G0917_v90.md#recovery) | Divisor regrouping, shared primes and both progression errors in (17) at the v109 parameters. |
| [Finding](#finding) | [v90 final test](../../claims/Yin_C_G0917_v90.md#contradiction) | Entropy exclusion, reciprocal losses and separated kernels for v109 (1). |
| [Finding](#finding) | [C916 v4](../../claims/Yin_C_G0916_v4.md#marker) | Maximal modulus argument and per-index chord choice, including the prime two. |
| [Finding](#finding) | [v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Quadratic norm squared, real endpoints and threshold convention. |
| [Finding](#finding) | [v104 crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Existence, earlier cutoffs and overshoot applied to the projected sequence. |
| [Finding](#finding) | [v104 correlation](../../claims/Yin_C_G0917_v104.md#orthogonality) | Both column estimates and exponent choices with the actual retained harmonics. |
| [Finding](#finding) | [v88 integer estimate](../../claims/Yin_C_G0917_v88.md#statement) | (1) with arbitrary signs and zeros, real endpoints, zero extension and \(\epsilon=\eta/8\). |
| [Finding](#finding) | [v88 harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Extra prime exclusions, caps and both ranges in (5). |
| [Finding](#finding) | [v88 character orders](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough divisors, integral differences and the multiplicity factor in (7)–(8). |
| [Finding](#finding) | [v88 conditional means](../../claims/Yin_C_G0917_v88.md#conditioning) | Variance and uniform summation of the strips in (6). |
| [Finding](#finding) | [v88 weighted rows](../../claims/Yin_C_G0917_v88.md#rows) | (9) at \(b=1\) with the index weights and subpower loss. |
| [Finding](#finding) | [v88 simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Disjoint tests, absorption and real cutoffs in the deduction of (1). |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker criterion for the stated positivity of the total measure only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, probability convention and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Single interior zero and constant scaling in the boundary formula. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel positivity and probability mass. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#local-regularity) | Finite-group statements for v109 with the recorded proof qualifications. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one prime count for partial summation in the integer estimates. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Modulus-one prime product. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric centered exponential moment for v88. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Research context only. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of scope only, without a completion finding. |
