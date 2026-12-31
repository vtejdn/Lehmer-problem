# Helfgott on minor arcs for the ternary Goldbach problem

<a id="overview"></a>
## Unaudited discovery overview

Helfgott studies exponential sums over primes in the minor arcs for the ternary Goldbach problem.
He decomposes the von Mangoldt function, estimates the resulting linear and bilinear sums and combines the estimates with smoothing and explicit parameters.
The [searchable contents](../../../literature/contents/Hel12.md) locate the five sections and the appendix on Fourier norms.
This overview uses the abstract, introduction, contents and the beginning of Section 2.5 in [arXiv:1205.5252v4](https://arxiv.org/abs/1205.5252v4).
I retained the [79-page preprint](../../../literature/pdf/Hel12.pdf), posted on 30 December 2013.
The key uses the first posting year.

<a id="identity"></a>
## Vaughan's identity for a finite sum

On 31 December 2026 UTC I checked the statement and signs in [Section 2.5, p. 9, (2.20)–(2.21)](../../../literature/pdf/Hel12.pdf#page=9) in the text and on the rendered page.
Use \(*\) for Dirichlet convolution, \(\mathbf 1\) for the constant one, \(\mu\) for the Möbius function and \(\Lambda\) for the von Mangoldt function.
Subscripts restrict the argument, with zero elsewhere.
The identity at arbitrary real cutoffs \(U,V\ge0\) is
\[
  \Lambda=\mu_{\le U}*\log
       -\mu_{\le U}*\mathbf 1*\Lambda_{\le V}
       +(\mu_{>U}*\mathbf 1)*\Lambda_{>V}+\Lambda_{\le V}.
\]
Indeed \(\mathbf 1*\Lambda=\log\) by factoring the argument into primes, and \(\mu*\mathbf 1\) is the identity for convolution by inclusion and exclusion.
Substitution proves the formula.
This gives the displayed signs and the factor \(\sum_{d\mid m,\ d>U}\mu(d)\) in the bilinear sum.
The comparison with Helfgott takes the completely multiplicative weight to be one and the linear phase parameter zero.
One can insert a complex test of finite support by treating its real and imaginary components separately.
The calculation is used at the level of coefficients and does not import the paper's phase estimates.

The source attributes the identity to Vaughan.
The proof here is included in full at the needed scope.
I did not inspect the original Vaughan article or audit the remaining estimates in the preprint.
The retained file has 725465 bytes and SHA-256 `1d583aeeaeb70fbfff49f8ddc83081e9d73cf11c8d4b0d7f8d2ccce89427bf8b`.
