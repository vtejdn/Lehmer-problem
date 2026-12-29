---
author: Yin
---

# Mixed differences, degrees of zeros and the cost of a logarithmic derivative

<a id="finding"></a>
## Independent examination of C983 v1

At 2026-12-29T16:18 UTC I completed an isolated review for Sheng Yin of the full statement and argument of [C983 v1](../../claims/Yin_C_G0983_v1.md#differences).
I had no part in developing the proof.
I formed and reported my initial findings from the supplied text and the relevant mathematical inputs before consulting assessment decisions, earlier findings or the strategy comparisons.
I received no proof discussion or author defense.
The initial SHA-256 digest was `ED99FD3241D954BEB7F5549FAC210BCA97E4485DB67CDBA4F36780EFF49CEA9B`.
I found that S26 describes a related evaluation problem without recording use of the later zero count in C904 v287.
I checked that the sole change in the reviewed text, SHA-256 `82B83525A8092E2E6396C447B8EA5E30FD8DEE7041FB8CFEB6B3897C7151B50B`, corrects that attribution.
I find the stated bounds and examples valid at their indicated scopes.

### Height and order of a difference

For each numerator and denominator the finite Gauss contributions and the circle means sum to its root heights with multiplicity.
Indeed the normalized finite weight times the local logarithm equals the integer prime order times \(-\log N\mathfrak p/[K:\mathbb Q]\), so the conventions of C904 and C975 agree.
Coprimality turns the sum of those two root contributions into the weighted absolute orders in (3).
Roots at zero and torsion points contribute zero mass, and zeros on the circle have integrable logarithms.
Multiplication adds the three coordinates almost everywhere, proving the triangle inequality even after cancellation.
Comparing both leading coefficients at each place gives the projective height \(h(c)\le T(F)\).
All positive order differences have order zero at zero, and for \(B=F/c\) their leading quotient is one.
Thus triviality of their finite nonzero divisor forces them to be one, which proves the cube degree cutoff by inclusion and exclusion.
The same cancellation works separately for each factor fixed in one of the differenced coordinates, even with negative powers.

Along each edge in direction \(i\), \(D_i f\) is half the logarithmic vector of a conjugate of \(s_iB/B\) or its inverse.
The quotient's nonzero divisor excludes a scalar monomial, exactly the exclusion needed for the minimum \(c_*\) in C904 v282.
For noise on a subset of coordinates the expectation is a contraction for every \(-1\le t\le1\), and differentiating the Walsh monomials at one gives precisely the sum of the half differences on that subset.
At the interpolation endpoint the absolute derivative weights for \(j>0\) equal the factorial ratio \((r!)^2/((r-j)!(r+j)!)\le1\) times \(r^2/j^2\).
Including the weight for \(j=0\) costs at most \(3r^2\) in total, also for \(r=1\).
Subtracting complementary sums doubles this cost.
The fourth moment of a real sign sum is \(3(\sum_i a_i^2)^2-2\sum_i a_i^4\).
Hölder followed by the Euclidean triangle inequality under the integral gives \(c_*\sqrt{k}\le6\sqrt3\,r^2\|f\|_1\).
Since \(\|f\|_1=2T(B)\le4T(F)\), the constant in (2) follows.

### Degrees forced by the alternating actions

The strict decrease in the record definition rules out a degree drop of any power by the relative norm argument, and reciprocity holds below the stated Smyth threshold.
Consequently each torsion class is a singleton, so the block bound uses the original degree.
The oriented lifts or the correction by a double inversion give pure permutations fixing all other blocks pointwise.
Their direct product is perfect and fixes the intersection with any finite abelian extension, including an enlargement containing the finitely many torsion roots and poles.
Restriction from the compositum over that extension realizes exactly the required action.

A nonzero maximal difference survives on one orbit of monic irreducible factors meeting the original divisor.
Fixed torsion factors cannot support it.
Each orbit member contains a distinct conjugate of any chosen root of an occupied factor, bounding the dimension by its absolute degree.
On the simultaneous eigenspace decomposition some character is nontrivial in all the differenced positions.
Permuting the triples with one internal parity correction realizes every support of size \(l>0\) in a block.
Even subsets of internal reversals on this support give \(2^{l-1}\) distinct sign choices, independently in different blocks.
The ratio of successive counts decreases, and the count at \(l=t\) dominates every single binomial coefficient by the parity sum.
Thus the count dominates \(\binom{t}{m}\) for \(0\le m\le l\), with an empty block contributing one.
Splitting a sorted \(j\)-subset across the blocks gives the product lower bound for each \(j\) in (4a) on the same orbit.

For fixed \(j>C\) the power of \(d\) in \(\binom tj\) eventually beats \(d^C\) despite the logarithmic loss in the block size.
Normalizing the leading quotient of \(\lambda F\) gives the same \(B\), so an arbitrary algebraic scalar costs at most the factor two in this comparison.
For (4b) the degree cutoff selects full orbits over \(KL\), and division by their monic product removes exactly those zeros with all multiplicities.
The \(k\) single changes persist at the prescribed poles, whose degrees are at most \(d\).
Hence the remaining order is at most \(\min(k,j-1)\), including when \(j>k\).
The selected root heights sum to at most \(T(F)\), and the circle estimate adds at most \(N_j\log 2\) to their sum in bounding \(T(1/Q)\).
This proves (4b) and the count with multiplicity for each fixed exponent in the small height regime.

### Partial products and their critical points

Power stability separates every pole, and \(2\le k\le b/3\) leaves two unused positions for each replacement.
The nonzero values of \(U\) at the poles verify reduction, and the product \(H\) has order one in the mixed difference test.
For positive weights the leading coefficient gives \(\log W\), with finite pair maxima one.
On the comparison boundary even repeated labels give \(\Re F=W/2\ge1\) almost everywhere and \(\Re F>W/2\) outside.
Thus the numerator dominates on the circle and has no exterior zeros.
Reciprocating and scaling each exterior coordinate leaves polynomial dependence on the closed polydisk.
The continuous truncated integrals obey the successive submean bounds, and their boundary maxima decrease to the common limit by compactness.
Undoing the scaling and averaging costs \(kn\mu/d\), uniformly \(o(1)\) for \(n=1\) on shrinking records.
For every nonempty subset of size \(j\) and \(W\ne0\), only the \(j!\) products of the distinct first order terms survive at degree \(j\) in the alternating logarithm.
The factor \((-1)^{j-1}/j\) gives (7), whose nonzero coefficient excludes a monomial since the difference tends to one.

Changing one summand proves nonvanishing of both weighted power sums governing the first terms at zero and infinity.
For \(W=0\) the degree drops by exactly one, leaving no nonzero root when \(k=2\).
The preimage of the unused alternating group permutes at most \(k-1\) distinct nonzero roots.
If the kernel had trivial image in that simple group, a group of order at most \((k-1)!\) would surject onto a group of order \((b-k)!/2\), which is larger for the stated large \(b\).
Thus a lift fixing all these roots can change one label unique to a second selection, using two positions outside the union.
At a common nonzero root the changed summand would differ by a nonzero value, also for different weights and powers.
Transitivity on \(k\)-subsets proves (8).
Commutators lift a replacement while fixing roots of unity, and avoiding the label of an original power fixes that power as well.
Each possibility contradicts the same evaluation.
This argument concerns the nonzero roots of the reduced numerator, including the critical points of a squarefree partial product.

### Finite content and scope

At each rational prime primitivity gives a unit weight.
If it is unique then \(W\) is a unit, and otherwise two unit weights can be chosen uniformly above that prime.
For each replacement the sum over those places is unchanged by conjugation, and the two disjoint unused sets have \(M\ge k\ge2\) positions each.
Evaluation at a unit pole gives (11), and the next coefficient together with the leading coefficient gives (12) even when \(W=0\).
At depth \(s\) the eligible rows and columns in a matching class contribute at most \(u+u(u-1)+v'(v'-1)\) matches.
Integration charges the first term to the row depths and the two other terms to ordered pairs within their respective unused sets, since the two selected weights are units.
The excess above the row depth is bounded by the cross difference in (11).
Extending the row sum to all selected labels permits summation over all primes with the same points throughout.
Each difference has total finite depth at most \(E(2n\mu/d)\) by the order-one norm estimate for a nontorsion quotient of units.
The total coefficient after averaging is at most \(1+k/M+2(1-1/M)\), which proves (9).
Retaining only the numerator in the local maxima for \(\lambda F\) bounds its height below by the numerator root sum for every nonzero algebraic scalar \(\lambda\).
This sum is unchanged by scaling and is at least \(\log|W|-C(U)\) when \(W\ne0\).
For \(n=O(d)\) and \(\mu\to0\), first fixing the index in \(E\) and then taking it large gives uniform vanishing of the loss independently of the primitive weights.

### Sources and limits of the finding

I checked the cited mathematical interfaces and their selected decisions, using the established alternating block theorem at its stated scope.
I checked the relevant bindings in [the block review](Yin_R_G0562_v270.md#finding) and [the pure permutation review](Yin_R_G2436_v1.md#finding) without repeating the classification arguments underlying the block theorem.
The source records support the height and reciprocity conventions used here.
The moment expansion and interpolation give the constants directly, without invoking a sharp moment or polynomial derivative inequality.
I found no unresolved source dependency in this argument and did not re-audit the original external proofs.

The zero count concerns each nonzero combination of a primitive list with the stated degree and height restrictions.
The exponents in (12) differ on only two positions, outside the separated sum test.
The delayed Salem trace calculation compares the measure of an integral lift and supplies no premise here.
On a hypothetical shrinking Salem sequence the unique exterior conjugate precludes collisions under powering by transitivity.
Thus the construction allows growing \(k\) even there, but its new zeros prevent an inference for fractions confined to the original inverse pairs.
This finding covers the intermediate Claim only and gives no completion assessment of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_G0983_v1.md#differences) | All commuting actions, (1)–(4), factor criterion, normalization, interpolation and sign averages. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0983_v1.md#degree) | Abelian extensions, orbit dimensions, every admissible index in (4a), scalar uniformity and removal with multiplicity in (4b). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0983_v1.md#derivative) | All weights in (5), positive weights in (6), limiting bound and every subset in (7) for nonzero total weight. |
| [Finding](#finding) | [Zeros](../../claims/Yin_C_G0983_v1.md#zeros) | Signed weights, zero total, distinct selections and powers, (8), torsion and original powers. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0983_v1.md#content) | Primitive weights, all primes and depths, (9)–(12), arbitrary scalars and uniform limit. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0983_v1.md#limits) | Corrected attribution, scope of the zero and separation tests, Salem specialization and limits. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v282.md#statement) | Reduced pair, field invariance, scalar monomials and (2) for the nonmonomial edge quotient. |
| [Finding](#finding) | [Minimum proof](../../claims/Yin_C_G0904_v282.md#slice) | One-variable determinant, disk coefficient and product formula giving the absolute minimum. |
| [Finding](#finding) | [Root sums](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), actual degree, multiplicities and normalization after extension. |
| [Finding](#finding) | [Fourth moments](../../claims/Yin_C_G0973_v1.md#lower) | Comparison of sign expansions only, with the linear real constant checked directly. |
| [Finding](#finding) | [Pure actions](../../claims/Yin_C_G0953_v1.md#inputs) | Power stability, orientations and three-cycles fixing all other roots. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, unit and reciprocal hypotheses, norm descent and all positive powers. |
| [Finding](#finding) | [Alternating blocks](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, original degree, common size and independent actions. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Large block sizes, simplicity and independent alternating factors. |
| [Finding](#finding) | [Orientations](../../claims/Yin_C_G0345_v274.md#statement) | Alternatives used to realize pure cycles. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even inversions or coherent representatives fixing all other blocks. |
| [Finding](#finding) | [Reciprocal coordinates](../../claims/Yin_C_G0904_v28.md#contraction) | Method of scaling and successive maximum principles, adapted to the joint integral. |
| [Finding](#finding) | [Finite norm](../../claims/Yin_C_G0345_v730.md#statement) | Order one for units of infinite order, all finite places and height envelope. |
| [Finding](#finding) | [Norm proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | Vandermonde bound, degree and division by the exponent at order one. |
| [Finding](#finding) | [Disk quotient](../../claims/Yin_C_G0980_v14.md#height) | Exterior roots and reversal for a single inverse pair. |
| [Finding](#finding) | [Disk count](../../claims/Yin_C_G0980_v14.md#count) | Scope of the one-pair comparison. |
| [Finding](#finding) | [Selection question](../../strategies/Yin_S_G0059.md#selection) | Growing sets and the single exterior pair as context. |
| [Finding](#finding) | [Zero count](../../claims/Yin_C_G0904_v287.md#simultaneous) | Primitivity, degree and height bounds for each nonzero combination. |
| [Finding](#finding) | [Origin of the count](../../claims/Yin_C_G0904_v287.md#origin) | Identification of the separate construction test. |
| [Finding](#finding) | [Rational functions](../../strategies/Yin_S_G0026.md#evaluation) | Related evaluation problem only. |
| [Finding](#finding) | [Separated sums](../../strategies/Yin_S_G0037.md#separated-sums) | Earlier integer divisibility test as context. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0953_v1.md#bound) | Failure of condition (1) for the exponent differences in (12). |
| [Finding](#finding) | [Delayed lift](../../ledger/Yin_L_G0480_v1.md#derivative) | Integral trace construction (2) used for comparison. |
| [Finding](#finding) | [Trace cost](../../ledger/Yin_L_G0480_v1.md#cost) | Logarithmic measure in (3) for comparable delay and trace degree, comparison only. |
| [Finding](#finding) | [Height conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, root formula, zero roots and multiplicities. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered Jensen formula and integrable circle zeros. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 and the strict threshold used for degree records. |
| [Finding](#finding) | [Sign sums](../literature/LO94/readme.md#edition) | Recorded first and second moment comparison on page 101 only, without invoking the sharper constant. |
