---
author: Yin
---

# Polynomial changes of a type IV interlacing equation

On 29 December 2026 UTC in draft D163 I investigated the [supply question](../strategies/Yin_S_G0054.md#scales) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Can two different combinations of the same interlacing inputs have small measure when their polynomial coefficients have small measure?

<a id="statement"></a>
## Reduction to one exceptional coefficient

Consider [McKee and Smyth type IV](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) witnesses with Salem outputs \(\tau\to1\).
Write
\[
             L=(z+1)Q/(z-1),\qquad F=2P-L,\qquad
             E=P-F,\qquad r=r_P.
\]
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\), natural logarithms and probability arclength \(\nu\).
Take any identities
\[
       a z^u P U-b z^v L V=c z^w W,\qquad
       a,b,c\in\mathbb Q^\times,\qquad
       u,v,w\in\mathbb Z_{\ge0},\quad\min(u,v,w)=0,                 \tag{1}
\]
where \(U,V,W\) are integer polynomials with constant term one and \(m(U)+m(V)+m(W)\to0\).
These normalizations are automatic after removing a common monomial, separating the initial powers of \(z\), and absorbing the signs in the rational coefficients.
Indeed a nonzero first integer coefficient has modulus one once the measure is below \(\log 2\).
There is no bound on the degrees or the rational weights.

For all sufficiently late indices one of the following holds, up to multiplying the three scalars by a common nonzero rational.

1. We have \(u=v=w=0\), \(a=2,\ b=c=1\), \(U=V\) and \(W=FV\).
2. We have \(u=v=0,\ w=1\), \(a=b=1\), \(U\ne V\) and
\[
           c=-[z]E+[z](U/V)=r+O(1).                                \tag{2}
\]
The coefficient \([z](U/V)\) is a bounded integer.
For the same witness two instances of this second alternative with the same \(c\) must eventually have the same quotient \(U/V\).

Thus any new combination must divide out a growing integer content at the output.
The argument below gives a restriction on such a division.
It does not assume that the single remaining alternative exists.

<a id="data"></a>
## The annulus between the two interior scales

The [complete factorizations](Yin_C_G0914_v4.md#core-moments), [escape of the two radii](Yin_C_G0147_v200.md#radii) and [disk estimates](Yin_C_G0914_v8.md#outer) give
\[
 \begin{gathered}
     m(F)=\log\tau,\qquad r\to\infty,\qquad r_Q=2r+O(1),\\
     [z]E=-r+O(1),\qquad 2P/L\longrightarrow1
                  \quad\text{locally uniformly on }0<|z|<1.          \tag{3}
 \end{gathered}
\]
In fact their complete cleared polynomial is \((z-1)F\), and \(P/F=(1-z)I_r O_P/I_\tau\) in the disk notation of C914 v8.
The normalized factors after removing \(1-rz\) and their inverses are uniformly bounded on each fixed compact subdisk eventually and have constant one.
This gives the first coefficient estimate and \(F/P\to0\) on compact subannuli.
The [centered logarithm bound](Yin_C_G0914_v7.md#input-tail) also gives
\[
                  \|\log|P/F|-\log r\|_1\ll1.                       \tag{4}
\]
Here \(P,L\) have just one simple zero each in the open disk, at \(1/r,1/r_Q\), respectively.
The zero of \(F\) there is \(1/\tau\).

Consider the functions
\[
     f=\frac{a z^u P U}{b z^v L V},\qquad
     f-1=\frac{c z^w W}{b z^v L V}.
\]
On each compact subannulus of the punctured disk \(f\) eventually omits \(0,1,\infty\), by (3) and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for the other three factors.
Their winding numbers about zero on any fixed concentric circle of radius strictly between zero and one are respectively
\[
                          u-v,\qquad w-v-1 .                          \tag{5}
\]
The count follows by adding the windings of their linear factors.
By [Montel and Hurwitz at the scope of R1505](../audits/reviews/Yin_R_G1505_v1.md#finding) pass to a subsequence converging locally uniformly in the spherical metric on the punctured disk.
The limit is constant or omits all three values.
All subsequent exclusions apply to every such subsequence.

First suppose \(w=0\).
If \(v>0\), invert \(f\), interchanging the sides and the roles of \(P,L\) in the next argument.
Indeed at most one of \(u,v,w\) is positive.
Thus in this argument the first winding is nonnegative and the second is \(-1\), also for the inverted function since its difference from one is \(-(f-1)/f\).
A limit of zero or infinity is impossible, since in the first case the second winding would vanish and in the second the two windings would agree.
If the limit is nonconstant, it extends holomorphically to zero.
To see this, divide the functions by their input quotient \(P/L\) or \(L/P\).
The resulting functions are holomorphic inside each fixed circle eventually and converge uniformly on that circle by (3).
The maximum principle extends this convergence to the disk, and the factor removed tends to a nonzero constant on the punctured disk.
The second winding of a holomorphic limit omitting one on the punctured disk must be nonnegative, a contradiction.
Hence \(f\to1\).
Its first winding forces \(u=v=0\).
Taking the constant term of \(fL/P\) by the same uniform convergence now gives
\[
               a/b\to2,\quad c=a-b,\quad U/V\to1                   \tag{6}
\]
locally uniformly in the disk.
The Taylor coefficients of \(U/V\) are integers, so for \(U\ne V\) the order \(j=\operatorname{ord}_0(U-V)\) tends to infinity.

If \(w>0\), then \(u=v=0\) and \(a=b\), which we normalize to one.
The convergence of the mean of \(\log|f|\) on any fixed concentric circle to \(-\log2\) follows from (3) and Jensen for \(U,V\).
This excludes constant limits zero, one and infinity.
As above every limit extends holomorphically to zero with value \(1/2\).
Its second winding is zero, so \(w=1\).
The quotient \(U/V\) is locally uniformly bounded near zero by the same argument.
Its first coefficient is therefore bounded, uniformly by the subsequence criterion.
Taking the coefficient of degree one in (1) gives (2).

<a id="area"></a>
## A two-row estimate excluding the deep zeros

For \(s\ge0\), set \(m_s(X)=m(X(e^{-s}z))\) and
\[
             h_s(X,Y)=\int\log\max(|X(e^{-s}z)|,|Y(e^{-s}z)|)\,d\nu.
\]
Suppose two polynomial rows \(A_1+A_2=A_3,\ B_1+B_2=B_3\) have nonzero entries and nonzero determinant \(D=A_1B_2-A_2B_1\).
For \(l<m\) suppose we can present the three cross ratios \(A_l B_m/(A_m B_l)\) as \(X_{lm}/Y_{lm}\) with numerator and denominator polynomials of constant term one.
Let \(J\ge1\) and let \(M\ge1\).
Use the following hypotheses.

* Each \(X_{lm}-Y_{lm}\) vanishes to order at least \(J/2\).
The sum of the six measures of the \(X,Y\) is at most \(M\).
* Outside the disk \(|z|\le e^{-2h}\), the total Jensen weight of all row zeros in \(0<|z|<1\) is at most \(M\).
Here \(h\) is a sufficiently large fixed absolute integer.
* For \(0<s\le1/J\), let \(Z(s)\) be the sum of \((\log(1/|\alpha|)-s)_+\) over the distinct nonzero zeros of \(D\) in \(e^{-2h}<|z|<1\).
For each pair,
\[
                 Z(s)\le h_s(X_{lm},Y_{lm})+O(M).                   \tag{7}
\]
The constant in this hypothesis is absolute.

Then
\[
       \mathcal H(s):=\sum_{l<m}h_s(X_{lm},Y_{lm})
              \ll M+\log(1/(Js))\qquad(0<s\le1/J).                 \tag{8}
\]
The order condition concerns the actual differences after common factors have been removed from the cross products.

We adapt the [two-row argument of C917 v20](Yin_C_G0917_v20.md#radial), using its [Ahlfors input](Yin_C_G0917_v20.md#ahlfors) and [local estimate (9)](Yin_C_G0917_v20.md#local).
Substitute \(z^h\) everywhere, changing \(J,s\) to \(hJ,s/h\) and preserving all the measures.
Use the substituted notation temporarily.
The omitted central disk now has logarithmic depth at least two.
In (7) the weights are preserved since each nonzero root has \(h\) preimages, each of weight divided by \(h\).

The initial cost at depth \(1/4\) can be bounded by
\[
                   \mathcal H(1/4)\le C M+C e^{-h/4}\mathcal H(s)    \tag{9}
\]
with absolute \(C\).
Indeed \(\|\log|X/Y|\|_1\) on the circle at depth \(s\) is at most \(2h_s(X,Y)\) by Jensen.
Apply Poisson extension to the individual logarithms from this circle.
The extensions majorize the actual logarithms by [the linear factor argument](Yin_C_G0147_v199.md#separation).
The mean of each nonnegative loss at depth \(1/4\) is at most its boundary measure by Jensen.
The constant Fourier coefficient of the difference of the extensions has modulus at most \(m(X)+m(Y)\).
All nonconstant frequencies are multiples of \(h\), so their Poisson extension has supremum at most
\[
                    4h_s(X,Y)\sum_{j\ge1}e^{-hj(1/4-s)} .
\]
Since \(hs\le1\), summing and using the log-maximum identity proves (9).

In the [centered area identity (13)](Yin_C_G0917_v20.md#center) for each cross ratio, the contribution of points of depth \(t\ge1/2\) is at most twice its log Euclidean height at \(1/4\), since \(t\le2(t-1/4)\) there.
The common zeros of the cross pair at other depths cost at most \(M\) in total.
Apply the [disk averaging bounds (15)–(16)](Yin_C_G0917_v20.md#averaging) to the remaining area.
The \(64\)-fold enlargements of disks with centers at depths \(3s/4<t<1\) stay at depths less than two for the chosen small disk parameter \(\eta<1/512\).
Thus the local sum of areas costs at most twice the distinct determinant count with enlargement \(1+\eta\), plus \(C_\eta\) times one and the row zero count with enlargement \(64\).
This estimate is unchanged by cancellation in the cross ratios.
By (15) the determinant term integrates to at most \(2(1+O(\eta))Z(s/2)\) after the area comparison and the row zeros cost \(O_\eta(M)\).

For the remaining constant term use the [deep disk estimate](Yin_C_G0917_v20.md#deep) for the three chosen cross pairs.
Explicitly, centers up to depth \(16/J\) cost \(O_\eta(1+\log(1/(Js)))\).
For deeper disks remove those with an \(X_{lm}\)-zero in the fourfold enlargement, at a cost \(O_\eta(M)\) by (15) on these zeros.
The common analytic denominator at depth \(s\) normalizes each pair to bounded functions \(x,y\) with \(|x-y|\le2e^{-J(t'-s)/2}\) at depth \(t'>s\).
The means of \(-\log|x|\) at depth \(t\) are bounded by the pair heights at \(s\).
The fraction of centers where any such loss exceeds \(Jt/16\) is at most \(\min(1,16\mathcal H(s)/(Jt))\), costing \(O_\eta(1+\log(2+\mathcal H(s)))\) on integration against \(dt/t\).
On the remaining disks the Harnack and Cauchy estimates there give area \(O_\eta(e^{-Jt/2})\) for each cross ratio, with bounded integral.
Combining these estimates and (9) yields
\[
 \mathcal H(s)\le 2(1+O(\eta))Z(s/2)+C'e^{-h/4}\mathcal H(s)
       +C_\eta\left(M+\log(1/(Js))+\log(2+\mathcal H(s))\right).
\]
Average (7) over the three pairs, choose \(\eta\) small and \(h\) large, then absorb the logarithm.
This gives the [contraction after (18)](Yin_C_G0917_v20.md#orders) with a fixed factor strictly below one multiplying \(\mathcal H(s/2)\).
Iteration proves (8) since for each fixed input the heights are bounded by their finite boundary values.
Undoing the substitution restores the stated variables.

<a id="unshifted"></a>
## No new combination with a nonzero constant term

In the case \(w=0\), use (6) and put
\[
      \delta=(a-2b)/c,\qquad T=(aP-bL)/c=F+\delta E,\qquad
             M_0=1+\log^+(|\delta|r).
\]
Set \(\log^+0=0\).
Here \(\delta\to0\).
By (4),
\[
 m(T)\le h_0(F,T)=m(F)+\int\log^+|T/F|\,d\nu\ll M_0,               \tag{10}
\]
using \(|T/F|\le1+|\delta|+|\delta||P/F|\).

Suppose \(U\ne V\) along a subsequence and set \(J=j\) from (6).
Use the two rows
\[
              (aPU,-bLV,cW),\qquad (aP,-bL,cT).
\]
The three cross pairs after cancellation are \((U,V),(UT,W),(VT,W)\).
The last two differences are \((b/c)L(V-U)\) and \((a/c)P(V-U)\).
All three differences have order \(j\) and first coefficients bounded away from zero since \([z^j](U-V)\) is a nonzero integer.
Off the deep disk the zeros of the determinant \(-abPL(U-V)\) are zeros of \(U-V\) by (3).
Thus (7) follows for each pair by Jensen applied to its difference, since \(js\le1\) and the difference contains every relevant determinant zero.
By (3) and (10) the measure and zero costs in (8) are \(O(M_0)\), with \(T(0)=1\) even though \(T\) need not be integral.
It follows that
\[
        h_{1/j}(U,V)+h_{1/j}(UT,W)+h_{1/j}(VT,W)\ll M_0.           \tag{11}
\]

The identity
\[
         \frac W{FV}=1+\delta\frac E F
                     +\frac a c\frac P F\left(\frac U V-1\right)
\]
gives first coefficient \(\delta[z]E\) since \(j\ge2\) eventually.
Also
\[
 h_{1/j}(FV,W)\le h_{1/j}(VT,W)+h_{1/j}(F,T)
\]
by multiplying the two pointwise maxima and subtracting the nonnegative mean \(m_{1/j}(T)\).
The second term is bounded by (10) by radial monotonicity.
The [coefficient estimate of C917 v5](Yin_C_G0917_v5.md#coefficient) at radius \(e^{-1/j}\) therefore gives
\[
                       |\delta|r\ll M_0.
\]
Indeed \(m(FV)+m(W)\to0\), and the estimate with \(h\) uses equal constant terms without using equal degrees, as also follows by padding the shorter product with factors \(1-0z\).
The estimate is immediate when \(\delta=0\).
Consequently \(M_0=O(1)\).

For a pair \((X,Y)\) in (11), the coefficients at \(j,j+1\) of \(X/Y-1\) and of its inverse quotient minus one are now absolutely bounded.
Here is a direct check extending the first-coefficient calculation.
Rescale both polynomials at \(e^{-1/j}\) and write \(D\) for the product of their two interior reflection ratios as in [C917 v5, (2)](Yin_C_G0917_v5.md#coefficient).
There \(D(0)=1\) and \(\sup_{|z|\le1}|D|\le\exp(m(X)+m(Y))=O(1)\).
The Cauchy–Schwarz and Fejér bounds on the right of that identity, at either \(n=j\) or \(j+1\), give
\[
        |[z^n]D\, z(\log(X/Y))'|\ll n
\]
for the rescaled polynomials.
Those right-side bounds use only the two measures and the pair height, without assuming agreement through \(n-1\).
The logarithm has order at least \(j\).
Removing \(D\) costs at most its bounded linear coefficient times the estimate at \(j\) for the second index.
Since \(2j>j+1\), exponentiation preserves both coefficients, and undoing the scaling costs at most \(e^2\).

Finally use
\[
          \frac W{TV}-1=\frac a c\frac P T\left(\frac U V-1\right),
                  \qquad [z](P/T)=(1-\delta)[z]E .
\]
The coefficient of degree \(j\) in \(U/V-1\) has modulus at least one.
The coefficient of degree \(j+1\) on the right therefore has modulus tending to infinity by (3), contradicting the bounds just proved.
This excludes \(U\ne V\).

When \(U=V\), the equality \(W=TU\) forces \(T\) integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), since \(U\) has constant one.
It has measure tending to zero.
The [rational line obstruction](Yin_C_G0968_v1.md#interlacing) forces \(T=F\), giving the first alternative.
For \(w=1\) equality \(U=V\) would likewise force \(-E/(cz)\) integral of vanishing measure, excluded by the same obstruction after multiplying it by \(z\).

<a id="uniqueness"></a>
## Comparing two shifted outputs

Consider two rows \((PU_i,-LV_i,czW_i)\), \(i=1,2\), for the same witness and the same \(c\) in (2).
Put \(\Delta=U_1 V_2-U_2 V_1\).
If it is nonzero, its order \(j\) is at least two by (2).
Use the three cross pairs \((U_1V_2,U_2V_1)\), \((U_1W_2,U_2W_1)\), \((V_1W_2,V_2W_1)\).
The respective differences are \(\Delta,-L\Delta/(cz),-P\Delta/(cz)\).
They have orders at least \(j/2\), with nonzero integer initial coefficients.
The only determinant zeros to count are from \(\Delta\), so Jensen gives (7) with \(J=j,\ M=O(1)\) as before.
By (8) and the first coefficient bound, \(|[z^j]\Delta|\ll1\).
But \([z^j]\Delta/c\) is a nonzero integer from either other difference, whereas \(|c|\to\infty\).
This contradiction gives the uniqueness assertion.

<a id="exception"></a>
## The remaining quotient would have unbounded height

For every sequence satisfying the second alternative,
\[
                 h_0(U,V)\to\infty,\qquad h_0(FV,W)\to\infty.      \tag{12}
\]
Indeed the two heights are within \(O(1)\) of one another.
For \(H=U/V,\ K=W/(FV)\) we have
\[
             cz K=1+\frac P F(H-2),\qquad
             H=2+\frac{rF}{P}\left(\frac c r z K-\frac1r\right).
\]
Thus (2) and (4) bound the difference of the integrals of \(\log^+|H|\) and \(\log^+|K|\).
The extra denominator measures tend to zero in both heights.

Suppose both heights are bounded on a subsequence.
The [bounded logarithmic quotient theorem](Yin_C_G0147_v198.md#gap) gives \(FV/W\) as a product of boundedly many signed binomial factors \(1-z^n\) and their inverses, since both constants equal one and the two measures tend to zero.
Thus \(G=\log|FV/W|\) has bounded \(L^2\) norm by circle invariance and square integrability of \(\log|1-z|\).
Now
\[
      P(2V-U)=FV-czW,\qquad
      m(2V-U)\le m(W)+\log(|c|/r)
             +\int\log(1+e^G/|c|)\,d\nu .
\]
The integral tends to zero.
On \(G\le\tfrac12\log|c|\) the integrand is at most \(|c|^{-1/2}\).
On the complementary set use \(G+\log2\) and the bounded second moment.
Hence \(m(2V-U)\to0\) by nonnegativity.
Since \(h_0(2V-U,V)\le h_0(U,V)+\log3\), the same quotient theorem shows that \((2V-U)/V\) is a product of binomials and their inverses.
Both this quotient and \(W/(FV)\) are finite and nonzero at the Salem root \(\tau\).
But
\[
              P\frac{2V-U}{V}=F\left(1-cz\frac{W}{FV}\right)
\]
is impossible there, since \(P(\tau)\ne0\) by the [strict ordering](Yin_C_G0904_v189.md#statement).
This proves (12).

<a id="comparison"></a>
## Comparison with arbitrary integer polynomials of bounded pair height

Fix \(B\ge1\).
In the second alternative take any \(X,Y\in\mathbb Z[z]\) of constant term one and \(h_0(X,Y)\le B\).
Uniformly over such choices, the integer
\[
                 j=\operatorname{ord}_0(UY-VX)
\]
is eventually finite and at least one.
Indeed equality of quotients would bound \(h_0(U,V)\) by \(B+m(V)\), contrary to (12).
Then
\[
             h_s(U,V)\ll_B 1+\log(1/(js))
                            \qquad(0<s\le1/j).                       \tag{13}
\]

To prove this, put \(\Delta=UY-VX\),
\[
         d=-[z]E+[z](X/Y),\qquad T=\frac{PX-LY}{dz}.
\]
By the first coefficient estimate or its trivial zero case, \(d=r+O_B(1)\), and \(T(0)=1\).
In particular \(m(T)\ll_B1\).
Indeed \(PX-LY=P(X-2Y)+FY\), so use \(\max(|X|,|Y|)\) in both terms and (4) to bound the remaining integral of \(\log((3|P|+|F|)/|d|)\).
Apply (8) to
\[
                   (PU,-LV,czW),\qquad (PX,-LY,dzT).
\]
The pairs are \((UY,VX),(UT,WX),(VT,WY)\) up to factors constant in the variable in the last two ratios.
In those two ratios remove the factor \(d/c\), which is one when \(j\ge2\) and tends uniformly to one when \(j=1\).
For this last case (8) still holds with this normalization.
In fact the spherical area of a function multiplied by \(\lambda\ne0\) changes pointwise by a factor at most \(\max(|\lambda|^2,|\lambda|^{-2})\), directly from the spherical area formula.
The local area estimate used in (8) therefore changes by a factor \(1+o(1)\), allowed by the strict contraction there.
The normalized differences vanish at zero, enough for the order requirement when \(j=1\).

The identities
\[
             UT-(c/d)WX=-L\Delta/(dz),\qquad
             VT-(c/d)WY=-P\Delta/(dz)
\]
give order \(j-1\ge j/2\) when \(j\ge2\).
They also give (7) for every \(j\).
Indeed the determinant off the deep disk has zeros only from \(\Delta\).
We have \(m_s(\Delta)\ge Z(s)-js\) by its nonzero integral first coefficient.
At every radius in question \(m_s(P)=\log r-s\) and \(m_s(L)=\log r_Q-s\) eventually by (3).
Thus the means of the right sides are at least \(Z(s)-O_B(1)\), including the contributions of the two deep zeros which compensate the divisor \(d\).
The left sides have means bounded by the corresponding pair heights plus \(O(1)\).
The first pair uses the direct inequality for \(\Delta\).
This verifies all hypotheses of (8) with \(J=j\) and \(M=O_B(1)\).
Finally \(h_s(U,V)\le h_s(UY,VX)+h_s(X,Y)\) by multiplying maxima and subtracting the nonnegative \(m_s(XY)\).
This proves (13).

<a id="analytic"></a>
## Comparing with a holomorphic limit

The second alternative gives subsequential limits \(X\) of \(U/V\) holomorphic in the open disk with \(X(0)=1\) and integral Taylor coefficients.
Both \(X\) and \(2-X\) are zero-free there by the [annulus argument](#data).
The following implication allows any such model \(X\), even varying with the index.
Suppose
\[
           2\le j=\operatorname{ord}_0(U-VX)<\infty,\qquad
           T=\frac{PX-L}{cz},\qquad m_{1/j}(T)\le B.               \tag{14}
\]
Here and below the notation for circular means at positive depth also applies to holomorphic functions in the disk.
Then
\[
                 h_{2/j}(U,V)+h_{2/j}(X,1)\ll_B1.                  \tag{15}
\]

Indeed \(T(0)=1\) by (2).
Put \(\Delta=U-VX\) and dilate both rows
\[
                    (PU,-LV,czW),\qquad (PX,-L,czT)
\]
by substituting \(e^{-1/j}z\).
The estimate (8) applies unchanged to functions holomorphic on a neighborhood of the closed disk.
In the Poisson estimate one can factor out the finitely many zeros and use the harmonic logarithm of the modulus of the zero-free remainder.
The centered identity, local area estimates and bounded analytic normalization in its proof apply to holomorphic pairs, and all boundary heights used to terminate the iteration remain finite.

Use the pairs \((U,VX),(UT,WX),(VT,W)\) after dilation.
Their differences before dilation are \(\Delta,-L\Delta/(cz),-P\Delta/(cz)\), giving orders at least \(j/2\).
Jensen and (14) bound their six measures and the row zero cost off the deep disk by \(O_B(1)\), since \(X\) is zero-free and the zeros of \(P,L\) inside the disk remain deep after this dilation.
The first coefficient of the dilated \(\Delta\) has modulus at least \(e^{-1}\).
As in the [polynomial comparison](#comparison), (7) follows by Jensen from the three differences at depths \(1/j+s\) before dilation.
Indeed the means of \(\log|L/(cz)|\) and \(\log|P/(cz)|\) are bounded there for \(0<s\le1/j\).
Thus the three pair heights at depth \(2/j\) are \(O_B(1)\) by (8).

To recover the separate heights, work at this last depth and put
\[
 \mathcal A=(U,V,W/F),\qquad\mathcal B=(X,1,T/F),\qquad
 \rho=P/(rF),\qquad \ell=L/(rF),\qquad \kappa=cz/r.
\]
Both vectors \(D=\mathcal A,\mathcal B\) satisfy \(\rho D_1-\ell D_2=\kappa D_3\).
Let \(K\) be the ratio of the largest to the smallest modulus among the three coefficients.
We have \(\int\log K\,d\nu=O(1)\).
In fact (4) also holds for \(L\) in place of \(P\) by the same centered logarithm bound and (3).
At any depth \(0<t\le1\) Poisson extension preserves these bounds up to an additive constant.
The nonnegative losses for \(P,L\) have mean \(t\), and the loss for \(F\) has mean at most \(m(F)\).
The remaining coefficient is controlled by (2).

For \(l<m\) set \(N_{lm}=\max(|\mathcal A_l\mathcal B_m|,|\mathcal A_m\mathcal B_l|)\).
At almost every point
\[
       \prod_{l<m}N_{lm}\ \ge\
       \frac{\max_l|\mathcal A_l|\max_m|\mathcal B_m|\,|\Delta|^2}{8K^3}.
\]
Indeed choose a largest coordinate of \(\mathcal A\).
Some different index in \(\mathcal B\) attains at least \(1/(2K)\) times its largest modulus by the linear relation.
The other two maxima each dominate half the modulus of the corresponding minor, hence at least \(|\Delta|/(2K)\).
Each integrated \(\log N_{lm}\) is bounded above by the corresponding pair height, since the divisor \(F\) in the last coordinate has nonnegative mean logarithm.
Jensen gives \(m_{2/j}(\Delta)\ge-2\).
Integrating the product inequality now proves (15).

The unproved input for this application is the last bound in (14).
More precisely,
\[
      m_{1/j}(T)=\log(r/|c|)+
       \int_{|z|=e^{-1/j}}\log\left|1+\frac{F}{P(X-2)}\right|\,d\nu ,
\]
where the measure is probability arclength on the indicated circle.
This follows from \(PX-L=P(X-2)+F\) and \(m_{1/j}(X-2)=0\).
For instance it suffices to bound the circular mean of \(\log^+(1/(r|2-X|))\) there, using the same inward estimate for \(\rho\).
Local uniform convergence of \(F/P\) on compact subannuli alone gives no such estimate as the comparison circle approaches the unit circle.

## Assessment history

### Decision shift

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:18 |
| status | proved |
| reason | I accept the classification, uniqueness and height estimates. The central disk and the determinant comparison give the contraction after the deep zeros are excluded. The bounded first difference then excludes the unshifted changes. The last comparison still requires the bound in (14) and the existence of a shifted example is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Alternatives](#statement) | All sequences, signs, powers, normalization, unbounded degrees and weights, the same-witness quantifier, (12), (13) and the implication (14) to (15). |
| argument | [Annulus](#data) | Equations (3)–(6), both windings, omitted values, extension across zero and coefficient (2). |
| argument | [Two rows](#area) | Hypotheses (7), fixed substitution, central estimate (9), weighted counts and contraction yielding (8). |
| argument | [Unshifted case](#unshifted) | Estimates (10)–(11), both coefficient indices, equal polynomials and the scalar obstruction in each branch. |
| argument | [Shifted uniqueness](#uniqueness) | Both rows at the same normalized scalar, integer discrepancy and the case of order two. |
| argument | [Divergent heights](#exception) | Comparison in both directions, both signed products, the second moment and evaluation proving (12). |
| argument | [Polynomial comparison](#comparison) | Uniformity at fixed pair height, scalar change at order one, all three Jensen estimates and (13). |
| argument | [Holomorphic models](#analytic) | Limits, varying models, dilation, minors, inward logarithms, (14)–(15) and the remaining hypothesis. |
| dependency | [Witnesses](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Monic type IV conditions, simple input pairs and the Salem equation. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and probability arclength, including endpoint and monomial factors. |
| dependency | [Complete factors](Yin_C_G0914_v4.md#core-moments) | Exterior simplicity, full input and output factors, and removal of the extra endpoint factor. |
| dependency | [Radii](Yin_C_G0147_v200.md#radii) | Divergence of both exterior input roots on every such sequence and the additive comparison. |
| dependency | [Disk factors](Yin_C_G0914_v8.md#outer) | Signs, normalized interior factors and uniform bounds on compact subdisks. |
| dependency | [Centered logarithms](Yin_C_G0914_v7.md#input-tail) | The full-polynomial square norm bound before the crossing tests, for either input. |
| dependency | [Jensen formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Initial powers, multiplicities and circle zeros for holomorphic functions past a closed disk. |
| dependency | [Normal families](../audits/reviews/Yin_R_G1505_v1.md#finding) | Recorded three-value Montel and local Hurwitz statements only. |
| dependency | [Radial argument](Yin_C_G0917_v20.md#radial) | Pair heights, orders and separation of the determinant coefficient from the other constants. |
| dependency | [Spherical area](Yin_C_G0917_v20.md#ahlfors) | Normalized Laplacian, common atoms, disk hypotheses and distinct preimages in (6)–(7). |
| dependency | [Local choice](Yin_C_G0917_v20.md#local) | One area controlled by row zeros and the sum inequality (9) after cancellation. |
| dependency | [Poisson majorant](Yin_C_G0147_v199.md#separation) | Individual and joint logarithms, reflection and integrable boundary zeros. |
| dependency | [Central contribution](Yin_C_G0917_v20.md#center) | Identity (13) and both counting conventions under substitution. |
| dependency | [Disk kernels](Yin_C_G0917_v20.md#averaging) | Bounds (15)–(16), the enlarged disks and the coefficient of the distinct count. |
| dependency | [Deep disks](Yin_C_G0917_v20.md#deep) | Analytic normalization, angular losses, Harnack and integrated area decay. |
| dependency | [Iteration](Yin_C_G0917_v20.md#orders) | Averaging three Jensen comparisons and the contraction following (18). |
| dependency | [Reflected coefficients](Yin_C_G0917_v5.md#coefficient) | The height bound in (1) and the two terms in (2) at arbitrary positive indices without matching degrees. |
| dependency | [Gauss lemma](../audits/literature/Hun74/readme.md#primitive-products) | Content of products over the integers and the denominator of a rational multiplier. |
| dependency | [Rational directions](Yin_C_G0968_v1.md#interlacing) | Uniform escape of the measures outside the output line, allowing variable rational coefficients and monomial removal. |
| dependency | [Signed products](Yin_C_G0147_v198.md#gap) | Fixed norm bound, sufficiently small total measure, constant-one pairs and the uniform absolute exponent sum. |
| dependency | [Strict ordering](Yin_C_G0904_v189.md#statement) | Reciprocity orientation and exclusion of the Salem root from the zeros of the first input. |
| dependency | [Disk source checks](../audits/reviews/Yin_R_G1514_v1.md#finding) | Recorded Ahlfors disk formulations and the subharmonic Riesz normalization only. |
| review | [R2623](../audits/reviews/Yin_R_G2623_v1.md#finding) | Isolated independent review of the final wording, all comparisons and their analytic and arithmetic inputs. |

## Current assessment

[Selected decision](#decision-shift)
