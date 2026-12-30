---
author: Yin
---

# Szegő composition when the linear coefficient vanishes and the second and fourth coefficients are occupied

<a id="origin"></a>
## The question for a padded record

On 30 December 2026 UTC I developed this proof for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether two Szegő compositions of the same cyclotomic multiple could supply the additional lines in [S68](../strategies/Yin_S_G0068.md#mechanism) when the linear coefficient vanishes.
In the initial strategy assignment I found that the fourth and sixth multipliers constrain the variance of the factors of the kernels.
In developing the proof I used the resulting multiplicity in the padding to interpolate at a positive proportion of the indices.
The [joint height estimate](#height) below also allows both oriented kernels to approach the identity.
The arithmetic argument uses a bound for one quotient and keeps track of the original record after common division.

<a id="statement"></a>
## The obstruction at the second and fourth coefficients

Use probability arclength \(\nu\) on the unit circle \(\mathbb T\), natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 m(A)=\int_{\mathbb T}\log|A|\,d\nu
     =\log|a|+\sum_j\log^+|\alpha_j|,\qquad
 A=a\prod_j(X-\alpha_j)\ne0.
\]
Roots count with multiplicity, \(\log^+ x=\log\max(1,x)\) and \(\log^-x=\max(0,-\log x)\) for \(x>0\), with the corresponding extended values at zero.
For nonzero polynomials put
\[
 h(A,B)=\int_{\mathbb T}\log\max(|A|,|B|)\,d\nu .
\]
This is the [joint height of C147 v293](Yin_C_G0147_v293.md#cost) on integer pairs, with the same integral used here for complex pairs.
We use [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) including the integrable singularities of zeros on the circle.

A [strict record](Yin_C_G0933_v35.md#records) is a monic integer polynomial \(P\) of degree \(d\) attaining the least positive \(m\) among all nonzero integer polynomials of degree at most \(d\), strictly below the corresponding minimum through degree \(d-1\).
Write \(\mu=m(P)\).
For sufficiently small \(\mu>0\) the cited reduction gives an irreducible reciprocal unit polynomial of even degree, with \([\mathbb Q(\alpha^k):\mathbb Q]=d\) for every root \(\alpha\) of \(P\) and every integer \(k\ge1\).
Let \(C\) be any monic reciprocal product of cyclotomic polynomials with \(C(0)=1\), allowing repetitions and the empty product and requiring \(d+\deg C\) to be even.
Put
\[
 R=PC=\sum_{j=0}^N r_jX^j,\qquad N=2n,\qquad
 K_0=(1+X)^N .
\]
In particular \(m(R)=\mu\).

Use the [kernels and Szegő composition of C917 v193](Yin_C_G0917_v193.md#operators).
A kernel \(K=\sum_{j=0}^N k_jX^j\) is real, monic and reciprocal of degree \(N\), so \(X^NK(1/X)=K(X)\), and all its roots lie on \(\mathbb T\).
Repeated roots and nonintegral coefficients are allowed.
Write
\[
 w_j(K)=\frac{k_j}{\binom Nj},\qquad
 R\star_N K=\sum_{j=0}^N r_jw_j(K)X^j,\qquad
 B_i=R\star_N K_i\quad (i=0,1,2).
\]
Thus \(B_0=R\), and all three outputs are monic reciprocal with constant term one.
An index \(j\) is occupied if \(r_j\ne0\).

**Proposition.**
There is an absolute \(\mu_0>0\) such that, for every such record with \(0<\mu<\mu_0\) and every such padding satisfying
\[
                      r_1=0,\qquad r_2r_4\ne0,                       \tag{1}
\]
there are no kernels \(K_1,K_2\) for which \(R,B_1,B_2\) are pairwise distinct and
\[
 B_1,B_2\in\mathbb Z[X],\qquad
 B_1=(1-\lambda)R+\lambda B_2\quad
 (\lambda\in\mathbb R\setminus\{0,1\}),\qquad P\nmid B_1 .           \tag{2}
\]
This includes the midpoint \(2B_1=R+B_2\).
The affine form covers real collinearity in coefficient space, and the common leading coefficient converts a linear relation of full support to this form.
In (2) divisibility by \(P\) is equivalent for \(B_1\) and \(B_2\).
Thus the last condition says exactly that the factor \(P\) of \(R\) survives division of the triple by its common monic divisor.

<a id="height"></a>
## A joint height bound from agreement on a positive proportion of the indices

**Lemma.**
Fix \(A>0\), \(0<\rho\le1\) and \(0<\eta\le1/2\).
Let \(N=2n\ge2\) and let \(K_1,K_2\) be kernels as above.
For each \(i\) choose a sign \(\sigma_i\) so that \(\widetilde K_i(X)=K_i(\sigma_i X)\) has nonnegative linear coefficient.
Suppose
\[
  T_i=N-[X]\widetilde K_i=N-|[X]K_i|\le A\quad(i=1,2).
\]
Let \(\lambda\in\mathbb R\) satisfy \(|\lambda|,|1-\lambda|\ge\eta\).
If a set \(J\subseteq\{0,\ldots,N\}\) of size at least \(\rho N\) satisfies
\[
                w_j(K_1)=1-\lambda+\lambda w_j(K_2)
                          \qquad(j\in J),                            \tag{3}
\]
then
\[
                 \boxed{\quad h(K_0,\widetilde K_i)
                      \ll_{A,\rho,\eta}1\qquad(i=1,2).\quad}          \tag{4}
\]
The indices may have either parity and need not be consecutive.
In particular one may take any such set of occupied indices of a collinear triple.
The lemma requires no integrality, no positive lower bound on \(T_i\) and no upper bound on \(|\lambda|\).

In the proof of the lemma all implicit constants and thresholds may depend only on \(A,\rho,\eta\).
Positive constants denoted by \(c\) may decrease from one estimate to the next.
We may work with sufficiently large \(N\) since every kernel is a product of \(N\) linear factors \(1+\zeta X\) with \(|\zeta|=1\), giving \(h(K_0,\widetilde K_i)\le N\log2\).

<a id="nodes"></a>
## The multipliers as polynomials in the index

Nonreal factors of \(\widetilde K_i\) occur in conjugate pairs.
The product of all parameters \(\zeta\) is one by monicity, so \(-1\) occurs with even multiplicity, and the even degree makes the multiplicity of \(1\) even as well.
Pair the real parameters of each sign among themselves.
A pair contributes \(1+2xX+X^2=(1+X)^2-tX\), with \(x=\Re\zeta\) and \(t=2(1-x)\in[0,4]\).
Consequently
\[
 \widetilde K_i(X)=(1+X)^N H_i\left(\frac{X}{(1+X)^2}\right),
 \quad H_i(s)=\prod_{\ell=1}^n(1-t_{i\ell}s),\quad
 \sum_\ell t_{i\ell}=T_i.                                           \tag{5}
\]
Every finite zero of \(H_i\) is real and at least \(1/4\).
The values \(t_{i\ell}=0\) simply contribute factors one.

For falling factorials \((a)_k=a(a-1)\cdots(a-k+1)\), with \((a)_0=1\), put
\[
 y_j=\frac{j(N-j)}{N^2},\qquad c_k=\frac{N^{2k}}{(N)_{2k}},
 \qquad
 W_i(y)=\sum_{k=0}^n(-1)^k e_k(t_i)c_k\prod_{\ell=0}^{k-1}(y-y_\ell),
                                                                         \tag{6}
\]
where \(e_k\) is the elementary symmetric polynomial and \(e_0=1\).
The coefficient of \(X^j\) in \(X^k(1+X)^{N-2k}\), divided by \(\binom Nj\), equals
\[
 \frac{\binom{N-2k}{j-k}}{\binom Nj}
   =\frac{(j)_k(N-j)_k}{(N)_{2k}}
   =c_k\prod_{\ell<k}(y_j-y_\ell).
\]
Both sides vanish for \(k>\min(j,N-j)\), and the last identity uses \((j-\ell)(N-j-\ell)=j(N-j)-\ell(N-\ell)\).
Thus \(w_j(K_i)=\sigma_i^j W_i(y_j)\).
We have
\[
       1\le c_k\le e^{2k},\qquad e_k(t_i)\le T_i^k/k! .              \tag{7}
\]
For \(k\ge1\) the geometric mean of the largest \(2k\) integers through \(N\) is at least \((N!)^{1/N}\ge N/e\), by integration of \(\log x\) from \(1\) to \(N\).
The second bound counts the products of distinct entries in the expansion of \(T_i^k\).

<a id="signs"></a>
## Choosing a parity and comparing the linear coefficients

Choose the more numerous parity \(p\in\{0,1\}\) in \(J\) and put \(\epsilon_i=\sigma_i^p\).
Each node \(y_j\in[0,1/4]\) comes from at most two indices.
Hence
\[
 Q(y)=\epsilon_1 W_1(y)-(1-\lambda)-\lambda\epsilon_2 W_2(y)
\]
has at least \(M\ge\rho N/4\) distinct prescribed zeros there.
For any polynomial \(Q\) with these zeros and radii \(0<b<R_0\), \(R_0>1/4\), division by the product of the \(M\) linear factors and the maximum principle give
\[
 \sup_{|y|\le b}|Q(y)|\le
 \left(\frac{b+1/4}{R_0-1/4}\right)^M\sup_{|y|=R_0}|Q(y)| .           \tag{8}
\]
This also holds for the zero polynomial.

Put \(q_0=Q(0)=\epsilon_1-1+\lambda(1-\epsilon_2)\) and \(U=T_1+|\lambda|T_2\).
On \(|y|\le 4\), (6) and (7) give
\[
 |W_i(y)-1|\le \exp\big(e^2(4+1/4)T_i\big)-1\ll_A T_i .
\]
Apply (8) with \(R_0=4\), \(b=1\).
The value at zero and the divided difference at \(0,y_1\) give
\[
 |q_0|+|\epsilon_1 T_1-\lambda\epsilon_2 T_2|
     \ll e^{-cN}(|q_0|+U).                                           \tag{9}
\]
Indeed \(\sup_{|y|=4}|Q(y)|\ll |q_0|+U\), and the ratio in (8) is \(1/3\).
The terms of order \(k\ge2\) in (6) vanish at both nodes, giving \((Q(y_1)-Q(0))/y_1=-c_1(\epsilon_1 T_1-\lambda\epsilon_2 T_2)\) with \(c_1\ge1\).
Division by \(y_1=(N-1)/N^2\) costs at most \(2N\), absorbed by decreasing \(c\).

Absorb the term involving \(|q_0|\) on the right of (9).
The reverse triangle inequality gives \(\big|T_1-|\lambda|T_2\big|\le|\epsilon_1 T_1-\lambda\epsilon_2 T_2|\).
Thus for large \(N\) either \(U=0\) or
\[
                     T_1/2\le |\lambda|T_2\le 2T_1.
\]
In the first case (5) gives \(\widetilde K_1=\widetilde K_2=K_0\), proving (4).
In the second case \(U\le 3A\).
If the two \(\epsilon_i\) are not both one, \(|q_0|\) is one of \(2,2|\lambda|,2|1-\lambda|\), contradicting (9) for large \(N\).
With both signs one, a negative \(\lambda\) would make the second term on the left of (9) equal to \(U\).
We have therefore obtained
\[
 \lambda>0,\quad T_1,T_2>0,\quad
 \tfrac12\le \beta=\lambda T_2/T_1\le2,\qquad
 Q=W_1-(1-\lambda)-\lambda W_2 .                                    \tag{10}
\]

<a id="disk"></a>
## Recovering the relation on a disk

Fix \(\kappa=\rho\log(2)/32\).
Choose \(L>0\) by
\[
                 \max_i\log H_i(-L)=\kappa N .
\]
The left side increases continuously from zero to infinity by (5) and (10).
Since \(\log H_i(-L)\le LT_i\) and \(T_2\le2T_1/\eta\), we have \(LT_1\gg N\), hence \(L\gg N\).
Set
\[
                r=L/(2e^2),\qquad S=r/32 .
\]
On \(|y|=r\), (6) and (7) give \(|W_i(y)-1|\le H_i(-L)-1\), since \(e^2(r+1/4)\le L\) for large \(N\).
To keep the constants uniform in \(\lambda\), use
\[
 \begin{aligned}
 \lambda(H_2(-L)-1)
   &\le \lambda LT_2 H_2(-L)\\
   &\le 2 LT_1 H_2(-L)
    \le 2(H_1(-L)-1)H_2(-L).
 \end{aligned}
\]
The first inequality follows by expanding the difference of the product and one as a telescoping sum.
The last follows from the linear term in \(H_1(-L)\).
Writing \(Q=(W_1-1)-\lambda(W_2-1)\) gives \(\sup_{|y|=r}|Q(y)|\le 3e^{2\kappa N}\).
In (8) take \(R_0=r\) and \(b=r/4\), so the ratio there is at most \(1/2\) for large \(N\).
As \(M\ge\rho N/4\), the choice of \(\kappa\) gives
\[
                    \sup_{|y|\le r/4}|Q(y)|\ll e^{-cN}.              \tag{11}
\]

Put \(E(s)=H_1(s)-(1-\lambda)-\lambda H_2(s)\).
The coefficient of \(\prod_{\ell<k}(y-y_\ell)\) in (6) for the combination \(Q\) is \(c_k[s^k]E\).
For \(0\le k\le n\) it equals
\[
        \frac{1}{2\pi\mathrm i}\int_{|y|=r/4}
              \frac{Q(y)}{\prod_{\ell=0}^k(y-y_\ell)}\,dy .
\]
Indeed higher terms leave polynomials under the integral, the term of order \(k\) leaves a simple pole of residue equal to its coefficient, and lower terms decay at least quadratically at infinity with all their finite poles inside the contour.
Since \(c_k\ge1\) and \(r/4-1/4\ge r/8\), (11) gives \(|[s^k]E|\ll e^{-cN}(8/r)^k\).
Summing the geometric series and its derivative yields
\[
       \sup_{|s|\le S}\big(|E(s)|+r|E'(s)|\big)\ll e^{-cN}.           \tag{12}
\]
In particular \(|E'(s)|/T_1\ll e^{-cN}\) there since \(rT_1\gg N\).

<a id="circle"></a>
## The logarithmic derivatives on the circle

For \(z=e^{\mathrm i\theta}\ne-1\) put \(s=z/(1+z)^2=1/(4\cos^2(\theta/2))\).
The image of \(\nu\) has density
\[
                d\omega(s)=\frac{ds}{\pi s\sqrt{4s-1}}
                       \qquad(1/4<s<\infty),                        \tag{13}
\]
because \(ds/d\theta=s\sqrt{4s-1}\) for \(0<\theta<\pi\) and the two half circles have the same image measure.
In particular \(d\omega(s)\ge ds/(2\pi s^{3/2})\), and \(d\omega(s)\ll ds/s^{3/2}\) for \(s\ge1\).

Normalize the logarithmic derivatives by
\[
 G_i(s)=-\frac{H_i'(s)}{T_i H_i(s)}
       =\sum_\ell\frac{t_{i\ell}}{T_i(1-t_{i\ell}s)},\qquad
 g_i(z)=\frac{1-z}{1+z}G_i\left(\frac{z}{(1+z)^2}\right).
\]
In the open disk \(g_i\) is a convex combination with weights \(t_{i\ell}/T_i\) of
\[
 \frac{1-z^2}{1+2xz+z^2}
   =\frac12\left(\frac{1-\zeta z}{1+\zeta z}
                 +\frac{1-\bar\zeta z}{1+\bar\zeta z}\right),
 \quad |\zeta|=1,\quad x=\Re\zeta=1-t_{i\ell}/2 .
\]
Each summand on the right has real part \((1-|z|^2)/|1+\zeta z|^2\) or its counterpart with \(\bar\zeta\).
Thus \(g_i(0)=1\) and both \(g_i\) and \(1/g_i\) have positive real part in the disk.
For either function \(f\), its principal square root satisfies \(|f|^{1/2}\le\sqrt2\Re\sqrt f\).
Taking circular means at radii less than one and using \(\Re\sqrt{f(0)}=1\) gives a bound \(\sqrt2\) for the mean of \(|f|^{1/2}\).
Fatou's inequality gives the same bound on \(\mathbb T\), since these rational functions have radial values outside finitely many poles.
Both \(|(1+z)/(1-z)|^{1/2}\) and its reciprocal are integrable there.
Cauchy–Schwarz and (13) now give
\[
          \int\big(|G_i|^{1/4}+|G_i|^{-1/4}\big)\,d\omega\ll1.         \tag{14}
\]
Only boundary values away from the finite sets of zeros and poles are needed.

We shall also use
\[
                   \|\log^-|H_i|\|_{L^2(\omega)}\ll N .               \tag{15}
\]
Indeed for \(t=2(1-\Re\zeta)\) as above,
\[
 \log|1-ts|=\log|1+\zeta z|+\log|1+\bar\zeta z|-2\log|1+z|.
\]
Each logarithm on the right has the same finite \(L^2(\nu)\) norm by rotation and square integrability of \(\log|\theta|\) near zero.
Sum over the \(n\) factors in (5).

<a id="small"></a>
## Small values on the finite interval

We claim that
\[
                   \int_{1/4}^S\log^-|H_i|\,d\omega\ll1
                              \qquad (i=1,2).                         \tag{16}
\]
Let \(a=|1-\lambda|\), so \(a\ge\eta\) and \(\lambda\le1+a\).
Choose \(\delta=\eta/(4(1+\eta))\).
By (12) we may assume \(|E|\le\eta/4\) on this interval.
If \(|H_1|\le\delta\), then \(\lambda |H_2|\ge a/2\) and hence \(|H_2|\ge2\delta\).
If \(|H_2|\le\delta\), then \(\lambda |H_2|\le a/4\) and \(|H_1|\ge a/2\ge2\delta\).

For the same \(s\), (10) and (12) give
\[
           |H_1G_1-\beta H_2G_2|=|E'|/T_1\le \varepsilon_N,
                 \qquad \varepsilon_N\ll e^{-cN}.                   \tag{17}
\]
Take \(i\) with \(|H_i|\le\delta\) and write \(j=3-i\).
Outside the set \(|G_j|\le 2\varepsilon_N/\delta\), the term involving \(H_jG_j\) on the left of (17) has modulus at least \(\delta |G_j|>2\varepsilon_N\).
Since both coefficients in (17) are between \(1/2\) and \(2\), we obtain
\[
                      |H_i|^{-1}\le(4/\delta)|G_i/G_j| .
\]
Its positive logarithm is at most \(\log(4/\delta)+\log^+|G_i|+\log^+|G_j|^{-1}\).
Apply \(\log^+ u\le4u^{1/4}\) to the last two terms separately and use (14) to bound the integral.
The exceptional set has \(\omega\)-measure \(O(\varepsilon_N^{1/4})\) by the negative moment in (14).
Its contribution to (16) is \(O(N\varepsilon_N^{1/8})\) by Cauchy–Schwarz and (15).
On \(|H_i|>\delta\) the integrand is at most \(\log(1/\delta)\).
This proves (16).

For \(0<s<1/4\), convexity in \(t\in[0,4]\) gives
\[
          -\log(1-ts)\le \tfrac t4\big(-\log(1-4s)\big).
\]
The function \(-\log(1-4s)\) is integrable against \(s^{-3/2}ds\), by its linear decay at zero and the logarithmic singularity at \(1/4\).
Together with \(\sum_\ell t_{i\ell}\le A\), (13) and (16), this gives
\[
              \int_0^S\log^-|H_i(s)|\,\frac{ds}{s^{3/2}}\ll1 .       \tag{18}
\]

<a id="tail"></a>
## The length of the interval and the remaining tail

For \(t\ge0\), \(S>0\) and \(v=\sqrt{tS}\), the finite integral satisfies
\[
 \begin{aligned}
 -\int_0^S\log|1-ts|\,\frac{ds}{s^{3/2}}
   &=\frac{2}{\sqrt S}
       \big((1+v)\log(1+v)+(1-v)\log|1-v|\big)\\
   &\ge\frac{2}{\sqrt S}\log(1+tS).
 \end{aligned}                                                       \tag{19}
\]
At \(v=1\) use the continuous value of the second summand.
For \(t>0\) substitute \(u=\sqrt{ts}\).
An antiderivative of \(-\log|1-u^2|/u^2\) is
\[
 \frac{(1+u)\log(1+u)+(1-u)\log|1-u|}{u}.
\]
It tends to zero at zero and has equal one-sided limits at one, justifying the formula even when the interval crosses the singularity.
For \(0<v<1\) the derivative of the bracket in (19) is \(\log((1+v)/(1-v))\ge2v\), by integrating \(2/(1-v^2)\) from zero.
For \(v>1\) the same lower bound at \(1/v\) gives derivative at least \(2/v\).
These bounds dominate \(2v/(1+v^2)\), the derivative of \(\log(1+v^2)\).
Continuity proves the inequality, including \(t=0\).

Summing (19) over all factors, the negative of the integral of the logarithm is at most the integral of its negative part.
By (18) this yields
\[
                     \log H_i(-S)\ll\sqrt S .
\]
For an index attaining \(\log H_i(-L)=\kappa N\), concavity of \(u\mapsto\log H_i(-u)\) on \(u\ge0\) and its value zero at zero give
\[
                 \log H_i(-S)\ge (S/L)\kappa N .
\]
Since \(S/L=1/(64e^2)\), we conclude \(S\gg N^2\).

For each \(t>0\), substitution \(u=ts\) gives
\[
 \int_S^\infty\log^-|1-ts|\,\frac{ds}{s^{3/2}}
    =\sqrt t\int_{tS}^\infty \log^-|1-u|\,\frac{du}{u^{3/2}}
    \ll S^{-1/2}.                                                     \tag{20}
\]
Indeed the integral on the right vanishes for \(tS\ge2\).
For \(tS<2\) we have \(\sqrt t\le\sqrt{2/S}\), and the integral from zero to two is finite by linear decay at zero and logarithmic integrability at one.
The case \(t=0\) contributes zero.
The inequality \(\log^-|ab|\le\log^-|a|+\log^-|b|\), (13) and (20) bound the remaining integral by \(O(N/\sqrt S)=O(1)\).
Together with (16) we get \(\int\log^-|H_i|\,d\omega\ll1\).
By (5) the integral of \(\log|H_i|\) is \(m(\widetilde K_i)-m(K_0)=0\), since both polynomials are monic with all roots on \(\mathbb T\).
Hence
\[
 h(K_0,\widetilde K_i)
    =m(K_0)+\int\log^+|H_i|\,d\omega
    =\int\log^-|H_i|\,d\omega\ll1 .
\]
This proves the [lemma](#height).

<a id="sampling"></a>
## The second, fourth and sixth multipliers

We prove the [proposition](#statement) by supposing that (1) and (2) hold on a sequence with \(\mu\to0^+\).
The degrees \(d\) tend to infinity by positivity of the minimum through each fixed degree, so \(N\to\infty\).
All constants from here on are absolute unless marked with a subscript.

First consider a single kernel \(K=\prod_{\ell=1}^N(1+\zeta_\ell X)\).
Its normalized coefficient \(w_j\) is the expected product of \(j\) parameters sampled uniformly without replacement from the \(N\) labeled positions.
The labels distinguish repeated values.
Replacing all parameters by their negatives preserves the even multipliers, so for this calculation take
\[
 u=N^{-1}\sum_\ell\zeta_\ell\ge0,\quad x=u^2,\quad
 q_k=N^{-1}\sum_\ell\zeta_\ell^k,\quad b=x-q_2 .
\]
The conjugate pairing makes the means real and \(u\le1\).
We have
\[
 |b|=\left|N^{-1}\sum_\ell(\zeta_\ell-u)^2\right|
       \le N^{-1}\sum_\ell|\zeta_\ell-u|^2=1-x .
\]
The exact second multiplier is \(a=w_2=(Nu^2-q_2)/(N-1)=x+b/(N-1)\).
For \(j=4,6\) we use the expansion
\[
 w_j=u^j+\binom j2 u^{j-2}\frac b{N-1}
                   +O_j\big((1-x)N^{-2}\big).                       \tag{21}
\]

To prove (21), sample \(j\) labels independently with replacement and denote the product by \(Z\).
Let \(D\) be the event of distinct labels, so \(w_j-u^j=\mathbb E[(Z-u^j)\mathbf 1_D]/\mathbb P(D)\).
In inclusion-exclusion over equalities of pairs of labels, the empty set of equalities contributes zero.
Each single equality has probability \(1/N\) and conditional expectation of \(Z\) equal to \(q_2u^{j-2}\), giving the signed contribution \(bu^{j-2}/N\).
Any set of at least two distinct equalities leaves at most \(j-2\) free labels and has probability at most \(N^{-2}\).
Conditional on those equalities the labels of the resulting classes are independent uniform choices, with coincidences between classes allowed.
For class sizes \(k_1,\ldots,k_f\) the conditional expectation is \(\prod_\ell q_{k_\ell}\).
Now \(1-q_k\le k^2(1-u)\) by \(|1-\zeta^k|\le k|1-\zeta|\) and conjugate pairing.
Using \(|q_k|\le1\), telescoping against one and \(1-u^j\le j(1-u)\) bounds \(|\prod_\ell q_{k_\ell}-u^j|\) by \(O_j(1-x)\).
There are boundedly many terms for fixed \(j\), and \(\mathbb P(D)=1+O_j(N^{-1})\) by the union bound.
Dividing by this probability and replacing \(1/N\) by \(1/(N-1)\) in the main term proves (21).

If \(a=1\), the bound on \(b\) forces \(x=1\) for \(N>2\), so all parameters were identical and \(K=(1\pm X)^N\).
If this holds for either kernel in (2), the occupied second index and \(\lambda\ne0\) force it for both.
There would then be at most two outputs including \(R\).
Thus \(a_i=w_2(K_i)<1\) for both kernels.
They differ since \(\lambda\ne1\) and \(1-a_1=\lambda(1-a_2)\).
Interchanging the outputs if necessary, with \(\lambda\) replaced by \(1/\lambda\), we may assume \(0<\lambda<1\).
The survival condition is unchanged.

For either kernel \(1-a\asymp1-x\), by the exact formula for \(a\).
Substituting \(x=a-b/(N-1)\) in (21) gives
\[
 \begin{aligned}
 w_4&=a^2+4ab/(N-1)+O((1-a)N^{-2}),\\
 w_6&=a^3+12a^2b/(N-1)+O((1-a)N^{-2}).
 \end{aligned}
\]
Indeed the respective coefficients of \(xb/(N-1)\) and \(x^2b/(N-1)\) before substitution are \(6\) and \(15\), and terms quadratic in \(b/(N-1)\) are absorbed by the errors.
Writing \(S_j=(1-w_j)/(1-a)\) and \(v=b/((N-1)(1-a))=O(N^{-1})\), we obtain
\[
 \begin{aligned}
 S_4&=1+a-4av+O(N^{-2}),\\
 S_6&=1+a+a^2-12a^2v+O(N^{-2})
      =1-2a-2a^2+3aS_4+O(N^{-2}).
 \end{aligned}                                                       \tag{22}
\]
The errors are uniform even when \(a\) approaches one.

<a id="spacing"></a>
## Integer spacing and the sixth coefficient of the input

At any occupied index \(j\), (2) gives \(1-w_j(K_1)=\lambda(1-w_j(K_2))\), so the two values of \(S_j\) agree.
Since \(r_4\ne0\), the first line of (22) and integrality at index two give
\[
             \frac1{|r_2|}\le |a_1-a_2|\ll N^{-1}.                    \tag{23}
\]
For a monic polynomial \(F\) let \(p_j(F)\) denote the sum of the \(j\)-th powers of its roots with multiplicity.
Since \(R\) is reciprocal with constant term one, \(R(X)=\prod_{\alpha}(1-\alpha X)\) over its roots.
The logarithmic expansion at zero gives \(p_1(R)=0\) and \(p_2(R)=-2r_2\).
For fixed \(j\ge1\),
\[
         |p_j(R)|\le N+\sum_{|\alpha|>1}(|\alpha|^j-1)
                     \le N+e^{j\mu}-1 .
\]
The last bound follows by expanding the product of \(1+(|\alpha|^j-1)\) over the exterior roots.
Consequently \(|r_2|\asymp N\) by (23).
Expanding \(\exp(-\sum_{j\ge1}p_j(R)X^j/j)\) through degree six, with \(p_j=p_j(R)\), gives
\[
 r_6=-p_6/6+p_2p_4/8+p_3^2/18-p_2^3/48
     =r_2^3/6+O(N^2)\ne0
\]
for large \(N\).
There is no condition on the third or fifth coefficient.

The common values of \(S_4,S_6\) in (22) now give
\[
          (a_1-a_2)\big(-2-2(a_1+a_2)+3S_4\big)=O(N^{-2}).
\]
Since \(|a_1-a_2|\asymp N^{-1}\) and \(S_4=1+a_1+O(N^{-1})\), the bracket is both \(O(N^{-1})\) and \(1-a_1+O(N^{-1})\).
Thus \(1-a_i\ll N^{-1}\) for each \(i\).
The nonzero integers \(r_2(1-a_i)\) and \(r_2(a_1-a_2)\) give the lower bounds needed for
\[
  1-a_i\asymp N^{-1},\qquad
  \lambda=\frac{1-a_1}{1-a_2}\gg1,\qquad
  1-\lambda=\frac{a_1-a_2}{1-a_2}\gg1.                               \tag{24}
\]
Orient each kernel as in the lemma.
For its corresponding \(u\ge0\), \(1-u=(1-x)/(1+u)\asymp1-a_i\), and therefore \(T_i=N(1-u)\asymp1\).

<a id="support"></a>
## A large multiplicity in the cyclotomic padding

Apply [C345 v149, (2)](Yin_C_G0345_v149.md#statement) with \(B=1\) and \(j=2\le d\) to \(P\), the minimal polynomial of a nontorsion algebraic integer unit.
This gives \(p_2(P)=o(d)\).
Indeed its logarithmic house \(b_P=\max_{\alpha}\log|\alpha|\) satisfies \(0<b_P\le\mu\), so the term \(2\mu\sinh(2b_P)/(db_P)\) tends to zero, as does \(\sqrt\mu\log^2(2/\mu)\).
Since \(d\le N\) and \(|p_2(R)|=2|r_2|\gg N\), we have \(|p_2(C)|\gg N\).

Write \(C=\prod_{h\ge1}\Phi_h^{m_h}\) with \(\Phi_h\) the cyclotomic polynomial of order \(h\).
The sum \(c_h(2)\) of the squares of the primitive \(h\)-th roots satisfies
\[
            c_h(2)=\mu_{\rm Mob}(h)+2\mu_{\rm Mob}(h/2),
                   \qquad |c_h(2)|\le3 ,
\]
where \(\mu_{\rm Mob}\) is the Möbius function extended by zero off the positive integers.
Indeed the sum over all \(h\)-th roots is \(h\) if \(h\mid2\) and zero otherwise, so inversion over divisors gives the formula.
Now
\[
            \sum_h m_h c_h(2)=p_2(C),\qquad
            \sum_h m_h\varphi(h)=N-d\le N .
\]
Choose an absolute \(B\) large enough that \(3N/B\le |p_2(C)|/2\) for all sufficiently late terms of the sequence.
The orders with \(\varphi(h)>B\) contribute at most \(3N/B\) in absolute value.
There are boundedly many other orders, since a prime power \(p^a\mid h\) forces \(p^{a-1}(p-1)\le\varphi(h)\).
Some \(m_h\gg N\), so \(R\) has a nonzero root \(\xi\) of multiplicity \(\gg N\).

If \(R\) has \(s\) occupied indices and \(\xi\) has multiplicity at least \(s\), applying \((X\,d/dX)^k\) at \(\xi\) gives \(\sum_{j:r_j\ne0}j^kr_j\xi^j=0\) for \(0\le k<s\), using \(j^0=1\).
The matrix of the powers is Vandermonde on distinct indices, so all \(r_j\xi^j\) would vanish.
Thus \(s\gg N\).
Take the entire occupied set in (3).
By (24) and the bounds on the \(T_i\), the [lemma](#height) gives \(h(K_0,\widetilde K_i)\ll1\) with absolute constants.

<a id="transfer"></a>
## Passing the joint height to an integral quotient

Put \(\widetilde B_i(X)=B_i(\sigma_i X)=R\star_N\widetilde K_i\).
These polynomials are integral since the only substitutions are \(X\) and \(-X\).
We use the de Bruijn–Springer inequality \(m(U\star_N V)\le m(U)+m(V)\) for nonzero inputs and nonzero output in [Pri08, printed pp. 255–256, (1.1) and Theorem 1.1, (1.2)](../audits/literature/Pri08/readme.md#composition), with the [unsigned normalization in L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels).
I use the recorded reinspection of the original statement for complex polynomials of degree at most \(N\).
The inspection was at statement level and did not audit the source proof.
In particular the [single composition estimate](Yin_C_G0917_v193.md#transfer) gives \(0\le m(B_i)\le\mu\) since \(B_i\) is monic and \(m(K_i)=0\).

For complex \(\tau\in\mathbb T\) with \(\tau\ne-1\), apply the same inequality to \(R\) and \(K_0+\tau\widetilde K_i\).
The second input and the output have constant coefficient \(1+\tau\ne0\).
The inequality applies to this complex sum regardless of the location of its roots.
Linearity gives
\[
             m(R+\tau\widetilde B_i)
                    \le \mu+m(K_0+\tau\widetilde K_i).
\]
For fixed complex numbers \(a,b\) with \(\max(|a|,|b|)>0\), the mean of \(\log|a+\tau b|\) in \(\tau\) is \(\log\max(|a|,|b|)\) by the linear factor formula, including equality of the moduli.
For each polynomial pair the positive part is bounded on the two circles, and this inner mean is integrable since it is bounded below by the logarithm of the modulus of the first polynomial and above by a constant.
Common zeros form a finite exceptional set for the outer variable.
These facts give integrability of the negative part by Tonelli's theorem and justify interchanging the means.
The single exceptional phase has measure zero.
We conclude
\[
           h(R,\widetilde B_i)\le\mu+h(K_0,\widetilde K_i)\ll1 .       \tag{25}
\]

If some \(\sigma_i=1\), then \(P\nmid\widetilde B_i\) by (2).
If both signs are negative and \(P\) divides both reflected outputs, (2) evaluated at \(-X\) gives \(P\mid R(-X)\) since \(1-\lambda\ne0\).
The roots of \(C(-X)\) are roots of unity, so irreducibility forces \(P\mid P(-X)\).
Every conjugate \(\alpha\) of a root of \(P\) would then be paired with the distinct conjugate \(-\alpha\).
There would be at most \(d/2\) distinct squares, contradicting degree \(d\) for the square.
Thus we can choose \(i\) with \(P\nmid\widetilde B_i\).

In [C147 v304, (2)](Yin_C_G0147_v304.md#models) take numerator \(\widetilde B_i\), denominator \(R\) and the identity matrix in \(\mathrm{SL}_2(\mathbb C)\).
The quotient \(F=\widetilde B_i/R\) is nonconstant since it has poles at every root of \(P\).
Indeed the irreducible \(P\) is separable, coprime to \(C\) and coprime to the integral numerator.
All those poles are simple, nonzero and of infinite multiplicative order.
Every other pole is a root of unity.
Thus the primitive polynomial of the nontorsion poles of order one is \(D_1(F)=P\), including after any common division.
The denominator has \(m(R)=\mu\le1\) eventually, and the height there is precisely (25).
Taking \(D=D_1(F)\) gives
\[
                     \mu=m(P)\gg \exp(-24h(R,\widetilde B_i))\gg1 ,
\]
contradicting \(\mu\to0^+\).
All the constants used for records are absolute, giving the asserted uniform exclusion.

<a id="scope"></a>
## Cyclotomic examples and limits

To see the role of the surviving factor, take \(R=(1+X^q)^m\) with integers \(q,m\ge2\) and \(N=qm\) even.
For \(b=1,2\) put
\[
 t_b=\frac{b(N-1)}{N-q},\qquad
 K_b=(1+X)^{N-2}\big((1+X)^2-t_b X\big).
\]
Here \(0<t_b<4\) since \(N-q\ge N/2\).
Since \(N\ge4\), the linear coefficient \(N-t_b\) of \(K_b\) is positive, so no change of sign is needed in (5).
The remaining quadratic has the form \(1+2xX+X^2\) with \(|x|<1\), so these are kernels.
Its replacement of \((1+X)^2\) gives \(w_j(K_b)=1-t_b j(N-j)/(N(N-1))\).
At \(j=qk\) the change in the coefficient from \(R\) to \(R\star_N K_b\) is
\[
       -b\,\frac{k(m-k)}{m(m-1)}\binom mk=-b\binom{m-2}{k-1},
\]
with zero at both endpoints.
All other indices are unoccupied, and
\[
 R\star_N K_b=(1+X^q)^{m-2}\big((1+X^q)^2-bX^q\big).
\]
These two distinct integral outputs give a midpoint with \(R\).
The common monic divisor is exactly \((1+X^q)^{m-2}\), since \(X^q\) is coprime to \(1+X^q\).
After division the three polynomials in \(Y=X^q\) are \((1+Y)^2,1+Y+Y^2,1+Y^2\), so every root in \(X\) is a root of unity.
For \(q=2\) this realizes (1) without a surviving nontorsion factor.
For growing \(q\) the occupied proportion \((m+1)/(qm+1)\) tends to zero even with \(T_b=t_b\le4\) and \(\lambda=1/2\).

The support argument above uses the large second power sum at a fixed exponent.
For a growing first occupied index it supplies no uniform positive proportion of occupied indices.
The proposition leaves that case and the case \(r_4=0\) open for this method.
The [rational three-line result](Yin_C_G0345_v1036.md#statement) explains the interest in constructing the triple and supplies no premise of the proof.
The exclusion concerns one proposed construction under (1) and leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision second-and-fourth-indices

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:15 |
| status | proved |
| reason | I adopt the proposition and the joint height lemma through the final examples after R2852. I checked the normalization under independent choices of signs, the finite integral with a singular endpoint and the argument transferring the height to an original record pole. The bound for the kernels themselves assumes a positive density of matching positions. The arithmetic test supplies this density at the prescribed small indices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v3](#statement) | Uniform joint height for the oriented kernels with a positive proportion of matching indices and an exclusion with the first occupied indices two and four. |
| argument | [Joint height](#height) | Oriented multipliers and the exact density and separation hypotheses. |
| argument | [Newton expansion](#nodes) | Multiplier as a polynomial of the quadratic index. |
| argument | [Parity](#signs) | Choice of signs and control of the first parameters. |
| argument | [Comparison on a disk](#disk) | Recovering ordinary coefficients from the Newton basis. |
| argument | [Logarithmic derivatives](#circle) | Change of variable and positive and negative moment bounds. |
| argument | [Finite interval](#small) | Lower control of small values outside a small set. |
| argument | [Tail bound](#tail) | Finite integral, length of the interval and error beyond it. |
| argument | [Sampling products](#sampling) | Expansions for the second, fourth and sixth multipliers. |
| argument | [Integer spacing](#spacing) | Consequences for the original sixth coefficient and the two orientations. |
| argument | [Support density](#support) | Multiplicity in the cyclotomic padding. |
| argument | [Output measure](#transfer) | Szegő composition and a surviving nontorsion pole. |
| argument | [Examples](#scope) | Sharp limitations in the cyclotomic case. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Kernel normalization. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#transfer) | Composition inequality. |
| dependency | [C147 v293](Yin_C_G0147_v293.md#cost) | Joint height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and retention of degree. |
| dependency | [C345 v149](Yin_C_G0345_v149.md#statement) | Trace at a fixed power. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Nontorsion pole estimate. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen at the center. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md#composition) | Theorem 1.1 at printed p. 256. |
| dependency | [L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Earlier normalization of the coefficient product. |
| support | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Reason for seeking three directions. |
| review | [R2852](../audits/reviews/Yin_R_G2852_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-second-and-fourth-indices)
