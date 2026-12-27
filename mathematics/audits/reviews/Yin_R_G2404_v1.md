---
author: Yin
---

# Independent review of five Taylor coefficients at a trace endpoint

## Finding

I found no mathematical gap in the full argument of [C947 v3](../../claims/Yin_C_G0947_v3.md#statement) for the stated intermediate conclusions.
The five coefficients give a necessary integer condition, and the short arc at a single suitable endpoint excludes real-rooted completions at every sufficiently large index, even with arbitrary real additive constants.
The example attains parameter one at both endpoints with a fixed positive total logarithmic Mahler measure.
This review makes no Task determination and establishes neither sufficiency of the integer condition nor a general Mahler gap.

I performed this review for Sheng Yin at 2026-12-27T22:21 UTC as an isolated agent with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0947_v3.md` at SHA-256 `EE80AD3C16B58A134305B96CD1EC34B5F5769DA6EBA707462788D0EC8608E7CC`.
I first read the mathematical text and the cited mathematical passages with assessment histories withheld and formed my findings independently.
I then checked the relevant fixed input decisions and the source unit's edition and inspection scope.
I used no prior review verdict, development dialogue or author defense as support.

### Reversal and the integer test

Writing \(a_i=[t^i]A\), I get \(a_{K+j}/a_K=f_j/\binom{K+j}{j}\) by dividing the differentiated coefficients.
A zero of multiplicity \(m\) at zero lowers the reversed degree to \(K+d-m\), which is at least \(d\) since \(a_K\ne0\).
The remaining roots reverse to real reciprocals.
Each root of multiplicity \(b\) contributes \(b-1\) copies to the derivative, and Rolle's theorem supplies one root in each interval between consecutive distinct roots, accounting for the full derivative degree.
This includes the case of one distinct root, and \(d=4\) requires no differentiation of the reversal.
The constant after \(d-4\) derivatives is \((d-4)!a_{K+4}\ne0\).
Dividing by it and rescaling gives \(\binom{d-4+j}{j}(4Kd)^{-j}a_{K+4-j}/a_{K+4}\), exactly (1).

In the factorization with factors \(1+u_it\), the formal logarithm through degree four uses only these five coefficients and gives \(p_r=\sum_i u_i^r\) with the stated signs.
Below \(1/2\) the absolute error from the indicator is \(u^2(3-2u)\), and on the upper side it is \((1-u)^2(1+2u)\).
The inequality \(8v^2-2v-1=(2v-1)(4v+1)\ge0\) applies to \(v=1-u\) and \(v=u\) on the respective sides, including equality at the threshold.
Summation bounds the error from the actual nonnegative count by \(8\sum_i u_i^2(1-u_i)^2\), proving (2) also for negative \(u_i\).

For fixed \(j\le4\) the two binomial factors with the scale tend jointly to \((4-j)!/(4^j j!\,4!)\) at any relative growth rates of \(K,d\).
The fourth coefficient of \(B_\alpha\) is positive, so \(f_4\ne0\) eventually and \(f_{4-j}/f_4\to4^j\,4!(\alpha+4-j)_j/(4-j)!\).
Multiplication gives \(w_j\to(\alpha+4-j)_j/j!=\binom{\alpha+3}{j}\).
Continuity of the four formal logarithm coefficients gives \(p_r\to\nu\) for the limiting binomial coefficients of exponent \(\nu\).
Thus the error bound tends to zero while \(3p_2-2p_3\to\nu\).
Closedness of the nonnegative integers forces \(\nu=\alpha+3\) to be integral, giving the asserted restriction for \(\alpha>0\).

### From the arc to Taylor coefficients

For the transfer estimate, uniform convergence and nonvanishing on the central interval give a positive lower bound and finite upper bound for the moduli there.
For roots \(\xi_i\) of \(P\), set \(v_i=(b-\xi_i)^{-1}\) with \(b=1/2\) and \(r=1/4\).
Eventually there are no roots on the closed interval, giving \(|rv_i|<1\), so the two ratios at \(b\pm r\) are positive and bounded below by the same \(\eta>0\).
Bounding them separately and then multiplying them yields \(|\sum v_i|\le-\log(\eta)/r\) and \(\sum v_i^2\le-2\log(\eta)/r^2\).
Consequently the squared modulus of the normalized product is bounded by \(\exp(2\Re(u)\sum v_i+|u|^2\sum v_i^2)\), uniformly bounded for \(|u|\le3/2\).
This covers \(|b+u|\le1\) and Fourier integration bounds all coefficients uniformly.
The geometric tail after degree \(j\) is then \(O(h^{j+1})\) for small positive \(h\), as is the analytic limit's tail.
At fixed \(h\) the values converge and the lower coefficient differences tend to zero by induction, with no lower terms at \(j=0\).
Dividing the difference of the expansions by \(h^j\) therefore gives \(\limsup |[t^j]P-[t^j]F|=O(h)\).
Sending \(h\) to zero proves the transfer without taking any derivative limit there.

The symmetric sum has highest Laurent powers \(z^{\pm M}\) with coefficient \(D(0)\).
The Laurent recurrence gives leading coefficient \(D(0)\) for \(q\) in \(X\) after cancellation of the powers of \(\rho\).
The parametrization gives \(2\cos\theta=2-t/M^2\), hence \(X=x-\sigma st\) for either sign even if the sign varies.
Conjugacy of the Laurent terms and \(\sigma^{-M}=\sigma^M\) give (5) with the stated nonzero \(N\).
The logarithmic derivative integrated along the arc has modulus at most \((2/M)\max_\Gamma |D'/D|=o(1)\).
Exponentiating recovers the ratio by the initial value at \(\sigma\), requiring no zero-free neighborhood of prescribed size.
On \([a,1]\) the exponent's derivative is \(O_a(1/M)o(M)=o(1)\), while \(M\theta\to\sqrt t\) and \(M\theta'\to1/(2\sqrt t)\) uniformly there.
The prefactor in (5) tends uniformly to one with derivative tending to zero by \(s/|x-T|\to0\).
Thus \(-2H'=2\sigma s q'(x-\sigma st)/N\) tends to \(\sin\sqrt t/\sqrt t\) on these intervals for every choice of \(\epsilon\).

Along any infinite subsequence of completions this polynomial is real-rooted by differentiation of \(S\) through order \(k+1\) and a real affine change.
The limit has an analytic extension at zero and is positive on the required central interval, so the transfer gives \(P(0)\to1\).
For \(A(t)=S(x+\sigma st)\), the factors \((\sigma s)^{k+1}\lambda\) cancel in the normalized derivative.
Reflection gives \(P(-t)/P(0)\) with coefficients tending to \(1/(2j+1)!=1/(4^j j!(3/2)_j)\).
Here \(K=k+1\) and \(d=M\) both diverge, so the impossible count \(9/2\) excludes that subsequence.
The endpoint separation \(4\rho\) ensures that one endpoint is at least \(2\rho\) from \(T\), with the arc hypotheses still required at the chosen endpoint.

### Zero displacement

I matched (1) and (3) of C947 v1 with \(c=0\), \(M=n-k-1\sim n\) and \(\lambda=k!\binom nk\).
At \(\sigma=-1\) the distance \(2\rho+T\) gives \(s/|x-T|\le1/(2M^2)\), and the global \(o(n)\) bound implies the required local \(o(M)\).
This uses the prescription with the new displacement assumption and is independent of the earlier corollary for fixed \(C>1/2\).

For the second argument, \(1-\rho=o((k/n)^2)\) gives \(M|\log\rho|=o(k^2/n)=o(k)\), including \(\rho=1\).
Multiplying \((n-i)/(k-i)\ge n/k\) for \(0\le i<k\) gives \(L\ge(n/k)^k\).
Together with \(\big|\log |D(-1)|\big|=o(k\log(n/k))\) and \(|x-T|\ge2\rho\), this gives \(|\epsilon/N|\le1/(2L|N|)\to0\).
Under a putative completion, \(q(x-\sigma st)/N\) is real-rooted by differentiation of \(S\) through order \(k\) and tends uniformly on \([0,1]\) to \(\cos\sqrt t\).
This limit equals one at zero and is positive on the central interval.
The transfer justifies division by its eventual nonzero constant coefficient and reflection gives \(1/(2j)!=1/(4^j j!(1/2)_j)\).
The resulting count \(7/2\) contradicts (2) with \(K=k\) and \(d=M+1\).
The specified ceiling choice satisfies \(k\to\infty\) and \(k=o(n)\).

### The integral example and source checks

For that choice of \(k\), \(H_0=n/k\to\infty\) and \(H_0=o(k)\).
The two groups differ in size by at most one, so their unrounded targets sum to \(n+O(H_0)\) and flooring costs \(O(k)\).
Distributing the discrepancy to \(n-k-1\) therefore costs \(O(1)\) per entry and preserves positivity.
The mean square of \(d_i/H_0\) tends to \(((1-1/\sqrt2)^2+(1+1/\sqrt2)^2)/2=3/2\).
The recurrence in C345 v117 agrees with \(V_j(X)=U_j(X/2)\), gives monic integer factors and yields the sine quotient by addition of angles.
There are exactly \(d-1\) interior roots per factor \(V_{d-1}\), with symmetry giving the same sum for either sign.
The expansion at fixed \(d\) gives the exact ratio \(V_{d-1}'(2)/V_{d-1}(2)=(d^2-1)/6\), so no uniform Taylor remainder in \(d\) is needed.

The total degree is \(1+2k+\sum(d_i-1)=n\) and each endpoint has multiplicity exactly \(k\).
After omission of that endpoint, \(U=(\sum d_i^2-k)/6+k/4+1/(2-3\sigma)\sim n^2/(4k)\).
Only the root three can give a negative summand, and positivity within each Chebyshev factor bounds the largest absolute summand by \(O(H_0^2)=o(U)\).
For fixed \(j\ge2\) the repeated-index terms are bounded in absolute sum by \(\binom j2\max|u_y|(\sum |u_y|)^{j-1}=o(U^j)\).
Together with \(e_0=1\) and \(e_1=U\) this gives \(e_j\sim U^j/j!\).
In \(S(2\sigma+\sigma v)\) each remaining factor has normalized slope \(\sigma/(2\sigma-y)=u_y\).
The endpoint factor \(v^k\) gives the multiplier \(\binom{k+j}j n^{-2j}\) after normalized differentiation and scaling.
Thus the same \(S\) gives \(1/(4^j(j!)^2)\) for both signs in the limit, consistent with count four.

I accepted the one-variable Jensen formula at the scope recorded in Den09, arXiv:0905.0604v1, Section 1, pp. 1–2, through the cited source unit.
I checked its statement and applicability through that unit without rereading the original PDF or auditing the foundational proof.
The monic lift has a quadratic \(z^2-yz+1\) for every trace, including repeated unit-circle roots at the endpoints.
Only \((3+\sqrt5)/2\) contributes a positive logarithm, so the total is \(\log((3+\sqrt5)/2)\) without a degree divisor.
The source unit's reservation about normalized height has no bearing on this computation.

I found one minor locator issue in the introductory comparison.
The one-outlier aim appears in [C947 v1's introduction](../../claims/Yin_C_G0947_v1.md#origin), while the linked statement defines the broader completion with all roots at least \(-2\).
The exclusion covers that broader root condition under the specified data.
The earlier multiplicity and reversal arguments supply motivation only.
I found no missing substantive theorem attribution in the argument at the inspected scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0947_v3.md#statement) | I checked the finite inequality, limiting quantifiers, two endpoints of the example and eventual exclusion for arbitrary real additive constants and nonzero real multipliers. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0947_v3.md#origin) | I checked the mathematical comparisons and distinguished the original aim from the completion condition. |
| [Finding](#finding) | [Integer count](../../claims/Yin_C_G0947_v3.md#count) | I checked degree loss, root multiplicities under differentiation, the reversed coefficients, logarithmic signs and the threshold estimate. |
| [Finding](#finding) | [Limiting parameters](../../claims/Yin_C_G0947_v3.md#profile) | I checked the binomial limits and the closed integer constraint with no relative growth requirement. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0947_v3.md#transfer) | I checked both product bounds, the disk estimate, the uniform tails and the order of limits. |
| [Finding](#finding) | [Short arc](../../claims/Yin_C_G0947_v3.md#arc) | I checked the polynomial degree, normalization, first derivative bounds, elimination of the additive constant and reflection at order \(k+1\). |
| [Finding](#finding) | [Zero displacement](../../claims/Yin_C_G0947_v3.md#zero) | I checked the left endpoint hypotheses and the separate argument at order \(k\) using the size of the perturbation. |
| [Finding](#finding) | [Integral example](../../claims/Yin_C_G0947_v3.md#example) | I checked the integer choices, degree, endpoint sums, coefficient limits and lifted measure. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0947_v3.md#limits) | I checked the endpoint choice and the restrictions on applications and sufficiency. |
| [Finding](#finding) | [Original aim](../../claims/Yin_C_G0947_v1.md#origin) | I located the desired single exterior trace in the introductory motivation. |
| [Finding](#finding) | [Original prescription](../../claims/Yin_C_G0947_v1.md#statement) | I matched the divided derivative, equations (1) and (3), and the original normalization with the displacement changed in v3. |
| [Finding](#finding) | [Three coefficients](../../claims/Yin_C_G0947_v1.md#upper) | I checked the comparison with the earlier coefficient argument only. |
| [Finding](#finding) | [Zero displacement comparison](../../claims/Yin_C_G0947_v2.md#limits) | I checked the stated limitation of the earlier endpoint mass argument as motivation. |
| [Finding](#finding) | [Earlier reversal](../../claims/Yin_C_G0345_v118.md#ratios) | I identified the differentiation and reversal used for the Newton comparison only. |
| [Finding](#finding) | [Chebyshev convention](../../claims/Yin_C_G0345_v117.md#chebyshev) | I checked the monic scaling, recurrence and interior roots used in the example. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | I checked the recorded edition and depth of source inspection for Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, leading coefficient and treatment of roots on the unit circle. |
