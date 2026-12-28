---
author: Yin
---

# Expansion of an isometry from a diagonal block

<a id="compression"></a>
## The hyperbolic cosine-sine decomposition

Take \(J=\operatorname{diag}(I_p,-I_q)\) with \(1\le p\le q\) and a real matrix \(Q\) satisfying \(Q^\top JQ=J\).
Let \(c_1,\ldots,c_p\) be the singular values of the upper left block of size \(p\).
Then \(c_i\ge1\).
The singular values of \(Q\) are the pairs
\[
             c_i\pm\sqrt{c_i^2-1}\qquad(1\le i\le p)
\]
together with \(q-p\) additional ones.
Thus the sum of the positive logarithms is \(\sum_i\operatorname{arcosh}c_i\).
The same statement holds on changing \(J\) to \(-J\), since the equation for \(Q\) is unchanged.

I accept [Theorem 3.2 in the Manchester copy](../../../literature/pdf/Hig03--mims-2006-69.pdf#page=7) and the [singular value calculation (3.3)](../../../literature/pdf/Hig03--mims-2006-69.pdf#page=8) in [the recorded edition](readme.md#edition).
In (3.2) the left and right changes of orthonormal basis are block diagonal, so the first diagonal block becomes the diagonal matrix of \(c_i\).
The remaining two-by-two blocks have equal diagonal entries \(c_i\) and equal off-diagonal entries \(-s_i\) with \(0\le s_i<c_i\) and \(c_i^2-s_i^2=1\).
This gives the displayed pairs.
I read the statement, its reduction via the exchange operator and the derivation of the singular values.
I did not audit the input theorems on the exchange operator and the ordinary cosine-sine decomposition.
