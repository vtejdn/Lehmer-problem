# JH26 · Decidability of the Skolem Problem for Integer Linear Recurrence Sequences

<a id="overview"></a>
## Unaudited discovery overview

Wenjie Jian and Kun He label their [public preprint arXiv:2612.20482v1](../../../literature/pdf/JH26--arxiv-v1.pdf) a research draft dated 13 December 2026.
The [searchable contents](../../../literature/contents/JH26--arxiv-v1.md) map printed pages to PDF positions.

### Zero sets and proof search

Theorem 1.1 and Corollary 1.2 (p. 1) claim a uniform algorithm for the Skolem problem.
For an integer linear recurrence of arbitrary order with integer initial values and nonzero characteristic roots, it computes all zero indices as a finite union of arithmetic progressions and a finite exceptional set.
Page 1 also treats zero roots and rational data.

Lemma 2.1 (pp. 2–3) groups roots with root-of-unity quotients on residue classes, retaining polynomial factors for repeated roots in (2.1).
An empty sum gives a whole progression.
For each remaining branch \(\sum_i P_i(m)\beta_i^m\) with pairwise nontorsion base quotients, Algorithm 1 (p. 6) searches for a proof of eventual nonvanishing (2.2), then tests the finite prefix.
Theorem 2.5 (pp. 5–6) uses consistency to justify the cutoff and exclusion of infinite zeros in countably saturated models to justify termination.

### The small-height field and small prime support

Definition 2.3 (pp. 3–4) formulates property S at every infinite scale \(H\) in every countably saturated model of the chosen theory.
The external fields \(k\subset L\) consist of internal rationals of heights \(o(H)\) and \(O(H)\), respectively, with \(h(a/b)=\log\max(|a|,|b|)\) in lowest terms and natural logarithms.
For a standard finite Galois extension \(K/\mathbb Q\), let \(k'\) be the relative algebraic closure of \(k\) in \({}^{\ast}K\).
Take a standard finite list of nonzero \(y_i\in{}^{\ast}K\) with rational power-basis coordinates in \(L\).
Assume each is a unit at every internal extension of each finite place outside an internally finite set \(S_0\) containing infinity with \(\sum_{p\in S_0,\,p<\infty}\log p=o(H)\).
Property S asserts linear independence over \(k'\) if \(y_i/y_j\notin k'\) whenever \(i\ne j\).

At a hypothetical infinite zero \(N\), the authors take \(H=N\), so \(\log N=o(N)\) puts the evaluated polynomial factors in \(k'\).
Lemma 2.4 (pp. 4–5) states that \(\alpha^N\) is transcendental over \(k\) for standard nontorsion \(\alpha\in K^\times\).
The authors apply this to quotients of bases, using a conjugate bound that depends on the degree of \(\alpha\).

### From tensor comparison to independence

The draft links failure of the four-terminal crossing rule (Definition 3.1 and Lemma 3.2, p. 7) to a modular Euclidean plane and an obstruction to simultaneous local approximations of rational tensor powers (Theorems 4.6 and 5.1, pp. 16–17).
Definition 6.1 and Theorem 6.2 (pp. 24–25) describe forbidden integer matrices with one center per auxiliary prime.
Theorem 7.1 and Lemma 7.2 (pp. 33–34) treat congruence transport using jets on truncated Witt vectors.

Theorem 8.1 (p. 43) claims that a sufficient computably enumerable family of true matrix obstructions yields a consistent computably enumerable extension of ZC (ZFC without Replacement) with property S.
The joint count (8.1) concerns a standard finite family of algebraically independent \(y_i\in L\) over \(k\), each with a standard finite set of \(D_i\ge2\) marks in \(\mathbb P^1(k)\).
It bounds \(\sum_i(D_i-2)h(y_i)\) by the sum of \(\log p\) over primes where some point reduces to one of its marks, plus \(o(H)\), counting each prime once across all lines.
Sections 8.8–8.11 (pp. 52–58) use the logarithmic Jacobian estimate (8.8) and the product formula to put ratios of maximal minors in \(k'\), then differentiate a relation of minimal support.

Section 9 (pp. 58–59, Table 1) fixes the axiom enumerator across inputs while allowing the field, branches and cutoffs to depend on the recurrence.
The draft leaves direct bounds from the power-basis data and control of proof length open.

### Reading scope

The reading covered the front matter, §§1–2 and 9, selected definitions and theorem statements in §§3–7, and the small-support statement, selected counting steps and logarithmic differentials in §8.
Rendered checks included the title and contents, pp. 1–6, the crossing statement on p. 7, pp. 16–17, 24–25, 33–34, 43, 52 and 57–59.
This overview reports the authors’ claims without auditing the proofs or dependencies.
No accompanying code was inspected, including the Lean input attributed to OpenAI in Lemma 3.2.
