---
author: Yin
---

# Independent whole-proof review of the two growing-prime criteria in C0917 v137

<a id="finding"></a>
## Finding on the fixed candidate

**I recommend acceptance of (1), (2), both implications in (4) and the stated consequences at their exact scopes.**
At 2026-12-13T11:17 UTC I found no mathematical gap or unresolved necessary input in the [fixed candidate](../../claims/Yin_C_G0917_v137.md#statement).
This finding makes no Claim or Task decision.

Yin is the human record author.
I reviewed as a separate Codex agent outside development and repair, with the fixed assignment and no proposer discussion, defense or earlier verdict on this candidate.
I read the statement, entire argument and necessary mathematical inputs, including the proof of v136, and formed my findings before consulting the earlier project findings discussed below.
I inspected lines 1–223 of `mathematics/claims/Yin_C_G0917_v137.md`, 12,581 bytes, SHA-256 `EDE41D93F01E43CA1E6814BBB10EF00254863E0680AC721515B67AB6D493CC38`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately from that base.

### Powers, signs and corrections (lines 7–99)

Take any sequence of the stated \(P,p\) with \(p\) prime tending to infinity and one fixed \(M_0<(\log 2)/8\).
The positive measure implies an exterior root, so \(0<g\le\mu\), \(k\ge1\) and \(0<u=pg\le pM_0/(p+1)\).
For every positive integer \(j\), the elementary symmetric functions of the full list of \(j\)-th powers are integral symmetric polynomials in the original roots.
Each \(1-\beta^j z\) contributes \(j\log^+|\beta|\), hence \(m(F_j)=j\mu\), including all repetitions.
The assertion removes the substitutions of [v111 (3)](../../claims/Yin_C_G0917_v111.md#statement) for \(j=p\), comparing \(F_p,F_1\) with corrections raised to \(p\).
Applying the statement to the monic polynomial with roots \(\beta^a\) for any positive integer \(a\) would require the hypotheses with \(a\mu,ag\) and the corresponding angles and depths.
The normalization would still be \(p\).
The argument makes no assertion of divergence after division by \(ap\) for unbounded \(a\).

Every allowed product has constant one and measure zero, with \(1-z\) at order one.
Thus \(m(U)=p\mu>m(V)=\mu\), \(U-V\) is a nonzero integer polynomial and \(g_*=\operatorname{ord}_0(U-V)\ge1\) is finite.
The determinant costs are finite and nonnegative.
Canceling common factors just to compute the quotient and fixing the sign by its constant gives the finite integral coordinates \(c\) by [cyclotomic inversion](../../claims/Yin_C_G0147_v130.md#coordinates).
These include the zero list.
The actual products, including common factors, remain in the determinant and degree tests.

Successive removal of \(1-z^i\) to the required integral power gives \(f_i\) for \(F_1\) by [v22](../../claims/Yin_C_G0917_v22.md#euler).
With \(t_n=\sum_\beta\beta^n\), logarithmic differentiation gives \(t_n=\sum_{i\mid n}i f_i\).
Subtracting the terms with \(i\mid n\) from those with \(i\mid pn\) gives
\[
 \frac{t_{pn}-t_n}{pn}
   =\sum_{\substack{l\mid n\\p\nmid l}}\frac{f_{pn/l}}{l}.
\]
Indeed \(i=pn/l\) fails to divide \(n\) exactly when \(p\nmid l\), in which case \(l\mid n\).
This verifies [v111 (7)](../../claims/Yin_C_G0917_v111.md#identity) at \(j=b=p\) without corrections for the present, possibly reducible, polynomial.

The positive Fourier coefficient of \(\log|1-\beta z|\) is \(-(\beta^\flat)^n/(2n)\), where \(\beta^\flat=\beta/\max(1,|\beta|)^2\).
Outside the circle one factors out the modulus and uses \(1/\bar\beta\), and for a unit base the radial series converges in \(L^2\) by square summability.
Reflection commutes with positive powers.
At each \(n\ge1\) the correction \((A/B)^p\) contributes \(+(Jc)_n\) both to \(-[z^n]\log(U/V)/p\) and to \(-2\widehat{\log|U/V|}(n)/p\).
Subtracting the latter list from the former therefore gives
\[
 r_n=\frac1{pn}\sum_{|\beta|>1}
       \big(\beta^{pn}-\bar\beta^{-pn}-\beta^n+\bar\beta^{-n}\big).
\]
The two signs are attached to occurrences before cancellation.
At \(p\nmid n\) every divisor and cofactor avoids \(p\).
At \(p\mid n\), each \(l\) surviving in \(K_pJ\) leaves \(p\mid n/l\).
Thus \(e=R_p(f_{p\cdot}+c)\) is integral with the required zeros and \(X=K_pJe-R_pr\).
Equivalently the extra \(D_pJc/p\) compared with [v116 (4)](../../claims/Yin_C_G0917_v116.md#pole) vanishes after projection.
This uses neither an integral \(p\)-th root of the quotient nor the distinct-power hypothesis used for the separate pole assertion of v116.

### The radial estimate (lines 101–122)

In [v25 after (19)](../../claims/Yin_C_G0917_v25.md#targets) the rows and multipliers give cross-products \(U,V\), forms \(U-V,0\), multiplier costs zero, determinant order \(J=g_*\) and total row cost \(M+m(U-V)\).
The zero form contributes no logarithm.
This is the high-order case with entries \(U,U-V\) in the first row and a constant second row.
The third value for \((U-V)/U\) is \(1\), with preimages among zeros of \(V\) even after cancellation.
The other two counts charge \(U,U-V\).
The first row maximum is at most twice the maximum of the chosen pair.

In [v20 (10)–(12)](../../claims/Yin_C_G0917_v20.md#radial) this gives \(\kappa=0\).
The center and common zeros are covered by the row costs and an absolute constant.
For \(s\le1/J\) the shallow centers cost \(O(1+\log(1/(Js)))\).
Deep centers with a zero of \(U\) in the fourfold enlargement are charged to the row zero counts.
Among the remaining centers the exceptional set occupies at most \(\min(1,16W(s)/(Jt))\) of each angular circle at depth \(t\), giving a logarithm of \(2+W(s)\) that can be absorbed into half the mean plus a constant.
On the good deep disks the exponent \((1-2\eta-1/16)/2-3/16>1/4\) for \(0<\eta<1/512\) gives an integrable area bound.
Taking \(s=\min(1/m,1/g_*)\) and using monotonicity of the radial mean proves the displayed height bound even for \(m<g_*\).
Only the definition of height is needed from [v24](../../claims/Yin_C_G0917_v24.md#statement).

For [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) take \(X,Y,b,N\) there equal to \(U,V,p,m\).
The absolute integral of the radial log ratio times \(2/p\) is at most \(4h_{1/m}/p\) by the log maximum identity and the two nonnegative radial means.
Undamping through \(2m\) costs a bounded factor with the smooth cutoff of \(e^{|t|}\).
The reflection change has total integration length at most \(2M\), with positive exponents at most \(1/m\), hence costs \(O(M/p)\) by the same cutoff and the Poisson probabilities for nonpositive exponents.
Subtracting the average of all \(p\) rotations prescribes the zeros at deleted orders at cost at most twice the variation.
At each \(1\le t\le2m\) the sampled cutoff of the positive part at \(n/t\) supplies \(n/t\) through \(t\) at bounded cost.
Its absolute second differences sum to \(O(1/t)\), yielding the integrable kernel bound \(O(\min(t,1/(t\|x\|^2)))\).
This proves (5) since \(\log^+(m/g_*)\le\log(2m)\), with no dependence on either correction or its first discrepancy.

### Recovery of the full exterior list

I checked [v136](../../claims/Yin_C_G0917_v136.md#statement), lines 1–292, 16,432 bytes, SHA-256 `C09F174EA02CA5CDF9B5A85A99474C59DCE025A80BA7726B33B2FAB8284E2A19`.
The exterior sublist is conjugation invariant, the unsigned depth is exactly \((p+1)\mu\), and every occurrence \((\beta,-1)\) has its positive image \((\beta^p,1)\), with no injectivity requirement.
The finite prefix of \(e\) above satisfies (2) there for every choice of corrections.
The norm uses separate complex measures at each integer endpoint, including the prescribed zeros.
For (4) of v137 the needed conclusion of v136 (3) is the bound for **all** coefficients of \(r\) in \(W_{\lfloor H/2\rfloor}\), including the multiples of \(p\).

I checked the following points in the proof of this input before comparing with [R1732](Yin_R_G1732_v1.md#finding), whose independent whole-proof finding and six v136 bindings match that digest.

* At each order \(m\), rotation differences annihilate the missing coefficients.
  The two products \(D(z)D(\omega z)\) clear both sets of poles, including coincidences.
  The harmonic column at \(i\) has quadratic norm \(O(\sqrt{i/T})\) on \(I_T\), so summing over earlier octaves and weighting the outputs bounds the rotated prefix through the first crossing \(N_B\) by \(O(1+B)\).
  At that endpoint removing the new term leaves octave bound \(B\), and averaging \(1-\omega^{N_B}\) gives one since \(e_{N_B}\ne0\).
* The squared Fejér error after normalization is at most \(2J_m/(d+1)\) by the degree of the two products.
  The corrected density loses only the last \(d\) orders since multiplication by the conjugate polynomial lowers the error frequency by at most \(d\).
  With \(d_m=2\lceil(1+B)^2\rceil J_m\) its cost is bounded independently of \(B\), and \(d_m\le m/2\) eventually for each fixed \(B\) by \(J_m\le10M_0m/\log p\).
  Taking \(m=\min(2t,N_B)\) covers every \(t\le N_B-d_{N_B}\).
  Lifting the measure at \(\lfloor t/p\rfloor\) and multiplying by \(p\lfloor t/p\rfloor/t\) makes \(D_p\) contractive, with zero used for \(t<p\).
  Thus \(K_p^{-1}\) costs at most \(p/(p-1)\) and [v105 (2)](../../claims/Yin_C_G0917_v105.md#statement) supplies one \(K_0\) before the larger \(B\) is fixed.
* For \(N=N_{K_0}\) the separation is \(O_B(\min(J_H,N/\log p))\), since \(N_B-d_{N_B}<N\le N_B\) and \(N_B/N\to1\).
  The mass on \([N,N_B]\) exceeds \(B-K_0\).
  For the single product the grid error \(\|\Pi D-1\|_\infty\le2\pi e^{M_0}J_H/p=o(1)\) follows by summing variations on consecutive arcs.
  Thus (8) divides by an analytic function bounded away from zero.
  Through \(m\), \(G-V\) is supported on multiples of \(p\), so averaging its product with \(D\) gives \((\Pi D)(G-V)\) to that order.
  This recovers \(r\) first at \(N\) from the bounded prefix there and ultimately at every \(m\le H/2\) once the octave bound holds.
* At \(N\), removal of the shallow terms costs \(O(M_0/\sqrt p)\), giving exactly the derivative hypothesis of [v110 (5)](../../claims/Yin_C_G0917_v110.md#angle) with \(b=p,\mathcal Q=\{p\},A_0=1\).
  The angular argument uses the unrotated signs and can iterate through every \(p^l\) since any forced negative neighbor has a positive image.
  The exceptional lengths sum with weight \(\sum_{l\ge0}(1+l)p^{-l}=O(1)\).
  With \(D_0=N/\log p\), the two subsequence choices give \(1\le D_*\le D_0\), \(D_*=o(\min(p,N,H-N))\) eventually and \(N_B-N=O_B(D_*)\).
  Here \(D_0\ge1\) eventually follows from \(J_{N_B}\ge1\), \(10M_0<1\) and \(N_B/N\to1\).
* The translated length \(h\) satisfies \(h/D_*\to\infty\) and \(h/p,h/N\to0\).
  No higher harmonic of a new column enters, and at most one deleted order needs rounding.
  Keeping \(T_N\) fixed makes that real correction independent of the cutoff, of norm at most \((N+h-1)/(2N)\) and incapable of decreasing the original absolute mass.
  The integer polynomial has nonzero constant \(e_N\).
  The original witness has at most \(\min(J_H,2M_0D_0)=O(D_*)\) clearing zeros, pole mass at most \(M_0\) and bounded numerator norm.
  At \(R=o(D_*)\), \(v_-D_0/R\to\infty\) for each lower real bound \(v_->0\), also at \(R=D_*\) when \(D_*=o(D_0)\).
  At \(D_*=D_0\) the angular estimate covers \(v_->1\), and choosing \(\max(1/2,v_+)<\alpha<1\) excludes poles for \(v_+<1\) with the same integer data.
  This is the permitted witness change in [v40 (1)–(4)](../../claims/Yin_C_G0917_v40.md#statement).
  Its single \(L_*\) permits choosing \(B>K_0+L_*\) and then a fixed multiple of \(D_*\) containing the whole excess interval, a contradiction.

I use R1732 for the unchanged supporting proof, including its reliance on [R1689](Yin_R_G1689_v1.md#finding) for the signed integer octave implication, [R1692](Yin_R_G1692_v1.md#finding) for the angular estimate and [R1562](Yin_R_G1562_v1.md#finding) for derivative transfer.
The last input needs the strict pole mass threshold, allows bounded \(D_*\), and gives a bound independent of the fixed multiple even though the starting index may depend on it.
There is no appeal to v137 in this recovery.
The mathematical input is supported at the inspected revision independently of any subsequent selection of a Claim assessment.

### The enclosing circle and all constants (lines 124–187)

For \(m u\ge2\log p\), a maximal point is in \(S\).
By [v105 (3)](../../claims/Yin_C_G0917_v105.md#bands), the full norm bound supplies a zero-constant analytic polynomial for the weighted prefix with integral norm \(O(C_1)\).
The dyadic pieces in that extension use the measures at \(\lfloor m2^{-l}\rfloor\) with weights \(\lfloor m2^{-l}\rfloor/m\) summing to at most two.
For an omitted occurrence, use
\[
 \frac{\epsilon_j}{p}e^{-2\pi\mathrm i n\theta_j}
          \int_0^{u_j}(e^{nv}+e^{-nv})\,dv
\]
for its unweighted \(r_n\).
On \(1\le n\le m\) the integrand equals \(e^{mv}(e^{-v|n-m|}+e^{-v|n+m|})\).
The two modulated Poisson probabilities therefore cost at most \(2u_je^{mu_j}/p\) after integration.
Summing and applying the derivative cutoff costs \(O(M_0/\sqrt p)\) by [v136 (4) with exponent \(1/2\)](../../claims/Yin_C_G0917_v136.md#multipliers).
Subtracting gives the required \(V_m\) even with arbitrarily many omitted occurrences.

Since \(D_j^*=-\gamma_j b_j\), the coefficient at \(n>0\) of \(-\partial b_j/b_j\) is \(\gamma_j^n-\bar\gamma_j^{-n}\), with zero constant.
The numerator defining \(W\) thus vanishes through order \(m\).
On the unit circle \(\partial b_j/b_j\) is the positive Poisson kernel of mean one.
Consequently \(B_SW\) extends holomorphically past the closed disk and has integral norm \(O(1+C_1)\) since \(|S|/(pm)\le2M_0/(p\log p)\).
Repeated zeros clear all simple principal parts.
In \(z^{m-1}W\) the logarithmic derivatives appear as \(-\epsilon_j b_j'/(pm b_j)\) and the remaining term is \(-V_m/z\).
Thus the counterclockwise integral in (7) has exactly the claimed sign and multiplicity, including coincidences.

For \(|z-z_0|\le u/8\) the lower bound \(1-|z|\ge(7/8-u/2)u>4u/5\) uses \(u<0.087\).
Also \(|z|\ge1-9u/8>1/2\) and \(1-|z|^2\le9u/4\).
The entire closed disk excludes zero and every negative point since the latter has radial distance from the unit circle at most \(u/p\).
Hence every admissible radius encloses at least the positive central occurrence with no possible negative cancellation.

With \(d_j=\|\theta_j-\theta_0\|\), \(u+u_j\le2u<0.174\) gives \(1-e^{-u-u_j}\ge(1-u)(u+u_j)>0.9u\).
The other squared term at the center is at least \(16e^{-2u}d_j^2\), valid up to \(d_j=1/2\).
Moving by \(u/8\) leaves a denominator at least \((0.9-1/8)\sqrt{u^2+d_j^2}\), exceeding the stated \(3/4\) factor.
The sum of deficits \(1-|b_j|^2\) is at most \(8\Lambda\) since \((9/4)2/(3/4)^2=8\).

* If \(|a_j-z_0|\ge u/4\), then \(|z-a_j|\ge u/8\) and \(|1-\bar a_j z|\le1-|z|^2+|z-a_j|\le19|z-a_j|\).
  Applying \(\log y\le y-1\) at \(y=|b_j|^{-2}\) gives total far loss at most \(8\cdot19^2\Lambda/2=1444\Lambda\).
* Otherwise \(u_j\ge1-|a_j|\ge(3/4-u/2)u>0.7u\) and \(|a_j-z_0|\ge4e^{-u}d_j\) gives \(d_j\le u/4\).
  The contribution to \(\Lambda\) is at least \(0.7/(1+1/16)>1/2\).
  There are at most \(2\Lambda\) such labels.
  On the circle of radius \(tu\), the denominator is at most \((9/4+1/8+1/4)u<3u\) and the numerator at least \(u|t-s'_j|\).
  The mean of \(\log(3/|t-s'_j|)\) over an interval of length \(1/16\) is largest for the centered singularity, where integration gives \(1+\log96<6\).
  The sum of these nonnegative majorants has mean at most \(12\Lambda\).
  A set of at least half the interval gives loss at most \(24\Lambda\), so all finitely many forbidden radii can also be excluded.

The resulting bound \(1468\Lambda<1500\Lambda\) holds simultaneously around the chosen circle since the near majorants depend only on its radius.
In line 184 I read “there” as the selected interior circle.
The unit circle is the integration path for Cauchy's formula.
Indeed for \(G=B_SW\) its uniformly convergent Taylor series gives \(G(z)=\int G(\zeta)/(1-z\bar\zeta)\,d\nu(\zeta)\) at each interior \(z\).
The bound is \(\|G\|_1/(1-|z|)\le5\|G\|_1/(4u)\) on the selected circle.
No pointwise boundary estimate follows or is needed.
The length is at most \(2\pi u/8\) and \(|z|^{m-1}\le2e^{-4mu/5}\).
In (7) the length cancels the \(1/u\) loss, proving (6) with an absolute constant and the linear factor \(1+C_1\) outside the exponential.

### Horizon, both criteria and the finite test (lines 34–83 and 189–223)

There is a finite nonempty set of maximal labels, so the minimum exists and
\[
 1\le\Lambda\le M/u=(1+1/p)k,\qquad
 D=\log(2/g)+\Lambda\longrightarrow\infty .
\]
The lower bound counts the center once.
All quantities in (3) are determined before any choice of corrections.
Eventually \(KD/u\le m_*\le(K+1)D/u\).
In particular \(H=2m_*\) has \(\lfloor H/2\rfloor=m_*\) and \(m_*u\ge KD\ge2\log p\).

Failure of the first divergence in (4) under \(J_H=o(p)\) gives a bounded subsequence of infima.
Choosing products within one of each infimum gives a common finite norm bound, so v136 (3) yields one \(C_1\) for the full \(W_{m_*}(r)\) eventually.
Since \(\log((K+1)D)\le D\) eventually, \(\log(pm_*)\le2D\).
The right side of (6) is then at most
\[
 C_2(1+C_1)\exp\big((2+1500-4\cdot4096/5)D\big)
       =C_2(1+C_1)e^{-8874D/5}\longrightarrow0 .
\]
This contradicts the positive count for every such subsequence.
The local conclusion uses no restriction on \(\log(1/g)\).

Under \(\log(1/g)=O(p)\), we have \(\log(1/u)=O(p)\) and \(D\le\log(2/g)+M_0/u\), so \(\log H\le\log(2(K+1))+\log D+\log(1/u)=O(p)\).
On a bounded subsequence of \(\mathcal D_p/p\) choose products with \(m(U-V)\le\mathcal D_p+1\).
Then (5) at \(m_*\) bounds \(W_H(X)\), contrary to the first line of (4).
Neither infimum needs to be attained and the choices for the two tests can differ.

The exact threshold for \(J_H\) is \(\log p/(20m_*)\ge r_*\).
Thus the replacement in (4) is a sufficient larger count, with no equality of counts required.
Divergence along all sequences satisfying the small-count hypothesis is equivalent to positive lower limit of \(J_H/p\) on every bounded-cost subsequence with the respective logarithmic hypothesis.
Indeed a zero lower limit gives a further subsequence tending to zero, and failure of divergence under the small-count hypothesis gives a bounded-cost subsequence.
At least \(J_H/2\) original labels then have \(\log|\beta|\ge r_*/p\), since each supplies at most two counted occurrences and both depths are at most \(p\log|\beta|\).

Counting depths before any cancellation gives
\[
 J_H\le \frac{10MH}{\log p}
 \le \frac{20(K+1)(1+1/p)k}{\log p}
       \big(\log(2/g)+(1+1/p)k\big).
\]
Under (1) this is \(O(k+k^2/\log p)=o(p)\), and the logarithmic hypothesis of the determinant test holds.
For (2), failure of the lower bound gives a subsequence with \(k/\sqrt{p\log p}\to0\).
There \(1/g=k/\mu\le pk/c_0\) restores the logarithmic hypothesis of (1), contradicting bounded normalized cost.
Then \(g\le M_0/((p+1)k)\) gives \(g\ll(p^3\log p)^{-1/2}\).
If the original exterior count is \(o(p)\), twice it bounds \(J_H\) at every horizon, giving both assertions after (2).

Finally put \(V'=2d/p+\deg A+\deg B>0\).
Before projection each of the two reflected power lists has \(d\) terms of absolute weight \(1/p\), and each correction root contributes weight one in a sum of \(\lambda^n/n\) with \(|\lambda|\le1\).
Projection at most doubles \(V'\).
For \(T=\lceil cV'\rceil\), [v116 (8)](../../claims/Yin_C_G0917_v116.md#cutoff) gives
\[
 W_H(X)\le W_\infty(X)\ll W_T(X)+2V'/T\le W_T(X)+2/c .
\]
Indeed [v106](../../claims/Yin_C_G0917_v106.md#application) sums the tail kernel costs \(O(1/(2^lT))\) for \(l\ge0\), including boundary bases by rotation.
The low part at \(m>T\) uses the measure at \(T\) times the smooth cutoff and \(T/m\).
Thus a bounded subsequence at the correction-dependent test would contradict the original local divergence for any fixed \(c>0\).
This does not require comparing \(T\) with \(H\) or taking one correction-independent degree cutoff.

### Source completeness and limits

I found adequate source identification and applicability at the scopes used.
I used [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for total logarithmic measure, probability normalization and integrable boundary zeros.
The normalized height issue in Den09 does not enter.
The phase-independent derivative agrees with [GMR18 v2, §7, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001), the probability kernel with [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) and the oriented count with [Sha23, Theorem 7.43, p. 81](../literature/Sha23/Yin_U001.md#sha23-u001).

For the radial input I used [v20](../../claims/Yin_C_G0917_v20.md#ahlfors) and the primary inspection in [R1543](Yin_R_G1543_v1.md#finding) of Ahlfors, *Zur Theorie der Überlagerungsflächen*, Acta Math. 65 (1935), §21 (B₁), p. 181 and §26, pp. 188–189.
After cancellation the nonconstant quotient is meromorphic past each closed disk, with finite fibers and finite spherical boundary length.
Area counts multiplicity with normalization \(1/(4\pi)\) on the unit sphere, and the count includes each distinct interior preimage of the three values once.
The length estimate \(L(r)^2\le8\pi^2rS'(r)\) and integration of \(S'(r)/(S(r)-n)^2\) when the area exceeds the enlarged count \(n\) give the required additive constant for fixed enlargement.
I rely on [R1514](Yin_R_G1514_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding) for the unchanged cylinder and variable-radius proofs and [R1545](Yin_R_G1545_v1.md#finding) for the reflection estimates.

The pre-assessment proofs of v20, v25, v26, v40, v105, v106 and v116 match the respective reviewed digests in R1514, R1544, R1545, R1562, R1689, [R1690](Yin_R_G1690_v1.md#finding) and [R1705](Yin_R_G1705_v1.md#finding).
The v110 proof through line 211 matches the clarified digest in [R1693](Yin_R_G1693_v1.md#finding).
I checked the current v111 identity directly, as the earlier-mass qualification at line 53 concerns a different argument.
For the recursion, coordinates and contour I checked the current passages against [R1522](Yin_R_G1522_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1557](Yin_R_G1557_v1.md#finding) at those uses.
The present \(\Lambda\) counts all labels and only the retained factors enter \(B_S\).
I used earlier source inspections at their recorded depths without a fresh audit of the external originals or proof-assistant verification.

The argument gives no general reason for \(J_H=o(p)\) on shrinking families and (5) retains the loss \(\log H/p\) when it is unbounded.
No prior bound on occupied Euler indices or degree normalization enters the two criteria.
This finding gives no verdict on later versions and no completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v137 statement](../../claims/Yin_C_G0917_v137.md#statement) | Entire input class, full powers, growing prime, normalization, all independent products, (1)–(2) and both exterior-count consequences. |
| [Finding](#finding) | [v137 cutoff](../../claims/Yin_C_G0917_v137.md#cutoff) | Every definition in (3), minimization, signed depths, projected list, both implications (4), replacement threshold, subsequences and original labels. |
| [Finding](#finding) | [v137 arithmetic](../../claims/Yin_C_G0917_v137.md#arithmetic) | Both coefficient identities, signs, integrality, projection, radial rows at every order, source use, reflection and (5). |
| [Finding](#finding) | [v137 contour](../../claims/Yin_C_G0917_v137.md#contour) | Whole proof of (6)–(7), shallow subtraction, analytic norm, residues, geometry, all numerical constants and one radius avoiding all labels. |
| [Finding](#finding) | [v137 consequences](../../claims/Yin_C_G0917_v137.md#consequences) | Complete deductions through line 223, v136 at half the horizon, constants, infima, logarithmic hypotheses, finite degree test and limits. |
| [Finding](#finding) | [v136 finite estimate](../../claims/Yin_C_G0917_v136.md#statement) | Data, multiplicities, signs, depth and all hypotheses of (3) for the full norm at half the horizon. |
| [Finding](#finding) | [v136 multipliers](../../claims/Yin_C_G0917_v136.md#multipliers) | Poisson interpolation, exponent one half in (4), pole removal and rotated prefix bounds. |
| [Finding](#finding) | [v136 crossings](../../claims/Yin_C_G0917_v136.md#crossings) | Column bound, Fejér correction, inverse dilation, independence of the first bound and separation in (7). |
| [Finding](#finding) | [v136 recovery](../../claims/Yin_C_G0917_v136.md#recovery) | Uniform division in (8), support of the missing terms and original signs for (9). |
| [Finding](#finding) | [v136 translation](../../claims/Yin_C_G0917_v136.md#translation) | Both scales, one possible deleted order, common integer data, degree and pole mass. |
| [Finding](#finding) | [v136 conclusion](../../claims/Yin_C_G0917_v136.md#finish) | Pole rectangles, transfer quantifiers, octave contradiction and recovery at every required prefix. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed coordinates after cancellation, constant-one convention and positive Fourier coefficients. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal exponents for constant-one series only. |
| [Finding](#finding) | [v111 comparison](../../claims/Yin_C_G0917_v111.md#statement) | Scope of (3) at the first prime power only. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Divisor calculation (7) for the uncorrected full lists with both parameters equal to the prime. |
| [Finding](#finding) | [v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | Deletion on multiples and prescribed zeros. |
| [Finding](#finding) | [v116 integral list](../../claims/Yin_C_G0917_v116.md#pole) | Projected identity (4) only, with the independent correction difference killed by projection. |
| [Finding](#finding) | [v116 tail](../../claims/Yin_C_G0917_v116.md#cutoff) | General inequality (8) with the actual term weights. |
| [Finding](#finding) | [v24 height](../../claims/Yin_C_G0917_v24.md#statement) | Definition of the radial mean and normalization. |
| [Finding](#finding) | [v25 rows](../../claims/Yin_C_G0917_v25.md#targets) | Upper estimate (19) and its consequence at arbitrary endpoint, zero form and high-order case only. |
| [Finding](#finding) | [v20 three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | Ahlfors disk hypotheses, normalization and (6)–(7). |
| [Finding](#finding) | [v20 radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | Equations (10)–(12) with zero determinant-count coefficient. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | Jensen weights and return from the auxiliary substitution. |
| [Finding](#finding) | [v20 averages](../../claims/Yin_C_G0917_v20.md#averaging) | Disk weights for area and row counts. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Variable radius, exceptional fraction and absorbable logarithm. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4) for arbitrary distinct constant-one integral polynomials through twice the endpoint. |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences for a continuous compactly supported symbol with derivative of bounded variation. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures, weights and positive frequencies. |
| [Finding](#finding) | [v105 extensions](../../claims/Yin_C_G0917_v105.md#bands) | Formula (3), dyadic analytic extension and cutoff costs. |
| [Finding](#finding) | [v105 integer estimate](../../claims/Yin_C_G0917_v105.md#statement) | Forward implication (2) on the shortened prefix in v136. |
| [Finding](#finding) | [v110 angular input](../../claims/Yin_C_G0917_v110.md#angle) | Derivative hypothesis and (5) at one prime in v136. |
| [Finding](#finding) | [v110 iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Both starting signs and pullbacks for powers of the same prime. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Conditions of (1)–(4) in v136, including the permitted witness change and uniform bound. |
| [Finding](#finding) | [v106 residues](../../claims/Yin_C_G0917_v106.md#angles) | Derivative interpolant and oriented integral for signed occurrences only. |
| [Finding](#finding) | [v34 circle](../../claims/Yin_C_G0917_v34.md#contour) | Near and far factor method with all constants checked anew for v137. |
| [Finding](#finding) | [v106 smooth tail](../../claims/Yin_C_G0917_v106.md#application) | Smooth high and low parts for general finite reflected sums. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and one-variable root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen identity and integrable boundary zeros. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary logarithmic derivative and multiplicities. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability kernel and harmonic reproduction. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#sha23-u001) | Positive orientation and zero orders in the argument principle. |
