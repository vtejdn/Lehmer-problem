---
author: Yin
---
# Independent review of Frobenius growth in a positive measure interval

<a id="finding"></a>
## The window criterion and its simultaneous consequence

At 2026-12-10T08:30 UTC an independent reviewing agent examined the four mathematical sections of Yin C G0911 v1 and the fixed inputs used below.
The reviewer took no part in developing the proof.

For a nonzero integer polynomial, the multiplicative Mahler measure is the product of the absolute scalar content and the measures of the primitive irreducible factors, counted with multiplicity.
Every factor has measure at least one, and its leading coefficient and nonzero constant coefficient each have absolute value at most its measure.
After removing factors \(X\), a polynomial with \(0<m(F)<\log 2\) thus has a positive-measure irreducible unit factor.
At each step of the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), the norm remains a unit, its degree drops, and its positive logarithmic measure is divided by a positive integer.
The [nonreciprocal theorem](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) applies to the endpoint under the strict bound \(m(F)<\log\theta\).
This review uses Smyth's theorem at its recorded scope and does not re-audit its original proof.
Inversion permutes the endpoint's conjugates, hence also their \(a\)-th powers.
Degree preservation identifies those powers with the full list of distinct conjugates, gives \(m(\alpha^a)=a m(\alpha)\), and persists under further powers.

Write \(a=p^j b\) with \(p\nmid b\).
The [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) applies to the full root-power polynomial \(P_{[b]}\) over the integers, including at \(p=2\) and for repeated residues.
The first Frobenius congruence gives one digit and each of \(j\) further applications gives one more digit.
At each root of \(P_{[a]}\), evaluation of \(P_{[pa]}\) consequently gives an element of \(p^{j+1}\overline{\mathbb Z}\), where \(\overline{\mathbb Z}\) denotes the algebraic integers.
The resultant is the signed product of these \(d\) values, so its quotient by \(p^{(j+1)d}\) is both rational and integral.
A coincidence between a conjugate and a \(p\)-th power of a conjugate would give \(h(\beta)=p h(\beta)\) despite \(h(\beta)>0\).
The normalized logarithm is therefore at least \((j+1)\log p\).

For the chosen multiple of \(A\), one has \(0<a m(\alpha)-u\le A m(\alpha)<v-u\), including when the quotient in the floor is integral.
For each \(p\in S\), the actual valuation \(v_p(a)\ge j_p\) forces the normalized logarithm strictly above \(B_p\).
This contradicts the existential prime in (1) and proves (2), including when some \(j_p=0\).

The [finite-band transfer](../../claims/Yin_C_G0909_v1.md#transfer) sums the disk majorant over \(d^2\) ordered pairs.
After division by \(d\) its upper bound for the normalized logarithm has constant \(d\log(2)/N\) and signed term \(-T_{p,N}\).
The bound \(N\ge c_p d\) makes the constant at most \(\log(2)/c_p\), giving the stated \(B_p\) whenever the signed sum satisfies its lower bound.

Under failure of the unrestricted gap, the preceding reduction supplies reciprocal, degree-preserving unit generators of arbitrarily small positive measure.
For each \(D\), the generators of degree at most \(D\) have minimal polynomial coefficients bounded by \(2^D M(\alpha_i)\), so finitely many such polynomials occur and their positive measures cannot approach zero.
Thus \(d_i\to\infty\), and powering preserves these degrees.
The same rounding estimate gives \(0<m(\beta_i)-t<1/i\).
Each fixed prime \(p\) divides \(A_i\) to order \(i\) once \(i\ge p\).
The resulting lower bound \((i+1)\log p\) and the transfer give \(T_{p,N}\le(p+1)(t+1/i)+\log(2)/c_p-(i+1)\log p\), uniformly over \(N\ge\max\{2,c_pd_i\}\).
Consequently a single sequence has both asserted divergences for each fixed prime and every subsequent admissible bandwidth choice.
The four arguments establish the conditional criterion and the consequences of gap failure without assuming that the interval boundedness hypothesis holds.
I found no logical gap or circular dependence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Window and divergence](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Window and divergence](#finding) | [Conditional interval criterion](../../claims/Yin_C_G0911_v1.md#window) | Fixed intervals, existential prime, degree-preserving reciprocal units and the unrestricted polynomial conclusion. |
| [Window and divergence](#finding) | [Coefficient digits and descent](../../claims/Yin_C_G0911_v1.md#digits) | All exponent valuations, integral resultant, nonvanishing, primitive factor reduction, norm descent, reciprocity and strict window placement. |
| [Window and divergence](#finding) | [Finite signed correlation](../../claims/Yin_C_G0911_v1.md#finite-test) | Majorant normalization and sufficient bounds for each permitted bandwidth. |
| [Window and divergence](#finding) | [Simultaneous limits](../../claims/Yin_C_G0911_v1.md#simultaneous) | Construction at every positive target, degree growth and both limits along a single sequence for each fixed prime. |
