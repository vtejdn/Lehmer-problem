---
author: Yin
---

# Independent review of cyclotomic multiplicity and residual measure on folded paths

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T23:12 UTC I completed the independent mathematical check for Sheng Yin of [C989 v7](../../claims/Yin_C_G0989_v7.md#statement), working copy SHA-256 `662946B4387CEDFCDFFBDC6E6DDB41F4638B2EF83D7677E8F8A97DB6044F7A97`.
I was an isolated agent with no role in developing the proof.
I first checked the assigned text and the relevant mathematical passages of C989 v1, v2 and v5, and reported my initial findings before reading assessments, prior conclusions or strategy material.
I then checked the input decisions, the estimates underlying v5, the source records and the context of the question.
I found no mathematical gap in (1)–(3) or their stated consequences.
This covers the whole intermediate argument, including all sign choices and the two different scopes of uniformity.
The links to the strategy and Tasks give context only.
This review makes no decision on the full Lehmer problem.

### The folds and the complementary factor

Each maximal run of zeros in the complete binary word uses one adjacent one on either side, leaving pairs of ones for the blocks of length two.
Thus v7 correctly distinguishes the word from the list of lengths of its runs of ones.
The seed can be a single block of length two, and reversal preserves every block and join convention.
The two columns of the transfer product follow from the continuant recurrence with the first incoming sign fixed to one.
Reversing the path interchanges the deleted endpoint minors, giving \(S M_U^{\mathsf T} S\).
The alternating term in \(S M_{C_a}\) picks up \(\det M_U=b(U)\), so \(a=\epsilon b(U)\) leaves coefficient \(\epsilon\) before the final left multiplication by \(S\).
In particular the lower left entry in (4) is \(-RT-\epsilon\).
The right extension therefore gives \(tR^2+RT+\epsilon=F_U R+\epsilon\), while the two extensions give \((tR+T)^2\).
The two final folds each have \(2Nf-2\) vertices, giving \(4Nf-1\) after inserting \(B\).

For \(x=R^2,\ y=RT+1\), the middle product has coefficients \(t^3-t,\ 2(t^2+t-1),\ t+2\) on \(x^2,xy,y^2\).
Multiplying the two displayed linear factors recovers these coefficients, and substitution gives \(H_k,I_k\) of degrees \(2Nf-1,2Nf\) with leading coefficients \(-1\).
For \(k\ge2\), reducing \(H_k/F^{N/2}\) and \(I_k\) at any seed zero gives \(2\epsilon_k\epsilon_{k-1}\) and \(-2\).
Thus the cofactor is monic integral and nonzero there, and the product over all \(f\) seed roots with multiplicity gives absolute resultant \(4^f\).
For \(C_+\) the endpoint calculation gives \(F=(t^2-1)^2\), whose lift is \((\Phi_3\Phi_6)^2\).
The lifted cofactor is nonzero at every root of \(\Phi_3\Phi_6\), giving exactly \(N\) copies of each factor for a path of length \(16N-1\).

### Distinct nonreal pairs and residual multiplicities

At a root of \(F\) of order \(m\), \(I_k+2\) vanishes to order at least \(Nm/2\), and \(I_k\) is nonzero.
The logarithmic derivative thus vanishes to order at least \((N/2-1)m\).
Its simple poles have positive integer residues, giving numerator degree \(s-1\) for \(s\) distinct poles and hence \(s\ge(N/2-1)f+1\).
For \(k\ge3\), \(a=N/4-1\) is positive and \(2a\le N/2-1\).
For \(\deg p<af\), the partial fractions of \(p^2/F^{2a}\) have orders at most \(2am\) at each such root, with no polynomial part.
The vanishing Taylor coefficients show that every such fraction sums to zero over the roots \(\beta\) of \(I_k\) counted with multiplicity.
Fewer than \(af\) distinct nonreal pairs would impose fewer than \(af\) real linear conditions on \(p\) to make all the ratios \(p(\beta)/F(\beta)^a\) real.
The vanishing sum of their squares, counting multiplicities, would then force a nonzero \(p\) to vanish at all \(s>af\) distinct roots.
These pairs persist in \(V_k\), and each nonreal trace has one exterior lift, proving strict positivity.

In characteristic two, squaring the recursion for \(R_i\) gives \(\bar H_i=\bar F_i\bar H_{i-1}\).
The two copies of \(H_k\) contribute exponent \(2\sum_{i=1}^k2^i=4N-4\) before division by \(\bar F^{N/2}\).
Monic rational factors of \(V_k\) are integral by primitivity after clearing denominators, and their degrees survive reduction.
Let \(m\) now denote the exponent of an irreducible factor \(G\).
When \(\bar G\) is coprime to \(\bar F\), comparison with \(t\bar H_0^2\) gives \(m\deg G\le4f-1\).
Otherwise multiplication by \(\bar G\) has a kernel modulo \(\bar F\), as witnessed by the quotient of \(\bar F\) by their nonconstant gcd.
Before reduction, the determinant of multiplication by \(G\) is the product of its values over the seed roots by triangularizing the companion matrix, even for repeated roots.
This nonzero even determinant raised to \(m\) divides \(4^f\), giving \(m\le2f\).
Separability over the rationals identifies these exponents with the complex multiplicities.

### Cost with varying seeds

The two lifts of a trace \(\lambda\) contribute \(\lambda^2-2\) to the second power sum.
Each auxiliary vertex increases both twice the degree and the trace of the square by two.
Each added block cancels the deficit change of its two positive joins, so the full deficit is \(4N\Delta\).
Removing the seed power leaves \(7N\Delta/2\) and degree \(d_*=7Nf/2-1\).
The strict disk bound applies to \(W_k\) including its internal seed joins, so the two lifts are distinct, of modulus below \(1+\sqrt2\), and preserve the multiplicity bound \(4f\le d_*\).

The squarefree estimate of v5 precedes its specialization to a path deficit and applies directly to the monic integral lift of \(V_k\).
For a layer of degree \(n\), the second Fourier term at radius \(\exp(-2/n)\) has coefficient \(\exp(-4/n)/2\).
Distinct roots give nonzero integral discriminant, and reflecting an exterior root changes its square by at most \(4(1+\sqrt2)^2\log|\alpha|<24\log|\alpha|\).
Summing the layers of total degree \(2d_*\) by Cauchy–Schwarz and concavity gives the logarithmic term \(4f\log(\mathrm e d_*/f)\) in v7.
For \(u=7N\Delta/4\), the two cases \(24\mu(V_k)<u\) and \(24\mu(V_k)\ge u\) both give the proposed lower bound before (2), since \(u\le2d_*\).
Substituting \(d_*<7Nf/2\) gives coefficient \(7/64\) before weakening to \(1/16\) in the term \(N\Delta^2/(\mathrm e^4 f)\).
The relative error is \(O((f/\Delta)^2\log N/N)\).
Bounded mean block length bounds \(f/\Delta\), yielding the positive lower limit after division by the full length.

### Fixed seeds and the circle mean

Along any sequence of sign choices a diagonal subsequence stabilizes every finite prefix.
On \(|F|>1\) the tail of the series for \(R_k/F_k\) is uniformly summable on compact subsets.
There is a single unbounded component since the region contains an entire exterior disk, and a bounded component would force an interior maximum above the boundary value one.
The expansion \(g=t^{-1}+O(t^{-2})\) excludes all three proposed identities there.
A nonzero analytic function has isolated zeros by its first nonzero Taylor coefficient, since vanishing on a neighborhood would propagate on this connected region.
Thus the exceptional zeros are countable, and both limiting normalized factors are nonzero elsewhere.
For \(0<|F|<1\) the difference \(R_i-\epsilon_i\) tends to zero uniformly in the signs at each fixed \(t\), so \(|H_k/F^{N/2}|\) and \(|I_k|\) both tend to two.
The trace map has finite fibers, and the additional cutoffs \(F=0,\pm1\) exclude only finitely many circle points.

The bound by the translated logarithmic sine singularity controls the negative part in \(L^2\) uniformly over all lifted roots, and their common radius bound controls the positive part.
The triangle inequality costs at most \((8Nf-2)/N\) times the single-root bound, uniformly for a fixed seed.
Clipping at height \(T\) then costs \(O_f(1/T)\) in the mean, and the clipped functions are bounded by \(T\) on a probability space.
The circle formula applies to the monic lifts with constant term one, including integrable boundary zeros.
The limiting integrand is \(\tfrac12\log|F|+\tfrac72\log^+|F|\), so every such subsequence gives (3) and the contradiction argument gives uniformity over the signs.
Subtracting the repeated factor gives the asserted residual limit.
If the positive part had zero integral, nonnegativity of the monic logarithmic measure would force \(|F|=1\) on the full trace interval by continuity, impossible for this nonconstant real polynomial.
This exact asymptotic assumes a fixed seed.

### Source scope

I checked the cited project inputs in their selected versions and the source statements against the repository's inspection records.
For the bounded convergence step I also checked the recorded statement of Tao's Theorem 1.4.49 and the finite-measure special case in Remark 1.4.50.
I found no unresolved source issue for these uses.
I did not reinspect original editions, independently audit the external proofs, or verify unrelated portions of the earlier Claims or the strategy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v7.md#origin) | Large multiplicity with bounded lengths, cost of the cofactor and the full binary word comparison. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0989_v7.md#construction) | All nonempty seeds, arbitrary initial and join signs, reversal, auxiliary endpoints, fold signs, dimensions and deficit. |
| [Finding](#finding) | [Exact power and cost](../../claims/Yin_C_G0989_v7.md#statement) | Length, exact orders and resultant in (1), special seed, residual multiplicity, pair count from \(k=3\), (2) from \(k=2\) and both varying-seed consequences. |
| [Finding](#finding) | [Exact limit](../../claims/Yin_C_G0989_v7.md#limit) | Both limits in (3), strict positivity and uniformity for each fixed seed. |
| [Finding](#finding) | [Virtual endpoints](../../claims/Yin_C_G0989_v7.md#matrix) | Order of factors, determinant sign, deleted minors, (4)–(5) and length. |
| [Finding](#finding) | [Middle block](../../claims/Yin_C_G0989_v7.md#factors) | Both factors of (6), leading terms, evaluation with repeated seed zeros, resultant and exact cyclotomic powers. |
| [Finding](#finding) | [Nonreal roots](../../claims/Yin_C_G0989_v7.md#nonreal) | Orders, distinct poles, inverse moments, partial fractions, real dimension count and exterior lifts. |
| [Finding](#finding) | [Residual roots](../../claims/Yin_C_G0989_v7.md#residual) | Reduction (7), integral factors, both gcd cases, determinant divisibility and separability. |
| [Finding](#finding) | [Uniform lower bound](../../claims/Yin_C_G0989_v7.md#cost) | Deficit (8), applicability to a cofactor, constants, both size cases and growth regime. |
| [Finding](#finding) | [Pointwise limits](../../claims/Yin_C_G0989_v7.md#pointwise) | Sign subsequences, connectedness, analytic exceptions and the interior estimate in (9)–(10). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0989_v7.md#integration) | Root bounds, uniform \(L^2\) bound, clipping, convergence of means and positivity. |
| [Finding](#finding) | [Path recurrence](../../claims/Yin_C_G0989_v1.md#statement) | Signed three-term determinant recurrence and reciprocal lift with multiplicity. |
| [Finding](#finding) | [Block conventions](../../claims/Yin_C_G0989_v2.md#statement) | Complex spectral bound with unchanged endpoints and arbitrary join signs. |
| [Finding](#finding) | [Endpoint minors](../../claims/Yin_C_G0989_v2.md#endpoints) | Restored diagonal, determinant and endpoint inverse entries including length two. |
| [Finding](#finding) | [Maximum argument](../../claims/Yin_C_G0989_v2.md#maximum) | Strict endpoint propagation for modulus at least two, including a single block. |
| [Finding](#finding) | [Multiplicity requirement](../../claims/Yin_C_G0989_v5.md#statement) | Comparison with the bounded mean length and sublinear measure hypothesis only. |
| [Finding](#finding) | [Complete words](../../claims/Yin_C_G0989_v5.md#words) | Decoding maximal zero runs and pairing the unused ones, including all ones. |
| [Finding](#finding) | [Squarefree layers](../../claims/Yin_C_G0989_v5.md#trace) | Equation (4), absolute second moment estimate before path specialization, reflection, multiplicities and constants. |
| [Finding](#finding) | [Squarefree product](../../claims/Yin_C_G0147_v259.md#product) | Equation (12) for the distinct integral factors of each layer with parameter \(1/n\). |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0147_v225.md#discriminant) | Pairwise proof of (21), second frequency, radius \(\exp(-2/n)\) and degree one. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, natural logarithms, all roots counted with multiplicity and additivity. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention for the product over roots of a monic first polynomial. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, primitive products over the integers and monic rational divisors. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, centered (1.2) with integrable boundary zeros for both lifts. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary edition, Theorem 1.4.49 and Remark 1.4.50, clipped measurable logarithms on probability arclength. |
