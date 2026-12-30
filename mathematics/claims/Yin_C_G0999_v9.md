---
author: Yin
---

# Joint height of two algebraic integer outputs on the same line

<a id="origin"></a>
## Dependence on the parameters at one embedding

I developed this estimate for Sheng Yin on 30 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The bound in [C999 v5](Yin_C_G0999_v5.md#statement) for interpolation at arbitrary occupied positions allows a constant depending on the separation of two outputs.
The [arithmetic estimates in C999 v7](Yin_C_G0999_v7.md#statement) bound a mean of the logarithm of the reciprocal separation.
I track the cost through the interpolation and finite integral.
I also remove the signs chosen at individual embeddings, since the total height uses one algebraic polynomial at all places.

<a id="statement"></a>
## A linear bound at one embedding and an absolute bound after averaging

Use natural logarithms, probability arclength \(\nu\),
\[
        m(R)=\int\log|R|\,d\nu,\qquad
        h(R,B)=\int\log\max(|R|,|B|)\,d\nu
\]
for nonzero complex polynomials, with \(m\) the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(\log^\pm x=\max(0,\pm\log x)\) for \(x>0\), extended by limits at zero.
Let \(N=2n,\ n\ge1\).
A kernel \(K\) is real monic reciprocal of degree \(N\) with all zeros on the unit circle.
Use
\[
  \beta_j(K)=\binom Nj^{-1}[X^j]K,\qquad
  B_i=R\star_N K_i=\sum_{j=0}^N r_j\beta_j(K_i)X^j,\qquad
  R=\sum_{j=0}^N r_jX^j,\quad r_0\ne0 .
\]
This is the [Szegő composition](Yin_C_G0917_v193.md#operators).
Suppose \(K_1,K_2\) are kernels with
\[
      B_1=(1-\lambda)R+\lambda B_2,\qquad 0<\lambda<1,\qquad
      T_i=N-|[X]K_i|>0,\quad i=1,2 .
\]
Put
\[
       W=1+\sum_{i=1}^2\big(T_i+\log^- T_i\big)
                          +\log\frac1{\lambda(1-\lambda)} .
\]
Then with an absolute constant
\[
  \boxed{\quad \int\log\max(|R|,|B_1|,|B_2|)\,d\nu
                                         \le m(R)+O(W).\quad}          \tag{1}
\]
This part permits complex \(R\) of degree at most \(N\).

In the arithmetic application, take all the hypotheses in [C999 v7](Yin_C_G0999_v7.md#statement).
Thus \(R\) is monic reciprocal integral of degree \(N\), with at least one nonzero even coefficient strictly between its ends, and \(\mu=m(R)\to0^+\).
Let \(k\) be any number field.
Let \(R,B_1,B_2\) be distinct and span a two-dimensional space over \(k\), with \(B_i\in\mathcal O_k[X]\).
At each embedding \(v:k\hookrightarrow\mathbb C\), assume \(B_i^v=R\star_N K_{i,v}\) for two kernels as above.
The signs and the local order of the two kernels are free.
For the [joint torus height](Yin_C_G0904_v284.md#statement), including finite places, we have
\[
                  \boxed{\quad T(R,B_1,B_2)\ll1.\quad}               \tag{2}
\]
Here the height uses the maximum over all three entries at each place, with the normalization in that reference.
In particular \(T(B_i,R)\ll1\) for each \(i\).
The constants are independent of the degree of \(k\), the occupied set and the degrees and multiplicities of all the factors of \(R\).

<a id="disk"></a>
## The size of the interpolation disk

Choose \(\sigma_i=\pm1\) so \(\widetilde K_i(X)=K_i(\sigma_i X)\) has nonnegative linear coefficient.
Let \(I\) be the set of all \(\min(j,N-j)\) with \(r_j\ne0\), and \(M=|I|\).
The equation between the three entries gives [C999 v5, (2)](Yin_C_G0999_v5.md#statement) on \(I\) by reciprocity.
We prove the following version of its conclusion (4),
\[
                       h(R,B_i(\sigma_i X))\le m(R)+O(W).             \tag{3}
\]
In the notation of that proof take \(A=W,\ \eta=e^{-W}\).
These satisfy its (1), since \(W\ge1\) and each of \(T_i,\lambda,1-\lambda\) is at least \(e^{-W}\).
We keep absolute constants below.

Use the [construction (5)–(7) of C999 v5](Yin_C_G0999_v5.md#nodes), so
\[
   s=\frac{X}{(1+X)^2},\qquad K_0=(1+X)^N,\qquad
   H_i(s)=\prod_{\ell=1}^n(1-t_{i\ell}s),\qquad
   \widetilde K_i=K_0 H_i(s),\quad 0\le t_{i\ell}\le4,\quad
   \sum_\ell t_{i\ell}=T_i .
\]
There \(W_i(y)\) interpolates the normalized coefficients of \(\widetilde K_i\) at the quadratic nodes \(y_j=j(N-j)/N^2\).
The polynomial \(U_i\) interpolates \(W_i\) just on \(I\), and the inverse change of basis produces \(J_i\) of degree at most \(M-1\).
We need to bound \(h(K_0,K_0J_i(s))=\int\log^+|J_i(s)|\,d\nu(X)\).

Fix a sufficiently large absolute constant \(C_0\).
First suppose \(M\le C_0 W\).
On \(|y|\le2\) the growth bound (5) there is \(|W_i(y)|\le e^{O(W)}\).
In [its remainder formulas (8)–(9)](Yin_C_G0999_v5.md#interpolation) use the circle of radius two for the error at \(|y|=1\).
The ratio per node is at most \((1+1/4)/(2-1/4)<1\).
Thus \(|U_i|\le e^{O(W)}\) on the unit circle, and (9) gives
\[
                   |[s^l]J_i|\le e^{O(W)}(4/3)^{l+1}
                              \qquad(0\le l<M).
\]
Here the coefficient divisor in (5) is at least one.
The sum costs \(O(W+\log M+M)\) in the positive logarithm plus \(M\log^+|s|\), whose integral is \(O(M)\).
This suffices in the first case.

Suppose now \(M>C_0 W\).
The polynomial \(D=W_1-(1-\lambda)-\lambda W_2\) vanishes at all even occupied nodes.
When one or both signs are negative, the other polynomial
\(\sigma_1 W_1-(1-\lambda)-\lambda\sigma_2 W_2\)
vanishes at all odd occupied nodes, has modulus at least \(2e^{-W}\) at zero and is bounded by \(e^{O(W)}\) on the unit circle.
Thus Jensen's formula as in [C999 v5](Yin_C_G0999_v5.md#interpolation) bounds their number by \(O(W)\).
When both signs are positive, the odd nodes are zeros of \(D\) as well.
Hence at least \(M/2\) distinct nodes are zeros of \(D\) for the chosen \(C_0\).

Set
\[
  \kappa=(\log 2)/16,\qquad
  \max_i\log H_i(-L)=\kappa M,\qquad r=L/(2e^2),\qquad S=r/32 .
\]
These choices make sense by \(T_i>0\).
We have \(L\ge\kappa M/W\), so \(S\ge1\) after enlarging \(C_0\).
With these two checks, [the proof of (11)–(12) of C999 v5](Yin_C_G0999_v5.md#interpolation) uses only absolute constants.
Indeed the growth bound is \(e^{\kappa M}\) on the disk of radius \(r\), the ratio per node is at most \(1/2\) on the disk of radius \(r/4\), and the coefficient bound costs at most an absolute constant times \((8/r)^l\) at position \(l\).
Writing \(E=H_1-(1-\lambda)-\lambda H_2\), we obtain an absolute \(c>0\) with
\[
       \sup_{|s|\le S}
          \left(|E|+r |E'|+\sum_i |H_i-J_i|\right)\ll e^{-cM}.       \tag{4}
\]

<a id="values"></a>
## Separation costs one logarithm in the integral

Write \(\omega\) for the image of \(\nu\) under \(s\) and \(G_i=-H_i'/(T_i H_i)\).
The proof of [C999 v5, (13) and (15)](Yin_C_G0999_v5.md#values) yields the absolute bounds
\[
  \begin{split}
       d\omega(s)&=\frac{ds}{\pi s\sqrt{4s-1}}\quad(s>1/4),\\
       \int (|G_i|^{1/4}+|G_i|^{-1/4})\,d\omega&\ll1,\qquad
       \|\mathbf1_{[1/4,S]}\log^-|H_i|\|_{L^2(\omega)}\ll M .
  \end{split}                                                         \tag{5}
\]
Indeed the moments use positive real parts for convex combinations with weights \(t_{i\ell}/T_i\).
The last estimate uses only \(\sum_\ell\log(1+t_{i\ell}L)\le\kappa M\) and the fixed ratio \(S/L\).

Take \(j=3-i\).
On \(1/4\le s\le S\) where \(|H_i|\le e^{-W}/4\), (4) and \(1-\lambda\ge e^{-W}\) give \(|H_j|\ge e^{-W}/2\) by choosing \(C_0\) large enough.
Put \(a_1=T_1,\ a_2=\lambda T_2\), so \(e^{-2W}\le a_i\le W\).
From the derivative in (4),
\[
                 |a_1 H_1 G_1-a_2 H_2 G_2|\ll e^{-cM}.
\]
Outside \(\{|G_j|\le e^{-cM/2}\}\), the term involving \(j\) has modulus at least \(e^{-3W-cM/2}/2\), exceeding twice the error by increasing \(C_0\).
Thus almost everywhere on this part
\[
                 |H_i|^{-1}\le 4 W e^{3W}|G_i/G_j| .
\]
The positive logarithm integrates to \(O(W)\) by (5).
The exceptional set has measure \(O(e^{-cM/8})\), hence its cost is \(O(M e^{-cM/16})\) by (5).
On \(|H_i|>e^{-W}/4\) the negative logarithm costs at most \(W+\log4\).
It follows that
\[
                    \int_{1/4}^S\log^-|H_i|\,d\omega\ll W.           \tag{6}
\]

<a id="tail"></a>
## Dependence of the cutoff on the same cost

On \(0<s<1/4\) the integral of the negative logarithm against \(s^{-3/2}ds\) is \(O(T_i)\), by the factorwise convexity estimate in [C999 v5](Yin_C_G0999_v5.md#length).
Thus (6) and \(d\omega\ge ds/(2\pi s^{3/2})\) above \(1/4\) bound the negative part on \((0,S)\) with this weight by \(O(W)\).
Apply the [finite integral inequality](Yin_C_G0999_v3.md#tail) to each factor,
\[
  \frac{2}{\sqrt S}\log H_i(-S)
       \le -\int_0^S\log|H_i(s)|\,\frac{ds}{s^{3/2}} .
\]
It follows that \(\log H_i(-S)\ll W\sqrt S\), and also that the positive part of the integral is \(O(W)\).
By concavity for the index attaining the maximum at \(L\),
\[
                W\sqrt S\gg \max_i\log H_i(-S)
                        \ge (S/L)\kappa M,\qquad M/\sqrt S\ll W.     \tag{7}
\]
The bound on the positive part transfers to \([1,S]\) with measure \(\omega\) by (5).
On \([1/4,1]\) use \(|H_i(s)|\le e^{T_i}\).
By (4), \(\int_{1/4}^S\log^+|J_i|\,d\omega\ll W\).

On \(|s|\le S\), (4) gives \(|J_i|\le e^{\kappa M}+O(e^{-cM})\).
The [exterior estimate of C999 v5](Yin_C_G0999_v5.md#tail) for degree at most \(M-1\) bounds the remaining integral by \(O(M/\sqrt S)=O(W)\) by (7).
This proves the required joint bound with \(K_0\) in both cases.
The exact coefficient matching and the same [phase averaging step](Yin_C_G0999_v5.md#tail) give (3).

<a id="signs"></a>
## Removing the local signs and summing over places

If \(\sigma_2=1\), then \(\max(|R|,|B_1|,|B_2|)=\max(|R|,|B_2|)\) by convexity, so (1) follows from (3).
If \(\sigma_1=1\), use \(B_2=(B_1-(1-\lambda)R)/\lambda\), at a cost at most \(\log(2/\lambda)\le\log2+W\) in addition to the bound for \(h(R,B_1)\).

When both signs are negative, first reflect both entries together.
Almost everywhere,
\[
  \max(|B_1(-X)|,|B_2(-X)|)
       \le\frac{\max(|R(X)|,|B_1(-X)|)\max(|R(X)|,|B_2(-X)|)}{|R(X)|}.
\]
Integrating logarithms and using (3) gives \(h(B_1,B_2)\le m(R)+O(W)\).
Now solve for \(R=(B_1-\lambda B_2)/(1-\lambda)\), which costs at most \(\log(2/(1-\lambda))\).
This finishes (1).

In the arithmetic case the [nonvanishing and local ordering in C999 v7](Yin_C_G0999_v7.md#statement) permit (1) at every embedding.
The maximum is independent of which output has been assigned each label.
The same result gives \(\mathbb E_v W_v\ll1\) by its (1), with both members of each complex pair counted.
Every finite maximum is one by integrality and the constant coefficient of \(R\).
Averaging proves (2).
It remains necessary to control which factors survive in a reduced denominator before applying any bound on its poles.

## Assessment history

### Decision uniform-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:53 |
| status | proved |
| reason | I adopt (1) and (2) after R2862. I checked the linear dependence on W in the range of few interpolation points, the absorption of the exponential error in the opposite range and the simultaneous reflection of the two outputs when both signs are negative. The arithmetic bound uses an even occupied position and does not by itself control cancellation in the reduced denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v9](#statement) | Joint height at one embedding with explicit parameter dependence, and the degree independent mean bound over algebraic integer outputs. |
| argument | [Interpolation scale](#disk) | Absolute constants for the two possible sizes of the occupied set. |
| argument | [Logarithmic integral](#values) | Comparison at small values and exceptional set. |
| argument | [Length of the interval](#tail) | Cutoff estimate and remaining integral at the interpolating degree. |
| argument | [Local choices](#signs) | Reflection of the two entries, affine relation and global average. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#statement) | Hypotheses of the interpolation problem. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#nodes) | Quadratic nodes and inverse basis. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#interpolation) | Remainder and disk estimates. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#values) | Moment and square integral bounds. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#length) | The contribution on the small interval. |
| dependency | [C999 v3](Yin_C_G0999_v3.md#tail) | Finite integral for one factor. |
| dependency | [C999 v5](Yin_C_G0999_v5.md#tail) | Exterior degree estimate and phase averaging. |
| dependency | [C999 v7](Yin_C_G0999_v7.md#statement) | Nonzero parameters, local order and mean bound. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Normalized coefficient convention. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Torus height over the number field. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| review | [R2862](../audits/reviews/Yin_R_G2862_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-cost)
