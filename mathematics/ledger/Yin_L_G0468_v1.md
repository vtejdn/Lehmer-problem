---
author: Yin
---

# Comparing the two angular tests on a regular polygon

<a id="question"></a>
## Can the unweighted pole condition and the angular counts alone conflict?

I compared the two tests for Sheng Yin at 2026-12-20T23:09 UTC under the [resumed Task](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
The [phase test in C147 v281 (4)](../claims/Yin_C_G0147_v281.md#statement) concerns the unweighted union of the poles for prime exponents.
The [angular law of v282](../claims/Yin_C_G0147_v282.md#statement) concerns a weighted probability.
A first comparison that forgets the prime labels, the weights and the common origin of the powers has the following limitation.
This is an exploratory calibration without independent review.

<a id="polygon"></a>
## The calculation

Let \(n\to\infty\), take \(B(X)=X^n-1\), and use probability arclength \(\sigma\).
For a set \(E\) of \(o(n)\) roots and arbitrary complex phases of modulus one at the other roots, form the sum \(K\) of the fractions \(\epsilon_\gamma/(z-\gamma)\) off \(E\).
Temporarily put residues \(1/n\) on \(E\), giving \(\widetilde K\), and set \(V=B\widetilde K\).
Then \(\deg V<n\), and the product of \(|V|\) at all roots of \(B\) is \(n^{n-|E|}\) since \(|B'(\gamma)|=n\).
Evaluating the [absolute resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) in the other direction and using \(|z^n-1|\le2\max(1,|z|)^n\) gives
\[
           (n-|E|)\log n\le n m(V)+n\log2 .
\]
Here \(m\) denotes the [circle mean of the logarithm](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and \(m(B)=0\).
Thus the integral of \(\log^+|\widetilde K|\) is at least \(\log n-o(\log n)\).
The [tail argument of v281](../claims/Yin_C_G0147_v281.md#tails) applies directly with the normalizing integer equal to \(n\).
Indeed the integral of \(\log^+|S/n|\) for any sum of at most \(n\) such fractions with residues bounded by one is \(O(\log\log n)\) by taking \(q=1-1/\log n\) in its moment bound.
Apply this to \(n(\widetilde K-K)\) and to \(K\) itself.
The triangle inequality then gives \(\log^+|K|/\log n\to1\) in \(L^1(\sigma)\), uniformly in the phases and any specified vanishing omission fraction.

For the uniform measure on the same polygon, every arc of radius \(u\le\pi\) contains \(nu/\pi+O(1)\) points by equal spacing.
The difference of the arguments of two independently chosen uniform vertices is also uniform on the same angular grid modulo \(2\pi\), by subtraction of their indices.
Hence both angular conclusions hold for \(u\ge u_n\) whenever \(nu_n\to\infty\).
They persist after deleting \(o(n)\) vertices and renormalizing by the [mean square removal](../claims/Yin_C_G0147_v282.md#square) and [convolution comparison](../claims/Yin_C_G0147_v282.md#pairs), applied also at every fixed positive fraction of \(u_n\).

<a id="limit"></a>
## Missing arithmetic

These two scales overlap in the proposed application.
For the [full prime product of v281](../claims/Yin_C_G0147_v281.md#full-range) at the benchmark, \(n=n_*\asymp d/\mu^{2/3}\), \(\log n\sim\log d\), and \(n\mu^{1/3}\log(1/\mu)/d\to\infty\).
But the polygon has only torsion roots and multiplicative Mahler measure one.
It has no prescribed partition into the power orbits of a common nontorsion unit.
Its derivative product is already large, while the power setting carries separate arithmetic constraints on the discriminants and mixed resultants.
Keep those constraints and the actual prime weights when looking for cancellation in [S22](../strategies/Yin_S_G0022.md#prime-distribution).
