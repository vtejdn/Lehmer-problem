---
author: Yin
---

# Rational parametrizations with unit modulus on the imaginary axis

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Construct primitive curves of small positive measure without prescribing a small polynomial and test their simultaneous valuation constraints. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine whether rational nodes and two independent exponent lists can pass all face constraints with unboundedly many directions. |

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
