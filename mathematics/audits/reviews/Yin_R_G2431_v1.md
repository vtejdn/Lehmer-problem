---
author: Yin
---

# Independent review of integral kernels for a single nonzero trace

<a id="finding"></a>
## Realization and optimal cost with repeated orbits

At 2026-12-28T05:11 UTC I found the full argument of [C949 v4](../../claims/Yin_C_G0949_v4.md#origin) correct for monic integral kernels with unrestricted degree and multiplicities.
The infimum of \(q\) is \(1/M(y)\) for each prescribed trace polynomial, and the optimal order of \(t^2\) along shrinking traces is \(\sqrt e/\log\log(1/e)\).
The equivalence transfers a given sequence in either direction.
It supplies no such sequence independently and does not settle a Task.

I worked for Sheng Yin as an isolated Codex reviewer with no role in developing or repairing the proof.
I checked the unassessed candidate of SHA-256 `463B5E7332DB8801CC0EC0E1744E8FA9602B6FF791F4CCA7EA11BB768D19DF8C`.
I formed and reported my first findings from the candidate and the necessary mathematical passages of C949 v2, C417 v3 and C917 v88 before reading earlier assessments or findings.
I then checked the input decisions, relevant coverage in [R2429](Yin_R_G2429_v1.md#finding), [R625](Yin_R_G0625_v1.md#whole-periodic-control-finding) and [R1636](Yin_R_G1636_v1.md#finding), the source records and the comparisons.
The opening section was reviewed for its mathematical scope only, excluding the account of contributions and development.

### The factor condition and the orbit restriction

The exterior root excludes \(K\mid B\), so irreducibility over the rationals rules out a pole at any conjugate.
At the \(h\) distinct roots, vanishing of \(H\) is exactly (1).
Every embedding takes the field element \(F_B(y)\) to the same positive value, making it rational by the field trace.
The endpoint bound gives \(q\ge e+2a\), hence \(N>2\).
In the normalization of C949 v2, \(m(P)=\operatorname{arcosh}(N/2)\) gives \(t^2=2a(N-2)\).

Each root of \(B\) lifts to a pair of reciprocal unit roots, with the original multiplicity at both.
The monic integral lift has constant term one, so Kronecker's theorem gives only cyclotomic factors, and the strict exclusion of \(\pm2\) removes orders one and two.
Pairing primitive roots under inversion recovers exactly the roots of \(A_n\).
The recurrence for \(Z^k+Z^{-k}\) gives integral coefficients after removing the central power of \(Z\) from \(\Phi_n\).
Logarithmic differentiation weights each factor by degree times multiplicity divided by \(g\), proving the lower bound in (2) also for real parameters.

### Exact correction at the interior conjugates

A real embedding makes \(y^2-4\) negative, so adjoining the expanding root of \(Z^2-yZ+1\) doubles the degree to \(2h\).
Its conjugates have the Salem configuration, even when \(h=2\).
In the phase argument, sending any one selected unit conjugate to the expanding root sends its inverse to the contracting root.
Every other selected conjugate therefore stays on the circle, and absolute values exclude a nonzero exponent at the chosen coordinate in any torsion relation.
This applies for every expanding root greater than one.
For power two the nonconstant character averages vanish by geometric summation, even after deleting any finite prefix.
The normalized trigonometric polynomial of C417 has mean one and, outside the target neighborhood, is bounded by \((2m+1)^{h-1}(1-\delta/2)^m\).
Choosing \(m\) large proves arbitrarily late joint visits modulo \(\pi\).

The sine recurrence gives the \(m-1\) distinct interior roots, and none is a conjugate of \(y\).
The chain rule converts the angular and hyperbolic derivatives to trace derivatives by division by \(-2\sin\theta_i\) and \(2\sinh r\), respectively.
Along a subsequence with \(m\theta_i\bmod\pi\to u_i\in(0,\pi)\), the limiting difference in coordinate \(i\) is
\[
        -\frac{\cot u_i}{2\sin\theta_i}-\frac{1}{2\sinh r}.
\]
These values range independently over all real numbers for fixed \(K\).
The model simplex has equal positive barycentric coordinates at its center, and invertibility and positivity survive sufficiently small perturbations of its vertices.
This realizes the displaced target in (3) for every fixed rational \(0<\epsilon<1\).

In the power basis, subtracting the first embedding kills precisely the constants because a polynomial of degree less than \(h\) cannot take the same value at \(h\) distinct points unless constant.
Thus \(W^{-1}\) turns the difference equations into rational equations, and adjoining the mass equation gives a nonsingular square system by affine independence.
Clearing denominators of the positive weights divided by the corresponding degrees gives total degree \(g\) and the desired normalized derivative even when factors coincide.
The positive exterior contributions imply \(F_B(y)\ge(1-\epsilon)F_{A_n}(y)\).
The finite root set has positive margin \(\delta_B\le2\), so every indicated integer \(N\) yields rational \(0<a=q/N<1\) with strict root bounds.
Taking near-maximizing orbits and then arbitrarily small correction masses proves the infimum without requiring attainment or a uniform degree estimate.

### The two ranges of orders and the endpoint

The factor \(2/\varphi(n)\) counts one representative per inverse pair for every \(n\ge3\).
Since \(\sin(\pi u)\ge2u\) on the half interval, the integral of the decreasing function \(f\) is \(O(X)\), and right endpoint sums give the stated upper bound for \(n\le X^2\).
Above the prime cutoff \(\max(3,\log n)\), at most \(\log n/\log2\) prime divisors contribute \(O(1/\log n)\) each to the logarithm of the extra product.
The product through the cutoff thus suffices for \(n/\varphi(n)\ll\log\log(3n)\).
For \(n>X^2\), the inclusion-exclusion formula costs at most one rounding error per squarefree divisor.
Partial summation costs at most this discrepancy times \(f(0)=X^2\) before normalization.
The local factor in \(2^{\omega(n)}\sqrt n/\varphi(n)\) decreases with the prime exponent and is below one already at exponent one for \(p\ge7\), giving error \(O(X^2/\sqrt n)=O(X)\).

For \(z=\sqrt{\log X}\), the bound \(\log P\le z\log z=o(\log X)\) places the chosen multiple in \([X,2X]\).
All integers through \(z\) occur in the inverse Euler product, giving a lower bound of order \(\log z\).
The always admissible first residue alone contributes at least \(2X^2/((1+4\pi^2)\varphi(n))\), as required.

Bounded degrees and bounded roots give a finite set of possible integral \(K\), forcing \(h\to\infty\) along every sequence with \(e\to0\).
With \(d\) distinct poles, clearing them in \(F_B-1/q\) gives degree exactly \(d\) because the leading coefficient is \(-1/q\).
Hence \(g\ge d\ge h\).
A subsequence with \(a\) bounded away from zero would allow only bounded orders by the largest trace of each orbit, contradicting \(d\to\infty\).
Since \(2+2a-b_j\le2(y-b_j)\), the ratio \(2a/q\) is at most \(4aM(2+2a)=O(\sqrt a\log\log(1/a))\).
This tends uniformly to zero over the realizations by the same subsequence argument.
Consequently taking infima preserves the relative estimate \(t^2=(2+o(1))q\) in both parameter classes, and \(t^2/e\) diverges.

Inverse pairs of conjugates of a Salem number give distinct traces that are algebraic integers, with \(e=(\tau-1)^2/\tau\).
The chosen orbit and half correction mass yield \(q\to0\), hence \(t\to0\).
Conversely the one-entry interlacing argument retains all repeated roots except one copy at each pole and puts just one moving root above the largest pole.
Reflection handles negative inputs, and \(t^2\ge2e\) forces the exterior trace down to two, giving Salem numbers tending to one by the quadratic lift.
Neither a bound on \(g/h\) nor a simple-root requirement follows.

### Sources and comparisons

I found the source evidence adequate for these uses.
I accepted Kronecker's characterization in the multiplicity formulation recorded for Smy08, p. 322, and Williams's Theorem 1, pp. 353 and 356, with \(k=l=1\), whose positive constant permits inversion for large \(x\).
I used the existing source inspections without a new reading of the original papers or an audit of those theorem proofs.
Dub23, p. 863, before Lemma 5, supplies the classical joint attribution, while the density proof is local.
I did not inspect Salem's book.
The rational construction permits \(2e<t^2<4e\) with distinct roots by perturbing the double roots and approximating the quotient under the finite inverse of \(1-c\partial\).
The integral interlacing and sign tests vary a numerator, whereas the present construction chooses orbit multiplicities and allows rational coefficients in the output beyond the selected integral factor.
I checked the distinctions in the comparison passages without auditing the separate lattice, sign enumeration or complete norm results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0949_v4.md#origin) | Mathematical assertions, rational comparison and limitation on existence. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0949_v4.md#criterion) | All hypotheses, (1), orbit classification, both parameter classes in (2) and comparisons. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0949_v4.md#realization) | Logarithmic derivatives, simultaneous density, simplex, rational weights, multiplicities and (2) with strict margins. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0949_v4.md#cost) | Both upper ranges and the explicit lower bound in (4). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0949_v4.md#scale) | Uniform endpoint estimate, infima, divergence, sequence equivalence and degree limits. |
| [Finding](#finding) | [C949 v2](../../claims/Yin_C_G0949_v2.md#equivalence) | One-entry normalization, interlacing, reflection, measure identity and Salem lift. |
| [Finding](#finding) | [C949 v2 trace input](../../claims/Yin_C_G0949_v2.md#threshold) | Trace conjugates of a Salem number and the sufficient parameter choice for the rational comparison. |
| [Finding](#finding) | [C949 v2 rational comparison](../../claims/Yin_C_G0949_v2.md#rational) | Strict linear scale with rational coefficients and simple interior roots. |
| [Finding](#finding) | [C949 v1 definitions](../../claims/Yin_C_G0949_v1.md#test) | Lift and permutation convention used in the one-entry specialization. |
| [Finding](#finding) | [C949 v1 interlacing](../../claims/Yin_C_G0949_v1.md#real) | One positive entry and common factors in the reverse implication. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree coefficient finiteness for the reverse implication. |
| [Finding](#finding) | [C417 v3](../../claims/Yin_C_G0417_v3.md#salem-joint-phase-density) | Independence and arbitrarily late joint visits for power two and every Salem expanding root. |
| [Finding](#finding) | [C917 v88](../../claims/Yin_C_G0917_v88.md#harmonic) | Initial inverse prime product estimate only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and Kronecker's theorem with multiplicities. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem degree and conjugate convention. |
| [Finding](#finding) | [Dub23 U001](../literature/Dub23/Yin_U001.md#dub23-u001) | Joint independence attribution and distinction from Lemma 5. |
| [Finding](#finding) | [Wil74 U001](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one in Theorem 1 at statement level. |
| [Finding](#finding) | [C904 v209](../../claims/Yin_C_G0904_v209.md#statement) | Comparison with strict interlacing after squarefree padding. |
| [Finding](#finding) | [C904 v209 residues](../../claims/Yin_C_G0904_v209.md#necessary) | Identification of the integral numerator in the comparison. |
| [Finding](#finding) | [C904 v208](../../claims/Yin_C_G0904_v208.md#calculation) | Comparison with numerator signs on the original trace roots. |
| [Finding](#finding) | [S31](../../strategies/Yin_S_G0031.md#comparison) | Distinction from requiring a complete norm in the comparison of 2026-12-27T07:11 UTC. |
