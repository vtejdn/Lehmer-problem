---
author: Yin
---

# Multiplicities in signed generalized Vandermonde determinants at separated scales

<a id="origin"></a>
## Can cancellation produce many copies of one factor?

On 31 December 2026 UTC I investigated the [signed determinant question in C1008 v1](Yin_C_G1008_v1.md#limits) as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether one can force a factor of very high multiplicity by choosing the signs and exponents without first specifying a polynomial of small positive measure.
I use the short relations among the entry exponents to test whether a factor must already occur with its full multiplicity in a determinant of small width in some direction.
Two examples show how these relations can leave only one direction and how the entire order can occur in a single diagonal entry after local reduction.

<a id="statement"></a>
## Bounds in terms of the entry exponents

Let \(n\ge2\), let \(a_i,b_j\) be integers and let \(\epsilon_{ij}\in\{-1,1\}\) for \(1\le i,j\le n\).
Put
\[
 w_{ij}=a_i b_j,\qquad M(z)=(\epsilon_{ij}z^{w_{ij}})_{i,j=1}^n,
 \qquad D(z)=\det M(z)\ne0 .
\]
Repeated entries in either list of exponents are allowed.
Remove a Laurent monomial from \(D\) when taking polynomial factors.
Let \(P\in\mathbb Z[z]\) be a primitive irreducible factor of positive degree having a nonzero root \(\alpha\) of infinite multiplicative order.
Write \(k=\operatorname{ord}_P D=\operatorname{ord}_\alpha D\).
All logarithms are natural and the total logarithmic Mahler measure of a nonzero polynomial is the logarithm of the absolute leading coefficient plus the sum of \(\log\max(1,|\beta|)\) over its roots \(\beta\) with multiplicity.

Identify arrays with \(N=n^2\) entries with vectors in row order and use the Euclidean scalar product.
For a sufficiently large absolute constant \(C_0\ge1\) set
\[
 \begin{split}
 W&=\sqrt{2n},\qquad H=\log(n!),\qquad U=\log\big(4NW(1+H)\big),\\
 R_n&=4C_0 N^{13/2}W(1+H)U^4 .
 \end{split}                                                        \tag{1}
\]
Let \(V(w)\) be the space of real arrays \(u\) satisfying
\[
 c\cdot u=0
 \quad\text{for all } c\in\mathbb Z^N
 \text{ with } c\cdot w=0\text{ and }\|c\|_2\le R_n .
\]
For an integral array \(u\) put
\[
 S(u)=\left\{\sum_{i=1}^n u_{i,\sigma(i)}\ \middle|\ \sigma\in S_n\right\},
 \qquad \Delta(u)=\max S(u)-\min S(u),
\]
where \(S_n\) is the permutation group.

**Directions preserving short relations.**
For every collection of integral arrays in \(V(w)\) whose real span contains \(w\), some member \(u\) satisfies
\[
                    k\le |S(u)|-1\le\Delta(u).                       \tag{2}
\]
Without any separation assumption one has the absolute bound
\[
                         k\ll n^7\log n .                            \tag{3}
\]

**Separated scales.**
Suppose that for integers \(T\ge2\), \(B\ge1\) and \(d\ge0\) one has
\[
 w=\sum_{h=0}^d T^h u_h,\qquad
 u_h\in\mathbb Z^N,\qquad \|u_h\|_\infty\le B,\qquad T>nBR_n .
\]
Then
\[
                         \boxed{k\le 2nB.}                           \tag{4}
\]
The number of scales is unrestricted.
In particular \(B=O(\log n)\) excludes \(k/(n\log n)\to\infty\) in this construction.
For \(a_i=T^{r_i}\) and \(b_j=T^{s_j}\) with arbitrary nonnegative integer exponents and \(T>nR_n\), one has \(k\le n\), including coincidences among the sums \(r_i+s_j\).

**Examples.**
Fix
\[
                         p(z)=z^6+z^5+z^3+z+1 .
\]
It is irreducible and reciprocal, with a unique root \(\alpha\) outside the closed unit disk, and \([\mathbb Q(\alpha^m):\mathbb Q]=6\) for every integer \(m\ge1\).

* For each \(s=5r\) with \(r\ge1\) an integer, there is a matrix \(M\) of size \(s\) with all \(\epsilon_{ij}=1\), distinct exponents within each list, \(P=p\), \(k=1\) and \(V(w)=\mathbb R w\).
  Every nonzero integral \(u\in V(w)\) satisfies \(|S(u)|-1\ge\binom{s}{2}\).
* For every such \(s\) and every integer \(L\ge3\), there is a signed matrix of size \(n=2Ls\) with repeated exponents, \(P=p\), \(k=L\) and \(\operatorname{rank}M(\alpha)=n-1\).
  Again \(V(w)=\mathbb R w\), and every nonzero integral \(u\in V(w)\) satisfies \(|S(u)|-1\ge L\binom{s}{2}\).
  Over \(\mathbb C[[t]]\) the matrix \(M(\alpha+t)\) has diagonal orders \(0,\ldots,0,L\) under invertible row and column operations.

<a id="measure"></a>
## The multiplicity and the measure of the factor

Replacing \(a_i,b_j\) by \(a_i-a_0,b_j-b_0\) for fixed integers \(a_0,b_0\) changes the exponent in each entry by \(-a_i b_0-a_0 b_j+a_0b_0\).
These changes multiply rows and columns by Laurent monomials.
Taking \(a_0=\min_i a_i\) and \(b_0=\min_j b_j\) therefore gives the nonnegative exponents of [C1008 v1](Yin_C_G1008_v1.md#limits) with the same orders at every nonzero point.
The tests in (1)–(4) use the particular array \(w\) in their hypotheses.

By [Gauss's lemma for primitive products, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), clearing denominators and removing contents preserves the multiplicity of \(P\) over \(\mathbb Q\).
Indeed the product of the primitive factors is primitive, so its rational scalar in an integral polynomial must be an integer.
The polynomial \(P\) is irreducible over \(\mathbb Q\) by the same argument and has simple roots in characteristic zero.
A rational polynomial vanishing at \(\alpha\) is divisible by \(P\) over \(\mathbb Q\), proving the equality of the two orders.
The [measure estimate for the signed determinant](Yin_C_G1008_v1.md#limits) now gives
\[
                 0<m(P)\le m(D)/k\le n\log n/(2k).                  \tag{5}
\]
Here \(m(D)\) is unchanged by a Laurent monomial.
In particular \(P\) qualifies for the positive measure conclusion of the common quotient theorem.

<a id="quotient"></a>
## Keeping the order in a quotient of the exponent lattice

Use the \(N\) independent variables \(X_{ij}\) and put
\[
 F(X)=\det(\epsilon_{ij}X_{ij}),\qquad
 A(c)=c\cdot w\quad(c\in\mathbb Z^N).
\]
The monomials of \(F\) have distinct permutation matrices as exponents, each with squared norm \(n\).
The difference of two of them has at most \(2n\) nonzero entries, all of absolute value one.
Thus the support diameter is at most \(W\) and the support lies in \([-1,1]^N\).
The image \(F_A=D\) is nonzero and the sum \(\ell(D)\) of the absolute coefficients after all cancellations is at most \(n!\).

Apply [C147 v308, (1)–(3) and the order assertion](Yin_C_G0147_v308.md#statement) to the single polynomial \(F\), the map \(A\) to \(\mathbb Z\), the bounds \(W,H\) in (1) and error \(1/2\).
The radius there is exactly \(R_n\) in (1).
The [construction of the lattice](Yin_C_G0147_v308.md#greedy) chooses its generators among the integral relations of norm at most \(R_n\).
Write \(\Lambda\) for that saturated lattice, \(\Gamma=\mathbb Z^N/\Lambda\) for the free abelian quotient and \(\pi\) for its quotient map.
Write \(F^\Lambda\in\mathbb Z[\Gamma]\) for the image of \(F\) under \(\pi\).
Both \(A\) and each integral \(u\in V(w)\), acting by scalar product, induce maps on \(\Gamma\).
Denote these maps by \(\bar A\) and \(\bar u\).

Since \(P\) has positive measure, the order assertion gives an irreducible \(Q\in\mathbb Z[\Gamma]\) dividing \(F^\Lambda\) with
\[
 \operatorname{ord}_Q F^\Lambda=k,\qquad
 \operatorname{ord}_P Q_{\bar A}=1 .                                 \tag{6}
\]
In particular the image \(Q_{\bar A}\) is nonzero and has at least two distinct exponents.
Choose \(\gamma,\gamma'\) in the support of \(Q\) with \(\bar A(\gamma-\gamma')\ne0\).
For a collection as in (2), express \(w\) as a finite real linear combination of its members.
Evaluating on any lift of \(\gamma-\gamma'\) shows that some member \(u\) satisfies \(\bar u(\gamma-\gamma')\ne0\).
This use of \(u\) needs only its vanishing on \(\Lambda\).
It allows \(u\) to have additional short relations.

<a id="orders"></a>
## Counting the powers in one direction

Let \(K\) be the fraction field of \(\mathbb Z[\Gamma]\) and denote the monomial of exponent \(\eta\) in this ring by \(X^\eta\).
For the chosen \(u\), apply the homomorphism
\[
      X^\eta\longmapsto X^\eta y^{\bar u(\eta)}
                    \quad\text{into } K[y^{\pm1}] .
\]
It is injective by evaluation at \(y=1\).
Distinct monomials contributing to the same power of \(y\) are linearly independent over \(\mathbb Q\) in the group ring.
The image of \(Q\) thus has at least two powers of \(y\) and has a nonzero root in an algebraic closure of \(K\) after removing a Laurent monomial.
By (6) the image of \(F^\Lambda\) vanishes there to order at least \(k\).
Its powers of \(y\) belong to \(S(u)\).

For clarity, the [Euler derivative argument in C345 v330](Yin_C_G0345_v330.md#multiplicity) works over any field of characteristic zero.
For distinct integers \(e_j\) and nonzero coefficients \(d_j\), an order of at least \(h\) at \(\xi\ne0\) for \(\sum_{j=1}^h d_j y^{e_j}\) would imply
\[
              \sum_{j=1}^h e_j^i d_j \xi^{e_j}=0
                       \qquad(0\le i<h)
\]
by applying \((y\,d/dy)^i\), with power zero interpreted as one.
The coefficient matrix on the \(d_j\xi^{e_j}\) has determinant \(\prod_{j<l}(e_l-e_j)\ne0\), a contradiction.
This proves the first inequality of (2).
The second follows because an interval of integral width \(\Delta(u)\) contains at most \(\Delta(u)+1\) integers.

For (3) use [C147 v301, (2)](Yin_C_G0147_v301.md#statement) directly on \(F\) and \(w\), with dimension \(N=n^2\), box radius one, logarithmic length \(\log\ell(D)\) and the nontorsion zero \(\alpha\) of order \(k\).
With \(Z=N\log(2N)\) it gives
\[
 k\ll \log\ell(D)\left(\frac Z{\log(2+Z)}\right)^3
    \ll (n\log n)N^3=n^7\log n ,
\]
since \(\log(2+Z)\ge\log N\) and \(\log\ell(D)\le H\).
The shortened substitution in that result can change the zero.
Only its order bound is used here.

<a id="digits"></a>
## Separating the scales

For any relation \(c\) in the definition of \(V(w)\) one has
\[
  \sum_{h=0}^d T^h(c\cdot u_h)=0,\qquad
  |c\cdot u_h|\le \|c\|_2\|u_h\|_2\le R_n nB<T .
\]
Reduction modulo \(T\) forces \(c\cdot u_0=0\).
Division by \(T\) and repetition force each \(c\cdot u_h=0\).
Hence all \(u_h\) belong to \(V(w)\), and their span contains \(w\).
Every sum in \(S(u_h)\) lies in \([-nB,nB]\), proving (4) by (2).
For the two lists of powers of \(T\), take \((u_h)_{ij}\) equal to one if \(r_i+s_j=h\) and zero otherwise.
Then every sum lies in \([0,n]\), as required.

<a id="factor"></a>
## A fixed reciprocal factor

For \(x=z+z^{-1}\) and \(z\ne0\) one has
\[
 z^{-3}p(z)=f(x),\qquad f(x)=x^3+x^2-3x-1 .
\]
The only possible rational roots of the monic cubic are \(1,-1\), and neither is a root.
The values at \(-3,-2,-1,0,2\) are respectively \(-10,1,2,-1,5\).
Hence there is one root \(x_0\) in \((-3,-2)\) and the other roots lie in \((-1,0)\) and \((0,2)\).
Under the real embedding of \(\mathbb Q(x_0)\) taking \(x_0\) to the root in \((-1,0)\), the element \(x_0^2-4\) has negative image.
It cannot be a square in \(\mathbb Q(x_0)\).
The quadratic \(z^2-x_0z+1\) is therefore irreducible over that field.
Its root \(\alpha<-1\) generates a field containing \(x_0\) and of degree six over \(\mathbb Q\).
This proves irreducibility of \(p\).
The second root of this quadratic is \(\alpha^{-1}\), and both roots above each of the other two trace values lie on the unit circle.
Thus \(\alpha\) is the unique root of largest modulus and \(m(p)=\log|\alpha|>0\).

For every \(m\ge1\) the only common root of \(p(X)\) and \(X^m-\alpha^m\) is \(\alpha\), by its modulus.
Their monic greatest common divisor over \(\mathbb Q(\alpha^m)\) is \(X-\alpha\), since the Euclidean algorithm gives the same monic divisor over \(\mathbb C\).
It follows that \(\mathbb Q(\alpha^m)=\mathbb Q(\alpha)\).

<a id="alternant"></a>
## Large gaps with only one direction

Take \(s=5r\), \(T=2s^2\), \(c_0=0\) and \(c_{h+1}=Tc_h+7\) for \(0\le h<r-1\).
Use the row and column lists
\[
 \mathcal A=(0,1,\ldots,s-2,s),\qquad
 \mathcal B=\bigcup_{h=0}^{r-1}
       \big(c_h+\{0,1,3,5,6\}\big)
\]
in increasing order.
The gaps \(c_{h+1}-c_h\ge7\) ensure that the columns are distinct.
Write \(A_s(z)=(z^{a_i b_j})\) for this \(s\)-by-\(s\) matrix.

With \(X_j=z^{b_j}\), the row of powers \(X_j^s\) equals \((\sum_j X_j)\) times the row of powers \(X_j^{s-1}\) plus a linear combination of rows of powers \(0,\ldots,s-2\).
This follows by evaluating \(\prod_j(X-X_j)\) at each \(X_j\).
The resulting determinant is
\[
 \det A_s(z)=
 \prod_{i<j}(z^{b_j}-z^{b_i})\ p(z)\sum_{h=0}^{r-1}z^{c_h}.         \tag{7}
\]
Indeed \(\sum_j X_j=p(z)\sum_h z^{c_h}\).
For the ordinary Vandermonde determinant used here and in the [power count](#orders), see [Kra99, arXiv v3, p. 5, (2.1)](../literature/pdf/Kra99--arxiv-v3.pdf#page=5).
For rows of powers \(0,\ldots,s-1\), the determinant vanishes when two variables coincide and hence is divisible by the product of the pairwise differences.
Equality of the total degrees leaves a constant quotient, equal to one by the coefficient of \(\prod_j X_j^{j-1}\).

At \(\alpha\) the Vandermonde product is nonzero since the exponents are distinct and \(\alpha\) has infinite order.
The final sum in (7) equals one when \(r=1\).
When \(r>1\), every \(c_h\) with \(h\ge1\) is odd because \(T\) is even.
Then \(1+\sum_{h=1}^{r-1}\alpha^{c_h}<0\) since already \(\alpha^7<-1\).
Thus the determinant has order exactly one at \(\alpha\).
Its order at one is \(\binom{s}{2}\), since each difference has a simple zero there, \(p(1)=5\) and the sum has value \(r\).

Index entries by their row and column exponents \(a,b\).
For the short relations we use the identities
\[
 \begin{split}
 w_{a,b}&=a w_{1,b},\qquad w_{1,0}=0,\\
 w_{1,c_h+e}&=w_{1,c_h}+e w_{1,1}
                         \qquad(e\in\{0,1,3,5,6\}),\\
 w_{1,c_{h+1}}&=T w_{1,c_h}+7w_{1,1}\qquad(0\le h<r-1).
 \end{split}                                                        \tag{8}
\]
After collecting any coincident coordinates, each relation has an integral coefficient vector of Euclidean norm at most \(\max(s+1,T+8)\), by summing the absolute coefficients in (8).
It is less than \(R_s\) by (1), since \(s\ge5\), \(T=2s^2\) and \(C_0\ge1\).
For \(u\in V(w)\) the same identities hold with \(u\) in place of \(w\).
Induction gives \(u_{1,c_h}=c_h u_{1,1}\), then \(u_{1,b}=b u_{1,1}\) and \(u_{a,b}=ab u_{1,1}\).
This proves \(V(w)=\mathbb R w\).

A nonzero scalar multiple of \(w\) has the same number of distinct permutation sums as \(w\).
The support size of \(\det A_s\) is at most \(|S(w)|\).
Applying the [Euler derivative argument](#orders) at one gives \(|S(w)|-1\ge\binom{s}{2}\).
Along growing \(s\), even the number of powers left after cancellation exceeds every fixed multiple of \(s\log s\).
The relation bound in (2) alone thus leaves room for large orders although (7) gives order one at the stated root.

<a id="blocks"></a>
## Concentrating the order at a point of corank one

Write \(A=A_s\).
The matrix \(A(\alpha)\) has rank \(s-1\).
Indeed the determinant vanishes and its derivative is nonzero, so some cofactor is nonzero by differentiation of the determinant expansion.
Choose nonzero complex vectors \(x,y\) spanning the right and left kernels, with \(A(\alpha)x=0\) and \(y^{\mathsf T}A(\alpha)=0\).
Choose indices \(i,j\) such that \(y_i x_j\ne0\).
Let \(E(z)\) have the single nonzero entry \(z^{a_i b_j}\) at \((i,j)\), giving \(y^{\mathsf T}E(\alpha)x\ne0\).

For \(L\ge3\) set \(m=Ls\).
Form an \(m\)-by-\(m\) block upper bidiagonal matrix \(B(z)\) with \(L\) diagonal blocks \(A\) and \(L-1\) superdiagonal blocks \(E\).
Its row and column lists are \(L\) repetitions of \(\mathcal A\) and \(\mathcal B\), so every occupied entry has its prescribed monomial.
By triangularity \(\det B=(\det A)^L\), of order \(L\) at \(\alpha\).
For a kernel vector with blocks \(v_1,\ldots,v_L\), the last equation gives \(v_L\in\mathbb C x\).
Whenever \(v_{h+1}=\lambda x\), the preceding equation gives
\[
 A(\alpha)v_h+E(\alpha)\lambda x=0,\qquad
              \lambda y^{\mathsf T}E(\alpha)x=0 .
\]
Thus \(v_{h+1}=0\) and \(v_h\in\mathbb C x\).
It follows that precisely the vectors \((\lambda x,0,\ldots,0)\) form the kernel.
In particular \(\operatorname{rank} B(\alpha)=m-1\).

Let \(C\) vanish on the occupied entries of \(B\) and have the prescribed monomial with an independent sign at every other entry.
There is a choice with \(\det C(\alpha)\ne0\).
To see this, match row block \(h\) to column block \(h-1\) cyclically, matching equal positions within blocks.
All these positions are available because \(L\ge3\).
The corresponding monomial in the sign variables occurs in the determinant with nonzero coefficient, as \(\alpha\ne0\) and two different permutations use different sets of entries.
Multiplying the determinant by that sign monomial and averaging over all sign choices gives exactly this coefficient.
Every other term has some sign to an odd power and averages to zero.
Fix a choice for which the determinant is nonzero at \(\alpha\).

Now use the \(2m\)-by-\(2m\) matrix
\[
 M(z)=\begin{pmatrix} B+C&B-C\\ B-C&B+C\end{pmatrix}.
\]
The disjoint complementary supports ensure that every entry is a signed monomial with the required exponent for the doubled lists.
The constant change of coordinates \((v,w')\mapsto(v+w',v-w')\) conjugates \(M\) to \(\operatorname{diag}(2B,2C)\).
Consequently
\[
 \det M=2^{2m}(\det A)^L\det C,\qquad
 \operatorname{ord}_{\alpha}\det M=L,\qquad
 \operatorname{rank} M(\alpha)=(m-1)+m=2m-1 .                          \tag{9}
\]
This construction gives a nonzero integral determinant without zero entries.

For the repeated lists, equality of entries of the exponent array with the same pair of labels is enforced by relations of norm at most \(\sqrt2\).
On one copy of each list, (8) applies with the same \(T\) and with \(R_{2m}\ge R_s\).
Hence \(V(w)=\mathbb R w\) also for this matrix.
At one, (7) and (9) give order at least \(L\binom{s}{2}\), since \(C\) has polynomial entries.
The support bound at one again gives \(|S(u)|-1\ge L\binom{s}{2}\) for each nonzero integral \(u\in V(w)\).

<a id="local"></a>
## Local diagonal orders

For any matrix in the statement expand its entries at \(z=\alpha+t\) in \(\mathbb C[[t]]\).
Negative exponents are allowed since \(\alpha\ne0\).
The diagonal reduction here is the local case of Smith normal form, as in [Sta16b, arXiv v2, Theorem 2.1(4), p. 2](../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) and [Theorem 2.4, p. 3](../literature/pdf/Sta16b--arxiv-v2.pdf#page=3).
The following argument gives the needed facts directly.

Every nonzero series is a power of \(t\) times a unit, since a series with nonzero constant coefficient has an inverse obtained successively by comparing coefficients.
A series of least order in a nonzero ideal therefore generates that ideal.
Choose a nonzero matrix entry of least order \(\nu_1\), move it to the upper left and multiply its row by a unit to make the entry \(t^{\nu_1}\).
It divides all entries, so row subtraction clears the rest of its column and column subtraction clears the rest of its row.
The remaining submatrix still has all entries divisible by \(t^{\nu_1}\).
Its determinant is nonzero because the original determinant is nonzero as a series and the operations are invertible.
Repeating gives diagonal entries \(t^{\nu_i}\) with \(0\le \nu_1\le\cdots\le\nu_n\).
For each \(j\), the ideal generated by the \(j\)-rowed minors is unchanged, since multilinearity expresses the new minors as linear combinations of the old ones and the inverse operations give the reverse inclusion.
For the diagonal matrix the least order of these minors is \(\nu_1+\cdots+\nu_j\), which determines all \(\nu_i\) uniquely.

The determinant changes by a unit and the operations remain invertible at \(t=0\).
Thus
\[
       k=\sum_{i=1}^n\nu_i,\qquad
       n-\operatorname{rank} M(\alpha)=\#\{i\mid \nu_i>0\}.           \tag{10}
\]
Equation (9) now gives a single positive order \(L\).
In particular \(s=5\) and \(L\to\infty\) give \(\nu_n=n/10\), excluding a uniform \(O(\log n)\) bound on the largest order.

<a id="limits"></a>
## What a bound on the number of large orders would imply

For arbitrary data in the statement the estimate
\[
              \#\{i\mid \nu_i\ge q\}\le Cn/q
                         \qquad(q\in\mathbb Z_{\ge1})                 \tag{11}
\]
with an absolute constant \(C\ge1\) is a proposed sufficient condition.
It would force the count to vanish for \(q>Cn\).
Summing the counts and using (10) would give \(k\le Cn(1+\log(Cn))\).
The examples satisfy (11) at the specified root with \(C=1\).
Their factor \(p\) has fixed positive measure.

The remaining problem is to control the sum in (10) uniformly even when every nonzero integral direction in \(V(w)\) has many distinct permutation sums.
Neither (11) nor the unrestricted bound \(k=O(n\log n)\) follows from the estimates here.
The existence of a sequence with \(k/(n\log n)\to\infty\), which would give \(m(P)\to0^+\) by (5), remains open.

## Assessment history

### Decision separated-entry-scales

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:53 |
| status | proved |
| reason | I adopt (2) through (10) and the conditional implication from (11) after R3029. I checked the order preservation before evaluation, the direction with nonzero width on the factor, and that large gaps in the example do not yield independent directions. The second example concentrates the whole order in one local diagonal entry. Formula (11) is a proposed test only. The estimates here do not decide the unrestricted total multiplicity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v2](#statement) | A short relation on each scale bounds multiplicity in signed determinants with separated entry exponents, while coupled examples can retain just one direction. |
| argument | [Factor cost](#measure) | Link to small measure. |
| argument | [Order preservation](#quotient) | From the specialized polynomial to the quotient. |
| argument | [One direction](#orders) | Counting permutation sums by differentiation. |
| argument | [Separated digits](#digits) | No limit on the number of scales. |
| argument | [Example polynomial](#factor) | Irreducibility and preservation of degree. |
| argument | [Coupled exponents](#alternant) | Only one direction despite large gaps. |
| argument | [Repeated factor](#blocks) | Corank one with growing order. |
| argument | [Diagonal orders](#local) | Reduction over the formal series ring. |
| argument | [Conditional implication](#limits) | What the proposed count would imply. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#limits) | Signed determinant and row norm estimate. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Factoring after clearing content. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#statement) | Simultaneous quotient and preservation of orders. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#greedy) | Short generators of the quotient relations. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#multiplicity) | Derivative bound by the number of terms. |
| dependency | [C147 v301](Yin_C_G0147_v301.md#statement) | Multiplicity without separation. |
| review | [R3029](../audits/reviews/Yin_R_G3029_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-separated-entry-scales)
