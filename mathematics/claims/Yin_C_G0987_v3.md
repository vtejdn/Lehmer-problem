---
author: Yin
---

# Entropy of independent shifts of a sparse signed return

Suppose we move each term of a signed relation between powers of an algebraic unit by either zero or the same nonzero number of places.
How much of the choice of shifts can we recover from the resulting word?
For the longer return in each [weighted test of C987 v1](Yin_C_G0987_v1.md#statement), the uncertainty per term tends to zero.
With a sufficiently long interval of possible shifts, even the sum of the shifted terms has large entropy given the original word.

On 29 December 2026 UTC I developed this deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher assigned the [partial translation test in S63](../strategies/Yin_S_G0063.md#translation), supplied the equivalence for one subset and also suggested resampling within intervals while keeping the counts of each sign.
I use [the comparison with a random basis in C933 v89](Yin_C_G0933_v89.md#basis) for the first question and compare the actual shifts with such resampling followed by slightly larger shifts for the second.

<a id="statement"></a>
## Independent shifts and the two entropy estimates

Let \(\alpha\) be an algebraic unit of degree \(d\) which is not a root of unity.
Identify \(\mathbb Z[\alpha]\) with \(\mathbb Z^d\) in the ascending power basis and put \(v_j=\alpha^j\) for all integers \(j\).
Use \(I=\{0,\ldots,n-1\}\), \(n\ge1\), and the [signed returns, signing count \(S(J)\), partition function \(Z(t)\) and law \(\mathbb P_t\) of C987 v1](Yin_C_G0987_v1.md#statement).
Thus a return \(W=(J,s)\) of length \(K\) satisfies \(\sum_i s_i\alpha^{j_i}=0\), and each ordered return has mass \((t/2)^K/(K!Z(t))\).
Repeated occurrences are distinguishable.

Take any \(\mu>0\), set \(a=n\mu\) and let \(P\) be a law on these returns with finite
\[
           M=\mathbb E_P K,\qquad
           \epsilon=D(P\Vert\mathbb P_\mu)+\log Z(\mu).               \tag{1}
\]
We use natural logarithms, relative entropy \(D(P\Vert R)=\mathbb E_P\log(P/R)\) and Shannon entropy \(H(P)=\mathbb E_P\log(1/P)\) on the support of \(P\).
Conditional Shannon entropy averages the entropies of the conditional laws.
For a finite law \(p\) put \(h_2(p)=-\log\sum_z p(z)^2\) and \(h_\infty(p)=-\log\max_z p(z)\).
These satisfy \(h_\infty(p)\le h_2(p)\le H(p)\) by the maximum bound and concavity of the logarithm.
Write \(Q_N\) for the law of an unrestricted ordered word of Poisson length with mean \(a\), independent uniform labels from \(0,\ldots,N-1\) and independent fair signs.

For a finite set \(A\subset\mathbb Z\) of size \(q\ge2\), draw shifts \(B_i\) independently and uniformly from \(A\) given \(W\).
Put
\[
 Y=((j_i+B_i)_i,s),\qquad U=\sum_i s_i\alpha^{j_i+B_i},
 \qquad p_W=\mathcal L(U\mid W).
\]
Write \(N(Y)\) for the number of shift lists \(B'\in A^K\) whose subtraction from \(Y\) gives a return in \(I\), allowing every such return regardless of its \(P\)-mass.

**Any set of shifts.**
At finite length we have
\[
 \begin{split}
 \mathbb E\log S(J)&\le\epsilon,\\
 \mathbb E h_2(p_W)&\ge M\log 2-\epsilon,\\
 H(B\mid Y)&\le\mathbb E\log N(Y)\le M\log(q/2)+\epsilon .
 \end{split}                                                         \tag{2}
\]
For \(A=\{0,h\}\) with \(h\ne0\) the exact conditional probability of \(U=0\) is \(2^{-K}S(J)\).
Thus if \(\epsilon=o(M)\), the shifted sum given the return has Shannon entropy \(M\log2+o(M)\), and \(H(Y)-H(W)=M\log2+o(M)\).
The estimates are uniform in the step, including steps depending on the input parameters and chosen before the word.
For \(1\le h=o(n)\) we also have
\[
        D(\mathcal L(Y)\Vert Q_{n+h})=a-M\log2+o(M).                  \tag{3}
\]

**An interval of shifts.**
Suppose now that \(\mu\to0\), \(M\to\infty\), \(\epsilon=o(M)\) and \(A=\{0,\ldots,q-1\}\), with
\[
                   q=o(n),\qquad Mq/n\longrightarrow\infty .
\]
Then
\[
 \mathbb E h_\infty(p_W)\ge M-o(M),\qquad
 D(\mathcal L(Y)\Vert Q_{n+q-1})\le a-M+o(M).                         \tag{4}
\]
If also \(\mu\) is the total logarithmic Mahler measure of the minimal polynomial, \(d\log(2n)=o(a)\) and \(M\sim a\), then
\[
       \mathbb E h_\infty(p_W)=a+o(a),\qquad
       H(U\mid W)=a+o(a),\qquad
       D(\mathcal L(Y)\Vert Q_{n+q-1})=o(a).                          \tag{5}
\]
Here the condition on the width becomes \(\mu q\to\infty\).
In particular, the lower bound in (2) for arbitrary \(q\) and the saturation in (5) leave a range of widths open.

**Weighted returns.**
Under [C987 v1, (2)–(3)](Yin_C_G0987_v1.md#statement) for these powers, take \(W\) to be the longer color, with its own order and signs, in any of the following laws on the two interleaved returns.
Normalize each indicated nonnegative weight to mass one.
Use \(D=K_1-K_2\) in these weights, as in v1.

1. Integrate the equal-intensity laws against \(T_m1_{\mathcal C}\,du\) on \([-\delta,\delta]\).
2. At a maximizer of the restricted second moment in (4) of v1, weight the equal-intensity law by \(D^2 1_{\mathcal C}\).
3. At common intensity \(\mu\), weight by \(D\sinh(\delta D)1_{\mathcal H}\) as in v1, (5).

All three laws give \(M\to\infty\) and \(\epsilon=o(M)\).
In the third law \(M\sim a\), so (5) applies to the [shrinking strict records of v1](Yin_C_G0987_v1.md#records) for the stated widths.
The same conclusions as for the third law hold for a single return at intensity \(\lambda\mu\) in the notation of v1.

<a id="weights"></a>
## Passing to the longer color

Write \(E,r,m,\delta,\lambda\) as in [v1](Yin_C_G0987_v1.md#statement), so \(\delta=r^4\), \(\lambda=e^\delta\), and \(E+\log(2+a)/a=o(r^{24})\).
In the first two laws \(r^3a/2\le K\le2a\).
For a specified color and a specified return of length at most \(2a\), the ratio of its probabilities at \(\mu e^u\) and \(\mu\) is at most \(\exp(2\delta a+Ea)\), by \(Z(\mu e^u)\ge1\).
Bounding both weights by \(4a^2\), summing over the choice of longer color and integrating out the other color give a bound for the marginal density relative to \(\mathbb P_\mu\).
After normalization its logarithm is at most \(2\delta a+Ea+O(\log(2+a))\), since the integral in v1, (4) is asymptotic to \(2m\) and the maximum is at least \((1-o(1))a/r^2\).
The restricted second moment is continuous on the compact interval by the finite length cutoff.
This proves \(\epsilon=o(M)\) in both cases.

In the third law \(K=(\lambda+O(r^{10}))a\) and the weight is at most \(2a\exp(2\delta a)\).
Its integral is at least \((1-o(1))a\) by [v1, (5)](Yin_C_G0987_v1.md#unequal), since \(Z(\lambda\mu)Z(\mu/\lambda)\ge Z(\mu)^2\) by Cauchy–Schwarz in the return series.
The same marginal comparison gives \(\epsilon=o(a)\).
Finally at intensity \(\lambda\mu\) the [length estimates of v1](Yin_C_G0987_v1.md#ends) give \(M\sim a\), and the log density relative to \(\mathbb P_\mu\) is at most \(\delta K\).
This gives the assertion for one return.

<a id="basis"></a>
## Two independent equations on one word

For any positive function \(F\) of a return with finite \(\mathbb P_\mu\)-mean we use
\[
       \mathbb E_P\log F\le D(P\Vert\mathbb P_\mu)
                                    +\log\mathbb E_{\mathbb P_\mu} F. \tag{6}
\]
Indeed apply the concavity of the logarithm to \(F\mathbb P_\mu/P\) on the support of \(P\).
By [the two-signing identity of v1](Yin_C_G0987_v1.md#weights), \(\mathbb E_{\mathbb P_\mu} S(J)=Z(\mu)\).
This proves the first bound of (2) even for arbitrary integer columns.

Let \(c_1,c_2,\ldots\) be independent copies of a finitely supported random variable \(c\) in \(\mathbb Z[\alpha]\) with every mass at most \(1/2\).
Given a return \(W\), write \(f(W)\) for the probability of the additional equation
\[
                     \sum_i s_i c_i\alpha^{j_i}=0 .
\]
Then
\[
               \mathbb E_{\mathbb P_\mu} 2^K f(W)\le Z(\mu).          \tag{7}
\]
To see this, let \(L_c\) denote the integral matrix of multiplication by \(c\), and put \(G(x)=\sum_{j\in I}\cos(2\pi v_j^{\mathsf T}x)\).
Orthogonality of characters on two copies of \(\mathbb T^d\) gives
\[
       Z(\mu)\mathbb E_{\mathbb P_\mu}2^K f(W)
         =\int \exp\big(2\mu\,\mathbb E_c G(x+L_c^{\mathsf T}y)\big)
                                                             \,dx\,dy .
\]
In fact each term in the expansion has the two equations imposed by integration over \(x,y\), and the series of absolute values is bounded by \(e^{2a}\).

Partition the unit circle into successive half-open intervals of lengths equal to the masses of \(c\).
Read the values \(c',c''\) at a uniform point and at the point half a turn away.
Both have law \(c\) and they are distinct since no interval is longer than half a turn.
As in [the basis comparison of C933 v89](Yin_C_G0933_v89.md#basis), convexity bounds the last integral by the mean over the pair of
\[
           \int\exp\big(\mu G(x+L_{c'}^{\mathsf T}y)
                       +\mu G(x+L_{c''}^{\mathsf T}y)\big)\,dx\,dy .
\]
The two arguments together are uniform on the product torus.
Indeed their integral matrix has nonzero determinant because multiplication by \(c'-c''\) is invertible over \(\mathbb Q(\alpha)\).
The induced torus map is onto by lifting to real coordinates, so translations of the target preserve the image law.
Each integral is \(Z(\mu)^2\), proving (7).

<a id="binary"></a>
## The shifted sum and the possible original words

Let \(B'\) be an independent copy of the shifts given \(W\).
The collision probability of the two shifted sums is \(f(W)\) for \(c=\alpha^{B_i}-\alpha^{B'_i}\).
Every mass is at most \(1/q\) because for fixed \(B'_i\) the powers are distinct.
By (6) and (7) with \(F=2^K f(W)\) this gives the second bound of (2).

To count possible original words, start with the actual \(W,B\).
If subtracting \(B'\) from \(Y\) gives a return then
\[
               \sum_i s_i\alpha^{j_i}(\alpha^{B_i-B'_i}-1)=0 .
\]
Again each mass of the multiplier is at most \(1/q\).
For this choice of \(c\), \(\mathbb E[N(Y)\mid W]\le q^K f(W)\), since the equation alone does not impose the original window.
Applying conditional concavity, (6) and (7) gives the bound on \(\mathbb E\log N(Y)\).
The conditional entropy is bounded by the mean log support size.
All word entropies here are finite since the length has finite mean and the alphabet is finite for each input.
For example, comparison with the geometric law of the same mean bounds the entropy of the length by \(1+\log(1+M)\).
The correspondence \((W,B)\leftrightarrow(Y,B)\) now gives
\[
                      H(Y)-H(W)=M\log q-H(B\mid Y).                  \tag{8}
\]

For \(A=\{0,h\}\) the shifted sum equals \((\alpha^h-1)\sum_{i:B_i=h}s_i\alpha^{j_i}\).
The second factor vanishes exactly when reversing the signs at those occurrences gives another signing.
Every signing occurs once and \(\alpha^h-1\ne0\), proving the exact probability.
Also \(H(U\mid W)\le M\log 2\).
For (3), a word of length \(k\) in the window of \(Q_N\) has mass \(e^{-a}(a/(2N))^k/k!\).
Since \(\mathbb P_\mu\) is \(Q_n\) conditioned on returning, comparison of the two reference masses gives
\[
 D(\mathcal L(Y)\Vert Q_{n+h})
    =D(P\Vert\mathbb P_\mu)+a-\log Z(\mu)
          +M\log(1+h/n)-\big(H(Y)-H(W)\big).
\]
Together with (2) and (8) this proves (3).

<a id="counts"></a>
## The cost of the signed counts in short intervals

For (4) take an integer \(L\) with \(\max(1,n/M)=o(L)\) and \(L=o(q)\).
To justify this choice, (6) with \(F=e^{tK}\) and [the length bound of v1](Yin_C_G0987_v1.md#counts) give \(tM\le\epsilon+a(e^t-1)\) for every \(t>0\).
Taking the limit first along the sequence at fixed \(t\) and then as \(t\downarrow0\) gives \(M\le(1+o(1))a\).
Thus \(M/n\to0\), and the width hypothesis gives \(q\to\infty\) and \(n/M=o(q)\).

Partition \(I\) into successive intervals of \(L\) positions, shortening the last as needed.
Let \(C\) record the ordered list of pairs consisting of the interval and the sign of each occurrence.
Write \(X=(X_l)_{1\le l\le g}\) for the corresponding counts, with \(g=2\lceil n/L\rceil=o(M)\).
For \(Q=Q_n\) the counts are independent Poisson variables of means \(b_l=\mu\# I_l/2\), where \(I_l\) is the interval in pair \(l\).
In particular \(\sum_l b_l=a\).
Use subscripts for the laws of \(C,X\) under any input distribution.
We claim that
\[
  \mathbb E_P[-\log Q_X(X)]\le a-M+o(M),\qquad
                   D(P_C\Vert Q_C)\le a-M+o(M).                     \tag{9}
\]

Put \(R=\mathbb P_\mu\).
For real \(u_l\ge0\), the same expansion as in [the field bound of v1](Yin_C_G0987_v1.md#counts), now with the two signs weighted separately, gives
\[
                \mathbb E_R\exp\left(\sum_l u_l X_l\right)
                    \le \exp\left(\sum_l b_l(e^{u_l}-1)\right).
\]
In the integral each extra term in the exponent is \((\mu/2)(e^{u_l}-1)\) times a unit complex character, so taking absolute values gives this upper bound.
Write \(\Phi(x,b)=x\log(x/b)-x+b\), with \(\Phi(0,b)=b\).
For a prescribed count vector \(x\), take \(u_l=\log(x_l/b_l)\) if \(x_l>b_l\) and zero otherwise.
It follows that
\[
           -\log R_X(x)\ge\sum_{x_l>b_l}\Phi(x_l,b_l).
\]
The mean of the left side under \(P_X\) is \(D(P_X\Vert R_X)+H(P_X)=o(M)\).
Indeed relative entropy decreases under projection by the conditional decomposition into marginal and mean conditional relative entropies.
Each relative entropy is nonnegative by concavity of the logarithm.
Comparison with \(g\) independent geometric counts of mean \(M/g\) bounds \(H(P_X)\) by \(g(1+\log(1+M/g))=o(M)\).
Since \(\Phi(x,b)\ge(x-b)^2/(2x)\) for \(x>b\) by integrating its second derivative \(1/x\), Cauchy–Schwarz gives
\[
        \mathbb E_P\sum_l(X_l-b_l)_+
             \le\left(2M\,\mathbb E_P\sum_{X_l>b_l}\Phi(X_l,b_l)\right)^{1/2}
             =o(M).
\]
For \(x\le b\) we have \(\Phi(x,b)\le b-x\).
Thus the expected sum over all coordinates of \(\Phi(X_l,b_l)\) is at most \(a-M+o(M)\).
In \(-\log Q_X(X)\) the extra cost per coordinate is \(O(1+\log(1+X_l))\) by comparing the log factorial with the integral of the logarithm.
Its expected total is \(o(M)\) by concavity, proving the first bound of (9).

Both \(R\) and \(Q\) are exchangeable at fixed length, hence give the same uniform ordering of the signed intervals given \(X\) whenever \(R_X(X)>0\).
Consequently
\[
 D(P_C\Vert Q_C)=D(P_C\Vert R_C)+
                     \mathbb E_P\log\frac{R_X(X)}{Q_X(X)}
           \le D(P\Vert R)+\mathbb E_P[-\log Q_X(X)] .
\]
This proves (9) without requiring exchangeability of \(P\).

<a id="interval"></a>
## Comparing the shifts with resampling

Given \(C\), restore each label independently and uniformly in its interval, keeping its sign.
Then shift each restored label independently and uniformly by an integer in \([-L,q-1+L]\).
Write \(T_C\) for the resulting law on words and \(T\) for its mixture using \(Q_C\).
For each original word \(W\) the conditional law of \(Y\) satisfies the pointwise bound
\[
           \mathcal L(Y\mid W)\le (1+2L/q)^K\, T_{C(W)} .             \tag{10}
\]
Indeed every possible true output at one position is reachable from every restored label in that interval.
The bound also holds after conditioning just on \(C\).
Applying the relative entropy decomposition first to the joint laws of \(C,Y\) and then to their output marginals gives
\[
           D(\mathcal L(Y)\Vert T)
                     \le D(P_C\Vert Q_C)+M\log(1+2L/q).
\]
Under \(T\) the restored input has law \(Q_n\), so every shifted label has mass at most \(1/n\) independently at a given length, with independent fair signs.
On the support of \(Y\), \(T/Q_{n+q-1}\le ((n+q-1)/n)^K\).
The second bound of (4) follows from (9).

Under \(T\) every atom of the sum has mass at most \(e^{-a}Z(\mu)\).
Indeed the characteristic function at \(x\in\mathbb T^d\) is
\[
      e^{-a}\exp\left(\mu\,\mathbb E_b
                  \sum_{j\in I}\cos(2\pi v_{j+b}^{\mathsf T}x)\right),
\]
where \(b\) is uniform on the enlarged interval of shifts.
It is nonnegative, so its integral bounds every atom by Fourier inversion.
By convexity we may first integrate the exponential at fixed \(b\) and then average.
The fixed shift preserves \(Z(\mu)\) because multiplication by \(\alpha^b\) preserves the return equation in both directions.

The law of the sum under \(T_C\) depends only on \(X\), since a permutation of the occurrences leaves the sum unchanged.
In the mixture \(T\) this law therefore contributes with weight \(Q_X(X)\).
Combining this observation with (10) yields, for every \(W\),
\[
                  \max_z p_W(z)\le
            (1+2L/q)^K\,e^{-a}Z(\mu)/Q_X(X).
\]
Taking negative logarithms and using (9) proves the first bound of (4).

For (5), at every embedding sending \(\alpha\) to \(\beta\), the sum \(U\) has absolute value at most \((1+K)\max(1,|\beta|)^{n+q}\).
The [norm separation argument of C933 v88](Yin_C_G0933_v88.md#cells) bounds the log support size at fixed \(W\) by
\[
                    (n+q)\mu+d\log(8(1+K)).
\]
Indeed intervals of length \(1/2\) in each real coordinate, taking real and imaginary parts at one embedding per complex pair, distinguish algebraic integers by their norm.
The expectation of this upper bound is \(a+o(a)\) under the hypotheses of (5), since \(M\sim a=n\mu\) and \(\mu\to0\).
Together with (4) and the entropy comparisons this proves (5).

<a id="comparison"></a>
## What the shift action contributes

For an arbitrary list of integer columns and any signed return, the number of subsets with signed sum zero is still \(S(J)\), by reversal of signs on a subset.
For a uniform random subset the second bound of (2) also holds for the sum on that subset.
Indeed the collision multipliers in (7) are then \(0,1,-1\), with masses \(1/2,1/4,1/4\), and their matrices are scalar.
The word estimate in (4) used only the distribution and width assumptions and the count argument.
The estimate for the sum in (4) also holds for columns extended to the required indices if the log partition function at intensity \(\mu\) on every translate \(I+b\) with \(-L\le b\le q-1+L\) is uniformly \(o(M)\).
In particular this follows for any extension if \(\mu q=o(M)\), since changing the window by \(b\) changes the exponent by at most \(2\mu |b|\).
The additional support bound in (5) uses the algebraic norm.

The binary conclusions about the actual shifted word and sum can fail even under [v1, (2)](Yin_C_G0987_v1.md#statement).
Start with [the integer columns of v2](Yin_C_G0987_v2.md#statement), writing \(n_0,\mu_0\) for their parameters.
Replace each column by two consecutive copies and use \(n=2n_0,\ \mu=\mu_0/2\).
Extend the columns by one arbitrary entry on the right.
The new partition function is \(Z_0(2t)\), so \(a=n_0\mu_0\) and the pressure comparison is unchanged.
For \(P=\mathbb P_{\lambda\mu}\) chosen as in v1 we have \(M\sim a\) and \(\epsilon=o(a)\) by [the single-return argument](#weights).
Conditional on the indices of the pairs and the signs, the original parities are independent fair bits since changing any parity within its pair preserves the return.

Take shifts \(0,1\).
An occurrence with even original index contributes the same column whatever its shift.
Thus \(H(U\mid W)\le (M/2)\log2\).
Given \(Y\), all legal inverse lists are equally likely by the weight of an ordered return of fixed length.
Every odd output index has two inverse choices within the same pair, independently of all other choices in any legal inverse list.
The expected number of odd output indices is \(M/2\), so \(H(B\mid Y)\ge(M/2)\log2\).
This example tests the pressure hypothesis alone and has repeated columns, unlike [the example before duplication](Yin_C_G0987_v2.md#comparison).

Even for genuine powers, a fixed return of \(k\) occurrences at one label with equally many signs of each kind has at most \(k+1\) possible sums after a binary shift.
The entropy estimates for the weighted laws rely on (1).
They impose restrictions on the returns carrying the [moments of v1](Yin_C_G0987_v1.md#scope) but give no upper bound excluding those moments.

## Assessment history

### Decision entropy

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:11 |
| status | proved |
| reason | I accept the binary and interval estimates for the actual powers and their transfer to the weighted laws. The duplication example separates both binary conclusions from the pressure estimate alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Entropy statements](#statement) | All laws with finite (1), every finite shift set of size at least two, fixed nonzero binary steps, the sequences in (3)–(5) and all four weighted or tilted laws. |
| argument | [Longer color](#weights) | Every prescribed family, admissible rate and maximizer, all three normalizations, the marginal density bounds and the single tilt. |
| argument | [Second equation](#basis) | Support in (6), signing mean, absolute convergence, largest mass at most \(1/2\), coupling and product Haar integral in (7). |
| argument | [Inverse choices](#binary) | Both multipliers, window restrictions, repeated positions, empty return, exact probability, finite entropy, (8) and the reference change. |
| argument | [Signed counts](#counts) | Order of limits, length and interval choices, separate sign fields, upper deviations, deficits, ordering and both estimates in (9). |
| argument | [Restoration](#interval) | Pointwise comparison (10), both projections, reference masses, sum mixture, all translations and the embedding bound for (5). |
| argument | [General columns](#comparison) | Subsets, translated partition condition, duplicated columns and parity, arbitrary last entry, repeated label and limits for the moments. |
| dependency | [Return laws](Yin_C_G0987_v1.md#statement) | Ordered words, signs, exponential series, pressure and rate in (2)–(3), both restrictions and normalizations in (4)–(5). |
| dependency | [Strict records](Yin_C_G0987_v1.md#records) | Unit, power basis, total measure, allowable lengths and uniform pressure comparison. |
| dependency | [Two signings](Yin_C_G0987_v1.md#weights) | Position bijection, (7) at equal intensities, marginal signing mean and the derivative in (8). |
| dependency | [Label fields](Yin_C_G0987_v1.md#counts) | Field expansion, length generating bound for every nonnegative field and the tails used at the endpoints. |
| dependency | [Endpoint estimates](Yin_C_G0987_v1.md#ends) | Upper tilted length and the mean and truncated mean differences in (11). |
| dependency | [Equal weights](Yin_C_G0987_v1.md#equal) | Restricted integral, truncation and supremum in (4). |
| dependency | [Unequal weights](Yin_C_G0987_v1.md#unequal) | Symmetric event, both signs of the length difference, tilt and partition ratio in (5). |
| dependency | [Moment tests](Yin_C_G0987_v1.md#scope) | Two separate sufficient upper estimates still missing. |
| dependency | [Integer windows](Yin_C_G0987_v2.md#statement) | Permitted sequences, existence of distinct columns and pressure (3) before duplication. |
| dependency | [Column construction](Yin_C_G0987_v2.md#construction) | Distinctness from nonsingular minors, endpoint bases and the grid estimate. |
| dependency | [Net counts](Yin_C_G0987_v2.md#weights) | Independent row restrictions and the exceptional weights used for the critical upper bound. |
| dependency | [Pressure](Yin_C_G0987_v2.md#pressure) | Common realization, critical upper bound and uniform lower and upper comparisons on the prescribed intensity range. |
| dependency | [Earlier comparison](Yin_C_G0987_v2.md#comparison) | Original column properties and the distinction from a polynomial shift. |
| dependency | [Random basis](Yin_C_G0933_v89.md#statement) | Basis condition and the original digit distribution for comparison. |
| dependency | [Basis argument](Yin_C_G0933_v89.md#basis) | Convexity and the nonsingular integral map on product tori only. |
| dependency | [Embedding conventions](Yin_C_G0933_v88.md#statement) | The order \(\mathbb Z[\alpha]\) and total logarithmic measure of the minimal polynomial in the original support estimate. |
| dependency | [Norm separation](Yin_C_G0933_v88.md#cells) | Real and complex cells and the support estimate with the radii of v3. |
| support | [R2748](../audits/reviews/Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 weights, fields, endpoints, restrictions and record specialization. |
| support | [R2750](../audits/reviews/Yin_R_G2750_v1.md#finding) | Independent coverage of the v2 construction, grid attribution and uniform pressure. |
| support | [R2038](../audits/reviews/Yin_R_G2038_v1.md#finding) | Independent coverage of the v89 basis comparison and product Haar argument. |
| support | [R2035](../audits/reviews/Yin_R_G2035_v1.md#finding) | Independent coverage of the v88 weighted embedding box. |
| support | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict threshold for the reciprocal record reduction in v1. |
| support | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Author version, Section 1, Corollary 2 on page 4 for the degree and total measure in the length example. |
| support | [Finite grid attribution](../audits/literature/BCPS18/readme.md#grid) | Condition (D) on page 311 and Theorem 4.2 on page 319 for the local real grid argument of v2. |
| review | [R2753](../audits/reviews/Yin_R_G2753_v1.md#finding) | Independent review of the finite inequalities, the entropy limits with their width hypotheses and the comparison with general columns. |

## Current assessment

[Selected decision](#decision-entropy)
