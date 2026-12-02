---
author: Yin
---

# Rational coefficients on the powers of the sextic Salem unit

<a id="certificate"></a>
## The two angle certificates

Let \(x>1\) be the root of \(X^6-X^5-X^3-X+1\), let \(c\) be half the root in \((0,1)\) of \(T^3-T^2-3T+1\), and put \(\mu=c+i\sqrt{1-c^2}\).
The [source factorization](witnesses.md#witness) identifies the roots used here.
With \(\gamma=\arg(\mu)/\pi\) and principal arctangent put
\[
        e_u=\frac2\pi\arctan\frac{\Im(\mu^u)}{x^u-\Re(\mu^u)} .
\]
The [integer verifier](salem_incidence.py) establishes the following rational inequalities:
\[
 |Q_0\gamma-P_0|<10^{-61},\quad
 |Q_1\gamma-P_1|<10^{-80},\quad
 \min_{1\le u\le360}\|Q_1e_u\|>10^{-3}.
\]
Here the double bars mean distance to the nearest integer. The integer pairs are

~~~text
P0 = 1971041932728042958461591172120237666073008392229298715663560
Q0 = 4377332899678420719517570323394193662470930595241752994100247
P1 = 73454530385207328671336123512097329411844596469513664720738270269670781119858449
Q1 = 163129422640223683792021649253654756897273066315673626928744466085180747119834882
~~~

The computation bisects the same cubic on \((2,3)\) to obtain the exterior trace \(t\), and uses \(x=(t+\sqrt{t^2-4})/2\).
It uses interval endpoints in \(2^{-768}\mathbb Z\), rounding outwards after each operation, with integer square roots.
It computes \(\gamma=1/2-\arctan(c/\sqrt{1-c^2})/\pi\) and uses Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\).
All arctangent arguments are checked inside \([-3/4,3/4]\).
The alternating Taylor remainder is smaller than the absolute current odd power, and the computation widens the result by \(2^{62-768}\) on each side once that power is below this bound.
For each enclosure \([l,h]\) of \(Q_1e_u\), the program checks both distances to the endpoints of the integer interval starting at \(\lfloor l\rfloor\).
It also verifies \((P_0,Q_0)=1,\ Q_0>10^{60},\ 22Q_0<(3/2)^{360}\), and \(110000Q_1<(3/2)^{500}\).

<a id="enumeration"></a>
## Exact coefficient enumeration

In the six-dimensional power basis a multiplication by \(x\) sends
\[
 (a,b,c,d,e,f)\longmapsto(-f,a+f,b,c+f,d,e+f).
\]
For each \(1\le u\le360,\ u<v\le500,\ \varepsilon=\pm1\), test proportionality of the vectors for \(x^{u+v}-\varepsilon\) and \(x^v-\varepsilon x^u\) by integer cross multiplication against a nonzero denominator coordinate.
The [effective range proof](../../../claims/Yin_C_G0901_v388.md#sextic) excludes every exponent outside this finite check.
There is a single proportional pair. From the repository root, Python 3.13.15 with its standard library produced

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/salem_incidence.py
~~~

~~~text
minimum certified distance lower bound: u=333, millionths=1980
u=1 v=13 sign=-1 B/A=3/2
~~~

The first line reports the smallest of the lower endpoints obtained for the distances, rounded down in millionths. The second line gives the positive reduced coefficient ratio in the indicated sign convention.
