---
author: Yin
---

# Spectral prices for segments, triangles and rectangles

<a id="ope26i-u001"></a>
## The finite planar assertion

On 30 December 2026 UTC I checked the [24 November manuscript](readme.md), in particular [Theorem 1.1, p. 2](../../../literature/pdf/Ope26i.pdf#page=2) and the proof on pp. 7–27 and p. 84 to the extent described below.
I need the following part over an algebraic closure of \(\mathbb F_2\).
Let \(S\) be a finite set of distinct sites in the Euclidean plane, of positive diameter.
For the four shapes specified below there is one spectral point \(F_S\) for which a label of \(q\ge1\) choices shared on the nonempty subset \(P\) has value
\[
           F_S(\Delta_P(q))=q^{W(P)/W(S)} .
\]
Here \(W\) is the semiperimeter of the convex hull, equal to length for a segment and zero for a point.
Only convex hulls that are points, segments, triangles or rectangles are needed for [the fixed number of petals](../Ope26ad/Yin_U001.md#ope26ad-u001).
This distinction matters because a price given by averaging the logarithms of cut ranks need not give a spectral point on direct sums.

<a id="prices"></a>
## Spectral points and restriction

I used the following conventions of [Section 2, pp. 7–11](../../../literature/pdf/Ope26i.pdf#page=7).
A tensor on a fixed set of at least two parties has one finite dimensional vector space at each party over the given field.
Write \(X\le Y\) when one linear map per party takes \(Y\) to \(X\).
Tensor products group factors by party and direct sums separate the two blocks at every party.
A spectral point \(F\) takes nonnegative real values, preserves zero and the scalar unit, is monotone for this order, multiplicative for products and additive for direct sums.
The tensor \(\Delta_P(q)\) sums the \(q\) tensors with the same basis index at all sites of \(P\), using scalar slots elsewhere.
Two sites give a wire.
For nonzero tensors take the price \(H=\log_2 F\), allowing one common positive multiplier.
A spectral space has such compatible prices on each finite set of positive diameter, with indices at a common site grouped together, trivial slots immaterial, and the price of a binary wire equal to distance.
A spectral flat of dimension \(a\) is a Euclidean \(\mathbb R^a\) with these prices.
Write \(\delta(P)=H(\Delta_P(2))\).
A one-site tensor has price zero if nonzero.

Comparison of powers gives \(H(\Delta_P(q))=\delta(P)\log_2q\).
The multiplier for a finite set \(S\) is \(\delta(S)\) since full diagonals are sums of units.
Projection of a diagonal to a wire and gluing along trees bound \(\delta(S)\) between the diameter and a spanning tree length.
For normalization after dropping sites I checked the binomial argument on p. 8, also given in [the sunflower construction](../Ope26ad/Yin_U001.md#ope26ad-u001).
If the multiplier vanishes the tensor rank bound gives price zero on the subset for every nonzero tensor there.
If positive, projection to a single binomial block and assembly by a direct sum lose at most a polynomial factor in the power.
This gives normalized additivity on the smaller support.
The ordinary sum estimate (2.3) follows by identifying output spaces.
At fixed format, powers of order \(n\) on a Zariski closure lie in the same span as powers on the original set, since linear tests of these powers are polynomial.
The dimension is polynomial in \(n\), so (2.3) gives Lemma 2.1 after division by \(n\).
For a degeneration by a parameter I use this over the infinite algebraically closed field.

Contracting a wire with a tensor moves an index of dimension \(q\) at cost at most distance times \(\log_2 q\), in both directions.
This proves (2.2), including identification at distance zero.
It gives well-defined prices on completions and pointed ultralimits since on each bounded ball every fixed tensor has bounded price by moving its indices together.
The diameter and tree bounds keep the normalizer of each nondegenerate limit set positive and finite.
The spectral identities pass to the limit along with compatibility.

### Comparison and extension of the field

For Lemma 2.2 I checked the separation and cancellation on p. 10.
In the localized additive group completion, sums of restriction differences divided by nonzero tensors form a cone over the nonnegative rationals.
Its order bounds every fraction \(t/s\) of tensors with \(s\ne0\) between zero and the rank of \(t\), and flattening rank excludes \(-1\) from the cone.
Adjoining \(-z\) for \(z\) outside the cone still excludes \(-1\).
Thus the unit functional extends one rational direction at a time by the ordered interval of possible values, giving a state on the original cone with value at most zero on \(z\).
The integer bounds give compactness in the product topology.
Minimizing at \(z\) and successively on all coordinates gives an extreme such minimizer by intersection of compact faces.
Multiplication by either \(s/(1+s)\) or \(1/(1+s)\) preserves the cone.
Both have strictly positive state value by the rank bound and their sum is one.
The resulting normalized states must coincide with the extreme state, proving multiplicativity by taking the ratio.
Thus strict positivity at every spectral point forces membership in the cone.

For \(F(X)<F(Y)\) everywhere on the compact spectrum of the fixed parties, choose \(b\) so \(bF(Y)>(b+1)F(X)\) everywhere.
Clearing denominators for \(bY-(b+1)X\) and adding a common summand yields
\[
           bcY+w\ \ge\ (b+1)cX+w
\]
for a nonzero tensor \(c\).
Reserve \(qcY\ge w\) and trade the other \(qbcY\) in \(q\) successive steps using the returned summand.
This gives \(c'Y\ge c'X\) for \(c'=q(b+1)c\).
Reuse \(c'\) and dominate it by its rank to obtain \(K Y^m\ge X^m\) with \(K\) independent of \(m\).

For Lemma 2.3 I only need extension from \(\mathbb F_2\) to its algebraic closure.
A missing tuple of evaluations would already be missed on a finite list by compactness, with separation by a rational polynomial using squared distance.
After clearing denominators the polynomial is the difference of two tensor evaluations, adding the same unit to avoid zero.
Strict comparison over the closure supplies the fixed \(K\).
At fixed \(m\) the coefficients in the restriction lie in a finite extension.
Powering it \(n\) times still gives only one map per party.
Expand each such map in a field basis and apply a linear functional sending \(1\) to \(1\).
The number of summands is bounded by the extension degree to the number of parties, independently of \(n\).
After taking \(n\)-th roots and then letting \(m\) increase the reversed inequality over the base field is impossible.
I need no specialization for transcendental extensions.

<a id="geodesics"></a>
## Inserting and moving sites

For the interval assertion of [Theorem 3.1, pp. 11–13](../../../literature/pdf/Ope26i.pdf#page=11) I checked the argument with the old tensors and the two new binary wires as generators.
The target values of the wires have logarithms adding to the old distance.
Contracting at the new party leaves a matrix of rank at most two to the smaller wire multiplicity, besides the old factors.
The target product therefore bounds every contraction in the old point and equality holds for balanced multiplicities by identity contraction.

Failure to meet all targets gives finitely many generators and a uniform multiplicative discrepancy by compactness.
Giving them equal large exponents and either doubling or deleting one at a time gives the variants on p. 12.
Their integer coefficients can be chosen so the sum of target values is below half the original while at every actual point at least one variant dominates strictly.
Lemma 2.2 then compares all powers with a fixed factor.
Contracting at the added site leaves the old full diagonal on the copies on the balanced side.
On each variant branch the pulled-back covector can be arbitrary on the product of the wires, which still gives the same rank bound.
The exponential discrepancy contradicts the comparison.
For infinite spaces use a pointed ultralimit over the finite subsets containing the given endpoints, with the new site at bounded distance.
The extra optimization over stars in Theorem 3.1 is unnecessary.

In [Lemma 3.2 and Proposition 3.3, pp. 13–16](../../../literature/pdf/Ope26i.pdf#page=13), creation and deletion on the exterior algebra satisfy \(D_j L_i+L_iD_j=\mathbf1_{i=j}I\) over the integers and in characteristic two.
For an index of dimension \(Q=q^n\) the auxiliary wire on degree \(b\) has size \(R=\binom Qb\).
The products in the two orders give alternative factorizations through neighboring sizes \(R_+,R_-\) with ratios to \(R\) given by \((Q-b)/(b+1)\) and \(b/(Q-b+1)\).
The displayed choices of \(b\) yield opposite logarithmic exponents \(s,-s\), even at \(s=\pm1\).
Dividing by the supplied wire value, the two terms in Lemma 3.2 therefore have equal limiting \(n\)-th root at the stated choice of \(s\) from the endpoint ratio.
It is allowed by (2.2).
This gives convexity of the price in one index.

For several indices the same identity splits the endpoint price bounds after subtracting the supplied wire prices.
For the chosen coordinate the difference of the two slices changes from \(D\) to \(\min(D,c)\) or \(\max(D,c)\) by the alternate implementations at the endpoints.
The price shift \(c\) can be the midrange by the same ratio calculation.
Every other coordinate's upper and lower bounds on differences are preserved since minima commute with adding a constant.
After a fixed number of rounds the nominal tables at the leaves have differences of oscillation at most \(\varepsilon\) in each coordinate, with the asymptotic errors tending to zero at fixed depth.
Telescoping therefore approximates each table by a sum of single-coordinate terms to within the number of marks times \(\varepsilon\).
Their averages depend only on marginals.
Independent relocation at a leaf thus gives the coupled bound there up to twice this error, and the original table dominates every leaf table.
Recombination costs \(1/n\) per split for normalized prices.
This proves the joint convexity used in (3.4) by synchronizing the ends of a wire.
The estimate gives uniqueness of interval points.
Inserting midpoints for all pairs repeatedly, taking unions and completing gives the asserted geodesic space since (3.4) passes midpoints to limits and bisection constructs segments.

<a id="crossing"></a>
## The shifted crossing and the squared distance bounds

I checked [Theorem 4.1 on pp. 16–19](../../../literature/pdf/Ope26i.pdf#page=16) as follows.
On the integer exterior algebra assign mode \(i\ge0\) energy \(i+1/2\).
The divided derivatives give integral binomial coefficients even for negative powers.
Creation and deletion in the \(j\)-th differentiated field shift energy by the exponent plus \(j+1/2\).
For a normal product between fixed states the deletion modes must come from the input and creation modes from the output.
For two blocks, a fixed exponent determines the intermediate energy and there are only finitely many states at that energy.

Moving deletions past creations gives a signed sum over partial matchings.
The scalar for a matched pair comes from differentiating \(1/(z-w)\) with divided derivatives of orders \(i,j\), giving numerator \((-1)^i\binom{i+j}i\) at pole order \(i+j+1\).
For the reversed product the sign of each reversed pair cancels the sign from reversing that kernel.
Unmatched factors contribute a fixed normal product in the common ordering.
For each of its monomials the total power at the creation side bounds every contracted mode because all contributing creation powers are nonnegative.
Thus one can remove the finite cutoff coefficientwise.
After multiplication by \((z-w)^{h+h'-1}\), partial matchings leaving a field on each side cancel as polynomial expansions.
Full matchings leave the difference of the two expansions of a simple pole, with the determinant and signs in (4.1) from interleaving and permuting the pairs.
These are identities over the integers.

At the coefficient with powers \(-s-1,s\), the two intermediate energies are at most \(E+H+s\) and \(E+H-s\), respectively.
The multiplier degree and the number of possible cardinalities and half-integer energies of the two lists give only polynomial factors in the block count.
Cauchy–Binet on the Pascal matrix still holds on the energy downset because a nonzero minor requires the column indices in increasing order to be bounded by the corresponding row indices.
Thus each block of the coefficient pairing is a product of two unit triangular matrices up to signs, invertible over the integers.
Removing the empty state leaves the indicated wire of size \(D(H)-1\).
The partition product on p. 19 gives mean energy asymptotic to \(A/\lambda^2\) by integration by parts and variance \(O(\lambda^{-3})\) by independent occupations.
Chebyshev concentration at mean asymptotic to \((1-\varepsilon)H\) and the upper exponential bound at \(\lambda=\sqrt{A/H}\) give \(\log_2 D(H)\sim2\sqrt{AH}/\log_e 2\).
Consequently the shifted sizes have exactly the two required upper exponents.

### From norm rigidity to rectangles

On [pp. 19–23](../../../literature/pdf/Ope26i.pdf#page=19), failure of (4.2) gives an open interval of shifts for which both internal exponents are strictly below the respective dual norms \(A_\pm\).
Moving both centers along opposite maximizing directions saves twice the displacement times that difference to first order, before normalization.
The four terminals and both pairs of centers are realized at one fixed scale before taking powers.
Ordinary addition cannot pay for two strict exponential savings.
The norm derivatives at smooth unit vectors have the dual ball as their closed convex hull since such vectors approximate each unit vector and their norming functionals approach its support value.
In dimension two this density also follows by restricting the norm in each affine chart to one variable, where a convex function has at most countably many corners.
Convexity extends (4.2) to the ball and substitution of the sum and difference yields the reverse parallelogram inequality.
Thus the norm comes from an inner product.

For two geodesics from a point at equal-parameter distance \(cr\) at time \(r\), the map \(H(u,v)\) on p. 21 preserves affine interpolation.
Indeed (3.4) bounds the two distances to the boundary geodesics by \(cv,cu\) with sum exactly their separation.
Uniqueness gives the asserted point.
The speed in each direction is independent of the interior basepoint by contracting toward an interior point beyond the second basepoint, then reversing the comparison.
This gives a seminorm by the triangle inequality.
It is Euclidean by Lemma 4.2 in rank two and immediate otherwise.

At the midpoint of a segment blow up the two halves and a third geodesic.
The ratios of each equal-time distance to time are nondecreasing by (3.4), giving linear separation in the limit.
For the two opposite rays the triangle inequality through a fixed point of the third ray then forces the sum of the two comparison cosines to be nonpositive as the common ray parameter increases to infinity.
Returning to the original distances gives (4.3), with equality forcing linear separation already on both original sectors.
Bisection yields the squared distance bound (4.4).
Two applications of (4.3) to a diagonal and the triangle inequality give (4.5), with a common midpoint and equality on both diagonals in the sharp case.
For a rectangle this fixes distances to the center on each side.
Using (4.3) through the center and (4.4) along a side gives the cross distances to the opposite endpoints.
I checked the remaining interpolation on p. 22 by (4.5) on the partial rectangle and by the convexity of the squared distance minus its Euclidean model, with equality at the endpoints and one interior point.
The result extends by continuity.
This suffices to fill squares and to bound all the squared distances used below.

<a id="existence"></a>
## The plane needed for the prices

For the existence step in Theorem 1.2 on p. 3, assume that there is no spectral plane over \(\mathbb F_2\).
A spectral line follows from a wire and the geodesic extension, by rescaling a segment and passing to a limit.
Thus the largest dimension is \(k=1\).
Even approximate square corners converging to the six distances of a unit square at suitable scales would supply the missing plane by taking limits, filling the square as above and blowing up at its center.
These are the geometric inputs to the following proof by contradiction.

* Under this assumption, [the routing and approximation argument](Yin_U002.md#ope26i-u002) uses exclusion of the square and local tests against spectral prices to supply the tagged permutation approximations in Theorem 10.1.
* The same assumption gives [bounded degree graphs and exact descent](Yin_U003.md#ope26i-u003) to networks using tagged permutations in Proposition 14.1.
* [The amortized simulation and diagonal contradiction](Yin_U004.md#ope26i-u004) combine these constructions and rule out the assumption on pp. 74–84.

The three linked checks were conducted separately as parts of the same source inspection.
For the passage to the algebraic closure, extend evaluations on finite lists of wires by Lemma 2.3.
Exhaust the rational plane by finite lists containing the origin, take a pointed ultralimit and complete as on p. 30.
No change of characteristic is needed.

<a id="shapes"></a>
## From the plane to the four shapes

I checked [Section 5, pp. 23–27](../../../literature/pdf/Ope26i.pdf#page=23) for these shapes.
Along any translation line a placement price is convex and bounded above by transporting all legs together, hence constant.
Dilating and dividing by the dilation gives a nondecreasing bounded quotient since the collapsed price is zero.
Lemma 5.1 takes the limit at infinity, with the diameter and tree bounds preserving positive normalization on every nontrivial support.
It suffices to use this one homogeneous price system.

For Proposition 5.2, a label of \(q\) choices is already present at \(r\) sites.
On p. 24 ordinary polynomial interpolation with \(2r(q-1)+1\) choices enforces
\[
           g=h+\sum_{j=2}^r v_j-(r-1)v_1
\]
on the old label \(h\), a new label \(g\) and local labels \(v_j\).
On this support \((g-h)^2\) is a sum of local weights by substitution in the cross term, since \(h\) is available at each old site.
Degenerating by the integer powers retains just \(g=h\).
Then \(\sum_{j=2}^r v_j^2-(r-1)v_1^2=\sum_{j=2}^r(v_j-v_1)^2\) on the support.
A second degeneration returns the independent old-site diagonal.
Lemma 2.1 justifies each specialization since total powers on the support are nonnegative.
Passing to powers of the input removes the constant size factor.
This yields the increment bound and, by adding sites one at a time starting at the intersection, submodularity for intersecting sets.

Copying at an existing site is free, so convexity and discarding give invariance under adding sites in the convex hull.
For Minkowski sums take one leg for every pair of vertices and move from the first to the second of each pair.
The midpoint placements and homogeneity give subadditivity.
Appending successive translates by a vector \(v\) uses submodularity, with each increment at most the first.
After \(m\) steps the convex hull contains a segment of length \(m\|v\|\).
Taking \(m\) large gives the reverse inequality for adding a segment.
This gives the rectangle cost.

For the triangle bound on pp. 24–25, the progression-free set of size \(n^{1-o(1)}\) used there can be checked by the sphere argument.
Use \(\lfloor\sqrt{\log_2 n}\rfloor\) digits in the largest even base whose corresponding power is at most \(\lfloor n/3\rfloor\), and use just the lower half of the digit range.
There are no carries when checking sums of two vectors.
Selecting a common squared norm loses at most one plus the digit count times the squared base, a factor \(n^{o(1)}\).
Translate by one to get positive integers.
A midpoint on that sphere forces equality.
The three permitted differences on p. 25 then force the two successive differences to coincide.
Each incident pair determines the whole triple, giving a diagonal of size \(n^{2-o(1)}\) from the three wires of dimension \(n\).
Thus the price of a triangle is at most its semiperimeter.
The sum of the triangle and its reflection is the sum of the three oriented edge segments since their subset sums consist of zero and the vertex differences.
Segment additivity and the upper bound on both triangles force equality for both.
Normalizing by the cost of the full rectangle now gives all evaluations required in [the placement on p. 9 of the sunflower paper](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=9).

### Scope of acceptance

I accept the stated planar application of Theorem 1.1 with the checks above and the three linked checks of the contradiction.
In particular the approximations used inside the exact descent have their data exposed and are uniform over the ordered frames.
The simulation of a tick uses the weaker pointwise guarantee at its separate pins, uniformly over their joint assignments.
The compilation and repetition costs in the final argument include the open bits.
The approximation gap is used only while the maximal dimension hypothesis holds.
The last selector makes the difference of the two tensors the very identity whose price strictly exceeds the error bound.
No identification of prices for arbitrary shapes, isometry invariance of all tensor prices, higher dimensional exclusion argument, or companion formalization was reviewed for this conclusion.
