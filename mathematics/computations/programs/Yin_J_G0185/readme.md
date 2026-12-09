---
author: Yin
---

# Salem units in the consecutive-coefficient family

The [joint trace-orbit verifier at seven](seven_trace_orbits.md#certificate) reproduces whole-section exclusions at displacements 509253 and 1018443.
The [eight Euler tests](five_power_character.md#checks) check the base orders in the two fifth-power towers.

<a id="coefficient-orbit-scans"></a>
## Finite coefficient-orbit scans at heights seven and twenty-three

For the [strict cutoff proof](../../../claims/Yin_C_G0901_v610.md#statement), run `python -B receiver-height23-cutoff.py` from this directory.
This exact standard-library program verifies both rational interval enumerations and the final binary orbit check.
For the [extended two-character screens](../../../claims/Yin_C_G0901_v615.md#results), run `python -B receiver-extended-degree-scan.py 7` and `python -B receiver-extended-degree-scan.py 23` in the same directory (Python 3.12 was used).
Both programs depend only on fixed parameters in this group and print the results without producing files.
The extended program reports pairs \((j,n)\), where \(j\) is the multiplier of the original minimum degree step and \(n\) the displacement.
Survival is a set of independent local necessary conditions, not the existence of a unit, nor even compatibility of the orbit selections over the rationals.
The receiving-side programs were written and run independently of the submitted code.

<a id="height-twenty-three-conductors"></a>
## Finite conductor certificates at height twenty-three

Run `python -B receiver-height23-finite.py` in this directory to verify the [modulo-5040 tables](../../../claims/Yin_C_G0901_v608.md#statement) and the [order-27 image](../../../claims/Yin_C_G0901_v609.md#statement).
Then run `python -B receiver-height23-eleven.py` to verify the [eleventh and twenty-second trace allocations](../../../claims/Yin_C_G0901_v612.md#statement); this script reuses the first script's integer arithmetic.
The inputs are the monic quotient polynomials, fixed rows, and residue marks specified in the claims and encoded in the two programs.
No input file, external package, or submitted program is needed.
The checks are for the stated finite character images and exact norms; their interpretation for an actual unit requires the proofs in the claims.

The [complete classification through nonunit degree 32](complement_census.md#census) gives the minimum nonunit degree eight among consecutive-coefficient parents with a nontorsion unit.
The [original-exponent search at Lehmer's measure](sublehmer_complement.md#census) permits arbitrary coprime coefficient magnitudes and excludes every factor strictly between one and Lehmer's measure through nonunit degree 128.

For the degree-six Salem root, [certified angle bounds](salem_incidence.md#certificate) reduce both exponents to a finite range and the [complete rational coefficient test](salem_incidence.md#enumeration) leaves only the original height-two witness.
At the degree-ten and degree-eight records, [separate angle certificates](record_salem_incidence.md#angles) and the [original power-basis enumeration](record_salem_incidence.md#enumeration) give zero and one rational signed incidence, respectively, including nonprimitive exponents.
For all 944 primitive inputs through degree 45 the [all-exponent signed incidence calculation](all_ratio_small_cores.md#certificate) leaves the degree-eight monic example.
The [small-prime field certificates](small_core_root_fields.md#certificate) identify the roots of unity of every source field.
Two other monic parents have [three distinct degree-eight unit factors with a nonreal exterior pair](all_ratio_small_cores.md#witnesses).
For all 9,292 higher-degree entries of the registered table, the [two-prime incidence sieve](listed_high_core_incidence.md#enumeration) and [division certificates](listed_high_core_incidence.md#division) exclude all signed sections on their complete multiplicative lines.
Two [nonmonic parents with degree-76 irreducible remainders](two_coefficient_packets.md#parents) illustrate the independent restrictions from the two coefficient primes.

Run `python -B mathematics/computations/programs/Yin_J_G0185/plastic_local_lines.py` from the repository root to verify the two delay sieves for the [Salem lines approaching the plastic number](../../../claims/Yin_C_G0901_v435.md#sieve).
The [integer calculation](plastic_local_lines.py) checks every delay residue and the 25 small-delay places.
The `--tables` option prints each nonzero exponent branch at the two representative delays.
The [quartic short-exponent calculation](quartic_short_square.md#classes) checks every odd residue at the three split primes and certifies the first differences used for [the complete Salem classification](../../../claims/Yin_C_G0901_v454.md#statement).

<a id="sextic-short-two"></a>
For the [two sextic Salem minima at short exponent two](../../../claims/Yin_C_G0901_v462.md#indices), run `python -B mathematics/computations/programs/Yin_J_G0185/sextic_short_square.py` from the repository root with Python 3.8 or later.
The [integer calculation](sextic_short_square.py) tested every pair of the six roots at every odd exponent class modulo 192 and 156 for each sign, then lifted the first two roots modulo \(193^2\) and \(157^2\).
At 193 it returned the classes \(13,179\) for the minus sign with first differences \(161,147\); at 157 it returned \(5,151\) for the plus sign with first differences \(7,58\).
The other sign had no surviving class at either prime.
The [octic trace census](octic_short_square.md#certificate) tests all six surviving trace minima through the golden ratio and lifts the only two residue classes at three.

The [whole-parent rational moments](whole_parent_moments.md#moments) exclude unit factors at short exponent two, height three and long exponents 9999 and 10001.
The [reconstruction from lifted power sums](moment_unit_recovery.md#recovery) returns the height-two Salem sextic at its original exponent and checks repeated factors whose roots coincide after powering.

At the prime long exponents 911 and 9901, the [complete orbit products](prime_long_endpoints.md#products) test the required endpoint after checking the factor degrees.
For the first nonunit pole the [all-height census](dense_trace_census.md#census) excludes all grids through trace degree forty and gives additional fixed-height ranges.
On the original binary short-exponent rows, the [coefficient-sum calculation](rank_two_rows.md#census) tests every half-degree class for even height exponents through 36, and through 256 when the short exponent is two.
At primitive short exponent five, the [certified ideal class computation](quintic_ideal_classes.md#census) excludes four small heights by their ordinary classes and \(q=3^8-1\) by a ray class of order \(45\).
The [joint residue computation](quintic_joint_residues.md#census) gives the full exclusion for \(3\le q\le30\), including the square-class conflict at height 29.
At \(q=2\), the [explicit degree-51 trace pencil](explicit_quintic_pencil.md#construction) realizes the exact pole and endpoint data in irreducible integral polynomials.
For one specified member, [exact real and five-adic checks at \(v=7501\)](explicit_quintic_real.md#witness) confirm the two approximations and a large additional exterior conjugate.
At height forty, the [degree-192 long Salem minimum](long_norm_salem_control.md#census) has the prescribed norm and twenty-four base-81 digits of its coefficient class, while its endpoint has 3-adic valuation 104 against the required 760.
For the remaining ramified height two, the [positive unit basis](ramified_quintic_units.gp) determines the [exact integral generator lattice](../../../claims/Yin_C_G0901_v242.md#lattice).
From the repository root, `gp.exe -fq -s 256M mathematics/computations/programs/Yin_J_G0185/ramified_quintic_units.gp` certifies the field and verifies the two unit norms, free index one and the natural unit identity in GP 2.17.4.
It prints the four integer checks and `Positive unit basis verified.` on success.

The coefficients \(2,3\) give a nonmonic parent with a degree-six Salem factor. [Exact witness and finite search](witnesses.md#witness)
The [catalogue test](catalogue.md#catalogue) treats the 72 retained Salem numbers, including a degree-eight witness at \(q=1\), and also examines [parents with short exponent one](catalogue.md#short-one).
At short exponent one, the degree-six witness and its sign changes give the [complete classification for \(q\ge2\) through primitive degree 44](short_one.md#classification).
The [trace discriminants at \((q,v)=(3,254),(3,432),(5,430)\)](short_one_trace_discriminants.md#census) are squarefree and give irreducibility at every dilation.
Their [independent computation](../../../audits/reviews/Yin_R_G0562_v1447.md#finding) also verifies the three endpoint primes and the finite-field factorizations.
For arbitrary primitive \(u,v\) with \(v>(2q+1)u\), the [quadratic evaluator](primitive_trace_critical.md#evaluation) returns the full discriminant or the signed scalar modulo a specified integer.
The [301-digit exponent calculation](primitive_trace_critical.md#long) verifies two local residues.
At actual split primes the [one-prime reconstruction](trace_factor_recovery.md#census) recovers the sextic unit at 139 and excludes every factor allocation on three other directions, including at the composite height 57.
On the height-two tower containing that sextic, [eight finite-field certificates](salem_witness_tower.md#rows) complete the degree exclusions below the analytic cutoff.
For primitive units with one exterior reciprocal pair, the same sextic gives the [complete degree-44 classification in all directions](salem_directions.md#classification).

For each of Mossinghoff's 10,236 listed small-measure polynomials, the [pole and endpoint norms](pole_catalogue.md#endpoint) exclude its roots and their negatives as short coordinates possessing an integral graph partner at any \(q\ge2\).
For \(q\ge5\), testing [every admissible short power of the 944 generators through degree 44](power_catalogue.md#coverage) shows that a primitive unit root must have even degree at least 46.
For a prescribed trace grid, the [pole-weighted coefficient bounds](trace_grid.md#pole-weights) leave at most one candidate for a given positive pole value at every \(q\ge2\).
The [signed reconstruction](trace_grid.md#solver) also recovers the known cubic in the [control run](trace_grid.md#runs).
At \(q=40\) the [original degree sieve](lobatto_digits.md#results) and the [weighted moment sieve](grid_moment_digits.md#census) use both pole congruences; the latter reaches \(10^{24}\) for the two specified families of reference grids and their neighborhoods.
The [adaptive trial](adaptive_grid.md#trials) passes sixteen coefficients at \(q=5\) and degree 981, while [integer point evaluations](integer_grid_values.md#trials) exclude the full polynomial on every one of the five tested grid neighborhoods.
The [grid-independent Newton sum search](free_trace_moments.md#census) excludes every trace degree from two through 4500 at \(q=40\) on the first nonunit branch.
The [two cubic controls](free_trace_moments.md#controls) compare this search with the strict moment matrix test on one integral grid.
Sharing a [discriminant bound across Newton sums](reflected_trace_search.md#census) extends the all-grid exclusion through trace degree 100000 at height forty and 200000 at height one hundred.

<a id="exclusion"></a>
## Exclusion at every coefficient height and dilation

Let \(\lambda>1\) be the largest real zero of the [classical Lehmer polynomial](../../../ledger/Yin_L_G0462_v150.md#lehmer)
\[
 F(X)=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1.
\]
For every integer \(q\ge1\), \(|a|=q,\ |b|=q+1\), \(\epsilon=\pm1\), and integers \(0<U<V\),
\[
 a(1+\epsilon\lambda^{U+V})+b(\lambda^U+\epsilon\lambda^V)\ne0.
\]
This includes all common dilations \(U=gu,\ V=gv\) and all conjugates of \(\lambda\), since the parent has rational coefficients.
Existence along a sequence \(q\to\infty\) remains open.

Write \(T=\lambda^U,\ Y=\lambda^V\).
The numbers \(1+\epsilon TY\) and \(T+\epsilon Y\) have the same sign because \(1<T<Y\).
Thus any equality requires \(b/a=-(q+1)/q\), and solving for \(Y\) gives
\[
 Y=\frac{(q+1)T-q}{|qT-(q+1)|},\qquad \epsilon=\operatorname{sgn}(qT-(q+1)).
\]
The numerator is positive and a zero denominator cannot solve the original equation.
The [exterior radius bound](../../../claims/Yin_C_G0345_v869.md#radius) gives \(U\log\lambda<\operatorname{arcosh}(1+1/q)\), or \(q<2T/(T-1)^2\).
For nonprimitive \((U,V)\) apply it at \(\lambda^{\gcd(U,V)}\) with the primitive exponents.

Put \(l=117628/100000,\ h=117629/100000\).
Exact substitution gives \(F(l)<0<F(h)\), and \(F(1+X)\) has one coefficient sign change, so \(l<\lambda<h\) by Descartes’ rule.
The function \(2T/(T-1)^2\) decreases for \(T>1\).
At each \(U\) we therefore take \(q\le\lfloor2l^U/(l^U-1)^2\rfloor\), which vanishes at \(U=9\) and every larger \(U\).
For each remaining \((q,U)\), the range \([q l^U-(q+1),q h^U-(q+1)]\) omits zero.
Divide \((q+1)h^U-q\) by the smaller absolute endpoint to obtain a rational upper bound on \(Y\).
Keep \(V>U\) whenever \(l^V\) is at most this bound.

| \(U\) | Maximum \(q\) in the radius test | Remaining triples \((q,U,V)\) | Largest remaining \(V\) |
| ---: | ---: | ---: | ---: |
| 1 | 75 | 157 | 22 |
| 2 | 18 | 57 | 17 |
| 3 | 8 | 29 | 14 |
| 4 | 4 | 24 | 21 |
| 5 | 2 | 13 | 16 |
| 6 | 1 | 5 | 11 |
| 7 | 1 | 2 | 9 |
| 8 | 1 | 0 | — |

All 287 candidates have \(0<V-U<V+U\le30\).
Over \(\mathbb F_2\), the program checks \(X^{31}\equiv1\bmod\overline F\), and \(F(1)=-1\).
Thus each root of \(\overline F\) has order 31, since 31 is prime.
If \(F\) and an integral parent shared a root, their common monic minimal factor would divide both over \(\mathbb Z\), since \(F\) is monic.
Its reduction modulo two keeps its positive degree.
The parent reduces to \(X^U(1+X^{V-U})\) at even \(q\) and \(1+X^{V+U}\) at odd \(q\).
Its nonzero roots therefore have order dividing \(V-U\) or \(V+U\), both strictly between zero and 31.
This contradiction excludes each candidate.

<a id="reproduction"></a>
## Reproduction

Run the [certificate](lehmer_unit.py) from the repository root with Python 3 and its standard library.

~~~~powershell
python mathematics/computations/programs/Yin_J_G0185/lehmer_unit.py
~~~~

The program uses rational arithmetic for the enclosure and exponent bounds.
It also calculates the remainder of each signed parent by \(F\) over the integers by successive multiplication of \(1\) by \(X\) modulo \(F\).
All 287 remainders are nonzero.
The binary order argument excludes common roots independently of any irreducibility test on \(F\).
