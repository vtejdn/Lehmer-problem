---
author: Yin
---

# Heights of rational traces of subset polynomials when one conjugate has largest modulus

<a id="origin"></a>
## Agreement at zero after summing over conjugates

On 30 December 2026 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed it in a subsequent proof assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [trace question in C998 v1](Yin_C_G0998_v1.md#trace), discussed in [R2845](../audits/reviews/Yin_R_G2845_v1.md#boundary-and-trace), asks whether the logarithm of the largest coefficient modulus grows at least linearly with the degree after dividing the sum over conjugates by its content.
Every automorphism over the rationals fixes this sum.
Here a separated root controls the last coefficient, and a comparison with the first nonzero coefficient accounts for all common divisors.
At the midpoint the proof transfers a long string of vanishing coefficients back to the original integer polynomial.
A quantitative use of the [resultant and Taylor estimates in C993 v2](Yin_C_G0993_v2.md#transfer) then compares the output height with the normalized Gram determinant.

<a id="statement"></a>
## A lower bound through half the degree

Use natural logarithms, \(\log^+t=\log\max(1,t)\) for \(t\ge0\), and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b\prod_i(z-\gamma_i)\right)=\log|b|+\sum_i\log^+|\gamma_i|
 \qquad(b\ne0)
\]
with multiplicities.
Let \(P\) run through monic irreducible reciprocal integer polynomials of degree \(d\) with \(P(0)=1\) and \(0<\mu=m(P)\to0\).
Suppose \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for one root \(\alpha\) and all integers \(n\ge1\).
These hypotheses hold eventually on shrinking sequences of [strict degree records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
Bounded degree and bounded measure would bound all integer coefficients by the root product, so \(d\to\infty\).
Inversion pairs the roots without fixed points, giving even \(d\) and
\[
 P(z)=\sum_{j=0}^d p_j z^j=\prod_{i=1}^d(1-\alpha_i z),
 \qquad P(\alpha_i)=0 .
\]

Assume in addition that a unique root \(\alpha_*\) has largest modulus.
Put
\[
 \begin{aligned}
 s&=\log|\alpha_*|,\qquad
 \Delta=s-\max_{i\ne *}\log^+|\alpha_i|,\qquad 0<\Delta\le s\le\mu,\\
 \Lambda&=\log(2d),\qquad B=\sqrt d\,\Lambda,\qquad
 A=\frac{d\Delta s^2}{\log(2/s)} .
 \end{aligned}
\]
The separation hypothesis is
\[
                              A/B\longrightarrow\infty .           \tag{H}
\]
We work on sufficiently late inputs, so \(0<s\le1/2\).

Fix \(0<\eta\le1/2\) and \(C_0\ge1\).
Allow any integer \(\eta d\le k\le d/2\) and set \(L=d-k,\ N=\binom dk\).
Use the [subset polynomial of C998 v1, (1)](Yin_C_G0998_v1.md#statement) and its ordinary trace
\[
 F_x(z)=[v^k]\left((1+v)^dP\left(\frac{z+xv}{1+v}\right)\right),
 \qquad W_k=\sum_{i=1}^d F_{\alpha_i}.
\]
We also consider quadratures \(W=\sum_i u_i F_{\alpha_i}\) with complex weights satisfying
\[
 \begin{aligned}
 &T_t^u=\sum_i u_i\alpha_i^t\in\mathbb Q\quad(0\le t\le k),
       \qquad T_0^u=1,\qquad u_*\ne0,\\
 &\log^+\left(\sum_i|u_i|\right)+\log^+(1/|u_*|)\le C_0 B .
 \end{aligned}                                                       \tag{Q}
\]
The weights may vary with \(P,k\).
Only the indicated moments enter the coefficients, so \(W\in\mathbb Q[z]\).
Taking \(u_i=1/d\) gives \(W=W_k/d\).
Another choice is \(u_i=\alpha_i^a/T_a\) with integers \(a\ge0\), \(T_j=\sum_i\alpha_i^j\), \(T_a\ne0\) and \(a\mu=O(B)\).
Indeed \(T_0=d\) and every \(T_j\) for \(j>0\) is an integer by expanding \(-zP'(z)/P(z)\) at zero.
Here \(T_t^u=T_{a+t}/T_a\), \(\sum_i|u_i|\le d e^{as}\) and \(|u_*|\ge1/d\), giving (Q) for some fixed \(C_0\).

For a nonzero polynomial \(Z\) over a number field \(K\), let \(\|Z\|_v\) be the largest coefficient modulus at \(v\).
Use absolute values extending those on \(\mathbb Q\) with weights \(w_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) for \(v\mid v_0\), as in [BGH21 v5, §2](../audits/literature/BGH21/Yin_U001.md#normalization).
With the uniform mean over all embeddings \(K\hookrightarrow\mathbb C\), including both members of each complex pair, write
\[
 \begin{aligned}
 h_{\rm coeff}(Z)&=\sum_v w_v\log\|Z\|_v,\\
 \mathfrak m_f(Z)&=\sum_{v\nmid\infty}w_v\log\|Z\|_v,\qquad
 \mathfrak m(Z)=\mathbb E_\sigma m(Z^\sigma)+\mathfrak m_f(Z).
 \end{aligned}
\]
These are the [projective coefficient height of C904 v279](Yin_C_G0904_v279.md#statement) and the [absolute Mahler height of C904 v285, (1)](Yin_C_G0904_v285.md#statement) in the conventions of [C998 v1, (2)](Yin_C_G0998_v1.md#statement).
The two global heights \(h_{\rm coeff}\) and \(\mathfrak m\) are invariant under extending \(K\) and multiplying by a nonzero algebraic scalar or a monomial, by the local degree count and the product formula.

Under (H) every such \(W\) has degree \(L\) and satisfies
\[
 \boxed{\quad h_{\rm coeff}(W)\gg_\eta A .\quad}                       \tag{1}
\]
We also have
\[
 h_{\rm coeff}(W)\ge \frac{\eta s}{4}(d/2-k)-O_{\eta,C_0}(B).          \tag{2}
\]
In particular, for the positive gcd \(g_k\) of the coefficients of the integral trace,
\[
 h_{\rm coeff}(W_k)=\log\frac{\max_j|[z^j]W_k|}{g_k}\gg_\eta A .
\]
For every \(\lambda\in\overline{\mathbb Q}^{\times}\) put \(Q=P+\lambda z^kW\).
Then \(Q\ne P,\ Q(0)=1,\ \deg Q\le d,\ z^k\mid Q-P\), and
\[
 \boxed{\quad 1+\mathfrak m(Q)\gg_\eta \frac{A^2}{d\Lambda} .\quad}     \tag{3}
\]
All bounds are uniform over the indicated \(k\), weights and scalars, including \(k=d/2\).
The starting point can depend on \(\eta,C_0\) and the input sequence.
The lower constants in (1) and (3) depend only on \(\eta\).
Rescaling \(\lambda\) gives (3) with \(W_k\) in place of \(W\).

Let \(D_{2d}(P)\) be the Gram determinant of the \(d\) coefficient columns of \(z^jP\), \(0\le j<d\), in length \(2d\).
For these inputs [C933 v186, (1)](Yin_C_G0933_v186.md#statement) gives
\[
 \mu^{-1/3}\ll G=d^{-1}\log D_{2d}(P)-2\mu\le\Lambda+2\mu .
\]
Thus (3) implies \(\mathfrak m(Q)/G\to\infty\), since
\[
             \frac{A^2}{d\Lambda G}
              =\left(\frac AB\right)^2\frac{\Lambda}{G}
                 \longrightarrow\infty
\]
and \(G\to\infty\).
This uses only divergence in (H), with no further rate requirement.
For a shrinking Salem sequence under the initial hypotheses, the sole exterior root gives \(s=\Delta=\mu\).
Then \(\mu\gg\Lambda^{-3}\), so \(\log(2/\mu)=O(\log\Lambda)\) and
\[
           \frac AB=\frac{\sqrt d\,\mu^3}{\Lambda\log(2/\mu)}
                       \gg\frac{\sqrt d}{\Lambda^{10}\log\Lambda}\longrightarrow\infty .
\]
In this case (1) gives \(h_{\rm coeff}(W)\gg_\eta d\mu^3/\log(2/\mu)\).

<a id="disk"></a>
## Uniform bounds on the disk

We first give an estimate used for both \(P\) and the eventual output.
Write \(\|Z\|_{\mathbb D}=\max_{|z|\le1}|Z(z)|\).
For \(Z(0)=1,\ \deg Z\le d\), take its roots \(\gamma_i\) with multiplicity and put
\[
 c_i=\frac{\gamma_i}{\max(1,|\gamma_i|)^2},\qquad
 b_i=e^{-t_i}c_i,\qquad t_i\ge0,\qquad
 E_d(b)=\sum_{j\ge1}\frac{e^{-2j/d}}j\left|\sum_i b_i^j\right|^2 .
\]
On the unit circle, \(|Z(z)|=e^{m(Z)}\prod_i|1-\bar c_i z|\) by factoring out the exterior moduli.
For \(h\ge0,\ |w|\le1\) the [factor estimate in C933 v192](Yin_C_G0933_v192.md#pair) follows from
\[
 |1-e^{-h}w|^2-e^{-h}|1-w|^2=(1-e^{-h})(1-e^{-h}|w|^2)\ge0 .
\]
Use \(h=t_i+2/d\) in each factor and expand the logarithms at \(e^{-2/d}\bar b_i z\).
The maximum modulus principle and Cauchy–Schwarz give
\[
 \begin{aligned}
 \log\|Z\|_{\mathbb D}
 &\le m(Z)+\tfrac12\sum_i t_i+1+
                 \sum_{j\ge1}\frac{e^{-2j/d}}j\left|\sum_i b_i^j\right|\\
 &\le m(Z)+\tfrac12\sum_i t_i+1+\sqrt{E_d(b)\Lambda}.
 \end{aligned}                                                       \tag{4}
\]
Indeed \(\sum_{j\ge1}e^{-2j/d}/j=-\log(1-e^{-2/d})\le\Lambda\).

For \(Z=P\) take all \(t_i=0\).
The [discriminant estimate in C345 v108, (3)](Yin_C_G0345_v108.md#phases) gives \(E_d(c)\ll d(\mu+\Lambda)\) for any monic irreducible integer polynomial with constant coefficient of modulus one.
It follows that
\[
             \log\|P\|_{\mathbb D}\ll B,\qquad
             \max_j |p_j|\le e^{O(B)} .                              \tag{5}
\]
All root moduli belong to \([e^{-s},e^s]\) by reciprocity.
Eventually \(P\) has no zero on \(|z|\le3/4\), so use \(\log P\) with value zero at zero.
On the circle of radius \(3/4\) its real part has mean zero and upper bound \(O(B)\), hence mean absolute value \(O(B)\).
Writing \(\log P(z)=\sum_{j\ge1}a_j z^j\), the Fourier coefficient of index \(j>0\) of this real part is \(a_j(3/4)^j/2\).
Summing the resulting bounds for the series and its derivative yields
\[
         \max_{|z|\le1/2}\left(|\log P(z)|+|P'(z)/P(z)|\right)\ll B .    \tag{6}
\]

<a id="upper"></a>
## A binomial average for each coefficient

The unique root of largest modulus is real because \(P\) has real coefficients.
If it is negative, replace \(P(z)\) by \(\widetilde P(z)=P(-z)\), taking roots \(-\alpha_i\) with the same weights.
The even degree preserves monicity and reciprocity, and the fields of the corresponding powers agree.
The moments become \((-1)^tT_t^u\) and \(\widetilde F_{-x}(z)=F_x(-z)\), so \(\widetilde W(z)=W(-z)\).
The transformed output \(Q(-z)\) uses scalar \((-1)^k\lambda\).
This substitution preserves both heights and changes the Gram matrix only by conjugation by a diagonal sign matrix, since the coefficient rows and shift columns acquire signs.
We may therefore take \(\alpha_*=\beta=e^s>1\).

Write \(w_j=[z^j]W\).
Expanding the polarization as in [C998 v1](Yin_C_G0998_v1.md#trace) gives
\[
 w_j=\sum_{t=0}^k H_{jt}p_{j+t}T_t^u,\qquad
 H_{jt}=\binom{j+t}{t}\binom{d-j-t}{k-t}
                 \qquad(0\le j\le L).                                \tag{7}
\]
To sum the coefficients \(H_{jt}\), let \(X\) have density proportional to \(x^{L-j}(1-x)^j\) on \([0,1]\).
Conditionally on \(X=x\), let \(V\) be binomial with \(k\) trials and probability \(x\).
Then
\[
 \Pr(V=k-t)=
 \frac{\binom{k}{t}\int_0^1 x^{L-j+k-t}(1-x)^{j+t}\,dx}
      {\int_0^1 x^{L-j}(1-x)^j\,dx}
 =\frac{H_{jt}}{\binom{d+1}k}.
\]
For nonnegative integers \(a,b\), integration by parts gives \(\int_0^1 x^a(1-x)^b\,dx=a!b!/(a+b+1)!\).
In particular \(\sum_t H_{jt}=\binom{d+1}k\le2N\).

Put \(p=1-e^{-s}\) and \(a=kp/(L+2)\).
Since \((1-px)^k\le e^{-kpx}\le(1+ax)^{-L-2}\),
\[
 \mathbb E e^{-sV}
 =\mathbb E(1-pX)^k
 \le\mathbb E(1+aX)^{-L-2}
 =(1+a)^{-(L-j+1)} .
\]
In the last integral the substitution \(y=(1+a)x/(1+ax)\) gives \(1-y=(1-x)/(1+ax)\) and \(dy=(1+a)(1+ax)^{-2}dx\).
Eventually \(k\ge2,\ L+2\le d,\ p\ge s/2\) and \(a\le1\), so \(\log(1+a)\ge a/2\ge\eta s/4\).
By (Q), \(|T_t^u|\le e^{C_0B+st}\).
Since \(\sum_t H_{jt}e^{st}=\binom{d+1}k e^{sk}\mathbb E e^{-sV}\), using (5) in (7) gives
\[
        |w_j|\le N\exp\left(ks-\tfrac14\eta s(L-j+1)
                                  +O_{C_0}(B)\right).                \tag{8}
\]
For each \(i\ne *\), replacing \(T_t^u\) by \(\alpha_i^t\) and bounding this by \(e^{k(s-\Delta)}\) in modulus gives
\[
       \|F_{\alpha_i}\|_{\mathbb D}
                \le N\exp\left(k(s-\Delta)+O(B)\right),               \tag{9}
\]
where the factor \(L+1\) from summing over \(j\) is absorbed by \(e^{O(B)}\).

<a id="leading"></a>
## The coefficient at the largest index

Write \(P^{[j]}=P^{(j)}/j!\).
By (7), \([z^L]F_x=P^{[L]}(x)\).
We show
\[
                       P^{[L]}(\beta)\ge N\beta^k e^{-O_\eta(B)} .   \tag{10}
\]

Set \(r=\beta L/k\) and \(b=\beta+r\), so \(1\le r\le2/\eta,\ b\ge2,\ dr/b=L\).
Factor \(P(\beta+rz)\) over the reals.
The factors from a real root \(\gamma\) and from a nonreal pair \(\gamma,\bar\gamma\) are respectively
\[
       \beta-\gamma+rz,\qquad
       |\beta-\gamma|^2+2r(\beta-\operatorname{Re}\gamma)z+r^2z^2 .
\]
They have nonnegative coefficients, including the factor \(rz\) from \(\beta\).
Divide each factor by its positive value at \(z=1\).
Their product \(P(\beta+rz)/P(b)\) is the generating polynomial of a sum \(Y\) of independent variables, one for each normalized factor.
Each takes values in \(\{0,1,2\}\) and has variance at most one by taking the second moment about one.
Consequently \(\operatorname{Var}(Y)\le d\).
By \(P(b)=b^dP(1/b)\) and (6),
\[
 \mathbb EY=\frac{rP'(b)}{P(b)}
      =\frac{dr}{b}-\frac r{b^2}\frac{P'(1/b)}{P(1/b)}
      =L+O(B).
\]
Here \(r/b^2\le1\).
The probability within \(2\sqrt d\) of the mean is at least \(3/4\).
Thus for some \(j_0=L+O(B)\) we have \(\Pr(Y=j_0)\ge3/(4(d+1))\).

We adapt the [adjacent coefficient count](Yin_C_G0993_v1.md#count) and [concentration argument](Yin_C_G0993_v1.md#entropy) of C993 v1 to these quadratic factors.
By [C993 v1, (4)](Yin_C_G0993_v1.md#angles) at power one with measure ceiling one, for some \(\delta\in(0,\pi/2)\) depending only on \(\eta\), at most \(\eta d/4\) roots have \(|\arg\gamma|<\delta\) eventually, using principal arguments.
Indeed both members of an inverse pair give the same cosine, and we can choose \(\delta\) so the indicator of \([2\cos\delta,2]\) has a continuous majorant with integral less than \(\eta/4\) under the limiting distribution of \(2\cos\theta\).
The hypotheses there hold with the power range parameter one since \(\mu\to0\).
For a factor outside this arc, \(\beta-\operatorname{Re}\gamma\ge\beta(1-\cos\delta)\).
Together with \(|\gamma|\le\beta\le2\) and the bounds on \(r\), this bounds every ratio of adjacent coefficients of that factor in both directions by a constant \(K_\eta\ge1\).
Call these factors the selected factors.

A choice of one exponent in each factor has weight equal to the product of the corresponding normalized coefficients.
At every total exponent \(j\) between \(j_0\) and \(L\), both \(j\) and \(d-j\) are at least \(\eta d/2\) eventually since \(B=o(d)\).
The unselected factors have total degree at most \(\eta d/4\).
Thus each choice of positive weight has at least \(\eta d/4\) units of exponent and at least \(\eta d/4\) units of unused degree in the selected factors.
As each factor has degree at most two, at least \(\eta d/8\) selected factors allow an increase by one, and at least \(\eta d/8\) allow a decrease by one.
Each change retains at least \(1/K_\eta\) times the weight, and each resulting choice has at most \(d\) preimages for a prescribed direction.
Summing gives \(\Pr(Y=j\pm1)\ge\eta\Pr(Y=j)/(8K_\eta)\) for either step needed towards \(L\).
Iterating at most \(O(B)\) times gives \(\Pr(Y=L)\ge e^{-O_\eta(B)}\).

Finally \(P(b)\ge b^d e^{-O(B)}\) by (6) and positivity, and \(b^d=(\beta+r)^d\ge N\beta^k r^L\).
The equality \(r^L P^{[L]}(\beta)=P(b)\Pr(Y=L)\) proves (10).
By (9) and (Q), the ratio of \(\sum_{i\ne *}|u_i|\cdot|[z^L]F_{\alpha_i}|\) to \(|u_*|P^{[L]}(\beta)\) is at most \(\exp(-k\Delta+O_{\eta,C_0}(B))\).
Since \(k\Delta\ge\eta d\Delta\) and \(B=o(d\Delta)\) by (H), this ratio tends to zero uniformly.
It follows that
\[
                    |w_L|\ge N\exp(ks-O_{\eta,C_0}(B))>0 .           \tag{11}
\]

<a id="content"></a>
## The first nonzero coefficient and reversal

Let \(J=\operatorname{ord}_0 W\) and \(\ell=L-J\).
For a positive integer \(D\) clearing the denominators of \(W\), write \(g\) for the positive gcd of the coefficients of \(DW\).
The primitive integer polynomial \(DW/g\) has finite coefficient norm one at every rational prime.
Since \(g\le D|w_J|\), (8) and (11) give
\[
 \begin{aligned}
 h_{\rm coeff}(W)
   &=\log\frac{D\max_j|w_j|}{g}
     \ge \log\frac{|w_L|}{|w_J|}\\
   &\ge \tfrac14\eta s(\ell+1)-O_{\eta,C_0}(B).
 \end{aligned}                                                       \tag{12}
\]
For \(u_i=1/d\) take \(D=d\), giving exactly \(g=g_k\).

The bound \(J\le d/2\) uses only reciprocity, \(k\le d/2,\ T_0^u=1\) and \(W\ne0\).
Put
\[
 q_j=p_j/\binom dj,\qquad v_j=w_j/\left(N\binom Lj\right),\qquad
 D_0(X)=\sum_{t=0}^k\binom kt T_t^u X^t .
\]
Use the forward shift \(E\) with \((E q)_j=q_{j+1}\) and evaluate a polynomial of prescribed degree bound \(k\) only where the full window \(j,\ldots,j+k\) is available.
Since \(H_{jt}\binom d{j+t}=N\binom Lj\binom kt\), (7) gives \(v=D_0(E)q\) on indices \(0,\ldots,L\).
Write \(D_0^*(X)=X^kD_0(1/X)\) even when \(\deg D_0<k\).
By \(q_{d-j}=q_j\), \(v^*_j=v_{L-j}=(D_0^*(E)q)_j\).
Commuting the two polynomials in the shift gives
\[
              D_0^*(E)v=D_0(E)v^*
                       \qquad(0\le j\le L-k).
\]
These two sequences are reversals of one another, since
\[
       (D_0(E)v^*)_j
       =\sum_{t=0}^k\binom kt T_t^u v_{L-j-t}
       =(D_0^*(E)v)_{L-k-j}.
\]
If \(J\ge k\), the left side first becomes nonzero at \(J-k\), where its value is \(T_0^u v_J=v_J\).
Indeed the coefficient of \(X^k\) in \(D_0^*\) is \(T_0^u\) and every earlier \(v_j\) vanishes.
Reciprocity gives \(2(J-k)\le L-k\), hence \(J\le d/2\).
If \(J<k\) this last bound holds directly.
Now \(\ell\ge d/2-k\), which proves (2) by (12).

<a id="reverse"></a>
## Recovering derivatives of the original polynomial

At \(k=d/2\) the bound \(\ell\ge d/2-k\) permits \(\ell=0\).
To bound \(\ell\) throughout the range, put
\[
             y=1/\beta=e^{-s},\qquad
             U(z)=\frac{z^LW(1/z)}{N u_*\beta^k}.
\]
The degree of \(U\) is exactly \(\ell\).
From \(H_{L-j,k-t}=H_{jt}\) and \(p_{d-j-t}=p_{j+t}\), the coefficient formula for \(F_x\) gives
\[
                   z^L F_x(1/z)=x^k F_{1/x}(z)\qquad(x\ne0).
\]
Reversal with last index \(L\) preserves the maximum modulus on the unit circle.
Thus (9) applied before reversal and (Q) give
\[
            \|U-F_y/N\|_{\mathbb D}
                \le \exp(-k\Delta+O_{C_0}(B)).                        \tag{13}
\]
This estimate also covers the terms with \(|\alpha_i|<1\).

Expanding \(P(y+h/(1+v))\) in the formula for \(F_y(y+h)\) gives
\[
 [h^j]F_y(y+h)/N
 =\frac{\binom{d-j}k}{N}P^{[j]}(y)
 =\frac{\binom Lj}{\binom dj}P^{[j]}(y)
                       \qquad(0\le j\le L).                          \tag{14}
\]
Since \(1-y\ge s/2\), the circle about \(y\) of radius \(s/2\) lies in the closed unit disk.
For \(\ell<j\le d/4\) the coefficient of order \(j\) in \(U(y+h)\) is zero, and \(\binom dj/\binom Lj\le4^j\) because \(L\ge d/2\).
Consequently (13), (14) and Cauchy's coefficient estimate give
\[
 |P^{[j]}(y)|\le (8/s)^j\exp(-k\Delta+O_{C_0}(B))
                                  \qquad(\ell<j\le d/4).
\]
For every \(0\le j\le d\), (5) on the same circle gives \(|P^{[j]}(y)|\le(2/s)^j e^{O(B)}\).

Let \(V_\ell(z)=\sum_{j=0}^\ell P^{[j]}(y)(z-y)^j\) and \(R=P-V_\ell\).
On \(|z-y|\le s/32\) the two bounds on the omitted terms give
\[
 \begin{aligned}
 |R(z)|&\le
 e^{-k\Delta+O_{C_0}(B)}\sum_{j\ge1}4^{-j}
            +e^{O(B)}\sum_{j>d/4}16^{-j}\\
 &\le \exp(-\eta d\Delta/2)
 \end{aligned}                                                       \tag{15}
\]
eventually, since \(B=o(d\Delta)\) and \(\Delta=o(1)\).
On the whole unit disk \(|z-y|\le2\), so bounding the retained terms by a geometric sum gives
\[
             \log\|R\|_{\mathbb D}\le O(B)+\ell\log(4/s).              \tag{16}
\]

<a id="gap"></a>
## A block of vanishing integer coefficients

Put \(T=d\Delta s\) and \(\rho_\eta=\eta/(12\log128)\).
We have \(B=o(T)\) by (H) and \(T=o(d)\).
Suppose for some allowed choices on arbitrarily late inputs that
\[
                  \ell\log(4/s)\le \rho_\eta T/4 .                    \tag{17}
\]
We propagate (15) using the [three-circle inequality in C345 v940](Yin_C_G0345_v940.md#rates).
Set \(\zeta=(z-y)/(1-yz)\), so \(z=(y+\zeta)/(1+y\zeta)\) is analytic on a neighborhood of the closed unit disk in \(\zeta\).
For \(|\zeta|\le1/128\),
\[
 |z-y|\le(1-y^2)/127\le 2s/127<s/32 .
\]
For \(|z|\le1/2\) we have
\[
 1-|\zeta|^2
  =\frac{(1-y^2)(1-|z|^2)}{|1-yz|^2}\ge s/3
\]
because \(1-e^{-2s}\ge s\) for \(0<s\le1/2\).
On the annulus \(1/128\le|\zeta|\le1\) the weight of the inner logarithmic maximum in the interpolation is \(\log(1/|\zeta|)/\log128\).
For \(|z|\le1/2\) with \(\zeta\) in this annulus the weight is at least \(s/(6\log128)\), since \(\log(1/|\zeta|)\ge(1-|\zeta|^2)/2\).
Inside the inner circle use (15) with weight one.
Using a nonnegative upper bound in (16), we obtain
\[
        \log\max_{|z|\le1/2}|R(z)|
        \le O(B)+\ell\log(4/s)-\rho_\eta T
        \le -\rho_\eta T/2                                           \tag{18}
\]
eventually by (17).

Take \(n=\lfloor\rho_\eta T/4\rfloor\).
Then \(B=o(n)\), \(n=o(d)\) and \(\ell=o(n)\) by (17) and \(s\to0\).
For \(\ell<j\le n\), the coefficient \([z^j]R=p_j\) is an integer and by (18)
\[
                     |p_j|\le 2^n e^{-\rho_\eta T/2}<1 .
\]
Hence all these coefficients vanish.

Let \(r_0\le\ell\) be the largest index with \(p_{r_0}\ne0\), which exists since \(p_0=1\).
In (7) for \(w_{r_0}\), the term of index zero is \(\binom{d-r_0}k p_{r_0}\ne0\) because \(T_0^u=1\).
All terms with \(1\le t\le n-r_0\) vanish.
For \(0\le t\le k\),
\[
 \frac{\binom{d-r_0-t}{k-t}}{\binom{d-r_0}k}
       =\prod_{a=0}^{t-1}\frac{k-a}{d-r_0-a}
       \le \left(\frac{k}{d-r_0}\right)^t .
\]
By (5), (Q) and \(|p_{r_0}|\ge1\), the total absolute contribution of the remaining terms divided by the modulus of the initial term is at most
\[
          e^{O_{C_0}(B)}
          \sum_{n-r_0<t\le k}\binom{r_0+t}t
                     \left(\frac{e^sk}{d-r_0}\right)^t=o(1).         \tag{19}
\]
Indeed \(e^sk/(d-r_0)\le2/3\) eventually by \(k\le d/2,\ r_0=o(n)\) and \(s\to0\).
For \(r_0>0\), \(\log\binom{r_0+t}t\le r_0\log(e(1+t/r_0))=o(t)\) uniformly over \(t>n-r_0\), using \(r_0!\ge(r_0/e)^{r_0}\) from integrating the logarithm.
For \(r_0=0\) the binomial coefficient is one.
The sum thus decays exponentially in \(n\), and \(B=o(n)\).

It follows that \(w_{r_0}\ne0\), contradicting \(r_0\le\ell<J=L-\ell\) since \(\ell=o(d)\) and \(L\ge d/2\).
This rules out (17) uniformly.
In particular
\[
               s\ell>\frac{\rho_\eta d\Delta s^2}{4\log(4/s)}
                       \ge\frac{\rho_\eta}{8} A .
\]
By (12) we have \(h_{\rm coeff}(W)\ge\eta\rho_\eta A/32-O_{\eta,C_0}(B)\).
Absorbing this error by (H) proves (1).

<a id="places"></a>
## From coefficient height to absolute Mahler height

Let \(K\) contain \(\lambda\), put \(M=\mathfrak m(Q)\), and let \(Q_\sigma=Q^\sigma\).
For every root \(\alpha\) of \(P\), irreducibility over \(\mathbb Q\) and \(0\ne W\in\mathbb Q[z]\) of degree \(L<d\) give \(W(\alpha)\ne0\).
Thus \(Q_\sigma(\alpha)=\sigma(\lambda)\alpha^k W(\alpha)\ne0\) at every embedding.
All coefficients below degree \(k\) of \(Q_\sigma\) agree with those of \(P\), and \(\deg Q_\sigma\le d\) even if the top coefficient cancels.

Set \(\mathcal R=\operatorname{Res}(P,Q)\in K^\times\).
By [C993 v2, (6)](Yin_C_G0993_v2.md#resultant) with common divisor one,
\[
                 \mathbb E_\sigma\log|\sigma\mathcal R|
                            \ge -d\mathfrak m_f(Q).                  \tag{20}
\]
Indeed each finite place satisfies \(|\mathcal R|_v\le\|Q\|_v^d\), by the integral coefficients of \(P\) and homogeneity of degree \(d\) in the coefficients of \(Q\).
The product formula gives (20), since for \(v\) corresponding to \(\mathfrak p\), \(w_v\log|x|_v=-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p/[K:\mathbb Q]\) for \(x\ne0\).
Both \(\mathfrak m_f(Q)\) and each \(m(Q_\sigma)\) are nonnegative by the constant term and [Jensen's formula, Hay59, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).

For each \(Z=P,Q_\sigma\), use the minimizing displacements of [C933 v192, (6)](Yin_C_G0933_v192.md#pair) with degree parameter \(2d\).
In the notation of (4), their energy \(a_Z\) satisfies
\[
           \sum_i t_i\le a_Z/20,\qquad
           \sum_{j\ge1}\frac{|\sum_i b_i^j|^2}{j}=2d a_Z .
\]
Apply [C933 v192, (9)](Yin_C_G0933_v192.md#taylor) to the coprime pair \(P,Q_\sigma\), with both auxiliary polynomials one, the same parameter \(2d\ge\deg P+\deg Q_\sigma\) and Taylor cutoff \(k\).
The logarithm of \(P/Q_\sigma\) vanishing at zero has zero coefficients through degree \(k-1\).
The sum of \(\log(1/|x|)\) over distinct interior zeros and poles of the quotient is at most \(\mu+m(Q_\sigma)\) by Jensen's formula with constant one.
Consequently, as in [C993 v2 with no common roots](Yin_C_G0993_v2.md#transfer),
\[
 \tfrac12(a_P+a_{Q_\sigma})+\frac{\log|\sigma\mathcal R|}{d}
    \le C\left(\mu+m(Q_\sigma)+\frac{2d}{k}(1+\mu+m(Q_\sigma))\right)
\]
for an absolute \(C\).
Averaging with the sign of the resultant logarithm retained, (20) and \(k\ge\eta d\) give
\[
                   a_P+\mathbb E_\sigma a_{Q_\sigma}\ll_\eta 1+M .    \tag{21}
\]

In (4) the damped energy is at most \(2d a_Z\), so
\[
       \log\|Z\|_{\mathbb D}
          \le m(Z)+a_Z/40+1+\sqrt{2d a_Z\Lambda}.
\]
This controls the logarithm of the largest coefficient modulus at each embedding.
At finite places \(P\) has norm one and \(Q\) has norm at least one.
Average at infinity, apply Cauchy–Schwarz and (21), and add the finite contribution \(\mathfrak m_f(Q)\).
By [C998 v1, (8)](Yin_C_G0998_v1.md#disk) and projective invariance,
\[
 \begin{aligned}
 h_{\rm coeff}(W)&=h_{\rm coeff}(Q-P)\\
 &\le\log2+h_{\rm coeff}(P)+h_{\rm coeff}(Q)\\
 &\ll_\eta 1+M+\sqrt{d\Lambda(1+M)} .
 \end{aligned}                                                       \tag{22}
\]
In the equality the shift by \(z^k\) preserves the local coefficient maxima and the scalar \(\lambda\) contributes zero after summing over all places.
If \(1+M\le d\Lambda\), the square root dominates \(1+M\), so (1) and (22) give (3) after squaring.
If \(1+M>d\Lambda\), (3) follows from \(A=o(d)\).

<a id="boundary"></a>
## Exact cancellation for a cyclotomic polynomial

Take \(P=1+z^d\) with \(d\) a power of two tending to infinity, as in [C998 v1](Yin_C_G0998_v1.md#boundary).
For \(1\le k\le d/2\),
\[
       F_x=N(1+x^kz^L),\qquad T_k=0,\qquad
       W_k=dN,\qquad g_k=dN,\qquad h_{\rm coeff}(W_k)=0 .
\]
Indeed the roots form a rotation of the \(d\)-th roots of unity and \(0<k<d\).
Here \(P+z^kW_k/(dN)=1+z^k+z^d\) has absolute Mahler height at most \(\log3\) by the unit constant term, integrality and the circle bound.
At \(k=d/2\) it has height zero by \((1-z^k)(1+z^k+z^{2k})=1-z^{3k}\).
All roots have modulus one, so \(\mu=0\) and there is no separation.
The \(2d\)-th power of every root equals one.

<a id="limits"></a>
## The unresolved case of two roots of largest modulus

The argument gives a sublinear lower bound in (1) and leaves the linear lower bound of [C998 v1](Yin_C_G0998_v1.md#trace) open.
Whether the strict record conditions force a unique root of largest modulus with separation (H) remains open here.
The construction of any \(Q\ne P\) of degree at most \(d\) with constant one, agreement through a fixed positive fraction of the coefficients and \(\mathfrak m(Q)=o(G)\) on a subsequence of every shrinking record sequence remains unresolved.
Such a construction would contradict [C993 v2, (3)](Yin_C_G0993_v2.md#statement).

For an open test retain the initial shrinking hypotheses and suppose just two roots have largest modulus, \(e^{s\pm\mathrm i\theta}\).
Assume \(\log^+|\alpha_i|\le(1-c)s\) for the other roots with fixed \(0<c\le1\), and \(ds/B\to\infty\).
Put \(y=e^{-s-\mathrm i\theta}\) and fix \(0<\delta<1/2\) with \(\eta\le1/2-\delta\).
Does the ordinary trace satisfy the following estimate for its two largest contributions, uniformly for \(\eta d\le k\le(1/2-\delta)d\)?
\[
 \frac1N\max_{0\le j\le L}
 \left|[z^j]\left(e^{\mathrm i k\theta}F_y+
                  e^{-\mathrm i k\theta}F_{\bar y}\right)\right|
                       \ge e^{-o(ds)} .
\]
By reversal this is the pair in \(z^L W_k(1/z)/(N e^{ks})\).
The derivation of (8) for \(W_k/d\) uses only the bound \(e^s\) on root moduli and (5) to control the moments and the coefficients of \(P\).
For the other roots the proof of (9) applies with \(s-\Delta\) replaced by \((1-c)s\).
Their combined contribution in this normalization has maximum coefficient modulus at most \(e^{-kcs+O(B)}\).
A positive answer would give \(\max_j|[z^j]W_k|\ge N e^{ks-o(ds)}\).
Then \(J\le d/2\) and (8) for the trace divided by \(d\) would give \(h_{\rm coeff}(W_k)\gg_{\eta,\delta}ds\) by the same gcd comparison as in (12).
The possible cancellation of the two terms in this test remains uncontrolled.

## Assessment history

### Decision one-dominant-root

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:23 |
| status | proved |
| reason | I adopt (1) through (3) and their stated consequences under (H) and (Q) after R2854. I checked the projection onto the leading coefficient, the normalization of the weights after reversal, the position of the first nonzero coefficient at the midpoint and the rate compared with the Gram determinant. This excludes the required height on shrinking Salem inputs under the stated record hypotheses. It leaves both ties for largest modulus and the full linear bound open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C998 v2](#statement) | Rational quadratures after actual common division with a separated largest root, through the midpoint and with comparison at all places. |
| argument | [Disk estimates](#disk) | Upper bounds for the original polynomial. |
| argument | [Coefficients](#upper) | Beta integrals for each polarized coefficient. |
| argument | [Last coefficient](#leading) | Positive factors, concentration and the largest root. |
| argument | [Content](#content) | First occupied coefficient, reversal and cancellation. |
| argument | [Derivatives](#reverse) | Recovery of high derivatives through the reversed polynomial. |
| argument | [Integer interval](#gap) | Propagation to a disk about zero and the contradictory nonzero coefficient. |
| argument | [Output height](#places) | Global estimate compared with the determinant scale. |
| argument | [Cyclotomic case](#boundary) | Disappearance of the primitive coefficient cost. |
| argument | [Tied roots](#limits) | Conditional implication and the open cancellation estimate. |
| dependency | [C998 v1](Yin_C_G0998_v1.md#statement) | Subset polynomial. |
| dependency | [C998 v1](Yin_C_G0998_v1.md#disk) | Passing from output to difference. |
| dependency | [C998 v1](Yin_C_G0998_v1.md#trace) | Trace formula and its actual common content. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Projective height. |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | Absolute Mahler height. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Gram lower bound. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#pair) | Displacement and energy. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#taylor) | Taylor bound with the signed resultant. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | Discriminant bound for reflected power sums. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#angles) | Angular convergence. |
| dependency | [C345 v940](Yin_C_G0345_v940.md#rates) | Three-circle comparison. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#resultant) | All-place average for the resultant. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#statement) | Agreement cost and the normalized Gram determinant. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite absolute values. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#count) | Counting adjacent configurations. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#entropy) | Concentration used in the coefficient comparison. |
| support | [C998 v1](Yin_C_G0998_v1.md#boundary) | Earlier cyclotomic example. |
| support | [C993 v2](Yin_C_G0993_v2.md#transfer) | Earlier global comparison. |
| review | [R2854](../audits/reviews/Yin_R_G2854_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-dominant-root)
