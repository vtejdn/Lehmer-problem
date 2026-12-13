---
author: Yin
---

# Independent review of consecutive small extrema in C917 v140

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [the full real sublevel theorem](../../claims/Yin_C_G0917_v140.md#statement), including all three bounds in (1), the simultaneous estimates (2) and the count for each sign.**
I found no mathematical gap or unresolved necessary input.
The constants are absolute for all the stated real polynomials, with no restriction on the number of exterior pairs beyond the degree.
This finding makes no adoption or Task decision.

I reached this conclusion at 2026-12-13T11:30 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and assignment without proposer discussion, defense or a prior verdict.
I checked the argument and its mathematical premises before comparing the applicable source records and earlier project findings.
I inspected the entire working version, lines 1–301, SHA-256 `158BF1FE472DF86F9D7DCD0FCC1356E2ABD3A03CB65CA9B12C2FB6AC0F149C74`, with supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The hash identifies the candidate separately from that base.

### The real intervals and the two weights in (3)

For each trace root \(r\) the factor in \(P\) is \(z^2-rz+1\).
Thus \(P\) is monic of degree \(2n\) with constant term one, and \(|P(e^{i\theta})|=|Q(2\cos\theta)|\).
The endpoint bounds exclude \(r=\pm2\).
Every interior root gives the two distinct angles \(\pm\arccos(r/2)\), and every exterior root gives a real reciprocal pair of the same sign.
The boundary logarithms are integrable, taking \(\log 0=-\infty\) for sublevels.
The two unit lifts give mean zero and the real pair gives \(u_i\), as also follows from the expansions below.
Hence \(m=\sum_i u_i\), \(A\ge m\) and \(\int |f|\,d\nu=2A-m\).

Continuity of the modulus gives equality at both ends of each component, including at a semicircle endpoint where contact requires \(t=0\) and modulus one.
In the real trace variable the second derivative of the logarithm on a root-free interval is \(-\sum_r(X-r)^{-2}\).
Equal end values therefore exclude a root-free component.
Rolle's theorem gives a derivative zero between every two consecutive real roots.
These \(n-1\) distinct zeros exhaust the degree of \(Q'\), so they are simple.
A stationary point on either root-free end segment would maximize the logarithm there at a value at least \(-t\).
Thus the \(k_I-1\) internal gaps account for exactly the critical points in \(I\).
Simplicity gives alternation, with positive maxima and negative minima.

For \(I=(a,b)\), the transformed root is \(q=(\cos a-r/2)/(\cos a-\cos b)\).
The coordinate increases from zero to one on the open interval even when the derivative vanishes at an end.
The additive constant \(n\log(2(\cos a-\cos b))\) cancels in the chord difference, which is exactly \(U_t\) on \(I\).
No \(q\) equals either endpoint, and all terms with \(q\notin(0,1)\) are nonpositive.
For \(0<q<1\), the difference between \((1-x)q+x(1-q)\) and \(|x-q|\) is \(2\min(x,q)(1-\max(x,q))\).
The weighted geometric mean is at most this arithmetic mean, giving the asserted \(V_q\) bound.

For \(dx/x\), dropping \(1-x,1-q\) from the minimum and putting \(v=x/q\) bounds the cost by
\[
 B=\int_0^\infty \log\frac{1+v}{|1-v|}\,\frac{dv}{v}<\infty .
\]
The integrand is bounded at zero, logarithmic at one and \(O(v^{-2})\) at infinity.
Simultaneous reflection of \(x,q\) gives the same constant for \(dx/(1-x)\).
On the first angular half, \((b-\theta)/(b-u)\ge1/2\) for \(a\le u\le\theta\), so the sine chord gives \(\int_a^\theta\sin u\,du\le2(\theta-a)\sin\theta\).
This gives \(d\theta/(\theta-a)\le2\,dx/x\).
Reflection gives the second half with \(1-x\), without requiring the angular midpoint to map to \(1/2\).
Writing \(\delta_I(y)=\operatorname{dist}(y,\partial I)\), the two bounds in (3) follow with \(4Bk_I\) and \(2Bk_Iw_I\), since \(\delta_I\le w_I/2\).
These estimates allow roots arbitrarily close to either end.

### Distribution identity and localization in (4)–(7)

For a unit lift at angle \(\alpha\) use \(|1-e^{-i\alpha}z|\) on the circle.
For the exterior pair the log modulus is \(u_i+2\log|1-e^{-u_i-i\phi_i}z|\).
For \(|\gamma|<1\) the real part of the logarithmic series gives mean zero and coefficient \(-\gamma^l/(2l)\) at \(l>0\).
At modulus one the radial series converge in \(L^2\) by orthogonality and the summable squared coefficients, with the pointwise limit off the zero identifying the logarithm.
Conjugation supplies negative frequencies.
This checks [v130 (5)](../../claims/Yin_C_G0917_v130.md#linear) at single-factor scope, including the reflection \(\gamma\mapsto1/\bar\gamma\) for \(|\gamma|>1\) with constant \(\log|\gamma|\).
No finite cutoff, integrality, small depth or positive exterior depth is needed for that identity.

At \(s=e^{-u_i}\), the density \((1-s^2)/|e^{i\theta}-se^{i\phi_i}|^2\) equals the stated hyperbolic quotient.
Geometric expansion gives coefficients \(s^{|l|}e^{-il\phi_i}\) and mass one.
Thus for \(l\ne0\), \(|l|\widehat f(l)\) is minus the corresponding Fourier coefficient of the combined measure in (4), with weight \(1/2\) per unit lift.
The total mass is \(n\), exactly canceled by \(n\nu\) at zero.
Pairing against \(\widehat\psi(-l)\) is justified by \(\sum_l(1+l^2)|\widehat\psi(l)|<\infty\) from repeated integration by parts.
This also permits adding \(t\) to \(f\).

For circular distance \(d>0\) to \(\{0,\pi\}\), (5) holds with \(\pi^2m/d^2\).
For \(u\le1\) use \(\sinh u\le2u\) and \(1-\cos(\theta-\phi_i)\ge2d^2/\pi^2\).
For \(u>1\) the quotient is at most \(\coth(1/2)<3\) and \(d\le\pi/2\).
The estimate is only needed away from those endpoints, and \(\rho_e=0\) identically if \(m=0\).
One can take \(C_0=10\).
If \(b_0>1/16\), then \(n<256C_0^2m\), so \(|P|\le 2^{2n}e^m\) on the circle gives \(A\ll m\) immediately.
Otherwise a retained upper interval has \(b\ge2b_0\) and \(\pi-a\ge2b_0\).
Its middle half stays at distance at least \(\min(b,\pi-a)/4\) from the endpoints of the semicircle.
On this half and its reflection the bound is at most \(4\pi^2 n/C_0^2<n/2\) for \(m>0\).

On a nonconstant exponential the second difference contributes \(4\sin^2(lv/2)\) times its value at \(y\).
The squared geometric sum integrates to \(\pi|l|\) over the half circle, verifying \(1/(4\pi)\).
The bound by \(l^2v^2\) on the difference justifies summation through the singularity.
For a fixed rescaled bump, integrating \(O(\min(1,v^2/w_I^2)/v^2)\) gives \(O(1/w_I)\).
Beyond distance \(w_I\), only shifts into the support contribute, over total length at most \(w_I\), with denominator bounded below by a constant times the squared circular distance.
This proves (6), including the nonpositive sign wherever the nonnegative bump vanishes.

In (4) the right side is at least \((n/2)\int\psi_I\,d\nu-k_I/2\).
Only one lift per trace root in that interval can meet the support.
On \(f+t\ge0\) the left integrand is nonpositive.
On the rest its integral is at most a constant times \((2\pi)^{-1}\sum_J\int_J U_t K_I\,dy\), including both semicircles.
The fixed positive bump integral times \(w_I/(2\pi)\) gives precisely (7) up to an absolute factor.

### The rectangular matrix and count thresholds in (8)

At each finite level there are at most \(2n\) disjoint intervals after reflection, since each contains a root angle.
For a fixed column \(J\) and \(y\in J\), every \(x\) in a different interval \(I\) has circular distance to \(y\) at most \(w_I+\operatorname{dist}(y,I)\).
Summing the off-diagonal integral majorants over disjoint \(I\) costs at most \(2\int_{\delta_J(y)}^\pi r^{-2}\,dr\le2/\delta_J(y)\).
The possible diagonal contributes \(1/w_J\le1/(2\delta_J(y))\).
By (3) the column sum is at most \(10B\).

For each row, \(a_{II}\le2B\) and \(\int_I K_I\,dy=1\).
Off the diagonal set \(D=w_I+\operatorname{dist}(I,J)>0\).
If \(w_J\le D\), the kernel lies between \(w_I/(4D^2)\) and \(w_I/D^2\) throughout \(J\), giving \(a_{IJ}\le8B\int_J K_I\,dy\).
If \(w_J>D\), a shortest arc to the closure of \(I\) spends at least \(\delta_J(y)\) exiting \(J\) and then at least \(\operatorname{dist}(I,J)\).
Thus \(K_I(y)\le w_I/(D\delta_J(y))\) and \(a_{IJ}\le4Bw_I/D\).
Along length \(D\) from a nearest endpoint of \(J\), \(w_I+\operatorname{dist}(y,I)\le2D\), so \(\int_J K_I\,dy\ge w_I/(4D)\).
These comparisons include touching closures and paths across zero.
The integral of \(K_I\) over the circle is at most \(1+2\int_0^\infty w_I/(w_I+r)^2\,dr=3\), giving row sum at most \(48B\).

In the selected rows \(k_I\ge q\), all columns with \(k_J<q\) together cost at most \(48Bq\) per row, absorbed by its \(k_I\).
Each larger column costs at most \(10Bk_J\) in the entire sum, even for an unretained \(J\).
The selected diagonal counts are also bounded by the full large-column count.
Both sums double under reflection, so (8) holds on the upper semicircle with retention imposed only on the left.

### Endpoint strips in (9)–(10)

The strips are empty for \(m=0\).
For \(0<b_0\le1/16\) the translated \(H_D\) has mean one, coefficients of modulus \((1-|l|/D)_+\), and value at least \(D\cos^2(1)\) within \(1/D\) of its center.
Both lifts of a nearby root lie there for either endpoint.
Equation (4), positivity of \(\rho_e\) and \(\|\Lambda H_D\|_\infty\le D(D-1)\) bound the count times \(D\cos^2(1)\) by \(n+2AD^2\).
For \(s=\max(x,\sqrt{A/n})\le1/2\), the floor gives \(1/(2s)\le D\le1/s\), hence \(x\le1/D\), \(n/D\le2ns\) and \(DA\le\sqrt{nA}\).
For \(s>1/2\), \(n\le2ns\) suffices.

Since \(\log|Q(2)|\ge0\), the sum of the negative parts of the log ratios dominates \(f^-\) near zero.
For \(0<\varphi\le4b_0\) the sine product and \(1-\cos\varphi\le\varphi^2/2\) give ratio at least \(|\theta-\varphi|/(\pi^2 b_0)\).
After scaling, the integral is bounded by \(b_0\int_{-4}^{4}\log^+(\pi^2/|v|)\,dv\), uniformly even as \(\varphi\downarrow0\).
For \(\varphi>4b_0\) the removed fraction is at most \(\sin^2 b_0/\sin^2(2b_0)=1/(4\cos^2 b_0)<1/2\).
It is \(O(\theta^2/\varphi^2)\), so the negative logarithm costs at most twice this fraction pointwise.
Using (10) at \(4b_0\) for the near roots and at \(2x\) on each far shell gives total cost
\[
 O\left(nb_0^2+b_0\sqrt{nA}
       +b_0^3\sum_{\substack{x=4b_0\,2^j\le\pi\\ j\ge0}}
          \left(\frac n x+\frac{\sqrt{nA}}{x^2}\right)\right)
 =O(nb_0^2+b_0\sqrt{nA}).
\]
The final shell may be truncated.
A trace root above \(2\) increases its distance, while one below \(-2\) loses at most \(\theta^2/4\) of its distance, costing \(O(nb_0^3)\) in total.
The polynomial \((-1)^nQ(-X)\) preserves the hypotheses, \(A\) and \(m\), and reflection supplies the lower semicircle.
Substitution of \(b_0\) gives (9), also immediate from the large-\(b_0\) bound in the discarded case.

### Level integration and the conclusions

We have \(A-m=\int f^-\,d\nu\) and pointwise \(U_h\le f^-\le h+U_h\).
At level \(h\) the components with \(k_I<K\) cost \(O(K)\) by (3) and \(\sum_I w_I\le\pi\) on the upper semicircle.
For every \(k\ge K\), summing (8) over \(q\ge K\) and repeating \(q=K\) another \(K-1\) times supplies exactly \(k-K+1+K-1=k\) copies.
This yields the weight \(k_I w_I\) on the retained side and \(k_J^2\) on the full side, proving the bound with \(R/n\) after (9) and absorption.

For (11), write \(U_h=\int_h^\infty {\bf1}_{\{|Q(2\cos\theta)|<e^{-t}\}}\,dt\).
The integrand is nonnegative and measurable, and reflection yields the factor \(1/\pi\).
Two consecutive interior roots remain together precisely while \(t<-\log|Q(\xi)|\) for the unique intervening extremum.
Thus the partition of the roots changes at only finitely many levels and already separates every tied gap at equality.
Between these levels the component ends move continuously along monotone branches, so the width sums and the restrictions by count and retention are measurable.

Every interior root persists and eventually lies alone, so its first level at or above \(h\) with count below \(K\) exists, possibly \(h\).
If two first selections at different levels intersect, the later root was already in the earlier qualifying component, a contradiction.
At equal levels intersecting selections coincide.
After removing duplicates, these intervals therefore have total length at most \(\pi\).
Every later component of count below \(K\) lies in the selection for any of its roots, and every descendant of a selection stays below \(K\).
Inside such an \(I\), integrating the widths from its own first level \(t_I\) gives exactly \(\int_I U_{t_I}\,d\theta\le2Bk_Iw_I\).
This charges \(O(K)\) over the entire range of levels, including arbitrarily deep logarithmic tails.

All unretained widths integrate within the endpoint budget since their points stay in the strips and \(U_h\le f^-\).
For the remaining large intervals apply (8) with \(q=K\).
Each column \(J\) with \(k_J\ge K\) has at least \(\lfloor(k_J-1)/2\rfloor\ge k_J/4\) critical points of each sign.
At \(k_J=4\) the less frequent sign occurs exactly once.
Its ancestor at \(h\) qualifies.
A given critical point can contribute at most once per level and for a total time at most \(-\log|Q(\xi)|-h\).
This gives the factor \(4E_\sigma(h,K)\) separately for each sign, even when the component stops qualifying before that extremum leaves it.

For every \(h\ge0\), integral \(K\ge4\) and \(X\in\{R(h,K),E_1(h,K),E_{-1}(h,K)\}\), the resulting bound is \(A\le m+h+O(K+m+\sqrt{mA}+X/n)\).
Absorb \(c\sqrt{mA}\le A/2+c^2m/2\) and take a common absolute constant \(C\ge1\) in (1).
The argument includes \(n=1\), no interior roots, \(K>n\), empty sums, \(h=0\) and endpoint contact.
When \(A\to\infty\) and \(m=o(A)\), take \(\epsilon=1/(8C)\).
Eventually \(m\le A/(4C)\), so for all \(0\le h\le\epsilon A\) and \(4\le K\le\epsilon A\) every \(X\) is at least \(nA/(2C)\).
The count of each sign is at least \(\sum_{I\in\mathcal I_{h,K}}k_I/4\ge\sqrt{R(h,K)}/4\).
The size assumptions matter for forcing these lower bounds.
There is no absolute cap on a component count, as seen at \(h=0\) with the \(n\) simple roots \(j/(8n)\), \(1\le j\le n\).
Both endpoint moduli exceed one and the polynomial has modulus below one throughout the span of these roots.
Here \(m=0\) and \(A\gg n\) by restricting to \(2\cos\theta\le-3/2\).

### Dependency scope, source completeness and limits

I found the source evidence sufficient at the actual uses.
I checked the following passages against the retained editions and accept the indicated interfaces.
The external proofs were not independently audited in full.

* Den09, arXiv:0905.0604v1, §1, pp. 1–2, gives the probability Haar convention.
  [Hay59, Part I, §1.2, (1.2), printed p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) confirms the mean at radius one since \(P(0)=1\), including boundary zeros.
  Each interior lift of an exterior trace contributes \(u_i\) in the centered formula.
  Neither Den09's normalized-height wording nor Hay59's malformed general display (1.1) is used.
* ABR01, second edition, author PDF dated 17 July 2020, pp. 5 and 12–15, gives normalized surface measure, (1.15)–(1.16) and Proposition 1.20.
  Dimension two and \(s<1\) give the density used here.
  The coefficients and the multiplier kernel were checked directly.
* The Rolle count occurs in [MPV98, author version, §2.2, p. 4 after Lemma 2.4](../../literature/pdf/MPV98--author-ps.pdf#page=4) with all roots simple as a special case, applicable after scaling all real roots into \((-1,1)\).
  The finite Fejér identity in [Smy08, §4.1, p. 325](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) gives \(H_D\) by doubling the display with index \(D-1\), with \(D=1\) immediate.
  These comparisons provide attribution for direct calculations.
* For (11) and the descendant integrals, [Keh25, Theorem 3.45 and Remark 3.54, pp. 36–39](../../literature/pdf/Keh25.pdf#page=36) apply to nonnegative indicators on finite angular and truncated level intervals followed by monotone increase of the truncation.
  Use the first iterated equality in either order with each variable's own measure, avoiding the last printed differential.

The proof body of v130 through line 336 matches the hash in [R1728](Yin_R_G1728_v1.md#finding).
Its linear-factor binding agrees with my check, as do the relevant comparisons in [R1729](Yin_R_G1729_v1.md#finding) and [R1731](Yin_R_G1731_v1.md#finding).
I also compared the factorwise reflection in [v26 (2)](../../claims/Yin_C_G0917_v26.md#reflection) and [R1545](Yin_R_G1545_v1.md#finding).
No arithmetic conclusion of those arguments is required.
[C901 v46](../../claims/Yin_C_G0901_v46.md#rays) uses the same boundary polynomial with a different moment estimate.
[C904 v171](../../claims/Yin_C_G0904_v171.md#statement) selects any one gap minimizing the absolute critical value under bounded Chebyshev defect, allowing ties.
I checked these comparisons against the texts and the relevant scopes of [R562 v1103](Yin_R_G0562_v1103.md#finding) and [R562 v1859](Yin_R_G0562_v1859.md#finding).
Neither result supplies a premise of (1).

This review covers the fixed mathematics and its inputs at the scopes below.
It does not certify later applications, proof-assistant verification or either alternative of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v140 statement](../../claims/Yin_C_G0917_v140.md#statement) | All definitions, normalization, real simple roots, both endpoint bounds, every parameter in (1), uniform (2) and both counts. |
| [Finding](#finding) | [v140 components](../../claims/Yin_C_G0917_v140.md#components) | Exact critical points, chord in the affine trace coordinate, both weighted integrals and angular transfer in (3). |
| [Finding](#finding) | [v140 circle](../../claims/Yin_C_G0917_v140.md#circle) | Distribution pairing (4), exterior estimate (5), both cutoff regimes, kernel and signs in (6). |
| [Finding](#finding) | [v140 lengths](../../claims/Yin_C_G0917_v140.md#lengths) | Localization (7), rectangular row and column sums, touching intervals, reflection and all thresholds in (8). |
| [Finding](#finding) | [v140 endpoints](../../claims/Yin_C_G0917_v140.md#endpoints) | Both endpoint strips, all lifts, translated kernel and rounding in (10), summation and constants in (9). |
| [Finding](#finding) | [v140 integration](../../claims/Yin_C_G0917_v140.md#integration) | Fixed-count sum, (11), first qualifying levels and tied splits, signed durations, absorption, asymptotics and limitations. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | Equation (5) for one complex factor, boundary limit, reflection and geometric Poisson coefficients only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic mean in one variable, probability measure and unit roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula at radius one to check the linear-factor mean. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, positivity and mass for every positive exterior depth. |
| [Finding](#finding) | [C901 v46](../../claims/Yin_C_G0901_v46.md#rays) | Boundary test polynomial only, without the conjugate or discriminant assumptions. |
| [Finding](#finding) | [C904 v171](../../claims/Yin_C_G0904_v171.md#statement) | Introductory comparison with the single selected Salem trace gap only. |
