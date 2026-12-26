---
author: Yin
---

# The cost of delaying a Salem trace derivative and the location of a required zero

<a id="question"></a>
## Can an integral trace lift match a fixed fraction of the coefficients at bounded cost?

I recorded these unreviewed calculations as agent-S for Sheng Yin at 2026-12-26T13:09 UTC under the [selected G0001 decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint G0002 contract](../tasks/Yin_T_G0002_v1.md#contract).
The unrestricted question asks whether positive total logarithmic Mahler measures of integer polynomials can tend to zero.
For the [arithmetic choice in S25](../strategies/Yin_S_G0025.md#choice), I tested how much it costs to reproduce the initial coefficients of a Salem minimal polynomial while allowing many exterior roots in the comparison.

Suppose we have a sequence of Salem numbers \(e^\mu\) with \(\mu\to0\), and let \(P\) denote the corresponding minimal polynomial of degree \(d=2n\to\infty\).
Can one find, along a subsequence, integer polynomials \(Q\) and positive integers \(q\) satisfying the following conditions for some fixed \(C\ge1\), \(\delta>0\) and \(B\ge0\)?
\[
 Q(0)=1,\qquad P\nmid Q,\qquad \deg Q\le Cd,\qquad
 z^q\mid P-Q,\qquad q\ge\delta d,\qquad m(Q)\le B.                 \tag{1}
\]
The budget \(B\) for the whole of \(Q\) need not tend to zero.
The [quotient comparison, (1)](../claims/Yin_C_G0345_v961.md#statement) with both approximating polynomials equal to one motivates this test.
The agreement covers a fraction at least \(\delta/C\) of the larger degree.
By the [criterion for irreducible inputs](../claims/Yin_C_G0147_v199.md#criterion), a uniform bound on the joint height of such integral pairs would contradict \(m(P)\to0\).
Neither height result enters the calculations below.

For every polynomial \(H\) with \(H(0)\ne0\) use natural logarithms and the [circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001)
\[
 m(H)=\int_0^{2\pi}\log|H(e^{i\theta})|\,\frac{d\theta}{2\pi}
     =\log|H(0)|+\sum_{H(w)=0,\ |w|<1}\log(1/|w|).
\]
We count multiplicities throughout.
In particular \(P(0)=1\) and \(\alpha=e^{-\mu}\) is the only zero of \(P\) in the open unit disk, so \(m(P)=\mu\).

<a id="derivative"></a>
## Delaying the derivative preserves the initial moments

Write \(x=z+z^{-1}\) and \(P(z)=z^nS(x)\) in the [trace convention](../claims/Yin_C_G0345_v954.md#statement).
The monic integer polynomial \(S\) has simple roots \(-2<t_1<\cdots<t_{n-1}<2\) and \(t_n=2\cosh\mu\).
Let \(C_j(x)=z^j+z^{-j}\), so \(C_0=2\), \(C_1=x\) and \(C_{j+1}=xC_j-C_{j-1}\).
For integers \(L\ge2\) with \(L\asymp n\), form
\[
 \begin{aligned}
 W(z)&=z^{n-1}S'(x),\\
 Q_L(z)&=z^{n+L}\big(C_L(x)S(x)-S'(x)\big)
        =(1+z^{2L})P(z)-z^{L+1}W(z).
 \end{aligned}                                                       \tag{2}
\]
Thus \(Q_L\) is a monic reciprocal integer polynomial of degree \(2(n+L)\) with constant term one.
At each zero \(\gamma\) of \(P\) we have \(Q_L(\gamma)=-\gamma^{n+L}S'(\gamma+\gamma^{-1})\ne0\) by simplicity of the trace roots.
Since \(W(0)=n\) and \(2L>L+1\), the first nonzero coefficient of \(Q_L-P\) is \(-n\) at \(q=L+1\).

For a reciprocal lift \(H(z)=z^r U(z+z^{-1})\) with \(\deg U=r\), logarithmic differentiation gives, for \(j\ge1\),
\[
 [z^j]\left(-\frac{zH'(z)}{H(z)}\right)
  =\sum_{H(w)=0}w^{-j}=\sum_{U(t)=0}C_j(t).
\]
The last equality pairs the two inverse roots over each trace, including a double root over either endpoint.
Since \(Q_L/P=1+O(z^{L+1})\) at zero, these Chebyshev moments coincide for \(P\) and \(Q_L\) at \(1\le j\le L\).
The trace degrees differ, so the zeroth moments differ.

This construction uses the full derivative in place of the normalization \(S'/n\) in [trace differentiation](../claims/Yin_C_G0904_v28.md#statement).
The [Jacobi completion](../claims/Yin_C_G0917_v233.md#statement) varies two endpoint parameters, and the [projected interlacing estimate](../claims/Yin_C_G0934_v15.md#statement) charges the discrepancy of angular counts.
Here the output is integral from the outset and its zeros need not interlace those of \(P\).
The [heat flow test](../claims/Yin_C_G0917_v193.md#condition) and the [polar derivative test](../claims/Yin_C_G0934_v22.md#statement) seek individual integral factors.
In (1) every factor of the chosen \(Q\) enters the cost.

<a id="cost"></a>
## The measure of the whole lift

For the polynomial in (2) the calculation gives
\[
                 m(Q_L)=\log n+o(1).                                 \tag{3}
\]
By Rolle's theorem the \(n-1\) zeros of \(S'\) lie one per gap between successive roots of \(S\).
Only the last can exceed two.
If it does, it equals \(2\cosh v\) for some \(0<v<\mu\) and contributes the two zeros \(e^{\pm v}\) to \(W\).
All zeros lifted from \([-2,2]\) have modulus one.
Since \(W(0)=n\), we have \(\log n\le m(W)\le\log n+\mu\).
It remains to check that adding the oscillatory term in (2) cannot cancel this cost.

On \([-2,2]\) put \(F(x)=S'(x)/S(x)\) off the poles and use arcsine probability \(d\nu=dx/(\pi\sqrt{4-x^2})\).
Taking \(x=2\cos\theta\) in (2) gives
\[
 m(Q_L)-m(W)=\int\big(\log|F-C_L|-\log|F|\big)\,d\nu .               \tag{4}
\]
The two logarithms on the right are integrable since they equal \(\log|Q_L|-\log|P|\) and \(\log|W|-\log|P|\) on the circle almost everywhere.

Take \(a=K\sqrt{\log(2n)/n}\) with \(K\) a sufficiently large absolute constant.
By the [short arc count following (4) in C345 v108](../claims/Yin_C_G0345_v108.md#phases), every arc of half-width \(a\) contains \(\gg na\) phases of roots of \(P\).
That count applies to any monic irreducible integer polynomial with unit constant term, and here \(\mu\le1\) eventually.
Omitting at most two phases from the roots off the circle and grouping inverse pairs leaves \(\gg na\) distinct trace roots.
For an arc centered at \(\theta\in[0,\pi]\) these roots satisfy
\[
 |2\cos\theta-t_i|\le2a\sin\theta+a^2
\]
by Taylor's formula with the angular difference taken modulo \(2\pi\).
Hence for \(x=2\cos\theta\) away from the poles,
\[
 -F'(x)=\sum_{i=1}^n\frac1{(x-t_i)^2}
       \gg \frac{n}{a(\sin\theta+a)^2}.
\]
Differentiating \(C_L(2\cos\theta)=2\cos(L\theta)\) gives \(C_L'(x)=L\sin(L\theta)/\sin\theta\) in the interior.
Thus \(|C_L'|\le\min(L^2,L/\sin\theta)\) by \(|\sin(L\theta)|\le L\sin\theta\), with the first bound valid at the endpoints by continuity.
For \(\sin\theta\ge a\) the ratio \(|C_L'|/(-F')\) is \(O(a)\), and for \(\sin\theta<a\) it is \(O(na^3)\).
Both bounds tend to zero.

Each \(G\in\{F,F-C_L\}\) therefore satisfies \(-G'\gg n/a\) on each of the \(n\) intervals cut out by the poles.
For \(s>0\) the set \(\{|G|\le s\}\) has length \(O(as/n)\) on each interval by monotonicity and the mean value theorem, hence total length \(O(as)\).
A set of length \(b>0\) has arcsine mass \(O(\sqrt b)\).
Indeed the endpoint strips of width \(b\) have that mass bound, and elsewhere the density is \(O(1/\sqrt b)\).
It follows that
\[
 \int\log(1+2/|G|)\,d\nu
 =\int_0^\infty \nu\{|G|<2/(e^y-1)\}\,dy
 \ll\sqrt a\int_0^\infty (e^y-1)^{-1/2}\,dy
 \ll\sqrt a .
\]
Since \(|C_L|\le2\), the triangle inequality in each direction bounds the absolute value of the integrand in (4) by \(\log(1+2/|F|)+\log(1+2/|F-C_L|)\).
Thus \(m(Q_L)=\log n+O(\mu+\sqrt a)\), giving (3) for every fixed range of positive ratios \(L/n\) bounded above and away from zero.

<a id="localization"></a>
## A necessary zero for any comparison of bounded measure

Return to (1) with arbitrary \(Q\).
We impose no separate bound on the number of roots off the circle.
For \(0<|w|<1\) call \(\log(1/|w|)\) the depth of \(w\).
The second test gives the following obstruction for all sufficiently large \(d\).
Exactly one zero \(\beta\) of \(Q\) in the open unit disk has depth greater than
\[
                    \tau_q=16\sqrt{(1+B)/q}.                         \tag{5}
\]
This zero is simple, real and positive and satisfies
\[
 0<|\beta-\alpha|\le
           \exp\big(-q\mu+O_{B,C}(\mu^{-1}+\log d)\big).             \tag{6}
\]
Every other interior zero of \(Q\) has depth strictly less than \(\tau_q\).
For a reciprocal \(Q\) the corresponding exterior zero is \(\beta^{-1}\).
The constant in (5) is chosen for convenience.

The [degree bound used in C345 v138](../claims/Yin_C_G0345_v138.md#cost) gives \(\mu\gg(\log(2d))^{-3}\) for the Salem minimum, using [Dobrowolski's bound as reported in Smy08, Section 4](../audits/literature/Smy08/Yin_U001.md#smy08-u001).
Here we need only \(\mu\sqrt q\to\infty\), which follows since \(q\ge\delta d\).
Since \(P\) is monic and irreducible over \(\mathbb Q\), a shared root would force \(P\mid Q\) over \(\mathbb Q\) and hence over \(\mathbb Z\) by monic division.
In particular \(Q(\alpha)\ne0\), and \(P-Q\ne0\) gives \(q\le Cd\).

<a id="clearing"></a>
### Clearing the poles of the logarithmic derivatives

Use the [finite Blaschke product idea](../claims/Yin_C_G0345_v151.md#filter) for both polynomials, normalizing each factor to have unit boundary modulus.
Set
\[
 \begin{aligned}
 D(z)&=z\left(\frac{P'(z)}{P(z)}-\frac{Q'(z)}{Q(z)}\right),&
 b_w(z)&=\frac{z-w}{1-\bar w z},\\
 I_H(z)&=\prod_{H(w)=0,\ |w|<1} b_w(z),&
 I(z)&=I_P(z)I_Q(z).
 \end{aligned}
\]
By (1), \(P/Q=1+O(z^q)\) at zero, hence \(D=O(z^q)\).
The product \(ID\) extends holomorphically to the open disk.
On \(|z|=r=e^{-1/q}\), each root contributes to \(ID\) a term of modulus at most \(r/(1-r)\le q\).
Indeed for an interior root \(w\) the factor \(b_w\) cancels \(z-w\) in \(z/(z-w)\), and \(|1-\bar w z|\ge1-r\).
This bound holds by continuation even when \(|w|=r\).
For \(|w|\ge1\) use \(|z-w|\ge1-r\), and every unused Blaschke factor has modulus at most one.
The [maximum modulus principle, Sha23, Corollary 7.52](../claims/Yin_C_G0917_v74.md#scales) applied to \(ID/z^q\) now gives
\[
             |(ID)(z)|\le e(1+C)dq\,|z|^q\qquad (|z|\le r).         \tag{7}
\]

<a id="contour"></a>
### Counting zeros on a circle chosen for both polynomials

For \(|w|=e^{-s}<1\) and \(t>0\), the maximum of \(-\log|b_w(z)|\) on \(|z|=e^{-t}\) occurs on the ray through \(w\).
Indeed \(|b_w(z)|^2=1-(1-|z|^2)(1-|w|^2)/|1-\bar w z|^2\).
The maximum is
\[
 g(s,t)=\log\frac{\sinh((s+t)/2)}{\sinh(|s-t|/2)}
 \le \min(s,t)+\log\frac{s+t}{|s-t|},                                \tag{8}
\]
with value \(+\infty\) at \(s=t\).
For the inequality write \(\sinh(x/2)=e^{x/2}(1-e^{-x})/2\) and use that \((1-e^{-x})/x\) decreases for \(x>0\).

For every \(s>0\) and \(0<u\le1\),
\[
                         \int_u^{2u}g(s,t)\,dt\le10s.                 \tag{9}
\]
The minimum in (8) contributes at most \(s\).
For \(s<u/2\) the logarithm is at most \(4s/u\), and for \(s>4u\) it is at most \(\log 3\).
In the remaining range put \(v=t/u\) and \(p=s/u\).
The logarithm is bounded by \(\log 6+\max(0,-\log|v-p|)\), whose integral over \(1\le v\le2\) is at most \(\log 6+2\).
Multiplying by \(u\le2s\) proves (9), including the case of a zero at a radius in the integration interval.

Choose \(u=8\sqrt{(1+B)/q}\), so \(\tau_q=2u\).
Eventually \(1/q<u<2u<\mu/2\) and \(u\le1\).
Sum (9) over the interior zeros of both polynomials, whose total depth is \(\mu+m(Q)\le1+B\).
There exists \(t\in(u,2u)\) different from all their depths with
\[
             \sum_w g\big(\log(1/|w|),t\big)\le20(1+B)/u .
\]
Indeed the set violating this bound has length at most \(u/2\), and only finitely many depths occur.
Thus \(|I(z)|\ge\exp(-20(1+B)/u)\) everywhere on the chosen circle, even near a zero of either polynomial.
On \(|z|=e^{-t}<r\), (7) and (8) give
\[
 |D(z)|\le e(1+C)dq\,\exp\big(-qu+20(1+B)/u\big)
        \le e(1+C)dq\,e^{-qu/2}<1
\]
for large \(d\), since \(qu^2=64(1+B)\), \(q\ge\delta d\) and \(q\le Cd\).

Let \(N_H(t)\) count zeros of \(H\) in \(|z|<e^{-t}\).
The [argument principle, Sha23, Theorem 7.43](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives, with positive orientation,
\[
 \left|N_P(t)-N_Q(t)\right|
 =\left|\frac{1}{2\pi i}\int_{|z|=e^{-t}} D(z)\,\frac{dz}{z}\right|
 \le\sup_{|z|=e^{-t}}|D(z)|<1 .
\]
The two counts are equal integers and \(N_P(t)=1\) since \(t<\mu\).
Thus \(Q\) has one simple zero \(\beta\) inside this circle and all its other interior zeros have depth less than \(t\).
At this stage the depth of \(\beta\) is only known to exceed \(t\).

<a id="distance"></a>
### Passing from the chosen circle to the fixed threshold

Since \(Q(\alpha)\ne0\) and \(P\) has a simple zero at \(\alpha\), we have \(D(z)=\alpha/(z-\alpha)+O(1)\) near \(\alpha\).
Multiplying by \(I_P=b_\alpha\) and \(I_Q\) gives
\[
 |(ID)(\alpha)|=\frac{\alpha}{1-\alpha^2}\,
       |b_\beta(\alpha)|\prod_{\substack{Q(w)=0,\ |w|<1\\w\ne\beta}}|b_w(\alpha)|.
\]
For each factor in the product the depth \(s\) satisfies \(s<t<\mu/2\).
By (8) and \(\mu\le1\),
\[
 -\log|b_w(\alpha)|\le g(s,\mu)
       \le s+\frac{2s}{\mu-s}\le5s/\mu .
\]
The product is at least \(e^{-5B/\mu}\).
Using \(|1-\bar\beta\alpha|\le2\), \((1-\alpha^2)/\alpha=2\sinh\mu\) and (7) at \(\alpha<r\) gives
\[
 |\beta-\alpha|\le4e(1+C)dq\,\sinh\mu\,\exp(-q\mu+5B/\mu).
\]
This gives (6) since \(q\le Cd\) and \(\beta\ne\alpha\).
Since \(\mu\sqrt q\to\infty\), we have \(\mu^{-1}=o(q\mu)\) and \(\log d=o(q\mu)\).
Thus (6) gives \(|\beta-\alpha|=o(\mu)\).
Consequently \(-\log|\beta|=\mu+o(\mu)>2u\) eventually, while every other interior depth is less than \(t<2u\).
This gives the fixed threshold in (5) even though the counting circle depends on both polynomials.
Complex conjugation fixes the unique zero inside the chosen circle, and its proximity to \(\alpha\to1\) makes it positive.

<a id="limits"></a>
## What the two tests exclude

The derivative in (2) achieves the required delay and coprimality at linear degree, but (3) rules out any fixed budget for this construction.
The second test also excludes a product of a polynomial with no interior zeros and factors \(H_j(z^{k_j})\) with all \(k_j\ge2\).
A factor supplying \(\beta\ne0\) would supply a second zero of exactly the same depth by rotation.
The count leaves open how many shallower zeros could occur in such a comparison.
The missing step is an integral \(Q\) realizing the initial coefficients and the isolated zero with bounded total measure on the same polynomial.
Neither test supplies such a comparison or reduces the unrestricted problem to the Salem case.
