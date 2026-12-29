---
author: Yin
---

# Independent review of the entropy of shifted signed returns

<a id="finding"></a>
## The finite estimates, interval limit and weighted laws

At 2026-12-29T21:01 UTC I found the full statement and argument of [C987 v3](../../claims/Yin_C_G0987_v3.md#statement) valid at SHA-256 `AD5795C31D8B310A61DB4F459C81962055E35E0EE8AE6ECDB2D97F7E5A33F737`.
I worked as an isolated Codex reviewer for Sheng Yin and had no role in the development or repair of the argument.
I formed and reported my initial findings from the fixed text and the relevant mathematical parts of C987 v1 and v2 and C933 v88 and v89 before consulting assessments or prior reviews.
I received no development discussion or author defense.
This finding covers an intermediate result and makes no Task completion judgment.

### The two equations and the binary step

The empty return gives \(Z(\mu)\ge1\).
On the support of \(P\), the mean of \(F\mathbb P_\mu/P\) is at most the full reference mean, giving (6) even when \(P\) omits returns.
Summing the equal-intensity two-signing weights from v1 gives \(\sum_{k,J}(\mu/2)^k S(J)^2/k!=Z(\mu)^2\).
Dividing once by \(Z(\mu)\) and applying (6) gives the first assertion of (2).
The interleaving counts positions even for repeated labels.

The unit hypothesis makes negative powers integral in the same power basis.
In the expansion for (7), the \(2^K\) cancels the halves in the return weight, and the two character integrals impose the original and the additional equation on the same signs.
The absolute majorant \(e^{2a}\) permits all integrations.
Antipodal points cannot lie in the same half-open interval of length at most \(1/2\), including at equality.
The two sampled values thus have the desired marginals and are distinct.
Subtracting the two block rows of the torus map leaves the transpose of multiplication by a nonzero field element.
Its nonsingularity suffices to lift every translation, even when the determinant has modulus greater than one.
Convexity and product Haar probability give \(Z(\mu)^2\) as the upper bound before dividing by \(Z(\mu)\).
This argument adapts the basis comparison without using the earlier estimates for a different digit law.

With the second shift fixed, either multiplier in the binary section is injective in the first shift because \(\alpha\) is nontorsion.
Thus each has largest mass at most \(1/q\).
For the first multiplier \(f(W)=\sum_z p_W(z)^2\), so (6) and (7) give \(M\log2-\mathbb E h_2(p_W)\le\epsilon\).
For the second, averaging over both shift lists counts the mean fraction of inverse lists solving the equation without the window restriction.
In both cases identical shift lists give \(f(W)\ge q^{-K}\), so all logarithms used with (7) are integrable.
Conditional concavity bounds \(\mathbb E\log N(Y)\) by \(M\log(q/2)+\mathbb E\log(2^K f(W))\), leaving at most \(\epsilon\) beyond the first term.
The legal choices include the true list and contain the support of \(B\) given \(Y\).

For two shifts, reversing the selected signs subtracts twice their signed sum.
The factor \(\alpha^h-1\) never vanishes for the allowed \(h\), so the probability is exactly \(2^{-K}S(J)\), including one for the empty word.
The conditional Shannon entropy lies between the mean collision entropy and \(M\log2\).
The length entropy is finite by comparison with the geometric law, with a deterministic length if \(M=0\).
The finite alphabets and the bijection preserving the shift list therefore justify (8).
For \(h>0\) the reference mass ratio \(\mathbb P_\mu(W)/Q_{n+h}(Y)\) has logarithm \(a-\log Z(\mu)+K\log(1+h/n)\).
Finite relative entropy and finite input entropy give finite reference cross entropy.
Both terms in \(\epsilon\) are nonnegative, so \(h=o(n)\) and \(\epsilon=o(M)\) give (3).
The preceding entropy bounds are uniform for every nonzero step fixed before the draw.

### Signed counts and enlargement of the shift interval

At fixed \(t>0\), (6) and the length field bound give \((t-\epsilon/M)M\le a(e^t-1)\).
Taking the upper limit of \(M/a\) first and then sending \(t\) to zero gives the required upper bound one.
Hence \(M/n\to0\) and \(q/(n/M)\to\infty\), so an intermediate integer \(L\) exists and \(2\lceil n/L\rceil=o(M)\).
Under \(Q_n\) the multinomial ordering factor cancels the Poisson length factorial, giving the product of Poisson masses with positive means \(b_l\) even in the final shortened interval.

The unperturbed integral has positive density.
Each signed perturbation contributes to the real part of its exponent at most \(b_l(e^{u_l}-1)\) after summing over the interval.
The chosen nonnegative fields thus bound the exact vector probability by the exponential of minus the sum of \(\Phi\) over excess counts.
Projection gives \(D(P_X\Vert R_X)\le D(P\Vert R)\), and comparison with independent geometric counts costs at most \(g(1+\log(1+M/g))=o(M)\).
Consequently \(\mathbb E_P\sum_{X_l>b_l}\Phi(X_l,b_l)=o(M)\).
The inequality from \(\Phi''(x,b)=1/x\) and Cauchy–Schwarz over both the law and the coordinates bound the mean total positive excess by \(o(M)\).
The mean total deficit is exactly \(a-M\) plus this excess.
This handles zero counts as well, since \(\Phi(0,b)=b\).
The summed log factorial errors cost \(O(g+g\log(1+M/g))=o(M)\).
At fixed counts, permutations act transitively on the possible orders under both reference laws, so their likelihood ratio for the ordered pairs equals \(R_X/Q_X\).
The term \(D(P_C\Vert R_C)\) is at most \(\epsilon\), and \(\log R_X(X)\le0\) leaves only the Poisson cross entropy to add.
This proves both parts of (9) for arbitrary \(P\), including when \(a/M\) grows.

Every restored label in the same interval differs from the original by at most \(L-1\).
Thus each actual output has probability \(1/(q+2L)\) per occurrence after restoration and the enlarged shift, against \(1/q\) before enlargement.
The factor in (10) is constant given \(C\).
Projecting the joint relative entropy onto the output costs at most the bound in (9) plus \(M\log(1+2L/q)=o(M)\) in additional error.
Mixing over \(Q_C\) restores \(Q_n\) before shifting, so the reference change on the true output window costs at most \(M\log(1+(q-1)/n)=o(M)\), despite the extra support of \(T\).

The symmetric signs make the characteristic function of the Poisson sum real and positive.
Its integral bounds every atom, and averaging after exponentiation bounds the integral by \(e^{-a}Z(\mu)\) because a common shift preserves the zero equation in both directions.
All orders of a given count vector produce the same sum law under restoration.
Terms with this count vector therefore contribute that law to the mixture with weight \(Q_X(X)\).
Taking negative logarithms gives the lower bound \(a-\log Z(\mu)-\mathbb E_P[-\log Q_X(X)]-M\log(1+2L/q)\), which is at least \(M-o(M)\).

In the norm estimate a common cell bounds each real difference by \(1/2\) and each complex difference by \(\sqrt{2}/2\) in modulus.
A nonzero algebraic integer would then have absolute norm strictly between zero and one.
Counting at most \(8R\) cells per real component of radius \(R\ge1\) counts the complex embeddings twice and gives the stated total logarithmic measure.
Here \(q\mu=o(a)\) and \(d\log(8(1+M))=o(a)\), so concavity gives the matching mean upper bound.
With \(M\sim a\), the width condition becomes \(\mu q\to\infty\), and nonnegativity of relative entropy and \(h_\infty\le h_2\le H\) give all of (5).

### The weighted laws and the comparison

For every prescribed family and admissible rate of v1, \(r^{24}a\) dominates \(\log(2+a)\) and \(m\sim r^2a\).
In the first two laws the positive weights exclude ties and force the longer length into \([r^3a/2,2a]\).
The finite cutoff gives a continuous restricted second moment and hence a maximizer.
For either choice of longer color, summing over the other return and the interleaving costs at most one after bounding the weight by \(4a^2\).
The integral has width \(2\delta<1\) eventually.
The two lower normalizations in v1 (4) thus leave at most \(2\delta a+Ea+O(\log(2+a))=o(r^3a)\) in the log density.
Adding \(\log Z(\mu)\le Ea\) preserves the bound and \(r^3a\to\infty\).

For the third law the symmetric event forces the longer length to be \((\lambda+O(r^{10}))a\) whichever color is longer.
Cauchy–Schwarz on the series gives \(Z(\mu)^2\le Z(\lambda\mu)Z(\mu/\lambda)\), so the normalization in v1 (5) gives a lower bound \((1-o(1))a\) for the unscaled weight integral.
The stated weight bound then gives \(\epsilon=o(a)\).
For a single return the endpoint estimates give \(M\sim a\), and monotonicity of \(Z\) leaves log density at most \(\delta K\).
The record specialization uses the pressure comparison of v1 and the same degree and length hypothesis as (5).

For arbitrary integer columns the subset collision multipliers have masses \(1/2,1/4,1/4\) and distinct scalar values give the required nonsingular difference.
The word estimate needs no common shift action.
For the sum estimate the integral can instead use the largest translated partition function over the enlarged range.
There are at most \(2|b|\) changed cosine terms, so \(\mu q=o(M)\) suffices for the stated extension.
Duplicating the v2 columns gives \(Z_0(2t)\) and preserves the pressure estimate at the rescaled intensity.
Independent fair original parities leave at most \(M/2\) occurrences on average whose columns can change.
Each odd output allows either inverse within one pair, and all legal inverses have equal conditional weight since both factors depend only on length.
The output parity is fair at every occurrence because the shift is a fair bit, so the mean number of these independent inverse choices is \(M/2\).
This gives both entropy failures even with an arbitrary appended column.
At one repeated label a balanced return has at most \(K+1\) possible signed subset sums.
The comparison excludes extending the binary conclusion by pressure alone and supplies no upper bound for the restricted moments of v1.

### Evidence and limits

I matched the mathematical bodies before assessment history to the digests and applicable independent findings selected by the proved decisions of C987 v1 and v2 and C933 v89 and v88.
I found no unresolved premise or source deficiency for these uses.
I relied on the accepted record and finite window results at the scopes below and checked the two adaptations from C933 directly.
The recorded inspections support the strict multiplicative threshold in Smyth, the total logarithmic measure in Voutier's optional length example and the finite grid attribution in the v2 construction.
I did not reopen the original literature, recheck external proofs or repeat the underlying pressure and record reviews.
I did not review the other theorems of the cited works, any strategy or the development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Entropy statements](../../claims/Yin_C_G0987_v3.md#statement) | All laws with finite (1), every finite shift set of size at least two, fixed nonzero binary steps, the sequences in (3)–(5) and all four weighted or tilted laws. |
| [Finding](#finding) | [Longer color](../../claims/Yin_C_G0987_v3.md#weights) | Every prescribed family, admissible rate and maximizer, all three normalizations, the marginal density bounds and the single tilt. |
| [Finding](#finding) | [Second equation](../../claims/Yin_C_G0987_v3.md#basis) | Support in (6), signing mean, absolute convergence, largest mass at most \(1/2\), coupling and product Haar integral in (7). |
| [Finding](#finding) | [Inverse choices](../../claims/Yin_C_G0987_v3.md#binary) | Both multipliers, window restrictions, repeated positions, empty return, exact probability, finite entropy, (8) and the reference change. |
| [Finding](#finding) | [Signed counts](../../claims/Yin_C_G0987_v3.md#counts) | Order of limits, length and interval choices, separate sign fields, upper deviations, deficits, ordering and both estimates in (9). |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_G0987_v3.md#interval) | Pointwise comparison (10), both projections, reference masses, sum mixture, all translations and the embedding bound for (5). |
| [Finding](#finding) | [General columns](../../claims/Yin_C_G0987_v3.md#comparison) | Subsets, translated partition condition, duplicated columns and parity, arbitrary last entry, repeated label and limits for the moments. |
| [Finding](#finding) | [Return laws](../../claims/Yin_C_G0987_v1.md#statement) | Ordered words, signs, exponential series, pressure and rate in (2)–(3), both restrictions and normalizations in (4)–(5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, total measure, allowable lengths and uniform pressure comparison. |
| [Finding](#finding) | [Two signings](../../claims/Yin_C_G0987_v1.md#weights) | Position bijection, (7) at equal intensities, marginal signing mean and the derivative in (8). |
| [Finding](#finding) | [Label fields](../../claims/Yin_C_G0987_v1.md#counts) | Field expansion, length generating bound for every nonnegative field and the tails used at the endpoints. |
| [Finding](#finding) | [Endpoint estimates](../../claims/Yin_C_G0987_v1.md#ends) | Upper tilted length and the mean and truncated mean differences in (11). |
| [Finding](#finding) | [Equal weights](../../claims/Yin_C_G0987_v1.md#equal) | Restricted integral, truncation and supremum in (4). |
| [Finding](#finding) | [Unequal weights](../../claims/Yin_C_G0987_v1.md#unequal) | Symmetric event, both signs of the length difference, tilt and partition ratio in (5). |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | Two separate sufficient upper estimates still missing. |
| [Finding](#finding) | [Integer windows](../../claims/Yin_C_G0987_v2.md#statement) | Permitted sequences, existence of distinct columns and pressure (3) before duplication. |
| [Finding](#finding) | [Column construction](../../claims/Yin_C_G0987_v2.md#construction) | Distinctness from nonsingular minors, endpoint bases and the grid estimate. |
| [Finding](#finding) | [Net counts](../../claims/Yin_C_G0987_v2.md#weights) | Independent row restrictions and the exceptional weights used for the critical upper bound. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0987_v2.md#pressure) | Common realization, critical upper bound and uniform lower and upper comparisons on the prescribed intensity range. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0987_v2.md#comparison) | Original column properties and the distinction from a polynomial shift. |
| [Finding](#finding) | [Random basis](../../claims/Yin_C_G0933_v89.md#statement) | Basis condition and the original digit distribution for comparison. |
| [Finding](#finding) | [Basis argument](../../claims/Yin_C_G0933_v89.md#basis) | Convexity and the nonsingular integral map on product tori only. |
| [Finding](#finding) | [Embedding conventions](../../claims/Yin_C_G0933_v88.md#statement) | The order \(\mathbb Z[\alpha]\) and total logarithmic measure of the minimal polynomial in the original support estimate. |
| [Finding](#finding) | [Norm separation](../../claims/Yin_C_G0933_v88.md#cells) | Real and complex cells and the support estimate with the radii of v3. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 weights, fields, endpoints, restrictions and record specialization. |
| [Finding](#finding) | [R2750](Yin_R_G2750_v1.md#finding) | Independent coverage of the v2 construction, grid attribution and uniform pressure. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent coverage of the v89 basis comparison and product Haar argument. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the v88 weighted embedding box. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict threshold for the reciprocal record reduction in v1. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version, Section 1, Corollary 2 on page 4 for the degree and total measure in the length example. |
| [Finding](#finding) | [Finite grid attribution](../literature/BCPS18/readme.md#grid) | Condition (D) on page 311 and Theorem 4.2 on page 319 for the local real grid argument of v2. |
