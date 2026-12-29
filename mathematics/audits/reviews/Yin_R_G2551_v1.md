---
author: Yin
---

# Independent review of measures and orders under a prescribed monomial map

<a id="finding"></a>
## Finding on C147 v307

At 2026-12-29T01:59 UTC I concluded that [C147 v307](../../claims/Yin_C_G0147_v307.md#statement) establishes all its stated estimates and consequences.
I checked the unassessed text with SHA-256 `39072E98587332D35A76F9DF46F14ED62F3E0BC842A134D6A692F3B25ED08B78` for Sheng Yin as an isolated Codex reviewer with no role in developing the proof.
I formed and reported my initial findings from this text and the relevant Claim mathematics before consulting previous assessments, reviews, source records or the question in S48.
I received no development discussion or defense of the argument.

The estimates hold for every integral map and every finite nonempty list in the stated ranges, with absolute constants independent of the number of rows and the target dimension.
The additive estimate needs only \(\tau\le1/4\) for positive kernel rank.
The relative and multiplicity conclusions use (2), and the exact assertion at (10) also uses \(r\theta\le1\).
Injective maps give exact preservation without either smallness restriction.

### Injective maps and the flag

An exponent injection keeps all nontrivial characters nontrivial on pullback, giving Haar probability on the original torus and preserving total logarithmic measure.
It preserves the coefficient list as well.
Integer Euclidean operations strictly reduce a nondividing pivot after a remainder and a swap, and clearing a divisible row and column leaves a smaller block.
For an injection the nonzero diagonal entries therefore reduce the factorization question to powering and adjoining variables.
Width zero in an added variable forces both factors to have width zero there.
After a monomial shift, each irreducible of positive width in the powered variable has nonzero constant coefficient and is primitive over the remaining Laurent ring.
Gauss's lemma preserves its irreducibility and distinctness over the fraction field, and powering leaves its coefficient content unchanged.
Simple nonzero roots have simple preimages in characteristic zero and disjoint root sets have disjoint preimages.
This proves squarefreeness and coprimality including the factors in the coefficient ring and the integer primes.
Additivity and nonnegativity give at least one positive measure child exactly for a positive measure parent.

For positive kernel rank, \(\tau\le1/4\) implies \(\rho\ge4Wr>W\).
Every divisor has each directional width bounded by that of the row since extreme forms multiply in a domain.
For a support with at least two points, the direction of a longest difference realizes the diameter.
Thus no difference of distinct terms of a row or divisor lies in the kernel.
This applies to each translated box of radius \(R\) with \(W=2\sqrt n R\).
All intermediate rows thus retain the length bound even if their divisors have large coefficients.

The kernel is saturated since the image is torsion-free.
At each rank \(j\), a nonzero dual vector gives a nonzero integral functional on the lattice, so its kernel is saturated of rank \(j-1\) there and hence saturated in the ambient lattice.
Minkowski's product bound in the real span gives first minimum at most \(\sqrt j\) times the covolume to power \(1/j\), by the inscribed cube and monotonicity of the minima.
The primal minimum is at least \(\rho\) and the dual covolume is \(1/D\), giving both inequalities in (5).

The inverse Gram matrix shows that \(D^2v\) is integral, so the common denominator \(g\) divides \(D^2\).
Diagonal reduction of the saturated row lattice has only unit pivots, allowing extension of its basis and integral solution of \(Bb=Bv\).
The determinant expansion of the Gram matrix bounds each maximal minor in modulus by \(D\).
Setting one free coordinate to the chosen determinant and the other free coordinates to zero gives the solved coordinates as signed maximal minors.
The free coordinates show independence even if that determinant is negative.
Reducing \(b-v\) in this real basis subtracts integral vectors and leaves norm at most \((n-j)\sqrt n D\), sufficient for (6).

### Cyclic comparisons and descent of orders

The last functionals of the lift cut out exactly the integral points of the real span, hence exactly \(\Lambda_j\).
There the first two functionals are \(v,gv\), so their joint kernel is \(\Lambda_{j-1}\), while \(gb-y\) vanishes on all of \(\Lambda_j\).
This gives both quotient injections and the commuting factor maps even when the injection images have torsion in their cokernels.
Every divisor of an intermediate row can be lifted by this injection.
It need not be the image of an original irreducible.

Here \(T\ge\rho/\sqrt j\ge1\), \(g\le T^{2j}\) and \(N\le W(\sqrt j/T+n^{3/2}T^j)\).
With \(M\le gW\sqrt j/T\) and \(D_*\le gN+M\) this gives the logarithmic size bound in (7).
For \(t_0=T\sqrt j/\rho\ge1\) the sharper ratio bound is \(M/g\le Wj/(\rho t_0)\).
Since \(j\le r\), the growth of \(1+L_j\) is at most an absolute multiple of \(L(1+\log t_0)\).
Boundedness of \((1+\log t_0)^a/t_0\) for each stated \(a\) gives (7) uniformly, including highly unequal lattice lengths.

In C147 v305 take \(a=-1\), coprime to every \(g\), and use \(p\le V\le M<g\), \(D\le D_*\) and \(m(P)\le H\) for the lifted divisor.
Changing the sign of the difference gives the upper error \(M\log 2/g\) and lower error in (8).
Summation over \(r\) steps gives (1) since \(L\ge\log 2\).
The final injection contributes no error.

Choosing the absolute constant in (2) small first gives \(\tau\le1/4\) and \(g>2M\).
Equation (7) bounds \(2400(M/g)(1+H)\log^4(2+D_*)\) by an absolute multiple of \(\theta\).
Thus the strict inequality of C147 v306 holds whenever needed, and its zero-width cases cover \(M=0\) or \(D_*=0\).
Its pairwise tests use the length of at most two rows and include every zero entry of the vector.

For a positive measure factor \(P'\) in the second quotient, choose a positive measure child \(U\) of its injective lift.
Every first quotient parent contributing \(P'\) must supply \(U\) after lifting and starring.
The cyclic result forces the same positive measure factor \(R\) in all their lifts, with order one at \(U\) after starring.
Existence of a parent follows by factoring a row before taking its nonzero image.
Coprimality and simplicity for the first injection give just one such parent and one copy of \(R\).
No other factor in its lift supplies \(U\), so simplicity for the second injection gives order one at \(P'\).
Factoring each row now gives (4).
All intermediate parents have positive measure, allowing this reasoning to compose through every step and the final injection.

### Survival and the consequences

An irreducible of rank at least two is primitive over the integers and irreducible over the rationals, so C955 v1 gives positive measure.
An irreducible of rank zero is a prime up to units.
A rank one factor retains a nonconstant character since equality of weights would force the difference of the two \(Y\)-exponents to be divisible by \(g\), hence zero, and then the \(X\)-exponents agree as well.
The free coordinates are retained.
Consequently zero measure factors keep measure zero, and factors independent of both changed variables also keep their measure.

If a parent changes measure, some positive measure irreducible of its lift must have positive width in \(X\) or \(Y\).
Use (6) of C147 v306 with this coordinate and upper width \(\max(M,N)\).
The logarithmic size bound and nonnegativity of the other measures give \(m(Q)\gg(1+L_j)^{-3}\).
Dividing (8) by this lower bound costs at most \(C(M/g)(1+H)(1+L_j)^4\le C'\theta\).
For a sufficiently small absolute \(c\) the relative error is at most \(1/2\), so the logarithmic error is at most twice the relative error.
Adding the two-sided multiplicative bounds with the actual factor orders extends them to every divisor, including images that split before the next step.
Multiplication through the flag gives (3).
By (4) the positive children of distinct parents are disjoint, simple and in exactly the corresponding classes.
Summing once per distinct factor proves the support and ratio assertions for the class measures and their nonnegative combinations, including vanishing sums.
For example \(X_1-4\) maps to \((t-2)(t+2)\) under the row \((2,2k)\) for any sufficiently large positive integer \(k\), with \(\rho=k\), \(W=1\) and \(H=\log 5\).
Both children have positive measure.

For (9), a vanishing image forces two terms to collide.
Otherwise the common nonzero root is algebraic and its primitive minimal polynomial divides both images after removing monomials.
Nontorsion gives positive total measure directly by Voutier's Corollary 2 in degree at least two and by the integer end coefficients in degree one.
This uses the rank one argument in C147 v306, since the numerical inequality (6) there already assumes positivity.
An injection is impossible and failure of (2) gives the stated factor \(Wr^5(1+H)\) before the logarithm.
For \(x\ge1\), the term \(O(\log^4 x)\) is at most \(x/2\) beyond an absolute threshold.
Bounded \(x\) is harmless and \(r\le n\) gives \(\log(2nWA_0)\ll\log(2nW(1+H))\).

For (10) an original parent of rank at least two has a positive coordinate width bounded by \(W\).
After rational descent the geometric width is divided by the number of components and the measure lower bound is multiplied by that number.
The least eligible prime is at most the one for rank two and width \(W\).
Monotonicity of \((\log x)/x\) above three and the fixed value at two give a uniform comparison with the rank two rate.
For bounded \(W\ge1\) the primes remain bounded and the fraction in (10) is bounded as well.
The prime integer case has measure at least \(\log 2\).
An entire class receiving such a parent has at least \(e^{-C}\) times its measure by (3), (4) and \(r\theta\le1\).
Taking \(c_1\) sufficiently small excludes these parents.
The remaining rank one characters survive by noncollision, giving equality for the selected whole classes.
Selection of just one child of a split image is outside this conclusion.

### Inputs and limits

I checked the applicable arguments and the prior independent bindings for C147 v305, C147 v306 and C955 v1.
Their texts before assessment history, with one final newline, matched the digests in R2548, R2549 and R2441 respectively.
I used those results at the indicated interfaces without repeating every transitive proof review.
I accepted Gauss's lemma, Minkowski's bound and Voutier's corollary at the scope of the recorded source inspections and did not recheck their original proofs.
I found no unresolved source issue in the stated uses.

I checked the title page and [Theorem 2](../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=2) through the [monomial consequence](../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=3) of Chen's preprint.
The comparison concerns equal ordered complex coefficients, balanced relations and estimates involving the term count.
The prescribed map in v307 uses the length of the integral multiple to control even its divisors.
Neither Chen's result nor the choice of a new vector in C147 v303 is a premise here.
I did not review Chen's proof, development credits, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v307.md#origin) | Prescribed map, distinction from choosing a vector and comparison with Chen. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0147_v307.md#statement) | All stated dimensions, maps, rows and divisors, (1)–(4), splitting and class sums with arbitrary nonnegative weights. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0147_v307.md#injective) | Haar probability, content, diagonalization, simplicity, disjointness and positivity. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0147_v307.md#lattice) | Diameter and noncollision, saturation, both minima, denominator, minors and integral reduction in (5)–(6). |
| [Finding](#finding) | [Cyclic step](../../claims/Yin_C_G0147_v307.md#step) | Both kernels, commuting injections, all width and logarithmic bounds, (7)–(8) and summation. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v307.md#orders) | Strict size conditions, both injections, existence and uniqueness of the parent, simplicity and composition. |
| [Finding](#finding) | [Survival](../../claims/Yin_C_G0147_v307.md#survival) | Zero measure, one-coordinate lower bound, relative errors through splitting and complete vectors. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v307.md#consequences) | Vanishing images, nontorsion roots, logarithm absorption in (9), uniform rank comparison and whole classes in (10). |
| [Finding](#finding) | [Cyclic estimate](../../claims/Yin_C_G0147_v305.md#statement) | Both sides of (1) for any integral divisor, free variables and the pair with second exponent minus one. |
| [Finding](#finding) | [Integral measure](../../claims/Yin_C_G0147_v306.md#statement) | Finiteness, additivity, nonnegativity, length bound and widths. |
| [Finding](#finding) | [One width](../../claims/Yin_C_G0147_v306.md#lower) | Inequality (6) in either changed variable and the univariate height argument for (9). |
| [Finding](#finding) | [Cyclic orders](../../claims/Yin_C_G0147_v306.md#orders) | Finite lists, hypotheses including degenerate widths, simple positive measure children and unique positive parents. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0955_v1.md#height) | Integral normalization and vertex bound underlying nonnegativity. |
| [Finding](#finding) | [Directional estimate](../../claims/Yin_C_G0955_v1.md#statement) | Equations (2) and (3) at any one positive coordinate width for support rank at least two. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0955_v1.md#rates) | Prime threshold, rank two growth and rational descent. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, applied over the remaining Laurent coefficient ring. |
| [Finding](#finding) | [Minkowski](../literature/Hen02/Yin_U001.md#minima) | Henk, preprint v1, Theorem 1.3, p. 2, for both full lattices in their common real span. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version v1, pp. 1 and 4, total measure and Corollary 2 for a nonzero nontorsion root. |
| [Finding](#finding) | [Earlier vector](../../claims/Yin_C_G0147_v303.md#statement) | Existence of a chosen vector for order classes, for comparison only. |
| [Finding](#finding) | [Chen](../literature/Che26c/readme.md#edition) | Hexagon 2612.04014v1, pp. 1–3, normalization, Theorem 2 and its consequence for an integral map, for comparison only. |
| [Finding](#finding) | [R2548](Yin_R_G2548_v1.md#finding) | Coverage of the divisor comparison with unrestricted additional variables in v305. |
| [Finding](#finding) | [R2549](Yin_R_G2549_v1.md#finding) | Coverage of the integral estimate, one-width lower bound and order tests in v306. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Coverage of height, directional bounds and descent in C955 v1. |
| [Finding](#finding) | [Prescribed map](../../strategies/Yin_S_G0048.md#transfer) | Identification of the second question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited decision only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the unrestricted gap question. |
