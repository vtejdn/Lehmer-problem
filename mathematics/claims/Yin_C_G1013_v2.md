---
author: Yin
---

# A lower bound from logarithms on disjoint annuli

<a id="origin"></a>
## Which levels of a monomial must be controlled?

On 31 December 2026 UTC I investigated the [modular unit proposal](../strategies/Yin_S_G0077.md#mechanism) under [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common objective](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed cancellation near the cusps on the level where the first coordinate has modulus one.
The [projection comparison for the rational curves](Yin_C_G1012_v4.md#angle) suggested using every integral monomial on the same pair of functions.
Below I give a local estimate with no rational parametrization assumption, followed by a test for ratios of theta products.
It only asks for disjoint parameter annuli, the expansion on each annulus and a bound on the repetitions of points in the image.
In particular it does not use any assertion of integrality for a modular curve.
Integrality of a nonzero equation is a hypothesis.

<a id="statement"></a>
## Logarithmic expansions and the bound

Let \(p\) be an odd prime, \(n=(p-1)/2\) and \(G=\mathbb F_p^\times/\{\pm1\}\).
Write \(d(u)\) for the least absolute value of a representative of a residue modulo \(p\).
We identify \(G\) with the labels \(1,\ldots,n\) using \(d\).
All products and quotients of labels in subscripts are in \(G\).
For an integer \(d\) divisible by \(p\), a subscript \(d/a\) on such a vector denotes an entry extended by zero.

For an array \(x=(x_s)_{s\in G}\) of real numbers put
\[
  U_a(x;y,\theta)=
        \Re\sum_{d\ge1}x_{d/a}
             \sum_{\ell\ge1}\frac{t^{d\ell}}{\ell},
     \qquad t=\exp(-y/p+i\theta),\quad y>0,\quad a\in G.               \tag{1}
\]
The summation variable \(d\) in (1) is a positive integer.
The sums converge absolutely for every such \(t\), locally uniformly in the open disk, by the geometric series.
Equivalently each \(d\) contributes \(-x_{d/a}\log|1-t^d|\).
Use ordinary, unnormalized \(\ell^1\) and \(\ell^2\) norms on \(G\).
All logarithms are natural.

Fix \(0<\delta<1\) and \(C\ge1\).
Let \(\mathcal A\subset G\) have size at least \(\delta p\).
Use one copy of \(0<|t|<\exp(-C/p)\) for each \(a\in\mathcal A\), keeping the copies disjoint.
Suppose \(f,g\) are nonvanishing holomorphic functions there, with
\[
  F_a=\log|f|=-A_a y+U_a(v;y,\theta),\qquad
  B_a=\log|g|=-b_a y+U_a(w;y,\theta),                             \tag{2}
\]
where \(A_a,b_a\in\mathbb R\), \(v,w\in\mathbb R^G\) do not depend on \(y,\theta\) and the two arrays are the same in all copies.
Assume, with \(H>0\),
\[
 \begin{split}
  &\delta\le |A_a|\le C,\quad |b_a|\le C H,\quad
      d(as)\ge\delta p\quad(s\in\operatorname{supp}v,\ a\in\mathcal A),\\
  &\delta\le\|v\|_2,\quad \|v\|_1\le C,\quad
     0<\|w\|_1\le H,\quad
     \inf_{\lambda\in\mathbb R}\|w-\lambda v\|_2\ge\delta\|w\|_2 .
 \end{split}                                                       \tag{3}
\]
Take any nonzero Laurent polynomial \(P\in\mathbb Z[X^{\pm1},Y^{\pm1}]\) with \(P(f,g)=0\) on all copies.
Assume that, apart from finitely many image points, each pair of nonzero complex values of \((f,g)\) is taken at most \(e\) times in the union, with \(e\ge1\).
A point here means a point of a copy, with no multiplicity.
Then for some positive constant depending only on \(\delta,C\),
\[
                 \boxed{\quad e\,m(P)\gg_{\delta,C}
                               p^2\,\frac{\|w\|_2^2}{H}.\quad}        \tag{4}
\]
Here \(m\) is total logarithmic Mahler measure on the two-dimensional torus with Haar probability, including the coefficient cost.
No control on any other part of the parameter space is required.

The [product application](#products) below gives, for the specified prime level expansions, a bound by a constant times \(p^2\sum c_s^2/\sum |c_s|\) for \(e\,m(P)\).
It applies to all admissible nonzero real lists with \(c_1=0\) and all sufficiently large levels, retaining the indicated quotient of coefficient sums.
For integer exponent lists with \(e\le p^2\) the resulting gap is uniform, as in the final section.
The test allows the list to depend on \(p\), including choices made to cancel the contribution in a smaller region.

<a id="chart"></a>
## Counting the intersections in one monomial chart

Use [Den09, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the convention and integrability, and the [root sum deduced from Jensen's formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) using [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Monomials do not change the measure, and neither does a unimodular monomial substitution, by the invertible integral change of the two angles modulo \(2\pi\).
For a polynomial \(Q(X,Y)\) obtained by such a substitution and clearing monomials, remove any factor \(Y\) until the constant coefficient in \(Y\) is a nonzero polynomial.
The logarithmic measures of its leading and constant coefficients in \(Y\) are both nonnegative by integrality and the one-variable formula.
Apply that formula to \(Q\) and its reversal in \(Y\).
Adding, we obtain
\[
        \int_0^{2\pi}\ \sum_{Q(e^{i\phi},z)=0}\big|\log |z|\big|\,d\phi
                        \ \le\ 4\pi m(P).                           \tag{5}
\]
The right side keeps the full coefficient cost, and the sum on the left counts roots with their orders for the indicated specialization.
The finitely many excluded phases at which the two coefficient tests can fail do not affect the integral.
The sum equals twice the one-variable mean minus the logarithms of the two extreme coefficient moduli at that phase.
This also gives measurability and integrability by the same formulas.
We use the [nonnegative product integral theorem](../audits/literature/Tao11/Yin_U001.md#fubini) for both orders of integration, separating the two parts of an integrable signed function when needed.

Work first on any fixed finite strip \(Y_0<y<Y_1\) with \(Y_0>C\) on which all the \(F_a\) have absolute value at least a positive constant.
Write \(R_a=B_a/F_a\).
For a real number \(\sigma\) consider the sum
\[
      L(\sigma)=
        \sum_{a\in\mathcal A}\int_0^{2\pi}
          \sum_{\substack{Y_0<y<Y_1,\ R_a(y,\theta)=\sigma\\
                           \partial_yR_a(y,\theta)\ne0}}
                F_a(y,\theta)^2\,|\partial_y R_a(y,\theta)|\,d\theta.
                                                                    \tag{6}
\]
Only regular crossings on each radius enter this expression.

For a rational \(\sigma=b/m\) in lowest terms with \(m>0\), set \(Z=g^m f^{-b}\), \(W=f^r g^s\) with \(mr+bs=1\).
Such integers exist by the Euclidean algorithm.
The inverse monomial substitution gives \(Q(Z,W)=0\) as in (5).
On the crossings of (6), \(|Z|=1\), \(\log|W|=F_a/m\) and
\[
             L_0=\log|Z|=m F_a(R_a-\sigma),\qquad
                       (L_0)_y=m F_a (R_a)_y .
\]
The derivative identity here is on the crossing.
In coordinates \((\log|t|,\theta)=(-y/p,\theta)\) the Cauchy–Riemann equations for a local logarithm give, along a regular graph \(y=y(\theta)\) of the level,
\[
       \left|\frac{d}{d\theta}\arg Z\right|
         =\left|-p(L_0)_y-\frac{(L_0)_\theta^2}{p(L_0)_y}\right|
         \ge p\,|(L_0)_y| .
\]
This follows by implicit differentiation of the zero level, and the local logarithm exists by the power series on a sufficiently small disk after division by the central value.
It is the radial version of [the phase calculation in C1012 v4](Yin_C_G1012_v4.md#arcs).

For precision, every point counted in the two inner sums and integrals of (6) has a neighborhood in the level described by a differentiable graph of \(y\) over an open interval of \(\theta\).
Here one can take a small rectangle with \((R_a)_y\) of fixed strict sign and with opposite boundary signs of \(R_a-\sigma\) on the horizontal sides.
Existence and uniqueness for each angle follow from monotonicity and continuity, and the difference quotient gives \(y'=-(R_a)_\theta/(R_a)_y\).
Shrink the intervals to keep a continuous argument varying by less than \(2\pi\) and with nonzero derivative.
There is a countable cover by these graph pieces by using a countable base of rectangles.
Subtract the earlier pieces in an enumeration to give disjoint Borel pieces and change variable from angle to phase on each.
For a differentiable strictly monotone change with continuous nonzero derivative this integral substitution follows on intervals from the fundamental theorem of calculus and extends to Borel sets by equality of the resulting measures on intervals.
The same reasoning applies to the radial substitution below.

Each point of the transformed equation at a phase is counted at most \(e\) times except at finitely many image points, since the monomial transformation is invertible.
The exceptional image points meet just finitely many phases, a null set in each graph calculation.
At a regular crossing the product of \(\big|\log |W|\big|\) and the absolute phase derivative is at least \(p F_a^2|(R_a)_y|\).
Summing and applying (5) therefore gives
\[
                            p L(\sigma)\le4\pi e\,m(P).             \tag{7}
\]
This argument works even if one of the charts is constant on a copy, since there is then no regular crossing there for a constant first coordinate.

<a id="clip"></a>
## Variation of the clipped ratio

In (6) the sum at each \((\sigma,\theta)\) is lower semicontinuous in this pair.
Indeed each finite family of distinct regular crossings at interior radii persists with continuously varying positions and weights on a neighborhood.
Use disjoint small rectangles with the same strict sign property as above, allowing the level to vary.
The assertion follows by taking arbitrary finite partial sums at the original point.
It follows in particular that the integrand is Borel measurable.
The integral in (6) is lower semicontinuous as well.
For example, write the integral as the area below the nonnegative function of \(\theta\).
Any compact subset of the strict subgraph at one level and at positive heights remains in the subgraph for all nearby levels by a finite covering.
The area of the open subgraph is the supremum of the areas of its compact subsets by exhaustion by bounded closed subsets at positive distance from its complement.
This proves the assertion, including at a possible infinite value.
By density of the rationals, (7) holds for every real \(\sigma\).

Integrate (7) over \(|\sigma|<M\) for any \(M>0\).
For each angle use the ordinary change of variable \(\sigma=R_a(y,\theta)\) on the disjoint open intervals where \(\partial_y R_a\ne0\).
There are at most countably many intervals, each with a strictly monotone map.
Their complement has zero integrand in the expression on the left below.
The nonnegative integral theorem gives
\[
  \sum_a\int_0^{2\pi}\int_{Y_0}^{Y_1}
      \mathbf 1_{\{|R_a|<M\}}F_a^2|\partial_y R_a|^2\,dy\,d\theta
                           \ \le\ \frac{8\pi M e\,m(P)}p.           \tag{8}
\]
For \(T_M(r)=\min(M,\max(-M,r))\), the integrand is \(F_a^2|\partial_y T_M(R_a)|^2\) almost everywhere.
On any fixed closed radial interval inside the strip, \(R_a\) is real analytic in \(y\).
The two endpoint levels therefore give finitely many cuts or the function is constant there.
The elementary piecewise derivative rule and integration between cuts suffice.

<a id="series"></a>
## Estimates uniform in the arrays

Here and below give \(\theta\) measure \(d\theta/(2\pi)\).
For any real vector \(x\) on \(G\), write \(U_a^{\le K}(x)\) for (1) with \(\ell\le K\).
On \(y\ge1\),
\[
 \begin{split}
 \max_{a,\theta}|U_a^{\le K}(x;y,\theta)|
                         &\ll \log(2K)\|x\|_1,\\
 \left(\frac1p\sum_{a\in G}\int_0^{2\pi}
          |U_a(x)-U_a^{\le K}(x)|^2\,\frac{d\theta}{2\pi}\right)^{1/2}
                         &\ll \frac{\|x\|_2}{\sqrt{yK}}\quad(K\ge1),\\
 \left(\frac1p\sum_{a\in G}\int_0^{2\pi}
          |U_a(x)|^2\,\frac{d\theta}{2\pi}\right)^{1/2}
                         &\ll \frac{\|x\|_2}{\sqrt y}.
 \end{split}                                                       \tag{9}
\]
For the first line sum the absolute values over each of the two residue classes modulo \(p\) for a fixed entry.
The geometric denominator is \(1-e^{-\ell y}\), bounded below.
For each fixed \(\ell\), orthogonality at distinct frequencies \(d\ell\) and permutation of \(G\) by \(a\mapsto d/a\) when \(p\nmid d\) bound the squared norm before taking the real part by
\[
           \frac{\|x\|_2^2}{p\ell^2}\sum_{d\ge1}e^{-2d\ell y/p}
                         \le\frac{\|x\|_2^2}{2y\ell^3}.
\]
Thus the triangle inequality gives both norm bounds by summing \(\ell^{-3/2}\).
All constants in (9) are absolute.

By the support restriction in (3), the first argument with \(x=v\) also has a factor \(e^{-\ell\delta y}\) for each \(\ell\) before summing.
Consequently
\[
       |U_a(v;y,\theta)|\ll_{\delta,C} e^{-\delta y}
                                  \quad(a\in\mathcal A,\ y\ge1).
\]
Choose a fixed \(Y_0>C\) so large that
\(\delta y/2\le |F_a|\le 2Cy\) on \(y\ge Y_0\) for all these \(a\).

<a id="slope"></a>
## Small measure would force the same ratio along each radius

Suppose (4) fails.
Take a sequence with fixed \(\delta,C\) such that, writing \(W=\|w\|_2>0\),
\[
                       H e\,m(P)=o(p^2 W^2).                        \tag{10}
\]
Every subsequent estimate is uniform along this sequence, even if some of the primes repeat.
Use \(\|\cdot\|\) without a subscript in the next calculation for the norm on the restricted labels \(\mathcal A\) and angles with measure \(p^{-1}\sum_{a\in\mathcal A}d\theta/(2\pi)\).
For any fixed \(y,z>Y_0\), (8) on a strip containing these radii and Cauchy–Schwarz give
\[
                \|T_M(R(y))-T_M(R(z))\|^2
                   \ll_{y,z,\delta,C} M e\,m(P)/p^2 .
\]
Here \(R(y)\) is the family of functions \(R_a(y,\theta)\).
In particular the norm difference is \(o(W)\) whenever \(M/H\) is fixed.

The truncation can be removed uniformly at this scale.
By (3) and (9),
\[
             \frac{-b_a y+U_a^{\le K}(w;y,\theta)}{F_a(y,\theta)}
\]
is bounded in absolute value by \(C_1 H\log(2K)\) for \(y>Y_0\), with \(C_1\) depending only on \(\delta,C\).
For \(M=C_1H\log(2K)\) the distance of \(R_a\) to \([-M,M]\) is bounded by the error of this approximation.
Hence \(\|R(y)-T_M(R(y))\|\ll_{\delta,C} W/\sqrt K\).
First taking the upper limit along the sequence at fixed \(K\) and then taking \(K\to\infty\) gives
\[
                           \|R(y)-R(z)\|=o(W)                       \tag{11}
\]
at every two fixed radii in this range.

Set \(\lambda_a=b_a/A_a\).
We need a uniform mean square bound on \(\lambda\), since the individual bound by \(C H/\delta\) could be much larger than \(W\).
One has
\[
      R_a(y)-\lambda_a=
                \frac{U_a(w;y,\theta)-\lambda_a U_a(v;y,\theta)}
                     {F_a(y,\theta)} .                            \tag{12}
\]
We prove the required bound directly from (11) and the spectrum of \(v\).

<a id="invert"></a>
## Recovering the entries from Fourier coefficients

Define for \(j\ge1\)
\[
      D_{a,j}(x)=\sum_{\ell\mid j}\frac{x_{(j/\ell)/a}}{\ell}.
\]
It is the coefficient of \(\Re(t^j)\) in (1).
The norm squared of \(U_a(x;y,\cdot)\) in the angle equals
\(\frac12\sum_{j\ge1}D_{a,j}(x)^2 e^{-2jy/p}\), by the absolutely convergent expansion and cosine orthogonality.
Inverting on the divisors gives
\[
           x_{j/a}=\sum_{\ell\mid j}\frac{\mu(\ell)}{\ell}
                                     D_{a,j/\ell}(x),               \tag{13}
\]
where \(\mu(\ell)\) is zero on nonsquarefree integers and is \((-1)^r\) on a product of \(r\) distinct primes.
Indeed \(\sum_{\ell\mid m}\mu(\ell)=\mathbf 1_{m=1}\) by expansion of the product of \(1-1\) over the prime divisors.

For \(x=v\), \(D_{a,j}(v)=0\) for \(j<\delta p,\ a\in\mathcal A\).
Thus for \(1\le j\le n\) only \(\ell\le1/\delta\) is needed in (13).
The left side, as an array over these \(j\), has norm \(\|v\|_2\ge\delta\) since \(j/a\) permutes \(G\).
For each fixed \(\ell\) the norm of the array supported on the multiples of \(\ell\) with entries \(D_{a,j/\ell}(v)\) is at most the norm of \((D_{a,j}(v))_{j\le n}\).
It follows by the triangle inequality and Fourier orthogonality that at a fixed \(y>Y_0\),
\[
 \left(\int_0^{2\pi}\left|
             \frac{U_a(v;y,\theta)}{F_a(y,\theta)}\right|^2
                         \frac{d\theta}{2\pi}\right)^{1/2}
                      \ge c(y,\delta,C)>0                          \tag{14}
\]
uniformly on \(\mathcal A\).
In fact all the weights \(e^{-jy/p}\) used here are at least \(e^{-y/2}\) and \(|F_a|\le 2Cy\).

Fix \(y=Y_0+1\), and then choose a larger fixed \(z\) so that \(|U_a(v;z,\theta)/F_a(z,\theta)|\le c(y,\delta,C)/2\) by exponential decay.
Subtract (12) at these two radii.
The contributions from \(U_a(w)\) have norm \(O_{\delta,C}(W)\) by (9), and the difference on the left has norm \(o(W)\) by (11).
By (14) the remaining term has norm at least \(c(y,\delta,C)\|\lambda\|/2\).
Consequently \(\|\lambda\|\ll_{\delta,C}W\).
Now at every \(z>Y_0\), (12) gives
\[
       \|R(z)-\lambda\|\ll_{\delta,C}
                    W(z^{-3/2}+e^{-\delta z}/z).
\]
Using (11) at the fixed \(y\) and any fixed \(z\), then taking \(z\to\infty\) after the sequence limit, gives \(\|R(y)-\lambda\|=o(W)\).
Multiplying by the uniformly bounded \(F_a(y,\theta)\) and expanding in the angle now gives
\[
     \left(\frac1p\sum_{a\in\mathcal A}\sum_{j\le n}
              |D_{a,j}(w)-\lambda_a D_{a,j}(v)|^2\right)^{1/2}
                                     =o(W).                        \tag{15}
\]

Apply (13) to the difference for each \(a\).
Using only \(\ell\le K\) for fixed \(K>1/\delta\) gives a norm \(o(W)\) on the same labels and indices as (15), by the same restriction to multiples of \(\ell\).
For \(\ell>K\) the \(v\) part vanishes.
To control the other part note that for \(1\le h\le n\)
\[
     \left(\sum_{a\in G}|D_{a,h}(w)|^2\right)^{1/2}
                  \le W\,\sigma_{-1}(h),\qquad
                    \sigma_{-1}(h)=\sum_{r\mid h}1/r
\]
by permutation and the triangle inequality.
For \(X\ge1\) one has
\[
   \sum_{h\le X}\sigma_{-1}(h)^2
    \le X\sum_{r,s\ge1}\frac{1}{rs\operatorname{lcm}(r,s)}
    \le X\left(\sum_{r\ge1}r^{-3/2}\right)^2 .
\]
This follows by counting multiples and using \(\operatorname{lcm}(r,s)\ge\sqrt{rs}\).
Thus the norm for each discarded \(\ell\), including its coefficient \(1/\ell\), is \(O(W\ell^{-3/2})\) by summing \(h\le n/\ell\) and dividing the squared sum by \(p\).
The entire tail costs \(O(W/\sqrt K)\).
Letting \(K\to\infty\) shows
\[
                 \frac1p\sum_{a\in\mathcal A}
                         \|w-\lambda_a v\|_2^2=o(W^2).
\]
Again \(j/a\), \(1\le j\le n\), visits every label for each \(a\).
The left side is at least \(\delta^3 W^2\) by (3), a contradiction.
This proves (4).

<a id="products"></a>
## The test for prime level products

Here is a direct local specialization of the result.
Suppose \(p\equiv1\bmod4\) and choose \(k\) with \(k^2=-1\bmod p\).
Let \(T\subset G\) contain \(1\) and have one member of each orbit under multiplication by \(k\).
The orbits have size two since \(p\) is odd and \(k\ne\pm1\bmod p\).
For \(q=t^p\) and an integer \(1\le u\le n\) define
\[
  \Theta_q(z)=(1-z)\prod_{l\ge1}(1-q^l z)(1-q^l/z),\qquad
  D_u(t)=t^u\frac{\Theta_q(t^{2u})}{\Theta_q(t^u)^4}.
\]
All exponents of \(t\) inside the factors are positive and tend to infinity in each product.
These products are holomorphic and nonzero on \(0<|t|<1\) by the locally absolutely convergent series of logarithms.

Suppose there is one disjoint copy of the punctured disk \(0<|t|<\exp(-C_0/p)\) for each \(a\in G\), with fixed \(C_0>0\), and on that copy
\[
          f=\xi_a\frac{D_{d(ka)}}{D_{d(a)}},\qquad
          g=\zeta_a\prod_{s\in T}
               \left(\frac{D_{d(ksa)}}{D_{d(sa)}}\right)^{c_s},
          \qquad |\xi_a|=|\zeta_a|=1 .                            \tag{16}
\]
Take any nonzero real list with \(c_1=0\) for which the displayed powers give single-valued holomorphic functions, in particular any such integer list.
For general real entries (16) refers to the indicated log moduli, obtained by multiplying the logs by the real entries, with single-valued nonvanishing holomorphic functions required.
Assume the same integral relation and repetition bound as in (4).
Then, for sufficiently large \(p\),
\[
                    \boxed{\quad e\,m(P)\gg_{C_0}
                            p^2\,\frac{\sum_{s\in T}c_s^2}
                                         {\sum_{s\in T}|c_s|}.\quad} \tag{17}
\]

To prove it, encode these exponents in \(x\in\mathbb R^G\) by \(x_s=-c_s,\ x_{ks}=c_s\) for \(s\in T\), and use \(x^0\) from \(c_1=1,\ c_s=0\) for \(s\ne1\) for the first coordinate.
Put
\[
                         (Jx)_s=4x_s-x_{s/2}.
\]
For \(u=d(as)\), the factors of \(\Theta_q(t^u)\) have precisely the positive exponents in the classes \(\pm as\bmod p\), each once.
The numerator \(\Theta_q(t^{2u})\) similarly gives the classes \(\pm 2as\).
Hence on taking log moduli, (2) holds with
\[
  v=J x^0,\qquad w=J x,\qquad
  A_a=(d(ka)-d(a))/p,\qquad
  b_a=p^{-1}\sum_{s\in G}x_s d(as).
\]
Here \(J\) is four times the identity minus a permutation.
In either norm its action increases the norm by a factor between three and five, by the two triangle inequalities.
The vectors \(x,x^0\) have disjoint support, so
\[
       \inf_\lambda\|w-\lambda v\|_2
            \ge 3\inf_\lambda\|x-\lambda x^0\|_2
            =3\|x\|_2\ge(3/5)\|w\|_2 .
\]
Use \(H=5\|x\|_1\), so \(|b_a|\le\|x\|_1/2\), and increase the fixed \(C\) to exceed \(C_0+10\) by restricting the disks.
The set \(\operatorname{supp}v\) is contained in the four labels \(1,2,k,2k\) modulo sign.
For \(\delta=1/100\) at most \(4\delta p+4\) labels fail the support-distance condition.
If \(|A_a|<\delta\), then either \(d((k-1)a)<\delta p\) or \(d((k+1)a)<\delta p\), eliminating at most another \(2\delta p+2\) labels.
Both multipliers are nonzero.
The remaining labels meet (3) and number at least \(\delta p\) for large \(p\).
Now (4) and \(\|x\|_2^2=2\sum c_s^2,\ \|x\|_1=2\sum |c_s|\) give (17).

<a id="limits"></a>
## What the estimate uses

The calculation is local on the source but requires integrality of a single equation containing all the images, including its extreme coefficients after all unimodular changes.
If \(c_s\) are integers, \(\sum c_s^2\ge\sum |c_s|\), so the conclusion at \(e\le p^2\) follows.
If \(\sum c_s^2\gg p^3\) and \(\max_s|c_s|=O(p)\) the same estimate gives \(m(P)\gg p\) under this repetition bound.
These conclusions require no estimate of the small projected cost in any one coordinate chart.
They do not give a procedure associating such annuli to an arbitrary polynomial of small positive measure.

## Assessment history

### Decision radial-projections

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:55 |
| status | proved |
| reason | I adopt (4), its proof through (15), and (17) after R3073 and R3074 and their dated confirmations. Both initial findings accepted the estimates and identified the omission of the integer qualification in the introductory consequence. Before selection I specified the same integer condition as in the final section. Both reviewers checked the complete revised input. The quotient of coefficient sums remains present for real lists. I checked the monomial multiplicity, the two changes of integration variable, the two tail estimates and the deduction without a prior mean square bound on the slopes. No global parametrization or integral output is presumed to exist beyond the hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v2](#statement) | On disjoint annuli with the given expansions every nonzero integral equation pays a cost controlled by the norm and separation of the two arrays and the bound on repetitions. The prime level products retain the coefficient quotient, which is at least one for nonzero integer lists. |
| argument | [Changing monomials](#chart) | All regular radial crossings with their phase weight. |
| argument | [Truncation](#clip) | Lower semicontinuity and the complete interval of slopes. |
| argument | [Fourier bounds](#series) | Uniform truncation by the inner series index. |
| argument | [Radial comparison](#slope) | Variation of the ratio and removal of the truncation. |
| argument | [Coefficient recovery](#invert) | Mean square control of the slopes and the inverse divisor sum. |
| argument | [Prime level products](#products) | The two residue classes and the uniform array bounds. |
| argument | [Scope](#limits) | Integer lists, real lists and the integral equation assumption. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus convention and integrability. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integrals of nonnegative Borel functions. |
| support | [C1012 v4](Yin_C_G1012_v4.md#angle) | Motivation for testing all slopes. |
| support | [C1012 v4](Yin_C_G1012_v4.md#arcs) | Phase argument in an earlier setting. |
| support | [R3073](../audits/reviews/Yin_R_G3073_v1.md#integer-lists) | Full coverage after the integer condition was made explicit. |
| support | [R3074](../audits/reviews/Yin_R_G3074_v1.md#integer-lists) | Independent confirmation of the revised exponent hypotheses. |
| review | [R3073](../audits/reviews/Yin_R_G3073_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3074](../audits/reviews/Yin_R_G3074_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-radial-projections)
