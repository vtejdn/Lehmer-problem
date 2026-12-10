---
author: Yin
---

# Review of the real trace pencil and the prime-power discrepancy progression

On 2026-12-10T16:13 UTC a reviewer outside the development of G0917 physical version 9 independently inspected its three fixed sections and the directly applied interfaces below.
The reviewer had previously inspected related first-coefficient and power-fiber results.
No exploration notes, development dialogue, author explanations or previous findings for the present proof were consulted.

<a id="finding"></a>
## The branch count and the prime-power first index give the stated bounds

The pencil estimate, its bounded-width gap and the prime-power progression follow for their respective classes of inputs.
Degree preservation is used to count the distinct endpoint branches in the pencil.
The progression itself uses the full lists and admits arbitrary collisions.

Under the degree hypotheses the two complete power polynomials are irreducible and reciprocal of the same even degree with constant and leading coefficients one.
Each centered trace polynomial is monic integral and irreducible, since lifting a nontrivial monic factorization would factor the power polynomial.
Distinct lifted measures imply that the two trace polynomials are distinct and therefore coprime, and characteristic zero gives simplicity.
A trace difference of degree \(h\) in a centered polynomial of degree \(2g\) first contributes at exponent \(g-h\) with its own leading coefficient.
This yields \(h=g-r\ge0\), including a constant difference.

For a fixed \(z\) on the unit circle the polynomial in \(w\) after multiplication by \(w\) has degree at most two, with values at \(w=1,-1\) of absolute values \(|B|,|A|\).
It is nonzero because the endpoint polynomials have no common zero.
The linear-factor supremum bound gives the lower arcsine mean with a loss of at most \(\log4\), even if the degree drops; convexity of the scalar combination gives the indicated upper bound pointwise.
The positive part of the logarithm is uniformly bounded, and the continuous maximum of the two endpoint moduli is bounded away from zero.
Hence the negative part is integrable on the product space and the two integrations may be interchanged.
Applying the contracted coefficient estimate to the original pair gives the left side of (2), with the \(r\) largest entries taken from the pooled lists of positive logarithmic radii.

For \(f=S_0/(S_0-S_1)\) the denominator has degree \(h\) and the nonzero derivative numerator has degree at most \(g+h-1\), since \(f\) is nonconstant.
Deleting the real poles and critical points leaves at most \(g+2h\) intervals.
A root of \(S_0\) lies in the interior of one such interval at level zero with nonzero slope; the same holds for \(S_1\) at level one, by the ordinary quotient rule and coprimality.
Strict monotonicity gives at most one root from either endpoint per interval.
Inclusion-exclusion therefore gives at least \(g-2h-\nu_0-\nu_1\) common intervals, each with a simple intermediate root at level \(t\).
Because the real trace cost \(\operatorname{arcosh}(|x|/2)\), extended by zero on \([-2,2]\), is bounded on a segment by the larger endpoint cost, summing uses each endpoint root at most once.
The number left over, with multiplicity, is at most \(2h+\nu_0+\nu_1\), also when the lower count is nonpositive.

At infinity both lifted polynomials are monic and all their roots have modulus at most \(e^{pnb}\).
Reciprocity transfers coefficient agreement to their leading coefficients, so Newton's identities give equality of the root sums through index \(r-1\).
On \(|z|\ge e^{pnb+\delta}\) the resulting analytic logarithm of their ratio is bounded by \(2d e^{-r\delta}/(r(1-e^{-\delta}))\).
Here \(e^{-r\delta}=1/(8d)\) and \(r(1-e^{-\delta})\ge1-e^{-r\delta}\), giving a strict bound below one.
The ratio cannot then be negative real, as it must be at a zero for an interior convex parameter.
Each remaining quadratic costs at most \(pnb+\delta\), since its two lifted roots have product one, including at a repeated or nonreal trace root.
This proves (1).

For \(p=2,n=4\) the modulus from powering is eight, the pooled total is \(12\mu\), and \(b\le\mu\).
The numerical margin at \(\mu=0\) is \(7/4-\log4>0\).
The width condition implies \(r\ge(d-H)/2\), so a fixed positive effective margin survives uniformly in the large degrees.
The remaining coefficient vectors lie in a finite computable box by the monic factor bound, and positive measures there can be separated from zero by checking the cyclotomic cases and approximating the remaining algebraic root moduli.
For dyadic \(n\) at \(p=2\), \(|c|\ge2n\) and \(E_r\le3n\mu\le3C\); subtracting the bounded terms in (1) gives the claimed estimate for large \(n\).
The substitution \(b\le C'/d\) gives its degree form.
For a Salem seed the difference of compact traces at a common index \(j<r\) has magnitude at most \(2(d-2)\), bounding the exterior difference \(2\cosh(2nj\mu)-2\cosh(nj\mu)\).
For \(nj\mu\ge1\) this grows at least as an absolute positive multiple of \(e^{2nj\mu}\); the case \(nj\mu<1\) also satisfies the asserted logarithmic bound, and \(r=1\) is immediate.

For the progression, \(-zF_n'/F_n=\sum_{m\ge1}t_{nm}z^m\) identifies \(t_{nm}=\sum_{d\mid m} d a_d^{(n)}\), with the Euler exponents of \(F_n\) itself, not those of its inverse.
Möbius inversion at \(nk\), for \(n=p^a\) and \(p\mid k\), permits only divisors \(u\) with \(v_p(u)\ge a\).
The substitution \(u=nd\) then gives \(a_k^{(n)}=n a_{nk}\).
The divisors of \(pm\) absent from \(m\) are precisely \(pd\) with \(d\mid m\) and \(v_p(d)=v_p(m)\).
Subtracting the two power sums gives exactly the displayed divisor sum.
At the least \(m\) with \(a_{pnm}\ne0\) it gives \(pnm\,a_{pnm}\), and all earlier trace differences vanish.
Such an \(m\) exists by the different positive measures of the complete power lists.
Newton's identity at the first unequal coefficient includes a minus sign and division by \(m\), yielding \(c_n=-pn\,a_{pnr_n}\).
In the nested sets of multiples of \(p^{j+1}n\), the same first absolute index survives exactly through \(j=v_p(r_n)\) and the next one must be larger.
While it survives, \(Nr_N=nr_n\) and \(c_N=p^jc_n\), as claimed.
The integral size \(|c_N|\ge pN\) and the pooled radius bound \(E_{r_N}\le pNr_Nb\le pC\) meet the hypotheses of the individual boundary estimate with the trivial correction.
The positive-log to coefficient-norm inequality gives the linear lower bound for large \(N\), and the two unit endpoints give it for bounded \(N\) after decreasing the constant.
This last inference does not impose a ceiling on \(N\mu\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real pencil](../../claims/Yin_C_G0917_v9.md#pencil) | Affine arcsine average, interlacing levels on monotonicity intervals, complex roots and constants in (1). |
| [Finding](#finding) | [Bounded middle width](../../claims/Yin_C_G0917_v9.md#gap) | Effective finite-degree reduction, growing dyadic consequence and the Salem trace estimate. |
| [Finding](#finding) | [Prime-power progression](../../claims/Yin_C_G0917_v9.md#stair) | Exact signed Euler entry, nested divisibilities, first change of absolute index and the individual norm estimate. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Prime-power divisibility of the first coefficient for full lists. |
| [Finding](#finding) | [Radial contraction](../../claims/Yin_C_G0917_v8.md#radial) | Pooled radii and the endpoint maximum-log integral. |
| [Finding](#finding) | [Individual boundary estimate](../../claims/Yin_C_G0917_v8.md#orbit) | Positive logarithmic integral at each propagated index with \(K=1\). |
| [Finding](#finding) | [Integer Euler expansion](../../claims/Yin_C_G0904_v176.md#integrality) | Successive integral factor assignment and formal logarithmic differentiation. |
| [Finding](#finding) | [Constant-one convention](../../claims/Yin_C_G0923_v1.md#completion) | Reversal on the full list for arbitrary monic integer units and distinction from inverse-series exponents. |
