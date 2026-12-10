---
author: Yin
---

# Review of opposite orderings of power logarithms with one denominator prime

At 2026-12-10T21:50 UTC I independently inspected the four sections of the completed G0147 version 49 candidate, SHA-256 0619EDE8B2C69578F74192B11CB907DE7EA5F8CAED6CAB4728CC51EE0215F5D2.
I had worked on other cyclotomic profile constructions and on the earlier Farey distribution bound, and did not participate in developing this one-place construction.
I received the finished proof and its location without its development dialogue, an author's mathematical explanation or another reviewer's conclusions.
I verified the stated probability constants, exponent choices, local norms and transfer to the primitive-point law against the indicated inputs.

<a id="finding"></a>
## Both simultaneous orderings and the full power-degree and local assertions hold

For \(Y\ge3\), the squarefree \(T\) has at least two prime divisors and \(\Phi_T(1)=1\).
The Möbius expansion at zero cancels the logarithmic singularity, with quadratic coefficient \(-(\pi^2/6)\prod_{p\mid T}(p^2-1)\).
For \(W_{ab}=b F(Dt/b)-a F(Dt/a)\) the resulting quadratic coefficient is positive, proportional to \(D^2(1/a-1/b)\).
Thus there is one small interval on which every coordinate is positive.
Each coordinate has positive variance by the reverse triangle inequality in \(L^2\), since both dilations preserve the norm of the nonconstant centered \(F\).
I checked that the ordering uses joint support even when the covariance matrix is singular.
Every vector in its kernel annihilates \(W\) almost everywhere and, by continuity, throughout the common interval.
A value of \(W\) there therefore lies in the range of the covariance and in the open positive orthant.
Relative Gaussian support in this subspace gives positive probabilities for the orthant and its negative.
Shrinking the common thresholds also leaves each individual sign probability strictly above \(5/12\) since its marginal is continuous and symmetric.

For large \(Z\) all auxiliary primes are different from the primes in \(T\).
The identity \(\Phi_B(X^D)=\Phi_{DB}(X)\) follows prime by prime since each prime in \(D\) is in the squarefree \(B\), so a \(D\)-th preimage has the prescribed exact order.
For \(a\mid D\) each powered root is repeated exactly \(a\) times, giving the asserted full-list polynomial.
The Möbius quotient over the auxiliary primes gives the vector sum on a single angle, and distinct binary exponent sums eliminate every fixed nonzero torus character in the \(Z\)-limit.
Logarithmic poles of the finitely many coordinate maps lie in a product-Haar null set, so this convergence also gives convergence in law of the vector.
The independent signed sum with equal numbers of the two signs can be paired into independent differences of two copies of \(W\), of covariance twice the original.
The scalar central limit theorem on all linear projections consequently yields the centered Gaussian after division by \(2^{r/2}\).
I checked the strict event bounds in the required order, first choosing the Gaussian margins at fixed \(Y\), then \(r\) at the prescribed amplitude, then arbitrarily large \(Z\).
Open event lower semicontinuity leaves strict slack above both \(\delta_Y\) and the individual \(1/3\).
The exterior pair has bounded contribution throughout the fixed finite power list because \(\cosh(a\eta)-\cos(2\pi t)\) is bounded away from zero.
The resulting amplitude margin and almost-everywhere convergence of all power logarithms persist under sufficiently small real trace-polynomial perturbations, also at collisions in the limiting full lists by excluding their finitely many limiting angles.

For fixed \(h\), the constant numerator meets the two prescribed coprime congruences modulo \(s^2\) and \(\ell\), and rounding with bounded error realizes the open neighborhood for all sufficiently large \(h\).
Eisenstein at \(s\) gives irreducibility of \(H\), with the eigenvalue intervals preserved by the endpoint signs.
Some real conjugate of its trace root is in \((-2,2)\), so the quadratic lift has negative discriminant under that embedding and is irreducible over the totally real trace field.
The unique maximal-modulus conjugate of the lift gives a singleton fiber over \(\lambda^a\), which preserves all power degrees.
Reduction of \(\ell^hH\) modulo \(\ell\) is nonzero, and substitution \(X=z+1/z\) preserves this property by its highest Laurent exponent.
Thus the \(\ell\)-adic maximum coefficient norm of \(Q\) is exactly \(\ell^h\).
Multiplicativity of the Gauss norm on the linear factors of a monic polynomial then gives \(\ell^{ah}\) exactly for its \(a\)-th full power, with value one at every other finite place.
Clearing the least denominator yields a primitive polynomial and adds \(ah\log\ell\) to its archimedean logarithmic measure.
For any other prime the integral coefficient map for powering fixes the residue field coefficients modulo \(p\) and gains a \(p\)-adic digit on each further iteration, giving the stated congruence.
Evaluation at one gives the shrinking-window denominator lower bound since \(\Phi_N(1)=1\), the exterior contribution has size \(2\cosh\eta-2\), and \(\ell^hQ(1)\) is a nonzero integer.

With \(\eta=t_0/n\) and the stated tolerance, \(n\mu\to t_0\), the admissible exponent count is \((v-u)n/t_0+o(n)\), and each \(pa\) is within \(Y\).
Finally the boundaries of the finitely many true ratio tests divide the circle into \(O(Y^2d)\) arcs, so the comparison with Haar applies for arbitrarily large chosen degrees at each fixed \(Y\).
For the moving windows one can reduce the sampling error below the stage's positive margin before increasing \(n\).
This yields the two stated primitive-point probability bounds with the specified dependence on \(Y\).
The claims concern the equal mass on all Farey points and a bounded archimedean measure before denominator clearing.
I found no gap in these scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Power windows](../../claims/Yin_C_G0147_v49.md#windows) | Simultaneous sign events, individual integrals, eligible exponent count and inclusion of each specified multiple. |
| [Finding](#finding) | [Gaussian ordering](../../claims/Yin_C_G0147_v49.md#order) | Quadratic sign, covariance range, multiplicities of powered primitive roots, two limiting steps and probability margins. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v49.md#realization) | Exterior perturbation, strict inequalities, rational trace approximation, irreducibility and preservation of every power degree. |
| [Finding](#finding) | [Places and samples](../../claims/Yin_C_G0147_v49.md#place) | Exact denominator exponents, normalized local absolute values, Frobenius digits, evaluation at one and common point-law events. |
| [Finding](#finding) | [Earlier one-place resultants](../../claims/Yin_C_G0910_v6.md#range) | Different-power root evaluations as the cited comparison of scope. |
| [Finding](#finding) | [Separated primitive frequencies](../../claims/Yin_C_G0147_v27.md#sampling) | Dominance and torus character criterion at fixed rank. |
| [Finding](#finding) | [Rational trace realization](../../claims/Yin_C_G0921_v1.md#realization) | Real intervals and irreducibility of the quadratic reciprocal lift. |
| [Finding](#finding) | [Integral trace coordinates](../../claims/Yin_C_G0910_v8.md#realization) | Trace substitution and recovery of the exact denominator through reduction. |
| [Finding](#finding) | [Coefficient Frobenius contraction](../../claims/Yin_C_G0911_v1.md#digits) | Integral coefficient maps and iteration over \(p\)-integral inputs. |
| [Finding](#finding) | [Farey threshold comparisons](../../claims/Yin_C_G0147_v42.md#quantiles) | Critical-scale component budget for the joint sign events and the per-stage probability losses. |
