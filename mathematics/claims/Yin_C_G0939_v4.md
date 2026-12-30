---
author: Yin
---

# Rational phases of algebraic lifts with bounded mean log Fourier norm

<a id="origin"></a>
## Sampling the row and column variables separately

I developed the estimates below on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
For [lifts of power traces](../strategies/Yin_S_G0068.md#full-grid), the earlier [long period estimate](Yin_C_G0992_v11.md#statement) for the mean logarithm of the Fourier norm has a factor depending on the degree of the coefficient field.
The estimate here uses the small volume of a matrix sampled at a suitable size and the integrality of all the differences between conjugate matrices.
It gives a weaker dependence on the least period and removes dependence on the degree of the field.
I also allow arbitrary sampling laws on each variable.

<a id="statement"></a>
## A phase estimate on two finite probability spaces

Let \(I,J\) be finite nonempty sets with probability weights \(u_i,v_j\), allowing zero weights.
Fix \(R\in\mathbb Q^{I\times J}\), a number field \(K\), and \(F\in K^{I\times J}\) with
\[
                            F-R\in\mathcal O_K^{I\times J}.             \tag{1}
\]
For each complex embedding \(\sigma\), assume
\[
 F_{ij}^\sigma=\langle a_i^\sigma,b_j^\sigma\rangle,\qquad
       \max_i\|a_i^\sigma\|_2\ \max_j\|b_j^\sigma\|_2\le A_\sigma        \tag{2}
\]
in a finite dimensional complex Hilbert space, with inner product linear in the first variable.
The superscripts on the vectors label arbitrary choices made for that embedding.
Put
\[
 V=\mathbb E_\sigma\log(1+A_\sigma),\qquad
 \delta=\left\|\left(\sqrt{u_i v_j}\,e(R_{ij})\right)_{ij}\right\|_{\rm op},
                  \qquad e(x)=\exp(2\pi\mathrm i x),
\]
using natural logarithms and the uniform average over embeddings, with both members of a complex pair counted.
The operator norm uses Euclidean norms.
In particular \(0<\delta\le1\) since the sum of squared moduli of the entries is one.
With an absolute constant \(C\),
\[
                  \boxed{\quad\log(1/\delta)
                        \le\exp\!\big(\exp(C(1+V))\big).\quad}         \tag{3}
\]
This holds simultaneously for all choices of \(u,v\) with the same bound in (2).

More precisely take \(k\) independent column indices with law \(v\) and \(4k\) independent row indices with law \(u\), all independent, with repetitions permitted.
Use \(\mathcal R,\mathcal F\) for the resulting matrices of size \(4k\) by \(k\).
There is an absolute \(C_1\) such that among **any** \(\lceil\exp(C_1(1+V))\rceil\) distinct nonnegative powers of two \(k\), one has
\[
 \Pr\!\left\{\exists x\in\{-1,0,1\}^k\setminus\{0\}:
            \|\mathcal R x\|_{\mathbb R^{4k}/\mathbb Z^{4k},\infty}
                                        <1/16\right\}\ge 9/10.       \tag{4}
\]
Here the norm is the maximum distance of a coordinate to the nearest integer.

<a id="scales"></a>
## Mean log volume at different sample sizes

Use \(q(A)=\frac12\log\det(I+A^*A)\), and let \(\|A\|_*\) denote the sum of singular values.
For the weighted matrix \(M_\sigma=(\sqrt{u_i v_j}\,F_{ij}^\sigma)_{ij}\) we have
\[
                         \|M_\sigma\|_*\le A_\sigma.                  \tag{5}
\]
Indeed the two matrices with rows \(\sqrt{u_i}a_i^\sigma\) and \(\sqrt{v_j}b_j^\sigma\) have Frobenius norms with product at most \(A_\sigma\), and the first times the adjoint of the second is \(M_\sigma\).
For a product \(AB^*\), sum the scalar products of \(A^*l_h\) and \(B^*r_h\) for the corresponding orthonormal left and right singular vectors \(l_h,r_h\).
Cauchy–Schwarz bounds the sum of singular values by the product of the Frobenius norms.
The same reasoning on the samples without weights gives
\[
                       \|\mathcal F^\sigma\|_*\le 2k A_\sigma .
\]

For real \(t\ge1\) the expected sum of squares of the moduli of the minors of size \(j\) in \(t\mathcal F^\sigma\) equals
\[
  \binom{4k}j\binom{k}j(j!)^2t^{2j}
                       \sum_{|B|=|D|=j}|\det (M_\sigma)_{B,D}|^2 .
\]
Indeed a repeated index gives zero for \(j>1\), and the ordered distinct lists for fixed sets have total multiplicity \((j!)^2\), with the weight products accounted for in the determinants.
The formula includes \(j=0\).
The combinatorial factor before \(t^{2j}\) is at most \((2k)^{2j}\).
Summing and applying the [Gram expansion](Yin_C_G0939_v3.md#graphs) twice, then using concavity of the logarithm, gives
\[
 \mathbb E_{\rm sample} q(t\mathcal F^\sigma)
       \le q(2ktM_\sigma)
       =\tfrac12\sum_h \log\big(1+(2kt s_h(M_\sigma))^2\big).          \tag{6}
\]
For each \(y\ge0\),
\(\sum_{k=1,2,4,\ldots} k^{-1}\log(1+k^2y^2)\ll y\).
For \(ky\le1\) sum \(ky^2\), and above one use \(k^{-1}(\log2+2\log(ky))\).
For \(0<y\le1\) the first term above the cutoff has \(ky\le2\) and the remaining geometric series with linear weights converges.
For \(y>1\) the latter sum is \(O(1+\log y)=O(y)\), and \(y=0\) gives zero.
Thus (5)–(6) imply
\[
 \sum_{k=1,2,4,\ldots}\frac1k\mathbb E_{\rm sample}
                              q(t\mathcal F^\sigma)\ll t A_\sigma.   \tag{7}
\]

<a id="exceptional"></a>
## Large values at a small set of embeddings

Extend \(K\) to a finite Galois field, repeating all the data of (2) along the extensions of each embedding.
Keep the notation for the new field and index embeddings by \(\mathcal G=\operatorname{Gal}(K/\mathbb Q)\).
Put
\[
  \mathcal B=\{\sigma:\log(1+A_\sigma)\le16(1+V)\},\qquad
                   L=1000(1+V),\qquad t=e^L,\qquad \eta=10^{-11}.
\]
The complement of \(\mathcal B\) has probability at most \(1/16\) by Markov's inequality.

Fix a sample.
For each \(\gamma\in\mathcal G\), put \(U=\mathcal F-\mathcal F^\gamma\) with rank \(r\).
The entries of \(U\) are integral by (1).
By [the maximal minor estimate of C939 v3](Yin_C_G0939_v3.md#graphs), (7) there gives
\[
                        \mathbb E_\sigma q(tU^\sigma)\ge rL.           \tag{8}
\]
For \(r>0\), the sum of the singular values of \(U^\sigma\) is at most \(2k(A_\sigma+A_{\sigma\gamma})\).
This follows from the sample bound above and the triangle inequality for the sum of singular values.
For the latter one can use the left and right singular vectors of the difference and bound the corresponding sum of scalar products for each summand by its sum of singular values, by expanding in its own singular vectors and applying Cauchy–Schwarz.
Since \(\tfrac12\log(1+s^2)\le\log(1+s)\) for \(s\ge0\), concavity gives
\[
 \begin{split}
 q(tU^\sigma)
   &\le r\log\big(1+(2kt/r)(A_\sigma+A_{\sigma\gamma})\big)\\
   &\le r\big(L+\log2+\log(k/r)+
                 \log(1+A_\sigma)+\log(1+A_{\sigma\gamma})\big).
 \end{split}
\]
The event that at least one of \(\sigma,\sigma\gamma\) lies outside \(\mathcal B\) has probability at most \(1/8\).
Its contribution to the mean in (8) is at most
\[
 r\big((L+\log2)/8+2V\big)+r\log(k/r)
             \ \le\ \tfrac12 rL+\eta^2 k.                            \tag{9}
\]
Indeed \(r\log(k/r)\le r L/8+k e^{-L/8}/e\) by maximizing over real \(r>0\), and \(e^{-125}/e<\eta^2\).
Here \(e\) without argument in the numerical estimate is the base of natural logarithms.
The bound also holds when \(r=0\).

By (8) the first term on the right in (9) is at most half the total mean.
Therefore that mean is at most twice the contribution from \(\sigma,\sigma\gamma\in\mathcal B\), plus \(2\eta^2 k\).
On this event use \(q(tU^\sigma)\le2q(t\mathcal F^\sigma)+2q(t\mathcal F^{\sigma\gamma})\) from [C939 v3, (5)](Yin_C_G0939_v3.md#graphs).
Average over \(\gamma\).
Writing \(Q=\mathbb E_\sigma\mathbf1_{\mathcal B}(\sigma)q(t\mathcal F^\sigma)\) and using monotonicity in the scaling parameter gives
\[
       \mathbb E_{\sigma,\tau}q(\mathcal F^\sigma-\mathcal F^\tau)
                                    \le8Q+2\eta^2k                     \tag{10}
\]
for independent embeddings.
This estimate permits arbitrary dependence between the size of \(A_\sigma\) and the entries at that embedding.

<a id="sampling"></a>
## A size with a signed relation

By (7), the sum over powers of two of \(k^{-1}\mathbb E_{\rm sample} Q\) is at most an absolute constant times \(\exp(1016(1+V))\).
Thus for an absolute \(C_1\) sufficiently large, among the indicated sizes there is one for which this expectation divided by \(k\) is at most \(\eta^2/10\).
At that size \(Q\le\eta^2 k\) with probability at least \(9/10\).
For any such sample, (10) is at most \(10\eta^2 k<\eta k\).
Also the fraction of embeddings in \(\mathcal B\) with \(q(\mathcal F^\sigma)>\eta k\), measured among all embeddings, is at most \(\eta\).
Hence at least half the embeddings have \(q(\mathcal F^\sigma)\le\eta k\).
Applying [C939 v3, (1)–(3)](Yin_C_G0939_v3.md#statement) to (1) on the sample proves (4).

<a id="phase"></a>
## Ruling out too small an operator norm

Fix a nonzero ternary \(x\) of length \(k\).
First choose the columns \(j_1,\ldots,j_k\), and put
\[
                 c_x=\sum_i u_i \prod_{l=1}^k e(x_l R_{i j_l}).
\]
Choose a position with nonzero coefficient and keep all the other sampled columns fixed.
The conditional mean of \(|c_x|^2\) is at most \(\delta^2\).
Indeed the factors involving the fixed columns have modulus one, so multiplication by these factors and by \(\sqrt{u_i}\) gives a vector of norm one.
The sum of squared moduli over the last column with weights \(v_j\) is the squared norm after applying the transpose of the matrix defining \(\delta\), or its adjoint for coefficient \(-1\).
Both have operator norm \(\delta\).
In particular \(\Pr\{|c_x|>1/8\}\le64\delta^2\).

If \(|c_x|\le1/8\), a fresh random row gives distance below \(1/16\) to the nearest integer in that coordinate with probability at most
\[
                     \frac{1+1/8}{1+\cos(\pi/8)}<3/5 .
\]
This follows by averaging one plus the real part of the phase.
Independence of the rows and a union bound over the lists show that the probability in (4) is at most
\[
                    3^k\big(64\delta^2+(3/5)^{4k}\big).               \tag{11}
\]
Take the first \(n=\lceil\exp(C_1(1+V))\rceil\) powers \(1,2,\ldots,2^{n-1}\), using only powers of two.
At the size supplied by (4), the last contribution in (11) is at most \(3(3/5)^4<2/5\).
Hence \(64\cdot3^k\delta^2\ge1/2\), giving
\(\log(1/\delta)\le(\log128+2^{n-1}\log3)/2\).
Increasing the absolute constant gives (3).

<a id="periodic"></a>
## Periodic rational data

Let \(f:\mathbb Z/m\mathbb Z\to K\) be congruent pointwise to a rational list \(r:\mathbb Z/m\mathbb Z\to\mathbb Q\) modulo \(\mathcal O_K\), in the sense that \(f(l)-r(l)\) is integral at every \(l\).
Use [the finite transform convention of San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm),
\[
      \widehat g(\chi)=m^{-1}\sum_{l\bmod m}g(l)\overline{\chi(l)},
                     \qquad \|g\|_A=\sum_\chi|\widehat g(\chi)|.
\]
For arbitrary finite lists \((a_i),(b_j)\) in the group take
\[
  R_{ij}=r(a_i+b_j),\qquad F_{ij}=f(a_i+b_j),\qquad
                   A_\sigma=\|f^\sigma\|_A .
\]
Then (2) holds by Fourier inversion.
For each frequency use one coordinate in both vectors, of modulus \(\sqrt{|\widehat{f^\sigma}(\chi)|}\), with phases chosen to give \(\widehat{f^\sigma}(\chi)\chi(a_i)\chi(b_j)\) in the product.
Thus (3) and (4) hold with \(V=\mathbb E_\sigma\log(1+\|f^\sigma\|_A)\) for any two sampling laws.
In particular, on the full group with uniform weights the operator norm is \(\|\widehat{e(r)}\|_\infty\), where \(e(r)(l)=e(r(l))\).
Indeed reversing the sign of the column index makes the operator normalized convolution, diagonalized by the orthonormal characters for the probability inner product.

<a id="traces"></a>
## Least periods of traces

Use the [finite field data of C992 v11](Yin_C_G0992_v11.md#statement).
Let \(p\) be prime and
\[
            s_j=\sum_{z\in\Lambda}a_z z^j\in\mathbb F_p,
   \qquad r_0=|\Lambda|,\qquad
                  T=\mathop{\rm lcm}_{z\in\Lambda}\operatorname{ord}(z)
\]
where \(\Lambda\) is nonempty in \(\overline{\mathbb F}_p^\times\), finite, stable under \(p\)-th powering, and \(a_{z^p}=a_z^p\ne0\).
Suppose \(l\) elements of \(\Lambda\) with inverses in \(\Lambda\) have orders with least common multiple \(T\), allowing the empty list for \(T=1\).
Let \(m\) be any multiple of \(T\) and apply the periodic result to \(r(j)=\widetilde s_j/p\), where \(\widetilde s_j\) is any rational integer representative of \(s_j\).
The [orbit count in C992 v11](Yin_C_G0992_v11.md#energy) gives
\[
                  \|\widehat{e(r)}\|_\infty^4\le 3^l p^{r_0}/T^3 .
\]
The norm on the left is unchanged on passing to a multiple of the period by the geometric sum.
Together with (3), after increasing \(C\), this gives
\[
                 \boxed{3\log T-r_0\log p-l\log3
                         \le\exp\!\big(\exp(C(1+V))\big).}           \tag{12}
\]
Here the coefficient field has arbitrary degree and the bound uses the mean logarithm alone.

Suppose \(\Lambda\) is closed under inversion, \(T\to\infty\), and \(T\ge p^{(1/3+\epsilon)r_0}\) with \(\epsilon>0\) fixed.
Choose at most one element per prime dividing \(T\) to supply its highest power.
Then \(l=o(\log T)\) since \(l\) distinct prime factors imply \(T\ge(l+1)!\).
Thus the left side in (12) is at least a positive constant depending on \(\epsilon\) times \(\log T\) eventually, and
\[
                          V\gg_\epsilon\log\log\log T .              \tag{13}
\]

In particular take [shrinking strict records](Yin_C_G0933_v35.md#records) of degree \(d\), prime \(p\ge c d\) for fixed \(c>0\), and the [trace lifts of C992 v10](Yin_C_G0992_v10.md#statement).
Use the visible reduction roots and their multiplicities modulo \(p\) for \(\Lambda,a_z\).
This gives the trace classes by [reduction of the traces](Yin_C_G0992_v10.md#period).
The visible set is closed under inversion by reciprocity.
For the lift \(E\) of period \(m\) use \(f(j)=E_j/p\), so \(V=V_E\) by [the grid formula](Yin_C_G0992_v10.md#circle), allowing extension by roots of unity to compute it.
Here \(r_0\) counts the visible roots, and \(r_0\log p/d\to\infty\) by [C992 v10, (17)](Yin_C_G0992_v10.md#loss).
Under the indicated hypothesis on the least period, \(\log T\ge d\) eventually and (13) gives
\[
                            V_E\gg_{\epsilon,c}\log\log d .           \tag{14}
\]
The condition is on \(T\), independent of how far \(m\) is enlarged.
No lower bound of this size for the circle integral follows just from (14), since the comparison in C992 v10 bounds that integral from above in terms of \(V_E\).
There is no assertion that a prime satisfying the period hypothesis must exist for a given input.

## Assessment history

### Decision field-independent-phase

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:24 |
| status | proved |
| reason | I adopt (1)–(14) after R2937. I checked the random submatrix identity, selection of a common scale, absorption of the contribution outside the chosen embeddings by the rank estimate for each conjugate difference, and the two uses of independent samples. This gives a degree independent test for the rational phases at the mean logarithmic cost. The trace application uses the least period even if the lift has a larger period. It gives no prime with the required period and no lower bound for the circle cost from this estimate alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C939 v4](#statement) | A sampled signed relation and a lower bound for the operator norm of the rational phases, uniform in the degree of the lifting field. Long least periods on shrinking records force a lower bound of order the double logarithm of the degree for the logarithmic Fourier cost. |
| argument | [Averages over sizes](#scales) | Gram determinant expansion for independent samples from two probability spaces. |
| argument | [Exceptional embeddings](#exceptional) | Control from the rank of each conjugate difference. |
| argument | [Signed relation](#sampling) | One common size with a small relation at high probability. |
| argument | [Phase correlation](#phase) | Upper bound on the same event from a small operator norm. |
| argument | [Periodic data](#periodic) | Arbitrary pairs of sampling laws and the full group. |
| argument | [Trace classes](#traces) | Visible roots and a bound at long least periods. |
| dependency | [C939 v3](Yin_C_G0939_v3.md#graphs) | Gram expansion, scaling and maximal minor norm. |
| dependency | [C939 v3](Yin_C_G0939_v3.md#statement) | Signed relation for rational classes. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Fourier transform and algebra norm. |
| dependency | [C992 v11](Yin_C_G0992_v11.md#statement) | Reciprocal reduction data. |
| dependency | [C992 v11](Yin_C_G0992_v11.md#energy) | Fourth moment estimate for the largest Fourier coefficient of the phases. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record structure. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#statement) | Trace lifts on the entire grid. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#period) | Period of the reduced traces. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#circle) | Identification of the normalized grid sum with the Fourier norm. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#loss) | Growth of the visible count times the logarithm of the prime. |
| review | [R2937](../audits/reviews/Yin_R_G2937_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-field-independent-phase)
