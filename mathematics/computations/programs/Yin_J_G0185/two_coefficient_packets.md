---
author: Yin
---

# Full nonmonic measures for two irreducible degree-76 remainders

<a id="parents"></a>
## Two original polynomials and their complete factors

The [native verifier](two_coefficient_packets.py) checks the two primitive parents
\[
      73(X^{77}+1)+77(X^{75}+X^2),\qquad
      15(X^{77}+1)-77(X^{46}+X^{31}).
\]
Both have the simple factor \(X+1\), and their exact integer quotient by it is primitive and irreducible of degree 76 with multiplicity one.
The [two coefficient-prime conditions](../../../claims/Yin_C_G0901_v424.md#packets) cover \(A=77,\ B=73\) on the first input and \(A=77,\ B=15\) on the second.
In particular both coefficient slots in the second row have two distinct prime divisors.

| Leading coefficient | Real exterior roots | Nonreal exterior pairs | Interior roots | Neutral roots of the remainder | Full multiplicative measure |
| ---: | ---: | ---: | ---: | ---: | --- |
| 73 | 0 | 1 | 2 | 72 | \((77.335023,77.335024)\) |
| 15 | 1 | 15 | 31 | 14 | \((77.273232,77.273233)\) |

The verifier isolates all roots at 192-bit precision.
For a ball that does not strictly separate the modulus from one, it checks that the enclosure of \(1/\bar z\) meets just the same root ball.
Reciprocity and isolation then prove exact neutrality.
Multiplication of all exterior moduli, including both members of each complex pair, starts with the actual leading coefficient.
The deleted endpoint has multiplicative measure one, so the enclosures apply to the entire original parents.

<a id="limit"></a>
## An enclosed simple zero for the short-square limit

For \(f(z)=i(2-z)e^z-(2+z)\) use the center
\[
           c=2.16276804596468400946+0.45323287145292226215i
\]
and radius \(r=10^{-17}\).
The program certifies \(|f(c)|<10^{-18}\), \(|f'(c)|>10\), and \(|f''(z)|\le(|c|+r)e^{\Re c+r}<30\) on the disk.
The bound \(|f(c)|+15r^2<|f'(c)|r\) on its boundary proves by Rouché's theorem that it contains precisely one simple zero \(z_*\).
The resulting interval for the [limiting difference from the leading coefficient](../../../claims/Yin_C_G0901_v424.md#measure) is
\[
                       4.3255360919<2\Re z_*<4.3255360920 .
\]

Run from the repository root with Python and python-flint.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/two_coefficient_packets.py
~~~

The executed environment used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
