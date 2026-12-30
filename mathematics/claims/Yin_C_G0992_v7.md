---
author: Yin
---

# Sampling at one primitive orbit in the pencil of lifted power traces

<a id="origin"></a>
## Can the active roots have one dominant order?

On 30 December 2026 UTC I continued the [individual investigation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) for Sheng Yin.
The [grid test](Yin_C_G0992_v5.md#statement) for the Gaussian pencil can miss a whole primitive orbit of order \(q\) when the proportion \(\varphi(q)/q\) tends to zero.
Here I use the logarithm of the derivative in the coordinate \(\log X\), sampled after clearing its double poles.
The norm of the resulting polynomial on one primitive orbit keeps one copy of the derivative of the reduced cyclotomic factor.
In the comparison of circle means two copies of that factor occur.
This sign permits an upper estimate for the mean logarithm of its derivative on the orbit, even when the discriminant has a large deficit.
To compare the values after smoothing with the circle mean I use the high central moments of the number of reduced residues and an estimate for the concentration of the zeros of a polynomial.
For the latter estimate a root away from the circle distributes its mass according to its Poisson kernel.

<a id="statement"></a>
## An upper bound for the fraction of surviving points of any one order

Use [C992 v1, (1)–(3)](Yin_C_G0992_v1.md#statement) and [the notation after common division](Yin_C_G0992_v5.md#reduction).
Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
      m(F)=\int\log|F|\,d\nu=\log|a|+\sum_j\log^+|\gamma_j|,
         \qquad F(X)=a\prod_j(X-\gamma_j)\ne0,
\]
with multiplicities, \(\log^+t=\log\max(1,t)\) and probability arclength \(\nu\) on the unit circle.
For a rational function subtract the denominator measure.

Take a monic irreducible reciprocal \(P\in\mathbb Z[X]\) of degree \(d=2g\) with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Let \(D>2d\) be an integer and \(T\) any positive period of the power sums \(t_j=\sum_{P(\alpha)=0}\alpha^j\) modulo \(D\).
Take any integers \(r_j=r_{-j}=r_{j+T}\), \(r_0=d,\ r_j\equiv t_j\bmod D\).
Write
\[
 \begin{gathered}
  \partial=X\,d/dX,\qquad H=1-X^T,\qquad
  Y=-g(1+X^T)-\sum_{j=1}^{T-1}r_j X^j,\qquad
  L=\big(H(\partial P-gP)-PY\big)/D,\\
  A=PH,\qquad B_\pm=A\pm iL,\qquad b=m(B_+)=m(B_-),\qquad
  h=\int\log\max(|A|,|L|)\,d\nu ,\\
  \mathcal A=\{\xi:\xi^T=1,\ Y(\xi)\ne0\},\qquad N=|\mathcal A|,\qquad
  E=\max\{0,\log d-d^{-1}\log|\operatorname{disc}P|\},\qquad J=N+d(1+E).
 \end{gathered}
\]
The nonempty set \(\mathcal A\) is a union of complete sets of primitive roots, called the active orbits.
For any order \(q\) in this union put \(M=\varphi(q)\), the size of that orbit, and \(K=J/M\).
Write \(\tau(q)\) for the number of positive divisors of \(q\).
Uniformly in all the data and in the choice of order,
\[
 \boxed{\quad \log(1/\mu)\ll 1+h \ll
                  b+K+\frac{d\,\tau(q)\log(2M)}{M} .\quad}              \tag{1}
\]
In particular suppose \(\log D\ge d^\beta\) for any fixed \(0<\beta\le1\).
For \(d\) sufficiently large in terms of \(\beta\), uniformly in the orders,
\[
                 1+h\ll b+N/M.                                        \tag{2}
\]
For \(D=5^d\) this applies with no restriction on the representatives beyond the original congruences, evenness and prescribed value at zero.

Along any such sequence with \(\mu\to0\), put \(x=\log(1/\mu)\).
Then
\[
 b=o(x)\quad\Longrightarrow\quad
      \max_{q\ {\rm active}}\frac{\varphi(q)}{N}\ll \frac1x,\qquad
      \#\{q:q\ {\rm active}\}\gg x.                                   \tag{3}
\]
All implied constants in (1)–(3) are absolute, with the starting point in (3) also depending on the sequence.
The growth assumption on \(D\) in (2)–(3) can be replaced by \(d\le N^{1-\gamma}\) with any fixed \(0<\gamma<1\), for large enough \(N\) in terms of \(\gamma\).

<a id="pencil"></a>
## Which derivative is tested?

Let \(G=\gcd(H,Y)\) normalized at zero, \(Q=H/G,\ A_0=A/G=P Q,\ C_\pm=B_\pm/G\) and \(n=d+N\).
By [the common division](Yin_C_G0992_v1.md#division) and [C992 v5](Yin_C_G0992_v5.md#reduction), \(Q\) is squarefree with roots \(\mathcal A\), has integer coefficients and unit endpoints, and each \(C_\pm\) has Gaussian integer coefficients.
The three entries \(A_0,C_+,C_-\) have degree \(n\), constant one, and no common zero.
In particular \(C_+\) and \(A_0\) are coprime since \(C_++C_-=2A_0\).
The measures are \(\mu,b,b\), and the height \(h\) is unchanged by the common division.

Set
\[
        R=C_+/A_0,\qquad f=\partial\log R,\qquad
        F=A_0\partial C_+-C_+\partial A_0=A_0^2\partial R,
        \qquad u=\log\left|\frac{F}{M A_0^2}\right|.
\]
These functions are understood on the circle away from finitely many points for the log identities.
The function \(R\) is nonconstant since it has poles in \(\mathcal A\).
In particular \(F\) is nonzero and \(\deg F\le2n\).
Put \(U=\|u\|_1\) and \(V=\int u\,d\nu\).
The [three logarithmic derivatives of C992 v2](Yin_C_G0992_v2.md#loss), used with the reduced entries [as in v5](Yin_C_G0992_v5.md#reduction), give
\[
 \begin{gathered}
   \log(1/\mu)\le24h+O(1),\qquad
   h\le b+\log n-m(f)+O(1),\qquad
   \int\log^+|f/n|\,d\nu\ll1 .
 \end{gathered}
\]
For the first bound the identity presentation of \(L/A\) has the original simple nontorsion poles.
For the last two the degrees in all three ratios are bounded by \(n\) and the numerators and denominators have constant one.
Since \(\partial R=Rf,\ m(R)=b-\mu\) and \(n/M\le K\),
\[
 \begin{aligned}
   V&=b-\mu+m(f)-\log M,\\
   h&\le2b+\log K -V+O(1),\\
   U&\le2h+2\log K -V+O(1)
      \le4b+4\log K -3V+O(1).                                      \tag{4}
 \end{aligned}
\]
Indeed \(\int\log^+|R|\,d\nu\le h+\log 2-\mu\) by \(B_+=A+iL\), and \(U=2\int u_+\,d\nu-V\).

For bounded \(M\), (1) follows already from \(m(F)\ge0\), since \(F\) has Gaussian integer coefficients and \(m(F)=2\mu+\log M+V\).
We may take \(M\ge4\) below.

<a id="poisson"></a>
## Positive measures attached to the roots

Use angle in radians with measure \(d\theta/(2\pi)\), and let
\[
       \mathcal P_s(\theta)=\frac{1-e^{-2s}}{|1-e^{-s+i\theta}|^2},
             \qquad s>0.
\]
Write \(P_s v=\mathcal P_s*v\) also for the convolution of a finite measure with this kernel.
These operators preserve the integral, are self-adjoint on functions and satisfy \(P_sP_t=P_{s+t}\) by the Fourier coefficients \(e^{-s|k|}\).
For a nonzero polynomial \(Z\) let \(\sigma_Z\) be the sum of probability measures over its roots with multiplicity.
A root at zero contributes \(\nu\).
A circle root contributes its point mass.
For \(\alpha\ne0\) off the circle the contribution is
\(\mathcal P_{|\log|\alpha||}(\theta-\arg\alpha)\,d\nu(\theta)\).
Thus the mass of \(\sigma_Z\) is \(\deg Z\).
For \(s>0\) write
\[
        E_s(Z)=P_s\log|Z|-\log|Z|+s\deg Z/2
                =\frac12\int_0^s P_r\sigma_Z\,dr \ \ge0.            \tag{5}
\]
The identity holds away from the circle zeros and in \(L^1\).
Indeed the [single-root formula of C992 v3](Yin_C_G0992_v3.md#poisson) for a nonzero root uses \(v=|\log|\alpha||\) and angle difference \(y\).
Its derivative in \(s\) is
\(\sinh(v+s)/(2(\cosh(v+s)-\cos y))=\mathcal P_{v+s}(y)/2\).
A zero at the origin just contributes \(s/2\).
All terms are nonnegative and have the stated integrals.
In particular for \(0<s\le1\) every mass in an arc of radius \(s\) about the evaluation point contributes at least an absolute constant times that mass to (5), using \(s/2\le r\le s\).

<a id="mass"></a>
## Local mass of the numerator and denominator

Divide the circle into \(M\) consecutive half-open cells of equal length.
For \(Z=F\) or \(A_0\) let \(a_l=\sigma_Z(\text{cell }l)\) and use probability \(1/M\) on the cell indices.
I claim
\[
                    \|a\|_{7/4}\ll K+\sqrt{K(1+U)} .                 \tag{6}
\]
Only the boundary logarithm and the degrees will be needed for \(F\).
In particular no bound on its individual root depths is required.

For \(1/J\le s\le1\), the [discriminant estimate](Yin_C_G0992_v5.md#discriminant) and [primitive fraction variance estimate](Yin_C_G0992_v5.md#cyclotomic) there give
\[
            \|E_s(A_0)-sn/2\|_2\ll (Js)^{9/16}.                       \tag{7}
\]
Use the scale parameter \(\lceil J\rceil\) in (6) and (8) of v5.
Those proofs need \(d,dE,N\le\lceil J\rceil\) and \(s\ge1/\lceil J\rceil\), without a set of grid samples.
In particular the bound for all primitive fractions counts every numerator of a given order in an interval.
Moreover
\[
        E_s(F)-s\deg F/2=2(E_s(A_0)-sn/2)+P_su-u.                    \tag{8}
\]
This follows from the definition of \(u\) and the equality \(P_s1=1\).

Suppose \(B\) cells have \(a_l\ge\lambda\) for \(\lambda\ge C K\), taking \(C\) sufficiently large.
We need only treat \(\lambda\le2n\).
Put \(s=c\lambda/J\) for a sufficiently small absolute \(c>0\), then take \(C\) large in terms of \(c\).
We have \(1/J\le s\le1\) and \(s\ge4\pi/M\).
On the arc of radius \(s/2\) about each selected cell center, the mass of that cell contributes \(\gg\lambda\) to \(E_s(Z)\) by (5).
These contributions add even on overlapping arcs because the cells are disjoint.
On their union \(I\) we obtain
\[
            \int_I E_s(Z)\,d\nu\gg B\lambda s,\qquad
            \nu(I)\le Bs/(2\pi).
\]
The mean term \(s\deg Z/2\) contributes at most \(cB\lambda s/(2\pi)\) since \(n\le J\).
The remaining integral is \(O((Js)^{9/16}\sqrt{Bs}+U)\) by (7), (8) and contraction of \(P_s\) on \(L^1\).
Absorb the mean and then apply \(2ab\le\varepsilon a^2+b^2/\varepsilon\) with small \(\varepsilon>0\) to the term involving \(\sqrt{Bs}\).
This gives
\[
        B\lambda s\ll U+\lambda^{1/8},\qquad
        B/M\ll K U/\lambda^2 + K/\lambda^{15/8}.                    \tag{9}
\]
With \(B=0\) the bound holds as well.
Integrate the tail for exponent \(7/4\), using the trivial bound one up to \(C K+\sqrt{K(1+U)}\).
Above that threshold both exponents in (9) exceed \(7/4\), and each tail bound there is \(O(1)\).
This proves (6).

Consequently
\[
          \|P_r\sigma_Z\|_{7/4}
              \ll M\big(K+\sqrt{K(1+U)}\big)\qquad(r\ge1/(2M)).
                                                                         \tag{10}
\]
Indeed at \(r=1/(2M)\) the kernel between cells at circular index distance \(j\) is \(O(M/(1+j)^2)\).
Use the triangle inequality with translates of \(a\), then the contraction of the Poisson operators to reach larger \(r\).
In particular, for \(s=t/M,\ 1\le t\le M\), (5) and (10) imply
\[
 \big\|P_{s/2}(u-P_su)\big\|_{7/4}
          \ll t\big(K+\sqrt{K(1+U)}\big).                            \tag{11}
\]
In (8) the smoothed \(E_s\) terms use only \(s/2\le r\le3s/2\) in (5) after convolution, and the degree terms cost \(O(sn)\).

<a id="moments"></a>
## High central moments on the selected orbit

Let \(\omega_q\) be the uniform probability on the primitive \(q\)-th roots and set \(D_s=P_s\omega_q-1\).
We prove
\[
               \|D_s\|_{24}\ll (Ms)^{-1/2}
                        \qquad(1/(2M)\le s\le1).                    \tag{12}
\]
In this calculation write angles in turns.
For uniform \(x\in\mathbb R/\mathbb Z\) and \(0<a\le1/2\), let \(X_a(x)\) count the primitive points of order \(q\) within distance \(a\).
Its mean is \(2Ma\).
For \(p=2,24\),
\[
         \|X_a-2Ma\|_p\ll_p (Ma)^{1/2}+(Ma)^{1/p}.                   \tag{13}
\]
Indeed the count is of integers coprime to \(q\) in an interval of length \(2qa\).
Conditional on the fractional part of its left end, the integer part is uniform modulo \(q\), and the number \(l\) of consecutive integers in it is either \(\lfloor2qa\rfloor\) or \(\lceil2qa\rceil\).
Apply [Montgomery and Vaughan, theorem (5), printed p. 312](../audits/literature/MV86/readme.md#moments) for either positive \(l\) with mean \(lM/q\).
For \(l=0\) the centered count is zero.
The expected value of \(lM/q\) is \(2Ma\), and \(lM/q\le 2Ma+1\).
Thus the averaged moment bound is \(O_p((Ma)^{p/2}+Ma)\), since the mean of the \(p/2\)-power is bounded by the maximum to the power \(p/2-1\) times the mean.
The conditional mean differs from \(2Ma\) by at most one with mean absolute difference at most \(4Ma\).
This gives (13).

On \(0<a<1/2\), the kernel \(\mathcal P_s(2\pi a)\) decreases and the absolute value of its derivative in \(a\) is \(O(sa/(s^2+a^2)^2)\).
Integrate its derivative against \(X_a-2Ma\) and divide by \(M\).
The endpoint constant cancels against the mean.
For \(\beta=1/2,1/24\), the contributions to the \(L^{24}\) norm by (13) are bounded by
\[
      \frac C M\int_0^{1/2}\frac{s a (Ma)^\beta}{(s^2+a^2)^2}\,da
                      \ll (Ms)^{\beta-1}.
\]
This proves (12).

<a id="covariance"></a>
## Comparing the smoothed mean on the orbit with the circle mean

For every fixed \(\epsilon>0\) we claim
\[
       \left|\int P_{1/M}u\,d\omega_q -V\right|
                           \le\epsilon U+O_\epsilon(K).              \tag{14}
\]
Use the dyadic sequence \(s=t/M,\ t=1,2,4,\ldots\), stopping at the first \(s\ge1/2\).
A successive difference is
\[
  \int (P_su-P_{2s}u)\,d\omega_q
       =\int D_{s/2}\,P_{s/2}(u-P_su)\,d\nu .
\]
This uses self-adjointness, the semigroup law and the zero mean of \(u-P_su\).
The last remainder is \(\int D_{s/2}\,(P_{s/2}u-V)\,d\nu\) at the stopping scale since \(D_{s/2}\) has mean zero.
The other factor multiplying \(D_{s/2}\) always has norm at most \(2U\) in \(L^1\).
Its \(L^{7/4}\) norm is bounded by the right side of (11), including at the stopping scale where \(P_{s/2}u\) differs from its mean by at most \(O(n)\).
For that last assertion use the root formula for \(P_{s/2}\log|Z|-m(Z)\), a sum of \(\log|1-e^{-s/2-v+iy}|\) for roots with depths \(v\ge0\), with no term for a root at zero.
In particular \(\|P_{s/2}u-V\|_{7/4}\ll n\le M K\le2tK\) on this last scale.

Write \(W=K+\sqrt{K(1+U)}\).
For \(t<T_0\) use Hölder with exponents \(3,3/2\) and (11)–(12), at total cost \(O_{T_0}(W)\).
For larger \(t\), the part on which \(|D_{s/2}|\le t^{-1/4}\) costs at most \(2Ut^{-1/4}\).
On its complement, by (12),
\[
        \int_{|D_{s/2}|>t^{-1/4}} |D_{s/2}|^3\,d\nu
                   \ll t^{21/4} t^{-12}=t^{-27/4}.
\]
Another use of Hölder costs \(O(t^{-9/4}t W)\) at this scale.
Both tails sum over the dyadic \(t\).
Choose \(T_0\) so large that the coefficient of \(U\) from the first tail is at most \(\epsilon/2\).
Finally \(O_\epsilon(\sqrt{K(1+U)})\le(\epsilon/2)U+O_\epsilon(K)\) since \(K\ge1\).
This proves (14).

<a id="derivative"></a>
## How the other orders affect the derivative of the cyclotomic factor

Write
\[
           L_q=\int\log|Q'|\,d\omega_q,\qquad
           \mathcal Q=\{r:r\ {\rm active}\}.
\]
I claim
\[
                          L_q\le\log M+O(K).                         \tag{15}
\]
Indeed \(Q\) is the product up to sign of the distinct cyclotomic polynomials \(\Phi_r\) for \(r\in\mathcal Q\).
First compare with all divisors of \(q\), whose product is \(X^q-1\).
At a primitive \(q\)-th root only \(\Phi_q\) vanishes, and the derivative of the full product has modulus \(q\).
Using the [absolute cyclotomic resultant formula](../audits/literature/Lou97/Yin_U001.md#lou97-u001), including index one, gives
\[
         L_q=\log q
            -\sum_{\substack{p^a\mid q,\ a\ge1\\q/p^a\notin\mathcal Q}}
                   \frac{\varphi(q/p^a)}{M}\log p
            +\sum_{\substack{p,\ a\ge1\\qp^a\in\mathcal Q}}\log p,
                                                                         \tag{16}
\]
where \(p\) ranges over primes.
In fact the mean logarithm of \(|\Phi_r|\) over the primitive \(q\)-th roots is \(\log|\operatorname{Res}(\Phi_q,\Phi_r)|/M\) for \(r\ne q\).
The positive sum is \(O(N/M)\) since \(\varphi(qp^a)\ge M(p-1)\) and the higher orders in the sum are distinct.
For \(p\mid q\) with \(q/p\) active, \(\sum 1/p\le N/M\) because \(\varphi(q/p)\ge M/p\).
For the remaining prime divisors the negative sum removes at least \(\sum (\log p)/p\) over them.
Now \(\log(q/M)=\sum_{p\mid q}1/p+O(1)\) by the Euler product for the totient and convergence of \(\sum_{k\ge2} k^{-2}\).
These facts give (15).

<a id="near"></a>
## Contribution of the neighboring primitive roots

We need the bound
\[
                      \int P_{1/M}\log|Q|\,d\omega_q
                               \le L_q-\log M+O(K).                  \tag{17}
\]
At a point \(\xi\) of the orbit its own factor contributes \(\log(1-e^{-1/M})\le-\log M\).
The log modulus of the remaining product there is \(\log|Q'(\xi)|\).
By (5), smoothing it increases the value by at most
\(E_{1/M}(Q/(X-\xi))\) evaluated at \(\xi\).
We check that the average of this last quantity is \(O(K)\).

For distances in turns \(0<v\le1/2\), let \(B(v)\) count ordered pairs with the first point in the selected orbit and the second a different point of \(\mathcal A\), at distance at most \(v\).
Then
\[
 \frac{B(v)}M\ll
   \begin{cases}
       (N/M)(Nv)^{1/2},&Nv\le1,\\
       (N/M)(Mv)^{1/2},&Nv>1,\ Mv\le1,\\
       Nv,& Mv>1 .
   \end{cases}                                                       \tag{18}
\]
For \(Nv\le1\) use the [bound for all distinct pairs in C345 v934, (14)](Yin_C_G0345_v934.md#gaps) at exponent \(1/2\).
In the other two cases write \(X_v^{\rm all}\) for the count in an arc of radius \(v\) using all points of \(\mathcal A\).
Each pair gives an intersection of measure at least \(v\), whence
\[
        v B(v)\le\int X_v X_v^{\rm all}\,d\nu
               \le\|X_v\|_2\|X_v^{\rm all}\|_2 .
\]
Here both counts use the same centers in turns.
Now \(\|X_v\|_2\ll Mv+\sqrt{Mv}\) by (13) and
\(\|X_v^{\rm all}\|_2\ll Nv\) for \(Nv>1\) by [C345 v934, (3)](Yin_C_G0345_v934.md#variance).
This proves (18).

For a circle root at distance \(v\) in turns, the kernel of (5) at \(s=1/M\) is
\[
       W(v)=\tfrac12\log\left(1+\frac{\sinh^2(1/(2M))}
                                           {\sin^2(\pi v)}\right).
\]
Thus \(W(1/2)\ll M^{-2}\) and \(0\le-W'(v)\ll\min(1/v,1/(M^2v^3))\).
The desired average is at most
\[
              O(N/M^2)+\int_0^{1/2}(-W'(v)) B(v)/M\,dv .
\]
Integrate the first two bounds of (18) with \(1/v\) up to \(1/N\) and from \(1/N\) to \(1/M\), respectively.
Each costs \(O(N/M)\).
The last bound with \(1/(M^2v^3)\) above \(1/M\) also costs \(O(N/M)\).
This proves (17).

<a id="sample"></a>
## Norms at the active points

For the factor \(P\), write \(W_q=d\,\tau(q)\log(2M)/M\).
Then
\[
                        \int P_{1/M}\log|P|\,d\omega_q
                                 \le\mu+O(W_q).                     \tag{19}
\]
Indeed each root of \(P\) contributes its constant logarithmic mean and a function \(\log|1-z\xi|\) at the samples, up to inversion of the sample coordinate, with \(|z|\le e^{-1/M}\).
This is the same [Poisson calculation](Yin_C_G0992_v3.md#poisson) as for (5).
Taking the product over the primitive roots and applying inclusion and exclusion over the divisors of \(q\), the nonconstant contribution to the sum is
\[
             \sum_{l\mid q}\mu_{\rm M}(q/l)\log|1-z^l|,
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
The identity follows by factoring \(1-z^r\) over all \(r\)-th roots for each \(r\mid q\).
Each logarithm is \(O(\log(2M))\) in absolute value since \(1-e^{-1/M}\le |1-z^l|\le2\).
Divide by \(M\) and sum over the \(d\) roots to obtain (19).

At an active primitive point \(\xi\),
\[
            F(\xi)=-\xi C_+(\xi)P(\xi)Q'(\xi)\ne0.
\]
The product over the orbit of the \(C_+(\xi)\) and the product of the \(P(\xi)\) are nonzero Gaussian integers, by the determinants of multiplication modulo the monic integral \(\Phi_q\).
Thus the orbit mean of \(\log|F|\) is at least \(L_q\).
By (5) for \(F\), using \(\deg F\le2n\), and then by (17), (19),
\[
 \begin{aligned}
 L_q
    &\le\int P_{1/M}\log|F|\,d\omega_q+n/M\\
    &=\log M+2\int P_{1/M}\log|P Q|\,d\omega_q
             +\int P_{1/M}u\,d\omega_q+n/M\\
    &\le\log M+2(L_q-\log M)+\int P_{1/M}u\,d\omega_q
             +O(K+W_q).
 \end{aligned}
\]
Since \(\mu\le1\) and \(K\ge1\), all the constant costs are included.
Here the one surviving copy of \(L_q\) on the right is bounded above by (15).
Consequently (14) with \(\epsilon=1/10\) gives
\[
                   -V\le U/10+O(K+W_q).
\]
Using this in the last inequality of (4) absorbs \(3U/10\) and yields \(U\ll b+K+W_q\).
The bound for \(h\) in (4) now proves (1).

<a id="large-modulus"></a>
## The restriction for a large modulus

If \(d\le N^{1-\gamma}\) with \(\gamma>0\) fixed, then \(J\le 2N\) eventually, since \(E\le\log d\) by integrality and nonvanishing of the discriminant.
We also have \(q\le2M^2\le2N^2\), by multiplying \(\varphi(p^a)^2/p^a=p^{a-2}(p-1)^2\) over the prime powers exactly dividing \(q\).
Only the prime power two gives a factor smaller than one.
For any \(\eta>0\), \(\tau(q)\ll_\eta q^\eta\) by the [elementary divisor estimate](Yin_C_G0147_v7.md#sampling).
Indeed \(a+1\le 2^a\le p^{a\eta}\) at all sufficiently large primes, and the ratios \((a+1)p^{-a\eta}\) are bounded at each remaining prime.
Using \(\eta=\gamma/4\) gives \(d\,\tau(q)\log(2M)\le N\) eventually, uniformly over the orders.
This proves (2) under the size hypothesis on \(d\).

Under the stated growth of \(D\), the [discriminant and resultant inequality of v5, (11)](Yin_C_G0992_v5.md#periods) gives
\[
            2d^{1+\beta}\le 2d\log D
                \le d\log d+n\log n+2(d+n)\mu .
\]
Thus \(n\ge d^{1+\beta/2}\) for large \(d\), by substituting the reverse upper bound and using \(\mu\le1\).
Consequently \(N=n-d\ge d^{1+\beta/3}\) eventually, giving (2) with the preceding size argument.
As \(\mu\to0\) we have \(d\to\infty\), since for bounded degree the root formula bounds every integer coefficient when the measure is at most one.
Now (1) and (2) imply \(x\ll b+N/M\) for each orbit with the same constant.
If \(b=o(x)\), absorb that term and then sum the orbit sizes to get (3).

This rules out concentration on one order even when the primitive points have vanishing density in their own full grid.
It allows many small active orbits.
It gives no way to choose the representatives with small total expansion and no contradiction for a general shrinking sequence.

## Assessment history

### Decision sampling-one-order

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:48 |
| status | proved |
| reason | I adopt (1) through (3) after R2847. I checked the mass of each root after smoothing, the constants for the scale comparison with a small coefficient of the logarithmic norm, and the sign of the retained derivative in the orbit average. The result is uniform in the chosen representatives and active order at the indicated scales. Many small orbits remain possible. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v7](#statement) | Bound for the fraction of surviving points on any one primitive orbit, including orbits of vanishing density in their own grids. |
| argument | [Derivative numerator](#pencil) | Reduction and comparison of the signed mean and absolute logarithmic norm. |
| argument | [Poisson measures](#poisson) | Distribution of the mass of every root, including roots away from the circle. |
| argument | [Cell masses](#mass) | Concentration after smoothing at the orbit scale. |
| argument | [Reduced residues](#moments) | High central moments for the complete primitive orbit. |
| argument | [Smoothed sampling](#covariance) | Comparison with the circle mean at an arbitrarily small cost in the norm. |
| argument | [Cyclotomic derivative](#derivative) | Contributions of missing and additional orders. |
| argument | [Neighboring roots](#near) | Pair counts at three ranges of distances. |
| argument | [Products on the orbit](#sample) | Norm lower bound and comparison of the two derivative contributions. |
| argument | [Size conditions](#large-modulus) | Simultaneous upper bounds on the orbit fractions. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#statement) | Trace representatives and the pencil. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#division) | Normalized integral entries. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#loss) | Derivative estimates and the original height lower bound. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#poisson) | Radial Poisson formula. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#reduction) | Reduced degrees, active roots and joint height. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#discriminant) | Original polynomial with discriminant deficit retained. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#cyclotomic) | Squared norm for the reduced cyclotomic factor. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#periods) | Degree bound in terms of the modulus. |
| dependency | [C345 v934](Yin_C_G0345_v934.md#gaps) | Overlapping pairs at small radii. |
| dependency | [C345 v934](Yin_C_G0345_v934.md#variance) | Arc counts at larger radii. |
| dependency | [C147 v7](Yin_C_G0147_v7.md#sampling) | Divisor estimate. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure. |
| dependency | [MV86](../audits/literature/MV86/readme.md#moments) | High central moments in an interval. |
| dependency | [Lou97](../audits/literature/Lou97/Yin_U001.md#lou97-u001) | Absolute resultants for distinct cyclotomic polynomials. |
| support | [C992 v5](Yin_C_G0992_v5.md#statement) | Earlier test on full grids. |
| support | [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding) | Review of the grid and energy estimates. |
| support | [R1836](../audits/reviews/Yin_R_G1836_v1.md#finding) | Review of the variance and close pairs. |
| review | [R2847](../audits/reviews/Yin_R_G2847_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sampling-one-order)
