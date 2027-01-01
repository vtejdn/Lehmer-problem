---
author: Yin
---

# Polynomial cost for simultaneous integer completion across a long free interval

<a id="origin"></a>
## Imposing the common cyclotomic factor without changing the ends

On 1 January 2027 UTC I developed this comparison for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The general estimate in [C1025 v3](Yin_C_G1025_v3.md#statement) allows a loss of order \(\sqrt d\log d\) in the logarithm of the largest coefficient.
For a long middle interval one can use the small basis of [C986 v25](Yin_C_G0986_v25.md#statement).
That basis comes with an extra cyclotomic divisor.
The new step is to impose the divisor on a real completion by changing only the unspecified coefficients.
I compare two norms on the space of remainders by that divisor, retaining its multiplicities.

<a id="statement"></a>
## Arbitrary integer data in the two end blocks

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of sufficiently large degree \(d\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Use natural logarithms, probability arclength and the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including leading coefficients and multiplicities.
Take integers \(a,b\ge1\) and \(L\ge d^5\).
For a polynomial with coefficient list of length \(N=L+a+b\) in ascending order, prescribe its first \(a\) and last \(b\) coefficients as integers, at least one of them nonzero.
Leading zeros are allowed.
Write \(M_{p,\mathbb R},M_{p,\mathbb Z}\) for the least coefficient \(p\)-norm of a real or integer multiple of \(P\) with these prescriptions, for \(p=1,2,\infty\).
All three norms are the ordinary unnormalized norms on lists.

For every such real multiple \(F\) there is an integer multiple \(F_*\) with the same prescriptions and
\[
 \boxed{\quad
   \|F_*\|_2\le
    \big(1+\exp E\big)\|F\|_2+2L^2,\qquad
       E=\frac{2d^2(a+b)\log L}{L-2d} .
                 \quad}                                               \tag{1}
\]
In fact \(F_*\) may be required to be a multiple of \(B=PC\) for the common cyclotomic cofactor \(C\) in [C986 v25](Yin_C_G0986_v25.md#statement) chosen at length \(L\) and threshold \(d^2\).
Consequently
\[
 a+b\le L/d^2\quad\Longrightarrow\quad
 \boxed{\quad
       1\le \frac{M_{p,\mathbb Z}}{M_{p,\mathbb R}}\le L^4
                              \qquad(p=1,2,\infty).\quad}               \tag{2}
\]
In particular when \(L\) is bounded by a fixed power of \(d\) in this range, the loss in logarithmic coefficient cost is \(O(\log d)\), independently of the size and pattern of the prescribed integers.
The estimates apply in the original window and require no smallness of the geometric means of \(P\) at roots of unity.

<a id="growth"></a>
## Growth of the volume of consecutive shifts

For a real monic polynomial \(U\) of degree \(h\) and \(s\ge h\), let \(V_s(U)\) be the Euclidean volume of the parallelepiped spanned by the coefficient lists of
\(U,XU,\ldots,X^{s-h-1}U\) in length \(s\).
Write \(b_s(U)=\log V_s(U)\), using volume one for the empty list.
We need the finite estimate
\[
  0\le b_s(U)-(s-h)m(U)\le\tfrac12 h^2\log s\qquad (s\ge h\ge1).       \tag{3}
\]
Here is a direct proof, using the [multiplication and minor calculation of C986 v25](Yin_C_G0986_v25.md#length) for arbitrary complex linear factors.

Put \(u=s-h\).
In orthogonalizing the list in the indicated order, the distance of each new row from the preceding span is the minimum coefficient norm of \(UQ\) for a monic \(Q\) of the corresponding degree.
The norm is at least \(\exp(m(U)+m(Q))\ge\exp m(U)\) by the root formula and the inequality between geometric and quadratic means on the circle.
The latter quadratic mean is the coefficient norm by integrating the products of powers in the [circle Fourier convention](../audits/literature/Sha23/readme.md#fourier-scope).
These successive distances are nonincreasing because multiplying a candidate by \(X\) preserves the norm.
This proves the lower bound and shows that \(b_s(U)\) is concave in the integer index \(s\).

For the upper bound write the multiplication matrix on coefficient columns of length \(u\) as successive multiplications by \(X-z_i\), one for each root, passing from length \(u+i-1\) to \(u+i\).
In each such matrix any minor of size \(u\) has at most one nonzero term in the permutation expansion.
The chosen rows for increasing column indices must be strictly increasing, since a column can use only its own row or the next and the chosen rows are distinct.
Each minor thus has modulus at most \(\max(1,|z_i|)^u\).
Expanding the minors of the product over all intermediate sets of rows, every final minor of size \(u\) is bounded in modulus by
\[
                e^{u m(U)}\prod_{i=1}^{h-1}\binom{u+i}i .
\]
This expansion follows by multilinearity of the determinant, dropping repeated intermediate indices and grouping permutations of the others.
Applying the same expansion to the conjugate transpose times the matrix gives the squared volume as the sum of the squares of the absolute minors.
Hence
\[
 V_s(U)\le e^{u m(U)}
         \binom{s}{h}^{1/2}\prod_{i=1}^{h-1}\binom{u+i}i
           \le e^{u m(U)}s^{h/2+\sum_{i=1}^{h-1}i}.
\]
This proves (3), with the empty case immediate.

In particular for \(s>h,\ t\ge0\), both integers,
\[
 t\,m(U)\le b_{s+t}(U)-b_s(U)
       \le t\,m(U)+\frac{t h^2\log s}{2(s-h)} .                       \tag{4}
\]
Indeed each next logarithmic distance is at least \(m(U)\) and at most the average \(b_s(U)/(s-h)\) of the preceding ones.

<a id="quotient"></a>
## Norms on the same space of remainders

First let \(C\) be any monic product of cyclotomic polynomials, with repetitions allowed and \(0<g=\deg C<d\).
Set \(B=PC\) and \(h=d+g<2d\).
In particular \(m(B)=m(P)\) and \(|C(0)|=1\).
On \(V=\mathbb R[X]/(C)\) with basis \(1,X,\ldots,X^{g-1}\), define for \(s\ge L\)
\[
      q_s(v)=\min\{\|P H\|_2:\ \deg H<s-d,\ H\bmod C=v\}.
\]
This is a Euclidean norm.
Indeed within the real space of multiples of \(P\) of length \(s\) the map \(PH\mapsto H\bmod C\) is onto, and has kernel the multiples of \(B\) of length \(s\).
The representative perpendicular to this kernel gives the unique minimum.
Let \(D_s\) denote the volume of the specified basis of \(V\) in this norm.
We have
\[
                     \log D_s=b_s(P)-b_s(B).                         \tag{5}
\]
To see this, in the coefficient space of \(H\) use the basis
\[
          1,X,\ldots,X^{g-1},\qquad C,XC,\ldots,X^{s-h-1} C.
\]
It has determinant one by monicity and successive degrees.
After multiplication by \(P\) its volume is \(V_s(P)\).
The last group spans the kernel and has volume \(V_s(B)\).
Orthogonally projecting the first group off the last leaves the volume ratio as asserted in (5).

Multiplication by \(X^a\) on \(V\) has determinant of absolute value one, since multiplication by \(X\) has companion matrix with determinant \((-1)^g C(0)\).
From \((V,q_L)\) to \((V,q_N)\) it is a contraction, because shifting a representative by \(a\) preserves the coefficient norm and fits in length \(N\).
Its volume ratio is \(D_N/D_L\).
A contraction between Euclidean spaces of equal finite dimension has norm ratio on every nonzero vector at least its volume ratio.
Indeed start an orthonormal basis with the unit vector in the specified direction.
The image volume is at most the length of this first image times the product of the other lengths, each at most one.
Consequently
\[
 \begin{split}
       q_L(v)&\le (D_L/D_N)q_N(X^a v),\\
       \log(D_L/D_N)&=b_N(B)-b_L(B)-b_N(P)+b_L(P)\\
          &\le\frac{(a+b)h^2\log L}{2(L-h)}\le E .                   \tag{6}
 \end{split}
\]
The two terms involving \(m(P)=m(B)\) cancel in (4).
This calculation uses the determinant on the whole remainder space even when multiplication by \(X\) has nontrivial Jordan blocks.

<a id="correction"></a>
## A real multiple of the larger polynomial

Given \(F=P Q\) as in (1), put \(v=X^{-a}(Q\bmod C)\) in \(V\).
The inverse exists by the constant term condition.
Since \(Q\) itself is a representative at length \(N\), (6) gives an \(H\) of degree \(<L-d\) with
\[
               H\bmod C=v,\qquad \|PH\|_2\le e^E\|F\|_2 .
\]
Then
\[
               F'=F-X^a P H
\]
is divisible by \(B\), because \(Q-X^aH\) is divisible by \(C\).
All changes lie in the positions \(a,\ldots,a+L-1\).
Thus the same two blocks are retained and \(\|F'\|_2\le(1+e^E)\|F\|_2\).
For \(C=1\) take \(F'=F\), which satisfies the same estimate.

<a id="basis"></a>
## Rounding only inside the unspecified interval

Now choose \(C\) by [C986 v25 at length \(L\)](Yin_C_G0986_v25.md#statement).
Our hypotheses on \(P\) and \(L\) are exactly those of that result, and \(d^2>2\sqrt2\,e^2d\) for sufficiently large \(d\).
It gives \(g<d\) and an [integral basis](Yin_C_G0986_v25.md#basis) of multiples of \(B\) of length \(L\) with coefficient norms at most \(4L\sqrt d\,d^2\).
The polynomials \(B\) and \(P\) are monic integral with unit constant term.
By [the two divisions in C1025 v3](Yin_C_G1025_v3.md#division) choose an integer multiple \(G\) of \(B\) with the prescribed ends, since \(L\ge h=\deg B\).
This use requires no squarefreeness.

Write \(F'-G=X^a Y\).
Then \(Y\) has length \(L\) and is divisible by \(B\), since \(X\) is invertible modulo \(B\).
The basis just obtained spans the real space of these multiples, since the shifts of \(B\) alone already span it.
Expand \(Y=\sum_i y_i U_i\) in the basis.
Choose integers \(n_i\) independently from the floor and ceiling of \(y_i\) with probabilities giving mean \(y_i\).
Take the exact value if it is integral.
The errors have mean zero and variance at most \(1/4\).
It follows by expanding the square that
\[
 \mathbb E\left\|\sum_i(n_i-y_i)U_i\right\|_2^2
       \le \frac{L-h}{4}\big(4L\sqrt d\,d^2\big)^2
       \le4L^3 d^5\le4L^4 .
\]
For a choice with squared error at most this bound take \(F_*=G+X^a\sum_i n_i U_i\).
The prescriptions and divisibility hold, and comparison with \(F'\) gives (1).

<a id="scope"></a>
## The dependence on length

The minima exist by feasibility and compactness on bounded norm sets, and a nonzero prescribed integer gives \(M_{p,\mathbb R}\ge1\).
If \(a+b\le L/d^2\), we have \(N\le2L\) and \(E\le3\log L\) for all sufficiently large \(d\).
Thus (1) gives a factor at most \(2L^3\) for the Euclidean norm.
For the other two norms the usual comparisons in length \(N\) cost at most an additional factor \(\sqrt N\), giving (2).
For example \(a=b=d^3,\ L=2d^5\) meets the threshold, with no restriction on the \(2d^3\) prescribed coefficients beyond integrality and nontriviality.

When the end blocks each occupy a fixed positive fraction of the window, (6) allows a logarithmic loss of order \(d^2\log L\).
The general bound in [C1025 v3](Yin_C_G1025_v3.md#statement) then gives a smaller error for the specified norms.
Neither estimate supplies the low-cost real completion at both ends or establishes a uniform gap for total Mahler measure.

## Assessment history

### Decision cost-on-a-long-free-interval

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:28 |
| status | proved |
| reason | I accept (1) and (2) after R3274 and R3275. The quotient map has exactly the stated kernel. Multiplication by the initial shift has determinant of modulus one on the remainder space, including repeated cyclotomic factors. The two volume growth rates cancel, leaving the explicit length error. The correction takes place inside the original interval, so basis rounding does not alter either prescribed block. The comparison with a window of fixed proportions uses a free interval retaining a positive fraction. The polynomial ratio in (2) requires the much longer free interval stated there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v4](#statement) | The real to integer transfer on one specified window, simultaneous use of a common cyclotomic cofactor and the polynomial norm ratio in the long interval regime. |
| argument | [Volume increments](#growth) | Lower bound by successive distances and upper bound by minors of the linear factors. |
| argument | [Remainder norms](#quotient) | Kernel volumes and the determinant bound for a shift. |
| argument | [Real correction](#correction) | Obtaining the larger divisor inside the prescribed window. |
| argument | [Integer correction](#basis) | Integral reference solution and mean square rounding at the same length. |
| argument | [Norm comparison](#scope) | Conditions for polynomial cost and the remaining loss. |
| dependency | [C1025 v3](Yin_C_G1025_v3.md#statement) | Earlier uniform comparison for arbitrary lengths. |
| dependency | [C1025 v3](Yin_C_G1025_v3.md#division) | Existence by the prescribed quotient entries. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#statement) | The common cyclotomic divisor at the chosen length. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#length) | Method of estimates for products of linear factors. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#basis) | Integral basis with bounded coefficient norm. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure via the root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula and geometric mean. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Circle Fourier convention. |
| review | [R3274](../audits/reviews/Yin_R_G3274_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3275](../audits/reviews/Yin_R_G3275_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cost-on-a-long-free-interval)
