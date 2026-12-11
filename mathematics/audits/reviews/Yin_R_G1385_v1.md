---
author: Yin
---

# Review of simultaneous residue degrees at powers of one unit

<a id="finding"></a>
## Pullback, descent and uniformity over the labelled conjugates

On 11 December 2026 at 05:20 UTC a separately assigned agent for Yin checked the frozen G0147 v132 candidate and the exact dependency interfaces listed below.
The reviewer worked on a different Fourier question and took no part in developing the residue argument.
For this review the agent received the candidate location and the points to check, and read the candidate and cited material.
No development dialogue or previous review finding for v132 was supplied or consulted.
The review found that the estimates and their stated power-degree hypotheses hold.

For a fixed prime I counted preimages in the algebraic closure of its residue field before taking any probabilities.
Frobenius to the \(p\)-part of \(n\) is bijective and raising to the remaining part has that many distinct inverse images for each nonzero value.
The union bound on the number of possible original values therefore costs \(\sum_n n_{p'}|E_{p,n}|\), irrespective of collisions between tests, inseparability in the original integral model, or repetitions among labels after powering.
The probability of the union uses all \(d\) original embeddings with equal weights.
Only one application of the concentration bound is made at that prime.
For \(1\le K_p\le d\) the parameter in that bound is at most \(1+\log d/\log p\), since the nonzero discriminant of the minimum is an integer.
For \(K_p>d\) the square root alone makes the inequality trivial.

When a degree drops, the cited descent sends the original residue law to the new law by a single power map at that prime.
The image of a union of at most \(K_p\) values still has at most \(K_p\) values, and its mass is at least the original union mass.
The descent may use a different unit at each prime.
The two Voutier estimates apply to its actual degree \(D\): a rational algebraic unit would be torsion, and its positive logarithmic measure is bounded above by \(\mu\).
First \(\log D\gg\mu^{-1/3}\) for small \(\mu\), so \(\log\log D\gg\log(1/\mu)\).
The cubic logarithmic ratio then gives the stated uniform \(D\ge e^L\) after choosing the constant in \(L\).
If \(1\le pK_p\le e^{L/2}\), then \(K_p<D\) and \((1+\log D/\log p)/D\ll(1+L)e^{-L}\).
Thus the decaying error is at most \(C\sqrt{1+L}e^{-L/4}\), bounded by \(e^{-L/5}\) eventually.
The empty union causes no problem.

For bounded residue degree \(b\), there are at most \(\sum_{j=1}^bp^j\le2p^b\) eligible nonzero targets for each power.
With \(X=B/\mu\ge1\), the cost is at most \(2p^b X^2\) because \(\sum_{1\le n\le X} n\le X^2\).
For fixed \(B,p,b\) the exponential threshold dominates this cost.
The contradiction requires a positive fraction \(\delta\) independent of the seed, and works also when the successful power varies from label to label.
For a power preserving degree, the logarithmic measure multiplies by that power, giving the comparison with the bounded-degree terminal test in v128.
The earlier test that weights even orders of unrestricted residue degree has a separate hypothesis.

For the simultaneous assertion, fix the original labels and an arbitrary family of local embeddings first.
Each prime then defines a subset of the same finite set of labels.
Summing their mass bounds requires no relation between the different reductions and gives a uniform bound for every such fixed family of choices.
It does not produce a subset of labels working simultaneously for all possible choices of the local embeddings.
The all-positive-power hypothesis supplies the original-degree estimate at every prime used.
The target fields at a prime have at most \(2e^\tau\) elements in total, and \(\sum n_{p'}\le X^2\) suffices uniformly, including an empty field range.
Summing the square-root errors uses \(\log p\ge\log2\) and \(\sum_{p\le Y}\sqrt p\le Y^{3/2}\).
The upper half \(\sqrt Y<p\le Y\) contributes \(O(Y/\log^2(2Y))\) to the sum of \(1/\log p\) by the cited modulus-one estimate; the lower half contributes \(O(\sqrt Y)\), absorbed in the same bound.

Under \(Y=o(\mu^{-1}\log^2(1/\mu))\), splitting at \(\mu^{-1/2}\) makes the first term of (3) tend to zero even if \(Y\) stays bounded.
Voutier's corollary at \(d\) puts \(B/\mu\) and \(Y\) eventually below \(\log^4(3d)\), since \(\log(1/\mu)=O(\log\log(3d))\).
At the proposed \(\tau\), which is eventually positive, the second term of (3) is \(O((\log(3d))^{-5/2})\).
Thus the complement of the exceptional set works for every listed prime and power, with the strict inequality in (4).
A contradictory positive lower bound on the exceptional fraction would need an additional covering argument.
This review checks the candidate's deductions and the hypotheses and conclusions it uses from the referenced materials.
The proofs of the external height and prime-counting theorems were outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Pullback bounds](../../claims/Yin_C_G0147_v132.md#pullback) | Preimage cardinalities, multiplicities and the one-prime estimates before and after relative descent. |
| [Finding](#finding) | [Bounded terminal residue degrees](../../claims/Yin_C_G0147_v132.md#window) | Union over label-dependent powers, fixed positive fraction and comparison with the dyadic terminal interval. |
| [Finding](#finding) | [Simultaneous prime and power estimates](../../claims/Yin_C_G0147_v132.md#simultaneous) | Common label set for arbitrary fixed local embeddings, the two error terms and the limiting scales. |
| [Finding](#finding) | [Concentration bound](../../claims/Yin_C_G0911_v14.md#mass) | Prime-power degree preservation, full residue multiplicities, allowable cardinalities and discriminant loss. |
| [Finding](#finding) | [Prime-specific descent](../../claims/Yin_C_G0911_v14.md#descent) | Image under a power, mass and number of images, and descended degree and measure. |
| [Finding](#finding) | [Voutier's estimates](../literature/Vou96/Yin_U001.md#height) | Both explicit inequalities for positive logarithmic measure of the individual minimum at degree at least two. |
| [Finding](#finding) | [Terminal even-order estimate](../../claims/Yin_C_G0147_v128.md#window) | Positive mass at bounded residue degree versus the general even-order weight. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Only the prime-counting upper bound at modulus one. |
