# Independent sets and feedback vertex sets

<a id="overview"></a>
## Unaudited discovery overview

Gruber studies large induced acyclic subgraphs of finite digraphs without loops.
Their complements are feedback vertex sets.
Section 2 gives the Turán and Caro–Wei lower bounds for independent sets in undirected graphs.
For digraphs the greedy algorithm in Lemma 3 and Theorem 4 repeatedly selects a vertex of minimum outdegree, deleting it and its out-neighbors.
The order of selection excludes cycles among the chosen vertices.
The theorem bounds the size of this acyclic set from below by the sum of the reciprocals of one plus each outdegree.
Corollary 5 uses the average outdegree.

<a id="edition"></a>
## Yin's edition and use

On 29 December 2026 UTC I read the abstract, introduction, [preliminaries on p. 2](../../../literature/pdf/Gru11--arxiv-v2.pdf#page=2) and selected parts of the greedy argument on pp. 3–4 in [arXiv version 2](https://arxiv.org/abs/1101.1291v2).
The arXiv identifier dates this version to 3 February 2011.
The PDF also has a later typesetting date on its first page.
Section 2, Theorems 2 and 1 supply a secondary reference for the degree sequence and average degree estimates for simple undirected graphs.
The [selection of distinct columns](../../../claims/Yin_C_G0933_v216.md#columns) proves the needed estimates directly.
I did not check the original references or audit the directed graph argument.
