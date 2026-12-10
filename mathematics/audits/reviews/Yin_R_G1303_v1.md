---
author: Yin
---

# Review of range-preserving Farey rounding and the linear Fourier cutoff

On 2026-12-10 at 22:00 UTC I independently reviewed the four sections of the frozen G0147 version 51 candidate and their fixed input estimates.
I had worked on Farey compression and transport and had reviewed the earlier centered cell model in version 47.
I did not develop the range-preserving rounding lemma, its reflection and support refinements, or the fourth-power cutoff in version 51.

<a id="finding"></a>
## Every indicated rounding respects the degree budget, and the uniform cutoff bound has the claimed scope

At a fixed integer level \(l\), if the chosen cell value is at least \(l\), the essential maximum supplies a constancy interval where the primitive is at least \(l\).
In the other case the essential minimum supplies a constancy interval below \(l\).
Thus for this level one can choose an ordered cyclic sample, with the closing edge included, whose binary variation is exactly that of the rounded indicator and is bounded by the variation of the original indicator.
The sample may change with the level.
Summing the exact integer-level decomposition of each jump proves the variation inequality even when the primitive passes over intermediate integer values in a single jump.
The floor and ceiling of the mean remain inside the integer essential range.
In the angular application the jumps come from the difference of two positive measures of mass \(d\), so the variation is at most \(2d\), and the equal positive and negative jump masses of the periodic rounded function are integral and at most \(d\).
The fixed phase formula applies with the stated integer primitive, including cells whose endpoints are root angles.
Checking equality of the algebraic phase with \(1\) and \(-1\) detects every ambiguous integer or half-integer case, and absolute approximation to the mean then locates that value on the real line.

Cells without an interior jump have an integer mean and produce zero nearest-rounding error.
The number of other cells is at most \(2d\), including collisions by counting jumps before cancellations.
Charging a Farey cell to its smaller endpoint denominator \(q\) gives length at most \(2/(qM)\), since its other denominator exceeds \(M/2\).
Each endpoint can receive at most two charges, also at the single node representing denominator one on the circle.
Splitting at \(q=\sqrt J\) gives the stated total length \(O(\min(1,\sqrt J/M))\) for any \(J\) selected cells.
Hence the nearest-rounding error has absolute value at most one half on a set of measure \(O(\tau)\) and vanishes elsewhere.
Fourier contraction proves the \(L^2\) bound \(O(\sqrt{\tau})\).
For each of its nonnegative sign parts the mean \(a\) is \(O(\tau)\), and \(\int Y\log(Y/a)\le a\log(1/a)\) since \(Y\le1\).
The zero-mean case gives \(Y=0\).
The fixed entropy upper bound for the other cases gives \(O(\tau\log(e/\tau))\) after adding the two transforms, by monotonicity of \(a\log(e/a)\) on \((0,1]\).
Substitution of the fixed critical cutoff gives the claimed decay, with its constant depending on \(L\).

Reflection invariance follows from conjugation of the real coefficient root list and commutation with doubling.
The jump at zero is exactly the number \(n_-\) of negative real roots because the original projections at zero cancel their own pushforwards.
Reciprocity and exclusion of \(-1\) pair all such roots, with multiplicity, so \(n_-\) is even.
Reflection reverses the derivative of the reflected primitive.
The sum of the two primitives thus has zero derivative and its two one-sided values at zero determine the constant \(n_-\).
Mirrored rounding works also at ties and keeps the global mean equal to \(n_-/2\).
For a fixed reflection node the jump is the difference of two adjacent values summing to an even integer, hence is even.
Other jumps occur in same-sign mirror pairs.
The resulting polynomials have even common degree \(A\le d\), constant coefficient one, and the factors from \(1,-1\) enter through the two endpoint trace factors.
Each trace coefficient is an algebraic integer in the real subfield, with no condition that all conjugates have equal multiplicity.
For \(A>0\) disjointness rules out equality of the two monic trace polynomials, and their sum retains its leading term.
Their product of sum and difference gives the strict sign on the circle outside the finite singular set.
The individual real root-isolation problems have degree at most \(A/2\), including a possible nonzero constant difference.
For \(A=0\) both polynomials equal one.

The Fourier coefficients of the unnormalized fourth-power kernel are integers supported in degrees \(|j|\le2T-2\).
Its constant coefficient is the sum of squares of the triangular convolution coefficients and is comparable to \(T^3\).
Dividing gives rational Fourier coefficients and an even probability kernel.
The geometric-sum bound and splitting the first absolute moment at \(1/T\) give \(O(1/T)\) after normalization.
For \(\|t\|\le1/4\), the interpolation estimate on an arc of length \(2\|t\|\) at its midpoint bounds the centered second difference of the logarithmic kernel by \(O(\|t\|)\) in \(L^1\).
The triangle bound with its integrable logarithmic singularities suffices at larger distances.
Evenness of the smoothing kernel averages this second difference with factor one half.
Convolution with the jump measure costs its variation \(2A\), giving \(O(A/T)\).
Integrating the smoothed function on the positive arcs of the original rounded potential incurs at most this \(L^1\) error.
The cutoff integral uses the same endpoints and Fourier weights as stated, since the nonzero Fourier coefficients of the angular logarithm are \(-1/(2|j|)\) and its mean is zero.
Combining it with the true Haar comparison and the support estimate gives (5).
The condition \(d\log(2M)/M^2\to0\) also forces \(\tau\to0\) in its vanishing-error consequence.

For the repeated negative-root example the actual signed angle measure is exactly \(d(\delta_0-\delta_{1/2})\), so rounding leaves its primitive unchanged on the cells.
At any positive odd frequency the potential has Fourier coefficient \(-d/n\).
The first odd index above a degree \(D\) is at most \(D+2\), and its coefficient bounds the Haar \(L^1\) error of every degree-\(D\) approximant from below.
This sharpness concerns the whole potential on the stated class, allowing repeated roots and increasing measure.
It does not give a lower bound for scalar moment integration on bounded-measure irreducible polynomials.
I found no gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Variation contraction](../../claims/Yin_C_G0147_v51.md#variation) | Cyclic level sampling, arbitrary range choices, positive and negative variation budgets, and tie detection. |
| [Finding](#finding) | [Support and entropy](../../claims/Yin_C_G0147_v51.md#support) | Interior jumps only, sorted Farey cell lengths, both Hilbert costs and the critical rate. |
| [Finding](#finding) | [Reflection and trace factors](../../claims/Yin_C_G0147_v51.md#reflection) | Zero and half-turn jumps, both endpoint parities, preserved mean, trace degrees and exact sign factors. |
| [Finding](#finding) | [Linear cutoff](../../claims/Yin_C_G0147_v51.md#cutoff) | Fourth-power kernel, midpoint cancellation, endpoint integration, true-moment error and the scope of the lower example. |
| [Finding](#finding) | [Centered angular means](../../claims/Yin_C_G0147_v47.md#centered) | Actual primitive, definition of the two directional Haar means and uniform compression error. |
| [Finding](#finding) | [Algebraic phases and endpoint sums](../../claims/Yin_C_G0147_v47.md#integer) | Integer primitive, algebraic equality checks, jumps, original positive arcs and the logarithm antiderivative. |
| [Finding](#finding) | [One-sided entropy estimate](../../claims/Yin_C_G0917_v2.md#entropy) | Entropy upper bound plus the mean for each of two bounded nonnegative sign parts. |
| [Finding](#finding) | [Two-endpoint interpolation](../../claims/Yin_C_G0147_v44.md#compression) | The midpoint estimate at length \(2\|t\|\), integrated against the even smoothing kernel. |
