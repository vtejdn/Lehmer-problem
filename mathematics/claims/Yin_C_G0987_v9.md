---
author: Yin
---

# Collision entropy beyond the binary bound for long sparse returns

<a id="origin"></a>
## From a zero target to collisions

The [three choices in v8](Yin_C_G0987_v8.md#statement) give an exponential improvement in the probability of hitting zero on typical long returns.
To estimate collision entropy we need the probability that two independent sums agree, including agreements away from zero.
For independent multipliers with collision probability bounded strictly below \(1/2\), the collision entropy of the sum exceeds \(K\log 2\) by a fixed positive multiple of the word length \(K\) except on an exponentially small part of the long returns.
The multiplier support can grow without a size bound.

On 29 December 2026 UTC I developed this deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For [the inverse shift question in S63](../strategies/Yin_S_G0063.md#reverse), the coordinating researcher proposed increasing the zero mass of the difference law to \(1/2\), then estimating the cost of near-zero phases by [v7, (10)](Yin_C_G0987_v7.md#differences) and two bounds on the words, one using the number of signings.
I combine the bounds by Hölder's inequality with weights chosen to match the coefficient in the phase estimate.
This gives a fractional moment for both the forward sum and the sum after a fresh inverse shift.

<a id="statement"></a>
## Uniform tails for both sums

Use the [shrinking strict records of v1](Yin_C_G0987_v1.md#records), with root \(\alpha\) of degree \(d\), total logarithmic Mahler measure \(\mu\to0\), \(I=\{0,\ldots,n-1\}\), \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).
The root is a unit of infinite order.
Identify \(O=\mathbb Z[\alpha]\) with \(\mathbb Z^d\) in the ascending power basis and put \(v_j=\alpha^j\) for all integers \(j\).
Take the [ordered returns of v1](Yin_C_G0987_v1.md#statement),
\[
 W=(J,s)=((j_r,s_r))_{r=1}^K,\qquad
 j_r\in I,\quad s_r=\pm1,\qquad \sum_r s_r v_{j_r}=0 .
\]
Repeated occurrences are distinguishable.
Write \(S(J)\) for the number of signings of the list \(J\) giving a return, with \(S(\varnothing)=1\).
For \(t>0\) the return law \(\mathbb P_t\) assigns mass \((t/2)^K/(K! Z(t))\) to \(W\), where \(Z(t)\) sums the weights \((t/2)^K/K!\) over all returns.
In particular \(1\le Z(\mu)=\exp(o(a))\).
Use natural logarithms and the [entropy conventions of v3](Yin_C_G0987_v3.md#statement), including \(h_2(p)=-\log\sum_z p(z)^2\).

Fix \(0<\kappa<1/2\).
Choose a finitely supported probability law \(\pi\) on \(O\) satisfying
\[
                  \rho=\sum_{u\in O}\pi(u)^2\le 1/2-\kappa .
\]
The law may vary with the input and is fixed before sampling the word.
Given \(W\), take independent \(u_r\) of law \(\pi\) and put
\[
               U=\sum_r s_r u_r v_{j_r},\qquad p_W=\mathcal L(U\mid W).
\]
Write \(b=\log 2\).
There are \(\delta,c>0\) depending only on \(\kappa\) such that eventually, uniformly over these laws,
\[
  \boxed{\quad \mathbb P_\mu\{K\ge a/2,\ h_2(p_W)\le (b+\delta)K\}
                     \le e^{-ca}.\quad}                               \tag{1}
\]
Consequently for \(\eta=\min(1/2,\delta/2)\),
\[
          \mathbb P_\mu\{|K-a|\le\eta a,\ h_2(p_W)\le K\log2+\eta a\}
                     \le e^{-ca}.
\]

For shifts, take \(u_r=\alpha^{B_r}\) with independent displacements of any finitely supported law on \(\mathbb Z\) whose squared masses sum to at most \(1/2-\kappa\).
Take an independent copy \(B'\) of the mask given \(W\) and use the [fresh inverse experiment of v5](Yin_C_G0987_v5.md#inverse),
\[
       Y=((j_r+B_r,s_r))_r,\qquad V=\sum_r s_r\alpha^{j_r+B_r-B'_r},
       \qquad q_Y=\mathcal L(V\mid Y).
\]
There is no window restriction on \(V\).
Then (1) holds also for \(h_2(q_Y)\) under the joint law of \(W,B\).
In particular both conclusions apply to uniform shifts by zero, one or two, with \(\kappa=1/6\).

For the [longer word at unequal intensities in v1](Yin_C_G0987_v1.md#statement), the bounds \(h_2(p_W)>(b+\delta)K\) and, for shifts, \(h_2(q_Y)>(b+\delta)K\) hold with probability tending to one.
They also hold with that probability for the longer word under the normalized weight \(D\sinh(r^4 D)1_{\mathcal H}\) at equal intensity \(\mu\) in v1, (5).
For these laws the corresponding conditional Shannon entropies satisfy
\[
              H(U\mid W)\ge (b+\delta-o(1))a,\qquad
              H(V\mid Y)\ge (b+\delta-o(1))a                         \tag{2}
\]
with the second bound for shifts.

<a id="differences"></a>
## A common multiplier law for the two collisions

For a finite probability law \(\nu\) on \(O\), let
\[
      f_\nu(W)=\Pr\left\{\sum_r s_r C_r v_{j_r}=0\ \middle|\ W\right\}
\]
where \(C_r\) are independent with law \(\nu\).
We will use symmetric laws with \(\nu(0)=\rho\le1/2-\kappa\) and nonnegative Fourier transform on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\).
Writing \(e(t)=\exp(2\pi\mathrm i t)\), the last condition means
\(\sum_v\nu(v)e(v^{\mathsf T}x)\ge0\) for all \(x\).
Take \(R\) to be the collision entropy in either experiment.
In both cases
\[
                       f_\nu(W)=\mathbb E[e^{-R}\mid W]               \tag{3}
\]
for such a law.

Indeed \(e^{-h_2(p_W)}\) is the probability that two conditionally independent copies of \(U\) coincide.
Use \(C=u-u'\) for independent \(u,u'\) of law \(\pi\).
The Fourier transform is the squared modulus of that of \(\pi\), and \(\Pr(C=0)=\rho\).
For \(h_2(q_Y)\) take independent displacements \(D,E,F\) of the given law and use
\[
                            C=\alpha^D(\alpha^{-E}-\alpha^{-F}).
\]
The two inverse choices share the same forward displacement \(D\) at each occurrence, as in [v4](Yin_C_G0987_v4.md#targets).
Given \(W,B\), each fresh inverse sum has law \(q_Y\) because the forward data enter only through \(Y\).
Averaging the probability of agreement over the forward choices gives (3).
At fixed \(D\) the multiplier is again a difference of two independent copies of the same variable, so averaging preserves symmetry and nonnegativity of the Fourier transform.
The multiplier \(C\) vanishes exactly for \(E=F\), giving the same zero mass since distinct integer powers of \(\alpha\) are distinct.

<a id="phase"></a>
## Comparing the Fourier factors

For Haar probability \(dx\) on \(\mathbb T^d\) put
\[
     \phi_j(x)=\sum_v \nu(v)e((v v_j)^{\mathsf T}x),\qquad
     \psi_j(x)=1-\frac{1-\phi_j(x)}{2(1-\rho)} .
\]
Here \(v v_j\) is the product in \(O\).
Thus \(\phi_j\) is the Fourier transform evaluated at the transpose of multiplication by \(v_j\) applied to \(x\).
In particular \(0\le\phi_j\le1\).
The factors \(\psi_j\) arise from the law with mass \(1/2\) at zero and the remaining half distributed according to \(\nu\) conditioned on \(v\ne0\).
Every atom of this law has mass at most \(1/2\).
By symmetry the signs of the word do not change either Fourier factor.
Orthogonality and the [two-equation bound of v5, (3)](Yin_C_G0987_v5.md#basis) at \(2\mu\) give
\[
       f_\nu(W)=\int\prod_r\phi_{j_r}(x)\,dx,\qquad
       \mathbb E_\mu\int 2^K\prod_r\psi_{j_r}(x)\,dx\le Z(\mu).        \tag{4}
\]
In fact multiplying the return probability by \(2^K\) changes the intensity in the numerator to \(2\mu\) and leaves \(Z(\mu)\) in the denominator.

Write \(\mathbb E_*\) for averaging \(v\) under \(\nu\) conditioned on \(v\ne0\).
For an integer \(L\ge2\) use the normalized Fejér kernel and weights
\[
        K_L(y)=\left|L^{-1}\sum_{s=0}^{L-1} e(sy)\right|^2,\qquad
        z_j(x)=\mathbb E_* K_L((v v_j)^{\mathsf T}x).
\]
They lie in \([0,1]\) and satisfy
\[
     1-z_j(x)\le 2L^2(1-\phi_j(x)),\qquad
     \int\exp\left(\mu\sum_{j\in I}z_j(x)\right)\,dx
                                \le e^{a/L}Z(\mu).                   \tag{5}
\]
For the first bound, \(1-K_L(y)\) averages \(1-\operatorname{Re} e((s-t)y)\) over \(0\le s,t<L\).
Each term is at most \(L^2(1-\operatorname{Re} e(y))\) by the geometric sum formula for \(e((s-t)y)-1\).
Now \(1-\phi_j=(1-\rho)\mathbb E_*[1-\operatorname{Re} e((v v_j)^{\mathsf T}x)]\) and \(1-\rho\ge1/2\).
For the second bound apply Jensen's inequality using one common nonzero \(v\) for all labels.
Multiplication by \(v\) has an integral matrix nonsingular over \(\mathbb Q\), so its transpose carries Haar probability to Haar probability by surjectivity on the torus.
The remaining estimate for each \(v\) is precisely [v7, (10)](Yin_C_G0987_v7.md#differences).

Put \(d_\kappa=2\kappa/(1+2\kappa)\).
We have \(0<\psi_j\le1\) and
\(\psi_j-\phi_j\ge d_\kappa(1-\phi_j)\).
Hence \(\phi_j/\psi_j\le\exp(-d_\kappa(1-\phi_j))\) by \(1-y\le e^{-y}\).
For any \(H>0\) and \(0<\tau<1\) with \(2L^2\tau H\le d_\kappa\), (5) yields
\[
        \phi_j\le\psi_j^{1-\tau}\exp(-\tau H(1-z_j)).                 \tag{6}
\]

<a id="fields"></a>
## Two bounds for the same weighted count

Fix \(x\) and write \(N=\sum_r z_{j_r}(x)\) and \(T=\mu\sum_{j\in I}z_j(x)\).
For \(h,h',t>0\) we claim
\[
 \begin{aligned}
   \mathbb E_\mu e^{hN}
          &\le \exp\big((e^h-1)T\big),\\
   \mathbb E_\mu \frac{e^{h'N-t(K-N)}}{S(J)}
          &\le \exp\big(e^{h'}T/2+e^{-t}a/2\big).
 \end{aligned}                                                       \tag{7}
\]
For the first estimate multiply the field at \(j\) by \(e^{h z_j}\) as in [v1](Yin_C_G0987_v1.md#counts).
In the torus integral for the return weights, the increase in the exponent is at most \(\mu\sum_j(e^{h z_j}-1)\) since all field increments are nonnegative.
Convexity on \([0,1]\) gives \(e^{h z_j}-1\le (e^h-1)z_j\).
For the second estimate, summing over the valid signs cancels \(S(J)\) on each list admitting a signing.
Include all other lists in the resulting upper bound and use \(Z(\mu)\ge1\).
Summing the exponential series gives the bound
\[
               \exp\left(\frac{\mu}{2}\sum_j e^{h'z_j-t(1-z_j)}\right).
\]
Each summand in the exponent before multiplication by \(\mu/2\) is at most \(e^{h'}z_j+e^{-t}(1-z_j)\) by convexity.
This proves (7).

Use
\[
 \begin{gathered}
     \omega=1/b-1,\qquad h=-\log b,\qquad h'=h+b,\\
     \Delta=b-1-\log b,\qquad
     g=\omega h+(1-\omega)h'=b+\Delta,\qquad H=g+(1-\omega)t .
 \end{gathered}
\]
Here \(0<\omega<1\) since \(1/2<\log 2<1\), and \(\Delta>0\) by the strict logarithm inequality at \(b\ne1\).
The choice ensures
\[
       \omega(e^h-1)+(1-\omega)e^{h'}/2=1 .
\]
In fact \(e^h-1=\omega\) and \(e^{h'}/2=1+\omega\).
Taking powers \(\omega,1-\omega\) of the respective random variables in (7) and applying Hölder gives
\[
      \mathbb E_\mu \frac{e^{gK-H(K-N)}}{S(J)^{1-\omega}}
                       \le \exp\big(T+(1-\omega)e^{-t}a/2\big).
\]
Integrate over \(x\) and use (5) to obtain
\[
      \mathbb E_\mu\int \frac{e^{gK-H(K-N)}}{S(J)^{1-\omega}}\,dx
            \le Z(\mu)e^{\epsilon a},\qquad
      \epsilon=1/L+(1-\omega)e^{-t}/2 .                              \tag{8}
\]

<a id="moment"></a>
## The fractional moment and the tail

Choose fixed \(L,t\) with \(\epsilon\le\Delta/8\), then fix
\[
         \tau=\min\{1/2,d_\kappa/(2L^2 H)\},\qquad
         \beta=\frac{1}{1+\tau(1-\omega)} .
\]
Both parameters belong to \((0,1)\).
Apply (6) at every occurrence and use \(g=b+\Delta\).
Hölder's inequality on the joint space of words and Haar points gives
\[
 \begin{aligned}
  \mathbb E_\mu\frac{e^{(b+\tau\Delta)K}f_\nu(W)}
                        {S(J)^{\tau(1-\omega)}}
    &\le \left(\mathbb E_\mu\int 2^K\prod_r\psi_{j_r}\,dx\right)^{1-\tau}
       \left(\mathbb E_\mu\int
             \frac{e^{gK-H(K-N)}}{S(J)^{1-\omega}}\,dx\right)^\tau\\
    &\le Z(\mu)e^{\tau\epsilon a}
 \end{aligned}                                                       \tag{9}
\]
by (4) and (8).
All integrands used in the Hölder estimates are nonnegative.
The [two-signing identity of v1](Yin_C_G0987_v1.md#weights) gives \(\mathbb E_\mu S(J)=Z(\mu)\), since weighting by \(S(J)\) counts the pairs of valid signings.
As \(\beta\tau(1-\omega)=1-\beta\), another application of Hölder to (9) and \(S(J)\) yields
\[
       \mathbb E_\mu\left[\left(e^{(b+\tau\Delta)K}f_\nu(W)\right)^\beta\right]
                           \le Z(\mu)e^{\beta\tau\epsilon a}.          \tag{10}
\]
This estimate uses no bound on the number of atoms.

For either experiment, conditional concavity of \(y^\beta\) and (3) bound the expectation of \(e^{\beta((b+\tau\Delta)K-R)}\) by the left side of (10), including the forward mask in the inverse experiment.
Take \(\delta=\tau\Delta/2\).
On \(K\ge a/2,\ R\le (b+\delta)K\) this exponential is at least \(e^{\beta\tau\Delta a/4}\).
Thus the probability is at most \(Z(\mu)e^{-\beta\tau\Delta a/8}\), proving (1) with \(c=\beta\tau\Delta/16\) eventually.
The constants use only \(\kappa\), and the starting index may depend on the sequence.
When \(|K-a|\le\eta a\) we have \(\delta K\ge\eta a\), proving the stated restriction as well.

<a id="laws"></a>
## The longer word and three equally likely shifts

Use any admissible \(r\) of [v1, (3)](Yin_C_G0987_v1.md#statement) and put \(\lambda=e^{r^4}\).
In the experiment at \(\lambda\mu,\mu/\lambda\) take the longer word with its own order and signs, breaking ties in favor of the first word.
By [v1 at unequal intensities](Yin_C_G0987_v1.md#unequal), with probability tending to one it is the first word and \(K/a\to1\) in probability.
On \(a/2\le K\le2a\) the first word has density relative to \(\mathbb P_\mu\) at most
\[
                    \lambda^{2a}\frac{Z(\mu)}{Z(\lambda\mu)}
                               \le e^{2r^4 a}=\exp(o(a)).
\]
For the normalized weight \(D\sinh(r^4 D)1_{\mathcal H}\) on the two words at \(\mu\), \(D\) now denotes the difference of the lengths in v1.
The longer length is \((\lambda+O(r^{10}))a\) throughout its support.
The [density comparison in v3](Yin_C_G0987_v3.md#weights) gives a marginal density at most \(\exp(o(a))\) relative to \(\mathbb P_\mu\).
Both density comparisons persist after sampling the independent mask given the word.
Thus (1) gives the assertions in probability for these longer words.
Since Shannon entropy dominates collision entropy, averaging on the events of probability tending to one where \(K/a=1+o(1)\) and \(R>(b+\delta)K\) proves (2).

For every even \(k\sim a\), [v5, (2)](Yin_C_G0987_v5.md#statement) at \(b=1\) in its notation gives \(\mathbb P_\mu(K=k)=\exp(o(a))\).
The conditional word law is uniform at every intensity \(t>0\).
Hence the conditional probability of \(R\le (b+\delta)k\) is at most \(e^{-ca+o(a)}\) in either experiment.
For uniform shifts by zero, one and two, the two difference laws in (3) have atoms of mass at most \(1/3\).
In the forward difference fix \(u'\) and vary \(u\), and in the inverse difference fix \(D,F\) and vary \(E\).
Each conditional law is uniform on three distinct values.
Their values are differences of two powers with exponents in \([-2,2]\).
The same coefficient estimate at \(b=2\) in the notation of v5 therefore gives
\[
                       \mathbb E[e^{-R}\mid K=k]=2^{-k}e^{o(a)} .
\]
The event \(R>(b+\delta)k\) contributes at most \(2^{-k}e^{-\delta k}\) to this mean.
Thus an exponentially rare set still accounts for all but an exponentially small fraction of the mean collision probability.

Two equally likely distinct multipliers have \(\rho=1/2\) and give at most \(2^K\) possible sums, so a uniform positive gain cannot extend to that endpoint.
The inverse assertion estimates the entropy of a sum under fresh inverse choices.
The uncertainty of the actual mask given \(Y\) and the [weighted moment tests of v1](Yin_C_G0987_v1.md#scope) require separate estimates.

## Assessment history

### Decision collisions

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:35 |
| status | proved |
| reason | I accept the proof and R2771. The positive Fourier factors admit the comparison with a law of zero mass one half, and the two counts with different signing weights pay for the phase restriction. Conditional concavity transfers the fractional moment to fresh inverse choices. This leaves the actual inverse mask open. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Comparison](#origin) | Three-choice zero test, distinct role of collisions, modified zero mass and two count estimates, excluding development and Task history. |
| statement | [Uniform tails](#statement) | All specified shrinking records, fixed positive margin below one half, all finite laws chosen in advance, (1), the narrower window, both experiments, the indicated longer words, (2), even lengths, the uniform three shifts and the binary endpoint. |
| argument | [Conditional collisions](#differences) | Both laws in (3), repeated labels, zero mass, common forward choice and conditional Fourier positivity. |
| argument | [Fourier comparison](#phase) | Product Haar, modified law at the endpoint, every integer \(L\ge2\), common multiplier, (4)–(6) and the phase endpoints. |
| argument | [Two counts](#fields) | Both field estimates (7), the signing divisor, choice of weights and integrated normalization in (8). |
| argument | [Fractional moment](#moment) | Fixed choices, Hölder in (9)–(10), conditional concavity, all constants and uniformity in the law. |
| argument | [Changes of law](#laws) | Each admissible family and rate, both longer words, Shannon averages, every even \(k\sim a\) and every positive intensity, the three uniform shifts, fraction of the conditional mean and the binary endpoint. |
| dependency | [Ordered returns](Yin_C_G0987_v1.md#statement) | Weights and Haar integral, pressure regime, admissible families and rates, length restrictions and (5). |
| dependency | [Shrinking records](Yin_C_G0987_v1.md#records) | Unit, power basis, total logarithmic measure, allowable lengths and critical pressure. |
| dependency | [Two signings](Yin_C_G0987_v1.md#weights) | Occurrence bijection, interleaving and equal-intensity normalization in (7). |
| dependency | [Label fields](Yin_C_G0987_v1.md#counts) | Expansion in separate fields and positive increments at critical intensity. |
| dependency | [Endpoint lengths](Yin_C_G0987_v1.md#ends) | Upper and lower intensity length estimates for each admissible rate. |
| dependency | [Tilted pair](Yin_C_G0987_v1.md#unequal) | First word longer with high probability, symmetric event and normalization in (5). |
| support | [Moment tests](Yin_C_G0987_v1.md#scope) | Two outstanding upper bounds for comparison. |
| dependency | [Entropy conventions](Yin_C_G0987_v3.md#statement) | Conditional averages, finite laws, natural logarithms and Shannon domination. |
| dependency | [Marginal law](Yin_C_G0987_v3.md#weights) | Third weighted experiment, either longer color, support cutoff, mass and marginal density. |
| dependency | [Antipodal coupling](Yin_C_G0987_v3.md#basis) | Mass at most one half, distinct draws and product Haar for the two equations. |
| support | [Inverse collision](Yin_C_G0987_v4.md#targets) | Shared forward displacement and two fresh inverse masks in the binary comparison. |
| dependency | [Even coefficients](Yin_C_G0987_v5.md#statement) | Atom and representation hypotheses, (2) at indices one and two, even lengths asymptotic to \(a\) and every positive intensity. |
| dependency | [Two equations](Yin_C_G0987_v5.md#basis) | Equation (3) at index two on the full label set, independent choices by occurrence and no representation bound. |
| dependency | [Lower estimate](Yin_C_G0987_v5.md#even) | Even power, shorter interval and normalization by the scalar coefficient. |
| dependency | [Fresh inverse law](Yin_C_G0987_v5.md#inverse) | Definitions of the experiment and the two collision multipliers, excluding the specialized entropy conclusions for localized words. |
| dependency | [Pressure convention](Yin_C_G0987_v7.md#statement) | Columns, Haar normalization and (1) only. |
| dependency | [Finite kernel](Yin_C_G0987_v7.md#differences) | Equation (10) for every integer \(L\ge2\) independently of the doubling argument. |
| support | [Zero test](Yin_C_G0987_v8.md#statement) | The three distinct multipliers, fixed probabilities and near-critical window for comparison only. |
| review | [R2771](../audits/reviews/Yin_R_G2771_v1.md#finding) | Independent review of both laws, the fractional moment, changes of length law and the mean at even lengths. |

## Current assessment

[Selected decision](#decision-collisions)
