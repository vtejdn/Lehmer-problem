---
author: Yin
---

# Sharp multiplicities of prescribed factors in signed monomial determinants

<a id="origin"></a>
## Realizing a large power at the cost of its logarithmic measure

On 31 December 2026 UTC I developed this argument as the responsible agent for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The question came from the [signed determinant test](../strategies/Yin_S_G0073.md#mechanism) and the [Wronskians in C1008 v4](Yin_C_G1008_v4.md#statement).
A strategy delegate studying interior Hankel indices proposed taking a small integral multiple of a high power by estimating the volume of its coefficient shifts.
I use that observation with the first Hankel indices.
The size estimate below comes from imposing simultaneous linear equations for all the digits of a rectangular matrix.
This permits auxiliary coordinates that do not occur among the exponents of the polynomial.

<a id="statement"></a>
## Exact asymptotic cost and the unrestricted gap

Let \(P\in\mathbb Z[z]\) be primitive of degree \(d\ge1\) with \(P(0)\ne0\) and \(\mu=m(P)>0\).
Use the total logarithmic measure
\[
 m\left(c\prod_i(z-\alpha_i)\right)
 =\log|c|+\sum_i\log\max(1,|\alpha_i|)
 =\int_{\mathbb T}\log|P(z)|\,d\nu(z)
\]
when the displayed product is \(P\), counting all multiplicities.
Here \(\nu\) is probability arclength and logarithms are natural unless a base is given.
We use the [integral normalization in Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and [the root sum deduced from Jensen's formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) in [Hay59, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).

For each \(n\ge2\) take the nonzero determinants
\[
 D(z)=\det\big(\epsilon_{ij}z^{a_i b_j}\big)_{i,j=1}^n,
 \qquad \epsilon_{ij}\in\{-1,1\},\quad
 a_i\in\{0,1\},\quad b_j\in\mathbb Z_{\ge0}.
\]
Exponents may repeat.
Write \(R_n(P)\) for the largest \(k\ge0\) such that \(P^k\mid D\) in \(\mathbb Z[z]\) for some such \(D\).
Then
\[
        R_n(P)\le\frac{n\log n}{2\mu},\qquad
        \lim_{n\to\infty}\frac{2\mu R_n(P)}{n\log n}=1.                \tag{1}
\]
The lower estimate still holds on imposing both
\[
   \#\{i:a_i=1\}\le\sqrt n\,(\log n)^5,\qquad
   \max_j b_j\le\sqrt n\,(\log n)^5.                                \tag{2}
\]
The limit is for each fixed \(P\).
The upper bound remains valid with arbitrary nonnegative integer row exponents.

Let \(\lambda\) be the infimum of all positive total logarithmic measures of nonzero integer polynomials.
With either the above class, its restriction (2), or arbitrary nonnegative row and column exponents, take
\[
        M_n=\sup_{D,\,\alpha}\operatorname{ord}_{\alpha}D
\]
over these determinants and nonzero complex numbers of infinite multiplicative order.
In the extended positive reals,
\[
                 \lim_{n\to\infty}\frac{2M_n}{n\log n}
                 =\frac{1}{\lambda},\qquad 1/0=+\infty .           \tag{3}
\]
In particular a uniform upper bound \(M_n\ll n\log n\) is equivalent to the full positive gap alternative.
No such bound is asserted here.

<a id="upper"></a>
## The upper bound and the factors in the infimum

A nonsingular constant sign matrix exists in every size by [the first construction in C1008 v4](Yin_C_G1008_v4.md#signs).
On the unit circle each row has Euclidean norm \(\sqrt n\).
Apply the determinant inequality for the row Gram matrix with singleton blocks in [Nay18, arXiv v2, Theorem 1.1, pp. 1–2](../audits/literature/Nay18/readme.md#edition) when the matrix is nonsingular.
At singular points the same bound on the modulus holds.
Hence \(m(D)\le n\log(n)/2\).
Every nonzero integer polynomial cofactor has nonnegative measure by the root formula.
Additivity gives the upper estimate in (1) and ensures the maximum exists.

A nontorsion zero has a primitive irreducible polynomial \(Q\) with \(Q(0)\ne0\) and \(m(Q)>0\).
Indeed if such an integral polynomial had measure zero it would be monic up to sign and all roots would have modulus one.
The monic polynomials on their positive powers then have bounded integer coefficients by the [symmetric polynomial theorem in Mil22, printed p. 100](../audits/literature/Mil22/readme.md#symmetric).
Their roots form a finite set and every original root is a root of unity.
Conversely a primitive irreducible polynomial of positive measure and nonzero constant cannot have a root of unity since it would divide \(z^h-1\) for some \(h\) and thus have measure zero.
We use the primitive product argument in [Hun74, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) to pass from rational divisibility to integral divisibility throughout.
The roots of \(Q\) are simple since its derivative has smaller degree and is nonzero.
Thus the order of the zero in \(D\) equals the exponent of \(Q\).

The infimum \(\lambda\) equals the infimum over these primitive irreducibles.
Indeed factor an arbitrary integral polynomial over the rationals and separate its integral content.
Any factor \(z\) contributes zero, and positive measure from the content alone is at least \(\log 2=m(z-2)\).
Additivity and nonnegativity prove the assertion.
Now the upper bound in (1) applies to each such irreducible.
For the reverse inequality in (3) take the lower limit for one fixed irreducible in (1) and then the supremum of the reciprocals of their measures.
This last order of operations requires no uniform approximation in (1).

<a id="multiple"></a>
## An integral multiple with small coefficients

Let \(u\) tend to infinity through integers.
Write \(l=\log u\), \(t=\lceil u l^2\rceil\) and \(L=t+du\).
There is a nonzero polynomial
\[
           F(z)=\sum_{e=0}^{L-1}f_e z^e\in P^u\mathbb Z[z],
        \qquad \log\max_e |f_e|\le\mu u+o_P(u).                    \tag{4}
\]
Here and below the notation \(o_P\) allows dependence on the fixed polynomial.

Consider multiplication by \(P^u\) on the coefficient space of polynomials of degree below \(t\), with target dimension \(L\).
The \(t\) integer columns are independent.
Write \(V\) for the Euclidean volume of their parallelepiped.
For a root \(\beta\) the matrix of multiplication by \(z-\beta\) is bidiagonal.
Every minor of size \(t\) is zero or a signed monomial in \(\beta\) of degree at most \(t\).
Indeed the selected columns in any contributing matching must be paired with the selected rows in increasing order.
The matrix on \(t\)-fold exterior products has these minors as entries, by expanding a wedge of columns.
Its norm on the induced Euclidean space is at most \(\binom Lt\max(1,|\beta|)^t\), by the sum of squares bound on its entries.
Taking products over all \(du\) linear factors and including the leading coefficient gives
\[
        \frac{\log V}{t}
        \le \mu u+\frac{du}{t}\log\binom L{du}
        =\mu u+o_P(u).
\]
Here \(\log\binom L{du}\le du\log(\mathrm e L/(du))\), for instance by expanding \((1+du/L)^L\).
The norm of the exterior product of the original columns equals their real volume, also when the map is evaluated after complexification.

A cube in the real image space of side \(2V^{1/t}\) in orthonormal coordinates has volume greater than \(V\).
Translate its pieces from the fundamental parallelepipeds back to one of them.
Two pieces overlap in positive volume, so two points differ by a nonzero integer combination of the columns.
This argument is the strict volume comparison in [Fuk19, §1.3, pp. 10–11](../audits/literature/Fuk19/readme.md#edition), as used for a different map in [C147 v227](Yin_C_G0147_v227.md#lattice).
The difference has norm at most \(2\sqrt t\,V^{1/t}\).
It gives (4).

<a id="hankel"></a>
## Passing to many copies of the prescribed factor

Set \(r=\lfloor u/l^4\rfloor\) and take \(u\) large enough that \(1\le r<u\).
Write \(\theta=z\,d/dz\) and
\[
 \begin{split}
 C(z)&=(\theta^{i+j}F(z))_{0\le i,j<r}
          =V_0^{\mathsf T}\operatorname{diag}(z^e)_{0\le e<L} U,\\
 (V_0)_{ej}&=e^j,\qquad U_{ei}=f_e e^i,\qquad 0^0=1 .
 \end{split}                                                       \tag{5}
\]
At a root \(\alpha\) of \(P\) of multiplicity \(h\) we have \(K=\operatorname{ord}_\alpha F\ge hu\) and \(\alpha\ne0\).
The polynomial \(F\) has at least \(K+1\) nonzero terms.
Otherwise its Euler derivatives of orders below the number of terms give a nonsingular Vandermonde system on the distinct exponents annihilating the nonzero terms evaluated at \(\alpha\).
Thus the [Wronskian calculation in C1008 v4, (7)](Yin_C_G1008_v4.md#trigger) applies with the actual support size.
In particular
\[
    \det C\ne0,\qquad
    \operatorname{ord}_\alpha\det C=r(K-r+1)\ge h r(u-r+1).
\]
In the coordinate \(z=\alpha\exp x\) the first \(r\) successive derivatives have distinct orders \(K,\ldots,K-r+1\).
Their leading terms in the Wronskian give the Vandermonde determinant on these orders times nonzero coefficients.
This also verifies the formula directly.
Consequently \(P^{r(u-r+1)}\mid\det C\) in \(\mathbb Z[z]\).
The next steps retain this determinant up to a nonzero constant.

<a id="equations"></a>
## Encoding integral linear forms by equations

We use homogeneous linear equations with entries zero or one in addition to the monomial entries introduced later.
The number of extra variables always equals the number of defining equations.
An input need not have its own defining equation.
A starting list of \(r\) inputs will eventually be closed by \(r\) output conditions.
For operations in which the new variable is the negative sum of a subset of earlier variables, the block in the new variables is triangular with diagonal one.
A copy with opposite sign costs one equation, and a copy with the same sign costs two.
Multiplying by two costs a bounded number by adding two distinct copies.
These rules permit computing a signed sum of distinct earlier variables with bounded cost per form independent of its length.
Indeed take separate negative sums for its positive and negative terms and reverse signs as needed.
An empty sum can be represented by a fresh variable set to zero.
Thus any linear form in distinct available variables with integral coefficients of absolute value below \(2^b\) for an integer \(b\ge1\) costs \(O(b)\) new variables.
Form the signed sums for the separate binary positions, and combine them by successive doublings and additions.
Outputs can always be fresh variables.

We will also use a group of simultaneous equations where the internal coefficient block has determinant of modulus one.
Eliminating such a block preserves the absolute constant multiplier of the determinant of the remaining equations.
Indeed for a block \(A\) in the variables being eliminated subtract from each remaining row the linear combination of its rows given by the corresponding coefficients times \(A^{-1}\).
The new lower block is exactly substitution of the solved expressions.
Permuting rows and columns if required contributes only a sign.

<a id="digits"></a>
## Simultaneous multiplication by the digit base

Let \(q\ge8\) be a power of two and \(b=q/4\).
There is a binary matrix \(A\) of size \(q-1\) satisfying
\[
             A^{\mathsf T}A=b(I+J),                                \tag{6}
\]
where \(J\) has every entry one.
To see this start with the one by one matrix with entry one.
Repeat the replacement
\[
             H\longmapsto
             \begin{pmatrix}H&H\\H&-H\end{pmatrix}
\]
until the size is \(q\).
The resulting sign matrix has first row and column all ones and \(H^{\mathsf T}H=qI\).
Delete the first row and column to obtain \(H_0\).
Each column sum of \(H_0\) is \(-1\) and \(H_0^{\mathsf T}H_0=qI-J\).
Taking \(A=(J-H_0)/2\) gives (6).

Given \(r\) distinct inputs \(x_i\) and an integer \(m\ge1\), require
\[
          x_{i,0}=x_i,\qquad x_{i,j+1}=b x_{i,j}
                   \quad(0\le i<r,\ 0\le j<m).
\]
Here \(x_{i,0}\) denotes the input itself.
We claim that all \(rm\) new variables and the auxiliary ones can be defined at total cost
\[
                2rm+O(rm/q+q)                                     \tag{7}
\]
in binary equations, even when \(q\) is much larger than \(r\).

Partition the \(rm\) source positions \((i,j)\) into groups of size at most \(q-2\), filling all but possibly the last.
For each group take its sources, pad with zero entries to length \(q-2\), and append one new variable defined by requiring the resulting column \(v\) to have sum zero.
Padding uses no variables since zero terms can be omitted.
Introduce \(q-1\) variables \(w\) by the equations \(w+Av=0\).
For every occupied position \(\ell\) in the group impose the equation
\[
                  x_{i,j+1}+(A^{\mathsf T}w)_\ell=0
\]
for the successor of its source.
All entries of these defining equations are zero or one.
In particular the successor in the last equation is distinct from the variables in \(w\).
First eliminate the appended variables and all the \(w\)'s with the \(x_{i,j}\) held as formal variables.
This is triangular and leaves exactly \(x_{i,j+1}-b x_{i,j}=0\) by (6).
These remaining equations are triangular in order of increasing \(j\) with diagonal one.
This proves the determinant assertion for the simultaneous block irrespective of which source positions were grouped together.
The count is \(rm+q\lceil rm/(q-2)\rceil\), which gives (7).

For an integral \(L\)-by-\(r\) matrix \(U\) with \(\max|U_{ei}|< b^m\) we can therefore impose \(y=Ux\) with fresh outputs using
\[
              2rm+O(rm/q+q+L\log q)                               \tag{8}
\]
variables and equations.
Expand each signed entry into \(m\) signed base \(b\) digits using its absolute value and its sign.
Each \(y_e\) is now one linear form with coefficients of modulus below \(b\) in the distinct variables \(x_{i,j}\) for \(0\le j<m\).
Use the binary operations above for the \(L\) forms.
The variables for position \(m\) may be left unused after their defining equations.

<a id="size"></a>
## The size of the determinant

Take
\[
 q=2^{\lfloor\log_2(u^2/l^{10})\rfloor},\qquad
 b=q/4,\qquad
 m=1+\left\lfloor\frac{\log\max(1,\max_{e,i}|U_{ei}|)}{\log b}\right\rfloor
\]
for \(U\) in (5).
Then \(q\ge8\) eventually, \(\log b=(2+o(1))l\), and
\[
          \log\max(1,\max|U_{ei}|)
             \le\mu u+o_P(u)+r\log L=\mu u+o_P(u)
\]
by (4).
Use (8) on the \(r\) initial variables to obtain \(y=Ux\).
Add \(L\) equations with new variables \(w_e\) given by
\[
                         w_e+z^e y_e=0,\qquad 0\le e<L.             \tag{9}
\]
Compute \(V_0^{\mathsf T} w\) by the binary operations, using \(O(r(1+r\log L))\) further variables in total since the entries are bounded by \(L^r\).
Finally set the \(r\) outputs to zero by \(r\) additional equations.

This gives a square matrix with determinant \(\pm\det C\), by elimination down to the \(r\) input variables.
Give (9) row exponent one and all other rows exponent zero.
Give \(y_e\) column exponent \(e\) and all other variables column exponent zero.
Thus every entry is zero or \(z^{a_i b_j}\) with the prescribed form of the exponents.
The size is bounded by
\[
 \begin{split}
 N_u
    &\le 2rm+O(rm/q+q+L\log q+r+r^2\log L)\\
    &\le(\mu+o_P(1))\frac{ru}{l}
      =(\mu+o_P(1))\frac{u^2}{l^5}.                               \tag{10}
 \end{split}
\]
Indeed \(L=O_P(u l^2)\), \(q\le u^2/l^{10}\), and \(r\log L=O_P(u/l^3)\).
All terms in the error on the first line are \(o_P(ru/l)\).

<a id="signs"></a>
## Filling the zeros and reaching each size

First allow padding with any identity block, using row and column exponents zero there and zero entries off the blocks.
For a resulting matrix \(B\) of size \(N\) let \(E_{ij}=z^{a_i b_j}\), including the entries where \(B_{ij}=0\).
Add two rows of exponents zero and one and two columns of exponent zero.
The upper left block is \(E-2B\).
In the original columns the two new rows are \((1)_j\) and \((z^{b_j})_j\).
In the two new columns give every row the pair \((1,1)\) if its row exponent is zero and \((1,-1)\) if its row exponent is one.
All entries are signed monomials as required.
Subtract the new row of the matching type from each old row.
This leaves \(-2B\) above the last two rows in the first \(N\) columns and zero in the upper right block.
The lower right determinant is \(-2\).
Consequently the signed determinant is \((-2)^{N+1}\det B\).
There are at most \(L+1\) row exponents equal to one, and every column exponent is below \(L\).

Fix \(\varepsilon>0\).
For any sufficiently large \(n\), choose the largest integer \(u\ge 20\) such that
\[
             (\mu+\varepsilon)u^2/(\log u)^5\le n .
\]
This choice tends to infinity and consecutive values of the expression on the left have ratio tending to one.
Thus \(n\sim(\mu+\varepsilon)u^2/l^5\) and \(\log n\sim 2l\).
By (10) the construction fits with \(N=n-2\) after padding.
Also \(L+1=O_P(u l^2)=o(\sqrt n\,(\log n)^5)\), proving (2).
It follows that
\[
        \liminf_{n\to\infty}\frac{2R_n(P)}{n\log n}
        \ge\lim_{n\to\infty}\frac{2r(u-r+1)}{n\log n}
        =\frac{1}{\mu+\varepsilon}.
\]
Letting \(\varepsilon\) tend to zero proves (1), and the earlier argument proves (3).

<a id="limits"></a>
## What an upper bound must control

The construction starts with the prescribed polynomial.
It gives no existence argument for polynomials of small positive measure.
Even in (2) an upper bound of order \(n\log n\) on the multiplicity at each nontorsion point would resolve the original gap question.
Here the order is measured at one point at a time.
The multiplicity is transferred by auxiliary equations with many zero entries before the final two rows and columns are added.
A bound restricted to a representation of the form [C1008 v4, (5)](Yin_C_G1008_v4.md#statement) for the original Hankel matrix, without the auxiliary equations, would require a separate transfer argument.

## Assessment history

### Decision sharp-order

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:04 |
| status | proved |
| reason | I adopt (1) through (10) at the displayed quantifiers after R3037 and R3038. I checked the cost of the auxiliary equations, the order in which the internal variables are eliminated, the simultaneous bounds on the exponents and the padding argument. Both reviews verify the local proof of the zero measure criterion. R3038 left its bibliographic identification outside the passages checked. I verified the exact matching Kronecker statement in MV226, fixed revision 25cfec7, Section 3, lines 86–87, also identified by R3037. The support entry records this attribution. Taking a limit for each prescribed polynomial is sufficient for (3). Neither the existence of shrinking inputs nor the uniform order bound follows from the construction alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v7](#statement) | The greatest exponent of any prescribed primitive factor with positive measure and nonzero constant has a sharp limit. A uniform multiplicity bound for this restricted class is equivalent to the full gap. |
| argument | [Upper bound](#upper) | Determinant cost and the primitive irreducible reduction. |
| argument | [Integral multiple](#multiple) | Covolume of the shifts of a high power. |
| argument | [Hankel determinant](#hankel) | Simultaneous divisibility at all roots with their original multiplicities. |
| argument | [Linear equations](#equations) | Operations with entries zero or one and elimination. |
| argument | [Simultaneous multiplication](#digits) | The binary matrix and the digit expansion for many inputs. |
| argument | [Size](#size) | Choice of parameters for one fixed polynomial. |
| argument | [Signs and padding](#signs) | Two extra rows and columns and the passage to every large size. |
| argument | [Scope](#limits) | Prescribed inputs and auxiliary equations. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#signs) | Constant sign matrix. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#trigger) | The Wronskian order for successive derivatives. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Gram estimate. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Integral symmetric functions. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive product argument. |
| dependency | [Fuk19](../audits/literature/Fuk19/readme.md#edition) | Strict volume comparison. |
| support | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Attribution of Kronecker's closed disk criterion for a monic integral polynomial with nonzero constant. The proof here uses all positive powers and is complete locally. |
| support | [C147 v227](Yin_C_G0147_v227.md#lattice) | Earlier use of strict volume. |
| review | [R3037](../audits/reviews/Yin_R_G3037_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3038](../audits/reviews/Yin_R_G3038_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sharp-order)
