---
author: Yin
---

# Disjoint equal sums on every shrinking sequence of records

For any fixed number of equal positive sums, forbidding every repetition of an exponent preserves the exponential rate at a length close to the prescribed one.
We allow the measure to decrease arbitrarily slowly relative to the degree.
We also bound the loss in length independently of the size of the interval when only repetitions are forbidden.

<a id="origin"></a>
## Two uses of the sunflower bound

On 30 December 2026 UTC I investigated [the total count in S67](../strategies/Yin_S_G0067.md#length) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [count in v7](Yin_C_G0990_v7.md#statement) requires an extra smallness condition involving the degree.
The [intersecting examples in v6](Yin_C_G0990_v6.md#statement) obstruct the direct extension of the disjoint sampling step to all spread distributions with parameter tending to zero.

We use [the exponential bound for sunflowers](../audits/literature/Ope26ad/readme.md#overview) on sets of blocks of exponents.
The number of blocks in a set controls the cost of this bound.
Randomizing the blocks makes the disjoint petals uniform after removal of the common intersection.
This first argument gives the required rate but may leave a substantial number of positions to fill.
We then apply the same bound to individual exponents on shorter intervals, at least halving the deficit while it exceeds \(d\log(8d)\).

<a id="statement"></a>
## Length, probability and number of common values

Take [shrinking strict records](Yin_C_G0933_v35.md#records) as in [v4](Yin_C_G0990_v4.md#statement).
Thus \(\alpha\) has monic irreducible reciprocal minimal polynomial of degree \(d\to\infty\), with total logarithmic Mahler measure \(\mu\to0^+\).
All logarithms are natural.
Write
\[
 I=\{0,\ldots,n-1\},\qquad n\ge d,\qquad
 a=n\mu\to\infty,\qquad d\log(2n)=o(a).
\]
Fix an integer \(r\ge2\) and take positive integers \(L\) with \(L/a\to\lambda>0\).
Put
\[
 \theta=\min\left(1,\frac{r\lambda}{r-1}\right),\qquad
 C=(r-1)\theta-r\lambda\log\theta,\qquad m=\lfloor\theta n\rfloor .
\]
Let \(B\subseteq I\) have size \(o(n)\) and let \(H\subseteq I^2\) be symmetric and contain the diagonal.
Assume
\[
                   w=\mu |H|/n\longrightarrow0,\qquad G=\log(1/w).
\]

Draw \(r\) independent words of length \(\ell\), with all letters independent and uniform in \(I\).
For word \(i\) let \(Y_i\) be the sum of \(\alpha^j\) over its letters \(j\), counting repetitions.
Write \(E_\ell\) for equality of all the \(Y_i\).
Let \(D_\ell\) require every letter to be below \(m\) and outside \(B\), with no two distinct slots among **all** \(r\ell\) slots having letters related by \(H\).

Eventually there are positive integers \(\ell\le L\) with
\[
 \boxed{\quad (L-\ell)G=O_r(d\log(2d))=o(a),\qquad
             \log\Pr(E_\ell\cap D_\ell)=-Ca+o(a).\quad}               \tag{1}
\]
In particular \(G=\log(1/\mu)\) for the diagonal alone.
These events use \(\exp(\theta a+o(a))\) different common values.
For every fixed \(0<\eta<\theta\), some \(c>0\) gives
\[
           \Pr(E_\ell,\ Y_1\in T)\le e^{-(C+c)a}
         \qquad (|T|\le e^{(\theta-\eta)a})                           \tag{2}
\]
eventually.

<a id="blocks"></a>
## Disjoint petals of a random partition

Let \(V\) be a finite set with weights in an abelian group.
Write \(N_j(V)\) for the number of ordered tuples of \(r\) pairwise disjoint \(j\)-element subsets with equal sums.
For \(rj\le v=|V|\) set
\[
              F_j(V)=\frac{(j!)^r}{(v)_{rj}}N_j(V),
       \qquad (v)_u=v(v-1)\cdots(v-u+1).
\]
This is the probability of equality under uniform sampling of such disjoint subsets, with \(F_0(V)=1\).

Let \(b,l\) be positive integers, \(q=\lfloor v/b\rfloor\) and \(rl\le q\).
Suppose there are at most \(K\) possible sums of \(bl\)-element subsets of \(V\).
Then for some \(0\le h\le l\) and a constant \(c_r\) depending only on \(r\),
\[
 \begin{aligned}
     -\log F_{b(l-h)}(V)&\le (r-1)\log K+c_r l,\\
      (r-1)h\log(q/l)&\le (r-1)\log K+c_r l.
 \end{aligned}                                                        \tag{3}
\]

We count ordered tuples whose pairwise intersections are all equal, including the case in which every entry is the same.
For any probability law on a finite family of \(l\)-element sets, \(r\) independent draws have this property with probability at least \(\exp(-O_r(l))\).
For \(r=2\) the property is automatic.
For \(r\ge3\) we use [OpenAI, *An exponential bound for sunflowers*, Theorem 1.1, p. 1, 24 November 2026](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001).
The external input is the bound \(B_r^l\) on the size of a family of distinct sets of size at most \(l\) containing no \(r\)-sunflower.
I checked the statement and definition on that page, without auditing the source proof.
Take \(s=(r-1)\lfloor B_r^l\rfloor+1\) independent draws.
If no set occurs \(r\) times, there are more than \(B_r^l\) distinct entries, so the theorem gives \(r\) distinct sets with all pairwise intersections equal.
The union bound over the \(\binom sr\) choices proves the probability estimate.

Order \(V\) uniformly at random and use the first \(qb\) entries as \(q\) labeled blocks of \(b\) elements each.
Independently choose \(r\) uniform \(l\)-subsets of the block labels, with replacement between the draws.
For each fixed ordering, partition all \(l\)-subsets by the sum of the weights on their blocks.
There are at most \(K\) classes, so the probability of choosing the same class \(r\) times is at least \(K^{1-r}\) by convexity.
Within any such class the draws are independent and uniform.
Consequently the probability of choosing the same class and having all pairwise intersections equal is at least \(K^{1-r}\exp(-O_r(l))\).

Let \(\pi_h\) be the probability that the block label sets have all pairwise intersections equal to one set of size \(h\), without a sum condition.
For any fixed tuple of this kind, deleting the common blocks preserves the equality test.
Under the random ordering the petals become a uniform ordered tuple of disjoint \(b(l-h)\)-element subsets of \(V\), by permutation symmetry.
This also holds for \(h=l\), when every petal is empty.
Thus
\[
       \sum_{h=0}^l \pi_h F_{b(l-h)}(V)
                    \ge K^{1-r}\exp(-O_r(l)),\qquad
       \pi_h\le \binom lh(l/q)^{(r-1)h}.                              \tag{4}
\]
Indeed, condition on the first label set and choose \(h\) of its labels.
Each other label set contains these with probability \((l)_h/(q)_h\le(l/q)^h\).
Choose a largest term of (4).
Both its factors are at most one, so each is at least the lower bound in (4) divided by \(l+1\).
Using \(\binom lh\le 2^l\) proves (3).

<a id="selection"></a>
## Selecting positions and obtaining the rate

For the powers in an interval of length \(u\), the number of sums of \(k\ge1\) distinct powers is at most
\[
                          (8k)^d e^{u\mu}.                            \tag{5}
\]
Indeed, translate the interval to start at zero by multiplying every sum by the same nonzero power of \(\alpha\).
At a conjugate \(\beta\) the modulus is at most \(k\max(1,|\beta|)^u\), so the [embedding cell count](Yin_C_G0933_v88.md#cells) gives (5).

Take
\[
             t=\sqrt w,\qquad p=\mu/t,\qquad b=\lfloor\sqrt G\rfloor .
\]
We have \(0<p\le t\to0\) since \(w\ge\mu\).
Also \(G\to\infty\) and \(G\le\log(1/\mu)\le\log n=o(a)\) eventually.
Choose each position below \(m\) independently with probability \(p\).
Remove chosen members of \(B\) and both endpoints of each off-diagonal pair of \(H\) with both endpoints chosen.
Write \(M\) for the remaining set.
The expected number removed is at most \(p|B|+2p^2|H|=o(pm)\), since \(p|H|/n=t\).
The initial count has variance at most \(pm\) and \(pm\sim\theta a/t\to\infty\).
By Chebyshev's and Markov's inequalities, with probability tending to one
\[
                   |M|=(\theta+o(1))a/t .                            \tag{6}
\]
Fix a deterministic error tending to zero in (6) for which this holds.
Until we average over the selection, all estimates below hold uniformly for each such \(M\).

Use the weights \(\alpha^j\) at positions \(j\) and put
\[
               T_j(V)=t^{rj}N_j(V)\quad(V\subseteq M),\qquad
               A=r\lambda(1+\log(\theta/\lambda))-(r-1)\theta .
\]
Apply (3) on \(M\) with \(l=\lfloor L/b\rfloor\) and \(q=\lfloor |M|/b\rfloor\).
Here \(l\sim\lambda a/b\), \(q/l\sim\theta/(\lambda t)\to\infty\), and \(\log(q/l)=G/2+O_{r,\lambda}(1)\).
By (5) with \(k=bl\) and \(u=m\) we may take \(\log K\le\theta a+o(a)\).
Since \(l=o(a)\), (3) gives a length \(j=b(l-h)\) with
\[
      k_0=L-j\le b+O_{r,\lambda}(ab/G)=o(a),\qquad
      F_j(M)\ge \exp(-(r-1)\theta a-o(a)).
\]
For \(j\sim\lambda a\), we have \(j=o(|M|)\) and
\[
 \log\left(t^{rj}\frac{(|M|)_{rj}}{(j!)^r}\right)
     =rj(1+\log(t|M|/j))+O_r(j^2/|M|+\log(2j)).
\]
This follows by summing the logarithms in the falling factorial and comparing \(\log(j!)\) with the integral of the logarithm.
Consequently
\[
                         \log T_{L-k_0}(M)\ge Aa-o(a).                \tag{7}
\]

<a id="extension"></a>
## Extending the sets on shorter intervals

Suppose the current length is \(L-k\) with \(1\le k\le k_0\).
For each tuple counted by \(N_{L-k}(M)\), remove its \(r(L-k)\) positions from \(M\).
The number left is \((1+o(1))pm\) by (6) and \(L=O(a)\).
Partition the prefix of length \(m\) into consecutive intervals of length
\[
                 u=\lceil 8rk/\mu\rceil
\]
and a possible shorter last interval.
Since \(k_0=o(a)\), we have \(u=o(m)\) uniformly.
There are at most \(2m/u\) intervals, so one contains a set \(V\) of remaining positions of size \(v\ge pu/4\ge 2rk/t\).
Choose one such \(V\) for each tuple.

Apply (3) on \(V\) with block size one and \(l=k\).
Now \(\log(v/k)\ge G/2\), and (5) gives \(\log K\le 8rk+\mu+d\log(8k)\).
For a constant \(c'_r\) depending only on \(r\), put
\[
                          R(k)=c'_r(k+d\log(8k)).
\]
Taking \(c'_r\) sufficiently large, there is an \(h\) with \(0\le h\le k\) such that
\[
                   hG\le R(k),\qquad T_{k-h}(V)\ge e^{-R(k)} .        \tag{8}
\]
Indeed for \(0\le j\le k\) we have \(t^{rj}(v)_{rj}/(j!)^r\ge1\), since \(v-rk\ge v/2\) and \(tv/2\ge rk\).

For each current tuple choose one \(h\) as in (8) and append each of the tuples counted by \(N_{k-h}(V)\) by taking unions componentwise.
The sums remain equal and the sets remain pairwise disjoint.
For a resulting tuple of size \(L-h\) there are at most \(\binom{L-h}{k-h}^r\) ways to identify the added positions.
Each identification determines the original tuple and the additions.
As the weights \(t^{rj}\) multiply, summing over the original tuples gives
\[
       e^{-R(k)}T_{L-k}(M)
          \le \sum_{\substack{0\le h\le k\\ hG\le R(k)}}
                     \binom{L-h}{k-h}^r T_{L-h}(M).
\]
For \(0\le j\le k\) we have \(\binom Lj\le(eL/k)^k\) by monotonicity of \(x\log(eL/x)\) up to \(L\).
We may therefore choose one new deficit \(h\) with \(hG\le R(k)\) and
\[
        \log T_{L-h}(M)\ge\log T_{L-k}(M)
                 -R(k)-rk\log(eL/k)-\log(k+1).                       \tag{9}
\]

Write \(D=d\log(8d)\).
For \(k>D\), \(R(k)=O_r(k)\) since \(\log(8k)/k\) decreases and \(\log(8D)=O(\log(8d))\).
Then \(h\le k/2\) eventually, uniformly in \(k\), because \(G\to\infty\).
Iterate (9) while \(k>D\).
At \(1\le k\le D\) use (9) once more, giving \(hG=O_r(D)\), and stop.
At zero deficit stop immediately.
For \(k_0>0\) the total loss in (9) is
\[
                   O_r\big(k_0\log(eL/k_0)+D\big)=o(a).
\]
Indeed the terms \(k\log(eL/k)\) are bounded in turn by the values at \(k_0/2^i\), whose sum is \(O(k_0\log(eL/k_0))\).
The final step with \(k\le D\) costs at most an additional \(O_r(D)\) for \(R(k)\).
Here \(D=o(a)\) and \(k_0=o(a)\) uniformly.
Thus for every \(M\) in (6) there is a length \(j\le L\) satisfying
\[
               (L-j)G\le c''_r D,\qquad
               \log T_j(M)\ge Aa-o(a)                               \tag{10}
\]
with a fixed constant \(c''_r\).

<a id="average"></a>
## Returning to the original positions

Let \(N_j^*\) count ordered tuples of \(r\) disjoint \(j\)-element sets with equal sums and all the exclusions of \(D_j\).
Every tuple counted on \(M\) satisfies these exclusions.
Each fixed tuple in \(N_j^*\) requires \(rj\) distinct initial choices to survive, so \(\mathbb E N_j(M)\le p^{rj}N_j^*\).
Sum the weights in (10) over the deterministic range of allowed lengths before averaging over \(M\).
Since (6) holds with probability tending to one and \(pt=\mu\), we obtain
\[
       \exp(Aa-o(a))
          \le \sum_{\substack{1\le j\le L\\(L-j)G\le c''_rD}}
                         \mu^{rj}N_j^* .
\]
Take a largest term, at \(j=\ell\).
We have \(\log L=o(a)\) and \(\ell/a\to\lambda\).
Ordering each set internally gives
\[
 \begin{aligned}
     \log\Pr(E_\ell\cap D_\ell)
       &=\log(\mu^{r\ell}N_\ell^*)+r\log(\ell!/a^\ell)\\
       &\ge Aa-r\lambda(1-\log\lambda)a-o(a)=-Ca-o(a).
 \end{aligned}
\]
The [unrestricted upper bound in v4](Yin_C_G0990_v4.md#upper) at this length proves (1), and [its estimate for small sets of targets](Yin_C_G0990_v4.md#statement) gives (2).
The prefix permits at most \(\exp(\theta a+o(a))\) common values by (5).
If the logarithm of the number used were at most \((\theta-\eta)a\) on a subsequence for some fixed \(0<\eta<\theta\), (2) would contradict (1).
This proves the assertion about the number of values.
The last use of (8) may still leave a nonzero deficit, so the argument does not ensure the prescribed length \(L\).

## Assessment history

### Decision blocks

| Field | Value |
| --- | --- |
| date | 2026-12-30T02:04 |
| status | proved |
| reason | I accept (1) and (2) and the finite estimates after R2810. For \(r\ge3\) I accept the fixed-petal input at [the inspected scope of Ope26ad](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001). Its [planar premise](../audits/literature/Ope26i/Yin_U001.md#ope26i-u001) has now been checked and accepted, including the three branches of the [dimension argument](../audits/literature/Ope26i/Yin_U001.md#existence). No such input is needed for two sets. Randomizing the blocks after conditioning on their index sets and summing over lengths before averaging give the required rates with all exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Opening summary, mathematical comparisons and the two uses of the sunflower estimate. |
| statement | [Statement](#statement) | All stated sequences, fixed parameters, exclusions across all slots, (1), (2) and the support exponent. |
| argument | [Blocks](#blocks) | Arbitrary finite weighted sets, repeated draws, cancellation, permutation law and both bounds in (3) and (4). |
| argument | [Selection](#selection) | Shifted intervals, random exclusions, uniform tolerance, flooring and initial rate in (5)–(7). |
| argument | [Extension](#extension) | All deficits, choice per tuple, counting preimages, iteration and constants in (8)–(10). |
| argument | [Average](#average) | Deterministic length range, survival, word count, upper estimates and number of common values. |
| support | [Sunflower overview](../audits/literature/Ope26ad/readme.md#overview) | Definition, fixed number of petals and exponential bound in the introduction. |
| dependency | [Sunflower theorem](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001) | Definition and Theorem 1.1 on page 1 of the 24 November 2026 manuscript, applicability with the planar premise checked in the linked Ope26i units. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict degree minima, nonzero algebraic integer and eventual irreducibility and reciprocity. |
| dependency | [Cells](Yin_C_G0933_v88.md#cells) | Integral norm and real and complex cell counts with the translated radii. |
| dependency | [Positive sums](Yin_C_G0990_v4.md#statement) | Length hypotheses, rate, unrestricted event and uniform small target estimate (2). |
| dependency | [Positive upper bounds](Yin_C_G0990_v4.md#upper) | Phase rotation, moment estimate, omission of one coordinate and target masses. |
| support | [Intersecting families](Yin_C_G0990_v6.md#statement) | First assertion and obstruction to using small spread alone, for comparison. |
| support | [Rows](Yin_C_G0990_v6.md#argument) | Whole row and inclusion bounds for the repeated-weight example. |
| support | [Central sums](Yin_C_G0990_v6.md#central) | Bounds (1) and (2) for the row law used in the distinct-weight comparison. |
| support | [Distinct weights](Yin_C_G0990_v6.md#distinct) | Forced full row and vanishing spread parameter in the intersecting class. |
| support | [Previous length bound](Yin_C_G0990_v7.md#statement) | Comparison with the previous hypothesis (1) and length conclusion (2). |
| review | [R2810](../audits/reviews/Yin_R_G2810_v1.md#finding) | Independent review of the counting argument and the applicability of the external statement, subject to the source acceptance recorded here. |

## Current assessment

[Selected decision](#decision-blocks)
