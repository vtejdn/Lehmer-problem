---
author: Yin
---

# Prescribed coefficients and cyclotomic values on a reciprocal polynomial of small measure

<a id="origin"></a>
## Prescribing the values before choosing the roots

I developed this construction as a research delegate for Sheng Yin on 1 January 2027 UTC in [S103](../strategies/Yin_S_G0103.md#arithmetic) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating agent proposed combining a fixed coefficient prescription with exact cyclotomic observations and asked for the transfer to a rational polynomial.
The [first version](Yin_C_G1038_v1.md#statement) separates the linear and quadratic logarithmic averages.
The [earlier interpolation](Yin_C_G0910_v14.md#interpolation) chooses a nearby integral remainder after sampling, and [C910 v15](Yin_C_G0910_v15.md#statement) retains that remainder with a single denominator prime.
The [rational construction in C984 v5](Yin_C_G0984_v5.md#statement) addresses all monomials with a full signed permutation group.
Here the residue itself is fixed in advance, together with the two ends of the coefficient list.
Moving one angle near each specified point permits a large change in the logarithm of the absolute polynomial value there.
Inversion confines the main change to the prescribed order.
We also change the frequency scale in the first version to obtain polynomial bounds for the rational approximation.

<a id="statement"></a>
## Exact interpolation with all primitive inequalities

Use natural logarithms and the [circle integral in Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m\left(a\prod_i(X-x_i)\right)=\log|a|+\sum_i\log\max(1,|x_i|).
\]
Use the [cyclotomic conventions of Bel17, pp. 3, 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Write \(e(t)=\exp(2\pi\mathrm i t)\), \(y(t)=2\cos(2\pi t)\).

Fix \(0<\mu<1/10\), a nonnegative integer \(K\), real numbers \(b_1,\ldots,b_K\) and a finite nonempty set \(\mathcal E\) of positive integers.
Define
\[
 \Theta=\{\theta\in[0,1/2]:\operatorname{ord}e(\theta)\in\mathcal E\},
 \qquad a_\theta=y(\theta),\qquad h=|\Theta|,
 \qquad V(Y)=\prod_{\theta\in\Theta}(Y-a_\theta),\qquad
 Q_{\mathcal E}(X)=\prod_{j\in\mathcal E}\Phi_j(X).
\]
For \(\theta\in\Theta\) put \(h_\theta=\operatorname{ord}e(\theta)\).
The polynomial \(V\) is monic integral.
Indeed orders one and two give \(Y-2,Y+2\), respectively.
At any other order \(j\), pairing inverse roots in \(\Phi_j\) gives \(X^{\varphi(j)/2}\) times the corresponding monic trace polynomial evaluated at \(X+X^{-1}\).
Reading from the highest power down gives integral coefficients because each successive power of \(X+X^{-1}\) has leading coefficient one.

Fix \(R\in\mathbb R[Y]\) of degree less than \(h\) with all \(R(a_\theta)\ne0\).
Equivalently one can prescribe arbitrary real nonzero values at the \(h\) nodes by interpolation.
Assume
\[
 \sum_{\operatorname{ord}\zeta=j}\log|R(\zeta+\zeta^{-1})|>0
                    \qquad(j\in\mathcal E).                                      \tag{1}
\]
Require \(R(2)<0\) if \(1\in\mathcal E\).
If \(2\in\mathcal E\), restrict \(D\) to the parity with \((-1)^D R(-2)>0\).

For every sufficiently large positive integer \(D\) of the allowed parity, put \(n=D-1,\ d=2D\).
There is a real monic reciprocal polynomial
\[
 \begin{aligned}
 P(X)&=X^D F(X+X^{-1}),\qquad F\equiv R\pmod V,\\
 {}[X^{d-i}]P&=[X^i]P=b_i\qquad(1\le i\le K).
 \end{aligned}                                                                    \tag{2}
\]
Its roots are \(e^\nu,e^{-\nu}\) and \(n\) distinct nonreal inverse pairs on the circle, where \(\nu=m(P)=\mu\).
We call the roots on the circle neutral.
One representative from each pair, including the exterior pair, gives a jointly multiplicatively independent list modulo torsion.
Thus every positive power preserves the number of distinct roots.
The congruence in (2) is polynomial divisibility over the coefficient field.
Equivalently,
\[
                 P(X)\equiv X^D R(X+X^{-1})\pmod{Q_{\mathcal E}(X)}.             \tag{3}
\]
Indeed the two conditions specify the same values at all the indicated roots, which are simple zeros of the respective moduli.
For \(D\ge h\) the displayed representative is a polynomial, integral whenever \(R\) is integral.

Fix also a prime \(\ell\).
Assume \(R\in\mathbb Z[Y]\) and \(b_i\in\mathbb Z[1/\ell]\) for every \(i\).
There is a second choice satisfying (2)–(3) with one positive exterior root \(e^\nu\), its inverse, the remaining \(n\) distinct nonreal inverse pairs on the circle and the same joint independence.
For this choice we have
\[
 \begin{gathered}
 P\in\mathbb Z[1/\ell][X]\ \text{irreducible over }\mathbb Q,\qquad
 0<\nu=m(P),\qquad |\nu-\mu|<d^{-1000},\\
 \operatorname{den}(P)=\ell^J>1,\qquad
 \ell^J+\max_i|[X^i]P|\le d^C,\qquad
 m(\ell^JP)=J\log\ell+\nu.
 \end{gathered}                                                                 \tag{4}
\]
Here the denominator is the least positive common coefficient denominator and \(\ell^JP\) is primitive.
The quotient \((F-R)/V\) belongs to \(\mathbb Z[1/\ell][Y]\).
At every root of unity of order outside \(\mathcal E\), the value of this \(P\) has strictly negative valuation at every place above \(\ell\).

For both choices use [the products of v1](Yin_C_G1038_v1.md#statement) on the full root set \(\Omega\), with
\[
 \begin{aligned}
 P_{[r]}(X)&=\prod_{x\in\Omega}(X-x^r),\qquad
 W(k)=\sum_{x\in\Omega}\log|1-x^k|,\\
 W_j(r)&=\sum_{x\in\Omega}\log|\Phi_j(x^r)|,\qquad
 B_j(r,s)=\frac1d\sum_{x\in\Omega}\sum_{y\in\Omega\setminus\{x,x^{-1}\}}
                           \log|\Phi_j(x^r,y^s)|.
 \end{aligned}
\]
Here \(\Phi_j(X,Y)=\prod_{\operatorname{ord}\zeta=j}(X-\zeta Y)\).
Use the [ordered distance conventions](Yin_C_G1036_v10.md#statement) for \(Z_{rs}\), the log absolute resultant of \(P_{[r]},P_{[s]}\) divided by \(d\) for unequal powers and the log absolute discriminant divided by \(d\) for equal powers.
Write \(M=\max(r,s)\), \(g=\gcd(r,s)\), \(v=M/g\), \(g_d(r,s)=r+s-2\min(r,s)/d\) and \(c_*=3/2-\log\pi\).
Use the [choices in v1](Yin_C_G1038_v1.md#plan) at \(\mu/2\), with \(Q\) sufficiently large, \(B=10\log(2Q)\), \(\eta>0\) sufficiently small, \(A=8/\eta\) and any sufficiently small \(\delta>0\) fixed in advance.
Simultaneously for all positive integers \(j,k,r,s\) we have
\[
 \begin{gathered}
 W_j(r)>0,\qquad B_j(r,s)>0,\qquad B_1(r,s)\ge\log M\quad(r\ne s),\\
 |W(k)-k\nu|\le C k^{17/20},
 \end{gathered}                                                                 \tag{5}
\]
\[
 \begin{aligned}
 Z_{kk}&=g_d(k,k)\nu+\log n-\log k+c_*-A k^{-\eta}
                                       +O_{\le}(\delta k^{3/4}),\\
 Z_{rs}&=g_d(r,s)\nu+B\mathbf1_{v\le Q}g^{-\eta}
                                       +O_{\le}(\delta M^{3/4})\quad(r\ne s).
 \end{aligned}                                                                   \tag{6}
\]
The notation \(O_{\le}(u)\) bounds absolute value by \(u\).
All the discriminant, mixed resultant and primitive increment inequalities in [v1, (2)–(3)](Yin_C_G1038_v1.md#statement) hold.
The constants \(C\) and degree thresholds may depend on all fixed data, including \(\mathcal E,R,K,(b_i),\mu,Q,\eta,\delta\) and, for the rational choice, \(\ell\).
They are uniform in the degree and in the tested powers and orders.

<a id="signs"></a>
## Both binomial products with a single integral remainder

Take a positive even integer \(L\) and let \(\mathcal E\) consist of all its positive divisors.
Then \(Q_{\mathcal E}=X^L-1\).
Take \(R=-2\) and \(D\) odd, so (1) gives \(\varphi(j)\log 2\) at each specified order and the endpoint signs hold.
In particular \(D\equiv1\pmod L\) gives the fixed ordinary remainder \(-2X\).
For \(a\mid L\) the two choices in (2) and (4) give
\[
 P_{[a]}(X)\equiv-2^aX^D\pmod{X^{L/a}-1}.
\]
Indeed \(P_{[a]}(z)=\prod_{t^a=z}P(t)\) for \(z\ne0\), by even degree and the factorization of \(X^a-z\).
If \(z^{L/a}=1\), every \(t\) in this product satisfies \(P(t)=-2t^D\) and their product as roots of \(X^a-z\) is \((-1)^{a-1}z\).
Odd \(D\) gives the claimed sign.
Evaluate at \(z=1\) and, when \(2a\mid L\), also at \(z=-1\), using even degree in the latter evaluation.
Consequently
\[
 \boxed{\quad \prod_{x\in\Omega}(1-x^a)=-2^a\quad(a\mid L),\qquad
        \prod_{x\in\Omega}(1+x^a)=2^a\quad(2a\mid L).\quad}                        \tag{7}
\]
Taking \(L\) divisible by \(2a\) for every \(a\) in a prescribed initial interval imposes both tests there.
In particular all specializations at roots of unity of orders in that interval come from one integral polynomial.
Here \(W(L)=L\log2\), so the constant in (5) must satisfy \(C\ge(\log2-\nu)L^{3/20}\).
Even the weaker [v1, (5)](Yin_C_G1038_v1.md#plan) would require a constant at least \((\log2-\nu)L^{1/10}/\tau(L)\), where \(\tau\) counts positive divisors.

<a id="linear"></a>
## A nonnegative contribution at every primitive order

It suffices to treat \(K\ge1\), since for \(K=0\) we may prescribe \(b_1=0\).
Let \(s_1,\ldots,s_K\) be the power sums determined by the prescribed coefficients.
For a monic polynomial the formal logarithm of \(\prod_x(1-xz)\) has coefficient \(-\sum_x x^i/i\) at \(z^i\), so prescribing these sums is equivalent to prescribing the coefficients.

Use the even probability density
\[
             w(t)=1+2\sum_{j\ge1}c_j\cos(2\pi jt)
\]
with finitely many nonzero coefficients, constructed below.
Write \(U(t)=\log|1-e(t)|\).
The power series for the logarithm and the [integrable logarithmic bound](Yin_C_G1036_v9.md#average) give
\[
 \int_0^1 U(kt)w(t)\,dt=-\sum_{j\ge1}c_{kj}/j,\qquad
 \int_0^1 U(t-u)w(t)\,dt=-\sum_{j\ge1} c_j\cos(2\pi ju)/j.                      \tag{8}
\]
These follow by first using \(\log|1-\rho e(t)|\) for \(0<\rho<1\) and then taking \(\rho\uparrow1\).

Choose a large integer \(J_0>K\), an integer \(q>K\) divisible by all orders in \(\mathcal E\) and by all integers through \(J_0\), a large positive \(\Lambda\) and an integer \(N\ge\Lambda^2 q\).
The choices will be justified below with no dependence on \(d\).
Set
\[
 c_i=\frac{s_i-2\cosh(i\mu)}{d-2}\quad(1\le i\le K),\qquad
 c_{qm}=-\frac{\Lambda qm}{N(d-2)}\quad(1\le m\le N).
\]
Use zero at the other positions through \(qN\).
The second group contributes exactly \(\Lambda\) to \((d-2)\int U(t-\theta)w(t)\,dt\) at every \(\theta\in\Theta\).
Its contribution to \((d-2)\int U(kt)w(t)\,dt\) is
\[
 \mathcal H(k)=\frac{\Lambda k}{N}\left\lfloor\frac{N\gcd(k,q)}{k}\right\rfloor,\qquad
 |\mathcal H(k)-\Lambda\gcd(k,q)|
    \le\Lambda\min(k/N,q)\le\sqrt{k}.                                             \tag{9}
\]
Indeed \(k\mid qm\) requires \(k/\gcd(k,q)\mid m\).
For the Möbius function \(\mu_{\rm M}\) we have
\[
 \sum_{a\mid j}\mu_{\rm M}(j/a)\gcd(a,q)=\varphi(j)\mathbf1_{j\mid q},            \tag{10}
\]
by writing \(\gcd(a,q)=\sum_{b\mid a,\,b\mid q}\varphi(b)\).
A single frequency \(q\) contributing \(\Lambda k\mathbf1_{k\mid q}\) would give \(-\Lambda p^{b-1}\) at \(j=p^b\) for \(p^{b-1}\mid q,\ p^b\nmid q\).
The average in (9) avoids this loss up to its stated error.

<a id="primes"></a>
## Controlling the density and its logarithmic integral

For the quadratic terms take the [finite instructions and masses of v1, (10)–(11)](Yin_C_G1038_v1.md#profiles), with their truncation error at most \(\delta M^{3/4}/8\).
Thus the indices are bounded by a fixed \(T\), and the sums \(D_{rs}\) there approximate \(A k^{-\eta}\) at \(r=s=k\) and \(-B\mathbf1_{v\le Q}g^{-\eta}\) at \(r\ne s\).
All choices of \(Q,\eta,\delta\) obey the [inversion conditions of v1](Yin_C_G1038_v1.md#inversion) at \(\mu/2\), including the finite prime power conditions, and \(A>2Q^2 BQ^\eta\).

Change the prime scale to
\[
                  P_0=\kappa d/\log d,\qquad H=2\lfloor d^{5/8}/2\rfloor
\]
for a sufficiently small fixed \(\kappa>0\).
Use \(H\) distinct primes in \((P_0,8P_0]\) per instruction, disjoint between instructions, paired with \(p\equiv p'\pmod q\).
The [prime interval bound](Yin_C_G1036_v10.md#frequencies) gives \(\gg P_0/\log P_0\) primes.
Pairing by residues discards at most \(q\) primes, so enough pairs exist, all primes eventually exceeding \(qN,T\).
Use the [assignment of v1, (12)](Yin_C_G1038_v1.md#density).
For a mass \(\lambda\), take
\[
 c=\left(\frac{2\lambda}{dH(p+p')}\right)^{1/2},\qquad
 u_p=\epsilon c p,\qquad u_{p'}=-\epsilon c p',\qquad \epsilon\in\{1,-1\}.
\]
Put \(c_{pi}=u_p\) at the first index and \(c_{pi'}=-u_p\) if there is a second, with the corresponding choices at \(p'\).
Use zero everywhere else.
For each instruction,
\[
     \sum_p u_p/p=0,\qquad d\sum_p u_p^2/p=\lambda,\qquad
     |u_p|\ll (P_0/(dH))^{1/2}=O(d^{-5/16}).                                  \tag{11}
\]
The two cosines in the shifted integral (8) agree at \(pi,p'i\) for \(\theta\in\Theta\), and likewise at the second index.
Thus the prime terms contribute zero there.

Choose the signs to achieve
\[
 \frac12\le w\le\frac32,\qquad
 \|w-1\|_2=o(1),\qquad
 \sup_t\left|(d-2)\sum_{j\ge1}c_j\cos(2\pi jt)/j\right|\ll\log d.                \tag{12}
\]
For independent fair signs on the pairs, the sums of squared multipliers in the random parts of the density and the last sum at a fixed point are at most \(C_{\rm s} P_0/d\) and \(C_{\rm s}d/P_0\), respectively.
Each sign has at most four terms with frequencies at least \(P_0\), and (11) gives these bounds with \(C_{\rm s}\) independent of \(\kappa\).
The [two tails from Hoe63, Theorem 2, p. 16, (2.6)](../audits/literature/Hoe63/Yin_U001.md#independent-sum) bound the probability of exceeding \(u\) in absolute value by \(2\exp(-u^2/(2S))\) for a signed sum with squared multipliers summing to \(S>0\).
The widths are twice the absolute multipliers and a zero sum of squares needs no estimate.
Choose \(\kappa\) small and then \(C_{\rm t}\) large so that the respective tail bounds at \(1/4\) and \(C_{\rm t}\log d\) are at most \(2d^{-6}\).
Use a grid of \(d^3\) points.
Both prime sums have derivative \(O(d^2)\), by summing \(O(H)\) differentiated terms using (11) and \(P_0=O(d)\).
Interpolation proves the required uniform bounds for a single choice, since the initial block costs \(O(1/d)\) and \(O(1)\), respectively.
Finally orthogonality gives \(\|w-1\|_2^2=O(P_0/d+d^{-2})\) for all signs.

Write \(T_{rs}=\sum_{j\ge1}c_{rj}c_{sj}/j\).
The prime divisibility argument of [v1, (13)–(14)](Yin_C_G1038_v1.md#density) gives
\[
 \sup_{r,s}\frac{|dT_{rs}-D_{rs}|}{M^{3/4}}=o(1),\qquad
 (d-2)\int U(kt)w(t)\,dt=\mathcal H(k)+E_k+o(k^{17/20})                                 \tag{13}
\]
uniformly, with \(|E_k|\le\sum_{i\le K}|s_i-2\cosh(i\mu)|\) from the first \(K\) terms.
Indeed for \(M<P_0/(2qN+2T)\) the two frequencies either belong to the initial block or use the same prime, since a lone large prime would survive in the reduced ratio.
The initial block contributes \(O(1/d)\) to \(dT_{rs}\), and at the same prime (11) gives exactly \(D_{rs}\).
Otherwise \(M>qN,T\) eventually and a multiple \(Mj=pi\) forces \(p\mid M\), determining the prime uniquely since \(i\le T\).
At most two such positions occur, giving \(d|T_{rs}|\ll d^{3/8}=o(M^{3/4})\).
For \(k<P_0\) the linear prime sum vanishes by \(k\mid pi\) exactly when \(k\mid i\) and by (11).
For \(k\ge P_0\) its contribution after multiplication by \(d-2\) is \(O(d^{11/16})=o(k^{17/20})\).

<a id="sample"></a>
## Sampling and the diagonal constant

Use the [sampling procedure of v1](Yin_C_G1038_v1.md#sampling) with the density (12).
Divide \([0,1/2]\) into \(n\) intervals \(I_i\) of mass \(1/n\) for the law \(d\tau(t)=2w(t)\,dt\) there.
Sample \(t_i\) independently with conditional density \(2nw\) on \(I_i\).
The lengths \(l_i\) lie between \(1/(3n)\) and \(1/n\).
Let \(P_{\rm old}(X)=X^DF_0(X+X^{-1})\) have roots \(e^\mu,e^{-\mu},e(\pm t_i)\).

For these roots (6) holds at \(\nu=\mu\) with \(\delta/2\) in place of \(\delta\), with probability tending to one.
We detail the changes needed in the [mean calculation of v1, (19)–(20)](Yin_C_G1038_v1.md#means).
The formula remains
\[
 \mathbb E Z_{rs}=g_d(r,s)\mu-\frac{4n^2}{d}T_{rs}
       +\mathbf1_{r=s}(\log n-\log r+c_*)+o(M^{3/4})                              \tag{14}
\]
uniformly.
The distinct-index sum uses independent copies \(t'_i\) to subtract the within-interval averages from the product average.
The Fourier calculation of the latter uses only (8).
For the actual same-index terms the integrals of \(U((r\pm s)t)\) with nonzero multiplier tend to zero uniformly by Cauchy–Schwarz and (12), since their circle \(L^2\) norms are fixed and they are even.
The same reasoning applies after extracting the larger radii from the comparisons with \(e^{\pm\mu}\), using the uniformly bounded radial logarithms.
The real-root terms are unchanged.
For the copies with nonzero \(r\pm s\), the average probability that \(\|rt_i\pm s t'_i\|<u\) is \(O(u)\), where \(\|\cdot\|\) denotes distance to the nearest integer.
The [proof in v1](Yin_C_G1038_v1.md#means) uses only the length and density bounds above.
At fixed \(r,s\), truncating \(U\) then replacing \(t'_i\) by \(t_i\) gives limiting mean zero since \(w\to1\) in \(L^1\).
The probability bound controls the discarded tail uniformly.

For the difference at \(r=s=k\) we still have average \(-\log^+(n/k)+O(1)\) by the same length and density bounds.
To obtain the constant at fixed \(k\), write \(I_i=[u_i,u_i+l_i]\) up to endpoints and let \(f_i(v)=2nl_iw(u_i+l_iv)\) on \([0,1]\).
Then \(f_i\le3\) and
\[
 \frac1n\sum_i |2nl_i-1|\le 2\int_0^{1/2}|w-1|=o(1),\qquad
 \frac1n\sum_i\|f_i-1\|_1=o(1).
\]
Indeed \(2nl_i-1=2n\int_{I_i}(1-w)\), and subtracting \(2nl_i\) in the second bound adds at most \(2\int_0^{1/2}|w-1|\) to the first average.
For the independent rescaled arguments \(v,v'\), the logarithm equals
\(\log(2\pi k l_i)+\log|v-v'|+o(1)\) uniformly off the diagonal.
Since \(2nl_i\in[2/3,2]\), the first term averages to \(\log(\pi k/n)+o(1)\).
The error from replacing \(f_i(v)f_i(v')\) by one in the second integral is \(O(\|f_i-1\|_1)\), since \(\sup_v\int_0^1|\log|v-v'||\,dv'<\infty\).
The uniform double integral is \(-3/2\), giving \(\log(k/n)-c_*+o(1)\).
This proves (14) by the ordered-pair calculation of v1, since the remaining error is \(o(1)\) at each fixed pair and \(O(1+\log M)\) uniformly.

For [the centered sums of v1, (21)–(22)](Yin_C_G1038_v1.md#deviations), the fourth moment of the divided sum of residuals is still bounded and its variance tends to zero at each fixed pair.
The proof uses the bounded average density, independence and vanishing maximum interval length, all retained here.
The same-index estimates and the \(O(\log(2n))\) bound for each within-interval conditional mean also persist.
In the linear projections the kernel of v1, (19) satisfies
\[
 \|J_{rs}\|_\infty\ll
 \begin{cases}
 d^{-1}+H d^{-5/16}/P_0\ll d^{-11/16}\log d & (s<P_0),\\
 d^{-5/16} & (s\ge P_0).
 \end{cases}
\]
Indeed in the first case every contributing prime frequency \(sj=pi\) has \(j\ge P_0\), and in the second case there are at most two terms.
Use also the reversed bound for \(J_{sr}\).
The centered sum after division by \(d\) has projection variance \(o(1)\) at fixed powers and projection fourth moment bounded by a constant times
\(n^2(\|J_{rs}\|_\infty^4+\|J_{sr}\|_\infty^4)+n^{-2}\log^4(2n)\), by the independent sum expansion in v1.
Thus the two fourth moment bounds for \(Z_{rs}-\mathbb E Z_{rs}\) are \(O(1)\) below \(P_0\) and \(O(d^{3/4})\) above or at it.
For any fixed positive multiple of \(M^{3/4}\) as threshold, the [union bound of v1](Yin_C_G1038_v1.md#simultaneous) costs \(O(d^{3/4}/P_0)=o(1)\) in the upper range.
Below it use convergence in probability for fixed pairs and the summable bound \(O(M^{-2})\) for all pairs with given \(M\).
Together (13), (14), \(4n^2/d^2\to1\) and the chosen truncation give the assertion.

<a id="events"></a>
## The simultaneous bounds before interpolation

The [fourth moment and simultaneous estimate of v1, (15)–(16)](Yin_C_G1038_v1.md#linear) use just the bounds on lengths and densities already verified.
With probability at least \(3/4\), the deviation of \(2\sum_i U(kt_i)\) from its expectation is bounded by an absolute multiple of \(k^{4/5}\) for all \(k\ge1\).
The expectation of the sum is \((d-2)\int U(kt)w(t)\,dt\) on the circle by reflection.
The real roots contribute \(k\mu+2\log(1-e^{-k\mu})\).
It follows from (9) and (13) that on this event, for all sufficiently large \(d\),
\[
        |W(k)-k\mu-\Lambda\gcd(k,q)|\le C_{\rm lin} k^{17/20}\quad(k\ge1),               \tag{15}
\]
where \(C_{\rm lin}\) depends only on \(\mu,K,(b_i)\).
In particular the uniform little-oh in (13) costs at most \(k^{17/20}\) once the fixed data have been chosen.

The expected \(i\)-th power sum for \(1\le i\le K\) equals \(2\cosh(i\mu)+(d-2)c_i=s_i\).
Its variance is \(O_K(1/n)\), since each cosine oscillates by \(O_K(1/n)\) on its interval.
All errors are at most \(n^{-1/3}\) with probability tending to one.
Also
\[
 \log|F_0(a_\theta)|=\log|a_\theta-2\cosh\mu|
     +\sum_i\big(U(t_i-\theta)+U(t_i+\theta)\big).
\]
Its mean is \(\Lambda+O_{\mu,K,(b_i),\Theta}(1)\) by (8), the shifts at the prime pairs and the initial coefficients.
The centered fourth moments are bounded independently of the fixed frequencies.
For either shifted sum the bounded number of intervals within \(2/n\) of its singularity have bounded centered moments through order four, by subtracting \(-\log n\) and using the \(3n\) density bound as in v1, (15).
At distance between \(m/n\) and \((m+1)/n\) for \(m\ge2\) there are \(O(1)\) intervals of oscillation \(O(1/m)\).
Summing the variances and fourth moments and using independence proves the assertion for each sum, hence for their sum even when the singularities coincide at an endpoint.
A fixed bound on the deviations at all \(h\) points therefore fails with probability at most \(1/8\) if chosen sufficiently large.
We retain an event of probability bounded below independently of \(n\) on which all these estimates hold, in particular
\[
             \log|F_0(a_\theta)|=\Lambda+O_{\mu,K,(b_i),\Theta}(1)
                               \qquad(\theta\in\Theta).                           \tag{16}
\]
We discard the null sets of samples at endpoints or specified nodes.

<a id="solve"></a>
## Moving roots at the prescribed points

Write \(m=h+K\).
Select three disjoint blocks of \(m\) indices before sampling.
Each has one interval near each \(\theta\in\Theta\).
For the three blocks take intervals containing the points at distances \(4/n,8/n,12/n\) from \(\theta\), respectively, to its right except at \(1/2\), where we take them to the left.
If a point is a boundary choose either adjacent interval.
Every angle so selected is on the indicated side at distance between \(3/n\) and \(13/n\).
In each block also select \(K\) intervals containing distinct fixed points in \((0,1/2)\), all \(3K\) points distinct and away from \(\Theta\).
Take these points to be positive rational multiples of \(\sqrt2\).
For each such \(\beta\) there is a constant \(c_\beta>0\) with \(\|k\beta\|\ge c_\beta/k\).
Indeed for a nearest integer \(u\) the nonzero rational \(k^2\beta^2-u^2\) has bounded denominator and \(k\beta+u=O_\beta(k)\).
All choices are disjoint for large \(n\).
Only the first block will move.

Factor \(F_0=GH_0\), with \(H_0\) monic of degree \(m\) having the trace roots of the first block.
We construct a monic polynomial \(H_1\) of degree \(m\) for the new block.
First fix its top \(K\) coefficients below the leading one by assigning the block power sums required for the whole list to have sums \(s_i\).
A trace \(y\) contributes \(C_i(y)\), where \(C_0=2,\ C_1=Y,\ C_{i+1}=YC_i-C_{i-1}\), by the [trace recurrence](Yin_C_G0910_v14.md#coordinates).
These polynomials are monic integral of successive degrees for \(i\ge1\).
Each required block sum differs from the original one by at most \(n^{-1/3}\), so triangular substitution changes the ordinary power sums of its trace roots by \(O(n^{-1/3})\).
The logarithm identity preceding (8) then gives changes of \(O(n^{-1/3})\) in the top \(K\) coefficients since the original block sums are bounded.

Fix the last \(h\) coefficients uniquely by ordinary interpolation at the distinct \(a_\theta\), requiring
\[
              H_1(a_\theta)=\frac{R(a_\theta)}{G(a_\theta)}
                  = H_0(a_\theta)\frac{R(a_\theta)}{F_0(a_\theta)}.              \tag{17}
\]
Put \(m_\theta=2\) at \(0,1/2\) and \(m_\theta=1\) elsewhere.
Near each node we have \(|y(t)-a_\theta|\asymp|t-\theta|^{m_\theta}\) by the cosine formula.
Thus \(|H_0(a_\theta)|\asymp n^{-m_\theta}\), and (16) gives the same order for \(|H_1(a_\theta)|\) with constants depending on the fixed data.
The inverse interpolation matrix is fixed.
Consequently \(H_0,H_1\) are both within \(O(n^{-1/3})\) in coefficients of the polynomial
\[
                  V(Y)\prod_{\beta}(Y-y(\beta)),
\]
using the \(K\) fixed interior points of the first block.
Its roots are real and simple.
On disjoint small intervals about them the signs at opposite ends differ and the absolute derivatives are bounded below, also for the two nearby polynomials.
This gives a unique real root in each interval with displacement \(O(n^{-1/3})\) from its center.
At a node the mean value theorem and (17) sharpen the displacement to order \(n^{-m_\theta}\).
At \(2\) the old factor \(F_0(2)\) is negative, and at \(-2\) the sign of \(F_0(-2)\) is \((-1)^D\).
Whenever these nodes are prescribed, (17) preserves the signs of \(H_0\) there and the derivatives keep their signs, so the new roots stay inside \((-2,2)\).
Interior nodes allow either sign.

Write \(t'_\theta\) and \(t_\theta\) for the new and old angles in the first block near the node, respectively.
Then
\[
                   |t'_\theta-\theta|\asymp |t_\theta-\theta|\asymp n^{-1}.      \tag{18}
\]
At each of the other \(K\) positions both angles are within \(O(n^{-1/3})\) of their fixed interior point.
The polynomial with trace polynomial \(F=GH_1\) satisfies (2) exactly.
We next verify that the adjusted angles can avoid coincidences and sufficiently small distances at all powers.

<a id="density"></a>
## Conditional distributions after the adjustment

We give details because the intervals near the prescribed points shrink and the equations couple every moved angle to the other samples.
For a vector \(z\) of \(m\) angles define \(\Psi(z)=\sum_{t\in z} f(t)\), counting each coordinate, with
\[
 f(t)=\left(\left(n^{-1}\log|y(t)-a_\theta|\right)_{\theta\in\Theta},
                  \left(2\cos(2\pi kt)\right)_{1\le k\le K}\right).
\]
These are the [coordinates of C910 v14](Yin_C_G0910_v14.md#coordinates) with logarithm rows rescaled.
Let \(Y_1\) denote the vector of adjusted angles and \(B_2,B_3\) the two unchanged blocks.
For each block its \(m\) columns \(f'(t)\) form a matrix with norm and inverse norm bounded by constants independent of \(n\).
This holds also for the matrix obtained by averaging each column separately along a segment between two admissible positions on the same side of each node.

Indeed for a node column corresponding to \(\theta\), the matching logarithm entry is
\[
                 \frac{m_\theta}{n(t-\theta)}+O(1/n).
\]
It is bounded above in modulus and away from zero with constant sign on each side under (18) or the original interval bounds.
The other logarithm entries there, and all logarithm entries of interior columns, are \(O(1/n)\).
All lower entries are bounded.
The lower right block tends to the matrix with columns \((C_k'(y(\beta))y'(\beta))_{k=1}^K\) at the \(K\) interior points of the block in question.
This is invertible since \(y'(\beta)\ne0\) and the polynomials \(C_k'\) have degrees \(0,\ldots,K-1\) with nonzero leading coefficients.
These same bounds hold for the averaged columns, giving the assertion by the block triangular limit with diagonal entries bounded away from zero.

Condition on all original samples except one of \(B_2,B_3\), denoted by \(B\).
Work with the original product probability restricted to the event retained above, without renormalizing after restriction.
On this event
\[
                           \Psi(Y_1)+\Psi(B)=\text{constant}
\]
under the conditioning, by (2) and the prescribed sums.
Split into the at most \(2^h\) choices of sides for \(Y_1\).
For any two outcomes in one such part the averaged column bounds give
\[
                      c\,|B-\widetilde B|\le |Y_1-\widetilde Y_1|
                                      \le C\,|B-\widetilde B|.
\]
The lower and upper bounds follow by writing each difference of \(\Psi\) as its matrix of averaged columns times the difference vector.
Thus the image in each part has diameter \(O(1/n)\), and a cube of side \(u\) in the image has preimage contained in a cube of side \(O(u)\).
The conditional density of the original \(B\) is at most \((3n)^m\).
Covering by cubes gives a bound \(O(n^m)\) on the density of the restricted image measure with respect to Lebesgue measure.
In particular its one- and two-coordinate marginals have density bounds \(O(n)\) and \(O(n^2)\), respectively, each supported in a bounded number of boxes of side \(O(1/n)\).
The argument works separately with either spare block, so any specified unchanged angle can be kept fixed by using the block disjoint from it.

For a nonzero integer frequency and any shift, the subset of a turn sent within \(u<1/2\) of an integer has length \(2u\).
The preceding bounds give probability \(O(nu)\) for any such event involving one adjusted angle, including shifts by one unchanged angle.
For two adjusted angles integrate in a coordinate with nonzero multiplier first and use the support length \(O(1/n)\) for the other.
For two unchanged angles or the original samples the same bound follows from independence before restriction.
Combining repeated coordinates first, we obtain simultaneously for the original and the adjusted samples
\[
 \left\|\sum_i v_i t_i\right\|\ge n^{-5}(1+M)^{-4},
 \qquad 0<|\operatorname{supp}v|\le2,\quad v\in\mathbb Z^n,\quad
          M=\max_i|v_i|,                                                       \tag{19}
\]
where the angles in each application are those of the corresponding sample.
The excluded probability is \(O(n^{-2})\) by summing \(O(n^2 M)\) tests at each \(M\).
In particular all neutral distances needed below are nonzero.

<a id="independence"></a>
## Excluding relations of arbitrary support

Keep the original first block fixed and let the other \(n-m\) angles vary.
Locally the adjusted roots are continuously differentiable in the latter variables by (17) and simplicity.
Here one may use [TayInv, Theorem 1, p. 1, at the statement scope recorded in R1663](../audits/reviews/Yin_R_G1663_v1.md#source-findings-and-limits) on the map adjoining the value of the polynomial to its parameters, whose last derivative is nonzero at a simple root.
The original first block can also be varied in that description.
For a free coordinate \(t_i\), differentiation of the constraints gives
\[
             \frac{\partial Y_1}{\partial t_i}
                           =-D\Psi(Y_1)^{-1}f'(t_i).
\]
Consider a nonzero integer relation on the angles with prescribed rational right side, writing its left side as \(u^tY_1+\sum_i v_i t_i\) over the free indices.
Where some free derivative is nonzero, its level set has measure zero.
Indeed the zeros with that property on each coordinate line are isolated, and integration over the other variables gives the assertion.
This covers \(u=0\).

For \(u\ne0\), fix any free index \(i\).
The joint law of \((Y_1,t_i)\) on the retained event is absolutely continuous, by using the spare block disjoint from \(i\) and then integrating the original density of \(t_i\).
For fixed \(Y_1\), vanishing of the derivative in that coordinate requires
\[
                v_i=u^t D\Psi(Y_1)^{-1}f'(t_i).
\]
The row on the right multiplying \(f'\) is nonzero.
Any nonzero combination of the logarithmic derivatives has an uncancelled pole at its own node, including at the endpoints by the expansion above.
With no logarithmic terms a nonzero linear combination of the sine terms is nonconstant by orthogonality.
Thus the right side is a nonconstant rational function of \(e(t_i)\), and the equation has only finitely many solutions off the poles.
Absolute continuity excludes this event.
Taking a countable union excludes all rational relations of the indicated form.
A torsion monomial in representatives would first have exponent zero on the exterior pair by absolute values, then give such a relation on the circle.
This proves joint independence for the adjusted list.

<a id="transfer"></a>
## The change at all powers

Write \(\Delta\) for the value on the adjusted sample minus its value on the original sample.
Define
\[
             \gamma_\theta=2\log\left|
                 \frac{t'_\theta-\theta}{t_\theta-\theta}\right|.
\]
The \(\gamma_\theta\) are uniformly bounded in \(n\) by (18), with constants allowed to depend on the fixed data.
We claim
\[
 \Delta W(k)=\sum_{\theta\in\Theta}\gamma_\theta\mathbf1_{h_\theta\mid k}
                   +o(k^{17/20}),\qquad
 \Delta Z_{rs}=o(M^{3/4})                                                       \tag{20}
\]
uniformly as \(n\to\infty\).

For \(k\le n^{1/12}\), if \(h_\theta\mid k\), both angular terms at this node use
\[
 U(kt)=\log(2\pi k|t-\theta|)+O(k^2/n^2).
\]
Each pair contributes twice this logarithm.
This applies at zero for every \(k\) and at \(1/2\) for even \(k\).
For \(h_\theta\nmid k\) the distance of \(k\theta\) from the integers is at least \(1/h_\theta\), including odd \(k\) at \(1/2\), so the change is \(O(k/n)\).
For a fixed interior point \(\beta\) the entire segment between its old and new angle has distance after multiplication by \(k\) at least \(c_\beta/(2k)\) from the integers.
This follows from \(k^2 n^{-1/3}=o(1)\) in this range.
Differentiating \(U\) bounds the change by \(O(k^2n^{-1/3})\).
For \(k>n^{1/12}\) the bound (19) and \(|1-e(t)|\ge4\|t\|\) bound all changed logarithms in absolute value by \(O(\log(2k))\).
Only a fixed number change.
This proves the first assertion.

In \(Z_{rs}\) the same-index terms for moved pairs have nonzero multipliers \(r+s\) and, when unequal, \(r-s\).
They and the interactions of two moved pairs cost \(O((\log n+\log(2M))/d)\) by (19).
Terms comparing a moved and a real root cost \(O_\mu(1/d)\) in total change, since the extracted log radius stays fixed and the residual radius ratio is at most \(e^{-\mu}\).
For \(M>n^{1/12}\) all other changed terms cost \(O(\log n+\log(2M))=o(M^{3/4})\) after division by \(d\).
There are \(O(n)\) of them.

For \(M\le n^{1/12}\), fix the moved index, its multiplier and the two signs.
The phase changes by \(O(M n^{-1/3})=O(n^{-1/4})\).
The number of unchanged partners giving an original phase within \(n^{-1/8}\) of an integer is \(O(n^{7/8}+M)\).
Indeed the preimage in the half-circle is a union of \(O(M)\) intervals of total length \(O(n^{-1/8})\), with at most \(3n\) times the length plus two samples per interval by the old strata.
These partners contribute \(o(1)\) after division by \(d\) using (19).
For the rest the derivative bound on \(U\) gives change \(O(n^{-1/8})\) per term.
This proves (20) for both orders of the multipliers.

We now fix the constants in order.
Take \(C_{\rm err}=C_{\rm lin}+2\) in terms of (15), and choose \(J_0\) large enough that
\[
              (\mu/2)\varphi(j)>2 C_{\rm err}\tau(j)j^{17/20}
                                       \qquad(j>J_0),
\]
using \(\tau(j)\ll j^{1/100}\) and \(\varphi(j)\ge j/\tau(j)\) from [v1, (4)](Yin_C_G1038_v1.md#plan).
Choose \(q\) as above, then \(\Lambda\) large enough that
\(\Lambda\varphi(j)>2 C_{\rm err}\tau(j)j^{17/20}\) for \(j\le J_0\), then \(N\) as in (9).
All estimates with these data hold for sufficiently large \(d\).
In particular, for the adjusted real list we have (6) with \(3\delta/4\) and
\[
 \left| W(k)-k\nu-\Lambda\gcd(k,q)
          -\sum_{\theta\in\Theta}\gamma_\theta\mathbf1_{h_\theta\mid k}\right|
                         \le C_{\rm err} k^{17/20}.                                      \tag{21}
\]
Here (20) uses at most one of the two extra units in \(C_{\rm err}\).
We will retain (21) with the same \(\gamma_\theta\) after rational approximation.

<a id="circle"></a>
## Precision needed on the circle

For every fixed \(E\ge2\) the adjusted real polynomial, now denoted by \(P_*\) with trace polynomial \(F_*\), satisfies
\[
 \sup_{|z|=1}|P_*(z)|\le d^{C_E},\qquad
 |P_*(z)|\ge d^{-C_E}\quad
       (|z|=1,\ |z-x|\ge d^{-E}\text{ for all neutral roots }x).                 \tag{22}
\]
We use the [truncated logarithm argument of C910 v14](Yin_C_G0910_v14.md#potential).
In detail \(U_E=\max(U,-E\log d)\) has variation \(O_E(\log d)\) per turn by monotonicity on each half, and \(\int_0^1(U_E-U)=O(d^{-E})\) by the chord bound.
On each original stratum the difference between a value of a shifted \(U_E\) and its conditional mean is bounded by the variation there.
Summing on both reflected halves and allowing for the \(m\) adjusted pairs gives total error \(O_E(\log d)\).
Thus the sum of clipped logarithms against the neutral roots at any point \(e(t)\) equals
\[
                  (d-2)\int_0^1 U(t-u)w(u)\,du+O_E(\log d+d^{1-E})
                                 =O_E(\log d)
\]
by (8) and (12).
The two real roots give bounded contributions.
The clipping majorizes the true logarithm everywhere and agrees at the indicated separated points, proving (22).

<a id="mesh"></a>
## Rounding with a prescribed residue and a prescribed prefix

Assume the arithmetic hypotheses of (4).
We adapt the [rational approximation of C910 v15](Yin_C_G0910_v15.md#mesh).
Write \(F_*=R+VS_*\).
For \(D>h+K\) the monic quotient \(S_*\) has its top \(K\) coefficients after the leading one in \(\mathbb Z[1/\ell]\).
Indeed the substitution \(X^D(X+X^{-1})^i\) has top term \(X^{D+i}\) and integral lower coefficients.
This gives a triangular integral transformation in both directions for the leading coefficients.
Monic division by \(V\) and expression in the basis \(1,C_1,C_2,\ldots\) also have this property.
All these leading coefficients have a common denominator bounded independently of \(d\), by the common denominator of the \(b_i\).

Choose a fixed prime \(p\ne\ell\) for which \(\bar R\) is a unit modulo \(\bar V\) over \(\mathbb F_p\).
Such choices exist since \(R,V\) have no common root and an integral polynomial combination equals a nonzero integer by clearing denominators in the Euclidean algorithm.
Use [GS20, arXiv v2, §2.1, pp. 7–9, (2.4), (2.6), (2.9), with the counting deduction](../audits/literature/GS20/Yin_U001.md#prescribed-irreducibles).
For large \(D\) there is a monic irreducible \(\bar F\) of degree \(D\) with the reductions of the first \(K\) coefficients of \(F_*\) after the leading one and residue \(\bar R\) modulo \(\bar V\).
The field, modulus and number of coefficients are fixed and the threshold is uniform over the leading coefficients.
This uses the [recorded imprimitive character qualification](../audits/literature/GS20/Yin_U001.md#hayes-characters) and the primitive estimate at statement scope without a new proof inspection.
The corresponding quotient \(\bar S=(\bar F-\bar R)/\bar V\) agrees with the prescribed reduction of the leading part of \(S_*\) in the same basis.

Choose a fixed accuracy exponent \(a>0\) below and put
\[
 b=\left\lceil(a+4)\log d/\log\ell\right\rceil,\qquad J=2b+1.
\]
Keep the leading term and next \(K\) coefficients of \(S_*\) in that basis.
Round each other coefficient to the nearest member of \(\ell^{-b}\mathbb Z\) with the specified reduction in \(\bar S\).
The spacing is \(p\ell^{-b}\).
With the resulting \(S_1\) set
\[
                     F=R+V(S_1+p\ell^{-J}),\qquad
                     P(X)=X^DF(X+X^{-1}).                                       \tag{23}
\]
The added term leaves the prescribed reduction and prefix intact.
All basis elements have supremum at most two on \([-2,2]\), so
\[
                         \sup_{[-2,2]}|F-F_*|\le d^{-a}                         \tag{24}
\]
for sufficiently large \(d\).
Here \(V\) is fixed and only \(O(d)\) errors are summed.
The coefficient of \(Y^h\) in \(p\ell^{-J} V\) has valuation \(-J\), whereas all coefficients of \(R+VS_1\) have valuations at least \(-b\).
This gives the exact denominator \(\ell^J\) of \(F\).
The triangular transformation gives the same denominator for \(P\).
The leading coefficient of \(\ell^JP\) and exactness of the denominator prove primitivity.
By (22) and (24) the supremum of \(P\) on the circle is bounded by a fixed power of \(d\).
Integrating against each circle character gives the same bound on its coefficients, and \(J=O(\log d)\).

The [valuation proof of C910 v15](Yin_C_G0910_v15.md#valuation) works for the present finite set of orders.
For \(\operatorname{ord}\zeta\notin\mathcal E\) and \(\eta_0=e(\theta)\) the two factors in
\[
             \zeta+\zeta^{-1}-a_\theta
                =(\zeta-\eta_0)(\zeta-\eta_0^{-1})/\zeta
\]
are nonzero.
Each difference has valuation at most \(1/(\ell-1)\) with \(v_\ell(\ell)=1\), by the root of unity calculation there using [Bel17, Theorem 9, p. 8](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
This includes a repeated factor at either endpoint.
At every such place the last term of (23) therefore dominates once \(J-b>2h/(\ell-1)\), giving
\[
                       v_\ell(P(\zeta))\le -J+2h/(\ell-1)<0.                    \tag{25}
\]

<a id="roots"></a>
## The rational orbit and finite powers

By (19) the adjusted angles are separated from one another and the endpoints by \(\gg n^{-5}\), using also the multiplier two.
At distances \(d^{-2000}\) on either side of each of these angles the circle point has chord distance at least \(d^{-2001}\) from every neutral root.
The corresponding values of \(F_*(y(t))\) have opposite signs by simplicity, with absolute value at least \(d^{-C_{2001}}\) by (22).
Fix \(a>C_{2001}+2\) in (24).
The same signs give a root of \(F(y(t))\) in each of the \(n\) disjoint intervals.
Counting one per interval, the remaining trace root is real since the coefficients are real.
The sum of trace roots is unchanged by the first coefficient condition.
Consequently the remaining root is \(2\cosh\mu+O(d^{-1999})>2\).
This also proves simplicity throughout.
The exterior root has logarithm \(\nu=\mu+O_\mu(d^{-1999})\) by the derivative of \(2\cosh\mu\).

The reduction \(\bar F\) proves irreducibility over \(\mathbb Q\).
Indeed the minimum coefficient valuations at \(p\) add under multiplication.
After scaling each factor to minimum valuation zero its reduction is nonzero, and their product still has nonzero reduction.
In a monic factorization both minima are nonpositive and their sum is zero, so both factors would reduce with their degrees preserved.
For any root \(y\) of \(F\), the element \(y^2-4\) is negative at a real embedding with \(-2<y<2\).
It cannot be a square, so the quadratic lift gives degree \(2D\) and \(P\) is irreducible as in [C910 v15](Yin_C_G0910_v15.md#roots).
For any representative of any inverse pair, an automorphism of the splitting field sends it to the exterior root, by the [orbit statement of Mil22, Remark 3.14, p. 46](../audits/literature/Mil22/readme.md#finite-splitting-field) for a characteristic zero splitting field.
We use this at its recorded statement scope.
Every other representative is then sent to the circle, since the inverse of the selected root accounts for the interior root.
Taking absolute values in any torsion relation kills the exponent of the selected representative.
This works for every representative and proves joint independence.
The one-variable root formula now gives both measures in (4).

For \(k,M\le d^{100}\) the transfer from \(P_*\) to \(P\) changes \(W(k)\) and \(Z_{rs}\) by \(o(1)\) uniformly.
Indeed all neutral chords in these products are at least \(d^{-410}\) before the perturbation by (19), since the combined nonzero multipliers are at most \(2d^{100}\).
Their changes are \(O(d^{100-2000})\), hence the logarithm errors remain \(o(1)\) even after summing \(O(d^2)\) terms.
In a comparison of unequal radii, factor out the larger one.
The ratio of the smaller to the larger is bounded by \(e^{-\mu/2}\), since distinct radial exponents differ by a nonzero integer.
Both the extracted logarithm and the residual logarithm change by \(O_\mu(d^{100-1999})\), by bounded derivatives in the angle and log ratio for the residual.
Identical real roots at equal powers are omitted.
This proves the assertion and changes the main terms involving \(\mu\) by \(o(1)\) upon replacing it by \(\nu\).
Thus the remaining room in (6) and (21) suffices in these ranges.

<a id="large"></a>
## The unbounded powers on the rational orbit

Use the [logarithmic form calculation of C910 v15](Yin_C_G0910_v15.md#large).
By the [absolute height convention of Smy08, arXiv v2, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), the roots have absolute logarithmic height \((J\log\ell+\nu)/d=O(\log d/d)\), including the exact denominator.
For neutral roots \(x,y\) compare \(x^r/y^s\) with one, omitting \(x=y,\ r=s\).
The principal logarithms give the form
\[
                   r\log x-s\log y-2u\log(-1)
\]
with \(\log(-1)=\mathrm i\pi\) and an integer \(u\) chosen to put the imaginary part in \([-\pi,\pi]\).
The principal arguments have absolute value at most \(\pi\), so \(|u|\le (r+s+1)/2\).
It is nonzero by independence, also for inverse roots by the exponent \(r+s\).
For \(x=y\) combine the coefficients.
The single power uses the same calculation with the \(y\) term removed.

The [Baker–Wüstholz bound in Wus02, §5, pp. 5–6](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) applies at the inspected statement scope, without a review of the original 1993 proof.
There are at most three algebraic arguments different from zero and one, of joint field degree \(D'\le d^2\).
Their modified heights \(\max(h_{\rm abs},|\log x|/D',1/D')\) are bounded, the modified linear form height is \(O(\log(2M))\), and the factor for \(j'\le3\) arguments is \(O((D')^{j'+2}\log(2D'))\).
Converting the principal angle to its chord by the factor \(2/\pi\) gives the loose bound
\[
            \big|\log|1-x^r/y^s|\big|\ll d^{18}\log(2M)
\]
and the same bound for the single power with \(M=k\).
The upper bound on the log chord uses chord length at most two.

The two real roots contribute \(k\nu+O_\mu(1)\) to \(W(k)\).
In \(dZ_{rs}\), extracting the larger radius from each distance gives \(2n(r+s)\nu\) from real against neutral in the two orders and \(2M\nu\) from the real pairs, including the equal-power omission.
For example at \(r>s\) the four real log radii are \(r\nu,r\nu,s\nu,-s\nu\).
The normalized leading term is therefore \(g_d(r,s)\nu\).
Each remaining real comparison costs \(O_\mu(1)\).
Summing the neutral bounds yields
\[
 |W(k)-k\nu|\ll d^{19}\log(2k),\qquad
 |Z_{rs}-g_d(r,s)\nu|\ll d^{19}\log(2M).
\]
Above \(d^{100}\) in the respective index these errors are uniformly \(o(k^{17/20})\) and \(o(M^{3/4})\).
The additional terms in (21) are bounded independently of the degree, and those in (6) cost \(O(1+\log M)\) in this range.
This proves (6) and (21) everywhere for (23).

<a id="inversion"></a>
## Recovering the primitive products

For both lists, (21) implies the error bound in (5) since \(q,\Lambda\) are fixed and (18) holds.
The indicator \(\mathbf1_{h_\theta\mid k}\) has Möbius transform \(\mathbf1_{j=h_\theta}\) at \(j\), by summing over divisors.
By factoring \(X^k-1\), inverting (21) and using (10), for \(j\notin\mathcal E\) we get
\[
 W_j(1)\ge \nu\varphi(j)+\Lambda\varphi(j)\mathbf1_{j\mid q}
                             -C_{\rm err}\tau(j)j^{17/20}>0.
\]
Use \(\nu\ge\mu/2\) above \(J_0\) and \(j\mid q\) through \(J_0\).
For \(j\in\mathcal E\) we have exactly the sum (1) by (3), since multiplication over all roots of the monic \(P\) gives \(\prod_{\operatorname{ord}\zeta=j}|P(\zeta)|\) in absolute value.
The factorization of \(\Phi_j(X^r)\) over the orders \(b\) with \(b/\gcd(b,r)=j\) now gives \(W_j(r)>0\).
The factors are simple by the power map away from zero and this set includes \(rj\).

For clarity apply [v1, (7)–(9) and the equal-power estimates](Yin_C_G1038_v1.md#inversion) first to the array
\[
               Z_{rs}-(\nu-\mu/2)g_d(r,s).
\]
It has the form required in v1, (6) at \(\mu/2\).
The transform \(\mathcal D_j Z(r,s)=\sum_{a\mid j}\mu_{\rm M}(j/a)Z_{ar,as}\) increases by \((\nu-\mu/2)g_d(r,s)\varphi(j)\ge0\) on restoring the removed term.
Thus the transform is at least \(k(\mu/2)\varphi(j)\) at \(r=s=k\) and at least \(3(r+s)\mu\varphi(j)/8\) otherwise.
For unequal powers at \(j=1\) it is at least \(\log M+\mu M/8\).
These estimates give the complete discriminant and resultant comparisons and their positive primitive increments.
Summing the increments over the divisors greater than one of a further common power gives strict increase.

The exact term removed from \(\mathcal D_j Z(r,s)\) to give \(B_j(r,s)\) in v1, (9) is
\[
 \frac1d\sum_{a\mid j}\mu_{\rm M}(j/a)
                 \big(W(a(r+s))+W(a|r-s|)\big),
\]
with \(W(0)=0\) for the omitted diagonal.
The hypotheses for this identity hold by inversion symmetry and simplicity at every power.
Its absolute value is at most
\[
         \frac{2M\nu\varphi(j)+O(\tau(j)(2Mj)^{17/20})}{d}
                                   \ll M\varphi(j)/d
\]
by (5) and the same divisor estimates.
This fits inside all three margins for sufficiently large \(d\), uniformly in \(j,r,s\), and completes (5).

<a id="threshold"></a>
## When the two ends and a single remainder force integral coefficients

We give the precise linear algebra thresholds independently of the size and root conditions.
Let \(P=X^D F(X+X^{-1})\) be any real monic reciprocal polynomial of degree \(2D\), with \(0\le K<D\) and the first \(K\) coefficients after the leading one integral.
The corresponding \(K\) coefficients of \(F\) are integral by the triangular substitution above.

If the remainder of \(F\) modulo \(V\) is integral, integrality of \(P\) follows whenever
\[
                                 h\ge D-K.                                      \tag{26}
\]
For \(h>D\) the remainder is \(F\).
Otherwise monic division determines the quotient, of degree \(D-h\le K\), by these leading coefficients alone and hence over the integers.
Then \(F\), and thus \(P\), is integral.
If \(h<D-K\), any integral prefix and any integral remainder of degree below \(h\) can be realized by an integral \(F\).
Indeed start with the required top coefficients and correct the remainder by a polynomial of degree below \(h\).
Adding a nonintegral real multiple of \(V\) preserves the prefix and remainder and destroys integrality at degree \(h\).
Thus (26) is sharp for this inference.

If only the ordinary remainder of \(P\) modulo \(Q_{\mathcal E}\) is known to be integral, the sharp sufficient threshold over all such remainders is
\[
                             \deg Q_{\mathcal E}>2D-2K-2.                        \tag{27}
\]
Subtract the integral polynomial of the two ends
\[
                 E_0=X^{2D}+1+\sum_{i=1}^K b_i(X^{2D-i}+X^i)
\]
and write \(P-E_0=X^{K+1}B_0\) with \(\deg B_0\le 2D-2K-2\).
The class of \(X\) is invertible over \(\mathbb Z\) modulo \(Q_{\mathcal E}\) since the constant coefficient is a unit.
Thus \(B_0\) has integral remainder, which under (27) equals \(B_0\).
When (27) fails with \(h<D-K\), the preceding examples already give integral ordinary remainders by (3).

In the remaining case where (27) fails and (26) holds, the identity
\(\deg Q_{\mathcal E}=2h-|\mathcal E\cap\{1,2\}|\) forces both endpoints to occur, \(h=D-K\) and \(\deg Q_{\mathcal E}=2D-2K-2=m_0\).
Now \(Q_{\mathcal E}\) is anti-reciprocal of even degree \(m_0\) with constant term \(-1\), by pairing the roots off the endpoints.
Write \(B_0=U_0+c Q_{\mathcal E}\) with integral remainder \(U_0\).
Symmetry of \(B_0\) about \(m_0/2\) gives \(c=U_0(0)-c\) by comparing the leading position with the constant term.
Hence integrality in this case is equivalent to even \(U_0(0)\).
The odd case occurs by taking the coefficients of \(B_0\) above the middle from \(Q_{\mathcal E}/2\), reflecting them below the middle and taking middle coefficient zero.
Then \(B_0-Q_{\mathcal E}/2\) is integral of degree below \(m_0\) and \(B_0\) has leading coefficient \(1/2\).
This gives a reciprocal example with the required ends.
These sharpness examples concern coefficient constraints alone.

<a id="limits"></a>
## Scope of the test

The construction fixes all orders, values and initial coefficients before increasing the degree, subject to the stated signs, products and coefficient fields.
It permits a diagonal sequence with \(\mu\downarrow0\) and the same finite prescriptions.
An integral prescribed trace remainder gives one simultaneous integral representative for the cyclotomic specializations.
Tests of individual algebraic integers without such a representative have a separate [degree-dependent criterion on rational inputs in C910 v15](Yin_C_G0910_v15.md#detection).
The real examples can be made nonintegral by prescribing an additional nonintegral coefficient.
For the rational examples, (25) detects the denominator outside the specified orders and (4) accounts for it in the primitive measure.
Neither construction supplies arbitrarily small positive total logarithmic measures on integer polynomials.

## Assessment history

### Decision prescribed-cyclotomic-remainders

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:40 |
| status | proved |
| reason | I accept (1) through (7), the simultaneous estimates and the stated coefficient thresholds after R3425 and R3431. Each protected node has an independent logarithmic coordinate. The extra blocks leave densities sufficient for the required small distance estimates after the prescribed adjustment. At small powers the change at a protected node contributes a divisor indicator, so inversion confines that contribution to the prescribed order. The rational approximation keeps the exact remainder and has strictly negative valuation at the other orders. The prescribed orders and prefix lengths are fixed before increasing the degree. The signed products give exact integer readings on a prescribed initial interval while the primitive normalization retains the denominator. The two reviews cover the body of SHA-256 `FC68E2D889F1203F60562881D505E48A4596C1A06BD39C2F7B847C415BBF6578`. I made explicit that the even modulus and divisors are positive in the binomial example, and that the series in (8) is the elementary logarithm series with only its integrable bound cited to C1036 v9. These are the readings checked by both reviews. The clarified body has SHA-256 `89FA710AE4C09BEF53F027F69B8B5BC14B5F04590A1F9973501EC0617DA151B0`. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1038 v2](#statement) | Exact finite coefficient and cyclotomic prescriptions with all-order estimates, a rational lift with one denominator prime and sharp algebraic thresholds. |
| argument | [Binomial products](#signs) | One integral remainder for both signs. |
| argument | [Primitive orders](#linear) | Linear conditions and nonnegative contributions. |
| argument | [Prime choices](#primes) | Residue classes and concentration. |
| argument | [Strata](#sample) | Mean corrections for equal powers. |
| argument | [Selection](#events) | Estimates before interpolation. |
| argument | [Interpolation](#solve) | Adjustment of the reserved angles. |
| argument | [Conditioning](#density) | Bounds for one and two coordinates. |
| argument | [Independence](#independence) | Null sets for arbitrary integer relations. |
| argument | [Powers](#transfer) | Control across all orders after interpolation. |
| argument | [Circle bounds](#circle) | Allowed rational mesh. |
| argument | [Rounding](#mesh) | Preservation of both sets of constraints. |
| argument | [Rational roots](#roots) | Signature and finite powers. |
| argument | [Large powers](#large) | Algebraic height bounds. |
| argument | [Products](#inversion) | Primitive inequalities. |
| argument | [Thresholds](#threshold) | Exact coefficient criteria and parity case. |
| argument | [Scope](#limits) | Fixed prescriptions and denominator cost. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#statement) | Discriminant and resultant conventions. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#statement) | Product notation. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#plan) | Target profiles. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#average) | Integrable logarithmic bound for (8). |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#profiles) | Quadratic terms. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#inversion) | Primitive inequalities. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#frequencies) | Prime intervals. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#density) | Paired prime construction. |
| dependency | [Hoe63](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Exponential moment bound. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#sampling) | Stratified laws. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#means) | Mean correction. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#deviations) | Fourth moment bounds. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#simultaneous) | Union over all powers. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#linear) | Errors for one variable. |
| dependency | [C910 v14](Yin_C_G0910_v14.md#coordinates) | Local coordinates near the prescribed points. |
| dependency | [C910 v14](Yin_C_G0910_v14.md#potential) | Estimates on the circle. |
| dependency | [C910 v15](Yin_C_G0910_v15.md#mesh) | Rational mesh. |
| dependency | [GS20](../audits/literature/GS20/Yin_U001.md#prescribed-irreducibles) | Prescribed irreducible reduction. |
| dependency | [GS20](../audits/literature/GS20/Yin_U001.md#hayes-characters) | Character conventions. |
| dependency | [C910 v15](Yin_C_G0910_v15.md#valuation) | Local orders. |
| dependency | [C910 v15](Yin_C_G0910_v15.md#roots) | Perturbed roots. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity. |
| dependency | [C910 v15](Yin_C_G0910_v15.md#large) | Two-coordinate estimates at large powers. |
| dependency | [Wus02](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) | Complex logarithm bound at statement level. |
| dependency | [C910 v15](Yin_C_G0910_v15.md#detection) | Individual evaluations at growing orders. |
| support | [C910 v14](Yin_C_G0910_v14.md#interpolation) | Earlier correction after sampling. |
| support | [R1663](../audits/reviews/Yin_R_G1663_v1.md#source-findings-and-limits) | Source limits on the coordinate argument. |
| support | [C984 v5](Yin_C_G0984_v5.md#statement) | Comparison with simultaneous monomial estimates. |
| review | [R3425](../audits/reviews/Yin_R_G3425_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3431](../audits/reviews/Yin_R_G3431_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-prescribed-cyclotomic-remainders)
