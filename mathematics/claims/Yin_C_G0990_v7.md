---
author: Yin
---

# Disjoint positive sums at a nearby length on a shrinking sequence of records

For any fixed number of equal positive sums, one can forbid every repetition of an exponent without changing the exponential rate at some length just below the prescribed length.
We prove this when the logarithmic measure times a logarithm of the degree tends to zero.
The number of available exponents can grow arbitrarily fast.
We also allow a sparse list of forbidden pairs.

<a id="origin"></a>
## Passing from a count over lengths to a particular length

On 30 December 2026 UTC I continued [the comparison in S67](../strategies/Yin_S_G0067.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [two sides in v4](Yin_C_G0990_v4.md#statement) allow a loss of disjointness within either side.
The [weighted estimate in v5](Yin_C_G0990_v5.md#statement) enforces disjointness but sums over all lengths and requires control of the logarithm of the total expected size.
I apply the argument separately on short intervals after a random selection of exponents that avoids the forbidden pairs.
The upper bound on the number of unrestricted solutions then limits how many terms can have been lost in the deletion of common sets.

<a id="statement"></a>
## The length and the common values

Take [shrinking strict records](Yin_C_G0933_v35.md#records) as in [v4](Yin_C_G0990_v4.md#statement).
Thus \(\alpha\) has monic irreducible reciprocal minimal polynomial of degree \(d\to\infty\), with total logarithmic Mahler measure \(\mu\to0^+\).
All logarithms are natural.
Write
\[
 I=\{0,\ldots,n-1\},\qquad n\ge d,\qquad
 a=n\mu\to\infty,\qquad d\log(2n)=o(a).
\]
Fix an integer \(r\ge2\) and take positive integers \(L\) with \(L/a\to\lambda>0\).
Use the parameters
\[
 s=\frac{r\lambda}{r-1},\qquad \theta=\min(1,s),\qquad
 C=(r-1)\theta-r\lambda\log\theta,\qquad m=\lfloor\theta n\rfloor .
\]
Let \(B\subseteq I\) have size \(o(n)\) and let \(H\subseteq I^2\) be symmetric and contain the diagonal.
Put
\[
 J=\log(2d/\mu),\qquad w=\mu |H|/n,\qquad G=\log(1/(wJ)).
\]
Assume
\[
                         wJ\longrightarrow0 .                         \tag{1}
\]
For the diagonal alone this is equivalent to \(\mu\log d\to0\), since \(\mu\log(1/\mu)\to0\).

For a positive integer \(\ell\), draw \(r\) independent words of length \(\ell\) with all letters independent and uniform in \(I\).
For word \(i\) let \(Y_i\) be the sum of \(\alpha^j\) over its letters \(j\), counting repetitions.
Write \(E_\ell\) for equality of all the \(Y_i\).
Let \(D_\ell\) require every letter to be below \(m\) and outside \(B\), with no two distinct slots among **all** \(r\ell\) slots having letters related by \(H\).

There is a choice of positive integers \(\ell\le L\), eventually, with
\[
 \boxed{\quad (L-\ell)G=o(a),\qquad
              \log\Pr(E_\ell\cap D_\ell)=-Ca+o(a).\quad}              \tag{2}
\]
These events use \(\exp(\theta a+o(a))\) different common values.
For every fixed \(0<\eta<\theta\), some \(c>0\) gives
\[
           \Pr(E_\ell,\ Y_1\in T)\le e^{-(C+c)a}
         \qquad (|T|\le e^{(\theta-\eta)a})                            \tag{3}
\]
eventually.
Thus their exponential rate cannot be attained with fewer values on the exponential scale.

<a id="selection"></a>
## Short intervals and a random choice of positions

Take
\[
 q=\left\lceil\frac{a}{(dJ)^2}\right\rceil,\qquad
 b=\frac aq,\qquad p=\mu\sqrt{J/w},\qquad t=\mu/p,\qquad
 \delta=\sqrt{t/J}.
\]
Here \(q\) counts intervals, and \(b\to\infty\) measures their size in units of \(1/\mu\) up to a constant.
In fact \(b\le(dJ)^2\).
For \(q>1\) we have \(b\ge(dJ)^2/2\), and for \(q=1\) we have \(b=a\).
In both cases
\[
     \log(b/\mu)=O(J),\qquad d\log(2b)=o(b).
\]
For \(q=1\) the second estimate follows from the length hypothesis.
Since \(w\ge\mu\) we have
\[
  0<p\le\sqrt{\mu J}\to0,\qquad
  p|H|/n=tJ=\sqrt{wJ}\to0,\qquad
  \delta J=t/\delta=e^{-G/4}.
\]

Partition \(\{0,\ldots,m-1\}\) into \(q\) consecutive intervals of lengths differing by at most one.
Each length is \((\theta+o(1))b/\mu\).
Choose each position in the prefix independently with probability \(p\).
Remove chosen members of \(B\) and both endpoints of every off-diagonal pair of \(H\) with both endpoints chosen.
Write \(M\) for the remaining set, \(M_i\) for its part in interval \(i\) of length \(m_i\).
The expected total removed is at most \(p|B|+2p^2|H|=o(pm)\).
Before removals, the sum of the expected absolute deviations of the counts from \(p m_i\) is at most \(\sum_i\sqrt{p m_i}\le\sqrt{qpm}=o(pm)\), since \(pm/q\sim\theta b/t\to\infty\).

Thus with probability tending to one we have
\[
        |M|\le2pm,\qquad
        |M_i|=(\theta+o(1))b/t
                  \quad\text{for all but }o(q)\text{ intervals}.       \tag{4}
\]
Indeed Markov's inequality first bounds the sum of absolute deviations after removal by \(\varepsilon^2 pm\) with probability tending to one for some deterministic \(\varepsilon\to0\).
At most \(\varepsilon q\) intervals then have deviation above \(\varepsilon pm/q\).
Use the other intervals and distribute \(L\) among them as evenly as possible.
The resulting integer lengths \(L_i\) sum to \(L\) and satisfy \(L_i=(\lambda+o(1))b\) uniformly.
The selection of intervals and lengths can be fixed for each realization satisfying (4).

<a id="deletion"></a>
## Comparing the counts before and after deletion

For a set \(V\) of positions let \(U_j(V)\) count ordered tuples of \(r\) subsets of \(V\) of size \(j\) with equal sums of the powers.
Write \(N_j(V)\) for the count with pairwise disjoint sets.
Both counts are one when \(j=0\).
For each interval used, translate its positions to begin at zero, multiplying the sums by a common nonzero factor.
The [embedding count](Yin_C_G0933_v88.md#cells) bounds the number of possible sums at size \(L_i\) by
\[
           (8L_i)^d\exp(m_i\mu)=\exp(\theta b+o(b)).
\]
Indeed the modulus at a conjugate \(\beta\) is at most \(L_i\max(1,|\beta|)^{m_i}\).
The product of cell counts distinguishes the sums by the algebraic norm.
By convexity of the \(r\)-th power,
\[
    U_{L_i}(M_i)\ge \binom{|M_i|}{L_i}^{r}
                            \exp(-(r-1)\theta b-o(b)).
\]
For \(j=o(v)\), \(j\to\infty\), we have
\(\log\binom vj=j(1+\log(v/j))+O(j^2/v+\log(2j))\)
by summing logarithms and comparing the factorial with the integral of the logarithm.
Using (4) and \(L_i/|M_i|=O(t)\) gives, with products over the intervals used,
\[
    t^{rL}\prod_i U_{L_i}(M_i)\ \ge\ \exp(Aa-o(a)),\qquad
    A=r\lambda(1+\log(\theta/\lambda))-(r-1)\theta
      =r\lambda(1-\log\lambda)-C .                                    \tag{5}
\]

Apply the [deletion of a common set in v5](Yin_C_G0990_v5.md#cores) at each \(L_i\), with the above \(\delta\) and a single bound \(k=\lceil 2(\lambda+1)b\rceil\) on the set sizes.
Indeed, \(\delta\log k=O(\delta J)=o(1)\), so the [disjoint sampling estimate (2) in v5](Yin_C_G0990_v5.md#spread) costs a factor of at most \(\exp(o(b))\), uniformly.
The maximization and deletion argument there through its inequality for one length uses only that estimate, the class partition and \(L_i\le k\).
It gives
\[
  \exp(-o(b))U_{L_i}(M_i)
  \ \le\ \sum_{h_i=0}^{L_i}
   \binom{|M_i|}{h_i}\delta^{-(r-1)h_i}N_{L_i-h_i}(M_i).
\]
In a term of the product with \(\sum_i h_i=h\), the common sets have a union of size \(h\) in \(M\).
The remaining tuples give a tuple counted by \(N_{L-h}(M)\) because the intervals are disjoint and each gives equality separately.
The union and the remaining tuple determine the choices of subsets on every interval by restriction, including their sizes.
Consequently (5) gives
\[
     \exp(Aa-o(a))
       \le t^{rL}\sum_{h=0}^L
          \binom{\lceil2pm\rceil}h\delta^{-(r-1)h}N_{L-h}(M).           \tag{6}
\]

Let \(N_j^*\) count ordered disjoint tuples of equal sums of size \(j\) in the prefix satisfying the exclusions of \(D_j\), with \(N_0^*=1\).
Every tuple counted on \(M\) satisfies these exclusions.
A fixed tuple of size \(j\) in \(N_j^*\) requires \(rj\) distinct initial choices to survive and has probability at most \(p^{rj}\) of occurring on \(M\).
Average (6) on the event in (4), multiplying both sides by its indicator before taking expectations.
The probability of that event tends to one and \(tp=\mu\), so
\[
  \exp(Aa-o(a))\le\sum_{h=0}^L b_h Q_{L-h},
 \qquad
 b_h=\binom{\lceil2pm\rceil}h(t^r/\delta^{r-1})^h,\qquad
 Q_j=\mu^{rj}N_j^* .                                                    \tag{7}
\]

<a id="length"></a>
## Limiting the number of deleted letters

With \(c_0=(r-1)/8\) we have
\[
 \sum_{h=0}^{L} b_h e^{c_0Gh}
 \le \exp\left(\lceil 2pm\rceil t(t/\delta)^{r-1}e^{c_0G}\right)
 =\exp(o(a)),
\]
since \(pmt=O(a)\) and \(t/\delta=e^{-G/4}\).
Take a maximizing term of (7).
Since \(\log(L+1)=o(a)\), at this \(h\) we have
\[
                \log Q_{L-h}\ge Aa+c_0Gh-o(a).                        \tag{8}
\]
On the other hand \(Q_j\le (\mu^j\binom nj)^r\le(1+\mu)^{rn}\le e^{ra}\).
Thus \(Gh=O(a)\), and \(G\to\infty\) gives \(h=o(a)\).

Write \(\ell=L-h\), so \(\ell/a\to\lambda\).
Ordering the sets in the tuple internally gives
\[
 \log\Pr(E_\ell\cap D_\ell)
   =\log Q_\ell+r\log(\ell!/a^\ell)
   =\log Q_\ell-r\lambda(1-\log\lambda)a+o(a).
\]
The [unrestricted upper bound in v4](Yin_C_G0990_v4.md#upper) for this length gives \(\log Q_\ell\le Aa+o(a)\).
Combining this with (8) proves \(Gh=o(a)\) and (2).
The [target bound in v4](Yin_C_G0990_v4.md#statement) gives (3).
The prefix supplies at most \((8\ell)^d\exp(m\mu)\) targets by the same embedding count as before, and \(d\log(2n)=o(a)\).
This proves the assertion about the number of common values.

<a id="limits"></a>
## Which restrictions remain

For example, if \(\mu\le d^{-\varepsilon}\) for some fixed \(\varepsilon>0\) and \(H\) is the diagonal, the loss in length is \(o(a/\log(1/\mu))\).
Indeed then \(\log J=o(\log(1/\mu))\).
Even in this range the argument allows the common length to decrease.
It gives no way to restore deleted letters without creating conflicts.
Condition (1) can also fail already for the diagonal if the measures decrease too slowly relative to the degrees.
No assertion here gives that condition on every shrinking sequence.

## Assessment history

### Decision near

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:18 |
| status | proved |
| reason | I accept (1)–(8) and the target count after independent review. Averaging over the initial choices recovers the cost of the random thinning since each surviving tuple uses distinct positions. The unrestricted bound at the resulting length makes the scaled length loss negligible. The hypothesis on the degree and the possible reduction in length remain essential qualifications of this conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | The opening summary, positive sums, comparisons with v4 and v5 and provenance. |
| statement | [Statement](#statement) | All sequences, fixed parameters, exclusions, (1)–(3), length choice and exponential size of the support. |
| argument | [Selection](#selection) | Interval scales, selection, removals, deviations, rounding and uniformity in (4). |
| argument | [Deletion](#deletion) | Cell count, (5), single-length comparison, recovery across intervals, averaging and (6)–(7). |
| argument | [Length](#length) | Tilt, (8), both estimates for the loss, conversion to words, upper bounds and common values. |
| argument | [Limits](#limits) | Polynomial decay example, diagonal hypothesis and exact length limitation. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Degree minima, nonzero algebraic integer and eventual irreducibility and reciprocity. |
| dependency | [Embedding cells](Yin_C_G0933_v88.md#cells) | Radii, number of cells and norm separation for a shifted interval or a prefix. |
| dependency | [Two sides](Yin_C_G0990_v4.md#statement) | Length and record assumptions, exclusions, unrestricted rate and uniform target estimate (2). |
| dependency | [Positive upper bounds](Yin_C_G0990_v4.md#upper) | Phase rotation, moment bound (4), equal positive lengths, omission and targets. |
| support | [Weighted estimate](Yin_C_G0990_v5.md#statement) | Comparison with the sum over lengths and its hypothesis (6). |
| dependency | [Spread bound](Yin_C_G0990_v5.md#spread) | Uniform bound (2) for the laws of remainders with fixed \(r\). |
| dependency | [Common sets](Yin_C_G0990_v5.md#cores) | Maximization, weights and multiplicities through the inequality for one length. |
| review | [R2804](../audits/reviews/Yin_R_G2804_v1.md#finding) | Independent review of the interval division, random selection, common set deletion, weighted comparison, length and target bounds and their input decisions. |

## Current assessment

[Selected decision](#decision-near)
