---
author: Yin
---

# Integral corrections with cyclotomic poles and a fixed reduction

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Produce a quotient with the original orbit of poles by correcting a logarithmic derivative modulo one prime. Test whether all prescribed residues can be realized with small logarithmic cost, even with repeated auxiliary poles. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine whether very large primes can escape the signed estimate. Test the actual residue identity on two conjugates, with the number of exponents allowed to grow. |

<a id="mechanism"></a>
## Prescribe the reduction of a rational function

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed a test under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I selected this route after comparing the eligible strategies again.
The [two end constructions](Yin_S_G0091.md#completion) give no bounded logarithmic determinant with nonzero remainder.
The earlier [correction at a period](../claims/Yin_C_G0992_v10.md#statement) controlled discrete values or absolute residues in one presentation.
Here the denominator can have arbitrary cyclotomic factors and multiplicities, with an exact reduction at the chosen prime.

For a shrinking reciprocal record \(P\) of degree \(d\), take a prime \(p>d\), put \(R=dP-XP'\), and seek an integer Laurent polynomial \(E\) and a cyclotomic product \(C\) such that \(E/C\) reduces to \(R/P\) in \(\mathbb F_p(X)\).
The polynomial \((PE-CR)/p\) retains the required poles over the original orbit when divided by \(PC\).
An upper estimate for the positive logarithmic integral of \(E/(pC)\) of order \(o(\log(1/m(P)))\) on a suitable subsequence would suffice by the [whole pole bound](../claims/Yin_C_G0904_v309.md#orders) and the [circle estimate](../claims/Yin_C_G0992_v1.md#circle).

Test the minimum support required by the actual reduction and the cost of the same powers with their actual signs.
In particular, two different binomial denominators allow two groups of orders.
A large number of terms by itself gives no lower bound for the signed logarithmic integral.
Curtail the support test if this distinction persists, unless an additional restriction uses the small total measure of the original polynomial.

<a id="degree"></a>
## Dependence on the original degree

On 1 January 2027 UTC I adopted the [primitive order test](../claims/Yin_C_G1028_v1.md#statement) for arbitrary auxiliary multiplicities.
The [boundary family](../claims/Yin_C_G1028_v1.md#example) permits a bounded signed cost and requires growing support at large measure.
The [separate section bounds](../claims/Yin_C_G1028_v2.md#statement) exclude a small centered Euclidean norm for any fixed number of binomial denominators on shrinking records.
They do not justify adding the logarithmic integrals of the sections to estimate the full integral.
I curtail that use of the support count.

The [compression preserving the residue at every original root](../claims/Yin_C_G1028_v3.md#statement) gives a sparse denominator with a bound on its span before common division.
On the other hand [a minimal subsum and a determinant at the same prime](../claims/Yin_C_G1028_v4.md#statement) restrict the multiplicity of the reduced roots and the number that can occupy a coset.
I combined these tests using the same denominator for both purposes.
The [resulting estimate for the actual signed integral](../claims/Yin_C_G1028_v5.md#statement) gives a lower bound of \(\tfrac18\log\log\log d-O(1)\) throughout the prime range in (3) there.
For larger primes (4) retains a quantitative restriction.
This leaves open the existence of an opposing upper bound under the hypotheses on the original orbit.

I assigned a test of the remaining primes using the two conjugates in the equation obtained by eliminating the rational scalar.
The [fixed support theorem](../claims/Yin_C_G0933_v58.md#statement) charges a fixed positive power of the field degree.
Before proceeding further, check both the varying support and that field cost on the same pair.
The [radical construction](Yin_S_G0095.md#mechanism) tests a different source of integral expansions on the same orbit.
