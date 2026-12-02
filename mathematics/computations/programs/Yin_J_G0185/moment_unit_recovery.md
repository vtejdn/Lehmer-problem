---
author: Yin
---

# Reconstructing the Salem factor at height two from rounded original power sums

<a id="recovery"></a>
## Positive and negative controls

The [verifier](moment_unit_recovery.py) computes whole-parent rational power sums at a lifted exponent and returns the original monic unit part when it contains every off-circle root.
The [integral congruence and converse](../../../claims/Yin_C_G0901_v385.md#integer) specify the property being tested.
With a primitive signed four-term section and short exponent one it decides existence of any nontorsion unit factor after deleting torsion.

For \(2(1+X^{14})-3(X+X^{13})\), the program recovered the two initial floors \(364592,-10767109170304\), the degree-six recurrence in the [positive example](../../../claims/Yin_C_G0901_v385.md#positive), and \(X^6-X^5-X^3-X+1\) at the original exponents.
For \(2(1+X^8)-3(X+X^7)\) it rejected.
Both results agree with the [independently established factorization on this tower](../../../claims/Yin_C_G0901_v352.md#statement).
On the product \((X^2-3X+1)^2(X^2+3X+1)^2\), the general recovery function with \(C=2,N=6,\epsilon=1,b=4\) returned the full degree-eight product despite a powered recurrence of degree two.

Run at the repository root with Python and SymPy.
The following commands were run with CPython 3.14; the second supplies \(a,b,\sigma,u,v\).

~~~powershell
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0185/moment_unit_recovery.py
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0185/moment_unit_recovery.py 2 -3 1 1 7
~~~

The program computes a powered residue by binary exponentiation in the rational polynomial quotient, obtains the traces by Newton sums, and tests integrality of the recurrence and the circle roots of the remainder.
For arbitrary admissible sections the parameter interface uses \(C=|b|,\ N=u+v,\epsilon=-\sigma\).
For \(u>1\) a rejection leaves open the presence of a unit factor together with a nonunit off-circle factor.
The importable function requires a reciprocal torsion-free parent and a supplied congruence certified for its unit roots.
No runtime bound is asserted for large degrees or lifts.
