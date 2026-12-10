---
author: Yin
---

# Review of weighted Euler energy and the degrees of the two type IV inputs

On 2026-12-10T18:19 UTC a reviewer outside the development of the new proof independently examined the prepared four-section text of G0917 physical version 14.
The reviewer had previously reviewed the many-level Euler estimate in version 13 and worked on the earlier type IV degree argument used in the final section.
The present inspection used the candidate and its fixed dependencies, without the authors' development dialogue, explanations or earlier review conclusions about this proof.

<a id="finding"></a>
## The reciprocal divisor weights yield the claimed energy and the degree bound for each input

At \(\delta=0\) the earlier integral Euler coordinates apply to any finite signed combination of complete cyclotomic orbits.
The radius residual has one growing term \(e^{\mu n}/n\) on the row \(n\), with proper-divisor and bounded-term errors tending uniformly to zero up to \(4T/3\).
The sign in the distance estimate follows by writing the integer as the sum of the angular and radial coordinates.
Subtracting the two order-one projections leaves the same assertion because it is a permissible signed cyclotomic correction.
On the retained rows the distance of \(f(n)\) from the nearest integer is at least the fixed \(\epsilon\), so \(|U_n(s)|\ge\epsilon/2\) eventually.
Cauchy–Schwarz with one unit weight per divisor costs \(\tau(n)\), exactly canceled by the reciprocal weight in the row sum.
For \(j\le X\) and \(u=T/j\ge3/4\), the sum of \(h^{-2}\) over \(u\le h\le4u/3\) is \(O(1/u)\), using the full convergent tail for \(u\ge1\) and a constant otherwise.
This gives the column bound \(O(1/(Tj))\) and the energy lower bound once the stated weighted count is inserted.

For the uniform short-interval upper bound, divisor inversion gives \(\lambda_1=1\) and \(\sum_{k\mid d,\,d\le z}\lambda_d/d=y_k\).
In the second identity, substitution leaves the inner sum \(\sum_{k\mid d\mid l}\mu_{\rm M}(l/d)\), zero unless \(l=k\).
Since \(\sum_{k\le z}|\mu_{\rm M}(k)|/\varphi(k)=G\), one has \(|\lambda_d|\le d\).
The quadratic weight equals one on primes larger than \(z\) and is nonnegative on all positive integers.
For a possibly truncated interval let \(H'\le H\) be the length of its intersection with the positive half-line.
Counting multiples gives main term \(H'\sum_{d,e}\lambda_d\lambda_e/[d,e]\) and absolute error \(O((\sum|\lambda_d|)^2)=O(z^4)\).
Expanding the gcd by its totient divisors makes the full quadratic form \(\sum\varphi(k)y_k^2=1/G>0\), allowing \(H'\) to be replaced by \(H\) in the upper bound.
The union bound over square divisors leaves a positive proportion of squarefree integers since \(\sum_{l\ge2}l^{-2}<1\).
Partial summation then gives \(G\gg\log(2z)\).
With \(z=\lfloor H^{1/10}\rfloor\) both the counting error and the primes at most \(z\) are \(O(H/\log H)\), also for bounded \(H\ge3\) after changing the absolute constant.

For every \(m\le T^{1/10}\), the modulus-one prime number theorem at the two endpoints gives a uniform \(\gg T/(m\log T)\) primes before deletion, since \(T/m\ge T^{9/10}\) and the ratio of endpoints is \(4/3\).
The exceptional levels start at one because \(f(T)=1/2\), and \(f(4T/3)\asymp T^{1/3}\) bounds their number and maximum index.
Completing a partially intersecting terminal band preserves an inverse image in \([T,3T/2]\), since \(f(3T/2)/f(4T/3)\to\infty\).
There \((\log f)'\) lies between \(\mu/2\) and \(\mu\), so the complete length at level \(l\) is bounded above and below by absolute multiples of \(\epsilon/(\mu l)\) for \(0<\epsilon<1/8\).
Their summed length is \(O(\epsilon\log T/\mu)=O(\epsilon T)\).
After division by \(m\), even the shortest interval has length \(\gg \epsilon T^{17/30}/\log T\), exceeding \(T^{1/2}\) for all sufficiently large \(T\) at fixed \(\epsilon\).
Thus the uniform interval upper sieve bounds the deleted primes by \(C\epsilon T/(m\log T)\) with absolute \(C\).
Choosing \(\epsilon\) below a fixed fraction of the long-interval prime count constant proves the claimed simultaneous range for \(m\).
This application requires a prime lower bound only in the full fixed-ratio interval.

For squarefree \(m\) each selected \(p\) is larger than \(m\), so \(mp\) identifies both factors by its largest prime and has divisor count \(2\tau(m)\), including \(m=1\).
In the auxiliary finite product, a prime \(p\le Y\) is present with probability \(1/(2p+1)\).
The total unnormalized weight is \(\prod(1+1/(2p))\), whose square times \(\prod(1-1/p)\) is bounded below because the positive local factors differ from one by \(O(p^{-2})\).
Expanding the reciprocal Euler product includes all integers up to \(Y\), so this total weight is \(\gg\sqrt{\log Y}\).
The mean of \(\log m\) is bounded by a constant times \(\log Y\) by partial summation from the modulus-one prime count.
Taking a sufficiently small fixed \(\gamma>0\) with \(Y=T^\gamma\) puts that mean below \((\log T)/20\), leaving at least half of the weight under \(m\le T^{1/10}\) by Markov's inequality.
Hence the retained rows have reciprocal divisor weight \(\gg T/\sqrt{\log T}\), as required by the first section.

For either input \(CH\), the full circle-root sum of the output minus that of \(C\) is the sum over the compact roots of \(H\) plus the signed compact comparison error.
The monic output contains the Salem minimum exactly once with a cyclotomic complement, so this difference is a permitted signed correction of the Salem angular sum with the two real projections removed.
The comparison error has squared \(1/j\)-weighted norm through \(X\) bounded by \(X\sum_{j\ge1}|e_j/j|^2=O(T)\).
Its norm is little-oh of the lower norm \(T/(\log T)^{1/4}\), which transfers the energy to \(H\) by the triangle inequality.
The discriminant estimate applies to its simple reciprocal exterior pair and compact conjugates with the original cutoff \(2T\), so it bounds energy through \(X\) by \(O(k(\log\max(k,2T)+1+\log r))\).
Writing \(L=\log(1/\mu)\), one has \(T^2/\sqrt{\log T}\asymp\mu^{-2}L^{3/2}\).
If \(k\ge\mu^{-2}\sqrt L\) the claimed product bound holds immediately since \(r>1\).
Otherwise \(\log\max(k,2T)=O(L)\), giving the product bound after division by \(L\).
The constants apply to each irreducible exterior factor separately in every genuine monic type IV witness for sufficiently small output measure, regardless of its cyclotomic factors.
The unconditional estimate retains \(\log r/L\), while the degree bound alone in the final corollary assumes the stated polynomial radius bound on that input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted energy](../../claims/Yin_C_G0917_v14.md#energy) | Signed corrections, angular Euler residual, reciprocal row divisor weight, column tail and frequency cutoff. |
| [Finding](#finding) | [Primes away from the integer levels](../../claims/Yin_C_G0917_v14.md#prime) | Full interval prime lower bound, elementary uniform upper sieve, complete exceptional bands and order of parameter choices. |
| [Finding](#finding) | [Retained divisor weights](../../claims/Yin_C_G0917_v14.md#weight) | Uniqueness of the extracted large prime, Euler product, first logarithmic moment and squarefree weight cutoff. |
| [Finding](#finding) | [Type IV input degree](../../claims/Yin_C_G0917_v14.md#degree) | Error transfer, discriminant cutoff, large-degree split, separate quantifiers on the two inputs and radius dependence. |
| [Finding](#finding) | [Euler residual at zero additional measure](../../claims/Yin_C_G0917_v13.md#bands) | Integral coordinates and uniform approximation through \(4T/3\) for arbitrary finite signed cyclotomic corrections. |
| [Finding](#finding) | [Modulus-one prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Uniform fixed-ratio lower bound as the starting point grows and partial summation for the logarithmic prime weights. |
| [Finding](#finding) | [Earlier degree estimate](../../claims/Yin_C_G0914_v4.md#degree) | Comparison of the new logarithmic gain at the same irreducible input degree and radius. |
| [Finding](#finding) | [Compact-root comparison](../../claims/Yin_C_G0914_v4.md#core-moments) | Single genuine Salem output factor and uniform squared angular error for either input. |
| [Finding](#finding) | [Input discriminant bound](../../claims/Yin_C_G0914_v4.md#upper) | Upper energy estimate for the irreducible exterior factor through \(2T\). |
