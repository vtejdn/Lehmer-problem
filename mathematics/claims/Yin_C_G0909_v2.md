---
author: Yin
---
# Frequency classes and power-order indices on strict degree records

<a id="energy-drop"></a>
## Energy under a degree-preserving power

For a nontorsion algebraic unit \(\alpha\) of degree \(d\), let \(m=\log M(\alpha)\), and define \(b_k=\sum_i u(\alpha_i)^k\) by reflecting all its conjugates as in the [finite-band estimate](Yin_C_G0909_v1.md#finite-band).
For \(N\ge2\) let \(E_N(\alpha)=\sum_{k=1}^{N-1}w_{k,N}|b_k|^2\) with the positive weights of that estimate, and put \(E_1=0\).
Let \(a\ge2\) divide \(N\) and assume \(\deg(\alpha^a)=d\).
Then the relative power-order index \(I_a=[\mathbb Z[\alpha]:\mathbb Z[\alpha^a]]\) is finite and
\[
 \frac{E_N(\alpha)-E_{N/a}(\alpha^a)}{d}
 \ \ge\ \log a+\frac2d\log I_a
       -(a-1)\left(2m+\frac{d\log2}{N}\right).                         \tag{1}
\]
The [torsion-class reduction for strict degree records](Yin_C_G0904_v46.md#records) supplies the degree hypothesis simultaneously for every \(a\) on each strict record of positive logarithmic measure.
In particular (1) applies even if a prime dividing \(a\) divides the discriminant.

<a id="rotation"></a>
## The exact product over rotations

Multiply \(|\alpha_i-\xi\alpha_j|\) over all ordered pairs and all nontrivial \(a\)-th roots of unity \(\xi\).
Every factor is nonzero under the degree hypothesis.
The diagonal product has modulus \(a^d\), since the conjugates have unit norm.
For \(i\ne j\) the product over \(\xi\) has modulus \(|(\alpha_i^a-\alpha_j^a)/(\alpha_i-\alpha_j)|\).
Multiplication over these pairs gives the absolute quotient of the discriminants, equal to \(I_a^2\) by the [power-basis index identity](Yin_C_G0231_v1.md#powered-order-index).
Thus the full product is \(a^d I_a^2\).
In particular the part \(a^d\) comes entirely from the diagonal and \(I_a\) measures the remaining product.

Use the disk majorant \(G_N\) and the reflected-distance inequality for each of these pairs.
The radial terms sum to \(2d(a-1)m\) and the constant terms to \(d^2(a-1)(\log2)/N\).
The sum of the \(k\)-th characters over the nontrivial rotations is \(a\,\mathbf1_{a\mid k}-1\).
Consequently the remaining upper bound is
\[
 \sum_{k<N,\ k\ge1}(1-a\mathbf1_{a\mid k})w_{k,N}|b_k|^2
   =E_N(\alpha)-E_{N/a}(\alpha^a).
\]
For the equality, substituting \(t=r^a\) in the weight integral gives \(a w_{aj,N}=w_{j,N/a}\) for \(1\le j<N/a\).
The reflected moments of \(\alpha^a\) are \(b_{aj}\) because all its conjugates retain their degrees.
This proves (1).
The same scaling gives the exact identity \(\sum_{\xi^a=1}G_N(\xi z)=G_{N/a}(z^a)\), taking \(G_1=\log 2\).

<a id="joint-test"></a>
## Two different constraints at the same bandwidth

Fix an integer \(L\ge2\) and put \(N=2Ld\).
For a sequence of strict positive-measure records on which \(m\to0\), the following inequalities hold simultaneously:
\[
\begin{split}
 \limsup T_{3,N}
   &\le -\log3+\frac{\log2}{2L},\\
 \liminf\left[
   \frac1d\sum_{1\le k<N}(-1)^{k+1}w_{k,N}|b_k|^2
       -\frac2d\log I_2
       \right]&\ge\left(1-\frac1{2L}\right)\log2 .
\end{split}                                                            \tag{2}
\]
The first estimate is the [finite-band Frobenius inequality](Yin_C_G0909_v1.md#finite-band) for \(p=3\), and the second is (1) for \(a=2\).
The indices and finite sums refer to each member of the sequence before taking limits.
At bandwidths divisible by three, (1) also applies with \(a=3\).
In that case the tripling mixed moment and the split into multiples and nonmultiples of three concern the very same prime.
For example, using \(N=3Ld\) yields
\[
 T_{3,N}\le4m-\log3+\frac{\log2}{3L},\qquad
 \frac1d\sum_{1\le k<N}(1-3\mathbf1_{3\mid k})w_{k,N}|b_k|^2
 \ge \log3+\frac2d\log I_3-4m-\frac{2\log2}{3L}.                      \tag{3}
\]

No nonempty squarefree product of cyclotomic polynomials can simultaneously retain distinct \(p\)-th powers and have \(D_p\ne0\) at any odd prime \(p\).
Indeed every factor of conductor \(M\) prime to \(p\) is permuted by powering, which would force \(D_p=0\).
For a factor with \(p\mid M\), the primitive \(M\)-th roots map onto the primitive \(M/p\)-th roots with multiplicity \(\varphi(M)/\varphi(M/p)\ge p-1>1\).
This explains why a torsion model with nonzero mixed resultants alone cannot test every hypothesis of (3).
It does not give a numerical incompatibility between the two inequalities in (3) for an arbitrary nontorsion orbit.

<a id="primitive-salem"></a>
## Tripling and power-order indices on a primitive Salem family

Take the [irreducible Salem family](Yin_C_G0905_v2.md#family)
\[
 f=X^3-X-1,\quad g=1-X^2-X^3,\quad n=60h+8,\quad
 P_n=(X^nf-g)/(X-1),\quad d=n+2,\qquad h\ge0.
\]
Write \(D_j=\prod_{P_n(\alpha)=0}P_n(\alpha^j)\) and \(I_j=[\mathbb Z[\alpha]:\mathbb Z[\alpha^j]]\) for a root of \(P_n\).
All power maps preserve the degree because each powered conjugate has the same multiplicity and the unique exterior root has a unique image outside the circle.
Then
\[
 |D_2|=2^d(n-7)^2,\quad |D_3|=3^d(n-7)^2,\quad I_2=3,\qquad
 I_3=\begin{cases}64,&h\equiv1\pmod3,\\1,&h\not\equiv1\pmod3.\end{cases}     \tag{4}
\]
The [doubling calculation](Yin_C_G0905_v2.md#signed-resultant) gives the first identity, \(P_n(1)=7-n\), and absolute resultants one with \(f,\Phi_3,\Phi_5\).
Also \(P_n(-1)=1\).
For tripling, direct multiplication gives
\[
 g(X)^3 f(X^3)-f(X)^3g(X^3)
 =-3X(X-1)^3(X+1)^3\Phi_8(X)\Phi_3(X)\Phi_5(X).
\]
At a root \(\alpha\), use \(\alpha^n=g(\alpha)/f(\alpha)\) and divide by \(f(\alpha)^3(\alpha^3-1)\) to obtain \(P_n(\alpha^3)\).
The claimed value of \(|D_3|\) follows from the norms just given and \(|\operatorname{Res}(P_n,\Phi_8)|=1\) below.

For the rotation by \(-1\), the numerator of \(P_n(-\alpha)\) after multiplying by \((-\alpha-1)f(\alpha)\) is \(g(\alpha)f(-\alpha)-f(\alpha)g(-\alpha)=2\alpha\Phi_{12}(\alpha)\).
For \(\zeta^2+\zeta+1=0\) put \(V_\zeta(X)=\zeta^2g(X)f(\zeta X)-f(X)g(\zeta X)\).
Then \(P_n(\zeta\alpha)=V_\zeta(\alpha)/((\zeta\alpha-1)f(\alpha))\), and multiplication using \(\zeta^2=-1-\zeta\) gives \(V_\zeta V_{\bar\zeta}=3\Phi_{18}^2\).
The two rotation products and their diagonal factors give
\[
 I_2^2=|\operatorname{Res}(P_n,\Phi_{12})|,\qquad I_3=|\operatorname{Res}(P_n,\Phi_{18})|.
\]
For completeness the remaining small norms are recorded in the table.
Here \(A\equiv X^nf-g\bmod\Phi_s\), and the last column is the absolute norm of \(A/(\zeta_s-1)\), with \(A\) evaluated at a primitive \(s\)-th root.

| \(s\) | \(n\bmod s\) | Representative \(A\) | Absolute norm |
| --- | --- | --- | --- |
| 8 | 0 | \((X-1)(2X^2+3X+2)\) | 1 |
| 8 | 4 | \(X(X+1)\) | 1 |
| 12 | 8 | \(X^3+2X^2+X-1\) | 9 |
| 18 | 2 | \((X-1)\Phi_5(X)\) | 1 |
| 18 | 8 | \(-X^2 f(X)\) | 1 |
| 18 | 14 | \(2(X^3+X^2-1)\) | 64 |

These integer evaluations can be verified by forming the columns of \(X^j A\bmod\Phi_s\) for \(0\le j<\varphi(s)\) in increasing powers of \(X\).
The absolute determinants in row order are \(2,2,9,1,1,64\); division by \(\Phi_s(1)=2,1,1\) for \(s=8,12,18\), respectively, gives the last column.
Consequently the fixed-prime floors at both 2 and 3 are approached per degree, and the two indices stay bounded on this non-substitution family.
Its logarithmic measure tends to the positive logarithm of the plastic number.

<a id="lift-covariance"></a>
## Exact behavior of the finite observables under root substitution

Let \(P=Q(X^n)\) for a monic unit polynomial \(Q\) of degree \(e\ge1\), and take \(n\ge1\), \(H\ge2\).
The reflected roots of \(P\) are the complete \(n\)-th root fibers of the reflected roots of \(Q\).
Therefore \(b_k(P)=0\) when \(n\nmid k\), and \(b_{nj}(P)=n b_j(Q)\).
For every prime \(p\) the weight scaling gives
\[
 T_{p,nH}(P)=T_{p,H}(Q),\qquad E_{nH}(P)=nE_H(Q).
\]
Here all sums use the full root lists and \(T\) uses the respective degree.
The identities hold independently of irreducibility and of whether \(p\) divides \(n\).
Together with the [strict-record reduction](Yin_C_G0904_v46.md#records), they separate the exact scaling seen on power lifts from the unresolved constraints on new records.

## Assessment history

### Decision rotation-and-power-energy

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:35 |
| status | proved |
| reason | The rotation product, its Fourier transfer and the exact family evaluations passed the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Energy drop](#energy-drop) | All powers preserving degree. |
| argument | [Rotation calculation](#rotation) | Product, radial normalization and weight scaling. |
| argument | [Two tests](#joint-test) | Joint prime tests and the torsion comparison. |
| argument | [Salem family](#primitive-salem) | Exact resultants and power indices. |
| argument | [Root substitutions](#lift-covariance) | Exact weight and multiplicity factors. |
| dependency | [Disk majorant](Yin_C_G0909_v1.md#majorant) | Pointwise inequality and weights. |
| dependency | [Power-order index](Yin_C_G0231_v1.md#powered-order-index) | Integral power bases. |
| dependency | [Salem progression](Yin_C_G0905_v2.md#family) | Arithmetic inputs for the example. |
| review | [Independent examination](../audits/reviews/Yin_R_G1125_v1.md#finding) | All five mathematical sections. |

## Current assessment

[Selected decision](#decision-rotation-and-power-energy)
