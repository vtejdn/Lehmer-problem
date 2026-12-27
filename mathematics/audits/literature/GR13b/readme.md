# Stephan Ramon Garcia and William T. Ross, Recent progress on truncated Toeplitz operators

<a id="overview"></a>
## Unaudited discovery overview

GR13b is the [chapter in *Blaschke Products and Their Applications*](https://doi.org/10.1007/978-1-4614-5341-3_15), Fields Institute Communications 65 (2013), pp. 275–319.
The passages below use the [retained 38-page author copy](../../../literature/pdf/GR13b--author.pdf#page=1), for which the registered source is [Ross’s author PDF](https://facultystaff.richmond.edu/~wross/pdf/RPTTO-final.pdf).
Its printed numbers agree with the PDF page positions.
The published chapter was not compared.

Garcia and Ross study Toeplitz operators compressed to subspaces of the Hardy space \(H^2\) invariant under the backward shift.
This overview draws on the abstract, introduction, [contents](../../../literature/contents/GR13b--author.md) and selected passages in §2.
For a bounded symbol \(\varphi\), [§2.9, p. 10, (2.21)](../../../literature/pdf/GR13b--author.pdf#page=10) bounds the norm of \(f\mapsto P_u(\varphi f)\) by \(\|\varphi\|_\infty\), where \(P_u\) is the orthogonal projection onto the model space.
[Theorem 2.14, p. 11](../../../literature/pdf/GR13b--author.pdf#page=11) relates this construction to complex symmetry.
For a bounded truncated Toeplitz operator \(T\), the [model-space conjugation](#conjugation) satisfies \(T=CT^*C\).

<a id="conjugation"></a>
## Yin’s attribution for the canonical conjugation on a model space

At 2026-12-26T09:25 UTC, a Codex agent for Sheng Yin inspected the rendered author copy on pp. 1–5 and 10–11.
The inspection included an enlarged view of (2.8) at 2026-12-26T09:26 UTC.
The retained copy has SHA-256 `5791f6f9f021cc90bd7b6493f2a9e260f76a3e75517afbabee56dc3d358b0180`.

[§§2.1–2.2, pp. 3–4](../../../literature/pdf/GR13b--author.pdf#page=3) identify Hardy functions with their almost everywhere radial boundary values for normalized arc measure on the unit circle.
For a nonconstant inner function \(u\) on the disk, [equation (2.4), p. 4](../../../literature/pdf/GR13b--author.pdf#page=4) gives \(\mathcal K_u=H^2\ominus uH^2\).
[§2.4, p. 5, (2.8) and the preceding sentence](../../../literature/pdf/GR13b--author.pdf#page=5) specify an isometric conjugate-linear involution \(C\) of \(\mathcal K_u\) by
\[
 (Cf)(\zeta)=u(\zeta)\overline{\zeta f(\zeta)}
 \quad\text{for almost every }\zeta\in\partial\mathbb D.
\]
Thus for a nonconstant finite Blaschke product \(B\), taking \(u=B\) gives exactly the antiunitary \(J_B f=B\overline{zf}\) on \(H^2\ominus BH^2\).
This use allows repeated zeros and requires no normalization of \(B(0)\).
The authors introduce the assumption \(u(0)=0\) separately when discussing Clark bases on p. 10.

This is a statement and notation check for one model space.
The [Riesz system comparison](../Day22/readme.md#systems) concerns families of such spaces.
No source proof or project argument was audited, and this attribution makes no priority claim.

<a id="finite-basis"></a>
## Yin’s attribution for the finite orthonormal basis

At 2026-12-27T11:27 UTC I inspected the rendered p. 9 and the top of p. 10 of the same 38-page author copy for Sheng Yin.
The SHA-256 agrees with the [earlier inspection](#conjugation).
In [§2.8, p. 9, (2.17)](../../../literature/pdf/GR13b--author.pdf#page=9), the \(N\) zeros \(\lambda_i\) of the finite Blaschke product \(u\) are counted with multiplicity.
The space \(\mathcal K_u\) consists of the quotients with numerator of degree below \(N\) and denominator \(\prod_i(1-\bar\lambda_i z)\).
Equation (2.18) takes the normalized kernel at \(\lambda_n\) and multiplies it by the product of \((z-\lambda_j)/(1-\bar\lambda_j z)\) over \(j<n\).
[Theorem 2.11 on p. 10](../../../literature/pdf/GR13b--author.pdf#page=10) identifies the resulting \(N\) functions as an orthonormal basis and attributes this finite result to Takenaka.
The subsequent normalization \(u(0)=0\) for the Clark bases does not restrict Theorem 2.11.

For \(N=d,\ \lambda_i=b_i,\ u=\Theta\), this gives exactly the basis used in [the finite evaluation estimate](../../../claims/Yin_C_G0933_v177.md#trace), including the repeated reflected points.
That argument proves orthonormality and completeness directly.
This source check supplies attribution only and makes no priority claim.
