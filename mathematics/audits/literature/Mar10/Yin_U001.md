---
author: Yin
---

<a id="mar10-u001"></a>
# First-order compactness and transfer between real closed fields

<a id="logic"></a>
## Logical consequence and finite satisfiability

In the [Orsay lectures](readme.md#edition), Theorem 2.2 states that for a first-order theory \(T\) and a sentence \(\varphi\) in its language, \(T\vdash\varphi\) if and only if every model of \(T\) satisfies \(\varphi\).
In particular, if \(T\not\vdash\varphi\), there is a model of \(T\cup\{\neg\varphi\}\).
Marker states Gödel's completeness theorem without proof. [Section 2, printed p. 16](../../../literature/pdf/Mar10--sections1-3.pdf#page=16)

Theorem 2.4 states that a set of first-order sentences has a model if each finite subset has a model.
Its proof uses Corollary 2.3 to obtain a contradiction from an unsatisfiable theory, then observes that the finite proof uses only finitely many axioms.
The reverse implication follows by taking the same model for each subset.
This argument applies to a language enlarged by a constant and to many-sorted first-order theories via the usual translation of sorts into unary predicates, with sort restrictions on quantifiers and the corresponding structure axioms.
For a set sort this allows the interpretation of that sort to vary with the model, as in first-order comprehension schemes.
The inspection covered this derivation of compactness from completeness. [Section 2, printed p. 17](../../../literature/pdf/Mar10--sections1-3.pdf#page=17)

<a id="real-closed-fields"></a>
## Sentences in the language of ordered rings

Definition 7.7 uses the ordered-ring language for real closed fields, with the unique ordering in which the positive elements are the nonzero squares.
By Corollary 7.15 every ordered real closed field satisfies the same sentences in this language as the ordered field \(\mathbb R\).
In its proof, Theorem 7.14 gives quantifier elimination and hence model completeness.
Every real closed field contains an ordered copy of the real algebraic numbers, and model completeness makes that copy an elementary substructure.
This gives elementary equivalence through a common elementary subfield.
The corollary's argument was checked with quantifier elimination as an input. [Definition 7.7, printed p. 41](../../../literature/pdf/Mar10--section7.pdf#page=2) [Theorem 7.14 and Corollary 7.15, printed pp. 43–44](../../../literature/pdf/Mar10--section7.pdf#page=4)

A system with a fixed finite number of polynomial equations and order inequalities and rational coefficients gives such a sentence after existentially quantifying its variables and clearing denominators by positive integers.
Thus a solution in an ordered real closed field implies a solution in \(\mathbb R\).
The number of variables and constraints must be an ordinary finite number for this direct translation into one sentence.
