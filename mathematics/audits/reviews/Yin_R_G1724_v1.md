---
author: Yin
---

# Independent whole-proof review of interpolation and determinant costs in C0917 v132

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (2) and (3) at the stated hypotheses, including the general two-row conclusion at lines 195–210.**
I found no missing mathematical premise or necessary repair.
The prime interval needs the stronger estimate actually available in v123, and the spherical area convention needs the source distinction below.
Both are resolved at the required scope.
This review makes no adoption or Task decision.

At 2026-12-13T10:34 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
My input was [C0917 v132](../../claims/Yin_C_G0917_v132.md#statement), working file lines 1–213, 12,336 bytes, SHA-256 `98308AE9503BD46E761008D9A7B7268DE4FF8BCE017C344122CA026A910D7E57`.
The supplied integration base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The reviewed mathematics is identified by the working inputs and anchors below.
I had no role in the development or repair and no proposer discussion.
I received the fixed input and scope, worked back from the two conclusions, then checked the deductions, dependency premises and necessary source estimates before comparing project review findings.
I used the later comparison also to check ancillary source locators.

### Quantifiers and choice of a sequence

The monic integer input with unit constant term has nonzero roots, a conjugation-invariant list and \(0<g\le\mu=\sum_i u_i^+\le M_0\).
The root list of the input polynomial retains all multiplicities.
For small \(g\), \(g\le G\le g^\delta\), so \(\delta\log(1/g)\le L\le\log(1/g)\) and \(\log j\le(1/\delta-1)L\).
The assumptions concern the powered arguments of all \(u_i>h\), with no separate bound on the number of such labels.
The case \(\mu_0=0\) does not require taking its logarithm.

If (2) fails as a uniform existence assertion, each fixed \(c=\epsilon,\ C=1/\epsilon\) admits violations at arbitrarily small \(g\), with all four external parameters fixed.
The lower bound for \(L\) therefore permits both extra restrictions in lines 70 and 83 simultaneously.
They serve different purposes.
Writing \(U_0=T/L=\epsilon^{-1/4}\), we have
\[
  1\ll U_0\longrightarrow\infty,\qquad
  U_0\le L^{1/32},\qquad T\le L^{33/32},\qquad
  \frac{2N}{CL/G}=2\epsilon^{3/4}\longrightarrow0 .
\]
Hence \(2N<M\) even after flooring.
For positive \(\mu_0\), (1) gives
\[
  2Th/g\le2\epsilon^{3/4}\log(1/\mu_0),\qquad
  \mu_0e^{2Th/g}\le\mu_0^{1-2\epsilon^{3/4}}\le\sqrt\epsilon
\]
eventually, and the zero case contributes nothing.
The stronger choice \(L\ge\exp(1/\epsilon)\) gives \(\log(1/\epsilon)\le\log\log L\), hence \(\log D=\log L+O(\log\log L)\).
Also \(\log Y=\log L-\tfrac12\log\log L\).
A fixed larger power of \(L\) as the sole upper bound for \(T\) would not by itself give this ratio of logarithms.

I checked [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and [the recorded statement](../literature/Ked07/Yin_U001.md#siegel-walfisz).
Modulus and residue one, \(A=3\) and fixed positive auxiliary parameter give \(E(x)=\pi(x)-\operatorname{li}(x)=O(x/\log^3 x)\).
This gives \(\sum_{p\le Y}\log p\ll Y\), hence \(\log Q\ll Y+s_0\log D=o(L)\).
For the open lower endpoint in line 136, partial summation gives
\[
 \sum_{Y<p\le D}\frac1p
 =\int_Y^D\frac{dt}{t\log t}
    +\frac{E(D)}D-\frac{E(Y)}Y+\int_Y^D\frac{E(t)}{t^2}\,dt
 =\log\frac{\log D}{\log Y}+O((\log Y)^{-2})=o(1).
\]
Here \(D>Y\) eventually.
Subtracting just the two \(O(1)\) remainders for the cumulative sum in [v123](../../claims/Yin_C_G0917_v123.md#means) would be insufficient.
The displayed prime-count input there supplies exactly the additional control.

### Uniform Taylor approximation and order selection

I checked [v124](../../claims/Yin_C_G0917_v124.md#data) through its order count with exponent \(j\), using \(r\) for the Taylor order.
The strict cutoff \(h<g\) retains a maximal label and both members of each retained conjugate pair.
The list is finite, positive in depth and has sum at most \(M_0\).
Since \(N\epsilon G/L=\epsilon^{3/4}\le1\), the radius hypothesis holds with \(B_0=1\), even at a cut of the circle.
The product called \(M\) there is \(Q\) here and eventually satisfies \(\log Q\le\sigma L/2\).
The input has \(L=o(T)\), \(T\le L^{3/2}\), \(\log N=L+O(\log L)\) and \(\log(jn)\le L/\delta+\log T=o(T)\) for \(n\le N\).

With real lifts \(\phi_i\) opposite on nonreal pairs and \(0,\pi\) on real labels, put \(\Phi_i=j\phi_i,\ U_i=ju_i\).
The box argument for at most \(m\) centers gives \(1\le q_0\le\lceil e^{4\sigma L}\rceil^m\) by differencing two multiples in the same box.
For \(q=Qq_0\) this gives
\[
 \log q\le(4m+1/2)\sigma L+o(1)<L/4,\quad
 |\varphi_i|=|q\Phi_i-2\pi Q l_i|
 \le2\pi e^{-7\sigma L/2}+e^{-3L/4}/T\le e^{-3\sigma L}.
\]
The nearest multiples at the first step are unique, giving opposite residuals and zero residual on a real label.
The initial phase uses the integer \(jn/d\) on the original argument, also when \(d\nmid n\).
For \(d\mid Q\) the divisibility test survives every shift and the residual divided by \(d\) gives the correct phase increment modulo \(2\pi\).
In v124 (4) the integral supplies the denominator \(n+qv\) and the outside \(1/j\) supplies the remaining factor.
The integral is entire even at the apparent singularity, and pairing makes the Taylor section real.

On the circle of radius \(e^{\sigma L}\) the extra growth exponent is at most \(e^{\sigma L}(e^{-3L/4}+e^{-3\sigma L})=o(1)\).
The lengths after division by \(j\) sum to at most \(2M_0(1+\log D)\).
Since \(nG\le T\), \(H^2e^{-\sigma L}=o(1)\) and \((\sigma-2h_0)Lk\ge8T\), the geometric Cauchy tail is \(O((1+\log D)e^{-7T})=O(e^{-3T})\).
Also \(qH^2/N\le e^{-(3/4-2h_0)L}/T\).
The box count is the simultaneous Dirichlet argument in turns, as in [EPF26, p. 8](../../literature/pdf/EPF26.pdf#page=8).
The derivative bound of [Sha23, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) applies on the closed disk and division by the factorial gives the coefficient estimate.

For the alignment step of v124 write \(b_*=\min(1/2,\pi/24)\) and \(c_0=b_* /(4\cdot24^m)\).
Subtracting the least index in a largest box gives at least \(b_*N/24^m-1\) distinct positive differences, with phase errors at most \(\pi/12+b_*\le\pi/6\).
Removing those below \(c_0N\) and using finitely many ratio \(1+\zeta\) intervals, \(\zeta=h_0/100\), gives a common interval \(\mathcal J\) with at least \(A N\) aligned indices for some fixed \(A>0\).
Its lower endpoint is \(x_0N\) with \(x_0\ge c_0\), and its upper endpoint is below \(N\).

Use \(t_i=u_i/g,\ \lambda_i=qU_i+\mathrm i\varphi_i\) and v124's floor \(\Lambda_i=\max(|\lambda_i|,\sigma qG/4)\).
The bounds on \(qG\) and the residual give \(2\sigma\le\alpha_i=-\log\Lambda_i/L\le1+O_m(1/L)\).
Write \(B=\max_i t_i/(\alpha_i-h_0)\), distinct from the clearing integer \(B_*\) in v132.
A maximal depth gives \(2/3\le B\le1/\sigma\) eventually.
Orders from \(x_0BU_0\) to \((1+\zeta)x_0BU_0\) lie below \(k\), have \(Lr\ge2x_0T/3\), and their count and minimum are each at least \(\eta k\) for fixed \(\eta>0\), since \(U_0\to\infty\) and \(k\le11U_0/\sigma\).
For example \(\eta=\zeta c_0\sigma/33\) suffices.
The maximum of \((n/N)t_i-(\alpha_i-h_0)r/U_0\) lies in \([-\zeta x_0,\zeta x_0]\) by using \(B\) for the upper bound and its maximizing label for the lower.
Below \(t_i=\sigma/4\) the expression is at most \(x_0((1+\zeta)\sigma/4-1.9\sigma\cdot2/3)<-\sigma x_0/2\).

Thus all maximizing masses lie in \(E=\{i:t_i\ge\sigma/4\}\), where the floor is inactive.
Replacing their maximum by the sum \(\mathcal M_r=\sum_{i\in E}e^{nU_i}|\lambda_i|^r\) costs in logarithm at most \(\log(4M_0/(\sigma g))=O(L)=o(T)\).
After multiplying the coefficient by \(jn\,r!\) and separating the initial phase, integration by parts at \(d=1\) gives the upper endpoint \(e^{nU_i}\lambda_i^r\) with a plus sign.
The lower endpoint and differentiated factor on \(E\) cost at most \(e^{-2nU_i}+rq/(n|\lambda_i|)\le e^{-c_0\sigma T/2}+4r/(\sigma c_0T)\) relative to its modulus.
The \(d\ge2\) terms on \(E\) cost at most \(\sum_{d\ge2}d^{-r}=o(1)\) relatively.
Off \(E\) the length bound gives \(O(njM_0 e^{-\sigma x_0T/3})=o(1)\) after normalization.
These are uniform additive errors in v124 (7), even when the normalized phase sum vanishes.

For \(x=n/N\), the normalized weights satisfy \(p_i'=T(t_i-\bar t)p_i\) and \(\bar t'=T\operatorname{Var}_p t\).
Their integrated variance and total variation are at most \(1/T\) and \(\sqrt T\), respectively.
On cells of length \(1/N\), each product \(p_i p_l\) changes by a factor at most \(e^{2G}\), giving the discrete variance bound including the last cell.
For \(D_0=L^{7/8}\) the geometric sum across components is \(O(N/D_0)\).
The demodulated arc amplitudes have modulus at most one and variation \(O(1+\sqrt T)\).
Partial summation on the **full** \(\mathcal J\) costs \(O_m((1+\sqrt T)/D_0)=o(1)\) after normalization since \(\sqrt T\le L^{3/4}\).
Within a component the angle difference has a representative of size at most \((mD_0+2)/N\).
Its multiple by \(q\) equals the residual difference because both are small and congruent modulo \(2\pi\).
Dividing by the minimum modulus \(\sigma qG/4\), then telescoping unit powers and using the variance bound, costs in weighted mean square
\[
 O_m\big(r^2(e^{2G}/T+D_0^2/T^2)\big)
 =O_m(T/L^2+L^{-1/4})=o(1).
\]
On the aligned subset the real pair factors are at least \(1/2\) before the unit powers, and the squared component masses sum to at least \(1/m\).
Cauchy–Schwarz bounds the linear error by the square root of the preceding bound.
Keeping nonnegative component squares elsewhere gives a normalized mean square at least \(A/(2m)-o(1)\) for each order.

Since the normalized sum has modulus at most one, with \(b=A/(4m)\) at least \(bN/2\) starts per order attain modulus at least \(\sqrt{b/2}\) eventually.
Counting pairs gives at least \(\gamma N\) starts with at least \(\gamma k\) successful orders each, for \(\gamma=b\eta/4\).
Take \(c_1=\gamma\) and \(\rho=\min(1/2,\gamma\eta)\).
At these pairs the additive error in (7) permits taking logarithms.
For the Taylor coefficient \(a_r(n)\) and each fixed positive integer \(B_*\),
\[
 \big|\log |B_*a_r(n)|+r\log H\big|
 \le\zeta x_0T+O(L)+\log(jn)+O_m(T\log L/L)
       +O(re^{-h_0L})+\log B_* .
\]
The terms after the first are \(o(T)\).
The half-width \((r/2)\log H\) is at least \((h_0/3-o(1))x_0T\).
Thus the same orders work after scaling and all exceed one eventually.
Adding any real linear term preserves at least \(\rho k^2\) weight.
This uses the interior margin of [v124's proof](../../claims/Yin_C_G0917_v124.md#orders), beyond its closed coefficient window alone.

### Growing degree and the product average

I checked [v115 (1)](../../claims/Yin_C_G0917_v115.md#statement) with its dependence on \(k\).
For \(K=k(k+1)/2\) and \(\tau=\rho/24\), the defect starting at \(K\) falls below \(\tau k^2\) after \(\lceil2k\log(1/\tau)\rceil\) increments of size \(k\) in the moment parameter.
Indeed each defect is multiplied by \(1-1/(2k)\).
Thus \(k\le s\le A_\tau k^2\) with \(A_\tau=1+2\log(1/\tau)\) sufficient for \(k\ge2\).
The exponent \(2s-K+\Delta_s\) starts at \(2k\) and increases.

For \(Y'=X^{1/k}\ge(2k)^{20}\), the central binomial bound in v115 gives \(\pi(Y')\ge Y'/(3\log Y')\) since each prime power level contributes at most one to the valuation.
After subtracting \(\sqrt{Y'}\) this exceeds \(2k^3\) for \(k\ge2\).
Any \(2k^3\) of these primes have product greater than \(X^{k^2}\) since each exceeds \(X^{1/(2k)}\).
The absolute Vandermonde product of \(k\) distinct entries is at most \(X^{k(k-1)/2}\), so some chosen prime separates the entries.
The class with fewer distinct entries costs at most \(k^{2(s+k)}X^{2k-2}\), and squaring the total number of classes bounds the loss from overlap by Cauchy–Schwarz.
In a distinguished class the common residue restriction on the other entries costs \(p^{2s-1}\) and summing the residue costs \(p\).
Translation preserves the power equations.
There are \(p^{k(k-1)/2}\) extensions of the prescribed sums to modulus \(p^k\).
Newton's identities at \(p>k\) give at most \(k!\) orders modulo \(p\), each with unique subsequent digits by the invertible Jacobian with Vandermonde determinant times \(k!\) up to sign.
Each residue has at most \(2X/p^k\) representatives.
The remaining prescribed differences cost at most \(J_s(\lceil X/p\rceil)\) by orthogonality and interval translation.
The exponent of \(p\) is \(2s+k(k-1)/2-k^2-(2s-K+\Delta_s)=-\Delta_s\), giving the asserted recurrence.
Including ceilings and classes costs \(\exp(O_\tau(k^2\log(2k)))\) per step.
The small range uses the maximum with \((2k)^{20kK}\), so the total loss is \(\exp(O_\tau(k^3\log(2k)))\).

The two convexity steps use the difference counts divided by \(H^{2s}\) as probabilities in the second step.
For each fixed first difference the inner weighted sum is a nonnegative even power, so the first count can be replaced by its maximum on the entire box before summing geometrically.
Taking absolute values then permits the second replacement.
For \(V=sH^r,\ a=|a_r|\) in the required window, the \(O(1+Va)\) nearest-integer groups have spacing \(a\) on each side.
After division by \((2V+1)^2\) the resulting bound is
\[
 O\left(a+\frac{\log(2V)}V+\frac{\log(2V)}{aV^2}\right)
 \ll_\rho (\log H)^{3/2} H^{-r/2}\le H^{-r/3}
\]
eventually, allowing both endpoints.
The other factors use trivial squares.
The box power \(H^{2K}\) cancels the two mean value powers \(H^{-2K}\).
The remaining exponent of \(H\) is at most \((2\tau-\rho/3)k^2=-\rho k^2/4\) before the loss, and at most \(-\rho k^2/8\) after it since \(k\log(2k)=o(\log H)\).
The \(4s^2\)-th root allows \(c_\rho=\rho/(32A_\tau^2)\).
Here \(k\le11\epsilon^{-1/4}/\sigma\), \(k^2=O_m(L^{1/16})=o(\log H)\) and \(\log H\ge h_0L/2\) eventually.
Consequently (4) holds with \(c_2=c_\rho h_0\sigma^2/242\) independent of \(B_*\) and the twist.
The threshold can depend on fixed \(B_*\).
Also \(\sqrt\epsilon L\ge L^{15/16}\to\infty\).

I checked [MV25, §24.1, Lemma 24.4 and Theorem 24.5, pp. 45–46](../../literature/pdf/MV25.pdf#page=53).
The lemma gives the distinct-residue bound just derived.
For the theorem take \(r=s/k\), so its moment parameter \(kr\) equals \(s\), its defect \(\tfrac12 k^2(1-1/k)^r\) is at most \(\tau k^2\) and its logarithmic loss is \(O_\tau(k^3\log k)\).
[Kerr, Mérai and Shparlinski v4, §2.5, Lemma 2.5, pp. 6–7](https://arxiv.org/pdf/2001.03380#page=6) explicitly credit Korobov's Lemma 3 and give the weighted product comparison with rational approximations.
The project proves its own unweighted bound directly.
No Diophantine condition on the free linear coefficient or uniformity from a fixed-degree theorem enters (4).

### Clearing denominators and controlling omissions

Fix \(Z\) after \(c_1\) and before using (4) with \(B_*=\prod_{p\le Z}p^Z\).
Counting multiples up to \(2N\) costs at most \(2N(Z2^{-Z-1}+s_0/Z)\le c_1N/32\) for sufficiently large fixed \(Z\).
All surviving primes of \(j\) in \(l\) then have size and valuation at most \(Z\), so \(l_{\mathcal Q}\mid B_*\).
Deleting primes of \(l\) in \((Y,D]\) costs \(o(N)\) more by the interval estimate.
For each allowed \(l\), a prime of a squarefree \(d\mid jl,\ d\le D\) either divides \(j\) and is included through \(D\), or divides \(l\) and is included through \(Y\).
Hence \(d\mid Q\).
No distribution law for the starting set or for products \(ab\) is assumed.

At step \(k\), take \(f_k\) to be the negative of the residual coefficient at \(k\) and divide by \((1-z^k)^{f_k}\).
This preserves integrality and clears that coefficient without changing the lower ones.
Logarithmic differentiation gives \(\sum_i\beta_i^k=\sum_{d\mid k}d f_d\).
Inverting and subtracting the reflected coefficient gives exactly the sign in line 98.
The radial difference is \(e^{jlu_i/d}-e^{-jlu_i/d}\), multiplied by the original phase and by \(\mu_{\rm M}(d)/(jl)\).
Interior and circle labels disappear.
On the allowed set the only omissions are the shallow labels and the large divisors of retained labels.
For \(u>0\), integrating the real exponential gives
\[
 \frac{e^{jlu/d}-e^{-jlu/d}}{jl}\le \frac{2u}{d}e^{jlu/d}.
\]
Thus the shallow contribution at \(d\) is at most \(2\mu_0 e^{2Th/g}/d\), and the retained one for \(d>D\) at most \(2e\mu/d\), since \(jl g/d\le2T/d<1\).

Write the squarefree divisor as \(d=bv\) with \(b\mid\operatorname{rad}j,\ (v,j)=1\).
Then \(v\mid l\), with no need for \(b\mid l\).
Dropping the squarefree and coprimality restrictions on \(v\) in the upper bound gives total weight at most \(2N\sum_b b^{-1}\sum_v v^{-2}\ll_{s_0}N\).
For the tail the inner sum is \(O(\min(1,b/D))\).
Even when \(b>D\) the resulting weight per \(b\) is \(O(N/D)\), with at most \(2^{s_0}\) choices.
This proves (5) with \(O_{s_0}(N(\sqrt\epsilon+M_0/D))\).
The sign in (6) is correct because \(f_{jl}\) is integral and the hypothesis already subtracts \(y_{jl}\).
The last coefficient of each individual cutoff in [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure) gives \(|x_i|\le W_M(x)\).
The separate \(x\)-tail before scaling costs at most \(2NW_M(x)\sum_{d>D}d^{-2}=O(N\epsilon^{5/4})\).
Multiplication of either total error by fixed \(B_*\) preserves \(o(N)\).

### Fourier comparison on the same starts

The sum of reciprocal divisor weights over \(n\le N\) is at most \(N\sum d^{-2}\).
A cutoff at \(2\sum d^{-2}/c_1\) leaves at least \(c_1N/2\) good starts.
The retained divisors satisfy \(d\mid Q,\ d\le D,\ (d,j)=1,\ d\mid n\), conditions unchanged under every shift since \(Q\mid q\).
This fixed test makes sense even on discarded images, where no integral comparison will be used.

For each such \(d\), \(1\le(n+qv)/d\le l_d=\lfloor2N/d\rfloor\le M\) at integral \(0\le v\le H^2\).
With the separate near-minimizer \(\sigma_{l_d}\) from v105 and Fourier convention \(\mathrm e(-nt)\),
\[
 x_{(n+qv)/d}=\frac{l_d\,d}{n+qv}
     \int\mathrm e(-nt/d)\mathrm e(-qvt/d)\,d\sigma_{l_d}(t).
\]
Changing the prefactor to \(l_d\,d/n\le2/c_0\) costs \(O_{c_0}((W_M(x)+1)qH^2/N)\) per term.
Both frequencies are integral.
Modulate by the first factor and push forward by multiplication by \(q/d\) on the circle.
Summing with coefficients \(B_*\mu_{\rm M}(d)/d\) gives a measure \(\sigma_n^*\) of variation \(O(B_*(W_M(x)+1))\).
The weighted uniform error is \(o(1)\) by the exponential bound on \(qH^2/N\).

The convolution series with terms \((2\pi\mathrm i)^r(\sigma_n^*)^{*r}/r!\), starting with unit mass at zero, converges in variation.
Its coefficients are \(\mathrm e(\widehat{\sigma_n^*}(v))\) and its norm is at most \(\exp(2\pi\|\sigma_n^*\|_{\rm TV})\).
The logarithmic cost divided by \(\sqrt\epsilon L\) is \(O(B_*(\sqrt\epsilon+1/(\sqrt\epsilon L)))=o(1)\).
Integrating the linear twists in (4) gives uniform \(o(1)\) for the corresponding product averages.
Since \(V_n(v)\) is real and the approximation error is uniformly \(o(1)\), the imaginary part of \(\widehat{\sigma_n^*}(v)\) is uniformly \(o(1)\).
The exponential therefore changes by \(o(1)\) when the approximate coefficient is replaced by \(V_n(v)\).

For each pair \(a,b\), translation injects the retained starts into the integers up to \(2N\).
On allowed images subtract the integer in (6) from the phase and use \(|\mathrm e(t)-1|\le2\pi|t|\).
The total distance is bounded by \(2\pi B_*\) times the two summed errors before scaling plus \(O(B_*Ne^{-3T})\).
The sum is \(o(N)\) uniformly in the pair.
On other images the phases are real, so the bound is two per image.
The mean distance from one is at most \(2(c_1/32+o(1))/(c_1/2)=1/8+o(1)\).
Averaging over the pairs leaves the grand mean with real part at least \(7/8-o(1)\), contradicting uniform cancellation.
This proves the existence of common \(c,C\) and a threshold in (2), without imposing the auxiliary sequence restrictions on the conclusion.

### Independent factors and the radial lower bound

For a factor \(1-\gamma z\), the log modulus has coefficient \(-(\gamma^\flat)^n/(2n)\) at \(n>0\).
This follows inside the disk by the series, on the circle by its \(L^2\) radial limit, and outside by extracting \(|\gamma|\) and using \(1/\bar\gamma\).
The finite signed logarithms are integrable even at shared boundary zeros, and conjugation gives reality.
Reflection commutes with positive powers.
With \(s_k=\sum_i(\beta_i^\flat)^k\), the uncorrected part of [v122 (7)](../../claims/Yin_C_G0917_v122.md#products) is
\[
 \frac1{jn}\sum_{\ell\mid\operatorname{rad}j}\mu_{\rm M}(\ell)s_{jn/\ell}
 =\sum_{d\mid jn}\frac{y_{jn/d}}d\sum_{\ell\mid(d,j)}\mu_{\rm M}(\ell)
 =\sum_{\substack{d\mid n\\(d,j)=1}}\frac{y_{jn/d}}d .
\]
This follows by expanding \(s_k/k=\sum_{v\mid k}y_{k/v}/v\) and grouping \(d=\ell v\).
The restricted inverse in (2) therefore gives \(y_{jl}\).

For **each** \(b\mid j\), including nonsquarefree \(b\), expand \(A_b/B_b=\prod_s(1-z^s)^{c_{b,s}}\) with finite signed integral exponents.
[Bell, Lemma 1 and Theorem 7, pp. 3 and 6](../literature/Bel17/Yin_U001.md#bel17-u001) give the factorization and integrality, with \(1-z\) at order one for constant-one normalization.
The correction raised to \(j/b\) contributes \(c_{b,s}/(bd)\) at \(n=bsd\).
It gives zero after inversion if \(b\nmid l\), and otherwise gives
\[
 \sum_{r\mid l/b}\frac{c_{b,l/(br)}}{br}
      \sum_{\substack{a\mid r\\(a,j)=1}}\mu_{\rm M}(a).
\]
Here \(r=ad\) combines the inversion index with the harmonic.
Only \(r\) supported on the primes of \(j\) survives, so \(br\mid l_{\mathcal Q}\) even with common primes in \(b,r\).
This also treats \(j=1\) and empty rows.
For example, for \(j=p\), taking \(A_1=1-z\) with all other corrections trivial gives correction \(1/p^2\) after inversion at \(l=p^2\).
This illustrates why the full valuation of \(l\) is used.
The argument uses no link between the factors, no bounded exterior count and none of the depth or sieve hypotheses of v122's own lower bound.

For each integer \(t\ge1\) write \(b=tj\) henceforth and let \(X=L_1R_2,\ Y=R_1L_2\) be as in v127, with constant-one integral rows and \(X/Y=(U/V)^t\).
Each \(F_i\) is integral by symmetry, including repeated and coincident powers.
Its measure is \(i\mu\) and substituted cyclotomic products have zero measure.
For the complete presentation,
\[
 m(U)-m(V)=j\mu\prod_{p\mid j}(1-1/p)>0,\qquad
 m(U)+m(V)=j\mu\prod_{p\mid j}(1+1/p)\le2^{s_0}jM_0.
\]
Common factors can be removed with constant term one by [Hun74, III.6.11 and III.6.14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) over the integers.
This preserves the difference and can only decrease the sum.
In particular \(X\ne Y\).
Since the boundary log modulus scales by \(t\), one has \(-2\widehat{\log|X/Y|}(n)/b=-2\widehat{\log|U/V|}(n)/j=x_n\).
Set \(M'=m(X)+m(Y)\) and \(s=1/M\) for v132's fixed \(M\).

The log maximum identity and the nonnegative radial means of constant-one polynomials give
\(\|w_s\|_1\le4h_s(X,Y)/b\) for \(w_s=-2\log|(X/Y)(e^{-s}z)|/b\).
For a base \(\gamma=e^u\mathrm e(\theta)\) with \(u>0\), let \(\epsilon_\gamma\) be \(+1\) for an occurrence in \(X\) and \(-1\) for one in \(Y\).
To recover \(x_n\), [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) subtracts from \(e^{sn}\widehat w_s(n)\) the sum over such occurrences of
\[
 \frac{\epsilon_\gamma\mathrm e(n\theta)}b
       \int_{-u}^{-u+2\min(s,u)}e^{vn}\,dv .
\]
Indeed the upper endpoint is \(u\) when the scaled base ceases to be exterior and \(2s-u\) otherwise.
Bases with \(u\le0\) need no correction.
The lengths sum to at most \(2M'\).
For \(v\le0\) the Poisson probability has coefficients \(e^{v|n|}\), with unit mass at zero for \(v=0\).
For \(0<v\le s\) use the cutoff symbol \(e^{vM|x|}\chi_0(x)\) equal to the exponential on \([-2,2]\), also taking \(v=s\) for undamping.
Translation by \(-\theta\) gives the displayed phase.
The symbols have uniformly bounded support, supremum and variation of the first derivative, allowing the corner at zero.
At scale \(l\ge1\) the absolute second differences sum to \(O(1/l)\) by integration of first differences of the derivative.
Bounding the kernel by \(O(\min(l,1/(l\|x\|^2)))\) gives uniform \(L^1\) cost.

Thus one measure interpolates the unweighted coefficients through \(2M\) with cost \(O((h_s+M')/b)\).
Using the same kernel bound for \(x\chi(x)\) at each cutoff \(l\le M\) gives the v105 weights through \(l\).
This needs neither integrality of a \(b\)-th root of \(X/Y\) nor an extension of the interpolation hypothesis beyond \(M\).
Applying (2) yields \(bL\le A_0(h_{1/M}(X,Y)+M')\) for a fixed \(A_0>0\).
This uses the proof of v127 (5) with the new \(M,L\), without importing its small-mass assumption.

### The two-row upper estimate and its source normalization

I checked the arbitrary-length part of [v25, lines 471–523](../../claims/Yin_C_G0917_v25.md#targets), including the use of [v20 (6)–(18)](../../claims/Yin_C_G0917_v20.md#ahlfors) over \(\mathbb Z\).
For \(D,E\in\mathbb Z[z]\setminus\{0\}\), write \(W_i=DL_i+ER_i\),
\(S=m(D)+m(E)+\mathcal M(W_1)+\mathcal M(W_2)\) with \(\mathcal M(0)=0\), and \(f=\operatorname{ord}_0(X-Y)\ge1\) finite.
Remove the largest common monomial of \(D,E\), preserving costs, and set \(k_0=\operatorname{ord}_0(DE)\) afterwards.
The triples \((DL_i,ER_i,W_i)\) are nonzero at zero and the determinant is \(\Delta=DE(X-Y)\) of order \(J=f+k_0\).
Their six costs total \(S_0\le M'+2S\).
All column determinants equal \(\pm\Delta\), so the constant vectors are proportional and the two forms cannot both vanish.

For \(dS_f=|f'|^2dA/(\pi(1+|f|^2)^2)\) in v20's local map notation, differentiation of the log Euclidean norm gives this measure plus common-zero multiplicities, with Laplacian divided by \(2\pi\).
[Ahlfors, §21 (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) and [§26 (b₁), pp. 188–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=33) give coefficient one on the simple interior count at three values.
His diameter-one sphere gives this same area ratio and half the boundary length of v20.
[Zhang v1, §1, Definitions 1.2–1.3 and Theorem A (1.1)–(1.2), pp. 2–4](https://arxiv.org/pdf/2307.04623#page=2) gives the unit sphere formula with area \(4\pi\).
After cancellation a nonconstant meromorphic map past a closed disk is open, orientation preserving and finite-to-one on a slightly larger disk, with finite spherical boundary length.
Constant maps have zero area.
The two triples \(0,\infty,\pm1\) are fixed.

**Source qualification.**
[Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526#page=2) confirm the domain and simple-count conventions.
I checked the displayed area form on p. 2 visually.
Its factor \(2\mathrm i/\pi\) gives total area \(4\) on the sphere, whereas the displayed metric gives \(4\pi\).
Using that form literally with the \(4\pi\) coefficient of Theorem 1.3 would lose a factor \(\pi\) on the count.
The two preceding sources independently support the normalization used in v20.
No such loss occurs in the project estimate.

For a disk of radius \(d\), Cauchy–Schwarz bounds the squared boundary length at \(r\) by \(8\pi^2rS'(r)\).
With \(n\) the distinct count in the enlarged disk, integrate \(S'/(S-n)^2\ge1/(C^2r)\) from \(d\) to \((1+\eta)d\) when \(S(d)>n\).
This gives (7) with additive \(C^2/\log(1+\eta)\) and unchanged count coefficient.
For three cross quotients, cancellation still places preimages among the row zeros and determinant zeros.
One quotient per disk needs no determinant count.
Indeed applying (7) to the row ratios on \(4E_c\) with factor \(3/2\) bounds both row Riesz masses there by \(O(1+n_0(64E_c))\), counting row zeros with multiplicity.
Let \(h\) extend the log Euclidean norm of the first two entries harmonically from a circle of radius in \((3d,4d)\) avoiding row zeros.
For each row divide by \(\exp(h+\mathrm i\widetilde h)\), where \(\widetilde h\) is a harmonic conjugate of its extension.
The disk Green kernel on the quarter disk is bounded by \(\log(8d/|z-w|)\) with integral \(O(d^2)\).
This follows by subtracting the logarithmic potential from its harmonic extension using [Cherry and Eremenko v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743#page=4), where \(2dd^c=\Delta/(2\pi)\) in measure notation.
These disks have finite mass, and the smooth part and common-zero atoms give the stated Jensen weights.

A single point in the quarter disk has total loss \(O(1+n_0(64E_c))\).
Two entries in each normalized row are at least half the largest in modulus, allowing distinct columns for a cross-product bounded below by the exponential of minus this loss up to absolute constants.
The pair norm is bounded above by \(2\sqrt2\).
Jensen at that point with radius \(2d\) gives weight at least \(\log(8/5)\) on \(E_c\), proving (8).
Applying (7) to the other two gives coefficient two in (9).

I checked the uniformity of (12) throughout \(0<s\le1/J\).

* In \(z=e^{-w}\), depth \(v=\Re w\), Jensen gives weight \((v-s)_+\) on area and common zeros.
  The latter and the log norm at the origin cost \(O(1+S_0)\) by nonzero integer initial coefficients and the alternatives in (10).
  Substitution by \(z^h\) multiplies orders by \(h\) and splits each nonzero root into \(h\) roots of depth divided by \(h\).
  At \(s/h\) both height and weighted distinct count are preserved.
  For each tuple take \(h\) large so that the substituted order is at least 16 and each log norm mean at depth \(1/4\) exceeds its center value by at most one.
  Since \(v\le2(v-1/4)\) at \(v\ge1/2\), the remaining deep area costs at most two per pair.
* On \(3s/4<t<1\), disks of radius \(\eta t\) and their 64-fold enlargements stay in the coordinate cylinder for \(\eta<1/512\).
  Integrating with density \((t-3s/4)/(\pi\eta^2t^2)\), the inner center disk of radius \(\eta v/(1+\eta)\) yields factor \((1-\eta)^2/(1+\eta)^3\) on \(v-s\) for \(s\le v\le1/2\).
  For enlargement \(\rho\), the outer disk of radius \(av/(1-a)\), \(a=\rho\eta\), and \(v/(1+a)<t<v/(1-a)\) give factor \(\rho^2(1+a)^2/(1-a)^3\) on \((v-s/2)_+\).
  Thus the determinant factor for \(\rho=1+\eta\) is \(1+O(\eta)\) independently of the additive constant, while \(\rho=64\) costs an absolute multiple on the row zeros.
  Nonnegative integration permits the exchange with area and counting measures.
* The additive term at \(t\le16/J\) costs \(O_\eta(1+\log(1/(Js)))\).
  Deeper disks with denominator zeros in \(4E_c\) are charged to row zeros.
  For the others divide each pair by the common analytic denominator from the Poisson extension of the log maximum at depth \(s\).
  Reflection and the integrable linear-factor series justify majorization even for shared boundary zeros.
  The modulus bounds are one, and division by the prescribed vanishing power followed by the maximum principle gives (17).
  The nonnegative denominator losses have total angular mean at most the sum \(W(s)\) of the pair heights, by Jensen.
  A center is bad if any loss exceeds \(Jt/16\) there.
  Markov's inequality bounds the bad fraction by \(\min(1,16W(s)/(Jt))\), whose integral against \(dt/t\) from \(16/J\) to one is \(O(1+\log(2+W(s)))\).
  On a good disk the Poisson bound at half radius gives loss at most \(3Jt/16\) on \(2E_c\).
  Since \((1-2\eta-1/16)/2-3/16>1/4\), the quotient differs from zero or one by at most \(2e^{-Jt/4}\).
  Cauchy's derivative estimate cancels the disk radius in area, leaving \(O(e^{-Jt/2})\), integrable uniformly against \(dt/t\) there.
  Returning from the substitution preserves \(Js\).

Normalizing by a column nonzero at zero gives agreement through \(J-1\).
If a column has order at least \(J/2\) in one row, both do, including the case of a zero polynomial in one row.
In each row pair that column with the column nonzero at zero.
The sum relation supplies the third value, so (12) has \(\kappa=0\) and the logarithm is absorbed into half the mean plus a constant.
For a zero entry use the single coordinate directly.
Each row maximum is at most twice its pair maximum.

Otherwise the three common orders \(r_i\) are below \(J/2\) with at most one positive.
Removing \(z^{r_i+r_l}\) from each cross pair gives equal nonzero integer constants and difference order \(J-r_i-r_l>J/2\).
Jensen at \(s/2\) bounds the distinct determinant count by each pair height there plus \(\log 2+1/2\), since \(|[z^J]\Delta|\ge1\) and \(Js\le1\).
Averaging gives \(W(s/2)/3\) plus this constant.
Thus the coefficient in (12) is \(2(1+O(\eta))/3<3/4\) for fixed small enough \(\eta\).
Absorbing the logarithm into \(W(s)/8+O_\eta(1)\) leaves contraction at most \(6/7\).
Iteration sums the extra \(i\log2\) geometrically and the remainder tends to zero for each fixed tuple by finiteness of \(W(0)\).
The estimates are uniform thereafter.
Reinsertion of a monomial only lowers a radial mean.

Finally take \(s=\min(1/M,1/J)\).
Monotonicity and \(m_s(DE)\ge-k_0s\ge-1\) give
\[
 h_{1/M}(X,Y)\le h_s(DEX,DEY)-m_s(DE)
       \le B_0(1+M'+S+\log^+(M/f))
\]
for an absolute \(B_0\), since \(J\ge f\).
This includes \(M<f\).
The separate lower bound and occupied-index hypothesis in v25 (18) are unused.

### Absorption, signed targets and limits

Once \(C\) is fixed by (2), \(M=\lfloor CL e^L\rfloor\) satisfies \(1+\log^+(M/f)\le1+L+\log(CL)\le3L\) for large \(L\).
Thus the two radial inequalities give
\[
 bL\le C_1(M'+S)+C_2 L,\qquad
 C_1=A_0(1+B_0),\qquad C_2=3A_0B_0 .
\]
Take \(b_0=\max(1,\lceil2C_2\rceil)\).
Then \(M'+S\ge bL/(2C_1)\) for \(b\ge b_0\).
For rows \((U^t,V^t),(1,1)\), complete or reduced, \(M'/(bL)\le2^{s_0}M_0/L\le1/(4C_1)\) eventually, uniformly in \(t\).
Consequently for \(tj\ge b_0\) and \(D,E\in\mathbb Z[z]\setminus\{0\}\),
\[
 m(D)+m(E)+\mathcal M(D+E)+\mathcal M(DU^t+EV^t)
 \ge \frac{tjL}{4C_1}\ge\frac{\delta tj}{4C_1}\log(1/g).
\]
Either identically zero form is omitted without integrating its logarithm.
This is the asserted extension of v127 (3).

For \(j=p^r,\ r\ge1\), only \(1,p\) divide the radical.
Take \(t=1,\ A_1=A,\ B_1=B\), the remaining corrections trivial, \(D=1,\ E=\pm z^a\).
The resulting products are exactly \(A^jF_j,B^jF_{j/p}\), including \(F_1\) if \(r=1\).
The two multipliers have measure zero.
The auxiliary form \(1\pm z^a\) has measure zero when \(a>0\), and at \(a=0\) has cost \(\log2\) or zero.
The target cannot vanish because the measures of its summands differ by \(j\mu(1-1/p)>0\).
Cancellation of leading or constant terms is allowed.
Taking also \(L\ge8C_1\log2\) allows \(c'=\delta/(8C_1)\) in (3).
All choices are uniform in the degree, multiplicities, corrections, shifts and permitted exponents.
For real exterior roots \(h=0\) leaves only powered angles \(0,\pi\), so two arcs suffice without an assumed bound on \(\mu/g\).

These are existential constants.
The proof gives no uniformity for unbounded \(m\) or \(s_0\), no unrestricted angular conclusion, no matching upper estimate, and no completion of the [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

I checked [Den09 v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) for the Haar probability logarithm and [Hay59, Part I, §1.2 (1.2), pp. 4–5](../../literature/pdf/Hay59--tifr17.pdf#page=8) for scalar Jensen after removing the initial monomial.
The root formula here uses total logarithmic measure, including multiplicities.
Circle zeros have zero Jensen weight and integrable logarithms.
The separate normalized-height issue in Den09 and the general display issue recorded for Hay59 do not enter these uses.
[ABR01, (1.15)–(1.16), Proposition 1.20 and Theorem 1.21, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) give the disk kernel, mass and harmonic reproduction.
The half-radius bound follows from \((1+r)/(1-r)\) at \(r=1/2\).
The logarithmic boundary application was checked above by factorization.
I found adequate identification and support for the estimates used.
I accept the external theorems at the checked statement, normalization and application scope.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.

After forming my findings I compared the relevant arguments and recorded scopes of [R1721](Yin_R_G1721_v1.md#finding), [R1704](Yin_R_G1704_v1.md#finding), [R1720](Yin_R_G1720_v1.md#finding), [R1709](Yin_R_G1709_v1.md#finding), [R1710](Yin_R_G1710_v1.md#finding), [R1713](Yin_R_G1713_v1.md#finding) and [R1714](Yin_R_G1714_v1.md#finding).
The proof prefixes of v124, v115, v121 and v122 of lengths 16,124, 9,969, 14,940 and 12,528 bytes respectively match the corresponding candidate digests.
For v127 I checked the current text including its qualified introductory comparison, which is outside the present implication.
I also compared the pertinent radial bindings of [R1514](Yin_R_G1514_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding).
The last also notes the area discrepancy.
The older density conclusions, bounded-list compactness, restricted-start sieve, angular projection and small-mass determinant theorem supply no premise here.
The new sequence, omissions, comparison and changes of scale were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v132 statement](../../claims/Yin_C_G0917_v132.md#statement) | Lines 5–63, definitions, fixed parameters, all quantifiers of (1)–(3), real exterior case, independent corrections, both signs and degree scope. |
| [Finding](#finding) | [C0917 v132 parameters](../../claims/Yin_C_G0917_v132.md#parameters) | Lines 65–123, joint sequence, both growth choices, all substitutions in v124, same starts after scaling, total weight, order ceiling and uniform estimate (4). |
| [Finding](#finding) | [C0917 v132 integer](../../claims/Yin_C_G0917_v132.md#integer) | Lines 125–164, fixed clearing integer, both exceptional sets, retained divisor equality, signs, all shallow and large divisor errors, (5)–(6) and interpolation tail. |
| [Finding](#finding) | [C0917 v132 transfer](../../claims/Yin_C_G0917_v132.md#transfer) | Lines 166–213, weighted measures, complex exponential, injective comparison and contradiction, complete and reduced two-row bound, prime powers, threshold and limitations. |
| [Finding](#finding) | [C0917 v124 data](../../claims/Yin_C_G0917_v124.md#data) | List, angle lifts, radius and all growth and prime-product conditions for the retained sum (1). |
| [Finding](#finding) | [C0917 v124 statement](../../claims/Yin_C_G0917_v124.md#statement) | Simultaneous step and starts, real polynomial, error and coefficient conclusions (2) in the joint limit. |
| [Finding](#finding) | [C0917 v124 shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Approximation (3), integer divisor stability, entire integral (4), reality and Cauchy tail. |
| [Finding](#finding) | [C0917 v124 interval](../../claims/Yin_C_G0917_v124.md#interval) | Aligned starts, range (5), depth cutoff and maximal mass (6). |
| [Finding](#finding) | [C0917 v124 normalization](../../claims/Yin_C_G0917_v124.md#normalization) | Positive mass normalization in (7), both endpoints, integral remainder, divisors above one and small labels. |
| [Finding](#finding) | [C0917 v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Integrated and discrete variance, variation and final cell in (8). |
| [Finding](#finding) | [C0917 v124 components](../../claims/Yin_C_G0917_v124.md#components) | Mean square (9), cross terms over the full interval and weighted phase error (10) with all scale inequalities. |
| [Finding](#finding) | [C0917 v124 orders](../../claims/Yin_C_G0917_v124.md#orders) | Pair count, fixed weight, individual logarithmic margin and stability needed for fixed integer scaling and unrestricted linear twists. |
| [Finding](#finding) | [C0917 v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Product estimate (1) with growing order, free linear term and fixed positive weight. |
| [Finding](#finding) | [C0917 v115 mean](../../claims/Yin_C_G0917_v115.md#mean) | Uniform moment parameters, primes, orthogonality and class counts. |
| [Finding](#finding) | [C0917 v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | Congruences, number of lifts, representative intervals, exponent recurrence and growth of the constant in (2). |
| [Finding](#finding) | [C0917 v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Convexity, positivity before box extension, (3), endpoint savings, loss and root extraction. |
| [Finding](#finding) | [C0917 v123 means](../../claims/Yin_C_G0917_v123.md#means) | Lines 127–130, prime count at modulus one, prime product and partial summation over the moving interval. |
| [Finding](#finding) | [C0917 v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Sign of the primitive difference before the outer minus in (3) only. |
| [Finding](#finding) | [C0917 v120 statement](../../claims/Yin_C_G0917_v120.md#statement) | Complete reflected trace and primitive Euler definitions, without the bounded-count density claim. |
| [Finding](#finding) | [C0917 v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Integral exponents and the exterior difference at all multiples with all multiplicities. |
| [Finding](#finding) | [C0917 v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Original lift and denominator in (2) including divisors of the powered index. |
| [Finding](#finding) | [C0917 v120 consequences](../../claims/Yin_C_G0917_v120.md#consequences) | Divisor identity (3) and reflected coefficient convention before corrections. |
| [Finding](#finding) | [C0917 v121 interpolation](../../claims/Yin_C_G0917_v121.md#interpolation) | Construction in (7)–(8) with independent cutoffs, changed prefactor, total variation and convolution exponential. |
| [Finding](#finding) | [C0917 v121 inversion](../../claims/Yin_C_G0917_v121.md#inversion) | Integer comparison, injectivity and complex exponential replacement only. |
| [Finding](#finding) | [C0917 v122 statement](../../claims/Yin_C_G0917_v122.md#statement) | Condition (1), including the full prime part of the cofactor, without using the lower bound (2). |
| [Finding](#finding) | [C0917 v122 products](../../claims/Yin_C_G0917_v122.md#products) | All rows of (7), inversion, signs, full valuations, independent powers at nonsquarefree divisors and the specialization at one. |
| [Finding](#finding) | [C0917 v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Notation for the prime part of a cofactor only. |
| [Finding](#finding) | [C0917 v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Probability circle, free complex measures, separate infima, feasibility and endpoint bound in (1). |
| [Finding](#finding) | [C0917 v127 statement](../../claims/Yin_C_G0917_v127.md#statement) | Product definitions, moving targets, zero form convention and exact scope of (3) with the substituted assumptions. |
| [Finding](#finding) | [C0917 v127 rows](../../claims/Yin_C_G0917_v127.md#rows) | Integral rows, complete and reduced measure identities (4), radial transfer argument of (5) with the new cutoff and lower bound. |
| [Finding](#finding) | [C0917 v127 determinant](../../claims/Yin_C_G0917_v127.md#determinant) | Spacing bound, two absorptions, arbitrary multipliers, zero forms, both signs and prime-power specialization under v132. |
| [Finding](#finding) | [C0917 v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Bounded kernel via second differences at all integer cutoffs. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Lines 53–111, positive Fourier coefficients, scaling and interpolation in (2)–(4) for arbitrary distinct integral constant-one pairs. |
| [Finding](#finding) | [C0917 v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Uniform sampled kernel estimate after (7) only. |
| [Finding](#finding) | [C0917 v25 targets](../../claims/Yin_C_G0917_v25.md#targets) | Arbitrary-length radial upper estimate (19) and its transfer through line 523, including a zero form and a cutoff below the order. |
| [Finding](#finding) | [C0917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial division and uniqueness for the reversal. |
| [Finding](#finding) | [C0917 v20 statement](../../claims/Yin_C_G0917_v20.md#statement) | Total logarithmic measure and omitted zero forms over the integers. |
| [Finding](#finding) | [C0917 v20 determinant](../../claims/Yin_C_G0917_v20.md#determinant) | Radial means, scalar Jensen (4), initial coefficients and hypotheses on the two triples. |
| [Finding](#finding) | [C0917 v20 ahlfors](../../claims/Yin_C_G0917_v20.md#ahlfors) | Spherical normalization, common atoms and distinct interior count in (6)–(7) with the source qualification above. |
| [Finding](#finding) | [C0917 v20 local](../../claims/Yin_C_G0917_v20.md#local) | Row normalization, Green bound and estimates (8)–(9) saving one determinant count. |
| [Finding](#finding) | [C0917 v20 radial](../../claims/Yin_C_G0917_v20.md#radial) | Both alternatives of (10), (11) and the uniform depth range in (12). |
| [Finding](#finding) | [C0917 v20 center](../../claims/Yin_C_G0917_v20.md#center) | Conformal change, Jensen identity (13), common zeros, substitution and truncation in (14). |
| [Finding](#finding) | [C0917 v20 averaging](../../claims/Yin_C_G0917_v20.md#averaging) | Both disk bounds (15)–(16), enlarged counts and absolute coefficient control. |
| [Finding](#finding) | [C0917 v20 deep](../../claims/Yin_C_G0917_v20.md#deep) | Angular losses, bad fractions, harmonic estimate and integrated good-disk decay in (17) and (12). |
| [Finding](#finding) | [C0917 v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | High and zero entries, low orders, (18), contraction and recovery at variable depth. |
| [Finding](#finding) | [C0909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Linear-factor reflection, positive Fourier sign and divisor inversion. |
| [Finding](#finding) | [C0147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed binomial representation with the order-one normalization. |
| [Finding](#finding) | [C0147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Pointwise log maximum identity integrated after scaling. |
| [Finding](#finding) | [C0147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization for polynomial pairs including common circle zeros. |
| [Finding](#finding) | [C0345 v904 area](../../claims/Yin_C_G0345_v904.md#area) | Disk Green potential and Riesz normalization only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3, modulus one and exponent three in the absolute error. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, root formula and logarithmic singularities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros after removing the initial monomial. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic definition, divisor product and integrality at every positive order. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel, mass and harmonic reproduction. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Common denominator and error in the simultaneous approximation attribution. |
