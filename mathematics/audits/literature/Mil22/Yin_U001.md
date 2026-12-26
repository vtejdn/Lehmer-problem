---
author: Yin
---

# Degree of a primitive root of unity

<a id="cyclotomic-degree"></a>
## Cyclotomic degree over the rationals

On 2026-12-26 UTC the coordinating researcher for Sheng Yin inspected Milne's [Kea Books edition](readme.md#editions), Chapter 5, printed pp. 83–84, [PDF pp. 93–94](../../../literature/pdf/Mil22.pdf#page=93).
I checked the statements and the first proof on the rendered pages.
Lemma 5.9 identifies irreducibility of \(\Phi_n\) over \(F\) with degree \(\varphi(n)\) for a primitive \(n\)-th root of unity over \(F\) when the characteristic does not divide \(n\).
Theorem 5.10 gives that irreducibility for \(F=\mathbb Q\).
Here \(n\) is a positive integer and \(\varphi(n)\) counts the units modulo \(n\).

The first proof takes a monic irreducible factor over the rationals and its monic complement, both integral.
If raising a root of the factor to an exponent equal to a prime \(p\nmid n\) sent it to the complement, the first factor and the complement evaluated at \(X^p\) would have a nonconstant common factor over the rationals.
Monicity preserves the degree on reduction modulo \(p\).
In characteristic \(p\) the substituted complement is the \(p\)-th power of the original complement, so \(X^n-1\) would have a repeated factor, contrary to its derivative.
Closure under the prime exponents gives all primitive roots.

I accept the degree identity for bounding the order of an individual root of unity in a number field of known degree, including a compositum.
The application requires no assertion about the intersection of two such fields.
This inspection did not independently audit the underlying factorization or Galois theory.
