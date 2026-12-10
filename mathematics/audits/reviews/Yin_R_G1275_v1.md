---
author: Yin
---

# Review of the Frobenius estimate on two conductors of one powered polynomial

On 2026-12-10T19:50 UTC I reviewed the three sections of the completed G0147 version 23 candidate and its cited mathematical interfaces.
In developing separate multi-power estimates for version 24 I had already used and discussed the elementary primitive-norm lower bound for an integral coefficient difference.
I rechecked that common input here.
I independently reviewed the passage to two conductors of a single power, the matching and exceptional-set counts, the target-measure construction and the sufficient density criterion.
I did not develop those arguments or receive their proof discussion.

<a id="finding"></a>
## Folding, disjoint pairs and approximation inside a prescribed interval

The full powered polynomials are monic of the original degree \(d\), even when some powered conjugates coincide.
The coefficient congruence gives an integral quotient by \(p^{1+v_p(a)}\) and comparison of the two Mahler measures proves that quotient is nonzero.
Since the top coefficients agree, its degree is at most \(d-1\).
For an exceptional conductor the whole monic \(\Phi_n\) divides the quotient, giving the stated cumulative totient budget, including the linear conductor.
At each remaining conductor the full cyclotomic norm of the integral quotient is a nonzero integer, so the primitive mean of \(\log|P_{pa}-P_a|\) is at least \(k\log p\).
The elementary triangle bound then gives \(k\log p-\log2\) for the mean of the pointwise maximum.

If \(w^p=z\) and \(z\) has order \(n\), the order of \(w\) is determined by \(\operatorname{ord}(w)/\gcd(p,\operatorname{ord}(w))=n\).
For \(p\nmid n\) exactly one preimage has order \(n\), since raising to \(p\) permutes that primitive orbit.
All other preimages have order \(pn\).
For \(p\mid n\), all \(p\) preimages have order \(pn\).
On taking the union over primitive \(z\), each point in each occurring class appears once, and \(\varphi(pn)/\varphi(n)\) is respectively \(p-1\) or \(p\).
This also gives the claimed multiplicities at \(n=1\).
Factoring \(X^p-z\) on each original conjugate of \(\alpha^a\) gives the modulus product with these exact classes.
Taking the positive part before averaging bounds the \(pa\)-term at \(n\) by \(e_n H^+_{a,n}+(p-e_n)H^+_{a,pn}\).
The additional \(H^+_{a,n}\) comes from the unpowered member of the pointwise maximum, giving coefficients of sum \(p+1\) in (1).

The squarefree expansion for the second moment of \(m/\varphi(m)\) has nonnegative coefficients and convergent majorant \(\prod_\ell(1+O(\ell^{-2}))\) after summing the multiples of each divisor.
On \(2^jx<m\le2^{j+1}x\) with \(\varphi(m)\le x\) that squared ratio exceeds \(2^{2j}\).
The resulting \(O(2^{-j}x)\) bound is summable in \(j\), so only \(O(x)\) orders can have totient at most \(x\).
Splitting a nonempty set of totient weight \(D\) at \(x=\sqrt D\) proves the cardinality bound \(O(\sqrt D)\).
This differs from applying a pointwise lower bound for the totient, which by itself need not give this exponent.

The lower endpoints of the matching have even \(p\)-valuation, and the upper endpoints have odd valuation.
Conversely every odd-valuation integer up to \(M\) determines exactly one such matched edge by division by \(p\).
Summing \(\lfloor M/p^{2j+1}\rfloor-\lfloor M/p^{2j+2}\rfloor\) gives \(M/(p+1)+O_p(\log(2M))\), uniformly for the real cutoff in the statement.
Deleting exceptional lower endpoints costs \(O(\sqrt d)\) edges, and (1) places at least one distinct large endpoint on every retained edge.
The odd-valuation integers meet every edge, including the edges unused by the matching, so matching size and minimum vertex cover agree here.
This establishes the exact scope of the sharpness statement about the edge constraint.

At \(K=\lceil2M+2\rceil\), the harmonic norm upper bound controls the sum with weights \(\varphi(r)/r\) by \(O_{B,L}(M)\), because both \(d\log K/K\ll_L M\) and \(a\mu K\ll_{B,L}M\).
The signed means \(V_{a,r}\) are nonnegative.
Markov's inequality for those weights followed by Cauchy–Schwarz against \(\sum_{r\le M}r/\varphi(r)\ll M\) removes \(O_{B,L}(M/\sqrt{\omega_d})\) conductors in natural counting.
The relation \(H^-_{a,r}=H^+_{a,r}-V_{a,r}\) then gives simultaneous lower bounds for the same retained endpoints.
At an order with unit resultant the inverse is integral in \(\mathbb Z[X]/(\Phi_r)\), and the circle supremum of any representing polynomial is at most its coefficient length.
The largest sampled inverse modulus is at least \(\exp(H^-_{a,r})\) whenever \(H^-_{a,r}>0\); when that mean is zero the unit norm forces inverse modulus one at every embedding.

The failure of a positive gap supplies the indicated degree-preserving reciprocal units, and bounded degree would give only finitely many possibilities with bounded measure by the elementary coefficient bounds for a monic polynomial.
For fixed \(t>0\) the mesh \(2^{j_i}\mu_i\) lies in \((t/(2u_i),t/u_i]\) eventually, so the selected exponent is positive and the target error is nonnegative and strictly smaller than the mesh.
Also \(v_2(a_i)\ge j_i\) and \((j_i+1)\log 2\ge u_i-\log u_i+\log t\).
Use (3) for the original seed with exponent \(a_i\), for which \(a_i\mu_i\le t\), and then identify its full powered polynomial with the actual minimum \(Q_i\).
With \(\omega=\sqrt{u_i}\) the error count is \(o(M_i)\) and the loss in the lower bound is \(o(u_i)\).
This proves the coefficient \(1/3\) in both the endpoint fraction and the leading one-sided logarithmic lower bound, with \(u_i\) referring to the seed.
For any fixed \(t\) in the stated interval, the constructed \(Q_i\) eventually have measure in that interval and preserve degree under every power.
For fixed \(C,L,\eta\), the large-value set in (4) is eventually disjoint from the set with minimum at most \(C\) in (5), and their cardinalities would sum to more than \(M_i\).
The strict surplus \(\eta\) is used here.
The comparison with prime torsion has the asserted bounded profile on a natural-density-one set, and its powered polynomials coincide for exponents coprime to their prime order.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single-power conductor edge](../../claims/Yin_C_G0147_v23.md#edge) | Independent verification of the fold at \(p\mid n\), \(p\nmid n\), and \(n=1\), with the common integral-difference input rechecked as disclosed. |
| [Finding](#finding) | [Disjoint pairs and density](../../claims/Yin_C_G0147_v23.md#density) | Totient budget to cardinality, matching and cover, simultaneous negative part and unit-resultant inverse. |
| [Finding](#finding) | [Prescribed positive interval](../../claims/Yin_C_G0147_v23.md#interval) | One-sided precision for arbitrary fixed target, power valuation, preservation of degree and the sufficient density criterion. |
| [Finding](#finding) | [Frobenius differences and circle folding](../../claims/Yin_C_G0911_v7.md#difference) | Full-list coefficient congruence, nonvanishing by distinct measure, and the Haar comparison used for context. |
| [Finding](#finding) | [Finite harmonic estimate](../../claims/Yin_C_G0147_v6.md#harmonic) | Original field norm, finite real cutoff, integer majorant and \(a\mu\) dependence. |
| [Finding](#finding) | [Unit and power-degree descent](../../claims/Yin_C_G0911_v1.md#digits) | Conditional supply of reciprocal units of small positive total measure with every power preserving degree. |
| [Finding](#finding) | [Prime torsion profile](../../claims/Yin_C_G0147_v22.md#profile) | Bounded one-sided values for almost all conductors at the original cutoff and equality of all prime-to-order powers. |
