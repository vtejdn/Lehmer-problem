---
author: Yin
---

# Independent review of the exponential bound for separate cyclic orbit sums

<a id="finding"></a>
## The denominator bound holds for either endpoint sign

At 2026-12-29T17:54 UTC I completed an independent mathematical review for Yin of [the whole argument](../../claims/Yin_C_G0985_v7.md#statement) at SHA-256 `BB54C4556D27D89AE2768364D454201F7EE965CD9FF2EA2F46DBEE27F4638696`.
I was the isolated reviewing agent and took no part in developing the proof.
I formed and reported my initial findings from this text and the mathematical inputs in versions 1 and 3 before reading their decisions or the cited source evidence.
I had no proposer discussion, drafts, strategy text or earlier verdict on this argument.
I then checked the input decisions and the cited passages, including the two original sources below.
I verified that the only changes from my initial input were the final section heading and the clarification that at most one ordinary entry may have modulus one in the stated integral corollary.

I find the proof of (2) complete for each fixed \(0<\alpha,\gamma<1\), uniformly in \(n\ge3\), \(0<\varepsilon\le1\), the allowed real list and the positive integer \(q\) in (1).
If such constants failed, for each integer \(r\) one could take \(E\ge r\) with the left side less than \(E/r\).
Its two terms are nonnegative, giving both subexponential bounds used in the contradiction.
For a nonzero integral endpoint and integral separate sums one can set \(q=1\) and fix \(\alpha=\gamma=1/2\) when at most one ordinary entry has modulus one and \(E\ge2\).

### Degree and concentration

The two common eigenvectors at one give the endpoint identity even for even length or singular factors.
Choosing the larger product in modulus excludes its zero factors.
The ordinary logarithmic bound holds up to \(s a_i=1\), and the exceptional entry costs only a bounded additive term, giving \(s\sum a_i\ge E/4-o(E)\).
With \(b=\deg R>0\), the sum of the reciprocals of the absolute interpolation denominators is \(b^b/b!\le e^b\).
The constant case needs only \(R(0)=1\).
When \(b=O(E)\), the two positive products at \(1/3\) and the quadratic lower bound for their logarithms give the required two-sided control of the signed sum.

For \(b\le(1-\delta)E\) the ordinary mass is at least \(E-4\), so on a sufficiently remote fixed imaginary interval the lower bound for the full product beats the upper bound for its even part exponentially.
Continuity traps the phase in one interval of exponentially small width.
The nonconstant coefficients of the derivative series are bounded by \(\sum |a_i|^3/(4E)\le1/2\).
The fixed interval maps to a compact subset of the open unit disk, so the series for \(\theta'/E\) converges uniformly there along the diagonal subsequence.
The integral of its limit in \(x\) from the left endpoint vanishes identically, forcing the analytic limit in \(v\) to be zero despite its constant term of modulus at least \(1/5\).
Thus \(d\ge\deg R\ge E-o(E)\) before any use of (1).

For the top nonzero \(d\)-set the orbit averages of squares sum to \(2E\) and each is at most \(\min(E/d,1+3/d)\).
The first bound in the arithmetic-geometric mean estimate gives \(1/q\le 2E(E/d)^{d/2-1}\), hence \(d\le E+4\log(2Eq)\) eventually.
The second gives a sum of square roots of absolute products of order \(O(E)\), independently of \(n\).
The top mixed derivative is constant even when lower coefficients have unrestricted denominators.
The fair-sign inequality remains valid at both ordinary endpoints, and excluding the exceptional square reduces the mass in the exponent by at most four.
Consequently the tail mass is \(O(\log(2Eq))=o(E)\), giving (3).

The signed sum off \(J\) is \(O(E)\).
A positive proportion of wrong signs in \(J\) would make the geometric mean of the corresponding factors \(1+s a_i\) tend to zero while the remaining factors contribute at most \(e^{O(E)}\).
After the common sign change the exceptional entry still has modulus at most two, and discarding large defects loses \(o(E)\) more indices.
For fixed nonreal \(t\), the quadratic remainder in the tail logarithm is uniform on the real parameter interval.
If \(T/E\to u\ne0\), the two limiting logarithms divided by \(E\) at \(t=B+i\) and \(-t\) are \(\log B\pm Bu+o_B(1)\) as \(B\to\infty\).
Taking \(B\) large and then fixed contradicts interpolation by the reverse triangle inequality.
This proves \(T=o(E)\) and gives (6) on each fixed disk.

### High derivatives and the separated even part

Relative to \(B^E\) the two geometric tails in (7) have exponential rates at most \(2/B-\delta\log2\) and \(1/(2B)-\delta\log2\).
These bounds sum the entire tails even for unbounded \(n/E\).
The remaining coefficient loss is at most \(\delta\log(10/\delta)+o(1)\) in logarithm divided by \(E\), allowing the slow diagonal choice of \(j\).
For the normalized derivative of order \(j\), the upper rate on a fixed disk is at most \(\log(1+(1+B)/L)\) for every fixed \(L>0\).
Letting \(L\) increase and using the lower value at zero proves \(N_j(B)=o(E)\) by the real-root product.
Interlacing with multiplicities increases any interval count by at most one per derivative.
Integration over levels gives the same increment bound for \(N_b\), so (8) applies at \(D+1\) whenever this derivative is nonzero, including a constant derivative.

The stabilizer of a nonempty \(b\)-set has at most \(2b\) elements by following a single point.
Summing distinct-image products and using the dyadic binomial bound for the least common multiple gives a common denominator \(q\operatorname{lcm}(1,\ldots,2d)=e^{O(E)}\) for the retained degrees.
Normalized differentiation only multiplies by integers.
For fixed truncation fraction, arbitrarily large fixed radii control the tail off \(H\), while the maximal defect on \(H\) tends to zero.
Both errors therefore beat every fixed exponential even after multiplying the truncations.
The slow diagonal choice preserves this property, and the constant term one ensures \(m_0\le\deg P_0\).
Rounding the maximum of the required degrees up to an even \(D\) gives \(k<m\le2k\) eventually.
The even approximation and \(V\) both have degree at most \(2k\), so the coefficient error after the change of variable costs at most \((2k+1)2^{2k}\) times the original disk error.
The integer transformation preserves the denominator bound, forcing the middle coefficients to vanish exactly.
Reciprocity pairs the two disjoint ranges and inversion of twice the high range gives (10), including the zero case.

### Local zeros and the odd part

For each fixed small \(r\), the coefficient in (11) gives a lower bound at some point in the disk since \(r^{o(E)}=e^{-o(E)}\).
Dividing out zeros and applying the maximum principle gives (12), also bounding the count in radius \(R_0/8\) by \(O(E)\).
After removing these factors the logarithm of the remaining modulus is harmonic there.
The comparison of the radius \(r\) and \(4r\) disks costs a factor sixteen, uniformly for \(r<R_0/128\).
For removed factors within \(4r\), the scaled integral of the positive part of \(-\log|x-a|\) on \([1,2]\) is at most two for every real \(a\).
The farther factors lose at most a fixed factor \(5/2\) each.
Summing for both functions before selecting the radius gives (14) with an exponent constant independent of \(r\).

On that circle the angular mean of \(zG_i'/G_i\) is the interior zero count with multiplicity.
Each count is at most \(c_1 E/4\), so subtraction of \(M\) gives a mean of magnitude at least \(c_1E/2\).
This yields a lower bound \(e^{-O(E)}\) for the modulus of \(W_0\) somewhere within \(2r\).
Applying the factor estimate on radius \(R_0/2\) bounds the limiting upper fraction of zeros within \(2r\) by \(O(1/\log(1/r))\).
Taking \(r\) down only after the input limit gives the shrinking-disk conclusion.
Removing common zeros costs \(o(E)\) multiplicity.
At each zero of order \(a\) of the reduced quotient's derivative, the identity \(W_0=z^{M+1}G_2^2(G_1/(z^M G_2))'\) shows that \(W_0\) vanishes to order at least \(a\).
Rolle's theorem between the remaining poles thus proves (13) uniformly in the real rescalings.

In (15) the substitution \(z=2t+t^2\) recovers the normalized coefficients of \(C(1+t)\) from orders up to \(\deg C=o(E)\) at cost \(e^{O(E)}\).
The binomial multipliers are at least one, and their upper bound \(2^{m+j}\) combined with the radius \(1/2\) estimate gives convergence with the required bound on radius \(1/8\).
For nonzero \(H_0\), differentiation through order \(2k+1\) kills \(B\) and leaves a nonzero even real-rooted polynomial \(p\).
Opposite root pairs and any even order at zero give one common coefficient sign after evaluation at \(i\sqrt y\).
The corresponding absolute coefficients for \(h^{(k)}(-y)/k!\) are multiplied by \(\rho_j\) with successive ratio \((2j+1)/(2k+2j+3)\).
Pairing indices against the increasing sequence \(L^j\) gives (16) with the indicated direction.
At \(L=5\) this controls the disk of radius four after division by \(H_0(-2)\ne0\).
The Taylor tail at \(-2\) is at most \(1/4\) after \(o(E)\) terms, and dividing a large retained term by its power of two costs only \(e^{o(E)}\).
This verifies (11) for both nonzero components with separate real normalizations.

While a left endpoint root remains, differentiation cannot reduce the count in the half-open interval, since Rolle's theorem also applies in the gap from that endpoint to the first root on its right if one exists.
The square root is a local diffeomorphism and division by it preserves multiplicities there.
After \(\ell\) steps there are still at least \(E-\ell-o(E)>k\) roots counting the endpoint, so the nonzero \(f\) cannot have identically zero \(k\)-th derivative.
The remaining count in \(1<x\le(1+\eta)^2\) is at least \(\min(p_2,p_1+p_2-\ell-k)\), giving (17).
Since \(m-k\sim(1-\alpha)E/2\), (13) or the single-term estimate contradicts this positive linear count.

### Inputs and limits

I checked the uses of versions 1 and 3 directly and confirmed their selected decisions.
Version 3 assumes a negative endpoint for its obstruction.
For the positive sign, a tilt on entries near \(-1\) has activation probability \((1+a_i)/(2+a_i)\) tending to zero, while activation at the exceptional site can give a negative factor.
This explains the comparison with the conditioning step without using its positivity conclusion.

I accept the classical complex and harmonic analysis inputs at statement and application depth.
In [ABR01, second edition, 17 July 2020 copy, 3.4](../../literature/pdf/ABR01.pdf#page=54), dilation to a disk and addition of a positive constant followed by a limit allow nonnegative harmonic functions.
The volume mean in [1.6](../../literature/pdf/ABR01.pdf#page=14) also gives the stated comparison directly.
In Sha23, 14 May 2023, [Theorem 7.43, (7.7)](../../literature/pdf/Sha23.pdf#page=81) applies because (14) excludes boundary zeros and both functions are holomorphic past the circle.
I also checked [Theorem 6.30](../../literature/pdf/Sha23.pdf#page=53) for normalized derivatives on closed disks, [Theorem 7.16](../../literature/pdf/Sha23.pdf#page=69) for uniqueness on the connected unit disk and [Corollary 7.52](../../literature/pdf/Sha23.pdf#page=88) for the holomorphic quotients.
I found no unresolved source or mathematical input at these scopes.
I did not audit the original source proofs, the unrelated parts of the earlier claims or the proof reviewed in R1505.
The result leaves bounded-mass sequences, grouped trace integrality alone and the unrestricted gap unresolved.
This review covers the intermediate claim only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0985_v7.md#statement) | All quantified hypotheses, (1) and (2), either endpoint sign, integral consequence and sequence reduction. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0985_v7.md#degree) | Interpolation, phase confinement, analytic subsequence and applicability of (1) at the top degree. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0985_v7.md#concentration) | Top derivative, sign selection, tail cancellation and uniform bounds (3)–(6). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0985_v7.md#growth) | Coefficient choice, weighted real-root counts, interlacing and (7)–(8). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0985_v7.md#separation) | Denominator, diagonal truncation, transform, exact vanishing and inversion in (9)–(10). |
| [Finding](#finding) | [Local zeros](../../claims/Yin_C_G0985_v7.md#local) | (11)–(14), uniform common radius, angular mean, cancellation and Rolle counts. |
| [Finding](#finding) | [Odd part](../../claims/Yin_C_G0985_v7.md#odd) | Both normalizations in (15), real-root coefficient comparison and (16). |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_G0985_v7.md#contradiction) | Endpoint multiplicities, nonvanishing, (17) and both one-term cases. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0985_v7.md#scope) | Strict fraction, arbitrary length, bounded mass and grouped-coefficient limitation. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0985_v1.md#product) | Matrix and word formula, simultaneous eigenvectors and endpoint identity. |
| [Finding](#finding) | [Grouped coefficients](../../claims/Yin_C_G0985_v1.md#remaining) | Grouping by number of ones compared with separate orbit sums. |
| [Finding](#finding) | [Earlier obstruction](../../claims/Yin_C_G0985_v3.md#statement) | Strict ordinary entries, negative sign and earlier conclusion for comparison. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0985_v3.md#positive) | Exceptional sign and tilted activation probabilities for comparison only. |
| [Finding](#finding) | [Orbit and interpolation estimates](../../claims/Yin_C_G0985_v3.md#degree) | Multiaffine normalization, degree bound, stabilizers, common multiple and interpolation through (5). |
| [Finding](#finding) | [Top derivative](../../claims/Yin_C_G0985_v3.md#concentration) | (6)–(8) including equality at the ordinary endpoints and the sign count. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0985_v3.md#denominators) | Endpoint logarithm, top coefficient lower bound and square-root estimate with factor \(q^{-1/2}\). |
| [Finding](#finding) | [Harnack source record](Yin_R_G1505_v1.md#finding) | ABR01 edition and 3.4 for positive harmonic functions on a disk only. |
| [Finding](#finding) | [Argument principle](../literature/Sha23/Yin_U001.md#rouche-disk) | Sha23 Theorem 7.43, counterclockwise circle with no boundary zeros and counts by order. |
