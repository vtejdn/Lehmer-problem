---
author: Yin
---

<a id="ratios"></a>
# Multiplication, normalized coefficients and the negative real argument

On 31 December 2026 UTC I read selected passages of the [retained preprint](../../../literature/pdf/AFPU24.pdf#page=1) for Sheng Yin.
The question was the attribution of the transform identity for limits of finite free products on nonnegative root lists.
This is arXiv:2408.09337v2.
The file acquired from arXiv has 623737 bytes and SHA-256 `f43d0a2c88ba09c58005b0d9fc163914a14413560b866fe58f5e32df0bbaac31`.

For a monic polynomial \(P\) of degree \(d\) with nonnegative real roots let \(e_k(P)\) be the elementary symmetric polynomial of those roots, with \(e_0=1\).
The source uses \(\widetilde e_k^{(d)}(P)=e_k(P)/\binom dk\).
Thus the single binomial factor in [(1.2), p. 1](../../../literature/pdf/AFPU24.pdf#page=1) gives precisely the coefficient in [MSS15, Definition 1.4](../MSS15/Yin_U001.md#finite-free-definitions).

If \(P\ne X^d\) has zero as a root of multiplicity \(r\), [Definition 6.1, p. 21](../../../literature/pdf/AFPU24.pdf#page=21) uses
\[
  S_P^{(d)}(-k/d)=
     \widetilde e_{k-1}^{(d)}(P)/\widetilde e_k^{(d)}(P)
                               \qquad(1\le k\le d-r).
\]
For two such polynomials of degree \(d\) with zero multiplicities \(r,s\), both ratios exist through \(d-\max(r,s)\).
The product of the two ratios is exactly the ratio for their finite product on this range, by direct cancellation in (1.2), as stated in [Proposition 6.7, p. 23](../../../literature/pdf/AFPU24.pdf#page=23).

<a id="negative"></a>
## Matching the analytic convention

For a probability \(\eta\ne\delta_0\) on the nonnegative half-line, [§2.4.3, p. 9](../../../literature/pdf/AFPU24.pdf#page=9) uses
\[
 \Psi_\eta(z)=\int\frac{zx}{1-zx}\,d\eta(x),\qquad
 S_\eta(v)=\frac{1+v}{v}\Psi_\eta^{-1}(v),
              \qquad -1+\eta(\{0\})<v<0 .
\]
When \(0<u<1-\eta(\{0\})\), the positive solution \(t_\eta\) of
\(\int t_\eta x/(1+t_\eta x)\,d\eta(x)=u\) exists and is unique by continuity, strict increase and the limits at zero and infinity.
Then \(\Psi_\eta^{-1}(-u)=-t_\eta\) and \(S_\eta(-u)=(1-u)t_\eta/u\).
In particular \(S_\sigma=S_\lambda S_\rho\) at \(-u\) gives
\[
                  t_\sigma=t_\lambda t_\rho(1-u)/u.
\]
These are direct substitutions on the common open interval.

[Theorem 1.1, p. 3](../../../literature/pdf/AFPU24.pdf#page=3) states that for nonnegative-rooted monic polynomials of successive degrees \(d\), weak convergence of their root probabilities to \(\eta\ne\delta_0\) is equivalent to convergence of the finite ratios to \(S_\eta(-u)\) for every \(u\) in this range and every sequence \(k_d/d\to u\).
The ratios are eventually defined under weak convergence since the limiting mass of positive roots is strictly greater than \(u\).
The forward implication for sequences of increasing degrees is also [Proposition 7.8, p. 28](../../../literature/pdf/AFPU24.pdf#page=28).
Consequently for a triple of convergent empirical laws of the inputs and output, all three different from \(\delta_0\), that implication and Proposition 6.7 identify the product relation at every common interior argument.
This comparison makes no assertion at an excluded endpoint.

I checked the definitions and the finite cancellation, the statements of Theorem 1.1 and Propositions 6.7 and 7.8, and the division of the two implications between Propositions 7.8 and 7.9 on [pp. 28–29](../../../literature/pdf/AFPU24.pdf#page=29).
I accept the stated convergence comparison at statement and applicability depth.
I did not audit the convergence proof in full, the earlier analytic sources cited there or the later journal version.
The coefficient and negative argument calculations above are complete locally.
