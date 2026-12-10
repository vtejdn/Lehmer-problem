---
author: Yin
---

# Review of separation between the inputs of small Salem outputs

On 10 December 2026 at 23:38 UTC a reviewing agent independently examined the four sections of the frozen candidate for G0147 v69 on behalf of Yin.
The reviewer had previously inspected the common-field analysis of G0914 v21 and had used the dyadic residue-block estimate in separate work.
The reviewer did not participate in developing v69 and received the fixed candidate and its cited inputs without an author's explanation of the proof.

<a id="finding"></a>
## Power relations, common fields and residual multiplicities

The separation estimate (1) holds for both choices of input at each output, with absolute constants, under the stated exclusion of equal powered outputs.
It removes the fixed-exponent branch on every specified bounded limiting subsequence with isomorphic input fields.
The degree, counting, residual resultant and joint discriminant bounds have the stated quantifiers and normalizations.

### The uniform two-output comparison

The monic representation theorem assigns at least one representation to each Salem number, and allows either exterior input in an SS pair.
One can fix a positive logarithmic cutoff strictly below the gap for the first three types, so every allowed representation there is type IV, with two distinct positive input radii.
The simple-exterior-factor calculation gives each complete input and the complete monic output as its true minimum times a monic cyclotomic product.
Each off-circle pair contributes two atoms at angle zero.
The fixed semicircle argument pairs on each open semicircle all but absolutely many roots, accounts for the endpoints with multiplicity and controls the centered count on every half-open arc.
The projected exterior pairs cancel, so these particular complete products witness the uniform bound \(C_0\) in the corrected distance.

To check its triangle inequality, combine corrections witnessing approximate upper bounds for \(A,B\) and \(B,D\) by multiplying the respective positive-side and negative-side corrections.
The two original \(B\) measures then cancel in the signed sum, and the centering is linear.
Taking arbitrarily close upper approximations suffices.
Under the \(m\)-fold power map the signed count of an arc is the sum over the \(m\) half-open preimage arcs; their lengths add to the target length.
Full powers retain both multiplicities and the cyclotomic nature of each correction.
Thus the centered discrepancy increases by at most \(m\).
When applied to these exterior minima their powered lists are again minima: all embedding fibers have equal size, while the positive largest powered value has a singleton fiber.

For two distinct powered Salem radii, the earlier Euler calculation uses only the two single positive exterior pairs and integral reciprocity of the two complete circle comparisons.
The lower energy bound is uniform as the smaller radius approaches the larger, using the positive difference at their common crossing scale.
The preceding result on centered arc discrepancy applies to these signed circle counts regardless of the degrees and sizes of the two cyclotomic corrections.
The anti-reciprocal case has constant coefficient \(-1\), and multiplying once by \(X-1\) makes that side monic reciprocal with constant one.
Its new atom changes a centered count by at most one, so the two possible extra atoms can be absorbed in \(c_0w^{-1/2}\) by decreasing \(w_0,c_0\).
The exterior projections cancel again.
Hence the lower bound (2) holds for the infimum over all original corrections.

If \(r^m=s^n\), the powered input minima agree even if the original representations coincide.
The triangle inequality bounds the distance between the two powered output minima by \(C_0(m+n)\).
For unequal powered outputs with \(w\le w_0\), (2) gives \((m+n)^2w\gg1\); above that cutoff one can use \((m+n)^2w\ge4w_0\).
Finally \(w\le u\max(m,n)\) gives the asserted cube-root bound without a size condition on either powered input.

### Removing the common-field alternative

Take the same output in both slots of (1) and choose its two different inputs, so \(r^b=R^a\) with \(a<b\) and \(\tau^b\ne\tau^a\).
The inequality gives \(c\le(a+b)^2b\mu\le4b^3\mu\).
If the two fields are isomorphic, the image of an input radius in the second real field must be either that radius or its real reciprocal.
Their images thus generate the very same subfield of \(\mathbb R\).
The degree estimate for sufficiently small outputs excludes the quadratic case.
The second real embedding acts by the same involution in both descriptions, placing both positive units in the same rank-one relative norm kernel.
Writing them as positive powers of its generator and absorbing the common divisor of the exponents produces coprime \(a<b\) and a Salem base \(\eta\) of the original field degree.
Now \(\log\eta=(\log R)/b\).
Voutier's strict bound on the logarithmic measure of the individual minimum is \(2/(\log(3d))^3\); for this Salem base that measure is \(\log\eta\).
These two inequalities give both exponents in (4), with no absolute bound on \(R\) unless one is separately specified.

On a fixed bounded limiting subsequence the two distinct Pisot limits satisfy \(R_*>r_*>1\), and the coefficient discrepancy \(N_i\) tends to infinity.
If their logarithms are independent there is no zero form; if dependent the form is zero for just one reduced pair of positive exponents.
The divergence of \(b_i\) excludes that pair eventually on the common-field indices.
The nonzero-form conclusion of v21 now applies at every sufficiently late such index, with constants allowed to depend on the selected limits.
For dependent limits the nonzero integer determinant of the two exponent pairs supplies the stronger \(b_i\gg_*r_*^{N_i}\).
This reasoning covers all limiting degrees, including the formerly unresolved fixed-exponent possibility; all statements are conditional on the specified subsequences occurring.

### Distinctness on a power orbit

At \(m=n=1\), sharing an input for distinct outputs would contradict (1) when \(4\epsilon<c\).
For arbitrary inputs, the two \(C_0\) bounds and (2) give the claimed distance with the subtraction of \(2C_0\).
The two inputs of a single representation are already distinct.
Since \(\tau>1\), its powers through \(\lfloor\epsilon/\mu\rfloor\) are different outputs, establishing the separate count without any choice-consistency hypothesis on their representations.
Restricting to \(u<a\mu<v\) changes the real interval count \((v-u)/\mu\) by \(O(1)\).
For \(a\le\mu^{-1/2}\), a subrange within the full list for small \(\mu\), the earlier degree estimate supplies \(\gg (a\mu)^{-1}\log(1/(a\mu))\) for each input.
Summing over those distinct objects gives the two logarithms reported in the total degree.

Each isomorphism class supplies just one real subfield, by the same real-conjugate argument.
Its positive norm-one generator \(\delta>1\) generates the whole field since it contains a generating input among its powers, and its nonreal conjugates have modulus one.
Thus in degree at least four it has logarithmic measure \(\log\delta\).
There are at most \(\log B/\log\delta\) possible powers in the required interval.
Voutier, \(d\le D\), and summation over at most \(t\) classes give exactly the factor \(t/2\) in (5).
For one class \(\lfloor\epsilon/\mu\rfloor\asymp\mu^{-1}\) yields the stated single-exponential lower bound with the outer factor \(1/3\).

### What the residue polynomial records

The minimum multiplicity is taken over all primitive residues at each odd order, including absent residues.
Removing it yields a nonnegative multiplicity function constant on Frobenius orbits and hence a polynomial over \(\mathbb F_2\).
Every cyclotomic reduction adds an equal number of layers at all primitive residues of exactly one odd order.
The full dyadic power merely permutes the residue roots by Frobenius, including their multiplicities.
These facts prove both invariances of \(E\).
Reduction of the monic complete output \(2(X-1)P-(X+1)Q\) picks out \((X+1)\bar Q\) and hence the larger input specifically.
Since all dyadic outputs have the same \(E\), every retained larger input contains the claimed common polynomial, with multiplicities.
An irreducible reduction of degree \(d_0<\varphi(m)\) misses a primitive residue of order \(m\), giving the whole reduction as \(E\) in that example.

For fixed distinct input minima, both powered minima remain irreducible with different positive exterior roots at a common exponent, so all the mixed resultants are nonzero.
At a shared residue, the translated Hensel factors give distances of valuation at least \(1/r\) and \(1/s\) from the same odd-order lift for the respective unit roots.
The ultrametric inequality therefore bounds the depth of every cross ratio below by \(t_0=1/\max(r,s)\).
If the current depth is \(t\ge t_0\), squaring gains at least \(\min(t,1)\ge t_0\), with the valuation normalized by \(v(2)=1\).
Since the roots are units, valuation of the powered root difference equals that of the powered ratio minus one.
Summing over the \(rs\) pairs gives \((h+1)\min(r,s)\), and \(\sum_\omega\min(r_\omega,s_\omega)=e\) proves (6).
The depths eventually exceed one on each such pair, at which point \(v(u+1)=1\) and every further step is exactly linear with slope one.
Distinct residues stay distinct under Frobenius and have zero depth at all steps.
This gives the eventual slope with the product multiplicities exactly as stated, at fixed inputs.
Finally the discriminant identity counts twice each of the \(\binom J2\) mixed valuations, and the individual discriminants are nonzero integers of nonnegative valuation.
This proves the displayed joint bound, including the possible trivial case \(\deg E=0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Input separation](../../claims/Yin_C_G0147_v69.md#separation) | Uniform transfer with arbitrary corrections, both powered regimes and the exponent cost. |
| [Finding](#finding) | [Common-field branch](../../claims/Yin_C_G0147_v69.md#fields) | Field identification, generator and fixed-pair removal for all limiting degrees. |
| [Finding](#finding) | [Counting distinct inputs](../../claims/Yin_C_G0147_v69.md#count) | Distinctness, interval count, total degrees, fields and Voutier constant. |
| [Finding](#finding) | [Common residual factor](../../claims/Yin_C_G0147_v69.md#residues) | Invariances, exact input side, multiplicity estimate, eventual slope and joint discriminant. |
| [Finding](#finding) | [Monic representations](../literature/MS12b/Yin_U002.md#ms12b-u002) | Representations of every Salem number and the type IV orientation. |
| [Finding](#finding) | [Type exclusion](../../claims/Yin_C_G0901_v575.md#statement) | Uniform small-output threshold and two distinct exterior radii. |
| [Finding](#finding) | [Semicircle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Full comparisons, endpoints and centering. |
| [Finding](#finding) | [Two-radius crossing](../../claims/Yin_C_G0901_v574.md#crossing) | Uniform lower energy for arbitrarily close positive exterior radii. |
| [Finding](#finding) | [Signed arc discrepancy](../../claims/Yin_C_G0901_v574.md#gaps) | Conversion to centered discrepancy for corrected full circle products. |
| [Finding](#finding) | [Input degree](../../claims/Yin_C_G0914_v4.md#degree) | Irreducible degree growth, quadratic exclusion and degree sum. |
| [Finding](#finding) | [Complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | Complete monic output, simple exterior roots and cyclotomic cofactors. |
| [Finding](#finding) | [Bounded limiting subsequence](../../claims/Yin_C_G0914_v17.md#radii) | Distinct limiting radii and stabilized coefficient prefixes. |
| [Finding](#finding) | [Same-field inputs and nonzero form](../../claims/Yin_C_G0914_v21.md#degree) | Power representation and branchwise double-exponential degree bound. |
| [Finding](#finding) | [Dependent limiting logarithms](../../claims/Yin_C_G0914_v21.md#ratio) | Unique reduced exponent pair and nonzero integer determinant estimate. |
| [Finding](#finding) | [Earlier alternative](../../claims/Yin_C_G0914_v21.md#alternatives) | Exact fixed-exponent branch removed by the present separation. |
| [Finding](#finding) | [Norm-one units](../../claims/Yin_C_G0901_v44.md#units) | Positive cyclic group and conjugates of its expanding generator. |
| [Finding](#finding) | [Height lower bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the logarithmic measure of each Salem base. |
| [Finding](#finding) | [Unramified residue blocks](../../claims/Yin_C_G0147_v62.md#local) | Odd lifts, translated multiplicity bound and valuation gain under squaring. |
