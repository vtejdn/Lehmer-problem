---
author: Yin
---

# Cancellation of pair products in a bordered tensor square of a companion matrix

<a id="origin"></a>
## Can the three determinants retain only powers of the original roots?

On 30 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the argument as a proof delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing a three-term determinant identity on the tensor square of a power action for the [single-record question in S68](../strategies/Yin_S_G0068.md#surviving-factors).
The [four-row calculation in C994 v1](Yin_C_G0994_v1.md#statement) detects unequal contents after common division.
Here a choice of two rows and two columns gives three integral polynomials with first nonzero coefficient one.
The double occurrence of a product of two different roots permits its cancellation, while the simple occurrence of a square leaves a zero in one entry.
The other zeros of the reduced entries determine whether this gives the needed upper bound.

<a id="statement"></a>
## The three polynomials and the restriction on the phase

Use natural logarithms and the [total Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) in the convention
\[
 m\left(b\prod_j(X-\beta_j)\right)=\log|b|+\sum_j\log^+|\beta_j|,
 \qquad \log^+t=\log\max(1,t),\qquad b\ne0 .
\]
Count roots with multiplicity.
Take a monic irreducible reciprocal \(P\in\mathbb Z[X]\) of even degree \(d\) with constant term one and \(0<\mu=m(P)\).
Write
\[
 P(X)=\prod_{a\in R}(1-aX)=1+pX^q+\cdots+X^d,\qquad
 q=\min\{j>0:[X^j]P\ne0\},\qquad p=[X^q]P .
\]
The root set \(R\) is invariant under inversion and contains no root of unity by irreducibility and positive measure.
Assume \(2q<d\), every positive power of each root has degree \(d\), and the following two conditions hold.

* For \(a,b\in R\) with \(ab\ne1\), the product \(ab\) determines the unordered pair with repetitions \(\{a,b\}\).
* For the chosen root of unity \(s\), put \(K=\mathbb Q(s)\) and \(c=p+s\).
  Require \(a^q\ne-c\) for each \(a\in R\).

These hypotheses hold eventually on every shrinking sequence of strict records, uniformly in \(s\), as shown [below](#records).
Only the full original orbit enters the matrix.

Let \(A\) be multiplication by \(Y\) on \(\mathbb Z[Y]/(P(Y))\) in the power basis and put
\[
 M=I-X(A\otimes A),\qquad D=\det M,\qquad
 F_2(X)=\prod_{a\in R}(1-a^2X).
\]
Define
\[
 \begin{aligned}
 \sum_{j\ge0}f_jX^j&=\frac{1+cX^q}{P(X)},&
 S&=\sum_{j\ge0} f_j^2 X^j,& T&=\sum_{j\ge0} f_j f_{j+q} X^j,\\
 L&=DS,& N&=DT,&
 G&=\gcd_{K[X]}(L,N),\qquad G(0)=1 .
 \end{aligned}                                                       \tag{1}
\]
Then \(L,N\in\mathcal O_K[X]\).
With
\[
 V=L/G,\qquad W=N/(sG),\qquad
 B_0=V^2,\quad B_1=X^q W^2,\quad B_2=V^2-s^2 X^q W^2,                \tag{2}
\]
the three \(B_i\) are pairwise coprime, pairwise nonproportional and normalized over \(K\).
Here [normalization](Yin_C_G0978_v8.md#statement) means algebraic integer coefficients and first nonzero coefficient one in increasing degree.
They satisfy \(B_0=s^2 B_1+B_2\).
Every factor \(1-abX\) for \(a\ne b,\ ab\ne1\) disappears from all three entries after division.
We have
\[
                 F_2\mid B_2,\qquad \gcd(F_2,B_0B_1)=1,\qquad
                 m(F_2)=2\mu .                                      \tag{3}
\]

Write \(\mathbb E_\sigma\) for the uniform mean over embeddings of \(K\) into \(\mathbb C\), including both members of a complex pair.
Let \(\mathcal M=\mathbb E_\sigma\sum_{i=0}^2 m(B_i^\sigma)\).
For \(c\ne0\) put \(e=1-pc\) and \(\gamma=e/(sc)\).
Then \(e\ne0\), and for the absolute logarithmic Weil height \(h\) we have
\[
 \deg W=\deg V-q,\qquad
 \frac{\operatorname{lc}B_1}{\operatorname{lc}B_0}=\gamma^2,\qquad
 \mathcal M\ge 2h(\gamma).                                           \tag{4}
\]
With \(c\ne0\), the following list gives exactly the cases in which \(\gamma\) is a root of unity.

* If \(|p|=1\), then \(s/p\) must be a primitive third root of unity.
* If \(|p|=2\), then \(s=-\operatorname{sgn}p\).
* If \(|p|\ge3\), there is no such phase.

In every other case with \(c\ne0\) one has \(\mathcal M\ge2/17\).
The separate case \(c=0\) occurs for \(|p|=1,\ s=-p\).
Then \(V,W\) are monic reciprocal integer polynomials with constant term one and \(\deg W=\deg V-q\).
For the [ordinary trace construction](#traces) on shrinking records the sum \(M_t\) for the three reduced primitive integer representatives satisfies
\[
             M_t\ge\tfrac12\log(1/\mu)-O(\log\log(3/\mu)).
\]
The [quartic example](#quartic) tests the residual factors in (2) when \(c=0\).

<a id="records"></a>
## Why the hypotheses hold for shrinking records

A strict record attains the least positive logarithmic measure among all nonzero integer polynomials through its degree, strictly below the minimum through the preceding degree.
If the uniform gap fails, [C933 v35, (9) and the record reduction](Yin_C_G0933_v35.md#records) give monic strict records with \(\mu\to0^+\) and \(d\to\infty\), eventually irreducible reciprocal units with the asserted degrees of powers.
By reciprocity the first nonzero coefficient at positive degree \(q\) also occurs at depth \(q\) below the leading coefficient.
Thus [C345 v958, (2)](Yin_C_G0345_v958.md#statement) gives
\[
                q/d\le q|p|/d\ll\sqrt\mu\log^2(2/\mu)=o(1).          \tag{5}
\]

Use [C995 v1 on the supported permutations](Yin_C_G0995_v1.md#actions) with base \(\mathbb Q(\mu_\infty)\) and relative degree bound one.
Each root has at least the block size \(b\to\infty\) distinct images over this field.
The degree condition gives \(\mathbb Q(a^q)=\mathbb Q(a)\), so \(a^q\) cannot equal \(-c\) in that field.
For the product condition use the [relations in C995 v1](Yin_C_G0995_v1.md#classes) among the classes of the roots modulo torsion.
Choose one representative per inverse pair as there.
In the inversion case the classes of the representatives are independent.
In the oriented case every relation has constant coefficients on each block of \(b\) representatives.
An equality of two pair products uses at most four positions, so for \(b>4\) its signed coefficients must vanish in both cases.
A nonzero formal sum of two signed coordinate vectors determines those two signed vectors with repetitions.
The zero sum corresponds to inverse partners.
This proves the product condition.
For any input as in the statement, distinct roots have nontorsion quotient since equality of two powers with the same positive exponent would lower the degree of that power.

<a id="matrix"></a>
## Two added rows and columns

Let \(v\) be the class of \(1\) in the power basis and define the row \(\ell\) by \(\ell(A^jv)=f_j\) for \(0\le j<d\).
The coefficients \(f_j\) are integral over \(\mathbb Z\) and belong to \(K\) by the power series division in (1).
The matrix \(A\) has characteristic polynomial \(P\), since the cyclic vector \(v\) has annihilator generated by the monic polynomial \(P\) of degree \(d\).
Its determinant is one, so \(A^{-1}\) is integral.
Use \(f_j=\ell(A^jv)\) also for negative \(j\).
For \(j\ge d\) the same equality follows by induction from \(P(A)=0\), reciprocity and the coefficient recurrence of (1).

The simple roots give a partial fraction expansion
\[
 \frac{1+cX^q}{P(X)}=\sum_{a\in R}\frac{w_a}{1-aX},\qquad
 w_a=\frac{1+c a^{-q}}{\prod_{b\in R,\ b\ne a}(1-b/a)}\ne0 .
\]
Consequently \(f_j=\sum_a w_a a^j\) for every integer \(j\), by the invertible recurrence.
Expansion at infinity and reciprocity give
\[
 -\sum_{j\ge1} f_{-j} Z^j
          =Z^{d-q}\frac{c+Z^q}{P(Z)} .                               \tag{6}
\]
In particular \(f_{-1}=\cdots=f_{-q}=0\) because \(d-q>q\).
At the other end \(f_0=1,\ f_q=s\) and \(f_j=0\) for \(0<j<q\).

Take the two rows of \(U\) and the two columns of \(J\) to be
\[
 \ell\otimes\ell,\quad (\ell A^{-q})\otimes\ell,\qquad
 v\otimes v,\quad (A^qv)\otimes v,
\]
respectively.
Summing the matrix geometric series gives
\[
 U M^{-1}J=
 \begin{pmatrix}S&T\\ X^qT&S\end{pmatrix}.
\]
Indeed the lower left entry is \(\sum_{j\ge0} f_{j-q} f_j X^j\), whose first \(q\) coefficients vanish by (6).
Multiplication by \(D\) replaces \(M^{-1}\) by its adjugate, proving the integrality of \(L,N\).

For the matrix with block rows \((M,-J)\) and \((U,0)\), subtract \(UM^{-1}\) times the first block row from the second over \(K(X)\).
The determinant is \(D\det(UM^{-1}J)\).
Retaining just one added row and column gives \(D\) times the corresponding entry of the compression.
Thus the three products in the determinant identity are
\[
 L^2,\quad X^q N^2,\quad
 D\det\begin{pmatrix}M&-J\\ U&0\end{pmatrix}=L^2-X^qN^2 .
\]
This is the two-border instance of the [Desnanot–Jacobi identity used in C933 v65](Yin_C_G0933_v65.md#condensation), with the signs fixed here by the elimination.

Since \(L(0)=1,\ N(0)=s\), the common divisor of the three products with constant one is exactly \(G^2\).
Apply the [normalized common division of C978 v8](Yin_C_G0978_v8.md#scope) to \(L,N/s\).
In detail the reciprocal of each nonzero root of these constant-one integral polynomials is an algebraic integer.
Every subproduct of the corresponding constant-one linear factors is integral, and the common divisor and quotients lie in \(K[X]\) by uniqueness.
This gives \(V(0)=W(0)=1\) and the asserted normalization of (2).
The pair \(V,W\) is coprime, and \(X\nmid V\), so the relation proves pairwise coprimality.
The different orders of \(B_0,B_1\) and the two nonzero scalars in their combination give three distinct lines.
For \(s=\pm1\) every entry is a primitive integer polynomial.

<a id="poles"></a>
## Which products of roots disappear?

Diagonalizing \(A\) over a splitting field gives the identities
\[
 D=\prod_{a,b\in R}(1-abX),\qquad
 S=\sum_{a,b\in R}\frac{w_aw_b}{1-abX},\qquad
 T=\sum_{a,b\in R}\frac{a^q w_aw_b}{1-abX}.                           \tag{7}
\]
All three expressions use ordered pairs.
For each product \(\lambda\), write \(m_\lambda\) for its multiplicity in \(D\) and use the local parameter \(z=1-\lambda X\).
Let \(u=zS,\ v_1=zT\) in this parameter.
Both are regular at zero and their constant coefficients are the sums of the corresponding numerators in (7) over \(ab=\lambda\).
Write \(\operatorname{ord}\) for order at \(z=0\) and
\[
 k=\min(\operatorname{ord}u,\operatorname{ord}v_1),\qquad
 H_\lambda=u^2-\lambda^{-q}(1-z)^q v_1^2 .
\]
Then the order of \(G\) is \(m_\lambda-1+k\), and the orders of the three reduced entries are exactly
\[
 2(\operatorname{ord}u-k),\qquad 2(\operatorname{ord}v_1-k),\qquad
                         \operatorname{ord}H_\lambda-2k .             \tag{8}
\]
Indeed \(D/z^{m_\lambda}\) and \(X\) are units at this point, and the same common square has been divided from each product.

For \(a\ne b,\ ab\ne1\) the only pairs giving \(\lambda=ab\) are \((a,b),(b,a)\).
Here \(m_\lambda=2\), and
\[
 u(0)=2w_aw_b,\qquad v_1(0)=(a^q+b^q)w_aw_b,\qquad
 H_\lambda(0)=-\frac{(a^q-b^q)^2}{(ab)^q}w_a^2w_b^2 .
\]
All three values are nonzero since \(a/b\) is nontorsion.
Thus \(G\) has order one and all three unreduced products have order two.
Equivalently the value of \(X^qT^2/S^2\) there is
\[
                      \frac{(a^q+b^q)^2}{4(ab)^q}\notin\{0,1\}.
\]

For \(\lambda=a^2\) the sole pair is \((a,a)\) and \(m_\lambda=1\).
We have \(u(0)=w_a^2,\ v_1(0)=a^qw_a^2\), so \(G\) has order zero and \(H_\lambda(0)=0\).
The third entry retains at least one copy of this factor.
Its order is one precisely when
\[
              q w_a^4+2w_a^2\big(u'(0)-a^{-q}v_1'(0)\big)\ne0,
\]
by differentiation in \(z\).
The squares are distinct by the degree condition, and \(F_2=\det(I-XA^2)\) has integral coefficients.
Pairing the roots by inversion in its product gives \(m(F_2)=2\mu\), proving (3).

At \(\lambda=1\) there are \(d\) inverse pairs counted in order.
The two constant coefficients are \(\sum_a w_aw_{a^{-1}}\) and \(\sum_a a^q w_aw_{a^{-1}}\).
Thus at least \(d-1\) copies of \(1-X\) divide \(G\).
If either sum is nonzero then \(k=0\).
In all cases (8) applies, with the coefficient pair at each \(j\ge1\) in \(u,v_1\) given by
\[
    \sum_{ab\ne1} w_aw_b(1,a^q)
                    \frac{(-ab)^{j-1}}{(1-ab)^j}.
\]
This follows by expanding the remaining summands of (7) at \(X=1-z\).
Any residual factor at this point has measure zero.
At points outside the zeros of \(D\), the common division removes precisely the common zeros of \(S,T\) with the smaller multiplicity.

<a id="ends"></a>
## The leading coefficients after division

Equation (7) gives at infinity
\[
 S(1/Z)=-\sum_{j\ge1} f_{-j}^2 Z^j,\qquad
 T(1/Z)=-\sum_{j\ge1} f_{-j} f_{q-j} Z^j .                            \tag{9}
\]
The determinant \(D\) is monic reciprocal of degree \(d^2\), since the list of pair products is invariant under inversion, \(d\) is even and \(\prod_a a=1\).

First suppose \(c\ne0\).
By (6) the first nonzero term at a negative index is \(f_{-(d-q)}=-c\), and \(f_{-d}=-(1-pc)=-e\).
If \(e=0\), the rational number \(c=1/p\) is an algebraic integer, hence an integer.
This forces \(p=\pm1\), and then \(s=1/p-p=0\), impossible.
For \(d-q\le j<d\) we have \(0<j-q<d-q\), so the second product in (9) vanishes there.
Consequently
\[
 \begin{aligned}
 S(1/Z)&=-c^2Z^{d-q}+O(Z^{d-q+1}),\\
 T(1/Z)&=-ceZ^d+O(Z^{d+1}).
 \end{aligned}
\]
This gives \(\deg L=d^2-d+q,\ \deg N=d^2-d\) and leading coefficients \(-c^2,-ce\), respectively.
The same divisor \(G\) is removed in (2), and the additional scalar in \(W\) is \(1/s\).
It follows that \(\deg W=\deg V-q\) and \(\operatorname{lc}W/\operatorname{lc}V=\gamma\).
In particular \(\deg B_1=2\deg V-q\) and \(B_2\) has the degree and leading coefficient of \(B_0\).

Use the [absolute height convention of BGH21, arXiv v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), with all local degrees divided by the degree of the field and the usual absolute values on \(\mathbb Q\).
For a nonzero algebraic integer \(x\in K\) we have \(h(x)=\mathbb E_\sigma\log^+|\sigma x|\).
The root formula bounds the logarithm of the modulus of the leading coefficient by the measure at that embedding.
After removing the initial monomial the constant term is one, so bounding the product of the root moduli by the product of their maxima with one also gives nonnegativity.
The product formula gives \(h(x^{-1})=h(x)\), so subadditivity for products gives
\[
 2h(\gamma)=h(\operatorname{lc}B_1/\operatorname{lc}B_0)
       \le h(\operatorname{lc}B_1)+h(\operatorname{lc}B_0)
       \le\mathcal M .
\]
This proves (4) including the possible denominators in \(\gamma\).

<a id="phases"></a>
## The roots of unity that pass the leading coefficient test

For \(c\ne0\), the identity
\[
 |1-pc|^2-|c|^2
       =(p^2-2)(|c|^2-1)
       =p(p^2-2)(p+s+s^{-1})                                         \tag{10}
\]
follows by substituting \(c=p+s\).
Since \(p\) is a nonzero integer, \(|\gamma|=1\) is equivalent to \(|p+s|=1\).
In this case \(1/c=\bar c=p+s^{-1}\), giving \(\gamma=s^{-2}\).
Thus this modulus test is also sufficient for torsion.

For \(|p|=1\), write \(t=s/p\).
Then \(|1+t|=1\) is equivalent to \(t^2+t+1=0\).
For \(|p|=2\), equality in \(|p+s|\ge |p|-1\) forces \(s=-\operatorname{sgn}p\), which works.
For \(|p|\ge3\), the same inequality gives \(|p+s|\ge2\).

For completeness the failure of the test has a uniform cost even when the order of \(s\) grows.
If \(|p|\ge3\), then \(|\sigma\gamma|\ge |p|-1/(|p|-1)\ge5/2\) at every embedding.
If \(|p|\in\{1,2\}\) and the test fails, \(x=p+s+s^{-1}\) is a nonzero algebraic integer.
Its norm gives \(\mathbb E_\sigma|\sigma x|\ge1\) by the arithmetic and geometric mean inequality.
At each embedding use \(|\log t|\ge |t^2-1|/(t^2+1)\) for \(t>0\), which follows from \(|\tanh y|\le |y|\).
Applying (10) gives
\[
 \big|\log|\sigma\gamma|\big|
 \ \ge\ \frac{|p(p^2-2)|\,|\sigma x|}
                {|1-p\,\sigma c|^2+|\sigma c|^2}
 \ \ge\ \frac{2}{17}|\sigma x| .
\]
Indeed the denominator is at most \(1+4=5\) for \(|p|=1\) and at most \(25+9=34\) for \(|p|=2\), with numerator multipliers one and four.
The archimedean mean of the absolute logarithm is at most \(h(\gamma)+h(\gamma^{-1})=2h(\gamma)\).
This proves the stated uniform bound.

<a id="reverse"></a>
## Reversal when the numerator is one

The case \(c=0\) is equivalent to \(s=-p,\ |p|=1\).
Here \(K=\mathbb Q\), and (6) gives \(f_{-j}=0\) for \(1\le j<d\) and \(f_{-d-i}=-f_i\) for \(i\ge0\).
In (9) the first sum therefore starts at \(j=d\), and the second starts at \(j=d+q\) since \(f_{q-j}=0\) for \(d\le j<d+q\).
Substitution gives
\[
 S(1/Z)=-Z^d S(Z),\qquad T(1/Z)=-Z^{d+q}T(Z).
\]
In particular the first terms at infinity have coefficients \(-1,-s\), respectively.
For the reversal \(J^*(X)=X^{\deg J}J(1/X)\) of a polynomial \(J\) with nonzero constant term this gives
\[
 \begin{array}{c|ccc}
       &\deg &\operatorname{lc}&\text{reversal}\\ \hline
 L&d^2-d&-1&-L\\
 N&d^2-d-q&-s&-N .
 \end{array}
\]
The common roots with minimum multiplicities are invariant under inversion, so \(G^*=\epsilon G\) for some \(\epsilon=\pm1\) by applying reversal twice.
Then \(V^*=-\epsilon V,\ W^*=-\epsilon W\).
If \(\epsilon=1\) both quotients vanish at one, contradicting coprimality.
Hence \(G^*=-G\) with \(\operatorname{lc}G=-1\), and \(V,W\) are reciprocal with both ends one.
Their degrees differ by \(q\), so \(X^{2\deg V} B_i(1/X)=B_i(X)\) for all three entries.
For \(B_1\) this uses reversal in degree \(2\deg V\), since its initial order is \(q\) and its actual degree is \(2\deg V-q\).
Here \(\operatorname{lc}B_1/\operatorname{lc}B_0=1\) even though \(\gamma\) is undefined.

<a id="quartic"></a>
## A quartic with one further factor outside the proposed class

Take the [quartic of C995 v2](Yin_C_G0995_v2.md#boundary),
\[
             P=1-X-X^2-X^3+X^4,\qquad q=1,\quad p=-1,\quad s=1 .
\]
Here \(c=0\).
The traces \(u=a+a^{-1}\) and \(v=b+b^{-1}\) solve \(Y^2-Y-3=0\), with \(u>2\) and \(-2<v<2\).
The discriminant \(u^2-4\) has negative image at the other real place of \(\mathbb Q(u)\), so adjoining \(a>1\) gives degree four.
Thus \(P\) is irreducible, and \(b\) has modulus one and infinite order.
A torsion product \(a^i b^j\) with \(i,j\in\mathbb Z\) forces \(i=0\) by the modulus and then \(j=0\).
This gives the product and power conditions directly.

Set \(J_1=ab+(ab)^{-1}\) and \(J_2=a/b+b/a\).
Then \(J_1+J_2=uv=-3\) and \(J_1J_2=u^2+v^2-4=3\).
The four mixed products and the four squares give the polynomials
\[
 \begin{aligned}
 Q&=(1-J_1X+X^2)(1-J_2X+X^2)=1+3X+5X^2+3X^3+X^4,\\
 F_2&=1-3X+X^2-3X^3+X^4,\qquad F_2(Y^2)=P(Y)P(-Y).
 \end{aligned}
\]
Counting the ordered occurrences in (7) gives \(D=(1-X)^4F_2Q^2\).
The polynomial
\[
 H=(1-X)F_2Q=1-X-3X^2-9X^3+X^4-X^5+9X^6+3X^7+X^8-X^9
\]
clears every simple fraction in (7), so \(HS,HT\) have degree at most eight.

Multiplying by \(P\) gives
\[
 P(X)(1+X+2X^2+4X^3+6X^4+11X^5+19X^6+32X^7+56X^8+96X^9)
                         \equiv1\pmod{X^{10}} .
\]
Thus direct multiplication of the squares and adjacent products gives, modulo \(X^9\),
\[
 \begin{aligned}
 HS&\equiv H(1+X+4X^2+16X^3+36X^4+121X^5+361X^6+1024X^7+3136X^8)\\
   &\equiv 1+X^5,\\
 HT&\equiv H(1+2X+8X^2+24X^3+66X^4+209X^5+608X^6+1792X^7+5376X^8)\\
   &\equiv 1+X+3X^2+X^3+X^4 .
 \end{aligned}
\]
The degree bounds turn the final remainders into exact identities.
On putting \(y=X+X^{-1}\) we get \(X^{-2}HT=y^2+y+1\), which is positive for real \(y\).
Thus \(HT\) has no zero on the unit circle.
All zeros of \(HS=1+X^5\) lie on that circle, so the two polynomials are coprime.
This proves
\[
 G=D/H=(1-X)^3Q,\qquad V=1+X^5,\qquad W=1+X+3X^2+X^3+X^4 .
\]
A final multiplication gives
\[
 \begin{aligned}
 V^2-XW^2
 &=1-X-2X^2-7X^3-8X^4-11X^5-8X^6-7X^7-2X^8-X^9+X^{10}\\
 &=F_2(X)(1+X+X^2)(1+X+X^2+X^3+X^4).
 \end{aligned}
\]
The first and third entries therefore contain only torsion roots and the required squares.
Suppose a zero \(x\) of \(W\) satisfies \(x^n=\eta a_0^m\) with \(a_0\in R\), integers \(n>0,\ m\) and a root of unity \(\eta\).
By irreducibility there is a rational embedding of \(\mathbb Q(a_0)\) sending \(a_0\) to \(b\).
Extend it to a number field containing \(x\) and \(\eta\) by choosing roots of the successive image minimal polynomials in \(\mathbb C\).
The image of \(x\) would be a unit-circle zero of the rational polynomial \(W\), a contradiction.
This fixed positive-measure example shows that cancellation at the mixed products alone permits additional zeros outside even the rational powers of individual conjugates up to torsion.

<a id="traces"></a>
## Ordinary traces and the primitive rational relation

Return to shrinking strict records and take all inputs sufficiently far along the sequence.
Replace \(f_j\) by \(t_j=\operatorname{tr}(A^j)=\sum_{a\in R}a^j\).
These are integers also for negative \(j\), and \(t_{-j}=t_j\) by reciprocity.
The same matrix construction uses the integral row specified by \(\ell(A^jv)=t_j\) for \(0\le j<d\).
The definition gives \(t_0=d\), and comparison of coefficients in \(-XP'(X)/P(X)=\sum_{j\ge1}t_jX^j\) gives the remaining identities in
\[
 t_0=d,\qquad t_j=0\quad(0<j<q),\qquad r=t_q=-qp,\qquad 0<|r|<d,
\]
where the last inequality uses (5).
Put
\[
 S_t=\sum_{j\ge0}t_j^2 X^j,\quad
 T_t=\sum_{j\ge0}t_j t_{j+q} X^j,\quad
 U_t=\sum_{j\ge0}t_j t_{j-q} X^j=dr+X^qT_t .
\]
The constant \(dr\) is the contribution of \(j=0\), and all terms with \(0<j<q\) vanish.
Write \(L_t=DS_t,\ N_t=DT_t,\ J_t=DU_t=drD+X^q N_t\).
The integral products furnished by the determinant are now
\[
 Z_0=L_t^2,\qquad Z_1=N_tJ_t,\qquad Z_2=Z_0-Z_1,\qquad
 (Z_0(0),Z_1(0),Z_2(0))=(d^4,d^2r^2,d^2(d^2-r^2)).
\]
At \(X=a^{-2}\) the coefficients of the simple pole in \(S_t,T_t,U_t\), in the parameter \(1-a^2X\), are \(1,a^q,a^{-q}\).
Thus \(Z_0\) is nonzero there and \(Z_1/Z_0\) equals one, while its value at zero is \(r^2/d^2<1\).
The three directions are distinct and \(F_2\mid Z_2\) with \(\gcd(F_2,Z_0)=1\).

For each nonzero integer polynomial let \(\operatorname{cont}\) denote the positive gcd of its coefficients.
By [Gauss's lemma, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), the contents \(n_i=\operatorname{cont}Z_i\) satisfy
\[
 n_0=(\operatorname{cont}L_t)^2,\quad
 n_1=(\operatorname{cont}N_t)(\operatorname{cont}J_t),\quad
 n_2=\operatorname{cont}(L_t^2-N_tJ_t).
\]
Let \(n=\gcd(n_0,n_1,n_2)\) and take the primitive polynomial gcd \(G_t\) of \(Z_i/n_i\) with \(G_t(0)>0\).
In particular its multiplicity at each nonconstant irreducible factor is the minimum of the orders in \(L_t^2\) and \(N_tJ_t\), since their difference is the third product.
The full integer gcd is \(nG_t\).
The primitive integer representatives after common division and their primitive relation are
\[
 A_i=\frac{Z_i}{n_iG_t},\qquad h_i=\frac{n_i}{n},\qquad
                    h_0 A_0=h_1 A_1+h_2 A_2 .                       \tag{11}
\]
They are pairwise coprime by the full-support relation and removal of the common polynomial gcd.
Their constant coefficients are positive integers.
For the alternative scaling \(\widehat A_i=A_i/A_i(0)\), evaluation at zero gives exactly
\[
 \widehat A_0=\lambda\widehat A_1+(1-\lambda)\widehat A_2,\qquad
 \lambda=\frac{h_1 A_1(0)}{h_0 A_0(0)}=\frac{r^2}{d^2}.
\]
Each \(\widehat A_i\) is integral precisely when \(A_i(0)=1\), by primitivity.

Use \(M_t=\sum_i m(A_i)\) and \(H_t=\max_i h_i\).
The primitive relation (11) has pairwise nonproportional integer entries, so [C345 v1032, (1)](Yin_C_G0345_v1032.md#statement) gives \(H_t\ll(1+M_t)e^{M_t}\).
Since \(h_1 A_1(0)\ge1\) and \(A_0(0)\le e^{m(A_0)}\), we have
\[
        2\log(d/|r|)=\log(1/\lambda)
              \le 2M_t+\log(1+M_t)+O(1).
\]
By (5) the left side is at least \(\log(1/\mu)-O(\log\log(3/\mu))\).
If \(M_t\le\log(1/\mu)\) the logarithmic term on the right is \(O(\log\log(3/\mu))\), and larger \(M_t\) already satisfies the resulting bound
\[
                         M_t\ge\tfrac12\log(1/\mu)
                                  -O(\log\log(3/\mu)).
\]
Thus even after primitive scaling the sum diverges.

<a id="limits"></a>
## What remains to control in the integral construction

For (2) put \(C=B_2/F_2\), which is integral with constant one by (3) and division by the monic \(F_2\).
Using the same embedding for all three entries gives the exact cost
\[
 \max_\sigma\sum_{i=0}^2 m(B_i^\sigma)
       =2\mu+\max_\sigma\big(2m(V^\sigma)+2m(W^\sigma)+m(C^\sigma)\big).
\]
All three terms inside the maximum are nonnegative.
A supply argument would have to produce, on a subsequence of every hypothetical shrinking record sequence, a choice of \(s\) for which the maximum on the right tends to zero.
The necessary choices are \(c=0\) or the torsion cases of (4).
The entries already lie in a cyclotomic field, so the positive term \(2\mu\) and such an upper estimate would contradict [C978 v8 with relative degree one](Yin_C_G0978_v8.md#statement).
For \(s=\pm1\) the [rational gap of C345 v1036](Yin_C_G0345_v1036.md#statement) also applies directly.

For example, if the three remaining factors were products of cyclotomic polynomials and full power polynomials \(F_j=\prod_{a\in R}(1-a^jX)\) up to signs, the required upper estimate would amount to \(\mu\sum_j j m_j=o(1)\).
Here \(m_j\) counts the copies of \(F_j\) in \(V^2W^2C\), since \(m(F_j)=j\mu\) by the [full power calculation in C994 v1](Yin_C_G0994_v1.md#powers).
The quartic shows why an argument for shrinking records must use further information to control zeros away from the prescribed products.
A simultaneous upper estimate for \(V,W,C\) on such records remains missing.

## Assessment history

### Decision tensor-square

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:45 |
| status | proved |
| reason | I adopt the complete tensor construction, endpoint test, quartic example and comparison for ordinary traces after R2900. I checked the negative indices used in the two borders, normalization of the common divisor, and the difference between cancellation at a mixed pair and retention at a square. The endpoint bound leaves the listed phases and the zero parameter case. The quartic verifies cancellation while exposing an extra factor and has fixed positive input measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C994 v2](#statement) | A normalized integral three-term pencil retaining the squared original orbit after cancellation of mixed products, with restrictions on its endpoint coefficients. |
| argument | [Record assumptions](#records) | Uniformity in the phase and the product coincidences. |
| argument | [Bordered determinant](#matrix) | The two rows and columns over the integral companion algebra. |
| argument | [Orders of vanishing](#poles) | The local orders at the different product types. |
| argument | [Endpoint coefficients](#ends) | Expansions at infinity and the leading ratio. |
| argument | [Classification of phases](#phases) | Torsion and the lower estimate in the other cases. |
| argument | [Reversal](#reverse) | Symmetry in the exceptional zero parameter case. |
| argument | [Quartic example](#quartic) | Exact cancellations and a factor off the individual lines. |
| argument | [Ordinary traces](#traces) | Unbounded cost of the first relation ratio for normalized entries. |
| argument | [Scope](#limits) | Measure needed on the remaining factors. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Three-line gap and normalization over the cyclotomic closure. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C345 v958](Yin_C_G0345_v958.md#statement) | First occupied exponent for a minimal polynomial. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Permutations on actual roots. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#classes) | Relations among products. |
| dependency | [C933 v65](Yin_C_G0933_v65.md#condensation) | Determinant identity. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#scope) | Integral normalization and common division. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute height with local degrees. |
| dependency | [C995 v2](Yin_C_G0995_v2.md#boundary) | The quartic input. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products over the integers. |
| dependency | [C345 v1032](Yin_C_G0345_v1032.md#statement) | Cost of a large primitive relation. |
| dependency | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Rational three-line bound. |
| dependency | [C994 v1](Yin_C_G0994_v1.md#powers) | Cost of a full power polynomial. |
| support | [C994 v1](Yin_C_G0994_v1.md#statement) | Earlier determinant products and contents. |
| review | [R2900](../audits/reviews/Yin_R_G2900_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-tensor-square)
