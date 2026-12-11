---
author: Yin
---

# Review of compatible cyclotomic corrections and their integral lifts

On 2026-12-11 at 02:50 UTC, a separate agent reviewed the four fixed sections of G0147 v106 for Yin.
The reviewer took no part in their development and inspected the fixed argument and direct dependencies without development notes, author explanations or prior findings on v106.

<a id="finding"></a>
## Compatible prime outputs satisfy rigidity at large cardinality and an exact lifting criterion

Each signed cyclotomic product has mean-zero boundary log and constant value one at the origin.
For \(n>0\) the reflected linear-factor formula identifies twice its Fourier coefficient with the coefficient of its normalized formal log, including zeros and poles on the circle.
Thus the \(L^1\) norm controls every such coefficient, and the first nonzero coefficient of the logarithm equals the first nonzero coefficient of \(C-1\), an integer.
Factoring \(1-z^j\) into primitive orders and inverting on multiples gives unique finite integral binomial coordinates.
For \(p\nmid j\), averaging the binomial logarithm over shifts by \(1/p\) gives its dilation divided by \(p\), because multiplication by \(j\) permutes the residues modulo \(p\).
The other terms are invariant under these shifts.
Consequently \((I-E_p)h_C=(I-D_p/p)h_{L_p(C)}\), and \(\|(I-D_p/p)^{-1}\|\le p/(p-1)\).
This gives the factor \(4\) for the low part, including \(p=2\), and isometry of dilation gives the factor \(5\) for the high part.
Powering the full list of roots sends a binomial of index \(pj\) to the \(p\)-th power of the binomial of index \(j\), fixing every prime-to-\(p\) index.

For \(ux>2T\), fixing \(p,d\) in the exceptional-pair test allows at most \((v/u)d+1\) positive values of \(e\), each admitting at most \(1+2T/d\) integers \(q\).
Summing over \(d\le T\) gives a uniform \(O_{u,v}(T^2)\) bound, while \(ux\le 2T\) already bounds the entire interval's prime count by \(O_{u,v}(T)\).
At the earliest nonzero high-part logarithmic coefficient from either side of the compatibility equality, both coefficients are integers, one possibly zero, and their absolute values are at most \(10K\).
The difference after multiplying by \(q,p\) has modulus at most \(16K\) because the two low factors have norms at most \(4K\) each.
Since \(p,q>2T\), a zero coefficient on one side or opposite signs would exceed this bound.
The absolute values of the remaining two coefficients therefore witness exceptionality.
For every nonexceptional pair both high factors vanish in additive notation, and the two products coincide.
Above the stated threshold any nonadjacent vertices have a common nonexceptional neighbor, and each vertex has an incident edge.
This proves both constancy and avoidance of each selected prime in the common binomial support.
For the two-prime example, direct powering gives the stated distinct outputs, and dilation preserves the \(L^1\) norm of each simple binomial log.

The quotients of the two powered corrections commute under further powering, and their logs are differences of the centered output logs because their own means are zero.
Their common norm cap is therefore \(2K\).
The resulting constant output \(G\) is fixed at all the selected primes and determines \(D=(C'/C)/G\) uniquely.
Conversely this factorization translates each centered output log by the single \(h_G\), giving the claimed norm bound and the quotient-diameter estimate.
On the primitive orders, a finite nonempty prime set has the simultaneous kernel described in v103, with one free signed integer for each order prime to the product.
Scaling a nonzero such element gives arbitrarily large original \(L^1\) norm by injectivity, without changing any powered output.
At times \(mp\) this assertion describes the ratio after applying the \(m\)-th power map.

For a primitive order \(p^kM\) with \(p\nmid M\), the output order is \(M\) for \(k=0,1\) and is \(p^{k-1}M\) for \(k\ge2\).
The respective multiplicities are \(1,p-1,p\).
It follows that the primitive output coefficients at positive \(p\)-valuation must be divisible by \(p\), while those at valuation zero are unrestricted.
The divisibility agrees with the binomial version, since both the sum over multiples and its finite Möbius inverse preserve divisibility on the set of indices divisible by \(p\).
The proposed section \(S_p\) fixes orders prime to \(p\) and sends an order \(h\) divisible by \(p\) to order \(ph\) with coefficient divided by \(p\).
These images have distinct order labels, and \(\varphi(ph)=p\varphi(h)\) in the latter case, so \(S_p\) preserves the weighted absolute-degree sum exactly.
It is a right inverse of \(\Phi_p\), taking precisely the allowed output data to integral lists.
The pushforward \(\Phi_p\) is a contraction because each single primitive input preserves its total multiplicity and addition may cancel coefficients.
Thus \(P_p=S_p\Phi_p\) is an integral-preserving projection with norm at most one.
Operations for distinct primes commute because the fibers and section factors depend only on the corresponding prime valuation.

For \(V_i=S_{p_i}G_{p_i}\), compatibility and the distinct-prime commutations give \(P_{p_i}V_j=P_{p_j}V_i\).
On applying \(P_{p_l}\) to the proposed lift, terms after \(l\) vanish and the terms preceding \(l\) become \(\prod_{j<i}(I-P_{p_j})P_{p_i}V_l\).
Their sum is \((I-\prod_{j<l}(I-P_{p_j}))V_l\), and the term at \(l\) supplies exactly the missing product.
This yields \(P_{p_l}C=V_l\) and hence \(\Phi_{p_l}C=G_{p_l}\) for every \(l\).
The construction stays integral, any two lifts differ by the simultaneous kernel, and the operator bounds give \(\sum_{i=1}^r 2^{i-1}=2^r-1\) times the largest reduced output degree.
For a single prime this reduces to the isometric integral section, and for the empty tuple the empty sum supplies a lift.
As a finite exact check I applied the reconstruction to signed primitive exponents at orders through 70 for \(2,3,5\), recovering all three powered outputs in all six prime orderings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Low and high factors](../../claims/Yin_C_G0147_v106.md#components) | Fourier injectivity, first nonzero coefficient, two binomial factorizations and the uniform bounds \(4,5\). |
| [Finding](#finding) | [Rigidity at many primes](../../claims/Yin_C_G0147_v106.md#rigidity) | Exceptional neighbor count, first logarithmic discrepancy, connectivity, common support and the explicit two-prime example. |
| [Finding](#finding) | [Actual corrections](../../claims/Yin_C_G0147_v106.md#comparison) | Shared quotient logs, uniqueness, converse, kernel ambiguity and interpretation at time \(m\). |
| [Finding](#finding) | [Integral reconstruction](../../claims/Yin_C_G0147_v106.md#lift) | Equivalent divisibility conditions, all prime-valuation cases, right inverse, commuting projections, telescoping lift, fibers and degree bound. |
| [Finding](#finding) | [Reflected factor formula](../../claims/Yin_C_G0917_v5.md#coefficient) | Positive-frequency coefficients of boundary logs at circle roots, extended by additivity to signed products. |
| [Finding](#finding) | [Simultaneous kernel](../../claims/Yin_C_G0147_v103.md#kernel) | Primitive-order free parameters, full vanishing conditions and arbitrary multiples in the kernel. |
| [Finding](#finding) | [Primitive-root fibers](../../claims/Yin_C_G0917_v7.md#precision) | Powers at valuations zero, one and at least two, with multiplicities \(1,p-1,p\) respectively. |
