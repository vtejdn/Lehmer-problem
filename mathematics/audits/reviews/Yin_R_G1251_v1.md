---
author: Yin
---

# Review of the endpoint gap for a fixed core with paths of variable lengths

At 2026-12-10T18:19 UTC the reviewer independently examined the completed three-section candidate for G0918 physical version 4.
The reviewer did not develop the argument and received the completed mathematical text without its development discussion.

<a id="finding"></a>
## Both endpoints, every exterior eigenvalue and an effective rational bound

The Schur complement, the length-independent gap on both sides of the interval and the effective rational estimate hold with the stated counts and data.
The eigenvalues of \(J_n\) are \(2\cos(j\pi/(n+1))\), \(1\le j\le n\), so every discarded diagonal block of \(tI-H\) is positive definite for \(t\ge2\).
Congruence elimination preserves the negative and zero inertia counts of the remaining \(b\)-dimensional Schur complement exactly.
At \(t=2\) the endpoint Green entries are \(n/(n+1)\) on the diagonal and \(1/(n+1)\) across the endpoints.
For \(n=1\) all four entries are \(1/2\), and at general \(t\) they are all \(1/t\), so the contribution in this case really is \((u+v)(u+v)^{\mathsf t}/t\).
Subtracting the endpoint Green contributions gives the positive sign on \((u-v)(u-v)^{\mathsf t}/(n+1)\) in \(B_{\boldsymbol n}\).
The negative eigenvalues of \(2I-H\) correspond to the eigenvalues of \(H\) strictly above two, and zero inertia gives precisely the multiplicity of two.

If a negative eigenvalue of \(B_{\boldsymbol n}\) tended to zero, its ordered index could be kept fixed and all length coordinates extracted to be constant or divergent.
The limit would retain the constant terms and the finite matrices would lie above it in the positive semidefinite order.
Continuity makes the limiting ordered eigenvalue zero, while monotonicity then makes every corresponding eigenvalue nonnegative, a contradiction.
When there are no negative eigenvalues the separation condition is vacuous.

For \(t=2\cosh a\), direct solution of the recurrence gives diagonal endpoint entry \(\sinh(na)/\sinh((n+1)a)\) and opposite entry \(\sinh(a)/\sinh((n+1)a)\).
Their sum and difference give the two stated ratios in the fixed symmetric and antisymmetric directions, including the zero difference for a one-vertex path.
The logarithmic derivative of \(\cosh x\) lies in \([0,1]\), as does that of \(\sinh(x)/x\), using \(x\cosh x\ge\sinh x\) and \(e^{2x}-1\ge2x\).
Applying the resulting ratio bounds at arguments \(a\) apart gives the factor \(e^{-a}\) times the respective limiting eigenvalues \(1,(n-1)/(n+1)\).
Inversion of positive matrices gives \(G_n(t)\preceq G_n(2)\), including after compression by the endpoint matrix with repeated columns.
It follows that the Schur complement increases by at least \((t-2)I\) and at most \((t-2+K(1-e^{-a}))I\).
The upper scalar is increasing in \(a\), so one choice below the negative separation constant excludes singularities throughout the open interval up to that choice.
Negative eigenvalues keep their sign there, while zero and positive eigenvalues become strictly positive.
For \(-H\), multiplication of path coordinate \(j\) by \((-1)^{j-1}\) restores the unit off-diagonals, replaces the core by \(-A\) and gives endpoint columns \(-u_i,(-1)^{n_i}v_i\).
The finitely many parity choices include both ends incident to the same original vertex and the coincident internal vertex when \(n_i=1\).

For an eigenvalue in \([-2,2]\) both lift roots have modulus one, with a repeated endpoint root allowed at \(\pm2\).
For \(|t|>2\) their moduli are \(e^{\pm\operatorname{arcosh}(|t|/2)}\), also at the negative endpoint.
A monic factor has positive logarithmic Mahler measure only if it contains an exterior lift root, already contributing at least \(\eta\).
This proves the stated conclusion for every monic reciprocal factor, regardless of other outliers or factor degree.
The cited McKee–Smyth interface concerns the full lift of an integral symmetric matrix.

For the rational bound, write \(B\) for the partial endpoint matrix at a node of the recursion and \(M\) for the product of its chosen length denominators.
The determinant of \(xI-DB\) is separately affine in every factor \(1/(n_i+1)\) since any term selecting two columns from the same rank-one correction vanishes.
Before setting these scalars, the multivariable determinant has integer coefficients by the choice of \(D\).
Each characteristic coefficient consequently has denominator dividing \(M\), including when several length denominators coincide.
The lowest nonzero characteristic coefficient is, up to sign, the product of the nonzero eigenvalues of \(DB\), hence has modulus at least \(1/M\).
The remaining factors in that product have modulus at most \(\max(1,DH_0)\), so each nonzero eigenvalue of \(B\) has modulus at least \(1/(CM)\).
If all remaining denominators are at least \(JM\), their positive semidefinite addition has norm at most \(W/(JM)<1/(2CM)\).
It cannot create a negative eigenvalue from a nonnegative ordered index, and all formerly negative ones stay at most \(-1/(2CM)\).
If a smaller denominator remains, adjoining it changes \(M\) to a value below \(JM^2\), starting from one, for at most \(s\) such adjunctions.
Induction gives \(M\le J^{2^s-1}\), including the empty collection and the case where no remaining term is omitted.
This verifies the displayed \(\gamma\), including singular partial matrices and zero endpoint differences.
One can compute a sufficiently small common positive \(a\) from the positive and parity-modified rational data in (2).

In the cycle application each attached column has at most \(Q^2\|H\|^2\) nonzero grid-valued couplings, so both the number of marked vertices and the possibilities for bounded entries are uniformly finite.
The fixed bound on added row count then leaves only finitely many retained cores and endpoint data after unmarked runs are contracted.
Adjacent marked vertices give direct core edges, and a run from a marked vertex back to itself gives a permitted path with both ends at that vertex.
An unmarked cycle has spectrum in \([-2,2]\), also for the one- and two-vertex cyclic-permutation convention, while marked cycles of those sizes enter the bounded core.
The computation of the explicit constants applies to rational core data.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Endpoint inertia](../../claims/Yin_C_G0918_v4.md#edges) | Multiplicities, endpoint inverse, length one, lift roots and scope for individual factors. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G0918_v4.md#gap) | Direction of the limiting rank-one corrections, both resolvent eigenvalues, uniform norm bound and parity at the negative endpoint. |
| [Finding](#finding) | [Rational constants](../../claims/Yin_C_G0918_v4.md#effective) | Separate determinant affinity, integer denominators, all recursion branches and reduction of the cycle family. |
| [Finding](#finding) | [Graph path determinant](../../claims/Yin_C_G0918_v3.md#graph) | Comparison with the unit path recurrence and return paths, with current endpoint elimination independently derived. |
| [Finding](#finding) | [McKee–Smyth integer-matrix gap](../literature/MS12/Yin_U001.md#ms12-u001) | The external whole-lift gap cited for context, at the scope of the retained source statement. |
