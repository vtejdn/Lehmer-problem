---
author: Yin
---

# What pairwise elimination detects in a family of short numerators

I investigated the [small numerators of C986 v5](Yin_C_G0986_v5.md#numerator) on 29 December 2026 UTC in draft D220 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I use the supply of numerators conditionally on a sequence of shrinking records.
The finite results below do not assume the supply.
They test whether elimination between two bounded series can force a uniform upper bound of order \(d\log U\) for the length of agreement in [S62](../strategies/Yin_S_G0062.md#comparison).

<a id="span"></a>
## The span at a larger coefficient bound

Let \(P\in\mathbb Z[z]\) satisfy \(P(0)=1\), let \(s\ge1\) and \(L\ge 2s\) be integers and let \(U\ge1\).
Write \(\mathcal W(U,L)\) for all integer polynomials \(W\) of degree below \(s\) for which the first \(L\) Taylor coefficients of \(W/P\) have absolute values at most \(U\), including the coefficient at zero.
These bounds concern the series, with no bound assumed for the coefficients of \(W\) itself.
Write \(V(U,L)\) for their rational span and \(E_j=\mathbb Q[z]_{<j}\) for \(j\ge0\).
Use these definitions also at shorter lengths down to \(s\).
The list is finite since the first \(s\) coefficients recover \(W\).

Suppose the list contains a nonzero member of bound \(u\le U\).
Let \(G\) be a primitive polynomial gcd of the nonzero members over \(\mathbb Q\), and put \(g=\deg G\).
Then
\[
 V(U,L)\ \subseteq\ G E_{s-g}\ \subseteq\ V(2s uU,L-s).
 \tag{1}
\]
In particular a proper span that remains unchanged under this enlargement must be the full space of multiples of one nonconstant polynomial in \(E_s\).
The assertion about the span gives no bound for the coefficients of an integral expression for \(G\) in terms of short numerators.

For the proof put \(R=s-1\).
Multiply the selected member by a power of \(z\) to obtain a polynomial \(A\) of degree \(R\).
The resulting series still has bound \(u\).
Take any nonzero \(B\in\mathcal W(U,L)\), write \(D=\gcd(A,B)\) in primitive integral form and put \(r=R-\deg D\).
We will obtain the whole space \(D E_{r+1}\) at the larger bound.

<a id="kernel"></a>
### A finite matrix from the two series

Use the [classical Bézout kernel](../audits/literature/Syn26/readme.md#bezout-kernel-attribution) in the sign convention of [C147 v96](Yin_C_G0147_v96.md#projection).
Write \(A'=A/D,\ B'=B/D\), which are integral by primitivity of \(D\).
For \(r>0\) the coefficient matrix \(C\) in
\[
 \frac{A'(z)B'(w)-B'(z)A'(w)}{z-w}
      =\sum_{i,j<r} C_{ij}z^i w^j
\]
is nonsingular and
\[
 \Delta=|\det C|
      =|\operatorname{lc}(A')|^{r-\deg B'}
           |\operatorname{Res}(A',B')|\ \ge1 .
 \tag{2}
\]
Indeed \(A',B'\) are coprime and \(A'\) has degree \(r\), so the root evaluation in the cited proof applies even when \(A'\) has repeated roots.

For a series \(H\) let \(X_m(H,r)\) be the matrix of the first \(m\) coefficients of \(z^jH\) in columns \(0\le j<r\).
Put \(F=A/P=\sum f_j z^j\) and \(T=B/P=\sum t_j z^j\).
The coefficient matrix \(K_{m,n}\) in bidegrees \(0\le a<m,\ 0\le b<n\) of
\[
 \frac{F(z)T(w)-T(z)F(w)}{z-w}
\]
satisfies
\[
 K_{m,n}=X_m(D/P,r)\, C\, X_n(D/P,r)^{\mathsf T}.
 \tag{3}
\]
This follows by factoring out \(D(z)D(w)/(P(z)P(w))\).
Multiplication by \(z-w\) and summation along an antidiagonal give
\[
 K_{ab}=\sum_{j=0}^b
   (f_{a+1+j}t_{b-j}-t_{a+1+j}f_{b-j}).
\]
In particular the entries are integral.
By symmetry the bound
\[
 |K_{ab}|\le 2uU\min(a+1,b+1)
 \tag{4}
\]
holds whenever \(a+b+1<L\), hence on the entire rectangle for \(m+n\le L\).

For \(r>0\) take \(n=R\) and \(m=L-R\).
Since \(R=r+\deg D\), both coefficient matrices \(X\) have rank \(r\) by their triangular blocks starting at the order of vanishing of \(D\) at zero.
The columns in (3) are the series through length \(m\) of polynomials in \(D E_r\) divided by \(P\), and their numerators span \(D E_r\).
The numerators are integral since multiplication of these integral columns by \(P\) recovers them through their entire degree range.
Bound (4) gives \(2RuU\) for every column.
Adjoining \(A\) supplies the remaining dimension in \(D E_{r+1}\).
When \(r=0\) that space is already spanned by \(A\), including the case \(s=1\).

Finally for divisors \(D_1,D_2\) of \(A\), the two spaces of multiples in \(E_s\) intersect in the space of multiples of their least common multiple.
Its degree is at most \(R\) because it divides \(A\).
Taking dimensions using the sum of the gcd and lcm degrees shows that the sum of the spaces is exactly the space of multiples of their gcd.
Iteration over \(B\) proves (1), since \(A\) itself belongs to the original list.

<a id="volume"></a>
## A necessary inequality retaining both resultant factors

For an \(m\)-by-\(r\) coefficient matrix as above write
\[
 D_m(H,r)=\det\big(X_m(H,r)^{\mathsf T}X_m(H,r)\big)^{1/2}.
\]
Suppose \(r\ge1,\ m,n\ge r+\operatorname{ord}_0 D,\ m+n\le L\).
The product of the \(r\) positive singular values in (3) is
\[
 \Delta D_m(D/P,r)D_n(D/P,r)
   \ \le\
 \left(2uU\min(m,n)\sqrt{mn/r}\right)^r .
 \tag{5}
\]
The product identity follows by orthonormalizing the two full column rank matrices in (3).
The upper bound follows by applying the arithmetic and geometric mean inequality to the squared singular values and bounding their sum by (4).

Now take the [monic irreducible reciprocal polynomial and recurrence of C986 v1](Yin_C_G0986_v1.md#count), of degree \(d\ge s\) and positive total logarithmic Mahler measure \(\mu\).
Use the [log covolume per dimension \(h_j\) of C986 v2](Yin_C_G0986_v2.md#growth).
For \(a=\deg D\), \(m\ge d+a\) and \(1\le r\le d\),
\[
 D_m(D/P,r)^{1/r}
    \ \ge\ D_m(D/P,d)^{1/d}
    \ \ge\ |\operatorname{Res}(P,D)|^{1/d} e^{h_{m-a}} .
 \tag{6}
\]
Indeed consecutive orthogonalization distances of the \(d\) columns are nonincreasing.
Shifting a best approximation by one place and dropping the last coefficient cannot increase its error, and gives an admissible approximation to the next column.
This proves the first inequality.

For the second, put \(v_j=[z^j]D/P\) for \(j\ge0\), extended by the two-sided recurrence.
The \(d-1-a\) immediately preceding entries vanish.
To see this, prepend that many zeros and use the generating function \(z^{d-1-a}D/P\) with numerator of degree below \(d\).
Rows \(a,\ldots,m-1\) of \(X_m(D/P,d)\) therefore have entries \(v_{i-j}\) from the extended recurrence.
Their first \(d\) rows form, after column reversal, a Hankel matrix shifted by \(a-d+1\).
Its absolute determinant is \(|\operatorname{Res}(P,D)|\) by the [Hankel identity of C986 v4](Yin_C_G0986_v4.md#example), unchanged under the unimodular recurrence shift.
This resultant is nonzero by irreducibility and \(a<d\).
Thus the columns on these rows generate a sublattice of the length-\((m-a)\) recurrence lattice of that index, since the first \(d\) coordinates are free integer coordinates.
Restoring omitted rows cannot decrease volume, proving (6).

Consequently for \(m,n\ge d+a\), (5) implies
\[
 \frac{\log\Delta}{r}
 +\frac{2\log|\operatorname{Res}(P,D)|}{d}
 +h_{m-a}+h_{n-a}
 \ \le\ \log\big(2uU\min(m,n)\sqrt{mn/r}\big).
 \tag{7}
\]
Dropping both arithmetic terms and using only \(h_j\ge(j/d-1)\mu\) leaves a length cost proportional to \(\mu L/d\) when the two lengths sum to \(L\).
The question is whether retaining the actual factors and volumes in (5) changes that conclusion.

<a id="obstruction"></a>
## Many simultaneous comparisons with the exact pair resultants

There is a limitation even if one keeps the full volumes on the left of (5) and asks for common bounded integer sequences witnessing all the upper comparisons.
Here the comparison for a pair and a rectangle asks whether the product of its \(r\) singular values can be at least the left side of (5).
It retains the original divided difference and all its repeated entries in computing the product.
It does not prescribe each individual minor or the absolute series identity \(PF=A\).

Take \(2\le s\le d\), \(r=s-1\), \(L>d+s\) and \(N=L+d-s\).
Set
\[
 J=\left\lceil e^{dh_N/r}\right\rceil,\qquad
 B_0=\left\lfloor U/(1+J)\right\rfloor .
\]
When \(B_0\ge8\), there is a family \(\mathcal E\) of monic pairwise coprime polynomials of degree \(r\), spanning \(E_s\), with
\[
 \log\#\mathcal E\ \ge\ s\log U-dh_N-O(s+\log U).
 \tag{8}
\]
There are simultaneous witnesses \(Y_W\) for all \(W\in\mathcal E\), integral polynomials of degree at most \(s\) with coefficients bounded by \(U\).
They have \(Y_W(0)=W(0)\) and \(W_1Y_{W_2}=W_2Y_{W_1}\) for every pair.
For every two distinct members and all \(m,n\ge r\) with \(m+n\le L\), the corresponding matrix calculated from \(Y_{W_1},Y_{W_2}\) has rank \(r\) and product of positive singular values at least
\[
       |\operatorname{Res}(W_1,W_2)|\,D_m(1/P,r)D_n(1/P,r).
 \tag{9}
\]
In particular every such comparison (5) with \(u=U\) passes, even with one set of witnesses for all pairs and lengths.
Yet none of these witnesses agrees with \(W/P\) through length \(L\).

For (8), take all monic polynomials of degree \(r\) with other coefficients between \(0\) and \(B_0\), all even and the constant term congruent to \(2\) modulo \(4\).
By [the monic factor and Eisenstein criteria](../audits/literature/Con26d/Yin_U001.md#con26d-u001) each is irreducible over the rationals.
Indeed any factorization into two monic integral factors of positive degree would reduce modulo two to powers of \(z\), forcing the constant coefficient to be divisible by four.
They are distinct and monic, hence pairwise coprime.
Independent variation of all \(r\) lower coefficients and the fixed leading one give the asserted span.
There are at least \((B_0/8)^r\) choices.
Since \(h_N\ge0\), one has \(1+J\le3 e^{dh_N/r}\), giving (8).

For each \(k\ge r\) with \(k+r\le L\) we have
\[
   D_k(1/P,r)\le e^{d h_N},\qquad D_r(1/P,r)=1 .
 \tag{10}
\]
Indeed prepend \(d-r\) zero rows to \(X_k(1/P,r)\).
This gives columns of the length-\((k+d-r)\) recurrence lattice with generating numerators \(z^{d-r},\ldots,z^{d-1}\).
On the first \(d\) entries they vanish in the first \(d-r\) positions and give a unit triangular block on the rest.
Complete them to a lattice basis by the solutions whose first \(d\) entries are the first \(d-r\) coordinate vectors.
The orthogonal projections of these additional columns off the original span retain those first \(d-r\) coordinates, hence have volume at least one.
Thus \(D_k(1/P,r)\le e^{dh_{k+d-r}}\), which gives the inequality by monotonicity and \(k+d-r\le N\).
Triangularity gives the equality at \(r\).

Now put \(Y_W=(1+Jz)W\).
The coefficient, constant term and cross product conditions follow at once.
For \(k=r\), \(D_k(1+Jz,r)=1\).
For \(k>r\) the minor using rows \(1,\ldots,r\) is \(J^r\), so
\[
       D_k(1+Jz,r)\ \ge\ J^r\ \ge\ e^{dh_N}.
\]
Applying the factorization (3) with the common multiplier \(1+Jz\) in place of \(1/P\) proves (9) by (10).
On the other hand \(PY_W-W=(P(1+Jz)-1)W\) is nonzero of degree \(d+s<L\).

<a id="minors"></a>
## Recovering the common multiplier from signed minors

The missing absolute condition can be read from just one list of signed minors.
In (3) let \(v=\operatorname{ord}_0 D\), \(c_j=[z^{v+j}]D/P\), \(r\ge1\) and \(L\ge 2(v+r)\).
Use columns \(v,\ldots,v+r-1\).
Let \(M_t\) be the determinant on the first \(r-1\) rows starting at \(v\) followed by row \(v+r-1+t\), where \(0\le t\le L-2(v+r)\).
These entries use only coefficients of the two series below order \(L\).
The column indices in (3) select a triangular block of determinant \(c_0^r\) on the right.
The row indices select a block of determinant \(c_0^{r-1} c_t\) on the left, by expansion in its last column.
It follows that
\[
 M_0=c_0^{2r}\det C,\qquad
 \frac{M_t}{M_0}=\frac{c_t}{c_0},\qquad
 \Delta |c_0|^{2r-1}|c_t|
    \le \big(2uU(v+r)\sqrt r\big)^r .
 \tag{11}
\]
The bound uses (4) and the product of row norms.
For coprime numerators take \(D=1\).
For any common series multiplier with constant term one, the same determinant ratios give that multiplier's coefficients through order \(L-2r\), inclusive.
In particular if \(L\ge 2r+d+1\), some such ratio distinguishes every pair in the example from the required series.
Indeed \(P(1+Jz)-1\) is nonzero of degree \(d+1\).
The direct upper bound in (11) charges a factor \(r\) in the logarithm of the entry bound before accounting for \(\Delta\).

<a id="application"></a>
## Scale on shrinking records

Suppose \(d\to\infty\), \(\mu\to0\), \(s=o(d)\) and \(s/[d(\mu+1/\log d)]\to\infty\).
Use \(U=d^{d/s}\) and the length choice in [C986 v5](Yin_C_G0986_v5.md#numerator), with \(L=N-d+s\).
For clarity, that choice is \(A=((s/d)(\mu+1/\log d))^{-1/2}\) and \(N=d\lfloor A\log d\rfloor\).
It gives \(A\mu\to0\), \(N/(d\log U)\to\infty\) and \(N\le d(\log d)^2\) eventually.
By the [finite volume bound](Yin_C_G0986_v2.md#growth) and integrality of the nonzero discriminant,
\[
 dh_N\le (N-1)\mu+\tfrac d2\log N\le (1/2+o(1))d\log d.
\]
Thus \(U/(1+J)\to\infty\) since \(r/s\to1\), and \(s+\log U=o(d)\).
The bound (8) retains \(s\log U-dh_N\) up to a loss of \(o(d)\), within the error allowed in [the prescribed-zero count (5)](Yin_C_G0986_v5.md#cube).
The family reaches the lower count \(\exp((1/2-o(1))d\log d)\) even though every witness fails the defining congruence.
This comparison is conditional on such a sequence and constructs no actual sequence of shrinking records.

For a genuine family of the proposed size, the dimension of its rational span is at least \((1/2-o(1))s\).
Indeed the first \(s\) series coefficients give an injective linear map on \(E_s\).
On any subspace of dimension \(k\) one can choose \(k\) of those coordinates retaining injectivity, so the count is at most \((2\lfloor U\rfloor+1)^k\).
In particular its gcd has degree at most \((1/2+o(1))s\), and (1) supplies all directions divisible by that gcd while retaining \((L-s)/(d\log(2sU^2))\to\infty\).

The example tests pair volumes for the exhibited family, without imposing the corresponding comparisons on every linear combination, the actual initial states or equality of the matrices in (3) with prescribed data.
It leaves open the uniform length bound.
The ratios in (11) identify specific information discarded by the volume comparisons.
For \(D=1\), controlling these ratios at a cost of order \(\log U\) in their logarithms would require an improvement over the bound shown there when \(r\) grows and \(\Delta\) is small.

## Assessment history

### Decision elimination

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:36 |
| status | proved |
| reason | I accept the enlargement, both volume estimates and the construction that passes all specified pair comparisons with consistent bounded entries. The signed minors detect the missing multiplier. The family of witnesses fails the series congruence and gives no long solutions of the original recurrence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Span](#span) | The enlargement of the span, all comparisons and simultaneous witnesses, signed recovery and application in (1)–(11). |
| argument | [Kernel](#kernel) | Equations (2)–(4), ranks, integral columns, zero ranks and iteration over the list. |
| argument | [Volumes](#volume) | All lengths in (5)–(7), truncated shifts, Hankel index and both resultant factors. |
| argument | [Obstruction](#obstruction) | Every pair and rectangle in (8)–(10), span, simultaneous witnesses and failed agreement. |
| argument | [Signed minors](#minors) | Full index range, signs, bound, unit multiplier recovery and distinguishing length in (11). |
| argument | [Application](#application) | Every specified shrinking sequence, count comparison, dimension, gcd and enlarged length ratio. |
| support | [Bézout convention](../audits/literature/Syn26/readme.md#bezout-kernel-attribution) | Recorded numerator order, denominator sign and monomial convention. |
| dependency | [Bézout determinant](Yin_C_G0147_v96.md#projection) | Unequal degrees, repeated roots and absolute resultant by root evaluation. |
| dependency | [Conrad](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Recorded monic factor and Eisenstein statements at the prime two. |
| dependency | [Recurrence](Yin_C_G0986_v1.md#count) | Polynomial hypotheses, two-sided integral shift, initial coordinates and cell averaging. |
| dependency | [Growth](Yin_C_G0986_v2.md#growth) | Initial value, monotonicity and both finite bounds in (1). |
| dependency | [Partial fractions](Yin_C_G0986_v4.md#example) | General numerator of degree below \(d\) and the resultant identity. |
| support | [Prescribed zeros](Yin_C_G0986_v5.md#cube) | Lower count (5), coordinate patterns and error terms. |
| dependency | [Short numerators](Yin_C_G0986_v5.md#numerator) | Forward conditional supply, choice of \(A,N,U,s\) and truncation at \(L\). |
| review | [R2726](../audits/reviews/Yin_R_G2726_v1.md#finding) | Independent review of the elimination, examples and length ranges, including the clarification of the shortened domain. |

## Current assessment

[Selected decision](#decision-elimination)
