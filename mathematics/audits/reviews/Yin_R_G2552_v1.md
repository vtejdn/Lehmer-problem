---
author: Yin
---

# Independent review of the common quotient determined by short relations

<a id="finding"></a>
## Finding on C147 v308

At 2026-12-29T02:03 UTC I found that [C147 v308](../../claims/Yin_C_G0147_v308.md#statement) proves all its assertions, including the exact product and both bounds for selections of whole classes.
I reviewed the unassessed text with SHA-256 `65FFE9348FC292802D8026CB2BCEDCECFD203095BB7AAA65ECE4ADF45ED1E7DB` for Sheng Yin as an isolated Codex reviewer with no role in the development.
I formed and reported my initial findings from this text, the necessary mathematical passages in the Claims and the Voutier source unit before consulting earlier assessments, project reviews or the cited research context.
I received no development discussion or defense of the proof.

### The data and the lattice

Fix the rows, \(n,W,H,\epsilon\) and thus the radius in (1) before comparing maps to any finite rank free abelian targets.
Since \(R\ge W\), the data decide equality on each support by testing all its differences.
Summing the coefficients on these equivalence classes determines even cancellations, the set of discarded rows and the lengths of the others.
The only length bound required is on the surviving images.

After \(k\) steps, rounding in reverse order leaves each orthogonal component along the selected span bounded by half the corresponding orthogonalized length.
Earlier basis vectors have zero component along each later orthogonalized vector, so the subsequent subtractions preserve these bounds.
For a kernel vector of positive projected length at most \(B\), the resulting kernel representative has norm at most \(B\sqrt{1+k/4}\le R\).
Thus the minimum chosen from the finite data is a true positive minimum whenever a step is possible, and the specified tie rule works for every map at once.
The product of the orthogonalized lengths gives \(D\le B^s\), with the empty product one.

The projection kernel inside \(K\) is the lattice already selected by the induction hypothesis.
For the newly chosen projection \(w\), each point of the projected group on its line lies within \(\|w\|_2/2\) of an integral multiple of \(w\).
Minimality forces the difference to vanish, proving saturation in \(K\), hence in \(\mathbb Z^n\) since the target is torsion-free.
There are at most \(n\) steps.
The same representative argument at termination proves (7) for each compatible kernel.
Any difference of terms on one support that lies in \(K\) has projected length at most \(W\le B\), so already belongs to \(\Lambda\).
Every intervening quotient therefore has the same coefficient lists as the images.
Taking primitive parts there removes exactly the integer primes and leaves all other orders unchanged.

### Relative comparison

Extending a basis of \(\Lambda\) in \(J\) projects the remaining basis vectors to a basis of a rank \(h\) lattice of volume \(D_J/D\).
Its nonzero lengths exceed \(B\).
The first minimum bound in dimension \(h\), applied also to the dual of reciprocal volume, gives (8).
The chosen \(v\) belongs to the real span of \(J\), vanishes on \(\Lambda\) and induces a nonzero integral functional on \(J\).
Its kernel in \(J\) is saturated of codimension one, and at rank \(s\) saturation of \(\Lambda\) forces equality.

The use of the full \(J\) for the lifts is valid even though \(v\) minimizes length among nonzero vectors in the dual of the projected lattice.
For a basis matrix \(E\) of \(J\) the vector \(Ev\) is integral and \(v=E^{\mathsf T}(EE^{\mathsf T})^{-1}Ev\).
The denominator thus divides \(D_J^2\).
Extending the saturated basis gives an integral solution of \(Eb=Ev\), and reduction in the complementary minor vectors bounds \(\|b-v\|_2\) by \(n^{3/2}D_J\).
Those vectors cut out \(J\) on integral points.
On \(J\) the first two functionals agree with \(v,gv\), so the joint kernel is \(J'\) before the substitution and \(J\) after it.
This proves the required commuting injections, which preserve lengths, measures and disjoint simple factorizations even when their cokernels have torsion.

The widths on the surviving supports obey the stated bounds by the scalar product inequality.
In particular \(M/g\le hW/(Bx)\), and \(1\le D_J\le B^s(Bx)^h\).
Using \(g\le D_J^2\) and \(\|v\|_2\le h/(Bx)\) in \(M+N+D_*\le 2M+(1+g)N\) gives the asserted bound on \(L_*\).
The factor \((1+\log x)^4/x\) is bounded for \(x\ge1\).
Consequently the last expression in (9) is bounded by an absolute multiple of \((1+\log C_0)^4\epsilon/(C_0 n)\), allowing the required strict inequalities simultaneously.

Read the flag from \(\Lambda\) towards \(K\).
For the pair \((g,-1)\), (9) implies \(g>2M\) and the strict condition (7) of v306 whenever both widths there are positive.
Its zero-width cases cover the other possibilities.
Every positive measure factor in the second quotient supplies a positive measure factor of its injective lift.
The cyclic order assertion forces exactly one simple parent of that lifted factor.
Every parent in the first quotient contributing the specified factor must contain this same cyclic parent in its lift.
Disjointness and simplicity under the first injection give just one such parent and one copy in its lift.
The second injection preserves orders at each child, proving simplicity in the quotient and the full vector of orders including zeros.

For the lift of any source divisor, its measure is at most \(H\) by nonnegativity and the length bound on the lifted multiple.
Equation (1) of v305 gives absolute change \(O((M/g)(H+L_*))\).
If a parent changes measure, some positive measure factor of its lift has positive width in \(X\) or \(Y\), since zero measure factors retain measure zero and factors independent of both variables retain their measure.
Equation (6) of v306 in that coordinate bounds the parent measure below by an absolute multiple of \(L_*^{-3}\).
Thus (9) bounds relative error by \(O(\eta\epsilon/n)\), giving logarithmic error at most \(\epsilon/(2n)\) for small enough \(\eta\).
Unchanged positive parents satisfy this directly.
Additivity through splitting gives (3) after at most \(n\) steps and the final injection, including the case \(K=\Lambda\) with no steps.
Each positive parent survives, and uniqueness and simplicity compose since all intervening parents of positive children have positive measure.
Summing once per child proves the two-map bounds for whole classes and fixed nonnegative combinations, including zero sums.

### Small mass and the product

Put \(A_0=\sqrt n WD\), so \(Z=\log(2+A_0)\ge\log 3\) and \(D\le B^s\) gives \(Z\ll(1+s)U\) for the fixed absolute \(C_0\).
The complementary minor vectors for \(\Lambda\), or the coordinate vectors in rank zero, span the real dual of the quotient.
A nonconstant factor therefore has positive integral width at most \(A_0\) in one of these directions by additivity of widths.
If the quotient has rank zero only integer primes can occur.

In support rank at least two the irreducible is primitive and rationally irreducible.
For \(q\) geometric factors, C955 v1 uses the chosen width divided by \(q\) and multiplies the resulting measure bound by \(q\).
The least eligible prime is at most the one for rank two and width \(A_0\).
The decrease of \((\log x)/x\) for \(x\ge3\), the fixed value at two and the rank two rate give \(m(Q)\gg\log^2(2+Z)/Z\), also for bounded \(A_0\).
The same estimate holds for integer primes by \(m(Q)\ge\log 2\).
An entire selected class receives at least \(e^{-\epsilon/2}m(Q)\) from any contributing parent, so (4) excludes all these cases for sufficiently small absolute \(c\).

For a remaining parent, remove a unit and use a primitive generator \(e\) of the line of support differences.
Irreducibility gives a primitive irreducible polynomial \(p\) with nonzero constant term, and the chosen width is \(\deg p\) times a positive integer.
The projected diameter of the parent is at most \(W\) by taking the real width along a longest difference, so \(\|e\|_2\le W\) in the projected realization.
Reduction of an integral lift gives the stated bound on \(b_j\), and (7) prevents \(Ab_j=0\) for every compatible map.
The parents, polynomials and lifts can thus all be chosen in the common quotient construction before choosing the map.

In a primitive direction of the target the substitution gives \(p(t^d)\) for \(d\ge1\), preserving Haar measure and primitivity.
No root is zero or torsion, since a torsion root would force \(p\) to divide a polynomial \(t^l-1\).
Each irreducible factor has positive measure by the univariate height bound, including the elementary degree one case.
This uses the rank one reasoning of v306, since its numerical inequality (6) itself assumes positivity.
The order result now proves simplicity across and within all the displayed images and identifies their product with precisely the selected distinct factors.
This gives constant mass for the whole selection without requiring that a single split child retain the parent measure.

For large degrees \(a\), Voutier's Theorem gives a lower bound of order \((\log\log a/\log a)^3\) for total logarithmic measure.
Corollary 2 gives a positive absolute bound in the remaining bounded range \(a\ge2\), and degree one gives at least \(\log 2\).
As \(\log(2+a)\le Z\) and \(\log(2+z)/z\) decreases for \(z>0\), these imply (6) for any one parent in the nonempty product.
For selections at or above (4), the ratio of its scale to that of (6) is \(Z^2/\log(2+Z)\), bounded below for \(Z\ge\log 3\).

### Sources and limits

I found no unresolved source issue for these uses.
I matched the mathematical bodies preceding the assessments of v305, v306, v307 and C955 v1 to the digests in their selected independent findings and checked the relevant bindings.
I used those findings for unchanged inputs and checked the applications here, including the relative lattice in place of the original kernel.
I did not repeat the underlying cyclic or directional proofs in full.
I used the recorded source inspections for the established external results below and did not re-audit the original proofs.
The strategy and Task references identify the question and normalization only.
This review covers neither development history nor completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v308.md#origin) | Comparison with the long relation hypothesis and use of a common quotient. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | All stated ranges, surviving rows, simultaneous maps, (1)–(3), integer primes, order vectors and nonnegative sums. |
| [Finding](#finding) | [Light selections](../../claims/Yin_C_G0147_v308.md#small) | Whole classes, (4)–(6), uniform lists, degree and lift bounds, splitting and primitive parts. |
| [Finding](#finding) | [Greedy choice](../../claims/Yin_C_G0147_v308.md#greedy) | Representatives, minima, deterministic choices, saturation, covolume, (7) and collisions. |
| [Finding](#finding) | [Relative comparison](../../claims/Yin_C_G0147_v308.md#relative) | Flag, both lifts, (8)–(9), absolute constants, orders, positivity, splitting and summation. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0147_v308.md#directions) | Width, rank separation, uniform lifts, all child factors, exact product and lower bounds. |
| [Finding](#finding) | [Earlier estimates](../../claims/Yin_C_G0147_v307.md#statement) | Comparison with the hypotheses on a prescribed map and the earlier length bound. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0147_v307.md#injective) | Haar probability, content, simplicity and coprimality including power substitutions. |
| [Finding](#finding) | [Lattice bounds](../../claims/Yin_C_G0147_v307.md#lattice) | Primal and dual minima, denominator, integral lift and complementary minors for both lattices. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G0147_v307.md#step) | Kernels, widths and the cyclic estimate before summing over the flag. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v307.md#orders) | Passing existence, uniqueness, positivity and simple orders through both injections. |
| [Finding](#finding) | [Survival](../../claims/Yin_C_G0147_v307.md#survival) | Zero measure, the lower bound for a changing parent and composition through splitting. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0147_v307.md#consequences) | Uniform comparison with rank two and the necessity of counting whole classes. |
| [Finding](#finding) | [Divisor estimate](../../claims/Yin_C_G0147_v305.md#statement) | Equation (1) for the pair with second exponent minus one and arbitrary free variables. |
| [Finding](#finding) | [Integral measure](../../claims/Yin_C_G0147_v306.md#statement) | Additivity, nonnegativity, the length bound and widths. |
| [Finding](#finding) | [One width](../../claims/Yin_C_G0147_v306.md#lower) | Equation (6) for changed lifts and the rank one argument for nontorsion roots. |
| [Finding](#finding) | [Cyclic orders](../../claims/Yin_C_G0147_v306.md#orders) | Strict bounds and degenerate cases for every finite list. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0955_v1.md#height) | Integral normalization and vertex lower bound. |
| [Finding](#finding) | [Directional estimate](../../claims/Yin_C_G0955_v1.md#statement) | Equations (2) and (3) for one positive integral width of a rationally irreducible polynomial. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0955_v1.md#rates) | Prime comparison, geometric descent and the rate at rank two. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version v1, pp. 1, 3–4, total measure, Theorem and Corollary 2 for nonzero nontorsion roots. |
| [Finding](#finding) | [Minkowski](../literature/Hen02/Yin_U001.md#minima) | Henk preprint v1, Theorem 1.3, p. 2, the projected lattice and its dual in their common real span. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, primitivity and passage to the fraction field. |
| [Finding](#finding) | [Prime interval](../literature/Erd32/Yin_U001.md#erd32-u001) | Sections 4–5, endpoint convention used in the one-width bound and rank two rate. |
| [Finding](#finding) | [R2551](Yin_R_G2551_v1.md#finding) | Independent coverage of the original lifts, orders, survival and rank comparison in v307. |
| [Finding](#finding) | [R2548](Yin_R_G2548_v1.md#finding) | Independent coverage of the divisor estimate in v305. |
| [Finding](#finding) | [R2549](Yin_R_G2549_v1.md#finding) | Independent coverage of the width and order assertions in v306. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Independent coverage of integral height, directional estimates and rates in C955 v1. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#transfer) | Identification of the question about prescribed maps and short relations only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited individual decision only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the unrestricted question only. |
