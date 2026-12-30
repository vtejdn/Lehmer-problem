---
author: Yin
---

# Intersecting families of representations of one integer

Even for distinct positive integer weights, all the representations of a given sum at a given length can intersect one another while the probability of containing any prescribed set decays rapidly with its size.
This obstruction can persist through successive choices of a common intersection in classes carrying almost all the weight of the unrestricted count.
The disjoint count in the same example still has the full leading term in its logarithm.

<a id="origin"></a>
## The question and the row construction

On 30 December 2026 UTC I investigated [the disjointness question in S67](../strategies/Yin_S_G0067.md#comparison) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [spread estimate in v5](Yin_C_G0990_v5.md#spread) assumes \(\delta\log k\to0\).
I tested the proposed extension to \(\delta\to0\) alone, including after [choosing a common subset](Yin_C_G0990_v5.md#cores) in each class of equal sums.

Lovett, Solomon and Zhang give [an intersecting family with unbounded regularity](../audits/literature/LSZ19/readme.md#rows) in *From DNF Compression to Sunflower Theorems via Regularity*, CCC 2019, Claim 32, pp. 5:10–5:11.
Their sets contain one whole row and one point in every other row.
We add a marker so that a single sum and length specify the entire family.
To distinguish the weights within each row we also allow a choice of several points with prescribed sum.
We give the estimates directly.

<a id="statement"></a>
## A single sum and the total count

For positive integer weights \(x_1,\ldots,x_m\), call each nonempty family
\[
     \mathcal F_{\ell,y}=\{A\subseteq [m]: |A|=\ell,\quad
                   \textstyle\sum_{j\in A} x_j=y\}
\]
a sum class.
As in [v5](Yin_C_G0990_v5.md#spread), a distribution on sets is \(\delta\)-spread if the probability of containing \(T\) is at most \(\delta^{|T|}\) for every \(T\).
Fix an integer \(r\ge2\).
Write \(U_\ell=\sum_y|\mathcal F_{\ell,y}|^r\) and let \(N_\ell\) count just the ordered \(r\)-tuples in this sum with pairwise disjoint entries.
Set
\[
      W(t)=\sum_{\ell=0}^m U_\ell t^{r\ell},\qquad
      Z(t)=\sum_{\ell=0}^m N_\ell t^{r\ell}.
\]

Let \(q\) tend to infinity through integers and set
\[
       n=q^{q+1},\qquad h=2\lceil\log_2 q\rceil .
\]
The following statements hold for all sufficiently large \(q\).

1. With \(n(q+1)\) weights there is an intersecting sum class of length \(n+q\) whose uniform law is \(2/q\)-spread.
   With the same number of **distinct** weights there is an intersecting sum class of length \(k=nh+q+1-h\) whose uniform law is \(8h/q\)-spread.
   For this latter class the probability that \(r\) independent samples have all pairwise intersections equal is at least \(\exp(-o(k))\).
2. There are lists of \(m\) distinct weights and parameters \(t\to0\), \(mt\to\infty\), for which
   \[
                \log Z(t)\sim\log W(t)\sim rmt.
   \]
   Classes contributing at least \((1-e^{-q})W(t)\) in total have the following property simultaneously for all \(8h/q<\delta<1\).
   Start with the entire class as \(\mathcal H\).
   At each step choose any \(C\) maximizing
   \[
          \delta^{-|C|}|\{A\in\mathcal H:C\subseteq A\}|.
   \]
   Remove all the members containing \(C\) and continue until the class is empty.
   At every step the family of remainders \(A\setminus C\) of the removed members is intersecting and its uniform law is \(\delta\)-spread.
   At some length \(\ell\sim mt\), classes with this property contribute at least \((1-e^{-q/2})U_\ell\) to \(U_\ell\), while
   \[
        \log(N_\ell t^{r\ell})\sim\log(U_\ell t^{r\ell})\sim rmt.
   \]

Thus a disjointness bound for each spread family in this procedure cannot follow from small \(\delta\) alone.
In the second example even the total contribution of the other classes can have the same leading logarithmic term as \(W(t)\).
The constructions impose no requirement that the weights be consecutive powers of an algebraic unit.

<a id="argument"></a>
## Encoding the rows

We first use integer vector weights in a finite number of coordinates.
All the comparisons of sums can be realized by positive integer weights.
Indeed, first translate every vector by the same vector so that all entries are positive.
For sets of equal size this preserves equality of sums.
Take a base larger than the largest entry of the sum of all the translated vectors and read each translated vector as a list of digits in this base.
Every subset sum is then computed without carries.
This preserves all sum classes, and distinct vectors give distinct integers.

In the first construction use a separate coordinate for each of \(n\) rows.
In each row put \(q\) ordinary points of weight \(1\) and one marker of weight \(1-q\) in its coordinate, taking zero elsewhere.
Require the sum to be \(1\) in every coordinate.
Without the marker one must take a single point, and with it one must take the entire row.
The length \(n+q\) forces exactly one entire row.
Each member meets the entire row of every other member.

Under the uniform law the entire row is uniform and choices in the other rows are independent uniform singletons.
If \(T\) contains a marker or at least two points of a row, that row must be taken entirely.
Two such requirements are impossible.
For one such row containing \(a\) specified points and \(s\) other rows with one ordinary point specified, the probability of inclusion is
\[
             n^{-1}q^{-s}\le q^{-a-s}\qquad(a\le q+1).
\]
For \(s\) ordinary points in distinct rows it is
\[
      q^{-s}\big(1+s(q-1)/n\big)\le (2/q)^s.
\]
This proves the first assertion with repeated weights.

<a id="central"></a>
## Distinct points with a fixed sum in one row

For even \(u\) with \(h\le u\le 2q^{1/4}\) let
\[
       \mathcal A_u=\{B\subseteq [q]: |B|=u,\quad
                         \textstyle\sum_{j\in B}j=u(q+1)/2\}.
\]
Uniformly in this range,
\[
           |\mathcal A_u|\ge \frac{q^u}{u!\,u q},
           \qquad
           \Pr_{B\text{ uniform on }\mathcal A_u}(T\subseteq B)
                    \le (4u/q)^{|T|}.                                \tag{1}
\]

Let \(p_j\) be the mass function of the sum of \(j\) independent copies of a uniform element of \([q]\) centered by subtracting \((q+1)/2\).
The functions are symmetric on \(\tfrac12\mathbb Z\), with \(p_0\) the unit mass at zero.
Write \(d_j=p_{2j}(0)=\sum_z p_j(z)^2\).
By the support size \(d_j\ge1/(jq)\) for \(j\ge1\).
Also
\[
       d_j=\sum_z p_{j-1}(z)p_{j+1}(z),\qquad
       d_j^2\le d_{j-1}d_{j+1}\quad(j\ge1).
\]
Since \(d_1=1/q\) and \(d_2\ge 1/(2q)\), we have \(d_{j+1}/d_j\ge1/2\) for every \(j\ge1\).
The convolution of \(p_j\) with itself has maximum \(d_j\) by Cauchy–Schwarz, and another convolution with \(p_1\) cannot increase the maximum.
Consequently, for \(0\le s\le u\),
\[
                   \max_z p_{u-s}(z)\le 2^s d_{u/2}.                 \tag{2}
\]
For \(u-s\ge2\) apply the ratio bound from \(\lfloor(u-s)/2\rfloor\) to \(u/2\).
For \(u-s=1\) use \(\max p_1=d_1\), and for \(u-s=0\) use \(2^u\ge uq/2\).

Among \(u\) independent draws, a specified pair agrees and the centered sum vanishes with probability at most \(q^{-2}\).
Indeed, the pair agrees with probability \(1/q\), and one of the remaining draws is then determined by the others and the sum.
Hence the probability of zero centered sum and no repetitions is at least
\[
              d_{u/2}-\binom u2 q^{-2}\ge d_{u/2}/2\ge 1/(uq),
\]
since \(u^3/q=o(1)\).
The conditional unordered set is uniform on \(\mathcal A_u\), proving the size bound.
To include \(s\) specified distinct points, there are at most \(u^s\) assignments of them to the draws.
For each assignment the probability of the specified values and the required sum is at most \(q^{-s}2^s d_{u/2}\) by (2).
Dividing by the conditioning probability proves (1) for \(1\le s\le u\).
The other cases are immediate.

<a id="distinct"></a>
## An intersecting class with distinct weights

Use two separate coordinates for each row and zero entries outside them.
In these coordinates give ordinary point \(j\) weight \((1,j)\) for \(1\le j\le q\), and give the marker weight
\[
                  (h-q,(h-q)(q+1)/2).
\]
The marker has integer coordinates because \(h\) is even, and all vectors are distinct.
The prescribed sum in each row is \((h,h(q+1)/2)\).
If the marker is present, all \(q\) ordinary points must be present.
Otherwise the choice is exactly a member of \(\mathcal A_h\).
The length \(k=nh+q+1-h\) again forces one entire row, so the resulting class \(\mathcal B\) is intersecting.
Its uniform law chooses that row uniformly and the other rows independently and uniformly from \(\mathcal A_h\).

Put \(\alpha=4h/q\).
For nonempty \(T\) write \(s=|T|\), and let \(s_i\) count its points in row \(i\).
If the entire row misses \(T\), the conditional inclusion probability is at most \(\alpha^s\) by (1), including zero if a marker is required elsewhere.
For any \(i\) with \(s_i>0\) the contribution from choosing row \(i\) entirely is at most
\[
                  n^{-1}\alpha^{s-s_i}\le\alpha^s,
\]
because \(s_i\le q+1\).
Summing gives at most \((1+s)\alpha^s\le(2\alpha)^s\).
In particular \(8h/q\to0\), whereas \((8h/q)\log k\to\infty\).

For \(r\) independent samples, require all entire rows to coincide.
In each other row require pairwise disjoint ordinary choices.
The probability of a collision there is at most \(\binom r2 h\alpha\) by (1) and the union bound.
The common entire row is then exactly the common pairwise intersection, and the probability of this event is at least
\[
        n^{1-r}\left(1-\binom r2 h\alpha\right)^{n-1}
              \ge \exp\big(-O_r(\log n+nh^2/q)\big)=\exp(-o(k)).
\]

<a id="mass"></a>
## Classes accounting for almost all the weight

Take \(M\) copies of the construction with distinct vector weights, on separate coordinates.
Add one coordinate for each copy in which all its points have weight \(1\) and the other points have weight zero.
Thus each sum specifies the size chosen in each copy.
After the integer encoding, the sum classes are exactly the Cartesian products of the classes for the individual copies.
The prescribed class \(\mathcal B\) is one of the available factors.

Set \(b=2\lfloor q^{1/4}/2\rfloor\), \(t=b/q\), and \(m=Mn(q+1)\).
Weight each class of length \(\ell\) by \(|\mathcal F_{\ell,y}|^r t^{r\ell}\), so their total is \(W(t)\).
These weights multiply across copies, and normalization gives independent choices of the classes in the copies.
Let \(p_q>0\) be the probability of choosing \(\mathcal B\) in a single copy.
Take \(M=\lceil q/p_q\rceil\).
The probability that no copy gives \(\mathcal B\) is at most \(e^{-q}\).

In a class with such a factor, write \(\mathcal H=\mathcal B\times\mathcal H'\) initially.
The quantity maximized at each step factors over the two components of \(C\).
For \(8h/q<\delta<1\) the factor on \(\mathcal B\) has its unique maximum at the empty set, by its spread bound.
Every maximizing \(C\) therefore lies outside this copy.
Removing all members containing \(C\) preserves the product with \(\mathcal B\) as long as any members remain.
By induction each family of remainders still has this intersecting factor.
For \(T\) disjoint from \(C\), comparison of the maximum at \(C\) with the value at \(C\cup T\) gives the claimed spread bound for the uniform law on the remainders.
If \(T\) meets \(C\), inclusion in a remainder is impossible.

It remains to estimate the disjoint count.
In every row of every copy take \(r\) disjoint members of \(\mathcal A_b\) without the marker.
These choices produce equal sums and lengths.
By (1) they give
\[
     Z(t)\ge
     \left[\big(t^b|\mathcal A_b|\big)^r
                  \left(1-4\binom r2 b^2/q\right)\right]^{Mn}.
\]
The size bound in (1) gives
\[
       \log(t^b|\mathcal A_b|)\ge b\log b-\log(b!)-\log(bq)
                                = b-O(\log q),
\]
where the factorial estimate follows by comparison with the integral of \(\log x\).
Since \(b^2/q=o(1)\), \(\log q=o(b)\) and \(mt=Mnb(1+1/q)\), this yields \(\log Z(t)\ge rmt-o(mt)\).
The upper bound follows from \(Z(t)\le W(t)\le(1+t)^{rm}\).
The classes containing a factor \(\mathcal B\) contribute nothing to \(Z(t)\), even before the first removal.
Thus the other classes supply the entire disjoint count despite their small share of \(W(t)\).

<a id="length"></a>
## Restriction to one length

The lengths at which more than an \(e^{-q/2}\) fraction of \(U_\ell\) comes from classes without a factor \(\mathcal B\) contribute at most \(e^{-q/2}W(t)\) in total.
Among the remaining lengths choose one with
\[
        U_\ell t^{r\ell}\ge (1-e^{-q/2})W(t)/(m+1).
\]
Since \(m\ge n(q+1)\), we have \(\log(m+1)=o(mt)\).
It follows that \(\log(U_\ell t^{r\ell})\sim rmt\), so \(\ell>0\) eventually.
The bound \(U_\ell t^{r\ell}\le(emt/\ell)^{r\ell}\) implies \(\ell\sim mt\), since \(z(1-\log z)\) attains its unique maximum of \(1\) at \(z=1\) and is increasing before this point and decreasing afterwards.

To count disjoint tuples at this length, if \(\ell\) is odd use one row for the \(r\) disjoint triples
\[
       \{i,r+i,5r-2i\}\qquad(1\le i\le r).
\]
They all sum to \(6r\) in the second coordinate.
Distribute the remaining even length over the remaining rows, or the full length over all rows if \(\ell\) is even.
Use the even integers immediately below and above the average, using the average alone if it is even.
This realizes the required total because the two choices differ by two.
Each resulting row size \(u\) satisfies \(u\sim b\) uniformly, as \(\ell\sim Mnb\).
In particular (1) applies, and the same count of disjoint choices in \(\mathcal A_u\) uses
\[
        \log(t^u|\mathcal A_u|)\ge u(1+\log(b/u))-O(\log q)
                                  = b+o(b).
\]
The collision bound \(4\binom r2 u^2/q=o(1)\) holds in every such row.
The optional row of triples costs only \(O_r(\log q)\) in the logarithm from the factor \(t^{3r}\).
Thus \(\log(N_\ell t^{r\ell})\ge rmt-o(mt)\), as required.

## Assessment history

### Decision rows

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:10 |
| status | proved |
| reason | I accept both constructions after independent review. The extra coordinate recording size preserves the product of the sum classes through every maximizing choice. Even at a length where the exceptional factor occurs in almost all the weight, the residual classes supply the leading exponential rate. This obstructs one method of passing to disjoint sets for general weights and leaves the total count for powers open. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Mathematical question, comparison and attribution. |
| statement | [Statement](#statement) | Both assertions with fixed \(r\), all large \(q\), all indicated thresholds and every maximizing choice. |
| argument | [Argument](#argument) | Whole proof through the length restriction, including integer encoding and repeated weights. |
| argument | [Central sums](#central) | Uniform bounds (1) and (2), endpoints and conditioning. |
| argument | [Distinct weights](#distinct) | Exact sum class, spread and probability of equal pairwise intersections. |
| argument | [Total weight](#mass) | Product classes, all removals and logarithmic counts. |
| argument | [One length](#length) | Simultaneous weight and count estimates, including odd lengths. |
| support | [Spread in version 5](Yin_C_G0990_v5.md#spread) | Containment convention and smallness condition for disjointness. |
| support | [Counts in version 5](Yin_C_G0990_v5.md#statement) | Counting conventions and comparison with hypothesis (6). |
| support | [Removals in version 5](Yin_C_G0990_v5.md#cores) | Maximization rule, residual law and stopping point. |
| support | [Proceedings source](../audits/literature/LSZ19/readme.md#rows) | Claim 32 and regularity conventions for attribution. |
| review | [R2803](../audits/reviews/Yin_R_G2803_v1.md#finding) | Independent review of the encodings, uniform containment estimates, deletion procedure, total and single length counts and attribution. |

## Current assessment

[Selected decision](#decision-rows)
