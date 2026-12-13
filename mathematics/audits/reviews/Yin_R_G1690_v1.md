---
author: Yin
---

# Independent whole-proof review of the local test with exterior roots

<a id="finding"></a>
## Whole-proof finding on C0917 v106

**I recommend acceptance of [C0917 v106](../../claims/Yin_C_G0917_v106.md#statement) at its stated scope.**
I found no mathematical gap in (1)–(10), including the use of the separate measures and the strict pole threshold.
The essential earlier result is [v105 (2)](../../claims/Yin_C_G0917_v105.md#statement) for arbitrary signed integer lists.
I checked the proof of that implication below.
The inspected v105 text carried no selected assessment.
The separate [R1689 finding](Yin_R_G1689_v1.md#finding) on the same v105 hash supplies independent whole-proof coverage of that input.
An adoption of v106 should identify v105 (2) explicitly among its dependencies.
This finding makes no Claim or Task decision.

I completed this review at 2026-12-13T07:58 UTC as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed assignment without proposer discussion, defense or a prior verdict.
I formed my findings from the candidate, the necessary mathematical arguments and their source inputs before consulting prior project findings for comparison and the scope of source verification.
I inspected the complete working text of C0917 v106, lines 1–360, SHA-256 `83EEE8933341F81A5AB16252C6777A14C6984B7F85D05BE5F3E14100D3C1C596`.
For v105 I used lines 1–238, SHA-256 `5A2B2D430B6EC5515542648811051B5156FC51DDBDD6C0B54A89368ED30AE9E0`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The hashes identify the working inputs without assuming that either candidate was committed there.

### What the implication needs

The two [finite lists](../../claims/Yin_C_G0917_v95.md#lists) retain labels even at coincident bases, with the depths summed before weighting or cancellation.
The common integer power may vary between inputs and several negative labels may use the same positive one.
Conjugation invariance includes weights in each list.
The infinite list in the consequence is the list of integers on positive indices, with the exterior data fixed at all horizons.
For \(C<0\) the hypothesis is empty.

The [norm](../../claims/Yin_C_G0917_v105.md#measure) uses \(z^{-n}\) to take a Fourier coefficient against a complex measure, with no restriction outside the indicated positive frequencies.
In particular \(|x_n|\le W_H(x)\) for \(n\le H\), by the test at \(m=n\).
In (1) the bound is on the absolute mass of each octave ending at or before the stated real endpoint.
For \(k=\lfloor T\rfloor\) one has \(I_T=I_k\), since the least allowed integer is \(\lfloor k/2\rfloor+1\).
This also handles the inclusive upper endpoint and intervals containing a single index.
A bound for the sum over all octaves would be stronger.
Even with empty exterior data, \(e_n=1\) at powers of two and zero elsewhere has bounded octave mass and hence bounded \(W_H(Je)\) by the column estimate, with unbounded total mass.

### Check of the interpolation input from v105

I checked the following chain to (2) of v105 because the measures recovered in v106 need agree only with specified weighted coefficients.
After this check I compared R1689, including its scope for the separate measures and the changed smoothing costs.
In this section, \(A,L,X,B,T\) and the sieve variables belong to v105 and [v90](../../claims/Yin_C_G0917_v90.md#bands).

* The [kernel estimate](../../claims/Yin_C_G0917_v25.md#interpolation) after (7) uses the smaller of \(O(m)\) and \(O(1/(m\|x\|^2))\).
  The sum of absolute second differences is \(O(1/m)\) also for \(t_+\) times a smooth compact cutoff, since the first derivative has bounded variation.
  The corner at zero is allowed.
  In [v105 (3)](../../claims/Yin_C_G0917_v105.md#bands), the piece at \(T_j=m2^{-j}\) uses the measure at \(\lfloor T_j\rfloor\) multiplied by \(\lfloor T_j\rfloor/m\).
  At \(j>0\) the symbol vanishes above \(T_j\), and scales below one contribute nothing.
  The partition telescopes at \(0<n/m\le1\), the multipliers have bounded kernel norms and the scale factors sum to at most two.
  Only the top piece can require unconstrained coefficients above \(m\).
  All pieces vanish at nonpositive indices, and averaging with the polynomial with conjugated coefficients preserves the required real data.
  This proves the analytic extension even when no individual measure has one-sided spectrum.
  On \(k\) octaves the inverse weight \(\lfloor T_j\rfloor/n\) is bounded with two rescaled derivatives on each piece away from zero.
  Pulling back by each dilation and reflecting costs \(O(k)\) pieces, so the prime product gives \(O(k\log(2Z)W_H)\) in (4).

* In [v105 (5)–(6)](../../claims/Yin_C_G0917_v105.md#indices), a column at \(r\le T\) has squared norm at most \(\sum_{l>T/(2r)}l^{-2}\ll r/T\) on \(I_T\).
  The sum of the column norms weighted by \(|e_r|\) below \(T/D\) is \(O(A/\sqrt D)\) by halving.
  At \(A\to\infty\), \(L=\log(2+A)\), inversion through \(A^6\) costs \(O_C(L)\) per index and expansion of the rest costs \(O(A\sum_{j\ge0}(2^j A^6)^{-1/2})=O(A^{-2})\).
  Above \(T/A^4\) the squared mass of \(e\) is \(O_C(AL^2)\), and harmonic weights through \(A^4\) cost \(O(L)\).
  At the maximizing endpoint the single positive band extension has bounded integral and the earlier columns through that endpoint have quadratic cost \(O_C(L^2\sqrt{1+s_1})\) on its band, with \(s_1\) the earlier occupied count in v105.
  In the [one-sided test](../../claims/Yin_C_G0147_v210.md#occupancy) each block average \(P_j\) has supremum norm at most one and quadratic norm \(b_j^{-1/2}\).
  Form \(U_k\) from the mean and twice the strictly negative Fourier coefficients of \(|P_k|\), setting its positive frequencies to zero.
  Then \(\Re U_k=|P_k|\), and radial approximation shows that \(\exp(-\sum_{k>j}U_k)\) has only nonpositive frequencies.
  The damping factors give a telescoping supremum bound \((1-e^{-1})^{-1}\) and differ from one in quadratic norm by \(O(b_{j+1}^{-1/2})\), with last factor one.
  Thus no unknown higher coefficient is tested.
  The two errors are \(O_C(L^2\sqrt{(1+s_1)/b_j})\) and \(O_C((L\sqrt{b_j}+L^2\sqrt{1+s_1})/\sqrt{b_{j+1}})\).
  Both tend to zero for the stated initial block size and ratio \(\lceil L^{12}\rceil\).
  Boundedly many complete blocks and the last incomplete one force \(s\ge A/L^{O_C(1)}\) in an earlier octave with \(2T\le H\).

* In the [two sieves](../../claims/Yin_C_G0917_v105.md#sieves), taking \(Z=A^6\) and subtracting the first harmonic leaves only terms with \(l>1\) whose prime factors all exceed \(Z\).
  Their error on each octave is \(O(A^{-2})\) by the column bound.
  The exact tapered polynomial has norm \(O_C(L^2)\) and absolute coefficient sum \(O(AL)\).
  In [v89 (6)](../../claims/Yin_C_G0917_v89.md#witnesses) the singleton extraction costs the cube of the truncation degree \(O(L)\), and odd prime powers separate signed sums.
  Thus at \(q=2\) the count is \(O_C((L^2L^3)^2)=O_C(L^{10})\).
  The maximal coprime subfamily for \(1<l\le A^4\) uses the full powers \(p^{v_p(n)}\), with \(n/l\) on the plateau since \(10^5 B^2<A^2\) eventually and \(l>y_0\).
  Its \(O_C(L^{11})\) primes meet every contributing divisor.
  The error \(O_C(A^{-3}+L^{13}/Z)\) gives \(L^{-70}\) at \(Z=L^{100}\) and \(e^{-80X}\) at \(Z=e^{100X}\), with \(X=L^{1/20}\).
  The second sieve is bounded by \(O_C(X)\) everywhere through \(H\).

* The [wider band](../../claims/Yin_C_G0917_v105.md#larger-band) uses \(O(X^2)\) octaves and \(M=C_1X^2\log(2L)\), with quadratic norm \(O_C(\sqrt A L^4)\).
  The [energy and doubling estimates](../../claims/Yin_C_G0147_v208.md#energy) require only the two norms and the lower bound \(7/8\) on the chosen set.
  Thus \(K_0=4M^2\max(1,\|U\|_2^2/s)+2\) and doubling \(O(K_0^{20})\) still cost polynomial factors in \(L\).
  In [v90 (11)–(13)](../../claims/Yin_C_G0917_v90.md#smoothing) sampling on a sufficiently large prime group preserves pair sums and gives algebra norm at most \(M\).
  The interval intersection adds bounded dimension and \(O(\log B)\) to the logarithmic covering cost.
  With both parameters \(1/(128M)\) and \(p_*=\lceil500X\rceil\), the two errors sum to at most \(1/128+1/64<1/32\).
  The full logarithmic cost is \(O_C(\log B+M^4\log^5(2L)+XM^3\log^3(2L))=O_C(X^8\log^9(2L))=o(L)\).
  Hence at least \(\exp(L-o(L))\) shifts remain and the density bound beats \(4^{-p_*}\).

* For [v105's finish](../../claims/Yin_C_G0917_v105.md#finish) the changed norm has no role in the [period](../../claims/Yin_C_G0917_v90.md#period) or [primitive character test](../../claims/Yin_C_G0917_v90.md#recovery) once these bounds hold.
  The gcd paths stay inside the larger interval by ordering the steps toward the destination.
  The boundary loss \(600/(10^6B^2)\) on progressions of length at least \(T/(300Bh)\) preserves both errors \(L^{-69},e^{-79X}\).
  One must regroup all \(d\mid k\) before truncation to obtain \(D_d u/d\).
  For \(d\nmid k\) the primitive mean vanishes on complete periods and the divided progressions for \(k\le B\) remain in \(I'\) with at least \(\lfloor J_0/k\rfloor\ge T/(300Bh)\) terms.
  The tilted tail and incomplete periods still cost \(o(1/d)\) through \(d\le R=e^X\), since \(B^{-1/\log Y}=e^{-100X}\) and \(J_0\ge\exp(L-o(L))\).
  In the [last test](../../claims/Yin_C_G0917_v90.md#contradiction) the exclusion of at most \(L^{11}\) primes comes from conditional entropies of the period support.
  The commuting projections lose \(O(L^{-4})\) in relative squared norm per remaining prime, giving the lower bound \(1/(2d)\) by integrality.
  The reciprocal sum is still \(\gg X/\log L\) after excluding these primes, squares and excessive divisor counts.
  The final fixed band costs only \(O_C(\log(2L))\) and separation costs a factor at most \(1+O(R^4/J_0)\).
  Together the bounds would give \(X\ll_C(\log L)^2\), impossible for \(X=L^{1/20}\).

### The first crossing and exact correction in v106 (lines 51–142)

Return to the notation of v106.
At any \(m\) the function \(X_m\) has bounded integral by v105 (3) applied to \(x=y-r\).
In the convention \(z_j=1/\gamma_j=e^{-u_j}e^{2\pi\mathrm i\theta_j}\) the exterior difference divided by \(n\) equals \(e^{-2\pi\mathrm i n\theta_j}\int_{-u_j}^{u_j}e^{vn}\,dv\).
For \(0\le v\le u_j\) and \(|n|\le m\),
\[
 e^{vn}+e^{-vn}=e^{vm}(e^{-v|n-m|}+e^{-v|n+m|}).
\]
The two modulated Poisson probabilities and translation therefore cost at most \(2|w_j|u_j e^{mu_j}\).
Pairing conjugates gives the real even measure.
The omitted main and additional costs are \(2M_0b^{-9/10}\) and \(2e\delta\) as upper bounds, including the convention of retaining equality at each cutoff.
The same compactly cut off \(t_+\) as above yields \(R_m\) with zero constant.

The factor \(D_j=-\gamma_j(z-z_j)/(1-\bar z_j z)\) has constant one and boundary modulus \(e^{u_j}\).
On the boundary \(\partial D_j/D_j=(1-|z_j|^2)/|z-z_j|^2\) has integral one.
At zero its negative has coefficient \(\gamma_j^n-\bar\gamma_j^{-n}\) at \(n>0\).
Thus the sign of \(U_m\) adds the retained exterior data, and its integral costs at most \(J_m/(bm)+|S_m\cap E|/m\le10M_0/(b\log b)+\delta\).
The unsigned product clears every pole with room for repeated labels.
The identity \(x+(r-r_{S_m})+r_{S_m}=y\) then gives the full congruence in (2), and multiplication costs at most \(e^M\) with \(M=M_0+1\).

If the octave masses through \(m\) are at most \(B\), the column estimate gives \(\|y|_{I_T}\|_2\ll B\) on every such octave.
Squaring the weights and halving from \(m\) costs \(\sum_{j\ge0}4^{-j}=4/3\).
At \(m=N_B\) erase only \(e_m\).
The last octave of this shortened list is covered by \(I_{m-1}\) below \(m\), or is empty for \(m=1\).
Write \(Y_m^-\) for its weighted polynomial.
Then \(Y_m-Y_m^-=e_m z^m\) and
\[
 |e_m|\le\|P_m\|_1+\|D\|_2\|Y_m^-\|_2 .
\]
This proves (3) before any estimate on the mass at the crossing.
If there is no crossing, the ordinary column estimate bounds every \(Y_m\) through the horizon.

For the main product the squared coefficient sum weighted by the index is \(e^{2M_{S_m\cap I}}J_m\), writing \(M_S=\sum_{j\in S}u_j\).
This follows by integrating the boundary log derivative against the constant squared modulus as in [v29 (17)](../../claims/Yin_C_G0917_v29.md#spacing).
The squared Fejér error multiplier is at most \(j/(d+1)\) at index \(j\), and the Fejér kernel is a probability.
The extra product has constant one and squared distance from one at most \(e^{2\delta}-1\).
These facts give exactly the two approximation bounds in v106 without counting auxiliary zeros in \(d\).

The decisive identity for the complex density is
\[
 L_m-Y_m=e^{-2M_m}\overline{Q_d}(P_m-DY_m).
\]
The right side has no frequency below \(m+1-d\).
Thus \(m-d\) itself is covered, with no error per coefficient to sum.
Only the difference factor in the original correction needs the small quadratic norm, since
\[
 \|L_m\|_1\le e^{-2M_m}
 \big(\|Q_d\|_\infty\|P_m\|_1+e^{M_m}\|D-Q_d\|_2\|Y_m\|_2\big).
\]
This gives (4).
The norm permits negative frequencies.

Set \(q_B=\lceil(1+B)^2\rceil\).
With \(d_m=q_BJ_m\), the product \((1+B)\sqrt{J_m/(1+d_m)}\) is at most one, also when \(J_m=d_m=0\).
For fixed \(B\), eventually \((1+B)\sqrt\delta\le1\) and \(10M_0q_B/\log b\le1/2\), uniformly in \(m\).
For \(1\le t\le N_B-d_{N_B}\) the choice \(m=2t\) works when \(2t\le N_B\).
Otherwise \(m=N_B\) works by the endpoint itself.
In both cases \(m/t\le2\) and the rescaled density has the exact coefficients \((n/t)y_n\) through \(t\).
The prefix of \(y\) is the transform of the integer prefix since every divisor index is at most \(n\).
This supplies v105 (2) at a cost depending only on \(C,M_0\).
Choose a single integer \(K_0\ge1\) for that cost.
Only the starting index in (5) depends on \(B\).

### Separation and order of choices (lines 144–174)

Failure at fixed \(C,M_0\) allows the simultaneous choices \(A=K=i\), \(b_0=\lfloor e^{2i}\rfloor+1\), \(\delta_0=1/i\).
Taking the integer endpoint preserves failure.
For each fixed integer \(B>K_0\) the two crossings exist eventually with \(N=N_{K_0}\le N_B\le m_i\).
By (5), \(N_B-d_{N_B}<N\), so \(J_{N_B}\ge1\) and eventually \(N_B\le2N\).
This gives
\[
 0\le N_B-N<10M_0q_B N_B/\log b\le20M_0q_B D_0,\qquad D_0=N/\log b .
\]
If \(M_0=0\), the required positive \(J_{N_B}\) is impossible and the contradiction is already complete.
For any one such fixed \(B\), \(N_B/\log b\ge1/(10M_0)>1\) since \(10\log(2)/8<1\).
As \(N/N_B\to1\), eventually \(D_0\ge1\) and \(N\to\infty\).
By (6), \((H-N)/D_0\ge iH/N\ge i\).

Every index in \(I_{N_B}\) below \(N\) lies in \(I_{N-1}\), of mass at most \(K_0\).
This proves (8) even if some indices leave the lower end of the moving octave.
At \(N\) itself the same containment forces \(e_N\ne0\).
No strict separation of the two crossings is required.
The earlier crossing depends only on the data and \(K_0\).

### Angular coverage with weighted interpolation (lines 176–212)

The hypothesis of [v95 (12)](../../claims/Yin_C_G0917_v95.md#angles) concerning unweighted interpolation of \(r\) is unavailable.
Instead (3) for \(K_0\) bounds \(Y_N\) in quadratic norm, so \(Y_N-X_N\) has bounded integral and coefficients \((n/N)r_n\) through \(N\).
Subtracting the omitted polynomial with main cutoff \((\log b)/2\) costs \(O(M_0/\sqrt b+\delta)\).
The resulting \(V\) has zero constant and matches the retained derivative data.
Consequently \(W\) is regular at zero, even vanishing there, and \(B_SW\) is holomorphic past the closed disk with bounded integral since \(\sum_S|w_j|/N\le2M_0/(b\log b)+\delta\).
In \(z^{N-1}W\) the two parts are \(-\sum_S w_j D'_j/(ND_j)\) and \(-V/z\).
The latter has no residue and the former gives precisely the displayed signed count after multiplication by \(-bN/(2\pi\mathrm i)\) and integration.
At this point the count can be nonintegral.

For the [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) use the positive measure of v106 line 205, counting each retained label with its depth.
When the maximal density is bounded by \(A'\ge1\) and the aperture is \(B_*=2B'+2\), annuli about \(x\) at scale \(u_j\) bound the Poisson integral and the sum of defects \(1-|e^{-u_l}D_l|^2\) by \(O(A')\).
The contour neighborhood has radii bounded away from zero and boundary distance comparable to \(u_j\).
Thus nearby retained labels have comparable depths and number \(O(A')\).
For the others a positive lower bound on the factor modulus converts the defect sum to a logarithmic bound.
For each nearby label set \(s_l=|z_l-z_j|/u_j\).
Averaging \(\log(C'/|t-s_l|)\) over \(t\in[\rho,2\rho]\) costs \(O(\log(2/\rho))\).
One common radius bounds the sum and avoids all forbidden radii.
The contour length and \(|z|^{N-1}\ll_M\exp(-y+O_M(\rho y))\) with \(y=Nu_j\) give the bound in v95 (13),
\[
 C_3 A' b y\exp(-y+C_3\rho y+C_3 A'\log(2/\rho)).
\]
No further property of the earlier unweighted interpolant enters.

With \(\beta=\varepsilon/(1+\varepsilon)\), take \(\rho_k=\rho_* /(k+1)^2\), \(d_k=C_4\rho_k\) and \(A_k=\beta(3/2)^kL/(4C_3\log(2/\rho_k))\).
Choose \(\rho_*\) small enough for all contours, \(C_3\rho_*\le\beta/4\), \(d_k\le1/4\) and \(\prod_k(1-d_k)^{-1}\le2\).
The centered maximal estimate follows by disjoint arcs with triple enlargements.
Its exceptions at \(p^k x\) cost \(O(\sum_k A_k^{-1})=O(1/L)\), since integer multiplication preserves probability length.
Each auxiliary label in v95 (14) can meet at most \(1+\lfloor\log_2(16K')\rfloor\) depth tests, so all its pullbacks together cost \(O_{K',B'}(u_l)\).

Starting at a positive label, the cumulative depth bounds are \([p^kL/2,2K'p^kL]\) for \(y\), with \(y\ge(3/2)^k L\).
The relative angular distance \(c_k\) obeys \(1+c_{k+1}\le(1+c_k)/(1-d_k)\), hence remains below \(B_*\).
An enclosed auxiliary label would have depth within factors \(1\pm d_k\) of the center and angular distance at most \((B_*+d_k)u_j\le2(B_*+1)u_l\) from \(p^k x\).
It would satisfy (14), including in the case of coincidence.
The remaining residue sum is integral.
Since \(\log b-y\le-\beta y\) and both positive losses in the exponent are at most \(\beta y/4\), its modulus is \(O(y^2e^{-\beta y/2})<1\) for large \(L\).
Thus a negative main label occurs inside.
Its positive power multiplies depth by \(p\), so growth is at least \(p(1-d_k)\ge3/2\), and the product bounds give the stated invariants.
This contradicts bounded total depth.
A negative start maps by \(x\mapsto px\) into the positive test at \([pL,K'pL]\), whose preimage has the same length.
The result is uniform in \(p\), with bounded \(L\) covered by the trivial length bound.

### Translation and the modified transfer (lines 214–288)

The available length divided by \(D_0\) is at least \(i\), and \(\sqrt{ND_0}/D_0=\sqrt{\log b}\).
Flooring loses at most \(1/D_0\) in this ratio.
Thus \(h/D_0\to\infty\), \(h/N\le1/\sqrt{\log b}\to0\) and \(N\le m=N+h-1<2N\) eventually with \(m\le H\).
All octaves of \(e^{<N}\) obey \(K_0\), since a crossing octave restricted below \(N\) lies in \(I_{N-1}\).
The column estimate with factor \(m/N\le2\) bounds the earlier weighted polynomial even beyond \(N\).
No estimate on the mass of the full list through \(m\) was used.

Subtracting that polynomial from \((m/N)X_m\) gives the coefficients of \((n/N)(x-Je^{<N})_n\).
For each fixed \(0<\alpha_0<1\) the omitted interpolation uses the actual endpoint \(m\), giving
\[
 2M_0 b^{\alpha_0m/N-1}+2e^{m/N}\delta=o(1)
\]
because eventually \(\alpha_0m/N-1\le-(1-\alpha_0)/2\).
Weighting costs a bounded kernel norm times \(m/N\).
Adding these terms and the negative weighted log derivative for \(S\) gives exactly \((n/N)(y-Je^{<N})_n\).
The constant and all orders below \(N\) vanish.
Only first harmonics of surviving columns occur through \(m<2N\).
The shift therefore gives \([z^j]F_i=(1+j/N)e_{N+j}\) for \(0\le j<h\), including \(j=h-1\), without prescribing the next coefficient.

Use [v40 (1)–(4)](../../claims/Yin_C_G0917_v40.md#statement) with \((D_i,m_i,N_i)=(D_0,h,N)\), \(K_i(0)=e_N\ne0\), and the [v95 modification](../../claims/Yin_C_G0917_v95.md#boundary).
The original witnesses use \(\alpha_0=1/2\).
Real Taylor coefficients follow from the conjugation symmetry and real cutoffs.
The product \(B_i\) is inner with \(|B_i(0)|\ge e^{-M}\).
The analytic \(A_i=B_iF_i\) has bounded \(H^1\) norm by boundary integration, using the cost \(M_0/(b\alpha_0\log b)+\delta\) for retained terms.
The main count is at most \(M_0D_0/\alpha_0\).
The additional product has depth at most \(\delta\), with no such count bound.
The log derivatives have at most simple poles at distinct reciprocals after summation.
Actual pole mass is bounded by \(M_0+\delta\), with upper limit at most \(M_0<(\log2)/8\).
The coarser \(M\) cannot be used for that strict comparison.

A lifted pole in a compact rectangle requires \(Ru_j\in[v_-,v_+]\) and distance in turns at most \(T_0/(2\pi R)\le T_0u_j/(2\pi v_-)\).
One may enlarge a degenerate rectangle slightly inside its permitted region.
The auxiliary events have probability \(O_{v_-,T_0}(\delta)\) by the union bound.
For every \(1\le R=o(D_0)\) on any subsequence, \(L/\log b=v_-D_0/R\to\infty\) and \(K'=v_+/v_-\) is fixed.
Thus the angular estimate applies to a box containing any fixed compact set in the open right half-plane.
This requirement is vacuous on bounded subsequences of \(D_0\).
At \(R=D_0\) and \(v_->1\) use \(\varepsilon=v_{-}-1\).
Below the line, \(v_+<1\), a fixed \(v_+<\alpha_0<1\) gives alternative witnesses for this rectangle with the same \(K_i,h,N\) and excludes every retained main pole there.
No exclusion on the line itself is claimed.

I checked why the constant from the transfer is uniform in the final multiple.

1. In [v40's normalization](../../claims/Yin_C_G0917_v40.md#entropy) the holomorphic multiplier with real Taylor coefficients from the Poisson extension bounds the two entries while keeping a positive lower bound \(c\) at zero for the denominator.
   The [entropy collision](../../claims/Yin_C_G0147_v199.md#entropy) uses only combined squared coefficient sum at most two and real coefficients.
   With rounding width \(c/8\), the common shifts have enlargement at most \(3/2\), the intermediate band has arbitrarily small energy, and the discarded tail costs less than \(c/4\) by the threshold choice.
   Thus a bounded-length integer pair has \(\sup_n|[z^n](Q_iA_i-P_iB_i)|<c/2\) for the normalized entries.
   Removing a common monomial and using integrality at zero forces \(Q_i(0)\ne0\).
   This pair is fixed before any multiple of \(D_i\) is chosen.
2. At first disagreement \(j_i<\lfloor C_2D_i\rfloor\) one has \(1\le j_i<h\), \(j_i/N\to0\), and the smaller-scale pole condition for \(j_i\).
   [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) through order \(j_i-1\) suffices because \(\partial Q_i\) has zero constant.
   After multiplying by its binomial product the differentiated error in [v40 (7)](../../claims/Yin_C_G0917_v40.md#error) has quadratic cost \(O(j_i/N)\) through \(j_i\), whereas the leading term has modulus at least \(c\).
   The [regularized division](../../claims/Yin_C_G0917_v40.md#inverse) costs at most \(c/8\) in the coefficient comparison by choosing \(\rho\) close to one first, since each factor's squared error is \((1-\rho)^2/(1-\rho^2)\).
   For fixed \(\rho\) the reciprocal norm is bounded on this subsequence and the differentiated error eventually costs at most \(c/8\).
   The resulting lower bound \(3c/4\) contradicts the collision.
3. The finite and [zero-face](../../claims/Yin_C_G0917_v39.md#zero-face) assertions of v39 use no degree bound on the witnesses.
   The geometric expansion has finitely many weights in any bounded interval and a strict margin for its finite remainder.
   Subtracting earlier localized terms and shifting by \(d_i\) replaces \(N\) by \(N+d_i\) after division by \(1+d_i/N\).
   Squaring the binomial denominator clears the derivative without new disk poles.
   The complete induction passes to the lower rank kernel at the maximal basis scale, including the bounded-scale case where the kernel is zero.
   In the finite induction the last partial group has horizon represented in the kernel of the scale map and uses strictly smaller rank after truncation.
   The [integral localization in v38](../../claims/Yin_C_G0917_v38.md#statement) retains separate Laurent parameters at coincident degrees, so reduction of the Bézout identity modulo each noninverted prime forces unit valuation of the constant.
   The complete case uses v37 exclusion and v36 assertion 1 at smaller scales.
   This yields binomial divisibility of the zero face at \(D_i\) without demanding exclusion there.
4. The same short pair agrees to a length divided by \(D_i\) tending to infinity.
   Discarding exponents whose ratios tend to infinity preserves this after shortening.
   Stabilized signs give homomorphisms on the finite rank ordered group preserving each fixed positive element eventually.
   The integral gcd normalized to least exponent zero specializes with nonzero constant.
   For the reduced denominator \(Q'\), v39 (6) gives initial sign and \(m(Q'_0)=0\) by binomial divisibility and nonnegative integral Laurent measures.
   In [v37](../../claims/Yin_C_G0917_v37.md#statement) the mean error after clearing the denominator and dropping the derivative is \(O(e^{-v l_i/D_i}+D_i/N)\) at real part \(v>0\) for the shortened length \(l_i\).
   Averaging on slightly larger disks controls the compact supremum in mean.
   Keep angles with vanishing compact error and a fixed positive lower bound for the lifted \(B_i\) at \(s=1\).
   Jensen makes the limiting loss in probability arbitrarily small as that lower bound decreases.
   Along a converging sequence of retained phases with no common zero in the limit, extract a locally uniform denominator limit that is not identically zero.
   On a disk isolating an order-\(k\) zero of the limiting \(Q'\), choose the boundary to avoid the zeros of that denominator limit.
   If the limit has \(u\) zeros there and the limiting \(P'\) has none, the counts for the lifted \(B_i,Q'_i,(Q'_i)^2 A_i\) are \(u,k,u+k\).
   Thus \(A_i\) has \(u-k\) zeros there, leaving at least \(k\) actual poles after cancellation.
   The phase laws converge to Haar probability by eventual separation of every nontrivial character, so the open neighborhoods in v37 transfer the strict weighted count inequalities.
   Rectangle-specific witnesses suffice for exclusion.
   For the original witnesses summing all lifts gives \(1/(2\pi D_i)\) per pole against a unit vertical test, canceling the \(2\pi\) in the zero formula.
   The first moment bounds \(m(Q')-m(Q'_0)\) by the lower limit of pole mass.
5. The zero count of \(B_i\) enters only in [v37's boundary estimate](../../claims/Yin_C_G0917_v37.md#blaschke).
   Each zero contributes \(\min(u_j,v/D_i)\) to the mean negative log modulus at radius \(e^{-v/D_i}\).
   The original witnesses therefore give at most \(2M_0v+\delta\).
   For the bounded quotient test \(T_L\) the extra cost \(L\delta\) vanishes first at fixed \(v,L\).
   Taking \(v\downarrow0\) and then \(L\uparrow\infty\) yields \(\int|P'/Q'|\le H_A:=\sup_i\|A_i\|_{H^1}\) for the original numerators.
   All the hypotheses of [v36 assertion 2](../../claims/Yin_C_G0917_v36.md#statement) now hold.
   Zero-width factors violate integrability and positive-width factors would give an extreme coefficient with conjugate moduli \(e^{\pm w}\).
   For the degree \(d\) minimum of an expanding conjugate, reciprocity gives exactly \(d/2\) expanding roots and the house bound gives \(w\ge(\log2)/(4d)\).
   Summing the extreme-coefficient bounds over distinct factor occurrences gives \(m(Q')\ge dw/2\ge(\log2)/8\), a contradiction.
   Hence \(Q'=\pm1\).
6. After cancellation [v40's length estimate](../../claims/Yin_C_G0917_v40.md#length) bounds each numerator coefficient by \(H_A\).
   For \(t\) nonzero terms the integer-frequency inequality and Haar limit give \(\log((t+2)/2)\le26H_A\).
   Thus \(L_*=2(1+H_A)e^{26H_A}\) suffices, even at bounded \(D_i\).
   The shortened length eventually exceeds \(C_2D_i\) for each fixed \(C_2\), covering every integer \(j<C_2D_i\) also for a nonintegral endpoint.

The original witnesses, hence \(H_A\) and \(L_*\), were chosen at \(N\) independently of the later \(B\).
Choose an integer \(B>K_0+L_*\), then \(C_2>1+20M_0q_B\), then take the input sufficiently late for both fixed choices.
Every term from \(N\) through \(N_B\) lies in the transferred sum, contradicting (8).
This proves (1) without any simultaneous threshold over unbounded \(B\) or \(C_2\).

### Infinite list and arithmetic consequences (lines 290–360)

Increasing \(b_0\) to make \(\log b_0>A\) leaves a positive fraction of every horizon for each fixed admissible input.
The same list therefore has bounded octave mass at all scales.
The column estimate gives \(|y_n|\ll K\) and the separate test at \(n\) gives \(|x_n|\le C\).
Bounded \(r_n\) makes \(\sum_{n\ge1}nr_n z^n\) holomorphic in the open disk.
Its germ is the rational function \(-\sum_j w_j\partial D_j/D_j\).
At \(z_*=1/\gamma\) its residue is \(-z_*\sum_{\gamma_j=\gamma}w_j\) and every reflected denominator is regular there.
Thus each combined exterior weight vanishes.
These cancellations give \(r=0\) term by term.
There is no inference of finite support for \(e\).

For [v96 (1), (5)](../../claims/Yin_C_G0917_v96.md#boundary) the whole constant-one germ must be integral.
Dividing by successive binomial powers and negating the next coefficient gives integer exponents of either sign and \(-[z^n]\log Z=(Je)_n\).
The positive Fourier coefficient of \(\log|1-\gamma z|\) is \(-(\gamma^\flat)^n/(2n)\), where \(\gamma^\flat=\gamma/\max(1,|\gamma|)^2\).
Outside the circle use \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on it.
At a circle zero radial convergence in square sum gives the same formula.
The formal power uses \(\gamma^n/n\) in the negative log, giving precisely \(Je=-2\widehat u+r\) on positive indices.
The signed weights from \(X,Y\) are \(+1/b,-1/b\).
Centered Jensen identifies the two unsigned depth sums with \(m(X)+m(Y)\) and \(\sum_i m(P_i)\), with all multiplicities.
Zero-weight factors can be omitted.
An exterior residue gives the required nonzero combined weight.
This deduction requires survival outside the circle, a stronger hypothesis than the nontorsion residue in v96.

If (9) failed, a single finite \(C\) would bound all horizons on a subsequence.
Eventually \(b,\delta\) meet (1) with that \(C\), contradicting exterior survival separately at each such input.
Any quotient of constant-one cyclotomic products preserves integrality and every exterior weight.
A bounded subsequence for the infimum over corrections would allow choosing one correction per input within one of that infimum, giving the same contradiction.
The reflected data are recomputed after correction.

For [v90's unrotated powers](../../claims/Yin_C_G0917_v90.md#orbit) all \(d\) factors are retained at each power.
Their symmetric coefficients are integral.
For \(a=2^j\) the [full-power congruence](../../claims/Yin_C_G0917_v25.md#mixed) gives \(F_{2a}\equiv F_a\bmod 2^{j+1}\) and either ratio is congruent to one.
The [root calculation](../../claims/Yin_C_G0858_v4.md#root-test) has
\(v_2(2^{(j+1)l}\binom{1/a}{l})=l-v_2(l!)\ge1\) for \(l\ge1\), and at odd primes the recursion divides by a unit.
Thus the indicated orientation has an integral root.
Reflection commutes with powering, giving \(x_n=(s_{2an}-s_{an})/(an)\) with no parity factor and no corrections in that formula.
Nontorsion implies \(\mu>0\), since if all conjugates had modulus at most one the full power polynomials would have bounded integer coefficients and only finitely many roots in their union.
The two depth sums are \(2a\mu,a\mu\) with sum at most \(M_0\), and their difference \(a\mu>0\) precludes cancellation of every exterior weight.
Squaring supplies the positive occurrences.
This argument permits collisions, requires no discriminant estimate and does not require \(a\mu\to0\).

For the high frequencies in (10), at scale \(D=2^jH\) the symbol
\[
 D^{-1}\frac{\chi(t/2)-\chi(t)}{t},\qquad t=n/D>0,
\]
extended by zero at nonpositive \(t\), is \(D^{-1}\) times a fixed smooth function supported away from zero.
The kernel costs \(O(1/D)\), summable to \(O(1/H)\) in \(L^1\).
The coefficients telescope to \((1-\chi(n/H))/n\).
Rotation and Poisson smoothing give the same bound after multiplication by \(\lambda^n\) for \(|\lambda|\le1\), including the boundary and the zero list.
Applying the positive-part cutoff at scale \(m\) supplies the derivative weight at bounded additional factor.
For \(m>H\) the low part instead uses the measure at \(H\) with symbol \(\chi(n/H)\) and scalar \(H/m\), so unknown higher coefficients disappear.
For \(m\le H\) use the original tests.
Taking infima gives, for the raw weighted degree \(V\) in [v96](../../claims/Yin_C_G0917_v96.md#costs),
\[
 \sup_m W_m(x)\ll W_H(x)+V/H,\qquad
 W_H(x)^2\le \frac43\sup_{1\le T\le H}\sum_{n\in I_T}|x_n|^2 .
\]
The second inequality uses the weighted polynomial density at each scale and the squared geometric sum.
For the uncorrected powers \(V=2d/a\), so \(H=\lceil cd/a\rceil\) costs at most \(2/c\) in the first error term.
Both divergences in (10) follow.
For general (9) take \(H=\lceil cV\rceil\), counting \(|c_i|\) for each root and the full degrees of any further cyclotomic numerator and denominator with weight one.
The cutoff can then depend on the corrections.
For arbitrary horizons the octave bound through the horizon together with a bounded quadratic tail in v90 (18) would bound every octave, hence every \(W_m\), without any exterior interpolation bound.
This comparison supplies no assertion at an arbitrary smaller cutoff with its tail uncontrolled.

### Dependencies, source completeness and limits

The needed inputs are v105 (1)–(3), its column and kernel estimates, the listed portions of v95 with the contour of v34 and the modified v40 transfer, v96 through its boundary identity, and the full-power root and reflection calculation in v90.
The corresponding arguments and precise uses are bound below.
In particular the proof never invokes the total-mass conclusion of v95, its smoothing through the first quarter, the determinant lower bounds or the divergence conclusion of v90.
The v105 proof imports arguments from v90 under the changed norm bounds.
It does not assume the common measure in v90 (1).
There is no return from those inputs to v106.

I found adequate source identification and applicability for the substantive inputs.
After my own checks I used earlier findings only for the unchanged passages and source inspections identified below.
R1689 covers the v105 input and supplies no verdict on v106.

* [R1638](Yin_R_G1638_v1.md#finding) covers the v90 bands through the final character estimate and the unrotated computation.
  I used [Wil74, Theorem 1 at modulus one](../literature/Wil74/Yin_U001.md#prime-product) for the prime product and [San20 v5](../literature/San20/Yin_U001.md#local-regularity), Propositions 7.1 and 8.1 and Lemmas 2.4, 3.5, 3.7(i), 3.8(i) and 4.2, at the finite-group scope in v90 and C0147 v211.
  The [R1516 source qualifications](Yin_R_G1516_v1.md#source-checks-and-limits) retained in R1638 apply here, including equal smoothing parameters, the growth upper bound, the threshold using \(m_G(lX)\) and restriction to a positive-mass translate.
  None changes the exponents above.
  The graph and minimum-growth arguments are proved locally in C0147 v208 with the Tao08 and Pet12 identifications there.
  The local damping calculation fixes the circle phase directly, avoiding the JKS24 Lemma 2.11(1) discrepancy recorded in R1638.
* [R1648](Yin_R_G1648_v1.md#finding) covers v95 (3), (9), (12)–(14) and the modified transfer.
  Its locator observation at line 84 is resolved in the inspected text by the link to [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint).
  I used [R1557](Yin_R_G1557_v1.md#finding) at the v34 contour, including Sha23 Theorem 7.43 for the oriented count and Tao06 §1 for the covering argument.
  [GMR18 v2 §7](../literature/GMR18/Yin_U001.md#gmr18-u001) gives the finite Blaschke derivative and [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) gives the positive disk kernel and harmonic reproduction.
* [R1562](Yin_R_G1562_v1.md#finding) covers v40 and its uses of C0147 v199 and C0917 v36–v39.
  I retain its algebra and [Boy81 §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) source inspection for the integral measure-one factorization after clearing monomials.
  The [disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) counts orders on disks with strict boundary inequality.
  The [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) is strict with zero and one excluded.
  [Dim19 v1, Theorem 1](../literature/Smy08/Yin_U001.md#smy08-house) applies to a monic irreducible noncyclotomic minimum of degree \(d>1\).
  [JKS24 v2, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) has constant \(1/26\) and denominator \(k+1\) for ordered frequencies starting at rank one, with the long average equal to the period integral here.
* I compared [R1649](Yin_R_G1649_v1.md#finding) for v96 (5) and R1638 for the power orientation.
  I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for total logarithmic measure and centered Jensen with boundary zeros.
  [MP10, Theorem 1.1(ii)](../../claims/Yin_C_G0345_v206.md#congruence) applies to the integral companion matrix at exponent parameter \(j+1\), reversing the characteristic polynomials.
  The prime-power congruence and the witness-one case of PS24 v1, Theorem 1.1 and Proposition 1.2, also have direct local proofs.

I accepted established external inputs at the recorded statement and application scope.
I made no new whole-source proof audit, priority determination or proof-assistant verification.
The result gives necessary divergence on the stated hypothetical families.
It supplies neither such a family nor a uniform positive Mahler gap under the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v106 statement](../../claims/Yin_C_G0917_v106.md#statement) | All hypotheses, (1), quantifiers, octave scope, infinite consequence and announced application. |
| [Finding](#finding) | [v106 first crossing](../../claims/Yin_C_G0917_v106.md#bounds) | All of (2)–(3), analytic extension with real coefficients, unsigned pole clearing, endpoint coefficient and weighted column bounds. |
| [Finding](#finding) | [v106 exact recovery](../../claims/Yin_C_G0917_v106.md#removal) | Both multiplier errors, density identity, inclusive endpoint, scaling, uniform cost and use of v105 in (4)–(5). |
| [Finding](#finding) | [v106 two crossings](../../claims/Yin_C_G0917_v106.md#spacing) | Failure sequence, integer endpoints, (6)–(8), possible equality, zero mass, lower scale and available length. |
| [Finding](#finding) | [v106 angular restriction](../../claims/Yin_C_G0917_v106.md#angles) | Replacement of unweighted data, residue sign, contour, exceptional sets, both signs, repeated labels and varying power. |
| [Finding](#finding) | [v106 translation](../../claims/Yin_C_G0917_v106.md#transfer) | All witness estimates and orders, exact congruence, every pole condition and subsequence, replacement witnesses, uniform length and contradiction. |
| [Finding](#finding) | [v106 infinite list](../../claims/Yin_C_G0917_v106.md#infinite) | Fixed data, arbitrarily large horizons, bounded coefficients, actual residues and combined weights. |
| [Finding](#finding) | [v106 applications](../../claims/Yin_C_G0917_v106.md#application) | Integral germ, exterior survival, uniform corrections, (9)–(10), dyadic root, finite and general degree scales, final comparison and limits. |
| [Finding](#finding) | [v105 local implication](../../claims/Yin_C_G0917_v105.md#statement) | Uniform (2) for the shortened integer list and the weighted quadratic estimate. No tail assertion is needed. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Convention (1), separate complex measures, free frequencies, norm and pointwise bound. |
| [Finding](#finding) | [v105 kernels](../../claims/Yin_C_G0917_v105.md#bands) | Analytic extension (3), positive band, dilations, exact low coefficients and (4). |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Column sum at every scale and reduction (5)–(6) to an earlier octave. |
| [Finding](#finding) | [v105 cutoffs](../../claims/Yin_C_G0917_v105.md#sieves) | Both accuracy bounds in (7) and the uniform second sieve bound. |
| [Finding](#finding) | [v105 norm loss](../../claims/Yin_C_G0917_v105.md#larger-band) | Both bounds in (8), extraction, smoothing parameters, dimension and covering costs. |
| [Finding](#finding) | [v105 final argument](../../claims/Yin_C_G0917_v105.md#finish) | Passage to (2) through v90 at changed costs and the converse column estimate. |
| [Finding](#finding) | [v95 exterior data](../../claims/Yin_C_G0917_v95.md#lists) | Finite lists, occurrence counts, inverse phases, depth and power conventions. |
| [Finding](#finding) | [v95 shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Equation (3), Poisson modulation and the log derivative before (4), with changed weights and horizons. |
| [Finding](#finding) | [v95 approximation](../../claims/Yin_C_G0917_v95.md#spacing) | Equation (9) only, separating the depth error from the main count. |
| [Finding](#finding) | [v95 angular argument](../../claims/Yin_C_G0917_v95.md#angles) | Proof of (12) from the analytic and residue inputs onward, including (13)–(14), rechecked under the replacement hypothesis. |
| [Finding](#finding) | [v95 transfer modification](../../claims/Yin_C_G0917_v95.md#boundary) | Full two-product extension of v40 (4), unique use of degree, boundary test and order of limits. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | Maximal measure, (5)–(8), near and far factors, common radius and forbidden labels. |
| [Finding](#finding) | [v34 contour integral](../../claims/Yin_C_G0917_v34.md#balance) | Length and exponential estimate (9), thresholds and angular recursion used through v95. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Conditions (1)–(4) with v95 replacing the degree assumption, including bounded scales and rectangle choices. |
| [Finding](#finding) | [v40 short pair](../../claims/Yin_C_G0917_v40.md#entropy) | Normalization, real collision, nonvanishing constant and selection before the fixed multiple. |
| [Finding](#finding) | [v40 first disagreement](../../claims/Yin_C_G0917_v40.md#error) | Earlier horizon, differentiated product, small error and integer leading term. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Regularized inverse and order of choices for all fixed multiples. |
| [Finding](#finding) | [v40 limiting quotient](../../claims/Yin_C_G0917_v40.md#limit) | Truncation, integral gcd, sign stabilization, zero face and separate uses of original and alternative witnesses. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Haar and integer-frequency bound (9) for a constant independent of the multiple. |
| [Finding](#finding) | [v39 pole condition](../../claims/Yin_C_G0917_v39.md#statement) | Subsequences and the horizons in (1)–(7), including bounded scales. |
| [Finding](#finding) | [v39 finite induction](../../claims/Yin_C_G0917_v39.md#finite) | Earlier coefficients, terminal horizon and bounded binomial product at the first discrepancy. |
| [Finding](#finding) | [v39 divisibility](../../claims/Yin_C_G0917_v39.md#zero-face) | Zero face from smaller-scale exclusion only, using the complete case and translation. |
| [Finding](#finding) | [v38 localization](../../claims/Yin_C_G0917_v38.md#statement) | Equivalence (2) including integer content, grading and valuation argument. |
| [Finding](#finding) | [v37 limit](../../claims/Yin_C_G0917_v37.md#statement) | Pole exclusion and mass with no degree bound, derivative error, actual pole counts and lift normalization. |
| [Finding](#finding) | [v37 boundary integral](../../claims/Yin_C_G0917_v37.md#blaschke) | Single-factor log mean, bounded quotient test and vanishing extra depth. |
| [Finding](#finding) | [v36 denominator](../../claims/Yin_C_G0917_v36.md#statement) | Coprimality, assertion 1 in v39 and assertion 2 after the line, mass, zero face and integrability checks. |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Two differences after (7) for smooth symbols and the truncated positive part only. |
| [Finding](#finding) | [v29 modulation](../../claims/Yin_C_G0917_v29.md#endpoint) | Equation (12), translations and the two Poisson shifts. |
| [Finding](#finding) | [v29 log derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Normalization and boundary integral following (8). |
| [Finding](#finding) | [v29 Parseval](../../claims/Yin_C_G0917_v29.md#spacing) | Weighted sum and Fejér error in (17). |
| [Finding](#finding) | [v90 occupation](../../claims/Yin_C_G0917_v90.md#interior) | One-sided test through (6)–(7) with the changed band extension. |
| [Finding](#finding) | [v90 prime cutoffs](../../claims/Yin_C_G0917_v90.md#sieve) | Divisor identities, plateaus and parameters in (8)–(9). |
| [Finding](#finding) | [v90 finite group](../../claims/Yin_C_G0917_v90.md#smoothing) | Energy, cyclic sampling and (11)–(13) at the larger norm. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Nonzero rounding, gcd paths, progression errors and support through (16). |
| [Finding](#finding) | [v90 primitive sums](../../claims/Yin_C_G0917_v90.md#recovery) | Shifted classes, divisors, errors and projection factors of (17). |
| [Finding](#finding) | [v90 final norm](../../claims/Yin_C_G0917_v90.md#contradiction) | Entropy exclusions, reciprocal sum, fixed interval and separated kernels. |
| [Finding](#finding) | [v89 witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Proof of (6) at exponent two on even real tapered data. |
| [Finding](#finding) | [v96 germ](../../claims/Yin_C_G0917_v96.md#statement) | Constant-one integral germ, real exponents and unsigned measure requirements, with exterior survival. |
| [Finding](#finding) | [v96 weights](../../claims/Yin_C_G0917_v96.md#costs) | Boundary logarithm and total weighted degree before cancellations. |
| [Finding](#finding) | [v96 identity](../../claims/Yin_C_G0917_v96.md#boundary) | Euler integrality, Jensen depths and (5) through the coefficient computation only. |
| [Finding](#finding) | [v90 powers](../../claims/Yin_C_G0917_v90.md#orbit) | Full multiplicities, integral root, reflected Fourier coordinates and comparison with (18) only. |
| [Finding](#finding) | [v25 prime powers](../../claims/Yin_C_G0917_v25.md#mixed) | Equation (16) and integral extraction for the dyadic unrotated ratio. |
| [Finding](#finding) | [v22 Euler product](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial division and uniqueness. |
| [Finding](#finding) | [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy) | Digit bounds, common shifts and rounding collision only, before exactness. |
| [Finding](#finding) | [C0147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Norm pairing, graph and minimal growth through (3). |
| [Finding](#finding) | [C0147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) | Nonpositive spectrum, damping and telescoping for ordered complete blocks. |
| [Finding](#finding) | [C0147 v211](../../claims/Yin_C_G0147_v211.md#smoothing) | Bohr intersection and difference covers with the interval of v90. |
| [Finding](#finding) | [C0147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy on the prime-order subgroups and projection bound. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence, including the exterior-power proof at two. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one and prime-by-prime sufficiency for the full power quotient. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#local-regularity) | Finite smoothing and density at the v5 statement scope with the recorded qualifications. |
| [Finding](#finding) | [Wil74 U001](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one for the ordinary and tilted prime products. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel, total mass and harmonic reproduction. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary derivative with multiplicities and constant rescaling. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and integer period conversion for the final length. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Zero counts on disks with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold and reciprocity for the two uses in v36. |
| [Finding](#finding) | [Dim19 via Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-house) | Theorem 1 of v1, degree and exponent for the house bound. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability torus and total logarithmic measure. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with multiplicities and boundary zeros. |
