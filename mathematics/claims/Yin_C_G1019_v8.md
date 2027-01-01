---
author: Yin
---

# Nonreal roots at constant levels and the gaps between real intersections

<a id="origin"></a>
## The size of a horizontal level

I proposed this argument as a strategy delegate for Sheng Yin and developed this proof draft on 1 January 2027 UTC for the [level test in S83](../strategies/Yin_S_G0083.md#inverse) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
How many nonreal roots must a real constant shift of a trace polynomial have when the original reciprocal polynomial is a shrinking strict record?
The [local integral in C345 v955](Yin_C_G0345_v955.md#statement) already compares the trace with the modulus of the chosen level on each gap between real intersections.
Keeping this normalization controls arbitrarily large levels for traces of any signature.
To obtain the stronger estimate involving a Gram determinant, I test the union of the long gaps on the circle and bound the negative logarithmic integral that can lie there.

<a id="statement"></a>
## Uniform bounds for constant shifts

Use natural logarithms and write \(\log^\pm y=\max(0,\pm\log y)\) for \(y>0\), with \(\log^+0=0\) and \(\log^-0=+\infty\).
Let \(\omega\) be probability arclength \(d\theta/(2\pi)\) on the unit circle.
For a nonzero polynomial \(A(z)=a\prod_j(z-\alpha_j)\) use the total logarithmic Mahler measure
\[
 m(A)=\int\log|A|\,d\omega=\log|a|+\sum_j\log^+|\alpha_j|.
\]
The integral normalization is that of [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including integrability at boundary roots.
All root counts include multiplicity unless distinct roots are specified.

Let \(Q\) be monic and real of degree \(N\ge1\).
Take any real \(c\) with \(|c|\ge1\) and put
\[
 \begin{gathered}
 P(z)=z^NQ(z+z^{-1}),\qquad T=Q+c,\qquad P_c(z)=P(z)+cz^N,\\
 s=s(c)=\#\{\lambda\in\mathbb C\setminus\mathbb R\mid T(\lambda)=0\},
 \qquad \mu=m(P),\qquad H_c=\int\log^+|P_c|\,d\omega .
 \end{gathered}
\]
Real intersections outside \([-2,2]\) are allowed without restriction.
Let \(d\nu(x)=dx/(\pi\sqrt{4-x^2})\) on \((-2,2)\), the image of \(\omega\) under \(x=2\cos\theta\).
Write
\[
 I=\int\log^-|Q|\,d\nu,\qquad
 b_c(x)=\log^-(|Q(x)|/|c|),\qquad B=\int b_c\,d\nu.
\]
Cut \((-2,2)\) at the distinct interior real roots of \(T\) and call the resulting open intervals gaps.
The width of a gap \(J\) is \(\nu(J)\), its angular length in \((0,\pi)\) divided by \(\pi\).
For \(0<t\le1\) let \(E_t\) be the union of the gaps of width at least \(t\), let \(r_t\) count these gaps and put \(L_t=\nu(E_t)\).
If there are no interior intersections, the only gap is \((-2,2)\).

**Real coefficients.**
With absolute constants,
\[
 \boxed{\quad I\ll 1+\mu+s^2/N.\quad}                                      \tag{1}
\]
If \(T\) has a root in \([-2,2]\), the same upper bound holds for \(B\).
If \(T\) has no root there, then \(N\ll1+\mu+s\).
For every \(0<t\le1\),
\[
 \int_{[-2,2]\setminus E_t} b_c\,d\nu\ll 1+st,\qquad
                 N L_t\ll s+H_c/t,\qquad H_c\le\log 2+\mu+B .              \tag{2}
\]

**Shrinking records.**
Now let \(Q\) have integer coefficients and work along any sequence on which \(P\) is a [shrinking strict record](Yin_C_G0933_v35.md#records).
Thus for \(d=2N\) we have \(0<\mu=\mathfrak m_d<\mathfrak m_{d-1}\) and \(\mu\to0\), where \(\mathfrak m_j\) is the least positive total logarithmic measure among nonzero integer polynomials of degree at most \(j\).
Let \(D_{2d}(P)\) be the Gram determinant of the \(d\) coefficient vectors of \(z^iP\), \(0\le i<d\), in the Euclidean space of coefficients of degrees \(0,\ldots,2d-1\).
Put
\[
                G=\frac{\log D_{2d}(P)-2d\mu}{d}.
\]
Eventually, simultaneously for all real \(|c|\ge1\),
\[
 \boxed{\quad s(c)\gg I\sqrt{N/G}\gg\sqrt{NI}
                       \gg \sqrt N\,\mu^{-1/6}.\quad}                       \tag{3}
\]
There are absolute \(a,\kappa>0\) such that whenever \(s\le\kappa N\) on this tail, \(T\) meets \([-2,2]\), \(s>0\) and \(t=aB/s\) satisfies
\[
 \begin{gathered}
  0<t\le1,\qquad I\le B\le 4I,\qquad
  t\le L_t\ll s/N,\qquad 1\le r_t\ll s^2/(NB),\\
            \int_{E_t}\log^-|Q|\,d\nu\ \ge B/4 .
 \end{gathered}                                                         \tag{4}
\]
In particular, for fixed \(K>0\), if \(s\le K\sqrt{NI}\), then \(I\asymp_K G\) and some gap of width \(\asymp_K\sqrt{I/N}\) carries at least a positive fraction depending only on \(K\) of the integral \(I\).

**An irreducible Salem family.**
For \(n=60j+8\), \(j\ge0\) integral, set \(N_n=(n+2)/2\) and
\[
 F(z)=z^3-z-1,\qquad F^*(z)=z^3 F(1/z),\qquad
 P_n(z)=\frac{z^nF(z)-F^*(z)}{z-1}=z^{N_n} Q_n(z+z^{-1}).
\]
These irreducible Salem polynomials satisfy, for all sufficiently large \(j\),
\[
       \#\{\lambda\notin\mathbb R\mid Q_n(\lambda)+c=0\}
                  \gg N_n\qquad(c\in\mathbb R,\ |c|\ge1).                 \tag{5}
\]
Their measures \(m(P_n)\) tend to the logarithm of the real root of \(F\) greater than one.

<a id="short"></a>
## The local estimate and its sum over short gaps

In [C345 v955, (1)–(2)](Yin_C_G0345_v955.md#statement) take \(g=N\) and its level equal to \(-c\), so its difference polynomial is \(T\).
The positive logarithmic integral there is \(I+\mu\).
For \(1\le|c|\le C\) its (1) already gives (1) here with a constant depending on \(C\).
It also gives (1) here for all \(|c|\ge1\) if \(Q\) is real-rooted.
For the remaining argument we use its local assertion for arbitrary monic real \(Q\).

Suppose \(T\) has at least one root in \([-2,2]\), possibly at an endpoint.
Write \(|J|\) for ordinary length and set
\[
 M_J=\sum_{\substack{T(\lambda)=0\\\lambda\notin\mathbb R}}
       \min\left(1,\frac{|J|^2}{\operatorname{dist}(\lambda,J)^2}\right).
\]
The direct specialization of the first inequality of (2) there is
\[
                  \int_J b_c\,d\nu\ll \nu(J)(1+M_J).                     \tag{6}
\]
It allows arbitrary multiplicities and uses a real intersection at an end of each gap.

For any collection of gaps of widths at most \(t\), the [summation in C345 v955](Yin_C_G0345_v955.md#charges) gives
\[
                     \sum_J \nu(J) M_J\ll st .                           \tag{7}
\]
Indeed, fix one nonreal root occurrence \(\lambda\) and choose \(\phi\in[0,\pi]\) so that \(2\cos\phi\) is the nearest point of \([-2,2]\) to \(\Re\lambda\).
The angular comparison there with \(W=\pi t\) bounds its summand in \(M_J\) for each \(2\cos\theta\in J\) by a constant times \(\min(1,W^2/|\theta-\phi|^2)\), with value one at equality of the angles.
Only the upper bound \(W\) for the angular lengths of the selected gaps enters that comparison.
Their angular intervals are disjoint, and the integral of the majorant against \(d\theta/\pi\) over the whole semicircle is \(O(t)\) by splitting at distance \(W\).
Summing over occurrences gives (7).

Equations (6) and (7) for gaps of width less than \(t\) prove the first bound of (2), since the cut points have measure zero.
When \(T\) misses \([-2,2]\), the complement of \(E_t\) has measure zero for every allowed \(t\).
If \(T\) meets \([-2,2]\), taking the largest width \(w\) and using all gaps in (7) gives
\[
                              B\ll 1+sw .                                \tag{8}
\]

<a id="long"></a>
## One circle test for all the long gaps

We prove the second inequality of (2) by summing test functions before estimating their derivatives.
For a circle function \(v\) use \(\widehat v(k)=\int e^{-ik\theta}v(e^{i\theta})\,d\omega\) and let \(\Lambda\) have multiplier \(|k|\).
Take a fixed smooth nonnegative function bounded by one, supported in \((1/4,3/4)\) with positive integral.
Rescale it from \((0,1)\) to the angular interval in \((0,\pi)\) for each gap in \(E_t\).
Let \(\psi\) be their sum extended by zero to the rest of the circle.
For the empty sum the bound is immediate.
Otherwise
\[
  0\le\psi\le1,\qquad \int\psi\,d\omega\asymp L_t,\qquad
  \|\psi''\|_\infty\ll t^{-2},\qquad \|\Lambda\psi\|_\infty\ll t^{-1}.    \tag{9}
\]
The supports are disjoint and every angular length is at least \(\pi t\).
For the last bound we use only the smooth kernel identity in [C917 v140](Yin_C_G0917_v140.md#circle),
\[
 \Lambda\psi(y)=\frac{1}{4\pi}\int_0^\pi
   \frac{2\psi(y)-\psi(y+v)-\psi(y-v)}{\sin^2(v/2)}\,dv .
\]
The numerator is \(O(\min(1,v^2/t^2))\) by the two supremum bounds.
Integration up to \(t\) and from \(t\) to \(\pi\) gives (9) independently of the number of gaps.

For \(0\le r<1\) write \(\mathcal P_r\) for convolution against the Poisson probability density \((1-r^2)/|1-re^{i\theta}|^2\) relative to \(\omega\), and put \(\mathcal P_1\psi=\psi\).
This is the disk normalization of [ABR01, retained author edition, pp. 12–15, (1.15)–(1.16)](../audits/literature/ABR01/readme.md#selected-poisson-attribution).
The geometric series gives the multiplier \(r^{|k|}\), including mass one at frequency zero.
Thus for \(u\ge0\),
\[
 \mathcal P_{e^{-u}}\psi-\psi
       =-\int_0^u \mathcal P_{e^{-v}}\Lambda\psi\,dv,\qquad
 \|\mathcal P_{e^{-u}}\psi-\psi\|_\infty
       \le u\|\Lambda\psi\|_\infty .                                    \tag{10}
\]
Indeed \(\sum_k |k|\,|\widehat\psi(k)|<\infty\) by repeated integration by parts, so the coefficient calculation integrates term by term up to the boundary.
Positivity and mass one give the norm bound.

Write \(g_c=\log|P_c|\).
For each root \(\beta\) of \(P_c\) put \(u_\beta=|\log|\beta||\), \(r_\beta=e^{-u_\beta}\) and \(\phi_\beta=\arg\beta\).
Both \(P_c\) and \(P\) are monic of degree \(2N\) with constant term one, since \(N\ge1\).
On the circle the logarithm of \(|z-\beta|\) is \(\log^+|\beta|+\log|1-r_\beta e^{i(\theta-\phi_\beta)}|\).
At \(k\ne0\) the [single-factor expansion in C917 v130, (5)](Yin_C_G0917_v130.md#linear) gives the coefficient \(-r_\beta^{|k|}e^{-ik\phi_\beta}/(2|k|)\), including the \(L^2\) limit for \(r_\beta=1\).
Pairing with \(\Lambda\psi\) and restoring the constant coefficient of each Poisson probability gives
\[
       2N\int\psi\,d\omega
         =\sum_\beta(\mathcal P_{r_\beta}\psi)(\phi_\beta)
                 +2\int g_c\Lambda\psi\,d\omega .                        \tag{11}
\]
The smooth test has absolutely summable Fourier coefficients even after applying \(\Lambda\).

The product of the root moduli of \(P_c\) is one, so
\[
             \sum_\beta u_\beta=2m(P_c)\le2H_c,\qquad
             \|g_c\|_1=2H_c-m(P_c)\le2H_c.
\]
By (9)–(10) the cost of replacing all Poisson values in (11) by \(\psi(\phi_\beta)\) is \(O(H_c/t)\).
The last integral has the same bound.
Each root \(\lambda\) of \(T\) supplies the two roots of \(z^2-\lambda z+1\).
For real \(-2<\lambda<2\) the upper angle is a cut point and the lower angle is outside the support.
For real \(|\lambda|\ge2\) both directions belong to \(\{0,\pi\}\), including the double lifts at the endpoints.
Thus \(\sum_\beta\psi(\phi_\beta)\le2s\).
Combining this with (9) and (11) proves \(NL_t\ll s+H_c/t\).

<a id="size"></a>
## Absorbing the size of the level

Since \(|c|\ge1\), we have \(b_c\ge\log^-|Q|\) and, almost everywhere,
\[
 \log\max(|Q|,|c|)=\log|Q|+b_c,\qquad
 \log^+|Q+c|\le\log 2+\log\max(|Q|,|c|).
\]
Integrating gives \(I\le B\), \(\log|c|\le\mu+B\) and the last bound of (2).
This use of the normalized local integral allows us to absorb the dependence on \(|c|\).

Suppose first that \(T\) meets \([-2,2]\).
With \(t=w\), the union contains a gap of width \(w\).
Equation (2) gives \(Nw^2\ll sw+H_c\).
Solving for \(w\) recovers the [single-gap estimate (11) of C345 v955](Yin_C_G0345_v955.md#angles), which we combine with (8) to obtain
\[
  w\ll s/N+\sqrt{H_c/N},\qquad
  B\ll 1+s^2/N+(s/\sqrt N)\sqrt{\mu+B+\log 2}.
\]
After including the implied constant, completing a square bounds the last product by \((\mu+B+\log 2)/2+O(s^2/N)\).
This proves the bound for \(B\) and hence (1) in this case.

Suppose now that \(T\) misses \([-2,2]\).
If \(T\) has a real root in \([-12,12]\), use the [whole-interval application in C345 v955](Yin_C_G0345_v955.md#angles) of its [normalized sublevel estimate](Yin_C_G0345_v955.md#sublevel).
On \(J=(-2,2)\) each point lies within \(h=14\) of that real root and \(h/|J|=7/2\).
In that argument the sum defining \(M\) uses \(h\) in place of \(|J|\), so \(M\le s\).
For \(u\ge\log 2\) it bounds the ordinary length of \(\{|Q|\le e^{-u}|c|\}\) in \(J\), divided by \(h\), by \(\mathrm e\exp(-c_0\sqrt{u/(1+M)})\) with absolute \(c_0>0\).
The [arcsine subset bound](Yin_C_G0345_v954.md#sublevel) bounds the \(\nu\)-measure of this set by a constant times the square root of its relative length in \(J\).
The fixed ratio \(h/|J|\) costs only an absolute factor.
Integrating the tail with \(v=\sqrt{u/(1+M)}\) gives \(B\ll1+s\).
Now \(L_1=1\), so (2) gives \(N\ll s+H_c\ll1+\mu+s\).

If \(T\) has no real root in \([-12,12]\), the [two-ray comparison of C345 v954](Yin_C_G0345_v954.md#comparison) gives
\[
        (N-s-2)\log 12\le m(Q')-\log N\le (N-1)\log 3+\mu.
\]
It applies to the present real monic \(Q\) because \(T'=Q'\) and all \(N-s\) real occurrences belong to the two exterior rays.
It counts the copies inherited from each multiple root and one derivative root between consecutive distinct real roots on each ray.
Thus again \(N\ll1+\mu+s\).

In both cases with no intersection in \([-2,2]\), absorb the linear term using \(Cs\le N/2+C^2s^2/(2N)\) for the applicable constant \(C\).
The root product gives \(\log^+|P|\le\mu+2N\log 2\) on the circle, so \(I=\int\log^+|P|\,d\omega-\mu\le2N\log 2\).
This completes (1).

<a id="records"></a>
## The logarithmic integral and the Gram determinant

On a shrinking sequence, [C933 v35, (9) and the norm descent](Yin_C_G0933_v35.md#records) give \(d\to\infty\), irreducibility of \(P\) and degree \(d\) for every positive power of each root on the tail.
All roots are distinct nontorsion units, and \(P\) is reciprocal with \(P(0)=1\).
In the [bounded-span estimate of C904 v333](Yin_C_G0904_v333.md#statement) take the splitting field of \(P\) and the integral numerator \(1\).
Its span is zero, every pole survives and every embedding gives the same function \(1/P\).
Thus the support fraction is one and the averaged positive logarithmic integral there is exactly \(I\).
The [estimate at fixed penalty](Yin_C_G0904_v333.md#scale) gives
\[
                          I\gg G\gg\mu^{-1/3}.                            \tag{12}
\]
In particular \(I\to\infty\).
By (1), eventually \(s\gg\sqrt{NI}\) uniformly in \(c\).

Write \(f=\log|P|\) on the circle.
Use the [majorant of C933 v212, (1)–(2)](Yin_C_G0933_v212.md#statement) with penalty \(R=2\), writing \(h=h_2\) and \(\delta=\int(h-f)\,d\omega\).
Its [record comparison (7)](Yin_C_G0933_v212.md#records) has the same determinant of \(d\) shifts in length \(2d\) and applies by the root and degree properties above.
In our normalization,
\[
 h\ge f,\qquad \|h-f\|_1=\delta,\qquad
 X_2=\frac1d\sum_{k\ne0}|k|\,|\widehat h(k)|^2+2\delta\asymp G.          \tag{13}
\]
The norms in this section use \(\omega\).
In particular \(\widehat h(0)=\mu+\delta\), \(\|h\|_1\le 2I+\mu+\delta\ll I\) and \(\sum_{k\ne0}|k|\,|\widehat h(k)|^2\ll NG\).

To use (4) when \(s\le K\sqrt{NI}\), we first show that \(I=o(N)\).
For each root \(\alpha_j\) of \(P\) put \(w_j=\alpha_j/\max(1,|\alpha_j|)^2\) and \(\rho=e^{-1/d}\).
The [discriminant estimate (3) in C345 v108](Yin_C_G0345_v108.md#phases) holds for any monic irreducible integer polynomial with unit constant coefficient.
Here it gives
\[
         \sum_{k\ge1}\frac{\rho^{2k}}k
                  \left|\sum_j w_j^k\right|^2\ll d(\mu+\log(2d)).
\]
By the same linear-factor expansion as in (11), \(\widehat f(-k)=-\sum_j w_j^k/(2k)\) for \(k>0\).
For \(k\le d\) use \(\rho^{2k}\ge e^{-2}\) and \(1/k^2\le1/k\), and for \(k>d\) use \(|\sum_j w_j^k|\le d\).
Orthogonality in the \(L^2\) expansion gives
\[
 I^2\le\|f-\mu\|_2^2=2\sum_{k\ge1}|\widehat f(-k)|^2
       \ll d(\mu+\log(2d))+d^2\sum_{k>d}k^{-2}\ll N\log(2N).            \tag{14}
\]
The first inequality uses \(\mu\ge0\), so \(\log^-|P|\le|f-\mu|\) almost everywhere.
In particular \(I=o(N)\).

For the sharper estimate we need the square integral of \(h\).
This majorant has a continuous representative by C933 v212.
For clarity, the squared norm equals the sum of the squared Fourier coefficients by taking the means with kernels \(m^{-1}|1+z+\cdots+z^{m-1}|^2\).
These kernels have mass one by orthogonality and mass tending to zero outside every neighborhood of one by the geometric sum.
Uniform continuity gives uniform convergence of the convolutions to \(h\), and the squared norms of the convolutions are the finite sums with weights \((1-|k|/m)_+^2\), increasing to the full sum.
From (12)–(14) we obtain \(G\ll N\) and
\[
   \|h\|_2^2\le(\mu+\delta)^2+\sum_{k\ne0}|k|\,|\widehat h(k)|^2
         \ll G^2+NG\ll NG,\qquad
   I\le\delta+\|h\|_2\ll\sqrt{NG}.                                      \tag{15}
\]
For every integer \(M\ge1\), splitting at frequency \(M\) gives
\[
  \|h\|_2^2\le(2M+1)\|h\|_1^2+
             \frac1M\sum_{k\ne0}|k|\,|\widehat h(k)|^2
        \ll M I^2+NG/M.
\]
Taking \(M=\lceil\sqrt{NG}/I\rceil\), which is comparable to \(\sqrt{NG}/I\) by (15), yields
\[
                       \|h\|_2^2\ll I\sqrt{NG}.                          \tag{16}
\]

<a id="concentration"></a>
## Where the negative logarithmic integral lies

All choices below are uniform in the level.
By the bound \(N\ll1+\mu+s\) when the trace interval is missed, there is an absolute \(\kappa_0>0\) such that eventually \(s\le\kappa_0N\) implies a real intersection in \([-2,2]\).
Assume first that \(s\le\kappa_0N\).
We have \(s>0\) by (1) and (12), and \(B\ge I\to\infty\).

Take an absolute \(C\ge1\) bounding the constants in (8) and the first inequality of (2).
Since \(w\le1\), we have \(B\le C(1+s)\le2Cs\).
Fix \(a=1/(4C)\) and put \(t=aB/s\), so \(0<t\le1/2\).
Eventually
\[
  \int_{[-2,2]\setminus E_t} b_c\,d\nu
       \le C+B/4\le B/2 .
\]
Thus \(E_t\) contains at least one gap, and (2) gives
\[
       t\le L_t\ll\frac{s+(\log 2+\mu+B)/t}{N}\ll\frac{s}{N},
       \qquad r_t\le L_t/t\ll\frac{s^2}{NB}.                           \tag{17}
\]
Choose an absolute \(0<\kappa\le\kappa_0\) small enough that (17) implies \(L_t\le1/8\) for \(s\le\kappa N\).
On this range \(\log|c|\le\mu+B\le2B\) eventually.
Since \(b_c\le\log^-|Q|+\log|c|\),
\[
 \int_{E_t}\log^-|Q|\,d\nu
     \ge B/2-L_t\log|c|\ge B/4 .
\]
This proves (4), including \(B\le4I\).

If \(s>\kappa N\), (15) already gives \(s\gg I\sqrt{N/G}\).
For \(s\le\kappa N\), let \(U_t=\{e^{i\theta}\mid 2\cos\theta\in E_t\}\), so \(\omega(U_t)=L_t\).
If \(\delta\ge I/8\), then \(I\ll G\) by (13) and \(I\sqrt{N/G}\ll\sqrt{NI}\ll s\).
If \(\delta<I/8\), then by (4)
\[
 \int_{U_t}|h|\,d\omega
      \ge \int_{U_t}\log^-|P|\,d\omega-\|h-f\|_1
      \ge I/4-\delta\ge I/8 .
\]
By Cauchy–Schwarz on \(U_t\), followed by (16) and (17), we get
\[
                  I^2\ll L_t\|h\|_2^2\ll (s/N) I\sqrt{NG}.
\]
Division by \(I>0\) proves the first inequality of (3).
The other two follow from (12).

For fixed \(K>0\), the bound \(s\le K\sqrt{NI}\) implies \(s\le\kappa N\) eventually by (14).
Comparison with (3) gives \(I\ll K^2G\), and (12) supplies the reverse comparison up to a constant.
By (17) there are \(O_K(1)\) selected gaps.
Each has width at least \(aB/s\ge (a/K)\sqrt{I/N}\) and at most \(L_t\ll K\sqrt{I/N}\).
At least one carries \(\gg_K I\) by (4).

<a id="example"></a>
## An arc missed by all the levels in the Salem family

The [family in C905 v2](Yin_C_G0905_v2.md#family) has precisely the progression \(n=60j+8\) and quotient \(P_n\) used here.
It gives monic irreducible reciprocal \(P_n\) of degree \(n+2\) with one simple real root \(\beta_n>1\), its inverse and \(n\) simple roots on the unit circle.
The \(\beta_n\) increase to the real root of \(F\) greater than one, so \(m(P_n)=\log\beta_n\) has the claimed positive limit.
Reciprocity expresses \(z^{-N_n}P_n\) as an integral linear combination of \(1\) and \(z^k+z^{-k}\) for \(1\le k\le N_n\).
For \(x=z+z^{-1}\), the terms \(z^k+z^{-k}\) obey the recurrence \(D_{k+1}=xD_k-D_{k-1}\) with \(D_0=2\) and \(D_1=x\).
Each \(D_k\) with \(k\ge1\) is monic integral of degree \(k\), so \(Q_n\) is monic integral of degree \(N_n\).

The [arc in C345 v129](Yin_C_G0345_v129.md#arc) for the positive completion suggests the following test for the quotient here.
For \(z=e^{i\theta}\ne1\),
\[
  |Q_n(2\cos\theta)|=|P_n(z)|
       \le\frac{2|F(z)|}{|z-1|},
\]
since \(|F^*(z)|=|F(z)|\).
At \(\theta=3\pi/4\) we have \(z^3-z=\sqrt2\), so the upper bound equals \((\sqrt2-1)/\sin(3\pi/8)<1\).
Choose a fixed interval \(J\) about this angle with closure in \((0,\pi)\) where the upper bound stays strictly below one.
Then \(Q_n+c\) has no real root in the interval \(V=\{2\cos\theta\mid\theta\in J\}\) for any \(|c|\ge1\).

By the [phase count in C905 v2](Yin_C_G0905_v2.md#phase-grid), the number of roots of \(P_n\) with argument in \(J\) is \(n|J|/(2\pi)+O(1)\).
Here \(|J|\) is the length in radians, and using open endpoints changes the count by at most two.
The upper semicircle maps injectively to the trace interval, so \(Q_n\) has \(k\gg N_n\) distinct roots in \(V\).
Each of the \(k-1\) open intervals between consecutive such roots contains a zero of \(Q_n'\), since \(|Q_n|\) has a positive maximum in its interior.

Use the [multiplicity count in C345 v957](Yin_C_G0345_v957.md#count) on the whole real line.
Write \(s_n\) for the count in (5).
If \(Q_n+c\) has no real roots, then \(s_n=N_n\).
Otherwise mark the \(m-1\) copies of the derivative zero at each real root of multiplicity \(m\) and one derivative zero between every pair of consecutive distinct real roots.
For each such pair the absolute value of \(Q_n+c\) again attains a positive maximum in the interior.
These are \(N_n-s_n-1\) marked copies of roots of \(Q_n'\), leaving exactly \(s_n\) copies unmarked.
Since \(V\) is an interval free of real roots of \(Q_n+c\), it contains no inherited mark and at most one intervening mark.
Consequently \(s_n\ge k-2\), proving (5) uniformly in \(c\).

<a id="limits"></a>
## Limits of the level test

The Salem signature and irreducibility alone allow the linear count in (5).
The positive limiting measure excludes this family from the shrinking hypothesis in (3).
On a shrinking sequence the existence of levels \(|c|\ge1\) with \(s=o(I\sqrt{N/G})\) along a subsequence would contradict (3).
The argument supplies no arithmetic upper bound forcing such a level.
A separate test suggested by (4) is whether for each fixed \(A>0\) one has
\[
   \sup_{\substack{J\subset(0,\pi)\ \text{interval}\\ |J|\le A\sqrt{I/N}}}
       \int_J\log^-|Q(2\cos\theta)|\,\frac{d\theta}{\pi}=o(I).
\]
Such an estimate would imply that \(s(c)/\sqrt{NI}\) tends to infinity uniformly over \(|c|\ge1\).

## Assessment history

### Decision constant-levels

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:24 |
| status | proved |
| reason | I accept (1) through (5) after R3147. Subtracting the logarithm of the level inside the local comparison allows arbitrarily large constant changes. The test on the union of long gaps retains the number of nonreal roots and the majorant controls concentration. R3147 checked the analytic passages of the current C345 v955 directly. Its pre-assessment digest differs from the earlier review and its introduction now includes the integer qualification. The Salem family gives an obstruction to forcing few nonreal roots by its signature alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v8](#statement) | The uniform nonreal counts, angular concentration of the logarithmic loss and the irreducible family with a linear count. |
| argument | [Local estimate](#short) | Normalization and summation for gaps below a given width. |
| argument | [Simultaneous test](#long) | Poisson comparison on the union of the wider gaps. |
| argument | [Absorbing the level](#size) | Bounds for all constant levels of absolute value at least one. |
| argument | [Determinant comparison](#records) | The majorant, positive logarithmic integral of the inverse and the short Gram determinant. |
| argument | [Concentration](#concentration) | Location of a fixed fraction of the negative logarithmic integral when the count is small. |
| argument | [Salem family](#example) | A fixed missed arc and the derivative count for all the allowed levels. |
| argument | [Scope](#limits) | The additional small interval estimate that would force larger counts. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The normalized logarithmic integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen including boundary roots. |
| dependency | [C345 v955](Yin_C_G0345_v955.md#statement) | The local estimate with the normalized level. |
| dependency | [C345 v955](Yin_C_G0345_v955.md#charges) | Summation over selected gaps. |
| dependency | [C917 v140](Yin_C_G0917_v140.md#circle) | Second difference kernel. |
| dependency | [ABR01](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | The Poisson probability in the disk. |
| dependency | [C917 v130](Yin_C_G0917_v130.md#linear) | Fourier coefficients including circle roots. |
| dependency | [C345 v955](Yin_C_G0345_v955.md#angles) | Bounds on the longest gap. |
| dependency | [C345 v955](Yin_C_G0345_v955.md#sublevel) | Application on a whole interval. |
| dependency | [C345 v954](Yin_C_G0345_v954.md#sublevel) | Arcsine measure comparison. |
| dependency | [C345 v954](Yin_C_G0345_v954.md#comparison) | The roots on the two exterior rays. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and power degrees. |
| dependency | [C904 v333](Yin_C_G0904_v333.md#statement) | The bounded span estimate. |
| dependency | [C904 v333](Yin_C_G0904_v333.md#scale) | The comparison at fixed penalty. |
| dependency | [C933 v212](Yin_C_G0933_v212.md#statement) | The least circle majorant. |
| dependency | [C933 v212](Yin_C_G0933_v212.md#records) | Comparison with the determinant of shifts. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | Discriminant bound on reflected powers. |
| dependency | [C905 v2](Yin_C_G0905_v2.md#family) | The signature, progression and limiting measure. |
| dependency | [C905 v2](Yin_C_G0905_v2.md#phase-grid) | The count of arguments in a fixed arc. |
| dependency | [C345 v957](Yin_C_G0345_v957.md#count) | Derivative count with repeated roots. |
| support | [C345 v129](Yin_C_G0345_v129.md#arc) | The previous completion comparison. |
| review | [R3147](../audits/reviews/Yin_R_G3147_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-constant-levels)
