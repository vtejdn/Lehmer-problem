---
author: Yin
---

# Products from two inverse images when the exponents have an irrational limiting ratio

<a id="origin"></a>
## Two powers outside the small height estimate

On 1 January 2027 UTC I revised this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
In [S90](../strategies/Yin_S_G0090.md#mechanism) the strategy delegate suggested a trinomial whose interior exponent divided by its degree tends to \(\sqrt2-1\).
Even if the orbit product has very small height, two separate powers on one sheet could retain positive height.
I use the absolute values of those two powers and the simultaneous angular distribution of the remaining entries.
The argument treats every irrational limiting ratio in the open unit interval.
This version supersedes the [earlier argument](Yin_C_G1024_v2.md#angles) for the same statement.
After [R3250](../audits/reviews/Yin_R_G3250_v1.md#finding) and [R3251](../audits/reviews/Yin_R_G3251_v1.md#finding) I made the relation in (5) invariant under all embeddings and made the nontorsion restriction explicit also in the conclusion.

<a id="statement"></a>
## An exclusion at every irrational ratio

For integers \(b\ge3,\ 1\le a<b,\ r\ge1\) set
\[
  B(X)=X^b-X^a-1,\qquad B^*(X)=1-X^{b-a}-X^b,\qquad
  G(X)=X^{b+1}B(X)/B^*(X),\qquad N=r(2b+1)-2.
\]
Use any nonzero algebraic numbers \(x,y,u\) satisfying
\[
      B^*(x) B^*(y)\ne0,\qquad G(x)=G(y)=u,\qquad xy=u^r.            \tag{1}
\]
Coincident points are allowed.
We require the displayed denominators to be nonzero even if the two displayed polynomials have a common factor.
For \(f(z)=G(z^r)/z\) the product of two points in a cycle with these denominators gives (1) by taking \(x=z^r,\ y=w^r,\ u=zw\).
Conversely choose \(z^r=x\) and \(w=u/z\) in (1).
Then \(w^r=y\), \(f(z)=w\) and \(f(w)=z\).

For every irrational \(0<\rho<1\) there are an open interval \(I\) containing \(\rho\) and a constant \(c>0\) such that whenever \(a/b\in I\), every solution of (1) with \(u\) nontorsion satisfies
\[
            \boxed{\quad Nh(u)\ge c,\qquad m(P_u)\ge c .\quad}        \tag{2}
\]
Here \(h\) is the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) with local degrees, \(P_u\) the primitive integer minimal polynomial with positive leading coefficient and \(m(P_u)=[\mathbb Q(u):\mathbb Q]h(u)\) the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), including the logarithm of the leading coefficient.
We use natural logarithms and count every complex embedding.
The total measure implication uses the [house theorem of Dimitrov](../audits/literature/Smy08/Yin_U001.md#smy08-house) at the cited statement scope.
Neither inequality assumes the spectral height theorem.

<a id="radial"></a>
## Finite places and uniform radial bounds

All three elements of (1) are units.
At a finite place suppose \(|u|>1\), and take the larger modulus \(R\) of the two arguments.
Then \(R\ge|u|^{r/2}>1\).
At that argument the leading monomial dominates in each polynomial, giving \(|u|=R^{b+1}\), impossible since \(r(b+1)>2\).
Inversion of all three elements preserves (1) by the reversal identity for \(B^*\) and the nonzero values.
Thus \(|u|=1\), and the same leading term comparison excludes \(R>1\) in that case too.
Since the product has modulus one, both arguments are units at this place.

Fix \(0<\eta<1\) and suppose \(a/b\le1-\eta\).
At every complex embedding we have
\[
       b|\log|x||,\ b|\log|y||,\ br|\log|u||\le C_\eta              \tag{3}
\]
for a constant independent of all three integer parameters.
Indeed invert if necessary to have \(|u|\ge1\), so \(R=\max(|x|,|y|)\ge1\).
If \(R^b\) exceeds a sufficiently large constant depending only on \(\eta\), the numerator \(B\) at the larger argument has modulus at least \(R^b/2\) by \(R^a\le(R^b)^{1-\eta}\).
The denominator has modulus at most \(3R^b\).
Thus \(R^{b+1}/6\le|u|\le R^{2/r}\), giving \((b-1)\log R\le\log6\).
The remaining range has \(b\log R\) bounded by construction, and the smaller modulus is at least \(1/R\).
This gives (3) after increasing the constant.

<a id="powers"></a>
## A sequence with a small product

If the first inequality of (2) fails in every neighborhood with every positive constant, take a sequence of nontorsion products with
\[
               a/b\to\rho,\qquad Nh(u)\to0 .
\]
Then \(b\to\infty\), \(br h(u)\to0\), and (3) holds with a fixed \(\eta>0\) on a tail.
Define
\[
 Z=x^b,\quad W=x^a,\quad T=u^{br},\quad S=u^{ar},
 \quad U=u/x,\quad V=u/y,\quad A=UV=u^{2-r}.
\]
Thus \(y^b=T/Z,\ y^a=S/W\).
The elements \(T,S,U,V,A\) have heights tending to zero by (3), the unit property and the height rules for products and powers.
The absolute values of \(Z,W\) are bounded above and away from zero at all embeddings.
The two equations in (1) read
\[
  F_U(Z,W)=0,\qquad F_V(T/Z,S/W)=0,\qquad
  F_c(Z,W)=Z-c/Z-W+c/W+c-1 .                                        \tag{4}
\]
For example \(G(x)=x Z(Z-W-1)/(1-Z/W-Z)\).
Multiplication by the denominator and division by \(x Z\) gives the first identity.

The height of \(Z\) cannot tend to zero on any subsequence.
Otherwise \(h(W)=a h(Z)/b\to0\) and the same applies to the two powers of \(y\).
Every term of either equation in (4) then has height tending to zero.
Partition the six signed terms of each equation into minimal vanishing subsums.
By [C904 v271, (2)](Yin_C_G0904_v271.md#statement) over \(\mathbb Q\), every quotient within each subsum has bounded degree since the length is at most six and all quotient heights tend to zero.
These quotients must eventually be roots of unity.
Indeed at bounded degree a bound on total measure bounds the coefficients by the root formula and the binomial theorem, leaving finitely many minimal polynomials.
Height zero for a nonzero number then gives torsion by the [zero measure characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Give the group generated by \(u,x,y\) a real additive weight with weight one on \(u\) and zero on torsion.
For example take any embedding where \(|u|\ne1\) and divide logarithmic moduli by \(\log|u|\) there, possible since the unit \(u\) is nontorsion.
Every weight within each equation of (4) must occur at least twice.
Exchange \(x,y\) for this weight argument if necessary and let the weight \(s\) of \(x\) be at least \(r/2\).
Then \(bs\) is strictly larger than each of
\(1-(b+1)s,\ as,\ 1-(a+1)s,\ 1-s,\ 0\).
The unique largest term contradicts the preceding consequence.
Hence \(h(Z)\) is bounded away from zero on a tail.
The same is true for \(h(T/Z)\), since \(h(T)\to0\).

<a id="angles"></a>
## Independent phases or one additional relation

For a nonzero complex number write \(\operatorname{ph}(z)=z/|z|\).
We use uniform averages over the embeddings of a number field containing the entries at each stage.
Averages for an individual number give equal weights to its conjugates by extension of embeddings.
Whenever a tuple of fixed length has heights tending to zero and every nonconstant fixed Laurent monomial on it has degree tending to infinity, the tuple of phases converges in distribution to product probability arclength on the torus.
Indeed every nonconstant Fourier coefficient tends to zero by [C904 v271, (3)](Yin_C_G0904_v271.md#phases) over \(\mathbb Q\) for the corresponding monomial.
For continuous functions the result follows by uniform approximation by trigonometric polynomials, as in the [torus argument of C904 v279](Yin_C_G0904_v279.md#relative).
One can convolve in each variable with the [Fejér kernel](../audits/literature/DTU17/readme.md#edition) of integral one.
Its mass outside any fixed arc about zero tends to zero by the squared geometric sum formula, so uniform continuity gives this approximation.

Pass to a subsequence on which \(r=2\) always or \(r\ne2\) always.
Put \(P=(T,S)\) in the first case, with \(A=1\), and \(P=(T,S,A)\) in the second.
Every fixed nonconstant monomial on \(P\) is eventually nontorsion.
Indeed its exponent on \(u\) is
\[
           r(bi+aj)+(2-r)k
\]
for fixed integers \(i,j,k\), with \(k=0\) in the first case.
If \(i,j\) are not both zero, division by \(br\) gives the nonzero limit \(i+\rho j\).
If only \(k\) is nonzero use \(r\ne2\).
Consequently its degree tends to infinity by the bounded degree argument above.
The phases of \(P\) therefore converge to product arclength.

There are two possibilities after another subsequence.
If every nonconstant fixed monomial on \((P,U)\) has degree tending to infinity, use \(P,U\) as the base coordinates on a torus, with \(V=A/U\).
Otherwise a fixed such monomial of bounded degree along a subsequence has values in a fixed finite set of roots of unity there, since the heights tend to zero.
Its exponent on \(U\) cannot be zero.
Choose a subsequence on which the root of unity is fixed and raise the monomial identity to its order.
All exponents are multiplied by that same positive integer.
Changing their signs together if necessary gives an exact relation
\[
                 U^q=T^i S^j A^k,\qquad q\ge1,                      \tag{5}
\]
with fixed integer exponents and coefficient one.
Use \(P\) alone as the base coordinates in this case, retaining (5) and \(V=A/U\).
In both cases the base phases tend in distribution to product arclength.
Individually the phases of \(U,V,T/S\) tend to arclength as well.
For \(T/S\) this was just proved.
If \(U\) or \(V\) were torsion infinitely often, the corresponding \(b\)-th power of \(x\) or \(y\) would have height \(b h(u)\to0\), already excluded.
Use again the bounded degree argument.

The bound on \(h(Z)\) from below and (3) give positive constants \(\gamma,\sigma\) such that at least a fraction \(\sigma\) of the embeddings have \(\log|Z|\ge\gamma\).
Indeed the positive part is bounded and its average is \(h(Z)\) by integrality.
Choose \(\delta>0\) sufficiently small.
By the individual phase limits, on a tail at least a fraction \(\sigma/2\) satisfy this lower bound and also
\[
      |\operatorname{ph}(U)-1|,\quad |\operatorname{ph}(V)-1|,\quad
      |\operatorname{ph}(T/S)-1| \ \ge\delta .
\]
This follows by bounding the indicators of three short arcs by continuous functions with arbitrarily small integrals.
The logarithmic absolute values of \(T,S,U,V,A\) tend to zero in probability, since their mean absolute values are twice the corresponding heights.
We can further require all five absolute logarithms to be \(o(1)\), keeping at least a fraction \(\sigma/3\), for instance by a threshold equal to the square root of the sum of those means plus \(1/b\).

<a id="compact"></a>
## The limiting set

Continue to write \(U,V,T,S,A,Z,W\) for the limiting entries in (4).
Take the compact set of base points and solutions of (4) subject to the following constraints.
All \(U,V,T,S,A\) have modulus one, \(A=UV\) and \(A=1\) in the case \(r=2\).
Include (5) in the second case of the base selection.
Indeed every embedding \(\iota\) on every retained sample satisfies
\[
  (\iota U)^q=(\iota T)^i(\iota S)^j(\iota A)^k
\]
in that case, so all limits satisfy this one equation.
Require
\[
 |U-1|,|V-1|,|T-S|\ge\delta,\qquad
       e^\gamma\le|Z|\le e^{C_\eta},\qquad |W|=|Z|^\rho .             \tag{6}
\]
The constraints are closed within a product of compact annuli.
The projection to the base torus has positive product arclength measure.
In fact the selected embeddings have base phases at distance tending uniformly to zero from that projection.
Otherwise a convergent subsequence of their entries would give a point of the compact set by (4), the exact relation when present and \(|W|=|Z|^{a/b}\) on the sequence.
For every \(\varepsilon>0\) test the convergence of base phases with a continuous function equal to one within distance \(\varepsilon\) of the projection, zero outside distance \(2\varepsilon\) and between zero and one everywhere.
The integral is at least \(\sigma/3\).
Letting \(\varepsilon\) decrease to zero proves the assertion.

<a id="finite"></a>
## Finitely many solutions at fixed parameters

For any fixed nonzero complex \(U\ne1\) the expression \(Z F_U(Z,W)\) is irreducible as a polynomial of degree two in \(Z\) over \(\mathbb C(W)\).
Its discriminant is
\[
               (W-U/W-(U-1))^2+4U .
\]
Its finite nonzero zeros arise at \(W-U/W=U-1\pm2\sqrt{-U}\).
For each of these two distinct right sides \(c\), the quadratic \(W^2-cW-U\) has a double root only for \(c=\pm2\sqrt{-U}\).
Both right sides cannot have this property since \(U\ne1\).
Thus the discriminant has a simple zero and is not a square.
The same reasoning works over the algebraic closure of a characteristic zero coefficient field of rational functions in one variable with \(U\ne0,1\).

In (4) the second equation multiplied by \(Z\) is also quadratic in \(Z\) with leading coefficient \(-V/T\).
Proportionality to the first over the field of rational functions in \(W\) would require \(S=T\) by comparing the coefficients of \(WZ\).
Thus the two are coprime under (6).
A Bézout identity in \(Z\) over that field, after clearing denominators, gives a nonzero polynomial in \(W\) vanishing on all solutions with both coordinates nonzero.
The use of the [polynomial Euclidean algorithm](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) here is over a field.
Exchanging \(Z,W\) gives the same conclusion for \(Z\).
Indeed interchanging them reverses the signs of the two differences \(Z-U/Z\) and \(W-U/W\) in their difference, so the irreducibility test uses \(1-U\) instead of \(U-1\) and proportionality still requires \(T=S\).
In particular both coordinates range over finite sets for fixed parameters.
Under (5) there are only finitely many choices of \(U\) above a fixed base point.

<a id="slices"></a>
## Irrationality along each coordinate circle

Fix all but one coordinate of the base torus.
We claim that the union of possible numbers \(M=|Z|^2\) above this entire circle in the compact set is finite.
In the free case each of \(U,V,T,S\) is a constant times an integral power of the circle parameter.
In case (5) write the varying parameter as \(v^q\), \(|v|=1\).
Then \(U\) is one of finitely many constants times an integral power of \(v\), by taking the \(q\)-th roots of the constant part of (5).
Treat each parametrization separately and also call the parameter in the free case \(v\).
If \(U=1\) or \(S=T\) identically, there is nothing to prove by (6).

Apply the preceding polynomial elimination over \(\mathbb C(v)\).
After clearing denominators it gives polynomial relations in \(Z\) and in \(W\) separately, with coefficients in \(\mathbb C[v]\), valid except possibly at finitely many values of \(v\).
If either polynomial has degree zero in the corresponding variable then only finitely many \(v\) can occur, which suffices by the fixed parameter result.
Otherwise divide by their leading coefficients.
The conjugated relations are obtained on the circle by conjugating the constants and substituting \(v^{-1}\) for \(v\).
This gives four monic relations over \(\mathbb C(v)\), one each for \(Z,W,\bar Z,\bar W\), outside another finite set.

Here are details showing that \(M=Z\bar Z\) and \(N'=W\bar W\) satisfy a common nonzero polynomial relation with constant coefficients.
Take four formal variables subject only to the separate monic relations.
Their quotient algebra over \(\mathbb C(v)\) has a finite basis of monomials with exponents below the corresponding degrees by successive monic division.
The matrices multiplying by the two products in that algebra have entries with a common nonzero polynomial denominator and numerators of bounded degree in \(v\).
For a positive integer \(m\), every product of at most \(m\) of those matrices applied to the coordinate vector of one has denominator dividing the \(m\)-th power of that denominator.
After bringing to this common denominator the numerator degrees are \(O(m)\), with a constant depending only on the slice.
The resulting vectors therefore span a space of dimension \(O(m)\) over \(\mathbb C\).
There are \((m+1)(m+2)/2\) monomials in two products of total degree at most \(m\).
Taking \(m\) large gives a nonzero polynomial \(P_0\in\mathbb C[X,Y]\) annihilating the two products.
Since this is an identity by monic reduction, it specializes at every allowed \(v\) off finitely many poles to give \(P_0(M,N')=0\).

Now \(N'=M^\rho\), and all exponents \(i+\rho j\) for distinct pairs of nonnegative integers are distinct.
The resulting nonzero sum of real powers of \(M>0\) with complex coefficients has finitely many zeros.
Take a nonzero real or imaginary part, divide by the lowest power and differentiate.
Induction on the number of terms and Rolle's theorem prove finiteness.
The finitely many exceptional values of \(v\) each give only finitely many additional \(M\).
This proves the claim on each coordinate circle.

<a id="constant"></a>
## One modulus on a set of positive measure

Let \(K(t)\) be the finite set of allowed \(M\) above a base point \(t\), and let \(k\) be the dimension of the base torus.
The graph of this set-valued map is compact by projection.
The event \(K(t)\ne\varnothing\) has positive probability for \(t\) chosen from product arclength.
We show that for some fixed \(M\) the event \(M\in K(t)\) has positive probability.

Duplicate the first \(j\) coordinates independently and consider all \(2^j\) points formed by choosing either value of each duplicated coordinate and keeping the remaining ones fixed.
Let \(E_j\) be the event that the sets \(K\) of all these points have a common member.
These are measurable events since each is the projection of a compact set of parameters and a common modulus.
We have just proved \(\Pr(E_0)>0\).
If \(\Pr(E_j)>0,\ j<k\), fix the already duplicated coordinates and the coordinates after \(j+1\).
For a positive measure set of these choices, a positive measure set of values of coordinate \(j+1\) has the property \(E_j\), by integration in that coordinate.
The possible common members along the slice form a finite set since one of the \(2^j\) points already has that property by the preceding argument.
Thus one member works on a set of positive conditional measure.
Two independent choices for the next coordinate have positive conditional probability of preserving that same member.
Integrating the measurable event \(E_{j+1}\) proves \(\Pr(E_{j+1})>0\).
This argument does not require making a measurable selection of the member.

At \(j=k\), the two opposite corners are independent uniform base points and their sets intersect with positive probability.
Fixing the first corner in the product integral and using the finiteness of its set gives the desired fixed \(M\).
We now have constants \(c=\sqrt M>1,\ e'=c^\rho>1\) such that
\[
                         |Z|=c,\qquad |W|=e'                         \tag{7}
\]
on solutions above a set of base points of positive measure.

<a id="rank"></a>
## Too few independent parameters at fixed moduli

Use the countable field \(K_0=\mathbb Q(c,e')\).
For such a solution, conjugate the first equation of (4), use \(\bar U=1/U,\ \bar Z=c^2/Z,\ \bar W=(e')^2/W\), and multiply by \(-U\).
This gives
\[
      Z/c^2-c^2U/Z-W/(e')^2+(e')^2 U/W+U-1=0.                       \tag{8}
\]
Together with \(F_U=0\), this makes both \(Z,W\) algebraic over \(K_0(U)\).
Indeed after multiplying by \(Z\) the two quadratics in \(Z\) cannot be proportional, since the nonzero term \(U-1\) in the coefficient of \(Z\) would give proportionality factor one but the leading coefficients differ.
The same elimination used at [fixed parameters](#finite) thus makes \(W\) algebraic and the first equation then makes \(Z\) algebraic.
The second equation of (4) has entries \(T/Z,S/W\) with respective moduli \(1/c,1/e'\).
The same reasoning applies to it since \(V\ne1\) and \(1/c\ne1\).
Thus \(T/Z,S/W\) are algebraic over \(K_0(V)\).

It follows that \(T,S,A\) are algebraic over \(K_0(U,V)\).
If \(r\ne2\) on the chosen subsequence, this makes the three base entries \(T,S,A\) algebraically dependent over \(K_0\).
If \(r=2\), we have \(V=1/U\), and the two entries \(T,S\) are algebraically dependent over \(K_0\).
For a direct verification, for \(s=2\) or \(1\) generators take the finite extension of their field obtained by adjoining the finitely many algebraic entries under consideration.
In a basis containing one, the multiplication matrices for the \(s+1\) entries have a common denominator in the generators, nonzero at their given values.
As in the [slice calculation](#slices), after clearing its \(m\)-th power the matrix products of length at most \(m\) applied to one have entries given by polynomials of degree \(O(m)\) in \(s\) generators.
They span a space of dimension \(O(m^s)\) over \(K_0\), whereas there are \(\binom{m+s+1}{s+1}\) monomials in the \(s+1\) entries.
This gives the nontrivial dependence even if the generators themselves satisfy relations.

There are only countably many nonzero polynomials over \(K_0\) in the indicated entries.
The zero set of each has product arclength zero, by induction in the number of variables and the finite zero set of a nonzero polynomial in one variable.
For the induction, exclude where a fixed nonzero coefficient polynomial vanishes before integrating in the last variable.
This also gives measure zero after adding the free \(U\) coordinate if present.
The positive measure conclusion of (7) is impossible.
This contradiction proves the height assertion of (2) for some neighborhood and positive constant.

<a id="total"></a>
## Passing to total measure and testing the boundary

Shrink the neighborhood if necessary to have \(a/b\le1-\eta\) for one fixed \(\eta>0\).
Then \(N/(br)\le3\), so (3) gives \(\log\max_\sigma|\sigma u|\le 3 C_\eta/N\).
A nontorsion unit cannot be rational, so its degree \(d_u\) exceeds one.
I use [Dimitrov, arXiv:1912.12545v1, Theorem 1 on p. 1](../literature/pdf/Dim19.pdf#page=1) as an established external result at the [checked statement and edition scope](../audits/literature/Smy08/Yin_U001.md#smy08-house) for its monic irreducible noncyclotomic polynomial.
This gives \((\log 2)/(4d_u)\le\log\max_\sigma|\sigma u|\).
I did not recheck the proof of that theorem.
It follows that \(d_u/N\ge(\log2)/(12 C_\eta)\).
Multiplication of the height bound by this constant proves the total measure assertion, after reducing \(c\) to work for both bounds.

The nonzero solution \(x=y=u=1\) in (1) is present for every pair of exponents and has measure zero.
There are also genuine positive cases with both exponents odd and \(r\) odd.
For \(s\ge1\) put \(v(s)=-G(-s)\).
Here \(B(-s)=-s^b+s^a-1<0\), \(B^*(-s)=1-s^{b-a}+s^b>0\) and \(b+1\) is even.
Consequently \(v\) is positive and continuous, \(v(1)=1\), and \(v(s)\sim s^{b+1}\) at infinity.
Put \(x(s)=v(s)^r/s\).
It equals one at the start and tends to infinity, so it has a last point with value one.
Thereafter \(x(s)\ge1\), where \(B^*\) has no zero.
At that last point \(-G(x(s))-v(s)<0\), since \(G(1)=1\).
At infinity \(-G(x(s))\sim x(s)^{b+1}\), which grows faster than \(v(s)\) since \((r(b+1)-1)(b+1)>b+1\).
The intermediate value theorem gives a zero on the final interval.
The equation is rational in \(s\) over the integers and not identically zero by the two signs.
At this algebraic \(s\) take \(x=x(s),\ y=-s,\ u=-v(s)\).
The two arguments are distinct, (1) holds since \(r\) is odd, and \(|u|^r=s x(s)>1\).
Odd \(a,b\) with \(a/b\) tending to any specified \(\rho\) exist by taking the nearest odd numerator at large odd denominators.

The proof above excludes every irrational interior limit for a sequence of nontorsion products \(u\) in (1) with \(Nh(u)\to0\).
For a rational limiting ratio the functions \(M^i(M^\rho)^j\) in the slice argument can satisfy exact polynomial relations and the base need not have the same dimension.
This leaves rational limiting ratios, the two endpoints and the general Lehmer problem undecided by this argument.

## Assessment history

### Decision irrational-ratio-bounds

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:42 |
| status | proved |
| reason | I accept (2) for the stated nontorsion products after R3254 and R3255. The corrected relation (5) has coefficient one, so the same equation holds for every embedding in the compact projection. The slice and positive measure arguments keep this relation even when the projection has several branches. Nontorsion is explicitly retained in the final exclusion. This resolves the qualifications in the earlier argument on the same statement. The total estimate uses the house theorem at its recorded statement scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1024 v3](#statement) | A uniform lower bound for the scaled height and total measure in a neighborhood of each irrational interior ratio. |
| argument | [Local estimates](#radial) | Inversion, units and the uniform radial bounds on a closed range away from one. |
| argument | [Two large powers](#powers) | Minimal vanishing subsums and a uniquely maximal real weight. |
| argument | [Phases](#angles) | Base coordinates and restrictions on the phases of three individual entries. |
| argument | [Projection](#compact) | Passage from a positive fraction of embeddings to a compact projection. |
| argument | [Fixed parameters](#finite) | Finiteness of the two algebraic coordinates above each point. |
| argument | [Coordinate circles](#slices) | Elimination combined with irrationality of the limiting ratio. |
| argument | [Positive measure](#constant) | Selection of one squared modulus on a set of positive measure. |
| argument | [Algebraic dependence](#rank) | Exclusion by the number of independent parameters at fixed moduli. |
| argument | [Degree and boundary](#total) | House theorem, the role of nontorsion and existence of positive examples. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Normalized absolute logarithmic Weil height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the zero case. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | The house bound of Dimitrov at the recorded statement scope. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#statement) | Degree bounds for quotients of terms in minimal subsums. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Decay of the nontrivial Fourier coefficients. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#relative) | Passage to continuous functions. |
| dependency | [../audits/literature/DTU17/readme.md](../audits/literature/DTU17/readme.md#edition) | Fejér approximation. |
| dependency | [../audits/literature/Hun74/Yin_U007.md](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial Euclidean algorithm over a field. |
| support | [R3250](../audits/reviews/Yin_R_G3250_v1.md#finding) | Origin of the question about preserving a fixed relation under the embeddings. |
| support | [R3251](../audits/reviews/Yin_R_G3251_v1.md#finding) | Scope of the two qualifications on the earlier version. |
| review | [R3254](../audits/reviews/Yin_R_G3254_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3255](../audits/reviews/Yin_R_G3255_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-irrational-ratio-bounds)
