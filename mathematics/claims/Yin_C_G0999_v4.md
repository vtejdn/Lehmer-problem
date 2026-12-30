---
author: Yin
---

# Uniform restrictions from the first occupied coefficient and a later even coefficient

<a id="origin"></a>
## When the first index grows

On 30 December 2026 UTC I studied the [kernel construction](../strategies/Yin_S_G0004.md#next-discriminating-step-and-resumption-conditions) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The comparison at [one fixed even index](Yin_C_G0999_v1.md#index) leaves open what can happen when the early coefficients vanish.
One research delegate proposed using the [decay of the multiplier at a late index](Yin_C_G0999_v2.md#indices).
Another proposed orienting each kernel by the sign of its linear coefficient and testing the ratio of two changes from the identity.
I use both ideas, with the first index allowed to grow arbitrarily.
The first index and its double need not both be occupied.
Squaring the roots of the input forces some even index in the required interval.
The estimates below retain the difference of the two indices, including when that difference is one.

<a id="statement"></a>
## Two real reciprocal kernels giving distinct integral outputs

Use [the composition of C917 v193, (2)](Yin_C_G0917_v193.md#operators) and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and multiplicities,
\[
                 m\left(b\prod_\gamma(X-\gamma)\right)
                        =\log|b|+\sum_\gamma\log\max(1,|\gamma|)
                         \quad (b\ne0).
\]
Let \(R=\sum_{l=0}^N r_l X^l\) be monic reciprocal in \(\mathbb Z[X]\) with \(r_0=1,\ N=2n\) and \(0<m(R)\le1/2\).
A kernel \(K\) is real, monic and reciprocal of degree \(N\) with all roots on the unit circle.
For two kernels form
\[
  \beta_l(K)=\binom Nl^{-1}[X^l]K,\qquad
  B_i=R\star_N K_i=\sum_{l=0}^N r_l\beta_l(K_i) X^l\quad(i=1,2).
\]
Assume the three polynomials \(R,B_1,B_2\) are pairwise distinct, span a two-dimensional vector space over \(\mathbb C\), and both \(B_i\) are integral.
Assume there is at least one even \(l\) with \(0<l<N,\ r_l\ne0\).
The quantities
\[
             q=\min\{l>0:r_l\ne0\},\qquad H=N/q,\qquad
             T_i=N-|[X]K_i|
\]
will be used for every such input.

Suppose along a sequence
\[
 \begin{gathered}
   R=P C,\qquad P\text{ monic irreducible reciprocal in }\mathbb Z[X],
   \qquad P(0)=1,\qquad \mu=m(P)\to0^+,\\
   C\text{ a monic reciprocal cyclotomic product}.
 \end{gathered}                                                       \tag{1}
\]
Allow any repetitions and the empty product.
There is no bound on \(N/\deg P\).
Then \(H\to\infty\), and eventually there is an even \(j\) with \(q<j\le2q\) and \(r_j\ne0\).
After possibly interchanging \(B_1,B_2\), for some \(0<\lambda<1\) one has
\[
 \boxed{\begin{gathered}
              B_1=(1-\lambda)R+\lambda B_2,\qquad |r_q|\asymp H,\\
              T_1\asymp T_2\asymp1,\qquad
              \lambda\gg1,\quad 1-\lambda\gg1,\qquad
              \beta_q(K_i)>0\quad(i=1,2).
 \end{gathered}}                                                     \tag{2}
\]
In particular, when \(q\) is odd both linear coefficients of the kernels are positive.
All constants are absolute.
These are necessary conditions, with no assertion that a root of \(P\) survives division by the common polynomial.

<a id="input"></a>
## The effective degree and an occupied index far from the ends

First \(q\le N/2\) by reciprocity and the existence of an occupied strict interior index.
We show \(H\to\infty\) in (1) without using any kernel hypotheses.
Take \(X=R,\ Y=1\) in [C933 v192, the two polynomials](Yin_C_G0933_v192.md#pair), with the degree bound \(n\) there equal to \(N\) here.
In [the Taylor estimate (9) and the recovery inequality (12)](Yin_C_G0933_v192.md#taylor) take both auxiliary polynomials equal to one, Taylor cutoff \(q\), and the free parameter in (12) equal to one.
The resultant is one, \(W=\mu\), the Taylor polynomial and its energy vanish and the sum of depths of distinct zeros in the disk is at most \(\mu\) by the unit constant.
Thus (9) bounds the sum \(S\) of the two minimized costs by \(O(1+H)\), and (12) gives
\[
                       \int|\log|R||\ll 1+H .
\]
Use [C147 v304, (2)](Yin_C_G0147_v304.md#models) for \(1/R\) with the identity change of rows.
The denominator has measure \(\mu\) and its simple nontorsion pole polynomial is \(P\), since all roots of \(C\) are torsion.
The joint height is at most this integral, so \(\mu\to0\) implies \(H\to\infty\).

The coefficient of any strict interior index of a kernel divided by the binomial coefficient is the average of all products of that many members of a list of \(N\) unimodular numbers.
Equality in modulus with one forces every number in the list to be identical, by comparing two subsets differing in just one member.
By reality the kernel then equals \((1\pm X)^N\).
No kernel in the hypotheses can equal \((1+X)^N\).
If one equals \((1-X)^N\), at the occupied even strict interior index both outputs must agree with the input since they lie on the same affine line with it.
Indeed any two of the three distinct polynomials are independent by their common constant one, and their relation is affine with real scalars by uniqueness and reality.
The other kernel must then be one of the same two choices, a contradiction.
Therefore
\[
                        |\beta_l(K_i)|<1\qquad(0<l<N).                \tag{3}
\]
At every occupied strict interior index the two multipliers are distinct, since equality would force equality also with the input at that index by the affine relation.
No such input coefficient has absolute value one, since (3) and integrality would then force both outputs to have coefficient zero there.

There is an absolute \(\epsilon>0\) with an occupied \(m\in[\epsilon N,N/2]\) eventually.
Otherwise use [C345 v337, (2)](Yin_C_G0345_v337.md#statement) with the gap parameter half the logarithm of the plastic number.
For the last occupied \(a\le N/2\) the support lies in the two end intervals of width \(a\), and \(a>0\) by assumption.
If \(a/N\) is below the threshold there, \(R=U(1\pm X^{N-a})\) where \(U\) is its truncation through \(a\).
This gives \(|r_a|=1\), just excluded.

<a id="first"></a>
## Integer spacing and a late coefficient

For a kernel \(K\), orient it by a sign \(\sigma\in\{1,-1\}\) so that \(\widetilde K(X)=K(\sigma X)\) has nonnegative linear coefficient.
Write \(T=N-[X]\widetilde K\), \(b_l=\beta_l(\widetilde K)\) and \(x=T/N\).
We have \(0\le x\le1\).
We will use
\[
       0\le 1-b_l\le l x,\qquad |b_l|\ll
                        \exp(-l(N-l)x/(2N))\qquad(0<l<N).           \tag{4}
\]
For the first bound group the factors \(1+\zeta X\) into conjugate pairs with real parts \(u_i\), pairing copies also for the real roots.
Then \(T=2\sum_i(1-u_i)\).
In a uniform \(l\)-subset of the factors, conditional on the number selected from each pair, the expected product of the selected \(\zeta\)'s is the product of the \(u_i\) over pairs represented once.
Its difference from one is at most the sum of \(1-u_i\) over these pairs by telescoping.
Each occurs with probability \(2l(N-l)/(N(N-1))\).
This gives \(1-b_l\le l(N-l)x/(N-1)\).

For the second bound put \(p=l/N,\ v=Np(1-p)\).
Coefficient extraction in \(\prod(1-p+p\zeta X)\) and \(1-y\le e^{-y}\) give
\[
      \binom Nl p^l(1-p)^{N-l}|b_l|
           \le\int_{-\pi}^{\pi} e^{-v(1-(1-x)\cos t)}
                                                    \frac{dt}{2\pi}.
\]
The binomial probability on the left is maximal by comparing adjacent terms.
It is \(\gg 1/\sqrt v\), since at least three quarters of the probability lies within \(2\sqrt v\) of the mean \(l\) by the variance bound with \(v\ge1/2\).
For \(x\le1/2\) use \(1-(1-x)\cos t\ge x+t^2/\pi^2\) on this interval of angles.
For \(x>1/2\) use \(\sqrt v\exp(-v x/2)\ll1\).
This proves (4).

Orient the two kernels separately and write \(b_{i,l}\) and \(\sigma_i\) for the corresponding data.
Use \(T_i>0\) by (3).
At \(q\) set
\[
          d_i=1-\sigma_i^q b_{i,q}=1-\beta_q(K_i),\qquad
          A=|r_q|.
\]
Interchange the outputs to have \(0<d_1<d_2\), so the affine coefficient is \(\lambda=d_1/d_2\).
At that same index integrality and (3) give
\[
                 d_1,\ d_2-d_1,\ 1-|b_{i,q}|\ \ge\ 1/A              \tag{5}
\]
for both \(i\).
Thus \(1-\lambda\ge1/(2A)\), and (4) gives \(T_i\ge H/A\).

Use [C345 v958, (1)](Yin_C_G0345_v958.md#statement) for \(R\).
This first estimate applies to monic complex polynomials, including repeated roots.
The normalized power sums before \(q\) vanish and the one at \(q\) is \(-q r_q/N\), by the logarithmic derivative and reciprocity.
The normalized reflected sum has modulus at most one.
Hence \(A\ll H\).
At the occupied \(m\in[\epsilon N,N/2]\), (4) and the affine relation imply
\[
              \frac1{2A}\le 1-\lambda
                      \le |\beta_m(K_1)|+\lambda|\beta_m(K_2)|
                      \ll e^{-c\min_i T_i}
\]
for some absolute \(c>0\).
Combining these estimates gives
\[
       T_i\gg1,\qquad \min_i T_i\ll\log(2H),\qquad
                \frac H{\log(2H)}\ll A\ll H.                         \tag{6}
\]

<a id="square"></a>
## Squaring the roots forces a nearby even index

Suppose no even index in \((q,2q]\) is occupied.
Take \(R^{[2]}(X^2)=R(X)R(-X)\).
This is a monic reciprocal polynomial \(R^{[2]}\) of degree \(N\) with the squares of all roots, and has measure \(2\mu\le1\).
Let \(t_s\) denote the normalized power sums of \(R\).
For \(q\le l<2q\), \(t_l=-l r_l/N\), as there are no products of two nonconstant terms in the logarithm through these orders.
At \(2q\) we get \(t_{2q}=q r_q^2/N\) since \(r_{2q}=0\).
The normalized power sums of \(R^{[2]}\) before \(q\) are the \(t_{2s}\) with \(1\le s<q\).
All vanish except possibly \(t_q\) when \(q\) is even, and \(|t_q|\ll1\) by (6).
Thus [C345 v958, (1)](Yin_C_G0345_v958.md#statement) at index \(q\) for \(R^{[2]}\) gives \(|t_{2q}|\ll1\).
This contradicts \(A^2/H\gg H/\log^2(2H)\to\infty\).
Fix an occupied even \(j\in(q,2q]\) from now on.

<a id="small"></a>
## A uniform expansion retaining the difference of the indices

Here are estimates for one oriented kernel, with \(T,b_l,x\) as in (4).
We work for large \(H\), so \(2q\le n\).
Put \(\theta=T/H=qx\).
Write
\[
      \widetilde K(X)=\prod_{a=1}^n((1+X)^2-t_a X),
              \qquad 0\le t_a\le4,\qquad \sum_a t_a=T .
\]
This follows by pairing the unit roots as in (4).
Write \(e_s\) for the elementary symmetric functions of the \(t_a\), with \(e_0=1\), and \((u)_s=u(u-1)\cdots(u-s+1)\), \((u)_0=1\).
For \(0\le l\le2q\), direct expansion gives
\[
  \begin{aligned}
    b_l&=\sum_{s=0}^{l}(-1)^s e_s
                      \frac{(l)_s(N-l)_s}{(N)_{2s}}\\
       &=\sum_{s=0}^{2q}(-1)^s e_s
            \frac{N^{2s}}{(N)_{2s}}
                   \prod_{a=0}^{s-1}(y_l-y_a),\qquad
                   y_l=\frac{l(N-l)}{N^2}.
  \end{aligned}                                                       \tag{7}
\]
Indeed \((l-a)(N-l-a)=N^2(y_l-y_a)\) and for \(s>l\) the last product vanishes.

Suppose \(\theta\to0\) and \(T>0\).
Define the polynomial \(\mathcal D(y)\) by subtracting the second sum in (7), with \(y_l\) replaced in the products by \(y\), from one and dividing by \(Ty N/(N-1)\), using the removable value at zero.
On \(0\le y\le y_{2q}\),
\[
 \begin{aligned}
   \mathcal D(y)&=1+O(T/H),\\
   \mathcal D'(y)&=-\frac{N^2}{2(N-2)(N-3)}
             \left(T-\frac{\sum_a t_a^2}{T}\right)+O(T^2/H).
 \end{aligned}                                                       \tag{8}
\]
In fact the term \(s=2\) after division is the displayed main derivative times \(y-y_1\).
For the rest use \(e_s\le T^s/s!\), \(N^{2s}/(N)_{2s}\le e^{2s}\) and \(|y-y_a|\le2/H\).
The factorial ratio follows from the geometric mean of the largest \(2s\) factors of \(N!\).
After differentiating, each \(s\ge3\) costs at most
\((s-1)e^{2s}T^{s-1}(2/H)^{s-2}/s!\), which sums to \(O(T^2/H)\).
The undifferentiated tail is \(O(T^2/H^2)\).
This proves (8).

For \(\varepsilon\in\{1,-1\}\) put
\[
             D_\varepsilon=\frac{1-b_j}{1-\varepsilon b_q}.
\]
The denominators are nonzero for the inputs to which we apply them.
For \(\theta\to0\) the two values satisfy
\[
  \begin{aligned}
    D_+&=\frac{y_j}{y_q}\left[
       1-(y_j-y_q)\left\{\frac{N^2}{2(N-2)(N-3)}
                       \left(T-\frac{\sum_a t_a^2}{T}\right)
                                       +O(T^2/H)\right\}\right],\\
    D_-&=\frac{N y_j}{2(N-1)}
                 \left(T+O(T^2/H)\right).
  \end{aligned}                                                       \tag{9}
\]
For \(D_+\) apply (8) to the divided difference of \(\mathcal D\) and divide by \(\mathcal D(y_q)=1+O(T/H)\).
For \(D_-\) use \(1+b_q=2+O(T/H)\).
In particular with \(\Delta=(j-q)/q>0\),
\[
                (D_+-1)/\Delta\longrightarrow1,\qquad
                D_-\longrightarrow0.                                \tag{10}
\]
Indeed \((y_j/y_q-1)/\Delta=(N-j-q)/(N-q)\to1\), and
\((y_j-y_q)T\ll\Delta T/H\).
The notation \(+\) and \(-\) here means the signs \(1,-1\) in the denominator of \(D_\varepsilon\).

<a id="large"></a>
## Separating the ratios when the second kernel has larger spread

If \(\theta\) stays bounded away from zero, neither choice of sign can give \(D_\varepsilon\to0\) or \((D_\varepsilon-1)/\Delta\to1\).
We prove this assertion for sequences with \(H\to\infty\) by examining subsequences.
Take a fixed sign, \(\Delta\to\Delta_0\in[0,1]\) and \(\theta\to\theta_0\in(0,\infty]\), passing further so that \(q\) is fixed or tends to infinity.

If \(q\) is fixed then \(j\) can be fixed and \(\theta_0\le q\).
For each fixed \(l\), \(b_l=(1-x)^l+o(1)\), since sampling \(l\) factors with replacement gives this product mean and the probability of any collision is \(O_l(1/N)\).
If \(q\to\infty\) and \(\theta_0<\infty\), we have, uniformly for \(q\le l\le2q\),
\[
                         b_l=e^{-l x}+o(1).                          \tag{11}
\]
For fixed \(s\), \(e_s=(T^s/s!)(1+o(1))\), since \(T\to\infty\) and \(\sum t_a^2\le4T\) in the repeated-index calculation of [C999 v1, (13)](Yin_C_G0999_v1.md#index).
The first sum of (7) therefore agrees termwise with the exponential series, as \(l\to\infty,\ l/N\to0\).
It is dominated in absolute value term by term by \((2e^2\theta)^s/s!\).
When \(\theta_0=\infty\), (4) shows \(b_q,b_j\to0\).

Thus in each case \(b_q\to w,\ b_j\to w^{1+\Delta_0}\) with \(0\le w<1\).
For \(\Delta_0>0\),
\[
        0<\frac{1-w^{1+\Delta_0}}{1-\varepsilon w}
                 \le\frac{1-w^{1+\Delta_0}}{1-w}<1+\Delta_0 .
\]
The strict inequality follows by integration of the derivative of \(t^{1+\Delta_0}\) from \(w\) to one.
This proves the assertion in this case.
For \(\Delta_0=0\) we still have a positive limiting ratio.
Here \(q\to\infty\), so its difference from one needs a finer comparison.

<a id="adjacent"></a>
### Consecutive coefficients

Let \(b_l^{(a)}\) be the normalized coefficients for the kernel of degree \(N-2\) after removing pair \(a\).
Using \(2Q-(1+X)Q'=t_a(1-X)\) for \(Q=(1+X)^2-t_a X\) and comparing coefficient \(l\) of \(N\widetilde K-(1+X)\widetilde K'\) gives
\[
 b_l-b_{l+1}
    =\frac{T}{N}\sum_a\frac{t_a}{T}
         \left(\frac{N-1-l}{N-1} b_l^{(a)}
                    -\frac l{N-1} b_{l-1}^{(a)}\right)
                     \qquad(q\le l<j).                              \tag{12}
\]
Indeed the dividing factor is \((N-l)\binom Nl=N\binom{N-1}l\).

If \(0<\theta_0<\infty\) and \(\Delta_0=0\), (11) applies uniformly to the lists with any one pair removed throughout this range.
Here \(T-t_a\to\infty\), \(l/q\to1\), and \(q(T-t_a)/(N-2)\to\theta_0\) uniformly.
Thus \(b_l^{(a)}=e^{-\theta_0}+o(1)\), and \(|b_{l-1}^{(a)}|\le1\) always.
After summing (12) we get
\[
        \frac{D_+-1}{\Delta}
              =\frac{b_q-b_j}{\Delta(1-b_q)}
              \longrightarrow\frac{\theta_0}{e^{\theta_0}-1}<1.
\]
For \(D_-\) the limit of \(D_-\) itself is \((1-w)/(1+w)<1\) since \(w=e^{-\theta_0}>0\).

Finally suppose \(\theta_0=\infty\) and \(\Delta_0=0\).
If \(x\ge1/2\), (4) gives \(|b_q|+|b_j|\ll e^{-c q}=o(\Delta)\) for an absolute \(c>0\), using \(\Delta\ge1/q\).
On indices where \(x<1/2\), the first normalized coefficient is at least \(1/2\).
In this case \(b_q\ge0\) for large \(N\).
Indeed the [induction on initial coefficients in C999 v1](Yin_C_G0999_v1.md#occupancy) applies to \(\widetilde K\) with \(c_0=1/2\), since its root power sums have modulus at most \(N\) and its first coefficient is positive.
It gives positivity through a fixed fraction of \(N\), which includes \(q=o(N)\).
The reduced lists have positive linear coefficient \(N-2-(T-t_a)\) for large \(N\), and their values of \((T-t_a)/(N-2)\) are at least \(x/2\), since \(T\to\infty\).
By (4) applied after removing any pair, the two multipliers on the right of (12) are \(O(e^{-c'\theta})\) for an absolute \(c'>0\), using \(l-1\ge q/2\) eventually.
Therefore
\[
           |b_q-b_j|\ll(j-q)x e^{-c'\theta}
                      =O(\Delta\theta e^{-c'\theta})=o(\Delta).
\]
It follows that \((D_+-1)/\Delta\to0\) and on this last subsequence \(D_-\le D_+\) since \(b_q\ge0\).
This completes the proof of the separation assertion for both signs.

<a id="conclusion"></a>
## Using the same ratio for both kernels

At \(q\) and at the even index \(j\) the affine relation implies
\[
       D_{\sigma_1^q}(K_1)=D_{\sigma_2^q}(K_2)
\]
where the ratio for each original kernel is computed with its oriented coefficients.
By (6) at least one of the two numbers \(T_i/H\) tends to zero after ordering by size.
The other one must also tend to zero.
Otherwise take a subsequence on which the larger stays bounded below and the ordering and signs are fixed.
The [two limits in (10)](#small) contradict [the separation assertion](#large).
Again by (10), the signs \(\sigma_i^q\) agree eventually.

Write \(T_*=\max_i T_i\).
In the positive sign case compare the first lines of (9), cancelling \(y_j/y_q\) and dividing by \(y_j-y_q>0\).
Since \(0\le \sum_a t_a^2/T\le4\) for either list, we obtain
\[
                   |T_1-T_2|\le4+O(T_*^2/H).
\]
In the negative sign case the second line gives \(|T_1-T_2|\ll T_*^2/H\).
Since \(T_*/H=o(1)\), both bounds and (6) first give \(T_*\ll\log(2H)\).
In particular \(T_*^2/H=o(1)\).
For either list (8) gives
\[
            1-b_{i,q}=\frac{N y_q}{N-1}
                           \big(T_i+O(T_i^2/H)\big),\qquad
                   \frac{N y_q}{N-1}\asymp 1/H.                      \tag{13}
\]
In the negative sign case this implies \(d_2-d_1=o(1/H)\), contradicting (5) and \(A\ll H\).
Thus the sign is positive and \(\beta_q(K_i)>0\) eventually.

We now have \(d_2\ll T_*/H,\ |T_1-T_2|\le4+o(1)\).
By (5) and the late coefficient bound,
\[
                 \frac c{T_*}\le 1-\lambda
                           \ll\exp(-c'\min_i T_i)
\]
with absolute positive constants.
This bounds \(T_*\) absolutely, using \(\min_i T_i\ge T_*-5\) eventually.
Together with (5), (6), (13) and \(\lambda=d_1/d_2\) this gives (2).

The existence of a strict interior even index was used in (3).
If all strict interior occupied indices are odd, the kernels \((1-X)^N\) and \((1+X^2)^n\) give the outputs \(R(-X)\) and \(1+X^N\), whose relation with \(R\) is automatic.
The present proof gives no restriction on the existence of such a padding.
The estimates in (2) also leave open how many indices are occupied and what happens to the joint height when their proportion tends to zero.

## Assessment history

### Decision any-first-index

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:22 |
| status | proved |
| reason | I adopt (1) through (13) and the limiting qualifications after R2853. I verified the spacing after squaring the roots, the comparison when the index difference is one and both orientations. I reproduced the digest from R2165 by omitting exactly the sentence recorded in C345 v958 about retaining the minimal polynomial assumption in the later applications. That clarification leaves its inequality (1) for general monic polynomials unchanged. The new estimate requires a strict interior even index and does not assume survival of a nontorsion root. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v4](#statement) | Necessary orientation, separation and size estimates for two integral outputs, with an arbitrarily growing first occupied index. |
| argument | [Degree and support](#input) | First gap and existence of a later occupied position away from the endpoints. |
| argument | [Integer spacing](#first) | Exponential estimate for each multiplier and lower bound on the first input coefficient. |
| argument | [Root squaring](#square) | Forcing an occupied even index just after the first. |
| argument | [Small parameters](#small) | Uniform ratio expansion including consecutive positions. |
| argument | [Larger parameters](#large) | Limits on all subsequences of the two indices. |
| argument | [Adjacent positions](#adjacent) | Exact difference from deletion of a conjugate pair and estimates at large spread. |
| argument | [Common ratio](#conclusion) | Separation and the sign at the first occupied index. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Coefficient composition. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Measure convention. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#pair) | Common degree bound, constants and displacement cost. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#taylor) | Equations (9) and (12) with Taylor polynomial zero. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Pole estimate with numerator one. |
| dependency | [C345 v337](Yin_C_G0345_v337.md#statement) | Two-end support threshold. |
| dependency | [C345 v958](Yin_C_G0345_v958.md#statement) | First power sum inequality for monic complex polynomials. |
| dependency | [C345 v958](Yin_C_G0345_v958.md#comparison) | Blaschke calculation for arbitrary lists with multiplicities. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#index) | Repeated-index estimate. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#occupancy) | Initial coefficient induction. |
| support | [C999 v2](Yin_C_G0999_v2.md#indices) | Coefficient decay estimate rederived here. |
| support | [R2165](../audits/reviews/Yin_R_G2165_v1.md#finding) | Historical review of C345 v958 at the stated scope. |
| review | [R2853](../audits/reviews/Yin_R_G2853_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-any-first-index)
