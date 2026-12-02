---
author: Yin
---

# Full rational-coefficient test on the 944 primitive small-measure cores

<a id="certificate"></a>
## Inputs and result

The [native verifier](all_ratio_small_cores.py) reads every coefficient row of original degree at most 44 in the [registered Mos26 file](../../../audits/literature/Mos26/readme.md#complete-small-cores).
The 944 rows give exponent-primitive reciprocal irreducible polynomials in the reported complete range \(1<M<13/10\).
The verifier mirrors each half-coefficient vector, checks irreducibility over the integers and uses no printed decimal measure in its exponent tests.
On the 891 rows with a chosen nonreal exterior root, it uses two homogeneous angle conditions.
On the other 53 it uses a real exterior root and a neutral conjugate, reflecting the input polynomial if needed to make the exterior positive.
For both types the [analytic bounds](../../../claims/Yin_C_G0901_v417.md#angles) apply to all positive exponents, including those with a common divisor.

The bounded tests yielded 14,074,604 signed triples.
Just one passed the modular test, and it passed the exact test as well.
It occurred on native line 152 after reflection to \(X^8-X^5-X^4-X^3+1\), with \(U=3,\ V=14,\ \varepsilon=-1,\ s=2\) in the convention \(s=(x^{U+V}-\varepsilon)/(x^V-\varepsilon x^U)\).
All other cores, including every row processed with a nonreal exterior root, had no rational incidence.

<a id="angles"></a>
## From root enclosures to a finite range on each row

The program isolates all roots with their multiplicities using FLINT.
It uses Arb precision 896 bits on the nonreal branch and 1536 bits on the real branch.
Every selected exterior has modulus \(r>101/100\).
For the selected upper-half-plane conjugate \(\mu\), the enclosure of \(1/\bar\mu\) intersects only the ball of \(\mu\), proving \(|\mu|=1\) by reciprocity and isolation.
Sorting by floating-point midpoints when several balls qualify only chooses an embedding; the rigorous comparisons use its ball.
Write \(n=V-U\), \(\gamma=\arg(\mu)/\pi\), and \(N=10^{85}\).

Given a real angle \(\alpha\) and a positive bound \(b\), the homogeneous reduction chooses the first continued-fraction convergent \(P/Q\) of a dyadic truncation with \(Q>4b\).
The program checks its coprimality and \(2b|Q\alpha-P|<1\) against the original ball.
For \(1\le l\le b\) this gives \(Q\|l\alpha\|>1/2\), since \(lP\) is nonzero modulo \(Q\).
Hence a bound \(\|l\alpha\|\le C r^{-h}\) gives \(h<\log(2QC)/\log r\).
The logarithmic cutoff is rounded upwards with outward bounds.

* For a nonreal exterior \(z\), put \(\eta=\arg(z)/\pi\).
  A first independent convergent at \(b=N\) certifies that \(\eta\) is not rational with denominator at most \(2\cdot44^4\).
  Applying the homogeneous reduction first to \((\gamma,N,200)\) gives \(U\le u_0\).
  Applying it to \((\eta,u_0,2)\) gives \(n\le n_0\), and returning to \((\gamma,n_0,200)\) shortens the \(U\)-range.
  At each remaining \(U\) the certified positive distance \(\|U\eta\|\) further gives \(n\le\log(1+1/\|U\eta\|)/\log r\).
* For a positive real exterior \(r\), use \((\gamma,N,12000)\) to obtain the initial \(u_0\).
  With \(e_U=2\arctan(\Im\mu^U/(r^U-\Re\mu^U))/\pi\), a new convergent \(P/Q\) verifies \(N|Q\gamma-P|<10^{-12}\) and \(\|Qe_U\|>10^{-9}\) for every \(1\le U\le u_0\).
  The arctangent denominator is positive.
  The inhomogeneous bound then gives \(r^V<6\cdot10^{15}Q\).
  Call the resulting upper exponent \(v_0\); the homogeneous reduction with \(b=v_0\) shortens \(u_0\).
  For another convergent \(P'/Q'\), use the signed lower estimate \(\|Q'e_U\|-v_0|Q'\gamma-P'|\) when positive.
  Multiplication by \(Q'\) in \(\|n\gamma-e_U\|\le3\cdot10^6r^{-V}\) gives the final upper bound for \(V\) in that row and exponent.
  If the lower estimate is inconclusive, \(v_0\) remains valid.

<a id="enumeration"></a>
## Two integral linear forms and the final exact power-basis comparison

For each retained \(U,V\) with \(U+V\ge d=\deg f\), and for each sign, take
\[
 N_X=X^{U+V}-\varepsilon,\qquad D_X=X^V-\varepsilon X^U.
\]
The omitted smaller total degrees cannot contain \(f\).
On each integral representative modulo the monic \(f\), apply two linear forms modulo \(1000000007\), evaluation of the degree-\(<d\) representative at 37 and at 53.
The images of the successive powers of \(X\) are initialized by those evaluations on \(1,X,\ldots,X^{d-1}\), then extended by the coefficient recurrence of \(f\).
These forms need not be ring maps.
If \(N_X/D_X=a/b\) in the number field with \((a,b)=1\), both forms annihilate \(bN_X-aD_X\).
The two-by-two determinant must vanish modulo the modulus: its product with each of \(a,b\) vanishes, and \((a,b)=1\).
This keeps every rational ratio even if the reduced denominator is zero modulo the test modulus.
At a surviving triple the polynomial vectors \(N_X,D_X\bmod f\) are recomputed over \(\mathbb Z\).
Their exact cross multiplication against a nonzero coordinate of \(D_X\) decides proportionality.

The program separately encloses the Mahler measures of lines \(1115,1223,1304,1381,1448\), the five [published minimizing coefficient vectors](../Yin_J_G0194/record_eight_signatures.md#cut) at the even degrees 46 through 54.
The degree-46 measure lies in \((1.23074,1.23075)\) and the other four exceed \(1.231\).
It also verifies the ten irreducible substitutions \(F_8(\pm X^g)\) at \(1\le g\le5\); the [norm argument](../../../claims/Yin_C_G0901_v417.md#restore) covers all positive \(g\).

<a id="witnesses"></a>
## Two original parents and three distinct non-Salem unit lines

The verifier factors \(X^{17}+2X^{13}+2X^4+1\) into the endpoint and two monic irreducible factors of degree eight, and divides \(X^{41}+3X^{34}+3X^7+1\) by its endpoint and its indicated monic irreducible of degree eight.
The exact remaining quotient has degree 32 and is irreducible.
At 896-bit precision, each root of each factor either has a certified strict modulus comparison with one or has an isolated ball meeting its reciprocal conjugate's enclosure and disjoint from all other candidate lifts of that reciprocal conjugate.
Counting the signed roots and multiplying their exterior moduli yields the following checks, in the order of the [three displayed unit minima](../../../claims/Yin_C_G0901_v417.md#witness).

| Minimum | \(10^6 M\) rounded down | Real exterior roots | Nonreal exterior pairs | Signed exponent tests | Modular survivors | Unique exact \((U,V,\varepsilon,s)\) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| \(S_1\) | 1367222 | 0 | 1 | 1930 | 1 | \((4,13,-1,-2)\) |
| \(S_2\) | 1487487 | 0 | 1 | 1166 | 1 | \((4,13,-1,-2)\) |
| \(S_3\) | 1370086 | 0 | 1 | 2690 | 1 | \((7,34,-1,-3)\) |

The degree-32 complementary factor has one real exterior root and two nonreal exterior pairs.
The same homogeneous angle reduction and exact power-basis test used for the 891 nonreal anchors apply here without a coprimality restriction.
To determine the torsion in the three degree-eight fields, the respective simple roots \((p,a)\) checked modulo two distinct odd primes are \((31,10),(47,35)\); \((17,11),(47,20)\); and \((23,13),(29,18)\).
The two values of \(p-1\) have gcd two in every pair.

Run from the repository root with Python and python-flint.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/all_ratio_small_cores.py
~~~

The run used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
