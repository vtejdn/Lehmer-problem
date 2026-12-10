---
author: Yin
---

# Review of positive interpolation on primitive spectra

On 2026-12-10 at 21:15 UTC I independently checked the four sections of the completed G0147 version 43 candidate.
I had been told earlier about the use of integer Fourier functions and signed coset deletion in version 35, and was asked to check the three-coefficient test, positive-spectrum compactness and trace application here.
I did not develop these arguments or supply the author with proof steps for version 43.
I inspected the relevant fixed interpolation, coset and trace results and rederived the Fourier estimates.

<a id="finding"></a>
## The positive minimum stabilizes and the three-coefficient estimate gives the stated interlacing cost

The signed interpolation correspondence identifies the infimum with the least possible Fourier algebra norm of a nonzero integer moment function supported in frequency on primitive characters.
Translation preserves integer values and the moduli of the spectral masses and allows the moment function to be nonzero at the identity.
Restriction to the subgroup of order \(M\) takes the moments of the projected measure; primitive characters restrict to primitive characters and the triangle inequality bounds the new total variation.
Nonvanishing at the identity prevents cancellation of the entire projected function.
This proves the divisor monotonicity, including \(M=2\).

In the trace case \(M\ge3\), primitive points come in distinct conjugate pairs.
If the mass on each lift is \(v_y\), its two lifts contribute \(2v_y\) to total circle mass.
The expansion of the trace moment at order \(j\) in powers \(z^k\) pairs the terms at \(k\) and \(-k\); dividing by two gives an integer, including at \(k=0\) by evenness of the total mass.
Conversely a strict interlacer \(H\) of the monic trace polynomial \(C\) with positive leading coefficient has positive residues \(H(y)/C'(y)\) of total mass equal to that coefficient.
The integral expansion of \(H/C\) at infinity gives the trace moments, and the recurrence for \(z^k+z^{-k}\) gives the integer circle moments with mass \(2a\).
Positive residues conversely give an integer numerator \(C\sum_y v_y/(X-y)\) and one strict interlacing zero in each gap, including the empty-gap convention for a linear \(C\).
Lifting a coprime frequency index modulo \(M\) while avoiding the new primes above \(N/M\) reaches a primitive \(N\)-character, so restriction retains full positive support in the primitive \(M\)-spectrum.
For \(M=\operatorname{rad}(N)\), zero extension of the moment function divides each mass equally among all character extensions.
Those of a primitive character are all primitive because its frequency is prime to every prime divisor of \(N\).
The mass at moment zero and its parity are unchanged, proving both asserted statements for \(a_N\).

The mean of a nonzero nonnegative continuous Laurent polynomial is positive and its integer constant coefficient is thus at least one.
The zero-slice identity forces the sum of coefficients on the axial line through zero to vanish, and integral reality pairs its two ends by symmetry, so the central coefficient is even.
The displayed product realizes the bound \(2^r\).
For a fixed extremizer and sufficiently large prime grids, no two supported monomials become the same character, including the constant.
The values on the product grid divided by its size therefore have integer moments, the correct total mass, and symmetry by real integer coefficients.
Every grid point with a trivial component is a zero.
The Chinese remainder theorem makes the Galois action transitive on the tuples with every component primitive.
Any further zero would kill the entire grid and hence every distinct surviving coefficient by Fourier inversion.
This proves strict positivity of every required mass in the upper bound.

For the converse, the finite coset bound may be chosen uniformly for all the integer masses at most \(2^r\).
Once the smallest prime exceeds twice its length bound, all coordinate line averages vanish and deleting the cosets free on each axis leaves a uniformly bounded number of singleton terms, as in the fixed marginal argument.
The integer values are bounded by the mass, which permits subsequence extraction of their signed values and of the number of support points with the origin identified.
Diagonal extraction over the countable relation vectors makes eventual validity a subgroup on each axis.
If an integer multiple belongs to that subgroup, invertibility of that fixed multiplier modulo all sufficiently large primes gives the relation itself.
Hence the quotient is finitely generated and torsion free.
Its torus of characters has Fourier averages equal to the eventual indicators of relations, proving convergence of the full coordinate laws by density of trigonometric polynomials.
Independence gives product convergence; fixing one axis to its identity leaves the same convergence on the other axes.
Identifying two support monomials in the limit would identify the original two support points eventually in all the finitely many axes, which is impossible.
In particular the origin contributes the unique constant coefficient \(s\).
In these common coordinates the same polynomial on every finite grid gives the nonnegative values of the finite spectrum times the group order up to reflection.
Weak convergence and full support therefore yield real nonnegativity everywhere at the limit, and the identical reasoning on each fixed-identity slice yields its vanishing.
In each finitely generated free block an integer direction avoiding all hyperplanes from distinct exponent differences gives a one-dimensional restriction preserving the displayed terms and their constant coefficient.
The zero slice and nonnegativity survive the substitution.
If a block were trivial, its entire torus would be its identity slice, already incompatible with the positive mean.
The resulting ordinary \(r\)-variable admissible polynomial provides the contradiction at the same \(s<\kappa_r\).
This subsequence argument gives eventual equality for fixed \(r\), without requiring quantitative control on the limiting block ranks or prime threshold.

In the scalar test with endpoint phases \(u,v\), the truncated unit phase of \(u+vz^K\) has coefficients \(uA,vA\) at \(0,K\), where
\[
 A=(2\pi)^{-1}\int_{-\pi(1-\delta)}^{\pi(1-\delta)}
                  \cos(\theta/2)\,d\theta=2\cos(\pi\delta/2)/\pi .
\]
Its remaining coefficients are at multiples of \(K\), outside the interior of the support interval.
On the deleted part, the phase of \(a_j\) times \(z^j\) has coefficient \(\delta\) times that phase at \(j\), with all other coefficients at \(j+K\mathbb Z\).
Consequently the real part of the test pairing gives all three contributions with their claimed signs, and the test has modulus one almost everywhere.
This also covers zero coefficients and the endpoint choices of \(\delta\).
A nonzero Laurent slice with only its two endpoints cannot vanish to order two at one: its value and derivative there would force both endpoint coefficients to be zero in characteristic zero.
After moving its lowest exponent to zero the endpoints and some interior coefficient therefore give three nonzero Laurent polynomials, each retaining the other axial factors.
At each fixed setting of the remaining variables the test still holds even if a selected slice value vanishes.
Integration and induction at \(\delta=1/3\) give the factor \(2\sqrt3/\pi+1/3\), starting from a nonzero integer.

Nonnegativity and the axial minimum imply both the value and the angular derivative vanish on each identity slice.
Fourier uniqueness then gives divisibility by the corresponding Laurent double factor, and the distinct factors divide together.
Reality supplies opposite slices \(B,B^*\) at the two extreme frequencies.
Averaging over the \(K\)-th rotations retains just these and the constant slice, so choosing the phase of \(z_1^K\) proves \(A\ge2|B|\).
The nonzero \(B\) retains every other double factor, hence the mass is at least \(2c^{r-1}\).
After shifting and signing \(B\) to obtain a positive constant coefficient \(b\) in \(U\), the inequality also gives \(A-U-U^*\ge0\).
It vanishes on each remaining identity slice since all three terms do.
When this polynomial is nonzero, its mean gives at least \(\kappa_{r-1}+2b\) for the original mass.
When it vanishes identically, \(\operatorname{Re}U\ge|U|\) forces \(U\) itself to be real and nonnegative, giving the alternative \(2b\ge2\kappa_{r-1}\).
Together with the base value two this proves the stated \(2r\) bound and determines the first two minima.

For the strict Salem alternation, projection to the selected prime divisors gives \(\kappa_r\le2a_N\).
The integral trace remainder has \(a\ge a_N\) and \(a<4(2+e^\mu+e^{-\mu})\le16e^\mu\), by the endpoint and unique exterior trace estimates at their stated strict-interlacing scope.
Combining yields the strict lower bounds \(\mu>\log\kappa_r-\log32\) and \(\mu>(r-1)\log c-\log16\).
The new exponential base exceeds \(4/\pi\), and the large-prime threshold may depend on \(r\).
I found no gap in the projection, compactness argument, three-coefficient bound, or trace conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v43.md#projection) | Signed restriction, strict positive trace weights, integral moments and passage to the radical. |
| [Finding](#finding) | [Stabilization](../../claims/Yin_C_G0147_v43.md#stabilization) | Strict primitive support, bounded coefficient support, saturated relation limits and constant-preserving one-parameter restrictions. |
| [Finding](#finding) | [Three-coefficient inequality](../../claims/Yin_C_G0147_v43.md#three) | Rotated dual phases, truncated harmonic coefficients, retained interior frequency and double-zero induction. |
| [Finding](#finding) | [Positive mass and Salem interlacing](../../claims/Yin_C_G0147_v43.md#positive) | Axial divisibility, nonnegative recurrence, exact low ranks and exterior trace constants. |
| [Finding](#finding) | [Integral primitive interpolation](../../claims/Yin_C_G0147_v35.md#interpolation) | Integer moment functions, interpolation residues, trace normalization and positivity. |
| [Finding](#finding) | [Deletion of unrestricted coordinates](../../claims/Yin_C_G0147_v35.md#marginals) | Uniform finite support after signed coset deletion on prime coordinates. |
| [Finding](#finding) | [Finite abelian signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Integer-valued input, normalized Fourier algebra norm and uniform length depending only on that norm. |
| [Finding](#finding) | [Complete Salem trace alternation](../../claims/Yin_C_G0147_v35.md#salem) | Positive trace remainder, endpoint estimate and location of the exterior trace root. |
| [Finding](#finding) | [Signed primitive cost](../../claims/Yin_C_G0147_v40.md#cost) | Prior \(4/\pi\) leading base and the scope of its threshold. |
