---
author: Yin
---

# Mahler measure of products of two points in a cycle of a rational map

<a id="origin"></a>
## Can the two changes in modulus cancel?

On 1 January 2027 UTC I proposed the two constructions in [S90](../strategies/Yin_S_G0090.md#mechanism) as a strategy delegate for Sheng Yin and developed this candidate proof for Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested using the product of the two equations to test the second construction.
For a rational function \(G\) and a positive integer \(r\), set \(f(z)=G(z^r)/z\).
On a cycle \(f(z)=w,\ f(w)=z\) the product \(u=zw\) survives both interchange of the two points and the change \((z,w)\mapsto(\zeta z,\zeta^{-1}w)\) for \(\zeta^r=1\).
We choose \(G\) before computing the spectrum and retain the product once for each unordered pair of distinct positions in a fiber.

The logarithms of the two moduli could have opposite signs at many embeddings.
In the first family a congruence controls the height of the product and we can count all torsion factors exactly.
In the second family we eliminate two powers of potentially positive limiting height and compare the two largest weights in the resulting relation.
Both arguments give lower bounds even for individual factors.

<a id="statement"></a>
## The polynomial of products and the bounds on its factors

Use natural logarithms and the [Haar probability normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(v)=c\prod_j(v-\alpha_j)\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(P)=\log|c|+\sum_j\log\max(1,|\alpha_j|).
\]
The roots count with multiplicity and zero roots contribute zero.
For an algebraic number \(u\) of degree \(d\) with primitive integer minimal polynomial \(p_u\) of positive leading coefficient, use the [absolute logarithmic height of Smy08, arXiv:math/0701397v2, §1, p. 323, (5)](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so \(m(p_u)=d h(u)\).

Take integers \(b\ge3,\ r\ge1\) and a monic \(B\in\mathbb Z[X]\) of degree \(b\) coprime to \(B^*(X)=X^bB(1/X)\).
Put
\[
 n=2b+1,\qquad N=rn-2,\qquad
 G(X)=X^{b+1}\frac{B(X)}{B^*(X)},\qquad F_u(X)=X^{b+1}B(X)-uB^*(X).
\]
Let \(X_1,\ldots,X_n\) be the roots of \(F_u\) with multiplicity and set
\[
 D_B(u,v)=\prod_{i<j}(v-X_iX_j),\qquad
 P_{B,r}(u)=u^{-2b}D_B(u,u^r).                                      \tag{1}
\]
The polynomial \(P_{B,r}\) is monic and integral of degree \(bN\), with constant term \((-1)^b\) and
\[
 u^{bN}P_{B,r}(1/u)=(-1)^bP_{B,r}(u).
\]
Its roots satisfy
\[
                G(X)=G(Y)=u,\qquad XY=u^r                              \tag{2}
\]
for two distinct positions \(X,Y\) in the list.
The values at these positions can coincide in a multiple fiber.
Throughout, a solution of (2) lies in \((\mathbb C^\times)^3\).
All three coordinates are algebraic units, even if the same position is used twice.
A product \(u\) is nontorsion if it has infinite multiplicative order.

**Bounds on the moduli.**
For \(K>1,\ 0<\kappa\le1\) assume
\[
       |B(X)|\ge\kappa |B^*(X)|\qquad (|X|^b\ge K).                    \tag{3}
\]
Set \(L=\max\{\log K,\tfrac32\log(1/\kappa)\}\), with \(\tfrac32\) replaceable by \(1\) when \(r\ge2\), and \(C=5L\).
For every embedding of a solution of (2) we have
\[
 \max\{\bigl|\log |X|\bigr|,\bigl|\log |Y|\bigr|\}\le L/b,\qquad
 \bigl|\log |u|\bigr|\le 2L/(br)\le C/N.                                         \tag{4}
\]
In particular \(m(P_{B,r})\le Cb/2\).
Whenever \(Nh(u)\ge c_*>0\) for a nontorsion product in (2), the [absolute house bound](#house) gives
\[
                        m(p_u)\ge \frac{c_*\log 2}{4C}.                \tag{5}
\]

**The scalar correction.**
Let \(B=X^b-3\) and let \(b,r\) be positive multiples of three.
Put \(g=\gcd(br,r-2)\), \(c_3=\log(\sqrt{10}/2)\) and \(C_3=5\log(19/3)\).
For every nontorsion product in (2) we have \(Nh(u)\ge c_3\) and (5) with \(c_*=c_3,\ C=C_3\).
The full cyclotomic part of (1) is \((u^g-1)^b\).
The quotient is squarefree and
\[
 c_3 b(1-g/N)\ \le\ m(P_{B,r})\ \le\ \tfrac12 C_3 b(1-g/N).            \tag{6}
\]
In particular the total logarithmic measure grows linearly in \(b\) along \(r=b\), while the maximum absolute logarithm of a modulus is \(O(b^{-2})\).
For the control \(B=X^b\) the entire polynomial is \((u^N-1)^b\).

**Corrections of smaller degree.**
Fix \(K,\kappa\) as in (3) and an integer function \(0\le k(b)<b\) with \(k(b)/b\to0\).
Take \(B=X^b-A(X)\) satisfying the initial coprimality assumption and (3), with \(A\in\mathbb Z[X]\) zero or of degree at most \(k(b)\).
There is a constant \(c_*>0\) depending only on \(K,\kappa,k\) such that
\[
                  Nh(u)\ge c_*                                       \tag{7}
\]
for every nontorsion product in (2), uniformly in \(b,r,A\).
Consequently (5) holds for each noncyclotomic irreducible factor of (1).
In particular (7) holds with an absolute constant for \(B=X^b-X-1\) at all \(b\ge3,\ r\ge1\).
This example has nonmonomial reduction of \(B/B^*\) at every prime, admits \(u=1\) in (1), and has a real root \(u<-1\) coming from a genuine cycle of length two for every odd \(r\).

<a id="fibers"></a>
## Integral coefficients and the two ends of the polynomial

The constant coefficient of \(B^*\) is one, so the two polynomials defining \(G\) are coprime.
The polynomial \(F_u\) is monic of degree \(n\), with constant term \(-u\) and product of roots \(u\).
For \(u\ne0\) none of these roots is zero or a pole of \(G\).
Each coefficient of \(D_B\) in \(v\) is symmetric with integer coefficients in the roots and hence belongs to \(\mathbb Z[u]\).
Indeed in each homogeneous part one can remove the largest lexicographic monomial with exponents \(\lambda_1\ge\cdots\ge\lambda_n\) by subtracting its coefficient times the product of elementary symmetric polynomials with powers \(\lambda_i-\lambda_{i+1}\), taking \(\lambda_{n+1}=0\).
The finite descent expresses the coefficient integrally in the coefficients of \(F_u\).
This polynomial identity specializes with all multiplicities at every \(u\).

For fixed \(B\) the growth of \(|G(X)|\) at infinity is at least a positive constant times \(|X|^{b+1}\), since \(\deg B^*\le b\).
Thus all \(X_i=O_B(|u|^{1/(b+1)})\) as \(|u|\to\infty\).
Since \(2/(b+1)<r\), the polynomial \(D_B(u,u^r)\) is monic of degree \(r\binom n2=rbn\).
The identity \(G(1/X)=1/G(X)\) identifies the roots over \(1/u\) with the inverses of those over \(u\), including multiplicities by reversal of \(F_u\).
As \(u\to0\), every \(u^r/(X_iX_j)\to0\).
Consequently
\[
 D_B(u,u^r)=(-1)^{bn}\Big(\prod_i X_i\Big)^{n-1}(1+o(1))
           =(-1)^b u^{2b}(1+o(1)).
\]
This proves the exact order at zero, primitivity and degree in (1).
Replacing each pair product by its inverse gives
\(D_B(1/u,u^{-r})=(-1)^b u^{-rbn-2b}D_B(u,u^r)\), proving the reversal formula.

For a solution using one position twice, the same argument with \(\prod_i(u^r-X_i^2)\) gives a monic polynomial of degree \(rn\) with initial term \(-u^2\).
Removing \(u^2\) gives a monic integer polynomial with constant term \(-1\).
Thus every \(u\) in (2) is a unit.
The equation \(F_u\) then makes all its roots algebraic integers with product a unit, so each root is a unit as well.

For \(X\ne Y\) choose any \(z^r=X\) and set \(w=u/z\).
Then \(w^r=Y,\ f(z)=w,\ f(w)=z\), and \(z\ne w\).
Changing the choice of \(z\) gives exactly the rotations in the introduction, and reversing the positions interchanges the two points up to such a rotation.
Conversely these cycles with \(z^r\ne w^r\) give the unordered pairs of distinct values in (2).
At \(X=Y\) the product alone can also arise from a fixed point.
Formula (1) uses this equal pair only if the value occupies two positions.
The bounds on (2) include both possibilities.

<a id="house"></a>
## From the two moduli to the measure of a factor

At any embedding put \(R=\max(|X|,|Y|)\).
If \(R^b\ge K\), then (2) and (3) give \(\kappa R^{b+1}\le |u|\le R^{2/r}\).
Here \(b/(b+1-2/r)\le3/2\), and this ratio is at most one for \(r\ge2\).
If \(R^b<K\), then \(\log R<(\log K)/b\).
Applying the same argument to the inverse triple bounds both logarithms in absolute value.
Now \(u^r=XY\) and \(2N/(br)\le 2(2+1/b)<5\) give (4).
The reversal formula pairs exterior and interior roots with equal multiplicities, so at most \(bN/2\) roots contribute to the sum for (1).

For units the height is the average positive logarithm over all embeddings of a common number field, counting a complex pair twice.
Each conjugate occurs equally often since embeddings extend with the same multiplicity in characteristic zero.
Inversion preserves this average by the unit norm.
Taking powers multiplies it by the absolute exponent and the height of a product is at most the sum, by the corresponding inequalities for the positive parts.
In particular \(h(X),h(Y)\le L/b\).

For a nontorsion unit \(u\), its monic irreducible polynomial is noncyclotomic and its degree \(d\) exceeds one since the only rational units are \(\pm1\).
We use [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../literature/pdf/Dim19.pdf#page=1) at the [statement and applicability scope recorded in Smy08-U001](../audits/literature/Smy08/Yin_U001.md#smy08-house).
The proof of that theorem was not audited here.
It gives \(\max_\sigma|\sigma u|\ge 2^{1/(4d)}\).
By (4) we obtain \(d/N\ge(\log 2)/(4C)\), and \(m(p_u)=(d/N)Nh(u)\) proves (5).
This is the [individual factor argument of C1021 v1](Yin_C_G1021_v1.md#factors) with the upper bound (4) and the height lower bound for the present product.
Only this passage to the total measure of an individual factor uses that house theorem.

<a id="scalar"></a>
## Reduction at three and the cost of a nontorsion root

For \(B=X^b-3\) the reversed polynomial is \(1-3X^b\) and the two are coprime.
When \(R=|X|^b\ge6\), we have
\[
 |B(X)|/|B^*(X)|\ge (R-3)/(1+3R)\ge 3/19.
\]
Thus (4) holds with \(C_3\) for the stated multiples of three.
Work in the ring of integers of a field containing \(u\) and all the roots of
\[
 F_u(X)=X^{2b+1}-3X^{b+1}+3uX^b-u.
\]
For each pair in (2), reduction modulo three gives
\[
 u^2\equiv X^n Y^n=u^{rn}\pmod 3,\qquad
                            u^N\equiv1\pmod3.                         \tag{8}
\]
Division by \(u^2\) is legitimate in this ring.
The element \((u^N-1)/3\) belongs to \(\mathbb Q(u)\) and is integral there since integrality over \(\mathbb Z\) is independent of the ambient field.
For nontorsion \(u\) apply [C246 v1, (5)](Yin_C_G0246_v1.md#gim+10-arbitrary-prime-scalar-transfer) with \(\alpha=u,\ \beta=u^N,\ p=3\) and scalar residue one.
The exact odd prime estimate gives \(Nh(u)=h(u^N)\ge c_3\), independently of the numerical input for the dyadic estimate there.
For torsion \(u\) we get \(u^N=1\), since otherwise (8) gives absolute norm at least \(3^d\) for \(u^N-1\) in \(\mathbb Q(u)\), while each conjugate has modulus at most two.

<a id="pairs"></a>
## Simple factors at a pair and the exact torsion count

At any root \(u_0\) of (1) the derivative of \(F_{u_0}\) in \(X\) at each root \(X\) reduces to \(X^{n-1}\) modulo three because \(n\equiv1\pmod3\).
This is a unit on reduction, so the roots are distinct.
To compute the order contributed by one pair we can expand the roots as formal series in \(u-u_0\).
At each positive order the new coefficient is determined by the nonzero derivative in \(X\) times that coefficient plus terms already known.
The resulting \(n\) series factor the monic \(F_u\), since their pairwise differences have nonzero constant terms and successive monic division removes all \(n\) roots.
The series for a pair therefore contribute their actual factor to (1).

At a prime above three the derivatives at \(u_0\) satisfy
\[
 X'=\frac{1-3X^b}{F_{u_0}'(X)}
       \equiv X^{1-n}\equiv X/u_0,\qquad Y'\equiv Y/u_0.
\]
Here the prime on \(F_{u_0}\) means differentiation in its argument.
Thus the coefficient of \(u-u_0\) in \(u^r-X(u)Y(u)\) at a contributing pair reduces to \((r-2)u_0^{r-1}\ne0\) since \(3\mid r\).
Each such pair contributes exactly once.

Write \(x=X^b,\ y=Y^b,\ T=xy=u^{br}\) and \(q=u^{r(b+1)-2}\).
Multiplying the two equations for \(G\) gives
\[
              1-3(x+y)+9T=q\bigl(T-3(x+y)+9\bigr).                   \tag{9}
\]
For a torsion root, \(qT=u^N=1\).
If \(T\ne1\), multiplication by \(T\) in (9) gives \(x+y=3(1+T)\).
Then \(x-3=-y(1-3x)\), and the analogous identity holds with \(x,y\) exchanged.
Consequently \(u=-XT=-YT\), contradicting distinctness.
Hence \(T=1\), and \(u^N=T^2u^{r-2}=1\) gives \(u^g=1\).

Conversely if \(u^g=1\), then \(u^{br}=1\) and \(u^r=u^2\).
Every root of \(F_u\) is a unit and simple by the same derivative calculation.
For each such root,
\[
                 G(u^r/X)=u^{r(b+1)}G(1/X)=u.
\]
The involution \(X\mapsto u^r/X\) on this odd list has exactly one fixed point, since it has at most two and all remaining points occur in pairs.
The \(b\) pairs are exactly the unordered distinct positions contributing at \(u\).

For nontorsion \(u\), we have \(q\ne1\).
Equation (9) determines \(x+y\) and we already know \(xy\).
Each of the two values determines its original position by
\[
                         X=\frac{u(1-3x)}{x(x-3)}.
\]
The factors in the denominator are nonzero since \(u\ne0\).
Thus there is exactly one unordered contributing pair at any nontorsion root of (1).
This proves the assertion on squarefreeness.

There are \(b(N-g)\) nontorsion roots counted with multiplicity.
Summing \(m(p_u)\ge c_3\deg(p_u)/N\) over their irreducible factors gives the lower bound in (6).
Inversion and (4) give the upper bound.
Here \(g\le r-2<N\), and at least \(c_3 b(N-g)/C_3\) roots have modulus greater than one by the same two estimates.

<a id="controls"></a>
## A cyclotomic output and a real exterior root

For \(B=X^b\), the fiber consists of \(u^{1/n}\) times the \(n\)-th roots of unity at any \(u\ne0\).
For each sum of two labels modulo \(n\) there are \(n\) ordered pairs, one diagonal pair since \(n\) is odd, and hence \(b\) unordered distinct pairs.
This gives \(D_B(u,u^r)=(u^{rn}-u^2)^b\), proving the control in the statement.
It also gives the reduction of (1) modulo three for \(B=X^b-3\), by the integral symmetric expression for \(D_B\) and cancellation of the common monomial.

For \(b=r=3,\ B=X^3-3\), the degree is \(57\) and the torsion part is \((u-1)^3\).
We verify the sign next to this root directly.
At \(u=1\) the factorization is
\[
 F_1(X)=(X-1)X^3 p(X+X^{-1}),\qquad p(s)=s^3+s^2-2s-4.
\]
Write \(s_i\) for the three roots of \(p\).
Each indexes a reciprocal pair \(X,1/X\) in the simple fiber.
The factors of (1) joining \(1\) to this pair give \(2-s_i\) at \(u=1\).
The four factors between two different pairs give \((s_i-s_j)^2\) by multiplication.

For each reciprocal pair put \(s=X+1/X\) and \(D=10-3(X^3+X^{-3})=3s^2+3s-2\), using \(p(s)=0\).
The logarithmic derivative \(XG'(X)/G(X)=4-24/D\) has the same value at both positions.
Consequently the first coefficient at \(u=1\) of the vanishing pair factor is
\[
                   3-\frac{2}{4-24/D}=\frac{15-4s}{6-s},
\]
where \(D=4+12/s\) by the cubic.
For the product of squared differences use
\[
 \prod_{i<j}(s_i-s_j)^2=-\prod_i p'(s_i)
       =-\det\begin{pmatrix}-2&12&-4\\2&4&10\\3&-1&5\end{pmatrix}=-236.
\]
The matrix represents multiplication by \(p'\) modulo \(p\) in the basis \(1,s,s^2\), and evaluation at the three distinct roots diagonalizes it.
The normalizing monomial in (1) has value one at this point.
It follows that
\[
             \left.\frac{P_{B,3}(u)}{(u-1)^3}\right|_{u=1}
                = p(2)(-236)\frac{4^3p(15/4)}{p(6)}=-14156.
\]
The monic quotient therefore has a real root greater than one.

<a id="sums"></a>
## Vanishing sums of monomials of small height

We use a consequence of [C904 v271, (2)](Yin_C_G0904_v271.md#statement).
Consider a sequence of vanishing sums of at most \(s_0\) terms \(c_i y_i\), with \(c_i\in\mathbb Q^\times\), all \(y_i\) algebraic units and \(\max_i h(y_i)\to0\).
The \(y_i\) may coincide and the coefficients may vary.
Eventually the sum vanishes separately on each class for the equivalence \(y_i/y_j\) torsion.

Indeed partition the list of occurrences into minimal nonempty vanishing subsums by removing one at a time.
Each subsum has size \(s\) between two and \(s_0\), and all pairwise quotient heights are eventually at most \(1/(16s_0^2)\).
With coefficient field \(\mathbb Q\) the cited bound gives degree at most \(\prod_{j=3}^s 64j^2\log(2j)\) for the field generated by all ratios to the first term's monomial in this subsum.
The bound is one for two terms.
All their pairwise ratios thus have bounded degree and height tending uniformly to zero.
Only finitely many such units of bounded degree and height at most one exist, since the elementary symmetric coefficients of a monic minimal polynomial of degree \(d\) are bounded in modulus by \(2^d e^d\) in this range.
A unit of height zero is torsion since all its positive powers have bounded degree and height zero and hence repeat.
Thus the ratios in each subsum are eventually torsion.
This proves the assertion, including when a class vanishes already by cancellation of equal monomials.

In particular let \(\ell\) be any additive real weight on the multiplicative group generated by the monomials or on a containing group, so \(\ell(xy)=\ell(x)+\ell(y)\).
It vanishes on torsion.
All terms of any one weight must sum to zero, with the weight assigned to \(y_i\) alone.
A weight attained at a single occurrence with nonzero coefficient is impossible.
One can first collect identical formal monomials and discard zero coefficients, or keep every occurrence throughout.
We will count occurrences in the expansion, so even a coincidence after evaluation cannot remove a term whose weight is unique.

<a id="support"></a>
## The number of coefficients of the correction

Suppose (7) fails for fixed \(K,\kappa,k\).
Take a sequence of nontorsion solutions of (2) with \(Nh(u)\to0\).
If \(b\) stays bounded along a subsequence, (3) and coprimality put every zero of \(B\) inside \(|X|<K^{1/b}\).
The coefficient bounds for a monic polynomial then leave only finitely many \(B\).
Fix one of them along a subsequence.
For bounded \(r\) there are only finitely many possible products by (1) and the polynomial for a repeated position.
Every nontorsion unit among them has positive height.
Otherwise pass to \(r\to\infty\).
In the fixed nonzero polynomial
\[
                     D_B(u,v)\prod_i(v-X_i^2)\in\mathbb Z[u,v]
\]
collect terms with identical exponents.
After \(v=u^r\) the remaining terms have distinct exponents for all sufficiently large \(r\), since the exponents have the form \(i+jr\) for distinct fixed pairs \((i,j)\).
Their monomial values have heights \(O_B((1+r)h(u))=o(1)\).
The resulting sum vanishes by (2), yet different powers of a nontorsion \(u\) have nontorsion ratio.
This contradicts the [vanishing sum argument](#sums).

We may now take \(b\to\infty\).
The zero correction gives \(G(X)=X^n\) and \(u^N=1\) in (2).
For \(A(X)=cX^a\) with \(c\ne0\), the cases \(c=\pm1\) violate coprimality since \(X^{b-a}-c\) divides both polynomials.
If \(|c|\ge2\), reduction at any rational prime \(p\mid c\) as in (8) gives \(u^N-1\in p\mathcal O_{\mathbb Q(u)}\).
For \(p\ge3\) the product of \(|\sigma(u)^N-1|\) over all \(d\) embeddings lies between \(p^d\) and \(2^d\exp(dNh(u))\), giving \(Nh(u)\ge\log(3/2)\).
For \(p=2\), the identity \(u^N=1+2v\) with \(v\) integral gives \(u^{2N}-1=4v(1+v)\).
The same norm comparison gives \(2Nh(u)\ge\log 2\).
Both differences used in the norms are nonzero by nontorsion.

Hence assume \(A(X)=\sum_{j=0}^a A_jX^j\) has at least two terms and \(a=\deg A=o(b)\).
Write \(a'<a\) for its next largest occupied exponent.
The quotient \(B/B^*\) is analytic on a neighborhood of the closed disk of radius \(K^{-1/b}\) since the zeros of \(B\) satisfy the strict bound above.
Inversion in (3) bounds its modulus there by \(1/\kappa\), with the inequality at zero following by continuity.
Since \(B^*=1-X^b A(1/X)\) and \(b-a>a\) eventually, the Taylor coefficients of \(B/B^*\) through degree \(a\) equal those of \(-A\).
Integrating the squared modulus of the convergent series on that circle eliminates the mixed terms by orthogonality and gives
\[
                \sum_{j=0}^a |A_j|^2 K^{-2j/b}\le\kappa^{-2}.          \tag{10}
\]
Every nonzero coefficient has modulus at least one, so the number of terms is bounded by \(K^2/\kappa^2\).

<a id="elimination"></a>
## Eliminating the two powers in the same fiber

Set
\[
 t=XY=u^r,\quad T=t^b=u^{br},\quad Z=X^b,\quad W=Y^b,\quad
 U=u/X,\quad V=u/Y,
 \qquad
 L_X=U A(1/X)-A(X),\quad L_Y=V A(1/Y)-A(Y).
\]
The two equations in (2) give
\[
   \frac{B(X)B(Y)}{B^*(X)B^*(Y)}=u^{2-r(b+1)},\qquad
   ZW=T.
\]
Both right sides have height \(o(1)\) since \(br h(u)\to0\).
The estimate (4) alone gives only \(h(Z),h(W)\le L\).
For comparison, the sparse height limits of [C904 v276, (1)–(4)](Yin_C_G0904_v276.md#statement) and [C904 v279, (13)](Yin_C_G0904_v279.md#relative) require small heights for every input monomial as well as the stated independence.
We use the two original fiber equations to eliminate \(Z,W\) before applying [the consequence of C904 v271](#sums).

Dividing \(F_u(X)=0\) by \(X\) and \(F_u(Y)=0\) by \(Y\) gives
\[
              Z^2+L_XZ-U=0,\qquad W^2+L_YW-V=0 .
\]
For the two roots \(Z_1,Z_2\) of the first quadratic, with multiplicity, at least one of the factors \(T^2+L_Y Z_i T-VZ_i^2\) vanishes by \(ZW=T\).
Multiply the factors, using \(Z_1+Z_2=-L_X\) and \(Z_1Z_2=-U\), to obtain
\[
  0=T^4-T^3 L_X L_Y
       -T^2(V L_X^2+U L_Y^2+2UV)
       -TUV L_X L_Y+(UV)^2.                                          \tag{11}
\]
This derivation requires no division by a difference of two roots.

The expansion of (11) has a bounded number of terms by (10).
We have \(h(T)=br h(u)=o(1)\) and
\[
 h(U),h(V)\le h(u)+L/b=o(1),\qquad
 \max_{0\le j\le a}\{h(X^{\pm j}),h(Y^{\pm j})\}\le aL/b=o(1).
\]
These estimates cover the monomials \(U X^{-j},VY^{-j}\) as well, by subadditivity.
Each monomial of (11) is a product of a bounded number of these units.
Its height tends uniformly to zero, with the integer coefficients kept outside the monomials.

<a id="weights"></a>
## The two largest weights

Choose an additive real weight on the group generated by \(u,X,Y\) with \(\ell(u)=1\).
For existence take the rational vector space on the three symbols modulo the rational span of all integer multiplicative relations.
The image of the symbol for \(u\) is nonzero, since clearing denominators in a relation killing that symbol would give a positive power of \(u\) equal to one.
Extend that image to a basis and take its coordinate functional.
It induces the required weight, which may depend on the solution.

Exchange \(X,Y\) if necessary and write
\[
          \ell(X)=s\ge r/2,\qquad \ell(Y)=r-s,\qquad
          \ell(T)=M=br,\qquad
          \ell(U)=1-s,\quad \ell(V)=1+s-r .
\]
If \(s/r\) is bounded along a subsequence, each term of (11) other than \(T^4\) has weight at most \(3M+O((a+1)r)=3M+o(M)\).
Indeed the factors other than powers of \(T\) use only a bounded number of exponents of size at most \(a+1\) on \(X,Y\) and bounded powers of \(u\).
The term of weight \(4M\) then stands alone, which [the vanishing sum argument](#sums) excludes.
Hence \(s/r\to\infty\).

For every occupied \(j\) in \(A\), the weights in \(L_X\) are \(js\) and \(1-(j+1)s\), and those in \(L_Y\) are \(j(r-s)\) and \(1+(j+1)(s-r)\).
Eventually \(1-(j+1)s<0\) for every \(j\ge0\).
In \(L_Y\) the weights \(j(r-s)\) are nonpositive and all \(1+(j+1)(s-r)\) are positive.
Thus the two largest weights in \(L_X\) are \(as,a's\), each attained once.
In \(L_Y\) they are \(1+(a+1)(s-r),1+(a'+1)(s-r)\), again each attained once.
Since \(0<s-r<s\), the two largest weights in \(L_X L_Y\) are uniquely attained and equal to
\[
               H=as+1+(a+1)(s-r),\qquad H-(a-a')(s-r).                \tag{12}
\]
The second comes from lowering only the exponent in \(L_Y\).
Its coefficient in the product is \(-A_a A_{a'}\ne0\).
For \(A=X+1\) these two weights are \(3s+1-2r\) and \(2s+1-r\).

For the remaining terms, the maximum weights in the indicated expansions are
\[
\begin{array}{c|c}
 \text{expression} & \text{maximum weight}\\ \hline
 V L_X^2 & H+ar\\
 U L_Y^2 & H+2-(a+1)r\\
 UV & 2-r\\
 UV L_X L_Y & H+2-r\\
 (UV)^2 & 4-2r .
\end{array}
\]
For example \(1+s-r+2as=H+ar\), while \(1-s+2(1+(a+1)(s-r))=H+2-(a+1)r\).
Since \(a\ge1,\ r\ge1\) and \(H\to\infty\), all occurrences outside \(T^4\) and \(-T^3L_X L_Y\) have weight at most \(2M+H+ar\) eventually.
As \(ar=o(M)\), this is strictly less than \(3M+H\).
The only way to avoid a unique largest weight is therefore \(4M=3M+H\).

Even allowing cancellation at \(H=M\), the second weight from the product in (12) gives exactly one occurrence of weight
\[
                      4M-(a-a')(s-r)>\tfrac72 M .
\]
Indeed \(H=(2a+1)(s-r)+ar+1\), so \((a-a')(s-r)\le a(s-r)<H/2\).
Every term outside the first two expressions has weight at most \(3M+ar<7M/2\) eventually.
The unique occurrence contradicts (11) by the same vanishing sum argument.
This proves (7).

<a id="trinomial"></a>
## A trinomial with a real cycle of length two

Let \(B=X^b-X-1\).
A common root of \(B\) and \(B^*=1-X^{b-1}-X^b\) would satisfy \(X^b=X+1\) and \(X^{b-1}=-X\).
Thus \(X^{b-2}=-1\) and \(X^2+X+1=0\), impossible since a cube root of unity has no power equal to \(-1\).
At every prime the two polynomials have nonzero constant and leading coefficients, so a monomial quotient would force proportionality.
The interior exponents \(1,b-1\) differ for \(b\ge3\), excluding this at every prime.
For \(R=|X|^b\ge6\),
\[
          |B(X)|\ge R-R^{1/3}-1\ge(1+2R)/5\ge |B^*(X)|/5 .
\]
The middle inequality follows from \(R^{1/3}\le R/3\) and \(R\ge6\).
Hence (7) applies with \(K=6,\ \kappa=1/5,\ k(b)=1\).

At \(u=1\) the root \(X=1\) of \(F_1\) is simple since \(F'_1(1)=2b-3\).
Also \(G(-1)=-1\).
The remaining roots occur in reciprocal pairs of distinct values, so (1) has a root at one.

Let \(\lambda\) be the unique zero of \(B\) in \((1,\infty)\), by strict increase there and the signs at one and infinity.
For \(X>\lambda\) the function
\[
 -G(X)=X^{b+1}\left(1-\frac{X+X^{b-1}}{X^b+X^{b-1}-1}\right)
\]
increases strictly from zero to infinity.
Indeed the logarithmic derivative with respect to \(\log X\) of the numerator in the fraction is at most \(b-1\), and that of the positive denominator is greater than \(b-1\).
Write \(X(v)\) for the continuous inverse at \(v>0\).

For \(s\ge1\) put \(v(s)=-G(-s)\).
When \(b\) is odd this is \(s^{b+1}(s^b-s+1)/(1-s^{b-1}+s^b)>0\) and is asymptotic to \(s^{b+1}\) at infinity.
When \(b\) is even it is \(s^{b+1}(s^b+s-1)/(1+s^{b-1}-s^b)\), positive up to the unique pole above one given by \(s^{b-1}(s-1)=1\).
In both cases \(v(1)=1\) and \(v(s)\to+\infty\) at the terminal end of this interval.
There \(s=O(v(s)^{1/(b+1)})\) and \(X(v)\sim v^{1/(b+1)}\).
The continuous function \(sX(v(s))-v(s)^r\) is positive at one and eventually negative since \(2/(b+1)<r\).
At a zero take \(X=X(v(s)),\ Y=-s,\ u=-v(s)\).
Then \(|u|^r=sX>1\), and for odd \(r\) we have \(XY=u^r\).
The distinct real points \(X,Y\) satisfy (2) and the real \(r\)-th root of \(X\) gives the claimed cycle.

<a id="limits"></a>
## What the bounds leave open

For \(B=X^b-X^a-1\) with \(1\le a\le\rho b\) and fixed \(0<\rho<1\), choose \(K_\rho\ge4\) with \(K_\rho^{\rho-1}\le1/4\).
For \(R=|X|^b\ge K_\rho\) we have \(|B(X)|\ge R-R^\rho-1\ge R/2\) and \(|B^*(X)|\le 1+2R\).
Thus (3) holds with \(\kappa=1/5\), giving (4) under the initial hypotheses.
The proof of (7) uses \(a=o(b)\) both to make the heights of the remaining monomials small and to separate the weights in (11).
The bounds on the two moduli alone leave open the effect of exponents comparable to \(b\) on the height of the product.
The factor estimates here concern the specified constructions and give no representation of arbitrary small positive measures.

## Assessment history

### Decision products-of-two-points

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:39 |
| status | proved |
| reason | I accept (1) through (7) with their separate hypotheses and the controls after R3252 and R3253. The polynomial counts distinct positions even in a multiple fiber. For the scalar family the reduction gives the required congruence and the local counts account for all torsion factors. For a correction of smaller degree the height estimate uses the uniform exterior inequality and the full prescribed function bounding that degree. The passage to total measure uses the house theorem at its recorded statement scope. These arguments require additional work when the correction has degree comparable to the main exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1024 v1](#statement) | Polynomial of pair products, integral and radial bounds, exact counts for the scalar family, sublinear corrections and trinomial examples. |
| argument | [Product polynomial](#fibers) | Order at zero, reciprocity, degree and units for the stated positions. |
| argument | [Moduli and degrees](#house) | Uniform exterior estimate and passage to total measure for one factor. |
| argument | [Reduction modulo three](#scalar) | Congruence, prime estimate and nontorsion height. |
| argument | [Multiplicity](#pairs) | Exact torsion part and simplicity of remaining pairs. |
| argument | [Special families](#controls) | Cyclotomic case and an exterior real point. |
| argument | [Minimal sums](#sums) | Bounded degree of small quotients. |
| argument | [Number of terms](#support) | Control of the correction from the hypotheses. |
| argument | [Common fiber](#elimination) | Elimination with both powers retaining their actual heights. |
| argument | [Largest weights](#weights) | Separation of the two leading contributions in the elimination. |
| argument | [Real cycle](#trinomial) | Nonmonomial reduction, torsion point and genuine two cycle. |
| argument | [Scope](#limits) | Range left outside the estimate. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle measure and natural logarithms. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root formula with multiplicity. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | Dimitrov at the recorded statement scope. |
| dependency | [C1021 v1](Yin_C_G1021_v1.md#factors) | Individual factor method. |
| dependency | [C246 v1](Yin_C_G0246_v1.md#gim+10-arbitrary-prime-scalar-transfer) | Prime estimate applied at three. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#statement) | Degree bound in a minimal subsum. |
| support | [C904 v276](Yin_C_G0904_v276.md#statement) | Comparison with a sparse height limit. |
| support | [C904 v279](Yin_C_G0904_v279.md#relative) | Comparison of the independence assumptions. |
| review | [R3252](../audits/reviews/Yin_R_G3252_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3253](../audits/reviews/Yin_R_G3253_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-products-of-two-points)
