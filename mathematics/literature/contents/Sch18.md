# Probability and Algorithms

Leonard J. Schulman, Caltech CS150, Fall 2018.
This transcribes the supplied list on [PDF pages 4–7](../pdf/Sch18.pdf#page=4), with line wraps joined and ligatures and mathematical type normalized.
The numbers in the table are printed page labels, one less than the PDF sequence positions.

| Section | Title | Page |
| --- | --- | --- |
| 1 | Some basic probability theory | 7 |
| 1.1 | Lecture 1 (3/Oct): Appetizers | 7 |
| 1.2 | Lecture 2 (5/Oct) Some basics | 9 |
| 1.2.1 | Measure | 9 |
| 1.2.2 | Measurable functions, random variables and events | 10 |
| 1.3 | Lecture 3 (8/Oct): Linearity of expectation, union bound, existence theorems | 13 |
| 1.3.1 | Countable additivity | 13 |
| 1.3.2 | Coupon collector | 13 |
| 1.3.3 | Application: the probabilistic method | 14 |
| 1.3.4 | Union bound | 14 |
| 1.3.5 | Using the union bound in the probabilistic method: Ramsey theory | 15 |
| 1.4 | Lecture 4 (10/Oct): Upper and lower bounds | 17 |
| 1.4.1 | Bonferroni inequalities | 17 |
| 1.4.2 | Tail events: Borel-Cantelli | 18 |
| 1.4.3 | B-C II: a partial converse to B-C I | 19 |
| 1.5 | Lecture 5 (12/Oct): More on tail events: Kolmogorov 0-1, random walk | 20 |
| 1.6 | Lecture 6 (15/Oct): More probabilistic method | 23 |
| 1.6.1 | Markov inequality (the simplest tail bound) | 23 |
| 1.6.2 | Variance and the Chebyshev inequality: a second tail bound | 23 |
| 1.6.3 | Power mean inequality | 23 |
| 1.6.4 | Large girth and large chromatic number; the deletion method | 24 |
| 1.7 | Lecture 7 (17/Oct): FKG inequality | 26 |
| 1.8 | Lecture 8 (19/Oct) Part I: Achieving expectation in MAX-3SAT | 29 |
| 1.8.1 | Another appetizer | 29 |
| 1.8.2 | MAX-3SAT | 29 |
| 1.8.3 | Derandomization by the method of conditional expectations | 29 |
| 2 | Algebraic Fingerprinting | 32 |
| 2.1 | Lecture 8 (19/Oct) Part II: Fingerprinting with Linear Algebra | 32 |
| 2.1.1 | Polytime Complexity Classes Allowing Randomization | 32 |
| 2.1.2 | Verifying Matrix Multiplication | 33 |
| 2.2 | Lecture 9 (22/Oct): Fingerprinting with Linear Algebra | 35 |
| 2.2.1 | Verifying Associativity | 35 |
| 2.3 | Lecture 10 (24/Oct): Perfect matchings, polynomial identity testing | 37 |
| 2.3.1 | Matchings | 37 |
| 2.3.2 | Bipartite perfect matching: deciding existence | 37 |
| 2.3.3 | Polynomial identity testing | 39 |
| 2.4 | Lecture 11 (26/Oct): Perfect matchings in general graphs. Parallel computation. Isolating lemma | 41 |
| 2.4.1 | Deciding existence of a perfect matching in a graph | 41 |
| 2.4.2 | Parallel computation | 42 |
| 2.4.3 | Sequential and parallel linear algebra | 42 |
| 2.4.4 | Finding perfect matchings in general graphs. The isolating lemma | 43 |
| 2.5 | Lecture 12 (29/Oct.): Isolating lemma, finding a perfect matching in parallel | 44 |
| 2.5.1 | Proof of the isolating lemma | 44 |
| 2.5.2 | Finding a perfect matching, in RNC | 44 |
| 3 | Concentration of Measure | 47 |
| 3.1 | Lecture 13 (31/Oct): Independent rvs, Chernoff bound, applications | 47 |
| 3.1.1 | Independent rvs | 47 |
| 3.1.2 | Chernoff bound for uniform Bernoulli rvs (symmetric random walk) | 47 |
| 3.1.3 | Application: set discrepancy | 49 |
| 3.1.4 | Entropy and Kullback-Liebler divergence | 50 |
| 3.2 | Lecture 14 (2/Nov): Stronger Chernoff bound, applications | 51 |
| 3.2.1 | Chernoff bound using divergence; robustness of BPP | 51 |
| 3.2.2 | Balls and bins | 52 |
| 3.2.3 | Preview of Shannon’s coding theorem | 53 |
| 3.3 | Lecture 15 (5/Nov): Application of large deviation bounds: Shannon’s coding theorem. Central limit theorem | 55 |
| 3.3.1 | Shannon’s block coding theorem. A probabilistic existence argument | 55 |
| 3.3.2 | Central limit theorem | 57 |
| 3.4 | Lecture 16 (7/Nov): Application of CLT to Gale-Berlekamp. Khintchine-Kahane. Moment generating functions | 58 |
| 3.4.1 | Gale-Berlekamp game | 58 |
| 3.4.2 | Moment generating functions, Chernoff bound for general distributions | 59 |
| 3.5 | Lecture 17 (9/Nov): Johnson-Lindenstrauss embedding \(\ell_2\)→ \(\ell_2\) | 62 |
| 3.5.1 | Normed spaces | 63 |
| 3.5.2 | JL: the original method | 64 |
| 3.5.3 | JL: a similar, and easier to analyze, method | 66 |
| 3.6 | Lecture 18 (12/Nov): cont. JL embedding; Bourgain embedding | 67 |
| 3.6.1 | cont. JL | 67 |
| 3.6.2 | Bourgain embedding X→ \(L^p\), p≥ 1 | 69 |
| 3.6.3 | Embedding into \(L^1\) | 70 |
| 3.7 | Lecture 19 (14/Nov): cont. Bourgain embedding | 71 |
| 3.7.1 | cont. Bourgain embedding: \(L^1\) | 71 |
| 3.7.2 | Embedding into any \(L^p\), p≥ 1 | 73 |
| 3.7.3 | Aside: Hölder’s inequality | 73 |
| 4 | Limited independence | 74 |
| 4.1 | Lecture 20 (16/Nov): Pairwise independence, Shannon coding theorem again, second moment inequality | 74 |
| 4.1.1 | Improved proof of Shannon’s coding theorem using linear codes | 74 |
| 4.1.2 | Pairwise independence and the second-moment inequality | 76 |
| 4.2 | Lecture 21 (19/Nov): G(n, p) thresholds | 78 |
| 4.2.1 | Threshold for H as a subgraph in G(n, p) | 78 |
| 4.2.2 | Most pairs independent: threshold for K4 in G(n, p) | 78 |
| 4.3 | Lecture 22 (21/Nov): Concentration of the number of prime factors; begin Khintchine-Kahane for 4-wise independence | 80 |
| 4.3.1 | 4-wise independent random walk | 83 |
| 4.4 | Lecture 23 (26/Nov): Cont. Khintchine-Kahane for 4-wise independence; begin MIS in NC | 84 |
| 4.4.1 | Paley-Zygmund: solution through an in-probability bound | 84 |
| 4.4.2 | Berger: a direct expectation bound | 85 |
| 4.4.3 | cont. proof of Theorem 73 | 86 |
| 4.4.4 | Maximal Independent Set in NC | 86 |
| 4.5 | Lecture 24 (28/Nov): Cont. MIS, begin derandomization from small sample spaces | 89 |
| 4.5.1 | Cont. MIS | 89 |
| 4.5.2 | Descent Processes | 90 |
| 4.5.3 | Cont. MIS | 90 |
| 4.5.4 | Begin derandomization from small sample spaces | 91 |
| 4.6 | Lecture 25 (30/Nov): Limited linear independence, limited statistical independence, error correcting codes | 92 |
| 4.6.1 | Generator matrix and parity check matrix | 92 |
| 4.6.2 | Constructing C from M | 93 |
| 4.6.3 | Proof of Thm (87) Part (1): Upper bound on the size of k-wise independent sample spaces | 94 |
| 4.6.4 | Back to Gale-Berlekamp | 95 |
| 4.6.5 | Back to MIS | 95 |
| 5 | Lovász local lemma | 96 |
| 5.1 | Lecture 26 (3/Dec): The Lovász local lemma | 96 |
| 5.2 | Lecture 27 (5/Dec): Applications and further versions of the local lemma | 100 |
| 5.2.1 | Graph Ramsey lower bound | 100 |
| 5.2.2 | van der Waerden lower bound | 100 |
| 5.2.3 | Heterogeneous events and infinite dependency graphs | 101 |
| 5.3 | Lecture 28 (7/Dec): Moser-Tardos branching process algorithm for the local lemma | 103 |
|  | Bibliography | 106 |
