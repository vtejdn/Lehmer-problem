---
author: Yin
---

# Independent review of first-coefficient detection at a split zero

<a id="finding"></a>
## Finding on the whole proof

At 2026-12-13T01:47 UTC I found **no mathematical gap** in [Yin_C_G0917_v73](../../claims/Yin_C_G0917_v73.md#statement), lines 1–443, working copy SHA-256 `AC3E22D8E0481DF8A668E00E3F0B678C088282A2EA1533583ACABD953E9BD20E`.
I recommend acceptance of (1)–(2), the splitting statement and the stated limitations for each fixed \(r\ge1\).
This finding makes no adoption and gives no completion judgment for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

I reviewed for Yin as a separate agent outside proof development and repair, with no proposer discussion.
I formed my findings from the fixed candidate, applicable rules, mathematical interfaces and primary source passages before consulting the corresponding project reviews.
I then compared the relevant scopes of [R1562](Yin_R_G1562_v1.md#finding), [R1588](Yin_R_G1588_v1.md#finding), [R1597](Yin_R_G1597_v1.md#finding), [R1598](Yin_R_G1598_v1.md#finding), [R1599](Yin_R_G1599_v1.md#finding) and [R1600](Yin_R_G1600_v1.md#finding).
No earlier verdict supplies a step of this construction.

The construction disproves the assertion that the first discrepancy must be detected for every pair satisfying (1) and the strict collision inequality.
For the constructed pair the integer discrepancy first occurs at \(j\) and equals \(C=(n!)^2\), whereas the measured coefficient tends to zero and the proposed term tends to \(c^n C>0\).
The agreement for the derivative is through degree \(m-1\), where \(m-j=\lfloor d/2\rfloor\), \(m/N\to0\) and \(m/j\to1+1/(6n)\).
There is no assertion of a discrepancy for that derivative at exactly \(m\).

### Moments and the differential identity

The leading two contributions to \(Q_\beta\) are \((X-\beta)^n+n^2(X-\beta)^{n-1}\), giving the required centered coefficient.
The factorial moments give \(\mu_k(\beta)=\sum_{s=0}^k\binom{k}{s}\beta^{k-s}(-1)^s s!\), so at \(\beta=n\) both polynomials are integral and \(\mu_0=1\) makes \(W_\beta\) monic of degree \(n-1\).
The product rule gives the displayed derivative formula.
In (3) the \(n\) integrations by parts and the derivatives of \(f(\beta-u)\) produce two factors of \((-1)^n\).
The endpoint terms vanish at both ends, and for monic degree \(n\) the integral is \(n!\int_0^\infty e^{-u}u^n\,du=C\).
The sign-change product has positive or negative integral against \(Q_\beta\) if there are fewer than \(n\) sign changes.
Orthogonality therefore forces \(n\) distinct interior roots.

The first negative power of \(Q_\beta\Phi_\beta-W_\beta\) is \(C X^{-n-1}\).
Division by the monic \(Q_\beta\) gives the error at \(X^{-2n-1}\).
The recurrence \(\mu_k+k\mu_{k-1}=\beta^k\) has the plus sign, so \(1-d/dX\) takes \(\Phi_\beta\) to \(1/(X-\beta)\) and preserves that leading error.
Multiplication by \((X-\beta)Q_\beta^2\) now gives a polynomial equal to \(C+O(X^{-1})\), proving (4) exactly without assuming convergence at infinity.

### Linearization and local variables

There are \(n-1+n+1=2n\) variations.
In the dual numbers a kernel vector gives zero remainder because the base remainder also vanishes.
The divisor is monic and the dividend has degree at most \(2n\) with top coefficient \(w\equiv1\bmod\xi\).
Thus the quotient is the unit \(w\).
On strictly negative powers differentiation lowers degree even for nilpotent coefficients, so the differential equation forces \(w\Phi_\beta-W/Q=O(X^{-2n-1})\).
After multiplication by \(Q\), the polynomial part gives \(W=wW_\beta\) once \(Q=Q_\beta\), and the next \(n\) coefficients uniquely determine the monic \(Q\).
Indeed the moment matrix modulo \(\xi\) integrates squares against a positive density on an interval and has nonzero determinant.
Its lift is invertible, and (3) holds coefficientwise in \(\beta\).
Centering gives \(n(n-\beta)=0\), and then (4) gives \(wC=C\).
All variations vanish, proving rational invertibility.
Differentiating the moving divisor subtracts \(2Q_n\delta Q\) before taking the remainder, since its base quotient is one.

In (5)–(6), \(\partial x=x-1\) and \(\partial y=dy\) give \(\partial X=-y^{-1}-(d-1)X\).
The derivative of \(y^{n-1}\) supplies \((n-1)dh\), and \(W',Q'\) include the coefficient derivatives along the branch.
The combined power is \(y^{2n+1+n-1}=z^j\).
Clearing \(q^2\) leaves only a possible singularity at zero in the first expression for \(\mathcal R\).

### Shifts, corrections and uniform estimates

For \(|X|\le T+1\) choose \(0<c_T<1/(2(T+1)e^{1/2})\) and take \(|\tau|\le c_T/d\).
The strict comparison with \(w\) on \(|w|=1/(2d)\) gives one simple zero of \(w-\tau X(1-w)^d\).
The contour formula for this zero is holomorphic in both parameters since the denominator stays nonzero on the compact circle locally in the parameters.
At \(\tau=h\) the branch satisfies \(x=O_T(h)\), whence \((1-x)^d\to1\) uniformly.

Each \(d_{l+1}=o(d_l)\), and a fixed monomial at step \(k\) has
\[
  0<M=kd+1-\sum_{l<k}e_l d_{l+1}\le kd+1,\qquad
  a^{1-M}=h^k\prod_{l<k}d_l^{e_l}
\]
eventually.
The extension in (7) agrees as a function of \(X\) at \(h\), hence also after differentiation in \(X\).
Its order-\(k\) coefficient is constant in \(X\), and only higher orders can introduce \(d_k\) through \(\binom Mv\).
The coefficients of \(x\) follow successively from the defining equation, with rational polynomial dependence on \(d,X\).
The same binomial argument works for \((1-x)^{-d}\), and \(az=1-x\) removes \(a\) from the auxiliary corrections.
Thus at step \(k\) all known coefficients involve at most \(d_0,\ldots,d_{k-1}\).
Division by a fixed monic polynomial and the rational linear solves preserve this induction.
The finitely many monomials, exponents and rational multipliers are determined by \(n\) before choosing \(a\).
A single large multiple clears all denominators in (7), with no integrality requirement on \(\beta,U,H_*\).

For orders \(1\) through \(n\) the full Jacobian cancels the remainder modulo \(Q_n^2\).
For \(n<k<2n\) the unit change in \(\beta\) has leading term \(-X^{2n-1}\).
The \(X^l\) variation of \(Q\) gives leading coefficient \(1-2=-1\) at \(n+l\), with all derivative contributions lower.
Descending from \(l=n-2\) to \(k-n\) cancels through degree \(k\), with just the \(\beta\) step at \(k=2n-1\).
The other \(k\) directions are supplied by \((1-x)x^l\tau^{k-l}\) for \(0\le l<k\), each starting at \(X^l\tau^k\).
At every step adding the remaining quotient to the coefficient of \(U\) cancels it with the minus sign in (8).
No further \(W\) shift is required.

For \(n=2\) I obtained \(Q_2=X^2-2,\ W_2=X+1\).
Before correction the order-one polynomial is
\[
 d(X-2)(X+1)(X^2-2)+(2d-1)X(X-2)(X^2+2X+2)+24d .
\]
Reducing \(X^4\) to \(4X^2-4\) gives the displayed vector.
The four columns in polynomial form are \(4-6X+X^3,\ -8+6X-X^3,\ -2X^2-X^3,\ -4+2X+X^2\).
Their combination with the stated \((u,v,w,s)\) is the negative of that vector.
The two constant-coefficient shifts give \(10dh-h\) at leading order since \(a^{d_1}=d\).

On the auxiliary disks \((1-x)^M\) and \((1-x)^{-d}\) are uniformly bounded, and Cauchy estimates across the spare unit of \(X\)-radius bound the full derivatives by powers of \(d\).
If the left side of (8) is bounded by \(K_T d^L\) on the parameter circle, its value at \(h\) is bounded by
\[
  K_T d^L (hd/c_T)^{2n}/(1-hd/c_T).
\]
This gives (9) after increasing \(L\).
The same bounds give local convergence of \(Q,W\), while each global \(H_*\) correction vanishes at zero and costs at most \(O_{a,n}(hd^L)\) on the unit disk.
The scalar correction to \(\beta\) obeys the same estimate.

### Degrees and splitting

The two degree bounds add \(l+(n-l)d\) to at most \((2n-1)d+1\), or \(l+(2n-1-l)d\) to at most \(nd+1\).
Both give at most \((3n-1)d+1\le j\).
Also \(y^2\mid q-x^n\) and \(y^n\mid p-q\), giving the unit constants.
The number of terms is bounded in terms of \(n\), with fixed multipliers of size \(O_n(a)\) and \(\ell(x^l)\le(1+a)^l\).
Choosing \(a\) as a function of \(n\) gives \(O_r(1)\) total length.

The missing power \(X^{n-1}\) bounds the circle error in \(q\) by \(K_n a^{n-1}\) with \(K_n\) independent of \(a\).
Eventually \(|\beta|\le n+1\), so the ratio in (10) is at most
\[
  \frac{(a+n+2)^{n-1}}{(a-1)^n-K_n a^{n-1}}
       =a^{-1}(1+O_n(a^{-1})).
\]
One can therefore impose both strict circle comparisons, the bound \(C\sup_{|z|=1}|b^{n-1}/q|<1/4\) with fixed slack, and \(\log a>1\) simultaneously.
Rouché gives exactly \(n\) zeros of \(q\) and one zero of \(b\) in the disk.
On disjoint small circles around the roots of \(Q_n\) local uniform convergence gives one simple zero each.
The inverse identity \(X=x/y\) makes the branch injective with nonvanishing derivative, and \(x/h\to X\) uniformly there.
The zero with \(X=\beta\) belongs to \(b\) alone since \(Q_n(n)=n!\).

### Interpolation on the two disks

Subtracting (11) from Cauchy's formula leaves \(T_d(z)\) times a holomorphic contour integral in the interior.
Thus the polynomial of degree below \(2n\) matches the value and first derivative at each node.
Uniqueness permits changing the contour separately for the two summands in (13) and ensures conjugation symmetry.
For (12), \(\ell(T_d)\le2^{2n}\), \(|w|\le3/2\), and the difference quotient of each power \(w^s\) has coefficient length at most \(s(3/2)^{s-1}\) for \(s\ge1\).
Combining this with \(|T_d(w)|\ge(\rho/2)^{2n}\) and the circle length gives precisely the loss \(O_n(\rho^{1-2n})\), independent of separation.

* Choose \(L_0>2\max_{Q_n(\lambda)=0}|\lambda|\) with slack and \(T>2L_0\).
  The disk of radius \(L_0 h/a\) about \(1/a\) contains all nodes within half its radius eventually.
  There \(|x|\le L_0h<1/(2d)\) and \(|X|\le L_0(1-L_0 h)^{-d}\le2L_0\), so uniqueness identifies the branch throughout.
  Since \(Q=q/y^n\) there, \(Q^2U/z^t\) has zero interpolation data.
  For the error in (9), division by \(z^t\) costs at most \(a^t(1-L_0h)^{-t}=O(a^t)\).
  The resulting length is \(O_{a,n}(a^t h^{2n}d^L h^{1-2n})=O_{a,n}(a^t h d^L)\).
* The disk of radius \(1/(ad)\) also contains the nodes within half its radius, lies in the unit disk and avoids zero.
  Here \((1+1/d)^t\le e^{1/2}\) and \((1-1/d)^{-t}\le e\) for \(d\ge2\).
  Thus \(H_*-H_1=O_{a,n}(h(d^L+d))\) on this disk, and the length after division and interpolation is \(O_{a,n}(a^t h(d^L+d)d^{2n-1})\).

Both costs vanish since \(a^t h\le a^{-d/2}\).
Multiplication by \(z^t\) preserves coefficient length, and the geometric sum gives \(\|H_1-C\|_\infty=O_{a,n}(jh+h a^t)\).
This proves \(\|H-C\|_\infty=o(1)\) while retaining \(H\equiv H_1\bmod z^t\) and divisibility of \(\mathcal R+H\) by \(T_d\) near the nodes.

### Arithmetic, normalization and the coefficient

The units \(q,x\) in \(\mathbb Z[[z]]\) give integral \(K\) with constant one.
At each disk zero of \(q\), (6) and (13) remove the only possible poles of \(A_0\), which is already regular at zero by (14).
The rational function extends past the unit circle.
On that circle \(|q|\ge(a-1)^n/2\), and the differentiated polynomials satisfy \(\|\partial p\|_\infty\le j\ell(p)\) and \(\|\partial q\|_\infty\le j\ell(q)\).
Thus the boundary estimate for \(A_0\) is uniform by \(hj\to0\), and the maximum principle gives a common disk bound.

Modulo \(z^t\) the factor \(bq^2\) equals \(x^{2n+1}\).
The logarithmic derivative of \(x^{-(2n+1)}\) under \(\partial\) is \((2n+1)(1/x-1)\).
Differentiation of \(z^j\) supplies \(jh\), giving precisely \(H_1\) after truncation.
Division by the unit \(bq^2\) and restoration of \(z^j\) prove the stated agreement.
The identity \(qK-p=Cz^j q/x^{2n+1}\) makes \(j\) exact.

On the boundary the terms of (15) have norms \(O_{a,n}(hj)\) and at most \(C\sup|b^r/q|+o(1)\).
The maximum principle applies to their holomorphic sum, giving the strict bound \(1/2\) eventually.
For the coefficient one may integrate the two boundary terms separately even though they may have interior poles.
After multiplication by \(z^{-j}\) the second contributes \(C\) times the mean of \(b^r/q\) up to \(o(1)\).
The geometric tail in the displayed expansion is uniformly \(O_{a,n}(2^{-k})\) after \(k\) terms.
For fixed truncation all shifted exponents tend to infinity and all denominator powers stay fixed.
For \(M\ge l\ge1\) the mean of \(z^M/x^l\) is exactly \((-1)^l a^{-M}\binom{M-1}{l-1}\), by the exterior Laurent expansion.
This tends to zero, and \(1/x\) has zero mean.
Taking the truncation limit last proves the asserted coefficient limit.

One fixed positive \(c\) bounded above by the reciprocal of the common bound for \(1,|A_0|,|b|\) suffices.
All data have real coefficients, the quotient is unchanged and the combination scales by \(c^{r+1}\).
By Cauchy's formula every Taylor coefficient has modulus at most the disk supremum, which is strictly below \(c^{r+1}/2\).
The product rule from v40 gives
\[
 B^r(qA-pB)\equiv B^{r+1}\big((1+h\partial)(qK-p)
                     +h(\partial p-K\partial q)\big)\pmod {z^m}.
\]
Consequently the weighted error \(hB^{r+1}(\partial p-K\partial q)\) contributes \(-c^n C+o(1)\) at \(j\), canceling the predicted term in the limit.

### Scope of the obstruction

The exponents in \(p,q\) and the horizon \(j\) are fixed integral linear combinations of \(d_0,d_1,\ldots,d_{2n},1\).
Their eventual order is lexicographic by successive scale separation, so merging equal terms gives a fixed specialization as in v68.
A maximum basis scale on each subgroup with unbounded images detects the largest surviving unbounded coordinate up to a constant factor.
The last nonzero subgroup consists of the constants and contains \(1\) from the linear term of \(x^n\).
Its scale is one, with denominator \((1-a\chi(1)e^{-s})^n\) and limiting clearing function \(c(1-a\chi(1)e^{-s})\) for every character.
Each lift at real part \(\log a\) has exactly \(n=r+1\) distinct nearby points by local invertibility of the exponential.
In v69 (2) the residual \(H_i\) is \(cH\) by (15), so the limiting quotient \(B_i^rH_i/q\) has the simple pole of \(c^nC/(1-az)\) at this scale.
Thus the example exceeds the distinct-point bound by exactly one and realizes the strict inequality in v69 (5).
It leaves v69 with its splitting hypothesis intact.

The chosen pair satisfies the inequality in v69's collision argument independently of how any digits are chosen.
The proof gives no failure for a prescribed entropy selection.
Indeed \(qx^{2n+1}\) and \(px^{2n+1}+Cz^jq\) give an exact presentation since their lengths are bounded by \((1+a)^{2n+1}(\ell(q)+\ell(p))+C\ell(q)\) in total.

There is a minor ambiguity in “the quotient in (14)” at line 435.
The surrounding formulas identify it as \(A_0/b=A/B\).
Both \(p/q\) and \(K\) are regular at the zero \(\zeta\) of \(b\), since \(q(\zeta)\ne0\) and \(x(\zeta)=\beta\zeta^d\ne0\).
Using \(\zeta^d/h\to1\), \(b'(\zeta)=-a-\beta d\zeta^{d-1}\to-a\) and \(Q(\beta,\zeta)\to n!\) gives
\[
  \operatorname{Res}_{\zeta}(A_0/b)
  =\frac{(\zeta^d)^n H(\zeta)}{Q(\beta,\zeta)^2 b'(\zeta)}
  \sim -h^n/a .
\]
This pole exceeds v59's budget \((\log 2)/8\) in limiting depth.
At scale one a compact rectangle with real interval \([\tfrac12\log a,2\log a]\) and imaginary interval \([-\pi,\pi]\) contains a lift for every angle eventually.
This precludes v40's smaller-scale pole exclusion for a horizon comparable to \(j\).
In v70 (2) the signed multiplicity is an integer, so a nonzero residue of the required \(F_i\) has logarithmic magnitude at least
\((N-1)\log(1/|\zeta|)-N-\log N\to+\infty\), using \(\log b_i\le N\) and \(\log a>1\).
This lower bound concerns the pole canceled in (2), whose full sum must be holomorphic.

The hypothesis \(m/j\to\infty\) remains untested.
In fact multiplying \(A_0/b-(1+h\partial)K\) by \(bq^2x^{2n+2}\) gives
\[
 z^j\left(x^{2n+2}H-Cbq^2\big((1+jh)x+(2n+1)h(1-x)\big)\right).
\]
This polynomial is nonzero at \(\zeta\).
Its degree is at most \(j+\max(t+4n+1,d+2j+1)\) by (13)–(14), and the multiplier is a unit at zero.
Thus even extending agreement as far as possible for these functions gives only \(O_n(j)\) orders.

### Sources and limits of reliance

I checked [Sha23](../../literature/pdf/Sha23.pdf#page=1), 14 May 2023, Theorems 6.22 and 6.26 (pp. 46, 50), Theorem 7.43 (p. 81), Corollary 7.44 (pp. 83–84) and Corollary 7.52 (p. 88), and compared [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk).
I accept the stated disk results at statement and application depth.
The functions to which Cauchy's formula is applied extend to slightly larger disks, and the circles are positively oriented.
The strict Rouché comparisons count multiplicities, and constant functions satisfy the required maximum bound directly.
I did not audit the underlying source proofs.

I checked Nat26, NIST DLMF 1.2.8 of 15 September 2026, at formula and statement depth.
At parameter zero the [finite sum](https://dlmf.nist.gov/18.5.E12) and [Rodrigues formula and table](https://dlmf.nist.gov/18.5#ii) agree with the normalization in v73.
The positive weight on \((0,\infty)\) has all moments finite, so the [simple-zero statement](https://dlmf.nist.gov/18.2.vi), [monic norm](https://dlmf.nist.gov/3.5.E20), [Laguerre specialization](https://dlmf.nist.gov/3.5.E27) and [Gaussian exactness](https://dlmf.nist.gov/3.5.E20_1) match after reflection and translation.
The [contour remainder](https://dlmf.nist.gov/3.3.E6) is classical attribution in the distinct-node setting.
The double nodes and shrinking radii are justified directly in v73, with the same kernel as v71.
I found no unresolved source premise or attribution issue at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v73 statement](../../claims/Yin_C_G0917_v73.md#statement) | All quantifiers, fixed parameters, (1)–(2), margin, coefficient comparison and splitting. |
| [Finding](#finding) | [v73 Laguerre identity](../../claims/Yin_C_G0917_v73.md#laguerre) | Normalization, zeros, moments, formal series, (3)–(4) and attributions. |
| [Finding](#finding) | [v73 Jacobian](../../claims/Yin_C_G0917_v73.md#linearization) | Moving monic divisor, dual numbers, determinant, centering and scalar. |
| [Finding](#finding) | [v73 local identity](../../claims/Yin_C_G0917_v73.md#local) | (5)–(6), full differentiation, powers and clearing. |
| [Finding](#finding) | [v73 integer shifts](../../claims/Yin_C_G0917_v73.md#shifts) | Branch, parameter disks, (7), finite polynomial induction and divisibility. |
| [Finding](#finding) | [v73 corrections](../../claims/Yin_C_G0917_v73.md#corrections) | Every order in (8), triangular directions, n = 2 example, global estimates and (9). |
| [Finding](#finding) | [v73 degrees](../../claims/Yin_C_G0917_v73.md#degrees) | Parameter order, lengths, degrees, (10), counts, local roots and lifts. |
| [Finding](#finding) | [v73 interpolation](../../claims/Yin_C_G0917_v73.md#interpolation) | (11)–(13), double divisibility, both radii, lengths, reality and Taylor interval. |
| [Finding](#finding) | [v73 comparison](../../claims/Yin_C_G0917_v73.md#comparison) | (14)–(15), formal arithmetic, boundary estimates, uniform tail, mean and scaling. |
| [Finding](#finding) | [v73 limits](../../claims/Yin_C_G0917_v73.md#limits) | Relative length, entropy scope, exact alternative, pole, depth and residue comparison. |
| [Finding](#finding) | [v68 chain](../../claims/Yin_C_G0917_v68.md#statement) | Ordered group, basis scales, terminal subgroup and characters only. |
| [Finding](#finding) | [v69 comparison](../../claims/Yin_C_G0917_v69.md#statement) | Hypotheses, distinct points, all limiting phases at scale one and proposed term in (1). |
| [Finding](#finding) | [v69 numerator](../../claims/Yin_C_G0917_v69.md#residual) | Identification of (2) and the limiting pole for this example. |
| [Finding](#finding) | [v69 splitting](../../claims/Yin_C_G0917_v69.md#failure) | Orders and number of points in (5) for this example. |
| [Finding](#finding) | [v69 collision](../../claims/Yin_C_G0917_v69.md#collision) | Strict coefficient threshold and distinction between a qualifying pair and a selected pair. |
| [Finding](#finding) | [v40 assumptions](../../claims/Yin_C_G0917_v40.md#statement) | Horizon and pole exclusion for comparison only. |
| [Finding](#finding) | [v40 first discrepancy](../../claims/Yin_C_G0917_v40.md#error) | Product rule and role of smaller-scale exclusion only. |
| [Finding](#finding) | [v59 pole budget](../../claims/Yin_C_G0917_v59.md#statement) | Limiting pole mass threshold only. |
| [Finding](#finding) | [v70 signed poles](../../claims/Yin_C_G0917_v70.md#statement) | Parameter restriction and ordinary residue forced by (2). |
| [Finding](#finding) | [v71 contour](../../claims/Yin_C_G0917_v71.md#determinant) | Remainder kernel and multiplicities at lines 216–229 only. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons with multiplicity for the parameter branch, global counts and local roots. |
| [Finding](#finding) | [Sha23 Cauchy theorem](../../literature/pdf/Sha23.pdf#page=46) | Theorem 6.22 for the regular logarithmic derivative. |
| [Finding](#finding) | [Sha23 integral formula](../../literature/pdf/Sha23.pdf#page=50) | Theorem 6.26 for values, derivatives, coefficients, parameter errors and interpolation. |
| [Finding](#finding) | [Sha23 maximum principle](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on disks after pole removal. |
