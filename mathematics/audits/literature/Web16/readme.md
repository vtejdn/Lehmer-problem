# Peter Webb, A Course in Finite Group Representation Theory

<a id="overview"></a>
## Unaudited discovery overview of finite group representations

The [author’s text](../../../literature/pdf/Web16--author.pdf#page=1) is dated February 23, 2016.
This overview draws on the [preface](../../../literature/pdf/Web16--author.pdf#page=2) (pp. i–iii), the [searchable contents](../../../literature/contents/Web16--author.md), the [opening of §1.1](../../../literature/pdf/Web16--author.pdf#page=8) and the two Chapter 4 passages below.
Webb studies actions of finite groups on modules over commutative rings with identity.
Chapters 1–5 cover semisimplicity, complex characters, orthogonality, induction and restriction.
Chapters 6–12 treat modular representations, projective modules, splitting fields, Brauer characters, indecomposable modules and blocks.
The preface explains how discrete valuation rings connect characteristic zero with reduction modulo a prime.

In [Example 4.3.4](../../../literature/pdf/Web16--author.pdf#page=63) (p. 56, PDF p. 63), a finite group permutes a finite basis.
The trace of each permutation matrix counts its fixed basis vectors, so the complex permutation character counts fixed points.
For the orbit-counting lemma, also called the Cauchy–Frobenius lemma or Burnside’s lemma, see [Chapter 4, Exercise 17](#orbit-count).
Burnside’s \(p^a q^b\) theorem has a separate entry in §3.7.

<a id="orbit-count"></a>
## Yin’s attribution for the signed rotation count in C937 v1

A Codex agent for Sheng Yin checked the rendered text of Example 4.3.4 and [§4.7, Exercise 17](../../../literature/pdf/Web16--author.pdf#page=78) (p. 71, PDF p. 78) at 2026-12-26T08:35 UTC.
For a finite group \(G\) acting on a finite set \(\Omega\), the exercise states
\[
 |G\backslash\Omega|=\frac{1}{|G|}\sum_{g\in G}|\Omega^{\langle g\rangle}|.
\]
It asks the reader to identify both sides with the inner product of the trivial and permutation characters.

In [C937 v1](../../../claims/Yin_C_G0937_v1.md#averaging), take \(G\) to be the cyclic group of order \(b\) acting by rotation on the set \(\Omega\) of all length-\(b\) words over the given finite alphabet.
Rotation preserves the signed monomial weight \(w(x)\) of each word \(x\).
Applying the exercise to each set of words of a given weight, multiplying by that weight and summing gives
\[
 \sum_{g\in G}\ \sum_{x\in\Omega:\,gx=x}w(x)
 =\sum_{x\in\Omega}|G_x|w(x)
 =b\sum_{O\in G\backslash\Omega}w(x_O),
 \qquad x_O\in O .
\]
The middle sum counts each word once per element of its stabilizer \(G_x\).
By [Hungerford, Theorem II.4.3](../../../literature/pdf/Hun74.pdf#page=115) (p. 89, PDF p. 115), an orbit of size \(h\) has stabilizers of size \(b/h\).
Thus the orbit contributes \(h(b/h)w(x_O)=b w(x_O)\), including when the monomial has negative sign.

Webb supplies the unweighted statement and a proof hint.
C937 gives the double count directly and evaluates the fixed words cycle by cycle.
For a rotation of order \(d\mid b\), each cycle has odd length \(d\) because \(b=3\cdot5^k\).
A letter of weight \(\epsilon z^j\), with \(\epsilon=\pm1\), contributes \(\epsilon z^{dj}\) on such a cycle.
Since \(A(z)\) is the sum of the letter weights, the independent choices on the \(b/d\) cycles give the factor \(A(z^d)^{b/d}\).
This comparison records attribution only, without an independent review of C937 or a claim of historical priority.
