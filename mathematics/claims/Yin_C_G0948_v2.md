---
author: Yin
---

# Simultaneous modular tests from an indexed family of powers

<a id="origin"></a>
## Using every level of a triangular change of columns

I developed this estimate on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
Shiwei Chen's [§6.2, pp. 14–15](../audits/literature/Che26c/Yin_U001.md#columns) uses the determinant of one set of columns at a prime and replaces a prescribed number of levels at a cost given by the sizes of successive sumsets.
Here we keep the whole decreasing list of levels and pair it with the distribution of valuations.
The same nonzero determinant works for all primes.
The polynomial and its support inside the given set may vary independently at every prime.
The [earlier formulation](Yin_C_G0948_v1.md#statement) used a set of values for the rank condition.
Here the family is indexed by the exponents and all columns count, including coincident values.
We also compare the successive sizes for an entire arithmetic box when its distinct parameter vectors can describe the same exponent.

<a id="statement"></a>
## Finite inequalities

Use natural logarithms and [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
Let \(\alpha\) be a nonzero algebraic integer with monic minimal polynomial \(P\) of degree \(d\) and conjugates \(\alpha_1,\ldots,\alpha_d\).
Fix a set \(S\) of \(k\ge2\) nonnegative integer exponents with least element zero and largest element \(N\).
Write \(jS\) for the set of sums of \(j\) elements, with repetitions allowed, and \(0S=\{0\}\).
Fix an integer \(T\ge1\) and assume
\[
          \left(c_a\in\mathbb Q,\quad
                       \sum_{a\in TS}c_a\alpha^a=0\right)
                    \quad\Longrightarrow\quad c_a=0\quad(a\in TS).      \tag{1}
\]
This means independence of the indexed family \((\alpha^a)_{a\in TS}\).
If two distinct exponents in \(TS\) give the same value, (1) fails.
Put \(K_j=|jS|,\ K=K_T,\ u_+=\max(u,0)\), and on \([0,1]\) define
\[
       \Psi_T(u)=\frac1T\sum_{j=1}^T
                         \left(u-1+\frac{K_{T-j}}K\right)_+ .
\]
For each prime \(p\) fix an embedding of the splitting field into \(\overline{\mathbb Q}_p\) and use \(v_p(p)=1,\ v_p(0)=+\infty\).
Independently at that prime choose a polynomial \(A_p\) with coefficients in the valuation ring of \(\overline{\mathbb Q}_p\), at least one a unit, and support contained in \(S\).
For \(t>0\) put
\[
             f_p(t)=\frac1d\#\{i:v_p(A_p(\alpha_i))\ge t\}.
\]
Then
\[
       \boxed{\quad\sum_p(\log p)\int_0^\infty\Psi_T(f_p(t))\,dt
                      \le Nh(\alpha)+\frac{\log K}{2T}.\quad}           \tag{2}
\]
Nonnegative sums may be taken as suprema of finite subsums.
There is no bound required on the size of the set of primes, the coefficients or any finite clipping depth.

At each prime define
\[
 \Delta_p=\frac1d\max_{\substack{0\ne A\in\mathbb F_p[X]\\
                               \operatorname{supp} A\subseteq S}}
                        \deg\gcd(\bar P,A).
\]
Here \(\bar P\) denotes reduction modulo \(p\) and the gcd counts multiplicities.
Then
\[
             \boxed{\quad
                 \sum_p(\log p)\Psi_T(\Delta_p)
                       \le Nh(\alpha)+\frac{\log K}{2T}.\quad}           \tag{3}
\]

In both inequalities one may use
\[
              \Psi_T(u)\ \ge\
                 \frac{(u-R/T)_+^2}{2R},\qquad R=k-1.                  \tag{4}
\]
If \(S\) is the entire image
\[
        S=\left\{c+\sum_{i=1}^{r} a_i v_i:
                       0\le v_i\le b_i,\quad v_i\in\mathbb Z\right\}
\]
with integers \(c,a_i\) and nonnegative integers \(b_i\), one may also take \(R=r\), regardless of collisions or zero steps.
In this case \(K\le\prod_i(Tb_i+1)\).

<a id="determinant"></a>
## Selecting the determinant before the primes

The \(d\) by \(K\) complex matrix with entries \(\alpha_i^a\) has rank \(K\).
Indeed the coordinate matrix in the power basis of \(\alpha\) has rational rank \(K\) by (1), and the matrix of the embeddings of this basis is an invertible Vandermonde matrix.
Choose one nonzero determinant \(D\) of order \(K\).
It is an algebraic integer in the splitting field \(L\) of \(P\).
Let \(\Gamma=\operatorname{Gal}(L/\mathbb Q)\).
The product of all \(\sigma D\) for \(\sigma\in\Gamma\) is a nonzero rational integer.
Every chosen row visits every conjugate equally often.
As in [Che26c, (6.4)](../audits/literature/Che26c/Yin_U001.md#columns), Hadamard's inequality applied to the original rows gives
\[
   \frac1{|\Gamma|}\sum_{\sigma\in\Gamma}\log|\sigma D|
           \le K\left(\tfrac12\log K+TN h(\alpha)\right),              \tag{5}
\]
since the norm of the row at \(\alpha_i\) is at most \(\sqrt K\max(1,|\alpha_i|)^{TN}\).
The same left side equals
\[
        \sum_p\frac{\log p}{|\Gamma|}
                         \sum_{\sigma\in\Gamma}v_p(\sigma D)
\]
by factoring the absolute value of the rational integer.
The embeddings used to take these valuations may be fixed independently at all primes.

<a id="local"></a>
## Pairing the valuation depths with the powers used in the columns

Fix \(p\) and abbreviate \(A=A_p\).
Let \(a_0\in S\) be the highest exponent of \(A\) whose coefficient has valuation zero.
Use the nested sets
\[
           B_j=ja_0+(T-j)S,\qquad 0\le j\le T,\qquad
                  j_a=\max\{j:a\in B_j\}\quad(a\in TS).
\]
They are nested since \(a_0\in S\).
Replace the column at \(a\) by evaluation of
\[
                             X^{a-j_a a_0}A^{j_a}.
\]
This polynomial is supported on \(TS\).
After reduction in the residue field its highest exponent is \(a\) and that coefficient is nonzero.
Thus the change of columns is triangular modulo the maximal ideal with nonzero diagonal, even if higher terms of \(A\) have positive valuation.
Its determinant has valuation zero.
This is the [triangular replacement of Chen](../audits/literature/Che26c/Yin_U001.md#columns) at all levels, with the pivot taken after reduction.

Apply the same replacement to the rows of each \(\sigma D\) in the chosen embedding, with coefficients of \(A\) fixed at this prime.
The resulting determinant has the original valuation.
On a chosen row at \(\alpha_i\) the new entry in column \(a\) has valuation at least \(j_a v_p(A(\alpha_i))\), since \(\alpha_i\) is integral.
Use zero for this product when \(j_a=0\), including at an exact zero of \(A\).

Let \(u_\sigma(t)\) be the fraction of these \(K\) rows with depth at least \(t>0\).
In any permutation term exactly \(K_{T-j}\) columns have \(j_a\ge j\).
At least
\[
                      \big(K u_\sigma(t)+K_{T-j}-K\big)_+
\]
of them are paired with rows of depth at least \(t\).
Integrate this count over \(0<t\le M\) and sum over \(1\le j\le T\).
This gives a lower bound for the valuation of every permutation term by writing a nonnegative depth as an integral of its indicators.
Thus
\[
                     v_p(\sigma D)\ge KT\int_0^M\Psi_T(u_\sigma(t))\,dt .
\]
For each \(t\), the average of \(u_\sigma(t)\) over \(\Gamma\) equals \(f_p(t)\) by the same transitivity as in (5).
Convexity of \(\Psi_T\) bounds the average of the right side below by \(KT\int_0^M\Psi_T(f_p(t))\,dt\).
Take any finite set of primes, sum with weights \(\log p\), use (5), and then let \(M\) and the finite set increase.
This proves (2).
It permits arbitrary choices of \(A_p\) after the primes and the local embeddings have been chosen.

<a id="gcd"></a>
## Common factors with multiplicities

At each prime choose a maximizing test for \(\Delta_p\) and lift it to an integral polynomial \(A_p\) on the same support.
By [Che26c, Lemma 6.1](../audits/literature/Che26c/Yin_U001.md#multiplicity),
\[
                  \int_0^1 f_p(t)\,dt=
             \frac1d\sum_i\min\{1,v_p(A_p(\alpha_i))\}\ge\Delta_p .
\]
The bound does not require distinct residue roots.
For completeness, multiplication by \(A_p\) in the power basis modulo \(P\) has reduced rank \(r=d-d\Delta_p\) because its kernel consists of multiples of \(\bar P/\gcd(\bar P,\bar A_p)\).
All minors of size \(j\) have valuation at least \((j-r)_+\) by integral row reduction above \(p\) and the inverse row operation.
Hence all products of \(j\) eigenvalues counted with separate indices have at least that valuation, by taking the exterior power divided by \(p^{(j-r)_+}\).
Its matrix is integral, and the eigenvalues before division are the products of the \(A_p(\alpha_i)\) by diagonalizing the power basis over the splitting field.
Choosing \(j\) to count the valuations below one gives a capped sum at least \(d-j+(j-r)_+\), including \(j=0\).
Now convexity and monotonicity of \(\Psi_T\) give (3) from (2).

<a id="shape"></a>
## Size estimates on successive sumsets

By [Che26c, Lemma 2.1](../audits/literature/Che26c/Yin_U001.md#growth) with singleton offset,
\[
     \frac{K_{T-j}}{K_T}\ge\prod_{\ell=1}^{k-1}
                           \frac{T-j+\ell}{T+\ell}
                        \ge(1-j/T)^{k-1}.
\]
Indeed the lemma gives \(nK_n\le(n+k-1)K_{n-1}\), which telescopes to the first bound.
For the arithmetic box one can instead use
\[
                    \frac{K_{T-j}}{K_T}\ge(1-j/T)^r .                  \tag{6}
\]
To see this put \(s=T-j\) and represent \(nS\) using all integer vectors in the box \(0\le v_i\le nb_i\) and translation \(nc\), for each \(n\ge0\).
Every vector in this box is possible by splitting its entries independently into \(n\) allowed parts.
Use the lexicographically least vector for each represented sum.

Take independent uniform random variables \(U_i\) in \([0,1)\) and put
\[
                 V_i=\lfloor(Tb_i+1)U_i\rfloor,\qquad
                 W_i=\lfloor(sb_i+1)U_i\rfloor .
\]
The two vectors are uniform in their respective boxes and \(0\le V_i-W_i\le (T-s)b_i\).
If \(V\) is least for its sum at level \(T\), then \(W\) is least at level \(s\).
Otherwise adding \(V-W\) to a smaller representative at level \(s\) gives a smaller representative at level \(T\), since the addition preserves order and stays inside the larger box.
It follows that
\[
                \frac{K_s}{\prod_i(sb_i+1)}
                       \ge\frac{K_T}{\prod_i(Tb_i+1)} ,
\]
proving (6).
This also proves the stated upper bound on \(K\).

With either value of \(R\) the ratio in \(\Psi_T\) is at least \(1-Rj/T\).
The decreasing function \(t\mapsto(u-Rt)_+\) therefore gives
\[
           \Psi_T(u)\ge\frac1T\sum_{j=1}^T(u-Rj/T)_+
                    \ge\int_{1/T}^{1+1/T}(u-Rt)_+\,dt
                    =\frac{(u-R/T)_+^2}{2R} ,
\]
since \(R\ge1\) and \(0\le u\le1\).
This proves (4).

<a id="limits"></a>
## What escapes the estimate

The tests may change at every prime, but their supports must stay in the same \(S\) for the application of one determinant.
The function \(\Psi_T\) vanishes for \(u\le1-K_{T-1}/K_T\).
An unbounded depth on a sufficiently small fraction of the rows can therefore be invisible.
The comparison neither supplies a test of large mass nor proves the independence hypothesis (1).

## Assessment history

### Decision indexed-simultaneous-tests

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:29 |
| status | proved |
| reason | I accept (2) through (6) under the explicitly indexed independence hypothesis (1) after R2406. The new condition counts all K columns and excludes the literal singleton counterexample to v1. I checked the pivot chosen after reduction, the threshold counts for every permutation term, and convexity on averaging the conjugate determinants. The estimate sums over all primes and all depths for tests on a common support, retaining the stated threshold below which no charge follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C948 v2](#statement) | Simultaneous upper bounds from one determinant for local test polynomials and for common factors with multiplicities. |
| argument | [One minor](#determinant) | Nonvanishing by the full indexed condition. |
| argument | [Depth distribution](#local) | All powers of the triangular replacement and the average of the row counts. |
| argument | [Common factors](#gcd) | Comparison with the multiplicity in a reduction. |
| argument | [Sumsets](#shape) | The general lower bound and the bound for a box with collisions. |
| argument | [Threshold](#limits) | Costs undetected by the inequality. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#columns) | The full rank triangular replacement and the norm estimate. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#multiplicity) | Capped valuations and the degree of the gcd. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#growth) | Successive sumset sizes. |
| support | [C948 v1](Yin_C_G0948_v1.md#statement) | Earlier set formulation, superseded for the determinant estimate. |
| support | [R2405](../audits/reviews/Yin_R_G2405_v1.md#finding) | Counterexample under literal set independence. |
| review | [R2406](../audits/reviews/Yin_R_G2406_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-indexed-simultaneous-tests)
