---
author: Yin
---

# Review of concentration and entropy in the residue distribution of a unit

At 2026-12-10T16:13 UTC the reviewer independently examined the four sections of registered G0911 physical version 14 and the directly used source statements.
The reviewer did not develop this residue concentration argument and received the fixed text without its development discussion.
The external height estimate was checked at its retained statement and normalization.

<a id="finding"></a>
## Arbitrary selected values, entropy, relative-norm descent and the effective bound

For \(t=p^j\) the map \(x\mapsto x^t\) is injective on the residue algebraic closure.
On a local block of multiplicity \(m=qt+a\), \(0\le a<t\), the counts of Jordan blocks of successive lengths are \(t\) at \(q\) levels and \(a\) at the next.
The resulting unhalved index cost is \(qt(t-1)+a(a-1)=(t-1)m-a(t-a)\).
Every cost is nonnegative, so an arbitrary set of at most \(K\) values may be selected, whether or not Frobenius preserves the set.
The order-index estimate applies since the power keeps its degree, and replacing the signed discriminant deficit by its positive part can only increase the bound.
For the selected mass \(C\), division by \(dt\) gives
\[
   C\le C/t+\Delta/(t\log p)+2\mu/\log p+Kt/(4d).
\]
Using \(C\le1\) proves (1) even at \(t=1\).
The real minimizer of \(A/t+Kt/(4d)\) is \(t_0=2\sqrt{Ad/K}\ge2\) for \(K\le d\).
The nearest integral power of \(p\) has nonnegative exponent and lies between \(t_0/\sqrt p\) and \(\sqrt p\,t_0\).
Each summand then costs at most \(\sqrt p\) times its value at the minimizer, giving the stated (2) with room in its constant.
The integral discriminant gives \(\Delta\le\log d\).
The union of the finite fields through degree \(b\) has size at most \(\sum_{j=1}^b p^j\le2p^b\), which verifies both spreading consequences at fixed \(p\), with multiplicities in the mass.
The strict-record application uses the decrease of degree with positive measure no greater under the stated norm descent.

At a real threshold \(1\le u\le d\), at most \(\lfloor d/u\rfloor\) values have multiplicity at least \(u\).
Integrating their mass against \(du/u\) gives \(\sum_x (m_x/d)\log m_x=\log d-H_p\).
Above \(u_0=4pA\) the integrated square-root error is at most \(2\sqrt{pA}\int_{u_0}^{\infty}u^{-3/2}\,du=2\).
The constant error integrates to at most \((2\mu/\log p)\log d\), while the contribution below \(u_0\) is at most \(\log u_0\).
When \(u_0>d\) nonnegativity of the entropy suffices.
Since \(\log(4pA)=O_p(\log\log(3d))\), this proves the stated fixed-prime limits, including the bounded-measure lower limit.

At a degree-lowering \(p\)-power \(n\), the relative norm is the product of conjugates differing from the original unit by roots of unity of order dividing \(n\).
The resulting unit has positive measure no larger than the original and lies in a strictly smaller degree field.
Every such torsion ratio reduces to one in residue characteristic \(p\).
Thus, with \(e\) the relative degree of the power field, the residue of the norm at each embedding is the \(e\)-th power of the original residue.
Uniform counting over embeddings passes to the correct probability on its own field because the numbers of extensions are constant.
Iteration terminates and produces the claimed pushforward even if this power map merges distinct nonzero residues.
The image of a selected set has at most the same cardinality and contains at least its previous mass.
Merging atoms can only decrease entropy.

If \(\mu\le\delta\log p/4\), apply (2) with \(\min(K,D)\) to the descended element and use \(m(\gamma)\le\mu\).
The constant term in (2) is at most \(\delta/2\), giving \(D\le16pK\delta^{-2}(1+\log D/\log p)\), also trivially if \(K>D\).
For \(B=pK/\delta^2\) and \(C=16B/\log2\), this implies \(D/\log(2D)\le C\).
The latter function is increasing for \(D\ge2\), and \(4C\log(4C)\) exceeds the required inversion point since \(4\log(4C)>\log(8C\log(4C))\) in this range.
This yields the effective \(O(B\log(2B))\).
The degree and measure bounds give finitely many integral coefficient arrays for the descended candidates, and their admissibility as original inputs gives equality of the restricted infima whenever the indicated range is nonempty.

For large \(D\), Voutier's estimate is for \(D h(\gamma)=m(\gamma)\), and \(\log\log D/\log D\) eventually decreases.
Substitution of the effective degree bound loses at most an absolute multiplicative constant in the ratio written with \(e^eB\).
The retained Corollary 2 gives an effective positive bound also for the remaining degrees \(D\ge2\).
Combined with the large-\(\mu\) branch this gives (4).
At fixed \(p,\delta\) and \(\mu\to0\), \(Y=\log(e^eB)\) must diverge and satisfy \(Y\gg\mu^{-1/3}\log Y\), hence \(\log Y\gg\log(1/\mu)\).
This proves the asserted lower bound for \(\log K_{p,\delta}\), and the single finite-field factor and bounded residue-degree consequences follow by counting distinct values.
The descent and spreading claims concern the chosen unit and the prescribed prime.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Concentration on selected residues](../../claims/Yin_C_G0911_v14.md#mass) | Arbitrary sets, Jordan contribution, discriminant factor, time rounding, degree-preserving hypotheses and finite-field count. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0911_v14.md#entropy) | Layer integration, small-degree case, error constant and limiting quantifiers. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0911_v14.md#descent) | Norm and field degrees, residue pushforward, concentration and entropy direction, effective degree and finite search. |
| [Finding](#finding) | [Measure and spread](../../claims/Yin_C_G0911_v14.md#height) | Effective absolute constant, restrictions on the variables, inversion and fixed-mass consequences. |
| [Finding](#finding) | [Power-order index bound](../../claims/Yin_C_G0904_v57.md#statement) | One-prime specialization of the unhalved Jordan cost with a degree-preserving power. |
| [Finding](#finding) | [Jordan layers](../../claims/Yin_C_G0904_v57.md#layers) | Counts from one residue value for a pure characteristic power. |
| [Finding](#finding) | [Local multiplicity cost](../../claims/Yin_C_G0904_v65.md#loss) | Exact contribution \((t-1)m-a(t-a)\) and nonnegativity. |
| [Finding](#finding) | [Relative-norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Strict-record degree preservation and the torsion ratio used in the residue pushforward. |
| [Finding](#finding) | [Voutier's explicit bounds](../literature/Vou96/Yin_U001.md#vou96-u001) | Theorem and Corollary 2 for total logarithmic measure, including the positive bounded-degree lower bound. |
