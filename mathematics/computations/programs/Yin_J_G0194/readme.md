---
author: Yin
---

# Rational primes in translates of two consecutive Mahler records

At the degree-eight record the [all-signature calculation](record_eight_signatures.md#certificate) determines the two original exponent cells for all eligible measures presented through degree 55 and for the entire registered coefficient table.

The [prescribed-exponent calculation on the finite Salem list](prescribed_matches.md#certificate) supplies four quadratic local factors on nonrecord pairs and scalar quotients for the other 61 pairs.

The [two resultant contents](collision_content.md#certificate) test repeated common roots on the true exponent window and give a separate example of a collision on squaring in a Salem polynomial of degree fourteen.

<a id="records"></a>
## The finite records and the arithmetic to verify

Use the [complete catalogue below 1.3](../../../audits/literature/Mos26/readme.md#complete-small-cores) to check the records of degrees eight and ten in the [unrestricted Lehmer task](../../../tasks/Yin_T_G0001_v1.md#contract).
The [exact verifier](record_pair.py) reads the original coefficient rows, compares the Mahler measures with rational cutoffs by Graeffe iteration, and checks the rational root intervals of the selected Salem pair.
It also checks an irreducible reduction and a simple root at 167, certifying that the two fields have product degree.

<a id="quotients"></a>
## Full integer quotients and local lifts

The program recomputes the norms of the three translates below two by integer resultants.
For each it verifies an explicit pair of integer representatives modulo the full norm and checks coprimality with both coordinate discriminants.
It verifies the initial residues, their lifts modulo the square of 59, and the two invertible matrices of Fermat quotients used for unrestricted positive exponent lifts.
The CRT certificates use integer congruences and do not require a probable-prime test on the norm factors.

Run from the repository root with Python, SymPy and the native Mossinghoff table at its [registered location](../../../audits/literature/Mos26/readme.md#complete-small-cores).

~~~text
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0194/record_pair.py
~~~

The [three full moduli](../../../claims/Yin_C_G0901_v377.md#statement) for \((1,1),(2,1),(1,2)\) are pairwise coprime.
The [two local lifting matrices](../../../claims/Yin_C_G0901_v377.md#lift) have determinants 35 and 3 modulo 59.
The original program and an independent computation on the full tensor basis were checked in [R1494](../../../audits/reviews/Yin_R_G0562_v1494.md#finding).
The result for these two records is finite; the local lifting argument allows exponents beyond the real interval.

<a id="residue-minima"></a>
## The two shortest signed trace numerators at each record

The [signed residue calculation](../../../claims/Yin_C_G0904_v203.md#records) uses the same two record polynomials and minimizes over every nonzero integral numerator below the trace degree, identifying opposite signs.
The [verifier](record_residue_minima.py) builds the moment matrix by monic division and compares rational enclosures of the absolute residues at each isolated real root.
It separates both of the first two values from every later candidate, using 13 representatives at degree eight and 40 at degree ten.
The bounds outside the two enumerated moment boxes are also tested.
Run from the repository root with a standard Python interpreter.

~~~text
python -B mathematics/computations/programs/Yin_J_G0194/record_residue_minima.py
~~~

| Reciprocal degree | First numerator | Second numerator | Integer parts of the two variations multiplied by \(10^8\) |
| ---: | --- | --- | --- |
| 8 | \(T\) | \(T+1\) | 63379890, 71211349 |
| 10 | \(T+1\) | \(T^2+T-1\) | 64161179, 68647992 |
