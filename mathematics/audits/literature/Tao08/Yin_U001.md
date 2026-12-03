---
author: Yin
---

<a id="tao08-u001"></a>
<a id="energy"></a>
# Large multiplicative energy gives a dense subset with bounded doubling

For finite nonempty subsets \(A,B\) of a discrete group, use counting measure.
Definition 4.1 and Remark 4.2 identify \(E(A,B)\) with the number of ordered pairs in \(A\times B\) having the same product as a second ordered pair.
Definition 3.8 uses a symmetric set \(H\) with \(HH\subseteq XH\) for a symmetric \(X\subseteq H^2\) of size at most the approximation parameter.
In particular \(|HH|\le |X||H|\). [Inspected edition](readme.md#edition) · [Definition 3.8](../../../literature/pdf/Tao08--arxiv-v3.pdf#page=7) · [Definition 4.1 and equation (5)](../../../literature/pdf/Tao08--arxiv-v3.pdf#page=9)

Apply Theorem 5.4, (i) to (iv), with both inputs a nonempty finite set \(S\) in an abelian group.
If \(E(S,S)\ge\delta |S|^3\), then there is a set \(H\) of size \(O_\delta(|S|)\) as above, with \(|X|=O_\delta(1)\), and there is a translate \(xH\) such that \(B=S\cap xH\) has size at least \(c_\delta |S|\) for a positive \(c_\delta\).
Since \(BB\subseteq x^2HH\), this particular \(B\) has \(|BB|=O_\delta(|B|)\).
These bounds are uniform in the finite group and \(S\).
More precisely the losses in Theorem 5.4 are polynomial in \(\delta^{-1}\), by the \(K^{O(1)}\) constants in both statements with \(K=\max(2,\delta^{-1})\).
Thus one can take \(|B|\ge c\delta^C |S|\) and \(|BB|\le C\delta^{-C}|B|\) with absolute positive constants.
The counting-measure statement also applies to a finite set in an infinite discrete group.
The extraction does not assert invariance of \(B\) under an automorphism preserving \(S\).
The inspection covers the definitions and the implication stated in the corrected author edition. [Theorem 5.4](../../../literature/pdf/Tao08--arxiv-v3.pdf#page=17)
