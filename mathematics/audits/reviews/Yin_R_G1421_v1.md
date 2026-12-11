---
author: Yin
---

# Independent review of sparse equations for rational functions with multiple conjugate poles

<a id="finding"></a>
## Multiplicity survives both the presentation and the implicit equation

At 2026-12-11T09:19 UTC a separate agent for Yin independently reviewed all three sections of the proposed G0147 v167.
The reviewer received the fixed candidate and its dependency locators without proof-development discussion, author explanations or a previous finding on v167, and had no part in its development.
Both multiplicity bounds and the two absolute, prime-uniform exponents for the normalized polynomial Fermat quotient follow.

Multiplying a Laurent polynomial by a monomial preserves the orders at the nonzero conjugates and places its support in \([0,T]\).
At any such conjugate the Euler operator \(z\,d/dz\) reduces the vanishing order by at most one, so the first \(u\) Euler derivatives, starting with order zero, are annihilators of the whole orbit.
If \(u\ge s\), their first \(s\) evaluations at a single conjugate would give an invertible square Vandermonde system on the nonzero numbers \(c_j\alpha^{a_j}\).
Consequently \(u<s\).
The \(u\) coefficient rows themselves have rank \(u\) since the evaluations of a polynomial of degree at most \(u-1\) at the \(s\) distinct exponents are injective and multiplication of the columns by the nonzero \(c_j\) preserves rank.
Complex row orthonormalization takes linear combinations of these annihilators and leaves all their vanishing assertions intact.
This also covers exponent zero with the constant Euler power acting as the identity.

Write \(U\) for the orthonormal-row matrix, so \(UU^*=I_u\) and \(\Pi=U^*U\) is an orthogonal projection.
The zero-frequency coefficient of \(\sum_\nu|F_\nu|^2\) is \(\sum_j\Pi_{jj}=u\) because the exponents are distinct.
Taking absolute values after collecting equal exponent differences bounds the nonconstant Fourier coefficient sum by \(\sum_{j\ne l}|\Pi_{jl}|\).
The sum of squares of these off-diagonal entries equals \(u-\sum_j\Pi_{jj}^2\le u-u^2/s\), from \(\|\Pi\|_{\rm HS}^2=\operatorname{tr}\Pi=u\).
Cauchy–Schwarz on the \(s(s-1)\) off-diagonal entries, followed by division by \(u\), gives the displayed bound \(1+\sqrt{(s-1)(s-u)/u}\).
Applied to all \(s^2\) entries it gives \(s/\sqrt u\) for the entire ratio.
Equation (2) of the vector width theorem is stated for complex annihilators of degree at most \(T\) at all conjugates of a nontorsion algebraic unit and uses the actual sum of the absolute Fourier coefficients divided by the constant coefficient.
These hypotheses hold simultaneously here, giving both asserted estimates for \(Tm/d\) with an absolute constant.

For \(R=Q/H\) reduced, the interval compression splits \(HA=QB\) into exact relations, each with numerator and denominator both nonzero because terms were collected separately in each Laurent polynomial.
In any selected component the exponent span of its denominator is at most \((k-1)D\), and coprimality gives divisibility by \(H\) up to a monomial.
Thus each nonzero conjugate pole keeps its full multiplicity in this annihilator, irrespective of common factors in the submitted presentation.
Using \(s\le k\) and \(T\le(k-1)D\) in \(Tm/d\gg u/s^2\) yields the first claimed bound.

In the implicit case a minimally linearly dependent selection of the monomial values \(z^{a_i}R^{b_i}\) has \(3\le t\le k\) members.
Two distinct pairs cannot be proportional, since differing \(b_i\)'s force a nonzero order at any finite nonzero pole of \(R\), while equal \(b_i\)'s leave distinct powers of \(z\).
The Euler Wronskian argument gives projective height at most \(\binom{t-1}{2}N\): the Euler operator preserves order at zero and infinity up to increases, and at each of the \(N\) remaining places its row orders lose at most \(0+1+\cdots+(t-2)\) in total.
The maximal minors have the same orders by the unique constant relation and are nonzero by independence.
In particular every two exponents occurring at the same \(R\)-power differ by at most this projective height, by taking the degree of their ratio \(z^{a_i-a_j}\).
The highest coefficient in \(R\) is a nonzero Laurent polynomial since its exponents are distinct.
At a conjugate pole of order \(e\ge u\), after dividing the relation by its highest \(R\)-power each lower term has order at least \(e\) because the \(z\)-power is a unit there.
Their sum therefore makes the entire highest coefficient vanish to order at least \(e\), including for negative powers in the original equation.
The simultaneous-annihilator bound with \(s\le k\) and \(T\le\binom{k-1}{2}N\) gives \(m\gg du/(Nk^4)\).

For \(R_p\), a conjugate \(\beta\) has height \(h(\alpha)>0\) and \(\beta^p\) has height \(p h(\alpha)\), so \(P(\beta^p)\ne0\).
Thus the numerator is nonzero at every zero of \(P\), and separability of \(P\) makes the pole order exactly \(p\) at each one.
The numerator has degree at most \(pd\), giving at most \(pd\) distinct nonzero zeros, and the denominator adds precisely \(d\) distinct poles.
The rational degree is at most \(pd\).
Taking \(u=p\) in both estimates leaves respectively the factors \(1\) and at least \(p/(p+1)\ge2/3\) in the lower bounds for \(m\) in terms of \(k\).
Rearrangement gives the claimed exponents uniformly for every prime and every permitted presentation or equation.
This review used the established vector width theorem at its stated interface and checked the compression and polar-coefficient arguments in their fixed versions, without a fresh proof audit of the underlying phase estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Multiplicity bounds](../../claims/Yin_C_G0147_v167.md#bounds) | Arbitrary complex coefficients, every conjugate pole, both types of equation, total logarithmic measure and prime-uniform exponents. |
| [Finding](#finding) | [Projection of Euler rows](../../claims/Yin_C_G0147_v167.md#projection) | Rank, preservation of complex orbit annihilation, diagonal mass, both coefficient bounds with repeated differences, and the two span estimates. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0147_v167.md#application) | Full denominator multiplicities after compression, polar coefficient orders, degree and place count, exact arithmetic pole order and prime cancellation. |
| [Finding](#finding) | [Vector width theorem](../../claims/Yin_C_G0345_v186.md#statement) | Equation (2) for simultaneous complex polynomial annihilators, total logarithmic measure divided by degree and the squared inverse normalized Fourier coefficient sum. |
| [Finding](#finding) | [Fourier comparison](../../claims/Yin_C_G0345_v186.md#comparison) | Nonzero constant coefficient, signed-frequency sum, permissible cancellations and absolute constant. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v158.md#linear) | Common cross-product component, translated denominator span and full divisibility at nonzero poles. |
| [Finding](#finding) | [Implicit equation](../../claims/Yin_C_G0147_v158.md#implicit) | Minimal relation, proportional Wronskians, height and exponent-difference bound, and order of its leading polar coefficient. |
| [Finding](#finding) | [Arithmetic differences](../../claims/Yin_C_G0147_v158.md#differences) | Polynomial Fermat quotient, height separation, numerator and denominator degrees, distinct poles and the earlier fixed-prime comparison. |
