---
author: Yin
---

# Dividing by a circle factor on two successive Pisot return windows

<a id="finding"></a>
## The two normalized departures exclude the proposed densities

At 2026-12-11 09:19 UTC a separate agent for Yin independently checked the five sections of the proposed G0147 v166 and the mathematical inputs below.
The reviewer developed the earlier unit endpoint result in G0147 v155 and independently reviewed the general first-window and recurrence arguments in v164.
The reviewer did not develop v166 and received its frozen proof and assignment without development dialogue, explanations of the proposed proof or earlier findings on v166.
The exclusion holds with arbitrary finite torsion part at each fixed norm, including for a continuous density vanishing at one.

**Division and integer convolution.**
The genuine pole of \(K_i^0\) and convergence at zero to the analytic integral germ \(K\) give a finite first discrepancy \(n\) tending to infinity.
The first-window theorem gives the stated positive restrictions \(\lambda_i\), raw integer moments on every fixed multiple of \(n\), and weak limit \(2Gm\).
Since \(G\ge0\) is a nonzero Laurent polynomial, its circle zeros form a finite set.
At a fixed height \(R\), the weighted limits are \(2\min(1,RG)m\).
Their masses increase to two.
Choose the heights tending to infinity slowly enough that the actual diagonal masses tend to two.
For any fixed lower height, the tail is a positive measure, so its total variation is precisely the difference of masses.
This gives weak convergence of the normalized measures to \(2m\) and permits passage to a fixed lower height in a joint limit with any unit-modulus multiplier.
Separately, the mass defect for \(G\sigma_i\) is \(\int(1-GW_{R_i})\,d\lambda_i\), whose upper limit is bounded by \(2\int (1-GW_R)G\,dm\) for each fixed \(R\).
This tends to zero and proves the stated total variation estimate.

For \(j_i=O(L)\), on any joint-limit extraction, projection with the second coordinate gives a complex density \(P\) dominated in modulus by \(2G\).
Its Fourier coefficients are limits of the raw moments at \(j_i+r\), hence integers on using a larger fixed window for each fixed \(r\).
Square integrability makes the integral coefficient sequence finitely supported.
The pointwise inequality then forces vanishing at each selected circle root to the multiplicity of its irreducible factor in \(G\).
Separability, rational divisibility and Gauss's lemma, with primitive content, show \(P/G\) is an integer Laurent polynomial, also for \(P=0\).
The truncation-tail estimate followed by dominated convergence shows the normalized moment tends to the constant coefficient of \(P/G\) on this extraction.
If the distances to the integers failed to vanish uniformly on a fixed window, the violating indices would provide a contrary moving sequence.
Thus rounding gives well-defined bilateral real integers \(x_j\), with \(x_0=2\), and the fixed finite convolution approximates the raw integer \(e_j\) to \(o_C(1)\) there.
The resulting convolution is exact.
Starting from the agreed block \([-2d,2d]\), each equation whose raw difference vanishes forces equality of the next coefficient because \(g_{-d}\ne0\).
At the first raw discrepancy \(L\) its difference is precisely \(g_{-d}(x_{L+d}-h_{L+d})\).
For \(d=0\) the equation is already scalar.

**Concentration and the first model.**
A signed binomial or a product of two such binomials has uniformly bounded circle supremum, including when its exponents vary on the window.
Its vanishing squared integral for \(\sigma_i\) implies a vanishing integral for \(G\sigma_i\) by boundedness of \(G\) and then for \(\lambda_i\) by total variation.
Exact integer convolution on the raw approximating moments follows from Cauchy–Schwarz against shifts and bounded coefficient length.
The bilateral recurrence extends by its nonzero end coefficients and is symmetric by reciprocity.
The positive-index rational germ has constant \(e_0/2\), and restoring the atomic transform adds the other half-mass contribution so its constant is \(q+1\).
Its denominator has only unit-circle zeros, including those restored from the atoms.
The inverse and the actual signed quotient have Taylor contact on a window exceeding the degree of the comparison after a common Blaschke product clears disk poles.
Finite Blaschke uniqueness would identify the two and make the restored germ equal \(K_i^0\), contradicting the pole at \(1/\tau_i\).
Thus both concentration tests are available without requiring any inverse formula for the normalized data.

At the first scale weak convergence to \(2m\) gives the fixed initial block exactly after rounding.
The first normalized nonzero positive coefficient is at \(p=n+d\).
At every nonzero index \(j=O(p)\) a rounded moment equal to either \(2\) or \(-2\) would force vanishing of the integral of \(|v^j\mp1|^2\).
The limiting mass excludes larger absolute values.
After choosing \(x_p=a\), the \(v^p\) marginal of \(\sigma_i/2\) therefore has first doubled moment \(a=\pm1\).
A pure atomic marginal would have finite torsion support by the integer transform classification and would force a binomial to concentrate.
The mass-two alternatives with this first coefficient are the displayed one-harmonic density and half Haar plus a half-atom at \(a\).

At multiples of \(p\) the fixed-window model follows directly by rounding.
At \(j=O(p)\) off these multiples, all mixed doubled moments of \((v^p,v^j)\) are integers.
For the continuous marginal the density weighted by \(2v^j\) is bounded by \(|1+ay|^2\).
Fourier decay, double vanishing at \(-a\), monic division and Parseval make its quotient by this bound zero or a signed monomial.
The monomial would force binomial concentration at a nonzero exponent \(j-lp=O(p)\).
For the mixed law, the even Fourier tail isolates the first conditional mean of the atom as an integer because the continuous Fourier coefficients tend to zero.
Every continuous coefficient is then an integer of absolute value at most one.
Either sign at some index \(k\) would force simultaneous support on the union of the atom and a signed monomial relation on the continuous component, excluded by the product test since \(j+kp\ne0\).
Once those coefficients vanish, shifting \(j\) into \(0<|j-lp|<p\) shows the atomic mean vanishes as well.
This proves equality for every moving index in each fixed first window.
The signed translates of \(G\) about the positive and negative nonzero multiples of \(p\) stay on their respective sides of zero for \(p>d\).
Consequently \(D^++G(H-1)\) has exactly the required positive raw coefficients, with constant \(e_0/2\).
The comparison \(K_M\) has no disk pole, so its first discrepancy \(N\) exists, and full linear-window matching gives \(N/p\to\infty\).

**The long Fejér estimates.**
Both model measures have total mass two and the stated bilateral moments \(h\).
Multiplication by \(G\) leaves their total mass equal to \(2g_0\) once \(p>d\).
For the polynomial model \(A(j)=j+a(j-p)_+\).
For the positive reciprocal model \(A(j)=\sum_{k\ge0}(j-kp)_+\), comparable to \(j^2/p\) when \(j\ge2p\).
For the negative reciprocal model the alternating sum is \(lp+\min(r,p)\) at \(j=2lp+r,\ 0\le r<2p\).
Thus on \(N/2\le j\le3N/4\), \(A(j)-1\) is bounded below by a fixed positive multiple of \(A(N)\) eventually in all four cases, including the negative polynomial whose value there is \(p\).
These estimates give the claimed lower bound after multiplication by \(N-j\) and summation.

The identity for \(J_M-J_0\) and double vanishing of \(G(z)-G(1)\) at one isolate \(-2G(1)(A(j)-j)\).
The remaining fixed Laurent polynomial times \(H-1\) has bounded coefficients concentrated in fixed-size blocks around positive multiples of \(p\).
If \(b>0\), this extra scalar term at \(j\asymp N\) is \(O(N+N^2/p)=o(N^2)\), below the term \(-bj^2\) of \(J_0\).
Bounded true and model moments yield \(t_iN^2=O(1)\).
For \(l=\lfloor N/3\rfloor\), the indices \(hl+r\), \(h=1,2\), are in the prefix for every fixed \(r\).
On extraction, for each \(h\) the offsets from the nearest support block of \(G*h_\bullet\) either escape or stabilize, so their limits as functions of \(r\) give only a finite Fourier polynomial.
These contributions have no first-coordinate atom.
The fixed torsion phases and the quadratic correction therefore give conditional moments \(1-uh^2/2\) at one, where \(u=\lim t_i l^2\).
The conditional integral of \(6-8\operatorname{Re}y+2\operatorname{Re}y^2=|1-y|^4\) is zero, implying \(u=0\) and \(t_iN^2\to0\).

With no atom at one, the other fixed torsion atoms contribute \(O(1)\) to the unnormalized Fejér test.
Testing \(\eta_H\) itself gives \(2A(N)\).
On the circle \(|G-G(1)|\le C|1-v|^2\), and multiplication by the test bounds the remainder uniformly over both models, including the varying uniform torsion component.
Thus the full baseline is \(2G(1)A(N)+O(1)\).
When \(G(1)>0\), the coefficient of \(J_M\) is \(-2G(1)A(j)+O(1)\).
Including the separate zero moment \(t_iN\), the Fejér correction is at most \(-c_G t_iN^2 A(N)+O_G(t_iN^2)\).
Since \(A(N)\to\infty\), positivity yields \(t_iN^2=O(1)\).
When \(G(1)=0\), the baseline is bounded and the original measure has \(c=\int|1-v|^{-2}\,d\mu>1\) by its mass and its positive continuous part.
The original correction including the zero moment is \((1-c)t_iN^2+O(t_iN)\).
Only \(O_G(1+N/p)\) added coefficients contribute, with size \(O_G(1)\) and test weights at most \(N\), so their total correction is \(o(t_iN^2)\).
The strict negative main coefficient gives the same boundedness.
Both no-atom-at-one arguments also work when the entire atomic measure is empty.

The actual Abel kernel bound through \(CN\) gives \(t_i[z^j]J_i=o_C(1)\), by \(t_iN^2\to0\) if \(b>0\) and the improved \(o_C(N^2)\) coefficient bound if \(b=0\).
In the height-one normalized Fejér test at a fixed torsion atom, the model density contributes \(O_G(1/N+1/p)\) from the bounded moments in the support blocks.
The resulting concentric arcs of radius \(o(1/N)\) capture the whole limiting atomic masses.
Their removal gives the same raw integer sequence on all long windows and restrictions differing from the first ones by \(o(1)\) in total variation.
One common diverging truncation can be chosen diagonally slowly enough to preserve both normalized masses and make its height times this variation tend to zero.
For either raw restriction, comparing that height with the original admissible height gives total variation equal to the absolute mass difference, by monotonicity at each input.
Thus the normalized measures at the two scales differ by \(o(1)\), which preserves even the moving \(v^p\) marginal.

**The second discrepancy and local consequence.**
The same divisibility and convolution proof applies on the long window.
The fixed normalized central block again comes from weak convergence to \(2m\), and agrees with the varying model there.
The exact first raw discrepancy \(N\) now gives the normalized discrepancy \(m_i=N+d\), so \(m_i/p\to\infty\).
In the joint law of \((v^p,v^{m_i})\) the mixed doubled moments are integers for every fixed shift \(r\), and the negative shifts \(m_i+rp\) are positive indices preceding the discrepancy.
For the continuous marginal \(h_{m_i}=0\), hence the constant Fourier coefficient of the projected density is nonzero.
The same division and Parseval step forces \(v^{m_i}\) to equal a fixed signed power of \(v^p\) in the limit, yielding the prohibited binomial at a positive exponent \(m_i-lp=O(N)\).
For the mixed marginal the prior coefficients are \(c_0a^r\) for every negative \(r\), with \(c_0=0\) off multiples of \(p\) and \(c_0=a^{m_i/p}\) on those multiples.
Fourier decay down the negative tail determines the atomic conditional mean as \(c_0\).
The continuous component has an integer nonzero constant coefficient because of the discrepancy and all its Fourier coefficients are integral.
Its density as a conditional mean is bounded by one, so Parseval makes it a constant sign \(u\).
The binomial product of degrees \(p,m_i\) therefore vanishes in the limit, contradicting the transferred raw recurrence.

This excludes \(D=2G\) at every fixed norm in the stated scope.
For \(2\pm(z^k+z^{-k})\), clearing a monomial gives the signed square of a unit binomial, which is primitive and has all its roots on the circle.
The two examples have continuous mass four at unit norm.
For a fixed pure derived quotient, failure of a pure neighborhood gives nonpure inputs converging to it, whose matched measures must tend to one.
Their derived density is the same, giving exactly the excluded sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Normalized exclusion](../../claims/Yin_C_G0147_v166.md#normalized) | All fixed norms, multiplicities and primitive content, arbitrary atomic part, both unit-norm families and local stability. |
| [Finding](#finding) | [Division on a moving window](../../claims/Yin_C_G0147_v166.md#division) | Slow truncation, convergence in total variation after multiplying back, moving Fourier projections, Gauss divisibility, rounded exact convolution and transfer of both concentration tests. |
| [Finding](#finding) | [First normalized models](../../claims/Yin_C_G0147_v166.md#first) | Index shift, extraction of the two laws, all-index first-window equality, the raw germ and existence and separation of the next discrepancy. |
| [Finding](#finding) | [Long window](../../claims/Yin_C_G0147_v166.md#long) | Four sign and model estimates, three cases at one, contributions of the translated blocks, Abel estimate, atom removal and a common truncation preserving the moving marginal. |
| [Finding](#finding) | [Second normalized departure](../../claims/Yin_C_G0147_v166.md#departure) | Shift to \(N+d\), bounded joint moments, preceding negative shifts, both conditional laws, nonzero exponents and the raw pole contradiction. |
| [Finding](#finding) | [Fixed-norm positive measure](../../claims/Yin_C_G0147_v157.md#density) | Transform normalization, integer density and torsion moments, positive continuous part and sign of the return. |
| [Finding](#finding) | [Original density-two exclusion](../../claims/Yin_C_G0147_v161.md#density) | Earlier scope and the case of constant primitive \(G\). |
| [Finding](#finding) | [Pure-limit criterion](../../claims/Yin_C_G0147_v160.md#stability) | Convergence of actual fixed-norm matched measures to one and the local consequence. |
| [Finding](#finding) | [General fixed-profile window](../../claims/Yin_C_G0147_v164.md#window) | First discrepancy, true and integral transforms, removal of atoms, the expansion at one and strict \(c>1\). |
| [Finding](#finding) | [Circle divisibility](../../claims/Yin_C_G0147_v164.md#circle-factors) | Circle orders and multiplicities of rational factors before using primitive content. |
| [Finding](#finding) | [Bilateral recurrence](../../claims/Yin_C_G0147_v164.md#harmonic) | Raw half-mass, restoration of atoms, degree of the inverse germ and the excluded pole. |
| [Finding](#finding) | [Fixed-window kernel estimates](../../claims/Yin_C_G0147_v161.md#prefix) | Fourth moment at the atom one, actual Abel kernel, Fejér localization and concentric restrictions. |
| [Finding](#finding) | [Finite Blaschke uniqueness](../../ledger/Yin_L_G0462_v121.md#unique) | Comparison after clearing disk poles from the two inverse functions on a sufficiently long window. |
| [Finding](#finding) | [Integer mass-two transforms](../../claims/Yin_C_G0345_v11.md#classification) | Purely atomic integral measures on finite torsion support and the continuous alternatives. |
| [Finding](#finding) | [First marginal laws](../../ledger/Yin_L_G0462_v123.md#laws) | Mass-two limit, first coefficient of magnitude one and the two signed models. |
| [Finding](#finding) | [Linear-window comparison](../../ledger/Yin_L_G0462_v125.md#window) | Injecting fixed mixed moments for off-multiple moving indices into the one-harmonic and mixed-marginal arguments. |
| [Finding](#finding) | [Conditional density division](../../ledger/Yin_L_G0462_v125.md#density) | Double zero, integer quotient and signed-monomial alternative. |
| [Finding](#finding) | [Separating the atom](../../ledger/Yin_L_G0462_v125.md#atom) | Even tail, product of two signed binomials and shifting into the initial zero block. |
| [Finding](#finding) | [Fejér sums](../../ledger/Yin_L_G0462_v124.md#fejer) | Bounds for \(A(j)\) in all four cases and a lower bound on the weighted sum. |
| [Finding](#finding) | [Second-scale comparison](../../ledger/Yin_L_G0462_v128.md#first) | Mixed moments on the new window and the roles of actual and model discrepancy values. |
| [Finding](#finding) | [Continuous second marginal](../../ledger/Yin_L_G0462_v128.md#continuous) | Nonzero constant moment and positive degree of the concentrated binomial. |
| [Finding](#finding) | [Mixed second marginal](../../ledger/Yin_L_G0462_v128.md#mixed) | Negative tail, conditional constant sign and the concentrated product. |
