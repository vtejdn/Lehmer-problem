---
author: Yin
---

# Review of Frobenius resultants with torsion nodes in an integral moment representation

<a id="finding"></a>
## The powered determinant and the two estimates for residual Salem mass

At 2026-12-11T10:54 UTC an agent for Yin independently checked the complete five-section proof of G0147 v178.
The reviewer received the fixed candidate and its review scope, had no role in proof development and received no exploration discussion, author explanations or previous conclusions about this proof.
The determinant bounds (1)–(2), the Pisot return bounds (4)–(5) and the residual mass conclusions from (6)–(7) hold with the stated hypotheses.

Expanding the weighted simple fractions at infinity uses precisely their ordinary moments at nonnegative indices.
Multiplication by the monic denominator gives an integral polynomial, even for complex weights.
Each nonzero residue contributes \(\lvert w_\xi F'(\xi)\rvert\) to the absolute resultant, so the arithmetic-geometric mean bound on the product of the moduli gives (3).
After powering, the ordinary moments at \(p\ell\) are integral, the sum of the absolute combined weights is at most \(B\), and cancellation in the rational fraction removes exactly the zero combined weights.
The surviving monic denominator divides the polynomial of all distinct images over \(\mathbb Q\) and is integral.
Consequently survival of one nontorsion image preserves its whole irreducible orbit.

Writing \(P_p^{d/d_p}=P+pQ\) gives \(p^d\mid\operatorname{Res}(P,P_p^{d/d_p})\) by the norm of \(pQ(\alpha)\).
If an image coincided with an original conjugate, iteration of the corresponding Galois automorphism would give \(\alpha^{p^t}=\alpha\) for some \(t>0\).
This checks nonvanishing even in degree one and when the power has smaller degree.
The Vandermonde product counts pairs inside the common torsion factor twice before division by \(V(J)\), and \(\operatorname{Res}(F/J,F_1/J)\) inserts exactly the pairs in opposite complements.
Its other irreducible-factor resultants have absolute value at least one.
The row norms of the union use the two nontorsion orbits with multiplicity one, hence the exponent \((n-1)(1+p d_p/d)\mu\) regardless of torsion collisions.
For the full-degree bound, the entropy inequality gives a factor at most \(2^{(N+N')/2}\) after the square root, and \(N'\le N\) gives (1), including \(j=0\).

For a matched return the positive kernel coefficients are equal on inverse pairs and sum to \(q+1\).
The resulting ordinary weights \(2\lambda_\xi\) give integral moments at positive indices by inversion and at zero by their mass \(2(q+1)\).
The exterior Salem root has a singleton fiber under every positive power, so Galois transitivity gives full degree on its orbit.
If \(t=\lceil2Y\rceil\), a Bertrand prime with \(t<p<2t\) satisfies \(\log(p/Y)>\log2\) and \(p+1\le2t\le4Y+2\).
This yields the strict effective bound, including its rounding constants.
On a subsequence with bounded quotient in (5), \(a=O(L)\), and the prime above \(\lceil1/(a\mu)\rceil\) has \(\log p\ge L-\log a\) and \(a(p+1)\mu=O(1)\).
The loss \(\log a=o(L)\) allows \(q\) to vary.

A represented torsion order gives one irreducible trace factor, and multiplying \(D_h-2\) over the traces of the reciprocal Salem pairs gives the powered endpoint resultant in absolute value.
All the other monic integer factors have nonzero integral resultants with \(S\).
Taking logarithms and summing with the covering weights therefore charges each represented factor at least once, including the self-inverse cases.
For two circle roots the smoothed squared distance is at least \(r\) times the original squared distance.
Separating diagonal terms of the Fourier energy leaves the off-diagonal discriminant sum, and the omitted distances to the real pair have a total logarithmic upper bound \(O(d(1+h\mu))\).
With \(r=1-s_h\) the diagonal, smoothing and real-pair bounds are each \(O(d^2s_h)\).
Cauchy–Schwarz against the endpoint sequence contributes at most \(\sqrt{E_Z(r)\log(1/s_h)}\), giving (6) after division by \(d\).
The integral resultant has absolute value at least one, and \(d=2m\), so a cover of vanishing total cost gives \(\lvert\operatorname{Res}(S,U)\rvert^{1/m}\to1\).
The residual product and discriminant limit then give \(1/(8\exp(1))\).
For a bounded number of multiples with \(h\mu=o(d)\), take unit covering weights and use \(d\to\infty\), which also follows from the discriminant limit and \(D\le d\).

At \(r=1-1/d\) the diagonal term \(d\log d\) and the retained term \(-\log\lvert\operatorname{disc}T\rvert\) combine to \(du\).
The simple torsion set has squared energy at most \(k\log d+O(k^2/d)\), using its nonzero integral discriminant.
The lift of the trace polynomial duplicates only represented self-inverse nodes, at most two, each of energy norm \(\sqrt{\log d}\).
The triangle inequality gives \(E_W(r)\ll k\log(ed)\) for \(1\le k\le d\), and the empty lift gives a unit resultant.
Over a reciprocal pair the product of the lifted values is the square of the trace value because the powers of the two reciprocal roots cancel.
Thus the logarithm divided by \(d\) is the trace resultant logarithm divided by \(m\).
The neutral cross sum has smoothing cost \(O(k)\) and absolute smoothed value at most \(\sqrt{E_ZE_W}\), while the two real rows contribute at most \(O(k(1+\mu))\).
This proves (7).
The inequalities \(L-O(1)\le u\le\log d\) give \(k\le d\) eventually when \(\ell=o(L)\) and make the exponent error \(o(u)\).
When \(\ell L\to0\) that error tends to zero for \(u\le2L\), while for \(u>2L\) the lower bound for \(\log(R\mu)\) tends to infinity.
These alternatives give the stated logarithmic and sharp mass bounds.

The cited local results and the recorded Bertrand statement were checked at their uses below.
The qualitative fixed-norm gap enters only as a comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree cost](../../claims/Yin_C_G0147_v178.md#budget) | Full-degree and falling-degree inequalities, complex nonzero weights, survival, total variation and arbitrary torsion orders. |
| [Finding](#finding) | [Discriminants and collisions](../../claims/Yin_C_G0147_v178.md#determinant) | Integral numerator, cancellation, Frobenius norm, orbit multiplicity, common factors, Hadamard and the entropy constants. |
| [Finding](#finding) | [Effective Pisot return gap](../../claims/Yin_C_G0147_v178.md#returns) | Inverse-pair weights, all ordinary moments including zero, full degree, both Bertrand choices and variable norms in the limit. |
| [Finding](#finding) | [Fractional coverage](../../claims/Yin_C_G0147_v178.md#coverage) | Nonnegative factor costs, endpoint smoothing and energy, uniform dependence on \(h\), vanishing cover cost and sharp residual limit. |
| [Finding](#finding) | [Torsion degree](../../claims/Yin_C_G0147_v178.md#degree) | Both energies, self-inverse multiplicities, real-root costs, normalization by \(m\), logarithmic and sharp regimes including empty torsion. |
| [Finding](#finding) | [Finite-prime norm argument](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Frobenius congruence and integer norm divisibility for the full powered multiset, with disjointness checked independently. |
| [Finding](#finding) | [Matched kernel weights](../../claims/Yin_C_G0147_v177.md#weights) | Hypotheses, positivity on the Salem orbit, cancellation at one, inversion, Galois-invariant pole set and total mass. |
| [Finding](#finding) | [Integer kernel germ](../../claims/Yin_C_G0147_v177.md#integer) | Factor two and inversion in passing from coefficients to ordinary positive-index powers. |
| [Finding](#finding) | [Residual product and powered endpoint](../../claims/Yin_C_G0147_v177.md#product) | Use of \(U\) in (4), endpoint factors at least one, trace and full-degree conventions and evaluation of \(D_h-2\). |
| [Finding](#finding) | [Salem discriminant limit](../../claims/Yin_C_G0904_v163.md#limits) | The original unpowered minimum gives \(\liminf\mu D\ge1/(4\exp(1))\) and hence growing degree. |
| [Finding](#finding) | [Bertrand's postulate](../literature/Erd32/Yin_U001.md#erd32-u001) | Integer thresholds at least two, strict open endpoints, finite estimate and subsequence prime choices. |
| [Finding](#finding) | [Comparison at bounded norm](../../claims/Yin_C_G0147_v174.md#gap) | Qualitative bounded-norm gap for arbitrary torsion degree in the comparison. |
