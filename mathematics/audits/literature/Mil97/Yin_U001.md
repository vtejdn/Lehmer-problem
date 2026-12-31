---
author: Yin
---

<a id="surface"></a>
# Compact quotients, finite fibers and the derivative of the Weierstrass function

On 31 December 2026 UTC I inspected the [retained 134-page PDF](../../../literature/pdf/Mil97.pdf#page=1) for Sheng Yin.
This is version 1.31, with 1010364 bytes and SHA-256 `977f06a4e838c43c77a7c9398c090789e60d67f64e013e1dcd9bcce0e0c27b8d`.
The question is how to count the points of a fiber when using meromorphic functions on a varying modular curve.
Printed and PDF page numbers agree in these passages.

The [end of p. 18](../../../literature/pdf/Mil97.pdf#page=18) uses the sphere for the target of a meromorphic function and states constancy of holomorphic functions on a compact connected Riemann surface.
[Proposition 1.12(a), p. 19](../../../literature/pdf/Mil97.pdf#page=19) counts zeros and poles of a nonzero meromorphic function with their orders.
For nonconstant \(f\), applying this to \(f-c\) gives the finite fiber cardinality with multiplicities for each finite \(c\), equal to the total pole order.
Away from finitely many critical values this is the number of distinct points, since the nonzero derivative in local coordinates has isolated zeros and there are only finitely many poles, each with a finite local order.
The same page gives rationality of meromorphic functions on the sphere in Proposition 1.14.

[Proposition 1.16, p. 20](../../../literature/pdf/Mil97.pdf#page=20) gives an algebraic relation over \(\mathbb C(f)\) of degree at most the valence of \(f\) for any other meromorphic \(g\).
The sketch forms the product over the full fiber.
Around a branch point all roots are counted by the local expansions.
Indeed if \(f-c\) has order \(a\), a nonzero holomorphic factor has an analytic \(a\)-th root near the point and changing coordinates writes \(f-c=z^a\).
An expansion of \(g\) with finitely many negative powers gives a product over all \(a\) choices of the root of \(f-c\).
Its symmetric coefficients have Laurent expansions invariant under \(z\mapsto\exp(2\pi i/a)z\), with at most a pole at \(c\).
At infinity use \(1/f\).
This explains the extension across the exceptional values in the sketch.
The proposition alone gives neither integral coefficients nor degree one onto the image.

<a id="cusps"></a>
## Fundamental regions and cusp parameters

Use \(\mathfrak H\) for the upper half-plane and \(\mathfrak H^*=\mathfrak H\cup\mathbb P^1(\mathbb Q)\).
[Theorem 2.12(a), p. 32](../../../literature/pdf/Mil97.pdf#page=32) uses the open region \(|\tau|>1,\ |\Re\tau|<1/2\) for \(\mathrm{SL}_2(\mathbb Z)\).
Its closure meets every orbit.
The boundary identifications use the translations on the vertical sides and inversion on the circular arc.
[Proposition 2.16, pp. 34–35](../../../literature/pdf/Mil97.pdf#page=34) assembles regions for finite index subgroups using representatives in the effective group acting on \(\mathfrak H\).
Thus the central sign must be removed when counting distinct copies.

The construction on [pp. 35–37](../../../literature/pdf/Mil97.pdf#page=37) gives a compact Riemann surface after adjoining the cusp classes for a finite index subgroup \(\Gamma\).
For a cusp represented by \(\sigma\infty\), apply the construction at infinity to \(\sigma^{-1}\Gamma\sigma\), using the effective action.
Write \(h\) for the smallest positive integer with the translation by \(h\) in that effective group.
In the coordinate \(\tau=\sigma^{-1}z\) the parameter is \(\exp(2\pi i\tau/h)\).
The translation period must be computed for the chosen cusp.
When using the formula on p. 37 we always take the group with the central sign adjoined, which preserves the quotient and makes this translation rule literal.
The text on p. 31 identifies cusps with rational boundary points and infinity before taking the quotient.

<a id="derivative"></a>
## Points of order two

[Proposition 3.1(a), p. 42](../../../literature/pdf/Mil97.pdf#page=42) applies the zero and pole count to a doubly periodic meromorphic function on a fundamental parallelogram with boundary avoiding its divisor.
The [absolutely convergent series on p. 44](../../../literature/pdf/Mil97.pdf#page=44) for the derivative is
\[
                 \wp'(z;\Lambda)=-2\sum_{\lambda\in\Lambda}
                                           (z-\lambda)^{-3}.
\]
It is locally normally convergent away from the poles by summing annuli of lattice points.
Translation, negation and change of lattice scale give periodicity, oddness and weight minus three, respectively.
There is just one triple pole modulo \(\Lambda\).
Thus it vanishes precisely at the three nonzero points of order two, each simply, since oddness already gives a zero at each.
Two elliptic functions on the same lattice with the same divisor differ by a nonzero constant by holomorphic constancy.
The local deduction on zeros does not require the addition formula.

I accepted the compact surface construction, the fundamental region, the zero and pole count and the sphere description at statement and applicability depth.
I checked the fiber argument and derivative deductions above.
I did not audit the entire analytic theory or subsequent arithmetic chapters.
