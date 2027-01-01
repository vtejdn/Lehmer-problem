---
author: Yin
---

# Which irreducible factors receive the primitive residues of a signed cyclic product?

<a id="origin"></a>
## From the whole product to one factor

On 1 January 2027 UTC I developed this argument for Sheng Yin as a research delegate on [S96](../strategies/Yin_S_G0096.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [construction in C1030 v1](Yin_C_G1030_v1.md#statement) allows an initial progression of length \(L\le h\).
Here we take \(L=h\) and ask how much of the reduction of one irreducible factor can come from that progression.
We derive the required product identities and radial estimate below and use v1 only to identify the construction and notation.
The factor containing the least real root greater than one is of particular interest.
For a bounded number of distinct tail exponents, a sequence of such factors with measures tending to zero would eventually avoid every primitive residue in the middle interval.

<a id="statement"></a>
## Degree and residue bounds for an individual factor

Let \(h\ge4\) be an integer and take integer exponents and signs
\[
 a_j=4h+2j-1\quad(1\le j\le h),\qquad h\le a_j\le3h\quad(h<j\le2h),
 \qquad
 \epsilon_j=\begin{cases}
  1&j\le 2h-4,\\
  -1&j>2h-4.
 \end{cases}
\]
Use the factors in increasing order from left to right and put
\[
 T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},\qquad
 P(X)=\operatorname{tr}\prod_{j=1}^{2h}T(\epsilon_j X^{a_j}).
\]
Use natural logarithms and the probability Haar integral of [Den09, preprint 0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(F(X)=c\prod_j(X-\alpha_j)\ne0\) the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\int_0^1\log|F(e^{2\pi i x})|\,dx
     =\log|c|+\sum_j\log\max(1,|\alpha_j|).
\]
All roots count with multiplicity, including zeros and roots on the unit circle.

Let \(Q\) be any monic noncyclotomic irreducible factor of \(P\) over \(\mathbb Q\), and set \(d=\deg Q\), \(\mu=m(Q)\).
A bar on an integer polynomial denotes reduction modulo two.
For the cyclotomic polynomial \(\Phi_n\) of order \(n\), put
\[
 I=\{\lceil h/4\rceil,\ldots,\lfloor h/2\rfloor\},\qquad
 b_i(Q)=\deg\gcd(\overline Q,\overline{\Phi}_{a_i}),\qquad
 B(Q)=\sum_{i\in I} b_i(Q).
\]
All polynomial greatest common divisors below are over \(\mathbb F_2\).
For arbitrary tails and \(\mu\le1\) we have, with absolute implied constants,
\[
 B(Q)\ll\frac{d\log h}{h\log\log h},                                      \tag{A}
\]
\[
 B(Q)>0\quad\Longrightarrow\quad d\gg h\log\log h.                       \tag{B}
\]

Write \(\lambda_h=\log\log(3h)\).
For an integer \(B_0\ge1\), if the tail uses at most \(B_0\) distinct exponents in any order, then
\[
 d\ll_{B_0}h(1+\mu\lambda_h).                                            \tag{C}
\]
Even exponents and repetitions are allowed.
More generally, fix an integer \(J\ge1\) and take a collection of at most \(J\) disjoint intervals of positions with \([1,h]\) as its first member.
Each additional interval lies in \([h+1,2h-4]\) and its exponents form an arithmetic progression of odd integers with step \(2\) or \(-2\).
Let \(U\) consist of all positions outside these intervals, including the last four.
If there are at most \(B_0\) different values of \(a_j\) on \(U\), then (C) holds with the constant allowed to depend on \(J,B_0\).
The case \(J=1\) uses only the initial progression.

Without any restriction on the exponents on \(U\) beyond the original range, define
\[
 H_U(X)=\prod_{j\in U}(1+X^{a_j})\in\mathbb F_2[X],\qquad
 E_U=d-\deg\gcd(\overline Q,H_U).
\]
For every \(\eta>0\) there is a constant \(C_{J,\eta}\) independent of \(h,Q\) and the delays such that
\[
 E_U\le\eta d+C_{J,\eta}h(1+\mu\lambda_h).                            \tag{D}
\]
The bounds (C) and (D) allow arbitrary \(\mu\).
In particular, for arbitrary tails with \(J=1\), if \(\mu\to0\) and \(B(Q)>0\) along a sequence, then \(\deg\gcd(\overline Q,H_U)=d-o(d)\).

Under the hypotheses of (C), including its extension with fixed \(J,B_0\), we have
\[
 \mu\gg_{J,B_0}\lambda_h^{-1/2}.
 \tag{E}
\]
Along a sequence under these hypotheses with \(\mu\to0\) we must have
\[
 h\to\infty,\qquad d/h\to\infty,\qquad d=o(h\log\log h),\qquad
 B(Q)=0\ \text{eventually}.                                             \tag{F}
\]

<a id="roots"></a>
## The real root and the width of the annulus

Write \(t_j=\epsilon_jX^{a_j}\).
With rows and columns indexed by \(0,1\), the entry at row \(u_{j-1}\), column \(u_j\) is \((-1)^{u_{j-1}u_j}t_j^{u_j}\).
Taking \(u_0=u_{2h}\) gives
\[
 P(X)=\sum_{u\in\{0,1\}^{2h}}(-1)^{\sum_j u_{j-1}u_j}\prod_j t_j^{u_j}.
 \tag{1}
\]
The two constant words give the constant and leading coefficients, both one.
Complementing all bits changes the exponent of \(-1\) in the adjacency sign by \(2h-2\sum_j u_j\) and preserves the product of the selected signs since \(\prod_j\epsilon_j=1\).
Thus \(P\) is reciprocal of degree \(D=\sum_j a_j\le5h^2+3h^2=8h^2\).
The roots are algebraic units, and every monic rational factor has integer coefficients since its coefficients are rational algebraic integers.
The identities \(T(1)^2=2I_2\) and \(T(-1)^4=-4I_2\) give \(P(1)=-2^{h+1}\).
There is a real root in \((0,1)\) and hence a least real root greater than one by reciprocity.
Its irreducible factor is noncyclotomic.

We adapt the projective disk argument of [C985 v1](Yin_C_G0985_v1.md#product).
If \(0<|X|<6^{-1/h}\), every \(t_j\) has modulus less than \(1/6\).
Each matrix is invertible and sends the line through \((1,w)^\top\), for \(|w|\le2\), to a line of slope
\[
 \frac{1-t_jw}{1+t_jw},\qquad
 \left|\frac{1-t_jw}{1+t_jw}\right|
 \le\frac{1+2|t_j|}{1-2|t_j|}<2.
\]
The product and its square therefore send the closed disk strictly into its interior.
An invertible \(2\times2\) matrix of trace zero has square equal to minus its determinant times the identity, which would fix every boundary line.
Since \(P(0)=1\), reciprocity now gives \(\bigl|\log|\alpha|\bigr|\le(\log6)/h\) for every root \(\alpha\) of \(P\).

The roots of \(Q\) are nontorsion units, so [C855 v2, part A](Yin_C_G0855_v2.md#statement) applies at their original degree with the [unit normalization (SC17)](Yin_C_G0855_v2.md#raw-p-two-norm-descent).
Their logarithmic moduli sum to zero since the constant coefficient has absolute value one.
Counting all \(d\) embeddings, we obtain
\[
 \frac1{10}\le d\sum_{Q(\alpha)=0}\log^2|\alpha|
 \le\frac{d\log6}{h}\sum_{Q(\alpha)=0}\bigl|\log|\alpha|\bigr|
 =\frac{2d\log6}{h}\mu.
 \tag{2}
\]
In particular \(\mu>0\).

<a id="weights"></a>
## Reduction at two and weights for repeated roots

Fix an extension \(\nu\) of the dyadic valuation to \(\overline{\mathbb Q}\), with \(\nu(2)=1\) and \(\nu(0)=+\infty\).
Use bars also for reduction of integral elements at this place.
By (1),
\[
 \overline P=\prod_{j=1}^{2h}(1+X^{a_j}).
 \tag{3}
\]
Consider a root \(\xi\) of \(\overline P\) in \(\overline{\mathbb F}_2\).
Its multiplicative order \(q\) is odd.
The \(q\)-th roots of unity reduce bijectively to the roots of \(X^q-1\) in characteristic two, since the reduced polynomial splits with distinct roots.
Write \(\zeta\) for the unique such lift of \(\xi\).
Its order is \(q\).
If \(a_j=2^{e_j}c_j\) with \(c_j\) odd, then \(1+X^{a_j}=(1+X^{c_j})^{2^{e_j}}\) in characteristic two.
The multiplicity contributed at \(\xi\) is \(2^{e_j}\) if \(q\mid a_j\) and zero otherwise.

Make a list for \(\xi\) using just the positions with \(q\mid a_j\).
For \(j\in U\) enter \(2^{e_j}\) copies of zero.
For \(j\) in a chosen interval \([l,u]\) enter the single weight
\[
 w(j,q)=\min\{j-l,u-j,(q-1)/2\}.                                      \tag{4}
\]
The exponents in these intervals are odd.
Sort the list as \(w_1\le\cdots\le w_s\), putting the entries from \(U\) first among the zeros.
The length \(s\) equals the multiplicity in (3).
Write \(k\) for the multiplicity of \(\xi\) in \(\overline Q\).
Assign the first \(k\) weights to \(Q\), with ties among equal weights from intervals settled by increasing position.
Indeed \(k\le s\), and reduction of the monic linear factorizations shows that \(k,s\) count the roots of \(Q,P\) above \(\xi\) with multiplicity.
Exactly \(\min(k,\operatorname{mult}_{\xi}H_U)\) assigned entries come from \(U\).
Thus the number of assigned entries from the chosen intervals, summed over \(\xi\), is \(E_U\).
The assignment gives a lower bound for sums of valuations in each class and requires no matching of individual roots to positions.

<a id="truncation"></a>
## A lower bound at every truncation level

For each root \(\alpha\) above \(\xi\) write \(x_\alpha=\nu(\alpha-\zeta)\).
For every rational \(t\ge0\) we claim
\[
 \sum_{\substack{Q(\alpha)=0\\\bar\alpha=\xi}}\min(t,x_\alpha)
 \ \ge\ \sum_{i=1}^{k}\min(t,w_i).
 \tag{5}
\]
First consider all \(s\) roots of \(P\) above \(\xi\).
Within each chosen interval the centers \(j\) with \(q\mid a_j\) are spaced by \(q\) whenever there is more than one, because the step is \(\pm2\) and \(q\) is odd.
The blocks of positions \([j-w(j,q),j+w(j,q)]\) are therefore disjoint, including across different intervals.
At \(X=\zeta\) the center has argument one, and positions at equal distances on opposite sides have arguments of product \(\zeta^{2a_j}=1\).
Direct multiplication gives \(T(A)T(1)T(B)=2T(AB)\).
Working outwards from the center, the whole block of radius \(w\) evaluates to \(2^w T(1)\).
This includes a radius of zero, as occurs for \(q=1\) and at endpoints.

For \(t>0\) take \(\pi\) with \(\nu(\pi)=t\) and substitute \(X=\zeta+\pi Y\).
In each block every constant coefficient has valuation at least \(w\), and every coefficient of positive degree has valuation at least \(t\) by integrality before substitution.
Thus every entry has minimum coefficient valuation at least \(\min(t,w)\).
Other positions have integral entries.
Matrix multiplication and the trace give a lower bound \(\sum_{i=1}^s\min(t,w_i)\) for the minimum coefficient valuation of \(P(\zeta+\pi Y)\).
By [the finite Gauss norm calculation of C147 v322](Yin_C_G0147_v322.md#places), this minimum is additive on products.
Indeed, dividing each factor by a coefficient of least valuation gives two nonzero reductions whose product is nonzero.
Apply this calculation to the factors obtained by substituting into the monic linear factorization of \(P\).
The factor \(\zeta-\alpha+\pi Y\) contributes \(\min(t,x_\alpha)\) above \(\xi\) and zero in every other class.
This proves the full list inequality, also true at \(t=0\).

For \(k=0\) the claim is empty.
For \(k>0\) apply the full list inequality at \(t'=\min(t,w_k)\).
Each of the \(s-k\) omitted roots contributes at most \(t'\), while every unassigned weight contributes exactly \(t'\).
Subtracting gives
\[
 \sum_{\substack{Q(\alpha)=0\\\bar\alpha=\xi}}\min(t',x_\alpha)
 \ge \sum_{i=1}^k\min(t',w_i)
 =\sum_{i=1}^k\min(t,w_i).
\]
The equality uses \(w_i\le w_k\) for \(i\le k\).
Increasing the left truncation level to \(t\) proves (5), even when \(w_k=0\), \(k=s\) or an omitted root equals \(\zeta\).

<a id="powers"></a>
## A simple primitive residue preserves the degree under squaring

We use the polynomial discriminant estimate in [Smy08, preprint math/0701397v2, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The local source check covers the elementary determinant argument.
For a squarefree monic integer polynomial \(F\) of degree \(N\ge2\) it gives
\[
 \frac{\log2}{2}\nu(\operatorname{disc}F)
 \le\frac12\log|\operatorname{disc}F|
 \le\frac N2\log N+(N-1)m(F).
 \tag{6}
\]
The first inequality uses the nonzero integer discriminant.
For the second, the Vandermonde row at a root \(z\) has Euclidean norm at most \(\sqrt N\max(1,|z|)^{N-1}\).
The absolute determinant is bounded by the product of the row norms and its square is the absolute discriminant.

For \(i\in I\), the roots of \(\overline{\Phi}_{a_i}\) have order \(a_i\), by the separable factorization of \(X^{a_i}-1\) modulo two.
Only position \(i\) contributes at each such root of (3), since \(a_i>4h\), all other initial exponents are different and below \(2a_i\), and tail exponents are at most \(3h\).
This gives a simple root with weight \(i-1\) by (4).
The sets for different \(i\) are disjoint.
Thus \(B(Q)\) counts the selected residues of \(\overline Q\) in these sets, and for each the unique root \(\alpha\) above it satisfies \(x_\alpha\ge i-1\) by (5).

Suppose \(B(Q)>0\).
If two distinct roots of \(Q\) had the same \(2^r\)-th power, transitivity on the roots of the irreducible \(Q\) would give such a pair with first member above a selected simple residue.
The two reductions would then be equal, since raising to \(2^r\) is injective in characteristic two.
This contradicts simplicity.
Consequently
\[
 Q_r(X)=\prod_{Q(\alpha)=0}(X-\alpha^{2^r})\qquad(r\ge0)
\]
is monic integral and irreducible of degree \(d\), since the distinct powers are one full conjugacy orbit.
These polynomials are pairwise distinct because \(m(Q_r)=2^r\mu\) and \(\mu>0\).

Squaring permutes the selected residues of each order, since \(\overline Q\) has coefficients in \(\mathbb F_2\).
For each selected \(\xi\) of order \(a_i\) and each \(r\), the selected residue mapping to \(\xi\) under \(2^r\)-th powering has a lift whose \(2^r\)-th power is \(\zeta\).
The corresponding root of \(Q_r\) differs from \(\zeta\) by an element of valuation at least \(i-1\), by factoring the difference of the two powers.
Hence for each pair of distinct indices \(r,s\), the roots of \(Q_r,Q_s\) above each selected residue differ by an element of valuation at least \(h/4-1\).

For \(K\ge2\) apply (6) to the squarefree product \(\prod_{r=0}^{K-1}Q_r\).
All root differences are integral, and each of the indicated unordered pairs of roots occurs twice in the discriminant valuation.
It follows that
\[
 \binom K2(h/4-1) B(Q)\log2
 \le \frac{Kd}{2}\log(Kd)+(Kd-1)(2^K-1)\mu .                        \tag{7}
\]
For sufficiently large \(h\) take \(K=\lfloor\log(\log h)/\log2\rfloor\).
Then \(K\asymp\log\log h\), \(2^K\le\log h\), and \(\log(Kd)\ll\log h\) by \(d\le8h^2\).
For \(\mu\le1\) this gives (A), which also holds for \(B(Q)=0\).
If a selected residue has orbit length \(f\) under squaring, then \(a_i\mid 2^f-1\), so \(B(Q)\ge f\ge\log(a_i+1)/\log2\).
This proves (B).
The bounded range of \(h\ge4\) is covered by adjusting the absolute constants, since \(B(Q)\le d\), \(d\ge1\) and \(\log\log h>0\).

<a id="total"></a>
## Bounding the sum of all assigned weights

We next allow arbitrary multiplicities in (3).
Let \(W\) be the sum of all assigned weights over all residue classes.
The polynomial \(Q(X)Q(X^2)\) is squarefree.
Indeed \(Q\) has simple nonzero roots, so \(Q(X^2)\) has simple roots as well.
A common root would be conjugate to its square, and iterating the corresponding automorphism of a splitting field would make it a root of unity.

For each \(\xi\), the lists of assigned weights at \(\xi\) and \(\xi^2\) agree, since their orders agree and \(\overline Q\) has equal multiplicities there.
Write \(\mathcal A_\xi\) for the set of roots of \(Q\) above \(\xi\).
The lift at \(\xi^2\) is \(\zeta^2\).
For \(\alpha\in\mathcal A_\xi\) and \(\beta\in\mathcal A_{\xi^2}\), we have
\[
 \nu(\alpha^2-\beta)\ge\min(x_\alpha,x_\beta)
\]
because \(\nu(\alpha^2-\zeta^2)\ge\nu(\alpha-\zeta)\).
Each \(x_\alpha\) for a root of \(Q\) is finite and rational.
Apply (5) at \(\xi^2\) with \(t=x_\alpha\), sum over \(\alpha\), and then apply (5) at \(\xi\) with \(t=w_j\) for each \(j\le k\).
This gives
\[
 \sum_{\alpha\in\mathcal A_\xi,\ \beta\in\mathcal A_{\xi^2}}
       \nu(\alpha^2-\beta)
 \ge \sum_{i,j=1}^k\min(w_i,w_j)
 \ge \sum_{i=1}^k w_i.                                                \tag{8}
\]
The last sum is the diagonal contribution, including when \(\xi=1\).
Summing over \(\xi\) bounds \(W\) by the valuation of \(\operatorname{Res}(Q(X),Q(X^2))=\prod_{Q(\alpha)=0}Q(\alpha^2)\).
The square of this resultant divides the discriminant of the product by the formula in root differences.
The degree of the product is \(3d\) and its measure is \(2\mu\), since the two square roots of each root of \(Q\) together contribute its original logarithmic measure.
Consequently (6) gives
\[
 W\log2\le\frac{3d}{2}\log(3d)+2(3d-1)\mu .                           \tag{9}
\]

<a id="scale"></a>
## Counting weights between \(r\) and \(2r\)

For every positive integer \(n\) put \(R_n=|\operatorname{Res}(Q,X^n-1)|\), a positive integer since no root of \(Q\) is torsion.
For a positive integer \(r\) let \(M_r\) count assigned entries with \(r\le w<2r\).
We prove
\[
 M_r\ll_J \frac{d\log(2r)}r+h\mu.                                     \tag{10}
\]
Assume \(M_r>0\), so \(r\le h\).
Form a set \(N_r\) of positive integers by taking \(1,\ldots,4r\) together with the delays at positions of distance less than \(2r\) from either endpoint of their chosen interval.
If a class of order \(q\) contributes an entry to \(M_r\), (4) shows that either \(q\le4r\) or one of its contributing positions lies within the specified endpoint ranges.
In the first case choose \(n=q\), and in the second take the delay of such a position.
Thus one can choose a single \(n\in N_r\) divisible by \(q\) for each contributing class.

For the chosen \(n\) we have \(\zeta^n=1\) and \(\nu(\alpha^n-1)\ge x_\alpha\) for every \(\alpha\in\mathcal A_\xi\).
By (5) at \(t=2r\), the sum of these valuations in the class is at least \(r\) times the number of its entries counted in \(M_r\).
Different classes assigned to the same \(n\) contribute disjoint sets of roots.
All other contributions are nonnegative, so
\[
 r M_r\le\sum_{n\in N_r}\nu(R_n).
 \tag{11}
\]

Use a Vandermonde determinant with exponents in
\[
 A_r=\{0,\ldots,r-1\}\cup
       \bigcup_{n\in N_r}\{n,n+1,\ldots,n+r-1\},
 \qquad s_r=|A_r|.
\]
For each endpoint the corresponding delays lie in an interval of at most \(4r\) integers, because the step has absolute value two.
Adding \(\{0,\ldots,r-1\}\) to such an interval gives at most \(5r\) integers.
Including the first \(4r\) differences and the initial segment from zero gives \(s_r\le(5+10J)r\), and \(\max A_r\le7h\).
Each \(n\in N_r\) occurs at least \(r\) times as a positive difference of elements of \(A_r\), using the pairs \(a,a+n\) for \(0\le a<r\).

For each root \(\alpha\) of \(Q\) take the rows \((1,\alpha^a,\ldots,\alpha^{(s_r-1)a})\) for \(a\in A_r\).
The determinant is nonzero and its absolute value is at most
\[
 s_r^{s_r/2}\max(1,|\alpha|)^{(s_r-1)\sum_{a\in A_r}a}
\]
by the row norm bound.
For \(a<b\) the corresponding difference is \(\alpha^a(\alpha^{b-a}-1)\).
Taking the product of absolute determinants over the roots of \(Q\) removes all the factors \(\alpha^a\) because the roots have product of absolute value one.
The product is therefore \(\prod_{a<b,\ a,b\in A_r}R_{b-a}\).
Every factor is a positive integer.
Using (11) and the difference counts yields
\[
 r^2 M_r\log2
 \le r\sum_{n\in N_r}\log R_n
 \le\frac{d s_r}{2}\log s_r+(s_r-1)\mu\sum_{a\in A_r}a .              \tag{12}
\]
The last term costs at most \(7h s_r(s_r-1)\mu\).
Dividing by \(r^2\log2\) proves (10).

<a id="sum"></a>
## Adding the ranges of weights

Fix \(0<\eta<1\), which suffices for (D).
For any integer \(R\ge1\) the number of entries from the chosen intervals with weight less than \(R\), even before assignment, is \(O_J(hR)\).
Indeed, at most \(2JR\) positions have distance less than \(R\) to an endpoint and each supplies at most \(6h\) residues.
The other entries of weight less than \(R\) have odd order \(q\le2R\).
For each such order there are at most \(2h/q+J\) matching positions, by the spacing within each interval.
Each supplies at most \(q\) residues of order \(q\), and any occurring \(q\) is at most \(6h\).
This proves the count including the entries of weight zero from the intervals.

Choose a fixed power of two \(R_0\) large enough, in terms of \(J,\eta\), that the first term on the right of (10), with its implied constant, sums to at most \(\eta d/2\) over powers of two \(r\ge R_0\).
This is possible since \(\sum_{j\ge0}(j+1)2^{-j}\) converges.
Take \(R\) to be the least power of two at least \(\max(R_0,\mu)\), and put
\[
 H=\max\{R,C_\eta(\log(3d)+\mu)\}.
\]
By (9) the number of assigned entries with weight at least \(H\) is at most \(W/H\le\eta d/2\) for a sufficiently large \(C_\eta\).
The number of entries from the intervals below \(R\) is \(O_{J,\eta}(h(1+\mu))\).
For weights in \([R,H)\) sum (10) over \(r=R,2R,4R,\ldots\) with \(r<H\).
Since \(R\ge\max(1,\mu)\), we have \(H/R\ll_\eta 1+\log(3d)\).
The number of terms is \(O_\eta(1+\log(1+\log(3d)))=O_\eta(\lambda_h)\), using \(d\le8h^2\) and \(h\ge4\).
The contribution of the second term of (10) is therefore \(O_{J,\eta}(h\mu\lambda_h)\).
Together these bounds give (D), since \(\lambda_h\) is bounded away from zero.

If \(\mu\to0\), then (2) and \(d\le8h^2\) imply \(h\to\infty\) and \(d/h\to\infty\).
If also \(B(Q)>0\), then (B) gives \(h(1+\mu\lambda_h)/d\to0\).
Divide (D) by \(d\), take the upper limit for each fixed \(\eta\), and let \(\eta\) decrease to zero.
Thus \(E_U=o(d)\), in particular for the entire tail when \(J=1\).

<a id="alphabet"></a>
## A bounded number of distinct delays outside the progressions

Let \(\mathcal B=\{a_j\mid j\in U\}\) and suppose \(|\mathcal B|\le B_0\).
To estimate \(d-E_U\), consider any root \(\alpha\) of \(Q\) and set \(t_j=\epsilon_j\alpha^{a_j}\).
For the edge set \(\mathcal E\) of the cycle of \(2h\) positions write \(V(S)\) for the vertices incident to an edge of \(S\subseteq\mathcal E\).
Expanding each factor \((-1)^{u_{j-1}u_j}=1-2u_{j-1}u_j\) in (1) gives
\[
 0=P(\alpha)=\sum_{S\subseteq\mathcal E}(-2)^{|S|}
       \prod_{j\in V(S)}t_j\prod_{j\notin V(S)}(1+t_j).
 \tag{13}
\]
Indeed the selected edges force their incident bits to equal one and the other bits sum freely.
Each \(t_j\) is a unit.
If every \(\nu(1+t_j)<1/2\), the term for \(S=\varnothing\) has strictly smaller valuation than every other term, since
\[
 |S|-\sum_{j\in V(S)}\nu(1+t_j)>0\qquad(S\ne\varnothing)
\]
by \(|V(S)|\le2|S|\).
This contradicts (13).
Hence some position has \(\nu(1-\alpha^{a_j})\ge1/2\), using \(\nu(2)=1\) when the sign is positive.

Suppose now that \(\xi=\bar\alpha\) is a root of \(H_U\).
There is a \(b\in\mathcal B\) with \(\nu(1-\alpha^b)\ge1/2\).
Indeed, if the position just found lies in \(U\), take its delay.
Otherwise its delay \(a_j\) is odd and divisible by \(q\), the order of \(\xi\).
Factoring \(\alpha^{a_j}-\zeta^{a_j}\) gives \(\nu(\alpha^{a_j}-1)=x_\alpha\), since the quotient by \(\alpha-\zeta\) reduces to \(a_j\xi^{a_j-1}\ne0\).
There is a \(b\in\mathcal B\) divisible by \(q\) because \(H_U(\xi)=0\), and then \(\nu(\alpha^b-1)\ge x_\alpha\).

The number of roots of \(Q\) reducing to zeros of \(H_U\) is at least \(d-E_U\), since the gcd takes the smaller multiplicity in each class.
Thus for every integer \(K\ge2\),
\[
 \frac{\log2}{2}(d-E_U)
 \le\sum_{b\in\mathcal B}\log R_b
 \le B_0\left(\frac{4d\log K}{K}+4h\mu K\right).
 \tag{14}
\]
For the last inequality apply [C147 v6, (1)](Yin_C_G0147_v6.md#harmonic) to a root of \(Q\) with power \(a=b\) and \(M=1\).
The root is a nontorsion algebraic integer unit, \(b\le3h\), and \(\Phi_1(X)=X-1\).
The norm over the original degree \(d\) equals \(R_b\) in absolute value, including all embeddings if powering lowers the degree.

Choose \(K\) depending only on \(B_0\) so that \(8B_0\log K/(K\log2)\le1/4\).
Then \(d-E_U\le d/4+O_{B_0}(h\mu)\).
Adding (D) with \(\eta=1/4\) proves (C) throughout the stated collection of intervals.
In particular, when \(h=4\) the last four positions alone form \(U\) and no additional interval is needed.

Combining (C) with (2) yields \(1\ll_{J,B_0}\mu+\mu^2\lambda_h\).
Since \(\lambda_h\) is bounded away from zero, at least one of the two terms gives (E).
If \(\mu\to0\), division of (C) by \(h\log\log h\) gives \(d=o(h\log\log h)\), using \(\lambda_h/\log\log h\to1\).
Now (B) excludes even one selected primitive residue for all sufficiently large indices of the sequence.
This completes (F).

<a id="limits"></a>
## What remains for the least real root greater than one

When \(\mu\le1\), a lower bound \(B(Q)\gg h\sqrt{\log h}\) would require \(d\gg h^2\log\log h/\sqrt{\log h}\) by (A).
As a numerical condition, \(d/h\to\infty\) alone allows much slower growth.
For boundedly many distinct tail delays, (F) forces complete avoidance of the middle primitive residues on any sequence with \(\mu\to0\).
The arguments apply to every noncyclotomic irreducible factor.
They leave open whether the factor containing the least real root greater than one can avoid all these residues with \(d/h\to\infty\).
Even for a constant tail, proving that it must receive one such residue in this regime would exclude shrinking measures for that factor by (F).
Avoidance by itself gives no upper bound tending to zero for the total measure.
The lower bound in (E) tends to zero and the unrestricted Lehmer problem remains open.

## Assessment history

### Decision assigned-multiplicities-and-tail-restrictions

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:30 |
| status | proved |
| reason | I accept (A) through (F) after R3342 and R3343. A primitive residue in the middle prevents a degree drop at any power of two. The assignment argument retains repeated residues by using the level of the last selected weight before deducting the omitted roots. The determinant estimates retain the full cost of the exterior powers. The degree estimate (C) needs the bound on the number of exponents outside the indicated progressions. A shrinking sequence under that restriction would have to avoid all the selected middle residues, and (E) still tends to zero. The coupling to the particular positive real root remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1030 v2](#statement) | Upper bounds for the contribution of the middle primitive residues, degree and measure restrictions for families with boundedly many other exponents, and a multiplicity estimate for arbitrary tails. |
| argument | [Annulus](#roots) | Real root and radial bound. |
| argument | [Residue classes](#weights) | Weights for repeated residues in a progression. |
| argument | [Assignments](#truncation) | Passing from all roots to one selected factor. |
| argument | [Powered factors](#powers) | Primitive residue contribution and absence of dyadic degree drops. |
| argument | [Total weight](#total) | Discriminant bound on matched classes. |
| argument | [One scale](#scale) | Cost of a set of small and large differences. |
| argument | [Progression bound](#sum) | Contribution outside the other delays. |
| argument | [Restricted tail](#alphabet) | Finitely many other exponents and the resulting degree estimate. |
| argument | [Scope](#limits) | Unresolved allocation for the specified real root. |
| dependency | [C1030 v1](Yin_C_G1030_v1.md#statement) | Family and comparison with the complete polynomial. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C985 v1](Yin_C_G0985_v1.md#product) | Earlier matrix method. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Degree and radial lower bound. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Scope of the square norm comparison. |
| dependency | [C147 v322](Yin_C_G0147_v322.md#places) | Dyadic valuation conventions. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant and separation estimates. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | Harmonic resultant inequality. |
| review | [R3342](../audits/reviews/Yin_R_G3342_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3343](../audits/reviews/Yin_R_G3343_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-assigned-multiplicities-and-tail-restrictions)
