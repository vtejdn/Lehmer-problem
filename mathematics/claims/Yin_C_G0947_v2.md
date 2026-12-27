---
author: Yin
---

# Recovering the roots near an endpoint from a high derivative

<a id="origin"></a>
## The critical value left by two inverse moments

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S36](../strategies/Yin_S_G0036.md#mixed).
The [comparison of two inverse moments](Yin_C_G0947_v1.md#statement) excludes a completion when the constant in the displacement exceeds one half.
A strategy delegate also proposed inverting the logarithmic derivative to compare a positive moment representation with a local primitive.
For an actual polynomial with all its roots to one side of the endpoint we can use real arguments throughout.
The exact recurrence determines the whole limiting sum of reciprocals in the complement of the interval.
This gives a stronger obstruction for every fixed positive displacement.

<a id="statement"></a>
## The endpoint transform

Take integers \(k=k(n)\to\infty\), \(k=o(n)\), and let \(\delta=k/n\).
Let \(S\) be a real monic polynomial of degree \(n\) with all roots in \([-2,\infty)\).
For \(0\le i\le k\) use the multisets of roots of \(S^{(i)}\), with multiplicity, and put
\[
        r(\xi)=\frac{2+\xi}{\delta^2},\qquad
        G_i(w)=\frac1k\sum_{S^{(i)}(\xi)=0}\frac1{w+r(\xi)}
                  \qquad(w>0).
\]
All \(r(\xi)\ge0\) by Rolle's theorem.
Suppose for a fixed \(a\ge0\) that
\[
                   G_k(w)\longrightarrow\frac1{2\sqrt{w+a}}
                                \quad\text{for every } w>0.             \tag{1}
\]
Then
\[
       \boxed{\quad G_0(z)\longrightarrow
              \frac1{2(\sqrt{z+a+1}-1)}\quad\text{for every } z>0.\quad} \tag{2}
\]
If \(a>0\), the multiplicity \(l\) of \(-2\) in \(S\) satisfies \(l=o(k)\).
Consequently no such sequence with \(a>0\) can be integral and satisfy, for a fixed \(A>0\),
\[
 \begin{gathered}
   q(X)=\frac{S^{(k)}(X)}{k!\binom nk},\qquad I=[-2,-2+A\delta^2],\\
   \#\{\xi\in I:q(\xi)=0\}\ge k,\qquad
          \log\max(1,\sup_I|q|)=o(k\log(n/k)).
 \end{gathered}                                                         \tag{3}
\]
Here and below the root count includes multiplicities and logarithms are natural.

In particular take the [divided derivative prescription of C947 v1, (1) and (3)](Yin_C_G0947_v1.md#statement) with the same \(n,k,T,D,\epsilon\) hypotheses but
\[
            \rho=1-C\delta^2,\qquad C>0\ \text{arbitrary and fixed}.
\]
For sufficiently large \(n\) there is no monic integral completion with every root at least \(-2\).
This includes \(C=1/2\).

<a id="recursion"></a>
## A backward step using real roots

The polynomial \(S^{(i)}(-2-\delta^2 w)\) is a nonzero constant times the product of the linear factors \(w+r(\xi)\) at level \(i\).
Its logarithmic derivative is \(k G_i(w)\), and its derivative is proportional to the polynomial at the next level.
Differentiating the product of the polynomial and its logarithmic derivative yields
\[
                G_{i+1}(w)=G_i(w)+\frac{G_i'(w)}{kG_i(w)}.              \tag{4}
\]
These functions are positive and decreasing in \(w>0\).
For \(w\ge c>0\) their derivative bounds give
\[
  0\le G_i(w)-G_{i+1}(w)\le\frac1{kw},\qquad
     |G_i'(w)|\le G_i(w)/w,\qquad G_i''(w)\le2G_i(w)/w^2 .
\]
Thus \(G_k(w)\le G_i(w)\le G_k(c)+1/c\) on this half-line.
Also \(G_k(w)\ge(c/w)G_k(c)\) there by termwise comparison.

Start with \(w_k=c>0\) fixed and put
\[
                 w_i=w_{i+1}+\frac1{kG_i(w_{i+1})},
                                     \qquad i=k-1,\ldots,0.
\]
By the lower bound,
\[
           w_i\le w_{i+1}\left(1+\frac1{kcG_k(c)}\right),\qquad
            c\le w_i\le c\exp(1/(cG_k(c))).
\]
From (1), all arguments stay in a fixed compact subinterval of the positive real line, and the functions on that interval are bounded above and away from zero uniformly in \(i\).
Taylor's formula at \(w_{i+1}\), using the bound for \(G_i''\) and (4), now gives
\[
                  G_i(w_i)=G_{i+1}(w_{i+1})+O_{a,c}(k^{-2}).
\]
Hence \(G_i(w_i)=G_k(c)+O_{a,c}(k^{-1})\) uniformly.
The same is true of \(G_i(w_{i+1})\) by the first derivative bound.
Summing the increments proves
\[
     w_0=c+1/G_k(c)+O_{a,c}(k^{-1})\longrightarrow z=c+2\sqrt{c+a}.
\]
By the derivative bound for \(G_0\) and the estimate at \(w_0\), we have \(G_0(z)\to1/(2\sqrt{c+a})\).
Now \(z+a+1=(1+\sqrt{c+a})^2\), and these \(z\) cover \(z>2\sqrt a\).
This proves (2) in that range.

<a id="limit"></a>
## Identifying the displaced mass

The following positive measure on the nonnegative axis gives the right side of (2).
Put one unit atom at \(a\), and add the image of
\[
                        \frac{t^2}{\pi(1+t^2)}\,dt,\qquad 0<t<\infty,
\]
under \(t\mapsto a+1+t^2\).
Call the sum \(\nu\).
For \(z>0\) put \(s=\sqrt{1+z+a}\).
Partial fractions and the integral of \(1/(1+t^2)\) give
\[
 \int\frac{d\nu(r)}{z+r}
   =\frac1{z+a}+\int_0^\infty
                    \frac{t^2\,dt}{\pi(1+t^2)(s^2+t^2)}
   =\frac1{z+a}+\frac1{2(1+s)}
   =\frac1{2(s-1)} .
\]

Let \(\nu_n\) have weight \(1/k\) at each \(r(\xi)\) for \(S\).
Fix \(b>2\sqrt a\).
Push the measures \((b+r)^{-1}d\nu_n(r)\) and \((b+r)^{-1}d\nu(r)\) to the compact interval \([0,1/b]\) by \(u=(b+r)^{-1}\), obtaining \(\omega_n,\omega\).
Their masses are bounded since \(G_0(b)\) converges.
For \(|h|<b-2\sqrt a\), the integrals of \((1+hu)^{-1}\) against \(\omega_n\) converge to that against \(\omega\) by the result at \(b+h\).
Each such integral has its convergent power series in \(-h\) with coefficients the successive moments, by the geometric series.
All moments converge to those of \(\omega\).
Indeed from any subsequence select a diagonal further subsequence on which every moment converges, using the common bound \(O(b^{-i})\) in order \(i\).
The same bound permits passing to the limit in the series by uniform tail control for each \(|h|<b-2\sqrt a\).
Equality of the resulting series on an open interval about zero forces equality of every coefficient by successively subtracting the constant and dividing by \(-h\).

It follows that integrals of continuous functions on this compact interval converge.
For completeness, after rescaling to \([0,1]\), a continuous function \(f\) is uniformly approximated by the polynomials
\[
                  \sum_{j=0}^N f(j/N)\binom Nj t^j(1-t)^{N-j}.
\]
The weights sum to one and their second moment about \(t\) for the variable \(j/N\) is \(t(1-t)/N\) by the binomial identity.
Use uniform continuity within a fixed distance of \(t\) and this second moment bound outside that distance, then let the distance decrease.
Uniform approximation suffices because the masses are bounded.
In particular \(u\mapsto(1+(z-b)u)^{-1}\) is continuous there for every \(z>0\).
Its integrals prove (2) on the full range.

The same convergence gives a more precise count.
For any fixed \(0<\epsilon<1\),
\[
             \frac1k\#\{\xi:S(\xi)=0,\ |r(\xi)-a|<\epsilon\}
                                    \longrightarrow 1 .               \tag{5}
\]
Indeed sandwich the indicator on \(r\ge0\) between two continuous piecewise linear functions with bounded support, one rising to one at \(a\) and supported inside the indicated interval, the other equal to one there and supported where \(|r-a|<1\).
Both have integral one against \(\nu\).
For each such function \(f\), integrate \(f(1/u-b)/u\), defined as zero at \(u=0\), against \(\omega_n\).
This is a continuous test and recovers the integral of \(f\) against \(\nu_n\).
Thus the count follows also when \(a=0\).

For \(a>0\) the simpler estimate \(l/k\le zG_0(z)\) and (2) give \(l/k\to0\) by taking \(z\downarrow0\) after the sequence limit.
Under (3) the [integer interpolation argument of C947 v1](Yin_C_G0947_v1.md#lower) would give \(l/k\ge1/2-o(1)\).
This proves the exclusion.

<a id="application"></a>
## Applying the real inversion to a divided derivative

For the proposed family the [phase argument](Yin_C_G0947_v1.md#phase) and [local supremum estimate](Yin_C_G0947_v1.md#size) apply unchanged to every fixed \(C>0\).
In detail they use \(0<\rho<1,\ -M\log\rho=O_C(k^2/n),\ \operatorname{arcosh}(1/\rho)=O_C(\delta)\), where \(M=n-k-1\).
The sign alternation only requires the displacement and \(T-2\) bounds there and the two bounds on \(D\).
Thus there is one exterior root above two and one root of the form \(-2\rho\cos t\) in each of \(M\) consecutive angular cells partitioning \([0,\pi]\) with lengths \((1+o(1))\pi/M\) uniformly.
The first \(k\) cells lie in \(0\le t\le 2\pi\delta\) eventually, giving (3) with \(A=2C+4\pi^2\).
The supremum bound uses the coefficient bound and \(M\delta=O(k)\), independent of any strict comparison of inverse moments.

For each fixed \(w>0\) apply the [monotone integral comparison](Yin_C_G0947_v1.md#size) to
\[
                f(t)=\frac{\delta^2}{2+\delta^2w-2\rho\cos t}.
\]
Its maximum is \(1/(w+2C)\).
The error of the weighted Riemann sum is bounded by the maximum mesh times this maximum, and replacement of the cell widths by \(\pi/M\) changes that sum by a relative \(o(1)\).
The mean is \(\delta^2/\sqrt{(2+\delta^2 w)^2-4\rho^2}\) by the same elementary integral.
After multiplication by \(M/k\), the mesh error is \(O_w(1/k)\), the exterior root contributes \(O_w(1/k)\) to \(G_k(w)\), and
\[
           \frac{M}{k}\frac{\delta^2}
                   {\sqrt{(2+\delta^2 w)^2-4(1-C\delta^2)^2}}
                        \longrightarrow\frac1{2\sqrt{w+2C}} .
\]
This proves (1) with \(a=2C>0\), completing the application.

<a id="limits"></a>
## The case of zero displacement

For \(a=0\) the mass in (5) lies at the original endpoint in the limit.
The argument gives no contradiction between this count and the integer lower bound for \(l\).
In particular it gives no uniform exclusion as the displacement constant tends to zero.
It addresses actual completions with the required real roots.
It gives no decision for the more general positive moment condition with arbitrary weights.

## Assessment history

### Decision displaced-mass

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:43 |
| status | proved |
| reason | I accept (2), (5) and the exclusion under (1) and (3), including the stated application for every fixed positive C, after R2395. I checked the compact interval for the backward recurrence, the accumulated error and the passage to the positive measure by the bounded moments. The upper count at the original endpoint follows by taking the sequence limit first. The binomial approximation is Bernstein's uniform approximation on the closed unit interval as identified in Enc26 at the opening formula and convergence sentence. The proof gives the estimate directly. Zero displacement and arbitrary positive moment weights remain outside the exclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C947 v2](#statement) | Recovering the full limiting endpoint transform from a high derivative and excluding actual integral completions under positive displacement. |
| argument | [Real backward steps](#recursion) | Uniform estimates at moving points and identification away from the interval. |
| argument | [Displaced mass](#limit) | Integral representation, polynomial approximation and the exact limiting count. |
| argument | [Divided derivative](#application) | Verification of the scaled limiting assumptions. |
| argument | [Zero displacement](#limits) | Why no contradiction follows in that limit. |
| dependency | [C947 v1](Yin_C_G0947_v1.md#statement) | The prescribed polynomial and parameters. |
| dependency | [C947 v1](Yin_C_G0947_v1.md#lower) | The integer lower bound. |
| dependency | [C947 v1](Yin_C_G0947_v1.md#phase) | Root counts from phase cells. |
| dependency | [C947 v1](Yin_C_G0947_v1.md#size) | The local supremum and monotone integral argument. |
| support | [Enc26](../audits/literature/Enc26/readme.md#uniform) | Attribution for Bernstein approximation in the proof of (5), proved here by the binomial variance. |
| review | [R2395](../audits/reviews/Yin_R_G2395_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-displaced-mass)
