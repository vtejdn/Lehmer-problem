# Streng on modular units for a single point of order \(N\)

<a id="overview"></a>
## Unaudited discovery overview

I read the abstract and the introductory statements on [printed pp. 95–97](../../../literature/pdf/Str23.pdf#page=1) in the published [Annales Henri Lebesgue article](https://doi.org/10.5802/ahl.160).
The article gives generators of the rational modular units on the affine modular curve of an elliptic curve with a point of exact order \(N\).
Theorem 1.1 uses Tate normal form, a discriminant and equations for lower levels.
Theorem 1.2 gives an analytic description using products of Siegel functions with two congruences on the exponents.
I inspected the notation of both statements and the product in (1.4).
The [later check of the unit theorem](Yin_U001.md#units) gives the specific prime level application, the [row transformation](Yin_U001.md#expansion) and [the scope of the proof inspection](Yin_U001.md#scope).

<a id="marked"></a>
## The marked point and the cusp at infinity

On 31 December 2026 UTC I checked the moduli convention on [p. 96](../../../literature/pdf/Str23.pdf#page=2) and the formulas (1.2)–(1.4) on [p. 97](../../../literature/pdf/Str23.pdf#page=3), including the rendered notation.
The 22-page published file from [Numdam](https://numdam.org/item/10.5802/ahl.160.pdf) has SHA-256 `a00a61de92ffd3f6ab3fcc4eb07d6880b0f46c0133c776a02f439bc67471c1f1`.
Streng writes \(Y^1(N)\), often denoted \(Y_1(N)\).
The pair \((E,P)\) is taken up to isomorphism carrying the marked point to the marked point.
In particular negation identifies \((E,P)\) with \((E,-P)\).
In (1.2) the subgroup \(\Gamma^1(N)\) has upper right entry zero and diagonal entries one modulo \(N\).
In (1.3) the point on \(\mathbb C/(\mathbb Z\tau+\mathbb Z)\) is \(\tau/N\).
The expansion at infinity then uses \(q^{1/N}=\exp(2\pi i\tau/N)\).
I accept this classical analytic description at statement depth.
It is important to transform the point as well when passing to the convention with the lower left entry zero modulo \(N\).
The \(H_k\) in (1.4) has the prefactor \(i q^{((k/N)^2-k/N+1/6)/2}\) multiplying the factors at \(k/N\) and \(j\pm k/N\) for \(j\ge1\).
This identifies the source notation separately from any ratio of derivatives of elliptic functions.
The assertion about rational expansions concerns coefficients in \(\mathbb Q\).
It supplies no integrality of a particular fiber equation.
