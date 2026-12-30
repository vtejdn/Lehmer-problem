---
author: Yin
---

# Surviving roots of unity and the measures of the conjugate polynomials

<a id="origin"></a>
## Sampling a rational logarithmic derivative

On 30 December 2026 UTC I investigated the [periodic trace construction](Yin_C_G0992_v1.md#statement) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [Taylor conditions in v2](Yin_C_G0992_v2.md#rank) count exceptional choices but can cost the full logarithm of the period when many roots are lost.
The [positive density argument in C345 v933](Yin_C_G0345_v933.md#sampling) uses the values of a polynomial on a subset of a grid.
For the conjugate pair the corresponding function has poles outside the grid.
I bound their contribution at the shortest scale by an integral product and then estimate how many can project to one arc.
The second estimate uses the unknown joint height with a power less than one in the final bound.

<a id="statement"></a>
## Positive density and the number of choices of small cost

Use [C992 v1, (1)–(3)](Yin_C_G0992_v1.md#statement) and [C992 v2, (1)](Yin_C_G0992_v2.md#statement).
Thus \(P\) is monic, irreducible, reciprocal and integral of degree \(d=2g\ge2\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
We use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), including the leading scalar.
Integrals on the unit circle use probability arclength \(\nu\).
For a nonzero rational function \(F\), \(m(F)=\int\log|F|\,d\nu\).
Use \(\log^\pm y=\max(0,\pm\log y)\) for \(y>0\).

For an integer \(D>2d\) take any period \(T\ge d\) of the traces \(t_j=\sum_{P(\alpha)=0}\alpha^j\) modulo \(D\).
Choose integers \(r_j=r_{-j}=r_{j+T}\) with \(r_0=d\) and \(r_j\equiv t_j\pmod D\).
Write \(\partial=X\,d/dX\) and
\[
\begin{gathered}
 H=1-X^T,\qquad Y=-g(1+X^T)-\sum_{j=1}^{T-1}r_j X^j,\qquad
 A=PH,\qquad L=\big(H(\partial P-gP)-PY\big)/D,\qquad B_\pm=A\pm iL,\\
 h=\int \log\max(|A|,|L|)\,d\nu,\qquad b=m(B_+)=m(B_-),\\
 \xi_j=\exp(2\pi i j/T),\qquad S=\{j\bmod T:Y(\xi_j)\ne0\}.
\end{gathered}
\]
The points indexed by \(S\) are the grid zeros of \(A\) remaining after division by the common factor of the three entries.
For any fixed \(0<\rho_0\le1\) we have
\[
 \boxed{\quad |S|\ge\rho_0 T\quad\Longrightarrow\quad
     \log(1/\mu)\ll 1+h
          \ll_{\rho_0} 1+b+(d^2/T)^{9/14} .\quad}                    \tag{1}
\]
The first bound holds without the density assumption.
No coefficient bound on the representatives is required.

Suppose \(\mu\to0^+\) and put \(x=\log(1/\mu)\).
If \(d^2/T=o(x^{14/9})\), then
\[
                       b=o(x)\quad\Longrightarrow\quad |S|=o(T).     \tag{2}
\]
The period condition holds whenever \(\log D\ge c d\) for any fixed \(c>0\) on a tail, in particular for \(D=5^d\).
Fix an integer \(q\ge2\).
Offer at most \(q\) choices on each of the nonzero orbits of \(j\mapsto-j\bmod T\), with at least one choice on each.
For any \(\epsilon=o(1)\), \(\epsilon\ge0\), the number of choices with \(b\le\epsilon x\) is at most
\[
                                 \exp(o(T)) .                        \tag{3}
\]
Here (3) uses the same period condition as (2).
It includes the three choices per orbit in [the spectral test](Yin_C_G0992_v1.md#limits).
The assertion is about cardinality, and allows exceptional sequences with a vanishing fraction of active points.

<a id="comparison"></a>
## The rational function to be sampled

By [v2, period and poles](Yin_C_G0992_v2.md#period), \(L\) is integral and \(A,B_+,B_-\) have degree \(n=T+d\le2T\), constant one and leading coefficient \(-1\).
The simple nontorsion poles of \(L/A\) are the roots of \(P\).
As in [v2, the joint height](Yin_C_G0992_v2.md#loss), [C147 v304, (2)](Yin_C_G0147_v304.md#models) gives \(\mu\gg e^{-24h}\) since \(m(A)=\mu\le1\).
In particular \(h\ge\mu\), by the definition of \(h\), and \(0\le b\le h+\log 2\).

Let
\[
 R=B_+/A,\qquad f=\partial\log R=(\partial R)/R,\qquad
 Z=Hf,\qquad v=\log|Z/T|,\qquad v_\pm=\max(\pm v,0).
\]
Since \(R\) is nonconstant, \(f\ne0\).
The three derivatives in [v2, proof of (6)](Yin_C_G0992_v2.md#loss) give
\[
                  h\le b+\log n-m(f)+O(1)
                    \le b+\int v_-\,d\nu+O(1).                      \tag{4}
\]
Indeed \(m(H)=0\), \(m(f)=\log T+\int v\,d\nu\) and \(n/T\le2\).
Every grid pole of \(f\) is at most simple.
At \(j\in S\), \(A\) has a simple zero and \(B_+\) is nonzero by [v1, the common divisor](Yin_C_G0992_v1.md#division).
The term \(-X/(X-\xi_j)\) in \(f\) gives \(Z(\xi_j)=T\), hence \(v(\xi_j)=0\).

We also have
\[
                           \|v_+\|_2\ll 1 .                           \tag{5}
\]
For clarity, group \(f/n\) as in [v2, (5)](Yin_C_G0992_v2.md#loss).
Its absolute value on the circle is bounded by the sum of the moduli of at most five rational functions \(V\) with nonnegative real part in the disk and \(V(0)\in[0,2]\).
Following [C345 v933, (8)](Yin_C_G0345_v933.md#application), take the analytic logarithm \(U=\log(1+V)\) real at zero, with \(|\Im U|\le\pi/2\).
The mean of \(U^2\) on every interior circle centered at zero equals \(U(0)^2\) by its power series.
Taking real parts bounds the mean of \((\Re U)^2\) by \(\log^2 3+\pi^2/4\).
The same bound holds on the boundary by first taking limits on closed arcs avoiding the finitely many poles, and then exhausting their complement.
Use \(\log(1+|V|)\le\log 2+\Re U\), \(|H|\le2\) and \(n/T\le2\) to obtain (5).

<a id="poisson"></a>
## Changes of logarithmic modulus under radial averaging

For \(s>0\) use the Poisson kernel
\[
    \mathcal P_s(\theta)=\frac{1-e^{-2s}}{|1-e^{-s+i\theta}|^2}
         \asymp\frac{s}{s^2+\|\theta\|_{2\pi}^2}\quad(0<s\le1),
\]
where \(\|\theta\|_{2\pi}\) is distance to \(2\pi\mathbb Z\).
Convolution uses \(\nu\).
For a polynomial \(F\ne0\) define, away from its zeros,
\[
 E_s(F;\theta)=(\mathcal P_s*\log|F|)(\theta)
                -\log|F(e^{i\theta})|+\tfrac12 s\deg F .
\]
This is additive on products.
A nonzero root \(\gamma\) with argument \(\phi\) and \(u=|\log|\gamma||\) contributes
\[
 e_s(u,\theta-\phi)
   =\frac12\log\frac{\cosh(u+s)-\cos(\theta-\phi)}
                        {\cosh u-\cos(\theta-\phi)}\ge0 .             \tag{6}
\]
Indeed, up to a constant the logarithm on the circle is
\(\log|1-e^{-u+i(\theta-\phi)}|\).
Convolution adds \(s\) to \(u\) as in [C345 v933, (6)](Yin_C_G0345_v933.md#sampling), including \(u=0\) by the integrable logarithmic singularity.
Squaring the modulus gives (6) after the correction \(s/2\).
A zero at the origin contributes \(s/2\).
Thus \(E_s(F)\ge0\), is increasing in \(s\) and has integral \(s\deg F/2\).

Set
\[
                  \Omega=P B_+B_-=P(A^2+L^2)\in\mathbb Z[X].
\]
Its degree is at most \(5T\), its constant and leading coefficients are one and \(m(\Omega)=\mu+2b\).
Let \(\Omega_0\) be obtained by removing all its factors on the grid, with their full multiplicities.
By the [cyclotomic argument of v2](Yin_C_G0992_v2.md#grid), \(\Omega_0\) is monic integral, \(m(\Omega_0)=m(\Omega)\) and
\(\prod_{j\bmod T}|\Omega_0(\xi_j)|\ge1\).
All finite poles of \(Z\) are outside the grid and occur among these roots, with sufficient multiplicity since \(f\) is a logarithmic derivative.
Thus \(N=\Omega_0 Z\) is a polynomial with \(\deg N\le\deg\Omega_0+T\) since \(f\) is bounded at infinity.
Apply the definition to \(N\) and \(\Omega_0\) at \(\theta_j=2\pi j/T\) for \(j\in S\).
Using \(v(\xi_j)=0\) and \(E_s(N)\ge0\) gives
\[
     (\mathcal P_s*v_-)(\theta_j)
          \le (\mathcal P_s*v_+)(\theta_j)+Ts/2+E_s(\Omega_0;\theta_j).
                                                                         \tag{7}
\]

At the scale \(s_0=1/T\) we have
\[
              \frac1T\sum_{j\bmod T} E_{s_0}(\Omega_0;\theta_j)
                                        \ll 1+b .                    \tag{8}
\]
The unsmoothed logarithms have nonnegative sum by integrality.
The mean of the smoothed logarithms on the grid is at most \(m(\Omega_0)+(\deg\Omega_0/T)\log 2\).
Indeed each root contributes its constant \(\log^+|\gamma|\) and the additional term
\(T^{-1}\log|1-e^{-T(u+s_0)-iT\phi}|\).
The degree correction is bounded, proving (8).

<a id="clusters"></a>
## How many roots can project to one cell?

Partition the circle into \(T\) half-open cells of equal measure \(1/T\), with left endpoints \(\xi_l\).
Let \(a_l\) count the roots of \(\Omega\) whose arguments are in cell \(l\), with multiplicity.
Write
\[
           K=1+h+d^2/T,\qquad
           \|a\|_p=\left(\frac1T\sum_l |a_l|^p\right)^{1/p}.
\]
We claim that for \(1\le\lambda\le5T\),
\[
             \frac1T\#\{l:a_l\ge\lambda\}\ll K/\lambda^2,
                    \qquad \|a\|_{7/4}\ll K^{4/7}.                   \tag{9}
\]
The norm bound follows from the first inequality by summing in dyadic ranges since \(7/4<2\).

To show the first bound, note that
\(\sum_{\Omega(\gamma)=0}|\log|\gamma||=2m(\Omega)\ll1+h\)
by the unit endpoints.
Put \(s=c_1\lambda/T\) for an absolute \(c_1>0\) chosen sufficiently small below, with \(5c_1\le1\).
At most \(O((1+h)/s)\) roots have \(u>s\), accounting for at most \(O((1+h)T/\lambda^2)\) cells with at least \(\lambda/2\) such roots.
The constant may depend on the fixed \(c_1\).
Let \(M\) count cells with at least \(\lambda/2\) roots with \(u\le s\).
It suffices to bound \(M\) for \(\lambda\ge 4\pi/c_1\), since smaller \(\lambda\) cost an absolute constant in (9).

About the center of each of these \(M\) cells take the arc of angular radius \(s/2\), and let \(E\) be their union.
On that arc each of the indicated roots in its cell has angular distance at most \(s\) and contributes at least an absolute positive constant in (6).
In fact the increase of the numerator over the denominator is at least \(s^2/2\), while the denominator is \(O(s^2)\).
Counting the contributions separately even for overlapping arcs gives
\[
               c_2 M\lambda s\le \int_E E_s(\Omega)\,d\nu
\]
for an absolute \(c_2>0\) independent of \(c_1\).
Here each root is assigned to just one cell.

For the reverse inequality write
\[
 \log|\Omega|=3\log|P|+2\log|H|+U,\qquad
 U=\log|B_+/A|+\log|B_-/A| .
\]
We have \(\|U\|_1\ll1+h\).
Indeed \(\int\log^+|B_\pm/A|\le h+\log 2-\mu\) by the triangle inequality, and the signed means are \(b-\mu\).
The degrees in \(3\deg P+2\deg H=\deg\Omega\) agree.
The \(U\) contribution to the last integral is at most \(2\|U\|_1\) since the kernel is a probability density.
The \(P\) contribution is at most \(3ds/2\) by nonnegativity and the full integral.
For \(H\), the logarithm has bounded \(L^1\) norm by its zero mean and \(|H|\le2\).
Consequently its two logarithmic terms cost \(O(1)\), and its degree term costs \(Ts\nu(E)\) after including the factor two.
Since \(\nu(E)\le Ms/(2\pi)\), this gives
\[
          c_2 M\lambda s\le C(1+h)+3ds/2+ c_1 M\lambda s/(2\pi).
\]
Choose \(c_1\) small enough to absorb the last term.
We get \(M\ll (1+h)T/\lambda^2+d/\lambda\).
For \(\lambda\le C_3 d\) the second term is at most \(C_3 d^2/\lambda^2\).
For \(\lambda>C_3 d\), take the absolute \(C_3\) sufficiently large that the second term including its implied constant is below \(1/2\).
When \(M\ge1\) it can then be absorbed into the left side, and \(M=0\) needs no bound.
This proves (9).

<a id="larger"></a>
## Allowing a different radius at every sample

For each \(j\) let \(1\le t_j^*\le T\) be a real number.
Use the probability norm on residues as in (9).
We prove
\[
 \frac1T\sum_{j\bmod T} E_{t_j^*/T}(\Omega_0;\theta_j)
      \ll 1+b+\|t^*\|_{7/2}^{7/6} K^{9/14}.                         \tag{10}
\]
In fact the difference from (8) can be bounded using only angular counts and radial distances.

For a root in cell \(l\) with argument \(\phi\), let
\(r=\min_{m\in\mathbb Z}|j-l+mT|\).
With \(t=t_j^*\), (6) gives
\[
  0\le e_{t/T}(u,\theta_j-\phi)-e_{1/T}(u,\theta_j-\phi)
          \ll \frac{t^{7/6}(1+Tu)^{1/6}}{(1+r)^{7/6}} .             \tag{11}
\]
We need this only for roots off the grid.
To see the uniform bound, put \(y=\|\theta_j-\phi\|_{2\pi}\).
The derivative in \(s\) of (6) is
\(\sinh(u+s)/(2(\cosh(u+s)-\cos y))\).
For \(u\le1,\ s\le1\) this is at most \(C(u+s)/((u+s)^2+y^2)\).
For \(u>1\) it is bounded by an absolute constant.
If \(r\le2t\), integrate the bounds \(C/s\) or \(C\) to get \(O(\log(2t))\).
For \(r\le2t\) and \(r\) large this alone need not give (11).
When \(r\ge2\) we also have \(y\gg r/T\).
For \(u\le1\) the bound \(C/y\) gives \(O(t/r)\), and for \(u>1\) the bound \(O(t/T)\) suffices.
Together these prove (11) for \(r\le2t\), including \(r<2\) by \(\log(2t)\ll t^{7/6}\).
If \(r>2t\) and \(u\le1\), the two estimates \(O(t/r)\) and \(O(t(Tu+t)/r^2)\) give by taking powers \(5/6\) and \(1/6\) and multiplying
\[
                 \ll t(Tu+t)^{1/6}/r^{7/6}.
\]
Use \(Tu+t\le t(1+Tu)\).
For \(u>1\) use \(t/T\le t^{7/6}(1+Tu)^{1/6}/r^{7/6}\) since \(r\le T\).
This proves (11).

For all the roots of \(\Omega\) in cell \(l\) put
\[
        c_l=\sum (1+Tu),\qquad w_l=\sum(1+Tu)^{1/6}.
\]
The degree and the sum of depths give \(\|c\|_1\ll1+h\).
Hölder's inequality yields \(w_l\le a_l^{5/6}c_l^{1/6}\), hence
\[
              \|w\|_{3/2}\le\|a\|_{7/4}^{5/6}\|c\|_1^{1/6}
                             \ll K^{9/14}.
\]
Indeed \((5/6)(4/7)+1/6=9/14<2/3\), and the underlying measure is a probability.
The sum over \(l\) of \(w_l/(1+r)^{7/6}\), regarded as a function of \(j\), has \(L^{3/2}\) norm \(O(\|w\|_{3/2})\) by the triangle inequality for translates and convergence of the series of weights.
Use (11) for the subset of roots in \(\Omega_0\), and apply Hölder with exponents \(3,3/2\) to the mean over \(j\).
Since \(\|(t^*)^{7/6}\|_3=\|t^*\|_{7/2}^{7/6}\), this proves (10).

<a id="blocks"></a>
## Consecutive blocks with enough active points

Write \(\rho=|S|/T\ge\rho_0\).
Since \(Y\) is integral, membership in \(S\) depends only on the order of \(\xi_j\), equivalently on \(\gcd(j,T)\).
For a uniform starting residue \(a\), let \(N_m(a)\) count the active points in \(a+1,\ldots,a+m\).
We need the following version of [C345 v933, (3)](Yin_C_G0345_v933.md#gaps),
\[
                  \Pr\big(N_m<\rho m/4\big)\ll_{\rho_0} m^{-4}.
                                                                         \tag{12}
\]
Here the event allows nonempty intervals.
We spell out the change to the proof.
For \(m\) sufficiently large in terms of \(\rho_0\), use the [conditional mean bound](Yin_C_G0345_v933.md#sieve) there with length \(m\), modulus \(T\) and \(y=K_1\rho^{-2}\log m\), with a sufficiently large absolute \(K_1\).
After fixing the residues at the prime powers for primes at most \(y\), the conditional mean of \(N_m/m\) is at least \(\rho/2\).
In the [replacement and exponential estimate](Yin_C_G0345_v933.md#tail) the replacements at primes greater than \(m^6\) change any event probability by \(O(m^{-4})\) and preserve this mean.
For the resulting fraction the conditional expectation increments \(X_i\) satisfy
\[
 |X_i|\le4/y,\qquad
       \sum_i\mathbb E_{i-1} X_i^2\le C_1/y
\]
for an absolute \(C_1\ge4\), where the expectation uses the information through the previous increment.
On the enlarged lower tail one has \(\sum_i X_i\le-\rho/4\).
Taking \(\lambda=\rho y/(8C_1)\), we have \(\lambda|X_i|\le1\).
The conditional expectation of
\(\exp(-\lambda X_i-\lambda^2\mathbb E_{i-1}X_i^2)\)
is at most one by \(e^u\le1+u+u^2\) for \(|u|\le1\).
Iterating and bounding the exponential on this tail gives probability at most
\(\exp(-\rho^2y/(64C_1))\).
Choosing \(K_1\ge256C_1\) sufficiently large and undoing the replacements proves (12).
The threshold for the conditional mean may depend on \(K_1\), now fixed.
The remaining finite range of \(m\) is included in the implied constant.

Start with the block of residues \(0,\ldots,T-1\).
Split a block of length at least two into consecutive halves of lengths differing by at most one if both halves have active fraction at least \(\rho/16\).
Otherwise retain it, and retain every singleton reached.
Each final block has fraction at least \(\rho/16\).
Let \(t_j^*\) be the length of the final block containing \(j\).
Then
\[
              \Pr_j(R_0\le t_j^*<2R_0)\ll_{\rho_0} R_0^{-4}
                               \qquad (R_0=1,2,4,\ldots).            \tag{13}
\]
Indeed each final block in this range, for \(R_0\) large, has a rejected half of length \(l\ge R_0/3\), \(l\le R_0\), with fewer than \(\rho l/16\) active points.
Every subinterval of that half of length \(\lfloor l/2\rfloor\) has fewer than \(\rho\lfloor l/2\rfloor/4\) active points.
There are at least \(l/2\) distinct such starting positions, disjoint between the chosen halves.
At any depth of the splitting tree all block lengths still present are among the floor and ceiling of \(T\) divided by two to that depth, by induction.
Only a bounded number of depths meet \([R_0,2R_0)\) for \(R_0\) large, so the lengths of those subintervals have a bounded number of possibilities, each comparable to \(R_0\).
Apply (12) to each of these lengths and count the starting positions to obtain (13).
In particular \(\|t^*\|_{7/2}\ll_{\rho_0}1\).

<a id="sampling"></a>
## Sampling on each block

Take a final block of length \(t\), and denote its union of cells by \(I\).
For \(s=t/T\), at the angle of any \(j\in S\) in the block the kernel on \(I\) is bounded below by \(c/s\) for an absolute \(c>0\).
Use (7) for each such \(j\) and average over the active points in this block.
There are at least \(\rho t/16\) of them, so
\[
       \int_I v_-\,d\nu
         \ll_{\rho_0} \frac1T\sum_{j\ {\rm in\ the\ block}}
             \left((\mathcal P_s*v_+)(\theta_j)+t+E_s(\Omega_0;\theta_j)\right).
                                                                         \tag{14}
\]
The enlargement from active to all points uses nonnegativity.

For \(R_0\le t<2R_0\) the kernel at the left endpoint of each cell in this sum is bounded by an absolute multiple of the kernel of parameter \(R_0/T\) centered at any point in that cell.
Indeed the shift is at most \(2\pi/T\), and the ratio of scales is in \([1,2)\).
Let \(E_{R_0}\) here denote the union of cells of this size class.
The contribution from the first term before the implied constant in (14) is at most
\[
       C\int_{E_{R_0}} \mathcal P_{R_0/T}*v_+\,d\nu
                       \le C\sqrt{\nu(E_{R_0})}\,\|v_+\|_2 ,
\]
using Cauchy–Schwarz and the \(L^2\) contraction obtained by averaging translates.
This sums to \(O_{\rho_0}(1)\) over the dyadic classes by (5) and (13).
The second term has bounded mean by (13).
Use (10) with the block lengths for the last term.
Together with (4) we get
\[
               h\ll_{\rho_0} 1+b+(1+h+d^2/T)^{9/14}.
\]
Since \(9/14<1\), the term involving \(h^{9/14}\) is bounded by \(h/2\) after including its constant when \(h\) is sufficiently large in terms of \(\rho_0\).
This proves (1).

<a id="count"></a>
## Counting after cancellation

Under the period condition in (2), any subsequence with \(|S|/T\) bounded below and \(b=o(x)\) would contradict (1).
The [product estimate in v2](Yin_C_G0992_v2.md#period) gives
\(T\mu/d\ge\log(D/(2d))\) for sufficiently small \(\mu\), and \(T/d\to\infty\) uniformly.
In particular \(\log D\ge c d\) eventually gives \(d^2/T\ll_c\mu\) since \(d\to\infty\).
Indeed bounded degree and bounded measure would bound the integer coefficients by expansion of the root product, giving only finitely many possible inputs.

For (3) the maximum active size among all qualifying choices is \(o(T)\), taking the maximum to be zero for an empty family.
Otherwise select a violating sequence in (2).
There are at most \(2^{\tau(T)}\) possible active sets since each is a union of primitive orders, with \(\tau(T)\le2\sqrt T\) by divisor pairing.
For fixed \(S\), the Fourier identity
\[
                  -Y(\xi_j)=\sum_{l=0}^{T-1}r_l\xi_j^l
\]
shows that the vector of all \(r_l\) lies in a complex subspace of dimension \(|S|\).
Indeed this transform is invertible by the geometric series, and every entry outside \(S\) in the transform vanishes.
Projection to some \(|S|\) coordinates is injective there, by selecting linearly independent rows in a matrix of basis columns.
The coordinates each have at most \(q\) choices, even with the imposed symmetry and the fixed value \(r_0\).
Thus the total is at most \(2^{2\sqrt T}q^{o(T)}\), proving (3).

For the matrix \(V\) of [v1, (5)](Yin_C_G0992_v1.md#statement), when \(\delta\to0\) and \(g/(D\delta)\to0\), we have
\[
            b\le \mu+o(1)+
                 \sum_{\lambda\in\operatorname{spec}V}\log^+|\lambda|.
\]
Consequently (2) also applies when that sum is \(o(x)\).
The proof gives no obstruction of this size on an individual sequence with \(|S|/T\to0\).

## Assessment history

### Decision positive-density-of-surviving-points

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:19 |
| status | proved |
| reason | I adopt (1) through (3) and the spectral corollary after R2832. I checked the rational denominator used in (7), the count of projected roots including multiplicity, both exponents in (10), and the passage from a conditional tail to disjoint final blocks. The density is measured in the stated period. The small fraction that can survive in (2) may still consist of many points. A construction with very few active points remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v3](#statement) | Divergence at positive density in the indicated period range and a subexponential upper bound for the number of choices of small cost. |
| argument | [Comparison](#comparison) | Height and the boundary logarithm at the surviving points. |
| argument | [Poisson kernel](#poisson) | Rootwise correction and the integral product on the whole grid. |
| argument | [Multiplicity](#clusters) | Concentration in cells with no separation hypothesis. |
| argument | [Larger radii](#larger) | Hölder exponents and the bound for different radii at the sample points. |
| argument | [Blocks](#blocks) | Lower tail for nonempty intervals and the adaptive partition. |
| argument | [Averaging](#sampling) | The cost on all final blocks and absorption of the height term. |
| argument | [Counting](#count) | Periods, independent variables and the sufficient matrix estimate. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#statement) | Trace construction and logarithm of the determinant. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#division) | Exact common divisor and surviving simple poles. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#period) | Period estimate and endpoint coefficients. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#loss) | Three logarithmic derivatives and the five groups in (5). |
| dependency | [C992 v2](Yin_C_G0992_v2.md#grid) | Integral removal of selected roots of unity. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Simple nontorsion pole class and joint height. |
| dependency | [C345 v933](Yin_C_G0345_v933.md#sieve) | Conditional mean in intervals after fixing the small primes. |
| dependency | [C345 v933](Yin_C_G0345_v933.md#tail) | Independent replacements, bounded increments and conditional variances. |
| dependency | [C345 v933](Yin_C_G0345_v933.md#sampling) | Poisson kernel and logarithmic Fourier calculation on the circle. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and total measure. |
| support | [C345 v933](Yin_C_G0345_v933.md#application) | Second moment method for the logarithmic derivative. |
| support | [C345 v933](Yin_C_G0345_v933.md#gaps) | Earlier empty interval estimate. |
| support | [C992 v1](Yin_C_G0992_v1.md#limits) | The specific test at the modulus five to the power of the degree. |
| support | [R1833](../audits/reviews/Yin_R_G1833_v1.md#finding) | Review of the interval calculation. |
| support | [R2829](../audits/reviews/Yin_R_G2829_v1.md#finding) | Review of the pencil and spectral criterion. |
| support | [R2830](../audits/reviews/Yin_R_G2830_v1.md#finding) | Review of the height comparison and arithmetic of the grid. |
| review | [R2832](../audits/reviews/Yin_R_G2832_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-positive-density-of-surviving-points)
