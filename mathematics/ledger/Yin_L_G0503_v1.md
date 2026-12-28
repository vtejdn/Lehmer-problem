---
author: Yin
---

# Why the two ends of a dyadic radical give the same jump

<a id="question"></a>
## Can the two integral expansions determine the intervening constant term?

On 28 December 2026 UTC I tested this question in working draft D77 as a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [the common problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating agent selected the test on one exterior pair first for [S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
I record this as an exploratory calculation about a possible return to [the integral square root strategy](../strategies/Yin_S_G0009.md#route).
The [integral germ](../claims/Yin_C_G0858_v4.md#construction) and the [orientation of a real slit](../claims/Yin_C_G0858_v23.md#jump) are available.
We pass beyond the [fixed depth window](../claims/Yin_C_G0858_v29.md#statement) by taking the exponent arbitrarily large after fixing the input.
This controls the error in the middle annulus even when the degree is unbounded across inputs.
The question is whether integrality at zero and infinity removes the remaining contribution of the cuts.

Let \(P\) be a monic reciprocal integer polynomial of degree \(d\), constant term one and positive total logarithmic Mahler measure \(\mu\).
These hypotheses include the tail of any hypothetical sequence of [shrinking strict records](../claims/Yin_C_G0933_v35.md#records).
Use every root \(\beta\) with multiplicity and put
\[
 P_j(z)=\prod_\beta(1-\beta^jz),\qquad
 a=2^k\ge4,\qquad \eta=2/a,\qquad R=P_{2a}/P_a,\qquad F=R^\eta .
\]
The branch \(F_0\) at zero has constant coefficient one and integral Taylor coefficients.
Indeed the [coefficient congruence](../claims/Yin_C_G0911_v1.md#digits) gives \(R\equiv1\bmod 2a\) as a formal series and the [integral root test](../claims/Yin_C_G0858_v4.md#root-test) applies with order \(a/2\).
Reciprocity gives the branch \(F_\infty(z)=F_0(1/z)\) at infinity.
This argument uses no condition on degrees of powers.

<a id="pair"></a>
## One exterior pair

Suppose the only exterior root, counted with multiplicity, is \(e^\mu\) or \(-e^\mu\) and its inverse is the only interior root.
Write \(u=e^{-a\mu}\), \(T_j(z)=\prod_{|\beta|=1}(1-\beta^jz)\) and
\[
 R_*(z)=u^{-1}\frac{z-u^2}{z-u},\qquad
 B(z)=\frac{1-u^2 z}{1-u z}\frac{T_{2a}(z)}{T_a(z)},\qquad R=R_* B .
\]
The factor \(B\) is holomorphic and zero-free in the disk, with \(B(0)=1\) and \(B(x)>0\) for \(0<x<1\).
Use the logarithm of \(B\) vanishing at zero and the principal power of \(R_*\) on the disk slit along \([u^2,u]\).
This continues \(F_0\) to \(u<|z|<1\), where we write \(c_n\) for its Laurent coefficient of \(z^n\).
The upper and lower bank arguments of \(R_*\) are \(-\pi\) and \(\pi\), since this real fractional linear map takes the upper half-plane into the lower half-plane.
Hence the upper minus lower jump of \(F\) equals
\[
 -2i\sin(\pi\eta)
       \left[\frac{x-u^2}{u(u-x)}B(x)\right]^\eta .
\]
For \(n\ge0\), Cauchy's formula as in [the slit calculation](../claims/Yin_C_G0858_v23.md#jump) gives
\[
 c_n=[z^n]F_0+J_n,\qquad
 J_n=\frac{\sin(\pi\eta)}{\pi}
       \int_{u^2}^{u}
       \left[\frac{x-u^2}{u(u-x)}B(x)\right]^\eta
                         x^{-n}\frac{dx}{x}.                           \tag{1}
\]
Indeed the clockwise contour around the slit traverses the upper bank from \(u^2\) to \(u\), so its contribution to the small circle integral is \(-J_n\).
Arcs about the endpoints contribute zero in the limit since \(\eta<1\).

Write \(J_n^*\) for the integral with \(B=1\).
In this case the branch is regular all the way from \(|z|>u\) to infinity with value \(u^{-\eta}=e^{2\mu}\) there.
At zero its value is one, so
\[
                    J_0^*=e^{2\mu}-1 .                                \tag{2}
\]
For \(u\le1/4\), the logarithm series for each factor of \(B\) gives \(|\log B(x)|\le 4d x\) on the slit.
The weight in (1) is positive, giving
\[
 e^{-4\eta d u}\le J_n/J_n^*\le e^{4\eta d u}\qquad(n\ge0).           \tag{3}
\]
In particular \(c_0=1+J_0\) tends to \(e^{2\mu}\) for every fixed \(P\) of this type.
For varying \(P\) with \(\mu\to0^+\), taking \(u\le1/4\) and \(\eta d u=o(1)\) gives \(J_0=(2+o(1))\mu\).
Thus the jump accounts for the entire linear term in \(e^{2\mu}-1\).

<a id="general"></a>
## Any number of exterior roots

Let \(h=\min_{|\beta|>1}\log|\beta|>0\) and \(\rho=e^{-ah}\).
Take \(a\) sufficiently large that \(\rho\le1/4\), \(\eta d\le1\) and no exterior root has a negative real \(a\)-th or \(2a\)-th power.
The last restriction excludes only finitely many dyadic exponents for each input, since squaring a negative real power gives a positive real power forever afterwards.
On \(\rho<|z|<1\) the continuation from zero along the negative real ray is
\[
 \begin{split}
 F(z)&= e^{2\mu} A(z)D(z),\\
 A(z)&=\exp\left(\eta\sum_{|\beta|>1}
       \big[\log(1-\beta^{-2a}/z)-\log(1-\beta^{-a}/z)\big]\right),\\
 D(z)&=\exp\left(\eta\sum_{|\beta|\le1}
       \big[\log(1-\beta^{2a}z)-\log(1-\beta^a z)\big]\right).
 \end{split}                                                          \tag{4}
\]
Use the logarithm series in each sum.
The exterior leading factors multiply to \(\prod_{|\beta|>1}\beta^a=e^{a\mu}\) by conjugation and evenness of \(a\).
Both constructions give positive real values on the negative ray inside the annulus, identifying the branch.

Write \(c_n\) for the Laurent coefficients here as well.
On \(|z|=1/2\), the logarithm series gives \(|A-1|\ll\eta d\rho\) and \(|D-1|\ll\eta d\).
The constants of \(A,D\) are one, with all other indices respectively negative and positive.
Only the product \((A-1)(D-1)\) can change their constant term, so
\[
                  c_0=e^{2\mu}\big(1+O((\eta d)^2\rho)\big).           \tag{5}
\]
The outer annulus \(1<|z|<1/\rho\) receives the continuation of \(F_\infty\) by inversion, hence has coefficients \(c_{-n}\) and the very same constant term.
No continuation across the unit circle is needed.
Thus the two differences from the endpoint constants coincide exactly.
Subtracting them removes the main term too.

For every fixed \(P\) as above, (5) tends to \(e^{2\mu}\) through all sufficiently large dyadic \(a\).
For a hypothetical sequence with \(\mu\to0^+\), first fix each polynomial, then take any sufficiently large dyadic \(a\) satisfying also \(a\ge 2d/\mu\) and \(ah\ge\log4\).
The estimate is \(c_0-1=2\mu+O(\mu^2)\) with an absolute constant.
These choices can be arbitrarily far beyond \(1/\mu\).
The same first-order term therefore survives for every possible exterior signature.

<a id="moments"></a>
## Where the other integer coefficients enter

In the one-pair case, under the size conditions just imposed, (4) on \(|z|=1/2\) gives \(|c_n|\ll_n e^{2\mu}\eta d\) for each fixed \(n\ge1\).
The integral Taylor coefficient in (1) implies
\[
              \operatorname{dist}(J_n,\mathbb Z)\le |c_n|.
\]
The approximating integer \(-[z^n]F_0\) is already specified by the ordinary power sums \(t_j=\sum_\beta\beta^j\), since
\[
 \log F_0(z)=\eta\sum_{m\ge1}(t_{am}-t_{2am})z^m/m .
\]
For example \(c_1-J_1=\eta(t_a-t_{2a})\).
The model gives \(J_1^*=\eta(u^{-2}-u^{-1})\) by the Taylor coefficient of \(R_*^\eta\) at zero and its zero positive Laurent coefficients at infinity.
In particular the first moment grows without bound for each fixed input as \(a\) increases.
The integrality used for every \(n\) already follows from the power congruence at the start, and the other end repeats the same data in reverse order.
This test supplies no additional arithmetic control on the fractional parts.
It rules out suppressing the constant jump just by comparing the two integral expansions and leaves the unrestricted problem open.
