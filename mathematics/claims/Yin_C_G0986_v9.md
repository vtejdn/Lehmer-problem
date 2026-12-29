---
author: Yin
---

# Polynomial maxima on integer recurrences after excluding prime divisors

<a id="statement"></a>
## Sampling the real solution space

On 29 December 2026 UTC I investigated [the length obstruction](../strategies/Yin_S_G0062.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The research delegate studying integral determinants proposed using Gaussian sums on invariant congruence lattices to exclude prime divisors.
I use polynomial moments on those lattices, truncate inclusion and exclusion by index, and interpolate while varying both the center and the width of the Gaussian.
This gives a comparison of maxima for the full integer recurrence, even after imposing simultaneous restrictions on its residues.

Use the [polynomials \(P\) and solution lattices \(\Lambda_N\)](Yin_C_G0986_v1.md#count).
Thus \(P\) is monic, irreducible, reciprocal and integral, of degree \(d\ge2\), with \(P(0)=1\) and positive total logarithmic measure \(\mu\).
Use natural logarithms and suppose
\[
  d\to\infty,\qquad N/d\to\infty,\qquad N=d^{1+o(1)},\qquad
  N\mu/d=o(\log d).
  \tag{1}
\]
For \(x\) in the real solution space \(V\), extend by the recurrence and write
\[
  Q_x(z)=P(z)\sum_{j\ge0}x_jz^j,\qquad
  D(x)=\det(x_{i+j})_{0\le i,j<d},\qquad
  H(x)=|D(x)|=|\operatorname{Res}(P,Q_x)|.
\]
Here \(Q_x\) has degree below \(d\) by reciprocity and the resultant equality is the [partial fraction identity](Yin_C_G0986_v4.md#example).
This calculation uses no power hypothesis.
On \(\Lambda_N\) the numerator runs bijectively through the integer polynomials of degree below \(d\), by triangularity on the first \(d\) entries.

Fix \(A\ge1,\ B>0,\ \beta>0\) with
\[
           B>\tfrac32+\beta+(e+1)A\log A .                                \tag{2}
\]
Put \(U=d^B\), \(K=\{x\in V:\|x\|_\infty\le U\}\), where the norm uses the first \(N\) entries, and \(Q=\#(\Lambda_N\cap K)\).
Choose any set of at most \(d^A\) primes of arbitrary sizes.
For each such \(p\) and each distinct monic irreducible factor \(f\) of \(P\bmod p\) choose one forbidden value for \(Q_x\bmod(p,f)\) in \(\mathbb F_p[z]/(f)\).
Call the points of \(\Lambda_N\) avoiding all the forbidden values good.
Forbidding zero everywhere means \(p\nmid H(x)\) for every chosen prime, even when \(P\bmod p\) has repeated roots.
As in [the multiplication test](Yin_C_G0986_v7.md#primes), the resultant vanishes modulo \(p\) exactly when the two reductions share a root, by the root product with monic first polynomial.

Fix \(C>0\).
For every real polynomial \(F\) on \(V\) of degree \(k\le Cd\) write \(M_F=\max_K|F|>0\), excluding the identically zero polynomial.
For \(d^{-\beta}\le\eta\le1/2\) and all sufficiently large \(d\),
\[
 \#\left\{x\in\Lambda_N\cap K:\ x\text{ good},\
      |F(x)|\ge e^{-30k\sqrt\eta} M_F\right\}
             \ \ge\  e^{-O(d)}\eta^d Q .                                 \tag{3}
\]
The bounds are uniform over these choices, with constants allowed to depend on the fixed parameters.
The points in (3) may depend on \(F\).
In particular, at \(U=d^2\) we may take \(A=1.12,\ \beta=0.01\) since \(e<2.72\) and \(\log(1.12)<0.114\).
For \(F=D\) and \(\eta=d^{-\beta}\), the maximum of \(H^{1/d}\) on good integer solutions divided by its maximum on \(K\) tends to one.
Taking \(\eta=1/2\) gives a positive constant lower bound for this ratio on at least \(e^{-O(d)}Q\) points.
In this example even the first choice gives exponentially many points on the scale \(d\log d\), since [the cube estimate](Yin_C_G0986_v5.md#cube) and the [Gram estimate](Yin_C_G0986_v2.md#growth) give
\(\log Q\ge(3/2-o(1))d\log d\).
These lengths include [those supplied by failure of the gap](Yin_C_G0986_v5.md#records).
The result makes no assertion that a sequence satisfying (1) with \(N/(d\log d)\to\infty\) exists.

<a id="lattice"></a>
## Volumes and residue classes

Use \(g_N=\log\operatorname{vol}\Lambda_N,\ h_N=g_N/d,\ \rho_N=g_{N+1}-g_N\) and put \(b=e^{h_N+\rho_N}\).
By [growth and monotonicity](Yin_C_G0986_v2.md#growth), \(0\le h_N\le(1/2+o(1))\log d\), using the nonzero integral discriminant, and
\[
  0\le\rho_N\le g_N/(N-d)=o(\log d),\qquad b\le d^{1/2+o(1)}.             \tag{4}
\]
For a set \(S\) of conditions that a forbidden value is attained, write \(q_i=p^{\deg f}\) for the corresponding field sizes and \(m=m_S=\prod_{i\in S} q_i\).
The solutions to these conditions form a coset of an invariant sublattice \(L\) of index \(m\).
Indeed the residues are jointly onto by polynomial remaindering at each prime, of total degree at most \(d\), followed by integer remaindering of the coefficients.
The shift \(T\) on sequences gives \(Q_{Tx}=(Q_x-x_0P)/z\).
Thus the zero residue classes are preserved by multiplication by \(z^{-1}\), which is defined since \(P(0)=1\).
The index is finite and \(T\) is unimodular, so \(TL=L\).

Put \(a=m^{1/d}\).
The [slope spread argument](Yin_C_G0986_v2.md#spread) gives, with \(\lambda\) the least slope,
\[
       \lambda(L)\ge h_N+\log a-\rho_N,\qquad
       \lambda(L^*)\ge-\log(ab).
       \tag{5}
\]
The real total expansion is still at most \(\rho_N\), and every proper nonzero rational filtration vertex still moves by irreducibility.
Hence the [jump inequality](Yin_C_G0926_v1.md#statement) bounds the spread in \(L\) by \(\rho_N\).
Its mean slope is \(h_N+\log a\), and [duality](Yin_C_G0986_v2.md#restriction) negates its largest slope to give \(\lambda(L^*)\).

<a id="moment"></a>
## Polynomial moments on a translate

Use \(M_F=1\) by scaling, and put \(R=F^2\), including the choice \(R=1\).
Choose constants
\[
  (e+1)A\log A<c_0<c_1<B-\tfrac32-\beta .
\]
Let \(L_0\ge1\) be a sufficiently large fixed constant to be chosen later.
For \(d^{-\beta}\le t\le1\) put \(s=tU/(L_0\sqrt d)\).
For a center \(v\in K\) let
\[
 Z_s=s^d e^{-g_N},\qquad
 I_s(v)=\mathbb E R(v+sG)
\]
where \(G\) has density \(e^{-\pi\|x\|^2}\) in orthonormal coordinates in \(V\).
Uniformly over all the cosets above with \(m\le d^{c_1d}\), for some fixed \(\xi>0\),
\[
 \frac1{Z_s}\sum_{x\in L+y} e^{-\pi\|x-v\|^2/s^2} R(x)
       =\frac1m\big(I_s(v)+O(e^{-d^{1+\xi}})\big).
       \tag{6}
\]
We give the details to control degrees of order \(d\) independently of the coefficients of \(F\).

For complex \(w=w_1+\mathrm i w_2\) in the complexification of \(V\) one has
\[
 |R(w)|\le e^{O_C(d)}
 \left(1+(\|w_1\|_\infty+\|w_2\|_\infty)/U\right)^{2k}.
\]
Indeed write \(w\) as a linear combination of two vectors in \(K/2\) by rescaling \(w_1,w_2\), with complex coefficients of moduli \(2\|w_i\|_\infty/U\), using zero for a zero component.
The two-variable polynomial on these vectors is bounded by one on the real square \([-1,1]^2\).
Use [finite Lagrange interpolation](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) in each variable at \(n+1\) equally spaced points of that interval, \(n=2k\) for \(k>0\).
Each basis numerator has coefficient sum in absolute value at most \(2^n\), and the absolute denominator at index \(j\) is \((2/n)^n j!(n-j)!\).
Summing these bounds on the coefficient sums gives at most \(2^n n^n/n!\le(2e)^n\) per variable.
The interpolated polynomial still has total degree at most \(2k\) by exactness, giving the asserted bound.
Constants need no interpolation.

For \(\omega\in L^*\) the normalized dual term, apart from \(1/m\) and a phase of modulus one, is
\[
 e^{-\pi s^2\|\omega\|^2}\,
     \mathbb E R(v+sG-\mathrm i s^2\omega).
\]
To see this multiply the summand by \(e^{\langle b',x\rangle}\) for a real parameter \(b'\) and initially omit \(R\).
Completing the square translates the Gaussian center by \(s^2 b'/(2\pi)\), with scalar factor \(e^{\langle b',v\rangle+s^2\|b'\|^2/(4\pi)}\).
In [Gaussian duality](Yin_C_G0926_v5.md#duality) the phase is then \(e^{2\pi\mathrm i\langle\omega,y-v\rangle-\mathrm i s^2\langle\omega,b'\rangle}\).
Apply the differential operator \(R(\partial_{b'})\) at zero, using the same scalar factor as the moment generating function of \(v+sG\).
Gaussian decay permits this finite differentiation on both sides.
At zero frequency this gives precisely the term \(I_s(v)/m\).

For every \(\omega\), the absolute normalized dual term before division by \(m\) is at most
\[
             \exp(O_C(d))\, e^{-\pi s^2\|\omega\|^2/2}.
\]
Indeed the polynomial factor in the complex bound uses
\(2+(\|G\|+s\|\omega\|)/\sqrt d\) as an upper bound for the base.
Its \(2k\)-th power is at most
\(\exp(O_C(d)+\pi(\|G\|^2+s^2\|\omega\|^2)/2)\) since a quadratic dominates the logarithm.
Integrating the Gaussian costs \(2^{d/2}\).
For nonzero \(\omega\), (5) gives \(\|\omega\|\ge1/(ab)\), where \(s/(ab)\ge d^{1/2+\epsilon}\) for some \(\epsilon>0\) by the choice of \(c_1\).
Use one half of the remaining exponent on this minimum and sum the other half by the [Gaussian determinant bound (B)](Yin_C_G0926_v8.md#determinant) at width \(2/s\) with lower slope \(-\log(ab)\).
The sum including zero is at most \((1+4a^2b^2/s^2)^{d/2}\).
This proves (6) for sufficiently small \(\xi>0\).

For arbitrary \(m\) we also have
\[
  \frac1{Z_s}\sum_{x\in L+y} e^{-\pi\|x-v\|^2/s^2}R(x)
     \le e^{O_C(d)}
        \left((e^{h_N}/s)^2+2e^{2\rho_N}/a^2\right)^{d/2}.                 \tag{7}
\]
As above we may absorb \(R\) into half the Gaussian exponent at a cost \(e^{O_C(d)}\).
Use the centered maximum from duality and (B) at width \(\sqrt2 s\) on \(L\) with (5).
For \(m>d^{c_1d}\), (7) is at most \(d^{-c_1d+o(d)}\) by (4) and the restriction on \(c_1\).
All constants from absorbing the polynomial are independent of \(L_0\ge1\).

<a id="density"></a>
## The cost of the residue conditions

Put \(\lambda=\sum_i q_i^{-1}\), \(\nu=\prod_i(1-q_i^{-1})\) and \(\tau=1/(A\log d)\), indexing all the individual conditions.
We have uniformly
\[
    \lambda\le(\log A+o(1))d,\qquad
    \log\nu=-\lambda+o(d),\qquad
    \sum_i q_i^{-1+\tau}\le(e\log A+o(1))d .                              \tag{8}
\]
Here is a verification including unbounded primes.
For any prime \(p\le d\), the factors of degrees \(j\le\log_p d\) contribute at most \(e\) per degree to the tilted sum by the count \(p^j\) of monic polynomials.
The remaining at most \(d\) factors for this prime have \(q_i>d\), contributing at most \(e\) in all.
Summing gives \(o(d)\), splitting at \(\sqrt d\) and using \(\pi(d)=O(d/\log d)\).
For \(p>d\) all degrees at least two together contribute \(O(d\sum_{n>d}n^{-2+2\tau})=O(1)\).
For the linear factors with \(d<p\le d^A\log d\), the untilted sum is at most
\[
              d\sum_{d<p\le d^A\log d}\frac1p
                     =d(\log A+o(1)).
\]
Indeed use \(\pi(x)\sim x/\log x\) from [Ked07, Theorem 4 at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) and partial summation, integrating \(1/(x\log x)\) over the interval.
The tilt costs at most \(e+o(1)\) there.
For primes above the cutoff the tilted linear contribution is at most
\(d^{A+1}(d^A\log d)^{-1+\tau}=o(d)\).
This proves the two sum estimates.
Since every \(q_i\ge2\) and \(\sum_i q_i^{-2}=o(d)\) by splitting at \(p=d\), expansion of the logarithm proves the middle assertion.

<a id="sieve"></a>
## Truncation by index

Let \(\mathscr S\) be the good lattice points, without a size restriction.
For some fixed \(\epsilon_0>0\), uniformly in the parameters of (6), we claim
\[
 \frac1{Z_s}\sum_{x\in\mathscr S}
      e^{-\pi\|x-v\|^2/s^2}R(x)
     =\nu\left((1+O(e^{-\epsilon_0 d})) I_s(v)
                       +O(e^{-\epsilon_1 d\log d})\right)                          \tag{9}
\]
for some \(\epsilon_1>0\).
Put \(D_0=d^{c_0d}\).
Expand the product of the indicators of avoiding each condition as the product of one minus each bad indicator.
Fix an ordering and stop a branch at its first selected subset \(S\) of index \(m_S\ge D_0\).
The resulting sum over \(m_S<D_0\) has error bounded in absolute value by the sum of the boundary intersection indicators.
Indeed the unexpanded remaining factors on each stopped branch have absolute value at most one.
The same is true for independent bad events of probabilities \(1/q_i\), for which the full answer is \(\nu\).
In that model all boundary terms together are bounded by
\[
  \sum_{m_S\ge D_0}m_S^{-1}
       \le D_0^{-\tau}\prod_i(1+q_i^{-1+\tau})
       \le \exp\left(d(-c_0/A+e\log A+o(1))\right)
       \le\nu e^{-\epsilon_0 d}                                         \tag{10}
\]
by (8) and the strict choice of \(c_0\).

For the lattice use nonnegativity of the summands in (9).
Insert (6) on all retained terms and all boundary terms with \(m_S\le d^{c_1d}\).
Their main terms reproduce the independent calculation multiplied by \(I_s(v)\).
The sum of their absolute errors is at most \(O(e^{-d^{1+\xi}})\prod_i(1+q_i^{-1})\).
There are at most \(D_0\prod_i(1+q_i^{-1})\) retained subsets, since each has weight at least \(1/D_0\).
Each boundary term arises by one addition to such a subset, with at most \(d^{A+1}\) choices.
By (7) those with \(m_S>d^{c_1d}\) thus cost at most
\[
                d^{(c_0-c_1)d+o(d)}.
\]
Here \(e^{O(d)}\) factors are absorbed in \(d^{o(d)}\).
Together with (10) this proves (9) for sufficiently small \(\epsilon_1\).
In particular (9) applies without a bound on any single index.

<a id="interpolation"></a>
## Interpolation with moving centers

We will use the following elementary estimate for real polynomials \(p\) of degree at most \(n\), \(0<\eta\le1/2\),
\[
             |p(0)|\le e^{9n\sqrt\eta}\max_{\eta\le t\le1}|p(t)|.          \tag{11}
\]
For \(n\ge1\) use the [Lagrange formula](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) at the \(n+1\) points \(t_j=\eta+(1-\eta)(j/n)^2\).
In the coordinates of the nodes \(j^2\) the evaluation point is \(-x\) with \(x=n^2\eta/(1-\eta)\).
The absolute coefficient of node zero is \(\prod_{j=1}^n(1+x/j^2)\).
Its logarithm is at most \(\int_0^\infty\log(1+x/y^2)\,dy=\pi\sqrt x\) by monotonicity and integration by parts.
The absolute coefficient at node \(j^2\), divided by the one at zero, equals
\[
  \frac{x}{x+j^2}\frac{2(n!)^2}{(n-j)!(n+j)!}\le\frac{2x}{x+j^2}
\]
by factoring differences of squares.
These ratios sum to at most \(\int_0^\infty2x/(x+y^2)\,dy=\pi\sqrt x\).
The sum of all absolute coefficients is at most \(e^{2\pi\sqrt x}\), proving (11) since \(2\pi\sqrt2<9\).
For \(n=0\) the assertion is immediate.

Take \(x_*\in K\) with \(|F(x_*)|=1\), let \(u\) be uniform on the \(Q\) integer solutions in \(K\), and put
\[
  s_0=U/(L_0\sqrt d),\quad v=v(t,u)=(1-t)x_*+tu/2,\qquad
  p(t)=\mathbb E_{u,G} R(v+t s_0G).
\]
Here \(G\) is independent of \(u\).
This is a nonnegative polynomial of degree at most \(2k\) with \(p(0)=1\).
By (11) some common \(t\in[\eta,1]\) gives \(p(t)\ge e^{-18 k\sqrt\eta}\).
Use (9) at this \(t\), with \(s=t s_0\), and average over \(u\).
Writing
\[
     w(x)=\mathbb E_u\frac{e^{-\pi\|x-v(t,u)\|^2/s^2}}{Z_s},
\]
we get for some fixed \(c>0\)
\[
 \sum_{x\in\mathscr S} w(x)=\nu(1+O(e^{-cd})),\qquad
 \sum_{x\in\mathscr S} w(x)R(x)
     \ge \nu e^{-18 k\sqrt\eta}(1-O(e^{-cd})).
     \tag{12}
\]
The additive error in (9) permits this since \(k\le Cd\).

<a id="cube"></a>
## Returning to the entry bound

For \(x\notin K\) one has \(\|x-v\|\ge tU/2\) by the margin in the center.
Use one quarter of the Gaussian exponent on this condition and one half on \(R(x)\) as in (7).
The remaining quarter sums over the full lattice at width \(2s\) to at most \(2^{d+1} Z_s\) by (6) at \(m=1\) for the constant polynomial.
For clarity, the unweighted estimate at widths at least \(s\) and arbitrary centers follows directly by the same nonzero frequency bound, since the width only increases the decay.
Consequently
\[
           \sum_{x\in\mathscr S\setminus K} w(x)R(x)
             \le e^{O_C(d)} \exp(-\pi L_0^2 d/16).
\]
Choose \(L_0\) large enough for this to be at most \(e^{-d}\nu e^{-18 k\sqrt\eta}\), using (8).
Then (12) still holds for the second sum restricted to \(K\), after reducing \(c\) if necessary.

For \(k\ge1\) let \(Y\) denote the points counted in (3).
Since \(R\le1\) on \(K\), (12) gives
\[
 \sum_{x\in Y} w(x)
  \ge \nu\left[e^{-18 k\sqrt\eta}(1-O(e^{-cd}))
                -e^{-60 k\sqrt\eta}(1+O(e^{-cd}))\right]
  \ge e^{-O(d)} .
\]
Indeed \(1-e^{-42 k\sqrt\eta}\gg\min(1,k\sqrt\eta)\gg d^{-\beta/2}\).
For \(k=0\) the restricted second sum itself gives the same lower bound.

At each point \(x\), sum over all \(u\in\Lambda_N\) to get
\[
  w(x)\le
  \frac1{Q Z_s}\sum_{u\in\Lambda_N}
  \exp\left(-\pi\frac{\|2(x-(1-t)x_*)/t-u\|^2}{(2s_0)^2}\right)
   \le \frac2Q(2/t)^d .
\]
This last use of the unweighted estimate extends the [count by charging many centers](Yin_C_G0986_v7.md#population) to the interpolated polynomial.
Since \(t\ge\eta\), we have (3).
At \(F=D\) the maximum is positive because the numerator \(1\) gives \(H=1\) before rescaling.
The same reasoning applies to any fixed polynomial test of the stated degree on the solution space.
The argument controls maxima over many different points and does not guarantee a single point maximizing several tests simultaneously.

## Assessment history

### Decision sieve

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:38 |
| status | proved |
| reason | I accept the polynomial sampling estimate with one forbidden value per residue field, the explicit choice at entry bound d squared and the convergence of the normalized Hankel maximum. The proof gives a common interpolation parameter over the centers for a single polynomial. The good points may vary with that polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sampling](#statement) | All sequences in (1), fixed parameters in (2), arbitrary prime sizes and values, every nonzero polynomial of degree at most \(Cd\), the full range of \(\eta\), (3) and the determinant consequences. |
| argument | [Lattices](#lattice) | All subsets, joint fibers, shift on kernels, growth, spread and dual estimates (4) and (5). |
| argument | [Moments](#moment) | Coefficient bounds, dual phase, normalization, uniform scale and degree ranges, both index ranges in (6) and (7). |
| argument | [Density](#density) | All prime and degree ranges in (8), tilt, squared reciprocals and \(A=1\). |
| argument | [Truncation](#sieve) | Stopped expansion, independent comparison, number and errors of boundary terms, (9) and (10). |
| argument | [Interpolation](#interpolation) | Nodes, integrals, common scale for the average, both moments in (12). |
| argument | [Cube](#cube) | Uniform tail, threshold, constant polynomial, charge per point and nonvanishing of the determinant. |
| dependency | [Recurrence](Yin_C_G0986_v1.md#count) | Integral continuation in both directions and the free first \(d\) coordinates. |
| dependency | [Partial fractions](Yin_C_G0986_v4.md#example) | Reduced numerator and discriminant cancellation for reciprocal polynomials. |
| support | [Multiplication criterion](Yin_C_G0986_v7.md#primes) | Reduction modulo repeated factors, checked directly without its prime count restriction. |
| support | [Counting comparison](Yin_C_G0986_v7.md#population) | Summing over the full lattice of centers to bound the weight of a point. |
| dependency | [Lower count](Yin_C_G0986_v5.md#cube) | Inequality (4) for \(U=d^2\) and \(N=d^{1+o(1)}\). |
| dependency | [Lengths](Yin_C_G0986_v5.md#records) | Conditional choice and size of \(N\) when the positive measure tends to zero. |
| dependency | [Growth](Yin_C_G0986_v2.md#growth) | Upper volume estimate, decreasing increments and expansion of the shift. |
| dependency | [Spread](Yin_C_G0986_v2.md#spread) | Irreducibility and the slope range on a finite-index invariant lattice. |
| dependency | [Dual slopes](Yin_C_G0986_v2.md#restriction) | Orthogonal quotients and reversal of signs in the dual polygon. |
| dependency | [Jump inequality](Yin_C_G0926_v1.md#statement) | Equation (1) for an integral automorphism without normality. |
| dependency | [Gaussian duality](Yin_C_G0926_v5.md#duality) | Translated phase, volume factor, differentiation and centered maximum. |
| dependency | [Gaussian determinant](Yin_C_G0926_v8.md#determinant) | Bound (B) at widths \(2/s\) on the dual and \(\sqrt2 s\) on the kernel. |
| dependency | [Finite interpolation](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1) and (3.3.2), exactness on each real grid including evaluation outside its interval. |
| dependency | [Prime count](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and asymptotic prime counting only. |
| review | [R2727](../audits/reviews/Yin_R_G2727_v1.md#finding) | Independent review of the polynomial moments, sieve by index, extrapolation and final comparison. |

## Current assessment

[Selected decision](#decision-sieve)
