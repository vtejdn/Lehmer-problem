---
author: Yin
---

# Quadratic reciprocity and sign changes in dyadic trace fields

## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an absolute lower bound for positive total logarithmic Mahler measure from the cost of the odd prime ideals giving a prescribed real signature. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the ideal norm bound on the actual trace values, and test the stronger formulation on low-cost squarefree ideals. Controlling the number of primes alone does not address the bound. |
| parent | [Arithmetic heights and resultants](Yin_S_G0004.md#arithmetic-resultant-route) |

<a id="transfer"></a>
## From the original polynomial to quadratic characters

This route arose from a strategic discovery proposal for Yin.
It uses the [one-order trace data](../claims/Yin_C_G0933_v6.md#labels) from S4 and replaces the height comparison of [S8](Yin_S_G0008.md#signed-frobenius) by a signature condition.
Both earlier routes retain their own objectives.

For a fixed power-degree-preserving reciprocal input \(P\) of degree \(d\) and positive measure \(\mu\), keep the full observation \(Q_1(t_N)\) in the [real dyadic field](../claims/Yin_C_G0933_v9.md#transfer) of degree \(D=N/4\).
The quotient \(Q_8(t_N)/Q_4(t_N)\) is a [square at two](../claims/Yin_C_G0933_v9.md#dyadic) for all sufficiently large dyadic \(N\).
The product of odd prime ideals of odd valuation has [logarithmic norm](../claims/Yin_C_G0933_v9.md#weights) asymptotic to \(12D\mu\) for this fixed input.
The asymptotic uses the [relative height inequality](../audits/literature/Ope26u/Yin_U001.md#equal-field) at its [accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
[Quadratic reciprocity](../claims/Yin_C_G0933_v9.md#symbols) recovers the negative signs at infinity from the quadratic characters of circular units at these primes.
In angular order there are at most \(d\) sign changes.
These signs alone do not retain all coefficients.

<a id="test"></a>
## The missing uniform estimate

Seek one \(\delta>0\) such that, for every fixed \(k\ge1\), infinitely many dyadic \(N\) satisfy
\[
           \log\mathrm N I\ge\delta D
                \quad\text{for all }I\in\mathcal I_N(k)
\]
with precisely the [support, multiplicity and signature restrictions](../claims/Yin_C_G0933_v9.md#statement).
This is open.
It would imply the gap by [C933 v9, (2)](../claims/Yin_C_G0933_v9.md#gap), taking \(k=d\) after fixing the polynomial.
The conductors can depend on \(k\), whereas the positive constant must be independent of \(k\).
This estimate may be stronger than the original problem.

For a falsification test at one rational prime and constant signature, use the [complete fibers](../claims/Yin_C_G0933_v9.md#fibers) and [subgroup cliques](../claims/Yin_C_G0933_v9.md#comparison).
A violation by this mechanism needs the [full range of conductors](../claims/Yin_C_G0933_v9.md#limits) for each threshold with a fixed bound on the number of labels.
For several rational primes investigate how small their joint norm can be under cancellation of the character vectors.
Keep the positions of their prime ideals above the rational primes.
A construction allowing arbitrarily large prime factors without a cost estimate will not test the required threshold.

If the stronger estimate fails, isolate its failed hypothesis on ideals and return to the special values supplied by one fixed polynomial throughout the tower.
Counterexamples consisting only of ideals do not produce a sequence of positive Mahler measures tending to zero.

<a id="tower"></a>
## The estimate for a sequence with common sign data

2026-12-15T11:12 UTC.
Prioritize [the weaker estimate over all sufficiently high levels](../claims/Yin_C_G0933_v11.md#criterion).
One monic polynomial modulo two fixes the dyadic contribution and one real step function determines the [archimedean signs](../claims/Yin_C_G0933_v11.md#signs) for the entire sequence.
Keep the [global multiplicity and separation restrictions](../claims/Yin_C_G0933_v11.md#chains).
For a polynomial input a [unit equation](../claims/Yin_C_G0933_v11.md#unit-equation) forces nonempty odd support.
An [upper estimate](../claims/Yin_C_G0933_v11.md#prime-budget) suffices for the implication to the unrestricted gap, so this implication is independent of the higher \(abc\) inequality.
The asymptotic in the earlier transfer remains useful for finer questions about the distribution of prime factors.

Test first whether an admissible sequence can have zero signatures at costs below any fixed positive multiple of \(D_N\) for all sufficiently large \(N\).
At a single level the [identification by square classes](../claims/Yin_C_G0933_v10.md#classes) relates minimal cancellations to odd class numbers.
[Tuples of any fixed even length](../claims/Yin_C_G0933_v10.md#patterns) can require every rational prime in the tuple, even if labels on a proper subset may be chosen afresh.
For the [instance of four primes](../computations/programs/Yin_J_G0208/readme.md#outcome) and the general [cost comparison](../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation), minimize only among nonempty products satisfying the variation bound.
Investigate simultaneous residue character cancellation with a cost bound, including products of growing length, and test the effect of requiring the same sign data on all levels.
