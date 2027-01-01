---
author: Yin
---

# A uniform Mahler measure bound for the least real exterior root of a signed cyclic product with constant tail

<a id="origin"></a>
## From the harmonic sum to a count of residues

On 1 January 2027 UTC I developed this project deduction as a research delegate for Sheng Yin on [S96](../strategies/Yin_S_G0096.md#allocation) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
For a constant tail the [criterion of C1030 v3](Yin_C_G1030_v3.md#statement) asks for control of a harmonic sum over the positions near both ends of a progression.
This proof draft bounds the corresponding unweighted count.
The trace equation gives a congruence to high precision at each selected position.
We construct one integer polynomial satisfying the resulting divisibility conditions together, then use other residues of the same factor to prove that the polynomial has nonzero norm.
This permits a single estimate of its size at the complex embeddings.

<a id="statement"></a>
## The endpoint count and the gap for the specified factor

Let \(h\ge4\) and \(h\le b\le3h\) be integers.
Use the [signed product of C1030 v1](Yin_C_G1030_v1.md#statement) with initial length \(h\) and constant tail exponent \(b\).
In increasing order from left to right put
\[
 a_j=\begin{cases}4h+2j-1&1\le j\le h,\\ b&h<j\le2h,\end{cases}
 \qquad
 \epsilon_j=\begin{cases}1&1\le j\le2h-4,\\-1&2h-4<j\le2h,\end{cases}
\]
\[
 T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},\qquad
 P(X)=\operatorname{tr}\prod_{j=1}^{2h}T(\epsilon_j X^{a_j}).
\]
Use natural logarithms and the Haar probability normalization of [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(F(X)=c_F\prod_i(X-\alpha_i)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\int_0^1\log|F(e^{2\pi i x})|\,dx
 =\log|c_F|+\sum_i\log\max(1,|\alpha_i|).
\]
Count all roots with multiplicity, including zeros and circle roots.

Let \(\beta\) be the least real root of \(P\) greater than one, \(Q\) its monic minimal polynomial over \(\mathbb Q\), \(d=\deg Q\) and \(\mu=m(Q)\).
The [signed word calculation of C1030 v3](Yin_C_G1030_v3.md#inputs) gives monicity, reciprocity, \(P(0)=1\), \(P(1)=-2^{h+1}\) and \(\deg P=5h^2+hb\le8h^2\).
Thus \(\beta\) exists and the roots of \(Q\in\mathbb Z[X]\) are nontorsion algebraic units.

Fix a dyadic valuation on \(\overline{\mathbb Q}\) normalized by \(\nu(2)=1\) and \(\nu(0)=+\infty\).
Bars denote reduction.
For a root \(\xi\) of \(\overline Q\) let \(q=q(\xi)\) be its odd multiplicative order and \(m_\xi\) its multiplicity in \(\overline Q\).
Write
\[
 D=\max(16,\lceil d/h\rceil),\qquad
 n_{+,k}=a_k=4h+2k-1,\qquad n_{-,k}=a_{h+1-k}=6h+1-2k
 \quad(1\le k\le h).
\]
As in v3, \(N_{\sigma,k}\) counts distinct \(\xi\) for which
\[
 m_\xi=1,\quad q>h^{1/3},\quad q\mid n_{\sigma,k},\quad
 q\nmid b,\quad q\nmid4h-1-b,\quad q\nmid6h+1-b. \tag{1}
\]
Proper divisors of \(n_{\sigma,k}\) are included.
Define the two sums, with empty sums zero, by
\[
 M=\sum_{\sigma=\pm1}\sum_{k=15}^{\min(h,D)}N_{\sigma,k},
 \qquad
 E=\sum_{\sigma=\pm1}\sum_{k=15}^{\min(h,D)}\frac{N_{\sigma,k}}{k}.
\]
There are absolute constants \(C>0\) and \(c_0>0\) such that
\[
 \boxed{\quad \mu\le1\ \Longrightarrow\ M\le Ch,\qquad
  \mu\ge c_0\ \text{for all the stated }h,b.\quad} \tag{2}
\]
In particular \(E\le Ch/15\) when \(\mu\le1\).
All implied constants in the proof are absolute.

<a id="residues"></a>
## Simple residues over a longer interval

Suppose the first assertion of (2) fails and take a sequence with \(M/h\to\infty\) and \(\mu\le1\).
Each \(N_{\sigma,k}\le n_{\sigma,k}\le6h\), so \(D\to\infty\), \(d/h\to\infty\) and \(h\to\infty\).
By [C1030 v2 (C)](Yin_C_G1030_v2.md#statement) with one progression and one remaining delay, we have
\[
 d\asymp hD,\qquad D\ll1+\log\log(3h).
 \tag{3}
\]
Put \(H=\lceil(\log(3h))^2\rceil\).
Every fixed power of \(D\) is \(o(H)\) and every fixed power of \(H\) is \(o(h)\).
In what follows take sufficiently late members of this sequence.

We use the [simple residues in the proof of C1030 v3 (A)](Yin_C_G1030_v3.md#powers).
We detail the count since the range \(15\le k\le H\) will ensure nonvanishing for an auxiliary polynomial constructed using only \(15\le k\le D\).
Let \(\zeta_\xi\) be the unique lift of \(\xi\) of order \(q\), using separability of \(X^q-1\) modulo two.
For each root \(\alpha\) of \(Q\) above \(\xi\) put \(x_\alpha=\nu(\alpha/\zeta_\xi-1)\).
The [valuation bounds of v3 (2)](Yin_C_G1030_v3.md#inputs) and [v3 (3)](Yin_C_G1030_v3.md#budget) give
\[
 \begin{aligned}
 &q\nmid b\ \Longrightarrow\ x_\alpha\ge1/2,\qquad
 q\mid b\ \Longrightarrow\ \nu(1-\alpha^b)\ge1/2,\\
 &\sum_\alpha x_\alpha+\sum_{\xi:\ q\nmid b}m_\xi^2\ll d\log(3h).
 \end{aligned} \tag{4}
\]
These estimates allow ramification and count all roots of \(Q\) over the chosen place.
The second line uses v3's lift of residue Frobenius at the scope of [The26b-U001, Tag 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001), with its short proof checked there.

The roots with \(x_\alpha>H\) number \(O(d\log(3h)/H)=o(d)\).
There are at most \(\sum_{q\le h^{1/3}}q=O(h^{2/3})\) distinct residues of small order.
Among them those with \(q\nmid b\) account for \(O(h^{1/3}\sqrt{d\log(3h)})=o(d)\) roots by (4) and Cauchy–Schwarz.
For \(1\le n\le6h\) use [C147 v6 (1)](Yin_C_G0147_v6.md#harmonic) at power \(n\), order cutoff one and any integer \(K\ge2\).
The positive integer \(R_n=|\prod_{Q(\alpha)=0}(\alpha^n-1)|\) satisfies
\[
 d^{-1}\log R_n\le 4\log K/K+8Kh\mu/d .
\]
This uses every original embedding, including coincident powers, as in [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding).
Taking the upper limit for fixed \(K\) and then increasing \(K\) gives \(\log R_n=o(d)\) uniformly.
Apply this to \(b,4h-1-b,6h+1-b\) and the first fourteen exponents from each end.
All these integers are in \([1,6h]\).
For \(q\mid b\) use (4) at \(b\).
For \(q\nmid b\) and \(q\mid n\) we have \(\nu(1-\alpha^n)\ge x_\alpha\ge1/2\).
Thus only \(o(d)\) roots have residue order dividing an exponent on this fixed list, since \(\nu(R_n)\log2\le\log R_n\).

Now \(h^{1/3}>100(H+2)\).
By [v3 (4)–(6)](Yin_C_G1030_v3.md#ends) each remaining root has a unique matching pair \((\sigma,k)\) with \(15\le k\le H\) and \(q\mid n_{\sigma,k}\), and \(x_\alpha=k\).
For the separation used here, at most one matching progression position can have index at most \(q/20\) from either end, counting from one.
At one end distinct such exponents differ by less than \(q\).
Across the ends use
\[
  0<3n_{+,k}-2n_{-,l}=6k+4l-5<q
  \qquad(1\le k,l\le q/20).
\]
Since \(q\nmid b\), the [weight list of v2 (4)](Yin_C_G1030_v2.md#weights) consists just of \(\min(j-1,h-j,(q-1)/2)\) for \(q\mid a_j\) in the progression.
At index \(k\) the weight is \(k-1\) since \(k\le H\), \(2H<h\) and \(2H<q\).
All other matching positions have index greater than \(q/20\) from both ends and weight at least \(q/25\).
The first \(m_\xi\) weights in increasing order are assigned to \(Q\).
Their sum is bounded by the sum of \(x_\alpha\) in this class by [v2 (5)](Yin_C_G1030_v2.md#truncation) at a level above all weights.
For \(m_\xi\ge2\) it is at least \(m_\xi q/50\).
By (4) such classes among the remaining roots account for \(O(d\log(3h)/h^{1/3})=o(d)\) roots even including their previously discarded members.

We have obtained a set \(\mathcal R\) of \(d-o(d)\) distinct simple residues satisfying (1) with \(15\le k\le H\).
For each of them \(k-1\) is its sole assigned weight.

<a id="ranges"></a>
## Summing over exceptional ranges of indices

Any collection of \(O(\log D)\) intervals \([r,2r)\) with \(r\) a power of two, \(r\ge1\), contains the weights of only \(o(d)\) members of \(\mathcal R\).
Indeed the intervals with \(r<\sqrt D\) use \(k\le2\sqrt D+1\), accounting together for \(O(h\sqrt D)\) residues by the bound \(6h\) at each end and index.
For each remaining interval use [C1030 v2 (10)](Yin_C_G1030_v2.md#scale) with \(J=1\).
It bounds the number of assigned entries there by
\[
  O\bigl(d\log(2r)/r+h\mu\bigr).
\]
If \(r_0\) is the least power of two at least \(\sqrt D\), summing the first term over all \(r=2^j r_0\) costs \(O(d\log(2D)/\sqrt D)\) since \(\sum_{j\ge0}(j+1)2^{-j}<\infty\).
The second term over the specified intervals costs \(O(h\mu\log D)\).
Thus the total divided by \(d\) is
\[
  O\left(D^{-1/2}+\frac{\log(2D)}{\sqrt D}
  +\frac{\mu\log D}{D}\right)=o(1). \tag{5}
\]
This holds for any choice of the ranges with a fixed absolute constant in their number.

<a id="nonvanishing"></a>
## Nonvanishing for polynomials supported on three powers

Set \(L=D^{60}\).
For all sufficiently late members of the sequence we claim that every nonzero \(F\in\mathbb Z[X]\) with exponents in
\[
  \{i+hj+b l:0\le i,j,l\le L,\quad i,j,l\in\mathbb Z\} \tag{6}
\]
satisfies \(F(\beta)\ne0\).
For this test divide the coefficients by their largest common power of two, so that \(\overline F\ne0\).
Vanishing at \(\beta\) would give divisibility by \(Q\) over \(\mathbb Z\) after this division, by monic polynomial division.
In particular \(\overline F\) would vanish on \(\mathcal R\).
For each distinct exponent \(e\) of \(\overline F\) choose just one representation in (6).

Write the possible exponents matching \(\mathcal R\) as
\[
 n=Ah+c,\qquad (A,c)=(4,2k-1)\ \text{or}\ (6,1-2k),\qquad15\le k\le H .
\]
Put \(T_0=H^4\).
Call \(n\) exceptional if \(n\mid r(e-e')\) for distinct occupied exponents and some integer \(1\le r\le6T_0\).
This permits nontrivial common divisors of \(r,n\).

For a nonexceptional \(n\), place the fractional parts of \(jAb/n\) for \(0\le j\le T_0\) in \(T_0\) equal half-open intervals.
Taking a difference gives \(1\le t\le T_0\) with \(Atb\equiv v\bmod n\) and \(|v|\le n/T_0\).
With \(r=At\), we have \(rh\equiv-tc\bmod n\).
Let \(\Omega_n\) be the group of \(n\)-th roots of unity over \(\overline{\mathbb F}_2\).
It has \(n\) members because \(n\) is odd.
For any \(\gamma\in\Omega_n\), evaluating \(\overline F(\gamma Z^r)\) on \(\Omega_n\) permits the replacement
\[
  \overline F_e\gamma^e Z^{re}
  \longmapsto \overline F_e\gamma^e Z^{ri-tcj+vl}
  \qquad(e=i+hj+bl).
\]
Here \(\overline F_e\) is the nonzero coefficient at \(e\).
The resulting exponents are distinct since any equality would imply \(n\mid r(e-e')\).
Their range has length at most
\[
  B=2L(6T_0+2HT_0+6h/T_0).
\]
After a monomial shift this gives a nonzero polynomial of degree at most \(B\), with at most \(B\) zeros in \(\Omega_n\).

Let \(g=\gcd(r,n)\).
On \(\Omega_n\) the power map has kernel of size \(g\) since the common roots of \(X^r-1,X^n-1\) are the \(g\)-th roots of unity.
Its image has index \(g\).
Taking \(\gamma\) through one representative of each coset, every zero of \(\overline F\) on \(\Omega_n\) has exactly \(g\) preimages in its coset parametrization.
Thus at most \(gB/g=B\) zeros occur altogether.
Summing over the at most \(2H\) nonexceptional choices gives
\[
  O\bigl(L(T_0 H^2+hH/T_0)\bigr)=o(h), \tag{7}
\]
since \(L=o(H)\) and \(H^7=o(h)\).

<a id="exceptions"></a>
## Collisions after the power substitution

For an exceptional \(n\), subtracting two chosen representations gives
\[
 i+hj+bl=\lambda(Ah+c)\ne0,\qquad
 |i|,|j|,|l|\le L,\quad
 0<|\lambda|\ll L,\quad \operatorname{den}(\lambda)\le6T_0 . \tag{8}
\]
Here \(\operatorname{den}\) is the positive reduced denominator.
Indeed \(\lambda=(e-e')/n\) has denominator dividing \(r\), and its bound uses \(n\ge4h\) and \(b\le3h\).
If \(l=0\) then \(|A\lambda-j|=O(LH/h)=o(1/T_0)\), forcing \(A\lambda=j\ne0\).
It follows that \(|c|=|Ai/j|\le6L\).

For \(l\ne0\), put \(\theta=(A\lambda-j)/l\).
Its denominator is at most \(6T_0 L\) and \(|\theta-b/h|\ll LH/h\).
Any two distinct such fractions would differ by at least \(1/(6T_0L)^2\), impossible since \(L^3 HT_0^2=o(h)\).
Thus a single \(\theta\) works in all relations with \(l\ne0\), whichever end occurs.
With \(\delta=b-\theta h\), equation (8) becomes
\[
  c=A\frac{\delta+i/l}{\theta+j/l}. \tag{9}
\]
The denominator is \(A\lambda/l\ne0\) and \(c\ne0\).

For any real \(u\), the nonzero distances \(|u+a/l|\) with integers \(|a|\le L\), \(1\le |l|\le L\) lie in at most two positive intervals, each with upper to lower endpoint ratio at most \(9L^3\).
For \(|u|>2L\) one interval of ratio at most three suffices.
Otherwise the distances are at most \(3L\) and at most one distinct fraction gives a distance less than \(1/(3L^2)\), since distinct fractions differ by at least \(1/L^2\).
Use a singleton interval for that distance if it is positive.

Apply this observation to \(|\delta+i/l|\) and \(|\theta+j/l|\) in (9).
For each \(A\) it gives at most four intervals for \(|c|\), each of ratio at most \(81L^6\).
As \(k\ge15\), the weight \(k-1=(|c|-1)/2\) is between \(|c|/3\) and \(|c|/2\).
An interval of ratio \(B_0\ge1\) intersects at most \(2+\lceil\log B_0/\log 2\rceil\) of the dyadic ranges in (5).
Together with \(|c|\le6L\) for \(l=0\), we obtain \(O(\log L)=O(\log D)\) ranges for all exceptional weights.
By (5) these account for only \(o(d)\) members of \(\mathcal R\).
Every other member would be a zero counted in (7), contradicting \(|\mathcal R|=d-o(d)\).
This proves the claim uniformly over the coefficients and supports in (6).

<a id="neighbors"></a>
## The neighborhood of a selected position

Take an integer \(D<s\le D^8\).
We seek divisibility by \(2^s\) at the roots counted in \(M\).
Here and below congruences at an algebraic number use the valuation ring \(\mathcal O\) at the fixed place in a finite extension containing the elements in use.
Congruence modulo \(2^s\) means valuation of the difference at least \(s\).
Reduction by a bar still uses the maximal ideal.

Fix a pair \((\sigma,k)\) in \(M\), so \(15\le k\le D\), and set \(n=n_{\sigma,k}=Ah+c\) as above.
The center \(j\) is \(k\) for the plus sign and \(h+1-k\) for the minus sign.
Take a residue \(\xi\) counted at this pair and its unique root \(\alpha\) of \(Q\) above it.
Here uniqueness follows from \(m_\xi=1\) by reducing the monic linear factorization.
By the separation preceding (5), distinct pairs in \(M\) use disjoint residues since \(D<q/20\).
Thus these choices give exactly \(M\) distinct roots.

Use independent variables \(X,Y,Z\) with evaluation
\[
  (X,Y,Z)=(\alpha,\alpha^h,\alpha^b),\qquad
  V=X^cY^A=\alpha^n
  \quad\text{at this evaluation}.
\]
If \(x_\alpha\ge s\), then \(V\equiv1\bmod 2^s\) since \(\zeta_\xi^n=1\).
We include this possibility even for a simple residue of \(\overline Q\).
If \(x_\alpha<s\), the hypotheses of [C1030 v3 (4)–(5)](Yin_C_G1030_v3.md#ends) hold with \(R=s\), since \(q>h^{1/3}>100(s+2)\).
The matching position is the one just fixed.
Hence \(x_\alpha=k\) and \(V\equiv1\bmod2\).
Until the two choices are combined in (15), assume \(x_\alpha<s\).

Use indices modulo \(2h\).
Let \(t_i=\epsilon_i\alpha^{a_i}\) and write \(t_l^-=t_{j-l}\), \(t_l^+=t_{j+l}\) for \(1\le l\le s\).
They have the following expressions at the evaluation, with \(s+D+4<h\).
For \(j=k\),
\[
 t_l^-=\begin{cases}
 VX^{-2l}&l<k,\\
 -Z&k\le l\le k+3,\\
 Z&l\ge k+4,
 \end{cases}
 \qquad t_l^+=VX^{2l}. \tag{10}
\]
Indeed the left side at \(l=k\) reaches position \(2h\) and traverses the four final negative signs.
For \(j=h+1-k\),
\[
 t_l^-=VX^{-2l},\qquad
 t_l^+=\begin{cases}VX^{2l}&l<k,\\ Z&l\ge k.\end{cases} \tag{11}
\]
Here the right side reaches position \(h+1\) and stays at or before \(2h-4\).
The central argument in both cases is \(V\).
Every neighbor has reduction different from one since \(q>2s\) and \(q\nmid b\).

Put
\[
 L_0=T(t_s^-)\cdots T(t_1^-),\qquad
 R_0=T(t_1^+)\cdots T(t_s^+).
\]
Cyclic permutation gives \(0=P(\alpha)=\operatorname{tr}(T(V)R_0 C_0 L_0)\), with \(C_0\) the intervening product in the original cyclic order.

<a id="complement"></a>
## Normalization of the complementary product

Each other matching position, meaning one with \(q\mid a_i\), lies in the progression and has index from either end greater than \(q/20\).
Around each take a symmetric block of radius \(k+1\).
Each block stays in the progression inside \(C_0\) since \(q/20>5(s+2)>k+s+(k+1)\), and only \(k+s\) progression positions were removed from the selected end.
The blocks are disjoint since the difference of two matching exponents is twice the difference of their indices and \(q\) is odd.

Write \(\zeta=\zeta_\xi\), \(\Delta=\alpha/\zeta-1\).
For any such block \(B(U)\) evaluated at \(X=\zeta(1+U)\) in the original product, the [three-matrix identity of C1030 v1](Yin_C_G1030_v1.md#evaluation) gives
\[
 T(a)T(1)T(b')=2T(ab'),\qquad B(0)=2^{k+1}T(1).
\]
The central argument at zero is one and each symmetric pair has product one.
Replace \(B(\Delta)\) by \(B(\Delta)/\Delta\).
Since \(\nu(\Delta)=k\), the divided constant term has valuation at least one and all terms of original degree at least two have valuation at least \(k\) after division.
The entries are therefore integral at the place and reduce to the linear coefficient of \(B(U)\).
Over the residue field each original matrix has equal rows, and the common row sums multiply under matrix multiplication.
This holds also over the polynomial ring in \(U\).
Only the center has zero constant row sum in its block.
Its linear row sum coefficient is one because the exponent is odd.
Hence the divided block has equal rows on reduction with nonzero row sum, the product of the other constant row sums.

Let \(C_1\) be the resulting complement, unchanged if no division was needed.
All remaining individual matrices there have nonzero row sum on reduction.
For
\[
  B=R_0 C_1 L_0
\]
we still have \(\operatorname{tr}(T(V)B)=0\), since only nonzero scalar factors were removed.
Also \(B_{11}\) is a unit.
Indeed for matrices with equal rows the product's row is the last row vector multiplied by the row sums of all preceding matrices.
The last matrix is \(T(t_1^-)\), with first entry one.

<a id="ratios"></a>
## The two component ratios

Define \(w\) as the second component divided by the first of \(R_0(1,1)^{\mathsf T}\), and \(r\) as the same ratio for the row \((1,0)L_0\).
The first column component here reduces to the product of the row sums in \(R_0\), and the first row component reduces to the product of the row sums before the last matrix in \(L_0\).
Both are units.
Write \(u=(1-r)/(1+r)\).
For a column of ratio \(z\), left multiplication by \(T(t)\) gives ratio
\[
  \phi_t(z)=\frac{1-tz}{1+tz}=1-2+\frac{2}{1+tz}.
\]
For a row of ratio \(r'\), right multiplication by \(T(t)\) gives ratio \(t(1-r')/(1+r')\).
Consequently the transformed row ratio \((1-r')/(1+r')\) evolves by \(\phi_t\) as well.
Starting with column ratio one and row ratio zero gives
\[
 w=\phi_{t_1^+}\circ\cdots\circ\phi_{t_s^+}(1),\qquad
 u=\phi_{t_1^-}\circ\cdots\circ\phi_{t_s^-}(1). \tag{12}
\]
Thus on each side the furthest neighbor acts first, with the respective signs of (10) or (11).
Each iteration takes \(1+2\mathcal O\) into itself since \(1+\bar t\ne0\).
At a row step the new ordinary ratio reduces to \(\bar t\), so the row normalization and the transformation by \(1+r'\) also use units.

Both \(R_0\) and \(L_0\) have determinants of valuation \(s\), since \(\det T(t)=-2t\).
For each integral column \(v\), the determinant on \(R_0(1,1)^{\mathsf T},R_0v\) is divisible by \(2^s\).
Thus the second entry of each column of \(B\) is congruent to \(w\) times the first.
Similarly the determinant on rows \((1,0)L_0,v^{\mathsf T}L_0\) gives the second entry of each row of \(B\) congruent to \(r\) times the first.
These statements use integrality of \(C_1\).
It follows that
\[
 B\equiv B_{11}\begin{pmatrix}1&r\\w&wr\end{pmatrix}\pmod{2^s}.
\]
The trace divided by \(B_{11}\) gives \(1+r+Vw(1-r)\equiv0\bmod2^s\).
Since \(1+r,u,w\) are units, we obtain
\[
  V\equiv-\frac1{uw}\pmod{2^s}. \tag{13}
\]

<a id="precision"></a>
## A common expression at every precision

We convert (13) into a formula in \(X,Z\) alone.
Its coefficients can be chosen for each end, \(k\) and \(s\) before choosing any residue or lift.
Put
\[
 \Lambda=(1-Z^2)\prod_{l=1}^s(1+X^{2l})(1+X^{-2l}),\qquad
 \mathcal A=\mathbb Z[X,X^{-1},Z,\Lambda^{-1}].
\]
The evaluated \(\Lambda\) is a unit by (1), \(q>2s\) and oddness of \(q\).

Introduce a formal parameter \(T'\).
In (10)–(12) replace \(V\) by an unknown series \(W\in1+T'\mathcal A[[T']]\), and use
\[
  1-T'+\frac{T'}{1+tz}
\]
in place of \(\phi_t(z)\), keeping the signs of \(t\).
Each denominator has constant term \(1+t_0\) with \(t_0=X^{\pm2l}\) or \(t_0=\pm Z\), a unit of \(\mathcal A\).
Call the resulting series \(u(W),w(W)\).
Solve
\[
  W=\frac{1-T'}{u(W)w(W)}. \tag{14}
\]
Both factors in the denominator have constant term one.
If two inputs agree modulo \((T')^a\), \(a\ge1\), every iteration on the two sides agrees modulo \((T')^{a+1}\) by the explicit factor \(T'\) and inversion of units.
The right side thus improves the order of agreement by at least one.
Starting at one gives a unique solution coefficient by coefficient.

Now take \(X=\alpha,Z=\alpha^b\) and substitute \(T'=2\) in the series truncated modulo \((T')^s\), with values in \(\mathcal O/2^s\mathcal O\).
This is a ring map because \(2^s=0\) there and \(\Lambda\) evaluates to a unit.
The evaluated fixed point satisfies (13) since \(1-2=-1\).
On \(1+2\mathcal O\) the same comparison improves congruences modulo \(2^a\) to congruences modulo \(2^{a+1}\).
Both \(V\) and the evaluated fixed point equal one modulo two.
Induction on \(a<s\) using (13) gives their agreement modulo \(2^s\).
No division by the exponent \(A\) is needed.

For degree control, let \(\mathcal A_j\), \(j\ge0\), consist of the expressions \(P_*/\Lambda^j\) with integer Laurent numerator supported on
\[
  X^i Z^l,\qquad |i|\le 4s^2 j,\qquad 0\le l\le 2j .
\]
These additive groups are nested since \(\Lambda\) has \(X\)-exponents bounded in absolute value by \(s(s+1)\) and \(Z\)-degree two.
Products from groups of indices \(a,b'\) lie in the group of index \(a+b'\).
Both \(1/(1+t_0)\) and \(t_0/(1+t_0)\) belong to \(\mathcal A_1\) by cancelling the corresponding factor in \(\Lambda\).

For every integer \(m\), the coefficient of \((T')^a\) in \(W^m\) belongs to \(\mathcal A_{2a-1}\) for \(a\ge1\).
Indeed this property for constant-one series is preserved under products and inversion.
A product using \(l\ge1\) positive degrees summing to \(a\) has total index at most \(2a-l\), which also controls the geometric expansion for the inverse.
Within each iteration \(tz=t_0 U\), where \(U=z\) for a tail argument and \(U=Wz\) for a progression argument, using the current approximation to \(W\).
Use
\[
 \frac1{1+t_0 U}
 =\frac1{1+t_0}\sum_{l\ge0}
  \left(-\frac{t_0}{1+t_0}\right)^l(U-1)^l.
\]
At degree \(a-1\), the \(l\) positive-degree factors have total index at most \(2(a-1)-l\) whenever present.
The denominator factors add \(l+1\), giving \(2a-1\).
The case \(l=0\) contributes only for \(a=1\).
The prefactor \(T'\) gives the desired bound at degree \(a\) in the transformation.
The assertion follows through (14) by iteration from one, stabilization of each coefficient and closure under integer powers.

For each endpoint pair we now have two choices of series, the constant one for \(x_\alpha\ge s\) and (14) for \(x_\alpha<s\).
For either choice, using \(W\) for the chosen series, define
\[
 B_m(X,Z)=\Lambda^{2s}\sum_{a=0}^{s-1}2^a[(T')^a]W^m
  \qquad(m\in\mathbb Z).
\]
Here the bracket extracts a coefficient before evaluating the parameter.
These are integer Laurent polynomials with
\[
 \begin{aligned}
 &|i|\le8s^3,\quad 0\le l\le4s\quad\text{on every monomial }X^iZ^l,\\
 &B_m\equiv\Lambda^{2s}\pmod2\quad\text{coefficientwise},\\
 &B_m(\alpha,\alpha^b)\equiv
  \Lambda(\alpha,\alpha^b)^{2s} V^m\pmod{2^s}
  \quad\text{for every root using that choice}.
 \end{aligned} \tag{15}
\]
Indeed after clearing to the common denominator, each summand uses index at most \(2s\), and only the constant term survives modulo two.
The bounds are independent of \(m\), including negative \(m\).
We impose both choices at every endpoint pair, at most \(4D\) systems in all.

<a id="index"></a>
## Passing from congruences to one small polynomial

We use the coefficient counting idea of [C904 v47](Yin_C_G0904_v47.md#auxiliary) with different congruences.
We give the group and counting arguments here.
Let the original coefficients vary over \(\mathbb Z^N\).
On any subgroup \(U\) of the surviving coefficients, vanishing of \(a\) additive functions with values in \(\mathbb Z/m\mathbb Z\) cuts out a subgroup of index at most \(m^a\) in \(U\).
Indeed the cosets of their common kernel are exactly the fibers of the map to the product of those \(a\) groups.
For \(U''\subset U'\subset U\), each coset of \(U'\) in \(U\) splits into \([U':U'']\) cosets of \(U''\) by translation, so the indices multiply.
For separately constructed subgroups the intersection has index at most the product of the indices, by the injective map from the quotient by the intersection into the product of quotients.

If the final index is at most \(2^B\), take all vectors with coordinates between zero and \(2^{\lceil B/N\rceil}\), inclusive.
Their number \((2^{\lceil B/N\rceil}+1)^N\) exceeds \(2^B\), so two distinct vectors lie in the same coset.
Their difference is a nonzero vector in the subgroup with coordinates bounded in absolute value by \(2^{\lceil B/N\rceil}\).
When these coordinates multiply distinct specialized monomials, the resulting polynomial \(F\) is nonzero and its sum of absolute coefficients satisfies
\[
  \log\|F\|_1\le\log N+\lceil B/N\rceil\log2 . \tag{16}
\]
The intermediate integer polynomials in (15) may have large coefficients.
Only their supports and the moduli used in the additive functions enter the index.

<a id="distinct"></a>
## Distinct specialized exponents

First put \(s_0=D^3\) and \(I_0=s_0^4\).
Consider the box
\[
  0\le i\le I_0,\qquad 0\le j,l\le s_0. \tag{17}
\]
Suppose its exponents \(i+hj+bl\) are all distinct.
Use \(s=s_0\), \(I=I_0\), and integer coefficients on the \(N=(I+1)(s+1)^2\) monomials \(X^iY^jZ^l\) in (17).
Write \(G\) for this polynomial and \(F(X)=G(X,X^h,X^b)\).

For each system in (15) write \(j=Am+r\), \(0\le r<A\).
Apply the additive substitution
\[
  X^iY^jZ^l\longmapsto X^{i-cm}Y^r Z^l B_m(X,Z). \tag{18}
\]
The resulting polynomial at a corresponding root agrees with \(\Lambda^{2s}G\) modulo \(2^s\), because \(Y^A=X^{-c}V\) at the evaluation.
Require every coefficient after (18) to vanish modulo \(2^s\).
The \(X\)-exponents lie between \(-2Ds-8s^3\) and \(I+2Ds+8s^3\), the \(Y\)-degree is below six and the \(Z\)-degree is at most \(5s\).
There are \(O(Is)\) coefficients per system and the combined index is at most \(2^{O(DIs^2)}\).
The bound on the logarithm to base two of the index divided by \(N\) is \(O(D)\).
By (16) and distinctness, a nonzero \(F\) exists with
\[
 \log\|F\|_1\ll D,\qquad
 \deg F\le I+4hs\ll hs,\qquad
 \nu(F(\alpha))\ge s\quad\text{at all }M\text{ roots}. \tag{19}
\]
Here \(\log N=O(\log D)\), \(I=o(h)\), and \(\Lambda\) is a unit at the relevant roots.
This \(F\) has support in (6).

<a id="relation"></a>
## A short exact relation among the three powers

Suppose now that two distinct triples in (17) yield the same exponent.
Their \(l\)-coordinates must differ since \(I_0<h\).
Subtracting in the appropriate order gives integers
\[
  u b=v h+w,\qquad 1\le u\le D^3,\quad |v|\le D^3,\quad
  |w|\le D^{12}. \tag{20}
\]
We use the exact equality \(Z^u=X^wY^v\) at the evaluation.
The integer \(u\) may be even.

Choose a new precision \(s=D^8\) and put \(I=s^6=D^{48}\).
Use (15) at this new precision.
Take the initial coefficient space on
\[
  G_0=\sum_{i=0}^I\sum_{j=0}^s g_{ij}X^iY^j,\qquad
  N=(I+1)(s+1).
\]
Since \(I<h\), these monomials give distinct exponents in \(F(X)=G_0(X,X^h)\), all in (6).
We describe the conditions for one system, fixing \((A,c)\) and the choice of series.

Start with \(U_0=\mathbb Z^N\), indexing the coefficients \(g_{ij}\).
The integers \(u,v,w\) in this construction always refer to (20).
At step \(t\), \(0\le t<s\), we have an additive map on \(U_t\) giving an integer Laurent polynomial \(G_t\), with nonnegative exponents of \(Y,Z\).
For each monomial \(X^iY^j Z^l\) in its allowed support use integer divisions
\[
 l=u a+l_0,\qquad 0\le l_0<u,\qquad
 j+v a=A m+r,\qquad 0\le r<A.
\]
We have \(a\ge0\) and allow \(m<0\).
By (20) the monomial evaluates exactly to
\[
  X^{i+w a-cm}Y^r Z^{l_0} V^m .
\]
Define two additive maps on \(G_t\) by the replacements
\[
 \begin{aligned}
 P_t:\quad X^iY^jZ^l&\longmapsto X^{i+w a-cm}Y^r Z^{l_0},\\
 J_t:\quad X^iY^jZ^l&\longmapsto X^{i+w a-cm}Y^r Z^{l_0} B_m(X,Z).
 \end{aligned} \tag{21}
\]
Collect coefficients after the replacements, allowing any coincidences.
Take \(U_{t+1}\) to be the subgroup of \(U_t\) on which all coefficients of \(P_t(G_t)\) are even.
By (15),
\[
  J_t(G_t)\equiv\Lambda^{2s}P_t(G_t)\pmod2
\]
coefficientwise.
Hence \(G_{t+1}=J_t(G_t)/2\) is an integer Laurent polynomial on \(U_{t+1}\).
Division by two on this subgroup is additive, so the construction continues with the same original integer coefficient space.

For a root belonging to this system evaluate all three variables as before.
By (15) and (21) the evaluations obey
\[
  \Lambda^{2s}G_t\equiv 2G_{t+1}\pmod{2^s}
  \qquad(0\le t<s) \tag{22}
\]
on \(U_s\).
All evaluations are integral at the place, including the negative powers of the unit \(X\).
Starting with \(\nu(G_s)\ge0\), if \(\nu(G_{t+1})\ge s-t-1\) then both \(2G_{t+1}\) and the error in (22) have valuation at least \(s-t\).
Because \(\Lambda\) is a unit we get \(\nu(G_t)\ge s-t\).
Thus \(\nu(F(\alpha))\ge s\) on \(U_s\).
The congruence before each division uses the full precision \(s\).

We check the coefficient count uniformly throughout the \(s\) steps.
Initially \(j\le s\), \(l=0\).
At every later step \(j<A\le6\) and \(0\le l\le u-1+4s\le5s\) by (15) and (21).
In particular \(a\le5s\) and \(|m|\le 1+s+5s|v|\).
At one step the displacement of an \(X\)-exponent in either image is bounded by
\[
   5s|w|+2D(1+s+5s|v|)+8s^3\ll s^3,
\]
using (20) with \(s=D^8\).
Thus every intermediate \(X\)-exponent, including those in \(P_t(G_t)\), lies in \([-C_1s^4,I+C_1s^4]\) for some absolute \(C_1\).
The number of possible \(X\)-exponents is \(O(I)\).
In \(P_t(G_t)\) the \(Y,Z\)-exponents have respectively at most \(A\) and \(u\) choices.
Consequently \(U_{t+1}\) has index at most \(2^{O(Iu)}\) in \(U_t\), regardless of the larger \(Z\)-degree allowed in \(J_t(G_t)\).
Multiplication of these indices gives \([\mathbb Z^N:U_s]\le2^{O(Ius)}\).

Construct the subgroup for each system starting afresh from \(G_0\).
Their intersection in the original coefficient space has index at most \(2^{O(DIus)}\).
Since \(N=(I+1)(s+1)\), the logarithm to base two of this index divided by \(N\) is \(O(Du)\).
By (16) and the distinct specialized exponents we get one nonzero polynomial \(F\) with
\[
 \log\|F\|_1\ll \log N+Du\ll D^4,\qquad
 \deg F\le I+hs\ll hs,\qquad
 \nu(F(\alpha))\ge s\quad\text{at all }M\text{ roots}. \tag{23}
\]
The only equality used to eliminate powers of \(Z\) was (20), so no extraction of \(u\)-th roots is involved.

<a id="norm"></a>
## One norm over the original degree

In either construction the [nonvanishing argument](#nonvanishing) applies to \(F\), since all three indices of its specialized exponents are at most \(D^{60}\).
Keep the original coefficients of \(F\) for the valuation and size estimates.
The absolute norm
\[
  R=\left|\prod_{Q(\alpha)=0}F(\alpha)\right|
\]
is a positive integer because \(F(\beta)\ne0\) is an algebraic integer.
Every factor is integral at the chosen dyadic place and the factors indexed by \(M\) distinct roots have valuation at least \(s\).
At each complex embedding,
\[
  |F(\alpha)|\le\|F\|_1\max(1,|\alpha|)^{\deg F}.
\]
Thus
\[
  sM\log2\le\log R\le d\log\|F\|_1+\mu\deg F . \tag{24}
\]
The sum of positive logarithms over the full degree is \(\mu\) because \(Q\) is monic.
All selected positions use the same norm in (24).

For (19) we have \(s=D^3\) and \(M\ll h\mu+dD/D^3\).
For (23) we have \(s=D^8\) and \(M\ll h\mu+dD^4/D^8\).
Both bounds are \(O(h)\) by (3) and \(\mu\le1\), even if the two cases alternate along the sequence.
This contradicts \(M/h\to\infty\) and proves the first assertion of (2).

<a id="limits"></a>
## Consequence for the real root and scope

Since \(15E\le M\), we have \(E\ll h\) for \(\mu\le1\).
The [adopted statements of C1030 v3](Yin_C_G1030_v3.md#statement) give the final implication with two separate hypotheses.
If any positive power of \(\beta\) has smaller degree, v3 (A) gives \(d\ll h\) when \(\mu\le1\), and [v3 (1)](Yin_C_G1030_v3.md#inputs) gives \(\mu\ge h/(20d\log6)\).
If every positive power preserves degree and \(\mu\le1\), v3 (C) and (D) give
\[
  \frac{h\log2}{240\mu\log6}
  \le\sum_{\xi}\frac1{\min_{\bar\alpha=\xi,\ Q(\alpha)=0} x_\alpha}
  \le E+O(h)\ll h
\]
with one term for each distinct residue of \(Q\).
The remaining case \(\mu>1\) is immediate, giving an absolute positive \(c_0\) in (2).

The proof uses the fixed [v3 decision](Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) at the scopes of [R3355](../audits/reviews/Yin_R_G3355_v1.md#finding) and [R3358](../audits/reviews/Yin_R_G3358_v1.md#finding), including the repeated-residue and complex determinant arguments established there.
The earlier reviews concern v3 only.
The count concerns the stated residue orders of the factor carrying the least positive exterior root when the whole tail has one delay.
The proof gives no corresponding bound for arbitrary tails and supplies no reduction of the unrestricted Lehmer problem to these products.

## Assessment history

### Decision uniform-gap-for-the-constant-tail-factor

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:40 |
| status | proved |
| reason | I accept both assertions of (2) after R3372 and R3373. The distribution of simple residues across a longer interval rules out a vanishing auxiliary polynomial even when its degree exceeds the degree of the selected factor. The complementary product is normalized before taking the two component ratios. Each end then has a common expression at every required precision. Both index estimates count conditions on the original integer coefficients, including the successive restrictions and divisions in the presence of a short relation. A single norm now pays the archimedean cost for all the selected positions. This proves an absolute gap for the specified factor with one tail exponent, at the exact input scope of the preceding decisions. It does not decide the unrestricted problem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1030 v4](#statement) | An absolute bound on the number of specified residues divided by the progression length and a uniform positive lower bound for the minimal polynomial of the least exterior positive root with constant tail. |
| argument | [Simple residues](#residues) | Matching a longer list of end positions. |
| argument | [Distribution](#ranges) | Cost of a short collection of ranges. |
| argument | [Compression](#nonvanishing) | Counting the zeros after substitution. |
| argument | [Exceptional exponents](#exceptions) | Restriction on the number of ranges. |
| argument | [Neighbors](#neighbors) | Local words at both ends. |
| argument | [Complement](#complement) | Dividing the other matching blocks. |
| argument | [Component ratios](#ratios) | Two determinant comparisons. |
| argument | [Lifting](#precision) | Bounds on coefficients after clearing denominators. |
| argument | [Small coefficients](#index) | Counting residue conditions. |
| argument | [Distinct powers](#distinct) | First coefficient space. |
| argument | [Short relation](#relation) | Successive additive restrictions. |
| argument | [One norm](#norm) | Unweighted count for all the selected orders. |
| argument | [Scope](#limits) | Uniform gap for the specified factor. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#statement) | Family and comparison with the complete polynomial. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#statement) | Constant tail within the family. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting residue Frobenius. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | Harmonic resultant inequality. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#weights) | Assignment of weights. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#truncation) | Repeated reductions. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#evaluation) | Collapse of the signed matrices. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#statement) | Harmonic implication and degree alternatives. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#inputs) | Annulus and estimates on the selected factor. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#powers) | Simple residues and power degrees. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#budget) | Dyadic budget. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#ends) | Position separation and leading term. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#scale) | Count in one range of weights. |
| dependency | [C904 v47](Yin_C_G0904_v47.md#auxiliary) | Coefficient box principle. |
| support | [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding) | Full list of embeddings. |
| support | [C1030 v3](Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | Previous decision and source scope. |
| support | [R3355](../audits/reviews/Yin_R_G3355_v1.md#finding) | Earlier intermediate proof check. |
| support | [R3358](../audits/reviews/Yin_R_G3358_v1.md#finding) | Second check of the earlier argument. |
| review | [R3372](../audits/reviews/Yin_R_G3372_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3373](../audits/reviews/Yin_R_G3373_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-gap-for-the-constant-tail-factor)
