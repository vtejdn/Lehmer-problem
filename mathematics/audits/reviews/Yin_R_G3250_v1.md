---
author: Yin
---

# Independent review of the irrational ratio bounds in C1024 v2

## Finding

At 2027-01-01T09:27 UTC I reviewed the full mathematical argument of [C1024 v2](../../claims/Yin_C_G1024_v2.md#statement) for Sheng Yin in a fresh isolated agent context.
The working file had SHA-256 `48BD41103D4F63A723035983F084F33E70EF0B061EEC4A0B774E70AA9FC1D6B1`.
I had no part in developing the proof.
I formed my initial findings from the candidate and the mathematics of the cited inputs with assessment histories withheld.
I then checked the relevant input decisions, source evidence and the indicated parts of the input reviews.
I used no other orbit argument, development discussion or author defense.
This review concerns the intermediate claim alone.

I found a local gap in the passage from (5) to the single projection in [the limiting set](../../claims/Yin_C_G1024_v2.md#compact) for a general fixed root of unity.
The free case and the case of an embedding-invariant coefficient pass this check.
The distinction matters for both choices of the base \(P\).
The remaining argument works given the stated positive projection measure.
The closing exclusion also needs the nontorsion qualification already present in (2).

### The coefficient under embeddings

In lines 139–145 the coefficient \(\xi\) is fixed along a subsequence of algebraic tuples.
For an embedding \(\tau\) the identity actually available is \(\tau(U)^q=\tau(\xi)\tau(T)^i\tau(S)^j\tau(A)^k\).
Every factor other than the coefficient has nonzero limiting modulus.
If \(\tau(\xi)\ne\xi\) is constant along a further subsequence of selected embeddings, the limiting tuple fails (5) with the original coefficient.
For instance, complex conjugation interchanges the two primitive cube roots, and the selection inequalities are unchanged by conjugation.
This tests the asserted invariance without assuming that any particular counterexample sequence exists.

Lines 176–181 use proximity of all selected base phases to the projection with that one coefficient.
Compactness alone gives proximity to the union of the projections for the finitely many conjugates.
The proof gives no reason that a limiting tuple with a different coefficient supplies a point over the same base for the original coefficient.
This is a specific gap in the stated uniform proximity claim.
Its extent is limited by the freedom in (5).
If \(\xi\) has order \(d\), the \(d\)-th power of the bounded-degree monomial has value one, and (5) imposes no primitivity condition on its exponents.
An invariant relation is therefore available within the stated choices.
The fixed text does not specify that choice, and the inference for arbitrary fixed \(\xi\) remains unjustified.
I found no counterexample to (2).

### Units, sizes and vanishing sums

For mutual nonzero cycle points, multiplication by the arguments gives \(G(z^r)=G(w^r)=zw\).
Conversely \((u/z)^r=u^r/x=y\), including the case of coincident arguments.
Since \(B^*(t)=t^bB(1/t)\) and both numerator values are nonzero, inversion preserves the displayed denominator restrictions even at parameters with common factors.
At a finite place with \(|u|>1\), the larger modulus \(R\) satisfies \(R^2\ge |u|^r=R^{r(b+1)}\) by strict leading term dominance.
This is impossible for \(R>1\).
Inversion excludes \(|u|<1\), and the same dominance with \(|u|=1\) forces both moduli to equal one.

At an infinite place, after arranging \(|u|\ge1\) by inversion if needed, the smaller modulus is at least \(1/R\).
Writing \(D=R^b\), the numerator polynomial has modulus at least \(D-D^{1-\eta}-1\), which exceeds \(D/2\) for large \(D\) depending only on \(\eta\).
The denominator has modulus at most \(3D\), so \((b+1-2/r)\log R\le\log 6\) in this range.
Here \(b+1-2/r\ge b-1\), and \(br\log|u|\le2b\log R\) in the chosen orientation.
These inequalities and the bounded range of \(D\) give (3) uniformly, including \(r=1\).

Failure of the local height bound allows neighborhood radii and proposed constants tending to zero together.
Irrationality forces \(b\to\infty\), and \(N\ge br\) gives \(brh(u)\to0\).
The unit bounds give \(h(x),h(y)=O(1/b)\), hence small heights for \(U,V,T,S,A\) even for varying \(r\).
Dividing \(xZ(Z-W-1)=u(1-Z/W-Z)\) by \(xZ\) gives precisely \(F_U=0\), and the product identities give the second equation.

If \(h(Z)\to0\) on a subsequence, \(h(T/Z)\le h(T)+h(Z)\) and the two \(a\)-power heights scale by \(a/b\).
All pairwise quotient heights in either signed list then eventually lie below \(1/(16\cdot6^2)\).
Each minimal zero subsum has length \(\ell\) between two and six and rational nonzero coefficients.
Equation (2) of C904 v271 bounds the degree of its entire quotient field by \(\prod_{j=3}^{\ell}64j^2\log(2j)\), including the empty product.
The coefficient bound for bounded degree and bounded total measure gives a finite set of possible quotients.
Their heights tend uniformly to zero, so eventually every quotient within each block is torsion.

A nontorsion unit has an image of modulus different from one by the zero measure criterion.
At that image the normalized weights of \(x,y\) sum to \(r\).
For the larger weight \(s\ge1/2\), \(bs>as\) and \(bs\ge3/2\) while the other four weights are at most \(1/2\).
A unique largest weight cannot belong to a block of at least two equal weights.
This proves the eventual positive lower bound for \(h(Z)\), and \(h(T/Z)\ge h(Z)-h(T)\) transfers it to the other sheet.

### Phase limits and the projection test

I checked the estimates behind (2) and (3) of C904 v271 at their actual uses.
For a number of height \(h\), the product formula for differences gives the lower bound \(-2h\) after averaging the normalized log distance over embeddings for each ordered pair of distinct conjugates.
The negative valuation parts at the finite places enter this bound with their signs preserved.
In the reflected logarithm series at \(t=1-1/m\) for degree \(m\ge2\), the diagonal and off-diagonal costs after division by \(t\) are \(\log(m)/(m-1)\) and \(-(\log t)/2\).
Returning to phases costs at most \(4h\), giving the squared phase bound \(6h+3\log(2m)/m\).
The Gram matrix comparison counts each unordered quotient twice, and the scaled row error adds \(4h_{ij}\) per pair to \(12h_{ij}\).
At the stated thresholds the rank loss would be less than one if all quotient degrees were large.
Merging the resulting pair over its quotient field preserves minimality and the surviving height bounds, which justifies the degree product used above.

Equal extension multiplicities let (3) of v271 apply to every fixed nontrivial character via its Laurent monomial.
The Fejér kernel has integral one by orthogonality and is \(O(1/q)\) off a fixed arc for the sum of length \(q\).
Product convolution therefore gives uniform approximation in fixed dimension.
Only this continuous test argument is needed from the comparison with v279.

For \(r=2\), \(P=(T,S)\) and \(A=1\).
For \(r\ne2\), \(P=(T,S,A)\) and a pure nonzero \(A\)-power has nonzero exponent \((2-r)k\) on \(u\).
In both cases the remaining characters have exponent divided by \(br\) tending to \(i+\rho j\ne0\), since \(|2-r|/(br)\le1/b\).
These monomials have small height and are eventually nontorsion, so each degree tends to infinity by bounded-degree finiteness.
This proves Haar convergence for \(P\).
The same test gives Haar convergence for \((P,U)\) in the free case.
Failure of the degree condition provides a fixed character of bounded degree on a subsequence, necessarily involving \(U\), hence (5) after extraction.
The base remains \(P\) there, and no distribution of the individual roots above a given base is required.

Torsion of \(U\) or \(V\) would make the corresponding \(b\)-power height \(bh(u)\), which tends to zero.
Thus every fixed nonzero power of either is eventually nontorsion, and the same holds for \(T/S\).
Their three marginal limits suffice to discard short arcs by the union bound.
If \(h(Z)\ge h_0>0\), the fraction with \(\log|Z|\ge h_0/2\) is at least \(h_0/(2C_\eta)\) by the upper bound and the unit height formula.
The mean absolute log modulus of each of the five units is twice its height, so the proposed shrinking threshold loses a fraction tending to zero.

On the selected embeddings the annuli stay away from zero and \(|W|=|Z|^{a/b}\) passes to (6).
The phase separation of \(T/S\) becomes \(|T-S|\ge\delta\) because both limiting moduli equal one.
For any relation valid on these embeddings, compactness yields the claimed uniform proximity by taking a convergent subsequence of putative exceptions.
The continuous cutoffs then have Haar integral at least \(\sigma/3\) by convergence of the full base distribution.
Continuity from above for the closed shrinking neighborhoods yields positive projection measure.
The qualification on (5) enters exactly at the subsequence step.

### Elimination and coordinate circles

The discriminant in \(Z\) vanishes on the two disjoint fibers of \(W-U/W\) over \(U-1\pm2\sqrt{-U}\).
A critical fiber requires value \(\pm2\sqrt{-U}\), and both fibers could be critical only if their midpoint \(U-1\) vanished.
At least one fiber therefore supplies a simple root of the discriminant away from zero, proving irreducibility over the rational function field in \(W\).
The leading coefficient ratio of the two quadratics in \(Z\) is \(-V/T\), and the ratio of their \(WZ\) coefficients is \(-V/S\).
They cannot agree under (6).
Exchanging the variables changes the midpoint to \(1-U\) and interchanges the two required ratios.
Clearing a polynomial Bézout identity in each direction therefore constrains each coordinate by a nonzero polynomial.
The original coordinates are nonzero and the Laurent denominators cause no loss of solutions.
Over a fixed base (5) adds at most \(q\) choices.

On a circle in any base coordinate, the cover by \(v^q\) in (5) gives finitely many monomial parametrizations including negative and zero exponents.
An identity \(U=1\) or \(T=S\) leaves no admissible points.
Otherwise the two coprimality arguments work over \(\mathbb C(v)\) with the other polynomial variable still indeterminate.
A nonzero relation independent of the remaining coordinate restricts \(v\) to finitely many values.
For positive degrees only finitely many poles and leading coefficient zeros need removal, and conjugation on the circle substitutes \(v^{-1}\) and conjugates the constants.

The four separate monic equations give a basis of monomials with bounded exponents by successive division, including when some equations have multiple roots.
With common matrix denominator \(D(v)\), clearing \(D(v)^m\) makes the product vectors of lengths at most \(m\) polynomials of degree \(O(m)\) in one variable.
The fixed basis size gives dimension \(O(m)\) over \(\mathbb C\), below the quadratic count of monomials in \(Z\bar Z,W\bar W\).
The resulting nonzero polynomial identity specializes simultaneously to all solutions outside finitely many parameters.
Irrationality makes its substituted real powers pairwise distinct.
In a nonzero real or imaginary component, dividing by the smallest power and then differentiating removes exactly one term, so Rolle's theorem gives finitely many positive roots by induction.
The exceptional parameters contribute only finitely many more values by the fixed-parameter calculation.

### Positive measure and algebraic dependence

The graph of allowed \(M\) is compact, so existence of a common value over finitely many corners is a compact projection.
On a conditional slice with positive probability for \(E_j\), all common values belong to the finite set obtained by following any one corner along that slice.
Each individual value has a closed occurrence set, so some value occurs on a set of conditional probability \(p>0\).
Two independent draws retain it with probability \(p^2\).
Integration of the measurable event \(E_{j+1}\) gives positive probability without choosing that value measurably across slices.
At the last stage opposite corners are independent, and fixing one with positive intersection probability leaves finitely many choices for the desired constant \(M\).

Set \(c=\sqrt M>1\), \(e'=c^\rho\) and \(K_0=\mathbb Q(c,e')\).
Conjugating the first equation of (4) and multiplying by \(-U\) gives exactly (8).
After multiplication by \(Z\), proportionality would force the factor \(1/c^2\) by the leading terms and one by the constant part \(U-1\) of the linear coefficient in \(Z\).
Thus the same elimination makes \(W\) algebraic over \(K_0(U)\) and the monic first quadratic gives \(Z\).
For \(V\) the reciprocal radii work because \(V\ne1\) and \(1/c\ne1\).
Consequently \(T,S\) are algebraic over \(K_0(U,V)\), which also contains \(A=UV\).

For \(r=2\) that field has one generator over \(K_0\) since \(V=1/U\), and otherwise two generators suffice.
In a fixed finite extension the common denominator argument spans at most \(O(m^s)\) dimensions in \(s\) generators, even with relations among them.
The monomials in the \(s+1\) entries of \(P\) grow in number as a positive constant times \(m^{s+1}\).
This gives a nonzero polynomial for each point over the same countable field \(\mathbb Q(c,e')\).
Induction using a nonzero coefficient polynomial and integration in the last circle gives Haar measure zero for each zero set.
The countable union stays null, also after taking the product with the free \(U\) circle.
This contradicts positive projection measure in either base dimension.

### Total measure, examples and source limits

The recorded normalizations give \(m(P_u)=d_u h(u)\) with the leading coefficient included and both embeddings of a complex pair counted.
The unit property makes the polynomial monic, and a rational unit would be \(1\) or \(-1\).
Thus the irreducible polynomial is noncyclotomic of degree \(d_u>1\) under (2).
I checked the use of Dimitrov's Theorem 1 on page 1 of arXiv 1912.12545v1 against the retained statement at [Smy08, house](../literature/Smy08/Yin_U001.md#smy08-house).
Combining \((\log 2)/(4d_u)\le\log\operatorname{house}(u)\le3C_\eta/N\) gives \(d_u/N\ge(\log 2)/(12C_\eta)\).
Shrinking the interval once for (3) and taking the smaller of the height constant and its product with this factor gives both inequalities on the same interval.
I used the local source checks at their recorded editions and depths, without reopening private originals or auditing the external theorem proofs.
I found no missing source input at these interfaces.

For odd \(a,b,r\), \(B(-s)<0\) and \(B^*(-s)=1+s^{b-a}(s^a-1)>0\) on \(s\ge1\).
The positive function \(x(s)=v(s)^r/s\) starts at one and grows as \(s^{r(b+1)-1}\), so the closed set where it equals one is nonempty and bounded.
Beyond its last point \(x(s)>1\) and \(B^*(x(s))<0\).
The test function is negative at that last point and eventually positive by the exponent comparison in the claim.
Its rational numerator is nonzero as a polynomial, so a zero on the final interval gives algebraic values with no denominator zero.
At that zero \(xy=-v(s)^r=u^r\) and \(|u|^r=sx(s)>1\).
Nearest odd numerators have error at most one and are admissible eventually for every interior limit.

The sentence at line 331 would be false for unrestricted solutions of (1).
Taking \(x=y=u=1\) at each rational approximation gives \(Nh(u)=0\) for any irrational interior limit.
The explicit nontorsion restriction in (2) excludes this example.
The review yields no conclusion for rational limits, the endpoints or the general Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the test](../../claims/Yin_C_G1024_v2.md#origin) | I read the motivation for the two powers and used no strategy assertion as a premise. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1024_v2.md#statement) | I checked (1), the mutual cycle equations, possible coincidence, the denominator restrictions and both local uniform bounds in (2). |
| [Finding](#finding) | [Units and radii](../../claims/Yin_C_G1024_v2.md#radial) | I checked reversal, leading terms at finite places and all three bounds in (3) uniformly in the parameters. |
| [Finding](#finding) | [Small product](../../claims/Yin_C_G1024_v2.md#powers) | I checked the sequence, (4), minimal subsums, quotient heights, the weight comparison and the two positive height bounds. |
| [Finding](#finding) | [Angular limits](../../claims/Yin_C_G1024_v2.md#angles) | I checked both choices of \(P\), the free coordinate, the coefficient in (5), the marginal tests and the selected fraction. |
| [Finding](#finding) | [Compact projection](../../claims/Yin_C_G1024_v2.md#compact) | I checked the annuli and cutoff argument and identified the missing invariance at (5) for a single projection. |
| [Finding](#finding) | [Fixed parameters](../../claims/Yin_C_G1024_v2.md#finite) | I checked the simple discriminant zero, both coefficient comparisons, elimination and finite fibers. |
| [Finding](#finding) | [Circle slices](../../claims/Yin_C_G1024_v2.md#slices) | I checked the finite covers, exceptional parameters, conjugation, the dimension estimate and the irrational powers. |
| [Finding](#finding) | [One modulus](../../claims/Yin_C_G1024_v2.md#constant) | I checked compact measurability, each duplicated coordinate and the independent opposite corners. |
| [Finding](#finding) | [Dependence](../../claims/Yin_C_G1024_v2.md#rank) | I checked (8), both pairs of radii, the generator counts and the countable union of null sets. |
| [Finding](#finding) | [Total measure and real examples](../../claims/Yin_C_G1024_v2.md#total) | I checked the house conversion, common constant, real solution, odd approximations and the nontorsion limit qualification. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I checked the quotient field bound for rational minimal subsums of lengths two through six. |
| [Finding](#finding) | [C904 v271 (3)](../../claims/Yin_C_G0904_v271.md#phases) | I checked the phase estimate, including finite places and equal multiplicities for fixed monomials. |
| [Finding](#finding) | [C904 v271 rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the two error contributions to the dependence threshold. |
| [Finding](#finding) | [C904 v271 descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked the field extension and preservation of minimality in (2). |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I confirmed the selected support for (2) and (3). |
| [Finding](#finding) | [C904 v279 torus argument](../../claims/Yin_C_G0904_v279.md#relative) | I checked the character test for continuous functions in the discussion of (13). |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | I confirmed the selected argument containing that test. |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | I checked the sign and normalization in the product formula used by v271. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I checked the selection of the place conventions alone. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I matched the local degrees and logarithm convention in section 2 on page 4 of v5. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure, bounded-degree finiteness and the irreducible zero measure criterion. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded Dim19 v1 Theorem 1 on page 1 and its degree and polynomial hypotheses. |
| [Finding](#finding) | [DTU17 edition](../literature/DTU17/readme.md#edition) | I matched the one-dimensional kernel on page 15 of v3 with the convolution used here. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the cited polynomial division and principal ideal facts over fields. |
| [Finding](#finding) | [Hun74 U007 statements](../literature/Hun74/Yin_U007.md#exact-retained-statement-and-proof-inspection-depth) | I checked the scope of III.3.9 and III.3.11 for the polynomial Bézout identity. |
| [Finding](#finding) | [Mil22 embedding facts](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability for equal extension multiplicities in v271. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I compared the prior checks of the relative phase estimate and quotient field descent after my initial findings. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I compared the phase character and equal multiplicity checks for v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I compared the use of (3) for continuous tests on the torus. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the finite and infinite place weights in the supporting height formulas. |
