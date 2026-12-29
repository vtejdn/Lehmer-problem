---
author: Yin
---

# Reusing integer samples and imposing congruences in the recurrence determinant

<a id="statement"></a>
## Which upper bounds still leave room for a large determinant?

On 29 December 2026 UTC I investigated [the length of a bounded solution](../strategies/Yin_S_G0062.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [determinant of samples](Yin_C_G0986_v4.md#identity) factors on the recurrence as a constant times a power of the Hankel determinant.
We can keep every equality between repeated samples and still bound the strength of the comparison.

Use the [recurrence and hypotheses on \(P\)](Yin_C_G0986_v1.md#count), with total logarithmic measure \(\mu>0\), degree \(d\), polynomial discriminant root \(\delta\) and length \(N\ge d\).
Write \(\mathcal E_N\subset\mathbb R^N\) for the real solution space.
The [log covolume per dimension](Yin_C_G0986_v2.md#growth) of its integer solutions is \(h_N\).
For \(x\in\mathcal E_N\) use the unique extension of \(x\) and put
\[
  D(x)=\det(x_{i+j})_{0\le i,j<d},\qquad H(x)=|D(x)|.
\]
All logarithms are natural.

Take a prescribed set \(Z\) of positions in \(\{0,\ldots,N-1\}\) and put
\[
  E=\{x\in\mathcal E_N:x_j=0\ (j\in Z)\},\qquad r=\dim E\ge1,\qquad
  b_r=\max(0,1-d/(2r)).
\]
Write \(\mathcal M\) for the maximum of \(H(x)^{1/d}\) on \(E\) with \(\|x\|_\infty\le1\).
We prove
\[
   \mathcal M\ \gg\ \frac{\delta^{b_r}}{\sqrt{\log(4N)}}
                         \exp(-dh_N/r).                                   \tag{1}
\]
There is also a [covariance bound](#covariance) determining \(\mathcal M\) within a factor \(O(\sqrt{\log(4N)})\).
All implied constants are absolute.

Suppose \(F\) is a polynomial on \(N\) real variables of degree \(K=ds\), \(s\) a positive integer, and
\[
                 |F(x)|=aH(x)^s\qquad (x\in E),\qquad a>0.                 \tag{2}
\]
For \(U>0\) the exact maximum of \((|F(x)|/a)^{1/K}\) over \(x\in E\) with \(\|x\|_\infty\le U\) is \(U\mathcal M\).
Consider also the integer vectors \(y\in[-U,U]^N\) with zeros at \(Z\) and a prescribed residue vector modulo a positive integer \(q\) compatible with those zeros.
We allow all such integer vectors in the following maximum, imposing no further recurrence equations.
If \(U\ge2qK\), then
\[
             \max_y (|F(y)|/a)^{1/K}\ \gg\ U\mathcal M.                   \tag{3}
\]
The same conclusion holds for [some exact linear constraints as well](#polarization), with the covering radius controlling the required size of \(U\).
A bound allowing every compatible residue vector in a nonempty collection can use any one of them for (3).

For the [nonzero determinants of samples](Yin_C_G0986_v4.md#identity), take the polynomial in the \(N\) actual entries, with a single variable for each position even if it is sampled in many columns.
Under the power hypothesis and with the notation there, \(K=ds\), \(a=\sqrt{\mathcal F}\), and (2) holds on all real solutions.
Indeed the column change in that proof applies to arbitrary coefficients in the exponential expansion, by multiplication of determinants even if some coefficients vanish.
When all offsets obey the cited length constraint we have \(K\le N\).
Thus (3) deals with arbitrary sharing and all the actual factors for these choices.
The chosen \(y\) need not itself satisfy the recurrence from its initial state.
The bound concerns the comparison using an upper bound valid throughout the specified class.

<a id="covariance"></a>
## A covariance estimate for the real maximum

For \(x\in E\) write
\[
 x_j=\sum_{i=1}^d c_i(x)\alpha_i^j,\qquad
 \ell_i(x)=P'(\alpha_i)c_i(x)
\]
where \(\alpha_i\) are the distinct roots of \(P\).
The \(c_i\) are unique complex linear forms on the complexification, determined by the first \(d\) entries.
By the Vandermonde factorization used in [the determinant identity](Yin_C_G0986_v4.md#identity),
\[
                       H(x)=\prod_i|\ell_i(x)|.
\]
For an integral solution each \(\ell_i(x)\) is a polynomial in \(\alpha_i\) with integer coefficients, the same polynomial for every \(i\).
Indeed applying the coefficient row of \(P(z)/(z-\alpha_i)\) to the initial \(d\) entries gives \(\ell_i(x)\), and monic division gives the assertion.
In particular these \(d\) linear forms on the rational space have conjugate coefficients.
For a nonzero rational solution none vanishes, by transitivity and uniqueness.
These facts need no condition on powers.

Let \(\mathcal B\) be the maximum of
\[
             \prod_i\left(\mathbb E|\ell_i(X)|^2\right)^{1/(2d)}
\]
over centered real Gaussians \(X\) supported in \(E\) with \(\mathbb E X_j^2\le1\) for each coordinate, allowing degenerate distributions.
The maximum exists by compactness of the positive semidefinite covariance matrices with diagonal bounded by one and range contained in \(E\).
It is positive since \(E\) is nonzero and rational.
Then
\[
          \mathcal M\gg
                    \mathcal B/\sqrt{\log(4N)},\qquad \mathcal M\le\mathcal B .
\]
For the upper bound take covariance \(xx^\top\).
For the lower bound take a maximizing Gaussian and write \(w_i^2=\mathbb E|\ell_i(X)|^2\).
At least one real component of each complex value has variance at least \(w_i^2/2\), so bounding its density by the maximum gives
\[
 \Pr(|\ell_i(X)|\le u w_i)\le 2u\quad (u>0),\qquad
 \mathbb E\log^+(w_i/|\ell_i(X)|)\le2
\]
by integration with \(u=e^{-t}\), \(t\ge0\).
With probability at least \(3/4\) the sum of these logarithms is at most \(8d\).
With probability at least \(1/2\) all coordinates have absolute value at most \(\sqrt{2\log(4N)}\) by the [Gaussian tail estimate](Yin_C_G0986_v5.md#cube).
The intersection has positive probability.
Rescaling gives the lower bound.

<a id="minor"></a>
## A lower estimate from conjugate minors

Use the covariance given by orthogonal projection onto \(E\).
In an orthonormal basis the \(w_i\) are the Euclidean norms of the rows of the matrix of the \(\ell_i\).
Let \(Y=E\cap\mathbb Z^N\) and \(v=\operatorname{vol}Y\).
Passing to an integral basis of \(Y\) multiplies the absolute values of all \(r\)-row minors by \(v\).
Choose an invertible minor with row set \(I\) of size \(r\), possible since the forms together are injective.
Write \(A_I\) for the corresponding determinant in the integral basis.
Let \(G\) be the Galois group of the splitting field.
The determinants for the translates of \(I\) are conjugate up to sign, so
\[
     v\left(\prod_i w_i\right)^{r/d}
          \ \ge\ \left(\prod_{\tau\in G}|\tau A_I|\right)^{1/|G|} .
          \tag{4}
\]
Indeed use the product of the row norms on every translate and average the logarithms, since each root belongs to a fraction \(r/d\) of the translates counted with multiplicity.

For a nonzero algebraic integer \(\beta\) in the splitting field put
\[
           b(\beta)=|G|^{-1}\sum_{\tau\in G}\log|\tau\beta|\ge0
\]
by the integral norm.
Since the columns are evaluations of integer polynomials, \(A_I\) is divisible by the Vandermonde product of its nodes in the ring of algebraic integers.
Before substitution the determinant is alternating in the nodes and is divisible over the integers by all their pairwise differences, hence by their product in the polynomial ring.
Thus
\[
 b(A_I)\ge\sum_{i<j,\ i,j\in I} b(\alpha_i-\alpha_j)
   \ge \max(0,2r/d-1)\tfrac d2\log\delta.
\]
For the last inequality, the weights on pairs are nonnegative and \(G\)-invariant with sum \(\tfrac d2\log\delta\) over all pairs.
For any pair, each label lies in a uniform translate of \(I\) with probability \(r/d\), so both lie there with probability at least \(2r/d-1\).
Average over these translates.

Finally \(v\le\exp(dh_N)\).
The lattice \(Y\) is the primitive kernel of restriction to the coordinates in \(Z\).
In the orthogonal quotient metric the quotient maps contractively and bijectively to a lattice of integer vectors, of covolume at least one by integral minors.
Covolumes multiply for the kernel and orthogonal quotient.
Combining these estimates with (4) and the covariance bound proves (1).

<a id="polarization"></a>
## Passing to an integer coset

Take a linear subspace \(W\) of \(\mathbb R^N\) containing \(E\) and a full lattice \(\Gamma\) in \(W\).
Assume every point of \(W\) is at distance at most \(R>0\) in the maximum norm from \(\Gamma\).
Given any coset \(z+\Gamma\) in \(W\), for \(U\ge4KR\) we claim
\[
  \max_{\substack{y\in z+\Gamma\\\|y\|_\infty\le U}}
       (|F(y)|/a)^{1/K}\ge U\mathcal M/(4e).                               \tag{5}
\]
Taking \(W\) to be the coordinate space with zeros on \(Z\), \(\Gamma=W\cap q\mathbb Z^N\) and \(R=q/2\) gives (3).

Choose the representative \(z\) with norm at most \(R\) and put \(A=(U-R)/K\).
Let \(B\) be the unit ball for the maximum norm in \(W\).
The convex hull of \(\Gamma\cap AB\) contains \((A-2R)B\).
Indeed maximize each linear functional on \((A-R)B\), then take a lattice point within distance \(R\).
This gives a support value at least \((A-2R)\) times its dual norm, proving containment by separation.
We have \(A-2R\ge U/(4K)\).

Take \(x\) attaining \(\mathcal M\) and independent random vectors \(v_1,\ldots,v_K\) in \(\Gamma\cap AB\) each with mean \((A-2R)x\).
Let \(F_K\) be the part of degree \(K\) of \(F\) and \(L\) its symmetric multilinear form, obtained by symmetrizing each monomial.
By (2) along the ray through \(x\), \(|F_K(x)|=a\mathcal M^K\).
For independent uniform signs \(\epsilon_i\), independent of the vectors, we have
\[
 \mathbb E_\epsilon\left[
    \left(\prod_i\epsilon_i\right)
     F\left(z+\sum_i\epsilon_i v_i\right)\right]
      =K!\, L(v_1,\ldots,v_K).
\]
Indeed each sign has to occur at least once within \(F\), forcing each to occur just once.
Taking expectations over the vectors gives \(K!(A-2R)^K F_K(x)\).
Every sampled point belongs to the required coset and cube.
Using \(K!\ge(K/e)^K\) by integration proves (5).

<a id="consequence"></a>
## A necessary condition for exclusion

Suppose a nonzero integer solution under consideration would give \(H\ge H_0>0\).
A contradiction by a strict upper estimate \(|F|<aH_0^s\) throughout either the real class in (2) with \(\|x\|_\infty\le U\) or any one of the classes in (5) at its stated size therefore requires
\[
    \frac1d\log H_0\ \ge\
       \log U+b_r\log\delta-\frac{d}{r}h_N-\tfrac12\log\log(4N)-O(1).
       \tag{6}
\]
In each comparison the proposed integer solution must of course lie in the class to be used.
In the unrestricted case \(Z=\varnothing\), the [upper estimate for \(h_N\)](Yin_C_G0986_v2.md#growth) gives the necessary bound
\[
  \frac1d\log H_0+\frac{(N-1)\mu}{d}
        \ge\log U+\log\delta-\tfrac12\log N-\tfrac12\log\log(4N)-O(1).
\]
For example, take \(N=d^{1+o(1)}\), \(\mu N/d=o(\log d)\), \(U=d^2\).
A comparison of this kind with no imposed zeros requires \(H_0^{1/d}\ge\delta d^{3/2-o(1)}\).
This includes (3) for the sample determinants with any \(q\le d^2/(2N)\).
Even with prescribed zeros, if \(r/d\ge\theta>0\) and \(U=d^B\) for fixed \(B>1/(2\theta)\), (6) requires \(H_0^{1/d}\ge d^{B-1/(2\theta)-o(1)}\), using \(\delta\ge1\).
Thus the lower estimate \(H\ge1\) is insufficient in these comparisons at the lengths relevant to [the single-solution criterion](Yin_C_G0986_v5.md#statement).
This leaves open the use of finer restrictions and of arithmetic relations giving stronger lower bounds.

## Assessment history

### Decision sampling

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:26 |
| status | proved |
| reason | I accept the bounds for real solutions, prescribed zeros and the specified lattice cosets. A nonzero sample determinant in the application means nonzero on the recurrence, so the polynomial factor in (2) is positive. The coset bound concerns the entire class, with no inference of an integral solution from relaxation alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C986 v6 statement](#statement) | All parameters, (1)–(3), real maximum, shared positions and nonzero sample factors. |
| argument | [Covariance](#covariance) | Conjugate forms, positivity, compactness, degenerate laws and both bounds. |
| argument | [Minors](#minor) | All ranks in (4), divisibility, pair frequencies, quotient volume and (1). |
| argument | [Polarization](#polarization) | Every indicated subspace, lattice and translate, support functions, signs and thresholds in (3) and (5). |
| argument | [Exclusion](#consequence) | Class membership, direction of (6), both asymptotic ranges and the comparison with C986 v5. |
| dependency | [C986 v1 recurrence](Yin_C_G0986_v1.md#count) | Polynomial hypotheses, extension, discriminant and full integer lattice. |
| dependency | [C986 v2 growth](Yin_C_G0986_v2.md#growth) | Upper bound in (1) for every \(N\ge d\). |
| dependency | [C986 v4 identity](Yin_C_G0986_v4.md#identity) | Time and offset constraints, Hankel factorization, full factor in (3) and extension to real solutions. |
| support | [C986 v5 criterion](Yin_C_G0986_v5.md#statement) | Scale and exponent of the proposed single-solution bound. |
| dependency | [C986 v5 cube](Yin_C_G0986_v5.md#cube) | Coordinate tails and prescribed zero positions. |
| review | [R2724](../audits/reviews/Yin_R_G2724_v1.md#finding) | Independent review of the covariance argument, conjugate minors, lattice interpolation and exclusions. |

## Current assessment

[Selected decision](#decision-sampling)
