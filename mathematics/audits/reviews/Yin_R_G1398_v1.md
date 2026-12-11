---
author: Yin
---

# Review of power substitutions in Salem approximants to a Pisot number

<a id="finding"></a>
## Irreducibility at every exponent and the signed dyadic construction

At 2026-12-11 06:40 UTC an agent for Yin independently reviewed the statement and complete argument of G0147 v144.
The reviewer was outside proof development and received the fixed candidate and review assignment without development discussion, author explanations or prior conclusions about v144.
The earlier review of v141 was supplied as a format reference.
Both constructions hold for every fixed nonreciprocal Pisot seed, with the universal cofactor bound applying to the signed construction.

The winding number gives at least \(n+D-2\) distinct circle roots for either choice of sign.
For sufficiently large delays the opposite real signs on the two sides of the seed and the reciprocal root supply the remaining two roots, leaving every root simple.
The exterior root and its inverse occur in the same irreducible unit factor by the norm.
Kronecker's theorem accounts for the other factors, and the five pole comparisons bound their total degree by \(16D\) in the positive-sign family.
Thus the residual degree tends to infinity and the factor is a Salem minimum throughout a tail.
Its only root greater than one is \(\beta_n\), so \(H_n(\beta_n^{1/p})\ne0\).
The radical norm estimate applies with logarithmic measure \(\log\beta_n\), coefficient length at most \(L\) and degree ratio eventually at most two.
Since \(p\ge2\), the exponential factor is then at most \(\beta_n<\theta+1\), fixing the prime list before the progression is chosen.

Modulo each prime on the list, division by the series unit \(G^*\) preserves the fact that the monic \(G\) is nonzero.
The resulting single residue for each prime is compatible by CRT, and fixing the delay modulo the period of the cyclotomic orders through one such integer keeps the progression infinite.
For a unit series the numerator defining \(E_p\) has coefficients that are algebraic integers fixed by every automorphism of the cyclotomic field, and the reciprocal denominator has integral coefficients.
For a factor \(1-\alpha z\) the numerator is \(1-\alpha^p z^p\), which verifies the root-power identity with its stated argument.
An in-field positive radical \(\gamma\) generates the same field as \(\beta_n\).
The characteristic polynomials at powers \(p,p^2\) of its integral companion matrix therefore compare \(P_n\) with the full root-power polynomial of \(P_n\) modulo \(p^2\).
The trace congruence behind this comparison counts marked closed walks up to rotation and applies to the exterior powers to recover every coefficient.
Consequently a single violating coefficient of \(E_p(P_n^*)\) suffices to exclude this radical.
An existing violation in \(E_p(V)\) survives when the delay exceeds its index.
When \(E_p(V)\equiv1\pmod{p^2}\), only single terms of the delayed numerator contribute at degree \(n+b_p<2n\le pn\), and their coefficients sum to \(p c_{b_p}\).
This also handles \(p=2\) and \(b_p=0\).
Taking a maximum of finitely many thresholds gives the entire asserted tail.

At the chosen real embedding all roots of \(X^q-\beta_n\) have modulus \(\beta_n^{1/q}\).
The absolute constant coefficient of a proper monic factor of degree \(t\) belongs to the real field, so Bézout puts \(\beta_n^{1/(q/\gcd(t,q))}\) there.
The denominator exceeds one, contradicting prime-radical exclusion.
The degree tower gives the irreducibility of each dilation, and the product of the moduli of its exterior roots equals \(\beta_n\).
The same Bézout argument at the reduced fraction \(e/q\) and degree preservation under Salem powers give the stated divisibility criterion.
The reversed parent agrees with \(G^*\) through index \(n-1\), giving the claimed power sums at all positive indices in that range.

In the signed family, multiplication by \(-1\) carries full primitive Galois orbits bijectively to full primitive Galois orbits.
Each occurring modulus \(m=\operatorname{ord}(-\zeta)\) thus carries a single residue, even when two original orders have different parity.
Hough's Theorem 1 on printed p. 362 excludes coverage by the finite distinct moduli strictly above \(10^{16}\).
The lcm with two fixes every residue and the sign, and \(\zeta^{2m}=1\) bounds each surviving order by \(2\cdot10^{16}\).
Simplicity gives \(C_0(-1)\ne0\), and the linear term of the derivative at \(-1\) has the displayed nonzero slope on that progression.
Integrality at consecutive large parameters makes the slope and intercept integral.
For primes away from the slope, prescribing an exact valuation is a nonempty congruence condition at the next prime power, compatible across distinct primes.
An in-field square root is an algebraic unit of unchanged degree, with a circle conjugate.
Its irreducible polynomial is reciprocal since that conjugate and its inverse are complex conjugates.
The paired product in v135 then makes the value of the squared minimum at \(-1\) a square, contrary to a prescribed odd valuation.
Equal power degrees now give the precise dyadic depth, and a fixed power of two exceeding the order bound sends every cofactor root to odd order, where subsequent squaring permutes its Galois orbit.
This verifies the exact doubling and initial-trace comparisons for the signed progression.
The use of Hough's theorem is at statement level and leaves its numerical proof outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Progression and all power substitutions](../../claims/Yin_C_G0147_v144.md#statement) | Whole statement for the positive-sign construction, convergence, fixed cofactor and transfer of positive-index traces. |
| [Finding](#finding) | [Finite prime list](../../claims/Yin_C_G0147_v144.md#primes) | Nonvanishing at the first radical and a prime bound uniform over sufficiently large delays for each fixed seed. |
| [Finding](#finding) | [Delayed coefficients and power substitution](../../claims/Yin_C_G0147_v144.md#series) | Simultaneous CRT, series integrality, both coefficient obstructions, field criterion at every exponent, and measures. |
| [Finding](#finding) | [Signed construction](../../claims/Yin_C_G0147_v144.md#dyadic) | Residue classes, universal cofactor, endpoint valuations, exact dyadic depth and transfer comparisons. |
| [Finding](#finding) | [Circle roots and preservation of degrees](../../claims/Yin_C_G0147_v140.md#roots) | Winding and bracketing for either sign, simplicity, unit-factor allocation, convergence and powers. |
| [Finding](#finding) | [Torsion over all delays](../../claims/Yin_C_G0147_v140.md#torsion) | Five nonidentities for each fixed sign, degree bound and one class per primitive orbit. |
| [Finding](#finding) | [Newton sums](../../claims/Yin_C_G0147_v140.md#comparison) | All positive indices strictly below the delay. |
| [Finding](#finding) | [Signed completions](../../claims/Yin_C_G0147_v26.md#seed) | Pole and root-allocation arguments for both fixed signs. |
| [Finding](#finding) | [Prime radical norm test](../../claims/Yin_C_G0345_v206.md#norm-test) | Unit, coefficient length, nonzero value and logarithmic measure hypotheses. |
| [Finding](#finding) | [Successive matrix powers](../../claims/Yin_C_G0345_v206.md#congruence) | Coefficientwise congruence for an integral companion matrix, including the modulus at consecutive prime powers. |
| [Finding](#finding) | [Endpoint square identity](../../claims/Yin_C_G0147_v135.md#family) | Reciprocal inverse pairs and integrality of the product of pair traces under degree-preserving squaring. |
| [Finding](#finding) | [Covering theorem](../literature/Hou15/Yin_U001.md#hou15-u001) | Definition and published upper bound for the minimum modulus of a finite distinct covering system. |
| [Finding](#finding) | [Progression with bounded cyclotomic orders](../../claims/Yin_C_G0147_v141.md#progression) | Application of the covering theorem and fixing the low-order factors. |
| [Finding](#finding) | [Transfer at the universal power](../../claims/Yin_C_G0147_v141.md#traces) | Cofactor bound, odd-order Galois multisets and exact first doubling coefficient after a fixed power. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Monic unit factors whose roots have modulus at most one. |
