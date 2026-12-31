---
author: Yin
---

# Integral equations and simultaneous cancellation at the cusps of modular curves of prime level

<a id="origin"></a>
## Choosing the two functions before their equation

On 31 December 2026 UTC I proposed the [products of modular units in S77](../strategies/Yin_S_G0077.md#mechanism) and developed this argument as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The input consists of a prime level and integer exponents.
The [two tests in S77](../strategies/Yin_S_G0077.md#first) ask how much of the total logarithmic Mahler measure comes from points high in the cusps.
A quadratic character gives a large contribution there.
Other choices cancel it simultaneously at all the cusps while keeping every edge of the Newton polygon small in relative width.

The [fiber calculation for rational functions](Yin_C_G1012_v1.md#cost) motivates retaining the degree onto the image.
For comparison, [Bru15, arXiv v2, Section 1, pp. 1–2](../audits/literature/Bru15/readme.md#cycle) studies a cycle for an equation at level thirteen.
The uniqueness of an interior root mentioned on p. 2 is a numerical observation there.
The argument below counts the full fiber.

<a id="statement"></a>
## The equation, its measure and the contribution above a height threshold

Let \(p\equiv1\bmod 4\) be prime and \(k^2=-1\) in \(\mathbb F_p\).
Write
\[
 n=(p-1)/2,\qquad N=(p-1)/4,\qquad d(u)=\min_{j\in\mathbb Z}|u-jp|
\]
for integer representatives \(u\).
Such \(k\) exists since pairing inverse elements in the product of the nonzero residues gives \((-1)^n(n!)^2=-1\bmod p\) and \(n\) is even.
Multiplication by \(k\) modulo sign pairs \(a\in\{1,\ldots,n\}\) with \(d(ka)\).
Choose one member of each pair to form \(T\), with \(1\in T\), so \(|T|=N\).
On the compact complex modular curve \(\mathcal X=X^1(p)\) with marked point \(P\) of order \(p\), put
\[
 H_s(E,P)=\frac{\wp'_E(ksP)}{\wp'_E(sP)},\qquad
 f=H_1,\qquad g=\prod_{s\in T}H_s^{c_s},
 \qquad c\in\mathbb Z^T,\quad c_1=0.
\]
Use the same complex lattice for the two derivatives in each ratio.
For \(1\le a\le n\) define
\[
 A_a=d(ka)-a,\qquad B_a=\sum_{s\in T}c_s\bigl(d(ksa)-d(sa)\bigr),
 \qquad w_a=(A_a,B_a).                                               \tag{1}
\]
Let \(K\) be the field of meromorphic functions on \(\mathcal X\) and \(e=[K:\mathbb C(f,g)]\).
We use probability Haar measure \(dx\) on the unit circle \(\mathbb T\) and total logarithmic Mahler measure \(m\) with natural logarithms.

**Integral equation and fibers.**
The functions \(f,g\) are modular units with orders \(w_a\) at the \(n\) cusps of width \(p\) and orders \((0,0)\) at the \(n\) cusps of width one.
The degree of \(f\) is
\[
 D_f=\sum_{a=1}^n\max(A_a,0)=\sum_{a\in T}|A_a|\le p^2.
\]
There is a unique irreducible equation \(F\in\mathbb Z[X^{\pm1},Y]\) of the image that is monic in \(Y\).
It is absolutely irreducible, with constant term in \(Y\) equal to a signed power of \(X\).
For every \(x\in\mathbb C^\times\),
\[
 \prod_{z\in\mathcal X,\ f(z)=x}(Y-g(z))=F(x,Y)^e,\qquad
 e\deg_Y F=D_f,                                                     \tag{2}
\]
where a point is counted with its local multiplicity for \(f\).
For a Borel subset \(\Omega\subseteq\mathcal X\) put
\[
 I_c(\Omega)=\frac1{2e}\int_{\mathbb T}
       \sum_{\substack{f(z)=x\\ z\in\Omega}}
              \big|\log |g(z)|\big|\,dx .
\]
Then
\[
                      m(F)=I_c(\mathcal X).                         \tag{3}
\]

**Directions and widths.**
Write \(M c=(B_a)_{a\in T}\) for the real linear map given by (1), allowing arbitrary real entries including \(c_1\) in this map.
Its singular values are between two positive absolute multiples of \(p^{3/2}\).
For \(c\ne0\) with \(c_1=0\) the Newton polygon \(\mathcal P\) of \(F\) has dimension two and \(m(F)>0\).
For any real vector \(u\), let \(W_u\) denote maximum minus minimum of the scalar product with \(u\).
Then
\[
 W_u(\mathcal P)=\frac1e\sum_{a\in T}|\det(u,w_a)|,\qquad
 \operatorname{perim}(\mathcal P)=\frac2e\sum_{a\in T}\|w_a\|_2.    \tag{4}
\]
Each distinct line \(\mathbb R w_a\) gives one pair of opposite edges normal to it.
For either such edge the width is the partial sum in (4) over the indices on that line, with the same factor \(1/e\).
The vertex coefficients are signs and the edge polynomials have only the roots \(1,-1\) after removing a monomial and using a primitive coordinate along the edge.

**Quadratic character.**
For \(p\equiv5\bmod8\) let \(\chi\) be the quadratic character modulo \(p\) and set \(c_s=\chi(s)\) for \(s\ne1\), keeping \(c_1=0\).
Then \(e=1\).
For all sufficiently large such primes there are \(N\) different lines and
\[
                          m(F)\gg p.                               \tag{5}
\]

**Simultaneous choices.**
For a noncuspidal point of \(\mathcal X\) let \(y\) be the imaginary part of a representative of its underlying elliptic curve in the closed standard fundamental region for \(\mathrm{SL}_2(\mathbb Z)\).
Put \(\Omega_p=\{y\ge p^{2/5}\}\), with the cusps adjoined.
For every sufficiently large \(p\equiv1\bmod4\) and every choice of \(k,T\), there are at least
\[
                      p^{\,N-O(p^{13/15}\log^2 p)}
\]
distinct nonzero lists \(c\) with \(c_1=0,\ \|c\|_\infty\le p,\ \|c\|_2\asymp p^{3/2}\) satisfying all of the following bounds.
\[
 \begin{aligned}
 \sup_{\substack{z\in\Omega_p\\ |f(z)|=1}}\big|\log |g(z)|\big|
     &\ll p^2\exp(-2\pi p^{1/15}),\\
 I_c(\Omega_p)&\ll p^4\exp(-2\pi p^{1/15})/e,\\
 \max_{\ell}\#\{a\in T:w_a\in\ell\}&\le p^{19/20},\\
 \sup_{\substack{u\ne0\\ E\text{ an edge of }\mathcal P}}
          \frac{W_u(E)}{W_u(\mathcal P)}&\ll p^{-1/40}.
 \end{aligned}                                                     \tag{6}
\]
Here \(\ell\) ranges over lines through zero, and all implied constants are absolute.
Use zero for the supremum of the nonnegative integrand over an empty set.
Each edge also has length \(O(p^{-1/40})\) times the perimeter.
The count concerns exponent lists and gives no count of distinct equations.
The contribution \(I_c(\mathcal X\setminus\Omega_p)\) remains to be controlled.

<a id="charts"></a>
## Marked points and the two sets of cusps

I use the [analytic description in Str23, published edition, pp. 96–97, (1.2)–(1.3)](../audits/literature/Str23/readme.md#marked) at statement depth.
Here \(\Lambda_\tau=\mathbb Z\tau+\mathbb Z\), \(\Im\tau>0\), and the point on \(\mathbb C/\Lambda_\tau\) is \(\tau/p\).
The subgroup \(\Gamma^1(p)\) has upper right entry zero and both diagonal entries one modulo \(p\).
Negation gives an isomorphism of the pairs with points \(P,-P\).
We can adjoin \(-I\) to the acting group.
In [Str23, Remark 2.14, p. 104, (2.8)](../literature/pdf/Str23.pdf#page=10) the point \(1/p\) goes with the subgroup \(\Gamma_1(p)\) having lower left entry zero modulo \(p\) and the same diagonal conditions.
Indeed at \(-1/\tau\) the isomorphism of lattices given by multiplication by \(\tau\) sends the point \((-1/\tau)/p\) to \(-1/p\).
This exchanges the cusps at zero and infinity.
I checked these passages directly and use no generation theorem for modular units.
The notation \(H_s\) here denotes a ratio of derivatives and differs from the Siegel function of (1.4) in Str23.

I use [Mil97, version 1.31, Remark 2.11, Theorem 2.12(a), Proposition 2.16 and the construction on pp. 31–37](../audits/literature/Mil97/Yin_U001.md#cusps) for the compact connected quotient, the fundamental regions and the local parameters.
The closed region has \(|\tau|\ge1,\ |\Re\tau|\le1/2\), and the boundary identifications preserve \(y=\Im\tau\).
The subgroup has finite index since it contains the kernel of reduction modulo \(p\).
For a matrix with rows \((a,b),(c',d')\) in \(\mathrm{SL}_2(\mathbb Z)\), multiplication by \(c'\tau+d'\) identifies the transformed lattice with \(\Lambda_\tau\) and the transformed marking with \((a\tau+b)/p\).
Put \(\Gamma=\{\pm I\}\Gamma^1(p)\).
The cosets \(\Gamma\sigma\) in \(\Gamma\backslash\mathrm{SL}_2(\mathbb Z)\) are indexed by the nonzero first rows \((a,b)\bmod p\) up to sign.
Indeed the rows for \(\sigma_1,\sigma_2\) agree up to sign exactly when \(\sigma_1\sigma_2^{-1}\) has first row \(\pm(1,0)\bmod p\), and its determinant gives the other diagonal entry.
Every nonzero row occurs, since modulo \(p\) elementary column additions reduce it to \((1,0)\) and each addition lifts over the integers.
For example one can first make the second entry nonzero, then make the first entry one and finally clear the second.

Right translation by one sends \((a,b)\) to \((a,b+a)\).
The cusps are exactly its orbits, since the stabilizer of infinity in the full group consists of translations and their negatives.
For \(a\ne0\) the period is \(p\) even modulo sign, and one can choose the row \((a,0)\) with \(1\le a\le n\).
For \(a=0\) there is one row \((0,b)\) for each \(1\le b\le n\), with period one.
The parameters at these cusps are respectively \(t=e^{2\pi i\tau/p}\) and \(q=e^{2\pi i\tau}=t^p\), using \(\tau\) before the matrix acts.
For \(y>1\) a translation can put \(\Re\tau\) in the standard interval without changing \(y\).
In particular, on all copies over that region we may move to the indicated cusp rows by translations while retaining \(y\) and allowing an unrestricted real part.

<a id="products"></a>
## Integral series at the cusps of width \(p\)

By [Mil97, version 1.31, Proposition 3.1(a), p. 42 and the series on p. 44](../audits/literature/Mil97/Yin_U001.md#derivative), the odd elliptic function \(\wp'(z)\) has one triple pole at the origin modulo the lattice and three simple zeros at the nonzero points of order two.
Indeed these three zeros follow from oddness and exhaust the zero count.
The absolutely convergent series \(\wp'_\Lambda(z)=-2\sum_{\omega\in\Lambda}(z-\omega)^{-3}\) gives \(\wp'_{\lambda\Lambda}(\lambda z)=\lambda^{-3}\wp'_\Lambda(z)\) for \(\lambda\ne0\).
For a varying marked point \((a\tau+b)/p\) the series for each nonzero multiple modulo \(p\) converges locally normally in \(\tau\), since on compact subsets the tails are bounded by a constant times \(\sum_{m^2+j^2>R}(m^2+j^2)^{-3/2}\).
Thus each ratio descends to a holomorphic nonvanishing function away from the cusps.

For \(0<|q|<1\) and \(v\in\mathbb C^\times\) set
\[
 \Theta_q(v)=(1-v)\prod_{j\ge1}(1-q^jv)(1-q^j/v),\qquad
 D_q(v)=\frac{v\Theta_q(v^2)}{\Theta_q(v)^4}.
\]
The product converges locally uniformly, with simple zeros precisely at \(q^{\mathbb Z}\), since the tails have summable deviations from one.
Shifting the factors gives
\[
 \Theta_q(qv)=\Theta_q(v^{-1})=-v^{-1}\Theta_q(v),\qquad
 D_q(qv)=D_q(v),\qquad D_q(v^{-1})=-D_q(v).
\]
With \(v=e^{2\pi iz}\) the last quotient is elliptic, with a triple pole at the origin and a simple zero at each other point with \(2z\in\Lambda_\tau\).
Its ratio to \(\wp'(z)\) is a nonzero constant in \(z\) by [holomorphic constancy on the compact torus, Mil97, p. 18](../audits/literature/Mil97/Yin_U001.md#surface).
It cancels in \(H_s\).

For a nonzero residue \(r\) let \(\epsilon(r)=\pm1\) satisfy \(r=\epsilon(r)d(r)\bmod p\).
At the width \(p\) cusp indexed by \(a\) we have
\[
 H_s=\frac{\epsilon(ksa)D_q(t^{d(ksa)})}{\epsilon(sa)D_q(t^{d(sa)})},
 \qquad
 D_q(t^u)=t^u\frac{\Theta_{t^p}(t^{2u})}{\Theta_{t^p}(t^u)^4}
             \in t^u(1+t\mathbb Z[[t]])\qquad(1\le u\le n).          \tag{7}
\]
Indeed \(1\le u,2u<p\), so all factors after the initial power are integral units with constant term one, including their inverses.
The orders are (1) with leading coefficients in \(\{1,-1\}\).
In particular \(A_a\ne0\), since \(k\ne\pm1\), and \(w_{d(ka)}=-w_a\).
At a cusp with row \((0,b)\), putting \(\zeta=e^{2\pi i/p}\) gives
\[
 H_s=D_q(\zeta^{ksb})/D_q(\zeta^{sb}),\qquad
 D_q(v)\longrightarrow R(v)=\frac{v(1+v)}{(1-v)^3}\quad(q\to0)
\]
for the indicated \(p\)-th roots of unity.
They are distinct from \(1,-1\), so both orders are zero there.
This proves meromorphic extension.
At infinity the row is \((1,0)\), and (7) gives rational expansions there, as required by the rationality criterion following (1.3) in [Str23, p. 97](../literature/pdf/Str23.pdf#page=3).
The integrality of the equation will follow directly from the expansions at every zero of \(f\).

<a id="degree"></a>
## Degree and all the branches of a meromorphic function

I use the [surface results in Mil97, version 1.31, pp. 18–20, Proposition 1.12(a), Corollary 1.13 and Propositions 1.14 and 1.16](../audits/literature/Mil97/Yin_U001.md#surface).
A nonconstant meromorphic function \(h\) on \(\mathcal X\) takes every value with multiplicity equal to its total pole order \(D_h\).
This gives \(D_f\) above by (1).
The critical values are finite in number by isolated zeros of the derivative in local coordinates and compactness.
For another meromorphic function \(b\), the symmetric functions of its values over a regular fiber extend meromorphically to the sphere and hence are rational in the base variable.
Indeed, near a point of multiplicity \(j\) over \(x_0\) use a coordinate \(v\) with \(h-x_0=v^j\), obtained by taking a local analytic \(j\)-th root of the unit factor.
At infinity use \(1/h=v^j\).
The product of \(Y-b(v)\) over the \(j\) choices of the root has Laurent coefficients in the base parameter, by invariance under multiplying \(v\) by a \(j\)-th root of unity and the finite pole order of \(b\).
When \(b\) is regular there, the limiting local product is \((Y-b(0))^j\).

For clarity we verify the field degree \([K:\mathbb C(h)]=D_h\).
I also use [Mil97, Theorem 1.20 and Corollaries 1.21–1.22, pp. 21–22](../literature/pdf/Mil97.pdf#page=21) at statement depth.
For a divisor \(D\) of degree greater than \(2g_0-2\) on this compact surface of genus \(g_0\), the space \(L(D)\) of meromorphic functions with divisor at least \(-D\), including zero, has dimension \(\deg D+1-g_0\).
Choose a regular finite fiber \(z_1,\ldots,z_{D_h}\) and a point \(z_*\) outside it.
Apply this formula to \(m[z_*]\) and \(m[z_*]-\sum_j[z_j]\) with \(m-D_h>2g_0-2\) and \(m\ge0\).
The latter space is the kernel of evaluation on that fiber, so all values can be prescribed.
Take a function \(b\) with distinct finite values there.
These remain distinct on nearby fibers, and the product just constructed has nonzero discriminant over \(\mathbb C(h)\).
A polynomial relation of degree below \(D_h\) would vanish at \(D_h\) distinct values on a generic fiber, forcing all coefficients to vanish.
Conversely any meromorphic function can be interpolated on the generic fiber by a polynomial in \(b\) of degree below \(D_h\).
The coefficients are rational in the base variable, since the interpolation formula is invariant under permutation of the points and its denominators divide a power of the discriminant after clearing the pairwise differences.
The local Laurent argument above applies to its symmetric numerators.
Equality on the regular fibers extends as a meromorphic identity.
Thus \(1,b,\ldots,b^{D_h-1}\) form a basis.
I checked the cited passages in Mil97 directly and use the surface theory and the dimension formula at the stated scope without a proof audit of Riemann–Roch.

<a id="integral"></a>
## The Laurent coefficients of the full product

Write \(Q(X,Y)\) for the product over \(f=X\) in (2).
All poles of \(g\) lie above zero or infinity, so by the [branch calculation](#degree) we have \(Q\in\mathbb C[X^{\pm1},Y]\) and its specialization counts all multiplicities at every \(x\ne0,\infty\).

Consider a point above zero with \(j=A_a>0\).
Here \(X=f(t)=\pm t^j U(t)\) with \(U\in1+t\mathbb Z[[t]]\).
Under this substitution \(\mathbb Z[[t]]\) is free over \(\mathbb Z[[X]]\) on \(1,t,\ldots,t^{j-1}\).
In fact \(X^m t^i\) for \(m\ge0,\ 0\le i<j\) has first degree \(jm+i\) and first coefficient a sign.
Subtracting successive multiples in increasing order of degree gives the unique expansion, with convergence in the formal power series topology.
After inverting \(X\) we may invert \(t\), and multiplication by \(g(t)\in\mathbb Z[[t]][t^{-1}]\) has a matrix over \(\mathbb Z[[X]][X^{-1}]\).
Its characteristic polynomial is precisely the local product.
To see this, extend scalars to \(\mathbb C((X^{1/j}))\) and evaluate on each of the \(j\) expansions \(t_i\) obtained from the local coordinate in the preceding section.
These substitutions exist since \(t_i\) have positive order, and the evaluation matrix on the given basis is \((t_i^l)_{i,\,0\le l<j}\).
Its determinant is nonzero by the distinct leading coefficients of the \(t_i\) and the product formula for the determinant of powers, obtained by successive subtraction of columns or by factoring the differences.
Evaluation diagonalizes multiplication with eigenvalues \(g(t_i)\).
Multiplying the characteristic polynomials over all zeros of \(f\) shows that the Laurent expansion of every coefficient of \(Q\) at zero is integral.
Since these coefficients are Laurent polynomials, \(Q\in\mathbb Z[X^{\pm1},Y]\).
Applying the same argument to \(g^{-1}\) shows that \(Q(X,0)\) has an inverse in \(\mathbb Z[X^{\pm1}]\), so it is a signed monomial.

Let \(F\) be the monic minimal polynomial of \(g\) over \(\mathbb C(f)=\mathbb C(X)\).
Every monic irreducible factor of \(Q\) over this field vanishes at \((f,g)\).
Indeed, outside the finitely many exceptional base values each root of that factor is the value of \(g\) at a point of the fiber.
The resulting meromorphic function on \(\mathcal X\) has infinitely many zeros and is identically zero.
Thus \(Q\) is a power of \(F\).
The basis calculation for \(h=f\) and multiplication of degrees in the field tower give exponent \(e\).
Over a generic \(x\) the roots of \(F(x,Y)\) are distinct, since \(F\) is irreducible in characteristic zero and hence coprime to its derivative in \(Y\).
Each image point over this \(x\) has exactly \(e\) preimages, by choosing \(x\) also outside the critical values of \(f\).

Successive coefficients below the leading term of \(F^e\) recover each corresponding coefficient of \(F\) by subtracting an integer polynomial in the preceding coefficients and dividing by \(e\).
Thus \(F\in\mathbb Q[X^{\pm1},Y]\).
If a prime occurs in a denominator, choose its maximal denominator exponent \(l>0\) in the coefficients of \(F\) in lowest terms.
After multiplication by that prime to power \(l\) the coefficients have denominators prime to it and give a nonzero polynomial upon reduction.
Its \(e\)-th power would reduce to zero by integrality of \(Q\), impossible in the Laurent polynomial domain over the residue field.
This is the primitive product argument of [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), used here by direct reduction.
We obtain (2) over the integers and \(F(X,0)\) is a signed monomial.
Monicity gives primitivity and rules out any nonunit factor in \(X\) alone.
Division by this monic polynomial shows that it generates the kernel of substitution in the Laurent ring over \(\mathbb C\), by first clearing negative powers of \(Y\).
This also proves the claimed uniqueness and absolute irreducibility.

<a id="fibers"></a>
## The total integral and the symmetry of the image

I use [Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the Haar probability normalization and integrability of the logarithm of a nonzero Laurent polynomial.
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) is the deduction from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the bounding circle.
It adds the logarithm of the absolute leading coefficient and the positive parts of the logarithms of all root moduli.
Here the leading coefficient in \(Y\) is one.
Applying the formula at fixed \(X=x\) in (2) and integrating gives
\[
 e\,m(F)=\int_{\mathbb T}\sum_{f(z)=x}\log^+ |g(z)|\,dx .
\]
The sums restricted to Borel sets are measurable by local inverse branches away from the finite set of critical values.
The map \(P\mapsto kP\) permutes the markings, squares to negation and preserves the underlying curve.
It sends \(H_s\) to \(-1/H_s\) by oddness of \(\wp'\).
Thus the pair \((f,g)\) goes to \((-1/f,(-1)^{\sum_s c_s}/g)\).
This bijects the generic fibers over \(x\) and \(-1/x\), and \(x\mapsto-1/x\) preserves the circle probability.
The integrated negative parts therefore equal the integrated positive parts.
This proves (3), including finiteness.
The same transformation in the Laurent variables preserves the kernel of substitution.
It takes its generator to a Laurent unit times itself, so the Newton polygon is centrally symmetric, since the exponent set changes by negation on one side and by translation on the other.

<a id="matrix"></a>
## A uniform estimate for the matrix of orders

Let \(x\in\mathbb C^T\) and extend it to an even function \(\gamma\) on \(\mathbb F_p\) by
\[
 \gamma(0)=0,\qquad
 \gamma(\pm s)=x_s,\qquad \gamma(\pm ks)=-x_s\quad(s\in T).
\]
Its sum is zero.
Write \(B_a(x)\) for the expression in (1) with \(c=x\), now at all residues \(a\).
It is even and satisfies \(B_{ka}(x)=-B_a(x)\).
With \(\zeta=e^{2\pi i/p}\), put
\[
 V(j)=\sum_{b\bmod p}\gamma(b)\zeta^{jb},\qquad
 \widehat d(j)=p^{-1}\sum_{a\bmod p}d(a)\zeta^{-ja}.
\]
Summing a geometric progression gives Fourier inversion and \(\|V\|_2=\sqrt p\,\|\gamma\|_2=2\sqrt p\,\|x\|_2\), using counting norms.
Then \(V(0)=0\), \(V\) is even and
\[
 -2B_a(x)=\sum_{b\bmod p}\gamma(b)d(ab)
                  =\sum_{j\ne0}\widehat d(j)V(ja).                 \tag{8}
\]
The second difference \(d(a+1)+d(a-1)-2d(a)\) is \(2\) at zero, \(-1\) at \(\pm n\) and zero elsewhere.
It follows that
\[
 \widehat d(0)=\frac{n(n+1)}p,\qquad
 \widehat d(j)=-\frac{2-2(-1)^j\cos(\pi j/p)}{4p\sin^2(\pi j/p)}
                    \quad(1\le j<p).
\]
All nonconstant coefficients are negative, so their absolute values sum to \(\widehat d(0)\) by inversion at zero.
The two terms \(j=\pm1\) in (8) coincide, and each map \(a\mapsto ja\) for \(j\ne0\) is a permutation.
The norm of the right side is between
\[
      (4|\widehat d(1)|-\widehat d(0))\|V\|_2
        \quad\text{and}\quad \widehat d(0)\|V\|_2 .
\]
Here \(|\widehat d(1)|=1/(4p\sin^2(\pi/(2p)))\ge p/\pi^2\) and \(\widehat d(0)<p/4\).
The lower multiplier is at least \((4/\pi^2-1/4)p>0\).
The norm of the left side over all \(a\) is \(4\|Mx\|_2\).
Consequently there are absolute constants \(b_0,b_1>0\) with
\[
         b_0p^{3/2}\|x\|_2\le\|Mx\|_2\le b_1p^{3/2}\|x\|_2.          \tag{9}
\]
In particular \(A=(A_a)_{a\in T}=M\mathbf e_1\) for the first coordinate vector \(\mathbf e_1\).
When \(c\ne0\) and \(c_1=0\), the vectors \(A,B=Mc\) are linearly independent.

<a id="polygon"></a>
## Widths and the contribution of each edge

Assume \(c\ne0,\ c_1=0\).
Every nontrivial monomial in \(f,g\) is nonconstant by the independence in (9).
For a primitive integral vector \(u=(u_1,u_2)\), choose \(v\in\mathbb Z^2\) with \(u\cdot v=1\) and take Laurent coordinates
\[
             Z=X^{-u_2}Y^{u_1},\qquad V=X^{v_1}Y^{v_2}.
\]
As in the [coordinate calculation for C1012 v1](Yin_C_G1012_v1.md#polygon), the determinant is \(-1\) and the exponent of \(V\) is the original scalar product with \(u\).
The image \(h=f^{-u_2}g^{u_1}\) of \(Z\) has order \(\det(u,w_a)\) at the cusp \(a\).
Opposite orders are paired, so \(D_h=\sum_{a\in T}|\det(u,w_a)|\).
The [degree calculation](#degree) gives
\[
       D_h=[K:\mathbb C(h)]=e[\mathbb C(f,g):\mathbb C(h)] .
\]
The transformed equation generates the kernel after localizing at all nonzero Laurent polynomials in \(Z\), since \(h\) is nonconstant and the denominators stay nonzero in the field.
After shifting the lowest \(V\)-exponent to zero, this equation has nonzero constant coefficient in \(\mathbb C(Z)\).
It generates the polynomial kernel in \(\mathbb C(Z)[V]\) as well, since multiplication by \(V\) cannot remove any factor of a polynomial with nonzero constant term.
Hence its degree \(W_u(\mathcal P)\) is \([\mathbb C(f,g):\mathbb C(h)]\).
This proves the width formula first for primitive integral vectors and then for all vectors by homogeneity and continuity.
The width is positive for every nonzero \(u\) by (9), giving dimension two.

For \(J(r,s)=(-s,r)\), the polygon \(\mathcal P-\mathcal P\) is the sum of the segments
\[
                e^{-1}[-Jw_a,Jw_a]\qquad(a\in T).                  \tag{10}
\]
Indeed the maximum of the scalar product with \(u\) on either convex set is \(W_u(\mathcal P)\).
These maxima determine the set, since for an exterior point the vector from its closest point in the set separates it by a strict scalar product inequality.
By central symmetry \(\mathcal P-\mathcal P\) is a translate of \(2\mathcal P\).
In a supporting direction the maximizing face in (10) is the sum of the maximizing faces on the segments, since each summand must attain its maximum.
Exactly the segments with \(w_a\) parallel to that direction contribute their entire lengths, and the others give points.
Dividing by two gives the stated edge widths, and summing the two opposite lengths per line proves the perimeter formula.
If the number of lines is \(L\), the irreducible integral Laurent polynomial \(F\) has \(2L\) vertices.
The shorter boundary path between opposite extrema gives
\[
                   m(F)\ge\frac1{32(3+L)}>0                       \tag{11}
\]
by [C954 v1, (15)](Yin_C_G0954_v1.md#width) at the [scope of R2437](../audits/reviews/Yin_R_G2437_v1.md#finding).
Here the entire support has dimension two and there are no parameter variables.
For \(c=0\) the equation is \(Y-1\) and \(e=D_f\).

<a id="edges"></a>
## Values on the boundary of the polygon

The following argument uses the monomial coordinates of the [edge calculation in C1012 v2](Yin_C_G1012_v2.md#faces).
For a primitive inward normal \((i,j)\) to an edge use \(U=X^{-j}Y^i,\ V=X^\alpha Y^\beta\) with \(i\alpha+j\beta=1\).
Shift the minimum exponents to zero in the transformed equation \(G(U,V)\).
Up to removing an initial power of \(U\), the edge polynomial is \(G(U,0)\).
Let \(\xi\ne0\) be one of its roots.
There exist zeros \((U_l,V_l)\) of \(G\) in the torus \((\mathbb C^\times)^2\) converging to \((\xi,0)\).
Indeed, on a sequence of shrinking circles centered at \(\xi\) whose closed disks avoid zero and contain no other root, first fix a circle and then choose \(0<|V_l|<1/l\) making the perturbation smaller than the positive minimum of \(|G(U,0)|\) on that circle.
Apply [Sha23, Princeton notes of 14 May 2023, Corollary 7.44, p. 83](../audits/literature/Sha23/Yin_U001.md#rouche-disk) to these polynomials on the closed disk, with strict inequality on the boundary.

Invert the coordinate change.
By (2) the points lift to \(\mathcal X\), where a subsequence tends to a point at which the meromorphic function \(V(f,g)\) vanishes and \(U(f,g)\) has value \(\xi\).
This must be a width \(p\) cusp by (7) and the nonvanishing elsewhere.
The order of \(U(f,g)\) there is zero, so its leading coefficient, a sign by (7), equals \(\xi\).
Thus the edge polynomial with its monomial removed has only roots in \(\{1,-1\}\).
Its extreme coefficients have equal absolute values.
The top \(Y\)-term of \(F\) is a single monomial with coefficient one, and propagating along the edges proves the assertion for all vertices.

<a id="character"></a>
## A unique branch for the character product

Let \(p\equiv5\bmod8\) and first use \(\widetilde g=f g\), with all exponents \(\chi(s)\) including at \(1\).
The change \((f,g)\mapsto(f,fg)\) preserves the generated field, the absolute logarithm over \(|f|=1\) and the number of lines by an invertible linear change of order vectors.
We have \(\chi(-1)=1\) and \(\chi(k)=-1\).
Indeed the \(n\) nonzero squares are precisely the roots of \(X^n-1\) over \(\mathbb F_p\), since taking the \((p-1)\)-st power gives one by permuting the nonzero elements in their product.
Now \(k^n=(-1)^{(p-1)/4}=-1\).
Writing \(C_p=\sum_{u=1}^n u\chi(u)\), the orders for \(\widetilde g\) are
\[
  \widetilde B_a=\sum_{s\in T}\chi(s)(d(ksa)-d(sa))
           =-\sum_{u=1}^n\chi(u)d(ua)=-\chi(a)C_p,\qquad
                   |C_p|\asymp p^{3/2}.                           \tag{12}
\]
The first reduction pairs \(s\) with \(d(ks)\), the next uses the permutation \(u\mapsto d(ua)\), and the bound follows from (9) since both sign lists on \(T\) have norm \(\sqrt N\).

Every positive value \(v\) of \(A_a\) occurs only once.
Indeed \(d(ka)=a+v\) implies \(2a^2+2av+v^2=0\bmod p\) with \(1\le a\le n-v\).
Two distinct solutions would sum to \(-v\bmod p\), but their sum is positive and at most \(p-1-2v<p-v\).
Since \(d(ka)\) interchanges opposite orders, there are \(N\) positive values.
The value one occurs by taking \(r=(k-1)^{-1}\bmod p\).
The residues \(r,kr=r+1\) are nonzero and \(d(r),d(r+1)\) differ by one, since consecutive distances can agree only for opposite residues and \(k\ne-1\).
Choose the smaller member of the pair as \(a\).

By (12) the positive orders \(A_a\) give \(N\) different slopes \(\widetilde B_a/A_a\), even in absolute value.
Near \(X=0\), the branches from such a cusp have \(|\widetilde g|\) comparable to \(|X|^{\widetilde B_a/A_a}\) by (7).
For fixed \(p\) and sufficiently small nonzero \(X\) the unique branch from \(A_a=1\) therefore gives a value distinct from every other branch.
At a generic such \(X\) each value is repeated \(e\) times by (2), also after multiplication by \(X\).
Thus \(e=1\).

<a id="arc"></a>
## A fixed arc of phases with large cost

We find positive integers \(a,b\asymp\sqrt p\) with \(b=ka\bmod p\) and \(b/a\) within a sufficiently small fixed tolerance of two.
To obtain a nonzero pair \((r,s)\) satisfying the same congruence with length \(O(\sqrt p)\), put the least nonnegative residues of \(jk\), \(0\le j\le\lceil\sqrt p\rceil\), in \(\lceil\sqrt p\rceil\) intervals of equal length in \([0,p)\).
Take the difference of two indices in the same interval and the difference of their residues.
The pair \((s,-r)\) is orthogonal to \((r,s)\), has the same length and satisfies the congruence as well.
Express \((L\sqrt p,2L\sqrt p)\) in this basis and round both coefficients to the nearest integers.
The error is \(O(\sqrt p)\) independently of \(L\).
Choose \(L\) sufficiently large once the tolerance is fixed.
For all sufficiently large \(p\) both rounded coordinates \(a,b\) lie in \([1,n]\), so \(d(ka)=b\) and \(\epsilon(ka)=1\).

At the cusp \(a\), set \(t=\exp(w/a)\), with \(w\) in the left half-plane.
Thus \(\tau=pw/(2\pi i a)\) and on each fixed compact disk there \(\Im\tau\gg\sqrt p\).
With \(\rho=b/a\) near two, (7) gives uniformly on such a disk
\[
                 f=\frac{R(e^{\rho w})}{R(e^w)}+o(1).
\]
Indeed \(q=t^p\) tends uniformly to zero and the arguments \(e^w,e^{\rho w}\) range in a compact subset of \(0<|v|<1\).
At \(\rho=2,\ e^w=-x,\ 0<x<1\), the displayed quotient is
\[
                     -\frac{x(1+x^2)}{(1-x)^4}.
\]
It equals \(-1\) at \(x=2-\sqrt3\) with nonzero derivative.
Take a closed disk in the left half-plane around \(w_0=\log(2-\sqrt3)+i\pi\) on which \(R(e^{2w})/R(e^w)+1\) has just this simple zero and is nonzero on the boundary.
Fix the tolerance for \(\rho\) and a positive length arc of \(x'\in\mathbb T\) about \(-1\) so that the changes due to \(\rho\) and replacing \(-1\) by \(x'\) together cost less than half the boundary minimum in absolute value.
For all large \(p\) the remaining uniform error is smaller than the other half.
The same [disk theorem of Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) now gives a point above every \(x'\) on this arc, since \(f-x'\) is holomorphic on a neighborhood of the disk.
At these points \(s_0=-\log|t|\asymp p^{-1/2}\).

For \(|t|<1\) the factors of \(\Theta_{t^p}(t^u)\) have exponents the positive integers congruent to \(\pm u\bmod p\), each once.
The lists for \(1\le u\le n\) partition the exponents prime to \(p\), and replacing \(u\) by \(2u\) permutes the lists.
Since \(|\log|1-z||\le-\log(1-|z|)\) for \(|z|<1\), we have
\[
 \begin{aligned}
 \sum_{u=1}^n\big|\log|D_q(t^u)|-u\log|t|\big|
 &\le5\sum_{m\ge1}-\log(1-e^{-m s_0})\\
 &=5\sum_{j\ge1}\frac1{j(e^{js_0}-1)}
 \le \frac5{s_0}\sum_{j\ge1}j^{-2}.
 \end{aligned}                                                     \tag{13}
\]
In \(\widetilde g\) the indices \(d(sa),d(ksa)\) together run over \(1,\ldots,n\) once.
Thus \(\log|\widetilde g|=\widetilde B_a\log|t|+O(\sqrt p)\), and by (12) the main term has magnitude \(\gg p\).
The same magnitude bound holds for \(\log|g|\) on this arc because \(|f|=1\).
Since \(\Im\tau\gg\sqrt p\), these points belong to \(\Omega_p\) for all sufficiently large \(p\).
Using just these points in (3) with \(e=1\) proves (5).

<a id="region"></a>
## Locating all the crossings high in the cusps

Return to arbitrary \(p\equiv1\bmod4\) and put \(h=p^{3/5}\).
On \(\Omega_p\) away from the cusps we have \(|t|\le\exp(-2\pi/h)\).
For \(1\le u\le n\), write \(l(u)=\min(u,p-2u)\) and
\[
                 E_u=\log|D_q(t^u)|-u\log|t|.
\]
For \(r=u,2u\) the exponents for \(\Theta_{t^p}(t^r)\) are \(r+jp,p-r+jp\), \(j\ge0\), all at least \(l(u)+jp\).
Bounding the logarithms as in (13) gives
\[
 |E_u|\ll\log p,\qquad
 |E_u|\ll\exp(-2\pi l(u)/h)\quad\text{if }l(u)\ge h .              \tag{14}
\]
Indeed the terms for \(j=0\) cost \(O(\log h)\) even at \(l(u)=1\), and when \(l(u)\ge h\) one may bound \(-\log(1-r')\le2r'\) for \(0\le r'\le e^{-2\pi}\).
The remaining geometric tails have ratio at most \(e^{-2\pi p/h}\).

For a width one row the logarithm of \(|D_q(\zeta^u)|\) differs from \(\log|R(\zeta^u)|\) by \(O(|q|)\) uniformly over nonzero residues, since all factors left after removing \(R\) involve \(q^j\) with \(j\ge1\) and a unit phase.
Here
\[
 |R(\zeta^u)|=\frac{\cos(\pi d(u)/p)}{4\sin^3(\pi d(u)/p)}.
\]
The logarithm of \(\cos x/(4\sin^3 x)\) has derivative \(-\tan x-3\cot x\) of magnitude at least two on \((0,\pi/2)\).
The different indices \(d(b),d(kb)\) therefore have a separation of at least \(2\pi/p\) in their limiting logarithms.
As \(|q|\le e^{-2\pi p^{2/5}}\), these cusps and their indicated neighborhoods contribute no point with \(|f|=1\) for large \(p\).

For a width \(p\) row \(a\), let \(b=d(ka)\).
At a point of \(\Omega_p\) with \(|f|=1\), (7) and (14) imply
\[
       |b-a|\,(-\log|t|)=|E_b-E_a|\ll\log p,\qquad
                  |b-a|\ll h\log p .
\]
If both \(l(a),l(b)\ge 3h\log p\), the right side of the equality is \(O(p^{-6\pi})\), whereas the left side is at least \(2\pi/h\).
Consequently \((a,b)\) lies in a square of side \(C h\log p\) about \((0,0)\) or \((p/2,p/2)\), for a fixed sufficiently large absolute \(C\).
Let \(\mathcal A\) consist of all \(a\) whose pairs lie in these two squares.
For each sign separately the pairs satisfy \(b=\pm ka\bmod p\), so the squared distance between distinct pairs with the same sign is a positive multiple of \(p\).
Packing disjoint disks of radius \(\sqrt p/2\) into the enlarged squares gives
\[
            |\mathcal A|\ll(1+h\log p/\sqrt p)^2\ll p^{1/5}\log^2p . \tag{15}
\]
This covers all the crossings in the indicated region, including all translations of the marked rows.

<a id="cancel"></a>
## Cancelling the orders and the initial terms together

Set \(J_0=\lceil p^{2/3}\rceil\).
Require \(c_1=0\) and delete a coordinate \(s\) by setting \(c_s=0\) whenever, for at least one \(a\in\mathcal A\),
\[
             \min\bigl(l(d(sa)),l(d(ksa))\bigr)\le J_0 .
\]
For a fixed \(a\) the paired indices exhaust \(1,\ldots,n\), and at most \(O(J_0)\) of these have \(l(u)\le J_0\).
Thus the number of deleted coordinates, including \(1\), is \(O(p^{13/15}\log^2p)\) by (15).
Also impose
\[
                            B_a=0\qquad(a\in\mathcal A).             \tag{16}
\]
Choose entries in \(\{0,\ldots,p-1\}\) on the remaining coordinates and group the lists by their ordered values of \(B_a\) on \(\mathcal A\).
Each integer value has \(O(p^3)\) possibilities by (1).
One group therefore has size at least
\[
              p^{N-O(p^{13/15}\log^2 p)}.                          \tag{17}
\]
Subtract one fixed member of this group from every member and denote the resulting set by \(\mathcal C\).
The differences are distinct, satisfy (16) and have at most \(p\) possible values in each individual coordinate, with absolute value at most \(p-1\).

At each \(a\in\mathcal A\) the product for \(g\) has order zero by (16) and equals a sign times a series in \(1+t^{J_0+1}\mathbb Z[[t]]\), since all remaining factors in (7) after the initial powers have exponents greater than \(J_0\).
Throughout the portion of \(\Omega_p\) at that cusp, (14) gives
\[
            \big|\log |g|\big|\ll p^2 e^{-2\pi J_0/h}
                 \ll p^2 e^{-2\pi p^{1/15}}.
\]
Here the sum of the absolute exponents in the ratios is \(O(p^2)\).
All points under consideration with \(|f|=1\) are covered by these estimates.
There are at most \(D_f\) points with multiplicities above any phase, so the first two bounds of (6) follow for all \(c\in\mathcal C\).

<a id="selection"></a>
## Many choices with small relative widths

We now discard two sets of exceptional lists from this same \(\mathcal C\).
Write \(A=M\mathbf e_1\) and \(B=Mc\) as in (9).
Since every \(A_a\ne0\), the direction of \(w_a\) is determined by \(B_a/A_a\).
There are \(O(p^4)\) possible slopes over all the choices by \(|A_a|\le p,\ |B_a|\le p^3\).
For a fixed slope and a prescribed set of \(r=\lceil p^{19/20}\rceil\) indices in \(T\), requiring the slope at those indices imposes \(r\) independent linear equations by (9).
Solving for \(r\) pivot coordinates leaves at most \(p^{N-r}\) lists even with the deletions and (16) ignored, since each other coordinate has at most \(p\) possible values.
The total number of exceptions is at most
\[
                  O(p^4)\binom Nr p^{N-r}
                         \le p^{N-r/2}
\]
for large \(p\).
Indeed \(\binom Nr\le(\exp(1)N/r)^r\) by \(r!\ge(r/\exp(1))^r\), which follows by integrating \(\log x\) from \(1\) to \(r\).
This loss is negligible compared with (17).

The second exclusion ensures that absolute values do not concentrate on the surviving lines.
We will have, simultaneously for every real \(\lambda\),
\[
          \|B-\lambda A\|_1\gg\sqrt p\,\|B-\lambda A\|_2,\qquad
                        \|B\|_1\gg p^{7/2}.                         \tag{18}
\]
By (9) and the entry bounds,
\[
 \|A\|_2\asymp p^{3/2},\qquad
 \|A\|_1\asymp p^2,\qquad
 \|B\|_2\ll p^3,\qquad \|B\|_1\ll p^{7/2}.
\]
For the lower bound on \(\|A\|_1\) use \(\|A\|_2^2\le\|A\|_\infty\|A\|_1\) and \(\|A\|_\infty\le p\).
When \(|\lambda|\ge C_1p^{3/2}\) with a sufficiently large absolute \(C_1\), the triangle inequalities already give the first bound of (18), since the left side is \(\gg|\lambda|p^2\) and the right side before the implied constant is \(O(|\lambda|p^2)\).

For a fixed integer \(j\) with \(|j|\le C_1p^{3/2}+1\), count the integer lists satisfying
\[
                        \|Mc-jA\|_1\le 2\delta p^{7/2}
\]
for a fixed small \(\delta>0\).
The images by \(M\) of their unit cubes centered at the lists have disjoint interiors and volume \(|\det M|\ge(b_0p^{3/2})^N\) each by (9).
For a displacement in one cube, the image displacement has norm at most \(b_1p^{3/2}\sqrt N/2\) in \(\ell^2\) and hence \(O(p^{5/2})\) in \(\ell^1\).
Thus for large \(p\) the images lie in the \(\ell^1\) ball about \(jA\) of radius \(3\delta p^{7/2}\).
This ball has volume \(2^N(3\delta p^{7/2})^N/N!\), by integrating the simplex in each orthant.
As \(N=(p-1)/4\), the number of lists is at most
\[
         \frac{2^N(3\delta p^{7/2})^N}{N!(b_0p^{3/2})^N}
                    \le (C_2\delta p)^N
\]
with an absolute constant \(C_2\).
Take \(C_2\delta<1/2\).
The union over \(j\) has size \(O(p^{3/2})2^{-N}p^N\), negligible in (17) since \(p^{13/15}\log^3p=o(p)\).
For a remaining list and \(|\lambda|\le C_1p^{3/2}\), rounding to a nearest integer changes the norm by at most \(\|A\|_1/2=O(p^2)\).
We obtain \(\|B-\lambda A\|_1\ge\delta p^{7/2}\), which gives both bounds of (18) in this range using \(\|B-\lambda A\|_2\ll p^3\) and setting \(\lambda=0\) for the second bound.
In particular \(\|c\|_2\gg p^{3/2}\) by (9) and \(\|B\|_1\le\sqrt N\|B\|_2\).
The reverse bound follows from the entry limits.

After both exclusions the count still satisfies (17).
For \(u\ne0\) the vector \(v=(\det(u,w_a))_{a\in T}\) has \(\|v\|_1\gg\sqrt p\,\|v\|_2\), by (18) if \(u_1\ne0\) and the bounds on \(A\) otherwise.
Any line through zero contains fewer than \(r\) of the indexed vectors \(w_a\).
The sum of \(|v_a|\) over those indices is at most \(\sqrt r\,\|v\|_2\) by the inequality between the sum of absolute values and the Euclidean norm.
Taking the ratio in [the edge formula](#polygon) gives \(O(\sqrt{r/p})=O(p^{-1/40})\) uniformly in the edge and the direction.
Taking \(u\) to be a unit vector along the edge gives its length in the numerator, while the full width is at most the length of a boundary path between the extrema and hence at most the perimeter.
This proves all the simultaneous restrictions in (6).

<a id="limits"></a>
## The remaining part of the integral

The choices in (6) satisfy the necessary vanishing of relative widths from [C954 v1, (16)](Yin_C_G0954_v1.md#face).
Equation (11) gives positivity for each choice, and (6) bounds only the part of (3) above the specified height.
The complement includes both a fixed compact part of a fundamental region and heights growing with \(p\).
A sequence with \(I_c(\mathcal X\setminus\Omega_p)\to0\) for these same choices would have \(0<m(F)\to0\).
There is no such estimate here.

For that conditional implication to the [original question](../tasks/Yin_T_G0001_v1.md#contract), use [Lawton's theorem as stated in Den09, arXiv v1, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports).
I checked the statement in that preprint, including Laurent inputs and the maximum norm on integral relations, without inspecting the original proof of Lawton's theorem.
For each fixed \(F\), the relation parameter for \((1,j)\) is \(j\) for \(j\ge1\), so \(m(F(z,z^j))\to m(F)\).
For all sufficiently large \(j\) the finitely many monomials have distinct specialized exponents.
Choose \(j\) separately for each \(F\) to make the error less than \(m(F)/2\).
Clearing a Laurent monomial gives a nonzero integer polynomial with the same total measure, including the leading coefficient.
Neither this transfer nor the count of lists supplies the missing upper bound.

## Assessment history

### Decision modular-products

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:51 |
| status | proved |
| reason | I adopt (1) through (6) and their arguments through (18) after R3071 and R3072. I checked the marked point and both cusp widths, the integral basis for the local product, the specialization to the full fiber and the coefficient norms and count in the simultaneous selection. I also compared the coordinate convention with Str23, Remark 2.14 and the dimension formula with Mil97, Theorem 1.20 and Corollaries 1.21 and 1.22. The size estimate counts lists and the integral bound concerns the high part alone. The conditional implication in the last section makes no assertion about the actual cost on the complement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v1](#statement) | The products give an integral equation with the full fiber cost and explicit orders and widths. The character product has large cost. Many nonzero integral lists jointly cancel the contribution in the stated cusp region and pass the relative width test. |
| argument | [Marked points](#charts) | The two cusp widths and the action on the point. |
| argument | [Local series](#products) | Integral product expansions and divisor orders. |
| argument | [All branches](#degree) | Valence and the field of meromorphic functions. |
| argument | [Integral equation](#integral) | Local characteristic polynomial and passage to the primitive factor. |
| argument | [Measure](#fibers) | Full fiber and symmetry of the image. |
| argument | [Orders](#matrix) | Uniform singular value estimate. |
| argument | [Widths](#polygon) | Width of the polygon and each individual edge. |
| argument | [Edge polynomials](#edges) | Root values and vertex coefficients. |
| argument | [Character choice](#character) | Distinct slopes and the covering degree. |
| argument | [A fixed arc](#arc) | Positive contribution of order at least the level. |
| argument | [High crossings](#region) | Locations of every possible crossing above the threshold. |
| argument | [Simultaneous cancellation](#cancel) | Vanishing initial terms and quantitative bound. |
| argument | [Choosing many lists](#selection) | Coefficient norms and spreading of directions. |
| argument | [Scope](#limits) | The contribution still needed and the conditional specialization. |
| dependency | [Str23](../audits/literature/Str23/readme.md#marked) | Marked point and subgroup. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#cusps) | Quotient and cusp parameter. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#derivative) | Weierstrass derivative. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#surface) | Surface and symmetric fibers. |
| dependency | [Mil97 1.20 to 1.22](../literature/pdf/Mil97.pdf#page=21) | Dimension at large degree on pp. 21 and 22. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive polynomials. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#polygon) | Coordinate and width argument. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#width) | Width and positivity. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#faces) | Monomial coordinates at an edge. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Persistence of the crossing. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#face) | Relative width comparison. |
| dependency | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Conditional passage to a single variable. |
| support | [C1012 v1](Yin_C_G1012_v1.md#cost) | Comparison of whole fibers. |
| support | [Bru15](../audits/literature/Bru15/readme.md#cycle) | Earlier modular cycle comparison. |
| support | [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding) | Scope of the width estimate. |
| review | [R3071](../audits/reviews/Yin_R_G3071_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3072](../audits/reviews/Yin_R_G3072_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-modular-products)
