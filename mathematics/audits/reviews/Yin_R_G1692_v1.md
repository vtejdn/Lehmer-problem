---
author: Yin
---

# Independent review of different prime powers at negative exterior occurrences

<a id="finding"></a>
## Whole-proof finding on C0917 v110

**I recommend acceptance of (2) and (3) under the stated hypotheses, including the uniform angular estimate (5).**
I found no mathematical gap or unresolved necessary premise in [v110](../../claims/Yin_C_G0917_v110.md#statement).
Line 196 compresses the inputs of the local proof too far.
The [linked argument](../../claims/Yin_C_G0917_v106.md#bounds) also uses shallow interpolation and the Euler column estimate, and its next step requires the full forward implication of [v105 (2)](../../claims/Yin_C_G0917_v105.md#statement).
These inputs are available at the required scopes.
This finding makes no adoption or Task decision.

At 2026-12-13T08:04 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed assignment and checking scope without proposer discussion, defense or a prior verdict.
I reconstructed the two implications from the proof texts, checking the hypotheses of the inputs and forming my own findings before consulting the earlier project review findings identified below.
I reviewed lines 1–210 of `mathematics/claims/Yin_C_G0917_v110.md`, 13,667 bytes, SHA-256 `CB9923152B582C3B6549AE6B0F785A809A878A389907746937931DC9613D88F2`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate independently of that base.

### Scope and the cost of the different powers

The depth budget counts all occurrences before weighting, including coincident points of opposite signs.
The signed inverse-angle convention gives
\[
  \frac{\gamma_j^n-\bar\gamma_j^{-n}}{n}
  =e^{-2\pi\mathrm i n\theta_j}\int_{-u_j}^{u_j} e^{vn}\,dv .
\]
Weighted conjugation symmetry makes the data real.
The power choices themselves need no symmetry, injectivity or compatibility between inputs.
Negative \(C\) gives empty hypotheses.
In (2) the real even signed measure is common to the unweighted prefix.
In (3) each integer \(1\le m\le H\) has its own infimum over complex measures prescribing only the coefficients \(nx_n/m\) for \(1\le n\le m\).
The conclusion in (3) concerns one octave at a time, including real endpoints since \(I_T=(T/2,T]\cap\mathbb N=I_{\lfloor T\rfloor}\).

The [Möbius example](../../claims/Yin_C_G0917_v25.md#mixed) uses the exponents \(n/d\) before cancellation.
For a negative divisor sign, replacing \(d\) by \(d/q\) with \(q\mid d\) prime flips the sign and multiplies the exponent by \(q\).
For two distinct primes the two singleton divisors can require different choices.
This illustrates the change of hypothesis only.
The prime budget (1) still needs verification in any application, and an arbitrary common composite multiplier from v95 or v106 need not provide an allowed prime.

For \(m=\prod q^{k_q}\) the sum of \(m^{-1}\) factors into geometric series, and inserting \(k_q\) multiplies the product by \(1/(q-1)\).
Nonnegativity and finiteness of the set of primes justify the summations, including the empty set where (4) equals one.
Up to \(Y=\log^2(3b)\) the inverse product is \(O(\log(2Y))\) by [v88](../../claims/Yin_C_G0917_v88.md#harmonic), and the sum of \(1/(q-1)\) has the same upper bound by summing over integers.
Above \(Y\) the sum is at most \(A_0\log b/((Y-1)\log 2)\), also bounding the logarithm of that product since \(-\log(1-1/q)\le1/(q-1)\).
This proves (4) uniformly, with \((\log\log(3b))^2=o(\log b)\).

### Contour and integer count

Write \(z_j=1/\gamma_j\).
The factor \(D_j=-\gamma_j(z-z_j)/(1-\bar z_j z)\) has constant term one and boundary modulus \(e^{u_j}\).
The coefficient of \(-\partial D_j/D_j\) at \(n>0\) is \(\gamma_j^n-\bar\gamma_j^{-n}\), while on the boundary \(\partial D_j/D_j\) is the positive Poisson kernel of integral one.
Thus \(W\) has a removable singularity at zero, even vanishing there.
The unsigned \(B_S\) clears the simple poles with all repetitions allowed, and
\[
 \|B_SW\|_{H^1}\le C'+|S|/(bN)
       \le C'+2M_0/(b\log b).
\]
The centered maximal function uses the unweighted depth atoms of \(S\) and this boundary density in absolute value.
The disjoint-arc selection and triple enlargements of [v29](../../claims/Yin_C_G0917_v29.md#commutator) give exceptional length at most three times the total mass divided by \(D\), including whole-circle witnesses.

I checked the [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) for this polynomial \(V\).
At \(u=u_j\), on a disk of radius \(4\rho_0u\) about \(z_j\) for sufficiently small fixed \(\rho_0\), the modulus stays bounded below and the distance to the unit circle is comparable to \(u\).
The logarithm there controls both changes of depth and angle in turns by a constant times Euclidean distance.
The shift from \(x'\) is \(O_{B_*}(u)\).
The kernel \(u/(u^2+\|x'-t\|^2)\) integrated against the maximal-function measure costs \(O(D)\) by doubled annuli.
It bounds both the Poisson majorant of \(|B_SW|\) and, using the atoms, the sum of \(1-|e^{-u_l}D_l|^2\) over \(S\), up to fixed factors.

Only \(O(D)\) **retained** points lie within \(4\rho_0u\), since each charges depth comparable to \(u\) near \(x'\).
On the smaller disk of radius \(2\rho_0u\) the remaining normalized factors have modulus bounded away from zero, so their negative logarithms sum to \(O(D)\).
For a near point put \(s_l=|z_l-z_j|/u\).
On radius \(tu\) its negative logarithm is at most \(\log(C_2/|t-s_l|)\), whose mean for \(\rho\le t\le2\rho\) is at most \(\log(C_2/\rho)+2\) by scaling.
One radius bounds the sum on the whole contour by \(O(D\log(2/\rho))\) and avoids the finitely many forbidden radii of **all** labels.
The geometry gives the stated \(C_4\rho u\) distance for any enclosed label.

For counterclockwise orientation,
\[
 -\frac{bN}{2\pi\mathrm i}\int_{\mathcal C}z^{N-1}W(z)\,dz
    =\sum_{l\in S,\ z_l\ {\rm inside}}\epsilon_l .
\]
Indeed the integrand is \(-\sum_{l\in S}w_l D'_l/(ND_l)-V/z\).
The contour excludes zero and the factor denominators have no zeros in the disk.
The length is at most \(4\pi\rho u\) and \(|z|^{N-1}\ll\exp(-Nu+O(\rho Nu))\).
Together with the reciprocal product bound this yields (6) with a single enlarged \(C_3\) independent of \(N,b,m\), counts and signs.
No unweighted interpolation of \(r\) is required.

### Iteration for every product

Choose the contour constants first at \(B_*=2B+2\).
The required \(\rho_*\) exists since \(-\log(1-d)\le4d/3\) for \(0\le d\le1/4\) and \(\sum_k(k+1)^{-2}<\infty\).
For \(k=\Omega(m)\) the denominator logarithm is \(\log(2/\rho_*)+2\log(k+1)\), whereas \(m\ge2^k\).
Hence \(\inf_m D_m\gg L\), with fixed parameters.
The union of the pullbacks of \(\{T>D_m\}\) under \(x\mapsto mx\) costs
\[
  O\left(\sum_{m\in\mathcal D}D_m^{-1}\right)
   \ll \frac1L\sum_{m\in\mathcal D}\frac{1+\Omega(m)}m .
\]
Each pullback has the original length.
For fixed input and \(L\), the threshold \(D_m\), the relative radius range \([\rho_k,2\rho_k]\) and the accumulated depth lower bound depend only on \(m\) and \(k=\Omega(m)\).
The actual contour within this range may be chosen separately for each occurrence.
All orderings and all starting labels are thus covered by this one exceptional set, even for choices made after observing the contour.

Outside it, at a positive occurrence let \(y=Nu_j\ge L\) and \(mL\le2y\).
Then
\[
 \log b-y\le-\beta y,\qquad
 C_3\rho_k y\le\beta y/8,\qquad
 C_3D_m\log(2/\rho_k)=\beta mL/16\le\beta y/8 .
\]
Since \(D_m\ll y\), (6) is \(O(y^2e^{-3\beta y/4})<1\) uniformly for large \(L\).
The integer count vanishes, forcing a negative \(l\in S\) inside, even in a cluster of repeated points.
Its chosen power has depth at least \(q_l(1-d_k)u_j\).
For the old angular ratio \(c\), the new one is at most \((c+d_k)/(1-d_k)\) by the triangle inequality and \(\|qt\|\le q\|t\|\).
Thus \(1+c'\le(1+c)/(1-d_k)\).
At a negative start its own power multiplies depth exactly by \(q_j\) and cannot increase the ratio.

Every step adds exactly one to \(\Omega(m)\), even for a repeated prime.
The depth increases by at least \(3/2\), the new \(Nu_j\) remains at least \(mL\prod_{h<\Omega(m)}(1-d_h)\ge mL/2\) for the updated product, and \(1+c\le2(1+B)\).
Thus \(y\ge L\), retention and the strict aperture margin \(c\le2B+1<B_*\) persist.
Continued growth contradicts \(y\le NM_0\) for that fixed input.
With no negative labels the first positive count is already impossible.
This proves (5) with no upper depth cutoff.
Bounded \(L\) is covered by the trivial length one since \(b\ge3\).

### Single measure and occupied ranks

In each contradiction keep \(C,M_0,A_0\) fixed, take \(A=K=i\) and require \(b>e^{2i}\).
Failure gives mass greater than \(i\) through \(H-iH/\log b\) in (2), or in an octave ending no later than that bound in (3).
In all uses of v95 and v106 take \(E=\varnothing\).
The common power hypothesis is removed from the following estimates.

For \(mu_j<\alpha\log b\), the two modulations of the Poisson probability have combined coefficients \(e^{vm}(e^{-v|n-m|}+e^{-v|n+m|})=e^{vn}+e^{-vn}\) for \(|n|\le m\), \(v\ge0\).
Integrating through \(u_j\) and translating costs at most \(2u_j e^{mu_j}/b\), hence \(2M_0 b^{\alpha-1}\) in total.
Use the paired labels for real even symmetry.
A column at \(j\) has real even density \(-2\log|1-e^{2\pi\mathrm i jx}|\) with Fourier coefficients \(1/l\) at \(\pm lj\) for \(l\ge1\) and squared norm \(2\sum l^{-2}\) by [C0147 v130 (2)](../../claims/Yin_C_G0147_v130.md#coordinates).
At \(\alpha=1/10\) the retained count \(J_m\) satisfies \(J_m\le10M_0m/\log b\).
The cutoff of \(t_+\) costs bounded integral by the two differences in [v25](../../claims/Yin_C_G0917_v25.md#interpolation), including the derivative jump at zero.

After deleting all earlier columns of total absolute mass \(W\) in [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff), the pole-cleared analytic function has \(L^1\) norm \(O(1+C+W)\), since the scaled derivatives cost at most \(J_m/(bm)\) and the product costs at most \(e^{M_0}\).
At the next occupied \(m\) its coefficient there is \(a_m\), because all lower coefficients vanish and the product has constant one.
Iteration gives \(W_T\) for each fixed rank \(T\).
Thus the failing prefix eventually contains every fixed rank, and subtracting the original measure from the column density through \(n_T\) interpolates \(r\) there at cost \(C+O(W_T)\).

For [v95 (6)–(8)](../../claims/Yin_C_G0917_v95.md#smoothing) put \(P=n_T\).
On \(m=P2^{-j}\ge1\) each label's omitted bands telescope to one low cutoff, with combined cost \(O(M_0(1+\log b)^2 b^{-9/10})\) from the symmetric integral and two differences.
The retained reciprocal scales sum to at most \(20u_j/\log b\) per label.
Pole clearing bounds the projected \(D Z_m\) in \(L^1\) by \(O(J_m/m)\), since only orders through \(m/2\) enter.
The full interpolation and omitted kernels bound \(Z_m\) at displacement \(t\) by \(O((1+m\|t\|)^2\mathcal M\omega)\) with one measure of mass \(O_T(1)\).
Here the atoms are at the inverse angles and the omitted kernel factor \(b^{-1}(1+\log b)^2 b^{1/10}\) is bounded.
Five differences on the positive band leave power three in the denominator after the displacement loss.
The integral of the translation difference of \(D\) is at most \(2\pi e^{M_0}J_m\|t\|\) by its boundary derivative.
Thus the commutator majorants before the maximal factor sum in \(L^1\) to \(O(\sum J_m/m)=O(M_0/\log b)\).
Truncating the maximal factor using its weak bound gives convergence in measure at each fixed \(T\), sufficient since \(|D|\ge1\).

The smoothed \(Ja\) costs \(O(W_T)\) in \(L^2\).
Where the smoothed \(r\) exceeds one in modulus, Cauchy–Schwarz therefore costs \(o_T(1)\).
On the complement the integral is at most \(1+O(C)\).
This gives a single eventual variation bound independent of \(T\), and exact real even interpolation through \(\lfloor P/4\rfloor\) gives a common mass bound there by v25 (7), with the empty quarter immediate.

For [v95 (9)–(11)](../../claims/Yin_C_G0917_v95.md#spacing), write \(D\) for the retained product and \(M_S\) for its depth.
The identity \(\sum j|[z^j]D|^2=e^{2M_S}J_P\) follows by integrating \(\bar D\partial D\).
Thus its Fejér mean \(Q_d\) has supremum at most \(e^{M_S}\) and error at most \(e^{M_S}\sqrt{J_P/(d+1)}\) in \(L^2\).
After deleting the first quarter, each remaining column contributes at most \(1+1/2+1/3<2\) in absolute coefficient sum through \(P\).
For \(n\le P-d\), multiplying by \(\bar Q_d\) accesses only known orders through \(n+d\).
First replace the cleared function there by \(D\) times the weighted residual polynomial, then compare \(\bar Q_d\) with \(\bar D\).
Normalization by \(e^{-2M_S}\) cancels the squared modulus.
The positive multiplier undoes \(n/P\) wherever the residual can be nonzero, and the even projection takes the real coefficient without doubling it.
The per-frequency error is at most \(2W_T\|p_0\|_\infty\sqrt{J_P/(d+1)}\), with variation bounded independently of \(T,d\).

Fix the tolerance and residual mass bound from [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) at that variation first.
Then \(d=C_TJ_P\) with a large fixed integer \(C_T\) suffices for each \(T\), including \(d=0\) if \(J_P=0\), and eventually \(d\le P/2\).
The residual is still \(J\) of an integer prefix.
Adding back the deleted mass gives \(K_*\) independent of \(T\).
Consequently \(N=n_{K_*+1}\) requires \(J_N\ge1\), and \(P-d<N\) for each fixed \(T>K_*\).
Hence \(P\le2N\) eventually and \(0\le P-N<20C_T M_0D_0\), \(D_0=N/\log b\).
At this fixed initial rank the bounded interpolant for \(r\) loses at most \(2M_0/\sqrt b\) on removing shallow terms at \(\alpha=1/2\).
The same positive derivative cutoff supplies precisely \(V\) in (5).

### Separate measures and two crossings

For [v106 (2)–(3)](../../claims/Yin_C_G0917_v106.md#bounds) use \(e=a\) and the analytic extension \(X_m\) of the weighted \(x\) in [v105 (3)](../../claims/Yin_C_G0917_v105.md#bands).
At the dyadic scales \(T_j=m2^{-j}\ge1\), multiplication by \(\lfloor T_j\rfloor/m\) restores the weights \(n/m\) and these factors sum to at most two.
The smooth symbols telescope to one through \(m\), with only the top piece free above it.
Taking measures within twice the norm bound, or zero for zero data, and averaging conjugate coefficient lists gives real Taylor coefficients without requiring compatible measures.
Adding the shallow polynomial and the signed derivative term gives \(P_m\equiv DY_m\bmod z^{m+1}\) with bounded integral, for \(Y_m=\sum_{n\le m}(n/m)y_nz^n\) on positive indices.

The additional [column estimate](../../claims/Yin_C_G0917_v105.md#indices) needed at line 196 is independent of interpolation.
A column starting at \(j\le T\) has squared octave norm at most \(\sum_{l>T/(2j)}l^{-2}\ll j/T\).
Summing over source octaves of mass at most \(B\) costs \(O(B\sum_{k\ge0}2^{-k/2})\).
The squared output weights cost the factor \(\sum_{k\ge0}4^{-k}=4/3\).
At the first crossing \(m=N_B\) erase \(a_m\) first, since the rest of the octave lies in \(I_{m-1}\) or is empty for \(m=1\).
The resulting \(Y_m^-\) has norm \(O(B)\) in \(L^2\).
As \(D(0)=1\),
\[
 |a_m|\le\|P_m\|_1+e^{M_0}\|Y_m^-\|_2 ,
 \qquad \max_{t\le N_B}\|Y_t\|_2\ll_{C,M_0}1+B.
\]
There is no bound on total earlier mass in this argument.

The [corrected density](../../claims/Yin_C_G0917_v106.md#removal) satisfies \(L_m-Y_m=e^{-2M_S}\bar Q_d(P_m-DY_m)\).
Since \(\bar Q_d\) lowers frequencies by at most \(d\), the first possible error is at \(m+1-d\), giving exact agreement through \(m-d\).
Its original two terms cost \(O_{C,M_0}(1+(1+B)\sqrt{J_m/(d+1)})\) by the same Fejér estimate.
For \(d_m=q_B J_m\), \(q_B=\lceil(1+B)^2\rceil\), the cost is bounded independently of \(B\) and eventually \(d_m\le m/2\) simultaneously for all \(m\le N_B\).
For every \(1\le t\le N_B-d_{N_B}\) use \(m=\min(2t,N_B)\).
Then \(t\le m-d_m\) and \(m/t\le2\), so \((m/t)L_m\) gives the required complex measure at \(t\), with negative frequencies allowed.
This bounds \(W_{N_B-d_{N_B}}\) of the shortened \(Ja\) itself, since the divisor transform commutes with restriction to an initial segment.
The integer octave implication v105 (2) now gives a fixed \(K_0\ge1\) independent of \(B\).

For every fixed integer \(B>K_0\), both [crossings](../../claims/Yin_C_G0917_v106.md#spacing) eventually exist within the failing prefix.
With \(N=N_{K_0}\) one has \(N_B-d_{N_B}<N\le N_B\), so \(J_{N_B}\ge1\), \(N_B\le2N\) eventually and \(0\le N_B-N<20M_0q_B D_0\).
The portion of \(I_{N_B}\) below \(N\) lies in \(I_{N-1}\) for \(N>1\) and is empty for \(N=1\), giving \(\sum_{N\le n\le N_B}|a_n|>B-K_0\) even if the crossings coincide.
The same reasoning forces \(a_N\ne0\).
At \(B=K_0\) the weighted bound just proved controls \(Y_N\).
Subtracting \(X_N\) and the derivative polynomial of the shallow list at \(\alpha=1/2\) gives \(V\) with the required zero constant, coefficients and integral independent of the later \(B\).

### Translation and the two contradictions

A positive retained count at \(N\) in the first case or \(N_B\) in the second rules out \(M_0=0\) immediately.
Otherwise the corresponding endpoint divided by \(\log b\) is at least \(1/(10M_0)>1\), since \(10\log(2)/8<1\).
In the second case \(N/N_B\to1\) for any one fixed \(B>K_0\).
Thus in both cases \(D_0\ge1\) eventually, \(N\to\infty\) and \((H-N)/D_0\ge iH/N\ge i\).
Use
\[
 h=\min(H-N,\lfloor\sqrt{ND_0}\rfloor),\qquad m=N+h-1,\qquad
 K_i(z)=\sum_{j=0}^{H-N}a_{N+j}z^j .
\]
Then \(h/D_0\ge\min(i,\sqrt{\log b}-1/D_0)\to\infty\), \(h/N\le1/\sqrt{\log b}\to0\), \(m\le H\), \(m<2N\) eventually and \(K_i(0)\ne0\).

In [v95](../../claims/Yin_C_G0917_v95.md#translation) removal of the columns strictly before \(N\) costs bounded variation at the fixed initial rank.
In [v106](../../claims/Yin_C_G0917_v106.md#transfer) the list \(a^{<N}\) extended by zeros has all octave masses at most \(K_0\), since any crossing interval restricted below \(N\) lies in \(I_{N-1}\).
The column estimate therefore bounds \(\sum_{n=1}^m(n/N)(Ja^{<N})_nz^n\) in \(L^2\) by \(O(K_0)\) even beyond \(N\), using \(m/N\le2\).
Subtract it from \((m/N)X_m\).
Thus each construction supplies the weighted \(x-Ja^{<N}\) through \(m\) at bounded integral cost, using the positive cutoff equal to the derivative weight through \(m\) in the first case.

For any fixed \(0<\alpha_0<1\), retain \(Nu_j\ge\alpha_0\log b\).
The omitted cost through \(m\) before derivative weighting is at most \(2M_0 b^{\alpha_0m/N-1}=o(1)\), since the exponent is eventually at most \(-(1-\alpha_0)/2\).
Add these omitted terms with the derivative weight and subtract \(N^{-1}\sum_{j\in S}w_j\partial D_j/D_j\) for the retained set \(S\).
The resulting coefficients are \((n/N)(Ja-Ja^{<N})_n\) through \(m\), with zero constant.
They vanish below \(N\), and no higher harmonics of surviving columns occur before \(2N\).
Consequently division by \(z^N\) gives \(F_i\equiv(1+\partial/N)K_i\bmod z^h\), covering exactly the needed orders \(0,\ldots,h-1\).

The normalized product \(B_i\) is inner with \(|B_i(0)|\ge e^{-M_0}\) and at most \(M_0D_0/\alpha_0\) zeros counted with multiplicity.
The numerator \(A_i=B_iF_i\) is holomorphic past the closed disk with bounded \(H^1\) norm, since the retained derivatives cost at most \(M_0/(b\alpha_0\log b)\).
Both have real Taylor coefficients by symmetry.
Actual disk poles are at most simple after summing repeated labels, with total logarithmic depth at most \(M_0<(\log2)/8\).
The original witnesses take \(\alpha_0=1/2\), so the count is at most \(2M_0D_0\).
This suffices for [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) directly, without the additional factor allowed in v95.

In a fixed rectangle with \(0<v_-\le\Re s\le v_+\), \(|\Im s|\le T_0\), any lifted pole requires
\[
 v_-\le Ru_j\le v_+,\qquad
 \|\theta/(2\pi)-\theta_j\|\le T_0/(2\pi R)\le T_0u_j/(2\pi v_-).
\]
Use any fixed positive aperture at least \(T_0/(2\pi v_-)\).
Every compact subset of the open right half-plane fits such a box.
For every \(1\le R=o(D_0)\) on every subsequence, \(L=v_-N/R\) gives \(L/\log b=v_-D_0/R\to\infty\).
Hence (5) with, for example, \(\varepsilon=1\) eventually gives vanishing pole probability, as required by [v39 (3)](../../claims/Yin_C_G0917_v39.md#statement).
This condition is vacuous on bounded subsequences of \(D_0\).
At \(R=D_0\) and \(v_->1\), take \(\varepsilon=v_--1\) and \(L=v_-\log b\).
For \(v_+<1\), one may take \(\max(1/2,v_+)<\alpha_0<1\) for that rectangle alone, retaining the same \(K_i,h,N\) and excluding all possible poles there.
The probability of **having** a pole tends to zero in the required regions.
No exclusion at \(\Re s=1\) enters.

With \((D_i,m_i,N_i)=(D_0,h,N)\), v40 gives one bound \(L_*\) for \(\sum_{0\le j<C_2D_0}|a_{N+j}|\) eventually for each fixed \(C_2\ge1\).
Its (9) permits \(2(1+H_*)e^{26H_*}\) for \(H_*=\sup_i\|A_i\|_{H^1}\) on the original sequence after the finite omissions.
The initial rank or crossing and these original witnesses are fixed before choosing \(T\) or \(B\).
For (2) choose an integer \(T>K_*+L_*\), then \(C_2\) large enough to include \(n_T\) strictly below \(N+C_2D_0\).
The \(T-K_*\) occupied indices there contradict the bound by integrality.
For (3) instead choose an integer \(B>K_0+L_*\), then \(C_2\) large enough to include \(N_B\) strictly below that endpoint.
The mass exceeds \(B-K_0\), again impossible.
In either case \(h>C_2D_0\) eventually.
Taking the larger constants for the two implications preserves both, since increasing \(A\) only shortens the tested range.

### Dependency evidence, sources and limits

I checked the following fixed arguments and their uses, then compared the indicated independent findings at their unchanged scopes.

* The pre-assessment proofs of v25 and v40 reproduce the digests of [R1544](Yin_R_G1544_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding).
  The finite data in [v25](../../claims/Yin_C_G0917_v25.md#finite) suffice for the [one-sided tests](../../claims/Yin_C_G0147_v210.md#occupancy) and the [two-sieve contradiction](../../claims/Yin_C_G0147_v211.md#inputs).
  At fixed variation the inverse-divisor tail beyond \(t^4\) costs at most \(2\max|a_n|/t\) on stopping at rank \(t\), and the band test controls the entire lower half-line.
  Both sieves use the same polynomial, so regrouping multiples of the primitive order before truncation is valid.
  Stability in v25 (9) uses a rank fixed by the exact bound at one larger variation, with the three quadratic errors each at most \(1/10\), giving even correction cost at most \(3\sqrt2/10<1\).
  These are finite signed integer inputs without an arithmetic hypothesis.
* In v40 the [entropy collision](../../claims/Yin_C_G0147_v199.md#collision) uses real coefficient lists with combined squared norm at most two.
  At a first disagreement \(j_i=O(D_i)\), v39 (7) applies with horizon \(j_i\) since all earlier orders agree and \(\mathcal P(D)\) implies \(\mathcal P(j)\).
  Those orders suffice in the error term of v40 (7) since \(\partial Q_i\) has zero constant.
  The differentiated error through \(j_i\) has quadratic norm \(O(j_i/N_i)=o(1)\).
  For fixed regularization parameter the inverse has bounded norm, and its product with the original binomials approximates one in \(H^2\) uniformly as the parameter increases to one.
  Thus the leading integer discrepancy times \(B_i(0)(1+j_i/N_i)\) cannot fit the coefficient bound of v40 (6) for the normalized pair.
  The same pair thus works for every fixed multiple.
  At the longer agreement, v39 (6) supplies the initial sign and zero-face divisibility, [v37](../../claims/Yin_C_G0917_v37.md#statement) separates rectangle exclusion from mass and boundary integrability on the original witnesses, and [v36 (2)](../../claims/Yin_C_G0917_v36.md#statement) uses the strict mass threshold.
  After cancellation [JKS24 v2, Theorem 1.1(i), pp. 3–4](../literature/JKS24/Yin_U001.md#jks24-u001) gives \(26H_*\ge\log((t+2)/2)\) for \(t\) distinct nonzero integral terms by periodicity, with each coefficient bounded by \(H_*\).
  I rely on R1562 for the underlying Laurent and analytic results at these interfaces.
* The proof bodies of v34, v88 and v95 match [R1557](Yin_R_G1557_v1.md#finding), [R1636](Yin_R_G1636_v1.md#finding) and [R1648](Yin_R_G1648_v1.md#finding) respectively on reversing in memory only the retained-set clarification at v34 line 155, the attribution lines 84 and 276 of v88 and the links at v95 lines 84 and 340.
  The present retained-set restriction is essential.
  I used [Wil74, Theorem 1, p. 356](../literature/Wil74/Yin_U001.md#prime-product) at modulus and class one, with a positive constant and exponent one, sufficient for (4).
  For the contour the [GMR18 v2 derivative, §7 (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001), [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) and [Sha23, Theorem 7.43, p. 81](../literature/Sha23/Yin_U001.md#sha23-u001) apply to finite products, continuous harmonic components and a positively oriented zero-free boundary respectively.
  The maximal inequality for measures is proved on the circle in v29.
* The proofs of v105 through line 238 and v106 through line 360 match the SHA-256 inputs of [R1689](Yin_R_G1689_v1.md#finding) and [R1690](Yin_R_G1690_v1.md#finding), also after their assessment sections were appended.
  I used R1689 for the unchanged finite-group and arithmetic estimates in v105 (2).
  In particular the [wider band](../../claims/Yin_C_G0917_v105.md#larger-band) costs \(M=O_C(X^2\log(2L))\) in its own notation.
  With \(X=L^{1/20}\) the logarithmic covering cost \(O_C(X^8\log^9(2L))=o(L)\) still leaves the long progressions, and the [last pairing](../../claims/Yin_C_G0917_v90.md#contradiction) uses only a fixed number of octaves, giving \(X/\log L\ll_C\log(2L)\), impossible.
  The [San20 v5 inputs](../literature/San20/Yin_U001.md#local-regularity) use Propositions 8.1 and 7.1 and the covering and translation lemmas with the source qualifications recorded in R1689 and R1648.
  Neither earlier exterior theorem is invoked with its common power hypothesis missing.
  Only their specified proof steps survive, with (5) replacing their angular iterations.

I found adequate identification and support for the necessary sources at the recorded statement and application scopes.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.
The two tests supply no assertion for an auxiliary list.
In the v95 exclusion argument the events to charge would be pullbacks of auxiliary arcs under different products, for which the bounded number of relevant common-power levels has not been established here.
There is no uniform bound through the untrimmed endpoint claimed, no global mass conclusion from (3), and no decision on the [unrestricted Mahler question](../../tasks/Yin_T_G0002_v1.md#contract) or subsequent applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Entire finite setup, signs, multiplicities, conjugation, inverse phases, depth window, (1)–(3), both endpoints, uniform constants and scope. |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | All choices under (1), including varying primes, common images, empty sets, Möbius motivation and both distinct tests. |
| [Finding](#finding) | [v110 weight](../../claims/Yin_C_G0917_v110.md#weight) | Equality, prime split, uniform bound and asymptotic decay relative to the logarithm in (4), with products counted once. |
| [Finding](#finding) | [v110 angular estimate](../../claims/Yin_C_G0917_v110.md#angle) | Full derivative hypothesis and (5)–(6), normalization, maximal measure, contours, integer residues, distances, coincidences and unbounded upper depth. |
| [Finding](#finding) | [v110 iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Every product and both starting signs, exceptional length, thresholds, two exponent losses, cumulative depth, aperture and contradiction. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Entire proof of (2) with empty additional list and variable prime choices, fixed ranks, smoothing, spacing, derivative interpolation, translated witnesses and transfer. |
| [Finding](#finding) | [v110 separate measures](../../claims/Yin_C_G0917_v110.md#local) | Entire proof of (3) at the same changed exterior hypotheses, local interpolation inputs, two crossings, correction, translation, common constants and limits through line 210. |
| [Finding](#finding) | [v88 prime product](../../claims/Yin_C_G0917_v88.md#harmonic) | Inverse product through a real cutoff only, via Williams at fixed modulus one. |
| [Finding](#finding) | [v34 meromorphic identity](../../claims/Yin_C_G0917_v34.md#meromorphic) | Normalization and (3)–(4) with the prescribed derivative polynomial. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | (5)–(8), positive maximal measure, geometry, near and far factors, common good radius and avoidance. |
| [Finding](#finding) | [v34 count](../../claims/Yin_C_G0917_v34.md#balance) | Derivation of (9) and the distance bound before the common power step. |
| [Finding](#finding) | [v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | Comparison with its finite implication (2) and identification of the changed hypotheses only. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Main list and thresholds with the additional list empty and the common power condition replaced. |
| [Finding](#finding) | [v95 first indices](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(5) at these hypotheses, shifted Poisson measures, costs, derivative and rank bounds. |
| [Finding](#finding) | [v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | (6)–(8) with only the main terms, fixed-rank convergence and uniform quarter bound. |
| [Finding](#finding) | [v95 spacing](../../claims/Yin_C_G0917_v95.md#spacing) | (9)–(11) with zero additional depth, positive projection, tolerance, choice of degree and rank separation. |
| [Finding](#finding) | [v95 angular input](../../claims/Yin_C_G0917_v95.md#angles) | Construction of the derivative polynomial and (13) through line 292, scope of (14) for comparison only. |
| [Finding](#finding) | [v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | Finite contradiction with the new (5), all scales, alternatives and unmodified v40 (4). |
| [Finding](#finding) | [v106 statement](../../claims/Yin_C_G0917_v106.md#statement) | Comparison with finite (1) only, changing the power rule and setting the additional depth to zero. |
| [Finding](#finding) | [v106 bounds](../../claims/Yin_C_G0917_v106.md#bounds) | (2)–(3) with the actual shallow, derivative, extension and column inputs under the changed hypotheses. |
| [Finding](#finding) | [v106 removal](../../claims/Yin_C_G0917_v106.md#removal) | (4)–(5), exact complex density, scaled endpoint tests and the uniform invocation of v105 (2). |
| [Finding](#finding) | [v106 spacing](../../claims/Yin_C_G0917_v106.md#spacing) | (6)–(8), integer parts, possible equal crossings, retained count, scales and excess mass. |
| [Finding](#finding) | [v106 derivative input](../../claims/Yin_C_G0917_v106.md#angles) | Lines 189–207 through the contour estimate using the earlier crossing only. |
| [Finding](#finding) | [v106 translation](../../claims/Yin_C_G0917_v106.md#transfer) | Earlier columns through the translated horizon, real witnesses, all pole hypotheses using v110 (5), order of choices through (1). |
| [Finding](#finding) | [v105 local theorem](../../claims/Yin_C_G0917_v105.md#statement) | Forward implication (2) for the shortened signed integer list with bounded weighted interpolation cost. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate infima, free frequencies, variation and Fourier convention. |
| [Finding](#finding) | [v105 extensions](../../claims/Yin_C_G0917_v105.md#bands) | (3), telescoping scales, real coefficients and kernel costs, plus the band bound used for (2). |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Column norms on all real octaves, weighted prefix summation and truncation at a crossing. |
| [Finding](#finding) | [v25 exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7) for a finite integer prefix with unrestricted mean and the sampled kernel bound. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | (9) at a fixed variation bound before fixing the rank-dependent degree. |
| [Finding](#finding) | [v25 mixed powers](../../claims/Yin_C_G0917_v25.md#mixed) | Divisor signs and exponent changes before cancellation as motivation only. |
| [Finding](#finding) | [v29 maximal bound](../../claims/Yin_C_G0917_v29.md#commutator) | Circle weak estimate, shifted kernels and derivative variation in the commutator. |
| [Finding](#finding) | [v29 multiplier](../../claims/Yin_C_G0917_v29.md#spacing) | Parseval identities (17) and the Fejér error. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier computation of a single harmonic column in (2). |
| [Finding](#finding) | [v39 pole probability](../../claims/Yin_C_G0917_v39.md#statement) | Every subsequence and compact set in (2)–(3), plus the scope of (6)–(7) inside v40. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | All conditions of (4) in both proofs, integer data, real Taylor coefficients, original degree, strict mass, rectangles, bounded scales and uniformity. |
| [Finding](#finding) | [v40 uniform bound](../../claims/Yin_C_G0917_v40.md#limit) | Original numerator in (9), shortened agreement, zero face and separate uses of witnesses. |
| [Finding](#finding) | [v40 final length](../../claims/Yin_C_G0917_v40.md#length) | After cancellation, the constant in (9) and every integer strictly below the real endpoint. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Fixed-modulus product at class and modulus one. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary logarithmic derivative with repetitions and constant factors. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson reproduction and positivity for the cleared function. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#sha23-u001) | Theorem 7.43, orientation and multiplicities for the count. |
