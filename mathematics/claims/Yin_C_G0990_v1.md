---
author: Yin
---

# Disjoint signed sums of powers with a common value

How many ways can several signed sums of powers of an algebraic unit take the same value if each exponent can be used only once across all the sums?
For a shrinking sequence of degree records, prescribe even lengths comparable to the interval length times the logarithmic Mahler measure.
Excluding all repetitions preserves the exponential rate of the probability of equality.
When the lengths agree, we also determine how many different common values are needed to attain that rate.

<a id="origin"></a>
## The question about removing used exponents

On 30 December 2026 UTC I developed this argument for Sheng Yin as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I proposed studying the distribution of the common value in [the disjoint representation question](../strategies/Yin_S_G0067.md#disjoint).
The coordinating researcher asked whether the same rates hold with no repeated labels at fixed lengths.
The [even coefficients in C987 v5](Yin_C_G0987_v5.md#even) suggest using shorter intervals for the lower bound.
Here the intervals may differ among the sums, and excluding repetitions can introduce negative terms into the Fourier integral.
We control the sign where the individual cosine means are large and bound the whole contribution from the other points.

<a id="statement"></a>
## The rates and the number of common values

Take any sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) as in [C987 v1](Yin_C_G0987_v1.md#records).
Thus we use monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), degree \(d\to\infty\), a root \(\alpha\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 \mu=m(P)=\sum_{P(\beta)=0}\log^+|\beta|\longrightarrow0^+ .
\]
All logarithms are natural.
Take any integer lengths \(n\ge d\) with \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).

Fix an integer \(r\ge2\) and take positive even integers \(L_i\) with \(L_i/a\to\lambda_i\in(0,\infty)\) for \(1\le i\le r\).
Use \(K=\sum_i L_i\) independent labels \(J_{i,l}\), uniform on \(\{0,\ldots,n-1\}\), and independent uniform signs \(\epsilon_{i,l}\), independent also of the labels.
Write
\[
  Y_i=\sum_{l=1}^{L_i}\epsilon_{i,l}\alpha^{J_{i,l}},\qquad
  E=\{Y_1=\cdots=Y_r\},\qquad
  D=\{\text{all }K\text{ labels are distinct}\}.
\]
Thus \(D\) excludes a repeated exponent even if its signs differ.

For \(u>0\) put \(F(u)=u(1-\log u)\) when \(u\le1\) and \(F(u)=1\) when \(u\ge1\).
Choose \(s>0\) by
\[
  \sum_{i=1}^r\min(1,\lambda_i/s)=r-1,
  \qquad
  p_i=\min(1,\lambda_i/s),\qquad \theta_i=\min(1,\lambda_i/p_i).
\]
The left side of the equation for \(s\) decreases continuously from \(r\) to zero and is strictly decreasing once \(s>\min_i\lambda_i\).
Let \(W\) require \(J_{i,l}<\lfloor\theta_i n\rfloor\) for all \(i,l\).
Then
\[
 \boxed{\quad
 \lim\frac1a\log\Pr(E\cap D\cap W)
 =\lim\frac1a\log\Pr(E\cap D)
 =\lim\frac1a\log\Pr(E)
 =-C,\qquad
 C=\sum_i p_i F(\lambda_i/p_i).
 \quad}                                                               \tag{1}
\]
The rate for \(\Pr(E\mid D)\) is also \(-C\).
When \((r-1)\max_i\lambda_i\le\sum_i\lambda_i\), we have \(s=\sum_i\lambda_i/(r-1)\), \(C=(r-1)F(s)\) and all the \(\theta_i\) equal \(\min(1,s)\).

Suppose now that \(L_i=L\) for every \(i\), with \(L/a\to\lambda>0\).
Here
\[
 s=\frac{r\lambda}{r-1},\qquad \theta=\min(1,s),\qquad C=(r-1)F(s).
\]
For each \(0<\eta<\theta\) there is a \(c>0\) depending only on \(r,\lambda,\eta\) such that eventually, for every \(B\subset\mathbb Z[\alpha]\) of size at most \(\exp((\theta-\eta)a)\),
\[
                  \Pr(E,\ Y_1\in B)\le \exp(-(C+c)a).                 \tag{2}
\]
There are sets \(B\) of size \(\exp(\theta a+o(a))\) for which
\[
             \Pr(E\cap D\cap W,\ Y_1\in B)=\exp(-Ca+o(a)).            \tag{3}
\]
In particular the rate in (1) at equal lengths survives exclusion of the common value zero.

<a id="upper"></a>
## Integrating over the equations between sums

Identify \(\mathbb Z[\alpha]\) with \(\mathbb Z^d\) using the ascending power basis, and let \(v_j\) represent \(\alpha^j\).
Use Haar probability on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\).
For \(1\le m\le n\) put
\[
 G_m(x)=\sum_{j=0}^{m-1}\cos(2\pi v_j^{\mathsf T}x),\qquad
 \phi(x)=G_n(x)/n .
\]
The [critical pressure estimate of C933 v136](Yin_C_G0933_v136.md#statement) gives \(\log\int e^{\mu G_n}=o(a)\) at these lengths.
It applies to all monic inputs here, including those with roots on the circle, at the scope of [R2152](../audits/reviews/Yin_R_G2152_v1.md#finding) and [R2153](../audits/reviews/Yin_R_G2153_v1.md#finding).
Every moment \(\int G_n^j\) for nonnegative integral \(j\) is nonnegative by expansion in characters.
Hence \(\int e^{-\mu G_n}\le\int e^{\mu G_n}\), by the absolutely convergent exponential series.
For \(b>0\) with \(b/a\to u>0\) we obtain
\[
 \int|\phi|^b
 \le \left(\int e^{\mu|G_n|}\right)\max_{0\le y\le1}y^b e^{-ay}
 \le \exp(-aF(u)+o(a)).                                              \tag{4}
\]
The maximum is at \(y=\min(1,b/a)\).

Choose an index \(i_0\) with \(\theta_{i_0}=\min_i\theta_i\).
Draw \(x_i\) independently from \(\mathbb T^d\) for \(i\ne i_0\) and set \(x_{i_0}=-\sum_{i\ne i_0}x_i\).
After omitting any one \(x_j\), the remaining variables are independent with Haar law.
Indeed, for \(j\ne i_0\), conditional on the variables other than \(x_j,x_{i_0}\), the variable \(x_{i_0}\) is a translate of \(-x_j\).
Orthogonality applied to \(Y_i-Y_{i_0}\) gives
\[
                     \Pr(E)=\int\prod_i\phi(x_i)^{L_i}.
\]
The weights \(1-p_j\) sum to one.
Express the absolute integrand as the weighted geometric mean of \(\prod_{i\ne j}|\phi(x_i)|^{L_i/p_i}\) with those weights, omitting weights zero.
The weight of the products containing index \(i\) is \(p_i\).
Hölder's inequality and independence after each omission give
\[
               \Pr(E)\le\prod_i\left(\int|\phi|^{L_i/p_i}\right)^{p_i}
                      \le\exp(-Ca+o(a))
\]
by (4).

<a id="injections"></a>
## A sum over distinct labels

Let \(A\) be a set of \(K\) slots, with a function \(g_b:\{0,\ldots,n-1\}\to[-1,1]\) of mean \(u_b\) for each \(b\in A\).
Assume \(K/n\to0\).
For \(H\subseteq A\) write
\[
 R(H)=\sum_{\substack{j_b<n,\ j_b\ge0\ (b\in H)\\
                       j_b\ \text{pairwise distinct}}}
                       \prod_{b\in H}g_b(j_b),\qquad R(\varnothing)=1.
\]
For fixed \(0<\delta<1\), uniformly in the functions,
\[
 \begin{aligned}
 n^{-K}|R(A)|&\le \exp(O_\delta(K^2/n))\prod_{b\in A}\max(\delta,|u_b|),\\
 n^{-K}R(A)&\ge \exp(-O_\delta(K^2/n))\prod_{b\in A}u_b
                     &&\text{if all }u_b\ge\delta .
 \end{aligned}                                                        \tag{5}
\]

To prove these estimates sum over permutations of \(H\), with the sign of the permutation, requiring a constant label on each cycle.
For each fixed assignment with a repeated label, composition with a transposition of two slots carrying that label cancels its contribution.
Only the identity fixes an assignment with distinct labels.
Thus for \(h\in H\), grouping according to the cycle containing \(h\) gives
\[
 R(H)=\sum_{\substack{T\subseteq H\\h\in T}}
  (-1)^{|T|-1}(|T|-1)!
   \left(\sum_{j=0}^{n-1}\prod_{b\in T}g_b(j)\right)R(H\setminus T).
                                                                         \tag{6}
\]
For the first bound of (5), divide (6) by \(\prod_{b\in H} n\max(\delta,|u_b|)\).
An induction on \(|H|\) bounds the absolute quotient by \((1+\rho)^{|H|}\), where
\[
                   \rho=\delta^{-1}\sum_{j\ge1}(2K/(n\delta))^j .
\]
Indeed the singleton coefficient after division is at most one in modulus.
For cycles of size \(j+1\ge2\) the sum of the absolute normalized coefficients is at most
\(\binom{|H|-1}{j}j!\,n/(n\delta)^{j+1}\le\delta^{-1}(K/(n\delta))^j\).

For the second bound suppose all means are at least \(\delta\).
We prove by induction that for every nonempty \(H\) and \(h\in H\),
\[
       R(H)\ge (1-\rho)n u_h R(H\setminus\{h\})
             \ge (n\delta/2) R(H\setminus\{h\})>0
\]
once \(\rho\le1/2\).
The singleton term in (6) is \(nu_h R(H\setminus\{h\})\).
For a cycle of size \(j+1\), the induction hypothesis bounds
\(R(H\setminus T)/R(H\setminus\{h\})\) by \((2/(n\delta))^j\) on removing the other \(j\) slots successively.
After division by the singleton term, the absolute contribution of all larger cycles is at most \(\rho\).
Multiplying the successive bounds proves (5) since \(\rho=O_\delta(K/n)\).

<a id="lower"></a>
## Intervals attaining the upper bound

Take \(m_i=\lfloor\theta_i n\rfloor\).
On the product torus used for \(E\), assign the function
\[
        g_{i,l}(j)=\mathbf1_{\{j<m_i\}}\cos(2\pi v_j^{\mathsf T}x_i)
\]
to slot \((i,l)\).
Its mean is \(u_i=G_{m_i}(x_i)/n\).
Averaging the independent signs and applying orthogonality for each assignment of labels yields
\[
                   \Pr(E\cap D\cap W)=\int n^{-K} R(A).
\]
Here \(K=O(a)\), so \(K^2/n=o(a)\).

Fix \(0<\delta<\min_i\theta_i/2\) so small that \((\min_i\lambda_i)\log\delta<-C-1\).
Where all \(|u_i|\ge\delta\), multiply each function of group \(i\) by the sign of \(u_i\).
Since \(L_i\) is even this leaves \(R(A)\) unchanged.
By (5) the integrand is nonnegative there and at least \(\exp(-o(a))\prod_i |u_i|^{L_i}\).
On the remaining set its absolute value is at most \(\exp(o(a))\delta^{\min_i L_i}\).

For each independent \(x_i\) use the projection of the real ellipsoid
\[
                \sum_{j=0}^{m_i-1}(v_j^{\mathsf T}x_i)^2\le 1/16 .
\]
Since \(m_i\ge d\) eventually, the [ellipsoid estimate of C987 v1](Yin_C_G0987_v1.md#records), checked in [R2748](../audits/reviews/Yin_R_G2748_v1.md#finding), gives measure at least
\(\exp(-m_i\mu-O(d\log(2n)))=\exp(-\theta_i a-o(a))\).
Use the negative sum of the chosen real representatives for the remaining variable.
As \(m_{i_0}\le m_i\) for each \(i\), the Euclidean norm of its vector of \(m_{i_0}\) linear forms is at most \((r-1)/4\).
The inequality \(1-\cos t\le t^2/2\) therefore gives \(u_i=\theta_i+O_r(1/n)\) for every \(i\) on the product of these sets.

The contribution there is at least
\[
                 \exp\left(a\sum_i\lambda_i\log\theta_i
                            -a\sum_{i\ne i_0}\theta_i-o(a)\right).
\]
All indices with \(p_i<1\) have \(\theta_i=\min(1,s)=\theta_{i_0}\).
Since \(\sum_i(1-p_i)=1\), we have
\[
             \sum_{i\ne i_0}\theta_i=\sum_i p_i\theta_i,\qquad
             C=\sum_i p_i\theta_i-\sum_i\lambda_i\log\theta_i .
\]
Thus the displayed contribution is at least \(\exp(-Ca-o(a))\), while the possible negative contribution is exponentially smaller by the choice of \(\delta\).
This proves (1).
Finally \(\log\Pr(D)=\sum_{j=0}^{K-1}\log(1-j/n)=-O(K^2/n)=o(a)\), giving the conditional rate.

<a id="targets"></a>
## How small can the set of common values be?

Take equal lengths and put \(q(z)=\Pr(Y_1=z)\).
For a nonempty finite set \(B\subset\mathbb Z^d\) of size \(b\), set \(D_B(x)=\sum_{z\in B}\exp(2\pi\mathrm i z^{\mathsf T}x)\).
As in the [target estimates in C987 v6](Yin_C_G0987_v6.md#fourier), use \(|D_B|\le b\) and \(\int|D_B|^2=b\).
For \(1<t\le2\) set \(t'=t/(t-1)\ge2\).
Then \(\int |D_B|^{t'}\le b^{t'-2}\int |D_B|^2=b^{t'-1}\), giving \(\|D_B\|_{t'}\le b^{1/t}\).
By Fourier inversion, Hölder's inequality and (4),
\[
      \sum_{z\in B}q(z)=\int\phi(x)^L\overline{D_B(x)}\,dx
              \le b^{1/t}\exp(-aF(\lambda t)/t+o(a)).                 \tag{7}
\]
The error is independent of \(B\).

Arrange the masses in decreasing order \(q_1\ge q_2\ge\cdots\), padding by zeros.
Applying (7) to the first \(j\) gives \(q_j\le j^{1/t-1}\exp(-aF(\lambda t)/t+o(a))\).
Write \(t_0=r/(r-1)\le2\) and fix \(1<t<t_0\).
For \(b\le\exp(ha)\) with \(h=\theta-\eta\), independence gives
\[
 \begin{aligned}
 \Pr(E,\ Y_1\in B)
   &=\sum_{z\in B}q(z)^r\le\sum_{j=1}^b q_j^r
       \le\exp(aH(t)+o(a)),\\
 H(t)&=(1-r+r/t)h-rF(\lambda t)/t .
 \end{aligned}
\]
Indeed \(r(1/t-1)>-1\), so the sum of the corresponding powers of \(j\) is \(O_{r,t}(b^{1-r+r/t})\).
At \(t_0\) we have \(H(t_0)=-C\).
Since \(F(u)-uF'(u)=\min(1,u)\), including at \(u=1\),
\[
               H'(t_0)=\frac{r}{t_0^2}\big(\min(1,\lambda t_0)-h\big)
                       =\frac{r\eta}{t_0^2}>0 .
\]
Choose \(t\) slightly below \(t_0\) so that \(H(t)<-C\).
Taking \(c=(-C-H(t))/2\) proves (2), which also holds for the empty set.

For (3) take all values of one signed sum with exponents below \(m=\lfloor\theta n\rfloor\).
The [embedding count for sums of powers](Yin_C_G0933_v88.md#cells) gives
\[
                     |B|\le (8L)^d\exp(m\mu)
                            \le\exp(\theta a+o(a)).
\]
Indeed each embedding \(\sigma\) gives radius \(L\max(1,|\sigma\alpha|)^m\), and intervals of length \(1/2\) in each real coordinate, counting both Cartesian coordinates at a complex place, separate the algebraic integers by their norm.
The event in (1) with the interval restrictions uses only these targets.
By (1) and (2) their number also has logarithm at least \(\theta a-o(a)\), proving (3).

The estimates count signed representations and allow the favorable intervals to depend on the prescribed lengths.
A lower bound with all signs positive remains open here, as does the possibility of a shrinking sequence.

## Assessment history

### Decision signed

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:34 |
| status | proved |
| reason | I accept (1)–(3) after independent review. The terms with a large mean in each group retain their sign under the exclusion of all repeated labels. The optimal lengths of the prefixes give the same cost as the upper bound by omission. The sharp threshold for the number of targets uses equal lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Question, comparison with shorter intervals and possible signs of the integrand. |
| statement | [Statement](#statement) | Every indicated sequence and choice of fixed ratios, (1)–(3), conditioning, balance and exclusion of zero. |
| argument | [Upper bound](#upper) | Critical moment (4), power basis, Haar law and all omission weights. |
| argument | [Injections](#injections) | Arbitrary slot functions into \([-1,1]\), signed cycle recurrence (6) and both uniform estimates (5). |
| argument | [Lower bound](#lower) | Signs, exceptional integral, unequal prefixes, volume, rounding and the cost identity. |
| argument | [Common values](#targets) | Equal lengths, uniform estimate (7), derivative, cardinality and open limits. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Degree minimum, strict decrease, irreducibility and reciprocity on the shrinking tail. |
| dependency | [Record application](Yin_C_G0987_v1.md#records) | Power columns, length hypotheses and ellipsoid measure for every chosen prefix. |
| dependency | [Total measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms and conjugate multiplicities. |
| dependency | [Critical pressure](Yin_C_G0933_v136.md#statement) | Arbitrary monic inputs including neutral roots, finite lengths at the critical intensity. |
| dependency | [Embedding cells](Yin_C_G0933_v88.md#cells) | Cell size, multiplicity and separation applied to signed sums. |
| support | [Shorter intervals](Yin_C_G0987_v5.md#even) | Even powers and shorter intervals in (4) for comparison. |
| support | [Fourier comparison](Yin_C_G0987_v6.md#fourier) | Supremum and second moment of a target sum in (6). |
| support | [R2152](../audits/reviews/Yin_R_G2152_v1.md#finding) | C933 v136, pressure identity, unrestricted hypotheses and fixed-input limits. |
| support | [R2153](../audits/reviews/Yin_R_G2153_v1.md#finding) | C933 v136, finite-length implication and order of limits. |
| support | [R2748](../audits/reviews/Yin_R_G2748_v1.md#finding) | C987 v1, record specialization and uniform determinant estimate. |
| review | [R2797](../audits/reviews/Yin_R_G2797_v1.md#finding) | Independent review of the rates for every fixed list of limiting length ratios, the injection bounds, target estimates and cited inputs. |

## Current assessment

[Selected decision](#decision-signed)
