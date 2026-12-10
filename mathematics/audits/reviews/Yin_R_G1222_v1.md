---
author: Yin
---

# Review of simultaneous local ramification and the central power coefficient

On 2026-12-10T15:51 UTC a reviewer outside the development of G0916 physical version 13 independently inspected its four fixed sections and the interfaces identified below.
The reviewer had previously inspected the minimum comparison degree, prescribed coefficient and power-fiber interfaces and had participated in the earlier reciprocal-seed infimum reduction.
No development dialogue, exploration notes or prior conclusions for the present argument were supplied or consulted.

<a id="finding"></a>
## Every local trace factor meets the prescribed divisibility on a stable substitution tower

The divisibility holds at every local factor for all the specified primes, and the resulting degree constraints preserve the absolute infimum in the stated quantifier order.
The two coefficient limits hold under their respective coprimality and divisibility assumptions on the observed power.

For \(p\)-adic valuation normalized by \(v(p)=1\), the binomial terms of \((1+x)^p-1\) have endpoint valuations \(1+t\) and \(pt\) for \(t=v(x)>0\).
Each interior term between them has valuation \(1+it>1+t\) for \(1<i<p\).
Thus the lower endpoint is unique off the equality \(t=1/(p-1)\); at equality cancellation can only increase the result from \(p/(p-1)\).
This also handles \(p=2\), when there are no intermediate terms.
Every \(w^{p^j}=\alpha\) is a unit, its residue has the same order \(N\) as that of \(\alpha\), and \(w^N-1\ne0\) by nontorsion.
If \(v(w_J^N-1)\ge p/(p-1)\), then all \(J\) forward applications increase the valuation by exactly one, yielding \(v(\alpha^N-1)>J\), contrary to the chosen \(J>A\).
A positive resulting valuation below \(p/(p-1)\) has only the low-valued inverse branch, dividing it by \(p\).
Iteration gives \(p^{-(j-J)}t_J\); there are finitely many \(t_J\) at the fixed stage, independent of the deeper root choice.

Explicitly, for \(j\ge J\) the exponent of \(p\) in the reduced denominator is \(\max(0,j-J-v_p(t_J))\), where the last valuation is the ordinary valuation of the nonzero rational number \(t_J\).
Other prime factors in that rational number do not affect this calculation.
The proposed constant bounds this below by \(\max(0,j-C)\), and for \(j<J\) the claimed power is one.
The value group of each finite extension containing \(w\) is \((1/e)\mathbb Z\), so the full reduced denominator divides its ramification index \(e\).
For an \(M\)-th root \(\beta\), choosing \(w=\beta^{M/p^j}\) imposes no condition on the prime-to-\(p\) part of \(M\).
The local trace subfield has extension degree at most two up to the root field, by \(X^2-(t-2)X+1\).
Multiplicativity of ramification indices therefore loses at most one power for \(p=2\) and none for odd \(p\).
Taking a maximum over the finitely many original conjugates at this prime makes the bound uniform over every local factor.

For an arbitrary rational irreducible factor of \(L(z^M)\), each of its local factors at \(p\) has degree divisible by its own ramification index.
The lower \(p\)-power obtained above divides each of these degrees and hence their sum, the rational factor degree.
The rational degree is the same integer for the separate primes, so the prime-power divisibilities multiply.
This yields the asserted lower degree bound also when some \(j_p<C_p\), because replacing negative exponents by zero only enlarges the product.
As the whole degree is \(M\deg L\), the factor count is uniformly bounded.
All factors are monic integer units, nontorsion, simple and of positive measure: a shared or repeated root is excluded by separability and the nonzero derivative of substitution at a nonzero root, and a torsion root would map to torsion in \(L\).
Under further substitution distinct factors retain disjoint nonempty root lists, so their count cannot decrease.
Every exponent \(B^{j_0}M\) lies between two divisibility-comparable diagonal exponents in the stable range.
Equality of the counts forces each factor at \(B^{j_0}\) individually to remain irreducible under every permitted substitution.

The fixed factor \(Q\) has \(0<m(Q)\le m(L)\) by additivity and substitution invariance.
The previously established strict upper choice for the initial seed lies below Smyth's nonreciprocal bound, forcing \(Q\) to be reciprocal; its subsequent substitutions preserve reciprocity.
Applying the local estimate back to \(\beta^{B^{j_0}M}\) retains the same initial-seed control at every prime, with the fixed diagonal exponent only improving divisibility.
For fixed seed and finite requirements all exponents can be taken large first, giving arbitrary degrees at the preserved measure.
The initial seed can then approach \(\Lambda\), whereas the restricted infimum is always bounded below by the absolute one.
At a single prime \(d=p^j\deg Q\); every trace factor degree is at least \(p^{j-C_p}\), so the minimum comparison degree \(2(h+1)\) eventually exceeds any given \(o(d)\) with the seed fixed.
No constant uniform over the seeds is needed in taking the infimum.
For mixed growth the floors bound each \(p^{j_p}\) between \(X^{\theta_p}/p\) and \(X^{\theta_p}\), giving the stated powers of \(d\) simultaneously.

Finally, when the exponent \(k\) is prime to \(B\), it is prime to \(M\).
Within each \(M\)-element fiber the torsion multipliers are permuted, and coincidences between different images retain the required multiplicities.
The resulting sparsely substituted polynomial \(Q_{[k]}(z^M)\) has the coefficient norm of \(Q_{[k]}\).
For real reciprocal \(F_{[k]}\) with positive unit endpoints the central square coefficient is exactly that norm squared.
Jensen and the bound \(\prod_\alpha(1+|\alpha|^k)\le2^{\deg Q}e^{km(Q)}\) give the two normalized bounds, valid with no upper growth condition on the chosen coprime depth.
For \(k\mid M\) the fibers instead map \(k\)-to-one onto the solutions of \(z^{M/k}=\alpha\), producing \(Q(z^{M/k})^k\).
Haar invariance gives the rate \(\log\|Q\|_{2k}\), tending to \(\log\|Q\|_\infty\) for fixed \(Q\).
If \(M=B^j\) with \(2\mid B\), the indicated dyadic example divides \(2^j\) for large \(j\).
A two-term monic unit polynomial is cyclotomic up to factors, so the nontorsion \(Q\) has squared coefficient norm at least three.
The corresponding lower bound for the limiting rate is independent of its degree.
At exponent \(M\) the fiber over each root of \(Q\) has size \(M\), consistent with the separate intermediate-power bound; that bound is not required for either limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local restrictions and infimum](../../claims/Yin_C_G0916_v13.md#infimum) | Simultaneous restrictions, sublinear single-prime demand, unrestricted infimum and seedwise tower selection. |
| [Finding](#finding) | [Local valuation](../../claims/Yin_C_G0916_v13.md#local) | Binomial branches, finite-stage denominator, prime-to-\(p\) factors and transfer to every trace field. |
| [Finding](#finding) | [Stable irreducible factors](../../claims/Yin_C_G0916_v13.md#stable) | Divisibility of rational degrees for each prime, factor-count stabilization, reciprocity, growth rates and infimum. |
| [Finding](#finding) | [Central coefficient](../../claims/Yin_C_G0916_v13.md#coefficient) | Coprime full fibers, dividing dyadic powers, Haar identities and both limiting rates. |
| [Finding](#finding) | [Least comparison degree](../../claims/Yin_C_G0916_v12.md#minimum) | Relation \(2(h+1)\) between the local factor degrees and required comparison degree. |
| [Finding](#finding) | [Reciprocal small seeds](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | Absolute infimum and the nonreciprocal lower bound on positive factors. |
| [Finding](#finding) | [Central coefficient identity](../../claims/Yin_C_G0923_v5.md#depth) | Reciprocal power polynomials and the squared coefficient norm. |
| [Finding](#finding) | [Intermediate power fibers](../../claims/Yin_C_G0923_v6.md#propagation) | Independent comparison with the actual full fiber at exponent \(M\). |
