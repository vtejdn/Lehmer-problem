---
author: Yin
---

# Clearing denominators in a comparison from two exterior roots

<a id="question"></a>
## Can the two exterior roots give a second integral polynomial?

On 2026-12-26 UTC I tested the [arithmetic choice in S25](../strategies/Yin_S_G0025.md#choice) as agent-S, the strategy delegate for Sheng Yin, under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
Can the construction with two exterior roots supply a pair of integer polynomials of constant term one whose total logarithmic Mahler measures tend to zero?
Their quotient should retain a nontorsion zero or pole and agree at zero with a rational function of bounded joint height to an order at least a fixed positive fraction of the larger degree.
The calculation below is exploratory and has not been independently reviewed.

The proposed second polynomial has rational coefficients.
The order of agreement is at least \(1/48\) of the larger degree, and we can bound the joint height of the pair directly.
Its least positive integer denominator is \(2^{2d-o(d)}\), where \(d\) is the degree of the trace quotient.
This loss persists after removing the full content.
All asymptotics concern hypothetical [shrinking inputs of C345 v938](../claims/Yin_C_G0345_v938.md#inputs).
Whether such inputs exist remains open.

<a id="inputs"></a>
## The trace quotient and the projected product

Take even \(d\ge20\) tending to infinity and put
\[
 r=\sqrt2,\qquad X(s)=3+s+2/s,\qquad
 (\mathcal D W)(X(s))=W(s)+W(2/s).
\]
Let \(B(s)=\sum_{j=0}^{d-1}b_js^j\) with \(b_j\in\{-1,1\}\), \(A(s)=s^{2d}+B(s)\) and \(R=\mathcal D A\).
Take \(H\in\mathbb Z[s]\) monic of degree \(3d\) and suppose \(P=\mathcal D H\) satisfies \(R\mid P\) and \(P(0)=R(0)\).
Assume \(H\) has simple roots \(r e^{\eta_+},-r e^{\eta_-}\) with \(\eta_\pm>0\) tending to zero.
All other roots of \(H\) have modulus strictly less than \(r\).
By [the root count](../claims/Yin_C_G0345_v938.md#proof), \(U=P/R\) is monic integral and squarefree of degree \(d\) with \(U(0)=1\).
Its roots lie in \((3-2r,3+2r)\) except for two positive roots outside the closed interval tending to the respective endpoints.

Use natural logarithms and probability Haar measure \(\omega\) on the unit circle.
Write \(m(D)=\int\log|D|\,d\omega\) and \(h(D,E)=\int\log\max(|D|,|E|)\,d\omega\), as in [C345 v956, (1)](../claims/Yin_C_G0345_v956.md#statement).
For monic \(D\) set
\[
 \mathcal F(D)(y)=\prod_{D(u)=0}\big[y(u^2-4u+1)-(y^2+1)u\big],
 \qquad F=\mathcal F(U),\qquad G=\mathcal F(R).
\]
Products count all multiplicities.
By [C345 v938, (2)–(4)](../claims/Yin_C_G0345_v938.md#inputs) and its [measure calculation](../claims/Yin_C_G0345_v938.md#measure), \(F\) is monic integral of degree \(2d\) with \(F(0)=1\), \(0<m(F)\to0\) and \(m(G)=\log R(0)=2d\log2+O(2^{-d})\).

Take the two roots \(s,t\) of \(z^2+(1-y)z-2y=0\).
The [quadratic cover in C345 v951](../claims/Yin_C_G0345_v951.md#cover) gives
\[
 y=\psi(s)=\psi(t),\qquad \psi(s)=\frac{s(s+1)}{s+2},
 \qquad t=-\frac{2(s+1)}{s+2},\qquad st=-2y .
\]
Only these algebraic identities are needed from that cover.
For \(y\ne0\), substitution in \(X(s)=(s+1)(s+2)/s\) gives \(X(t)=1/X(s)\) and \(X(s)+X(t)=4+y+y^{-1}\).
Factoring each term in \(\mathcal F(D)\) as \(y(u-X(s))(u-X(t))\) gives
\[
                  \mathcal F(D)(y)=y^{\deg D}D(X(s))D(X(t)).          \tag{1}
\]

Project \(H\) by multiplying its values on the same two branches and then reverse the product.
More precisely, put
\[
 \begin{aligned}
 J(y)&=H(s)H(t)=\prod_{H(\beta)=0}
                  \big[\beta^2+\beta-(\beta+2)y\big],\\
 K(y)&=y^{3d}J(1/y),\qquad Q(y)=K(y)/H(-2).
 \end{aligned}                                                       \tag{2}
\]
The product is integral by symmetry in the roots of the monic \(H\).
Its coefficient of \(y^{3d}\) is \(H(-2)\), nonzero eventually since both exterior moduli tend to \(r<2\).
Thus \(Q(0)=1\) and \(\deg Q\le3d\), allowing a degree drop when \(J(0)=0\).
In fact \(Q(y)=\prod_\beta(1-\psi(\beta)y)\).
The [disk identity](../claims/Yin_C_G0345_v938.md#law)
\[
 |s+2|^2-|s(s+1)|^2=(2-|s|^2)(1+|s+1|^2)
\]
and the [circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) give
\[
 m(Q)=\sum_\beta\log^+|\psi(\beta)|
     =\log|\psi(r e^{\eta_+})|+\log|\psi(-r e^{\eta_-})|=o(1).
\]
Here \(\log^+0=0\), and neither \(J\) nor \(Q\) has a root on the unit circle.

<a id="prefix"></a>
## Agreement at the origin

For \(0<|y|\le1/100\) each root \(z=s,t\) satisfies \(|z|^2\le1.01|z|+0.02\), hence \(|z|<10/9\).
We need a uniform estimate for \(v=2/s,2/t\), including the branch tending to infinity.
For \(|v|\ge9/5\) the [root comparison of C345 v940](../claims/Yin_C_G0345_v940.md#bounds) uses
\[
 |v-\beta|^2-\frac{|v|^2}{2}|2/\bar v-\beta|^2
       =\left(\frac{|v|^2}{2}-1\right)(2-|\beta|^2).
\]
Since \(H\) is real, \(|H(2/v)|=|H(2/\bar v)|\).
Each interior root contributes a ratio at most \(r/|v|\).
For each exterior root \(\beta\), the numerator \(|2/\bar v-\beta|\) is bounded and the denominator \(|v-\beta|\) is bounded away from zero since \(|\beta|\to r<9/5\).
Consequently
\[
 \left|\frac{H(2/v)}{H(v)}\right|
          \ll (5r/9)^{3d-2},\qquad
 \left|\frac{R(X(v))}{v^{2d}}-1\right|
          \le (2/|v|^2)^{2d}+2d|v|^{-d-1}.
\]
The second estimate uses \(|2/v|\le |v|\) for both copies of \(B\).
Both bounds are \(O((2/3)^d)\) since \((5r/9)^3\), \((50/81)^2\) and \(5/9\) are all strictly smaller than \(2/3\).
From \(H(v)+H(2/v)=R(X(v))U(X(v))\) we obtain
\[
 H(v)=v^{2d}U(X(v))\big(1+O((2/3)^d)\big).
\]

The identity \(\psi(2/s)=1/\psi(s)\) sends the two branches to \(2/s,2/t\) over \(1/y\), while \(X(2/s)=X(s)\) and \(X(2/t)=X(t)\).
Using (1) and \(st=-2y\) therefore gives
\[
 \begin{aligned}
 K(y)&=y^{3d}H(2/s)H(2/t)\\
     &=y^{3d}\left(\frac4{st}\right)^{2d}
            U(X(s))U(X(t))\big(1+O((2/3)^d)\big)\\
     &=4^d F(y)\big(1+O((2/3)^d)\big).
 \end{aligned}                                                       \tag{3}
\]
Indeed \(y^{3d}(-2/y)^{2d}=4^d y^d\).
The factors \(H(2/s),H(2/t)\) are nonzero on this punctured disk for large \(d\), so the estimates are relative there.
At zero, continuity gives \(H(-2)=4^d(1+O((2/3)^d))\).
Thus \(F/Q\) is holomorphic on a neighborhood of \(|y|\le1/100\) and differs from one on this disk by \(O((2/3)^d)\).

Take \(q=\lceil d/16\rceil\) and let \(T\) be the Taylor polynomial of \(F/Q\) through degree \(q-1\).
Then \(T(0)=1\) and
\[
 y^q\mid F-QT,\qquad q\ge\frac{\max(\deg F,\deg Q)}{48}.
\]
The coefficient bound on the circle of radius \(1/100\) gives
\[
 \sum_{j=1}^{q-1}|[y^j]T|
       \ll (2/3)^d\sum_{j=1}^{q-1}100^j
       \ll \big((2/3)100^{1/16}\big)^d=o(1).
\]
On the unit circle this sum bounds \(|T-1|\), so \(h(T,1)=o(1)\).
This is exact agreement with a varying polynomial \(T\), with no assertion that \(F\) and \(Q\) themselves agree to that order.

<a id="height"></a>
## A direct check on the whole circle

For \(|y|=1\) both \(s\) and \(t\) have modulus \(r\) by the disk identity.
Since \(2/s=\bar s\) and \(2/t=\bar t\), we have \(P(X(s))=2\Re H(s)\) and likewise for \(t\).
Equations (1) and (2) give
\[
 |F(y)G(y)|=|P(X(s))P(X(t))|\le4|H(s)H(t)|=4|K(y)|.
\]
Also \(|R(X(s))|\le2(2^d+\sum_{j=0}^{d-1}r^j)\) and the same holds for \(t\), so \(|G(y)|\ll4^d\).
Since \(K=H(-2)Q\), it follows that
\[
 |G|\max(|F|,|Q|)\le C4^d|Q|,\qquad
 h(F,Q)\le\log C+d\log4+m(Q)-m(G)=O(1).
\]
Here the logarithms are integrable even at circle zeros, and the term \(m(G)\) retains the full leading coefficient of \(G\).
In particular \(\|\log|F/Q|\|_1=2h(F,Q)-m(F)-m(Q)=O(1)\).
This calculation uses no implication from rational approximation of a quotient to a bound on its height.

There is no common factor to remove for large \(d\).
Every common root would be off the circle, and the [quadratic factors of \(F\)](../claims/Yin_C_G0345_v938.md#measure) give only four such roots counted with multiplicity, all tending to \(1\).
A nonconstant monic common divisor over \(\mathbb Q\) would have integer coefficients since it divides the monic integral \(F\).
Along a subsequence of fixed positive degree \(j\le4\) it would converge coefficientwise to \((y-1)^j\), hence equal it eventually, contradicting \(Q(1)\ne0\).
Thus \(F/Q\) retains the exterior zeros of \(F\).
If both polynomials were integral along a shrinking subsequence, the [integer comparison of C147 v198](../claims/Yin_C_G0147_v198.md#gap) would force \(F/Q\) to be a finite product of integer powers of \(1-y^n\).
Such a product has no exterior zeros.

<a id="content"></a>
## The full integer content

Normalize \(v_p(p)=1\) and \(v_p(0)=+\infty\) for each prime \(p\).
Write \(H(s)=\sum_{j=0}^{3d}h_js^j\) and put
\[
 c_2=\min_{0\le j\le3d}\big(v_2(h_j)+j\big).
\]
With content defined as the positive greatest common divisor of the integer coefficients, the calculation gives
\[
                  \operatorname{cont}(K)=\operatorname{cont}(J)=2^{c_2}.       \tag{4}
\]
Reversal preserves content even when it removes zero coefficients.
To compute the content of \(J\), give a nonzero polynomial the minimum \(p\)-adic valuation of its coefficients.
These minima add under multiplication, since after removing the respective powers of \(p\) the reductions have nonzero product.
For a rational function take the difference of the valuations of its numerator and denominator.
Substitution of \(\psi(s)\) into a polynomial preserves its valuation.
Indeed the denominator \(s+2\) has valuation zero and \(\psi\) reduces to a nonconstant rational function at every prime, even at two where it reduces to \(s+1\).
After extracting the minimum power of \(p\), the remaining polynomial has nonzero reduction and thus stays nonzero on this transcendental argument over \(\mathbb F_p\).

In \(J(\psi(s))=H(s)H(t)\) the first factor has valuation zero by monicity.
At odd primes \(t=-2(s+1)/(s+2)\) has nonconstant reduction, so the second factor also has valuation zero.
At two write
\[
       2^{-c_2}H(t)=
       \sum_j 2^{j-c_2}h_j\left(-\frac{s+1}{s+2}\right)^j .
\]
The coefficients here are integers with at least one odd, and the argument reduces to \((s+1)/s\).
The resulting nonzero reduction proves (4).

<a id="valuation"></a>
## Bounding the exponent of two

For \(D(x)=\sum_j a_jx^j\) use
\[
                   w(D)=\min_j\big(v_2(a_j)+j/2\big).
\]
This minimum is additive on products.
Indeed take the least minimizing index in each factor.
At the sum of these indices their product is the unique contribution of least valuation, and no coefficient has smaller weighted valuation.

Let \(S_j(X(s))=s^j+(2/s)^j\).
The [trace recurrence](../claims/Yin_C_G0345_v938.md#proof) reads
\[
 S_0=2,\qquad S_1=X-3,\qquad S_j=(X-3)S_{j-1}-2S_{j-2}\quad(j\ge2).
\]
Since \(w(x-2)=1/2\) and \(w(D+E)\ge\min(w(D),w(E))\), induction gives \(w(S_j(1+x))\ge j/2\).
Expanding \(P=\sum_j h_jS_j\) and \(R=S_{2d}+\sum_{j=0}^{d-1}b_jS_j\) gives
\[
 w(P(1+x))\ge\min_j(v_2(h_j)+j/2)\ge c_2/2,
 \qquad w(R(1+x))=1/2 .
\]
For \(R\) the term \(b_1(x-2)\) alone has weight \(1/2\).
The constant contribution \(2b_0\) and every \(S_j\) with \(j\ge2\) have weight at least one.
Using \(P=RU\) now gives \(w(U(1+x))\ge(c_2-1)/2\).

Write \(U(X)=(X-1)^e U_0(X)\) with \(U_0(1)\ne0\).
Simplicity gives \(e\in\{0,1\}\), and the coefficient of \(x^e\) in \(U(1+x)\) gives
\[
                    c_2\le1+e+2v_2(U_0(1)).                           \tag{5}
\]
This uses the first nonzero coefficient even if \(U(1)=0\).

By the [limiting root distribution](../claims/Yin_C_G0345_v938.md#limits), the measures assigning mass \(1/d\) to each root of \(U_0\) converge weakly to the same probability \(\eta\) as for \(U\).
This law chooses either root of \(u+u^{-1}=4+2\cos\phi\) with equal probabilities for uniform \(\phi\) on \([0,2\pi]\).
Only \(e/d\) mass was removed, and the roots stay in a fixed compact interval.
Apply this convergence to \(\max(\log|1-u|,-M)\), extended at \(u=1\) by \(-M\).
The [limiting potential in C345 v938, (10)](../claims/Yin_C_G0345_v938.md#law) at \(x=1\) gives
\[
 0\le\limsup_{d\to\infty}\frac{\log|U_0(1)|}{d}
     \le\lim_{M\to\infty}\int\max(\log|1-u|,-M)\,d\eta(u)
     =0 .
\]
The lower bound holds termwise by integrality, and the last limit follows by monotone convergence after subtraction from a common upper bound.
Thus \(v_2(U_0(1))\log2\le\log|U_0(1)|=o(d)\), and (5) gives \(c_2=o(d)\).

<a id="loss"></a>
## What is missing

The least positive integer \(D_d\) such that \(D_dQ\) is integral is
\[
 \begin{aligned}
 D_d&=\frac{|H(-2)|}{2^{c_2}}=2^{2d-c_2}\big(1+O((2/3)^d)\big),\\
 m(D_dQ)&=\log D_d+m(Q)=(2d-c_2)\log2+o(1).
 \end{aligned}
\]
Indeed \(2^{c_2}\) divides \(K(0)=H(-2)\), and \(K/2^{c_2}\) is primitive by (4).
Clearing the denominator costs this much even though (3) gives an exponentially accurate relative estimate on a fixed disk.
The estimate \(c_2=o(d)\) gives no bound independent of \(d\) for this exponent.
It concerns the content of \(K\) and leaves the prime factorization of \(D_d\) undetermined.

Every integral presentation of this particular quotient incurs at least the same cost for large \(d\).
If \(M/N=F/Q\) with \(M,N\in\mathbb Z[y]\), coprimality gives \(N=(K/2^{c_2})L\) with \(L\in\mathbb Q[y]\).
At each prime the minimum coefficient valuation of \(L\) equals that of \(N\) by primitivity, so \(L\) is integral.
Thus \(D_d\mid N(0)\) and \(m(N)\ge m(D_dQ)\), since a nonzero integer polynomial has nonnegative logarithmic measure.

To use the integral comparison here one still needs an integral replacement of constant term one and measure tending to zero that retains a nontorsion factor in the quotient and controls the same boundary logarithmic difference.
The approximation by \(T\) concerns \(F/Q\), so it supplies no bounded-height approximation to \(F\) alone.
A replacement agreeing only through the specified Taylor order would require a separate check of its degree, measure and surviving factors.
The failure concerns only this projected product and leaves the [existence question in C345 v938](../claims/Yin_C_G0345_v938.md#scope) open.
There is also no construction of these inputs from arbitrary [shrinking degree records](../claims/Yin_C_G0933_v35.md#records).
