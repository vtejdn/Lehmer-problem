---
author: Yin
---

# Quartic trace census and residue checks for the octic Salem classification

<a id="certificate"></a>
## Reproducing the integral certificate

From the repository root run the [native verifier](octic_short_square.py) with Python 3.8 or later.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/octic_short_square.py
~~~

For \(H=T^4+aT^3+bT^2+cT+e\) the program imposes \(c^2-abc+a^2e=\pm1\), the sign conditions at \(-2,2,\sqrt5\), and a rational Sturm count of three roots in \((-2,2)\).
It removes linear and quadratic factors by integral division within the coefficient bounds proved in the [classification](../../../claims/Yin_C_G0901_v464.md#census).
For the six surviving trace minima the script checks an even period \(M\) of the root of \(S=X^4H(X+X^{-1})\) in \(\mathbb F_p[X]/S\) and tests the minors of two columns for every odd \(k\bmod M\).
In the unique surviving row it computes one minor difference modulo nine across one period and checks the coefficient ratio over the integers.
The output gives each \((a,b,c,e),p,M\), the two lists for signs minus and plus, the nonzero normalized differences, and the denominator at the original positive index.

~~~text
(-2, -2, 3, 1) 5 120 [] []
(-1, -5, 3, 5) 3 90 [] []
(-1, -4, 2, 3) 3 52 [] [13, 39]
(-1, -3, 1, 1) 3 80 [] []
(0, -5, -1, 4) 11 370 [] []
(0, -4, -1, 1) 3 84 [] []
first difference 13 2
first difference 39 2
exact denominator [-3, 1, 1, 4, -1, 3, 2, 5]
~~~
