---
author: Yin
---

# Volume at bounded joint height and a sharp segment bound for Mahler measure

For [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract), consider a hypothetical sequence of [shrinking strict records](Yin_C_G0933_v35.md#records).
These records are monic irreducible nontorsion polynomials with nonzero constant term.
The [pair criterion](Yin_C_G0147_v199.md#criterion) would rule out such a sequence if, along an infinite subsequence, each \(P\) admitted one \(B_P\in\mathbb Z[z]\) coprime to \(P\) over \(\mathbb Q\) with the joint heights uniformly bounded.
The criterion uses [separation at the first nonzero integer coefficient](Yin_C_G0147_v199.md#separation) and ultimately the [fixed-support gap of Dobrowolski and Smyth, Theorem 2](../audits/literature/DS17/Yin_U001.md#ds17-u001).
In the related [specialization theorem](Yin_C_G0934_v12.md#statement), a uniform bound on the finite quadratic minima gives bounded support after multiplying the entire nonzero image of the reduced denominator by a suitable cyclotomic product.
These results motivate a comparison between finding one integral lift and rounding every real translate of a fixed family of directions.
The comparison concerns [simultaneous rounding](../strategies/Yin_S_G0024.md#next) and [constructions with a varying denominator](../strategies/Yin_S_G0019.md#unexcluded-corridors).

This proof draft is a project deduction for Sheng Yin dated 2026-12-26 UTC.
Earlier strategy delegates proposed the rotating Fourier test and the sharp segment test.
The coordinating researcher extended the first test to arbitrary independent integer directions, and I wrote the proof as Yin's research delegate.

<a id="statement"></a>
## Two bounds for continuous perturbations

Write \(\omega\) for Haar probability on \(\mathbb T=\{z\in\mathbb C\mid |z|=1\}\) and use natural logarithms.
For \(0\ne P(z)=a\prod_k(z-\alpha_k)\in\mathbb C[z]\) and \(B\in\mathbb C[z]\) put
\[
 \mu=m(P)=\int_{\mathbb T}\log|P|\,d\omega
      =\log|a|+\sum_k\log\max(1,|\alpha_k|),\qquad
 h(P,B)=\int_{\mathbb T}\log\max(|P|,|B|)\,d\omega .
\]
This is the [total measure convention](../audits/literature/Den09/Yin_U001.md#mahler-measure), counting multiplicities, and extends the [joint height](Yin_C_G0147_v199.md#height) to complex coefficients and to \(B=0\).
The root formula follows from [Jensen's formula, Hayman (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) applied to each linear factor at radius one.
For a root at zero the factor has unit boundary modulus, and circle roots give integrable logarithmic singularities.

**Volume bound.**
Let \(r\ge1\), let \(Q_1,\ldots,Q_r\in\mathbb Z[z]\) be linearly independent over \(\mathbb R\), and fix \(R\in\mathbb C[z]\).
For \(\mu\le H<\infty\) set
\[
 B_b=R+\sum_{j=1}^r b_j Q_j,\qquad
 E_H=\{b\in\mathbb R^r\mid h(P,B_b)\le H\}.
\]
For every real \(p>1\) the Lebesgue volume satisfies
\[
 \operatorname{vol}_r E_H\le
 \frac{1}{\sqrt{r!}}
 \left(\frac{4p}{p-1}\exp\big(pH-(p-1)\mu\big)\right)^r .             \tag{1}
\]
If \(Q_j=P T_j\) with independent \(T_j\in\mathbb Z[z]\), then also
\[
 \operatorname{vol}_r E_H\le
 \frac{1}{\sqrt{r!}}
 \left(\frac{4p}{p-1}\exp\big(p(H-\mu)\big)\right)^r .                \tag{2}
\]
The second bound improves the first for \(\mu>0\) and agrees with it for \(\mu=0\).
For a complex \(P\) with \(\mu<0\), (1) is stronger.
At fixed \(H,\mu\) the Haar probability of the image of \(E_H\) modulo \(\mathbb Z^r\) tends uniformly to zero as \(r\to\infty\).
For \(P=1,\ R=0,\ Q_j=z^{j-1}\) the infimum of heights covering all translates is asymptotic to \(\tfrac12\log r\).

**Segment bound.**
Let \(A\in\mathbb C[z]\), \(0\ne Q\in\mathbb Z[z]\), \(L>0\) and \(M\in\mathbb R\).
If \(m(A+sQ)\le M\) for every real \(|s|<L\) with \(A+sQ\ne0\), then
\[
                            L\le 2\exp(M-m(Q)).                       \tag{3}
\]
Equality is possible at \(M=0\).
For the [alternating signs in (8)](#signs) with one root in \((2,2+\varepsilon)\), every nonzero integral direction of lower degree has a scaled column of Euclidean norm at least \(\tfrac12\exp(-\operatorname{arcosh}(1+\varepsilon/2))\).

<a id="rotation"></a>
## A large determinant under a common rotation

First take any independent \(U_1,\ldots,U_r\in\mathbb Z[z]\) and write \(c_k=([z^k]U_j)_{j=1}^r\) for the coefficient rows.
Starting at the largest degree and scanning down to zero, retain a row whenever it increases the span of the preceding rows.
Column independence gives exactly \(r\) retained indices \(n_1>\cdots>n_r\).
For each threshold \(k\) the retained rows of index at least \(k\) form a basis of the span of all rows of index at least \(k\).
Hence if \(m_1>\cdots>m_r\) index any nonzero maximal minor, at least \(i\) retained rows have index at least \(m_i\), since the first \(i\) competing rows are independent.
Thus \(n_i\ge m_i\) for every \(i\), with strict inequality somewhere for any different set.
In particular no other nonzero minor can tie the largest exponent sum.

For \(z_1,\ldots,z_r\in\mathbb T\), expansion by multilinearity gives
\[
 \det\big(U_j(tz_i)\big)_{i,j=1}^r
 =\sum_{m_1>\cdots>m_r\ge0}
   t^{\sum_k m_k}\det(z_i^{m_k})_{i,k=1}^r
                    \det(c_{m_k,j})_{k,j=1}^r ,
\]
where \(c_{m,j}=[z^m]U_j\) and the sum stops at the largest degree.
Indeed repeated exponents give a zero alternant and grouping permutations of distinct exponents gives the row minor.
For the retained indices the minor is a nonzero integer and hence has modulus at least one.
In \(\det(z_i^{n_k})\) the \(r!\) permutations give distinct characters of \(\mathbb T^r\) with coefficients of modulus one.
Their orthogonality gives
\[
                  \int_{\mathbb T^r}|\det(z_i^{n_k})|^2\,d\omega^r=r! .
\]
Choose nodes where the modulus is at least \(\sqrt{r!}\).
The polynomial in \(t\) then has leading coefficient of modulus at least \(\sqrt{r!}\), so its circle mean of the log modulus is at least \(\tfrac12\log(r!)\).

For (1) use these nodes for \(U_j=Q_j\) and put \(\gamma=0\).
For (2) choose them for \(U_j=T_j\) and put \(\gamma=\mu\).
In the latter case factoring \(P(tz_i)\) from each row adds \(r\mu\) to the mean by rotation invariance.
In either case the same nodes work for every \(b\), and
\[
 D(t)=\det\big(Q_j(tz_i)\big)_{i,j=1}^r\not\equiv0,\qquad
 \int_{\mathbb T}\log|D(t)|\,d\omega(t)\ge\tfrac12\log(r!)+r\gamma . \tag{4}
\]

<a id="volume"></a>
## Integrating over the real coefficients

Away from the finitely many circle zeros of \(P\), the integrand of \(h(P,B_b)-\mu\) is \(\log\max(1,|B_b|/|P|)\).
It is nonnegative and jointly Borel after setting it to zero at those zeros.
Its integral is finite for each \(b\) since the original maximum is bounded above and its logarithm is bounded below by \(\log|P|\).
In particular \(E_H\) is measurable.

Write \(a_i=|P(tz_i)|\) and \(u_i=B_b(tz_i)\).
Off the finite set of \(t\) where \(D(t)\prod_i a_i=0\), put
\[
 W(t,b)=|D(t)|\prod_{i=1}^r
             \frac{a_i^{p-1}}{\max(a_i,|u_i|)^p}.
\]
Set \(W=0\) on the excluded rotations for all \(b\).
For each \(b\), \(\log W\) is integrable up to this null set, and rotation invariance gives
\[
 \int_{\mathbb T}\log W(t,b)\,d\omega(t)
 =\int_{\mathbb T}\log|D(t)|\,d\omega(t)+r(p-1)\mu-rp\,h(P,B_b).
\]
By (4) and Jensen's inequality for the exponential, every \(b\in E_H\) satisfies
\[
 \begin{aligned}
 \int_{\mathbb T}W(t,b)\,d\omega(t)
 &\ge \exp\left(\int_{\mathbb T}\log W(t,b)\,d\omega(t)\right)\\
 &\ge \sqrt{r!}\exp\big(r(\gamma+(p-1)\mu-pH)\big).
 \end{aligned}                                                       \tag{5}
\]
An infinite left side is allowed here.

Fix a rotation outside the excluded set.
Expand each complex row in \(D(t)\) as its real part plus \(\mathrm i\) times its imaginary part.
The triangle inequality for the \(2^r\) terms gives a choice of real linear maps \(\ell_i\in\{\operatorname{Re},\operatorname{Im}\}\) such that
\[
 L_t=\big(\ell_i(Q_j(tz_i))\big)_{i,j=1}^r,\qquad
                     |\det L_t|\ge 2^{-r}|D(t)|>0.
\]
Use the real affine coordinates \(y_i=\ell_i(u_i)/a_i\).
Their Jacobian in \(b\) has absolute determinant \(|\det L_t|/\prod_i a_i\), so the map is bijective on \(\mathbb R^r\).
Since \(|u_i|\ge a_i|y_i|\), the change of variables gives
\[
 \begin{aligned}
 \int_{\mathbb R^r}W(t,b)\,db
 &\le \frac{|D(t)|}{|\det L_t|}
       \left(\int_{\mathbb R}\max(1,|y|)^{-p}\,dy\right)^r\\
 &\le 2^r\left(2+2\int_1^\infty y^{-p}\,dy\right)^r
   =\left(\frac{4p}{p-1}\right)^r .
 \end{aligned}                                                       \tag{6}
\]
The choice of rows is used only to bound this integral at a fixed \(t\).
[Tonelli's theorem, Tao 1.7.15](../audits/literature/Tao11/Yin_U001.md#fubini) applies to the original nonnegative Borel function \(W\) for circle probability and \(\sigma\)-finite Lebesgue measure.
Integrating (5) over \(E_H\), extending the nonnegative integral to all \(b\) and applying (6) gives
\[
 \operatorname{vol}_r E_H\,\sqrt{r!}\exp\big(r(\gamma+(p-1)\mu-pH)\big)
                   \le \left(\frac{4p}{p-1}\right)^r .
\]
The two choices of \(\gamma\) yield (1) and (2).

<a id="covering"></a>
## Rounding all translates

Let \(\pi\) be the quotient map from \(\mathbb R^r\) to \(\mathbb R^r/\mathbb Z^r\).
In the fundamental cube \(C=[0,1)^r\), the image \(\pi(E_H)\) is represented by the measurable union of \((E_H-k)\cap C\) over \(k\in\mathbb Z^r\).
Its Haar probability is at most
\[
             \sum_{k\in\mathbb Z^r}\operatorname{vol}_r(E_H\cap(C+k))
                  =\operatorname{vol}_r E_H .
\]
Since
\[
              \log(r!)\ge\int_1^r\log x\,dx=r\log r-r+1,
\]
(1) with \(p=2\) makes this probability tend to zero uniformly at fixed \(H,\mu\).
There is no degree restriction, and the sets on which \(|B_b|\) is large relative to \(|P|\) may vary with \(b\).
For a fixed family in sufficiently large dimension, some translates \(x+\mathbb Z^r\) therefore miss \(E_H\).
This gives no exclusion for any prescribed translate, including \(\mathbb Z^r\) itself.
In particular, when \(P,R,T_j\) are integral and \(Q_j=P T_j\), every integral \(b\) preserves the class of \(R\) modulo \(P\).
If \(R\) is coprime to \(P\), finding one such \(b\) of bounded joint height remains a separate arithmetic question.

For \(P=1,\ R=0,\ Q_j=z^{j-1}\), let \(H_r\) be the infimum of \(H\ge0\) for which \(\pi(E_H)\) is the whole torus.
Subtracting nearest integers from any \(x\) gives a representative \(b\) with \(|b_j|\le1/2\).
Jensen's inequality for the logarithm and Parseval's identity give
\[
 h(1,B_b)\le\tfrac12\int_{\mathbb T}\log(1+|B_b|^2)\,d\omega
       \le\tfrac12\log\left(1+\sum_{j=1}^r b_j^2\right)
       \le\tfrac12\log(1+r/4).
\]
Conversely, coverage requires volume at least one.
Taking logarithms in (1) and passing to the infimum gives
\[
             p H_r\ge\frac{\log(r!)}{2r}-\log\frac{4p}{p-1}.
\]
With \(p=1+1/\log r\) for \(r\ge3\), the last logarithm is \(\log(4(1+\log r))=o(\log r)\).
The integral bound for \(\log(r!)\) and the upper bound give \(H_r/\log r\to1/2\).

<a id="segment"></a>
## Averaging along a real segment

Use the arcsine average as in the [interval calculation for trace compositions](Yin_C_G0345_v952.md#interval).
For \(0<\rho<L\) put \(s(w)=\rho(w+w^{-1})/2=\rho\cos\theta\) for \(w=e^{\mathrm i\theta}\).
At each \(z\in\mathbb T\) with \(Q(z)\ne0\), multiplication of \(A(z)+s(w)Q(z)\) by \(w\) gives a quadratic in \(w\) with leading coefficient \(\rho Q(z)/2\).
The boundary modulus is unchanged, so the root formula gives
\[
 \int_{\mathbb T}\log|A(z)+s(w)Q(z)|\,d\omega(w)
                         \ge \log(\rho/2)+\log|Q(z)| .                \tag{7}
\]
The integrand is bounded above by a finite constant on the product.
Subtracting it from this constant gives a nonnegative function whose integral in \(w\) has an integrable upper bound in \(z\) by (7), outside the finite zero set of \(Q\).
Tonelli therefore gives absolute integrability and permits either order of averaging.
Since \(Q\ne0\), at most one real \(s\) makes \(A+sQ\) identically zero, and this value has only finitely many preimages under \(s(w)\).
For almost every \(w\) the inner mean in \(z\) is thus at most \(M\).
Integrating (7) yields \(\log(\rho/2)+m(Q)\le M\), and letting \(\rho\uparrow L\) proves (3).

For \(n\ge1\) take \(A=z^{2n}+1\) and \(Q=z^n\).
Here \(A=z^n C_n(z+z^{-1})\) for the monic Chebyshev polynomial \(C_n\) defined by \(C_0=2,\ C_1=x,\ C_{k+1}=xC_k-C_{k-1}\).
Indeed the recurrence gives \(C_n(z+z^{-1})=z^n+z^{-n}\).
For \(|s|\le2\) both roots of \(u^2+su+1\) lie on the circle, and so do all their preimages under \(u=z^n\).
Thus \(m(A+sQ)=m(Q)=0\), attaining (3) with \(L=2\).

<a id="signs"></a>
## The column size forced by alternating signs

Let \(H(x)\) now denote a real monic polynomial of degree \(n\ge1\).
Suppose that \(\varepsilon>0\) and
\[
     x_0=2+\varepsilon>x_1=2>\cdots>x_n\ge-2,\qquad
                   (-1)^i H(x_i)>0\quad(0\le i\le n).
\]
For \(0\ne q\in\mathbb Z[x]\) of degree less than \(n\), set
\[
 v(q)=\left(\frac{q(x_i)}{|H(x_i)|}\right)_{i=0}^n,\qquad
                  \eta=\operatorname{arcosh}(1+\varepsilon/2).
\]
Then
\[
                \|v(q)\|_2\ge\|v(q)\|_\infty\ge\tfrac12 e^{-\eta}.    \tag{8}
\]

Indeed \(c=\|v(q)\|_\infty>0\) since \(q\) cannot vanish at all the nodes.
For real \(|s|<1/c\) the perturbation \(H+s q\) retains every strict sign and remains monic of degree \(n\).
It has a root in each \((x_i,x_{i-1})\), \(1\le i\le n\), exhausting its degree.
In particular there is exactly one exterior trace root \(\xi\in(2,2+\varepsilon)\).
Put
\[
             A=z^n H(z+z^{-1}),\qquad Q=z^n q(z+z^{-1}).
\]
The second polynomial is integral and nonzero since its coefficient at degree \(n+\deg q\) is the leading coefficient of \(q\).
The lift \(A+sQ\) is the product of the monic quadratics \(z^2-u z+1\) over the roots \(u\) of \(H+s q\).
The roots with \(|u|\le2\) contribute zero to its measure.
The exterior quadratic has larger root \((\xi+\sqrt{\xi^2-4})/2\), so
\[
            m(A+sQ)=\operatorname{arcosh}(\xi/2)<\eta .
\]
Apply (3) with \(L=1/c\) and \(M=\eta\).
Since \(m(Q)\ge0\) by integrality, \(1/c\le2e^\eta\), proving (8).

For a nonempty finite list of such directions \(q_j\), set \(D=\max_j\|v(q_j)\|_2\).
[Guo, Fang and Lu, Theorem 1.1](../audits/literature/GFL26/Yin_U001.md#signing) applied to the real columns \(v(q_j)/D\) gives signs \(\sigma_j\in\{-1,1\}\) with
\[
       \left\|\sum_j\sigma_j v(q_j)\right\|_\infty<KD,\qquad
                                  K=3\sqrt{2\pi}.
\]
Since the unperturbed values divided by \(|H(x_i)|\) are \((-1)^i\), the condition \(KD\le1\) would suffice to preserve all signs under \(H+\sum_j\sigma_j q_j\).
For perturbations by \(\tfrac12\sum_j\sigma_j q_j\) the corresponding sufficient condition is \(KD/2\le1\).
Both fail for sufficiently small \(\varepsilon\), since (8) gives \(KD/2\ge Ke^{-\eta}/4\) and this lower bound tends to \(K/4>1\).
This rules out certification by that column estimate alone.
A special discrete choice could still preserve all signs.
The [coefficient rounding argument](Yin_C_G0475_v2.md#rounding) uses signing on the strictly positive convolution indices, a different set of columns.

I used the local source inspections for Hayman's centered formula including circle zeros and the nonnegative form of Tonelli's theorem in Tao's preliminary edition.
The signing comparison uses only the statement and Euclidean normalization on page 1 of Guo, Fang and Lu's first arXiv version.
I consulted the fixed-support theorem and the linked sections of the earlier project arguments for motivation only.
I did not recheck the original source proofs.

## Assessment history

### Decision volume-and-segment

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:53 |
| status | proved |
| reason | The leading minor can be kept for arbitrary independent integral directions. The rotation bound is uniform over corrections and the segment estimate is sharp. The comparison rules out only the specified sufficient signing conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C936 v1](#statement) | Volume, covering, segment and alternating sign conclusions. |
| argument | [Rotating the nodes](#rotation) | Greedy maximal minor and a lower bound for the mean logarithm of the determinant. |
| argument | [Integration](#volume) | Both determinant choices and the two volume bounds. |
| argument | [Rounding](#covering) | Volume of the image and the matching scale for monomials. |
| argument | [One direction](#segment) | Arcsine average and equality example. |
| argument | [Real columns](#signs) | Preservation of trace signs and failure of the stated sufficient tests. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula at unit radius. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 on nonnegative integration. |
| dependency | [GFL26](../audits/literature/GFL26/Yin_U001.md#signing) | Theorem 1.1 at finite real columns. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record hypotheses in the comparison. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#height) | Joint height on nonzero integer polynomials. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#criterion) | Bounded height criterion for a coprime integral lift. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Univariate fixed-support gap in that criterion. |
| support | [C147 v199](Yin_C_G0147_v199.md#separation) | First coefficient test. |
| support | [C934 v12](Yin_C_G0934_v12.md#statement) | Related reduced denominator test. |
| support | [C345 v952](Yin_C_G0345_v952.md#interval) | Arcsine average on an interval. |
| support | [C475 v2](Yin_C_G0475_v2.md#rounding) | Earlier application to a convolution tail. |
| review | [R2113](../audits/reviews/Yin_R_G2113_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-volume-and-segment)
