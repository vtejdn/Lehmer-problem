---
author: Yin
---

# Independent whole-proof review of the interpolation bounds in G0917 v160

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [v160 (2)–(4)](../../claims/Yin_C_G0917_v160.md#statement) under the two stated sets of hypotheses, with (4) restricted to each fixed lower bound \(G\ge b>0\).**
I found no mathematical gap, unresolved premise or necessary source correction.
For the given interval and exterior data, a single exceptional set works for all eligible real lists and all choices of the integers, including both tests when (4) applies.
The proof uses the positive density available **before** thinning in each block.
The final existence statements about spaced sets in v150 and v158 alone would not justify the choice of a residue class in v159.

At 2026-12-13T12:01 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I worked outside development and repair, with the fixed text, the review brief, local rules and necessary mathematical inputs, without proposer discussion or defense.
I inspected all 166 lines of the working candidate, 10,004 bytes, SHA-256 `2D4A71B7F13ECA658775BF1FCF1FDF92B9F6E4874270D494A35817F8B63A25E9`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately.
I formed my findings on the proof and dependency premises before consulting prior project findings.
This review makes no adoption decision.

### Parameters, congruence and scope, lines 10–58

Write \(C_*=C\) for the short arcs and \(C_*=4\) for the bounded count, so \(M=\lceil C_*N\rceil\).
When \(G\ge1\), \(H=N=L/G\to\infty\), hence \(\log N=o(H)\).
When \(G<1\), \(H=L\) and \(\log N=\log L+\log(1/G)=o(H)\).
These bounds allow crossings of \(G=1\) and arbitrarily slow divergence of \(N\).
In both regimes \(\log Y=L+\log G\sim L\), \(M=e^{o(L)}<Y\) eventually and \(qR/Y\le e^{(-3/4+h+o(1))L}=o(1)\).

Both lists are finite and conjugation invariant with multiplicities and positive maximum exterior depth \(g\).
Reflection fixes all nonexterior entries and takes \(e^{u_i+\mathrm i\vartheta_i}\) to \(e^{-u_i+\mathrm i\vartheta_i}\) on the exterior.
Thus the real displacement is \(r_l=f_l-y_l\) with the full denominator \(l\), every divisor and every exterior occurrence, even at coincident powers.
When \(f_{pn}\) is integral, the new congruence is equivalent to the lift condition of [v151](../../claims/Yin_C_G0917_v151.md#statement).
Here \((Kx)_n+r_{pn}\in\mathbb Z\) itself suffices at every \(1\le n\le M\).
No polynomial realization, integrality of \(f_{pn}\) or degree preservation is required.
The comparison with v151 replaces \(\sqrt{H/\log(2M/H)}\) by \(\sqrt H\) for the interpolation bound.

### Short arcs and every starting prime, lines 63–80

I checked [v158](../../claims/Yin_C_G0917_v158.md#data) with \(\mu\le M_0\), fixed \(m\ge1,M_0>0\), \(\sigma=1/(40(m+1))\), \(h=\sigma/10\), \(\tau=\sigma/8\) and its fixed \(C,c,J\).
The arcs of radius \(cg/L\) cover the unpowered angles for \(u_i>u_*\), where \(0\le u_*\le\tau g\).
The omitted mass must satisfy \(\mu_*\exp(3CLu_*/g)=o(1)\), including entries at equality in the cutoff.
For \(u_*=0\) the omitted list is empty.

Use \(D_0=\lfloor\epsilon_0 L\rfloor\) for the divisor cutoff here, distinct from the later sieve level.
By [v123](../../claims/Yin_C_G0917_v123.md#means), \(\sum_{\ell\le D_0,\ \ell\ {\rm prime}}\log\ell\le K_0 D_0\) eventually, so \(0<\epsilon_0<\sigma/(2K_0)\) suffices for the prime product \(Q\).
Box approximation of the centers followed by multiplication by \(Q\) gives one \(q\) with \(\log q\le(4m+1/2)\sigma L+o(1)<L/4\).
The integer lifts are divisible by every squarefree \(d\le D_0\).
The residuals satisfy \(|\phi_i|\le e^{-3\sigma L}\) and \(|\phi_i-\phi_A|\le cqg/L\) for the assigned center \(A\).
The latter controls a difference and does not require the center itself to have residual at most \(cqg/L\).
Uniqueness gives opposite residuals for conjugates and zero at real labels.
Thus (6) of v158 is real and smooth on \([-R,R]\), with the correct retained phases at every integral prime shift.

For \(c_0=1/(4\cdot24^m)\), subtracting the first index in the most occupied box leaves at least \(3c_0CN-1\) differences in \([c_0CN,CN]\).
The angle error is at most \(\pi/12+2Cc\le5\pi/36<\pi/6\).
The sums through \(M\) of the reciprocal divisor sums \(F(n)\) and their tails above \(D_0\) are at most \(2M\) and \(M/D_0\).
Hence a fixed large bound on \(F\) and tail bound \(D_0^{-1/2}\) preserve positive density.
Since \(n\le CN\) even after rounding \(M\), \(png\le2CL\).
The divisors of \(pn\) are \(d,pd\) with \(d\mid n\).
Integrating between log radii bounds the total omitted terms by
\[
 2\mu_*e^{2CLu_*/g}(1+1/p)F(n)
 +2M_0e^{2CL/D_0}\big(D_0^{-1/2}+F(n)/p\big)=o(1).
\]
This covers all divisors containing \(p\), also when \(D_0>M\).

For \(E=\{i:u_i>u_*,\ u_i/g\ge\tau\}\) there is a maximum-depth label and \(|E|\le M_0 e^L/\tau\).
In v158 (7), \(1\le B\le1/\sigma\) follows from \(\gamma_i\ge2\sigma\) and \(\gamma_i\le1\) at maximum depth.
With \(t=np_0g/L\in[c_0C,2C]\), \(c_0C\ge100/h\) and \((h/100)c_0C\ge m+1\), the window contains \(m\) successive orders with \(hk\ge100\) and \(k\le J=\lceil3C/\sigma\rceil\).
At the maximizing label, \(ta_i-k(\gamma_i-h/2)\ge-(h/100)k\), and all such expressions are nonpositive.
Adding \((k-1)\log n-\log p_0=-L+o(L)\) to the log mass gives
\[
 -(0.51hk+1)L+o(L)\le\log D_{n,k}\le-0.50hkL+o(L).
\]
This leaves the claimed bounds with coefficients \(0.56,0.48\) in (8).

For either sign and every retained divisor the rate \(z=n(\pm qu_i+\mathrm i\phi_i)/d\) satisfies \(R|z|=o(1)\).
For \(i\in E\) and \(w=p_0+qs\), terms with \(j\ge1\) derivatives on \(1/w\) cost \(O_m(1/L)\) in total relative to \((n|\lambda_i|)^k\) in the multiplier since \(q/(wn|\lambda_i|)\le1/(wnu_i)\ll_m1/L\).
The positive term at \(d=1\) yields \(n^{k-1}\lambda_i^k/p_0\) times the initial exponential up to relative \(o(1)\).
The other terms lose \(O(e^{-c_0 C\tau L/2})\) in their exponential, sufficient even after summing \(O(D_0)\) divisors.
For retained depths below \(\tau g\), integration of the paired exponentials gives a factor \(2u_i/d\) in the bound and a derivative rate at most \(ne^{-2\sigma L}/d\).
Their total divided by \(D_{n,k}\) is \(O(M_0 n^k e^{-(2\sigma-\tau-0.56h)kL})=o(1)\).
This checks the additive normalized error in (9) independently of the multiplicities.

For each fixed center group, [v157 (2)](../../claims/Yin_C_G0917_v157.md#variance) uses unit weights per occurrence and samples \(np_0g\) at spacing at least \(G\).
The mean has derivative \(V\) and the third central moment gives \(|V'|\le V\).
On disjoint right cells of length \(\min(1,G)\) the variance stays above its sampled value divided by \(e\), and its integral is at most one.
Since \(M\min(1,G)\ge CH\), the cut \(V_A\le H^{-1/2}\) in all groups removes \(O_m(M/\sqrt H)\) indices.
Thus the relative power errors in v158 are \(O_m(H^{-1/4}+c/L)=o(1)\) through the fixed order \(J\), using \(|z_A|\ge\tau qg\).
The same \(w_A,z_A\) serve throughout the window and \(\Re w_A\ge T_A/2\ge |w_A|/2\).

I checked [v157 (1)](../../claims/Yin_C_G0917_v157.md#powers) without any comparability between the groups.
In a putative vanishing sequence the highest radius class of positive limiting share at one order is at most the lowest at the next, by the extra factor of the radius ratio.
With \(s\) classes of sizes \(r_j\), at most \(s-1\) orders are mixed.
Without \(r_j\) consecutive orders occupied solely by some class \(j\), at most \(s-1+\sum_j(r_j-1)<m\) orders are possible.
Within such a run a label present once controls the class throughout because the within-class radius ratios have finite positive limits.
After normalization the other classes vanish, and the shifted Vandermonde determinant on distinct limiting bases is nonzero.
The sector condition prevents cancellation of the merged coefficient at the reference base.
This gives a fixed positive fraction of the actual weighted mass at the successful order.
The power errors above then give \(|S_{n,k}|\gg_m1\), and pigeonholing at most \(J\) orders leaves \(\gg_m M\) indices above \((c_0/2)M\) at every \(p_0\).

### Bounded count and usable starting primes, lines 66–83

I checked [v150](../../claims/Yin_C_G0917_v150.md#data) with fixed \(0<\alpha\le1\), \(\mu\le g^\alpha\) and at most \(m\) occurrences with \(u_i\ge\alpha g/8\), including equality.
There is at least one such occurrence.
Taking \(D_0=\lceil8/\alpha\rceil\) and multiplying the box difference by \(D_0!\) preserves all small divisors and gives \(|\phi_i|\le e^{-4\sigma L}\), \(\log q\le4\sigma mL+O_{\alpha,m}(1)<L/4\).
The envelope in v150 has slopes in \([\alpha/8,1]\), \(F(1)\le-6\sigma\) and \(F(3)\ge0\).
Thus the band about \(F(t_0)=-h\) lies in \((1,3)\), with \(F\) between \(-5h/4\) and \(-3h/4\).
Here \(N_0=L/(gp_0)\in[N/2,N]\), so \(t=n/N_0\) in the band gives \(M/20\le n\le M\) eventually and \(\log D_n=LF(t)+o(L)\).

For [C0901 v29 (2)](../../claims/Yin_C_G0901_v29.md#prime) set \(X=\lfloor Y\rfloor\) and \(A=\log X\).
For each deep pair put \(\theta=(\vartheta_i-\vartheta_j)/(2\pi)\).
Test only pairs with \(\|\theta\|\ge1/(8X)\), discarding a prime when \(\|p_0\theta\|\le N^{-1/2}\).
I checked the truncated logarithmic mean uniformly over these pairs.

* The total prime weight before normalization is asymptotic to \(X\) by [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one, removing \(O(\sqrt X A^2)\) for proper powers.
  Truncation at \(3\log A\) gives Lipschitz constant \(A^3\), hence Fejér error \(O(A^3\log(2T)/T)=o(1)\) with \(T=\lceil A^{12}\rceil\).
  When every reduced denominator \(d\) lies in \([A^{100},X/A^{100}]\), the error of approximation is at most \(1/(d\lfloor X/A^{100}\rfloor)\le d^{-2}\).
  [Vau77, Theorem 1 (2)](../literature/Vau77/Yin_U001.md#prime-exponential-sum) at \(X,2X\) with one frequency gives \(O(XA^{-40})\) per mode, including the seventh logarithmic power.
  Summing \(2T\) normalized errors with coefficients \(O(1+\log A)\) costs \(o(1)\), and the constant mode is bounded by the integrable logarithm's mean.
* A smaller denominator gives \(\theta=b'/r+\beta\) reduced in its rational part, \(r\le2A^{112}\), \(X|\beta|\le2A^{100}\).
  On reduced classes the absolute error with exponent 400 in Ked07 costs \(O(A^{112+103-400})\) after partial summation, since variation is \(O(A^{103})\).
  Periodicity bounds the drift average when \(X|\beta|\ge1/8\), including \(r=1\).
  For smaller drift the average starting at a nonintegral \(y\) is at most \(O(1)+\log(1/\|y\|)\) by the distance bound for \(\|y\|>4X|\beta|\) and integration of level sets otherwise.
  Averaging the latter logarithm on unit classes costs at most \(\log(2\pi)\) by \(|\Phi_r(1)|\ge1\).
* At distances below \(z\le A^{-3}\) the nearest numerator is coprime to \(p\) by the lower bound on \(\|\theta\|\).
  Distinct reduced fractions in length \(2z/X\) have separation at least \(1/(4X^2)\).
  Integrating the resulting count \(1+8Xz\) with maximum weight \(O(A/X)\) costs \(O(A^2/X+A^{-2})\) up to truncation at \(\log(8X)\).

Consequently each prime discarded by a tested pair in \((X,2X]\) contributes at least \((\log N)/2\) before multiplication by its normalized weight \(\gg\log Y/Y\), as \(\log N=o(\log Y)\).
The union over at most \(m^2\) pairs costs \(O_m(Y/((\log Y)\log N))\), including \(O(1)\) differing endpoints.
At a usable prime, bounded \(N_0\|p_0\theta\|\) along a subsequence forces \(\|\theta\|<1/(8X)\) eventually since otherwise the product exceeds \(\sqrt N/2\).
There is then no wrap and \(\|\theta\|=O(g/L)\).
With bounded \(L(a_i-a_j)\) this gives \(\lambda_i-\lambda_j=O(qg/L)\) and ratio tending to one.

In [v150 (6)](../../claims/Yin_C_G0917_v150.md#mean), divergent scaled angular separation gives normalized mixed terms \(O(1/(N_0\|p_0\theta\|))\) by the bounded variation of the log-concave amplitude product.
Divergent scaled depth separation gives \(O(1/|L(a_i-a_j)|+1/N_0)\) by the integral and variation of the exponential majorant.
Within each remaining group the ratio to a representative \(j\) is
\[
  (\lambda_i/\lambda_j)^2
    \exp\big(t[L(a_i-a_j)+2\pi\mathrm i N_0\langle p_0\theta\rangle]\big)
\]
at integral \(n=tN_0\), using the centered representative in turns.
Along the extracted subsequence these ratios converge uniformly on the samples to exponentials taking value one at zero.
Each limiting group sum is therefore entire and nonzero at zero.
The finitely many zeros of these sums in \([1,3]\) leave a common subinterval inside the limiting band.
At every sample there, a maximizing label has a group representative whose amplitude is bounded below.
Thus the separate squared group moduli have positive mean and the mixed terms cannot cancel it in the limit.
The subsequence contradiction is uniform since failures tending to zero could be chosen diagonally with \(G/L\) and \(\log^+(1/G)/L\) tending to zero.
Bounded \(|S_n|\le m\) then gives positive density, preserved by a sufficiently large fixed bound on the reciprocal divisor sum.

For these \(n\), \(nwg\le4L\) on the real progression.
The omitted shallow entries and divisors \(d>D_0\) cost \(O(\mu e^{\alpha L/2}(1+\log(pn)))=o(1)\) at prime samples.
Conjugation and the integer lifts give real smooth phases with the required retained values.
The multiplier \(z^2-2qz/w+2(q/w)^2\) has leading term \(n^2\lambda_i^2\) for the positive exponential at \(d=1\), with relative error \(O_\alpha(1/L)\).
Here \(R|z|=o(1)\), and the other terms lose \(O(e^{-\alpha L/16})\) compared with their corresponding positive exponentials.
This yields the uniform additive \(o(1)\) in \(P_n''/D_n=S_n+o(1)\) of v150 (7).

### Selection and both covers, lines 72–96

In the two cases let \(D_n^*\) be \(D_{n,k}\) or \(D_n\), respectively.
On the dense set just obtained the individual derivative moduli lie between \(c_* D_n^*\) and \(C'_*D_n^*\) with fixed positive constants.
For \(n<j\), the common order and the depth lower bound on the leading terms give
\[
  D_n^*/D_j^*\le e^{-\xi G(j-n)},\qquad
  \xi=\tau\ \text{or}\ \alpha/8,
\]
by comparing the same positive summands or following a maximizer.
Choose \(A_0\ge1\) so \(C'_*/(e^{\xi A_0}-1)\le c_*/2\).
On **any** subset with the specified gaps, all earlier terms together contribute at most \(c_*D_j^*/2\) for the last active \(j\).
This gives constant sign by continuity and fixed comparability on the entire real interval, including singleton supports.
For the arcs, \(1/3<0.48<0.56<2/3\) and \(\log R=hL+o(1)\) put \(\lambda=D_{j,k}\) in the required range.
For the bounded count, the margins \(hL/4\) absorb the \(o(L)\) and constant factors to give the stated curvature bounds and comparability to \(|P''(0)|\).

Take \(0<\eta,\delta<1\) valid for the chosen case and \(a=\lceil A_0\max(1,1/G)\rceil\).
Then
\[
  c_-H\le M/a\le c_+H,\qquad
  c_-=\frac{C_*}{A_0+1},\qquad c_+=\frac{C_*+1}{A_0}.
\]
Thus [v159](../../claims/Yin_C_G0917_v159.md#selection) applies with its step \(h\) equal to \(a\), even for unbounded \(a\).
For \(D'=2^j\), counting common multiples and bounding each gcd by the sum of common divisors give mean square \(\le4\sum_{d\le2D'}1/d\ll 1+j\) for \(r_j\).
The simultaneous cuts \(r_j\le A'(1+j)^2\) cost \(O(M/(A')^2)\), leaving at least \(\delta M/2\) for fixed large \(A'\).
One residue modulo \(a\) therefore supplies \(u=\lfloor\kappa M/a\rfloor\) indices for \(0<\kappa\le\delta/2\).
With \(0\le n_0<a\), their \(n=n_0+a t_n\) have \(0\le t_n\le2u/\kappa\) eventually.
No union over progressions or choices depending on \(x\) enters.

At \(W_M(x)\le c_{\rm net}\sqrt u\) each required measure can be chosen with cost at most \(2c_{\rm net}\sqrt u\) by approximation to the infimum.
The separate cutoff \(l=n\) gives \(|x_n|\le W_M(x)\), so bands \(D'>u^{3/4}\) together cost \(O(u^{-1/4}(1+\log u)^2)=o(1)\) per coordinate.
For each remaining band \(l=\lfloor M/D'\rfloor\) covers every integral \(n/d\) in use, and
\[
  \frac ln\mu_{\rm M}(d)\widehat\nu_l(n/d)
       =\frac{\mu_{\rm M}(d)}d x_{n/d},\qquad \frac ln\le\frac1{\eta D'}.
\]
For the measure variable \(x'\), take \((y,z)=(n_0 x',a x')\), so \(\mathrm e(-(y+t_n z)/d)=\mathrm e(-(n/d)x')\).
Allowing \(y,z\) to vary independently only enlarges the set of vectors.
With \(Q'=(2D')!\) and \(T'=\lceil2u/\kappa\rceil\), the frequencies in \(y/Q',z/Q'\) have integer magnitudes \(Q'/d,t_nQ'/d\) bounded by \(Q',T'Q'\).
The [v143 grid](../../claims/Yin_C_G0917_v143.md#grid) at length \(s\) reproduces \(|j'|\le s\), including zero, since no other mode in \([-2s,2s]\) is congruent modulo \(5s\).
The kernel bound \(O(s/(1+s^2\|t\|^2))\) gives a bounded average of absolute grid weights, hence a bounded product in the two coordinates.
One may integrate using the Borel representative of the circle variable in \([0,1)\).
Individual weights need only be measurable and the reconstructed phases descend to the circle by \(d\mid n\).
Taking signed real and imaginary parts and zero gives \(O_\kappa(u(Q')^2)\) atoms of normalized norm \(O_{\eta,\delta}((1+j)^2 2^{-j})\).

Independent sampling divides the mean squared error bound by the sample count because the centered cross terms vanish.
With v159's \(s_j=\lceil A_1 c_{\rm net}^2u(1+j)^8 4^{-j}\rceil\), large fixed \(A_1\) gives error at most \(\epsilon/(4(1+j)^2)\).
Counting multisets of \(s_j\) samples from \(D'_j\) atoms costs at most \(s_j\log(e(1+D'_j/s_j))\) in log count.
Summing and using \(\log Q'\le2D'\log(2D')\) gives total log count
\[
 O_{\eta,\delta,\epsilon,\kappa}(c_{\rm net}^2\log(2/c_{\rm net})u)
     +O_{c_{\rm net},\eta,\delta,\epsilon,\kappa}(u^{3/4}(1+\log u)).
\]
Indeed \(u\) cancels from the bound on the atom count divided by \(s_j\), the series with terms \((1+j)^9 2^{-j}\) converges and the last error pays for the ceilings.
The retained radii sum to less than \(\epsilon/2\).
This gives log count at most \(\epsilon u\) for small fixed \(c_{\rm net}\) and large \(u\), independently of \(M/H\).
Since \(u\ge\kappa c_-H/2\) eventually, \(c_1\le c_{\rm net}\sqrt{\kappa c_-/2}\) suffices.

When \(G\ge b\) for fixed \(b>0\), take \(A_b=2(A_0+1)\max(1,1/b)/\kappa\).
Then \(M/u\le2a/\kappa\le A_b\) and \(\log(2M/u)=o(u)\).
For [v143 (1), second row](../../claims/Yin_C_G0917_v143.md#derivative), the matrix taking \(v_l=(l/M)x_l\) to \((Kx)|_I\) has entries \(T_{nl}=(M/n)\mu_{\rm M}(n/l)\) for \(l\mid n\) and zero otherwise.
Pairing with the partial isometry from the singular vector pairs shows that \(\sum_i s_i\) is at most the sum of column norms, bounded by \(2M/\eta\) by counting multiples.
Sampling the \(O(M)\) grid vectors \(\lfloor d_0u\rfloor\) times at threshold \(B_1\le c_{\rm der}\sqrt u\) costs \(O_{A_b}(d_0\log(2/d_0)u)\) in log count and leaves Euclidean error at most \(r\sqrt u\) with \(r=O_{A_b}(c_{\rm der}/\sqrt{d_0})\).
After normalization, axes \(r s_i\le\epsilon/2\) cost together at most \(\epsilon/2\) in radius.
Packing the remaining ellipsoid at separation \(\epsilon/2\) costs at most \(\sum_{rs_i>\epsilon/2}\log(6rs_i/\epsilon)\ll rM/(\eta\epsilon)\) in log count.
The disjoint open balls of radius \(\epsilon/4\) lie inside the \(3/2\) dilate since the projected ellipsoid contains a ball of radius \(\epsilon/2\).
If no axes remain, zero suffices.
Choose \(d_0\) and then \(c_{\rm der}\) small to give each stage at most \(\epsilon u/2\) in log count.
Thus \(c_2\le c_{\rm der}/\sqrt{A_b}\) suffices on the same \(I\).
This separate estimate is needed since \(B_1\le W_M\).

### Divisibility and cancellation, lines 63–70 and 101–112

The common step partitions the interval into disjoint blocks.
A chosen \(p_0\) can be anywhere in a retained block and \(R\) consecutive integral shifts then lie in \([-R,R]\).
All primes in that block are tested, including any unusable as starting primes.
In the arc case any prime can serve as the start, and one needs no other prime in the block.
For \(1\le l\le R^{1/200}\), the condition \(l\mid p_0+qs\) gives no solutions unless \((q,l)\mid p_0\), and otherwise one class modulo \(d=l/(q,l)\le R^{1/200}\).
No prime count in this class is needed.

For the arcs I checked [v157 (3)](../../claims/Yin_C_G0917_v157.md#differences) on the closed interval spanning the shifts, with \(d\le R^{1/100}\).
Changing variables multiplies the derivative scale by \(d^k\).
For \(b'=-\log(d^k\lambda)/\log R\) one has \(97k/300\le b'\le2k/3\), hence \(1/5\le\theta=(b'-1)/(k-2)\le4/5\) for \(k\ge6\).
Put \(\rho=1/(10k)\).
Zero extension and Cauchy–Schwarz on at most \(2R\) positions in v157 (4) cost \(O(R^{-\rho})\) in the normalized square for the diagonal and shifts below \(R^{\theta-\rho}\).
For \(k-2\) retained shifts the terminal second derivative is the integral of the fixed-sign derivative over their box, all intermediate points lying in the original interval.
Its scale \(\nu\) is \(d^k\lambda\) times the product of those shifts, in \([R^{-1-(k-2)\rho},R^{-1}]\) with fixed comparability for each tuple.

For either branch, [v134, lines 200–217](../../claims/Yin_C_G0917_v134.md#cancellation) gives \(O(T\sqrt\nu+\nu^{-1/2})\) on \(T\) integers with fixed curvature ratio and vanishing scale.
After conjugation if needed, increments increase by amounts comparable to \(\nu\) by double integration.
They meet \(O(1+T\nu)\) integer neighborhoods of radius \(\sqrt\nu\), each costing \(O(\nu^{-1/2})\) terms.
Between neighborhoods the reciprocal difference multiplier has supremum and total variation \(O(\nu^{-1/2})\), giving the bound by summation by parts without monotonicity of the second derivative.
Empty and singleton intervals cause no loss.
For the arcs, division by \(R\) gives \(O(R^{-1/2+(k-2)\rho/2})=O(R^{-2/5})\).
Taking \(k-2\) successive square roots permits \(\gamma=\min_{6\le k\le J}1/(10k\,2^{k-2})>0\).

For the bounded count, \(d\le R^{1/200}\le e^{hL/100}\) and \(\nu=d^2|P''(0)|\le e^{-0.49hL}\).
The [v151 (4) argument](../../claims/Yin_C_G0917_v151.md#blocks) therefore gives
\[
  O\big((R+d)e^{-hL/4}+e^{3hL/4}\big)\ll R^{3/4}
\]
since \(T\le1+R/d\).
This permits \(\gamma=1/6\).
Both bounds are uniform in the residue, block and signed vector, without any restriction on \(u\) beyond spacing in this step.

### One sieve weight and simultaneous exclusion, lines 114–166

For \(D=\lfloor R^{\gamma/100}\rfloor\) we have \(\log D\sim\gamma h L/100\), \(D<Y\) eventually and \(D^2\le R^{2\gamma/100}\le R^{1/200}\).
In [v144 (12)](../../claims/Yin_C_G0917_v144.md#sieve) write \(S_D=\sum_{j\le D}\mu_{\rm M}(j)^2/\varphi(j)\).
A positive lower density of squarefree integers from the union bound \(\sum_{j\ge2}j^{-2}<1\) gives \(S_D\gg\log D\) by partial summation.
The coefficients satisfy \(\lambda_1=1,\ |\lambda_d|\le d\), and inversion on multiples gives
\[
  \sum_{j\mid d,\ d\le D}\lambda_d/d=\mu_{\rm M}(j)/(S_D\varphi(j))\quad (j\le D).
\]
Expanding \((d,e)=\sum_{j\mid(d,e)}\varphi(j)\) gives \(\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/S_D\).
Thus the square is nonnegative, equals one on the primes in question and has global mass \(Y/S_D+O(D^4)\ll Y/\log Y\), since \((\sum|\lambda_d|)^2=O(D^4)\) and \(D^4=o(Y/\log Y)\).

Every product factor lies in \([1/2,3/2]\) and its two oscillatory coefficients have modulus \(1/4\).
The prime sum is bounded by the weighted integer sum.
Keep the actual block mass for the constant choice and apply (5) at all least common multiples for every other choice, proving (6) uniformly in the center.
Take \(\epsilon=1/100\) and fix
\[
  0<\kappa\le\min\{\delta/2,\ \gamma h/(8c_+\log(3/2))\}
\]
before the cover thresholds.
Indeed \(u\le\kappa c_+H\), \(H\le L\) and eventually \(\log R\ge hL/2\), so \((3/2)^u\le R^{\gamma/4}\).
Since \(4/100+1/4<1/2\), the error per center is \(O(R^{1-\gamma/2})\).

If either applicable small cost occurs, use its net for \((Kx)|_I\).
The integer condition bounds the root mean square distance of \(P_n(s)+z_n\) to the integers by \(d_I(z,Kx)+\max_{n\in I}|P_n(s)-r_{pn}|\le\epsilon+o(1)\), with \(Kx\) restricted to \(I\).
This uses only coordinatewise uniform approximation at primes.
The loss from \(3/2\) is \(\sin^2(\pi t)\le\pi^2\|t\|^2\), so [v144's logarithmic bound](../../claims/Yin_C_G0917_v144.md#lifts) gives \(\log U_z(p)/u\ge\log(3/2)-2\pi^2(\epsilon+o(1))^2>1/3\).
There are at most \(2e^{\epsilon u}\) centers per block.
The disjoint retained blocks number at most \((Y+1)/R\), and positivity bounds their summed masses by the global mass of the **same** weight.
The total count is therefore
\[
 \ll e^{-(1/3-\epsilon)u}(Y/\log Y+YR^{-\gamma/2}).
\]
Here \(R^{-\gamma/2}\log Y\to0\) regardless of how slowly \(H\to\infty\).

One may take \(0<c'\le\min\{(1/3-\epsilon)\kappa c_-/2,(3/4-h)/2\}\).
The total length of the terminal pieces is at most \(qR\le e^{(1/4+h)L}\), within the exponential bound since \(H\le L\) and \(\log Y\sim L\).
Only the bounded count case loses further primes from full blocks without a usable start, all individually covered by the v150 exception count.
There is no factor \(R\) or \(q\) on that count.
Since \(\log N=o(H)\), the exponential term is absorbed in its bound in (2).
Ked07 at modulus one gives \(\sim Y/\log Y\) primes in the original interval, so both exceptional proportions vanish.

Finally the [v113 kernel calculation](../../claims/Yin_C_G0917_v113.md#weights) applies to both the grid cutoff and \(b(t)=t\chi(t)\).
The coefficient sum in absolute value at scale \(l\) is \(O(l)\) and the absolute second differences sum to at most \({\rm Var}(b')/l\) by integrating translates of \(b'\).
Multiplying the kernel by \((1-\mathrm e(t))^2\) gives the other pointwise bound \(O(1/(l\|t\|^2))\), hence bounded \(L^1\) norm even for \(l=1\).
Convolving any \(B_0\) representative with this kernel gives \((n/l)x_n\) through \(l\) with all other frequencies free.
Taking infima and the maximum gives \(W_M(x)\ll B_0(x)\) with an absolute constant for a fixed choice of \(\chi\).

The choices are uniform for the fixed case parameters, and for fixed \(b\) when the second net is included.
The eventual threshold can depend on convergence in the hypotheses.
For each given \(Y\) the exceptional set may equivalently be the primes admitting a violating list, defined by the exterior displacement, cutoff and thresholds alone.
There is no uniformity claimed for growing \(m\), arbitrary prescribed sparse observations, a varying cutoff outside the stated choices, or a predetermined prime.
In particular the density step may fail for a prescribed set of order \(H\) when \(M/H\to\infty\).
This finding covers no polynomial transfer or completion of the [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Dependency evidence and source completeness

After the independent checks I compared [R1748](Yin_R_G1748_v1.md#finding), [R1749](Yin_R_G1749_v1.md#finding) and [R1750](Yin_R_G1750_v1.md#finding).
The v157, v158 and v159 texts through lines 150, 301 and 148 match their respective reviewed SHA-256 digests, including after assessments were appended during this review.
Likewise v150 through line 242 and v151 through line 157 match [R1742](Yin_R_G1742_v1.md#finding) and [R1743](Yin_R_G1743_v1.md#finding) before their appended assessments.
I used only the block argument and interpolation comparison from v151.
I checked the current kernel, increment, grid, cover and weight passages directly and compared the applicable portions of [R1702](Yin_R_G1702_v1.md#finding), [R1730](Yin_R_G1730_v1.md#finding), [R1736](Yin_R_G1736_v1.md#finding) and [R1737](Yin_R_G1737_v1.md#finding).
The [v124 step](../../claims/Yin_C_G0917_v124.md#shifts) and [alignment](../../claims/Yin_C_G0917_v124.md#interval) enter through the box constructions, and its [variation calculation](../../claims/Yin_C_G0917_v124.md#variation) through differentiation of the tilted mean.
The [C0927 v4 shift average](../../claims/Yin_C_G0927_v4.md#differences) explains the correlation step, for which v157 supplies the zero-extension argument with a growing number of shifts.
There is no circular dependence on v160.

I accept the statements in the Ked07 and Vau77 units above at the indicated applications, using their recorded inspections and the checks in [R0562 v1086](Yin_R_G0562_v1086.md#finding), R1742 and R1743.
They identify Kedlaya, Spring 2007, Theorem 4, p. 3 with auxiliary parameter one, and Vaughan, 1977, Theorem 1 (2), p. 136 with divisor maximum one.
For the prime product I also consulted [R1720](Yin_R_G1720_v1.md#finding) at modulus one.
For the limiting entire functions I accept Shapiro, Spring 2023, Theorem 7.16, p. 69 on the connected plane as inspected in R1742.
For the real rectangular singular value decomposition and matrix pairing I used the statement and convention checked in R1736, Tro22, Notation, PDF p. 13.

The [EPF26 slide 8 inspection](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) identifies simultaneous approximation in turns, and R1742 checks the mass-one Fejér normalization by doubling Smy08, §4.1, p. 325.
The [MV25 comparison](../literature/MV25/Yin_U001.md#mv25-u001) concerns Theorem K.3 and Corollary K.4, p. 350, with a partial-sum factor and largest radius.
It supplies no weighted-mass bound here.
The local differencing and increment proofs agree with the method identifications in [R1519](Yin_R_G1519_v1.md#finding) for Tao08b, Lemma 1 (3), and [R1502](Yin_R_G1502_v1.md#finding) for GK91, Theorem 2.2, p. 8.
R1736 checks Tro21, corrected March 2023, §9.7, Proposition 9.15 and proof, pp. 76–77 for empirical approximation.
The stronger variance and unordered count are local.
The current v144 line 185 gives the corrected For23 locator in R1737, Spring 2023, §4, (4.1)–(4.4) and Theorem 4.1, pp. 43–45, with density \(1/p\), cutoff \(D\) and level \(D^2\).
The calculation at the new \(D\) is local.
I found these source records adequate at their indicated scopes.
I did not reopen the external originals, re-audit their proofs or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v160 Claim](../../claims/Yin_C_G0917_v160.md#statement) | Lines 5–58, both cases of (1)–(4), common exceptions, displacement, all lifts, both cutoff choices, fixed parameters and comparison with v151. |
| [Finding](#finding) | [v160 Selection](../../claims/Yin_C_G0917_v160.md#selection) | Lines 60–96, blocks, pre-thinning density, every spaced subset, the two nets on the same set and the order of constant choices. |
| [Finding](#finding) | [v160 Cancellation and weight](../../claims/Yin_C_G0917_v160.md#sums) | Lines 98–134, all moduli in (5), both derivative orders, uniform saving, sieve cutoff, constant term and (6). |
| [Finding](#finding) | [v160 Conclusion](../../claims/Yin_C_G0917_v160.md#conclusion) | Lines 136–166, detection, quantitative count, discarded primes, simultaneous costs, multiplier and limitation for prescribed observations. |
| [Finding](#finding) | [v158 Progressions](../../claims/Yin_C_G0917_v158.md#statement) | Starting-prime quantifier and uniformity of (3)–(4) under (1)–(2). |
| [Finding](#finding) | [v158 Arc data](../../claims/Yin_C_G0917_v158.md#data) | Full reflected difference, multiplicities, fixed constants, unpowered angles, threshold including equality, shallow mass and cutoff. |
| [Finding](#finding) | [v158 Common step](../../claims/Yin_C_G0917_v158.md#step) | Prime product, box approximation, residual differences, conjugation, divisibility and (5)–(6). |
| [Finding](#finding) | [v158 Aligned band](../../claims/Yin_C_G0917_v158.md#band) | Density, ceiling, divisor restrictions and both displacement tails at prime shifts. |
| [Finding](#finding) | [v158 Orders](../../claims/Yin_C_G0917_v158.md#orders) | Maximum depth, admissible window (7), multiplicities and both margins in (8). |
| [Finding](#finding) | [v158 Derivatives](../../claims/Yin_C_G0917_v158.md#derivative) | Uniform (9), denominator terms, negative exponentials, nonprincipal divisors and arbitrarily many small depths. |
| [Finding](#finding) | [v158 Common order](../../claims/Yin_C_G0917_v158.md#groups) | Fixed groups, discrete variances, sector and power estimates and positive density before thinning. |
| [Finding](#finding) | [v158 Spacing](../../claims/Yin_C_G0917_v158.md#spacing) | Geometric comparison and derivative scale (4) for any sufficiently spaced subset at that order. |
| [Finding](#finding) | [v157 Auxiliary estimates](../../claims/Yin_C_G0917_v157.md#statement) | Hypotheses, conclusions and fixed-order dependence of (1)–(3) as used here. |
| [Finding](#finding) | [v157 Power sums](../../claims/Yin_C_G0917_v157.md#powers) | Compactness, dominant classes, shifted Vandermonde and sector condition for v158. |
| [Finding](#finding) | [v157 Variance](../../claims/Yin_C_G0917_v157.md#variance) | Tilt differentiation and right cells at spacing at least G for fixed groups. |
| [Finding](#finding) | [v157 Differences](../../claims/Yin_C_G0917_v157.md#differences) | Residue scaling, (4), short supports, full integration boxes, terminal estimate and uniform exponent in (3). |
| [Finding](#finding) | [v150 Starting primes](../../claims/Yin_C_G0917_v150.md#statement) | One step, discarded prime count and uniform approximation and curvature in (2) and (9). |
| [Finding](#finding) | [v150 Bounded count](../../claims/Yin_C_G0917_v150.md#data) | Unrestricted angles, fixed depth parameters, cutoff four, reflection and multiplicities. |
| [Finding](#finding) | [v150 Step and scale](../../claims/Yin_C_G0917_v150.md#step) | Simultaneous divisibility, residuals, envelope, moving band and (3)–(4). |
| [Finding](#finding) | [v150 Separation](../../claims/Yin_C_G0917_v150.md#good) | Prime truncation, endpoint conventions, (5) and relative errors of coherent rates. |
| [Finding](#finding) | [v150 Mean square](../../claims/Yin_C_G0917_v150.md#mean) | Both cross estimates, coherent ratios, limiting nonvanishing and uniform density in (6). |
| [Finding](#finding) | [v150 Smooth phases](../../claims/Yin_C_G0917_v150.md#phase) | Prime shifts, full tail estimates, real interval and uniform derivative formula (7). |
| [Finding](#finding) | [v150 Curvature](../../claims/Yin_C_G0917_v150.md#spacing) | Density after the divisor restriction and (8)–(9) on arbitrary sufficiently spaced subsets. |
| [Finding](#finding) | [v151 Comparison](../../claims/Yin_C_G0917_v151.md#statement) | Previous interpolation threshold and lift congruence with integral original coordinates only. |
| [Finding](#finding) | [v151 Blocks](../../claims/Yin_C_G0917_v151.md#blocks) | Partition, usable starts and proof of (4) at fixed curvature ratio, including noncoprime moduli. |
| [Finding](#finding) | [v159 Progression cover](../../claims/Yin_C_G0917_v159.md#statement) | Transform, separate prefix measures, ambient metric, density and unrestricted step in (1). |
| [Finding](#finding) | [v159 Residue choice](../../claims/Yin_C_G0917_v159.md#selection) | Simultaneous dyadic cuts, averaging before fixing the class, spacing, size and floor in (2). |
| [Finding](#finding) | [v159 Divisor bands](../../claims/Yin_C_G0917_v159.md#bands) | Prefix cancellation, uniform tail, two free variables, product grid, integration and real atoms in (3). |
| [Finding](#finding) | [v159 Cover count](../../claims/Yin_C_G0917_v159.md#count) | Sampling, unordered counts, factorial and ceiling costs, total error and independence of the ambient cutoff. |
| [Finding](#finding) | [v143 Single-cutoff nets](../../claims/Yin_C_G0917_v143.md#statement) | Second row of (1) with bounded ratio and its growth hypothesis. First row for comparison only. |
| [Finding](#finding) | [v143 Costs](../../claims/Yin_C_G0917_v143.md#costs) | Real inputs, complex measures, free coefficients, Fourier sign, Möbius normalization and normalized distance. |
| [Finding](#finding) | [v143 Sampling](../../claims/Yin_C_G0917_v143.md#grid) | Exact interpolation, product extension, real convex representation, empirical variance and multiset count (2). |
| [Finding](#finding) | [v143 Final cutoff](../../claims/Yin_C_G0917_v143.md#derivative) | Weighted matrix, column and singular value sums, ellipsoid packing and normalized radius with bounded ratio. |
| [Finding](#finding) | [v144 Reflection](../../claims/Yin_C_G0917_v144.md#data) | Ordinary and reflected coordinates only, without the real exterior hypothesis or cutoff of v144. |
| [Finding](#finding) | [v144 Squared weight](../../claims/Yin_C_G0917_v144.md#sieve) | Coefficient formula and (12) at the new level, global mass, coefficient sum, positivity, expansion and corrected attribution. |
| [Finding](#finding) | [v144 Positive test](../../claims/Yin_C_G0917_v144.md#lifts) | Pointwise logarithmic inequality and detection at the normalized distance with a uniform additive error. |
| [Finding](#finding) | [v134 Increments](../../claims/Yin_C_G0917_v134.md#cancellation) | Lines 200–217 at a fixed derivative ratio on arbitrary shortened intervals in both branches. |
| [Finding](#finding) | [v113 Kernels](../../claims/Yin_C_G0917_v113.md#weights) | Lines 61–76, separate measures and second differences at all integer scales for the grid and the multiplier from the unweighted measure. |
| [Finding](#finding) | [v105 Prefix norm](../../claims/Yin_C_G0917_v105.md#measure) | Definition (1), feasibility and the bound at the last coefficient of each prefix. |
| [Finding](#finding) | [v124 Shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Box approximation, divisible lifts and real residuals only. |
| [Finding](#finding) | [v124 Alignment](../../claims/Yin_C_G0917_v124.md#interval) | Counting distinct aligned differences and transferring center errors only. |
| [Finding](#finding) | [v124 Variation](../../claims/Yin_C_G0917_v124.md#variation) | Tilt and mean differentiation, with the discrete sampling estimate checked in v157. |
| [Finding](#finding) | [C0927 v4 Shifts](../../claims/Yin_C_G0927_v4.md#differences) | Shift averaging and correlation method only, with the finite support inequality checked in v157. |
| [Finding](#finding) | [v123 Prime product](../../claims/Yin_C_G0917_v123.md#means) | Lines 127–130 for the logarithmic prime sum only. |
| [Finding](#finding) | [C0901 v29 prime mean](../../claims/Yin_C_G0901_v29.md#prime) | Proof of (2) only, at the floor of Y with normalized log weights, both denominator regimes and truncations. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at statement scope for modulus one and the reduced classes of C0901 v29. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Theorem 1 (2) at one frequency and the two integer endpoints in C0901 v29. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Attribution of simultaneous approximation by a common denominator only. |
| [Finding](#finding) | [MV25 U001](../literature/MV25/Yin_U001.md#mv25-u001) | K.3 and K.4 for comparison with the weighted power sum only. |
