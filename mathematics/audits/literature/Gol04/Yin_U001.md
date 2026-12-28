---
author: Yin
---

# Signs in two trace formulas for matrices of order two

<a id="signs"></a>
## Realizing a triple and reversing a product

On 28 December 2026 UTC I read both rendered displays in the [second arXiv version](readme.md#edition) of Goldman's exposition.
Here \(x,y,z\) are the traces of \(\xi,\eta,\xi\eta\), respectively.
The two matrices should have determinant one.

In [equation (9), p. 6](../../../literature/pdf/Gol04--arxiv-v2.pdf#page=6), the entries of \(\eta\) off the diagonal are \(\zeta^{-1},\zeta\) in that order, and its diagonal entries are \(0,y\).
This gives determinant \(-1\).
With the first matrix as printed the product has trace \(\zeta^{-1}-\zeta\), whereas the prescribed value is \(\zeta^{-1}+\zeta\).
Negating the lower left entry restores both required identities, as in the [direct multiplication](../../../claims/Yin_C_G0952_v1.md#input).

In the converse direction of [Lemma 5, p. 9](../../../literature/pdf/Gol04--arxiv-v2.pdf#page=9), the displayed expression for \(\eta\xi\) uses \(-x\eta\).
Taking \(\xi=\eta=I\) gives \(-3I\) on that right-hand side and \(I\) on the left.
Polarizing Cayley–Hamilton gives instead
\[
                \eta\xi=(z-xy)I+y\xi+x\eta-\xi\eta .
\]
Indeed, subtract the identities for \(\xi,\eta\) from the identity for \(\xi+\eta\) and use \(\det(\xi+\eta)-\det\xi-\det\eta=xy-z\), by expansion in the entries.
This verifies the required membership in the span used in that step.

Both findings are local errors in displayed identities.
They leave the commutator formula in [equation (8), p. 5](../../../literature/pdf/Gol04--arxiv-v2.pdf#page=5) and the statement of Lemma 5 intact.
The local [calculation with a diagonalizable generator having distinct eigenvalues](../../../claims/Yin_C_G0952_v1.md#input) proves the criterion at the scope used here.
I did not check the complete proof of the lemma, the rest of the exposition, other editions or any separate errata.
There is no author confirmation of these local findings.
