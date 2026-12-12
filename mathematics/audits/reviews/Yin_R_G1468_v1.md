---
author: Yin
---

# Stable trace residues and their correcting measures

<a id="finding"></a>
## Independent whole-proof finding

On 2026-12-12T05:28 UTC a reviewer acting for Yin inspected the fixed version 194 outside its development, using the written argument and its direct inputs without development dialogue, explanations or previous review findings.
The argument proves both formulas throughout the stated range and the Salem and Lehmer conclusions.

The trace-series integrality proof applies to every integral companion matrix here, including its integral inverse, since the coefficient contraction uses eigenvalues with multiplicity.
The Teichmüller lift belongs to the field of its individual root by simple Hensel lifting, so a nonzero principal-unit displacement has valuation at least \(1/d\).
Inertia fixes each cluster product, and Frobenius preserves the valuations of the cluster logarithms.
The two terms defining a nonzero \(D_\omega\) have valuations \(s\) and \(s-1\), where \(s=v(L_\omega)\).
The binomial bound reaches valuation one by step \(k\) and gains one at each subsequent step.
For \(j=e-1,e\) the logarithm and exponential are inverse, including at two, and the exponential tail has valuation at least \(2(1+j-k)-1\) for every integral \(n\).
At the lower endpoint \(e=b+2k+1\) the weaker bound is exactly \(e+b\).
Frobenius cancels the constant terms with multiplicity and reindexes the numerator's linear term by \(F^{-1}\), giving (1) after division.

The distinct reductions separate the squared linear factors over the residue ring, and evaluation at zero and one separates the constant and linear sequences at a single node.
Thus the value and derivative tests impose precision \(b-v(D_\omega)\) when this is positive.
The bilateral periodic integer sequence meets the hypotheses of the atomic reduction and integral recurrence lift.
At a node of order \(h\), positive levels contribute \(p\) times a unit except for the first dyadic level, which contributes \(2+h\epsilon\) times a unit.
At odd primes level zero leaves a unit coefficient of \(\epsilon\), so at least \(K_h\) positive levels are necessary even with level zero present.
At two the two low levels together contribute \(2\epsilon\) times a unit, while any proper subset has a unit coefficient.
These counts force a level at least \(K_h\) at every active order, and summing the cheapest allowed degrees gives (2), including the first-level dyadic tie.
The minimizing selection with top level \(K_h\) has the claimed period because every occupied orbit is full and distinct Fourier characters are independent.
The zero sequence admits the empty support with period one.

In a torsion subset-product, taking any one selected conjugate to the exterior Salem root forces its inverse into the transformed subset by absolute values.
Consequently exactly the inverse-stable clusters have zero logarithm, by the local logarithm kernel on principal units.
For a non-self-inverse cluster, \(b=v(L_\omega)\) gives a coefficient of valuation \(b-1\) at each exponent in the stable range, and separation gives a nonzero residue for some index at every such exponent.
Direct polynomial multiplication, division and evaluation gave \(P(1)=-1\), \(P(-1)=1\), the displayed dyadic factorization and zero remainders for \(X^{32}-X\) at both quintics.
Neither quintic has a linear factor, so both have degree-five roots of order 31.
Division of \(X^{62}-1\) by \(P\) modulo eight gave nonzero coefficients four precisely in degrees \(1,2,6,7,9\).
After division by four the two reductions are \(X^4+X^3+1\) and \(X^3+X\), proving valuation two at each root and logarithmic depth one after division by 62.
Thus \(k=4\), \(K_{31}=b\), and the numerical support and period follow for \(e\ge b+9\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Stable residues](../../claims/Yin_C_G0147_v194.md#stable) | All hypotheses, integer indices, threshold, both minima and joint attainment. |
| [Finding](#finding) | [Local logarithms](../../claims/Yin_C_G0147_v194.md#logarithm) | Inertia, Frobenius, individual ramification, exponential remainder and reindexing. |
| [Finding](#finding) | [Order tests](../../claims/Yin_C_G0147_v194.md#orders) | Node separation, dual numbers, cyclotomic valuations and all support and period cases. |
| [Finding](#finding) | [Salem and Lehmer conclusions](../../claims/Yin_C_G0147_v194.md#salem) | Torsion subset-products, all-precision quantifiers, dyadic factor and remainder computations and final counts. |
| [Finding](#finding) | [Integer traces](../../claims/Yin_C_G0147_v193.md#generating) | Applicability of coefficient contraction and the integral trace series to a unimodular matrix and its inverse. |
| [Finding](#finding) | [Periodic atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | One-sided arbitrary measures, full primitive orbits and bilateral integral lifting for every positive modulus. |
| [Finding](#finding) | [Lehmer polynomial](../../claims/Yin_C_G0147_v192.md#lehmer) | Identification of the polynomial for the independently recomputed dyadic example. |
