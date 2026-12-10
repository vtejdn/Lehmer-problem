---
author: Yin
---

# Detecting small measure with exterior-power completions at short depths

<a id="aggregate"></a>
## A bound in terms of the actual powered polynomials

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\ge2\) with constant term \(\pm1\), and write \(\mu=m(P)\) for its logarithmic Mahler measure.
Let \(P_{[n]}\) be the monic polynomial of the full list of powered roots, including repetitions.
Use the [exterior-power polynomials \(Q_j\) and completion statistic \(B_P(k)\)](Yin_C_G0923_v1.md#exterior).
With the circle norm taken in probability Haar measure one has, at every positive integer \(k\),
\[
  e^{k\mu}\le B_P(k)
       \le \sqrt2+k(1+\log k)^2\max_{n\le k}\|P_{[n]}\|_{L^2(\mathbb T)}.    \tag{1}
\]
The two endpoint coefficients of \(P_{[n]}\) have absolute value one, and its other coefficients are the signed traces \(s_n(Q_j)\), \(1\le j<d\).
Parseval therefore bounds the Euclidean norm of this trace vector by \(\|P_{[n]}\|_2\).
For each \(Q_j\) the [integer Euler construction](Yin_C_G0923_v1.md#completion) gives \(D_{Q_j}(k)\le k\sum_{\ell\le k}\ell^{-1}\sum_{n\mid\ell}|s_n(Q_j)|\).
Take the Euclidean norm over \(j\) before bounding the individual traces.
The triangle inequality and \(\sum_{\ell\le k}\ell^{-1}\sum_{n\mid\ell}1\le(1+\log k)^2\) give the upper bound in (1).
The lower bound is the Jensen and Parseval estimate for \(P_{[k]}\).

<a id="shallow"></a>
## Depth equal to the degree and a smaller depth along any shrinking sequence

If \(P\) ranges over irreducible noncyclotomic monic units and \(\mu\to0\), then
\[
            \frac{\log B_P(d)}{d}\longrightarrow0 .                         \tag{2}
\]
More precisely put \(L=\log(1/\mu)\) and \(k=\lceil d\mu L^2\rceil\).
For all sufficiently small positive \(\mu\), uniformly in \(P\),
\[
         k\to\infty,\qquad k/d\to0,\qquad
         \frac{\log B_P(k)}{k}\ll\frac1{\sqrt L}.                            \tag{3}
\]
No power-degree preservation is needed.
Consequently a positive Lehmer gap is equivalent to the existence of \(c>0\) such that \(B_P(d)\ge e^{cd}\) for every irreducible noncyclotomic monic unit \(P\) of degree \(d\ge2\).
Failure of the gap is also equivalent to the existence of such polynomials and integer depths \(k\to\infty\), \(k=o(d)\), for which \(\log B_P(k)=o(k)\).
The implication back to small measure in each case uses the lower bound in (1).

Fix a root \(\alpha\), and write \(F_n\) for the minimum of \(\alpha^n\), \(d_n=\deg F_n\), and \(s=d/d_n\).
Then \(P_{[n]}=F_n^s\) and \(m(F_n)/d_n=n\mu/d\).
There is also a uniform lower bound on \(d_n\) even for arbitrarily large \(n\).
Indeed the [relative norm identity](Yin_C_G0903_v2.md#interpolation) applied to \(u=N_{\mathbb Q(\alpha)/\mathbb Q(\alpha^n)}(\alpha)\) gives \(u^n=\alpha^{ns}\).
Thus \(u\) is a nontorsion algebraic unit of degree at most \(d_n\) with \(m(u)\le\mu\), since its absolute height is \(s\) times that of \(\alpha\).
The [Dobrowolski lower bound](../audits/literature/Smy08/Yin_U001.md#smy08-u001) implies the weaker estimate \(m(u)\gg(\log(2\deg u))^{-3}\), with bounded degrees absorbed into the constant.
Consequently \(d_n\ge \tfrac12\exp(c\mu^{-1/3})\) for an absolute \(c>0\), uniformly in \(n\).
In particular \(\log(2d_n)/d_n=O_A(\mu^A)\) for every fixed \(A>0\).

The [confluent discriminant estimate](Yin_C_G0345_v73.md#determinant) for the separable monic integer polynomial \(F_n\), with any integer \(1\le r\le d_n\), gives
\[
 \frac{\log\|P_{[n]}\|_\infty}{d}
 =\frac{\log\|F_n\|_\infty}{d_n}
 \le
 \frac{\log(2d_n)/d_n+2n\mu/d}{r/d_n}
     +\frac r{d_n}\log\left(\frac{2e d_n}{r}\right).                       \tag{4}
\]
For \(n\le d\), choose \(r=\lfloor d_n\sqrt\mu\rfloor\).
Uniform growth of \(d_n\) ensures \(r/d_n\asymp\sqrt\mu\), and (4) is \(O(\sqrt\mu(1+L))\).
Taking the maximum in (1) with \(k=d\) proves (2).
For the depth in (3) one has \(k/d\le 2\mu L^2\) for small \(\mu\), because \(d=d_1\) has the same lower bound.
Take \(r=\lfloor d_n\mu\sqrt L\rfloor\), so \(r/d_n\asymp\mu\sqrt L\).
For every \(n\le k\), (4) is now \(O(\mu L^{3/2})\).
Substituting in (1) and dividing by \(k\) gives \(O(L^{-1/2})+O(\log(2k)/k)\).
The degree lower bound and \(k\ge d\mu L^2\) absorb the second term, proving (3).

<a id="salem"></a>
## An exponential excess for actual Salem inputs of bounded measure

The small-measure hypothesis in (2) has a distinct consequence from a uniform approximation of \(\mu\) by \(\log B_P(d)/d\) at bounded positive measure.
For \(d=2^u\ge8\) put \(n=d-1\) and
\[
     P(X)=X^n(X-2)+1-2X .
\]
These are reciprocal Salem minima, every positive power retains the full degree, and \(\mu\to\log2\).
Nevertheless,
\[
      \liminf_{d\to\infty}
          \left(\frac{\log B_P(d)}d-\mu\right)\ge\log(3/2).                   \tag{5}
\]
For every fixed integer \(h\ge2\) the same lower bound holds with \(k=2^s-1\) in both occurrences of the depth when \(d=2^{hs}\), \(s\to\infty\).
In particular those depths are of order \(d^{1/h}\).

Modulo two \(P(X)\) is \((X+1)^d\), and \(P(1)=-2\).
Translation by one gives Eisenstein at two.
On the circle the root equation reads \(z^n=-B(z)\), where \(B(z)=(2z-1)/(2-z)\).
The derivative of the argument of this disk automorphism is \((1-1/4)/|e^{it}-1/2|^2\le3\).
The phase of \(z^n/B(z)\) therefore increases strictly and has degree \(n-1\), giving exactly \(n-1\) distinct circle roots.
Since \(P(2)=-3\), \(P(3)>0\) and \(P\) is reciprocal, the remaining two roots are a real pair \(R,1/R\) with \(2<R<3\).
This proves the Salem assertion and \(\mu=\log R\).
The identity \(R-2=(2R-1)R^{-n}\le5\cdot2^{-n}\) gives \(R^n/2^n\to1\).
The unique exterior root has a singleton power fiber, so irreducibility and Galois transitivity give the claimed degree preservation.

For every root \(\alpha\), \(1+\alpha^n=3(1-\alpha)/(2-\alpha)\).
Taking the product and using \(P(1)/P(2)=2/3\) gives \(|P_{[n]}(-1)|=2\cdot3^n\).
At every \(k\mid n\) this absolute value is also \(\prod_{\xi^{n/k}=-1}|P_{[k]}(\xi)|\), by factoring the full powered lists.
It follows that \(\|P_{[k]}\|_\infty\ge (2\cdot3^n)^{k/n}\).
Cauchy–Schwarz bounds the sup norm by \(\sqrt{d+1}\) times the Euclidean coefficient norm, which in turn is at most \(B_P(k)\) by the trace lower bound for the completions.
At \(k=n\), use monotonicity \(B_P(d)\ge B_P(n)\) to obtain (5).
At \(d=2^{hs}\), \(k=2^s-1\) divides \(n\) and \(\log(d+1)=o(k)\), giving the other assertion.
This exhibited family has measure bounded away from zero.


<a id="fractional"></a>
## A degree-independent comparison with the linear dual

Use the [finite linear relaxation](Yin_C_G0923_v2.md#dual) in each exterior-power coordinate, giving \(B_P^{\rm lin}(k)\).
For every seed and every \(k\),
\[
       e^{k\mu}\le B_P^{\rm lin}(k)\le B_P(k)
                   \le (1+k^3)B_P^{\rm lin}(k).
\]
Indeed if the integral Euler target is nonzero, one coordinate has absolute value at least one and every fractional solution costs at least one since \(|a_{jm}|\le\varphi(m)\).
For a zero target the integer and real optima both vanish.
The [uniform additive rounding error](Yin_C_G0923_v2.md#rounding) \(D-L\le k^3\) consequently gives \(D\le(1+k^3)L\) in every coordinate, and taking the Euclidean norm including both unit endpoints proves the upper comparison.

Moreover the Euler equations through depth \(k\) imply for every real feasible completion and \(1\le n\le k\) that the negative seed trace equals \(\sum_m x_m c_m(n)\), where \(c_m(n)\) is the sum of the \(n\)-th powers of all primitive \(m\)-th roots.
This follows from the logarithmic derivative of the constant-one reversals, or by taking \(\sum_{j\mid n} j\) times the respective Euler coordinates.
Since \(|c_m(n)|\le\varphi(m)\), the fractional cost bounds every such absolute trace.
At \(n=k\) those traces on the exterior powers give every inner coefficient of \(P_{[k]}\) up to sign.
Parseval and Jensen give \(\|P_{[k]}\|_2\ge\exp(m(P_{[k]}))=e^{k\mu}\), yielding the first bound.
In particular the short-depth counterexample criterion and the criterion at depth \(d\) in this result hold with \(B_P^{\rm lin}\) as well.

## Assessment history

### Decision short-depth-completion

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:55 |
| status | proved |
| reason | The relative norm preserves a uniform lower bound on every power-field degree, enabling the short-depth estimate. The finite linear programs give equivalent criteria, while the exhibited Salem family has a persistent excess away from zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Completion degrees and actual powered norms](#aggregate) | Completion degrees and actual powered norms. |
| argument | [Two short-depth Lehmer criteria](#shallow) | Two short-depth Lehmer criteria. |
| argument | [A positive-measure family with exponential excess](#salem) | A positive-measure family with exponential excess. |
| argument | [The degree-independent linear comparison](#fractional) | The degree-independent linear comparison. |
| dependency | [Integral completion and trace bounds](Yin_C_G0923_v1.md#completion) | Integral completion and trace bounds. |
| dependency | [Exterior-power statistic](Yin_C_G0923_v1.md#exterior) | Exterior-power statistic. |
| dependency | [Relative norm in the power field](Yin_C_G0903_v2.md#interpolation) | Relative norm in the power field. |
| dependency | [Confluent determinant bound](Yin_C_G0345_v73.md#determinant) | Confluent determinant bound. |
| dependency | [Dobrowolski measure bound](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Dobrowolski measure bound. |
| dependency | [Finite linear program and dual](Yin_C_G0923_v2.md#dual) | Finite linear program and dual. |
| dependency | [Coordinatewise rounding error](Yin_C_G0923_v2.md#rounding) | Coordinatewise rounding error. |
| review | [Independent check of the short-depth estimates and the Salem example](../audits/reviews/Yin_R_G1204_v1.md#finding) | Independent check of the short-depth estimates and the Salem example. |
| review | [Independent check of the linear equivalences](../audits/reviews/Yin_R_G1205_v1.md#finding) | Independent check of the linear equivalences. |

## Current assessment

[Selected decision](#decision-short-depth-completion)
