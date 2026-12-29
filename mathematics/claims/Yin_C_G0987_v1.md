---
author: Yin
---

# Which pairs of sparse signed returns carry the change in mean length?

On 29 December 2026 UTC I proposed the comparison as a strategy delegate and developed this project deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S63](../strategies/Yin_S_G0063.md#critical) concerns the change in the number of signed terms of a return as the intensity crosses the [pressure threshold](Yin_C_G0933_v136.md#statement).
The full second moment uses the [two copies of C917 v192](Yin_C_G0917_v192.md#duplication).
Here a truncation locates a diverging part of the normalized second moment on lists admitting few signings, with few repetitions and one small color class.
Using two slightly different intensities instead gives a test for almost complete agreement of the signs on lists with prescribed spatial frequencies.
Neither test assumes two peaks in the length distribution at a common intensity.

<a id="statement"></a>
## The lists and the change of intensity

Let \(I=\{0,\ldots,n-1\}\) and let \(v_j\), \(j\in I\), be columns in \(\mathbb Z^d\).
For an ordered list \(J=(j_1,\ldots,j_k)\in I^k\) put
\[
 \mathcal S(J)=\left\{s\in\{-1,1\}^k:\ \sum_{i=1}^k s_i v_{j_i}=0\right\},
 \qquad S(J)=|\mathcal S(J)|.
\]
Occurrences of a repeated label are distinguishable.
The empty list admits one signing.
Write \(N_A(J)\) for the number of occurrences in \(A\subseteq I\) and \(q(J)\) for \(k\) minus the number of distinct labels.
Use natural logarithms and Haar probability on \(\mathbb T^d\), where \(\mathbb T=\mathbb R/\mathbb Z\).
For \(t>0\) the partition function and the probability of one signed return are
\[
 \begin{split}
 Z(t)&=\int_{\mathbb T^d}\exp\left(t\sum_{j\in I}\cos(2\pi v_j^{\mathsf T}x)\right)\,dx
      =\sum_{k\ge0}\ \sum_{J\in I^k}\frac{(t/2)^k}{k!}S(J),\\
 \mathbb P_t(J,s)&=\frac{(t/2)^k}{k! Z(t)}
              \qquad(s\in\mathcal S(J)).
 \end{split}                                                         \tag{1}
\]
Denote its length by \(K\).
The series follows by expanding the exponential and each cosine, then integrating the characters.
It and its derivatives converge absolutely and uniformly on bounded intervals by comparison with the exponential series for \(e^{n|t|}\) and its termwise derivatives in \(|t|\).

Consider a sequence with \(0<\mu\to0\), \(a=n\mu\to\infty\) and
\[
 E=\sup_{1/2\le\lambda\le3}
 \left|a^{-1}\log Z(\lambda\mu)-(\lambda-1)_+\right|\longrightarrow0 .
                                                                    \tag{2}
\]
For the [polynomial application](#records), take \(v_j\) from the powers of a root of a shrinking strict record and \(\mu\) its total logarithmic Mahler measure.
Fix any families \(\mathcal A\) of subsets of \(I\) before drawing the returns, with \(\log(2+|\mathcal A|)=o(a)\).
They can include all intervals when \(\log n=o(a)\).
Choose any \(r>0\) tending to zero sufficiently slowly that
\[
 E+\mu+\frac{\log(2+a)+\log(2+|\mathcal A|)}a=o(r^{24}).
                                                                    \tag{3}
\]
Put \(\delta=r^4\), \(m=\lfloor r^2a\rfloor\), \(\lambda=e^\delta\), and \(\mathcal I(x)=x\log x-x+1\) for \(x>0\).

Take independent returns at intensities \(t_1,t_2\) and interleave them uniformly, preserving the order within each color.
Keep the combined list \(J\), the signs \(s\) and the signs \(b\) obtained from \(s\) by reversing color two.
Write
\[
 k=K_1+K_2,\qquad D=s^{\mathsf T} b=K_1-K_2,\qquad
 T_m=D\big(\min(K_1,m)-\min(K_2,m)\big).
\]
Here \(K_i\) is the length of color \(i\).
Both \(s,b\) belong to \(\mathcal S(J)\).
Conversely such a pair determines the colors by \(s_i b_i\), and each color gives a return by adding and subtracting the two equations.
Use \(\mathbb E_u^{(2)}\) for this experiment at \(t_1=t_2=\mu e^u\).

**Equal intensities.**
Let \(\mathcal C\) require all of
\[
 \begin{gathered}
   r^3a\le k\le(1+3r^2)a,\qquad
   |D|>r^{-1/2}\sqrt a,\qquad \min(K_1,K_2)\le m,\\
   \log S(J)\le ra,\qquad q(J)\le r^5 a,\qquad
   N_A(J)\le\mu\#A+2r^2a\quad(A\in\mathcal A).
 \end{gathered}
\]
Then
\[
 \int_{-\delta}^{\delta}\mathbb E_u^{(2)}[T_m\,1_{\mathcal C}]\,du
             =(2+o(1))m,\qquad
 \sup_{|u|\le\delta}\mathbb E_u^{(2)}[D^2\,1_{\mathcal C}]
             \ge (1-o(1))a/r^2 .                                     \tag{4}
\]
This test controls the short color relative to \(a\).
It only gives a one-sided count for a prescribed set of labels.

**Unequal intensities.**
Let \(\mathcal H\) require
\[
 \begin{gathered}
  |k-\lambda a|\le 2r^{10}a,\qquad
  \min(K_1,K_2)\le r^{10}a,\qquad
  \log S(J)\le (\mathcal I(\lambda)+r^9)a,\\
  q(J)\le r^{10}a,\qquad
  |N_A(J)-\lambda\mu\#A|\le3r^{10}a\quad(A\in\mathcal A).
 \end{gathered}
\]
At \(t_1=\lambda\mu,\ t_2=\mu/\lambda\), the event \(\mathcal H\) with \(D>0\) has probability tending to one.
In this case the two signings agree on all but a vanishing fraction of the list.
The same class accounts for the full integrated second moment after an explicit change of weights,
\[
 \frac12\int_{-\delta}^{\delta}\mathbb E_u^{(2)}D^2\,du
  =\frac{Z(\mu)^2}{Z(\lambda\mu) Z(\mu/\lambda)}
           \mathbb E_0^{(2)}[D\sinh(\delta D)\,1_{\mathcal H}]+o(a)
  =(1+o(1))a .                                                        \tag{5}
\]

**One return at twice the critical intensity.**
Write \(P_2\) for the distribution of its unsigned ordered list at \(t=2\mu\).
Let \(Q\) choose a Poisson length of mean \(2a\) followed by independent uniform labels from \(I\).
Then
\[
  \log\sum_J\frac{P_2(J)^2}{Q(J)}=o(a),\qquad
  \sum_J P_2(J)\log\frac{P_2(J)}{Q(J)}=o(a),\qquad
  \frac{\log S(J)}a\ \longrightarrow\ 2\log 2-1
               \quad\text{in }P_2\text{-probability}.                 \tag{6}
\]
Zero masses contribute zero to the relative entropy.
The comparison transfers events of exponentially small \(Q\)-probability at scale \(a\) to events of vanishing \(P_2\)-probability.
It gives no general approximation in total variation.

<a id="records"></a>
## Why the hypotheses apply to shrinking records

By [C933 v35 on strict records](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), degrees \(d\to\infty\) and
\[
        0<\mu=m(P)=\sum_{P(\alpha)=0}\log^+|\alpha|\longrightarrow0 .
\]
Use the ascending coefficient columns of \(X^j\bmod P\), as in [C917 v192](Yin_C_G0917_v192.md#arithmetic).
Thus a signed return is precisely divisibility of \(\sum_i s_i X^{j_i}\) by \(P\) over the integers.
Take \(n\ge d\) with \(d\log(2n)=o(n\mu)\).
For instance \(n=d^9\) works by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) since every root has degree \(d\), is nonzero and is not a root of unity.

The [uniform critical bound of C933 v136](Yin_C_G0933_v136.md#statement) gives \(\log Z(\mu)\le n p_P(\mu)=o(a)\).
Monotonicity from (1) and the upper bound \(n\) on the cosine sum give the upper comparison in (2).
For the lower comparison, \(Z(t)\ge1\).
Also, on the real ellipsoid \(x^{\mathsf T}VV^{\mathsf T}x\le1/16\) with \(V=(v_0,\ldots,v_{n-1})\), the cosine sum is at least \(n-\pi^2/8\) by \(1-\cos y\le y^2/2\).
The ellipsoid projects injectively since the first \(d\) columns are the identity.
Its volume is at least \((2\sqrt d)^{-d}/\sqrt{\det(VV^{\mathsf T})}\) by inscribing a cube in the ball of radius \(1/4\) before the linear change of variables.
By the [finite volume bound in C986 v2, (1)](Yin_C_G0986_v2.md#growth),
\(\log\sqrt{\det(VV^{\mathsf T})}\le(n-1)\mu+(d/2)\log n\), using \(|\operatorname{disc}P|\ge1\).
This gives \(\log Z(t)\ge nt-a-O(d\log(2n)+t)\), proving (2).

<a id="weights"></a>
## How the two signings are weighted

For a fixed triple \((J,s,b)\) the joint weight is
\[
  \frac{(t_1/2)^{K_1}(t_2/2)^{K_2}}{k!\,Z(t_1)Z(t_2)} .                \tag{7}
\]
Indeed the reciprocal binomial coefficient for the interleaving combines with the two factorial denominators.
At equal intensities \(t\), the signings are independent and uniform given \(J\), and the list has weight \((t/2)^k S(J)^2/(k! Z(t)^2)\).
This counts every occurrence separately, extending the use of [colorings of a binary difference in C933 v88](Yin_C_G0933_v88.md#color) and [products of valid signs in C933 v89](Yin_C_G0933_v89.md#products) to lists with repetitions.

To identify the unrestricted moment with the earlier one, let \(R_J\) be the mean of \(ss^{\mathsf T}\) over the valid signings, taking zero for an empty set of signings.
Conditionally on a list of positive weight the mean of \(D^2\) is \(\operatorname{tr}(R_J^2)\).
With the [counts of C917 v192, (1)](Yin_C_G0917_v192.md#counts), \(h_J(0)=2^{-k}S(J)\).
For two distinct occurrences \(i,j\), the [two marked signs in (17)](Yin_C_G0917_v192.md#switching) give
\[
 h_J(0)(R_J)_{ij}=-D_{J'}(j_i,j_j)/2
\]
where \(J'\) omits those occurrences.
Squaring and summing, for \(k\ge2\) we get
\[
  \sum_{J\in I^k}h_J(0)^2\operatorname{tr}(R_J^2)
      =k W_k+\frac{k(k-1)}4\mathbf1^{\mathsf T}B_{k-2}\mathbf1 .
\]
Thus the off-diagonal term after summing with weights \((2t)^k/k!\) and dividing by \(Z(t)^2\) is precisely \(2t^2(\log Z)''(t)\) by [C917 v192, (9)](Yin_C_G0917_v192.md#duplication).
The diagonal term is the mean of \(k\).
The uniform constant tested in [C917 v194](Yin_C_G0917_v194.md#statement) is unnecessary for (4) and (5).

For any function \(f\) of at most linear growth, differentiation of (1) at \(t=\mu e^u\) gives
\[
 \frac{d}{du}\mathbb E_t f(K)
   =\operatorname{Cov}_t(K,f(K))
   =\tfrac12\mathbb E_u^{(2)}
      [(K_1-K_2)(f(K_1)-f(K_2))].                                   \tag{8}
\]
The two functions needed below are \(f(K)=K\) and its truncations.

<a id="counts"></a>
## Label counts and repetitions

All estimates here are uniform at the indicated intensities.
At one intensity \(t\) give each label \(j\) a separate field \(t_j\), replacing its factor \(t/2\) at each occurrence by \(t_j/2\) in (1).
The same expansion gives the integral with these fields.
Increasing the fields on \(A\) from \(t\) to \(te^h\) gives, for \(h\ge0\),
\[
             \mathbb E_t e^{h N_A}\le \exp\big(t|A|(e^h-1)\big) .
\]
Here \(N_A\) counts just one return.
In particular for \(t\le2\mu\) and \(0<z\le1\),
\[
    \mathbb P_t(N_A>t|A|+za)\le e^{-c z^2a}                         \tag{9}
\]
for an absolute \(c>0\), by taking \(h=z/4\) and using \(e^h-1-h\le h^2\).
The bound includes \(K=N_I\).

Write \((b)_l=b(b-1)\cdots(b-l+1)\), with \((b)_0=1\).
For one return, differentiating the fields \(l_j\) times each, dividing by the original partition function and multiplying by \(t^{\sum l_j}\) gives
\[
       \mathbb E_t\prod_j (N_{\{j\}})_{l_j}\le t^{\sum l_j}.
\]
Indeed the extra product of cosines in the integral is at most one.
For the combined list the right side becomes \((t_1+t_2)^{\sum l_j}\) by the binomial expansion of falling factorials.
This expansion counts the choices of which of the ordered distinct occurrences belong to each color.
In particular the fourth moment of \(k\) is \(O(a^4)\) for \(t_i\le2\mu\), by summing the factorial bounds through order four and using \(a\to\infty\).

If \(q(J)\ge 2l\) there are at least \(l\) disjoint pairs of occurrences with equal labels in each pair, since \(\lfloor b/2\rfloor\ge(b-1)/2\) at every occupied label.
For an ordered choice of \(l\) labels with repetitions, the number of ways to fill the two ordered places at each label without reuse is a product of the preceding falling factorials.
Dividing by \(2^l l!\) removes the orientations and the order of the pairs.
Thus for \(l\ge1\),
\[
      \Pr(q(J)\ge 2l)\le\frac{(n(t_1+t_2)^2/2)^l}{l!}
                         \le\left(\frac{8e\mu a}{l}\right)^l .       \tag{10}
\]
The last step uses \(t_i\le2\mu\) and \(\log(l!)\ge\int_1^l\log x\,dx\).
Taking \(l=\lfloor r^{10}a/2\rfloor\) gives a bound \(o(a^{-B})\) for every fixed \(B>0\), by (3).
The same decay holds for failure of any of (9) with \(z=r^{10}\) over all label sets in \(\mathcal A\), their complements and \(I\), by a union bound.
These probability bounds permit discarding the corresponding events even in expectations weighted by \(k^2\), by Cauchy–Schwarz and the fourth moment estimate.

<a id="ends"></a>
## The two ends of the interval

Write \(t_+=\mu e^\delta,\ t_-=\mu e^{-\delta}\).
For the lower intensity the generating function of \(K\) gives
\[
     \mathbb P_{t_-}(K>r^{10}a)
      \le e^{-\delta r^{10}a}Z(\mu)/Z(t_-)
      \le \exp\big((-r^{14}+E)a\big).
\]
For \(t_+\), put \(z=r^{10}\), \(h=z/4\).
The intensity \(t_+ e^{-h}\) still exceeds \(\mu\), so (2) gives
\[
 \begin{split}
 \mathbb P_{t_+}(K<(\lambda-z)a)
 &\le e^{h(\lambda-z)a} Z(t_+ e^{-h})/Z(t_+)\\
 &\le\exp\big(a[-hz+\lambda(e^{-h}-1+h)+2E]\big)
 \le e^{-c z^2 a}
 \end{split}
\]
for some \(c>0\) eventually.
The same proof works with \(\lambda=2\) and intensity \(2\mu\).
These estimates and (9) again give failure probabilities \(o(a^{-B})\) for every fixed \(B\).
Taking expectations, with tails controlled by the moment bounds, yields
\[
 \mathbb E_{t_+}K-\mathbb E_{t_-}K=(1+o(1))a,\qquad
 \mathbb E_{t_+}\min(K,m)-\mathbb E_{t_-}\min(K,m)=(1+o(1))m .          \tag{11}
\]

<a id="equal"></a>
## Truncation at equal intensities

By (8) and (11) the integral of the unrestricted expectation of \(T_m\) is \((2+o(1))m\).
We have \(0\le T_m\le D^2\), and the contribution vanishes unless the shorter length is below \(m\).
On \(k<r^3 a\) the same integrand is obtained by truncating instead at \(\lceil r^3a\rceil\).
The integral from that event is therefore at most \(2\lceil r^3a\rceil=o(m)\) by (8) and nonnegativity.
On \(|D|\le r^{-1/2}\sqrt a\) the integral is at most \(2\delta a/r=o(m)\).

Apply (9) to each color and (10) to the combined list.
Except on the negligible events estimated there, the longer color has at most \(\lambda\mu\#A+r^{10}a\) occurrences in \(A\), including for \(A=I\).
Adding at most \(m\) occurrences gives the required bounds on \(k,N_A(J)\), since \(\lambda-1=O(r^4)\).
The bound on \(q(J)\) follows from (10) for the combined list.

It remains to estimate the weight of large sets of signings.
For a given \(s\) at most
\[
       2\sum_{l\le m}\binom{k}{l}\le
          \exp\big(O(r^2\log(1/r))a\big)                             \tag{12}
\]
choices of \(b\) have a color of length at most \(m\) when \(k\le2a\).
Indeed the short color determines \(b\) once its name and its positions are known, and the sum is at most \(2r^{-2m}(1+r^2)^k\).
On lists with \(\log S(J)>ra\) the conditional probability of such a short color is at most \(e^{-ra/2}\) eventually by conditional uniformity in (7).
Even multiplied by \(4a^2\) this gives a negligible contribution.
This proves the integral in (4), and \(T_m\le D^2\) gives the supremum bound.

<a id="unequal"></a>
## Almost complete agreement at unequal intensities

Use \(t_1=t_+,\ t_2=t_-\).
The estimates at the two ends imply \(D>0\), the stated length and repetition bounds and \(K_2\le r^{10}a\) with probability tending to one.
The first color has at most \(\lambda\mu\#A+r^{10}a\) occurrences in \(A\).
Subtracting the bound for the complement from \(K_1\ge(\lambda-r^{10})a\) gives the lower bound \(\lambda\mu\#A-2r^{10}a\).
These estimates hold simultaneously with probability tending to one, so adding the second color gives the counts in \(\mathcal H\).

For the remaining signing bound, compare (7) with the law at both intensities equal to \(\mu\).
The ratio at a triple is
\[
             \frac{Z(\mu)^2}{Z(t_+)Z(t_-)} e^{\delta D} .
\]
On \(k\le(\lambda+2r^{10})a\) its logarithm is at most
\[
          a\big(3E-(\lambda-1)+\delta(\lambda+2r^{10})\big)
           =a\big(\mathcal I(\lambda)+o(r^9)\big).
\]
Under the equal law, given any such \(J\) and \(s\), the conditional probability of \(\min(K_1,K_2)\le r^{10}a\) is at most
\(\exp(O(r^{10}\log(1/r))a)/S(J)\) by the count in (12) with \(r^{10}\) in place of \(r^2\).
Consequently the unequal law gives probability at most \(e^{-r^9 a/2}\) eventually to violation of the signing bound within those length restrictions.
This proves the assertion about \(\mathcal H\).

For (5), (8) identifies the integral on the left with the first difference in (11), also the mean of \(D\) under the unequal law.
Restricting this mean to \(\mathcal H\) loses \(o(a)\) by Cauchy–Schwarz.
After the change of weights, symmetry of \(\mathcal H\) under interchange of colors permits replacing \(D e^{\delta D}\) by \(D\sinh(\delta D)\).
This proves (5) with the stated normalization.

<a id="twice"></a>
## The list law at twice the intensity

For \(J\in I^k\) the reference probability is \(Q(J)=e^{-2a}(2\mu)^k/k!\).
The likelihood ratio and its mean under \(P_2\) are
\[
   L(J)=\frac{P_2(J)}{Q(J)}=\frac{e^{2a}2^{-k} S(J)}{Z(2\mu)},\qquad
   \mathbb E_{P_2}L=\frac{e^{2a}Z(\mu)^2}{Z(2\mu)^2}.
\]
The second identity follows by summing (7) at the common intensity \(\mu\).
By (2) its logarithm is \(o(a)\).
Concavity of the logarithm bounds the relative entropy above by this logarithm and below by \(-\log\mathbb E_{P_2}(1/L)\ge0\), using only lists of positive \(P_2\)-mass.
The same two expectations bound the two tails of \(\log L\) outside \([-\epsilon a,\epsilon a]\) by \(e^{-\epsilon a+o(a)}\) for any fixed \(\epsilon>0\).
Since \(k/a\to2\) in probability at \(2\mu\) by [the length estimates](#ends), the first identity gives (6).
Finally \(P_2(B)\le(\mathbb E_{P_2}L)^{1/2} Q(B)^{1/2}\) for any event \(B\) by Cauchy–Schwarz.

<a id="scope"></a>
## What an arithmetic upper bound would need to exclude

To contradict the existence of shrinking [strict records](#records), it would suffice to find on a subsequence of each such sequence one admissible choice of \(n,\mathcal A,r\) for which the supremum in (4) is \(O(a)\).
Alternatively it would suffice to bound the normalized restricted expectation on the right of (5) by \((1-\eta)a\) for some fixed \(\eta>0\) on such a subsequence with admissible choices.
The latter test requires the displayed exponential weight.
The estimates give neither arithmetic upper bound and leave the unrestricted problem open.

## Assessment history

### Decision restricted

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:35 |
| status | proved |
| reason | I accept the truncated and tilted tests and the law at twice the critical intensity. Truncation controls a restricted integral without assuming coexistence of two peaks. The second test uses its change of density, so the two upper bounds proposed at the end remain separate open questions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed returns](#statement) | Every sequence satisfying (2), each family chosen in advance and every admissible rate in (3), including all conclusions (4)–(6). |
| argument | [Record application](#records) | Reduction, length choices and uniform upper and lower bounds for (2). |
| argument | [Joint law](#weights) | Occurrence bijection, conditional signs, marked moments, normalization and (7)–(8). |
| argument | [Tails](#counts) | Field derivatives, combined factorial moments, matching count, union bound and quadratic weights. |
| argument | [Endpoints](#ends) | Both intensities, the separate upper intensity twice critical and both means in (11). |
| argument | [Equal intensities](#equal) | All truncations and exceptional events in (4), the fiber bound (12) and the supremum. |
| argument | [Unequal intensities](#unequal) | Joint count restrictions, tilted probability, sign agreement, symmetry and full normalization in (5). |
| argument | [Likelihood](#twice) | Both expectations, support, entropy, signing limit and event transfer in (6). |
| argument | [Sufficiency](#scope) | One admissible choice along a subsequence for each shrinking sequence and the fixed deficit in the weighted test. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict minima below the two thresholds, monic irreducible units and reciprocity. |
| dependency | [C933 v136](Yin_C_G0933_v136.md#statement) | Natural logarithms, Haar probability, all lengths and critical pressure as the total measure shrinks. |
| dependency | [Pressure limits](Yin_C_G0933_v136.md#limits) | Fixed input and successive length limits yielding the critical estimate. |
| dependency | [Length supremum](Yin_C_G0933_v90.md#elementary) | Concatenation of zero sums and normalization of the pressure. |
| dependency | [Recurrence domain](Yin_C_G0986_v1.md#count) | Polynomial class, column convention and discriminant root. |
| dependency | [C986 v2](Yin_C_G0986_v2.md#growth) | Finite upper estimate in (1) at every length at least the degree. |
| dependency | [Evaluation determinant](Yin_C_G0209_v1.md#gram-lower-certificate) | All roots and squared Vandermonde modulus in (2). |
| support | [C917 v192](Yin_C_G0917_v192.md#statement) | Quotient and dual Haar conventions. |
| support | [Integral columns](Yin_C_G0917_v192.md#arithmetic) | Monic division and equivalence to divisibility. |
| support | [Signed counts](Yin_C_G0917_v192.md#counts) | All quantities in (1), including zero order and repeated positions. |
| support | [Two marks](Yin_C_G0917_v192.md#switching) | Equation (17) for distinguishable positions. |
| dependency | [Variance](Yin_C_G0917_v192.md#duplication) | Positive tilt and factors of two in (9). |
| support | [Binary differences](Yin_C_G0933_v88.md#statement) | Original word law for comparison. |
| support | [Support colorings](Yin_C_G0933_v88.md#color) | Color sums and valid maps on a fixed support for comparison. |
| support | [Binary word](Yin_C_G0933_v89.md#statement) | Fair bit differences for comparison. |
| support | [Sign products](Yin_C_G0933_v89.md#products) | Valid signs and the two-color interpretation only. |
| support | [Earlier test](Yin_C_G0917_v194.md#statement) | Fixed polynomial and uniform constant under discussion only. |
| support | [Voutier edition](../audits/literature/Vou96/readme.md#edition) | Author manuscript v1, Section 1, pages 1 and 4. |
| dependency | [Voutier bound](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a nontorsion root of degree at least two. |
| dependency | [Smyth threshold](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 as used in the record reduction. |
| support | [Smyth inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection and scope of its endpoint qualification. |
| review | [R2748](../audits/reviews/Yin_R_G2748_v1.md#finding) | Independent review of both intensity comparisons, the signing law, the record specialization and all direct proof inputs. |

## Current assessment

[Selected decision](#decision-restricted)
