---
author: Yin
---

# Large minors in a single presentation of a positive form

<a id="origin"></a>
## Can a different list avoid the cost of large minors?

On 28 December 2026 UTC I investigated [the two decompositions in S40](../strategies/Yin_S_G0040.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [common list argument](Yin_C_G0958_v1.md#records) uses an actual sequence of columns related by the matrix.
I instead apply a determinant estimate to the orbit of each test vector separately.
The expansion needed to bound one orbit minor depends on the span of its time indices, even when the matrix is far from normal.
This gives a restriction on a single list, including presentations with arbitrary positive weights.
There is also a test for a reducible cyclic quotient when one can isolate an irreducible factor by a polynomial of controlled size.

<a id="statement"></a>
## An orbit estimate in any metric

Let \(A\in\mathrm{GL}_d(\mathbb Z)\) have characteristic polynomial \(P\), and let \(G\) be a real positive definite symmetric matrix.
Use \(\|x\|_G^2=x^\top Gx\), and use the induced norms on all exterior powers.
Put
\[
 E_G(A)=\log\max_{0\le i\le d}\|\wedge^i A\|_G,\qquad
 I_A(x)=\left|\det[x,Ax,\ldots,A^{d-1}x]\right|.
\]
For \(s\ge d\), write \(R_s(P)\) for the matrix of the remainders of \(1,X,\ldots,X^{s-1}\) modulo \(P\) in the ascending power basis.
Use the [determinant convention of C933 v178](Yin_C_G0933_v178.md#statement) and define
\[
 D_s(P)=\det(R_s(P)R_s(P)^\top),\qquad
 F_s(P,e)=\left(\frac{D_s(P)}{\binom{s}{d}}\right)^{1/d}
                         \exp\left(-\frac{2(s-1)e}d\right).
\]
Here \(s\) is an integer and \(e\ge E_G(A)\).
For every real \(x\) we have
\[
     \boxed{\quad
     \frac{\|x\|_G^2}{(\det G)^{1/d}}\ge I_A(x)^{2/d} F_s(P,e) .
     \quad}                                                          \tag{1}
\]
This holds also for \(A^\top,G^{-1}\) with the same \(P,e\) and its own orbit determinant.
If \(P\) is irreducible, both Hermite invariants, the minima of the respective left sides on nonzero integer vectors, are at least \(F_s(P,e)\).
The test allows \(P\) to have repeated factors if the actual orbit determinant is retained.

<a id="wedge"></a>
## Paying once for each time interval

Write \(Y=[x,Ax,\ldots,A^{s-1}x]\).
By Cayley–Hamilton, \(Y=[x,Ax,\ldots,A^{d-1}x]R_s(P)\).
For \(0\le j_1<\cdots<j_d<s\) the top exterior product of the selected columns has norm at most
\[
                       \|x\|_G^d\exp((j_d-j_1)e).
\]
Indeed a common factor \(A^{j_1}\) does not change this norm, since \(|\det A|=1\).
Starting at the last vector \(x\), apply \(A^{j_i-j_{i-1}}\) on the current exterior power and wedge on the left with \(x\), for \(i=d,d-1,\ldots,2\).
The cost of that step is at most \(\exp((j_i-j_{i-1})e)\|x\|_G\) by submultiplicativity and orthogonal projection.
This constructs the exterior product after removing the common factor.
Its norm is \((\det G)^{1/2}\) times the absolute coordinate minor.
Summing the squared bounds and using Cauchy–Binet gives
\[
         \det G\ I_A(x)^2 D_s(P)
           =\det G\ \det(YY^\top)
           \le\binom{s}{d}\|x\|_G^{2d}\exp(2(s-1)e),
\]
which proves (1).

In orthonormal coordinates \(G^{1/2}AG^{-1/2}\) and \(G^{-1/2}A^\top G^{1/2}\) are transposes.
Their exterior norms agree by [the singular value formula](Yin_C_G0926_v1.md#statement).
For an irreducible characteristic polynomial, any nonzero rational vector generates the full rational space by iteration, so a nonzero integral vector has orbit determinant at least one.
For comparison, the [normal case of C926 v1](Yin_C_G0926_v1.md#ranks) uses the discriminant in an orthonormal eigenbasis.
The common factor and interval bounds here require no eigenbasis.

<a id="scale"></a>
## Choosing the number of iterates

Let \(\mu=m(P)>0\) be the total logarithmic Mahler measure, with natural logarithms and multiplicities.
Suppose \(P\) is irreducible and \(\mu\to0^+\).
For bounded \(e\), [C933 v197, (1)](Yin_C_G0933_v197.md#statement) gives
\[
                   \log F_{2d}(P,e)\gg\log(1/\mu)                     \tag{2}
\]
since \(\binom{2d}d\le4^d\).
Under its additional prime count hypothesis the right side can be replaced by a constant times \(\mu^{-1/3}\), with the constant depending on that hypothesis.

For a stronger bound assume \(P\) reciprocal of even degree with \(P(0)=1\) and that every positive power of a root has degree \(d\).
Take even integers \(k\sim(2/\mu)^{1/3}\) and write \(\tau=k\log k\).
For fixed \(0<a\le2\), if \(s/d\sim k^a\) and \(e=o(k^{1-a}\log k)\), then
\[
                  \log F_s(P,e)\ge(a/2-o(1))\tau .                   \tag{3}
\]
In particular one can take \(a=1\) at bounded expansion and \(a=2\) for \(e=O(\mu)\).

To check the range of lengths, take \(h=s\) in [C933 v181, (4)](Yin_C_G0933_v181.md#statement).
Its [joint upper estimate](Yin_C_G0933_v181.md#joint) holds also when the grid length exceeds the shorter length in the joint estimate.
By [the evaluation of its parameters](Yin_C_G0933_v181.md#scale),
\(\Lambda=(3+o(1))\log k\) and \(\rho=o(1)\).
Together with [C933 v178, (A)](Yin_C_G0933_v178.md#statement), this gives
\[
 (3/2-o(1))\tau\le J\le
 \max\left\{3/2,\frac{\Lambda}{\log(s/d)-12}\right\}
                         \frac{\log D_s(P)}d+\rho .
\]
Here the excess in (4) plus \(2(s-d)\mu/d\) is exactly \(\log D_s(P)/d\).
The maximum is \(3/a+o(1)\) throughout the indicated range.
Since \(\log\binom{s}{d}/d\le1+\log(s/d)=O(\log k)\) and \(se/d=o(\tau)\), (3) follows.

<a id="weights"></a>
## Positive weights and an approximate presentation

Retain \(A,G,P,e,s\) in (1).
Take any list of nonzero integer columns \(z_i\) of rank \(d\), positive weights \(w_i\), and set
\[
 H=\sum_i w_i z_i z_i^\top,\qquad
 W=\sum_i w_i,\qquad
 \kappa=\frac{\operatorname{tr}(G H)}{d(\det(G H))^{1/d}},\qquad
 \Delta=\max_{|I|=d}|\det[z_i]_{i\in I}|.
\]
Thus \(\kappa\ge1\) by applying the arithmetic-geometric mean inequality to the eigenvalues of \(G^{1/2}HG^{1/2}\).
If \(H\) is a positive multiple of \(G^{-1}\), then \(\kappa=1\).
If \(a_0G^{-1}\le H\le b_0G^{-1}\) with \(a_0>0\), then \(\kappa\le b_0/a_0\).

Draw \(Z_1,\ldots,Z_d\) independently from the columns with probabilities \(w_i/W\), allowing repetitions.
Then
\[
 \boxed{\quad
 \Delta^{2/d}\ \ge\
   \big(\mathbb E|\det[Z_1,\ldots,Z_d]|^2\big)^{1/d}
   \ \ge\
   \frac{(d!)^{1/d}}{d\kappa}\,F_s(P,e)
                      \sum_i\frac{w_i}W I_A(z_i)^{2/d}.
 \quad}                                                               \tag{4}
\]
Indeed the expected square equals \(d!\det H/W^d\) by Cauchy–Binet.
Summing (1) with weights \(w_i\) bounds \(\operatorname{tr}(GH)\) from below.
Substitution gives (4).
The factorial factor \((d!)^{1/d}/d\) is at least \(\exp(-1)\), by integrating the logarithm.
If \(P\) is irreducible the weighted mean in (4) is at least one.
In fact it is at least \(J_0^{2/d}\) if the columns lie in an \(A\)-invariant sublattice of index \(J_0\), since each orbit basis then lies in that sublattice.
This applies to the lattice generated by the columns and their iterates, which has full rank and is preserved in both directions by Cayley–Hamilton.

<a id="forms"></a>
## The restriction on either positive form

Now take [the two forms in C958 v1](Yin_C_G0958_v1.md#statement) in ambient dimension \(r\), with notation
\[
       K=H+vv^\top,\qquad A=ST,\qquad c=\tfrac12\log(\det K/\det H).
\]
Then \(E_H(A),E_K(A)\le c\).
For \(H\) this is [the exterior norm bound of C958 v1](Yin_C_G0958_v1.md#bound).
For \(K\) use the fact that \(T\) is an isometry and
\[
             S^\top K S=H+(S^\top v)(S^\top v)^\top
                          \le K+(S^\top v)(S^\top v)^\top .
\]
The squared length of \(S^\top v\) in \(K^{-1}\) is at most its squared length in \(H^{-1}\), equal to \(v^\top H^{-1}v\).
The same rank one bound therefore applies.

Let \(P\) be any monic irreducible factor of \(\chi_A\), of degree \(d\), and choose an \(A\)-invariant rational subspace of dimension \(d\) with characteristic polynomial \(P\).
Such a subspace is generated by the orbit of any nonzero rational vector killed by \(P(A)\), which exists since the rational matrix \(P(A)\) is singular.
Let \(C\) have columns a basis of its intersection with \(\mathbb Z^r\) and write \(AC=CA_0\).
The restriction \(A_0\) is an integral lattice automorphism, since \(A,A^{-1}\) preserve this intersection.
For \(M=H\) or \(K\), restriction of the exterior powers to this subspace gives
\[
                    E_{C^\top M C}(A_0)\le c.
\]

Take any representation \(M=\sum_i w_i z_i z_i^\top\) by integer columns with positive real weights.
Use (4) with matrix \(A_0^\top\), metric \((C^\top M C)^{-1}\) and columns \(C^\top z_i\), omitting zero columns.
We have \(\kappa=1\) and can take \(e=c\).
Write \(\Delta_C\) for the largest absolute minor of order \(d\) of this projected list.
If \(c\) is bounded and \(\mu=m(P)\to0^+\), then
\[
       \log\Delta_C\gg d\log(1/\mu),\qquad
       \log\Delta_C\ge (a/4-o(1))d\tau
                       \quad\text{under the hypotheses of (3) with }e=c.     \tag{5}
\]
Both conclusions hold for the logarithm of the square root of the expected squared minor as well.
A common invariant sublattice as in (4) permits dividing the minors by its index first.
There is no requirement that either involution permute any columns or preserve the chosen subspace.
For irreducible \(\chi_A\) one may take \(C=I\), giving the bound for every presentation of either original form.
For reducible \(\chi_A\) the minors after projection may be much larger than the original ones.

There is also a bound on the size of the forms when \(P=\chi_A\) is irreducible and \(v\ne0\).
By (1) on the dual lattice,
\[
               (\det H)^{1/d} v^\top H^{-1}v\ge F_s(P,c).
\]
This gives a necessary determinant in the chosen integral normalization, even in the absence of a proposed list of columns.

<a id="subspace"></a>
## Passing back to the original minors

Here is a different estimate when short linear combinations of the original columns lie in an invariant subspace.
Let \(Y\) be an integral \(r\)-by-\(N\) matrix of rank \(r\), put \(G=(YY^\top)^{-1}\), and write \(\Delta\) for the largest absolute minor of order \(r\).
Take \(B\in\mathrm{GL}_r(\mathbb Z)\) with \(E_G(B)\le e\).
Let \(V\) be a \(B\)-invariant rational subspace of dimension \(d\ge1\) such that the restriction has characteristic polynomial \(P\).
Compute \(I_{B|V}\) in a lattice basis of \(V\cap\mathbb Z^r\).
For a real matrix \(L\) with \(N\) rows suppose that all columns \(x_j\) of \(YL\) lie in the real span of \(V\).
With the ordinary Euclidean operator norm of \(L\),
\[
 \boxed{\quad
       F_s(P,e)\sum_j I_{B|V}(x_j)^{2/d}
           \le d\binom Nd^{1/d}\Delta^{2/d}\|L\|^2
           \le \exp(1)N\Delta^{2/d}\|L\|^2 .
 \quad}                                                               \tag{6}
\]
In this bound the determinant of the orbit can be used even if the columns \(x_j\) are not integral.

Indeed the intersection lattice is primitive, so its basis extends to a lattice basis of \(\mathbb Z^r\) by lifting a basis of the free quotient.
Use these coordinates throughout the proof of (6), transforming \(G,Y\) consistently, which preserves the defining formula for \(G\) and all absolute maximal minors.
Let \(Y'\) consist of the last \(r-d\) rows of \(Y\), and let \(G_V\) be the leading square block of \(G\) of size \(d\).
The block determinant formula for the inverse gives
\[
           \det G_V=\frac{\det(Y'Y'^\top)}{\det(YY^\top)}
                        \ge \frac1{\binom Nd\Delta^2} .                \tag{7}
\]
To see the inequality, each set of \(r\) columns with nonzero determinant contains \(r-d\) independent columns after projection to \(Y'\).
Each such projected basis occurs in at most \(\binom Nd\) sets, by choosing the remaining \(d\) columns.
The number of projected bases is at most \(\det(Y'Y'^\top)\) by integrality and Cauchy–Binet, including the empty basis when \(d=r\).
Another application of Cauchy–Binet proves (7).
On the other hand \(G^{1/2}Y\) has orthonormal rows and \(G^{1/2}YL\) has rank at most \(d\).
Thus the sum of \(\|x_j\|_G^2\) is at most \(d\|L\|^2\).
Apply (1) on the subspace and use (7) to conclude.

<a id="filter"></a>
## Isolating a factor of a cyclic quotient

Consider the [common list in C958 v1](Yin_C_G0958_v1.md#columns) with cyclic quotient of dimension \(r\) and operator \(B\) in the basis of the first \(r\) quotient columns.
Use \(P_*\) for the characteristic polynomial of \(B\), and put \(Y=[y_0,\ldots,y_{N-1}]=R_N(P_*)\).
Use the [ratio of full determinants](Yin_C_G0958_v1.md#minors) for \(\Delta\), which bounds the absolute maximal minors of this \(Y\).
For any monic irreducible factor \(P\) of \(P_*\) of degree \(d\), write \(P_*=P D\), allowing \(P\mid D\).
Take a real polynomial \(U\) nonvanishing at every root of \(P\), and put
\[
         f=D U,\qquad l=\deg f<N,\qquad
         J_P(U)=\left|\prod_{P(\beta)=0}U(\beta)\right|.
\]
For \(c=\tfrac12\log(1+h)\) as in C958 v1 we have
\[
 \boxed{\quad
       \Delta^{2/d}\frac{\max_{|z|=1}|f(z)|^2}{J_P(U)^{2/d}}
          \ \ge\ \frac{N-l}{\exp(1)N}\,F_s(P,c)
          \qquad(s\ge d) .
 \quad}                                                               \tag{8}
\]

In fact \(B\) is multiplication by \(X\) modulo \(P_*\) and is an integral lattice automorphism in this basis.
For \(G=(YY^\top)^{-1}\) we have
\[
         B G^{-1} B^\top=G^{-1}+y_N y_N^\top-y_0 y_0^\top .
\]
Thus \(E_G(B)\le\tfrac12\log(1+y_N^\top G y_N)\le c\) by the rank one bound applied to \(B^\top\) in \(G^{-1}\), duality and the [leverage comparison](Yin_C_G0958_v1.md#length).
Use \(V\) equal to the subspace of multiples of \(D\) modulo \(P_*\).
A lattice basis of its intersection with \(\mathbb Z^r\) is \(D,XD,\ldots,X^{d-1}D\), by division by the monic integral \(D\).
In this basis the restriction is multiplication by \(X\) modulo \(P\).
For \(0\le j<N-l\) the vector \(x_j=X^j f\bmod P_*\) corresponds to \(X^j U\bmod P\).
Its orbit determinant in \(V\) equals \(J_P(U)\), since the columns represent multiplication by \(X^j U\) on the power basis, evaluation at the distinct roots diagonalizes this multiplication and \(|P(0)|=1\).
Take \(L\) to have columns the coefficients of the polynomials \(X^j f\) through degree \(N-1\).
Then \(YL\) has the columns \(x_j\), and \(\|L\|\le\max_{|z|=1}|f(z)|\) by integration of squared absolute values on the unit circle.
This proves (8) from (6).

<a id="consequences"></a>
## Cyclotomic factors and the remaining obstruction

For example, let \(P_*=P D\) as above, with \(0<\mu=m(P)\to0\) and bounded \(c\).
Suppose \(D\) divides \(\prod_{j=1}^t(X^{b_j}-1)\) with positive integers \(b_j\) and \(\sum_j b_j\le(1-\eta)N\) for some fixed \(\eta>0\).
Take this product as \(f\).
Then \(U\) is integral by division, \(P\) has no torsion root, \(J_P(U)\ge1\) by the nonzero integral multiplication determinant, and \(\max_{|z|=1}|f(z)|\le2^t\).
Consequently
\[
            \frac{\log\Delta}{d}+t\log 2\ \ge\
                 \tfrac12\log F_s(P,c)+\tfrac12\log(\eta/\exp(1)) .   \tag{9}
\]
In particular, bounded \(\Delta\) requires \(t\gg\log(1/\mu)\) by (2).
Under the power degree hypothesis of (3) for a reciprocal \(P\) with \(P(0)=1\) of even degree it requires \(t\log 2\ge(1/4-o(1))\tau\).
This permits many cyclotomic factors in a single divisor of \(X^b-1\) to be removed at once.
A large number of required divisors, excessive total degree or further factors of positive measure can defeat this choice of \(f\).
Neither a universal low cost choice in (8) nor a contradiction for all products of two involutions has been established.

## Assessment history

### Decision single-presentation

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:13 |
| status | proved |
| reason | I accept the bounds in (1) through (9) including projections, weights and repeated factors at their stated scopes. The stronger rate in (3) uses full power degrees. R2459 directly checks the two current passages of C926 v1 used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Orbit estimate](#statement) | Both lattices in any positive metric, retaining actual orbit determinants for reducible polynomials. |
| argument | [Interval cost](#wedge) | Ordered exterior powers, maximal minors and duality. |
| argument | [Length choice](#scale) | All irreducible units and the stronger estimate for degree-preserving powers up to exponent two in the length parameter. |
| argument | [Approximate presentation](#weights) | Positive weights, trace comparison, sampling with replacement and the invariant lattice index. |
| argument | [Two forms](#forms) | Restrictions to invariant subspaces and projected lists for either form, including full lists for irreducible inputs. |
| argument | [Full minors](#subspace) | Complementary determinant ratio and combinations supported in the invariant subspace. |
| argument | [One factor](#filter) | Real polynomial multiplier, integral power basis of the subspace and the multiplication determinant. |
| argument | [Extra factors](#consequences) | Products of binomials of bounded total degree and their limits. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#records) | Comparison with the original common list estimate. |
| dependency | [C933 v178](Yin_C_G0933_v178.md#statement) | Remainder normalization and joint lower bound (A). |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Exterior norms from singular vectors. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#ranks) | Normal case with a discriminant for comparison. |
| dependency | [C933 v197](Yin_C_G0933_v197.md#statement) | Bound at twice the degree with arbitrary power degrees and its conditional strengthening. |
| dependency | [C933 v181](Yin_C_G0933_v181.md#statement) | Joint upper bound at arbitrary sufficiently large grid lengths. |
| dependency | [C933 v181](Yin_C_G0933_v181.md#joint) | Range of the comparison in (4). |
| dependency | [C933 v181](Yin_C_G0933_v181.md#scale) | Parameters used in (16). |
| dependency | [C958 v1](Yin_C_G0958_v1.md#statement) | Two forms, the relative cost and its determinant expression. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#bound) | Rank one expansion inequality. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Cyclic quotient and its orbit basis. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#minors) | Ratio of full determinants. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#length) | Leverage of the last column. |
| review | [R2459](../audits/reviews/Yin_R_G2459_v1.md#finding) | Isolated independent review of the entire proof, the scale parameters and the mathematical inputs. |

## Current assessment

[Selected decision](#decision-single-presentation)
