# An integral quintic pole pencil of trace degree 51

<a id="census"></a>
## Reproducible certificates

For \(q=2,\ s=5,\ v=7501\), the pencil below gives a degree-102 algebraic unit \(\beta\) and its graph partner \(Y=(3\beta^5-2)/(3-2\beta^5)\).
The pole has absolute norm 25, and at its two places above five one has the exact valuation \(v_5(\beta^{7501}-Y)=7\), with \(v_5(5)=1\).
These conclusions hold for every integer parameter \(N\).
At \(N=10^{40}\) there are exactly 40 reciprocal pairs on the unit circle, three positive real reciprocal pairs and 16 nonreal roots off the unit circle.
The [independent reproduction](../../../audits/reviews/Yin_R_G0562_v1370.md#finding) checked the finite-field certificate and recovered the real counts by Descartes' rule.

The [native program](explicit_quintic_pencil.py) uses integer polynomial arithmetic in SymPy 1.14.0.
Run the following command from the repository root with Python 3.14 and assertions enabled.

~~~powershell
py -3.14 -B mathematics/computations/programs/Yin_J_G0185/explicit_quintic_pencil.py
~~~

The default is \(N=10^{40}\).
The option `--N` accepts an integer \(N\ge4\), so the real counting points remain strictly ordered.
Importing `build_pencil()` returns the two SymPy polynomials \((P_*,U)\) over \(\mathbb Z[X]\) for \(P_N=P_*-NU\).

<a id="construction"></a>
## Pole interpolation and irreducibility

Put \(D=51,\ f_+=X^2+X-1,\ f_-=X^2-X-1,\ C=X^5-5X^3+5X\), and set
\[
 K_+=C-2=(X-2)f_+^2,\qquad K_-=C+2=(X+2)f_-^2,\qquad H=6K_+-1 .
\]
Start with \(P_0=(X+2)(X-2)^{40}f_+^5\) and \(R=X+2+(6X-13)f_+^2f_-^2\).
For the [integral interpolation](../../../claims/Yin_C_G0901_v253.md#kernel), take
\[
 Q_+=\operatorname{rem}(P_0-R,K_+),\quad
 Q_-=\operatorname{rem}(P_0-R,K_-)/25,\quad Q=Q_++K_+(Q_+-Q_-)/4 .
\]
The two integer divisions are exact coefficientwise in the program.
Writing \(C_m(Z+Z^{-1})=Z^m+Z^{-m}\), one obtains
\[
 P_*=P_0+HQ+HK_+K_-(X+1),\qquad
 U=2HK_+K_-\big(25(X-2)-1\big)C_{34}.
\]
The program constructs \(C_{34}\) from \(C_0=2,\ C_1=X,\ C_{m+1}=XC_m-C_{m-1}\).
Every \(P_N\) is monic of degree 51, and \(U\) has degree 50 and leading coefficient 300.

The binary coefficient mask \(\sum_i([X^i]P_N\bmod2)\,2^i\) is `0xeee0000000ddf` for every \(N\).
Writing \(f=P_N\bmod2\), the program verifies \(X^{2^{51}}=X\bmod f\) by successive squaring and verifies \(\gcd(X^{2^j}-X,f)=1\) for \(j=3,17\).
The first identity makes \(f\) squarefree with irreducible factor degrees dividing 51, and the two gcds exclude all proper divisors of 51.
Thus each \(P_N\) is irreducible over \(\mathbb Q\).

At \(\alpha=(3/2)^{1/5},\ \eta=\alpha+\alpha^{-1},\ V=(\eta-2)^{-1}\), put \(\epsilon=1+5V+5V^2\).
Here \(V^5=6\epsilon^2\) by substituting \(X=2+1/V\) in \(H(X)=0\).
In the power basis \(1,V,\ldots,V^4\), homogeneous Horner evaluation and reduction modulo \(V^5-6\epsilon^2\) give the following coefficients for both \(V^{51}P_N(\eta)\) and \(G=(1+4V)\epsilon^5\).

~~~text
944385366751149751
9450067423551813779
33115666281236396625
47437158913405802850
23921755621642476625
~~~

The polynomial norm of \(G\) in this order and \(\operatorname{Res}(H,P_N)\) both equal 25.
The evaluation is constant in \(N\) because \(H\mid U\).

<a id="endpoints"></a>
## Endpoint resultants and first derivatives

Each \(P_N\) equals \(R\) modulo both \(K_+\) and \(K_-\).
Thus \(P_N(2)=-21,\ P_N(-2)=-625\), and \(P_N(X)=X+2\bmod f_\pm^2\) gives \(P_N'(\theta)=1\) at every root of either \(f_\pm\).
The simple-endpoint slope satisfies \(P_N'(-2)=1\bmod5\).
The endpoint quotients \((v-1)/(2P_N(-2))=-6\) and \((25-v)/(2P_N(2))=178\) are integers, and \(12P_N'(-2)(v-1)/P_N(-2)=1\bmod5\).
For \(f_-(\theta)=0\), one has \((\theta+2)(3-\theta)=5\) and \(k_v=-2(\theta+2)\) because \(v=1\bmod10\).
The [cyclotomic derivative difference](../../../claims/Yin_C_G0901_v250.md#statement) is \(5-k_v(5/P_N(\theta))P_N'(\theta)=15=3(3-\theta)P_N(\theta)\).

| \(g\) | \(X-2\) | \(X+2\) | \(f_+\) | \(f_-\) | \(K_+\) | \(K_-\) |
|---|---:|---:|---:|---:|---:|---:|
| \(\operatorname{Res}(g,P_N)\) | \(-21\) | \(-625\) | \(1\) | \(5\) | \(-21\) | \(-15625\) |

For every \(N\), \(P_N(-2)<0<P_N(\theta)\) at any interior cyclotomic node \(\theta\).
There is a real conjugate \(t\in(-2,2)\), so \(t^2-4<0\) rules out a square discriminant in the trace field.
Therefore \(S_N(Z)=Z^{51}P_N(Z+Z^{-1})\) is irreducible of degree 102.
Moreover \(P_N(2)<0<P_N(\eta)=G/V^{51}\), giving a positive real lift \(\beta\) with \(1<\beta^5<3/2\).
The program constructs \(S_N\) and evaluates the following resultants in the displayed order.
The entries also follow for all \(N\) by the endpoint and pole evaluations.

| \(g\) | \(Z-1\) | \(Z+1\) | \(\Phi_5\) | \(\Phi_{10}\) | \(Z^5-1\) | \(Z^5+1\) | \(3-2Z^5\) | \(3Z^5-2\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(\operatorname{Res}(S_N,g)\) | \(-21\) | \(625\) | \(1\) | \(25\) | \(-21\) | \(15625\) | \(25\) | \(25\) |

In \(A=\mathbb Z[\beta]\), the resultant 5 for \(f_-\) gives \(5\in f_-(\beta+\beta^{-1})A=\Phi_{10}(\beta)A\).
Since \(\Phi_{10}(\beta)\mid1+\beta^5\), this ideal contains \(E=3-2\beta^5=5-2(1+\beta^5)\).
Both principal ideals have index 25, hence \(EA=\Phi_{10}(\beta)A\).
The identity \(3E+2(3\beta^5-2)=5\) gives \(3\beta^5-2\in EA\) because 2 is invertible modulo \(EA\).
Thus \(Y=(3\beta^5-2)/E\in A\), and the reciprocal involution gives \(Y^{-1}\in A\) as in the [graph unit argument](../../../claims/Yin_C_G0901_v254.md#units).

<a id="ramified"></a>
## Exact precision at the two places above the pole

Direct evaluation gives \(P_*(623)=U(623)=0\bmod5^8\), while \(P_*'(-2)=1\bmod5\) and \(U'(-2)=0\bmod5\).
For every integer \(N\), the unique Hensel root \(\rho_N=-2\bmod5\) of \(P_N\) therefore satisfies \(\rho_N=623\bmod5^8\).
Since \(623+2=5^4\), the discriminant \(\rho_N^2-4\) has valuation four and its quotient by \(5^4\) is \(1\bmod5\).
Hensel lifting the two simple square roots of this unit shows that \(Z^2-\rho_N Z+1\) has two distinct roots \(z,z^{-1}\) in \(\mathbb Q_5\).
Each induces a degree-one place of \(\mathbb Q(\beta)\) and the two places are distinct since a degree-one completion has a unique \(\mathbb Q_5\)-embedding.

For either lift, \((1+z)^2/z=\rho_N+2\) gives \(v_5(z+1)=2\), and \(v_5(z-z^{-1})=2\) because \(z-1\) is a unit.
Expanding \(z^5\) at \(-1\) gives \(v_5(1+z^5)=3\), hence \(v_5(3-2z^5)=1\).
The two places account for the entire pole norm 25 in the maximal order.

With \(D_0=0,\ D_1=1,\ D_{j+1}(t)=tD_j(t)-D_{j-1}(t)\), write \(B(t)=2D_{3753}(t)-3D_{3748}(t)\).
The integer recurrence gives \(B(623)=15625\bmod5^8\), so \(v_5(B(\rho_N))=6\) for every \(N\).
The identity
\[
 z^{3753}(z-z^{-1})B(\rho_N)
   =-(3-2z^5)\left(z^{7501}-\frac{3z^5-2}{3-2z^5}\right)
\]
then gives the exact valuation seven on both branches of the [odd graph trace polynomial](../../../claims/Yin_C_G0901_v256.md#ramified).
In particular \(Y\ne\beta^{7501}\) for each member of this pencil.
As a higher-precision check at \(N=10^{40}\), the residues of \((\rho_N,B(\rho_N))\bmod5^{12}\) are \((159375623,147281250)\).

<a id="real"></a>
## Exact real root count at \(N=10^{40}\)

The program starts the Sturm chain with \(P_N\) and the primitive part of \(P_N'\).
At each step it makes a copy of the divisor with positive leading coefficient, takes the negative pseudo-remainder of the preceding term by that copy, and removes its positive content.
The resulting term is a positive rational multiple of the ordinary negative remainder of the original two chain elements, so these operations preserve the Sturm signs.
The chain ends in a nonzero constant.
At each finite counting point \(P_N\) is nonzero.

| Point | \(-\infty\) | \(-2\) | \(2\) | \(10\) | \(300N-1000\) | \(300N+1000\) | \(+\infty\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sign variations | 47 | 47 | 7 | 5 | 5 | 4 | 4 |

Taking consecutive differences gives \(0,40,2,0,1,0\) trace roots in the six open intervals.
The remaining eight trace roots are nonreal.
Each interior trace accounts for two roots on the unit circle, each of the three traces above two gives two positive real roots, and each nonreal trace gives two nonreal roots off the unit circle.
