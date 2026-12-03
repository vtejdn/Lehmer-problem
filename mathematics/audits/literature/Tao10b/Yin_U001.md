---
author: Yin
---

<a id="tao10b-u001"></a>
# A containing coset progression with properness on a prescribed dilation

<a id="properness"></a>
## The enlargement in Definitions A.7 and A.9

In an abelian group \(G\), a symmetric coset progression uses a finite subgroup \(H\), elements \(v_i\in G\) and widths \(N_i\ge1\) for \(1\le i\le r\).
It consists of the elements \(h+\sum n_i v_i\), where \(h\in H\), \(n_i\in\mathbb Z\) and \(|n_i|\le N_i\).
Its rank is \(r\).
For \(t\ge1\), \(t\)-properness requires injectivity of the map from all these labels after increasing the widths to \(tN_i\), including the independently varied label \(h\).
Tao uses boxes centered at zero.
Rank and properness refer to the parameters describing the set as explained in Remark A.8.
Both editions print \(v_i\in\mathbb Z\) in the line after Definition A.7's display.
The ambient group and Definition A.9's sum require \(v_i\in G\), with the integer coefficients \(n_i\) acting by repeated addition. [Inspected editions](readme.md#edition) · [Definitions A.7–A.9, published p. 173](../../../literature/pdf/Tao10b--journal.pdf#page=37)

<a id="proper-progression"></a>
## Theorem A.10 with constant enlargement

Let \(A\) be a finite nonempty subset of an abelian group with \(|A+A|\le K|A|\), \(K\ge1\).
In Theorem A.10 a prescribed function \(F:\mathbb R_{>0}\to\mathbb R_{>0}\) gives a factor \(1\le M\ll_{K,F}1\) and a symmetric \(F(M)\)-proper coset progression containing \(A\), of size \(M|A|\) and rank \(O_K(1)\).
It lies in a \(C\)-fold sum of \(A\cup\{0\}\cup(-A)\), where \(C=O_{K,F}(1)\).
In particular a constant function \(F\equiv p\), \(p\ge1\), gives \(p\)-properness and size \(O_{K,p}(|A|)\) with uniformity in \(A\) and the ambient abelian group.
This use allows the size constant to depend on \(p\).
The theorem takes its starting progression from Theorem 1.2 and invokes a separate rank-reduction lemma each time the desired properness fails.
The source check covers the statement, the definition of doubling and the enlarged-label convention, without an independent audit of those two input proofs. [Doubling convention, published p. 137](../../../literature/pdf/Tao10b--journal.pdf#page=1) · [Theorem A.10, published p. 173](../../../literature/pdf/Tao10b--journal.pdf#page=37) · [Author preprint, p. 31](../../../literature/pdf/Tao10b--arxiv-v2.pdf#page=31)
