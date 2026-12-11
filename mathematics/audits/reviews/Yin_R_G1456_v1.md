---
author: Yin
---

# Review of the exterior weights in bilateral integer moments

<a id="finding"></a>
## The exterior-weight estimates and the Salem obstruction hold

At 2026-12-11T12:56 UTC an agent for Yin independently checked the complete statement and proof of G0147 v187 and its uses of G0147 v186.
The reviewer received the fixed candidate and the scope of the check, took no part in developing the proof and formed the finding without consulting development discussions, author explanations or earlier review findings.

An integer shift leaves the absolute neutral measure and the product of the two exterior coefficients invariant.
At the balancing point their magnitudes agree, and a shift by at most \(3/2\) gives \(|C|\le 2e^{3\mu/2}G<3G\) for \(\mu<1/16\).
Cancellation can occur only at the balancing point with opposite signs, so moving one integer step in that case gives \(C\ne0\).
Summing the moments at \(h+n\) and \(h-n\) yields the symmetric exponential in v186 with coefficient \(C\) and a complex circle measure of variation at most \(2W\).
The two strict hypotheses exclude the first and third terms in the minimum in v186, giving \(G\ge1/(96\mu)\).

The single-index and pair-inclusion probabilities give the stated variance for sampling without replacement, including degenerate circle points where the variance vanishes.
Integration followed by averaging over \(q\) therefore leaves at least half the subsets eligible.
For \(m=4k(k+1)\) the count \(\tfrac12 N^{m/2}>N^{k(k+1)/2}\) is strict even at \(k=1\).
The two distinct subsets in a common class give a nonzero difference polynomial with at most \(2m\) coefficients of absolute value one and vanishing derivatives of every order below \(k\) at one.
Their common centering function cancels at each dilation.
At least \(2N\) dilations meet the integral bound, while the \(8N\) distinct test points and the degree below \(N\) exclude at most \(N-1\) dilations.
When \(V=0\), all subsets and dilations meet their respective integral conditions.

The integer combination of translates multiplies both real weights by their nonzero polynomial evaluations and the neutral measure by \(P(z^q)\).
Equal power sums cancel all Taylor terms through order \(k-1\), giving (4) for either sign.
From \(q\le4N\) and \(k\le e^{L/32}\) one gets \(\log x\le14\log2-3L/4\le-L/2\) for \(L\ge128\).
With \(\log(2m)+x\le L/6\), the resulting factor is at most \(e^{-kL/3}\) for each evaluation.
The new variation satisfies \(8\pi W\le(3\pi/32)L\), so \(10\log2+8\pi W<L\) also holds at the stated endpoints.
This proves (2).
For \(L\ge2048(1+V)\), the chosen floor is at least \(L/(4096(1+V))\), and it is at most \(L/2048\le e^{L/32}\).
Since \(L-\log96>0\), (2) gives (1), and division by \(L\) gives the claimed growth for bounded \(V\).

For a Salem unit the unweighted bilateral moments are traces of algebraic integers.
Successive differences along a convergent subsequence of torus powers with increasing exponent gaps give positive \(h_j\to\infty\) and simultaneous convergence of all neutral powers to one.
The integral Laurent multiplier preserves integrality in both directions and has equal values on reciprocal nodes.
On each neutral conjugate its value is \((2-2\operatorname{Re}(\zeta^{h_j}))^2>0\) because such a conjugate has infinite order.
These finitely many values tend to zero, whereas the common real-node weight diverges.
Restricting exponents to multiples of a fixed torsion order leaves the recurrence argument valid and annihilates those torsion nodes.
Every Salem number is therefore represented under each strictly positive neutral cap, with the same \(\log\lambda\) before and after filtering.
Allowing additional finite torsion support preserves the set of possible Salem numbers.
The comparison with v186 concerns its small total weight on the Salem orbit, which allows torsion to carry additional mass.
Neither construction decides whether Salem numbers can approach one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exterior-weight bounds](../../claims/Yin_C_G0147_v187.md#tradeoff) | Bilateral integrality, signed real weights, translation, cancellation, symmetrisation, complex variation and conclusions (1) and (2). |
| [Finding](#finding) | [Sparse polynomial](../../claims/Yin_C_G0147_v187.md#filter) | Sampling variance, averaging, simultaneous moment collision, sparsity, degree, root count and dilation selection including zero variation. |
| [Finding](#finding) | [Filtered weights](../../claims/Yin_C_G0147_v187.md#attenuation) | Both real evaluations, nonvanishing, Taylor cancellation, variation of the filtered measure, constants, floor choice and endpoint inequalities. |
| [Finding](#finding) | [Salem representations](../../claims/Yin_C_G0147_v187.md#salem) | Bilateral integrality, reciprocal positive weights, simultaneous recurrence, limiting masses, optional torsion and the equivalence for every positive neutral cap. |
| [Finding](#finding) | [One-frequency estimate](../../claims/Yin_C_G0147_v186.md#gap) | Established symmetric exponential bound for a nonzero signed real coefficient and nonnegative integer-index moments with complex neutral variation at most \(2W\). |
| [Finding](#finding) | [Salem-orbit mass with torsion](../../claims/Yin_C_G0147_v186.md#torsion) | Scope of the comparison with the earlier small-orbit-mass construction. |
