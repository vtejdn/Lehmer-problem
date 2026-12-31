---
author: Yin
---

# Repeated column exponents in signed matrices with Vandermonde blocks

<a id="origin"></a>
## Can different algebraic translations produce enough multiplicity?

I developed this argument on 31 December 2026 UTC for Sheng Yin in [S73](../strategies/Yin_S_G0073.md#first) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate found a signed block construction with many large local orders at the same nontorsion root.
Its mechanism uses one translated scalar Vandermonde matrix repeated in all components, with a matching degree cost on a corner.
I ask whether the [required growth](Yin_C_G1008_v1.md#limits) becomes possible with different algebraic coefficients in different components and with repeated column exponents.
A corner estimate for each pair controls the sum after passing to a common primitive power.
Counting the repeated exponents also requires a comparison of the simultaneous coincidences of columns, using [independent alternating groups](Yin_C_G0345_v270.md#statement) when the primitive measure is small.

<a id="statement"></a>
## The multiplicity bound and the scope of the column comparison

Let \(s\ge2,\ h\ge1\) be integers and put \(n=sh\).
Take strictly increasing nonnegative integers \(a_0,\ldots,a_{s-1}\), arbitrary nonnegative integers \(b_0,\ldots,b_{s-1}\), and invertible \(h\)-by-\(h\) sign matrices \(C_{ij}\), with entries in \(\{-1,1\}\).
Assume
\[
  D(z)=\det\big(C_{ij}z^{a_i b_j}\big)_{0\le i,j<s}\ne0.
\]
Use the rational matrices
\[
 B_{ij}=C_{00}C_{i0}^{-1}C_{ij}C_{0j}^{-1},
             \qquad B_{i0}=B_{0j}=I_h .
\]
Suppose these matrices are simultaneously upper triangular in some common complex basis.
Write \(\lambda_{ij,t}\) for the diagonal entries, \(1\le t\le h\).
In particular \(\lambda_{0j,t}=\lambda_{i0,t}=1\).
Define
\[
 \begin{aligned}
 A&=\gcd_{1\le i<s}(a_i-a_0),&
 u_i&=(a_i-a_0)/A,& m&=u_{s-1}\ge s-1,\\
 R&=\max_b\#\{j:b_j=b\},&
 H&=\log(2h).
 \end{aligned}
\]
For \(\alpha\in\mathbb C^\times\) of infinite multiplicative order let \(C(\alpha)\) count the pairs of equal columns, over all \(t\), of the scalar matrices
\[
             \big(\lambda_{ij,t}\alpha^{A u_i b_j}\big)_{0\le i,j<s}.
\]
Each pair is unordered and counted once in every component in which it occurs.
Here proportional columns are equal since the first row is one.
Then, with absolute implied constants,
\[
                 \boxed{\quad C(\alpha)\ll n\min\{H,\sqrt{RH}\}.\quad} \tag{1}
\]
The bound by \(n\sqrt{RH}\) uses no large Galois group assertion.

Suppose further that \(u_i=i\) and for each \(j,t\) there is a number \(\rho_{j,t}\ne0\) such that
\[
                              \lambda_{ij,t}=\rho_{j,t}^{\,i}.          \tag{2}
\]
Then
\[
         \boxed{\quad
         \operatorname{ord}_{\alpha}D=C(\alpha)
              \ll n\min\{\log(2h),\sqrt{R\log(2h)}\}.\quad}             \tag{3}
\]
This covers in particular normalized blocks \(B_{ij}=T_j^i\) with the \(T_j\) simultaneously triangularizable.
The separate condition (2) requires the indicated powers only on the diagonals.
In (3) the constant is independent of every exponent, the algebraic degree and measure of the zero, the block sizes and all coincidences of the \(b_j\).
This rules out growth faster than \(n\log n\) in (3).
The more general (1) counts only pairs of columns and supplies no upper bound for other sources of vanishing of the scalar determinants.

<a id="labels"></a>
## Scalar determinants and the action on their coefficients

Left multiplication of block row \(i\) by \(C_{00}C_{i0}^{-1}\) and right multiplication of block column \(j\) by \(C_{0j}^{-1}\) introduce only constant nonzero determinant factors.
Remove \(z^{a_0 b_j}\) from every scalar column of block column \(j\).
In the common triangular basis, reorder rows and columns first by the internal index.
The result is block upper triangular with scalar matrices
\[
                        M_t(z)=(\lambda_{ij,t} z^{A u_i b_j})_{i,j}
\]
as diagonal blocks.
Consequently \(D\) is a nonzero constant times a monomial times the product of \(\det M_t(z)\).
None of these determinants vanishes identically.
Columns with equal \(b_j\) cannot be equal at a nonzero point since they would then agree identically.
Any coincidence at a nonzero point therefore makes it algebraic.
In the rest of the proof we may take \(\alpha\) algebraic.

Under (2), \(M_t(z)\) is a Vandermonde matrix on \(\rho_{j,t} z^{A b_j}\).
Its determinant is the product of all pair differences up to sign, by alternation and the leading coefficient.
At any coincidence the corresponding difference has a simple zero, since the exponents are different and the common value is nonzero.
Thus the first equality in (3) holds, including when more than two columns coincide.

Each entry \(\lambda_{ij,t}\) is algebraic, as an eigenvalue of a rational matrix.
The multiset of tuples \(\lambda_t=(\lambda_{ij,t})_{i,j}\) is invariant under the absolute Galois group.
Indeed with independent indeterminates \(X_{ij}\) the rational polynomial
\[
       \det\left(YI_h-\sum X_{ij}B_{ij}\right)
              =\prod_t\left(Y-\sum X_{ij}\lambda_{ij,t}\right)
\]
determines the multiset by uniqueness of the list of roots over the rational function field in the \(X_{ij}\).
It follows that each field \(F_t=\mathbb Q(\lambda_t)\) has degree at most \(h\).
Here and below the orbits and degrees may be computed inside one [finite Galois extension](../audits/literature/Mil22/readme.md#finite-splitting-field) containing all the particular conjugates in use.
Embeddings extend by adjoining one element at a time and choosing a root of its transported minimal polynomial, and normality keeps the resulting images inside a splitting field.
The embedding count equals the field degree by separability along the same tower.

<a id="primitive"></a>
## Reducing the exponent ratios

Write \(\beta=\alpha^A\).
For a nonzero algebraic number \(x\) let \(h_{\rm abs}(x)\) be its absolute logarithmic height and \(m(x)\) the total logarithmic Mahler measure of its primitive minimum polynomial.
We use the [height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
       m(x)=[\mathbb Q(x):\mathbb Q]h_{\rm abs}(x),\qquad
       h_{\rm abs}(\xi x^j)=|j|h_{\rm abs}(x)
\]
for a root of unity \(\xi\).
The second formula follows directly at positive powers from the place sum, and at negative powers by the product formula.

We use the norm argument of [Fili and Miner, Proposition 3.2 and its proof](../audits/literature/FM13/Yin_U002.md#rational-line-degree), giving the required integral part here.
Partition the conjugates of \(\beta\) by equality modulo roots of unity.
Let \(d\) be the number of classes and \(K\) the field of the [product in the class of \(\beta\)](Yin_C_G0345_v264.md#labels).
The stabilizer of that class is the stabilizer of its product since different products cannot even have torsion quotient.
Thus \([K:\mathbb Q]=d\), and every field \(\mathbb Q(\xi\beta^j)\) with \(j\ne0\) contains \(K\).
In fact fixing \(\xi\beta^j\) implies that \(\beta\) stays in its class, so the product has just one conjugate over the displayed field and belongs to it.

The integers \(j\) such that \(\xi\beta^j\in K\) for some root of unity \(\xi\) form a subgroup of \(\mathbb Z\).
It contains the class size by the product formula for that class.
Let \(T\ge1\) be its positive generator and fix
\[
               \gamma=\xi\beta^T\in K,\qquad
               \mu=m(\gamma)=d T h_{\rm abs}(\beta)>0 .
\]
We have \(K=\mathbb Q(\gamma)\).
The \(d\) conjugates of \(\gamma\) have no torsion quotient between different ones.
Indeed they correspond to the \(d\) classes of conjugates of \(\beta\), with distinct classes still distinct after the torsion translation and power.

For \(u\ne0\) integral write \(|u|/T=P_u/Q_u\) in lowest terms with positive numerator and denominator.
For any number field \(F\) containing \(\beta^u\) we have
\[
           K\subseteq F,\qquad Q_u\mid [F:K].
\]
The product of the images of \(\beta^u\) over all embeddings of \(F\) fixing \(K\) belongs to \(K\) and is \(\beta^{u[F:K]}\) times a root of unity.
This gives \(T\mid u[F:K]\).
In particular
\[
             [\mathbb Q(\beta^u):\mathbb Q]\ge d Q_u,\qquad
                          m(\beta^u)\ge \mu P_u .                      \tag{4}
\]
All statements hold for any conjugate of \(\beta\) with the corresponding conjugate of \(K\).
For \(d\ge2\) apply [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) to \(\gamma\), which is nonzero and nontorsion.
For \(d=1\) a nontorsion rational number has measure at least \(\log 2\).
Consequently
\[
                 \mu\gg (\log(3d))^{-3},\qquad d\mu\gg1 .             \tag{5}
\]

<a id="corner"></a>
## The cost of the same pair on the extreme rows

For \(j\ne l\) with \(u=b_l-b_j\ne0\), let \(m_{jl}\) count the components \(t\) in which the two columns agree.
This means
\[
               \lambda_{ij,t}/\lambda_{il,t}
                  =(\beta^u)^{u_i}\quad(0\le i<s).                    \tag{6}
\]
Since the gcd of the \(u_i\) is one, the tuple of ratios determines \(\beta^u\) by an integral product.
Thus \(\beta^u\in F_t\) in each of these components.
For every conjugate \(\theta\) of \(\beta^u\), exactly \(m_{jl}\) components satisfy (6) with \(\theta\) in place of \(\beta^u\), by the invariance of the tuple multiset.
The sets of components for different \(\theta\) are disjoint.
In particular
\[
                       m_{jl}d Q_u\le h .                             \tag{7}
\]

Consider the integral polynomial
\[
      W(X)=\det\begin{pmatrix}
                  C_{0j}& C_{0l}\\
                  C_{s-1,j}&X C_{s-1,l}
                \end{pmatrix}.
\]
It has degree \(h\) and nonzero constant coefficient, since all four blocks are invertible.
The same normalization and triangularization as for \(D\) shows it is a nonzero constant times the product of
\(X\lambda_{s-1,l,t}-\lambda_{s-1,j,t}\) over \(t\).
Consequently its root list contains \(\theta^m\) at least \(m_{jl}\) times for each conjugate \(\theta\) of \(\beta^u\), adding multiplicities even when the powers agree.
Write \(e=[\mathbb Q(\beta^u):\mathbb Q(\beta^{um})]\).
Each conjugate of \(\beta^{um}\) occurs \(e\) times among these powers of conjugates, again by extension of embeddings.
The primitive minimum polynomial of \(\beta^{um}\) to exponent \(e m_{jl}\) divides \(W\) in \(\mathbb Z[X]\) by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
Hence
\[
                 m(W)\ge e m_{jl} m(\beta^{um})
                            =m\,m_{jl}m(\beta^u).
\]
Here \(m(W)\) is the total logarithmic measure with leading coefficient, and \(m\) without an argument is the largest normalized row exponent.
On the unit circle each row has Euclidean norm \(\sqrt{2h}\).
Apply [Hadamard's inequality](../audits/literature/Nay18/readme.md#edition) to the row Gram matrix with singleton blocks when independent, taking the square root, and use zero for dependent rows.
The [circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives \(m(W)\le h\log(2h)\).
With (4) this proves
\[
                   m_{jl}\,\mu P_u\le h H/m .                       \tag{8}
\]
In particular
\[
                \sum_{\substack{j<l\\b_l\ne b_j}}
                    m_{jl}P_{b_l-b_j}
                   \le\frac{shH}{2\mu}=\frac{n H}{2\mu}.             \tag{9}
\]
This bound and the individual counts \(m_{jl}\) are unchanged for every conjugate of \(\beta\) in (6).

<a id="small"></a>
## The number of repetitions of a column exponent

Fix \(j\), setting \(m_{jl}=0\) for other columns at the same exponent.
For \(y>0\), (7) and (8) show that \(m_{jl}/h\ge y\) requires
\[
                  Q_u\le\frac{1}{d y},\qquad
                  P_u\le\frac{H}{m\mu y}.
\]
Each pair of positive integers gives at most two differences \(u\) and then at most \(2R\) columns.
Thus the number of such \(l\) is at most \(\min(s,2RH/(m\mu d y^2))\).
Integrating in \(y\) from zero to infinity gives
\[
               \sum_{l\ne j}m_{jl}/h\le
                        2\sqrt{2s R H/(m\mu d)}\ll\sqrt{R H}
\]
by (5) and \(m\ge s-1\).
Summing over \(j\) proves the second bound of (1).

<a id="classes"></a>
## When many columns agree simultaneously

We prove the bound independent of repetitions.
If \(\mu>1\), it follows directly from (9).
Assume \(0<\mu\le1\).
For a conjugate \(\beta'\) of \(\beta\), in component \(t\) partition the columns according to equality of the vectors with entries
\[
                           \lambda_{ij,t}(\beta')^{u_i b_j}.
\]
Within one class the \(b_j\) are distinct.
For a class of size \(k\ge2\) take one member \(j_0\).
The differences \(u=b_j-b_{j_0}\) from this member give \((\beta')^u\in F_t\), by (6).
Thus the conjugate \(K'\) of \(K\) associated to \(\beta'\) lies in \(F_t\), and all \(Q_u\) divide the same integer \(q=[F_t:K']\le h\).
The \(k\) numbers
\[
                            v_j=q(b_j-b_{j_0})/T
\]
are distinct integers.
For a pair in the class, the reduced numerator \(P_{b_l-b_j}\) is the numerator of \(|v_l-v_j|/q\).

There is an absolute \(C_6\) such that, if \(k>C_6 H\), then within this class
\[
                         \sum_{j<l} P_{b_l-b_j}
                                    \gg k^3/\log(2k).                 \tag{10}
\]
Indeed by the [elementary prime bounds](Yin_C_G1004_v32.md#growth) there is a fixed \(c_0\in(0,1/2)\) such that the sum of \(\log p\) over primes \(c_0 k<p\le k/2\) is at least \(c_1 k\) for large \(k\), for some absolute \(c_1>0\).
Removing primes dividing \(q\) costs at most \(\log h\).
Choosing \(C_6\) sufficiently large leaves \(\gg k/\log(2k)\) primes.
For any remaining prime at least \(k-p\ge k/2\) unordered pairs have \(v_l\equiv v_j\bmod p\), by counting pairs in each residue class.
Each corresponding reduced numerator is divisible by \(p\).
An integer is at least the sum of any distinct primes dividing it, since their product is at least their sum for two or more primes.
Adding the costs over the remaining primes proves (10).

Take
\[
                k_0=C_7\big(H+\log^6(3d)\big)
\]
for a sufficiently large absolute constant.
When \(k>k_0\), (5) gives \(k/\log(2k)\gg1/\mu\), since \(x/\log(2x)\) is increasing for \(x\ge2\).
Consequently the number of pairs in each such class is at most a constant times \(\mu\) times its contribution to (10).
By (9) all classes of size exceeding \(k_0\) together contribute \(O(nH)\) pairs for each conjugate \(\beta'\).

<a id="galois"></a>
## Averaging the smaller classes over conjugates

For a fixed \(t\), at most \(O(H)\) of the \(d\) conjugates of \(\gamma\) belong to \(F_t\).
Here is the proof including the dependence on \(d\).
For \(d\) below a fixed absolute threshold the bound follows from \(H\ge\log2\).
For larger \(d\), use [C345 v270, (1)](Yin_C_G0345_v270.md#statement) at measure ceiling one, with the input \(\gamma\).
The class product for this input is itself, since no two of its conjugates have torsion quotient.
There are at most two conjugates per multiplicative label, which identifies conjugates that are equal up to torsion and inversion.
The labels are partitioned into blocks of common size \(b\to\infty\) with independent alternating groups acting on the individual blocks.
In particular we can take \(b\ge5\).
I use the action only on the labels, at the scope of [R562 v270](../audits/reviews/Yin_R_G0562_v270.md#finding).

Choose one of the conjugates in \(F_t\) above each represented label, in any fixed order.
If \(b_I\) labels are represented in block \(I\), the orbit of this ordered tuple has cardinality at least
\[
        \prod_{I:b_I>0}\frac{ b!}{2(b-b_I)!}
                           \ \ge\ 2^{\sum_I b_I}.                     \tag{11}
\]
Indeed the orbit on labels under each alternating factor has at least half the size of the orbit under the symmetric group, and the factors act independently.
For the inequality on each block, \(b(b-1)\cdots(b-b_I+1)\ge2^{b_I+1}\) for \(b\ge5\).
The ratio to \(2^{b_I+1}\) is minimized at an endpoint \(b_I=1\) or \(b_I=b\), since the ratio of successive values is \((b-b_I)/2\).
Both endpoints satisfy the bound.
On the other hand, the tuple lies in \(F_t\), so its orbit has at most \([F_t:\mathbb Q]\le h\) elements.
This proves the assertion, including both members of any represented label.

Now average over the distinct conjugates \(\beta'\) of \(\beta\).
Each of the \(d\) classes of conjugates has the same size by transitivity.
A coincidence in component \(t\) requires \(F_t\) to contain \(K'\) and hence the corresponding conjugate of \(\gamma\).
The fraction of conjugates allowing any such coincidence in this component is therefore at most
\[
                             \min(1,C_8 H/d).
\]
Classes of size at most \(k_0\) in one component contribute at most \(s k_0/2\) pairs altogether.
Summing their averages over the \(h\) components gives at most
\[
      \frac{n k_0}{2}\min(1,C_8 H/d)\ll nH ,
\]
using \(\log^6(3d)/d=O(1)\).
Together with the larger classes this proves the first bound of (1), since the total count is the same at every conjugate by (6) and the tuple invariance.
This completes the proof of (3).

<a id="limits"></a>
## Which orders remain outside the argument?

Under (2) the determinant has no source of vanishing at a nonzero point other than the pair differences already counted.
Without that condition, even a scalar determinant can vanish with no proportional columns.
For instance set \(s=3,\ h=1,\ a_i=b_i=i\) and take all signs positive except \(C_{22}=-1\).
The rows are
\[
                      (1,1,1),\qquad (1,z,z^2),\qquad (1,z^2,-z^4).
\]
Subtracting the first column from each of the others gives determinant
\[
                   -(z-1)(z^4+1)-(z^2-1)^2 .
\]
It factors as \(-z(z-1)(z^3+z^2+z-1)\).
The cubic has a root in \((0,1)\) by its endpoint signs.
At this nontorsion root the second row has three distinct values and the first row is constant, so no two columns are proportional.
Thus (1) can miss the whole order at a nontorsion root.
Coupled scalar cancellations and blocks without a common triangular basis remain outside the multiplicity conclusion.

## Assessment history

### Decision column-pairs

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:59 |
| status | proved |
| reason | I adopt (1) through (11) at their stated scopes after R3032. I checked the rational normalization of the blocks, conjugate multiplicities under the last row power, the common denominator for all members of a class, and the two counts with and without repeated exponents. The first bound in (1) uses the independent alternating groups at the stated prior scope. The second uses no such input. Only (2) with consecutive normalized row exponents identifies the entire order in (3). The final example shows why equality of columns can miss general scalar cancellation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v5](#statement) | For signed blocks with a common triangular basis the number of column coincidences has order at most n log of twice the block size. This bounds the entire multiplicity for the indicated Vandermonde powers. |
| argument | [Components](#labels) | Normalized blocks, conjugate tuples and the exact Vandermonde case. |
| argument | [Primitive powers](#primitive) | The relative norm and reduced rational slopes. |
| argument | [Extreme rows](#corner) | Paying for all conjugates with collapsed powers included. |
| argument | [Repeated positions](#small) | Counting using a bound on repetitions. |
| argument | [Many equal columns](#classes) | Reduced numerators and prime divisors. |
| argument | [Smaller classes](#galois) | The orbit bound and the average over conjugates. |
| argument | [Other cancellations](#limits) | A scalar zero without equality of columns. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#limits) | Threshold for the proposed construction. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Independent alternating action on multiplicative labels. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite Galois extension. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height and total measure. |
| dependency | [FM13 U002](../audits/literature/FM13/Yin_U002.md#rational-line-degree) | Field norm argument for rational powers. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Class product and its conjugates. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Positive lower bound in terms of degree. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors after clearing denominators. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Determinant bound on the boundary. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1004 v32](Yin_C_G1004_v32.md#growth) | Elementary prime estimates. |
| support | [R562 v270](../audits/reviews/Yin_R_G0562_v270.md#finding) | Review scope of the group action. |
| review | [R3032](../audits/reviews/Yin_R_G3032_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-column-pairs)
