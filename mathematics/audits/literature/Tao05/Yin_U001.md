---
author: Yin
---

# All square minors for a prime Fourier matrix

<a id="tao05-u001"></a>
## The matrix statement and the sign in the differentiation

On 29 December 2026 UTC I read Lemmas 1.2 and 1.3 and their proofs on [pp. 3–4 of the preprint](../../../literature/pdf/Tao05--arxiv-v6.pdf#page=3), with a visual check of both pages in [version 6](readme.md#edition).
Tao attributes the matrix statement to Chebotarëv.
I have not checked the historical attribution against the earlier literature or compared the journal version.

For a prime \(p\) put \(\zeta=e^{2\pi i/p}\).
For any \(1\le n\le p\), let \(x_j\) be distinct residues modulo \(p\), and \(\xi_k\) also distinct residues, with \(1\le j,k\le n\).
Lemma 1.3 states that \((\zeta^{x_j\xi_k})\) has nonzero determinant.
Replacing \(\zeta\) by any primitive \(p\)-th root permutes the possible sets of columns.
The statement does not extend to unrestricted square minors of a Fourier matrix of composite size.
For size \(ab\) with \(a,b>1\), rows \(0,a\) and columns \(0,b\) give four ones.

For the proof use representatives \(0\le \xi_k<p\).
The alternant \(D=\det(z_j^{\xi_k})\) has each difference \(z_j-z_{j'}\) for \(j<j'\) as a factor.
The product divides \(D\) in the integer polynomial ring since the factors are pairwise nonassociate and prime by substitution.
Denote the quotient by \(P\), using the order in (2) on p. 3.
If \(P\) vanished at \(z_j=\zeta^{x_j}\), then \(p\) would divide \(P(1,\ldots,1)\) by Lemma 1.2.
Indeed substitution into \(P(t^{x_1},\ldots,t^{x_n})\) with nonnegative representatives and reduction modulo \(t^p-1\) preserves the evaluations at \(\zeta\) and \(1\).
The remainder vanishing at \(\zeta\) would be an integer multiple of \(1+t+\cdots+t^{p-1}\), which takes value \(p\) at \(1\).
Here one uses its irreducibility, also immediate by Eisenstein after translation by one.

There is a sign slip in the evaluation following (3) on [p. 4](../../../literature/pdf/Tao05--arxiv-v6.pdf#page=4).
For \(n=2,\ (\xi_1,\xi_2)=(0,1)\), one has \(D=z_2-z_1\) and \(P=-1\) in (2).
The derivative in (3) at both variables equal to one is \(1\).
For general \(n\), (3) applies \(j-1\) Euler derivatives in \(z_j\) to \(D\) before evaluation.
Every difference must be differentiated once, leaving no derivative for the quotient.
Starting with \(j=n\) and proceeding downwards, one must use the \(j-1\) derivatives on the factors \(z_i-z_j\) with \(i<j\), with \((j-1)!\) choices and sign \((-1)^{j-1}\).
Thus the value is
\[
 (-1)^{n(n-1)/2}\left(\prod_{j=1}^n(j-1)!\right)P(1,\ldots,1).
\]
Differentiation by rows also gives the Vandermonde determinant on the \(\xi_k\), a unit modulo \(p\).
Consequently \(P(1,\ldots,1)\) is nonzero modulo \(p\), and the missing sign has no bearing on the matrix statement.
This check concerns only the two lemmas and assumes the elementary cyclotomic irreducibility criterion.
I did not inspect the rest of the proof of the uncertainty principle, a companion formalization or a separate errata list.
