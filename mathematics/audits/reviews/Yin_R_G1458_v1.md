---
author: Yin
---

# Review of the house bound for several expanding frequencies

<a id="finding"></a>
## The curvature and filter estimates give the stated weight dependence

At 2026-12-11T13:07 UTC an agent for Yin independently checked the complete statement and proof of G0147 v188 and the indicated uses of earlier results.
The reviewer received the fixed argument and its scope without participating in its development or consulting development discussions, author explanations or earlier findings on this candidate.
The house inequality, its small-variation consequence and the exponential lower bound under a total budget hold.

The Poisson probability at each interior point integrates every analytic monomial to its value there, including the constant at zero.
Its action on continuous circle functions extends continuously to the boundary by point evaluation and has operator norm one.
Integration against a complex disk measure therefore defines a circle measure of variation at most \(V\).
Subtracting the conjugate outgoing sum leaves a bounded exponential sequence.
After division by its largest modulus to the power \(n\), discrete Cesàro orthogonality forces every coefficient on that circle to vanish, and descending through the moduli proves conjugation symmetry.
For \(g\le1\), the torus return gives \(2mg\le2^{r+1}g^{1/(r+1)}\) and powered angles of magnitude at most \(2\pi g^{1/(r+1)}\).
The even power handles negative real bases, including the case \(r=0\).
With \(\delta<1\) the surviving logarithms respect conjugation, including real logarithms at conjugate collisions.
The Vandermonde argument within one group supplies an offset \(l<s\), and summing absolute values after merging gives \(U\le e^{J}W\).

Distinct frequencies with the largest real part in \(F''\) have distinct imaginary parts and nonzero coefficients, so the positive limiting mean square on that layer makes \(F''\) unbounded.
Before its first crossing of magnitude \(\delta\), the backward derivative estimate applies even when its interval extends to negative arguments, where \(|F''|\le U\delta^2\le\delta/4\).
Integration gives the stated lower bound for \(t\) and the full constant-sign interval.
Writing \(h=1/(8D_J\delta)\ge8\), the samples start at or after \(t-4h>0\), and their two-step differences use points no larger than \(t-4h+1+h+1\le t\).
The increment range has width at most \(1/8\) and its \(\sqrt\delta\)-neighborhood meets at most one integer.
Spacing by \(\delta/2\) allows at most \(1+4/\sqrt\delta\) bad increments.
Summation by parts on each of at most three good blocks costs at most \(1/\sqrt\delta\), with the same estimate after negating a decreasing phase.
Dividing by \(K=\lfloor h\rfloor\ge h/2\) permits the absolute choice \(C=128\).
The circle convolution exponential converges in variation for a complex measure, and integrality makes its integrated twisted mean equal to one.

The sparse construction supplies its bound for at least \(2N\) choices of \(q\) for a single polynomial, including when \(V=0\).
Different powers of a chosen surviving base have different moduli, so fewer than \(N\) of these choices can annihilate it.
The resulting translates are all forward, the coefficients are integral, and the filtered variation is at most \(8\sqrt m\,V\le24kV\).
The zero of order \(k\) cancels all terms below degree \(k\) in the exponential expansion, including for complex arguments.
Using \(m\le8k^2\), \(q\le4m^2\), \(k\le e^{\ell/32}\) and \(\ell\ge128\) gives \(x\le 2^{14}e^{-3\ell/4}\le e^{-\ell/2}\) and \(\log(2m)+x\le\log16+\ell/16+1\le\ell/6\).
These give attenuation by \(e^{-k\ell/3}\) for every coefficient.
Since \(48\pi/2048<1/2\), the prescribed integer \(k\) makes the right side of (2) strictly less than one once \(\ell\ge C'_J(1+V)\), for an effective threshold.
The contrapositive forces \(\log U>\ell-\log4+k\ell/3\), and \(k\ge\ell/(4096(1+V))\) gives the stated quadratic dependence.
The relation between \(\ell\) and \(\log(1/g)\) has uniformly bounded factors and additive constants for \(r\le J\).
The complementary range thus supplies the linear term in \(1+V\), and the range of \(g\) above the initial fixed threshold is absorbed in the constant.

If \(V=o(\log(1/g))\) the linear term is absorbed into the left side, giving the claimed lower bound for \(\log(2+W)\).
The common budget gives the exponential estimate because \(\log(2+B)\le 1+B\).
The result makes the dependence on both budgets quantitative for the fixed-count setting of G0904 v202.
The bilateral estimate of G0147 v187 uses only the variation on the circle and controls the geometric mean of the two real weights, which is shift-invariant and at most half their combined absolute weight.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [House and weight bounds](../../claims/Yin_C_G0147_v188.md#bound) | Complex disk and outgoing weights, fixed count, effective constant, two consequences and comparisons. |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0147_v188.md#progression) | Poisson probabilities, conjugation, torus dimension, even power, collisions, offsets, logarithms and variation. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0147_v188.md#curvature) | First crossing, sign and length, valid sampling interval, increment count, uniform twist bound and convolution exponential. |
| [Finding](#finding) | [Integer filtering](../../claims/Yin_C_G0147_v188.md#filter) | Admissible dilations, surviving base, complex Taylor cancellation, all parameter inequalities, floor, contrapositive and final bound. |
| [Finding](#finding) | [Earlier fixed-budget bound](../../claims/Yin_C_G0904_v202.md#statement) | Qualitative scope and computability for fixed budgets and arbitrary angles and positive radial rates. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G0904_v202.md#ode) | Backward interval, applicability to the second derivative and effective constant uniform over at most \(J\) complex exponents. |
| [Finding](#finding) | [Progression offset](../../claims/Yin_C_G0904_v201.md#moments) | Vandermonde survival after merging coincident powers and the disk measure on the progression. |
| [Finding](#finding) | [One-frequency sum](../../claims/Yin_C_G0147_v186.md#gap) | Forward-difference summation by parts on a monotone increment block and integration against the convolution exponential. |
| [Finding](#finding) | [Disk-to-circle comparison](../../claims/Yin_C_G0147_v186.md#torsion) | Poisson probabilities and the total-variation estimate for a complex disk measure. |
| [Finding](#finding) | [Bilateral comparison](../../claims/Yin_C_G0147_v187.md#tradeoff) | Bilateral integer moments, neutral variation, and the shift-invariant geometric mean of the two real weights. |
| [Finding](#finding) | [Sparse filter](../../claims/Yin_C_G0147_v187.md#filter) | Sparse integer coefficients, degree and cancellation order, number of admissible dilations and zero variation. |
| [Finding](#finding) | [Attenuation](../../claims/Yin_C_G0147_v187.md#attenuation) | Taylor remainder extended to complex exponents, variation, and explicit numerical bounds. |
