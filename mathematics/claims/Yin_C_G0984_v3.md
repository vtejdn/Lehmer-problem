---
author: Yin
---

# All two-coordinate product inequalities on one clustered reciprocal list

<a id="statement"></a>
## Separation, moments and products

On 29 December 2026 UTC I investigated [the tests on a single list](../strategies/Yin_S_G0060.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The earlier [sample with exact interpolation](Yin_C_G0910_v14.md#statement) imposes a finite prefix of power sums and values in cyclotomic fields.
Here I impose small individual angular sums, a separation estimate for arbitrarily many coordinates and clusters whose sizes grow as the logarithm of the degree.
The [random list with two exterior roots](Yin_C_G0983_v3.md#statement) gives averaged product inequalities.
We will use just one exterior root and a single deterministic list for all the tests.

Use angles in turns, \(e(t)=\exp(2\pi i t)\), \(f(t)=\log|1-e(t)|\) and
\[
 K_m(t)=\log|\Phi_m(e(t))|,\qquad
 \Phi_m(X,Y)=\prod_{\operatorname{ord}\xi=m}(X-\xi Y),\qquad \Phi_m(X)=\Phi_m(X,1).
\]
Here \(\Phi_m\) denotes the [homogeneous cyclotomic polynomial](Yin_C_G0975_v2.md#integer) or its ordinary monic specialization as indicated.

Fix \(0<s<1\), \(B\ge1\).
Let \(n\) tend to infinity and \(l=2^h\) be the largest power of two at most \(\kappa\log n\), with a sufficiently small absolute \(\kappa>0\).
Put \(D=2nl,\ d=D+2,\ b=d/2\).
There are \(b\) representatives
\[
           x_0=\exp s,\qquad x_j=e(t_j)\quad (1\le j\le nl)
\]
giving the real reciprocal polynomial \(P(z)=\prod_{i=0}^{b-1}(z-x_i)(z-x_i^{-1})\) of logarithmic Mahler measure \(s\), with all of the following properties.
The constants and thresholds may depend on \(s,B\).

* For every nonzero \(v\in\mathbb Z^{nl}\), \(r=\#\{j:v_j\ne0\}\), \(A=\|v\|_\infty\),
\[
             \left|1-\prod_{j=1}^{nl}x_j^{v_j}\right|\ge(dA)^{-10r}.             \tag{1}
\]
* The individual angular sums satisfy
\[
            \max_{1\le k\le d^{1000}}\left|\sum_{j=1}^{nl} x_j^k\right|
                           \ll\sqrt d(\log d)^2.                                   \tag{2}
\]
* The \(nl\) angles lie in \(n\) consecutive cells of lengths between \(1/(2n)\) and \(2/n\), with \(l\) points per cell.
In each cell the points have a cover by \(O(2^j)\) intervals of length \(O(3^{-j}/n)\) for every \(0\le j\le h\), with absolute constants.
* For all positive integers \(a,c,m\), with \(M=\max(a,c)\),
\[
 \begin{split}
 R_m &=\sum_{P(x)=0}\log|\Phi_m(x)|\ge B+\tfrac s2\varphi(m),\\
 H_{a,c,m}
  &=\frac1d\sum_{i\ne j}\sum_{\varepsilon,\eta=\pm1}
       \log|\Phi_m(x_i^{\varepsilon a},x_j^{\eta c})|\\
  &\ge B+\log(2Mm)+\tfrac s2 M\varphi(m).
 \end{split}                                                                       \tag{3}
\]
The sum uses ordered pairs of distinct labels \(0\le i,j<b\).
In particular both contributions from opposite representatives of a single inverse pair are excluded here.

<a id="sample"></a>
## Sampling with several related points per cell

Take the [density with small individual coefficients](Yin_C_G0984_v2.md#statement) for \(n,l,D\) as above, \(C=1\) and a fixed margin \(B_0\ge B+10\) to be increased in terms of \(s,B\).
Use \(w\) for the density and \(\beta_k\) for \(D\) times its \(k\)-th Fourier coefficient.
Partition the circle starting at zero into \(n\) cells of mass \(1/n\) for \(w\).
Write \(\psi_i:[0,1]\to I_i\) for the increasing quantile function of the conditional law in the \(i\)-th cell.
Since \(1/2\le w\le 3/2\), the cells have the asserted lengths and \(2/(3n)\le\psi_i'\le2/n\).

Use the [finite ternary sets](Yin_C_G0983_v3.md#law) in the quantile coordinate.
For \(\gamma\in\{0,1\}^h\) take the angles
\[
  t_{i,\gamma}=\psi_i\!\left(\left\{T_i+
        \tfrac14\sum_{j=1}^h 2\gamma_j3^{-j}+u_{i,\gamma}\right\}\right),
\]
with braces for fractional part, independent uniform \(T_i\) on \([0,1]\) and independent uniform \(u_{i,\gamma}\) on \([0,3^{-h}/16]\) independent of the \(T_i\).
Number these angles in any fixed order as \(t_1,\ldots,t_{nl}\).
Each has the stated conditional distribution in its cell.
Fixing a prefix of \(j\) digits gives at most two intervals in quantile coordinates of lengths \(O(3^{-j})\), proving the covering assertion.
If two words first differ at \(j\), their separation within the same cell in turns is at least an absolute constant times \(3^{-j}/n\) by the same separation in quantile coordinates and the derivative bound.
In particular the average of \(f(t-t')\) over ordered distinct positions of a given cell is at least \(-\log n-O(1)\), since the fraction of such pairs first differing at \(j\) is at most \(2^{1-j}\).

Conditionally on everything except a single \(u_{i,\gamma}\), the corresponding angle has density \(O(n3^h)\le d^2\) for large \(n\).
Any nonzero integer multiple, translated arbitrarily, also has this density bound modulo one.
Hence the probability of failing (1) is at most
\[
           O\left(\sum_{r\ge1}\sum_{A\ge1}
                     (2d A)^r d^2(dA)^{-10r}\right)=o(1).
\]
Here we used \(r\) nonzero entries, conditioning on the offset belonging to any one of them.

For (2) the expectation of the sum is \(\beta_k/2\) by evenness and the cell masses.
The independent cell sums have real and imaginary parts bounded by \(l\) in absolute value.
Each centered real part therefore has exponential moment at parameter \(u\) at most \(\cosh(2lu)\le\exp(2l^2u^2)\), by the linear upper bound for the exponential between \(-2l\) and \(2l\).
The same holds for imaginary parts.
Multiplication over cells and the exponential Markov bound give absolute fluctuations \(O(l\sqrt{n\log d})\) in both parts with probability \(1-O(d^{-1002})\) for each frequency, taking a sufficiently large constant.
Use the union bound and the maximum coefficient estimate of [the density construction](Yin_C_G0984_v2.md#statement).
This proves (2) with probability tending to one.

<a id="deviations"></a>
## Deviations for the single and paired sums

In the rest of the proof use
\[
  K_m(t)=\sum_{v\mid m}\mu_{\rm ar}(m/v) f(vt),\qquad
  \tau(m)\ll m^{1/100},\qquad \varphi(m)\ge m/\tau(m),
\]
where \(\mu_{\rm ar}\) is the Möbius function and \(\tau\) counts divisors, by [the circle identities](Yin_C_G0910_v13.md#notation) and [divisor bounds](Yin_C_G0910_v13.md#identities).
The identity holds away from the finite set of singularities of the component terms.

We work with the \(l\) lists indexed by the words, each containing one angle from each cell.
Within a cell the lists may be dependent.
For the paired sum first consider just the ordered pairs in different cells and use normalization \(1/D\) in place of \(1/d\).
Use the [simultaneous sampling bounds](Yin_C_G0984_v1.md#simultaneous) with \(\alpha=1/10\), \(p=32\), converting turns to radians.
For the single sum on the \(D\) circle positions the norm in \(L^p\) of the supremum of its absolute deviation from its mean divided by \(m^{3/5}\tau(m)\) is \(O(l)\).
Indeed the two signs contribute equally, every divisor \(v\) has \(v^{3/5}\le m^{3/5}\), and we use the triangle inequality over the lists.
For the normalized sum in different cells the same bound, with divisor \((Mm)^{3/5}\tau(m)\) and supremum over all three indices, is \(O(l n^{-1/10})\).
Here each term in the Möbius sum uses powers \(av,cv\).

Consequently one can take these two suprema to be at most \(C_1l\) and \(C_1ln^{-1/10}\) for a sufficiently large fixed \(C_1\) at the same time as (1) and (2), by Markov's inequality.
Fix such a sample.
The two errors are respectively \(o((\log n)^2 m^{7/10})\) and \(o(M\varphi(m))\), uniformly.
Thus the single sum over circle positions agrees up to the stated error with
\[
           D\int K_m(t)w(t)\,dt=P_w[m].
\]

For \(u\ge s\) and any real angle \(t\),
\[
                \left|\log|\Phi_m(e^{-u}e(t))|\right|\le
           C_s:=\sum_{v\ge1}-\log(1-e^{-sv})<\infty .                              \tag{4}
\]
Indeed factor into \(1-X^v\) using Möbius inversion, bound each absolute logarithm by \(-\log(1-e^{-sv})\), and use geometric convergence.
Thus the two real roots contribute at least \(s\varphi(m)-2C_s\) to \(R_m\), by taking out the larger modulus at each primitive rotation.
This proves the first inequality of (3) for large \(n\) by [the linear inequality for the density](Yin_C_G0984_v2.md#statement).

<a id="within"></a>
## Replacing the terms in one cell

Put \(Q=Mm\).
In the paired sum for circle positions with normalization \(1/D\), consider the reference value obtained by using independent conditional points for every ordered pair of positions before taking signs, now including every diagonal position as well.
Using expectations for this reference value gives
\[
             D\iint K_m(at-cu)w(t)w(u)\,dt\,du=G_w(a,c;m),
\]
since all cells have equal mass, and both signs preserve the overall law.
By independence across cells and the deviation estimate, only the replacement of the terms inside each cell remains.
Here we compare two quantities.
The actual value uses distinct positions of that cell and both signs in each variable.
The reference value uses all ordered pairs of positions inside the cell, with fresh independent samples also for equal positions.
The sum of the numbers of terms on either side over all cells is \(O(Dl)\).

First suppose \(Q>n^{1/10}\).
For distinct positions the absolute value of each actual logarithm with conductor \(m\) is \(O(\tau(m)\log(dQ))\), by (1) with support two for every divisor term.
For independent points from one cell, any linear combination of their angles with nonzero integer coefficients has density \(O(n)\) by conditioning on the second and using preservation of Haar measure by multiplication.
Hence the expected absolute logarithm for \(f\) is \(O(\log n)\), by integrating the tail bound \(\min(1,O(n)e^{-t})\) for the negative part.
The entire normalized correction therefore costs
\[
              O\big(l\tau(m)\log(dQ)\big)=o(M\varphi(m)).
\]

Suppose \(Q\le n^{1/10}\) and fix signs with \(\varepsilon a\ne\eta c\).
For \(v\mid m\), write \(u=v(\varepsilon a-\eta c)\ne0\).
For either type of pair in the same cell, the argument of \(f\) at this divisor is within \(4Q/n\) of \(ut\) for any \(t\) of that cell.
Call a cell exceptional if some such \(ut\) lies within \(\lambda=\sqrt{Q/n}\) of an integer.
Its entire image is then within \(2\lambda\) of an integer for large \(n\), so the fraction of exceptional cells is \(O(\lambda)\) by the density bound for \(w\).
On all other cells the error in using \(f(ut)\) instead is \(O(Q/(n\lambda))=O(\lambda)\) by the derivative estimate.

On exceptional cells use the preceding \(O(\log n)\) bound for each actual or expected divisor term in this range, including the conditional mean of \(f(ut)\).
The latter bound follows again from density \(O(n)\).
Thus, averaging cells equally, for any two distinct fixed words in the actual sum, and for any two words in the reference sum, the term agrees with
\[
                  \int f(ut)w(t)\,dt
\]
up to \(O(\lambda\log n)\), with expectation understood for the reference sum.
This integral is \(O(D^{-1/2}(\log n)^2)\) by the [Fourier identity](Yin_C_G0910_v13.md#identities), (1) of [the density construction](Yin_C_G0984_v2.md#statement) and the harmonic sum over the frequencies.
It follows that the whole contribution in each sum from these signs is
\[
           O\big(l\tau(m)(\lambda\log n+D^{-1/2}(\log n)^2)\big)=o(1).
\]

<a id="equal"></a>
## Equal powers

It suffices for equal powers to consider \(a=c=1\), as we will see below.
For \(m\le n^{1/10}\) and equal signs, first take \(m>1\).
Over each cell the difference of the arguments is at most \(2/n\) in turns, so the actual and reference kernels both equal
\[
                   \log|\Phi_m(1)|+O(m\varphi(m)/n)
\]
by differentiation since every primitive angle stays at distance at least \(1/m\) from zero modulo one.
The actual sum has \(2nl(l-1)\) terms for these signs and the reference sum has \(2nl^2\).
Thus the correction with normalization \(1/D\) is
\[
                   -\log|\Phi_m(1)|+o(1)\ge-\log m-o(1).
\]
Indeed \(\prod_{v\mid m,\,v>1}|\Phi_v(1)|=m\) and each factor is a positive integer in absolute value.

For \(m=1\) and these signs, the average actual logarithm in each cell is at least \(-\log n-O(1)\) by the [word separation](#sample), while the reference mean is at most \(-\log n+O(1)\) by the cell length bound.
The correction is at least \(\log n-O(l)\) with an absolute constant.
Choose \(\kappa\) sufficiently small for this to be at least \(\tfrac12\log n\).
It tends to infinity and \(|G_w(1,1;1)|\) stays bounded.

<a id="complete"></a>
## Completing the list

To restore the real pair to the sum over distinct labels, each circle root gives interactions with both real roots in both orders.
For power \(a\) on the real roots and \(c\) on the circle, the two logarithms together contribute at least \(as\varphi(m)-2C_s\) by (4), and the reverse assignment gives at least \(cs\varphi(m)-2C_s\).
Hence for \(a\ne c\) or \(a=c=1\), outside \(a=c=m=1\), the [quadratic inequality for the density](Yin_C_G0984_v2.md#statement) and all preceding error estimates give
\[
  \frac dD H_{a,c,m}\ge 2B_0+2\log(2Mm)-\log m-4C_s
                   +(7s/8-o(1))M\varphi(m).
\]
Choose \(B_0\ge B+10+4C_s\).
Since \(d/D=1+2/D\) and \(\log(2Mm)\ll M\varphi(m)\), this implies the second bound of (3).
At \(a=c=m=1\) it follows directly from the gain tending to infinity above.

Finally
\[
         \Phi_m(X^a,Y^a)=\prod_{v:\ v/(v,a)=m}\Phi_v(X,Y)
\]
by taking all the preimages of the primitive roots, where \((v,a)\) denotes the greatest common divisor.
The indices include \(am\), and their totients sum to \(a\varphi(m)\).
Adding the inequalities for \(H_{1,1,v}\) completes the equal power cases.
All inequalities hold for one list, and no coefficient integrality has been used.

## Assessment history

### Decision clustered

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:19 |
| status | proved |
| reason | I accept the simultaneous estimates on one list. The separate contribution of points in the same cell preserves the margin even for equal powers and order one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [List](#statement) | All quantifiers, degree, measure, separation, powers, covers and both ordered product bounds. |
| argument | [Sample](#sample) | Masses, quantiles, word offsets, all vector supports and the finite frequency union. |
| argument | [Deviations](#deviations) | Simultaneous selection, divisor weights, both normalizations, (4) and the single inequality. |
| argument | [Same cell](#within) | Reference law, both ranges of \(Q\), phase densities, exceptional cells and Fourier bound. |
| argument | [Equal powers](#equal) | Counts, derivative bound, integer values at one and absolute gain for conductor one. |
| argument | [Completion](#complete) | Both real interactions, margins, return to \(d\), exceptional triple and factorization for every equal power. |
| dependency | [Sampling hypotheses](Yin_C_G0984_v1.md#statement) | Radian conversion, band, coupling and ordered normalization. |
| dependency | [Moment expansion](Yin_C_G0984_v1.md#moments) | Singleton cancellation and counting norms for the two tuple lengths. |
| dependency | [Cell moments](Yin_C_G0984_v1.md#cells) | Phase density, both slope ranges and integrated squared oscillations. |
| dependency | [Projections](Yin_C_G0984_v1.md#projections) | Independent-copy subtraction and the two Fourier estimates for (7). |
| dependency | [Simultaneous estimates](Yin_C_G0984_v1.md#simultaneous) | Both weighted suprema at \(p=32,\alpha=1/10\) and the coupled-list factor. |
| dependency | [Density](Yin_C_G0984_v2.md#statement) | (1)–(2) for the chosen margin and list length, including the bounded diagonal. |
| dependency | [Linear correction](Yin_C_G0984_v2.md#linear) | Finite inversion and the two conductor ranges. |
| dependency | [Quadratic terms](Yin_C_G0984_v2.md#quadratic) | Matrix margin, number and weights of prime pairs, cancellation and uniform large-index bounds. |
| dependency | [Sign choice](Yin_C_G0984_v2.md#density) | Squared coefficients, mesh and uniform density bounds. |
| dependency | [Circle integrals](Yin_C_G0910_v13.md#notation) | Turns, primitive factors, real moments and the factor \(D\). |
| dependency | [Identities](Yin_C_G0910_v13.md#identities) | Radial limit, Fourier coefficients, divisor and totient estimates. |
| dependency | [Matrix](Yin_C_G0910_v13.md#matrix) | Fixed matrix and primitive difference margins used in v2. |
| dependency | [Prime supply](Yin_C_G0219_v9.md#selection) | Opening binomial estimate for the fixed interval ratio in v2. |
| support | [Cyclotomic convention](Yin_C_G0975_v2.md#integer) | Homogeneous product definition only. |
| dependency | [Ternary offsets](Yin_C_G0983_v3.md#law) | Formula (3), jitter, first differences and number of exterior roots in the comparison. |
| support | [Averaged comparison](Yin_C_G0983_v3.md#statement) | Expectations over whole lists in (1). |
| support | [Interpolation comparison](Yin_C_G0910_v14.md#statement) | Finite trace and cyclotomic residue constraints in (2). |
| support | [Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Complex polynomial root formula with natural logarithms. |
| support | [Bounded sums](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Attribution for independent bounded sums and exponential interpolation in Theorem 2, printed pp. 16 and 22. |
| review | [R2708](../audits/reviews/Yin_R_G2708_v1.md#finding) | Independent check of the selection, close pairs, normalization, uniform ranges and direct inputs. |

## Current assessment

[Selected decision](#decision-clustered)
