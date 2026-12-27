---
author: Yin
---

<a id="nd26-u004"></a>
# Toric Bertini and a common plane for cyclic covers

<a id="nd26-u004-scope"></a>
## Scope and conclusion

On 2026-12-27 I independently inspected the complete arguments of §§5–6 of Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, [Hexagon version 1](readme.md#edition), 2612.05226v1.
The text of these sections runs from printed p. 31 to the end of printed p. 37 (PDF pp. 31–37).
Printed p. 38 (PDF p. 38) starts §7.
I checked the title and version on printed p. 1 (PDF p. 1) and the 47-page file against SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
I worked as a separate reviewing agent with no role in proof development and formed the findings from the primary text without consulting project discussions or earlier verdicts on these arguments.
I checked the use of Theorem 6.1 in Lemma 7.4 and the hypotheses supplied to that lemma in §7.5, treating results outside §§5–6 as conditional inputs.
The inspection covers the natural-language proof in this edition only.
I inspected no formalization, later version or separate errata.

I found no failed implication in the polynomial bound or in the simultaneous choice of covers conditional on the [external inputs below](#nd26-u004-evidence).
In particular, the single unramified sheet at one corner suffices for the intersection estimate, and the same two columns work for every required cover degree.
The passage to a Laurent polynomial ring in §7 uses primitivity.
The subsequent identification of the specialized factor after deleting torsion also requires the common-zero theorem.

<a id="nd26-u004-bertini"></a>
## The statement and reductions of Theorem 5.1

The conventions are in §1.1, printed p. 2 (PDF p. 2), and the statement and preliminary reductions are on printed pp. 31–32 (PDF pp. 31–32).
For an integral \(m\times r\) matrix \(A\), \(m,r\ge1\), the \(i\)-th coordinate of \(x^A\) is \(\prod_j x_j^{A_{ij}}\), so a character of exponent \(u\) acquires exponent \(A^t u\).
Write \(\nu(A)\) for the least sup norm of a nonzero integral \(u\) with \(u^tA=0\), taking \(+\infty\) for the empty set.
Powers with a scalar exponent act on every coordinate.
Set
\[
 C_1=1,\qquad C_m=20m^3(4C_{m-1}+2m+10)\quad(m\ge2).
\]
For integral \(D\ge2\), let \(P\in\mathbb C[Y^{\pm1}][Z]\) be monic of degree \(1\le d\le D\) in \(Z\), with all base exponents of sup norm at most \(D\).
Here \(Y\) has \(m\) coordinates.
Assume (5.1), irreducibility of \(P(Y^h,Z)\) over \(\mathbb C(Y)\) for every integer \(h\ge1\).
The conclusion for \(\nu(A)>D^{C_m}\) is irreducibility of \(P(\xi x^A,Z)\) in \(\mathbb C(x)[Z]\) for every \(\xi\in(\mathbb C^\times)^m\).

Monic factors over the function field have Laurent coefficients because the roots are integral and the Laurent ring is integrally closed.
Specializing these coefficients preserves the positive \(Z\)-degrees.
For any nonsingular integral monomial change, a splitting would therefore persist after composing with its adjugate, contradicting (5.1) after inversion if the determinant is negative.
Translation preserves (5.1) by choosing an \(h\)-th root of each translating coordinate for the test at \(h\).
For each \(u\in\mathbb Z^m\) with \(0<\|u\|_\infty\le D^{C_m}\), the equation \(u^tAb=0\) cuts out a proper hyperplane.
An integral \(b\) outside their finite union gives \(c=Ab\) with the same strict lower bound on \(\nu(c)\).
A splitting would survive \(x=t^b\), reducing the proof to one column with \(\xi=(1,\ldots,1)\).
For \(m=1\) the column is nonzero and the power test and inversion suffice.
Degree one in \(Z\) is immediate in every dimension.

For a polynomial \(P=\sum_{i=0}^d a_iZ^i\) with leading coefficient \(a=a_d\ne0\), the monic replacement has coefficients \(a_i a^{d-1-i}\) for \(i<d\) and leading coefficient one.
It equals \(a^{d-1}P(Y,Z/a)\), with base exponent bound \(dD\le D^2\).
Using \(D^2\) in the theorem keeps distinct terms of \(a\) distinct after specialization since their differences have norm at most \(2D\).
Thus the specialized \(a\) remains nonzero and the change is invertible over the specialized function field.

<a id="nd26-u004-descent"></a>
## Field of definition in Lemma 5.2

In §5.1, printed pp. 32–33 (PDF pp. 32–33), assume Theorem 5.1 in dimension \(s\) and take the same monic size conditions in \(s\) variables over any characteristic-zero field \(K\).
Lemma 5.2 imposes no power test on \(P\).
For \(A\in\mathbb Z^{s\times r}\), choose a basis matrix \(L\) with \(L\mathbb Z^s=d\mathbb Z^s+A\mathbb Z^r\).
If \(\nu(A)>(2D)^{2C_s+4}\), the lemma equates irreducibility of \(P(x^A,Z)\) over \(K(x)\) with irreducibility of \(P(Y^L,Z)\) over \(K(Y)\).
A splitting for \(L\) survives substitution by \(L^{-1}A\), which is integral.
Assume henceforth irreducibility for \(L\), which also implies irreducibility before this pullback.

Choose \(h\) maximizing the number \(\ell\le d\) of monic irreducible factors of \(P(Y^h,Z)\) over \(\overline K(Y)\).
Separability and injectivity of power substitution keep the discriminant nonzero.
The deck group \(\mu_h^s\) and \(\operatorname{Gal}(\overline K/K)\) together act transitively, since a proper orbit product would have coefficients in \(K[Y^{\pm h}]\) and give a proper factor of \(P\).
The factors have equal degrees, so \(\ell\mid d\).
Galois normalizes the deck group, so all deck orbits have the same size \(b\mid\ell\).
On each orbit the abelian deck group modulo the point stabilizer acts regularly with order \(b\).
Its \(b\)-th powers fix every factor.
Invariance in coordinate \(i\) gives \(h\mid b u_i\) for each exponent \(u\), so every exponent is divisible coordinatewise by \(h/\gcd(h,b)\).
Replacing \(Y^{h/\gcd(h,b)}\) by new variables gives \(\ell\) positive-degree factors at the power \(\gcd(h,b)\), which divides \(d\).
Pulling to the power \(d\) and using maximality gives exactly \(\ell\) geometric factors there, each irreducible under all further powers.
This also explains the single test at \(h=d\) in the complex case.

The coordinate maxima of exponents add in products and are nonnegative for monic factors, with the reverse signs for minima.
Each factor at \(d\) thus has base bound \(dD\).
The geometric theorem applies over \(\overline K\) by embedding the finitely generated coefficient field in \(\mathbb C\) and using invariance of absolute irreducibility under algebraically closed extensions, separately for each power and specialization.
Monicity identifies absolute factorization here with factorization of the primitive Laurent equation.
The assumed lower bound on \(\nu(A)\) exceeds both \((dD)^{C_s}\) and \(4d^2D\).
The first bound keeps every geometric factor irreducible at \(Y=x^A\).
The second separates the exponents of the discriminant at \(d\), each of norm at most \(2d^2D\) by its coefficient degree.
Consequently these specialized factors are distinct.

The smaller deck group induced by \(x\mapsto\zeta x\), \(\zeta\in\mu_d^r\), acts on \(Y\) by multiplication by \(\zeta^A\).
Put \(J=dL^{-1}\), which is integral since \(d\mathbb Z^s\subset L\mathbb Z^s\).
Its role follows from the invariant character condition
\[
 u^t A\equiv0\pmod d
 \quad\Longleftrightarrow\quad u^t L\equiv0\pmod d
 \quad\Longleftrightarrow\quad u\in J^t\mathbb Z^s.
\]
The first equivalence uses the generators of the lattice, and the second follows by writing \(u^tL=dv^t\).
Take an orbit for the joint action of the smaller deck group and Galois.
Both the product over this orbit and the product over its complement have coefficients in \(K[U^{\pm1}]\) for \(U=Y^J\).
Their product is \(P(U^L,Z)\) since \(LJ=dI_s\), so transitivity follows from the assumption for \(L\).
Specialization transports the action to the distinct irreducible factors of \(P(x^{dA},Z)\).
A proper monic factor over \(K(x)\) at \(A\), pulled back by \(x\mapsto x^d\), would select a nonempty proper invariant subset, which is impossible.

<a id="nd26-u004-surface"></a>
## The surface estimate in Lemma 5.3

The hypotheses and the blowups are on printed p. 33 (PDF p. 33).
Take \(P_0\in\mathbb C[y^{\pm1},z^{\pm1}][Z]\) monic of degree \(d\ge2\) and irreducible over \(\mathbb C(y,z)\).
Its discriminant \(\Delta_0\) must be a Laurent monomial times an analytic unit at \((0,0)\) and at \((\infty,\infty)\) in reciprocal coordinates.
The normalization of \(\mathbb P^1\times\mathbb P^1\) in the function field of \(P_0\) must have one sheet isomorphic to a neighbourhood of the first corner.
Let \(B\ge1\) be integral, with \(\Delta_0(y,y^B)\) nonzero as a rational function.
Let \(\Sigma\) consist of \(t\in\mathbb C^\times\) where \((t,t^B)\) is singular on the reduced discriminant curve or where the graph is tangent to its smooth locus.
For reducibility of \(P_0(y,y^B,Z)\) over \(\mathbb C(y)\), (5.2) gives the necessary inequality
\[
 \frac{B}{d(d-1)}\le \frac12\sum_{t\in\Sigma}\operatorname{ord}_t\Delta_0(y,y^B).
\]

After \(j\) blowups at the successive points of the graph above the first corner, the chart with coordinates \(y,z/y^j\) gives \(z/y^j=y^{B-j}\).
At \(j=B\) the graph meets the last exceptional curve at coordinate one, away from crossings, with multiplicity one.
The same calculation in reciprocal coordinates handles infinity.
The strict transform \(L\) on the resulting smooth surface \(T\) has square \(2B-2B=0\) since the graph of bidegree \((B,1)\) has multiplicity one at each centre.
For the total transforms \(\eta_i\) of the \(B\) exceptional curves above the first corner, pullback preserves earlier intersections and is orthogonal to the new exceptional curve at each step.
This gives \(\eta_i\cdot\eta_j=-\delta_{ij}\) and \(L\cdot\eta_i=1\) by projection to the step creating \(\eta_i\).
The adjacent strict transforms in Figure 3 intersect one another.

<a id="nd26-u004-local"></a>
### Which fibres can contribute

In §5.2, printed pp. 33–34 (PDF pp. 33–34), write \(\pi:S\to T\) for the finite normalization of degree \(d\) and \(D_L=\pi^*L\).
In the torus the monic algebra is finite étale wherever \(\Delta_0\ne0\), hence [agrees with the normalization](#nd26-u004-normalization) there.
This includes the generic point of \(L\).
Finiteness forces each prime component of \(D_L\) to dominate \(L\), and étaleness at its generic point gives multiplicity one.
A factorization into two positive-degree monic factors \(f_1 f_2\) over \(\mathbb C(y)\) partitions the components into effective Weil divisors \(P_1,P_2\) without common components, of respective degrees \(k=\deg_Z f_1\) and \(d-k\) over \(L\).

At either boundary point of \(L\) the unit hypothesis excludes branching off the boundary in a small neighbourhood.
At a smooth transverse discriminant intersection inside the torus, the same statement holds off the reduced discriminant.
In each case one can choose analytic coordinates with the potential branch divisor \(u=0\) and \(L\) given by \(v=0\).
The complement has fundamental group \(\mathbb Z\), so a connected cover of degree \(e\) there is the punctured model \((u',v)\mapsto((u')^e,v)\).
[Uniqueness of finite normal extension](#nd26-u004-extension) gives that model across \(u=0\), leaving the pullback of \(L\) smooth with local equation \(v=0\).
Thus the two divisors can meet only over \(\Sigma\), including when the original discriminant has repeated components.

The trivial sheet at the first corner extends as a disjoint identity sheet on the inverse image of the small bidisc in \(T\) by the same uniqueness applied off the boundary.
Each copy \(E_i\) of \(\eta_i\) on this sheet is compact analytic, hence algebraic by Chow's theorem, and Cartier since its support is in the smooth locus.
The local isomorphism gives \(E_i\cdot E_j=-\delta_{ij}\) and \(\pi_*E_i=\eta_i\).
Their supports together meet \(D_L\) at just the one smooth point above the last exceptional curve.
Assign the component through this point to \(P_2\), giving \(E_i\cdot P_1=0\) for all \(i\).
No trivial sheet at infinity is required.

<a id="nd26-u004-pairing"></a>
### Intersection numbers and local orders

The pairing and lower bound (5.3) are on printed p. 34 (PDF p. 34).
On a smooth projective resolution of \(S\), write the numerical pullback of an effective Weil divisor as its strict transform plus an exceptional correction with coefficient vector \(x\).
Orthogonality gives \(Mx=b\) where \(M\) is the negative of the exceptional intersection matrix and \(b\ge0\) records intersections with the strict transform.
The [definiteness calculation](#nd26-u004-resolution) gives a positive definite matrix \(M\) with nonpositive off-diagonal entries.
Writing \(x=x_+-x_-\) with disjoint nonnegative parts gives
\[
 0\le x_-^t Mx\le -x_-^t Mx_-,
\]
hence \(x_-=0\).
Intersecting this pullback with a strict transform having no common component therefore gives nonnegative contributions over each point.
For a locally principal divisor the ordinary pullback is already orthogonal to the exceptional curves.
Restricting to the strict transform and passing to its normalization therefore counts the vanishing orders on the original normalized branches, including over a singular point of the surface.

Put \(A_i=dE_i-\pi^*\eta_i\).
Projection gives \(E_i\cdot\pi^*\eta_j=-\delta_{ij}\) and \(\pi^*\eta_i\cdot\pi^*\eta_j=-d\delta_{ij}\).
Using \(\pi_*P_1=kL\) gives
\[
 D_L\cdot P_1=D_L\cdot A_i=0,\qquad
 A_i\cdot P_1=-k,\qquad
 A_i\cdot A_j=(-d^2+2d-d)\delta_{ij}.
\]
On the resolution the pullback of \(D_L\) is effective, nonzero and of square \(dL^2=0\).
For a class orthogonal to it, subtracting a multiple of that pullback makes the class orthogonal to an ample class without changing its square, since the ample class pairs positively with the pullback.
The [Hodge index inequality](#nd26-u004-hodge) therefore yields
\[
 0\ge \left(P_1-\frac{k}{d(d-1)}\sum_{i=1}^B A_i\right)^2
    =P_1^2+\frac{Bk^2}{d(d-1)}.
\]
Since \(D_L=P_1+P_2\), this proves \(P_1\cdot P_2=-P_1^2\ge Bk^2/[d(d-1)]\).

For the upper bound on printed pp. 34–35 (PDF pp. 34–35), \(Z\) is integral over the torus and \(f_2\) has Laurent coefficients in \(y\).
Thus \(f_2(y,Z)\) is regular there on \(S\), and nonzero in its function field because \(\deg_Z f_2<d\).
At the generic points above \(L\) it vanishes on \(P_2\) and is a unit on \(P_1\) by separability.
On this open set its divisor equals \(P_2\) plus an effective divisor meeting \(P_1\) properly.
For each \(t\in\Sigma\) the local comparison gives
\[
 \sum_{\pi(p)=(t,t^B)} i_p(P_1,P_2)
 \le \sum_{\beta\mid t}\operatorname{ord}_\beta(f_2)
 =\operatorname{ord}_t\operatorname{Res}_Z(f_1,f_2)
 \le \tfrac12\operatorname{ord}_t\Delta_0(y,y^B).
\]
Here \(\beta\) ranges over the normalized branches of \(P_1\) above \(y=t\).
The resultant is the norm of \(f_2\) from the product of fields \(\mathbb C(y)[Z]/(f_1)\).
The [norm formula](#nd26-u004-orders) weights each order by its residue degree, equal to one over \(\mathbb C\), with no further ramification multiplier.
The product discriminant contains the squared resultant and the two factor discriminants, both regular at \(t\ne0\).
Summation accounts for all intersections and yields (5.2) since \(k\ge1\).

<a id="nd26-u004-induction"></a>
## Reduction to the surface in Theorem 5.1

In §5.3, printed pp. 35–36 (PDF pp. 35–36), take \(m,d\ge2\) and put
\[
 H=D^{20m^3},\qquad R=m!(4D^2)^{m-1},\qquad
 \nu(c)>H^{4C_{m-1}+2m+10}.
\]
The exponents of \(\Delta=\operatorname{disc}_Z P\) have sup norm at most \(2dD\), so distinct exponents have different scalar products with \(c\).
Every coordinate of \(c\) is nonzero.
The corresponding weak ordering and sign inequalities enclose \(c\) in the interior of a full-dimensional pointed rational cone.
Each primitive extreme ray has norm at most \(R\) by minors of \(m-1\) independent active rows of norm at most \(4D^2\).
A positive expression for \(c\) in independent extreme rays follows by eliminating linear dependences from a nonnegative expression.
If only \(k<m\) rays were needed, minors on \(k+1\) rows including \(k\) independent rows would give a nonzero integral normal of norm at most \(k!R^k\le m!R^{m-1}\).
Both \(m!R^{m-1}\) and \(mD^2R\) are at most \(H\), using \(m!\le D^{m^2}\) and \(4D^2\le D^4\).
This rules out \(k<m\).

With these \(m\) columns in \(V\), set \(w=|\det V|V^{-1}c\) and \(Q(Y,Z)=P(Y^V,Z)\).
The entries of \(w\) are positive integers.
A nonzero integral relation row on \(w\) multiplied by \(|\det V|V^{-1}\) gives a nonzero relation on \(c\) at cost at most \(m!R^{m-1}\) in sup norm.
Consequently
\[
 \nu(w)>H^{4C_{m-1}+2m+9}.
\]
The first and last discriminant exponents become coordinatewise extremal under \(V^t\) by the ordering inequalities.
Injectivity ensures a nonzero constant term after extracting the extremal monomial at each opposite corner.
For \(1\le j\le d\), the base exponents of \(Q(Y^j,Z)\) have norm at most \(mD^2R\le H\).

Write \(w=(w',B)\) after permutation, with \(B=\|w\|_\infty\).
Apply Lemma 5.2 in dimension \(m-1\) to \(Q(U^j,z^j,Z)\) over \(\mathbb C(z)\) and the column \(w'\).
For a nonsingular integral matrix \(L\) acting on \(U\), the substitution in the original \(m\) variables has nonsingular matrix \(V\operatorname{diag}(jL,j)\).
Condition (5.1) therefore supplies the lattice hypothesis.
Extending a relation by zero gives \(\nu(w')\ge\nu(w)>(2H)^{2C_{m-1}+4}\), using \(2H\le H^2\).
Thus all the equations
\[
 P_j(y,z,Z)=Q(y^{jw'},z^j,Z),\qquad 1\le j\le d,
\]
are irreducible over \(\mathbb C(y,z)\).
Only the lower-dimensional instance of Theorem 5.1 entered this use of Lemma 5.2.
Positivity of \(w'\) preserves both corner unit conditions.

Over a small bidisc about the origin with both axes removed, the cover for \(P_1\) is unramified.
An orbit of size \(j\le d\) under the monodromy of the fundamental group \(\mathbb Z^2\) has stabilizer of index \(j\), containing \(j\mathbb Z^2\).
Taking the \(j\)-th power in both coordinates trivializes that orbit, and finite normal extension supplies the required identity sheet for \(P_j\).
A splitting of \(P(t^c,Z)\) would persist in \(Q(t^w,Z)\) since \(Vw=|\det V|c\), and then in \(P_j(y,y^B,Z)=Q(y^{jw},Z)\).
This is the graph to which Lemma 5.3 applies.

<a id="nd26-u004-count"></a>
## Counting contacts in the original torus

On printed p. 36 (PDF p. 36), let \(\Delta_j(Y)=\operatorname{disc}_Z Q(Y^j,Z)\) and let \(A_0\) be its squarefree part up to a Laurent unit.
The discriminant has exponents of norm at most \(2dH\).
Coordinate widths add under multiplication, so both polynomials after monomial removal have total degree at most \(4mdH\le H^2\).
The bound on \(\nu(w)\) separates all terms of each polynomial on the line.
In particular \(\Delta_j(t^w)\) is nonzero as a Laurent polynomial and is the graph discriminant for \(P_j\).

The zero set of \(A_0(y^{w'},z)\) in the surface torus is exactly the support of the discriminant there.
A simple zero on the graph would give a nonzero derivative along it, forcing smoothness and transversality even if the surface pullback has repeated factors elsewhere.
The derivative \(t\partial_t A_0(t^w)\) equals \((D_wA_0)(t^w)\), so (5.5) holds at each \(t\in\Sigma\),
\[
 A_0(t^w)=(D_wA_0)(t^w)=0,\qquad
 D_w=\sum_i w_iY_i\partial_{Y_i}.
\]
A unit \(A_0\) gives an empty contact set.
Otherwise a common irreducible Laurent factor \(U\) of the two equations would divide \(D_wU\) by squarefreeness.
The Newton polytope of a nonzero \(D_wU\) lies in that of \(U\), so the Newton polytope product formula forces the quotient to have support in \(\{0\}\).
Thus \(D_wU=\lambda U\), also allowing \(\lambda=0\).
Two terms of \(U\) would have equal weights and difference of norm at most \(H^2\) by the width bounds, an impossibility.
The common zero set in the torus consequently has dimension at most \(m-2\) and degree at most \(H^4\) by [Bézout's theorem](#nd26-u004-degree), taking projective closures and discarding boundary components.

Put \(g=\gcd(w_i)\).
The saturated relation lattice has covolume \(\|w/g\|_2\), since a basis completed by a vector pairing to one with \(w/g\) has determinant of absolute value one and last height \(1/\|w/g\|_2\).
Take an LLL-reduced basis \(u_1,\ldots,u_{m-1}\), using parameter \(3/4\), and let \(L_1\le\cdots\le L_{m-1}\) be its sorted sup norms.
Each length is at least \(\nu(w)\).
For the original order, multiplying the bounds \(\|u_i\|_2\le2^{(i-1)/2}\|u_i^*\|_2\) from [LLL82, Proposition (1.6), (1.7)](../LLL82/Yin_U001.md#reduction) gives
\[
 L_1\ge\nu(w),\qquad
 \prod_{i=1}^{m-1} L_i\le 2^{(m-1)(m-2)/4}\sqrt m\,B/g.
\]
Here \(u_i^*\) are the Gram–Schmidt vectors, whose length product is the covolume.
Relabel the basis in order of increasing sup norm for the remaining count, which preserves the product bound.

The basis binomials \(Y^{u_i}-1\) cut out the image subtorus of \(t\mapsto t^w\) by saturation, with \(g\) preimages per point because \(w/g\) is primitive.
Their degrees after clearing monomials are at most \(mL_i\).
The final intersection is finite since \(A_0(t^w)\ne0\) as a Laurent polynomial.
For each successive cut a contained component retains its degree, and any nonempty proper cut drops dimension and costs a factor at most \(mL_i\) in the sum of degrees.
For a fixed set of indices at which dimension drops, iteration gives \(H^4\) times the product of those costs.
There are at most \(m-2\) such indices along any surviving chain, so the largest \(m-2\) lengths suffice, with empty product for \(m=2\).
Summing over the possible index sets gives
\[
 |\Sigma|\le g\,2^{m-1} H^4 m^{m-2}\prod_{i=2}^{m-1} L_i
 \le H^5 B/\nu(w).
\]
Indeed \(g\) cancels the covolume denominator and \(2^{m-1+(m-1)(m-2)/4}m^{m-2}\sqrt m\le H\).

There are at most \((4dH+1)^m\le H^{2m}\) terms in \(\Delta_j(t^w)\).
For \(\ell\) distinct powers, applying \((t\partial_t)^i\) for \(0\le i<\ell\) at a nonzero point gives a Vandermonde matrix in the exponents times a nonsingular diagonal matrix.
The order there is therefore less than \(\ell\).
Inserting these two estimates in (5.2) would give \(\nu(w)\le d(d-1)H^{2m+5}/2<H^{2m+7}\), contrary to the lower bound above.
This completes the induction conditional on the surface and lattice inputs.

<a id="nd26-u004-plane"></a>
## One choice of the plane in Theorem 6.1

Section 6 begins on printed p. 36 (PDF p. 36), with the theorem and its complete proof on printed p. 37 (PDF p. 37).
Fix \(s\ge2\) and \(\rho>0\).
For \(N\to\infty\) take \(w\in\mathbb Z^s\) with \(A=\|w\|_\infty=N^{1+o(1)}\) and \(\nu(w)\ge N^\rho\).
The field \(K\) of characteristic zero and \(G\in K[Y^{\pm1}]\) may vary with \(N\).
The support must affinely span dimension \(s\), with differences of sup norm at most \(N^{o(1)}\).
For every full-rank lattice \(L\mathbb Z^s\) containing \(w\), the hypothesis requires \(G(Y^L)\) irreducible in the Laurent ring over \(K\).
Take fixed parameters
\[
 \rho'=\min(\rho/2,1/(8s)),\qquad
 0<\gamma<\frac{\rho'}{100(C_s+1)},\qquad
 \delta=\frac{\gamma}{4s}.
\]
The estimates use fixed positive exponent margins and give no uniform assertion for \(\gamma\) tending to zero.

For every sufficiently large \(N\) the conclusion is a single pair \(r,c\in\mathbb Z^s\) and a positive integer \(B\) with
\[
 w=r+Bc,\quad 1\le M=\|c\|_\infty\le N^\gamma,\quad
 B\sim A/M,\quad \|r\|_\infty\le BN^{-2\delta}.
\]
For every integer \(1\le q\le N^\delta\) let \(a_q=B-q\lfloor B/q\rfloor\) and \(r_q=r+a_qc\).
Simultaneously one has
\[
 \nu(r_q)\ge N^{\rho'},\qquad
 \|r_q\|_\infty\le2BN^{-2\delta},\qquad
 G(x^{r_q}Z^{qc})\ \text{irreducible in }K(x)[Z^{\pm1}].
\]
The map \((x,y)\mapsto x^r y^c\) is used on its source torus and may have a finite kernel.
The graph \(y=x^B\) gives \(x^w\), while \(y=x^{a_q}Z^q\) gives the displayed cover.

For \(T=\lfloor N^{\gamma/s}\rfloor\), two of the \(T^s+1\) successive multiples of \(w/A\) modulo one lie in the same box of side \(1/T\).
Their difference gives \(1\le M\le T^s\) and \(c\) with \(\|Mw/A-c\|_\infty\le2N^{-4\delta}\).
A coordinate of \(w/A\) is \(1\) or \(-1\), and the error is less than one, giving \(\|c\|_\infty=M\).
Let \(B_0=A/M\) and \(X=N^{1-2\gamma-3\delta}\).
Throughout the integer choices in \([B_0,B_0+X]\), one has \(X/B_0\le N^{-\gamma-3\delta+o(1)}\) and
\[
 \frac{\|w-Bc\|_\infty}{B}
 \le 2N^{-4\delta}+N^{-3\delta+o(1)},\qquad
 \frac{a_q M}{BN^{-2\delta}}\le N^{-1+2\gamma+3\delta+o(1)}.
\]
These estimates imply both remainder bounds uniformly in \(q\).

For every \(v\in\mathbb Z^s\) with \(0<\|v\|_\infty\le N^{\rho'}\), the number \(v^tw\) is nonzero.
Since \(r_q=w-q\lfloor B/q\rfloor c\), a relation \(v^t r_q=0\) would give \(v^tw=q\lfloor B/q\rfloor v^tc\).
It is impossible if \(v^tc=0\) and otherwise excludes at most \(q\) consecutive integers.
The total exclusions are \(O_s(N^{s\rho'+2\delta})=o(X)\), since \(s\rho'\le1/8\), \(\delta\le\gamma/8\) and \(2\gamma+5\delta+s\rho'<1\).
Thus one \(B\) works for all \(q\), including \(q=1\).
The columns \(r_q,c\) are independent since \(c\) has a nonzero integral normal of norm at most \(M<N^{\rho'}\) using two coordinates, and a proportional \(r_q\) would share it.

<a id="nd26-u004-covers"></a>
### The lattice needed for each cover

In the last two paragraphs on printed p. 37 (PDF p. 37), choose a support exponent \(u_0\) minimizing \(u^tc\).
Removing \(Y^{u_0}Z^{qc^tu_0}\) from \(G(YZ^{qc})\) gives a polynomial in \(Z\) with nonzero constant coefficient, base exponent bound \(R_N=N^{o(1)}\) and degree
\[
 1\le d=q\big(\max_u u^tc-\min_u u^tc\big)
 \le sqMR_N\le N^{\gamma+\delta+o(1)}.
\]
The lower bound uses full affine rank.
The base exponents within each extreme coefficient stay distinct at \(Y=x^{r_q}\) by the bound on \(\nu(r_q)\).
The monic replacement has degree and base exponent bound at most \(D=\lceil N^{2\gamma}\rceil\) since \(dR_N\le N^{\gamma+\delta+o(1)}\) and \(\delta<\gamma\).

If a full-rank lattice \(L\mathbb Z^s\) contains \(r_q\), the columns of \([L,qc]\) generate a full-rank lattice containing \(w=r_q+\lfloor B/q\rfloor qc\).
Lifting a basis of this free image and adjoining a generator of the rank-one kernel gives a unimodular basis of \(\mathbb Z^{s+1}\).
In those coordinates \(G(Y^L Z^{qc})\) is the pullback for that lattice with one unused Laurent variable.
An irreducible Laurent polynomial stays prime on adjoining this variable, since the quotient is still a domain.
The nonsingular substitution in \(Y\) preserves the positive \(Z\)-width, so localization at nonzero base polynomials preserves irreducibility.
The shift to lowest \(Z\)-exponent zero then gives irreducibility over \(K(Y)\) in \(Z\), preserved by the monic replacement.

This applies in particular to \(L\mathbb Z^s=d\mathbb Z^s+\mathbb Z r_q\).
The inequality \(2\gamma(2C_s+4)<\rho'\) gives \(\nu(r_q)>(2D)^{2C_s+4}\) eventually, uniformly over the stated range.
Lemma 5.2 specializes the monic equation, and survival of the extreme coefficients permits inversion of the change and return to the Laurent ring over \(K(x)\).
The lattice and degree in this step may depend on \(q\).
The choice of \(r,c,B\) is already fixed.

<a id="nd26-u004-application"></a>
## The use in Lemma 7.4

The setting is §7.1, printed p. 38 (PDF p. 38), and §7.4, printed pp. 41–42 (PDF pp. 41–42).
Now \(K\) is a fixed number field and \(F\) is a fixed irreducible Laurent polynomial over \(K\) of full affine rank \(n\ge2\).
As on printed p. 2 (PDF p. 2), \(F_U=F(X^U)\) and \(P^\circ\) removes all geometric factors \(X^v-\zeta\) for primitive \(v\) and roots of unity \(\zeta\), with multiplicities, up to scalar and monomial units.
Write \(a=Vw=g a_*\) with \(g>0\) the coordinate gcd and \(a_*\) primitive, and put \(N_*=\|a_*\|_\infty\).
The columns of \(V\) form a basis of a saturated rank-\(s\) sublattice of \(\mathbb Z^n\), \(s\ge2\).
The assumptions are \(\nu(a)\to\infty\), \(\|V\|_\infty\le N_*^{o(1)}\), \(\nu(w)\ge N_*^\rho\) for fixed \(\rho>0\), and irreducibility of \(G=F_V^\circ\) over \(K\) under every full-rank lattice containing \(w\).
Lemma 7.4 asserts eventual irreducibility of \(F_a^\circ\) over \(K\).

For \(g\le(\log N_*)^4\), take \(N=\|a\|_\infty=N_*^{1+o(1)}\).
Since \(\nu(V)\ge\nu(a)\), Lemma 7.2 on printed p. 40 (PDF p. 40) supplies full affine rank of \(G\).
Its coordinate widths are bounded by those of \(F_V\), hence by \(O_F(\|V\|_\infty)\).
A nonzero maximal minor of \(V\) has absolute value at least one, so its adjugate gives a rational left inverse of size \(N^{o(1)}\).
Together with \(a=Vw\) this gives \(\|w\|_\infty=N^{1+o(1)}\).
Also \(\nu(w)\ge N^{\rho/2}\) eventually, explaining the use of Theorem 6.1 with \(\rho/2\).

<a id="nd26-u004-content"></a>
### Primitivity and removal of torsion

In §7.4, printed p. 41 (PDF p. 41), set \(J=F(x^{Vr}y^{Vc})\) and take \(J_0\) to be the primitive part in \(y\) of \(G(x^r y^c)\) over \(K[x^{\pm1}]\).
After monomial removal both are polynomials divisible by neither variable, and \(J_0\mid J\) in \(K[x,y]\) by additivity of coordinate minima.
The case \(q=1\) of (6.2) already gives positive \(y\)-width.
For every \(1\le q\le N^\delta\) the removed content is a unit over \(K(x)\) and the monomial factors remain Laurent units.
Since \(r_q=r+a_qc\), the substitution in \(G(x^r y^c)\) gives \(G(x^{r_q}z^{qc})\).
Consequently (6.2) gives irreducibility of \(J_0(x,x^{a_q}z^q)\) in \(K(x)[z^{\pm1}]\).
Its coefficients at the distinct powers \(z^{qi}\) are the old coefficients multiplied by the units \(x^{a_q i}\).
They remain primitive, so Gauss's lemma gives the required irreducibility in \(K[x^{\pm1},z^{\pm1}]\).

The exponents of \(F_a\) are eventually distinct since \(F\) is fixed and \(\nu(a)\to\infty\).
Thus no factor vanishes identically on the graph, and torsion binomials removed before specialization give only units or torsion factors there.
If the content had a nontorsion root \(\beta\ne0\), then \(F(\beta^{Vr}y^{Vc})\) would vanish identically.
Grouping the support by \(u^tVc\) gives at least two classes because \(Vc\ne0\) and \(F\) has full rank.
At \(y=\beta^B\) each class yields a proper subsum vanishing at \(\beta^a\).
Each such subsum is coprime to \(F\), since divisibility by \(F\) would force a quotient of zero coordinate widths, hence a monomial times a scalar with no loss of terms.
Only finitely many subsums occur.
The common-zero assertion of §7.1 for each fixed pair excludes this root and gives
\[
 J_0(T,T^B)^\circ=F_a^\circ
\]
up to units.
The passage to \(K(x)\) in (6.2) discards this content, so its roots require the separate argument.

<a id="nd26-u004-size"></a>
### Matching the parameters of Theorem 4.1

The application is on printed p. 42 (PDF p. 42), with (4.1)–(4.3) on printed p. 21 (PDF p. 21).
Write \(n_0=\deg_y J_0\), \(m_0=\deg_y J\), \(L=\max(1,\deg_x J)\) and \(N_4=n_0 B\).
The distinct exponents on the graph ensure distinct exponent pairs in \(J\), so its coefficients give \(h_1(J)=h_1(F)=O_{K,F}(1)\) after monomial normalization.
Here \(h_1=\sum_v n_v\log A_v\) with \(n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]\), where \(A_v\) is the sum of absolute values of the coefficients at an infinite place and their maximum absolute value at a finite place.
The bound \(L\ll_F 1+\|V\|_\infty BN^{-2\delta}\) gives \(L\le BN^{-\delta}=o(N)\) eventually since \(N^{1-\gamma+o(1)}\le B\le N^{1+o(1)}\).
Terms at the two extreme \(y\)-powers of \(J\) give exponents on the graph differing by at least \(m_0B-L\).
Using the preceding identification for \(J_0\) and Lemma 7.2 gives
\[
 n_0B\le m_0B\le\operatorname{width}(F_a)+L\ll_F N,\qquad
 N\ll_{K,F}\operatorname{width}(F_a^\circ)\le n_0B+L.
\]
Thus \(N_4\asymp N\) and \(1\le n_0\le m_0\).
With \(\sigma=\delta/2\), the two inequalities \(L\le BN_4^{-\sigma}\) and \(\lfloor N_4^{\sigma/1000}\rfloor\le N^\delta\) hold eventually.
The same \(B\) supplies exactly the residues in (4.2).

A proper splitting of \(F_a^\circ\) would supply an irreducible polynomial \(H\mid J_0(T,T^B)\) of degree \(1\le d\le(N_4+L)/2\) with \(H(0)\ne0\) and a nontorsion root \(\alpha\).
It is squarefree in characteristic zero.
The normalization on printed pp. 21–22 (PDF pp. 21–22) is
\[
 D_K(H)=\sum_{v\nmid\infty} n_v
 \log\frac{\|H\|_v^{2d-2}}{|\operatorname{disc} H|_v},
\]
with the Gauss norm at finite places.
By (4.4), \(D_K(H)\) is at least the logarithm of the norm of the relative discriminant ideal of \(K(\alpha)/K\) divided by \([K:\mathbb Q]\).
This last quantity equals \(d(\log\operatorname{rd}(K(\alpha))-\log\operatorname{rd}(K))\), with \(\operatorname{rd}(E)=|\operatorname{Disc} E|^{1/[E:\mathbb Q]}\).
In (7.1) on printed p. 38 (PDF p. 38), the smaller field is \(\mathbb Q(\alpha^g)\subset K(\alpha)\).
Write \(R\) for the primitive integral representative of the squarefree part of the product of the conjugates of \(F\).
Section 7.1 uses irreducibility of \(R\) over \(\mathbb Q\) and full rank to apply Theorem 3.1 on printed p. 11 (PDF p. 11) to the nontorsion root \(\alpha^g\) of \(R_{a_*}\).
The tower formula gives \(\operatorname{rd}(K(\alpha))\ge\operatorname{rd}(\mathbb Q(\alpha^g))\).
The Euclidean norm there changes \(\log N_*\) by \(O(1)\).
Conditionally on (7.1) this yields \(D_K(H)\ge(1-o(1))d\log N_4\) because \(\log N_4=\log N_*+O(\log\log N_*)\).
The conclusion \(d\sim N_4\) of Theorem 4.1 then contradicts the half-degree bound.

<a id="nd26-u004-gcd"></a>
### Common divisors and the calls from the rank induction

On printed p. 42 (PDF p. 42), saturation makes \(w_*=w/g\) integral.
For \(t\mid g\) every full-rank lattice containing \(tw_*\) contains \(w\), and \(\nu(tw_*)=\nu(w)\).
The preceding application works along any sequence of divisors \(t\le(\log N_*)^4\) with \(a\) replaced by \(ta_*\).
If failures persisted one could select a sequence of failing divisors, contradicting this application.
Since power substitution commutes with removal of torsion, \(F_{a_*}^\circ(T^t)\) is eventually irreducible for all these divisors simultaneously.
This allows a fresh plane for each divisor, with simultaneous covers on that plane.
The subsequent binomial criterion and height argument for larger \(g\) are separate inputs of §7.4.

In §7.5, printed pp. 42–44 (PDF pp. 42–44), use the stated intermediate lattice estimates and write \(a=Vb\).
For a rank-one lattice generated by \(tu=Vw\) with \(u\) primitive, \(b\) is a multiple of \(w\).
The lattice condition for \(b\) thus suffices, and (7.2) bounds \(\nu(w)\) below by \(M^\tau\) with \(M=\|u\|_2\), independently of \(t\).
Here \(M\) denotes the covolume in §7.5.
For larger rank, write the selected basis matrix as \(U=VW\) and let \(e\) be the second Smith invariant of the lattice generated by vertex differences of the Newton polytope of \(G\).
The test line \(a'=V(Wd)\) has \(Wd\equiv b\bmod e\).
Adjoining \(e\mathbb Z^s\) to a full-rank lattice containing \(Wd\) puts \(b\) in it, so the component comparison of Lemma 7.1 on printed pp. 39–40 (PDF pp. 39–40) supplies the compatibility for \(Wd\).
The estimates \(\nu(a')\to\infty\), \(\nu(Wd)\ge M^\tau\), \(M^{\tau-o(1)}\le N_*'\le M^{O(1)}\) and \(\|V\|_\infty\le M^{o(1)}\) give the required positive power in the primitive size \(N_*'\) and subpower size of \(V\).
Theorem 6.1 by itself requires a power bound and makes no assertion for an arbitrary line with merely divergent \(\nu\).

<a id="nd26-u004-evidence"></a>
## External evidence and remaining checks

The reference numbers below are local to ND26, with [26], [27] and [37] on printed p. 46 (PDF p. 46).
I checked the geometric inputs on 2026-12-27 UTC, following the independent reading of ND26.
The comparisons below concern Lemma 5.3 and the induction on printed pp. 33–36 (PDF pp. 33–36).
I found support for the geometric steps at that scope, including an alternative proof of the Hodge inequality used in (5.3).
I inspected the statements and applications below and the proofs specified in each case.
The inspection does not extend to every foundational proof cited by those sources.

For [The26b, the Stacks Project](../The26b/readme.md), I used the [Commutative Algebra chapter](../The26b/readme.md#curves-and-finite-lattices), revision `ed88ff78` compiled on 2026-07-14, and the linked official Stacks Project HTML statements inspected on 2026-12-27 UTC.
The chapter page numbers below refer to that PDF.
The online tags identify the separate HTML readings.

<a id="nd26-u004-normalization"></a>
### From the monic equation to the analytic cover

On an affine chart of the smooth base \(T\), its coordinate ring \(R\) is a Noetherian normal domain.
The extension defined by \(P_0\) has degree \(d\) and is separable in characteristic zero.
I checked the trace pairing proof of [Lemma 10.161.8, 032L](https://stacks.math.columbia.edu/tag/032L) on printed p. 442 (PDF p. 442).
Choose a basis of the extension over \(\operatorname{Frac}(R)\) consisting of elements integral over \(R\) by clearing denominators.
Products of each basis element with any integral element have traces in \(R\).
The integral closure therefore lies in the free \(R\)-module spanned by the trace-dual basis and is finite over \(R\) by Noetherianity.
Thus the normalization is finite and [projective over the base, 0B3I](https://stacks.math.columbia.edu/tag/0B3I).

On a torus chart where the discriminant is invertible, put \(C=R[Z]/(P_0)\) and \(K_0=\operatorname{Frac}(R)\).
The resultant of \(P_0\) and its derivative is a unit, so the derivative is invertible in \(C\).
This gives a finite étale algebra by [Definition 10.144.1, 00UB](https://stacks.math.columbia.edu/tag/00UB) and [Lemma 10.144.2(1), 00UC](https://stacks.math.columbia.edu/tag/00UC), printed p. 387 (PDF p. 387).
Apply [Lemma 10.147.2, 03GE](https://stacks.math.columbia.edu/tag/03GE), printed p. 396 (PDF p. 396), to \(R\to C\) and \(R\to K_0\).
The integral closure of \(R\) in \(K_0\) is \(R\), so the integral closure of \(C\) in \(C\otimes_R K_0\) is \(C\).
The latter tensor product is the defining field by irreducibility.
Hence the monic algebra gives exactly the restriction of the normalization on this open set.

For [Gro03, SGA 1, Exposé XII by Michèle Raynaud](../Gro03/readme.md#edition), I used arXiv math/0206203v2, the updated edition described on printed p. vi (PDF p. 4).
The numbers in the margins refer to the earlier pagination.
Section 1.2 on printed p. 241 (PDF p. 257) identifies the analytification of a fibre product with the analytic fibre product.
Proposition 2.1(vi) on printed p. 242 (PDF p. 258) preserves normality of a complex scheme locally of finite type under analytification.
Propositions 3.1(iii) and 3.2(vi) on printed pp. 244–245 (PDF pp. 260–261) preserve étaleness and, for a morphism of finite type, finiteness.
These apply to the restriction just described and to the finite normalization over \(T\).

<a id="nd26-u004-extension"></a>
### Density, extension and the selected sheet

In XII 5.0 on printed p. 251 (PDF p. 267), a finite cover must have each irreducible component dominating a component of the base.
This condition persists on the small analytic neighbourhoods used here.
The inverse image of the discriminant-free torus is a dense algebraic open in the integral normalization.
Its analytification is dense by XII 2.2–2.3 on printed pp. 242–243 (PDF pp. 258–259).
In each connected neighbourhood \(X\) under consideration, let \(U\) denote the complement of the boundary or of the reduced discriminant, as appropriate.
Here \(U\) is connected and its inverse image is dense in the restricted cover.
Each component of the normal analytic source is open and closed, hence meets the inverse image of \(U\).
Its image over \(U\) is open by étaleness and closed by finiteness, so it covers \(U\) and dominates \(X\).

I read the proofs of XII Proposition 5.3 and Theorem 5.4 on printed pp. 254–256 (PDF pp. 270–272), cited as [26] on ND26 printed pp. 34–35 (PDF pp. 34–35).
For \(X\) normal analytic and \(U\) dense with closed analytic complement, restriction of finite normal covers is fully faithful.
Thus an isomorphism over \(U\) and its inverse extend uniquely.
For existence, Theorem 5.4 requires a closed nowhere dense analytic subset \(Z_0\subset X\) such that the given finite normal cover of \(U\) is étale over \(U\setminus Z_0\).
One can take the empty set here, since the deleted axes, boundary or reduced discriminant contain the entire possible branch locus locally.
Remark 5.5 on printed p. 256 (PDF p. 272) explains the need for the extra hypothesis in general.

At a smooth transverse crossing the normal cyclic model in the [local calculation](#nd26-u004-local) already supplies the extension for each connected component of the cover of the punctured bidisc.
At the first corner the \(j\)-th power in both coordinates kills the monodromy on the selected orbit of size \(j\le d\).
Extend the selected trivial sheet by the identity and the remaining étale cover by Theorem 5.4 if it is nonempty.
Their disjoint union agrees with the analytified normalization by Proposition 5.3.
Over the inverse image of the bidisc after the blowups the same argument works because removal of the total boundary gives back the original bidisc with both axes deleted.
This justifies disjointness throughout the exceptional fibre without assuming trivial monodromy on any other orbit.

For algebraicity of \(E_i\), ND26 invokes Chow's theorem on printed p. 34 (PDF p. 34).
I checked the required consequence using XII Theorem 4.4 and the closed-subspace argument in Corollary 4.5 on printed pp. 249–251 (PDF pp. 265–267).
The coherent analytic ideal of a compact analytic divisor on the proper surface comes from a coherent algebraic ideal by the equivalence on coherent sheaves.
There is also a direct check using XII 2.4 and 2.6 on printed pp. 243–244 (PDF pp. 259–260).
For each prime curve in \(\eta_i\), its copy on the identity sheet is open and closed in the analytic inverse image of that curve, since the whole curve lies above the corner.
Every irreducible component of the algebraic inverse image has connected analytification.
The selected copy thus consists of whole algebraic components, with the multiplicities of \(\eta_i\) supplied by the local isomorphism.
In particular \(\pi^*\eta_i-E_i\) has support disjoint from every \(E_j\).
This verifies the needed algebraicity without a separate reading of Chow's original proof.

<a id="nd26-u004-resolution"></a>
### Resolution and Mumford's numerical pullback

For the normal complex projective surface \(S\), I checked the hypotheses in [Stacks, §54.1, 0ADX](https://stacks.math.columbia.edu/tag/0ADX) and the implication (4) to (3) of [Theorem 54.14.5, 0BGP](https://stacks.math.columbia.edu/tag/0BGP).
Since \(S\) is normal, its own normalization is the identity.
As a normal surface of finite type over \(\mathbb C\), it has only finitely many singular points and the completed local rings there are normal.
The [construction by normalized blowups, 0BGJ](https://stacks.math.columbia.edu/tag/0BGJ) and [Lemma 54.6.5, 0BFZ](https://stacks.math.columbia.edu/tag/0BFZ) allow the centres to lie over those points.
Each [normalized blowup, 0BBR](https://stacks.math.columbia.edu/tag/0BBR) is a point blowup followed by finite normalization in this setting.
Both the [blowup, 02NS](https://stacks.math.columbia.edu/tag/02NS) and the finite map are projective.
This gives a projective resolution \(p:\widehat S\to S\) with \(\widehat S\) smooth over \(\mathbb C\) and \(p\) an isomorphism over the smooth locus.
I checked the resolution statements and the location of the centres without auditing the entire proof of resolution.

In [Mum61](../Mum61/readme.md#edition), cited as [37], I read the definiteness proof in §I on printed p. 6 (PDF p. 3) and the construction and properties of the pairing in §II(b) on printed pp. 17–18 (PDF pp. 14–15).
Write \(F_i\) for the exceptional curves over one singular point of \(S\) and \(G=(F_i\cdot F_j)\).
For a general hyperplane section through that point, let \(m_i>0\) be its order along \(F_i\).
The pullback has zero intersection with \(F_j\), so the column sums \(s_j\) of \(G'=(m_i m_j G_{ij})\) are the negatives of the intersections of the strict transform with \(m_j F_j\).
They are nonpositive and at least one is negative since the strict transform meets the fibre.
The off-diagonal entries are nonnegative, and
\[
 a^tG'a=\sum_j s_j a_j^2-\sum_{i<j}G'_{ij}(a_i-a_j)^2.
\]
If \(a^tG'a=0\), a negative column sum forces the corresponding coordinate to vanish and every edge forces its endpoint coordinates to agree.
For connectedness I checked [Vak25](../Vak25/readme.md#edition), Lemma 28.4.1, Theorem 28.4.3 and Exercise 28.4.B, printed pp. 778–780 (PDF pp. 778–780).
The finite map in the Stein factorization of \(p\) is an isomorphism because it is birational onto the normal surface \(S\).
The fibre is therefore connected and vanishing propagates along the whole exceptional graph.
This proves negative definiteness of \(G'\) and \(G\).
The matrices for distinct fibres form separate blocks.

For a Weil divisor \(A\), Mumford's total transform \(A^\#=\widetilde A+\sum_i r_i F_i\) satisfies \(G r=-(\widetilde A\cdot F_i)_i\), where \(\widetilde A\) is the strict transform.
This determines rational coefficients uniquely.
The pairing of \(A^\#\) with the numerical pullback of a second divisor equals its pairing with the second strict transform by orthogonality.
For proper intersections the local sums on the resolution therefore give Mumford's local multiplicities.
For a principal divisor the ordinary pullback satisfies the same equations.

In Mumford's property (ii) on printed p. 17 (PDF p. 14), the last step of the strict positivity argument needs a separate observation when the common ratio \(r_i/m_i\) is zero.
In that case all \(r_i=0\), contradicting the equations because the strict transform of a nonzero effective divisor through the point meets the fibre.
A divisor missing the point can have zero correction there.
ND26 requires only nonnegativity and proves it directly by the [matrix argument](#nd26-u004-pairing).

<a id="nd26-u004-orders"></a>
### Orders on the branches

For the upper bound on ND26 printed pp. 34–35 (PDF pp. 34–35), I checked the [intersection hypotheses in §43.16, 0B01](https://stacks.math.columbia.edu/tag/0B01).
Apply [Lemma 43.16.4, 0B05](https://stacks.math.columbia.edu/tag/0B05) on the smooth resolution to a proper intersection of a prime Cartier divisor with an integral strict transform.
The local contribution for an equation \(h\) is the length of the curve's local ring modulo \(h\).
This is additive in products and equals the order in the possibly singular curve ring by [10.121.1, 02MC](https://stacks.math.columbia.edu/tag/02MC) and [10.121.2, 02MD](https://stacks.math.columbia.edu/tag/02MD), printed p. 292 (PDF p. 292) of the algebra chapter.
Thus one can count a divisor with multiplicities component by component.

I checked the norm formula and its proof in [10.121.8, 02MJ](https://stacks.math.columbia.edu/tag/02MJ), printed p. 295 (PDF p. 295), and the corresponding [proper pushforward of principal divisors, 02RS](https://stacks.math.columbia.edu/tag/02RS) in [Lemma 42.18.1, 02RT](https://stacks.math.columbia.edu/tag/02RT).
For a finite extension of domains \(A\subset B\) with \(A\) local Noetherian of dimension one and \(h\in\operatorname{Frac}(B)^\times\), the order of the field norm is
\[
 \operatorname{ord}_A N_{\operatorname{Frac}(B)/\operatorname{Frac}(A)}(h)
 =\sum_{\mathfrak m\in\operatorname{Max}B}
 [\kappa(\mathfrak m):\kappa(\mathfrak m_A)]\operatorname{ord}_{B_{\mathfrak m}}(h).
\]
First take the finite normalization of each integral curve ring, for which the field norm is the identity.
This gives the branch orders even at a singular point of the strict transform.
Then apply the formula from each normalized component to the local ring of \(L\) at \(t\), and multiply the norms in the product of fields defined by \(f_1\).
Every residue degree is one over \(\mathbb C\).
This gives exactly the branch sum for \(h=f_2\) and the resultant in the [local comparison](#nd26-u004-pairing), preserving the coefficient \(1/2\) from the product discriminant.

<a id="nd26-u004-hodge"></a>
### Hodge index and the exact lower bound

The [publisher's preview of Hartshorne, Chapter V](https://link.springer.com/chapter/10.1007/978-1-4757-3849-0_5) did not give access to Theorem 1.9, cited as [27] on ND26 printed p. 34 (PDF p. 34).
The exact statement and proof in that edition remain unchecked.
I read the alternative Theorem 20.2.13 and its proof in §§20.2.14–19 of [Vak25, the author's 2025-10-21 text](../Vak25/readme.md#edition), printed pp. 585–587 (PDF pp. 585–587).
For line bundles \(H,X\) on an irreducible smooth projective surface, \(H^2>0\) and \(H\cdot X=0\) imply \(X^2\le0\), with equality exactly for \(X\) numerically trivial.

Only the inequality with \(H\) ample is needed on \(\widehat S\).
Write \(\chi(nX)=\chi(\widehat S,\mathcal O_{\widehat S}(nX))\) in additive notation for line bundles.
If \(X^2>0\), fix \(a\) large enough for \(H'=X+aH\) to be ample, so \(X\cdot H'=X^2>0\).
For \(n\) sufficiently large, \((K_{\widehat S}-nX)\cdot H'<0\), so \(K_{\widehat S}-nX\) has no nonzero section and Serre duality gives \(h^2(nX)=0\).
Riemann–Roch gives \(\chi(nX)=n^2X^2/2+O(n)\), so \(nX\) has a nonzero section.
Its divisor is nonzero since \((nX)^2>0\), hence intersects \(H\) positively, a contradiction.
I checked the duality statement in Theorem 18.5.1 on printed p. 514 (PDF p. 514) and the Riemann–Roch formula in Exercise 20.2.B(b) on printed pp. 581–582 (PDF pp. 581–582).
The quadratic term also follows from the Euler characteristic definition (20.1.1.1) and bilinearity in Proposition 20.1.3, printed pp. 575–576 (PDF pp. 575–576), since
\[
 \chi(nX)-\chi((n-1)X)-\chi(X)+\chi(0)=(n-1)X^2.
\]

For ND26 take \(D=p^*D_L\), so \(D^2=0\) and \(H\cdot D>0\) for any ample \(H\) since \(D\) is nonzero and effective.
The positivity used here also follows from Lemma 33.45.9 in [Stacks, §33.45, 0BEL](https://stacks.math.columbia.edu/tag/0BEL).
For \(X\) a rational divisor class with \(D\cdot X=0\), apply the inequality after clearing denominators to
\[
 X-\frac{H\cdot X}{H\cdot D}D.
\]
It has square \(X^2\) and pairs to zero with \(H\).
The [projection formula, 0BET](https://stacks.math.columbia.edu/tag/0BET) applies to \(p\) and \(\pi\) on the projective surfaces and on each integral curve, with contracted curves contributing zero and curves mapping onto \(L\) weighted by their field degrees.
For \(X=P_1^\#-\frac{k}{d(d-1)}\sum_i p^*A_i\), the [calculation of (5.3)](#nd26-u004-pairing) therefore gives \(P_1\cdot P_2\ge Bk^2/[d(d-1)]\).
The argument only needs nonpositivity on the orthogonal complement of the ample class \(H\), even though \(D^2=0\).

<a id="nd26-u004-degree"></a>
### Blowups and projective degree bounds

For ND26 printed p. 33 (PDF p. 33), I checked the blowup of a closed point of a smooth complex surface in [Stacks, §54.3, 0AGP](https://stacks.math.columbia.edu/tag/0AGP).
[Lemma 54.3.1, 0AGQ](https://stacks.math.columbia.edu/tag/0AGQ) gives the exceptional line with normal bundle \(\mathcal O(-1)\) and Lemma 54.3.2 gives regularity.
I also checked the intersection conventions and point blowup formulas in Vak25, §§20.2 and 22.3.4 and Exercises 22.4.O–P, printed pp. 580–582, 644 and 653–654 (PDF pp. 580–582, 644 and 653–654).
Each smooth centre on the graph contributes one copy of the exceptional curve to its total transform.
The square of the strict transform drops by one because the new exceptional line has square \(-1\) and is orthogonal to pullbacks.
This accounts for both strings of \(B\) blowups and the use of total transforms in the [graph calculation](#nd26-u004-surface).

For the [contact count](#nd26-u004-count) on ND26 printed p. 36 (PDF p. 36), I checked the hypersurface form of Bézout in Vak25, Exercise 18.6.J, printed p. 520 (PDF p. 520).
On an integral projective component \(Z\) of positive dimension \(a\), a degree-\(b\) equation which does not vanish identically acts injectively on the homogeneous coordinate ring.
If \(P\) is the Hilbert polynomial of \(Z\), the section has Hilbert polynomial \(P(n)-P(n-b)\) with leading coefficient \(b\deg(Z)/(a-1)!\).
Thus the sum of degrees of the resulting components in the torus is at most \(b\deg(Z)\).
A contained component retains its degree, and a point survives precisely when it is contained.
This gives the initial \(H^4\) and the factor \(mL_i\) for each dimension drop used above.

<a id="nd26-u004-other-inputs"></a>
### Other inputs and limits of this inspection

- For the lattice estimate on printed p. 36 (PDF p. 36), ND26 cites LLL82, Proposition (1.6), (1.8), listed as [33] on printed p. 46 (PDF p. 46).
  The local [reduction evidence](../LLL82/Yin_U001.md#reduction) records the reduction conditions (1.4)–(1.5) and the bound (1.7) on PDF pp. 2–3 of its scan and the [algorithm statement](../LLL82/Yin_U001.md#complexity) records reduction of a supplied basis.
  Multiplication of (1.7) checks the required inequality in the Euclidean span of the rank-\((m-1)\) lattice.
  The exact printed label (1.8) has not been independently checked here.
- The finite power test on printed p. 31 (PDF p. 31) is proved within the argument of Lemma 5.2.
  The attribution to [59], Proposition 2.1, listed on printed p. 47 (PDF p. 47), remains unchecked in the cited journal edition.
  The local [Zan10 record](../Zan10/Yin_U001.md#zan10-u001) concerns a torsion-fibre theorem in a preprint.
- For the removal of content on printed p. 41 (PDF p. 41), the coordinating agent subsequently checked the [fixed pair consequence](../AAS25/Yin_U001.md#number-field) on p. 38 of the preprint.
  This uses [2], Theorem 1.2, in the indicated arXiv version, including nonprimitive directions.
  The proofs of Theorems 3.1 and 4.1, (4.4), the arithmetic and torsion estimates, the component comparison and the rest of the rank induction remain outside this inspection.
