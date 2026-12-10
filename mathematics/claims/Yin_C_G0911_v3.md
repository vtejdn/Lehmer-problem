---
author: Yin
---

# Truncated averages of Frobenius resultants and indices of powered orders

<a id="critical-window"></a>
## Critical moments of complete Frobenius resultants on a power orbit

Fix an interval \(0<u<v<\infty\) of total logarithmic Mahler measures.
Let \(\alpha\) be a reciprocal nontorsion algebraic unit for which every positive power has the same degree \(d\) as \(\alpha\).
Write \(m=m(\alpha)=\log M(\alpha)>0\), let \(P_a\) be the minimal polynomial of \(\alpha^a\), and put
\[
 I_\alpha=\{a\in\mathbb Z_{\ge1}:u<am<v\},\qquad N=|I_\alpha|,\qquad
 D_p(\alpha^a)=\prod_{P_a(z)=0}P_a(z^p).
\]
The equality \(m(\alpha^a)=am\) shows that \(I_\alpha\) is the actual power orbit in the prescribed measure interval, indexed by \(N\) consecutive positive integers.
Choose a finite nonempty set \(S\) of primes and numbers \(\lambda_p>0\) with \(\sum_{p\in S}\lambda_p=1\), fixed throughout this interval of exponents.
Define
\[
 X(a)=\min_{p\in S}|D_p(\alpha^a)|^{1/(\lambda_p d)}.
\]
When \(s=|S|\) and \(\lambda_p=1/s\), this is the critical power \(Z(a)^s\) of \(Z(a)=\min_{p\in S}|D_p(\alpha^a)|^{1/d}\).
For a single prime the critical power is one.

For \(N\ge1\), remove any \(j\le N-1\) indices \(E\subset I_\alpha\) and put \(L=N/(j+1)\).
Then
\[
 \frac1N\sum_{a\in I_\alpha\setminus E}\min\{X(a),L\}
             \ \ge\ \log L+\frac1N.                                      \tag{A1}
\]
The lower bound is independent of \(S\) and of the positive weights.
Both can therefore depend on the starting unit, provided they remain fixed as \(a\) runs through its window.
In particular the untrimmed, untruncated equal-weight mean of \(Z^s\) is at least \(\log N+1/N\).

<a id="critical-tail"></a>
### Counting exponents divisible by a common integer

The [power-polynomial digit bound](Yin_C_G0911_v1.md#digits) gives \(|D_p(\alpha^a)|^{1/d}\ge p^{v_p(a)+1}\) simultaneously in \(p\).
Its degree-preserving hypothesis identifies \(P_a\) with the full powered list, and positivity of the height ensures that all the resultants are nonzero.
Define the lower bound supplied by the valuations to be
\[
 W(a)=\min_{p\in S}p^{(v_p(a)+1)/\lambda_p},\qquad
 Q(t)=\prod_{p\in S}p^{\lfloor\lambda_p\log t/\log p\rfloor}
 \quad(t\ge1).
\]
One has \(X(a)\ge W(a)>1\).
The strict inequality \(W(a)>t\) is equivalent to \(Q(t)\mid a\), including when \(\lambda_p\log t/\log p\) is an integer for some \(p\).
In fact \(v_p(a)+1>x\) is equivalent to \(v_p(a)\ge\lfloor x\rfloor\).
Writing \(P_S=\prod_{p\in S}p\) gives
\[
             t/P_S<Q(t)\le t.
\]
Every interval of \(N\) consecutive integers contains at least \(N/Q(t)-1\) multiples of \(Q(t)\).
After deletion of \(j\) indices, the fraction with \(X(a)>t\), measured against the original \(N\), is therefore at least \(1/t-(j+1)/N\).
For \(1\le H\le N/(j+1)\), integration of this tail gives
\[
 \frac1N\sum_{a\in I_\alpha\setminus E}\min\{X(a),H\}
 \ \ge\ 1-\frac jN+\log H-\frac{j+1}{N}(H-1).                         \tag{A2}
\]
Here the contribution below \(t=1\) is exactly \(1-j/N\).
Substituting \(H=L\) proves (A1).
The argument applies to every interval of consecutive positive exponents, independently of its position.

<a id="critical-gap"></a>
### A bounded truncated mean on one interval is equivalent to a positive gap

Fix one interval \((u,v)\) and one set of primes and weights.
Suppose that whenever \(I_\alpha\ne\varnothing\) its untrimmed truncated mean \(N^{-1}\sum_{a\in I_\alpha}\min\{X(a),N\}\) is at most a constant \(K\) independent of \(\alpha\).
Then every integer polynomial \(F\) of positive logarithmic Mahler measure satisfies
\[
       m(F)\ \ge\ \min\{\log2,\log\theta,(v-u)/(1+e^K)\},                \tag{A3}
\]
where \(\theta>1\) is the real root of \(X^3-X-1\).
To see this, take any \(F\) with \(0<m(F)<\min(\log2,\log\theta)\).
An irreducible factor of positive measure supplies an algebraic unit, since a primitive factor with a leading or nonzero constant coefficient of absolute value at least two costs \(\log 2\).
The [power-degree descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) gives a nontorsion unit \(\alpha\) of no larger positive measure whose every power preserves degree.
The [nonreciprocal measure bound](../audits/literature/Smy08/Yin_U002.md#smy08-u002) gives reciprocity.
Counting integers in the open interval \((u/m,v/m)\) yields \(N\ge(v-u)/m-1\), also when \(N=0\).
If \(N\ge1\), (A1) gives \(N\le e^K\), which proves (A3).
For \(N=0\) the interval count already gives \(m\ge v-u\).
Conversely, a positive uniform gap \(c\) gives \(N\le(v-u)/c+1\) for every eligible starting unit, and the truncation at \(N\) bounds every summand by the same finite number.
This proves the equivalence for each prescribed interval, set and weights.

More generally, fix any integers \(0\le j(N)<N\) with \(j(N)=o(N)\), and caps \(H(N)\to\infty\) with \(1\le H(N)\le N/(j(N)+1)\).
It suffices to have a uniform finite upper bound for the mean in (A2) after some choice of at most \(j(N)\) deletions on each sufficiently long window.
Indeed its lower bound is at least \(\log H(N)+1/N\), by \(H(N)(j+1)\le N\).
One may also replace boundedness by a uniform upper bound \(o(\log H(N))\) as \(N\to\infty\).
Either hypothesis contradicts the arbitrarily long actual windows produced by degree descent if the unrestricted Lehmer gap fails.
With the caps, a positive Lehmer gap bounds all such averages directly.
In contrast, an *untruncated* bound quantified over every starting unit would recover the [pointwise sufficient condition](Yin_C_G0911_v1.md#window) for fixed \(S\) and weights.
For a unit \(\beta\) in \((u,v)\), take the starting unit to be \(\beta\) itself.
Its exponent \(a=1\) belongs to a window with \(N\le\lceil v/u\rceil\), so a uniform bound for that full average already bounds \(X(1)\).
The truncated or sufficiently-long-window formulation allows individual large values, and (A1) also permits any prescribed sublinear number of exceptions.

<a id="critical-sharpness"></a>
### The threshold and the best leading coefficient supplied by the valuations

For any interval \(I\) of \(N\ge1\) consecutive positive integers, the number of multiples of \(Q(t)\) differs from \(N/Q(t)\) by at most one.
Integration gives the position-independent comparison
\[
 \left|\frac1N\sum_{a\in I}\min\{W(a),N\}
        -1-\int_1^N\frac{dt}{Q(t)}\right|\le\frac{N-1}{N}.              \tag{A4}
\]
With \(y=\log t\) and fractional part denoted by braces, the integral equals
\[
       \int_0^{\log N}\prod_{p\in S}p^{\{\lambda_p y/\log p\}}\,dy.       \tag{A5}
\]
For fixed \(S\), the choice of weights that makes the best possible logarithmic coefficient in this valuation bound can be given explicitly.
Put \(\gamma_p=\log p/\log P_S\).
The weighted arithmetic-geometric mean inequality gives
\[
       \prod_{p\in S}p^{\{\lambda_p y/\log p\}}
       \le \sum_{p\in S}\gamma_p\,P_S^{\{\lambda_p y/\log p\}}.
\]
Each summand without the coefficient \(\gamma_p\) has period \(\log p/\lambda_p\) and period mean \(\int_0^1P_S^x\,dx=(P_S-1)/\log P_S\).
Consequently the right side of (A5) is at most \((P_S-1)\log N/\log P_S+O_{S,\lambda}(1)\).
For the choice \(\lambda_p=\gamma_p\), the fractional parts coincide, the arithmetic-geometric mean is an equality pointwise, and \(Q(t)=P_S^{\lfloor\log t/\log P_S\rfloor}\).
Thus on every interval of \(N\) consecutive positive exponents,
\[
 \frac1N\sum_{a\in I}\min\{W(a),N\}
       =\frac{P_S-1}{\log P_S}\log N+O_S(1)
            \qquad(\lambda_p=\log p/\log P_S).                         \tag{A6}
\]
This choice attains the largest possible leading coefficient in (A4) among all fixed positive weights.
For a single prime the coefficient is \((p-1)/\log p\).
These coefficient calculations require only one-dimensional periodic integration.

On intervals satisfying \(\max I\le C N\) with a fixed finite \(C\), the untruncated moments of the arithmetic lower bound satisfy, for each fixed \(r>0\),
\[
 \frac1N\sum_{a\in I} W(a)^r\asymp_{S,C,r}
 \begin{cases}
  1 & (0<r<1),\\
  \log(2N)& (r=1),\\
  N^{r-1}& (r>1).
 \end{cases}                                                           \tag{A7}
\]
Indeed \(W(a)\le\prod_{p\in S}(p^{(v_p(a)+1)/\lambda_p})^{\lambda_p}\le P_S a\).
For \(1\le t\le P_S C N\), the fraction with \(W(a)>t\) lies between \(1/t-1/N\) and \(P_S/t+1/N\), and it vanishes beyond this range.
Integrating the upper bound against \(r t^{r-1}\) gives all three upper estimates.
The critical lower estimate is (A1) applied to \(W\).
The subcritical lower bound follows from \(W\ge1\), and for \(r>1\) and \(N\ge2\) the fraction exceeding \(N/2\) is at least \(1/N\).
For a nonempty measure window, \(\max I_\alpha<v/m\le v(N+1)/(v-u)\), so one can take \(C=2v/(v-u)\).
With equal weights, (A7) makes \(s\) the exact critical exponent for the unpowered proxy \(\min_p p^{v_p(a)+1}\).
For any fixed positive fraction \(\eta\), one may remove at most \(\eta N\) indices and leave \(W\) bounded for all large \(N\).
For example choose \(t>2P_S/\eta\), discard the indices with \(W>t\), and use \(P_S/t+1/N\le\eta\).
These optimality statements concern the simultaneous valuation information alone.
The actual resultants may exceed that lower bound.

<a id="critical-fourier"></a>
### A sufficient estimate in terms of the finite reflected sums

For fixed \(S,\lambda\), fix \(c_p>0\) and integers \(J_p(d)\ge\max(2,c_p d)\).
Use the [finite reflected sum and its transfer inequality](Yin_C_G0909_v1.md#transfer) and put
\[
 C_0=\max_{p\in S}\frac{(p+1)v+(\log2)/c_p}{\lambda_p},
 \qquad Y(a)=\exp\!\left(-\max_{p\in S}
             \frac{T_{p,J_p(d)}(\alpha^a)}{\lambda_p}\right).
\]
The transfer inequality at each actual powered input gives \(d^{-1}\log|D_p(\alpha^a)|\le (p+1)v+(\log2)/c_p-T_{p,J_p(d)}(\alpha^a)\).
Taking the weighted minimum gives \(X(a)\le e^{C_0}Y(a)\), hence \(\min(X(a),H)\le e^{C_0}\min(Y(a),H)\) for every \(H\ge1\).
A uniform upper bound for the truncated mean of \(Y\), with the same admissible deletions or slowly growing caps as in (A2), would therefore imply the gap.
This upper estimate on all eligible long orbits remains open.

<a id="critical-index"></a>
### An equivalent first-moment test for power-order indices

Fix a single prime \(p\), put \(\delta(P)=d/|\operatorname{disc}P|^{1/d}\), and let \(I_b(\alpha)=[\mathbb Z[\alpha]:\mathbb Z[\alpha^b]]\).
These are polynomial discriminants and finite indices between orders of the same rank \(d\).
For \(\beta=\alpha^a\), the [two-block Vandermonde estimate](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) before discarding the mixed resultant gives
\[
 |D_p(\beta)|^{1/d}
 \le 2\exp\!\big((2-1/d)(p+1)m(\beta)\big)
       \frac{\delta(P_a)}{I_p(\beta)^{1/d}}.
\]
Indeed the squared determinant is \(|\operatorname{disc} P_a|^2 I_p(\beta)^2|D_p(\beta)|^2\), and its Hadamard bound is \((2d)^{2d}\exp(2(2d-1)(p+1)m(\beta))\).
The [power-order discriminant and index identities](Yin_C_G0231_v1.md#powered-order-index) give
\[
 B_p(a):=\frac{\delta(P_a)}{I_p(\alpha^a)^{1/d}}
  =\sqrt{\delta(P_a)\delta(P_{ap})}
  =\frac{\delta(P_1)}{(I_a(\alpha)I_{ap}(\alpha))^{1/d}}
  \ \le\ \delta(P_a)=\frac{\delta(P_1)}{I_a(\alpha)^{2/d}}.              \tag{A8}
\]
Here \(I_{ap}(\alpha)=I_a(\alpha)I_p(\alpha^a)\) and all indices are at least one.
With \(C_{p,v}=2\exp(2(p+1)v)\), the [digit lower bound](Yin_C_G0911_v1.md#digits) implies
\[
 p^{v_p(a)+1}\le |D_p(\alpha^a)|^{1/d}\le C_{p,v}B_p(a)
                    \le C_{p,v}\delta(P_a).
\]
Thus (A1) for one prime gives an average lower bound \(C_{p,v}^{-1}(\log L+1/N)\) after the same deletions and cap \(L\), for either \(B_p(a)\) or \(\delta(P_a)\).
For (A2), the analogous lower bound is its full right side divided by \(C_{p,v}\).
Consequently a uniform finite upper bound for either truncated first moment on sufficiently long windows, even after deleting \(o(N)\) indices as above, is equivalent to a positive Lehmer gap.
One direction uses the displayed lower bound, and the other follows from the bound on \(N\) under a positive gap.
The paired-index test retains the factor \(I_p(\alpha^a)\) from the determinant and uses the smaller observable in (A8).
Explicitly, among the \(N\) exponents, the fraction satisfying
\[
 (I_a(\alpha)I_{ap}(\alpha))^{1/d}
             < C_{p,v}\delta(P_1)/t
\]
is at least \(1/t-1/N\) for \(t\ge1\), by counting multiples of \(p^{\lfloor\log t/\log p\rfloor}\).
This identifies the required upper estimate as a question about the lower tail of the two order indices along a single orbit.

<a id="critical-salem"></a>
### An upper bound on a concrete sequence of full Salem power orbits

The [two-stage Salem sequence approaching the golden ratio](Yin_C_G0345_v132.md#cofactor) has unbounded degrees \(d\) and actual polynomials \(T=(X^2-1)P\), where \(P\) is an irreducible Salem polynomial, \(D=\deg T=d+2\), and \(\|T\|_1\le8\).
The bound on the sum of absolute coefficients follows directly from \(T=X^nH-H^*\) and \(H=X^b(X^2-X-1)+1\).
Write \(\alpha>1\) for the Salem root.
It preserves degree under all positive powers, since a collision between two powered conjugates could be carried by Galois to a collision involving \(\alpha^a\), whose modulus is strictly larger than those of the other powered conjugates.
For every \(a\ge1\) and prime \(p\), factoring \(x^a-y^a\) over the \(a\)-th roots of unity gives
\[
 |D_p(\alpha^a)|=
 \prod_{\zeta^a=1}\ \prod_{P(z)=0}|P(\zeta^{-1}z^p)|.
\]
The product of all the additional factors \((\zeta^{-1}z^p)^2-1\) is a nonzero rational integer.
Indeed its factors are algebraic integers, their list is Galois invariant, and none vanishes for a nontorsion unit.
Replacing \(P\) by \(T\) throughout the product therefore gives an upper bound.
The elementary estimate \(|T(\zeta^{-1}z^p)|\le8\max(1,|z|)^{pD}\) yields
\[
     \frac1d\log|D_p(\alpha^a)|\le a\log8+p(1+2/d)\,a\,m(\alpha).        \tag{A9}
\]
The measures of the starting Salem numbers converge to \(\log((1+\sqrt5)/2)>0\), so they have a positive infimum.
For each fixed \((u,v)\) the inequality \(a<v/m(\alpha)\) therefore bounds \(a\) uniformly along this concrete sequence.
Equation (A9) and the positive infimum bound even the untruncated moments for fixed \(S,\lambda\) on every nonempty window of these degree-unbounded orbits.
Their window lengths remain bounded, whereas the implication (A3) would require an estimate on all eligible long windows.

The coordinating agent supplied the critical equal-weight average, the common-divisor lower-bound strategy and the link from the two-block Vandermonde estimate to powered polynomial discriminants on 2026-12-10.
The contributing agent derived the weighted tail identity, the trimmed and truncated bounds, the quantifier distinction, the optimal synchronized weights, the proxy moment threshold, the paired-index version and the full-orbit estimate for the existing Salem sequence on the same date.
The [earlier prescribed-interval criterion](Yin_C_G0911_v1.md#window) and its [exceptional sequence](Yin_C_G0911_v1.md#simultaneous) concern pointwise bounds and selected powers.
The present estimates count all exponents in one actual interval.

## Assessment history

### Decision critical-average

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:58 |
| status | proved |
| reason | Independent examination verified the truncated lower bound, critical exponent and equivalent power-index criterion at the stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Truncated window average](#critical-window) | Arbitrary deletions and prime weights. |
| argument | [Divisor tail](#critical-tail) | Exact floors and integration. |
| argument | [Gap equivalence](#critical-gap) | Explicit gap constant and allowable exceptions. |
| argument | [Valuation sharpness](#critical-sharpness) | Moment threshold and optimal weights for the arithmetic lower bound. |
| argument | [Analytic transfer](#critical-fourier) | Sufficient estimate for signed reflected moments. |
| argument | [Indices of powered orders](#critical-index) | Paired discriminants and distribution of indices. |
| argument | [Salem test](#critical-salem) | Upper bound on all powers of the stated positive-measure family. |
| dependency | [Digit bound](Yin_C_G0911_v1.md#digits) | Divisibility on a degree-preserving orbit. |
| dependency | [Power-order index](Yin_C_G0231_v1.md#powered-order-index) | Polynomial discriminants and inclusion of orders. |
| dependency | [Two-block determinant](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Finite mixed-resultant upper bound. |
| dependency | [Nonreciprocal gap](../audits/literature/Smy08/Yin_U002.md#smy08-u002) | Reduction to reciprocal units. |
| review | [Independent examination](../audits/reviews/Yin_R_G1130_v1.md#finding) | All seven sections and their stated scopes. |

## Current assessment

[Selected decision](#decision-critical-average)
