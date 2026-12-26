---
author: Yin
---

# Earlier Taylor comparisons and the information in finite characters

<a id="question"></a>
## Which elements of the initial coefficient argument were already available?

On 26 December 2026 UTC I made this comparison for Sheng Yin under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S25](../strategies/Yin_S_G0025.md#mechanism).
A strategy delegate investigating the partial input question pointed out the earlier weighted comparison and supplied the interpolation test below.
My initial comparison with the [first coefficient estimate](../claims/Yin_C_G0345_v151.md#statement) missed the direct implications of C917 v94 and the sparse tests of C917 v97 and v100.
This is a record of scope and exploratory calculations.
It does not change the mathematical texts or the decisions on the later proofs.

<a id="earlier"></a>
## Agreement at the origin

Use the hypotheses and notation of [C917 v94](../claims/Yin_C_G0917_v94.md#statement) and [R1647](../audits/reviews/Yin_R_G1647_v1.md#finding).
Thus \(G=(X/Y)^{1/b}\) is the germ at zero with \(G(0)=1\), where \(X,Y\) have constant term one, \(b\ge1\) is integral, \(M=m(X)+m(Y)\) and \(V=(\deg X+\deg Y)/b\).
All integrals below use probability arclength, and \(m\) denotes total logarithmic Mahler measure.
Given a complex model \(A/B\) with both constants one, put
\[
        h=h(A,B)=\int\log\max(|A|,|B|),\qquad
                  GB\equiv A\bmod z^N .
\]
There is no need to charge its original degrees.

Indeed divide \(A,B\) by the same analytic outer function \(O\) of boundary log modulus \(\log\max(|A|,|B|)\) and constant \(e^h\).
The [common denominator calculation](../claims/Yin_C_G0147_v199.md#separation) uses only the individual Poisson upper bounds at this step, as detailed for arbitrary complex coefficients in [C345 v959, (11)](../claims/Yin_C_G0345_v959.md#transfer).
Both quotients have supremum at most one on the disk.
The two truncations of \(O(0)A/O,O(0)B/O\) below degree \(N\) thus have combined Euclidean coefficient norm at most \(\sqrt2 e^h\).
They preserve the contact and have constant terms one.
Their joint height is at most \(k=h+\frac12\log2\) by concavity of the logarithm and Parseval.

Taking these as the model pair in (2) of C917 v94 with integral \(X,Y\) gives directly
\[
 \begin{split}
 t=\frac1b\int\log^+|X/Y|
    &\le \log 2+2\sqrt2+3M/b+4k\\
    &\quad + 8(V/N)\big(1+M+2k+5\log(3+V/N)\big).                   \tag{1}
 \end{split}
\]
There is no Taylor integrality condition at this step.
For \(b=1,\ \deg X,\deg Y\le d,\ N\ge\delta d\), the identity \(h(X,Y)=m(Y)+t\) and \(V/N\le2/\delta\) give the height bound in the [integral quotient comparison](../claims/Yin_C_G0345_v961.md#statement).
Together with [C147 v198](../claims/Yin_C_G0147_v198.md#gap) this gives its cancellation statement.
The [first zero interval](../claims/Yin_C_G0345_v956.md#statement) is already a special case of [C917 v97, (2)](../claims/Yin_C_G0917_v97.md#statement) with support two, and of [C917 v100, (1)](../claims/Yin_C_G0917_v100.md#statement) with equation \(w-1\).
The latter also covers nonlinear equations of fixed support and degree on the input polynomial.

For coprime complex \(X,Y\) one can likewise retain the resultant in the [weighted energy calculation](../claims/Yin_C_G0917_v87.md#energy).
Indeed apply (2) there with one entry on each side and both weights \(1/b\).
At \(j=\max(1,\lceil V\rceil)\) it gives
\[
 (j-V/2)\bar F \le j\log\rho_j((X^\#/Y^\#)^{1/b})
        +j\,m(Y)/b+\frac{\log^-|\operatorname{Res}(X,Y)|}{2b^2},
\]
where \(F\) is the logarithm of the Euclidean norm of the two reflected moduli to these powers.
Thus \(t\le\bar F\) since \(m(Y)\ge0\).
For \(b=1\) take instead \(j=2d\) at any integer degree bound \(d\ge1\).
Then \(j-V/2\ge d\), and (1) of C917 v94 with power parameter one and the same truncations bounds the displayed minimum in logarithm by \(O_\delta(1+M+h)\) at \(N\ge\delta d\).
This gives also the loss \(\log^-|\operatorname{Res}(X,Y)|/d\) up to an absolute factor, and taking \(Y=1\) supplies the polynomial case.
The [angle-dependent crossing argument](../claims/Yin_C_G0345_v956.md#radius) and its [Lipschitz transfer in the presence of a denominator](../claims/Yin_C_G0345_v961.md#transfer) provide different proofs with those techniques available independently.
The [rotation argument](../claims/Yin_C_G0345_v962.md#resultants) additionally pays for negative resultant logarithms using all conjugates and needs the [projected difference](../claims/Yin_C_G0917_v116.md#statement) to obtain the obstruction uniform in the rotation order.

<a id="partial"></a>
## A test of finite character information

The delegate consulted the partial input and finite character tests in Sheng Yin's `yin-math-research` at commit `57e36b19c4ce7406f5125b16dad21999e9922c5f`, especially `mathematics/claims/Yin_C_A1954_v1.md#statement` and `mathematics/claims/Yin_C_A1958_v1.md#statement`.
I also checked the type of input used there.
A rational kernel condition on a group algebra or a test of central rank cannot be assumed to provide Taylor agreement.
In particular the nilpotence index of multiplication by \(z\) modulo \(z^N\) is \(N\), so a fixed bound on that index does not persist in these sections.
We use no theorem of that project as a premise.

For the actual [dyadic powers](../claims/Yin_C_G0917_v41.md#applications), take \(X=F_{2b},Y=F_b\) of degree \(d\), where \(F_j(z)=\prod_\beta(1-\beta^jz)\) over the roots of a shrinking strict record and \(3b\mu\) stays below a fixed \(M_0<(\log2)/8\), \(b\to\infty\).
Here \(V=2d/b,\ M=3b\mu\), and \(t\to\infty\) by [C917 v94, arithmetic comparison](../claims/Yin_C_G0917_v94.md#arithmetic).
For bounded \(h\), inequality (1) yields
\[
        N\ll_{M_0,h} V\,\log(3+t)/t .
\]
Indeed \(t\ll_{M_0,h}(1+V/N)\log(3+V/N)\).
If \(V/N\ge t\) the assertion follows immediately, and otherwise bound the logarithm by \(\log(3+t)\) and absorb the constant.
In particular the greatest contact of a bounded-height rational model is \(o(V)\).
The proportion of the kernel of multiplication by \(G-A/B\) on a Taylor section of length \(J\ge cV\), for fixed \(c>0\), tends to zero.
For finite contact \(n\), that dimension is \(\min(J,n)\) by factoring out \(z^n\) and a unit.

On a finite grid the situation is different.
Fix any \(q\ge1\).
Choose values \(u_\zeta^b=X(\zeta)/Y(\zeta)\) at \(\zeta^q=1\), possible since none of the original roots is torsion.
Interpolate \(K_q(\zeta)=\zeta^{-d-1}(u_\zeta-1)\) by a complex polynomial and set
\[
          H_l(z)=1+z^{d+1}K_q(z)\left(\frac{1+z^q}{2}\right)^l .
\]
This matches all chosen values and has the Taylor coefficients of one through degree \(d\).
For the fixed input and grid, \(\log^+|H_l|\to0\) almost everywhere on the circle, dominated by \(\log(1+\|K_q\|_\infty)\) in circle supremum norm.
Thus \(h(H_l,1)\to0\).
One can choose \(l\) separately on each growing grid.
This rules out an inference from such finite interpolation alone to a large kernel at a Taylor section.
The missing construction remains an arithmetic relation on the actual Taylor coefficients.
