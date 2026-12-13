---
author: Yin
---

# Finite coefficient tests for the four rotated sums

<a id="scope"></a>
## Question and scope

This unit supplies the real-variable bounds in [the stationary prefix argument](../../../claims/Yin_C_G0345_v913.md#statement) and the finite matrix witness for [the late disagreement](../../../claims/Yin_C_G0345_v914.md#statement).
A research delegate for Yin developed both tests for the [Lehmer Task](../../../tasks/Yin_T_G0001_v1.md#contract).
Exploratory numerical calculations suggested the orders and the witness.
The certificates use only integers, rational numbers and intervals with directed rational endpoints.
They establish the finite inequalities below subject to the mathematical reductions in the two Claims.

## Files

| Program | Role |
| --- | --- |
| [stationary.py](stationary.py) | Check the seventh-order polynomial identities, hypergeometric bounds, integrals, two special angles and interval covering for the successive disk tests. |
| [late.py](late.py) | Bound the covering derivative, form the exact two-variable series, reconstruct a finite vector by integer operations and check it against the unrounded matrix. |

## Reproduction

Run these two independent commands at the project root.

~~~text
python -B mathematics/computations/programs/Yin_J_G0203/stationary.py
python -B mathematics/computations/programs/Yin_J_G0203/late.py
~~~

Both programs use the Python standard library.
The checks were run with Python 3.13.15.
There are no input files, random choices or stored outputs.
The two programs retain the generation parameters and checking procedures needed to reconstruct the certificates.
They raise an exception on a failed comparison and print the results only after the program's checks succeed.

<a id="enclosures"></a>
## Enclosing the covering on the arc

Use the [arc formulas](../../../claims/Yin_C_G0345_v913.md#arc) with \(p=(1-\cos(t/2))/2\), \(0<t\le\pi\).
Write
\[
 U(p)=\sum_{j\ge0} u_j p^j,\quad
 E(p)=\sum_{j\ge0} e_j p^j,\quad u_0=1,\quad e_0=0,
\]
\[
 u_j=u_{j-1}\frac{(4j-3)(4j-1)}{16j^2},\qquad
 e_j=u_j\sum_{l=1}^j
        \left(\frac4{4l-3}+\frac4{4l-1}-\frac2l\right).
\]
Here \(0<u_j\le1\) and \(0\le e_j/u_j<5\), since the first increment is \(10/3\) and the later increments are at most \(1/(l(l-1))\).
At \(p\le1/2\) take the polynomials through degree 26 and the derivative of the truncated \(U\).
The remaining positive sums for \(U,U',E\) are bounded by \(2^{-26},56\cdot2^{-26},5\cdot2^{-26}\), respectively, by the geometric series and its derivative.
The bounds give
\[
 g_0=\frac{2}{U(1/2)U'(1/2)}-\log 2+\frac{E(1/2)}{U(1/2)}
                    \in(4.1588737,4.1588833).
\]
Evaluate
\[
 \ell=\tfrac14 U(p)\big((g_0-\log p)U(p)-E(p)\big),\qquad r=1-2p,\qquad
 s=2\sqrt{p(1-p)},\qquad a=\ell^{-1}-r-8p(1-p)U'/U .
\]

Directed operations enclose each real number by integer endpoints in units of \(10^{-14}\).
The implementation takes the floor of a lower endpoint and the ceiling of an upper endpoint, using the four endpoint products for multiplication.
Reciprocals require a positive lower bound.
Integer square root on scaled endpoints, adding one unit at the upper end, encloses the nonnegative square root.
After doubling a logarithm argument to the interval \([1,2]\), use \(2\sum_{j=0}^{14} z^{2j+1}/(2j+1)\), \(z=(y-1)/(y+1)\).
The error \(2(1/3)^{31}/(31(1-1/9))\) is below one unit.
The coefficients and tail bounds before interval evaluation use exact fractions.

<a id="integrals"></a>
## The two integral bounds

For \(t=j\pi/8\), \(1\le j\le7\), half-angle square roots give the following upper bounds in increasing order of \(j\).
\[
 \begin{array}{c|rrrrrrr}
 j&1&2&3&4&5&6&7\\ \hline
 \ell&2.22&1.89&1.71&1.59&1.52&1.47&1.44\\
 2s&0.391&0.766&1.112&1.415&1.663&1.848&1.962
 \end{array}
\]
The bound at the last right endpoint is \(2s=2\).
Use the decreasing \(\ell\) and increasing \(2s\) on this half-circle.
For \(0<t\le\pi/8\), \(p=\sin^2(t/4)\ge(t/(2\pi))^2\) by concavity of sine, and \(p<1/100\).
Hence \(U\le 100/99\) and
\[
 \frac1\pi\int_0^{\pi/8}\ell^2\,dt\le
 \left(\frac{100}{99}\right)^4\frac{9.72^2+4\cdot9.72+8}{128}.
\]
Indeed \(g_0+8\log2<9.72\) and the remaining term in the upper bound for \(g_0-\log p\) is \(2\log(\pi/(8t))\).
The integral follows by integrating the first two powers of the logarithm on \((0,1)\).
For \((2s\ell)^2\) multiply the first contribution by \(0.391^2\).
On the other seven intervals take the left bounds for \(\ell\) and right bounds for \(2s\).
The resulting probability means of \(\ell^2\) and \((2s\ell)^2\) are less than \(3.712\) and \(5.759\).

<a id="disks"></a>
## Successive coefficient disks

For the [centered inverse](../../../claims/Yin_C_G0345_v913.md#series) the program checks the expansion by the quotient of two solutions of \(y''+P y=0\) with initial data \((0,1),(1,0)\), using
\[
 P=\left(\frac{2(1-2ru+u^2)}
             {1-6u^2+8ru^3+(1-4r^2)u^4}\right)^2 .
\]
Take coefficients through degree seven by series division and
\(y_{j+2}=-\sum_{i=0}^jP_i y_{j-i}/((j+1)(j+2))\).
Compose the quotient with the theta coordinate and separately with \(q-2q^3\) at the alternate cubic.
The check at \(r=0,1,\ldots,7\) is polynomial interpolation over the rationals.
For the potential, solutions and quotient, each coefficient of order \(j\) has degree at most \(j\) in \(r\), by the input bounds, multiplication, inversion with constant term one and the displayed recurrence.
Both actual inner series have zero constant and degree at most \(j-1\) in \(r\) at positive order \(j\).
This follows for the theta coordinate by dividing \(q-q^3-2rq^6\) by \(1-2rq^3-q^6\), and directly for \(q-2q^3\).
At order \(j\) the \(i\)-th power of either inner series contributes degree at most \(j-i\), allowing degree \(i\) for the corresponding outer coefficient.
This is the [interpolation qualification of R1529](../../../audits/reviews/Yin_R_G1529_v1.md#finding).
Only the interpolation uses values of \(r\) outside the arc.

Use the [Schur parameters and radii](../../../claims/Yin_C_G0345_v913.md#comparison) computed from \(S=S_0/(1-aS_0)\), \(S_0\) as in the Claim.
Start with the seven coefficients of \(S/(\ell q)\) and radius \(\ell\).
From the current real coefficient list \(f\), save \(f_0\) and the current radius.
Multiply the radius by \(d=1-f_0^2\), checking \(d>0\), and use
\[
 g_{j-1}=\frac{f_j+f_0\sum_{l=1}^{j-1} f_l g_{j-1-l}}{d}
       \qquad(1\le j<\operatorname{length}(f)).
\]
This is division of the transformed power series by \(q\).
The program takes the interval hull of the endpoint values of \(\ell\) and \(U'/U\) using their proved monotonicity.
All remaining operations enclose the entire parameter interval.

For \(p\le1/1024\), \(2\mathcal L\le 2\sqrt p(4.16-\log p)/(1-p)^2<0.8\) by the increasing right side and the endpoint calculation.
For the remaining range the 1022 closed cells have endpoints \(j/2048\) for \(2\le j\le1024\).
The bounds for \(2s b_j(1+|\sigma_{j-1}|)\) at \(2\le j\le7\), followed by \(4s b_8\), are
\[
            1.79,\quad2.13,\quad1.18,\quad1.37,\quad1.20,\quad1.61,\quad1.82 .
\]
At order three the bounds are \(1.45\) on the portion \(t\le\pi/4\) and \(1.92\) on \(t\le\pi/2\).
The cell selections include every left endpoint at most \(0.039\) and \(0.147\), respectively, which cover the two required endpoint values of \(p\).
The three upper bounds give squared mean at most \((1.45^2+1.92^2+2\cdot2.13^2)/4<4\).

<a id="special"></a>
## Special angles

At \(p=(2-\sqrt3)/4\), \(t=\pi/3\), the program encloses
\[
 1.74951<\mathcal L<1.74953,\qquad
 3.7808<3(r-a)/(2s)<3.7810,\qquad
              0<\mathcal L-3/\mathcal L<0.035 .
\]
At \(p=1/4\), \(t=2\pi/3\), it gives
\[
 1.4931026<\ell<1.4931054,\qquad -0.195034<a<-0.195031.
\]
Use the four coefficients \(1,a,a^2-2/3,a^3-4a/3-4r/3\) divided by \(\ell\).
After three Schur steps write \(b\) for the remaining radius and \(d_*\) for the remaining coefficient.
The alternate fourth coefficient must lie in the disk with center \(-b d_*\in(0.32835,0.32840)\) and radius \(b\in(0.31749,0.31751)\).
The nonzero radius multiplies the coefficient with its sign fixed by the forward Schur recursion.

<a id="late"></a>
## A rational witness for the late matrix

Use [the bidisk lift](../../../claims/Yin_C_G0345_v914.md#lift) with derivative \(R\) of the universal covering at zero.
The odd series in [the covering calculation](../../../claims/Yin_C_G0345_v905.md#cover) at \(q=1/4\) gives \(2.1884<R<2.1885\).
For this comparison take odd powers through 17, sum \(\zeta(j)\) through 100 and use the integral bound \(100^{1-j}/(j-1)\) for its tail.
The remaining odd powers cost at most \(2^{-19}(4/3)\).
For \(\log 2\) and the logarithms of the two proposed endpoints take the odd series in \(z=(y-1)/(y+1)\) through power 27 with remainder at most \(2z^{29}/(29(1-z^2))\).

All bivariate arithmetic is in \(\mathbb Q[X,T]/(X^{22},T^{22})\).
Use the theta product for \(H_0\) in [the stationary argument](../../../claims/Yin_C_G0345_v913.md#theta) and the geometric series for each reciprocal factor.
Multiplication by its denominator row must recover the numerator row, checked separately from the bilateral sums with pairs \((j^2,2j^2-j)\), \((j(j-1),2j^2-j)\) and coefficients \((-1)^j\).
Terms of \(T\)-degree above 21 cannot contribute, and the denominator has constant one.
For \(H_\pm\) use the ratio of successive coefficients
\[
       \frac{(2j+1)(4j+2\pm1)}{2(j+1)(4j+4\pm1)}
\]
starting at degree zero with one.
The program checks each coefficient by the equivalent product with \(\binom{2j}{j}/4^j\).
Divide \(H_+\) by \(H_-\) and substitute \(XH_0^4\).
The result after multiplication by \(H_0\) is the series
\[
                J=H_0 H_+(XH_0^4)/H_-(XH_0^4).
\]
The identity after clearing the denominator is also checked after substitution.

Use \(M\) for truncated convolution by \(J/R\) on this square of 484 coefficients.
Form an integer matrix \(M_*\) by replacing \(R\) by \(2.18845\), multiplying the coefficients by \(10^6\) and rounding by \(\operatorname{rnd}(y)=\lfloor y+1/2\rfloor\).
Start with \(P=10^4 e_{00}\).
Repeat the following simultaneous update 80 times, with the indicated reset each time.
\[
      P\gets\operatorname{rnd}(10^{-12} M_*^t M_* P),
                     \qquad P_{00}\gets10^4 .
\]
For a real convolution matrix the transpose is implemented by reversing both axes of the input and output on the full square around the same convolution.
Indeed its entry at row \(i\), column \(j\) is the original coefficient at difference \(j-i\), with a negative component giving zero.
The iteration is only a deterministic way of constructing the witness.
For \(p=P/10^4\) the program evaluates the following exact rational upper bound directly from the unrounded \(J\).
\[
 \|p\|^2-\|Mp\|^2
  \le \frac{\|P\|^2-\|JP\|^2/(2.1885)^2}{10^8}<0.223 .
\]
Here \(JP\) denotes the truncated product.
The inequality uses \(R<2.1885\).
No assumption about convergence of the iteration, or perturbation bound for rounded entries, is required.

<a id="results"></a>
## Results and limits

Both native checks completed.
The stationary program verified the formal identities, integral and angular comparisons, the two special angles and positive divisors throughout the full mesh.
The largest directed upper endpoints, in the order of the seven bounds above, were
\[
 \begin{gathered}
 1.78889355307216,\quad2.12366027291239,\quad1.16989887149212,\quad
 1.36515307207560,\\
 1.19144565407028,\quad1.59872959851867,\quad1.81194627384481 .
 \end{gathered}
\]
The restricted cubic endpoints were \(1.40357424061295\) and \(1.90646038190213\).
The late program reconstructed
\[
 \|P\|^2=273284461,\quad
 \|M_*P\|^2=251049408032082551198 .
\]
The floor of \(10^9\) times the rational upper bound for the unrounded defect was \(222461810\).
In particular twice the defect is below \(0.446<0.456<1/R\).

These computations certify the stated finite estimates.
The passage to a stationary law, the implication for all later coefficients, the analyticity of the lift and the late comparison of polynomial inputs are mathematical arguments at their respective Claim anchors.
No independent review or unrestricted Mahler measure conclusion is supplied by the computations.
