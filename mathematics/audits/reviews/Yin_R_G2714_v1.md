---
author: Yin
---

# Independent review of the cyclic trace with one ordinary endpoint

<a id="finding"></a>
## Proof and scope

At 2026-12-29T17:33 UTC I completed the mathematical checks for Sheng Yin as an isolated agent who had no part in developing the proof.
I first read the fixed [endpoint argument](../../claims/Yin_C_G0985_v5.md#statement) through (5) and the denominator conclusions, and reported my initial findings before consulting the supporting proofs, assessments and source records.
The inspected file had SHA-256 `3C3C253E5D965D6AA5196CB780FBE35B7AB98F52E29DA64FE865ED2BACB44822`.
I find the full argument valid at the stated quantifiers.

For either endpoint sign, the reverse step of (4) cancels the top coefficient and restores the constant term because reversal uses the prescribed length even after a degree drop.
The bound on the reversed quotient works in both directions, and \(1-b^2>0\) makes the inverse continuous.
Both directions use only field operations, so the two coefficient lists together generate the same field over \(\mathbb Q(t)\) as the parameters.
The column uses the left indices in descending order and the row uses the right indices in ascending order.
The empty sides at \(d=1\) or \(d=n-1\) give the constant polynomial one, including both sides at \(n=2\).
Multiplication by \(L(t,z)\) gives \(AB+etA R_dB\) and its length \(n\) reversal, with \(\deg Q\le n-1\) and \(Q(0)=1\).
The strict bound on \(R_dB/B\) relative to \(|t|\) makes \(R_dH\) stable, so \(Q\) has exactly \(d\) interior roots and \(M(Q)=|et|\).

I checked the squared modulus identity in the summand bound and its logarithmic comparison, including boundary zeros.
Equality at positive \(m(P)\) forces the two circle maps there to agree, leaving all circle zeros of \(P\) in the minimizing summand.
Here \(Q\) has none, and \(m(P)=0\) gives strictness directly.
For \(W=R_nQ/Q\), a simple preimage of \(-1\) has angular derivative \(-\xi P'(\xi)/Q(\xi)\), the reciprocal of the expression in (2).
The winding number \(n-2d\) sums the local signs, with even contacts contributing zero.
If \(P\) has \(D\) interior roots, the sum is at most the total circle multiplicity \(n-2D\), with equality exactly for simple positive crossings.
An empty circle set forces \(n=2d\), so the vacuous test also gives equality.

In the converse, \(d\ge1\) implies positive logarithmic measure by reciprocity.
The nonempty simple circle set makes the ray in the prescribed measure proof nonconstant and gives a positive crossing at every circle root along its open part.
Its continuous unbounded measure reaches the prescribed \(|t|\), and positivity of \(A(1)B(1)\) fixes \(-\sigma|t|=et\) under (3).
For \(c=n-2d\ge1\), coprimality gives kernel elements \((R_dH)U\) with \(\deg U<c\) and \(R_cU=-U\).
Their dimension \(\lfloor(c-1)/2\rfloor\) gives rank \(\lfloor n/2\rfloor+1\), also for \(c=1,2\).
Near each solution, a full rank minor stays nonzero as the intermediate coefficients of \(H\) vary.
Solving with this minor after approximating those coefficients and the free coordinates of \(A\) works over any specified real subfield containing the data.
The inverse for \(B\) cancels its degree \(d\) term, and stability persists by compactness of the closed disk.
The field assertion for the earlier strict parameter range allows a possibly trivial extension.

Assuming the unrestricted infimum is one, for each positive integer \(s\) one can select an irreducible factor with positive logarithmic measure below both \(\log 2\) and \(\tfrac12\operatorname{arcosh}(1+1/s)\).
Its leading and constant coefficients have modulus one, and it has no root of unity by irreducibility and positive measure.
Reciprocal pairing when needed at most doubles the measure on the logarithmic scale and introduces no shared root.
Padding to any odd prime at least three above the resulting degree adds only disjoint simple circle roots, leaving \(d\) unchanged.
Conversely (2) gives exactly the prescribed \(d\ge1\) interior roots under (5), and the upper bound tends to zero as \(s\) grows.
The two disjoint parameter sets give multiaffinity, and clearing \(A,H\) separately gives primitive integral factors whose product remains nonzero modulo every prime.
Thus the denominator of \(et\) divides even the least denominator of \(Q\).

I found no unresolved input in these uses.
I checked the recorded measure and Jensen conventions without reauditing the original publications.
The earlier strict inversion and prime obstruction enter only for comparison, and I did not review their full proofs.
This review establishes the equivalence only and leaves existence in (5) and Task completion open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Endpoint](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Endpoint](#finding) | [Statement](../../claims/Yin_C_G0985_v5.md#statement) | All lengths and positions, both signs, ordered lists, field equality, (1)–(3), strictness and density. |
| [Endpoint](#finding) | [Split](../../claims/Yin_C_G0985_v5.md#split) | Both directions of (4), trace, measure, multiplicities and sign necessity. |
| [Endpoint](#finding) | [Density](../../claims/Yin_C_G0985_v5.md#density) | Existence and approximation at every solution with the data fixed over a real subfield. |
| [Endpoint](#finding) | [Test](../../claims/Yin_C_G0985_v5.md#test) | Both implications for every positive integer, optional odd prime length and both denominator assertions. |
| [Endpoint](#finding) | [Product](../../claims/Yin_C_G0985_v1.md#product) | Ordered trace convention only. |
| [Endpoint](#finding) | [Congruences](../../claims/Yin_C_G0985_v1.md#reflection) | Comparison with coprimality and integrality of individual dihedral sums. |
| [Endpoint](#finding) | [Prime obstruction](../../claims/Yin_C_G0985_v1.md#prime) | Additional hypotheses absent from (5). |
| [Endpoint](#finding) | [Grouped sums](../../claims/Yin_C_G0985_v1.md#remaining) | Distinction between integral trace and separate orbit conditions. |
| [Endpoint](#finding) | [Strict inversion](../../claims/Yin_C_G0985_v4.md#statement) | Comparison with the parameter range and extension bound. |
| [Endpoint](#finding) | [Field](../../claims/Yin_C_G0985_v4.md#field) | Meaning of the possible extension and base field criterion. |
| [Endpoint](#finding) | [Minimum](../../claims/Yin_C_G0980_v2.md#minimum) | Real monic reciprocal targets and shorter real summands. |
| [Endpoint](#finding) | [Measure bound](../../claims/Yin_C_G0980_v2.md#bound) | Stable factors, boundary identity and logarithmic comparison. |
| [Endpoint](#finding) | [Equality](../../claims/Yin_C_G0980_v2.md#equality) | Positive measure minimizer and its circle zeros with multiplicity. |
| [Endpoint](#finding) | [Crossing](../../claims/Yin_C_G0980_v2.md#crossing) | Signed count and equality criterion (5)–(7) for arbitrary contacts. |
| [Endpoint](#finding) | [Representation](../../claims/Yin_C_G0980_v2.md#rational) | Ray, sign and rank for any prescribed value above the minimum with simple nonempty circle set. |
| [Endpoint](#finding) | [Reduction](../../claims/Yin_C_G0980_v2.md#gap) | Small positive measure, reciprocal pairing and primitive denominator product. |
| [Endpoint](#finding) | [Local signs](../../claims/Yin_C_G0961_v1.md#crossings) | Local odd and even contact counts only. |
| [Endpoint](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total root product and natural logarithm including circle zeros. |
| [Endpoint](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability in the summand bound. |
| [Endpoint](#finding) | [Contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted infimum and its quantifiers in the equivalence. |
