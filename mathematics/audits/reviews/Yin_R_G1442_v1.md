---
author: Yin
---

# Review of angular matching bounds for signed cyclotomic comparisons

<a id="finding"></a>
## The bounds hold uniformly over cyclotomic corrections

At 2026-12-11T11:36 UTC an agent for Yin independently reviewed the full statement and proof of G0917 v15.
The reviewer received the candidate and the requested scope, had no part in developing the proof, and consulted its two cited mathematical inputs without receiving development discussion, author explanations or earlier findings on this candidate.
The one-polynomial and two-polynomial bounds, the partial-matching estimate, the power-packing consequence and the example all hold with the stated constants.

Reversal identifies the \(\gamma\)'s in \(\prod(1-\gamma z)\) with the original roots, with multiplicities and directions preserved.
At the first unequal coefficient index the difference is an integer of absolute value at least one.
For a normalized inner factor \(B\) of boundary modulus \(e^x\), the average of \(e^{-x}B\) over rotations by the \(j\)-th roots of unity descends to a disk map in \(z^j\) with value \(e^{-x}\) at zero.
The derivative form of Schwarz–Pick gives \(|b_j|\le 2\sinh x\) for \(j>0\), also valid when \(x=0\) since then \(B=1\).
When the second list is cyclotomic the inner contribution is \(-b_r\).
On the unit circle the derivative of \(T_r\) equals \(w^{r-1}K_r(1/w)\) for the Fejér mean \(K_r\), so the derivative bound extends to every chord in the disk.
Moving a folded point of original radius \(t\) to its direction costs \(1-e^{-|\log t|}\le|\log t|\).
The total of the latter quantities is \(2m\) by the unit constant term, and cyclotomic factors add zero.
Thus \(1\le2\sinh m+e^m(2m+A)\) holds for each comparison, giving both lower bounds in (1) and their infimum form.

For the partial matching, Parseval gives the exact squared norm \(e^{2m}-1\) of the positive-index coefficients.
Only \(r-1\) of them enter \(T_r\), together with its coefficient from \(b_0=1\).
Cauchy–Schwarz gives the stated bound on the supremum even at \(r=1\).
The removed pairs cost at most twice this supremum each in the difference of \(T_r\) sums, while the retained radial costs are bounded by \(2m\).
In (2) the deletion error tends to zero under the two given limits because \(e^{2m}-1=O(m)\) as \(m\to0\).

For two polynomials the endpoint terms are \(d_r-b_r\), and \(|1-2j/r|\le1\) on the interior.
The interior bound follows from Cauchy–Schwarz and \((e^{x+y}-1)^2-(e^{2x}-1)(e^{2y}-1)=(e^x-e^y)^2\).
The product of the two normalized inner factors has boundary modulus \(e^{x+y}\), and the radial cost on both sides is at most \(2(x+y)\).
These estimates give the exponential expression in (3), and its linear lower bound follows by applying \(e^{-t}\ge1-t\) to both exponentials.
This calculation requires distinct corrected products, which follows for distinct powers of a positive-measure seed from their different logarithmic measures.
The full power polynomial is integral by symmetric functions of the roots, has unit constant coefficient, and has measure \(am\) when each powered root keeps its multiplicity.
Since \((a+b)m\le2c\), the bound \(1-12c\) holds before taking the infimum over corrections, even if the choices differ for every pair.
At \(c=1/24\), each set of diameter strictly less than \(1/2\) can contain at most one of the \(\lfloor1/(24m)\rfloor\) powers.
The strict lower bound on \(m\) follows from \(\lfloor1/(24m)\rfloor\le K\).

In the example the two positive reciprocal roots of \(y^2-3y+1\) each give one root in each \(h\)-th root-of-unity direction, so multiplicities match those of \((x^h-1)^2\).
The \(h\) exterior roots together contribute precisely the logarithm of the larger root in \(y\).
The general packing conclusion supplies a height gap only under the stated covering hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed comparisons](../../claims/Yin_C_G0917_v15.md#comparison) | First unequal integral coefficient, normalized inner term, Fejér derivative, radial cost, (1), linear height bound and uniform infimum. |
| [Finding](#finding) | [Partial matchings](../../claims/Yin_C_G0917_v15.md#partial) | Parseval, the finite coefficient sum, arbitrary deleted pairs, (2) and both limiting conditions. |
| [Finding](#finding) | [Two polynomials and powers](../../claims/Yin_C_G0917_v15.md#powers) | Distinct corrected products, endpoint and interior constants, (3), power multiplicities, pairwise infima and the strict covering bound. |
| [Finding](#finding) | [Zero-cost example](../../claims/Yin_C_G0917_v15.md#example) | Directions, both multiplicities, measure for all positive \(h\) and scope of the general bound. |
| [Finding](#finding) | [Reflection and Fejér identity](../../claims/Yin_C_G0917_v5.md#coefficient) | Normalizations, coefficient signs, product of inner factors, folded lists and the disk Lipschitz estimate. |
| [Finding](#finding) | [Rotation-averaged coefficient estimate](../../claims/Yin_C_G0147_v61.md#factors) | Schwarz–Pick after averaging rotations of a bounded analytic function with prescribed constant coefficient. |
