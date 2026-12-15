---
author: Yin
---

<a id="ked26-u002"></a>
# A unit root need not recur under (3.1)

I checked [the published edition](readme.md#edition) on 15 December 2026, in particular [the scope of (3.1), printed p. 4](../../../literature/pdf/Ked26.pdf#page=5) and [Lemmas 3.10 and 3.11, printed p. 6](../../../literature/pdf/Ked26.pdf#page=7).
The recurrence is
\[
                     P_n=(X-1)P_{n-1}-X P_{n-2}.
\]
In Lemma 3.10 a nonzero root occurring twice, but not in every term, is asserted to be an algebraic unit.
The footnote at this lemma addresses the [missing restriction in Ked24](../Ked24/Yin_U002.md#ked24-u002).
In Lemma 3.11(a) the hypothesis is that a unit occurs at one index but not at all indices.
The conclusion requires its occurrences to form an entire residue class with modulus greater than one.

<a id="example"></a>
## A monic integral sequence

Take \(P_0=1,\ P_1=X+1\) and use (3.1) thereafter.
Every \(P_n\) is monic integral of degree \(n\), since the second term on the right has degree \(n-1\).
The unit \(-1\) is a root of \(P_1\) only.
Indeed \(b_n=(-1)^n P_n(-1)\) satisfies
\[
           b_0=1,\quad b_1=0,\quad b_n=2b_{n-1}+b_{n-2},
\]
so \(b_n>0\) for all \(n\ge2\).
This disproves (a) under the printed hypotheses.
For this root \(\alpha+\alpha^{-1}-4=-6\), outside the interval \([-2,2]\) used at the start of the proof.
Integrality of that expression follows from the unit hypothesis, but the stated restriction on its conjugates does not.

<a id="use"></a>
## Application boundary

The additional condition that all conjugates of \(\alpha\) lie in \([3-2\sqrt2,3+2\sqrt2]\) would imply the disputed interval restriction directly.
It occurs naturally for a root of a rational polynomial with all its roots in that interval.
Section 3 introduces the recurrence in general, and Remark 3.9 discusses an interval condition in a particular case.
Lemma 3.11 does not impose that condition.
I do not infer a failure of its later uses where an interval condition is available, and have not checked its full classification in (b) with additional assumptions.

For [C345 v938](../../../claims/Yin_C_G0345_v938.md#inputs) two roots lie outside that interval.
A unit quotient there cannot be subjected to the recurrence conclusion of Lemma 3.11 on the basis of its constant term.
The construction uses direct real-part and product calculations.
A search by title, lemma number and correction terms on 15 December 2026 located no published qualification specific to Lemma 3.11(a).
The counterexample above is a direct check of the cited version, without attributing a response to the author.

<a id="nonunit"></a>
## The common-root restriction in Remark 3.12

[Remark 3.12 on printed p. 7](../../../literature/pdf/Ked26.pdf#page=8) says that a nonunit algebraic integer occurs at most once in such a monic sequence.
Lemma 3.10 excludes an element common to every term from its hypotheses.
Multiplying the sequence of [the example above](#example) by \(X-2\) preserves the recurrence and gives monic integer polynomials in every degree starting at one.
The nonunit \(2\) occurs in every term.
Index the first two polynomials at \(1,2\) if their degrees must agree with their indices, as the recurrence is independent of the starting index.
This is the exception flagged by [R1886](../../reviews/Yin_R_G1886_v1.md#finding).
The calculation concerns the occurrence count in the remark alone.
