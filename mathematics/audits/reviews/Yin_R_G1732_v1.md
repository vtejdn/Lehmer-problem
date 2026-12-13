---
author: Yin
---

# Independent review of recovery at multiples of a prime in C0917 v136

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of both terms of (3) under the exact hypotheses of [v136](../../claims/Yin_C_G0917_v136.md#statement).**
I found no mathematical gap or unresolved necessary premise.
The argument through (7) also holds without the small-count assumption, conditional on the specified divergence of octave mass.
This finding makes no Claim or Task decision.

At 2026-12-13T11:08 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed assignment and checking scope without proposer discussion, defense or a prior verdict.
I inspected the entire working candidate `mathematics/claims/Yin_C_G0917_v136.md`, lines 1–292, 16,432 bytes, SHA-256 `C09F174EA02CA5CDF9B5A85A99474C59DCE025A80BA7726B33B2FAB8284E2A19`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately from that base.
I read the statement, proof and necessary mathematical arguments and formed my findings before consulting the earlier project findings identified below.
I checked the new deductions throughout and used prior coverage only for the indicated earlier results and source inspections.

### Data and finite horizons

Write \(a_j=1/\gamma_j=e^{-u_j+2\pi\mathrm i\theta_j}\).
All depths are positive, each original occurrence contributes \((p+1)\log|\beta|\), and conjugation preserves the signs and every depth cutoff.
Thus the Taylor data for \(r\) are real even when powers coincide.
All counts and depth bounds here are before cancellation.
In (2) the subtracted term \(D_pJe/p\) removes exactly the divisors \(l\) divisible by \(p\), with weight \(1/l\).
At \(p\mid n\) every surviving \(n/l\) is still divisible by \(p\), so \(Y=R_pY\).
The diagonal weight is one.
Only the divisor and projection conventions are needed from v111 and v116.
The small-depth comparison with v116 is accurate since its doubled depth for one projection tends to zero there.

The measures in [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure) prescribe only the positive frequencies through their own integer endpoint, including the zeros at deleted indices here.
One may use near-minimizers separately, with zero polynomial when the norm is zero since \(m=n\) bounds \(|X_n|\).
Even the minimum exists since the unit ball of attainable data at \(m\) is the compact convex hull of \(\lambda(z^{-1},\ldots,z^{-m})\) for \(|z|=|\lambda|=1\), by polar decomposition and finite convex combinations.
In [v105 (3)](../../claims/Yin_C_G0917_v105.md#bands) the smooth positive-frequency partition at \(m2^{-k}\) uses the measure at \(t_k=\lfloor m2^{-k}\rfloor\ge1\).
Each factor \(t_k/m\) restores \(n/m\), the symbols telescope to one through \(m\), and \(\sum_k t_k/m\le2\).
Only the top piece can require free coefficients above \(m\).
The uniformly bounded kernel norms therefore give \(\|X_m\|_1\le c_X C\) with an absolute constant, zero mean and real coefficients by conjugate averaging.
No extension of the input past \(H\) is used.

### Clearing the rotated products

Expansion of \(-\partial D_j^*/D_j^*\) gives \(\gamma_j^n-\bar\gamma_j^{-n}\) at \(n>0\) and zero at zero.
On the circle the logarithmic derivative \(\partial D_j^*/D_j^*\) equals the positive kernel \((1-|a_j|^2)/|z-a_j|^2\), of mean one.
The product \(D\) has constant one and boundary modulus \(e^{s_m}\) for \(s_m=\sum_{S_m}u_j\).
It clears the logarithmic derivatives even at repeated points, where adding simple principal parts can only leave a simple pole or cancel it.

For an omitted occurrence the unweighted data are
\[
 \frac{\epsilon_j}{p}e^{-2\pi\mathrm i n\theta_j}
             \int_0^{u_j}(e^{nv}+e^{-nv})\,dv .
\]
For \(1\le n\le m\), the integrand is \(e^{mv}(e^{-v|n-m|}+e^{-v|n+m|})\).
The two modulated Poisson probabilities, translated by \(\theta_j\), cost at most \(2u_je^{mu_j}/p\) after integration and weighting.
The sampled cutoff of \(t_+\) has kernel norm at most an absolute \(c_R\) since the sum of absolute second differences is \(O(1/m)\), giving the integrable majorant \(O(\min(m,1/(m\|x\|^2)))\).
Thus an analytic polynomial with real coefficients for the omitted terms costs at most \(2c_R M_0p^{\alpha-1}\) at cutoff \(\alpha\log p\), including \(\alpha=1/10,1/2\).
This estimate sums depths even for arbitrarily many shallow occurrences.

With the original cutoff put \(G_*=\sup_{m\le H}\|DG\|_{H^1}\), using the respective \(D,G\) at each \(m\).
Holomorphy past the closed disk after clearing and Poisson averaging give
\[
 G_*\le e^{M_0}\left(\frac{10M_0}{p\log p}+2c_RM_0p^{-9/10}\right),
 \qquad
 \|P_{\omega,m}\|_{H^1}\le
  2e^{2M_0} c_X C+2e^{M_0}G_* .
\]
Indeed each copy of \(G\) pairs with its own clearing factor.
The Taylor data of \(X_m+G\) through \(m\) are those of \(Y\) plus the missing part of \(r\), all weighted by \(n/m\).
The latter part disappears under \(1-\omega^n\).
This proves (4)–(5), including \(\omega=1\), without imposing symmetry on a rotated list.

### The two crossings and the projected estimate

Use the proposed divergent subsequence.
For real \(T\ge1\), \(I_T=I_{\lfloor T\rfloor}\), so each fixed integer \(B\ge1\) gives \(N_B\le\lfloor\sigma H\rfloor\) eventually.
A column from \(i\le T\) has squared norm on \(I_T\) at most \(4i/T\) by the tail sum of \(l^{-2}\), including \(T/(2i)<1\).
Removing harmonics preserves this estimate.
For octave bound \(A\), summing over \(i\in I_{2^{-k}T}\) costs at most \(2A\sum_{k\ge0}2^{-k/2}\).
Summing squared norms on the successive output octaves through \(m\) then costs the factor \(\sum_{k\ge0}4^{-k}=4/3\).
Thus the weighted prefix of \(Y\) has quadratic norm at most \(c_Y A\), and rotation differences cost at most twice this, with \(c_Y\) absolute.

At \(m=N_B\) the list with \(e_m\) removed has octave bound \(B\) since any part below \(m\) of an octave ending at or above \(m\) lies in \(I_{m-1}\) when \(m>1\).
At \(m=1\) there is no earlier part.
Consequently \(e_m\ne0\) and \(p\nmid m\).
As \(B_{\omega,m}(0)=1\), the order \(m\) term from this entry in (5) is precisely \((1-\omega^m)e_m\).
The remaining contribution has modulus at most \(2e^{2M_0}c_Y B\) by the quadratic norm estimate.
The coefficient of \(P_{\omega,m}\) is bounded by its integral norm.
Averaging over all \(p\) rotations leaves \(e_m\) from the new term, proving its bound and then (6) by adding back at most \(2|e_m|\).
Averaging \(Y_{\omega,m}\) recovers the weighted \(Y\) since \(Y=R_pY\).

For \(B_{\omega,m}=B'\) and \(b_m=2s_m\), differentiation and circle orthogonality give
\[
  \sum_{j\ge1}j|[z^j]B'|^2
  =\int \overline{B'}\,\partial B'\,d\nu
  =e^{2b_m}2J_m
\]
with \(d\nu\) probability arclength.
The degree counts both copies even for repeated zeros.
The Fejér kernel has mass one and is nonnegative, and the squared error multiplier is \(\min(1,j/(d+1))^2\le j/(d+1)\).
This gives both bounds at lines 126–127.
The corrected density is exactly
\[
 Y_{\omega,m}+e^{-2b_m}\overline{Q_d}
                       (P_{\omega,m}-B'Y_{\omega,m}) .
\]
The error starts at frequency at least \(m+1-d\).
In the original two-term expression the first term costs at most \(e^{-b_m}\|P_{\omega,m}\|_1\) and the second at most \(\sqrt{2J_m/(d+1)}\,\|Y_{\omega,m}\|_2\).
Negative frequencies are allowed.
For \(d=d_m=2\lceil(1+B)^2\rceil J_m\) the latter cost is bounded independently of \(B\), also for \(J_m=d_m=0\).
The inequality \(d_m/m\le20M_0\lceil(1+B)^2\rceil/\log p\) gives \(d_m\le m/2\) simultaneously for every \(m\) eventually for fixed \(B\).

Set \(q=N_B-d_{N_B}\).
For each \(1\le t\le q\), \(m=\min(2t,N_B)\) gives \(t\le m-d_m\) by the half bound in the first case and the definition of \(q\) in the second.
Average the densities and multiply by \(m/t\le2\).
This controls **every** test for \(W_q(Y)\) by a single constant \(C_Y(C,M_0)\), with no dependence on \(B\).
For any list \(y\) through \(q\), let \(m\le q\) and \(k=\lfloor m/p\rfloor\).
If \(k>0\), the uniform lift of its measure at \(k\) to the \(p\)-th roots kills the frequencies indivisible by \(p\) and gives \((j/k)y_j\) at \(1\le pj\le m\).
Multiplication by \(pk/m\le1\) gives the desired \(pj/m\) weight.
For \(k=0\) use zero.
Thus \(D_p\) contracts \(W_q\), and \(K_p^{-1}=\sum_{l\ge0}p^{-l}D_p^l\) is finite on this prefix with norm at most \(p/(p-1)\le2\).
It follows that \(W_q(Je)\le2C_Y\) on the shortened signed integer list.
The forward implication of [v105 (2)](../../claims/Yin_C_G0917_v105.md#statement) now gives one integer \(K_0\ge1\) depending only on \(C,M_0\).
There is no assertion of a common measure or of bounded total mass over all octaves.

For \(B>K_0\), \(q<N=N_{K_0}\le N_B\).
Hence \(J_{N_B}\ge1\), \(N_B-N<d_{N_B}\) and \(N_B/N\to1\).
Using \(N_B\le2N\) eventually bounds the separation by \(2\lceil(1+B)^2\rceil\min(J_H,20M_0D_0)\).
The part of \(I_{N_B}\) below \(N\) has mass at most \(K_0\) by restriction as above.
This proves the strict excess in (7), even if \(N=N_B\).
For \(M_0=0\) a positive count is impossible.
Otherwise \(N_B/\log p\ge1/(10M_0)>1\) since \((\log 2)/8<1/10\).
Thus \(D_0=N/\log p\ge1\) eventually, \(N\to\infty\), and \((H-N)/D_0\ge(\sigma^{-1}-1)\log p\to\infty\).
Nothing through this step requires \(J_H=o(p)\).

### Division and the angular test

For the single product \(D\) the angular speed of its argument is a sum of \(J_m\) positive Poisson kernels.
Its total variation as a complex function of one turn is \(2\pi e^{s_m}J_m\).
For a rotated grid, subtract the mean on each following arc from the initial value and average.
The sum of the arc variations is the total variation and the mean of \(D\) is \(D(0)=1\).
Consequently on the closed disk
\[
  \|\Pi D-1\|_\infty\le 2\pi e^{M_0} J_H/p\le 1/2
\]
eventually, by the boundary estimate and maximum modulus.
This is uniform in \(m\), including empty products.
The inverse has norm at most two and is holomorphic on a neighborhood of the closed disk for each input.

Conjugate averaging and \(I-\Pi\) preserve the prescribed weighted \(R_pr\) and cost at most a factor two together.
Write \(V\) for the resulting polynomial.
The numerator in (8) averages the already holomorphic \(DG-DV\).
In particular
\[
      \|T_m\|_{H^1}\le2(G_*+e^{M_0}\|V\|_1).
\]
Both functions in the quotient are invariant under the rotations and have real Taylor coefficients.
The numerator has zero constant.
In the ring of Taylor germs modulo \(z^{m+1}\), \(G-V\) has support on the multiples of \(p\).
Each rotation therefore fixes it in that ring, giving exactly \(\Pi[D(G-V)]\equiv(\Pi D)(G-V)\).
Division shows that \(V+T_m\) has the full data, including all deleted orders.
The argument uses no multiplicativity of \(\Pi\) on general products and no division by the original \(D\).
Truncation to a polynomial where needed costs at most one by uniform Taylor convergence for the individual input.
No common radius of continuation or bound on the truncation degree enters.

At \(m=N\), (6) with \(B=K_0\) and the polynomial for \(X\) give the required \(V\) by subtraction.
Removing the terms with \(Nu_j<(\log p)/2\) from the full interpolant costs at most \(2c_RM_0/\sqrt p\).
The resulting zero-constant polynomial prescribes exactly \((n/N)r_{S,n}\) for the set in [v110 (5)](../../claims/Yin_C_G0917_v110.md#angle).
Here \(b=p\ge3\) eventually, the prime budget holds with equality for \(\{p\}\) and \(A_0=1\), and each negative occurrence has the required positive image.
This uses the original signs, including at coincidences.

I checked the angular bound at this derivative hypothesis.
In the [contour argument](../../claims/Yin_C_G0917_v34.md#contour) the measure defining the maximal function has bounded mass from the cleared analytic function and the sum of depths of the retained points.
At maximal density at most \(D'\), only \(O(D')\) retained points are near the center at depth \(u_j\).
The other factors cost \(O(D')\) in negative log modulus by the Poisson estimate.
Averaging the logarithmic singularities of the near factors over relative radii in \([\rho,2\rho]\) costs \(O(D'\log(2/\rho))\).
The radius can avoid the finitely many forbidden circles.
The counterclockwise integral of \(z^{N-1}W\) in v110 times \(-pN/(2\pi\mathrm i)\) counts the signed enclosed retained labels, since the polynomial term divided by \(z\) is holomorphic there.
Thus cancellations and repeated points still give an integer.

In the [iteration](../../claims/Yin_C_G0917_v110.md#iteration), the only products are \(p^k\).
The union of exceptional pullbacks costs \(O(L^{-1}\sum_{k\ge0}(1+k)p^{-k})=O(1/L)\), sufficient for (9).
With \(\eta=\varepsilon/(1+\varepsilon)\) and \(y=Nu_j\ge L\), one has \(\log p-y\le-\eta y\).
At step \(k\), \(p^k L\le2y\), so the two exponent losses in v110 (6) are each at most \(\eta y/8\) with the choices there.
The bound \(O(y^2e^{-3\eta y/4})<1\) forces a negative neighbor of any positive center.
Passing to its power increases depth by at least \(3/2\), and an initially negative center passes directly to its positive image.
The product of inverse relative depth factors is at most two, keeping the aperture ratio plus one at most \(2(1+b')\).
Unbounded growth is impossible for a fixed input.
Thus (9) holds uniformly in the lower threshold without an upper depth cutoff or a factor for the number of starting labels.

### The translated coefficients and witnesses

If \(J_H\ge cD_0\) eventually on the chosen subsequence for some \(c>0\), then \(D_*=D_0\le J_H/c=o(p)\).
Otherwise a further subsequence has \(1\le D_*=J_H=o(D_0)\), also \(o(p)\).
In both cases (7) gives \(N_B-N=O_{B,M_0}(D_*)\) for each fixed \(B>K_0\).
For \(q_*=\min(p,N,H-N)\) one has \(q_*/D_*\to\infty\), even for bounded \(D_*\).
Taking the floor of \(\sqrt{q_*D_*}\) leaves \(h/D_*\to\infty\) and \(h/q_*\to0\).
Thus \(m=N+h-1\le H\), \(m<2N\) and \(h<p\) eventually.

The truncated list below \(N\) has octave bound \(K_0\) at all endpoints by the preceding restriction argument.
Its weighted polynomial through \(m\) with divisor \(N\) costs at most \((m/N)c_YK_0\) in quadratic norm.
The same rescaling of \(X_m\) gives \(\|V_0\|_1\le(m/N)(c_X C+c_Y K_0)\) after subtraction.
For fixed \(1/2\le\alpha<1\) the omitted part of \(G_\alpha\) costs at most
\[
  2c_R(m/N)M_0 p^{\alpha m/N-1}=o(1),
\]
since eventually \(\alpha m/N-1\le-(1-\alpha)/2\).
This needs no uniformity as \(\alpha\uparrow1\).

Keep the same analytic \(T_N\) from (8) throughout.
For \(1\le n\le m\) the coefficient before adding \(E\) and shifting is
\[
 [z^n](V_0+G_\alpha-T_N)=
 \frac nN\left(\mathbf1_{n\ge N} e_n+\mathbf1_{p\mid n}r_n\right)
       -[z^n]T_N .
\]
Indeed \(Y-Y^{<N}\) has only the diagonal contributions in this range since \(2N>m\).
The constant is zero and the lower orders cancel through \(N-1\) by (8).
At \(N\) the value is \(e_N\ne0\) since \(p\nmid N\).
Above \(N\) the coefficient of \(T_N\) is zero at all retained indices.
There is at most one deleted index \(n_0\) in the translated interval, possibly \(m\).
Its unweighted value \(a=r_{n_0}-(N/n_0)[z^{n_0}]T_N\) is real and independent of \(\alpha\).
Fix either nearest integer \(b\) in a tie.
Adding \((n_0/N)(b-a)z^{n_0}\) changes the coefficient to \((n_0/N)b\) and costs at most \(m/(2N)<1\) even if \(|b|\) is large.
With no such index it costs zero.
It replaces a zero of the original integer list, so no absolute mass can be lost.

Division by \(z^N\) is removable at zero and preserves the boundary norm.
The coefficient at \(0\le j<h\) is \((1+j/N)e'_{N+j}\).
This gives a single integral \(K\) with nonzero constant for every witness.
The conjugation-invariant cutoff, real extension polynomials and fixed real correction give real Taylor coefficients for \(F,B_\alpha,A_\alpha\).
The product \(B_\alpha\) has unit boundary modulus and \(B_\alpha(0)\ge e^{-M_0}\).
Only the retained logarithmic derivatives can give poles in the disk.
Their actual pole mass, counted by order, is at most \(M_0<(\log 2)/8\).
For the holomorphic \(A_\alpha\), its Hardy norm is bounded by the costs of \(V_0,T_N,E\), the omitted polynomial and \(|S|/(pN)\le M_0/(p\alpha\log p)\).
The original choice \(\alpha=1/2\) uses at most \(\min(J_H,2M_0D_0)\) zeros, hence at most \(\max(1,2M_0)D_*\) in either case.

### Pole probabilities and the uniform conclusion

For [v40 (1)–(4)](../../claims/Yin_C_G0917_v40.md#statement) take \((D_i,m_i,N_i)=(D_*,h,N)\).
At a pole with \(s=v+\mathrm it\) one has \(v=Ru_j\) and \(\theta/(2\pi)-\theta_j\equiv t/(2\pi R)\pmod 1\).
Thus any compact set in the open right half-plane fits in a rectangle as at lines 271–275 and the probability is bounded by the arc length with aperture \(T/(2\pi v_-)\), enlarged if needed.
For any \(1\le R=o(D_*)\) on any subsequence,
\[
 \frac{v_-N/R}{\log p}=v_-D_0/R\longrightarrow\infty .
\]
This verifies the smaller-scale condition, vacuous on bounded scales.
For \(D_*=o(D_0)\) the same estimate includes \(R=D_*\).
At \(D_*=D_0\), rectangles with \(v_->1\) use \(L=v_-\log p\) in (9).
For \(v_+<1\) a fixed \(\max(1/2,v_+)<\alpha<1\) forces \(v\ge\alpha>v_+\) at every possible pole.
Only this last rectangle test changes witnesses.
It preserves \(K,h,N\), and the degree, mass and integral bounds required of the original witnesses hold on those originals.
At the terminal scale no exclusion on the line \(v=1\) is needed.

Let \(H_A\) bound the original \(\|A_{1/2}\|_{H^1}\) on the eventual tail.
All its costs were fixed using \(K_0,C,M_0\) before choosing the later \(B\).
By v40 (9) one can use \(L_*=2(1+H_A)\exp(26H_A)\) in (4) there.
Fix an integer \(B>K_0+L_*\), then \(C_2\ge1\) strictly larger than the separation constant for that \(B\).
Eventually \(N_B-N<C_2D_*<h\).
The bound of v40 includes every integer \(j<C_2D_*\), also at nonintegral endpoints.
The absolute mass of \(K\) there is at least the mass on \([N,N_B]\), strictly greater than \(B-K_0\) by (7).
This contradiction uses a single \(L_*\) for every fixed \(C_2\), with onset allowed to depend on \(C_2\).

With the octave bound established, for each \(m\le\lfloor\sigma H\rfloor\) the column estimate now bounds the unrotated weighted \(Y\) directly.
Subtracting \(X_m\), applying \(I-\Pi\) and using (8) gives a bounded analytic density for the full weighted \(r\) at that \(m\).
This does not require the two crossings to exist.
Thus an unbounded sum in (3) would force unbounded octave mass and hence the excluded subsequence.
If the limsups were unbounded across sequences at fixed \(C,M_0,\sigma\), one could choose for each \(i\) an input with \(p\ge i,\ J_H/p\le1/i\) and sum exceeding \(i\).
The resulting sequence is impossible.
This gives a uniform eventual bound with no uniform starting index asserted for unspecified rates.
The proof includes \(H<p\), bounded horizons, the empty list and \(\sigma=1/2\).
When \(\lfloor\sigma H\rfloor=0\) both terms are zero.
Negative \(C\) or \(M_0\) gives no admissible input.

### Check at the count boundary

For the limitation at line 291, take \(0<c<M_0\), odd \(p\), \(e=0\) and
\[
 \beta_k=\exp(c/p^2+2\pi\mathrm i k/p^2),\qquad |k|\le(p-1)/2,\quad k\in\mathbb Z .
\]
Put \(n=p\lceil2\log p/c\rceil\) and \(H=\lceil n/\sigma\rceil\).
Then \(M=c(1+1/p)\le M_0\) eventually and \(J_n=J_H=p\).
Only the positive list is retained there.
It is a complete orbit under \(p\)-th roots of unity, so
\[
    \Pi D=D=\frac{1-e^c z^p}{1-e^{-c}z^p}
\]
has zeros in the disk.
The positive list vanishes on projection, and the negative list costs \(O(c/p^2)\) in \(W_H\) by the shallow calculation since \(Hc/p^2=o(1)\).
Projection costs at most two, so \(W_H(X)=o(1)\).
Yet \(n\le\lfloor\sigma H\rfloor\) and the positive contribution at \(n\) is \((e^{cn/p}-e^{-cn/p})/n\to\infty\), while the negative contribution tends to zero.
Since \(W_{\lfloor\sigma H\rfloor}(r)\ge |r_n|\) by the test at \(m=n\), the full norm can diverge if the count restriction is dropped.
At an observation index \(N'=n-1\), both \(N'/\log p\) and \(J_H\) are comparable to \(p\), so one cannot have both \(h/\min(J_H,N'/\log p)\to\infty\) and \(h/p\to0\).
This last check concerns the scale requirements only.
The example has no crossing and gives no failure of the octave bound alone.

### Dependency evidence and source completeness

I found adequate identification and support for the inputs at the scopes used.
The [v105 proof](../../claims/Yin_C_G0917_v105.md#decision-weighted-prefix-measures) through line 238, [v106](../../claims/Yin_C_G0917_v106.md#bounds) through line 360 and [v40](../../claims/Yin_C_G0917_v40.md#decision-uniform-derivative-transfer) through line 227 reproduce the reviewed digests in [R1689](Yin_R_G1689_v1.md#finding), [R1690](Yin_R_G1690_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding), respectively.
The [v110 body](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) through line 211 matches the clarified digest in [R1693](Yin_R_G1693_v1.md#finding).
The clarification at lines 196–197 is outside the angular argument covered by [R1692](Yin_R_G1692_v1.md#finding).
For v95, reversing only the links at lines 84 and 340 in memory reproduces the input of [R1648](Yin_R_G1648_v1.md#finding).
The actual modulation is in [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint).
I checked the elementary estimates of v95 and v106 directly in the projected setting.
Neither their final implications nor the two final interpolation implications in v110 are needed.

For v105 I checked the forward argument including its use of [v90](../../claims/Yin_C_G0917_v90.md#interior).
The one-sided block test uses only orders through the maximizing endpoint.
The earlier occupied octave allows \(2T\le H\), the two sieve errors tolerate the \(O_C(L^{10})\) witness count, and the enlarged band cost \(O_C(X^2\log(2L))\) still gives a logarithmic covering loss \(O_C(X^8\log^9(2L))=o(L)\) with \(X=L^{1/20}\) in that proof.
The divided progressions stay inside the positive interval and the last pairing uses a fixed band, giving the impossible \(X/\log L\ll_C\log(2L)\).
I rely on R1689 for the unchanged supporting estimates and source qualifications, including the local damping convention and [San20 v5](../literature/San20/Yin_U001.md#local-regularity), Propositions 7.1 and 8.1 with the covering and oscillation lemmas.
No common measure hypothesis of v90 enters.

For v40 I checked that the real normalization and [entropy collision](../../claims/Yin_C_G0147_v199.md#entropy) choose one pair before the scale multiple.
At the first disagreement \(j=O(D_*)\), [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) needs only orders below \(j\) since the differentiated denominator has zero constant.
The error through \(j\) costs \(O(j/N)\) in quadratic norm.
The binomial division fixes its regularizing parameter first, so that error still vanishes and the integer discrepancy cannot survive.
The resulting agreement extends to a length divided by \(D_*\) tending to infinity.
The [zero-weight conclusion](../../claims/Yin_C_G0917_v39.md#zero-face), [v37](../../claims/Yin_C_G0917_v37.md#statement) on the respective witnesses and [v36 assertion 2](../../claims/Yin_C_G0917_v36.md#statement) give the constant reduced denominator at the strict threshold.
I rely on R1562 for the underlying Laurent, analytic and arithmetic results at those interfaces.
After cancellation the [JKS24 v2 Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) integer-period bound gives \(\log((t+2)/2)\le26H_A\) for \(t\) nonzero integral terms, each bounded by \(H_A\).
This verifies the quoted \(L_*\) without assuming cancellation decreases coefficient length.

For the direct analytic inputs I checked the [GMR18 v2 derivative](../literature/GMR18/Yin_U001.md#gmr18-u001), §7 (7.2)–(7.4), the [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution), pp. 12–15, and the [Sha23 order convention](../literature/Sha23/Yin_U001.md#sha23-u001), Theorem 7.43, p. 81, against their recorded inspections.
The circle maximal estimate follows by the disjoint-arc argument in [v29](../../claims/Yin_C_G0917_v29.md#commutator).
I used established external inputs at their recorded statement and applicability scopes without a new audit of the originals or proof-assistant verification.
This review covers the fixed finite estimate only.
It gives no bound through the untrimmed endpoint, no global sum over octaves, no verdict on later versions and no resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0917_v136.md#statement) | Full statement (1)–(3), both terms, constants, data, depth, cutoffs, projections, multiplicities and finite or empty horizons. |
| [Finding](#finding) | [Rotated products](../../claims/Yin_C_G0917_v136.md#multipliers) | All of (4)–(5), shallow costs, analytic continuation, derivative, real data, both rotations and uniform norms. |
| [Finding](#finding) | [Two crossings](../../claims/Yin_C_G0917_v136.md#crossings) | Full derivation of (6)–(7) without a count restriction, corrected density, every prefix, dilation inverse, separation, excess and scale. |
| [Finding](#finding) | [Averaged division](../../claims/Yin_C_G0917_v136.md#recovery) | All of (8)–(9), variation, uniform inverse, congruence, polynomial truncation, recovery at the first crossing and angular hypotheses. |
| [Finding](#finding) | [Translated coefficients](../../claims/Yin_C_G0917_v136.md#translation) | Both scale choices, integer endpoints, previous columns, omitted terms, fixed quotient, exceptional coefficient, congruence, degree and pole mass. |
| [Finding](#finding) | [Pole tests and conclusion](../../claims/Yin_C_G0917_v136.md#finish) | Every pole scale, alternative witnesses, order of constants, contradiction, full norm, uniformity, count limitation and scope through line 292. |
| [Finding](#finding) | [v111 divisor conventions](../../claims/Yin_C_G0917_v111.md#identity) | Definitions of dilation, divisor sum and prime factor operator only. |
| [Finding](#finding) | [v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | Deletion of multiples including the prescribed zeros. |
| [Finding](#finding) | [v116 comparison](../../claims/Yin_C_G0917_v116.md#weighted) | Small-depth regime of the earlier rotation argument for comparison only. |
| [Finding](#finding) | [v105 local norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures and normalization in (1). |
| [Finding](#finding) | [v105 finite implication](../../claims/Yin_C_G0917_v105.md#statement) | Full forward bound (2) for the shortened signed integer list with bounded local norm of its divisor sum. |
| [Finding](#finding) | [v105 extensions](../../claims/Yin_C_G0917_v105.md#bands) | Analytic extension (3), real symmetrization, telescoping costs and band estimates supporting (2). |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Column estimates, octave summation and the earlier occupied octave. |
| [Finding](#finding) | [v105 prime cutoffs](../../claims/Yin_C_G0917_v105.md#sieves) | Error and witness bounds used in the forward implication. |
| [Finding](#finding) | [v105 larger band](../../claims/Yin_C_G0917_v105.md#larger-band) | Dependence of the finite-group estimates on the new norm. |
| [Finding](#finding) | [v105 contradiction](../../claims/Yin_C_G0917_v105.md#finish) | Use of the period, shifted progressions and fixed interval in (2). |
| [Finding](#finding) | [v95 interpolation](../../claims/Yin_C_G0917_v95.md#cutoff) | Modulated Poisson construction and logarithmic derivatives in (3)–(4) with empty additional list. |
| [Finding](#finding) | [v95 variation](../../claims/Yin_C_G0917_v95.md#smoothing) | Total variation of the finite product in the commutator calculation at line 173. |
| [Finding](#finding) | [v95 approximation](../../claims/Yin_C_G0917_v95.md#spacing) | Main product estimate (9) applied to two rotated copies with full multiplicities. |
| [Finding](#finding) | [v106 derivative](../../claims/Yin_C_G0917_v106.md#bounds) | Shallow cutoff and first crossing computations preceding (2)–(3). |
| [Finding](#finding) | [v106 density](../../claims/Yin_C_G0917_v106.md#removal) | Coefficient correction (4) and rescaling through each shortened horizon. |
| [Finding](#finding) | [v106 translation](../../claims/Yin_C_G0917_v106.md#transfer) | Truncated columns and omitted terms through a longer prefix with derivative divisor fixed at the earlier endpoint. |
| [Finding](#finding) | [v110 signed data](../../claims/Yin_C_G0917_v110.md#statement) | Original finite conjugation-invariant list with weights of magnitude one over the prime. |
| [Finding](#finding) | [v110 power condition](../../claims/Yin_C_G0917_v110.md#powers) | One-prime budget and existence of positive partners with no injectivity requirement. |
| [Finding](#finding) | [v110 angular estimate](../../claims/Yin_C_G0917_v110.md#angle) | Derivative polynomial hypothesis, (5)–(6), thresholds, integer count and constants. |
| [Finding](#finding) | [v110 iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Exceptional pullbacks and propagation for powers of one prime with both initial signs. |
| [Finding](#finding) | [v39 conventions](../../claims/Yin_C_G0917_v39.md#statement) | Hardy norm, compact pole tests on every subsequence and bounded scales. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Every hypothesis of (1)–(4), common integer data, degree, strict mass and replacement rule. |
| [Finding](#finding) | [v40 normalization](../../claims/Yin_C_G0917_v40.md#entropy) | Choice of one pair for all fixed multiples from real analytic data. |
| [Finding](#finding) | [v40 disagreement](../../claims/Yin_C_G0917_v40.md#error) | Use of the strictly earlier agreement in the derivative error. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Order of limits and preservation of the first discrepancy. |
| [Finding](#finding) | [v40 pole scale](../../claims/Yin_C_G0917_v40.md#limit) | Original numerator in (9), zero face, separate uses of original and alternative witnesses and denominator exclusion. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Uniform bound after cancellation for every fixed multiple, including a nonintegral endpoint. |
| [Finding](#finding) | [v39 finite horizon](../../claims/Yin_C_G0917_v39.md#finite) | Available orders and pole condition at the first discrepancy inside v40. |
| [Finding](#finding) | [v39 zero-weight part](../../claims/Yin_C_G0917_v39.md#zero-face) | Divisibility and initial unit at the original scale using only smaller-scale exclusion. |
| [Finding](#finding) | [v37 limiting argument](../../claims/Yin_C_G0917_v37.md#statement) | Separate hypotheses for the rectangle, pole mass and boundary integral assertions in v40. |
| [Finding](#finding) | [v36 denominator](../../claims/Yin_C_G0917_v36.md#statement) | Assertion 2 at the reduced integral pair, line restriction, integrability and strict logarithmic threshold. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Real coefficient energy and digit rounding used before exactness in v40. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bound on the common set of shifts and tail tolerance independent of support locations. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy comparison through existence of a pair of distinct inputs. |
| [Finding](#finding) | [v25 kernel estimate](../../claims/Yin_C_G0917_v25.md#interpolation) | Sampled positive part with continuous cutoff and derivative of bounded variation. |
| [Finding](#finding) | [v29 modulation](../../claims/Yin_C_G0917_v29.md#endpoint) | Identity (12) and costs through the upper endpoint. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Boundary Poisson identity with constant scaling. |
| [Finding](#finding) | [v29 Fejér error](../../claims/Yin_C_G0917_v29.md#spacing) | Differentiated Parseval and error inequality (17). |
| [Finding](#finding) | [v29 maximal function](../../claims/Yin_C_G0917_v29.md#commutator) | Weak bound for a positive circle measure by selection of disjoint arcs. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | Near and far factors, selection of a radius and bounds using only the retained atoms. |
| [Finding](#finding) | [v90 earlier octave](../../claims/Yin_C_G0917_v90.md#interior) | One-sided pairing used in the v105 forward argument. |
| [Finding](#finding) | [v90 smoothing](../../claims/Yin_C_G0917_v90.md#smoothing) | Finite-group thresholds and changes in the covering bounds for v105. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Shift range and progression estimates used by v105. |
| [Finding](#finding) | [v90 arithmetic](../../claims/Yin_C_G0917_v90.md#recovery) | Divided progression range and comparison (17) for the same two sieves. |
| [Finding](#finding) | [v90 last band](../../claims/Yin_C_G0917_v90.md#contradiction) | Primitive fractions and the separate bounded-ratio cutoff. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Recorded derivative formula at full multiplicity with constant scalings. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive Poisson probability and disk reproduction applied to cleared functions. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#sha23-u001) | Oriented zero count with multiplicity in the contour argument. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#local-regularity) | Finite-group estimates at the substitutions and source limits of v105. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) at distinct integer frequencies after cancellation in v40. |
