---
author: Yin
---

# The minimum number of shifts for a quotient with widely separated exponents

<a id="origin"></a>
## The cost of the rows selected by rank

On 29 December 2026 UTC I investigated the [cost of the actual rows in S64](../strategies/Yin_S_G0064.md#many) as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing large gaps between consecutive degrees of rational approximations and asked whether one could obtain an obstruction at the height used for rounding.
I tested a sum of powers separated enough to treat each as a separate variable on any proposed small set of shifts.
The earlier [example with a bounded analytic polynomial](Yin_C_G0988_v2.md#example) needs a much larger height and permits a single shift for the actual rows.
Here the quotient has a pole of modulus less than one and the height fixes the scale of the test.
The key is to count how many columns each retained row meets.

<a id="statement"></a>
## A family at the height used in the entropy estimate

Use natural logarithms and probability arclength \(\nu\).
For \(N\ge2\) and an integer \(B\ge2\), put
\[
  g_i=B^{i-1}\quad(1\le i\le N),\qquad
  F(z)=\sum_{i=1}^N z^{g_i},\qquad G=1,\qquad P=1-F.
\]
Use \(8\le a\le12\), \(b=a\sqrt N\) and the real determinant-one matrix
\[
    M=\begin{pmatrix}b^{-1/2}&-b^{-1/2}\\ b^{1/2}&0\end{pmatrix},
    \qquad
    \binom{L_1}{L_2}=M\binom{G}{P}=\binom{F/\sqrt b}{\sqrt b}.
\]
Take the [outer function](Yin_C_G0147_v199.md#separation) \(O\) with boundary modulus \(\max(|L_1|,|L_2|)\) and positive value at zero.
As in the [row test of C988 v2](Yin_C_G0988_v2.md#statement), write
\[
 H=\log O(0)=\int\log\max(|L_1|,|L_2|)\,d\nu,\qquad
 w(j)=\sum_{i=1}^2 |[z^j](L_i/O)|^2,
\]
with \(w(j)=0\) for \(j<0\).
For a finite nonempty set \(S\subset\mathbb Z_{\ge0}\), retain the rows increasing rank in order of increasing exponent in the coefficient matrix with columns \(z^s G,z^s P\) for \(s\in S\).
Denote their indices by \(I(S)\) and set
\[
 \mathcal L_D(S)=\sum_{x\in I(S)\setminus S}\log\big(1+D w(x-S)\big),
 \qquad w(x-S)=\sum_{s\in S}w(x-s).
\]

Fix any \(C>0\), then fix any \(A>0\) with \(\log(1+A/4)\ge2C\).
Put \(D=Ae^{4H}\), as in the [rounding argument](Yin_C_G0147_v310.md#rounding).
For all sufficiently large \(N\) and then all sufficiently large \(B\), uniformly for \(8\le a\le12\),
\[
 \begin{aligned}
     a^2 N\le e^{4H}&\le a^2 N e^{4/a^2},\\
   \min_{\mathcal L_D(S)\le C|S|}\log |S|
            &=N\log\log D+O_{A,C}(N).
 \end{aligned}                                                         \tag{1}
\]
In particular the minimum is of order \(D\log\log D\) for these fixed constants.
One can also prescribe any sufficiently large real \(D\) after fixing \(A,C\).
Take \(N=\lfloor D/(100A)\rfloor\) and choose \(a\in[8,12]\) after \(B\).
The bounds at the endpoints straddle the required value of \(e^{4H}\), and \(H\) is continuous in \(a\).

For a box \(B(u,R)=\{u\cdot v:v\in\mathbb Z^n,\ \|v\|_\infty\le R\}\) with \(u\in\mathbb Z^n\) and positive integers \(n,R\), let \(Z\) be the minimum of \(n\log(2nR)\) over the same sets \(S\) lying in a translate of such a box and over all these boxes.
Then
\[
 \begin{aligned}
   N\log N+N\log\log D-O_{A,C}(N)
       &\le Z\\
       &\le N\log N+2N\log\log D+O_{A,C}(N).
 \end{aligned}                                                         \tag{2}
\]
The lower bound on cardinality applies to completely unstructured sets.
The [generator examples in C147 v293](Yin_C_G0147_v293.md#sharp) concern the cost of representing a quotient after allowing a multiplier.
Here the constraints are on the shifts in the rounding argument itself.

The fraction \(G/P\) is proper and reduced.
Its pole of least modulus is the unique solution of \(F(t)=1\) in \(0<t<1\), and is simple since \(F'(t)>0\).
Indeed \(|F(z)|\le F(|z|)\), and equality at a solution of modulus \(t\) forces all the powers to be positive real, including \(z\) itself.
Thus this pole is nontorsion and no other pole has the same positive integral power.

<a id="coefficients"></a>
## The coefficient at every generator

Write \(h_B=\log^+(|F|/b)\) on the circle, with value zero at a zero of \(F\).
Then \(H=\tfrac12\log b+\int h_B\,d\nu\).
Orthogonality and \(\log^+ x\le x^2\) give \(0\le\int h_B\,d\nu\le a^{-2}\), proving the height bounds.
We claim that for each fixed \(N\) and all sufficiently large \(B\),
\[
                 w(g_i)\ge\frac{1}{4a^2 N}\qquad(1\le i\le N).         \tag{3}
\]
The phases of the analytic denominator matter here.

For a real nonnegative continuous function \(h\) on the circle put
\[
  V(h)(z)=\widehat h(0)+2\sum_{j>0}\widehat h(j)z^j,\qquad
  Q(h)=\exp(-V(h)).
\]
The real part of \(V(h)\) is the Poisson extension of \(h\).
In particular \(O=\sqrt b\,\exp V(h_B)\) and \(L_1/O=F Q(h_B)/b\).
For two such functions the square sum of the Taylor coefficients of \(Q(h)-Q(h')\) is at most \(4\|h-h'\|_2^2\).
Indeed the exponential with negative sign is Lipschitz with constant one on the closed right half-plane by integration along a segment.
Apply this on each circle of radius less than one, use Parseval for \(V(h)-V(h')\) and let the radius increase to one.
Consequently replacing \(h_B\) by a nonnegative function within \(\epsilon\) uniformly changes any coefficient of \(FQ(h_B)\) by at most \(2\sqrt N\,\epsilon\).

On the \(N\)-torus with probability Haar measure let
\[
                 h(X)=\log^+\left(\frac{|\sum_{j=1}^N X_j|}{b}\right).
\]
Its specialization at \(X_j=z^{g_j}\) gives \(h_B\).
First replace \(h\) by a real nonnegative trigonometric polynomial \(p\) within \(\epsilon\) uniformly.
For instance approximate the continuous function \(y\mapsto\log^+(N\sqrt y/b)\) on \([0,1]\) by its Bernstein polynomials and take \(y=|\sum X_j|^2/N^2\).
The approximation is the expectation at a binomial sample proportion of mean \(y\) and variance at most \(1/(4m)\) for sample size \(m\), so uniform continuity gives uniform convergence and nonnegativity is preserved.

Order exponent vectors by the sign of the last nonzero coordinate of their difference.
Set
\[
       V_p(X)=\widehat p(0)+2\sum_{v>0}\widehat p(v)X^v,\qquad
       Q_p(X)=\exp(-V_p(X)).
\]
For \(B\) large enough each nonzero frequency of \(p\) has the prescribed sign after specialization.
Thus \(V_p\) specializes to \(V\) of the specialized polynomial on the circle.
For any fixed vector \(v\), the Fourier coefficient of the specialized \(Q_p\) at \(\sum_j v_j g_j\) tends to \([X^v]Q_p\) as \(B\to\infty\).
Indeed truncate the exponential series uniformly on the torus, which also bounds the error on every specialized circle.
For each fixed truncation all differences between its frequencies and \(v\) retain their vanishing or nonvanishing for sufficiently large \(B\).
The coefficient assertion follows by taking the truncation error to zero.

Let \(e_i\) be the \(i\)-th coordinate vector.
The coefficient of \(F\) times the specialized \(Q_p\) at \(g_i\) therefore tends to
\[
                   e^{-\widehat p(0)}
                     +\sum_{j<i}[X^{e_i-e_j}]Q_p .                    \tag{4}
\]
Indeed, after factoring out \(e^{-\widehat p(0)}\), all nonconstant terms of the exponential series have positive frequencies in this order.
For the coefficient at \(e_i-e_j\) with \(j<i\), a product of positive frequencies cannot use any coordinate above \(i\).
Exactly one factor must have \(i\)-th coordinate one and all other factors must have that coordinate zero.
Write \(V_{<i}\) for the part of \(V_p\) involving only the first \(i-1\) variables, including its constant, and put
\[
       p_{i,1}(X_{<i})=\int p(X)\overline{X_i}\,dX_i\cdots dX_N .
\]
Expanding the exponential thus gives
\[
       \sum_{j<i}[X^{e_i-e_j}]Q_p
          =-2\int e^{-V_{<i}}p_{i,1}(X_{<i})
                       \left(\sum_{j<i}X_j\right)dX_{<i}.             \tag{5}
\]
The real part of \(V_{<i}\) is the average of \(p\) in the remaining variables, so \(|e^{-V_{<i}}|\le1\).
In the analogous integral defining \(h_{i,1}\), subtract the value of \(h\) with the summand \(X_i\) omitted.
The function \(t\mapsto\log^+(t/b)\) is \(1/b\)-Lipschitz on the nonnegative half-line, so \(|h_{i,1}|\le1/b\) and \(|p_{i,1}|\le 1/b+\epsilon\).
By Cauchy–Schwarz, (5) has modulus at most \(2\sqrt{i-1}(1/b+\epsilon)\).
Also \(\widehat p(0)\le a^{-2}+\epsilon\) by orthogonality on the torus.

Passing to the lower limit in \(B\) for each fixed \(p\), using the replacement estimate and then letting \(\epsilon\downarrow0\), gives
\[
      \liminf_{B\to\infty}\big|[z^{g_i}]F Q(h_B)\big|
                 \ge e^{-1/a^2}-2/a>1/2 .
\]
This bound gives the strict inequality \(>1/2\) eventually uniformly in \(a\in[8,12]\).
Indeed for fixed \(N\) the coefficients on the left before taking the limit are \(2\sqrt N\)-Lipschitz in \(\log a\), uniformly in \(B\), by the same replacement estimate.
Use a finite net in this compact interval and the common positive margin.
There are only \(N\) positions to check.
Division by \(b\) proves (3).

<a id="lift"></a>
## Lifting all incidences of a proposed small set

Write \(s=|S|\).
For the lower bounds we may assume \(s\le N^{3N}\) and \(B>N^{5N}\).
Larger sets already satisfy the cardinality bound and force \(n\log(2nR)\ge\log s\) when \(n\ge2\), by counting.
For \(n=1\) the same comparison holds with a loss of at most \(\log(3/2)\).

Changing the two columns at each shift \(y\in S\) to \(z^y,z^y F\) preserves all initial ranks.
Each row in \(S\) has its own identity column and hence is retained.
Outside \(S\) only multiplication by \(F\) contributes.
No combination using the identity rows nontrivially can be supported on the multiplication columns alone.
Thus \(J=I(S)\setminus S\) indexes a basis of the rows of multiplication by \(F\) projected outside \(S\).

On the vertex set \(S\cup\bigcup_i(S+g_i)\) draw the directed edges \(y\to y+g_i\) for \(y\in S\).
Assign to each vertex an exponent vector in \(\mathbb Z^N\) so that each edge adds \(e_i\).
To do this, start at a base vertex in each connected component of the undirected graph and add the signed vectors along a spanning tree.
The discrepancy at any additional edge has integer coordinates of modulus at most \((N+1)s<B\) for large \(N\), and its scalar product with \((g_i)\) is zero.
Successive reductions modulo \(B\) make the discrepancy zero.
The coordinates are injective on each component since their scalar products recover the original differences.
Translate the finitely many components separately to make their images disjoint.
This identifies \(S\) with a set \(E\subset\mathbb Z^N\) and preserves all incidence rows and the selected basis \(J\), using the original ordering.

<a id="kernel"></a>
## The support of the kernel and the number of columns in each selected row

Work now on the Laurent monomials with exponents in \(E\).
Write \(U=\operatorname{span}_{\mathbb R}\{X^y:y\in E\}\), let \(\pi\) discard the terms with exponent in \(E\), and put
\[
   T=\sum_{i=1}^N X_i,\qquad R(f)=\pi(Tf)\quad(f\in U),\qquad
   V=\ker R .
\]
Let \(r=|J|\), so \(\dim V=s-r\).
Write
\[
   d_x=\#\{i:x-e_i\in E\}\quad(x\in J),\qquad
   r_i=\#\{x\in J:x-e_i\in E\}.
\]
If \(r<s\), we claim
\[
                  N(s-r)^{1-1/N}\le 2\sum_{x\in J}d_x.                \tag{6}
\]

First fix \(i\).
Replace \(T\) by \(T+X_i\) in \(R\).
The matrix changes by invertible diagonal row and column scalings since the entry at row \(x\) and column \(y\) is multiplied by \(2^{x_i-y_i}\) on every occupied position.
Thus the same rows \(J\) still form a basis.
On \(V\) this new map is \(f\mapsto\pi(X_i f)\), and among the basis rows at most \(r_i\) are nonzero there.
Consequently imposing \(X_i f\in U\) costs at most \(r_i\) dimensions in \(V\).

On the subspace just obtained, to require \(X_i f\in V\) we need only test the rows in \(J\) on \(X_i f\).
At row \(x\) this value is the coefficient of \(Tf\) at \(x-e_i\), and \(Tf\) is supported on \(E\) since \(f\in V\).
Thus again at most \(r_i\) conditions remain.
It follows that
\[
                      \dim(V+X_i V)\le\dim V+2r_i .
\]
Let \(W\) be the set of possible leading exponents of nonzero elements of \(V\), using the translation invariant order above.
Elimination on a finite support gives \(|W|=\dim V\), and the leading exponents in the sum of the spaces include \(W\cup(W+e_i)\).
Therefore \(|(W+e_i)\setminus W|\le2r_i\).
The left side is at least the size of the projection \(W_{\hat i}\) omitting coordinate \(i\), by taking the last point in each nonempty fiber.

For completeness let \(Y\) be uniform on \(W\).
By the chain rule for entropy, the entropy of \(Y_{\hat i}\) is at least the sum over \(j\ne i\) of the conditional entropies of \(Y_j\) given all coordinates earlier than \(j\).
Indeed omitting a conditioning variable can only increase entropy by concavity.
The entropy of \(Y_{\hat i}\) is at most \(\log |W_{\hat i}|\).
Summing over \(i\) gives \(\sum_i\log |W_{\hat i}|\ge(N-1)\log |W|\).
The arithmetic and geometric mean inequality now gives (6) since \(\sum_i r_i=\sum_x d_x\).

<a id="lower"></a>
## The lower bounds for size and box cost

By (3), each selected exterior row \(x\) has \(D w(x-S)\ge (A/4)d_x\), using the original index of the row in the weight.
If \(\mathcal L_D(S)\le Cs\), then \(r\log(1+A/4)\le Cs\), so \(r\le s/2\).
By concavity on \(0\le d\le N\),
\[
       \log(1+(A/4)d)\ge \frac dN\log(1+AN/4).
\]
Together with (6) this gives
\[
       Cs\ge\tfrac12\log(1+AN/4)(s-r)^{1-1/N}
          \ge\tfrac14\log(1+AN/4)s^{1-1/N}.
\]
Hence \(s^{1/N}\ge\log(1+AN/4)/(4C)\), proving the lower bound in (1).

Also every \(g_i\) belongs to \(S-S\).
Indeed choose a nonzero \(f\in V\) and a term of \(f\) with maximal \(i\)-th coordinate.
In \(Tf\) the shift of this term by \(e_i\) cannot cancel, since the other shifts do not increase that coordinate.
The resulting exponent lies in \(E\), which gives the required difference in the original set.

Suppose \(S\) lies in a box as above and \(n\log(2nR)\le 2N\log N\), since a larger cost already suffices for (2).
Express every \(g_i\) as \(u\cdot v_i\) with \(v_i\in[-2R,2R]^n\cap\mathbb Z^n\).
If \(n<N\), taking a maximal independent sublist and one other vector gives a nonzero integer relation among the \(v_i\) with coefficients of modulus at most \(n!(2R)^n\).
Indeed take a nonsingular minor of the independent sublist and clear its determinant in the coordinates of the additional vector.
This bound is at most \(N^{2N}<B\), contradicting the absence of such a relation among the \(g_i\).
Thus \(n\ge N\).
Counting now gives
\[
        n\log(2nR)\ge \log s+n\log(2n/3)
                      \ge \log s+N\log(2N/3).
\]
This proves the lower bound of (2).

<a id="simplex"></a>
## An upper bound from a truncated simplex

Set
\[
    m=\left\lceil 4N\log(1+2D)/C\right\rceil,\qquad
    R_0=\left\lceil 4(1+m/N)\log N\right\rceil .
\]
Start with the nonnegative integer vectors of coordinate sum at most \(m\), numbering \(s_0=\binom{m+N}{N}\).
Project by the scalar product with \((g_i)\).
For \(B>m+1\) this is injective even on the next simplex.
Multiplication by \(T\) on the simplex can contribute outside it only from the columns of coordinate sum exactly \(m\).
Thus the exterior rank is at most \(s_0 m_0\) with \(m_0=N/(m+N)\).

Delete the vectors with any coordinate greater than \(R_0\) and use the projected remainder as \(S\).
The deleted fraction \(\eta\) is at most
\[
     N\frac{\binom{m-R_0-1+N}{N}}{\binom{m+N}{N}}
       \le N\left(\frac{m}{m+N}\right)^{R_0+1}\le N^{-3},
\]
taking the numerator as zero if \(R_0\ge m\).
Restriction to the remaining columns cannot increase rank on the old exterior, and the deleted rows contribute at most \(\eta s_0\) to the new exterior rank.
Since each \(L_i/O\) has modulus at most one on the circle, Parseval gives \(\sum w\le2\), so each retained row costs at most \(\log(1+2D)\).
Consequently for large \(N\),
\[
      \mathcal L_D(S)/|S|
           \le\frac{m_0+\eta}{1-\eta}\log(1+2D)\le C.
\]
Finally \(s_0\le(e(1+m/N))^N\) and the remaining shifts lie in the box with \(n=N\), generators \(g_i\) and radius \(R_0=O_{A,C}((\log D)^2)\).
These give both upper bounds.

The example rules out \(\log |S|=O(D)\) for the actual rows at the indicated fixed constants.
The [quadratic lower bound for arbitrary masses and arbitrary lists](Yin_C_G0988_v1.md#statement) uses a wider class of tests.
The best general upper bound for the actual rows remains open between this obstruction and the [quadratic cost](Yin_C_G0147_v310.md#shifts).

## Assessment history

### Decision pivots

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:39 |
| status | proved |
| reason | I accept the two minima at the specified height and ordering of the fixed constants. The kernel estimate counts all incidences of the selected exterior rows, excluding a uniform linear bound for the logarithmic size in this test. The denominator calculation was checked directly on the current text. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | The actual rows, earlier height comparison and the role of the pole. |
| statement | [Statement](#statement) | All hypotheses, both minima in (1)–(2), uniformity, prescribed scale, pole and comparison with presentations. |
| argument | [Coefficients](#coefficients) | Height, analytic stability, specialization, phases in (4)–(5) and uniform (3). |
| argument | [Lift](#lift) | Large sets, prefix ranks, component translations and preservation of every incidence. |
| argument | [Kernel](#kernel) | Diagonal scaling, both restrictions, leading exponents, entropy and (6). |
| argument | [Lower bounds](#lower) | Rank fraction, chord estimate, generator differences, minor bound and counting. |
| argument | [Simplex](#simplex) | Injectivity, exterior rank before and after deletion, entropy cost, size, radius and final comparisons. |
| dependency | [Analytic denominator](Yin_C_G0147_v199.md#separation) | Real Poisson majorant, positive normalization and radial energy before integer separation. |
| support | [Entropy](Yin_C_G0147_v199.md#entropy) | Gaussian comparison for the logarithmic cost of an integer variable. |
| support | [Presentation cost](Yin_C_G0147_v293.md#cost) | Common translated boxes and minima over integer presentations. |
| support | [Transfer](Yin_C_G0147_v293.md#transfer) | Bounded relations, lifted terms and the scope of the generator minimum. |
| support | [Family](Yin_C_G0147_v293.md#family) | Full variation in the lifted variables and the minimizing multiplier. |
| support | [Height](Yin_C_G0147_v293.md#upper) | Real determinant-one setting and the meaning of the common multiplier. |
| support | [Digits](Yin_C_G0147_v293.md#digits) | Unimodular change of the integer rows and the same analytic mass. |
| support | [Row selection](Yin_C_G0147_v293.md#rows) | Prefix ranks, row count and rounded second moment. |
| support | [Generator comparison](Yin_C_G0147_v293.md#sharp) | Varying matrix and generator count for the quotient after multiplication. |
| support | [Shift set](Yin_C_G0147_v310.md#shifts) | Universal short-list estimate (2), total mass and quadratic box cost. |
| support | [Overlap](Yin_C_G0147_v310.md#affinity) | Gaussian fibers, inclusion and scale inequality for the upper comparison. |
| support | [Stages](Yin_C_G0147_v310.md#stages) | Removed masses, common stage and residual batch. |
| support | [Excess](Yin_C_G0147_v310.md#bounds) | Early contributions, close pairs and integrated excess. |
| support | [Cutoff](Yin_C_G0147_v310.md#cutoff) | Gaussian tail, nonempty intersection and translation. |
| support | [Rounding](Yin_C_G0147_v310.md#rounding) | Exact coefficient of the logarithmic weight and ordering of the digit choice. |
| support | [Arbitrary masses](Yin_C_G0988_v1.md#statement) | Scope and quantifiers of the quadratic lower bound for all short lists. |
| support | [Walk](Yin_C_G0988_v1.md#walk) | Finite time, injective range and maximum atom bound in the comparison. |
| support | [Energy](Yin_C_G0988_v1.md#energy) | Energy and exterior mass estimates (4)–(5). |
| support | [Boundary](Yin_C_G0988_v1.md#boundary) | Small boundary case and persistence in (6)–(7). |
| support | [Probability](Yin_C_G0988_v1.md#mass) | Both boundary cases, truncation, translation and normalization. |
| dependency | [Actual rows](Yin_C_G0988_v2.md#statement) | Definitions of mass, height, rank selection and the two tests. |
| support | [Bounded polynomial](Yin_C_G0988_v2.md#example) | Earlier example at the larger height and its singleton conclusion. |
| support | [Signs](Yin_C_G0988_v2.md#signs) | Finite sign reversal, convolution and coefficient support in that example. |
| support | [Integral pair](Yin_C_G0988_v2.md#integral) | Constant denominator, height and actual singleton pivots. |
| support | [Bernstein approximation](../audits/literature/Enc26/readme.md#uniform) | Recorded identification of the binomial mean and uniform convergence for continuous data. |
| support | [Projection inequality](../audits/literature/MMT12/readme.md#projections) | Corollary 3.4 in v3 with the fractional cover omitting one coordinate at a time. |
| support | [Parity](Yin_C_G0345_v924.md#correlation) | The two Gaussian sums over congruent pairs and the translate inequality used in the upper comparison. |
| support | [Gaussian translates](../audits/literature/RS17/readme.md#edition) | Recorded v3 normalization and scope of the inclusion and translate estimates. |
| support | [Sign reversal](../audits/literature/Naz97/readme.md#signs) | Orientation of the quadratic remainder in the earlier example. |
| support | [Fejér kernel](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Recorded multiplier formula only, without an approximation rate. |
| support | [R2523](../audits/reviews/Yin_R_G2523_v1.md#finding) | Independent coverage of the generator example, adapted rows and rank selection. |
| support | [R2554](../audits/reviews/Yin_R_G2554_v1.md#finding) | Independent coverage of the shift estimate and the logarithmic rounding comparison. |
| support | [R2752](../audits/reviews/Yin_R_G2752_v1.md#finding) | Independent coverage of the probability and the uniform short-list lower bound. |
| support | [R2754](../audits/reviews/Yin_R_G2754_v1.md#finding) | Independent coverage of the two tests, the bounded example and its actual rows. |
| review | [R2762](../audits/reviews/Yin_R_G2762_v1.md#finding) | Independent check of the coefficient estimate, lifted kernels, lower bounds, prescribed scale and simplex construction, with separate attribution for the elementary projection and approximation arguments. |

## Current assessment

[Selected decision](#decision-pivots)
