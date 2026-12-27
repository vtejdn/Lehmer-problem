---
author: Yin
---

# Permuting the coefficients of a cyclotomic product and the cost of the new order on the circle

<a id="origin"></a>
## The construction question

I proposed this construction as a strategy delegate for Sheng Yin on 27 December 2026 UTC and developed the following argument in the proof assignment beginning at 2026-12-27T19:20 UTC.
It concerns the [mixed integer changes in S36](../strategies/Yin_S_G0036.md#mixed) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [single direction in C941 v2](Yin_C_G0941_v2.md#direction) has a positive gap.
The [matrix realization at equality in C942 v1](Yin_C_G0942_v1.md#statement) allows every monic reciprocal integer polynomial of positive even degree with constant term one after the indicated power substitution.
Here a product with many factors determines all the coefficients simultaneously.
Permuting them preserves the multiset of values on a full grid.
We test the resulting polynomial by the second differences of the logarithms in their new circular order.

<a id="statement"></a>
## Positive measures and a necessary estimate for the offsets

Write \(e(x)=\exp(2\pi i x)\) and give \(\mathbb T=\mathbb R/\mathbb Z\) and its powers Haar probability.
Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 L_F(x)=\log|F(e(x))|,\qquad
 m(F)=\int_{\mathbb T} L_F(x)\,dx
     =\log|\operatorname{lc} F|+\sum_{F(\alpha)=0}\log^+|\alpha|
\]
for a nonzero polynomial \(F\), with natural logarithms and roots counted with multiplicity.
Let \(\ell(F)\) denote the sum of the absolute values of its coefficients, and use \(\log^+ r=\max(0,\log r)\) for \(r>0\), with \(\log^+0=0\).

For a sufficiently large integer \(k\) put
\[
 h=2^k-1,\qquad M=h^4,\qquad A=2k+1,\qquad
 \beta=\frac{A}{h+1}.
\]
Take any prime \(h^{12}<N<h^{24}\) and distinct integers \(1\le t_1<\cdots<t_h\le h^2\).
Such primes exist by the [prime interval estimate in C219 v9](Yin_C_G0219_v9.md#selection) with \(Y=h^{12}\).
Set
\[
 \begin{aligned}
 b_i&=M+t_i,\qquad D=\sum_{i=1}^h b_i,\qquad a=N-D,\qquad
 q=\lfloor N\beta/M\rfloor,\\
 B(z)&=\prod_{i=1}^h(1-z^{b_i}),\qquad
 X(z)=(1-z^a)B(z)=\sum_{j=0}^N x_jz^j,\\
 P_q(z)&=1+z^N+\sum_{j=1}^{N-1}x_j z^{[qj]_N}.
 \end{aligned}                                                       \tag{1}
\]
Here \([j]_N\) is the least nonnegative residue of \(j\) modulo \(N\).
Write
\[
 \Delta_y^2 g(v)=g(v+y)+g(v-y)-2g(v),\qquad
 f(v)=\log|1-e(v)|,\qquad K_\beta=\Delta_\beta^2 f .
\]
For the set \(T=\{t_1,\ldots,t_h\}\) define
\[
 S_T(u,x)=\sum_{t\in T}K_\beta(u+tx),\qquad
 \mathcal E_\beta(T)=\int_{\mathbb T^2}|S_T(u,x)|\,du\,dx .
\]

**Proposition.**
The polynomial \(P_q\) is monic reciprocal in \(\mathbb Z[z]\) of degree \(N\), with \(P_q(0)=1\), \(P_q(1)=0\) and \(P_q(\zeta)=X(\zeta^q)\) for every \(\zeta^N=1\).
Its interior coefficients occupy \(h\) separated groups of alternating signs.
The [centered expression](#groups) for \((1+z^{N+2})P_q\) has at least \((h-1)/2\) nonzero entries of each sign and preserves \(m(P_q)\).
Uniformly in all allowed choices,
\[
       \boxed{\quad m(P_q)>0,\qquad \mathcal E_\beta(T)\ll 1+m(P_q).\quad} \tag{2}
\]
For every allowed \(T\), the [number of solutions with four distinct offsets](#offsets) gives the quantitative lower bound (15).
The following two consequences concern the whole polynomial.

* For any fixed \(C\ge1\), if \(T\) lies in an arithmetic progression of at most \(Ch\) integer positions, then \(m(P_q)\gg_C\log k\) for all sufficiently large \(k\) depending on \(C\).
* Take any \(2h\) distinct integers in \([1,h^2]\) and partition them into \(h\) disjoint pairs.
  Choose one element uniformly from each pair, independently between pairs, and sort the chosen offsets.
  For absolute \(c,C_1>0\),
  \[
                 \Pr\{m(P_q)\ge c\sqrt{k}\}\ge 1-C_1\beta .           \tag{3}
  \]

<a id="groups"></a>
## Signs and the initial coefficients

We have \(D<N/2\), \(1\le q<N\) and \(1\le a,b_i<N\).
The \(h+1\) binomials make \(X\) monic reciprocal with constant term one and \(m(X)=0\).
Multiplication by \(q\) permutes the nonzero residues and commutes with negation, so \(P_q\) is reciprocal with the stated degree and endpoint coefficients.
At \(\zeta^N=1\) we have \(\zeta^{[qj]_N}=\zeta^{qj}\) and \(\zeta^{qN}=1\), giving the grid identity and \(P_q(1)=X(1)=0\).
Since \(P_q(z)=z^N P_q(1/z)\), differentiation gives \(2P_q'(1)=NP_q(1)=0\).

For a subset \(I\) of size \(j\ge1\) let \(b_I=\sum_{i\in I} b_i\).
The terms of \(X\) away from the endpoints come in pairs of exponents \(b_I,N-b_I\), each with sign \((-1)^j\), by taking complements in the part multiplied by \(-z^a\).
We have
\[
 \left|\frac{qb_I}{N}-j\beta\right|
 \le \frac{D}{N}+\frac{\beta}{M}\sum_{i=1}^h t_i
 \ll \frac{k}{h^2}=o(1/h).
\]
Since \(A\) is odd, the centers \(j\beta\bmod 1\) for \(1\le j\le h\) run through \(r/(h+1)\), \(1\le r\le h\).
The residue \(r=[Aj]_{h+1}\) has the parity of \(j\), as does \(h+1-r\).
Thus the exponents divided by \(N\) lie in disjoint intervals about these centers, with common sign \((-1)^r\) at each center, including all collisions.
Each interval is occupied and \(\ell(P_q)=2^{h+1}\).

Put \(n=N+1\) and \(R=(1+z^{N+2})P_q\).
The two copies have disjoint supports and \(m(R)=m(P_q)\).
By [the reciprocal identity in C941 v2](Yin_C_G0941_v2.md#mixed),
\[
 R=(1-z^n)^2+\sum_{r=1}^{n-1}c_r z^{n-r}(1-z^r)^2,\qquad
 c_r=[z^{n-r}]P_q .
\]
Indeed the two sides agree away from the center by reciprocity and the coefficient choices, and both vanish at one.
The groups give the asserted number of entries of each sign.

For comparison with [C917 v240, (1)](Yin_C_G0917_v240.md#statement), take any integer \(L\ge1\), put \(V=\sum_{j<L}[z^j]P_q\,z^j\) and let \(s\) count its occupied positions.
Then
\[
                \log\ell(V)+\frac{\|L_{P_q}\|_1}{1+N/L}\ll s .       \tag{4}
\]
To see this, fix a cardinality \(j\) and consider the terms at \([qb_I]_N\).
The error bound for \(qb_I/N\) is smaller than the distance from \(j\beta\) to the nearest integer.
Thus all these fractions have the same integer part, and the residues are ordered by \(\sum_{i\in I} t_i\).
For \(I=\{i_1<\cdots<i_j\}\), decreasing one index at a time to reach \(\{1,\ldots,j\}\) gives \(\sum_\nu(i_\nu-\nu)\) strict decreases.
If the term occurs in \(V\), this sum is at most \(s-1\).
The nondecreasing list of differences determines \(I\) and gives a partition of that sum after zeros are discarded.
There are at most \(2^{s-1}\) such lists since the number of partitions of each positive integer \(d\) is at most the \(2^{d-1}\) ordered compositions.
For the reflected terms, increasing the original indices decreases the exponent.
The same count applies to the reversed index list \((h+1-i_{j+1-\nu})_{\nu=1}^j\).
Within an occupied group the center fixes the cardinality separately for each of the two orientations.
Hence each group contributes at most twice the bound for one cardinality.
Thus \(\ell(V)\le 2+2s\,2^{s-1}\).
Also \(\|L_{P_q}\|_1\le2\log\ell(P_q)\) since \(m(P_q)\ge0\).
For \(L\le N\), every group with \(r+1\le (h+1)L/N\) lies entirely in the prefix for large \(k\).
Together with the constant term this gives \(h\min(1,L/N)\ll s\) for all \(L\).
This proves (4) without using smallness of the measure.

<a id="characters"></a>
## Recovering the exponents on the prime grid

Let \(\zeta=e(1/N)\) and \(G=(\mathbb Z/N\mathbb Z)^\times/\{\pm1\}\).
Write \(g(v)=\log|1-\zeta^v|\) on \(G\), using the same notation on representatives.
We need the implication
\[
           \sum_{v\in G}c_v g(vw)=0\quad(w\in G)
                       \quad\Longrightarrow\quad c_v=0\quad(v\in G).    \tag{5}
\]
This uses a multiplicative Fourier transform, as in [C901 v23](Yin_C_G0901_v23.md#finite).
The [cyclicity of the unit group](../audits/literature/Con26c/Yin_U001.md#con26c-u001) applies to the odd prime \(N\).
The characters of \(G\) are the even characters modulo \(N\).
Multiplying the equations by \(\chi(w)\) and summing over \(w\) gives
\[
   \left(\sum_{v\in G}c_v\overline{\chi(v)}\right)
   \left(\sum_{w\in G}\chi(w)g(w)\right)=0
\]
by changing variables from \(w\) to \(vw\) in each term.
Thus by finite Fourier inversion it suffices to prove
\[
                        \sum_{v=1}^{N-1}\chi(v)g(v)\ne0
\]
for each such character, since the full sum is twice the sum on \(G\).
For the principal character the sum is \(\log N\), by the value of \((z^N-1)/(z-1)\) at one.

For reference, the [nonvanishing theorem in Sutherland, Lecture 19, Theorem 19.16](../audits/literature/Sut21b/Yin_U001.md#sut21b-u001) covers every nonprincipal Dirichlet character.
We give the required argument here.
Extend characters to the integers by zero on multiples of \(N\).
For a nonreal even character put \(\tau(\chi)=\sum_{v=1}^{N-1}\chi(v)\zeta^v\).
Changing variables gives \(\sum_v\chi(v)\zeta^{mv}=\overline{\chi(m)}\tau(\chi)\) for every integer \(m\), including multiples of \(N\) by nonprincipality.
Orthogonality of the additive characters gives \((N-1)|\tau(\chi)|^2=N(N-1)\) by summing the squared moduli over \(m\bmod N\).
Expanding \(\log|1-r\zeta^v|\) for \(0<r<1\) and using evenness gives
\[
 \sum_{v=1}^{N-1}\chi(v)\log|1-r\zeta^v|
      =-\tau(\chi)\sum_{m\ge1}\frac{r^m\overline{\chi(m)}}m
      \longrightarrow -\tau(\chi)L(1,\bar\chi).
\]
Here \(L(s,\psi)=\sum_{m\ge1}\psi(m)m^{-s}\) for real \(s>1\), with the same series at \(s=1\) for nonprincipal characters.
Every nonprincipal character has bounded partial sums for this fixed prime because its sum over a period is zero.
Summation by parts bounds the tail of the series with \(r^m/m\) by \(O_N(1/m_0)\) starting at \(m_0\), uniformly up to \(r=1\).
It also gives uniform convergence for \(1\le s\le2\) of the nonprincipal series and its derivative, using that \((\log m)m^{-s}\) decreases for \(m\ge3\).

For \(s>1\), the logarithm defined by the absolutely convergent Euler expansions of the product over all characters modulo \(N\) is
\[
        \sum_{p\ \mathrm{prime}}\sum_{j\ge1}
                     \frac{\sum_\psi\psi(p^j)}{j p^{js}}\ge0 .
\]
Indeed the Euler products follow by unique factorization, and each inner character sum is zero or \(N-1\).
Thus the product is at least one.
A zero at one for a nonreal character gives two distinct factors of size \(O_N(s-1)\) by conjugation and the derivative bound.
All other nonprincipal factors stay bounded and the principal factor is at most \(1+1/(s-1)\) by integral comparison.
This contradicts the product bound, so the Fourier coefficient for every nonreal even character is nonzero.

For a real nonprincipal even character, vanishing of the Fourier coefficient under consideration would imply
\[
                  \prod_{v=1}^{N-1}(1-\zeta^v)^{\chi(v)}=1 ,
\]
since opposite residues pair to give positive real factors.
We can divide each base by \(1-\zeta\) because \(\sum_v\chi(v)=0\).
Cross-multiply and reduce modulo \(1-\zeta\) in \(\mathbb Z[\zeta]\).
The quotient is \(\mathbb F_N\) by [the cyclotomic minimal polynomial and its value at one](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Each geometric sum reduces to \(v\ne0\).
The resulting product \(\prod v^{\chi(v)}\) equals the square of the product over the kernel of \(\chi\), divided by the product of all nonzero residues.
The first product before squaring equals its inverse, while the full product is \(-1\) by pairing inverses.
The reduced identity would therefore give \(-1=1\) in odd characteristic.
This contradiction finishes the proof of (5).

<a id="degree"></a>
## The degree required by a cyclotomic output

Suppose \(m(P_q)=0\).
By [Kronecker's characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(P_q\) is a product of cyclotomic polynomials, with no monomial factor since \(P_q(0)=1\).
Let \(\mathcal D\) be the multiset of their orders.
Then \(\sum_{d\in\mathcal D}\varphi(d)=N\), with at least two copies of \(1\) by the derivative at one.
No \(d\) can be divisible by \(N\), since then \(\varphi(d)\ge N-1\).

Write \(\mu_{\rm M}\) for the Möbius function.
For each nonzero \(w\bmod N\), the [cyclotomic factorization](../audits/literature/Bel17/Yin_U001.md#bel17-u001) and divisor inversion give
\[
 \sum_{d\in\mathcal D}\sum_{l\mid d}\mu_{\rm M}(d/l)g(lw)
    =\log|P_q(\zeta^w)|
    =g(qaw)+\sum_{i=1}^{h}g(qb_iw).                                  \tag{6}
\]
All arguments are unit residues.
The coefficients in (6) agree separately on each class modulo sign by (5).
The distinct integers \(qb_i\) lie in \((0,N/2)\) since \(q b_i/N\le\beta(1+h^{-2})\).
Each contributes at least one on the right, even if the remaining term has the same class.
Thus for each \(i\) some \(l\mid d\), \(d\in\mathcal D\), satisfies \(l\equiv\pm qb_i\bmod N\).

We use
\[
           \frac d{\varphi(d)}\ll(\log(2d))^{1/3},
         \qquad \sum_{d\in\mathcal D}d\ll N k^{1/3}.                 \tag{7}
\]
Indeed the logarithm of the first ratio is \(\sum_{p\mid d}1/p+O(1)\) over primes.
Those larger than \(\log(2d)\) contribute \(O(1)\) since \(d\) has at most \(\log d/\log 2\) prime divisors.
For the smaller primes above three use the reciprocal sum of all integers coprime to six up to \(\log(2d)\), which is \(\tfrac13\log\log(2d)+O(1)\) by summing the two residue classes.
Also \(d\le2\varphi(d)^2\), since the factor contributed by \(p^j\) in \(d/\varphi(d)^2\) is \(p^{2-j}/(p-1)^2\), at most one for odd primes and at most two for \(p=2\).
Now \(d\le2N^2\) and \(\log N\ll k\), giving the sum in (7).

The number of possible divisors \(l\ge N/2\), even counted separately for each \(d\), is at most \(\sum_{d\in\mathcal D}2d/N=O(k^{1/3})\) by counting \(d/l\).
Hence for all but \(O(k^{1/3})\) indices we must have \(l=qb_i\).
A single order serving two of these indices would satisfy
\[
 d\ge q\,\operatorname{lcm}(b_i,b_j)
     \ge q M^2/h^2\gg k h N
\]
because \(\gcd(b_i,b_j)\le |t_i-t_j|\le h^2\) and \(q\sim N\beta/M\).
This violates (7).
The distinct required orders therefore have sum at least \((h-O(k^{1/3}))qM\gg kN\), again contradicting (7).
This proves positivity.

<a id="grid"></a>
## Interpolation with a zero at one

For \(F=X,P_q\) form the \(N\)-periodic list
\[
 v_F(j)=L_F(j/N)\quad(1\le j<N),\qquad v_F(0)=-(h+1)\log N.
\]
Only the value at zero is artificial.
Each binomial in \(X\) permutes the nonzero residues in its argument and has product of sampled moduli \(N\) there.
Thus both lists have mean zero, and \(v_{P_q}(j)=v_X(qj)\) at every index.
The filled value is a minimum since \(|1-\zeta^v|\ge 2\sin(\pi/N)\ge 4/N\) at every unit residue.

Write \(I v\) for the periodic linear interpolant through \(v(j)\) at \(j/N\).
We claim
\[
               \|L_F-Iv_F\|_1\le m(F)+O(1).                         \tag{8}
\]
We adapt [the one-sided estimate of C147 v202](Yin_C_G0147_v202.md#interpolation) to the two cells meeting zero.
On every other cell, use interpolation of each root logarithm \(l_\alpha(x)=\log|e(x)-\alpha|\) separately.
With \(\delta\) the distance in turns from \(x\) to the argument of \(\alpha\), we have \(|e(x)-\alpha|\gg\delta\) by minimizing over the radius.
For \(0<\delta\le2/N\), the chord bound \(2\pi/N\) from \(e(x)\) to each endpoint bounds the positive interpolation error by \(\log(1+C/(N\delta))\).
Its integral on this set is \(O(1/N)\) by scaling \(\delta\) by \(N\).
When \(\delta>2/N\), the absolute second derivative on the cell is \(O(\delta^{-2})\) by differentiating \(l_\alpha\).
The interpolation error there is \(O(N^{-2}\delta^{-2})\) with integral \(O(1/N)\) over the whole remaining region.

On each of the two cells meeting zero, \(Iv_F\) is at most the value at the other endpoint \(y=\pm1/N\).
For each root the positive part of \(l_\alpha(y)-l_\alpha(x)\) is at most \(\log(1+C/(N\delta))\) by the chord bound.
Its integral on either cell is \(O(1/N)\), by the integral over \(\delta\le2/N\) above and a constant bound on the rest of that cell.
This comparison uses only the finite endpoint for each factor.
Summing over \(N\) roots proves \(\int (Iv_F-L_F)_+\ll1\), even with repeated zeros at one.
Since \(\int Iv_F=0\) and \(\int L_F=m(F)\), the identity \(|v|=v+2(-v)_+\) gives (8).

For a list \(v\), let \(d_r v(j)=v(j+r)+v(j-r)-2v(j)\).
The interpolant satisfies
\[
 I(d_r v)=\Delta^2_{r/N}(Iv),\qquad
 \frac1{2N}\sum_j|v(j)|\le\|Iv\|_1\le\frac1N\sum_j|v(j)|.
\]
Indeed on a unit interval the absolute integral of a linear function with opposite endpoint signs and endpoint magnitudes \(s,t\) is \((s^2+t^2)/(2(s+t))\ge(s+t)/4\).
With equal signs the integral is \((s+t)/2\).

The [linear-factor estimate in the proof of C933 v183, (14)](Yin_C_G0933_v183.md#smoothing) gives \(\|\Delta_y^2 L_F\|_1\ll(\deg F)|y|\) for \(|y|\le1/2\), including circle roots.
In particular \(\|\Delta^2_{1/N} L_{P_q}\|_1\ll1\).
Set \(\theta=q/N\).
Using (8), the operator norm bound four for second differences and then the permutation, we get
\[
 \begin{aligned}
 \|\Delta^2_\theta L_X\|_1
 &\le O(1)+N^{-1}\sum_j|d_q v_X(j)|\\
 &=O(1)+N^{-1}\sum_j|d_1 v_{P_q}(j)|\\
 &\le O(1)+2\|\Delta^2_{1/N} Iv_{P_q}\|_1
 \ll 1+m(P_q).
 \end{aligned}                                                       \tag{9}
\]
All sums over a periodic list run through one period.

<a id="torus"></a>
## Passing from the grid to two independent circle variables

From (1), \(\Delta^2_\theta L_X(x)=\Delta^2_{a\theta}f(ax)+\sum_i K_{b_i\theta}(b_i x)\), where \(K_y=\Delta_y^2 f\).
The first term has norm at most \(4\|f\|_1\).
For \(0<\epsilon<1/8\) we will use the estimate
\[
 \int_0^1 |f(v+c)-f(v+c+\eta(v))|\,dv
                  \ll\epsilon\log(2/\epsilon)                         \tag{10}
\]
for real \(c\) and affine \(\eta\) with \(|\eta|\le\epsilon\) and \(|\eta'|\le1/2\).
Outside distance \(2\epsilon\) from the integers in the first argument, integrate the bound \(C\epsilon/\operatorname{dist}(v+c,\mathbb Z)\) from the derivative of \(f\).
On the remaining set both arguments lie within \(3\epsilon\) of an integer.
Changing variables in each integral of \(|f|\) costs at most a factor two, and \(|f|\) there is bounded by a constant plus the absolute logarithm of the distance.
This proves (10).

For each \(i\),
\[
                  |b_i\theta-\beta|\le b_i/N+\beta h^2/M
                              \ll k/h^3 .
\]
Since \(b_i x\) is uniform, (10) with constant shifts changes the sum in (9) after removal of \(f(ax)\) to \(\sum_i K_\beta(b_i x)\) at total \(L^1\) cost \(O(k^2/h^2)\).
To compare the latter norm with \(\mathcal E_\beta(T)\), take independent \(r,v,w\), with \(r\) uniform on \(\{0,\ldots,M-1\}\) and \(v,w\) uniform on \([0,1)\).
For \(x=(r+v)/M\) we have
\[
               b_i x\equiv v+t_i(r+v)/M\pmod1 .
\]
Replace \(t_i(r+v)/M\) by \(t_i(r+w)/M\).
For fixed \(r,w\), (10) applies to each of the three logarithms with \(\eta(v)=t_i(v-w)/M\), \(\epsilon=h^2/M\), and the corresponding constant in the new argument.
With the coefficient two for the central logarithm included, the sum of the errors is \(O(h^3\log h/M)=o(1)\).
Now \(v\) and \((r+w)/M\) are independent and uniform.
The triangle inequality for the two norms proves the estimate in (2).

<a id="moments"></a>
## The size of one summand

For \(0<\beta<1/8\), \(K_\beta\) has mean zero and
\[
     \int_{\mathbb T}|K_\beta|^p\asymp_p\beta\quad(p=1,2,4),\qquad
     \widehat K_\beta(n)=\frac{1-\cos(2\pi n\beta)}{|n|}
                           \quad(n\ne0),                             \tag{11}
\]
where \(\widehat g(n)=\int g(v)e(-nv)\,dv\).
Indeed the sine product gives
\[
       K_\beta(v)=\log\left|1-\frac{\sin^2(\pi\beta)}
                                         {\sin^2(\pi v)}\right|
\]
almost everywhere.
For \(2\beta\le |v|\le1/2\) the ratio is at most \(\pi^2/16<1\), so \(|K_\beta(v)|\ll\beta^2/v^2\).
For \(|v|\le2\beta\), set \(v=\beta y\).
The three terms of \(K_\beta\) give \(\log|y+1|+\log|y-1|-2\log|y|+O(1)\) since \(|\sin(\pi t)|\asymp|t|\) for \(|t|\le3/8\).
All three absolute logarithms have finite fourth moment on \([-2,2]\).
The lower bounds follow from the sine ratio on \(\beta/8\le v\le\beta/4\), where \(K_\beta\) is bounded below by a positive constant.
For the Fourier coefficient expand \(\log|1-r e(v)|\) at \(r<1\), then let \(r\) increase to one.
The convergence holds in \(L^1\) by domination for \(r\ge1/2\) using \(|1-r e(v)|^2=(1-r)^2+r|1-e(v)|^2\).
Thus \(\widehat f(n)=-1/(2|n|)\) for \(n\ne0\), which gives (11).

Two distinct forms \(u+tx,u+t'x\) have joint Haar law on \(\mathbb T^2\).
Indeed every nonconstant character of the pair pulls back to a nonconstant character since \(t'-t\ne0\).
In particular
\[
                       \|S_T\|_2^2=h\|K_\beta\|_2^2\asymp k.          \tag{12}
\]

<a id="progressions"></a>
## Offsets in an arithmetic progression

Translation of the offsets and multiplication by a common nonzero integer preserve \(\mathcal E_\beta\) by the Haar preserving substitution \((u,x)\mapsto(u+cx,dx)\) for integers \(c,d\) with \(d\ne0\).
Thus if \(T\) lies in a progression of \(H\) positions we may use the positions as offsets and work in \([0,H-1]\).
For each \(n\ge1\) and fixed \(x\), the absolute integral over \(u\) is at least the modulus of the Fourier coefficient
\[
             \frac{1-\cos(2\pi n\beta)}n\sum_{t\in T}e(ntx).
\]
On the interval of radius \(1/(12nH)\) about any reduced fraction \(b/n\) on the circle, the real part of the sum is at least \(h/2\).
For \(1\le n\le H\) all these intervals are disjoint since distinct fractions with denominators \(n,m\) have circular separation at least \(1/(nm)\).
Hence
\[
           \mathcal E_\beta(T)\gg
             \frac hH\sum_{1\le n\le H}
                    \frac{\varphi(n)}{n^2}(1-\cos(2\pi n\beta)).       \tag{13}
\]
On a dyadic block \(J\le n<2J\) with \(J\beta\ge8\), a fixed fraction of the \(n\) have fractional part of \(n\beta\) in \([1/4,3/4]\).
Indeed \([J\beta,2J\beta)\) contains at least \(J\beta-2\) full unit intervals, each with at least \(1/(2\beta)-1\) such points.
Also
\[
 \sum_{n<2J}\frac n{\varphi(n)}
 \le 2J\sum_{d\ \mathrm{squarefree}}\frac1{d\varphi(d)}
 =2J\prod_{p\ \mathrm{prime}}\left(1+\frac1{p(p-1)}\right)\ll J
\]
by expanding the Euler factors for \(n/\varphi(n)\) and counting multiples.
Cauchy–Schwarz on the chosen fraction gives \(\sum\varphi(n)/n\gg J\) there.
Each full block contributes at least an absolute positive constant to the sum in (13).
Since \(H\ge h\) and \(h\beta\asymp k\), there are \(\gg\log(H\beta)\) such blocks for large \(k\).
This gives \(\mathcal E_\beta(T)\gg(h/H)\log(H\beta)\), proving the first consequence of (2).

<a id="pairs"></a>
## Independent choices of the offsets

Write the prescribed pairs as \(t_{i,0},t_{i,1}\) and put
\[
 Y_{i,j}=K_\beta(u+t_{i,j}x),\qquad Z_i=Y_{i,0}-Y_{i,1},\qquad
 W=\sum_i Z_i^2 .
\]
Integrals in this section are over \((u,x)\) and expectations are over the choices.
All \(2h\) forms are pairwise independent under the integral.
By (11) and \(W\le2\sum_{i,j}Y_{i,j}^2\),
\[
 \int W=2h\|K_\beta\|_2^2\asymp h\beta,\qquad
 \int W^2\ll h\beta+(h\beta)^2 .
\]
In the second estimate the diagonal terms use the fourth moment and the remaining products use pairwise independence.
Since \(h\beta\to\infty\), Hölder's inequality gives
\[
        \int\sqrt W\ge\frac{(\int W)^{3/2}}{(\int W^2)^{1/2}}
                         \gg\sqrt{h\beta}.
\]

With independent uniform signs \(\varepsilon_i\), the random sum at each point is \(\tfrac12\sum_i(Y_{i,0}+Y_{i,1})+\tfrac12 V\), where \(V=\sum_i\varepsilon_i Z_i\).
The symmetry of \(V\) and the triangle inequality give \(\mathbb E|S_T|\ge\tfrac12\mathbb E|V|\).
Expansion gives \(\mathbb E V^2=W\) and \(\mathbb E V^4=3W^2-2\sum_i Z_i^4\le3W^2\).
Hölder's inequality therefore gives \(\mathbb E|V|\ge\sqrt{W/3}\), also when \(W=0\).
Integrating yields \(\mathbb E\mathcal E_\beta(T)\gg\sqrt{h\beta}\).

Changing one choice changes \(\mathcal E_\beta(T)\) by at most \(2\|K_\beta\|_1\ll\beta\).
Reveal the choices in order and take the conditional expectations of \(\mathcal E_\beta(T)\).
Successive differences have conditional mean zero and absolute value \(O(\beta)\) by averaging the change over identical remaining choices.
They are orthogonal in mean square by conditioning on the earlier choices.
Thus \(\operatorname{Var}(\mathcal E_\beta(T))\ll h\beta^2\).
Chebyshev's inequality gives probability \(O(\beta)\) of falling below half the mean.
Using (2) and \(h\beta\asymp k\) gives (3).

<a id="offsets"></a>
## Four distinct offsets in two simultaneous equations

For a deterministic test of arbitrary \(T\), let
\[
        J=\lfloor1/(8\beta)\rfloor\asymp h/k,\qquad
        I=\{n\in\mathbb Z\mid J<n<3J\}.
\]
Write \(\mathcal N_*(T,J)\) for the number of ordered solutions with \(n_i\in I\) and four pairwise distinct \(s_i\in T\) of
\[
        n_1+n_2=n_3+n_4,\qquad
        n_1s_1+n_2s_2=n_3s_3+n_4s_4 .                              \tag{14}
\]
Then
\[
            \boxed{\quad \mathcal E_\beta(T)^2
                  \gg\frac{h^3J}{h^2J^2+\mathcal N_*(T,J)} .\quad}     \tag{15}
\]

Convolve \(S_T\) in \(u\) with the kernel
\[
               e(2Ju)\frac1J\left|\sum_{j=0}^{J-1}e(ju)\right|^2 .
\]
Its absolute integral is one by orthogonality, so the resulting polynomial \(V\) has \(\|V\|_1\le\mathcal E_\beta(T)\).
By (11),
\[
 V(u,x)=\sum_{n\in I}\sum_{s\in T} d_n e(nu+nsx),\qquad
 d_n=\left(1-\frac{|n-2J|}{J}\right)\frac{1-\cos(2\pi n\beta)}n .
\]
Here \(0\le d_n\ll 1/J\) throughout \(I\) and \(d_n\gg1/J\) for \(|n-2J|\le J/2\), since \(J\beta\to1/8\).
All frequencies \((n,ns)\) are distinct, giving \(\|V\|_2^2\asymp h/J\).
Write \(\mathcal N\) for the count in (14) allowing all repetitions.
Expanding the fourth moment gives \(\|V\|_4^4\ll J^{-4}\mathcal N\).
Hence
\[
                (h/J)^3\ll\|V\|_2^6
                   \le\|V\|_1^2\|V\|_4^4
                   \ll\mathcal E_\beta(T)^2 J^{-4}\mathcal N .
\]

To bound repetitions, write \(r_\pm(v)\) for the number of ordered representations of \(v\in\mathbb Z^2\) as a sum or difference of two of the frequencies, and \(b_\pm(v)\) for the corresponding count requiring the same offset in that pair.
Both \(\sum_v r_+(v)^2\) and \(\sum_v r_-(v)^2\) equal \(\mathcal N\), by rearranging (14).
A nonzero \(v\) contributing to \(b_\pm\) has its offset determined by the ratio of its second coordinate to its first.
There are \(O(hJ)\) such vectors, each with \(O(J)\) representations counted by \(b_\pm\).
At zero, \(b_+(0)=0\) and \(b_-(0)=h|I|\).
Thus \(\sum_v b_\pm(v)^2\ll hJ^3+h^2J^2\ll h^2J^2\).
A specified equality of offsets on the same side of (14) contributes \(\sum_v b_+(v)r_+(v)\) solutions.
For an equality across the two sides, move the repeated pair to one side as a difference, obtaining \(\sum_v b_-(v)r_-(v)\).
Cauchy–Schwarz and the six possible pairs give \(\mathcal N-\mathcal N_*(T,J)\ll hJ\sqrt{\mathcal N}\).
Absorbing half of \(\mathcal N\) gives \(\mathcal N\ll h^2J^2+\mathcal N_*(T,J)\), as required for (15).

<a id="limits"></a>
## What remains for arbitrary offsets

The remaining question about the integral for the unrestricted choices in (1) is whether
\[
       \inf_{\substack{T\subset\{1,\ldots,h^2\}\\ |T|=h}}
                   \mathcal E_\beta(T)\longrightarrow\infty .         \tag{16}
\]
A positive answer would force the whole measures to diverge uniformly in this construction.
If (16) fails, the sets on a bounded subsequence must lie outside every progression of \(O(h)\) positions by (13).
Since \(J/h\to0\), (15) then requires \(\mathcal N_*(T,J)\gg h^3J\), with the implicit constant depending on the bound for \(\mathcal E_\beta\).
Thus one can restrict the test to sequences satisfying this lower bound and escaping the short progressions.
Large counts alone give no converse to (15).

Both requirements persist after deleting any \(O(h/k)\) offsets.
Indeed (11) bounds the change in the integral by \(O((h/k)\beta)=O(1)\).
The proofs of (13) and (15) apply to the remaining set with its cardinality in place of \(h\) and the original \(\beta,J\), since that cardinality is asymptotic to \(h\).
In particular, one can also test whether every proposed bounded sequence admits such deletions leaving \(o(h^3J)\) solutions with four distinct offsets.

By (12) the sums on this subsequence must concentrate their second moment.
Indeed for each fixed \(R>0\) the contribution from \(|S_T|\le R\) is at most \(R\mathcal E_\beta(T)=O_R(1)\).
The probability estimate (3) allows exceptional deterministic choices.

An upper bound for the integral in (16) alone gives no upper estimate on \(m(P_q)\).
A subsequence with \(m(P_q)\to0\) would give arbitrarily small positive total measures by (2).
The construction uses no irreducibility or degree minimality, and the [dyadic conditions on padded strict records](Yin_C_G0941_v2.md#mixed) have their separate hypotheses.
A uniform exclusion of this construction would still leave the gap question for arbitrary integer polynomials open.

## Assessment history

### Decision permuted-cyclotomic-products

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:58 |
| status | proved |
| reason | I accept (1) through (15) with their indicated ranges after R2369. The grid identity determines the sign classes through the multiplicative Fourier transform. The degree budget then rules out zero measure. I checked the second difference comparison and the separation of repeated offsets in the fourth moment. The direction of (2) supplies a necessary bound, and neither (16) nor a small measure construction follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C946 v1](#statement) | Strict positivity of the permuted products, a necessary integral estimate and the progression and random pair exclusions. |
| argument | [Signs](#groups) | The alternating separated intervals and initial coefficients. |
| argument | [Characters](#characters) | Recovery of the classes modulo sign. |
| argument | [Degree budget](#degree) | The impossibility of a cyclotomic factorization. |
| argument | [Interpolation](#grid) | The cost of the new circular order of the logarithms. |
| argument | [Two variables](#torus) | The comparison of the grid with the integral. |
| argument | [One summand](#moments) | Absolute moments and Fourier coefficients. |
| argument | [Progressions](#progressions) | Simultaneous lower bounds near reduced fractions. |
| argument | [Independent pairs](#pairs) | The probability estimate on the whole measure. |
| argument | [Distinct offsets](#offsets) | The deterministic fourth moment inequality. |
| argument | [Scope](#limits) | Unresolved deterministic choices and stability under deletions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle integral and root formula. |
| dependency | [C219 v9](Yin_C_G0219_v9.md#selection) | Availability of the large prime. |
| dependency | [C941 v2](Yin_C_G0941_v2.md#mixed) | The centered reciprocal identity. |
| dependency | [Con26c](../audits/literature/Con26c/Yin_U001.md#con26c-u001) | The group of units at a prime modulus. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | The cyclotomic quotient and divisor inversion. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The measure-one characterization. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#smoothing) | The second difference bound for each linear factor. |
| support | [C941 v2](Yin_C_G0941_v2.md#direction) | The obstruction for a single direction. |
| support | [C942 v1](Yin_C_G0942_v1.md#statement) | Realization at equality. |
| support | [C917 v240](Yin_C_G0917_v240.md#statement) | Comparison with the small initial segment estimate. |
| support | [C901 v23](Yin_C_G0901_v23.md#finite) | Multiplicative Fourier comparison. |
| support | [Sut21b](../audits/literature/Sut21b/Yin_U001.md#sut21b-u001) | Attribution of character nonvanishing. |
| support | [C147 v202](Yin_C_G0147_v202.md#interpolation) | The earlier interpolation argument. |
| review | [R2369](../audits/reviews/Yin_R_G2369_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-permuted-cyclotomic-products)
