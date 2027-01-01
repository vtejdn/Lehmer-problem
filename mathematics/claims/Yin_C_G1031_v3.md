---
author: Yin
---

# A uniform difference for narrow power intervals under one rational comparison

<a id="origin"></a>
## The cost of the sign change at a midpoint

On 1 January 2027 UTC I developed this comparison for Sheng Yin in the [test of the arithmetic tensor input](../strategies/Yin_S_G0094.md#mean), under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [simultaneous pivot estimate](Yin_C_G1031_v2.md#statement) bounds the contact lost at overlapping frequencies even for signed powers.
In its comparison using components the explicit lower bound can approach zero when a single component carries all the mass and the intervals are very narrow.
Here I use two different signed tests on the same intervals.
The first bounds the contribution from a large mass of mismatched contacts.
In the second I remove a central subinterval around each sign change.
Its effect on exact contacts is just the change of mass.
The saving at the sign change is larger than linear in the removed fraction.

<a id="statement"></a>
## A lower bound independent of the widths and the components

Use the [data and definitions of C1031 v2](Yin_C_G1031_v2.md#data) on a sequence of [shrinking strict records](Yin_C_G0933_v35.md#records).
Use the same natural logarithms and total logarithmic Mahler measure including the leading coefficient and multiplicities, with the [circle normalization](../audits/literature/Den09/Yin_U001.md#mahler-measure) and [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
In particular the unit \(\alpha\) of degree \(d\) has [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h=\mu/d\), with \(\mu>0\) the total measure of its minimal polynomial.

Take pairwise disjoint intervals \(I_n=nI\) for \(n\) in a nonempty finite set \(\mathcal N\) of positive integers, \(N=\max\mathcal N\), \(I=[u_0,u_1)\), \(0<u_0<u_1\) and \(T=u_1/u_0\).
Use their indicator \(a\), order one, marks \(P_n=[1:\epsilon_n\alpha^{\tau_n n}]\) with both signs independently in \(\{1,-1\}\), zero finite weights and identity metric.
The difference \(\mathcal D\) is as in (1) of C1031 v2.
In the coordinate \(s=1/z\) the measure \(dR(z)=dz/z^2\) becomes ordinary length.
Write \(J_n\) for the corresponding interval, \(R'_n=|J_n|\), \(R=\sum_n R'_n\) and put
\[
 b=\tfrac12\log 2,\qquad
 A=\sum_n R'_n(h_{I_2}(P_n)-b)\ge0 .
\]
Use the nonnegative [error \(\mathcal E\) of C1031 v2, (2)](Yin_C_G1031_v2.md#statement), bounded by \((15Z^{1/3}+Z)R\), \(Z=T(T+1)Nh\).
Let \(M\) be the mass of mismatched contacts,
\[
 M=\sum_{q=p^j,\ j\ge1}(\log p)
       \sum_{m,n\in\mathcal N,\ m\ne qn} R(I_m\cap qI_n),
\]
with \(p\) prime.
Write \(E=C^0(a)-M\) for the exact contact, using
\[
              C^0(f)=\sum_{q=p^j,\ j\ge1}(\log p)
                              \int f(z)f(z/q)\,dR(z).
\]
For \(f\) supported on the original union the same division into exact and mismatched terms applies.

Assume only the [rational comparison of C1031 v2](Yin_C_G1031_v2.md#data), for two coordinate marks with equal total mass, zero weights, identity metric and order one where present.
It uses the printed reflection signs of [OpenAI, Absolute spectral height inequalities on the projective line, 14 December 2026, Theorem 2.1, p. 9](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1).
The [unverified global proof in Parts II through IV](../audits/literature/Ope26w/Yin_U001.md#audit-scope) remains outside our verification.
We do not apply the global assertion to the algebraic powers being tested.

There is an absolute constant \(c>0\) such that for every sufficiently late record and all these data
\[
           \boxed{\quad \mathcal D+\mathcal E
                    \ \ge\ A+c(R+M).\quad}                            \tag{1}
\]
In particular, for \(Z\to0\) the difference is at least \(c(R+M)/2\) eventually.
This covers bounded \(T\) and \(Nh\to0\), including \(T\downarrow1\) with any number or size of components.
The error term matters for large frequencies.

<a id="forms"></a>
## The local loss and the two rational signs

Put
\[
           X=2(\mathcal D+\mathcal E-A),\qquad
           B_*=\sum_{p\ \mathrm{prime}}\frac{\log p}{(p-1)^2}<\infty .
\]
The series is bounded by the convergent sum over integers at least two by comparison with \(n^{-3/2}\) on its tail.
Use the [local comparison (2) of C1031 v2](Yin_C_G1031_v2.md#statement).
At each prime \(p\) and \(1\le u<p\) list the active slots \(s_1<\cdots<s_r\) with \(p^{s_i}u\in I_{n_i}\).
The weight for a pair \(j<i\) at this \(u\) is \(t_i=p^{-s_i}\log p\).
An exact pair is one with \(n_i p^{-s_i}=n_j p^{-s_j}\).
For auxiliary signs constant on each of these equality classes, let \(W\) be the integral with \(dR(u)\) of the weights of opposite pairs, summed over primes.
All choices below are piecewise constant on finite partitions at each prime.
By [the comparison of the simultaneous readings](Yin_C_G1031_v2.md#count) with [its integrated error](Yin_C_G1031_v2.md#errors), the loss \(\mathcal L\) in (1) of that version satisfies \(\mathcal L\ge W-\mathcal E\).
Hence
\[
       X\ge R\log 2+C_P(a)+D_+(a)-E-M+2W.                             \tag{2}
\]
Here the eventual record conditions give distinct power marks and positive reflection sign on the whole square, as verified in [C1031 v1](Yin_C_G1031_v1.md#marks).
In particular \(D_+(a)\ge0\), and the [diagonal estimate of C1031 v2](Yin_C_G1031_v2.md#balance) gives \(D_+(a)\ge R/12\) for \(T\ge2\).

For a step function \(f\) with values in \(\{0,\pm1\}\) and \(\int f\,dR=0\) the [first rational comparison (9) of C1031 v1](Yin_C_G1031_v1.md#signs) gives
\[
                          C^0(f)\le C(f)-D_+(f)\le C(f).              \tag{3}
\]
Indeed the positive and negative supports carry the two rational marks, both of height zero.
The reflection form is nonnegative by the integral of squares for \(1/(s+t)\).
We write the same symbols for functions in the reciprocal variable when using \(ds\).
For a reciprocal interval \(J\) of length \(L\) put
\[
       C_J(1)=\tfrac12\int_J(1+\log s-\log L-\Gamma_0)\,ds,
                            \qquad \Gamma_0=\gamma_{\rm Euler}+\log(2\pi).
\]
Use the [interval formula and subdivision identity of C1031 v1](Yin_C_G1031_v1.md#interval).
The form \(C(f)\) is the sum of \(C_J(1)\) over the constant nonzero pieces plus the terms for unordered pairs of different pieces \(J,K\)
\[
                 -\tfrac12\int_{J\times K}\frac{f(s)f(t)}{|s-t|}\,ds\,dt.
\]
The form \(C_P(a)\) uses \(C_{J_n}(1)\) on each whole interval and the positive cross terms \(\tfrac12\int_{J_m\times J_n}|s-t|^{-1}\,ds\,dt\) for \(m<n\).
All pair integrals are finite also for intervals touching at an endpoint.

<a id="first"></a>
## A sign choice starting at the first occupied slot

At a given \(p,u\) put the sign \(+1\) on the class of the first active slot and \(-1\) on every other class.
Every mismatched pair involving the first slot contributes to \(W\).
All pairs omitting that slot have total weight bounded by
\[
        \sum_{i=3}^r(i-2)t_i
          \le p^{-s_1}\log p\sum_{j\ge2}(j-1)p^{-j}
          =p^{-s_1}\frac{\log p}{(p-1)^2}.
\]
An empty list contributes zero.
The integral of \(p^{-s_1}\) on nonempty lists is at most \(R\).
Indeed \(z=p^{s_1}u\) lies in the support and determines \(s_1,u\) uniquely, with \(p^{-s_1}dR(u)=dR(z)\).
It follows that \(W\ge M-B_* R\).
Thus (2) gives
\[
              X\ge C_P(a)-E+M+(\log 2-2B_*)R+D_+(a).                \tag{4}
\]

<a id="half"></a>
## A comparison on the central halves

In each \(J_n\) use the central half of the interval and put \(g=+1,-1\) on its two equal halves in increasing order, with zero elsewhere.
Its mean is zero.
An exact contact contributes half its unweighted mass to the signed contact, since the mark coordinates in their respective intervals agree after scaling.
For any mismatched overlap the contribution is bounded below by minus one third of its unweighted mass.

To prove the latter assertion compare \(J_m\) with \(J_n/q\) in the reciprocal variable.
They are distinct positive scalar multiples of the same interval.
Their left endpoints and right endpoints therefore occur in the same order, so neither contains the other.
Write \(D\) for the distance between their centers and \(L\) for half the sum of their lengths.
The overlap length is \((L-D)_+\).
Within their central halves opposite signs can occur only between the centers.
The length on which this happens is at most
\[
                       \min\{D,(L/2-D)_+\}\le (L-D)_+/3.
\]
For \(D\le L/4\) use the first term and for \(D\ge L/4\) the second.
Integrating gives \(C^0(g)\ge E/2-M/3\).

For an interval of length \(l\) the increase of the internal form on splitting into opposite signs at its midpoint is \(l\log 2\).
This is the integral of \(1/(s+t)\) over \([0,l/2]^2\) by subdivision.
The average of \(\log s\) over the central half of a positive interval \([a_0,b_0]\) exceeds its full average by at most one.
Indeed the former is at most \(\log b_0\) and the latter at least the average \(\log b_0-1\) on \([0,b_0]\).
Applying the internal formula with half the length thus costs at most an additional \(\tfrac12(1+\log2)\) per unit of retained length before the sign split.

For two distinct intervals the integral of \(|s-t|^{-1}\) over the central halves is at most one quarter of the original integral.
To see this take independent uniform points in both intervals and contract their deviations from the centers by a factor of two.
The signed distance, ordered to be positive, is averaged with its positive mean.
Convexity of the reciprocal and Jensen's inequality show that its mean reciprocal cannot increase.
The area has been divided by four.
Consequently
\[
                E-\tfrac23 M\le 2C(g)
                   \le C_P(a)+\big(\tfrac12+\tfrac32\log 2\big)R .
\]
Here (3) was used on \(g\), and each cross term was bounded above by its absolute unsigned integral with the same coefficient.
Insert this into (4) and use \(\log2<1\) to obtain
\[
                   X\ge M/3-(1+2B_*)R+D_+(a).                         \tag{5}
\]

<a id="deletion"></a>
## Removing a central interval from a full sign split

Let \(f\) take the signs \(+1,-1\) on the successive halves of every \(J_n\) and be zero elsewhere.
Its signs on the slots obey the required equality on each exact class.
Use those signs in (2), where \(E+M-2W=C^0(f)\).
We have
\[
             X\ge R\log2+C_P(a)+D_+(a)-C^0(f).                        \tag{6}
\]
By subdivision \(C(f)\le C_P(a)+R\log2\), using the midpoint cost and the positive cross terms of \(C_P(a)\).
Thus (3) and (6) give \(X\ge D_+(a)\), sufficient for a uniform multiple of \(R\) if \(T\ge2\).

Now take \(1<T\le2\) and \(0<\eta\le1/100\).
On every \(J_n\) replace \(f\) by zero on the central subinterval of relative length \(\eta\), leaving all other signs intact.
Write \(f_\eta\) for the resulting function, still of mean zero.
We have
\[
                C^0(f)\le\frac{C^0(f_\eta)}{1-\eta}+8\eta M.          \tag{7}
\]
For an exact contact the normalized terms coincide.
For any mismatched overlap compare again the two scaled intervals \(J_m,J_n/q\).
If the overlap meets the central deleted portion of one, it reaches an endpoint of that interval since there is no containment.
Its length is then at least \((1-\eta)/2\) times the length of that interval.
Thus the overlap lost to the deletions on either side is at most \(4\eta/(1-\eta)\) times its original length.
The absolute change of the normalized signed integral is bounded by the original length times
\(\eta/(1-\eta)+4\eta/(1-\eta)^2\le8\eta\).
This gives (7).

<a id="saving"></a>
## Internal cost and interaction between different intervals

We claim that
\[
       \frac{C(f_\eta)}{1-\eta}\le C_P(a)+
           \big(\log2-\tfrac{\eta}{2}\log(1/\eta)+2\eta\big)R .
                                                                          \tag{8}
\]
On a single reciprocal interval \(J\) of length \(L\) the average of \(\log s\) over the remaining two pieces is at most its average on \(J\).
Indeed the sum of the logarithms at equal distances on either side of the midpoint decreases as that distance increases.
Each piece now has length \((1-\eta)L/2\).
The positive integral between them, before its factor \(1/2\), is \(L I_\eta\), where
\[
 I_\eta=\int_0^{(1-\eta)/2}\int_0^{(1-\eta)/2}
          \frac{ds\,dt}{\eta+s+t}
       =\eta\log\eta-(1+\eta)\log((1+\eta)/2).
\]
The normalized internal form minus \(C_J(1)\), divided by \(L\), is therefore at most
\[
 \frac12\left(\log2-\log(1-\eta)+\frac{I_\eta}{1-\eta}\right)
                 \le\log2-\frac{\eta}{2}\log(1/\eta)+2\eta .
\]
For the last bound use \(-\log(1-\eta)\le\eta/(1-\eta)\),
\(\log(1+\eta)\ge0\), \(\log2<1\) and \(\eta\le1/100\).

It remains to compare the normalized cross terms.
Write \(L,L'\) for the lengths of two different reciprocal intervals, \(D\) for their center distance and \(K\) for the integral of the positive kernel over the full pair.
We have
\[
                   D\ge (L+L')/2,\qquad K\le 8LL'/D.                 \tag{9}
\]
For \(D\ge L+L'\) the kernel is at most \(2/D\).
Otherwise both intervals have length divided by center equal to \(2(T-1)/(T+1)\le2/3\).
Hence \(D\) is less than two thirds of the sum of the centers.
The ratio of the larger center to the smaller is then less than five and so is the length ratio.
Moving the nearer endpoints together only increases the integral and gives
\[
     K\le (L+L')\log(L+L')-L\log L-L'\log L'\le (L+L')\log2 .
\]
The last inequality follows by maximizing the binary entropy at equal lengths.
Now \((L+L')^2/(LL')<8\) in this range, proving (9).

The kernel on the full pair is at least \(1/(2D)\).
The retained pieces of the same sign have combined pair area \((1-\eta)^2LL'/2\).
Their unsigned integral is at least \((1-\eta)^2K/32\) by (9).
In the signed cross term these pieces have the negative sign, while the deleted areas contribute zero.
Thus the signed cross term before division by \(1-\eta\) is at most
\[
                  \tfrac12 K\big(1-(1-\eta)^2/16\big)
                                   \le \tfrac12(1-\eta)K .
\]
This covers touching intervals as well.
After normalization each such term is at most the corresponding term of \(C_P(a)\), proving (8).

<a id="conclusion"></a>
## Combining the two tests

Apply (3) to \(f_\eta\) and insert (7)–(8) into (6).
For \(1<T\le2\) this gives
\[
             X\ge \big(\tfrac{\eta}{2}\log(1/\eta)-2\eta\big)R
                             -8\eta M+D_+(a).                         \tag{10}
\]
Choose \(\eta=\exp(-200(1+B_*))\).
Add \(30\eta\) times (5) to (10).
The coefficient of \(M\) is \(2\eta\), and the coefficient of \(R\) is at least
\[
                   \eta\big(100(1+B_*)-2-30(1+2B_*)\big)>2\eta .
\]
For \(T\ge2\) add \(30\eta\) times (5) instead to \(X\ge D_+(a)\ge R/12\).
Here \(1/12-30\eta(1+2B_*)\ge2\eta\), since \(B_*\ge0\) and \((32+60x)e^{-200(1+x)}\) decreases for \(x\ge0\).
Thus in both ranges \((1+30\eta)X\ge2\eta(R+M)\).
This proves (1) with \(c=\eta/(1+30\eta)\).

The inequality leaves open higher orders, shifted flags, other metrics and data with large arithmetic error.
It gives no construction contradicting the spectral comparison and no gap for the unrestricted total measure.

## Assessment history

### Decision uniform-sign-comparison

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:04 |
| status | proved |
| reason | I accept (1) after R3361 and R3364 under the stated rational comparison. A sign choice at the first occupied slot controls all but a summable family of pairs. For the test on the middle halves, opposite contacts in a mismatch have at most a third of its original length. Removing a short interval at each sign change in the other test preserves normalized exact contacts. The saving from that change dominates the cost of the missing overlaps when the two inequalities are combined. This gives a positive uniform multiple of the mass plus the mismatch when the stated arithmetic error is small. The global proof of Ope26w remains unverified. Higher orders, other metrics and general shifts are outside this conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1031 v3](#statement) | Conditional uniform lower bound for the difference plus its arithmetic error over all widths, including shrinking intervals in one component. |
| argument | [Two forms](#forms) | Signs and normalization. |
| argument | [First slot](#first) | Cost of the omitted pairs. |
| argument | [Central halves](#half) | Loss on a mismatched contact. |
| argument | [Removing a midpoint](#deletion) | Normalized exact and mismatched contacts. |
| argument | [Interval cost](#saving) | Interaction within and between intervals. |
| argument | [Combination](#conclusion) | An absolute positive constant. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | Local definitions and global comparison at the indicated conditional scope. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Uninspected parts of the global proof. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#marks) | Stability and reflection signs. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#signs) | Signed rational comparison. |
| dependency | [C1031 v2](Yin_C_G1031_v2.md#statement) | Simultaneous pivot estimate and error. |
| dependency | [C1031 v2](Yin_C_G1031_v2.md#data) | Definitions and rational hypothesis. |
| dependency | [C1031 v2](Yin_C_G1031_v2.md#count) | Local comparison. |
| dependency | [C1031 v2](Yin_C_G1031_v2.md#errors) | Place-weighted error. |
| dependency | [C1031 v2](Yin_C_G1031_v2.md#balance) | Diagonal bound. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#interval) | Subdivision and sign change. |
| review | [R3361](../audits/reviews/Yin_R_G3361_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3364](../audits/reviews/Yin_R_G3364_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-sign-comparison)
