---
author: Yin
---

# Bounded orthogonal characters at common zeros

<a id="aas25-u001"></a>
## The fixed-system consequence

I checked [arXiv:2502.10549v2](readme.md#edition) for Sheng Yin on 27 December 2026 UTC.
The source is in French.
I read the opening, Théorème 1.2 and the start of the proof in §6, and checked the rendered statement on printed and PDF p. 2.
I use only the qualitative consequence of (1.1) for a fixed system.

Let \(F_1,\ldots,F_s\) be fixed nonzero integral Laurent polynomials in \(n\) variables.
Let \(a\in\mathbb Z^n\setminus\{0\}\) and \(\xi\in\overline{\mathbb Q}^{\times}\) of infinite multiplicative order.
If \(\xi^a\) lies on an irreducible component of codimension \(k\ge2\) of their common zero locus in the torus, the theorem gives a nonzero \(b\in\mathbb Z^n\) with
\[
                        b\cdot a=0,\qquad \|b\|_2\le C .
\]
In the source \(D\) is the maximum degree of the projective closures of the individual hypersurfaces in \(\mathbb P^n\), and the height parameter uses the maximum of the logarithms of the coefficient lengths with an explicit degree term.
The right side of (1.1) depends only on these data, \(n\) and \(k\).
Its maximum over the occurring codimensions is fixed.
Thus it bounds \(\|b\|_\infty\) as well.
There is no primitivity hypothesis on \(a\), no requirement that \(\xi\) be a unit and no height bound on \(\xi\).
The case \(n=1\) has no such component.

<a id="number-field"></a>
## Fixed coprime polynomials over a number field

For fixed coprime Laurent polynomials over a number field a common geometric divisor would bring its entire orbit.
Indeed normalize the irreducible factors over an algebraic closure by shifting each minimum exponent in every coordinate to zero and scaling one fixed leading coefficient to one.
The product over the distinct conjugates of a common factor is invariant under the Galois group fixing the number field and divides both polynomials there, contrary to coprimality.
The common zero locus therefore has codimension at least two when nonempty.

Take the union of its conjugate loci over a finite normal field of definition.
This union is defined by a fixed integral system after descent.
For example choose one equation from each conjugate system and multiply the chosen equations, keeping every such product.
The products vanish simultaneously exactly on the union.
For each product take its coefficientwise traces after multiplication by the members of a rational basis of the normal field.
On the union all conjugate products vanish, so all these rational polynomials vanish.
Conversely nondegeneracy of the trace pairing expresses the original product as a linear combination of these polynomials over the normal field.
Omit zero equations and clear rational denominators.
The union still has codimension at least two.
A nonzero \(a\) with
\[
        \nu(a)=\min\{\|b\|_\infty:0\ne b\in\mathbb Z^n,\ b\cdot a=0\}
\]
sufficiently large therefore permits no such common zero at \(\xi^a\), with the empty minimum interpreted as infinity.
The same reasoning applies to a fixed finite collection of pairs.

<a id="scope"></a>
## Evidence and limits

I accept the stated consequence for fixed systems at statement and applicability depth.
The [bounded character theorem of Bombieri, Masser and Zannier](../../../claims/Yin_C_G0345_v236.md#source) also supplies it directly on each of the finitely many geometric components with trivial torsion twists.
The latter input uses Theorem 4.1 on pp. 20–21 of the [published article](../BMZ07/readme.md).
I did not audit the original complete proofs or the effective constants.
No uniform bound for varying systems is inferred here.
