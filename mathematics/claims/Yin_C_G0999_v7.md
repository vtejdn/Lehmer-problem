---
author: Yin
---

# Averaging the two kernel parameters over arbitrary coefficient fields

<a id="origin"></a>
## Replacing the separation between distinct integers

I developed this argument on 30 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
In [C999 v4](Yin_C_G0999_v4.md#statement) the first nonzero change of a coefficient is an integer.
This gives a lower bound separately at the two new entries and at their difference.
For algebraic integers the changes can be very small at some embeddings.
I use a late occupied coefficient, one occupied even coefficient and a uniform bound for sampling products from conjugate pairs.
They control the size of the first difference from above at every embedding.
The product formula then bounds the average cost of small differences.
This works even if the two entries realizing the smaller and larger changes depend on the embedding.

<a id="statement"></a>
## The coefficient and the mean of the parameters

Use natural logarithms, probability arclength and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
       m\left(c\prod_i(X-\alpha_i)\right)
          =\log|c|+\sum_i\log\max(1,|\alpha_i|),\qquad c\ne0,
\]
with multiplicities.
For \(t>0\) write \(\log^\pm t=\max(0,\pm\log t)\).
Let \(R=\sum_{l=0}^N r_l X^l\) run through monic reciprocal integer polynomials with \(N=2n,\ r_0=1,\ \mu=m(R)\to0^+\).
All factorizations and multiplicities are allowed.
An index is occupied when \(r_l\ne0\).
Suppose some even \(l\) with \(0<l<N\) is occupied.
Put
\[
            q=\min\{l>0:r_l\ne0\},\qquad H=N/q,\qquad A=|r_q|.
\]

Take any number field \(k\) and \(B_1,B_2\in\mathcal O_k[X]\).
Assume \(R,B_1,B_2\) are pairwise distinct and span a two-dimensional space over \(k\).
For each embedding \(v:k\hookrightarrow\mathbb C\), suppose there exist two monic real reciprocal kernels \(K_{i,v}\) of degree \(N\) with all roots on the unit circle, giving the outputs by [Szegő composition](Yin_C_G0917_v193.md#operators)
\[
        B_i^v=R\star_N K_{i,v},\qquad
        [X^l]B_i^v=r_l\beta_l(K_{i,v}),\qquad
        \beta_l(K)=\binom Nl^{-1}[X^l]K .
\]
The kernels may vary independently at different embeddings.
For each one set
\[
        T_{i,v}=N-|[X]K_{i,v}|,\qquad
        Z=[X^q](B_1-B_2),\qquad z_v=|v(Z)|.
\]
For \(i=1,2\) put \(a_i=r_q-[X^q]B_i\).
Each \(T_{i,v}\), \(|v(a_i)|\) and \(z_v\) is positive.
At every embedding reorder the two outputs locally as \(B_{-,v},B_{+,v}\) so that
\[
             B_{-,v}=(1-\lambda_v)R+\lambda_v B_{+,v},
                    \qquad 0<\lambda_v<1 .
\]
Write \(\mathbb E_v\) for the uniform mean over all embeddings, counting both members of a complex pair.

Under these hypotheses \(H\to\infty\), and eventually some even \(j\) in \(q<j\le2q\) is occupied.
With absolute constants we have
\[
 \boxed{\begin{gathered}
   A\asymp H,\qquad
   0<z_v\le C\exp(-c\max_i T_{i,v})\quad\text{for every }v,\\
   \mathbb E_v\left[
      \log^- z_v +\sum_{i=1}^2\Big(
          T_{i,v}+\log^- T_{i,v}+\big|\log |v(a_i)|\big|\Big)
        +\log\frac1{\lambda_v(1-\lambda_v)}
                    \right]\ll1 .
 \end{gathered}}                                                     \tag{1}
\]
The field degree does not enter the constants, and there is no condition on how many indices are occupied or on their density.
This is a necessary estimate before requiring a particular nontorsion root to survive.

<a id="kernel"></a>
## Sampling products from a kernel

Suppress \(v\) and the label \(i\) when considering one kernel.
Take the sign \(\sigma=\pm1\) for which \(\widetilde K(X)=K(\sigma X)\) has nonnegative linear coefficient, either sign in case of equality.
Write \(T=N-[X]\widetilde K\), \(x=T/N\) and
\[
        \widetilde K=\prod_{a=1}^n((1+X)^2-t_a X),
            \qquad 0\le t_a\le4,\qquad \sum_a t_a=T,\qquad
        b_l=\beta_l(\widetilde K).
\]
Thus \(\beta_l(K)=\sigma^l b_l\).
For \(1\le l\le n,\ p=l/N\), [C999 v4, (4)](Yin_C_G0999_v4.md#first) gives
\[
               0\le1-b_l\le pT,\qquad |b_l|\ll e^{-pT/4}.           \tag{2}
\]
We need two more estimates, uniform in the list,
\[
 \begin{aligned}
   \left| b_l-\prod_a(1-p(1-p)t_a)\right|
                                      &\ll (T+T^2)/N,\\
                  1-|b_l|&\gg\min(1,pT)
                       \qquad\text{for all sufficiently large }N.    \tag{3}
 \end{aligned}
\]
In particular the first estimate gives \(b_l\ge-O((T+T^2)/N)\).

In the conjugate pair representation of the normalized coefficient, sample a uniform set of \(l\) slots out of the \(N\) slots.
Conditioned on which pairs are sampled once, the mean product of the selected numbers is the product of \(1-t_a/2\) over those pairs.
Equivalently, mark each pair independently with probability \(t_a/4\) and count a sign \(-1\) for every sampled slot in a marked pair.
Averaging these signs in product gives the same answer, since a complete pair gives one.
Conditional on \(m\) marked pairs and their identities, the \(2m\) slots can be assigned distinct positions sampled uniformly in a random ordering of the \(N\) slots, with the first \(l\) positions selected.
Replace those positions by independent uniform positions with replacement.
The probability of a collision is at most \(\binom{2m}{2}/N\), and on the absence of collisions the conditional law is unchanged.
The new sign mean is \((1-2p)^{2m}\) with an error at most twice the collision probability from the old mean.
Averaging over the marks, \(\mathbb E m^2\le (T/4)^2+T/4\), and the new mean is exactly the product in (3).

For the second bound we may take \(T>0\).
If \(pT\to0\), the first sum of [C999 v4, (7)](Yin_C_G0999_v4.md#small) gives
\[
                  1-b_l=\frac{N}{N-1}p(1-p)T+O((pT)^2).
\]
The expansion through \(l\) follows by coefficient extraction for every \(l\le n\).
At order \(s\) use \(e_s(t)\le T^s/s!\) and \((l)_s(N-l)_s/(N)_{2s}\le(e^2p)^s\), with falling factorials as in (7) there.
If \(pT\to\infty\) use (2).
It remains to consider a subsequence with \(pT\to u\in(0,\infty)\).
For bounded \(T\) the first estimate in (3) gives \(b_l\) within \(o(1)\) of a nonnegative product at most \(\exp(-pT/2)\).
For \(T\to\infty\) we have \(p\to0\).
If \(l\) is fixed, sampling with replacement gives \(b_l=(1-T/N)^l+o(1)\), with a nonnegative main term at most \(e^{-pT}\).
If \(l\to\infty\), use the [termwise limit in C999 v4, (11)](Yin_C_G0999_v4.md#large), with \(l\) itself as the first index there.
It gives \(b_l\to e^{-u}\).
In each case \(|b_l|\) stays bounded away from one on this subsequence.
Applying these alternatives to a hypothetical sequence with \((1-|b_l|)/\min(1,pT)\to0\) proves the uniform second bound in (3).

<a id="inputs"></a>
## Consequences of the integral input and the two algebraic integer outputs

We can take \(\mu\le1/2\).
First \(q\le N/2\) by reciprocity and the existence of an occupied strict interior index.
The [initial interval argument of C999 v4](Yin_C_G0999_v4.md#input) still gives \(H\to\infty\).
Indeed the comparison with the constant one there uses only \(R(0)=1\), the order \(q\) and \(m(R)=\mu\) to give \(\int |\log|R||\ll1+H\).
Apply [C147 v304, (2)](Yin_C_G0147_v304.md#models) to \(1/R\) with the identity change of rows.
Choose any exterior root of \(R\), which exists by monicity and positive measure, and take its order of pole \(b\).
The primitive polynomial of the nontorsion poles of order \(b\) divides \(R\) up to sign and has positive measure at most \(\mu\), since it contains the exterior root.
The pole estimate therefore implies \(\mu\gg\exp(-C(1+H))\).
Also \(A\ll H\) by [C345 v958, (1)](Yin_C_G0345_v958.md#statement) for \(R\) at \(q\), as in [C999 v4](Yin_C_G0999_v4.md#first).
All earlier power sums vanish and the normalized sum at \(q\) is \(-q r_q/N\).

The preliminary equality test of [C999 v4, (3)](Yin_C_G0999_v4.md#input) applies at every embedding.
All three outputs have constant one and are distinct, giving real affine dependence after embedding.
Equality \(|\beta_l(K_i)|=1\) at any strict interior index would force either \(K_i=(1+X)^N\) or \(K_i=(1-X)^N\).
The first gives the input, and the second would force the other output also to agree with the input at the occupied even strict interior index.
Thus the second is excluded too, since the same equality test for the other kernel would leave only two possible outputs.
Consequently \(0<T_i\le N\) and \(|\beta_l(K_i)|<1\) for \(0<l<N\).
The two multipliers differ at every occupied strict interior index, since equality there would force agreement with the input by the affine relation.
This proves the asserted nonvanishing of \(a_i,Z\).

No occupied strict interior index can have \(|r_l|=1\).
Otherwise both corresponding output coefficients have all conjugates of modulus less than one.
They are zero by their integral norms, contradicting distinctness there.
As in [the end interval argument](Yin_C_G0999_v4.md#input), [C345 v337, (2)](Yin_C_G0345_v337.md#statement) now gives an occupied \(m\in[\epsilon N,N/2]\) eventually, for an absolute \(\epsilon>0\).
Indeed if the support were in two sufficiently short end intervals, the last occupied coefficient of the lower block would have modulus one.

Within one embedding let
\[
  d_{i,l}=1-\beta_l(K_i),\quad d_i=d_{i,q},\quad
  S=\min_i T_i,\quad T=\max_i T_i,\quad
  d_{\min}=\min_i d_i,\quad d_{\max}=\max_i d_i .
\]
The two labels attaining \(S,T\) are denoted by \(s,t\) respectively, with either ordering in a tie.
All the quantities \(d_{i,l}\) are in \((0,2)\) for \(0<l<N\).
Thus the ordering in the statement exists with \(\lambda_v=d_{\min}/d_{\max}\).
For each occupied strict interior \(l\), \(d_{s,l}/d_s=d_{t,l}/d_t\), regardless of the ordering at \(q\).
Applying (2) to the affine relation at the late index \(m\) gives
\[
       z_v=A|d_s-d_t|=A d_{\max}(1-\lambda_v),
                \qquad 1-\lambda_v\ll e^{-c_0 S}                    \tag{4}
\]
for some absolute \(c_0>0\).

<a id="before"></a>
## A uniform preliminary bound over the embeddings

We prove, with an absolute constant,
\[
                 z_v\ll A\,\frac{\log^2(2H)}{H}                      \tag{5}
\]
for every embedding.
If \(S\ge L\log(2H)\) for a sufficiently large fixed \(L\), (4) proves this with room to spare.
Take \(S\le L\log(2H)\).

If \(\sigma_s^q=1\), then \(d_s\le S/H\) by (2).
Since \(d_{s,m}\gg\min(1,S)\) by (3), the common ratio at \(m\) gives
\[
                   d_t=d_s d_{t,m}/d_{s,m}\ll (1+S)/H ,
\]
which suffices.
Suppose \(\sigma_s^q=-1\), so \(q\) is odd and \(2-S/H\le d_s\le2\).
Take any occupied even strict interior \(l\), reflecting to \(l\le n\) by reciprocity.
Put \(p=l/N\).
At that index the signs disappear, so
\[
     d_{i,l}\asymp \min(1,pT_i),\qquad
     d_t=d_s d_{t,l}/d_{s,l}\gg1 .                                   \tag{6}
\]
The first assertion uses (2), (3) and \(d_{i,l}\le2\), and the second uses \(T\ge S\).
For \(T\le C_1\log^2(2H)\) with any fixed absolute \(C_1\), (6) precludes \(\sigma_t^q=1\) eventually by (2).
Thus \(2-T/H\le d_t\le2\) and (5) follows.

For \(T>C_1\log^2(2H)\) the condition \(d_t\le2\) in (6) forces \(pS\gg1\).
Indeed \(\min(1,pT)\ll\min(1,pS)\) and \(T/S\to\infty\) in this range, excluding \(pT\le1\).
Hence \(pT\gg T/S\).
Taking \(C_1\) large in terms of \(L\) and the preceding absolute constants gives
\[
       d_{t,l}\ge1-O(H^{-2}),\qquad
       d_{s,l}\le1+O((S+S^2)/N).
\]
Here (2) gives the first bound, and the approximation by a nonnegative product in (3) gives the second.
Consequently \(d_t\ge2-O(\log^2(2H)/H)\) by (6) and the lower bound for \(d_s\), proving (5).

The nonzero algebraic integer \(Z\) has \(\mathbb E_v\log z_v\ge0\), by the norm.
Thus \(A\gg H/\log^2(2H)\).
The [squared-root-list calculation of C999 v4](Yin_C_G0999_v4.md#square) now forces some occupied even index \(j\) with \(q<j\le2q\).
Otherwise the normalized \(q\)-th power sum of the squares of the roots would be \(A^2/H\to\infty\).
Their earlier normalized power sums are zero except possibly at \(q/2\), where the absolute value is bounded by \(A/H\).
This contradicts [C345 v958, (1)](Yin_C_G0345_v958.md#statement) at index \(q\) since the new measure is \(2\mu\le1\).

<a id="comparison"></a>
## Comparing the two parameters even at the exceptional embeddings

We claim
\[
                        T\ll 1+S .                                    \tag{7}
\]
First consider any subsequence of inputs and embeddings with \(S/H\to0\).
At the even \(j\) just found, the ratios
\[
                        \frac{1-b_{i,j}}{1-\sigma_i^q b_{i,q}}
\]
are equal for \(i=1,2\), with \(b_{i,l}\) denoting the oriented multipliers.
Thus \(T/H\to0\) as well.
Indeed [C999 v4, (10)](Yin_C_G0999_v4.md#small) gives either a ratio tending to zero or one whose difference from one divided by \((j-q)/q\) tends to one, on further subsequences with fixed signs.
The [separation estimate](Yin_C_G0999_v4.md#large), including [adjacent indices](Yin_C_G0999_v4.md#adjacent), excludes both alternatives when \(T/H\) stays bounded below.
These comparisons concern individual real kernels and use no integer spacing between multipliers.
Now the signs \(\sigma_i^q\) agree eventually by (10) there.
For their common sign the two comparisons of [C999 v4, (9)](Yin_C_G0999_v4.md#small) give
\[
         0\le T-S\le
          \begin{cases}
           4+O(T^2/H), &\sigma_s^q=1,\\
           O(T^2/H),   &\sigma_s^q=-1 .
          \end{cases}                                                \tag{8}
\]
For the positive sign cancel the common nonzero factor \(y_j-y_q\), where \(y_l=l(N-l)/N^2\), and use \(0\le\sum_a t_a^2/T_i\le4\) for the corresponding list.
For the negative sign cancel the common coefficient of the linear term in the second line of (9) there.
The derivation does not assume \(T_i\) bounded away from zero.
As \(T/H\to0\), this proves (7) on these subsequences.

If (7) fails, after taking a subsequence we thus have
\[
                     T/(1+S)\to\infty,\qquad S/H\ge c_1>0 .
\]
Then \(S/N\to0\), since \(T\le N\).
We prove
\[
                            b_{s,q}\ge e^{-8S/H}                     \tag{9}
\]
eventually.
Put \(K=\widetilde K_s\), \(k_l=[X^l]K\) and use the parameter list for this kernel.
Since \(k_1=N-S\ge N/2\), the [Newton induction in C999 v1](Yin_C_G0999_v1.md#occupancy) with \(c_0=1/2\) gives \(k_l\ge N k_{l-1}/(4l)>0\) through \(q=o(N)\).
The proof uses only the power sum bound \(N e^l\) and positivity at the first index, which hold here.
By the pair factorization,
\[
   NK-(1+X)K'=K\sum_a\frac{t_a(1-X)}{(1+X)^2-t_a X}.
\]
Each fraction without \(t_a\) has Taylor coefficients of modulus at most \(2r+1\) at index \(r\), since its two denominator factors have unit parameters.
For \(l<q\), the coefficient at index \(l\) on the right therefore has modulus at most
\[
        S k_l\sum_{r=0}^{l} (2r+1)(4q/N)^r\le 2S k_l
\]
eventually.
The coefficient on the left is \((N-l)k_l-(l+1)k_{l+1}\).
Division by \((N-l)k_l\) yields \(b_{s,l+1}/b_{s,l}\ge1-4S/N\).
Since \(S/N\to0\), multiplication proves (9).

At the other kernel (2) gives \(|b_{t,q}|\ll e^{-T/(4H)}\), which is \(o(e^{-8S/H})\) by the two subsequence assumptions.
For any signs, \(|d_s-d_t|\ge b_{s,q}-|b_{t,q}|\).
But (4) gives \(|d_s-d_t|\ll e^{-c_0 S}\), impossible since \(S\to\infty\) and \(H\to\infty\).
This proves (7) uniformly, as otherwise one could select such a sequence from the failures of any absolute constant on increasingly small measures.

<a id="decay"></a>
## Exponential bound for every conjugate of the difference

In fact
\[
                       z_v\ll(A/H)\exp(-c T)                          \tag{10}
\]
for some absolute \(c>0\).
When \(S\ge L\log(2H)\), (4) gives this by increasing the fixed \(L\) if necessary and using (7).
Otherwise \(T\ll\log(2H)\) by (7).
The reasoning of the first part of [the parameter comparison](#comparison) applies uniformly in this range, giving the same sign at \(q\) and (8).
For positive sign, \(d_{\max}\le T/H\) by (2).
Insert this in (4), use (7) and absorb \(T\) into the exponential.

For the negative sign use (8) and the [first coefficient estimate (13) of C999 v4](Yin_C_G0999_v4.md#conclusion).
The two values \(d_i\) are
\[
                  2-\frac{N y_q}{N-1}\big(T_i+O(T_i^2/H)\big).
\]
Thus
\[
                  z_v\ll A T^2/H^2 .                                \tag{11}
\]
The geometric mean of (11) and \(z_v\ll A e^{-c_0 S}\) proves (10) also in this case.
The norm of \(Z\) and (10) imply \(A\gg H\).
Since \(A\ll H\), they also imply
\[
                    \mathbb E_v (T+\log^- z_v)\ll1,                 \tag{12}
\]
using \(\mathbb E_v\log z_v\ge0\), (10) and the uniform upper bound for \(\log^+ z_v\).

<a id="norms"></a>
## Small parameters and the local affine coefficients

For \(i=1,2\), \(|v(a_i)|=A d_i\).
In the range \(S\ge L\log(2H)\), \(\log^+|v(a_i)|\le\log(2A)\ll1+S\), and \(\log^- T_i=0\) eventually there.
For \(S<L\log(2H)\) and positive sign at \(q\), \(|v(a_i)|\ll T_i\) by (2).
For the negative sign in this latter range, (11) gives
\[
              z_v\ll T^2/H\ll\log^2(2H)/H\le H^{-1/2}
\]
for large \(H\), increasing the threshold to absorb the absolute constants.
Consequently \(\log^+|v(a_i)|\ll1+\log^- z_v\) there.
Also \(T-S=O(T^2/H)\) implies \(S\ge T/2\), so (11) gives \(\log^- T_i\ll 1+\log^- z_v\).

We have shown \(\mathbb E_v\log^+|v(a_i)|\ll1\) by (12).
The nonzero algebraic integer \(a_i\) has \(\mathbb E_v\log|v(a_i)|\ge0\), whence \(\mathbb E_v\log^-|v(a_i)|\ll1\).
This also bounds \(\mathbb E_v\log^- T_i\), using \(|v(a_i)|\ll T_i\) in the outstanding positive sign case.
Finally \(\lambda_v\) is the smaller \(|v(a_i)|\) divided by the larger, and \(1-\lambda_v\) is \(z_v\) divided by the larger.
This proves all parts of (1).

The [product formula](Yin_C_G0904_v279.md#statement) here enters only through ordinary norms over the field of the outputs.
No common realization by conjugating a fixed kernel is assumed.
The conclusion controls averages of logarithms of the small parameters and the first moments of the \(T_i\).
The positive lower bounds for the individual parameters in the rational argument need not hold separately at each embedding by this proof.

## Assessment history

### Decision average-over-embeddings

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:44 |
| status | proved |
| reason | I adopt (1) and the assertions on occupied positions after R2858. I checked how sampling the pairs gives the lower bound on the loss, why the even coefficient is needed, and how the product formula acts on fixed nonzero elements despite the local reordering. The resulting bounds on separation hold on average and leave the pole question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v7](#statement) | Necessary estimates on the input, the first differences, the parameters and the local affine coefficients at unrestricted field degrees. |
| argument | [Sampling](#kernel) | Comparison with independent sampling and uniform loss. |
| argument | [Integral constraints](#inputs) | Early and late occupied positions and nonvanishing. |
| argument | [Preliminary bounds](#before) | Size of the first coefficient and the two changes at every embedding. |
| argument | [Two parameters](#comparison) | The relation at a nearby even position and separation of the two kernels. |
| argument | [Uniform decay](#decay) | The late coefficient forces an exponentially small first difference for large spread. |
| argument | [Average bounds](#norms) | The product formula for the three differences independent of their local ordering. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#first) | The normalized coefficient estimates for one kernel. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#small) | The small spread expansion and difference estimates. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#large) | The comparison at an even position in the remaining parameter range. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#input) | Occupied positions for the given integral polynomial. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#square) | The squared root calculation. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#adjacent) | Sharper comparison for adjacent positions. |
| dependency | [C999 v4](Yin_C_G0999_v4.md#conclusion) | The final first coefficient estimate before averaging. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#occupancy) | Newton induction for the initial positions. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Initial coefficient control. |
| dependency | [C345 v958](Yin_C_G0345_v958.md#statement) | Part (1) applied to root lists with powers. |
| dependency | [C345 v337](Yin_C_G0345_v337.md#statement) | Part (2) excluding the missing end interval. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | The product formula with the full embedding average. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Composition convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| review | [R2858](../audits/reviews/Yin_R_G2858_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-average-over-embeddings)
