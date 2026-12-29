---
author: Yin
---

# Reduction of a finite matrix group modulo three

<a id="con26c-u002"></a>
## Passages inspected

On 29 December 2026 UTC the reviewer of C977 v3 reported a problem with one norm identity in the [nine-page edition](readme.md).
I checked the reduction argument on [pp. 4–5](../../../literature/pdf/Con26c.pdf#page=4) in the proof of Theorem 3.1 and the statement and proof instruction for [Theorem B.2 on p. 9](../../../literature/pdf/Con26c.pdf#page=9).
This reading concerns the injection used in the proof of the bound attributed there to Minkowski.
I did not audit the rest of that bound, the historical attribution or the entire appendix.

<a id="reduction"></a>
## The reduction argument and the scope of the norm identity

With the matrix norm \(\|X\|_p=\max_{i,j}|x_{ij}|_p\), the inference in the first paragraph of [p. 5](../../../literature/pdf/Con26c.pdf#page=5) giving equality in the ultrametric inequality for \(X\pm Y\) when \(X\ne Y\) is false.
For the plus sign take \(X=I,\ Y=-I\) over \(\mathbb Q_3\).
The matrices differ and each has norm one, while the sum has norm zero.
Unequal **norms** suffice for equality, by applying the ultrametric inequality again to recover the term of larger norm.

The required injection of a finite subgroup of \(\operatorname{GL}_r(\mathbb Z)\) into \(\operatorname{GL}_r(\mathbb F_3)\) remains valid.
All entries and inverse entries are integral at three, so the reduction considered in that proof applies with \(p_0=2,\ p=3\).
For \(B=I+X,\ \|X\|_3\le1/3\), Theorem B.2 asserts
\[
                       \|B^m-I\|_3=|m|_3\|X\|_3\qquad (m\ge1).
\]
Indeed, if \(X\ne0\), for each \(2\le l\le m\) the norm of the term of order \(l\) is at most
\[
              |m|_3\|X\|_3\,3^{v_3(l)-(l-1)}
                    < |m|_3\|X\|_3
\]
by \(\binom ml=(m/l)\binom{m-1}{l-1}\), submultiplicativity and \(3^{l-1}>l\).
Thus the linear term has strictly larger norm than the sum of the others.
An element in the kernel of reduction with \(B^m=I\) must have \(X=0\).
I accept this specific reduction step.
The issue with the separate sentence on p. 5 does not affect the cyclicity statements used in [U001](Yin_U001.md#con26c-u001).
