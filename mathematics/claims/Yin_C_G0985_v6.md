---
author: Yin
---

# Nonzero trace parameters and denominators near the top degree

<a id="statement"></a>
## Which separate sums must retain large denominators?

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [rational formulation with one ordinary endpoint](Yin_C_G0985_v5.md#test) allows zeros and either sign at one.
I first show that we can avoid every zero without moving the target, and then use the [prime length Fourier test](Yin_C_G0985_v1.md#prime) to bound denominators using only a final fraction of the degrees.
The latter step needs no bound on the number of primes shared between parameters.

Use the [cyclic trace](Yin_C_G0985_v1.md#product) \(P=\operatorname{tr}\prod_{i=0}^{n-1} L(a_i,z)\), and let \(G\) be the dihedral group of the index set \(I=\mathbb Z/n\mathbb Z\).
The following two assertions apply together to the full problem.

1. In the [fixed target assertion (3)](Yin_C_G0985_v5.md#statement) let \(c=n-2d\) be odd and at least three.
   With \(t,e,P,d\) fixed, lists with **every** parameter nonzero and in \(K\) are dense among all the real solutions there.
   In particular in the equivalence (5) at odd prime lengths we may require every parameter to be nonzero.
2. Take any sufficiently large odd prime \(n\), any nonzero entries in [either of the two fields](Yin_C_G0985_v1.md#reflection) with the indicated conjugacy convention, \(1<|a_0|\le2\), and \(|a_i|<1\) at all other positions except possibly one with \(|a_i|=1\).
   Assume \(|P(1)|\ge1\).
   Fix \(0<\alpha<1\) independently of \(n\).
   Let \(q_1,q_2\) be positive integers satisfying
   \[
   \begin{split}
      q_1 A(I\setminus J)&\in\mathbb Z\qquad (|J|=1,3),\qquad
                  A(S)=\sum_{g\in G}\prod_{i\in S}a_{g(i)},\\
      q_2 E_j&\in\mathbb Z\qquad(j\text{ even},\ \alpha n\le j\le n),\qquad
                  E_j=\sum_{|S|=j}\prod_{i\in S} a_i .
   \end{split}                                                          \tag{1}
   \]
   Then
   \[
                \max(\log q_1,\log q_2)\gg_\alpha n .                   \tag{2}
   \]
   In fact if \(\log q_1=o(n)\), then \((\log q_2)/n\to\infty\).

All sums in (1) are rational by cyclic symmetry.
We impose no coprimality condition.
Only the two top levels need separate orbit sums.
For each remaining high even degree, a single symmetric sum suffices.

<a id="avoid"></a>
## Avoiding zero at every step of the inverse recursion

Use the [cut at the ordinary endpoint](Yin_C_G0985_v5.md#split), writing
\[
  R_j U=z^jU(1/z),\quad H=B+etR_d B,\quad m=n-d-1,\quad
      P=HA+(R_d H)(R_{n-d}A),\qquad \deg B<d,\quad\deg A\le m .
\]
Here \(A,B\) are stable with constant terms one.
In the recursion (4) there, nonvanishing at length \(j\) means that the coefficient of degree \(j\) of the current polynomial is nonzero.
The degree is allowed to drop while running this test.
All steps are continuous rational operations in a neighborhood of a stable input.
We may first approximate \(B\) so that its own parameters are all nonzero over \(K\), by perturbing them directly and using the forward recursion.
At the same time keep \(P,t,e\) fixed, solving for \(A\) close to the given one by [the full rank minor](Yin_C_G0985_v5.md#density).
Henceforth fix such a \(B\).
Then \(H\) and \(R_d H\) are coprime because all roots of \(H\) lie in the open disk.

For \(1\le u\le(c-1)/2\), the map \(A\mapsto HA+(R_d H)(R_{n-d}A)\) is onto the space fixed by \(R_n\) even on \(\deg A\le n-d-u\).
In fact the [kernel description](Yin_C_G0980_v2.md#rational) is \(A=(R_d H)U\) with \(R_c U=-U\), here supported in degrees \(u,\ldots,c-u\) for \(U\).
Its dimension \((c-2u+1)/2\) gives rank \((n+1)/2\).
Every preimage of \(P\) has constant term one.

Set \(s=c-2u\), \(j_0=n-d-u\).
In this smaller space choose any preimage \(A_0\) and consider the line
\[
           A_x=A_0+x(R_d H)(z^u-z^{c-u}),\qquad x\to+\infty .
\]
Use the rational formulas of the inverse recursion only to test identities on the affine space, without imposing stability on this line.
The steps above \(j_0\) do nothing and \(b=[z^{j_0}]A_x=-x+O(1)\).
The next polynomial
\[
                  \frac{A_x-b R_{j_0}A_x}{1-b^2}
                   \ \longrightarrow\ H(1-z^s)
\]
has degree at most \(j_0-1\).
The limit has degree \(s+d\le j_0-1\).
In the limit the intervening higher steps do nothing.
While reducing \(H_i(1-z^s)\) at length \(s+i\), \(i\ge1\), the leading coefficient is \(-h_i\) with \(h_i=[z^i]H_i\).
The new polynomial is \(H_{i-1}(1-z^s)\), with
\[
                H_{i-1}=\frac{H_i-h_i R_i H_i}{1-h_i^2}.
\]
Start at \(H_d=H\), so \(h_d=et\) and \(H_{d-1}=B\).
The remaining \(h_i\) down to \(i=1\) are the chosen nonzero coefficients from the recursion for \(B\).
None of these \(h_i\) has absolute value one.
At length \(s\) the limit has leading coefficient \(-1\), and we stop before dividing at this step.
Thus the coefficients tested at all lengths \(s,\ldots,s+d\) have nonzero limits.
Continuity up to these steps suffices, since the intervening denominators tend to nonzero numbers after the first division.

The values \(s=1,3,\ldots,c-2\) cover \(1,\ldots,m-1\) by these intervals because \(d\ge1\).
The case \(u=1\) also tests the coefficient at \(m\) directly.
Hence each tested coefficient is a nonzero rational function on the full affine space of preimages of \(P\).
The union of their zero sets has empty interior where all steps are defined, by taking a product of the nonzero numerator polynomials.
Now approximate in the open stable part by points over \(K\) avoiding these zeros, using affine coordinates defined over \(K\).
The inverse recursion gives the asserted lists.

<a id="concentration"></a>
## Concentration from the first scalar test

For the second assertion one can even replace the first line of (1) by
\[
           q_1\sum_{|J|=1,3} A(I\setminus J)^2\in\mathbb Z .             \tag{3}
\]
Indeed the original first line implies (3) with \(q_1^2\) in place of \(q_1\), which suffices for both conclusions.
Suppose along a sequence that (3) and the second line of (1) hold with \(\log q_1=o(n)\) and \(\log q_2=O(n)\).
By the [Fourier test on complementary sets](Yin_C_G0985_v1.md#prime), the sum in (3) is positive.
That nonvanishing uses just the two field choices, the prime length and the absence of zero parameters.
Set \(\Delta=\sum_{i\ne0}(1-a_i^2)\).
For \(|J|=1,3\) the bound \(2\log|a_i|\le a_i^2-1\) at ordinary positions gives
\[
             |A(I\setminus J)|\le 4n\exp((3-\Delta)/2).
\]
Since (3) is at least one, \(\Delta=O(\log n+\log q_1)=o(n)\).

Negate the whole list if necessary so that
\[
                  U=\prod_i(1+a_i),\qquad |U|\ge1/2.
\]
This is possible since \(P(1)=\prod_i(1+a_i)+\prod_i(1-a_i)\).
Both tests are unchanged.
If there is an ordinary endpoint it is now \(+1\).
The number of negative ordinary parameters is \(o(n)\).
Otherwise, for a subsequence with \(h\gg n\) such parameters, their \(h\) factors in \(U\) have product at most \((\Delta/h)^h\) by arithmetic and geometric means, contradicting \(|U|\ge1/2\) since all remaining factors are bounded by three.

<a id="layers"></a>
## High symmetric sums and finite differences of sign averages

For \(0\le k\le n\), let \(w_k\) be the mean of
\[
              \tfrac12\left(\prod_i(1+x_i a_i)+\prod_i(1-x_i a_i)\right)
\]
over signs \(x_i=\pm1\) with exactly \(k\) negatives.
For any fixed \(0<\delta<1/2\), uniformly on \(\delta n\le k\le (1-\delta)n\), we have
\[
                      |w_k|\le\exp(-\omega(n)),                         \tag{4}
\]
where the ratio of the negative exponent's magnitude to \(n\) tends to infinity.
In each product at least \(\delta n/2\) ordinary positive parameters contribute a factor \(1-a_i\).
These factors have sum at most \(\Delta\), so the estimate follows as for \(U\).

By expansion
\[
          w_k=\sum_{j\ {\rm even}} E_j
                      \sum_{v=0}^j(-2)^v \binom jv\binom kv\big/\binom nv .
\]
Indeed each \(x_i\) is one minus twice the indicator of being negative, and the probability that a given \(v\)-set is negative is \(\binom kv/\binom nv\).
The terms with \(j<r=\lceil\alpha n\rceil\) are polynomial in \(k\) of degree below \(r\).
Each \(\binom nv\) divides \(\Lambda=\operatorname{lcm}(1,\ldots,n)\), since the factorial valuation at each prime power up to \(n\) contributes at most one to the valuation difference.
We have [\(\log\Lambda=O(n)\)](Yin_C_G0985_v3.md#degree).
It follows that \(q_2\Lambda\) times each forward difference of order \(r\) of \(w_k\) is an integer.
On the integer interval in (4), for every difference wholly supported there, its absolute value after scaling is bounded by
\[
                  q_2\Lambda 2^r\exp(-\omega(n))<1 .
\]
Thus on this interval \(w_k\) agrees with a polynomial of degree less than \(r\) whenever the interval contains at least \(r\) integers, by interpolating the first \(r\) and using the recurrence.

<a id="ratios"></a>
## The coefficient ratios cannot cancel on two separated levels

Put \(b_i=(1-a_i)/(1+a_i)\) and \(b_0=-\beta\), so \(\beta>0\).
Let \(e_j\) be the elementary symmetric sums for \(i\ne0\), with \(e_0=1\).
At least \(n-2\) ordinary \(b_i\) are positive and the others are zero.
For \(j\ge1\) put \(L_j=e_j+\beta e_{j-1}\).
As in the [sign calculation at prime length](Yin_C_G0985_v1.md#prime), for \(1\le k<n\)
\[
       2\binom nk w_k=U(e_k-\beta e_{k-1}+e_{n-k}-\beta e_{n-k-1}).
                                                                         \tag{5}
\]
Indeed the coefficients of \(\prod_i((1+a_i)+(1-a_i)z)\) give the first product summed over the signs, and the second product interchanges layers \(k,n-k\).

Choose \(\delta=(1-\alpha)/16\).
Uniformly on \(\delta n-1\le j\le(1-\delta)n+1\), one has \(e_j/e_{j-1}=o(1)\).
Every product for \(e_j\) has at least \(j-h\) indices with \(a_i>0\), where \(h=o(n)\) is the number of negative ordinary parameters.
Counting these indices gives
\[
           (j-h)e_j\le\sum_{i\ne0,\ a_i>0} b_i\, e_{j-1}\le\Delta e_{j-1}.
\]
Thus also \(L_{j+1}/L_j=o(1)\) throughout the interval of (4), uniformly in \(\beta\).

Take \(k_1=\lceil 2\delta n\rceil,\ k_2=\lceil 3\delta n\rceil,\ j_*=\lceil4\delta n\rceil\).
There are at least \(r\) consecutive integers between \(j_*\) and \(n-j_*\).
On these integers (5) gives \(|w_j|\le |U|L_{j_*}\).
Interpolate at \(r\) consecutive such integers and evaluate at each of \(k=k_1,k_2\).
The sum of absolute interpolation weights is at most \((2n)^{r-1}/(r-1)!\le e^{2n}\), by the factorial denominators at consecutive nodes.
But both \(L_{j_*}/L_k\) and \(L_{n-k}/L_k\) are at most \(\exp(-\omega(n))\), since each uses a positive proportion of the successive ratios just bounded.
Equation (5) and \(\binom nk\le2^n\) therefore give
\[
           |e_k-\beta e_{k-1}|=o(L_k),\qquad e_k/e_{k-1}=(1+o(1))\beta
                  \quad(k=k_1,k_2).
\]

This contradicts the decrease of \(j e_j/e_{j-1}\).
Indeed apply \(f f''\le (f')^2\) at zero to the derivative of order \(j-1\) of \(\prod_{i\ne0}(1+b_i z)\), taking this derivative as \(f\).
It has real roots by Rolle's theorem, and the inequality follows by differentiating \(f'/f\) as a sum of reciprocal linear factors.
It yields \((j+1)e_{j+1}/e_j\le j e_j/e_{j-1}\), whereas \(k_2/k_1\to3/2\).
This contradiction proves both denominator assertions.

<a id="application"></a>
## Consequences for a rational witness

In the strengthened [test (5)](Yin_C_G0985_v5.md#test), \(P(1)\ne0\) by [the factorization at one](Yin_C_G0985_v5.md#split), so \(|P(1)|\ge1\).
Along any such witnesses as the prescribed integer \(s\to\infty\), \(n\to\infty\).
Indeed the positive logarithmic measures tend to zero.
At bounded degree the monic integer polynomials of bounded measure form a finite set, since expanding the roots bounds each coefficient by \(2^n M(P)\).

The product of all individual reduced denominators clears both lines of (1) by squarefreeness of every monomial.
It must therefore grow at least exponentially in \(n\).
Even the least common denominator of the \(A(S)\) at high even degrees \(|S|\ge\alpha n\) grows at least exponentially.
In fact \(\sum_{|S|=j}A(S)=2n E_j\), so this denominator suffices for \(q_1\) and its product with \(2n\) suffices for \(q_2\).
The conclusion concerns the parameters before grouping by the total number of ones in a cyclic word.
The [grouped coefficients](Yin_C_G0985_v1.md#remaining) can have much smaller denominators.
No upper bound of subexponential size is proved for a choice of witnesses.

## Assessment history

### Decision top

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:49 |
| status | proved |
| reason | I accept the density result, the two denominator estimates including the scalar variant and their consequences. The test on the affine line stops before any singular division, and the coefficient comparison is uniform even at very small exceptional excess. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both assertions with fixed data, odd circle count at least three, and both prime length denominator conclusions for each fixed cutoff. |
| argument | [Avoiding zeros](#avoid) | Perturbation, restricted rank, limiting inverse steps, simultaneous nonvanishing and field density. |
| argument | [Concentration](#concentration) | Scalar variant, Fourier nonvanishing, deficit, sign choice and ordinary endpoint. |
| argument | [Layers](#layers) | Uniform smallness, binomial average, denominator and exact difference recurrence. |
| argument | [Ratios](#ratios) | Formula (5), uniform ratios, separated interpolation, derivative inequality and both denominator conclusions. |
| argument | [Application](#application) | Nonzero rational witnesses of odd prime length, degree divergence, both denominator bounds and grouping. |
| dependency | [Endpoint statement](Yin_C_G0985_v5.md#statement) | Fixed target conditions (3), field, root count and measure bound. |
| dependency | [Endpoint split](Yin_C_G0985_v5.md#split) | Ordered product, inverse recursion, stability, crossing criterion and value at one. |
| dependency | [Endpoint density](Yin_C_G0985_v5.md#density) | Rank and continuous solution with the prescribed data fixed. |
| dependency | [Rational test](Yin_C_G0985_v5.md#test) | Equivalence (5), both signs and optional prime lengths for every positive integer. |
| support | [Trace](Yin_C_G0985_v1.md#product) | Ordered trace, cyclic words and formula at one with the enlarged real parameter range. |
| support | [Field choices](Yin_C_G0985_v1.md#reflection) | Rational or totally real cyclic data, Galois action and dihedral multiplicity. |
| dependency | [Fourier test](Yin_C_G0985_v1.md#prime) | Complementary sets, all frequencies and the sign layer coefficient calculation only. |
| support | [Grouped coefficients](Yin_C_G0985_v1.md#remaining) | Grouping by the number of ones versus separate orbit data. |
| dependency | [Least common multiple](Yin_C_G0985_v3.md#degree) | Exponential upper bound by doubling only. |
| dependency | [Representation](Yin_C_G0980_v2.md#rational) | Prescribed cost, coprime reversals, kernel description and rank. |
| support | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic translated prime cyclotomic polynomial. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total root product and natural logarithm with circle zeros. |
| support | [BBL09](../audits/literature/BBL09/Yin_U001.md#bbl09-u001) | Comparison with the positive-variable Newton specialization of Corollary 4.17 only. |
| review | [R2716](../audits/reviews/Yin_R_G2716_v1.md#finding) | Independent review of every step including the applications, the two fields and the comparison of coefficient inequalities. |

## Current assessment

[Selected decision](#decision-top)
