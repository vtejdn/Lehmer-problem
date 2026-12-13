---
author: Yin
---

# The support of a finite Fourier transform between consecutive divisors

<a id="mes06-u001"></a>
## Theorem 1.2 and character sums

Let \(G\) be a finite abelian group of order \(n\) and let \(f:G\to\mathbb C\) be nonzero with support of size \(k\).
For \(\chi\) in the character group put \(\widehat f(\chi)=\sum_{x\in G}f(x)\chi(-x)\).
Let \(d_1\) be the largest divisor of \(n\) at most \(k\), and \(d_2\) the smallest divisor at least \(k\).
Theorem 1.2 gives
\[
            |\operatorname{supp}\widehat f|\ge
                       \frac{n}{d_1d_2}(d_1+d_2-k).
\]
For \(n>1\) with least prime factor \(p_0\) and \(1<k<p_0\), the divisors are \(1,p_0\).
Consequently a sum of \(k\) distinct characters with nonzero complex coefficients vanishes on at most the proportion \((k-1)/p_0\) of the group: apply the theorem on the dual group and invert the argument.
The same conclusion holds for \(k=1\) since a character never vanishes.
No squarefreeness of \(n\) is needed.

On 12 December 2026 the inspection covered the Fourier convention and support definition on pp. 1–2 and the divisor definitions, Theorem 1.2 and (3) on [p. 2](../../../literature/pdf/Mes06--arxiv-v1.pdf#page=2) of the [retained edition](readme.md#edition), including a visual check of the displayed formula.
Theorem 1.1 there attributes the prime cyclic case to [Tao](../Tao05/readme.md#edition).
The general inequality is accepted at statement and applicability scope; neither its proof nor that of the prime case was audited.
