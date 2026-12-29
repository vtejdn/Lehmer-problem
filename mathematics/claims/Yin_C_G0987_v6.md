---
author: Yin
---

# Common targets of three colors in two sparse return equations

The [two-equation estimate at fixed length](Yin_C_G0987_v5.md#statement) allows a contribution of order \(\exp(o(a))\) at length \(k\sim a=n\mu\) and intensity \(2\mu\).
When the extra multiplier takes three distinct values, the two equations determine all three color sums from one of them.
Any collection giving this exponential rate has a part of the same rate on which the common target ranges over \(\exp(a/2+o(a))\) values with nearly maximal additive energy on the logarithmic scale.
For each color these targets also force a large set of points on the torus where the mean cosine is close to \(1/2\).

On 29 December 2026 UTC I developed this deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested the [common target in S63](../strategies/Yin_S_G0063.md#localization) for shifts by zero, one and two.
The [signing cutoff in v5](Yin_C_G0987_v5.md#signs) already excludes a large contribution from prescribed small supports.
Here the restrictions on the words may be arbitrary.

<a id="statement"></a>
## The size and weights of the target set

Use the [shrinking strict records of v1](Yin_C_G0987_v1.md#records) with root \(\alpha\), degree \(d\), total logarithmic Mahler measure \(\mu\to0\), \(I=\{0,\ldots,n-1\}\), \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).
Identify \(O=\mathbb Z[\alpha]\) with \(\mathbb Z^d\) using the ascending power basis and put \(v_j=\alpha^j\).
All logarithms are natural.
With Haar probability \(dx\) on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\), write
\[
 G(x)=\sum_{j\in I}\cos(2\pi v_j^{\mathsf T}x),\qquad
 Z(\mu)=\int e^{\mu G(x)}\,dx=\exp(o(a)).
\]
The last equality is the critical pressure bound of v1.

Take three distinct \(u_0,u_1,u_2\in O\), allowed to vary with the record, and fixed probabilities \(1/4<\pi_i<1/2\) summing to one.
Write \(\gamma_i=2\pi_i\).
An ordered word of length \(k\sim a\) has labels \(j_r\in I\), signs \(s_r=\pm1\) and colors \(b_r\in\{0,1,2\}\).
Occurrences are distinguishable, including at a repeated label.
Give it the [weight of v5](Yin_C_G0987_v5.md#statement) at \(2\mu\) times the probability of its coloring,
\[
                    \frac{\mu^k}{k!}\prod_{r=1}^k\pi_{b_r}.
\]
Let \(\ell_i\) and \(t_i=\sum_{r:b_r=i}s_r v_{j_r}\) denote the length and sum of color \(i\).
Work with words satisfying \(\sum_i t_i=\sum_i u_i t_i=0\).
Solving these equations in \(\mathbb Q(\alpha)\) gives
\[
       t_i=c_i t,\qquad t=t_2,\qquad
       (c_0,c_1,c_2)=
          \left(\frac{u_2-u_1}{u_1-u_0},\frac{u_0-u_2}{u_1-u_0},1\right).
                                                                    \tag{1}
\]
All \(c_i\) are nonzero.
For \((u_0,u_1,u_2)=(1,\alpha,\alpha^2)\) they are \((\alpha,-(1+\alpha),1)\).

Let \(\mathcal W\) be any collection of these words at the given length with total weight at least \(\exp(-o(a))\).
For a length triple \(\ell\) and a target \(t\), let \(R_\ell(t)\) be its weight in \(\mathcal W\), summed over the words with those data.
For \(y\in O\) define the unrestricted weights of one color by
\[
 \begin{aligned}
 A_{i,l}(y)&=\frac{(\mu\pi_i)^l}{l!}
       \#\left\{(j_r,s_r)_{r=1}^l:\ j_r\in I,\ s_r=\pm1,\quad
                           \sum_r s_r v_{j_r}=y\right\},\\
 A_i(y)&=\sum_{l\ge0} A_{i,l}(y).
 \end{aligned}
\]
The empty sum is zero.
Use zero weights for \(y\notin O\).

**Conclusion.**
One can choose a length triple \(\ell\) with sum \(k\) and a finite set \(B\subset O\) with all \(c_iB\subset O\) such that
\[
 \begin{aligned}
       \ell_i&=\pi_i a+o(a), \qquad \log|B|=a/2+o(a),\\
       \log R_\ell(t)&=-a/2+o(a),\\
       \log A_{i,\ell_i}(c_i t)&=-(1-\gamma_i)a/2+o(a),\\
       \log A_i(c_i t)&=-(1-\gamma_i)a/2+o(a).
 \end{aligned}                                                       \tag{2}
\]
The errors are uniform in \(t\in B\) and the three colors.
Thus \(\sum_{t\in B}R_\ell(t)=\exp(o(a))\).
For uniform colors each single-color weight has logarithm \(-a/6+o(a)\).

For **every** sequence \(B'\subseteq B\) with \(\log|B'|=a/2+o(a)\), put
\[
      D_{i,B'}(x)=\sum_{t\in B'} \exp(2\pi\mathrm i(c_i t)^{\mathsf T}x).
\]
For each \(i\) there is a measurable set \(X_i\subseteq\mathbb T^d\) of Haar measure \(\exp(-a/2+o(a))\) on which, uniformly,
\[
          G(x)/n=1/2+o(1),\qquad
          |D_{i,B'}(x)|\ge |B'|\exp(-o(a)).                           \tag{3}
\]
The sets \(X_i\) may differ.
The additive energy satisfies
\[
    \#\{(t_1,t_2,t_3,t_4)\in(B')^4:\ t_1+t_2=t_3+t_4\}
                     =|B'|^3\exp(-o(a)).                             \tag{4}
\]

<a id="grouping"></a>
## Grouping the words by their common target

Every triple of ordered single-color words with sums as in (1) admits \(k!/\prod_i\ell_i!\) interleavings preserving their internal orders.
The colors recover the interleaving even with repeated signed labels.
Multiplying by the weight of each interleaving gives
\[
           R_\ell(t)\le\prod_{i=0}^2 A_{i,\ell_i}(c_i t),             \tag{5}
\]
with equality for the full collection.
In particular no independence after imposing the restrictions in \(\mathcal W\) is needed.
The full weight is at most \(\exp(o(a))\) by [v5, (3)](Yin_C_G0987_v5.md#basis) with \(b=2\), since each atom has mass at most \(1/2\).

There are at most \((k+1)^2\) length triples, so choose one retaining weight at least \(\exp(-o(a))\).
For each \(i\), injectivity of multiplication by \(c_i\) gives
\[
             \sum_{t\in O} A_i(c_i t)\le \sum_{y\in O} A_i(y)
                         =e^{\gamma_i a}.
\]
By (5) the targets where one specified \(A_{i,\ell_i}(c_i t)<e^{-4a}\) have total weight at most \(e^{-4a}\prod_{j\ne i} e^{\gamma_j a}\le e^{-2a}\).
At most \(e^{5a}\) targets remain after these three deletions, by the sum bound for any color.
Discard also \(R_\ell(t)<e^{-7a}\), losing at most \(e^{-2a}\).
Group the remaining targets by the integer parts of the seven logarithms of \(R_\ell(t)\), \(A_{i,\ell_i}(c_i t)\) and \(A_i(c_i t)\).
The logarithms lie between \(-7a\) and \(2a\) by (5) and the sum bounds.
There are only \(O((1+a)^7)\) groups.
Take \(B\) to be one retaining weight at least \(\exp(-o(a))\) and write \(h=a^{-1}\log|B|\), so \(0\le h\le5\).
Within this group each of the seven weights varies by at most a factor \(e\).
In particular \(\log R_\ell(t)=-ha+o(a)\) uniformly on \(B\).

<a id="fourier"></a>
## The two bounds on each Fourier integral

Consider any nonempty finite \(T\subset O\) with \(c_iT\subset O\) for the chosen color, and write \(h_T=a^{-1}\log|T|\), \(D=D_{i,T}\).
For a measurable set \(X\) of Haar measure \(m\),
\[
      \int_X |D|\,dx\le\min\{|T|m,\sqrt{|T|m}\}.                       \tag{6}
\]
Indeed \(|D|\le|T|\) and orthogonality gives \(\int |D|^2\,dx=|T|\) by injectivity.
For \(0\le z\le1\) the set \(|G|\ge nz\) has measure at most \(2Z(\mu)e^{-az}\).
For the positive tail use the exponential moment at \(\mu\).
For the negative tail, expansion in characters gives \(\int e^{-\mu G}\,dx\le Z(\mu)\) by taking absolute values of the surviving coefficients as in [v1, (1)](Yin_C_G0987_v1.md#statement).

Fourier inversion yields
\[
 \begin{aligned}
  \sum_{t\in T} A_{i,l}(c_i t)&=\int
             \frac{(\gamma_i\mu G(x))^l}{l!}\overline{D(x)}\,dx,\\
  \sum_{t\in T} A_i(c_i t)&=\int
             \exp(\gamma_i\mu G(x))\overline{D(x)}\,dx .
 \end{aligned}                                                       \tag{7}
\]
The exponential series is absolutely bounded by \(e^{\gamma_i a}\) before integration.
To estimate both integrals, partition \(|G|/n\) into at most \(1+\lceil a\rceil\) intervals of width at most \(1/a\) and denote the right endpoint by \(z\).
One may use equal intervals on \([0,1]\) with positive right endpoints.
On such a part (6) and the tail bound give
\[
       \int_{\text{part}} |D|\,dx
            \le\exp\big(a\min\{h_T-z,(h_T-z)/2\}+o(a)\big).           \tag{8}
\]
For the first integrand in (7), with \(p=l/a\), the absolute value of the factor multiplying \(\overline D\) is at most
\[
       \exp\big(a p(1+\log(\gamma_i z/p))\big)
          =\exp\big(a[\gamma_i z-\Phi(p,\gamma_i z)]\big),
       \qquad \Phi(p,q)=p\log(p/q)-p+q .
\]
Use \(l!\ge(l/e)^l\) for \(l\ge1\) and interpret \(p\log(p/q)\) as zero at \(p=0\).
The second integrand has the same upper bound with \(\Phi\) omitted.
The two slopes in (8) satisfy
\[
    \gamma_i z+\min\{h_T-z,(h_T-z)/2\}
         \le \gamma_i h_T-\delta_i |z-h_T|,\qquad
         \delta_i=\min\{\gamma_i-1/2,1-\gamma_i\}>0 .                 \tag{9}
\]
Summing (8) with these bounds shows that both sums in (7) are at most \(\exp(\gamma_i h_T a+o(a))\).
If the first sum attains this rate for \(l=O(a)\), some part must satisfy
\[
                    z=h_T+o(1),\qquad \Phi(p,\gamma_i z)=o(1).
\]
Indeed the loss in (9) and the nonnegative \(\Phi\) both enter the exponent, and the number of parts has logarithm \(o(a)\).
It follows that \(p=\gamma_i h_T+o(1)\), including when \(h_T\to0\).
For example \(\Phi(p,q)\ge (p-q)^2/(2\max(p,q))\) for \(q>0\) by integrating the second derivative \(1/p\) in the first variable and using continuity at zero.

<a id="equality"></a>
## All three colors attain their bounds

Apply (7)–(9) to \(T=B\).
The factor \(e\) within each group of weights gives the uniform bounds
\[
       \log A_{i,\ell_i}(c_i t)\le\log A_i(c_i t)
                          \le -(1-\gamma_i)ha+o(a).
\]
Since \(\sum_i(1-\gamma_i)=1\), the three upper bounds sum to \(-ha+o(a)\).
The lower bound from (5) and \(\log R_\ell(t)=-ha+o(a)\) therefore force equality to within \(o(a)\) for every color and both weights.
In particular the first sum in (7) attains its upper rate for every \(i\) at \(l=\ell_i\).
Hence \(\ell_i/a=\gamma_i h+o(1)\).
Summing over \(i\) gives \(1+o(1)=2h+o(1)\), proving (2).

<a id="energy"></a>
## Large character sums at positive mean cosine

For \(T=B'\) as in the statement, (2) gives the second sum in (7) equal to \(\exp(\gamma_i a/2+o(a))\).
Separate the parts of (8) by the sign of \(G\).
Some part contributes at least \(\exp(\gamma_i a/2-o(a))\) after taking the absolute value inside the second integral.
By (9) its right endpoint satisfies \(z=1/2+o(1)\).
On a negative part at this level the exponential factor is at most one, and (8) bounds the integral by \(\exp(o(a))\).
Thus on the chosen part \(G/n=1/2+o(1)\) uniformly.
Removing the exponential factor yields \(\int_{\text{part}} |D|\,dx\ge\exp(-o(a))\), while the measure of the part is at most \(\exp(-a/2+o(a))\).

Write \(m\) for this measure and \(L\) for the integral of \(|D|\) on the part.
Keep the subset \(X_i\) where \(|D|\ge L/(2m)\), which retains at least \(L/2\) of the integral.
Since \(|D|\le |B'|\), this gives (3).
Finally \(\int |D|^4\,dx\) counts the quadruples of (4) by character orthogonality and cancellation of the nonzero factor \(c_i\).
Its contribution from \(X_i\) is at least \(\exp(3a/2-o(a))\), and any first three targets determine the fourth.
This proves (4).

The argument applies unchanged if \(\mathcal W\) requires few repeated labels, specified position counts or \(\log S(J)=o(k)\) in the [notation of v1](Yin_C_G0987_v1.md#statement).
It gives necessary conditions for such a collection to retain the exponential rate.
Whether dispersed words with few signings can meet those conditions remains open here, as do the [weighted moment tests of v1](Yin_C_G0987_v1.md#scope).

## Assessment history

### Decision targets

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:16 |
| status | proved |
| reason | I accept the extraction under the indicated weight assumption. Simultaneous equality of the three upper bounds fixes all the lengths and the target count. Every subset of the specified logarithmic size still supplies the Fourier lower bound needed to count its additive quadruples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common targets](#statement) | Every indicated shrinking sequence, three distinct multipliers varying with the record, fixed probabilities in the open range, either parity at \(k\sim a\), all collections meeting the weight hypothesis, (1)–(4) and the examples. |
| argument | [Grouping](#grouping) | Interleavings, full mass, (5), both deletion estimates, logarithmic grouping and uniformity. |
| argument | [Fourier bounds](#fourier) | Every nonempty finite set with integral images for the chosen color, both tails and (6)–(9), including the length loss at zero and attainment for \(l=O(a)\). |
| argument | [Equality](#equality) | Simultaneous equality of the three bounds for both weights, length ratios and size of \(B\). |
| argument | [Energy](#energy) | Every indicated sequence of subsets, separate positive parts for each color, threshold, fourth moment and limits of the restrictions. |
| dependency | [Signed lists](Yin_C_G0987_v1.md#statement) | Occurrences, signing count, absolute convergence and zero-frequency normalization in (1). |
| dependency | [Strict records](Yin_C_G0987_v1.md#records) | Monic irreducible inputs, columns, total measure, length regime and critical pressure upper bound. |
| support | [Moment tests](Yin_C_G0987_v1.md#scope) | Two separate upper estimates for comparison only. |
| dependency | [Return weights](Yin_C_G0987_v5.md#statement) | Fixed-length signed weight, independent multiplier law, \(C_2(k)\) and scope of the coefficient comparison. |
| dependency | [Extra equation](Yin_C_G0987_v5.md#basis) | Full sum in (3) for \(b=2\) on \(I\) without the short representation condition. |
| support | [Even lengths](Yin_C_G0987_v5.md#even) | Scope of the lower estimate at \(k\sim a\) for comparison only. |
| support | [Signing cutoff](Yin_C_G0987_v5.md#signs) | Prescribed families, uniform exceptions and the strict threshold in (10) for comparison. |
| review | [R2768](../audits/reviews/Yin_R_G2768_v1.md#finding) | Independent check of both length parities, the common targets, comparison of the seven weights, the Fourier estimates and the additive energy conclusion. |

## Current assessment

[Selected decision](#decision-targets)
