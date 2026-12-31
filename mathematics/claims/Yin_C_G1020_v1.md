---
author: Yin
---

# Nonintegral rows of rational orthogonal matrices and the Mahler measure of a skew matrix pencil

<a id="origin"></a>
## Choosing the matrix before its spectrum

On 31 December 2026 UTC I proposed the [odd skew matrix construction in S84](../strategies/Yin_S_G0084.md#mechanism) as a strategy delegate for Sheng Yin and developed this project deduction on the subsequent assignment under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [bordered pencil in C959 v1](Yin_C_G0959_v1.md#construction) uses an integral block with positive definite symmetric part and a border congruence giving determinant one.
Here the parity of all off-diagonal entries permits division of the determinant by a power of two.
The [pole calculation in C959 v1](Yin_C_G0959_v1.md#poles) motivates the spectral parameter used below.
We derive the root count directly for this normalization.
The proof of the row estimate uses the [rank bound in C960 v1, (1)](Yin_C_G0960_v1.md#statement).
Counting the actual nonintegral rows will control the effect of long chains of integral rows.

<a id="statement"></a>
## A row count and a lower bound in terms of the border

For a rational orthogonal matrix \(U\) of any size \(k\ge1\), put
\[
  q(U)=[\mathbb Z^k:\{y\in\mathbb Z^k:Uy\in\mathbb Z^k\}].
\]
With \(q=q(U)\), the number of rows of \(U\) having a nonintegral entry satisfies
\[
                 r(U)\le 2q+O(\sqrt q\log q).                         \tag{1}
\]
The same bound holds for columns.
For every integer \(q\ge2\) there is an example of index \(q\) with \(2q\) nonintegral rows.

Let \(n\ge1\), let \(C\) be an integral skew-symmetric \(n\times n\) matrix with odd off-diagonal entries and let \(v\) be a column of \(n\) odd integers.
Set \(N=n+1\) and
\[
 \begin{aligned}
 D&=\operatorname{diag}(-1,I_n),&
 A&=\begin{pmatrix}0&v^\top\\-v&C\end{pmatrix},\\
 P(z)&=2^{-n}\det((z+1)D+(z-1)A),&
 h&=2^{-n}\det(D+A).
 \end{aligned}                                                        \tag{2}
\]
Then \(P\in\mathbb Z[z]\), \(P(1)=-2\), \(z^NP(1/z)=P(z)\) and the coefficients at zero and at degree \(N\) both equal \(h\).
Write \(g\) for the positive content of \(P\) and \(F=P/g\).
For the all-ones column \(e\) of length \(N\) put \(E=(I_N+DA-ee^\top)/2\).
This is an integer matrix and
\[
       g=2\quad\Longleftrightarrow\quad
       e^\top E^j e\equiv0\pmod2\quad(0\le j\le n).                    \tag{3}
\]
Otherwise \(g=1\).

Assume henceforth that \(h>0\).
The primitive polynomial \(F\) is monic exactly when \(h=1\) or when \(h=2\) and all the congruences in (3) hold.
Both contents occur at \(h=2\), even on five vertices with \(v\) constant and every off-diagonal entry of \(C\) equal to \(1\) or \(-1\).

For
\[
 U=2(I_n+C)^{-1}-I_n,\qquad
 f(u)=u^2v^\top(I_n+uC)^{-1}v\quad(u\ge0),
\]
the matrix \(U\) is rational orthogonal and
\[
 q=q(U)=2^{1-n}\det(I_n+C),\qquad f(1)=1+\frac{2h}{q}.                \tag{4}
\]
There is a unique \(t\in(0,1)\) with \(f(t)=1\).
The only roots of \(P\) and \(F\) off the unit circle are the simple pair \(\lambda=(1+t)/(1-t)\) and \(\lambda^{-1}\).
In particular
\[
 \begin{aligned}
 m(P)&=\log h+\log\lambda,&
 m(F)&=\log(h/g)+\log\lambda,\\
 t&\gg\|v\|_\infty^{-2}\quad(h=1\ \text{or}\ 2),&
 m(F)&\gg\|v\|_\infty^{-2}\quad(h>0).
 \end{aligned}                                                        \tag{5}
\]
All implied constants are absolute.
We use total logarithmic Mahler measure with the [natural logarithm and Haar probability normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.

For the [regular tournament inputs below](#regular) with odd \(n\ge3\) one has \(t=1/\sqrt n\) and \(h=(n-1)q/2\).
For general inputs with \(h>0\) the [Rayleigh quotient estimate](#rayleigh) gives
\[
                  t^{-2}\ge\|v\|^2-\frac{\|Cv\|^2}{\|v\|^2},           \tag{6}
\]
where \(\|\cdot\|\) is the Euclidean norm.
Thus divergence of the right side to positive infinity along inputs with \(h=g\) suffices for \(0<m(F)\to0\).

<a id="rows"></a>
## Minors and the number of nonintegral rows

Let \(U\) be as in (1).
The lattice \(\Lambda=\{y\in\mathbb Z^k:Uy\in\mathbb Z^k\}\) contains a common denominator of \(U\) times \(\mathbb Z^k\), so its index \(q\) is finite.
By [C960 v1, (1)](Yin_C_G0960_v1.md#statement) there is a signed permutation matrix \(J\) with \(\operatorname{rank}(U-J)\ll\log q\).
Set \(W=UJ^\top\) and \(V=I_k-W\).
Right multiplication by \(J^\top\) permutes and changes the signs of the columns, preserving the set of nonintegral rows.
For \(y\in\mathbb Z^k\), \(Vy\) is integral exactly when \(Wy\) is integral, equivalently when \(J^\top y\in\Lambda\).
Thus the lattice for \(V\) is \(J\Lambda\), again of index \(q\).

Every square minor of \(V\) belongs to \(q^{-1}\mathbb Z\).
Indeed, for row and column sets of equal size, append to the selected full rows of \(V\) the coordinate rows for the complement of the column set.
The resulting square matrix has determinant equal up to sign to the chosen minor by expansion in those coordinate rows.
It sends \(J\Lambda\) into \(\mathbb Z^k\).
Multiplication on the right by a basis matrix of \(J\Lambda\) therefore gives an integral matrix and multiplies the determinant by \(\pm q\).
Here and below the absolute determinant of a basis matrix equals the index because translates of the half-open unit cube by a set of coset representatives in \(\mathbb Z^k\) form a fundamental domain of the same volume as the basis parallelepiped.

We have \(V=(J-U)J^\top\), so \(\operatorname{rank}V\ll\log q\) and \(\|V\|_{\rm op}\le2\).
Choose a maximal list of entries of \(V\) of absolute value at least \(1/(2\sqrt q)\) with pairwise distinct rows and pairwise distinct columns.
For a list of length \(b\), let \(H\) have the sign of each chosen entry at its position and zero elsewhere.
Since \(H\) copies at most one signed input coordinate to each output coordinate and uses each input at most once, \(\|H\|_{\rm op}\le1\).
Consequently
\[
 \frac b{2\sqrt q}\le \operatorname{tr}(H^\top V)
      \le \operatorname{rank}(V)\,\|H^\top V\|_{\rm op}
      \le 2\operatorname{rank}(V).
\]
For the middle bound, compute the trace in an orthonormal basis beginning with a basis of the image of \(H^\top V\).
This image has dimension at most \(\operatorname{rank}V\).
Only the diagonal entries on this image can contribute, and each is bounded in absolute value by the operator norm.

Remove the row and column indices of the list from \(\{1,\ldots,k\}\), retaining a set \(L\) with at most \(2b=O(\sqrt q\log q)\) indices omitted.
By maximality every entry of \(V_{L,L}\) has absolute value less than \(1/(2\sqrt q)\).
Every two-by-two minor of this submatrix has absolute value less than \(1/(2q)\), so the denominator bound makes it zero.
It follows that \(\operatorname{rank}V_{L,L}\le1\), also for sets of size at most one.
The compression has operator norm at most two, and hence trace at most two by the same trace estimate.

Each \(V_{ii}=1-W_{ii}\) is nonnegative since \(W\) is orthogonal.
Equality holds exactly when row \(i\) of \(W\) is the corresponding coordinate row, since that row has norm one.
Thus every nonintegral row contributes at least \(1/q\) on the diagonal by the one-by-one minor bound.
The trace on \(L\) allows at most \(2q\) such rows there, proving (1).
An integral row of \(U\) has norm one and is therefore a signed coordinate row.
The column containing its nonzero entry is an integral column by its own unit norm.
The same reasoning starting with a column gives the inverse correspondence, proving equality of the counts of nonintegral rows and columns.

For sharpness take the all-ones vector \(a\) of length \(2q\) and \(U=I_{2q}-aa^\top/q\) for \(q\ge2\).
This symmetric matrix squares to the identity since \(a^\top a=2q\).
All its rows are nonintegral.
For integral \(y\), \(Uy\) is integral exactly when \(q\) divides \(a^\top y\).
The coordinate sum is onto modulo \(q\), giving index \(q\).

<a id="content"></a>
## Integrality and removal of the content

All entries of \((z+1)D+(z-1)A\) reduce to \(z+1\) modulo two.
Subtract its first row from each other row and factor two from each of the resulting \(n\) rows.
This proves integrality.
Transposition changes the sign of \(A\), giving \(z^N P(1/z)=P(z)\).
The coefficient of \(z^N\) is \(h\) by multilinearity, and evaluation at one gives \(2^{N-n}\det D=-2\).
In particular \(g\) divides two.

All entries of \(I_N+DA\) are odd.
With \(y=z-1\), multiplication of the matrix in (2) on the left by \(D\) gives \(2(I_N+yE)+y ee^\top\).
Using \(\det D=-1\) yields
\[
 P(1+y)=-2\det(I_N+yE)-y e^\top\operatorname{adj}(I_N+yE)e.           \tag{7}
\]
Indeed, selecting two columns from \(y ee^\top\) makes the determinant vanish, while selecting one gives the indicated cofactor sum.

Translation by one is invertible over \(\mathbb Z\) and modulo two.
Hence \(g=2\) exactly when \(e^\top\operatorname{adj}(I_N+yE)e\) vanishes identically over \(\mathbb F_2\).
This polynomial has degree at most \(N-1=n\).
In formal series over \(\mathbb F_2\) it equals
\[
 \det(I_N+yE)\sum_{j\ge0} (e^\top E^j e)y^j
\]
by multiplying the geometric series by \(I_N+yE\).
The determinant has constant term one, so multiplication by it preserves divisibility by \(y^N\) in both directions.
For a polynomial of degree at most \(N-1\) this divisibility means vanishing.
This proves (3).
For \(h>0\), \(F\) has degree \(N\) and leading coefficient \(h/g\).
When \(h=1\) the content divides one, and when \(h=2\) the test (3) decides whether division makes \(F\) monic.
For \(h>2\) the primitive leading coefficient is at least two.

<a id="index"></a>
## The lattice for the positive block

Put \(B=I_n+C\).
For real \(u\) the matrix \(I_n+uC\) is invertible since a vector \(y\) in its real kernel satisfies \(0=y^\top(I_n+uC)y=\|y\|^2\).
Its determinant is positive by continuity from \(u=0\).
Now \(U=(I_n-C)B^{-1}\) is rational orthogonal, since \((I_n-C)^\top(I_n-C)=B^\top B\).
For integral \(y\) we have
\[
 Uy\in\mathbb Z^n\quad\Longleftrightarrow\quad 2B^{-1}y\in\mathbb Z^n\quad\Longleftrightarrow\quad
 2y\in B\mathbb Z^n .
\]
The first equivalence uses \(Uy=2B^{-1}y-y\) and the second uses invertibility of \(B\).
Thus the map taking \(y\) to \(2y\) modulo \(B\mathbb Z^n\) has kernel the lattice in (1) and image \((2\mathbb Z^n+B\mathbb Z^n)/B\mathbb Z^n\).
The reduction of \(B\) modulo two is the all-ones matrix of rank one, so \(2\mathbb Z^n+B\mathbb Z^n\) has index \(2^{n-1}\) in \(\mathbb Z^n\).
Dividing the index \(\det B\) of \(B\mathbb Z^n\) by this index gives \(q\) in (4).

Eliminating the lower block \(B\) in \(D+A\) leaves the scalar \(-1+v^\top B^{-1}v\).
Hence \(h=2^{-n}\det B\,(f(1)-1)\), proving the second identity in (4).

<a id="roots"></a>
## The complete root count

For \(z\ne-1\) set \(u=(z-1)/(z+1)\).
When \(I_n+uC\) is invertible, elimination as above gives
\[
 P(z)=2^{-n}(z+1)^N\det(I_n+uC)
             \bigl(-1+u^2v^\top(I_n+uC)^{-1}v\bigr).                 \tag{8}
\]
The real symmetric matrix \(-C^2=C^\top C\) has nonnegative eigenvalues \(\theta\).
Write \(c_\theta\) for the squared norm of the orthogonal projection of \(v\) onto the corresponding eigenspace, using each distinct \(\theta\) once.
For complex \(u\) the two matrices \(I_n\pm uC\) are transposes with the same determinant.
Where invertible, the average of their inverses is \((I_n-u^2 C^2)^{-1}\), since multiplication by \(I_n-u^2C^2\) gives the average of \(I_n-uC\) and \(I_n+uC\).
Their quadratic values on \(v\) are equal by transposition.
Thus
\[
        u^2v^\top(I_n+uC)^{-1}v=G(u^2),\qquad G(s)=\sum_\theta\frac{c_\theta s}{1+\theta s}.
                                                                        \tag{9}
\]
If \(I_n+uC\) is singular, so is \(I_n-u^2C^2\), whence \(u^2=-1/\theta\) for some \(\theta>0\).
These points have purely imaginary \(u\) and thus \(|z|=1\) by \(z=(1+u)/(1-u)\).

For every \(s\) with all denominators nonzero,
\[
 \operatorname{Im}G(s)=\operatorname{Im}s
                   \sum_\theta\frac{c_\theta}{|1+\theta s|^2}.
\]
The sum is positive since \(v\ne0\).
Hence a solution of \(G(s)=1\) has real \(s\).
Negative \(s=u^2\) again gives \(|z|=1\), and \(G(0)=0\).
On \(s\ge0\), \(G'(s)=\sum_\theta c_\theta/(1+\theta s)^2>0\).
Since \(G(1)=f(1)>1\), the sole positive solution is \(s=t^2\) with \(0<t<1\).
Both \(u=t\) and \(u=-t\) give simple roots in (8), as the determinant there is nonzero and both changes of variable have nonzero derivative there.
These give the stated reciprocal pair.
The excluded point \(z=-1\) lies on the circle, so the count includes every possible exterior root, real or nonreal, with multiplicity.
Both \(P\) and \(F\) have nonzero constant term.
Applying the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) with leading coefficients \(h\) and \(h/g\) proves the measure identities in (5).

<a id="chains"></a>
## Summation along signed coordinate rows

Suppose \(h\in\{1,2\}\) and put
\[
 w=(I_n+C)^{-1}v,\qquad x=t(I_n+tC)^{-1}v .
\]
From \(v=(I_n+C)w\), \(tv=(I_n+tC)x\) and skew symmetry we obtain
\[
 v^\top w=\|w\|^2=1+2h/q,\qquad
 t v^\top x=\|x\|^2=1 .
\]
Taking the scalar product of the first vector equation with \(x\) and of the second with \(w\) gives
\[
 1/t=w^\top x+x^\top Cw,\qquad
 t\|w\|^2=w^\top x-t x^\top Cw .
\]
Multiplying the first scalar equation by \(t\) and adding gives \((1+t)w^\top x=1+t\|w\|^2\).
It follows that
\[
 \|x-w\|^2=\frac{1-t}{1+t}(\|w\|^2-1)
           =\frac{1-t}{1+t}\frac{2h}{q}\le\frac4q .                  \tag{10}
\]

Let \(S\) be the set of indices \(i\) for which row \(i\) of \(U\) is nonintegral or \(w_i\ne0\).
An integral row \(i\) of \(U\) is \(\epsilon_i e_{j(i)}^\top\), where \(e_j\) is a coordinate column and \(\epsilon_i=\pm1\).
Since \(2w=(I_n+U)v\), we have \(w_i=(v_i+\epsilon_i v_{j(i)})/2\in\mathbb Z\) on such a row by oddness of the border.
At most five integral rows have \(w_i\ne0\) because \(\|w\|^2=1+2h/q\le5\).
By (1) we have \(|S|\ll q\), and \(w\) vanishes outside \(S\).

The identity \(2(I_n+C)^{-1}(I_n+tC)=(1+t)I_n+(1-t)U\) implies
\[
 ((1+t)I_n+(1-t)U)x=2t w .
\]
For \(i\notin S\) this gives
\[
             x_i=-\epsilon_i\rho x_{j(i)},\qquad
             \rho=\frac{1-t}{1+t}\in(0,1).                           \tag{11}
\]
Draw an arrow from each such \(i\) to \(j(i)\), with no arrows starting in \(S\).
No two arrows end at the same vertex, since two signed coordinate rows with the same column would have nonzero inner product.
In this finite graph every vertex outside \(S\) lies on a cycle or in a chain ending in \(S\).
Indeed iteration either ends there or repeats a vertex, and a cycle already uses its unique incoming arrow at every vertex.
Distinct maximal chains have distinct endpoints, so there are at most \(|S|\) chains.
On any cycle of length \(l\), (11) gives \(|x_i|=\rho^l|x_i|\), hence \(x_i=0\).

On the \(l\ge1\) vertices of a chain outside \(S\), listed backwards from the last such vertex, the absolute values are \(b,b\rho,\ldots,b\rho^{l-1}\) for some \(b\ge0\).
For \(b>0\) the square of the sum of the absolute values divided by the sum of squares is
\[
        \frac{1+\rho}{1-\rho}\frac{1-\rho^l}{1+\rho^l}\le\frac1t .
\]
The resulting bound on the sum holds also for \(b=0\).
For \(m\) real numbers, the square of their sum is at most \(m\) times the sum of their squares, by subtracting their mean and summing squares.
Apply this to the chain sums and separately to the absolute values on \(S\) to obtain
\[
 \|x-w\|_1\le
 \sqrt{|S|}\,\|(x-w)_S\|+
 \sqrt{|S|/t}\,\|(x-w)_{S^c}\|
 \ll 1+t^{-1/2}                                                       \tag{12}
\]
by (10).
We used \(x-w=x\) outside \(S\), and the subscripts denote coordinate restrictions.
Finally
\[
 \frac1t=v^\top x\le 1+\frac{2h}{q}+\|v\|_\infty\|x-w\|_1
             \ll \|v\|_\infty t^{-1/2}
\]
since \(\|v\|_\infty\ge1\) and \(0<t<1\).
This gives the bound on \(t\) in (5).
Integration of \(2/(1-u^2)\) from zero to \(t\) gives \(\log\lambda\ge2t\).
For \(h>2\) the primitive leading coefficient alone contributes at least \(\log2\), completing (5).

<a id="regular"></a>
## Regular tournaments and the leading coefficient

Take \(v=\mathbf1\), the all-ones vector of length \(n\), and
\[
           C=\mathbf1\mathbf1^\top-I_n-2T ,
\]
where the tournament matrix \(T\) has zero diagonal, entries in \(\{0,1\}\) and \(T_{ij}+T_{ji}=1\) for \(i\ne j\).
Eliminating the upper left entry \(-1\) in \(D+A\) leaves \(I_n+C-\mathbf1\mathbf1^\top=-2T\).
Thus \(h=(-1)^{n+1}\det T\).

Suppose \(n\ge3\) is odd and all row sums of \(T\) equal \(d=(n-1)/2\).
Such tournaments exist at each of these sizes by putting ones at the preceding \(d\) vertices in each row in cyclic order.
Then \(C\mathbf1=0\), so \(f(u)=nu^2\) and (4) gives \(h=dq>0\).
To compute the content, (3) uses
\[
                    E=\begin{pmatrix}0&-\mathbf1^\top\\
                                   -\mathbf1&-T\end{pmatrix}.
\]
Modulo two we have \(Ee=\begin{pmatrix}1\\(1+d)\mathbf1\end{pmatrix}\) since \(n\) is odd.
If \(d\) is even this is \(e\), giving all the congruences since \(N\) is even.
If \(d\) is odd then \(e^\top E e\) is odd.
Consequently \(g=2\) for even \(d\) and \(g=1\) for odd \(d\).
The exact costs are
\[
       \log\lambda=\log\frac{\sqrt n+1}{\sqrt n-1},\qquad
       m(F)=\log\frac{dq}{g}+\log\frac{\sqrt n+1}{\sqrt n-1}.
\]
As \(n\to\infty\) the exterior contribution tends to zero and the primitive leading coefficient is at least \((n-1)/4\).

<a id="examples"></a>
## Two different contents at leading coefficient two

For \(n=5\) take the cyclic tournament just described, so row \(i\) has ones at \(i-1,i-2\) modulo five.
Let \(S\) be the permutation matrix with \((Sy)_i=y_{i-1}\), so \(T=S+S^2\).
We have \(\det S=1\) and \(\det(I_5+S)=2\), since the only contributing permutations in the latter determinant are the identity and the five-cycle, both of positive sign.
Hence \(h=2\), and \(d=2\) gives \(g=2\).

Reverse the edge between \(1\) and \(2\) by setting \(T_{12}=1\) and \(T_{21}=0\).
Now the second row has only its last entry nonzero.
Expansion there gives
\[
 h=\det T=-\det\begin{pmatrix}
 0&1&0&1\\
 1&1&0&0\\
 0&1&1&0\\
 0&0&1&1
 \end{pmatrix}=2 .
\]
For the new \(E\), both \(Ee\) and \(E^\top e\) modulo two equal the vector \(a\) whose upper entry is one and whose lower block has ones precisely at \(3,4,5\).
Indeed the reversal toggles both row and column sums at \(1,2\), leaving all the other sums unchanged.
Thus \(e^\top E^3e\equiv a^\top E a\equiv\binom32\equiv1\pmod2\).
The two off-diagonal blocks contribute equally and cancel modulo two, and each unordered pair among the three selected lower indices contributes one.
Here \(g=1\), so \(m(F)\) includes \(\log2\).

<a id="rayleigh"></a>
## A sufficient Rayleigh quotient test and its limits

With the weights in (9), \(f(t)=1\) gives
\[
 \sum_\theta\frac{c_\theta}{t^{-2}+\theta}=1,\qquad
 \sum_\theta c_\theta=\|v\|^2,\qquad
 \sum_\theta\theta c_\theta=v^\top C^\top C v=\|Cv\|^2 .
\]
Consequently
\[
 0\le\sum_\theta\frac{c_\theta}{t^{-2}+\theta}
               (t^{-2}+\theta-\|v\|^2)^2
    =t^{-2}\|v\|^2+\|Cv\|^2-\|v\|^4 ,
\]
which proves (6).

In particular, one can test \(C\) with all off-diagonal entries in \(\{-1,1\}\) and odd \(v\) for the simultaneous conditions
\[
       \det(D+A)=2^n,\qquad
       \|v\|^2-\frac{\|Cv\|^2}{\|v\|^2}\longrightarrow+\infty .
\]
The determinant gives \(h=g=1\), and (6) would force \(t\to0\).
The same implication holds for \(h=2\) when all the moments in (3) are even, using \(F=P/2\).
In either case (5) would give strictly positive total logarithmic measures tending to zero.
The regular tournaments show the loss if the leading coefficient condition is dropped.
The argument supplies no sequence satisfying the simultaneous conditions and makes no necessity assertion for divergence in (6).
By (5), any shrinking sequence of these primitive outputs with \(h>0\) requires \(\|v\|_\infty\to\infty\).
The exterior root and measure bounds concern this sign of \(h\) and the entire primitive polynomial.

## Assessment history

### Decision rational-row-count

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:47 |
| status | proved |
| reason | I adopt (1) through (6), the examples and the conditional test after R3115. I checked the denominator of a minor by completion with coordinate rows, the removal of both index sets of the matching before taking the compression, and the sharpness example. I checked the parity test for both possible contents, the sign and multiplicity of the exterior pair, and the squared distance and chain sums for the border estimate. The sign of the leading coefficient is required. The sufficient divergence test supplies no input meeting it. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1020 v1](#statement) | For rational orthogonal matrices of index q the number of nonintegral rows is at most twice q plus the stated lower order term. In the odd skew pencil with positive leading coefficient the primitive measure has a lower bound in terms of the border alone. A finite parity test distinguishes the two contents. |
| argument | [Rows at a given index](#rows) | Matching, rank-one compression and sharp examples. |
| argument | [Content](#content) | Parity of the translated determinant. |
| argument | [Positive block](#index) | Exact lattice index and Schur complement at the leading coefficient. |
| argument | [All roots](#roots) | Exterior and interior count with multiplicity. |
| argument | [Signed coordinate rows](#chains) | Squared distance and geometric decay. |
| argument | [Regular tournaments](#regular) | Root tending to one with large leading coefficient. |
| argument | [Two contents](#examples) | Examples at leading coefficient two. |
| argument | [Rayleigh estimate](#rayleigh) | Sufficient test and the need for the leading coefficient constraint. |
| dependency | [C960 v1](Yin_C_G0960_v1.md#statement) | Rank bound for the difference from a signed permutation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Leading coefficient in one variable. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison. |
| support | [C959 v1](Yin_C_G0959_v1.md#construction) | Integral bordered pencil with a different normalization. |
| support | [C959 v1](Yin_C_G0959_v1.md#poles) | Earlier pole calculation. |
| review | [R3115](../audits/reviews/Yin_R_G3115_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-row-count)
