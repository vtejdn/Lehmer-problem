---
author: Yin
---

# Exact tests of congruent corrections on the degree-eight and degree-ten Salem powers

<a id="statement"></a>
## Question and inputs

For the two [Salem minima in C901 v377](../../../claims/Yin_C_G0901_v377.md#statement) use multipliers \(1\le h\le64\).
At each multiplier compare the trace polynomials of the powers \(4h,2h\), in that order.
We test the difference of cumulative counts in [C934 v10, (1)](../../../claims/Yin_C_G0934_v10.md#statement) for **all** equal-degree cyclotomic corrections congruent modulo four, up to removing their common factors.
The [congruence for the powers](../../../claims/Yin_C_G0911_v1.md#digits) holds since \(2\mid 2h\).
We keep the modulus four even when the powered polynomials agree at higher precision.
Every positive power preserves degree by the [independence of the neutral phases](../../../claims/Yin_C_G0345_v52.md#powers).

The [program](corrections.py) uses the ascending coefficient lists for
\[
 S_8(y)=y^4-4y^2-y+1,\qquad
 S_{10}(y)=y^5+y^4-5y^3-5y^2+4y+3 .
\]
Expanding \(X^{d/2}S_d(X+X^{-1})\) recovers the two polynomials in the cited claim.
The test uses the coefficients and every neutral trace, with neither a numerical approximation to a Mahler measure nor a further catalogue assumption.

<a id="method"></a>
## Certified order comparisons

The program evaluates signs by homogeneous Horner steps at integer multiples of \(2^{-184}\).
Consecutive grid points of spacing \(1/64\) from \(-2\) through \(3\) detect sign changes.
Each selected interval is bisected to width \(2^{-184}\), with nonzero evaluations checked throughout.
The count of intervals equals the polynomial degree, so each contains exactly one simple root.
There is one root greater than two and the other roots are strictly between the endpoints.

Write a neutral trace as \(y=2\cos(2\pi t)\), \(0<t<1/2\).
On \(y\mapsto y^2-2\) the parameter becomes \(2t\) when the trace is positive and \(1-2t\) when it is negative.
The program verifies an unambiguous sign for 56 iterations using outward rounding of both squared interval endpoints to multiples of \(2^{-184}\).
Starting from \([0,1/2]\) and applying the inverse affine branches backwards therefore encloses the parameter in an interval of width \(2^{-57}\).
Multiplication by the given exponent, reduction modulo one and reflection to the half-circle use exact fractions.
Each interval stays strictly inside one branch after reduction.
The two powered lists are sorted together and consecutive intervals are verified disjoint.
The exterior traces exceed two and play no role in the neutral count difference.

<a id="enumeration"></a>
## Exhaustion of the corrections

Read angles from zero through \(1/2\), so the traces run in decreasing order.
This reverses the count direction in (1), preserving the test because the total counts agree and we check the two sides of each change.
A fourth-power label contributes \(+1\) and a second-power label \(-1\), referring to the two powers of the same \(h\)-th power.

Use the [groups of orders in C934 v10](../../../claims/Yin_C_G0934_v10.md#orders).
We run separately with parity zero or one for the interior correction counts.
This is exactly absence or presence of odd part \(n=1\), whose jump at each endpoint has absolute value one.
For any forbidden gap the corrected count is even and must be zero throughout.
Use the largest rational gap between enclosing intervals having this parity, also allowing gaps next to zero and \(1/2\).
The estimate of [C934 v10](../../../claims/Yin_C_G0934_v10.md#parity) works with the actual width \(w\) of any such open subinterval, giving \(m\le\lfloor30/w^2\rfloor\) for the largest order \(m\) of each group.

At odd part \(n\) and highest order \(m=2^a n\), \(a\ge1\), the interior nodes are exactly \(t=j/m\) with \(1\le j<m/2\) and \(\gcd(j,n)=1\).
For sign \(+1\) the trace jumps are \(-2\) at odd \(j\) and \(+2\) at even \(j\), since the former have order \(m\) and the latter have smaller binary exponent.
For \(n=1\) there is also a jump \(+1\) at \(0\) and a jump \(-1\) at \(1/2\) if \(a=1\), or \(+1\) there if \(a>1\).
These are the signed lift multiplicities halved at the endpoints.
The other sign negates all the jumps.

The preliminary rejection uses integer inequalities for the open forbidden gaps.
For surviving orders, the program compares each rational node with both sides of the isolating intervals as needed, stopping with an assertion failure on any undecided position.
An interior node in a forbidden gap rules out that order and all higher powers of two at that odd part, since the sets of nodes are nested.
For each remaining odd part take at most one group with a sign, requiring exactly one when \(n=1\) in the odd-parity case.
The Cartesian product tests every surviving tuple.
Distinct retained groups have disjoint nodes, and the program checks sorted distinctness against the original traces.
Using a lower interval endpoint as a sorting key is valid because the actual root order was separated from all retained nodes.
Every partial sum must have magnitude at most one.
The total is zero and the empty candidate agrees with the direct uncorrected test.

<a id="outcome"></a>
## Results and limits

The coordinating researcher for Yin ran the following command at the repository root on 2026-12-15 UTC with Python 3 and the standard library.
Assertions are required.
The program uses no input file and produces only terminal output.
A run checking the parity exclusions one node at a time and the retained version checking whole rational gaps first gave identical output.

~~~text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0216/corrections.py
~~~

| Input degree | Largest order bound | Tuples checked | Empty correction works | Only nonempty corrections work | No correction works | Total successful reduced pairs |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 54246 | 147698 | 25 | 27 | 12 | 73 |
| 10 | 48846 | 592 | 19 | 21 | 24 | 45 |

The three middle outcome columns partition the 64 multipliers in each row.
The last column counts pairs with multiplicity over inputs and multipliers.
At \(h=1\) the only reduced solution for degree eight is \((n,a,\epsilon)=(1,1,-1)\), giving \(C=y+2,\ D=y-2\).
For degree ten the only reduced solution at \(h=1\) is the empty pair.
For degree ten the first multiplier where only nonempty corrections work is \(12\).
There the unique reduced solution uses \((1,1,1)\) and \((3,1,-1)\).
Failure already occurs at \(h=11\) for degree eight and \(h=2\) for degree ten.
The [program](corrections.py) prints the full three-way partition.
The second power of the degree-ten number is itself a Salem number, so requiring success at \(h=1\) for every Salem number would be too strong.
The tests do not refute a condition on strict degree records or prove a uniform bound on the first successful multiplier.
They are part of the [G0001 investigation](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) with the full [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract).
