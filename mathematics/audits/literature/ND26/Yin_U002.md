---
author: Yin
---

<a id="nd26-u002"></a>
# Ramification in a single factor of a monomial specialization

I checked the statement and full argument of Theorem 3.1 in Khai-Hoan Nguyen-Dang's *Schinzel's factorization conjecture*, ND26, [Hexagon version 1](readme.md#edition), 2612.05226v1.
The inspection began at `2026-12-27T15:19` UTC and the initial findings were formed by `2026-12-27T15:33` UTC.
For that initial inspection I worked as an independent agent for Sheng Yin in a fresh context, with no role in developing the proof under examination and no prior conclusions or discussion of it supplied.
I later contributed to a separate argument for the closed-disc step, so the independence of the initial inspection covers the original source only.
I reconstructed the argument from the original before consulting local evidence for individual dependencies.
The 47-page file matches SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
The title and contents are on printed p. 1, PDF p. 1.
Section 3 occupies printed pp. 11–20, PDF pp. 11–20, with §4 beginning on the last of these pages.
I used the discussion of common roots and the outline on printed pp. 3–4, PDF pp. 3–4, for context.
I also checked the change of field and scale in §7.1 and Lemma 7.4 against the statements used there.
Other sections supply conditional inputs at the passages specified below.
I inspected no companion code, later edition or separate errata.

The argument gives the stated bound for each nontorsion orbit subject to the [source inputs and their limits](#nd26-u002-inputs).
For the zero count and logarithmic sum in (3.11), the [specialization of Berger's preparation theorem](#nd26-u002-preparation) supplies an alternative to the disputed argument in [13].
The coordinating agent has since checked the [direct division proof of (3.11)](../../../claims/Yin_C_G0940_v1.md#application) with [independent review](../../reviews/Yin_R_G2336_v1.md#finding).
It uses the series and coefficient bounds on p. 16 and applies also when the local error is zero.
I found no further gap in the passage from those inputs to the bound or in its rescaling in §7.
At good primes with contact of order one, the proof counts each derivative valuation once against the different of the root field.
Controlling the aggregate cost of the other contacts requires uniformity in the field and the parameter of (2.1).
The estimate concerns a fixed Laurent polynomial as the direction varies.

<a id="nd26-u002-statement"></a>
## Statement and conventions

In §1.1 and Theorem 3.1, printed pp. 2 and 11, PDF pp. 2 and 11, take a fixed irreducible \(F\in\mathbb Q[X_1^{\pm1},\ldots,X_s^{\pm1}]\) whose exponent differences span \(\mathbb R^s\), with \(s\ge2\).
Use a primitive integral representative \(F=\sum_{j=1}^t c_j X^{b_j}\) with distinct \(b_j\) and nonzero \(c_j\).
For \(u\in\mathbb Z^s\) primitive put
\[
 N=\|u\|_2,\qquad
 \nu(u)=\min_{0\ne v\in\mathbb Z^s,\ v\cdot u=0}\|v\|_\infty,\qquad
 D_z=\sum_{k=1}^s z_k X_k\partial_{X_k}.
\]
For every sufficiently large \(\nu(u)\) and every nonzero algebraic \(\alpha\) of infinite multiplicative order satisfying \(F(\alpha^u)=0\), the theorem asserts simplicity and
\[
 h(\alpha)\ll_F N^{-1},\qquad
 \frac{\log|\operatorname{Disc}K|}{d}\ge\log N-O_F(\log\log N),
 \qquad K=\mathbb Q(\alpha),\quad d=[K:\mathbb Q].
\]
Here \(\alpha^u=(\alpha^{u_k})_k\), and \(\nu(u)\to\infty\) implies \(N\to\infty\) since any bounded set of directions contains only finitely many integral vectors.
There is no prescribed rate for the growth of \(\nu(u)\) relative to \(N\).

The height convention in §2, printed p. 5, PDF p. 5, uses natural logarithms and absolute values extending the usual ones on \(\mathbb Q\).
For a number field \(E\) of degree \(D\), put \(n_v=[E_v:\mathbb Q_v]/D\) with the underlying rational place understood.
Then \(h(x)=\sum_v n_v\log^+|x|_v\), where \(\log^\pm y=\max(0,\pm\log y)\).
For \(x\in E^\times\) write
\[
 \delta_E=D^{-1}\log|\operatorname{Disc}E|,\qquad
 \rho_E(x)=D^{-1}\sum_{\operatorname{ord}_{\mathfrak p}x\ne0}\log\mathrm N\mathfrak p.
\]
At \(x\ne1\) the excess \(\mathcal E_E(x)\) is \(h(x-1)\) less \(D^{-1}\sum_{\operatorname{ord}_{\mathfrak p}(x-1)>0}\log\mathrm N\mathfrak p\).
For real \(y\) put \(y_+=\max(y,0)\).
The product formula applied to \((x-1)^{-1}\) gives the form used on printed p. 12, PDF p. 12,
\[
 D\mathcal E_E(x)=
 \sum_{\mathfrak p}(\operatorname{ord}_{\mathfrak p}(x-1)-1)_+\log\mathrm N\mathfrak p+
 \sum_{\tau:E\hookrightarrow\mathbb C}\log^-|\tau(x)-1|.
\]
The finite sums use prime ideals, with the discrete order taking value one on a uniformizer.

<a id="nd26-u002-simple"></a>
## The orbit and its degree

In §3.1, printed pp. 11–12, PDF pp. 11–12, set \(a_j=b_j\cdot u\), \(m=\min a_j\), \(P(T)=T^{-m}F(T^u)\), \(R=D_uF\) and \(\beta=\alpha^u\).
A collision of exponents gives a relation \(b_j-b_k\) of bounded length.
For large \(\nu(u)\) the \(a_j\) are distinct, and their range is comparable to \(N\) because the width of the full-dimensional Newton polytope has a positive minimum on the unit sphere.
Thus \(P(0)\ne0\) and at a root
\[
 R(\beta)=\alpha^{m+1}P'(\alpha).
\]

For any nonempty proper subset \(J\) of the terms, \(F_J=\sum_{j\in J}c_jX^{b_j}\) is coprime to \(F\).
Indeed if \(F\) divided \(F_J\), additivity of widths and containment of Newton polytopes would give a quotient of width zero in all directions.
A scalar times a monomial preserves the term count.
A geometric common factor would yield a rational one by taking the product of its distinct conjugates after normalizing monomial and scalar factors.
The common-zero input therefore excludes \(F_J(\beta)=0\) uniformly over the finite list of \(J\).

Choose a consecutive gap \(\Delta\gg_F N\) among the ordered \(a_j\) and let \(a_*\) begin the upper block.
Divide its sum at \(\beta\) by \(\alpha^{a_*}\).
Where \(|\alpha|_v\le1\) all resulting powers have modulus at most one.
Elsewhere the negative of the lower block gives powers of modulus at most \(|\alpha|_v^{-\Delta}\).
The coefficient bound is one at finite places and \(\sum_j|c_j|\) at infinity.
The block is nonzero, so its product formula gives \(\Delta h(\alpha)\le\log\sum_j|c_j|\).

Let \(H\) be the primitive integral minimal polynomial of \(\alpha\) with leading coefficient \(a_H\).
At every rational prime \(\ell\), multiplicativity of the Gauss norm gives \(1=\|H\|_\ell=|a_H|_\ell\prod_{\alpha'}\max(1,|\alpha'|_\ell)\) over the roots in \(\mathbb C_\ell\).
Thus the finite part of \(d h(\alpha)\) is \(\log|a_H|\), and including the archimedean part gives the logarithmic Mahler measure of \(H\).
Each coefficient is bounded by \(2^d\exp(dh(\alpha))\) by expansion in the roots.
This verifies the bounded-degree finiteness used here and gives positivity of height for nontorsion \(\alpha\) by considering its powers.
Hence \(d\to\infty\).
For a nonintegral root \(d h(\alpha)\ge\log 2\).
For an algebraic integer the [Dobrowolski bound](#nd26-u002-degree) is \(d h(\alpha)\gg(\log\log d/\log d)^3\) for large \(d\).
Together with \(d\le\deg P\ll_F N\) this gives \(d\gg_F N/(\log N)^3\) in (3.1).

The rows \(((\alpha')^{a_j})_j\) for all conjugates \(\alpha'\) span a Galois-invariant space over \(\overline{\mathbb Q}\).
A basis of rows has entries of height \(O_F(1)\) since \(|a_j|h(\alpha)\ll_F1\).
Its maximal minors give a rational projective point of bounded height because both the sizes and the number of minors are bounded.
There are finitely many such points, hence finitely many possible row spaces.
In codimension at least two one could choose from a fixed finite list a rational relation independent of \((c_j)_j\).
The corresponding polynomial has support contained in that of \(F\).
The width argument would again force any quotient by \(F\) to be a monomial times a scalar, and a translate of a bounded polytope contained in itself has zero translation.
Independence thus ensures coprimality, contradicting the same common-zero input.
Since \((a_j c_j)_j\) is independent of \((c_j)_j\), one has \(R(\beta)\ne0\).

<a id="nd26-u002-curves"></a>
## Omitting a character and locating critical points

In §3.2, printed pp. 12–13, PDF pp. 12–13, take an LLL-reduced basis \(v_1,\ldots,v_{s-1}\) of \(u^\perp\cap\mathbb Z^s\), with \(\ell_i=\|v_i\|_2\).
The primitive exterior product of the rows is dual up to sign to the primitive normal \(u\), so the covolume is \(N\).
For a reduced basis of rank \(k\), multiplying the diagonal cases of (1.7) in the local [LLL82 inspection](../LLL82/Yin_U001.md#reduction) bounds the product of lengths by \(2^{k(k-1)/4}\) times the product of Gram–Schmidt lengths.
This suffices for the use of (1.8) here.
Consequently \(\prod_i\ell_i\asymp_s N\).
The volume spanned by the normalized rows is bounded below, so all singular values on their span are bounded above and away from zero.

Complete the rows by an integral row pairing to one with \(u\).
The inverse matrix has columns \(h_i,u\) and replacing \(h_i\) by \(h_i\) plus an integral multiple of \(u\) preserves the pairings with the \(v_j\).
This gives (3.2),
\[
 h_i=c'_i u+k_i/\ell_i,\qquad |c'_i|\le1,\quad
 k_i\perp u,\quad (v_j/\ell_j)\cdot k_i=\mathbf 1_{i=j}.
\]
Thus \(u/N,k_1,\ldots,k_{s-1}\) and their dual basis have bounded norms.
For the constant \(C_*\) of (2.1) take \(B_0=10(C_*+10)\) and \(\mathcal I=\{i:\ell_i\ge(\log N)^{B_0}\}\).
This set is eventually nonempty by the product bound.
The lattice annihilated by all \(v_j\) with \(j\notin\mathcal I\) has integral basis \(u,h_i\) for \(i\in\mathcal I\).
Those rows are part of a unimodular basis, so by exterior duality the lattice has covolume at most \(\prod_{j\notin\mathcal I}\ell_j\).
Reduction gives a basis \(e_j\) of lengths \((\log N)^{O_F(1)}\), since every nonzero integral vector has length at least one.
Some \(D_{e_j}F(\beta)\ne0\) because \(R(\beta)\ne0\).

For each \(i\in\mathcal I\) retain all equations \(X^{v_j}=1\) except the \(i\)-th.
This torus has coordinates \(X=T^u S^{h_i}\) with \(S=X^{v_i}\) and \(T\) also an integral character.
Put \(A_i=D_{h_i}F\) and let \(\mathcal C_i\) consist of the points \(r\) on this torus where \(F=R=0\) and \(A_i\ne0\).
Write \(T_r,S_r\) for their torus coordinates.
Locally \(F=0\) is a graph in \(T\) with derivative \(-SR/(T A_i)\).
The series \(F(r(1+Z)^u)\) has order \(j_r\) between \(2\) and \(t-1\).
Indeed the first two coefficients vanish and the matrix \((\binom{a_j}{k})_{0\le k<t,1\le j\le t}\) is invertible by the distinct nodes and the leading coefficients \(1/k!\).
This works for negative exponents too.
Write \(L_r\) for the nonzero coefficient at order \(j_r\).
Since the transverse derivative is a unit in the local power series ring, \(S-S_r\) on the graph has the same order in \(T/T_r-1\).
In characteristic zero the graph derivative has order \(j_r-1\), giving isolation also over the completed local fields used below.

<a id="nd26-u002-heights"></a>
## Counting isolated points and bounding their fields

Section 3.3, printed pp. 13–14, PDF pp. 13–14, counts conjugates as separate points.
Write \(M_i=N/\ell_i\), \(K_r=\mathbb Q(r)\), \(D_r=[K_r:\mathbb Q]\).
The normalized rows remaining after deletion of \(v_i\) still span a volume bounded below.
Duality and reduction give a basis \(b,c\) of their integral kernel of lengths \(B,C\) with \(BC\asymp_s M_i\).
This includes the empty row set in dimension two, of covolume one.
Saturation gives coordinates \(X=x^b y^c\) with character inverses.
Clear monomials from \(F,R\) to obtain integral \(f,p\) divisible by neither variable, of bidegrees bounded by \((O_F(B),O_F(C))\) and sums of absolute coefficients \(O_F(N)\).
No two terms of \(F\) collide on the torus because they stay distinct on its line.
Full rank gives positive width for \(f\) in each variable.

Let \(D_0=\gcd(f,p)\) over \(\mathbb Q[x,y]\) and \(m_1=\deg_y f,\ m_2=\deg_y p\).
The Sylvester map over \(\mathbb Q(x)\) sends \((U,V)\) of \(y\)-degrees below \(m_2,m_1\) to \(Uf+Vp\).
Its kernel is generated by \((p/D_0,-f/D_0)\) with multiplier of degree below \(\deg_y D_0\).
Its rank is \(h_0=m_1+m_2-\deg_y D_0\), including \(m_2=0\).
A nonzero minor \(W(x)\) of order \(h_0\) has degree \(O_F(BC)\) and \(\|W\|_1\le h_0!(O_F(N))^{h_0}=\exp(O_F(C\log N))\), where \(\|\cdot\|_1\) sums the absolute coefficients.

If \(k\) points lie over \(x_0\), isolation gives \(D_0(x_0,y)\ne0\) at each of them.
The quotients cannot both vanish identically at \(x_0\), since that would give a common vertical component.
Any nonzero specialized quotient has degree at most \(h_0\) and vanishes at all \(k\) second coordinates.
Thus \(k\le h_0\).
After factoring out \(D_0(x_0,y)\), the specialized image consists of polynomials of degree below \(h_0\) vanishing at these \(k\) distinct values.
This bounds its dimension by \(h_0-k\), even if some leading coefficients vanish.
Constant row operations on the minor then give \(k\) rows divisible by \(x-x_0\).
Summing orders gives \(\#\mathcal C_i\ll_F M_i\) in (3.3).

The number \(k\) is constant on each orbit of first coordinates.
The product of their primitive minimal polynomials, one per orbit to the power \(k\), divides \(W\) integrally.
Its logarithmic Mahler measure is \(\sum_r h(x(r))\).
The remaining integral factor has nonnegative measure, so Jensen's formula bounds this sum by \(\log\|W\|_1\ll_F C\log N\).
Interchanging the variables gives \(\sum_r h(y(r))\ll_F B\log N\).
The expressions \(r_j=x(r)^{b_j'}y(r)^{c_j'}\) for entries \(b_j',c_j'\) of the basis now give \(\sum_{r,j} h(r_j)\ll_F BC\log N\).
The supports of \(A_i\) and \([Z^{j_r}]F(X(1+Z)^u)\) lie in the fixed support of \(F\).
Their respective coefficients \(c_j(b_j\cdot h_i)\) and \(c_j\binom{a_j}{j_r}\) have polynomial size in \(N\), so the total bounds for \(h(A_i(r))\) and \(h(L_r)\) are also \(O_F(BC\log N)\).

For the discriminants in (3.4), bihomogenize \(f/D_0,p/D_0\) in their actual bidegrees \(d_1,d_2\) on \(\mathbb P^1\times\mathbb P^1\).
Coprimality excludes a common affine component and the exact bidegrees exclude a component at infinity.
For nonempty \(\mathcal C_i\) their intersection \(Z\) is finite and the two equations give the twisted Koszul sequence
\[
 0\longrightarrow\mathcal O\longrightarrow
 \mathcal O(d_1)\oplus\mathcal O(d_2)\longrightarrow
 \mathcal I_Z(d_1+d_2)\longrightarrow0.
\]
Here \(H^1(\mathcal O(d_j))=H^2(\mathcal O)=0\) by the cohomology of the two projective lines and nonnegative bidegrees.
Thus \(H^1(\mathcal I_Z(d_1+d_2))=0\), giving surjectivity of restriction to \(Z\), then to each residue field since \(Z\) is finite.
Dehomogenizing gives a basis \(\lambda_1,\ldots,\lambda_{D_r}\) of \(K_r=\mathbb Q(x(r),y(r))\) selected from monomials with nonnegative exponents \(O_F(B),O_F(C)\), respectively.

Let \(\mathfrak a=\sum_j\mathcal O_{K_r}\lambda_j\).
The \(\mathbb Z\)-span has finite index in \(\mathfrak a\), so the square of the absolute embedding determinant is at least \((\mathrm N\mathfrak a)^2|\operatorname{Disc}K_r|\).
Hadamard bounds each row length by \(\sqrt{D_r}\max_j|\tau\lambda_j|\).
In the absolute projective height \(h([\lambda_j]_j)=\sum_v n_v\log\max_j|\lambda_j|_v\), the weights are those of \(K_r\).
Since \(\operatorname{ord}_{\mathfrak p}\mathfrak a=\min_j\operatorname{ord}_{\mathfrak p}\lambda_j\), the finite part of \(D_r h([\lambda_j]_j)\) equals \(-\log\mathrm N\mathfrak a\).
It follows that
\[
 \delta_{K_r}\le\log D_r+2h([\lambda_1:\cdots:\lambda_{D_r}])
 \le\log D_r+O_F(Bh(x(r))+Ch(y(r))).
\]
Since \(D_r\le\#\mathcal C_i\), summation proves (3.4), including the field term.

<a id="nd26-u002-excess"></a>
## Dependence on the asymmetric height estimate

Theorem 2.1, printed p. 6, PDF p. 6, is needed in (3.5) on printed pp. 14–15, PDF pp. 14–15.
The [separate inspection of §2](Yin_U001.md#nd26-u001) covers printed and PDF pp. 5–10, including the choice \(C_*=32^{18}\) on p. 10.
Its [conclusion](Yin_U001.md#conclusion) uses the [two-step Witt input](Yin_U001.md#witt) at the evidence depth stated there.
Here I checked the substitution into (2.1) and the resulting sum over varying fields.
For every number field \(E\) of degree \(D\), \(x\in E\setminus\{0,1\}\) and integer \(U\ge4\), the input is
\[
 \mathcal E_E(x)\ll h(x)/U+U^3\rho_E(x)
 +U^{C_*}\big((1+\log D)^{C_*}+\delta_E\big)
\]
with absolute implied constant and absolute \(C_*\ge3\).
For \(S_r=r^{v_i}\), the height costs at most \(\ell_i\sum_j h(r_j)\), while every nonunit prime occurs for some \(r_j\).
The orders at zeros and poles give \(\rho_{K_r}(r_j)\le2h(r_j)\).
Thus for fixed \(i\) the total height is \(O_F(N\log N)\) and the total radical is \(O_F(M_i\log N)\).

Use \(E=K_r,\ x=S_r\ne1,\ U=\lceil(\log N)^6\rceil\).
The three contributions after summation over \(r\) are bounded respectively by
\[
 O_F(N/(\log N)^5),\quad O_F(M_i(\log N)^{19}),\quad
 O_F\big(M_i((\log N)^{7C_*}+(\log N)^{6C_*+1})\big).
\]
There are at most \(s-1\) indices and \(M_i\le N/(\log N)^{B_0}\).
Comparing with (3.1) yields exactly the saving needed,
\[
 \sum_{i\in\mathcal I}\left(M_i\log N+
 \sum_{r\in\mathcal C_i,\ S_r\ne1}\mathcal E_{K_r}(S_r)\right)=o(d).
\]
The case \(S_r=1\) uses the leading coefficient \(L_r\) separately at both kinds of places.

<a id="nd26-u002-local"></a>
## Local coefficients of bounded order

Section 3.4, printed p. 15, PDF p. 15, fixes one embedding into \(\mathbb C_\ell\) for each rational prime \(\ell\), takes \(v(z)=-\log|z|_\ell\) with \(v(\ell)=\log\ell\), and takes \(v(z)=-\log|z|\) at infinity.
Write \(v^+=\max(v,0)\), with \(v(0)=+\infty\).
Count every conjugate of \(\alpha\) once at each rational place.
A prime \(\mathfrak p\mid\ell\) of index \(e\) and residue degree \(f\) occurs for \(ef\) embeddings and \(v(z)=(\operatorname{ord}_{\mathfrak p}z)\log\ell/e\).
Thus the positive order at \(\mathfrak p\) receives weight \(\log\mathrm N\mathfrak p\) after summing embeddings.

Set \(q=\gcd_j(a_j-a_1)>0\).
For a square full-rank submatrix \(W\) of the rows \(b_j-b_1\), \(q\) divides each entry of \(Wu\), hence of \((\det W)u\).
Primitivity gives \(q\mid\det W\) and \(q\ll_F1\).
The quantity \(E=E_v(\alpha)\) of (3.6) sums \(|v(\beta_j)|\), all \(v^+(F_J(\beta))\) for nonempty proper \(J\), and \(v^+(D_{e_j}F(\beta))\) for the nonzero evaluations.
It also includes \(v(t!q)\) at finite places and \(1+\log(1+\max_j\|e_j\|_2)\) at infinity.
The coordinates have bounded height and the derivative coefficients have logarithmic size \(O_F(\log\log N)\).
The sums of \(v^+\) and \(|v|\) over all places and embeddings on a nonzero element of \(K\) are respectively \(d h\) and \(2d h\) of that element.
The finite extra terms sum to \(d\log(t!q)\), so (3.7) gives \(\sum_{\alpha,v}E_v(\alpha)\ll_F d\log\log N\).

At a finite place the integers \((a_j-a_1)/q\) occupy at least two residue classes modulo \(\ell\), since their gcd is one and they include zero.
The products of the corresponding linear factors in different classes have unit resultants.
The Chinese remainder theorem followed by reduction modulo their monic product gives an integral \(\ell\)-adic polynomial of degree below \(t\) selecting a single class.
Applied to \((D_u-a_1)/q\) on \(F\) at \(\beta\), it yields a nonzero proper subsum.
Its valuation is at most \(E\), so some \(D_u^k F(\beta)\), \(1\le k<t\), has valuation at most \(E+(t-1)v(q)\).
The order-zero term vanishes.
The operator \((1+Z)\partial_Z\) expresses these derivatives at zero by integral combinations of Taylor coefficients.
Hence (3.8) gives one coefficient of \(F(\beta(1+Z)^u)\) of positive order below \(t\) with valuation at most \(O_F(E)\).

At infinity interpolate the two indicator values on the sorted nodes \(a_j/N\) separated into blocks by \(\Delta/N\).
Divided differences of positive order within either constant block vanish, and every mixed difference divides by an outer separation bounded below.
The nodes are bounded and \(t\) is fixed, so the interpolating coefficients are bounded.
Applying this polynomial to \(D_u/N\) produces a subsum of modulus at least \(e^{-E}\).
Dividing derivatives by the bounded factorials gives (3.9), a coefficient of \(F(\beta\exp(zu/N))\) of positive order below \(t\) of modulus at least \(e^{-O_F(E)}\).

<a id="nd26-u002-finite"></a>
## From a small derivative to a critical value at a finite place

In §3.5, printed pp. 16–17, PDF pp. 16–17, it suffices by (3.7) to handle \(v(R(\beta))>E\).
For some \(i\in\mathcal I\) one has \(v(A_i(\beta))\le E\), since the integral expansions of the \(e_j\) in \(u,h_i\) would otherwise contradict (3.6).
Choose \(\lambda\) reciprocal to a monomial \(\beta^{b_j}\) of largest modulus and put
\[
 f(Z,Y)=\lambda F(\beta(1+Z)^u(1+Y)^{h_i}),\qquad a=f_Y(0,0)=\lambda A_i(\beta).
\]
The series is integral by the binomial expansions, \(|v(\lambda)|\ll_F E\), and \(0\le v(a)\ll_F E\).
The equation \(f(a^2w,ay)/a^2=0\) has linear \(y\)-coefficient one.
The constant vanishes and all other terms acquire nonnegative powers of \(a\).
Recursion therefore gives an integral \(y(w)\) with \(y(0)=0\), convergent for \(|w|_\ell<1\).
Writing \(\phi=ay\), the series \(f_Y(a^2w,\phi(w))/a\) is a unit on this disc and \(\phi'(0)=-a\lambda R(\beta)\ne0\).

By (3.8) some coefficient of \(f(a^2w,0)\) below order \(t\) has valuation at most \(O_F(E)\).
Subtracting \(f(a^2w,\phi(w))=0\) factors out \(\phi\) with integral quotient.
Hence some coefficient of \(\phi\) of positive order below \(t\) satisfies the same upper bound.
Differentiation costs at most \(v(t!)\), giving a coefficient of \(\phi'\) of order at most \(t-2\) of valuation at most \(CE\).

Take \(b=\Lambda E+\eta\) with \(\eta>0\), \(e^{-b}\) in the value group and \(\Lambda>C\).
The negative log Gauss norm \(\mu_b\) of \(\phi'\) on that closed disc is at most \(CE+(t-2)b\).
Terms of degree at least \(t-1\) have weight at least \((t-1)b\), strictly higher.
The [local calculation using preparation](#nd26-u002-preparation) gives the zero bound and the Poisson–Jensen identity required here.
There are at most \(t-2\) zeros there and
\[
 v(\phi'(0))-\mu_b=\sum_{\phi'(w)=0,\ v(w)\ge b}(v(w)-b)
\]
with multiplicity.
These closed discs are inside the domain of convergence and can exhaust \(v(w)>\Lambda E\) as \(\eta\downarrow0\).
Their union still has at most \(t-2\) zeros.
Using the value of \(\phi'(0)\) gives (3.11),
\[
 v(R(\beta))\le O_F(E)+\sum_{\phi'(w)=0,\ v(w)>\Lambda E}v(w).
\]
When \(E=0\) the norm error tends to zero and the argument uses only radii strictly below one.

At each counted zero \(w\) put \(T_r=\alpha(1+a^2w)\), \(S_r=1+\phi(w)\) and \(r=T_r^u S_r^{h_i}\).
Differentiating \(f(a^2w,\phi(w))=0\) gives \(f_Z=0\) there.
Since \((1+a^2 w)f_Z=\lambda R(r)\) and \(S_r f_Y=\lambda A_i(r)\ne0\), this assigns \(\alpha\) to \(r\in\mathcal C_i\) at \(\ell\).
Isolation in the algebraic intersection over \(\mathbb Q\) makes these points algebraic.
For fixed choices at \(\alpha,i\), \(T_r\) determines \(w\), and the multiplicity in \(\phi'\) is \(j_r-1\) since \(T\) is affine in \(w\) with nonzero slope.
Both \(v(T_r/\alpha-1)\) and \(v(S_r-1)\) are at least \(v(w)\).
If \(S_r\ne1\), expand \(\lambda F\) from \(r\) using the increment \(1/S_r-1\) in the character direction.
All coefficients are integral because both coordinate ratios from the starting point are units.
The linear coefficient \(\lambda A_i(r)=S_r f_Y(a^2w,\phi(w))\) has valuation \(v(a)\), and \(v(1/S_r-1)=v(S_r-1)\) since \(S_r\) is a unit.
Choosing \(\Lambda\) greater than the constant in \(v(a)\ll_F E\) gives strict dominance since \(v(w)>\Lambda E\), also when \(E=0\).
The resulting valuation is (3.12),
\[
 v(F(T_r^u))=v(A_i(r))+v(S_r-1).
\]
Thus \(P(T_r)\ne0\) in this case.
For \(S_r=1\), \(T_r\) is a root of \(P\) of order \(j_r\), excluded from \(H\) by simplicity.

<a id="nd26-u002-tame"></a>
## Tame ramification and the remaining contacts

On printed pp. 17–18, PDF pp. 17–18, a good prime \(\mathfrak p\mid\ell\) of \(K_r\) has \(\ell>t\), is unramified over \(\mathbb Q\), and makes all \(c_j,r_j,A_i(r),L_r\) units.
For each \(i\) the sum over its points of \(D_r^{-1}\sum_{\mathfrak p\ {\rm bad}}\log\mathrm N\mathfrak p\) is \(O_F(M_i\log N)\).
Indeed ramified primes cost at most \(\delta_{K_r}\) by the [different exponent bound](#nd26-u002-different), primes dividing \(t!\prod_j c_j\) cost \(O_F(1)\) per point, and the remaining exclusions cost at most twice the corresponding heights in (3.4).

Suppose an assignment has a good prime with \(\operatorname{ord}_{\mathfrak p}(S_r-1)=1\).
In the unramified completion \(L=(K_r)_{\mathfrak p}\), \(T_r\) is a unit since it is a character of \(r\).
By (3.12), \(P(T_r(1+Z))\) has constant term of order one.
Its leading coefficient is a unit by distinctness of the exponents and the condition on \(c_j\).
Its reduction has order exactly \(j_r\) at zero since \(S_r\equiv1\), the cleared monomial is a unit there and \(L_r\) is a unit.
After monic normalization, Hensel lifting separates \(Z^{j_r}\) from a factor with unit constant term.
The first lift is Eisenstein because all lower coefficients reduce to zero and its constant term has order one.
It contains \(\alpha/T_r-1\), so \(L(\alpha)/L\) is totally ramified of degree \(j_r\).
The compositum \(L(\alpha)\) is unramified over \(\mathbb Q_\ell(\alpha)\) by [base change](#nd26-u002-base-change) of \(L/\mathbb Q_\ell\).
Multiplicativity of the indices in both towers gives \(e(\mathbb Q_\ell(\alpha)/\mathbb Q_\ell)=j_r\).

At this root of valuation \((\log\ell)/j_r\) the leading term of the Eisenstein derivative has valuation \((j_r-1)(\log\ell)/j_r\) since \(\ell>j_r\).
Every other nonzero term has valuation at least \(\log\ell\).
The complementary factor, \(T_r\), \(\alpha\) and the normalizing coefficient are units, giving the same valuation for \(R(\beta)\).
Count such a pair \((\alpha,\ell)\) once even if it admits several good assignments.
Above a prime \(\mathfrak P\) of \(K\) of index \(e=j_r\) and residue degree \(f\) this costs at most
\[
 ef\,\frac{e-1}{e}\log\ell=(e-1)\log\mathrm N\mathfrak P,
\]
the tame different contribution.
The example and Figure 1 on printed pp. 11–12, PDF pp. 11–12, agree with this calculation.
For \(T^4+T+1\), translation by \(-4/3\) gives the coefficients \(229/81,-229/27,32/3\) in orders zero through two, and \(S_r-1=-229/256\).
The reduction at 229 has order two at the translated origin, giving the quadratic lift.

For the remaining pairs, group by \(i,r,\ell\).
Each assigned root contributes at most \(t\) times \(v(\alpha/T_r-1)=v(T_r/\alpha-1)>0\) to the zero sum in (3.11).
Set \(m'=j_r\) if \(S_r=1\) and \(m'=0\) otherwise.
Removing \(Z^{m'}\) from \(P(T_r(1+Z))\) leaves nonzero constant term and preserves its unit-disc Gauss norm.
Translation by one preserves that norm in both directions.
By factoring the polynomial and multiplying Gauss norms, the sum of the positive root valuations after removal bounds the sum over distinct assigned roots by
\[
 v\big([Z^{m'}]P(T_r(1+Z))\big)-
 \min_j\{v(c_j)+(a_j-m)v(T_r)\}.
\]
Thus the cost is paid once per group.
Here \(v(S_r)=0\), so \(v(r_j)=u_jv(T_r)\) and \(N|v(T_r)|\le\sum_j|v(r_j)|\).
The monomial factors in the coefficient and in the minimum therefore cost \(O_F(\sum_j|v(r_j)|)\).
By (3.12) the remaining upper bound is \(v^+(A_i(r))+v(S_r-1)\) if \(S_r\ne1\), and \(v^+(L_r)\) otherwise.

For \(S_r\ne1\) every remaining positive order \(k=\operatorname{ord}_{\mathfrak p}(S_r-1)\) satisfies \(k\le2(k-1)_++\mathbf 1_{\mathfrak p\ {\rm bad}}\), because good simple contacts were removed.
Summing the valuations for a fixed prime over a subset of the conjugates costs at most \(k\log\mathrm N\mathfrak p\).
The \(D_r\) conjugates of the point in (3.5) supply \(D_r\) copies of the normalized excess, exactly accounting for the lack of a degree denominator in this last bound.
The same reasoning applies to the bad-prime sum and the heights.
Hence the remaining grouped costs are \(o(d)\) by (3.4)–(3.5).
Including the errors in (3.7) and the tame contribution proves (3.10),
\[
 \sum_{\alpha,v\ {\rm finite}}v^+(R(\beta))
 \le\log|\operatorname{Disc}K|+O_F(d\log\log N).
\]

<a id="nd26-u002-infinity"></a>
## The complex local inequality

For §3.6, printed pp. 18–19, PDF pp. 18–19, put \(E=E_\infty(\alpha)\ge1\).
If \(|R(\beta)/N|\ge e^{-C_0 E}\), the cost in (3.13) is already at most \(C_0E\).
Otherwise some \(i\in\mathcal I\) has \(|D_{k_i}F(\beta)|\ge e^{-C_0 E}\) for sufficiently large \(C_0\).
Indeed some nonzero \(D_{e_j}F(\beta)\) has modulus at least \(e^{-E}\).
Its expansion in the directions \(u/N,k_i\) for \(i\in\mathcal I\) has coefficients \(O_F(\|e_j\|_2)\ll_F e^E\) by (3.2), which proves the assertion by the triangle inequality.

Use \(f(z,w)=F(\beta\exp(zu/N+wk_i))\) with componentwise exponential.
All frequencies are bounded and \(E\) bounds the absolute logs of the coordinate moduli.
Thus \(M=e^{O_F(E)}\) bounds \(f\) and its first two derivatives on the unit bidisc, with \(M\ge1\).
Put \(m_0=|f_w(0,0)|\) and \(r_0=m_0/(8M)\).
For \(|z|\le r_0^2\), the map \(w\mapsto w-f(z,w)/f_w(0,0)\) has derivative bounded by \(2Mr_0/m_0=1/4\) on \(|w|\le r_0\) and sends zero within \(r_0/8\) of zero.
The holomorphic fixed point \(\phi\) has \(\phi(0)=0\), \(|f_w(z,\phi(z))|\ge m_0/2\) and \(|\phi'|\le2M/m_0\).
On \(|z|<e^{-C_1E}\) this gives \(|\phi(z)|\le e^{C_1E}|z|\) for suitable \(C_1\).

The identity \(f(z,0)=-\phi(z)\int_0^1 f_w(z,s\phi(z))\,ds\) and Cauchy's estimates bound the first \(t\) coefficients of the integral by \(e^{O_F(E)}\).
By (3.9) some coefficient \(\gamma_j=[z^j]\phi'\), \(j\le t-2\), has modulus at least \(e^{-C_2E}\).
For \(L\ge C_3E\) put \(\varrho=e^{-L}\) and \(D=\max_{j\le t-2}|\gamma_j|\varrho^j\).
The tail of \(\phi'(\varrho Z)\) for \(|Z|\le2\) is \(O_F(e^{O_F(E)}\varrho^{t-1})\) by Cauchy's estimates on a circle inside the graph domain.
Dividing by \(D\ge e^{-C_2E}\varrho^{t-2}\) gives error \(O_F(e^{O_F(E)}\varrho)\).

The normalized truncations belong to the compact family of polynomials of degree at most \(t-2\) whose maximum coefficient modulus is one.
On this family the maximum over radii \(a\in[1,2]\) of the minimum modulus on \(|Z|=a\) is continuous and strictly positive, since a nonzero polynomial has finitely many roots.
Thus some such circle for each truncation gives a uniform lower bound \(\eta_t>0\).
With \(C_3\) sufficiently large the error is below \(\eta_t/2\).
Rouché gives at most \(t-2\) zeros of \(\phi'\) in the disc of radius \(a\varrho\), and the boundary modulus is at least \(\eta_tD/2\).
Jensen and \(\phi'(0)=-R(\beta)/(N f_w(0,0))\ne0\) now give (3.14),
\[
 \log^-|R(\beta)/N|\le C_4(E+L)+
 \sum_{\phi'(z)=0,\ |z|<e^{-L}}\log(e^{-L}/|z|).
\]
Changing the radius in the sum costs at most \((t-2)\log2\), including zeros in the intervening annulus.

At each counted zero \(f_z=0\) and \(f_w\ne0\).
Since \(k_i=\ell_i(h_i-c'_iu)\), the point \(r=\beta\exp(zu/N+wk_i)\), with \(w=\phi(z)\), has \(R(r)=0\) and \(A_i(r)=f_w(z,w)/\ell_i\ne0\).
Its coordinates in (3.15) are
\[
 T_r=\alpha\exp(z/N-c'_i\ell_i w),\qquad S_r=\exp(\ell_i w).
\]

<a id="nd26-u002-discs"></a>
## Counting at one radius and summing at another

On printed pp. 19–20, PDF pp. 19–20, first use \(L_0=(C_3+C_1+1)E+10\log\log N\).
The terms outside the zero sum cost \(O_F(d\log\log N)\) by (3.7).
Each root for which the sum is nonempty supplies a point \(r\) with \(|z|,|w|\le(\log N)^{-10}\).
For fixed \(i,r\) the possible \(w\)'s differ by multiples of \(2\pi\mathrm i/\ell_i\), giving \(O(1+\ell_i(\log N)^{-10})\) choices.
For fixed \(i,r,w\) any such \(z\) is a zero of
\[
 q_0(z)=F(r\exp(-zu/N-wk_i)).
\]
Its coefficients are nonzero and the frequencies \(-a_j/N\) are distinct, so the first \(t\) derivatives starting at order zero cannot all vanish at zero.
Normalize their maximum modulus to one.
The equation \(\prod_j(\partial_z+a_j/N)q_0=0\) gives a first-order system of bounded matrix norm, hence a uniform bound on \(|z|\le4\) by the matrix exponential.
This estimate needs no minimum separation of the frequencies.
Cauchy's inequality gives a point in the closed unit disc where the function has modulus at least \(1/(t-1)!\).
Jensen with radius three there counts \(O_F(1)\) zeros in the unit disc since each contributes at least \(\log(3/2)\).

The triple \(r,w,z\) for the chosen \(i\) determines \(\alpha^u\) and thus \(\alpha\) by primitivity.
The set \(\mathcal B\) of roots with nonempty sum therefore satisfies
\[
 |\mathcal B|\ll_F\sum_{i\in\mathcal I} M_i(1+\ell_i(\log N)^{-10})
 \ll_F N(\log N)^{-10},\qquad |\mathcal B|\log N=o(d).
\]
For these roots apply (3.14) again with \(L=C_5(E+\log N)\).
By (3.7) and (3.1), the sum of the additive terms is \(O_F(d\log\log N+|\mathcal B|\log N)=O_F(d\log\log N)\).

At a zero for this second radius, (3.15), \(\ell_i\ll_F N\) and the graph bound give
\[
 |S_r-1|+|T_r/\alpha-1|\ll_F N e^{O_F(E)}|z|\le e^{-L/2}
\]
for large fixed \(C_5\).
For \(S_r\ne1\) set \(\xi=\ell_i w\), which also satisfies \(|\xi|\le e^{-L/2}\).
The coordinates of \(r\) and their inverses are bounded by \(e^{O_F(E)}\).
Using \(\|h_i\|_2\ll_F N\) gives
\[
 F(T_r^u)=F(r\exp(-\xi h_i))=-\xi A_i(r)+O_F(N^2e^{O_F(E)}|\xi|^2).
\]
Here \(|A_i(r)|\gg_F e^{-C_0E}/N\), so the ratio of error to main term is \(O_F(N^3e^{O_F(E)}|\xi|)\), at most \(1/4\) by choice of \(C_5\).
Since \(S_r=\exp(\xi)\), this proves (3.16), \(|F(T_r^u)|\ge\frac12|A_i(r)||S_r-1|\).
If \(S_r=1\), simplicity already excludes \(T_r=\alpha\).
Since \(T_r/\alpha\) is close to one, \(0<|\alpha/T_r-1|\ll_F N e^{O_F(E)}|z|\) and \(|\alpha/T_r-1|<N^{-3}\).
Taking \(C_5\) large enough for \(N^3e^{O_F(E)}\le e^L\), including the implied constant, gives
\[
 \log(e^{-L}/|z|)\le\log\big(N^{-2}/|\alpha/T_r-1|\big).
\]

Group by \(i,r\), where a fixed \(\alpha\) occurs at most \(t\) times by the local zero count.
Distinct \(\alpha\)'s give distinct zeros \(\alpha/T_r-1\) of \(F(T_r^u(1+Z)^u)\).
For \(S_r=1\) divide by \(Z^{j_r}\) to obtain the value \(L_r\) at zero.
Apply Jensen on \(|Z|=N^{-2}\), inside the domain even for Laurent powers.
Because \(N|Z|=N^{-1}\), \(N|S_r-1|=o(1)\) and \(T_r^u=r S_r^{-h_i}\), the two perturbations change the monomial moduli by bounded factors.
Division costs at most \(2t\log N\) in the logarithm.
The log boundary supremum is bounded above by \(O_F(\log N+\sum_j|\log|r_j||)\).
The negative log at the center is bounded by \(\log^-|L_r|\) for \(S_r=1\), and by \(\log 2+\log^-|A_i(r)|+\log^-|S_r-1|\) otherwise.
Over all groups (3.4) bounds the coordinate and coefficient terms by summing heights over conjugates.
The infinite-place part of (3.5) covers the proximity term, so the total grouped cost is \(o(d)\).

This proves (3.13), \(\sum_\alpha\log^-|R(\beta)/N|\ll_F d\log\log N\).
The product formula in \(K\) on printed p. 20, PDF p. 20, gives
\[
 d\log N-O_F(d\log\log N)
 \le\sum_\alpha\log|R(\alpha^u)|
 =\sum_{\alpha,v\ {\rm finite}}v(R(\alpha^u))
 \le\sum_{\alpha,v\ {\rm finite}}v^+(R(\alpha^u)).
\]
Equation (3.10) gives the desired bound after dividing by \(d\).
All sums here concern just the conjugates of the chosen root.

<a id="nd26-u002-scaling"></a>
## The change of field and scale in (7.1)

In §7.1, printed p. 38, PDF p. 38, \(K\) now denotes a fixed number field and \(F\) a fixed irreducible Laurent polynomial over \(K\) of full affine rank \(n\ge2\).
For a column \(a\in\mathbb Z^n\) write \(F_a(T)=F(T^a)\), \(a=ga_*\) with \(g>0\) the gcd and \(a_*\) primitive, and \(N_*=\|a_*\|_\infty\).
Assume \(\nu(a)=\nu(a_*)\to\infty\).
Use \(R_0\) for the primitive integral representative of the squarefree part of \(\prod_{\tau:K\hookrightarrow\mathbb C}\tau F\), called \(R\) here in ND26.
After normalizing Laurent units, the distinct geometric factors of \(F\) form a single orbit over \(K\), by irreducibility and separability.
Extending the embeddings of \(K\) gives one orbit over \(\mathbb Q\) for the distinct factors in the product.
Thus \(R_0\) is irreducible over \(\mathbb Q\), is divisible by \(F\) over \(K\), and has full rank by additivity of widths.

For a nontorsion root \(\alpha\) of \(F_a\), the nonzero nontorsion \(\alpha^g\) is a root of \((R_0)_{a_*}\).
Theorem 3.1 applies to the fixed \(R_0\) in direction \(a_*\).
Simplicity descends to \(F_{a_*}\) at \(\alpha^g\) and pulls back to \(F_a\) since \(g\alpha^{g-1}\ne0\).
The inequalities \(N_*\le\|a_*\|_2\le\sqrt n N_*\) and \(h(\alpha^g)=g h(\alpha)\) give
\[
 h(\alpha)\ll_{K,F}(gN_*)^{-1},\qquad
 \log\operatorname{rd}(\mathbb Q(\alpha^g))\ge\log N_*-O_{K,F}(\log\log N_*),
\]
where \(\operatorname{rd}(E)=|\operatorname{Disc}E|^{1/[E:\mathbb Q]}\).

Let \(H\in K[T]\) be the irreducible polynomial of \(\alpha\), \(L=K(\alpha)\), \(d=[L:K]=\deg H\).
The discriminant in §4, printed pp. 21–22, PDF pp. 21–22, is
\[
 D_K(H)=\sum_{v\nmid\infty}\frac{[K_v:\mathbb Q_v]}{[K:\mathbb Q]}
 \log\frac{\|H\|_v^{2d-2}}{|\operatorname{disc} H|_v},
\]
with coefficient Gauss norm and the polynomial discriminant.
Scaling \(H\) cancels since the discriminant has degree \(2d-2\) in the coefficients.
The input (4.4) applies to an irreducible \(H\) with \(H(0)\ne0\), including the nonmonic case.
In (4.4) the ideal \(\mathfrak d_{L/K}\) is the relative discriminant of the field extension \(L/K\).
The tower formula and \(\mathbb Q(\alpha^g)\subseteq L\) give
\[
 \begin{aligned}
 D_K(H)&\ge\frac{\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}}{[K:\mathbb Q]}
 =d\big(\log\operatorname{rd}(L)-\log\operatorname{rd}(K)\big)\\
 &\ge d\log N_*-O_{K,F}(d\log\log N_*).
 \end{aligned}
\]
Indeed the intervening relative discriminant has integral norm at least one, and the base-field term is \(O_K(d)\).
This explains the factor \(d\) even if \(\mathbb Q(\alpha^g)\) is a proper subfield of \(L\).
For \(g\le(\log N_*)^4\), \(N=\|a\|_\infty=gN_*\) has \(\log N-\log N_*\le4\log\log N_*\), so the error absorbs this change.
For unrestricted \(g\), (7.1) supplies the lower bound in \(N_*\) only.

<a id="nd26-u002-use"></a>
## The use in Lemma 7.4

The relevant statements are Theorems 4.1 and 6.1 and Lemma 7.2 on printed pp. 21, 37 and 40, PDF pp. 21, 37 and 40.
Lemma 7.4 on printed pp. 41–42, PDF pp. 41–42, writes \(a=Vw\) for a basis matrix of a saturated rank-\(s\) sublattice, \(s\ge2\), with \(\|V\|_\infty\le N_*^{o(1)}\) and \(\nu(w)\ge N_*^\rho\) for fixed \(\rho>0\).
For an integral \(n\times s\) matrix \(V\), write \(F_V(Y)=F(Y^V)\) with \((Y^V)_j=\prod_k Y_k^{V_{jk}}\) and put \(\nu(V)=\min_{0\ne v\in\mathbb Z^n,\ v^t V=0}\|v\|_\infty\), taking the empty minimum as \(+\infty\).
Here \(G=(F_V)^\circ\) is assumed to have \(G(Y^U)\) irreducible over \(K\) in the Laurent ring for every nonsingular integral \(s\times s\) matrix \(U\) with \(w\in U\mathbb Z^s\).
The superscript removes all geometric factors \(Y^v-\zeta\) with multiplicity for primitive characters \(v\) and roots of unity \(\zeta\), as in §1.1, printed p. 2, PDF p. 2.
The arithmetic estimate above continues to use the original fixed \(F\).

For small \(g\) as above, \(N=N_*^{1+o(1)}\).
The size of \(V\) and a rational left inverse from a nonzero minor give \(\|w\|_\infty=N^{1+o(1)}\).
Also \(\nu(w)\ge N_*^\rho\ge N^{\rho/2}\) eventually.
Lemma 7.2 supplies full rank of \(G\) since \(\nu(V)\ge\nu(a)\), and coordinate widths bound its exponent differences by \(N^{o(1)}\).
With \(\rho/2\) in Theorem 6.1 its parameters are \(\rho'=\min(\rho/4,1/(8s))\), \(0<\gamma<\rho'/(100(C_s+1))\) for the constant \(C_s\) there, and \(\delta=\gamma/(4s)\).
The output \(w=r+Bc\) has \(\|r\|_\infty\le BN^{-2\delta}\), \(B\sim\|w\|_\infty/\|c\|_\infty\), \(1\le\|c\|_\infty\le N^\gamma\) with integral \(r,c\) and positive integral \(B\).
Take \(J=F(x^{Vr}y^{Vc})\) and take \(J_0\) to be the primitive part in \(y\) of \(G(x^r y^c)\) over \(K[x^{\pm1}]\).
After monomial shifts both are polynomials divisible by neither variable.
Since \(J_0\) divides \(J\) in the Laurent ring and is coprime to \(xy\), it divides \(J\) in \(K[x,y]\).
A nonzero nontorsion root \(\eta\) of the removed content would make \(F(\eta^{Vr}y^{Vc})\) identically zero in \(y\).
At \(y=\eta^B\), each class of terms of \(F\) of fixed \(Vc\)-weight would then vanish at \(\eta^a\).
There are at least two classes by \(Vc\ne0\) and full rank.
These are fixed proper subsums among finitely many possibilities, excluded by the common-zero input over \(K\).
The removed torsion factors specialize to units or torsion factors since no factor can vanish identically when the exponents of \(F_a\) are distinct.
Thus \(J_0(T,T^B)^\circ=F_a^\circ\) up to units.

Set \(n_0=\deg_y J_0,\ L_x=\max(1,\deg_x J)\) and \(N_0=n_0 B\).
Then \(L_x\le BN^{-\delta}=o(N)\) since \(\|Vr\|_\infty\ll N^{o(1)}BN^{-2\delta}\), \(B\le N^{1+o(1)}\) and \(B\ge N^{1-\gamma+o(1)}\).
Distinctness on the line gives \(B\deg_y J\le\operatorname{width}(F_a)+L_x\) by using two extreme \(y\)-terms.
Conversely Lemma 7.2 gives \(\operatorname{width}(F_a^\circ)\gg_F N\), bounded above by \(N_0+L_x\).
Hence \(1\le n_0\le\deg_y J\) eventually and \(N_0\asymp_F N\).
For \(A_v(J)\) the sum of absolute coefficients at infinity and their maximum elsewhere, \(h_1(J)=\sum_v n_v\log A_v(J)\) is bounded since the terms of \(F\) remain distinct.

A splitting of \(F_a^\circ\) gives an irreducible \(H\mid J_0(T,T^B)\) with \(H(0)\ne0\), \(1\le d\le(N_0+L_x)/2\) and a nontorsion root.
Characteristic zero gives squarefreeness.
Since \(\log N_0=\log N+O_F(1)\), (7.1) yields \(D_K(H)\ge(1-o(1))d\log N_0\).
For \(\sigma=\delta/2\), \(L_x\le BN_0^{-\sigma}\) and \(\lfloor N_0^{\sigma/1000}\rfloor\le N^\delta\).
For every \(1\le q\le\lfloor N_0^{\sigma/1000}\rfloor\) take \(a_q=B\bmod q\) in \([0,q-1]\).
For \(r_q=r+a_qc\), (6.2) gives irreducibility of \(G(x^{r_q}z^{qc})\) in \(K(x)[z^{\pm1}]\).
This implies irreducibility of \(J_0(x,x^{a_q}z^q)\) there because content and monomials become units.
Each coefficient of \(y^j\) in \(J_0\) acquires the unit \(x^{a_qj}\) at the distinct power \(z^{qj}\), preserving primitivity over \(K[x^{\pm1}]\).
Gauss's lemma thus gives the Laurent irreducibility required in (4.2).
These are the hypotheses for (4.3) at scale \(N_0\).
Its conclusion \(d\sim N_0\) contradicts the half-degree bound since \(L_x=o(N_0)\).

For arbitrary \(g\), saturation gives \(w_*=w/g\in\mathbb Z^s\).
For every \(t\mid g\) with \(1\le t\le(\log N_*)^4\), the direction \(ta_*\) has the same primitive part and \(\nu(tw_*)=\nu(w)\).
Every lattice containing \(tw_*\) contains \(w\).
The small-divisor argument applies uniformly, since a sequence of failing divisors would itself meet its hypotheses.
Power substitution preserves the removal of torsion, so for \(f=F_{a_*}^\circ\) normalized with \(f(0)\ne0\) this gives irreducibility of all these \(f(T^t)\).

For a root \(\alpha\) of this \(f\), one now uses \(h(\alpha)\ll_{K,F}1/N_*\) and \([K(\alpha):\mathbb Q]\ll_{K,F}N_*\) from the primitive direction and the width bound.
By the degree tower, irreducibility of \(f(T^g)\) is equivalent to that of \(T^g-\alpha\) over \(K(\alpha)\).
The exceptional case \(4\mid g,\ \alpha=-4z^4\) there would give the two quadratic factors \(T^2\pm2zT+2z^2\) at \(t=4\).
The other obstruction in the [binomial criterion](Yin_U005.md#nd26-u005-capelli) gives a prime \(\ell\mid g\) and \(\beta\in K(\alpha)\) with \(\beta^\ell=\alpha\).
Then \(\beta\) is nontorsion, \(D=[\mathbb Q(\beta):\mathbb Q]\ll_{K,F}N_*\) and \(D h(\beta)\ll_{K,F}1/\ell\).
For bounded degree the finiteness argument gives a uniform positive lower bound on \(D h(\beta)\), and a nonintegral \(\beta\) gives at least \(\log 2\).
In the remaining case Dobrowolski gives \(D h(\beta)\gg_{K,F}(\log N_*)^{-3}\) using the degree upper bound.
These alternatives force \(\ell\ll_{K,F}(\log N_*)^3\).
Thus the offending divisor lies in the range already treated for all sufficiently large \(N_*\).
This second use needs no discriminant lower bound growing with an unrestricted \(g\).

<a id="nd26-u002-inputs"></a>
## Source inputs and limits of inspection

I checked the hypotheses and substitutions in ND26 directly and distinguish below the sources I read from evidence recorded by other agents.
The ordinary algebraic, analytic and cohomological facts outside the specific checks below have not received a separate primary-source review here.
The reference numbers below are internal to ND26.
Entries [2], [4], [13] and [16] are on printed p. 45, PDF p. 45, entries [31], [33] and [48] on printed p. 46, PDF p. 46, and [52] on printed p. 47, PDF p. 47.

<a id="nd26-u002-common-zeros"></a>
### Common zeros

The applications on printed pp. 11–12, 38 and 41, PDF pp. 11–12, 38 and 41, require that a fixed system of integral equations defining a locus of codimension at least two in the torus can contain \(\eta^u\) for nontorsion \(\eta\) only for bounded \(\nu(u)\).
Over \(K\), take the finite union of the conjugates of the common zero locus of the two coprime polynomials.
The normalized orbit argument gives geometric coprimality, so the union still has codimension at least two if nonempty.
It is defined over \(\mathbb Q\) and admits integral equations by clearing denominators and Laurent units.
For nonprimitive directions \(\eta^g\) remains nontorsion.
After the initial review the coordinating agent checked [AAS25, Theorem 1.2](../AAS25/Yin_U001.md#aas25-u001) in the cited version.
The [number-field reduction](../AAS25/Yin_U001.md#number-field) verifies this input without requiring primitivity.
The local [Sch00 source note](../Sch00/readme.md) does not inspect the Zannier appendix cited as [48].
The comparison with [4] on printed p. 12, PDF p. 12, is unnecessary for the row-space argument.

<a id="nd26-u002-local-sources"></a>
## Supplementary evidence for the degree and finite-place estimates

On 27 December 2026 UTC I read the original passages of Dob79, Che09b, Ber21b and Con26g identified below and checked the cited official HTML passages of The26b.
The retained PDFs of the four works match the copies I inspected.
The [degree bound](#nd26-u002-degree) applies in §§3.1 and 7.4.
For §3.5 the three issues are the [zeros of the derivative](#nd26-u002-preparation), the [different of the root field](#nd26-u002-different) and the [change of local base field](#nd26-u002-base-change).

<a id="nd26-u002-degree"></a>
### Height and degree

For [16] I checked the definition of the measure and Theorem 1 in [Dob79, journal edition](../Dob79/readme.md), printed p. 391, right side of PDF p. 1, and the following remark on printed p. 392, left side of PDF p. 2.
I checked the statement and its two applications here without auditing Dobrowolski's proof.
For a nonzero algebraic integer \(\eta\) of degree \(D=[\mathbb Q(\eta):\mathbb Q]\) the multiplicative measure is
\[
 M(\eta)=\prod_{\tau:\mathbb Q(\eta)\hookrightarrow\mathbb C}
             \max(1,|\tau\eta|),\qquad \log M(\eta)=D h(\eta).
\]
For \(D\ge3\) write \(x_D=(\log\log D/\log D)^3\).
For each \(\varepsilon>0\), Theorem 1 implies that a nontorsion \(\eta\) with \(D>n_0(\varepsilon)\) satisfies \(M(\eta)>1+(1-\varepsilon)x_D\).
With \(\varepsilon=1/2\) and \(D\) sufficiently large that \(0<x_D\le1\), this gives
\[
 D h(\eta)>\log(1+x_D/2)\ge\frac{x_D}{2+x_D}\ge\frac{x_D}{3}.
\]
The middle inequality follows by bounding the integrand of \(\log(1+y)=\int_0^y(1+s)^{-1}\,ds\) from below by \(1/(1+y)\).
Only the large-degree assertion is needed.

In (3.1) on printed and PDF p. 12, take \(\eta=\alpha\) and \(D=d\to\infty\).
Since \(d\ll_F N\), the lower bound is \(\gg_F(\log N)^{-3}\) and \(h(\alpha)\ll_F N^{-1}\) gives \(d\gg_F N/(\log N)^3\).
For [Lemma 7.4 on printed and PDF p. 42](Yin_U005.md#nd26-u005-powers), take \(\eta=\beta\) with \(\beta^\ell=\alpha\) in \(K(\alpha)\).
Here \(D\ll_{K,F}N_*\) and \(D h(\beta)\ll_{K,F}1/\ell\), so the lower bound gives \(\ell\ll_{K,F}(\log N_*)^3\).
In both applications the [leading coefficient and finiteness arguments](#nd26-u002-simple) supply the nonintegral and bounded-degree cases.
The second application retains the primitive size \(N_*\) for arbitrary \(g\).

<a id="nd26-u002-reduction"></a>
### Reduction and local analysis

For [33], the [local LLL82 evidence](../LLL82/Yin_U001.md#reduction) records the reduced-basis inequalities on PDF pp. 2–3 of its scan and [the reduction algorithm](../LLL82/Yin_U001.md#complexity).
The product estimate was checked from those inequalities.
I did not verify the printed locator of (1.8) independently.
The complex argument uses the ordinary holomorphic Cauchy, Rouché and Jensen theorems under the domain and boundary conditions verified above.

For [13] I inspected Che09b, arXiv:0909.4509v1, including the definitions on printed and PDF pp. 4–6, 14–15 and 17, the division and preparation arguments on pp. 21–25 and the proof of Theorem 2.5.1 on pp. 26–27.
The [Che09b inspection](../Che09b/Yin_U001.md#che09b-u001) gives the statements of Theorems 2.4.4 and 2.5.1 in the required case.
The [increment on p. 27](../Che09b/Yin_U001.md#increment) omits zeros inside the preceding critical circle.
That inspection also explains the endpoint on p. 26 and the [problem with the argument for isolation on p. 17](../Che09b/Yin_U001.md#isolation).
The examples invalidate those intermediate inferences.
For (3.11) it suffices to have the weighted identity together with an upper bound on the number of zeros in the closed disc.

<a id="nd26-u002-preparation"></a>
### Berger's preparation theorem at the radii in (3.11)

I checked the introduction and the part of §1 through the proof of Corollary 1.2 in [Ber21b, the published article](../Ber21b/readme.md#edition), printed pp. 155–157, PDF pp. 1–3.
This alternative for [the step on printed and PDF p. 16 of ND26](#nd26-u002-finite) is independent of Cherry's induction through critical radii.
Corollary 1.2 on printed p. 157, PDF p. 3, applies to a ring complete and separated for an ideal \(J\).
For a formal power series over this ring, suppose the coefficient of degree \(k\ge1\) is a unit and all earlier coefficients belong to \(J\).
Then the series factors as a formal unit times a monic polynomial of degree \(k\) whose lower coefficients belong to \(J\).
I read the corollary and its deduction from Theorem 1.1, without checking the general theorem of O'Malley or the cited completeness result in their originals.

Put \(g(w)=\phi'(w)=\sum_{j\ge0}\gamma_jw^j\) in the notation of §3.5.
For \(b>\Lambda E\) with \(e^{-b}\in|\mathbb C_\ell^\times|_\ell\), choose \(\tau\in\overline{\mathbb Q_\ell}\) with \(|\tau|_\ell=e^{-b}\).
Such a choice is possible for every radius in the value group of \(\mathbb C_\ell\) since any sufficiently close algebraic approximation to a nonzero element has the same modulus.
The field \(M=\mathbb Q_\ell(\alpha,\tau)\) is finite over \(\mathbb Q_\ell\).
The monomials at \(\beta=\alpha^u\), the normalizing scalars \(a,\lambda\) and the coefficients of the implicit equation lie in \(M\).
The recursion with linear coefficient one computes each coefficient of \(y(w)\) in \(\mathcal O_M\).
Writing \(\phi=ay\) then gives \(\gamma_j=a(j+1)[w^{j+1}]y\in\mathcal O_M\).

Since \(b>0\), \(v(\gamma_j)\ge0\) and \(\gamma_0\ne0\), the minimum \(\mu_b=\min_j(v(\gamma_j)+jb)\) is finite and attained.
Let \(k\) be the least index attaining it.
The scaled series
\[
 G(X)=\frac{g(\tau X)}{\gamma_k\tau^k}\in\mathcal O_M[[X]]
\]
has coefficient one in degree \(k\) and all lower coefficients in the maximal ideal \(\mathfrak m_M\).
The ring \(\mathcal O_M\) is complete and separated for this ideal.
For \(k>0\) the corollary gives \(G=P_bU_b\) with \(P_b\) distinguished of degree \(k\) for \(\mathfrak m_M\) and \(U_b\) a formal unit.
For \(k=0\) take \(P_b=1\) and \(U_b=G\).
On \(|X|_\ell<1\), \(U_b\) converges and has modulus one because its constant term is a unit and its coefficients are integral.
All \(k\) roots of \(P_b\) in \(\mathbb C_\ell\), counted with multiplicity, have modulus strictly less than one by dominance of the leading term at every modulus at least one.
They correspond with multiplicity to the zeros \(w=\tau X\) of \(g\) with \(v(w)>b\).
Since \(g(0)\ne0\) and \(v(X)=v(w)-b\) at each such root, taking valuations of the constant term gives
\[
 v(g(0))-\mu_b=v(G(0))=v(P_b(0))
 =\sum_{g(w)=0,\ v(w)>b}\big(v(w)-b\big).
\]
Zeros with \(v(w)=b\) contribute zero, so the same identity holds for \(v(w)\ge b\).

The least index \(k\) counts the open-disc zeros, even if several indices attain \(\mu_b\).
To bound the closed-disc count choose \(b'\) with \(\Lambda E<b'<b\) and \(e^{-b'}\) in the value group, using the density of \((\log\ell)\mathbb Q\).
Every zero with \(v(w)\ge b\) lies in \(v(w)>b'\).
At \(b'\) the coefficient estimate on p. 16 gives \(\mu_{b'}\le CE+(t-2)b'<(t-1)b'\), while every coefficient of index at least \(t-1\) has weight at least \((t-1)b'\).
Thus the larger open disc contains at most \(t-2\) zeros with multiplicity.
This proves exactly the upper bound and identity used in (3.11), also for \(E=0\) since \(b'>0\).
No convergence at radius one or formula on a general annulus is needed.

<a id="nd26-u002-different"></a>
### The different at a single prime

ND26 cites [52], Serre, *Local Fields*, 1979, Chapter III, Proposition 13, twice on printed and PDF p. 17.
I checked only the Crossref metadata for *Discriminant and Different*, pp. 47–60, DOI `10.1007/978-1-4757-5673-9_4`.
I did not verify the cited edition or the attribution of the formula to that proposition.
For both uses I checked an alternative proof for number fields in [Con26g, Keith Conrad's author edition](../Con26g/readme.md#author-edition).
The [existing Con26g inspection](../Con26g/Yin_U001.md#con26g-u001) gives the normalization and the bounds in (4.12) on printed and PDF p. 18.
I also read the trace-dual argument and the proof of Theorem 4.13.

Let \(B\) be the ring of integers of a number field \(L\) and let \(B^\vee=\{x\in L\mid\operatorname{Tr}_{L/\mathbb Q}(xB)\subseteq\mathbb Z\}\).
Definitions 3.2 and 4.1 on printed and PDF pp. 4 and 9 give \(\mathfrak D_L=(B^\vee)^{-1}\).
Theorem 4.8 on printed and PDF p. 11 gives
\[
 \mathrm N\mathfrak D_L=[B^\vee:B]=|\operatorname{Disc}L|.
\]
In computing the index one takes the absolute value of the determinant of the trace matrix, whose signed determinant is \(\operatorname{Disc}L\).

For \(\mathfrak p\mid\ell\) put \(e=\operatorname{ord}_{\mathfrak p}(\ell)\).
By Theorem 3.10 and Lemma 4.12 on printed and PDF pp. 8 and 12, divisibility of \(\mathfrak D_L\) by \(\mathfrak p^i\) is equivalent to integrality of the trace on \(\mathfrak p^{-i}\).
In Theorem 4.13 on printed and PDF pp. 12–14, this amounts for \(i=e-1,e\) to vanishing of the trace modulo \(\ell\) on \(\ell\mathfrak p^{-i}\).
For \(i=e-1\) every element of this ideal acts nilpotently on \(B/\ell B\), since the ideal is divisible by every prime over \(\ell\).
For \(i=e\) the Chinese remainder theorem reduces the condition to vanishing of the trace on all of \(B/\mathfrak p^e\).
The \(e\) successive quotients of the filtration by powers of \(\mathfrak p\) are copies of \(B/\mathfrak p\) as \(B\)-modules.
Thus (4.8)–(4.9) on printed and PDF pp. 13–14 express the trace on \(B/\mathfrak p^e\) as \(e\) times the residue-field trace.
The residue-field trace is nonzero as a map by separability, so the trace on \(B/\mathfrak p^e\) vanishes identically precisely when \(\ell\mid e\).
It follows that \(\operatorname{ord}_{\mathfrak p}\mathfrak D_L\ge e-1\), with equality when \(\ell\nmid e\).

Taking \(L=K_r\) gives
\[
 D_r^{-1}\sum_{\mathfrak p\ {\rm ramified}}\log\mathrm N\mathfrak p
 \le D_r^{-1}\log|\operatorname{Disc}K_r|=\delta_{K_r}.
\]
Taking \(L=\mathbb Q(\alpha)\) gives the exact contribution \((e-1)\log\mathrm N\mathfrak P\) at the [simple contact](#nd26-u002-tame), since \(e=j_r<t<\ell\).
The assertion applies prime by prime, including when another prime over \(\ell\) is wildly ramified.
It requires neither a Galois root field nor a power integral basis.

<a id="nd26-u002-base-change"></a>
### Hensel lifting and the unramified extension

For ND26, printed and PDF p. 17, I checked the following stable tags in the official HTML of The26b on 27 December 2026 UTC.
These citations identify the online passages by tag and date without assigning a whole-project revision.
By [Tag 04GM](https://stacks.math.columbia.edu/tag/04GM) the complete valuation ring of \(L=(K_r)_{\mathfrak p}\) is henselian.
[Tag 04GG, part (4)](https://stacks.math.columbia.edu/tag/04GG) gives a lift with prescribed degree of the first factor of a coprime factorization of the monic reduction.
Here \(Z^{j_r}\) is coprime to the complementary factor because that factor has nonzero constant term.
The leading coefficients of both lifts are units since their product is one, so one may normalize the lifts to be monic.

Let \(W=\mathbb Q_\ell(\alpha)\) for the chosen embedding and put \(M=L(\alpha)\).
Use [Tag 0EXY, Lemma 15.117.9(1)](https://stacks.math.columbia.edu/tag/0EXY) with the extension of discrete valuation rings \(\mathbb Z_\ell\subseteq\mathcal O_W\) and the finite separable unramified extension \(L/\mathbb Q_\ell\).
Every field factor of \(L\otimes_{\mathbb Q_\ell}W\) is unramified over \(W\).
In the proof of part (1), the integral closure of the base in the unramified extension is finite étale, and its base change is finite étale and a product of integrally closed domains.
I checked the argument for part (1) and the other statements used here without recursively checking the underlying results on étale algebras.

Multiplication maps the tensor product onto \(M\), since its image in \(M\) is a finite-dimensional domain over \(W\) containing both fields and hence a field.
The quotient is one of the field factors, so \(M/W\) is unramified without a linear disjointness hypothesis.
[Tag 09E8](https://stacks.math.columbia.edu/tag/09E8) and [Tag 09E9](https://stacks.math.columbia.edu/tag/09E9) give the degree formula for a henselian base and the ramification conventions.
All residue fields here are finite.
Multiplicativity in [Tag 0BRL](https://stacks.math.columbia.edu/tag/0BRL) and the Eisenstein factor over \(L\) give
\[
 e(W/\mathbb Q_\ell)=e(M/\mathbb Q_\ell)=e(M/L)=j_r.
\]
The first two equalities use \(e(M/W)=1\) and \(e(L/\mathbb Q_\ell)=1\), respectively.
This justifies the index entering the calculation over the \(ef\) embeddings inducing \(\mathfrak P\).

<a id="nd26-u002-interfaces"></a>
## Uses outside §3

The [arithmetic check in §7.1](Yin_U005.md#nd26-u005-arithmetic) records the change of field and scale on printed and PDF p. 38.
The [torsion estimates](Yin_U005.md#nd26-u005-torsion) cover Lemma 7.2 on printed and PDF p. 40, including the loss of width used in Lemma 7.4.
The [application on the plane](Yin_U005.md#nd26-u005-plane) checks the substitution on printed and PDF pp. 41–42.
The deductions here use (4.4), Theorem 4.1 and Theorem 6.1 at their stated scopes and remain conditional on those separate arguments.

On printed and PDF p. 42 ND26 cites [31], Lang, *Algebra*, revised third edition, Chapter VI, Theorem 9.1.
The [§7 inspection of the binomial criterion](Yin_U005.md#nd26-u005-capelli) records the criteria in Cap01, printed pp. 602–603, PDF pp. 2–3, and JP18, printed p. 48, PDF p. 2, together with a direct argument in characteristic zero.
I used that inspection for the two alternatives over \(K(\alpha)\) when \(g\ge2\), including the obstruction \(\alpha\in-4K(\alpha)^4\) when \(4\mid g\).
I did not inspect the cited Lang passage or the Cap01 and JP18 originals myself.
The criterion enters the [removal of the common divisor](Yin_U005.md#nd26-u005-powers) in Lemma 7.4 and is independent of Theorem 3.1.
This inspection uses the separate §2 evidence at its stated scope and gives no assessment of the full chain to Theorem A.
