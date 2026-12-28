# Dinh Dũng, Temlyakov and Ullrich on hyperbolic cross approximation

<a id="overview"></a>
## Unaudited discovery overview

This survey treats approximation and numerical integration for functions of several variables with mixed smoothness.
The section on trigonometric polynomials gives useful one-dimensional kernels before the multivariate constructions.

<a id="edition"></a>
## Yin's edition and use

On 28 December 2026 UTC I checked the title page and the one-dimensional kernel formulas in §2.1 of [arXiv:1601.03978v3](https://arxiv.org/abs/1601.03978v3).
The arXiv identifier on the 185-page PDF gives 21 April 2017.
The separately typeset date on the title page is 4 June 2026.
The [Fejér kernel](../../../literature/pdf/DTU17--arxiv-v3.pdf#page=15) with index \(q-1\) on p. 15 corresponds at angle \(2\pi x\) to \(K_q(x)=q^{-1}|\sum_{j=0}^{q-1}\exp(2\pi ijx)|^2\).
With this notation the [de la Vallée Poussin kernel and Theorem 2.2 on p. 16](../../../literature/pdf/DTU17--arxiv-v3.pdf#page=16) use \(2K_{2m}-K_m\) to reproduce trigonometric polynomials of degree at most \(m\) by convolution.
The same page gives the pointwise majorant (2.8).
This is an attribution of the kernel and reproduction property.
The local estimates for weighted samples and for a grid of \(m\) points follow directly from the formulas.
They do not require the reconstruction formula (2.10) on a grid of \(4m\) points.
I did not inspect the main multivariate estimates.
