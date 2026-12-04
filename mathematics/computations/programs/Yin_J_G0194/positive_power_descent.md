---
author: Yin
---

# The first Salem power difference with a smaller factor through degree 44

<a id="certificate"></a>
## Complete candidate and exponent windows at the first seventeen inputs

The [verifier](positive_power_descent.py) checks the [first descending difference](../../../claims/Yin_C_G0904_v255.md#first) using the positive Salem orientations in rows 1 through 17 of [Mossinghoff's June table](../../../audits/literature/Mos26b/readme.md).
The source orders the rows and reports completeness for Salem numbers below \(1.3\) through degree 44.
The lower-degree candidates come from the [full small-measure classification](../../../audits/literature/Mos26/readme.md#complete-small-cores), whose reported complete range likewise extends through degree 44.
The argument uses those published classifications and reads coefficients from the local originals.

For each Salem input the verifier checks \(d\le26\), coefficient magnitudes at most one and \(P(117/100)<0\).
The [factor cutoff](../../../claims/Yin_C_G0904_v251.md#salem) with \(r=201/200\) then suffices to restrict all exponents to \(2\le n\le900\), by the rational inequalities checked in the program.
The verifier builds both signs and all substitutions of every candidate core fitting degree \(24\), deduplicates the 408 resulting polynomials and restricts each input to candidate degrees at most \(d-2\).
This includes reducible substitutions, so it cannot discard an irreducible qualifying factor by requiring its substitution to be irreducible.
Ordinary Newton sums for the input, followed by Newton identities at indices \(n,2n,\ldots,dn/2\) and reciprocity, give the full integer difference.
The verifier removes the positive content, rejects impossible monic divisors by polynomial division over \(\mathbb F_2\), and performs exact integer monic division on every remaining candidate.
Across 15,283 input-exponent pairs this leaves 5,454 exact divisions.

Exactly five candidates divide, at \((2,17),(12,4),(16,3),(17,2),(17,11)\), where the first coordinate is the Salem rank.
Each is verified irreducible over \(\mathbb Q\).
For each one, [iterated Graeffe comparison](../Yin_J_G0188/radial_cores.py) separates its full measure and the input measure by a rational strictly between them.
Only \((17,2)\) gives the lower measure, and its entire difference is checked coefficientwise against \(-2X^2F\).
For rank 43 the verifier separately checks the exact product at exponent four with the reflected degree-ten Lehmer polynomial.
This last witness uses no exhaustive exponent or factor search at rank 43.

Run from the repository root with Python and SymPy, with the two local originals at the paths specified above.

~~~sh
python -B mathematics/computations/programs/Yin_J_G0194/positive_power_descent.py
~~~

The verifier ran successfully on 2026-12-04 and confirmed the five factor occurrences and the rank-43 product.
