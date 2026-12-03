---
author: Yin
---

<a id="sch25-u001"></a>
# Ruzsa's sumset lower bound and integer models for progression-free sets

<a id="sumsets"></a>
## The interval extremal function and the unrestricted sumset

For \(k\ge3\), let \(r_k(N)\) be the maximum size of a subset of \(\{1,\ldots,N\}\) containing no arithmetic progression of length \(k\) with nonzero common difference.
For a nonempty finite \(A\subset\mathbb Z\), the unrestricted sets \(A+A=\{a+b:a,b\in A\}\) and \(A-A=\{a-b:a,b\in A\}\) allow repeated elements.
Write \(s=|A|\).
If \(A\) contains no such progression, Theorem 1 in Schoen's journal article gives
\[
         \min\{|A+A|,|A-A|\}\gg_k s\bigl(s/r_k(s)\bigr)^{1/4}.
\]
The input to \(r_k\) is the cardinality of \(A\), independently of its diameter.
I checked Theorem 1, its attribution to Ruzsa and the interpretation of both signs across the first two pages. [Journal edition, pp. 1–2](../../../literature/pdf/Sch25--publisher.pdf#page=1)

For \(k=3\) Schoen immediately displays the consequence with growth factor \(\exp(c'(\log s)^{1/11})\).
Applying the separately checked Bloom–Sisask estimate to Theorem 1 gives, for sufficiently large \(s\),
\[
          \min\{|A+A|,|A-A|\}\gg s\exp\bigl(c_1(\log s)^{1/9}\bigr)
\]
with an absolute \(c_1>0\), because raising the reciprocal density to the quarter power divides its logarithm by four. [Schoen's printed three-term consequence](../../../literature/pdf/Sch25--publisher.pdf#page=2) · [Bloom–Sisask, Theorem 1](../BS23/Yin_U001.md#bs23-u001)

The source inspected for Ruzsa's theorem is Schoen's restatement.
The 1992 publisher record establishes the original work's identity, and Schoen's reference 9 identifies its pages.
The original 1992 proof has not been inspected here. [Ruzsa's journal record](https://doi.org/10.1007/BF02454387) · [Schoen's references](../../../literature/pdf/Sch25--publisher.pdf#page=9)

<a id="modelling"></a>
## Freiman isomorphisms and the size of the model

For subsets of abelian groups, a Freiman isomorphism of order \(r\) is a bijection that preserves and reflects equality of every two sums of \(r\) elements, including repetitions.
In particular at order two a bijection preserves and reflects nontrivial three-term progressions through \(a+c=b+b\) and distinctness.
For nonempty finite \(A\subset\mathbb Z\) and every prime \(P>2|2A-2A|\), Lemma 5 gives a subset of size at least \(|A|/2\) with an order-two Freiman model in \(\mathbb Z/P\mathbb Z\), and a subset of size at least \(|A|/4\) with an order-two Freiman model in the integer interval \([1,P]\).
I checked the two different fractions and ambient addition laws at the end of §2. [Definition on p. 4](../../../literature/pdf/Sch25--publisher.pdf#page=4) · [Lemma 5 on p. 5](../../../literature/pdf/Sch25--publisher.pdf#page=5)

For the identical summands \(|A+A|\le K|A|\), the specialization of (5) used on p. 5 gives \(|2A-2A|\le K^4|A|\).
Here \(2A=A+A\).
Taking \(2|2A-2A|<P<4|2A-2A|\) by Bertrand's postulate gives \(P<4K^4|A|\).
The printed line before (5) permits a different \(B\) in \(|A+B|\le K|A|\) while the conclusion uses only \(A\).
That broader reading fails already at \(A=\{0,1\}\), \(B=\{0\}\), \(K=1\), since \(|A-A|=3\). [Printed equation (5)](../../../literature/pdf/Sch25--publisher.pdf#page=4)

The identical-summand bound can also be checked directly.
Choose a nonempty \(X\subseteq A\) minimizing \(\kappa=|X+A|/|X|\le K\).
For any finite nonempty \(C\), add the translates \(c+X\) one at a time, and let \(X_c\subseteq X\) consist of the points whose translates are new at step \(c\).
The new contributions from \(c+X+A\) number at most \(|X+A|-|(X\setminus X_c)+A|\le\kappa|X_c|\), since the omitted translates occurred earlier before adding \(A\).
Summing yields \(|C+X+A|\le\kappa|C+X|\), so \(|X+2A|\le\kappa^2|X|\).
Fix a representation \(d=u_d-v_d\) in \(2A-2A\) for each \(d\).
The map \((d,t)\mapsto(u_d+t,v_d+t)\) injects \((2A-2A)\times X\) into \((2A+X)^2\), proving \(|2A-2A|\le\kappa^4|X|\le K^4|A|\).
The sumset theorem and modelling lemma above are used at statement level.
