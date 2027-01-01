---
author: Yin
---

# A uniform Mahler gap for each coordinate of two simultaneous cyclotomic products

<a id="origin"></a>
## Prescribing two integer values on the same pair

On 1 January 2027 UTC I proposed the [two cyclotomic products in S98](../strategies/Yin_S_G0098.md#mechanism) as a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I developed the elimination, the lower bound for the height multiplied by the smaller exponent and the restrictions on the two integer targets.
The coordinating agent contributed the argument for growing targets by comparing two conjugate values of a leading term and adjoining the two coordinates of smaller height first.
We give the combined argument here.
The two powers of either coordinate determine it uniquely, so both equations enter the degree estimate for the field of comparison.

<a id="statement"></a>
## The coordinate polynomials and the gap for individual factors

Use natural logarithms and the [Haar probability normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(X)=c\prod_j(X-\alpha_j)\), counting multiplicities, write
\[
 m(P)=\int_0^1\log|P(e^{2\pi i u})|\,du
     =\log|c|+\sum_j\log^+|\alpha_j|,
 \qquad \log^+v=\log\max(1,v)\quad(v\ge0).
\]
After removing the monomial at zero, [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope), including zeros on the circle.
For \(v>0\) put \(\log^-v=\log^+(1/v)\).
For a nonzero algebraic number \(w\) let \(p_w\) be its primitive integer minimal polynomial with positive leading coefficient and put
\[
 d_w=[\mathbb Q(w):\mathbb Q],\qquad m(w)=m(p_w)=d_w h(w),
\]
where \(h\) is the [absolute logarithmic Weil height of Smy08, arXiv v2, §§1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Let \(k,\ell\) be arbitrary nonnegative integers and \(A,B\) arbitrary nonzero rational integers.
Set
\[
 a=3^k,\qquad b=5^\ell,\qquad s=\min(a,b),\qquad
 D_j(z)=\sum_{i=-j}^j z^i,\qquad f=D_1,\qquad g=D_2 .
\]
Consider all \((x,y)\in(\mathbb C^\times)^2\) satisfying
\[
                 f(x^a)f(y^a)=A,\qquad g(x^b)g(y^b)=B.               \tag{1}
\]
Coincident coordinates and inverse pairs are allowed.

Put \(\theta(z)=z+z^{-1}\), \(C_0=2,\ C_1(W)=W\) and \(C_{j+1}=WC_j-C_{j-1}\) for \(j\ge1\).
Define
\[
 \begin{aligned}
 U&=1+C_a,\qquad V=1+C_b+C_{2b},\\
 R(T)&=\operatorname{Res}_W\big(U(T)U(W)-A,\ V(T)V(W)-B\big).
 \end{aligned}
\]
Then \(R\in\mathbb Z[T]\) has degree \(4ab\) and leading coefficient \(\epsilon\in\{1,-1\}\).
The polynomial
\[
                  P(X)=\epsilon X^{4ab}R(X+X^{-1})                     \tag{2}
\]
is monic integral and reciprocal of degree \(8ab\) with constant coefficient one.
Its set of zeros is precisely the set of possible first coordinates in (1), which is also the set of possible second coordinates.
In particular both coordinates are algebraic units.

There are absolute constants \(c_0,c_1>0\) such that every nontorsion coordinate \(w\) satisfies
\[
                 s h(w)\ge c_0,\qquad m(w)\ge c_1 .                    \tag{3}
\]
The second bound holds for every monic divisor of \(P\) over \(\mathbb Q\) of positive measure, including a single copy of any noncyclotomic irreducible factor.
The constants are independent of both powers and both targets.
The argument for the second bound uses [the asymmetric height estimate with its external verification assumptions](#sources).

<a id="elimination"></a>
## Separation in every characteristic

Induction gives \(C_j(\theta(z))=z^j+z^{-j}\) and \(C_j\) monic integral of degree \(j\) for \(j\ge1\).
Thus \(U(\theta(z))=f(z^a)\) and \(V(\theta(z))=g(z^b)\).
Every trace value \(w\) over an algebraically closed field lifts to a nonzero root of \(Z^2-wZ+1\).
The identities
\[
 z^a f(z^a)=1+z^a+z^{2a},\qquad
 z^{2b}g(z^b)=1+z^b+z^{2b}+z^{3b}+z^{4b}
\]
show that a zero of the first expression has order \(3^{k+1}\) outside characteristic three and order one in characteristic three.
Indeed \(z^a\) is then respectively a nontrivial cube root of unity or one, and in characteristic three the only root of unity of order dividing \(a\) is one.
The same reasoning gives order \(5^{\ell+1}\) outside characteristic five and order one in characteristic five for the second expression.
The orders differ in every characteristic, so \(U,V\) have no common zero even after reduction at any prime.

For a field \(L\) write \(L[W]_{<j}\) for the polynomials of degree less than \(j\), including zero.
The determinant defining \(R\), up to a fixed sign, is that of the map
\[
 \begin{aligned}
 L[W]_{<2b}\oplus L[W]_{<a}&\longrightarrow L[W]_{<a+2b},\\
 (H,J)&\longmapsto H\big(U(T)U(W)-A\big)+J\big(V(T)V(W)-B\big)
 \end{aligned}
\]
at a given value of \(T\).
In the monomial bases the first \(2b\) columns have degree at most \(a\) in \(T\) and the last \(a\) have degree at most \(2b\).
The coefficient of \(T^{4ab}\) is therefore the determinant for \((H,J)\mapsto HU+JV\) up to the same sign.
This latter map has zero kernel over every field since coprimality forces \(V\mid H\) and \(U\mid J\).
Its integer determinant is nonzero and divisible by no prime, proving the degree and leading coefficient assertions.

At any complex specialization of \(T\) the two polynomials in \(W\) are nonzero and at least one has its full degree, since \(A,B\ne0\) and \(U,V\) have no common zero.
If they are coprime, the first divides \(J\) and the second divides \(H\) in any kernel relation.
Full degree of the first gives \(J=0\), and full degree of the second gives \(H=0\).
Either vanishing forces the other since both polynomials are nonzero.
If they have a common factor of positive degree, divide each by that factor and take the two quotients in reverse order with opposite signs to get a nonzero kernel vector.
Consequently \(R(T)=0\) exactly when a common finite trace \(W\) exists.
Lifting both traces and using the symmetry of (1) proves the assertion about the zeros of (2).
The term of degree \(4ab\) in \(R\) gives the leading and constant coefficients of \(P\), and inversion gives reciprocity.
Thus each coordinate and its inverse satisfy a monic integer polynomial.

For any solution put \(K=\mathbb Q(x,y)\) and \(d=d_x\).
Given \(x\), the equations for \(y^a,y^b\) have degrees two and four respectively after clearing the negative powers.
Their right sides are defined since both products in (1) are nonzero.
As \(\gcd(a,b)=1\), integers \(u,v\) with \(au+bv=1\) give \(y=(y^a)^u(y^b)^v\).
In particular
\[
                 [K:\mathbb Q(x)]\le8,\qquad [K:\mathbb Q]\le8d .       \tag{4}
\]

<a id="bounds"></a>
## Comparing the two observations at one embedding

For a number field \(E\) write \(n_E=[E:\mathbb Q]\) and \(\mathbb E_E\) for the mean over its \(n_E\) embeddings into \(\mathbb C\), including both members of each complex pair.
We use the [local conventions of BGH21, arXiv:2108.09857v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).
The absolute values extend those on the rational numbers, with \(|p|_p=p^{-1}\), and the height sums \(\log^+|w|_v\) with weights \([E_v:\mathbb Q_{v_0}]/n_E\) for \(v\) over \(v_0\).
The product formula gives \(h(1/w)=h(w)\), and the local definitions give \(h(uv)\le h(u)+h(v)\) and \(h(w^j)=|j|h(w)\) for integers \(j\).
The height is independent of the containing field.
For \(L(z)=|\log|z||\) and a unit \(w\) we have \(\mathbb E_E L(\sigma w)=2h(w)\), since the finite contributions of \(w,1/w\) vanish.

Order the equations by increasing exponent, using \(f\) first if \(a=b=1\).
Write them as
\[
 F(x^s)F(y^s)=M,\qquad G(x^t)G(y^t)=N,\qquad
 F=D_r,\quad G=D_q,\quad \{r,q\}=\{1,2\},
\]
so \(t=\max(a,b)\).
Put \(Y=\log|M|\) and \(Y'=\log|N|\).
Both are nonnegative.

For \(j=1,2\), the sum of the moduli gives \(|D_j(z)|\le 5 e^{jL(z)}\).
If \(L(z)\ge\log 3\), use inversion to take \(|z|\ge3\).
After division by \(z^j\) the terms following the leading one have sum of moduli at most \(\sum_{i\ge1}3^{-i}=1/2\).
Consequently
\[
        jL(z)-O(1)\le\log^+|D_j(z)|\le jL(z)+O(1).                   \tag{5}
\]
All implied constants below are absolute.
For any algebraic unit \(w\) and integer \(n\ge1\), the value \(D_j(w^n)\) is an algebraic integer.
When it is nonzero, in any number field \(E\) containing \(w\) we obtain
\[
 \begin{aligned}
 h(D_j(w^n))&=\mathbb E_E\log^+|D_j((\sigma w)^n)|=2jn h(w)+O(1),\\
 \mathbb E_E\log^-|D_j((\sigma w)^n)|&\le h(D_j(w^n)).
 \end{aligned}                                                       \tag{6}
\]
The second line keeps the infinite places in the height of the reciprocal.

Apply (6) to the products and to \(F(y^s)=M/F(x^s)\).
Since \(h(M)=Y\) and \(h(N)=Y'\),
\[
 \begin{aligned}
  Y&\le 2rs(h(x)+h(y))+O(1),\\
  Y'&\le 2qt(h(x)+h(y))+O(1),\\
  2rs h(y)&\le Y+2rs h(x)+O(1).
 \end{aligned}                                                       \tag{7}
\]
The last bound also holds with \((r,s,Y)\) replaced by \((q,t,Y')\).
For each embedding \(\sigma\) of \(K\), write \(x_\sigma=\sigma x,\ y_\sigma=\sigma y\).
At that same embedding the first equation and the upper bound for \(|F|\) give
\[
       Y-\log|F(x_\sigma^s)|-\log5\le rs L(y_\sigma).
\]
Using (5) for \(G\) and \(Y'\ge0\), we have
\[
       qt L(y_\sigma)\le Y'+\log^-|G(x_\sigma^t)|+O(1).
\]
Substitute the second inequality into the first and then use the last two lines of (7).
Since \(rs/(qt)\le2\), this gives an absolute constant \(C\) such that
\[
 -\log|F(x_\sigma^s)|
 \le C+4rs h(x)+\frac{rs}{qt}\log^-|G(x_\sigma^t)|.                    \tag{8}
\]

<a id="scale"></a>
## The smaller exponent times the height

Suppose along a sequence with \(x\) nontorsion we have \(s h(x)\to0\).
Pass to a subsequence with \(F,G\) fixed.
We use [Bilu, Bil97, Theorem 1.1, pp. 465–467](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) in dimensions one and two.
A strict sequence of points of height tending to zero has orbit measures converging weakly to Haar probability on the unit polycircle.
Here strictness requires that each proper algebraic subgroup contain only finitely many terms.
Averages over \(K\) give the full orbit measures since each embedding of a subfield has the same number of extensions.
We use only the positive lower frequency of an open neighborhood of a point on the unit polycircle, obtained by a nonnegative continuous function supported there and positive at that point.

Fix a zero \(\xi\) of \(F\) on the unit circle.
First suppose \(t/s\) is bounded.
If both exponents stay bounded on a subsequence, pass to a further subsequence where they are constant.
The points \(x\) are strict in dimension one since they are nontorsion, and \(h(x)\to0\).
Choose a zero \(\zeta\) of \(F(z^s)\) on the unit circle.
By [separation of the two orders](#elimination), \(G(\zeta^t)\ne0\).
In a sufficiently small fixed neighborhood of \(\zeta\) the last term of (8) is bounded and the left side exceeds that bound plus \(C+1\).
This contradicts (8) at the embeddings in that neighborhood.

In the other case with bounded \(t/s\), pass to \(s,t\to\infty\).
The height of \((x^s,x^t)\) is at most \((s+t)h(x)\to0\).
If a fixed proper algebraic subgroup contained infinitely many of these points, a nonzero Laurent polynomial vanishing on that subgroup would vanish at all integer powers of each such point.
For each of those indices its substitution at \((Z^s,Z^t)\) would vanish identically, since \(x\) has infinite order.
Two different exponents \((i,j),(i',j')\) in its fixed support would then satisfy \((i-i')s+(j-j')t=0\).
Coprimality forces \(t\mid i-i'\) and \(s\mid j-j'\), impossible for large \(s,t\).
This proves strictness.
Take a neighborhood of \((\xi,1)\) on which the first coordinate gives \(-\log|F|>C+1\) away from the zero and the second gives \(|G|>1\).
The positive frequency in this neighborhood contradicts (8).

If \(t/s\) is unbounded, pass to a subsequence where \(t/s\to\infty\).
By (6) the mean of the last term of (8) is at most \(2rs h(x)+O(s/t)=o(1)\).
The proportion where that term exceeds one tends to zero.
The nontorsion points \(x^s\) have height tending to zero, so a fixed neighborhood of \(\xi\) with \(-\log|F|>C+2\) away from its zeros still occurs with positive lower frequency.
The observed values are nonzero and \(4rs h(x)\to0\), again contradicting (8).
This proves the first inequality of (3) for \(x\) and, by symmetry, for \(y\) whenever it is nontorsion.

<a id="dependent"></a>
## Dependence of the two coordinates

Fix \(x\) nontorsion.
We use the [conclusion of C345 v264 for towers](Yin_C_G0345_v264.md#statement), including its [closure argument](Yin_C_G0345_v264.md#permutations).
For a fixed bound on the degrees of the ordinary adjunctions there is a uniform positive lower bound for positive total logarithmic measures in towers also allowing arbitrary radical adjunctions.
If \(y\) is torsion, it is obtained by a radical adjunction to \(\mathbb Q\).
Then \(x^a\) has degree at most two over \(\mathbb Q(y)\) by the first equation in (1), and adjoining \(x\) is another radical step.
This gives the required bound in this case.

Suppose now that \(y\) is nontorsion and \(x^u y^v=1\) for integers \(u,v\) not both zero.
Both exponents are nonzero.
With \(\lambda=|u/v|\), every embedding gives \(L(y_\sigma)=\lambda L(x_\sigma)\), so \(h(y)=\lambda h(x)\).
Take an embedding maximizing \(L(x_\sigma)\) and denote the maximum by \(H\).
If \(sH<\log3\), then \(H\le (\log3)h(x)/c_0\) by the first part of (3).
If \(s\lambda H<\log3\), use \(s h(y)\ge c_0\) to obtain the same bound.
In the remaining case the leading terms in both factors at this embedding give
\[
 rs(1+\lambda)H-2\log2\le Y\le 2rs(1+\lambda)h(x)+O(1)
\]
by the calculation before (5) and the first line of (7).
Thus \(H\ll h(x)\) also in this case, since \(1/s\le h(x)/c_0\).

The unit \(x\) has degree \(d>1\) since the only rational algebraic units are \(1,-1\).
Its minimal polynomial is monic irreducible and noncyclotomic.
By [Dimitrov, Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../audits/literature/Smy08/Yin_U001.md#smy08-house) some conjugate has modulus at least \(2^{1/(4d)}\).
It follows that \(d h(x)\gg d H\ge(\log2)/4\).

<a id="targets"></a>
## Growth forced on both integer targets

The first bound in (3) ensures that each nontorsion coordinate has positive measure.
If the second assertion of (3) fails, symmetry and the preceding cases give a sequence of solutions with multiplicatively independent coordinates and
\[
                \mu=m(x)=d h(x)\longrightarrow0,\qquad \mu>0.
\]
We have \(d\to\infty\), since for \(\mu\le1\) the coefficient of degree \(d-j\) in \(p_x\) has absolute value at most \(e\binom dj\) by the root product.
This leaves only finitely many polynomials in bounded degree.

Apply [Amoroso and David, AD99, Theorem 1.6, pp. 145–148](../audits/literature/AD99/Yin_U001.md#ad99-u001) to the two independent coordinates.
The logarithmic exponent for their height product is \(2(3(3!)^2-2)=212\).
By (4) the joint degree \(n_K\) is at most \(8d\), so
\[
 h(x)h(y)\gg\frac{1}{n_K(\log(3n_K))^{212}},
 \qquad h(y)\gg\frac{1}{\mu(\log(3d))^{212}}.                         \tag{9}
\]
In particular \(h(x)/h(y)\ll\mu^2(\log(3d))^{212}/d\to0\).
The first bound in (3) gives \(s\ge c_0d/\mu\).
Consequently \(s h(y)\to\infty\), and (7) for both equations yields
\[
 \begin{aligned}
 Y&=(2r+o(1))s h(y),\qquad Y'=(2q+o(1))t h(y),\\
 \min(Y,Y')&\gg\frac{d}{\mu^2(\log(3d))^{212}}.                       \tag{10}
 \end{aligned}
\]
In particular every fixed power of \(1+\log d\) is \(o(Y)\).
For \(H_0=F(x^s)\) we have
\[
         h(H_0)\le 2rs h(x)+O(1)=o(Y),\qquad
         h(y)\ll Y/s=o(Y).                                         \tag{11}
\]

<a id="images"></a>
## Distinct conjugates near the same integer

For the uniform measure on the embeddings of \(K\), (6) and (11) give
\(\mathbb E_K|\log|\sigma H_0||\le2h(H_0)=o(Y)\).
Thus a proportion \(1-o(1)\) of the embeddings satisfy
\[
          |\log|\sigma H_0||\le Y/10,\qquad
          |F(y_\sigma^s)|\ge\exp(9Y/10).
\]
Since \(|F(y_\sigma^s)|\le 5\exp(rs L(y_\sigma))\), these embeddings have \(sL(y_\sigma)\ge4Y/(5r)\) eventually.
For each solution choose between \(y\) and \(y^{-1}\) once for all embeddings, keeping the orientation with at least half of this set on the expanding side.
This preserves the equations, the field, the heights and multiplicative independence.
Continue to denote the chosen unit by \(y\).
For all sufficiently late solutions a set \(\mathcal G\) of at least \(n_K/3\) embeddings has \(|y_\sigma^s|\ge\exp(4Y/(5r))\).

Set \(Z=H_0 y^{rs}\in K^\times\).
On \(\mathcal G\) we obtain
\[
      \frac{\sigma Z}{M}=
            \frac{(y_\sigma^s)^r}{F(y_\sigma^s)}
         =\left(1+\sum_{j=1}^{2r}(y_\sigma^s)^{-j}\right)^{-1}
         =1+O\big(\exp(-4Y/(5r))\big).                              \tag{12}
\]
The bound follows by summing the geometric tail, uniformly for \(r=1,2\).

The degrees of \(y^s\) over \(\mathbb Q\) tend to infinity.
Otherwise they stay bounded on a subsequence and \(x^s\) has degree at most \(2r\le4\) over \(\mathbb Q(y^s)\) by the equation with target \(M\).
The [tower bound of C345 v264](Yin_C_G0345_v264.md#statement) then applies to \(x\) after one more radical adjunction, contradicting \(\mu\to0\).
Writing \(w=y^s\), we have
\[
              (Z/M)\sum_{j=0}^{2r}w^j-w^{2r}=0 .
\]
This polynomial over \(\mathbb Q(Z)\) is nonzero since its constant term is \(Z/M\ne0\).
Thus \([\mathbb Q(y^s):\mathbb Q]\le2r[\mathbb Q(Z):\mathbb Q]\), and \(d_Z\to\infty\).

Each of the \(d_Z\) images of \(Z\) occurs for exactly \(n_K/d_Z\) embeddings of \(K\).
Of the \(n_K^2\) ordered pairs of embeddings exactly \(n_K^2/d_Z\) have equal images of \(Z\).
At least \(n_K^2/20\) pairs therefore belong to \(\mathcal G^2\) and have distinct images for all sufficiently late solutions.
Take a finite normal closure of \(K\) and let its Galois group act on ordered pairs by simultaneous composition.
Distinctness of the images is invariant under this action.
By averaging over the orbits of distinct images, some such orbit has at least a fraction \(1/20\) of its pairs in \(\mathcal G^2\).

Choose a representative \((\sigma_1,\sigma_2)\) in that orbit and put
\[
 \begin{gathered}
 x_i=\sigma_i x,\qquad y_i=\sigma_i y,\qquad Z_i=\sigma_i Z\quad(i=1,2),\\
 E=\mathbb Q(x_1,x_2,y_1,y_2),\qquad z=Z_1/Z_2\in E\setminus\{0,1\}.
 \end{gathered}
\]
Every embedding of \(E\) extends to an automorphism of the normal closure by [finite Galois theory, Mil22, 2022 edition, pp. 42–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
In fact one can extend successively to each further generator by choosing an image among the roots of its transported minimal polynomial, and normality keeps the resulting image in the closure.
The map \(\tau\mapsto(\tau\sigma_1,\tau\sigma_2)\) from embeddings of \(E\) onto the orbit is injective because the four generators of \(E\) are the images of the two generators of \(K\).
The uniform orbit average therefore equals the uniform embedding average over \(E\).
On the indicated fraction of this orbit both estimates (12) hold with the same \(M\), so \(|1-\tau z|\ll\exp(-4Y/(5r))\).
In particular
\[
                         \mathbb E_E\log^-|1-\tau z|\gg Y.            \tag{13}
\]

<a id="field"></a>
## The finite primes and the discriminant of the field of the pair

For a number field \(L\) put
\[
 \delta_L=\frac{\log|\operatorname{disc}L|}{n_L},\qquad
 \rho_L(v)=\frac{1}{n_L}\sum_{\operatorname{ord}_{\mathfrak p}v\ne0}
                           \log\mathrm N\mathfrak p
                  \quad(v\in L^\times),
\]
using integer valuations and absolute ideal norms at finite primes.
By (10) and (11),
\[
                  h(z)\le2 h(H_0)+2rs h(y)\ll Y .
\]
Indeed \(z=F(x_1^s)y_1^{rs}/(F(x_2^s)y_2^{rs})\), and conjugation preserves the absolute height.
The two powers \(y_i^{rs}\) are units, so a prime contributing to \(\rho_E(z)\) divides at least one of the algebraic integers \(F(x_i^s)\).
For a nonzero algebraic integer \(u\in E\) the normalized sum over its prime divisors is at most \(n_E^{-1}\log|\mathrm N_{E/\mathbb Q}u|\le h(u)\).
Counting the union by the two individual sums gives
\[
                          \rho_E(z)\le2h(H_0)=o(Y).                   \tag{14}
\]

Use [C944 v5, (5)](Yin_C_G0944_v5.md#discriminants) in the [power basis form of C1028 v20, (8)](Yin_C_G1028_v20.md#input).
If \(L'=L(\xi)\) with relative degree \(m\) and \(\xi\ne0\), then
\[
             \delta_{L'}\le\delta_L+\log m+2(m-1)h(\xi).
\]
Indeed the local maximum for \(1,\xi,\ldots,\xi^{m-1}\) is \(\max(1,|\xi|_v)^{m-1}\), giving projective height \((m-1)h(\xi)\).
The relative basis estimate is used at the [scope of R2358](../audits/reviews/Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4).

Adjoin \(x_1,x_2\) successively to \(\mathbb Q\), each with relative degree at most \(d\).
Then adjoin \(y_1,y_2\) successively.
Each of these last two degrees is at most eight by (4), since the respective \(x_i\) is already present and enlarging the base can only decrease the degree.
As \(\delta_{\mathbb Q}=0\), this gives
\[
 \begin{aligned}
 n_E&\le64d^2,\\
 \delta_E&\le 2\log d+2\log8+4(d-1)h(x)+28h(y)
            \ll 1+\log d+\mu+h(y)=o(Y).
 \end{aligned}                                                       \tag{15}
\]
In particular the coefficient multiplying \(h(y)\) is absolute.

<a id="excess"></a>
## The upper bound for the mean distance term

Use [Nguyen-Dang, ND26, Hexagon 2612.05226v1, Theorem 2.1, p. 6](../audits/literature/ND26/Yin_U001.md#nd26-u001) in the [form of C1028 v20, (8)](Yin_C_G1028_v20.md#input).
For every integer \(R_0\ge4\), with \(a_*=32^{18}\) from p. 10 and an absolute implied constant, it gives
\[
 \mathbb E_E\log^-|1-\tau z|
 \ll \frac{h(z)}{R_0}+R_0^3\rho_E(z)
       +R_0^{a_*}\big((1+\log n_E)^{a_*}+\delta_E\big).              \tag{16}
\]
Here \(z\) is nonzero and differs from one by the choice of orbit.
The quantity bounded in ND26 is the excess
\[
 h(z-1)-\frac1{n_E}\sum_{\operatorname{ord}_{\mathfrak p}(z-1)>0}
                         \log\mathrm N\mathfrak p .
\]
Writing the height as \(h(1/(z-1))\) shows that the excess equals the left side of (16) plus
\[
 \frac1{n_E}\sum_{\mathfrak p}
    \max(0,\operatorname{ord}_{\mathfrak p}(z-1)-1)\log\mathrm N\mathfrak p ,
\]
as in [C1028 v7, (2)](Yin_C_G1028_v7.md#excess).
This proves the required direction of (16).

Fix \(R_0\) first.
By (10) and (15), \((1+\log n_E)^{a_*}=o(Y)\) even for this fixed large exponent.
By (14) and (15) the remaining terms after the first on the right of (16) are \(o(Y)\) for each fixed \(R_0\).
Dividing by \(Y\) and taking the upper limit along the sequence gives
\[
          \limsup\frac{\mathbb E_E\log^-|1-\tau z|}{Y}\le C'/R_0
\]
with \(C'\) independent of \(R_0\).
Letting \(R_0\to\infty\) contradicts (13).
This excludes a sequence of positive coordinate measures tending to zero and proves (3).
Every monic rational divisor of \(P\) is integral by monicity and integrality of its roots.
If it has positive measure, at least one of its irreducible factors has positive measure by additivity and nonnegativity, so (3) gives the asserted bound.

<a id="sources"></a>
## External inputs and scope of the conclusion

We use Bil97, Dim19 and AD99 at the statement and applicability scope of the linked source inspections.
Their original proofs have not been audited here.
For (16) we retain [the external qualifications of C1028 v7](Yin_C_G1028_v7.md#sources).
The [inspection of ND26, §2, pp. 5–10](../audits/literature/ND26/Yin_U001.md#conclusion) uses the [covering estimate proved there](../audits/literature/ND26/Yin_U001.md#approximation) independently of the sharper attribution on p. 7.
The [two Witt steps on pp. 8–9](../audits/literature/ND26/Yin_U001.md#witt) use the [range specialization](../audits/literature/Ser26/Yin_U001.md#parameters) and the [transcription of the vanishing chain](../audits/literature/Ser26/Yin_U001.md#chain) at [Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`](../audits/literature/Ser26/readme.md#edition).
The declarations are `WittVanishing.inVanishingRange_of_pow_mul_le` in `Range.lean`, lines 324–327, and `WittVanishing.Atlas.exists_vanishingChain` in `Main.lean`, lines 166–169.
The [verification record](../audits/literature/Ser26/Yin_U001.md#verification), [R2334](../audits/reviews/Yin_R_G2334_v1.md#evidence-for-the-external-theorems) and [R2337](../audits/reviews/Yin_R_G2337_v1.md#uniformity-and-evidence-limits) rely on the reported build, the fidelity of the export, its correspondence to that release and the trusted foundations of the external checks.
Both declarations are intermediate theorems outside the direct challenge targets.
The [J218 traversal](../computations/programs/Yin_J_G0218/readme.md#results) traces references without type checking.
We have not repeated the build or the kernel checks or independently proved the underlying vanishing theorem.

The conclusion concerns every individual nontorsion coordinate of (1) with arbitrary nonzero integer targets.
An application to the [unrestricted positive gap](../tasks/Yin_T_G0002_v1.md#contract) would still need a reason that failure of that gap supplies a sequence of solutions of (1) with positive coordinate measures tending to zero.
No such implication is established here.

## Assessment history

### Decision uniform-gap-at-both-coordinates

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:50 |
| status | proved |
| reason | I accept (1) through (3) and their implications for each positive-measure factor after R3377 and R3378 at the indicated evidence levels. The distinct orders exclude a common zero over every residue field, making the eliminant monic up to sign. The lower bound involving the smaller exponent uses only open sets under equidistribution and a separate estimate for widely different exponents. For independent coordinates the product height bound forces both targets large. The comparison of two conjugate values then uses a field obtained by adjoining both small coordinates before the two extensions of bounded relative degree. The second bound retains the specified verification assumptions on both Witt steps. No representation of arbitrary shrinking records by this system follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1034 v1](#statement) | Algebraic units from two simultaneous cyclotomic products and positive uniform lower bounds for the smaller exponent times height and for the total measure of each nontorsion coordinate. |
| argument | [Trace elimination](#elimination) | Integrality and exact degree. |
| argument | [Height comparison](#bounds) | Two observations on one embedding. |
| argument | [Smaller exponent](#scale) | Strict small points and separated zeros. |
| argument | [Dependent coordinates](#dependent) | Towers or a bound on the largest radius. |
| argument | [Large targets](#targets) | Independent coordinates and field degree. |
| argument | [Two images](#images) | Exponential approximation on a pair orbit. |
| argument | [Comparison field](#field) | Finite support and relative discriminant. |
| argument | [Asymmetric estimate](#excess) | Upper bound for the mean negative logarithm. |
| argument | [Evidence](#sources) | External verification assumptions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitive action. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#discriminants) | Relative field estimate. |
| dependency | [C1028 v20](Yin_C_G1028_v20.md#input) | Asymmetric inequality and field term. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#nd26-u001) | Asymmetric estimate. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#sources) | Verification assumptions of the height estimate. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#witt) | Two steps used in the proof. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | Scope of reported checks. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Orbit distribution at statement level. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#statement) | Uniform gap for bounded degree towers with radicals. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#permutations) | Group closure argument. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | House lower bound at the inspected scope. |
| dependency | [AD99](../audits/literature/AD99/Yin_U001.md#ad99-u001) | Multiplicative height bound. |
| dependency | [C1028 v7](Yin_C_G1028_v7.md#excess) | Infinite part of the excess. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#conclusion) | Upper bound at the indicated scope. |
| dependency | [ND26](../audits/literature/ND26/Yin_U001.md#approximation) | Covering estimate. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#parameters) | Vanishing range. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#chain) | Vanishing chain. |
| dependency | [../audits/literature/Ser26/readme.md](../audits/literature/Ser26/readme.md#edition) | Formalization edition. |
| support | [R2358](../audits/reviews/Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | Earlier field comparison. |
| support | [R2334](../audits/reviews/Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | Formalization evidence. |
| support | [R2337](../audits/reviews/Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | Uniformity and limits. |
| support | [../computations/programs/Yin_J_G0218/readme.md](../computations/programs/Yin_J_G0218/readme.md#results) | Reference tracing only. |
| review | [R3377](../audits/reviews/Yin_R_G3377_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3378](../audits/reviews/Yin_R_G3378_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-gap-at-both-coordinates)
