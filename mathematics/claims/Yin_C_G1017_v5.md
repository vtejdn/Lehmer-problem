---
author: Yin
---

# Unbounded change of total Mahler measure under a shear at one crossing

<a id="origin"></a>
## Local changes in a symplectic matrix

I developed this project deduction for Sheng Yin on 31 December 2026 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [bounded propagation question](../strategies/Yin_S_G0081.md#six) concerns the total expansion of a matrix with bounded entries and bandwidth in both directions.
In [C1017 v4](Yin_C_G1017_v4.md#statement) a cyclic shift and an upper shear realize a prescribed reciprocal polynomial after a power substitution.
Here I keep the entire determinant when one pair receives a lower shear as it passes between two successive groups.
The change can be arbitrarily large even when both characteristic polynomials are irreducible.

<a id="statement"></a>
## One changed entry in each direction

For \(g\ge4\) and \(c_1,\ldots,c_g\in\mathbb Z\), write
\[
 Q(z)=z^{2g}+1-\sum_{j=1}^{g-1}c_j(z^{2g-j}+z^j)-c_gz^g,\qquad
 H=1+\max_{1\le j\le g}\log(1+|c_j|).
\]
Use the [coefficient positions](Yin_C_G1017_v4.md#cycle) and [time copies](Yin_C_G1017_v4.md#time) of v4.
Write \(q\) for the number of copies denoted by \(m\) there, so \(r=9g,\ b=9q,\ G=rq=gb\).
Here \(q\ge9\) is a power of nine and \(q=O(H)\).
Write \(M\) for the matrix on \(G\) pairs in the interleaved order of v4.
For \(1\le a<r\) let \(M_{a,t}\) apply \(M\) and then send \((x,y)\) to \((x,y+tx)\) on pair \((0,a+1)\), fixing the other pairs in this last step.
The parameter \(t\) can be an indeterminate.
Put \(F_{a,t}(X)=\det(XI_{2G}-M_{a,t})\).

For every \(1\le h<g\), set \(i_h=\lfloor9h/2\rfloor,\ k_h=r-\lceil9h/2\rceil\) and \(p_h(z)=1-\sum_{j=1}^h c_jz^j\).
The crossing from label \(i_h\) to \(i_h+1\) gives
\[
 F_{i_h,t}(X)=Q(X^b)+tX^{gb}p_h(X^b)p_h(X^{-b}).                    \tag{1}
\]
More generally, let \(S\) be any integral symmetric \(r\times r\) matrix with \(S_{jk}=0\) for \(j,k\le a\).
Use the same shift and rotation with upper shear \((x,y)\mapsto(x+Sy,y)\), distributed over the copies as specified [below](#copies).
Write \(u=X^q\) and
\[
 f_S(u)=u^{2r}+1-\sum_{j,k=1}^r S_{jk}u^{r+j-k},\qquad
 P_a(u)=1-\sum_{1\le j\le a<k\le r}S_{jk}u^{r+j-k}.
\]
Then
\[
 F_{a,t}(X)=f_S(u)+tu^r P_a(u)P_a(u^{-1}).                           \tag{2}
\]
Both formulas give monic reciprocal polynomials in \(X\) of degree \(2G\) and constant term one, with all multiplicities.

Write \(m\) for total logarithmic Mahler measure using natural logarithms and \(d\nu\) for Haar probability on the circle \(\mathbb T\).
In (2) the cost of averaging over a unit complex parameter satisfies
\[
 \begin{split}
 m_{X,t}(F_{a,t})-m_X(F_{a,0})
   &=\int_{\mathbb T}\log^+\frac{|P_a(u)|^2}{|f_S(u)|}\,d\nu(u),\\
 m_{X,t}(F_{a,t})&\ge 2m(P_a).
 \end{split}                                                        \tag{3}
\]
The integrand is understood almost everywhere, with \(\log^+s=\log\max(1,s)\).
In (1) the two polynomials in the integral can equivalently be replaced by \(p_h,Q\) in the variable \(z=u^9\).

For \(n=3^s\ge9\) with \(s\) an integer and \(g=n-1\), take
\[
 Q_n(z)=(1+z+\cdots+z^{n-1})^2-3z^{n-1}.
\]
For every \(1\le h<g\) both \(F_{i_h,0}\) and \(F_{i_h,9}\) in (1) are irreducible over \(\mathbb Q\), and
\[
 \begin{split}
 0<m_X(F_{i_h,0})&=m(Q_n)\le\log16,\\
 m_X(F_{i_h,9})&\ge\log\bigl(9(h+1)^2/4-3\bigr),\\
 m_{X,t}(F_{i_h,t})&\ge 2\log(h+1).
 \end{split}                                                        \tag{4}
\]
In particular both increases over the original measure tend to infinity uniformly for \(\varepsilon g\le h\le(1-\varepsilon)g\) at any fixed \(0<\varepsilon<1/2\).

For every prescribed \(Q\) above let \(B=1+\sum_{j=1}^g|c_j|\) and choose any integer \(D\ge4gB\).
There is a second placement of the entries of \(S\), using a power of nine \(q\ge9\) with \(q=O(1+\log D)\), such that \(f_S(u)=Q(u^9)\).
In this single placement, for each \(1\le h<g\) take \(a=i_h-1\).
Then
\[
 \begin{split}
 P_a(u)&=1-\sum_{j=1}^{h-1}c_j u^{9j}-D u^{9h-2},\\
 m_X(F_{a,0})&=m(Q),\\
 m_X(F_{a,t})&\ge 2\log(D/2)\qquad (|t|=1),\\
 m_{X,t}(F_{a,t})&\ge 2\log D .
 \end{split}                                                        \tag{5}
\]
In particular \(t=1\) gives the single integral change.
The choice \(D=4gB\) uses \(q=O(H+\log g)\).
If \(Q\) is a [strict record](Yin_C_G0933_v35.md#records), the unchanged determinant in (5) is irreducible.

In the two placements giving (1) and (5), \(M_{a,t}\) is integral symplectic for integral \(t\).
Both \(M_{a,t}\) and its inverse have bandwidth at most \(263\) and entries of absolute value at most \(\max(1,|t|)\).
For \(t\ne0\) exactly one entry changes in each direction relative to \(t=0\).
The locality bounds here concern these two placements with their specified time copies and ordering.
The general identity (2) requires no such bounds.

<a id="copies"></a>
## Reduction to one circuit of the copies

Use column vectors and the symplectic form \(\sum_j dx_j\wedge dy_j\) on each copy.
Let \(U(S)(x,y)=(x+Sy,y)\), let \(R\) rotate pair \(r\) by \((x_r,y_r)\mapsto(-y_r,x_r)\), and let \(\Pi\) move each pair to its cyclic successor.
Let \(L\) denote the lower shear of parameter \(t\) at pair \(a+1\) on one copy.
Symmetry of \(S\) gives preservation of the form by \(U(S)\), and the other three operations preserve it by substitution.

In (2) take \(q\ge2\) and use maps \(A_j\) from copy \(j\) to copy \(j+1\) for \(0\le j<q-1\) with \(A_{q-2}\cdots A_0=U(S)\).
The last map to copy zero is \(A_{q-1}=L\Pi R\).
This gives \(M_{a,t}\), with \(M=M_{a,0}\).
One can always take \(A_0=U(S)\) and identities for the intervening maps in the general identity.
For the two placements we use integral symplectic factors of \(U(S)\) and the permutation of copies, preserving the sum of the forms.

Eliminate copies \(1,\ldots,q-1\) from \(XI-M_{a,t}\) using \(Xv_{j+1}=A_jv_j\) as in [v4](Yin_C_G1017_v4.md#time).
The \(q-1\) pivot blocks \(XI_{2r}\) contribute \(X^{2r(q-1)}\).
The remaining block is \(X^{1-q}(X^q I_{2r}-L\Pi R U(S))\), whose scalar factor cancels this power in the determinant.
Monicity fixes the sign, giving
\[
 F_{a,t}(X)=\det(uI_{2r}-L\Pi R U(S)).
\]

The receiving pair \((0,a+1)\) gets the two coordinates of \((q-1,a)\) without rotation since \(a<r\).
Thus the only changed entry has row \(y_{0,a+1}\) and column \(x_{q-1,a}\), changing from zero to \(t\).
In reverse, the shear of parameter \(-t\) precedes the inverse permutation and the inverse rotation fixes pair \(a\).
The only changed inverse entry has row \(y_{q-1,a}\) and column \(x_{0,a+1}\), changing from zero to \(-t\).

<a id="lag"></a>
## The coefficient contributed by each difference of indices

Work over the Laurent polynomial ring in \(u\) with parameter \(t\).
Write \(\xi_j=u^{j-1}x_j,\ \eta_j=u^{j-1}y_j\) and \(Z=u^r\).
Multiply the two equations for the output of pair \(j\) at its successor by \(u^{j-1}\), including the wrap from \(r\) to \(1\).
The determinant factors from these row scalings and the change of variables cancel.
With \(W_{jk}=S_{jk}u^{j-k}\) we obtain for \(1\le j<r\)
\[
 \xi_{j+1}=\xi_j+\sum_k W_{jk}\eta_k,\qquad
 \eta_{j+1}=\eta_j+\mathbf 1_{\{j=a\}}t\,\xi_{j+1}.
\]
In the second equation at \(a\) we used the first by adding a multiple of its row.
The last pair gives
\[
 Z\xi_1=-\eta_r,\qquad Z\eta_1=\xi_r+\sum_k W_{rk}\eta_k.
\]

Put \(x=\xi_1,\ y=\eta_1,\ v=\eta_{a+1}\).
The second equations away from \(a\) eliminate all other \(\eta_j\) with unit pivots, giving \(y\) on \(j\le a\) and \(v\) on \(j>a\).
Let \(A,C,E\) be the sums of \(W_{jk}\) over \(j\le a<k,\ k\le a<j,\ j,k>a\), respectively.
The fourth block vanishes by the hypothesis on \(S\).
Eliminating \(\xi_2,\ldots,\xi_r\) successively with unit pivots gives \(\xi_{a+1}=x+Av\) and \(\xi_r+\sum_k W_{rk}\eta_k=x+Cy+(A+E)v\).
The wrap equations and the remaining equation \(v=y+t(x+Av)\) have matrix
\[
 \begin{pmatrix}
 Z&0&1\\
 -1&Z-C&-(A+E)\\
 -t&-1&1-tA
 \end{pmatrix}.
\]
Its determinant expands to
\[
 Z^2+1-Z(A+C+E)+t(Z-C)(1-ZA).
\]
Here \(1-ZA=P_a(u)\) and symmetry gives \(Z-C=ZP_a(u^{-1})\).
Every exponent \(r+j-k\) in \(P_a\) lies between \(1\) and \(r-1\).
Consequently every exponent of \(u\) in the correction and in the shear sum of \(f_S\) lies between \(1\) and \(2r-1\).
The displayed determinant is monic of degree \(2r\), so any sign from rearranging the equations and variables is positive.
Both terms in (2) are invariant under reversal in degree \(2r\) before substituting \(X^q\).
This proves (2) without dividing by the polynomial \(P_a\) or any specialization of the determinant.

<a id="prefix"></a>
## Crossings for the original placement

Set \(i_0=0,\ k_0=r\).
In the [original placement](Yin_C_G1017_v4.md#cycle) the two symmetric positions \((i_j,k_j),(k_j,i_j)\) carry \(c_j\) for \(1\le j<g\).
The diagonal at \(i_{g-1}+1\) carries \(c_g\), and all other entries vanish.
Since \(k_j-i_j=r-9j\), one has \(f_S(u)=Q(u^9)\).
For \(a=i_h\) the leading \(a\times a\) block vanishes and precisely the positions \((i_j,k_j)\) with \(j\le h\) enter \(P_a\), allowing zero coefficients.
Thus \(P_a(u)=p_h(u^9)\), proving (1).

<a id="average"></a>
## Average over the shear parameter

I use [Den09 v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the Haar probability normalization and the integrability of the logarithm of a nonzero Laurent polynomial.
For one variable I use the [root formula derived in the Den09 source unit](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
It includes the log absolute leading coefficient and all roots with multiplicity, with integrable logarithms at circle zeros.
For \(d+et\) with \(d,e\) not both zero this gives \(\log\max(|d|,|e|)\), including the constant case.

Apply this calculation to (2) for fixed \(X\) on the circle outside the finite zero set of \(f_S(X^q)\).
Then \(|u^r P_a(u)P_a(u^{-1})|=|P_a(u)|^2\) since \(P_a\) has real coefficients.
The whole polynomial is nonzero by monicity, so its integrable logarithm allows iterated integration.
Power substitution preserves Haar probability by periodicity.
We get
\[
 m_{X,t}(F_{a,t})=\int_{\mathbb T}\log\max\bigl(|f_S(u)|,|P_a(u)|^2\bigr)\,d\nu(u).
\]
Subtracting \(m(f_S)\) gives the identity in (3), and retaining the second entry of the maximum gives the inequality.
The same power substitution proves the assertion for \(p_h,Q\).

<a id="irreducible"></a>
## Irreducibility before and after the shear

Write \(S_n(z)=1+z+\cdots+z^{n-1}\).
For odd \(n=3^s\ge9\), \(Q_n(0)=1\) and \(Q_n(-1)=1-3=-2\).
A real root in \((-1,0)\) has a reciprocal root outside the unit circle, so \(m(Q_n)>0\).
The identity
\[
 (1-z)^2Q_n(z)=(1-z^n)^2-3z^{n-1}(1-z)^2
\]
bounds the modulus of the right side by \(16\) on the circle.
Since \(m(1-z)=0\), this proves the upper bound in (4).

The coefficient of \(z^j\) in \(Q_n\) is \(j+1\) for \(0\le j<g=n-1\), and the central coefficient is \(n-3\).
For \(1\le h<g\),
\[
 p_h(z)=\sum_{j=0}^h(j+1)z^j,\qquad
 (1-z)^2p_h(z)=1-z^{h+1}\bigl((h+2)-(h+1)z\bigr).
\]
On \(|z|=1\) the squared modulus of the last parenthesis is \(1+(h+1)(h+2)|1-z|^2\).
The reverse triangle inequality followed by rationalization gives, for \(z\ne1\),
\[
 |p_h(z)|\ge
 \frac{(h+1)(h+2)}{\sqrt{1+(h+1)(h+2)|1-z|^2}+1}
 \ge \frac{h+1}{2}.
\]
The bound extends to \(z=1\) by continuity.
For \(z=X^b\) on the circle, \(z^{-g}S_n(z)^2=|S_n(z)|^2\).
Consequently
\[
 z^{-g}F_{i_h,9}(X)=|S_n(z)|^2-3+9|p_h(z)|^2
 \ge 9(h+1)^2/4-3>0.
\]
Integration proves the second bound of (4).
The leading coefficient \(h+1\) gives \(m(p_h)\ge\log(h+1)\) by the root formula, so (3) proves the third.

For \(t=0,9\), (1) is integral and its correction vanishes modulo three.
In \(\mathbb F_3[z]\), \((z-1)S_n(z)=z^n-1=(z-1)^n\), whence \(Q_n(z)=(z-1)^{2g}\) in that ring.
As \(b=9q\) is a power of three, \(F_{i_h,t}(X)\) reduces to \((X-1)^{2gb}\).
Thus \(F_{i_h,t}(1+X)\) is monic of degree \(2gb\), all lower coefficients are divisible by three, and its constant coefficient is
\[
 n^2-3+t p_h(1)^2\equiv-3\pmod 9.
\]
The [monic Eisenstein criterion, Con26d, Theorem 4.1, pp. 3–4](../audits/literature/Con26d/Yin_U001.md#con26d-u001) gives irreducibility over \(\mathbb Q\) for both translates and hence for both original polynomials.
The source unit records inspection of the monic criterion and its proof in the eight-page author-hosted edition.
The uniform divergence in (4) follows by replacing \(h\) by its lower bound \(\varepsilon g\).

<a id="placement"></a>
## Two contributions at the same difference of indices

Starting with the original \(S\), add \(D\) at \((i_j-1,k_j+1)\) and \(-D\) at \((i_j,k_j+2)\) for every \(1\le j<g\), together with their transposes.
The successive increments of \(i_j\) and decrements of \(k_j\) are four or five.
In particular \(i_1=4,\ k_1=r-5\) and \(k_{g-1}-i_{g-1}=9\).
All new positions lie in the matrix, with smaller index on the first arm \(1,\ldots,i_{g-1}\) and larger index on the second arm \(k_{g-1},\ldots,r-1\).
The two new differences of larger minus smaller index are both \(r-9j+2\).
Their contributions to \(f_S\) therefore cancel at both reciprocal exponents.

Fix \(h\) and take \(a=i_h-1\).
The leading \(a\times a\) block remains zero.
For \(j<h\) the two added positions with smaller index first both cross \(a\), so their contributions to \(P_a\) also cancel.
For \(j=h\) only the position carrying \(D\) crosses, giving exponent \(9h-2\).
For \(j>h\) neither crosses.
The original positions contribute only for \(j<h\).
This gives exactly the polynomial in (5), with leading coefficient \(-D\) since \(9h-2>9(h-1)\).
Thus (3) gives \(m_{X,t}(F_{a,t})\ge2\log D\).

On the unit circle we have \(|P_a(u)|\ge D-B\) and \(|Q(u^9)|\le2B\).
For every \(|t|=1\), (2) gives
\[
 |F_{a,t}(X)|\ge (D-B)^2-2B\ge D^2/4,
\]
where \(D\ge16B\) and \(B\ge1\).
This proves the remaining measure bounds of (5), using \(F_{a,0}=Q(X^b)\).
The same \(M\) works for all \(h\), with one crossing changed at a time.
Even with \(Q\) fixed, increasing \(D\) makes the change in total measure unbounded.

<a id="groups"></a>
## Fitting the added positions into the groups

In [v4](Yin_C_G1017_v4.md#cycle), group \(j<g\) contains the intervals
\[
 i_{j-1}<d\le i_j,\qquad k_j\le d<k_{j-1},
\]
with \(r\) also in group one.
Group \(g\) consists of the eight indices strictly between \(i_{g-1}\) and \(k_{g-1}\).
The group sizes are initially ten, nine for the intermediate groups and eight at the end.
For the second placement move the three original labels \(i_j,k_j,k_j+2\) of each group \(j<g\) to group \(j+1\) simultaneously.
These are distinct and belong to the indicated original group by the interval lengths.
The new sizes are seven, nine for the intermediate groups and eleven at the end.

The pair of indices \(i_j-1,k_j+1\) stays in group \(j\).
The original term on \(i_j,k_j\) and the added term on \(i_j,k_j+2\) lie in group \(j+1\).
The central diagonal stays in group \(g\).
Each group thus carries at most three symmetric terms, each confined to that group.
The edge from \(i_h-1\) to \(i_h\) goes from group \(h\) to group \(h+1\).

For the first interval of each original group only its last label changes group.
The next label is in the receiving group, including the first label of the central interval.
In the second interval, read in increasing order, the first and third labels move and the last stays.
The first label of the next interval \(k_{j-1}\) for \(j>1\) has moved to group \(j\), while \(k_0=r\) stays in group one.
The first label \(k_{g-1}\) after the central interval has moved to group \(g\).
The wrap from \(r\) to \(1\) remains within group one.
These checks show that each cyclic successor lies in the same or a neighboring group.
The original intervals have this property directly.

<a id="bounds"></a>
## Uniform bounds in the interleaved order

For each term use the [four-label calculation of C1017 v2](Yin_C_G1017_v2.md#integers) in the [elementary operations of v4, (4)](Yin_C_G1017_v4.md#time).
Every group has at least four labels.
With a term of coefficient \(c\), the calculation uses \(O(1+\log(1+|c|))\) operations on four labels in the group and works for both signs.
Upper shears add their symmetric matrices, so concatenating these lists within the group realizes its terms even when two terms share a label.
The maximum list length \(N\) is \(O(H)\) in the first placement and \(O(1+\log D)\) in the second.

Use \(q=4\ell+1\) a power of nine with \(\ell\ge N\) and \(\ell\ge1\).
In the first placement use the choice of v4, and in the second take the least such power, giving \(q=O(1+\log D)\).
For \(D=4gB\) we have \(\log D=O(H+\log g)\) since \(B\le g(1+\max_j|c_j|)\).
In copies \(\ell,\ldots,2\ell-1\) apply one operation per group at each time in order, padding by identities.
Use identities at other times before copy \(4\ell\).
Copy \(4\ell\) performs the rotation and the closing permutation as in [v4, (5)](Yin_C_G1017_v4.md#time).
The ordered product before the last map is precisely \(U(S)\).
Each time uses disjoint groups, and each elementary matrix and its inverse have entries of absolute value at most one by the displayed shears and exchanges of v4.

For clarity, use the [linear order of v4](Yin_C_G1017_v4.md#line) with the actual groups in each placement.
List the groups in order and within each group list bins \(0,\ldots,2\ell\).
For label \(d\) place copy zero at the end of its group facing the cyclic predecessor's group, using bin zero if they agree.
Place copy \(4\ell\) by the same rule with the successor.
Thus the closing permutation moves between equal or consecutive bins.
At times \(\ell,2\ell,3\ell\) prescribe bins \(\ell,2\ell,\ell\) respectively, interpolating in unit steps on all four runs.
Every run visits each bin at most once per label, so each bin contains at most \(4\cdot11=44\) pairs.
At each time \(j\) with \(\ell\le j<2\ell\), all labels of a group occupy the same bin for the operation at that time.
The pair \((4\ell,r)\) can be placed first in bin zero of group one since its successor is one.
Reverse the resulting list as in v4.
The bounds on displacements are unchanged.

Each permutation step moves a pair at most \(88\) places, and the operations within a bin connect pairs at distance at most \(43\).
Thus the pair distance for a nonzero matrix entry is at most \(43+88=131\).
The inverse has the same bound by undoing the permutation and then the operations.
The two [changed entries](#copies) use only the closing displacement, so their pair distance is at most \(88\).
Each pair occupies two consecutive coordinates, giving scalar bandwidth at most \(2\cdot131+1=263\).
The permutation and rotation only permute rows with signs after the disjoint elementary operations, and their inverses permute columns with signs in the product for the inverse matrix.
Together with the two zero entries replaced by \(t\) and \(-t\), respectively, this proves the stated entry bounds.

<a id="scope"></a>
## Irreducibility, embedding multiplicities and limits

For a strict record \(Q\), [v4, the cubic norm argument](Yin_C_G1017_v4.md#power) gives irreducibility of \(Q(X^{3^j})\) for every \(j\ge0\).
It applies to the unchanged determinant in either placement since \(b=9q\) is a power of three.
Powering its roots by \(b\) merges the roots above a given root of \(Q\).
No minimality through the enlarged degree is used.
The irreducibility after the change in (4) uses the specific shifted Eisenstein calculation.
Equation (5) makes no assertion of irreducibility after the change.

The measures in (1)–(5) use the characteristic polynomial once, with no division by dimension.
For the original word of v4 the [complete product over the two embeddings](Yin_C_G1017_v2.md#statement) is \(F_{a,0}^2\) and has measure \(2m_X(F_{a,0})\).
For any integral specialization, taking the coefficient norm of \(F_{a,t}\) from the same quadratic field likewise squares it because both embeddings fix all its coefficients.
The two-variable integral in (3) averages a parameter and has no such multiplicity.
The entry and bandwidth assertions for the modified matrix concern the symplectic coordinates alone.
They supply no bounded positive twist implementation of the added lower shear.

The examples exclude a uniform additive bound on the change of total measure from one such local modification, even with irreducibility on both sides.
They also exclude a uniform additive bound for the average in (3).
The prescribed input construction preserves the original measure at \(t=0\) and supplies no independent sequence of shrinking positive measures.
These obstructions leave open a lower bound using further arithmetic properties of the original records.

## Assessment history

### Decision one-entry

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:55 |
| status | proved |
| reason | I adopt (1) through (5) at the scope checked in R3116. I checked the three remaining equations after elimination, the determinant signs, the placement of the two opposite coefficients and the changed entries through the closing permutation. Translation at one gives the stated two irreducibilities in (4). The time layout gives the bound 263 in interleaved order. The proof is symbolic. I use no informal numerical evaluation as evidence. The placement for (5) keeps the original determinant and makes no irreducibility claim for the perturbed one. The new lower shear need not be a bounded positive word. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v5](#statement) | A shear changing one entry of the matrix and one of its inverse can change the total logarithmic measure by an unbounded amount even with irreducibility on both sides. A modified placement also gives an arbitrarily large loss for a prescribed original determinant after the indicated substitution. |
| argument | [Copies](#copies) | Single circuit with one extra shear. |
| argument | [Determinant](#lag) | Exact dependence on the two crossing positions. |
| argument | [Original placement](#prefix) | The polynomial formed by the initial coefficients. |
| argument | [Integrated cost](#average) | Average over the complex shear parameter. |
| argument | [Two irreducible examples](#irreducible) | Eisenstein before and after the change. |
| argument | [Prescribed polynomial](#placement) | Identical index differences and opposite coefficients. |
| argument | [Group sizes](#groups) | Preservation of neighboring successor positions. |
| argument | [Entries and bandwidth](#bounds) | Single entry in each direction and the uniform bounds. |
| argument | [Limitations](#scope) | Embedding repetitions, irreducibility and locality. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#statement) | Restricted family. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#cycle) | Cyclic shift and rotation. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#time) | Time copies. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#line) | Linear arrangement. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#power) | Irreducibility by cubic norms. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#integers) | Cost on four labels. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#statement) | Complete product for a positive word. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle average. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure in one variable. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen calculation. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Eisenstein criterion. |
| review | [R3116](../audits/reviews/Yin_R_G3116_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-entry)
