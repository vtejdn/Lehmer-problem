---
author: Yin
---

<a id="le14-u001"></a>
# Integral torsion in a cyclic tower

<a id="alexander"></a>
## The Alexander polynomial on the right-hand side

In Lê's Section 1.2, \(R=\mathbb Z[t_1^{\pm1},\ldots,t_n^{\pm1}]\).
For a finitely generated module \(M\) presented by \(R^{m_1}\to R^{m_0}\to M\to0\), the \(j\)-th Alexander polynomial \(\Delta_j(M)\) is the gcd of the \((m_0-j)\)-minors of the presentation matrix, up to a unit of \(R\).
For \(r=\dim_{\operatorname{Frac}(R)}(M\otimes_R\operatorname{Frac}(R))\), the first nonzero polynomial is \(\Delta(M)=\Delta_r(M)=\Delta_0(\operatorname{tor}_R M)\).
Here \(\operatorname{tor}_R M\) consists of elements annihilated by some nonzero element of \(R\), while \(\operatorname{tor}_{\mathbb Z}\) denotes finite-order elements of the underlying abelian group.
The author's Mahler measure on this polynomial is logarithmic, given by integrating the logarithm of the modulus on the compact unit torus against probability Haar measure. [Inspected edition](readme.md#edition) · [Theorem 1's notation, p. 719](../../../literature/pdf/Le14--journal.pdf#page=1) · [Alexander polynomials, p. 725](../../../literature/pdf/Le14--journal.pdf#page=7) · [Mahler measure, pp. 751–752](../../../literature/pdf/Le14--journal.pdf#page=33)

<a id="cyclic"></a>
## Theorems 3 and 4 for a rank-one deck group

For a finitely generated \(\mathbb Z[t^{\pm1}]\)-module \(M\), Theorem 3 gives an ordinary limit over all positive integers \(k\to\infty\):
\[
 \frac{1}{k}\log\big|\operatorname{tor}_{\mathbb Z}(M/(t^k-1)M)\big|
 \longrightarrow \log M_{\rm mult}(\Delta(M)).
\]
Here \(M_{\rm mult}\) denotes multiplicative Mahler measure to distinguish it from the input module.
In rank one the finite-index subgroups are \(k\mathbb Z\) and tensoring with their quotient group rings gives exactly this quotient module.
For general deck rank the theorem states a limsup as the shortest nonzero lattice vector tends to infinity. [Theorem 3, p. 721](../../../literature/pdf/Le14--journal.pdf#page=3)

In particular, for an automorphism \(U\in\mathrm{GL}_N(\mathbb Z)\) acting as \(t\) on the lattice \(\mathbb Z^N\), the module has the square presentation \(tI-U\).
The relations reduce all positive and negative powers to integer lattice coordinates by invertibility of \(U\).
Its module order is \(\det(tI-U)\) and its finite cyclic quotient is \(\operatorname{coker}(U^k-I)\).
Free abelian summands of this quotient are allowed, including at cyclotomic eigenvalues.
The source's limit fixes the module before varying \(k\).

For a chain complex \(C\) of finitely generated free \(R\)-modules, Theorem 4 gives the corresponding logarithmic assertion degree by degree for \(H_i(C\otimes_R\mathbb Z[\mathbb Z^n/\Gamma])\), with \(\Delta(H_i(C))\) on the right.
It explicitly gives the ordinary limit when \(n=1\).
For a finite CW complex with an epimorphism to \(\mathbb Z\) on first integral homology, lift its cells to the infinite cyclic cover to obtain this free complex.
Tensoring with the group ring of \(\mathbb Z/k\) yields the cellular chains of the actual \(k\)-fold cover.
This recovers the logarithmic torsion formula for every fixed homology degree.
On printed p. 722 the separate Theorem 5 display omits the logarithm in its numerator, although the preceding text derives it by applying Theorem 4 and the Theorem 4 display includes the logarithm.
The inspection checked the two displays visually in the journal PDF and uses Theorem 4 for this consequence.
The work checked covers the theorem statements, normalizations and this specialization; it does not reprove Lê's general growth theorem. [Theorem 4, cellular application and Theorem 5, p. 722](../../../literature/pdf/Le14--journal.pdf#page=4)
