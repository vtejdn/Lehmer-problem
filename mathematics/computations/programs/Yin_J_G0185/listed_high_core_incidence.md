---
author: Yin
---

# Signed incidences and division tests on the 9,292 listed degree-46 through degree-200 inputs

<a id="input"></a>
## Fixed inputs

The [incidence verifier](listed_high_core_incidence.py) selects every row of degree greater than 45 in the [registered coefficient file](../../../literature/pdf/Mos26/AllSmallMeasures_200.txt), using the existing [reciprocal-row decoder and exceptional angle reductions](all_ratio_small_cores.py).
The selected degrees range from 46 to 200.
It checks each polynomial for irreducibility over the integers, reciprocal coefficients, primitive exponent support and distinctness up to reflection.
Certified balls for all roots give \(1<M<13/10\) on each row.
The [field-certificate algorithm](small_core_root_fields.md#certificate) applied to these inputs proves that their root fields contain only the roots of unity \(\pm1\).
Among odd primes through 227, certificates used two primes on 7,462 rows, three on 1,796 rows and four on 34 rows.
The [external enumeration range](../../../audits/literature/MRW08/Yin_U001.md#degree) and [input file description](../../../audits/literature/Mos26/readme.md#complete-small-cores) distinguish the named entries beyond degree 44 from an exhaustive table at those degrees.

<a id="enumeration"></a>
## Bounding exponents and testing their finite-field images

For 9,287 rows, intervals for two different exterior radii and the [coefficient-independent inequalities](../../../claims/Yin_C_G0901_v426.md#radii) give upper bounds for \(u\) and \(v-u\).
Taking the largest selected exterior radius and testing other certified smaller exterior radii permits different pairs to supply the two respective upper bounds.
For five rows, numbered \(1143,1197,1242,1266,1542\), the program instead uses the [two-angle reduction](all_ratio_small_cores.md#angles).
Line 1197 uses the real exterior branch.
The maximum degree on these five inputs is 56; the [extended preliminary bound](../../../claims/Yin_C_G0901_v426.md#finite) verifies use of the same initial limit.

For a selected prime \(p\), find two distinct simple roots \(x,y\) of the input modulo \(p\) for which the order of \(xy\) exceeds every tested exponent.
Primality and the order calculation use exact integers, with trial removals of prime divisors of \(p-1\).
For every remaining possible \(j\) form \((x^j-y^j)/((xy)^j-1)\bmod p\) using a product of the nonzero denominators and a single modular inversion.
Group the admissible short exponents by this value.
At each long exponent query its value and its negative, checking the exponent bounds and \(u+v\ge\deg S\).
This enumerates the solutions to the necessary congruence without iterating over all \(9{,}535{,}542{,}360\) signed pairs represented by the finite bounds.
A second, different prime is chosen by the same rule on every row with a survivor.
The largest prime used by this sieve was \(1{,}001{,}659\).
There were \(11{,}475\) survivors of the first test and none of the second.

<a id="division"></a>
## Simple roots ruling out division modulo signs

The [division verifier](listed_high_core_saturation.py) checks the finite list of prime exponents \(2,3,5,7,11,13,17,19,23,29,31\) from the degree bound.
It uses primes \(p\equiv1\bmod401120980260\) so that \(-1\) is a square modulo \(p\) and every indicated odd exponent divides \(p-1\).
For each exponent \(\ell\) and each input \(S\) it finds a simple root \(a\bmod p\) of \(S\) with \(a^{(p-1)/\ell}\ne1\bmod p\).
Hensel lifting gives the required embedding of the actual root field.
Every row is settled by the first 34 primes in the progression, with the largest \(59{,}767{,}026{,}058{,}741\) used on row 2580.
No prime beyond the 160 initialized primes is needed.

Both verifiers use Python with python-flint and deterministic input order.
The completed commands from the repository root are

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/listed_high_core_incidence.py --workers 4
python -B mathematics/computations/programs/Yin_J_G0185/listed_high_core_saturation.py --workers 3
~~~

The worker setting changes the number of row computations run simultaneously.
