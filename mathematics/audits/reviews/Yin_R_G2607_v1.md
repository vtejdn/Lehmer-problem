---
author: Yin
---

# Matching interior zeros under a radial height bound

<a id="finding"></a>
## Independent review of C147 v320

At 2026-12-29T07:19 UTC I found the full statement and proof of [C147 v320](../../claims/Yin_C_G0147_v320.md#statement) valid at the source scope below.
The unassessed candidate had SHA-256 `7D6D9E0C1C8CA42BEF602888361A35CDE39EC8236CA8D60B358CDB513305B584`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the upstream decisions, earlier findings and source evidence.
I received no development discussion or author defense.

### The short relation and the choice of constants

On the full circle, if an irreducible factor divides just one row, cross multiplication forces it to divide the corresponding member of every exact integral presentation.
Thus C147 v199 (2) and C944 v28 (2) give the stated comparison for a nontorsion factor.
On the smaller circle, removing the two initial powers separately multiplies the maximum by at most \(e\), preserves all nonzero zeros and leaves \(W\) in the first row since \(W(0)\ne0\).
The new radial height lies in \([0,H+1]\) by the nonzero integer constant of the second row.
The local estimate in C147 v319 applies directly at \(j=N\), independently of the degrees and without a condition on \(A+B\).
In that construction the rescaled coefficients through \(N\) cost at most a factor \(e\), and the shifts control every possible set of rank increases.
The first surviving integer coefficient through \(s_0+N\) would give a difference of at least four before rounding on one of those rows.
After shifting and truncation the nonzero constant pair satisfies \(A(0)Q(0)=B(0)P(0)\), so both constants survive.
The box cardinality and coefficient bound now give a single integer \(L(H)\) for the combined length.

Any nonzero integral polynomial of length at most \(L\) uses at most \(L\) exponents.
Taking these as generators and padding with zeros gives \(n=L,\ R=1\) and logarithmic length at most \(\log L\) in C944 v28 (2).
Every positive-measure irreducible factor of \(W\) has nonzero nontorsion roots, since \(W(0)\ne0\) and a monic irreducible factor with a root of unity has measure zero.
Thus the resulting positive lower bound can serve as \(\delta_H\) before choosing \(\eta\).
The alternative coprimality hypothesis supplies precisely the exclusion needed below.

One of the \(L+1\) half-open intervals misses both supports, so every discarded term has exponent strictly above \(J\), even for an integral endpoint.
This proves (3) also for an identically zero determinant.
The common analytic denominator works for the real rescaled pair because reflection of interior zeros preserves boundary modulus and circle zeros give integrable logarithms with the radial limit in \(L^2\).
Its value at zero and the second constant give \(|g(0)|\ge e^{-H-1}\).
When \(t_\alpha>1/N\), the maximum principle on circles tending to the unit circle bounds the normalized determinant at \(u=\alpha/r\) by \(L|u|^{\lfloor J\rfloor+1}\).
Since \(f(u)=0\), this bounds \(|g(u)P_0(\alpha)|\).
Using \(\log|u|=1/N-t_\alpha<0\) and \(J/N\le1\) gives (4) whenever \(g(u)\ne0\).

### The loss at unmatched roots

Monicity and \(|W(0)|=1\) make both the total exterior logarithmic weight and the total interior weight equal to \(\mu\), giving the two modulus bounds.
The omitted-root determinant uses \(D-1\) rows and powers through \(D-2\), including the singleton determinant one for \(D=2\).
Its upper bound and the full discriminant lower bound give the claimed lower bound on the product of distances from the omitted root.
The sum of positive logarithms of these distances is at most \((D-1)(H+\log 2)\), so the negative logarithms in absolute value cost \(O_H(D\log(2D))\) as well.
The nearest-root triangle inequality then proves (5), even in a tie.

For \(1/N\le t_0/4\), the points in \(U\) give \(|u|\le e^{-3t_0/4}\) and \(g(u)\ne0\).
The denominator has no interior zeros, so the removed zeros correspond with multiplicity to zeros of the second row before rescaling.
The finite disk factors have modulus tending uniformly to one on increasing circles.
After division the quotient is bounded by one and is zero-free on the closed disk of radius \(e^{-t_0/2}\), including the boundary.
Its loss at zero plus the sum of removed logarithmic weights is at most \(H+1\).
This bounds the count by \(2(H+1)/t_0\) and permits the Poisson estimate with relative radius at most \(e^{-t_0/4}\).
The harmonic part therefore costs \(O_H(D/t_0)\) in total.

Each disk factor costs at most \(\log 2+\log^+(1/|\alpha-rv|)\), since \(|u-v|=|\alpha-rv|/r\) and \(|1-\bar v u|\le2\).
For this \(v\) only one nearest root can require a separate bound, and if it belongs to \(U\) the distance exceeds \(\rho\).
Thus (5) charges \(\log(1/\rho)\) at most once per removed zero, giving (6) even for repeated zeros of \(B\).

### Resultant and matching

The integral resultant is nonzero even when \(P_0\) is constant.
On the complementary roots the degree cost is at most \(\kappa J\mu\) by the exterior weight identity.
Since \(t_0^{-1}\le\max(H/2,1/\kappa)D/\mu\), the other positive errors divided by \(N\mu\) are at most \(K_{H,\eta}(C^{-1}+c)\) with \(K_{H,\eta}\) independent of \(c,C\).
One may first choose \(c\) and then enlarge \(C\) to make this at most \(\kappa a\) and ensure the radius condition.
Using \(J\ge aN\) leaves at most \(2\kappa\mu\) unmatched above the cutoff and \(Dt_0\le\kappa\mu\) below it.

Positive total measure gives a nontorsion factor even under the alternative hypothesis.
Voutier's Corollary 2 applies to its individual degree \(d\le D\) for \(d\ge2\), and any nonzero rational nontorsion number has logarithmic measure at least \(\log 2\).
Thus \(\mu\gg\log^{-3}(3D)\), so increasing \(C\) makes the disks of radius \(\rho\) disjoint and ensures \(2De^H\rho\le\kappa\mu\) and \(\rho\le e^{-H}/2\) uniformly.
Every chosen zero is nonzero and interior, and the change in each logarithmic radius is at most \(2e^H\rho\).
The two retained weights are therefore at least \((1-3\kappa)\mu\) and \((1-4\kappa)\mu\), both sufficient for (2).
Jensen's formula for the second row after monomial removal gives the measure bound and the zero-free consequence.

As a check on the last qualification, for any admissible \(W\) and fixed sufficiently large \(N\), take \(A=W\) and \(B=W+z^k\).
They are coprime, and as \(k\) grows their radial joint height tends to the radial mean for \(W\) by domination between the integrable log modulus of \(W\) and a constant.
This mean is strictly below \(\mu\) by Jensen's formula since at least one root is interior and \(r<1\).
This check makes no existence assertion about \(W\) of arbitrarily small measure.

### Evidence and limits

The pre-assessment texts of C147 v319 and C944 v28 match the digests in R2604 and R2532.
For C147 v199 omitting the definition label and its following space recovers the digest in R1473.
I used those reviews for the unchanged upstream results and checked the applications above.
I found no missing source support for these uses at the recorded inspection depths.
C944 v28 retains the geometric scope of Nguyen-Dang, Hexagon 2612.05226v1, and the reliance on the reported external kernel checks and correspondence of the exported Witt declarations with the pinned source.
The alternative using direct coprimality avoids that input.
I used the existing source inspections without rereading the original publications, repeating the external builds or independently reauditing the whole upstream chain.
I did not review strategy or authorization history, unrelated applications or any Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v320.md#origin) | Full-circle comparison for a factor of one row and the finite-radius question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v320.md#statement) | All quantifiers, original orders, unrestricted degrees, common factors, both weight bounds, distance, distinctness and the measure consequence. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0147_v320.md#gap) | Removal of powers, uniform length, factor exclusion and its alternative, truncation and the analytic estimate (3)–(4). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v320.md#separation) | Both bounds in (5), deleted determinant and nearest-root choice. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0147_v320.md#loss) | Interior cutoff, multiplicities, harmonic estimate and the single exceptional charge in (6). |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0147_v320.md#resultant) | Coprimality, order of constant choices, discarded weight, disjoint disks, logarithmic errors and final qualifications. |
| [Finding](#finding) | [Full circle](../../claims/Yin_C_G0147_v199.md#height) | Exact short presentation in (2) for the opening comparison. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real rescaling, integrable boundary logarithms, normalization at zero and disk bounds. |
| [Finding](#finding) | [Local pair](../../claims/Yin_C_G0147_v319.md#local) | Estimate (2) for height at most \(H+1\), both constants and uniform length at \(j=N\). |
| [Finding](#finding) | [Shift set](../../claims/Yin_C_G0147_v310.md#shifts) | Universal choice of row indices in (2) as used by the local pair. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0147_v293.md#rows) | First nonzero row and rounded entropy bound used in the finite segment. |
| [Finding](#finding) | [Factor bound](../../claims/Yin_C_G0944_v28.md#statement) | Estimate (2) with at most \(L\) generators, radius one and logarithmic length at most \(\log L\). |
| [Finding](#finding) | [Given coefficients](../../claims/Yin_C_G0944_v28.md#conclusion) | Passage to (2) for the original length bound. |
| [Finding](#finding) | [Individual poles](../../claims/Yin_C_G0944_v28.md#applications) | Full-circle comparison after cancellation and interpretation for short relations. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0345_v707.md#resultants) | Row norm comparison only, applied here to the remaining \(D-1\) roots. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, monomial invariance and root weights. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with nonzero center and possible boundary zeros. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, total mass and reproduction for the harmonic loss on a closed subdisk. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of individual degree at least two. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, (33) and the Vandermonde row estimate. |
| [Finding](#finding) | [Arithmetic evidence](../literature/ND26/Yin_U001.md#conclusion) | Scope of Theorem 2.1 used upstream in C944 v28. |
| [Finding](#finding) | [Witt evidence](../literature/Ser26/Yin_U001.md#verification) | Reported checks and correspondence assumption for the two-step input. |
| [Finding](#finding) | [Geometric evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Recorded geometric verification depth and limits in C944 v28. |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Independent coverage of the local pair construction and its shift and rank inputs. |
| [Finding](#finding) | [R2532](Yin_R_G2532_v1.md#finding) | Independent coverage of the individual factor estimate and its source qualifications. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of the full-circle pair and the common denominator. |
