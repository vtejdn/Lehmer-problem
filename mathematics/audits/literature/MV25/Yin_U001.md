---
author: Yin
---

# Turán’s second main theorem for power sums

<a id="mv25-u001"></a>
## A large power sum in a specified window

In [equation (K.1), printed p. 345, PDF p. 353](../../../literature/pdf/MV25.pdf#page=353), Montgomery and Vaughan put \(S_h=\sum_{n=1}^N a_n z_n^h\) for complex \(a_n,z_n\) and nonnegative integer \(h\).
In [Theorem K.3, printed p. 350, PDF p. 358](../../../literature/pdf/MV25.pdf#page=358), order the moduli as \(1=|z_1|\ge|z_2|\ge\cdots\ge|z_N|\).
For integers \(N\ge1\) and \(M\ge0\), some integer \(h\in[M+1,M+N]\) satisfies
\[
 \left|S_h\right|\ \ge\
  2\left(\frac{N}{8e(M+N)}\right)^N
   \min_{1\le J\le N}\left|\sum_{n=1}^{J} a_n\right|.
\]
The absolute value encloses the full partial sum of the coefficients.
For unit coefficients \(a_n=1\) this minimum is one, including when nodes are repeated.
The statement imposes no distinctness requirement, and the [beginning of the proof on printed p. 351, PDF p. 359](../../../literature/pdf/MV25.pdf#page=359) makes the reduction to distinct nodes explicit.
For this unit-coefficient use, one can also approximate repeated nonzero nodes by distinct arguments at the same modulus and replace any zero nodes by distinct arbitrarily small ones, maintaining the modulus order.
Some \(h\) recurs along a subsequence because the window is finite, and continuity then preserves the inequality with the original \(N\).

Corollary K.4 on the same printed page as K.3 scales the lower bound by \((\max_n |z_n|)^h\) for unnormalized nodes.
For arbitrary coefficients the partial-sum factor must be retained and can vanish.
This inspection adopts the normalized theorem at statement and application scope, including its convention for repetitions; the chapter’s proof is not independently audited here.
