---
author: Yin
---

# Independent review of the strict endpoint minima on the Boyd panel

<a id="finding"></a>
## Exhaustion of the five exclusion rows and realization on the other three

A separate agent acting for Sheng Yin examined the two sections prepared for G0147 v113 and the accompanying J0200 certificate program and table on 2026-12-11 at 03:26 UTC.
The reviewer took no part in developing this census or its certificates and received the fixed material and dependencies without development dialogue, author explanations or prior findings on these results.
The supplied versions of the certificate table and verifier matched the installed copies byte for byte.
The twenty rational certificates determine the remaining eight strict projective costs.
Together with the previous panel, the numbers of rows at strict costs one through five are respectively \(9,25,8,2,1\).

For a simple integral complement with compact roots \(f\), the residue of \(Z=A_F/F\) at \(f\) is \(B(f)/((4-f^2)F'(f))\), by the defining congruence and the degree restriction.
Its contribution at a single tested coordinate gives the one-gap formula.
Taking the two-point divided difference multiplies this residue by \(-1/((s_1-f)(s_2-f))\), giving precisely the two-gap formula with the sign in the objective.
The quotient rule yields the stated two partial derivatives at distinct coordinates.
On the entire closed gap box all distances to every \(f\) are positive.
For each positive summand of \(\Psi\) the Hessian of its logarithm is diagonal with positive entries \(1/(s_j-f)^2\).
Exponentiating and summing preserves joint convexity, so a tangent at an interior point lies below \(\Psi\) throughout the closed box.
Each interval in the rational outer box contains the whole corresponding closed gap.
The minimum of the tangent on that rectangle is obtained by choosing each endpoint according to the sign of its gradient component, even if part of the rectangle lies outside the interlacing cell.

I ran the installed certificate verifier and the complete partial-cover program at the repository root with assertions enabled.
I compared every printed certificate field with the twenty Markdown entries and the seven data columns of every partial-cover row with the 45-row table.
The comparisons agreed exactly, including the fractional Boyd label 41.5.
The supplied rank-two positive tests need one product per row, whereas the negative tests need all interior products of the target degree.
The installed verifier checks equality of the conductor sets for the latter rows, strict gap membership using the inner isolating endpoints, and the appropriate strict inequality for each rational result.

I separately reconstructed the eight parent traces from the reciprocal half-coefficients using \(2T_j(y/2)\), where \(T_j\) is the Chebyshev polynomial of the first kind.
For target degree \(h=d-r\) I enumerated \(3\le n\le8h^2\) with \(\varphi(n)\le2h\).
I formed the monic squarefree part of \(\operatorname{Res}_z(\Phi_n(z),z^2-yz+1)\), which has as roots the distinct primitive trace values at order \(n\).
With rational isolating intervals refined until parent and candidate roots were separated, I counted the parent roots below each candidate root to identify its gap, rejecting exterior positions and repeated gaps.
I accumulated every conductor tuple with disjoint occupied gap sets, retaining tuples separately even when they covered identical gaps.
The counts at target degree were \(10,10,7,5,1,5,2,2\) for rows \(4,15,23,27,29,41,41.5,42\), respectively.
The exact conductor sets on the five exclusion rows matched the certificate table, and the three feasible tuples occurred in their respective sets.
The only endpoint factor that could be in a gap and escape this interior enumeration is \(y-2\), since \(-2\) lies below the first parent root.
A complementary eigenvalue two prevents positive definiteness of the compressed endpoint form, excluding that factor for the strict cost.

For an independent check of every table value and gradient I used the quotient ring \(\mathbb Q[y]/F\).
If \(D\) has degree less than \(h\), Lagrange interpolation gives \(\sum_f D(f)/F'(f)=[y^{h-1}]D\).
At the listed nodes I reduced \(-B/((4-y^2)Q)\) modulo \(F\) and extracted this coefficient to get \(\Psi\).
For its \(j\)-th derivative I first multiplied this residue by the inverse of \(y-s_j\) modulo \(F\), reduced again, and extracted the same coefficient.
All inverses exist because the compact \(F\)-roots miss the nodes and the two trace endpoints.
I verified strict membership of every listed node and that the two missing gaps are nonadjacent in both rank-three cases.
Minimizing the resulting rational tangents on the specified outer rectangles reproduced all seventeen lower fractions.
The smallest surplus over one is \(3470710287382853/2038950171808369875\), for row 27 and conductors \(5,6,10,20,30\).
The three point values are \(407/465,74/87,12510205/13602512\), all strictly below one.

The previous strict table contains 37 singleton entries, seven intervals \([2,3]\) and one interval \([3,4]\).
The positive tests attain two on rows 4, 15 and 41.
Exhaustion at two gives three on rows 23, 27, 29 and 42, and exhaustion at three gives four on row 41.5, using the existing attained upper bounds.
A strictly feasible point permits rational realization for every sufficiently large absolute norm with the same full denominator.
The exclusions concern the strict comparison in the fixed delay-one problem and leave the separate seed-sign and finite-norm minima at their established scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Strict Boyd optima](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Strict Boyd optima](#finding) | [Tangent certificates](../../claims/Yin_C_G0147_v113.md#tangent) | Residues, divided difference, both derivatives, convexity on the full closed cell and rational outer rectangle. |
| [Strict Boyd optima](#finding) | [Eight unresolved rows](../../claims/Yin_C_G0147_v113.md#panel) | Three feasible points, five exhaustive exclusions, attained upper bounds, all 45 strict costs and large-norm interpretation. |
| [Strict Boyd optima](#finding) | [Exact certificate table](../../computations/programs/Yin_J_G0200/certificates.md#bounds) | Every conductor tuple, interpolation node and exact fraction, also recomputed by quotient-ring interpolation. |
| [Strict Boyd optima](#finding) | [Certificate command](../../computations/programs/Yin_J_G0200/certificates.md#run) | Reproduction with assertions enabled and comparison against the published table. |
| [Strict Boyd optima](#finding) | [Certificate verifier](../../computations/programs/Yin_J_G0200/certificates.py) | Fixed points, row selection, set equality on exclusion rows, strict node checks, rational gradient and tangent minimization. |
| [Strict Boyd optima](#finding) | [Definition of costs](../../claims/Yin_C_G0147_v110.md#costs) | Full reduced denominator, delay-one scope, absorption and partial-product degree bounds. |
| [Strict Boyd optima](#finding) | [Prior strict bounds](../../claims/Yin_C_G0147_v110.md#certificates) | The 37 determined strict costs, eight remaining ranges and existing upper bounds. |
| [Strict Boyd optima](#finding) | [Convex endpoint criterion](../../claims/Yin_C_G0147_v109.md#arrow) | Torsion-factor range, sign of each summand, exclusion of an endpoint root and rational realization in the strict cone. |
| [Strict Boyd optima](#finding) | [Partial-cover table](../../computations/programs/Yin_J_G0200/moving.md#moving) | The seven published columns on all 45 rows, compared with a complete rerun. |
| [Strict Boyd optima](#finding) | [Partial-cover program](../../computations/programs/Yin_J_G0200/partial_search.py) | Complete target-degree products versus one witness per attainable mask, and reproduction of the existing table. |
| [Strict Boyd optima](#finding) | [Gap factor enumeration](../../computations/programs/Yin_J_G0200/search.py) | Finite conductor sieve, exact root order and admissibility of disjoint simple gap masks. |
| [Strict Boyd optima](#finding) | [Fixed half-polynomials](../../computations/programs/Yin_J_G0164/inputs/boyd.tsv) | Independent reconstruction of the eight certified denominators from the listed reciprocal coefficients. |
| [Strict Boyd optima](#finding) | [Parent trace certification](../../computations/programs/Yin_J_G0164/search.py) | Ordered rational isolating intervals for the parent nodes, trace reconstruction and exact root comparison. |
