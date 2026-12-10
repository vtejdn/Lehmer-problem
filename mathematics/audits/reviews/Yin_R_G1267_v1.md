---
author: Yin
---

# Review of cyclotomic removal and simultaneous power tests

At 2026-12-10T19:04 UTC the reviewer completed an independent check of all three sections prepared for G0147 physical version 15, including the final parameter, positive-measure and multiplicity qualifications.
The reviewer previously reviewed the parent-polynomial estimates in version 11 and did not develop the present transfers or receive their derivation before reading the candidate.
The review concerns the deductions from those estimates and the stated cyclotomic, support and sublevel interfaces.

<a id="finding"></a>
## A common conductor set for all cyclotomic divisors and powers

The transfer works for every monic cyclotomic divisor of one fixed moving parent, with the same exceptional conductors for all those choices.
The factor-degree argument bounds the indices by \(2d^2\), since \(\varphi(p^j)^2/p^j\ge1\) except at \(p^j=2\), where the factor is \(1/2\).
At cutoff \(2d^2\) the parent degree meets the polynomial-degree hypothesis with exponent one.
Applying the small-value count to actual zeros with an arbitrarily small fixed exception exponent gives \(O_{B,\xi}(d^\xi)\) different cyclotomic indices for every \(\xi>0\).
The equations for the first \(s\) Euler derivatives at a nonzero root of multiplicity at least \(s\) have coefficient matrix \((e_i^j)_{0\le j<s}\) on the nonzero unknowns \(a_i x^{e_i}\).
Distinct exponents make it invertible, giving the multiplicity bound \(s-1\).

At a conductor which does not divide any cyclotomic index, all omitted nontrivial resultants must come from indices \(r<m\) with \(m=rp^j\).
The absolute resultant includes the linear-factor cases and equals \(p^{\varphi(r)}\).
Here \(\varphi(r)/\varphi(rp^j)\) equals either \(p^{-j}\) or \(p^{-j}/(1-1/p)\), so the estimate \(2p^{-j}\) is uniform even for \(r=1\).
The divisors of all indices occupy \(M^{o(1)}\) orders for fixed \(A,B\), and the products with small prime powers occupy at most \(M^{b+o(1)}\).
For each remaining \(m\) at most \(s-1\) copies of each possible index contribute, giving a total \(O(M^{-b/2})\) independently of the removed product.
The parent comparison then gives (1), because Mahler measure is additive and the removed factors have measure zero.
The absence of a length bound on the cofactor is real, as \(P=X^n-1\) and \(C=X-1\) give a cofactor of length \(n\) with \(B=2\).

At an exceptional order with nonzero cofactor value all \(k\) copies of that order in \(P\) lie in \(C\).
The \(k\)-th Taylor coefficient at a primitive root \(x\) has modulus at most \(B d^k\) by bounding every binomial coefficient.
Its exact factorization is \(\Phi'_m(x)^k C_0(x)Q(x)\).
Each of the first two factors has nonzero integral norm, so its absolute norm is at least one, and the asserted logarithmic upper bound follows after taking products over primitive roots.
This also handles \(k=0\), while a zero cofactor resultant is covered by the given convention.

The roots of \(\Phi_m(X^a)\) are simple and have precisely the orders \(r\) with \(r/(r,a)=m\).
Their total count is \(a\varphi(m)\), giving the weights \(\varphi(r)/(a\varphi(m))\) for the convex combination at a nonvanishing order, also for nonmonic \(Q\) by multiplicativity of the resultant in the second entry.
For \(a\le M^K\) every such \(r\) is a multiple of \(m\) and is at most \(M^{1+K}\).
At that enlarged cutoff the claimed parent-degree assumption still holds.
Using exception exponent below \(\epsilon/(3(1+K))\) and deleting all divisors of exceptional \(r\) costs \(O(M^\epsilon)\) original conductors, with no union over individual powers or divisors \(C\).
The implicit bounds and saving in this assertion may depend on the fixed \(K\).
For monic \(Q\) the product over powered roots preserves all original multiplicities, including coincident powers and zero roots.

Write \(r=p^j t\) with \((p,t)=1\).
When \(j\ge2\), the cyclotomic relative degree is \(p\), and grouping a putative zero by exponents modulo \(p\) gives a linear relation on \(1,\zeta,\ldots,\zeta^{p-1}\) over \(\mathbb Q(\zeta^p)\).
With no collision, each occupied coefficient is nonzero, which contradicts their linear independence.
When \(j=1\), the degree of a primitive \(p\)-th root over \(\mathbb Q(\zeta_t)\) is \(p-1\) by the totient degree formula.
The grouped polynomial must then be zero or a scalar multiple of \(\Phi_p\).
No collision makes it nonzero and \(s<p\) leaves a coefficient absent, excluding either possibility.
Accordingly every prime \(p>B\) dividing a cyclotomic index divides the product \(D\) of pair differences.

If \(p\mid m\) and \(p>B\), \(p\nmid D\), no cyclotomic index has a \(p\)-part.
There is no contributing index greater than or equal to \(m\), and an index less than \(m\) can contribute only at \(r=m/p^{v_p(m)}\).
This gives (2), including \(m=p^j\), with all possible removed copies counted.
Since \(\log(2D)=O_B(\log(2d))\), large prime divisors of \(D\) above \(\log d\) cost \(O_B(1/\log\log d)\) of all conductors.
This exclusion is charged to the bounded parent values, avoiding any need for bounded cofactor values on the discarded set.
On the surviving rough conductors (2) costs \(O_B(\log(2M)/\log d)=o(1)\) in the specified finite-\(u\) regime.
The normalization is \(M^{-1}\varphi(m)/m\), and the remaining cofactor terms are nonnegative, giving the stated lower side.
On the prime interval the extra excluded primes number \(O_B(\log(2d)/\log M)=o(M/\log M)\) under the displayed growth condition, and the uniform discrepancy from (2) is \(O_B(\log(2M)/M)\).
The version 11 prime estimate proves the result for the cofactor measured at the scale of its chosen parent.

The nonunit consequence requires positive measure.
For large prime \(n\), the parent \(X^n-1\) and cofactor \(\Phi_n\) have absolute resultant one at every prime \(p<n\), so the hypothesis cannot be deleted on the parent logarithmic window.
Dobrowolski's first theorem applies to the full integer parent when \(s>1\) and \(m(P)>0\), giving a common positive lower bound after taking logarithms.
For \(s=1\) positive measure is directly at least \(\log2\).
Together with the prime number theorem this supplies a good prime with positive logarithmic resultant.
For the final change of hypotheses apply Turán–Nazarov to the normalized polynomial of circle supremum one, and integrate \(C_s v^{1/(s-1)}\) against \(dv/v\).
The loss is finite and depends only on \(s\), hence \(\sum|a_i|\le s\|P\|_\infty\le s\exp(m(P)+C'_s)\).
The claims impose no extra assumption on the multiplicities chosen for removal beyond divisibility by the parent, which already forces the bound \(s-1\).
The review does not supply any analogous transfer across an additional positive-measure factor or a cutoff measured solely by the cofactor degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cyclotomic removal](../../claims/Yin_C_G0147_v15.md#removal) | Simultaneous removal, counts and multiplicities, normalized errors and the Taylor bound at exceptional orders. |
| [Finding](#finding) | [Powered conductors](../../claims/Yin_C_G0147_v15.md#powers) | Exact order factorization, normalization, common exceptions, original multiplicities and fixed power parameter. |
| [Finding](#finding) | [Primes and cofactor](../../claims/Yin_C_G0147_v15.md#small-primes) | Collision lemma, unique possible index, rough and prime transfers, positive-measure consequence and bounded-support replacement. |
| [Finding](#finding) | [Moving parent estimate](../../claims/Yin_C_G0147_v11.md#orders) | Original polynomial, degree range, nonvanishing and uniform power saving. |
| [Finding](#finding) | [Small-value exceptions](../../claims/Yin_C_G0147_v11.md#small) | Count of exact cyclotomic zeros at the enlarged cutoff \(2d^2\). |
| [Finding](#finding) | [Rough-conductor share](../../claims/Yin_C_G0147_v11.md#rough) | Original positive weighted share on orders carrying a prime above \(\log d\). |
| [Finding](#finding) | [Prime estimate](../../claims/Yin_C_G0147_v11.md#primes) | Almost every prime in the specified dyadic window for the moving parent. |
| [Finding](#finding) | [Cyclotomic resultant](../literature/Lou97/Yin_U001.md#lou97-u001) | Both directions and their exceptional prime-power ratios, including the order-one factor. |
| [Finding](#finding) | [Support bound](../literature/Dob06/Yin_U001.md#dob06-u001) | Theorem 1 for the full integer parent with positive logarithmic measure and more than one term. |
| [Finding](#finding) | [Measurable-set inequality](../literature/BS13/Yin_U001.md#bs13-u001) | Uniform coefficient length from bounded support and bounded original logarithmic measure. |
