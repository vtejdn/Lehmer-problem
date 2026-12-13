---
author: Yin
---

# Typical prime exponents for arbitrary exterior arguments in C0917 v151

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of [v151](../../claims/Yin_C_G0917_v151.md#statement) in full at its stated scope.**
I found no mathematical gap, missing quantitative hypothesis or unresolved source premise.
The common exceptional set works for all eligible lifts and all the polynomial choices for the given data, with \(b>0\) fixed when invoked.
The proof needs pointwise majorization of the prime indicator and a global bound on the mass of one sieve weight.
It requires no prime asymptotic or sieve mass bound on an individual block.

At 2026-12-13T11:46 UTC I recorded this review as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and assignment without proposer discussion, defense or a prior verdict.
I checked the entire working text, lines 1–157, 9,295 bytes, SHA-256 `F0279E1D4069C4EF3FF8CDA1E51C902590AC2264B443092098A5C2954A71FAF7`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately from that base.
I formed my findings from the mathematics, including the dependency premises and proofs, before consulting the corresponding project review findings.
This finding makes no adoption decision.

### Parameters and the starting primes, lines 10–47 and 62–73

All lists include multiplicities.
Reflection in [v144](../../claims/Yin_C_G0917_v144.md#data) fixes each occurrence of modulus at most one and sends an exterior \(e^{u_i+\mathrm i\vartheta_i}\) to \(e^{-u_i+\mathrm i\vartheta_i}\).
The full sums defining \(f_l,y_l\) are real by conjugation.
Only the exterior occurrences enter \(r_l=f_l-y_l\).
I used \(m=m_0\) in [v150](../../claims/Yin_C_G0917_v150.md#data), including both depth hypotheses and its cutoff \(M=\lceil4N\rceil\).

We have \(\log Y=L+\log G\sim L\) and \(N\to\infty\).
For \(G\ge1\), \(H=N\) and \(M=4H+O(1)\).
For \(G<1\), \(H=L\) and \(\log M=\log L+\log(1/G)+O(1)=o(L)\).
Consequently \(H\to\infty\), \(\log M=o(H)\), \(M<Y\) eventually and
\[
  M/H=4\max(1,1/G)+O(1/H),\qquad
  \log 8\le\log(2M/H)=o(H).
\]
Thus \(V\to\infty\) and \(V\asymp_b\sqrt M\) for \(G\ge b>0\), without a lower rate of divergence for \(H\).

I checked the whole progression argument of v150, lines 1–242, SHA-256 `01DCCEEC5583208F6C960B511DAE1F8CF7F1EBA04C86CD98F762A5FBF62AA186`.
The following points matter for the use of a different starting prime in each block.

* With \(D_0=\lceil8/\alpha\rceil\), \(\sigma=1/(40(m_0+1))\) and \(h=\sigma/10\), the box argument followed by multiplication by \(D_0!\) gives both the required integer lifts and \(\log q\le4\sigma m_0L+O_{\alpha,m_0}(1)<L/4\) eventually.
  The step is independent of \(p_0\).
  The residuals are opposite on conjugate pairs and zero at real bases.
  In the notation of v150, \(\alpha qg/8\le|\lambda_i|\le e^{-3\sigma L}\) eventually, with \(|\lambda_i|\ge g\) at maximum depth.
  The envelope \(F\) has slopes between \(\alpha/8\) and one, \(F(1)\le-6\sigma\) and \(F(3)\ge0\).
  Thus \(J\subset(1,3)\) and \(F(J)\subset[-5h/4,-3h/4]\).
  Since \(N/2\le N_0\le N\), the band gives \(N/2<n<3N\) and hence \(M/20\le n\le M\) eventually.
  The term added to \(LF(n/N_0)\) in \(\log D_n\) is \(\log(n/(gp_0))=o(L)\) uniformly.
* For the [truncated prime mean](../../claims/Yin_C_G0901_v29.md#prime) I used \(X=\lfloor Y\rfloor\) and \(u=\log X\).
  Proper prime powers cost \(O(\sqrt X\,u^2)\), so the total prime weight before normalization is asymptotic to \(X\).
  Truncation at \(3\log u\) gives Lipschitz constant \(u^3\), hence Fejér error \(O(u^3\log(2T)/T)\) at \(T=\lceil u^{12}\rceil\).
  With \(Q=\lfloor X/u^{100}\rfloor\) the reduced approximations have error at most \(1/(dQ)\le d^{-2}\).
  If all \(d\ge u^{100}\), Vaughan's two denominator terms including the logarithmic loss are \(O(Xu^{-43})\) at both endpoints.
  The other terms and removal of prime powers allow \(O(Xu^{-40})\), sufficient for all \(2T\) modes of size \(O(1+\log u)\) after normalization.
  Otherwise the reduced modulus is at most \(2u^{112}\), the scaled drift at most \(2u^{100}\) and variation per class \(O(u^{103})\).
  The absolute Siegel–Walfisz error with exponent 400 therefore costs \(O(u^{112+103-400})\) after partial summation and normalization.
  Drift of magnitude at least \(1/8\) gives bounded interval mean by periodicity and covers modulus one.
  For smaller drift of magnitude \(v\) and original nonintegral residue \(y\), the distance remains at least \(\|y\|/2\) if \(4v<\|y\|\).
  Otherwise \(v>0\) and the level lengths on the interval of length \(v\) are at most \(\min(v,2e^{-t})\) at height \(t\).
  Integration gives a mean at most \(O(1)+\log(1/v)\le O(1)+\log(1/\|y\|)\).
  The residue logarithms have bounded mean by \(|\Phi_r(1)|\ge1\) for \(r>1\).
  For the upper tail, \(\|\theta\|\ge1/(8X)\) forces reduced nearest fractions at distances \(\|p\theta\|<z\le u^{-3}\).
  Their separation \(1/(4X^2)\) in length \(2z/X\) gives at most \(1+8Xz\) primes.
  Integrating with maximum weight \(O(u/X)\) costs \(O(u^2/X+u^{-2})\) up to \(\log(8X)\), including exact hits.
* Each excluded prime for a tested pair contributes at least \(\tfrac12\log N\) to that truncated logarithm since \(\log N=o(\log Y)\).
  Each weight is \(\gg(\log Y)/Y\).
  The bounded endpoint changes and at most \(m_0^2\) pairs give (1).
  On a retained prime a tested pair has \(N_0\|p_0\theta\|>\sqrt N/2\).
  For an untested pair \(p_0\|\theta\|<1/2\) eventually.
  Bounded scaled angular distance then gives \(\|\theta\|=O(g/L)\) since \(N_0p_0=L/g\).
  With \(L(a_i-a_j)\) bounded, the residual difference is the small representative multiplied by \(2\pi q\), and \(\lambda_i-\lambda_j=O(qg/L)\).
  Thus \(\lambda_i/\lambda_j\to1\).
* In the mean square the product \(A_iA_j\) has variation at most two by log concavity and the bound one.
  Diverging scaled angular separation gives normalized mixed term \(O(1/(N_0\|p_0\theta\|))\) by partial summation.
  Diverging scaled real separation gives \(O(1/|L(a_i-a_j)|+1/N_0)\) by the integral and variation of the exponential majorant.
  Inside a group the exact ratio to the representative is
  \[
    (\lambda_i/\lambda_j)^2
    \exp\big(t[L(a_i-a_j)+2\pi\mathrm i N_0\langle p_0\theta\rangle]\big),
    \qquad t=n/N_0 .
  \]
  The limiting exponential sums are nonzero at zero, even with repeated labels.
  A closed subinterval of positive length inside the limiting band avoids their finitely many zeros and eventually lies in the moving band.
  A maximizing label there has a representative of amplitude bounded below.
  The separate group squares therefore contribute a positive normalized amount there, and the mixed terms are negligible on the full band.
  A failure of uniformity would give a diagonal sequence with normalized mean tending to zero under the same growth hypotheses.
  Since \(|S_n|\le m_0\), this proves the required uniform positive proportion in v150 (6).
* On \(|s|\le R\) we have \(qR/Y=o(1)\), \(w/p_0=1+o(1)\) and \(nwg\le4L\) on the band.
  For an integral shift to any prime in range, \(p>M>D_0\) eventually and all retained phases agree since \(d\mid n\) and \(d\mid D_0!\).
  For a shallow occurrence or \(d>D_0\), \(pn u_i/d\le\alpha L/2\) on the exterior list.
  Integrating the exponential between the two log radii bounds the total omitted displacement by \(4\mu e^{\alpha L/2}(1+\log(pn))=O(Le^{-\alpha L/2})\), independently of shallow multiplicity.
  Differentiation gives \(z^2-2qz/w+2(q/w)^2\) for rate \(z=n(\pm qu_i+\mathrm i\phi_i)/d\).
  Here \(R|z|\le RM e^{-3\sigma L}=o(1)\) and \(q/(wn|\lambda_i|)=O_\alpha(1/L)\).
  For the positive term at \(d=1\) the multiplier divided by \(nw\) is \((n/p_0)\lambda_i^2(1+o(1))\).
  Every other multiplier divided by \(nw\) is \(O_\alpha((n/p_0)|\lambda_i|^2)\), and its exponential is \(O(e^{-\alpha L/16})\) relative to \(e^{np_0u_i}\) since \(np_0u_i\ge\alpha L/8\).
  This verifies the uniform additive \(o(1)\) in \(P_n''/D_n=S_n+o(1)\).
* The total divisor sum is at most \(2M\), so a fixed large cutoff leaves \(\gg_{\alpha,m_0}N\) good indices.
  Gaps \(C_0\max(1,1/G)\) allow \(\lfloor\kappa H\rfloor\) choices since \(N/\max(1,1/G)=H\).
  For the largest active index \(j\), (8) makes the entire earlier contribution at most \(2m_0D_j/(e^{\alpha C_0/8}-1)\le c_0D_j/4\) for large fixed \(C_0\).
  This verifies (9) simultaneously for every sign choice.
  Each end of the range for \(LF\) has margin \(hL/4\) for the \(o(L)\) and fixed factors in passing to (2).
  I fix one sufficiently small \(\kappa\le h/1000\) depending only on \(\alpha,m_0\) throughout.

### Blocks and cancellation, lines 59–92

Here \(h=1/(400(m_0+1))\le1/800\).
The terminal pieces together contain at most \(qR\le e^{(1/4+h)L}=o(Y/((\log Y)\log N))\) integers.
Every prime in a full block lacking a usable start belongs to the single v150 exceptional set.
There is no multiplication of this count by the block length or by \(q\).
In a retained block the chosen prime can occur anywhere.
All its \(s\) are consecutive integers in \([-R,R]\), and v150 covers every prime there even if that prime itself was unusable as a start.

For each nonzero signed sum, v150 (9) compares the curvature at every real point to the same \(D_j\).
This gives comparability to \(\lambda=|P''(0)|\), with ratio at most \(12m_0/c_0\) in either direction.
Continuity fixes the sign.
The two exponential endpoints in v150 (2) alone would leave a growing ratio.

For \(1\le l\le e^{hL/100}\), the congruence \(p_0+qs\equiv0\bmod l\) has no solutions if \((q,l)\nmid p_0\).
Otherwise division by the gcd leaves one residue class modulo \(l'=l/(q,l)\).
Writing \(s=s_*+l'u\), the new curvature scale is \(\rho=(l')^2\lambda\le e^{-0.48hL}\).
After conjugation if needed, consecutive increments increase by amounts comparable to \(\rho\) by double integration.
With \(T\) terms they encounter \(O(1+T\rho)\) integer neighborhoods of radius \(\sqrt\rho\), costing \(O(\rho^{-1/2})\) terms each.
Between neighborhoods the reciprocal difference multiplier \(1/(\mathrm e(t)-1)\) has supremum and total variation \(O(\rho^{-1/2})\), by integrating \(O(\|t\|^{-2})\).
Summation by parts therefore gives the [v134 bound](../../claims/Yin_C_G0917_v134.md#cancellation) with fixed comparability, without monotonicity of the second derivative.
Endpoints and singletons cost \(O(1)\).
Since \(T\le1+R/l'\), the result is
\[
 O_{\alpha,m_0}(T\sqrt\rho+\rho^{-1/2})
 \ll_{\alpha,m_0}(R+l')e^{-hL/4}+e^{3hL/4}
 \ll R e^{-hL/4}.
\]
This proves (4) with room for its exponent \(1/5\).

### Sieve, nets and simultaneous count, lines 94–141

Write \(S_D=\sum_{l\le D}\mu_{\rm M}(l)^2/\varphi(l)\) for the normalizer in [v144 (12)](../../claims/Yin_C_G0917_v144.md#sieve), with the new \(D=\lfloor e^{hL/1000}\rfloor\).
The nonsquarefree count is at most \(x\sum_{j\ge2}j^{-2}\) with coefficient below one, giving \(S_D\gg\log D\) by partial summation.
The coefficients there satisfy \(\lambda_1=1,\ |\lambda_d|\le d\), and inversion on multiples gives
\[
 \sum_{d\le D,\ l\mid d}\lambda_d/d=\mu_{\rm M}(l)/(S_D\varphi(l)).
\]
Expanding \((d,e)=\sum_{l\mid(d,e)}\varphi(l)\) now gives \(\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/S_D\).
The square \(W\) is nonnegative on every integer and equals one at every prime in range because \(D<Y\).
Counting multiples on the original interval once gives
\[
 \sum_{v\in[Y,2Y]\cap\mathbb Z} W(v)=Y/S_D+O(D^4)\ll_h Y/\log Y ,
\]
since \(\log D\sim hL/1000\) and \((\sum_d|\lambda_d|)^2=O(D^4)\).

The positive product has factors in \([1/2,3/2]\), constant choice one and two other coefficients of modulus \(1/4\) per factor.
Pointwise prime majorization permits replacing the prime sum by the weighted integer sum in each block.
For every other choice, \([d,e]\le D^2\le e^{hL/100}\) permits (4).
The coefficient sum \((3/2)^k\) gives exactly the error in (5), uniformly in the center.
The constant choice costs the actual block mass, with no expansion or rounding per block.
Disjointness and positivity bound the sum of those masses by the global estimate.
A count on the whole prime interval alone gives no such cancellation for the varying tests.
A bound by \(O(Y)\) alone for the total weight could lose \(\log Y\) when \(H\) grows slowly.

I checked both rows of [v143 (1)](../../claims/Yin_C_G0917_v143.md#statement) for each fixed block set, with \(\eta=1/20\), \(\epsilon=1/100\) and distance \(\|\cdot\|_2/\sqrt k\).
The divisor sums are uniformly bounded, hence so is their mean square.
Writing \(Q=\log(2M/k)=\log(2M/H)+\log(H/k)\) gives \(Q=o(k)\) and \(\sqrt{k/Q}\asymp_{\kappa}V\).
For \(G\ge b\), \(M/k=O_{b,\kappa}(1)\) and \(\sqrt k\asymp_{b,\kappa}\sqrt M\).

* The cutoff through \(2M\) on the \(5M\)-point grid has no alias at \(1,\ldots,M\).
  The kernel bound from second differences \(O(M/(1+M^2\|t\|^2))\) gives bounded absolute grid average.
  Splitting the complex weights into signed real and imaginary parts and adding zero gives a real convex hull of \(O(M)\) bounded vectors.
  Twice the cost threshold handles any unattained infimum.
  Sampling \(s\) times at scale \(B\) with atom norm at most \(R_*\) gives mean square error at most \(B^2R_*^2/s\) by independence and at most \([e(1+O(M)/s)]^s\) unordered means.
* For \(B_0\) the transformed atoms have bounded normalized norm by the divisor condition.
  With \(s=\lfloor\delta k/Q\rfloor\to\infty\), the log count is \(O(\delta\log(2/\delta)k)\) and the radius at threshold \(c\sqrt{k/Q}\) is \(O_{\alpha,m_0}(c/\sqrt\delta)\).
  For \(B_1\) sample the full weighted list with \(s=\lfloor\delta k\rfloor\).
  The Euclidean error at threshold \(c\sqrt k\) is \(r\sqrt k\) with \(r=O_{b,\kappa}(c/\sqrt\delta)\) and the log count has the same order with constants depending on \(b,\kappa\).
  Undoing the weight and applying \(K\) gives entries \((M/n)\mu_{\rm M}(n/l)\) for \(l\mid n\), zero elsewhere.
  Pairing with the singular-vector partial isometry bounds the singular value sum by the column norm sum \(\le2M/\eta\).
  After division by \(\sqrt k\) the error ellipsoid has axes \(rs_i\).
  Axes at most \(\epsilon/2\) together cost at most \(\epsilon/2\).
  On the rest an \(\epsilon/2\)-net by packing balls of radius \(\epsilon/4\) inside the \(3/2\) dilate has log count at most \(6r\sum_i s_i/\epsilon\).
  This includes the empty projection with one center.
  Taking \(\delta\) small and then the cost constants small gives each row radius at most \(\epsilon\) and count at most \(e^{\epsilon k}\).
  The first row needs no \(b\).

For an admissible lift, \(r_{pn}+(Kx)_n=f_{pn}+((Kx)_n-y_{pn})\) is integral.
Thus the plus sign in the test is correct.
The triangle inequality with the uniform approximation gives root mean square distance at most \(\epsilon+o(1)\) for a detecting center.
The loss in each factor from \(3/2\) is at most \(\pi^2\|t\|^2\), and the logarithm has derivative at most two on the factor range.
Hence the average log is at least \(\log(3/2)-2\pi^2(\epsilon+o(1))^2>1/3\) eventually.

Use at most \(2e^{\epsilon k}\) centers per block, even for the common test of both rows.
The number of retained blocks times \(R\) is at most \(Y+1\).
After extracting \(O(e^{-(1/3-\epsilon)k})\), the constant choices cost \(O_h(Y/\log Y)\), and the other terms cost at most a constant times
\[
 Y\exp\!\left[\left(-1/5+4/1000+\log(3/2)/1000\right)hL\right]
 =o(Y/\log Y).
\]
Here \(k\le hL/1000\).
The floor permits \(c=\kappa/4\) in the final exponential saving for large \(H\).
Since \(e^{-cH}\log N\to0\), only the unusable starts require the larger order in (1).
Ked07 at modulus one with \(A=2\) gives \(\int_Y^{2Y}dt/\log t+O(Y/\log^2Y)+O(1)\sim Y/\log Y\) primes, so the exceptional proportion vanishes.

### Transfer of v145 (1)–(3), lines 49–57 and 143–157

I checked [v145](../../claims/Yin_C_G0917_v145.md#statement) with the new cutoff and (1)–(2) of v151 substituted for the real-exterior estimates.
No real-exterior sign argument or exceptional count of v144 transfers to the new data.
The full root list of the stipulated polynomial is closed under conjugation and has no zero.
Symmetry gives integral \(F_j\) with constant one and leading coefficient of modulus one, and the root formula gives \(m(F_j)=j\mu\) with \(0<g\le\mu\).
Power collisions preserve multiplicities.
All four permitted cyclotomic products, including substitutions, cost zero in Mahler measure.
Write \(U=F_p A(z)^p A_p(z^p)\), \(W=F_1 B(z)^p B_p(z^p)\) and \(x_n=-2\widehat{\log|U/W|}(n)/p\) as in v145.
Conjugation invariance makes this list real for all four independent choices, including empty products.

Successive removal of binomials from \(F_1\) gives integral exponents \(e_l\) by negating the next coefficient of an integral constant-one series.
Comparing \(-zF_1'/F_1\) gives \(\sum_i\beta_i^r=\sum_{l\mid r}l e_l\), hence \(e_l=f_l\).
For a linear factor the positive Fourier coefficient at \(n\) of its log modulus is \(-(\gamma^\flat)^n/(2n)\).
This follows by the logarithm series inside, reflection outside and \(L^2\) convergence on the boundary by square summability.
Reflection commutes with positive integral powers.
Writing \(s_r=\sum_i(\beta_i^\flat)^r\), the uncorrected real list and its transform are
\[
  x_n^{(0)}=(s_{pn}-s_n)/(pn),\qquad
  (Kx^{(0)})_n=\frac1{pn}\sum_{d\mid n}\mu_{\rm M}(d)(s_{pn/d}-s_{n/d})=y_{pn}.
\]
Indeed \(p>M\) splits the divisors into \(d,pd\) with opposite Möbius weights.
This uses only the identities of v120 and v122.
Inverting the cyclotomic factorization with \(1-z\) at order one gives \(A/B=\prod_s(1-z^s)^{c_s}\) with integral signed exponents.
The power \(p\) cancels the division by \(p\) in \(x\), adding \(\sum_{d\mid n}c_{n/d}/d\), hence \(c_n\) after \(K\).
The \(z^p\) corrections have no positive frequency below \(p\).
Thus the real lift condition holds simultaneously for every choice before any complex change of factors.

Starting with \(A_p=B_p=1\), adding a signed binomial exponent at \(s\) changes \(x_s\) by that integer and leaves earlier entries unchanged.
Successive rounding with either tie choice achieves \(|x_s|\le1/2\), placing positive powers on the numerator and negative powers with reversed sign on the denominator.
The density \(\sum_{n=1}^M(n/M)^a x_n z^n\) has the prescribed positive coefficients and \(L^1\) norm at most its \(L^2\) norm, at most \(\sqrt M/2\) for either weight.
Together with (2) this gives the two infimum bounds of v145 in their respective ranges.
They have matching order for \(G\ge b\).
For \(G\to0\) there is no assertion of matching order.

For \(I_a\) as in [v145](../../claims/Yin_C_G0917_v145.md#changes), adding and scaling measures gives subadditivity for products and exact absolute homogeneity for powers, including inversion.
The unweighted linear factor costs at most \((\sum n^{-2})^{1/2}<2\).
The weighted data \((\gamma^\flat)^n/M\) cost at most \(1/M\) by the Poisson probability centered at \(\overline{\gamma^\flat}\), or the atom there for a unit base.
For arbitrary constant-one complex polynomials \(C,D\), put \(d=\deg C+\deg D\) and \(X=CU^t,\ Z=DW^t\) for any integer \(t\ge1\).
Use \((U/W)^t=(X/Z)(D/C)\) and \(I_a((U/W)^t)=tpB_a(x)\).
With \(c_0',c_b'\) the two lower constants of (2) this gives, respectively,
\[
 I_0(X/Z)\ge c_0'tpV-2d,\qquad
 I_1(X/Z)\ge c_b'tp\sqrt M-d/M .
\]
Taking \(c\le c_0'/4\) for \(d\le ctpV\), or \(c\le c_b'/2\) for \(d\le ctpM^{3/2}\) when \(G\ge b\), retains at least half the lower bound.
This excludes \(X=Z\) and gives a lower bound of order \(tpV\) in either case.

For the [radial passage](../../claims/Yin_C_G0917_v145.md#transfer) take \(s=1/M,\ M'=m(X)+m(Z)\).
The scaled log modulus \(f_s\) of the ratio satisfies \(\|f_s\|_1=2h_s-m_s(X)-m_s(Z)\le2h_s\) by the two constant terms and Jensen.
Zeros on either circle give integrable logarithms.
At \(u=n/M\), the symbols \(u^a e^{\rho|u|}\chi(u)\), \(0\le\rho\le1\), have uniformly bounded derivative variation with fixed compact support.
The absolute second differences sum to \(O(1/M)\) by integration of first differences, giving bounded kernel \(L^1\) norm by the two bounds used for the grid.
Apply \(\rho=1\) to \(-2f_s\).
For a base of depth \(v\) and argument \(\theta\) the resulting real exponential rate is \(s-|v-s|\), compared with \(-|v|\) before scaling.
They agree for \(v\le0\).
For \(v>0\) the excess entry is
\[
 (n/M)^a e^{\mathrm i n\theta}
 \int_{-v}^{-v+2\min(v,s)}e^{nw}\,dw .
\]
The upper endpoint is at most \(s\).
Use the translated Poisson probability or atom with the \(\rho=0\) kernel for \(w\le0\), and the translated atom with \(\rho=Mw\) for \(w>0\).
The translation is by \(-\theta/(2\pi)\).
Subtract the excess for numerator occurrences and add it for denominator occurrences.
These finite kernels can be integrated coefficientwise and the total lengths are at most \(2M'\).
Thus \(I_a(X/Z)\ll h_s+M'\) for both weights with complex entries.
This checks the extension of v26 and the division by \(M\) in v135 (5).

For [v27 (2)](../../claims/Yin_C_G0917_v27.md#statement) the logarithmic derivative is regular at zero.
Use \(N=M\), one interval \([1,M+1)\) and its Taylor polynomial through \(M\), possibly zero.
Then \(\mathcal B\le\log(M+1)\) and the last logarithm is \(O(1+M')\).
I checked uniformity in the proof even for arbitrarily large degrees and long initial agreement.
The power substitution preserves the height and Jensen weights at the adjusted depth and adds an initial zero model with zero partition cost.
Bounded overlap charges the weighted zeros by \(O(M'+Z_{X-Z})\) after removing the initial monomial from the difference.
In the slab comparison the scaled disk factors remove the poles and cost at most \(M'\) in logarithmic mean.
The analytic logarithm contributes \(O(h_s/a_*)\) in mean derivative at depth \(a_*/4\) on a slab of scale \(a_*\ge8s\) in the transformed notation.
The loss threshold \(a_*J/100\) at one point grows by at most \((5/3)^2\), leaving the decay \(e^{-a_*J/2}\) in v27 (12).
For the zero model this directly controls the spherical derivative.
For the other interval even the whole-slab cost in (6) apart from zeros sums to \(O(1+\log(M+1))\) by its endpoint ratio.
The exceptional costs in (11) sum geometrically and the \(O(\log(2+M'+\log(2+h_s)))\) term costs \(O_\epsilon(1+M')+\epsilon h_s\) for arbitrarily small fixed \(\epsilon>0\).
Hence
\[
 tpV\ll 1+\log(M+1)+Z_{X-Z}+m(C)+m(D)+t(p+1)\mu ,
\]
using \(M'\le m(C)+m(D)+t(p+1)\mu\).
Here \(Z_{X-Z}\) subtracts the logarithm of the modulus of the first nonzero coefficient even when that modulus is arbitrarily small.
For integral changes that coefficient has modulus at least one, so \(Z_{X-Z}\le m(X-Z)\).

For the signed shift, first use the unweighted lower and radial bounds on the unchanged pair \(U,W\).
Their measure difference is \((p-1)\mu>0\), hence \(U-W\ne0\) and \(U+\delta z^l W\ne0\) for both signs \(\delta\).
The [upper estimate following v25 (19)](../../claims/Yin_C_G0917_v25.md#targets) applies at every cutoff, including when \(q_*=\operatorname{ord}_0(U-W)>M\).
The triples are \((U,\delta z^l W,U+\delta z^l W)\) and \((1,\delta z^l,1+\delta z^l)\).
Their minors agree up to sign with \(\delta z^l(U-W)\) of order \(J=l+q_*\).
Both multipliers cost zero and the second form costs at most \(\log2\), with the zero form at \(l=0,\delta=-1\) omitted.

I checked the variable-radius argument in [v20 (12)](../../claims/Yin_C_G0917_v20.md#radial).
For \(l\ge q_*\) the second column has order at least \(J/2\), and for \(l=0,\delta=-1\) the third has orders \(q_*,\infty\).
In these cases the row estimates need no determinant count, using a single radial mean for an identically zero companion.
Otherwise the common orders are \(0,l,0\), all below \(J/2\).
Removing the common monomials from the three cross pairs gives equal nonzero integral constants in each pair and difference order greater than \(J/2\).
Harmonic normalization of both rows bounds their two losses at a common point by the disk Green integral with kernel bounded by \(\log(8d_*/|z-w|)\) for disk radius \(d_*\).
Two entries in each row reach half its maximum, so a cross-product of distinct columns is large enough for Jensen with weight at least \(\log(8/5)\).
This removes one of the three determinant counts.
The two others retain coefficient one each by the three-value inequality.
The disk averaging factors in v20 (15)–(16) tend to one for these counts, while the fixed larger enlargement charges only row zeros.
At depth \(t_*>16/J\) first charge disks with a denominator zero in their fourfold enlargement to row zeros.
The fraction failing the remaining loss test is bounded by \(\min(1,16W_*(s')/(Jt_*))\) for the sum \(W_*\) of pair means.
This costs \(O(1+\log(2+W_*(s')))\) for fixed enlargement.
On the remaining disks the spherical area is \(O(e^{-Jt_*/2})\) by the order bound and the factor three in Harnack's inequality.
Thus the variable cost for \(0<s'\le1/J\) retains only \(O(1+\log(1/(Js')))\) besides row costs and the logarithm of the means.
Averaging Jensen for the three differences at \(s'/2\) bounds the distinct determinant count by \(W_*(s'/2)/3+\log2+1/2\).
The coefficient can therefore be taken below \(3/4\) before absorbing \(W_*(s')/8\).
Iteration has ratio below \(6/7\) and summable logarithmic increments, with vanishing remainder since \(W_*(0)\) is finite for each fixed tuple.

Take \(s'=\min(1/M,1/J)\).
Monotonicity and removing the multiplier cost at most \(ls'\le1\) in passing back to \(h_{1/M}(U,W)\).
The spacing term is \(\log^+(M/J)\le\log M\) since \(q_*\ge1\).
This gives \(pV\ll 1+\log M+(p+1)\mu+m(U+\delta z^l W)\) uniformly in \(l\).
In both transfers the removable costs divided by \(tpV\), with \(t=1\) for the shift, are bounded by
\[
 \frac{1+\log(M+1)}{YV}+\frac{2\mu}{V}=o(1).
\]
Reducing \(c\) simultaneously for the degree and conclusion constants gives \(m(C)+m(D)+Z_{X-Z}\ge ctpV\) and \(m(U+\delta z^l W)\ge cpV\) in their respective ranges.
The complex-change assertion concerns the unshifted difference.

After adjusting leading signs, monic rational factors are integral and their constants are units.
Removing the gcd normalized at zero leaves the ratio and the measure difference unchanged and decreases the measure sum by twice the nonnegative gcd measure.
Both arguments therefore apply to the reduced representatives as well.
Finally, \(\mu\le Cg\) implies \(\mu\le\sqrt g\) eventually and at most \(16C\) occurrences at depth at least \(g/16\).
Thus the indicated ceiling works.
Since \(g\le\mu\le Cg\), \(Y\asymp1/\mu\) gives \(G\asymp1\) and \(V\asymp\sqrt L\), with the comparison constants understood.
For \(1\le G=o(L)\), \(V\sim\sqrt{L/(G\log8)}\).

### Source completeness, earlier findings and limits

I found the source evidence adequate for these uses.
I checked the statements on the local original pages of [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and [Vau77, Theorem 1 (2), p. 136](../../literature/pdf/Vau77.pdf#page=2).
I accept the former with auxiliary parameter one at modulus one and on the reduced classes above, and the latter at one frequency with truncated divisor maximum one and the \(X^{3/4}\) term absorbed by \(X^{4/5}\).
I also checked the mass-one normalization by doubling the [Smy08 Fejér identity, §4.1, p. 325](../../literature/pdf/Smy08.pdf#page=4) and the [Sha23 identity theorem, Theorem 7.16, p. 69](../../literature/pdf/Sha23.pdf#page=69) on the connected plane.
The [EPF26 simultaneous approximation](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) identifies the finite box method.
The prime proof agrees with [R0562 v1086](Yin_R_G0562_v1086.md#finding) at C0901 v29 (2).
[R1742](Yin_R_G1742_v1.md#finding) covers the exact v150 digest above, including the stronger (9).
The [v121 calculation](../../claims/Yin_C_G0917_v121.md#quadratic) is methodological precedent only.

I compared the used proof passages with [R1730](Yin_R_G1730_v1.md#finding), [R1736](Yin_R_G1736_v1.md#finding), [R1737](Yin_R_G1737_v1.md#finding) and [R1738](Yin_R_G1738_v1.md#finding).
The v134 and v143 proof texts through lines 269 and 138 match the respective reviewed digests.
For v144 through line 262, restoring the former Ford label at line 185 in memory reproduced the R1737 digest.
The present §4, (4.1)–(4.4) and Theorem 4.1, pp. 43–45 identify the square with density \(1/p\), prime cutoff \(D\) and level \(D^2\).
I read v145 before and after the display correction during review.
Restoring only the box and spacing at line 47 in the current first 185 lines reproduced the R1738 digest.
Both changes preserve the mathematical inputs.
I used the recorded checks of Tro21, corrected March 2023, Proposition 9.15 in R1736, BGW21 v4, §2.2 (2) and Lemma 2.6 in [R1501](Yin_R_G1501_v1.md#finding), and GK91, Theorem 2.2, p. 8 in [R1502](Yin_R_G1502_v1.md#finding).
The sampling and unordered count, Euler inversion, square-weight calculation and fixed-ratio second derivative estimate are justified locally.

For the radial bounds I compared [R1514](Yin_R_G1514_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1547](Yin_R_G1547_v1.md#finding) at the indicated interfaces.
The v20, v24, v25 and v27 texts through lines 559, 246, 532 and 348 match their reviewed digests.
I accept Ahl35, §21 (B₁), p. 181 and §26, pp. 188–189 at the recorded disk scope.
The meromorphic maps extend across the closed disks, with finite fibers when nonconstant and finite spherical boundary length.
For \(0,\infty,1\) or \(0,\infty,-1\), normalized area counts multiplicity and interior preimages count once.
The squared length bound \(8\pi^2 r S'(r)\) and integration in radius preserve coefficient one, also up to doubling by a limit.
Constant maps have zero area.
The disk potential uses [Cherry–Eremenko v2, §3, Theorems 3.1–3.2](../../claims/Yin_C_G0345_v904.md#area) with \(\Delta/(2\pi)\), including common-zero atoms.
I used the recorded Den09, Hay59, ABR01, Bel17 and Con26d conventions and statements at the scopes bound below.
I found no circular reliance.
I did not re-audit the original external proofs or perform proof-assistant verification.

This review gives no guarantee for a predetermined exceptional prime, no upper bound for the full power differences and no conclusion for lists outside the two depth restrictions.
It does not establish existence of a shrinking polynomial family or complete the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v151 Finite lifts and polynomial consequences](../../claims/Yin_C_G0917_v151.md#statement) | Lines 5–57, all data, (1)–(3), both regimes, full v145 conclusions at this cutoff, specializations and constants. |
| [Finding](#finding) | [v151 Blocks](../../claims/Yin_C_G0917_v151.md#blocks) | Lines 59–92, both discarded sets, common step, arbitrary start, comparability, gcd cases, all divisors, endpoints and (4). |
| [Finding](#finding) | [v151 Weighted tests](../../claims/Yin_C_G0917_v151.md#average) | Lines 94–141, pointwise and global sieve bounds, (5), both nets, uniform errors, simultaneous detection and total count. |
| [Finding](#finding) | [v151 Polynomial transfer](../../claims/Yin_C_G0917_v151.md#application) | Lines 143–157, arithmetic, upper bounds, changes, radial estimates, signs, shifts, normalization, reductions, absorption and limits. |
| [Finding](#finding) | [v150 Progression theorem](../../claims/Yin_C_G0917_v150.md#statement) | Full starting-prime assertion (1)–(2) and the additional comparability in (9). |
| [Finding](#finding) | [v150 Progression data](../../claims/Yin_C_G0917_v150.md#data) | All depth and growth assumptions with m equal to the fixed count bound, multiplicities and cutoff four. |
| [Finding](#finding) | [v150 Common step](../../claims/Yin_C_G0917_v150.md#step) | Box construction, conjugation, band and curvature scale (3)–(4). |
| [Finding](#finding) | [v150 Usable primes](../../claims/Yin_C_G0917_v150.md#good) | Weighted exceptions, endpoint differences and original-angle alignment (5). |
| [Finding](#finding) | [v150 Mean square](../../claims/Yin_C_G0917_v150.md#mean) | Both cross estimates, coherent ratios, moving band and uniform lower proportion (6). |
| [Finding](#finding) | [v150 Prime approximation](../../claims/Yin_C_G0917_v150.md#phase) | All prime samples in a block, both tails and uniform real derivative comparison (7). |
| [Finding](#finding) | [v150 Signed curvature](../../claims/Yin_C_G0917_v150.md#spacing) | Divisor control, spacing, size, largest-index domination and exponential margins (8)–(9). |
| [Finding](#finding) | [C0901 v29 prime mean](../../claims/Yin_C_G0901_v29.md#prime) | Proof of (2) with the integer parameter equal to the floor of Y, both denominator regimes, weights and truncations. |
| [Finding](#finding) | [v143 Covering estimates](../../claims/Yin_C_G0917_v143.md#statement) | Both rows of (1) with separate hypotheses for one set per block. |
| [Finding](#finding) | [v143 Costs](../../claims/Yin_C_G0917_v143.md#costs) | Positive frequencies, complex measures, real lists, Möbius normalization and normalized distance. |
| [Finding](#finding) | [v143 Finite grid](../../claims/Yin_C_G0917_v143.md#grid) | No aliasing, absolute grid average, real convex hull, sampling and multiset count. |
| [Finding](#finding) | [v143 Unweighted cover](../../claims/Yin_C_G0917_v143.md#value) | Divisor norm, threshold, floors and count at unbounded aspect ratio. |
| [Finding](#finding) | [v143 Weighted cover](../../claims/Yin_C_G0917_v143.md#derivative) | Full weighted list, columns, singular values, packing, metric and bounded aspect ratio. |
| [Finding](#finding) | [v134 Increment estimate](../../claims/Yin_C_G0917_v134.md#cancellation) | Lines 200–217, single interval with any fixed curvature ratio and any number of increment crossings. |
| [Finding](#finding) | [v144 Euler lists](../../claims/Yin_C_G0917_v144.md#data) | Definitions and conventions only, with the new cutoff and exterior conditions. |
| [Finding](#finding) | [v144 Squared weight](../../claims/Yin_C_G0917_v144.md#sieve) | Coefficient formula, (12), mass, coefficient sum and positive product at the smaller sieve cutoff. |
| [Finding](#finding) | [v144 Logarithmic test](../../claims/Yin_C_G0917_v144.md#lifts) | Pointwise log lower bound and conversion with the uniform approximation error. |
| [Finding](#finding) | [v145 Imported conclusions](../../claims/Yin_C_G0917_v145.md#statement) | All of (1)–(3) with v151 hypotheses, cutoff, exceptions, constants and full root list. |
| [Finding](#finding) | [v145 Arithmetic and rounding](../../claims/Yin_C_G0917_v145.md#interpolation) | Full reflected coordinates, independent corrections and both upper bounds with ordinary products alone. |
| [Finding](#finding) | [v145 Individual changes](../../claims/Yin_C_G0917_v145.md#changes) | Complex costs, powers, degree allowances, (4) and exclusion of equality. |
| [Finding](#finding) | [v145 Both polynomial inequalities](../../claims/Yin_C_G0917_v145.md#transfer) | Complex radial (5), normalized comparison, signed integral forms, all orders, absorption and common factors. |
| [Finding](#finding) | [v22 Integral Euler exponents](../../claims/Yin_C_G0917_v22.md#euler) | Successive expansion of the integral constant-one polynomial only. |
| [Finding](#finding) | [v120 Reflected traces](../../claims/Yin_C_G0917_v120.md#consequences) | Full-index coefficient identity (3) only. |
| [Finding](#finding) | [v122 Corrections at divisors](../../claims/Yin_C_G0917_v122.md#products) | Prime specialization of (7) through a cutoff smaller than the prime, independently of growth bounds. |
| [Finding](#finding) | [v130 Linear factor](../../claims/Yin_C_G0917_v130.md#linear) | Positive log coefficients (5), boundary limit and Poisson moments. |
| [Finding](#finding) | [v113 Fourier kernels](../../claims/Yin_C_G0917_v113.md#weights) | Second differences and bounded integral norm for all the indicated symbols. |
| [Finding](#finding) | [v26 Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise identities (2)–(4) extended to complex measures in v145. |
| [Finding](#finding) | [v135 Derivative cost](../../claims/Yin_C_G0917_v135.md#transfer) | Complex scaled comparison (5) divided by the cutoff. |
| [Finding](#finding) | [v27 Complex radial pair](../../claims/Yin_C_G0917_v27.md#statement) | (1)–(2) at one Taylor interval, including arbitrarily small initial coefficient. |
| [Finding](#finding) | [v27 Radial area](../../claims/Yin_C_G0917_v27.md#area) | Substitution, common zeros, weighted counts and whole-slab estimate. |
| [Finding](#finding) | [v27 Logarithmic derivative](../../claims/Yin_C_G0917_v27.md#logarithm) | Reflected disk factors and (8) at the transformed depth. |
| [Finding](#finding) | [v27 Slab estimates](../../claims/Yin_C_G0917_v27.md#normalized) | Order comparison, discarded costs and zero model in (9)–(12). |
| [Finding](#finding) | [v27 Radial summation](../../claims/Yin_C_G0917_v27.md#sum) | One original interval, extra zero interval, dyadic costs and absorption for (2). |
| [Finding](#finding) | [v25 Two integral rows](../../claims/Yin_C_G0917_v25.md#targets) | Upper bound (19) and lines 516–523 at every cutoff, including a zero form. |
| [Finding](#finding) | [v20 Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | Area normalization and coefficient one in (6)–(7). |
| [Finding](#finding) | [v20 Local area](../../claims/Yin_C_G0917_v20.md#local) | Green estimate, choice of cross-product and coefficient two in (9). |
| [Finding](#finding) | [v20 Variable radii](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) for the integral rows and both order cases. |
| [Finding](#finding) | [v20 Jensen weights](../../claims/Yin_C_G0917_v20.md#center) | Common zeros and simultaneous power substitution at the scaled depth. |
| [Finding](#finding) | [v20 Disk weights](../../claims/Yin_C_G0917_v20.md#averaging) | Enlargement losses in (15)–(16) and bounded row-zero cost. |
| [Finding](#finding) | [v20 Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Exceptional fraction, logarithmic cost and decay in (17). |
| [Finding](#finding) | [v20 Orders](../../claims/Yin_C_G0917_v20.md#orders) | Threshold including equality, zero companion, averaged (18) and contraction. |
| [Finding](#finding) | [v24 Single pair](../../claims/Yin_C_G0917_v24.md#area) | Area bound (2), Jensen (3) and large-depth control for the complex pair. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the dyadic prime count, total prime weight and small reduced moduli with absolute error. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Theorem 1 (2), one frequency, reduced approximation and both endpoints. |
| [Finding](#finding) | [Identity theorem](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16 for the entire limiting group sums. |
| [Finding](#finding) | [Fejér kernel](../../literature/pdf/Smy08.pdf#page=4) | Printed p. 325, §4.1, mass-one scaling of the identity only. |
| [Finding](#finding) | [Mahler normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability arclength and one-variable root formula. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with boundary zeros and initial monomial removed. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, mass and harmonic extension. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization and integrality at p. 3 and Theorem 7, including the unit-residue product. |
| [Finding](#finding) | [Integral factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic rational divisors after adjustment of leading signs. |
