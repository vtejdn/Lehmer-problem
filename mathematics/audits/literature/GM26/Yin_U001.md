---
author: Yin
---

# Counts of primes in short intervals

<a id="prime-count"></a>
## Corollary 1.3 at two fixed exponents

In the [inspected edition](readme.md#edition) of Guth and Maynard, Corollary 1.3 begins on [printed page 2](../../../literature/pdf/GM26--arxiv-v2.pdf#page=2) and gives the estimate on [printed page 3](../../../literature/pdf/GM26--arxiv-v2.pdf#page=3).
Here \(\pi(t)\) counts primes at most the real number \(t\), and \(\log\) is natural.
For fixed \(\epsilon>0\), uniformly for \(x^{17/30+\epsilon}\le y\le x^{0.99}\), the main term for \(\pi(x+y)-\pi(x)\) is \(y/\log x\), with error \(o_\epsilon(y/\log x)\) as \(x\to\infty\).
Only this weaker asymptotic of the displayed estimate is needed.

In particular, for either \(\lambda=0.90\) or \(\lambda=0.97\) and for every sufficiently large \(x\), the interval \((x,x+x^\lambda]\) contains at least \(x^\lambda/(2\log x)\) primes.
Indeed both exponents are in the stated range with \(\epsilon=1/10\).
This use is uniform in the starting point.
The almost-all assertion in Corollary 1.4 is a different result.
We checked the statement, range, normalization and substitution without auditing the proof of the large-value or zero-density estimates or the derivation of the corollary.

<a id="most-starts"></a>
## Corollary 1.4 for moving the starting point

The [next corollary on printed page 3](../../../literature/pdf/GM26--arxiv-v2.pdf#page=3) permits shorter lengths if a small exceptional set of starting points is allowed.
For each fixed \(\epsilon>0\), given \(X^{2/15+\epsilon}\le y\le X^{0.99}\), all but \(o_\epsilon(X)\) **integer** starting points \(x\) in \([X,2X]\) satisfy
\[
               \pi(x+y)-\pi(x)=(1+o_\epsilon(1))\,\frac y{\log x}
                      \qquad (X\to\infty).
\]
This follows from the displayed error terms since \(x\asymp X\) and \(\exp(-(\log x)^{1/4})\log x\to0\).
In particular one may take \(\epsilon=1/30\) and use the lower bound \(y/(2\log X)\) eventually for the nonexceptional starting points at any one length \(X^{1/6}\le y\le X^{0.99}\).
The exceptional set may depend on the length.
We checked this statement and its two parameters in the [same edition](readme.md#edition), without auditing the proof.
The source does not here prescribe two starts with a fixed product.
Selecting simultaneous intervals with that constraint requires an extra argument.
