# Testing the coefficient-sum congruence at the original degree progression

<a id="census"></a>
## Inputs and results

Put \(p=3^\nu,\ q=p-1,\ L=2q+1\), with \(\nu\ge2\) even, and let \(D\) denote the half-degree.
The [program](rank_two_rows.py) checks the [full coefficient-sum test](../../../claims/Yin_C_G0901_v218.md#trace) on the [prescribed half-degree progression](../../../claims/Yin_C_G0901_v221.md#half-degree).
For all 18 even exponents \(2\le\nu\le36\), the progression fixes just one residue of \(D\) modulo \(\operatorname{ord}_L(4)\).
The only passing pair \((\nu,h)\) in this range is \((2,2)\), with \(D\equiv2\bmod4\).
At \(h=1\), none of the 128 even exponents \(2\le\nu\le256\) admits a compatible degree.
These are finite exclusions for the integral construction with short exponent \(2^h\).
An [independent review](../../../audits/reviews/Yin_R_G0562_v1325.md#finding) checked both ranges and the arithmetic of the degree enumeration.
At the passing height the actual unbounded-degree examples [pass this congruence](../../../claims/Yin_C_G0901_v221.md#passing) while the integral graph factor remains to be constructed.

The following standard-library Python commands reproduce the results from the repository root and print them to standard output.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/rank_two_rows.py 36
python -B mathematics/computations/programs/Yin_J_G0185/rank_two_rows.py 256 --short-exponent-two
~~~

<a id="degree-classes"></a>
## Exhausting the possible degree classes

Trial division of \(L\) gives \(\varphi(L)\), from which prime-factor removal gives \(s=\operatorname{ord}_L(4)\).
Since four is a square unit and \(L\) is odd, \(s\le\varphi(L)/2\le q\).
For each prime power \(r^b\parallel s\) with \(r\mid pq\), put \(x=q\) when \(r\mid q\) and \(x=-p\) when \(r\mid p\).
Writing \(c=v_r(x)\), the [original endpoint condition](../../../claims/Yin_C_G0901_v172.md#congruences) fixes \((1+x)^D\equiv1+2x\bmod r^{c+b}\), since \(b\le\log_2 q\le q/2+1\).
The order of \(1+x\) modulo \(r^{c+b}\) is \(r^b\), including at two since \(8\mid q\).
The program recovers \(D\bmod r^b\) one digit at a time and verifies the endpoint congruence at this precision.
The other primes \(r\mid s\) obey the rotation condition \(D\equiv q/2+2\bmod r\).
The endpoint and rotation moduli at distinct primes are coprime, and the extra divisibility by the prescribed auxiliary prime greater than \(p\) does not restrict \(D\bmod s\).
Chinese remaindering therefore enumerates the [degree progression](../../../claims/Yin_C_G0901_v189.md#period) modulo \(s\), allowing all lifts at each rotation prime.
On each class, \(t_0=4^{1-D}-2\bmod L\) determines every iterate \(t_{j+1}=t_j^2-2\).
The [uniform height bound](../../../claims/Yin_C_G0901_v221.md#heights) makes \(1\le h\le1+v_2(\nu)\) exhaustive.
Each pair is kept precisely when \(t_{h-1}=0\).
An empty list excludes every degree selected by the original rounding rule at that height.

<a id="without-factorization"></a>
## A factorization-free calculation for the short exponent two

Let \(m=\operatorname{ord}_L(2)\), \(b=\lfloor\log_2 L\rfloor+1\), and \(q+3=3^\nu+2\).
The [compatibility condition at \(h=1\)](../../../claims/Yin_C_G0901_v221.md#half-degree) is equivalent to
\[
                       2^{\,3(q+3)^b}\equiv1\pmod L .
\]
Indeed \(q+3\) is odd and prime to three, so the exponent permits only one factor of three and otherwise only prime factors of \(q+3\).
Conversely \(m<L\) implies \(v_r(m)<b\) for each prime \(r\mid m\), so this exponent supplies every required prime power when compatibility holds.
The exponent has \(O(\nu^2)\) bits, and binary modular powering uses \(O(\nu^2)\) multiplications modulo \(L\) without factoring \(L\).
For \(2\le\nu\le36\) the program also compares this test to the independently implemented degree enumeration at \(h=1\).
