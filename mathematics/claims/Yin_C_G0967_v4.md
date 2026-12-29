---
author: Yin
---

# A finite quadratic bound at the full exponent of a product of powers

<a id="origin"></a>
## The division in the power comparison

I investigated this in draft D168 for Sheng Yin on 29 December 2026 UTC as a delegate in [S55](../strategies/Yin_S_G0055.md#odd) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested dividing the first Euler threshold argument of [C909 v7](Yin_C_G0909_v7.md#coefficients) by the full power of two after a rotation by a sign.
I use the [restricted divisor identity of C917 v111](Yin_C_G0917_v111.md#identity) to do this directly, including every frequency and allowing several primes.
This avoids having to show that a zero or pole survives a rotation.
The shortening of the frequency interval uses the [weighted degree calculation of C917 v182](Yin_C_G0917_v182.md#degree) and a comparison of the two projections proved below.

<a id="data"></a>
## Complete products and corrections

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit of degree \(d\) and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(\mu>0\).
Write \(F_k(z)=\prod_\beta(1-\beta^kz)\) over its conjugates, retaining all occurrences.
For an integer \(j\ge1\) set
\[
 R=\operatorname{rad}(j),\quad D=2^{\omega(j)},\quad
 S_j=\prod_{l\mid R} F_{j/l}^{\mu_{\rm M}(l)},\qquad
 M=j\mu\prod_{p\mid j}(1+1/p).
\]
Here \(R\) is the product of the distinct prime divisors, \(\omega(j)\) their count and \(\mu_{\rm M}\) the Möbius function.
Empty products equal one.
The complete numerator and denominator of \(S_j\) have measures summing to \(M\) and differing by \(j\mu\prod_{p\mid j}(1-1/p)>0\).
In particular there is an uncanceled exterior base \(\alpha\) of modulus greater than one among their factors \(1-\alpha z\).

For any \(R_1\mid R\), write \(h=R/R_1\), \(b=j/h\) and choose arbitrary constant-one cyclotomic products \(A,B\), allowing one and using \(1-z\) at order one.
Use the [corrections of C917 v111](Yin_C_G0917_v111.md#data)
\[
            T=S_j\prod_{l\mid R_1}
                  \left(\frac{A(z^l)}{B(z^l)}\right)^{\mu_{\rm M}(l)b/l}.
\]
In particular \(R_1=R\) gives the full normalization \(b=j\), while \(R_1=1\) allows the plain correction \((A/B)^b\) at \(b=j/R\).
All exponents are integers since \(R_1\mid b\).

Use the signed factors \(1-\alpha z\) of \(T\), with numerator occurrences positive and denominator occurrences negative.
Choose either reflection \(\alpha'=\alpha/\max(1,|\alpha|)^2\) or radial projection \(\alpha'=\alpha/|\alpha|\) throughout and put
\[
     c_n=\frac1{bn}\sum (\alpha')^n,\qquad
     r_n=\frac1{bn}\sum(\alpha^n-(\alpha')^n)\qquad(n\ge1)
\]
using these signs.
The list \(r\) is independent of \(A,B\).
Restrict the two divisor operators to divisors coprime to \(R_1\) by setting
\[
   (J_*v)_n=\sum_{\substack{a\mid n\\(a,R_1)=1}}\frac{v_{n/a}}a,
   \qquad
   (K_*v)_n=\sum_{\substack{a\mid n\\(a,R_1)=1}}\frac{\mu_{\rm M}(a)v_{n/a}}a .
\]
They are inverse by Möbius inversion.

<a id="statement"></a>
## The lower bounds before the first crossing

Set
\[
   N=\min\{n\ge1: |(K_*r)_n|\ge1/2\},\qquad L(t)=1+\log\log(3+t).
\]
Use natural logarithms and write \(Y_p(v)=\sup_{l\ge0}\|v|_{[2^l,2^{l+1})}\|_{\ell^p}\) over integral \(l\), extending finite lists by zero.
For \(0<M<M_0\) with an absolute constant \(M_0>0\), the index \(N\) exists and satisfies
\[
                       N\ll_\epsilon d^{1+\epsilon}
                              \qquad(\epsilon>0).                     \tag{1}
\]
For either projection and every decomposition \(c=x+y\) on \(1\le n<N\),
\[
       M^{-1/2}\ll_p X L(X)^2+Y_p(y),\qquad
       X=\|x\|_{\ell^2},\qquad 1\le p<2.                             \tag{2}
\]
All implied constants are independent of \(j,R_1\), the degrees of the corrections and any collisions of the powers.
In particular for \(v=bc\), the list without division by \(b\), on this same prefix
\[
  \boxed{\quad
      \|v\|_{\ell^2}\gg\frac{b}{\sqrt M\,L(1/M)^2},
                  \qquad Y_p(v)\gg_p\frac b{\sqrt M} .
        \quad}                                                       \tag{3}
\]
For the first inequality take \(y=0\) and distinguish \(X\ge M^{-1/2}\) from \(X<M^{-1/2}\).
For the second take \(x=0\).
The large block in the second assertion may depend on the correction.

For \(j=2a\) a power of two and \(R_1=2\), the quotient and the uncorrected list in (3) are
\[
       T=\frac{F_{2a}}{F_a}
           \left(\frac{A(z)}{B(z)}\right)^{2a}
           \left(\frac{B(z^2)}{A(z^2)}\right)^a,\qquad
       v_n^{(0)}=\frac{s_{2an}-s_{an}}n,\quad
       s_m=\sum_\beta(\beta')^m .
\]
Here \(M=3a\mu\), \(b=2a\).
Taking \(R_1=1\) instead gives the bounds with \(b=a\) for \(T=(F_{2a}/F_a)(A/B)^a\).
No part of (1)–(3) asserts these scales for unrestricted independent cyclotomic multipliers of the two powers.

<a id="arithmetic"></a>
## Integer coordinates and the analytic estimate

Write \(f_i\) and \(g_i\) for the integral binomial exponents of \(F_1\) and \(A/B\), respectively.
They exist by [successively removing powers of \(1-z^i\)](Yin_C_G0917_v22.md#euler).
With \(E_l\) denoting insertion of the entry at \(n\) into position \(ln\) and zeros elsewhere, put \(f^{(j)}_n=f_{jn}\).
The exact identity is
\[
      c+r=J_*e,\qquad
      e=h\sum_{l\mid h}\frac{\mu_{\rm M}(l)}l E_l f^{(j)}+g
              \quad\text{with }e_n\in\mathbb Z .                    \tag{4}
\]
Indeed \(-[z^n]\log S_j/j=\sum_{a\mid n,\,(a,R)=1} f_{jn/a}/a\) by [C917 v111, (7)](Yin_C_G0917_v111.md#identity).
The coefficient identity is algebraic and requires none of the growth assumptions on primes in its application there.
The operator \(J_*\sum_{l\mid h}\mu_{\rm M}(l)E_l/l\) removes exactly the additional divisors sharing a prime with \(h\).
The corrections contribute \(J_*g\) by inclusion and exclusion over \(l\mid R_1\).
This proves (4) also for \(j=1\), when it reduces to the usual Euler expansion.

Write \(-\log H=b\sum_{n\ge1} r_n z^n\) with \(H\) the signed product of \((1-\alpha z)/(1-\alpha' z)\) at zero.
An exterior base survives, so \(H\) has an interior zero or pole.
If there were no crossing, inversion would give \(|r_n|\le(1+\log n)/2\) for every \(n\).
The exponential of this convergent logarithm in the open disk would exclude both possibilities.

Use the [two analytic factors of C909 v7](Yin_C_G0909_v7.md#analytic) for the complete numerator and denominator of \(S_j\), without the corrections.
They give \(H=U/V\), where \(U,V\) have constant term one and moduli at most \(e^M\) on the disk.
The complete polynomials have unit leading coefficients in modulus, as required for radial projection.
Let \(u,v',w\) be the positive-degree coefficient lists of \(U,V,UV\), respectively.
Then \(\|u\|_2+\|v'\|_2+\|w\|_2\ll\sqrt M\) by Parseval for \(M<1\).
At \(N\) use the matrix
\[
    \mathcal B_{ik}=\begin{cases}
      (k/N)\mu_{\rm M}(a),& i+k=N/a,\quad a\in\mathbb N,\quad(a,R_1)=1,\\
      0,&\text{otherwise},
    \end{cases}\qquad i,k\ge1 .
\]
The absolute entries are bounded by those in [C909 v7, (6)](Yin_C_G0909_v7.md#matrix).
Hence its entrywise absolute matrix \(\mathcal B^+\) maps both \(\ell^2\) and \(Y_p\) to \(\ell^2\) with norms \(O(1)\) and \(O_p(1)\), respectively.

Apply the [logarithmic derivative identity (7) there](Yin_C_G0909_v7.md#crossing) with list \(br\), summing only over indices \(m=N/a\) with \((a,R_1)=1\) and weight \(\mu_{\rm M}(a)/N\).
The left side is \(b(K_*r)_N+b\sum_i w_i(\mathcal B r)_i\).
By Cauchy–Schwarz the linear term on the right is \(O(\|v'-u\|_2)\), since the weights after multiplication by \(m\) have squared sum at most \(\sum a^{-2}\).
The bilinear term is bounded by the pairing of \(|u|\) with \((\mathcal B^++(\mathcal B^+)^{\mathsf T})|v'|\), hence is \(O(M)\).
It follows that
\[
      b/2\ll \sqrt M+M+b\sqrt M\,\|\mathcal B r\|_2,\qquad
                          \|\mathcal B r\|_2\gg M^{-1/2}.             \tag{5}
\]
In the last implication take \(M_0\) sufficiently small and use \(b\ge1\).
Only indices strictly below \(N\) enter \(\mathcal B\).

<a id="transfer"></a>
## Transfer to the observed list

By (4) and \(|K_*r|<1/2\) on the prefix we have \(|e|\le2|K_*c|\) there, entry by entry.
Split \(e=e'+e''\) by assigning each entry to the larger of \(|K_*x|,|K_*y|\), respectively, with arbitrary ties.
This gives \(|e'|\le4|K_*x|\), \(|e''|\le4|K_*y|\), and both lists are integral.

The [restricted Gram and convolution estimates of C909 v7](Yin_C_G0909_v7.md#integers) apply unchanged.
Indeed the Gram bounds for the restricted rows of \(K_*\) and columns of \(J_*\) use sums of absolute products, which decrease upon discarding divisors.
If \(e'\) has support size \(s>0\), these operators on the indicated rows or columns have norm \(O(L(s))\).
Thus \(\sqrt s\le\|e'\|_2\ll L(s)X\), so \(s\ll(1+X)^4\) and \(\|J_*e'\|_2\ll L(X)^2X\), also valid for empty support.
For \(p<q<q'<2\) fixed in terms of \(p\), the positive kernel \(1/a\) in the same convolution argument gives
\[
                  Y_{q'}(J_*e'')\ll_p Y_q(e'')\ll_p Y_p(y).
\]
Substitute \(r=J_*e'+J_*e''-x-y\) into (5) and apply the two matrix bounds to obtain (2).

<a id="energy"></a>
## From reflected energy to the energy of the directions

The following estimate is used only to shorten the prefix.
Let \(\lambda_i\) be the \(d_0\) distinct conjugates of an algebraic unit of total measure less than one.
Write
\[
     u_i=|\log|\lambda_i||,\quad \xi_i=\lambda_i/|\lambda_i|,
     \quad w_i=e^{-u_i}\xi_i,\quad
     E_t(z)=\sum_{n\ge1}\frac{t^n}n\left|\sum_i z_i^n\right|^2
          =-\sum_{i,k}\log|1-t z_i\overline{z_k}|
\]
for lists in the closed disk and \(0<t<1\).
For \(B_0\ge\max(2,d_0)\), \(t=\exp(-1/B_0)\), we claim
\[
        E_t(w)\ll d_0\log(2B_0),\qquad
        E_t(\xi)\ll d_0\log^2(2B_0).                                \tag{6}
\]
The first bound is the [reflected discriminant estimate of L462 v70](../ledger/Yin_L_G0462_v70.md#energy).
Indeed its pairwise proof gives a diagonal cost \(d_0\log(1/(1-t))\), a smoothing cost \(d_0(d_0-1)/(2B_0)\) and at most twice the measure times \(d_0-1\), since the absolute discriminant is at least one.

Use turns \(\theta_i\) with \(\xi_i=e^{2\pi i\theta_i}\) and probability measure on \(\mathbb R/\mathbb Z\).
Take the dyadic scales \(s=2^{-l}\) with \(1/B_0\le s\le1\) and partition the circle into half-open intervals \(I\) of length \(s\) at each scale.
Let \(n_I\) count the indices in \(I\) with \(u_i\le s\).
We first show for a suitable absolute \(C\) that
\[
              \sum_s\sum_I(n_I-Cd_0s)_+^2\ll E_t(w).                \tag{7}
\]
At scale \(s\) form the positive density
\[
     \rho_s(x)=\sum_i
       \frac{1-e^{-2(u_i+s)}}{|1-e^{-(u_i+s)}e^{2\pi i(x-\theta_i)}|^2}.
\]
For \(x\in I\) every counted term is \(\gg 1/s\), by bounding its numerator below by a constant times \(s\) and its denominator above by a constant times \(s^2\).
Thus \(n_I\le Cs\rho_s(x)\) for such \(x\).
Squaring the excess and integrating gives
\[
        \sum_I(n_I-Cd_0s)_+^2
          \le C^2s\|\rho_s-d_0\|_2^2
          =2C^2s\sum_{n\ge1}e^{-2sn}\left|\sum_i w_i^n\right|^2
\]
by the geometric series and Parseval.
Now \(\sum_s s e^{-2sn}\le t^n\sum_s s e^{-sn}\ll t^n/n\) by integrating on the disjoint intervals \((s/2,s]\).
This proves (7).

Let \(\delta_{ik}\) be shortest circular distance in turns.
Assign each ordered pair to the smallest listed scale \(s\ge\max(u_i,u_k,\delta_{ik})\), possible since every \(u_i\) is at most the measure.
By the triangle inequality and \(|1-t\xi_i\overline{\xi_k}|\gg B_0^{-1}+\delta_{ik}\),
\[
 \log\frac{|1-tw_i\overline{w_k}|}{|1-t\xi_i\overline{\xi_k}|}
   \le \log\left(1+\frac{C'(u_i+u_k)}{B_0^{-1}+\delta_{ik}}\right)
   \ll \log(2B_0)\frac{u_i+u_k}s .                                   \tag{8}
\]
For the last inequality, if \(u_i+u_k\ge s/2\) use the crude logarithmic bound.
Otherwise \(\delta_{ik}>s/2\) or \(s\) is the smallest listed scale and \(s<2/B_0\).

At this scale the points in a pair lie together in some union of \(I\) with its two neighbors.
For each such union write \(m_I\) for the count with \(u_i\le s\) and \(q_I\) for the sum of \(u_i/s\) over that count.
The sum of \((u_i+u_k)/s\) over the assigned pairs is at most \(2\sum_I m_I q_I\).
We have \(q_I\le m_I\), \(\sum_I q_I\le3\sum_i u_i/s\) and
\[
 \sum_I m_I q_I
    \ll d_0\sum_i u_i+\sum_I(m_I-3Cd_0s)_+^2
    \ll d_0+\sum_I(n_I-Cd_0s)_+^2 .
\]
For the first inequality separate \(m_I\le6Cd_0s\) from larger counts.
For the second, each interval enters at most three unions and \(\sum u_i\) is twice the measure by the unit hypothesis.
Summing (8) over pairs, using (7) and the \(O(\log(2B_0))\) scales, gives \(E_t(\xi)-E_t(w)\ll d_0\log^2(2B_0)\).
This proves (6) even when several distinct conjugates have identical directions.

<a id="prefix"></a>
## Bounding the first crossing without charging the corrections

Write \(\lambda\) for the largest multiplicity of a point in any one of the powered lists for \(F_{j/l}\), \(l\mid R\).
It is at most \(j\), since a nonzero number has at most \(k\) distinct \(k\)-th roots.
For \(k=j/l\), the conjugates of \(\beta^k\) occur with one common multiplicity \(q\le\lambda\) by Galois symmetry.
The minimal polynomial of \(\beta^k\) has degree \(d/q\) and measure \(k\mu/q<1\).
Use (6) with \(B_0=\max(2,d,H)\) for an integer \(H\ge1\).
Since \(t^n\ge e^{-1}\) through \(H\), the sum of squared projected power sums divided by \(n\) for this full list is \(\ll qd\log^\kappa(2dH)\), with \(\kappa=1\) for reflection and \(\kappa=2\) for directions.
Taking the triangle inequality on all \(D\) lists gives, for the uncorrected \(c^{(0)}\),
\[
      \sum_{n\le H} n|c^{(0)}_n|^2
             \ll\frac{D^2\lambda d}{b^2}\log^\kappa(2dH).            \tag{9}
\]

In (4) now take \(A=B=1\), which leaves \(r,N\) unchanged.
For \(n<N\) with \(e_n\ne0\),
\[
       \tfrac12\le |(K_*c^{(0)})_n|
           \le\frac{Dd\,\tau(n)}{bn}\le\frac{2Dd}{b\sqrt n}
\]
by counting divisors in pairs.
Thus every such \(n\) is at most \(H_0=\lceil(4Dd/b)^2\rceil\).
As in [C917 v182, (6)](Yin_C_G0917_v182.md#degree), Cauchy–Schwarz over the divisors bounds the weighted count by
\[
 \begin{aligned}
    \sum_{\substack{n<N\\ e_n\ne0}} n
      &\le4\sum_{n\le H_0} n|(K_*c^{(0)})_n|^2\\
      &\le4\max_{n\le H_0}\tau(n)\,(1+\log H_0)
                    \sum_{n\le H_0} n|c^{(0)}_n|^2 .
 \end{aligned}
\]
Indeed at \(n=am\) a contributing squarefree \(a\) gives the squared summand times \(n\) equal to \(m|c^{(0)}_m|^2/a\) before the Cauchy–Schwarz factor.

By (4) the first \(N-1\) positive coefficients of \(-zS_j'/(bS_j)\) agree with those of
\[
            \sum_{n<N}n e_n
                    \frac{\sum_{1\le a\le R_1,\,(a,R_1)=1}z^{an}}
                         {1-z^{R_1 n}} .
\]
The latter has only torsion poles, whereas the logarithmic derivative has an interior pole.
Clearing denominators in their difference gives a nonzero polynomial vanishing at zero to order at least \(N\).
The [degree comparison of C909 v7](Yin_C_G0909_v7.md#cutoff) now gives
\[
 N\le Dd+R_1\sum_{\substack{n<N\\ e_n\ne0}}n
    \ll Dd+
       \frac{R_1 D^2\lambda d}{b^2}\log^{\kappa+1}(2dH_0)
                    \max_{n\le H_0}\tau(n).                         \tag{10}
\]
For \(R_1=R\) this displays the saving by \(j^2\) in the second term with the costs of collisions and excluded primes explicit.
Finally the [degree-dependent lower bound used in L462 v70](../ledger/Yin_L_G0462_v70.md#energy) gives \(\mu\gg\log^{-3}(2d)\).
Hence \(R_1,D,\lambda\le j\ll\log^3(2d)\) here and \(H_0\ll d^2\log^6(2d)\).
The [elementary divisor estimate](Yin_C_G0147_v7.md#sampling) \(\tau(n)\ll_\delta n^\delta\) for every \(\delta>0\) proves (1).

<a id="rounding"></a>
## The correction obtained by rounding

The [rounding in C917 v114](Yin_C_G0917_v114.md#rounding) has a stronger conclusion at this particular threshold.
Set \(a_n=(K_*c^{(0)})_n\) and \(\theta_n=a_n-\lfloor a_n+1/2\rfloor\).
The list is real by conjugation symmetry.
Take \(g_n=-\lfloor a_n+1/2\rfloor\) in (4), a finite correction by the divisor bound preceding (10).
It is realized by splitting the signed powers of \(1-z^n\) between \(A\) and \(B\).
For the full normalization \(R_1=R\), writing \(s_m=\sum_\beta(\beta')^m\) as in the dyadic example gives
\[
       a_n=\frac1{jn}\sum_{l\mid jn}\mu_{\rm M}(l)s_{jn/l}
\]
since every squarefree divisor of \(jn\) factors uniquely as a divisor of \(R\) times a divisor of \(n\) coprime to \(R\).
This is the single list of v114 sampled at the multiples of \(j\), also for radial projection with the corresponding \(s_m\).

On the prefix, (4) before correction gives \(a_n=e_n^{(0)}-(K_*r)_n\), whose nearest integer is \(e_n^{(0)}\).
Thus after correction \(e=0\) on the prefix and \(c=J_*\theta=-r\) there.
By (5) and the two matrix bounds this gives
\[
          \|J_*\theta\|_{\ell^2}\gg M^{-1/2},\qquad
               Y_p(\theta)\gg_p M^{-1/2}\quad(1\le p<2)              \tag{11}
\]
through \(N-1\).
For the latter use \(p<q<2\), first bounding \(\|\mathcal B J_*\theta\|_2\) by \(O_q(Y_q(J_*\theta))\) and then by \(O_p(Y_p(\theta))\).
The quadratic bound in (11) has no iterated logarithm.
This argument treats all multiples of \(j\), without selecting only those with a prescribed exact valuation.

<a id="uncorrected"></a>
## A shorter quadratic test without corrections

For \(A=B=1\) the first inequality of (3) already holds on \(1\le n\le H_1\) where
\[
       H_1=\left\lceil C\,\frac{D^2\lambda d}{b^2}
                        M L(1/M)^4\log^\kappa(2d)\right\rceil        \tag{12}
\]
for a sufficiently large absolute \(C\).
Indeed applying (9) at the endpoints of successive doubled intervals gives
\[
           \sum_{n>H}|c_n^{(0)}|^2
             \ll\frac{D^2\lambda d}{b^2 H}\log^\kappa(2dH).
\]
The bound on \(j\) after (10) and boundedness of \(M L(1/M)^4\) for \(0<M<M_0<1\) give \(\log(2dH_1)\ll (1+\log C)\log(2d)\) for \(C\ge1\).
Therefore at \(H=H_1\) the tail costs at most half the squared lower bound from (3) divided by \(b^2\), upon increasing \(C\) once.

For a prime power \(j\), full normalization and degree preservation at both tested powers, (12) becomes
\[
        H_1\ll 1+(d/j)\mu L(1/M)^4\log^\kappa(2d).
\]
Thus \(\mu L(1/M)^4\log^\kappa(2d)=o(1)\) suffices for a horizon \(o(d/j)\) on growing degrees, since \(j\ll\log^3(2d)\).
Without such a comparison, (12) may cost more than \(d/j\).
The corrections allowed in (1) can have arbitrarily large degrees, so the use of (9) in this tail argument is limited to the uncorrected lists.

<a id="comparison"></a>
## Consequences for two powers and comparison of the tests

For reflection, the list \(v=bc\) gives the positive Fourier coefficients of \(\log|T|\) after multiplication by \(-1/2\), as in [C909 v7](Yin_C_G0909_v7.md#coefficients).
Thus the quadratic norm of the centered logarithm with probability measure on the circle is \(\|v\|_{\ell^2}/\sqrt2\) for the full list.
For radial projection write \(N_0(x)\) for the periodic primitive of the signed counting measure of the parameter directions in turns with its total mass times Lebesgue measure subtracted.
Take the primitive of mean zero.
Its negative frequency coefficient at \(-n\) is \(-v_n/(2\pi i)\) by integration by parts.
By Parseval,
\[
                 \|N_0\|_2=\frac{\|v\|_{\ell^2}}{\sqrt2\pi}
                        \gg \frac b{\sqrt M\,L(1/M)^2} .
\]
When \(j>1\) and \(R_1>1\) the total signed degree is zero by \(\sum_{l\mid R}\mu_{\rm M}(l)=\sum_{l\mid R_1}\mu_{\rm M}(l)=0\).
In this case differences of the primitive are actual signed counts on arcs.
In particular for \(j=2a\) dyadic and full normalization, the lower bound divided by \(2a\) tends to infinity as \(a\mu\to0\), even after the displayed linked corrections.
By the [signed support estimate](Yin_C_G0904_v223.md#support) or the [logarithmic support estimate](Yin_C_G0147_v204.md#blocks), the larger number of nonzero terms on the two sides of any complex polynomial presentation of the quotient is \(\gg b/(\sqrt M\,L(1/M)^2)\).

The gain over applying [C909 v7](Yin_C_G0909_v7.md#coefficients) directly to the complete pair is the factor \(b\) in (3) and the shorter uniform prefix (1).
The [dyadic lower bound of C917 v104](Yin_C_G0917_v104.md#dyadic) gives nearly the same power of reciprocal depth while locating quadratic mass on a single octave.
Here (3) gives an explicit iterated logarithm on the whole prefix and an estimate on single blocks for \(p<2\).
It does not give the same estimate for \(Y_2\).
The [local interpolation and determinant conclusions of C917 v111](Yin_C_G0917_v111.md#statement) allow bounded positive windows and an uncorrected horizon of order \(d/j\) in the prime power case.
The present argument gives rates as \(M\to0\) for other norms and a horizon independent of the correction degrees.
It gives no comparable determinant lower bound.
The [valuation tests of C917 v112](Yin_C_G0917_v112.md#statement) and [the derivative bounds of C917 v129](Yin_C_G0917_v129.md#statement) retain exact valuation information.
The latter and [the deletion bounds of v130](Yin_C_G0917_v130.md#statement) impose additional conditions on the exterior depths.
Here neither depth separation nor degree preservation is required, at the cost of allowing all valuation classes together.
The estimates supply necessary angular and boundary growth on hypothetical shrinking inputs to G0002.
They do not control the odd orders in the difference of the two powers.

## Assessment history

### Decision prefix

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:29 |
| status | proved |
| reason | I accept the bounds with the indicated dependence on the exclusion of prime divisors. The first crossing is independent of the corrections, and the smoothed counts control the extra energy of coincident directions. The octave conclusion uses exponents strictly below two. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Mathematical antecedents and the absence of a rotation hypothesis. |
| support | [Data](#data) | Full multiplicities, signs, measures, corrections, projections and inverse kernels. |
| statement | [Bounds](#statement) | All quantifiers of (1)–(3), both dyadic examples, the specified corrections and all subsequent energy, rounding, cutoff and support conclusions. |
| argument | [Arithmetic](#arithmetic) | Integral identity (4), existence, analytic factors, masked matrix and absorption in (5). |
| argument | [Transfer](#transfer) | Integral split, restricted Gram estimates and convolution for \(1\le p<2\). |
| argument | [Directional energy](#energy) | All of (6)–(8), smoothing, scale assignment, overlap and coincident directions. |
| argument | [Prefix](#prefix) | Multiplicity, weighted support, pole comparison, degree costs in (9)–(10) and (1). |
| argument | [Rounding](#rounding) | Finiteness, ties, sampling, exact prefix cancellation and (11). |
| argument | [Uncorrected cutoff](#uncorrected) | Tail, choice of constant in (12), degree preservation and the condition for a shorter horizon. |
| argument | [Consequences](#comparison) | Fourier conventions, primitives, supports, scales, corrections and comparisons after clarification. |
| dependency | [C909 v7 setting](Yin_C_G0909_v7.md#support) | Complete pair and general complex presentations. |
| dependency | [C909 v7 coefficients](Yin_C_G0909_v7.md#coefficients) | Both projections, original norms and prefix, reflected Fourier normalization. |
| dependency | [C909 v7 analytic factors](Yin_C_G0909_v7.md#analytic) | Closed disk cancellation, ratio and Parseval excess for each projection. |
| dependency | [C909 v7 matrix](Yin_C_G0909_v7.md#matrix) | Both absolute estimates in (6) at every index, including the block bound at one. |
| dependency | [C909 v7 crossing](Yin_C_G0909_v7.md#crossing) | Logarithmic derivative (7), retained divisors and both bilinear terms. |
| dependency | [C909 v7 integer estimates](Yin_C_G0909_v7.md#integers) | Restricted Gram norms and block estimates (9)–(10) under deletion of divisors. |
| dependency | [C909 v7 cutoff](Yin_C_G0909_v7.md#cutoff) | Rational comparison by order of vanishing after clearing denominators. |
| dependency | [C917 v22 binomials](Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness at constant term one. |
| dependency | [C917 v111 corrections](Yin_C_G0917_v111.md#data) | Full products, signs, exponents, normalization and degree. |
| dependency | [C917 v111 identity](Yin_C_G0917_v111.md#identity) | Formal divisor calculation in (7) for arbitrary fixed prime sets. |
| dependency | [C917 v182 degree](Yin_C_G0917_v182.md#degree) | Weighted Cauchy–Schwarz calculation in (6) alone. |
| dependency | [L462 v70 energy](../ledger/Yin_L_G0462_v70.md#energy) | Pairwise discriminant comparison at general smoothing and the lower bound for units. |
| dependency | [C147 v5 measure](Yin_C_G0147_v5.md#argument) | Large-degree total measure input in (4), independent of the later inversion. |
| dependency | [C147 v7 divisors](Yin_C_G0147_v7.md#sampling) | Divisor growth bound at any fixed positive exponent. |
| dependency | [C917 v114 rounding](Yin_C_G0917_v114.md#rounding) | Real reflected list, sample at multiples, tie convention and finite correction. |
| dependency | [C904 v223 support](Yin_C_G0904_v223.md#support) | Signed sector discrepancy and periodic primitive for complex presentations. |
| dependency | [C879 v1 sectors](Yin_C_G0879_v1.md#angular-count) | Ray argument with multiplicities and half-open arcs. |
| dependency | [C147 v204 logarithms](Yin_C_G0147_v204.md#blocks) | Measurable sublevel sets and centered second moment through (4) only. |
| dependency | [C917 v104 scale](Yin_C_G0917_v104.md#scale) | Definition of the squared norm, depth, threshold and exponent loss. |
| dependency | [C917 v104 localization](Yin_C_G0917_v104.md#application) | Weighted energy bounded by the maximal mass on an octave up to a factor two. |
| dependency | [C917 v104 dyadic comparison](Yin_C_G0917_v104.md#dyadic) | Equation (7), reflected full powers and shrinking depth. |
| dependency | [C917 v111 prime powers](Yin_C_G0917_v111.md#statement) | Comparison with the fixed window, determinant, corrections and uncorrected interpolation length. |
| dependency | [C917 v111 specialization](Yin_C_G0917_v111.md#prime) | Growing or fixed primes with the indicated normalizations. |
| dependency | [C917 v112 data](Yin_C_G0917_v112.md#data) | Power products with complete multiplicities. |
| dependency | [C917 v112 classes](Yin_C_G0917_v112.md#classes) | Cofactor restriction and exact valuations. |
| dependency | [C917 v112 comparison](Yin_C_G0917_v112.md#statement) | Degree and window conditions on the exact valuation conclusion. |
| dependency | [C917 v129 depths](Yin_C_G0917_v129.md#data) | Depth and power restrictions in (1). |
| dependency | [C917 v129 valuation](Yin_C_G0917_v129.md#valuation-norm) | Separate congruences and derivative norms on valuation classes. |
| dependency | [C917 v129 comparison](Yin_C_G0917_v129.md#statement) | Selected class and the order of quantifiers in (3). |
| dependency | [C917 v130 depths](Yin_C_G0917_v130.md#data) | Depth, integrality and power assumptions in (1). |
| dependency | [C917 v130 comparison](Yin_C_G0917_v130.md#statement) | Occurrence deletions and degree costs under the stated assumptions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability measure and total root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with zeros on the circle. |
| dependency | [LR17b](../audits/literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5, distinct dilations and the unnormalized Euclidean gcd matrix. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion unit of degree at least two. |
| dependency | [ABR01](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Unit disk Poisson kernel and mass convention. |
| dependency | [AF14](../audits/literature/AF14/readme.md#positive-roots) | Necessary direction of Proposition 1 on each rotated real part. |
| dependency | [BS13](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, pure imaginary frequencies and measurable subsets. |
| dependency | [R1483](../audits/reviews/Yin_R_G1483_v1.md#finding) | Prior C909 v7 checks of the cited analytic estimates and classical source identifications. |
| review | [R2626](../audits/reviews/Yin_R_G2626_v1.md#finding) | Isolated independent review including the projection estimate, both prefix lengths, the arithmetic normalization, the comparison wording as clarified and the scopes of the external inputs. |

## Current assessment

[Selected decision](#decision-prefix)
