# Haussler and Welzl on epsilon nets and simplex range queries

<a id="overview"></a>
## Unaudited discovery overview

The paper studies range queries for finite point sets, with particular attention to half-spaces and simplices.
The authors use finite samples meeting every sufficiently large member of a family of sets.
The [opening and abstract](https://people.inf.ethz.ch/emo/PublFiles/EpsNets_DCG2_87.orig.pdf#page=1) and the probability estimates in §3 motivate this overview.
The [journal article](https://doi.org/10.1007/BF02187876) appeared in *Discrete & Computational Geometry* 2 (1987), pp. 127–151.

<a id="two-samples"></a>
## Yin's inspection of the sampling argument

On 30 December 2026 UTC I read the [scan on Welzl's university site](https://people.inf.ethz.ch/emo/PublFiles/EpsNets_DCG2_87.orig.pdf#page=9) at printed pp. 135–136.
The [local scan](../../../literature/pdf/HW87.pdf#page=9) has 25 pages beginning with p. 127, and its SHA-256 is `9c07cb530741d61d3c2933101c249288086df4400d96fda51f2943788824469f`.
PDF pages 9 and 10 contain the two lemmas and Theorem 3.6.
I inspected the page images because the local scan has no usable text on the opening page.

The samples in Lemmas 3.4 and 3.5 are uniform independent draws with replacement on a finite ground set.
In the first lemma, conditional on a range of relative size at least \(\epsilon\) being missed, the second sample of size \(m\ge8/\epsilon\) hits that range at least \(\epsilon m/2\) times with probability at least one half.
One may choose a missed range as a function of the first sample.
The second lemma permutes the pooled sample.
Given a pattern on \(l\) positions, the probability that all of them lie in the second half is at most \(2^{-l}\).
Counting the positions preserves repetitions among the sampled points.
The number of possible patterns then enters by the union bound.

This is the two-sample method used in the pole calculation.
That application derives its own pattern bound from a box of exponents and proves the finite sampling inequalities directly.
The inspection supplies the attribution for those steps.
It does not cover the separate complexity estimates for geometric query algorithms or the original proofs of the set system dimension bounds.
