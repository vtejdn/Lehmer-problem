---
author: Yin
---

# Review of the prime-denominator quartic encoding

At 2026-12-10T14:46 UTC the reviewer independently examined the five sections of the submitted quartic construction identified below, including their cited interfaces.
The reviewer did not participate in developing that construction.
After examining it the reviewer suggested separate refinements of its upper bound; those refinements are outside this finding.

<a id="finding"></a>
## The quartic, the local obstruction and the unrestricted seed infimum

The five submitted sections prove \(\Lambda\le b(\eta,\theta)\le6\Lambda\) for every fixed \(\eta>0\) and \(0<\theta\le1\).
The prescribed seed gives the claimed exact deficit, with the factor three for reciprocal seeds and six for general seeds.

For a model in the stated class, \(P(e^{it})=e^{2it}a(T)/p\) and \(a(T)\) has nonzero reduction modulo \(p\), so the squared modulus has reduced scalar denominator \(p^2\).
The unrestricted affine minimum follows from the cited one-variable cost result; as the value is negative, a test attaining it cannot have zero \(Y\)-coefficient.
For the restricted test the deficit is the logarithmic measure of the nonzero integral polynomial \(z^DC(2+z+z^{-1})\), \(C=p^2U+a^2V\), \(D=\deg C\).
Its degree is exactly \(2D\) and both endpoint coefficients equal the leading coefficient of \(C\).
At zero measure those coefficients would therefore have modulus one and all factors would be cyclotomic.
Reduction modulo \(p\) would retain its degree and remain nonzero.
As \(\bar C=\bar a^2\bar V\), any root \(w\) above \(r\) occurs there with multiplicity at least two, since \(w\ne0\) and \(\bar a(2+w+w^{-1})=0\).
For a cyclotomic factor with conductor \(p^j n\), \(p\nmid n\), the roots after reduction have exact order \(n\); their multiplicities are one for \(j=0\) and \(\varphi(p^j)\) otherwise.
This follows from separability of \(z^n-1\) modulo \(p\) and the prime-power cyclotomic quotient identity.
All \(\varphi(N)\) roots of exact order \(N\) consequently have the same multiplicity in the full reduced product.
This gives \(2D\ge2\varphi(N)\), contradicting the strict angular budget even when \(\theta=1\).

For the prime supply, \(L(z)L(z^{-1})\) is a symmetric integral Laurent polynomial and hence lies in \(\mathbb Z[T]\), with extreme Laurent coefficient of modulus one.
For a reciprocal seed the normalized half-degree expression has the same property and saves one copy of the measure.
A root of unity of the associated lift would give a torsion conjugate of \(L\), and a rational trace root would give a conjugate of degree at most two by the quadratic trace equation and inversion.
Neither occurs under the stated irreducibility and degree assumptions.
For \(a=S(n_0)\ne0\), \(S(n_0+aBj)/a\) is an integer congruent to one modulo the product \(B\) of any proposed finite list of prime divisors.
Taking its absolute value greater than one gives a new prime divisor.
For a fixed order bound, the nonzero integral resultants exclude all small orders above any root of \(S\bmod p\) outside a finite prime set.
The two preimages of a root are inverse, giving the same order, and \(\varphi(N)^2\ge N/2\) gives eventual escape of the totients.

I computed the Fourier average of the affine residue line: the translation only contributes a unit phase, and the remaining geometric sum is zero unless \(p\mid h-lr\).
For \(l\ne0\) and \(p\nmid l\), cancellation failure would imply that \(p\) divides the nonzero integer \(l^g S(h/l)\).
For \(l=0\) a nonzero \(h\) has only finitely many prime divisors.
Thus equidistribution holds for any choices of the roots \(r\) along the good primes; deleting \(i=0\) loses only one point of \(p\).
Multiplying representatives by four and adding \(2/p\) to the second scaled coordinate gives equidistribution modulo the lattice \(4\mathbb Z^2\), so a prescribed open coefficient rectangle can be attained after lifting by multiples of \(p\).
The offset \(j\equiv-ri-2^{-1}\) makes \(4j+2\equiv-r(4i)\bmod p\), while ensuring \(v\equiv2\bmod4\).
This argument imposes one congruence modulo \(p\) and the mod-four conditions; it requires no equidistribution of roots modulo \(p^2\).

Choosing a sufficiently small fixed rectangle about the indicated quadratic preserves two distinct real roots, one strictly between zero and four and the other strictly above four.
Their lifts yield a simple circle pair and a positive reciprocal pair, with logarithmic measure in \((0,\eta)\) by continuity and the free choice \(0<\lambda<\eta\).
The leading two coefficients of \(z^2a(T)\) are \(p,4p+u\), so this integral numerator is primitive and the denominator is exactly \(p\).
Modulo two it reduces to \(z^4+1\); after translation it reduces to \(z^4\), and its translated constant term \(16p+4u+v\) is two modulo four.
Eisenstein applies since the leading coefficient is odd.
Irreducibility gives transitivity on four distinct roots.
Any power collision could be transported to a collision involving the unique maximum-modulus root, contradicting the strict modulus inequalities.
This verifies preservation of degree for every positive power.

Because the reduction of \(a\) is a nonzero linear divisor of \(\bar S\), the lifted quotient \(W\) has degree at most \(g-1\) and \(E=(S-aW)/p\) is integral of degree at most \(g+1\).
Expanding \((aW+pE)^3\) groups the first two terms into \(a^2V\) and the last two into \(p^2U\) with the claimed degree bound.
The nonvanishing of \(\bar S^3=\bar a^2\bar V\) forces \(V\ne0\).
Unbounded \(\varphi(N)\) and eventual attainment of the fixed coefficient rectangle allow the test budget, real conditions and any prescribed lower prime bound to hold together.
The cleared numerator is exactly \(S^3\), so its measure is \(3m_T(S)\).

Finally, removing zero roots and taking primitive irreducible factors reduces a possibly small positive integer measure to a monic unit factor: either nonunit endpoint coefficient or nontrivial integral content already costs at least \(\log2\).
Among monic quadratic units, the smallest positive possibilities for constant \(+1\) and \(-1\) have houses \((3+\sqrt5)/2\) and \((1+\sqrt5)/2\), respectively.
The irreducible plastic cubic has a single real root between one and \((1+\sqrt5)/2\) and its other two roots have modulus less than one.
Thus omitting the small-degree cases and the nonunit cases leaves the global infimum unchanged, whether it is positive or zero.
For a sequence of seeds of measure tending to zero the parameters \(\eta,\theta\) can be prescribed anew at each index and the prime chosen after all the data at that index.
The proof supplies no fixed exceptional prime along such a sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Quartic encoding](../../claims/Yin_C_G0916_v10.md#encoding) | Submitted bounds \(\Lambda\le b\le6\Lambda\), seedwise deficits, variable prime and simultaneous parameter quantifiers. |
| [Finding](#finding) | [Positive cleared measure](../../claims/Yin_C_G0916_v10.md#positivity) | Exact degree, nonzero reduction at zero measure, local double root and all primitive residues of the prescribed order. |
| [Finding](#finding) | [Trace-root primes](../../claims/Yin_C_G0916_v10.md#primes) | Symmetric seed, degree and nontorsion conditions, elementary prime divisor argument and exclusion of bounded orders. |
| [Finding](#finding) | [Quartic real and residue data](../../claims/Yin_C_G0916_v10.md#quartic) | Two-dimensional Fourier averaging, lifts, mod-four conditions, boundary root pattern, Eisenstein and all power degrees. |
| [Finding](#finding) | [Integral cubic certificate](../../claims/Yin_C_G0916_v10.md#cube) | Quotient lifting, exact cube equality, admissible angular degree, exact deficits and infimum reduction in the submitted proof. |
| [Finding](#finding) | [Unrestricted angular minimum](../../claims/Yin_C_G0922_v2.md#cost) | Positive exact denominator \(p^2\) for the squared quartic and its unrestricted degree-one cost. |
| [Finding](#finding) | [Fixed-prime comparison](../../claims/Yin_C_G0916_v8.md#price) | Different fixed-prime setting with additional coefficient and separation restrictions. |
