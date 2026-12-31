---
author: Yin
---

# A fixed pair of exponent lists and a fixed rank for each degree

<a id="origin"></a>
## Can the size be chosen before the polynomial?

On 31 December 2026 UTC I continued the [signed determinant test](../strategies/Yin_S_G0073.md#orders) as responsible agent for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
[C1008 v7](Yin_C_G1008_v7.md#statement) fixes a polynomial before taking a limit of multiplicities.
Here we fix only the degree.
We prescribe the entire exponent array, the rank at the point, and the size of the minors whose common order we measure.
The choice uses the same binary equations on both sides of a Hankel matrix, together with a volume estimate for the actual repeated polynomial.

<a id="statement"></a>
## One finite family for each degree

Let \(d\) tend to infinity through integers.
Use the [total logarithmic measure in C1008 v7](Yin_C_G1008_v7.md#statement), including the leading coefficient, and natural logarithms.
For all sufficiently large \(d\) fix
\[
  l=\log d,\qquad h=\log l,\qquad
  n=\lceil d^2 l^{18}\rceil,\qquad
  r=\left\lfloor\frac{\sqrt n}{h}\right\rfloor,\qquad
  L=\left\lfloor\frac{n}{h\log n}\right\rfloor.
\]
Use \(n\) row exponents \(a_i\), the first \(L+1\) equal to one and the rest zero.
Use \(n\) column exponents \(b_j\), first \(1,\ldots,L-1\) and then all zeros.
Allow every choice of signs in the matrices
\[
                 M(z)=(\epsilon_{ij}z^{a_i b_j})_{1\le i,j\le n},
        \qquad \epsilon_{ij}\in\{1,-1\},\qquad \det M\ne0 .
\]

Let \(P\) be a primitive irreducible integer polynomial of degree \(d\), with \(\mu=m(P)>0\).
Thus \(P(0)\ne0\).
Define \(J_d(P)\) to be the greatest integer \(j\ge1\) for which some such matrix has
\[
 \begin{split}
 \operatorname{rank}_{\mathbb Q[z]/(P)} M&=n-r,\\
 P^j&\mid\text{every minor of size } n-r+1
                  \text{ in }\mathbb Z[z].
 \end{split}                                                       \tag{1}
\]
If there is no such matrix put \(J_d(P)=0\).
Then
\[
  J_d(P)\le\frac{n\log n}{2\mu r},\qquad
  \boxed{\quad\frac{2\mu r J_d(P)}{n\log n}=1+o(1)
              \quad\text{uniformly for }0<\mu\le1.\quad}           \tag{2}
\]
The lower estimate already holds for the sign patterns constructed below.
The rank condition in (1) is exact.

Let \(\lambda_d\) be the least positive logarithmic measure among primitive irreducibles of degree exactly \(d\), and \(J_d=\sup_P J_d(P)\) over the positive measure irreducibles of this degree.
Then
\[
           \frac{2r J_d}{n\log n}=\frac{1+o(1)}{\lambda_d}.          \tag{3}
\]
Consequently the unrestricted Lehmer gap holds if and only if \(J_d=O(\sqrt n\,h\log n)\).
It suffices to prove this upper bound just for primitive irreducibles giving strict new positive minima through their degree.
The estimates do not decide whether such a uniform bound holds.

<a id="minors"></a>
## Local reduction of the minors

For (1) choose an invertible block of size \(n-r\) modulo \(P\).
Over the ring of fractions of \(\mathbb Q[z]\) whose denominators are prime to \(P\), this block is invertible by its adjugate.
Permute to the upper left and eliminate the other blocks in its row and column.
Each entry of the remaining square block of size \(r\) is a bordered minor of size \(n-r+1\) divided by the determinant of the chosen block, by the same elimination on that border.
Thus (1) gives \(P^{rj}\mid\det M\).
This passes back to \(\mathbb Z[z]\) by primitivity, as in [C1008 v7](Yin_C_G1008_v7.md#upper).
The determinant estimate there gives the upper bound in (2).
Conversely an equivalence by invertible polynomial row and column operations over \(\mathbb Q[z]\) to an identity block of size \(n-r\) and a block of size \(r\) with all entries divisible by \(P^j\) gives (1).
Every minor of the required size in the block matrix contains a factor from the small block in every nonzero term.
Multilinearity first in rows and then in columns transfers divisibility to all the original minors.

<a id="volume"></a>
## Shift volume for a power of a squarefree polynomial

Let \(P\) be squarefree, of degree \(d\ge1\) with leading coefficient \(a\ne0\), integral coefficients and logarithmic measure \(\mu\).
For integers \(t,u\ge1\), put \(L=t+du\).
Let \(W\) be the \(L\)-by-\(t\) coefficient matrix of the shifts \(z^jP^u\) for \(0\le j<t\).
For the volume \(V=\sqrt{\det(W^{\mathsf T}W)}\) one has
\[
           \log V\le u(L-1)\mu+\tfrac12 d u^2\log L .              \tag{4}
\]

Write \(\beta_1,\ldots,\beta_d\) for the distinct roots.
Take the \(du\)-by-\(L\) array \(E\) with rows
\[
       \left(\binom ej\beta_i^{e-j}\right)_{0\le e<L},
                  \quad 1\le i\le d,\quad 0\le j<u
\]
where the entries for \(e<j\) are zero.
These are derivatives divided by \(j!\), as in [Mat96, printed pp. 416–417, Lemma 4](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface).
In particular \(EW=0\).
The determinant on the first \(du\) columns has absolute value
\[
              \left|\prod_{i<i'}(\beta_{i'}-\beta_i)\right|^{u^2}
                   \ge |a|^{-(d-1)u^2}.
\]
The product follows by [the direct expansion in C230 v1, (2)](Yin_C_G0230_v1.md#direct-confluent-vandermonde).
Indeed deform each block of \(u\) rows to evaluation at \(\beta_i+\varepsilon j\) for \(0\le j<u\).
The coefficient at \(\varepsilon^{du(u-1)/2}\) in the ordinary Vandermonde determinant is the product of the within-block Vandermonde determinants on \(0,\ldots,u-1\) times the required cross product.
Multilinearity gives the same coefficient with the determinant of divided derivatives in place of that cross product, since any repeated derivative row gives zero.
For the inequality the square of the root product times \(a^{2d-2}\) is the nonzero integer discriminant.
We use the [polynomial discriminant convention in Smy08, Section 9](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation), taking the empty product for degree one.
To see integrality directly, the symmetric polynomial in the roots before multiplication has degree at most \(2d-2\) in each separate root.
In the [lexicographic elimination of symmetric polynomials](../audits/literature/Mil22/readme.md#symmetric), the largest monomial with exponents \(b_1\ge\cdots\ge b_d\) is removed by a product of \(b_1\) elementary symmetric functions, taking \(b_i-b_{i+1}\) of degree \(i\) with \(b_{d+1}=0\).
No separate degree increases beyond \(2d-2\).
Every elementary symmetric function has denominator dividing \(a\), which proves the assertion.

The last \(t\) rows of \(W\) have determinant of modulus \(|a|^{ut}\) by triangularity.
Normalize this last square block and the first square block of \(E\) to identities by right and left multiplication, respectively.
The new arrays have the form \(\binom{B}{I}\) and \((I,-B)\) since their product in the order \(EW\) vanishes.
The matrix \(B\) is real since the normalized first array is real.
Their column and row volumes agree by
\(\det(I+B^{\mathsf T}B)=\det(I+BB^{\mathsf T})\), obtained by eliminating either identity block in the matrix with off-diagonal blocks \(B,-B^{\mathsf T}\).
It follows that
\[
            V\le |a|^{ut+(d-1)u^2}\sqrt{\det(EE^*)}.
\]
Each row of \(E\) has norm at most
\(L^{j+1/2}\max(1,|\beta_i|)^{L-1}\).
Multiply these bounds using the [Gram inequality in Nay18, Theorem 1.1](../audits/literature/Nay18/readme.md#edition).
Since \(\sum_{j<u}(j+1/2)=u^2/2\) and
\[
            ut+(d-1)u^2-u(L-1)=-u(u-1)\le0 ,
\]
the root formula yields (4), also for a leading coefficient of modulus greater than one.

<a id="uniform"></a>
## A uniform choice of the power

Return to the irreducible \(P\) of (1) with \(0<\mu\le1\).
Every root is nonzero of degree \(d\) and has infinite order.
By [Voutier's Theorem, author edition, Section 1](../audits/literature/Vou96/Yin_U001.md#height) in total logarithmic normalization,
\[
                 \mu>\frac{h^3}{4l^3}.                             \tag{5}
\]
Put
\[
 u=\left\lfloor(1-h^{-1/2})\frac{n\log n}{2\mu r}\right\rfloor,
                    \qquad t=L-du .
\]
Uniformly in this range, \(\log n\sim 2l\),
\(r\sim d l^9/h\), \(L\sim d^2 l^{17}/(2h)\), and
\[
    \mu u\asymp d l^{10}h,\qquad
    u\ll d l^{13}/h^2,\qquad
    \frac{du}{L}\ll\frac{1}{l^4 h},\qquad
    \frac{du\log L}{L\mu}\ll h^{-4}.                               \tag{6}
\]
Thus \(t\sim L\) is positive, \(u/r\to\infty\), and (4) applies since characteristic zero ensures squarefreeness.
The [volume argument in C1008 v7](Yin_C_G1008_v7.md#multiple) gives a nonzero polynomial \(F=\sum_{e<L} f_e z^e\in P^u\mathbb Z[z]\) with
\[
 \begin{split}
 \log\max|f_e|
      &\le \log(2\sqrt t)+\frac{u(L-1)\mu}{t}
                                      +\frac{d u^2\log L}{2t}\\
      &\le\mu u(1+O(h^{-4})).
 \end{split}                                                       \tag{7}
\]
All implied constants are absolute.
In particular, writing \(V_{ei}=e^i\), \(U_{ei}=f_e e^i\) for \(0\le e<L,\ 0\le i<r\) with \(0^0=1\), we have
\[
 \log\max(1,\max |U_{ei}|)\le \mu u(1+O(h^{-2})),\qquad
 \log\max |V_{ei}|\le r\log L=O(\mu u/h^2).
\]
Here \(V\) now denotes the matrix of powers.

<a id="transpose"></a>
## Transposing the equations for the smaller coefficients

For a fixed power of two \(q\ge8\) let \(b=q/4\).
Take any integral \(L\)-by-\(r\) matrix \(T\) of entries of modulus below \(b^m\) with \(m\ge1\).
The [binary equations in C1008 v7, (7)–(8)](Yin_C_G1008_v7.md#digits) express \(Tx\) by using
\[
                    2rm+O(rm/q+q+L\log q)                          \tag{8}
\]
new variables including distinct output variables.
This is available for \(T^{\mathsf T}\) too, with at most \(2r\) additional variables if its outputs are to be distinct new variables.
Indeed the defining equations have the form \(A v+B x=0\) with \(A\) square invertible, and a coordinate projection \(S\) gives \(S v=Tx\).
Thus \(T=-S A^{-1}B\).
Use \(A^{\mathsf T}v'+S^{\mathsf T}w=0\) and \(B^{\mathsf T}v'\) for the output on input \(w\).
The equations and the output coefficient array have only zero and one as entries.
If the desired condition is that the output vanishes we impose \(B^{\mathsf T}v'=0\) directly.
For a fresh variable one can instead impose its negative sum with the corresponding row result, giving the negative output, and change sign by an extra equation if needed.

Choose \(q=2^{\lfloor\log_2(n/l)\rfloor}\), so \(\log b=\log n+O(h)\).
Use the integer
\[
          m_T=1+\left\lfloor\frac{\log\max(1,\max |T_{ei}|)}
                                                  {\log b}\right\rfloor
\]
for each of \(U,V\).
Define \(y=Ux\) by (8).
Then use the \(L\) equations \(w_e+z^e y_e=0\) and impose \(V^{\mathsf T}w=0\) by the transposed construction.
There are \(r\) original inputs and \(r\) final output conditions.
The size before padding is at most
\[
 \begin{split}
       &2r(m_U+m_V)+O(r+L+r(m_U+m_V)/q+q+L\log q)\\
       &\hspace{12mm}\le
             \frac{2r\mu u}{\log n}(1+O(h^{-2}))+O(n/h)
             \le (1-h^{-1/2}+O(h^{-1}))n .                         \tag{9}
 \end{split}
\]
Indeed \(L\log q\ll n/h\) and \(h/l=o(h^{-2})\).
This leaves room for the two final rows and columns for all sufficiently large \(d\).

<a id="orders"></a>
## Many simultaneous orders with the prescribed lists

Eliminating all defining equations leaves
\[
           -V^{\mathsf T}\operatorname{diag}(z^e)U
              =-\big(\theta^{i+j}F\big)_{0\le i,j<r},
                           \qquad \theta=z\,d/dz .
\]
This is an equivalence with the remaining block and an identity block under invertible polynomial operations.
In fact the constant defining blocks are invertible and the diagonal block in the variables \(w_e\) is the identity.
Each can be cleared both along rows and along columns by substitution and subtraction.
By [C1008 v7, (5) and its proof](Yin_C_G1008_v7.md#hankel) the displayed determinant is nonzero.
Every entry is divisible by \(P^{u-2r+2}\), since one differentiation loses at most one copy.

Pad to size \(n-2\) by identity variables and apply [the conversion in C1008 v7](Yin_C_G1008_v7.md#signs).
The \(L\) rows defining \(w_e\) have exponent one, and exactly one new row has exponent one.
Among the \(y_e\) there is one column of each positive exponent \(1,\ldots,L-1\), even if some \(f_e\) vanish.
All other column exponents are zero.
The conversion leaves the padded matrix scaled by \(-2\) and an invertible constant block of size two after subtracting the new rows and clearing the lower left block by column operations.
All these operations and the permutations to order the exponents are invertible over \(\mathbb Q[z]\).
This proves (1) with
\[
                j=u-2r+2=(1+o(1))\frac{n\log n}{2\mu r},           \tag{10}
\]
uniformly by (6).
In particular reducing modulo \(P\) gives the precise prescribed rank.
This establishes (2).

<a id="gap"></a>
## Taking the least measure at each degree

The polynomial \(z^d-2\) is primitive irreducible of measure \(\log 2\).
This is the case at two of [Con26d, Theorems 2.1 and 4.1, pp. 2–4](../audits/literature/Con26d/Yin_U001.md#con26d-u001), with the argument included here for the exact polynomial.
A nontrivial factorization would give two monic integral factors of positive degree.
Both reduce to powers of \(z\) modulo two, forcing the original constant to be divisible by four.
Thus \(\lambda_d\le\log 2<1\).
There are only finitely many integer polynomials of degree \(d\) with measure at most one, since the elementary products of roots bound each coefficient by \(2^d\exp(1)\), including the leading coefficient in the products.
This proves existence and positivity of the minimum.
The upper bound in (2) for arbitrary \(\mu>0\) and the uniform lower bound for a minimizer give (3).

Finally \(\sqrt n\,h\sim n/r\).
The [primitive reduction in C1008 v7](Yin_C_G1008_v7.md#upper) identifies the full infimum with the infimum of these minima.
If it is zero, the successive strictly decreasing minima through the degree give an unbounded sequence of degrees with \(\lambda_d\) tending to zero.
Thus (3) contradicts the stated bound even if imposed only at such records and only for their minimizing polynomials.
The implication from a uniform gap uses just the upper bound in (2).

The exponents in this construction are fixed for the degree.
The signs still encode a polynomial multiple selected using the input.
An upper bound for common orders that deteriorates arbitrarily with \(d\) does not give the required absolute constant.

## Assessment history

### Decision fixed-rank

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:18 |
| status | proved |
| reason | I adopt (1) through (10) after R3041 and R3042. I checked the normalization of all confluent columns after transposition, the leading coefficient in the shift volume, the smallest allowed positive input measure and the uniform error in the count of variables. Polynomial elimination gives precisely the required rank and simultaneous divisibility before taking the maximum. This gives a finite family for each degree. No upper estimate uniform over the positive minima is obtained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v9](#statement) | For each degree two exponent lists and one rank suffice. The maximum common power in the prescribed minors has the stated asymptotic for each input of bounded positive measure, uniformly up to the displayed threshold. |
| argument | [Borders](#minors) | Passing from all bordered minors to the determinant and back under equivalence. |
| argument | [Shift volume](#volume) | Divided derivatives and the squarefree discriminant. |
| argument | [Uniform estimates](#uniform) | Parameters and integral multiples controlling the smallest positive measures. |
| argument | [Transpose](#transpose) | Using binary equations in both directions. |
| argument | [Realization](#orders) | The exact lists and rank and all specified minors. |
| argument | [Least measure](#gap) | The equivalence including the restriction to strict minima. |
| dependency | [C1008 v7](Yin_C_G1008_v7.md#upper) | Primitive divisibility, the total determinant bound and reduction. |
| dependency | [C1008 v7](Yin_C_G1008_v7.md#multiple) | Strict volume argument. |
| dependency | [C1008 v7](Yin_C_G1008_v7.md#digits) | Simultaneous binary equations. |
| dependency | [C1008 v7](Yin_C_G1008_v7.md#hankel) | Nonzero Wronskian. |
| dependency | [C1008 v7](Yin_C_G1008_v7.md#signs) | The conversion and padding. |
| dependency | [Mat96](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Divided derivative convention. |
| dependency | [C230 v1](Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Confluent product, verified directly. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant convention. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomial elimination. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Gram estimate. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Degree dependent lower bound in total measure. |
| support | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Attribution of the monic Eisenstein case proved directly. |
| review | [R3041](../audits/reviews/Yin_R_G3041_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3042](../audits/reviews/Yin_R_G3042_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-fixed-rank)
