# Sutherland on the Minkowski bound and finiteness

<a id="overview"></a>
## Unaudited discovery overview

On 26 December 2026 UTC I read the opening definitions and the relevant statements and proof passages on pp. 5–8 of the [MIT lecture of 24 October 2018](https://math.mit.edu/classes/18.785/2018fa/LectureNotes14.pdf).
The [retained lecture](../../../literature/pdf/Sut18.pdf#page=1) has ten pages with matching printed and PDF numbers, and no printed table of contents.
I checked the discriminant inequality against the rendered p. 8.
This is a bibliographic comparison with a calculation given separately in the project.
It does not audit the original derivation.

<a id="discriminant"></a>
## Real and complex places in the discriminant estimate

For a degree \(n=r+2s\) number field \(K\), \(s\) counts the pairs of nonreal embeddings.
[Corollary 14.20, p. 8](../../../literature/pdf/Sut18.pdf#page=8) gives as its first inequality
\[
           |D_K|\ge\left(\frac{n^n}{n!}\right)^2
                              \left(\frac{\pi}{4}\right)^{2s}.
\]
It follows from the lower bound one for the norm of a nonzero integral ideal and the ideal class representative of [Theorem 14.16, p. 7](../../../literature/pdf/Sut18.pdf#page=7).
The same page concludes the proof of [Theorem 14.14, p. 6](../../../literature/pdf/Sut18.pdf#page=6) by applying the convex body theorem and the arithmetic-geometric mean inequality to the sum of absolute values over all embeddings.
The normalized Haar measure in [Corollary 14.13, p. 5](../../../literature/pdf/Sut18.pdf#page=5) gives covolume \(N(I)\sqrt{|D_K|}\).
For the body with sum at most \(t\), Lemma 14.15 on p. 6 gives volume \(2^r\pi^s t^n/n!\).
With ordinary real and imaginary coordinates both numbers acquire the same factor \(2^{-s}\).
The conclusion therefore has the same constant in both conventions.

On p. 8 Corollary 14.18 gives finiteness of the ideal class group, Corollary 14.21 excludes discriminant of absolute value one in degrees above one, and Theorem 14.22 states finiteness of the fields of bounded absolute discriminant.
