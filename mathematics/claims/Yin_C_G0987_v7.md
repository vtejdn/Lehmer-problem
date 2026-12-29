---
author: Yin
---

# Which positions can contribute to a sum in a set of small doubling?

<a id="origin"></a>
## Locating the weights on the original list

On 29 December 2026 UTC I investigated [the common target for three shifts in S63](../strategies/Yin_S_G0063.md#localization) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate's [comparison of the three targets](Yin_C_G0987_v6.md#statement) suggested looking at the Fourier sum of a set on which many target weights are large.
The [examples on many short intervals](Yin_C_G0987_v5.md#positions) show why the length alone can miss the positions responsible for a large weight.
I use the size of the difference set of a region where the Fourier sum is large.
Taking two points of high pressure on this region gives one set of positions that then constrains all other points there, up to a set of exponentially smaller measure.
This does not require the positions to be intervals.

<a id="statement"></a>
## Localization at equality in the exponential rate

Consider a sequence of positive integers \(n,d\), columns \(v_j\in\mathbb Z^d\) indexed by \(I=\{0,\ldots,n-1\}\) and real numbers \(\mu>0\).
Use natural logarithms, \(a=n\mu\to\infty\), \(e(t)=\exp(2\pi i t)\), Haar probability on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\), and
\[
  \chi_j(x)=e(v_j^{\mathsf T}x),\qquad
  G_J(x)=\sum_{j\in J}\operatorname{Re}\chi_j(x),\qquad G=G_I .
\]
Assume the critical pressure bound
\[
                     Z(\mu)=\int e^{\mu G(x)}\,dx=\exp(o(a)).        \tag{1}
\]
In particular (1) holds for the [power columns of shrinking strict records](Yin_C_G0987_v1.md#records) in the length regime there, by the [critical pressure theorem](Yin_C_G0933_v136.md#statement).
No algebraic hypothesis on the columns is needed here.

Let \(B\subset\mathbb Z^d\) be finite and nonempty with
\[
           N=|B|=\exp(ha+o(a)),\qquad 0<h<1
\]
for a fixed \(h\).
Write \(W=((j_i,s_i))_{1\le i\le k}\) for an ordered word with \(j_i\in I,\ s_i\in\{-1,1\}\), including the empty word, and use
\[
  S_W=\sum_{i=1}^k s_i v_{j_i},\qquad
  N_J(W)=\#\{i:j_i\in J\},\qquad
  w_t(W)=\frac{(t/2)^k}{k!}.
\]
These are the [weights of C987 v1](Yin_C_G0987_v1.md#statement), now used also for nonzero sums.
For each fixed \(1/2<\lambda<1\),
\[
         Z_B(\lambda\mu)=\sum_{W:S_W\in B} w_{\lambda\mu}(W)
                        \le \exp(\lambda h a+o(a)).                  \tag{2}
\]
Suppose
\[
       |B+B|\le N\exp(o(a)),\qquad
       Z_B(\lambda\mu)=\exp(\lambda h a+o(a)).                        \tag{3}
\]
Then there exist sets \(A\subseteq I\) with \(|A|=(h+o(1))n\) such that, under the probability law on these words proportional to \(w_{\lambda\mu}\), for each fixed \(\epsilon>0\),
\[
      \boxed{\quad
      \sup_{J\subseteq I}
      \Pr\big(\big|N_J(W)-\lambda\mu |A\cap J|\big|>\epsilon a\big)
                            \le e^{-c_\epsilon a}.\quad}              \tag{4}
\]
Here \(c_\epsilon>0\) can depend on the sequence, \(h,\lambda,\epsilon\), and (4) holds eventually.
The same \(A\) works for every \(J\).
The supremum is outside the probability.
For example one can test any \(\exp(o(a))\) prescribed sets at once at fixed tolerance.

<a id="upper"></a>
## Fourier bounds and the equality range

For \(b_j\in\mathbb C\), \(|b_j|\le1\), put \(G_b(x)=\sum_j\operatorname{Re}(b_j\chi_j(x))\).
Then
\[
                        \int e^{\mu G_b}\le Z(\mu).                   \tag{5}
\]
Indeed expand the exponential in the characters and their conjugates as in the [return identity](Yin_C_G0987_v1.md#statement).
After integration each coefficient is bounded in absolute value by the corresponding return coefficient with all \(b_j=1\).
The series before integration is absolutely majorized by \(e^a\).
In particular on any measurable set \(V\) of measure \(|V|=\exp(-ha+o(a))\), writing \(\mathbb E_V\) for the normalized integral, we have
\[
                    \sum_{j\in I}|\mathbb E_V\chi_j|
                         \le hn+o(n).                                \tag{6}
\]
Choose the phases of \(b_j\) to make all the means nonnegative real after multiplication and use Jensen's inequality on \(V\) in (5).

Write \(D_B(x)=\sum_{b\in B} e(b^{\mathsf T}x)\).
Orthogonality gives \(\int |D_B|^2=N\), and \(|D_B|\le N\).
Put \(p=1/(1-\lambda)>2\).
Expansion and Hölder's inequality give
\[
  Z_B(\lambda\mu)=\int e^{\lambda\mu G}\overline{D_B}
        \le \int e^{\lambda\mu G}|D_B|
        \le Z(\mu)^\lambda\left(\int|D_B|^p\right)^{1/p}
        \le Z(\mu)^\lambda N^\lambda.                               \tag{7}
\]
This proves (2).
For the rest of the proof assume (3) and write
\[
                     dM(x)=e^{\lambda\mu G(x)}|D_B(x)|\,dx .
\]
This positive measure has total mass \(\exp(\lambda h a+o(a))\).
For a fixed \(\eta>0\), its mass where \(|D_B|<Ne^{-\eta a}\) is at most \(\exp((\lambda h-(2\lambda-1)\eta)a+o(a))\), since the last bound on the \(p\)-th moment gains \(e^{-(p-2)\eta a}\).
On \(G<(h-\eta)n\) the exponent also decreases by a fixed positive multiple of \(a\).
Indeed take \(\lambda'\) fixed between \(1/2\) and \(\lambda\) in (7), gaining \((\lambda-\lambda')\eta a\) in the logarithm.
On \(G>(h+\eta)n\) take \(\lambda'\) between \(\lambda\) and one in the same way.

Consequently there is \(\eta\downarrow0\) sufficiently slow that
\[
       E=\{x: |D_B(x)|\ge Ne^{-\eta a},\
                            |G(x)/n-h|\le\eta\}
       \quad\text{has}\quad M(E)=\exp(\lambda h a+o(a)).
\]
For example apply the fixed tolerance estimates successively at \(1,1/2,1/3,\ldots\), passing to the next tolerance only once the discarded fraction is at most one half for all subsequent indices at that tolerance.
Reading the density of \(M\) on this set gives
\[
                            |E|=\exp(-ha+o(a)).                       \tag{8}
\]

<a id="differences"></a>
## The differences of two large Fourier values

For \(\xi>0\) put \(\Omega_\xi=\{x:|D_B(x)|\ge Ne^{-\xi a}\}\).
For every \(\xi=o(1)\) with \(\xi>0\) the small doubling assumption gives
\[
                   |\Omega_\xi-\Omega_\xi|
                            \le \exp(-ha+o(a)).                        \tag{9}
\]
To see this use the identity
\[
 D_B(x) D_B(y)=
       \int D_{B+B}(u)D_B(x-u)D_B(y-u)\,du .
\]
Each pair in \(B^2\) contributes exactly once since its sum lies in \(B+B\).
By Cauchy–Schwarz, for \(z=x-y\) with \(x,y\in\Omega_\xi\),
\[
 N^4 e^{-4\xi a}\le |B+B|
             \int |D_B(t)|^2|D_B(t-z)|^2\,dt .
\]
The last integral has mean \(N^2\) over \(z\).
This proves (9).
The sets in (9) are compact.

We will also bound how many individual phases can be close to one at a typical difference.
For integers \(L\ge2\) put
\[
 K_L(t)=\left|\frac1L\sum_{r=0}^{L-1}e(rt)\right|^2
       =\frac1L+\sum_{s=1}^{L-1}\frac{2(L-s)}{L^2}\cos(2\pi st).
\]
The weights, including the constant term \(1/L\), are nonnegative and sum to one.
By Jensen's inequality, using a zero argument for the weight \(1/L\) after factoring out the constant exponential, we get
\[
           \int\exp\left(\mu\sum_j K_L(v_j^{\mathsf T}z)\right)\,dz
                                    \le e^{a/L} Z(\mu).               \tag{10}
\]
Indeed each positive integer multiple of a Haar point is Haar, and \(Z(\mu)\ge1\) by the empty word.

<a id="positions"></a>
## Finding a single set of positions

Choose \(x,y\) independently and uniformly in \(E\).
Their difference \(z=x-y\) has density
\[
                 \frac{|E_z|}{|E|^2},\qquad E_z=E\cap(z+E).
\]
Since this density is at most \(1/|E|\), (8) and (10) imply that with probability tending to one
\[
              \sum_j K_L(v_j^{\mathsf T}z)
                       \le (h+1/L+o(1))n \qquad(2\le L\le a).
                                                                    \tag{11}
\]
In fact the exceptional probability for an excess \(\tau n\) is at most
\(a e^{-(h+\tau)a} Z(\mu)/|E|\) by the union bound.
One may take \(\tau=o(1)\) tending to zero sufficiently slowly.

Choose a difference satisfying (11) and \(|E_z|=\exp(-ha+o(a))\).
This is possible since the integral of \(|E_z|\) over the good differences is \((1-o(1))|E|^2\), their intersection with the support of the density is contained in the set in (9) with \(\xi=\eta\), and \(|E_z|\le |E|\).
Set \(b_j=\mathbb E_{E_z}\chi_j\).
Both \(x\) and \(x-z\) belong to \(E\) for \(x\in E_z\), so by (6)
\[
 \begin{aligned}
   hn-o(n)
     &\le \sum_j\operatorname{Re}\left(
             b_j\frac{1+\overline{\chi_j(z)}}2\right)\\
     &\le \sum_j |b_j|\left|\frac{1+\chi_j(z)}2\right|
       \le \sum_j|b_j|\le hn+o(n).
 \end{aligned}                                                        \tag{12}
\]
Since \(1-|(1+u)/2|\ge |1-u|^2/8\) for \(|u|=1\), this gives
\(\sum_j |b_j||1-\chi_j(z)|^2=o(n)\).
Choose \(\rho=o(1)\) positive and tending to zero sufficiently slowly that
\[
           A=\{j:|1-\chi_j(z)|\le\rho\}
                 \quad\text{satisfies}\quad
                   \sum_{j\notin A}|b_j|=o(n).                       \tag{13}
\]
Thus \(|A|\ge hn-o(n)\).
For each fixed \(L\) the terms of (11) indexed by \(A\) are uniformly \(1-o(1)\), by \(|1-u^r|\le r|1-u|\) on the circle.
Letting \(L\) grow after taking the upper limit in (11) gives \(|A|=hn+o(n)\).

Since \(\sum_j\operatorname{Re} b_j\ge hn-o(n)\), (13) yields
\[
                 \mathbb E_{E_z}\sum_{j\in A}|1-\chi_j|^2=o(n).
\]
By Markov's inequality there is a subset \(E^*\subseteq E_z\) of at least half its measure on which this sum is \(o(n)\) uniformly.
In particular \(E^*\subseteq\Omega_\eta\).

<a id="transfer"></a>
## The other positions have small sums

Fix \(\delta>0\).
For some \(c>0\) and every \(J\subseteq I\setminus A\), eventually
\[
           M\{x:G_J(x)\ge\delta n\}
                              \le \exp((\lambda h-c)a).               \tag{14}
\]
Suppose otherwise.
On a subsequence choose \(J\) such that this set has \(M\)-mass \(\exp(\lambda h a+o(a))\).
By the first tail estimate after (7) we can intersect it with \(\Omega_\xi\) for some \(\xi=o(1)\), \(\xi\ge\eta\), retaining that rate, by the same slow choice as for (8).
Let \(F\) be the resulting intersection.
Then
\[
     \exp(\lambda h a+o(a))=M(F)
                    \le Z(\mu)^\lambda N |F|^{1-\lambda}.
\]
It follows that \(|F|\ge\exp(-ha+o(a))\).
The reverse bound follows from \(\int|D_B|^2=N\) on using \(F\subseteq\Omega_\xi\).

Now \(F-E^*\subseteq\Omega_\xi-\Omega_\xi\).
Integrating \(|F\cap(t+E^*)|\) over \(t\) gives \(|F||E^*|\), so by (9) some intersection \(V=F\cap(t+E^*)\) has measure \(\exp(-ha+o(a))\).
For every \(x\in V\),
\[
    \sum_{j\in A}\operatorname{Re}\big(\overline{\chi_j(t)}\chi_j(x)\big)
                   +G_J(x)
          \ge |A|-o(n)+\delta n.
\]
The term on \(A\) uses the uniform estimate on \(E^*\).
Averaging contradicts (6) because \(J\) and \(A\) are disjoint.
This proves (14), including uniformity for varying \(J\).

<a id="counts"></a>
## Exponential count estimates

Let \(\mathbb P\) denote the word law in (4).
For each \(J\subseteq I\) and real \(u\), expansion gives
\[
  \mathbb E_{\mathbb P}\exp(uN_J)
     =\frac{\int e^{\lambda\mu G}
              e^{\lambda\mu(e^u-1)G_J}\overline{D_B}\,dx}
            {Z_B(\lambda\mu)}
     \le\frac{\int e^{\lambda\mu(e^u-1)G_J}\,dM}{Z_B(\lambda\mu)} .     \tag{15}
\]
The series before integration is absolutely bounded by \(N\exp(\lambda a\max(1,e^u))\).
For \(u>0\) the bound \(G_J\le |J|\) gives
\[
      \log\mathbb E_{\mathbb P} e^{uN_J}
                         \le\lambda\mu(e^u-1)|J|+o(a).
\]
Using \(e^u-1=u+O(u^2)\) at a sufficiently small fixed \(u>0\) and applying Markov's inequality gives an exponentially small upper tail above \(\lambda\mu|J|+\epsilon a\), uniformly in \(J\).

For \(J=I\setminus A\), first choose \(\delta>0\) with \(2\lambda\delta<\epsilon/2\), and then \(u>0\) so small that \(e^u-1\le 2u\) and \(\lambda(e^u-1)<c/2\) for the \(c\) in (14).
Splitting (15) according to (14) gives
\[
           \mathbb E_{\mathbb P} e^{uN_{I\setminus A}}
                \le \exp\big(\lambda\delta(e^u-1)a+o(a)\big)
                                      +\exp(-ca/2+o(a)).
\]
Thus \(N_{I\setminus A}>\epsilon a\) also has exponentially small probability.
Using the first upper tail on \(A\cap J\) and this estimate, each with half the tolerance, gives the upper tail of (4).

Finally, for \(u>0\) sufficiently small we may apply (2) at \(\lambda e^{-u}>1/2\).
Consequently
\[
 \log\mathbb E_{\mathbb P} e^{-uN_I}
     =\log\frac{Z_B(\lambda e^{-u}\mu)}{Z_B(\lambda\mu)}
                  \le\lambda h(e^{-u}-1)a+o(a).
\]
Since \(\lambda\mu |A|=\lambda h a+o(a)\), this gives an exponentially small lower tail below \(\lambda\mu |A|-\epsilon a\) by Markov's inequality at small fixed \(u>0\).
Subtract \(N_{I\setminus J}\) from \(N_I\), using this estimate and the established upper tail with half the tolerance each.
This proves (4).

## Assessment history

### Decision positions

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:18 |
| status | proved |
| reason | I accept (1)–(15) and the localization conclusion under both hypotheses of (3). Small doubling permits a difference with a large intersection, and the same difference estimate transfers the resulting constraint to every test on the other positions. The supremum in (4) concerns individual probabilities. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Motivation](#origin) | Mathematical comparisons and the role of differences, excluding development and Task history. |
| statement | [Localization](#statement) | All sequences of integer columns with (1), every fixed allowed \(h,\lambda\), (2) and under (3) a single \(A\) in (4) for all fixed tolerances, including prescribed families. |
| argument | [Upper bound](#upper) | Complex coefficients, arbitrary sets of the stated volume, (5)–(8), three losses and the diagonal choice. |
| argument | [Differences](#differences) | Pair identity, measure in (9) for every positive vanishing threshold and (10) for every integer \(L\ge2\). |
| argument | [Positions](#positions) | Joint choice of a good difference and large overlap, (11)–(13), fixed kernel limits and the uniform subset. |
| argument | [Transfer](#transfer) | Uniformity over varying disjoint tests for each fixed positive threshold in (14), translated overlap and phase comparison. |
| argument | [Counts](#counts) | All real fields in (15), both upper estimates, admissible downward tilt and complementary lower tail. |
| dependency | [Ordered weights](Yin_C_G0987_v1.md#statement) | Equation (1), Haar convention, empty word, repeated occurrences and extension by Fourier selection. |
| dependency | [Record regime](Yin_C_G0987_v1.md#records) | Monic inputs, total measure, ascending columns, length regime and critical estimate only. |
| dependency | [Pressure theorem](Yin_C_G0933_v136.md#statement) | Accepted critical bound for all monic inputs as the positive total measure tends to zero, including every finite length. |
| support | [Short intervals](Yin_C_G0987_v5.md#positions) | Comparison with (5)–(8) at the specified even lengths and family budget. |
| support | [Three targets](Yin_C_G0987_v6.md#statement) | Comparison of the single-color rates in (2) and the energy conclusion (4) with the two premises in v7 (3). |
| support | [Three-color equality](Yin_C_G0987_v6.md#equality) | Joint and single-color rates and determination of the exponent \(1/2\) for comparison only. |
| support | [Energy](Yin_C_G0987_v6.md#energy) | Size of the Fourier region and quadruple lower bound for large subsets, with no small doubling conclusion assumed. |
| support | [Measure convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithmic measure for monic polynomials. |
| support | [Finite kernel](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Finite one-dimensional multiplier in the proof of Proposition 9, scaled by \(1/L\) only. |
| support | [Product integrals](../audits/literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative overlap and second moment integrals. |
| review | [R2769](../audits/reviews/Yin_R_G2769_v1.md#finding) | Independent check of both pressure estimates, overlap, simultaneous kernel bounds, selection of the fixed set, transfer and both count tails. |

## Current assessment

[Selected decision](#decision-positions)
