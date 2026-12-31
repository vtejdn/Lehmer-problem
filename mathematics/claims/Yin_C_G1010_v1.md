---
author: Yin
---

# Degree and exponential decay of integer-valued polynomials on trace coefficients

<a id="origin"></a>
## Nonvanishing at the given coefficient vector

I proposed and developed this project deduction as a research delegate for Sheng Yin on 31 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S74](../strategies/Yin_S_G0074.md#mechanism) is whether a polynomial taking integer values on all integral coefficient vectors can be exponentially small on the vectors arising from inverse pairs on the unit circle and still be nonzero at the given input.
The [universal congruences in C904 v306](Yin_C_G0904_v306.md#statement) concern linear combinations of shifted power sums.
Here we allow arbitrary rational polynomials in the coefficients and impose integrality on the whole expression.
The [choice of the point where the value must survive](../strategies/Yin_S_G0074.md#separation) affects the best possible exponential rate.

<a id="statement"></a>
## Degree bounds and the rate at a fixed point

Let \(g\ge1\) be an integer.
For \(x=(x_1,\ldots,x_g)\in\mathbb C^g\) put
\[
 F_x(Y)=Y^g+x_1Y^{g-1}+\cdots+x_g,\qquad
 P_x(z)=z^g F_x(z+z^{-1}).
\]
Use the [integral normalization of Den09, §1, pp. 1–2, arXiv v1](../audits/literature/Den09/Yin_U001.md#mahler-measure) and its [one-variable consequence by Jensen's formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) for total logarithmic Mahler measure,
\[
 m\left(b\prod_i(z-\alpha_i)\right)
     =\log|b|+\sum_i\log\max(1,|\alpha_i|),\qquad b\ne0.
\]
All logarithms are natural and roots count with multiplicity.
Let \(K_g\) be the set of real \(x\) for which all roots of \(F_x\) belong to \([-2,2]\).
Write \(\|H\|_{K_g}=\sup_{x\in K_g}|H(x)|\) and use ordinary total degree \(L=\deg H\).

For a given \(c\in\mathbb Z^g\) and \(\eta>0\) consider the conditions
\[
 \begin{gathered}
 H\in\mathbb Q[x_1,\ldots,x_g],\qquad L\ge1,\qquad
 H(\mathbb Z^g)\subseteq\mathbb Z,\\
 H(c)\ne0,\qquad \|H\|_{K_g}\le e^{-\eta L}.
 \end{gathered}                                                        \tag{1}
\]
For every nonzero polynomial \(H\) with complex coefficients and every \(x\in\mathbb C^g\),
\[
             |H(x)|\le e^{L m(P_x)}\|H\|_{K_g}.                       \tag{2}
\]
In particular (1) implies \(m(P_c)\ge\eta\).

For a nonzero polynomial let \(W(H)\) be the maximum of \(\sum_{j=1}^g j a_j\) over its monomials \(\prod_j x_j^{a_j}\) with nonzero coefficient.
Every nonzero rational polynomial \(H\) taking integer values on \(\mathbb Z^g\) with \(\|H\|_{K_g}<1\) satisfies
\[
              W(H)>g,\qquad L\ge (1-o(1))\sqrt g .                     \tag{3}
\]
The second inequality means that for every \(\varepsilon>0\) it holds with \(1-\varepsilon\) in place of \(1-o(1)\) for all sufficiently large \(g\), uniformly in \(H\).
Small norm alone is possible in degree \(8g+1\) with an absolute exponential rate and with zero value at every integral \(c\) satisfying \(m(P_c)<\log 2\).

For fixed \(g\) and \(c\in\mathbb Z^g\) with \(\mu=m(P_c)>0\) put
\[
 \rho_g(c)=
 \sup_{\substack{H\in\mathbb Q[x_1,\ldots,x_g],\ \deg H\ge1\\
                  H(\mathbb Z^g)\subseteq\mathbb Z,\ H(c)\ne0}}
               \frac{-\log\|H\|_{K_g}}{\deg H}.
\]
Then
\[
           \boxed{\quad
                 \frac{\mu\log 2}{\mu+\log 2}\le \rho_g(c)\le\mu .
                 \quad}                                               \tag{4}
\]
The lower estimate uses polynomials of unrestricted degree taking value one at \(c\).
The construction takes a limit with \(g,c\) fixed.

<a id="pairs"></a>
## Inverse pairs and the estimate outside the circle

For comparison, [Shapiro, Theorem 6.33, Corollary 6.34 and Corollary 7.52, pp. 54 and 88](../audits/literature/Sha23/readme.md#polynomials) give complex factorization and the maximum modulus principle used on a closed disk.
[Milne, Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric) gives expression in elementary symmetric polynomials over the coefficient ring.
The direct arguments below include the degree bound needed for the latter expression.

Write \(y_1,\ldots,y_g\) for the roots of \(F_x\) and \(e_j(y)\) for their elementary symmetric polynomials, with \(e_0=1\).
Thus \(x_j=(-1)^j e_j(y)\).
The image of \([-2,2]^g\) under this map is \(K_g\), so \(K_g\) is compact.
We have
\[
 P_x(z)=\prod_{i=1}^g(z^2-y_i z+1).
\]
Choose \(z_i\) with \(y_i=z_i+z_i^{-1}\) and \(|z_i|\ge1\).
The other root of the quadratic is \(z_i^{-1}\), including the repeated roots at \(1\) and \(-1\).
It follows that \(m(P_x)=\sum_i\log|z_i|\).

For later use put \(C_0=2,\ C_1=Y,\ C_{j+1}=YC_j-C_{j-1}\) for \(j\ge1\).
Substitution gives \(C_j(z+z^{-1})=z^j+z^{-j}\) by induction, and \(C_j\) is monic integral of degree \(j\) for \(j\ge1\).
If \(P\) is any monic reciprocal integer polynomial of degree \(2g\) with constant coefficient one, \(z^{-g}P(z)\) is a constant plus an integral linear combination of \(z^j+z^{-j}\) for \(1\le j\le g\), with coefficient one at \(j=g\).
This gives a unique representation \(P=P_c\) with \(c\in\mathbb Z^g\).

We record the elementary polynomial facts used below.
A nonconstant complex polynomial has a zero because its absolute value attains a minimum, tending to infinity at infinity, and a positive minimum is impossible.
Indeed, after division by the value at a proposed positive minimum, the local expansion is \(1+a w^h+O(|w|^{h+1})\) with \(a\ne0,\ h\ge1\).
Choosing the argument of a small \(w\) so that \(a w^h\) is negative real decreases the absolute value.
Repeated division by linear factors gives the root lists above.
The same expansion with \(a w^h\) positive real excludes a positive interior maximum of the absolute value of a nonconstant polynomial on a closed disk.

Every symmetric polynomial in \(y_1,\ldots,y_g\) of degree at most \(k\) in each variable is a polynomial of ordinary total degree at most \(k\) in \(x_1,\ldots,x_g\).
To see this, work in each homogeneous part in the \(y_i\).
The lexicographically largest monomial has exponents \(\lambda_1\ge\cdots\ge\lambda_g\ge0\) by symmetry.
For \(\lambda_{g+1}=0\) the product
\[
                    \prod_{j=1}^g e_j(y)^{\lambda_j-\lambda_{j+1}}
\]
has this leading monomial with coefficient one, since the leading monomial of \(e_j\) is \(y_1\cdots y_j\).
It has the same homogeneous degree, and both its number of elementary symmetric factors and its largest individual degree are \(\lambda_1\le k\).
Subtract the appropriate multiple and continue through the finitely many monomials of this homogeneous degree.
The procedure preserves rational coefficients.
Distinct products in the \(e_j\) have distinct leading monomials, which proves algebraic independence as well.
Hence a nonzero \(H\) gives a nonzero polynomial in \(y\).
Such a polynomial cannot vanish on \([-2,2]^g\), by the univariate root bound applied successively, so \(\|H\|_{K_g}>0\).

Write \(G(z_1,\ldots,z_g)=H(x)\) after the two substitutions \(x_j=(-1)^je_j(y)\) and \(y_i=z_i+z_i^{-1}\).
Each \(e_j\) is affine in each \(y_i\), so the powers of each \(z_i\) in \(G\) lie between \(-L\) and \(L\).
The supremum of \(|G|\) on the product of the unit circles is \(\|H\|_{K_g}\).
With the other variables fixed, \(w^L G(z_1,\ldots,z_{i-1},w^{-1},z_{i+1},\ldots,z_g)\) extends to a polynomial in \(w\).
Apply the disk maximum bound at \(w=z_i^{-1}\) for each \(i\) in succession.
This gives (2) with the factor \(\prod_i |z_i|^L\).
For a nonzero integral value at \(c\), the left side is at least one, proving the implication from (1) and the upper estimate in (4).

<a id="weight"></a>
## Signed sets of roots of unity detect low weighted degree

Suppose \(H\) satisfies the hypotheses of (3).
It vanishes at every point of \(K_g\cap\mathbb Z^g\) because its values there are integers of absolute value less than one.
These points include the list \(y_i=2\) for all \(i\), so \(H\) cannot be constant.

For \(1\le j\le g\) put
\[
 p_j=\sum_i C_j(y_i),\qquad s_j=\sum_i y_i^j .
\]
They satisfy \(p_j=-j x_j\) plus a polynomial in the preceding \(x_i\) of weight at most \(j\).
In fact \(B(u)=\prod_i(1-y_i u)=1+\sum_{j=1}^g x_j u^j\) satisfies the formal identity
\[
       -u B'(u)=B(u)\sum_{j\ge1}s_j u^j
\]
by expanding the fractions \(y_i u/(1-y_i u)\).
Comparing coefficients gives \(s_j=-j x_j-\sum_{i=1}^{j-1}x_i s_{j-i}\) for \(j\le g\).
The lower powers in \(C_j\) add terms of weight less than \(j\), with the constant term summed \(g\) times.
The triangular substitutions in both directions preserve the filtration by weight when \(p_j\) has weight \(j\).
Thus the maximum weight in the expression of \(H\) in the \(p_j\) is also \(W=W(H)\), since a decrease would persist under the inverse substitution.

Suppose \(W\le g\) and choose a monomial \(a\prod_{\ell=1}^r p_{m_\ell}\) of weight \(W=\sum_\ell m_\ell\) with \(a\ne0\), after combining equal monomials.
For independent signs \(\epsilon_\ell\in\{-1,1\}\) use as the \(g\) variables \(z_i\) all roots of \(Z^{m_\ell}=\epsilon_\ell\) for each labelled block \(\ell\), followed by \(g-W\) copies of one.
Inversion permutes each block.
The resulting reciprocal polynomial is
\[
             (z-1)^{2(g-W)}\prod_{\ell=1}^r(z^{m_\ell}-\epsilon_\ell)^2.
\]
It has integral trace coefficients by the [inverse pair representation](#pairs), and every trace root belongs to \([-2,2]\).
Hence \(H\) vanishes for every choice of the signs.

The contribution of block \(\ell\) to \(p_j\) is zero if \(m_\ell\nmid j\) and is \(2m_\ell\epsilon_\ell^{j/m_\ell}\) otherwise, by the finite geometric sum over the \(m_\ell\)-th roots of unity.
Average \(H\prod_{\ell=1}^r\epsilon_\ell\) over all sign choices.
A surviving summand has odd total exponent of each sign before multiplication by the displayed sign product.
It must spend weight at least \(m_\ell\) on block \(\ell\).
Equality in the total weight requires exactly one factor \(p_{m_\ell}\) assigned to each block, with no factor assigned to the copies of one.
Only the chosen monomial contributes.
If \(n_j\) counts the blocks of size \(j\), the \(n_j\) occurrences of \(p_j\) can be assigned to these labelled blocks in \(n_j!\) ways.
The average is therefore
\[
                   a\prod_{j=1}^g n_j!\prod_{\ell=1}^r 2m_\ell\ne0 .
\]
This contradicts vanishing and proves \(W>g\).

<a id="basis"></a>
## Integer values in a centered Newton basis

Use the sequence of distinct integers
\[
 a_0=0,\qquad a_{2m-1}=-m,\qquad a_{2m}=m\quad(m\ge1)
\]
and the polynomials
\[
 B_0(u)=1,\qquad B_j(u)=\prod_{i=0}^{j-1}\frac{u-a_i}{a_j-a_i}
                    \quad(j\ge1).
\]
The first \(j\) nodes are consecutive integers and \(a_j\) is the new endpoint.
Thus the denominator product is \(\pm j!\), and \(B_j(u)\) is \(\binom{u+\lfloor j/2\rfloor}{j}\) up to sign, where \(\binom{v}{j}=\prod_{i=0}^{j-1}(v-i)/j!\).
This takes integer values on all integers, using the subset count for nonnegative integers and \(\binom{-m}{j}=(-1)^j\binom{m+j-1}{j}\) for \(m\ge1\).

For a multi-index \(\mathbf j=(j_1,\ldots,j_g)\) of nonnegative integers write
\[
 |\mathbf j|=\sum_i j_i,\qquad
 B_{\mathbf j}(u)=\prod_i B_{j_i}(u_i),\qquad
 a_{\mathbf j}=(a_{j_1},\ldots,a_{j_g}).
\]
Those \(B_{\mathbf j}\) with \(|\mathbf j|\le n\) form a basis for polynomials of total degree at most \(n\), since each has a distinct leading monomial \(u^{\mathbf j}\) up to a nonzero scalar and all other terms have smaller total degree.
At the node \(a_{\mathbf i}\) a basis element vanishes unless \(j_h\le i_h\) for every \(h\), and \(B_{\mathbf i}(a_{\mathbf i})=1\).
Consequently the values on nodes \(|\mathbf i|\le s\) determine the coefficients through total index \(s\) by successive subtraction in increasing total index, even for a polynomial of higher degree.
For integer values at those nodes the determined coefficients are integral.
In particular, for \(H\) as in (3), \(L!H\) has integer coefficients.
Indeed \(\prod_i j_i!\) divides \(|\mathbf j|!\) by the multinomial count, and \(|\mathbf j|!\) divides \(L!\) for \(|\mathbf j|\le L\).

<a id="degree"></a>
## A bound from the number of variables in a Fourier coefficient

Use the Laurent polynomial \(G\) from the [circle estimate](#pairs).
Its maximum value of \(\sum_i |k_i|\) over exponents \(k\) with nonzero coefficient is \(W(H)\).
In fact the part of \(H\) of weight \(W(H)\) becomes a nonzero homogeneous polynomial of that degree in \(y\) by algebraic independence.
Each of its monomials \(y^\lambda\) contributes \(z^\lambda\) with its own coefficient.
Producing this same nonnegative exponent vector of total degree \(W(H)\) requires taking every positive power in the expansion of that monomial.
All other choices have smaller signed sum of exponents, and every term from degree \(w\) has sum of absolute exponents at most \(w\).

Let \(r\) be the largest number of nonzero coordinates in an exponent with nonzero coefficient in \(G\).
Since each coordinate has absolute value at most \(L\),
\[
                             rL\ge W(H)>g.                             \tag{5}
\]
The polynomial \(G\) is invariant under permutations and individual inversions of its variables.
Choose a nonzero coefficient \(b\) on \(r\) coordinates with positive frequencies \(k_1,\ldots,k_r\).
By the [denominator bound](#basis), \(L!G\) has integral Laurent coefficients and \(|b|\ge1/L!\).
The \(2^r\) sign choices of these positive frequencies give distinct terms of the same coefficient.
Integration of \(|G|^2\) on the product of the circles with probability arclength retains the sum of all squared absolute coefficients, since the integral of each nonconstant character is zero.
Consequently
\[
                      2^{r/2}/L!\le2^{r/2}|b|\le\|H\|_{K_g}<1.         \tag{6}
\]

For each choice of independent uniform signs \(s_1,\ldots,s_r\), let \(\nu_s\) have density
\[
                    1+\frac1r\sum_{j=1}^r s_j\cos(k_j\theta)
\]
relative to \(d\theta/(2\pi)\) on the circle.
This density is nonnegative with integral one.
Use the same density in all \(g\) coordinates and form
\[
 \mathbb E_s\left[\left(\prod_{j=1}^r s_j\right)
                    \int G\,d\nu_s^{\otimes g}\right].
\]
In each coordinate the product expansion chooses either the constant or a cosine with one labelled sign.
Integration in a coordinate with a cosine requires the exponent there to be \(k_j\) or \(-k_j\), and the corresponding integral against that cosine is \(1/2\).
A coordinate using the constant requires exponent zero.
At most \(r\) coordinates can use cosines by the definition of \(r\).
The sign average requires every label to occur an odd number of times, so exactly \(r\) coordinates use cosines and each label occurs once.
There are \((g)_r=g(g-1)\cdots(g-r+1)\) injections of the labels into the coordinates.
Equal frequencies still have distinct sign labels, and each injection occurs once in the product expansion.
For each injection the \(2^r\) possible exponent signs all give coefficient \(b\) and cancel the factor \(2^{-r}\) from integration.
The average equals \((g)_r b/r^r\).
Its absolute value is at most \(\|H\|_{K_g}\), so
\[
                            \frac{(g)_r}{r^r}<L!.                      \tag{7}
\]

Suppose \(L\le(1-\varepsilon)\sqrt g\) along a sequence with \(g\to\infty\) for some fixed \(0<\varepsilon<1\).
By (6) we have \(r=O(\sqrt g\log g)=o(g)\), and (5) now gives \(L\to\infty\).
Eventually \((g)_r\ge(g/2)^r\), and \(u\log(g/(2u))\) is increasing on \([g/L,r]\) because its derivative there is at least \(\log(g/(2r))-1>0\).
Thus (5) and (7) imply
\[
       L\log L\ge\log(L!)>r\log\frac{g}{2r}
                                \ge\frac gL\log\frac L2 .
\]
This gives \(L^2/g>1-\log 2/\log L\), contradicting the assumed upper bound and completing (3).

<a id="example"></a>
## Exponential decay with zero value at every input of small measure

Consider \(H(x)=\binom{x_1+4g}{8g+1}\).
It takes integer values on \(\mathbb Z^g\).
On \(K_g\) we have \(|x_1|\le2g\).
Write \(v=x_1+4g\in[2g,6g]\), \(n=8g+1\), and choose an integer \(j\) with \(2g\le j\le6g-1\) and \(j\le v\le j+1\).
In \(\prod_{i=0}^{n-1}|v-i|\), the factors through \(i=j\) have product at most \((j+1)!\) and the remaining factors have product at most \((n-j-1)!\).
Hence
\[
              |H(x)|\le\binom{n}{j+1}^{-1}
                           \le\binom{n}{2g}^{-1}\le 4^{-2g}.
\]
The middle inequality uses symmetry and the increase of the binomial coefficients up to the middle, by the ratio of successive terms.
For the last inequality each factor \((n-i)/(2g-i)\) for \(0\le i<2g\) is at least four.
This gives an absolute exponential rate since \(n\le9g\).

For any \(c\in\mathbb Z^g\), \(-c_1\) is the sum of the \(2g\) roots of \(P_c\).
With \(u_i=\max(1,|\alpha_i|)-1\ge0\) for those roots we obtain
\[
 |c_1|\le 2g+\sum_i u_i\le 2g+\prod_i(1+u_i)-1=2g+e^{m(P_c)}-1.
\]
If \(m(P_c)<\log 2\), integrality gives \(|c_1|\le2g\), so the upper argument of the binomial polynomial is an integer between \(2g\) and \(6g\) and \(H(c)=0\).

<a id="powers"></a>
## A polynomial taking value one at the prescribed point

Fix \(g,c\) as in (4).
Let \(h\ge1\) be the number of roots of \(P_c\) of modulus greater than one, with multiplicity.
For \(k\ge1\) use the coefficient
\[
       E_k(x)=[v^h]\prod_{i=1}^g\big(1+C_k(y_i)v+v^2\big),
                  \qquad F_x(Y)=\prod_i(Y-y_i).
\]
This is symmetric in the \(y_i\) and has individual degrees at most \(k\).
By the [symmetric polynomial calculation](#pairs), \(E_k\) has rational coefficients in \(x\) and ordinary degree at most \(k\).
It is the elementary symmetric polynomial of order \(h\) in the \(k\)-th powers of the roots of \(P_x\), since each factor comes from an inverse pair.
In particular \(\|E_k\|_{K_g}\le\binom{2g}{h}\).

At \(c\) the subset of all \(h\) exterior root indices has product of modulus \(e^\mu\) before taking powers.
Every other subset of that size omits at least one exterior index and replaces each omitted index by one of modulus at most one.
The largest ratio of any of these other product moduli to \(e^\mu\) is a number \(\tau<1\) depending on \(c\).
Thus
\[
 |E_k(c)|\ge e^{k\mu}\left(1-\left(\binom{2g}{h}-1\right)\tau^k\right).
\]
For all sufficiently large \(k\) we may take \(R_k(x)=E_k(x)/E_k(c)\).
Then \(R_k(c)=1\) and \(\|R_k\|_{K_g}\le 2\binom{2g}{h}e^{-k\mu}\).

<a id="rounding"></a>
## Interpolation and rounding at fixed dimension

Use the [centered basis](#basis) in the variables \(u=x-c\).
Choose an integer \(M\ge1\) with \(|x_i-c_i|\le M\) on \(K_g\) for every \(i\).
For \(j\ge1\) write \(a=\lfloor j/2\rfloor\) and \(b=j-1-a\).
The first \(j\) nodes run from \(-a\) to \(b\).
For \(|u|\le M\) in one variable we have
\[
 \begin{aligned}
 |B_j(u)|
 &\le \frac{M}{j!}\prod_{q=1}^a(M+q)\prod_{q=1}^b(M+q)\\
 &=\frac{M}{(M!)^2}\frac{(a+M)!(b+M)!}{j!}\\
 &\le \frac{M}{(M!)^2}(j+M)^{2M}\,2^{1-j}.
 \end{aligned}
\]
Indeed \(a!b!/j!=1/(j\binom{j-1}{a})\), and the central coefficient \(\binom{j-1}{a}\) is at least the average \(2^{j-1}/j\).
Including \(B_0=1\) and taking products gives a constant \(C\) depending only on \(g,M\) such that
\[
 \sup_{x\in K_g}|B_{\mathbf j}(x-c)|
                \le C(n+1)^{2Mg}2^{-|\mathbf j|}
                            \qquad (|\mathbf j|\le n).                \tag{8}
\]

Let \(b_j\) be the coefficient of \(B_j\) in the interpolation of the values one at zero and zero at all other nodes through \(a_j\).
This coefficient is integral by triangular evaluation and remains unchanged upon adding more nodes.
The interpolating polynomial through index \(j\) is \(\prod_{q=1}^j\frac{u-a_q}{-a_q}\), by its values and degree.
Comparing leading coefficients gives
\[
                   |b_j|=\frac{j!}{\lfloor j/2\rfloor!\lceil j/2\rceil!}
                              \le 2^j,
\]
also for \(j=0\) by the empty product.
For \(s\ge0\) put
\[
          D_s(x)=\sum_{|\mathbf j|\le s}
                         \left(\prod_i b_{j_i}\right) B_{\mathbf j}(x-c).
\]
At \(x=c+a_{\mathbf i}\) with \(|\mathbf i|\le s\), only indices \(j_h\le i_h\) for every \(h\) contribute.
The sum then factors into the univariate interpolations, giving one for \(\mathbf i=0\) and zero otherwise.
By (8) and the bound \((s+1)^g\) on the number of summands,
\[
                     \|D_s\|_{K_g}\le C(s+1)^{2Mg+g}.                 \tag{9}
\]

Set \(n=s+k\) and expand \(D_s R_k\) through total index \(n\) in this same translated basis.
It agrees with \(D_s\) on all the nodes through total index \(s\), since \(R_k(c)=1\).
All its coefficients through that index are therefore the integers already used in \(D_s\).
Round each remaining coefficient to a nearest integer and call the resulting polynomial \(H_{s,k}\).
It takes integer values on \(\mathbb Z^g\) because \(c\) is integral and every basis element takes integer values there.
The rounding leaves \(H_{s,k}(c)=1\) and \(\deg H_{s,k}\le n\).
Each changed term contributes at most \(C(n+1)^{2Mg}2^{-s-1}\) to the error by (8).
There are at most \((n+1)^g\) terms, so (9) and the estimate for \(R_k\) give
\[
             \|H_{s,k}\|_{K_g}
                   \le C'(n+1)^{2Mg+g}\big(e^{-k\mu}+2^{-s}\big)       \tag{10}
\]
with \(C'\) independent of \(s,k\) for these fixed \(g,c,M\).

Take \(s=\lfloor k\mu/\log 2\rfloor\) and let \(k\to\infty\).
Then \(2^{-s}\le 2e^{-k\mu}\), so eventually the norm in (10) is below one and \(H_{s,k}\) is nonconstant because its value at \(c\) is one.
With a positive numerator we may use the upper bound \(n\) on its degree to get
\[
 \rho_g(c)\ge
 \frac{-\log\|H_{s,k}\|_{K_g}}{\deg H_{s,k}}
 \ge\frac{k\mu-(2Mg+g)\log(n+1)-\log(3C')}{n}.
\]
Since \(n/k\to 1+\mu/\log 2\), this proves the lower estimate in (4).

<a id="limits"></a>
## The uniform question for degree records

Let \(\mathfrak m_d\) be the least positive total logarithmic Mahler measure among all nonzero integer polynomials of degree at most \(d\).
The [reduction in C933 v35, (9)](Yin_C_G0933_v35.md#records), at the scope of [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding), supplies the application to the unrestricted problem.
Failure of a uniform positive gap would give monic strict records with \(0<m(P)=\mathfrak m_d<\mathfrak m_{d-1}\) and \(m(P)\to0\).
Eventually they are irreducible reciprocal units of even degree \(d=2g\) with constant coefficient one, so the [integral trace representation](#pairs) applies.
An absolute \(\eta>0\) giving (1) on an infinite subsequence of every such sequence would contradict (2).

The [binomial example](#example) shows why the value at the specified point matters.
For positive measures tending to zero, (4) gives \(\rho_g(c)/m(P_c)\to1\).
In (10) the polynomial bound and the threshold for \(k\) depend on the input, and the choice of \(s\) uses \(\mu\) itself.
The argument leaves open both a uniform source of nonvanishing in (1) and the degrees needed to achieve a prescribed fraction of the rate in (4) as \(g\) grows.

## Assessment history

### Decision coefficient-test

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:02 |
| status | proved |
| reason | I adopt (1) through (4) after R3031. I checked the separate Laurent degree, the signed blocks for the weighted degree, the repeated frequencies in the averaging argument and the integer rounding on the centered interpolation grid. The lower estimate holds for each fixed point with value one, and has no dimension uniformity. The three classical comparisons and the distinction between the integral and its root sum were verified in the final working text. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v1](#statement) | Small integer-valued polynomials on the trace coefficient set have a degree obstruction. At a fixed nontorsion input an interpolation construction recovers a lower bound for the attainable rate. |
| argument | [Inverse pairs](#pairs) | Maximum modulus and separate degree. |
| argument | [Weighted degree](#weight) | Detection by signed root sets. |
| argument | [Binomial basis](#basis) | Integer Newton coefficients. |
| argument | [Support](#degree) | Repeated frequencies and the degree lower estimate. |
| argument | [Vanishing test](#example) | A small norm that misses inputs of small measure. |
| argument | [Powered coefficients](#powers) | Normalization at a specified point. |
| argument | [Interpolation](#rounding) | Value one and the norm at a fixed input. |
| argument | [Scope](#limits) | Uniform nonvanishing on strict records. |
| dependency | [C904 v306](Yin_C_G0904_v306.md#statement) | Earlier linear power sum tests. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum by the centered Jensen formula. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Polynomial roots and maximum modulus. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Scope of the record reduction. |
| support | [R3031](../audits/reviews/Yin_R_G3031_v1.md#confirmation-of-the-source-comparisons) | Confirmation of the classical comparisons. |
| support | [R3031](../audits/reviews/Yin_R_G3031_v1.md#confirmation-of-the-mahler-measure-attribution) | Review of the final wording. |
| review | [R3031](../audits/reviews/Yin_R_G3031_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-coefficient-test)
