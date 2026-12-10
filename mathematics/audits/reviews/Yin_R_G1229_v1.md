---
author: Yin
---

# Review of the ordering of real traces at successive prime powers

At 2026-12-10T16:28 UTC the reviewer examined the three sections of registered G0917 physical version 10 and the two fixed interfaces used there.
The reviewer previously reviewed the reflected-coefficient estimates in physical version 8 and did not participate in the development of the ordering argument in version 10.
The review used the fixed mathematical text without its development discussion.

<a id="finding"></a>
## The matching bound and the number of same-label pairs

Both displayed bounds hold with the stated constants.
Under the two degree assumptions, each powered polynomial is the irreducible polynomial of its full conjugate list.
Centering a proper factorization of its trace polynomial would factor the powered polynomial, and the two lifts have distinct logarithmic measures \(n\mu\) and \(pn\mu\).
Thus both real trace lists are simple and have no common endpoint.
There are \(2g-\nu_0-\nu_1\) real entries, an even number because the nonreal roots occur in conjugate pairs.
Subtracting the number of different-label pairs from half this length gives exactly \(D-(\nu_0+\nu_1)/2\) same-label pairs.

The ratio \(S_1/S_0\) tends to one at negative infinity, and each real zero or pole changes its sign.
Its negative intervals therefore start at entries of odd index when the smallest entry has index one.
In a mixed pair one endpoint is a zero and the other a pole, so the ratio attains \(-(1-t)/t\) inside for every \(0<t<1\), in either ordering of the labels.
The distinct intervals give distinct selected pencil roots.
The logarithmic measure of \(z^2-xz+1\) for real \(x\) increases with \(|x|\) beyond two and vanishes up to two.
An intermediate root therefore costs at most the greater endpoint cost, and summing over disjoint endpoints gives the bound \((p+1)n\mu\).

Reciprocity puts every root of both trace polynomials in \(|x|\le A=2e^{pnb}\).
The selected intervals have total length at most \(2A\), and each of the remaining \(D\) source roots can be matched to one remaining target root with displacement at most \(2A\).
On \(|x|=2A\) every denominator factor has modulus at least \(A\), so the product of all matched factor ratios has modulus at most \(e^{2(1+D)}\).
The same bound holds for \((1-t)+tS_1/S_0\).
The reversed monic polynomial has constant one, and the mean of its logarithmic modulus on radius \(1/(2A)\) is \(\sum \log^+(|x|/(2A))\) for the original roots counted with multiplicity.
This mean vanishes for \(S_0\), so the uniform bound on the ratio gives the claimed excess for \(S_t\), including possible zeros on the circle.
For a complex trace root the larger modulus in the reciprocal quadratic pair is at most \(1+|x|\).
Since \(1+2A=1+4e^{pnb}\le5e^{pnb}\), the unselected roots cost at most \(D(\log 5+pnb)+2(1+D)\).
The parameter endpoints have zero arcsine mass, so the lower bound for the parameter average in version 9 yields (1) from this uniform interior estimate.

For dyadic \(n\), divisibility by \(2^{1+v_2(n)}=2n\) applies to the nonzero first difference even at \(n=1\).
The entire pooled radial budget is \(3n\mu\), and \(b\le\mu\).
Using \(D\ge0\) before dividing by \(2+\log 5+2C>0\) gives (2) also when its numerator is negative.
For the largest dyadic \(n\le 1/\mu\) one has \(1/(2\mu)<n\le1/\mu\), and the coefficient of \(n\) in (2) at \(C=1\) is strictly positive.
Thus the lower bound is of order \(1/\mu\) along the stated hypothetical sequence, and subtracting a bounded \((\nu_0+\nu_1)/2\) preserves that order.
For a Salem number the trace lists stay real, and the positive exterior conjugate has the unique largest modulus.
Every embedding over the field of a positive power must fix that conjugate, so every such power retains the original degree.

On a common monotonicity branch of \(u=S_0/(S_0-S_1)\) from version 9 the two level endpoints are consecutive real entries.
Between those endpoints \(0<u<1\) and \(S_1/S_0=1-1/u<0\).
The sign rule puts these entries in a single odd-even mixed pair, and distinct common branches produce distinct pairs.
The older lower bound \(g-2(g-r)-\nu_0-\nu_1\) for the branch count gives \(D\le2(g-r)+\nu_0+\nu_1\), including when that branch bound is nonpositive.
The linear lower bound requires a fixed upper bound for \(n\mu\) and growing dyadic \(n\) for its asymptotic consequence.
The statement about an upper bound \(D=o(n)\) is conditional, and existence of such a window for general degree records remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordering of the merged trace lists](../../claims/Yin_C_G0917_v10.md#ordering) | Simplicity, disjointness, parity, sign on odd-even pairs and lifted costs of the selected roots. |
| [Finding](#finding) | [Exterior contribution](../../claims/Yin_C_G0917_v10.md#exterior) | Matching displacement, modulus of the pencil ratio, Jensen excess and the constants in (1). |
| [Finding](#finding) | [Dyadic lower bound](../../claims/Yin_C_G0917_v10.md#dyadic) | Divisibility, radial budget, constants in (2), growing powers, Salem case and inclusion of the older common branches. |
| [Finding](#finding) | [Full-degree trace pencil](../../claims/Yin_C_G0917_v9.md#pencil) | Trace normalization, first discrepancy index and pooled budget, arcsine average lower bound and count of common monotonicity branches. |
| [Finding](#finding) | [Arithmetic power congruence](../../claims/Yin_C_G0911_v1.md#digits) | The coefficientwise modulus at dyadic indices for the full conjugate lists. |
