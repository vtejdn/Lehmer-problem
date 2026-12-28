---
author: Yin
---

# Independent review of strict Mahler comparison by orthogonal compression

<a id="finding"></a>
## Equivalence for a prescribed target

At 2026-12-28T05:14 UTC I completed the mathematical review of [C951 v1](../../claims/Yin_C_G0951_v1.md#criterion) for Sheng Yin as an isolated Codex agent outside the development of the proof.
The file through the end of the assembly section had SHA-256 `38158B3B6AF2F556E960B7EBB5D9ADB1D9D7D145ADD9093DF7206E630AEE6DB9` and no assessment.
I reported my initial findings from that text and its direct mathematical inputs before consulting the earlier reviews of those inputs and the source evidence for the comparison.
I received no development discussion or prior verdict on this argument.

Both implications hold, including the algebraic version and the variant in which the number of columns is free to be chosen and only divisibility is required.
The construction needs a prescribed target of smaller measure.
It gives no existence theorem for an integral competitor of positive measure and no resolution of the common Task.

### Necessity

For any monic polynomial, replacing the variable by its \(s\)-th power replaces a nonzero root of modulus \(R\) by \(s\) roots of modulus \(R^{1/s}\), and zero roots remain neutral for the measure.
Thus the padded diagonal has multiplicative measure \(e^\mu\), and substitution by \(z^{tr}\) preserves the target measure.
When \(k>0\), triangularization puts the product of the \(k\) exterior eigenvalues of the compression on the diagonal of its \(k\)-th exterior power, even with repeated eigenvalues.
The exterior power of \(U\) is isometric and its adjoint is contractive.
An equality at \(e^\mu\) would therefore give a unit vector mapped by \(\bigwedge^k U\) into the span of coordinate wedges attaining that modulus for \(\bigwedge^k D\).
Every such wedge contains every exterior index, since omitting one strictly decreases the product even if all other exterior factors are retained.
There is an exterior index \(j\) because \(\mu>0\).
Deleting it kills that image, whereas \(\|F_j Ux\|^2\ge(1-\|EU\|^2)\|x\|^2\) gives a left inverse for \(F_j U\) and hence for its exterior power.
This contradiction proves strictness.
For \(k=0\) the compressed measure is zero in logarithmic units.
The monic cofactor contributes nonnegative measure, so one admissible pair suffices in either formulation.

### Sufficiency

The positive proportions \(L_i/\mu\) leave strict slack even for \(\lambda=0\).
Rational approximation within their simplex fixes one \(t\) before \(r\) varies.
In block \(i\) each root index occurs \(t_i\) times, so the sum of the lower bounds for the rational \(c_p\) is \(t_i\lambda/(tL_i)<1\).
In particular \(I-X\) has a fixed positive lower bound.
The factor two above the diagonal cancels the off-diagonal part of \(A\) exactly.
For fixed \(w\), \(\Re\exp(w/r)=1+\Re(w)/r+O(r^{-2})\), so \(rA\) tends to a strictly positive diagonal matrix.
Each entry of \(H\) is \(O(r^{-1})\) in fixed dimension.
Since \(\psi\sim2\pi r^{-1/3}\), the smallest eigenvalue of \(A/(1-\cos\psi)\) is of order \(r^{-1/3}\), dominating the norm \(O(r^{-2/3})\) of \(H/\sin\psi\).
No commutation of these two Hermitian matrices is required.
Their prescribed combinations give positive \(W_\pm\) with sum tending to zero, leaving \(W_0>0\).
The stacked matrix has Gram matrix \(I\), and the real and imaginary parts of the compression are \(I+(\Re a-1)X-A\) and \((\Im a)X+H\).
These recover the triangular matrix with the required spectrum.
The exterior row has squared norm \(\sum_p c_p<1\).

All block estimates hold together beyond a common threshold because the number of blocks before rotation is fixed.
Rotation permutes the \(r\)-th roots of unity for each neutral phase, giving \(3\sum_i t_i h=3th\) copies of each.
The \(r\) rotated exterior entries exhaust each original exterior occurrence, and unused rows, including those for any zero roots of \(P\), may vanish.
The direct sum retains the maximum exterior row norm.
The residue \(\ell\) modulo \(t\) and quotient \(k\) uniquely index each exponent \(\ell+tk\) for each occurrence of each nonzero target root.
This gives all \(trh\) eigenvalues with multiplicity.
For algebraic data the exponentials used as entries are roots of algebraic numbers or roots of unity.
Conjugation and interpolation at the distinct positive eigenvalues preserve algebraicity, including for repeated eigenvalues of the weight matrices.

### Arithmetic and source scope

A monic integral factor supported on powers of \(z^{tr}\) loses a multiple of \(tr\) zero roots when stripped of its initial power of \(z\).
Its remaining coefficients give a monic integral target of degree at most \(d\), still of positive measure because an exterior root survives.
Conversely an integer polynomial of degree at most \(d\) with measure strictly between zero and \(\mu<\log 2\) has leading coefficient of modulus one and retains positive measure after removal of all zero roots.
After a sign change if needed, this gives a target for the construction.
The degree minimum in (9) therefore excludes the proposed factor on a strict record, even at equal degree.

I checked the exterior power calculation and the degree minimum directly and compared their scopes with [R562 v1190](Yin_R_G0562_v1190.md#finding) and [R1890](Yin_R_G1890_v1.md#finding).
The trace compression in [R562 v1775](Yin_R_G0562_v1775.md#finding) concerns a reciprocal lift, and the permutation average in [R2427](Yin_R_G2427_v1.md#finding) concerns addition of traces.
For the latter, the coefficient weight \(\binom{g-i}{j}/\binom gj\) agrees with the recorded [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions), arXiv:1504.00350v2, Definition 1.1, p. 2.
Both constructions serve only for comparison.
I found no missing source input for the proof.
I used the recorded source inspection and did not recheck the original paper, unrelated results in the cited claims, the history of the draft or the strategy and participation decisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0951_v1.md#origin) | Mathematical comparison and distinction between prescribed and sought integral targets. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0951_v1.md#criterion) | Full hypotheses, quantifiers, equality, divisibility and algebraic versions. |
| [Finding](#finding) | [Strictness](../../claims/Yin_C_G0951_v1.md#strict) | Exterior products, equality support, injectivity, zero exterior count and factors. |
| [Finding](#finding) | [Allocation](../../claims/Yin_C_G0951_v1.md#allocation) | Fixed common denominator, angle choices, multiplicities and zero target measure. |
| [Finding](#finding) | [Block](../../claims/Yin_C_G0951_v1.md#block) | Triangular entries, positivity estimates, isometry, projected norm and algebraic square roots. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0951_v1.md#assembly) | Rotation, padding counts, target exponents, both arithmetic directions and their limits. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total root formula, leading coefficient, multiplicities and unrestricted integer domain. |
| [Finding](#finding) | [Diagonal compression](../../claims/Yin_C_G0901_v130.md#critical) | Exterior power norm argument alone, independent of derivative and field hypotheses. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Minimum in (9) through degree \(d\) and leading coefficient below the ceiling. |
| [Finding](#finding) | [Trace compression](../../claims/Yin_C_G0904_v122.md#signatures) | Isometric compression of trace coordinates for comparison. |
| [Finding](#finding) | [Finite free addition](../../claims/Yin_C_G0949_v1.md#test) | Permutation average, shifted traces and integral factor question for comparison. |
| [Finding](#finding) | [MSS15](../literature/MSS15/Yin_U001.md#finite-free-definitions) | Symmetric additive coefficient convention for the comparison only. |
