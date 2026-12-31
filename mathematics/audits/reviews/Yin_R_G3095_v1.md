---
author: Yin
---

# Independent review of minimum weights and divisibility in C1015 v4

## Finding

I found no mathematical gap in the stated restrictions, the finite precision realizations or their claimed limitations.
I completed this isolated review for Sheng Yin at 2026-12-31T09:59 UTC as a separate Codex agent with no role in developing the proof.
I checked the entire working [C1015 v4](../../claims/Yin_C_G1015_v4.md#statement) with SHA-256 `F2BCDB16CB4C8FC55C953E76AF37B81AEDDE7B8486A2E2E7BCB8BA9EFB6778B5`.
The delegation supplied the project scope and adoption information for earlier work.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the cited decisions and the relevant parts of R3090 and R3091.
This finding concerns the intermediate claim alone.

### The two terminal weights

The separating cut hypothesis makes every exponent of \(q\) nonnegative, so only primes dividing \(b\) can occur in denominators of \(F\).
If \(D<2h\), a selection of weight \(D\) other than the terminal pair has at most one nonterminal and at most one terminal.
Its effective exponent is at most \(r\), strictly below \(2r-2\delta\) even for \(r=3,\delta=1\).
Clearing the latter denominator leaves the unit \(a^{2r-2\delta}\) modulo \(b\).

For \(D\ge2h\), at weight \(kh\) the exponent of \(\rho\) after normalization is \(k-|S|+\sigma(S)\).
One terminal forces this exponent to be at least one, even if its weight is less than \(h\).
It vanishes precisely for \(k\) vertices of \(H\), or for both terminals and \(k-2\) vertices of \(H\) when \(D=2h\).
The second case allows unequal terminal weights.
The internal edges of the pair, of the selected nonterminals and between the two sets contribute separate powers of \(t\).
This gives (1) since integrality makes the normalized coefficients of positive degree vanish modulo \(b^r\).
Modulo \(b^2\) only edgeless selections survive, giving exactly the correction on \(H\setminus N\) for nonadjacent terminals at equality.
This reduction of the summands works inside the terminal part before any claim of integrality there.
At the top degree of \(Z_H\) the valuation is \(2e(H)v_p(b)<r|H|v_p(b)\) because the nonempty proper set \(H\) has an edge leaving it.

### The valuation on all degrees

Grouping the terminals together preserves additivity of the separating indicator in (8), including when both terminals are outside \(L\).
Every internal edge occurs once since distinct parts of \(L\) have no edges between them.
For the product valuation, the largest minimizing indices give the unique minimizing pair at their summed degree.
Any different pair at that degree increases one of the indices beyond its largest minimizer.
This prevents cancellation there for arbitrary real \(\gamma\) in the stated interval.

For a selection of size \(j\) in a part, the contribution \(r\sigma(S)+(r-\gamma)(w(S)/h-j)\) is nonnegative and exceeds \(\gamma\) for a single terminal.
Removing one endpoint per internal edge yields \(e(S)\ge j-\alpha(J)\).
Thus for \(j>\alpha(J)\) the lower bound in units of \(\nu\) is at least \(-\gamma\alpha(J)+(2-\gamma)(j-\alpha(J))\).
For \(j\le\alpha(J)\), the bound \(-\gamma\alpha(J)\) follows immediately.
The constant coefficient gives the upper bound zero.

If the outside is nonempty then \(g>1\) for either permitted choice of \(L\).
At most \(r|U|\) parts can change, so the net increase for nonempty \(U\) is at least \(\nu|U|(r(g-1)-\gamma(g+rA))>0\).
For \(L=V\) the only outside selection is \(U=\varnothing\).
Consequently integrality forces each empty-selection factor to have valuation zero.
All integer degrees participate in this argument, including those between multiples of \(h\).
At degree \(kh\) the factor \(\rho^k\) adds \(r\nu k\), leaving the lower bound \(\gamma\nu k\).
Taking the supremum for each coefficient avoids any need for strict separation at \(\theta\).
The exact nonterminal polynomial gives (4), and reduction modulo \(b^2\) gives the cap in (3).

For \(g\ge2\) the comparison with \(r/(rA+2)\) reduces to \((g-2)(1+rA)\ge0\), and the cap of two also suffices when \(L=V\).
The positive linear coefficient of a part meeting \(H\) is at most \(2A\) by the two color classes.
Multiplication over the primes dividing \(b\) gives (5), and \(rk/(rA+2)<1\) for \(k\le A\) gives (6).
On the path of \(2n\) vertices the matching and alternating set give \(\alpha=n\).
With \(n=2k-1\) and \(k\) a power of two, compressing the mandatory gaps gives \(\binom{3k-1}{k}\).
The factors \((2k+i)/i\) for \(1\le i<k\) are units at two and \(2k/k=2\), including the empty product for \(k=1\).
Since \(2rk-(rn+2)=r-2>0\), divisibility of \(b\) by four contradicts (6).

### Integral prefixes and cubic examples

At \(h=1\) scaling gives exponent \(r(w(S)-|S|+\sigma(S))+2e(S)\) of \(b/a\).
A vertex of weight \(M>|W|+K+1\) makes this exceed \(rK\).
Undoing the scaling gives valuation at least \(r(K-j)v_p(b)\) through degree \(K\), sufficient at every possible denominator prime.
Only \(W\) has weight \(|W|>K\), and it contains both terminals or neither.
Its coefficient \(q^{c(W)}\) lies strictly between zero and one by connectivity.

The square has two independent pairs, four adjacent pairs and four triples with two edges each.
For the square with the attached path, splitting at \(y_1\) gives the sum \((1+X)(1+4X+2X^2)+X(1+3X+X^2)=1+6X+9X^2+3X^3\).
Thus the respective \(I\) and \(Z\) reduce to one at two and three.
The binomial expansion gains at least one power of \(p\) per \(p\)-th powering even at \(p=2\) and initial precision one.
The chosen multiplicity makes both polynomials congruent to one modulo \(p^{sP'}\), enough for both requested congruences.
The top independent counts two and three also give bounded \(b\) under (6) regardless of the number of copies.

In the circular cubic graph the selected column pairs have two omitted columns between them.
In the other graph the reversed coloring allows all matching edges, and each leaf gains two distinct neighbors even for two copies.
The cyclic leaf edges connect the matched pairs of copies and preserve the induced unprimed graph.
In each case the terminal edge and the two specified detours are pairwise edge-disjoint, so the singleton cut realizes the minimum three.

### Ladder counts and lifting

For \(b=2^s\) with \(s\ge2\), every term of a ladder polynomial with an internal edge vanishes modulo eight.
Each proper run has two alternating row choices and the full even circle also has two.
Three or more runs give a multiple of eight.
For \(1\le j\le n\) occupied columns a path has \(n-j+1\) single runs and \((j-1)\binom{n-j+1}{2}\) pairs of runs by reserving the separating gap.
A proper cyclic run has \(n\) starts, and the two positive run lengths and two positive gaps give \(n(j-1)(n-j-1)/2\) pairs for \(2\le j\le n-2\).
Each configuration has exactly two choices of first run even for equal lengths, which explains the division by two.
These counts include the one-rung path and handle full occupancy separately on the circle.

For \(n=4k\) the single-run difference is \(2j-n\) for \(1\le j<n\), including \(j=n-1\), and zero at \(n\).
Halving gives the odd indices modulo two.
The cyclic two-run count is even, and the two path counts leave the even indices because the binomial difference is \(2(n-j)-1\).
The product term adds \((D_{2k}D_{2k-1})^2\) to \(D_{4k-1}\) over \(\mathbb F_2\).
The denominator reduces to one modulo two, so inversion preserves the difference divisible by four modulo eight.
For example at \(k=1\) the resulting \(R_1\) is \(X+X^2+X^3+X^4+X^6\), including the term above the circle's independence number.
Multiplication of both sides of the identity for \(D_{4k-1}+Y\) by \((1+X)^2\) gives \(X+X^{4k}+X^{2k+1}+X^{2k+2}\).
Cancellation in the polynomial ring and expansion of \(f_k+f_k^2\) verify (9).

The triangular family \(\overline A_n\) spans all polynomials with zero constant term by degree elimination.
Products give the correction modulo four and their squares give \(1+4(f+f^2)\) modulo eight.
Using \(f_k\) cancels both extra terms in (9), leaving \(1+4X^k\).
Squaring then raises the precision one step since \(2j\ge j+2\) for \(j\ge2\).
Each inverse of a ladder factor can be replaced by a nonnegative power because the factor raised to \(2^m\) is one modulo \(2^{m+1}\).
At each step \((T-P)/2^j\) belongs to \(R[X]\) and has zero constant coefficient.
Its reduction corrects the whole difference since \(P\equiv1\bmod2\), also in degrees above \(\deg T\).
Precision one already holds for the empty product.

### Equality and graph completion

For adjacent terminals the singletons contribute \(-2\rho X\) and the pair contributes \(tX^2\).
For nonadjacent terminals with their prescribed neighbors, selecting neither, one or both yields respectively \((1+X)^2\), \(-2\rho X(1+tX)(1+X)\) and \(X^2(1+tX)^2\).
Thus \(Q\equiv1\bmod2\) in either case, and the geometric inverse has error \((1-Q)^m\) divisible by \(2^m=b^{4K}\).
Extra groups of \(2^m\) rungs preserve the congruence and ensure \(|W|>K\).
For \(\delta=0\) the two isolated vertices in \(H\) yield \(I_H\equiv1+X^2\bmod2\).

The four paths have odd length and pairwise disjoint edges.
Attaching the outside path raises the degree of \(a_1\) to three, gives each path vertex degree at most three even for a single ladder, and increases a chosen ladder degree by one at most.
The path and each ladder can be colored successively.
Each doubling joins two connected copies by a nonempty matching between opposite colors and increases every deficient degree by one in both copies.
It introduces no edge within the original \(W\) and terminates with degree four throughout.
The original paths and the singleton terminal cut still give minimum four.
All added vertices can receive weight \(M\), so the scaled congruence, (1), (2) and the failure at \(|W|\) hold in the completed graph.

### Scope and source evidence

The cut definition specializes exactly with \(a=b-1\) and \(\lambda=q^{-r}\).
The linear term recovers the first size restriction since \(b^r\mid |H|\).
Toggling one color class sends nonseparating cuts to separating cuts and complements the crossing edges, so the effective exponents lie between zero and \(|E|-r\).
This verifies the common denominator in the full test grouping all selections of each weight.
Toggling \(v\) gives strictness at one using a neighbor other than \(u\).
The odd degree comparison requires integrality and this sign.
The cubic examples fail integrality and the quartic graphs have even nonterminal degrees.
The cited earlier findings cover these comparison interfaces.
The arithmetic proof here uses elementary calculations and invokes no external theorem or literature audit.
I found no missing source input in this scope.
The analytic measure estimates and the roots of unity arguments of the earlier versions lie outside the inputs used here.

For a component with \(a_J=A\), (6) gives \(v_p(b)\le(a_J+2/r)\min_{1\le k\le a_J}\frac{v_p(i_k(J))}{k}\).
Every count in the minimum is positive and \(i_1(J)\) restricts the possible primes, so taking floors proves \(b\mid B_r(J)\).
A uniform bound \(B_r(J)\le Cr\) would force \(r/b\ge1/C\) in the specified weight regime.
The uniform bound and the existence of integral examples with \(r/b\to0\) remain open here.
The graph may change with the precision in (7), and each constructed polynomial fails integrality in a later degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1015 v4 statement](../../claims/Yin_C_G1015_v4.md#statement) | I checked all hypotheses, both choices of parts, the quantifiers in (1) through (7) and the polynomial realization assertion. |
| [Finding](#finding) | [Arithmetic question](../../claims/Yin_C_G1015_v4.md#origin) | I checked the specialization and the role of the earlier comparisons. |
| [Finding](#finding) | [Minimum weight](../../claims/Yin_C_G1015_v4.md#threshold) | I checked the unique dominant pair, both terminal cases at equality and the obstruction at the top degree. |
| [Finding](#finding) | [Bounds for parts](../../claims/Yin_C_G1015_v4.md#valuation) | I checked (8), multiplicativity, intermediate degrees, strict separation and the limit in (3) and (4). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1015_v4.md#size) | I checked (5), (6) and the path count at every indicated power of two. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_G1015_v4.md#scaling) | I checked the allowed denominators, the integral prefix and the later nonintegral coefficient. |
| [Finding](#finding) | [Cubic constructions](../../claims/Yin_C_G1015_v4.md#copies) | I checked both polynomials, the multiplicities, the induced graphs and the terminal cuts. |
| [Finding](#finding) | [Ladder counts](../../claims/Yin_C_G1015_v4.md#runs) | I checked the open and circular counts, including full occupancy and the endpoints. |
| [Finding](#finding) | [Circular comparison](../../claims/Yin_C_G1015_v4.md#masks) | I checked the two parity counts, the product term, the inverse and (9). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G1015_v4.md#lift) | I checked the corrections at four and eight, higher powers and finite products in the entire polynomial ring. |
| [Finding](#finding) | [Terminal factors](../../claims/Yin_C_G1015_v4.md#terminals) | I checked both choices of adjacency, the inverse precision and the reduction of the independence polynomial. |
| [Finding](#finding) | [Graph completion](../../claims/Yin_C_G1015_v4.md#completion) | I checked simplicity, connectivity, coloring, degrees, the induced graph, the cut and the final weights. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G1015_v4.md#limits) | I checked the earlier sign and parity comparisons, the integer divisor and the conditional consequence of the proposed bound. |
| [Finding](#finding) | [C1015 v1 definitions](../../claims/Yin_C_G1015_v1.md#statement) | I checked the cut sum and original graph conventions in (1) and (3). |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G1015_v1.md#weights) | I compared the nonterminal count with the linear term in (1) of v4. |
| [Finding](#finding) | [Full coefficient test](../../claims/Yin_C_G1015_v1.md#congruence) | I checked the common denominator and the grouping by weight in the comparison. |
| [Finding](#finding) | [Sign at one](../../claims/Yin_C_G1015_v1.md#sign) | I checked the strict terminal flip at the chosen parameter. |
| [Finding](#finding) | [C1015 v1 decision](../../claims/Yin_C_G1015_v1.md#decision-exceptional-edge) | I checked the adopted scope of the arithmetic comparisons. |
| [Finding](#finding) | [C1015 v2 hypotheses](../../claims/Yin_C_G1015_v2.md#statement) | I checked the common rational edge number, integrality, sign and degree assumptions. |
| [Finding](#finding) | [Odd degrees](../../claims/Yin_C_G1015_v2.md#odd) | I checked the scope of the uniform exclusion and its application to the two examples. |
| [Finding](#finding) | [C1015 v2 decision](../../claims/Yin_C_G1015_v2.md#decision-odd-degrees) | I checked the selection of the odd degree estimate under its sign hypothesis. |
| [Finding](#finding) | [R3090](Yin_R_G3090_v1.md#finding) | I checked the earlier coverage of the coefficient, denominator and strict sign comparisons. |
| [Finding](#finding) | [R3091](Yin_R_G3091_v1.md#finding) | I checked the earlier coverage of the odd degree estimate with its hypotheses. |
| [Finding](#finding) | [S79 construction](../../strategies/Yin_S_G0079.md#mechanism) | I checked the definition of the two classes of cuts as context. |
| [Finding](#finding) | [S79 test](../../strategies/Yin_S_G0079.md#test) | I checked the common edge parameter and the need for integrality in every degree. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective to delimit the scope of the finite precision examples. |
