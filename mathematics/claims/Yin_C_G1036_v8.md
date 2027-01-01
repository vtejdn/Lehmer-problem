---
author: Yin
---

# Simultaneous interpolation on short arcs and at the roots of a polynomial of small measure

<a id="origin"></a>
## When can the signed integral have a fixed saving?

On 1 January 2027 UTC I proposed the arc test as a strategy delegate for Sheng Yin and developed this argument on assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S100](../strategies/Yin_S_G0100.md#integral) concerns representatives of prescribed values on a Galois orbit.
The [simultaneous representatives in C1036 v4](Yin_C_G1036_v4.md#statement) approach the constant one after normalization at selected precisions.
Under its span and orbit hypotheses, the [dominance argument in C1036 v5](Yin_C_G1036_v5.md#statement) excludes a fixed saving when the coefficient sum divided by the exponential of the lower bound on the orbit mean logarithm has limit superior at most \(\sqrt{8/3}\).
The [projection and powers in C1036 v6](Yin_C_G1036_v6.md#powers) allow a growing coefficient sum, and the [construction at fixed input](Yin_C_G1036_v6.md#long) allows unrestricted spans.

Here I prescribe the value one at every root in one variable and allow any fixed coefficient bound.
A fixed loss in the integral forces simultaneous exponential smallness on arcs of several possible lengths.
The same coefficients must work on every selected arc.
I give a finite linear test for this requirement and a construction from one disk avoiding the roots after taking a power.

<a id="statement"></a>
## An equivalence on each shrinking sequence and a sufficient condition for large savings

Use natural logarithms and the [Haar probability normalization of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero Laurent polynomial \(F\) put
\[
 m(F)=\int_{\mathbb T}\log|F|\,d\nu,\qquad d\nu=\frac{dt}{2\pi},\quad z=e^{it},\qquad
 \|F\|_1=\sum_k |[X^k]F|.
\]
Write \(D(F)\) for its largest exponent minus its smallest.
Removing a Laurent monomial leaves the integral unchanged.
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m\left(A\prod_j(X-x_j)\right)=\log|A|+\sum_j\log\max(1,|x_j|)
\]
with multiplicities and integrable logarithms at circle zeros.

Fix any sequence of monic [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records) of degrees \(d\to\infty\) with \(\mu=m(P)\to0^+\).
Thus \(\mu\) is the smallest positive total logarithmic measure of a nonzero integer polynomial of degree at most \(d\), strictly below the minimum through degree \(d-1\).
Write
\[
 h=\mu/d,\qquad x_j=e^{s_j+i\theta_j}\quad(1\le j\le d),\qquad
 \tau_N=\sqrt{Nh+\log(2d)/d}.
\]
Angles are taken modulo \(2\pi\) and arc lengths are in radians.

**Simultaneous test.**
For an integer \(N\ge1\) take a finite nonempty family \(\mathcal I\) of closed dyadic arcs with disjoint interiors, obtained by bisecting \([0,2\pi]\) repeatedly and identifying its ends.
In each arc \(I\) of length \(\ell_I\) take \(m_I=\max(2,\lceil16N\ell_I\rceil)\) equally spaced points \(t_{Ia}\) including both ends in its interval representation.
Keep a separate row for each incidence at an endpoint.
Put \(\epsilon_I=e^{-100N\ell_I}\).
Use columns \(0\le k\le N\) to form the two real-linear maps on \(\mathbb R^{N+1}\) given by
\[
 A_{jk}=\tfrac12(x_j^k+x_j^{-k}),\qquad B_{Ia,k}=\cos(kt_{Ia}).
\]
The target of \(A\) is \(\mathbb C^d\) viewed as a real vector space.
For a real-linear functional \(\lambda\) on this space set \((A^*\lambda)_k=\lambda(Ae_k)\) with \(e_k\) the coordinate vector.
For real arrays \(u\) indexed by the sample rows define
\[
 \kappa(P,N,\mathcal I)=
 \inf_{\lambda(\mathbf 1)=1,\ u}
 \left(\|A^*\lambda-B^tu\|_\infty+
                           \sum_{I,a}\epsilon_I|u_{Ia}|\right),             \tag{1}
\]
where \(\mathbf 1\) has every entry one and \(\|\cdot\|_\infty\) is the maximum absolute coordinate.

The following two assertions are equivalent.

1. On an infinite subsequence there are fixed \(C<\infty,\ \delta>0\) and real Laurent polynomials \(F\) with
   \[
        F(x_j)=1\quad(1\le j\le d),\qquad D(F)h\to0,\qquad
                   \|F\|_1\le C,\qquad m(F)\le-\delta .                    \tag{2}
   \]
2. On an infinite subsequence there are integers \(N\to\infty\) with \(Nh\to0\), families \(\mathcal I\) as above and fixed \(c>0,\ L<\infty\) such that at every index of that subsequence
   \[
   \begin{gathered}
     N\sum_{I\in\mathcal I}\ell_I^2\ge c,\qquad
     \sum_{I\in\mathcal I}\ell_I\le L\tau_N,\qquad
     \min_{I\in\mathcal I}N\ell_I\ge c/\tau_N,\\
     \theta_j\in I\quad\Longrightarrow\quad |s_j|>\ell_I
                      \qquad(1\le j\le d,\ I\in\mathcal I),\\
                         \kappa(P,N,\mathcal I)\ge c .
   \end{gathered}                                                         \tag{3}
   \]

The witnesses may vary with the index and the constants may change between assertions.
In passing from (2) to (3) one can take \(N=D(F)\) after discarding finitely many indices.
In the reverse direction one obtains a symmetric Laurent polynomial of span at most \(2N\).
The number of sample rows in (3) is \(O_L(N\tau_N)\) eventually.
Thus excluding (2) for every fixed \(C\) is equivalent to convergence of (1) to zero along every subsequence satisfying the other conditions of (3) with fixed constants.

**A disk after taking a power.**
For a monic polynomial \(R\) write \(R_{[q]}(X)=\prod_{R(y)=0}(X-y^q)\) for positive integers \(q\), keeping repetitions.
For any positive integer \(d\) set
\[
 w(y)=\frac{y}{\max(1,|y|)^2},\qquad
 S_k(R)=\sum_{R(y)=0}w(y)^k,\qquad
 E_d(R)=\sum_{k\ge1}\frac{e^{-2k/d}}{k}|S_k(R)|^2 .
\]
On a subsequence of the records take \(q\ge1\) with \(q\mu\to0\), put \(R=P_{[q]}\) and write \(E=E_d(R)\).
Suppose there are \(\zeta\in\mathbb T\) and \(a\to0\) satisfying
\[
 \min_{R(y)=0}|\zeta-y|\ge8a,\qquad a\ge1/d,\qquad
 \frac{da^2}{q\mu}\to\infty,\qquad
 \frac{da}{q\mu(1+\sqrt E)}\to\infty .                                    \tag{4}
\]
Then there exist real Laurent polynomials with
\[
 \boxed{\quad F(x_j)=1\quad(1\le j\le d),\qquad
 D(F)h\to0,\qquad \|F\|_1\le16+o(1),\qquad m(F)\to-\infty .\quad}           \tag{5}
\]
The [rounding argument below](#rounding) gives the same bound on the normalized coefficient sum and an unbounded saving from the finite weight in the setting of C1036 v6, (1), simultaneously for all positive weights.

In particular, if (2) fails on the fixed sequence, then for every choice \(q\mu\to0\) as above,
\[
 \max_{\zeta\in\mathbb T}\min_{1\le j\le d}|\zeta-x_j^q|
  =O\left(\frac1d+\sqrt{\frac{q\mu}{d}}+
                       q\mu\sqrt{\frac{\log(2d)}d}\right).                 \tag{6}
\]

**Boundary of the analytic conditions.**
There are monic real reciprocal polynomials \(P\) of degrees \(d\to\infty\) with \(\mu=m(P)\to0^+\) and distinct roots whose positive powers remain pairwise distinct at every common exponent.
With the same notation they satisfy (5) and
\[
 \begin{gathered}
 E_d(P)=O(d\log(2d)),\qquad D(F)g^2\to0,\qquad
 \max_{1\le k\le A_0 D(F)}
      \left|d^{-1}\sum_j e^{ik\theta_j}\right|\to0
                       \quad\text{for every fixed }A_0>0,
 \end{gathered}                                                           \tag{7}
\]
where \(g\) is the largest cyclic gap between root arguments.
For suitable powers \(q\) the ratio \(E_d(P_{[q]})/[d(2q\mu+1+\log(2d))]\) tends to infinity.
This violates the arithmetic bound for strict records.

<a id="moments"></a>
## Comparing the quadratic mean with values at the roots

By the [strict record reduction](Yin_C_G0933_v35.md#records), eventually \(P\) is irreducible and reciprocal, its roots are units, and every positive power of a root retains degree \(d\).
In particular \(\sum_j |s_j|=2\mu\) and \(|s_j|\le\mu\).
For each \(k\ge1\) the powered polynomial \(P_{[k]}\) is the monic minimal polynomial of \(x_1^k\) and has measure \(k\mu\).
The [discriminant estimate in C345 v987, (1)](Yin_C_G0345_v987.md#layers) with degree \(d\) and one squarefree layer gives
\[
             E_d(P_{[k]})\le d(2k\mu+1+\log(2d)).                          \tag{8}
\]
The term of frequency one gives \(|S_1(P_{[k]})|\le e^{1/d}\sqrt{E_d(P_{[k]})}\).
Changing \(e^{-k|s_j|+ik\theta_j}\) to \(e^{ik\theta_j}\) costs at most \(k|s_j|\).
Consequently for \(Nh\to0\)
\[
 \max_{1\le k\le 2N}\left|d^{-1}\sum_j e^{ik\theta_j}\right|
                    \ll\tau_N+Nh\ll\tau_N .
\]
This gives a rate for the [phase comparison of C1036 v5](Yin_C_G1036_v5.md#orbit) in this setting.

Let \(H\) be supported in \([-N,N]\) with \(\|H\|_1\le M\) and \(H(x_j)=1\) for all \(j\).
If \(N|s_j|\le1\), then \(|e^{ks_j}-1|\le eN|s_j|\) for each exponent.
For \(N|s_j|>1\) use \(|H(e^{i\theta_j})-1|\le M+1\).
The mean of the squared differences at the phases is therefore \(O_M(Nh)\).
On the circle \(|H-1|^2\) has frequencies through \(2N\) in absolute value and coefficient sum at most \((M+1)^2\).
Comparison of its constant term with that mean proves
\[
             \int |H-1|^2\,d\nu\ll_M\tau_N,\qquad
             \int\log^+|H|\,d\nu\ll_M\sqrt{\tau_N},                       \tag{9}
\]
where the second estimate uses \(\log^+|H|\le |H-1|\).

<a id="radial"></a>
## Smoothing at both sides of the circle

For \(b>0\) use the probability kernel
\[
 \mathcal P_b(t)=\frac{1-e^{-2b}}{|1-e^{-b+it}|^2}
                   =\sum_{k\in\mathbb Z} e^{-b|k|}e^{ikt}
\]
with convolution against \(d\nu\).
We detail the change in smoothing radius in the [polynomial comparison of C926 v21, (12)](Yin_C_G0926_v21.md#poisson) and the [boundary estimate of C345 v933, (6)](Yin_C_G0345_v933.md#sampling).

Let \(p\ne0\) be a polynomial of degree at most \(l\) and \(u(t)=\log|p(e^{it})|\).
Factoring on the circle gives a constant \(m(p)\) and one summand \(\log|1-w(y)e^{-it}|\) for each root \(y\).
Convolution replaces \(w(y)\) by \(e^{-b}w(y)\), by the geometric series for the kernel and the power series for the logarithm.
At \(|w(y)|=1\) pass to radial limits, since for radii at least \(1/2\) the absolute logarithms are bounded by a constant plus the absolute logarithm of angular distance from the singularity.
This also gives, for monic \(R\) and \(u(t)=\log|R(e^{it})|\),
\[
         u_b(t)=(\mathcal P_b*u)(t)
              =m(R)-\Re\sum_{k\ge1}e^{-bk}S_k(R)e^{-ikt}/k .             \tag{10}
\]

For \(0\le r\le b\) the factor comparison gives
\[
        \log|p(e^{-r+it})|\le m(p)+\sum_{p(y)=0}\log|1-e^{-r}w(y)e^{-it}|.
\]
For \(|y|\le1\) this uses \(|z-y|\le|1-\bar y z|\) on the closed disk, and for \(|y|>1\) the factor is exact after extracting \(|y|\).
For \(|v|\le1\) and \(0<\rho\le1\),
\[
        |1-\rho v|^2-\rho|1-v|^2=(1-\rho)(1-\rho|v|^2)\ge0 .
\]
Using \(v=e^{-r}w(y)e^{-it}\) and \(\rho=e^{-(b-r)}\) gives \(\log|1-v|\le\log|1-\rho v|+(b-r)/2\).
The sum with the new multiplier \(e^{-b}\), including \(m(p)\), equals \((\mathcal P_b*u)(t)\).
For \(s>0\) apply the same bound at \(e^{-s+it}\) to \(p^*(z)=z^l\overline{p(1/\bar z)}\).
The boundary moduli agree and \(|p^*(e^{-s+it})|=e^{-ls}|p(e^{s+it})|\).
Thus for \(|s|\le b\) we have
\[
 \log|p(e^{s+it})|
     \le(\mathcal P_b*u)(t)+l\left(\frac{b-|s|}{2}+\max(s,0)\right)
     =(\mathcal P_b*u)(t)+\frac{l(b+s)}2 .                                \tag{11}
\]
For \(p=X^NH\), \(l=2N\) and \(v(t)=\log|H(e^{it})|\), subtract \(Ns\) to obtain
\[
        \log|H(e^{s+it})|\le(\mathcal P_b*v)(t)+Nb
                                      \qquad(|s|\le b).                  \tag{12}
\]
Both comparisons allow a zero at the point of evaluation.

<a id="arcs"></a>
## Selecting arcs from a negative logarithmic integral

Suppose (2) holds and increase \(C\) to at least one.
Set \(N=D(F)\) and
\[
                         H(X)=F(X)F(X^{-1}).
\]
Its support lies in \([-N,N]\) even for an arbitrary translation of the exponents of \(F\).
Reciprocity gives \(H(x_j)=1\), reality gives \(H=|F|^2\) on the circle, and \(\|H\|_1\le C^2\).
Since \(m(H)=2m(F)\le-2\delta\), \(X^N(H-1)\) is a nonzero polynomial with \(d\) distinct zeros, so \(2N\ge d\).

Put \(v_\pm=\max(\pm v,0)\) for \(v=\log|H|\).
For \(0<b\le2\pi\) and angular distance at most \(b\) from zero, \(\mathcal P_b\ge\gamma/b\) with an absolute \(\gamma>0\).
Indeed the numerator is bounded below by a positive constant times \(b\) on this range, and the denominator is at most \(4b^2\).
Choose \(K\) fixed with \(\gamma K/(2\pi)\ge 102+2\log C\).
Select the maximal dyadic arcs satisfying
\[
                    \int_I v_-\,dt\ge K(\ell_I+N\ell_I^2).               \tag{13}
\]
For every qualifying arc use (12) with \(b=\ell_I\), bound \(v_+\le2\log C\) and retain the contribution from \(I\) to the convolution of \(v_-\).
At every point of the closed arc this gives
\[
 \log|H(e^{s+it})|\le2\log C+N\ell_I-\frac{\gamma K}{2\pi}(1+N\ell_I)
          \le-100(1+N\ell_I)\qquad(t\in I,\ |s|\le\ell_I).                \tag{14}
\]
This proves the exclusion of roots in (3).
The full circle cannot qualify on the tail since \(|s_j|\le\mu\).

The maximal arcs have disjoint interiors and each has a parent failing (13).
Hence
\[
                  \int_I v_-\,dt< K(2\ell_I+4N\ell_I^2).
\]
On their union \(|H-1|\ge1-e^{-100}\), so (9) gives \(\sum_I\ell_I\ll_C\tau_N\).
At a point outside the union with \(H\ne0\), continuity on shrinking dyadic intervals gives \(v_-\le K\).
The integral off the union is \(o(1)\) by (9), since \(\min(K,v_-)\ll_K |H-1|\) and circle zeros form a finite set.
Now \(\int v_-\,dt\ge4\pi\delta\), so the parent bounds yield \(N\sum_I\ell_I^2\gg_{C,\delta}1\).
All sums here are over at most countably many intervals, with endpoints of measure zero.
The terms with \(N\ell_I<\eta/\tau_N\) contribute at most \((\eta/\tau_N)\sum_I\ell_I\ll_C\eta\) to the sum of \(N\ell_I^2\).
With a sufficiently small fixed \(\eta>0\), retain the other arcs.
Their positive lower bound on length at each index makes the remaining family finite.
It is nonempty on the tail and satisfies the length requirements in (3).
Also \(m_I\le17N\ell_I\) eventually on this family, giving the asserted row count.

<a id="dual"></a>
## The finite interpolation problem and the converse

For a fixed family the reciprocal of (1) is exactly
\[
 \min_{Ab=\mathbf1}\max\left(\|b\|_1,\,
                \max_{I,a}\frac{|(Bb)_{Ia}|}{\epsilon_I}\right),
                               \qquad b\in\mathbb R^{N+1}.              \tag{15}
\]
Indeed \(b=e_0\) is feasible, and each sublevel set of the objective is closed and bounded since the objective dominates \(\|b\|_1\).
The minimum is attained and is positive since \(Ab=\mathbf1\).
Consider the compact convex set
\[
 \mathcal K=\{(Ab,Bb+y)\mid \|b\|_1\le1,\ |y_{Ia}|\le\epsilon_I\}.
\]
The least \(t>0\) with \((\mathbf1,0)\in t\mathcal K\) equals (15).
At the functional \((\lambda,-u)\) the maximum on \(\mathcal K\) is precisely the expression in (1), by maximizing the two linear forms separately.
Testing membership with \(\lambda(\mathbf1)=1\) gives \(1\le t\kappa\) at the minimum.
For any smaller positive \(t\), strictly separate \((\mathbf1,0)\) from \(t\mathcal K\) by [BV04, seventh printing, Section 2.5.1, pp. 46–49](../audits/literature/BV04/Yin_U001.md#bv04-u001).
This uses only the inspected finite-dimensional separation of a point from a nonempty closed convex set.
The separating functional has \(\lambda(\mathbf1)>0\) since \(0\in\mathcal K\), so rescaling gives \(t\kappa<1\).
Taking the limit proves (15).

The real symmetric \(H\) just constructed has the unique form
\[
                 H(X)=\sum_{k=0}^N b_k(X^k+X^{-k})/2
\]
with \(\|b\|_1=\|H\|_1\).
Its values at the roots and samples are \(Ab\) and \(Bb\).
By (14) the minimum in (15) is at most \(C^2\), completing (3) after reducing its common constant \(c\) if necessary.

Conversely, take witnesses to (3) and use (15) to choose such an \(H\) with \(Ab=\mathbf1\), \(\|b\|_1\le1/c\) and \(|(Bb)_{Ia}|\le\epsilon_I/c\).
For fixed \(I\) write \(m=m_I\) and interpolate \(f(t)=H(e^{it})\), a real function, at its \(m\) sample points by a polynomial in \(t\) of degree below \(m\).
The [Lagrange formula, Nat26, DLMF 1.2.8, Section 3.3(i), (3.3.1)–(3.3.2)](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) is used at the inspected scope of distinct nodes.
Number the nodes from zero.
The denominator of the \(j\)-th basis polynomial has modulus \((\ell_I/(m-1))^{m-1}j!(m-1-j)!\).
Bounding each numerator factor by \(\ell_I\) gives the bound
\[
       \sum_{j=0}^{m-1}\frac{(m-1)^{m-1}}{j!(m-1-j)!}
                \le (2e)^{m-1}
\]
on the sum of the absolute basis values throughout \(I\).
Here \(l!\ge(l/e)^l\) for \(l\ge1\) follows by integrating \(\log x\) from \(1\) to \(l\).

At any further point of the interval subtract from the interpolation error the multiple of the monic node polynomial making the difference zero there.
Applying Rolle's theorem \(m\) times to the resulting function with \(m+1\) zeros shows that the multiplier is \(f^{(m)}(\xi)/m!\) for some \(\xi\) in the interval.
Since \(\sup|f^{(m)}|\le N^m/c\), the absolute error is at most \((N\ell_I)^m/(c\,m!)\), also valid at the nodes.
Consequently
\[
 \sup_{t\in I}|H(e^{it})|\le c^{-1}
          \left(e^{-100N\ell_I}(2e)^{m-1}+(e/16)^m\right)
                    \le e^{-N\ell_I}                                    \tag{16}
\]
eventually, uniformly since \(16N\ell_I\le m\le17N\ell_I\) and \(\min_I N\ell_I\to\infty\).
By (9) and the disjoint interiors,
\[
                 m(H)\le o(1)-\frac{N}{2\pi}\sum_I\ell_I^2
                         \le o(1)-\frac{c}{2\pi}.
\]
Taking \(F=H\) gives (2) on a tail with \(\delta=c/(4\pi)\).
If the convergence of (1) to zero in the statement fails, a further infinite subsequence has (1) bounded below by a fixed positive number.
This justifies both subsequence formulations.

<a id="disk"></a>
## Comparing the polynomial on the circle with its values throughout a disk

For the construction let \(R\) be any monic real polynomial of degree \(d\) with \(R(0)\ne0\) and all its zeros at distance at least \(8a\) from \(\zeta=e^{it_0}\), where \(1/d\le a\le1/100\).
Set
\[
       E=E_d(R),\qquad B_0=1+da+\sqrt E,\qquad
       u(t)=\log|R(e^{it})|,\qquad b=16a .
\]
We prove the bound
\[
 \log\frac{|R(z)|}{|R(v)|}
      \le C_0 B_0\left(1+\log^+\frac{|z-\zeta|}{a}\right)
              \qquad(|z|=1,\ |v-\zeta|\le2a)                             \tag{17}
\]
with absolute \(C_0\), taking \(\log^+0=0\).

For angular distance \(r\in[0,\pi]\) between \(t\) and \(t_0\), (10) gives
\[
 |u_b(t)-u_b(t_0)|\le \sqrt E
   \left(\sum_{k\ge1}\frac{e^{-2(b-1/d)k}}k\min(4,k^2r^2)\right)^{1/2}
 \ll\sqrt E\sqrt{1+\log^+(r/a)} .                                         \tag{18}
\]
Indeed \(b-1/d\ge15a\).
For \(r\le a\) use \(r^2\sum k e^{-30ak}=O(1)\).
For \(r>a\) the terms through \(1/r\) contribute \(O(1)\), those between \(1/r\) and \(1/a\) contribute \(O(1+\log(r/a))\), and the rest are bounded by summing \(4a e^{-30ak}\).
By (11) at \(s=0\) this gives the upper bound in (17) with \(u_b(t_0)\) in place of \(\log|R(v)|\), using \(r\le\pi|z-\zeta|/2\).
Also for \(|v-\zeta|\le4a\), the logarithmic modulus of \(v\) has absolute value at most \(8a\) and its angular distance from \(\zeta\) is \(O(a)\).
The latter follows by projecting \(v\) radially to the circle, moving it by at most \(4a\).
Applying (11) and (18) gives an absolute \(C_1\) such that
\[
              \log|R(v)|\le M=u_b(t_0)+C_1 B_0
                                      \qquad (|v-\zeta|\le4a).             \tag{19}
\]

For each root \(y\) put \(v_y=w(y)e^{-it_0}\) and \(\rho=e^{-b}\).
Then
\[
 |1-v_y|=\frac{|\zeta-y|}{\max(1,|y|)}
             \ge\frac{8a}{1+8a},\qquad
 |1-\rho v_y|\le |1-v_y|+b\ll |1-v_y|.
\]
Using the identity preceding (11) and \(\log x\le x-1\) gives
\[
 \log\frac{|1-\rho v_y|}{|1-v_y|}
 \le \frac{(1-\rho)(1-\rho |v_y|^2)}{2|1-v_y|^2}
 \ll b\,\frac{1-\rho^2|v_y|^2}{|1-\rho v_y|^2}.
\]
The sum of the fractions on the right, with \(b\) omitted, is
\[
 d+2\Re\sum_{k\ge1}\rho^k S_k(R)e^{-ikt_0}
       \le d+2\sqrt E\left(\sum_{k\ge1} k e^{-2(b-1/d)k}\right)^{1/2}
       \ll d+\sqrt E/a .
\]
It follows from the factorization used for (10) that
\(u_b(t_0)-\log|R(\zeta)|\ll da+\sqrt E\).

The function \(M-\log|R|\) is nonnegative on the disk of radius \(4a\) by (19) and has value \(O(B_0)\) at its center.
On every subdisk its area average equals its value at the subdisk center, by the [centered formula of Hay59, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) with zero interior contribution and integration in the radius.
For \(|v-\zeta|\le2a\) the disk of radius \(2a\) about \(v\) lies in the disk of radius \(4a\) about \(\zeta\).
Nonnegativity and the ratio of the two disk areas give \(M-\log|R(v)|\le4(M-\log|R(\zeta)|)\).
This gives the required lower bound throughout the smaller disk and proves (17).

<a id="kernel"></a>
## Approximating a function equal to one on a short arc by a multiple of \(R\)

Suppose along a sequence of the preceding real polynomials that \(a\to0\) and integers \(J\ge1\) satisfy
\[
                            B_0+1/a=o(J).                                  \tag{20}
\]
We construct a real Laurent polynomial \(V\) supported in \([-C_2J/a,C_2J/a]\) for an absolute \(C_2\), with
\[
 \begin{gathered}
     V(y)=1\quad(R(y)=0),\qquad \|V\|_1\le16+o(1),\\
     |V(e^{it})|\le e^{-c_2J}\quad (|t-t_0|_{2\pi}\le a/16),\qquad
     m(V)\le O(1)-c_3aJ .
 \end{gathered}                                                           \tag{21}
\]
Here and below the positive constants \(c_i\) are absolute, and \(|\cdot|_{2\pi}\) is distance to \(2\pi\mathbb Z\).

Let \(p=\lceil1000/a\rceil\), \(D_p(Z)=p^{-1}\sum_{l=0}^{p-1}Z^l\) and use the Laurent polynomial
\[
 K(Z)=Z_0^{-1}(D_p(Z)D_p(Z^{-1}))^J,\qquad
 Z_0=\int |D_p|^{2J}\,d\nu .
\]
On the circle \(D_p(Z)D_p(Z^{-1})\) is the Fejér kernel of index \(p-1\) divided by \(p\), in the [convention of DTU17, arXiv v3, Section 2.1, p. 15](../audits/literature/DTU17/readme.md#edition).
Only that formula is used from the source.
The coefficients of \(D_p^J\) sum to one and occupy at most \(Jp\) positions.
By orthogonality and Cauchy–Schwarz, \(Z_0\ge1/(Jp)\).
Thus \(K\) is nonnegative on the circle, has integral one and satisfies
\[
                 K(z/y)\le Jp\min\left(1,\frac{2}{p|z-y|}\right)^{2J}
                              \qquad(|z|=|y|=1),                          \tag{22}
\]
using the bound one inside the minimum when \(z=y\).

For \(\psi_b(t)=(1-|t|_{2\pi}/b)_+\) with \(0<b<1\) take
\[
                  \phi(e^{it})=2\psi_{a/4}(t-t_0)-\psi_{a/8}(t-t_0).
\]
This function takes values in \([0,1]\), equals one for \(|t-t_0|_{2\pi}\le a/8\) and vanishes for \(|t-t_0|_{2\pi}\ge a/4\).
The [centered tent of C345 v108](Yin_C_G0345_v108.md#phases) has nonnegative Fourier coefficients.
Indeed for \(f=\mathbf1_{[-b/2,b/2]}\) we have \(\psi_b=(f*f)/\int f\,d\nu\).
For any finite set of frequencies, projection onto the corresponding orthogonal exponentials gives \(\sum_k|\widehat f(k)|^2\le\int |f|^2\,d\nu=\int f\,d\nu\) on that set.
Since \(\widehat f(k)\) is real, the corresponding sum of Fourier coefficients of \(\psi_b\) is at most one.
Translation preserves the absolute values, so \(\|\phi*K\|_1\le3\), since each Fourier coefficient of \(K\) has modulus at most one and \(K\) has finite support in frequency.

For \(y\) on the support of \(\phi\), let \(T_y(z)\) be the Taylor polynomial through degree \(J-1\) of \(1/R\) at \(y\).
The coefficients vary continuously there.
Set
\[
              U(z)=R(z)\int_{\operatorname{supp}\phi}
                             \phi(y) K(z/y)T_y(z)\,d\nu(y).
\]
This is a Laurent polynomial divisible by \(R\), since the integral evaluates the finitely many coefficients of the product after \(R\) is factored out.
We claim
\[
                   \sup_{|z|=1}|U(z)-(\phi*K)(z)|\le e^{-c_4J}.          \tag{23}
\]
The circle of radius \(a/2\) about \(y\) lies in \(|v-\zeta|\le2a\).
Write \(M_y=\max_{|v-y|=a/2}|1/R(v)|\).
The coefficient of order \(l\) in the Taylor series has modulus at most \(M_y(2/a)^l\).
Indeed the geometric expansions of the reciprocal linear factors converge absolutely there and averaging the series against the \(l\)-th exponential isolates that coefficient times \((a/2)^l\).

For \(|z-y|\le a/4\), the tail after multiplication by \(R(z)\) is bounded by \(2|R(z)|M_y2^{-J}\le2e^{O(B_0)}2^{-J}\) by (17).
The integral of \(K\) over this part is at most one.
On the rest put \(r=|z-y|/a\ge1/4\).
Since \(|z-\zeta|/a\le r+1/4\), (17) and the coefficient bound give
\[
   |R(z)T_y(z)|\le J e^{C_5 B_0}\max(1,r)^{C_5 B_0}\max(1,2r)^J .
\]
By (22) the kernel contributes at most \(Jp(2/(1000r))^{2J}\).
On \(1/4\le r\le1\) the product of the last exponential factor in the Taylor bound and the kernel power is at most \((2(8/1000)^2)^J\).
For \(r\ge1\), use \(C_5B_0\le J\) eventually to bound the combined powers of \(r,2r,2/(1000r)\) by \((2(2/1000)^2)^J\).
The term from subtracting one satisfies the kernel bound alone.
Since \(p=O(J)\) and \(B_0=o(J)\), these estimates prove (23).

The supports of \(U\) and \(\phi*K\) are contained in
\([-J(p-1),J(p-1)+d+J-1]\).
Here \(d=o(J/a)\) by (20), and \(J/a=O(J^2)\).
Each Fourier coefficient of their difference has modulus at most the right hand side of (23).
Consequently \(\|U-\phi*K\|_1=o(1)\).
On the smaller arc \(|t-t_0|_{2\pi}\le a/16\), every point \(y\) with \(\phi(y)\ne1\) satisfies \(|e^{it}-y|\ge a/(8\pi)\).
Integrating \(1-\phi\) against the kernel gives
\[
          0\le 1-(\phi*K)(e^{it})\le Jp(16\pi/1000)^{2J}.
\]
Thus \(G=1-U\) has coefficient sum at most \(4+o(1)\), is exponentially small in \(J\) on this arc and equals one at the nonzero roots of \(R\).
Set \(V(z)=G(z)\overline{G(\bar z)}\).
Conjugating all coefficients interchanges the two factors, so the coefficients of \(V\) are real.
Both factors equal one at every root of \(R\) since the root set is closed under conjugation.
The second factor is bounded on the circle by \(4+o(1)\), so the exponential estimate survives with a smaller absolute constant.
The coefficient sum is at most \((4+o(1))^2\) by multiplication.
Integrating the logarithm on the smaller arc and its complement proves (21).

<a id="rounding"></a>
## Returning to the original roots and to integral representatives

For (4) take \(R=P_{[q]}\).
We may choose integers \(J\) satisfying (20) and \(J=o(da/(q\mu))\).
Indeed the ratio of \(B_0+1/a\) to \(da/(q\mu)\) is
\[
             \frac{q\mu(1+\sqrt E)}{da}+q\mu+\frac{q\mu}{da^2}=o(1),
\]
so the geometric mean of the two scales rounded up suffices.
Put \(F(X)=V(X^q)\).
The coefficient sum is unchanged, and the substitution preserves the circle integral by periodicity.
Each original root maps to a root of \(R\).
The exponents of \(F\) have absolute value \(O(qJ/a)\), so \(D(F)h=o(1)\).
Since \(aJ\to\infty\), this proves (5).

For (6), if the ratio to the indicated upper bound is unbounded, take a subsequence where it tends to infinity.
By (8), \(\sqrt E\ll\sqrt{d\log(2d)}\) there.
One eighth of the maximal distance therefore dominates \(1/d,\sqrt{q\mu/d}\) and \(q\mu(1+\sqrt E)/d\) by factors tending to infinity.
We can decrease this radius to tend to zero while retaining all three dominations, for instance by taking its minimum with the square root of the right hand scale in (6).
A maximizing point and the resulting radius satisfy (4), contradicting the exclusion of (2) by (5).

To apply [C1036 v6, (1)](Yin_C_G1036_v6.md#statement), use any Galois orbit \(\mathcal O\) of pairs of roots of the same record, with \(m_0\le d\) second coordinates over each first coordinate and \(n_0=dm_0\).
Take any nonempty finite set of primes of squarefree reduction and the places specified in [C1036 v4](Yin_C_G1036_v4.md#statement).
For a subset \(T\) write
\[
 W_s(T)=\frac{s}{n_0}\sum_{p\in T}|J_p|\log p,\qquad
 J_p=\{(x,y)\in\mathcal O\mid \bar y=\bar x^p\}
\]
at the chosen places.
Use the real Laurent polynomial \(F(X)\) above as a polynomial in the first variable alone.
It equals one everywhere on the orbit.
Take the union of its support in \(\mathbb Z^2\) with \(\{0,\ldots,d-1\}\times\{0,\ldots,m_0-1\}\).
The [rounding in the evaluation kernel](Yin_C_G1036_v6.md#approximation) at tolerance \(e^{-c_2J}\) gives arbitrarily large common precisions \(s\) divisible by \(n_0\) and integral Laurent polynomials \(F_T\) retaining all the exact values and valuation requirements there.
For every \(W_s(T)>0\) simultaneously,
\[
           \|e^{-W_s(T)}F_T-F\|_1\le e^{-c_2J}.
\]
The two spans have sum \(O(d+qJ/a)\), hence their sum times \(h\) tends to zero.
The normalized coefficient sums are at most \(16+o(1)\).
On the inverse image under \(X\mapsto X^q\) of the smaller arc in (21), the normalized modulus is at most \(2e^{-c_2J}\) for every \(Y\in\mathbb T\).
That inverse image has probability \(a/(16\pi)\).
With the integrability and product probability measure of C1036 v6 this yields
\[
                m(F_T)-W_s(T)\le O(1)-c_6 aJ\longrightarrow-\infty
\]
uniformly over the positive weights when present.
The common precision may depend on all the data.

<a id="example"></a>
## Many small gaps with vanishing phase errors

We construct (7) first with repeated values after taking a power.
Let \(n\) tend to infinity through even integers, \(a=n^{-1/2}\), \(\mu=(\log n)^{-2}\) and \(q=n^2\).
Take a monic polynomial \(R\) of degree \(n\) with the two roots \(-e^{\pm\mu}\) and \(n-2\) circle roots in conjugate pairs.
For each pair choose its positive argument independently and uniformly in \([10a,\pi]\).
With probability one the sampled angles lie in the interior and all roots are distinct.
Their distances from \(\zeta=1\) are at least \(8a\) eventually, since \(2\sin(5a)/a\to10\) and the two real roots are negative.

We can make the choices so that
\[
        E_n(R)\ll n\log(2n),\qquad
        \max_{1\le k\le n^2}
         \left|\sum_{R(y)=0}(y/|y|)^k\right|\ll n^{7/8}.                 \tag{24}
\]
Indeed at frequency \(k\ge1\) each random pair contributes \(2\cos(k\theta)\) to both sums of powers before taking their moduli.
Its expectation has modulus \(2|\sin(10ka)|/[k(\pi-10a)]\ll a\).
The deterministic pair contributes at most two in absolute value.
Independence gives \(\mathbb E|S_k(R)|^2\ll n+n^2a^2\ll n\) for every \(k\).
Summation against \(e^{-2k/n}/k\) gives the energy bound in expectation, so a sufficiently large constant in the first bound of (24) gives probability at least \(3/4\).
The eighth moment of each sum of centered random contributions is \(O(n^4)\).
In the expansion a term with any index occurring just once has zero expectation, leaving at most four distinct indices and bounded summands.
The probability that the absolute centered sum exceeds \(n^{7/8}\) at some \(1\le k\le n^2\) is at most \(O(n^2n^4/n^7)=O(1/n)\).
The means are \(O(na+1)\), proving simultaneous existence in (24).

Apply (20)–(21) with degree parameter \(n\) and \(J=\lceil\sqrt n\log n\rceil\).
Indeed \(1+na+\sqrt{E_n(R)}+1/a=O(\sqrt{n\log(2n)})=o(J)\).
Write
\[
       P_0(X)=R(X^q),\qquad F_0(X)=V(X^q),\qquad d=nq .
\]
Then \(P_0\) is monic, real and reciprocal, and \(m(P_0)=m(R)=\mu\).
Its roots are distinct since the roots of \(R\) are distinct and nonzero.
The exponents of \(F_0\) have absolute value \(O(qn\log n)\), so their span times \(\mu/d\) is \(O(1/\log n)\).
The polynomial \(F_0\) equals one at the roots of \(P_0\) and satisfies the coefficient and integral conclusions of (5).
It retains the exponential estimate on a set of probability \(a/(16\pi)\).

The \(q\) roots over any one \(y\) have equally spaced arguments, so the largest angular gap is at most \(2\pi/q\).
Thus \(D(F_0)\) times the square of that gap is \(O(n\log n/q)=o(1)\).
The phase sums and the sums \(S_k(P_0)\) vanish unless \(q\mid k\).
At \(k=q l\) they are \(q\) times the corresponding sums at \(l\) for \(R\), since \(w(x)^q=w(x^q)\).
It follows that
\[
 E_d(P_0)=qE_n(R)\ll d\log(2d),\qquad
 \max_{1\le k\le qn^2}\left|d^{-1}\sum_{P_0(x)=0}(x/|x|)^k\right|
                                                        \ll n^{-1/8}.    \tag{25}
\]
The frequency range includes every fixed multiple of \(qn\log n\) eventually.

<a id="powers"></a>
## A violation of the discriminant estimate that persists under perturbation

The list of \(q\)-th powers for \(P_0\) contains each root of \(R\) exactly \(q\) times.
Consequently \(E_d((P_0)_{[q]})=q^2E_d(R)\).
We show \(E_d(R)\gg n\) even though \(d=nq\) is much larger than \(n\).

Write \(r=n-2\) and \(U_k\) for the sum of the \(k\)-th powers of the \(r\) circle roots of \(R\).
Use the nonnegative [Fejér kernel of index \(4n-1\)](../audits/literature/DTU17/readme.md#edition), given by \((4n)^{-1}|\sum_{j=0}^{4n-1}e^{ijt}|^2\).
Summing at all ordered angular differences and retaining the diagonal gives
\[
            r^2+2\sum_{k=1}^{4n-1}(1-k/(4n))|U_k|^2\ge 4nr .
\]
Thus \(\sum_{1\le k<4n}|U_k|^2\gg n^2\).
The two remaining roots change each sum by at most two after folding, so \(|S_k(R)|^2\ge |U_k|^2/2-4\).
On this range \(e^{-2k/d}/k\gg1/n\), proving the lower bound.
It follows that
\[
 E_d((P_0)_{[q]})\gg q^2 n,\qquad
       d(2q\mu+1+\log(2d))=o(q^2 n).                                    \tag{26}
\]

For each fixed \(n\) we now perturb the arguments and preserve all moduli.
Since \(q\) is even and the two real roots of \(R\) are negative, all roots of \(P_0\) are nonreal.
The circle roots occur in conjugate pairs and the other roots in quadruples
\(\{r_0 e^{\pm it},r_0^{-1}e^{\pm it}\}\) with \(r_0>1\).
Vary the positive angle of each pair or quadruple independently in an arbitrarily small open interval.
One can choose each angle in turn to avoid all rational multiples of \(2\pi\) among differences of arguments of distinct roots of the same modulus.
Within a pair of the same modulus the difference is twice the angle up to sign, and comparison with earlier angles removes only countably many further values.
Thus no quotient of distinct roots is a root of unity.
The resulting monic polynomial \(P\) is real and reciprocal with the same positive measure, and every common positive power has distinct values.

At fixed \(n\) each energy in (25) and (26) is continuous in the arguments, including at the initial repetitions of powered values, by the summable majorant \(d^2e^{-2k/d}/k\).
The finite phase bounds in (25) persist with enlarged absolute constants under sufficiently small perturbations.
Moving each argument by less than \(1/q\) also keeps the largest angular gap at most \((2\pi+2)/q\), since shortening an empty arc by \(1/q\) at each end gives an initially empty arc whenever its length remains positive.
We can therefore preserve the upper bounds in (25) and the lower bound in (26) up to absolute factors.

For the perturbed roots \(x_j\) use the [same finite interpolation formula on distinct complex nodes](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) to put
\[
          F(X)=F_0(X)+
                \sum_j(1-F_0(x_j))\prod_{i\ne j}\frac{X-x_i}{x_j-x_i}.
\]
The correction is real by conjugation and has degree below \(d\).
Its coefficient sum tends to zero as the perturbation tends to zero for fixed \(n\), since the initial nodes are distinct and every initial residual vanishes.
Choose the perturbation small enough also to make this sum at most \(e^{-c_2J}\).
This is compatible with avoiding the countably many forbidden differences in any sufficiently small open intervals.
Then \(F=1\) at the perturbed roots and its absolute exponents are still \(O(qn\log n)\).
The bound \(2e^{-c_2J}\) holds on the same set of probability \(a/(16\pi)\), so \(m(F)\to-\infty\) since \(aJ\to\infty\) and \(\|F\|_1\le16+o(1)\).
This proves (5) and (7) for the real example and preserves the violation of (8) at power \(q\).

<a id="limits"></a>
## What remains for integer records

The example shows the insufficiency of vanishing phase errors, the original energy bound of order \(d\log(2d)\) and a negligible value of \(D(F)g^2\), even with distinct values at every common power.
For an actual shrinking record (8) holds at all powers.
It remains open here whether that family of inequalities forces (1) to tend to zero under the arc and radial conditions in (3), and whether disks satisfying (4) can occur on such records.
The integral saving after rounding is measured from the finite weight, which may grow with the selected precision.
The argument supplies no absolute estimate for a prescribed simple pole and leaves the unrestricted Mahler measure problem open.

## Assessment history

### Decision simultaneous-interpolation-on-short-arcs

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:57 |
| status | proved |
| reason | I accept (2) through (7) after R3406 and R3410. Separation for the two real linear maps uses one vector of coefficients on all selected arcs. The size of the selected arcs and their radial exclusion come from the logarithmic integral and the values at the roots together. At a disk missing the powered roots the local inverse permits a divergent saving and the same rounding keeps the orbit values exactly. The example fails the required energy bound at a varying power. The equivalence alone supplies no family of disks or saving on actual integer records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v8](#statement) | An equivalent finite test on each shrinking sequence, a sufficient disk condition, simultaneous rounding and a real example outside the powered energy bound. |
| argument | [Moments](#moments) | Energy and mean square comparison. |
| argument | [Smoothing](#radial) | Comparison at two radii. |
| argument | [Selection](#arcs) | Total arc sizes and exclusion of nearby roots. |
| argument | [Duality](#dual) | Simultaneous separation and the converse. |
| argument | [Disk](#disk) | Effect of a missing disk. |
| argument | [Inverse](#kernel) | Approximation by a multiple of the powered polynomial. |
| argument | [Representatives](#rounding) | Exact values and coefficient sums. |
| argument | [Real example](#example) | Many small gaps. |
| argument | [Powers](#powers) | Violation after perturbation. |
| argument | [Scope](#limits) | Unresolved integer case. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C345 v987](Yin_C_G0345_v987.md#layers) | Energy estimate. |
| dependency | [C1036 v5](Yin_C_G1036_v5.md#orbit) | Orbit comparison. |
| dependency | [C926 v21](Yin_C_G0926_v21.md#poisson) | Poisson smoothing. |
| dependency | [C345 v933](Yin_C_G0345_v933.md#sampling) | Boundary estimate. |
| dependency | [BV04](../audits/literature/BV04/Yin_U001.md#bv04-u001) | Strict separation. |
| dependency | [../audits/literature/Nat26/readme.md](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Distinct node interpolation. |
| dependency | [../audits/literature/DTU17/readme.md](../audits/literature/DTU17/readme.md#edition) | Fejer kernel convention. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | Tent coefficients. |
| dependency | [C1036 v4](Yin_C_G1036_v4.md#statement) | Common exact values. |
| dependency | [C1036 v6](Yin_C_G1036_v6.md#statement) | Positive weights for the rounding conclusion. |
| dependency | [C1036 v6](Yin_C_G1036_v6.md#approximation) | Integral approximation in the kernel. |
| support | [C1036 v5](Yin_C_G1036_v5.md#statement) | Previous coefficient threshold. |
| support | [C1036 v6](Yin_C_G1036_v6.md#powers) | Earlier varying coefficient sums. |
| review | [R3406](../audits/reviews/Yin_R_G3406_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3410](../audits/reviews/Yin_R_G3410_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simultaneous-interpolation-on-short-arcs)
