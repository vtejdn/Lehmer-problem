---
author: Yin
---

# Review of all Jacobi complements of the asymmetric two-path family

On 2026-12-11 at 02:24 UTC, a separate agent reviewed the four fixed sections of G0147 v98 and the rational certificate J0199 for Yin.
The reviewer had no role in the proof or program development and worked from the fixed proof, its direct inputs and the deposited verifier.
The author reported that reformatting the earlier script preserved its interval outputs.
The review used the deposited program itself and independently computed Jacobi remainders without using the earlier script.

<a id="finding"></a>
## Each nonempty proper block fails integrality and the empty block is the first integral one

In the stated family, the reduced transform \(C/B\) gives the full cyclic trace space of dimension \(2m+1\), with the coordinate \(1\) of squared norm two.
The v86 construction supplies the Pisot minima and their matching measures \(\tau_m\uparrow2\).
The coefficient length twelve belongs to the fixed cyclotomic multiple of the complete matching associate.
The compression in v94 has rank at most one across the boundary of a Jacobi leading block, so the integrality test under discussion applies to precisely the complementary polynomial considered here.
The assertion concerns the first positive stripping depth on these paths.

Matching moments below \(2m\) determines all the removed diagonal entries and the first \(r-1\) squared couplings for \(r\le m\).
Direct division of the normalized infinite transform gives the stated parameters \(b-a\) and \(1+a(b-a)\).
The recurrence for \(f_j\) makes the product of the first \(r-1\) squared couplings \(f_r/f_{r-1}\), and the diagonal sum telescopes to \(2-f_{r-1}/f_r\).
Expanding the continuants from \(B,C/2\) gives \(2f_rB_r=PC-2QB\), also at \(r=1\) with \(Q=0\).
The two equations obtained at \(z\) and \(z^{-1}\) have determinant, up to sign, \((z-z^{-1})(z+z^{-1}-3)\).
Its highest Laurent coefficient is a unit, so exact Laurent division and symmetry give \(P,Q\in\mathbb Z[y]\).
Reducing the continuant identity modulo two leaves \(P\), since \(C\equiv1\).
The residues \(f_j\bmod4=1,1,2\) repeat, and the two leading coefficients of \(P\) identify the last height-zero point at \(r-1-\mathbf 1_{3\mid r}\).
The leading coefficients of \(2f_rB_r\) are \(2f_r,-2f_{r-1}\).
These give one positive Newton slope of horizontal length \(N\) when \(f_r\) is odd, and slopes \(1/(N-1),1\) when \(f_r\) is even, merging for \(N=2\).
Earlier coefficients have nonnegative height, so no additional negative valuations occur.

At a simple eigenvalue, the residue of the corner resolvent entry is the product of the first and last eigenvector coordinates.
Its squared modulus, divided by the first spectral weight \(C(t)/(2B'(t))\), gives a constant multiple of \(1/(B'(t)C(t))\).
The orthogonal polynomial for this positive last-coordinate measure is the required trailing determinant.
At a root of \(B\), neither \(U_m\) nor \(U_{m+1}\) vanishes, by \(U_m^2-U_{m-1}U_{m+1}=1\).
Substitution of \(y=1+s-1/s\) and the stated \(C\) gives the quadratic relation identically.
Thus the inverse \(A\) of \(C\bmod B\) gives (1) with a quotient of degree at most one.
Comparison at infinity yields \(a=2\nu_m(1)\) and \(b=4+2\nu_m(y)-6\nu_m(1)\), using \(\nu_m(f)=\int f\,d\nu_m\).
The proper correction \(2y(y-2)/B\) starts at \(y^{2-d}\), giving equality of moments through \(d-4\).
The infinite transform identity cancels the constant polynomial parts exactly and identifies the measure with \(2(3-y)\sigma\).
The Christoffel polynomials \(k_l\) are monic and orthogonal for this last measure by semicircle orthogonality.
Testing degrees through \(j-3\) leaves exactly the three-term expansion, with the two remaining tests spanning the real linear remainders modulo \(W\).
This includes the borderline \(j=m\), where the required moment degree is \(2m-3\), and \(j=2\), where those two tests suffice by themselves.

I checked by rational elimination that \(H=(1-V-Z)z(1-u)(1-z^2u)\) and that substituting \(\xi=z+z^{-1}\) makes \((L-(2\xi-5)2G_0)/2=uA_m\).
The linear quotient of (1) evaluated at \(\xi\) determines both first moments and hence the degree-one trace.
Subtracting \(k_l(\xi)\) in the finite-minus-infinite test leaves \(W/2\) times a polynomial of degree \(l-1\), within the available moment range even at \(m=2\).
For the infinite measure the factor \(3-y\) cancels \(y-3\) in \(k_l\), giving the stated signed Cauchy integral \(z^{l+1}(z-t_l)\).
Substituting the formula for \(U_l(\xi)\) then gives \(z^{l+1}g_l\).
Multiplying the test equation by \(\overline{g_{j-2}}\) and taking imaginary parts eliminates the real coefficient \(b'\), and the subleading coefficient \(3-t_j+c\) gives precisely (2).

I checked the algebraic starting rectangle by rational squaring.
For the chosen square root of \(\xi^2-4\), its positive coordinates have squares \(\sqrt{145}/4-2\) and \(\sqrt{145}/4+2\).
The stated decimal endpoints strictly enclose their images in \(z\) and imply \(|z|<9/20\).
The rational lower endpoint of the ratio interval is strictly below \((3+\sqrt5)/2\), while iteration from three decreases to that fixed point.
Every real product in the verifier includes all four endpoint products with outward rounding, the reciprocal takes the reversed endpoints of an interval strictly separated from zero, and the rectangular complex operations enclose the stated rational formulas even for repeated occurrences of dependent quantities.
I reran the deposited Python program with assertions enabled and obtained outward integer endpoints in units of \(10^{-5}\) of \(2325,19016\), \(-3397,-2586\), and \(9016,14131\) for the three stated groups.

The loop covers \(20\cdot21-1=419\) boxes.
For \(j\) at the cutoff and \(i=0,1,2\), every affected ratio index \(j-i\) is at least \(18\) and every affected exponent \(2(j-i)+3\) is at least \(39\).
For \(h\) at the cutoff an affected \(2(h+i)\) is at least \(40\).
Capping either coordinate leaves an affected \(2m+2\) above the common power threshold \(36\).
All other factors are constant or retain their original arguments, and neither cap changes the three-way classification.
Thus the finite enclosures include every \(m\ge2,1\le j\le m\), with denominators separated from zero on all boxes.
As an independent finite cross-check, monic Euclidean remainders starting from the path polynomials \(B,C/2\) gave all 90 early Newton polygons and all 90 late traces for \(2\le m\le13\), with every exact late trace in its individual certificate box.
The unrestricted conclusion uses the symbolic early-depth argument and the verified tail covering.
All proper nonempty complements have either a root with negative valuation or a nonintegral trace, and at \(r=d\) the empty determinant is one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First integral depth](../../claims/Yin_C_G0147_v98.md#depth) | Every positive depth, the empty complement, the family of Boyd outputs and the length of the fixed multiplier times each output. |
| [Finding](#finding) | [Early Newton polygons](../../claims/Yin_C_G0147_v98.md#first) | Moment threshold, Jacobi parameters, integral continuant scales, parity, all slopes and multiplicities. |
| [Finding](#finding) | [Reverse measure](../../claims/Yin_C_G0147_v98.md#reverse) | Corner cofactor, inverse numerator, quadratic relation, moment agreement and missing orthogonality tests. |
| [Finding](#finding) | [Uniform trace bounds](../../claims/Yin_C_G0147_v98.md#bounds) | Rational identities, degrees one and higher, imaginary denominator, initial boxes, infinite tail reduction and nonintegral traces. |
| [Finding](#finding) | [Two-path construction](../../claims/Yin_C_G0147_v86.md#family) | Coprime positive trace with the actual family of Pisot minima and matching measures increasing to two. |
| [Finding](#finding) | [Walk moments and parity](../../claims/Yin_C_G0147_v86.md#delay) | First missing walk at degree \(2m\), primitive numerator and reduction modulo two. |
| [Finding](#finding) | [Primitive trace lattice](../../claims/Yin_C_G0147_v90.md#lattice) | Trace space, its inner product, dimension and cyclic vector of mass two. |
| [Finding](#finding) | [Fixed output multiplier](../../claims/Yin_C_G0147_v90.md#multiples) | Multiplication of the whole matching output and coefficient length twelve for every arm length considered. |
| [Finding](#finding) | [Path determinant substitution](../../claims/Yin_C_G0147_v90.md#torsion) | Closed Chebyshev substitution and the bivariate expression used for \(1/B(\xi)\). |
| [Finding](#finding) | [Rank-one coupling criterion](../../claims/Yin_C_G0147_v94.md#coupling) | Scope of the integral-complement test used for comparison in this family. |
| [Finding](#finding) | [Exact interval verifier](../../computations/programs/Yin_J_G0199/readme.md#certificate) | Deposited script, rational rounding, complex division, algebraic rectangle, ratio tails and agreement with the trace formulas. |
| [Finding](#finding) | [Certificate reproduction](../../computations/programs/Yin_J_G0199/readme.md#run) | Independent assertion-enabled rerun, three extrema, 419 input boxes and coverage after separately capping the two indices. |
