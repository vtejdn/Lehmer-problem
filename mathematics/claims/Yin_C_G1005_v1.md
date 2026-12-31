---
author: Yin
---

# Bounded means of squared divided differences force signed powers at small height

<a id="origin"></a>
## Recovering one element from another on the full orbit

I proposed the comparison of divided differences as the strategy delegate for Sheng Yin and began this proof as the research delegate at 2026-12-30T22:45 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a lower power of a record root can be recovered from a higher one with bounded mean square of the slopes between conjugates.

The [local determinant in C901 v4](Yin_C_G0901_v4.md#determinant) uses a derivative on the diagonal at powered nodes, and [C345 v1010](Yin_C_G0345_v1010.md#statement) bounds the degree and cost of rational functions recovering a lower power.
Here we use only the off-diagonal entries and allow separate positive rescalings of the rows and columns.
The polynomial discriminant controls how many indices these rescalings can suppress.
Equidistribution then detects the variation of the second element in short arcs of the first.
The [inversion test](#inversion) leaves an upper estimate on strict records open.

<a id="statement"></a>
## Rigidity of the rescaled divided differences

Use natural logarithms and write \(\log^+ t=\max(0,\log t)\) and \(\log^- t=\max(0,-\log t)\) for \(t>0\), with \(\log^+0=0\).
For \(F(X)=A\prod_i(X-z_i)\ne0\) put \(m(F)=\log|A|+\sum_i\log^+|z_i|\), counting multiplicities.
For an algebraic number \(z\ne0\) with primitive integer minimal polynomial \(F_z\) of positive leading coefficient, use the [absolute logarithmic Weil height of Smy08, (3)–(5)](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 h(z)=\frac{m(F_z)}{\deg F_z}
 =\frac{1}{[K:\mathbb Q]}\sum_v [K_v:\mathbb Q_v]\log^+|z|_v .
\]
Here \(K\) is any number field containing \(z\), and the absolute values extend the usual ones on \(\mathbb Q\), with \(|p|_v=p^{-1}\) above \(p\).
At infinity the local degrees count each complex pair twice.
The product formula gives \(h(z^{-1})=h(z)\), and the local formula gives \(h(zw)\le h(z)+h(w)\) and \(h(z^j)=|j|h(z)\) for nonzero algebraic \(z,w\) and \(j\in\mathbb Z\).

Let \(x,y\ne0\) be algebraic numbers with \(K=\mathbb Q(x)=\mathbb Q(y)\) of degree \(d\ge2\).
Use the same enumeration \(\sigma_1,\ldots,\sigma_d\) of all embeddings of \(K\) into \(\mathbb C\) to set \(x_i=\sigma_i(x)\) and \(y_i=\sigma_i(y)\).
Both lists have distinct entries.
Define
\[
 L_{ij}=\frac{y_i-y_j}{x_i-x_j}\quad(i\ne j),\qquad
 \mathcal E(x,y)=
 \inf_{\substack{a_i,b_i>0\\ \prod_i a_i=\prod_i b_i=1}}
 \frac1{d^2}\sum_{i\ne j} a_i b_j |L_{ij}|^2 .                         \tag{1}
\]
The sum uses ordered pairs.
The two weight vectors may depend on all the data and may distinguish conjugate embeddings.

**Rigidity.**
For every sequence \((x_n,y_n)\) as above, with fields and degrees allowed to vary, assume
\[
 d_n\longrightarrow\infty,\qquad h(x_n)+h(y_n)\longrightarrow0,
 \qquad \limsup_{n\to\infty}\mathcal E(x_n,y_n)<\infty .
\]
There are integers \(J\ge1\) and \(n_0\) such that for every \(n\ge n_0\) one has
\[
 y_n=\epsilon_n x_n^{k_n},\qquad
 \epsilon_n\in\{1,-1\},\quad k_n\in\mathbb Z,\quad 1\le |k_n|\le J .       \tag{2}
\]
The assertion allows nonintegral generators.

**Strict records.**
Let \(\mathfrak m_d\) be the least positive \(m(F)\) among nonzero integer polynomials of degree at most \(d\).
Consider any sequence of monic \(P\in\mathbb Z[X]\) of degree \(d\) with
\[
             0<\mu=m(P)=\mathfrak m_d<\mathfrak m_{d-1},
             \qquad \mu\longrightarrow0 .
\]
For any choice of root \(\alpha\) of each \(P\) and any integers \(1\le j<q\) varying along the sequence,
\[
       q\mu/d\longrightarrow0
       \quad\Longrightarrow\quad
       \mathcal E(\alpha^q,\alpha^j)\longrightarrow\infty .             \tag{3}
\]
In particular, writing \(\alpha_i\) for the conjugates of \(\alpha\) on the tail where \(P\) is irreducible, one has
\[
 \inf_{\substack{a_i,b_i>0\\ \prod_i a_i=\prod_i b_i=1}}
 \frac1{d^2}\sum_{i\ne j}\frac{a_i b_j}{|\alpha_i+\alpha_j|^2}
 \longrightarrow\infty .                                             \tag{4}
\]

<a id="weights"></a>
## Control of the two weight vectors

Suppress the sequence index in the proof of (2).
For all sufficiently large indices choose admissible weights in (1) giving a value at most a fixed \(C<\infty\).
This only uses the defining approximation property of the infimum.
All the following weight estimates hold simultaneously for every such choice.

Let \(A_y\) be the leading coefficient of \(F_y\).
The [polynomial discriminant formula in Smy08, §9](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) gives
\[
 0\le \log|\operatorname{disc} F_y|
   =(2d-2)\log A_y+\sum_{i\ne j}\log|y_i-y_j|,
\]
since the discriminant is a nonzero integer.
For the integrality, take the integer matrix of coefficient columns of \(X^kF_y\) for \(0\le k<d-1\) and \(X^\ell F_y'\) for \(0\le\ell<d\), in degrees zero through \(2d-2\).
Its highest degree row is divisible by \(A_y\).
Reduce the second group of columns modulo \(F_y\) over \(\mathbb Q\) by subtracting combinations of the first group.
The first group contributes a triangular block with diagonal \(A_y\) in degrees \(d\) through \(2d-2\).
The remaining block is multiplication by \(F_y'\) in the quotient, diagonalized over \(\mathbb C\) by evaluation at the distinct roots.
Thus the absolute determinant is \(A_y^{d-1}\prod_i |F_y'(y_i)|=A_y|\operatorname{disc} F_y|\), proving the assertion.
For \(z=x,y\) the inequality \(|z_i-z_j|\le 2\max(1,|z_i|)\max(1,|z_j|)\) yields
\[
 \sum_{i\ne j}\log^+|z_i-z_j|
 \le d(d-1)\log 2+2(d-1)\sum_i\log^+|z_i|.
\]
Consequently
\[
 \begin{aligned}
 \sum_{i\ne j}\log^-|y_i-y_j|
 &\le (2d-2)\log A_y+\sum_{i\ne j}\log^+|y_i-y_j|\\
 &\le d(d-1)(\log 2+2h(y)),\\
 \sum_{i\ne j}\log^-|L_{ij}|
 &\le d(d-1)(2\log 2+2h(x)+2h(y)).
 \end{aligned}                                                       \tag{5}
\]
The term \(\log A_y\) accounts for the finite places in the estimate for \(y\).

Write \(u_i=\log a_i\) and \(v_i=\log b_i\), so \(\sum_i u_i=\sum_i v_i=0\).
For \(i\ne j\),
\[
 (u_i+v_j)_+\le \log^+(a_i b_j |L_{ij}|^2)+2\log^-|L_{ij}|,
 \qquad t_+=\max(t,0).
\]
Since \(\log^+ t\le t\), (1) and (5) bound the sum of these positive parts by \(O_C(d^2)\) once both heights are at most one.
The sum of \(u_i+v_j\) over all ordered pairs with \(i\ne j\) vanishes.
Thus \(S=\sum_{i\ne j}|u_i+v_j|=O_C(d^2)\).
The signed row and column sums are \((d-1)u_i-v_i\) and \((d-1)v_i-u_i\), respectively.
The triangle inequality gives
\[
 (d-1)\sum_i |u_i|\le S+\sum_i |v_i|,\qquad
 (d-1)\sum_i |v_i|\le S+\sum_i |u_i|.
\]
Adding and dividing by \(d-2\) for \(d\ge3\) gives a constant \(K_C>0\) such that
\[
                   \sum_i (|u_i|+|v_i|)\le K_C d .                    \tag{6}
\]

<a id="phases"></a>
## The possible limits of the angular averages

Assume (2) fails.
Pass to a subsequence whose \(r\)-th term admits no representation in (2) with \(1\le |k|\le r\).
This is possible since every fixed exponent bound fails arbitrarily late.
Degree growth also excludes \(y=\pm1\).

Write \(\mathbb T=\{z\in\mathbb C:|z|=1\}\), let \(\omega\) be probability arclength there and put
\[
        z_i=x_i/|x_i|,\qquad w_i=y_i/|y_i|.
\]
For each integer \(m\), consider \(yx^m\) along this subsequence.
Enumerate the integers and successively pass to infinite subsequences.
At each step retain a constant root of unity if one occurs infinitely often for this \(m\).
Otherwise every fixed root of unity occurs only finitely often for this \(m\).
A diagonal subsequence, chosen with strictly increasing original indices, preserves each alternative on a tail for the corresponding \(m\).
In the second alternative the sequence is strict in \(\mathbb G_m\), since every proper algebraic subgroup is finite and consists of roots of unity.
Two different exponents in the first alternative would give a fixed nonzero power of \(x\) equal to a fixed root of unity on a tail, contradicting \(d\to\infty\).

We use [Bil97, Theorem 1.1, published edition, pp. 465–467](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) in dimension one with the [existing source inspection](../audits/literature/Bil97/Yin_U001.md#bil97-u001).
That inspection covers the theorem statement and conventions and leaves Bilu's proof unaudited.
For a strict sequence of nonzero algebraic numbers of height tending to zero, its orbit probability measures converge weakly to \(\omega\) on \(\mathbb C^\times\).
Averaging over the embeddings of \(K\) gives the same measure since every embedding of the field generated by the element has the same number of extensions.
Degree growth makes \(x\) strict, so the empirical measures of the \(z_i\) converge weakly to \(\omega\) by continuity of the phase map.
For each fixed \(m\) the height of \(yx^m\) is at most \(h(y)+|m|h(x)\to0\).
In the strict case the bounded continuous phase map therefore gives
\[
                         \frac1d\sum_i w_i z_i^m\longrightarrow0 .
\]

If the exceptional exponent \(m_0\) exists, write \(yx^{m_0}=\zeta\) on its tail.
Our choice of subsequence and \(d\to\infty\) exclude \(\zeta=\pm1\).
At \(m=m_0\) the average is the mean \(c\) of all conjugates of \(\zeta\).
There are at least two distinct conjugates of modulus one, so \(|c|<1\).
Put \(g(z)=c z^{-m_0}\) in this case and \(g=0\) when there is no exceptional exponent.
Then \(\rho=\sup_{\mathbb T}|g|<1\), and for every \(m\in\mathbb Z\),
\[
             \frac1d\sum_i w_i z_i^m\longrightarrow
                         \int_{\mathbb T} z^m g(z)\,d\omega(z).         \tag{7}
\]

<a id="arcs"></a>
## Variation within a fixed partition

By linearity (7) holds with any trigonometric polynomial in place of \(z^m\).
Both sides as functionals of the test function have norm at most one in the supremum norm.
For uniform approximation of continuous functions use the [Fejér kernel in Tao10, proof of Proposition 9](../audits/literature/Tao10/Yin_U001.md#fejer-rate).
Indeed \(R^{-1}|\sum_{j=0}^{R-1}z^j|^2\) is nonnegative with integral one and tends uniformly to zero outside every neighborhood of \(1\) by the geometric sum.
Convolution with it gives trigonometric polynomials converging uniformly by uniform continuity.
Only this qualitative approximation is used.

Fix an integer \(M\ge2\) and partition \(\mathbb T\) into the half-open arcs
\[
 I_s=\{e^{2\pi\mathrm i t}:s/M\le t<(s+1)/M\},
                 \qquad 0\le s<M .
\]
For each arc approximate its indicator from below and above by continuous functions between zero and one whose difference is supported in arbitrarily short neighborhoods of its endpoints.
One can use linear transitions in the angular coordinate inside the arc for the lower function and outside it for the upper function.
The two functions bound the indicator at both endpoints as well.
By weak convergence of the unweighted measures of \(z_i\), the limiting mean of their difference is its integral against \(\omega\).
This controls also the error in the weighted sum in (7) since \(|w_i|=1\), and the limiting integral has the same error bound since \(|g|\le1\).
Shrinking the neighborhoods after taking the sequence limit gives, for \(A_s=\{i:z_i\in I_s\}\),
\[
         |A_s|/d\longrightarrow 1/M,\qquad
         d^{-1}\sum_{i\in A_s} w_i\longrightarrow \int_{I_s}g\,d\omega .
\]
These limits hold simultaneously for the finitely many arcs at this \(M\).

Set \(\kappa=1-\rho^2>0\).
Expanding the squares gives
\[
 \begin{aligned}
 \frac1{d^2}\sum_s\sum_{i,j\in A_s}|w_i-w_j|^2
 &=\frac2{d^2}\sum_s\left(|A_s|^2-\left|\sum_{i\in A_s}w_i\right|^2\right)\\
 &\longrightarrow 2\sum_s\left(M^{-2}-\left|\int_{I_s}g\,d\omega\right|^2\right)
 \ \ge\ \frac{2\kappa}{M}.
 \end{aligned}                                                       \tag{8}
\]
Thus on a tail the unnormalized sum is at least \(\kappa d^2/M\) and every arc has at most \(2d/M\) indices.

<a id="deletion"></a>
## One set of indices for both rescalings

Choose \(\eta=\kappa/32\) and \(\delta=\exp(-2K_C/\eta)\), independently of \(M\).
By (6) at most \(\eta d/2\) indices have \(a_i<\delta\) or \(b_i<\delta\).
Delete their union from both index sets.
For \(t=x,y\) the height formula and \(h(t^{-1})=h(t)\) give
\[
                       d^{-1}\sum_i|\log|t_i||\le2h(t).
\]
For fixed \(M\) the proportion with \(\big||t_i|-1\big|>1/M\) tends to zero, since there \(|\log|t_i||\ge\log(1+1/M)\).
Delete these indices for both elements as well.
At most \(\eta d\) indices in total have been deleted on a tail depending on \(M\).

Every deleted index occurs in at most \(4d/M\) ordered pairs within its arc, counting both positions.
Each summand in (8) before normalization is at most four.
The total loss is at most \(16\eta d^2/M\), so the remaining sum is at least \(\kappa d^2/(2M)\).
The diagonal contributes zero.
For two distinct remaining indices in a common arc,
\[
 \begin{aligned}
 |x_i-x_j|&\le |x_i-z_i|+|z_i-z_j|+|z_j-x_j|\le(2+2\pi)/M,\\
 |y_i-y_j|^2
 &= (|y_i|-|y_j|)^2+|y_i||y_j|\,|w_i-w_j|^2
 \ \ge\ \tfrac14|w_i-w_j|^2 .
 \end{aligned}
\]
Since \(a_i b_j\ge\delta^2\) on these pairs, the selected weights satisfy
\[
 C\ \ge\ \frac1{d^2}\sum_{i\ne j}a_i b_j |L_{ij}|^2
 \ \ge\ \frac{\delta^2\kappa M}{8(2+2\pi)^2} .                         \tag{9}
\]
For every fixed \(M\) this holds eventually with the same \(C,\delta,\kappa\).
Taking \(M\) large enough for the right side to exceed \(C\) gives the contradiction proving (2).

<a id="records"></a>
## Lower powers on strict records

By [C933 v35, (9) and the ensuing descent](Yin_C_G0933_v35.md#records), the failure of the unrestricted positive gap would supply a sequence of strict records as in (3).
The same argument, within the scope checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding), gives \(d\to\infty\) and, on a tail, irreducibility, reciprocity, even degree, constant coefficient one and \(\mathbb Q(\alpha^r)=\mathbb Q(\alpha)\) for every \(r\ge1\).
In particular \(\alpha\) is a nontorsion unit and the powers in (3) generate the same field of degree \(d\).
Their heights are \(q\mu/d\) and \(j\mu/d\), both tending to zero.

If (3) failed, a subsequence would have bounded energy.
Applying (2) along it would give \(\alpha^j=\pm\alpha^{qk}\) for some integer \(k\) at each sufficiently late term.
Squaring and using nontorsion forces \(j=qk\), impossible for \(1\le j<q\).
This proves (3) for every choice of the two exponents in its range.
Taking \(q=2\) and \(j=1\) gives (4) by cancelling \(\alpha_i-\alpha_j\) in each divided difference.
The distinct squares exclude opposite roots.

<a id="dyadic"></a>
## The contribution above two in a small perturbation

Take \(x=\alpha\) on the same hypothetical records and \(y=x+x^2/2^n\) for any positive integers \(n\to\infty\).
All \(|x_i|\) lie in \([e^{-\mu},e^\mu]\) by the unit norm and the definition of \(\mu\), so the \(|y_i|\) tend uniformly to one.
The divided differences are
\[
             \frac{y_i-y_j}{x_i-x_j}=1+\frac{x_i+x_j}{2^n}=1+o(1)
\]
uniformly for \(i\ne j\).
They are nonzero on a tail, so \(y\in\mathbb Q(x)\) has \(d\) distinct images and generates the same field.
With all weights one, (1) gives \(\mathcal E(x,y)\le 1+o(1)\).
For every admissible choice the product of \(a_i b_j\) over \(i\ne j\) is one, since each factor occurs \(d-1\) times.
The arithmetic-geometric mean inequality therefore gives the matching lower bound \((1-1/d)(1-o(1))\).

At each finite place \(v\) one has \(|x|_v=1\).
For \(v\mid2\) the terms of \(y\) have distinct absolute values \(1\) and \(2^n\), giving \(|y|_v=2^n\).
At the other finite places \(|y|_v\le1\).
The degrees above two sum to \(d\), so the finite contribution to \(h(y)\) is exactly \(n\log 2\).
In particular \(y\) cannot be any signed integral power of \(x\).
This calculation shows why the small-height assumption must account for the leading coefficient.

<a id="control"></a>
## Divergence at positive total measure bounded away from zero

For even \(N\ge2\) let \(R_N\) be the minimal polynomial of the real root greater than one of
\[
                  (X-1)(X^{2N-1}-1)-X^N .
\]
Use the [family in C926 v56](Yin_C_G0926_v56.md#control) with [its class of inputs](Yin_C_G0926_v56.md#inverse) and the [scope of R2026](../audits/reviews/Yin_R_G2026_v1.md#finding).
For all sufficiently large even \(N\), these are monic irreducible reciprocal integer polynomials of degrees \(d_N\to\infty\) with \(c_0\le m(R_N)\le3/10\) for an absolute \(c_0>0\).
Every positive power of a root \(\beta_N\) has degree \(d_N\).
In particular \(h(\beta_N)=m(R_N)/d_N\to0\).
The proof of (3) with \(x=\beta_N^2\) and \(y=\beta_N\) gives (4) for this family as well.
Divergence in (4) alone therefore does not distinguish shrinking total measure from this positive range.

<a id="inversion"></a>
## A signed identity and the missing upper bound

Return to the strict records and put
\[
       c_i=\frac{P(-\alpha_i)}{P'(\alpha_i)},\qquad
       B=\left(\prod_i |c_i|\right)^{1/d}.
\]
Simplicity and the absence of opposite roots give \(B>0\).
The identity below is related to [Cauchy inversion in C917 v146](Yin_C_G0917_v146.md#inverse), which gives the attribution to ZP24, arXiv:2305.02837v1, §1, (1.1) and (1.3).
We check the sign directly.
Even degree gives leading coefficient one for \(P(-z)\), and comparison of the simple pole coefficients gives
\[
             \frac{P(-z)}{P(z)}=1+\sum_j\frac{c_j}{z-\alpha_j}.
\]
Differentiating at \(z=-\alpha_i\), the numerator vanishes there and its derivative is \(-P'(\alpha_i)\).
Thus
\[
 -\frac{1}{c_i}
 =-\frac{P'(\alpha_i)}{P(-\alpha_i)}
 =-\sum_j\frac{c_j}{(\alpha_i+\alpha_j)^2},
 \qquad
             \sum_j\frac{c_i c_j}{(\alpha_i+\alpha_j)^2}=1 .            \tag{10}
\]
Removing the diagonal changes the last right side to \(1-c_i^2/(4\alpha_i^2)\).
Taking absolute values and using the triangle inequality gives
\[
          \sum_{j\ne i}\frac{|c_i c_j|}{|\alpha_i+\alpha_j|^2}
                   \ge \left|1-\frac{c_i^2}{4\alpha_i^2}\right|.
\]

A sufficient upper estimate to contradict (4) would be
\[
             \sum_{i\ne j}\frac{|c_i c_j|}{|\alpha_i+\alpha_j|^2}
                      =O(d^2 B^2)                                    \tag{11}
\]
along a subsequence of every hypothetical shrinking sequence of strict records.
Indeed \(a_i=b_i=|c_i|/B\) are admissible and (11) would bound their value in (4).
The signed identity allows cancellation and provides no such upper estimate.
The family above also precludes (11) along any of its infinite subsequences.
The proposed upper estimate on strict records remains open.

## Assessment history

### Decision rescaled-divided-differences

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:01 |
| status | proved |
| reason | I adopt the rigidity statement, its strict record consequence, the two controls and (10) after R2974. The bound for the exponent is uniform on the tail of each sequence. I checked the two logarithmic weight budgets, the possibility of a torsion relation with nonreal factor, the deletion estimate after fixing the partition and the sign from differentiation at an opposite root. The asserted divergence also holds for the fixed positive measure control. The reverse bound (11) remains an open sufficient condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1005 v1](#statement) | Recovery by signed bounded powers from bounded off-diagonal energy of two full conjugate lists of small height. |
| argument | [Separate weights](#weights) | Mean absolute logarithms of the two weight vectors. |
| argument | [Angular averages](#phases) | Characters and the exceptional torsion case. |
| argument | [Fixed partitions](#arcs) | Variation within common arcs. |
| argument | [Removing small weights](#deletion) | Uniform lower bound on both rescalings. |
| argument | [Strict records](#records) | Recovery of lower powers is too expensive. |
| argument | [Finite places](#dyadic) | Height of the dyadic perturbation. |
| argument | [Positive measure](#control) | Comparison with a family bounded away from zero. |
| argument | [Signs](#inversion) | The exact identity and the missing reverse estimate. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height and local degrees. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant with leading coefficient. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Equidistribution on a strict sequence in one dimension. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative approximation on the circle only. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record properties. |
| dependency | [C926 v56](Yin_C_G0926_v56.md#control) | Fixed positive measure example. |
| dependency | [C926 v56](Yin_C_G0926_v56.md#inverse) | Degree of powers in that control. |
| support | [C917 v146](Yin_C_G0917_v146.md#inverse) | Cauchy inversion comparison with direct differentiation here. |
| support | [C901 v4](Yin_C_G0901_v4.md#determinant) | Earlier derivative test. |
| support | [C345 v1010](Yin_C_G0345_v1010.md#statement) | Earlier rational recovery test. |
| review | [R2974](../audits/reviews/Yin_R_G2974_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rescaled-divided-differences)
