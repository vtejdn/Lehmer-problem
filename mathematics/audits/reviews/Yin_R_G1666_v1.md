---
author: Yin
---

# Independent whole-proof review of the weighted perturbation in C917 v102

<a id="finding"></a>
## Finding on the quadratic prefix and tail

**I support adoption of the entire fixed [C917 v102](../../claims/Yin_C_G0917_v102.md#statement) at its stated scope.**
For every fixed \(2<p<\infty\), \(0\le\gamma<1\) and finite \(C,D\ge0\), (1) implies both bounds in (2) uniformly in the integer cutoff, signed integral list and real decomposition.
The octave consequence and both assertions of (11) hold.
At \(\gamma=1\) even the first omitted octave can have unbounded quadratic mass.
I found no missing implication, unresolved necessary premise or circular use of the quadratic prefix.

At 2026-12-13T07:05 UTC I completed this mathematical inspection as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and had no proposer discussion.
I received the fixed candidate and review instructions, read the local rules and reconstructed the proof and required dependency arguments before consulting earlier project findings.
I checked all 284 lines of v102, SHA-256 `EC65B340FAC3B9BF7428953A76505BB3627C954634FA7CDA90D27A0792AD0231`.
I independently checked the required parts of [C917 v101](../../claims/Yin_C_G0917_v101.md#statement), lines 1–305, SHA-256 `31BE2E29866882E95C799F71DFB94EB89320BD388712F243A72143BB1B384FC1`.
In particular, I checked the small-output estimate with its **first-moment hypothesis alone** and separately checked the tail theorem under its quadratic hypothesis.

### Inputs from v88

The dilation product satisfies \(D_aD_b=D_{ab}\).
In \(KJ\) and \(JK\) the coefficient at \(D_l\) is \(l^{-1}\sum_{d\mid l}\mu_{\rm M}(d)=\mathbf1_{l=1}\).
Cancellation over \(\mathcal P\) alone leaves just the rough multipliers in \(K_{\mathcal P}J\), and \(J_{\mathcal P}K_{\mathcal P}=I\).
These are finite calculations at each output, valid through any prefix.

I checked the congruence estimate v88 (5), which is needed for the full range of \(\alpha\) in (6).
In its notation let \(U=B^{1/4}\) and \(D=|D_1|\).
The term at one handles \(D>U/2\) since \(B^{-1/8}D>B^{1/8}/2\), and zero is immediate.
For \(1\le D\le U/2\), removing the excluded prime powers and then a square costs at most \(O((\log(2Y)+\log(2+D))\zeta(2))\) in the reciprocal sum through \(U\).
Thus the remaining squarefree harmonic mass \(Z\) has the claimed lower bound.
Given any prior tests, deletion of a selected prime \(p\) multiplies the weight by \(p\) and injects its continuations into those omitting it.
The inclusion probability is at most \(1/(p+1)\).
The initial cap allows \(D^2\), and below \(p/2\) in absolute value the congruence cannot reduce the magnitude.
Above it, oddness and integrality make the omission contribution at least \((1-1/p)(p+1)^2/4\ge p^2/4\), including the final cap at \(U+1\).
This gives terminal capped mass at least \(ZD^2\), also with no eligible primes.

For \(|D_m|\le\sqrt B/2\), the added prime in \((\sqrt B,B^{3/4}]\) is uniquely recoverable from \(mp\le B\) and preserves the lower bound on the magnitude.
At most \(Y/\sqrt B\le Y^{-3}\) of its reciprocal mass is lost.
For larger values \(B^{-1/8}D_m^2>B^{7/8}/4\) covers the cap.
Since \(D\ge1\) in this case, \(ZD^2\gg D\log B/\log(2Y)\), as needed.

For v88 (6), the mean of \(W_1\) is \(z_N\) and its value on the units modulo the rough part \(v\) is \(e_N^0\).
The differences of \(W_a\) satisfy the congruences since for \(p\nmid a\) the new terms for \(ap\) have a factor \(p\).
An order-\(k\) character sees the indicator of multiples of \(m\mid v\) with coefficient \(\mathbf1_{k\mid m}/m\).
For \((a,k)=1\) and rough \(l\mid av/k\), taking \(d=(a,l)\) gives \(s=a/d,\ m=kl/d\) with \(m\mid v\), and the inverse is \(l=am/(ks)\).
This gives \(w_a(k)=(a/k)z_{aN/k}\).
Removing the part of \(a\) supported on primes dividing \(k\) leaves the coefficient unchanged.
The reciprocal sum of the removed factors is bounded by \(k/\varphi(k)\), so the \(\varphi(k)\) characters together cost precisely \(a'/k\) in the majorant (8) for the coprime part \(a'\).

At \(P_0=Y^{8/\alpha}\) the inverse probability of the conditioning event is \(O_\alpha(\log(2Y))\).
The independent-copy difference is integral, so its first absolute moment is at most twice the variance.
At \(P\) keep the prime-power components through \(P\) and resample the others independently.
Conditioning the original point on \(A_{P^2}\) then gives the copy the law conditional on \(A_P\).
In the unconditional second moment of the difference, orthogonality leaves twice the sum over orders having some prime above \(P\).
For these orders \(P^\alpha<k^\alpha\).
In (5) with \(B=P^\alpha\ge Y^8\), the logarithmic ratio is \(1/\alpha\), the large strips are disjoint and the other weights sum to at most \(\sum_{i\ge0}Y^{-2^i}\).
This verifies the telescope to the units with no loss depending on \(v\).
For \(v=1\) the discrepancy vanishes.

In v88 (9), within a fixed rough part the conjugated majorant is \(d_b(l)/\sqrt l\) for \(b=1,2\).
The adjoint multiplies the polynomial on the selected smooth parts by \(V_b\) and projects to nonnegative exponents, retaining \(u=dl\) at input \(d\).
Orthogonality and Hölder with exponents \(2s_0,2s_0/(s_0-1)\) cost \(\|V_b\|_{2s_0}s^{1/(2s_0)}\).
Each independent log factor is centered by its convergent series and bounded by \(2/(\sqrt\ell-1)\le7/\sqrt\ell\).
Endpoint convexity and \(\cosh x\le e^{x^2/2}\) give log cost at most \(49s_0\sum_{\ell\in\mathcal P}1/\ell+(\log s)/(2s_0)\).
Optimizing as in v88 with \(s_0\ge2\) yields \(\mathcal B(s,Y)\), including \(s=1\).
Taking absolute values first permits arbitrary entry restrictions, and the rough parts sum in squares.

### The additive error and first moment in v102

Fix \(F\ge1\).
A distinguishing prime for each unresolved pair suffices, and all allowed extra primes have reciprocal sum at most \(t^{2F-B}\le1\) when \(B\ge2F\).
Hence \(M=\sum_{l\ {\rm smooth}}1/l\ll\log(2Y)\).
For \(1\le s\le t^F,\ Y=t^B\), the logarithm of \(\mathcal B(s,Y)\) is \(O_{F,B}(\sqrt{\log t\,(1+\log\log t)}+1+\log\log t)=o(\log t)\).
This estimate is independent of \(H\) and of the magnitudes of the added primes.

With \(u_m=m/H\), squaring v88 (9) at \(b=1\) and dividing by \(H\) gives (3).
For (4), Hölder with \(p/2,p/(p-2)\) on the weights \(1/l\), followed by the \(p\)-th power, gives
\[
 u_m^\gamma |z^r_m|^p
 \le M^{p-2}u_m
 \left(\sum_{\substack{l\mid m\\l\ {\rm smooth}}}
     l^{(\gamma-1)/2}g_{m/l}/l\right)^2,\qquad
 g_i=u_i^{(\gamma-1)/2}|r_i|^{p/2}.
\]
Indeed \(l^{(\gamma-1)/2}g_{m/l}=u_m^{(\gamma-1)/2}|r_{m/l}|^{p/2}\).
The multiplier is bounded by \(1/l\) and \(\sum_i u_i g_i^2\le D^p\), giving exactly \(D^p(\log(2Y))^{p-2}\mathcal B^2\) up to the stated constant.
The calculation uses the zero extensions of \(x,r\).
Triangularity gives \(z=z^x+z^r\) on the prefix.

Take \(0<\alpha<(1-\gamma)/(p-1-\gamma)<1\).
Then \(\kappa=2(1-\gamma-\alpha(p-1-\gamma))/p>0\).
For \(B(1-\alpha)\ge1\) every \(N\le Ht\) qualifies for v88 (6).
Each \(k>1\) there exceeds \(Y\), hence \(m=aN/k\le N k^{\alpha-1}\le H\) even when \(N>H\).
Multiplication by \(N/H\) gives the weight \(u_m\).
Reduced fractions separate inputs at one target, and their unchanged smooth parts separate different targets.
Thus (3) pays for all the \(x\)-squares together, with the factor two from splitting and the outer logarithm absorbed in \(t^{o(1)}\).

For \(K<k\le2K\) at one target, there are \(O_\alpha(K^{1+\alpha})\) inputs and \(u_m\le tK^{\alpha-1}\).
Writing \(u_m|z_m^r|^2=(u_m^\gamma|z_m^r|^p)^{2/p}u_m^{1-2\gamma/p}\) gives the remaining Hölder factor
\[
 \left(\sum_{\mathcal M}u_m^{(p-2\gamma)/(p-2)}\right)^{1-2/p}
 \le |\mathcal M|^{1-2/p}(tK^{\alpha-1})^{1-2\gamma/p}.
\]
Consequently (4) on one smooth part contributes
\[
 \sum_{m\in\mathcal M}u_m|z_m^r|^2
 \ll D^2(\log(2Y))^{2(p-2)/p}\mathcal B(1,Y)^{4/p}
 t^{1-2\gamma/p}K^{(1+\alpha)(1-2/p)-(1-\alpha)(1-2\gamma/p)} .
\]
The exponent of \(K\) is \(-\kappa\).
Summation from \(K=Y\) costs \(Y^{-\kappa}/(1-2^{-\kappa})\) in place of that power.
With the logarithm and all targets the exponent of \(t\) is at most \(F+1-2\gamma/p-B\kappa+o(1)\).
Every sufficiently large fixed \(B\) works, in particular with \(B\kappa>F+2\) and the earlier restrictions.

This proves (7) for every allowed separating choice.
On \(U_0\), integrality gives \(\sum u_m\le W\) and \(u_m\le u_m^\gamma\) since \(u_m\le1\).
Hölder for the measure of masses \(u_m\) gives the factors \(W^{1/2}\) and \(W^{1-1/p}\) from (3) and (4).
For \(W\ge1\) absorption gives \(W^{1/p}\ll t^{o(1)}\) since both exponents are at most \(1-1/p\).
Raising to fixed \(p\) preserves the bound.
For \(W<1\) no absorption is needed, and empty sets have zero cost.
Adding (7) proves (8) with precisely the quantifiers of v101 (5).

### Why stopping is uniform before prefix recovery

I checked v101 (3) for arbitrary deletions, with \(u\) allowed to vary with \(t\).
Absolute domination precedes the final row restriction.
With \(c=1/100,\ \lambda=1/\log t\le1/8\), the local majorant has coefficients \((j+1)a_\ell^j\) and \(a_\ell=e^c\ell^{-1/2+\lambda}\le e^c2^{-3/8}<1\).
Thus the discarded initial primes have bounded cost.
For at most \(t^{L'}\) primes above \(t^B\), the sum of \(a_\ell\) is at most \(t^{L'-B/4}\) using \(a_\ell\le\ell^{-1/4}\).
When \(B>4L'+4\) their product of norm bounds \((1-a_\ell)^{-2}\) is bounded as well.
These convolutions can act first.
For the remaining primes, \(a_\ell\le e^{B+c}/\sqrt\ell\) and the reciprocal sum is \(O_B(\log(2u))\) by subtraction at the endpoints, or by \(\log t<u\log2\) if the lower endpoint is below two.

Within each block of identical outside part the row Gram entry at valuation difference \(j\) is bounded locally by
\[
 (j+1)a_\ell^j\sum_{h\ge0}(h+1)^2a_\ell^{2h}
 \le(2a_\ell)^j(1+O(a_\ell^2)).
\]
For \(r=2a_\ell\) the row and column sums between equal and opposite parities are bounded respectively by \((1+r^2)/(1-r^2)\) and \(2r/(1-r^2)\).
Successive coordinate bounds on zero-extended vectors give their products.
Replacing each parity class by its Euclidean norm preserves the squared norm and leaves at most \(t^L\) occupied classes.
All common factors cost \(\exp(O_B(\log(2u)))\).
The remaining unequal-parity factors admit a common majorant \(q_\ell=C_B X^{-1/2}<1\) on each dyadic interval, with \(\sum q_\ell^2\ll_B\log(2u)\).

For two fibers, the order-sensitive term of their pairing is proportional to the product of the two differences with coefficient \((1-q_\ell)/2\) times the outside kernel.
For the \(10,01\) sort it is \((1-q_\ell^2)/2\), and the \(00,11\) pairings are unchanged.
Each changing sort reduces the rank-weighted sum on a finite permutation set.
Deletion closure therefore gives \(|S|\le L\log t/\log2\) for each supported set.
If \(t^{1/u}\le2(\log t)^{16}\), then \(s=(\log t)/u\le\log2+16\log u+16\log s\) implies \(s\ll\log(2u)\).
Otherwise \(X>(\log t)^{16}\) and for \(h_X>0\) late primes the number of early primes is \(\lfloor X^{1/4}\rfloor\ge h_X X^{1/8}\) for all large \(t\).
Deleting the early primes first permits all independent replacements within each interval.
Hence \(\prod_X X^{h_X/8}\le t^L\) and \(\log X\ge(\log t)/(2u)\) on these intervals, giving \(\sum h_X\le16Lu\) in this case.

The early primes cost \(O_B(\sum_X X^{-1/4})=O_B(1)\) in the log of the weighted row sum.
With \(v_\ell=\sqrt u\,q_\ell\) at the other primes, those outside \(S\) cost at most \(\sqrt u\sum q_\ell^2\) and those inside cost \(1/\sqrt u\) each.
Enlarging the row sum to the cube uses positive weights throughout.
The symmetric two-term square inequality in v101 now controls the form, and taking the square root gives (3) with a constant independent of \(u,t\).

For (7) of v101 take \(F=L+\delta+1\), \(B>8F+4\) large enough for the first moment.
There are at most \(t^{L+\delta}\) residual input indices, all through \(Ht\).
The increments \(d_i\) sum to \(\delta\), starting at \(\delta/2\).
If a multiplier never stops, then \(l\le t^\delta\).
Each \(m=n/l\) occurs at most \(t^\delta\) times and \(w_t(n)/l\le e^2m/H\), giving (8) of v101.
For a first stop the later factors are unrestricted, so their sum cancels the later inverse factors exactly in (9).
All entries use \(k=hj\ge h>t^{\delta/2}\), with at most \(\tau(k)\) factorizations.
The conjugated bound per factorization is \(k^{-1}\sqrt{w_t(n)/w_t(n/k)}=k^{-1/2+1/\log t}\).
Only the finite input set \(\mathcal D_{\delta/2}(S)\) is needed.

At band \(i\ge1\) the prior product forces \(l_i>t^{d_i}\), hence \(\Omega(k)>2^i d_i\).
The processed primes exceed \(t^{2^{-i-1}}\), with at most \(t^{2F}\) extras above \(t^B\).
Taking \(u=2^{i+1}, L'=2F\) gives a norm bound
\[
 \exp\!\left(O_{L,B}(2^{i/2}(i+1))
             -\frac{c\delta\,2^i}{2i(i+1)}\right).
\]
Its sum is finite for fixed \(\delta>0\), uniformly in the last occupied band.
Band zero uses \(u=2\) directly.
The residual pairing costs \(t^{\delta-\rho+o(1)}\), while the stopped pairing costs \(O(\sqrt{Q_t(S)Q_t(\mathcal D_{\delta/2}(S))})\).
Absorbing half of \(Q_t(S)\) yields the asserted uniform estimate.
In particular its coefficient on the divisor energy is bounded independently of \(t\).

### Recovering the prefix in v102

For \(|y|>h\), either \(4|x|^2\ge|y|^2\) or \(|r|>|y|/2>h/2\).
This gives (9) with \(4(2/h)^{p-2}=2^p h^{2-p}\).
A fixed initial threshold costs at most \(4C+2^p h^{2-p}D^p\).
The half-open intervals meet without overlap because \(t_{j+1}=t_j^2\), and zero entries contribute nothing.
Below \(Ht^{-B_0}\), the factor \(u_n^{1-\gamma}\) saves \(t^{-B_0(1-\gamma)}\) against \(t^{2(p-2)}\).
The exponent is less than \(-1\), and the \(x\)-costs sum over disjoint entries.
For the rest the separate counts are bounded by \(4Ct^{4+B_0}\) and \(2^p D^p t^{2p+B_0\gamma}\).
Fix \(L\) larger than both exponents and increase the initial index as needed.
Stopping with \((\rho,\delta)=(1,1/2)\) gives inputs in \(\mathcal U_t(1/4)\).

The base of the recursion counts divisors of the original \(S_t\).
In \((H/(2U),H/U]\) each quotient \(n/m\) is at most \(2U\), so there are at most \(2Ut^L\) distinct inputs.
Since \(w_t(m)\le u_m\) there, the same Hölder split as above gives
\[
 \sum_m w_t(m)|r_m|^2
 \le D^2(2Ut^L)^{1-2/p}U^{-(1-2\gamma/p)}
 =2^{1-2/p}D^2t^{L(1-2/p)}U^{-2(1-\gamma)/p}.
\]
The ratio for successive octaves is \(2^{-2(1-\gamma)/p}<1\).
Starting at \(U=t^A\) gives exponent \(L(1-2/p)-2A(1-\gamma)/p<-1\) in \(t\), hence \(B_t(A)\le2X_t+O(t^{-1})\).

For \(1/4\le a<A\), the exponent for the large entries in (9) is at most
\[
 \rho_1(p-2)-a(1-\gamma)
 \le -(1-\gamma)(3+2/p)/16,\qquad \rho_1=(1-\gamma)/(16p).
\]
The \(x\)-term costs at most \(4X_t\).
The deep entries are covered by \(B_t(A)\).
For each remaining small entry \(m\) we have \(n/m<t^A\) for some \(n\in S_t\), so \(L+A+1\) is a uniform size exponent.
Stopping with \((\rho_1,\rho_1/2)\) gives strict quotient \(>t^{\rho_1/4}\).
Every input still divides an original member of \(S_t\) and now belongs to \(\mathcal U_t(a+\rho_1/4)\).
The error \(t^{-\rho_1/2+o(1)}\) is \(O(t^{-\rho_1/4})\) uniformly in \(a\).
Combining the three bounds gives \(B_t(a)\ll X_t+t^{-\rho_1/4}+B_t(a+\rho_1/4)\).
Thus \(\varepsilon_0=\rho_1/4\) works throughout (10).
At most \(\lceil4(A-1/4)/\rho_1\rceil\) iterations suffice by monotonicity beyond \(A\).
All parameters and the depth are fixed before the first scale is chosen, so repeated constants cannot introduce a loss in \(t\) or \(H\).

On \(S_t\), \(w_t(n)/u_n\ge e^{-2B_0}\).
For \(m<H\) put \(s=\log(H/m)\).
At eligible scales in v101 (10) the ratio \(w_t(m)/u_m=e^{-2s/\log t}\) has \(s/\log t\ge b\), doubling at each backward step.
The sum of the ratios is at most \(\sum_{h\ge0}e^{-2b2^h}\), with no eligible scale for \(m\ge H\).
Taking \(b=1/4\) gives \(\sum_t X_t\ll C\).
Both \(t^{-\varepsilon_0}\) and \(t^{-1/2+o(1)}\) sum over these scales.
This establishes the first assertion of (2) without invoking the quadratic tail.

### The endpoint from v101 and the octave consequence

Now write \(C_*=\sum_{n\le H}u_n|y_n|^2\).
I verified the endpoint argument of v101 assuming only a bound on \(C_*\) for the integral list.
Its own first moment follows from v88 (6), (9) and the separated-target argument (10) at \(\alpha=1/2\), using \(Y\ge t^{2F}\) and \(Y^{1/2}\ge t\).
All allowed extra primes still number at most \(Y\).
On occupied indices Cauchy–Schwarz gives \(W\ll t^{o(1)}(1+\sqrt W)\) and thus (5) of v101.
This derivation uses no perturbed-list result.

For a set \(S\) of \(s\ge1\) selected entries in \((RH,2RH]\), the targets \(M=N/l>H\) of v88 number at most \(2Rs\) and include those entries.
Taking \(Y\) a sufficiently large constant times \((2Rs)^2\) makes these \(l\le2R\) smooth and \(M/H\le Y^{1/2}\).
Through the intermediate cutoff the multiplier has at most \(\tau(l)\) factorizations, so v88 (9) with \(b=2\) costs \(\mathcal B\sqrt{C_*/R}\).
Above it each column costs \(O(\sqrt{M/(RH)})\ll (M/H)/\sqrt R\) by the reciprocal-square sum, including \(RH/M<1\).
Here \(e_M^0=0\), so v88 (10) pays for these columns.
The log of the loss is \(O(\sqrt{\log(3Rs)(1+\log\log(3Rs))})\), giving the norm bound
\[
 \|y|_S\|_2\ll_\xi(\sqrt{C_*}+C_*)R^{-1/2}(2Rs)^\xi .
\]
Applying it to the largest \(s\) entries and dividing by \(\sqrt s\) gives a summable fourth power over ranks and dyadic \(R\) for \(0<\xi<1/4\).

Consequently the class of v101 through \(Ht^{1/8}\) above \(H\) has size \(O_{C_*}(t^8)\), allowing \(L=9\).
Stopping with \((1,1/2)\) places its inputs below \(Ht^{-1/8}\).
The weight sum with \(b=1/8\) charges the prefix once up to a constant, and \(w_t(n)\ge u_n\) above \(H\).
This gives v101 (11) and hence \(O_{C_*}(R^{-1})\) quadratic cost per octave for these classes.
There are boundedly many entries above the fixed initial threshold.
All other nonzero entries omitted on this octave have \(t<(2R)^8\) and magnitude \(>(2R)^{-16}\), so the total remaining count is \(O_{C_*}((2R)^{64})\).
For a nonempty remainder the squared restricted estimate gives \(O_{C_*,\xi}(R^{-1+130\xi})\).
The choices \(1/260\) and \(\epsilon/130\) give the two asserted rates.
Summing the first dyadically proves the second bound of v102 (2) for the very same \(e^0\).
No earlier-prefix growth estimate was used.

Under v89 (2), the octaves ending at \(H2^{-j}\ge1\) partition the prefix.
For fixed \(0<\gamma<1\) their weighted error costs sum to at most \(D_0^p/(1-2^{-\gamma})\).
The zero-extension tail \(w\) therefore satisfies \(\|\mathcal F(w)\|_1\le\|\mathcal F(w)\|_2=\sqrt2\,\|w\|_2\) on the probability circle.
Matching columns at multiples of \([i,j]\) gives \(\zeta(2)ij/[i,j]^2\), so v89 (10) is exactly \(\|w\|_2^2\).
For \(0<r<1\), the coefficient of \(\log|1-rz|\) at positive frequency \(l\) is \(-r^l/(2l)\).
Square summability gives the boundary \(L^2\) limit, identified by pointwise convergence off the zero.
Dilation and the factor \(-2\) give \(J\), hence subtracting the prefix gives v89 (11) with the stated sign.
The reference to v89 (4) retains its finite integral extension, agreement through \(H\), error hypothesis and cost bound.
For such an extension the transform of its difference from \(e^0\) is the difference of the tails on all positive indices, as required there.
That stability result is separate from the proof of v102.

### Sharpness at \(\gamma=1\)

For \(H=D_0^2\) and the indicated nonnegative list, the dyadic piece at \(L\) vanishes beyond \(2LD_0\) and is bounded by \(d_L/L\).
Since \(d_L\) is integral, \(d_L^p\le d_L^k\) for \(k=\lceil p\rceil\).
The ordered tuples have least common multiple \(m\le(2L)^k\), at most \(\tau(m)^k\) choices for each \(m\), and at most \(2LD_0/m\) occurrences each.
For \(\eta=\xi/k^2\), the prime-power estimate after v33 (7) uses \(j+1\le2^j\le\ell^{j\eta}\) at large primes and finite suprema of \((j+1)\ell^{-j\eta}\) at the others.
Thus
\[
 \sum_{m\le(2L)^k}\tau(m)^k/m\ll_{k,\xi}
 \sum_{m\le(2L)^k}m^{-1+\xi/k}\ll_{k,\xi}L^\xi .
\]
The weighted \(p\)-th power of the piece is therefore \(O_{p,\xi}((2L/D_0)L^{-p}(2LD_0)L^\xi)=O_{p,\xi}(L^{2-p+\xi})\).
For \(0<\xi<p-2\) the dyadic \(p\)-th roots sum, uniformly in \(D_0\).

For the lower bound \(ny_n=\sum_{i\mid n,\ i\le D_0}i\).
Each pair has \([i,j]\le H\), with at least \(H/(2[i,j])\) multiples in \((H,2H]\) by the stated floor inequality.
Together with \(n^{-2}\ge1/(4H^2)\) this gives the lower bound \((8H)^{-1}\sum_{i,j\le D_0}(i,j)\).
Counting residues by order gives \(\sum_{d\mid n}\varphi(d)=n\).
Expansion of the gcd and \(\lfloor D_0/d\rfloor\ge D_0/(2d)\) now give at least
\[
 \frac1{32}\sum_{d\le D_0}\frac{\varphi(d)}{d^2}
 \ \ge\ \frac1{32\zeta(2)}\sum_{n\le D_0}\frac1n ,
\]
where the second inequality sums the same divisor identity after division by \(n^2\).
This proves (11) with \(x=0\) and a fixed error bound depending only on \(p\).
Any bounded subsequence of quadratic prefix costs would bound those octave sums by v101, a contradiction.

### Sources, prior evidence and limits

I found the source support adequate for the steps used here.
I checked the local originals against the following source units and accept the two prime results at statement scope.

* [Williams, pp. 353 and 356](../literature/Wil74/Yin_U001.md#prime-product), (1.1) and Theorem 1 with \(k=l=1\), give the inverse product of order \(\log x\).
  The logarithmic remainder after subtracting \(1/\ell\) is summable, giving \(\sum_{\ell\le x}1/\ell=\log\log x+O(1)\) over primes.
* [Kedlaya, Spring 2007, p. 3, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus and residue one, \(A=3\) and auxiliary parameter one gives error \(O(x/\log^3 x)\).
  Partial summation has a convergent error integral with tail \(O(1/\log^2 x)\), giving the constant term needed to obtain \(\log(3/2)+o(1)\) on the prime interval in v88.
* [Hoeffding, p. 22, (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum) gives the same exponential moment for width \(2h\), with exponent \(t^2h^2/2\), as the local convexity proof in v88.
* [Bondarenko and Seip, arXiv:1402.0249v4, Lemmas 2–3, pp. 8–10](https://arxiv.org/pdf/1402.0249v4#page=8) concern completeness for extremal divisor-closed square-free sets and a bound on indices in complete sets.
  I checked this attribution separately.
  The coefficient sorting for equal weights within intervals is proved in v101 itself.

After forming my findings I compared the relevant arguments and bindings of [R1636](Yin_R_G1636_v1.md#finding) for v88, [R1637](Yin_R_G1637_v1.md#finding) for v89, [R1552](Yin_R_G1552_v1.md#finding) for the divisor estimate and [R1383](Yin_R_G1383_v1.md#finding) for the Fourier coordinates.
Their scopes agree with the uses above.
The endpoint left open in v88 and the tests left open in v89 are addressed here by the new estimates.
No earlier verdict supplies the new stopping or perturbation argument.

The proof allows \(H=1\), zero costs and empty supports, with both costs zero forcing \(y=0\) by prefix inversion and zero extension.
It gives no uniformity as \(\gamma\uparrow1\) or as \(p\) varies.
I did not re-audit entire external proofs, unrelated portions of the dependencies, subsequent applications or any proof-assistant formalization.
This is review evidence only, with no assessment decision and no resolution of the [common Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v102 statement](../../claims/Yin_C_G0917_v102.md#statement) | Weighted prefix hypothesis, both uniform bounds in (2), octave implication, function norms and limit at exponent one. |
| [Finding](#finding) | [C917 v102 sieve](../../claims/Yin_C_G0917_v102.md#sieve) | Prime choices, triangularity and (3)–(4) with the full weight and moment powers. |
| [Finding](#finding) | [C917 v102 discrepancy](../../claims/Yin_C_G0917_v102.md#discrepancy) | All of (5)–(8), separation, both sides of the cutoff, summation, occupancy and uniform first moment. |
| [Finding](#finding) | [C917 v102 classes](../../claims/Yin_C_G0917_v102.md#classes) | Threshold inequality (9), disjoint classes, small indices, cardinalities and first stopping application. |
| [Finding](#finding) | [C917 v102 recursion](../../claims/Yin_C_G0917_v102.md#recursion) | Base bound, level counts, strict quotient, fixed depth, uniform errors and (10). |
| [Finding](#finding) | [C917 v102 conclusion](../../claims/Yin_C_G0917_v102.md#conclusion) | Weight comparison, summation of all prefix costs and subsequent application of the single-cutoff endpoint. |
| [Finding](#finding) | [C917 v102 counterexample](../../claims/Yin_C_G0917_v102.md#counterexample) | Both parts of (11), real exponents above two, floor constants, logarithmic divergence and prefix consequence. |
| [Finding](#finding) | [C917 v101 statement](../../claims/Yin_C_G0917_v101.md#statement) | Single-cutoff hypotheses, both bounds of (2) and the octave refinement used to assess the endpoint. |
| [Finding](#finding) | [C917 v101 notation](../../claims/Yin_C_G0917_v101.md#notation) | Positive indices, natural logs, signed data, dilations, exact zero extension and normalization in (1). |
| [Finding](#finding) | [C917 v101 matrix](../../claims/Yin_C_G0917_v101.md#matrix) | Proof of (3)–(4) for variable u, arbitrary entry restrictions and extra primes. |
| [Finding](#finding) | [C917 v101 parity](../../claims/Yin_C_G0917_v101.md#parity) | Row Gram majorant, product of parity bounds, occupied classes and dyadic replacement. |
| [Finding](#finding) | [C917 v101 compression](../../claims/Yin_C_G0917_v101.md#compression) | Coefficient sorts, termination, both counting regimes, weighted quadratic form and attribution. |
| [Finding](#finding) | [C917 v101 test](../../claims/Yin_C_G0917_v101.md#test) | Full quantifiers of (5), uniform convention, prime separation and derivation from v101 (1) for the endpoint only. |
| [Finding](#finding) | [C917 v101 stopping](../../claims/Yin_C_G0917_v101.md#stopping) | All of (6)–(9) under (5) alone, including exact cancellation, uniform norm sum and absorption. |
| [Finding](#finding) | [C917 v101 summation](../../claims/Yin_C_G0917_v101.md#summation) | Weight sum (10) at both depths, tail classes, fourth moment, remaining ranks and octave exponents. |
| [Finding](#finding) | [C917 v88 statement](../../claims/Yin_C_G0917_v88.md#statement) | Signed integral setting and restricted estimate (2) with (3) at the fourth moment. |
| [Finding](#finding) | [C917 v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor conventions, normalized prefix and real octave endpoints. |
| [Finding](#finding) | [C917 v88 harmonic](../../claims/Yin_C_G0917_v88.md#harmonic) | Prime estimates and complete congruence bound (5) with additional primes. |
| [Finding](#finding) | [C917 v88 cyclic](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough expansion, admissible targets, character coefficients and multiplicities in (6)–(8). |
| [Finding](#finding) | [C917 v88 conditioning](../../claims/Yin_C_G0917_v88.md#conditioning) | Coupling, variance, disjoint strips and completion of (6). |
| [Finding](#finding) | [C917 v88 rows](../../claims/Yin_C_G0917_v88.md#rows) | Both majorants of (9), torus projection, moment estimate and dependence on the number of smooth parts. |
| [Finding](#finding) | [C917 v88 simultaneous](../../claims/Yin_C_G0917_v88.md#simultaneous) | Target separation, prefix restriction and (10) through its discrepancy bound. |
| [Finding](#finding) | [C917 v88 tail](../../claims/Yin_C_G0917_v88.md#tail) | Two parts of (2) on selected rows and rearrangement for (3) at exponent four. |
| [Finding](#finding) | [C917 v89 statement](../../claims/Yin_C_G0917_v89.md#statement) | Octave assumptions of (2) and retained scope of (4) only. |
| [Finding](#finding) | [C917 v89 conventions](../../claims/Yin_C_G0917_v89.md#conventions) | Real lists, both Fourier signs, probability normalization and zero-extension function. |
| [Finding](#finding) | [C917 v89 perturbation](../../claims/Yin_C_G0917_v89.md#perturbation) | Provenance of the splitting and reduced-fraction count only. |
| [Finding](#finding) | [C917 v89 equivalence](../../claims/Yin_C_G0917_v89.md#equivalence) | Identities in (10)–(11) and the agreed-prefix difference used to describe (4). |
| [Finding](#finding) | [C917 v33 extension](../../claims/Yin_C_G0917_v33.md#extension) | Prime-power proof of the divisor bound immediately after (7) only. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Definitions and prefix inversion of the two divisor operators. |
| [Finding](#finding) | [C909 v8 arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Divisor estimate for every positive exponent, including the small-prime constants. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial limit, sign and positive-frequency formula (2) for the logarithms. |
| [Finding](#finding) | [Wil74 prime product](../literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 at modulus one, (1.1) and the reciprocal prime sum. |
| [Finding](#finding) | [Ked07 Siegel–Walfisz](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one and the partial summation for the prime interval. |
| [Finding](#finding) | [Hoe63 independent sum](../literature/Hoe63/Yin_U001.md#independent-sum) | Centered symmetric exponential moment in (4.12)–(4.16) for comparison. |
