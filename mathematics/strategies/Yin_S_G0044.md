---
author: Yin
---

# Integer powers and positive forms controlled by a small polynomial

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Obtain a uniform gap by constructing a rational power or a positive integral form at bounded logarithmic cost for every putative small input. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with arithmetic control of the square class of a short multiple on strict records. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="denominator"></a>
## Decision after testing denominators and cyclotomic factors

On 28 December 2026 UTC I paused the search for a bounded-cost denominator.
The delegate's [reduction](../claims/Yin_C_G0962_v3.md#cost) shows that for squares on squarefree inputs of bounded measure the same question can be asked with no denominator, by seeking bounded coefficient sum of \(P D^2\) for some nonzero integral Laurent polynomial \(D\).
The reduction also covers each fixed higher power on this class.
The [cyclotomic obstruction](../claims/Yin_C_G0962_v3.md#cyclotomic) forces arbitrarily many terms already for measure zero, and survives adjoining a nontorsion factor.
Strict records have no such cyclotomic factor.
For those inputs the [test with powers of an original root](../claims/Yin_C_G0962_v3.md#records) instead shows that the total weight of the corrections must grow at least on the reciprocal measure scale for squares, unless some other nontorsion sources are used.
These tests leave the original construction open.
I would resume with a mechanism forcing a short multiple in this prescribed square class on the strict records, or evidence that [orders after reduction](../claims/Yin_C_G0962_v3.md#test) impose a new restriction on those records.

<a id="powers"></a>
## The weaker inequality and the cost of a denominator

On 28 December 2026 UTC I separated the following question from the [choice of a seed in a reciprocal sum](Yin_S_G0042.md#supply).
For an irreducible reciprocal input \(P\) of small positive total logarithmic measure, try to find nonzero integer Laurent polynomials \(A,B\) with
\[
          2m(B)+\int\log^+\frac{|A/B|^2}{|P|}\,d\sigma=O(1)
\]
for probability arclength \(d\sigma\).
The [selection of orders modulo two](../claims/Yin_C_G0147_v289.md#powers) and [denominator estimate](../claims/Yin_C_G0147_v289.md#denominators) would then give a uniform lower bound on \(m(P)\).
There is no coprimality condition, even if the denominator or numerator has many factors in common with the given input.
[Projection in an integral positive semidefinite form](../claims/Yin_C_G0147_v289.md#gram) reduces a more flexible representation to a single row.

An [exact integral decomposition](../claims/Yin_C_G0962_v1.md#cost) can require large multipliers even when a dominated square is immediate.
There are also [strictly positive symbols](../claims/Yin_C_G0962_v2.md#statement) with monic irreducible reciprocal polynomials for which even one integer square needs a large scalar, regardless of its degree.
The latter examples have growing logarithmic measure.
Both tests caution against using strict positivity or the existence of a rational Gram representation alone.
A real sign change of the symbol at a simple circle root also precludes such a positive representation of that symbol.
The displayed integral permits those roots.

I will test constructions of the numerator and denominator together using the smallness of the measure, including corrections by cyclotomic factors.
The next decision is whether this extra freedom makes the cost controllable for a full class of potential shrinking inputs, or whether the proposed correction has a separate arithmetic obstruction.
The lower bound for the cost alone leaves the original question open.
