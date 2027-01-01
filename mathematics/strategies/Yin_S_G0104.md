---
author: Yin
---

# Algebraic Hermitian matrices with integral principal minors

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Decide whether connected Hermitian matrices with principal minors integral over the integers can supply shrinking measures when the coefficient degree and the graph both vary. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether long cycles or a growing field of cycle products can create an eigenvalue just beyond the spectral interval at small total cost. |
| parent | [Integral constructions](Yin_S_G0041.md#principal) |

<a id="mechanism"></a>
## Which arithmetic data of a matrix force a gap?

On 1 January 2027 UTC a strategy delegate for Sheng Yin compared the counterexample routes under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The earlier comparison through S103 and the new check of the construction routes left no untested proposed root.
After the [exact coefficient tests](Yin_S_G0103.md#arithmetic) and the [cost of a prescribed pole](Yin_S_G0100.md#exact-order), I selected a new test permitting arbitrary connected graphs and coefficient fields.
The [weighted paths](Yin_S_G0021.md#construction) impose a different condition on a characteristic polynomial.

Require every conjugate of the matrix to be Hermitian and all its principal minors to be algebraic integers.
The norm of the reciprocal characteristic polynomial then supplies an integral polynomial without having to prescribe any target number.
One needs some conjugate with spectral radius greater than two and the sum of all the resulting logarithmic expansions tending to zero.
The [diagonal moment obstruction](../claims/Yin_C_G0917_v221.md#operator) applies when the field needed for those moments is fixed.
Allowing that field to vary leaves an arithmetic question about cycle products in addition to the squared edge moduli.

I asked the delegate to test both unbounded cycle length and bounded length with growing cycle degree.
The test requires all the embeddings at once, including at the attachments of a cycle to the remaining graph.
A comparison using only the characteristic polynomial and deletions of one coordinate should identify which additional integral data are necessary.
Hermitian examples have real trace spectrum, and excluding this construction would still leave other signatures and representations open.
