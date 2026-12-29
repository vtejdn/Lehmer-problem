---
author: Yin
---

# Many disk zeros forced by a long prefix of nonpositive integer coefficients

On 29 December 2026 UTC I investigated [the stable polynomial construction](../strategies/Yin_S_G0058.md#stable) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The derivative recurrence motivated a test of a long prefix in the quotient by \(1-z\).
The delegate's [rescaling argument](Yin_C_G0980_v5.md#upper) tests one part of the list and the [logarithmic coefficients](Yin_C_G0980_v5.md#lower) test another.
Here I propagate a bound on a logarithm to control the intermediate indices.
A fractional power then detects collisions in convolution, including when a single digit carries almost all the initial weight.

<a id="statement"></a>
## A test on a shrinking annulus

Let \(m\to0^+\), \(L=\log(1/m)\), \(r=e^{-m}\) and \(R_0=e^{-a m}\) for fixed \(0<a<1/2\).
Suppose \(G\) is holomorphic on a neighborhood of \(|z|\le R_0\) and for a fixed \(A>0\) satisfies
\[
  G(0)=1,\qquad G(r)=0,\qquad
                  \max_{|z|=R_0}|G(z)|\le m^{-A}.                    \tag{1}
\]
Suppose for positive integers \(n\) with \(mn/L\to\infty\),
\[
             G(z)=1-D(z)+O(z^{n+1}),\qquad
      D(z)=\sum_{j=1}^n a_j z^j,\quad a_j\in\mathbb Z_{\ge0}.          \tag{2}
\]
Then the number \(K\) of zeros of \(G\) in \(|z|<R_0\), counted with multiplicity, satisfies
\[
                        \liminf K/L>0 .                             \tag{3}
\]
The lower bound can be taken to depend only on \(a,A\), by choosing a diagonal sequence if necessary.
In particular the integer coefficients can grow polynomially with their indices, and the hypotheses allow much larger coefficients at late indices.
We give [examples of the applications](#applications) below.

<a id="real"></a>
## Propagating the estimate from a real root

Suppose along a subsequence \(K=o(L)\).
For every fixed \(b>a\), the Taylor remainder \(G-(1-D)\) on \(|z|\le e^{-bm}\) is smaller than every power of \(m\).
Indeed the coefficient bound from (1) gives a geometric tail of size
\(O_b(m^{-A-1}\exp(-(b-a)mn))\), where \(a\) is fixed.
Thus \(D(r)=1+o(m^2)\).
On \(|z|\le r^2\) we have \(|D(z)|\le r D(r)\), so \(G\) has no zero there.

Let \(h\) be the least \(j\) with \(a_j>0\) and \(\delta=1-r^h\ge1-r\).
Fix \(a<b<1/2\).
The key estimate is
\[
                       \log^+ D(e^{-bm})=o(L).                      \tag{4}
\]
On \(|s-2|\le1/4\) the function
\[
                        f(s)=G(e^{-ms})/\delta
\]
is bounded above and bounded away from zero in modulus, uniformly.
Indeed \(|D(e^{-ms})|\le e^{-3mh/4}D(r)\), and \(1-e^{-3mh/4}\ge 3\delta/4\).
For the upper bound remove a single copy of \(z^h\) from \(D\).
The remaining sum is bounded by \(\delta+o(m^2)\), and
\(|1-e^{-smh}|\le C\delta\) by direct integration for \(mh\le1\) and by boundedness for \(mh\ge1\).

Take a disk centered at two of fixed radius \(d\) with \(2-b<d<2-a\).
On its closure \(\log|f|\le O(L)\) by (1).
The exponential substitution is injective there for small \(m\), so there are at most \(K\) zeros in the disk.
Divide by the finite product \(J\) of the factors
\[
             \frac{w-\gamma}{1-\bar\gamma w},\qquad w=(s-2)/d,
\]
for the corresponding zeros \(\gamma\) in the \(w\) coordinate.
With repetitions included the quotient is zero-free in the open disk and bounded there by the same upper bound for the modulus on the boundary.
Let \(g=\log(f/J)\) be an analytic logarithm there, choosing \(|\Im g(2)|\le\pi\).
On \(|s-2|\le1/8\) every factor has modulus bounded below by a positive constant, since \(|d\gamma|>1/4\).
Thus \(|\Re g|\le C(1+K)=o(L)\) there.

Write \(g(s)=\sum u_j(s-2)^j\).
For \(2-b<d'<d\), the Fourier coefficients of \(C L-\Re g\ge0\) on the circle of radius \(d'\) give
\[
                   |u_j|(d')^j\le 2(C L-\Re g(2)) \quad(j\ge1)
\]
as in the [entire logarithm argument](Yin_C_G0917_v36.md#reflection).
On the small circle of radius \(1/8\) the same calculation with the smaller bound gives \(u_j=o(L)\) for every fixed \(j\), also for \(j=0\) by the choice of branch.
Summing with the geometric majorant at \(s=b\) gives \(g(b)=o(L)\).
Since \(|J|\le1\), this proves (4) by the Taylor remainder estimate.

<a id="deletion"></a>
## Removing the first digit

Use the normalized series
\[
             E(z)=\frac{D(z)-z^h}{1-z^h}=\sum_{j\ge1} b_j z^j .
\]
Its coefficients are nonnegative integers.
We have
\[
 E(r)=1+o(1),\qquad E(e^{-bm})\le e^{o(L)},\qquad
              b_j r^j\le\delta+o(m^2).                             \tag{5}
\]
For the middle bound we need the estimate before multiplying back by \(\delta\) in (4).
We proved \(|G(e^{-bm})|\le\delta e^{o(L)}\), and \(1-e^{-bmh}\ge b\delta\), giving the bound by division.
For the last inequality, expand the geometric series.
At a given index each term of \(D-z^h\) occurs at most once and gains a power of \(r\) with nonnegative exponent.
Hence the bound follows from \(D(r)-r^h\).

Put \(R=e^{-m/2}\).
Choose \(T\to\infty\), \(T=o(L)\), with \(\log^+ E(e^{-bm})=o(T)\).
For instance take the square root of \(L(1+\log^+ E(e^{-bm}))\).
With \(J_0=\lfloor T/m\rfloor\) put
\[
      W(z)=\sum_{j\le J_0} b_j R^j z^j,\qquad
      Y(z)=\frac{G(Rz)}{1-R^h z^h}.
\]
The sum of \(b_j R^j\) over \(j>J_0\) is at most
\(e^{-(1/2-b)T} E(e^{-bm})=o(1)\).
Consequently
\[
  Y(z)=1-W(z)+o(1)\quad(|z|\le1),\qquad
  W(1)\le e^{o(L)},\qquad
  \sum_{j\le J_0} b_j r^j=1+o(1).                                  \tag{6}
\]
Here the Taylor remainder on the circle of radius \(R\) absorbs division by \(1-R^h\ge1-R\).
In formal series \(Y(z)=1-E(Rz)+O(z^{n+1})\) exactly.

<a id="square"></a>
## The coefficient cost of taking a square root

Write \(\|\cdot\|_2\) for the norm on the unit circle with probability arclength.
We show that for every fixed \(k\ge1\),
\[
 c_k \|W^k\|_2\le (1+o(1))\sqrt{1+\|W\|_2+o(1)}+o(1),\qquad
 c_k=(-1)^{k-1}\binom{1/2}{k}>0 .                                  \tag{7}
\]
Consider first the formal Taylor series \(\sqrt Y\) with constant term one.
Through index \(n\), its nonconstant coefficients are those of
\(-\sum_{j\ge1}c_j E(Rz)^j\).
So each coefficient on the support of \(W^k\) is at most \(-c_k\) times the corresponding coefficient of \(W^k\), since \(kJ_0<n\) eventually.
We compare these coefficients with an analytic square root.

For the zeros \(\omega\) of \(Y\) in the open unit disk form
\[
             I(z)=\prod_\omega\frac{1-z/\omega}{1-\bar\omega z},
             \qquad U=\sqrt{Y/I},\qquad U(0)=1.
\]
There are at most \(K\) factors and \(e^{-2m}\le|\omega|<1\), by the exclusion up to \(r^2\).
The function \(U\) is holomorphic in the disk, and \(Y/I\) is continuous on its closure.
On the circle \(|I|=\prod|\omega|^{-1}\ge1\).
Integrating \(|U|^2=|Y/I|\) on inner circles and taking the limit, Parseval and (6) give
\[
         \sum_{j\ge0}|[z^j]U|^2\le\int |Y|\,d\nu
                                \le1+\|W\|_2+o(1),                 \tag{8}
\]
where \(\nu\) is probability arclength.

Set \(\rho=e^{-3m}\) and write \(\Lambda=\log I\) near zero with zero constant term.
For \(j\ge1\) the expansion of each factor gives
\[
 |[z^j]\Lambda(\rho z)|
       \le K\frac{\rho^j(e^{2mj}-e^{-2mj})}{j}
       \le4Km e^{-mj}.
\]
Thus on the unit circle the supremum of \(|\Lambda(\rho z)|\) is \(O(K)\) and its square mean norm is \(O(K\sqrt m)\).
From \(|e^v-1|\le |v|e^{|v|}\),
\[
                  \|\sqrt{I(\rho z)}-1\|_2
                    \le \sqrt m\, e^{o(L)}                         \tag{9}
\]
for the branch starting at one.
By Cauchy–Schwarz on the convolution with \(U(\rho z)\), the coefficient difference between \(\sqrt Y\) and \(U\) up to \(kJ_0\) is at most \(\sqrt m\, e^{o(L)}\) at each index.
Indeed \(W(1)\le e^{o(L)}\) in (8) and the loss in returning from radius \(\rho\) is at most \(e^{3kT}\).
Pair the coefficients with the nonnegative coefficients of \(W^k\).
By (6) the error is at most \(\sqrt m\,e^{o(L)}W(1)^k=o(1)\).
Therefore
\[
        c_k\|W^k\|_2^2\le
          \big(1+\|W\|_2+o(1)\big)^{1/2}\|W^k\|_2+o(1).
\]
Since \(b_j^2\ge b_j\) and \(R^2=r\) we have \(\|W\|_2^2\ge1-o(1)\) by (6).
Also \(\|W^k\|_2\ge\|W\|_2^k\) by convexity, proving (7).

<a id="collision"></a>
## A uniform excess from ordered pairs

At \(k=1\), (7) bounds \(\|W\|_2\).
Consequently
\(\limsup\|W^k\|_2\le C/c_k\) for each fixed \(k\) with the same \(C\).
The ratio \(c_{k+1}/c_k=(k-1/2)/(k+1)\) tends to one.
Taking powers as above and then letting \(k\to\infty\) gives \(\limsup\|W\|_2\le1\).
In particular
\[
               \sum_{j\le J_0}(b_j^2-b_j)r^j=o(1).
\]
Write \(v_j=b_j^2 r^j\) for the retained indices.
Every \(j\) with \(b_j\ge2\) now has \(v_j=o(1)\) uniformly.
If \(b_j=1\) then \(j\ge h\), so
\[
           v_j\le\min(1-\delta,\delta+o(m^2))\le1/2+o(1)
\]
by (5).
Thus the two orders of each distinct pair force
\[
  \|W^2\|_2^2\ge 2\left(\sum_j v_j\right)^2-\sum_j v_j^2
                      \ge 3/2-o(1).
\]
All additional coincidences of sums only increase the left side.
But \(\|W^{2k}\|_2\ge\|W^2\|_2^k\), contradicting the subexponential bounds from (7).
This proves (3).

<a id="applications"></a>
## Power series and reciprocal polynomials

For any fixed \(B>0\), suppose \(0\le a_j\le B(1+j)^B\) are integers for all \(j\ge1\).
If \(1-\sum_{j\ge1}a_j z^j\) vanishes at \(r=e^{-m}\), (3) applies as \(m\to0^+\).
The boundary bound follows by increasing the exponent \(B\) to an integer and summing the differentiated geometric series.
One can take \(n\) arbitrarily large, padding a finite list with zeros.
For example for \(1<\beta=e^m<2\) the [greedy expansion](Yin_C_G0917_v164.md#statement) starts at \(x_0=1\) and sets
\(a_j=\lfloor\beta x_{j-1}\rfloor\), \(x_j=\beta x_{j-1}-a_j\).
The digits are zeros and ones and the remainder after \(j\) digits at \(r=1/\beta\) is \(r^j x_j\to0\).
This count does not identify the additional zeros as algebraic conjugates.
The [more localized disk test](Yin_C_G0917_v162.md#statement) imposes a spacing condition.
Here no spacing between digits is required.

In particular, let \(F\) be a monic reciprocal integer polynomial of degree \(N\) with exactly one zero in the open disk, a positive real root \(r=e^{-m}\).
Assume
\[
 |[z^j]F|\le B(1+j)^B\quad (0\le j\le N),\qquad
                   \sum_{i=0}^j [z^i]F\le0
             \quad (1\le j\le\lfloor(N-1)/2\rfloor).
\]
Then \(m\) is bounded away from zero in terms of \(B\).
Indeed the minimal polynomial of \(1/r\) has degree \(2\le d\le N\) by integrality and the unit constant term.
It has logarithmic measure exactly \(m\) since \(F\) has just one root outside the circle.
By [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) we have \(m>2/\log^3(3N)\).
So if \(m\to0\), taking \(n=\lfloor(N-1)/2\rfloor\) gives \(mn/L\to\infty\).
Now \(G=F/(1-z)\) satisfies (1) and (2) by the coefficient bounds and the signs of the partial sums.
Its sole disk root contradicts (3).

For the [derivative recurrence](Yin_C_G0980_v5.md#recurrence) take \(d_j=-a_j\) for \(j>0\) with the same polynomial bound on \(a_j\).
Through degree \(n\), the partial sums of the coefficients of \(F=(1-z)P_d-z^{n+1}\) are exactly \(d_j\).
The bound on the coefficients of \(F\) follows by taking differences, allowing an increase of \(B\).
Thus the [circle condition](Yin_C_G0980_v5.md#circle) rules out any sequence with logarithmic measure tending to zero.
In particular for bounded digits and increasing first index of a nonzero digit, (4) of the recurrence and its measure estimate make the circle condition impossible eventually.
The theorem gives no guarantee that a general Salem polynomial satisfies the signs or the growth bound.

## Assessment history

### Decision zeros

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:14 |
| status | proved |
| reason | I accept the logarithmic lower bound with multiplicities and the consequences for long nonpositive integer prefixes. The analytic bound is a hypothesis, and the zeros of a digit series need not be identified with roots of a minimal polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Zero count](#statement) | All hypotheses, multiplicities, uniform liminf for fixed \(a,A\) allowed coefficient growth and the stated applications. |
| argument | [Propagation](#real) | Tail, exclusion, normalization, disk factors, Fourier bounds and the retained factor \(\delta\). |
| argument | [Deletion](#deletion) | Integrality, (5), choice of cutoff, both tails and formal and uniform parts of (6). |
| argument | [Square root](#square) | All of (7)–(9), boundary zeros, branch, convolution, pairing and division for each fixed \(k\). |
| argument | [Collisions](#collision) | Order of limits, uniform weight cap, ordered pairs and the final contradiction. |
| argument | [Applications](#applications) | Series, greedy digits, reciprocal polynomials, growth and sign restrictions, circle obstruction and delayed lists. |
| support | [Logarithmic scale](Yin_C_G0980_v5.md#upper) | Rescaling and range of the earlier mass test for comparison only. |
| support | [Bounded scales](Yin_C_G0980_v5.md#lower) | Logarithmic coefficient test on fixed bounded scales for comparison only. |
| dependency | [Fourier estimate](Yin_C_G0917_v36.md#reflection) | Positive frequencies of a real part bounded above on a circle. |
| support | [Greedy convention](Yin_C_G0917_v164.md#statement) | Initial value, digits and iteration only. |
| support | [Localized disk](Yin_C_G0917_v162.md#statement) | Spacing hypothesis and localization for comparison only. |
| dependency | [Height](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the exterior unit, degree factor and strict bound. |
| dependency | [Recurrence](Yin_C_G0980_v5.md#recurrence) | Signed lists, formula (2), coefficients and delayed bounded limit from (3)–(4). |
| dependency | [Circle condition](Yin_C_G0980_v5.md#circle) | Stability, measure bound, trace signs and the unique positive disk root in (5)–(6). |
| dependency | [Reciprocal sum](Yin_C_G0980_v1.md#construction) | Stable input with positive delays and degree-independent upper bound used in the recurrence. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and the one-variable root formula. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered means for the zero-free factors in the reciprocal sum bound. |
| review | [R2687](../audits/reviews/Yin_R_G2687_v1.md#finding) | Independent check of propagation, the square root comparison, coefficient collisions, applications and input scope. |

## Current assessment

[Selected decision](#decision-zeros)
