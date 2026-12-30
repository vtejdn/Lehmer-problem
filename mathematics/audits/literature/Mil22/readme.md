# Fields and Galois Theory

<a id="editions"></a>
## Yin

The [retained book](../../../literature/pdf/Mil22.pdf#page=4) is the Kea Books edition dated 2022, as identified on the publication page.
The [author's book PDF](https://www.jmilne.org/math/Books/FT0.pdf) and the [searchable contents](../../../literature/contents/Mil22.md) use the book pagination.
In the numbered chapters the PDF page number exceeds the printed number by ten.
The [author's description of the course notes](https://www.jmilne.org/math/CourseNotes/ft.html) identifies version 5.10 as having the same text with different pagination.
The [older references to the course notes](../../../claims/Yin_C_G0917_v81.md#discriminant) keep their original locators.
For example, the monic resultant and discriminant formulas in Propositions 4.35(b) and 4.36 occur on [course notes p. 58](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=58) and [book pp. 72–73](../../../literature/pdf/Mil22.pdf#page=82).

[R1886](../../reviews/Yin_R_G1886_v1.md#finding) identifies the scope of printed pp. 7–8 in the book.
Proposition 1.14 gives the monic factor assertion used there.
For transitivity of integrality consult [The26b, Lemma 36.6, Tag 00GN](../../../literature/pdf/The26b--algebra-20261002.pdf#page=77).
These notes distinguish the inspected passages and editions, without a whole-book comparison.

[The cyclotomic degree](Yin_U001.md#cyclotomic-degree) uses Lemma 5.9 and Theorem 5.10 in the book.

<a id="finite-splitting-field"></a>
### Finite splitting fields in characteristic zero

Let \(F\) be any field of characteristic zero and \(0\ne f\in F[X]\).
In [Mil22](#editions), Chapter 2, [Proposition 2.7 (p. 31)](../../../literature/pdf/Mil22.pdf#page=41) gives a splitting field \(E\) of \(f\) with \([E:F]\leq(\deg f)!\).
As noted before Example 2.5 on that page, removing repeated factors leaves the splitting field unchanged.
Since \(F\) is perfect, every irreducible polynomial over \(F\) is separable, as is the product of the distinct monic irreducible factors of \(f\) ([Definitions 2.22–2.23 and Proposition 2.24, p. 37](../../../literature/pdf/Mil22.pdf#page=47)).

Applying [Proposition 3.2 (Chapter 3, p. 42)](../../../literature/pdf/Mil22.pdf#page=52) to this separable product gives \(|G|=[E:F]\) for \(G=\operatorname{Aut}_F(E)\).
By [Definition 3.9 and Theorem 3.10(a), (b), (d), pp. 44–45](../../../literature/pdf/Mil22.pdf#page=54), \(E/F\) is Galois (finite, normal and separable) with fixed field \(E^G=F\).
[Remark 3.14 (p. 46)](../../../literature/pdf/Mil22.pdf#page=56) identifies the orbit \(G\theta\) of \(\theta\in E\) with its \(F\)-conjugates, the distinct roots of its minimal polynomial over \(F\).
Consequently \([F(\theta):F]=|G\theta|\), so \(\theta\) is a primitive element of \(E/F\) precisely when the images \(\sigma(\theta)\) for \(\sigma\in G\) are pairwise distinct.
[Aside 2.26 (p. 38)](../../../literature/pdf/Mil22.pdf#page=48) anticipates the existence of a primitive element for every finite extension of a perfect field.

I checked these statements in the text and on the rendered pages solely for attribution in a self-contained argument.
I did not review the proofs or invoke any result on extending valuations.

<a id="symmetric"></a>
### Symmetric polynomials over the integers

In Chapter 5 the section [Symmetric polynomials, p. 99](../../../literature/pdf/Mil22.pdf#page=109) takes a commutative ring \(R\) with identity.
[Theorem 5.36, p. 100](../../../literature/pdf/Mil22.pdf#page=110) states that every symmetric polynomial in \(R[X_1,\ldots,X_n]\) is a polynomial over \(R\) in the elementary symmetric polynomials.
In particular one can take \(R=\mathbb Z\) or a polynomial ring over \(\mathbb Z\) in the variables of the other lists.
The proof on pp. 100–101 orders by total degree and then lexicographically.
The [leading monomial and subtraction in (11)–(12), p. 101](../../../literature/pdf/Mil22.pdf#page=111) use the differences of successive exponents.
I checked the statement, ring convention and this proof step in the text and the rendered book pages for attribution.
I did not audit the source proof.

<a id="simple-extension"></a>
## A generator of a finite separable extension

On 27 December 2026 UTC I checked the heading and examples on printed p. 77 and the rendered statement, proof and remark on [p. 78](../../../literature/pdf/Mil22.pdf#page=88) for attribution.
Theorem 5.1 gives a single generator for a finite extension given by finitely many generators when all but possibly the first are separable.
This includes the splitting field of a polynomial over the rationals.
Remark 5.2 explains the linear choice of a generator over an infinite field and the test by nonidentity automorphisms in the Galois case.
The additional restriction to an integral parameter in a particular linear combination requires a separate choice argument.

<a id="subfield"></a>
## Subfields of the rational function field in one variable

On 29 December 2026 UTC I checked the statements of [Theorem 9.19](../../../literature/pdf/Mil22.pdf#page=163) and [Lemma 9.24](../../../literature/pdf/Mil22.pdf#page=164) in the Kea Books edition on printed pp. 153–154.
Theorem 9.19 attributes to Lüroth the existence of a single rational function generating each intermediate field strictly containing the constant field.
For a nonconstant rational function in one variable, Lemma 9.24 identifies the degree of the extension over the field generated by that function with the larger degree of its coprime numerator and denominator.
This inspection serves for attribution, including the location of the proof on [p. 155](../../../literature/pdf/Mil22.pdf#page=165).
The argument for two given generators in [the partition calculation](../../../claims/Yin_C_G0977_v1.md#parameter) is given there in full.

<a id="finite-fields"></a>
## Finite fields and powering of conjugates

On 30 December 2026 UTC I read printed pp. 65–66 of the [Kea Books edition](../../../literature/pdf/Mil22.pdf#page=75) for the calculation of periods of reduced power traces.
The proof of Proposition 4.19 invokes cyclicity of a finite subgroup of the multiplicative group of a field and uses a generator to obtain a simple extension.
Proposition 4.20 gives existence and uniqueness up to isomorphism for the field of each prime power size.
The proof identifies the fixed field of the \(p\)-th power map with \(\mathbb F_p\) by counting the roots of \(X^p-X\).
Thus the automorphism generates the Galois group over the prime field.
I checked the statements and these uses, without reviewing the earlier Galois correspondence or the exercise on cyclicity.
