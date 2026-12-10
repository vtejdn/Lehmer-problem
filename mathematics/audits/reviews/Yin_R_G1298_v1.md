---
author: Yin
---

# Review of reverse transport from odd Farey orders

On 2026-12-10 at 21:28 UTC I independently reviewed the completed four-section G0147 version 46 candidate.
I had reviewed the dyadic quotient as a separate input and had worked on other questions about sampling power logarithms.
I did not develop this reconstruction, its two batches of odd orders, the shell estimate or its convex-test application.
I received the scope to check and the completed candidate without the proposing agents' derivation or findings about this proof.
For the required width estimate I checked its enlarged-neighborhood parameters and how its one-choice-per-root bound is used here, and confirmed that the width section I read is identical to the registered G0147 version 44 section.

<a id="finding"></a>
## The odd-order interpolation and shell bound recover the full Haar integral with the stated error

For adjacent fractions in the Farey grid of order \(N=\lfloor M/8\rfloor\), let \(q\le r\) be their denominators.
The determinant-one identity and \(q+r>N\) give \(g=1/(qr)\) and \(r\asymp M\) in the large-\(M\) construction.
When \(r/q\ge20\), solutions of \(qb-as=\pm1\) have denominator in one class modulo \(q\) for each sign and give reduced fractions.
For even \(q\) the admissible residues are odd, and for odd \(q\) the odd denominators form a single class modulo \(2q\).
An interval of length \(r/3\) contains \(\gg r/q\) of the admissible denominators even at the ratio twenty, and the same count works for \(q=1\).
The two batches have signed distances from \(a/q\) of opposite signs and absolute sizes between \(3g/2\) and \(3g\).
They bracket the entire cell on a common lift, so a linear mixture of their uniform laws gives exact barycenter \(t\).
Both the conditional atom bound \(O(1/(M^2g))\) and support radius \(O(g)\) follow from these counts and distances.

If \(q>r/20\) then \(g\asymp M^{-2}\) and both denominators are comparable to \(M\).
For an even endpoint denominator \(h\), the interval \(M-h<k\le M\) contains a representative of the required class modulo \(h\).
It is coprime to \(h\) and hence odd, and the determinant equation gives a reduced neighbor on the prescribed exterior side.
Its distance is \(1/(hk)=O(M^{-2})\), since \(h\le N\).
Keeping the odd endpoints and using these exterior replacements gives the same interpolation properties.
Measurements are unchanged by excluding the finitely many cell endpoints in the \(t\)-variable.

For a fixed possible output point, two distinct candidate smaller-denominator endpoints satisfy \(1/(q_1q_2)\le C_1/(Mq_1)+C_1/(Mq_2)\).
Thus at most one has denominator below \(M/(3C_1)\).
The others lie in a common arc of length \(O(M^{-2})\), and rational separation bounds their number by an absolute constant.
Each endpoint supplies at most two cells, and each cell supplies integrated probability \(O(g/(M^2g))\) to that output node.
Since \(Z_M=O(M^2)\), this proves domination by an absolute multiple of the original uniform point masses on odd orders.

For a root angle and a denominator bin \(Q\le q<2Q\), covering distance \(C_2 2^kg\) from the cell puts the selected endpoint in an arc of length \(O(2^k/(QM))\).
Distinct endpoints in that bin are \(1/(4Q^2)\)-separated, and each gives at most two cells.
The resulting total length is \(O(1/(QM)+2^k/M^2)\) per nonempty bin, including when the indicated arc covers the circle.
Over all bins the first terms are bounded by a constant times the largest cell length for that root: the smallest occupied bin already contains a cell of comparable length.
The other terms cost \(O(2^k\log(2M)/M^2)\) per root.
For each root with a nonempty set the endpoint of a largest cell is within \(O(2^k/(qN))\) of the angle.
The width bound of version 44 therefore applies with one chosen reduced fraction per included root and enlargement \(B\asymp2^k\).
Its left side dominates the sum of those largest cell lengths, and its right side gives the two terms in (3), with roots counted with multiplicity.
The dyadic indicator of the enlarged neighborhoods, summed with weights \(4^{-k}\), dominates a constant times \((1+\operatorname{dist}(\theta,I)/g)^{-2}\).
Both the \(2^k\) and \(2^{-k}\) terms are summable with these weights, proving (4).

At smoothing length \(h=M^{-2}\), \(|1-(1-h)e(x)|\) is uniformly comparable to \(h+\|x\|\).
In the near case the constant \(\log g\) cancels under the conditional probability.
The continuous centered singularity costs \(O(g)\) by integrating the absolute logarithm after rescaling by \(g\), with \(h/g\) bounded.
For the discrete part each shell of width \(h\) about the angle contains \(O(1)\) separated output nodes, each of conditional probability \(O(h/g)\).
The sum of the possible negative centered logarithms is bounded by the normalized sum of \(\log(CJ/j)\) up to \(J=\lceil g/h\rceil\), uniformly even at coincidence with the angle.
The positive part is bounded there by the support radius.
In the far case, the connecting segments in the common lift stay a distance comparable to \(\operatorname{dist}(\theta,I)\) from the singular angles modulo one.
The linear Taylor term has exactly zero conditional mean and the second derivative is \(O(\operatorname{dist}(\theta,I)^{-2})\).
Together these estimates give the individual cell bound (5), with the factor \(g\) coming from integration in \(t\).

Summing over roots and cells gives the claimed reconstruction bound for the smoothed angular potential.
For a monic unit the radial projection difference is nonnegative almost everywhere and has integral \(\mu\), so its absolute Haar cost is exactly \(\mu\).
Smoothing each projected kernel costs \(O(h)\) on Haar by its unchanged mean and lower difference bound \(-\log(1/(1-h))\).
On the grid, version 41 bounds the absolute difference between \(f\) and its own Poisson smoothing by \(O(\mu+d\log(2M)/M^2)\), by the arithmetic-geometric mean inequality in its displayed error.
The other smoothed difference costs \(O(\mu)\) there by convolution with the bounded-density smoothed Farey measure.
Domination of the output law then gives the absolute Haar cost of \(K(u-f)\); together the three bounds yield the required one-coordinate estimate for the unsmoothed values.
The same conditional probability is used for every coordinate, which permits pointwise Jensen after the Lipschitz replacement.
Nonnegativity of the test permits domination on the odd grid with its original point masses and passage to the full grid.
The independent forward direction follows from version 41 under the same assumptions on the test.
For bounded \(M\) the atom at one has uniformly positive mass, while \(|P(1)|\) is a nonzero integer of logarithm at most \(\mu+d\log2\), giving the required small-\(M\) completion.

In the dyadic example monic normalization of each substituted polynomial costs only a sign.
The two input degrees are \(2d\), the measures are \(2\mu,\mu\), and a root of unity cannot map under the substitution and powering to a nontorsion root.
The odd orbit maps bijectively to order \(2m\) under \(z\mapsto-z^2\), including \(m=1\), and Haar measure is preserved.
The two signs and all threshold translations have the same coordinate Lipschitz bounds, so the untruncated first moments are compared with the stated multiplicative and additive constants.
This proves simultaneous divergence in either direction under bounded measure at the critical cutoff, leaving the absolute size of those means without an independent upper bound.
I found no gap in the four sections at the scope of this initial review.

<a id="variance"></a>
## The finite variance has the stated normalization and its interval bound suffices for a gap

On 2026-12-10 at 21:31 UTC I separately checked the subsequently completed variance test in the last section.
I had not developed the test and received its scope without the derivation or a numerical normalization before reading the final candidate.
The rounded weights in version 44 are nonnegative integers of sum \(d\), formed from one common torsion measure before applying either power.
Doubling sends a grid point to another grid point, since the order of a squared root divides its original order.
Thus the signed measure \(\eta=[2]_\#w-w\) has exactly the indicated masses \(b_j\) and total mass zero.
With \(B_Z=0\), the right-continuous primitive with heights \(B_j\) jumps at \(x_1=0\) by \(B_1-B_Z=b_1\) and at each subsequent point by its designated \(b_j\).
Its Haar mean is \(\bar B\) and the squared norm after centering is exactly the stated gap-weighted variance.
For nonzero Fourier index \(n\) the derivative relation gives \(\widehat\eta(n)=2\pi i n\widehat B(n)\).
The multiplier of the mean-zero logarithmic kernel is \(-1/(2|n|)\), so the atomic potential has coefficients \(-\pi i\,\operatorname{sgn}(n)\widehat B(n)\) off zero and zero constant coefficient.
Parseval yields the factor \(\pi\) in (6), including when the signed measure vanishes.
The unsmoothed Haar approximation from the rounded-power result at \(n=1,2\) gives \(L^1\) cost \(O(1+\mu+d\log(2M)/M^2)\) for their difference by the triangle inequality.
The \(L^2\) equality concerns only the atomic potential.

Assuming failure of the gap, choose \(t\) strictly between the proposed positive window endpoints, with the same fixed \(L\).
The version 36 dyadic construction gives unbounded degrees, eventual membership in that window, and persistence of degree under every power.
Its good odd orders have natural mass tending to \(1/2\), so the comparison \(w_\#(E)\ll\sqrt{w_\varphi(E)}\) gives positive lower ordinary totient mass with the original grid normalization.
Each directional sample mean is then \(\gg U\) on average over the odd grid.
The sample-to-Haar implication uses the upper estimate for the sample in (1), with zero threshold and bounded additive error at this cutoff.
The substitution \(-z^2\) preserves Haar probability, so the unreindexed log quotient has \(L^1\) norm \(\gg U\).
The \(O_{L,u,v}(1)\) approximation gives the same lower order for the \(L^1\) norm of the atomic potential, hence for its \(L^2\) norm by Cauchy–Schwarz.
It follows that the finite variance is \(\gg U^2\), which contradicts a uniform bound over all sufficiently large qualifying minima in that interval.
The proof establishes sufficiency and the conditional lower bound, leaving the actual uniform bound over an interval unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Finite variance](#variance) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finite variance](#variance) | [Finite test and gap implication](../../claims/Yin_C_G0147_v46.md#transport) | Doubled integer weights, cyclic endpoint, centering, exact constant and quantified sufficient interval condition. |
| [Finite variance](#variance) | [Two-sided sampling comparison](../../claims/Yin_C_G0147_v46.md#statement) | Forward directional estimate at zero threshold with bounded critical-window error. |
| [Finite variance](#variance) | [Rounded power estimates](../../claims/Yin_C_G0147_v44.md#samples) | Same rounded integer mass before both powers and unsmoothed Haar absolute approximation. |
| [Finite variance](#variance) | [Angular Hilbert identity](../../claims/Yin_C_G0917_v2.md#angular) | Fourier normalization for a periodic primitive and its logarithmic potential. |
| [Finite variance](#variance) | [Conditional dyadic minima](../../claims/Yin_C_G0147_v36.md#dyadic) | Fixed target window, original cutoff, degree preservation and large directional means except at \(o(M)\) odd orders. |
| [Finite variance](#variance) | [Conductor comparison](../../claims/Yin_C_G0147_v33.md#conductors) | Positive ordinary totient mass from positive natural mass before restricting to odd orders. |
| [Finding](#finding) | [Two-sided theorem](../../claims/Yin_C_G0147_v46.md#statement) | Admissible unit inputs and tests, point-mass normalization and both directions of comparison. |
| [Finding](#finding) | [Odd-order interpolation](../../claims/Yin_C_G0147_v46.md#reconstruction) | Parity, sizes of both batches, bounded-length support, exact barycenter and output congestion. |
| [Finding](#finding) | [Near and distant cells](../../claims/Yin_C_G0147_v46.md#shells) | Denominator bins, one arithmetic width charge per root, smoothed singularities, Taylor cancellation and dyadic summation. |
| [Finding](#finding) | [Unsmoothing and application](../../claims/Yin_C_G0147_v46.md#transport) | Radial cost, both Poisson replacements, common Jensen kernel, bounded cutoffs, dyadic quotient and threshold uniformity. |
| [Finding](#finding) | [Enlarged-neighborhood width](../../claims/Yin_C_G0147_v44.md#width) | One selected endpoint per root with \(B\asymp2^k\), unit hypotheses and total arithmetic cost. |
| [Finding](#finding) | [Radial projection identity](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative unit projection difference and its exact absolute Haar cost. |
| [Finding](#finding) | [Absolute arithmetic smoothing](../../claims/Yin_C_G0147_v41.md#smoothing) | Actual unsmoothed log and the cost at radius \(1-M^{-2}\) on the Farey grid. |
| [Finding](#finding) | [Forward convex-test comparison](../../claims/Yin_C_G0147_v41.md#signed) | Existing forward inequality and comparison of its error with \(\sum_i c_i\varepsilon_i\). |
| [Finding](#finding) | [Smoothed Farey density](../../claims/Yin_C_G0147_v33.md#transfer) | Absolute density bound after Poisson convolution for the radial correction. |
| [Finding](#finding) | [Fixed dyadic quotient](../../claims/Yin_C_G0147_v36.md#dyadic) | Exact quotient and primitive twice-order reindexing in the application. |
