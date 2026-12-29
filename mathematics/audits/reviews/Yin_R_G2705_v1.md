---
author: Yin
---

# Independent review of logarithmic fluctuations on equal-mass arcs

<a id="finding"></a>
## Validity and scope

At 2026-12-29T17:03 UTC I reviewed the full [sampling argument](../../claims/Yin_C_G0984_v1.md#statement) for Yin as a separate Codex reviewer with no role in its development.
The candidate before assessment had SHA-256 `9627D8BBD41E259C3600DE454633D71FBFB53D7AECF33F6D1AA1EE1F549CE230`.
I received the fixed input and scope in isolation and formed and reported my initial findings from the mathematics before consulting prior assessments or reviews.
I received no development discussion or author defense.

**The proof establishes (1)–(7) and the stated estimate for coupled lists.**
The estimates hold for each fixed even integer \(p\ge2\), uniformly in the positive integer powers and the within-cell couplings once \(1/2\le f\le3/2\).
They allow arbitrary degree in the finite correction to the density.
This finding concerns centered sums with distinct cell indices in the paired terms.
It gives no evaluation of the means, estimate for actual same-cell pairs, algebraic realization or Task completion.

### Centering and the logarithmic singularity

For each fixed pair of distinct cells, conditioning on one angle leaves an absolutely continuous phase, even when the lists agree within every cell.
The countable union of the exceptional sets is null, including torsion and coincidences up to sign on a single list.
In (3) a product containing a singleton label has zero expectation after conditioning on the other vectors.
Each surviving label occurs in at least two separate factors since a tuple has distinct entries.
After Hölder in probability the weights are nonnegative, so extending the label sums independently gives an upper bound.
For a label of multiplicity \(d\), Hölder followed by \(\|w\|_{\ell^d}\le\|w\|_{\ell^2}\) leaves the other labels in the same factors.
Iterating gives one factor \((\sum_{\mathbf i}w_{\mathbf i}^2)^{1/2}\) per tuple in the product, including for reversed ordered pairs.

The largest slope gives phase density at most \((3n/2H)(1+2H/n)\) on each independent product.
This handles \(H\ge n\) directly.
For \(H<n\), lifts of the arcs give midpoint variation at most \(4\pi H/n\) for up to two variables.
Near the singularity the substitution \(u=\delta v\) leaves a bounded integral of \((1+|\log v|)^p\) on a bounded interval.
Farther away the distance along the comparison arc stays at least \(d_0/2\).
In either region the cell norm is bounded by a constant times \(\delta/(\delta+d(t))\) throughout the product.
Averaging its square uses all tuples with independent copies on repeated labels, recovering the full product law.
One nonzero integer slope already bounds the resulting phase density by \(3/2\), so the mean square is \(O_p(\delta)\).
With centering this gives the claimed \(\sqrt{\min(k,n)}\) scale.

### Projections and simultaneous powers

In (5) the doubly centered kernel has both conditional means zero and norm at most \(4w_{ij}\).
The square sum in (4) and division by \(2n\) give the first paired scale in (1).
Summing one projection over the other index gives \(nG-Q_iK\) before centering.
The omitted term uses an independent copy in the integral only, so (3) bounds the normalized correction by \(O_p(n^{-1/2})\), absorbed for every \(M\ge1\).

In radians the radial logarithm has coefficients \(-\rho^{|v|}/(2|v|)\) for \(v\ne0\) and mean zero.
The identity \(|1-\rho e^{it}|^2=(1-\rho)^2+\rho|1-e^{it}|^2\) gives integrable domination for \(\rho\ge1/2\) as \(\rho\uparrow1\).
Evenness selects the real moment at \(bv\) for either sign, and the two frequencies combine to give \(-\cos(avx)/v\) times that moment.
The band has squared coefficient sum at most \(CN/(2n)\) before division by \(v\).
Cauchy–Schwarz against the inverse-square tail yields the stated supremum bound, and differentiation cancels \(v\) before orthogonality.
The correction costs at most \(n^{-19/20}\) in supremum and \(a n^{-19/20}\) after differentiation.
The sum of squared oscillations costs at most \((4\pi/n)\int_0^{2\pi}|G'|^2\,dx\), giving the alternative \(a\sqrt N/n\) bound.
The exchanged projection and the four signs require only the triangle inequality.

Each projection bound in (1) is at most \(\min(\sqrt a,\sqrt b,\sqrt{NM/n})\) since \(N\le n\) and \(\min(1,x)\le\sqrt x\) for \(x\ge0\).
For \(M\le n^{1/100}\) the first term in (1) is at most \(n^{-99/200}\) and each projection bound is at most \(n^{-59/100}\).
For (7) the \(2M-1\) ordered pairs at maximum \(M\) give the summable majorant \(M^{1-p\alpha}\) when \(p\alpha>2\), while single powers require only \(p\alpha>1\).
The supremum of the normalized sum over lists costs at most \(\ell^2/\ell=\ell\) times the individual bound, allowing \(\ell=O(\log n)\) without independence between lists.

### Input evidence

The selected decisions for C0910 v13 and v14 both record proved results.
Their mathematical texts before assessment match the candidate hashes in R1662 and R1663 with LF line endings and one final newline.
I independently checked the radial calculation in v13 and its normalization in the earlier kernel formulas.
The v14 single sums supply a method and the clipped paired sums give a one-sided comparison in a finite range.
The present proof derives its own moment bounds and uses no concentration theorem from that comparison.
I found no unresolved source or applicability issue in these uses.
I did not recheck the full polynomial constructions, their other dependencies or the external concentration sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sampling bounds](../../claims/Yin_C_G0984_v1.md#statement) | Density, coupling, ordered sums, almost sure assertions and all quantifiers of (1)–(2). |
| [Finding](#finding) | [Moment expansion](../../claims/Yin_C_G0984_v1.md#moments) | Both tuple lengths, conditional centering and iterated counting norms in (3). |
| [Finding](#finding) | [Cell estimates](../../claims/Yin_C_G0984_v1.md#cells) | Both slope ranges, singularities, independent copies, averaging in (4) and the single sum. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0984_v1.md#projections) | (5)–(6), diagonal subtraction, both Fourier estimates, exchange of lists and signs. |
| [Finding](#finding) | [Simultaneous bounds](../../claims/Yin_C_G0984_v1.md#simultaneous) | (2), (7), summability thresholds and the normalization for coupled lists. |
| [Finding](#finding) | [Circle notation](../../claims/Yin_C_G0910_v13.md#notation) | Conversion of probability length and the logarithm from turns to radians. |
| [Finding](#finding) | [Fourier identities](../../claims/Yin_C_G0910_v13.md#identities) | Mean, nonconstant coefficients and radial limit against a finite even density. |
| [Finding](#finding) | [Earlier interaction](../../claims/Yin_C_G0910_v5.md#energy) | Normalization of the kernel and real moments only. |
| [Finding](#finding) | [Angular formula](../../claims/Yin_C_G0917_v2.md#angular) | Nonzero circle logarithm coefficients only. |
| [Finding](#finding) | [Product convention](../../claims/Yin_C_G0910_v14.md#products) | Earlier diagonal convention for comparison. |
| [Finding](#finding) | [Earlier sampling](../../claims/Yin_C_G0910_v14.md#sample) | Independent half-circle representatives and their reflections. |
| [Finding](#finding) | [Single sums](../../claims/Yin_C_G0910_v14.md#single) | Origin of the cell and centered moment arguments. |
| [Finding](#finding) | [Paired sums](../../claims/Yin_C_G0910_v14.md#pairs) | Finite truncation range and lower direction of (9) only. |
| [Finding](#finding) | [Density review](Yin_R_G1662_v1.md#finding) | Candidate identification and prior coverage of the Fourier normalization. |
| [Finding](#finding) | [Sampling review](Yin_R_G1663_v1.md#finding) | Candidate identification and prior coverage of the sampling comparison. |
