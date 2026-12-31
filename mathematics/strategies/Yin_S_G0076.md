---
author: Yin
---

# Rational parametrizations with unit modulus on the imaginary axis

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | The uniform gap excludes the construction with rational nodes. I assigned the new modular unit mechanism to a separate route. |

## Route

| Field | Value |
| --- | --- |
| disposition | refuted |
| priority | The bound is uniform over all rational nodes and direction counts. Keep the angular identity for other source curves. |

<a id="mechanism"></a>
## A parametrized curve and its two costs

On 31 December 2026 UTC I selected this new construction under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common objective](../tasks/Yin_T_G0002_v1.md#contract).
I requested a new global mechanism because the [sharp multiplicity equivalence](../claims/Yin_C_G1008_v7.md#statement) realizes a prescribed factor and the [mixed separation bound](../claims/Yin_C_G1010_v6.md#statement) requires a positive threshold.
A strategy delegate proposed using the unit modulus of the sections of a rational filter.
This construction has a separate arithmetic test before the [conditional logarithm comparison](Yin_S_G0038.md#mechanism) could be useful.

For distinct positive rational numbers \(r_i\) take
\[
       h_i(t)=\frac{t-r_i}{t+r_i},\qquad
       f(t)=\prod_i h_i(t)^{a_i},\qquad
       g(t)=\prod_i h_i(t)^{b_i},
\]
where the nonzero integer vectors \(w_i=(a_i,b_i)\) span two dimensions.
The primitive implicit equation of \((f,g)\) is integral.
On the imaginary axis both coordinates have modulus one.
One must control all the other preimages above the unit circle and the leading coefficient of the equation.
The [Lawton specialization statement](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) would then transfer small positive measures one curve at a time.

<a id="first"></a>
## Test all directions at the same nodes

The [face estimate](../claims/Yin_C_G0901_v78.md#faces) and [width comparison](../claims/Yin_C_G0954_v1.md#width) motivate a first test before estimating the integrals.
For \(D_{ij}=\det(w_i,w_j)\), the proposed condition is
\[
        \prod_{j\ne i}
             \left|\frac{r_i-r_j}{r_i+r_j}\right|^{D_{ij}}=1
                  \qquad\text{for every }i .
\]
I requested a proof of necessity and a test at a geometric sequence of nodes.
For general rational nodes the same two lists have to work at all primes.
I will test the simultaneous condition, including whether a choice that passes it also avoids other losses in the primitive implicit equation.

<a id="tests"></a>
## Which rational nodes can obey all rows?

The [whole-fiber integral and the face test](../claims/Yin_C_G1012_v1.md#statement) establish necessity of the proposed equations below \(\log 2\).
They exclude geometric nodes with arbitrary integer gaps at every rational ratio greater than one.
The [grounded residue trees](../claims/Yin_C_G1012_v2.md#energy) require opposite vectors with the stated arithmetic property on at least two lines.
The same investigation gives [unit vertex coefficients and zero measure on each proper face](../claims/Yin_C_G1012_v2.md#statement) when the equations hold.

For opposite pairs with distinct lines the common-product and one-exception cases fail.
For two distinct products the [finite divisor bound](../claims/Yin_C_G1012_v3.md#statement) determines a finite list for one class after the other has been specified.
With two prescribed pairs in one class it gives a decision procedure.
I also proved that [near every complete rational arithmetic progression](../claims/Yin_C_G1012_v5.md#statement) a fixed positive proportion of the separate rows must fail, even after some omissions and additions.
Neither result requires a bound on the exponents.

<a id="uniform"></a>
## Uniform exclusion of the construction

On 31 December 2026 UTC I ruled out the proposed construction over all positive rational nodes.
The [two independent reviews and the decision](../claims/Yin_C_G1012_v4.md#decision-uniform-rational-gap) cover the integral formula, the arithmetic at every prime and the reduction to covering degree one.
With two independent exponent lists the primitive equation has
\[
 m(F)\ge1/128,\qquad
 m(F)\ge\log 2\quad(N\ge3).
\]
Here \(N\) counts the unoriented lines.
With at least three lines and the simultaneous equations, the stronger conclusion is \(m(F)>\log 3\).

The decisive change was to test the [median of the two projections and zero](../claims/Yin_C_G1012_v4.md#median).
The measure times the covering degree is the sum of a positive Dirichlet integral and [integer discrepancies weighted by the logarithms of primes](../claims/Yin_C_G1012_v4.md#finite).
After [rational descent](../claims/Yin_C_G1012_v4.md#descent) the vanishing of every discrepancy would allow separate tests of the lines and force at most two of them.
The [real example](../claims/Yin_C_G1012_v4.md#example) permits small projected integrals despite all the real row equations.

This closes the rational construction even if the remaining equations have solutions.
The [modular curve approach](Yin_S_G0077.md#mechanism) uses a varying source curve.
It requires separate arithmetic and estimates on the actual branches.
