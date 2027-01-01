---
author: Yin
---

# Mahler measure and the distribution of cyclotomic resultants in signed cyclic matrix products

<a id="origin"></a>
## A construction with a freely chosen sequence of exponents

On 1 January 2027 UTC I proposed this family as a strategy delegate for Sheng Yin and developed the following argument for [S96](../strategies/Yin_S_G0096.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a positive exterior root tending to one can belong to a factor whose total logarithmic Mahler measure tends to zero.
The matrices give integral coefficients for every choice of the exponents and put all roots in a shrinking annulus.
A progression among the exponents forces large resultants for the whole polynomial and gives an exact way to count the contribution of any one factor.

The action of \(T(X^{2^j})\) on a column gives the paired recursion in [Erd14, arXiv:1406.2233v1, §1, pp. 2–3](../audits/literature/Erd14/Yin_U001.md#erd14-u001).
This comparison concerns the matrix entries only.
The argument with a projective disk below adapts the method of [C985 v1](Yin_C_G0985_v1.md#product) to a different matrix, an even number of positions and variable exponents.
We prove the disk inclusion for these matrices directly.

<a id="statement"></a>
## The roots, the measure and the contribution of each factor

Take integers \(h\ge4\) and \(4\le L\le h\).
For \(1\le j\le 2h\) choose integer exponents and signs by
\[
 a_j=4h+2j-1\quad(1\le j\le L),\qquad
 h\le a_j\le3h\quad(L<j\le2h),\qquad
 \epsilon_j=
 \begin{cases}
  1&j\le2h-4,\\
  -1&j>2h-4.
 \end{cases}
\]
The exponents after \(L\) may repeat.
With factors in increasing order from left to right, put
\[
 T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},\qquad
 P(X)=\operatorname{tr}\left(\prod_{j=1}^{2h}T(\epsilon_j X^{a_j})\right),
 \qquad D=\sum_{j=1}^{2h}a_j .
 \tag{1}
\]
Use natural logarithms and the Haar probability normalization of [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(F(X)=c\prod_k(X-\alpha_k)\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\int_0^1\log|F(e^{2\pi i x})|\,dx
     =\log|c|+\sum_k\log\max(1,|\alpha_k|).
\]
We count roots with multiplicity, including those on the circle.

The polynomial \(P\) is monic, integral and reciprocal of degree \(D\le8h^2\), with \(P(0)=1\) and \(P(1)=-2^{h+1}\).
It has a positive real root greater than one.
Every root \(\alpha\) and every positive real root \(\beta>1\) satisfy, respectively,
\[
 \bigl|\log|\alpha|\bigr|\le\frac{\log6}{h},
 \qquad
 \frac{\log(5/3)}{3h}<\log\beta\le\frac{\log6}{h}.
 \tag{2}
\]
For \(L=h\) there are at least \(2^{h-4}\) distinct polynomials at each \(h\).

For \(1\le i\le\lfloor L/2\rfloor\) let \(v_i=a_i\), and for any monic divisor \(Q\) of \(P\) in \(\mathbb Z[X]\) put
\[
 b_i(Q)=\deg\gcd(\overline Q,\overline{\Phi}_{v_i})
 \quad\text{over }\mathbb F_2,
\]
where \(\Phi_v\) denotes the cyclotomic polynomial of order \(v\).
Write \(\nu_2\) for the dyadic valuation normalized by \(\nu_2(2)=1\).
The resultant is nonzero and satisfies
\[
 \boxed{\quad \nu_2\bigl(\operatorname{Res}(Q,\Phi_{v_i})\bigr)=i\,b_i(Q).\quad}
 \tag{3}
\]
Write \(P_{\rm nt}\) for the quotient of \(P\) by all its cyclotomic factors with their full multiplicities.
For \(2\le i\le\lfloor L/2\rfloor\) we have \(b_i(P_{\rm nt})=\varphi(v_i)\), where \(\varphi\) is Euler's totient.

For all the choices in (1), with absolute implied constants,
\[
 \boxed{\quad
 \min\left\{\frac{L^2}{h},\frac{L^4}{h^2\log(2h)}\right\}
 \ll m(P)\ll h .
 \quad}
 \tag{4}
\]
In particular a lower bound \(L\ge c\sqrt h\,(\log(2h))^{1/4}\) for fixed \(c>0\) gives a positive lower bound on \(m(P)\) depending only on \(c\).
For \(L=h\) we have \(m(P)\asymp h\) and at least a constant times \(h^2\) exterior roots.

Let \(Q\) be a monic noncyclotomic irreducible factor of \(P\) over \(\mathbb Q\), of degree \(d\).
Then
\[
 m(Q)\ge\frac{h}{20d\log6}.
 \tag{5}
\]
If \(Q(\beta)=0\) for a positive real \(\beta>1\), then for every integer \(r\ge1\),
\[
 m(Q)\ge [\mathbb Q(\beta):\mathbb Q(\beta^r)]\log\beta
       > [\mathbb Q(\beta):\mathbb Q(\beta^r)]\,\frac{\log(5/3)}{3h}.
 \tag{6}
\]
Along any sequence with \(h\to\infty\) and \(m(Q)\to0\) we have
\[
 \frac dh\longrightarrow\infty,\qquad
 \sum_{i=2}^{\lfloor L/2\rfloor}\frac{i\,b_i(Q)}{v_i}
       =o\left(h+\sqrt{d\log(2h)}\right).
 \tag{7}
\]
For \(L=h\) this implies
\[
 \sum_{\lceil h/4\rceil\le i\le\lfloor h/2\rfloor} b_i(Q)
       =o\left(h\sqrt{\log(2h)}\right).
 \tag{8}
\]

<a id="words"></a>
## Cyclic words and distinct choices of the tail

Index the rows and columns of \(T(t)\) by \(0,1\).
At the \(j\)-th position take row \(u_{j-1}\), column \(u_j\), with \(u_0=u_{2h}\).
The corresponding entry is \((-1)^{u_{j-1}u_j}(\epsilon_j X^{a_j})^{u_j}\).
Thus
\[
 P(X)=\sum_{u\in\{0,1\}^{2h}}
 (-1)^{\sum_j u_{j-1}u_j}\left(\prod_j\epsilon_j^{u_j}\right)
 X^{\sum_j a_j u_j}.
 \tag{9}
\]
Complementing every bit replaces the exponent \(s=\sum_j a_j u_j\) by \(D-s\) and changes the exponent of \(-1\) in the first sign by \(2h-2\sum_j u_j\).
The second sign is preserved because \(\prod_j\epsilon_j=1\).
All \(a_j\) are positive, so the two constant words give the unique contributions at degrees zero and \(D\), both one.
Also
\[
 D\le 4hL+L^2+3h(2h-L)=6h^2+hL+L^2\le8h^2.
\]

For \(L=h\) fix the last four exponents at \(3h\).
For each subset \(E\) of \(\{h+1,\ldots,2h-4\}\) use one copy of each element of \(E\) among the \(h-4\) remaining tail positions and fill the unused positions with \(h\).
The set of possible elements is empty when \(h=4\).
Only a single chosen bit can contribute to a positive degree below \(2h\).
On the indicated set the coefficients in (9) therefore give the indicator of \(E\), proving the count.

<a id="annulus"></a>
## A disk preserved by every matrix

The identities \(T(1)^2=2I\) and \(T(-1)^4=-4I\) give \(P(1)=-2^{h+1}\).
Since \(P(0)=1\), there is a real zero in \((0,1)\), and its reciprocal is a positive exterior root.

For \(0<|X|<6^{-1/h}\), every \(t=\epsilon_jX^{a_j}\) satisfies \(0<|t|<1/6\).
The matrix \(T(t)\) is invertible and sends the line through \((1,w)^\top\) to the line of slope \((1-tw)/(1+tw)\).
For \(|w|\le2\) the denominator is nonzero and the new slope has modulus at most \((1+2|t|)/(1-2|t|)<2\).
The same strict inclusion holds for the product and its square.
A \(2\times2\) matrix \(A\) of trace zero satisfies \(A^2=-(\det A)I\) by multiplication.
For an invertible product this would make its square fix every boundary line, a contradiction.
This excludes zeros in the indicated disk, with zero itself already excluded by \(P(0)=1\).
Reciprocity gives the first bound of (2) and hence \(m(P)\le D(\log6)/h\).

<a id="positive"></a>
## A lower bound on the positive exterior roots

Let \(0<x\le1\) with \(x^{3h}\ge3/5\).
Denote the product of the first \(2h-4\) matrices at \(x\) by \(C\), with entries now indexed by \(1,2\).
Its entries are nonnegative since each successive pair has the form
\[
 T(u)T(v)=\begin{pmatrix}1+u&(1-u)v\\1-u&(1+u)v\end{pmatrix},
 \qquad 0<u,v\le1.
\]
We have \(C_{11}>0\) and \(C_{12},C_{21}\le C_{11}\).
Indeed for \(p\ge q\ge0\), left multiplication on a column gives \((p+uq,p-uq)^\top\), and right multiplication on a row gives \((p+q,u(p-q))\).
Both preserve the inequalities between the coordinates.
Apply these facts to the first coordinate vector on each side.

The last four positions lie in the tail since \(2h-3>h\).
Write their arguments as \(-a,-b,-c,-d_0\), where \(a,b,c,d_0\in[3/5,1]\), and set \(s=(1-a)/(1+a)\), \(t=(1-c)/(1+c)\).
The product of the four matrices divided by \((1+a)(1+c)\) is
\[
 \begin{pmatrix}s&-b\\1&-sb\end{pmatrix}
 \begin{pmatrix}t&-d_0\\1&-td_0\end{pmatrix}
 = \begin{pmatrix}
 st-b & d_0(bt-s)\\
 t-sb & d_0(sbt-1)
 \end{pmatrix}.
\]
Here \(0\le s,t\le1/4\), so the lower right entry is negative and each off-diagonal entry is at most \(1/4\).
Taking the trace after left multiplication by \(C\) gives
\[
 \frac{P(x)}{(1+a)(1+c)}
 \le C_{11}\left(\frac1{16}-\frac35+\frac14+\frac14\right)<0.
\]
Thus every positive interior root is strictly smaller than \((3/5)^{1/(3h)}\).
Taking reciprocals finishes (2).

<a id="evaluation"></a>
## Evaluation at the successive odd orders

Fix \(1\le i\le\lfloor L/2\rfloor\) and put \(v=v_i\).
In a number field splitting \(P\) and \(X^v-1\), fix a valuation \(\nu\) above two with \(\nu(2)=1\).
Write a bar for reduction at this place.
The roots of \(P\) are units since \(P\) is monic with constant term one.
The \(v\)-th roots of unity reduce to distinct roots because \(v\) is odd and \(X^v-1\) remains separable.
Reduction on this group is injective and preserves the order of every element.
In particular the primitive \(v\)-th roots \(\zeta\) reduce bijectively to the roots of \(\overline\Phi_v\).

For every such \(\zeta\) we claim
\[
                         \nu(P(\zeta))=i.                              \tag{10}
\]
Matrix multiplication gives
\[
                      T(A)T(1)T(B)=2T(AB).
\]
At position \(i\) the argument is one.
For \(1\le k<i\) the indices \(i-k,i+k\) lie in the initial progression, have positive signs and satisfy \(a_{i-k}+a_{i+k}=2v\).
Applying the identity from the center outwards leaves \(2^{i-1}T(1)\) in place of positions \(1,\ldots,2i-1\).
For \(i=1\) the central matrix is already \(T(1)\).
The next position \(2i\) is still in the progression, including when \(2i=L\).
Use cyclic invariance of the trace to bring the last position immediately before \(T(1)\).
Its sign is negative, so one more multiplication gives
\[
 P(\zeta)=2^i\operatorname{tr}\left(
   T(-\zeta^{a_{2h}+a_{2i}})
   \prod_{j=2i+1}^{2h-1}T(\epsilon_j\zeta^{a_j})\right).
 \tag{11}
\]

In characteristic two the two rows of \(T(t)\) coincide.
Writing this matrix as the product of the column \((1,1)^\top\) and the row \((1,t)\) shows that the trace of any nonempty product is the product of the corresponding \(1+t\).
For \(2i<j\le L\) we have \(v<a_j<2v\), and every tail exponent is positive and less than \(v\).
The combined exponent in (11) also avoids divisibility by \(v\) since
\[
  0<h-1\le 2v-(a_{2h}+a_{2i})=4h-1-a_{2h}\le3h-1<v .
\]
Thus all the factors \(1+t\) for the residual trace in (11) are nonzero after reduction.
This proves (10).

<a id="factors"></a>
## The unique root above each primitive residue

The same trace formula in characteristic two gives
\[
                         \overline P(X)=\prod_{j=1}^{2h}(1+X^{a_j}).
\]
At \(\overline\zeta\) the only vanishing factor comes from \(j=i\).
Indeed the progression is strictly increasing with all its exponents less than \(2v\), and all tail exponents are below \(v\).
The zero is simple because \(a_i=v\) is odd.
Reducing the full linear factorization of \(P\) therefore gives exactly one root \(\alpha\) of \(P\), counted with multiplicity, satisfying \(\overline\alpha=\overline\zeta\).
Every other root has difference from \(\zeta\) of valuation zero.
It follows from (10) that
\[
                             \nu(\zeta-\alpha)=i.                        \tag{12}
\]
For a monic integral divisor \(Q\), the valuation of \(Q(\zeta)\) is \(i\) if this root belongs to \(Q\) and zero otherwise.
This accounts for repeated factors too, since a root reducing to \(\overline\zeta\) occurs only once in the entire product.
As \(\zeta\) varies, the number of occurrences in \(Q\) is \(b_i(Q)\) by separability of \(\overline\Phi_v\).
Multiplying the nonzero \(Q(\zeta)\) gives the resultant up to sign, and \(\nu\) restricts to \(\nu_2\) on rational numbers.
This proves (3).

If \(\alpha\) were a root of unity, \(\eta=\alpha/\zeta\) would be a root of unity distinct from one by (10), with \(\overline\eta=1\).
Write the order of \(\eta\) as \(2^k u\) with \(u\) odd.
The root \(\eta^{2^k}\) has odd order \(u\) and reduces to one, so injectivity on roots of odd order gives \(u=1\) and hence \(k\ge1\).
Now \(\eta^{2^{k-1}}=-1\), so \(1-\eta\) divides \(2\) in the ring of integers.
Hence \(\nu(\zeta-\alpha)=\nu(1-\eta)\le1\).
For \(i\ge2\) this contradicts (12), proving the asserted equality for \(P_{\rm nt}\).
We omit \(i=1\) when removing cyclotomic factors because the valuation bound there allows equality.

<a id="harmonic"></a>
## From the resultants to a bound on the measure

Let \(F\) be any monic divisor of \(P_{\rm nt}\) in \(\mathbb Z[X]\), of degree \(f\).
Every monic rational factor of \(P\) has integer coefficients since its coefficients are rational algebraic integers.
For every integer \(K\ge12h\) we have
\[
 (\log2)\sum_{i=2}^{\lfloor L/2\rfloor}\frac{i\,b_i(F)}{v_i}
       \le \frac{4f\log K}{K}+\frac43 K m(F).
 \tag{13}
\]
To see this, apply [C147 v6, (1)](Yin_C_G0147_v6.md#harmonic) with power \(a=1\) and \(M=6h\) to a root of each monic irreducible factor of \(F\).
Every such root is a nontorsion algebraic integer unit, and \(K\ge2M\).
The [full norm at power one](Yin_C_G0147_v6.md#places) is the absolute resultant of that irreducible factor with the cyclotomic polynomial of the indicated order.
It is a positive integer at every order, so its logarithm is nonnegative.
Summing with all factor multiplicities bounds \(\sum_{m\le6h}m^{-1}\log|\operatorname{Res}(F,\Phi_m)|\) by the right side of (13).
The selected \(v_i\) are distinct and below \(6h\).
Retaining just their contributions at two gives (13) by (3).
The case \(F=1\) gives zero on both sides.

For \(F=P_{\rm nt}\) we have \(m(F)=m(P)\), \(f\le8h^2\) and \(b_i(F)=\varphi(v_i)\) for all indices in (13).
Suppose first that \(L\ge h^{1/4}\) and \(h\) is sufficiently large.
Take \(I=\{i\in\mathbb Z:\lceil L/4\rceil\le i\le\lfloor L/2\rfloor\}\) and \(N=|I|\).
Then \(\min I\ge2\) and \(N\ge L/8\).
Among the \(N\) values of \(v_i\), any odd prime \(p\) divides at most \(N/p+1\) since the step is two.
Counting excluded multiples of the prime divisors among the residues modulo each \(v_i\) yields
\[
 \sum_{i\in I}\frac{\varphi(v_i)}{v_i}
 \ge N-\sum_{\substack{3\le p\le6h\\p\ {\rm prime}}}
                          \frac1p\left(\frac Np+1\right)
 \ge \frac N2-1-\log(6h).
\]
Here \(\sum_{k\ge3}k^{-2}\le\int_2^\infty x^{-2}\,dx=1/2\).
Since \(N\ge L/8\ge h^{1/4}/8\), we have \(N/2-1-\log(6h)\ge N/4\) for all sufficiently large \(h\).
Since \(i\ge L/4\) on \(I\), (13) gives
\[
 c_0 L^2\le\frac{32h^2\log K}{K}+\frac43 K m(P),
 \qquad c_0=\frac{\log2}{128}.
 \tag{14}
\]

Put \(B=\max\{h,h^2\log(2h)/L^2\}\) and take \(K=\lceil A B\rceil\) with an absolute constant \(A\ge12\).
Since \(B\le h^3\), we have \(K\le2A B\) and \(\log K\le4\log(2h)\) for sufficiently large \(h\) depending on \(A\).
The first term on the right of (14) is at most \(128L^2/A\).
Fix \(A\ge256/c_0\) so that this term is at most \(c_0 L^2/2\).
We obtain \(m(P)\ge 3c_0 L^2/(16A B)\), giving the lower bound in (4).

If \(L<h^{1/4}\), the minimum in (4) is at most \(1/(h\log(2h))\).
The positive exterior root in (2) already supplies the lower bound.
It also covers the bounded range of \(h\) left above after decreasing the absolute constant, since \(L^2/h\le h\).
The lower bound for \(L\ge c\sqrt h\,(\log(2h))^{1/4}\) follows by bounding the two terms in the minimum below by \(c^2\sqrt{\log(2h)}\) and \(c^4\).
For \(L=h\) the minimum equals \(h\) since \(h\ge\log(2h)\).
Each exterior root contributes at most \((\log6)/h\), giving the stated count.

<a id="individual"></a>
## Necessary conditions for an individual factor

For the factor \(Q\) in (5), write \(u_j=\log|\alpha_j|\) for the logarithmic moduli of its \(d\) roots.
The constant coefficient is a unit, so \(\sum_j u_j=0\) and \(\sum_j|u_j|=2m(Q)\).
Apply [C855 v2, part A](Yin_C_G0855_v2.md#statement) in its [unit normalization (SC17)–(SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent) to any root of \(Q\).
The bound holds at the actual degree \(d\) for every nontorsion unit, allowing a drop in degree under powers.
It counts both embeddings at every complex place.
By (2) we have
\[
             \frac1{10}\le d\sum_j u_j^2
                      \le \frac{2d\log6}{h}m(Q),
\]
which proves (5).

For a positive exterior root \(\beta\) of \(Q\), the identity embedding of \(\mathbb Q(\beta^r)\) has exactly \([\mathbb Q(\beta):\mathbb Q(\beta^r)]\) extensions to \(\mathbb Q(\beta)\).
Indeed the minimal polynomial of \(\beta\) over that subfield has this degree and has distinct roots in characteristic zero.
Its roots all have \(r\)-th power \(\beta^r\) and thus modulus \(\beta\).
Each is a root of \(Q\), so their contributions and (2) give (6).
In particular if \(m(Q)\to0\) then \(\sup_{r\ge1}[\mathbb Q(\beta):\mathbb Q(\beta^r)]=o(h)\).

For (7), the degree assertion follows from (5).
Put \(U=h+\sqrt{d\log(2h)}\) and take \(K=\lceil A U\rceil\) with any fixed \(A\ge12\) in (13) for \(F=Q\).
Since \(d\le8h^2\), we have \(\log K\le3\log(2h)\) for sufficiently large \(h\) depending on \(A\).
After division by \(U\), the right side of (13) is at most
\[
       \frac{12d\log(2h)}{A U^2}+\frac43(A+1)m(Q)
       \le \frac{12}{A}+\frac43(A+1)m(Q).
\]
Taking the upper limit along the sequence and then letting \(A\) increase proves (7).
When \(L=h\), the indices in (8) are eventually at least two and satisfy \(i/v_i\ge1/24\).
Since \(U\ll h\sqrt{\log(2h)}\), this proves (8).

<a id="limits"></a>
## Which factor contains the positive real root?

Let \(Q\) be the minimal polynomial of the least positive exterior root of \(P\).
Equations (5)–(7) apply to this particular factor.
For \(L=h\), a lower bound of order \(h\sqrt{\log(2h)}\) for its sum in (8) along all choices with \(d/h\to\infty\) would exclude positive measures tending to zero for these factors.
The evaluation in (11) determines how much each primitive residue contributes once its factor is known.
It leaves open whether the factor containing this real root must contain enough of those residues.
The complementary factors could account for the large sum in (14).
The estimate for the whole polynomial leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision dyadic-allocation-for-cyclic-products

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:14 |
| status | proved |
| reason | I accept (1) through (14) and their stated consequences after R3336 and R3339. The collapse at a primitive odd order gives an exact valuation at each residue. Its simplicity accounts for the whole valuation in one factor occurrence. The harmonic estimate gives a lower bound for the complete product, and the separate degree and power bounds give necessary conditions on a factor carrying a positive exterior root. The allocation of the primitive residue classes to that factor is still unknown. I retain the cited harmonic and squared norm inputs at their recorded verification levels. After review I joined the isolated equality sign to the opening of the last matrix in the positive root calculation, since R3336 observed a heading ambiguity in Markdown. Inserting a line break after that equality sign restores the reviewed text, whose SHA-256 is 3B2D84A13EAA03469300CA2DA9935BB84DA9F31F8430AC8D08B22CE3B8452586. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1030 v1](#statement) | Integral reciprocal products with growing variable exponents, uniform radial control, exact dyadic resultant valuations and restrictions on individual factors. |
| argument | [Integral expansion](#words) | Signs, reciprocity, exponential count and the real root. |
| argument | [Radial range](#annulus) | Action on a complex disk. |
| argument | [Positive root](#positive) | Lower bound on its logarithm. |
| argument | [Root of unity evaluation](#evaluation) | Exact collapse at an odd order. |
| argument | [Allocation](#factors) | Simplicity and assignment to a single factor. |
| argument | [Total measure](#harmonic) | Harmonic inequality and averaging of the totient ratios. |
| argument | [Individual factors](#individual) | Degree, power collisions and the sum of assigned residues. |
| argument | [Scope](#limits) | Unresolved allocation for the designated factor. |
| dependency | [Erd14](../audits/literature/Erd14/Yin_U001.md#erd14-u001) | Paired recursion for the special exponents that are powers of two. |
| dependency | [C985 v1](Yin_C_G0985_v1.md#product) | Earlier matrix method. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | Harmonic resultant inequality. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#places) | Local valuations. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Degree and radial lower bound. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Scope of the square norm comparison. |
| review | [R3336](../audits/reviews/Yin_R_G3336_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3339](../audits/reviews/Yin_R_G3339_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-dyadic-allocation-for-cyclic-products)
