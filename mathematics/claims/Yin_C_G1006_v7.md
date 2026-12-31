---
author: Yin
---

# Bounding signed cyclotomic multiplicities from initial agreement of logarithmic derivatives

<a id="origin"></a>
## The degree after clearing a signed product

On 31 December 2026 UTC I developed this conditional argument for Sheng Yin in the [investigation of late power sums](../strategies/Yin_S_G0072.md#late) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [recovery problem in C1006 v3](Yin_C_G1006_v3.md#rank) distinguishes finding a recurrence from identifying its multiplicities.
Here we assume integer weights constant on each primitive order and initial agreement through a fixed fraction of the degree.
To apply the [integral comparison in C345 v961](Yin_C_G0345_v961.md#statement) one still needs to bound the degrees on both sides after clearing negative multiplicities.
For the large orders we integrate the real parts on disjoint arcs.
For the small orders we estimate Fourier coefficients at positive frequencies on a second circle and separate the contributions from large multiples.

<a id="statement"></a>
## A bound for the total multiplicity and a conditional exclusion

Use natural logarithms, probability arclength \(d\nu(t)=dt/(2\pi)\) on \(\mathbb R/(2\pi\mathbb Z)\) and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
      m\left(b\prod_i(z-\beta_i)\right)
         =\log|b|+\sum_i\log^+|\beta_i|,\qquad
      b\ne0,\qquad \log^+v=\log\max(1,v)\quad(v\ge0).
\]
Count roots with multiplicity.
Write \(\ell(F)\) for the sum of absolute coefficients, \(\|F\|_\infty\) for the supremum of a polynomial on the unit circle, \(\theta=z\,d/dz\) and \(T_F=-\theta F/F\).
If \(F(0)=1\), write \(F=\prod_i(1-x_i z)\) with \(x_i=\beta_i^{-1}\).
Then \(m(F)=\sum_i\log^+|x_i|\) by the root formula including the leading coefficient, and
\[
           T_F(z)=\sum_i\frac{z}{\beta_i-z},\qquad
           [z^j]T_F=\sum_i x_i^j\quad(j\ge1).
\]

Let \(P\) run through [monic strict records](Yin_C_G0933_v35.md#records) of degree \(d\) with \(\mu=m(P)\to0^+\).
Thus \(P\in\mathbb Z[z]\) attains the least positive logarithmic measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
By C933 v35, (9) and the ensuing argument, eventually \(d\to\infty\), \(P\) is irreducible and reciprocal, and \(P(0)=1\).
Work on this tail.
In particular \(T=T_P\) satisfies \([z^j]T=\sum_{P(\alpha)=0}\alpha^j\) for every \(j\ge1\) by inversion of the root list.

Fix \(1/2<a<4/7\), \(\kappa>0\) and \(K>0\), and set \(B=\lceil d^a\rceil\), \(L=\log d\).
Take \(Q=1\) or a squarefree noncyclotomic polynomial \(Q\in\mathbb Z[z]\), with
\[
             Q(0)=1,\qquad \deg Q\le2B,\qquad m(Q)\le2\mu .
\]
Let \(\Omega_n\) be the primitive \(n\)-th roots of unity and \(\varphi(n)=|\Omega_n|\).
For finitely supported integers \(c_n\) indexed by \(n\ge1\), put
\[
 \begin{aligned}
 \mathcal N&=\{n\ge1\mid c_n\ne0\},\qquad
 \Omega=\bigcup_{n\in\mathcal N}\Omega_n,\qquad
 |\Omega|=\sum_{n\in\mathcal N}\varphi(n)\le2B,\\
 C(z)&=\sum_{n\in\mathcal N}c_n\sum_{\zeta\in\Omega_n}
                  \frac{z}{\zeta-z},\qquad R=T_Q+C .
 \end{aligned}                                                       \tag{1}
\]
Suppose \(R=A_0/D_0\) with integral polynomials \(A_0,D_0\), where \(D_0(0)=1\), \(D_0\) is squarefree, \(Q\mid D_0\) and \(D_0\) vanishes on \(\Omega\).
Assume
\[
     \log^+\ell(A_0)+\log^+\ell(D_0)\le K\sqrt B\,L,\qquad
     k=\operatorname{ord}_0(T-R)\ge\kappa d .                        \tag{2}
\]
The poles of \(R\) are simple by (1).
The order \(k\) is finite eventually since the noncyclotomic irreducible \(P\) of degree \(d>2B\) has no root in common with \(Q\) or the cyclotomic factors in (1).

Under these assumptions the degree counted with absolute multiplicities satisfies
\[
                  \boxed{\quad S_c=\sum_{n\in\mathcal N}
                         \varphi(n)|c_n|\ll d .\quad}                \tag{3}
\]
The constants in the proof may depend on \(a,\kappa,K\).
Consequently no such choices satisfying (1)–(2) exist along a sequence of shrinking strict records.
The degree bound on \(Q\), the common weights on each primitive order and the proportional length of agreement are hypotheses of this exclusion.

<a id="factors"></a>
## Cyclotomic factors with constant coefficient one

Use the [primitive root factorization and integrality in Bel17, p. 3 and Theorem 7, p. 6](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
With \(\Phi_n\) monic define
\[
 \Psi_n(z)=\prod_{\zeta\in\Omega_n}(1-z/\zeta)
           =\Phi_n(z)/\Phi_n(0),\qquad
                  1-z^m=\prod_{n\mid m}\Psi_n(z).
\]
The monic factorization of \(z^m-1\) gives \(\Phi_n(0)=\pm1\), so each \(\Psi_n\) is integral with constant term one and \(m(\Psi_n)=0\).
In particular \(\Psi_1=1-z\).
Write
\[
         J=\prod_{n\in\mathcal N}\Psi_n,\qquad
         D=QJ,\qquad A=DR .
\]
Then \(J\) is squarefree and
\[
       A=-J\theta Q+\sum_{n\in\mathcal N} c_n Q(J/\Psi_n)(-\theta\Psi_n),
       \qquad
       \deg A\le\deg D\le4B,\qquad m(D)=m(Q).
\]
Allow \(A=0\) with degree \(-\infty\).
We use \(Q,J\) separately for estimates on squarefree polynomials.
Any extra factors in the presentation \(A_0/D_0\) enter only through the following integral bound.

Set \(I=\int\log^+|R(e^{it})|\,d\nu(t)\).
Write \(\log^-v=\max(0,-\log v)\) for \(v>0\).
By the [circle formula of Hay59, Part I, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), the mean of \(\log|D_0|\) equals \(m(D_0)\ge0\), including boundary zeros.
It follows that
\[
    I\le\log^+\ell(A_0)+\int\log^-|D_0|\,d\nu
       \le\log^+\ell(A_0)+\log^+\ell(D_0)\le K\sqrt B L.              \tag{4}
\]

<a id="moments"></a>
## Reflected power sums and boundary logarithms

Let \(F\) be any of \(P,Q,J\) and put \(h=\deg F\).
In each case \(F\) is squarefree, integral and of constant coefficient one with \(m(F)\le1\) eventually.
We may omit \(F=1\) in the estimates since its logarithm and power sums vanish.
For \(F=\prod_i(1-x_i z)\), set \(w_i=x_i/\max(1,|x_i|)^2\) and \(s_j(F)=\sum_i w_i^j\).
Use the [squarefree layer calculation of C1004 v5](Yin_C_G1004_v5.md#moments) at \(\rho=1-1/d\).
The reversed polynomial is monic integral and squarefree, so its discriminant has modulus at least one.
For distinct indices
\[
 |1-\rho w_i\overline{w_l}|
 \ge\sqrt\rho\, |1-w_i\overline{w_l}|
 \ge\sqrt\rho\,\frac{|x_i-x_l|}{\max(1,|x_i|)\max(1,|x_l|)} .
\]
Indeed the first inequality follows on squaring, and reflection gives equality in the second for points on opposite sides of the circle.
For two points on the same side the difference of the squares after removing \(\rho\) is \((1-|w_i|^2)(1-|w_l|^2)\).
Summing the negative logarithms over ordered pairs and charging the diagonal at most \(L\) per point gives
\[
 \sum_{j\ge1}\frac{\rho^j}{j}|s_j(F)|^2
       \le hL+\tfrac12 h(h-1)|\log\rho|+2h\,m(F)\ll hL.             \tag{5}
\]
Here \(h\le d\) eventually.
In particular \(|s_j(F)|\ll\sqrt{jdL}\) for \(1\le j\le d^{3/10}\).

Let \(\mathcal P_y\) denote averaging against the Poisson kernel
\[
       K_y(t)=\frac{1-e^{-2y}}{|1-e^{-y+it}|^2}
\]
with respect to \(\nu\).
It has mean one and Fourier multipliers \(e^{-|j|y}\) by geometric expansion.
On the boundary \(\log|F(z)|=m(F)+\sum_i\log|1-w_i z|\).
The [linear factor formula in C1006 v3](Yin_C_G1006_v3.md#sublist) replaces \(w_i\) by \(e^{-y}w_i\) under this averaging, including when \(|w_i|=1\).
For \(1/d\le y\le1\), Cauchy–Schwarz with (5) gives
\[
 \|\mathcal P_y\log|F|\|_\infty
 \le m(F)+O(\sqrt{hL})
           \left(\sum_{j\ge1}\frac{(e^{-2y}/\rho)^j}{j}\right)^{1/2}
 \ll\sqrt h\,L ,
\]
since \(e^{-2/d}/\rho\le1-1/(2d)\) eventually.
The inequality \(|1-w|\le e^{y/2}|1-e^{-y}w|\) for \(|w|\le1\), applied at \(y=1/d\), now gives \(\log\|F\|_\infty\ll\sqrt h\,L\).
Since \(\log^-|F|=\log^+|F|-\log|F|\), addition for \(D=QJ\) yields
\[
     \log\|D\|_\infty+\|\mathcal P_y\log^-|D|\|_\infty
                     \ll\sqrt B L\qquad(1/d\le y\le1).               \tag{6}
\]

<a id="green"></a>
## The error inside the circle

For \(F(0)=1\) define
\[
 G_F(z)=\sum_{F(\xi)=0,\ |\xi|<1}
           \log\left|\frac{1-\bar\xi z}{z-\xi}\right|\qquad(|z|<1).
\]
Use \(+\infty\) at the singularities.
The identity \(|1-\bar\xi z|^2-|z-\xi|^2=(1-|z|^2)(1-|\xi|^2)\) gives nonnegativity.
As in [C1004 v10, (5)](Yin_C_G1004_v10.md#height), at \(z=e^{-y+it}\) off the zeros,
\[
 \mathcal P_y\log|F|(t)-\log|F(z)|=G_F(z),\qquad
 \int G_F(e^{-y+it})\,d\nu(t)
        =\sum_{|\xi|<1}\min(y,-\log|\xi|)\le m(F).                   \tag{7}
\]
Indeed on the boundary an interior factor \(z-\xi\) has the modulus of \(1-\bar\xi z\).
A factor with \(|\xi|\ge1\) has its own log modulus as Poisson extension.
Taking circular means of each factor proves the second equality.
The same reasoning by factors gives the polynomial upper bound \(\log|Y(z)|\le\mathcal P_y\log|Y|(t)\) for any nonzero polynomial \(Y\), allowing zeros at zero and using \(\log0=-\infty\).

We record two uniform derivative estimates for circles of radius \(0<r\le1\).
First, for every polynomial \(F\) of constant term one,
\[
       \int|\Re T_F(re^{it})|\,d\nu(t)\le\deg F .                     \tag{8}
\]
For \(z=re^{it}\) and \(\xi=|\xi|e^{i\gamma}\) with \(|\xi|>r\), the real part of \(z/(\xi-z)\) is
\((K_{\log(|\xi|/r)}(t-\gamma)-1)/2\).
For \(|\xi|<r\) it is \(-(K_{\log(r/|\xi|)}(t-\gamma)+1)/2\).
At equality it is \(-1/2\) almost everywhere.
Each contribution has absolute integral at most one.

Second, the [half moment argument of C904 v337](Yin_C_G0904_v337.md#derivative) applied to \(P(rz)\) gives
\[
       \int |T(re^{it})/d|^{1/2}\,d\nu(t)\le4 .
\]
Indeed, writing \(z=re^{it}\), the term \(z/(\xi-z)\) is \(-1/(1-(\xi/r)e^{-it})\) for \(|\xi|\le r\), and \(1/(1-(r/\xi)e^{it})-1\) otherwise.
For either nonempty group the average \(H(w)\) of the fractions \(1/(1-xw)\) with \(|x|\le1\) has positive real part in the disk and \(H(0)=1\).
There \(|H|^{1/2}\le\sqrt2\Re\sqrt H\), so circle means and Fatou's lemma bound the boundary half moment by \(\sqrt2\).
After division by \(d\) the two groups and the constant term together cost at most \(2\sqrt2+1\).
Thus the mean of \(\log^+|T|\) is \(O(L)\) at every such radius.
For \(1/d\le y\le1\), \(\|\mathcal P_y\log^+|T|\|_\infty\ll L\) as well, by \(\|K_y\|_\infty\ll d\) and concavity applied to \(2\log(1+|T/d|^{1/2})\).

Put \(H_A=\log^+\|A\|_\infty\).
Apply the polynomial upper bound to \(z^{-k}PD(T-R)\), a nonzero polynomial since \(PD(T-R)=-D\theta P-PA\) has order \(k\) at zero.
Subtract the identities (7) for \(P,D\).
On the boundary use \(\log|T-R|\le\log2+\log^+|T|+H_A+\log^-|D|\).
Since \(G_D=G_Q\), (6) gives
\[
       \log|(T-R)(e^{-y+it})|
       \le -ky+\lambda_1(H_A+\sqrt B L)+G_P(e^{-y+it})+G_Q(e^{-y+it})
                 \qquad(1/d\le y\le1) .                             \tag{9}
\]
Pointwise estimates here apply away from the finitely many singularities.

We explain why \(H_A\ll\sqrt B L\) even if the given denominator \(D_0\) has unused factors.
For \(0<v\le1\), Poisson averaging of
\(\log|A|\le\log^+|R|+\log^+|D|\) on the boundary gives
\[
                  H_A\le4Bv+O(I/v+\sqrt B L).
\]
Indeed the Poisson kernel costs \(O(1/v)\) on the first term.
The maximum at radius one is at most \(e^{4Bv}\) times the maximum at \(e^{-v}\) by applying the maximum modulus principle to the reversal at degree \(4B\).
If \(A=0\) the bound is immediate.
Taking \(v=B^{-1/4}\) and using (4) gives \(H_A\ll B^{3/4}L\).

The degree of \(PD(T-R)\) gives \(k\le d+4B\).
Take \(y=\lambda_2 B^{3/4}L/k\) with \(\lambda_2\) large enough for the first two terms of (9) to have nonpositive sum.
This lies in \([1/d,1]\) eventually, and \(By\ll B^{7/4}L/d=o(1)\) since \(a<4/7\).
By (7) the mean of \(\log^+|T-R|\) on this circle is at most \(\mu+m(Q)\).
The derivative estimate therefore bounds the mean of \(\log^+|R|\) there by \(O(L)\).
Passing to radius one costs at most \((\deg A+\deg D)y\) for \(R\ne0\).
Indeed the radial derivative of \(\log|F|\) with respect to the logarithm of the radius equals \(-\Re T_F\).
The proof of (8) applies to any nonzero polynomial, with a zero at zero contributing one to the absolute integral per occurrence.
Integrate along radii excluding the finitely many angles of zeros and poles, use (8) for numerator and denominator, and use that taking positive parts is Lipschitz with constant one.
Consequently \(I\ll L\), including \(I=0\) for \(R=0\).
Taking \(v=B^{-1/2}\) in the numerator estimate and returning to (9) proves
\[
 \boxed{\quad
     \log|(T-R)(z)|\le-ky+O(\sqrt B L)+G_P(z)+G_Q(z),
            \quad z=e^{-y+it},\quad 1/d\le y\le1 .
 \quad}                                                               \tag{10}
\]

<a id="separation"></a>
## Separating the primitive roots on most arcs

Let \(\omega(n)\) be the number of distinct prime divisors and \(\tau(n)\) the number of positive divisors of \(n\).
Inclusion and exclusion on the prime divisors gives
\[
        n/\varphi(n)=\prod_{p\mid n}\frac p{p-1}
            \le\prod_{i=1}^{\omega(n)}\frac{i+1}{i}
            =1+\omega(n)\le1+\log n/\log 2 .
\]
This holds also for \(n=1\).
For \(n\in\mathcal N\), \(\varphi(n)\le2B\) first implies \(\sqrt n\ll B\), since \(1+\log n/\log 2\ll\sqrt n\).
Thus \(\log(2n)\ll L\) uniformly over the orders present, and
\[
         n/\varphi(n)\ll L,\qquad
         \sum_{n\in\mathcal N} n\ll BL .                              \tag{11}
\]

Take \(y=d^{-3/5}\) and fix \(H>4\) independently of \(d\).
Use circular distance between angles in radians.
Call a point \(\zeta\in\Omega\) isolated if its distance from every other point of \(\Omega\) is at least \(Hy\).
For \(n,m\in\mathcal N\), consider all pairs of \(n\)-th and \(m\)-th roots of unity and count only nonzero angular differences of distance less than \(Hy\).
The differences form a grid of spacing \(2\pi/\operatorname{lcm}(n,m)\), with \(\gcd(n,m)\) pairs at each grid point.
Indeed the difference homomorphism on the two cyclic groups has kernel of size \(\gcd(n,m)\) and image the group of order \(\operatorname{lcm}(n,m)\).
After omitting zero there are at most \(2\lfloor Hy\operatorname{lcm}(n,m)/(2\pi)\rfloor\) such grid points.
Thus the pair count is \(O(Hynm)\), including when \(m=n\).
Restricting to primitive roots and summing over \(m\) bounds the fraction of nonisolated points of \(\Omega_n\) by
\[
       O\left(Hy\,\frac n{\varphi(n)}\sum_{m\in\mathcal N}m\right)
                    =O(HByL^2)=o(1) .                                \tag{12}
\]
The bound is uniform in \(n\) for each fixed \(H\).

<a id="arcs"></a>
## Integrating the signed sum on disjoint arcs

On \(|z|=e^{-y}\) discard the angles where \(G_P(z)+G_Q(z)>ky/4\) and any singularities.
Denote the discarded set by \(\mathcal E\).
By (7), \(\nu(\mathcal E)\ll1/(ky)\).
Since \(\sqrt B L=o(ky)\), (10) gives \(|T-R|\le e^{-ky/2}\) off \(\mathcal E\) eventually.
By \(C=T-T_Q-(T-R)\) and (8),
\[
                \int_{\mathcal E^c}|\Re C(e^{-y+it})|\,d\nu(t)
                        \le d+\deg Q+e^{-ky/2}\ll d.                 \tag{13}
\]

Center an arc of angular radius \(y\) at each isolated point.
These arcs are disjoint.
At most \(2\pi\nu(\mathcal E)/y=O(1/(ky^2))=O(d^{1/5})\) of them lose more than half their angular length.
For every \(n>d^{6/25}\) in \(\mathcal N\), (11) gives \(\varphi(n)\gg d^{6/25}/L\).
Hence by (12) a fraction \(1-o(1)\) of the primitive points of each such order have isolated arcs with at least half the length remaining.
Retain exactly these arcs for orders \(n>d^{6/25}\), with \(\mathcal E\) removed, and denote their centers by \(\Lambda\) and their remaining sets by \(I_\zeta\) for \(\zeta\in\Lambda\).

For \(\zeta=e^{i\gamma_\zeta}\in\Omega_n\) write \(c(\zeta)=c_n\).
The real weights in (1) give
\[
       2\Re C(e^{-y+it})
          =\sum_{\eta\in\Omega}c(\eta)
                           \big(K_y(t-\gamma_\eta)-1\big).
\]
On \(I_\zeta\), the central kernel \(K_y(t-\gamma_\zeta)\) is bounded below by an absolute positive constant times \(1/y\).
This follows from the formula for \(K_y\) and \(|t-\gamma_\zeta|\le y\) modulo \(2\pi\).
Its integral on \(I_\zeta\) is therefore at least an absolute \(b_0>0\).
For every fixed \(\eta\in\Omega\), all the other retained arcs lie at distance at least \((H-1)y\) from \(\eta\).
Disjointness gives
\[
  \sum_{\zeta\in\Lambda,\ \zeta\ne\eta}
          \int_{I_\zeta} K_y(t-\gamma_\eta)\,d\nu(t)
       \le \int_{(H-1)y\le |t|\le\pi}K_y(t)\,d\nu(t)\ll 1/H ,
\]
using \(K_y(t)\ll y/(y^2+t^2)\) for \(|t|\le\pi\).
The union has measure \(O(By)\), which controls the constant terms.

On \(I_\zeta\) isolate the central kernel and use
\[
 |c(\zeta)|K_y(t-\gamma_\zeta)
 \le 2|\Re C(e^{-y+it})|+S_c+
       \sum_{\eta\in\Omega,\ \eta\ne\zeta}|c(\eta)|K_y(t-\gamma_\eta).
\]
Integrating, summing over \(\zeta\) and using (13) gives
\[
       b_0\sum_{\zeta\in\Lambda}|c(\zeta)|
              \ll d+(1/H+By)S_c .
\]
Each large order has at least half its points retained eventually, with the same absolute weight at every point.
For a constant \(\lambda_3\) independent of \(H\), this proves
\[
       \sum_{n>d^{6/25}}\varphi(n)|c_n|
                   \le \lambda_3 d+\lambda_3(1/H+By)S_c .                       \tag{14}
\]
The starting degree in (14) may depend on \(H\).

<a id="fourier"></a>
## Low positive frequencies on a second circle

Put \(h_0=L^2/\sqrt d\).
Choose \(y_0\in[h_0,2h_0]\) so that \(r_0=e^{-y_0}\) differs from every root modulus of \(P\) and \(Q\) by at least \(d^{-4}\).
The available interval of radii has length comparable to \(h_0\), and the excluded intervals have total length \(O((d+2B)d^{-4})=o(h_0)\).

For an interior root \(\xi\) of depth \(v=-\log|\xi|<y_0/2\), the distance to the chosen circle is \(\gg y_0\).
The identity used in (7) gives on this circle
\[
    \log\left|\frac{1-\bar\xi z}{z-\xi}\right|
       =\tfrac12\log\left(1+
          \frac{(1-|z|^2)(1-|\xi|^2)}{|z-\xi|^2}\right)
       \ll v/y_0 .
\]
There are at most \(2(\mu+m(Q))/y_0\) roots of depth at least \(y_0/2\) in the two lists together.
Each contributes at most \(\log(2d^4)\) by the choice of radius.
Thus \(G_P+G_Q\ll L/y_0\) uniformly.
Both \(L/y_0\) and \(\sqrt B L\) are \(o(ky_0)\), so (10) gives
\[
                   \max_{|z|=r_0}|T-R|\le e^{-ky_0/2}.               \tag{15}
\]

For \(F=P,Q\) and \(j\ge1\) set
\[
       b_j(F)=r_0^{-j}\int T_F(r_0 e^{it})e^{-ijt}\,d\nu(t).
\]
A root \(\beta\) with \(|\beta|>r_0\) contributes \(\beta^{-j}\), by the geometric series of \(z/(\beta-z)\) at zero.
For \(|\beta|<r_0\) use \(-\sum_{l\ge0}(\beta/z)^l\), which has only nonpositive frequencies.
Consequently
\[
        b_j(F)=\sum_{|\beta_i|>r_0}x_i^j,\qquad
        |b_j(F)-s_j(F)|
            \le m(F)/y_0+2j\,m(F)e^{jy_0}.                          \tag{16}
\]
Indeed each omitted root has depth greater than \(y_0\) and its reflected contribution has modulus at most one.
Among retained roots only \(1<|x_i|<e^{y_0}\) require correction.
For \(u=\log|x_i|>0\) the difference has modulus \(e^{ju}-e^{-ju}\le2jue^{jy_0}\).
This uses reciprocal roots for \(Q\) without any assumption of reciprocity of \(Q\).

All poles of \(C\) are on the unit circle.
Thus \(C_j=[z^j]C\) is its \(j\)-th Fourier coefficient at \(r_0\) multiplied by \(r_0^{-j}\).
Since \(C=T-T_Q-(T-R)\), (15) gives
\[
       |C_j-b_j(P)+b_j(Q)|\le e^{jy_0-ky_0/2}.
\]
For \(1\le j\le d^{3/10}\) we have \(jy_0=o(1)\) uniformly.
Using (5) and (16), with \(1/y_0\le\sqrt d/L^2\), proves
\[
                   |C_j|\ll\sqrt{jdL}
                       \qquad(1\le j\le d^{3/10}).                   \tag{17}
\]

<a id="divisors"></a>
## Recovering the small orders in the presence of large multiples

Write
\[
        U=\prod_{n\ge1}\Psi_n^{c_n}
          =\prod_{m\ge1}(1-z^m)^{e_m},\qquad
        e_m=\sum_{m\mid v}\mu_{\rm M}(v/m)c_v ,
\]
where \(\mu_{\rm M}\) is the Möbius function, zero off the squarefree integers and \((-1)^{\omega(l)}\) at a squarefree integer \(l\).
All products and sums over these supports are finite.
Indeed \(\sum_{q\mid l}\mu_{\rm M}(q)\) is one for \(l=1\) and zero otherwise by expansion over the prime divisors.
This identity gives \(c_n=\sum_{n\mid m}e_m\), which proves the product formula by the factorization of \(1-z^m\).
Taking the negative logarithmic derivative with \(\theta\) yields
\[
      C=-\theta U/U,\qquad
      C_j=\sum_{m\mid j} m e_m,\qquad
      m e_m=\sum_{j\mid m}\mu_{\rm M}(m/j) C_j .                     \tag{18}
\]
The sign and the factor \(m\) follow from \(T_{1-z^m}=m z^m/(1-z^m)\).
These are the signed product identities of [C1004 v2, (5)](Yin_C_G1004_v2.md#classes) with our convention for \(T_F\).

Put \(V_0=d^{3/10}\) and \(W_0=d^{6/25}\).
From (17)–(18),
\[
 \sum_{m\le V_0}m|e_m|
      \le\sum_{j\le V_0}|C_j|\lfloor V_0/j\rfloor
      \ll \sqrt{dL}\,V_0^{3/2}=o(d).                                \tag{19}
\]
Use \(\sum_{n\mid m}\varphi(n)=m\), obtained by partitioning the \(m\)-th roots of unity by exact order.
In \(\sum_{n\le W_0}\varphi(n)|c_n|\), the contribution from \(m\le V_0\) in \(c_n=\sum_{n\mid m}e_m\) is at most (19).
For the rest use the formula for \(e_m\) in terms of \(c_v\).
The resulting absolute bound is
\[
 \sum_{\substack{v\in\mathcal N\\v>V_0}}
       |c_v|\sum_{\substack{m\mid v\\m>V_0}}
                       \sum_{\substack{n\mid m\\n\le W_0}}\varphi(n)
       \le \sum_{\substack{v\in\mathcal N\\v>V_0}}
                          |c_v|\,W_0\tau(v)^2 .                       \tag{20}
\]
For (20) each of the two divisor sums has at most \(\tau(v)\) terms and \(\varphi(n)\le W_0\).
We use \(\tau(v)\ll_\epsilon v^\epsilon\) for each \(\epsilon>0\).
For \(p^\epsilon\ge2\) one has \(l+1\le p^{\epsilon l}\) for \(l\ge0\), and for each of the finitely many smaller primes the ratios \((l+1)/p^{\epsilon l}\) are bounded.
Multiply over the prime powers in \(v\).
Taking \(\epsilon=1/20\) and using (11), we obtain
\[
        \frac{W_0\tau(v)^2}{\varphi(v)}
             \ll L\, d^{6/25}v^{-9/10}
             \le L\,d^{-3/100}=o(1)\qquad(v>V_0,\ v\in\mathcal N).
\]
Thus (20) is \(o(S_c)\), with the bound interpreted as zero for empty support.
We have proved
\[
        \sum_{n\le W_0}\varphi(n)|c_n|\le o(d)+o(1)S_c .
\]
Choose \(H\) in (14) large enough for \(\lambda_3/H<1/4\), then take \(d\) large with this \(H\) fixed.
Since \(By=o(1)\), adding the two bounds and absorbing the terms in \(S_c\) proves (3).

<a id="comparison"></a>
## Clearing the signed product

Write
\[
 U_+=\prod_{c_n>0}\Psi_n^{c_n},\qquad
 U_-=\prod_{c_n<0}\Psi_n^{-c_n},\qquad
 X=P U_-,\qquad Y=Q U_+ .
\]
Both \(U_\pm\) are integral polynomials of constant term one and measure zero, with \(\deg U_++\deg U_-=S_c\).
Therefore \(X,Y\) are integral of constant term one, \(d\le D_*=\max(\deg X,\deg Y)\ll d\) and
\[
       0<m(X)+m(Y)=\mu+m(Q)\le3\mu\longrightarrow0 .
\]
By (18) the rational function \(X/Y=P/(QU)\) has
\[
              -\theta(X/Y)/(X/Y)=T-R .
\]
If \(X/Y=1+bz^l+O(z^{l+1})\) with \(l>0\) and \(b\ne0\), its negative logarithmic derivative starts with \(-lbz^l\).
The finite order in (2) consequently gives \(l=k\) and \(z^k\mid X-Y\).

Apply [C345 v961, (2)](Yin_C_G0345_v961.md#statement) for [integral pairs](Yin_C_G0345_v961.md#integer) with its two inputs \(X,Y\), degree bound \(D_*\), approximation polynomials both one and joint height bound zero.
Take its order parameter equal to \(k\).
By (2) and (3) there is a fixed \(\delta>0\) with \(k\ge\delta D_*\) throughout the tail.
The comparison implies cancellation of every noncyclotomic irreducible factor with multiplicity.
In particular the noncyclotomic irreducible divisor \(P\) of \(X\) would have to divide \(Y\).
This is impossible since \(U_+\) has only torsion roots and \(\deg Q<d\).
This proves the conditional exclusion.

<a id="limits"></a>
## Scope of the argument

The estimate on the arcs uses real weights constant on whole primitive orders.
The final comparison uses their integrality to produce the two integer polynomials.
The two cutoffs in (19)–(20) allow a contribution from orders above the Fourier range to every smaller divisor.
The proof assumes the representation (1) and the height and initial agreement in (2).
It leaves open how to supply these hypotheses from a general late linear dependence.

## Assessment history

### Decision total-weight-test

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:19 |
| status | proved |
| reason | I adopt (1)–(3) and the conditional exclusion after R3004. I checked the two cutoffs in the recovery of the small orders, the exceptional arc count at every large order, the sum of all tails and the actual degrees after clearing negative multiplicities. The signed Euler identity was checked directly. The earlier digest of C1004 v2 predates the row sum correction recorded at its assessment, which does not enter that identity. The integer weights, proportional agreement and common denominator remain hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v7](#statement) | The total absolute degree from signed cyclotomic multiplicities is at most linear in the degree of the record under the specified conditions, which exclude the resulting representation. |
| argument | [Normalized factors](#factors) | Constant coefficients and the signs of logarithmic derivatives. |
| argument | [Reflected sums](#moments) | Bounds on the initial frequencies and the circle logarithms. |
| argument | [Interior comparison](#green) | Control of errors at two radii. |
| argument | [Large orders](#separation) | Counting nearby fractions of distinct orders. |
| argument | [Disjoint arcs](#arcs) | Estimating the central kernels and the other tails. |
| argument | [Lower frequencies](#fourier) | Accounting for omitted interior poles. |
| argument | [Smaller orders](#divisors) | Two cutoffs in the divisor sums. |
| argument | [Integral pair](#comparison) | Removing the signed product with linear total degree. |
| argument | [Scope](#limits) | Required weight and agreement assumptions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots and the integral cyclotomic factorization. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Reflected moments and coefficient bounds. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#sublist) | Poisson averages of linear factors. |
| dependency | [C1004 v10](Yin_C_G1004_v10.md#height) | Interior pole terms. |
| dependency | [C904 v337](Yin_C_G0904_v337.md#derivative) | Half moment of a logarithmic derivative. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#classes) | Formal Euler identities. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#statement) | Cancellation under proportional initial agreement. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#integer) | Integral pair specialization. |
| review | [R3004](../audits/reviews/Yin_R_G3004_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-total-weight-test)
