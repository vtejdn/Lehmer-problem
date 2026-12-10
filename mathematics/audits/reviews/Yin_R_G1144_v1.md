---
author: Yin
---

# Review of boundary logarithms in the circular interlacing constructions

<a id="finding"></a>
## Sparse multiples of the Salem minimum and growth in the negative-trace family

At 2026-12-10T10:10 UTC, an agent outside the development of this proof independently examined all five sections of version 2 and the cited inputs at their stated interfaces.
The assignment specified the fixed claim and asked for particular attention to the two-pair hypotheses, endpoint multiplicities, extreme node counts and the exact negative-trace formulas.
The reviewer received no proof-development dialogue or prior verdict about this argument.
The initial examination identified that the clearing requires the monic degree-\(g\) polynomial on the specified node set.
At 2026-12-10T10:12 UTC the reviewer compared the two fixed versions, rechecked version 3's explicit node polynomial and root hypotheses against the partial-fraction identity and their use in the single-pair proof, and confirmed that the other arguments were identical.
With only the \(t_i\) required to be roots of \(S\), version 3 establishes the sparse-factor assertion, the three boundary bounds and their power-orbit and negative-trace conclusions.

In the partial-interlacing argument the node polynomial used in division is \(A_0=\prod_{j=1}^g(x-y_j)\).
The set of distinct roots of a monic integral polynomial admits this monic integral squarefree polynomial, since it is invariant under conjugation and its coefficients are algebraic integers.
The degree-\(g\) choice matters for the displayed clearing identity.
Each selected \(t_i\) lies in \([-L,L]\), so the variance of their positive probability distribution is at most \(L^2\).
Every unused root, including a nonreal one, has modulus at most \(L\), and its distance from each node is at most \(L+2\).
These bounds control the total variation of the residues even if an unused root equals a node and its residue vanishes.
At a node \(\pm2\) the two Fourier atoms coincide with combined mass \(2\lambda_j\), which preserves the norm estimate.
Monic division gives integer moments, the trace recurrence gives the integer-valued periodic sequence, and the signed coset bound applies independently of its period.
The leading shifted quotient has \(2h+3\) coefficient positions and constant one, and product expansion gives the stated bound on the term count, also for an empty signed sum.
Factoring the cleared identity shows equality of every noncyclotomic multiplicity.
For \(g=0\), \(F\) has degree at most \(2H+2\) and itself supplies the sparse polynomial.
Subtracting the complete cyclotomic logarithm from the centered logarithm of the sparse polynomial costs at most \(K_s/2\) in the positive-part integral because that cyclotomic logarithm has mean zero.
This also works with Laurent monomials and scalar factors after centering.

For one pair the all-circle monic polynomial is the denominator in the circular case and type I, and the numerator in type II.
The possible triple root at \(1\) and simple root at \(-1\) cost at most four degrees before pairing the remaining \(2g\) roots.
The \(g-1\) open intervals on each semicircle, when \(g\ge1\), give distinct zeros by the sign changes.
With \(\deg F_0\le d+2\), the number of repeated copies beyond one of each distinct root is at most eight, also when \(d\le6\).
Hence \((e-1)\deg R\le8\) and \(M(F_0)=\tau^e\le B^3\).
The sign and parity adjustments use at most two degrees, and the final four degrees supply roots of the trace polynomial at both \(-2\) and \(2\).
For \(g=1\) those two roots already bracket the sole node.
For \(g\ge2\) they enclose all the interior gaps, each of which contains a strict intervening trace zero.
The degree bounds give \(\deg S-g-1\le(d+8)/2-(d-4)/2-1=5\), including the empty-node case.
Thus the complete output multiplicity is retained in the sparse multiple.

In the retained edition of McKee and Smyth, Theorem 3.2(i) on page 8 assumes the right limit of \((r_1-2)(r_2-2)\) at \(2\) is less than one, and part (ii) assumes the right limit of \(r_1r_2\) is greater than one.
These are the conditions for the respective source constructions, with monic denominators and the Salem output selected.
The two parts yield the equations \((x-r_1)(x-r_2)=1\) and \(r_1r_2=1\).
Every pole is a torsion trace, and the positive mass \(c_i\) is an integer from monic division at infinity.
On \(x>2\), the pole bounds give \(r_i(x)\ge c_i/(x+2)\).
For (i), if both factors were negative at \(x_*\), each would subsequently cross zero and their product would cross one beyond the later zero, producing another exterior solution.
Thus both factors are positive and \(c_i<x_*(x_*+2)\).
For (ii), the product bounds \(c_1c_2\), hence each positive integral mass separately.
The derivative at the exterior solution is nonzero in each case, with positive derivative of the product in (i) and negative derivative in (ii).
The Fourier clearing introduces only torsion poles and denominator zeros.
Away from torsion points the complete equation in \(y\) retains the roots of \(R(y^2)\), and \(y\mapsto y^2\) is unramified there.
The even product with the value at \(-y\) therefore gives noncyclotomic part \(R(z)^2\) after descending to \(z=y^2\).
The class gap bounds \(a\) in \(a\log\tau<v\), and the positive part of the sum over preimages has integral at most \(a A(R)\), as claimed.

For \(q=2T+2\), the source gives the irreducible polynomial and the exact identity \(2(z-1)^{q-1}R_T=h_q(z,z^{k_1},\ldots,z^{k_q})\).
At the exterior root every denominator in the rational equation is nonzero.
The individual ratios lie in \((1,(\tau+1)/(\tau-1)]\), yielding \(T+1<\tau-\tau^{-1}\) and \(\tau+\tau^{-1}\le T+3\).
In the first Fourier coefficient, reflection replaces the single exterior entry \(\tau\) of the trace by \(\tau^{-1}\), giving coefficient modulus \((T+\tau-\tau^{-1})/2\).
Its comparison with \(2A(R_T)-\log\tau\) gives the lower bound.
The specialized \(h_q\) has coefficient one-norm at most \((q+4)2^q\).
Dividing by the scalar \(2\) and integrating the negative part of \((q-1)\log|e^{it}-1|\) gives the asserted upper estimate and hence \(A(R_T)\asymp T\).
These checks use the original source statements and the cited analytic estimates at their recorded scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Boundary theorem](../../claims/Yin_C_G0914_v3.md#interlacing-boundary) | Three classes, powers and growth example. |
| [Finding](#finding) | [Torsion nodes](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | Explicit degree-\(g\) node polynomial, bounded variation, degree deficiency, factor multiplicity and centered estimate. |
| [Finding](#finding) | [Single pairs](../../claims/Yin_C_G0914_v3.md#single-pairs) | Choice of circle data, endpoint counts and degree bounds. |
| [Finding](#finding) | [Two pairs](../../claims/Yin_C_G0914_v3.md#two-pairs) | Source domain, mass bounds, descent and power-orbit consequence. |
| [Finding](#finding) | [Negative trace](../../claims/Yin_C_G0914_v3.md#trace-growth) | Exterior-radius, Fourier and coefficient one-norm estimates. |
| [Finding](#finding) | [Circular pair](../literature/MS05/Yin_U001.md#ms05-circular-interlacing) | Monicity, endpoint hypotheses and complete output. |
| [Finding](#finding) | [Types and product equations](../literature/MS12b/Yin_U002.md#ms12b-u002) | Input definitions, Theorems 3.2 and 7.3, and Salem output restriction. |
| [Finding](#finding) | [Partial interlacing residues](../../claims/Yin_C_G0345_v38.md#poles) | Variance identity, polynomial division and zero residues. |
| [Finding](#finding) | [Fourier clearing](../../claims/Yin_C_G0345_v38.md#sparse) | Integer periodic sequence, clearing and term count. |
| [Finding](#finding) | [Signed coset theorem](../literature/San20/Yin_U001.md#san20-u001) | Finite cyclic group with a bounded Fourier algebra norm. |
| [Finding](#finding) | [Centered sparse logarithm](../../claims/Yin_C_G0912_v2.md#centered-logs) | Positive logarithmic variation after scalar normalization. |
| [Finding](#finding) | [Cyclotomic part](../../claims/Yin_C_G0345_v330.md#statement) | Uniform one-norm with full cyclotomic multiplicities. |
| [Finding](#finding) | [Semicircle sign changes](../../claims/Yin_C_G0901_v575.md#circle) | Type I and II bracketing and the triple endpoint. |
| [Finding](#finding) | [Single circular output](../../claims/Yin_C_G0901_v575.md#other) | Bracketing with a possibly nonmonic numerator. |
| [Finding](#finding) | [Two-pair transformation](../../claims/Yin_C_G0901_v575.md#product) | Monic integral pole denominators, exterior roots and change of variables. |
| [Finding](#finding) | [Interlacing gaps](../../claims/Yin_C_G0901_v575.md#statement) | Positive uniform gaps in the classes used here. |
| [Finding](#finding) | [Power-map boundary sum](../../claims/Yin_C_G0911_v6.md#powers) | Full-degree power pushforward and subadditivity. |
| [Finding](#finding) | [Irreducible examples](../literature/MS05/Yin_U001.md#ms05-arbitrary-distinct-prime-construction) | Trace, permissible exponents and exact polynomial factorization. |
| [Finding](#finding) | [Source root equation](../literature/MS05/Yin_U001.md#ms05-hypersurface-and-killer) | Exact coefficients of \(h_q\) and its rational exterior equation. |
| [Finding](#finding) | [Earlier trace estimate](../../claims/Yin_C_G0008_v1.md#arbitrary-trace-construction-measure-screen) | Earlier one-sided bound for the same examples. |
