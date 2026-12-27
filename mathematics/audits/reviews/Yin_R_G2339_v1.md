---
author: Yin
---

# Independent review of the toric Bertini bound and the cyclic covers in ND26

## Finding

I completed this review at 2026-12-27T17:09 UTC.
I found the proof of Theorems 5.1 and 6.1, including Lemmas 5.2 and 5.3, adequately justified at the stated bounds.
The direct use in Lemma 7.4 and the matching of its hypotheses in §7.5 are valid given the separate arithmetic, torsion and lattice inputs specified below.
I found no missing proof step in §§5–6 and no substantive misreading in the inspected U004.
This finding covers neither the other proofs in ND26 nor a complete argument for either project Task.

Sheng Yin is the human author under the key Yin.
I worked as a delegated agent in a fresh isolated context with no role in proof development.
I formed my findings from the original mathematics before opening the rolling source inspection or consulting its dependencies.
I then compared the inspection with the paper and checked the supporting passages specified in the bindings.
I relied on no earlier review verdict.
I verified both SHA-256 digests.

- [Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1](../../literature/pdf/ND26--hexagon-v1.pdf#page=1), printed and PDF pp. 31–37 and the direct application on pp. 38 and 41–44, `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
- [Yin U004](../literature/ND26/Yin_U004.md#nd26-u004), the account of those arguments, their external support and limits at the inspected revision, `74daa43b720563992fde319cc6fbab91958f1dcf9baad20c053b69681c3773a2`.

### The power test and descent

For an integral \(m\times r\) matrix \(A\), let \(\nu(A)\) be the least sup norm of a nonzero integral \(u\) with \(A^tu=0\), or \(+\infty\) if none exists.
On pp. 31–33 the hypothesis on the monic \(P\in\mathbb C[Y^{\pm1}][Z]\) of degree \(1\le d\le D\) in \(Z\) is irreducibility over \(\mathbb C(Y)\) after every positive scalar power of the base variables.
For \(D\ge2\) bounding the base exponents in sup norm, the exceptional condition is the existence of an integral character \(u\ne0\) with \(u^tA=0\) and \(\|u\|_\infty\le D^{C_m}\), where \(C_1=1\) and \(C_m=20m^3(4C_{m-1}+2m+10)\).
This is a necessary condition for failure, uniform in every complex torus translate and independent of the number of source variables.
Dividing by the gcd makes the character primitive if desired.
Taking roots of the translate preserves the power tests, and composing a nonsingular substitution with its adjugate reduces to a scalar power and possibly inversion.
Outside the exceptional set each forbidden \(u\) gives a proper hyperplane \(u^tAb=0\), so a single integral \(b\) avoids all of them.
Monic factors have Laurent coefficients by integral closedness and retain positive degree at \(x=t^b\).
This gives the column reduction, with dimension one covered by powers and inversion.
For leading coefficient \(a\ne0\), the coefficients below the top in \(a^{d-1}P(Y,Z/a)\) are \(a_i a^{d-1-i}\), of exponent bound \(dD\le D^2\).
Using \(D^2\) keeps the terms of \(a\) distinct because their differences have norm at most \(2D\).

Lemma 5.2 assumes Theorem 5.1 in dimension \(s\) and uses the same monic size bounds over any characteristic-zero field \(K\), dispensing with (5.1).
For \(\nu(A)>(2D)^{2C_s+4}\) it equates irreducibility of \(P(x^A,Z)\) over \(K(x)\) with that of \(P(Y^L,Z)\) over \(K(Y)\).
A splitting at the basis matrix \(L\) of \(d\mathbb Z^s+A\mathbb Z^r\) persists by the integral substitution \(L^{-1}A\).
Assuming irreducibility at \(L\) gives irreducibility before substitution.
At a power \(h\) maximizing the geometric factor count \(\ell\), separability gives distinct factors and the joint Galois and deck action is transitive, since an orbit product descends to \(K[Y^{\pm h}][Z]\).
Thus \(\ell\mid d\), and normality of the deck group gives a common orbit size \(b\mid\ell\).
Each abelian orbit action factors through a regular group of order \(b\), so every exponent \(u_i\) satisfies \(h\mid b u_i\).
The factors descend to power \(\gcd(h,b)\mid d\), so maximality forces all factors at \(d\) to remain geometrically irreducible under every further power.
This proves the single test at \(d\) over \(\mathbb C\) without the attribution to [59].

Take the relative algebraic closure inside \(\overline K\) of a finitely generated coefficient field for the factors and embed it in \(\mathbb C\).
The power tests and specialized factorizations agree over both algebraically closed extensions by absolute irreducibility, using monicity and Gauss's lemma.
This avoids any size restriction on \(K\).
Coordinate extrema add and straddle zero for monic factors, bounding each factor at \(d\) by \(dD\).
The threshold \((2D)^{2C_s+4}\) dominates both \((dD)^{C_s}\) and \(4d^2D\), so the theorem in dimension \(s\) preserves the factors and the discriminant of exponent bound \(2d^2D\) keeps them distinct.
With \(J=dL^{-1}\), the characters fixed by \(\zeta^A\) for all \(\zeta\in\mu_d^r\) satisfy \(u^tA\equiv0\pmod d\iff u^tL\equiv0\pmod d\), equivalently \(u\in J^t\mathbb Z^s\).
Orbit products for these substitutions together with Galois therefore descend to the variables \(Y^J\), where their product is the equation for \(L\) since \(LJ=dI_s\).
Transitivity survives specialization because the factors are distinct and the substitutions come from \(x\mapsto\zeta x\).
Pullback of any proper factor at \(A\) by \(x\mapsto x^d\) would select a proper invariant subset.

### The graph on the normal surface

In Lemma 5.3 on pp. 33–35 the monic Laurent equation \(P_0\) is irreducible over \(\mathbb C(y,z)\) and defines a separable extension of degree \(d\ge2\).
Write \(\pi:S\to T\) for the normalization in this extension after blowing up the two corners of \(\mathbb P^1\times\mathbb P^1\), and \(L\) for the strict transform of \(z=y^B\), \(B\ge1\).
The set \(\Sigma\) consists of the nonzero parameters where the graph hits a singular point of the reduced discriminant curve or is tangent at a smooth point.
The trace-dual lattice bounds the integral closure on normal affine charts, so the normalization is finite and projective over the projective base.
On the discriminant-free torus the derivative of the monic equation is invertible in its finite free algebra.
This algebra is étale and normal by base change of integral closure to the étale algebra, taking the base fraction field for the ambient ring.
It agrees with the normalization there.
Since \(\Delta_0(y,y^B)\ne0\) in \(\mathbb C(y)\), this includes the generic point of the graph.
Thus every component of \(D_L=\pi^*L\) dominates \(L\) with multiplicity one, and the two monic factors \(f_1,f_2\) partition it into \(P_1,P_2\) of degrees \(k,d-k>0\).

The graph of bidegree \((B,1)\) has square \(2B\).
Its strict transform in the successive charts satisfies \(z/y^j=y^{B-j}\), with the reciprocal calculation at infinity.
Each of the \(2B\) smooth centres subtracts one from the square, giving \(L^2=0\) on \(T\).
The graph meets each last exceptional line transversely at coordinate one away from crossings, also for \(B=1\).
Each earlier exceptional line is blown up once more, so the strict squares on a side are \(-2,\ldots,-2,-1\), with consecutive intersections one.
The total transform \(\eta_i\) is the sum from the \(i\)-th line through the last, giving \(\eta_i\eta_j=-\delta_{ij}\) and \(L\eta_i=1\).

Gro03 XII preserves normality, finiteness, étaleness and the dense open under analytification.
On each connected neighbourhood used here the complement of the deleted divisor is connected.
Every component of the restricted normal cover is open and closed, meets the inverse image of that complement by density and maps onto the complement by openness there and finiteness.
This checks the dominance condition in XII 5.0.
At the boundary the monomial times unit hypothesis excludes any other branch locus nearby.
There and at transverse smooth discriminant crossings take coordinates with divisor \(u=0\) and graph \(v=0\).
The bidisc with \(u=0\) deleted has fundamental group \(\mathbb Z\), so each connected cover has the model \((u',v)\mapsto((u')^e,v)\).
XII 5.3 extends the identification with the disjoint union of the normal models uniquely.
Thus \(v=0\) pulls back smoothly even for repeated discriminant factors, and all intersections of the two parts lie over \(\Sigma\).

Over the blown up bidisc at the first corner, deleting the total boundary gives back the bidisc with both axes removed.
Extend the given trivial sheet by the identity and the remaining cover, if present, by XII 5.4, whose additional exceptional analytic set can be empty because the remaining cover is étale there.
Full faithfulness in XII 5.3 identifies that union with the actual normalization.
Each compact copy \(E_i\) of \(\eta_i\) is algebraic by XII 4.4–4.5 applied to its coherent ideal on the proper surface.
Equivalently the sheet picks out whole algebraic components over each exceptional line by XII 2.4.
The sheet is smooth, so these divisors are Cartier, and \(\pi^*\eta_i-E_i\) misses every \(E_j\).
Their union meets \(D_L\) at just one smooth point, assigned to \(P_2\).
Consequently \(E_iP_1=0\), \(\pi_*E_i=\eta_i\) and \(E_iE_j=-\delta_{ij}\).
No choice of a second sheet at infinity enters the estimate.

### Numerical pullback and the two bounds

Use a projective resolution \(p:\widehat S\to S\) which is an isomorphism over the smooth locus.
For one exceptional fibre with intersection matrix \(G\), multiply its rows and columns by the positive orders of a general hyperplane through the centre.
The new column sums are nonpositive by orthogonality of the pullback and at least one is negative since the strict transform meets the fibre.
The quadratic form is the sum of these column sums times the corresponding squares minus the sum of the off-diagonal weights times squared differences over unordered pairs.
Connectedness of the fibre by Stein factorization over the normal surface gives negative definiteness as in Mum61 §I.
Different fibres are orthogonal.

Mum61 §II(b) defines \(A^\#\) by adding exceptional coefficients \(x\) to the strict transform to make it orthogonal to every contracted curve.
For effective \(A\), the equations give \(Mx\ge0\) with \(M=-G\) positive definite and off-diagonal entries nonpositive.
Writing \(x=x_+-x_-\) gives \(0\le x_-^tMx\le-x_-^tMx_-\), so \(x\ge0\).
In Mum61 p. 17(ii) the last inference for strict positivity presupposes a nonzero common ratio.
If the ratio vanishes, all corrections vanish, impossible for an effective curve through the centre since its strict transform meets the fibre.
For a divisor missing the centre the correction there is zero.
ND26 needs only the proved nonnegativity.
Pairing the numerical pullback of one divisor with the strict transform of the other now gives nonnegative local contributions for effective divisors meeting properly.

Cartier pullback already satisfies orthogonality.
Its intersection with a curve is the degree of the restricted line bundle on the curve's normalization, giving zero on contracted curves and multiplication by the field degree on dominating curves.
With \(\pi_*P_1=kL\), this gives \(D_L^2=dL^2=0\), \(D_LP_1=0\), \(D_LE_i=1\), \(D_L\pi^*\eta_i=d\), \((\pi^*\eta_i)P_1=k\), \(E_i\pi^*\eta_j=-\delta_{ij}\) and \(\pi^*\eta_i\cdot\pi^*\eta_j=-d\delta_{ij}\).
Hence \(A_i=dE_i-\pi^*\eta_i\) satisfies \(D_LA_i=0\), \(A_iP_1=-k\) and \(A_iA_j=(-d^2+2d-d)\delta_{ij}\).

On the resolution \(D=p^*D_L\) is nonzero effective, so \(HD>0\) for ample \(H\).
For \(XD=0\), subtracting \((HX/HD)D\) preserves the square and makes the class orthogonal to \(H\).
The ample Hodge inequality applies after clearing denominators.
I also checked U004's derivation for an integral class \(Y\) with \(HY=0\).
If \(Y^2>0\), then \(H'=Y+aH\) is ample for large \(a\), and \((K_{\widehat S}-nY)H'<0\) for large \(n\).
Duality gives \(h^2(nY)=0\), and surface Riemann–Roch gives \(\chi(nY)=n^2Y^2/2+O(n)>0\).
A section would give a nonzero effective divisor since \(nY\) has positive square, contradicting \(HY=0\).
Applying the inequality to \(P_1^\#-k\sum_i p^*A_i/[d(d-1)]\) gives
\[
 0\ge P_1^2+\frac{Bk^2}{d(d-1)},\qquad
 P_1P_2=-P_1^2\ge\frac{Bk^2}{d(d-1)}.
\]

On the inverse image of the torus the integral root and Laurent coefficients make \(f_2(y,Z)\) regular, and degree less than \(d\) ensures it is nonzero in the surface field.
Its divisor contains \(P_2\) and misses the generic points of \(P_1\) by separability.
Thus adding the effective difference to \(P_2\) can only increase the local intersections with \(P_1\).
For the principal divisor the pullback is ordinary, and on each integral strict transform the local length modulo \(f_2\) is the sum of orders on the normalized branches.
Indeed The26b, 02MJ, first applies to the finite normalization with unchanged fraction field and then to each normalized component finite over \(L\).
The branch set agrees with that of the original curve by birationality.
The residue degrees are one, with no additional ramification multiplier.
The product of the norms in the factors of \(\mathbb C(y)[Z]/(f_1)\) is \(\operatorname{Res}_Z(f_1,f_2)\).
Its order at \(t\ne0\) is at most half the graph discriminant order by the product formula and regularity of both factor discriminants.
Summing over \(\Sigma\) and using \(k\ge1\) thus gives the necessary bound (5.2) for reducibility,
\[
 \frac{B}{d(d-1)}\le \frac12\sum_{t\in\Sigma}\operatorname{ord}_t\Delta_0(y,y^B).
\]

### The induction and the contact count

On pp. 35–36 take \(m,d\ge2\), \(H=D^{20m^3}\) and \(R=m!(4D^2)^{m-1}\).
The discriminant has exponent bound \(2dD\), so the order of its exponents against \(c\) is strict.
The corresponding weak inequalities and the signs of \(c\) place \(c\) inside a full-dimensional pointed rational cone.
The active rows at each ray have norm at most \(4D^2\), so minors bound primitive rays by \(R\).
Eliminating dependencies gives a positive combination of independent rays.
Any \(k<m\) of them admit a nonzero normal of norm at most \(k!R^k\) by minors, impossible since \(m!R^{m-1}\le H\).
Indeed \(m!\le D^{m^2}\) and \(4D^2\le D^4\) give exponent at most \(m^3+4(m-1)^2\) for that bound and also give \(mD^2R\le H\).

For the resulting matrix \(V\), the positive integral column \(w=|\det V|V^{-1}c\) satisfies \(\nu(w)\ge\nu(c)/H>H^{4C_{m-1}+2m+9}\) by the same cofactor bound.
The first and last discriminant exponents become coordinatewise extremal under \(V^t\) and remain unique there by injectivity.
This gives a monomial times a unit at both corners.
Put \(Q(Y,Z)=P(Y^V,Z)\) and permute so \(w=(w',B)\) with \(B=\|w\|_\infty\).
For every \(1\le j\le d\), the base exponents of \(Q(Y^j,Z)\) have norm at most \(mD^2R\).
For every nonsingular \(L\) on the first \(m-1\) variables the matrix \(V\operatorname{diag}(jL,j)\) is nonsingular.
Hence (5.1) supplies the required irreducibility over \(\mathbb C(z)\) with those variables free.
Since \(\nu(w')\ge\nu(w)>(2H)^{2C_{m-1}+4}\), Lemma 5.2 in dimension \(m-1\) proves irreducibility of every \(P_j=Q(y^{jw'},z^j,Z)\).
Positivity preserves the corner units.
A monodromy orbit for \(P_1\) on the bidisc minus its axes has size \(j\le d\), so its stabilizer in \(\mathbb Z^2\) contains \(j\mathbb Z^2\).
The \(j\)-th powers thus give trivial sheets for \(P_j\) on that open set, and XII 5.3–5.4 gives the required sheet across the axes.
A splitting on \(t^c\) persists by the powers \(|\det V|\) and \(j\) on the graph of this \(P_j\).

Take the squarefree part \(A_0\) of \(\Delta_j=\operatorname{disc}_Z Q(Y^j,Z)\) in the original \(m\) variables.
Both have degree at most \(4mdH\le H^2\) after removing monomials by additivity of widths, so their terms stay distinct on \(t^w\).
In particular the graph discriminant is nonzero.
A simple zero of \(A_0(t^w)\) forces \(A_0(y^{w'},z)=0\) to be smooth and transverse to the graph there, even if this pullback has repeated components elsewhere.
Thus every contact satisfies \(A_0(t^w)=(D_wA_0)(t^w)=0\) as in (5.5), with \(D_w=\sum_i w_iY_i\partial_{Y_i}\).
A unit gives no contacts.
Any common prime \(U\) of \(A_0,D_wA_0\) divides \(D_wU\) by squarefreeness.
Newton polytope inclusion forces \(D_wU=\lambda U\), allowing zero, so two distinct terms of \(U\) would give a relation of norm at most \(H^2\).
This contradiction gives codimension at least two in the torus.

For \(g=\gcd(w_i)\) the saturated relation lattice has covolume \(\|w/g\|_2\) by completing its basis with a column pairing to one with \(w/g\).
A reduced basis exists by minimizing the product of the positive integral Gram determinants of all prefixes, then size reducing without changing them.
An adjacent violation of the reduction condition would strictly decrease one prefix determinant by swapping the two vectors.
I verified LLL82, Proposition (1.6), including the exact inequality (1.8) on PDF p. 3.
Applied in the Euclidean span before sorting the sup lengths, it gives
\[
 \nu(w)\le L_1\le\cdots\le L_{m-1},\qquad
 \prod_i L_i\le 2^{(m-1)(m-2)/4}\sqrt m\, B/g .
\]
The basis binomials cut out exactly the subtorus by saturation, with \(g\) preimages per point.
The initial common locus has degree at most \(H^4\) and a proper cut costs at most \(mL_i\) by hypersurface Bézout on projective closures, discarding the boundary.
Indeed the Hilbert polynomial difference for a nonzero degree-\(b\) equation on an integral positive-dimensional component gives degree \(b\) times its degree.
A contained component costs nothing.
The final intersection is finite, and fixing the indices of successive dimension drops bounds the sum of degrees by the product of those costs times \(H^4\).
At most \(m-2\) drops occur, so
\[
 |\Sigma|\le g\,2^{m-1}H^4m^{m-2}\prod_{i=2}^{m-1}L_i
 \le H^5B/\nu(w).
\]
The empty product covers \(m=2\), and \(2^{m-1+(m-1)(m-2)/4}m^{m-2}\sqrt m\le H\).
The Vandermonde matrix of the Euler derivatives bounds each order at a nonzero point strictly below the term count, at most \((4dH+1)^m\le H^{2m}\).
Equation (5.2) would imply \(\nu(w)\le d(d-1)H^{2m+5}/2<H^{2m+7}\), contradicting the cofactor estimate.

### Simultaneous covers and their use

On p. 37 fix \(s\ge2,\rho>0\), \(\rho'=\min(\rho/2,1/(8s))\), \(0<\gamma<\rho'/[100(C_s+1)]\) and \(\delta=\gamma/(4s)\).
Assume \(A=\|w\|_\infty=N^{1+o(1)}\), \(\nu(w)\ge N^\rho\), and full affine rank and support differences bounded by \(R_N=N^{o(1)}\) for \(G\).
The characteristic-zero field and \(G\) may vary, with irreducibility on every full-rank lattice containing \(w\).
The box argument for multiples of \(w/A\) gives \(1\le M\le N^\gamma\) with \(\|Mw/A-c\|_\infty\le2N^{-4\delta}\), and an extremal coordinate forces \(\|c\|_\infty=M\).
For \(B\) between \(A/M\) and \(A/M+X\), \(X=N^{1-2\gamma-3\delta}\), one has \(B\sim A/M\) and
\[
 \|w-Bc\|_\infty/B\le2N^{-4\delta}+N^{-3\delta+o(1)},\qquad
 N^\delta M=o(BN^{-2\delta}).
\]
For \(1\le q\le N^\delta\), put \(a_q=B\bmod q\), \(r=w-Bc\), \(r_q=r+a_qc\).
For each integral \(v\) with \(0<\|v\|_\infty\le N^{\rho'}\), the nonzero \(v^tw\) must equal \(q\lfloor B/q\rfloor v^tc\) to produce a relation on \(r_q\).
This excludes at most \(q\) integers, including none when \(v^tc=0\).
The total \(O_s(N^{s\rho'+2\delta})=o(X)\) leaves one \(B\) for all \(q\), with \(\|r\|_\infty\le BN^{-2\delta}\), \(\|r_q\|_\infty\le2BN^{-2\delta}\) and \(\nu(r_q)\ge N^{\rho'}\).
A two-coordinate normal of \(c\) has norm at most \(M\), excluding dependence with \(r_q\).

Shift by a minimizing support exponent for \(u^tc\) in \(G(YZ^{qc})\).
Its \(Z\)-width \(d=q\,\operatorname{width}_c(G)\) lies between one and \(sqMR_N\).
The extreme coefficients survive at \(Y=x^{r_q}\), and the monic replacement has degree and exponent bound \(D=\lceil N^{2\gamma}\rceil\) since \(dR_N\le N^{\gamma+\delta+o(1)}\).
For any full-rank \(L\) whose lattice contains \(r_q\), the image of \([L,qc]\) contains \(w=r_q+\lfloor B/q\rfloor qc\).
Lifting a basis of this free image and adjoining a generator of the kernel gives a unimodular change to a basis matrix with one unused variable.
Irreducibility survives adjoining the Laurent variable, and positive \(Z\)-width prevents inversion on localization to \(K(Y)\).
The shift leaves nonzero constant term, so irreducibility holds in the polynomial ring too.
Use \(L\mathbb Z^s=d\mathbb Z^s+\mathbb Zr_q\) in Lemma 5.2 since \(2\gamma(2C_s+4)<\rho'\).
Undoing the monic replacement proves irreducibility of \(G(x^{r_q}Z^{qc})\) in \(K(x)[Z^{\pm1}]\) for every \(q\) on the same source plane, even with finite kernel.
The degree and lattice can depend on \(q\) while \(r,c,B\) are fixed.

### The interface with §7

On pp. 38 and 41–42 take a fixed number field \(K\) and a fixed irreducible Laurent polynomial \(F\) of full affine rank \(n\ge2\) as in §7.1.
In Lemma 7.4 write \(a=Vw=g a_*\) with \(a_*\) primitive, \(g>0\), \(N_*=\|a_*\|_\infty\) and \(\nu(a)\to\infty\).
The columns of \(V\) form a basis of a saturated rank-\(s\) lattice with \(s\ge2\) and \(\|V\|_\infty\le N_*^{o(1)}\).
Here \(F_V^\circ\) removes all geometric torsion factors with multiplicities from \(F(X^V)\) and is assumed irreducible over \(K\) under every full-rank lattice containing \(w\).
For \(g\le(\log N_*)^4\), \(N=\|a\|_\infty=N_*^{1+o(1)}\).
Lemma 7.2 supplies full rank of \(G=F_V^\circ\) since \(\nu(V)\ge\nu(a)\), and coordinate widths are bounded by those of \(F_V\), hence by \(O_F(\|V\|_\infty)\).
A maximal minor gives a left inverse of subpower size, so \(\|w\|_\infty=N^{1+o(1)}\) and the given \(\nu(w)\ge N_*^\rho\) permits exponent \(\rho/2\) in Theorem 6.1.

The primitive part \(J_0\) in \(y\) of \(G(x^r y^c)\) divides \(J=F(x^{Vr}y^{Vc})\) in \(K[x,y]\) after monomial removal by additivity of minima.
The \(x\)-content is a unit over \(K(x)\) in (6.2).
The substitution \(y=x^{a_q}z^q\) sends distinct powers \(i\) to distinct \(qi\) and multiplies each coefficient by a Laurent unit.
Primitivity survives, giving (4.2) by Gauss's lemma.
No factor vanishes identically on the graph because the fixed terms of \(F\) have distinct weights against \(a\) eventually.
Removed torsion factors specialize to units or torsion factors.
A nontorsion root \(\beta\ne0\) of the content would make \(J(\beta,y)\) identically zero.
Full rank and \(Vc\ne0\) give at least two weight classes, each a proper subsum vanishing at \(\beta^a\) by setting \(y=\beta^B\).
Any such subsum divisible by \(F\) would have a quotient of zero coordinate widths, hence the same term count as \(F\), which is impossible.

I checked AAS25 v2, Théorème 1.2 and (1.1), at statement and applicability depth.
Coprimality excludes a common geometric divisor by multiplying normalized conjugate factors.
The union of conjugate common loci thus has codimension at least two if nonempty.
Products choosing one equation per conjugate system cut out this union.
Taking their coefficient traces against a rational basis of a finite normal field of definition and clearing denominators preserves that locus by Galois stability and nondegeneracy of trace.
For each of finitely many fixed subsums the theorem gives a bounded nonzero character annihilating \(a\), even for nonprimitive \(a\), contradicting \(\nu(a)\to\infty\).
Thus \(J_0(T,T^B)^\circ=F_a^\circ\) up to units.

For \(n_0=\deg_y J_0>0\), \(m_0=\deg_y J\) and \(L=\max(1,\deg_x J)\), (6.1) gives \(L\le BN^{-\delta}=o(N)\) eventually.
Distinct graph exponents give \(h_1(J)=h_1(F)\) and \(m_0B\le\operatorname{width}(F_a)+L\).
Conversely Lemma 7.2 gives \(N\ll_{K,F}\operatorname{width}(F_a^\circ)\le n_0B+L\).
Hence \(N_4=n_0B\asymp N\), and \(\sigma=\delta/2\) gives \(L\le BN_4^{-\sigma}\) and \(N_4^{\sigma/1000}\le N^\delta\).
A splitting supplies a squarefree irreducible factor of degree \(d\le(N_4+L)/2\) with nonzero constant term.
The normalized lower bound (7.1) transfers because \(\log N_4=\log N_*+O(\log\log N_*)\).
Thus (4.3) would give \(d\sim N_4\), a contradiction.

Saturation gives \(w/g\) integral, and each lattice containing \(tw/g\) for \(t\mid g\) contains \(w\).
The relation length is unchanged.
Choosing a sequence of failing small divisors if necessary gives uniformity for \(t\le(\log N_*)^4\), allowing a new plane for each \(t\).
On pp. 43–44 the rank-one call inherits compatibility from \(b\in\mathbb Zw\), with (7.2) measured against the primitive size independently of the multiple.
In the other call \(Wd\equiv b\bmod e\) allows adjoining \(e\mathbb Z^s\) and applying Lemma 7.1.
The grid exclusions in (7.3) cost \(O(H^r e/Z+M^{rA}(e/Z+H^{-1/2}))=o(1)\) with the parameters there.
A relation on \(Wd\) of norm below \(M^\tau\) would pull back by \(W^t\) to a nonzero relation on \(d\) by (7.2), of norm at most \(sM^{A+\tau}<H\) in violation of (7.3).
Together (7.4), \(\nu(Wd)\ge M^\tau\), \(M^{\tau-o(1)}\le N_*'\le M^{O(1)}\) and \(\|V\|_\infty\le M^{o(1)}\) give precisely the needed growth conditions.
Divergence of \(\nu(a)\) alone would not supply the power hypothesis of §6.

### Evidence limits

I used standard complex surface resolution, Stein factorization, intersection theory on smooth varieties, duality and Riemann–Roch at their stated applications.
I checked the geometric deductions in U004, including the ample inequality and the hypersurface degree calculation, without consulting the private Vak25 copy, Hartshorne [27] or online-only Stacks pages.
These limits leave those exact references unchecked here.
The internal power argument supplies the use attributed to [59].
I did not audit the proof of AAS25, the separate proofs of Theorems 3.1 and 4.1, (4.4), (7.1), Lemmas 7.1–7.3, the large-divisor binomial and height argument or the rest of the rank induction.
No formal verification, later edition or separate errata were inspected.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [U004](../literature/ND26/Yin_U004.md#nd26-u004) | Scope of the rolling inspection at the digest above. |
| [Finding](#finding) | [Scope](../literature/ND26/Yin_U004.md#nd26-u004-scope) | Edition, limits and conclusions compared after initial findings. |
| [Finding](#finding) | [Bertini](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | Theorem 5.1, translates, character bound and monic replacement. |
| [Finding](#finding) | [Descent](../literature/ND26/Yin_U004.md#nd26-u004-descent) | Lemma 5.2, both directions, power test and field transfer. |
| [Finding](#finding) | [Graph](../literature/ND26/Yin_U004.md#nd26-u004-surface) | Lemma 5.3 hypotheses, blowups and total transforms. |
| [Finding](#finding) | [Local covers](../literature/ND26/Yin_U004.md#nd26-u004-local) | Components, boundary, transverse fibres and sheet. |
| [Finding](#finding) | [Intersections](../literature/ND26/Yin_U004.md#nd26-u004-pairing) | Numerical pullback, both estimates and resultant. |
| [Finding](#finding) | [Induction](../literature/ND26/Yin_U004.md#nd26-u004-induction) | Cone, lower dimension and choice of power. |
| [Finding](#finding) | [Contacts](../literature/ND26/Yin_U004.md#nd26-u004-count) | Derivative, degree, lattice lengths and multiplicities. |
| [Finding](#finding) | [Plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | Theorem 6.1 and the simultaneous exclusions. |
| [Finding](#finding) | [Covers](../literature/ND26/Yin_U004.md#nd26-u004-covers) | Widths, image lattice and uniform specialization. |
| [Finding](#finding) | [Application](../literature/ND26/Yin_U004.md#nd26-u004-application) | Lemma 7.4 hypotheses and change of size. |
| [Finding](#finding) | [Content](../literature/ND26/Yin_U004.md#nd26-u004-content) | Primitivity, fixed subsums and torsion removal. |
| [Finding](#finding) | [Sizes](../literature/ND26/Yin_U004.md#nd26-u004-size) | Conditional matching to (4.1)–(4.3) using (7.1). |
| [Finding](#finding) | [Divisors](../literature/ND26/Yin_U004.md#nd26-u004-gcd) | Small divisors and the two conditional calls from §7.5. |
| [Finding](#finding) | [Evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Geometric support at the stated inspection depths. |
| [Finding](#finding) | [Normalization](../literature/ND26/Yin_U004.md#nd26-u004-normalization) | Finite closure, étale locus and analytification. |
| [Finding](#finding) | [Extension](../literature/ND26/Yin_U004.md#nd26-u004-extension) | Dominance, existence, uniqueness and algebraicity. |
| [Finding](#finding) | [Resolution](../literature/ND26/Yin_U004.md#nd26-u004-resolution) | Exceptional matrix, zero case and numerical transform. |
| [Finding](#finding) | [Orders](../literature/ND26/Yin_U004.md#nd26-u004-orders) | Local lengths and the two norm applications. |
| [Finding](#finding) | [Hodge](../literature/ND26/Yin_U004.md#nd26-u004-hodge) | Ample inequality, projection and isotropic class. |
| [Finding](#finding) | [Degrees](../literature/ND26/Yin_U004.md#nd26-u004-degree) | Point blowups and hypersurface sections. |
| [Finding](#finding) | [Other inputs](../literature/ND26/Yin_U004.md#nd26-u004-other-inputs) | Lattice citation, internal power test and fixed pair use. |
| [Finding](#finding) | [ND26 p. 2](../../literature/pdf/ND26--hexagon-v1.pdf#page=2) | §1.1 conventions on characters, units, rank and torsion. |
| [Finding](#finding) | [ND26 p. 31](../../literature/pdf/ND26--hexagon-v1.pdf#page=31) | Theorem 5.1, (5.1) and reductions on pp. 31–32. |
| [Finding](#finding) | [ND26 p. 32](../../literature/pdf/ND26--hexagon-v1.pdf#page=32) | Lemma 5.2 and proof through p. 33. |
| [Finding](#finding) | [ND26 p. 33](../../literature/pdf/ND26--hexagon-v1.pdf#page=33) | Lemma 5.3, Figure 3 and proof of (5.2)–(5.3) through p. 35. |
| [Finding](#finding) | [ND26 p. 35](../../literature/pdf/ND26--hexagon-v1.pdf#page=35) | §5.3 through p. 36, including (5.4)–(5.5). |
| [Finding](#finding) | [ND26 p. 36](../../literature/pdf/ND26--hexagon-v1.pdf#page=36) | §6 through p. 37, Theorem 6.1 and proof of (6.1)–(6.2). |
| [Finding](#finding) | [ND26 p. 38](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | §7.1 fixed-pair use and (7.1) as input. |
| [Finding](#finding) | [ND26 p. 39](../../literature/pdf/ND26--hexagon-v1.pdf#page=39) | Lemma 7.1 statement for lattice enlargement. |
| [Finding](#finding) | [ND26 p. 40](../../literature/pdf/ND26--hexagon-v1.pdf#page=40) | Lemma 7.2 statement for rank and widths. |
| [Finding](#finding) | [ND26 p. 41](../../literature/pdf/ND26--hexagon-v1.pdf#page=41) | Lemma 7.4 through p. 42, plane, content, sizes and small divisors. |
| [Finding](#finding) | [ND26 p. 43](../../literature/pdf/ND26--hexagon-v1.pdf#page=43) | §7.5 calls through p. 44 using (7.2)–(7.4). |
| [Finding](#finding) | [ND26 p. 11](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | Theorem 3.1 statement only for the primitive size in (7.1). |
| [Finding](#finding) | [ND26 p. 21](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | Theorem 4.1 normalizations and hypotheses, (4.1)–(4.4) through p. 22. |
| [Finding](#finding) | [ND26 p. 46](../../literature/pdf/ND26--hexagon-v1.pdf#page=46) | Identification of [26], [27], [33] and [37]. |
| [Finding](#finding) | [Gro03 XII](../../literature/pdf/Gro03--arxiv-v2.pdf#page=257) | arXiv math/0206203v2, pp. 241–245, §§1.2, 2.1–2.4, 2.6, 3.1(iii), 3.2(vi) on analytic comparison. |
| [Finding](#finding) | [Gro03 XII](../../literature/pdf/Gro03--arxiv-v2.pdf#page=265) | Printed pp. 249–251, 4.4–4.5 on ideals and 5.0 on components. |
| [Finding](#finding) | [Gro03 XII](../../literature/pdf/Gro03--arxiv-v2.pdf#page=270) | Printed pp. 254–256, 5.3–5.5 on finite normal covers and the étale hypothesis. |
| [Finding](#finding) | [Mum61 §I](../../literature/pdf/Mum61.pdf#page=3) | Printed p. 6, resolution and definiteness argument. |
| [Finding](#finding) | [Mum61 §II(b)](../../literature/pdf/Mum61.pdf#page=14) | Printed pp. 17–18, pullback equations, local sums and properties (i)–(ii). |
| [Finding](#finding) | [The26b algebra](../../literature/pdf/The26b--algebra-20261002.pdf#page=292) | Revision ed88ff78, p. 292, 02MC and 02MD on lengths. |
| [Finding](#finding) | [The26b algebra](../../literature/pdf/The26b--algebra-20261002.pdf#page=295) | P. 295, 02MJ, norm and residue degrees. |
| [Finding](#finding) | [The26b algebra](../../literature/pdf/The26b--algebra-20261002.pdf#page=387) | P. 387, 00UB and 00UC(1) on standard étale maps. |
| [Finding](#finding) | [The26b algebra](../../literature/pdf/The26b--algebra-20261002.pdf#page=396) | P. 396, 03GE on étale base change of integral closure. |
| [Finding](#finding) | [The26b algebra](../../literature/pdf/The26b--algebra-20261002.pdf#page=442) | P. 442, 032L on finite integral closure. |
| [Finding](#finding) | [LLL82](../../literature/pdf/LLL82.pdf#page=2) | Scan PDF pp. 2–3, (1.4)–(1.8) including the product bound and proof. |
| [Finding](#finding) | [AAS25](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) | arXiv 2502.10549v2, p. 2, Théorème 1.2 and (1.1) for fixed systems. |
| [Finding](#finding) | [LLL82 U001](../literature/LLL82/Yin_U001.md#reduction) | Reduction conditions and derivation of (1.7). |
| [Finding](#finding) | [AAS25 U001](../literature/AAS25/Yin_U001.md#aas25-u001) | Fixed-system consequence of (1.1). |
| [Finding](#finding) | [AAS25 U001](../literature/AAS25/Yin_U001.md#number-field) | Conjugate loci and trace descent for fixed pairs. |
