---
author: Yin
---

# Nearest integers for the nonnegative real completion at a monomial remainder

<a id="origin"></a>
## Rounding the particular product of kernels

On 1 January 2027 UTC I investigated the real construction of [C1025 v6](Yin_C_G1025_v6.md#peaks) for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#completion) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The earlier obstruction for a cell of integer choices uses a different real polynomial, from partial fractions.
Here I use the nonnegative construction itself.
The change of the distribution of its coefficients at a critical value gives an obstruction in the interior of the interval.

<a id="statement"></a>
## The coefficient constraint and the determinant

Use the [degree ten polynomial](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum) and prime substitutions of [C1025 v6](Yin_C_G1025_v6.md#roots),
\[
 \begin{split}
 P_0(t)&=t^{10}+t^9-t^7-t^6-t^5-t^4-t^3+t+1,\\
 P(X)&=P_0(X^p),\qquad d=10p,\qquad \ell=d^5,\quad s=\ell/2,\quad
 g=d/2,\quad u=s-g,\qquad N=2\ell+d .
 \end{split}
\]
Let \(p\) tend to infinity through sufficiently large primes.
Thus \(P\) is monic irreducible reciprocal with \(0<\mu=m(P)=m(P_0)<1\).
Use natural logarithms and the [circle normalization and root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope), including the leading coefficient.
For each root \(\gamma=r\omega\) of \(P\), \(r>0,\ |\omega|=1\), set
\[
 \begin{gathered}
 M=\lfloor d^3/(100\log d)\rfloor,\qquad b=\lceil 10d\log d\rceil,\qquad
 A_M(z)=M^{-1}\sum_{j=0}^{M-1}z^j,\\
 K_\gamma(X)=
  \left(\frac{A_M(X/\omega)A_M(\omega/X)}{A_M(r)A_M(r^{-1})}\right)^b,
 \qquad
 V=1-\prod_\gamma(1-K_\gamma),\\
 Y_{\mathbb R}=X^s V=X^s+P J_{\mathbb R}.
 \end{gathered}                                                      \tag{1}
\]
Here \(J_{\mathbb R}\) is the real polynomial of degree at most \(2u\) in that construction.
For a polynomial \(J_*\) of degree at most \(2u\) with algebraic integer coefficients in any number field put \(Y_*=X^s+P J_*\).
Allow the field, its degree and the coefficients to vary freely, and take every complex embedding \(\sigma\) of the coefficient field.
Assume
\[
     \max_{\sigma,\,0\le j\le2u}
        \left|\,[X^j]J_*^\sigma-[X^j]J_{\mathbb R}\,\right|
                                              \le\tfrac12+o(1).      \tag{2}
\]
In particular one can round each real coefficient to a nearest integer, making arbitrary choices at ties.
No reflection symmetry is required on the choices.

With \(\nu\) probability arclength write
\[
 \begin{gathered}
 T(Y_*,P)=\mathbb E_\sigma\int_{\mathbb T}
                  \log\max(|Y_*^\sigma|,|P|)\,d\nu,\\
 c_j^\sigma=[X^j]\, (Y_*^\sigma/P)\quad(j\ge0),\qquad c_j^\sigma=0\quad(j<0),\\
 A_N^\sigma=(c^\sigma_{i-j})_{0\le i,j<N},\qquad
 Q_N(Y_*,P)=\tfrac12\mathbb E_\sigma\log\det(I+(A_N^\sigma)^* A_N^\sigma).
 \end{gathered}
\]
Use the formal series at zero and the conjugate transpose.
Then
\[
           \boxed{\quad T(Y_*,P)\longrightarrow\infty,\qquad
                  Q_N(Y_*,P)/\ell\longrightarrow\infty .\quad}        \tag{3}
\]
The real lifts in (1) have bounded normalized determinant by [C1025 v6, (2)](Yin_C_G1025_v6.md#statement).
The integral solution \(J_*=0\) without the restriction (2) also has bounded normalized determinant, by [C904 v343, (3)](Yin_C_G0904_v343.md#statement) since \(\int\log\max(1,|P|)\,d\nu=\int\log\max(1,|P_0|)\,d\nu\).
In particular (3) concerns the accuracy of this rounding procedure on a family of fixed positive measure.

<a id="reduction"></a>
## Returning to the original variable

An algebraic integer with all conjugates within \(0.55\) of a real number \(x\) must be a rational integer.
Indeed take an integer \(m\) nearest to \(x\).
When \(|x-m|<0.44\), all differences from \(m\) have modulus less than one, so the integer norm of the difference vanishes.
Otherwise let \(m_0,m_0+1\) be the two bounding integers of \(x\).
All conjugates lie within \(0.61\) of their midpoint.
The product of the two differences from these integers has modulus at most \(0.61^2+1/4<1\) at all embeddings.
Again its norm vanishes.
Thus (2) forces rational integers on a tail, in particular zero wherever the prescribed real coefficient is zero.

Write \(t=X^p\), \(n=u/p\) and
\[
             H(t)=\frac{t^5}{P_0(t)},\qquad S=\frac{M\sqrt b}p.
\]
The rotations \(X\mapsto\xi X,\ \xi^p=1\) permute the factors in (1), so \(V(X)=v(t)\).
We have
\[
       J_{\mathbb R}=-X^u G(t),\qquad G(t)=H(t)(1-v(t))
                                 =\sum_{j=-n}^n g_j t^j .
\]
This follows from \(X^g=t^5\) and polynomial divisibility in (1).
The coefficients \(g_j\) are real with \(g_{-j}=g_j\), by reality and inversion on the circle.
Then \(J_*=-X^u D(t)\) with \(D(t)=\sum_{j=-n}^n d_j t^j\) integral and \(|d_j-g_j|\le1/2+o(1)\) uniformly.
In fact no exponent outside the indicated residue class can occur.

On the unit circle \(|Y_*/P|=|H(t)-D(t)|\).
Since \(t=X^p\) preserves the circle measure and \(\int\log^+|H|\,d\nu<\infty\), we have
\[
        T(D,1)=\int\log^+|D|\,d\nu
          \le\log 2+\int\log^+|H|\,d\nu+T(Y_*,P)-\mu .                \tag{4}
\]
Here \(\log^+ y=\log\max(1,y)\) for \(y\ge0\).
Also \(Q_N(Y_*,P)/\ell\ge T(Y_*,P)\) by [C904 v343, (3)](Yin_C_G0904_v343.md#statement), since \(Y_*\) has degree at most \(\ell\), takes the values of \(X^s\) on the denominator roots, and has resultant of modulus one there.
It suffices to show \(T(D,1)\to\infty\).

<a id="residues"></a>
## Four neutral pairs

Write
\[
 P_0(t)=t^5 f(t+t^{-1}),\qquad f(x)=x^5+x^4-5x^3-5x^2+4x+3 .
\]
Use the [five isolations of C1025 v6](Yin_C_G1025_v6.md#roots) with increasing roots \(x_i\) of \(f\).
Their intervals are \((m_i/1000,(m_i+1)/1000)\) for
\[
             (m_1,\ldots,m_5)=(-1887,-1469,-585,913,2026).
\]
Write \(x_i=2\cos\theta_i\), \(0<\theta_i<\pi\), for the first four, and use
\[
 \Theta=\{\theta_i,-\theta_i:1\le i\le4\},\qquad
 h_{\pm\theta_i}=\mp\frac1{2\sin\theta_i f'(x_i)},\qquad
 A_i=|h_{\theta_i}|,\qquad A=\sum_{i=1}^4 A_i .
\]
We will use the strict bounds
\[
    .250<A_1<.255,\quad .238<A_2<.241,\quad
    .115<A_3<.117,\quad .050<A_4<.051 .                              \tag{5}
\]
Indeed \(A_i^{-2}=(4-x_i^2)\prod_{j\ne i}(x_i-x_j)^2\).
For a direct rational check, with \(D_{ij}=|m_i-m_j|\), lower and upper bounds for this last expression are respectively
\[
 \frac{(4000000-\max(m_i^2,(m_i+1)^2))\prod_{j\ne i}(D_{ij}-1)^2}{10^{30}},
 \qquad
 \frac{(4000000-\min(m_i^2,(m_i+1)^2))\prod_{j\ne i}(D_{ij}+1)^2}{10^{30}} .
\]
Insertion between the inverse squares of the two proposed endpoints gives (5).
In particular \(A_4\) is the unique minimum, \(A<1\) and \(A-2A_4>1/2\).

Since \(H(e^{ix})=1/f(2\cos x)\), the coefficient of \((x-\theta)^{-1}\) at \(\theta\in\Theta\) is \(h_\theta\).
The periodic function
\[
    H(e^{ix})-\sum_{\theta\in\Theta}\frac{h_\theta}{2}
                                      \cot((x-\theta)/2)
\]
extends smoothly to the whole circle by cancellation of the simple poles.
Its Fourier coefficients are \(O(1/|j|)\) for \(j\ne0\) by integration by parts.
Finally put
\[
              F_j=-\sum_{i=1}^4 h_{\theta_i}\sin(j\theta_i).
\]
The sequence of four phases \((j\theta_1,\ldots,j\theta_4)\) is uniformly distributed modulo \(2\pi\) in the four-dimensional torus.
Indeed if a product of the corresponding powers of \(e^{i\theta_i}\) is torsion, send any one selected root by a splitting field automorphism to the positive exterior root of \(P_0\).
All other selected roots stay on the circle since their inverses were not selected.
Taking moduli forces the corresponding exponent to vanish, as in [C345 v674](Yin_C_G0345_v674.md#discrepancy).
Every nontrivial character average thus tends to zero by the finite geometric series.
The extension to continuous tests follows by [Fejér approximation](../audits/literature/Tao10/Yin_U001.md#fejer-rate).

<a id="kernels"></a>
## A limit at the scale of a single peak

For \(-\pi\le x\le\pi\) write
\[
                K(x)=|A_M(e^{ix/p})|^{2b}.
\]
It is even and is extended periodically.
For a fixed direction \(\theta\in\Theta\), the \(p\) factors above \(e^{i\theta}\) in (1), at \(t=e^{iy}\), include \(1-K(x)\), where \(x\) represents \(y-\theta\) in this interval.
Indeed choose the nearest direction of a \(p\)-th root.
All other directions are at circular distance at least \(\pi/p\) in the \(X\) variable, including the other choice at a tie.
Their kernels are at most \((p/M)^{2b}\), using
\[
           |A_M(e^{ix})|\le\min(1,\pi/(M|x|))
                           \qquad (0<|x|\le\pi).
\]
The factors from the two nonunit moduli have kernels bounded by \((M^2 e^{-(M-1)\mu/p})^b\).
For this use the extreme terms in the two sums in the denominator of (1) and the upper bound one for the numerator.
These estimates apply uniformly on the circle.

Choose a fixed small arc about each \(\theta\), centered there, of the same radius and with pairwise disjoint closures.
On the arc about \(\theta\) all other direction groups have kernels at most \((C p/M)^{2b}\), with fixed \(C\).
Off all those arcs this holds for all neutral groups.
Every kernel is between zero and one on the circle.
Consequently on the arc about \(\theta\)
\[
        1-v(e^{iy})=(1-K(y-\theta))(1+O(\varepsilon_p)),
\]
and off the arcs \(1-v=1+O(\varepsilon_p)\), with \(\varepsilon_p\) tending to zero faster than any power of \(d^{-1}\).
Here and below the argument of a periodic function can be taken modulo \(2\pi\).

We record precise approximations for \(K\):
\[
 \begin{split}
   &\int_{-\pi}^\pi K(x)\,dx=o(1),\qquad
     1-K(x)\ll\min(1,S^2x^2),\\
   &\int_{-\pi}^{\pi}
          |K(x)-\exp(-S^2x^2/12)|\,\frac{dx}{|x|}=o(1).
 \end{split}                                                         \tag{6}
\]
For the quadratic bound, expand
\[
 1-|A_M(e^{ix/p})|^2
       =M^{-2}\sum_{a,c=0}^{M-1}(1-\cos((a-c)x/p))
\]
and use \(1-y^b\le b(1-y)\) for \(0\le y\le1\).
For \(|x|\le p/M\), \(1-\cos t\ge t^2/4\) for the occurring arguments and the mean of \((a-c)^2\) is \((M^2-1)/6\).
Hence \(K(x)\le e^{-c_0 S^2 x^2}\) there for a fixed \(c_0>0\) on a tail.
For \(p/M\le|x|\le 2\pi p/M\) use the geometric sum formula.
With \(v_0=M|x|/p\) the modulus before taking the power \(2b\) tends uniformly to \(|\sin(v_0/2)/(v_0/2)|\) on \([1,2\pi]\), whose maximum is less than one.
For larger \(|x|\) the elementary bound above is at most \(1/2\) before taking the power.

These bounds give the first integral and an \(o(1)\) contribution to the last integral outside \(|x|\le p/M\), since \(\log(M/p)=O(\log d)\) and \(S p/M=\sqrt b\).
For fixed \(v_1=Sx\), expansion of the cosine with the fourth order remainder gives
\[
           |A_M(e^{ix/p})|^2
           =1-\frac{(1-M^{-2})v_1^2}{12b}+O(v_1^4/b^2).
\]
Thus \(K(v_1/S)\to e^{-v_1^2/12}\) uniformly on bounded \(v_1\) intervals.
Near zero the difference divided by \(|v_1|\) is \(O(|v_1|)\) by the quadratic bound.
For \(|v_1|\ge1\) and \(|v_1|\le\sqrt b\) the Gaussian bounds give uniformly integrable tails with the same divisor.
This proves (6).

<a id="coefficients"></a>
## A common multiplier of the four oscillations

Use the [Fourier convention](../audits/literature/Sha23/readme.md#fourier-scope) with factor \(e^{-ijx}\) in the integral.
The estimates in (6) allow us to replace \(G(e^{iy})\), with error tending to zero in the integral of the absolute value, by
\[
           H(e^{iy})-\sum_{\theta\in\Theta}
               \frac{h_\theta}{2}\cot((y-\theta)/2)\,
                        e^{-S^2 x_\theta^2/12},                     \tag{7}
\]
where \(x_\theta\) is the representative of \(y-\theta\) in \([-\pi,\pi]\).
Indeed on the arc about \(\theta\) the error from the other kernel factors is \(O(\varepsilon_p(1+\log S))\) in that integral by
\[
              |H(e^{iy})|(1-K(x_\theta))
                           \ll\min(1,S^2 x_\theta^2)/|x_\theta|.
\]
The bounded part of \(H\) there contributes \(o(1)\) after multiplication by \(K\).
The remaining singular term is handled by the last integral in (6).
Off that arc the corresponding Gaussian correction is uniformly small.
This proves the assertion and also shows that (7) is integrable once the displayed singularities are combined.

For \(j>0\) the symmetric principal value coefficient of \(\frac12\cot(x/2)\) is \(-i/2\), by oddness of the real integrand against the cosine and
\[
          \sin(jx)\cot(x/2)=1+2\sum_{k=1}^{j-1}\cos(kx)+\cos(jx).
\]
In each Gaussian term replacing \(\frac12\cot(x/2)\) by \(1/x\) costs \(O(S^{-2})\) in the integral norm, since the difference is \(O(|x|)\) on this interval.
Changing variables to \(w=Sx\) and extending the Gaussian integral to infinity with a uniform \(o(1)\) error now gives
\[
 \begin{split}
      g_j&=F_j E(j/S)+O(1/j)+o(1)\qquad(j\ge1),\\
      E(t)&=1-\frac2\pi\int_0^\infty e^{-w^2/12}\frac{\sin(tw)}w\,dw .
 \end{split}                                                         \tag{8}
\]
The \(o(1)\) is uniform in \(j\), since the comparison of the functions was in integral norm and the Gaussian tails have integrable absolute values away from zero.
In the first term the two opposite poles combine as
\((-i/2)h_{\theta_i}(e^{-ij\theta_i}-e^{ij\theta_i})=-h_{\theta_i}\sin(j\theta_i)\).
The term \(O(1/j)\) comes from the fixed smooth function after removing the cotangents.
The coefficient \(g_0\) is uniformly bounded as well, since those cotangents and their Gaussian versions have zero symmetric principal value means.

The function \(E\) decreases smoothly from one to zero on \(t\ge0\), with \(E'(t)<0\).
For a verification, differentiate under the integral using the integrable Gaussian bound.
Writing \(C(t)=\int_0^\infty e^{-w^2/12}\cos(tw)\,dw\), integration by parts gives \(C'=-6t C\).
Thus \(E'(t)=-(2/\pi)C(0)e^{-3t^2}\).
Here \(C(0)=\sqrt{3\pi}\), and \(\int_0^\infty e^{-3t^2}\,dt=\sqrt\pi/(2\sqrt3)\).
Both follow from the square of the integral of \(e^{-x^2}\) on the positive half line by integrating \(e^{-x^2-y^2}\) in the first quadrant in polar coordinates.
This also gives the limit zero.

It follows from (2) and (8) that the \(|d_j|\) are bounded by one fixed constant and that for some fixed \(C_0\),
\[
                 d_j=0\qquad (|j|>C_0 S)                             \tag{9}
\]
on a tail.
For this take \(A E(C_0)<1/4\) and use the evenness of \(g_j\).
Extend the coefficient lists by zero outside \([-n,n]\).
Here \(S\to\infty\) and \(n/S\to\infty\) by the displayed choices in (1).

<a id="profile"></a>
## A limit of the rounded coefficients

Let \(\Theta_i\) be independent angles uniformly distributed modulo \(2\pi\), and set
\[
            Z=\sum_{i=1}^4 A_i\cos\Theta_i,\qquad
            \Phi(t)=\mathbb E\big[\,|Z|\,
                  {\bf1}_{\,|Z|E(t)>1/2}\,\big]\quad(t\ge0).
\]
The distribution of \(Z\) has no atoms by fixing three of the angles and varying the fourth.
It is the distribution of \(-\sum_i h_{\theta_i}\sin\Theta_i\) by translation of the phases.
Thus \(\Phi\) is continuous and vanishes for sufficiently large \(t\).
For every continuous compactly supported function \(\varphi\),
\[
         \frac1S\sum_{j\in\mathbb Z} d_j F_j\varphi(j/S)
             \ \longrightarrow\
       \int_{\mathbb R}\operatorname{sgn}(t)\Phi(|t|)\varphi(t)\,dt.   \tag{10}
\]
For \(j>0\) this follows by combining (8) and the uniform distribution of the four phases with Riemann sums in \(j/S\).
Explicitly, on each fixed positive interval of rescaled positions the phase averages converge to the uniform mean by subtraction of two prefix sums.
Approximation by finitely many intervals gives the joint convergence for continuous functions of position and phases.
Since \(|Z|\le A<1\), rounding \(E(t)Z\) to its nearest integer gives zero or its sign away from \(|Z|E(t)=1/2\).
A closed band of width \(\eta>0\) about that level can be majorized by a continuous function supported in the band of width \(2\eta\).
Its limiting contribution tends to zero as \(\eta\downarrow0\), since at every position the level has phase measure zero, using [integration over the product](../audits/literature/Tao11/Yin_U001.md#fubini).
Outside the band (2) forces exactly the indicated rounding for large \(p\) on every interval bounded away from zero.
An interval of length \(\eta\) at zero costs \(O(\eta)+o(1)\) by uniform boundedness.
This proves (10) on the positive half line, including all choices at ties.
For negative indices \(g_{-j}=g_j\) and \(F_{-j}=-F_j\).
The same band argument works independently of any symmetry in the rounding and gives the stated sign.

<a id="threshold"></a>
## An unbounded derivative within the limiting density

Set \(r_i=2A_i,\ r_*=r_4\), and put \(W=A-Z\).
The four independent variables \(W_i=A_i(1-\cos\Theta_i)\) sum to \(W\) and have densities
\[
          \frac1{\pi\sqrt{w(r_i-w)}}\qquad (0<w<r_i)
\]
by changing variables on the two half circles.
For \(0<v<r_*\), the density \(D_0(v)\) of their sum is
\[
       D_0(v)=\frac{v}{\pi^4}
        \int_{\mathcal S}
               \prod_{i=1}^4 \frac{1}{\sqrt{y_i(r_i-vy_i)}}
                                \,dy_1\,dy_2\,dy_3,                  \tag{11}
\]
where \(\mathcal S=\{y_1,y_2,y_3>0,\ y_1+y_2+y_3<1\}\) and \(y_4=1-y_1-y_2-y_3\).
Indeed in the joint density take \(v=\sum w_i\) and \(w_j=vy_j\) for \(j=1,2,3\) with Jacobian \(v^3\).
All upper bounds \(w_i<r_i\) then hold.
The formula follows by integrating the other variables.
On compact subintervals the integral can be differentiated any fixed number of times since the remaining singularities are bounded by a constant times \(\prod y_i^{-1/2}\).
This last function is integrable, for instance by covering the simplex with the four regions where one coordinate is at least \(1/4\) and integrating the other three coordinates.
The same estimates justify differentiation by uniform bounds on the next derivative on each compact subinterval.

The density remains bounded as \(v\uparrow r_*\), but its derivative tends to positive infinity.
To verify both statements it suffices to treat the region
\(0<w=y_1+y_2+y_3<1/2\) with \(r_*/2<v<r_*\).
On the complement \(y_4\le1/2\), and the other three \(r_i\) are strictly larger than \(r_*\).
On the specified region \(y_4=1-w\) and \(r_*-vy_4=r_*-v+vw\).
Put \(y_j=w z_j\) for \(1\le j\le3\), \(\sum z_j=1\).
The Jacobian for \(w,z_1,z_2\) is \(w^2\), so the first three factors \(y_j^{-1/2}\) with this Jacobian contribute \(w^{1/2}\prod_{j\le3}z_j^{-1/2}\).
The last product has a finite positive integral on the triangle by the same covering argument.
The fourth denominator thus gives a bounded contribution to (11), since \(w^{1/2}/(r_*-v+vw)^{1/2}\) is bounded.
On differentiating the fourth factor, all derivative contributions in (11) are nonnegative, and this one gives a lower bound by a fixed positive multiple of
\[
              \int_0^{1/2}\frac{w^{1/2}}{(r_*-v+vw)^{3/2}}\,dw .
\]
On \(r_*-v\le w\le1/2\) the integrand is bounded below by a positive constant times \(1/w\).
This proves the two statements.

Put \(a(t)=A-1/(2E(t))\).
By (5) and (8) there are \(0<t_0<t_1\) with \(a(t_0)=r_*\) and \(a(t_1)=0\).
On \(t_0<t<t_1\), symmetry of \(Z\) and (11) give
\[
            \Phi(t)=2\int_0^{a(t)}(A-v)D_0(v)\,dv .
\]
This is smooth on that open interval.
Its second derivative is
\[
 2\big((A-a)D_0'(a)-D_0(a)\big)(a')^2
                         +2(A-a)D_0(a)a'',
             \qquad a=a(t).
\]
Here \(a'(t_0)\ne0\) and \(A-r_*>1/2\).
Consequently \(\Phi''(t)\to+\infty\) as \(t\downarrow t_0\) from within the interval.

<a id="conclusion"></a>
## Obstruction for this particular lift

The limit in (10) is nonzero, so \(D\) is nonzero on a tail.
Its coefficients are bounded and its support satisfies (9).
The real numbers \(F_j\) are a fixed linear combination of eight complex phases raised to the \(j\)-th power.
Thus (10) has exactly the form of [C1025 v7, (2)](Yin_C_G1025_v7.md#statement).
Its limiting function is bounded, compactly supported and continuous apart from a possible jump at zero.
The unbounded second derivative just proved contradicts the conclusion of that result on any subsequence with \(T(D,1)\) bounded.
This proves (3) by (4).

The class in (2) permits a vanishing enlargement of the nearest integer radius at every embedding.
The result provides no obstruction to all integer representatives of this monomial remainder, nor does the fixed positive measure of the dilated inputs test an actual shrinking sequence.
To turn the real construction in (1) into a method on arbitrary inputs one would still need a mechanism selecting an integral correction with small logarithmic cost, even if its coefficients are far from those chosen over the reals.

## Assessment history

### Decision nearest-rounding-of-the-positive-lift

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:18 |
| status | proved |
| reason | I accept (3) after R3286 and R3287. I checked the two premises that remained conditional in both reports against the accepted C1025 v6. The root data and the nonnegative polynomial in (1) are exactly those proved there. The all-embedding radius forces ordinary integer coefficients. The threshold of the Gaussian profile yields a one-sided singularity inconsistent with the regularity in C1025 v7. The result uses one fixed measure family and does not obstruct the unrestricted choices for the monomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v8](#statement) | Divergence of both costs on the nonnegative construction under (2) along prime substitutions. |
| argument | [Integral coefficients](#reduction) | Small conjugate intervals and reduction to one variable of smaller degree. |
| argument | [Neutral poles](#residues) | Separation and the four phases for the leading terms. |
| argument | [Kernel estimates](#kernels) | Uniform approximation including products and the exterior and interior roots. |
| argument | [Quotient entries](#coefficients) | Limit on the chosen scale and an absolute sum bound. |
| argument | [Averaging phases](#profile) | Limit for the rounded and modulated coefficients. |
| argument | [Critical value](#threshold) | Nonregularity at the interior endpoint of the level sets. |
| argument | [Height](#conclusion) | Contradiction with finite piecewise regularity and transfer to the determinant. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#statement) | Real cost and notation on the prime substitutions. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#peaks) | Exact nonnegative construction. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#roots) | Irreducibility and root data. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#statement) | Determinant comparisons for integral lifts. |
| dependency | [C345 v674](Yin_C_G0345_v674.md#discrepancy) | Independence of Salem phases. |
| dependency | [C1025 v7](Yin_C_G1025_v7.md#statement) | Necessary regularity of coefficient limits. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure convention. |
| dependency | [../audits/literature/McM02/Yin_U002.md](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum) | Coefficients of the fixed degree ten input. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative approximation only. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Full circle convention. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Nonnegative product integration. |
| review | [R3286](../audits/reviews/Yin_R_G3286_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3287](../audits/reviews/Yin_R_G3287_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-nearest-rounding-of-the-positive-lift)
