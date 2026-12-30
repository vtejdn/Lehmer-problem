---
author: Yin
---

# An arithmetic obstruction to small displacement in a circulant reflection

<a id="origin"></a>
## Can the chosen coordinates occupy two layers?

On 30 December 2026 UTC a strategy delegate proposed a circulant form and a reflection for the [construction problem](../strategies/Yin_S_G0041.md#lattice-choice).
The test places the graph of the indicator of the nonzero squares modulo an odd prime on two layers of the coordinates.
The number of layers in the ambient space tends to infinity.
I investigated this test for Sheng Yin under [the renewed authority](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The integrality of the reflection transfers to a smaller cyclic group by summing along layers.
The diagonal of the resulting form can be calculated without knowing the individual entries.
This permits the use of [one-sided isolation of atom masses](Yin_C_G0345_v6.md#statement), even when the off-diagonal entries have both signs.

<a id="statement"></a>
## A uniform lower bound for graphs on two layers

Index \(n=p\ell\) coordinates by \(\mathbb Z/p\mathbb Z\times\mathbb Z/\ell\mathbb Z\), with \(p,\ell\ge2\).
A layer consists of all positions with the same second coordinate.
Let \(G\) be a real symmetric translation invariant matrix with
\[
          Gv=-hv,\qquad h>0,\qquad G|_{v^\perp}>0,                    \tag{1}
\]
where \(v\) has all entries one and the orthogonal complement is Euclidean.
For a nonempty proper subset \(I\) of the coordinates put \(J=I^c\).
Assume
\[
  B=G_{II}>0,\qquad C=-2B^{-1}G_{IJ}\ \text{has integer entries}.
                                                                    \tag{2}
\]
Write \(\mathbf1\) for a column of ones of the indicated size and set
\[
       u_I=2hB^{-1}\mathbf1,\quad u_J=0,\quad
       s=v^\top u=2h\mathbf1^\top B^{-1}\mathbf1>0.
\]
For \(R=\left(\begin{smallmatrix}-\mathrm{Id}&C\\0&\mathrm{Id}\end{smallmatrix}\right)\) in the order \(I,J\), one has \(Rv=v+u\) by (1).
The quantity \(-v^\top GRv/(nh)\) is \(1+s/n\).
The question is whether this quantity can approach one.

Suppose \(I\) is the graph of a function \(f:\mathbb Z/p\mathbb Z\to\{0,1\}\), with \(m\) ones, \(0<m<p\), \(2m\ne p\).
Assume \(B\mathbf1=a\mathbf1\).
Then \(a>0\) and \(u_I=r\mathbf1\) with \(r=2h/a\) a positive integer.
For every fixed \(D\ge1\),
\[
    \boxed{\quad \gcd(p,m)\le D\quad\Longrightarrow\quad
                   \frac{s}{n}=\frac r\ell\ge c_D>0 .\quad}            \tag{3}
\]
Neither \(r\) nor \(p\) needs to be bounded.
In particular the proposed graph of nonzero squares has \(m=(p-1)/2\) and \(D=1\) for any odd prime \(p\), since each square has two nonzero square roots.
This excludes \(a=2h\) and \(\ell=2\lceil\log p\rceil\) for all sufficiently large such primes.
For this application \(p\) and \(\ell\) are relatively prime eventually, so adding \((1,1)\) acts by a single cyclic shift on the ambient group.

<a id="sum"></a>
## The coefficient at zero after summing along the layers

For arbitrary \(I\) under (1)–(2), both \(u\) and \(w=Gu/h\) have integer entries.
Indeed \(u=Rv-v\) and
\[
               w_I=2\mathbf1,\qquad
               w_J=2G_{JI}B^{-1}\mathbf1=-C^\top\mathbf1 .
                                                                    \tag{4}
\]
For the graph with constant row sums, \(u\) is \(r\) times the indicator of \(I\), giving the stated integrality of \(r\).

Write the block from layer \(z\) to layer \(y\) of \(rG/h\) as \(H_{y-z}\).
Each \(H_y\) has all row and column sums equal to a common \(b_y\) by horizontal translation invariance.
Then \(H_{-y}=H_y^\top\), \(b_{-y}=b_y\) and \(\sum_y b_y=-r\).
Write \(w_y\) for the column of entries of \(w\) on layer \(y\) and also use \(f\) for its column of function values.
We have
\[
     w_y=H_y(\mathbf1-f)+H_{y-1}f,\qquad
     W_y=\mathbf1^\top w_y=(p-m)b_y+m b_{y-1}\in\mathbb Z .             \tag{5}
\]
Now \(w_0+w_1=(b_0+b_1)\mathbf1+(H_{-1}-H_1)f\).
The last matrix is skew-symmetric, so
\[
       m(b_0+b_1)= f^\top(w_0+w_1)
                 = W_0-2(p-m)+2m .
\]
The second equality uses (4) on the \(p-m\) selected positions in layer zero and the \(m\) in layer one.
Substitution of (5) gives \((p-2m)(b_0-2)=0\), hence \(b_0=2\).

<a id="integer"></a>
## Integrality and the atom at one

Let \(q=\gcd(p,m)\), \(P_0=(p-m)/q\) and \(P_1=m/q\).
Both \(W_y\) and \(W_{1-y}\) are integers.
Their expressions from (5) are
\[
             P_0(qb_y)+P_1(qb_{y-1}),\qquad
             P_1(qb_y)+P_0(qb_{y-1}).
\]
Since \(qb_0=2q\), induction on \(1\le y<\ell\) gives \(qb_y\in\mathbb Z\) by coprimality of \(P_0,P_1\).

Write \(\widehat b(z)=\sum_y b_y z^y\) for \(z^\ell=1\).
The subspace of vectors constant on each layer is invariant under \(rG/h\).
The restricted matrix in the normalized layer basis is \((b_{y-j})_{y,j}\), with eigenvalues \(\widehat b(z)\) on the vectors with entries \(z^{-y}\).
Hence \(\widehat b(1)=-r\) and \(\widehat b(z)>0\) for \(z\ne1\) by (1).
If \(qr/\ell\ge1\) we already have \(r/\ell\ge1/D\).
Otherwise
\[
            \nu=\delta_1+\frac q\ell
                        \sum_{z^\ell=1}\widehat b(z)\delta_z
\]
is a positive measure.
Its \(k\)-th moment is \(1+q b_{-k}\in\mathbb Z\) by summing the geometric series.
Its total mass is \(1+2q\le1+2D\).
Its atom at one has mass \(1-qr/\ell\).
By [C345 v6](Yin_C_G0345_v6.md#statement) there is an \(\eta(1+2D,1)>0\) separating this mass from one on the left.
This proves (3) with \(c_D=\min(1,\eta(1+2D,1))/D\).

<a id="general"></a>
## A test for arbitrary coordinate sets using their sums on the layers

Return to (1)–(2) with arbitrary \(I\) and no condition on the row sums of \(B\).
Use \(b_y\) in this section for the common row sum of the block of \(G/h\) from layer zero to layer \(y\).
Let \(M_y\) be the sum of \(u\) on layer \(y\).
Use polynomials \(M(X)=\sum_{y=0}^{\ell-1} M_yX^y\) and \(b(X)=\sum_{y=0}^{\ell-1} b_yX^y\), allowing Laurent polynomials and computing products modulo \(X^\ell-1\).
Thus \(M(1)=s\), \(b(1)=-1\), \(b(X^{-1})=b(X)\), and \(b(z)>0\) for the other \(\ell\)-th roots of unity.
The sums of the entries of \(w\) on the layers are the coefficients of \(bM\), so \(bM\) has integer coefficients by (4).

Suppose \(s/n\le1\) and there is a real Laurent polynomial \(L\) with the following properties for some \(K>0\).
\[
 \begin{split}
 &bL\ \text{has integer coefficients modulo } X^\ell-1,\qquad L(1)>0,\\
 &0\le L(z)\le \frac{K}{ps}|M(z)|^2
                         \qquad(z^\ell=1,\ z\ne1).                   \tag{6}
 \end{split}
\]
The inequalities in particular require real values on these roots.
Then
\[
          L(1)/\ell\ge \min(1,\eta(1+3K,1))>0 .                     \tag{7}
\]
To see this, project \(u\) in the Euclidean metric onto the vectors constant on layers.
Its projection has entries \(M_y/p\) in layer \(y\).
The orthogonal residual belongs to \(v^\perp\) and is orthogonal to the projection also for \(G\), by invariance.
Since \(u^\top G u/h=2s\) by (4), evaluating the quadratic form on the projection gives
\[
           \frac1{p\ell}\sum_{z^\ell=1} b(z)|M(z)|^2\le2s .
\]
Indeed the normalized layer coordinates of the projection are \(M_y/\sqrt p\), and the unit Fourier vectors on the layers have entries \(z^{-y}/\sqrt\ell\).
Consequently
\[
      \frac1\ell\sum_{\substack{z^\ell=1\\z\ne1}} b(z)L(z)
                  \le K\left(2+\frac{s}{p\ell}\right)\le3K .
\]
If \(L(1)<\ell\), the measure
\(\delta_1+\ell^{-1}\sum_{z^\ell=1} b(z)L(z)\delta_z\)
is positive of total mass at most \(1+3K\).
Its moments are integers by (6) and its mass at one is \(1-L(1)/\ell\).
This gives (7) by the same isolation theorem, the other case being immediate.

<a id="criterion"></a>
## A sufficient condition for taking the constant polynomial

Here is one way of verifying the integrality in (6) for \(L=1\).
For every prime \(q\), compute
\[
                 \gcd(M(X),M(X^{-1}),X^\ell-1)
                         \quad\text{over }\mathbb F_q ,
\]
where the reversed polynomial is first reduced modulo \(X^\ell-1\).
Suppose the gcd divides \(X-1\) when \(q\nmid\ell\) and is one when \(q\mid\ell\).
Then \(b\) has integer coefficients.

Indeed consider the integer linear map sending a coefficient vector \(x\) of length \(\ell\) to
\[
                  \big(M x,\ M(X^{-1})x,\ x(1)\big)
\]
using cyclic products.
It is injective modulo every prime.
An element of its kernel is killed by the gcd by the polynomial Euclidean algorithm.
When the gcd is one this suffices.
If it is \(X-1\), then the coefficients of \(x\) are all equal by cyclic invariance.
They sum to zero and \(q\nmid\ell\), so again \(x=0\).
The map has a nonzero full column minor over the rationals, since such a minor is nonzero even modulo two.
The image of \(b\) is integral by (4), the reversal symmetry and \(b(1)=-1\).
Solving on the minor gives rational coefficients of \(b\).
If their least common denominator were larger than one, multiplying \(b\) by it and reducing at any of its prime divisors would produce a nonzero kernel vector, a contradiction.

In particular, under this gcd hypothesis and \(|M(z)|^2\ge ps/K\) at all nonidentity \(\ell\)-th roots, (7) bounds \(\ell\) in terms of \(K\) when \(s/n\le1\).
There is no general verification of (6) with bounded \(K\) and small \(L(1)/\ell\).
The graph argument uses neither the gcd hypothesis on polynomials nor that lower bound on \(|M|\).
All these restrictions require integrality in (2) or at least the integer data in (4) and the integrality of \(u\).
A characteristic polynomial with integer coefficients alone need not supply these data by this argument.

## Assessment history

### Decision obstruction-from-the-layer-sums

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:43 |
| status | proved |
| reason | I adopt (3) and the conditional test (6) to (7) with its arithmetic criterion after R2821. I checked the skew-symmetric term that fixes the diagonal and the two different scalings of the compression. The first calculation needs unequal layer counts and bounds the displacement for the proposed graph of nonzero squares. The second requires control of the Fourier weights at the same time as integral coefficients. No general source of such weights or passage from integral characteristic polynomials alone is established. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C991 v2](#statement) | A lower bound for displacement for graphs on two layers with constant principal row sums and bounded common divisor of layer sizes. |
| argument | [Diagonal](#sum) | The selected coordinates on two layers and the skew-symmetric cancellation. |
| argument | [Integer Fourier moments](#integer) | Induction and uniform isolation for bounded common divisor. |
| argument | [General test](#general) | Projection energy and isolation with a given weight polynomial. |
| argument | [Criterion at all primes](#criterion) | A sufficient test for the integral coefficients with constant weight. |
| dependency | [C345 v6](Yin_C_G0345_v6.md#statement) | Isolation below one for all finite cyclic groups under a fixed mass bound. |
| support | [R562 v6](../audits/reviews/Yin_R_G0562_v6.md#atom-isolation-review) | Independent review of the mass theorem and the Fourier convention. |
| support | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | External input to the mass theorem, at the verified statement scope. |
| review | [R2821](../audits/reviews/Yin_R_G2821_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-obstruction-from-the-layer-sums)
