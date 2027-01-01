---
author: Yin
---

# Power degrees and Mahler measure of a real root of a signed cyclic product with constant tail

<a id="origin"></a>
## The factor containing the least real root greater than one

On 1 January 2027 UTC I developed this project deduction as a research delegate for Sheng Yin on [S96](../strategies/Yin_S_G0096.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
For the [product of C1030 v1](Yin_C_G1030_v1.md#statement) with constant tail, [C1030 v2 (F)](Yin_C_G1030_v2.md#statement) excludes middle primitive residues on a shrinking sequence.
This proof draft uses the first nonzero dyadic term at both ends to constrain rotations and a sum of reciprocal valuations to bound the measure.

<a id="statement"></a>
## Bounds for the degree and the total logarithmic measure

Let \(h\ge4\) and \(h\le b\le3h\) be integers.
With the factors ordered by increasing \(j\) from left to right, put
\[
 a_j=\begin{cases}4h+2j-1&1\le j\le h,\\ b&h<j\le2h,\end{cases}
 \qquad
 \epsilon_j=\begin{cases}1&1\le j\le2h-4,\\-1&2h-4<j\le2h,\end{cases}
\]
\[
 T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},\qquad
 P(X)=\operatorname{tr}\prod_{j=1}^{2h}T(\epsilon_j X^{a_j}).
\]
Use natural logarithms and Haar probability as in [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(F(X)=c\prod_j(X-\alpha_j)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\int_0^1\log|F(e^{2\pi i x})|\,dx
   =\log|c|+\sum_j\log^+|\alpha_j|,\qquad
 \log^+ r=\log\max(1,r)\quad(r\ge0).
\]
Count multiplicities, including at zero and on the circle.

Let \(\beta\) be the least real root of \(P\) greater than one, and let \(Q\) be its monic minimal polynomial over \(\mathbb Q\).
Write \(d=\deg Q\), \(\mu=m(Q)\).
Implied constants are absolute unless indicated.

**Power degrees.**
If \(\mu\le1\), then
\[
 \bigl[\mathbb Q(\beta):\mathbb Q(\beta^n)\bigr]>1
 \ \text{for some integer }n\ge1
 \quad\Longrightarrow\quad d\ll h. \tag{A}
\]
Consequently \(\mu\gg1\) whenever any positive power loses degree.
For \(\mu\le1\) and sufficiently large \(d/h\) every positive power has degree \(d\).

**Measure.**
For every \(h,b\) as above,
\[
 \boxed{\displaystyle
 \mu\gg\frac1{1+\log^+(d/h)},\qquad
 \mu\gg\frac1{\log(2+\log\log(3h))}.} \tag{B}
\]

**Residues near the ends.**
Fix an extension of the dyadic valuation with \(\nu(2)=1\) and \(\nu(0)=+\infty\).
Bars denote reduction at this place.
For each root \(\xi\) of \(\overline Q\) let \(q=q(\xi)\) be its odd order, \(m_\xi\) its multiplicity and \(\zeta_\xi\) its lift of order \(q\).
For \(Q(\alpha)=0\) and \(\bar\alpha=\xi\), put
\[
 x_\alpha=\nu(\alpha/\zeta_\xi-1),\qquad
 \rho_\xi=\min_{\bar\alpha=\xi,\ Q(\alpha)=0}x_\alpha,\qquad
 S=\sum_{\xi}\frac1{\rho_\xi}.
\]
Each summand in \(S\) occurs once per distinct residue.
For \(1\le k\le h\), use signs \(\sigma\in\{+1,-1\}\) to denote the two ends and write
\[
 a_{+,k}=a_k=4h+2k-1,\qquad a_{-,k}=a_{h+1-k}=6h+1-2k.
\]
Let \(N_{\sigma,k}\) count the distinct \(\xi\) satisfying
\[
 m_\xi=1,\quad q>h^{1/3},\quad q\mid a_{\sigma,k},\quad
 q\nmid b,\quad q\nmid 4h-1-b,\quad q\nmid 6h+1-b .
\]
These orders can be proper divisors of \(a_{\sigma,k}\).
Put
\[
 D=\max(16,\lceil d/h\rceil),\qquad
 E=\sum_{\sigma=\pm1}\sum_{k=15}^{\min(h,D)}\frac{N_{\sigma,k}}{k},
\]
with empty sums zero.
Whenever all positive powers preserve degree, we have
\[
 S\ge\frac{h\log2}{240\mu\log6}. \tag{C}
\]
For \(\mu\le1\), irrespective of power degrees, we have
\[
 S\le E+O(h),\qquad E\ll h(1+\log^+(d/h)). \tag{D}
\]
In particular a family with \(E\le C h\) has \(\mu\gg_C1\).
Along any sequence with \(\mu\to0\), eventually
\[
 d/h\ge\exp(c_0/\mu),\qquad E\gg h/\mu \tag{E}
\]
for an absolute \(c_0>0\).
The [local formula](#ends) gives the leading residue.

<a id="inputs"></a>
## The signed word and the dyadic estimates

In the [binary expansion of C1030 v1 (9)](Yin_C_G1030_v1.md#words), the word \(u_1,\ldots,u_{2h}\), with \(u_0=u_{2h}\), contributes
\[
 (-1)^{\sum_j u_{j-1}u_j}\prod_j(\epsilon_j X^{a_j})^{u_j}.
\]
Complementation preserves both signs, since the adjacency sum changes by \(2h-2\sum_j u_j\) and \(\prod_j\epsilon_j=1\).
Thus \(P\) is reciprocal and monic with constant term one and degree \(5h^2+hb\le8h^2\).
On \(|X|=1\), every matrix divided by \(\sqrt2\) is unitary since its two columns are orthogonal with squared norms two.
Hence \(|P(X)|\le2^{h+1}\) there.
At \(1\), the identities \(T(1)^2=2I\) and \(T(-1)^4=-4I\) give \(P(1)=-2^{h+1}\).
There is a zero in \((0,1)\), so reciprocity gives the stated \(\beta\).
All roots of \(Q\) are nontorsion algebraic units, \(Q\in\mathbb Z[X]\), and \(\mu>0\).

The [annulus and norm bounds of C1030 v2 (2)](Yin_C_G1030_v2.md#roots) and [its degree estimate (C)](Yin_C_G1030_v2.md#statement) with \(J=B_0=1\) give, for every root \(\alpha\) of \(Q\),
\[
 |\log|\alpha||\le(\log6)/h,\qquad
 \mu\ge h/(20d\log6),\qquad d\ll h(1+\mu\log\log(3h)). \tag{1}
\]
The norm estimate there uses [C855 v2, Part A](Yin_C_G0855_v2.md#statement) at the original degree, allowing power collisions.
The circle bound concerns the whole product.

The [reduction in C1030 v2 (3)](Yin_C_G1030_v2.md#weights) gives
\[
 \overline P=(1+X^b)^h\prod_{j=1}^h(1+X^{a_j}).
\]
The odd-order lifts exist uniquely since \(X^q-1\) has distinct roots modulo two.
The valuation \(x_\alpha\) equals \(\nu(\alpha-\zeta_\xi)\) and is positive and finite.
By the [edge expansion in C1030 v2 (13)](Yin_C_G1030_v2.md#alphabet), some position has \(\nu(1-\alpha^{a_j})\ge1/2\).
Indeed the adjacency sign expands as a product of \(1-2u_{j-1}u_j\).
Selecting \(l>0\) edges adds \(l\) to the valuation and removes at most \(2l\) factors \(1+\epsilon_j\alpha^{a_j}\).
If each had valuation below \(1/2\), the empty selection alone would minimize the valuation.
Changing the sign in a binomial changes it by twice a unit.
For \(q\mid a_j\) with \(a_j\) odd the quotient of \(\alpha^{a_j}-1\) by \(\alpha-\zeta_\xi\) reduces to \(\xi^{a_j-1}\ne0\).
We obtain
\[
 q\nmid b\ \Longrightarrow\ x_\alpha\ge1/2,\qquad
 q\mid b\ \Longrightarrow\ \nu(1-\alpha^b)\ge1/2. \tag{2}
\]
In the second case, if a progression position supplies the bound then \(\zeta_\xi^b=1\) gives the same inequality at \(b\).

For \(q\nmid b\), list the weights
\[
 w(j,q)=\min(j-1,h-j,(q-1)/2)\qquad(1\le j\le h,\ q\mid a_j)
\]
in increasing order with repetitions.
Assign the first \(m_\xi\) entries to \(\xi\).
By [C1030 v2 (5)](Yin_C_G1030_v2.md#truncation) truncated at the smallest weight, every \(x_\alpha\) in the class is at least that weight.
Truncating above all weights bounds their assigned sum by \(\sum_{\bar\alpha=\xi}x_\alpha\) in \(Q\).

<a id="budget"></a>
## The sum of the actual valuations

Let \(V=\nu(\operatorname{Res}(Q(X),Q(X^2)))\).
The [discriminant argument in C1030 v2 (8)–(9)](Yin_C_G1030_v2.md#total) gives
\[
 V\log2\le\tfrac{3d}2\log(3d)+2(3d-1)\mu .
\]
Indeed \(Q(X)Q(X^2)\) is squarefree since the roots are simple nonzero units and a conjugacy between a root and its square would imply torsion by iteration.
Its degree is \(3d\), its measure is \(2\mu\) and its discriminant contains the square of the resultant.
The bound uses [Smy08, preprint math/0701397v2, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) with the elementary determinant proof checked there.

In a finite Galois extension of \(\mathbb Q\) containing all roots and their odd-order lifts, take a decomposition group element \(\tau\) inducing squaring on the residue field.
This uses the surjectivity in [The26b-U001, Lemma 15.114.4, Tag 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001) over \(\mathbb Z_{(2)}\) with finite residue extension, including at a ramified prime.
The local check covers the short proof only.
Since \(\tau\) is isometric and \(\tau\zeta_\xi=\zeta_\xi^2\), we have \(\nu(\alpha^2-\tau\alpha)\ge x_\alpha\).
The pairs \((\alpha,\tau\alpha)\) are distinct indexed pairs in \(\prod_{\alpha,\gamma}(\alpha^2-\gamma)\) over the roots of \(Q\), and every difference is integral.
Also, for \(q\nmid b\), all \(m_\xi m_{\xi^2}=m_\xi^2\) pairs above \((\xi,\xi^2)\) contribute at least \(1/2\) by (2).
Squaring permutes the residues with their multiplicities because \(\overline Q\) is defined over \(\mathbb F_2\).
Thus, separately,
\[
 \sum_\alpha x_\alpha\le V,\qquad
 \tfrac12\sum_{\xi:\ q\nmid b}m_\xi^2\le V,\qquad
 V\ll d\log(3h)\quad(\mu\le1). \tag{3}
\]

<a id="ends"></a>
## The first nonzero term at each end

Let \(R\ge1\) be an integer and suppose a root \(\alpha\) of \(Q\) satisfies
\[
 x_\alpha\le R,\quad q>100(R+2),\quad
 q\nmid b,\quad q\nmid4h-1-b,\quad q\nmid6h+1-b. \tag{4}
\]
There is a unique pair \((\sigma,k)\) with \(1\le k\le R+1\) and \(q\mid a_{\sigma,k}\).
In fact \(x_\alpha=k\le R\), and with \(t=\xi^{2\sigma}\), \(z=\xi^b\) we have
\[
 L_k(T)=(1+T^k)\prod_{l=1}^{k-1}(1+T^l)(1+T^{-l}),\qquad
 \boxed{\quad \overline{\frac{\alpha/\zeta_\xi-1}{2^k}}
   =\frac{1+zt^k}{(1+z)L_k(t)}.\quad} \tag{5}
\]

Existence follows from the minimum weight bound since \((q-1)/2>R\).
At most one position with \(q\mid a_j\) can have \(k\le q/20\) from either end.
Two distinct exponents from one end have nonzero difference of absolute value below \(q\).
For opposite ends,
\[
   3a_{+,k}-2a_{-,l}=6k+4l-5 \tag{6}
\]
lies strictly between zero and \(q\) when \(1\le k,l\le q/20\).
Either alternative contradicts divisibility by \(q\).
Also \(q\le6h\) since it divides a progression exponent, so (4) ensures \(2(R+1)<h\) and \(h>4\).
Every other matching position has weight at least \(q/25\) for \(q>100\).

Write \(\zeta=\zeta_\xi\), \(\Delta=\alpha/\zeta-1\).
Substitute \(X=\zeta(1+Y)\).
At \(Y=0\) a matching argument is one and equidistant neighbors within the progression have product one.
The identity \(T(A)T(1)T(B)=2T(AB)\) from [C1030 v1 (11)](Yin_C_G1030_v1.md#evaluation) therefore collapses a symmetric block of radius \(l\) about such a position to \(2^l T(1)\).

For \(\sigma=+1\) take the consecutive cyclic block \(2h,1,\ldots,2k\), using invariance of the trace under cyclic permutation.
The positions \(1,\ldots,2k-1\) collapse about \(k\).
The remaining arguments on the two sides are \(-\zeta^b\) and \(\zeta^{a_{2k}}=\zeta^{2k}\).
Thus the constant matrix is \(2^kT(-\zeta^{b+2k})\).

For \(\sigma=-1\) take \(h+1-2k,\ldots,h,h+1\).
The positions \(h+2-2k,\ldots,h\) collapse about \(h+1-k\).
The argument at \(h+1-2k\) is \(\zeta^{-2k}\) and that at \(h+1\) is \(+\zeta^b\) since \(h>4\).
The constant matrix is \(2^kT(\zeta^{b-2k})\).

Surround every other matching position by its symmetric block of radius \(R+2\).
These blocks are disjoint by spacing \(q\), since \(q\) is odd.
They miss the \(2k\) progression positions of the end block since their centers have indices from both ends exceeding \(q/20>2k+R+2\).
Each other block \(C(Y)\) has \(C(0)=2^{R+2}T(1)\).
At the actual root replace it by \(C(\Delta)/\Delta\).
This matrix is integral at the chosen place and reduces to the coefficient of \(Y\) in \(C(Y)\), since \(0<\nu(\Delta)\le R\).
The trace still vanishes, as the divisions only remove nonzero scalars.

Modulo the maximal ideal each matrix has equal rows, also over the polynomial ring in \(Y\).
Writing it as \((1,1)^{\mathsf T}v\) for a row \(v\) shows that the trace equals the row sum and row sums multiply.
Each block contains exactly one matching position.
At that position the matrix row sum has constant zero and linear coefficient one by oddness of the exponent.
Thus the linear coefficient of the block row sum is the product of the other constant row sums, all nonzero.
All positions outside the blocks have nonzero constant row sums.

Keeping the other normalized matrices fixed at \(\Delta\), expand only the end block in the vanishing trace.
The result is
\[
 0=2^k A+\Delta B+\Delta^2 C_*,\qquad
 \bar A=c_*(1+zt^k),\qquad \bar B=c_*(1+z)L_k(t),
\]
with integral \(A,B,C_*\) at the place and the same nonzero product \(c_*\) of outside row sums.
The two constant matrix signs agree after reduction.
For the linear term the interior pairs give the factors at \(t^l,t^{-l}\) and the extra progression position gives \(1+t^k\).
Here \(q\nmid b\) and \(q>2k\) imply \(\bar B\ne0\).
If \(1+zt^k=0\), then \(q\mid b+2\sigma k\), so subtracting this exponent from \(a_{\sigma,k}\) contradicts (4).
Thus \(A,B\) are units, and the quadratic remainder has valuation strictly above \(\nu(\Delta)\).
It follows that \(\nu(\Delta)=k\).
Division by \(2^k\) and reduction give (5).

<a id="rotations"></a>
## Three rotations of the local formula

Work over \(F=\overline{\mathbb F}_2\).
Let \(p\) be any odd prime, \(r\in F^\times\) of order \(p\), \(c\in\mathbb Z/p\mathbb Z\), and \(k\ge15\).
Uniformly in \(p,r,c\), only \(O(k^2)\) values \(t\in F^\times\) admit \(u,z\in F^\times\) with
\[
 u L_k(r^it)(1+r^{ci}z)=1+r^{(c+k)i}t^kz\ne0
   \qquad(i=0,1,2). \tag{7}
\]

Write \(\chi_j=(r^{ij})_{i=0}^2\) as a column, with coordinatewise multiplication for vectors.
Three such columns with distinct indices modulo \(p\) are independent by the Vandermonde determinant on \(r^j\).
Set \(M=k(k-1)/2\) and define the polynomial vector \(G\) by
\[
 G_i(t)=t^M L_k(r^it)
   =r^{-Mi}(1+r^{ki}t^k)\prod_{l=1}^{k-1}(1+r^{2li}t^{2l}).
\]
Its degree is at most \(k^2\).
At degrees \(0,2,4\) its coefficient vectors are \(\chi_{-M},\chi_{2-M},\chi_{4-M}\), independent for every odd \(p\).
For \(G^{-1}=(1/G_i)_i\), the coefficients at degrees \(j=0,2,6,8,10\) are \(\chi_{M+j}\).
Indeed through degree five the integer coefficients of \(\prod_{l=1}^5(1-y^l)^{-1}\) are \(1,1,2,3,5,7\) by finite multiplication.
Reduce modulo two and use \(y=r^{2i}t^2\), since the factor at degree \(k\) does not enter.
Use the distinct indices \(0,2,10\) modulo three and \(0,2,6\) modulo every prime \(p\ge5\).
Thus the coefficients of \(G\) through degree four and of \(G^{-1}\) through degree ten each span \(F^3\).

If \(c=0\) then (7) puts \(G(t)\) in the span of \(\chi_0,\chi_k\) since \(1+z\ne0\).
If \(c+k=0\bmod p\) then (7) puts \(G^{-1}(t)\) in the span of \(\chi_0,\chi_c\) since the right side is a common nonzero scalar.
Applying a nonzero constant functional annihilating the indicated span gives a nonzero polynomial condition of degree \(O(k^2)\), clearing the three denominators in the second case.

Now let \(c,c+k\ne0\bmod p\) and \(U=ut^{-M}\).
Equation (7) gives a linear system with one extra constraint
\[
 U G+V_*\,\chi_c G+z t^k\chi_{c+k}=\chi_0,\qquad V_*=Uz. \tag{8}
\]
Over \(F(t)\) the first two columns are independent because \(c\ne0\) and every \(G_i\ne0\).
If the coefficient determinant vanishes identically, consistency over \(F(t)\) would force the column space to be the span of \(\chi_0,\chi_{c+k}\).
This contradicts the coefficient test on \(G\).
Some augmented minor of size three is therefore a nonzero polynomial that vanishes at every consistent specialization.

If the determinant is nonzero, it has \(O(k^2)\) zeros.
Away from them all three unknowns are quotients of determinants of degree \(O(k^2)\).
Clearing denominators in \(V_*-Uz\) gives the desired polynomial provided this rational function is nonzero.

Suppose \(V_*=Uz\) in \(F(t)\).
Then \(U\ne0\), since \(\chi_0,\chi_{c+k}\) are independent.
A factor \(1+r^{ci}z\) vanishing identically would require \(1+r^{(c+k)i}t^kz=0\) as well, impossible for indeterminate \(t\).
Use the order \(v\) at \(t=0\), with \(v(0)=+\infty\).

If \(v(z)>10-k\), then
\[
 G_i^{-1}(1+r^{(c+k)i}t^kz)=U(1+r^{ci}z).
\]
Since \(G_i^{-1}\) is a unit at zero, the left vector agrees with \(G^{-1}\) through degree ten.
The right vector is in the \(F(t)\)-span of \(\chi_0,\chi_c\).
A nonzero constant functional annihilating these two columns contradicts the coefficient test for \(G^{-1}\).

If \(v(z)\le10-k\), put \(w=1/z\) and \(\ell=\min(v(w),k)\ge k-10\ge5\).
Then
\[
 U G_i=\frac{r^{-ci}w+r^{ki}t^k}{1+r^{-ci}w}
   =r^{-ci}w+r^{ki}t^k+O(t^{2\ell}).
\]
The minimum order of these coordinates is \(\ell\), including when \(v(w)=k\), by independence of \(\chi_{-c},\chi_k\).
It follows that \(v(U)=\ell\).
After division by \(U\), any nonzero constant functional annihilating \(\chi_{-c},\chi_k\) takes \(G\) to a series of order at least \(\ell>4\).
This contradicts the coefficient test for \(G\), proving the bound for (7).

<a id="powers"></a>
## Why a loss at any power bounds the degree

Consider any sequence with \(\mu\le1\) and \(d/h\to\infty\).
Then \(h\to\infty\) since \(d\le8h^2\).
Set \(H=\lceil\log^2(3h)\rceil\).
We show that all but \(o(d)\) roots of \(Q\) have simple residues satisfying (4) with \(R=H\), \(q>h^{1/3}\) and \(15\le k\le H\).

First, (3) discards \(O(d\log(3h)/H)=o(d)\) roots of valuation \(x_\alpha>H\).
There are at most \(\sum_{q\le h^{1/3}}q=O(h^{2/3})\) distinct residues with \(q\le h^{1/3}\) and \(q\nmid b\).
By (3) and Cauchy–Schwarz they account for \(O(h^{1/3}\sqrt{d\log(3h)})=o(d)\) roots.

For each positive integer \(n\le6h\) use [C147 v6 (1)](Yin_C_G0147_v6.md#harmonic) with power \(n\), order cutoff one and integer \(K\ge2\).
All roots are nontorsion units, so
\[
 R_n=\left|\prod_{Q(\alpha)=0}(\alpha^n-1)\right|\ge1,\qquad
 \log R_n\le \frac{4d\log K}{K}+\frac43 n\mu K .
\]
The product includes every embedding of the original degree, as checked in [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding).
Since \(h\mu/d\to0\), fixing \(K\) before taking the upper limit and then increasing \(K\) gives \(\log R_n=o(d)\) uniformly.
Apply this to \(b,4h-1-b,6h+1-b\) and the first fourteen exponents from each end.
These are in \([1,6h]\) for large \(h\).
By (2) a root with \(q\mid b\) contributes at least \(1/2\) to \(\nu(R_b)\).
For \(q\nmid b\) and \(q\mid n\), we have \(\nu(\alpha^n-1)\ge x_\alpha\ge1/2\).
Since \(\nu(R_n)\log2\le\log R_n\), this fixed list discards \(o(d)\) roots.

For all sufficiently large \(h\), \(h^{1/3}>100(H+2)\).
The remaining roots satisfy (4) and hence (5), with \(15\le k\le H\).
For a class of order \(q>h^{1/3}\) meeting these conditions, every assigned weight after the first is at least \(q/25\) by the separation in (6) and the comparison at one end.
If \(m_\xi\ge2\), these weights total at least \(m_\xi q/50\).
By (3) the repeated classes still present account for \(O(d\log(3h)/h^{1/3})=o(d)\) roots, counting even the discarded members of those classes.

Suppose along a subsequence some integer \(n\ge1\), allowed to vary, gives \(e=[\mathbb Q(\beta):\mathbb Q(\beta^n)]>1\).
Over \(L=\mathbb Q(\beta^n)\) the conjugates of \(\beta\) are \(\beta\) times \(n\)-th roots of unity.
Their product belongs to \(L\subset\mathbb R\), so it equals \(\pm\beta^e\).
Thus \(\beta^e\in L\) and the degree-\(e\) minimal polynomial over \(L\) is \(X^e-\beta^e\).
For any prime \(p\mid e\) all \(p\) rotations of \(\beta\) are conjugates.
The same holds for each root by transitivity, since conjugation permutes the \(p\)-th roots of unity.
Consequently multiplication by a fixed primitive \(p\)-th root \(\omega\) permutes all roots of \(Q\).
This includes composite \(n\).

For \(p=2\), opposite roots have the same residue, contradicting the existence of a simple class.
For odd \(p\) the reduction \(\bar\omega\) has order \(p\).
In each orbit of \(p\) roots at most one residue has order prime to \(p\), since the ratio of two different residues in the orbit has order \(p\).
Hence at least \((1-1/p)d-o(d)\) of the simple roots retained above have \(p\mid q\), forcing \(p\mid a_{\sigma,k}\).
If \(p>2(H+1)\), at most one position from each end in this range is possible by the step two.
Together these supply at most \(12h\) simple residues, a contradiction for large \(h\).

Thus \(p\le2(H+1)\).
For \(d-o(d)\) choices of \(\alpha\), all three roots \(\omega^i\alpha\), \(0\le i\le2\), belong to the retained set by the permutation property.
Their residue orders have common divisor at least \(q(\bar\alpha)/p\), since their residues have the same \(p\)-th power of order \(q(\bar\alpha)/\gcd(p,q(\bar\alpha))\).
This exceeds \(10(H+1)\) for large \(h\).
By (6) and the differences at each end the three matching pairs \((\sigma,k)\) coincide.
Their odd-order lifts are \(\omega^i\zeta_{\bar\alpha}\), so their normalized leading residues in (5) are equal.
Taking \(r=\bar\omega^{2\sigma}\) and \(r^c=\bar\omega^b\) gives exactly (7).

For each fixed end and \(k\), the map \(\xi\mapsto\xi^{2\sigma}\) is injective on nonzero residues, and \(r,c\) are fixed by the end, \(b\) and \(\omega\).
The bound for (7) permits only \(O(H^3)\) such simple roots in total.
This contradicts \(d/h\to\infty\).
Unbounded ratios \(d/h\) among the inputs with a power loss and \(\mu\le1\) would give just such a sequence, proving (A).
The lower bound in (1) gives the uniform gap on that subfamily, with \(\mu>1\) covered directly.

<a id="radical"></a>
## A square root at two consecutive powers

Assume now that every positive power of \(\beta\) has degree \(d\).
Put
\[
 A_n(X)=\prod_{Q(\alpha)=0}(1-\alpha^nX),\qquad
 f(X)=\sqrt{A_8(X)/A_4(X)}=\sum_{j\ge0}f_jX^j,\qquad f_0=1 .
\]
This is the ratio in [C858 v4 (2)](Yin_C_G0858_v4.md#construction) with root order two, \(J=2,T=3\).
We adapt its [shifted determinant argument](Yin_C_G0858_v4.md#rank-proof).
[R1497](../audits/reviews/Yin_R_G1497_v1.md#finding) identifies its own candidate by SHA-256 beginning E54C14F3.
The text before the assessment history in the current file, with one final LF, has a different digest beginning 6C6DFF95.
We derive the required facts here, including repeated residues and approximants over a splitting field.

The \(A_n\) are integral by symmetry.
Both powered lists are simple full orbits.
Any intersection would identify them, impossible since the maximum moduli differ.
Thus \(f\) is nonrational because its square has simple zeros.
The congruence and integrality mechanism is that of [Dim19, arXiv:1912.12545v1, Lemma 2.1 and Proposition 2.2, pp. 3–4](../literature/pdf/Dim19.pdf#page=3), with reversed coefficients and one further squaring.
Indeed \(A_{2n}(X^2)=A_n(X)A_n(-X)\).
Writing \(A_n(X)=B(X^2)+XC(X^2)\) gives \(A_{2n}=B^2-XC^2\).
This operation fixes its input modulo two.
For inputs congruent modulo \(2^s\), \(s\ge1\), the sums of corresponding parts are even, giving differences of squares divisible by \(2^{s+1}\).
Thus \(A_2\equiv A_1\bmod2\), \(A_4\equiv A_2\bmod4\) and \(A_8\equiv A_4\bmod8\).
Writing \(A_8/A_4=1+4Z\) with \(Z\in X\mathbb Z[[X]]\), solve \(Y+Y^2=Z\) recursively with zero constant term to obtain \(f=1+2Y\in\mathbb Z[[X]]\).

<a id="blocks"></a>
## One denominator per distinct residue

Work over a finite extension of \(\mathbb Q_2\) containing all roots and their lifts, with valuation ring \(\mathcal O\).
For \(n=4,8\) group the factors of \(A_n\) into
\[
 B_{n,\eta}(X)=\prod_{\bar\alpha^n=\eta}(1-\alpha^nX).
\]
Since squaring permutes the residues with their multiplicities, each block reduces to \((1-\eta X)^{m_\eta}\) and has degree \(m_\eta\).
The reductions for different \(\eta\) are coprime.

In fact \(B_{8,\eta}-B_{4,\eta}\in8\mathcal O[X]\) for every \(\eta\).
Otherwise let \(\pi\) be a coefficient of least valuation among all these differences, so \(0<\nu(\pi)<3\).
Expand the difference of the two products, divide by \(\pi\) and reduce.
Terms with at least two differences vanish and the left side vanishes by the global congruence.
Reducing the resulting linear relation modulo \((1-\eta X)^{m_\eta}\) shows that the reduction of \((B_{8,\eta}-B_{4,\eta})/\pi\) is divisible by this polynomial.
Its degree is at most \(m_\eta\) and its constant coefficient is zero, so it vanishes.
This holds for every block, contradicting the choice of \(\pi\).

Put \(\theta=\zeta_\eta\), \(y=X/(1-\theta X)\) and
\[
 C_{n,\eta}(y)=(1+\theta y)^{m_\eta}B_{n,\eta}(y/(1+\theta y))
   =\prod_{\bar\alpha^n=\eta}(1-(\alpha^n-\theta)y).
\]
Thus \(C_{8,\eta}\equiv C_{4,\eta}\bmod8\) and \(B_{8,\eta}/B_{4,\eta}=C_{8,\eta}/C_{4,\eta}\) under the substitution because the block degrees agree.
Write \(\delta_\eta=\min(\rho_{\eta^{1/4}},\rho_{\eta^{1/8}})\), using the unique inverse powers in the residue field.
Since \(\theta=\zeta_{\bar\alpha}^n\) in each factor, \(\nu(\alpha^n-\theta)\ge\delta_\eta\).
The coefficient of \(y^j\) in either polynomial or its formal inverse has valuation at least \(j\delta_\eta\), by multiplication of linear factors or geometric series.
Consequently in \(Z_\eta=C_{8,\eta}/C_{4,\eta}-1\) the constant is zero and each coefficient at \(j\ge1\) has valuation at least \(\max(3,j\delta_\eta)\).
In the normalized square root of \(1+Z_\eta\) the bound is \(j\delta_\eta/3\).
Indeed \(\nu\binom{1/2}{l}=-l-\nu(l!)\ge-2l\) by counting multiples of powers of two.
For degrees \(j_1+\cdots+j_l=j\) use \(\max(3,j_i\delta_\eta)-2\ge j_i\delta_\eta/3\) on each factor.

For each integer \(s\ge1\) truncate that square root at degree \(M_\eta=\lceil3s/\delta_\eta\rceil-1\).
Substitution of \(y\) preserves the error ideal \(2^s\mathcal O[[X]]\) and gives numerator and denominator degrees at most \(M_\eta\) over the denominator \((1-\theta X)^{M_\eta}\).
The exact square roots multiply to \(f\) by uniqueness with constant one.
All factors are integral, so the approximations multiply to \(F_s\equiv f\bmod 2^s\mathcal O[[X]]\) with denominator constant one and both degrees bounded by
\[
   \sum_\eta M_\eta\le3s\sum_\eta\delta_\eta^{-1}\le6sS. \tag{9}
\]
The last inequality bounds each maximum of two reciprocals by their sum and uses the two permutations of the residues.

<a id="hankel"></a>
## Valuations of the shifted determinants

Let \(H_N=(f_{i+j+1})_{0\le i,j<N}\), \(\Delta_N=\det H_N\), \(\Delta_0=1\).
We use the [formal matrix convention of BR10, Chapter 2, §1, pp. 30–31](../audits/literature/BR10/Yin_U002.md#formal-hankel-rank) applied to \((f-1)/X\).
If \(F_s=A/B\) with both degrees at most \(m\) and \(B(0)=1\), every shifted column \(j\ge m\) is a combination of the preceding \(m\) columns, since \(i+j+1>m\) for \(i\ge0\) in the coefficient equation \(BF_s=A\).
For \(m=0\) the shifted matrix vanishes.
Thus its rank over the extension field is at most \(6sS\), including polynomial parts.

Diagonalize \(H_N\) over \(\mathbb Z_2\) by choosing an entry of least valuation, clearing its row and column by integral invertible operations and repeating.
For the invariant factor convention see [Hun74, §IV.6, p. 225](../audits/literature/Hun74/Yin_U005.md#torsion-and-invariants).
Write \(e_i\) for the diagonal valuations, including \(+\infty\) for zeros.
Apply the same operations to the corresponding matrix of \(F_s\).
It agrees with the diagonal matrix modulo \(2^s\mathcal O\).
On the principal submatrix with \(e_i<s\), divide each row by the corresponding nonzero diagonal entry of the exact matrix.
The result reduces to the identity modulo the maximal ideal of \(\mathcal O\), so this submatrix has full rank.
Thus \(\#\{i:e_i<s\}\le6sS\) without any descent of the approximants.
Summing the complementary counts gives
\[
 \nu(\Delta_N)\ge\sum_{s\ge1}(N-6sS)_+,\qquad
 \liminf_{N\to\infty}\frac{\nu(\Delta_N)}{N^2}\ge\frac1{12S}. \tag{10}
\]
Here \(a_+=\max(a,0)\) and the sum through \(\lfloor N/(6S)\rfloor\) is \(N^2/(12S)+O(N)\) for fixed input.

There are arbitrarily large \(N\) with \(\Delta_N\ne0\).
This is [BNZ22, arXiv:2205.02145v3, §2.2, pp. 4–6, Corollary 2.3](../literature/pdf/BNZ22.pdf#page=6) over \(\mathbb Q\) at index \(N-1\) for the nonzero nonrational series \((f-1)/X\).
For a direct proof let \(\mathcal L(X^i)=f_{i+1}\) and use the form \(\mathcal L(AB)\).
From \(\Delta_n\ne0\) solve for a monic polynomial \(R\) of degree \(n\) orthogonal to the powers below \(n\).
There is a least \(j\ge n\) with \(\mathcal L(X^jR)\ne0\), since otherwise the coefficients satisfy a recurrence giving rationality.
Use the powers below \(n\) followed by \(R,XR,\ldots,X^{j-n}R\) as a monic triangular basis through degree \(j\).
The cross terms vanish by the choice of \(j\).
The last block has entries zero for index sums below \(j-n\) and constant nonzero antidiagonal \(\mathcal L(X^jR)\) by monicity.
Thus \(\Delta_{j+1}\ne0\), giving the assertion from \(n=0\).

<a id="complex"></a>
## The complex bound for the same determinants

Use the [common disk and contour calculation of C855 v2, SC1–SC7](Yin_C_G0855_v2.md#argument) with the actual endpoints \(\alpha^4,\alpha^8\).
The geometric inputs use the capacity and transfinite diameter conventions of [Dim19, arXiv:1912.12545v1, §§3–4, pp. 12–15](../literature/pdf/Dim19.pdf#page=12) at the [inspection scope of C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces).

Adjoin to the closed unit disk a radial segment from the circle to each of those endpoints of modulus greater than one, giving a compact set \(K\).
The disk with one segment of outer radius \(e^v\) has logarithmic capacity \(\cosh^2(v/2)\).
Indeed after rotation \(z+1/z\) sends its exterior to the complement of \([-2,e^v+e^{-v}]\) with leading coefficient one at infinity, and the interval has capacity one quarter of its length.
As in SC2 let \(g_0,g_i,g\) be the exterior Green functions at infinity for the disk, each single addition of outer radius \(e^{v_i}\), and \(K\), respectively.
Each \(g_0-g_i\) is nonnegative by the maximum principle, with removable singularity at infinity.
On the boundary some \(g_i\) vanishes along with \(g\), so \(\sum_i(g_0-g_i)\ge g_0-g\).
The circle and slit boundaries are regular as in SC2, including coincident directions.
The maximum principle and \(g(z)=\log|z|-\log\operatorname{cap}K+o(1)\) give
\[
 \log\operatorname{cap}K
 \le\sum_i2\log\cosh(v_i/2)
 \le\frac{4^2+8^2}{4}\sum_{Q(\alpha)=0}(\log^+|\alpha|)^2
 \le\frac{20\mu\log6}{h}. \tag{11}
\]
The middle step uses \(\log\cosh x\le x^2/2\) and counts both powers of every exterior root.
The final step uses (1).

The exterior on the sphere is simply connected by radial contraction after inversion.
All branch endpoints lie in \(K\), and the ratio at infinity equals one, so \(f(1/z)\) extends there as the branch based at infinity.
On an enclosing positively oriented analytic Jordan curve \(\Gamma\) in this exterior the coefficient integral for \(f_{j+1}\) uses \(f(1/z)z^j\,dz/(2\pi i)\).
Expanding the two Vandermonde determinants and permuting the variables gives
\[
 \Delta_N=\frac{1}{N!(2\pi i)^N}
 \int_{\Gamma^N}\prod_{i=1}^N f(1/z_i)
   \prod_{i<j}(z_j-z_i)^2\,dz_1\cdots dz_N .
\]
This is the expansion in SC6, also [Andréief's formula, For19, p. 2, (1.7)](../audits/literature/For19/readme.md#edition) after parametrization, cited for attribution.
Each of the \(N!\) choices of the first permutation gives the same determinant after relabeling.
With \(A_\Gamma=\operatorname{length}(\Gamma)\sup_\Gamma |f(1/z)|/(2\pi)\), the bound is \(A_\Gamma^N/N!\) times the maximum squared Vandermonde on \(\Gamma^N\).
The latter maximum to the power \(1/(N(N-1))\) tends to \(\operatorname{cap}\Gamma\) by the transfinite diameter identity.
As in SC7, take the image of \(|w|=a>1\) under the normalized exterior map onto the exterior of \(K\).
The leading coefficient gives \(\operatorname{cap}\Gamma=a\operatorname{cap}K\).
First let \(N\to\infty\) at fixed \(Q,\Gamma\), then \(a\downarrow1\), obtaining
\[
 \limsup_{N\to\infty}N^{-2}\log|\Delta_N|\le\log\operatorname{cap}K
\]
with \(\log0=-\infty\).
Along the unbounded nonzero subsequence, integrality gives \(\log|\Delta_N|\ge\nu(\Delta_N)\log2\).
Equations (10) and (11) now prove (C).

<a id="harmonic"></a>
## Bounding the sum over distinct residues

Assume \(\mu\le1\), so (1) gives \(D\ll1+\log\log(3h)\).
The classes with \(\rho_\xi>D\) contribute at most \(d/D\le h\) to \(S\).
Write \(b=2^e b_0\) with \(b_0\) odd.
For \(q\mid b\), (2) implies \(x_\alpha\ge2^{-e-1}\).
Indeed a smaller value is unchanged by raising \(\alpha/\zeta_\xi\) to the odd power \(b_0\) in the difference from one, and then doubles at each of the \(e\) squarings because the incoming valuation is below one.
This would give \(\nu(\alpha^b-1)<1/2\).
There are at most \(b_0\) such distinct residues, so they cost at most \(2b\).

All remaining terms are at most two by (2).
Orders \(q\le h^{1/3}\) therefore cost \(O(h^{2/3})\).
The orders dividing \(4h-1-b\) or \(6h+1-b\), or an exponent within the first fourteen positions from either end, cost \(O(h)\) since each exponent has at most \(6h\) distinct roots of unity.
For large \(h\) we have \(h^{1/3}>100(D+2)\).
Choose a root attaining each remaining minimum and use (4)–(5) with \(R=D\).
Then \(\rho_\xi=k\) with \(15\le k\le D\).
The repeated classes cost
\[
 O(d\log(3h)/h^{1/3})=o(h)
\]
by the second weight estimate in the [power argument](#powers), (3) and the upper bound on \(D\).
Each simple class contributes \(1/k\) to \(E\).
Since \(N_{\sigma,k}\le a_{\sigma,k}\le6h\), summing gives (D).
For bounded \(h\), use \(S\le 2b+2d\) and \(d\le8h^2\).

<a id="limits"></a>
## What remains for the real root

For \(\mu\le1\), (C) and (D) give the first bound of (B) when all degrees are preserved, and (A) with (1) covers a degree loss.
In this range (1) gives \(1+\log^+(d/h)\ll\log(2+\log\log(3h))\), hence the second bound.
For \(\mu>1\) both bounds follow directly.
The same reasoning gives the assertion for \(E\le Ch\).
If \(\mu\to0\), (A) and (1) eventually give preservation of all power degrees.
Then (B) gives the exponential lower bound in (E) after decreasing \(c_0\), and (C) absorbs the \(O(h)\) term in (D) to give the other bound in (E).

The absence of middle primitive residues in [C1030 v2 (F)](Yin_C_G1030_v2.md#statement) leaves these endpoint contributions possible.
Inversion of \(t,z\) together preserves the right side of (5), so inversion alone gives no conflicting first term.
A uniform bound \(E\ll h\) for the stated factors with \(\mu\le1\) and preserved degrees would exclude shrinking measures in this family.
The count by \(6h\) at each position still costs a harmonic sum up to \(D\), and (1) retains its factor \(\log\log(3h)\) multiplying \(\mu\).
Neither that endpoint bound nor either alternative of the unrestricted Lehmer problem follows here.

## Assessment history

### Decision constant-tail-and-reciprocal-valuations

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:58 |
| status | proved |
| reason | I accept (A) through (E) after R3355 and R3358, with the separate hypotheses on (C) and (D). The disjoint symmetric blocks permit the first nonzero term even when the progression has several occurrences of the same residue. The three rotations use different reciprocal coefficients at the prime three. The bound for repeated residues in the determinant argument requires only one approximation per residue and the comparison of the nonzero invariant factors after extension. The proof and both reviews check the required C858 v4 arguments directly despite the R1497 digest discrepancy. The logarithm in (B) still permits shrinking measure. A uniform estimate of the weighted endpoint sum remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1030 v3](#statement) | Uniform gap after any loss of power degree and a harmonic lower bound for the factor of the least exterior positive root of the constant tail family. |
| argument | [Signed word](#inputs) | Root range and dyadic assignments. |
| argument | [Valuation sum](#budget) | Residue Frobenius and resultant. |
| argument | [Endpoint expansion](#ends) | Symmetric blocks and the first coefficient. |
| argument | [Three rotations](#rotations) | Finite solution bound over the residue field. |
| argument | [Power degrees](#powers) | Rotation orbits and the degree obstruction. |
| argument | [Square root](#radical) | Integral germ from two powers. |
| argument | [Local blocks](#blocks) | Approximation at one residue at a time. |
| argument | [Shifted determinants](#hankel) | Valuation lower bound after extension. |
| argument | [Complex contour](#complex) | Upper bound for the same determinants. |
| argument | [Endpoint cost](#harmonic) | Restriction on the sum of reciprocal valuations. |
| argument | [Scope](#limits) | Unremoved logarithmic loss. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#statement) | Family and comparison with the complete polynomial. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Degree and radial lower bound. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant and separation estimates. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | Harmonic resultant inequality. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#statement) | Constant tail within the family. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#words) | Binary word expansion. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#roots) | Radial and real estimates. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#weights) | Assignment of weights. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#alphabet) | Bounded delay set. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#truncation) | Repeated reductions. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#total) | Total dyadic weight. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting residue Frobenius. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#evaluation) | Collapse of the signed matrices. |
| dependency | [C858 v4](Yin_C_G0858_v4.md#construction) | Integral germ, rederived here. |
| dependency | [C858 v4](Yin_C_G0858_v4.md#rank-proof) | Rank comparison, rederived here. |
| dependency | [../audits/literature/BR10/Yin_U002.md](../audits/literature/BR10/Yin_U002.md#formal-hankel-rank) | Shifted Hankel convention. |
| dependency | [../audits/literature/Hun74/Yin_U005.md](../audits/literature/Hun74/Yin_U005.md#torsion-and-invariants) | Invariant factor convention. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and analytic evidence. |
| dependency | [Dim19](../literature/pdf/Dim19.pdf#page=3) | Congruence and integral square root at the scope used here. |
| dependency | [Dim19](../literature/pdf/Dim19.pdf#page=12) | Capacity conventions and slit calculation. |
| dependency | [BNZ22](../literature/pdf/BNZ22.pdf#page=6) | Eventual vanishing implies rationality. |
| support | [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding) | Full list of embeddings. |
| support | [R1497](../audits/reviews/Yin_R_G1497_v1.md#finding) | Historical digest and scope. |
| support | [../audits/literature/For19/readme.md](../audits/literature/For19/readme.md#edition) | Attribution of the integrated determinant. |
| review | [R3355](../audits/reviews/Yin_R_G3355_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3358](../audits/reviews/Yin_R_G3358_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-constant-tail-and-reciprocal-valuations)
