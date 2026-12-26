---
author: Yin
---

# A quadratic test on the odd part of the dyadic logarithm

<a id="question"></a>
## Can a choice of dyadic power force long contact with a trinomial?

I tested the dyadic norm identity on 2026-12-26 UTC as agent-S for Sheng Yin under the [active individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed using the freedom in the power and the length of Taylor agreement in the [arithmetic comparison of S25](../strategies/Yin_S_G0025.md#choice).
I checked the calculation while preparing this unreviewed exploratory account on 2026-12-26T14:22 UTC.
The quadratic forces a cubic identity between two power sums, and a single cyclotomic product can defeat this identity simultaneously at all the indicated scales.
Whether the identity can be forced on the original records remains open.

Suppose the unrestricted gap fails and take [strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of degree \(d\) with \(\mu=m(P)\to0^+\).
Eventually \(P\) is monic, irreducible and reciprocal with constant term one, and every positive power of a root has degree \(d\).
Use natural logarithms, probability arclength \(\nu\) on the unit circle and total logarithmic Mahler measure \(m\).
For \(j\ge1\) set
\[
 F_j(z)=\prod_{P(\beta)=0}(1-\beta^jz),\qquad s_j=\sum_{P(\beta)=0}\beta^j .
\]
Keep all multiplicities, so \(F_j\) is integral of degree \(d\) and \(m(F_j)=j\mu\).

<a id="odd"></a>
## The odd coefficients at one scale

For each dyadic \(b=2^h\), \(h\ge0\), define the following germs, choosing each fractional power to have value one at zero.
\[
 G_b=(F_{2b}/F_b)^{1/b},\qquad D_b(z)=G_b(z)/G_{2b}(z^2).
\]
The [full power congruence and extraction in C917 v25, (16)](../claims/Yin_C_G0917_v25.md#mixed) give integral germs, with \(b=1\) immediate.
The factorization \(F_j(z)F_j(-z)=F_{2j}(z^2)\) gives
\[
 G_b(z)G_b(-z)=G_{2b}(z^2)^2,\qquad
 D_b(-z)=D_b(z)^{-1},\qquad
 D_b^{2b}=\frac{X_b}{Y_b}
 =\frac{F_{2b}(z)F_b(-z)}{F_b(z)F_{2b}(-z)}.                 \tag{1}
\]
Here \(X_b,Y_b\) are the displayed numerator and denominator before cancellation.
In particular the exponent cleared in (1) is \(2b\).

Write \(F_1=\prod_{\ell\ge1}(1-z^\ell)^{e_\ell}\) with integral exponents by [C917 v22, Euler recursion](../claims/Yin_C_G0917_v22.md#euler).
Logarithmic differentiation gives \(s_n=\sum_{\ell\mid n}\ell e_\ell\).
By (1), \(\log D_b\) is the odd part of \(\log G_b\).
For odd \(n\), the divisors of \(2bn\) absent from \(bn\) are precisely \(2bm\) for \(m\mid n\).
Hence
\[
 \Delta_n:=s_{bn}-s_{2bn}=-2b\sum_{m\mid n}m e_{2bm},\qquad
 \log D_b=\sum_{n\ {\rm odd}}\frac{\Delta_n}{bn}z^n .
\]
Since \(\log((1-t)/(1+t))=-2\sum_{j\ {\rm odd}}t^j/j\), comparison at every order yields the formal identity
\[
 \boxed{\displaystyle D_b(z)=
 \prod_{\substack{m\ge1\\m\ {\rm odd}}}
 \left(\frac{1-z^m}{1+z^m}\right)^{e_{2bm}} .}                \tag{2}
\]
Every coefficient uses finitely many factors.
The sets of Euler indices in (2) are disjoint for distinct dyadic \(b\).

Define
\[
 A=m(X_b)+m(Y_b)=6b\mu,\qquad
 V=\frac{\deg X_b+\deg Y_b}{2b}=\frac{2d}{b},\qquad
 T=\frac1{2b}\int\big|\log|X_b/Y_b|\big|\,d\nu .
\]
Take \(b\to\infty\) with \(b\mu\to0\), for example the largest dyadic integer at most \(\mu^{-1/2}\).
Apply [C917 v96, (1)–(3)](../claims/Yin_C_G0917_v96.md#statement) with both main entries one and the four factors of (1) as additional entries of weights \(\pm1/(2b)\).
Their unweighted measures sum to \(A=o(1)\).
Since \(\mu>0\), the largest root modulus \(\rho=\max|\beta|\) is greater than one.
A base \(\beta^{2b}\) of modulus \(\rho^{2b}\) cannot cancel against a base of \(F_b\).
An opposite \(2b\)-th power in the list would give a collision at \(4b\), contrary to degree preservation.
Thus the logarithmic derivative retains a nontorsion pole and \(T\to\infty\).
This use of the signed list requires the vanishing unweighted cost and supplies no such conclusion for \(D_b\) at fixed positive \(b\mu\).

<a id="cubic"></a>
## The first nonlinear condition on the power sums

Let \(k\) be the least odd \(m\) with \(e_{2bm}\ne0\), which exists by the surviving pole.
By (2) the leading term of \(\log D_b\) is \(cz^k\) with \(c=-2e_{2bk}=\Delta_k/(bk)\), so \(|c|\ge2\).
Test the polynomial
\[
 H(z,w)=w^2-2cz^kw-1,\qquad N=\operatorname{ord}_0 H(z,D_b).
\]
The polynomial has three terms, degree two in \(w\) and \(H(0,w)=w^2-1\).
In the case of exact agreement the contact statements below apply at every finite order greater than \(k\).
Dividing by the unit \(2D_b\) gives \(\sinh(\log D_b)-cz^k\).
The inverse series at zero has derivative one, so \(N>k\) and contact to order \(N\) means
\[
 \log D_b=\operatorname{arsinh}(cz^k)+O(z^N).
\]
For \(N>3k\) this requires
\[
 \Delta_n=0\quad(k<n<3k,\ n\ {\rm odd}),\qquad
 \boxed{\Delta_{3k}=-bk c^3/2}.                                 \tag{3}
\]
The cubic equality follows from the term \(-c^3z^{3k}/6\) in the inverse series.

For a contradiction on a subsequence of every hypothetical shrinking record sequence it would suffice to force \(NbT/d\to\infty\).
Indeed [C917 v236, (25)](../claims/Yin_C_G0917_v236.md#powers) gives \(N\ll V/T\) for this equation, since the integral entries have weighted measure and distinct interior depth both at most \(A\).
The same estimate for \(w-1\) gives \(kbT/d=O(1)\).
Consequently a construction reaching the proposed length would have to force \(N/k\to\infty\), in particular (3).
The dyadic norm identity by itself gives only the odd symmetry used above.

<a id="clearing"></a>
## How many odd multiples can the quadratic match?

Write \(\partial=z\,d/dz\) and form \(U\) by multiplying \((1-\gamma z)/(1-z/\bar\gamma)\) over the exterior bases \(|\gamma|>1\) of both \(X_b,Y_b\) before cancellation.
Then \(U(0)=1\) and \(|U|=e^A\) on the circle, so Parseval gives \(\sum_{\ell>0}|[z^\ell]U|^2=e^{2A}-1\).
Apply [C917 v97, (4)](../claims/Yin_C_G0917_v97.md#coefficient) to \(X_b,Y_b\) with root order \(2b\).
For every \(n\ge1\) it gives
\[
 \big|[z^n](U\,\partial\log D_b)\big|
 \le n e^A\big((2b)^{-1}+2T\big).                                \tag{4}
\]

Below \(N\), the Euler derivative of the prescribed inverse series is
\[
 \frac{kc z^k}{\sqrt{1+c^2z^{2k}}}
 =kc\sum_{j\ge0}(-1)^j\binom{2j}{j}(c/2)^{2j} z^{(2j+1)k}.
\]
For \(n_j=(2j+1)k<N\) write \(a_j=k|c|\binom{2j}{j}(|c|/2)^{2j}\) for the corresponding absolute coefficient.
For \(j\ge1\) the ratio \(a_j/a_{j-1}=(4-2/j)|c|^2/4\) is at least two.
Thus \(\sum_{i<j}a_i^2\le a_j^2/3\).
In the product in (4), the earlier terms use distinct positive indices \(n_j-n_i\) of \(U\).
Cauchy–Schwarz bounds their total absolute contribution by \(a_j\sqrt{(e^{2A}-1)/3}\).
The coefficient from \(U(0)\) therefore survives with a factor at least \(1-\sqrt{(e^{2A}-1)/3}=1-o(1)\), uniformly in \(j\).

Using (4) and \(\binom{2j}{j}\ge4^j/(2j+1)\) now gives
\[
 |c|^{2j+1}\ll (2j+1)^2(1+T)\qquad ((2j+1)k<N).
\]
Since \(|c|\ge2\) and \(T\) is finite for each input, this also precludes infinite contact for sufficiently late inputs.
For the last such \(j\), one has \(N/k\le 2j+3\).
Taking logarithms and using \(\log|c|\ge\log2\) to absorb \(2\log(2j+1)\) for large \(j\) gives
\[
 \frac Nk\ll 1+\frac{\log(2+T)}{\log|c|}.                         \tag{5}
\]
In particular a gain \(NbT/d\to\infty\) over the linear test would require both \(\log|c|=o(\log T)\) and \((kbT/d)\log(2+T)/\log|c|\to\infty\).
The calculation supplies no choice of \(b\) meeting the power sum identities to that length.

<a id="padding"></a>
## One cyclotomic product at all the dyadic scales

Fix \(0<u<(\log2)/48\) and let \(B\) be the first dyadic integer with \(B\mu\ge u\).
Then \(u\le B\mu<2u\) eventually and \(B=o(d)\).
Indeed the unrotated application in [C917 v236](../claims/Yin_C_G0917_v236.md#powers) gives divergence for \(G_B\) by [C917 v96, (3)](../claims/Yin_C_G0917_v96.md#statement), which also gives \(2d/B\to\infty\).
This use of \(G_B\) only estimates the degree available for padding.

For a dyadic \(a\), adjoining \(x^{2a}-1\) to \(P(x)\) multiplies \(F_1(z)\) by \(1-z^{2a}\).
Formula (2) shows that it multiplies \(D_a\) by \(R(z)=(1-z)/(1+z)\) and leaves every other dyadic \(D_b\) unchanged.
One can also see exactly where the lower powers cancel.
The extra factor in \(F_j\) is \((1-z^{2a/g})^g\) for \(g=\gcd(2a,j)\), since raising the \(2a\)-th roots of unity to power \(j\) has fibers of size \(g\).
For dyadic \(b\le a\) the extra factor in \(G_b\) is
\[
 \left(\frac{(1-z^{a/b})^{2b}}{(1-z^{2a/b})^b}\right)^{1/b}
 =R(z^{a/b}).
\]
For \(b>a\), both full power lists of the added factor consist entirely of ones, so \(G_b\) is unchanged.
When \(b<a\) the same factor \(R(z^{a/b})\) occurs in \(G_{2b}(z^2)\) and cancels in \(D_b\).
At \(b=a\) the denominator is unchanged, and for \(b>a\) neither germ changes.

For each dyadic \(a\le B\), write \(\log D_a=p_a z+q_a z^3+O(z^5)\) before padding, allowing \(p_a=0\).
Adding \(e\) copies changes the two coefficients to \(p_a-2e\) and \(q_a-2e/3\).
Choose \(r_a\in\{0,2,4\}\) so that
\[
 p_a-2r_a\ne0,\qquad 6q_a-4r_a+(p_a-2r_a)^3\ne0 .
\]
The first exclusion removes at most one choice and the second removes at most one because its derivative in \(e\) is \(-4-6(p_a-2e)^2<0\).
The choices are independent by the preceding calculation.
Use the single monic reciprocal polynomial
\[
 \widetilde P(x)=P(x)(x-1)^2
 \prod_{\substack{a\le B\\a\ {\rm dyadic}}}(x^{2a}-1)^{r_a}.
\]
The factor \((x-1)^2\) ensures nontrivial padding and leaves every \(G_b\) unchanged because its roots stay equal to one.
The total measure is still \(\mu\), and the degree increase is at most \(2+8(2B-1)<16B=o(d)\).
At each dyadic \(b\le B\) we have \(\widetilde D_b=D_b R^{r_b}\), so
\[
 |\widetilde T_b-T_b|\le 4\int|\log|R||\,d\nu=O(1),
 \qquad \widetilde V_b=2\deg(\widetilde P)/b=(1+o(1))\,2d/b ,
\]
where \(T_b\) denotes \(T\) at scale \(b\).
At each such scale the first odd index is now one, with new leading coefficient \(\widetilde c=p_b-2r_b\).
The coefficient of \(z^3\) in \(\sinh(\log\widetilde D_b)-\widetilde c z\) is \((6q_b-4r_b+\widetilde c^3)/6\ne0\), giving exactly \(N=3\).
This gives no gain in length even after accounting for the value of the boundary norm.
Indeed a factor \(1-\gamma z\) has mean log modulus \(\log^+|\gamma|\) and log modulus at most \(\log 2+\log^+|\gamma|\), so the integral of its absolute log modulus is at most \(2\log 2+\log^+|\gamma|\).
Summing over (1) for the padded input gives \(2b\widetilde T_b\le8\deg(\widetilde P)\log 2+6b\mu\), hence \(Nb\widetilde T_b/\deg(\widetilde P)=O(1)\) uniformly for \(b\le B\).
For dyadic \(b>B\) all \(D_b\) remain unchanged.
In particular the simultaneous failure includes every choice with \(b\to\infty\) and \(b\mu\to0\), where the boundary norm still diverges.

The [finite completion of C923 v1](../claims/Yin_C_G0923_v1.md#completion) cancels a prescribed initial interval with a degree cost depending on its Euler coefficients.
Here bounded multiplicities suffice to destroy one cubic identity at every selected power with total degree \(o(d)\).
The padded input is reducible and cannot be a strict record.
This obstruction concerns the displayed trinomial on the padded germ and does not exclude other sparse equations or a compensating multiplier.
To use the test on strict records one still needs arithmetic information on the original conjugates that forces (3) and the subsequent coefficients together.
