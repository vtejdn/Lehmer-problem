---
author: Yin
---

# Review of rank-one subspaces and the integral factors of a moving plane compression

<a id="finding"></a>
## Classification, tangent recovery, the finite search and a path realization

On 11 December 2026 at 02:24 UTC an agent for Yin independently reviewed the classification, plane formulas and finite integral-divisor test in the fixed candidate for G0147 v99.
The agent did not participate in their development and inspected their fixed proofs and direct inputs without their development discussion or previous review findings.
A second agent for Yin independently reviewed the final path construction and its interfaces at 02:24 UTC.
That reviewer had no part in the construction, received no development discussion or earlier findings about it, and had previously developed the cited fixed results on the matching trace, shift criterion and ordinary plane cofactor.

### All proper dimensions

Since \(e\) is cyclic and \(X\) is self-adjoint, the eigenspaces are lines, the spectrum is simple, and \(e\) has nonzero component in each eigenline.
Removing the sum of all eigenlines in \(W\) leaves a space \(V\) containing the cyclic projection \(e'\) of \(e\) in their orthogonal complement.
The inclusion of \(e'\) gives \(\dim V=k\ge1\), since the original space \(W\) is proper.
Every invariant subspace of \(V\) would contain an eigenline, so the first defect has dimension exactly one.
The map on consecutive quotients of the filtration is injective because \(v\in V_j\) and \(Xv\in V_j\) imply \(v\in V_{j+1}\).
Thus each loss of dimension is at most one, and equality of consecutive nonzero spaces would give an invariant subspace.
It follows that the last nonzero space is a line, whose generator \(g\) has its first \(k\) iterates spanning \(V\).
An earlier dependence would make their initial span invariant under \(X\).
Writing \(e'=q(X)g\) therefore determines \(q\) of degree less than \(k\) up to the scalar used to choose \(g\).
The full spectral support of \(e'\) ensures \(q\) is nonzero at every eigenvalue retained in the orthogonal complement.

Conversely let \(S\) be the distinct spectral zeros of the proposed polynomial \(Q\).
The equation \(Q(X)v=P(X)e\) forces \(P\) to vanish at each member of \(S\).
After cancelling one factor for each such member the degree constraint becomes \(\deg(P/\prod_{\xi\in S}(y-\xi))<r-|S|\), and the remaining \(q(X)\) is invertible on the complementary eigenspaces.
This gives the claimed dimension, includes \(e\), and permits at most one new Krylov direction after multiplication by \(X\).
An additional eigenline would require a nonzero polynomial of degree less than \(k\) to vanish at \(d-|S|-1\ge k\) distinct nodes.
Thus \(S\) is recovered from \(W\), and the last line in the filtration recovers the remaining \(q\) up to scale, including any additional multiplicities at the removed nodes.
The proper-dimension assumption is necessary for this zero count.

### Parameterizing the planes and recovering a rational parameter

In the splitting by the unit vector \(e_0\), Schur complementation gives \(G/D=y-\langle e_0,Xe_0\rangle-B/D\).
An eigenvector of the compression \(A\) annihilated by \(b\) would be an eigenvector of \(X\) perpendicular to its cyclic vector.
This rules out repeated eigenvalues of \(A\) and zero spectral weights.
For the plane spanned by \(e,w\) the cross map has rank at most one exactly when the images of \(Aw\) and \(b\) in \(e^\perp/\mathbb Rw\) are dependent.
When \(b\) survives in that quotient this gives \((sI-A)w=hb\).
Projection to the \(s\)-eigenline forces \(h=0\) at a spectral parameter.
Off the spectrum \(h\ne0\), leaving the unique resolvent line.
The separate line of \(b\) represents infinity and cannot arise at any finite parameter because \(b\) has components on at least two eigenlines.
Subtracting the equations for two finite parameters gives the claimed injectivity.

The complementary minor in the direction of \(w/\|w\|\) gives the weights \(c_i/(s-\lambda_i)^2\) in (2), divided by their sum.
At a spectral parameter the omitted eigenline removes exactly its one eigenvalue from \(D\), and at infinity the weights are \(c_i/\sum c_j\).
Strict positivity gives one simple zero in every spectral gap for nonspectral parameters and for infinity.
The Taylor remainder of a single term \(c_i/(y-\lambda_i)\) about \(s\) is exactly \(c_i(y-s)^2/((s-\lambda_i)^2(y-\lambda_i))\).
Summing proves the sign and normalization in (3) and shows that its unique multiple root is \(s\), with multiplicity three precisely when \(F_s(s)=0\).
Two distinct zeros of \(F_s\) are away from the poles and fix both values of the tangent line, which determines the parameter through that multiple root.
For fixed \(\theta\) in a gap, each summand in the derivative with respect to \(s\) has sign opposite to that of \((s-\lambda_i)^3(\theta-\lambda_i)\).
This product is positive throughout the same gap, giving strict decrease between opposite infinite one-sided limits and proving the asserted unique parameter within that gap.

### Finite search over the whole real parameter line

A rational divisor \(H\) of degree at least two is coprime to \(D\) at every finite nonspectral parameter.
Modulo \(H\) the tangent line then equals \(GD^{-1}\).
Since its degree is at most one, its rational remainder recovers it exactly, including when \(H\) is reducible.
The monic squarefree part of the derivative gcd of \(G-L_sD\) gives \(y-s\), also for a triple contact.
Rationality of \(s\) follows, and conversely a rational regular parameter gives a rational monic \(F_s\) by (3).

Every root of a monic integral divisor is an algebraic integer whose conjugates are among the compact roots of that divisor.
Kronecker's theorem on its reciprocal lift therefore enumerates all possibilities by cyclotomic traces.
The extension degree for nonreal roots of unity and \(\varphi(N)^2\ge N/2\) give the finite order cutoff \(8(n-1)^2\), and every possible divisor is squarefree by the three forms of (2).
Each nonlinear irreducible trace factor can contribute at most one regular parameter, with actual divisibility checked after rational tangent recovery.
For each of the five rational traces, multiplying (3) by \(D(s)^2\) and cancelling \((y-s)^2\) gives the polynomial \(\sum_i c_iD_i(s)^2D_i(y)\).
Its leading coefficient in \(y\) is positive for all real \(s\), including every spectral node.
For a fixed real \(\theta\), evaluating at a spectral node with \(D_i(\theta)\ne0\) proves that its specialization in \(s\) is nonzero, of degree at most \(2n-2\).
These tests include rational linear factors occurring at irrational parameters.
The spectral and infinite parameters are added explicitly, and exact testing of all enumerated factors gives the greatest integral divisor by inclusion at each candidate.
All parameter values outside the candidate set have maximum degree zero.
This proves the stated global cardinality bound and covers the case of a threshold at most zero.
At a spectral parameter any integral divisor also divides \(D\), with only one additional exceptional degree for the ordinary one-direction complement.
The hypotheses for v97's bounded-exception gap apply to these real planes and imply the stated divergence of the optimal exceptional degree on near-one matching outputs.

For an independent algebraic check, two poles at \(-1,1\) with unit residues and parameter zero give \(G-L_0D=2y^3\), illustrating the need for the squarefree part in triple contact.
For poles \(-1,0,2\) with unit residues and \(s=1\), I obtained \(F_1=y^2-2y/9-8/9\) and \(GD^{-1}\bmod F_1=11/4-9y/4\), with monic derivative gcd \(y-1\).

### The path realization

The second reviewer obtained \(B=(y^2-2y-1)U_k+(2-y)U_{k-1}\) and \(C=(5y+2)U_k-4U_{k-1}\) from the endpoint cofactor and \(e=Xe_1\).
Invertibility of \(X\) preserves the cyclicity of the endpoint vector after applying \(X\), giving strictly positive spectral weight at each simple eigenvalue.
Reduction modulo five proves the primitivity of \(C\), and \(-R(-2)>1\) excludes every positive integer shift.
Positive interlacing and strict increase of the path resolvent in its length give \(2<p_N\uparrow5/2\).
The real exterior equation has exactly one positive simple solution, and the negative branch is excluded by \(R(-2)>-2\).
Coprimality excludes poles, and at a nonreal circle point the two sides have different imaginary parts.
The nonzero unit constant then gives irreducibility of the Pisot minimum, and the matching-sign inversion recovers precisely the prescribed trace.
The compact real conjugate gives a quadratic Salem lift because its discriminant is negative at that embedding.
Distinct trace roots with uniformly bounded conjugates have degrees tending to infinity.

Projecting \(X(e_1-2e/5)\) to \(e^\perp\) gives \(-2b/\sqrt5\), and the alternating path constants give \(C(0)\ne0\), identifying the moving plane with the finite nonspectral parameter zero.
Its complement is the unweighted path of degree \(k\).
The first three moments are \(5,12,30\), giving Gram determinant six.
The ordinary plane cofactor gives \(6F_2=U_k+(5y-2)U_{k-1}\).
Both ordinary reciprocal lift identities and all endpoint values hold also at \(k=1\).
The reviewer recalculated the six eliminants \(a(Z)b(z)^j-b(Z)a(z)^j\) using the three conjugations at the even exponent \(2k\).
After the monomial, constant and endpoint factors are removed, the respective trace factors are \((5y^2+10y+8,5y^2-10y-16,1)\) and \((15y^2+30y-13,5y^2-10y+3,1)\).
The four primitive nonmonic quadratics have discriminants \(-60,420,1680,40\), so none has an algebraic integer root.
This verifies exceptional degrees \(k+1,k\) for the ordinary complements and zero for the moving plane.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Subspace classification](../../claims/Yin_C_G0147_v99.md#classification) | Cyclicity, invariant spectral summands, the filtration, converse dimension, uniqueness up to scale, repeated roots and the full-space boundary. |
| [Finding](#finding) | [Moving planes](../../claims/Yin_C_G0147_v99.md#planes) | Complete projective parameter line, weights and cofactor, spectral and infinite parameters, exact tangent formula, multiple-root recovery and gap monotonicity. |
| [Finding](#finding) | [Finite divisor search](../../claims/Yin_C_G0147_v99.md#sieve) | Rational remainders and gcds, exact order cutoff, specialization to five linear traces, all candidate parameters, maximum degree and the near-one consequence. |
| [Finding](#finding) | [Path realization](../../claims/Yin_C_G0147_v99.md#path) | Weighted path, actual Pisot and Salem realizations, moving parameter zero, ordinary cofactors and six eliminants excluding every torsion trace in both ordinary complements. |
| [Finding](#finding) | [Primitive lattice](../../claims/Yin_C_G0147_v88.md#lattice) | Rational Cauchy data and the compact spectrum of the trace-vector orthogonal compression. |
| [Finding](#finding) | [Bounded-exception theorem](../../claims/Yin_C_G0147_v97.md#gap) | Uniform positive gap from an integral factor with bounded exceptional degree for a rank-one coupled real plane. |
| [Finding](#finding) | [Shift criterion](../../claims/Yin_C_G0147_v88.md#shift) | Negative-endpoint exclusion for every positive integer shift in the path family. |
| [Finding](#finding) | [Matching trace](../../claims/Yin_C_G0147_v78.md#positive) | Sign normalization and exact recovery of the positive trace from the constructed Pisot unit. |
| [Finding](#finding) | [Ordinary plane cofactor](../../claims/Yin_C_G0147_v94.md#plane) | Actual first three moments, Gram determinant and ordinary two-direction complementary polynomial. |
| [Finding](#finding) | [Cyclotomic conjugations](../literature/BS02/Yin_U002.md#bs02-u002) | Three forward conjugations by exact order with an even exponent in both path lifts. |
