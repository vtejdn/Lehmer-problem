---
author: Yin
---

# A fixed denominator prime and exact recovery by constant signed multipliers

On 2026-12-10T15:10 UTC a reviewer outside the development of G0916 physical version 11 independently checked all four sections against their mathematical interfaces.
The reviewer previously examined parts of the variable-prime quartic work and received no development discussion for this fixed-prime construction.

<a id="finding"></a>
## The full positive-measure infimum occurs at every fixed prime

The argument applies to every prime \(p\), including two.
The auxiliary odd prime \(\ell\) is distinct from \(p\) and avoids \(L(1)\), which is nonzero since the seed has no torsion root.
The reciprocal monic polynomial \((z-1)(z^\ell-1)\) gives a monic integral trace polynomial \(B\) of degree \(n=(\ell+1)/2>g\).
At \(z=1\) the double root gives one simple trace root because \(T-4=(z-1)^2/z\).
The remaining \(\ell-1\) roots pair off into distinct simple interior trace roots, since \(\ell\) is odd.
The sign \(B'(4)>0\) also follows from the product of the positive differences from the interior trace roots.
At large \(q\), real sign changes preserve one simple trace root in a neighborhood of each old root, with the last now strictly above four since \(a(4)/q=-\ell|L(1)|/q\).
This gives one simple positive reciprocal pair off the circle and simple circle roots.
At the positive exterior root \(z=e^\mu\), division by \(z^n\) yields the stated product of the two hyperbolic sines.
Since this root tends to one, the left side divided by \(q\mu^2\) tends to \(\ell\) and the right side tends to \(\ell|L(1)|\).
Thus \(q\mu^2\to|L(1)|\) for each fixed seed and \(\ell\).

The integral numerator is nonzero modulo \(p\) because its reduction is \(c z^{n-g}L(z)\) and \(c\) is a unit there.
Its leading coefficient \(q\) then gives exact scalar denominator \(p^e\).
Modulo \(\ell\) the translated numerator is \(q z^{\ell+1}\), and its constant coefficient \(cL(1)\) has valuation exactly one at \(\ell\).
This proves Eisenstein without a condition on the parity of \(q\).
Irreducibility and the singleton power fiber of the unique exterior root prove that every positive power has full degree.
The prime number theorem at modulus one gives the logarithm of the product on \((d,4d)\) as \(3d+o(d)\); removing a possible single \(p\) costs at most \(\log(4d)\).
This exceeds \((d+1)\log2\) eventually, and two preselected eligible primes for each of the finitely many bounded-degree possibilities give the uniform adjustment for small degrees.

The joint-content condition for the observation \(a/q\) holds since the trace substitution is faithful and the numerator has nonzero reduction modulo \(p\).
Thus the unrestricted signed affine cost is \(-\log q\).
For a nonzero cleared test, \(z^D C(T(z))\) has degree \(2D\), matching nonzero endpoint coefficients, and logarithmic measure equal to the stated deficit.
At zero measure it would be a signed monic cyclotomic product.
Evaluation at any root \(\alpha\) of the irreducible seed is then nonzero, including for a constant product.
Since both \(\alpha,\alpha^{-1}\) are algebraic integers and \(S(T(\alpha))=0\), the evaluation is divisible by \(q\) in the field of degree \(d\).
Its nonzero norm is a multiple of \(q^d\).
On the other hand each cyclotomic root contributes a factor at most \(2\max(1,|\alpha_i|)\) for each seed conjugate \(\alpha_i\).
Multiplication gives exactly the upper bound \(2D(d\log2+m(L))\) for the log resultant.
Using \(d\ge4\) and the coefficient-length hypothesis gives \(2(\log2+m(L)/d)<4\), incompatible with the degree budget even at \(\theta=1\).
Thus every admissible deficit is strictly positive and is bounded below by the integer infimum \(\Lambda\).

Finally \(c\) is invertible modulo \(q\), including a power of two.
For any nonzero representative \(v\) of its inverse, the stated \(U\) is integral and has degree \(n\), since \(B\) is monic of higher degree than \(S\).
Direct substitution gives \(qU+av=S\), and the budget holds for all sufficiently large \(e\).
The measure is exactly \(m(L)\).
Reciprocal irreducible unit seeds of degree greater than two and measure below \(\log 2\) suffice for the global infimum by the earlier reciprocal reduction and its strict smaller example.
Each of these meets \(\|L\|_1\le2^d e^{m(L)}<2^{d+1}\).
This proves equality of infima with \(p,\eta,\theta\) fixed and even with constant \(V\); the comparison degree may vary with the seed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed-prime infimum](../../claims/Yin_C_G0916_v11.md#fixed-prime) | All primes, signed affine observation, relative degree budget and extent of the construction. |
| [Finding](#finding) | [Perturbed roots](../../claims/Yin_C_G0916_v11.md#roots) | Trace endpoints, Eisenstein, exact denominator, degree preservation, root scale and uniform choice of auxiliary prime. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0916_v11.md#norm) | Norm divisibility, nonvanishing, both constants and strict positivity below the budget. |
| [Finding](#finding) | [Exact constant multiplier](../../claims/Yin_C_G0916_v11.md#constant) | Test coefficients, sufficiently large powers of the fixed prime and preservation of the global infimum. |
| [Finding](#finding) | [Earlier signed observation](../../claims/Yin_C_G0922_v4.md#spectrum) | Variable-prime setting and signed angular tests. |
| [Finding](#finding) | [Unrestricted denominator cost](../../claims/Yin_C_G0922_v2.md#cost) | Joint content, constant denominator and exact normalization of the affine deficit. |
| [Finding](#finding) | [Reciprocal infimum](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | Sufficiency of positive-measure reciprocal irreducible unit seeds below the nonreciprocal threshold. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one prime asymptotic and the logarithmic product on the fixed relative interval. |
