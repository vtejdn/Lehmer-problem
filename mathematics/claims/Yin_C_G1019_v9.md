---
author: Yin
---

# A square root bound for polynomial changes of a trace of arbitrary multiplicity

<a id="origin"></a>
## Cancellations near real roots

I developed this argument on 1 January 2027 UTC for Sheng Yin in [the level test](../strategies/Yin_S_G0083.md#inverse) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [constant level estimate](Yin_C_G0345_v955.md#statement) uses a positive exponential moment on each interval between two real roots.
The [polynomial change estimate](Yin_C_G1019_v7.md#statement) allows a changing denominator, using a high derivative after removing its poles.
Here I compare two logarithmic derivatives with the same numerator.
Interlacing controls their signed integrals even when a pole of one factor nearly cancels a pole of another.
A comparison on an ellipse then charges the loss to the number of roots of the change and the number of nonreal roots of the new trace.

<a id="statement"></a>
## The estimate and the record obstruction

Use natural logarithms and the [circle normalization](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(\nu\).
Write \(x=2\cos\theta\) at \(z=e^{i\theta}\).
For a nonzero polynomial \(A\) write \(A^\sharp(z)=z^{\deg A}A(z+z^{-1})\) and use the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [centered Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m(P)=\int\log|P|\,d\nu=\log|a|+\sum_j\log^+|\alpha_j|,
 \qquad P=a\prod_j(z-\alpha_j).
\]
Here \(\log^\pm t=\max(0,\pm\log t)\) for \(t>0\).
Use the limiting values at zero and work almost everywhere when taking quotients.
All root counts include multiplicity unless specified.

Let \(Q\) be any monic real polynomial of degree \(N\ge3\).
Let \(B\ne0\) be real of degree \(b<N\) with \(m(B^\sharp)\ge0\), in particular any nonzero integral polynomial of that degree.
Put
\[
 \begin{gathered}
   F=Q+B,\qquad P=Q^\sharp,\qquad \mu=m(P),\\
   s=\#\{y\notin\mathbb R:F(y)=0\},\qquad k=b+s,\qquad
   J=\int\log^+|B(x)/Q(x)|\,d\nu .
 \end{gathered}
\]
For an absolute \(\kappa>0\) and with absolute implied constants,
\[
       \boxed{\quad k\le\kappa N\quad\Longrightarrow\quad
                          J\ll 1+\mu+k^2/N .\quad}                       \tag{1}
\]
Thus \(\min(J,N)\ll 1+\mu+k^2/N\) throughout.
No restrictions are imposed on the coefficients apart from those just given.
The two polynomials may have common factors and the real roots may lie outside the trace interval.
The degree restriction matters for (1).
For \(Q=X^2-2\) and \(B=-M\) with \(M\to+\infty\), both roots of \(F\) are real, \(\mu=k=0\), and \(J\ge\log(M/2)\).
For \(Q=X\) the same example works.

For integral \(Q,B\) and any fixed \(A_0>0\), there is a uniform positive lower bound for \(\mu\) if
\[
        k\le A_0\sqrt N,\qquad
        P\text{ has a zero off the unit circle at which } B^\sharp
              \text{ does not vanish}.                                \tag{2}
\]
There is no bound on multiplicities in (2).
More generally the same conclusion holds if the reduced quotient \(B^\sharp/P\) has any nontorsion pole.
In particular arbitrary monic reciprocal cyclotomic padding with constant coefficient one and even degree is allowed, counting the degree and intersections after padding and retaining such a pole.

On every shrinking sequence of [strict records](Yin_C_G0933_v35.md#records) \(P\) of degree \(d=2N\) let \(V\) have columns the coefficients of \(z^j P\), \(0\le j<d\), in length \(2d\), and put \(G=d^{-1}\log\det(V^*V)-2\mu\).
Eventually, simultaneously for every nonzero integral \(B\) of degree \(b<N\),
\[
       \boxed{\quad b+s\gg\sqrt{NG}\gg\sqrt N\,\mu^{-1/6} .\quad}        \tag{3}
\]
More precisely \(b+s\gg\sqrt{N\min(J,N)}\) on this tail.
The first bound in (3) also holds when \(B\) has real coefficients, \(m(B^\sharp)\ge0\) and \(J\ge cG\), with a constant depending on \(c>0\).

<a id="derivative"></a>
## Comparing the two logarithmic derivatives

Use the rational function
\[
        D=\frac{F'}{F}-\frac{B'}B
          =\frac{F'B-FB'}{FB}.
\]
It is nonzero since at infinity it has leading term \((N-b)/X\) in the variable \(X\).
The numerator before reduction is also \(Q'B-QB'\), so
\[
      \frac{Q'}Q-\frac{F'}F=\frac BQ D .
\]
For a real nonzero polynomial \(A\) of degree at most \(N\), the logarithmic derivative with respect to \(\theta\) of \(A(2\cos\theta)\) is
\[
       -2\sin\theta\,\frac{A'(x)}{A(x)}
        = i\left(\frac{z(A^\sharp)'(z)}{A^\sharp(z)}-\deg A\right).
\]
By [C345 v902, (5)](Yin_C_G0345_v902.md#derivatives) with degree bound \(2N\), the integral of the square root of the modulus of this expression divided inside the root by \(N\) is bounded by an absolute constant.
The same is true of a difference of two of them by subadditivity.
Thus for \(U=-2\sin\theta\,D(x)/N\) and \(U_1=U B(x)/Q(x)\) we have
\(\int\log^+|U|+\int\log^+|U_1|\ll1\), using \(\log^+t\le2\sqrt t\).
Since \(2|\sin\theta|=|1-z^2|\) has logarithmic integral zero,
\[
    J\le\int\log^+|U_1|+\int\log^-|U|
      \le C-\int \log|D(2\cos\theta)/N|\,d\nu .                          \tag{4}
\]
All signed integrals are finite by factorization, even with multiple zeros on the circle.

<a id="interlacing"></a>
## Separating interlacing zeros from the other zeros

At any pole \(D\) has order one and residue the difference of the root multiplicities of \(F,B\).
Mark each real pole with positive residue and order them as \(a_1<\cdots<a_m\).
There are at most \(k\) remaining poles, since each uses a nonreal root of \(F\) or a root of \(B\).
For consecutive marks with no other real pole strictly between, \(D\) goes from positive infinity to negative infinity on that interval.
Choose one zero in it and pair this zero with the mark on the left.
At most \(k+1\) marks are unpaired, counting the last one if present.
There is one fewer finite zero than finite poles by the term at infinity, so in the factorization
\[
        D(X)=(N-b)\,D_0(X)\prod_{u\in\mathcal U}(X-u)^{\epsilon_u},
        \qquad
        D_0(X)=\prod_{(a,y)}\frac{X-y}{X-a},\qquad
        \epsilon_u\in\{1,-1\},                                       \tag{5}
\]
the list \(\mathcal U\) of remaining zeros and poles has size \(O(k+1)\).
Here \(a<y\) runs over the chosen pairs, and the intervals \([a,y]\) are disjoint.
For \(Z\notin\mathbb R\) this gives
\[
       |D_0'(Z)/D_0(Z)|
          \le\sum_{(a,y)}\int_a^y\frac{dt}{|Z-t|^2}
          \le\pi/|\Im Z|.                                             \tag{6}
\]

Write \(v_w(\theta)=2\cos(\theta+iw)\) for \(w\ge0\).
If \(u=\gamma+\gamma^{-1}\) and \(|\gamma|\ge1\), define \(\rho(u)=\log|\gamma|\).
Factoring \(v_w-u\) as \((z_0-\gamma)(z_0-\gamma^{-1})/z_0\) with \(z_0=e^{-w+i\theta}\) and applying the root formula gives
\[
        \int\log|v_w-u|\,d\nu=\max(w,\rho(u)).
\]
For \(u\) real, \(\rho(u)\) is zero on \([-2,2]\) and increases with \(|u|\) on each exterior ray.
Consequently \(u\mapsto(w-\rho(u))_+\) has total variation \(2w\) on the real axis.
The total difference from the paired factors when changing the parameter from zero to \(w\) is at most \(2w\) in absolute value, by disjointness.
Each remaining factor costs at most \(w\).
It follows that
\[
 \left|\int\log|D(v_w)/N|\,d\nu-\int\log|D(v_0)/N|\,d\nu\right|
                        \ll(k+1)w.                                    \tag{7}
\]

<a id="ellipse"></a>
## A lower estimate on an ellipse

Fix \(w>0\), \(t=\min(1,w)\).
On the upper parameter interval \(0\le\theta\le\pi\) write
\[
           Z=v_w(\theta),\qquad
           \Delta=2\sinh w\,(\sin\theta+t).
\]
In particular \(|\Im Z|\le\Delta\).
We prove the following implication, with constants allowed to depend only on fixed \(c_0,C_0>0\).
Suppose that at every such parameter there are at least \(c_0 Nt\) real roots of \(F\) within distance \(C_0\Delta\) of \(Z\), counted with multiplicity.
Then there exists \(\eta=\eta(c_0,C_0)>0\) such that
\[
          k\le\eta Nt
                \quad\Longrightarrow\quad J\ll 1+(k+1)w.               \tag{8}
\]

First compare the values at \(Z\) and a symmetric pair of points.
Let \(h\) range with uniform area probability over the disk of center \(4i\Delta\) and radius \(\Delta/2\).
At \(Z+h\) and \(Z-h\) the imaginary part has absolute value between \(2\Delta\) and \(6\Delta\).
The terms \(1/(Z\pm h-y)\) from all real roots \(y\) of \(F\) have imaginary parts of the same sign at either point.
By the assumed count, the modulus of their sum is at least \(c_1 Nt/\Delta\) for some \(c_1>0\) at both points.
The sum of the absolute values of the other terms, from the nonreal roots of \(F\) and all the roots of \(B\), at both points together has mean \(O(k/\Delta)\).
Indeed the integral of the reciprocal distance to any point over a disk of radius \(\Delta/2\) is \(O(\Delta)\), by splitting at distance \(\Delta\) and integrating in polar coordinates.
For sufficiently small \(\eta\), on a set of probability at least \(3/4\) both values satisfy
\[
                    |D(Z\pm h)|\ge c_1 Nt/(2\Delta).                   \tag{9}
\]

Off the endpoints, comparison of the paired factors using (6) gives
\[
     \left|\log|D_0(Z\pm h)|-\log|D_0(Z)|\right|
                 \ll 1+\log\!\left(1+\frac t{\sin\theta}\right).
\]
In fact reflect either point across the real axis when necessary, which preserves the modulus.
In the same half plane one can move vertically from height \(|\Im Z|\) to \(6\Delta\), horizontally by at most \(5\Delta\), then vertically to height at least \(2\Delta\), using absolute heights.
The integral of \(1/|\Im Z|\) along this path has the claimed bound.

For an unpaired factor indexed by \(u\) put \(r=|Z-u|/\Delta\).
At nonzero distance, the mean over \(h\) of
\[
    \left|\log|Z+h-u|+\log|Z-h-u|-2\log|Z-u|\right|
\]
is bounded by \(C\,L(r)\), where
\[
       L(r)=
        \begin{cases}
           1+\log(10/r),&0<r\le10,\\
           100/r^2,&r>10.
        \end{cases}
\]
For \(r\le10\) divide each distance by \(\Delta\) before taking logarithms.
The means of the first two absolute logarithms after division are uniformly bounded by integration on a bounded disk, since \(\int_0^1 u|\log u|\,du<\infty\).
For \(r>10\) the paired displacement gives \(\log|1-h^2/(Z-u)^2|\), whose absolute value is \(O(r^{-2})\).
The cancellation of the linear term matters for the sum over the parameter interval.

Consequently there is an \(h\) satisfying (9) with the sum of these absolute differences over \(\mathcal U\) at most \(4C\sum_{u\in\mathcal U} L(|Z-u|/\Delta)\).
This follows by the mean bound and exclusion of a set of probability at most \(1/4\), with the empty list automatic.
By (5), averaging the two logarithms at this pair of points yields
\[
  \log|D(Z)/N|
      \ge \log(t/\Delta)
       - C_2\left(1+\log(1+t/\sin\theta)
                    +\sum_{u\in\mathcal U} L(|Z-u|/\Delta)\right).       \tag{10}
\]
We may omit finitely many parameter values at zeros or poles.

For each fixed \(u\), choose \(\phi\in[0,\pi]\) minimizing \(|v_w(\phi)-u|\).
By the triangle inequality and subtraction of cosines,
\[
 \begin{aligned}
  2|Z-u|&\ge |Z-v_w(\phi)|\\
        &=4\left|\sin((\theta+\phi)/2+iw)\right|
                           \left|\sin((\theta-\phi)/2)\right|\\
        &\gg(\sin\theta+\sinh w)|\theta-\phi|
         \gg(\Delta/t)|\theta-\phi|.
 \end{aligned}
\]
Indeed \(\sin((\theta+\phi)/2)\ge\sin\theta/2\) by concavity, and the squared modulus of the complex sine adds \(\sinh^2 w\) to the real squared sine.
The last inequality uses \(\sinh w\asymp w\) for \(w\le1\) and \(t=1\) for \(w\ge1\).
Since \(L\) is decreasing and integrable on the positive half line, each integral of \(L(|Z-u|/\Delta)\) over this parameter interval costs \(O(t)\).
Also \(\log(t/\Delta)\ge -C_3-w\) and \(\log(1+t/\sin\theta)\) has bounded integral.
The other half of the ellipse gives the same integral by conjugation.
Using (10), (7) and (4) proves (8).

<a id="coarse"></a>
## Supplying real roots on a large ellipse

We first show for a sufficiently small absolute \(\kappa_1>0\) that
\[
                 k\le\kappa_1 N\quad\Longrightarrow\quad
                             J\ll 1+\mu+k .                             \tag{11}
\]
Use \(j=b+1\le N\) and the monic polynomial \(U=Q^{(j)}/(N(N-1)\cdots(N-j+1))\).
Since \(F^{(j)}=Q^{(j)}\), this also normalizes \(F^{(j)}\).
Each coefficient of \(U\) comes from a distinct coefficient of \(Q\) multiplied by a number in \([0,1]\).
At a trace root \(y=\gamma+\gamma^{-1}\), \(|\gamma|\ge1\), one has \(1+|y|\le3|\gamma|\).
Bounding the coefficient sum of \(Q\) by the product of these bounds gives \(m(U)\le N\log 3+\mu\) for the ordinary polynomial \(U\).
Take \(w=32(1+\mu/N)\).
There are at most \((N\log3+\mu)/w\le N/16\) roots of \(U\) of modulus greater than \(e^w\).
On each of the two open real rays outside \([-e^w,e^w]\), every differentiation loses at most one real root in the count by Rolle's theorem, retaining repeated roots with their lowered multiplicities.
Hence at least \(N-s-2j-N/16\ge N/8\) real roots of \(F\) lie in the closed interval for \(\kappa_1\le1/16\), since \(s+2b\le2k\) and \(N\ge3\).
Here \(\Delta\asymp e^w\) and \(|Z|\ll e^w\) uniformly.
Apply (8), decreasing \(\kappa_1\) once more for its hypothesis on \(k\).
This gives \(J\ll1+(k+1)(1+\mu/N)\ll1+k+\mu\).

<a id="angles"></a>
## Real roots on the smaller ellipse

Set \(L=1+\mu+J\).
On the circle write \(g_A=\log|A^\sharp|\) for \(A=F,B\).
The following bounds use cancellation between two integrable logarithms,
\[
 \begin{aligned}
   \int\max(g_F,g_B)
       &\le \log2+\int\log\max(|Q(x)|,|B(x)|)
        = \log2+\mu+J\le L,\\
   m(F^\sharp)&\le L,\qquad
   \int |g_F-g_B|
        =2\int\max(g_F,g_B)-m(F^\sharp)-m(B^\sharp)\le 2L .
 \end{aligned}                                                         \tag{12}
\]
Indeed \(F^\sharp\) is monic and \(m(B^\sharp)\ge0\).
Only the difference requires an absolute logarithmic integral here.

Fix \(0<w\le1/10\) and a parameter \(\theta\in[0,\pi]\).
Take a fixed smooth function on \(\mathbb R\) supported inside \((0,1)\), between zero and one with positive integral.
Rescale it to the interval of length \(w\) starting at \(\min(\theta,\pi-w)\) and extend by zero on the rest of the circle, obtaining \(\psi\).
Thus the support lies in \((0,\pi)\) within angular distance \(w\) of \(\theta\).
For the multiplier \(\Lambda\) of symbol \(|n|\) on frequency \(n\),
\[
             \int\psi\,d\nu\asymp w,\qquad
                 \|\Lambda\psi\|_\infty\ll1/w .
\]
For the latter bound use the [second difference kernel](Yin_C_G0917_v140.md#circle) integrating
\((2\psi(y)-\psi(y+a)-\psi(y-a))/(4\pi\sin^2(a/2))\) over \(0<a<\pi\).
The numerator is \(O(\min(1,a^2/w^2))\) by the second derivative bound, giving the estimate.

For each zero \(\beta\) of a lift \(A^\sharp\), let \(u_\beta=|\log|\beta||\) and \(\phi_\beta=\arg\beta\).
Use the [Poisson probability](../audits/literature/ABR01/readme.md#selected-poisson-attribution) operator \(\mathcal P_u\) with symbol \(e^{-u|n|}\), including the identity at \(u=0\).
Its density at \(u>0\) relative to \(\nu\) is \((1-e^{-2u})/|1-e^{-u+i\theta}|^2\) by geometric summation.
Then
\[
  2\deg(A)\int\psi\,d\nu
    =\sum_{A^\sharp(\beta)=0}(\mathcal P_{u_\beta}\psi)(\phi_\beta)
           +2\int g_A\Lambda\psi\,d\nu.                                 \tag{13}
\]
In fact the [linear factor expansion](Yin_C_G0917_v130.md#linear) at \(n\ne0\) gives
\(-e^{-u_\beta|n|-in\phi_\beta}/(2|n|)\) for the \(n\)-th Fourier coefficient of \(\log|z-\beta|\), using \(e^{-in\theta}\) in the coefficient integral.
Pairing with the multiplier and including the constant terms of the probabilities gives (13).
Also
\[
          \|\mathcal P_u\psi-\psi\|_\infty\le u\|\Lambda\psi\|_\infty ,
\]
by integrating \(-\mathcal P_v\Lambda\psi\) over \(0\le v\le u\).
Smoothness gives absolute convergence for these calculations.
This is the single interval form of the test used in [the constant change analysis](Yin_C_G1019_v8.md#long).

Subtract (13) for \(B\) from that for \(F\).
The Poisson sum for \(B\) is nonnegative, so by (12) the Poisson sum for \(F\) is at least \(2(N-b)\int\psi\,d\nu-O(L/w)\).
The product of the moduli of the roots of \(F^\sharp\) is one, whence \(\sum u_\beta=2m(F^\sharp)\le 2L\) on this list.
Replacing its Poisson values by the angular samples of \(\psi\) costs \(O(L/w)\).
At most \(2s\) samples come from nonreal roots of \(F\).
Real roots outside \((-2,2)\) give zero, and each inside contributes at most one by the support restriction.
Since \(b\le k\le\kappa_1 N\), for absolute \(c_2,C_4>0\) we obtain at least
\[
                      c_2 N w-C_4 L/w-2s                               \tag{14}
\]
real roots \(2\cos\phi\) of \(F\) with \(|\phi-\theta|\le w\).
Each has distance \(O(w(\sin\theta+w))=O(\Delta)\) to \(Z\), by the addition formulas for cosines and \(\sinh w\asymp w\).
This includes \(\theta=0,\pi\).

<a id="choice"></a>
## Choosing the size of the ellipse

Take \(K\) an absolute constant so large that \(C_4/K^2<c_2/4\).
Set \(w=K\sqrt{L/N}\).
When \(w>1/10\), (11) gives \(N\ll1+\mu+k\), where \(K\) is now fixed.
Thus \(k\ll1+\mu+k^2/N\), by multiplying that inequality by \(k/N\le1\).
Equation (11) proves (1) in this case.

For \(w\le1/10\), take a sufficiently small absolute \(\epsilon>0\).
If \(k>\epsilon N w\), then \(J\le L\ll k^2/N\) directly.
Otherwise (14) gives at least \(c_2 Nw/2\) roots at distance \(O(\Delta)\).
Take \(\epsilon\le c_2/8\) here and small enough for (8) with these fixed constants.
Then
\[
                    J\ll1+k\sqrt{(1+\mu+J)/N}.
\]
Absorb half of \(1+\mu+J\) after completing a square to get (1).
The truncated bound for larger \(k\) follows from \(N\ll k^2/N\) when \(k>\kappa_1 N\).
This proves all the real polynomial estimates with \(\kappa=\kappa_1\).

<a id="arithmetic"></a>
## Surviving poles and the determinant bound

For integer inputs the finite contributions to the [joint height](Yin_C_G0904_v309.md#statement) of \(B^\sharp,P\) are zero since \(P\) is monic.
The archimedean contribution is \(\mu+J\).
In (2) we may assume \(\mu\le1\), and for large \(N\) formula (1) bounds the joint height in terms of \(A_0\).
Any nontorsion pole of \(B^\sharp/P\) retains its primitive rational minimal polynomial in the reduced denominator.
Apply [C904 v309, (1)–(3)](Yin_C_G0904_v309.md#statement) over the rationals using this divisor and one embedding.
Its measure is positive by [Kronecker's criterion for the monic divisor](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so the conclusion bounds it below by a positive constant depending only on \(A_0\).
It divides \(P\) and all remaining integral factors have nonnegative measure.
Bounded \(N\) follows by [fixed degree finiteness at bounded measure](Yin_C_G0933_v35.md#records).
A zero as in (2) supplies such a pole.
Multiplication by the allowed padding preserves the monic trace representation by pairing reciprocal powers and using \(z^j+z^{-j}\in\mathbb Z[z+z^{-1}]\).

For (3) the [strict record reduction](Yin_C_G0933_v35.md#records) gives irreducibility, \(d\to\infty\) and degree \(d\) at every positive power of each root on the tail.
All poles survive since \(\deg B^\sharp=2b<d\).
Apply [C904 v333 for bounded span](Yin_C_G0904_v333.md#statement) with the integral numerator \(B^\sharp\), full support fraction one, span at most \(d\), and the same polynomial at every embedding.
The positive logarithmic integral is \(J\).
By the [fixed penalty comparison](Yin_C_G0904_v333.md#scale), [C933 v226, (3)](Yin_C_G0933_v226.md#records) and the [upper bound by complementary determinants](Yin_C_G1019_v7.md#gram),
\[
                 J\gg G\gg \mu^{-1/3},\qquad G\ll\log(2N).
\]
Thus \(\min(J,N)\gg G\to\infty\), and the truncated estimate gives (3) with the asserted refinement.
For the real coefficient variant the same deduction uses the assumed lower bound on \(J\).

This strengthens the exponent in the polynomial change obstruction without any bound on the size of the coefficients or on the root multiplicities.
It does not supply a polynomial change with few nonreal roots on an arbitrary record.

## Assessment history

### Decision interlaced-derivatives

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:38 |
| status | proved |
| reason | I accept (1) through (3) after R3148 and R3149. The derivative quotient replaces the pointwise lower bound near a possibly cancelled pole. Interlacing bounds the cost of the move to the ellipse, and the two symmetric displacements remove the linear terms from the remaining loss. The real estimate requires degree at least three. The arithmetic consequence with a surviving pole retains the verification scope of C904 v309, including the recorded external checks through C345 v1004. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v9](#statement) | A bound for the logarithmic integral of a polynomial change and the resulting square root threshold for all multiplicities, with an additional determinant estimate on strict records. |
| argument | [Quotient](#derivative) | Reduction to one signed mean. |
| argument | [Real poles](#interlacing) | Paired factors and the change of ellipse. |
| argument | [Symmetric displacements](#ellipse) | The lower bound from real roots with control at both ends. |
| argument | [Large ellipse](#coarse) | Counting bounded roots via derivatives. |
| argument | [Small ellipse](#angles) | Poisson comparison after subtracting the logarithms. |
| argument | [Size of the ellipse](#choice) | The two estimates and the uniform constants. |
| argument | [Applications](#arithmetic) | The full surviving divisor, the determinant and the quantitative bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalized logarithmic measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The root formula including the leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula. |
| dependency | [C345 v902](Yin_C_G0345_v902.md#derivatives) | The half moment for the logarithmic derivative on the circle. |
| dependency | [C917 v140](Yin_C_G0917_v140.md#circle) | Second difference formula for the multiplier. |
| dependency | [ABR01](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | The Poisson probability in the disk. |
| dependency | [C917 v130](Yin_C_G0917_v130.md#linear) | Fourier coefficients for single factors. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | A positive lower bound for a surviving rational divisor at bounded joint height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker criterion for the divisor. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Fixed degree finiteness and the strict record reduction. |
| dependency | [C904 v333](Yin_C_G0904_v333.md#statement) | The positive integral for a short numerator. |
| dependency | [C904 v333](Yin_C_G0904_v333.md#scale) | The comparison with the determinant. |
| dependency | [C933 v226](Yin_C_G0933_v226.md#records) | The determinant lower bound. |
| dependency | [C1019 v7](Yin_C_G1019_v7.md#gram) | Upper bound from the complementary determinants. |
| support | [C345 v955](Yin_C_G0345_v955.md#statement) | The local argument for a constant. |
| support | [C1019 v7](Yin_C_G1019_v7.md#statement) | The earlier polynomial change bound. |
| support | [C1019 v8](Yin_C_G1019_v8.md#long) | The comparison on several intervals. |
| review | [R3148](../audits/reviews/Yin_R_G3148_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3149](../audits/reviews/Yin_R_G3149_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-interlaced-derivatives)
