---
author: Yin
---

# Review of the neutral coefficient bound for periodic Salem traces

## Finding

At 2026-12-26T06:38 UTC an isolated agent for Sheng Yin independently reviewed the entire working candidate Yin_C_G0933_v117, SHA-256 `4DC608D98AA4EA3940175B915A67723307F8AA5FC6E5B8E81BD4EE4D98843950`.
The reviewer had no part in proof development and formed initial findings from the candidate and the mathematical inputs before consulting the two selected decisions, their findings and the source inspection record.
No development discussion or author defense was used.
I found no gap in (2) or its trace dual specialization under the stated hypotheses.

Shifting by \(h\) multiplies the real coefficients by reciprocal factors \(e^{\pm\mu h}\), and conjugation preserves each pair's cost.
The window length follows from \(3/4-2/3=1/12\).
After the sign choice, the second summand of \(F\) has magnitude at most \(\mu^{-1/3}\), while extending the right endpoint multiplies the first by only \(e^{2\mu}\).
Thus \(F''=\mu^2F\) gives both stated bounds even for opposite signs.
Integrating twice over a unit square gives the increment spacing uniformly in the twist.
The range enlarged by \(2\delta\) has length \(o(1)\), so at most \(1+2\delta/(\mu^{4/3}/2)=1+4\mu^{-2/3}\) terms are discarded.
On each of at most two blocks the endpoints and variation of the reciprocal together cost at most \(1/\delta\), giving (3) after division by \(L\).

Removing \(2d-3\) unordered pairs from the discriminant costs at most \(4d\log 3\) in the ordered sum eventually.
The radial comparison adds at most \(-\tfrac12(d-2)(d-3)\log r=O(d)\) to the negative logarithmic sum, and the diagonal adds \((d-2)\log d\).
The absolutely convergent expansion has nonnegative power-sum terms.
For a Salem number of degree \(d\), \(\alpha>1\) excludes torsion and \(d h(\alpha)=\mu\).
I accept Voutier's Corollary 2 at the recorded statement scope in arXiv:1211.3110v1, §1, pp. 1 and 4, without rechecking its proof.
Thus \(\mu^{-1}<\log^3(3d)/2\), forcing \(d\to\infty\) and \(L=O(\log^4(3d))\).
Since \(r^{-L}=1+o(1)\), the off-diagonal absolute row sum is \(O(L^{3/2}\sqrt{d\log d})=o(d)\), independent of the starting index.
The row Gram matrix bounds the squared operator norm in (4).

Failure of (2) gives \(\sum_j|V_j|^2\le 2d\cdot2D/(4\cdot10^5d\mu)\) counting both embeddings.
Even a negative starting index samples distinct residues modulo \(n\) since \(L\le n\), so the mean squared trace error is \(o(1)\).
The loss in (5) is at most \(48\pi^2/10^5+o(1)\).
For each logarithmically charged pair, \(\|g'\|_\infty\le8\pi^2|\gamma_z|\) and \((\sum_{k\ne0}k^{-2})^{1/2}<2\) give nonconstant Fourier mass at most \(8\pi|\gamma_z|<32|\gamma_z|\).
Absolute convergence permits multiplication and termwise averaging even with coincident frequencies.
The resulting bound \(O(e^{D/4}\mu^{1/3}/D)=O(\mu^{1/12}/D)\) contradicts (5) for any tie choices.

Interpolation reads the trace against \(1/P'(\alpha)\) as the leading power-basis coefficient, integral for every \(\alpha^j\) since \(P(0)=1\) puts \(\alpha^{-1}\) in the order.
The reduction therefore has every positive period.
At either real root \(u\), \(P'(u)=u^{d/2-1}(u-u^{-1})T'(s)\).
The powers cancel in the product and \((s-2)T'(s)\ge |P(1)|\ge1\), giving \(|AB|\le(s-2)/(s+2)<1\).
Using only the quadratic upper bound on each minimum yields \(\sum_{z\in Z}|\gamma_z|^2\ge D/(2\cdot10^5 d\mu)\).
The comparison citations supply no premise, and this review gives no nonzero periodic reduction, unrestricted product bound or Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v117.md#statement) | Bilateral periods, product, energy, every pair choice, bound and specialization. |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0933_v117.md#window) | Both signs, length, curvature and uniform twist estimate (3). |
| [Finding](#finding) | [Square sum](../../claims/Yin_C_G0933_v117.md#short) | Discriminant, radial expansion, degree and Gram bound (4). |
| [Finding](#finding) | [Split](../../claims/Yin_C_G0933_v117.md#split) | Pair factors, periodic error, (5), Fourier mass and contradiction. |
| [Finding](#finding) | [Dual](../../claims/Yin_C_G0933_v117.md#dual) | Integral traces, reciprocal derivatives and real product. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v117.md#scope) | Limits of the implication only. |
| [Finding](#finding) | [Increment argument](../../claims/Yin_C_G0147_v186.md#gap) | Spacing and block summation rechecked with the new curvature bounds. |
| [Finding](#finding) | [Trace pairing](../../claims/Yin_C_G0345_v626.md#conductor) | Interpolation on the monogenic order and integrality. |
| [Finding](#finding) | [Voutier unit](../literature/Vou96/Yin_U001.md#vou96-u001) | Recorded edition and statement-level inspection. |
| [Finding](#finding) | [Corollary 2](../literature/Vou96/Yin_U001.md#height) | Degree, nontorsion and total logarithmic measure. |
| [Finding](#finding) | [Increment decision](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Selection of the original block argument. |
| [Finding](#finding) | [Increment review](Yin_R_G1453_v1.md#finding) | Original twisted blocks and reciprocal variation only. |
| [Finding](#finding) | [Dual decision](../../claims/Yin_C_G0345_v626.md#decision-salem-period-power-saving-reviewed) | Selection of the trace dual calculation. |
| [Finding](#finding) | [Dual review](Yin_R_G0562_v763.md#finding) | Power-basis pairing only. |
