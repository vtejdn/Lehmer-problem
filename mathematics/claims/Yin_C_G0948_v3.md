---
author: Yin
---

# A modular measure bound for supports of small doubling

<a id="origin"></a>
## Dependence on the number of exponents

I developed this estimate for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
[Chen's modular test](../audits/literature/Che26c/Yin_U001.md#che26c-u001) uses powers indexed by the sums of a fixed number of positions from the test.
In [Che26c, (6.1)–(6.2), p. 13](../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=13), the bound on the number of columns grows exponentially in the number of positions times its logarithm at fixed detection proportion.
Here we assume a bound on doubling or an arithmetic box of fixed dimension and allow the number of positions to grow.
A choice of level with many columns retained gives a bound polynomial in that number, with a logarithmic loss.
We use the [full distribution estimate](Yin_C_G0948_v2.md#statement) at full rank and [Chen's rank lemma](../audits/literature/Che26c/Yin_U001.md#rank) otherwise.

<a id="statement"></a>
## A common factor modulo one prime

Let \(P\in\mathbb Z[X]\) be monic of degree \(d>0\) without zero or torsion roots.
At a prime \(p\) suppose \(0\ne A\in\mathbb F_p[X]\) is supported on a set \(S\) of \(k\ge2\) distinct integers in \([0,N]\), with \(0,N\in S\).
We permit unused exponents in \(S\).
Assume
\[
           \deg\gcd(\bar P,A)\ge\delta d,\qquad 0<\delta\le1 .           \tag{1}
\]
The gcd counts multiplicities and \(\bar P\) denotes reduction.
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\), including all roots with their multiplicities, and natural logarithms.
For \(n\ge1\) let \(K_n=|nS|\) with repetitions allowed in the \(n\)-fold sumset.

Fix \(C\ge1\) and an integer \(r\ge1\).
Suppose for all positive integers \(n\) that
\[
              K_n\le C k n^r,\qquad K_{2n}\le C K_n.                   \tag{2}
\]
Set
\[
              U=1+\frac{\log(2k/\delta)}{\log p}.
\]
There is a positive constant depending only on \(C,r\) such that
\[
       \boxed{\quad m(P)\gg_{C,r}
            \frac dN\,\frac{\delta^{4r+3}}{k^2 U^{\,2r+1}}.\quad}       \tag{3}
\]
In particular the following choices are valid.

* If \(S\) is the entire affine image in \(\mathbb Z\) of a box
  \(\prod_{i=1}^{r}\{0,\ldots,b_i\}\) under an integral affine map, (2) holds with \(C=2^r\) independently of the side lengths and any collisions.
  In two directions the powers of \(\delta\) and \(U\) in (3) are \(11\) and \(5\) respectively.
* If \(|S+S|\le H k\) for a fixed \(H\ge1\), one can take \(r=\lceil H^4\rceil\) and \(C\) depending only on \(H\).
  The conclusion requires no description of \(S\) by a progression.

In either case when \(\delta\) is bounded below and \(p\ge k^\epsilon\) for fixed \(\epsilon>0\), the bound has order at least a constant times \(d/(N k^2)\).
The implicit constant then also depends on \(\epsilon\) and the given lower bound on \(\delta\).
The estimate is for the original polynomial.
It requires no integral multiple of \(P\) supported on the test positions.

<a id="level"></a>
## Choosing a power of the test

Write \(\eta=\delta/2\) and let
\[
       J=\left\lceil 4(1+\log C)/\eta\right\rceil,\qquad
       q=\left\lceil B U/\eta\right\rceil ,
\]
where \(B\ge1\) is a sufficiently large constant depending only on \(C,r\).
There is an integer \(T\in\{(J+1)q,\ldots,2Jq\}\) divisible by \(q\) such that
\[
                  K_{T-q}\ge (1-\eta/4)K_T .                           \tag{4}
\]
Indeed the product of the \(J\) adjacent ratios on this grid is \(K_{Jq}/K_{2Jq}\ge1/C\).
At least one is at least \(C^{-1/J}\ge1-\eta/4\).
All \(K_n\) are nondecreasing because \(0\in S\).
The [function in C948 v2](Yin_C_G0948_v2.md#statement) therefore satisfies
\[
          \Psi_T(\eta)\ge\frac{3q\eta}{4T}\ge\frac{3\eta}{8J}.          \tag{5}
\]
The parameters can be chosen with
\[
     T\ll_{C,r}\delta^{-2}U,\qquad
                       \log K_T\le\tfrac12 q\eta\log p .               \tag{6}
\]
For the second inequality, \(T\le c_C B U/\eta^2\) with \(c_C\) independent of \(B\).
Then (2) gives
\[
    \log K_T\le\log(Ck)+r(\log c_C+\log B+\log U+2\log(1/\eta)).
\]
We have \(U\log p\ge\log(2k/\delta)\), \(\log U\le U\) and \(\log p\ge\log2\).
Consequently the right side is at most \(c_{C,r}(1+\log B)U\log p\) with the constant independent of \(B\).
Taking \(B\) large gives (6) by \(q\eta\ge B U\).
Fix such a choice for the rest of the proof.

<a id="factor"></a>
## Passing to individual irreducible factors

Lift \(A\) to an integral polynomial \(A_0\) on the same positions and count all roots of \(P\) at a fixed embedding in \(\overline{\mathbb Q}_p\).
Use \(v_p(p)=1\) and \(v_p(0)=+\infty\).
By [Che26c, Lemma 6.1](../audits/literature/Che26c/Yin_U001.md#multiplicity), the sum of \(\min(1,v_p(A_0(\alpha)))\) on this list is at least \(\delta d\).
Select the monic irreducible factors over \(\mathbb Q\) for which the average on their roots is at least \(\eta\).
These factors are integral by monicity and [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
Retain repetitions and denote the sum of the selected degrees by \(d_*\).
Then \(\delta d\le d_*+\eta(d-d_*)\), so \(d_*\ge\delta d/2\).

Let \(\alpha\) be a root of a selected factor, with [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
If the family \((\alpha^a)_{a\in TS}\) is linearly dependent over \(\mathbb Q\), [Che26c, Lemma 5.2](../audits/literature/Che26c/Yin_U001.md#rank) gives
\[
              TN h>\frac1{1024K_T^2}.
\]
Indeed all columns have exponents between zero and \(TN\), a rational dependence persists at every conjugate and \(\alpha\) is a nonzero nontorsion algebraic integer.
Therefore
\[
             Nh\gg_{C,r}\frac1{k^2 T^{2r+1}}
                     \gg_{C,r}\frac{\delta^{4r+2}}{k^2 U^{2r+1}}.        \tag{7}
\]

If the powers are independent, use [C948 v2, (2)](Yin_C_G0948_v2.md#statement) on the selected factor with \(A_0\) at \(p\).
Over the interval of depths from zero to one the mean fraction of conjugates at least that deep is at least \(\eta\), by the selection of this factor.
By convexity and monotonicity of \(\Psi_T\), (5) and (6) give
\[
       Nh\ge\Psi_T(\eta)\log p-\frac{\log K_T}{2T}
                    \ge\frac{q\eta}{2T}\log p\gg_C \delta^2\log p .
\]
This implies (7) as well.
Multiply by the degree of the selected factor, divide by \(N\) when passing from \(Nh\) to \(h\), and sum.
The selected degrees total at least \(\delta d/2\), and all other factors have nonnegative measure.
This proves (3).

<a id="box"></a>
## Images of boxes

The [count with uniform integer vectors in C948 v2](Yin_C_G0948_v2.md#shape) gives \(K_s/K_t\ge(s/t)^r\) for \(1\le s\le t\).
It applies to the distinct images and allows all overlaps in the box description.
Taking \((s,t)=(1,n)\) and \((n,2n)\) proves (2) with \(C=2^r\).
This gives a bound in terms of the number of distinct allowed exponents even if the original box is much larger.

<a id="doubling"></a>
## Small doubling and all the successive sums

Assume \(|S+S|\le H k\), so \(H\ge1\).
We give the additive estimates needed for (2).
Choose a nonempty \(Y\subseteq S\) minimizing \(a=|Y+S|/|Y|\), so \(a\le H\).
The [minimal growth inequality of Petridis](../audits/literature/Pet12/readme.md#edition) gives
\[
                            |Y+S+B|\le a|Y+B|
\]
for finite nonempty \(B\).
Indeed add one translate \(Y+b\) to the preceding union.
If \(Y_0+b\) is its intersection with that union, the new part after addition of \(S\) has size at most \(|Y+S|-|Y_0+S|\le a(|Y|-|Y_0|)\), also for \(Y_0\) empty.
Adding the increments proves the estimate.
It follows inductively that \(|Y+nS|\le H^n|Y|\).
By [Ruzsa's triangle inequality](../audits/literature/Tao08/readme.md#triangle) with intermediate set \(-Y\),
\[
                  |nS-mS|\,|Y|
                        \le|nS+Y|\,|Y+mS|\le H^{n+m}|Y|^2
                                                     \qquad(n,m\ge1).
\]
For the first inequality fix a representing pair for each difference.
Adding \(y\in Y\) to both members of the pair gives an injection into the product on the right, since the difference recovers the pair and then \(y\).

We have \(|S+(2S-S)|=|3S-S|\le H^4 k\).
Use [Ruzsa's covering lemma](../audits/literature/Tao08/readme.md#covering) with \(S\) as the translating set.
It gives \(X\subseteq2S-S\) of size \(1\le m\le H^4\) with \(2S-S\subseteq X+S-S\).
Indeed take a maximal collection of disjoint translates of \(S\) by elements of \(2S-S\).
The size bound follows by counting and every other translate meets one of these.
Since \(S\subseteq S-S\), induction now gives
\[
                   nS\subseteq(n-1)X+S-S\qquad(n\ge1).                 \tag{8}
\]
For the induction add \(S\) and use the covering of \(2S-S\).
The multiplicities of any \(m-1\) specified elements of \(X\) determine the last multiplicity at a fixed sum length.
Thus \(|(n-1)X|\le n^{m-1}\), giving \(K_n\le n^{m-1} H^2 k\).

To control the ratio at a given \(n\ge2\), use (8) at \(2n\).
Enumerate \(X=\{x_1,\ldots,x_m\}\), writing \(x_i=a_i+b_i-c_i\) with \(a_i,b_i,c_i\in S\).
For
\[
                 q=1+\left\lfloor\frac{n-2}{2m}\right\rfloor
\]
partition each multiplicity in a sum of \(2n-1\) members of \(X\) into intervals of \(q\) consecutive integers starting at zero.
There are at most \(8m+1\) intervals per coordinate.
For \(n\ge4\) this follows from \(q\ge n/(4m)\), and for \(n=2,3\) it follows directly.
For a fixed choice of intervals, subtract their left endpoints times the corresponding \(x_i\) from the sum.
The remainder is \(\sum_i u_i x_i\) with \(0\le u_i<q\).
Adding the fixed \((q-1)\sum_i c_i\) to it gives
\[
            \sum_i\big(u_i a_i+u_i b_i+(q-1-u_i)c_i\big)
                       \in 2m(q-1)S\subseteq(n-2)S ,
\]
using \(0\in S\) for the padding.
Consequently \(2nS\) is covered by at most \((8m+1)^m\) translates of \((n-1)S-S\).
Ruzsa's triangle inequality with intermediate set \(-S\) gives
\[
                  |(n-1)S-S|\,|S|\le |nS|\,|S+S| .
\]
Thus \(K_{2n}\le H(8m+1)^m K_n\) for \(n\ge2\), and \(n=1\) is the original assumption.
This proves both parts of (2) with the announced exponent.

<a id="limits"></a>
## Growth that still matters

The use of Lemma 5.2 retains the [statement-level scope for Voutier's degree estimate](../audits/literature/Vou96/Yin_U001.md#height).
The modular test can vary with \(P\), but the uniform constant in (3) requires the fixed growth parameters in (2).
For bounded \(k\), positive detection proportion and \(N=O(d)\), a uniform gap was already given by [Che26c, Theorem 3](../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=3).
Here a fixed doubling bound still permits \(k\) to grow, and even the support of a dense polynomial in a short interval can have small doubling.
In that case (3) alone leaves a loss in \(k\).
The proof supplies no uniformly small detecting set for every input.

## Assessment history

### Decision growing-supports

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:37 |
| status | proved |
| reason | I accept (3) and both specializations after R2408. The level with a bounded loss in the ratio of sumset sizes gives the full rank charge. The other case uses the power column estimate checked in Che26c U001 and R2408 at the recorded Voutier scope. I checked the passage to individual factors, with repetitions, and the translated covering for every n. In the comparison to Chen's earlier theorem the endpoint convention requires either the direct integer bound when p divides the nonzero constant coefficient of P, or removal of the initial power from the test, leaving a positive degree by positive detection. This qualification affects only the comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C948 v3](#statement) | A quantitative modular estimate for supports with polynomial growth and a uniform doubling bound, including arithmetic boxes and sets of small doubling. |
| argument | [Selection](#level) | Number of retained levels and the quantitative bound on the number of columns. |
| argument | [Factors](#factor) | Selecting a positive fraction of the degree and both rank alternatives. |
| argument | [Arithmetic boxes](#box) | Counting the distinct images in the presence of collisions. |
| argument | [Doubling](#doubling) | Iteration of the covering and a uniform ratio at every scale. |
| argument | [Scope](#limits) | Dependence on growth and on the number of positions. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#statement) | The corrected simultaneous determinant estimate. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#shape) | The uniform box comparison. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#rank) | Rank of the power columns. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#multiplicity) | Multiplicity estimate at the selected prime. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Explicit degree bound in the rank lemma. |
| support | [Che26c](../audits/literature/Che26c/Yin_U001.md#che26c-u001) | Earlier modular test at the inspected scope. |
| support | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Gauss's lemma for monic factors. |
| support | [Pet12](../audits/literature/Pet12/readme.md#edition) | Attribution for minimal growth, proved in the argument. |
| support | [Tao08](../audits/literature/Tao08/readme.md#triangle) | Attribution for the triangle inequality, proved here. |
| support | [Tao08](../audits/literature/Tao08/readme.md#covering) | Attribution for the covering argument, proved here. |
| review | [R2408](../audits/reviews/Yin_R_G2408_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-growing-supports)
