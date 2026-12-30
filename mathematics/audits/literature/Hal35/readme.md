# P. Hall, On Representatives of Subsets

<a id="overview"></a>
## Unaudited discovery overview

The [January 1935 journal article](https://doi.org/10.1112/jlms/s1-10.37.26) concerns systems of distinct representatives, also called the marriage problem.
Theorem 1 on p. 27 gives the union criterion for a finite indexed family of sets.
The lemma on pp. 27–28 studies the representatives appearing in every solution by tracing possible replacements.
Induction on the number of sets concludes on p. 29.
Theorems 2 and 3 on pp. 29–30 apply the criterion to representatives from different classes and to two partitions of one set.
This overview uses the opening, theorem statements and proof outline in the five-page scan.

<a id="representatives"></a>
## Yin’s inspection of the finite matching criterion

On 30 December 2026 UTC I read the [definition on printed p. 26](../../../literature/pdf/Hal35.pdf#page=1) and [Theorem 1 on printed p. 27](../../../literature/pdf/Hal35.pdf#page=2) for Sheng Yin.
I checked the statement against the rendered pages because the searchable text corrupts some symbols.
The [scan](../../../literature/pdf/Hal35.pdf) covers pp. 26–30, with the next article beginning on the last page.
Its SHA-256 is `4392b7c4f78889ff12d9da420bd77482aa9a3f3f7c7f3ba7f304b715cf8a8794`.

For a finite family \(T_i\) indexed by \(1\le i\le m\), representatives \(a_i\in T_i\) can be chosen pairwise distinct if the union over every set of \(k\) indices contains at least \(k\) elements, for \(1\le k\le m\).
Two indices may have identical sets.
Necessity follows by counting the chosen elements, as noted immediately before the theorem.

In [C979 v8](../../../claims/Yin_C_G0979_v8.md#matching) the indices are the designated poles and each \(T_i\) consists of the permitted zeros within the specified distance.
The argument verifies the condition separately for every subset and proves the finite matching step by an alternating path.
This citation attributes the criterion.
I did not audit the original proof or use it to obtain the contour bound.
