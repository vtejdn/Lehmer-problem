---
author: Yin
---

# Angular coverage for signed exterior power lists

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of [C0917 v34](../../claims/Yin_C_G0917_v34.md#statement) at its stated scope.**
At 2026-12-12T23:03 UTC I found no gap in (1)–(13) or the fixed-rank consequences.
The local count in lines 155–167 concerns factors indexed by \(S\), as in the sum immediately above it.
An extension of that count to all original labels would be false, as shown below.
Only finitely many extra radii must be avoided for those labels.
This finding makes no adoption or Task decision.

Yin is the human record author.
I reviewed as a separate Codex agent with no role in proof development or repair.
I received the fixed candidate and checking scope without proposer discussion, defense or a prior verdict on it.
I checked the statement, entire argument and necessary mathematical inputs and formed my findings before consulting the earlier project proof findings on the dependencies.
The input is the 14,397-byte working text of Yin_C_G0917_v34.md, lines 1–272, SHA-256 `C63D472CC8758837FC39A2776C9F8C3A9232C5BCB39080044E3CBB5A37231D43`.

### Signs, interpolation and the exact count (lines 10–99)

The nonempty case has \(M_0>0\), and replacing \(\varepsilon>1\) by one only widens the allowed range of \(L\).
The inverse angle gives
\[
 \gamma_j^n-\bar\gamma_j^{-n}
    =e(-n\theta_j)(e^{nu_j}-e^{-nu_j}).
\]
In [v26 (8)](../../claims/Yin_C_G0917_v26.md#test) the two modulations shift the Poisson coefficients to \(e^{-v|n\mp N|}\), with the point mass at zero allowed at \(v=0\).
Scaling by \(e^{vN}\) gives the sum of the two exponentials for \(|n|\le N\).
Integrating in \(v\) produces the difference divided by \(n\) for \(n>0\), and translation by \(+\theta_j\) produces precisely the displayed phase.
The variation bound \(2e^{vN}\) justifies integration against bounded tests.
For \(j\notin S\), \(e^{Nu_j}-1\le Nu_j e^{Nu_j}\le Nu_j\sqrt b\), so subtraction costs at most \(2M_0/\sqrt b\).
The signs are arbitrary and a complex measure suffices without any pairing of conjugates.

For \(n\ge1\), the coefficient of \(z^n\) in \(zD_j'/D_j\) is \(-\gamma_j^n+\bar\gamma_j^{-n}\).
The constant terms of \(U\) and \(V\) vanish and their positive coefficients agree through \(N\).
Thus \(W=O(z)\) at zero.
Beyond \(N\) the polynomial \(V\) uses the actual measure, with no further interpolation requirement.
The product \(B\) clears every interior pole of \(W\), including at repeated points.
All reflected poles lie strictly outside the closed disk.
On its boundary each logarithmic derivative multiplied by \(z\) is the positive Poisson kernel of mean one, and \(|B|=1\).
The symbol \(t_+\eta(t)\) is continuous and its derivative has bounded variation including the jump at zero.
As in [v25](../../claims/Yin_C_G0917_v25.md#interpolation), the sampled second differences have absolute sum \(O(1/N)\), giving kernel bounds \(O(N)\) and \(O(1/(N\|x\|^2))\) off zero.
Integrating the smaller bound controls convolution in \(L^1\) by a constant times \(\|\sigma_S\|_{\rm TV}\).
Together with \(|S|/(bN)\le 2M_0/(b\log b)\) this proves (3), also for \(S=\varnothing\).

For (4) the integrand including its scalar multiplier before division by \(2\pi i\) is
\[
 -bN z^{N-1}W(z)=
 \sum_{j\in S}\epsilon_j\left(\frac1{z-z_j}
                 +\frac{\bar z_j}{1-\bar z_j z}\right)+bN V(z)/z .
\]
The last term is a polynomial and the second fraction is holomorphic throughout the disk.
For a counterclockwise circle the first fraction integrates to \(+2\pi i\) when \(z_j\) is inside and zero when it is outside, by expansion around the circle center.
Thus the count is of enclosed occurrences with their signs, even when cancellation makes the pole removable.
The unsigned product used for the norm has no effect on this residue.
This calculation includes \(N=1\).

### One circle with simultaneous bounds (lines 101–169)

The mass of \(\omega\) is at most \(\|BW\|_1+M_0\).
For a strict witness shorter than the circle, a small enlargement preserves the inequality and permits a small motion of the center, even for endpoint atoms.
Hence the level set is open and each compact subset has a finite cover by open witnessing arcs.
A whole-circle witness gives (5) immediately.
Otherwise an arc discarded in decreasing length lies in the triple of the intersecting retained arc, allowing the triple to fill the circle.
Disjointness and inner regularity give \(3\|\omega\|/A\) as an upper bound.
This applies to a single measure for all scales and centers.

For example take \(4\rho_0\le e^{-M_0}/(2\max(1,M_0))\) with \(\rho_0<1/8\).
On the larger disk of radius \(4\rho_0u\), both \(|z|\ge c=e^{-M_0}/2\) and \(cu\le1-|z|\le(1+4\rho_0)u\) hold.
Integrating \(1/z\) on line segments there gives (7), with the angle measured in turns.
Here \(c\) denotes the lower bound called \(c_0\) before (7), distinct from the initial angular ratio in the iteration.
For \(w=e(y)\) or \(w=z_l\) of angle \(y\),
\[
 |1-\bar w z|^2=(1-|w||z|)^2+4|w||z|\sin^2(\pi(\theta-y))
       \gg_{M_0,C_*} u^2+\|x-y\|^2
\]
since \(\|x-\theta\|\ll u\) and both radii are bounded below.
Poisson reproduction for \(BW\) gives the first majorant in (8).
For \(w=z_l\) the numerator in \(1-|D_l|^2\) is \(O(u u_l)\), so the atomic part of the same majorant controls their sum over \(S\).
The radius-\(r\) mass at \(x\) is at most \(A\min(2r,1)\).
The ball of radius \(u\) costs at most \(2A\) and each annulus \(2^h u<\|x-y\|\le2^{h+1}u\) costs at most \(4A\,2^{-h}\).
This includes the last annulus and \(u\ge1/2\).

Every near factor has \(u_l\asymp u\) and angle within \(O(u)\) of \(x\).
Its atom therefore charges at least \(cu\) against \(O(Au)\) total mass there, with repetitions charged separately.
On the smaller disk every far factor has \(d=|z-z_l|\ge2\rho_0u\) and \(|1-\bar z_l z|\le O(u)+d\).
Thus \(|D_l|\) is bounded below uniformly and \(-\log|D_l|\ll1-|D_l|^2\), for total cost \(O(A)\).
For a near factor the denominator is \(O(u)\) and the numerator at least \(u|t-s_l|\) at every angle.
After scaling \(t=\rho q\), the excess of the mean majorant over \(\log(C_2/\rho)\) is at most \(\int_{-1}^1-\log|v|\,dv=2\), uniformly in \(s_l/\rho\).
Choose \(C_2\) large enough for positivity.
At least half the interval has sum at most twice its mean, and removing all finitely many forbidden radii still leaves a choice.
This single choice bounds \(1/|B|\) on the entire circle by \(\exp(O(A\log(2/\rho)))\), proving (6) with constants depending only on \(M_0,C_*\).

The restriction to \(S\) in the near count matters.
Take \(b=3,\ M_0=C_*=1,\ u=(\log 3)/(2N)\), one label at depth \(u\) and \(N\) at depth \((1-\rho_0)u\), all positive at angle zero.
For \(N\ge2\) the budget holds and all omitted labels lie within \(\rho_0u\) of the retained point in the disk.
Use the modulation measures above for every label, so \(H=O(1)\) and the remaining single measure has norm \(O(1/N)\).
Then \(\|U\|_\infty=O(1/(Nu))\) on the boundary and \(\|V\|_\infty=O(1)\) by its \(O(N)\) terms.
At \(x=u/2\) the retained atom contributes at most one to the maximal density, so \(T(x)=O(1)\) while the omitted count is unbounded.
Those labels enter neither \(B\) nor (4).

### Balance and every integer power (lines 171–232)

Assume \(y=Nu_j\ge L\), the stated proximity to \(x\) and \(T(x)\le A\).
The circle has length \(2\pi tu\le4\pi\rho u\), and (7) gives
\[
 |z|^{N-1}\le c^{-1}\exp(-y+2C_1\rho y).
\]
Thus (9) holds, for example with \(C_3\ge\max(1+2C_1,2C_1/c)\).
The threshold for \(y\) absorbs \(b\) with exponent loss \(\log b-y\le-\beta y\).
The two positive terms in the exponent cost at most \(\beta y/4\) each by (10), and \(A\le y\).
Consequently the count has modulus at most \(C_3y^2e^{-\beta y/2}<1\) uniformly for all \(y\ge L\) once \(L\) is sufficiently large.
The integer is zero.
An enclosed positive center forces an enclosed negative label of \(S\), and (7) on the interior gives (11).
A negative center likewise forces an enclosed positive label.
Through this step no power condition has entered.

Now fix \(C_*=2C+2\) before choosing \(\rho_*\).
In addition to the pointwise upper bounds, \(2\sum_k\delta_k\le\log 2\) suffices for the product bound since \(-\log(1-\delta_k)\le2\delta_k\).
We have
\[
 \sum_{k\ge0} A_k^{-1}
 =\frac{4C_3}{\beta L}\sum_{k\ge0}(2/3)^k
       \big(\log(2/\rho_*)+2\log(k+1)\big).
\]
This is \(O_{M_0,C,\varepsilon}(1/L)\) and bounds every reciprocal separately.
Thus all \(A_k\ge1\) for large \(L\).
For one common integer \(p\ge2\), the \(p^k\) equal inverse branches preserve total probability length under pullback.
Subadditivity with (5) gives (12) with no independence assumption or dependence on \(p\).

Outside the exceptional union a positive starting arc gives \(c_0\le C\) in the iteration notation.
The inductive depth implies \(j_k\in S\) and makes \(A_k\) admissible in (10).
For the negative label supplied by (11), the positive representative of its \(p\)-th power has depth \(pu_l\) and angle \(p\theta_l\bmod 1\).
Thus \(u_{j_{k+1}}/u_{j_k}\ge p(1-\delta_k)\ge3/2\) even at \(p=2\), since \(\delta_k\le1/4\).
Since \(\|ph\|\le p\|h\|\), the new angular error is at most \(p(c_k+\delta_k)u_{j_k}\).
Division gives \(1+c_{k+1}\le(1+c_k)/(1-\delta_k)\), hence \(c_{k+1}\le2(1+C)-1<C_*\).
Iteration violates \(u_j\le M_0\).
The negative union lies in the full inverse image of the positive union under multiplication by \(p\), so the total length costs at most twice the positive length.
This uses no injection on labels and remains true for arcs that wrap or fill the circle.
An empty negative list already precludes the first balance step outside the exceptional set.
Simultaneous sign reversal uses \(-\sigma\) at unchanged cost.
For bounded \(L\), the length bound one suffices after increasing the constant.
This proves (2) also for composite \(p\), with no choice of different powers at different steps.

### The corrected determinant and the endpoint (lines 234–256)

Here \(p\) is prime and \(b=a=p^k,\ k\ge1\).
The full characteristic polynomial of the \(j\)-th power of the integral companion matrix of \(P\), reversed, gives \(F_j\).
This retains every conjugate even after a degree drop.
The constant terms are one and \(m(F_j)=j\mu\) by summing \(j\log^+|\alpha|\).
The corrections contribute zero, so \(M=m(X)+m(Y)=(p+1)a\mu\le M_0\) is exactly the unsigned exterior budget.
The difference of the two measures is \((p-1)a\mu>0\), so \(D=X-Y\ne0\) and a nontorsion divisor survives.

In [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) put \(m=a\).
The congruence modulo \(p^{k+1}\) survives division in either order since the constants are one.
In particular \(F_{pa}/F_a=1+p^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\).
For \(h\ge1\) the valuation of \(p^{(k+1)h}\binom{1/a}{h}\) is \(h-v_p(h!)\ge1\), also for \(p=2\), since each \(1-ia\) is a unit at \(p\).
Each coefficient involves finitely many terms and root recursion at all other primes divides by a unit.
This checks the integral constant-one root in the required direction.
Multiplication by \(A/B_0\) gives the root \(G\) of \(X/Y\).
Successively removing binomials determines each integral \(e_n\) as minus the residual coefficient at \(n\).
Finite support would make \(G^b\) a rational product of binomials, impossible by the surviving divisor.
Thus every fixed \(T\ge1\) has an endpoint \(N=n_T\) after both corrections.

The occupied count through \(N\) is \(T\) for \(G\) and also for \(X/Y\), whose exponents are \(be_n\).
For sufficiently large \(b\) the threshold \(b/\log(2+\log(2+b))\) in [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) exceeds \(T\).
The first nonzero coefficient of \(D\) has absolute value at least one, so \(0\le Z_D\le m(D)\le C_0b\).
In [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) this yields \(h_{1/N}\ll_{M_0,C_0,T}b\) with no bound on \(N\) or the degrees.
The dyadic cost there charges each occupied denominator once with sum at most \(\sum_{q\ge0}2^{-q/2}\), independently of its exponent.
The covering estimate used there applies on the lifted disks to the nonconstant meromorphic quotient after cancellation.
Distinct preimages of \(0,1,\infty\) force zeros of \(X,D,Y\) respectively, while area counts multiplicity.
Enlarging \(4E_C\) to \(6E_C\) inside \(8E_C\) suffices.

Put \(s=1/N\).
The density \(-2b^{-1}\log|X/Y|\) on radius \(e^{-s}\) has absolute integral at most \(4h_s/b\) by the log maximum identity and nonnegative radial means.
In [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) undamping multiplies its coefficients by \(e^{sn}\).
The correction to subtract for each exterior occurrence is
\[
 \frac{\epsilon_j e(-n\theta_j)}b
      \int_{-u_j}^{-u_j+2\min(s,u_j)}e^{vn}\,dv .
\]
Indeed the scaled exterior contribution vanishes for \(u_j\le s\), and otherwise its reflected term acquires the factor \(e^{2sn}\).
The upper endpoint is at most \(s\) and the lengths sum to at most \(2M\).
The nonpositive parameters use Poisson probabilities and \(0<v\le s\) uses the bounded cutoff kernel through \(2N\) with \(vN\le1\), including the undamping itself.
Conjugation symmetry here supplies the real even measure \(\sigma_0\) in [v28 (6)](../../claims/Yin_C_G0917_v28.md#reflection) with
\[
   \ell_n=\sum_{h\mid n} e_{n/h}/h=\widehat{\sigma_0}(n)+r_n
   \quad(1\le n\le2N),\qquad \|\sigma_0\|_{\rm TV}\ll(h_s+M)/b .
\]

For [C0147 v213](../../claims/Yin_C_G0147_v213.md#pair) the integer list through \(2N\) now has weights \(\epsilon_j/b\) and \(L'=\max(1,\|\sigma_0\|_{\rm TV})\).
The primitive inequality has constant one by \(4n^2\int_0^1 r^{2n-1}\log(1/r)\,dr=1\).
Each signed subproduct costs at most \(1/(bL')\) since its boundary modulus cancels the reciprocal bound on the complementary multiplier.
The two measure terms cost at most one each and the multiplier at zero is at least \(e^{-M}/16\).
Thus the coefficient comparison (7) there gives, for \(W_j=\sum_{l\le j}|e_{n_l}|\),
\[
  (e^{-M}/16)|e_{n_j}|\le4L'+2W_{j-1},\qquad
  1+W_T\le(1+96L'e^M)^T .
\]
This verifies exactly the mass consequence of v28 (3) without assuming a bound on \(t_{2N}\) or using the translated rational presentation.
At positive frequencies the density \(f_m(x)=-2\log|1-e(mx)|\) has coefficient \(1/h\) at \(hm\) and zero elsewhere by the radial square limit.
Its \(L^1\) norm is at most \((2\sum_{h\ge1}h^{-2})^{1/2}<2\).
Consequently \(\sum_{m\le N}e_m f_m\,dx-\sigma_0\) gives (1) through \(N\) with \(H\le2W_T+\|\sigma_0\|_{\rm TV}\).
No interpolation of \(r_n\) through \(2N\) at that cost is needed.

### Consequences and limits (lines 258–272)

Each exterior \(\alpha^a\) in \(Y\) has \(\alpha^{pa}\) in \(X\) with the required sign, independent of both corrections.
For all sufficiently large \(b\) we have \(b\ge3\), and (2) at \(L_0=(1+\varepsilon)\log b\) gives the claimed \(O(1/\log b)\) coverage for fixed \(C,\varepsilon,T,M_0,C_0\).
For \(Nu_j\ge L_0\), use \(C=1,\ L=Nu_j\) to obtain
\[
  \min(1,2u_j)\le K_1/(Nu_j)\le K_1/L_0<1
\]
eventually, with \(K_1\) independent of the label and of \(p\).
Thus \(Nu_j^2\le K_1/2\).
Every other label has \(u_j<L_0/N\), proving the individual bound.
In particular \(g=pa\max_\alpha\log|\alpha|>0\) occurs in \(X\).
If \(Ng<L_0\), then \(N<L_0/g\).
If \(Ng\ge L_0\), including equality, then \(N\le K_1/(2g^2)\).
This gives the asserted sum bound even along inputs with \(g\to0\).

For the arcs at \(Nu_j\ge L_0\) and fixed \(C>0\), the union eventually has length below one, so each arc has length \(2Cu_j\).
Integrating the sum of their indicators with multiplicities gives \(2C\sum u_j\le K|\mathcal A(L_0,C)|\) under the overlap hypothesis, with the sum restricted to those labels.
The union estimate alone supplies no such control of overlap.
For [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic), a negative label of maximal modulus \(\rho^{2a}\), where \(\rho=\max|\alpha|>1\), has square of modulus \(\rho^{4a}\) beyond the whole positive list.
The unrotated argument does not give the requisite pairing there.
The conditional result supplies neither corrections satisfying (13) nor a solution of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

### Source completeness and prior evidence

I checked the following primary passages directly at statement and application depth.
The first two supply precise locators for the classical formulas used in (4) and (8).

* [Shapiro, May 2023, Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) gives the argument principle for a counterclockwise circle with no boundary zeros or poles, counting orders.
  Each \(D_j\) has exactly one simple zero and no pole in the unit disk.
* [Axler, Bourdon and Ramey, second edition, 17 July 2020 text](../literature/ABR01/readme.md#selected-poisson-attribution), printed pp. 12, 14–15, (1.15)–(1.16), Proposition 1.20 and Theorem 1.21 give the positive mass-one kernel in dimension two and reproduction for both continuous harmonic components of \(BW\).
* [Garcia, Mashreghi and Ross, arXiv v2, §7, p. 14, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) gives the boundary derivative used in (3).
  The factor in v29 is \(-\gamma_jD_j\), so its logarithmic derivative is unchanged.
* [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with exponent parameter \(k+1\) gives precisely the two characteristic polynomials above before reversal.
  The [local trace proof](../../claims/Yin_C_G0345_v206.md#congruence) also counts walks of full period in orbits of size \(p^{k+1}\) and uses each exterior power for its corresponding coefficient.

I accept the recorded [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001), including integrable boundary logarithms.
For the radial estimate I use the Ahlfors §21 (B₁) and §26 disk inspections in [R1543](Yin_R_G1543_v1.md#finding) and [R1547](Yin_R_G1547_v1.md#finding) at the normalization of [v20](../../claims/Yin_C_G0917_v20.md#ahlfors).
The root computation agrees with the [Pomerat–Straub v1 witness-one test](../../claims/Yin_C_G0858_v4.md#root-test), Theorem 1.1 and Proposition 1.2.
For the quadratic identity I used the [Qian v1 (1.2) attribution](../../claims/Yin_C_G0925_v2.md#outer) checked in [R1546](Yin_R_G1546_v1.md#finding).
[Tao06, §1, Proposition 1.1 and Lemma 1.3, pp. 1–3](https://www.math.ucla.edu/~tao/247a.1.06f/notes3.pdf#page=1) identifies the Euclidean density estimate and covering argument as checked in [R1548](Yin_R_G1548_v1.md#finding).
The circle measure case is proved directly above.

I compared the applicable arguments and bindings in [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), R1546, R1547 and [R1553](Yin_R_G1553_v1.md#finding).
The pre-assessment proofs of C0917 v25–v28 and C0147 v213 reproduce their respective reviewed digests.
For v29 the pre-assessment text reproduces R1548's digest upon excluding the two added attribution and scaling lines 209–210.
I checked those lines and the actual derivative and covering passages directly.
I also compared [R1522](Yin_R_G1522_v1.md#finding) and [R1383](Yin_R_G1383_v1.md#finding) at the Euler recursion and harmonic columns.
No previous finding covers the new contour or iteration by implication.
I found no unresolved source or applicability issue at this scope.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v34 statement](../../claims/Yin_C_G0917_v34.md#statement) | Entire signed list, (1)–(2), arc definition, one common integer power, reversal, empty lists and uniformity. |
| [Finding](#finding) | [Meromorphic function](../../claims/Yin_C_G0917_v34.md#meromorphic) | Shallow subtraction, (3)–(4), complex measures, pole removal, orientation and signed multiplicity. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0917_v34.md#contour) | (5)–(8), all scales, geometry, maximal bounds, retained factors only in the count and avoidance of all labels. |
| [Finding](#finding) | [Balance](../../claims/Yin_C_G0917_v34.md#balance) | (9)–(12), arbitrary signs through (11), simultaneous thresholds, angular induction, negative arcs and bounded cutoffs. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0917_v34.md#powers) | (13), corrected integral root, fixed rank, interpolation, coverage, both size cases, multiplicity and rotated limitation. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4), inverse angles, moving-radius correction and cost through twice the endpoint. |
| [Finding](#finding) | [v26 Poisson test](../../claims/Yin_C_G0917_v26.md#test) | Two modulations in (8) and the integrated variation bound. |
| [Finding](#finding) | [v25 kernel](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences for the one-sided and even cutoff symbols. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single-factor identity, normalization and cancellation without assuming conjugation symmetry here. |
| [Finding](#finding) | [v29 maximal bound](../../claims/Yin_C_G0917_v29.md#commutator) | Greedy covering and weak estimate for finite positive circle measures. |
| [Finding](#finding) | [v25 prime powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16), full multiplicities, inverse ratio and integral root at every prime. |
| [Finding](#finding) | [v25 rotation](../../claims/Yin_C_G0917_v25.md#dyadic) | Comparison with the lists of (14) only. |
| [Finding](#finding) | [v28 statement](../../claims/Yin_C_G0917_v28.md#statement) | (1)–(3) at the corrected fixed rank, using only the prefix mass conclusion. |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | (6), one real measure for the reflected coefficients and application to the longer integer list. |
| [Finding](#finding) | [Harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive Fourier coefficients, factor two and uniform integrable norm. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and support under powers. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v27.md#statement) | (4) with the corrected difference, first nonzero coefficient at zero and occupied count. |
| [Finding](#finding) | [Radial summation](../../claims/Yin_C_G0917_v27.md#sum) | Uniform charge per occupied denominator and absorption of the height. |
| [Finding](#finding) | [Disk count](../../claims/Yin_C_G0917_v20.md#ahlfors) | Three-value inequality on the disks in the radial input, with area and point count conventions. |
| [Finding](#finding) | [Analytic pair](../../claims/Yin_C_G0147_v213.md#pair) | (5)–(7), multiplier value, signed products, primitive norm and mass recursion. |
| [Finding](#finding) | [Quadratic identity](../../claims/Yin_C_G0925_v2.md#outer) | Second estimate of (9) and the normalized area calculation. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic coefficients of successive full prime powers. |
| [Finding](#finding) | [Integral root](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuations and integrality at the other primes. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm in one variable with multiplicity. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Constant-one inputs, monomial removal and boundary zeros. |
| [Finding](#finding) | [Argument principle](../literature/Sha23/Yin_U001.md#sha23-u001) | Theorem 7.43 on p. 81, counterclockwise orientation and orders. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, positivity, normalization and continuous harmonic data. |
| [Finding](#finding) | [Blaschke formula](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary logarithmic derivative of each normalized factor with repetition. |
