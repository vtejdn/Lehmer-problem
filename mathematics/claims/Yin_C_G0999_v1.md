---
author: Yin
---

# Joint height of two real reciprocal kernels whose initial coefficients lie on a line

<a id="origin"></a>
## Can a long interval of missing coefficients permit two integral outputs?

On 30 December 2026 UTC I investigated [the supply of three small directions](../strategies/Yin_S_G0068.md#next-step) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate proposed using Szegő composition with two real reciprocal polynomials having all roots on the unit circle.
The outputs have small measure by [the multiplier bound](../audits/literature/Pri08/readme.md#composition).
The delegate suggested differentiating in the trace variable to reach an exact identity when the kernels agree in the required proportion outside a middle interval.
Estimating the cost by reversing the differentiations one at a time leaves an error growing with the length of that interval.

I use the differentiated identity to control elementary symmetric functions at every order.
This permits a comparison of the roots of real polynomials on an interval whose length is proportional to the square of the degree.
An integral over the negative half-line bounds the cost of the remaining nonreal roots.
The resulting height bound is uniform even if the free middle interval occupies most of the coefficients, provided that the proportion of coefficients prescribed at each end stays positive.

<a id="statement"></a>
## A uniform estimate from a fixed proportion of the coefficients

Use natural logarithms, probability arclength \(\nu\) on the unit circle and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
      m(F)=\int\log|F|\,d\nu=\log|a|+\sum_j\log^+|\gamma_j|
                \quad\text{for } F(z)=a\prod_j(z-\gamma_j)\ne0,
\]
with multiplicities and \(\log^+ t=\log\max(1,t)\).
For two nonzero polynomials let \(h(F,G)=\int\log\max(|F|,|G|)\,d\nu\).

As in [C917 v193, (2)](Yin_C_G0917_v193.md#operators), a kernel of even degree \(N=2n\) is a monic real reciprocal polynomial with all roots on the unit circle.
Reciprocity means \(z^N K(1/z)=K(z)\).
A kernel has constant one and is a product of \(n\) factors
\[
                        (1+z)^2-t_j z,\qquad 0\le t_j\le4 .
\]
Indeed nonreal roots pair under conjugation, and the roots at \(1,-1\) have even multiplicities by the constant term and parity of \(N\).
Define \(T(K)=\sum_j t_j=N-[z]K\), and set \(K_0=(1+z)^N\).
Fix \(0<\alpha\le1,\ \delta>0\).

Take kernels \(K_1,K_2\), an integer \(\alpha n\le k\le n\), and a real \(0<\lambda<1\) such that
\[
 \begin{gathered}
     K_1\equiv(1-\lambda)K_0+\lambda K_2 \pmod {z^{k+1}},\\
     \min(\lambda,1-\lambda)\,T(K_2)\ge\delta .
 \end{gathered}                                                       \tag{1}
\]
Uniformly in these choices,
\[
 \boxed{\quad T(K_2)\ll_{\alpha,\delta}1,\qquad
                   h(K_0,K_2)\ll_{\alpha,\delta}1 .\quad}             \tag{2}
\]
The [bound on nonreal roots](#complex) and the [whole segment estimate](#height) below give more information than the joint height alone.
For \(R=\sum_{j=0}^N r_j z^j\) monic of degree \(N\), put
\[
     B_i=R\star_N K_i=
         \sum_{j=0}^N r_j\binom Nj^{-1}\big([z^j]K_i\big)z^j .
\]
In particular \(B_0=R\).
For (1) we have
\[
             h(R,B_2)\le m(R)+O_{\alpha,\delta}(1).                  \tag{3}
\]

<a id="integer"></a>
### Consequence of one fixed even index

Fix an integer \(j_0\ge2\).
Let \(P\) be monic irreducible reciprocal and integral, with constant one and \(0<\mu=m(P)\le1\).
Let \(C\) be any monic reciprocal cyclotomic product, possibly one, such that \(R=P C\) has even degree \(N=2n\).
Suppose
\[
                  r_1\ne0,\qquad r_j\ne0
          \quad\text{for some even } 2\le j\le\min(j_0,N).
\]
Assume that two kernels of degree \(N\) give integral \(B_1,B_2\) such that \(R,B_1,B_2\) are distinct and span a two-dimensional vector space over \(\mathbb C\).
If \(P\nmid B_2\), then
\[
                             \boxed{\quad\mu\gg_{j_0}1.\quad}        \tag{4}
\]
The two new entries may be interchanged in the divisibility condition, as proved below.
There is no bound on the degree of \(C\), on its multiplicities or on the number of unoccupied indices.
In particular on shrinking records a construction of this kind retaining a root of \(P\) after common division must have its first positive occupied even index tending to infinity along any subsequence with \(r_1\ne0\).

<a id="reduction"></a>
## Differentiation in the trace variable

Write
\[
    y=\frac{z}{(1+z)^2},\qquad
    F(y)=\prod_{i=1}^n(1-x_i y),\qquad
    G(y)=\prod_{i=1}^n(1-t_i y)
\]
for the parameters \(x_i,t_i\in[0,4]\) of \(K_1,K_2\), respectively.
Then \(K_1=K_0 F(y)\), \(K_2=K_0 G(y)\).
As \(y=z+O(z^2)\), (1) holds exactly when the coefficients through \(k\) satisfy
\[
              F(y)\equiv1-\lambda+\lambda G(y)\pmod {y^{k+1}}
\]
and the separation in (1) holds.
Let \(T=\sum_i t_i\), so \(\sum_i x_i=\lambda T\).

For \(J(y)=\sum_{l=0}^n (-1)^l e_l y^l\) equal to either \(F\) or \(G\), define
\[
                       J_k(y)=\sum_{l=0}^k
              (-1)^l e_l\,\frac{(k)_l}{(n)_l} y^l ,
\]
where \((a)_l=a(a-1)\cdots(a-l+1)\), \((a)_0=1\).
The monic polynomial \(w^k J_k(1/w)\) is the derivative of order \(n-k\) of \(w^n J(1/w)\) divided by \((n)_{n-k}\).
Here \(w=1/y=2+z+z^{-1}\).
By Rolle's theorem with multiplicities its roots lie in \([0,4]\).
Thus the two new lists of \(k\) parameters lie in the same interval and
\[
                          F_k=1-\lambda+\lambda G_k .               \tag{5}
\]
The positive-degree coefficients of \(G_k\) do not all vanish, since its first one is \(-kT/n\).
Let \(m\ge1\) be its degree as a polynomial in \(y\).
All roots of \(G_k\) and \(F_k\) lie in \([1/4,\infty)\), counting just their finite roots in \(y\), and both have degree \(m\).

For every \(\lambda\le s\le1\) the polynomial \(1-s+sG_k\) also has \(m\) roots in this interval.
For \(m=1\) this follows by interpolation of the level.
For \(m>1\), list all \(m-1\) roots of \(G_k'\) in order with multiplicities.
They interlace each of the two level sets of \(G_k\) at \(0\) and at \(-(1-\lambda)/\lambda\) by Rolle's theorem.
At each successive critical point the value of \(G_k\) lies weakly below both levels, then weakly above both, alternately, since \(G_k(1/4)\ge0\) and \(G_k\) is positive before its first zero.
A repeated critical point would force equality with both levels and is impossible.
At any strictly intermediate level each monotone interval contributes a root, with the first root beyond \(1/4\) and the last obtained from the sign at infinity.
This proves the assertion, including the endpoints by (5).
Consequently
\[
               (1+z)^{2k}\left(1-s+sG_k(y)\right)
\]
is a kernel for the whole interval of parameters, allowing missing degrees in \(y\) as factors \((1+z)^2\).

<a id="compressed"></a>
## Growth on the negative half-line

We first bound \(\int\log^+|G_k(y(z))|\,d\nu(z)\).
For complex numbers \(a,b\) with \(\max(|a|,|b|)>0\),
\[
          \int_0^1\log|(1-s)a+sb|\,ds\ge\log\max(|a|,|b|)-2 .
\]
Normalize the larger endpoint to one and if necessary reverse the interval.
The absolute value is then bounded below by the absolute value of the real part \(|1-cs|\) for some \(0\le c\le2\).
For \(c\le1\) use the integral of \(\log(1-s)\).
For \(1<c\le2\) the resulting integral is \(-1+((c-1)/c)\log(c-1)\ge-2\).

Apply this estimate to the two kernels of degree \(2k\) given by \(s=\lambda,1\) after (5).
Their full segment has logarithmic measure zero.
The integral of the log maximum is therefore at most two, by integration over the segment.
For the interchange of integrals the positive part is bounded on the compact product and each circle mean is zero, so the negative part is integrable as well.
Dividing by \((1+z)^{2k}\) does not change this mean.
Since \(1-\lambda=F_k-\lambda G_k\), we have
\[
             \int\log^+|G_k(y(z))|\,d\nu(z)
                        \le 2+\log\frac{2}{1-\lambda}=:B .           \tag{6}
\]
Indeed \(\max(1,|G_k|)\le(2/(1-\lambda))\max(|F_k|,|G_k|)\).

For \(s>0\) choose \(0<r<1\) by \(s=r/(1-r)^2\), so \(y(-r)=-s\).
The numerator and denominator of \(G_k(y(z))\) as just presented have only circle roots.
By the [single-root Poisson formula](Yin_C_G0992_v3.md#poisson) the interior log modulus is the Poisson extension of the boundary logarithm.
At \(-r\) the Poisson kernel has maximum \((1+r)/(1-r)=\sqrt{1+4s}\).
Consequently
\[
                 \log G_k(-s)\le B\sqrt{1+4s}.
\]
The parameters of \(G_k\) are in \([0,4]\) with sum \(kT/n\).
At \(s=1\) use \(\log(1+t)\ge t\log(5)/4\) there.
Since \((1-\lambda)T\ge\delta\), we get
\[
          \frac{\alpha\log 5}{4}T\le\sqrt5\,(2+\log(2T/\delta)).
\]
This bounds \(T\) in terms of \(\alpha,\delta\) and bounds both \(\lambda,1-\lambda\) away from zero.
Below all constants may depend on \(\alpha,\delta\).

<a id="coefficients"></a>
## Recovering the coefficients of the original kernels

For the elementary symmetric functions \(e_l\) of either original list we have a constant \(C\ge1\) such that
\[
                    e_l\le(C/l^2)^l\qquad (1\le l\le n).             \tag{7}
\]
For \(l\le k\), evaluate \(G_k\) at \(-l^2\).
All summands are nonnegative, so \(e_l(t)(k)_l l^{2l}/(n)_l\le\exp(O(l))\).
Also \(e_l(x)=\lambda e_l(t)\) for these \(l\).
The ratio \((n)_l/(k)_l\) is at most \((e n/k)^l\), since the geometric mean of the largest \(l\) factors of \(k!\) is at least \((k!)^{1/k}\ge k/e\).
For larger \(l\) the sequence \(e_l^{1/l}\) is nonincreasing.
Indeed the coefficients of \(\prod(1+t_i y)\) are log concave, with no gaps.
For completeness, multiplication by \(1+ty\) replaces \(a_j\) by \(a_j+t a_{j-1}\), with zeros outside the finite support.
In the difference of the square and the product of adjacent coefficients the constant and quadratic terms in \(t\) are nonnegative by the previous log concavity.
The linear coefficient \(a_j a_{j-1}-a_{j-2}a_{j+1}\) is also nonnegative by successive ratio comparison or the support endpoints.
Induction from the constant one proves the assertion, including zero parameters.
The decreasing ratios and \(e_0=1\) give the claimed monotonicity.
Use \(k\ge\alpha l\) to obtain (7) for all \(l\).

Put \(S=c n^2\) with \(c>0\) small enough in terms of the constants in (7) and \(\alpha\).
Cancellations through order \(k\) give, for
\(\mathcal E=F-(1-\lambda)-\lambda G\),
\[
        \sup_{|y|\le S}
          \big(|\mathcal E(y)|+|\mathcal E'(y)|+|\mathcal E''(y)|\big)
                                       \le e^{-c_1 n}                 \tag{8}
\]
for some \(c_1>0\) and all sufficiently large \(n\).
Indeed choose \(c\) with \(Cc/\alpha^2\le1/4\).
The absolute value of each summand of either tail on the disk of radius \(S\) is at most \(4^{-l}\).
For the first two derivatives multiply these bounds by at most \(n^2\) once \(S\ge1\), by bounding on the outer circle first.
This proves (8).
We may assume \(S\ge1\) and \(n\) sufficiently large in the rest of (2), as the kernels on a bounded range of degrees have \(\log^+|K_i(z)|\le 2n\log2\) on the circle.

<a id="levels"></a>
## Counting real roots at two levels

Let \(a=(1-\lambda)/\lambda\) and choose a fixed \(w_0>0\), depending only on \(\alpha,\delta\), with \(w_0\le1/2\) and \(w_0<a/4\) uniformly.
For each \(0\le w\le w_0\), put \(L_w(y)=(G(y)+w)/(1+w)\).
Let \(N_F(Y)\) count the real roots of \(F\) up to \(Y\), and \(N_w(Y)\) the real roots of \(L_w\) up to \(Y\), always with multiplicity.
All the real roots in either count lie in \([1/4,\infty)\).
We show
\[
                       N_F(Y)\le N_w(Y)+1\qquad(0<Y\le S).           \tag{9}
\]

Each root of \(F\) up to \(S\) lies in a component of \(G<-a/2\) by (8).
On an interval where \(G<0\), the logarithm of \(|G|\) is strictly concave because
\[
           (\log|G|)''=-\sum_{t_i>0}(y-t_i^{-1})^{-2}.
\]
Hence there is at most one component of \(G<-a/2\) per negative interval.
In the intersection of such a component with \([1/4,S]\), any critical point of \(F\) has \(|G'|\le e^{-c_1 n}/\lambda\).
At such a point
\[
        G''=|G|\sum_{t_i>0}(y-t_i^{-1})^{-2}-|G'|^2/|G|
                        \gg n^{-4}.
\]
Here one \(t_i\ge T/n\ge\delta/n\), so for that index \(|y-t_i^{-1}|\le S+n/\delta\), and \(|G|\ge a/2\).
By (8) again \(F''>0\) at each such critical point.
Thus \(F'\) has at most one zero there, since every zero is a strict upward crossing.
By Rolle's theorem with multiplicities \(F\) has at most two roots there.

For each of the components visited by a root of \(F\) up to \(Y\), the level \(-w\) is attained before the first such root in that negative interval.
It is also attained after the last such root and before reaching the next negative interval if another component is visited.
For \(w=0\) a shared endpoint of two negative intervals is counted at least twice, as the sign does not change there.
Thus if \(l\ge1\) components are visited, \(N_F(Y)\le2l\) and \(N_w(Y)\ge2l-1\).
This gives (9), which is automatic if \(l=0\).

<a id="complex"></a>
## Cost of the nonreal roots of an intermediate polynomial

Write \(r\) for the roots of \(F\), \(r'\) for the real roots of \(L_w\) and \(\zeta\) for the nonreal roots of \(L_w\).
We prove the stronger bound
\[
                        \sum_\zeta |\zeta|^{-1/2}\ll1
                                       \qquad(0\le w\le w_0).         \tag{10}
\]
First (9) implies
\[
                        \sum_r r^{-1/2}\le\sum_{r'}(r')^{-1/2}+O(1).
\]
In fact the integral of each counting function against \(dY/(2Y^{3/2})\) from \(1/4\) to infinity gives the corresponding sum.
The extra unit up to \(S\) costs at most two and the tail from \(F\) costs at most \(n/\sqrt S\).

Every root of \(L_w\) has strictly positive real part, since for \(\Re y\le0\) each factor of \(G\) has modulus at least one, whereas \(w\le1/2\).
Consequently at \(s>0\),
\[
          |1+s/\zeta|\ge(1+s^2/|\zeta|^2)^{1/2}.
\]
Put \(c_2=\int_0^\infty \log(1+s)\,ds/s^{3/2}\) and
\(c_3=\tfrac12\int_0^\infty\log(1+s^2)\,ds/s^{3/2}\), finite and positive by comparison at zero and infinity.
Since \(L_w(0)=F(0)=1\) and \(1\le L_w(-s)\le G(-s)\),
\[
 \begin{aligned}
    c_2\sum_{r'}(r')^{-1/2}+c_3\sum_\zeta|\zeta|^{-1/2}
       &\le\int_0^\infty\log L_w(-s)\,\frac{ds}{s^{3/2}}\\
       &\le\int_0^\infty\log G(-s)\,\frac{ds}{s^{3/2}}\\
       &\le\int_0^\infty\log F(-s)\,\frac{ds}{s^{3/2}}+O(1)
        =c_2\sum_r r^{-1/2}+O(1).
 \end{aligned}                                                       \tag{11}
\]
The root contributions here follow by factoring the polynomials and scaling the integrals by the corresponding root modulus.

For the last inequality, on \((0,1)\) use \(\log G(-s)\le Ts\) and \(F(-s)\ge1\).
On \(1\le s\le S\), (8) gives \(F(-s)\ge(\lambda/2)G(-s)\), with \(\lambda\) bounded away from zero.
For \(s\ge S\),
\[
                \log G(-s)\le\log G(-S)+n\log(s/S).
\]
By (7), \(G(-S)\le1+\sum_{l=1}^n(CS/l^2)^l\le\exp(O(n))\).
Indeed \(l\log^+(CS/l^2)\ll\sqrt S\) by boundedness of \(x\log(1/x)\) on \(0<x\le1\).
This gives a tail \(O(n/\sqrt S)=O(1)\).
Together with the real-root comparison, (11) proves (10).

<a id="height"></a>
## From the intermediate roots to the original joint height

For \(0\le w\le w_0\),
\[
          (1+z)^{2n} L_w(y(z))=\frac{K_2(z)+w K_0(z)}{1+w}.
\]
A real root \(r'\) contributes the kernel factor \((1+z)^2-z/r'\), since \(r'\ge1/4\).
The missing degrees contribute powers of \((1+z)^2\).
For a nonreal root \(\zeta\), the two roots of the corresponding quadratic have product one.
At a root of modulus \(R\ge1\),
\[
             \frac{(R-1)^2}{R}\le\frac{|1+z|^2}{R}=\frac1{|\zeta|}.
\]
Since \(\log R\le \sqrt R-1/\sqrt R\), the contribution of the quadratic to the measure is at most \(|\zeta|^{-1/2}\).
By (10),
\[
                    \sup_{0\le w\le w_0} m(K_2+w K_0)\ll1 .          \tag{12}
\]
Average on \(0\le w\le w_0\) and apply the endpoint estimate used for (6).
The log maximum of \(|K_2|\) and \(|K_2+w_0 K_0|\) has integral bounded above by a constant.
For the interchange of integrals the positive part is again bounded for each fixed input and the means are nonnegative by the leading coefficients.
The maximum is at least \((w_0/2)\max(|K_0|,|K_2|)\) by the triangle inequality.
This proves (2).

The phase average of \(m(U+e^{it}V)\) is \(h(U,V)\) for any two nonzero polynomials by the circle mean of a linear polynomial in the phase.
The positive part is bounded on the product of circles, and the pointwise phase mean is integrable since \(\log\max(|U|,|V|)\) has at most integrable logarithmic singularities.
This justifies integration in either order, ignoring any isolated phase giving the zero polynomial.
Apply [de Bruijn and Springer's inequality](../audits/literature/Pri08/readme.md#composition) to \(R\) and \(K_0+e^{it}K_2\), with [the binomial normalization](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels).
The output is \(R+e^{it}B_2\).
Averaging gives \(h(R,B_2)\le m(R)+h(K_0,K_2)\), as required for (3).

<a id="index"></a>
## Separation at a fixed coefficient

We now prove (4).
We may take \(N\) sufficiently large in terms of \(j_0\).
For bounded \(N\) only finitely many monic integer \(P\) of measure at most one occur, since the elementary symmetric coefficients are bounded by \(e\binom{d}{l}\) in degree \(d\) at index \(l\).
Their positive measures are bounded below if there are any.

For a kernel \(K\), write \(w_j(K)=[z^j]K/\binom Nj\) and \(a=w_1(K)=1-T(K)/N\in[-1,1]\).
At each fixed \(j\le j_0\) the uniform estimate
\[
                       w_j(K)=a^j+O_{j_0}((1-a)/N)                  \tag{13}
\]
holds even when \(a\) approaches one.
To see this use its real parameters \(t_i\) and \(T=T(K)\) for this calculation.
Expanding the product gives
\[
       w_j(K)=\sum_{l=0}^j(-1)^l e_l(t)
                  \frac{(j)_l(N-j)_l}{(N)_{2l}} .
\]
For \(l\ge1\) the ratio \((N-j)_l/(N)_{2l}\) equals \(N^{-l}(1+O_{j_0}(1/N))\).
Also \(e_1=T\), and for \(l\ge2\),
\[
             0\le T^l-l!e_l(t)\le
                      \binom l2\sum_i t_i^2\,T^{l-2}
                      \le4\binom l2 T^{l-1},
\]
by retaining only tuples with a repeated index in the difference.
Here a power with exponent zero denotes one.
Since \(T\le2N\), substituting both estimates into the finite sum gives the expansion of \((1-T/N)^j\) up to \(O_{j_0}(T/N^2)\).
This proves (13).

All three outputs have constant one and are real.
Their dependence is therefore affine with real scalars.
Indeed any two are independent and the unique coefficients of the third in their span agree with their conjugates and sum to one.
No kernel producing a different output can have \(a=1\), which would give \(T(K)=0\) and \(K=K_0\).
The two numbers \(a_i=w_1(K_i)\) differ, since the first coefficient is a nonconstant affine coordinate on the line by \(r_1\ne0\).
After interchanging the new entries we have
\[
   a_2<a_1<1,\qquad
   B_1=(1-\lambda)R+\lambda B_2,\qquad
   \lambda=(1-a_1)/(1-a_2)\in(0,1).
\]
In particular \(P\) divides either both new entries or neither.
Since their coefficients of degree one and that of \(R\) are distinct integers,
\[
            \min(1-a_1,a_1-a_2)\ge1/|r_1|.                           \tag{14}
\]

At the occupied even index \(j\) the normalized multipliers obey the same affine relation, so
\[
        \frac{1-w_j(K_1)}{1-a_1}=\frac{1-w_j(K_2)}{1-a_2}.
\]
By (13), the values of \(p_j(a)=1+a+\cdots+a^{j-1}\) at \(a_1,a_2\) differ by \(O_{j_0}(1/N)\).
On \([0,1]\) its derivative is at least one.
For \(-1\le a\le0\), evenness of \(j\) gives
\[
           p_j'(a)=\frac{1-j a^{j-1}+(j-1)a^j}{(1-a)^2}\ge1/4 .
\]
Thus (14) implies \(|r_1|\ge c_0 N\) for some \(0<c_0\le1\) depending only on \(j_0\).

<a id="occupancy"></a>
## An initial interval with no missing coefficients

All roots of \(R\) have modulus at most \(e\) by monicity and \(m(R)=\mu\le1\).
By reciprocity \(R(z)=\prod_i(1-\beta_i z)\) over its roots.
For this paragraph replace \(R(z)\) by \(R(-z)\) if needed to have \(r_1>0\), preserving the occupied positions.
With \(p_i^*=\sum_l\beta_l^i\) for the corresponding list, \(|p_i^*|\le N e^i\).
The logarithmic derivative at zero gives
\[
            j r_j=r_1 r_{j-1}-\sum_{i=2}^j p_i^* r_{j-i}.
\]
Choose \(0<\alpha\le1/2\) depending only on \(c_0\) so small that
\(\sum_{i\ge2}e^i(2\alpha/c_0)^{i-1}\le c_0/2\).
Then for every \(1\le j\le\lfloor\alpha N\rfloor\) we have
\[
                   r_j\ge\frac{c_0N}{2j}r_{j-1}>0.
\]
At \(j=1\) this holds by the choice of \(c_0\).
At later indices the earlier bounds give
\(r_{j-i}\le(2\alpha/c_0)^{i-1}r_{j-1}\) for \(2\le i\le j\).
Substitution proves the induction.
Thus for the original \(R\) the full initial interval is occupied.

Set \(k=\lfloor\alpha N\rfloor\).
Then \(\alpha n\le k\le n\) for all sufficiently large \(N\).
At every index through \(k\) division by the occupied coefficient and multiplication by the binomial coefficient give the kernel congruence in (1).
Moreover
\[
          \min(\lambda,1-\lambda)T(K_2)
               =N\min(1-a_1,a_1-a_2)\ge N/|r_1|\ge e^{-1}.
\]
Therefore (3) gives \(h(R,B_2)\ll_{j_0}1\).
Apply the [pole estimate C147 v304, (2)](Yin_C_G0147_v304.md#models) to \(B_2/R\) using the identity change of rows.
The two inputs are nonzero integer polynomials, the quotient is nonconstant and the denominator has measure at most one.
Since \(P\nmid B_2\), the simple nontorsion poles are exactly the roots of \(P\), including no roots from the cyclotomic padding.
Irreducibility and positive measure ensure simplicity and exclude torsion in \(P\).
The polynomial of that pole class is \(P\).
Consequently \(\mu\gg\exp(-24 h(R,B_2))\gg_{j_0}1\), proving (4).

<a id="limits"></a>
## Missing early indices

The argument for (4) uses integrality at the first coefficient and a second occupied index where \(p_j\) separates the first multipliers uniformly.
At an odd index this last argument can fail.
For \(j=3\), \(p_3(a)=1+a+a^2\) even has equal values at \(-1\) and \(0\).
Neither an arbitrary padding with \(r_1=0\) nor a first positive occupied even index tending to infinity is ruled out by (4).
The joint estimate in (2) requires the coefficient congruence for a full initial interval and the separation condition, and does not by itself produce integral outputs.

## Assessment history

### Decision initial-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:09 |
| status | proved |
| reason | I adopt (1) through (14) with the stated hypotheses and limitations after R2850. I checked the intervals of critical values after differentiation, the sign of the real-root comparison, the tail beyond a constant times the square of the degree, and separation at the fixed even index. The theorem requires either the stated congruence and separation or the additional arithmetic hypotheses in (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v1](#statement) | Joint height from a proportional prefix of the kernel relation and a uniform gap under integrality and occupation at one and a fixed even index. |
| argument | [Integer outputs](#integer) | Dimensions, padding and the surviving factor. |
| argument | [Trace variable](#reduction) | Differentiated kernels and real levels. |
| argument | [Initial estimate](#compressed) | Poisson control and the separation parameter. |
| argument | [Coefficients](#coefficients) | Elementary symmetric functions and the interval of approximation. |
| argument | [Real roots](#levels) | Counting the roots at another level, including shared endpoints. |
| argument | [Nonreal roots](#complex) | Negative-axis integral and the tail. |
| argument | [Joint height](#height) | Recovering the full degree and composing with the input. |
| argument | [Even index](#index) | Separation and the normalized first multiplier. |
| argument | [Initial support](#occupancy) | Newton induction and pole bound. |
| argument | [Scope](#limits) | Restrictions on the first two indices and the congruence. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Kernel definition and coefficient normalization. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#poisson) | Poisson extension for roots on the circle. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Gap for the surviving nontorsion pole class. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md#composition) | Theorem 1.1 at printed p. 256. |
| dependency | [L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Earlier inspection and coefficient convention. |
| review | [R2850](../audits/reviews/Yin_R_G2850_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-initial-coefficients)
