---
author: Yin
---

# Independent review of nonzero trace parameters and high degree denominators

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T17:46 UTC I completed the mathematical checks for Sheng Yin as an isolated agent outside proof development.
I examined the whole [sixth version](../../claims/Yin_C_G0985_v6.md#statement) with SHA-256 `1641B70579FED1BCF644A5EA7EDB45774DB30B8065E6CBC94C7D7DC24FF9DA7B`.
I reported my initial findings from this text before reading supporting arguments, assessments, earlier reviews or source records.
I find both assertions, the scalar variant and the application valid within their stated quantifiers.

### Density at fixed data

I checked the endpoint recursion in both directions, including a zero leading coefficient at the prescribed length.
Each inverse coefficient of a stable input has modulus strictly less than one, and the denominator stays nonzero locally.
Perturbing the parameters of \(B\) over the given real subfield keeps the image \(P\) attainable near the original \(A\) by the same nonsingular minor.
Here \(d\ge1\), the sign \(e\) and exceptional \(t\) are fixed, and the field contains \(t\) and the coefficients of \(P\).
When \(d=1\) the list for \(B=1\) is empty.

Since \(H\) and \(R_dH\) have disjoint roots, a kernel element is divisible by \(R_dH\).
The degree cutoff forces the quotient to have degree at most \(c-u\), and antisymmetry under \(R_c\) removes all degrees below \(u\).
The remaining coefficients pair off since \(c\) is odd, giving rank \(n-d-u+1-(c-2u+1)/2=(n+1)/2\).
The image at zero equals \(A(0)\).
On the indicated line the reversal at length \(j_0\) of the direction is \(H(z^s-1)\), so division by \(1-b^2\) gives the claimed limit with the opposite sign.
There are \(u-1\) intervening lengths above \(s+d\) after this division.
At length \(s+i\) the product has leading coefficient \(-h_i\), and the factor \(1-z^s\) changes sign upon reversal, giving the inverse step for \(H_i\).
The first such division uses \(1-t^2\ne0\) and the rest use the chosen ordinary coefficients.
The test stops at \(-1\) before a singular division.
Each numerator is therefore nonzero somewhere on the full affine space, even though a different line may be needed for each test.
The intervals for successive odd \(s\) leave no gap even at \(d=1\), and \(u=1\) also tests \(m\), including when \(c=3\).
The product of the finitely many numerators cannot vanish on an open stable neighborhood, where the inverse denominators are nonzero.
Density in affine coordinates over the field and continuity of reconstruction give the simultaneous conclusion.

### Arithmetic and the middle layers

Cyclic shifts give rationality in the conjugate case, and the full dihedral sum counts each group element.
If all the complementary sums vanished, division by the full product would give zero mean for the reciprocals and vanishing reflected triple correlations at distinct indices.
For each row indexed by \(j\ne0\), the two remaining terms are equal by translation and have sum zero.
Symmetry and the row sum at zero then settle all repeated indices.
For prime \(n\), the translated cyclotomic polynomial is monic with constant \(n\) and reduces to \(X^{n-1}\) modulo \(n\).
The degree of a primitive \(n\)-th root over either field stays \(n-1\) by coprimality with the field degree.
Thus no nonzero frequency vanishes, since equal reciprocals cannot have zero mean.
The Fourier identity then gives the character of the prime length argument, forcing a reciprocal to vanish at the unique fixed point of a reflection.
This contradiction uses neither coprimality of denominators nor a strict bound at the ordinary endpoint.

There are \(O(n^3)\) summands in (3), each at most \(16n^2\exp(3-\Delta)\) after squaring.
The positive integer in (3) therefore implies \(\Delta=o(n)\) for \(\log q_1=o(n)\), also after squaring the original multiplier.
The trace at one permits the global sign choice and forces any ordinary endpoint to become positive.
A positive proportion of negative ordinary entries would bound \(\lvert U\rvert\) by \(3^n(\Delta/h)^h=o(1)\).
With \(h=o(n)\), both products on every middle layer have at least \(\delta n/2\) small factors with sum at most \(\Delta\), giving uniform decay faster than every fixed exponential.

Expansion by negative indicators gives the displayed binomial average with sampling without replacement.
Each prime power contributes at most one unit to the factorial valuation difference, and the central binomial coefficients bound successive doublings of the least common multiple.
Hence the multiplier \(q_2\Lambda 2^r\) is at most exponential when \(\log q_2=O(n)\).
Differences of order \(r\) annihilate the lower degrees and the remaining differences are integral after scaling by \(q_2\Lambda\).
Uniform smallness forces exact vanishing on every consecutive block of \(r+1\) middle indices.
The recurrence extends the interpolant throughout that interval.

### Separated indices and the application

Formula (5) follows by replacing a sign set by its complement for the second product.
The ordinary ratios have at most one zero, so all elementary sums needed in the interior are positive for sufficiently large \(n\).
Counting positive ordinary entries in each product bounds \(e_j/e_{j-1}\) by \(\Delta/(j-h)\).
The next ratio for \(L_j\) is a weighted average of two adjacent ratios and is uniformly small even when \(\beta\) tends to zero or infinity.
For the specified \(\delta\), \(1-8\delta>\alpha\), so the central interval supplies \(r\) consecutive interpolation nodes.
The factorial denominators give the stated \(e^{2n}\) bound at both evaluation indices.
Both distances \(j_*-k\) and \(n-2k\) grow at least linearly there, so the ratios of the corresponding \(L\)'s absorb this bound and the factor \(2^n\).
Thus \(e_k/(\beta e_{k-1})\to1\) at both indices.
For the indicated derivative \(f\), \(f(0)=(j-1)!e_{j-1}>0\) and the derivative of \(f'/f\) at zero is a sum of nonpositive terms from the real roots counted with multiplicity.
Substituting the next two derivatives gives the claimed monotonicity, incompatible with \(k_2/k_1\to3/2\).
Failure of divergence for the second normalized logarithm would give a bounded subsequence, and failure of the uniform lower bound for fixed \(\alpha\) would give a sequence with both normalized logarithms tending to zero.

In the prime length test the prescribed \(t=-1-1/s\) satisfies \(1<\lvert t\rvert\le2\), and \(c\) is odd and at least three.
The crossing criterion persists because the target and the number \(d\) of disk roots are fixed.
The factorization at one precludes zero, and integrality supplies the absolute lower bound.
The positive logarithmic measures tend to zero by the endpoint estimate, so finiteness at bounded degree forces \(n\to\infty\).
Squarefree monomials justify the product of individual denominators.
For every fixed cutoff both complementary degrees eventually qualify, and summing over all subsets of a given degree contributes exactly \(2n\) copies of the symmetric sum.
Its additional logarithmic cost is \(o(n)\).
Grouping by word weight already gives integer coefficients for these witnesses, so the lower bound concerns the separate data.

### Inputs and limits

I checked the adopted endpoint and Fourier arguments at these uses, including the earlier independent findings after my initial report.
The reciprocal reduction preserves arbitrarily small positive logarithmic measure, and padding with disjoint simple roots of unity permits the required prime lengths.
I checked the recorded monic Eisenstein criterion, total measure convention and centered Jensen formula at their indicated uses.
The positive-variable Newton inequality in BBL09 also implies the ratio bound after omitting a possible zero variable.
This comparison supplies attribution for the coefficient inequality, which the proof derives directly.
I found no unresolved source or mathematical input for these deductions.
I did not re-audit the original publications, the other arithmetic tests or the full earlier constructions outside these uses.
This review leaves existence of the witnesses for all \(s\) and the unrestricted gap question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0985_v6.md#statement) | Both assertions with fixed data, odd circle count at least three, and both prime length denominator conclusions for each fixed cutoff. |
| [Finding](#finding) | [Avoiding zeros](../../claims/Yin_C_G0985_v6.md#avoid) | Perturbation, restricted rank, limiting inverse steps, simultaneous nonvanishing and field density. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0985_v6.md#concentration) | Scalar variant, Fourier nonvanishing, deficit, sign choice and ordinary endpoint. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_G0985_v6.md#layers) | Uniform smallness, binomial average, denominator and exact difference recurrence. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_G0985_v6.md#ratios) | Formula (5), uniform ratios, separated interpolation, derivative inequality and both denominator conclusions. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0985_v6.md#application) | Nonzero rational witnesses of odd prime length, degree divergence, both denominator bounds and grouping. |
| [Finding](#finding) | [Endpoint statement](../../claims/Yin_C_G0985_v5.md#statement) | Fixed target conditions (3), field, root count and measure bound. |
| [Finding](#finding) | [Endpoint split](../../claims/Yin_C_G0985_v5.md#split) | Ordered product, inverse recursion, stability, crossing criterion and value at one. |
| [Finding](#finding) | [Endpoint density](../../claims/Yin_C_G0985_v5.md#density) | Rank and continuous solution with the prescribed data fixed. |
| [Finding](#finding) | [Rational test](../../claims/Yin_C_G0985_v5.md#test) | Equivalence (5), both signs and optional prime lengths for every positive integer. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0985_v1.md#product) | Ordered trace, cyclic words and formula at one with the enlarged real parameter range. |
| [Finding](#finding) | [Field choices](../../claims/Yin_C_G0985_v1.md#reflection) | Rational or totally real cyclic data, Galois action and dihedral multiplicity. |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_G0985_v1.md#prime) | Complementary sets, all frequencies and the sign layer coefficient calculation only. |
| [Finding](#finding) | [Grouped coefficients](../../claims/Yin_C_G0985_v1.md#remaining) | Grouping by the number of ones versus separate orbit data. |
| [Finding](#finding) | [Least common multiple](../../claims/Yin_C_G0985_v3.md#degree) | Exponential upper bound by doubling only. |
| [Finding](#finding) | [Representation](../../claims/Yin_C_G0980_v2.md#rational) | Prescribed cost, coprime reversals, kernel description and rank. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0980_v2.md#minimum) | Summand bound for real monic reciprocal targets. |
| [Finding](#finding) | [Bound](../../claims/Yin_C_G0980_v2.md#bound) | Stable factors and logarithmic comparison in the endpoint estimate. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0980_v2.md#equality) | Circle zeros of the positive measure minimizer. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0980_v2.md#crossing) | Equality criterion for the prescribed disk count. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0980_v2.md#gap) | Reciprocal pairing before prime length padding. |
| [Finding](#finding) | [Local signs](../../claims/Yin_C_G0961_v1.md#crossings) | Local signed preimage count only. |
| [Finding](#finding) | [Endpoint review](Yin_R_G2714_v1.md#finding) | Earlier independent coverage of the fixed target and rational test. |
| [Finding](#finding) | [Prime review](Yin_R_G2706_v1.md#finding) | Earlier independent coverage of reflected correlations and nonzero frequencies. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic translated prime cyclotomic polynomial. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total root product and natural logarithm with circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and integrable boundary logarithms. |
| [Finding](#finding) | [BBL09](../literature/BBL09/Yin_U001.md#bbl09-u001) | Comparison with the positive-variable Newton specialization of Corollary 4.17 only. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_G0002_v1.md#contract) | Meaning and quantifiers of the unrestricted infimum in the rational equivalence only. |
