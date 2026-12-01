# A degree-192 Salem polynomial at height 40 with 24 prescribed base-81 digits

<a id="census"></a>
## The norm passes and the endpoint fails

Set \(q=40,\ p=41,\ M=1640,\ L=81,\ D=96\).
The polynomial \(S\) specified below is a monic irreducible Salem polynomial of degree \(192\) satisfying
\[
 40^{192}S(-41/40)=81^{190},\qquad
 S(Z)\equiv(Z+1)^2(Z-1)^{190}\pmod{81^{24}}.
\]
The gcd of all coefficient differences in the second identity is exactly \(81^{24}\).
The endpoint has
\[
 S(1)=-4412\cdot81^{26}
 =-184181495339040353395162186866599605468097569352541372.
\]
Thus \(v_3(S(1))=104\) while the [necessary coefficient test](../../../claims/Yin_C_G0901_v273.md#test) requires \(4(192-2)=760\).
This excludes a genuine long coordinate at height 40.
If the same minimum came from a genuine pole at another height, that height and 40 would both be positive rational roots of its norm equation, contrary to [uniqueness on genuine inputs](../../../claims/Yin_C_G0901_v272.md#statement).
The [independent reproduction](../../../audits/reviews/Yin_R_G0562_v1389.md#finding) reconstructed all coefficients, confirmed the root counts on a second rational grid and excluded the possible cyclotomic factors using integer evaluations.

Run the [native program](long_norm_salem_control.py) from the repository root with assertions enabled.
Both commands were run with Python 3.14 and SymPy 1.14.0.
The second also emits the 97 trace coefficients, the 193 reciprocal coefficients and all 193 least nonnegative residues modulo \(81^{24}\), each in descending degree.

~~~powershell
py -3.14 -B mathematics/computations/programs/Yin_J_G0185/long_norm_salem_control.py
py -3.14 -B mathematics/computations/programs/Yin_J_G0185/long_norm_salem_control.py --coefficients
~~~

<a id="construction"></a>
## Integer coefficients specifying the polynomial

Use the unshifted trace \(s=Z+Z^{-1}\), \(C_0=2,\ C_1=s,\ C_{j+1}=sC_j-C_{j-1}\), and \(U=81^{24}=6362685441135942358474828762538534230890216321\).
The following 95 integers, in ascending index, give \(V_0(s)=b_0+\sum_{j=1}^{94}b_j C_j(s)\).
The constant basis vector here is \(1\).

~~~text
7098472, -7010076, 6750437, -6335629, 5790631, -5146870, 4439277, -3703216,
2971684, -2273044, 1629514, -1056461, 562451, -149928, -183687, 444672,
-641661, 784423, -882860, 946279, -982925, 999754, -1002385, 995187,
-981433, 963494, -943032, 921176, -898665, 875971, -853383, 831070,
-809127, 787604, -766522, 745887, -725697, 705944, -686620, 667713,
-649212, 631108, -613388, 596042, -579059, 562429, -546143, 530189,
-514559, 499242, -484230, 469513, -455083, 440930, -427045, 413421,
-400050, 386922, -374030, 361366, -348923, 336692, -324667, 312839,
-301202, 289749, -278473, 267366, -256423, 245636, -234998, 224504,
-214147, 203920, -193818, 183834, -173962, 164196, -154530, 144958,
-135475, 126075, -116751, 107498, -98311, 89184, -80111, 71088,
-62107, 53165, -44254, 35371, -26510, 17664, -8829
~~~

The exact polynomial is
\[
 R_0(s)=(s+2)(s-2)^{95},\qquad
 R(s)=R_0(s)+U(1640s+3281)V_0(s),\qquad
 S(Z)=Z^{96}R(Z+Z^{-1}).
\]
To reconstruct the coefficients by [exact rounding](../../../claims/Yin_C_G0901_v273.md#round), put \(\lambda=41/40\), \(V=(4+1/1640)^{96}/81^2\), and
\[
 N=\frac{V-\lambda^{96}-\lambda^{-96}}{\lambda^{95}+\lambda^{-95}},
 \qquad G=C_{96}-NC_{95}.
\]
Expand \((G-R_0)/(U(1640s+3281))\) in the displayed basis, from the highest degree down.
The polynomial division is exact over \(\mathbb Q\).
Each coefficient \(t\) is replaced by \(\lfloor t+1/2\rfloor\), yielding the list above without floating-point operations.
The adjustment \(k=(1-V_0(2))\bmod3\) equals zero because \(V_0(2)=-4412\).
The perturbation vanishes at \(-2-1/M\), and the program verifies the claimed norm by homogeneous Horner evaluation of both \(R\) and \(S\).
It also computes every coefficient difference from the reciprocal boundary polynomial before taking their gcd.

<a id="real"></a>
## Rational certificates for the signature and the exterior root

On \([-2,2]\) we have \(|C_j|\le2\) and \(1\le1640s+3281\le81^2\).
The half-unit rounding errors therefore give \(|R-G|\le U81^2(96+|k|)\).
In this example
\[
 \begin{split}
 \lfloor N\rfloor &=92132266669966753337780730872085896777987028538306303,\\
 U81^2(96+|k|)&=4007575601212120110139521745057471016531588091079776.
 \end{split}
\]
The latter is smaller than \(2N-2\).
Thus the 96 extrema of \(C_{95}\) have alternating signs for \(R\), starting with \(R(2)<0\).
This finite inequality verifies the choice of 24 base-81 digits directly.

Independently, the program evaluates \(1024^{96}R(j/1024)\) as integers for \(-2048\le j\le2048\).
None vanishes, and 95 consecutive pairs have opposite signs.
The first and last such left numerators are \(-2048,2047\).
The monic polynomial also has a root above 2 since \(R(2)<0\).
These disjoint intervals account for all 96 roots with multiplicity one, giving 190 nonreal roots of \(S\) on the unit circle and one positive real reciprocal pair.

For the exterior Salem root \(Y\) the program gives the strict interval
\[
 92128885606054345536077791556902458708228740632898757
 \ <Y<\
 92128885606054345536077791556902458708228740632899138.
\]
Indeed \(-[s^{95}]R\) is the sum of the 96 trace roots, the 95 interior roots have sum between \(-190\) and \(190\), and the exterior trace exceeds \(Y\) by \(Y^{-1}<1\).

<a id="irreducible"></a>
## Excluding every cyclotomic factor

Any cyclotomic divisor \(\Phi_n\) would satisfy \(\varphi(n)\le192\).
The prime-power totient formula gives \(\varphi(n)^2\ge n/2\), so the sieve only needs \(n\le73728\).
There are 383 eligible orders, the largest being 840.
For each, division of \(S\) by \(\Phi_n\) in \(\mathbb Z[Z]\) leaves a nonzero remainder.
Since \(S\) is monic with constant term one, all its monic irreducible factors have unit constant term.
The factor containing \(Y\) must also contain \(Y^{-1}\) by the absolute product of its roots.
Every other factor would have only unit-circle roots and hence would be cyclotomic by [Kronecker's theorem](../../../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
This proves irreducibility.

The hashes use SHA-256 on comma-separated decimal integers in ASCII, without spaces or a trailing newline.
Coefficient lists run from highest degree to lowest, and the interval list contains the increasing left numerators of the 95 sign changes.

| List | SHA-256 |
|---|---|
| Coefficients of \(S\) | `7c5e4ab8e755cb24a319449e023212d56b51108ece3bc099638d3f01aea53ce7` |
| Least nonnegative coefficients of \(S\bmod81^{24}\) | `921b7ef55f051dc3eb48860d061673161c5091fbdab60ba5cd6dee889494062f` |
| Left numerators of the interior root brackets | `a92a33eaef4c77496afcca3b459f8b8cad73c3d0fc4f4439f4fed6aa2ffb445c` |
