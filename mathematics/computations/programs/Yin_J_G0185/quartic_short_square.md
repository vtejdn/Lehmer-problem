---
author: Yin
---

# Local computations for a quartic Salem number at short exponent two

<a id="classes"></a>
## The odd exponent classes and their normalized first differences

From the repository root run the [integer verifier](quartic_short_square.py) with Python 3.8 or later.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/quartic_short_square.py
~~~

For \(c=3,4,5\) and \(p=43,53,67\), respectively, the program enumerates the roots of \(X^4-X^3+(2-c)X^2-X+1\) modulo \(p\).
It takes the smallest root and the smallest among the others outside its inverse pair, lifts each to precision \(p^2\), and computes the two normalized principal-unit coefficients.
For each sign it checks all odd residues \(1\le r<p-1\).
Every surviving row has a known index \(k\) and a common sign \(s\) on the two residual powers.
The output gives these and the nonzero normalized first difference \(\delta\) from the [local uniqueness calculation](../../../claims/Yin_C_G0901_v454.md#uniqueness).

~~~text
c=3 p=43 roots=[3, 17, 29, 38] x,y=(3, 17) lifts=(777, 619) L=(4, 13)
  sign=+1 (r,k,s,delta)=[(3, 3, 1, 22), (39, -3, 1, 16)]
  sign=-1 (r,k,s,delta)=[]
c=4 p=53 roots=[12, 28, 31, 36] x,y=(12, 28) lifts=(65, 2095) L=(42, 4)
  sign=+1 (r,k,s,delta)=[(3, 3, 1, 4), (49, -3, 1, 2)]
  sign=-1 (r,k,s,delta)=[]
c=5 p=67 roots=[18, 32, 41, 44] x,y=(18, 32) lifts=(219, 434) L=(16, 13)
  sign=+1 (r,k,s,delta)=[(3, 3, 1, 34), (31, -2, -1, 33), (33, 0, -1, 28), (35, 2, -1, 4), (63, -3, 1, 38)]
  sign=-1 (r,k,s,delta)=[(33, 0, -1, 41)]
~~~
