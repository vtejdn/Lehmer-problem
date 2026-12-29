---
author: Yin
---

# Squares in the difference of two Salem trace polynomials

<a id="question"></a>
## Can all three residue conditions hold with the auxiliary roots on the circle?

On 29 December 2026 UTC in draft D165 I investigated the [third square test](Yin_C_G0967_v1.md#test) for Sheng Yin as a delegate in the [supply question of S54](../strategies/Yin_S_G0054.md#supply), now in [S55](../strategies/Yin_S_G0055.md#odd), under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested taking the difference itself as the auxiliary polynomial and testing the real root condition first.
The construction below settles the root conditions and identifies a loss in the size of the first coefficient.

Take two coprime monic rational polynomials \(A,B\) of degree \(g\) with simple roots, all in \((-2,2)\) except for the respective roots \(2<\beta<\gamma\).
Seek monic rational \(K,H\) of the same degree \(m\) with
\[
              D=AK^2-BH^2
\]
squarefree, coprime to \(AB\) and supported on \((-2,2)\).
The residues modulo \(A,B\) are then automatic.
If \(K,H\) are coprime, \(H\) is invertible modulo \(D\) and \(AB\equiv(AK/H)^2\bmod D\).
The stronger goal asks for all roots of \(K,H\) in the same interval and a leading coefficient of \(D\) of modulus at least \(21\).
Indeed with \(Q^\sharp(z)=z^{\deg Q}Q(z+z^{-1})\), one has
\[
       A^\sharp(K^\sharp)^2-B^\sharp(H^\sharp)^2=z^b D^\sharp,
       \qquad b=g+2m-\deg D\ge1.
\]
The two products have constant one and each interior trace root gives two roots on the unit circle.
The first coefficient of the difference at zero is the leading coefficient of \(D\).
Such a construction on an arbitrary shrinking sequence of Salem numbers at the fourth and fifth dyadic levels would contradict the [analytic bound](Yin_C_G0967_v1.md#bound).
General strict records may have other trace signatures.

<a id="example"></a>
## The fourth and fifth levels of Lehmer's degree-ten example

For the [specified input](Yin_C_G0967_v1.md#obstruction) the trace polynomials are
\[
\begin{aligned}
 A&=T^5-17T^4+51T^3-53T^2+18T-1,\\
 B&=T^5-177T^4-621T^3-405T^2+306T+127.
\end{aligned}
\]
The second formula follows by expanding \(B(T^2-2)=-A(T)A(-T)\).
The five roots of \(A\) are separated by the successive test points \(0,1/2,1,3/2,2,14\), with signs \(-,+,-,+,-,+\).
Their images under \(T\mapsto T^2-2\) give the roots of \(B\), with the exterior root strictly increased.
The polynomials are coprime since
\[
        (2T^4+T^2+2T+2)A+(-2T^4+T-1)B\equiv1\pmod5
\]
and any nonconstant common factor could be taken monic integral.
Taking \(K=H=1\) fails since \(A-B\) has degree four with positive leading coefficient but takes the value \(-960\) at \(-2\).
Moving the root of \(K\) close to \(-2\) corrects this sign.
Putting a root of \(H\) at \(1\) gives two further sign changes.
Specifically let
\[
                  K=T+39/20,\qquad H=T-1.
\]
Direct substitution gives
\[
\begin{array}{c|rrrrrrr}
 T&-2&-19/10&-1&0&4/5&1&6/5\\ \hline
 400D&2639&-3966443253/10^5&174699&-52321&4011651/3125&-3481&71929723/3125 .
\end{array}
\]
Thus the six roots are simple and in the required interval, since \(D\) has degree six with leading coefficient \(1659/10\).
We have \(A(1)=-1,\ B(1)=-769\), and \(-39/20\) is no root of either monic integral polynomial.
Together with coprimality of \(A,B\) these facts give \(\gcd(D,AB)=1\).
This achieves all three congruences and the stronger requirements on this fixed example of positive measure.

<a id="general"></a>
## Construction for arbitrary trace pairs

For every pair in the [question](#question), I obtain \(K,H,D\) with all their roots simple and in \((-2,2)\), with \(K,H\) coprime to one another and to \(AB\), and with \(D\) coprime to \(AB\).
The construction gives \(b=1\) and a positive leading coefficient \(c\) of \(D\).
It leaves the lower bound \(c\ge21\) open and in fact has a [small coefficient bound](#coefficient) when the exterior roots are close.

For \(g=1\) take \(K=H=1\), so \(D=\gamma-\beta\).
For \(g\ge2\) list the roots of \(AB\) in order as
\[
 a_1<d_1<a_2<d_2<\cdots<a_{g-1}<d_{g-1}<2<a_g=\beta<d_g=\gamma .
\]
First work with \(P=\prod_i(T-a_i)\) and \(Q=\prod_i(T-d_i)\).
We will [restore the original labels](#labels) at the end.
Put \(d=d_{g-1}\), \(I=(d,2)\) and \(E=\bigcup_i[a_i,d_i]\).
The plan is to interpolate \(r=\sqrt{Q/P}\) on \(I\) by a ratio \(k/h\) of monic polynomials of degree \(n\).
This prescribes \(2n\) roots of \(Pk^2-Qh^2\).
Signs across the \(g-1\) gaps between the components of \(E\) account for all remaining roots.
The key is to put the last of these roots below \(2\) while keeping both multipliers there as well.

<a id="measure"></a>
## Positive measures for the two square roots

For real \(T\notin E\) take the positive square root.
We have
\[
 \begin{aligned}
   r(T)&=1-\int_E\frac{d\mu(x)}{T-x},
       & d\mu(x)&=\frac{\sqrt{-Q(x)/P(x)}}{\pi}\,dx,\\
   1/r(T)&=1+\int_E\frac{d\nu(x)}{T-x},
       & d\nu(x)&=\frac{dx}{\pi\sqrt{-Q(x)/P(x)}} .
 \end{aligned}                                                    \tag{1}
\]
Both measures are finite since the endpoint singularities have order at most \(1/2\).
Here is an elementary derivation.
For \(y=Q/P\), all the residues at the \(a_i\) are negative by interlacing.
Thus \(y\) increases strictly on each \((a_i,d_i)\) from \(-\infty\) to \(0\).
For \(s>0\) denote the unique solution of \(y(x)=-s^2\) there by \(x_i(s)\).
Partial fractions give
\[
 \frac{1}{s^2+y(T)}
 =\frac{1}{s^2+1}+\sum_i\frac{1}{y'(x_i(s))(T-x_i(s))}.
\]
Integrate with \(2\,ds/\pi\) from \(0\) to \(\infty\) and substitute \(s=\sqrt{-y(x)}\) in each summand to get the second formula.
Applying the same procedure to \(y(T)/(s^2+y(T))\), whose residues are \(-s^2/y'(x_i(s))\), gives the first one.
In particular expansion at infinity gives
\[
                        2\mu(E)=\sum_i(d_i-a_i).
\]

<a id="interpolation"></a>
## Equal degrees and the error at infinity

The method is [multipoint Padé approximation](../audits/literature/GL78/readme.md#edition) applied to the Cauchy transform \(1-r\).
For attribution I checked the [English edition of Gonchar and López Lagomasino, Math. USSR-Sb. 34 (1978), §2, pp. 450–451](https://www.mathnet.ru/eng/sm2537) on 29 December 2026 UTC for the interpolation, weighted orthogonality and quadrature method.
Their nodes are outside the convex hull of the support, whereas here the nodes in \(I\) lie inside that hull.
For the explicit orthogonality and error formulas see also [Yattselev, *On \(L^2_{\mathbb R}\)-best rational approximants to Markov functions on several intervals*, manuscript p. 3, (2.2) and the next display](https://scholarworks.indianapolis.iu.edu/bitstreams/3ced2c3b-b80c-4e90-8731-3c4a14b6ab62/download#page=3).
I checked those formulas for comparison after deriving the finite identities below.
The [arXiv edition](../audits/literature/Yat22/readme.md#edition) also gives the formulas on p. 3.
No asymptotic theorem or external proof of these identities is used.

Let \(\chi\) be monic of degree \(2n\) with all roots off \(E\) and real, and assume \(\chi>0\) on \(E\).
We include repeated roots and interpret interpolation there as equality through the corresponding derivative orders.
There is a unique pair of monic degree \(n\) polynomials \(k,h\) for which \(k-rh\) vanishes at the roots of \(\chi\) with at least the prescribed multiplicities.
The denominator \(h\) is the monic orthogonal polynomial of degree \(n\) for \(d\mu/\chi\), and \(k\) is the one for \(d\nu/\chi\).

Indeed the first orthogonal polynomial exists uniquely by positive definiteness of the moment matrix, and minimizes the squared norm among monic polynomials of that degree.
Define
\[
       k(T)=r(T)h(T)+\chi(T)\int_E\frac{h(x)}{T-x}\frac{d\mu(x)}{\chi(x)} .
                                                                  \tag{2}
\]
The two integrals after using (1) combine into a polynomial, since the numerator \(\chi(T)h(x)-\chi(x)h(T)\) is divisible by \(T-x\).
Orthogonality makes the integral in (2) \(O(T^{-n-1})\) at infinity.
Thus \(k\) is monic of degree \(n\) and has the asserted interpolation.
For any other monic pair with that interpolation, subtract its right side of (2) from its numerator.
The result is a polynomial of degree at most \(2n-1\) vanishing to all the prescribed orders, so it is zero.
Expansion at infinity now forces orthogonality of its denominator through degree \(n-1\).
This proves uniqueness.
Applying the same argument to the reciprocal in (1), with the sign of the integral reversed, proves the assertion about \(k\).

Each orthogonal polynomial has simple roots in \((a_1,\gamma)\), since otherwise the product of the linear factors at its sign changes there would have degree below \(n\) and nonzero inner product with it.
The coefficients vary continuously with the nodes off \(E\) by the moment systems.
The polynomial \(Pk^2-Qh^2\) is divisible by \(\chi\), and (2) gives
\[
 \deg(Pk^2-Qh^2)=g+2n-1,\qquad
 c=2\int_E h(x)^2\frac{d\mu(x)}{\chi(x)}>0.                        \tag{3}
\]
In fact the coefficient of \(T^{n-1}\) in the expansion of \(k-rh\) is \(\int_E x^n h(x)\,d\mu(x)/\chi(x)\), equal to the squared norm by orthogonality.
Multiply by \(P(k+rh)\) to obtain (3).

<a id="crossing"></a>
## Moving the largest root through two

First use \(\chi\) a square with all roots in \(I\).
For a root \(z\) of \(h\), set \(L_z(x)=h(x)/((x-z)h'(z))\) and \(\lambda_z=\int L_z^2\,d\mu/\chi>0\).
For every polynomial \(f\) of degree at most \(2n-1\),
\[
                      \int_E f\,d\mu/\chi=\sum_{h(z)=0}\lambda_z f(z).
                                                                  \tag{4}
\]
Indeed division by \(h\) leaves just the integral of the remainder by orthogonality.
Interpolate that remainder at the roots of \(h\) and use that \(L_z^2-L_z\) is a multiple of \(h\) of degree at most \(2n-2\).
Applying (4) to the polynomial integrand in (2) after combining the two terms gives
\[
                     k(T)=h(T)-\sum_{h(z)=0}\lambda_z\chi(z)
                                             \frac{h(T)}{T-z}.
                                                                  \tag{5}
\]
If the largest root \(z\) of \(h\) is at least \(2\), then \(k(z)=-\lambda_z\chi(z)h'(z)<0\).
Consequently \(k\) has a still larger root.

Fix \(u\in I\).
For \(\chi=(T-u)^{2n}\), the largest root of \(h\) exceeds \(2\) for all sufficiently large \(n\).
To see this apply (4) to \(f(x)=(x-2)(x-d)^{2n-2}\).
The integral becomes
\[
        \int_E\frac{x-2}{(x-u)^2}
                   \left(\frac{x-d}{x-u}\right)^{2n-2}d\mu(x).
\]
The ratio in parentheses lies in \([0,1)\) on the first \(g-1\) intervals and exceeds one on the last.
The integral is eventually positive, which forces a quadrature node above two.

We can reach these large degrees continuously for the purpose of testing the largest roots.
For \(n=1,2,\ldots\) vary \(v\) from \(d\) to \(u\) in
\[
                     \chi=(T-u)^{2n-2}(T-v)^2 .
\]
At \(v=d\) use the limit from the right.
The limiting \(k,h\) are the preceding degree's final polynomials multiplied by \(T-d\), starting with \(1,1\) in degree zero.
To prove this for either measure, put \(dw=d\mu/(x-u)^{2n-2}\) or \(d\nu/(x-u)^{2n-2}\).
Let \(p\) be the preceding monic orthogonal polynomial and \(p_v\) the new one.
The trial polynomial \((T-v)p\) gives
\[
                     \int_E \frac{p_v(x)^2}{(x-v)^2}\,dw(x)
                         \le \int_E p(x)^2\,dw(x).
\]
The roots stay in the compact convex hull of \(E\).
Every subsequential coefficient limit \(p_*\) satisfies the same inequality at \(v=d\) by first excluding a neighborhood of \(d\) and then shrinking it.
Since the weight there has density comparable to \((d-x)^{1/2}\) or \((d-x)^{-1/2}\), this requires \(p_*(d)=0\).
Uniqueness of the minimizing monic polynomial for \(dw\) gives \(p_*=(T-d)p\), proving the limit.

Thus the maximum of \(d\) and the largest root of each polynomial varies continuously across the successive paths, starting at \(d\).
Stop at the first time the largest root of \(k\) reaches \(2\).
The largest root of \(h\) is still below \(2\) by (5), and was below \(2\) throughout the earlier paths.
At a nearby earlier point in the same path we therefore have both polynomials supported in \((-2,2)\) and
\[
                        0<k(2)/h(2)<r(2).                          \tag{6}
\]
Here a first crossing at a common endpoint of two paths is approached from the path ending there.
These strict conditions persist when all \(2n\) nodes move independently a little within \(I\) and become distinct, since the measure systems remain positive on \(E\).

<a id="splitting"></a>
## Avoiding collisions at the interpolation nodes and the endpoints

We can arrange that neither \(h\) nor \(k\) vanishes at any endpoint of \(E\).
To see this, consider the space of functions \(p-rq\) on \(I\) with both degrees at most \(n\) and equal coefficients of \(T^n\).
It has dimension \(2n+1\), since \(Q/P\) has simple poles and \(r\) cannot be rational on any subinterval.
For each fixed endpoint \(x\), imposing \(p(x)=0\) or \(q(x)=0\) separately gives a subspace of dimension \(2n\).
On each such subspace evaluation at \(2n\) generic distinct nodes is invertible.
Indeed, in any prescribed open neighborhoods choose the evaluations successively, each time taking a point where some nonzero function in the remaining kernel does not vanish.
This gives an open dense set of choices and we may intersect the finitely many such sets.
The [interpolation pair](#interpolation) cannot then satisfy any of the excluded conditions.

We also choose \(h(t)\ne0\) at each node \(t\).
Otherwise \(k(t)=0\) too and division by \(T-t\) gives a nonzero element of the corresponding space for degrees at most \(n-1\) vanishing at all the other \(2n-1\) nodes.
The same evaluation argument rules this out on an open dense set.
Any common factor away from the nodes would yield a lower degree pair with all the interpolation conditions, contrary to uniqueness after multiplying by different monic factors to restore the degree.

Finally \(k-rh\) has a simple zero at each node for an open dense set of choices.
The normalized interpolation equations form an invertible linear system in the \(2n\) lower coefficients by existence and uniqueness.
The coefficients thus vary differentiably with the distinct nodes.
If the derivative of \(k-rh\) in its argument vanished at one chosen node throughout some open set of node tuples, vary that node alone.
Differentiation of the interpolation equations would give the homogeneous system for the coefficient derivatives, forcing them all to vanish.
On a short interval the same \(k,h\) would then satisfy \(k=rh\) everywhere, which is impossible.
This proves the assertion and makes the zeros of \(Pk^2-Qh^2\) at the nodes simple.

Write \(Y=(Pk^2-Qh^2)/\chi\), of degree \(g-1\) by (3).
At \(d_i\) its sign is \((-1)^{g-i}\), and at \(a_{i+1}\) the sign is opposite.
At \(2\) its sign is positive by (6) and \(P(2)<0\).
There is a root in each \((d_i,a_{i+1})\) for \(1\le i\le g-2\) and one in \((d,2)\).
These account for its full degree, and simplicity at the nodes ensures \(\gcd(Y,\chi)=1\).

<a id="labels"></a>
## Restoring the given trace polynomials

Take the monic common factors \(S=\gcd(A,Q)\) and \(J=\gcd(B,P)\) over the reals.
Then \(A=PS/J\), \(B=QJ/S\) and \(S,J\) have equal degrees and only interior roots.
The real monic choices \(K_0=Jk,\ H_0=Sh\) give
\[
                  AK_0^2-BH_0^2=SJ\,\chi Y.
\]
The right side has only simple interior roots, since all its factors are squarefree and pairwise coprime.
The two multipliers also have only simple interior roots and are coprime by the endpoint exclusions.
Now perturb the lower coefficients of \(K_0,H_0\) to rational numbers.
Keep the degrees and monicity and avoid the finitely many proper hyperplanes of vanishing at roots of \(AB\).
The desired rational choices exist by density.
All the strict root conditions persist for sufficiently small perturbations by opposite signs at the ends of small disjoint neighborhoods of the old roots in each polynomial.
The leading coefficient in (3) stays positive and the common degree of the two monic multipliers still cancels the top power in their weighted difference.
Vanishing at the roots of \(AB\) is now excluded for the difference too.
This proves the [general construction](#general).

<a id="coefficient"></a>
## The coefficient loss for positive interpolation weights

For square \(\chi\), testing the monic polynomial \(\sqrt\chi\) in the minimum (3) gives \(c\le2\mu(E)<4+\gamma-\beta\).
The node splitting and rational perturbation above may be small enough to preserve this strict upper bound.

Even spreading the nodes over all gaps with positive weight cannot make the coefficient large when the exterior roots are close.
Suppose all the interpolation nodes are in \((-2,2)\setminus E\) and \(\chi>0\) on \(E\).
In increasing order pair them as \(u_1\le v_1\le u_2\le v_2\le\cdots\le u_n\le v_n\).
Each interval \([u_i,v_i]\) misses \(E\) since the sign of \(\chi\) between two consecutive unequal nodes of odd and even indices is negative.
Use \(p(T)=\prod_i(T-v_i)\) as the trial polynomial in (3).
After cancelling common factors,
\[
       \frac{p(T)^2}{\chi(T)}
        =\prod_i\frac{T-v_i}{T-u_i}
        =1-\sum_j\frac{\rho_j}{T-w_j},
       \qquad \rho_j>0,\qquad
       \sum_j\rho_j=\sum_i(v_i-u_i).
\]
Here strict interlacing after cancellation gives negative residues at the remaining left endpoints \(w_j\), and expansion at infinity gives their sum.
Using (1) and \(r(w_j)>0\) we obtain
\[
 \frac c2\le \int_E\frac{p^2}{\chi}\,d\mu
      =\mu(E)+\sum_j \rho_j(1-r(w_j))
      \le\mu(E)+\sum_i(v_i-u_i).
\]
The total length of the node intervals and the first \(g-1\) components of \(E\) is at most four.
Consequently \(c\le8+\gamma-\beta\).
This bound applies before the final rational perturbation, and can be preserved with arbitrarily small slack afterwards.
It concerns the positive branch interpolation and leaves open other ways of choosing the multipliers.

<a id="counts"></a>
## A bound from the signed root counts at every order of contact

The coordinating researcher suggested testing the first coefficient against the cumulative difference of the root counts.
This gives an obstruction even when the first discrepancy is delayed and the construction of the multipliers is unrestricted.
Keep the trace pair of the [question](#question), with any monic real \(K,H\) of equal degree supported in \((-2,2)\).
Define
\[
        F(T)=\frac{A(T)K(T)^2}{B(T)H(T)^2}
           =1+cT^{-b}+O(T^{-b-1}),\qquad c\ne0 .
\]
The coefficient \(c\) is positive if \(D\) has all roots in \((-2,2)\) since \(D(\gamma)>0\).
Here we allow either sign and put no restrictions on the roots of \(D\).
Let \(N(x)\) count the poles of \(F\) above \(x\) minus the zeros above \(x\), including multiplicities.
Write \(L=\sup_{-2<x<2}|N(x)|\).
For any sequence with \(\gamma\to2\) and \(L\le L_*\) fixed,
\[
                       \limsup |c|\le 4 L_* .                       \tag{7}
\]
Thus achieving \(|c|\ge21\) would require \(L\ge6\) eventually.

Indeed \(N\) equals \(1\) on \((\beta,\gamma)\) and vanishes elsewhere outside \([-2,2]\) up to endpoints.
For \(T>\gamma\), integrating one logarithmic difference per paired zero and pole gives
\[
                    \log F(T)=\int_{\mathbb R}\frac{N(x)}{T-x}\,dx .
\]
Consequently with \(s=b-1\), every monic polynomial \(V\) of degree \(s\) satisfies
\[
                        c=\int_{\mathbb R}V(x)N(x)\,dx .             \tag{8}
\]
Use the polynomials \(S_j(2\cos\theta)=\sin((j+1)\theta)/\sin\theta\).
They are monic by the recurrence \(S_0=1,\ S_1=x,\ S_{j+1}=xS_j-S_{j-1}\).
The substitution \(x=2\cos\theta\) gives \(\int_{-2}^2 |S_j|\,dx=4\).
Taking \(V=S_s\) gives \(c\ge-4L\) for all \(s\) by positivity of \(S_s\) above two.
For bounded \(s\) the same test proves (7) since the exterior integral tends to zero.

For \(s\to\infty\), fix \(l\ge1\) and eventually take
\[
         V=S_s-\frac1l\sum_{j=1}^l
                        \frac{S_s(\gamma)}{S_{s-j}(\gamma)} S_{s-j}.
\]
This polynomial is nonpositive on \([\beta,\gamma]\).
Indeed the ratio \(S_s/S_{s-j}\) increases for \(x=2\cosh t>2\), by the formula \(\sinh((s+1)t)/\sinh((s-j+1)t)\) and the strict increase of \(y\coth y\) for \(y>0\).
The latter follows from \(\sinh(2y)>2y\).
For fixed \(j\) the ratio at \(\gamma\) tends to one.
For example each adjacent ratio \(\sinh((m+1)t)/\sinh(mt)\) lies between \(e^t\) and \(e^t(1+1/m)\) by the geometric sum.
By Cauchy–Schwarz and orthogonality of the sines on \([0,\pi]\),
\[
      \int_{-2}^{2}|V-S_s|\,dx\le
          \frac{\pi\sqrt2}{l}
          \left(\sum_{j=1}^l
               \left(\frac{S_s(\gamma)}{S_{s-j}(\gamma)}\right)^2\right)^{1/2}.
\]
Substitution into (8) gives the upper bound \((4+\pi\sqrt{2/l})L_*\) on the upper limit.
Let \(l\to\infty\) to prove (7), since every sequence of indices has a subsequence of bounded orders or orders tending to infinity.

<a id="dyadic"></a>
## The discrepancy that must be removed from a dyadic pair

The proof gives \(|c|\le(4+o(1))L+o(1)\) even for varying \(L\) as \(\gamma\to2\).
Indeed when \(L\ge1\) divide (8) by \(L\) throughout, and \(L=0\) is covered by (7).
The constant four is the exact interval length in the first order case.
This tests the signed counts at the two given powers directly.
See also the [variance bounds for separate powered angle lists](Yin_C_G0917_v8.md#angles).

For Salem numbers \(\tau\) take as \(A,B\) the traces of the levels \(2^t,2^{t+1}\) with \(2^t\log\tau\to0\).
The powers preserve the degree since only the unique exterior conjugate can have the same power as \(\tau\).
Their distinct exterior roots and irreducibility therefore give a coprime trace pair, with \(\gamma=2\cosh(2^{t+1}\log\tau)\to2\).
For the raw quotient \(A/B\) the [dyadic congruence](Yin_C_G0858_v4.md#construction) gives \(|c|\ge 2^{t+1}\) at its first differing order, since the lifts have constant term one and \(1/T=z+O(z^3)\).
Thus its discrepancy \(L_0\) satisfies
\[
                         L_0\ge (1-o(1))\,2^{t-1}.                  \tag{9}
\]
Each trace threshold is also an angle threshold on the upper semicircle under \(T=2\cos\theta\).
In particular (9) is a lower bound for a difference of actual circle counts.
If the corrected quotient has discrepancy at most two, the signed count of \(K/H\) must have absolute value at least \((L_0-2)/2\) somewhere, because its contribution is doubled.
Consequently \(m\ge(L_0-2)/2\).
The arithmetic cost here is a requirement on the distribution and degree of the auxiliary roots.
The analytic estimate permits arbitrarily many such roots on the circle.

<a id="delay"></a>
## Delayed interpolation with positive weights still has discrepancy at most two

In (2) we can take \(\deg\chi=2n+1-b\) for any \(1\le b\le2n+1\), still requiring \(\chi>0\) on \(E\) with all nodes in \((-2,2)\setminus E\).
Keep \(h\) monic orthogonal for \(d\mu/\chi\) and define \(k\) by (2).
The same degree argument gives \(k\) monic of degree \(n\), now with \(k-rh\) of leading order \(T^{n-b}\), and (5) remains valid.
This yields exactly the order \(b\) for \(F=Pk^2/(Qh^2)\).
The [label restoration](#labels) leaves this ratio unchanged before the final perturbation.
For this argument assume the multiplier roots are interior as required in the [count bound](#counts).

Pair the nodes as in the [coefficient estimate](#coefficient), except that for odd degree we first set aside the leftmost node \(w<a_1\), which exists by positivity on \(E\).
Write \(R=\prod_i (T-v_i)/(T-u_i)\) for the paired factors.
Then \(R\chi\) is a polynomial nonnegative on \([a_1,\gamma]\), being a square times \(1\) or \(T-w\).
The rational function \(Rk/h\) has only simple poles with negative residues.
Indeed multiply (2) by \(R/h\).
At a root \(z\) of \(h\), the integral term after multiplication contributes residue
\[
     \frac{(R\chi)(z)}{h'(z)}
          \int_E\frac{h(x)}{z-x}\frac{d\mu(x)}{\chi(x)}
             =-\lambda_z(R\chi)(z)
\]
when \(z\) is off \(E\), by (4).
For a root of \(h\) on \(E\) the same residue follows directly from (5), since \(R\) has no pole there.
At each pole \(u\) of \(R\), the term \(Rr\) contributes the negative residue of \(R\) times \(r(u)>0\).
These contributions add even at coincident poles, proving the assertion.

The function \(Rk/h\) tends to one and increases between its poles, with one zero after each pole before the next pole or infinity.
For a constant function the count is zero.
Its signed count as defined for (7) is thus either \(0\) or \(-1\).
For \(R^2Q/P\) the signed count is \(-2\) on the paired intervals and \(-1\) on \(E\), and zero elsewhere, apart from endpoints.
Taking their quotient in the form \(F=(Rk/h)^2/(R^2Q/P)\) gives \(L\le2\).
It follows from (7) that \(\limsup c\le8\) on this whole class as \(\gamma\to2\), regardless of the delay.
The proof applies to the actual ratio with these interpolation conditions.
An arbitrary perturbation of a higher order contact may restore \(b=1\).

<a id="unbounded"></a>
## Real roots alone allow unbounded discrepancy

The count hypothesis of (7) cannot be inferred merely from the three real root conditions.
In fact start with any rational solution in the [question](#question) in which \(K,H,D\) have only simple interior roots and \(K,H\) are coprime to one another and to \(AB\).
The same \(A,B\) admit such solutions of arbitrarily large discrepancy with exactly the same \(b,c\).
This also applies to the [degree-ten example](#example) with \(c=1659/10\).

Choose a rational point \(t\) in an open interval inside \((-2,2)\) where \(AB>0\), avoiding all roots of \(ABKHD\).
Write
\[
            \eta=\sqrt{B(t)/A(t)}\,|H(t)/K(t)|\notin\{0,1\}.
\]
Insert into \(K,H\) the respective monic factors
\[
       \epsilon^q U((T-t)/\epsilon),\qquad
       \epsilon^q V((T-t)/\epsilon)
\]
for a sufficiently small positive rational \(\epsilon\).
Here \(U,V\) are coprime monic rational polynomials of degree \(q\) and each of
\(U,V,U-\eta V,U+\eta V\) has \(q\) simple real roots.
The new roots of the multipliers are interior for small \(\epsilon\).

We require the new quotient of multipliers to agree with \(K/H\) through \(T^{-b}\) at infinity.
This holds automatically if \(U/V=1+O(T^{-b-1})\).
Otherwise when \(m=\deg K\ge b\), replace the old \(K\) before multiplication by the monic degree \(m\) polynomial whose coefficients from degree \(m-1\) through \(m-b\) are taken from the Laurent expansion of
\[
                      K(T)\frac{V((T-t)/\epsilon)}{U((T-t)/\epsilon)},
\]
leaving all other coefficients unchanged.
The changes are rational and tend to zero.
This preserves the specified expansion after insertion, hence both \(b\) and \(c\).

The new difference tends coefficientwise to \((T-t)^{2q}D\), so the old simple roots persist nearby.
At \(T=t+\epsilon y\), dividing by \(\epsilon^{2q}\) gives the limiting polynomial
\[
          A(t)K(t)^2\big(U(y)-\eta V(y)\big)\big(U(y)+\eta V(y)\big).
\]
Its \(2q\) roots are real and simple by coprimality.
Signs on small intervals around these roots give \(2q\) further simple interior roots in the original coordinate, accounting for the full degree since the order at infinity is unchanged.
The old multiplier roots and their separations persist, and the two inserted factors have disjoint roots near \(t\).
Thus all the required coprimalities hold.

For explicit choices write \(C_q(\cos\theta)=\cos(q\theta)\).
Every level strictly between \(-1\) and \(1\) has \(q\) simple real preimages.
If \(m<b\), first take \(q>b\), \(V=2^{1-q}C_q\) and \(U=V+\delta\) for a sufficiently small nonzero rational \(\delta\).
The three required levels of \(V\) in addition to zero are \(-\delta,-\delta/(1-\eta),-\delta/(1+\eta)\), so this increases the degree past \(b\) without any correction.
Use the resulting solution and a fresh \(t\) for the next insertion.

Now let \(q\) tend to infinity through odd integers.
Start with
\[
             V(y)=y^q,\qquad
             U(y)=y^q\big(1+C\,C_q(1/y)\big)
\]
for a rational \(C>1+\eta\).
These are monic because \(C_q(0)=0\), and \(U(0)\ne0\).
The roots of \(U,U-\eta V,U+\eta V\) are obtained by reciprocating the solutions at the three nonzero levels \(-1/C,(\eta-1)/C,(-\eta-1)/C\).
At least \((q-1)/2\) roots of \(U\) are positive by counting the full cosine oscillation intervals in \(0<\theta<\pi/2\).
Split the roots of \(V\) into distinct small negative rational numbers, preserving the three simple root conditions.
Then insert and correct as above.
The old roots stay on their original sides of \(t\), and the inserted roots decrease \(N(t)\) by at least \(q-1\).
This gives unbounded discrepancy while preserving the first coefficient.
It shows why increasing the signed count alone does not address the missing lower bound on shrinking inputs.

## Assessment history

### Decision interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:18 |
| status | proved |
| reason | I accept the identity and the coefficient restrictions. The two positive measures give the required zero locations after splitting, and the signed count tests the leading coefficient independently of node separation. The last construction preserves that coefficient when increasing the count. The general construction supplies no lower bound of 21 on a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Trace conditions](#question) | Rational hypotheses, three residues, circle lift, order and shrinking Salem implication. |
| argument | [Degree-ten example](#example) | Both powers, exact arithmetic, all signs, root locations and gcd tests. |
| statement | [General construction](#general) | The construction for every specified pair and all accompanying residue, coefficient, discrepancy and delay assertions. |
| argument | [Measures](#measure) | Partial fractions, variable changes, endpoint integrability and total mass in (1). |
| argument | [Interpolation](#interpolation) | Positive weights, multiplicities, uniqueness, both orthogonal polynomials and (2)–(3). |
| argument | [Crossing](#crossing) | Quadrature, (4)–(6), both limits at the endpoint and the first contact. |
| argument | [Separation](#splitting) | Open dense choices, simple contacts, endpoint signs and degree exhaustion. |
| argument | [Restoring labels](#labels) | Real factor exchange, cancellation and rational perturbation with strict root conditions. |
| argument | [Coefficient](#coefficient) | Square and general positive weights, repeated nodes, interval lengths and perturbation limits. |
| argument | [Signed counts](#counts) | All real interior multipliers, unrestricted difference roots, both signs, (7)–(8) and every order. |
| argument | [Dyadic application](#dyadic) | Varying discrepancy, all admissible Salem sequences, (9), circle counts and degree cost. |
| argument | [Delay](#delay) | Every indicated order, odd degree, coincident poles, exact ratio and interior multiplier hypothesis. |
| argument | [Unbounded counts](#unbounded) | Any indicated rational starting solution, both degree cases, preservation of order and coefficient and arbitrarily large discrepancy. |
| dependency | [Earlier square tests](Yin_C_G0967_v1.md#test) | Trace pair and residue requirements only. |
| dependency | [Analytic bound](Yin_C_G0967_v1.md#bound) | Uniform implication (1), distinct points, parity and omission of zero. |
| dependency | [Uniformity](Yin_C_G0967_v1.md#mean) | Order of limits in the established coefficient estimate. |
| dependency | [Lifted powers](Yin_C_G0967_v1.md#powers) | Cost of the two levels and use of auxiliary circle factors. |
| dependency | [Original polynomial](Yin_C_G0967_v1.md#obstruction) | Degree-ten input, power recursion and fourth trace only. |
| dependency | [Dyadic congruence](Yin_C_G0858_v4.md#construction) | Coefficient digit gain, reversal convention and distinct powered orbits. |
| dependency | [Angular comparison](Yin_C_G0917_v8.md#angles) | Separate arc variance and the two lengths, for comparison only. |
| dependency | [Gonchar and López Lagomasino](../audits/literature/GL78/readme.md#edition) | English edition, §2, pp. 450–451, interpolation setting and method attribution. |
| dependency | [Yattselev](../audits/literature/Yat22/readme.md#edition) | Institutional manuscript and arXiv v1, §2.1, p. 3, orthogonality and remainder formulas only. |
| review | [R2622](../audits/reviews/Yin_R_G2622_v1.md#finding) | Isolated independent review of the thirteen sections, the finite signs and the applications of the project and interpolation inputs. |

## Current assessment

[Selected decision](#decision-interpolation)
