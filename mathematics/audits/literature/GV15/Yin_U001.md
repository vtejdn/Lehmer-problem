---
author: Yin
---

<a id="gv15-u001"></a>
# The expansive class and the signed endpoint in the Bertin–Boyd certificate

<a id="expansive-class"></a>
## The class \(A_q\)

For an integer \(q\ge2\), take a monic integral polynomial \(P\) with every root strictly outside the unit disk and \(|P(0)|=q\).
With \(P^*(z)=z^{\deg P}P(1/z)\) and \(\epsilon=-\operatorname{sgn}P(0)\), the Salem numbers arising as exterior roots of \(zP(z)+\epsilon P^*(z)\) form \(A_q\).
The sign permits both positive and negative constant terms.
The authors' local density conjecture asserts that for each \(c>1\) the Salem numbers in \([1,c]\) belong to the union of the classes \(A_q\) for \(2\le q\le M\), with \(M\) allowed to depend on \(c\). [Journal edition](readme.md#edition) · [Definition on p. 775](../../../literature/pdf/GV15--journal.pdf#page=8) · [Conjecture on p. 777](../../../literature/pdf/GV15--journal.pdf#page=10)

On p. 777 the authors credit Boyd and the 1989 Bertin–Pathiaux-Delefosse monograph [4] with studying small Salem numbers in the classes \(A_q\) on intervals.
Their account does not specify a gap for all of \(A_2\) in that monograph.
Bertin's earlier exposé supplies a separate [fixed-class limit-point statement](../Ber86/Yin_U001.md#fixed-classes). [Historical attribution, p. 777](../../../literature/pdf/GV15--journal.pdf#page=10) · [Queen's series, no. 81](https://guides.library.queensu.ca/math/qppam)

<a id="interlacing"></a>
## Theorem 2.1 and the root at minus one

Let \(T\) be the minimal polynomial of a Salem number \(\theta\).
Theorem 2.1 characterizes \(\theta\in A_q\) by the existence of a squarefree product \(K\) of monic cyclotomic polynomials, \(K(1)\ne0\), and a reciprocal integral polynomial \(L\).
The degree of \(L\) is \(\deg(KT)-1\), its constant term is \(q-1\), and \(L(1)\ge -K(1)T(1)\), with equality included.
All roots of \(L\) are on the circle.
List the upper semicircle arguments of \(L\) omitting \(-1\) as \(\psi_i\), and those of \(KT\) including a possible \(-1\) as \(\phi_i\).
The lists have the same length \(r\) and obey
\[
 0<\psi_1<\phi_1<\cdots<\psi_r<\phi_r\le\pi,\qquad \psi_r<\pi .
\]
The theorem gives both implications with these hypotheses.
Equation (2.5) identifies \(K\) as a product, and Figure 2.2 exhibits \(K=1\) in the Lehmer example. [Theorem 2.1 and (2.5), p. 776](../../../literature/pdf/GV15--journal.pdf#page=9) · [Figure 2.2, p. 777](../../../literature/pdf/GV15--journal.pdf#page=10)

For clarity about parity, \(KT\) has no root at \(1\) and has the two real off-circle roots of \(T\).
If \(K(-1)\ne0\), then \(\deg(KT)=2r+2\), and the \(r\) strictly upper roots of \(L\) and their conjugates leave one root in its odd degree, namely \(-1\).
If \(K(-1)=0\), then \(\phi_r=\pi\), \(\deg(KT)=2r+1\), and \(L\)'s \(r\) strictly upper roots and their conjugates exhaust its degree.
The interlacing excludes overlap in each case.
The certificate in Theorem 2.1 has no further restriction on degree parity or on the sign of \(P(0)\).
The later association theorem with imposed even degree and positive constant term addresses a narrower construction. [Theorem 2.1 and discussion following (2.6)](../../../literature/pdf/GV15--journal.pdf#page=9)

Guichard and Verger-Gaugry attribute the certificate to Bertin and Boyd's Theorem A.
The original proof uses the same sign normalization, with the parity cases at \(-1\) and the equality case at \(1\) treated explicitly. [Original theorem and proof comparison](../BB95/readme.md#theorem-a)

<a id="cone-algorithm"></a>
## The algorithm for a specified irreducible Salem polynomial

Section 2.4.5 begins with an irreducible Salem polynomial \(T\) of degree \(m\ge4\) and uses the face hyperplanes of its admissible cone in \(\mathbb R^{m/2}\) to find expansive associates.
The degree and the cone in this search are fixed by the input \(T\).
Deciding absence of witnesses after multiplication by auxiliary cyclotomic products of arbitrary degree requires an additional argument. [Section 2.4.5, pp. 788–790](../../../literature/pdf/GV15--journal.pdf#page=21)
