---
author: Yin
---

# Coefficient sections and discriminants of polynomial solutions of differential equations

<a id="origin"></a>
## The question about one solution

On 30 December 2026 UTC a research delegate for Yin developed this test of the [differential equation for a reciprocal polynomial](../strategies/Yin_S_G0071.md#mechanism) in the investigation of [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract).
The [question about the size of the equation](../strategies/Yin_S_G0071.md#extent) asks what information survives when the order and the coefficient degrees grow with the degree of the solution.
An initial suggestion was that a bound on the dimension of the solution space modulo a prime would bound the rank of the coefficient sections of one solution by the order.
The [degree-eight example](#example) disproves this implication.
When the solution space has dimension one, cofactors bound the degree left after removing the common factor of the sections.

<a id="statement"></a>
## Rank and divisibility for a single polynomial

Let \(P(z)=\sum_{n=0}^N c_nz^n\) be monic in \(\mathbb Z[z]\), with \(N\ge1\) and \(c_0=\pm1\).
Set \(c_n=0\) outside \([0,N]\).
Suppose that for integers \(r\ge1\) and \(h\ge0\) we have
\[
 \theta=z\,d/dz,\qquad
 L=\sum_{i=0}^r A_i(z)\theta^i=\sum_{j=0}^h z^j Q_j(\theta),
 \qquad LP=0,                                             \tag{1}
\]
where \(A_i\in\mathbb Z[z]\) have degree at most \(h\) and \(Q_j(X)=\sum_{i=0}^r [z^j]A_i(z)X^i\).
Assume the coefficients of the \(Q_j\) together have gcd one, as obtained by clearing denominators and removing the content of any nonzero rational equation.

Fix any prime \(p\), write a bar for reduction modulo \(p\), and put \(t=z^p\), \(K=\mathbb F_p(t)\) and \(E=\mathbb F_p(z)\).
Define
\[
 \bar P(z)=\sum_{b=0}^{p-1}z^b P_b(t),\qquad
 P_b(t)=\sum_{k\ge0}\bar c_{b+pk}t^k,\qquad
 C_p=(\bar c_{b+pk})_{\substack{0\le b<p\\0\le k\le\lfloor N/p\rfloor}} .
\]
Let \(G_p\) be the monic gcd of the \(P_b\) in \(\mathbb F_p[t]\), and set
\[
 \rho_p=\operatorname{rank}_{\mathbb F_p} C_p,\qquad
 g_p=\dim_K\ker(\bar L\text{ on }E).
\]
Let \(J_p\) consist of those \(j\) for which \(\bar Q_j(b)\ne0\) for at least one \(b\in\mathbb F_p\).
If \(J_p\) is empty, \(\bar L\) acts as zero and \(g_p=p\).
This case requires \(p\le r\).
Otherwise put \(u=\min J_p\), \(v=\max J_p\) and define
\[
 w_p=v-u,\qquad s_p=\#\{b\in\mathbb F_p:\bar Q_u(b)=0\}.
\]
Then
\[
 \begin{aligned}
 1\le g_p&\le s_p\le\min(r,p-1),\\
 \rho_p&\le \min\left\{p,\lfloor N/p\rfloor+1,
                   s_p+\max(w_p-1,0)\right\}.
 \end{aligned}                                            \tag{2}
\]

Whenever \(g_p=1\), put \(D_p=N-p\deg G_p\).
For every such prime,
\[
 0\le D_p\le(p-1)w_p,\qquad
 \rho_p\le 1+\lfloor D_p/p\rfloor .                         \tag{3}
\]
If \(P\) is squarefree over \(\mathbb Q\), let \(\Delta=\operatorname{disc}P\) be its polynomial discriminant and normalize \(v_p(p)=1\).
With \(x_+=\max(x,0)\), we have
\[
 v_p(\Delta)\ge p\deg G_p
 \ge p\left\lceil\frac{(N-(p-1)w_p)_+}{p}\right\rceil
 \qquad(g_p=1).                                           \tag{4}
\]
For monic \(P\) its [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) is \(\mu=m(P)=\sum_{P(\alpha)=0}\log\max(1,|\alpha|)\), with natural logarithms.
Then
\[
 \sum_{p:\,g_p=1}
 p\left\lceil\frac{(N-(p-1)w_p)_+}{p}\right\rceil\log p
 \le \log|\Delta|\le N\log N+2(N-1)\mu .                  \tag{5}
\]
Replacing \(w_p\) by \(h\) gives a possibly weaker bound in (3)–(5).

For \(r=2\) write \(L=A\theta^2+B\theta+C\).
At an odd prime the condition \(g_p=2\) requires \(\bar A\ne0\) and
\[
 -\frac{\bar B}{z\bar A}=\frac{W'}{W}
 \quad\text{for some }W\in E^\times .                     \tag{6}
\]
In particular, every finite pole over \(\overline{\mathbb F}_p\) must be simple with residue in \(\mathbb F_p\).
A drop in order or failure of this pole condition forces \(g_p=1\) at an odd prime.
At \(p=2\), \(g_2=1\) exactly when \(\bar A+\bar B\ne0\).
For squarefree \(P\) and \(h>0\) the primes with \(g_p=1\) satisfy
\[
 \sum_{\substack{p\le 1+N/(2h)\\g_p=1}}\log p
 \le 2\log N+4(1-1/N)\mu .                               \tag{7}
\]

For \(N=2d\) and \(r=2\), the first coefficient degree bound guaranteed by counting unknowns is \(h=d\).
For squarefree \(P\), putting \(h=d\) in place of \(w_p\) in (4) gives a zero lower bound at every odd prime with \(g_p=1\).
At \(p=2\) it gives \(2\lceil d/2\rceil\) if \(g_2=1\).
The reciprocal polynomial \(1-z^3-z^4-z^5+z^8\) requires \(h\ge4\) for any nonzero equation of order at most two.
It admits one at \(h=4\) with \(g_3=1\), \(\rho_3=3\) and \(D_3=2w_3=8\).
Every such equation at \(h=4\) acts as zero modulo two.

<a id="sections"></a>
## The two dimensions

The powers \(1,z,\ldots,z^{p-1}\) form a basis of \(E\) over \(K\).
Clearing denominators gives independence by the distinct residue classes of the exponents, and \(z^p=t\) gives the upper bound \(p\) on the degree.
The derivation \(\theta\) kills \(K\) and multiplies \(z^b\) by \(b\).
In particular its constants in \(E\) are exactly \(K\).
On \(z^b\) the operator \(\bar L\) gives \(\sum_j\bar Q_j(b)z^{b+j}\).
The exponents in this sum are distinct, so the operator is zero exactly when \(J_p\) is empty.
For \(p>r\), primitivity gives at least one nonzero reduced polynomial of degree less than \(p\), which cannot vanish on all of \(\mathbb F_p\).

When \(J_p\ne\varnothing\), multiplication on the left by \(z^{-u}\) preserves the kernel.
Write \(w=w_p\) and \(q_j(b)=\bar Q_{u+j}(b)\) for \(0\le j\le w\).
The resulting matrix in the displayed basis has entries
\[
 S_{ab}(t)=
 \sum_{\substack{0\le j\le w\\b+j\equiv a\pmod p}}
 q_j(b)t^{(b+j-a)/p},\qquad 0\le a,b<p .                 \tag{8}
\]
Every exponent of \(t\) is nonnegative.
At \(t=0\) the matrix is lower triangular with diagonal \(q_0(b)\).
The principal submatrix on the indices with nonzero diagonal is invertible there, so \(S\) has rank at least \(p-s_p\) over \(K\).
The nonzero solution \(\bar P\) gives \(g_p\ge1\).
Since \(\bar Q_u\) has degree at most \(r\) and takes a nonzero value, it has at most \(\min(r,p-1)\) roots in \(\mathbb F_p\).

Taking the constant coefficient in \(z^{-u}\bar L\bar P=0\) gives \(q_0(0)=0\) since \(c_0=\pm1\).
Let \(R_b\) be row \(b\) of \(C_p\).
For \(w\le b<p\), taking the coefficients at all \(b+pk\) gives
\[
 q_0(b)R_b+\sum_{j=1}^w q_j(b-j)R_{b-j}=0.
\]
If \(w=0\), only the \(s_p\) rows indexed by zeros of \(q_0\) can be nonzero.
When \(1\le w<p\), each row with \(b\ge w\) and \(q_0(b)\ne0\) is a combination of earlier rows.
Since \(q_0(0)=0\), at most \(s_p-1\) rows beyond the first \(w\) can enlarge the span.
For \(w\ge p\), the row count already implies (2).
The column count gives the remaining bound.

<a id="cofactors"></a>
## Removing the common factor of the sections

Suppose \(g_p=1\).
Over \(E\) conjugate \(S(z^p)\) by \(Z=\operatorname{diag}(1,z,\ldots,z^{p-1})\).
The matrix
\[
 H=ZS(z^p)Z^{-1},\qquad
 H_{ab}=\sum_{\substack{0\le j\le w\\b+j\equiv a\pmod p}}q_j(b)z^j
\]
has polynomial entries of degree at most \(w\), since the extra power from conjugation is \(z^{a-b}\).
Extending scalars preserves the rank \(p-1\), as seen from the minors.
Write \(U_b=P_b/G_p\).
The vector
\[
 V=(z^b U_b(z^p))_{0\le b<p}
\]
lies in the kernel of \(H\), since \(S(t)(P_b(t))_b=0\) and \(G_p(z^p)\) is a common scalar.

The entries of \(V\) have gcd one in \(\mathbb F_p[z]\).
Indeed, a polynomial combination of the \(U_b(t)\) equals one, and substituting \(z^p\) preserves the identity.
Any common irreducible factor of the entries would therefore have to divide \(z\).
The entry \(U_0(z^p)\) has nonzero constant term because \(P_0(0)=\bar c_0\ne0\).
The sum of the entries of \(V\) is \(\bar P(z)/G_p(z^p)\).
Monomials from different entries have different residues of their exponents modulo \(p\), so the maximum degree of the entries equals the degree \(D_p\) of this sum.

Some column \(Y\) of the adjugate of \(H\) is nonzero because a minor of size \(p-1\) is nonzero.
The cofactor identity gives \(HY=0\), hence \(Y=\lambda V\) with \(\lambda\in E^\times\).
A polynomial combination of the entries of \(V\) equals one, so the same combination of the entries of \(Y\) equals \(\lambda\).
Thus \(\lambda\) is a polynomial.
Every entry of \(Y\) has degree at most \((p-1)w\), giving \(D_p\le(p-1)w\).
The rows of \(C_p\) are the coefficient vectors of the \(P_b\).
Since multiplication by \(G_p\) is injective, \(\rho_p\) is also the dimension of the span of the \(U_b\) over \(\mathbb F_p\).
Every nonzero \(U_b\) has degree at most \(\lfloor D_p/p\rfloor\) by the formula for \(V\).
This proves (3).

<a id="primes"></a>
## Divisibility of the polynomial discriminant

Assume now that \(P\) is squarefree over \(\mathbb Q\) and fix a prime with \(g_p=1\).
Since \(G_p(z^p)\) has derivative zero, the factorization \(\bar P(z)=G_p(z^p)\sum_b V_b\) shows that \(G_p(z^p)\) divides both \(\bar P\) and \(\bar P'\).
Write \(F=\gcd(\bar P,\bar P')\) and \(e=\deg F\), so \(e\ge p\deg G_p\).
Consider multiplication by \(P'\) on \(\mathbb Z[z]/(P)\) in the power basis, with integral matrix \(T\) because \(P\) is monic.
Over \(\mathbb C\), evaluation at the distinct roots identifies this map with componentwise multiplication by \(P'(\alpha)\).
Multiplying the root differences gives
\[
 \det T=\prod_{P(\alpha)=0}P'(\alpha)
       =(-1)^{N(N-1)/2}\Delta .
\]
Reduction modulo \(p\) gives multiplication by \(\bar P'\) on \(\mathbb F_p[z]/(\bar P)\).
The quotient by its image is \(\mathbb F_p[z]/(\bar P,\bar P')=\mathbb F_p[z]/(F)\), of dimension \(e\).
Choose an invertible matrix over \(\mathbb F_p\) that transforms \(\bar T\) by row operations to a matrix with \(e\) zero rows.
Its integer lift \(M\) has determinant prime to \(p\), and \(MT\) has \(e\) rows divisible by \(p\).
Hence \(p^e\mid\det T\).
This is the [row argument for a modular nullity](Yin_C_G0933_v1.md#discriminants) applied to the polynomial quotient, which also allows reducible squarefree \(P\).
Now (3) gives \(p\deg G_p\ge N-(p-1)w_p\), and rounding up to a nonnegative multiple of \(p\) gives (4).

The lower bound in (5) follows from prime factorization of the nonzero integer \(|\Delta|\).
Only primes dividing this integer can have positive summands.
The upper bound for \(N\ge2\) is [Mahler's discriminant inequality, Theorem 1, p. 261](../literature/pdf/Mah64--reprint.pdf#page=6).
We give the [local Vandermonde argument](../audits/literature/DK25/Yin_U001.md#complete-finite-proof-and-normalization) for this normalization.
The squared absolute determinant of the Vandermonde matrix on the roots is \(|\Delta|\).
Its row at \(\alpha\) has Euclidean norm at most \(\sqrt N\max(1,|\alpha|)^{N-1}\).
Orthogonalizing the rows preserves the determinant and can only shorten each row, so the squared absolute determinant is at most \(N^N\exp(2(N-1)\mu)\).
This proves the upper bound directly, including \(\Delta=1\) for \(N=1\).

<a id="wronskian"></a>
## Detecting dimension one at order two

Suppose \(p>2\).
If \(\bar A=0\), primitivity leaves a nonzero reduced operator of order at most one, so the solution \(\bar P\ne0\) implies \(g_p=1\) by (2) applied with order bound one.
If \(g_p=2\), we therefore have \(\bar A\ne0\).
Choose two solutions \(U,V\in E\) independent over \(K\).
Their Wronskian \(W=U\theta V-V\theta U=U^2\theta(V/U)\) is nonzero because the constants of \(\theta\) are \(K\).
Using their two equations gives
\[
 \theta W=U\theta^2 V-V\theta^2 U
    =-\frac{\bar B}{\bar A}(U\theta V-V\theta U).
\]
The two terms containing \(\bar CUV\) cancel.
Dividing by \(zW\) gives (6).
Writing \(W=(z-a)^m R\) at any finite point over \(\overline{\mathbb F}_p\), with \(m\in\mathbb Z\) and \(R\) regular and nonzero there, gives
\[
 W'/W=m/(z-a)+R'/R .
\]
This proves the pole condition.
Since (2) leaves only dimensions one and two, a violation forces dimension one.

At \(p=2\) the identity \(\theta^2=\theta\) on the basis \(1,z\) over \(K\) gives \(\bar L=(\bar A+\bar B)\theta+\bar C\).
If the coefficient of \(\theta\) vanishes, then \(\bar C\bar P=0\) forces \(\bar C=0\) and \(g_2=2\).
Otherwise (2) for order one gives \(g_2=1\).
Finally, for every prime in (7) we have \(N-(p-1)w_p\ge N-(p-1)h\ge N/2\).
Keeping these terms in (5) and dividing by \(N/2\) gives (7).

<a id="width"></a>
## The coefficient degree given by dimension counting

The equation \(LP=0\) imposes at most \(N+h+1\) homogeneous rational linear conditions on \((h+1)(r+1)\) coefficients.
There is a nonzero rational solution whenever
\[
 (h+1)(r+1)>N+h+1,\qquad\text{equivalently}\qquad r(h+1)>N.
\]
The first nonnegative integer \(h\) satisfying this inequality is \(\lfloor N/r\rfloor\).
For \(r=2\) and \(N=2d\) it gives \(h=d\), with equally many unknowns and equations in the coefficient comparison at \(h=d-1\).
If \(P\) is squarefree, any nonzero equation at this bound has order exactly two.
Indeed a first order equation would give \(P\mid A_1\theta P\), and \(\gcd(P,\theta P)=1\) by squarefreeness and \(P(0)\ne0\).
Thus \(P\mid A_1\), forcing \(A_1=0\) by degree and then \(A_0=0\).

With \(h=d\), the difference \(N-(p-1)h=(3-p)d\) is nonpositive for odd primes.
The actual width can still give a positive bound if \(g_p=1\) and \((p-1)w_p<N\).
For \(p=2\) the difference using \(h\) equals \(d\), giving the stated \(2\lceil d/2\rceil\) when the reduced operator is nonzero.

<a id="example"></a>
## A reciprocal polynomial of degree eight

We take only the coefficients of the [degree-eight polynomial in the earlier pair](Yin_C_G0901_v377.md#statement).
Put
\[
 f(z)=1-z^3-z^4-z^5+z^8,\qquad Q_2(X)=0,
\]
\[
 \begin{aligned}
 Q_0(X)&=X(486X-3674), & Q_4(X)&=-Q_0(8-X),\\
 Q_1(X)&=X(2279-181X), & Q_3(X)&=-Q_1(8-X).
 \end{aligned}
\]
The two quadratic coefficients \(486\) and \(-181\) are coprime.
The identity is
\[
 \begin{aligned}
 &\bigl[\theta(486\theta-3674)+z\theta(2279-181\theta)\\
 &\quad-z^3(8-\theta)(2279-181(8-\theta))\\
 &\quad-z^4(8-\theta)(486(8-\theta)-3674)\bigr]f=0 .
 \end{aligned}                                            \tag{9}
\]
Indeed \(Q_{4-j}(8-X)=-Q_j(X)\) and \(c_{8-n}=c_n\) for the coefficients of \(f\).
Thus the term \(c_nQ_j(n)\) at degree \(n+j\) pairs with its negative at degree \(12-n-j\).
The middle coefficient vanishes, and those of degrees zero through two vanish since \(Q_0(0)=Q_1(0)=0\), \(Q_2=0\) and \(c_1=c_2=0\).
The coefficients of degrees three through five are respectively
\[
 \begin{aligned}
 -Q_0(3)-Q_1(8)&=6648-6648=0,\\
 -Q_0(4)-Q_1(3)-Q_0(8)&=6920-5208-1712=0,\\
 -Q_0(5)-Q_1(4)&=6220-6220=0 .
 \end{aligned}
\]

At \(p=3\) one has \(\bar Q_0(X)=X\) and \(\bar Q_4(X)=X-8\), so \(w_3=4\) and \(g_3=1\) by (2).
The sections are
\[
 (P_0,P_1,P_2)=(1-t,-t,t^2-t),\qquad
 C_3=\begin{pmatrix}
 1&-1&0\\
 0&-1&0\\
 0&-1&1
 \end{pmatrix}.
\]
Subtracting the second row from the first and third leaves the three coordinate directions.
Thus \(\rho_3=3>2\), and \(G_3=1\) since \(P_0-P_1=1\).
Here \(D_3=8=(3-1)w_3\) and \(\rho_3=1+\lfloor D_3/3\rfloor\).

To exclude a smaller degree bound, suppose \(\sum_{j=0}^3 z^j R_j(\theta)f=0\) with \(\deg R_j\le2\) and primitive integral coefficients.
For output residue \(a\) modulo three, the \(j\)-th summand contributes \(\bar R_j(a-j)\) times the \(a\)-th section of \(z^j\bar f\).
Multiplication by \(z\) sends the three sections \((U_0,U_1,U_2)\) to \((tU_2,U_0,U_1)\).
Thus the sections of \(z^j\bar f\), with columns \(j=0,1,2,3\) and rows \(a=0,1,2\), are
\[
 \begin{pmatrix}
 1-t&t^3-t^2&-t^2&t-t^2\\
 -t&1-t&t^3-t^2&-t^2\\
 t^2-t&-t&1-t&t^3-t^2
 \end{pmatrix}.
\]
In each row, comparing the constant and cubic coefficients of a vanishing linear combination eliminates \(1-t\) and \(t^3-t^2\).
The remaining pair in each row is independent by comparing the coefficients of \(t\) and \(t^2\).
Hence \(\bar R_j(a-j)=0\) for every \(a,j\).
Each \(\bar R_j\) has three distinct zeros and degree at most two, so all four reduced polynomials are zero, contradicting primitivity.
This excludes every nonzero rational equation with \(h\le3\) by clearing denominators and padding with zeros.

At \(p=2\), \(\bar f'=z^2(1+z)^2\) and \(\bar f(0)=\bar f(1)=1\).
Thus multiplication by \(\bar f'\) modulo \(\bar f\) is invertible.
Its integral lift has odd determinant, which also proves squarefreeness over \(\mathbb Q\) since a common factor of \(f,f'\) would make this map singular over \(\mathbb Q\).
Consequently \(v_2(\operatorname{disc}f)=0\).
For \(h=4\), (4) would give at least four if \(g_2=1\), so every order-two equation at this degree bound acts as zero modulo two.
In (9) this is visible directly from \(\bar Q_0=0\) and \(\bar Q_1=X+X^2\), which vanishes on both residues, together with the reflection formulas.

<a id="limits"></a>
## What the tests require

The example uses only the displayed polynomial and elementary identities.
It requires no information about minima of Mahler measure.
The pole condition is necessary for two independent solutions at an odd prime, and the argument gives no converse.
To exclude a hypothetical sequence with \(\mu\to0^+\) by (5), one would need to force enough primes with \(g_p=1\) and \((p-1)w_p<N\) to make their combined lower bound exceed \(N\log N+2(N-1)\mu\) on some member.
Counting coefficients alone supplies no such estimate.

## Assessment history

### Decision section-rank-and-discriminant

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:59 |
| status | proved |
| reason | I adopt (1)–(9) after R2973. I checked the distinction between the two dimensions, removal of the common section factor before applying cofactors, the modular corank argument and the degree eight substitution. The test allows a zero action at a small prime. The pole condition is necessary at dimension two, and the numerical threshold from dimension counting need not give a positive contribution to the discriminant estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v3](#statement) | Restrictions at each prime for an integral equation and a discriminant estimate for the primes with one-dimensional solution space. |
| argument | [Sections](#sections) | Separate bounds for the solution space and the coefficient array. |
| argument | [Primitive vector](#cofactors) | Degree after division. |
| argument | [Discriminant](#primes) | Corank of multiplication and the summed estimate. |
| argument | [Order two](#wronskian) | Pole test for dimension two. |
| argument | [Dimension counting](#width) | Extent of the guaranteed coefficient degree. |
| argument | [Degree eight](#example) | Explicit equation and failure of the rank implication. |
| dependency | [C933 v1](Yin_C_G0933_v1.md#discriminants) | Discriminant formula and normalization. |
| dependency | [DK25](../audits/literature/DK25/Yin_U001.md#complete-finite-proof-and-normalization) | Reference for the finite determinant comparison. |
| support | [C901 v377](Yin_C_G0901_v377.md#statement) | Origin of the example, checked directly. |
| review | [R2973](../audits/reviews/Yin_R_G2973_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-section-rank-and-discriminant)
