---
author: Yin
---

# The weight of the single noncyclotomic factor in a rational approximation to record power sums

<a id="origin"></a>
## Recovering a multiplicity from the order of agreement

On 31 December 2026 UTC the main agent for Sheng Yin delegated this mathematical development under [S72](../strategies/Yin_S_G0072.md#late) and the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed surrounding interior roots by disjoint circles, counting roots of the record there and testing the two smallest counts by one resultant.
I derive the required estimates below using the reflected moments at a radius chosen from the record degree and Poisson averages of the normalized discrepancy.
The [late interval test in C1006 v3](Yin_C_G1006_v3.md#limits) leaves the multiplicities of a recurrence in question.
Here we assume bounds on the denominator and numerator and an order of agreement at the origin.

<a id="statement"></a>
## A conditional dichotomy for the weights

Use natural logarithms, \(\log^+t=\log\max(1,t)\) for \(t\ge0\), \(\theta=z\,d/dz\) and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
       m\left(b\prod_i(z-\alpha_i)\right)
             =\log|b|+\sum_i\log^+|\alpha_i|,\qquad b\ne0 .
\]
Count roots with multiplicity and write \(\ell(F)\) for the sum of the absolute values of the coefficients of \(F\).
Use \(\deg 0=-\infty\) and \(\log 0=-\infty\).

Let \(P\) run through monic integer polynomials of degree \(d\) with \(P(0)=1\) and \(\mu=m(P)\to0^+\).
Suppose each \(P\) is a [strict record in the sense of C933 v35, (9)](Yin_C_G0933_v35.md#records).
Thus \(\mu\) is the smallest positive measure among all nonzero integer polynomials of degree at most \(d\) and is strictly below the minimum through degree \(d-1\).
Fix \(1/2<a<4/7\) and put \(B=\lceil d^a\rceil\), \(L=\log d\) and \(T=-\theta P/P\).

Suppose that along this sequence \(D_0\in\mathbb Z[z]\) is squarefree with constant term one, leading coefficient \(\pm1\) and degree \(N\le2B\).
Suppose it has one noncyclotomic irreducible factor \(Q\), normalized by \(Q(0)=1\), and all roots of \(D_0/Q\) are roots of unity.
Assume
\[
             m(D_0)=m(Q)\le(1+o(1))\mu .
\]
Let \(A_0\in\mathbb Z[z]\) satisfy
\[
 \deg A_0\le N,\qquad A_0(0)=0,\qquad \log^+\ell(A_0)\ll\sqrt B\,L .
\]
Suppose
\[
        R=A_0/D_0,\qquad k=\operatorname{ord}_0(T-R)\gg d/L .
\]
The order is the first nonzero Taylor index, with value \(+\infty\) for the zero function.
The implied constants are uniform along the sequence.
For each root \(x\) of \(D_0\) put \(c_x=-A_0(x)/(xD_0'(x))\), including zero weights at cancellations.

Then for all sufficiently large \(d\) exactly one of the following holds in \(\mathbb Z[z]\).
\[
 \begin{aligned}
        Q\mid A_0 &\qquad\text{and}\qquad c_x=0\quad(Q(x)=0),\\
        Q\mid A_0+\theta D_0 &\qquad\text{and}\qquad c_x=1\quad(Q(x)=0).
 \end{aligned}                                                        \tag{1}
\]
Taking \(Q_*=1\) in the first case and \(Q_*=Q\) in the second gives
\[
         R=-\frac{\theta Q_*}{Q_*}
              +\sum_{(D_0/Q)(\zeta)=0} c_\zeta\frac{z}{\zeta-z} .      \tag{2}
\]
The remaining terms use at most \(2B\) distinct roots of unity.

<a id="scale"></a>
## Radial mass and the size of the errors

By [C933 v35, the argument after (9)](Yin_C_G0933_v35.md#records), \(d\to\infty\) and \(P\) is eventually irreducible.
Indeed bounded degree and bounded measure bound the integral coefficients by the root formula, and a proper factorization would give a lower degree factor of positive measure at most \(\mu\).
By [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), primitive integer factors suffice after clearing denominators.
Since the leading and constant coefficients of \(D_0\) are units, the same holds for \(Q\).
A linear factor with those units would have root \(1\) or \(-1\).
Every root of \(Q\) therefore has degree at least two and is nonzero and nontorsion.
The roots of \(P\) also satisfy these conditions eventually since \(P\) is irreducible of positive measure.

Apply [Vou96, Corollary 2, author version arXiv v1, pp. 1, 3–4](../audits/literature/Vou96/Yin_U001.md#height) to a root of each polynomial.
For a nonzero algebraic number of degree \(n\ge2\) that is not a root of unity, the total logarithmic measure of its primitive minimal polynomial is strictly greater than \(2/(\log(3n))^3\).
I use the inspected statement and normalization, with the original proof outside that inspection.
Thus \(\mu\gg L^{-3}\), \(m(Q)>0\) and \(\deg Q\to\infty\).
Since \(N<d\) eventually, strict minimality gives
\[
         \mu<m(Q)=m(D_0)\le(1+o(1))\mu .                              \tag{3}
\]
For \(F=P,D_0,Q\) the product of the root moduli is one.
Consequently the interior roots have total depth
\[
         \sum_{F(x)=0,\ |x|<1} h_x=m(F),\qquad h_x=-\log|x| .
\]
In particular every root modulus is \(1+o(1)\) uniformly, and all interior roots of \(D_0\) belong to \(Q\).

The numerator \(H=-(\theta P)D_0-A_0P\) of \(T-R\) over \(P D_0\) is nonzero.
Indeed \(\gcd(P,\theta P)=1\) by irreducibility in characteristic zero and \(P(0)=1\).
Thus \(H=0\) would give \(P\mid D_0\), contrary to \(N<d\).
Thus \(k=\operatorname{ord}_0 H\le d+N\).
Set \(\eta=1/(B L^6)\).
The estimates used below are
\[
 d\eta\longrightarrow\infty,\qquad
 \sqrt B\,L=o(k\eta),\qquad
 B^{3/2}L^{14}=o(k),\qquad B^{3/2}L=o(k\mu).                           \tag{4}
\]
Indeed the last three ratios are respectively \(O(B^{3/2}L^8/d)\), \(O(B^{3/2}L^{15}/d)\) and \(O(B^{3/2}L^5/d)\).
All tend to zero since \(3a/2<1\).

<a id="energy"></a>
## Reflected moments and small distances

Write \(x_1,\ldots,x_N\) for the roots of \(D_0\) and put
\[
 M_i=\max(1,|x_i|),\qquad w_i=x_i/M_i^2,\qquad
 s_j=\sum_i w_i^j,\qquad \rho=1-1/d .
\]
By [C1004 v5, (5)](Yin_C_G1004_v5.md#statement),
\[
                 \log\|D_0\|_\infty\ll\sqrt B\,L ,                     \tag{5}
\]
where the norm is the maximum modulus on the unit circle.
The polynomial hypotheses there hold with degree \(N\to\infty\), multiplicity bound one, both end coefficients of modulus one and \(m(D_0)\to0\).
The greatest absolute logarithmic radius is at most \(m(D_0)\) by the unit product.
We need only the polynomial estimate from that argument.
We now adapt its [reflected moment calculation](Yin_C_G1004_v5.md#moments) at \(\rho\), retaining the loss in each pair comparison.

For \(i\ne l\) define
\[
         b_{il}=\log\frac{M_i M_l|1-\rho w_i\overline{w_l}|}
                               {\sqrt\rho\,|x_i-x_l|} .
\]
Then \(b_{il}\ge0\).
Indeed \(|x_i-x_l|/(M_i M_l)\le |1-w_i\overline{w_l}|\), with equality for a pair with one point inside the circle and the other outside.
For points on the same side the left side equals \(|w_i-w_l|\), and the difference of the squares is \((1-|w_i|^2)(1-|w_l|^2)\).
Also \(|1-\rho u|^2-\rho|1-u|^2=(1-\rho)(1-\rho|u|^2)\ge0\) for \(|u|\le1\).

Use the [resultant and coefficient conventions of JT26, arXiv v1, Section 2, pp. 5–10](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
For a squarefree integral polynomial \(F\) of leading coefficient \(\pm1\) and a nonzero integer polynomial \(J\), the absolute resultant is \(\prod_{F(x)=0}|J(x)|\).
Indeed multiplication by \(J\) modulo \(F\) has an integral matrix in the power basis by division by a unit leading coefficient.
Evaluation at the distinct roots diagonalizes this matrix over \(\mathbb C\), since a polynomial of degree less than \(\deg F\) vanishing at all the roots is zero.
In particular \(\prod_{i\ne l}|x_i-x_l|=\prod_i|D_0'(x_i)|\ge1\).

Expanding the logarithms by absolutely convergent series gives
\[
 \begin{aligned}
 E&=\sum_{j\ge1}\frac{\rho^j}{j}|s_j|^2
       =-\sum_{i,l}\log|1-\rho w_i\overline{w_l}| ,\\
 E+\sum_{i\ne l} b_{il}
   &\le N\log d+2(N-1)m(D_0)+\tfrac12 N(N-1)|\log\rho|
        \ll B L .
 \end{aligned}                                                        \tag{6}
\]
The diagonal costs at most \(\log d\) per root, and the off-diagonal logarithms cancel against those in the \(b_{il}\), leaving the sums of \(\log M_i\), the smoothing cost and the negative logarithm of the absolute discriminant.
For \(\delta_i=\min_{l\ne i}|x_i-x_l|\) choose a minimizing index \(l(i)\).
The numerator in \(b_{i,l(i)}\) is at least \(1-\rho=1/d\).
Hence \(\log^+(1/\delta_i)\le L+b_{i,l(i)}\), so
\[
                      \sum_i\log^+(1/\delta_i)\ll B L .                \tag{7}
\]
This accounts for all close neighbours even when some reflected points coincide.

<a id="poisson"></a>
## A pointwise bound for the normalized discrepancy

For \(|z|<1\) let \(\mathcal P_z\) denote averaging on the unit circle with density
\[
      \Pi_z(u)=\frac{1-|z|^2}{|u-z|^2}
\]
relative to probability arclength \(\nu\).
For \(|\xi|<1\) define
\[
  g_\xi(z)=\log\left|\frac{1-\bar\xi z}{z-\xi}\right|,\qquad
  \mathcal G_F(z)=\sum_{F(\xi)=0,\ |\xi|<1}g_\xi(z) .
\]
Each summand is nonnegative since
\[
    |1-\bar\xi z|^2-|z-\xi|^2=(1-|z|^2)(1-|\xi|^2).
\]
For a single root \(x\) put \(w=x/\max(1,|x|)^2\).
The [linear factor formula in C904 v334](Yin_C_G0904_v334.md#smoothing) gives
\[
 \mathcal P_z\log|u-x|=\log^+|x|+\log|1-\bar w z| .
\]
Indeed on the circle the second term uses \(u\) in place of \(z\), and the geometric series of \(\Pi_z\) gives \(\mathcal P_z u^j=z^j\) for \(j\ge0\).
Apply this to the logarithm series with \(w\) replaced by \(r w\) for \(0<r<1\).
As \(r\uparrow1\) the boundary logarithms converge in \(L^2(\nu)\) by square summability of the coefficients and pointwise convergence away from a possible zero.
The kernel is bounded for fixed \(z\), so this includes roots on the circle.
Subtracting the interior factor logarithm \(\log|z-x|\) gives \(g_x(z)\) for \(|x|<1\) and zero for \(|x|\ge1\).
Consequently for any nonzero polynomial \(F\),
\[
              \log|F(z)|=\mathcal P_z\log|F|-\mathcal G_F(z) .
\]

Put \(f=(T-R)/d=H/(d P D_0)\).
The zero of \(H\) of order \(k\) at the origin contributes \(k\log(1/|z|)\) to its Green sum.
Discarding its other nonnegative summands gives, for \(0<|z|<1\) away from the denominator zeros,
\[
       \log|f(z)|\le k\log|z|+\mathcal P_z\log|f|
                              +\mathcal G_P(z)+\mathcal G_{D_0}(z) .    \tag{8}
\]
At zeros of \(f\) the left side is \(-\infty\).
All boundary logarithms used here are integrable by the factor formula, even for coincident zeros or poles.

For \(|z|\le\rho\), (6) and Cauchy–Schwarz give
\[
 \left|\mathcal P_z\log|D_0|-m(D_0)\right|
    =\left|\Re\sum_{j\ge1}\frac{\overline{s_j} z^j}{j}\right|
    \le E^{1/2}\left(\sum_{j\ge1}\frac{(|z|^2/\rho)^j}{j}\right)^{1/2}
    \ll\sqrt B\,L ,
\]
since \(|z|^2/\rho\le\rho\) and \(-\log(1-\rho)=L\).
On the boundary almost everywhere,
\[
       \log|f|\le \log(1+|T|/d)
              +\log\big(\|D_0\|_\infty+\ell(A_0)/d\big)-\log|D_0| .
\]
The signed last term permits the preceding estimate.
By [C1007 v1, (2)](Yin_C_G1007_v1.md#derivative) applied to the rational function \(P\) of degree \(d\), \(\nu\{|T|/d>y\}\ll1/y\) for \(y>0\).
Since \(\Pi_z\le 2d\) for \(|z|\le\rho\), the Poisson probability of \(\log(1+|T|/d)>t\) is at most \(\min(1,Cd/(e^t-1))\) for \(t>0\) with an absolute \(C\).
Integrating up to \(2L\) by the bound one and thereafter by the exponential tail gives \(O(L)\).
Using (5) and the numerator hypothesis in (8) now yields
\[
       \log|T(z)-R(z)|\le k\log|z|+O(\sqrt B\,L)
                            +\mathcal G_P(z)+\mathcal G_{D_0}(z)        \tag{9}
\]
for \(0<|z|\le\rho\) off the two root sets, including the cost \(\log d\) of undoing the normalization.

<a id="disks"></a>
## Disjoint disks retaining almost all the depth

Start with the interior roots \(\beta\) of \(Q\).
Discard those with \(h_\beta<\eta\), of total depth at most \(2B\eta=2L^{-6}=o(\mu)\).
For each remaining root \(\beta\) put
\[
           K_\beta=B h_\beta L^{12},\qquad r_\beta=e^{-K_\beta}.
\]
Discard \(\beta=x_i\) if \(\delta_i<r_\beta\).
By (7) the sum of \(K_\beta\) over these discarded roots is \(O(B L)\), so their total depth is \(O(L^{-11})=o(\mu)\).
Let \(\mathcal B\) be the remaining set.
It has total depth \(m(Q)-o(\mu)\), and \(r_\beta\le e^{-L^6}\) on this set.

Choose a radius \(t_\beta\in[r_\beta/8,r_\beta/4]\) whose distance from each \(|\alpha-\beta|\) with \(P(\alpha)=0\) is at least \(r_\beta/(100d)\).
The forbidden intervals have total length at most \(r_\beta/50<r_\beta/8\).
Write \(\Gamma_\beta\) for the positively oriented circle \(|z-\beta|=t_\beta\).
The disks are pairwise disjoint since for distinct centers \(\beta,\gamma\) we have \(|\beta-\gamma|\ge\max(r_\beta,r_\gamma)>t_\beta+t_\gamma\).
Each disk contains exactly its center among the roots of \(D_0\).
On its circle the distances to all roots of \(D_0\) are at least \(r_\beta/8\), and those to all roots of \(P\) are at least \(r_\beta/(100d)\).
Throughout the closed disk,
\[
               -\log|z|=h_\beta+O(r_\beta)=(1+o(1))h_\beta             \tag{10}
\]
uniformly, since \(|\beta|\to1\) uniformly and \(e^{-L^6}=o(\eta)\).
In particular these disks lie in \(0<|z|\le\rho\) by (4).

<a id="green"></a>
## Summing the Green functions over the circles

We prove
\[
 \sum_{\beta\in\mathcal B}\sup_{z\in\Gamma_\beta}
                  \big(\mathcal G_P(z)+\mathcal G_{D_0}(z)\big)
      \ll B^{3/2}L^{14}\big(m(P)+m(D_0)\big)
      =o(k\mu).                                                       \tag{11}
\]
Fix a root \(\xi\) of \(P\) or \(D_0\) with \(|\xi|<1\), write \(v=-\log|\xi|\) and put \(\omega=\xi/|\xi|\).
Group the centers into layers \(h\le h_\beta<2h\) with \(h=2^j\eta\), \(j\ge0\).
There are \(O(L)\) nonempty layers, all with \(h=o(1)\).

In one such layer use the positive quantities
\[
        p_i=\frac{1-e^{-2h}|w_i|^2}{|1-e^{-h}\bar\omega w_i|^2}
\]
for all roots of \(D_0\).
By the geometric series and Cauchy–Schwarz with (6),
\[
 \begin{aligned}
 \sum_i p_i
   &=N+2\Re\sum_{j\ge1}e^{-jh}\bar\omega^j s_j\\
   &\le N+2E^{1/2}\left(\sum_{j\ge1}j(e^{-2h}/\rho)^j\right)^{1/2}
      \ll B+\frac{\sqrt{B L}}{h} .
 \end{aligned}                                                        \tag{12}
\]
Indeed \(-\log\rho=O(1/d)=o(\eta)\) gives \(e^{-2h}/\rho\le e^{-h}\) eventually, and \(\sum_{j\ge1}j e^{-jh}=e^{-h}/(1-e^{-h})^2\ll h^{-2}\).
For a center \(\beta=x_i\) in this layer let \(\Delta_\beta\in[0,\pi]\) be its angular distance from \(\omega\).
Then \(w_i=\beta\) and
\[
             p_i\asymp \frac{h}{h^2+\Delta_\beta^2} .                 \tag{13}
\]
In fact the numerator is \(1-e^{-2(h+h_\beta)}\asymp h\) and the denominator is \((1-e^{-(h+h_\beta)})^2+2e^{-(h+h_\beta)}(1-\cos\Delta_\beta)\).
As the direction in (12) is arbitrary, (13) gives \(O(Bh+\sqrt{B L})\) centers within angular distance \(h\) of any chosen direction.

First consider the centers with \(|\beta-\xi|<h/4\).
The identity
\[
        |\beta-\xi|^2=(|\beta|-|\xi|)^2
                    +2|\beta\xi|(1-\cos\Delta_\beta)
\]
gives \(\Delta_\beta\ll h\), so each such center has \(p_i\gg1/h\).
Also \(1-|\beta|=(1+o(1))h_\beta\) and \(\big||\xi|-|\beta|\big|<h/4\) imply \(v\asymp h\).
For \(h\le B^{-1/2}\), (12) bounds their number by \(O(\sqrt{B L})\).
For larger \(h\) the whole layer has size at most \(m(Q)/h=O(\sqrt B)\).
On each of these circles the numerator of the quotient in \(g_\xi\) has modulus at most two and the denominator has modulus at least \(r_\beta/(100d)\).
Thus
\[
       \sup_{\Gamma_\beta}g_\xi\le K_\beta+\log(200d)
                         \ll B h L^{12},
\]
since \(B h L^{12}\ge L^6\).
The sum for these centers is \(O(B^{3/2}L^{25/2}v)\) per layer.

For the other centers \(|\beta-\xi|\ge h/4\), so (10) and the circle radii give \(|z-\xi|\ge|\beta-\xi|/2\) on \(\Gamma_\beta\).
The same distance identity gives \(|z-\xi|^2\gg h^2+\Delta_\beta^2\), as both root moduli tend uniformly to one.
We have \(1-|z|^2\ll h\) by (10) and \(1-|\xi|^2\le2v\).
Consequently
\[
 g_\xi(z)=\tfrac12\log\left(1+
            \frac{(1-|z|^2)(1-|\xi|^2)}{|z-\xi|^2}\right)
           \ll \frac{h v}{h^2+\Delta_\beta^2}\ll v p_i .
\]
By (12) the sum of the suprema for these centers is \(O(v(B+\sqrt{B L}/h))\) per layer.
Since \(h\ge\eta\), this is \(O(B^{3/2}L^{13/2}v)\).
Summing both estimates over \(O(L)\) layers costs \(O(B^{3/2}L^{14}v)\).
We may sum the suprema separately over the interior roots of both polynomials, whose combined depth is \(m(P)+m(D_0)\).
This proves (11) by (3) and (4).

<a id="counts"></a>
## Comparing the weights with root counts

Discard from \(\mathcal B\) the centers for which the corresponding supremum in (11) exceeds \(k h_\beta/4\).
Their total depth is at most four times the left side of (11) divided by \(k\), hence \(o(\mu)\).
Write \(\mathcal B'\) for the survivors.
By (4), (9) and (10), on every surviving circle we have
\[
          \log|T-R|\le -(1-o(1))k h_\beta+O(\sqrt B\,L)+k h_\beta/4
                     \le -k h_\beta/2 .
\]
Let \(n_\beta\) be the number of roots of \(P\) in its disk.

The partial fraction expansion of \(R\) is \(\sum_{D_0(x)=0} c_x z/(x-z)\).
Indeed the residue of the term at \(x\) is \(-x c_x=A_0(x)/D_0'(x)\), and after subtracting the sum the remaining polynomial is bounded at infinity by the degree hypothesis and vanishes at zero.
Likewise \(T=\sum_{P(\alpha)=0}z/(\alpha-z)\) by differentiation.
The integral of \(1/(x-z)\) around \(\Gamma_\beta\), divided by \(2\pi i\), is \(-1\) for \(x\) inside and zero for \(x\) outside, by the two geometric series in \(z-\beta\).
Thus
\[
        \frac{1}{2\pi i}\int_{\Gamma_\beta}(T-R)\frac{dz}{z}
                    =c_\beta-n_\beta,\qquad
        |c_\beta-n_\beta|\le 2t_\beta e^{-k h_\beta/2}
                             \le e^{-k h_\beta/3} .                    \tag{14}
\]
Here \(|z|\ge1/2\) eventually on every circle.

Disjointness and (10) imply
\[
       \sum_{\beta\in\mathcal B'} n_\beta h_\beta
          \le \sum_{P(\alpha)=0,\ |\alpha|<1}h_\alpha+O(d e^{-L^6})
          =\mu+o(\mu).
\]
Thus \(\sum_{\beta\in\mathcal B',\ n_\beta\ge2} h_\beta\le (1/2+o(1))\mu\).
By (3), the set \(\mathcal A=\{\beta\in\mathcal B'\mid n_\beta\in\{0,1\}\}\) therefore satisfies
\[
               \sum_{\beta\in\mathcal A}h_\beta
                    \ge m(Q)-\mu/2-o(\mu)\ge (1/2-o(1))\mu .           \tag{15}
\]

<a id="resultant"></a>
## One integral product over the conjugates

Put \(J=A_0(A_0+\theta D_0)\).
If \(J\) vanishes identically, one of its factors vanishes identically and the corresponding divisibility in (1) follows.
Otherwise (5) gives
\[
      \ell(\theta D_0)\le N(N+1)\|D_0\|_\infty
                              \le \exp(O(\sqrt B\,L)),
\]
since integration against each Fourier monomial bounds every coefficient by the circle maximum.
The hypothesis on \(A_0\) gives the same exponential upper bound for the coefficient length of each factor of \(J\).
Since a polynomial \(U\) of degree at most \(N\) satisfies \(|U(x)|\le\ell(U)\max(1,|x|)^N\), at every root \(x\) of \(Q\) we have
\[
            \log|J(x)|\le O(\sqrt B\,L)+2N\log^+|x|.
\]
At \(\beta\in\mathcal A\), (14) implies \(|c_\beta(c_\beta-1)|\le2e^{-k h_\beta/3}\), since one factor has modulus at most \(e^{-k h_\beta/3}\) and the other at most two.
The identity \(J(\beta)=c_\beta(c_\beta-1)(\theta D_0(\beta))^2\) gives there
\[
               \log|J(\beta)|\le O(\sqrt B\,L)-k h_\beta/3 .
\]
If the resultant were nonzero, its integrality and the product formula proved above would imply
\[
 \begin{aligned}
    0\le\log|\operatorname{Res}(Q,J)|
       &\le O(B^{3/2}L)+2N m(Q)-\tfrac{k}{3}
                              \sum_{\beta\in\mathcal A}h_\beta\\
       &\le o(k\mu)-(1/6-o(1))k\mu<0
 \end{aligned}
\]
by (3), (4) and (15).
Hence \(Q\) and \(J\) have a common root.
Irreducibility implies \(Q\) divides one of the two factors over \(\mathbb Q\), and division by its unit leading coefficient gives divisibility in \(\mathbb Z[z]\).
Both alternatives cannot hold because \(xD_0'(x)\ne0\) at every root \(x\) of \(Q\).
This proves (1), including the case \(J=0\).
Formula (2) follows from the same partial fractions, since the sum with weight one on the roots of \(Q\) is \(-\theta Q/Q\).

<a id="limits"></a>
## Exponents and remaining hypotheses

For the conditional assertion the proof works for every fixed \(0<a<2/3\).
Indeed \(B\to\infty\), \(N<d\) eventually and (4) holds throughout this interval.
In particular both \(a=1/2\) and \(a=4/7\) are allowed.
For \(a\le0\) the bound on \(\deg Q\) contradicts \(m(Q)\to0\) by the same height estimate.
At \(a=2/3\) the estimate \(B^{3/2}L^{14}=o(k)\) already fails since \(k\le d+N\).
The proof gives no conclusion for \(a\ge2/3\) and asserts no sharp threshold for (1).

The existence of a rational approximation with the stated denominator, numerator and order of agreement remains open here.
The argument supplies no rank bound on the observations of a shrinking record and no restriction in (1) on the weights at roots of unity.
It leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision single-nontorsion-weight

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:12 |
| status | proved |
| reason | I adopt (1)–(2) with the conditional extension to every fixed exponent between zero and two thirds after R3000. I checked the depth retained by the disjoint circles, the sum of the Green terms over all dyadic depth classes, the use of strict minimality to control local counts and the integral resultant over the full orbit. Each alternative holds simultaneously on all conjugates of the selected factor. The argument does not supply the approximant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v5](#statement) | A conditional zero or one weight on the unique noncyclotomic irreducible factor of a small denominator. |
| argument | [Radial mass](#scale) | Costs in powers of the degree and logarithms. |
| argument | [Separation and moments](#energy) | Reflected sums and a small total cost of close neighbors. |
| argument | [Pointwise comparison](#poisson) | Control from high order of agreement. |
| argument | [Selected circles](#disks) | Disjointness and loss of depth. |
| argument | [Green estimates](#green) | Angular counts and summation over the full pole set. |
| argument | [Root counts](#counts) | Integration on the circles retaining radial mass. |
| argument | [Integral product](#resultant) | Vanishing for one alternative at every conjugate. |
| argument | [Range of exponents](#limits) | Extension and boundary of the argument. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict minimality and irreducibility. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and primitivity. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Lower bound at bounded and growing degree. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Circle maximum and reflected moment comparison. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant and coefficient conventions. |
| dependency | [C904 v334](Yin_C_G0904_v334.md#smoothing) | Linear factor formula for the Poisson extension. |
| dependency | [C1007 v1](Yin_C_G1007_v1.md#derivative) | Weak bound for a logarithmic derivative. |
| review | [R3000](../audits/reviews/Yin_R_G3000_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-single-nontorsion-weight)
