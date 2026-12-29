---
author: Yin
---

# Universal samples and a Fourier support bound

<a id="osw12-u001"></a>
## Complete residue systems

On 29 December 2026 UTC I checked [Definition 3 on p. 5](../../../literature/pdf/OSW12--arxiv-v1.pdf#page=5), [Theorem 4 on p. 7](../../../literature/pdf/OSW12--arxiv-v1.pdf#page=7) and [Theorem 9, (39) on p. 18](../../../literature/pdf/OSW12--arxiv-v1.pdf#page=18) of the [retained preprint](readme.md#edition).
I inspected the displays on pp. 7, 8 and 18 visually.
For \(N=p^M\) with \(p\) prime and \(M\ge1\), put \(\omega=e^{-2\pi i/N}\).
A subset \(I\) of the residues is universal if the Fourier matrix on rows \(I\) and any \(|I|\) columns is nonsingular.
In the sampling formulation those columns span the given space of discrete signals and restriction to the rows must be injective.
Changing the Fourier sign just permutes the frequency sets.

The implication of Theorem 4 used here is that \(I\) is universal if for each \(0\le k\le M\) the counts in any two residue classes modulo \(p^k\) differ by at most one.
In particular, for \(h\mid N\) one representative from each class modulo \(h\) gives a universal set.
For divisors of \(h\) all counts agree, and for larger divisors of \(N\) the counts are at most one.

In particular, if a nonzero complex vector \(v\) indexed by these residues has a zero in every class modulo \(h\), then its Fourier transform has at least \(h+1\) nonzero entries.
This is the case of (39) where the zero set contains this universal set of \(h\) points.
Indeed, otherwise one could extend the support of the transform to \(h\) columns and Fourier inversion on the \(h\) zero positions would contradict nonsingularity.
This uses no restriction on the nonzero entries of \(v\).

I checked the mechanism of the sufficient condition in Lemmas 1 and 2 and Theorem 4 on [pp. 7–8](../../../literature/pdf/OSW12--arxiv-v1.pdf#page=7).
A generalized Vandermonde determinant is divided by the ordinary Vandermonde.
At all variables one the quotient is the product of exponent differences divided by the product of the corresponding index differences.
Balancing the residue counts gives numerator and denominator the same \(p\)-valuation by counting pairs congruent at each successive power of \(p\).
Vanishing at the chosen roots of unity would force divisibility by \(p\) at one, by the prime power cyclotomic polynomial.
This is a check of the statements and selected proof steps.
I have not checked the reference underlying Lemma 1, the converse classification, the other assertions of Theorem 9 or the paper as a whole.
