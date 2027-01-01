---
author: Yin
---

# Mahler measure of the polynomial of all critical values

<a id="origin"></a>
## From critical points to critical values

On 1 January 2027 UTC I proposed [the construction in S86](../strategies/Yin_S_G0086.md#mechanism) as a strategy delegate for Sheng Yin and developed this proof draft under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [critical value resultant in C426 v1, §6](Yin_C_G0426_v1.md#critical-factor-and-value-account) describes the images of the derivative roots of a given irreducible trace.
The [estimate in C1019 v3, (4)](Yin_C_G1019_v3.md#fibers) charges the locations of repeated roots across the fibers of a rational function.
Here we start with an arbitrary monic integral polynomial and use the entire multiset of critical values as the roots of a new trace polynomial.
Small measure of its reciprocal lift gives a large domain of univalence for a branch of the inverse.
An area estimate then constrains several coefficients at once, with denominators prescribed by the degree.

<a id="statement"></a>
## The leading coefficient and two restrictions on small measure

Use the total logarithmic Mahler measure \(m\) with natural logarithms and [Haar probability measure as in Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(y\in\mathbb C\) put
\[
 \rho(y)=m(z^2-yz+1).
\]
By the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) deduced from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), this is the logarithm of the larger modulus of the two reciprocal roots.
In particular \(\rho\) is continuous and nonnegative, with zero set \([-2,2]\).

Let \(F\in\mathbb Z[X]\) be monic of degree \(n\ge2\).
Let \(D_F(Y)\) be the primitive part with positive leading coefficient of \(\operatorname{Res}_X(F(X)-Y,F'(X))\).
Define
\[
 P_F(z)=z^{n-1}D_F(z+z^{-1}),\qquad \mu(F)=m(P_F).
\]
Write \(b\) for the positive greatest common divisor of the coefficients of \(F'\).
Then \(D_F\) has degree \(n-1\), and \(P_F\) is a reciprocal integer polynomial of degree \(2n-2\) with
\[
 \operatorname{lc} P_F=\operatorname{lc} D_F=(n/b)^n,\qquad
 \boxed{\displaystyle
 \mu(F)=n\log(n/b)+\sum_{F'(c)=0}\rho(F(c)).}                         \tag{1}
\]
The sum counts each critical point with its multiplicity in \(F'\), including all contributions at coincident values.
For monic linear \(F\) use \(D_F=P_F=1\) and \(\mu(F)=0\).

**Restriction on the degree.**
If \(n\) is a power of two or is odd with at most two distinct prime divisors, then
\[
                       \mu(F)=0\quad\text{or}\quad \mu(F)\ge1/100.    \tag{2}
\]
In particular this covers all prime powers.

**Restriction on two nearby indices.**
For a centered polynomial write
\[
                F(X)=X^n+\sum_{j=2}^{n} A_jX^{n-j}.                \tag{3}
\]
Consider any sequence of such monic integer polynomials in odd degrees \(n\).
Suppose the first two indices with nonzero \(A_j\) are coprime odd integers \(d<e\), where
\[
 d\longrightarrow\infty,\qquad e/d\longrightarrow1,\qquad
 de\mid n,\qquad g=\gcd(n,2d+e)=o(d).
\]
Then
\[
                  \liminf \frac{d}{n}\mu(F)>0.                     \tag{4}
\]
All later coefficients are unrestricted.
In particular (4) applies with \(e=d+4\) and \(n=d(d+2)(d+4)\) as odd \(d\) tends to infinity.
An [explicit family](#example) realizes these indices and the full cancellation \(b=n\).

<a id="content"></a>
## Primitive elimination and translation

Put \(H=F'/b\), a primitive polynomial of degree \(n-1\) with positive leading coefficient \(n/b\).
Over \(\mathbb Z[Y]\), multiplication by \(H\) on the quotient by \(F(X)-Y\) has a matrix in the basis \(1,X,\ldots,X^{n-1}\).
Its determinant is the resultant with this monic first argument.
Indeed over a splitting field of \(\mathbb Q(Y)\) the roots \(\alpha\) of \(F(X)-Y\) are distinct, since a common root with \(F'\) would make \(Y\) algebraic.
Evaluation at those roots diagonalizes multiplication with entries \(H(\alpha)\).
Factoring \(H\) and taking the product over \(\alpha\) gives
\[
 \operatorname{Res}_X(F-Y,H)
 =\prod_\alpha H(\alpha)
 =(n/b)^n\prod_{F'(c)=0}(F(c)-Y),
\]
where the sign from reversing the differences is \((-1)^{n(n-1)}=1\).

For every prime \(p\) the matrix reduces to the multiplication matrix over \(\mathbb F_p[Y]\), since division by \(F-Y\) is monic.
The reduction of \(H\) is nonzero even if its degree falls.
Any root of that reduction is algebraic over \(\mathbb F_p\) and hence cannot be a root of \(F-Y\) over \(\mathbb F_p(Y)\).
Thus \(H\) is invertible in the quotient over \(\mathbb F_p(Y)\) by the polynomial Euclidean algorithm, and the determinant is nonzero modulo \(p\).
This proves primitivity.
Replacing \(H\) by \(F'\) multiplies the determinant by \(b^n\).
Consequently
\[
             P_F(z)=(n/b)^n\prod_{F'(c)=0}(z^2-F(c)z+1).
\]
The root formula, including roots on the circle, proves (1).

If \(b<n\), then \(n/b\) is an integer at least two and \(\mu(F)\ge n\log2\).
For \(b=n\), the coefficient \(a\) of \(X^{n-1}\) in \(F\) satisfies \(n\mid(n-1)a\), so \(n\mid a\).
Replacing \(F(X)\) by \(F(X-a/n)\) gives (3), preserves integrality of \(F'/n\) and translates the critical points with their multiplicities and values preserved.
For (3), integrality of \(F'/n\) is equivalent to
\[
             \frac{jA_j}{n}\in\mathbb Z,\qquad
             \frac{A_j}{n}\in\frac1{\gcd(n,j)}\mathbb Z
                  \quad(2\le j\le n).                              \tag{5}
\]
The two conditions are equivalent term by term because \(A_j\) is integral.
They also hold for \(j>n\) on setting \(A_j=0\).

<a id="branch"></a>
## The inverse over the exterior of an ellipse

For a centered \(F\) as in (3) let \(\mu=\mu(F)\) and \(R=\exp(\mu/n)\).
There is a holomorphic injective function \(\psi\) on \(|w|>R\) with
\[
      F(\psi(w))=w^n+w^{-n},\qquad \psi(w)=w+O(w^{-1})
                                   \quad(w\longrightarrow\infty). \tag{6}
\]
To see this put \(t=1/w\) and solve for \(U=t\psi(1/t)\) using
\[
       Q(t,U)=U^n+\sum_{j=2}^n A_j t^j U^{n-j}-1-t^{2n}=0.         \tag{7}
\]
At \(t=0\) the roots are the distinct \(n\)-th roots of unity.
For \(0<|t|<1/R\) a multiple root would give a critical point \(c=U/t\) since \(Q_U=t^{n-1}F'(U/t)\).
This would imply \(\rho(F(c))=\rho(t^{-n}+t^n)=n\log(1/|t|)>\mu\), contrary to (1).

For completeness, near each parameter in this disk take disjoint small circles around the simple roots.
The polynomial stays nonzero on the circles for nearby parameters.
The integral of \(Q_U/Q\) divided by \(2\pi i\) on each circle counts the enclosed roots, by factoring in \(U\), so continuity preserves the count one.
Inserting the factor \(U\) in the integrand gives the enclosed root as a holomorphic function of \(t\).
Continue the root \(U(0)=1\) along each straight segment from zero.
For any one segment a finite subdivision places each subsegment inside such a neighborhood, with the successive local roots matched at the subdivision points.
The same neighborhoods and choices work for all nearby endpoints by continuity and local separation of the roots.
This defines a single holomorphic function on the disk.
Equation (7) gives \(U(t)=1+O(t^2)\), proving the expansion in (6).

For a fixed \(w\) the \(n\) values \(\psi(\zeta w)\), \(\zeta^n=1\), exhaust the roots over \(w^n+w^{-n}\).
They are distinct near infinity by their leading terms and cannot meet anywhere in the domain, since a meeting at a simple root forces local equality and hence equality throughout.
If \(\psi(w_1)=\psi(w_2)\), the two numbers \(w_i^n\) solve the same reciprocal quadratic and have modulus greater than one.
They must agree, and the distinctness just proved gives \(w_1=w_2\).
Differentiating (6) also gives \(\psi'(w)\ne0\).

<a id="area"></a>
## Area with a polynomial weight

For comparison, [Hay59, Part III, §3.1, pp. 74–77](../audits/literature/Hay59/readme.md#area) gives the annular area formula in Lemma 1 and uses enclosed area to bound coefficients.
I inspected these pages of the TIFR electronic edition, including the derivative and weight issues recorded there.
The exterior formula for a normalized univalent map also appears in [McM25, 2 December 2025, Theorem 4.14, p. 114](../literature/pdf/McM25.pdf#page=115).
I checked the statement and boundary integral there for comparison.
We derive the identity below directly since a polynomial applied to \(\psi\) may have multiple preimages.

Fix \(r>R\) and put
\[
           \Omega_r=\{X\in\mathbb C:\rho(F(X))<n\log r\}.
\]
This set is bounded since \(|y|\le 2\exp(\rho(y))\).
Its boundary is the simple regular curve \(\psi(re^{i\theta})\), traversed positively for increasing \(\theta\).
Indeed each \(X\) with \(\rho(F(X))\ge n\log r\) can be obtained by taking the larger root in modulus of \(z^2-F(X)z+1\), taking its \(n\)-th roots \(w\), and using the exhaustion of the fiber in (6).
Thus the levels of equality and strict excess correspond exactly to \(|w|=r\) and \(|w|>r\).
The inner side near the circle has \(\rho(F(\psi(w)))=n\log|w|<n\log r\), and the nonzero complex derivative of \(\psi\) preserves the orientation.

For any polynomial \(B\) write
\[
                 B(\psi(w))=\sum_{l\in\mathbb Z} b_l w^l.
\]
Only finitely many positive powers occur since \(\psi\) has a simple pole at infinity.
With \(dA\) denoting ordinary planar area, we have
\[
 \int_{\Omega_r}|B'(X)|^2\,dA(X)
  =\frac1{2i}\int_{\partial\Omega_r}\overline{B(X)}\,dB(X)
  =\pi\sum_{l\in\mathbb Z} l|b_l|^2r^{2l}.                         \tag{8}
\]
For the first equality write \(X=x+iy\) and \(B=U_1+iV_1\) with real-valued \(U_1,V_1\).
The integral of \(d|B|^2\) around the curve is zero and integration by parts gives the middle expression as \(\int_{\partial\Omega_r} U_1\,dV_1\).
Integrating \(U_1(V_1)_x\,dx\) along the lower and upper ends of vertical slices gives the area integral of \(-\partial_y(U_1(V_1)_x)\).
Horizontal slices give the area integral of \(\partial_x(U_1(V_1)_y)\) for the other term.
Both boundary coordinates are nonconstant real analytic functions of \(\theta\), since a simple closed curve cannot lie in a line.
Their derivatives have only finitely many zeros, so splitting the curve into monotone arcs justifies these slice calculations away from finitely many coordinate levels.
The sum of the two integrands is \((U_1)_x(V_1)_y-(U_1)_y(V_1)_x=|B'|^2\).
For the second equality substitute \(w=re^{i\theta}\).
The series and its derivative converge absolutely and uniformly on this circle, and integrating \(e^{i(l-j)\theta}\) leaves only \(j=l\).

In particular, suppose the positive powers in \(B(\psi(w))\) consist solely of \(w^h\) with coefficient one.
With \(b_{-k}=[w^{-k}]B(\psi(w))\), (8) gives
\[
             \sum_{k\ge1}\frac{k}{h}|b_{-k}|^2R^{-2(h+k)}\le1.      \tag{9}
\]
Indeed the bound holds with \(r\) in place of \(R\).
Take \(r\) down to \(R\) first for each finite sum and then increase the number of terms.
This avoids any regularity assumption at \(|w|=R\).

<a id="change"></a>
## Coefficients by change of variable at infinity

Write
\[
 L(X)=\frac1n\log(F(X)/X^n)=\sum_{j\ge2}L_jX^{-j},\qquad
 c_{h,k}=[w^{-k}]\psi(w)^h \quad(h,k\ge1).
\]
Use the logarithm with zero constant term.
For \(j=h+k<2n\) we claim
\[
                 c_{h,k}=-\frac hk[X^{-j}]\exp(kL(X)).             \tag{10}
\]
We give the change of variable explicitly, using the coefficient argument for exact differentials as in [C901 v553](Yin_C_G0901_v553.md#norms).
The inverse \(w=W(X)\) of the branch (6) near infinity satisfies
\[
 W^n=\frac{F(X)}2\left(1+\sqrt{1-4/F(X)^2}\right),\qquad
 W=X\exp(L(X))(1+O(X^{-2n})).
\]
The square root tends to one and \(W/X\) tends to one, so (6) selects these branches.

For a differential \(f(w)\,dw\) with only finitely many positive powers at infinity take the coefficient of \(w^{-1}\) in \(f\).
Substitution \(w=W(X)\) preserves this coefficient.
For \(w^l\,dw\) with \(l\ne-1\) the substituted differential is the derivative of \(W^{l+1}/(l+1)\), with zero such coefficient.
For \(dw/w\) the coefficient remains one as \(W'/W=X^{-1}+O(X^{-2})\).
Only finitely many terms can contribute.
Apply this to \(\psi(w)^h w^{k-1}\,dw\).
The coefficient of \(X^{-1}\) in \(X^h W^{k-1}W'\) is \(-h/k\) times that in \(X^{h-1}W^k\), by differentiating \(X^h W^k\).
The latter coefficient is \([X^{-j}]\big(W/X\big)^k\).
The relative error begins at index \(2n\), giving (10).

<a id="indices"></a>
## The first index and the first one outside its multiples

Suppose \(b=n\), \(F\) is centered and at least one \(A_j\ne0\).
Let \(d\) be the least such index, and when it exists let \(e\) be the least such index with \(d\nmid e\).
In this section \(e\) can follow several nonzero terms at multiples of \(d\).
Set
\[
                 u=dA_d/n,\qquad v=eA_e/n
\]
when the indicated coefficients exist.
They are nonzero integers by (5).

For \(j=d\) or \(j=e\) and any \(1\le h<j\), a monic polynomial \(B\) of degree \(h\) can be chosen in (9) with
\[
                  [w^{h-j}]B(\psi(w))=-h A_j/n.                   \tag{11}
\]
Indeed the coefficient of order \(i\ge1\) in (7) determines \([t^i]U\) with multiplier \(n\), the remaining terms using only earlier coefficients of \(U\).
Thus the positive indices below \(d\) vanish and \([t^d]U=-A_d/n\).
For \(j=e\), all nonzero indices below \(e\) in \(U\) are multiples of \(d\) by the same induction, and \([t^e]U=-A_e/n\).
In either case \([t^j]U^h=-hA_j/n\).
For \(j=d\), take \(B=X^h\).
For \(j=e\), successively remove every lower positive power of \(w\) in \(\psi(w)^h\) by subtracting a scalar multiple of the corresponding power of \(\psi\), in descending order.
Only powers \(\psi^{h-md}\) with \(m\ge1\) and \(h-md>0\) are needed, since their expansions up to the constant term also decrease in steps divisible by \(d\).
To affect \(w^{h-e}\) such a power would require an index \(e-md\) strictly between zero and \(e\) and indivisible by \(d\).
Its coefficient vanishes, proving (11).

Assume \(\mu<1/100\).
Choosing \(h=\lfloor j/2\rfloor\) in (9) and (11) gives
\[
   \left|\frac{j A_j}{n}\right|
        \le \frac{jR^j}{\sqrt{h(j-h)}}\le \frac{3}{\sqrt2}\exp(1/100)<3.
                                                                    \tag{12}
\]
The middle bound uses \(h(j-h)=\lfloor j^2/4\rfloor\) for \(j\ge2\) and \(j\le n\).
Hence \(|u|\) and, when defined, \(|v|\) belong to \(\{1,2\}\).
In particular \(e\mid 2n\) when \(e\) exists, and \(d\mid n\) unless \(d\) is even and \(|u|=2\).

<a id="even"></a>
## The case of an even first index and \(|u|=2\)

Continue with \(\mu<1/100\) and suppose \(d=2h\), \(|u|=2\).
Then \(h\mid n\) by \(dA_d=nu\).
Put \(s=n/h\ge2\) and \(\varepsilon=-u/2\in\{1,-1\}\).
Use the polynomials
\[
  T_0=2,\qquad T_1=Y,\qquad T_{l+1}=YT_l-\varepsilon T_{l-1},
  \qquad F_0(X)=T_s(X^h).
\]
For \(\varepsilon=1\) this is the [Dickson recurrence used in C904 v43](Yin_C_G0904_v43.md#statement).
For either sign the recurrence gives monic integral \(T_l\) for \(l\ge1\) and
\[
 T_l(\xi+\varepsilon/\xi)=\xi^l+(\varepsilon/\xi)^l,\qquad
 \frac{T_l'(\xi+\varepsilon/\xi)}{l}
       =\frac{\xi^l-(\varepsilon/\xi)^l}{\xi-\varepsilon/\xi}
                     \quad(l\ge1).                                 \tag{13}
\]
The second identity follows by differentiation away from \(\xi^2=\varepsilon\) and then by cancellation.
The quotient on the right is a polynomial in \(Y=\xi+\varepsilon/\xi\) with initial values \(1,Y\) for \(l=1,2\) and the same recurrence.
Consequently \(F_0'/n=X^{h-1}T_s'(X^h)/s\) is integral.
The first nonzero coefficient below the leading term of \(T_s\) is \(-s\varepsilon\) at degree \(s-2\), by induction from \(T_2=Y^2-2\varepsilon\).
Thus \(F_0\) agrees with \(F\) through index \(d\).

The germ \(\psi_0=w(1+\varepsilon w^{-2h})^{1/h}\) with \(\psi_0/w\to1\) satisfies
\[
  \psi_0^h=w^h+\varepsilon w^{-h},\qquad
  F_0(\psi_0)=w^n+\varepsilon^s w^{-n}.
\]
Thus the term \(t^{2n}\) in the equation for \(t\psi_0(1/t)\) carries the factor \(\varepsilon^s\), which has no effect on the recursion through order \(n\).
If \(F\ne F_0\), let \(k>d\) be the first index at which their coefficients differ, by \(\Delta=A_k-[X^{n-k}]F_0\).
Here \(k\le n\).
The recursion in (7) shows that the series \(t\psi(1/t)\) and \(t\psi_0(1/t)\) first differ by \(-\Delta/n\) at order \(k\).
Hence
\[
                 c_{h,h}=\varepsilon,\qquad
                 c_{h,k-h}=-h\Delta/n .
\]
By (5) for both polynomials, \(|\Delta|/n\ge1/\gcd(n,k)\).
Using \(B=X^h\) in (9) yields
\[
  1-R^{-4h}
  \ \ge\ \frac{h(k-h)}{\gcd(n,k)^2}R^{-2k}
  \ \ge\ \frac{h}{2n}\exp(-2\mu),
\]
since \(k>2h\) and \(k\le n\).
But \(1-R^{-4h}\le4h\mu/n\) and \(4\mu<\exp(-2\mu)/2\).
This contradiction gives \(F=F_0\), including the case \(d=n\) where there was no later index to compare.

For any critical point \(Y\) of \(T_s\), solve \(\xi^2-Y\xi+\varepsilon=0\) to write \(Y=\xi+\varepsilon/\xi\).
At \(\xi^2=\varepsilon\) the canceled quotient in (13) is \(s\xi^{s-1}\ne0\) for \(l=s\).
Thus \(\xi^s=(\varepsilon/\xi)^s\), and (13) gives \(T_s(Y)^2=4\varepsilon^s\).
The possible extra critical point of \(X^h\) is zero, with image \(T_s(0)\) equal to zero for odd \(s\) and \(2(-\varepsilon)^{s/2}\) for even \(s\).
If \(\varepsilon^s=1\), all the values are in \([-2,2]\) and \(\mu=0\).
If \(\varepsilon^s=-1\), a root of \(T_s'\) exists since \(s\ge2\), and any of its preimages under \(X^h\) gives a critical value \(\pm2i\) of \(F_0\).
Its contribution \(\log(1+\sqrt2)\) contradicts \(\mu<1/100\).
For \(d=2\) the argument has \(h=1\) and uses no extra critical point at zero.

<a id="degree"></a>
## Descent and the number of primes in the degree

Suppose (2) fails and take a counterexample of least degree within the indicated classes.
By (1) and [translation](#content) we can assume (3) and (5).
The monomial \(X^n\) has \(\mu=0\), so \(d\) exists.
By (12) and the [even case](#even) we have \(d\mid n\).

If every nonzero index is a multiple of \(d\), write \(F(X)=G(X^d)\) with \(G\) monic integral of degree \(q=n/d\).
The identity \(F'/n=X^{d-1}G'(X^d)/q\) shows that \(G'/q\) is integral.
Every root of \(G'\) contributes its multiplicity \(d\) times in the composite, since \(X^d-y\) has degree \(d\) even at \(y=0\).
The factor \(X^{d-1}\) contributes separately at zero.
Thus
\[
                   \mu(F)=d\mu(G)+(d-1)\rho(G(0)).                 \tag{14}
\]
If \(G(0)\) lies outside \([-2,2]\), its integrality gives \(\rho(G(0))\ge\log((3+\sqrt5)/2)\).
Otherwise \(0<\mu(G)<1/100\), impossible for \(q=1\) and contrary to minimality for \(q\ge2\), since the degree classes are closed under divisors.
This includes the case where the constant term is the first nonzero coefficient below the leading term.

We are left with an index \(e\) as in [the coefficient estimate](#indices).
For \(n\) a power of two, \(d\mid n\) and \(e\mid 2n\) make \(d,e\) powers of two, contradicting \(d<e\) and \(d\nmid e\).
For odd \(n\), put \(t=\gcd(d,e)\), \(a=d/t\) and \(f=e/t\).
Then \(a>1\) is odd, \(f>a\), \(\gcd(a,f)=1\), \(a\mid n/t\) and \(f\mid 2n/t\).
Since \(f\) has at most one factor of two and \(f>a\ge3\), it has an odd prime divisor.
Thus \(a\) and \(f\) together use at least two distinct odd primes of \(n\).
By the hypothesis on \(n\) these exhaust its prime divisors.
Each divides just one of \(a,f\), so
\[
                \gcd(n,d+e)=t\gcd(n/t,a+f)=t.                    \tag{15}
\]

Apply (10) with \(h=d\), \(k=e\), so \(d+e<2n\).
A sum of at least two nonzero indices giving \(d+e\) must use an index indivisible by \(d\).
That index is at least \(e\) and every other index is at least \(d\), leaving only \(d,e\).
This applies to the expansion of \(L\) and to its exponential, since indices below \(e\) in \(L\) are also multiples of \(d\).
It gives \(L_d=A_d/n\), \(L_e=A_e/n\) and \(L_{d+e}=A_{d+e}/n-A_dA_e/n\).
Hence
\[
             c_{d,e}=-d(L_{d+e}+eL_dL_e)
                     =-dA_{d+e}/n+uA_e-uv.                      \tag{16}
\]
By (5) and (15) the first term is an integer multiple of \(a\), also when \(d+e>n\).
As \(f A_e=(n/t)v\), we have \(a\mid A_e\).
The odd integer \(a>1\) cannot divide \(uv\in\{\pm1,\pm2,\pm4\}\), whence \(|c_{d,e}|\ge1\).

On the other hand \(af\mid 2n/t\), so
\[
 \frac{d+e}{n}\le2(1/a+1/f)\le4/a,\qquad
 \frac12\log(e/d)\ge\frac12\log(1+1/a)\ge\frac1{2(a+1)}.
\]
Thus \((d+e)\mu/n<\frac12\log(e/d)\).
For \(B=X^d\), the expansion in (9) has only the required positive power, and
\[
               |c_{d,e}|\le\sqrt{d/e}\,R^{d+e}<1.
\]
This proves (2).

<a id="nearby"></a>
## Four contributions for two nearby indices

We now prove (4).
If the lower limit is zero, pass to a subsequence on which \(\mu=o(n/d)\).
By (1) we eventually have \(b=n\), and \(R^j=1+o(1)\) uniformly for \(j=O(d)\).
Since \(de\mid n\), we have \(n\ge de\).
Hence all indices used below are at most \(n\) for large \(d\).
Also \(d<e<2d\), so the second nonzero index \(e\) is the first outside the multiples of \(d\).

Take \(h=(d-1)/2\) and \(B=X^h\) in (9).
For \(d\le j<2d\), (10) gives \(c_{h,j-h}=-hA_j/n\) because a product of two or more nonconstant terms has index at least \(2d\).
The summand for such \(j\) in (9) is
\[
           \frac{h(j-h)}{j^2}\left|\frac{jA_j}{n}\right|^2 R^{-2j}.
                                                                    \tag{17}
\]
At each of \(d,e\) the factor multiplying the integer square tends to \(1/4\).
The two nonzero squares must both be one eventually, since otherwise their sum is at least five.
Thus \(u,v\in\{1,-1\}\), and these two summands contribute \(1/2+o(1)\).

Put \(s=(d+e)/2\) and define \(\ell,\beta\) by
\[
 L_d=u/d,\qquad L_e=v/e,\qquad
 L_{2d}=\ell/d,\qquad L_{d+e}=uv\beta/s .
\]
The only decompositions of \(2d,d+e\) with at least two terms from the support of the \(A_j\) are respectively \(d+d\) and \(d+e\), up to ordering.
Indeed the first two indices are \(d,e\) and \(d+e<3d\).
Expanding the logarithm gives
\[
 \ell=\frac{dA_{2d}}n-\frac{n}{2d}\in\mathbb Z+\tfrac12,\qquad
 \beta=uv\frac{s A_{d+e}}n-\frac{sn}{de}\in\mathbb Z.               \tag{18}
\]
Here (5) and oddness of \(n\) give \(n\mid dA_{2d}\) and \(n\mid s A_{d+e}\), and \(n/d\) is odd.

For \(j=2d\) and \(j=d+e\) formula (10) gives the next two summands of interest in (9) as
\[
 \frac{h(2d-h)}{d^2}
       \left(\ell+\frac{2d-h}{2d}\right)^2 R^{-4d},\qquad
 \frac{h(d+e-h)}{s^2}
       \left(\beta+\frac{s(d+e-h)}{de}\right)^2 R^{-2(d+e)}.         \tag{19}
\]
Indeed the respective quadratic terms after division by \(j-h\) in (10) are \((2d-h)L_d^2/2\) and \((d+e-h)L_dL_e\).
Both prefactors including the powers of \(R\) tend to \(3/4\), so (9) first bounds \(\ell,\beta\).
We may therefore combine (17) and (19) to get
\[
  \frac12+\frac34\left((\ell+3/4)^2+(\beta+3/2)^2\right)\le1+o(1).
\]
On the sets in (18), the two smallest possible absolute distances to \(-3/4\) are \(1/4,3/4\), and the distances to \(-3/2\) are at least \(1/2\), with the next value \(3/2\).
Consequently
\[
                \ell=-1/2,\qquad \beta\in\{-1,-2\}                 \tag{20}
\]
eventually, and the four summands contribute \(47/64+o(1)\).

For any other nonzero coefficient at \(e<j<2d\), (17) is at least \(3/16-o(1)\) uniformly.
Indeed \(h/j\) is between \(1/4-o(1)\) and \(1/2\), and (5) gives a nonzero integer inside the absolute value.
Two such coefficients would raise the lower bound to \(71/64-o(1)\).
Thus at most one further index in this interval can occur.

<a id="mixed"></a>
## The coefficient at twice the first index plus the second

Let \(J=2d+e\), an odd integer less than \(4d\) for large \(d\).
The only unordered pairs of nonzero indices summing to \(J\) are among
\[
                          (d,d+e),\qquad(e,2d).
\]
In fact, if neither index is \(d\) or \(e\), both are greater than \(e\) and hence both are less than \(2d\).
There is at most one available index there, and using it twice gives an even sum.
A triple must be \(d,d,e\), since three copies of \(d\) fall short, one index greater than \(e\) gives excess even with two copies of \(d\), and \(d+2e>J\).
Four or more terms are impossible.
We conclude
\[
 L_J=\frac{A_J}n-\frac{A_dA_{d+e}}n-\frac{A_eA_{2d}}n
                       +\frac{A_d^2 A_e}n\ \in\ \frac1g\mathbb Z.    \tag{21}
\]
For the first term use (5).
For the next two, \(d\mid A_{d+e}\) and \(e\mid A_{2d}\) follow from (5), \(de\mid n\), \(\gcd(d,e)=1\) and oddness of \(e\).
Use \(A_d=un/d\) and \(A_e=vn/e\) to see that these terms are integral.
The last term is \(v n^2/(d^2e)\), also integral.

The same list suffices for the nonlinear terms of \(\exp((d+e)L)\) at \(J\).
Every index in the support of \(L\) is a sum of indices from (3).
In particular its support below \(2d\) agrees with that of the \(A_j\), so the exclusion of extra pairs and triples still applies.
Use (10) with \(h=d\), \(k=d+e=2s\) and then (20) to obtain
\[
 \begin{aligned}
 c_{d,d+e}
  &=-dL_J-d(d+e)(L_dL_{d+e}+L_eL_{2d})
                 -\frac{d(d+e)^2}{2}L_d^2L_e\\
  &=-dL_J-v\left(2\beta-\frac{s}{e}+\frac{2s^2}{de}\right)
   =-dL_J-v\left(2\beta+\frac{s}{d}\right).
 \end{aligned}                                                       \tag{22}
\]
The factor \(1/2\) in the cubic term accounts for the two equal indices.
The last equality uses \(2s-d=e\).

By (9) with \(B=X^d\),
\[
            |c_{d,d+e}|\le\sqrt{\frac{d}{d+e}}R^J
                              \longrightarrow\frac1{\sqrt2}.
\]
The second term in the last expression of (22) is bounded.
If \(L_J\ne0\), (21) gives \(|dL_J|\ge d/g\), which tends to infinity by hypothesis.
Hence \(L_J=0\) eventually.
Now \(s/d\to1\), so (20) and (22) give \(\liminf |c_{d,d+e}|\ge1\), a contradiction.
This proves (4).

<a id="example"></a>
## A family with complete cancellation

Let \(d\ge5\) be odd, \(e=d+4\), \(s=d+2\), \(n=dse\).
The three factors of \(n\) are pairwise coprime.
The residues of \(J=3d+4\) modulo \(d,s,e\) are represented by \(4,-2,-8\), respectively.
Thus \(\gcd(n,J)=1\).
For any integer \(a\), possibly depending on \(d\), take
\[
 F(X)=(X^d+1)^{n/d}+(X^e+1)^{n/e}-X^n
                          +n(s+a/s)X^{n-d-e}.                       \tag{23}
\]
Each of the first two powers separately has critical values in \(\{0,1\}\), as is seen by differentiating.
Their sum with the subtraction in (23) is monic.
The correction is integral since \(s\mid n\), and its derivative divided by \(n\) has coefficient \((n-2s)(s+a/s)\in\mathbb Z\).
The other three derivatives divided by \(n\) are integral by direct differentiation.
Hence (1) charges only the critical values.
The powers have positive binomial coefficients and the correction can change only one coefficient, so the number of terms grows without bound.
Since \(e<2d\), the first two indices are \(d,e\) with \(u=v=1\).
Neither \(d\) nor \(e\) divides \(d+e\), so \(A_{d+e}=n(s+a/s)\), giving \(\beta=a\) in (18).
Thus (4) applies even when the correction takes one of the two values surviving (20).

<a id="limits"></a>
## Scope of the exclusions

A sequence of monic integral \(F\) with \(F'/n\) integral and \(0<\sum_{F'(c)=0}\rho(F(c))\to0\) would give integer polynomials of positive total logarithmic measure tending to zero by (1).
The degree restriction (2) and the separate coefficient restriction (4) exclude specified inputs to this construction.
The last step of (22) uses \(d/g\to\infty\) to force \(L_J=0\).
For larger common divisors this implication needs another argument.
All estimates concern the entire output, with the full multiplicities in (1).
They give no corresponding lower bound for each positive factor and no representation of arbitrary small positive measures by these outputs.

## Assessment history

### Decision critical-values

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:46 |
| status | proved |
| reason | I accept (1), (2) and (4) and the example (23) after R3152 and R3153. The primitive determinant calculation works even at primes where the derivative loses degree after normalization. The inverse branch is injective on the required exterior domain. The area formula is derived with the actual polynomial weight. I also checked the cited comparison in McM25 at printed page 114. The mixed index obstruction in (4) uses the stated common divisor condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v1](#statement) | The critical value construction, the gap for powers of two and odd degrees with at most two prime factors counted without repetitions, and the precise asymptotic restriction (4). |
| argument | [Elimination](#content) | The content at every prime and the integral centering. |
| argument | [Inverse branch](#branch) | Monodromy and univalence beyond the ellipse of all critical values. |
| argument | [Weighted area](#area) | Positivity on the preimage and the Laurent coefficient bound. |
| argument | [Coefficients](#change) | Laurent substitution at infinity through indices below twice the degree. |
| argument | [First indices](#indices) | The coefficient restrictions on the first two relevant indices. |
| argument | [Comparison](#even) | Rigidity after the even index saturates its estimate. |
| argument | [Degree classes](#degree) | Descent by composition and the separate degree classes. |
| argument | [Four contributions](#nearby) | Concentration at the first two indices and the next mixed and double indices. |
| argument | [Later mixed index](#mixed) | Divisibility and the leading obstruction under the common divisor hypothesis. |
| argument | [Growing family](#example) | Complete cancellation and adjustable coefficient. |
| argument | [Scope](#limits) | The lack of a factor estimate or a reduction from the general question. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Formula retaining all factors and their multiplicities. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with the unit circle included. |
| support | [C426 v1](Yin_C_G0426_v1.md#critical-factor-and-value-account) | Critical values as a diagnostic. |
| support | [C1019 v3](Yin_C_G1019_v3.md#fibers) | The location estimate for repeated roots. |
| support | [Hay59](../audits/literature/Hay59/readme.md#area) | The annular calculation and its typographical qualifications. |
| support | [McM25](../audits/literature/McM25/readme.md#area) | The unweighted exterior comparison. |
| support | [C901 v553](Yin_C_G0901_v553.md#norms) | Coefficient change by an exact differential. |
| support | [C904 v43](Yin_C_G0904_v43.md#statement) | Positive sign Dickson comparison. |
| review | [R3152](../audits/reviews/Yin_R_G3152_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3153](../audits/reviews/Yin_R_G3153_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-critical-values)
