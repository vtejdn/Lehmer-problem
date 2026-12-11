---
author: Yin
---

# Review of negative-constant seeds for Boyd's 45 Salem traces

<a id="finding"></a>
## Endpoint classification and the complete interlacer census

On 11 December 2026 at 03:09 UTC an agent for Yin independently reviewed the four sections of G0147 v108 and the program, reproduction instructions, and two tables of J0200 against the 45 fixed inputs of J0164.
The reviewer received the fixed candidates and did not participate in their development or consult development discussions, author explanations, or previous findings about these candidates.

### The two endpoints

The complementary minor for the normalized cyclic vector gives \(F/B=R/g\), with \(g\) the positive leading coefficient of the integral numerator of the unscaled transform.
Positive residues give a unique simple zero in each open gap.
On the interval from \(1\) to the positive exterior pole, the exterior inverse equation gives \(R(2)\le 1-n\), so the last zero lies at or below \(2\).
This branch argument is independent of the mass normalization in the sparse-multiple application.
Since the smallest trace node exceeds \(-2\), the left endpoint cannot occur as a root of \(F\).

For \(R=gF/B\), the values of \(z-n-R(z+z^{-1})\) at \(1\) and \(-1\) are \(1-n+g\alpha\) and \(-1-n+g\beta\).
The function is strictly increasing on each real exterior interval, with a jump from \(+\infty\) to \(-\infty\) at the positive exterior pole.
Its imaginary part excludes a nonreal zero on or outside the unit circle, since \(\operatorname{Im}(z+z^{-1})=(1-|z|^{-2})\operatorname{Im}z\) and a positive-residue Cauchy transform reverses the sign off the real axis.
A pole itself cannot be a zero of \(H\) because \(B\) and \(F\) are coprime.
The asserted inequalities therefore leave one simple positive exterior zero and permit only a simple endpoint zero at \(-1\).
At an endpoint root the derivative of the difference is one and \(P(\pm1)\ne0\).
Removing \(z+1\) when present leaves a monic polynomial of constant \(-n\) whose other roots lie strictly inside the unit disk.
An additional monic integral factor would have nonzero integer constant of modulus less than one.
The resulting minimum is nonlinear and nonreciprocal.
If its roots were closed under inversion, comparing the leading and constant coefficients with its reversal would force \(n=1\) and \(h^*=-h\), implying \(h(1)=0\).
Reversal gives the two displayed associates, and substitution in the defining transform recovers \(gF/B\).

Conversely the identity \((z^2-1)hP=H(zh-h^*)\) follows from that same defining transform.
The nonreciprocal irreducible \(h\) is coprime to \(zh-h^*\).
Thus \(H/h\) is monic and divides \(z^2-1\), since \(H\) is coprime to \(P\).
Its constant is \(+1\), leaving precisely \(1\) and \(z+1\).
This excludes \(n=g\alpha+1\) even when both endpoint equalities occur, and the two exterior branches exclude the inequalities on the wrong sides.
Hence \(g\beta-1\le n<g\alpha+1\) is necessary and sufficient for all positive integral \(g,n\) in the stated class.
At \(\alpha=0\) it gives no pair.
For \(\alpha\ge\beta>0\), taking the least positive integer strictly above \(g\beta-1\) works at every \(g\), and a content twice the denominator of \(\beta\) always gives a negative-endpoint equality.
For \(0<\alpha<\beta\), subtracting the inequalities forces \(g<2/(\beta-\alpha)\).
At \(n=1\) the strict case requires \(\alpha>0,\ \beta<2\), while the equality requires \(\alpha>0,\ g=2/\beta\) a positive integer.

### Independent enumeration

I reran the count and detail modes on the fixed tab-separated input and independently reconstructed the trace polynomials by triangular binomial inversion of the reciprocal lifts.
Exact evaluation at the two rational decimal-bracket endpoints selected the orientation for each row, changing the sign of the variable only on row 39.5.
The 45 trace polynomials were distinct and irreducible.
For each I isolated every root by integer signs on a dyadic grid and checked that precisely its largest root exceeded \(2\) and every other root belonged to \((-2,2)\).

The reciprocal lift and Kronecker's theorem reduce the possible irreducible factors to torsion traces.
Each can occur only once because of strict interlacing.
For \(N\ge3\) the degree is \(\varphi(N)/2\), and the prime-power product for \(\varphi(N)^2/N\) gives the bound \(N\le 8(d-1)^2\).
I generated the degree-eligible orders by a totient sieve and recovered their trace polynomials from cyclotomic coefficients by triangular inversion, adding the two linear endpoint polynomials separately.
I classified their gaps independently by signs of the candidate factor \(A\) at the ordered roots of \(B\).
For an isolating interval \([t,t+2^{-k}]\), the bound \(\sum_{i\ge1}i|[y^i]A|3^{i-1}\) for \(|A'|\) on \([-2,3]\) certified the sign from the value at \(t\) in every comparison.
Exactly \(\deg A\) sign changes across consecutive nodes are necessary and sufficient for one root in each marked gap and no roots elsewhere.
Accumulating disjoint gap subsets in increasing order of conductor therefore gave all products without using J0200's root comparator or its first-empty-gap recursion.

All 181 conductor lists and their two signed rational evaluations agreed individually with the J0200 table and detailed output.
Literal enumeration of the integer pairs in the finite range, or up through twice the denominator of \(\beta\) for the unbounded case, also reproduced every first witness and both unit flags.
In the unbounded case this cutoff includes a strict witness at content one, an equality witness, and the only possible unit equality if one exists.
All 45 rows of the count table agreed, including the empty rows.
I obtained 72 strict complements on 22 rows and 69 equality complements on 24 rows, with union 74 on 24 rows.
For units the counts were 32 on 15 rows and 39 on 19 rows, with union 50 on 21 rows.
The four ratio classes had sizes \(51,28,39,63\) in the published order.
The seven successful finite-content products occurred on rows \(7,8,12,12,14,37,41\), with their listed unique pairs.
On row one, all ten products agreed, and precisely the conductor sets \(\{3,7\}\), \(\{3,9\}\), and \(\{30\}\) give strict units.

As a separate endpoint check, I formed \(H\) directly in the reciprocal variable at the 72 strict first witnesses and 69 equality first witnesses.
Exact polynomial division, irreducibility, endpoint evaluation and reversal confirmed the predicted minima and complete associates in every case.
For every one of the 181 products I also set \(g\) equal to the denominator of \(\alpha\) and \(n=1+g\alpha\).
Each resulting \(H\) had a simple root at \(1\), and division by \(z-1\) gave positive constant \(n\).
In the two simultaneous endpoint examples at these contents, removing both endpoints also gave positive constant.
These checks establish the tables for the fixed 45 inputs and the classification at one removed direction with the full prescribed trace denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Endpoint criterion](../../claims/Yin_C_G0147_v108.md#criterion) | Positive residues, normalization, both endpoint equalities, necessity, irreducibility, content and unit conditions. |
| [Finding](#finding) | [Conductor enumeration](../../claims/Yin_C_G0147_v108.md#enumeration) | Completeness of the degree bound and disjoint gap covers for the oriented inputs. |
| [Finding](#finding) | [Successful rows](../../claims/Yin_C_G0147_v108.md#census) | All row sets, overlapping endpoint classes, ratio types and seven unique finite-content pairs. |
| [Finding](#finding) | [Lehmer trace](../../claims/Yin_C_G0147_v108.md#lehmer) | Ten individual conductor products and ratios, displayed cubic and the three strict unit complements. |
| [Finding](#finding) | [J0200 census](../../computations/programs/Yin_J_G0200/readme.md#census) | All 45 count rows, class totals, row counts and unions. |
| [Finding](#finding) | [J0200 ratios](../../computations/programs/Yin_J_G0200/readme.md#ratios) | Every individual conductor tuple and signed endpoint ratio, including all empty rows. |
| [Finding](#finding) | [J0200 reproduction](../../computations/programs/Yin_J_G0200/readme.md#run) | Root-directory invocation, exact input and interpretation of all output fields. |
| [Finding](#finding) | [J0200 program](../../computations/programs/Yin_J_G0200/search.py) | Root comparison, unique cover traversal, first-witness range, units, and independent reproduction of the output by exact signs. |
| [Finding](#finding) | [Boyd input orientation](../../computations/programs/Yin_J_G0164/readme.md#inputs) | Scope and row labels of the fixed source, and the sign adjustment for row 39.5. |
| [Finding](#finding) | [Fixed Boyd table](../../computations/programs/Yin_J_G0164/inputs/boyd.tsv) | All 45 half-polynomials, degrees and decimal orientation brackets. |
| [Finding](#finding) | [J0164 input routines](../../computations/programs/Yin_J_G0164/search.py) | Trace reconstruction, irreducibility and root-order checks, comparator and decimal bracket. |
| [Finding](#finding) | [Cofactor formula](../../claims/Yin_C_G0147_v94.md#plane) | Compression removing the cyclic direction has characteristic polynomial \(C_0/J\) for the normalized vector. |
| [Finding](#finding) | [Positive trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Exact transform with negative seed constant, positive residues and integral mass. |
| [Finding](#finding) | [Exterior inverse equation](../../claims/Yin_C_G0147_v82.md#multiples) | Necessary positive endpoint inequality and the location of the last interlacing zero. |
| [Finding](#finding) | [Matched construction](../../claims/Yin_C_G0147_v105.md#realizations) | Imaginary-part exclusion, exterior monotonicity, factor argument and recovery in the strict construction. |
| [Finding](#finding) | [Conductor sieve](../../claims/Yin_C_G0147_v99.md#sieve) | Torsion trace degree and elementary finite conductor bound. |
