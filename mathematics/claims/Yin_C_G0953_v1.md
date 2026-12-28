---
author: Yin
---

# How divisible can a sum of products of conjugate units be?

<a id="origin"></a>
## Which integer divisors could detect shrinking total measure?

A research delegate for Sheng Yin developed the block and code estimates in working draft D48 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I asked how much of the comparison already follows from a congruence on a single power and extended the test to separated sums without any prescribed code.

Products of many conjugates can have small absolute height and [large total measure](Yin_C_G0345_v276.md#statement).
Here we ask about a sum of \(N\) such products, each with coefficient \(1\) or \(-1\).
We bound every positive rational integer dividing the sum in the ring of integers of the splitting field.
The bound is \(N^{o(1)}\) on shrinking records for a fixed number of exponent choices per position, even with exponents of order the original degree, provided the exponent vectors are sufficiently separated on a large block.
In a family of fixed positive limiting measure the sum can be divisible by \(N\) itself.
The particular family already has a congruence on one power.
For binary exponents we characterize the existence of separated sums with substantial divisibility at two by local congruences on almost the whole block.

<a id="inputs"></a>
## Permutations of actual roots

Take a reciprocal algebraic unit of degree \(d\) with [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(0<\mu\le M\) for a fixed \(M\), such that all its positive powers have degree \(d\).
In particular no quotient of distinct conjugates is torsion.
If the unrestricted gap fails, [strict degree records](Yin_C_G0933_v35.md#records) supply such inputs with \(d\to\infty\) and \(\mu\to0\).
Use natural logarithms and write \(K\) for the rational splitting field, \(\mathcal O_K\) for its ring of integers and \(h\) for absolute logarithmic Weil height.
Each conjugate has height \(\mu/d\).

For all sufficiently large \(d\) the [alternating block theorem](Yin_C_G0345_v270.md#statement) applies with the original degree since all torsion classes are singletons.
The \(d/2\) inverse pairs split into blocks of common size \(b\gg_M d/(\log(3d))^{212}\).
Choose one block and label representatives \(x_1,\ldots,x_b\) of its inverse pairs so that every three-cycle on the block acts on these representatives by pure permutation and fixes every root outside the three pairs.

Indeed, in the [oriented alternative](Yin_C_G0345_v274.md#cycles) use the orientations there.
In the other alternative either representative at each label may be used.
A lift \(s\) of the three-cycle on labels fixing the other labels acts on every other pair by the identity or inversion.
Then \(s^4\) still induces the three-cycle, fixes every root on all other pairs and has order three since \(s^6=1\).
Its three signs have product \(+1\), so an even inversion supported on those pairs removes them by the [independent inversions](Yin_C_G0345_v274.md#statement).
Thus in both cases we have the full pure \(A_b\) on the chosen representatives with all remaining blocks fixed pointwise.
Moreover, by [independence on proper subsets](Yin_C_G0345_v270.md#rank), a nonconstant Laurent monomial supported on at most three positions of this block is nontorsion when \(b>3\).

<a id="bound"></a>
## An upper bound from disjoint three-cycles

Write \(x^a=\prod_{i=1}^b x_i^{a_i}\).
Let \(E\subseteq[-A,A]^b\cap\mathbb Z^b\) have size \(N\ge2\).
Assume that for some integer \(J\ge2\) the set \(\{a_i:a\in E\}\) has size at most \(J\) at each position \(i\).
Put \(L=\lceil J^3\log N\rceil\).
Assume
\[
  \min_{\substack{a,f\in E,\ a\ne f\\ t\in\mathbb Z}}
       \#\{i:a_i-f_i\ne t\}\ \ge\ 3L .                              \tag{1}
\]
In particular a fixed positive fraction of \(b\) suffices for fixed \(J\) and \(\log N=o(b)\).
For arbitrary signs \(\epsilon_a\) put \(F=\sum_{a\in E}\epsilon_a x^a\).
Then \(F\ne0\) and for every integer \(q\ge1\) with \(F/q\in\mathcal O_K\),
\[
 \log q\ \le\ L\,U(12A\mu/d),\qquad
 U(t)=\inf_{m\in\mathbb Z,\ m\ge2}
           \left(\frac{\log m}{m-1}+\frac{m+1}{3}t\right).            \tag{2}
\]
Consequently \(\log q=o(\log N)\) for fixed \(J\) and \(A\mu/d\to0\), uniformly in the choices satisfying (1).
This includes \(A=d\) on shrinking records.
The restriction on \(J\) matters in this proof even if the absolute size of the exponents is controlled.

Suppose two or more terms remain after \(j<L\) steps on disjoint triples.
For any two remaining exponents the difference cannot be constant on the unused positions by (1), since only \(3j\) positions have been used.
Choose three unused positions on which this difference is nonconstant and let \(s\) be their three-cycle acting as above.
With \((sa)_i=a_{s^{-1}(i)}\) we have \(x^{sa}=s(x^a)\).
Partition the remaining exponents by the vector \(sa-a\).
There are at least two classes and at most \(J^3\).
Choose \(f\) in a largest class and apply the additive operator
\[
                     Y\longmapsto s(Y)-x^{sf-f}Y .                    \tag{3}
\]
It preserves \(q\mathcal O_K\), and \(s\) fixes all factors introduced at earlier steps since those involve only the previously used triples.
On the term with exponent \(a\) the new factor is \(x^{sa-a}-x^{sf-f}\).
It vanishes exactly for the chosen class.
For every survivor the factor is a unit times \(1-u\) with \(u=x^{(sa-a)-(sf-f)}\) a nontorsion unit by the proper subset assertion.
Each new exponent in \(u\) is at most \(4A\) in absolute value, on at most three positions.
Hence [the height of the product](Yin_C_G0345_v967.md#normalization) is at most \(12A\mu/d\).
In particular the independence assertion excludes torsion even at \(A=d\), while the small height controls the norm.

Each step leaves at least one term and at most a fraction \(1-1/J^3\) of the previous number.
Since \(N(1-1/J^3)^L\le1\), we reach a single nonzero term in at most \(L\) steps.
This proves \(F\ne0\).
Up to a unit that term is a product of at most \(L\) factors \(1-u\) and is divisible by \(q\).
For a nontorsion unit the [cyclotomic norm bound at order one](Yin_C_G0345_v730.md#auxiliary) gives
\[
             \frac{\log|\mathrm N_{K/\mathbb Q}(1-u)|}{[K:\mathbb Q]}
                  \le U(h(u)).
\]
Taking norms and using monotonicity of \(U\) proves (2).
For the limiting assertion take \(m\) large first, then let \(t\to0\) in its defining bound.

<a id="binary"></a>
## What a binary sum already forces on pairs

Let \(C\subseteq\mathbb F_2^b\) be a binary linear code of dimension \(k\ge1\).
Assume at least \(k+1\) columns are identically zero and \(b\ge 2k+2\).
For \(n\ge1\) put \(t_i=x_i^n\) and
\[
                        F_C(n)=\sum_{c\in C}\prod_i t_i^{c_i},
\]
using digits \(0,1\) as integer exponents.
The [earlier code sums](Yin_C_G0933_v35.md#statement) used independent square roots, and here the variables are powers of the original conjugates.
This part does not require (1).

Choose \(k\) positions where the projection \(C\to\mathbb F_2^k\) is bijective, by taking independent columns of a generator matrix.
Match each position \(i\) to its own zero column \(j\) and keep one further zero column \(l\) in reserve.
Apply \(Y\mapsto s(Y)-(t_j/t_i)Y\) with \(s=(i\,j\,l)\) for these \(k\) positions in turn.
The original terms omit both zero columns, so each step kills the words with \(c_i=1\) and multiplies the rest by \(1-t_j/t_i\).
The common reserve \(l\) occurs in none of the new factors.
Only the zero word survives.
This proves nonvanishing and shows that \(F_C(n)/q\in\mathcal O_K\) implies
\[
             \prod_{a=1}^k(t_{i_a}-t_{j_a})\in q\mathcal O_K          \tag{4}
\]
for every choice of \(2k\) distinct indices.
Indeed, pure even permutations can send the selected ordered pairs to any such list since two unused positions allow a parity correction.
Taking norms as in (2) gives \(\log q\le k U(2n\mu/d)\).

Suppose now \(2^\ell\) divides \(F_C(n)\) in \(\mathcal O_K\) with \(\ell\ge1\), and put \(s_0=\min(k,\ell)\).
Let \(r\) be the least power of two at least \(k/s_0\).
For \(b>4k\) we obtain the explicit bound
\[
        \frac{n\mu}{d}
        \ \ge\ \frac{(1-4k/b)\log 2}{4r}
        \ \ge\ \frac{(1-4k/b)\log 2}{8}\frac{s_0}{k}.                \tag{5}
\]

Fix any place above two with additive valuation \(v(2)=1\).
Declare two positions equivalent when \(v(t_i-t_j)\ge s_0/k\), using the ultrametric inequality for transitivity.
There cannot be \(k\) disjoint pairs from different classes, since their product in (4) would have valuation strictly below \(s_0\).
It follows that at least \(b-k+1\) positions belong to one class.
Indeed, if a largest class has size greater than \(b/2\), pair all outsiders with distinct members of it.
Otherwise list the classes consecutively and pair positions \(a\) and \(a+\lfloor b/2\rfloor\) for \(1\le a\le\lfloor b/2\rfloor\).
In the latter case each pair crosses classes.

Squaring units with difference of valuation \(w>0\) gives a difference of valuation at least \(\min(2w,1+w)\).
Thus in the large class the \(t_i^r\) are congruent modulo \(2\) in the local ring, even at ramified places.
For a pair in that class \(1-(t_i/t_j)^{2r}\) has valuation at least two by another squaring.
Among all ordered distinct pairs at least a fraction \(1-2k/b\) lie in that class at each such place.
For \(u_{ij}=(x_i/x_j)^{nr}\), the nonzero algebraic integer \(1-u_{ij}^2\) has normalized logarithmic norm at most \(\log 2+2h(u_{ij})\le\log 2+4nr\mu/d\).
Its normalized logarithmic norm is also the sum of its nonnegative finite valuations weighted by \([K_v:\mathbb Q_p]\log p/[K:\mathbb Q]\) at \(v\mid p\), with \(v(p)=1\).
Averaging over the ordered pairs, the places above two alone give at least \(2(1-2k/b)\log 2\).
Comparison proves (5) since \(r<2k/s_0\).
In particular for \(n=d\), \(k=o(b)\) and \(k\mu\to0\) this excludes divisibility by two itself.

<a id="control"></a>
## A fixed positive limiting measure and a one-power obstruction

Take the [reciprocal family](Yin_C_G0147_v179.md#concentration)
\[
     P_g(Z)=Z^{2g}-2Z^{g+1}-2Z^{g-1}+1,\qquad
              g=2^m,\quad m\to\infty,\quad d=2g .
\]
The [irreducibility and power degrees](Yin_C_G0147_v179.md#family) and [limit \(\mu\to\log 2\)](Yin_C_G0147_v179.md#measure) verify every input condition for the large blocks above.
In particular these are actual blocks with the required pure three-cycles for all sufficiently large \(m\).

Take \(k=\lfloor\log_2 b\rfloor-1\), \(N=2^k\), and use the evaluations of all binary linear forms on the \(N\) points of \(\mathbb F_2^k\), padded by \(b-N\) zero columns.
The dimension is \(k\), and every nonzero word has weight \(N/2\) since translating by a point of value one exchanges its two fibers.
Here \(b/4<N\le b/2\).
For distinct words the integer difference has \(b-N/2\) zero entries and only \(N/2\) nonzero entries in total.
Hence for the vectors \(nc\) the minimum in (1) is \(N/2\), which exceeds \(3\lceil 8\log N\rceil\) eventually.
The zero columns also suffice for (4).

Every root satisfies \(x_i^d=1+2y_i\) with \(y_i=x_i^{g+1}+x_i^{g-1}-1\in\mathcal O_K\).
Expanding \(F_C(d)\), the coefficient of \(\prod_{i\in S}y_i\) is
\[
                 2^{|S|}\#\{c\in C:c_i=1\text{ for }i\in S\}.
\]
The count is zero or \(2^{k-\rho_S}\), where \(\rho_S\le |S|\) is the binary rank of the projection to \(S\).
It follows that \(N\) divides the nonzero \(F_C(d)\).
Taking \(q=N\) shows that \(\log q=o(\log N)\) fails for \(A=d\) and \(J=2\) if one drops the assumption \(A\mu/d\to0\).

The congruence \(x_i^n\equiv1\bmod 2\mathcal O_K\) alone already implies \(n\mu/d\ge(\log 2)/2\).
Indeed \(1-x_i^{2n}\) is nonzero and divisible by four, whereas its normalized logarithmic norm is at most \(\log 2+2n\mu/d\).
Consequently the source of divisibility at \(n=d\) in this example is already impossible on shrinking records by the one-power test.

There is a distinction at smaller exponents in this same family.
For a power of two \(R\) with \(2\le R\le d\), take \(n=d/R\).
At every place above two all roots reduce to one since \(P_g(Z)\equiv(Z+1)^d\bmod 2\).
The displayed \(y_i\) is a unit there, so \(v(x_i^d-1)=1\).
Successive square roots give
\[
                         v(x_i^{d/R}-1)=1/R .
\]
Indeed if \(w=v(z-1)>0\) and \(v(z^2-1)\le1\), then \(w<1\) and \(v(z+1)=w\), whence \(v(z^2-1)=2w\).
In the expansion with \(x_i^n-1\) in place of \(2y_i\), every nonzero term has valuation at least
\[
               k-\rho_S+|S|/R\ \ge\ k/R .
\]
It follows that \(2^{\lfloor k/R\rfloor}\) divides \(F_C(n)\), although no \(x_i^n-1\) is divisible by two.
Taking \(R\) the largest power of two at most \(k\) gives \(n\mu/d\to0\) and a sum divisible by two.
Thus the small height condition alone cannot exclude even a single factor of two in growing sums.
The comparison also realizes the order of the \(s_0/k\) dependence in (5) when \(R\le k\).

<a id="local"></a>
## Local conditions without unused columns

The disjoint triples also give a converse test for general sums, without any linear code or common zero coordinates.
Suppose (1) holds, \(b\ge3L+2\), and \(p^\ell\) divides \(F\) in \(\mathcal O_K\) for some prime \(p\) and \(\ell\ge1\).
At every place above \(p\), normalize \(v(p)=1\).
Then for some integer \(a\) with \(1\le a\le4A\), at least \(b-3(L-1)\) of the \(x_i^a\) are pairwise congruent in the sense that their differences have valuation at least \(\ell/L\).
The exponent and the subset can depend on the place.

To prove this fix the last surviving term in the proof of (2) and its at most \(L\) factors \(1-u\).
Its product lies in \(p^\ell\mathcal O_K\) after every simultaneous reassignment of the ordered triples to disjoint positions of the block.
Indeed, two unused positions suffice to make the reassignment an even permutation.
At the given place, in the order of the factors, choose a triple of still unused indices making \(v(1-u)<\ell/L\) whenever possible.
These choices cannot continue through all the factors, as the total valuation would be strictly less than \(\ell\).
At the first failure every ordered triple in the remaining set gives \(v(1-u)\ge\ell/L\).
On its template choose a coordinate with nonzero exponent of absolute value \(a\).
For any two remaining indices, place each in turn in that coordinate, holding the other two coordinates fixed at distinct indices avoiding both.
There are at least five remaining indices.
Taking the ratio of these two units proves the assertion.

Consider the binary case \(E\subseteq n\{0,1\}^b\) for an integer \(n\ge1\), with arbitrary signs.
Here \(J=2\), \(L=\lceil8\log N\rceil\) and every nonzero exponent in the last step has absolute value \(n\) or \(2n\).
For \(p=2\) put \(w=\min(1,\ell/L)\).
At every place above two, at least \(b-3(L-1)\) of the \(t_i=x_i^n\) satisfy
\[
                        v(t_i-t_j)\ge w/2                            \tag{6}
\]
for all pairs in that set.
Indeed if \(v(z-1)<w/2\) for a unit \(z\), then \(v(z+1)=v(z-1)\) and \(v(z^2-1)<w\).
Apply this to \(t_i/t_j\).

For \(b>12L\), the same norm argument as in (5), now with \(r\) the least power of two at least \(2/w\), yields
\[
                 \frac{n\mu}{d}
                 \ \ge\ \frac{(1-12L/b)\log 2}{4r}
                 \ \ge\ \frac{(1-12L/b)\log 2}{16}w .                \tag{7}
\]
In fact at least a fraction \(1-6L/b\) of the ordered distinct pairs lie in the large set at each place.
For those pairs \(1-(t_i/t_j)^{2r}\) has valuation at least two there.
The archimedean upper bound on the normalized logarithmic norm remains \(\log 2+4nr\mu/d\).
This gives a linear bound in the fraction of divisible binary digits even without a prescribed code.

<a id="equivalence"></a>
## Reconstructing separated sums from local congruences

Along any sequence of the inputs with \(d\to\infty\), choose the block and the positive integer \(n\) separately at each step.
The following two properties on the tail are equivalent.

* There are signed sums as in the binary case of (6) satisfying (1), with \(\log N=o(b)\) and \(2^\ell\mid F\) in \(\mathcal O_K\) for some \(\ell\ge\eta\log N\) with a fixed \(\eta>0\).
* There are a fixed \(\tau>0\) and integers \(h_0=o(b)\) such that at each place above two, all but at most \(h_0\) of the \(t_i\) have pairwise differences of valuation at least \(\tau\).
  The exceptional set can vary with the place.

The forward implication follows from (6), since \(N\ge2\) and \(L/\log N\) is bounded.
In the reverse direction we may assume \(\tau\le1\).
Choose \(k=\lceil\sqrt{b(h_0+1)}\rceil\), so \(k\to\infty\), \(h_0=o(k)\) and \(k=o(b)\).
There is a binary linear code of dimension \(k\) and length \(m=128k\) with every nonzero weight greater than \(m/4\).
Indeed, take the columns independently and uniformly in \(\mathbb F_2^k\).
For any fixed nonzero row the weight \(W\) of its image satisfies \(\mathbb E 2^{-W}=(3/4)^m\).
Thus the probability that any such row has \(W\le m/4\) is at most \(2^k(2^{1/4}3/4)^m<1\).
Avoiding this event gives both injectivity and the weight bound.

Choose any \(m\) disjoint ordered pairs \((i_s,j_s)\) in the block, possible eventually since \(m=o(b)\).
For each word \(c\) take the monomial selecting \(t_{i_s}\) when \(c_s=1\) and \(t_{j_s}\) otherwise, and sum over all \(2^k\) words with positive signs.
Two distinct exponents differ in more than \(m/2\) positions, and their difference is zero outside the \(2m\) positions used.
Hence (1) holds for \(L=\lceil8k\log 2\rceil\), since \(m/2>3L\) and eventually \(b-2m>3L\).
The sum is nonzero by (2).

Divide the sum by the common unit \(\prod_s t_{j_s}\) and put \(z_s=t_{i_s}/t_{j_s}-1\).
At each place above two at most \(h_0\) of the \(z_s\) can have valuation below \(\tau\).
Expanding the resulting sum of \(\prod_{s:c_s=1}(1+z_s)\), the coefficient at any subset \(S\) of positions is zero or \(2^{k-\rho_S}\) with \(\rho_S\le\min(k,|S|)\), by the projection rank count above.
Every nonzero term has valuation at least
\[
             k-\rho_S+\tau\max(0,|S|-h_0)\ \ge\ \tau(k-h_0).
\]
Thus \(\ell=\lfloor\tau(k-h_0)\rfloor\) works at every place above two and \(\ell/\log N\) tends to \(\tau/\log 2\).
This proves the reverse implication with positive signs and an unbounded number of summands.

<a id="limits"></a>
## What would be needed on records

For the proposed use of (2) one would need an integer divisor \(q\ge N^\eta\) for some fixed \(\eta>0\) on a subsequence of every shrinking record sequence, with the same separation, number of exponent choices and height conditions.
For the binary sums with unused columns, (4) shows that the required divisibility already forces many local pair congruences, and (5) gives a quantitative obstruction even when the fraction of binary digits of divisibility tends to zero.
For arbitrary separated binary sums with \(\log N=o(b)\), the existence of a power of two of size at least \(N^\eta\) dividing some such sum requires and follows from the uniform local condition above, allowing a change of \(\eta>0\) and of the size and support of the sum.
The example at \(n=d/R\) distinguishes a sum divisible by two from its individual coordinates being one modulo two at that exponent.
Its supply of divisibility still comes from a known congruence at the larger power \(d\).
These calculations give no corresponding supply on general records and settle neither alternative of the common problem.

## Assessment history

### Decision separated-sums

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:53 |
| status | proved |
| reason | I accept the divisibility estimates and the equivalence at two under the stated separation, size and alphabet conditions. The fixed positive controls exhibit a supply that the power congruence already explains. No such supply follows here for shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Inputs](#inputs) | Oriented representatives permitting disjoint pure three-cycles. |
| argument | [Inputs](#inputs) | Lifting cycles and excluding torsion on proper subsets. |
| statement | [Divisibility](#bound) | Nonvanishing and (2) under the distance and alphabet conditions. |
| argument | [Divisibility](#bound) | Successive eliminations with disjoint supports and a norm estimate for each surviving factor. |
| statement | [Code sums](#binary) | Pair products (4) and quantitative estimate (5) with unused columns. |
| argument | [Code sums](#binary) | Information positions, local classes, squaring and norm comparison. |
| statement | [Control](#control) | Two scales of divisibility in a family of fixed limiting measure. |
| argument | [Control](#control) | Linear forms, dyadic valuation and expansion by projection ranks. |
| statement | [Local conditions](#local) | Every prime power and the binary bound (7) for separated sums. |
| argument | [Local conditions](#local) | Greedy reassignment of triples and comparison of two positions. |
| statement | [Equivalence](#equivalence) | Existence of substantial divisibility at two with subexponential term count. |
| argument | [Equivalence](#equivalence) | Both implications, varying exceptional sets and construction of positive sums. |
| argument | [Scope](#limits) | Additional arithmetic input needed on actual records. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Normalized height and measure. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree records in the absence of a gap. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating blocks on the labels. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#rank) | Multiplicative independence on proper subsets. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Sign alternatives. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Coherent representatives and pure permutations. |
| dependency | [C345 v967](Yin_C_G0345_v967.md#normalization) | Height of products and powers. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#auxiliary) | Order-one norm bound for all indices. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#family) | Actual inputs preserving power degrees. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#measure) | Limiting measure of the controls. |
| support | [C345 v276](Yin_C_G0345_v276.md#statement) | Comparison with individual products. |
| support | [C933 v35](Yin_C_G0933_v35.md#proof) | Comparison with independent signs of radicals in earlier code sums. |
| review | [R2436](../audits/reviews/Yin_R_G2436_v1.md#finding) | Independent review of the full proof, controls, two directions of the equivalence and the necessary inputs. |

## Current assessment

[Selected decision](#decision-separated-sums)
