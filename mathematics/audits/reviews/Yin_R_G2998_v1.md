---
author: Yin
---

# Independent review of the measure bounds for an initial segment

## Finding

I found **no mathematical gap** in (2), (3) or either consequence of [C1004 v19](../../claims/Yin_C_G1004_v19.md#statement).
The constants \(c_0,C\) can be chosen using only \(\delta,\epsilon\), uniformly in the number of shifts in (3).
The two consequences use constants that may depend on the number of shifts.

I completed this review for Sheng Yin at 2026-12-31T01:00 UTC as a separate Codex agent in a fresh context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1004_v19.md` with SHA-256 `162FC49EA3B30CB5D861274C981E74AA6E22801D81672D2A2E4D7C433B051F11`.
The delegation supplied the scope, project context, earlier adoption information and questions to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their selected decisions, earlier findings and source inspection reports.
I used no development discussion, author defense, prior verdict on v19 or other working candidate.

### Agreement and the zeros counted in (4)

Since \(\deg A<n\le d\), we have \(B\ne0\) and \(A(0)=X(0)\ne0\).
For a primitive integral representative \(G\) of the rational gcd, Gauss's lemma makes both quotients integral.
Indeed, writing a quotient as a rational scalar times a primitive polynomial gives a primitive product with \(G\), so the scalar has denominator one.
Let \(a\) be the common nonzero constant coefficient of the quotients.
Since \(G(0)\ne0\), division preserves agreement to order at least \(n\).

In C345 v961 (1) take \(P=X/(aG)\), \(Q=A/(aG)\), the two auxiliary polynomials equal to one, \(q=n\) and the original degree bound \(d\).
The entries are coprime with constant term one, and their measure sum is \(m(X)+m(A)-2m(G)-2\log|a|\).
For actual degrees \(r,t\), the nonzero integral resultant before scaling gives a loss at most \((r+t)\log|a|/d\le2\log|a|\), also with a constant entry.
Restoring the common factor adds \(m(G)+\log|a|\) to the mean maximum.
This quantity lies between zero and \(m(X)\) by integrality and \(m(P)\ge0\), proving (5).
Common circle zeros cause only integrable logarithmic singularities.

On the circle \(f\le\log 2+\max(L_X,L_A)-L_X\) almost everywhere.
In C345 v986 the crossing estimate for \(f\,d\nu\) and the threshold reduced by a factor of three give a Lipschitz majorant of mean \(O(1/d+\bar f/n)\).
The floor \(1/d\) supplies the arc of radius \((y+1/d)/4\) used when \(y\) is below that majorant and \(y\le1\).
Above it the crossing controls the kernel for \(y\le1\), and the added constant multiple of \(\bar f/n\) handles \(y\ge1\).
Thus the construction uses \(n\ge\delta d\) and gives \(\bar\sigma\ll_\delta T/d\) with an absolute Lipschitz bound even for large \(T/d\).
No lower bound on \(n-\deg A\) beyond positivity enters this use.

For the enlarged radius \(s\ge\sigma\), put \(v=\log(1/|z|)-U_s(\rho z)\) and \(u=\log|A|-U_{L_X}\).
Where \(v>0\) away from zero, positivity gives \(U_{L_B}-U_{L_X}\le U_f\le n\log(1/|z|)\).
The two Poisson majorants then give \(u\le\log 2\), including when \(B(0)=0\).
The term \(U_{L_X}\) is harmonic throughout the disk even at a common root.
Consequently \(\Delta u/(2\pi)\) counts every interior zero of the original \(A\) with its full multiplicity.
The positive floor of \(s\) makes the smoothed positive part of \(v\) compactly supported in the disk.
Its normalized Laplacian has mass \(-1\) at zero and a positive transition density of mass one where \(v>0\).
The pole is disjoint from the zeros of \(A\), and their logarithms are locally integrable against the smooth density.
Integration by parts and the finite sum limit give \(\sum v(x)_+\le\log 2-u(0)\).
Using \(u(0)=\log|A(0)|-m(X)\) and adding back at most \(U_s(\rho x)\) at each zero gives (4) without coprimality.

### The envelope and the order of the constants

Each truncated parabola has slope bounded in magnitude by \(2\kappa\) on its positive part.
For \(s(t)>v>0\), a maximizing \(u\) belongs to a component of \(\{\sigma>v/2\}\) of length at least \(\sigma(u)/K\) unless the component fills the circle.
Its enlargement covers \(t\) because \(D(t,u)<\sigma(u)/\kappa\).
Integration of the resulting level set bound gives the stated factor \(2(1+2K/\kappa)\).
In the energy integral the larger value \(s(t)\) bounds the difference together with \(2\kappa D(t,u)\).
Integrating the squared minimum divided by the squared chord costs \(O(\kappa s(t))\).
At a maximum \(M\), the arc of radius \(M/(4\kappa)\) has values at least \(M/2\), with the whole circle allowed.
These estimates give both parts of (6).

At a maximizing center the same lifted parabola bounds the two neighboring values from below, even across a cut in angular distance.
Twice its central value minus the two shifted values is \(2\kappa^2 v^2/\sigma(u)\), at most \(2\kappa^2 v^2/s(t)\).
Nonnegativity also bounds the difference from above by \(2s(t)\).
Splitting the kernel integral at \(s(t)/\kappa\) gives
\[
 \int_0^\infty\min\{s(t)/v^2,\kappa^2/s(t)\}\,dv=2\kappa .
\]
Thus \(s-P_y s\le C_1\kappa y\) with an absolute constant.
Positive Poisson smoothing preserves this inequality, and \((1-e^{-y|j|})/y\le |j|\) permits the limit at each fixed \(0<\rho<1\) by exponential damping.
The upper bound in (7) is uniform in \(\rho\).
Choosing \(\kappa\) with \(2C_1\kappa\le\epsilon/4\) first allows the mean constant \(H\) in \(\bar s\le HT/d\) to grow.
Taking \(c_0\le1/(8H)\) afterwards still gives \(\deg S\,\bar s\le T/8\).

### Reflection, sign and integrability

On the circle the factor at \(x\) has modulus \(\max(1,|x|)|1-w(x)e^{-it}|\).
For \(j>0\) the centered logarithm has coefficient \(-w(x)^j/(2j)\) at \(-j\).
The power series gives this also at modulus one by radial convergence in \(L^2\), since the coefficient squares are summable and the pointwise limit holds off the singularity.
Pairing both signs of each frequency with the absolutely convergent multiplier series gives
\[
 -2\int \log|1-w(x)e^{-it}|\,\Lambda_\rho s\,d\nu
 =2\Re\sum_{j>0}\widehat s(j)(\rho w(x))^j
 =U_s(\rho w(x))-\bar s .
\]
The mean of the multiplier vanishes, so all scalar logarithms drop out.
A zero root contributes \(\bar s\) to \(Z\), and a constant polynomial gives \(Z=0\).
Positivity permits adding every extra root of \(S\) to the sum in (4).

Writing \(L_S=F-\Delta\) gives the correction \(+2\int\Delta\Lambda_\rho s\,d\nu\).
Here \(\Delta\ge0\) is integrable with mean \(\bar F-m(S)\), so (7) bounds this correction above by \(\epsilon\bar\Delta/4\).
The remaining pairing is defined for integrable \(F\) since the multiplier is bounded for each \(d\).
With finite energy its absolute value including the factor two is at most \(2\sqrt{\mathcal D(F)\mathcal D(s)}\).
By (6) this costs \(T/8+O_{\delta,\epsilon}(\mathcal D(F)/d)\).
Together with the degree cost this leaves \(3/4\) of \(m(A)\) on the left, sufficient for (2).

### Random phases and the two consequences

Conditioning on all but one phase in a coefficient with a nonzero summand proves \(Q_u\ne0\) almost surely.
At each point with \(M=\max_i|F_i|>0\), averaging a phase of a largest term gives \(\log\max(M,|c|)\), where \(c\) is the sum of the other terms.
This includes \(c=0\) and equality of the two moduli.
The positive logarithmic parts are bounded for the fixed list, and \(\log M\) is integrable since it dominates \(L_{F_1}\) and is bounded above.
Tonelli applied to the negative parts now gives joint absolute integrability, allowing Fubini also with the bounded multiplier.
The finitely many common circle zeros can be ignored.
Since \(|S|\le kM\), the phase majorant dominates \(L_S\), and its excess is at most \(2\log k+\sum_i\log^+|F_i/S|\) almost everywhere.
Each ratio cost is integrable by the two polynomial logarithms.

Equation (9) applies before any energy assumption on \(F\).
Averaging (8) gives the upper bound \(b\|s\|_\infty\) since each nonzero \(Q_u\) has degree at most \(b\), including degree drops to zero.
With \(H'\) the constant in the maximum estimate, \(H'b\sqrt{T/d}\le T/8+2(H')^2b^2/d\) and \(H'bT/d\le T/8\) for \(b/d\le1/(8H')\).
Absorbing \(3T/8\) in total leaves \(5/8\) of \(m(A)\), so the excess coefficient after division is at most \(2\epsilon/5\).
For larger \(b/d\), truncation gives \(\ell(A)\le\ell(X)\), and expansion of the root product gives \(\ell(X)\le2^d e^{m(X)}\) with \(d\ll_{\delta,\epsilon} b^2/d\).
This proves (3) with the same choices of \(c_0\) and an enlarged common \(C\) independent of \(k\).

For separated shifts use C1007 v1 (1) with \(s=k\), \(n_i=p_i\), \(A_i=F_i\) and both degree and divisor bounds equal to \(b'\).
Then \(q\ge C_k b'\) and \((b')^2/q\le1\) give each cost at most \(2c_k\).
For one term the ratio has modulus one almost everywhere.
With \(\epsilon=1\) and \(b\le K\sqrt d\) this proves the first consequence.
In the last consequence each merger increases a degree bound \(h\ge1\) to at most \((1+C_*)h^2\), including repeated positions and cancellation of a subtotal.
The sum stays nonzero and the same \(S\) retains the required roots and degree cap.
At most \(k-1\) such steps preserve \(d^{o(1)}\) for fixed \(k\), hence eventually give a bound at most \(\sqrt d\).
Taking the maximum over the possible surviving term counts gives the asserted dependence on \(\delta,k\).

### Source evidence and limits

I found the cited source evidence sufficient for the uses here.
Den09 v1, Section 1, supplies the total logarithmic convention with probability measure.
Hay59, Part I, Section 1.2, supplies the centered formula (1.2) with the signs confirmed by its proof despite the electronic display issue.
Removing any power at zero first leaves the circle logarithm unchanged.
Hun74, Lemma III.6.11, applies over the unique factorization domain \(\mathbb Z\).
I used the local inspection records and did not recheck the original publications.

I checked the fixed input decisions and compared the corresponding findings at the invoked interfaces.
I checked [R2167](Yin_R_G2167_v1.md#finding) and [R2168](Yin_R_G2168_v1.md#finding) for the comparison, [R2163](Yin_R_G2163_v1.md#finding) and [R2164](Yin_R_G2164_v1.md#finding) for the radius and Poisson estimates, and [R2280](Yin_R_G2280_v1.md#finding) for the construction and flux calculation.
I also checked [R562 v331](Yin_R_G0562_v331.md#averaged-band-resultant-review) for the boundary logarithm and [R2983](Yin_R_G2983_v1.md#finding) for the separation estimate.
The extension to the hypotheses of (1) and the signed pairing above were checked directly here.
The tests leave open how to supply a suitable \(S\) and controlled cost for general inputs.
This intermediate review makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v19 origin](../../claims/Yin_C_G1004_v19.md#origin) | I checked how the stated initial interval question motivates the two tests. |
| [Finding](#finding) | [C1004 v19 statement](../../claims/Yin_C_G1004_v19.md#statement) | I checked all hypotheses, the root multiplicities, both inequalities and both consequences. |
| [Finding](#finding) | [C1004 v19 variable radius](../../claims/Yin_C_G1004_v19.md#jensen) | I checked the gcd reduction, (5), the enlarged radius and (4) for the original zeros. |
| [Finding](#finding) | [C1004 v19 envelope](../../claims/Yin_C_G1004_v19.md#envelope) | I checked the mean, energy, maximum and uniform one-sided estimate in (6) and (7). |
| [Finding](#finding) | [C1004 v19 comparison](../../claims/Yin_C_G1004_v19.md#comparison) | I checked (8), (9), the excess sign and the absorption in (2). |
| [Finding](#finding) | [C1004 v19 shifts](../../claims/Yin_C_G1004_v19.md#shifts) | I checked phase integration, both degree ranges in (3), separation and the merger argument. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#statement) | I checked (1) with both auxiliary entries one and the original degree bound. |
| [Finding](#finding) | [C345 v986 common norm](../../claims/Yin_C_G0345_v986.md#joint) | I checked the resultant scaling after removal of the common factor. |
| [Finding](#finding) | [C345 v986 radius](../../claims/Yin_C_G0345_v986.md#barrier) | I checked (8) for the present nonnegative boundary function and the energy calculation. |
| [Finding](#finding) | [C345 v986 Jensen argument](../../claims/Yin_C_G0345_v986.md#jensen) | I checked the pole, transition measure, root masses and limit under the weaker hypotheses here. |
| [Finding](#finding) | [C345 v956 crossing](../../claims/Yin_C_G0345_v956.md#radius) | I checked the first moment for the measure with density \(f\). |
| [Finding](#finding) | [C345 v956 radial bound](../../claims/Yin_C_G0345_v956.md#radial) | I checked the polynomial Poisson majorant including a zero constant term. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the threshold change for the Lipschitz enlargement. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the chord integral normalization and the Poisson multiplier. |
| [Finding](#finding) | [C345 v331 logarithms](../../claims/Yin_C_G0345_v331.md#logarithms) | I checked reflection, boundary convergence and the Fourier convention for a single factor. |
| [Finding](#finding) | [C1007 v1 separation](../../claims/Yin_C_G1007_v1.md#statement) | I checked (1) with polynomial coefficients and the dependence on the surviving term count. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula, boundary zeros and its application to a phase average. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked the content identity used for integral division by a primitive gcd. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective solely to delimit this intermediate result. |
