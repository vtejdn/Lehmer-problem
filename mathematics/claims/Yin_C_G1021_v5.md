---
author: Yin
---

# Monic equations from mean logarithmic bounds and the cost of correcting power traces

<a id="origin"></a>
## From integral traces to individual conjugates

I proposed this obstruction in a strategic search for Sheng Yin on 1 January 2027 UTC and developed the following project deduction in a subsequent proof assignment under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [radial estimates in S37](../strategies/Yin_S_G0037.md#mechanisms) concern the actual conjugates of powers.
The [interval lifts in S68](../strategies/Yin_S_G0068.md#prefix) impose congruences after summing over conjugates.
For example, the difference of the power sums at \(2k\) and \(k\) is even for every \(k\).
How closely can one approximate half the corresponding difference at each conjugate by the images of one algebraic integer?

I extend [C1021 v3](Yin_C_G1021_v3.md#statement) to allow large exceptional conjugates and denominators of small normalized logarithmic norm.
For a monic polynomial a rounding argument supplies all the auxiliary degrees.
Two specializations of the resulting equation at roots of unity then give incompatible reductions at two.
Interpolation expresses the denominator in this obstruction directly in terms of the original polynomial and the chosen integer moments.

<a id="statement"></a>
## Equations over the torus and a uniform lower bound

Use natural logarithms, \(\log^+ u=\log\max(1,u)\) for \(u\ge0\), and \(\log 0=-\infty\).
For \(y\) in a number field \(L\) put
\[
 \mathfrak d_L(y)=\{a\in\mathcal O_L:ay\in\mathcal O_L\},\qquad
 b(y)=\frac{\log N\mathfrak d_L(y)}{[L:\mathbb Q]},\qquad
 h(y)=b(y)+\mathbb E_\sigma\log^+|\sigma y| .
\]
Here \(N\) is the absolute ideal norm, \(h\) is the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), and \(\sigma\) runs uniformly over all complex embeddings of a common field, including both members of each complex pair.
We use the same embedding on every coordinate of a tuple.
Coefficients of a fixed test polynomial stay fixed when the tuple is embedded.

Fix \(p\ge1\), write \(Z=(Z_1,\ldots,Z_p)\), and let \(\mathbb T\) be the unit circle.
Take tuples \((z_i,y_i)\) of \(p\) algebraic units and one algebraic number.
Suppose
\[
 \max_{\ell\le p} h(z_{i,\ell})\longrightarrow0,\qquad
 b(y_i)\longrightarrow0,\qquad
 A(z_i)\ne0\ \text{eventually for each }0\ne A\in\mathbb Q[Z^{\pm1}].
 \tag{1}
\]
The starting index may depend on \(A\).
Here and below Laurent exponents in \(Z\) run over \(\mathbb Z^p\).

Let \(K\subset\mathbb T^p\times\mathbb C\) be nonempty and compact and assume, with distance for the maximum norm,
\[
 \mathbb E_\sigma\log\big(1+\operatorname{dist}((\sigma z_i,\sigma y_i),K)\big)
 \longrightarrow0 .                                                   \tag{2}
\]
Write \(\|\cdot\|_K\) for the supremum of the modulus on \(K\).
Assume the following two polynomial conditions.

* There is \(H\in\mathbb C[Z^{\pm1},Y]\) of degree \(t>0\) in \(Y\) with \(\|H\|_K<1\).
  The last term of \([Y^t]H\) in lexicographic order on the base exponents has coefficient one.
* For some fixed \(C\ge1\) and every \(j\ge0\) there is a monic \(P_j\in\mathbb Z[Z^{\pm1},Y]\) of degree \(j\) in \(Y\) with
  \[
      \|P_j\|_K\le C(j+1)^C,\qquad
      \|\alpha\|_\infty\le C(j+1)^C
      \quad\text{for every base exponent }\alpha\text{ in }P_j .
      \tag{3}
  \]

Then on an infinite subsequence there is a fixed polynomial
\[
 F\in\mathbb Z[Z^{\pm1},Y],\qquad
 F\text{ monic of degree }r>0\text{ and irreducible in }\mathbb Q(Z)[Y],
 \qquad F(z_i,y_i)=0 .                                                \tag{4}
\]
For every \(z\in\mathbb T^p\) and every root \(w\) of \(F(z,Y)\), including a multiple root, \((z,w)\in K\).
Along this same subsequence every open neighborhood \(U\) of each such point satisfies
\[
 \liminf_i\mathbb P_\sigma\{(\sigma z_i,\sigma y_i)\in U\}>0 .           \tag{5}
\]
The lower bound may depend on \(U\).
In particular each point occurs as a limit of simultaneous conjugates.
Moreover \(y_i\) is an algebraic integer for all sufficiently large \(i\) in the original sequence.

For a fixed \(G\in\mathbb C[Z^{\pm1},Y]\) monic of positive degree in \(Y\) and \(0<\rho<1\), one can replace (2) and both polynomial conditions by
\[
          \mathbb E_\sigma\log^+
          \frac{|G(\sigma z_i,\sigma y_i)|}{\rho}\longrightarrow0 .    \tag{6}
\]
Then (4), (5) and eventual integrality hold and every root over the unit torus satisfies \(|G(z,w)|\le\rho\).
This includes \(G=Y-A(Z)\) for every fixed real Laurent polynomial \(A\).

In one base variable put \(T(X)=X+X^{-1}\) and take any
\[
       D(X)\in\{X^2-X,\ T(X),\ T(X^2)-T(X)\}.
\]
For each \(0<\rho<1\) there are \(c_\rho,\eta_\rho>0\) such that every nontorsion algebraic unit \(x\) with \(h(x)<\eta_\rho\) and every algebraic \(y\) satisfy
\[
 \boxed{\quad b(y)+\mathbb E_\sigma\log^+
        \frac{|D(\sigma x)-2\sigma y|}{2\rho}\ \ge\ c_\rho .\quad}     \tag{7}
\]
The constants are common to the three choices and independent of both field degrees.
On any sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) of degree \(d\) and total logarithmic measure \(\mu\), (7) holds eventually for every root \(z\) and simultaneously for \(x=z^k\) with \(1\le k\le K_d\) whenever \(K_d\mu/d\to0\).
For \(D=X^2-X\) the [interpolation bound (17)](#traces) applies to every choice of representatives modulo two of the first \(d\) moments of \(D(z^k)\) against the power basis.
If the sum of logarithmic excesses over the \(d\) embeddings is \(o(d)\), the interpolated multiplier has denominator norm at least \(\exp((c_\rho-o(1))d)\).
The [reciprocal example](#control) realizes zero error with exponential denominator norm.

<a id="places"></a>
## Normalizations at the finite and infinite places

Use the [integer ideal valuations of BGH21, arXiv v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) and put \(|u|_{\mathfrak q}=(N\mathfrak q)^{-\operatorname{ord}_{\mathfrak q}u}\) for nonzero \(u\), with \(|0|_{\mathfrak q}=0\).
The [factorization of fractional ideals](../audits/literature/Sut21d/readme.md#edition) in \(\mathcal O_L\) gives the exponent \(\max(0,-\operatorname{ord}_{\mathfrak q}y)\) in \(\mathfrak d_L(y)\) for \(y\ne0\).
For \(y=0\) this ideal is the whole ring.
Consequently
\[
 b(y)=\frac1{[L:\mathbb Q]}\sum_{\mathfrak q}\log^+|y|_{\mathfrak q},
 \qquad
 \mathbb E_\sigma\log|\sigma u|
       =-\frac1{[L:\mathbb Q]}\sum_{\mathfrak q}\log|u|_{\mathfrak q}
       \ge-b(u)\quad(u\ne0).                                         \tag{8}
\]
The identity follows by taking the norm of the principal ideal, first for integers of \(L\) and then for their quotients, as in [C904 v275, (16)](Yin_C_G0904_v275.md#layers).
Under field extension each local logarithm is multiplied by the relative ramification index times residue degree at the prime above it.
These products sum to the extension degree above each prime by [Sut21e, Theorem 5.35, pp. 10–11](../audits/literature/Sut21e/readme.md#edition), used at statement scope with the [qualification on the quotient](../audits/literature/Sut21e/readme.md#quotient).
Each complex embedding has that many extensions by separability, so both averages are unchanged, as in [C904 v313](Yin_C_G0904_v313.md#places).
For a rational prime \(\ell\) and a prime above it of absolute indices \(e,f\), the logarithm used here is \(ef\) times the one extending \(|\ell|_\ell=\ell^{-1}\).
This gives the stated absolute height, including the contribution of the leading coefficient of the primitive minimal polynomial.
For a unit \(x\), (8) gives \(\mathbb E_\sigma|\log|\sigma x||=2h(x)\).

For each \(i\) work in a [finite Galois splitting field](../audits/literature/Mil22/readme.md#finite-splitting-field) of the product of the coordinate minimal polynomials over \(\mathbb Q\).
We use the fixed field and orbit statements there.
Write \(v_i=(z_i,y_i)\) and take any fixed number \(n\) of rows \(\tau_a v_i\) with \(\tau_a\) in the Galois group, allowing the choices to vary with \(i\).
A common uniform automorphism \(\sigma\) makes each \(\sigma\tau_a v_i\) have the full embedding distribution by invariance under right multiplication.
No independence between rows is required.

<a id="rows"></a>
## Determinants with exceptional rows and denominators

Assume (1) and (2).
Put \(M=\max(1,\max_{(z,w)\in K}|w|)\) and let \(d_i(\sigma)\) be the distance in (2).
For each row, writing \((z,w)=\sigma\tau_a v_i\), we have
\[
 \log^+|w|\le \log M+\log(1+d_i(\sigma\tau_a)),\qquad
 \mathbb E_\sigma\sum_{\ell=1}^p|\log|z_\ell||=2\sum_{\ell=1}^p h(z_{i,\ell}).
\]
In particular the expectation of the sum of these logarithmic sizes restricted to any event of probability tending to zero tends to zero.
Also \(\mathbb P_\sigma(d_i>\epsilon)\to0\) for each \(\epsilon>0\), by division by \(\log(1+\epsilon)\) in (2).
Conversely, the bounded conjugates in [C1021 v3](Yin_C_G1021_v3.md#conjugates) give (2) for the limit set there.
Indeed the base moduli approach one in probability and any sequence of points approaching the torus in the base while staying a fixed distance from that set would have a convergent subsequence contradicting its definition.
The distances there are bounded.

On any subsequence let \(K'\subset\mathbb T^p\times\mathbb C\) be a nonempty compact set to which the distance tends to zero in probability.
Initially take \(K'=K\).
For a fixed list \(B_1,\ldots,B_n\) in \(\mathbb C[Z^{\pm1},Y]\) write
\[
 \Delta_\sigma(B)=\det(B_j(\sigma\tau_a v_i))_{a,j=1}^n .
\]
Then
\[
 \limsup_i\mathbb E_\sigma\log|\Delta_\sigma(B)|
       \le \log(n!)+\sum_{j=1}^n\log\|B_j\|_{K'} .                    \tag{9}
\]
Indeed for fixed \(\epsilon>0\) every \(|B_j|\) is at most \(\|B_j\|_{K'}+\epsilon\) sufficiently close to \(K'\), by compactness away from the coordinate hyperplanes of the base.
The probability that any row leaves this neighborhood tends to zero by the union bound.
Everywhere, expansion of the determinant bounds its positive logarithm by a constant for this list times one plus the sum of the above logarithmic sizes over the rows.
Thus the exceptional event contributes at most \(o(1)\) to the upper bound.
On the other event expand using the enlarged norms and then let \(\epsilon\downarrow0\).
This also proves (9) when a norm vanishes.

For a fixed list of integral polynomials of \(Y\)-degrees at most \(J\), \(\Delta_\sigma(B)=\sigma\Delta_1(B)\).
At each finite prime of the splitting field the base entries and their inverses are units, so
\[
 \log^+|\Delta_1(B)|_{\mathfrak q}
       \le J\sum_{a=1}^n\log^+|\tau_a y_i|_{\mathfrak q}.             \tag{10}
\]
The bound holds for every minor using these rows and for every integer linear combination of such minors, by the ultrametric inequality.
The normalized sum of the right side is \(Jn b(y_i)=o(1)\), since conjugation permutes primes with their norms.
By (8), every nonzero such determinant has mean conjugate log modulus at least \(-o(1)\) at fixed \(n,J\).

If the full evaluation matrix of a fixed integral list on all conjugates has deficient column rank infinitely often, some fixed nontrivial rational linear combination vanishes at infinitely many \(v_i\).
Pass to a subsequence with the same maximal independent sublist and one additional column.
Rank zero gives an individual vanishing column.
Otherwise the coefficients expressing the additional column in the sublist are rational by uniqueness, since the Galois group permutes all rows.
Restrict to a nonsingular square minor of the independent columns and solve for each coefficient as a quotient \(u/v\) of minors with \(v\ne0\).
By (8), for the splitting field \(L\),
\[
 h(u/v)=\mathbb E_\sigma\log\max(|\sigma u|,|\sigma v|)
    +\frac1{[L:\mathbb Q]}\sum_{\mathfrak q}
                    \log\max(|u|_{\mathfrak q},|v|_{\mathfrak q}).
\]
The first term is bounded above uniformly by the sum of the expectations of \(\log^+|\sigma u|\) and \(\log^+|\sigma v|\), bounded by the determinant expansion on the whole probability space.
The second is at most \(o(1)\) by (10).
For a reduced rational number \(a/b\) with \(b>0\) this height equals \(\log\max(|a|,b)\), since its denominator ideal over \(\mathbb Q\) is \((b)\).
There are finitely many possible coefficient lists, which proves the assertion.

<a id="factor"></a>
## A fixed irreducible equation

Apply the [first column replacement in C1021 v3](Yin_C_G1021_v3.md#relation) with \(K'=K\).
For an integer \(q>t\) take \(m=q^3\) and all \(n=q(2m+1)^p\) monomials \(Z^\alpha Y^j\) with \(\|\alpha\|_\infty\le m\), \(0\le j<q\).
Let \(\lambda\) be the last base exponent of \([Y^t]H\).
For \(j=tu+v\), \(0\le v<t\), replace the monomial by
\[
                       Z^{\alpha-u\lambda} H^uY^v
\]
when \(\alpha\) is at distance at least \(C_H q\) from all faces of the box.
Take \(C_H>\|\gamma-\lambda\|_\infty\) for every base exponent \(\gamma\) of \(H\).
Each term moves by at most \(u C_H\) in the maximum norm, so it stays in the box.
Ordering first by \(Y\)-degree and then lexicographically gives a triangular change with diagonal one, since the last term of the new column is \(Z^\alpha Y^j\).
The determinant is unchanged on each set of conjugated rows even with \(H\) held fixed.

For \(\|H\|_K<\theta<1\) the changed columns have log norms at most \(t\log M+u\log\theta\).
The boundary fraction is \(O_H(q/m)\), with log norms at most \(q\log M\).
The average of \(u\) over the degrees is \(q/(2t)+O(1)\).
Hence the sum of the log norms is at most \(-c n q\) for some \(c>0\) and all sufficiently large \(q\).
Since \(\log(n!)=O_p(n\log q)\), fix \(q\) large enough that \(\log(n!)-c n q<0\).
Full rank infinitely often would give nonzero original determinants, contradicting (9) for the changed list and (10) for the original one.
The rational dependence just proved supplies a fixed equation on a subsequence.

Factor over \(\mathbb Q[Z^{\pm1},Y]\) and choose an irreducible factor \(F=\sum_{j=0}^r a_j(Z)Y^j\) that vanishes infinitely often, scaled to integral coefficients of gcd one.
Pass to this subsequence.
The escape in (1) gives \(r>0\).
Use [Gauss's lemma, Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) in the unique factorization domain obtained by adjoining polynomial variables over \(\mathbb Q\) and inverting the base variables.
The \(a_j\) have no common nonunit factor there, so \(F\) is irreducible over \(\mathbb Q(Z)\) in \(Y\), and divisibility by \(F\) over this field descends to the Laurent ring for polynomial inputs over that ring.
Any rational Laurent polynomial in \(Z,Y\) with nonnegative \(Y\)-degrees vanishing infinitely often along this subsequence is divisible by \(F\).
Otherwise a polynomial combination with \(F\) over \(\mathbb Q(Z)\) equal to one, after clearing denominators, would contradict (1).
In particular every fixed integral list independent modulo \(F\) over \(\mathbb Q\) has full evaluation rank eventually, by the fixed rational dependence argument.
This eventual assertion survives all further extractions, with a threshold for each fixed list.

<a id="index"></a>
## The leading coefficient and the finite places

Write \(a=a_r\).
For a nonzero Laurent polynomial \(V\) in \(p\) variables use \(m(V)=\int_{\mathbb T^p}\log|V|\,d\nu\) with [Haar probability, Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero univariate polynomial the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
             m\left(c\prod_j(X-\beta_j)\right)
                =\log|c|+\sum_j\log^+|\beta_j| .
\]
Monomials of coefficient one have modulus one on the torus, and boundary zeros have integrable logarithms.
In one variable \(m(V)\ge\log|c_*|\) for either extreme coefficient \(c_*\), by applying the formula to the polynomial and its reversal after removing the initial monomial.
Iterate in lexicographic order to bound \(m(V)\) from below by the log modulus of its last coefficient.
Indeed the exceptional sections where a nonzero extreme coefficient vanishes form a null set by induction, starting with the finite zero set in one variable.
On the remaining sections the positive log is bounded and the integral of the negative part is bounded by that constant minus the log modulus of the extreme coefficient.
Induction and [Tao11, Theorem 1.7.15, pp. 200–201](../audits/literature/Tao11/Yin_U001.md#fubini) applied to the two nonnegative parts give integrability and both orders.
In particular \(m(a)\ge0\).

We use the [coefficient matrix of C1021 v3](Yin_C_G1021_v3.md#index) and track the denominator after division by its minor.
For each integer \(q>r\) choose a positive integer \(T_0\) polynomially bounded in \(q\) such that every base exponent in \(F,P_0,\ldots,P_{q-1}\) has maximum norm at most \(T_0/3\), using (3).
Put \(m=q^3T_0\) and
\[
 I_j=[-m-(q-j)T_0,m+(q-j)T_0]^p\cap\mathbb Z^p\qquad(0\le j<q).
\]
In the space spanned by \(Z^\alpha Y^j\), \(\alpha\in I_j\), use the basis \(Z^\alpha P_j\) instead.
Every term of lower degree fits the larger box at that degree.
The change and its inverse are integral and triangular with diagonal one.

A rational basis for the multiples of \(F\) in this space consists of
\[
 Z^\beta Y^{j-r}F,\qquad r\le j<q,\qquad
 \beta\in J_j=\{\beta\in\mathbb Z^p:\beta+\operatorname{supp}a\subset I_j\}.
 \tag{11}
\]
Indeed the lower terms fit since their displacement from a top exponent is at most \(2T_0/3\).
In a product of nonzero Laurent polynomials the two extreme exponents in each coordinate add separately, since the corresponding extreme coefficient polynomials have nonzero product.
Thus the top coefficient of a multiplier at level \(j-r\) is supported on \(J_j\) if its product with \(a\) fits \(I_j\).
Descending subtraction proves spanning and multiplication by \(F\) gives independence.

Form the integer matrix \(R\) of these \(n\) columns in the new basis of size \(n+s\).
The gcd of its maximal minors is one.
Indeed modulo each prime \(F\) remains nonzero by primitivity, so multiplication by it preserves independence of the distinct monomials in (11), and the basis change stays invertible.

At the top level \(j\) of each group of columns the coefficient vectors are the translates \(Z^\beta a\), \(\beta\in J_j\).
Their Euclidean volume is at least \(\exp(|J_j|m(a))\).
In lexicographic order the distance from each vector to the preceding span is the minimum coefficient two-norm of \(aU\) with \(U\) equal to the current monomial plus a combination of earlier ones.
Orthogonality identifies this norm with the torus \(L^2\) norm.
Integrating \(\log v\le v-1\) for the squared modulus divided by its mean bounds the norm below by \(\exp(m(a)+m(U))\), and \(m(U)\ge0\) by its last coefficient.
Multiply the distances.
Expansion of the Gram determinant as the sum of squared maximal minors therefore gives a minor of absolute value at least
\[
               \exp(|J_j|m(a))\binom{|I_j|}{|J_j|}^{-1/2}.
\]
Choosing those rows at every level gives a block triangular minor \(D_R\) with these factors.
Each \(J_j\) is a rectangular box obtained by shifting the faces of \(I_j\) by fixed amounts depending on \(a\).
Thus \(|J_j|\asymp m^p\), \(|I_j|-|J_j|=O_F(m^{p-1})\), and
\[
 n\asymp q m^p,\qquad s=O_F(m^p+q m^{p-1})=O_F(m^p),\qquad
 \log|D_R|\ge n m(a)-O_F(qm^{p-1}\log m).                            \tag{12}
\]
Here the \(r\) lowest levels contribute \(O_F(m^p)\) to \(s\), and we used \(\binom{u}{v}\le u^{u-v}\).

The \(s\) basis elements at rows complementary to \(D_R\) are independent modulo \(F\), since a relation among them would give a combination of the columns of \(R\) vanishing on the invertible minor.
For each fixed \(q\) and sufficiently large \(i\) choose \(s\) conjugate rows on which these evaluations have nonzero determinant \(\Delta\).
Write \(E\) for the full \(s\) by \(n+s\) evaluation matrix on those rows.
Then \(ER=0\).
Every maximal minor of \(E\) equals the complementary minor of \(R\) times \(\pm\Delta/D_R\).
To see this permute the coordinates so the selected rows of \(R\) come first.
Normalize \(R\) on the right by the inverse of its top square block and \(E\) on the left by the inverse of its last square block.
They become \(\begin{pmatrix}I_n\\ B\end{pmatrix}\) and \((-B,I_s)\), respectively.
Expansion in the identity entries of any complementary pair leaves the same minor of \(B\) up to sign, and undoing the normalizations gives the ratio asserted.

An integer combination of the maximal minors of \(R\) equals one.
It follows that \(\Delta/D_R\) is an integer combination of maximal minors of \(E\), so (10) gives
\[
 b(\Delta/D_R)\le s(q-1)b(y_i).
\]
In particular no separate finite cost for \(D_R\) enters.
Apply (8) to the quotient and (9) to the complementary columns, whose norms on \(K\) are bounded by (3).
At fixed \(q\) this gives
\[
 \log|D_R|\le\limsup_i\mathbb E_\sigma\log|\sigma\Delta|
        \le\log(s!)+O_C(s\log q).
\]
Indeed \(\mathbb E_\sigma\log|\sigma\Delta|\ge\log|D_R|-s(q-1)b(y_i)\), and the last term tends to zero before \(q\) grows.
Since \(\log m=O_{C,F}(\log q)\), division by \(n\) in (12) and passage to \(q\to\infty\) give \(m(a)=0\).

<a id="branches"></a>
## Detecting a missing root over a regular point

Work on any further subsequence and with any compact \(K'\subset\mathbb T^p\times\mathbb C\) to which the distance tends to zero in probability.
We may intersect \(K'\) with \(F=0\).
Indeed the row points satisfy the equation exactly.
Any sequence of such points at distance tending to zero from \(K'\) has a subsequence converging to a point of the intersection, by compactness and continuity away from the base coordinate hyperplanes.
This proves nonemptiness and shows that sufficiently small distance to \(K'\) on the equation implies any prescribed positive distance bound to the intersection.

Call a point \(z\in\mathbb T^p\) regular if \(a(z)\ne0\) and the \(r\) roots are simple.
These points have full measure and are dense.
Indeed \(F\) and \(F_Y\) are relatively prime over \(\mathbb Q(Z)\) by irreducibility and characteristic zero, and clearing denominators in a combination equal to one excludes only the zeros of a nonzero Laurent polynomial.

Suppose a root over a regular point is missing from \(K'\).
In a small open neighborhood there is a smooth branch \(w=b_0(z)\) avoiding \(K'\).
Choose a disk about the missing root whose closure avoids the other roots.
By compactness we may take the disk and the base neighborhood small enough that their product avoids \(K'\) and \(a\) stays nonzero on the base neighborhood.
The polynomial changes on the boundary by less than its original minimum modulus there after shrinking the neighborhood.
The [disk comparison of Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) keeps exactly one root inside, counted with multiplicity.
As in the [local root formula in C1020 v4](Yin_C_G1020_v4.md#motion), integration of \(YF_Y/F\) around the boundary divided by \(2\pi i\) gives that root by factorization into linear factors.
The denominator stays bounded away from zero there, allowing differentiation in the angular variables to every order.

Use the [Fourier test of C1021 v3](Yin_C_G1021_v3.md#branches).
Take a nonnegative smooth function \(\phi\) of positive integral compactly supported in the neighborhood, for instance a product of rescaled copies of \(\exp(-1/(1-u^2))\) on \(|u|<1\) extended by zero.
On that neighborhood put
\[
 \sum_{j=0}^{r-1}f_j(z)Y^j
           =\phi(z)\frac{F(z,Y)}{a(z)(Y-b_0(z))}
\]
and extend the coefficients by zero elsewhere.
The quotient is polynomial in \(Y\) with smooth coefficients, \(f_{r-1}=\phi\), and the sum vanishes on \(K'\) because all its points in this neighborhood lie on other branches.
Truncate the Fourier series of all \(f_j\) to \(\|\alpha\|_\infty\le m\), using coefficients \(\widehat f_j(\alpha)=\int f_j(z)z^{-\alpha}\,d\nu(z)\), and let \(B_m\) be the resulting polynomial in \(Z^{\pm1},Y\).
For every \(A>0\),
\[
                       \|B_m\|_{K'}=O_A(m^{-A}).                     \tag{13}
\]
Indeed repeated integration by parts in a coordinate of largest frequency gives arbitrary polynomial decay.
The absolutely convergent series represents the function since a continuous difference with zero Fourier coefficients has zero convolutions with the products of the kernels \(n^{-1}|1+z+\cdots+z^{n-1}|^2\).
Each kernel has integral one and mass tending to zero outside each fixed neighborhood of one by the geometric sum.
Uniform continuity thus gives convergence of these convolutions to the difference.
Summing the coefficient tails with decay exponent greater than \(p+A\) proves (13) since the vertical coordinate is bounded on \(K'\).

Use the \(n=r(4m+1)^p\) monomials \(Z^\alpha Y^j\) for \(\|\alpha\|_\infty\le2m,\ 0\le j<r\).
They are independent modulo \(F\) by \(Y\)-degree and have a nonzero evaluation determinant eventually for each fixed \(m\).
Fix a positive integer \(L_0\) so large that
\[
 \sum_{\beta\in L_0\mathbb Z^p\setminus\{0\}}|\widehat\phi(\beta)|
                       \le\widehat\phi(0)/2 .
\]
This is possible by absolute convergence.
For \(\alpha\in L_0\mathbb Z^p,\ \|\alpha\|_\infty\le m\), replace \(Z^\alpha Y^{r-1}\) by \(Z^\alpha B_m\).
The supports fit and the number \(s\) of replacements satisfies \(s\ge c n\) for some fixed \(c>0\) and large \(m\).
Expansion along the unchanged columns reduces the determinant of this change to the matrix on the replaced indices with entries \(\widehat\phi(\alpha-\beta)\) for \(\|\alpha-\beta\|_\infty\le m\) and zero otherwise.
Its diagonal is \(\widehat\phi(0)>0\) and the sum of the moduli of the off-diagonal entries in each row is at most half that value.
Using a component of largest modulus in each eigenvector shows that every eigenvalue has modulus at least \(\widehat\phi(0)/2\).
Thus the change has determinant of modulus at least \((\widehat\phi(0)/2)^s\).

For each fixed \(m\) the original determinant has mean conjugate log modulus at least \(-n(r-1)b(y_i)\) by (8) and (10).
The same complex change acts on every conjugated set of rows.
Hence the lower limit of the mean log modulus of the changed determinant is at least \(s\log(\widehat\phi(0)/2)\).
By (9) and (13) the upper limit is at most
\[
                     \log(n!)-A s\log m+O_A(n).
\]
The unchanged columns have uniformly bounded norms on \(K'\) since their base monomials have modulus one and \(j<r\).
Choose \(A\) with \(Ac>p+1\), then take \(m\) large to contradict the lower limit.
This proves inclusion of every regular branch in \(K'\).

<a id="monic"></a>
## Exceptional fibers and positive proportions

First use \(K'=K\cap\{F=0\}\).
At every regular point the symmetric expressions for the coefficients give
\[
               |a_j(z)|\le C_{r,M}|a(z)|\qquad (0\le j\le r).
\]
Continuity extends the inequalities to the whole torus.
We apply the [last denominator argument of C1021 v3](Yin_C_G1021_v3.md#monic).
If \(a\) has at least two terms, choose a coordinate in which the largest and smallest exponents differ.
For almost every choice of the remaining coordinates both extreme coefficients are nonzero.
Each is an integral Laurent polynomial in those coordinates and has nonnegative log mean by the [extreme coefficient bound](#index).
The section log mean dominates the log modulus of each extreme.
Since \(m(a)=0\), equality with both extremes holds almost everywhere.
The one-variable formula from the two ends puts all roots of each such section, after removing its initial monomial, on the circle.
There is at least one root and the inequalities force all the \(a_j\) to vanish there.

Over the fraction field in the remaining variables, with the selected variable inverted, the \(a_j\) have gcd one.
Any common nonunit factor would descend by primitive factorization to a common nonunit in the original Laurent ring.
A combination equal to one in this one-variable ring therefore yields, upon clearing denominators, a nonzero Laurent polynomial in the remaining variables as a combination of the \(a_j\).
This precludes the common root almost everywhere and also covers \(p=1\), when the resulting polynomial is a nonzero constant.
Thus \(a\) is a monomial of coefficient \(1\) or \(-1\) by \(m(a)=0\).
Dividing by it gives (4).

For every admissible \(K'\) above, regular branch inclusion now extends to all points.
For a root at an exceptional point take arbitrarily small disks centered there with boundaries free of roots.
By the same strict disk comparison the positive root count persists at sufficiently close regular points.
Taking limits in the closed set \(K'\) gives the claimed root.
In particular all roots lie in \(K\).
If (5) failed, pass to a further subsequence on which the probability of \(U\) tends to zero.
Then the distance to \(K\setminus U\) tends to zero in probability.
Indeed (2) and the vanishing probability of \(U\) supply points outside \(U\) approaching \(K\).
Any such sequence has a subsequence converging into \(K\setminus U\), so for each \(\epsilon>0\) all points outside \(U\) sufficiently close to \(K\) have distance less than \(\epsilon\) to \(K\setminus U\).
This gives a nonempty compact \(K'\) missing the chosen root, contrary to the inclusion just proved.
Finally, applying (5) to successively smaller neighborhoods and taking increasing indices gives actual convergent conjugates.

On the subsequence in (4), every coefficient of \(F(z_i,Y)\) is integral at every finite prime because all base entries are units.
If \(|y_i|_{\mathfrak q}>1\), the leading term \(y_i^r\) strictly dominates each lower term there, contradicting (4).
Thus \(b(y_i)=0\) on this subsequence.
If infinitely many of the original \(y_i\) were nonintegral, (1)–(3) and the condition on \(H\) would persist on their indices.
Applying the argument there would give a subsequence of integral values, a contradiction.

<a id="rounding"></a>
## A monic polynomial supplies the approximations

Assume (1) and (6).
Let \(t=\deg_Y G>0\) and let \(G^*\) be obtained by conjugating the coefficients.
The same bound (6) holds for \(G^*\), since complex conjugation permutes the embeddings and \(|G^*(z,w)|=|G(\overline z,\overline w)|\).
Set
\[
 K=\{(z,w)\in\mathbb T^p\times\mathbb C:
                     |G(z,w)|\le\rho,\ |G^*(z,w)|\le\rho\}.
\]
To see the required control at infinity, write \(G=Y^t+\sum_{j<t}g_j(Z)Y^j\).
When \(|w|\ge1\) and \(|w|\ge 2\sum_{j<t}|g_j(z)|\), one has \(|G(z,w)|\ge |w|^t/2\).
In the other cases \(|w|\le 1+2\sum_{j<t}|g_j(z)|\).
Each Laurent monomial \(z^\alpha\) has modulus at most \(\exp(\|\alpha\|_\infty\sum_\ell|\log|z_\ell||)\).
Together these bounds give, with a fixed constant,
\[
 \log^+|w|\le C_{G,\rho}\left(1+\sum_{\ell=1}^p|\log|z_\ell||
                           +\log^+(|G(z,w)|/\rho)\right).            \tag{14}
\]
In particular \(K\) is closed and bounded.
On the random rows the sum of absolute base logarithms and the two positive logarithmic excesses tends to zero in mean.
One can choose a row at each index with this sum tending to zero.
By (14) it has a convergent subsequence with limit in \(K\), so \(K\) is nonempty.
The same compactness argument shows that the distance to \(K\) tends to zero in probability, since any fixed positive lower bound on the distance forces a positive lower bound on that sum.
Moreover \(\log(1+\operatorname{dist}((z,w),K))\) is bounded by a fixed constant times one plus the sum by (14).
On the event where the distance exceeds \(\epsilon>0\), the expectation of this upper bound restricted to the event tends to zero.
On the complement use \(\log(1+\epsilon)\), proving (2).

The polynomial \(H=(G+G^*)/2\) is real and monic with norm at most \(\rho\) on \(K\).
Let \(D_0\ge1\) bound the maximum norms of its base exponents.
For \(k=tu+v\), \(0\le v<t\), put \(W_k=H^uY^v\).
It is monic of degree \(k\) in \(Y\) and
\[
 \|W_k\|_K\le M^{t-1}\rho^{\lfloor k/t\rfloor},\qquad
 \|\alpha\|_\infty\le D_0(k-l)
       \quad\text{for }Z^\alpha Y^l\text{ in }W_k .
\]
Indeed each choice of a term other than \(Y^t\) in a factor of \(H\) lowers the degree by at least one.

Start with \(W_j\).
For \(k=j-1,\ldots,0\), add \(B_k(Z)W_k\) where \(B_k\) rounds each coefficient of the current \(Y^k\) term to a nearest integer by adding the rounding difference.
The coefficients being rounded are real, so every coefficient of \(B_k\) has absolute value at most \(1/2\).
Take zero difference at absent terms.
Inductively the current coefficient of \(Y^l\) has support in \(\|\alpha\|_\infty\le D_0(j-l)\).
Indeed \(B_k\) uses only exponents of norm at most \(D_0(j-k)\) and multiplication by the level \(l\) coefficient of \(W_k\) adds at most \(D_0(k-l)\).
Monicity fixes the current level and leaves all higher ones unchanged.
The final polynomial \(P_j\) is monic integral, with base exponents of norm at most \(D_0j\), and
\[
 \|P_j\|_K\le M^{t-1}\left(\rho^{\lfloor j/t\rfloor}
     +\frac12\sum_{k=0}^{j-1}(2D_0(j-k)+1)^p\rho^{\lfloor k/t\rfloor}\right)
              =O_{G,K,\rho}((j+1)^p).
\]
Here the sum of \(\rho^{\lfloor k/t\rfloor}\) over all \(k\ge0\) is \(t/(1-\rho)\).
This proves (3), including \(P_0=1\), and hence (4) and (5) under (6).

<a id="fibers"></a>
## Two specializations above the same prime

For fixed \(G,\rho\) as in (6), suppose there is no \(F\in\mathbb Z[Z^{\pm1},Y]\) monic of positive degree and irreducible in \(\mathbb Q(Z)[Y]\) for which every root \(w\) above every \(z\in\mathbb T^p\) satisfies \(|G(z,w)|\le\rho\).
Then there are a finite set \(\mathcal S\) of nonzero rational Laurent polynomials in the base and \(c,\eta>0\) such that
\[
 \max_\ell h(z_\ell)<\eta,\quad A(z)\ne0\ (A\in\mathcal S)
 \quad\Longrightarrow\quad
 b(y)+\mathbb E_\sigma\log^+\frac{|G(\sigma z,\sigma y)|}{\rho}\ge c
 \tag{15}
\]
for all unit tuples and all algebraic \(y\).
Indeed enumerate the countably many nonzero rational Laurent polynomials.
If the assertion fails, take the first \(i\) of them and \(c=\eta=1/i\) to produce a sequence satisfying (1) and (6), contradicting the hypothesis.
For \(p=1\) each member of the finite list has only finitely many nonzero roots.
Every nontorsion algebraic unit has positive height.
Otherwise its conjugates all have modulus one by (8), and the monic integral polynomials formed from their positive powers have bounded coefficients and fixed degree.
Only finitely many roots occur, forcing two powers to coincide, as in the [measure-one characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Reducing \(\eta\) therefore removes the finite list for nontorsion units.

For (7) take \(G=Y-D(Z)/2\).
At the indicated points the centers have the following values, with \(\mathrm i^2=-1\).
\[
 \begin{array}{c|cc|cc}
 D & z_1 & z_2 & D(z_1)/2 & D(z_2)/2\\ \hline
 X^2-X & 1 & -1 &0&1\\
 T(X)&1&\mathrm i&1&0\\
 T(X^2)-T(X)&1&\mathrm i&0&-1
 \end{array}
\]
If \(F\) as above existed, a root of \(F(z_j,Y)\) would be an algebraic integer.
At \(z_j=\mathrm i\) this also follows from the monic integral product \(F(\mathrm i,Y)F(-\mathrm i,Y)\).
Every conjugate of the root lies within \(\rho\) of the same integer center, since \(-\mathrm i\) gives the same center as \(\mathrm i\) in the two relevant cases.
Subtracting the center gives an algebraic integer whose norm has modulus strictly below one, hence zero.
Thus \(F(z_j,Y)=(Y-D(z_j)/2)^r\).
The two specializations must coincide on reduction modulo two in the first case and modulo \(1-\mathrm i\) in \(\mathbb Z[\mathrm i]\) in the other two, since the base units have the same image.
Their constant terms reduce to zero and one in some order.
This contradiction proves (7) by (15), taking minima of the three pairs of constants.

For \(D=X^2-X\) the upper endpoint \(\rho=1\) cannot be included.
Taking \(y=0\) gives mean logarithmic excess at most \(2h(x)\), since \(|w^2-w|/2\le\max(1,|w|)^2\).
Take for \(x\) the positive \(n\)-th root of the real unit \((3+\sqrt5)/2\).
Both \(x\) and \(x^{-1}\) satisfy \(X^{2n}-3X^n+1=0\), and \(x>1\) has height \(h((3+\sqrt5)/2)/n\) by averaging in the same field.

<a id="traces"></a>
## Interpolation on the original record

A [strict record in C933 v35](Yin_C_G0933_v35.md#records) is monic of degree \(d\) with \(0<\mu=m(P)=\mathfrak m_d<\mathfrak m_{d-1}\), where \(\mathfrak m_j\) is the smallest positive total logarithmic Mahler measure among all nonzero integer polynomials of degree at most \(j\).
The [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) includes the log modulus of the leading coefficient and counts roots with multiplicity.
Failure of the uniform gap supplies a sequence of strict records with \(\mu\to0\) by that reduction.
On its tail \(P\) is irreducible and reciprocal of even degree, with constant term one and every root \(z\) a nontorsion unit of height \(\mu/d\).
Use \(L=\mathbb Q(z)\) and \(t_j=\operatorname{Tr}_{L/\mathbb Q}(z^j)\) for \(j\in\mathbb Z\).
These sums of conjugates are rational algebraic integers.

For every \(k\ge1\) the [divided difference of C147 v193](Yin_C_G0147_v193.md#generating) gives \((t_{2k}-t_k)/2\in\mathbb Z\).
Indeed the cross terms of \(t_k^2\) are twice the sum of the products over unordered pairs, an integer sum by symmetry and integrality, and \(t_k^2\equiv t_k\bmod 2\).
Summing \(T(\beta^{2k})-T(\beta^k)\) over the inverse pairs \(\{\beta,\beta^{-1}\}\) gives this same undivided difference.
For any sequence of positive integers \(K_d\) with \(K_d\mu/d\to0\), the bound (7) holds on all sufficiently late records simultaneously for every \(1\le k\le K_d\) with \(x=z^k\), because \(h(z^k)=k\mu/d\).
In particular \(K_d=d\) is allowed.
For integral \(y\) with \(|D(\sigma x)-2\sigma y|\le B_0\) at all embeddings, where \(B_0>2\rho\), at least a fraction \(c_\rho/\log(B_0/(2\rho))\) of embeddings have error greater than \(2\rho\).
Indeed \(b(y)=0\), and the contributing summands in (7) are at most \(\log(B_0/(2\rho))\).

For \(D=X^2-X\) choose any simultaneous representatives
\[
 e_j\in\mathbb Z,\qquad e_j\equiv t_{j+2k}-t_{j+k}\pmod 2,\qquad
                  0\le j<d .
\]
This includes all nearest choices \(e_j\in\{0,1,-1\}\) of the required parity.
Define
\[
 f_j=\frac{t_{j+2k}-t_{j+k}-e_j}{2},\qquad
 B(X)=\left[P(X)\sum_{j=0}^{d-1}f_jX^{-j-1}\right]_{\ge0},
 \qquad y=\frac{B(z)}{P'(z)},\qquad E=z^{2k}-z^k-2y,                 \tag{16}
\]
where the brackets retain the nonnegative powers.
Then \(B\in\mathbb Z[X]\) has degree less than \(d\) if nonzero.
The partial fraction identity
\[
          \frac{B(X)}{P(X)}=
          \sum_{P(\beta)=0}\frac{B(\beta)}{P'(\beta)(X-\beta)}
\]
follows by multiplying by \(P\) and evaluating the two polynomials of degree less than \(d\) at the \(d\) distinct roots.
At infinity the discarded part of the product in (16) divided by \(P\) is \(O(X^{-d-1})\).
Comparing the coefficients through \(X^{-d}\) therefore gives
\[
       \operatorname{Tr}_{L/\mathbb Q}(y z^j)=f_j,\qquad
       \operatorname{Tr}_{L/\mathbb Q}(E z^j)=e_j
               \quad(0\le j<d).
\]
The moments determine \(y\) uniquely because the matrix with columns \((1,\beta,\ldots,\beta^{d-1})^{\mathsf T}\) is invertible by polynomial interpolation.
Thus \(y\) lies in the trace dual of \(\mathbb Z[z]\), the elements pairing integrally with this order under the trace of the product.
The power basis spans that order since \(P\) is monic of degree \(d\).

Put \(\mathfrak g=(B(z),P'(z))\mathcal O_L\).
At each prime the exponent of \(\mathfrak g\) is the minimum of the two orders, with order \(+\infty\) for zero.
The denominator exponent of \(y\) is the order of \(P'(z)\) minus that minimum.
Hence
\[
 N\mathfrak d_L(y)=\frac{|N_{L/\mathbb Q}P'(z)|}{N\mathfrak g}
                 =\frac{|\operatorname{disc}P|}{N\mathfrak g},
\]
since multiplying \(P'(\beta)=\prod_{\gamma\ne\beta}(\beta-\gamma)\) over the roots gives the discriminant up to sign.
This calculation takes place in the full ring of integers even when \(\mathbb Z[z]\) is a proper suborder.
Multiplying (7) by \(d\) gives
\[
 \boxed{\quad
 \log\frac{|\operatorname{disc}P|}{N\mathfrak g}
     +\sum_{\sigma:L\hookrightarrow\mathbb C}
           \log^+\frac{|\sigma E|}{2\rho}\ \ge\ c_\rho d .
 \quad}                                                               \tag{17}
\]
In particular a sum of logarithmic excesses \(o(d)\) forces \(N\mathfrak d_L(y)\ge\exp((c_\rho-o(1))d)\) for the very same representatives.

<a id="control"></a>
## Exact aggregate cancellation and its denominator

Use the [reciprocal family of C147 v179](Yin_C_G0147_v179.md#concentration), also used for the [two trace estimates in C948 v6](Yin_C_G0948_v6.md#statement).
For \(g=2^s,\ s\ge1\), let
\[
                 P=X^{2g}-2X^{g+1}-2X^{g-1}+1,\qquad d=2g.
\]
The [family calculation](Yin_C_G0147_v179.md#family) gives irreducibility and preservation of degree at every positive power.
Here \(m(P)\to\log 2\), so \(h(z)\to0\).
Modulo two \(P=(X+1)^d\).
The reduction of the companion matrix has all eigenvalues one with multiplicity \(d\), so every nonnegative power has trace \(d=0\) in characteristic two, as is also seen by triangularizing it.
Thus \(e_j=0\) for every \(0\le j<d\) is permitted at \(k=1\).
Uniqueness in (16) gives \(y=(z^2-z)/2\) and \(E=0\).
Since \(z\) is a unit and \(P(1)=-2\), the ideal generated by \(z^2-z\) has norm two.
Its quotient ring therefore has two elements and the ideal contains two.
The common ideal of \(z^2-z\) and \(2\) has norm two, giving
\[
                          N\mathfrak d_L(y)=2^{d-1}.
\]
This example has positive limiting total measure and tests the passage from integral moments to an integral multiplier.

<a id="limits"></a>
## Scope of the obstruction

For a general center the exclusion of a monic equation in (15) is essential.
An integral Laurent center itself supplies a monic linear equation and exact integral values at units.
For the three centers in (7) the two fibers exclude every degree of such an equation.
The estimates allow a large denominator for a correction having small mean excess, and they allow cancellation among the individual conjugates in a trace.
Neither (7) nor (17) supplies an upper bound on both costs for the same representatives on shrinking records.
The uniform positive lower bound for the original total measure and the existence of arbitrarily small positive total measures remain unresolved.

## Assessment history

### Decision mean-bounds

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:46 |
| status | proved |
| reason | I accept (1) through (17) after R3150 and R3151 and their checks of the local indexing clarification following (13). The conjugate determinant estimates pay the actual finite denominator cost before taking any growing boxes. Uniformly small monic tests can be rounded in each degree. Every branch is then detected with positive lower probability on a fixed neighborhood. The two specializations exclude all admissible monic equations for the given corrections. The lower bound charges both costs on the same representatives and leaves their upper supply open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v5](#statement) | The fixed monic relation under mean bounds, eventual integrality, every branch on the unit torus, and the obstruction for trace corrections. |
| argument | [Finite costs](#places) | Heights in common fields, denominator ideals and the estimate for determinant minors. |
| argument | [Conjugate rows](#rows) | Logarithmic control outside the compact set and moving choices of conjugates. |
| argument | [Fixed factor](#factor) | The small polynomial and selection of one irreducible equation. |
| argument | [Coefficient index](#index) | Comparison with the integral relations and primitive complementary minors. |
| argument | [Branch probabilities](#branches) | The missing mass test using the finite Fourier truncation. |
| argument | [Monic equation](#monic) | The denominator and exceptional fibers. |
| argument | [Integral tests](#rounding) | Complex coefficients, escape control and rounding in descending degree. |
| argument | [Specializations](#fibers) | The finite exceptional list and the incompatible reductions at two. |
| argument | [Trace correction](#traces) | Interpolation with the actual moments and the joint cost. |
| argument | [Example](#control) | Zero error and exponential denominator norm. |
| argument | [Scope](#limits) | Integral centers and the missing joint upper bound. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The height normalization and torsion criterion. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and their powers. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite valuations and heights. |
| dependency | [Sut21d](../audits/literature/Sut21d/readme.md#edition) | Ideal norm and factorization conventions. |
| dependency | [C904 v275](Yin_C_G0904_v275.md#layers) | Valuation comparison in the denominator calculation. |
| dependency | [Sut21e](../audits/literature/Sut21e/readme.md#edition) | The degree accounting under extension. |
| dependency | [Sut21e](../audits/literature/Sut21e/readme.md#quotient) | Scope of the degree identity with ramification. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Normalization after extension. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates in a common Galois field. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#conjugates) | Conjugate determinant argument. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#relation) | The triangular tests on growing boxes. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products and factors. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization of the logarithmic integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | The order of integration for the two parts. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#index) | The index in the fixed relation. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Root counts and local separation. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#motion) | Local contour representation. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#branches) | The circle test on each regular branch. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#monic) | Removal of the denominator and continuity. |
| dependency | [C147 v193](Yin_C_G0147_v193.md#generating) | The integral difference of traces. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#concentration) | The limiting measure of the reciprocal example. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#family) | The degree and power properties of that example. |
| support | [C1021 v3](Yin_C_G1021_v3.md#statement) | The bounded conjugate criterion. |
| support | [C948 v6](Yin_C_G0948_v6.md#statement) | Comparison on the same family. |
| review | [R3150](../audits/reviews/Yin_R_G3150_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3151](../audits/reviews/Yin_R_G3151_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-mean-bounds)
