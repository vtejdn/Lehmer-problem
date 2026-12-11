---
author: Yin
---

# Independent review of the bounded-mass exclusions for Boyd's five remaining traces

At 2026-12-11T03:34 UTC a reviewer for Yin checked the fixed G0147 v114 claim, both tables in the J0200 bounded-mass supplement, and the submitted verifier.
The reviewer previously contributed to the v99 conductor sieve and reviewed v105, v109 and v110.
This review used the fixed submission and its direct dependencies independently of the derivation of the present exclusions.

<a id="finding"></a>
## Exhaustion at the two remaining dimensions

For the full reduced trace denominators in rows 23, 27, 29 and 42, the minimum for either sign and the minimum for negative constant both equal three.
Both minima equal four for row 41.5.
These conclusions include weak endpoint inequalities and every placement on the closed gap cells.

For an interior complement, the tangent margin \(\epsilon\) gives \(-\det M_V\ge\epsilon|F(2)F(-2)|\), with \(M=4I-X^2\).
The complementary minor of \(M^{-1}\) on the presenting plane has positive eigenvalues, each at most \(1/\delta\).
Its determinant is at least \(\epsilon|F(2)F(-2)|/|B(2)B(-2)|\).
Bounding the other \(r-1\) eigenvalues from above and using \(R_e(2)-R_e(-2)\le2\) gives exactly the integer mass cap (1).
This uses the actual unscaled trace measure and applies to both constant signs.

Deleting the coupling center gives the blocks with polynomials \(F,Q\).
The closed gaps in row 41.5 are separated and each is disjoint from every \(F\)-root.
At a coincident \(Q\)-node and \(B\)-node the deletion eigenvalue is simple and the arrow residue vanishes, so its coordinate line is an original eigenline.
Cyclicity forces a nonzero component of \(e\) on that line.
At every other \(Q\)-node that component can vanish even with a nonzero edge.
The block inverse in (2) includes both possibilities and gives \(R_e(f)=\sum_i\lambda_i/(f-s_i)\) for every \(F(f)=0\).
If all projections vanish, \(C=gFQ\) and \(gQ\) is integral.
I checked the endpoint difference on every corner of the outer boxes.
Only conductor 23 in row 23 allows positive mass there, and then \(g=1\) and the empty gap contains no integer.

For arbitrary active projections, monic reduction modulo \(F\) gives \(D[C/B\bmod F]\in\mathbb Z[y]\).
Dividing the interpolation polynomial \(U\) by \(F\) agrees with \(\sum_iT_i/(y-s_i)\) through \(y^{-h}\), so \(DM_j\) is integral for exactly the required range \(0\le j<h\).
Concavity of \(\log|F|\) on each empty gap permits a positive lower bound from its two endpoints.
For a single active projection, \(M_1/M_0=s\) is rational and \(\operatorname{den}(s)^{h-1}\mid DT\).
The residue at \(s\) in dimension two gives \(w^2=TB(s)\), while \(\lambda=-TF(s)\) and \(a^2=g-\lambda\).
After clearing \(y-s\), the only unknown mixed term is the rational coefficient \(2aw\) times \(F\), including its zero value.
The two signs in (3), full coefficient integrality and the inclusive norm interval therefore give necessary tests for every such seed.

With two active projections the Hankel determinant is nonzero even when \(M_0=0\).
The first four moments consequently determine rational \(Q\).
Integer translations preserve the scaled moment lattice, and the translated determinants at indices zero and \(h-3\) give the stated denominator power, using \(\lambda_s\lambda_t\le G^2/4\).
True gap endpoints lie strictly inside the rational outer enclosures because \(B\) is irreducible of degree 18.
Opposite signs of \(Q\) at each enclosure's ends are therefore necessary even for a node at the endpoint of its closed spectral gap.
For the five surviving quadratics, integrality of \(h_1\) and the recurrence imply the stated descending divisibilities for \(DM_j\).
The bounds on \(v,w\) follow from \(\lambda_s+\lambda_t\le G\) and \(|s|,|t|<2\).

The active resolvent term is rational because the weights \(-F(i)N(i)/Q'(i)\) at the quadratic roots are conjugate.
Thus the remaining square in (2) gives \(b_e^2\in\mathbb Q[y]\).
After normalizing \(b_e\) to be monic, descending comparison with the coefficients of its rational square recovers all its coefficients in \(\mathbb Q\).
Consequently \(b_e^2=cH^2\) for rational \(c\) and \(H\in\mathbb Q[y]\).
At \(s\) its value is \(B(s)N(s)\ne0\), by the arrow residue and activity.
Taking the quadratic field norm gives the rational square \(c^2\mathrm N(H(s))^2\), also when the central coordinate vanishes and the degree of \(b_e\) drops.

I reran the submitted verifier and separately reconstructed the five trace polynomials and their admissible conductor products from the fixed half-polynomials.
The endpoint-two product counts in the order 23, 27, 29, 41.5, 42 are \(1,1,2,1,2\).
Enumerating integer coefficients for the leftover factor and testing its signs at the isolated nodes excluded all seven.
For the interior products I separately computed each tangent from \(H=B\bmod F\) and the line \(L\) interpolating \(-H/F\) at \(\pm2\), giving \(A_F=(H+LF)/(4-y^2)\).
Rational differentiation, outer-corner minimization and the determinant bound reproduced every mass cap.
For the gap minima I used rational midpoint evaluation with a derivative error bound at both bounding nodes.
Enumerating the multiples of \(\operatorname{den}(s)^{h-1}\) for \(DT\) reproduced the 15 rank-two rows in the supplement, including all six possible active-node entries.
The 449 integral trials comprise \(21,15,123,193,0\) in row 27 and 97 for conductors \(12,18,36\) in row 42.
None admits an integer norm in the necessary interval.

For the two rank-three products I obtained mass caps \(406,422\) and single-atom denominator bound two on each gap, with no eligible rational node.
The translated-determinant bounds were six and five.
I recovered the five listed quadratics and reconstructed \(U\) from the Laurent recurrence, using the coefficients of \(BU\bmod F\) for the lattice congruences.
This gave \(1386,0,6\) pairs for conductors \(22,66\) and \(2,0\) pairs for conductor 62, in the supplement's order.
For a reduced element \(a+bs\) I evaluated its norm directly as \(a^2+h_1ab+h_0b^2\).
All 1394 remaining pairs failed the rational-square test.
Combining the exclusions with the attained upper bounds and the strict table gives counts by costs one through five of \((25,10,7,2,1)\), \((24,11,7,2,1)\) and \((9,25,8,2,1)\) in the three stated classes.
All 45 costs in each class are resolved for the specified delay-one, fixed-denominator problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v114.md#moments) | Mass caps, closed-cell arrow inversion, inactive projections, denominator and central vectors. |
| [Finding](#finding) | [One active node](../../claims/Yin_C_G0147_v114.md#one) | Rational node, coefficient conditions, square terms, inclusive endpoint interval and four costs. |
| [Finding](#finding) | [Two active nodes](../../claims/Yin_C_G0147_v114.md#two) | Shifted determinants, recurrence lattice, rational-square norm, last exclusion and complete distributions. |
| [Finding](#finding) | [Integral trials](../../computations/programs/Yin_J_G0200/bounded-mass.md#trials) | Every conductor tuple, cap, rational-node and integral-trial count, including the seven endpoint products. |
| [Finding](#finding) | [Quadratic certificates](../../computations/programs/Yin_J_G0200/bounded-mass.md#quadratics) | Both denominator bounds, all five quadratics, all pair counts and direct field-norm checks. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0200/bounded-mass.md#run) | Execution with the retained auxiliary modules and comparison with both tables. |
| [Finding](#finding) | [Bounded-mass verifier](../../computations/programs/Yin_J_G0200/bounded_mass.py) | Exhaustive product and mass loops, interval enclosures, lattice intersection, endpoint and final norm tests. |
| [Finding](#finding) | [Original panel](../../computations/programs/Yin_J_G0164/readme.md#inputs) | Source half-polynomials for the five denominators. |
| [Finding](#finding) | [Moving search](../../computations/programs/Yin_J_G0200/moving.md#moving) | Exact masks, original ranges and attained upper bounds. |
| [Finding](#finding) | [Tangent computations](../../computations/programs/Yin_J_G0200/certificates.md#bounds) | One- and two-coordinate objectives and rational outer rectangles. |
| [Finding](#finding) | [Arrow representation](../../claims/Yin_C_G0147_v109.md#arrow) | Weak gap cells, possible uncoupled spectral lines and residues. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0147_v109.md#boundary) | Lower bound on the compression of the inverse endpoint form and actual unscaled mass. |
| [Finding](#finding) | [Definitions of the three costs](../../claims/Yin_C_G0147_v110.md#costs) | Fixed full denominator, absorbed exceptions and minimization domains. |
| [Finding](#finding) | [Endpoint-unit sieve](../../claims/Yin_C_G0147_v110.md#endpoints) | Closed spectral endpoint, positive unit and integral cofactor search. |
| [Finding](#finding) | [Earlier attained costs](../../claims/Yin_C_G0147_v110.md#certificates) | Ranges used for the combined panel. |
| [Finding](#finding) | [Tangent formulas](../../claims/Yin_C_G0147_v113.md#tangent) | Full-cell convex lower certificate at the supplied rational points. |
| [Finding](#finding) | [Strict optima](../../claims/Yin_C_G0147_v113.md#panel) | Candidate ranks and exact third cost on all 45 inputs. |
