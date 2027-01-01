---
author: Yin
---

# The first nonzero weighted moment of a strict record with a nonreal trace

<a id="origin"></a>
## Can the surviving blocks give an integer?

I developed this argument on 1 January 2027 UTC for Sheng Yin in [S104](../strategies/Yin_S_G0104.md#moments) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate responsible for [C1039 v6](Yin_C_G1039_v6.md#statement) isolated the possibility of different masses on complete blocks.
The [weighted estimate in C1039 v7](Yin_C_G1039_v7.md#statement) treats just this possibility when a long prefix vanishes.
I first strengthen the local estimate so that a single nonconstant block costs at least \(\log 2-o(1)\), even if every position is occupied.
I then combine these arguments, including a test for how many of the added roots of unity must have the same power.

<a id="statement"></a>
## An obstruction already at the first nonzero sum

Use the [strict records and the finite normalization of C1039 v6](Yin_C_G1039_v6.md#statement).
Thus a monic integer polynomial \(P\) of degree \(d\) has total natural logarithmic Mahler measure \(\mu>0\) equal to the smallest positive measure through degree \(d\) and strictly smaller than the minimum through degree \(d-1\).
We consider any sequence with \(\mu\to0\) and with at least one root \(x\) of each \(P\) satisfying \(x+x^{-1}\notin\mathbb R\).
Use the tail on which \(P\) is irreducible reciprocal with constant term one and all positive powers preserve the degree of a root by [C933 v35](Yin_C_G0933_v35.md#records).
Write \(\Omega\) for the \(d\) roots.
Use the [canonical blocks of inverse pairs](Yin_C_G0995_v1.md#actions) of size \(b\ge d^{2/3}\).
Let \(\mathcal B\) denote the two oriented halves per block of size \(b\) each in the oriented case, or the whole groups of \(2b\) roots in the independent inversion case, as in [C1039 v6](Yin_C_G1039_v6.md#statement).
Write \(B\) for the common cardinality of a member of \(\mathcal B\).

Give any nonempty subset of \(\Omega\) and any further finite set \(Z\) of roots of unity totally positive algebraic weights of sum one, with at least two occupied positions in total.
Extend the weights \(p_x\) by zero at unused roots of \(P\).
Put
\[
           a_n=\sum_{x\in\Omega\cup Z}p_x x^n,\qquad
           W=\sum_{x\in\Omega}p_x,\qquad
           N=\min\{n\ge1:a_n\ne0\}.
\]
The first such index is at most the number of occupied positions since the matrix of powers from one through that number is an invertible Vandermonde matrix times an invertible diagonal.
In a common normal number field \(K\), average over all embeddings with the same embedding on every weight and its node.
Use \(h_f(y)=[K:\mathbb Q]^{-1}\sum_v\log^+|y|_v\), summing over finite places with \(|y|_v=(\mathrm N v)^{-\operatorname{ord}_v(y)}\).
Use \(h_f(0)=0\), and set
\[
                     \eta=\mu^{1/4}+\sqrt{d\log(2b)}/b=o(1).
\]

**No additional roots.**
For \(Z=\varnothing\),
\[
 \boxed{\quad h_f(a_N)\ge\log2-o(1),\qquad
         h_f(a_N)\ge\log(1/\eta)-O(1)\quad\text{if }N>1 .\quad}     \tag{1}
\]
In particular a single nonzero observation with all preceding positive moments zero cannot be integral.
The first lower bound is sharp along any such sequence, by taking two roots with equal weights.

**Arbitrary additional roots.**
If the assignment on \(\Omega\) is nonconstant on some member of \(\mathcal B\), then \(N=1\) eventually and
\[
                h_f(a_n)\ge\log 2-o(1)\qquad(1\le n\le d) .          \tag{2}
\]
The bound is uniform in \(n\), the weights and \(Z\).
In the remaining case,
\[
                 \exp(-h_f(a_N))\le1-\mathbb E_\sigma\sigma W
                                                       +O(\eta) .   \tag{3}
\]
If \(a_N\) is integral, only this latter case can occur, and
\[
 \boxed{\qquad
     N\mu\ge \log B-o(1),\qquad
     \mathbb E_\sigma\sigma W=O(\eta),\qquad
                         |Z|\ge(1-o(1))N .
       \qquad}                                                      \tag{4}
\]
Moreover, if \(|Z|=O(N)\) and \(a_N\) is integral, then eventually \(a_N\) is a root of unity and
\[
 \begin{aligned}
           \#\{\zeta\in Z:\zeta^N=a_N\}&\ge(1-o(1))N,\\
           \mathbb E_\sigma
             \sum_{\substack{\zeta\in Z\\\zeta^N=a_N}}\sigma p_\zeta
                                                       &=1-o(1).     \tag{5}
 \end{aligned}
\]
The statements allow \(N>d\) in the presence of the additional roots.
The full-sequence obstruction of [C904 v288](Yin_C_G0904_v288.md#unrestricted) has no restriction on the traces.
The present single-observation comparison uses the nonreal trace to fix the group action.

<a id="exceptions"></a>
## A bounded cost forces only finitely many exceptions

For (2) we can suppose that for a chosen \(1\le n\le d\),
\(h=h_f(a_n)\le\log 2\).
Use
\[
                 \lambda_n=\log b/(b-1)+2n\mu/d=o(1)
\]
uniformly on this range.
For weights on any two roots \(x,y\) in the same group in \(\mathcal B\) at distinct inverse-pair positions, let \(\delta=p_x-p_y\).
We claim
\[
                      h_f(\delta)\le6h+3\lambda_n .                \tag{6}
\]
For distinct inverse-pair positions the [two equations in C1039 v6](Yin_C_G1039_v6.md#differences) apply to the chosen representatives, using an arbitrary orientation in the independent inversion case.
They give a nonzero algebraic integer \(D_0\) with
\[
   \mathbb E\log|\sigma D_0|\le3\lambda_n,\qquad h_f(D_0\delta)\le6h .
\]
Indeed the adjusted difference is an integral linear combination of at most six images of \(a_n\).
The finite negative logarithms of \(D_0\) sum after normalization to its mean archimedean logarithm by the [product formula](Yin_C_G1036_v7.md#places).
This proves (6) for the indicated comparison.
For inverse partners in the independent inversion case we will use a third position instead of (6) directly.

Choose a fixed \(c_0>0\) small enough that \(\exp(-6\log2-3\lambda_n)>2c_0\) on the tail.
All but at most \(1/c_0\) of the \(d\) root weights satisfy \(\mathbb E\sigma p_x\le c_0\), since their sum is at most one.
Within each group all such small weights at distinct pair positions are equal.
Otherwise
\[
            2c_0\ge\mathbb E|\sigma\delta|
                          \ge\exp(-h_f(\delta))>2c_0 ,
\]
where the second inequality uses the product formula and the arithmetic-geometric mean.
The same equality follows for small weights at inverse positions by comparing each with another small position in that group, available since \(b\to\infty\).
Thus the weights equal one common value per group outside \(O(1)\) exceptional roots in total.
Every image of a common value lies in \([0,2/b]\), since the group contains at least \(b-O(1)\) copies.

<a id="local"></a>
## Interpolation among positions with the common weights

Take a group with nonconstant weights and a root \(x_i\) whose weight differs from the common value.
Use that root as the chosen representative at its pair and orient the other pairs of the block compatibly.
In the oriented case take the half containing \(x_i\).
Let \(p,p'\) be the two common values on the representative and inverse sides of the block, equal in the independent inversion case.
Put
\[
           w=p_{x_i}-p,\qquad w'=p_{x_i^{-1}}-p'.
\]
Here \(w\ne0\) and \(-2/b\le\sigma w<1\) for every embedding, since at least two weights are positive.
For \(b\) sufficiently large the maximum of \(|t(1-t)|\) on \([-2/b,1]\) is \(1/4\).
The product formula applied to the nonzero \(w(1-w)\) gives
\[
                       2 h_f(w)\ge\log4 .                          \tag{7}
\]
Indeed at finite primes \(\max(1,|1-w|_v)=\max(1,|w|_v)\).

Use a set \(I\) consisting of position \(i\) and every position of the block carrying the common values on both sides.
Its size \(m\) is \(b-O(1)\).
The [supported permutations fixing weights and torsion](Yin_C_G1039_v6.md#lifts) move \(i\) to each \(j\in I\) using only positions of \(I\), by a three-cycle or the identity.
Subtract the unchanged background on all of \(I\), meaning the contribution using the two common weights at every position there.
The resulting images of \(a_n\) have form
\[
               C+w y_j+w'y_j^{-1},\qquad y_j=x_j^n,\qquad j\in I,   \tag{8}
\]
where \(C\) is the same in all these expressions.
Only the one exceptional pair moves.
This is the [vacant-position argument](Yin_C_G1039_v6.md#vacancies) with the common values subtracted in place of zeros.

For \(3\le r\le m\), at each finite prime let \(t_v\) be the \(r\)-th smallest value of \(\log^+\) of the local moduli in (8).
Multiply each of the \(r\) selected values by \(y_j\), a unit, and interpolate the quadratic through any three of them.
The Vandermonde adjugate is integral, so averaging over the triples gives
\[
            \log^+|w|_v\le t_v+
                 \frac3{\binom r2}\sum_{\{i',j\}\subset I}
                                  -\log|y_{i'}-y_j|_v .
\]
Each pair in the selected set occurs in fraction \(3/\binom r2\) of the triples, and the added pairs have nonnegative costs.
At least \(m-r+1\) of the values have positive part of the log modulus at least \(t_v\).
Each image has finite height \(h\) and the [mean logarithm of each difference](Yin_C_G1039_v6.md#distances) is at most \(\lambda_n\).
Summation and the product formula give
\[
            h\ge\left(1-\frac{r-1}{m}\right)h_f(w)
                              -3\frac{\binom m2}{\binom r2}\lambda_n .
\]
Now \(r=\lceil m\lambda_n^{1/4}\rceil\) tends to infinity by the first term of \(\lambda_n\) and satisfies \(r/m\to0\).
The last cost is \(O(\sqrt{\lambda_n})\).
Using (7) proves (2).
In particular \(a_1\) cannot even vanish in this case, since zero has finite height zero.

<a id="complete"></a>
## The contribution of the complete groups

If the assignment is constant on each group, use [C1039 v7, (2) and (3)](Yin_C_G1039_v7.md#statement) with equal group size \(B\), no exceptional positions and \(\vartheta=1-\mathbb E\sigma W\).
The same embedding is used on each node and its weight.
This proves (3), including when \(N>d\).
For \(Z=\varnothing\) we have \(W=1\), so (1) follows from (2) and (3).
Two nodes with weights \(1/2\) give nonconstant weights on at least one group, so \(a_1\ne0\) eventually, and \(2a_1\) is integral.
Thus \(h_f(a_1)\le\log 2\), proving sharpness.

Now let \(a_N\) be integral, thus nonzero integral by the choice of \(N\).
We have group constancy, and (3) gives the weight bound in (4).
We need an estimate with no additive error independent of \(\sigma W\) in order to restrict \(N\).
For a group \(I\in\mathcal B\) put
\[
           t_I(\sigma)=\frac1B\sum_{x\in I}(\sigma x)^N,\qquad
           v_I(\sigma)=\frac1B\sum_{x\in I}
                \left(\frac{\sigma x}{\max(1,|\sigma x|)^2}\right)^N .
\]
Since the Galois action permutes the actual groups in \(\mathcal B\), the sum of \(|v_I(\sigma)|^2\) over the groups is independent of \(\sigma\).
Thus the [averaged estimate (9)](Yin_C_G1039_v7.md#groups) gives at **every** embedding
\[
              \sum_I |v_I(\sigma)|^2
                         \ll \frac{d\log(2B)}{B^2}+\frac{N\mu}B.
\]
Also
\[
             |t_I(\sigma)-v_I(\sigma)|\le 2\sinh(N\mu)/B ,
\]
by summing \(2\sinh(N\log^+|\sigma x|)\) over the group and using superadditivity on nonnegative arguments.
The bound at each embedding is therefore
\[
             |\sigma a_N|\le 1-\sigma W+\sigma W\max_I|t_I(\sigma)|.
\]
Some left side is at least one by the integer norm, and every \(\sigma W\) is strictly positive.
If \(N\mu\le\log B\), the sum of squares estimate is \(o(1)\), so \(e^{N\mu}/B\ge1-o(1)\).
This proves the first inequality of (4), also immediate when \(N\mu>\log B\).
Finally the [weight cap in C1039 v7](Yin_C_G1039_v7.md#mass) gives at each embedding
\[
                  1-\sigma W\le |Z|/N+O(\sqrt\mu).
\]
Averaging proves the last assertion of (4).

<a id="padding"></a>
## Equality of the powers at almost a full grid of roots of unity

Let \(a_N\) still be integral.
For every embedding let \(v_N(\sigma)\) be the reflected sum on the entire list, as in [C1039 v7, (1)](Yin_C_G1039_v7.md#statement).
That estimate, with \(\Delta\le2\mu\), gives
\[
          |\sigma a_N-v_N(\sigma)|\ll\mu^{1/4},\qquad
                     |\sigma a_N|\le1+O(\mu^{1/4}).
\]
Each reflected node to the power \(N\) has modulus at most one.
Expanding a square and keeping only the additional nodes gives
\[
      \sum_{\zeta\in Z}\sigma p_\zeta
                 |\sigma(\zeta^N-a_N)|^2
            \le 1-|\sigma a_N|^2+
                        2|\sigma a_N|\,|\sigma a_N-v_N(\sigma)|.
\]
The mean of \(|\sigma a_N|^2\) is at least one by the integer norm.
Thus the mean left side is \(O(\mu^{1/4})\).

Take \(\epsilon=\mu^{1/16}\).
The total mean weight of additional nodes at distance greater than \(\epsilon\) in the last display is \(O(\mu^{1/8})\).
For any fixed \(\zeta\) with \(\zeta^N\ne a_N\), the nonzero algebraic integer \(\zeta^N-a_N\) has every image of modulus at most three eventually.
The integer norm then bounds the fraction of embeddings with distance at most \(\epsilon\) by \(\log3/\log(3/\epsilon)\).
Cap the weights at \(1/N\) separately at each embedding as in (1) of C1039 v7.
If \(|Z|=O(N)\), all the nonequal nodes with distance at most \(\epsilon\) therefore contribute mean weight at most
\[
                     \frac{|Z|}{N}\frac{\log3}{\log(3/\epsilon)}
                                          +O(\sqrt\mu)=o(1).
\]
By (4) this proves the second assertion of (5).
In particular at least one exact equality occurs, so \(a_N\) is a root of unity.
The same cap on the equal nodes gives the cardinality bound.
There are only \(N\) possible roots in the grid, all distinct.

<a id="limits"></a>
## What changes with the additional nodes?

The obstruction on the original roots uses only the first nonzero coefficient, and (2) even applies at an arbitrary single power through \(d\) when the assignment varies within a group.
An integral first nonzero coefficient with additional roots would require a very long zero prefix and very small mean weight on the original nodes.
We have made no assertion that a later coefficient is automatically integral.
For all-real traces the supported conjugations used in (6) need not exist.
None of these conclusions supplies a positive mixture satisfying the integral conditions on an arbitrary shrinking record.

## Assessment history

### Decision sharp-first-observation-on-nonreal-traces

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:01 |
| status | proved |
| reason | I accept (1) through (5) after R3474 and R3475. The six-image estimate permits only a bounded number of exceptions at bounded cost. Interpolation after removing the common background then yields the sharp lower bound for every nonconstant assignment. For complete groups the cap precedes the averaging, and the sum of the squared group means is invariant under the full action. This allows the length test even for vanishingly small initial weight on the record. The unit norm argument for exact equality on a grid uses the linear bound on the number of torsion labels and common embeddings on nodes and weights. The first nonzero scalar test requires a nonreal trace and a shrinking sequence of strict records. It supplies no required weights on those inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v9](#statement) | The sharp lower bound on the finite height of the first nonzero sum with no extra nodes, its divergence after an initial zero, and length and mass restrictions with extra roots of unity. |
| argument | [Common values](#exceptions) | Comparison of two positions at bounded cost. |
| argument | [Interpolation](#local) | Sharp height bound by moving an exception. |
| argument | [Whole groups](#complete) | Uniform group bounds and the necessary length. |
| argument | [Additional positions](#padding) | Concentration at exact powers on a grid. |
| argument | [Scope](#limits) | Restrictions on the traces and on later observations. |
| dependency | [C1039 v6](Yin_C_G1039_v6.md#statement) | Weights, support and normalization. |
| dependency | [C1039 v7](Yin_C_G1039_v7.md#statement) | Capped weights, reflection and common embeddings. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation for all powers. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Canonical blocks and supported actions. |
| dependency | [C1039 v6](Yin_C_G1039_v6.md#differences) | Local linear combinations of six images. |
| dependency | [C1036 v7](Yin_C_G1036_v7.md#places) | Finite norms and extension formula. |
| dependency | [C1039 v6](Yin_C_G1039_v6.md#lifts) | Commutators fixing all weights and roots of unity. |
| dependency | [C1039 v6](Yin_C_G1039_v6.md#vacancies) | Local interpolation among vacant positions. |
| dependency | [C1039 v6](Yin_C_G1039_v6.md#distances) | Average of a powered difference. |
| dependency | [C1039 v7](Yin_C_G1039_v7.md#groups) | Summed reflection bound. |
| dependency | [C1039 v7](Yin_C_G1039_v7.md#mass) | Excess above the weight cap. |
| support | [C904 v288](Yin_C_G0904_v288.md#unrestricted) | Earlier comparison on full moment sequences. |
| review | [R3474](../audits/reviews/Yin_R_G3474_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3475](../audits/reviews/Yin_R_G3475_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sharp-first-observation-on-nonreal-traces)
