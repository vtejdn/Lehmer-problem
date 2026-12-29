---
author: Yin
---

# Exact lengths and localized returns in the two-equation shift test

For a signed return chosen uniformly at an even length \(k\sim a=n\mu\), what is the probability of another return after independent short shifts?
In the [shrinking record setting of v1](Yin_C_G0987_v1.md#records) it is \(2^{-k}e^{o(k)}\) for three distinct equally likely shifts and for the displacement obtained from two independent fair binary moves with the same nonzero step.
Returns supported on about half the positions already give the full exponential rate.
They can pass all interval counts, but their contribution becomes exponentially small when we require the low signing count of the [unequal-intensity test of C987 v1](Yin_C_G0987_v1.md#statement).

On 29 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher assigned the [inverse shift question in S63](../strategies/Yin_S_G0063.md#reverse), pointing out that at intensity \(2\mu\) the small neighborhood of the origin on the two tori favors length \(2a\), and asked about coefficient extraction and spatially distributed shorter windows.
I combine even powers on the [ellipsoids of v1](Yin_C_G0987_v1.md#records) with the [random basis comparison of v4](Yin_C_G0987_v4.md#basis), here using several independent copies of one extra equation on the same word.
The [field estimates of v1](Yin_C_G0987_v1.md#counts) control positions and the [inverse experiment of v4](Yin_C_G0987_v4.md#targets) measures how much of a shift can be recovered.

<a id="statement"></a>
## The coefficient at every even length of order \(a\)

Use the [shrinking strict records of v1](Yin_C_G0987_v1.md#records), with root \(\alpha\) of degree \(d\), total logarithmic Mahler measure \(\mu\to0\), \(I=\{0,\ldots,n-1\}\), \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).
In particular \(\alpha\) is a unit of infinite order.
In the ascending power basis of \(O=\mathbb Z[\alpha]\) write \(v_j=\alpha^j\) for all integers \(j\).
Use natural logarithms and the [notation of v1](Yin_C_G0987_v1.md#statement) for the partition function \(Z(t)\), law \(\mathbb P_t\), pressure error \(E\to0\), signing count \(S(J)\), position counts \(N_A(J)\) and repetitions \(q(J)\).
Thus each ordered signed return \(W=(J,s)\) of length \(K\), with \(j_i\in I,\ s_i=\pm1\), satisfies
\[
           \sum_i s_i\alpha^{j_i}=0,\qquad
           w_t(W)=\frac{(t/2)^K}{K!},\qquad \mathbb P_t(W)=w_t(W)/Z(t).
\]
Different occurrences are distinguishable.
We use \(\log Z(\mu)\le Ea\).

Take a finitely supported law in \(O\) with each atom of mass at most \(1/2\).
For independent samples \(u_i\) of this law put
\[
                 f(W)=\Pr\left(\sum_i u_i s_i\alpha^{j_i}=0\mid W\right).
\]
The samples are independent of \(W\) at fixed length.
For lower bounds assume that every possible value has a representation
\[
       u=\sum_{|h|\le H_*} b_h\alpha^h,\qquad b_h\in\mathbb Z,\qquad
       \sum_h |b_h|\le B_*,\qquad H_*=o(n),                            \tag{1}
\]
where \(B_*\) is fixed.
Here \(H_*\) is a nonnegative integer.
All parameters and laws are specified before sampling.

For a fixed integer \(b\ge1\) define
\[
 C_b(k)=\sum_{W:\ K=k} w_{b\mu}(W) f(W)^{b-1},\qquad
 \mathcal I(x)=x\log x-x+1,\qquad
 \mathcal I_+(x)=\mathcal I(\max(1,x))
\]
with \(f^0=1\).
Under (1), uniformly for even \(k\) with \(k/a\) in a compact subinterval of \((0,\infty)\),
\[
 \begin{aligned}
 \log C_b(k)&=-ba\mathcal I_+\big(k/(ba)\big)+o(a),\\
 -\log\mathbb E_{\mathbb P_t}\big[f(W)^{b-1}\mid K=k\big]
   &= k\log b+ba\mathcal I_+\big(k/(ba)\big)-a\mathcal I_+(k/a)+o(a)
                       \qquad(t>0).
 \end{aligned}                                                         \tag{2}
\]
In particular at \(k\sim a\) the first and second moments of \(f\) have rates \(\log 2\) and \(\log 3\) per term respectively.
These are rates for averages before taking the logarithm.

<a id="basis"></a>
## Several equations on the same return

For \(T\subseteq I\) let \(Z_T(t)\) restrict the positions in \(Z(t)\) to \(T\), and write
\[
 F_{b,T}(t)=\sum_{W:\ J\in T^K}w_t(W)f(W)^{b-1}.
\]
Without (1) we have
\[
             F_{b,T}(b\mu)\le Z_T(\mu)^b\le Z(\mu)^b.                   \tag{3}
\]
To see this, write \(A_u\) for the integral matrix of multiplication by \(u\) and \(G_T(x)=\sum_{j\in T}\cos(2\pi v_j^{\mathsf T}x)\).
For a vector \(\mathbf u=(u_1,\ldots,u_{b-1})\) of independent copies of the multiplier put
\[
    X_{\mathbf u}=x_0+\sum_{\ell=1}^{b-1}A_{u_\ell}^{\mathsf T}x_\ell,
    \qquad G_{b,T}(x)=\mathbb E_{\mathbf u}G_T(X_{\mathbf u}).
\]
On \(b\) copies of \(\mathbb T^d\) with product Haar probability, expansion and orthogonality give
\[
             F_{b,T}(t)=\int e^{tG_{b,T}(x)}\,dx .
\]
Each occurrence draws a fresh vector in the expansion, enforcing the original return and \(b-1\) independent tests.
Absolute convergence follows from the majorant \(e^{|t||T|}\).

For each coordinate draw a pair of distinct values with both marginals equal to the multiplier law, independently across coordinates.
As in [v3](Yin_C_G0987_v3.md#basis), place the atoms in consecutive half-open intervals of their masses on the circle and read at a uniform point and its antipode.
Use the vector of first values and its \(b-1\) variants obtained by changing just one coordinate to the second value.
Each vector has the required product law.
The \(b\) arguments \(X_{\mathbf u}\) so obtained are jointly Haar for any realization of the pairs.
Subtracting the initial argument from each variant gives multiplication transposes for nonzero differences in separate coordinates.
These matrices are invertible over \(\mathbb Q\), so the total integral matrix is nonsingular and induces a surjection on the product torus.
Jensen's inequality applied to the exponential of the sum of the \(b\) cosine sums now gives (3).
The last comparison uses positivity of the series.

For \(\tau\ge1\), the bound \(G_{b,I}\le n\) gives
\[
             C_b(k)\tau^k\le F_{b,I}(\tau b\mu)
                         \le e^{ba(\tau-1)+bEa}.
\]
Take \(\tau=\max(1,k/(ba))\) for the upper bound in (2).

<a id="even"></a>
## Extracting even coefficients on shorter intervals

For an interval \(T\) of length \(L\ge d\), a common translation of all labels preserves both the return and every extra equation.
Use \(T=\{0,\ldots,L-1\}\).
For even \(l\) with \(l/L=O(\mu)\) and \(L\) tending to infinity, the part of \(F_{b,T}(b\mu)\) of length \(l\) satisfies
\[
 \log\left(\frac{(b\mu)^l}{l!}\int G_{b,T}(x)^l\,dx\right)
 \ \ge\ l\log(b\mu L)-\log(l!)-b\mu L
              -O\big(d\log(2n)+\mu H_*\big).                            \tag{4}
\]
The error depends on the fixed bounds for \(b,B_*\) and \(l/(\mu L)\).

Indeed use the [ellipsoid estimate of v1](Yin_C_G0987_v1.md#records) on \(L+2H_*\) consecutive powers in each coordinate.
The shift to powers indexed from \(-H_*\) through \(L-1+H_*\) preserves Haar measure since multiplication by \(\alpha^{-H_*}\) is unimodular.
In each coordinate the phases on this range have real representatives with sum of squares at most \(1/16\) on a set of measure at least
\[
             \exp\big(-(L+2H_*)\mu-O(d\log(2n))\big).
\]
For \(X_{\mathbf u}\) the \(L\) phases therefore have representatives of Euclidean norm at most \((1+(b-1)B_*)/4\) by (1) and the triangle inequality for translated subvectors.
On the product set \(G_{b,T}\ge L-O(1)\) by \(1-\cos z\le z^2/2\).
The even power is nonnegative everywhere, so integrating on this set and using \(l/L=O(\mu)\) proves (4).

Take \(L=\min(n,\lfloor k/(b\mu)\rfloor)\), which is comparable to \(n\), and \(l=k\).
Using \(\log(k!)=k\log k-k+O(\log(2+k))\) by integral comparison gives a lower bound of
\[
               -b\mu L\mathcal I\big(k/(b\mu L)\big)-o(a).
\]
For \(k<ba\) the chosen length gives \(b\mu L=k+O(\mu)\), and for \(k\ge ba\) it gives \(L=n\).
This proves the first line of (2).
The second follows by dividing \(C_b(k)\) by \(b^k C_1(k)\), since the conditional law given length is uniform.
No parity assertion for odd lengths is needed.

<a id="positions"></a>
## Passing prescribed counts on many intervals

Use the rate \(r\to0\) and \(\lambda=e^{r^4}\) of [v1, (3)](Yin_C_G0987_v1.md#statement).
For a family \(\mathcal A\) of subsets of \(I\) and a positive integer \(g\) suppose
\[
  E+\mu+\frac{g(d\log(2n)+\mu H_*)}{a}=o(r^{24}),\qquad
                   \log(2+|\mathcal A|)=o(r^{20}g).                    \tag{5}
\]
These imply the rate condition of v1.
For example one may take \(n=d^9,\ g=d^2\), bounded \(H_*\), all intervals for \(\mathcal A\) and \(r\) tending to zero sufficiently slowly, by the [degree bound used in v1](Yin_C_G0987_v1.md#records).
Fix any even \(k\) with \(|k-\lambda a|\le r^{10}a\).
We will construct a set \(T\) of \((1/2+o(1))n\) positions in at most \(g\) intervals and a collection \(\mathcal W\) of signed returns on \(T\) of length \(k\) with
\[
 \begin{gathered}
    q(J)\le r^{10}a,\qquad
    |N_A(J)-\lambda\mu\#A|\le 3r^{10}a\qquad(A\in\mathcal A),\\
    \log\sum_{W\in\mathcal W} w_{2\mu}(W)=\mu|T|+o(r^{20}a),\qquad
    \log\sum_{W\in\mathcal W} w_{2\mu}(W)f(W)=o(r^{20}a).
 \end{gathered}                                                        \tag{6}
\]
The collection can be chosen independently of the law in (1) with the prescribed bounds.

Partition the first \(gL\) positions into \(g\) consecutive blocks of length \(L=\lfloor n/g\rfloor\).
Select \(m=\lfloor pg\rfloor\) blocks, with \(p=k/(2a)\), and let \(T\) be their union.
We can arrange
\[
      \big|\#(A\cap T)-p\#A\big|=o(r^{10}n)\qquad(A\in\mathcal A).     \tag{7}
\]
For a proof initially select each block independently with probability \(p\).
Writing \(\xi\) for the selection indicator, for any real \(z\) we have
\(\mathbb E e^{z(\xi-p)}\le e^{z^2/2}\).
Indeed taking an independent \(\xi'\) and using Jensen gives an upper bound \(\mathbb E e^{z(\xi-\xi')}\le\cosh z\le e^{z^2/2}\).
For each \(A\) weight the indicators by the fractions of their blocks in \(A\), all in \([0,1]\).
The probability of an absolute deviation exceeding \(\eta g\) from the mean is then at most \(2e^{-\eta^2 g/2}\) by applying the exponential bound with both signs of \(\eta\).
Include \(I\) among the tests.
By (5) we can choose \(\eta=o(r^{10})\) making the union bound tend to zero.
Adjusting at most \(\eta g+1\) selections achieves the exact number \(m\).
The omitted tail has fewer than \(g\) positions and
\[
             \frac1g+\frac gn=o(r^{20}),\qquad
             2\mu|T|=k+o(r^{20}a).                                    \tag{8}
\]
This proves (7).

Assign even lengths \(l_i\) to the \(m\) selected blocks with sum \(k\) and \(|l_i-k/m|\le2\) by distributing the \(k/2\) pairs as evenly as possible.
First require the prescribed lengths and a scalar return separately on each block.
For the lower bound with \(f\) require also the second equation separately on each block.
All order-preserving interleavings are allowed.
The factor \(k!/\prod_i l_i!\) for these interleavings turns the total weight into the product of the separate weights, since positions determine the blocks and the multiplier choices are independent.

Write \(D_T=\mu|T|\).
The conditions in (5) imply \(L\ge d\) eventually, \(L\to\infty\), and \(l_i/(\mu L)=2+o(1)\) uniformly.
By (4) for \(b=2\), and for \(b=1\) with the scalar weight multiplied by \(2^{l_i}\), the two lower bounds for the logarithms are
\[
 \begin{array}{c|c}
 \text{weight} & \text{lower bound}\\ \hline
 w_{2\mu} & D_T-\sum_i 2\mu L\,\mathcal I(l_i/(2\mu L))-o(r^{24}a)\\
 w_{2\mu}f & -\sum_i 2\mu L\,\mathcal I(l_i/(2\mu L))-o(r^{24}a).
 \end{array}
\]
The sum of factorial errors is \(O(g\log(2n))\).
By (8) and \(g/a=o(r^{24})\) each argument of \(\mathcal I\) is \(1+o(r^{20})\).
The total loss from this sum is \(o(r^{20}a)\).
Corresponding upper bounds even without the separate equations or prescribed lengths follow from
\[
           Z_T(2\mu)\le e^{D_T} Z_T(\mu)\le e^{D_T+Ea},\qquad
           F_{2,T}(2\mu)\le e^{2Ea}.                                  \tag{9}
\]

Impose now the two count restrictions of (6), defining \(\mathcal W\) by these and the separate scalar returns with the assigned lengths.
Under either law normalized by its full partition function in (9), the [field argument of v1](Yin_C_G0987_v1.md#counts) gives
\[
 \begin{aligned}
 \Pr(N_A>2\mu|T\cap A|+za)&\le e^{-c z^2a} \qquad(0<z\le1),\\
 \Pr(q(J)\ge 2l)&\le (2e\mu a/l)^l \qquad(l\ge1)
 \end{aligned}
\]
for an absolute \(c>0\).
Indeed each label in the exponent has coefficient bounded above by one in absolute value before multiplication by its field, also after averaging over the multiplier.
Increasing the fields or differentiating them thus gives the same exponential and falling factorial bounds as in v1, with intensity \(2\mu\) on \(T\).
In particular the bound for \(l\) disjoint repeated pairs is \((|T|(2\mu)^2/2)^l/l!\).
Use \(z=r^{10}/2\) for each set and its complement in \(I\), and \(l=\lfloor r^{10}a/2\rfloor\).
On \(K=k\) these upper count bounds imply the two-sided bounds in (6) by (7), (8) and the restriction on \(k\).
By (5) the discarded weight is at most \(e^{-c' r^{20}a}\) times the corresponding full partition function for some \(c'>0\).
Comparing with the block lower bounds proves (6).

<a id="distinguish"></a>
## Counts that detect the missing positions

The family of all unions of the \(g\) given blocks costs only \(g\log 2\) in the logarithm of its cardinality and contains \(T\) itself.
For that set the count in (6) would be \(k\), whereas \(\lambda\mu |T|\sim a/2\).
A single larger family also detects unknown interval endpoints.
Partition \(I\) into \(32g\) cells of lengths differing by at most one, and test all unions of cells.
Any union of at most \(g\) intervals is covered by such a test set with at most \(2g\lceil n/(32g)\rceil\) extra positions by including cells meeting its endpoints.
Thus for \(k\sim a\) these counts exclude every word having all but \(o(a)\) occurrences in a union of at most \(g\) intervals of total length at most \(n/2+o(n)\).
The family still satisfies [v1, (3)](Yin_C_G0987_v1.md#statement) by the first condition of (5).
It need not satisfy the second condition of (5).

<a id="signs"></a>
## Excluding localized contributions by the signing count

There is a test independent of the particular collection of sets used in (6).
Take \(k\sim a\), of either parity, and a prescribed family \(\mathcal T\) of at most \(\exp(o(a))\) sets of size at most \(\rho n\), for fixed \(0<\rho\le1\).
Require all but \(o(k)\) positions of the word to lie in one of these sets and \(\log S(J)\le \sigma k+o(k)\), for fixed \(\sigma\ge0\), with uniform errors.
Call this class of length \(k\) returns \(\mathcal L\).
Then
\[
             \sum_{\mathcal L} w_{2\mu}(W)f(W)
                 \le \exp\left(\frac{k}{2}
                        \left(\log(2e\rho/3)+\sigma\right)+o(k)\right). \tag{10}
\]
In particular for \(\sigma=0\) the contribution is exponentially small for every \(\rho<3/(2e)\).

Indeed even allowing the exceptional labels, the number of ordered unsigned lists per set is at most \((\rho n)^k e^{o(k)}\).
For \(j=o(k)\) exceptions the extra factor is bounded by \(\binom{k}{j}\rho^{-j}=e^{o(k)}\) using \(\binom{k}{j}\le(ek/j)^j\) for \(j>0\).
Counting the signings and using \(k\sim a\) gives
\[
                 \sum_{\mathcal L} w_{2\mu}(W)
                        \le \exp\big(k(1+\log\rho+\sigma)+o(k)\big).
\]
On the other hand
\[
            \sum_{K=k} w_{2\mu}(W)f(W)^2
                  \le(2/3)^k F_{3,I}(3\mu)\le(2/3)^k e^{3Ea}
\]
by (3).
Cauchy–Schwarz proves (10).

For (6) even the family of all unions of at most \(g\) intervals has logarithmic cardinality \(O(g\log(2n))=o(a)\).
By (10), for every fixed \(0\le\sigma<\log 3-1\) the part with \(\log S(J)\le \sigma k\) contributes exponentially little to its second sum, since \(|T|/n\to1/2\).
Here one can take \(\rho>1/2\) sufficiently close to \(1/2\).
For the [unequal-intensity pairs of v1](Yin_C_G0987_v1.md#statement) in \(\mathcal H\) the longer word has \(k\sim a\) and its signing count is at most the combined signing count, since one can keep the shorter signing fixed.
Thus the low signing bound \(\sigma=0\) applies to that longer word.
For even \(k\sim a\), (2) also converts (10) at \(\sigma=0\) into an exponentially improved upper bound on \(\mathbb E_{\mathbb P_t}[f(W)1_{\mathcal L}\mid K=k]\) over \(2^{-k}\) when \(\rho<3/(2e)\).

<a id="inverse"></a>
## Actual shift uncertainty on the constructed returns

Let \(P\) be uniform on \(\mathcal W\) in (6).
Under \(P\),
\[
             \log S(J)=(\log 2-1/2)k+o(k)
                        \quad\text{in probability}.                   \tag{11}
\]
For the lower tail below \(k\log 2-D_T-z\), count at most \(|T|^k\) unsigned lists and at most \(2^k e^{-D_T-z}\) signings per list.
Their total scalar weight at \(2\mu\) is at most \(e^{D_T-z}\) by \((2D_T)^k/k!\le e^{2D_T}\).
For the upper tail use
\[
        \sum_{K\ge0}\sum_{J\in T^K,\ s\in\mathcal S(J)}
                  w_{2\mu}(W)2^{-K} S(J)= Z_T(\mu)^2 .
\]
This sums over all lengths and follows from [the two-signing identity of v1](Yin_C_G0987_v1.md#weights).
Above \(k\log 2-D_T+z\) the scalar weight at length \(k\) is therefore at most \(e^{D_T+2Ea-z}\).
Taking \(z\) any positive constant times \(k\) and dividing by the scalar weight in (6) proves (11).

Use the [entropy conventions of v3](Yin_C_G0987_v3.md#statement), including \(h_2(p)=-\log\sum_z p(z)^2\).
Take any displacement law \(\pi\) on integers in \([-H_*/2,H_*/2]\) with every atom of mass at most \(1/2\).
Let \(B,B'\) be two independent lists of \(k\) independent samples from \(\pi\), independent of \(W\).
Set
\[
 \begin{aligned}
 Y&=((j_i+B_i)_i,s),&
 U&=\sum_i s_i\alpha^{j_i+B_i},&
 V&=\sum_i s_i\alpha^{j_i+B_i-B_i'},\\
 p_W&=\mathcal L(U\mid W),&
 q_Y&=\mathcal L(V\mid Y).
 \end{aligned}
\]
Here \(\mathcal L(\cdot\mid\cdot)\) denotes conditional law.
Let \(q_Y^*(0)\) be the probability under the fresh inverse mask that the recovered word belongs to \(\mathcal W\).
In particular \(q_Y^*(0)\le q_Y(0)\).
Then
\[
 \begin{aligned}
 \mathbb E h_2(p_W),\quad H(U\mid W),\quad
 \mathbb E h_2(q_Y),\quad H(V\mid Y)
             &\quad\text{all equal } k/2+o(k),\\
 H(Y)-H(W),\quad \mathbb E[-\log q_Y^*(0)],\quad
                       \mathbb E[-\log q_Y(0)]
             &\quad\text{all equal } k/2+o(k),\\
 H(B\mid Y)&= k H(\pi)-k/2+o(k).
 \end{aligned}                                                        \tag{12}
\]
For example this holds for the uniform law on \(0,h,2h\) and for the sum of two independent uniform moves on \(0,h\), for any fixed nonzero \(h\) with \(4|h|\le H_*\).
For the latter law \(B\) records the total displacement at each term.

To prove (12), let \(D,E',J'\) be independent samples from \(\pi\).
For the three variables \(R\) below the corresponding choice of multiplier gives \(f(W)=\mathbb E[e^{-R}\mid W]\), as in [v4](Yin_C_G0987_v4.md#targets).
\[
 \begin{array}{c|c}
 R & u\\ \hline
 h_2(p_W)& \alpha^D-\alpha^{E'}\\
 h_2(q_Y)& \alpha^D(\alpha^{-E'}-\alpha^{-J'})\\
 -\log q_Y(0)& \alpha^{D-E'} .
 \end{array}
\]
Fixing the other samples and varying \(D\) in the first and third rows or \(E'\) in the second gives distinct values for distinct displacements.
Each law satisfies the atom bound.
By (3) and the scalar weight of \(\mathcal W\) in (6), \(\mathbb E e^{-R}\le\exp(-D_T+o(k))\) for all three rows.
Thus \(\mathbb E R\ge D_T-o(k)\).

For either sum, each selected block contributes a signed sum of at most \(k\) powers on an interval of length \(L+2H_*\).
For \(V\) at fixed \(Y\), use any possible original word to assign each occurrence to a block.
All fresh inverse choices then lie within that enlargement of its assigned block.
By the [embedding cell count in v4](Yin_C_G0987_v4.md#size), translating the block first, the logarithm of each block's support size is bounded by
\[
                    (L+2H_*)\mu+d\log(8(1+k)).
\]
Multiplying the support sizes over the \(m\) selected blocks bounds the logarithm for the whole sum by \(D_T+o(k)\) using (5).
Together with \(h_2\le H\) this gives the first line of (12).

Finally uniformity on \(\mathcal W\), (6), (8) and the factorial estimate give
\[
 \begin{aligned}
 H(W)&=\log|\mathcal W|=D_T+\log(k!)-k\log\mu+o(k)
                   =k\log(2|T|)-D_T+o(k),\\
 H(Y)&\le k\log\big(2m(L+2H_*)\big)=k\log(2|T|)+o(k).
 \end{aligned}
\]
Given \(Y\), the posterior of \(B\) is exactly \(\pi^{\otimes k}\) conditioned on recovering a word of \(\mathcal W\), since every such word has the same prior probability and the shift is invertible at a fixed mask.
Consequently
\[
 \begin{aligned}
   D_T-o(k)&\le \mathbb E[-\log q_Y(0)]
         \le\mathbb E[-\log q_Y^*(0)]\\
     &=k H(\pi)-H(B\mid Y)=H(Y)-H(W)\le D_T+o(k).
 \end{aligned}
\]
The first equality averages the log ratio of posterior to prior, and the next uses the entropy chain rule on \((W,B)\) and \((Y,B)\).
Now \(D_T=k/2+o(k)\), proving (12).

<a id="scope"></a>
## What the length restriction leaves open

The scalar probability of \(\mathcal W\) conditional on its length is
\[
      \frac{2^{-k}\sum_{\mathcal W} w_{2\mu}(W)}{C_1(k)}
                      =\exp\big(-(\log 2-1/2)k+o(k)\big)
\]
by (2) and (6).
The second sum in (6) shows how these rare returns can still realize the exponential rate for the average extra equation.
This applies also to the direct zero test with multiplier \(\alpha^D\).
The statement about inverse uncertainty in (12) is for the constructed law, and (10) rules out this particular source of large contributions under the signing cutoff.
A word with few signings whose labels spread beyond the prescribed small supports still requires a separate estimate.
Thus the argument leaves open whether the [weighted moments in v1](Yin_C_G0987_v1.md#scope) can be excluded for powers.

## Assessment history

### Decision lengths

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:00 |
| status | proved |
| reason | I accept the coefficient rates, the construction on many short intervals, the signing restriction and the inverse entropy identities. Positivity at even lengths provides the lower bounds, while the second moment in the additional equation excludes small prescribed supports under the signing cutoff. Widely dispersed lists with few signings remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact lengths](#statement) | All shrinking records in the stated regime, finite multiplier laws, fixed \(b\ge1\), uniform even lengths on compact ratio ranges, both lines of (2) and every \(t>0\), together with the prescribed count, signing and entropy statements (3)–(12) at their indicated ranges. |
| argument | [Several equations](#basis) | Every subset and admissible atom law without (1), fresh occurrences, product Haar, (3) and the upper tilt. |
| argument | [Even coefficients](#even) | Translations, ellipsoids, uniform error in (4), shorter intervals, rounding and both normalizations. |
| argument | [Prescribed counts](#positions) | Every family and positive block count in (5), the example, each allowed even length, common collection, (6)–(9) and both exceptional weights. |
| argument | [Detecting families](#distinguish) | Known blocks, arbitrary endpoints, exceptional occurrences and the two family budgets. |
| argument | [Signing cutoff](#signs) | Either parity in (10), uniform errors, both strict thresholds, the longer color and conditioning for even lengths. |
| argument | [Inverse experiment](#inverse) | Both signing tails in (11), all admissible displacement laws and examples, collision and zero probabilities, support and posterior equalities in (12). |
| argument | [Scope](#scope) | Conditional rarity, direct zero rate, signing restriction and the remaining moment questions. |
| dependency | [C987 v1 laws](Yin_C_G0987_v1.md#statement) | Ordered returns, pressure, rate, repetitions, signings and the unequal-intensity event. |
| dependency | [Strict records](Yin_C_G0987_v1.md#records) | Power basis, record hypotheses, degree bound, critical pressure and ellipsoid volume. |
| dependency | [Two signings](Yin_C_G0987_v1.md#weights) | Interleaving and equal-intensity list weights in (7) restricted to \(T\). |
| dependency | [Field bounds](Yin_C_G0987_v1.md#counts) | Exponential and factorial estimates, disjoint pairs and family costs. |
| support | [Moment tests](Yin_C_G0987_v1.md#scope) | The two distinct upper estimates left open. |
| dependency | [C987 v3 entropies](Yin_C_G0987_v3.md#statement) | Conditional entropy convention and relation of collision and Shannon entropies. |
| dependency | [Half-turn coupling](Yin_C_G0987_v3.md#basis) | Distinct marginals at the atom threshold, integral matrices and Haar comparison. |
| support | [C987 v4 experiment](Yin_C_G0987_v4.md#statement) | Original rank condition, observed words and independent fresh inverse choices for comparison. |
| support | [Random basis](Yin_C_G0987_v4.md#basis) | Convexity and full-rank integral map method for comparison. |
| dependency | [Targets](Yin_C_G0987_v4.md#targets) | Shared forward mask for the inverse collision and separate zero test. |
| dependency | [Support](Yin_C_G0987_v4.md#size) | Translation, per-embedding radii, cell count and entropy upper bound. |
| review | [R2766](../audits/reviews/Yin_R_G2766_v1.md#finding) | Independent check of both coefficient bounds, the spatial tests, the cutoff and the inverse law, including the distinction between repeated equations on one word and independent words. |

## Current assessment

[Selected decision](#decision-lengths)
