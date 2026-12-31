---
author: Yin
---

# Mahler measure of characteristic polynomials from adjacent moves at roots of unity

<a id="origin"></a>
## Choosing the colors and the word before the spectrum

On 31 December 2026 UTC I proposed the [construction in S81](../strategies/Yin_S_G0081.md#mechanism) as a strategy delegate for Sheng Yin and developed this proof on the subsequent assignment under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The input consists of roots of unity and a sequence of adjacent moves.
These data determine integral matrices and their invariant lines without a prescribed polynomial, a choice of an external group action or any assumption of small positive measure.
The proposed saving comes from the signatures of a Hermitian form at the different embeddings.
The coordinating agent suggested testing the complete product by the relative height bound of Amoroso and Delsinne, in particular for [twice as many colors as the order of the common root of unity](../strategies/Yin_S_G0081.md#test).

<a id="statement"></a>
## Expansion, the complete product and its factors

Let \(n,N\ge2\), let \(\zeta_N=\exp(2\pi i/N)\) and put \(K=\mathbb Q(\zeta_N)\).
Write \(B=[K:\mathbb Q]=\varphi(N)\) and index the embeddings by \(a\in(\mathbb Z/N\mathbb Z)^\times\), with \(\sigma_a(\zeta_N)=\zeta_N^a\).
We use [cyclotomic irreducibility and degree in Bel17, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Take an ordered tuple \(\mathbf t=(t_1,\ldots,t_n)\) of \(N\)-th roots of unity different from one, with \(\prod_j t_j=1\).
The orders may differ and \(N\) need not be minimal.

A forward move at position \(i\) changes the adjacent colors \((t,u)\) to \((u,t)\) and acts on the two corresponding entries of a column by
\[
        A(u)\binom{x}{y}=\binom{(1-u)x+y}{ux}.
        \tag{1}
\]
It fixes all other entries.
The inverse move from \((u,t)\) to \((t,u)\) uses \(A(u)^{-1}\).
Choose any finite word of these moves that restores the ordered tuple, and let \(U\) act on \(K^n\) by applying the moves in the given order.
Put
\[
 b_0=1,\qquad b_j=\prod_{h=1}^j t_h,\qquad
 w=(b_{j-1}(1-t_j))_{j=1}^n,\qquad
 W=\left\{x\in K^n:\sum_jx_j=0\right\},\qquad V=W/Kw .
\]
Then \(U\) fixes \(w\) and preserves \(W\).
Write \(\bar U\) for its action on \(V\) and set
\[
 F(X)=\det(XI_V-\bar U),\qquad F_a=\sigma_a(F),\qquad
 P(X)=\prod_a F_a(X).
 \tag{2}
\]
The polynomial \(F\) is monic in \(\mathcal O_K[X]\) with unit constant term.
The polynomial \(P\) is monic in \(\mathbb Z[X]\) of degree \(B(n-2)\) with constant term of absolute value one.
Equal factors from different embeddings occur with their full multiplicities.

Use natural logarithms, \(\log^+ x=\log\max(1,x)\) for \(x\ge0\), and [total logarithmic Mahler measure with Haar probability as in Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(G(X)=c\prod_j(X-\alpha_j)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
                   m(G)=\log|c|+\sum_j\log^+|\alpha_j|.
\]
This counts multiplicities and allows zeros on the unit circle.
For algebraic \(\alpha\) we use the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h(\alpha)=m(Q_\alpha)/\deg Q_\alpha\), where \(Q_\alpha\) is the primitive integer minimal polynomial with positive leading coefficient.

Write \(\sigma_a(t_j)=\exp(2\pi i\theta_{aj})\) with \(0<\theta_{aj}<1\), and put
\[
 s_a=\sum_j\theta_{aj},\qquad I_a=\min(s_a-1,n-s_a-1).
\]
Here \(s_a\) is an integer between \(1\) and \(n-1\).
Let \(r_a\) count the roots of \(F_a\) of modulus greater than one with multiplicity, let \(L_a\) be the largest \(\log^+|\alpha|\) among its roots, and put \(L=\max_a L_a\).
Use \(L_a=0\) for \(F_a=1\).

At embedding \(a\) the word preserves a nondegenerate Hermitian form on the complex quotient with positive and negative indices \((n-s_a-1,s_a-1)\).
One has
\[
 \begin{split}
 r_a&\le I_a,\\
 m(P)&=\sum_a\sum_{F_a(\alpha)=0}\log^+|\alpha|
       \le\sum_a r_a L_a\le\sum_a I_a L_a\le L\sum_a I_a .
 \end{split}
 \tag{3}
\]
In particular \(m(P)>0\) exactly when \(L>0\).
The last expression in (3) has an absolute positive lower bound whenever \(m(P)>0\).
More precisely,
\[
 \frac1B\sum_a I_a\ge\frac{n}{4\pi}-1,\qquad
 L\sum_a I_a\ge\frac{\log 2}{32\pi}
          \quad\text{if } n\ge26\text{ and }m(P)>0 .
 \tag{4}
\]

For each odd prime \(p\ge5\), take \(n=N=p\), all \(t_j=\zeta_p\), and apply one forward move at every odd position followed by one inverse move at every even position.
Positions range from \(1\) to \(p-1\).
With \(1\le k\le p-1\), \(r=(p-1)/2\) and \(\ell_k=\min(k,p-k)\), this word gives
\[
 \begin{split}
 (X-1)F_k(X)&=\prod_{j=1}^r(X^2-T_{jk}X+1),\\
 T_{jk}&=2+2\cos(2\pi j/p)-2\cos(2\pi k/p),\\
 r_k&=I_k=\ell_k-1,\qquad
 m(F_k)=\sum_{1\le j<\ell_k}\operatorname{arcosh}(T_{jk}/2).
 \end{split}
 \tag{5}
\]
Thus \(m(F_2)>0\) and \(m(F_2)\sim 2\sqrt3\,\pi/p\), while \(m(P)\asymp p^2\) as \(p\to\infty\).
Every monic noncyclotomic irreducible factor \(Q\) of this \(P\) in \(\mathbb Z[X]\) satisfies
\[
                 m(Q)\ge\frac{\operatorname{arcosh}(3)}{16}\deg Q .
                 \tag{6}
\]

For arbitrary colors and words define
\[
 g(x)=\frac{(\log\log(5x))^3}{(\log(2x))^4}\quad(x\ge1),
 \qquad H(B)=B^{1/4}(\log(2B))^{3/4}.
\]
For any root \(\alpha\) of \(F\) of infinite multiplicative order, let \(f\) be its monic irreducible polynomial over \(K\) of degree \(e\).
There are absolute constants \(c,c'>0\) such that
\[
 m(P)\ \ge\ m\left(\prod_a\sigma_a(f)\right)
       =Be\,h(\alpha)\ \ge\ c B g(e)\ \ge\ c' B g(n).
 \tag{7}
\]
Thus \(m(P)>0\) if and only if \(F\) has a root of infinite multiplicative order.

For every fixed \(A>0\), the positive measures in (2) have a uniform gap when \(\log(2n)\le A H(B)\).
Along \(N\to\infty\) with \(\log(2n)=o(H(B))\), the measures tend to infinity on the positive terms.
This includes every polynomial upper bound on \(n\) in \(N\), in particular \(n=2N\) with all \(t_j=\zeta_N\) and \(N\) the product of the primes up to a growing bound.
Along any sequence with \(m(P)\to0^+\), even with bounded \(N\), every choice of such a constituent must satisfy \(\log(2e)/H(B)\to\infty\).

<a id="moves"></a>
## The invariant line and the integral polynomial

For comparison, [Venkataramana, Ven12, arXiv:1204.4778v3, Lemma 13, pp. 20–21](../audits/literature/Ven12/readme.md#moves) uses basis vectors \(v_i=e_i/(1-X_i)\).
The proof gives \(s_i(v_i)=(1-X_i)v_i+X_i v_{i+1}\) and \(s_i(v_{i+1})=v_i\), with the coefficient variables \(X_i,X_{i+1}\) interchanged by \(s_i\).
Evaluating the output at \((X_i,X_{i+1})=(u,t)\) evaluates the transformed scalar coefficients at the original input \((t,u)\) and gives (1) on columns.
The differences \(v_i-v_{i+1}\) in Lemma 14 span the kernel of the coordinate sum.
Equations (7) and (10) on pp. 23–24 give the invariant vector in the two bases, and Lemma 20 on pp. 30–31 treats the quotient for primitive colors of product one.
This comparison identifies the formulas in the source.
We verify the assertions for our moves directly, including unequal orders and words that permute positions of equal colors.

Each \(A(u)\) has entries in \(\mathcal O_K\) and determinant \(-u\), so its inverse also has integral entries.
Both maps preserve the coordinate sum.
The entries \(w_j=b_{j-1}-b_j\) of the column \(w\) sum to zero since \(b_n=1\), and \(w_1=1-t_1\ne0\).
With \(b=b_{i-1}\), the two entries of \(w\) transform by
\[
 A(u)\binom{b(1-t)}{bt(1-u)}
             =\binom{b(1-u)}{bu(1-t)} .
\]
This is the vector for the new tuple since the product \(tu\) in all later prefixes stays fixed.
The same transport holds for inverse moves.
Thus \(U\) fixes \(w\) and induces the identity on \(K^n/W\) via the coordinate sum.
The flag \(Kw\subset W\subset K^n\) gives
\[
              \det(XI_n-U)=(X-1)^2 F(X).
\]
Division by the monic factor preserves integrality, and the constant term of the left side is a unit.
The full product (2) has rational algebraic integer coefficients because the embeddings run through the Galois group of \(K/\mathbb Q\).
Its constant term is the norm of a unit, proving the assertions about \(P\).

<a id="form"></a>
## Transport of the Hermitian form

Fix an embedding and suppress its index, so the current colors are \(t_j=\exp(2\pi \mathrm{i}\theta_j)\).
Write \(c(t_j)=\cot(\pi\theta_j)\).
On columns use the Hermitian matrix \(D\) with diagonal \(c(t_j)\), entries \(\mathrm{i}=\sqrt{-1}\) above the diagonal and \(-\mathrm{i}\) below it.
Thus
\[
       x^*Dx=\sum_j c(t_j)|x_j|^2
                 -2\sum_{j<l}\Im(\overline{x_j}x_l).
\]
For a move with colors \(t,u\), the identities
\[
 c(u)(1-\bar u)=\mathrm{i}(1+\bar u),\qquad
 c(u)|1-u|^2=-\mathrm{i}(u-\bar u)
\]
give
\[
 A(u)^*
 \begin{pmatrix}c(u)&\mathrm{i}\\-\mathrm{i}&c(t)\end{pmatrix} A(u)
     =\begin{pmatrix}c(t)&\mathrm{i}\\-\mathrm{i}&c(u)\end{pmatrix}.
\]
All terms pairing these adjacent positions with other coordinates depend only on the sum of the two entries.
Thus each forward move preserves the form when the colors are exchanged, and the same holds for each inverse move.
The word restores the initial form.

For \(1\le h\le n\), let \(D_h\) be the leading \(h\) by \(h\) submatrix and \(J_h\) the matrix of ones of the same size.
The determinant of \(D_h+zJ_h\) is affine in \(z\), since every term choosing two columns from \(J_h\) vanishes.
The matrices at \(z=\pm\mathrm{i}\) are triangular.
Averaging their determinants gives
\[
 \det D_h
  =\frac12\left(\prod_{j\le h}(c(t_j)+\mathrm{i})+\prod_{j\le h}(c(t_j)-\mathrm{i})\right)
  =\frac{\cos(\pi\sum_{j\le h}\theta_j)}{\prod_{j\le h}\sin(\pi\theta_j)} .
 \tag{8}
\]
The full determinant is nonzero since \(s=\sum_j\theta_j\) is integral.
If all leading determinants are nonzero, successive Hermitian elimination gives real diagonal pivots \(\det D_h/\det D_{h-1}\) by congruence, starting with \(\det D_0=1\).
A negative pivot occurs whenever the increasing partial sum crosses a half-integer of the form \(k+1/2\) with \(k\) integral.
Every increment is less than one, and the partial sums run from zero to \(s\), so there are \(s\) negative pivots.
When an intermediate determinant vanishes, arbitrarily small perturbations in \((0,1)^n\) with the same sum avoid all the finitely many exceptional hyperplanes.
The full determinant stays nonzero by (8), so continuity of the eigenvalues gives the same indices \((n-s,s)\).

Let \(\mathbf 1\) be the column of ones.
The identity \(c(t_j)(1-t_j)=-\mathrm{i}(1+t_j)\) and the two telescoping sums on either side of position \(j\) give
\[
 (Dw)_j=-\mathrm{i}(b_{j-1}+b_j)+\mathrm{i}(b_j-1)-\mathrm{i}(1-b_{j-1})=-2\mathrm{i} .
\]
Hence \(Dw=-2\mathrm{i}\mathbf 1\), and the pairing \(w^*Dx=2\mathrm{i}\sum_jx_j\) identifies the complexification of \(W\) with \(w^\perp\).
The vector \(w\) is isotropic since it belongs to \(W\).
Choose \(z\) with \(w^*Dz=1\), possible by nondegeneracy.
The Gram matrix on the span of \(w,z\) has determinant \(-1\), so this plane has one sign of each kind.
Its orthogonal complement maps isometrically onto \(w^\perp/\mathbb{C}w\), since the part of the plane orthogonal to \(w\) is exactly \(\mathbb{C}w\).
Removing the plane gives the claimed quotient signature.

<a id="expansion"></a>
## Counting expanding roots with multiplicities

At embedding \(a\), let \(E_a\) be the sum of the generalized eigenspaces of the induced complex matrix for eigenvalues of modulus greater than one.
Its dimension is \(r_a\).
Inverse powers on \(E_a\) tend to zero since on each inverse Jordan block the exponential decay dominates every polynomial in the power.
For any two vectors of \(E_a\), applying the same inverse power to both leaves their Hermitian pairing unchanged and makes it tend to zero.
Thus \(E_a\) is totally isotropic.
In an orthogonal decomposition into positive and negative subspaces, either coordinate projection is injective on \(E_a\).
Indeed, a vector of \(E_a\) in the kernel of one projection belongs to the other definite subspace and is isotropic, so it vanishes.
This gives \(r_a\le I_a\).
The root formula applied to (2) counts every exterior root once per occurrence and bounds each contribution at \(a\) by \(L_a\).
This proves (3) and its positivity criterion.

<a id="path"></a>
## The spectrum of the two layers of moves

Use the prime and the word of (5), and work at \(t=\zeta_p^k\).
On \(W\) let \(y_i=\sum_{h\le i}x_h\) for \(1\le i<p\), with \(y_0=y_p=0\).
These coordinates determine \(x_i=y_i-y_{i-1}\).
A forward move at position \(i\) changes just \(y_i\), replacing it by
\[
           y_{i-1}+(1-t)(y_i-y_{i-1})+(y_{i+1}-y_i)
                    =-t y_i+t y_{i-1}+y_{i+1}.
\]
Choose \(q\) with \(q^2=t\) and put \(y_i=q^i z_i\).
The forward and inverse replacements for \(z_i\) are respectively
\[
        -t z_i+q(z_{i-1}+z_{i+1}),\qquad
        -t^{-1}z_i+q^{-1}(z_{i-1}+z_{i+1}).
\]
Moves of a given parity commute, and the sums involve only neighbors in the path with vertices \(1,\ldots,p-1\).

Order the odd vertices first and write the path adjacency matrix as \(\left(\begin{smallmatrix}0&C\\ C^\top&0\end{smallmatrix}\right)\), with \(C\) of size \(r\) by \(r\).
For \(1\le j\le r\), split the vector with entries \(\sin(\pi j i/p)\) into its odd and even parts \(u_j,v_j\).
The addition formula for sine and the zero boundary values give
\[
 Cv_j=\lambda_j u_j,\qquad C^\top u_j=\lambda_j v_j,\qquad
                  \lambda_j=2\cos(\pi j/p)>0 .
\]
Both parts are nonzero.
The \(\lambda_j^2\) are distinct, so the \(u_j\) form a basis of eigenvectors of \(CC^\top\) and the \(v_j\) form a basis of eigenvectors of \(C^\top C\).
On the plane spanned by \((u_j,0),(0,v_j)\), the two layers therefore act successively by
\[
 \begin{pmatrix}-t&q\lambda_j\\0&1\end{pmatrix},
 \qquad
 \begin{pmatrix}1&0\\q^{-1}\lambda_j&-t^{-1}\end{pmatrix}.
\]
Their product has determinant one and trace \(\lambda_j^2-t-t^{-1}=T_{jk}\).
These planes exhaust \(W\), where the characteristic polynomial is \((X-1)F_k\) by the invariant line.

Every trace is greater than \(-2\).
The cosine decreases strictly on \([0,\pi]\), so \(T_{jk}>2\) precisely for \(j<\ell_k\), with equality to two at \(j=\ell_k\).
The latter quadratic gives \((X-1)^2\), from which the quotient removes one copy of \(X-1\).
Each trace greater than two gives one exterior root with logarithm \(\operatorname{arcosh}(T_{jk}/2)\) and its reciprocal inside the unit circle.
Each remaining quadratic has both roots on the unit circle.
Here \(s_k=k\), proving all of (5).
For \(k=2\) there is just one exterior root, and
\[
 \frac{T_{1,2}}2-1=\cos(2\pi/p)-\cos(4\pi/p)
                         =6\pi^2/p^2+O(p^{-4}).
\]
Expansion of \(\cosh\) at zero gives the stated positive asymptotic.
For \(p/3\le k\le 2p/3\) and \(1\le j\le p/6\) the trace is at least four.
There are \(\gg p^2\) such pairs as \(p\to\infty\), each contributing at least \(\operatorname{arcosh}(2)\).
Every trace is at most six, so (5) also gives the upper bound \(O(p^2)\).

<a id="factors"></a>
## The cost of an individual rational factor of the path example

Choose a root \(\alpha\) of \(Q\) in (6).
It belongs to some quadratic in (5), for indices \(j,k\) with \(j\not\equiv\pm k\bmod p\) since the exceptional quadratic has only the root one.
The number \(\alpha\) is a unit, and the other root is \(\alpha^{-1}\).
For \(a\) uniform on \((\mathbb Z/p\mathbb Z)^\times\), put
\[
 D_a=\cos(2\pi aj/p)-\cos(2\pi ak/p).
\]
At every nonzero frequency modulo \(p\) the mean cosine is \(-1/(p-1)\) by the geometric sum.
Thus \(\mathbb E D_a=0\).
The mean of each squared cosine is \((p-2)/(2(p-1))\), and the mean of their product is \(-1/(p-1)\) by the two frequencies \(j+k,j-k\).
Consequently
\[
 \mathbb E D_a^2=\frac{p}{p-1},\qquad
 \mathbb E\max(D_a,0)=\tfrac12\mathbb E|D_a|
                   \ge\tfrac14\mathbb E D_a^2\ge\tfrac14,
\]
where \(|D_a|\le2\).
Since \(x\mapsto\operatorname{arcosh}(1+x)\) is concave on \([0,2]\) by its decreasing derivative on \((0,2]\), it lies above the chord joining its endpoint values.
The mean logarithmic measure of the conjugate quadratics is therefore
\[
 \mathbb E\,\operatorname{arcosh}(1+\max(D_a,0))
                          \ge\operatorname{arcosh}(3)/8 .
\]
Indeed the conjugate trace is \(2+2D_a\ge-2\).

Each embedding of \(K\) has equally many extensions to \(K(\alpha)\).
For an extension \(\tau\), the conjugate quadratic contributes \(\log^+|\tau(\alpha)|+\log^+|\tau(\alpha^{-1})|\).
Averaging over the extensions and then the embeddings gives \(h(\alpha)+h(\alpha^{-1})=2h(\alpha)\).
Here the finite places contribute zero for both units, the restrictions to the root field have equal multiplicities, and the mean of \(\log|\tau(\alpha)|\) is zero by the unit norm.
Since \(Q=Q_\alpha\), this proves (6).
Every divisor of this \(P\) in \(\mathbb Z[X]\) with positive measure has at least one such irreducible factor by monicity up to sign and additivity of \(m\).

<a id="radius"></a>
## The cost of using a common spectral radius

Return to arbitrary colors.
For each \(a\),
\[
 I_a+1=\min(s_a,n-s_a)
        \ge\sum_{j=1}^n\min(\theta_{aj},1-\theta_{aj}).
\]
For \(0\le x\le1\) one has \(1-\cos(2\pi x)\le 2\pi\min(x,1-x)\) by the derivative bound and the values at the endpoints.
If \(t_j\) has order \(d>1\), its images are uniform on the primitive \(d\)-th roots.
Indeed reduction of units modulo \(N\) onto units modulo \(d\) is surjective by lifting on each prime power, and the fibers have equal size.
The sum of the primitive \(d\)-th roots is the Möbius function at \(d\), by inversion of the sum of all \(d\)-th roots.
Thus the mean real part is at most \(1/2\), since for \(d=2\) it is \(-1\) and for \(d>2\) one has \(\varphi(d)\ge2\).
Averaging proves the first inequality of (4).

Suppose \(m(P)>0\).
An exterior root of \(P\) is an algebraic unit of infinite order.
Its monic irreducible polynomial over the rationals divides \(P\) and has degree \(d\) with \(2\le d\le B(n-2)\), since rational units are \(\pm1\).
All its conjugates occur in (2).
By [Dimitrov, Dim19 v1, Theorem 1, p. 1](../audits/literature/Smy08/Yin_U001.md#smy08-house), the largest modulus among these conjugates is at least \(2^{1/(4d)}\).
We use the absolute house theorem at the recorded statement scope.
Thus \(L\ge(\log 2)/(4B(n-2))\).
For \(n\ge26\) the first inequality of (4) gives \(\sum_a I_a\ge Bn/(8\pi)\), proving the second.

For completeness, at each fixed \(n\) the proportion of embeddings with \(I_a>0\) has a positive lower bound depending only on \(n\) whenever this set is nonempty.
To see this, suppose a sequence of tuples has nonempty sets with proportions tending to zero.
Apply the [orbit argument of C904 v301](Yin_C_G0904_v301.md#orbits) to the \(n\) roots of unity of each tuple, with the uniform distribution on the units modulo its \(N\).
That argument for fixed tuple length gives a subsequence whose orbit measures converge weakly to a probability measure with support \(\Omega\), with every point of each sufficiently late orbit in \(\Omega\).
It uses the eventual constant relations of bounded torsion order and includes repeated coordinates and nonminimal conductors.

In the product of \(n\) unit circles take the open set
\[
 \left\{(e^{2\pi i x_1},\ldots,e^{2\pi i x_n}):
             0<x_j<1\text{ for every }j,\quad
             \tfrac32<\sum_j x_j<n-\tfrac32\right\}.
\]
On our orbits the sum is integral, so the set selects precisely \(I_a>0\).
Each sufficiently late orbit meets this open set and lies in \(\Omega\).
Take a continuous nonnegative function bounded by one, supported inside the open set and positive at a point of its intersection with \(\Omega\).
The limit measure integrates this function to a positive number by the definition of support.
Weak convergence then gives a positive lower limit for the probabilities of the open set.
This is a contradiction.
When \(m(P)>0\), (3) ensures that the set is nonempty.
Combining the fixed \(n\) bounds for \(n<26\) with the house estimate and (4) proves the absolute lower bound for \(L\sum_a I_a\).

<a id="height"></a>
## The contribution of a relative irreducible factor

If \(m(P)>0\), some \(F_a\) has an exterior root.
An extension of \(\sigma_a^{-1}\) carries this root to a root of \(F\) of infinite multiplicative order.
Now choose any such \(\alpha\) and its polynomial \(f\) as in (7).
All roots of \(F\) are units since \(P\) is monic integral with constant term of absolute value one.
The monic factors \(f\) and \(F/f\) over \(K\) have algebraic integer coefficients by the elementary symmetric functions of their roots.
Consequently \(\prod_a\sigma_a(f)\) is a monic integer divisor of \(P\), and the complementary product has nonnegative measure.

There are exactly \(e=[K(\alpha):K]\) extensions of each \(\sigma_a\) to \(K(\alpha)\), one for each root of \(\sigma_a(f)\) by separability.
Thus the complete product over \(a\) has as its roots the images of \(\alpha\) under all \(Be\) embeddings of \(K(\alpha)\), counting repetitions.
Each embedding of \(\mathbb Q(\alpha)\) occurs \([K(\alpha):\mathbb Q(\alpha)]\) times on restriction.
It follows that
\[
 \prod_a\sigma_a(f)=Q_\alpha^{[K(\alpha):\mathbb Q(\alpha)]},
 \qquad
 m\left(\prod_a\sigma_a(f)\right)
       =[K(\alpha):\mathbb Q(\alpha)]\,m(Q_\alpha)=Be\,h(\alpha).
\]
This counts one occurrence of \(f\) in \(F\) even if \(f\) divides \(F\) repeatedly.

We apply the [rational-base bound of Amoroso and Delsinne](../audits/literature/AD07/Yin_U001.md#rational-base) from [AD07, ESI 1848, Theorem 1.3, manuscript p. 3](../audits/literature/AD07/Yin_U001.md#theorem-1-3).
The extension \(K/\mathbb Q\) is abelian, \(\alpha\ne0\) has infinite order, and the relative degree in the rational-base bound is \(e\).
It gives \(e h(\alpha)\ge c g(e)\) with an absolute \(c>0\).
The source unit obtains this constant using the fixed quadratic base \(\mathbb Q(\sqrt5)\) and its compositum with \(K\), where the relative degree lies between \(e/2\) and \(e\).
We use the [checked final estimates at that base](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates), including the degree factor in the height denominator.
The source inspection covers the statement and those adjustments, with the general determinant and ramification arguments taken as established inputs.

Since \(1\le e\le n-2\), we have \(g(e)\gg g(n)\).
Indeed \(g\) is positive and continuous for \(x\ge1\), tends to zero and is eventually decreasing, as seen from
\[
       \frac{xg'(x)}{g(x)}
        =\frac{3}{\log(5x)\log\log(5x)}-\frac{4}{\log(2x)} .
\]
The remaining compact interval changes the comparison by at most an absolute factor.
This finishes (7).

<a id="ranks"></a>
## Growth of the degree relative to the field

For fixed \(A>0\), as \(B\to\infty\) one has
\[
 B g\bigl(\exp(AH(B))\bigr)\longrightarrow\frac{1}{64A^4}.
 \tag{9}
\]
Indeed the denominator is asymptotic to \(A^4 B(\log(2B))^3\), and the inner quantity \(\log\log(5\exp(AH(B)))\) in the cubed numerator is asymptotic to \(\tfrac14\log B\).
If \(\log(2n)\le A H(B)\), eventual decrease of \(g\) and (9) bound \(B g(n)\) away from zero for large \(B\), including bounded \(n\) by positivity.
Bounded \(B\) leaves only bounded \(n\) in this range.
This proves the asserted gap by (7).
The same argument with \(e\) in place of \(n\) proves the necessary divergence of \(\log(2e)/H(B)\) along a shrinking positive sequence.

The formula for \(\varphi\) gives \(B\ge\sqrt{N/2}\).
Indeed the prime power \(q^b\) contributes \(q^{b-2}(q-1)^2\) to \(\varphi(N)^2/N\), which is at least one except for the factor \(1/2\) from \(2^1\).
Thus \(N\to\infty\) implies \(B\to\infty\).
If \(\log(2n)=o(H(B))\), comparison with (9) holds eventually for each fixed \(A>0\).
For all sufficiently large \(B\), \(g(n)\ge g(\exp(AH(B)))\) since \(g\) has a positive minimum on its initial compact interval.
Letting \(A\) decrease to zero in the lower limit proves divergence of \(B g(n)\).
In particular \(\log(2n)=O(\log(2N))\) suffices.
For the proposed \(n=2N\) family the bound on each positive output is explicitly
\[
            m(P)\gg \varphi(N)\frac{(\log\log(10N))^3}{(\log(4N))^4}.
\]

<a id="limits"></a>
## Scope of the obstructions

The common spectral radius estimate concerns the last upper bound in (3).
It leaves open the effect of correlating the individual \(L_a\) with the indices \(I_a\).
The height argument bounds the actual measure of the complete product, including repeated embeddings.
Its factor \(B e\) can exceed \(\deg Q_\alpha\), so the same bound need not follow for a single copy of that rational polynomial.
The separate estimate (6) treats every noncyclotomic irreducible factor of the alternating path example.

For fixed \(N\) and unbounded \(e\), or for sufficiently rapid growth of \(e\) relative to \(B\), the lower bound \(c B g(e)\) can tend to zero.
The necessary growth condition supplies no word with small positive measure in those ranges.
The argument uses only the displayed moves and gives no realization of arbitrary integral isometries of the Hermitian form.

## Assessment history

### Decision all-embeddings

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:04 |
| status | proved |
| reason | I adopt (1) through (9) with their hypotheses after R3105. I checked the semilinear convention against Ven12 and the moves directly, including transport of the line, the square in the characteristic polynomial, the sign of the cotangent matrix, pivot crossings and the isotropic quotient. I checked the two path layers and the second moment giving a lower bound for each rational factor. The relative degree in AD07 counts the full product with repetitions. It excludes the proposed primorial family and gives the stated range of rank growth. It leaves individual factors of other words and general growth at fixed conductor open. The use of Dim19 concerns only its absolute Theorem 1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v1](#statement) | The adjacent moves give an integral complete product with signature bounds and a relative height obstruction. The alternating path with equal prime colors has small positive measure at the second embedding and positive cost proportional to the degree on every noncyclotomic irreducible rational factor. |
| argument | [Integral quotient](#moves) | Coordinate convention and the invariant flag. |
| argument | [Hermitian form](#form) | Transport and the signature after removal of a plane. |
| argument | [Multiplicity](#expansion) | Expanding generalized eigenspaces. |
| argument | [Two layers](#path) | Quadratic factors from the path. |
| argument | [Individual rational factors](#factors) | Second moment over the units modulo the prime. |
| argument | [Common radius](#radius) | Averaged signatures and the absolute house bound. |
| argument | [All embeddings](#height) | Relative degree and repetitions in each norm. |
| argument | [Growth](#ranks) | Range where the full measure cannot shrink. |
| argument | [Scope](#limits) | Unrestricted ranks and other individual factors. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Degree and embeddings of the cyclotomic field. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalized integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height and total measure. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | Absolute theorem of Dimitrov. |
| dependency | [C904 v301](Yin_C_G0904_v301.md#orbits) | Support of a limit for bounded tuple size. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | Relative height over an abelian field. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#theorem-1-3) | Parameters of the relative theorem. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates) | Final estimates at the quadratic base. |
| support | [Ven12](../audits/literature/Ven12/readme.md#moves) | Comparison with the semilinear action and the invariant line. |
| support | [Dim19](../audits/literature/Dim19/readme.md#relative) | Scope of the absolute and relative statements. |
| review | [R3105](../audits/reviews/Yin_R_G3105_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-embeddings)
