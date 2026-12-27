# Bernstein polynomials in the Encyclopedia of Mathematics

<a id="overview"></a>
## Unaudited discovery overview

On 27 December 2026 UTC I read the opening definition and the assertions on the real interval in [revision 56911](https://encyclopediaofmath.org/w/index.php?title=Bernstein_polynomials&oldid=56911).
The entry describes polynomial approximation by a positive linear operator using the samples of a function on an equally spaced grid.
It states uniform convergence for continuous functions and discusses the behavior at jumps, asymptotics at a point of twice differentiability and convergence of derivatives.
The comments include a construction with several variables.
The opening passage supplies the formula and statement without a proof of convergence.

<a id="uniform"></a>
## Uniform approximation of a continuous function

For Sheng Yin I checked the first two displayed lines and the uniform convergence sentence immediately following them in the [original HTML](../../../literature/pdf/Enc26/Bernstein-polynomials--56911.html).
The revision notice gives 23 December 2026 and records a bot conversion of the formula markup.
There is no individual byline on the inspected entry.
The retained UTF-8 bytes contain the formulas in MathML.

For a continuous function on \([0,1]\), the approximating polynomial at \(t\) is the mean of the values at \(j/N\) under the binomial probabilities with parameters \(N,t\).
The convergence is uniform on the closed interval.
This identifies the Bernstein approximation used after rescaling a compact interval in [C947 v2](../../../claims/Yin_C_G0947_v2.md#limit).
The proof there gives the complete binomial variance argument.
This attribution resolves the bibliographic question in [R2395](../../reviews/Yin_R_G2395_v1.md#finding).
