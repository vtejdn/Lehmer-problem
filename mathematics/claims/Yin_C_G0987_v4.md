---
author: Yin
---

# Binary shifts of several sparse returns and the entropy of their sums

For the longer return in each weighted law considered below, independent binary shifts give about \(\log 2\) units of entropy per term.
For several independent samples, add the shifted sums with fixed nonzero multipliers.
When the mean length is asymptotic to the total expansion over the window and the multipliers satisfy the size bound below, a single step of size one in each return suffices to approach the full entropy bound as the number of samples grows sufficiently slowly.
Even disclosing the masks of most of the returns can leave this entropy unchanged to first order.

On 29 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher assigned the [inverse shift question in S63](../strategies/Yin_S_G0063.md#reverse).
I use the [random basis comparison of C933 v89](Yin_C_G0933_v89.md#basis) with the [multiplication matrices of C987 v3](Yin_C_G0987_v3.md#basis).
The extra equations can be assigned at random to different returns, increasing the intensity available in each return series.
This also gives bounds when the two colors in the [weighted tests of C987 v1](Yin_C_G0987_v1.md#statement) have dependent lengths and the colors are hidden from the observer.

<a id="statement"></a>
## Shifting and testing the inverse choices

Let \(\alpha\) be an algebraic unit of degree \(d\) which is not a root of unity.
Write \(F=\mathbb Q(\alpha)\), \(O=\mathbb Z[\alpha]\) and take \(n\ge1,\ \mu>0,\ a=n\mu\).
Use the [signed returns of v1](Yin_C_G0987_v1.md#statement) in the ascending power basis of \(O\).
Thus each ordered word \(W_i=((j_{it},s_{it}))_{t=1}^{K_i}\) has \(j_{it}\in\{0,\ldots,n-1\}\), \(s_{it}=\pm1\), and satisfies
\[
                        \sum_{t=1}^{K_i}s_{it}\alpha^{j_{it}}=0 .
\]
Under \(R=\mathbb P_\mu\) its mass is \((\mu/2)^{K_i}/(K_i!Z(\mu))\), including the empty word.
Repeated occurrences are distinguishable.
Use [the entropy conventions of v3](Yin_C_G0987_v3.md#statement), in particular natural logarithms and \(h_2(p)=-\log\sum_z p(z)^2\).

Let \(W=(W_i)_{i=1}^{s}\) have an arbitrary joint law \(P\) with finite means \(M_i=\mathbb E_P K_i\) and finite \(D(P\Vert R^{\otimes s})\).
Put \(K=\sum_i K_i\) and \(M_\Sigma=\sum_i M_i\).
Fix before sampling a nonzero integer step \(h_i\) for each word and a matrix \(C=(c_1,\ldots,c_s)\in F^{b\times s}\) of rank \(1\le b\le s\), where \(c_i\) denotes a column.
Take any distribution on the sets of \(b\) column indices giving a basis of \(F^b\), and write \(\pi_i\) for its inclusion probabilities.
Set
\[
 L=\sum_i K_i\log(1+\pi_i),\qquad
 \overline L=\sum_i M_i\log(1+\pi_i),\qquad
 \Delta=D(P\Vert R^{\otimes s})+b\log Z(\mu).
\]

Given \(W\), take two independent arrays \(B,B'\) of independent fair bits on its occurrences.
The observed words \(Y=(Y_i)\) have labels \(j_{it}+h_i B_{it}\) and unchanged signs.
Use the forward sum and the sum after a fresh random inverse shift
\[
 \begin{aligned}
 U&=\sum_{i,t} c_i s_{it}\alpha^{j_{it}+h_iB_{it}},\\
 V&=\sum_{i,t} c_i s_{it}\alpha^{j_{it}+h_i(B_{it}-B'_{it})},
 \qquad p_W=\mathcal L(U\mid W),\quad q_Y=\mathcal L(V\mid Y).
 \end{aligned}
\]
The conditional law of \(V\) given \(W,B\) is already \(q_Y\).
Let \(N_0(Y)\) count all masks \(B'\) giving \(V=0\), including choices moving letters outside the original window.
Thus \(q_Y(0)=2^{-K}N_0(Y)\), with \(N_0(Y)\ge1\) by the true mask.
Also \(p_W(0)>0\) by the all-zero mask.

**Finite bounds.**
For each of the four random variables
\[
       T\in\{h_2(p_W),\ h_2(q_Y),\ -\log p_W(0),\ -\log q_Y(0)\}
\]
we have
\[
 \begin{aligned}
  \mathbb E T&\ge\overline L-\Delta,\\
  \Pr(T<L-z)&\le
      \exp\big(D_\infty(P\Vert R^{\otimes s})+b\log Z(\mu)-z\big)
           \qquad(z\ge0),
 \end{aligned}                                                        \tag{1}
\]
where \(D_\infty\) is the logarithm of the supremum of the probability ratios, possibly infinite.
In particular
\[
           H(B\mid Y)\le\mathbb E\log N_0(Y)
                          \le M_\Sigma\log 2-\overline L+\Delta .       \tag{2}
\]
For \(b=1\) and any nonzero multipliers \(c_i\in F\) one may take \(\pi_i=1/s\).
For \(s\) independent returns of one law \(P_0\) with mean length \(M\), the lower bound in (1) then becomes
\[
        s\log(1+1/s)M-sD(P_0\Vert R)-\log Z(\mu).                       \tag{3}
\]
There are no restrictions on the size of the steps or the coefficients in these lower bounds.

<a id="basis"></a>
## Assigning the extra equations to a random basis

Multiply each row of \(C\) by a nonzero integer so that every entry lies in \(O\).
This preserves all zero tests, collisions, entropies and bases.
For each \(i\) let \(u_i\) have a finitely supported law in \(O\) with every atom of mass at most \(1/2\).
Use independent samples \(u_{it}\) of these laws at all occurrences, independent of the words at fixed lengths.
Write \(f(W)\) for the conditional probability of
\[
                       \sum_{i,t} c_i u_{it}s_{it}\alpha^{j_{it}}=0.
\]
We claim
\[
                 \mathbb E_{R^{\otimes s}} e^L f(W)\le Z(\mu)^b .      \tag{4}
\]

Let \(A_u\) be the integral matrix of multiplication by \(u\in O\), put \(v_j=\alpha^j\) in the power basis, and use Haar probability on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\).
Set \(G(x)=\sum_{j=0}^{n-1}\cos(2\pi v_j^{\mathsf T}x)\), so \(\int e^{\mu G}=Z(\mu)\).
For \(x_1,\ldots,x_s,y_1,\ldots,y_b\in\mathbb T^d\), denote
\[
                T_{i,u}=x_i+\sum_{r=1}^b A_{C_{ri}u}^{\mathsf T}y_r .
\]
Orthogonality of characters as in [v3, (7)](Yin_C_G0987_v3.md#basis) gives
\[
      Z(\mu)^s\mathbb E_{R^{\otimes s}} e^L f(W)
       =\int \exp\left(\mu\sum_i(1+\pi_i)\mathbb E_{u_i}G(T_{i,u_i})\right)
                         \,dx\,dy .
\]
Indeed the \(x_i\) impose the original return equations and the \(y_r\) impose the additional equations.
The factors \(1+\pi_i\) come from \(e^L\), and the series of absolute values is bounded by \(\exp((s+b)a)\).

Sample a basis with the specified distribution.
For each index outside the basis take a single value with law \(u_i\).
For each index in it take two distinct values with this same marginal law.
For the latter coupling use [the half-turn construction of v3](Yin_C_G0987_v3.md#basis), reading the values in intervals of lengths equal to their masses at a uniform point on the circle and its antipode.
The bound \(1/2\) ensures distinct values.
The exponent above is the mean of \(\mu\sum G(T_{i,u})\) over these \(s+b\) choices counted with their indices.

For any realization the corresponding \(s+b\) arguments together have product Haar distribution.
Indeed the columns over \(F\) of the underlying map before taking the transpose are \((e_i,c_i u)\), with \(e_i\) the \(i\)-th standard column in \(F^s\).
Subtracting one column from the other at each doubled index gives a basis of \(0\oplus F^b\) by the choice of indices and distinct values.
The remaining columns project to the standard basis of \(F^s\).
Thus the integral matrix in the power basis has nonzero determinant, as does its transpose.
Its map on the product torus is onto by lifting to real coordinates and carries Haar probability to Haar probability.
Convexity of the exponential now bounds the integral by \(Z(\mu)^{s+b}\), proving (4).

<a id="targets"></a>
## Collisions and the zero target

Under the product return law we have
\[
                    \mathbb E_{R^{\otimes s},B} e^{L-T}\le Z(\mu)^b      \tag{5}
\]
for each choice of \(T\).
In fact \(f(W)=\mathbb E[e^{-T}\mid W]\) in (4) for the corresponding multiplier below, with \(D,E,J\) independent fair bits and \(\theta=\alpha^{h_i}\).
\[
 \begin{array}{c|c}
 T & u_i \\ \hline
 h_2(p_W) & \theta^D-\theta^E\\
 h_2(q_Y) & \theta^D(\theta^{-E}-\theta^{-J})\\
 -\log p_W(0) & \theta^D\\
 -\log q_Y(0) & \theta^{D-E}
 \end{array}
\]
For \(h_2(q_Y)\) the two inverse masks share the same forward bit \(D\) at each occurrence.
For the last row only one inverse mask is used.
Each multiplier lies in \(O\) since \(\alpha\) is a unit.
Fixing the other bits and varying \(D\) in the first, third and fourth rows, or \(E\) in the second, gives two distinct values since \(\theta\ne1\).
Thus the atom bound holds in all cases.
In particular the bound for a prescribed zero uses its own probability in (5).

Under \(P\) the conditional bit laws are unchanged, so the joint relative entropy against the product reference experiment is \(D(P\Vert R^{\otimes s})\).
Apply [the logarithmic comparison of v3, (6)](Yin_C_G0987_v3.md#basis) to \(e^{L-T}\) on this joint space for the mean in (1).
All four variables are between zero and \(K\log2\), since their laws arise from uniform masks with at most \(2^K\) choices and the zero probabilities are positive.
The probability estimate follows from (5) by Markov's inequality and the supremum of the density.
Any possible true mask given \(Y\) is counted in \(N_0(Y)\).
The entropy bound by the logarithm of the support size and the last row of the table prove (2).
For (3) use additivity of relative entropy for independent variables.

<a id="size"></a>
## The size bound and simultaneous observations

Suppose now that \(\mu\) equals the total logarithmic Mahler measure of the minimal polynomial of \(\alpha\).
Fix any nonzero scalars in \(F\) multiplying the rows of \(C\) to give a matrix \(\widetilde C\) over \(O\).
Define
\[
 H_*=\max_i|h_i|,\qquad
 A_*=\sum_{r=1}^b\sum_{\sigma:F\hookrightarrow\mathbb C}
           \log\max\big(1,\max_i|\sigma(\widetilde C_{ri})|\big).
\]
There are \(d\) embeddings, counting both members of each complex pair.
We have
\[
 \max\{H(U\mid W),H(V\mid Y)\}
       \le b\big((n+2H_*)\mu+d\log(8(1+M_\Sigma))\big)+A_* .         \tag{6}
\]
Indeed both laws at fixed conditioning data have \(K\) fixed.
Multiplication by the row scalars and by \(\alpha^{H_*}\) preserves support sizes and gives integral coordinates involving only powers from zero through \(n-1+2H_*\).
For the \(r\)-th coordinate at \(\sigma\), its modulus is at most
\[
 (1+K)\max\big(1,\max_i|\sigma(\widetilde C_{ri})|\big)
                     \max(1,|\sigma(\alpha)|)^{n+2H_*}.
\]
Apply [the embedding cell bound of C933 v88](Yin_C_G0933_v88.md#cells) with these radii.
Intervals of length \(1/2\) in the real coordinates and in both Cartesian coordinates for one embedding of each complex pair distinguish algebraic integers by their norm.
Each real coordinate needs at most eight times its radius in cells.
Taking logarithms, summing over the \(b\) coordinates and using concavity of \(\log(1+K)\) gives (6).

Consider sequences with \(a\to\infty\), and assume
\[
 \begin{gathered}
     \overline L\sim ba,\qquad \Delta=o(ba),\qquad H_*=o(n),\\
     d\log(8(1+M_\Sigma))=o(a),\qquad A_*=o(ba).
 \end{gathered}                                                       \tag{7}
\]
Then
\[
 \begin{aligned}
 \mathbb E h_2(p_W),\ H(U\mid W),\ \mathbb E h_2(q_Y),\ H(V\mid Y)
                   &\quad\text{are all }ba+o(ba),\\
 H(B\mid W,U),\ H(B'\mid Y,V)&\quad\text{are both }M_\Sigma\log2-ba+o(ba),\\
                \mathbb E\log N_0(Y)&\le M_\Sigma\log2-ba+o(ba).
 \end{aligned}                                                       \tag{8}
\]
The first line follows from (1), (6) and \(h_2\le H\).
The second uses the entropy chain rule since \(U\) is determined by \(W,B\), and \(V\) by \(Y,B'\).
The last follows from (2).
In the second line the fresh inverse mask is uniform before its sum is observed, so its remaining entropy equals the expected logarithm of the number of masks giving that sampled sum.
The statement about the fixed target zero is only an upper bound on the expected logarithm of its count.

For instance, take \(s\) independent words of one law \(P_0\) with \(M\sim a\), where \(s\to\infty,\ b=o(s)\), and let every \(b\) columns be a basis.
A uniform \(b\)-subset gives \(\pi_i=b/s\), hence \(\overline L=sM\log(1+b/s)\sim ba\).
The condition on \(\Delta\) is \(sD(P_0\Vert R)+b\log Z(\mu)=o(ba)\).
The remaining size conditions in (7) are still required.
For example \(C_{ri}=i^{r-1}\) has the basis property by the Vandermonde determinant and \(A_*\le db(b-1)\log s/2\) with no rescaling.

In this example of independent words with every \(b\) columns a basis, disclose all the forward masks outside any prescribed \(l\) words, where \(b=o(l)\) and \(l\le s\).
Given \(W\) this changes \(H(U\mid W)\) by only \(o(ba)\).
Indeed the disclosed contribution is a translation, and the remaining system has the same size bounds and satisfies (7) with \(l\) in place of \(s\).
The remaining masks are independent of the disclosed ones given \(W\), and the law of their contribution uses only the remaining words.
The same reasoning applies to \(H(V\mid Y)\) upon disclosing the fresh inverse masks outside those words.

<a id="weights"></a>
## The actual weighted pairs and hidden colors

Use the [hypotheses and parameters of v1, (2)–(3)](Yin_C_G0987_v1.md#statement) for powers of \(\alpha\), including the rate \(r\), the width \(\delta=r^4\) and the pressure error \(E\).
Take any of [the three weighted laws of v3](Yin_C_G0987_v3.md#statement) on the two interleaved returns.
These use the integrated truncated weight, the squared length difference at a maximizer of the restricted second moment, and the hyperbolic sine weight, respectively.
Write \(P_{LS}\) for the joint law of their ordered words sorted into longer and shorter, with means \(M_L,M_S\).
The subscripts \(L,S\) here indicate the two lengths in decreasing order.
All weights vanish on ties.
We have
\[
           D_\infty(P_{LS}\Vert R^{\otimes2})+\log Z(\mu)
                    =O\big(r^4a+Ea+\log(2+a)\big)=o(M_L).              \tag{9}
\]

To verify (9) keep both colors in [the density argument of v3](Yin_C_G0987_v3.md#weights).
In the first two laws \(r^3 a\le K\le2a\) on the weighted event.
At \(t=\mu e^u\) with \(|u|\le\delta\), the unsorted pair density relative to \(R^{\otimes2}\) on this event is at most \(\exp(2\delta a+2Ea)\), using \(Z(t)\ge1\).
The uniform interleaving kernel is common to the laws being compared.
The weights are bounded by \(4a^2\) and the interval of integration has length at most two eventually.
The respective normalizations are asymptotic to \(2m\) and at least \((1-o(1))a/r^2\) by [v1, (4)](Yin_C_G0987_v1.md#equal).
Here \(m=\lfloor r^2a\rfloor\) tends to infinity.
In the third law \(K\le2a\) eventually and the weight against the original pair law is at most \(2a\exp(2\delta a)\).
Its normalization is at least \((1-o(1))a\) by [v1, (5)](Yin_C_G0987_v1.md#unequal), since \(Z(\mu)^2\le Z(\mu e^\delta)Z(\mu e^{-\delta})\) by Cauchy–Schwarz.
Projecting away the interleaving preserves these density bounds, and sorting costs at most a factor of two by symmetry of \(R^{\otimes2}\).
Finally \(M_L\ge r^3a/2\) in the first two laws, \(M_L\sim a\) in the third and \(\log Z(\mu)\le Ea\).
The rate hypothesis of v1 proves (9).

Suppose now that both colors have the same step \(h\ne0\).
Observe just the combined shifted word \(Y_{\rm mix}\) in its interleaved order, with the original signs and no colors.
Let \(B_{\rm mix}\) be the true bits in that order.
Count inverse masks \(N_{\rm mix}\) by requiring a zero sum of all the restored signed powers, without any restriction on their labels or their colors.
Then
\[
 \begin{aligned}
   H(B_{\rm mix}\mid Y_{\rm mix})
       &\le\mathbb E\log N_{\rm mix}\le M_S\log 2+o(M_L),\\
   H(Y_{\rm mix})-H(W_{\rm mix})&\ge M_L\log2-o(M_L),
 \end{aligned}                                                        \tag{10}
\]
where \(W_{\rm mix}\) is the original uncolored signed word.
Indeed \(N_{\rm mix}\) is unchanged by the interleaving permutation and equals \(N_0\) with \(C=(1,1)\) on the sorted words.
Take \(\pi_1=1,\ \pi_2=0\) in (2) and use (9).
The possible true masks form a subset of these choices even without observing the colors.
The entropy difference follows from the bijection of \((W_{\rm mix},B_{\rm mix})\) with \((Y_{\rm mix},B_{\rm mix})\) and conditional uniformity of the bits.
The word entropies are finite by the bounded lengths of the weighted laws.
In the third law \(M_S\le r^{10}a\), so the inverse uncertainty is \(o(a)\).
For the first two laws the length cutoffs alone do not imply \(M_S=o(M_L)\).

<a id="copies"></a>
## Many independent samples of a weighted law

Take \(\ell\) independent pairs of the same law \(P_{LS}\).
For \(s=2\ell\) and \(1\le b\le\ell\), use all the words with a \(b\)-row matrix such that every \(b\) of the \(\ell\) longer-word columns give a basis.
The columns for the shorter words are arbitrary.
Use a uniform basis drawn only from the longer-word columns.
Then
\[
 \overline L=\ell M_L\log(1+b/\ell),\qquad
 \Delta\le\ell D_\infty(P_{LS}\Vert R^{\otimes2})+b\log Z(\mu).
\]
In particular, choose \(\ell\to\infty\), \(1\le b=o(\ell)\) and
\[
          \ell\big(D_\infty(P_{LS}\Vert R^{\otimes2})+\log Z(\mu)\big)
                   =o(M_L).
\]
For each of the three laws this gives the lower bound \(bM_L-o(bM_L)\) on all four means in (1).
In the third law, for [the shrinking records of v1](Yin_C_G0987_v1.md#records), take \(H_*=o(n)\), \(A_*=o(ba)\) and \(d\log(8(1+\ell a))=o(a)\).
Then (7) holds and all of (8) follows.
For example take every step equal to one and assign both members of pair \(i\) the Vandermonde column \((i^{r'-1})_{1\le r'\le b}\).
In this example it suffices additionally that \(db\log(2\ell)=o(a)\).
One can first take \(\ell\) growing sufficiently slowly to satisfy the displayed density condition and \(d\ell\log(2\ell)=o(a)\), then any \(1\le b=o(\ell)\), since (9) holds and \(d\log(2n)=o(a)\).
If the two columns agree for each pair and both steps within each pair agree, the aggregate sums and the mixed zero count are unchanged by interleaving within pairs.
The conditioning in (8) uses the separate words or their shifted versions.

The same conclusions for the lower bounds and saturation apply if one uses just the longer word of each pair and its column, since projecting the pair law cannot increase the density bound.
For these \(\ell\) words, requiring each inverse word to return separately gives expected log count \(o(M_L)\) by (2) with the identity matrix and all \(\pi_i=1\).
Thus the uncertainty about the true masks given the shifted words can be small while the sum produced by fresh inverse choices has entropy \(ba+o(ba)\).
The argument uses independent samples of the weighted law for this saturation.
It gives no such conclusion for successive moves on a single return and no upper bound excluding [either moment of v1](Yin_C_G0987_v1.md#scope).

## Assessment history

### Decision samples

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:35 |
| status | proved |
| reason | I accept the joint inequalities, the two-color applications and saturation with independent samples under the stated growth and size conditions. The zero target has its own probability bound. Repeated shifts of one return need a separate argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint shift estimates](#statement) | All joint laws with finite means and relative entropy, fixed nonzero steps, rank and basis choices, all four means and tails in (1), the count in (2) and the specialization (3). Also the size and disclosure, weighted pair and independent sample statements in the corresponding sections below. |
| argument | [Random basis](#basis) | Integral matrices, series, arbitrary inclusion probabilities, coupled values, product Haar and (4). |
| argument | [Four tests](#targets) | Conditional inverse law, all multipliers, empty words, fixed zero, integrability, density transfer and (5). |
| argument | [Size and disclosure](#size) | Any admissible row scalars, both signs of steps, embedding counts, (6)–(8), Vandermonde example and each prescribed subset with \(b=o(l)\). |
| argument | [Weighted pairs](#weights) | Every prescribed family, admissible rate and maximizer, all three joint densities, sorting and both assertions of (10) with a common nonzero step. |
| argument | [Independent samples](#copies) | All ranks through \(\ell\), the slow growth condition, arbitrary shorter columns, record specialization, identical columns and steps within pairs, projection and separate zero equations. |
| dependency | [C987 v1 laws](Yin_C_G0987_v1.md#statement) | Ordered signed returns, normalization, pressure, rate, both restrictions, (4) and (5). |
| dependency | [Strict records](Yin_C_G0987_v1.md#records) | Unit, power basis, total measure, allowable lengths and pressure approximation. |
| dependency | [Interleaving](Yin_C_G0987_v1.md#weights) | Positions, common kernel, law (7) and the covariance normalization in (8). |
| dependency | [Tail bounds](Yin_C_G0987_v1.md#counts) | Uniform count and repetition bounds used for the restricted moments. |
| dependency | [Endpoint estimates](Yin_C_G0987_v1.md#ends) | Length restrictions and the two differences of means in (11). |
| dependency | [Equal intensities](Yin_C_G0987_v1.md#equal) | The truncated integral and lower bound for the restricted supremum in (4). |
| dependency | [Unequal intensities](Yin_C_G0987_v1.md#unequal) | Symmetric restriction, change of weights and direction of the partition ratio in (5). |
| support | [Moment tests](Yin_C_G0987_v1.md#scope) | The two distinct upper estimates left open. |
| dependency | [C987 v3 laws](Yin_C_G0987_v3.md#statement) | Entropy conventions, the single-word conclusion and the three weighted pair experiments. |
| dependency | [Marginal density](Yin_C_G0987_v3.md#weights) | Cutoffs, continuity, maximizers and all three normalization bounds before adapting to joint densities. |
| dependency | [One extra equation](Yin_C_G0987_v3.md#basis) | Support in (6), multiplication matrices, orthogonality and the half-turn construction in (7). |
| dependency | [Single word](Yin_C_G0987_v3.md#binary) | Conditional masks, window restriction and the invertible change in (8) for comparison. |
| dependency | [C933 v89 setting](Yin_C_G0933_v89.md#statement) | Original digit law and uniform random basis condition for comparison only. |
| dependency | [Basis comparison](Yin_C_G0933_v89.md#basis) | Convexity and Haar pushforward for nonsingular integer matrices only. |
| dependency | [C933 v88 setting](Yin_C_G0933_v88.md#statement) | The integral order and normalization of the logarithmic measure. |
| dependency | [Embedding cells](Yin_C_G0933_v88.md#cells) | Norm separation and the number of cells per real component with the radii of v4. |
| support | [R2748](../audits/reviews/Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 tests, endpoint and count estimates, and record application. |
| support | [R2753](../audits/reviews/Yin_R_G2753_v1.md#finding) | Independent coverage of the v3 single equation, binary shifts and weights. |
| support | [R2038](../audits/reviews/Yin_R_G2038_v1.md#finding) | Independent coverage of the basis averaging and product Haar argument. |
| support | [R2035](../audits/reviews/Yin_R_G2035_v1.md#finding) | Independent coverage of the v88 weighted support count. |
| support | [Record reduction](Yin_C_G0933_v35.md#records) | Strict decreases, irreducibility, units and the reciprocity threshold in v1. |
| support | [Critical pressure](Yin_C_G0933_v136.md#statement) | Fixed-polynomial length supremum and total logarithmic measure in the accepted v1 application. |
| support | [Volume conventions](Yin_C_G0986_v1.md#count) | Reciprocal input, length, discriminant root and the matrix of powers in v1. |
| support | [Volume notation](Yin_C_G0986_v2.md#statement) | Identification of the log covolume with half the log Gram determinant. |
| support | [Volume estimate](Yin_C_G0986_v2.md#growth) | Upper bound of (1) with discriminant root at least one. |
| support | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict multiplicative threshold in the v1 record reduction. |
| support | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Author version, Section 1, Corollary 2 on page 4, total measure in the optional length example of v1. |
| review | [R2759](../audits/reviews/Yin_R_G2759_v1.md#finding) | Independent review of the finite laws, inverse choices, count bounds and asymptotic statements, including the same text with LF endings. |

## Current assessment

[Selected decision](#decision-samples)
