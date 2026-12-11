---
author: Yin
---

# Independent review of generic moving-compression obstructions at fixed Salem output

At 2026-12-11T02:47 UTC a reviewer for Yin examined all five sections of the fixed G0147 v105 candidate and its cited mathematical interfaces.
The reviewer had developed the earlier v99 classification and path examples, contributed to the earlier v101 recovery argument, and reviewed the bounded-exception theorem used here.
The present review was organized separately from the development of v105, using its fixed text and necessary dependencies without its exploration notes, author explanations or earlier review findings on it.

<a id="finding"></a>
## Generic and prescribed trace profiles, endpoint feasibility and actual Pisot seeds

The incidence dimension bound and its restriction to every specified linear slice hold, including strata where a complementary root is itself a node.
The strict endpoint cone gives genuine irreducible Pisot presentations at every sufficiently large integer norm, with the whole matching polynomial preserved.
The extremal mass interval, the interlacer criterion and the quantitative contrast between presentations follow in their stated ranges.

### Dimension and density on slices

Fix the set \(S\) of eigenlines in \(W\), let \(\ell=|S|\), and write \(k=r-\ell,\ n=d-\ell,\ m=d-r=n-k\).
Cyclicity assures \(1\le k<n\).
On the remaining nodes the classification gives a cyclic Krylov generator \(v\), with the restricted trace vector equal to \(q(X)v\), \(\deg q<k\).
In the Jacobi basis beginning with \(v/\|v\|\), the off-diagonal resolvent between its endpoints is a positive constant divided by \(B_S\).
Its residues show that the terminal weights are proportional to \(w_i=1/(v_i^2 B_S'(x_i)^2)\).
The trailing block of size \(m\) is the leading block of the reversed matrix, so its determinant \(F\) is the monic degree-\(m\) orthogonal polynomial for these weights.

For a fixed divisor \(H\) of degree \(t\le m\), \(G=F/H\) has \(m-t\) free coefficients.
At least one \(F(x_i)\) is nonzero since \(m<n\).
If at most \(m\) were nonzero, their Vandermonde columns in the first \(m\) moment equations would be independent, forcing \(w_iF(x_i)=0\) on each of those nodes.
Hence at least \(m+1\) are nonzero.
Normalize one corresponding weight to one and solve for \(m\) others on its distinct-node Vandermonde minor.
The resulting charts use at most \(k-1\) more coordinates for \(w\), even when some other \(F(x_i)\) vanish.
Rescaling \(v\) fixes that weight, while the separate projective scale of \(e\) makes \(q\) monic, contributing at most \(k-1\) coefficients.
Its degree can be handled by finitely many charts.
Restoring the \(\ell\) free weights on \(S\) gives \(m-t+2(k-1)+\ell=d-1-(t-k+1)\) parameters.
The map to projective weights uses only their rational functions and the fixed node data, so the bound transfers to its Zariski closure and is capped by the ambient dimension \(d-1\).
The equations can be taken over the algebraic numbers for algebraic inputs.

There are finitely many possible monic integral divisors over every rank and stratum, since their degrees and all their roots are bounded.
For \(t\ge k\) their loci have dimension strictly below \(d-1\).
On a specific projective linear slice of codimension \(b\), the threshold \(t\ge k+b\) puts those loci strictly below even the dimension \(d-1-b\) of that slice.
Thus none can contain the slice, regardless of its position, and their complements are relatively open dense also on its positive part.
When the slice is rational in numerator coordinates, rational directions are dense there, including on any relatively open subcone where the strict endpoint tests hold.

### Integer realizations with a fixed matching polynomial

The invertible residue map is interpolation of \(C(x_i)=\rho_iB'(x_i)\) in degree below \(d\).
Weights concentrated at \(p\) satisfy \(R(2)<R(-2)<0\), and positivity permits a full-dimensional open cone.
Choosing a rational generic ray there and clearing denominators gives its primitive integral numerator \(C_0\).
For \(\alpha=-R_0(2)>\beta=-R_0(-2)>0\), the open interval for \(g\) has length \(n(1/\beta-1/\alpha)+1/\beta+1/\alpha\).
It therefore contains a positive integer at every sufficiently large norm \(n\).
The reduced poles remain simple and all residues positive.
Reversal of the monic \(h=(z-n)B^\sharp-z^d g C_0(z+z^{-1})\) gives \(zh-h^*=(z^2-1)B^\sharp\); the constant of \(h\) is \(-n\).

For nonreal exterior \(z\), \(z+z^{-1}\) has the same imaginary sign as \(z\) and its Cauchy transform has the opposite sign.
On the nonreal circle the trace is real; coprimality excludes all poles from the zeros of \(h\).
On both real exterior intervals \(z+z^{-1}\) increases, hence \(z-n-R(z+z^{-1})\) increases between poles.
Its endpoint values are \(1-n+g\alpha>0\) and \(-1-n+g\beta<0\).
The sole positive pole gives limits \(+\infty,-\infty\) from left and right.
The limits at infinity give exactly one simple exterior zero and all other roots strictly inside.
A monic factor omitting that exterior zero would have nonzero integer constant of modulus below one.
Irreducibility follows, and reciprocal symmetry is impossible for degree \(2d+1\) with this distribution of roots.
The matching transform is \(gC_0/B\) by substitution, so primitive scaling retains the chosen projective directions.

The strict inequalities \(\alpha>\beta>0\) allow a real rescaling with \(R(2)<-1<R(-2)\) and a positive-volume coefficient box preserving the two strict signs.
Dilating by \(n\) then gives sufficient endpoint margins at norm \(n\).
Different integral numerators give different seeds at that norm.
The exceptional lattice points are on the zero set of a nonzero polynomial, whose \(O(n^{d-1})\) count follows by fixing all but one coordinate and treating the exceptional identically zero fibers inductively.
The \(\asymp n^d\) total count and its constants refer to a fixed positive-volume box.

### Exterior mass

For compact \(x_i\) the endpoint difference per unit mass is \(4/(4-x_i^2)\), minimized at the least \(|x_i|=s\).
At \(p\) it is \(-4/(p^2-4)\).
Comparing these gives precisely the open interval in (1), and strict feasibility above its lower endpoint follows by concentrating all but a sufficiently small fraction of the compact mass on the minimizing nodes.
This also covers one compact node and equal absolute values.
Open-cone rational realizations approximate every feasible exterior fraction.
For irreducible \(B\), Galois conjugacy determines all normalized residues from the one at \(p\).

For arbitrary genuine presentations the positive exterior branch gives \(R(2)\le1-n\).
The negative branch has no pole below \(-1\), and a strictly positive endpoint value of \(z-n-R\) there would give a negative exterior zero of the seed.
Thus \(R(-2)\ge-1-n\), giving \(R(2)-R(-2)\le2\) for the unscaled transform.
Using this allowance \(2/j\) in the previous minimization gives exactly (2).
At fixed \(B\) the strict-cone profiles can approach the bound from above while norm and mass both grow.
For distinct Salem numbers tending to one, the full orbits form a strict one-dimensional sequence of height tending to zero.
The accepted Bilu theorem gives positive orbit mass in each neighborhood of \(i\) eventually, hence \(s_i\to0\).
The identity \(p_i^2-4=4\sinh^2(\log\tau_i)\) gives the asserted lower-endpoint equivalent.
Relative approximation from inside the strict interval is possible for each \(i\), independently of uniformity in \(B\).

### Specified interlacers and identical outputs

The signs of the monic interlacer \(FQ\) agree with \(B'\) on the nodes, yielding strictly positive \(u_i=F(x_i)/(Q(x_i)B'(x_i))\).
With the reversed weights, the residues of \(Q/B\) are exactly \(w_iF(x_i)\).
Its decay at infinity gives the first \(m=d-r\) zero moments, proving the desired trailing determinant.
Conversely the first nonzero moment is the positive squared norm of the monic \(F\), giving \(\deg Q=r-1\) with positive leading coefficient.
Under the stated coprimality a sign change at fewer than \(m\) gaps would allow a polynomial of degree below \(m\) whose product with \(F\) has one strict sign on all the nodes, contradicting orthogonality.
The degrees then force one simple root of \(F\) in each occupied gap and one simple root of \(Q\) in each remaining gap.

The compact contribution to the signed endpoint form has positive definite matrix \(M\) since \(d-1\ge r\) compact distinct nodes support positive weights.
The norm square of exterior evaluation in its dual metric is \(a(p)^{\mathsf T}M^{-1}a(p)\), so strict negativity is possible exactly under (3).
The strict inequality permits a cyclic polynomial \(q\) by avoiding its finitely many nodal evaluation hyperplanes.
Small rational perturbations of the coefficients preserve the prescribed simple roots in open gaps and all the needed strict signs.
The polynomial representative of \(q^2 F/Q\bmod B\) has rational coefficients and gives the prescribed residues.
If the last gap is empty, moving its rational root of \(Q\) to \(p\) from below makes \(u_d\) unbounded while keeping the other weights bounded.
Thus \(q=1\) works at ordinary depth \(r\).
The bounded-defect torsion separation applies with \(d-r\) nodes and defect \(r-1\), and the bounded-exception theorem applies with zero exceptional degree.

For the weighted path the identity \(U_k(x_i)=(x_i-2)U_{k+1}(x_i)\) gives the claimed \(Q=y-2\) and positive weights.
The zero of \(Q\) belongs to the last gap by the unique exterior trace.
For the generic presentation \(d=k+2,\ r=2\) gives exceptional degree at least \(k-1\), and in arbitrary rank the necessary dimension is \(r\ge(k+3-b)/2\).
The slice through the good rational direction imposes at most \(L+2\) independent conditions.
Normalization to leading coefficient one and clearing both numerators with a common scalar preserve the raw endpoints, raw mass and the specified raw moments.
The two directions then have identical intervals for their common integer scaling at any sufficiently large \(n\).
The sliced lower bound is \(k-L-3\), so the good and alternative presentations must be distinct when \(k>L+3\).
This distinctness threshold matters if many prescribed moments of a fixed low-degree output already determine its numerator.
As an exact check, the path inputs \(k=1,2,4,7\) reproduced \(U_k/(y-2)\bmod B=U_{k+1}\), both endpoint values of the exhibited profile, and the full matching identity for irreducible norm-nine seeds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weight incidence](../../claims/Yin_C_G0147_v105.md#incidence) | Eigenline strata, reversal, charts at shared nodes, projective dimensions, finite exceptional loci and arbitrary linear slices. |
| [Finding](#finding) | [Integer realizations](../../claims/Yin_C_G0147_v105.md#realizations) | Rational rays and slices, integer norm and content, endpoint tests, literal matching polynomial, irreducibility and the counting assertion. |
| [Finding](#finding) | [Exterior mass](../../claims/Yin_C_G0147_v105.md#residue) | Exact strict interval, unscaled correction, mass approximation, Galois rigidity, small-point convergence and dimension inequality. |
| [Finding](#finding) | [Specified interlacer](../../claims/Yin_C_G0147_v105.md#interlacer) | Positive weights, converse sign changes, quadratic test, rational realization, empty last gap and gap interfaces. |
| [Finding](#finding) | [Identical Salem output](../../claims/Yin_C_G0147_v105.md#same) | Path interlacer, generic and sliced exceptional degree, matching norm and raw data, distinctness scope. |
| [Finding](#finding) | [Subspace classification](../../claims/Yin_C_G0147_v99.md#classification) | Stripping off eigenlines and polynomial parametrization of the remaining projective trace vector. |
| [Finding](#finding) | [Jacobi reversal](../../claims/Yin_C_G0147_v98.md#reverse) | Endpoint resolvent cofactor, reciprocal spectral weights and the trailing orthogonal polynomial. |
| [Finding](#finding) | [Positive matching transform](../../claims/Yin_C_G0147_v78.md#positive) | Transform recovery, absence of a negative exterior pole and finite endpoint values for an exterior matching pair. |
| [Finding](#finding) | [Exterior branch](../../claims/Yin_C_G0147_v82.md#multiples) | Positive endpoint inequality and the uncancelled exterior inverse equation independently of the mass-one hypothesis elsewhere. |
| [Finding](#finding) | [Small-point equidistribution](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Accepted one-dimensional statement for a strict sequence of Salem numbers with full-orbit heights tending to zero. |
| [Finding](#finding) | [Bounded-defect interlacing](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | An integral polynomial of torsion nodes in distinct occupied gaps with \(r-1\) missing nodes. |
| [Finding](#finding) | [Bounded exceptional spectrum](../../claims/Yin_C_G0147_v97.md#gap) | Actual matching seed with a rank-one coupling and an integral complementary polynomial at bounded rank. |
| [Finding](#finding) | [Weighted endpoint path](../../claims/Yin_C_G0147_v99.md#path) | Fixed full output, successful plane, path determinants, primitive numerator and endpoint values. |
| [Finding](#finding) | [Finite plane test](../../claims/Yin_C_G0147_v99.md#sieve) | Testing an individual presentation over all admissible real planes. |
| [Finding](#finding) | [Higher-dimensional tests](../../claims/Yin_C_G0147_v101.md#test) | Finite tests on specified seeds in the cited degree and defect range. |
