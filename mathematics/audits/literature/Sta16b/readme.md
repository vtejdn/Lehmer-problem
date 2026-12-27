# Richard P. Stanley, Smith normal form in combinatorics

<a id="overview"></a>
## Unaudited discovery overview

This overview uses the opening on pp. 1–2 and the basic properties on pp. 2–3 of [arXiv:1602.00166v2](https://arxiv.org/abs/1602.00166v2).
The survey studies diagonal forms of matrices over rings, focusing on the divisibility of successive diagonal entries in Smith normal form.
The introduction connects the invariant factors with the critical group of a graph, random integer matrices and examples from symmetric functions and hyperplane arrangements.
Theorem 2.1 gives ring conditions for existence and uniqueness.
Theorem 2.3 describes the quotient by the rows in the square case used here.
Theorem 2.4 recovers the successive products of the entries as determinantal divisors, with the sketch reducing the gcd of minors to a diagonal calculation by exterior powers.

<a id="smith"></a>
## Yin’s attribution for integer matrices

On 27 December 2026 UTC I checked the rendered [p. 2, Theorem 2.1 (4)](../../../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) and [p. 3, Theorems 2.3 and 2.4](../../../literature/pdf/Sta16b--arxiv-v2.pdf#page=3) for Sheng Yin.
The [preprint](https://arxiv.org/abs/1602.00166v2) has an arXiv stamp of 2 April 2016 and an internal date of 5 April on the first page.
The 17-page file has SHA-256 `daf9fa712682072d2766c55973c6b62d2b1bc599da3e14345e5a0f1b79e3c623`.
The [journal article](https://doi.org/10.1016/j.jcta.2016.06.013) uses different pagination.
The two editions were not collated.

For [C933 v190](../../../claims/Yin_C_G0933_v190.md#blocks) the ring is \(\mathbb Z\), a principal ideal domain.
A square matrix therefore has a Smith form.
Take nonnegative diagonal entries, so that the product through the \(j\)-th entry equals the nonnegative gcd of all \(j\)-rowed minors, including the convention of zero for an all-zero list.
In Theorem 2.4 the final letter \(A\) in the gcd clause refers to the matrix denoted by \(M\) earlier in the statement, as also indicated by the proof sketch.
The comparison with [neighboring permutations](../../../claims/Yin_C_G0933_v190.md#swaps) uses the last two entries.
The local proof gives the diagonal reduction, the minor calculation and the action on the torus.
This check supplies attribution for the square integer case only.
It makes no use of a general rectangular quotient formula and does not audit the survey or its cited proofs.
