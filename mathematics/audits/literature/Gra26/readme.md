---
author: Yin
---

# Cyclic resultants of generic reciprocal polynomials

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I inspected the [public Hexagon preprint 2612.01466v1](https://hexagonmath.org/pdf/2612.01466v1) by Peter Graham, dated 12 December 2026.
The [six-page original](../../../literature/pdf/Gra26--hexagon-v1.pdf) bears that version on its first page.
Its SHA-256 is `0f1ea5c119e1586e6ec058d44fc81cc8e845e3a16cc3cfad01a4f0f28c69a4c3`.
The title page describes the work as awaiting expert review and reports the use of AI under the author's direction.
I used this public version for a mathematical comparison.
No separate license for redistribution is assumed.

<a id="recovery"></a>
## Recovery outside a proper algebraic set

I checked [Theorem 1 and the definitions on p. 1](../../../literature/pdf/Gra26--hexagon-v1.pdf#page=1) and the [comparison and proof overview on p. 2](../../../literature/pdf/Gra26--hexagon-v1.pdf#page=2).
Over an algebraically closed field of characteristic zero and in each degree \(2g\), \(g\ge1\), the theorem asserts a nonempty Zariski open set in the monic reciprocal coefficient space.
For a member of that set the first \(g+1\) resultants with \(X^n-1\) determine the polynomial among all monic reciprocal polynomials of that degree, with no restriction on the competitor.
The discussion separates this generic formulation from the pointwise wording of [Hillar and Levine, Conjecture 1.2](../HL04/readme.md#recovery).

The method passes to the trace variable and selects a root in each of the disjoint sets of primitive traces of orders two through \(g+1\).
Choosing the least trace in each set distinguishes the value of the resulting monic polynomial at two.
The proof overview then uses a valuation, a perturbation distinguishing the signs and a density argument to obtain a generic assertion.
This inspection is for attribution and comparison only.
I did not audit the proof, check the accompanying formalization or rely on its reported verification.
The inspection concerns reciprocal polynomials and does not provide a claim about a general monic polynomial without reciprocity.
