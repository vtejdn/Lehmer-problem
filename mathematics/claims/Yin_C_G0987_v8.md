---
author: Yin
---

# Three choices give an exponential improvement on typical long returns

<a id="origin"></a>
## Can the three position counts add up?

On 29 December 2026 UTC I continued [the comparison of three shifts in S63](../strategies/Yin_S_G0063.md#localization) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The average probability of a second return at an even length \(k\sim a=n\mu\) can be [as large as \(2^{-k}\exp(o(k))\)](Yin_C_G0987_v5.md#statement).
I asked a research delegate to collect the sums of three colors by [their common target](Yin_C_G0987_v6.md#statement).
I use [Tao's extraction from large energy](../audits/literature/Tao08/Yin_U001.md#energy) and [localization for sums in a set of small doubling](Yin_C_G0987_v7.md#statement) on the resulting targets.
For equally likely colors the three sets of positions would have to cover almost every position one and a half times to agree with the original weight.

<a id="statement"></a>
## The tail on the original words

Work on a sequence of [shrinking strict records as in C987 v1](Yin_C_G0987_v1.md#records).
Write \(\alpha\) for the chosen root, \(O=\mathbb Z[\alpha]\), \(d\) for its degree and \(\mu\to0\) for the positive total logarithmic Mahler measure.
Let \(I=\{0,\ldots,n-1\}\), \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).
Use the power basis of \(O\) and natural logarithms.

Take [the signed returns of v1](Yin_C_G0987_v1.md#statement), ordered words \(W=((j_r,s_r))_{r=1}^K\) of labels \(j_r\in I\) and signs \(s_r=\pm1\) satisfying \(\sum_r s_r\alpha^{j_r}=0\).
The occurrences are distinguishable.
Give each such word weight \(w_t(W)=(t/2)^K/K!\) and probability \(w_t(W)/Z(t)\) under \(\mathbb P_t\), where \(Z(t)\) sums these weights over all returns of all lengths.
We have \(\log Z(\mu)=o(a)\).

Choose three distinct multipliers \(u_0,u_1,u_2\in O\), possibly varying with the input, and fixed probabilities
\[
           1/4<\pi_i<1/2,\qquad \sum_{i=0}^2\pi_i=1 .
\]
Given \(W\), draw colors \(b_r\) independently with these probabilities and put
\[
             f(W)=\Pr\left(\sum_{r=1}^K u_{b_r}s_r\alpha^{j_r}
                                      =0\ \middle|\ W\right).
\]
There are constants \(\eta,c>0\) such that eventually, uniformly over the multipliers,
\[
 \boxed{\quad
   \mathbb P_\mu\!\left(
      |K-a|\le\eta a,\quad f(W)\ge 2^{-K}e^{-\eta a}
                 \right)\le e^{-ca}.
       \quad}                                                         \tag{1}
\]
The constants can depend on the sequence and the fixed probabilities.
In particular the choices \(1,\alpha,\alpha^2\) test independent shifts by zero, one or two.
No separate condition on repetitions or the number of signings is required.

At every even length \(k\sim a\), the conditional probability of the event on \(f\) in (1) is exponentially small, also under \(\mathbb P_t\) for any \(t>0\).
For \(1,\alpha,\alpha^2\) it accounts for a fraction \(1-O(e^{-c'a})\) of the conditional mean of \(f\) for some \(c'>0\).
The estimate on \(f\) outside that event also holds with probability tending to one for the [longer word at unequal intensities in v1](Yin_C_G0987_v1.md#statement).
These conclusions concern a second equation with right side zero.

<a id="selection"></a>
## Passing to a collection of colored words

If (1) fails, there is a subsequence and a choice of triples on it such that at some \(k\sim a\) a collection \(\mathcal V\) of returns of length \(k\) satisfies
\[
           \mathbb P_\mu(\mathcal V)\ge\exp(-o(a)),\qquad
                   2^k f(W)\ge\exp(-o(a))\quad(W\in\mathcal V).
\]
Indeed use successively smaller positive \(\eta=c\) and select the best length among \(O(1+a)\) possibilities at each step.
The [two-equation bound of v5, (3)](Yin_C_G0987_v5.md#basis) gives
\[
     \mathbb E_{\mathbb P_\mu}2^K f(W)
       =Z(\mu)^{-1}\sum_W w_{2\mu}(W) f(W)\le Z(\mu).                  \tag{2}
\]
It needs only the atom bound.
By Markov's inequality we can restrict \(\mathcal V\) further to \(2^k f(W)\le 2Z(\mu)/\mathbb P_\mu(\mathcal V)\), retaining at least half the probability.
Thus on the retained collection, still denoted by \(\mathcal V\),
\[
                         2^k f(W)=\exp(o(a))                           \tag{3}
\]
uniformly.

Take all colorings of words in \(\mathcal V\) that satisfy the second equation.
Give each colored word weight
\[
                            \frac{\mu^k}{k!}\prod_r\pi_{b_r}.
\]
Write \(\mathcal W\) for this collection.
Its total weight is \(\exp(o(a))\), since over each \(W\in\mathcal V\) the weight is \(w_\mu(W)2^k f(W)\).
For any condition \(\mathcal D\) on the uncolored word, the weight in \(\mathcal W\) satisfying it is at most \(\exp(o(a))\mathbb P_\mu(\mathcal D)\) by (3).
In particular, for any fixed \(\epsilon>0\), uniformly for individual sets \(J\subseteq I\),
\[
 \operatorname{weight}_{\mathcal W}
     \{N_J>\mu|J|+\epsilon a\}\le\exp(-c_\epsilon a)                  \tag{4}
\]
eventually for some \(c_\epsilon>0\), where \(N_J\) counts occurrences in \(J\).
This follows from the [field bound of v1](Yin_C_G0987_v1.md#counts), since the ratio of the partition functions on multiplying the fields in \(J\) by \(e^u\) is at most \(\exp(\mu |J|(e^u-1))\) for \(u>0\).
Use Markov's inequality at sufficiently small fixed \(u>0\).
Equation (4) applies even if \(J\) is chosen from the entire collection by a deterministic construction before selecting the individual word.

<a id="targets"></a>
## Three sets of target values with the same doubling bound

Set \(\gamma_i=2\pi_i\) and denote the ordered subword of color \(i\) by \(W_i\).
Its sum is \(c_i t\), where \(t\) is the sum of color two and
\[
     (c_0,c_1,c_2)=
       \left(\frac{u_2-u_1}{u_1-u_0},\frac{u_0-u_2}{u_1-u_0},1\right).
\]
Use the [common targets of v6, (1)–(4)](Yin_C_G0987_v6.md#statement) for \(\mathcal W\).
This gives a triple of lengths \(\ell_i=\pi_i a+o(a)\) and a set of targets \(B\subset O\), \(\log|B|=a/2+o(a)\), with \(c_i B\subset O\).
For each \(t\in B\) the weight of the collection with those lengths and target is
\(\exp(-a/2+o(a))\).
For each color \(i\), the total weight of unrestricted single words with sum \(c_i t\), at intensity \(\gamma_i\mu\) and allowing all lengths, is
\[
                          \exp(-(1-\gamma_i)a/2+o(a)).                \tag{5}
\]
All these estimates are uniform over \(t\in B\).
The number of additive quadruples in \(B\) is \(|B|^3\exp(-o(a))\).

Apply [Tao's Theorem 5.4 from the corrected author version](../audits/literature/Tao08/Yin_U001.md#energy) to the pair \(B,B\) in the discrete additive group \(O\).
I use the implication from (i) to (iv) in the recorded polynomial form at statement level.
The polynomial losses in the reciprocal energy fraction give a subset \(B'\subseteq B\) such that
\[
                  \log|B'|=a/2+o(a),\qquad
                   |B'+B'|\le |B'|\exp(o(a)).
\]
These two conclusions hold for \(c_i B'\) in place of \(B'\) by injectivity and additivity on the field.
We only need the sets and their sums to lie in the order, even when \(c_i\notin O\).
Restrict \(\mathcal W\) to the selected lengths and the targets \(B'\), obtaining \(\mathcal W'\) of total weight \(\exp(o(a))\).

<a id="counts"></a>
## The position law of each color

For \(i=0,1,2\), sum (5) over \(t\in B'\).
This gives total single word weight \(\exp(\gamma_i a/2+o(a))\) for sums in \(c_i B'\).
Hence the [localization theorem of v7](Yin_C_G0987_v7.md#statement) applies with \(h=1/2\) and \(\lambda=\gamma_i\in(1/2,1)\).
It gives \(A_i\subseteq I\), \(|A_i|=n/2+o(n)\).
For a fixed \(\epsilon>0\) and any \(J\subseteq I\), consider the event
\[
           \mathcal D_i=
          \{\big|N_J(W_i)-\gamma_i\mu |A_i\cap J|\big|>\epsilon a\}.
\]
Single words with this event and sum in \(c_i B'\) have total weight
\(\le \exp(\gamma_i a/2-c a)\) for some \(c>0\) eventually, uniformly in \(J\).

The weight of \(\mathcal D_i\) in \(\mathcal W'\) is at most \(\exp(-ca+o(a))\).
Indeed, at each target the [interleaving identity of v6](Yin_C_G0987_v6.md#grouping) bounds this weight by the restricted single word weight for \(i\) at that target times the unrestricted weights (5) for both other colors.
The latter product is \(\exp(-\gamma_i a/2+o(a))\), since \(\sum_m\gamma_m=2\).
Summing over \(t\in B'\) proves the bound, using injectivity of \(t\mapsto c_i t\).

<a id="imbalance"></a>
## The excess on a fixed set of labels

For \(j\in I\) put \(r_j=\sum_i\gamma_i\mathbf 1_{j\in A_i}\).
Then
\[
  \sum_j r_j=n+o(n),\qquad |r_j-1|\ge\delta,\qquad
                   \delta=1-\max_i\gamma_i>0 .
\]
Indeed a singleton contributes at most \(1-\delta\), and a pair contributes at least \(1+\delta\).
The empty and full choices contribute zero and two.
Taking \(J=\{j:r_j>1\}\) gives
\[
       \sum_i\gamma_i |A_i\cap J|-|J|
        =\frac12\sum_j(|r_j-1|+r_j-1)
                         \ge \delta n/2-o(n).
\]
Fix \(\epsilon=\delta/16\).
Outside the three events \(\mathcal D_i\),
\[
                N_J(W)=\sum_i N_J(W_i)
                            >\mu |J|+\epsilon a
\]
eventually.
Thus (4) and the exponentially small weights of \(\mathcal D_i\) contradict the weight \(\exp(o(a))\) of \(\mathcal W'\).
This proves (1).

<a id="laws"></a>
## The average and the longer word

For even \(k\sim a\), the [coefficient estimate of v5, (2)](Yin_C_G0987_v5.md#statement) with \(b=1\) gives \(\mathbb P_\mu(K=k)=\exp(o(a))\).
The conditional law is uniform at every intensity \(t>0\), so conditioning (1) proves the stated probability bound.
For \(1,\alpha,\alpha^2\) the size condition (1) there holds with \(H_*=2\), \(B_*=1\).
Thus the same coefficient estimate at \(b=2\) gives conditional mean \(2^{-k}\exp(o(a))\).
The complementary event to that in (1) contributes at most \(2^{-k}e^{-\eta a}\).
This proves the assertion about the fraction of the mean.

In the unequal-intensity experiment of [v1, (5)](Yin_C_G0987_v1.md#statement), with probability tending to one the longer word comes from \(t=\lambda\mu\) with \(\lambda=e^{r^4}\to1\), and its length divided by \(a\) tends to one in probability.
On \(|K-a|\le\eta a\) its original law before comparison with the shorter word has density relative to \(\mathbb P_\mu\) at most
\[
           \lambda^{(1+\eta)a} Z(\mu)/Z(\lambda\mu)\le\exp(o(a))
\]
by monotonicity of the series.
This proves the last assertion of the statement.
It leaves open the [two weighted moment tests](Yin_C_G0987_v1.md#scope).
The probability of one more equation at zero need not determine the distribution of the shifted sum away from zero.

## Assessment history

### Decision three

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:22 |
| status | proved |
| reason | I accept the exponential improvement for a typical long return and the contrasting conditional mean at the specified even lengths. The common targets retain their weight on a subset of small doubling. The three resulting position sets force a deterministic count excess incompatible with the original law, without an assumption on the number of signings. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Comparison](#origin) | Three-shift mean, common targets, extraction, localization and multiplicity for equal colors, excluding development and Task history. |
| statement | [Long returns](#statement) | All specified shrinking sequences, fixed \(1/4<\pi_i<1/2\) summing to one, uniformity over distinct varying multipliers, (1), the three powers, conditional claims for every even \(k\sim a\) and every \(t>0\), and the longer word. |
| argument | [Selection](#selection) | Negation of the uniform estimate, choice of one length, (2)–(4), retained mass and the scope of each test set. |
| argument | [Targets](#targets) | Both equations, the length triple, uniform weights in (5), ordered energy, polynomial extraction, integral images and retained weight. |
| argument | [Position counts](#counts) | Both hypotheses of localization, all-length single-word law, interleaving, exponent cancellation and uniformity for individual sets. |
| argument | [Excess](#imbalance) | All eight membership patterns, total discrepancy, positive part, choice of tolerance and contradiction. |
| argument | [Conditional conclusions](#laws) | Conditioning cost, exponential rarity, fraction of the mean, change of density and limits of the zero test. |
| dependency | [Ordered words](Yin_C_G0987_v1.md#statement) | Haar and ordered weight conventions in (1), pressure regime and unequal-intensity experiment with (3) and (5). |
| dependency | [Strict records](Yin_C_G0987_v1.md#records) | Power basis, total logarithmic measure, nonzero nontorsion root, length regime and pressure comparison. |
| dependency | [Field bound](Yin_C_G0987_v1.md#counts) | One-return exponential moment for each fixed set at critical intensity. |
| dependency | [Endpoints](Yin_C_G0987_v1.md#ends) | Long and short lengths at the two tilted intensities. |
| dependency | [Longer word](Yin_C_G0987_v1.md#unequal) | High probability of positive difference and of the length restrictions. |
| support | [Moment tests](Yin_C_G0987_v1.md#scope) | Two distinct upper estimates left open, for comparison only. |
| dependency | [Coefficients](Yin_C_G0987_v5.md#statement) | Atom and short representation hypotheses, (2) for \(b=1,2\), compact ratio ranges and conditional means at all positive intensities. |
| dependency | [Two equations](Yin_C_G0987_v5.md#basis) | Equation (3) for \(b=2\) on the full label set without a size restriction on the multipliers. |
| dependency | [Even powers](Yin_C_G0987_v5.md#even) | Lower estimate and normalization of the two relevant coefficients for \(k\sim a\). |
| dependency | [Common targets](Yin_C_G0987_v6.md#statement) | Arbitrarily restricted collections, both parities, (1)–(4), uniform single-color weights and ordered energy. |
| dependency | [Interleaving](Yin_C_G0987_v6.md#grouping) | Multinomial identity and restriction in (5) with a count event on one subword. |
| dependency | [Fourier estimates](Yin_C_G0987_v6.md#fourier) | Two slopes in (9) in the strict probability range and attainment of the length bounds. |
| dependency | [Target rates](Yin_C_G0987_v6.md#equality) | Joint equality and uniform unrestricted rates at exponent one half. |
| dependency | [Quadruples](Yin_C_G0987_v6.md#energy) | Fourth moment for the full selected target set before extraction. |
| dependency | [Localization](Yin_C_G0987_v7.md#statement) | Both conditions in (3) and the uniform individual count bound (4) at \(h=1/2\) and each \(\lambda=\gamma_i\). |
| dependency | [Upper bound](Yin_C_G0987_v7.md#upper) | Pressure and target weight hypotheses, Fourier range and mass at equality. |
| dependency | [Differences](Yin_C_G0987_v7.md#differences) | Difference volume from small doubling and positive kernel estimate. |
| dependency | [One set](Yin_C_G0987_v7.md#positions) | Choice of positions independent of the test set and tolerance. |
| dependency | [Disjoint tests](Yin_C_G0987_v7.md#transfer) | Uniformity for varying subsets outside the fixed positions. |
| dependency | [Two tails](Yin_C_G0987_v7.md#counts) | All-length normalization, upper tail, downward tilt and complementary lower tail. |
| support | [Tao edition](../audits/literature/Tao08/readme.md#edition) | Corrected author preprint v3, 26 October 2011, including the discrete convention on page 4. |
| dependency | [Energy extraction](../audits/literature/Tao08/Yin_U001.md#energy) | Definitions 3.8 and 4.1, Remark 4.2 and Theorem 5.4 (i) to (iv) on pages 7, 9 and 17–18 at statement level. |
| review | [R2770](../audits/reviews/Yin_R_G2770_v1.md#finding) | Independent check of uniform selection, the energy extraction, transfer between colored and uncolored weights, the imbalance and the two applications to long returns. |

## Current assessment

[Selected decision](#decision-three)
