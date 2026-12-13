---
author: Yin
---

# Independent review of the finite coefficient tests in G0345 v907

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T19:23 UTC I found the [fixed candidate](../../claims/Yin_C_G0345_v907.md#statement), lines 1–263, SHA256 `76BDB3534B08A76CB4F7404CF4B4DE61FFDE2C4506A94C354A2C0AC13FBCDD0C`, mathematically valid.
I recommend acceptance of the boundedness assertion and both contraction tests, including their simultaneous finite scope.
The auxiliary variable on line 229 takes values in the **closed** unit disk, as detailed below.
I found no unresolved mathematical premise and made no adoption decision.

I was a separate Codex reviewer for Sheng Yin, outside development and repair, with the fixed text, review instructions and no proposer discussion.
I checked the arguments and formed my findings before consulting the findings in [R1473](Yin_R_G1473_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1504](Yin_R_G1504_v1.md#finding) and [R1505](Yin_R_G1505_v1.md#finding).
The v905 file already included its assessment.
I compared the prior findings for the denominator, fixed forms, covering and radial arguments and used their source inspections at the scopes below.
I checked the extensions to \(n=3,4,5,6\) directly.
The separate review of v906 concerns its own conclusion.

### Exact inputs and small orders

Since \(A(0)=1\) and \(u=\pm1\), formal division gives integral coefficients and
\[
 B-u z^b A=uc\,z^J+O(z^{J+1}),\qquad k/J\longrightarrow1-\beta.
\]
Thus the discrepancy in [v906 (3)](../../claims/Yin_C_G0345_v906.md#models) is \(uc\).
Each pencil member has constant term one, and its individual Jensen budget is at most \(\mu\), including when \(\mu=0\).
No support congruence, growing-order estimate or substitution is required.

For [v905](../../claims/Yin_C_G0345_v905.md#cover), sending one puncture to infinity leaves at least two omitted finite values, excluding a plane cover by Picard.
Compactness excludes a sphere cover.
Uniformization gives the disk, with local inverse charts also over infinity.
The lift fixing zero is injective, commutes with conjugation and rotations by uniqueness, and increases to one on the real radius by local univalence and omission.
A peripheral loop has winding one after moving another puncture to infinity.
Its deck generator acts freely and cannot be hyperbolic, since the map to the resulting annulus would extend across the puncture with nonzero value and winding zero.
The translation quotient gives a punctured disk and a simple zero by winding.
Taking a logarithm gives the asserted germ and derivative of order \(1/(r\log^2(1/r))\) at distance \(r\) on the inward sector.

In \(x=z^n\) the root germs at zero and infinity give double coefficients \((1-q^2)/2\) and the logarithmic germ at one gives \(1/2\).
Single-valuedness leaves at most simple poles in the remainders.
The hypergeometric recursion at exponents \(d=0,q\) has successive ratio
\[
 \frac{(j+d-1/2)(j+d-1/2-q)}{(j+d)(j+d-q)}.
\]
It matches \(H_-\) and \(x^q H_+\), and \(x^q H_+/H_-\) has Schwarzian
\[
 \frac{1-q^2}{2x^2}+\frac1{2(1-x)^2}+\frac1{2x(1-x)} .
\]
This has the required infinity expansion, so the possible difference, with only simple poles at zero and one and decay \(O(x^{-3})\), vanishes.
The remaining Möbius map fixes zero and commutes with the nontrivial root rotation, hence is scalar.
For \(I_\pm\) the unnormalized integrals, \(1/2-q\ge1/6\) ensures convergence at zero.
Their difference stays bounded at \(1^-\) while both diverge, and \(I_-\) has positive real part off the cut.
Normalization gives \(\psi=I_+/I_-\) and \(a=I_+(0)/I_-(0)=1/R\) with the beta factors of v905.
In particular \(0<a<1\) by the weight \(t^{2q}\).
Duplication and the log gamma expansion also give the stated positive odd coefficients \(2(2^j-2)\zeta(j)/j\) for odd \(j\ge3\), with linear term \(4q\log2\) and \(2q\le2/3\).

For [v905 (5)](../../claims/Yin_C_G0345_v905.md#coefficients) the kernel phase has derivative \(\Im x/(2|1-tx|^2)>0\) in \(t\) for \(\Im x>0\).
Pairing with the increasing weight \(t^{2q}\) gives positive imaginary part for the ratio.
It lies in \((0,1)\) on the real interval below one.
The automorphism preserves the upper half-plane and the disk bound follows from Schwarz on \(\phi\).
The positive Poisson measure vanishes on the arc corresponding to \((-\infty,1)\) by continuous real boundary values there.
At finite points it is supported on \([1,\infty)\), and any mass at infinity contributes only to the linear coefficient among positive orders.
For each \(t\ge1\) the kernel coefficients \((1+t^2)t^{-j-1}\) are nonincreasing in \(j\ge1\) and bounded by two.
Differentiating at zero therefore gives the stated upper bound \(b_1=aq/(2(1-a^2)(1-q^2))\).
No numerical bound for \(n\ge7\) is used.

In [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay) the damping has real part before the minus sign at least \(\epsilon |w|^{3/2}\cos(3\pi/8)\) in either quadrant.
Thus \(e^{cw}H\) is bounded for \(0<c<\eta\).
Poisson reproduction to the right of \(\Re w=\epsilon\) bounds it by \(e^{c\epsilon}\|H\|_\infty\), giving the exact constant after the two limits.
For (7) the bounded extension of a lower term of shifted frequency \(h=\eta-t>0\) is \(e^{h(2\epsilon-\bar w)}\), giving the claimed cost.
Only (6) is needed for recovery.

### Radial loss and admissible limits

I checked [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) for two coordinates after removing the full common factor.
Any pair among three distinct forms has determinant of modulus at least \(2\sin(\pi/n)\).
In the contradiction argument the chosen mass \(M\) is at least half the target mass, and a bounded cover by disks of half the chosen radius controls the doubled mass by \(O(M)\).
On rescaling, the Green kernel is dominated on radius \(4/3\) by \(\log(4/|z-a|)\) with bounded area integral.
The circle interchange follows from the bounded positive logarithm and signed mean \(\log\max(R,|a|)\).
After division by \(M\) the envelope has bounded local \(L^1\) norm and each scalar potential error is \(o(1)\) there by its zero count.
The harmonic parts converge subsequentially to harmonic functions or locally uniformly to \(-\infty\) by the Poisson bounds.
Every pair has the same finite limiting maximum by norm equivalence and the integral bound.
At least two limits attain it at each point, so one pair agrees on an open set and hence throughout.
That pair's maximum is harmonic, contradicting normalized mass at least one against the cutoff.
Applying (A) at twice the radius and transferring the bounded logarithmic difference by a cutoff with bounded Laplacian integral gives the factor 16 in [v906 (5)](../../claims/Yin_C_G0345_v906.md#area).
Restoring the common factor adds its zeros within the counted budget.

The [common denominator](../../claims/Yin_C_G0147_v199.md#separation) works after either real dilation.
Interior zeros are reflected using \(|1-\bar\alpha z|^2-|z-\alpha|^2=(1-|\alpha|^2)(1-|z|^2)\).
Exterior factors have harmonic logarithms, and circle zeros give integrable logarithms by the square-summable radial log series.
Thus both quotients are contractions even with common boundary zeros.
At \(R_0=e^{-1/J}\) the model error has norm at most two and order \(J\), giving v906 (6).
Jensen for \(P_1\) gives the bound \(\log2+H_0\) in (7).

I obtain both radial estimates (4) as follows.

* Eventually there are no pencil zeros through \(7/8\), since each would cost at least \(\log(8/7)\).
  The fixed cover bounds mass through \(3/4\).
  The Harnack lower factor \(1/5\) for the two majorant differences at \(1/2\) bounds \((m_c+\log2)/5\) by the mean difference plus \(O_n(1)\).
  The difference is bounded by the mass times \(\log(3/2)\), controlling the central Jensen weight.
* The enlarged disks have depths between \(0.84t\) and \(2.16t\), with bounded overlap.
  Zeros pay the weighted counts and the constant on disks containing them in the enlargement at total cost \(O_n(\mu)\).
  The shallow contributing layers satisfy \(1/4\le Jt\le K\) and cost \(O_n(1+\log K)\).
  On the remaining zero-free enlargements the Harnack factors are \(15/17\) below on the disk and \(9/7\) above on its double.
  Each bad disk uses \(\gg t^2Jt\) of an area integral \(O(t(1+H_0))\), giving weighted cost \(O_n((1+H_0)/(Jt))\).
  On a good double disk,
  \[
    |g_A|\ge e^{-Jt/8}-e^{1-0.98Jt}.
  \]
  The ratio error and the difference from \(\log|A|\) are \(O(e^{-0.8Jt})\) for large \(K\), so the cutoff gives the same mass bound.
  The geometric sums allow absorption of \(O_n(H_0/K)\).
* With \(H_0\) bounded, Harnack through \(5/8\) costs at most \(11(\log2+H_0)\), and the error is at most \(2e(5/8)^J\).
  Thus \(A\) is zero-free there eventually and Jensen at \(5/8\) gives exponentially small weighted mass through \(1/2\), since the weight there is at least \(\log(5/4)\).
  At \(e^{-S/J}\) the remaining layers have \(Jt\ge S/4\) eventually for fixed large \(S\).
  This gives \(\limsup_i H_i^*(S)\ll_n 1/S\).

In the [rectangles](../../claims/Yin_C_G0345_v906.md#charts) each visible zero costs at least \(1/(JL)\) and excludes angular length at most \(2L/J\).
Taking \(L=\min(\sqrt J,\mu^{-1/4})\), with the second entry infinite at zero, gives loss \(O_n(\mu L^2)=o(1)\).
A hit of \(\xi\in\mu_n\) would force \(P_{\xi^{-1}}=0\) even at a cancelled point.
Montel on the expanding interiors gives spherical compactness, allowing constants.
For bounded sequence indices there are only finitely many continuously parametrized families after cancellation.
The phase torus is finite dimensional because integral prefixes of bounded length have bounded support size and only fixed polynomial products are needed.
Normalize the restricted laws on this compact metric closure and extract a weak limit.
Restoring the deleted mass changes bounded tests by \(o(1)\).

The further dyadic loss is at most \((\log2+H_0)S_0^{-1/2}/(1-2^{-1/2})\).
Fix a tail of the sequence and take the closure of the union of its good sets in the joint space.
Approximating the indicator of this closed set from above by continuous functions shows that its probability under the limit law is at least the upper limit of the corresponding input probabilities.
Intersect the decreasing closures and then take the union over arbitrarily large dyadic \(S_0\).
This gives full measure.
Every point of each intersection is realized by a converging sequence of good charts and phases from arbitrarily late inputs.
For each fixed dyadic \(d\ge S_0>4\), the disk about \(d\) of radius \(3d/4\) is eventually admissible.
Harnack gives \(W\le5\sqrt d\) on the interval \([d/2,3d/2]\), so on every fixed sufficiently far real interval eventually
\[
 |g_A(e^{ix-s/J})|\ge e^{-5\sqrt{2s}}-e^{1-s}.
\]
Dividing the model error \(2e^{1-s}\) by this lower bound gives the error in v907 (5) for every such limit.
It excludes constant infinity and constant punctures, and Hurwitz excludes individual puncture hits.
For (6) the refined numerator divided by the same denominator has norm at most \(1+\ell(H_{<l})\) and order at least \(b+l\).
After Schwarz and multiplication by \(e^{bs/J}\) its exponential factor is \(e^{(b+l)/J-sl/J}\).
Division by the displayed lower bound costs \(e^{O(\sqrt s)}\).
Passing to the limit first on fixed intervals proves (6) for the same charts, without asserting control on an entire growing ray for each input.

### Equivariance and the coefficient identity

Translation by \(it\) on functions corresponds exactly to \(x\mapsto x-t/J\).
For each fixed \(t\) the phase factors converge uniformly on the torus, and the translated compact set remains compact, so the full laws give (3).
Continuous products retain all stabilized phase identities.
For distinct original integers the circle integral of their phase quotient is zero at every input, hence zero in the limit regardless of coincident normalized orders.

Testing membership in the closed disk of radius \(1/2\) on a countable dense subset of the ray determines a measurable starting integer for the lift.
Along each segment the condition that a compact subsegment map into an evenly covered open set is open.
Rational subdivisions, a countable cover and countably many inverse sheets suffice, with the preceding endpoint determining the next sheet.
Thus evaluations are measurable, which suffices by compact exhaustion and dense evaluations.
Simple connectivity gives uniqueness with this normalization, including at poles of \(F\).

The ray rate of \(g\) is \(\beta\), so v905 (6) gives \(|g(w)|\le e^{-\beta\Re w}\).
Consequently \(U,Z\) are contractions.
The expansion of \(\phi\) and (5) give ray delay \(\theta=\min(n\beta,1-\beta)>0\) for \(U-a\), up to a subexponential factor, hence \(|Z(w)|\le e^{-\theta\Re w}\).
For each fixed shift, almost surely both charts are admissible.
The translated lift tends to zero by the half-plane bound, which identifies its sheet.
Since \(v'=e^{-i\beta t}v\), the normalizing factor becomes \(\bar v e^{\beta(w+it)}\).
Writing \(f_l(w)=\mathbb E(\overline{\eta_l}Z(w))\) therefore gives
\[
 f_l(w+it)=e^{-i\rho_l t}f_l(w).
\]
Bounded convergence gives continuity, and integrating on triangles under the expectation gives holomorphy by Morera.
Thus \(e^{\rho_l w}f_l(w)\) is constant, zero for \(\rho_l<0\) by boundedness and for \(\rho_l=0\) by decay.
No simultaneous exceptional-set assertion over uncountably many shifts is needed.

At \((0,1)\) the denominator of \(\Phi\) is \(1-a^2>0\) and \(\Phi(0,1)=0\).
Choose \(m\theta>\lambda\) before stabilizing the product indices.
The omitted terms have order at least \((m+1)\min(nb,k)>l\) eventually.
Thus (8) holds and \(Q\) has bounded length by submultiplicativity.
The bounded analytic difference \(g-\phi(v e^{-\beta w})\) has ray delay one by (5) and local analyticity.
It is bounded by \(2e^{-\Re w}\) by v905 (6).
Both lifts are uniformly small far out, so the bounded derivative of \(\pi\) gives \(|Y(s)-1|\ll_n e^{-(1-\beta)s}\).
There the inverse branch gives \(Z(s)=\Phi(v^n e^{-n\beta s},Y(s))\) exactly, proving the uniform remainder (9).

In the polynomial with \(E_l\) substituted, collect by original exponent before taking limits.
The terms outside \(Q_\infty\) all have limiting order at least \(\lambda\), even if some retained terms have order exactly \(\lambda\).
Equation (6) bounds the substitution error by \(e^{-\lambda s+O(\sqrt s)}\) up to a constant.
The analytic difference \(Z-Q_\infty\) has norm at most \(1+\sup_i\ell(Q)\), so v905 (6) at delay \(\lambda\) gives (10) with this uniform constant.
This is what allows division by \(e^{-\lambda s}\) later.

At fixed large \(s\), put \(r=e^{-s/J}\).
The contraction \(C_i^m\) has mean \(e^{-mH_i^*(s)}\), so
\[
 \|C_i^m-1\|_2^2\le2(1-e^{-mH_i^*(s)})\le2mH_i^*(s).
\]
Since \(D_i\) vanishes to order \(b\), \(\|D_i/z^b\|_\infty\le1\).
Every exponent of \(H(rz)\) in \(\Pi\) is at most \(m\), so the multiplier clears all poles and \(r^{-b}\le e^s\) suffices for an input-independent bound at this \(s\).
The bounded analytic factors have \(L^2\) boundary values by square summability of their Taylor coefficients on increasing circles.
Along a common radial subsequence they converge almost everywhere, preserving the bounded products and the ratio identity away from null sets.
The Fourier coefficient of the cleared expression is therefore its Taylor coefficient.
Subtracting the entire prefix makes the lower coefficients vanish before multiplication, giving precisely
\[
 \mathbb E(\overline{\eta_l}T_i)=r^l [z^l]V\,e^{-mH_i^*(s)} .
\]
The factors \(r^l\) and \(e^{-mH_i^*(s)}\) are bounded away from zero eventually by \(l/J\to\lambda\) and (11).
This bounds \([z^l]V\), and \(\partial_y\Phi(0,1)=a/(1-a^2)\) multiplies the sole occurrence of \([z^l]H\).
All other contributions are bounded by the prefix length and fixed polynomial.
Integrality and the finitely many possible patterns of coincident exponents now allow both coefficients to stabilize.
An unbounded subsequence would contradict the same argument on a subsequence diverging in modulus.

**Boundary convention on line 229.**
Use \(\overline{\mathbb D}\) for the auxiliary compact factor.
In fact \(|C_i|=1/\max(1,|F_x(s)|)\) almost everywhere by the boundary modulus of the common denominator.
This is continuous on the sphere with value zero at infinity.
For sufficiently large fixed \(s\), \(|F(s)|<1\) uniformly on the full-measure family by the lift bound and continuity of \(\pi\) at zero.
Hence \(|C_*|=1\) almost surely.
An open-disk interpretation of “disk-valued” would be false.
Every use here is valid with the closed disk.

Now \(H(rz)=\overline{v_x}e^{bs/J}F_x(s)\) and \((-u)^n(rz)^{nb}=v_x^n e^{-nbs/J}\).
A continuous cutoff equal to one on a disk strictly containing the limiting values and vanishing near infinity discards probability \(o_i(1)\).
The cleared bound controls the discarded integral at fixed \(s\), regardless of poles.
Thus (12) passes to the auxiliary law, with \(\mathbb E C_*^m=\lim_i e^{-mH_i^*(s)}=1+O(1/s)\) along that extraction.
By (9)–(11) the error from replacing \(C_*^m\) by one is bounded by
\[
 \|C_*^m-1\|_2\,\|\Pi(\xi,Y)-Q_\infty\|_2
       \ll s^{-1/2}e^{-\lambda s}.
\]
Replacing \(\Pi\) by \(\Phi\) then costs \(O(e^{-(m+1)\theta s})\).
Every original term of \(Q\) is strictly below \(l\), so (4) kills its correlation with \(\eta_l\) even at equal limiting order.
Consequently
\[
 |C_l-v_l|\ll s^{-1/2}+|v_l|/s+e^{-((m+1)\theta-\lambda)s}.
\]
The marginal and \(v_l\) are fixed before choosing \(s\).
The constants are independent of the auxiliary extraction, proving (13) on sending \(s\) to infinity.

### Compression and scope

Projection of \(Z(s)\) onto the orthonormal selected phases gives \(\sum_l |v_l|^2e^{-2\rho_l s}\le1\).
The matrix of compressed multiplication has entries
\(\mathbb E(\overline{\eta_{t_i}}\eta_{m_j}Z(s))=f_{t_i-m_j}(s)\).
Each list is separately orthonormal, so the operator norm is at most one even with overlaps or repeated differences.
Negative and zero differences give zero, agreeing with the coefficient convention and \(V(0)=0\).
Letting \(s\downarrow0\) in these finite expressions gives (1) and (2) without boundary values of \(Z\).

For (2) the lower bound on normalized positive differences replaces convergence only.
The bounded earlier length is still required for each positive difference.
Bounded list sizes, \(O(J)\) indices and integrality allow simultaneous selection of signs, sizes, comparisons, coefficients and normalized limits for any finite list.
A violating subsequence for any test retains its violation under these selections, proving the upper limits.
The proof gives conditional tests at fixed \(n\ge3\) and \(0<\beta<1\).
It establishes neither a global disk continuation of \(V\) nor an exclusion at small orders or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

### Source completeness and review limits

The candidate names classical results without full locators.
I checked the following additional references and accept them at statement and applicability depth.

* [Walkden, Wal18 §7.2, Proposition 7.2.4](../../literature/pdf/Wal18.pdf#page=65), printed pp. 64–65, as in [Wal18-U001](../literature/Wal18/Yin_U001.md#wal18-u001), applies to the normalized probabilities on the compact metric closure, also after adjoining the closed disk.
* [Shapiro, Sha23 §6.7, Theorem 6.31](../../literature/pdf/Sha23.pdf#page=53), 14 May 2023, applies on each interior disk to the continuous average with vanishing triangle integrals.
* [Kehle, Keh25 §5.3, Lemma 5.20](../../literature/pdf/Keh25.pdf#page=54), May 2025, gives the finite projection inequality in its proof, with \(\langle e,f\rangle=\mathbb E(\bar e f)\) here.

I used [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) for the probability logarithmic mean and [Hay59 §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for zeros with multiplicity and zero boundary weight.
I accept the source checks in [R1503](Yin_R_G1503_v1.md#finding) and [R1505](Yin_R_G1505_v1.md#finding) for CE11 §3, Theorems 3.1–3.2 with \(\sigma=2dd^c\), ABR01 on the Poisson, Harnack and almost everywhere boundary formulas, Zal75 §5 and Ryzhik Theorem 8.30 on normality and omission.
The logarithmic envelopes extend subharmonically to neighborhoods of the closed disks, and near any putative finite puncture hit spherical convergence becomes ordinary local uniform convergence.
For uniformization, lifting, gamma identities and half-plane reproduction I used the precise sources in [R1504](Yin_R_G1504_v1.md#finding) and R1505 with the parameters checked above.
The current v905 correctly distinguishes KRS11 §§3 and 4.1.
Neither that comparison nor KR14 supplies the meromorphic estimate.
These locators cover the substantive uses I identified.
I did not re-audit the original works or perform proof-assistant verification.

I checked the required v906 arguments through the charts in the candidate with SHA256 `BA1B02FEECA32C87CD20674B1C5317AF31FDF56928E29B281C811BD1FD9609AB` and verified that the later assessment and source pointer to R1505 leave the original 301 lines unchanged.
I reread the applicable v904 passages in the file with SHA256 `B034B52DDF21B4CA55C3ED41CD2ABB2F52797A2204780CD5876D1F4281388F88` after its assessment appeared.
The v905 input has SHA256 `75EB9670C769F43195B807AB62C029E5CAC895F4B9E540AE520970169EC128DB`.
Only the indicated portions of the dependencies are covered here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v907.md#statement) | All hypotheses, small-order extensions, prefix boundedness, (1), (2) and simultaneous finite tests. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_G0345_v907.md#laws) | Stabilization, compactness, stationarity, orthogonality and every admissible limit in (3)–(6). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0345_v907.md#lift) | Measurability, sheet selection at poles and after translation, contraction, decay and (7). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0345_v907.md#recovery) | All of (8)–(13), including coincident rates, cleared coefficients, closed disk, cutoff and order of limits. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0345_v907.md#compression) | Scalar and matrix estimates with constant one, original differences and subsequences. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0345_v906.md#statement) | Hypothesis (2) and total logarithmic mean only. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0345_v906.md#models) | Monomial case of (3) and both estimates in (4) at fixed order at least three. |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G0345_v906.md#area) | (5)–(8), central weight, annuli, absorption and upper limit at fixed \(S\) in (4). |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0345_v906.md#charts) | Rectangle and dyadic losses, Harnack and (9)–(10) for \(0<\beta<1\). |
| [Finding](#finding) | [Cover parameters](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target and gamma normalization only. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0345_v905.md#cover) | Through (4) and positivity of the log series for every fixed order at least three. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0345_v905.md#coefficients) | Sign, monotonicity and first coefficient in (5) throughout the extended range. |
| [Finding](#finding) | [Decay](../../claims/Yin_C_G0345_v905.md#decay) | (6) with exact norm, also the stated extension of (7). |
| [Finding](#finding) | [Fixed forms](../../claims/Yin_C_G0345_v904.md#area) | (A) with three forms in two variables, including its compactness proof. |
| [Finding](#finding) | [Jensen](../../claims/Yin_C_G0345_v904.md#height) | Centered subharmonic identity (6) only. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization and normalization after dilation, including common circle zeros. |
