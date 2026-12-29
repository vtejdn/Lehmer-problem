---
author: Yin
---

# Independent review of the minimum measure in a reciprocal sum

<a id="finding"></a>
## The inverse problem and its arithmetic consequences

At 2026-12-29T14:50 UTC I completed an independent mathematical check for Sheng Yin of all eight sections of [the second version](../../claims/Yin_C_G0980_v2.md#minimum), from (1) through (12).
The reviewed file before assessment had SHA-256 `8A8E6364E3430BF61FF6CA4E74F6140E4B6FE52F85EFC938192E03002BEB3181`.
I was an isolated agent with no role in developing the proof.
I reported my initial findings from the fixed text before consulting source records, comparison texts or prior assessments.
I then checked the inputs below without relying on a prior review of this argument.
I found the statements proved in their stated ranges, including the equivalence for the full integer polynomial class.
The existence of the required integral outputs for every \(r\) remains open.

### Minimum and equality

Normalization at zero makes the circle and stable factors have measure one, leaving exactly the modulus of the leading coefficient of \(H\).
When \(k=0\), the strict interior bound for \((R_nA)/A\) excludes a disk root of \(P\), and reciprocity excludes exterior roots.
For \(k>0\), \(R_kH\) is zero-free on the closed disk, so the modulus bound for \(H/(R_kH)\) and \(|h|>1\) prove stability in (2).
The same bound for the reversed quotient of \(B\) proves the converse, since the resulting \(H\) has degree \(k\) and nonzero constant term.
Writing \(u=e^{i(t+s)}\) and \(v=e^{i(t-s)}\) on the circle, I get \(4(\lambda^2-1)\sin^2s\) for the difference in (3).
All normalized stable factors have zero mean log modulus, as do the two factors with \(e^{-\tau}\).
The logarithms at the finitely many circle zeros are integrable, so equality of the means requires \(u=v\) everywhere on the circle and hence as rational functions.

For \(\mu>0\), the coefficient \(g+g^{-1}=-2\sigma_0\cosh\mu\) gives the cross term in (4), and \(\deg B_0<d\) ensures \(\deg Q_0<N\).
In the equality case evaluation at one fixes \(\delta=1\).
The normalized reduced denominators then agree and the numerator degrees force \(k=n\).
Neither factor of \(S\) has a circle zero, so the circle factor retains all multiplicities.
The factor \(B-\sigma e^\tau R_kB\) supplies exactly the disk roots by (2), and normalization recovers \(G\), then \(B_0\) and \(Q_0\).
For \(\mu=0\), each \(1/(1-z/\xi)\) has real part greater than \(1/2\) in the disk, so their average \(Q/P\) cannot vanish there.
Differentiating reciprocity gives the claimed sum even with repeated roots.
The rational affine space has dense rational points, and the monic fixed-degree reversal gives continuity even when the summand loses degree.

### Crossings and prescribed measure

For a summand free of circle zeros the numerator of \(W\) has \(N-K\) disk roots, including the padding at zero.
The leading term of \(1+W\) is \(-ia_\xi t^j\), giving the sign and reciprocal coefficient in (5).
On the two sides of a contact the local phase has the same orientation for odd \(j\) and opposite orientations for even \(j\).
Counting a nearby regular value thus gives (6), with \(s_\xi\le j\) and equality precisely at a simple positive crossing.
This proves the comparison with \(N-2d\), including the empty circle set.
At each simple root the real ratio in (7) times \(|P'(\xi)|^2\) is the surviving term of (8).
Multiple roots preclude strictness, and compactness away from the root neighborhoods allows one rational \(L\).

On the ray the ratios are \(t/N>0\), and a simple circle root ensures that some coefficient grows without bound.
The elementary symmetric coefficient bound on the monic reversal therefore forces unbounded measure, while continuity supplies every strictly larger value without a monotonicity assumption.
At the minimum, uniqueness and the retained circle roots exclude (9).
The sign follows at one because a simple circle root there is impossible by reciprocity.
For fixed \(H\), coprimality forces kernel elements to be \((R_dH)U\), with the coefficients at positions \(1,\ldots,c-1\) of \(U\) paired antisymmetrically and both endpoints zero.
The kernel dimension is \(\lfloor(c-1)/2\rfloor\), including zero for \(c=1,2\), giving rank \(N-d-\lfloor(c-1)/2\rfloor=\lfloor N/2\rfloor+1\).
A nonsingular minor of this size permits rational approximation at fixed rational leading coefficient and target.
The strict root conditions persist by continuity on the circle and stability on the closed disk.
The excluded equation for \(B\) is proper even for \(d=2\) because \(h\ne1\), and \(d=1\) needs no exclusion.
For \(c\ge3\) the displayed kernel direction has nonzero top coefficient, allowing the last adjustment over either field.

### Arithmetic and binomial restrictions

An integral output satisfying (8) has exactly \(d\ge1\) disk roots, so its positive logarithmic measure is bounded by \(\operatorname{arcosh}(1+1/r)\), tending to zero.
Conversely the strict \(\log 2\) cutoff excludes nonunit content and forces unit leading and constant coefficients for the chosen positive-measure irreducible factor.
An anti-reciprocal irreducible factor would be linear of measure one.
Distinct reciprocal partners cannot share a circle root, and irreducibility in characteristic zero gives simplicity in the reciprocal case.
The added three roots are disjoint because their irreducible factors have measure one.
The strict half-cost cutoff covers the possible doubling and leaves (9) applicable for each integer \(r\ge1\).
Reduction modulo each prime preserves the nonzero product of the primitive cleared factors, so the denominator product is exact and the reduced denominator \(r\) of the leading coefficient of \(H\) divides it.

For the original binomial \(P(1)<0\) excludes the quartic example, and equality in (3) forces \(A=B=1\) and \(N=2k\), hence \(l=k\).
The finite test fixes signs of the real linear expressions even at higher contacts, giving zero contribution for even orders.
With the required degree and winding count all disk roots are already in the binomial, so the residual factor is stable.
Strict inequalities preserve rational density for rational data.
Splitting off zero multipliers before substitution or comparison of lower and upper bounds leaves finitely many polynomial sign conditions over the real algebraic numbers.

For \(k=l=1\), the positive root in the disk saturates the count, forcing a simple reciprocal pair and only simple circle roots otherwise.
Degree two gives \(\lambda=x\) directly.
For \(N>2\), the identity \(1/(1-z/\xi)+1/(1-\xi/z)=1\) pairs equal partial fraction weights under inversion, with a single weight at \(-1\) if present.
Multiplying by \(P\) before dividing by \(P/(1-2xz+z^2)\), which is nonzero throughout \(0<z<1\), validates (12) even at \(\alpha^{-1}\).
Its coefficients are positive, so positive weights exist precisely for \(\lambda>x\).
Two different \(y\) give different denominators, allowing variation of the leading coefficient while preserving positivity and (12).
For one orbit the forbidden quadratic has value \(1-x^2<0\) at \(x\), leaving exactly its larger root (10) above the threshold.
The missing point leaves the stated infimum unchanged.

### Source scope

I checked the recorded one-variable normalization in Den09, Section 1, and the centered formula in Hay59, Part I, Section 1.2, (1.2), using the source units below.
The functions \(S\), \(1-e^{-\tau}u\) and \(1-e^{-\tau}v\) in the logarithmic comparison extend analytically past the closed disk and take the value one at zero.
The centered formula covers boundary zeros, and the normalization keeps the leading coefficient without division by degree.
I found these source records sufficient for their uses and did not re-audit the original publications.
I checked the crossing and weight arguments directly in the new normalization.
The earlier Salem construction supplies a comparison at prescribed delays.
The first version's construction had no assessment when inspected.
Only its defining formula is needed for the comparison, since \(R_N((1-\lambda z^k)A)=(z^k-\lambda)z^l A^*\) for \(\deg A=N-k-l\), and the bound is proved here independently.
I did not review the other arithmetic claims in that version, the separate Salem estimates, draft history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0980_v2.md#minimum) | Real monic reciprocal targets of every positive degree, uniqueness at positive measure and rational infimum. |
| [Finding](#finding) | [Bound](../../claims/Yin_C_G0980_v2.md#bound) | Both root-count cases, stability transform, identity (3) and equality of logarithmic means. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0980_v2.md#equality) | Construction, uniqueness with multiplicities, zero logarithmic measure and density. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0980_v2.md#crossing) | Arbitrary contact orders, root count and strict positivity criterion (5)–(8). |
| [Finding](#finding) | [Rational realization](../../claims/Yin_C_G0980_v2.md#rational) | Every value above the minimum for \(m(P)>0\) with simple nonempty circle set, rational realization for rational data and exact degrees for at least three circle roots. |
| [Finding](#finding) | [Gap test](../../claims/Yin_C_G0980_v2.md#gap) | Both implications of the criterion quantified over all positive integers \(r\), the exact denominator product and divisibility by \(r\). |
| [Finding](#finding) | [Binomial](../../claims/Yin_C_G0980_v2.md#binomial) | Arbitrary positive delays, sign feasibility, equality, rational density and algebraic endpoints. |
| [Finding](#finding) | [Delay one](../../claims/Yin_C_G0980_v2.md#one) | Necessary root pattern, weights, exception and cost infimum, including degree two. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and root product with circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and integrable boundary logarithms. |
| [Finding](#finding) | [Original construction](../../claims/Yin_C_G0980_v1.md#construction) | Binomial reversal identity and cost convention only. |
| [Finding](#finding) | [Signed count](../../claims/Yin_C_G0961_v1.md#crossings) | Local odd and even winding contributions adapted to a real summand. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0961_v1.md#moments) | Inversion symmetry and simple-pole weights. |
| [Finding](#finding) | [Salem inverses](../../claims/Yin_C_G0961_v1.md#rational) | Comparison with rational constructions at every prescribed delay. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial class and meaning of infimum one. |
| [Finding](#finding) | [Integral seeds](../../strategies/Yin_S_G0042.md#mechanism) | Comparison of integrality requirements only. |
| [Finding](#finding) | [Stable factors](../../strategies/Yin_S_G0058.md#stable) | Origin of the inverse question. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named continuation only. |
