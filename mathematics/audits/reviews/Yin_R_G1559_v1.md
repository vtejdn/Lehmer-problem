---
author: Yin
---

# Independent whole-proof review of the Taylor congruence and torus pole lemma

## Finding

**I recommend mathematical acceptance of [C0917 v37](../../claims/Yin_C_G0917_v37.md#statement) at its stated scope.**
All three conclusions, the failure for arbitrary set maps and the conditional test follow.
I found one source locator error in the Ronkin attribution, detailed below.
It affects no mathematical inference.
This finding makes no adoption or Task decision.

At 2026-12-12T23:24 UTC I completed this review as an independent Codex agent for Yin, the human record author.
I took no part in proposing, developing or repairing the proof and had no proposer discussion.
I read the fixed statement and full argument, checked the necessary torus argument directly and formed my findings before comparing the applicable source records and the normalization cited from R1523.
After this direct check I compared the [common-zero argument and bindings in R1558](Yin_R_G1558_v1.md#finding) for the same v36 digest.
They agree at the scope used here.
The reviewed v37 file has SHA-256 `08F0959F3CBD62D4190C4DB51BBEF29DE6A460974C7179AB27A896F782BDA8CD`.
The [v36 input](../../claims/Yin_C_G0917_v36.md#coprime) inspected has SHA-256 `8780F8E755BC8C3D3EFEFAE4F73FD8EC9776EC96E7FAD1D66650C124E444B234`.

### Phases, scales and the exact torus premise

For each finite support union including \(0\), eventual nonvanishing on its nonzero differences makes specialization injective there.
Every specialized exponent on either support is then nonnegative, and \(Q_i(0)\ne0\) forces the original term at \(0\) with coefficient \(w_0\ne0\).
The resulting \(Q_0\) can have several terms.
Homomorphy gives both the character \(\chi_i\) and additivity of the pointwise limit \(\lambda\).
The mean of \(\chi_i(\gamma)\) is eventually zero for each \(\gamma\ne0\).
The product of the stated nonnegative circle kernels has mass one and mass tending to zero off each neighborhood of the identity, so uniform continuity gives the claimed approximation and weak convergence.
Continuous minorants increasing to an open indicator give the required lower bound.
On compact \(s\)-sets the finite sums at the normalized exponents converge uniformly over *all* phases, including when frequencies coalesce.

Nothing requires \(R_i\to\infty\).
In fact on a bounded subsequence the integer images of a fixed basis are bounded, so a further subsequence has a constant homomorphism, necessarily injective by eventual nonvanishing.
This allows rank at most one on such a subsequence.
The argument also works without extracting by scale, including rank zero, where both restrictions are nonzero constants.

I checked [v36, lines 57–109](../../claims/Yin_C_G0917_v36.md#coprime) for \(A=P,\ B=Q\) and arbitrary real additive \(\lambda\).
For a nonzero holomorphic function in a complex product neighborhood, a positive-measure zero set on its product of circle arcs would imply identical vanishing by Fubini and successive one-variable identity theorems.
In particular evaluation at \(s=0\) discards identically zero restrictions and gives \(Q(\chi)\ne0\) almost everywhere.
Monomials have no restriction zeros.
Otherwise a primitive integral row separating each support extends to lattice coordinates, preserving Haar measure.
Removing the lowest powers of the last variable \(z\) gives primitive polynomials with unit leading and constant coefficients over the base Laurent ring.
This ring is factorial by polynomial factorization and inversion of variables, which only discards the inverted prime factors.
A common positive-degree factor over the fraction field would descend by Gauss's lemma and would survive inversion of \(z\).
The Sylvester determinant is thus nonzero since \(UA+VB=0\) with \(\deg_z U<\deg_z B,\ \deg_z V<\deg_z A\) forces \(U=V=0\) for the shifted coprime pair.
It stays nonzero as a Laurent polynomial after extending scalars to \(\mathbb C\), and no nonunit base factor divides a unit coefficient.

In any complex product chart one can therefore take \(y'\) with resultant nonzero there.
A common restriction zero requires vanishing of the resultant at \(y'e^{-\lambda' s}\), since evaluation at a common root annihilates the image of the Sylvester map.
The resulting entire function is nonzero at \(0\), so there are at most countably many possible \(s\).
Each excludes only finitely many last coordinates by the unit leading coefficient of \(B\).
This also covers constant resultant and vanishing flow directions.
The next step upgrades this density statement to a Haar measure assertion.
On a rational disk with \(B_\chi\) nonvanishing on its boundary, Rouché fixes the count \(n\) locally.
The contour integrals in v36 are holomorphic in the parameters and give the power sums of the values of \(A_y\) at those zeros, since a zero \(w\) of order \(j\) contributes residue \(jA_y(w)^k\) at power \(k\).
Newton's identities through \(n\) therefore give the holomorphic product, including collisions and the empty product.
It is nontrivial by the complex parameter choice and has a null zero set on the arcs.
Countable chart covers for countably many disks suffice for every isolated zero on the whole plane.
This verifies the simultaneous assertion without using either ordered-group conclusion of v36.

### Analytic bounds and compactness

Write \(S_P,S_Q\) for the sums of absolute coefficients and choose \(L_P,L_Q\) bounding \(|\nu_i(\gamma)|/R_i\) on the respective finite supports.
Put \(K_d=(L_P+L_Q)S_PS_Q\).
On the tail \(R_i/N_i\le1\) the bounds are
\[
 \|d_i\|_\infty\le K_d R_i/N_i,\qquad
 \|G_i\|_{H^1}\le K_G:=S_Q^2H+D(S_PS_Q+K_d).
\]
Indeed \(z\,d/dz\) multiplies each coefficient by its exponent.
Clearing (1) at \(0\) gives the displayed sign in \(G_i\) and vanishing through degree \(m_i-1\).
Both \(G_i\) and \(V_i=G_i/z^{m_i}\) extend holomorphically on the disk.
The positive Poisson kernel with parameter \(r/\rho\) reproduces the Taylor series from the larger circle with probability arclength, so both absolute means are nondecreasing.
Taking \(r\uparrow1\) for each fixed \(i\) gives equal norms, even with unbounded \(m_i\).

Consequently \(\mathbb E|E_i(v+it)|\le K_G e^{-v m_i/R_i}+DK_dR_i/N_i\), and \(\mathbb E|a_i(v+it)|\le H\), uniformly in \(t\).
For a compact \(J\), take a closed \(\eta\)-neighborhood \(J'\) inside the half-plane with \(v\ge v_*>0\).
The disk average bound and Tonelli give the same bounds for the expected suprema on \(J\) with \(v_*\) in place of \(v\) and multiplier \(\operatorname{area}(J')/(\pi\eta^2)\).
This uses the two rate limits separately.
At radius \(e^{-1/R_i}\), centered Jensen gives mean log modulus at least \(\log c\) for \(B_i\).
Circle zeros have integrable logarithms and zero Jensen weight.
Since \(\log(D/|b_i(1)|)\ge0\), the loss in (5) is at most \(\log(D/c)/\log(D/\delta)\), also when \(c=D\).
The local bound \(D\) gives subsequential compact convergence of \(b_i\) by Cauchy estimates and a dense diagonal selection, with holomorphic limit by Cauchy's formula.
The retained value at \(1\) ensures \(b\not\equiv0\).
No compactness of the meromorphic quotients or lower bound on \(b\) throughout \(J\) is used.

### Counts after cancellation and pole exclusion

For \(X_h>u\ge0\), finitely many disjoint disks about the positive-weight zeros suffice, with the sum of orders times disk minima still greater than \(u\).
Uniform boundary comparison gives lower semicontinuity in phase, including the convention of zero at identically vanishing restrictions.
The lifts make \(Y_{i,h}\) measurable.
One can take \(\epsilon_i\) to be the square root of the tail supremum of \(\mathbb E\sup_J|E_i|\) plus \(1/i\).
Markov's inequality then costs \(o(1)\).

Along retained angles converging in phase to a good character, choose the disks inside \(J\) after extracting \(b\), avoiding zeros of \(p_\chi\) throughout and zeros of \(b,q_\chi\) on the boundaries.
At an order \(k\) zero of \(q_\chi\), let \(\ell\) count the zeros of \(b\) in its disk.
The residual gives uniform convergence of \(q_i^2 a_i\) to \(bp_\chi q_\chi\) there.
All three strict boundary comparisons are valid for large \(i\), giving counts \(\ell,k,\ell+k\) for \(b_i,q_i,q_i^2a_i\).
Thus \(a_i\) has \(\ell-k\) zeros, which also forces \(\ell\ge k\) on such a sequence.
The sum of positive parts of the local order differences for \(b_i\) minus \(a_i\) is at least their sum \(k\).
This counts actual poles with multiplicity even if some zeros cancel or split.
The weighted sum remains strictly above \(u\).

A failure of eventual uniformity near that character would yield retained counterexamples with indices tending to infinity and phases converging to it, contradicting the extraction.
For fixed \(\delta\) the increasing open unions in v37 therefore give a lower limit of pole-tail probabilities at least the Haar tail minus the loss in (5).
Only a null set is missed by the coprimality argument.
Sending \(\delta\) to zero and integrating the nonnegative tails by Fatou proves both parts of (6), without independence of the angle tests.
Any isolated zero in \(U\), even at a character with common zeros, gives a positive-weight test in one rectangle and hence a nonempty open set of positive Haar measure.
This proves exclusion for every nonidentically zero restriction, with only that rectangle's witnesses and subsequence.

### Logarithms, projected zeros and the first moment

In positive rank the proposed first row with the remaining identity rows gives determinant one, and only finitely many integer choices fail to separate the support.
Thus on every circle slice the coefficient from \(0\) has modulus \(|w_0|\), even for \(Q_0\).
After a monomial shift, degrees are bounded by the fixed coordinate span \(d_0\).
Each coefficient has modulus at most \(2^{d_0} e^{m(T)}\) by root expansion, so the two bounds in lines 223–224 hold even at degree drops.
Subtracting the slice mean leaves at most \(d_0\) translated or reflected logarithms.
For \(1/2\le r\le1\) and \(|t|\le\pi\),
\[
  2t^2/\pi^2\le |1-re^{it}|^2\le4 .
\]
For \(r\le1/2\) the modulus lies between \(1/2\) and \(2\).
The resulting square integrals are uniformly bounded, including at a unit root.
Together with the bounded means this gives a common bound \(K_2\) on the integrals of the squared logarithms over \(K\).
Translation by the imaginary flow preserves Haar measure.
Truncation below at \(-L\) costs at most \(K_2/L\), so uniform convergence of the finite sums yields continuity at all finite \(v\ge0\) and the limit \(m(Q_0)\) at infinity.

Each pole \(a\ne0\) lifts with unchanged order because the derivative of \(z_i\) is nonzero.
Summing \(\psi(R_i(\theta-\arg a+2\pi k))\) over all integers and integrating in normalized angle partitions the real line with Jacobian \(1/(2\pi R_i)\).
This gives (7) even for several lifts in the test window.
For each fixed index the support selects only finitely many disk poles.
The full sum \(M_i\le\log(D/c)\) follows by monotone convergence of the Jensen weights for zeros of \(B_i\), which dominate the pole orders.

For (8), the outward normal of the punctured domain points into each hole, giving \(\partial_n\log|q_\chi|=-k/r+O(1)\) on the circle about a zero of order \(k\).
The boundary term \(-h\partial_n\log|q_\chi|\) contributes \(+2\pi k h(w)\), and the other term vanishes at rate \(O(r|\log r|)\).
The square bound permits Fubini against \(\Delta h\).
The \(t\)-derivative integrates to zero and \(\int\psi=1\), giving exactly the factor \(2\pi\) in (9), canceled by (7).
The equality holds without \(\phi\le v\), while that inequality controls the pole sum.
Open radial sets admit increasing continuous compact test approximations.
Restriction to compact intervals gives finite counts there with measurable endpoint masses by approximation, hence Borel measurability by the monotone class argument.
Smooth majorants in the equality give local finiteness of the averaged positive measure representing \(\mu''\).

For the two disjoint transition intervals the second derivatives are rescalings of \(2\sigma'+x\sigma''\) with opposite signs.
Their integrals are \(1,-1\) and each absolute integral is bounded by \(\int_1^2 |2\sigma'+x\sigma''|\,dx\).
Thus the endpoint errors tend to zero by the two continuity limits.
Monotone convergence on the measure side gives
\[
  0\le \int_{(0,\infty)} v\,d\mu''(v)
   =m(Q)-m(Q_0)\le\liminf_i M_i .
\]
This needs no derivative at zero or infinity and gives the stated corollary for \(m(Q_0)=0\).

### Boundary integral and final tests

For each factor the squared denominator modulus exceeds the squared numerator modulus by \((1-|a|^2)(1-|z|^2)\).
The denominator has mean log modulus zero and the numerator has mean \(\log\max(r,|a|)\), also for \(|a|=r\).
Thus \(1-|b_i|\le-\log|b_i|\) has expectation at most \(CR_i(v/R_i)=Cv\), including the empty product.
Dividing \(|b_i p_i q_i|\le |q_i|^2|a_i|+|E_i|\) by \(|q_i|^2+L^{-1}\) and bounding \(T_L\le L\) gives the two errors \(L\mathbb E|E_i|\) and \(LCv\).
At fixed \(L,v\) the continuous bounded test passes to Haar by uniform convergence in the phases.
The lower limit in \(i\) keeps the actual \(\liminf\|A_i\|_{H^1}\).
Sending \(v\downarrow0\) first removes \(LCv\) and then increasing \(L\) gives (3) by monotone convergence off the null set \(Q=0\).
Neither integral bound uses pole exclusion.

In the set-map example the two positive \(X\)-degree coefficient sums are \(2-2=0\) and \(1-2+1=0\), so all three constant witnesses work with \(D=c=H=1\).
The limiting zeros have real part \(\log|1-y|>0\) on a positive-measure set of \(y\), and Jensen in \(x\) gives the claimed strictly positive measure despite zero pole mass.
At \(y=e^{i\pi/3}\) one has \(|1-y|=1\), so the indicated \(x\) is on the circle.
The smooth inner factor vanishes there and is \(O(\rho)\) in angular distance \(\rho\), giving divergence by \(\int_0^\epsilon d\rho/\rho\).
Here every nonzero support difference has nonzero image, yet distinct terms at the same positive degree have the same image.

The rectangle event is the union of the stated arcs modulo \(2\pi\), with full coverage for a qualifying pole when \(T/R_i\ge\pi\).
Multiplicity affects (7) but cannot enlarge this union.
Each point off \(\Re s=1\) in the half-plane lies inside such a rectangle avoiding the line.
If the normalized arc lengths tend to zero for all these rectangles, pole exclusion places all right-half-plane zeros of nonidentically zero restrictions on that line.
This implies the required pole condition almost everywhere.
With \(m(Q_0)=0\) the strict bound on \(\liminf M_i\) transfers with constant one, and the additional finite Blaschke degree hypothesis gives finite boundary integral.
These are precisely the analytic inputs in [v36, assertion 2](../../claims/Yin_C_G0917_v36.md#statement).
That application still needs the invariant total order, positive integral separators, nondecreasing \(\lambda\), least exponent zero with coefficient \(\pm1\), and the stated integral binomial divisibility of \(Q_0\).
I have not reviewed the rest of v36 here.
The [unrotated powers](../../claims/Yin_C_G0917_v34.md#powers), [phase comparison](../../claims/Yin_C_G0345_v907.md#laws) and [radial comparison](../../claims/Yin_C_G0345_v774.md#jensen) supply context only.
This yields neither witnesses nor a uniform estimate from individual finiteness and does not settle the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source accuracy and limits of reliance

* **Locator correction, v37 line 208.**
  [PR04b, p. 482, (1)](../../literature/pdf/PR04b.pdf#page=2) is in **§2, Background**.
  Both v37 and the [linked source note](../literature/PR04b/readme.md#ronkin) say §1.
  The page, equation, attribution and normalized angular average are correct, since on the torus \(dz_j/z_j=i\,d\theta_j\).
  The convention is the only use of this reference.
  Correct the section number in both places when maintaining those locators.
* I checked [Den09, arXiv:0905.0604v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) for the Haar probability convention and the [source unit](../literature/Den09/Yin_U001.md#mahler-measure) for the polynomial formula.
  The latter follows factor by factor from [Hay59, Part I, §1.5, Lemma 1, p. 13](../../literature/pdf/Hay59--tifr17.pdf#page=17), including zero and unit roots.
  I accept the [centered corollary (1.2), §1.2, p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for the interior circles used here.
  Neither the height sentence in Den09 nor the defective general Poisson–Jensen display discussed in [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) is needed.
  [Smy71, §3, p. 171](../../literature/pdf/Smy71.pdf#page=3) illustrates the disk factors, with the general finite-product convention specified in [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-inner-products) and v37 itself.
* I checked and accept [Sha23, 14 May 2023, Corollary 7.44, pp. 83–84](../../literature/pdf/Sha23.pdf#page=83) with [Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) at the strict disk comparison and order convention used above.
  The same edition supplies the local Cauchy formula and estimate (6.26 and 6.30, pp. 50, 53), isolation and multiplicity (7.16 and 7.20, pp. 69, 71), the residue sum (7.26, p. 73) and Poisson kernel (9.15, p. 120, with \(2\pi\) absorbed into probability arclength here).
  The uniform density step agrees with [Tao10, proof of Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl), applied here by linearity to probability laws.
  For v36 I checked [Hun74, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) on primitive factors and factoriality, and [Mas12, Problem 7(a), p. 2](../../literature/pdf/Mas12.pdf#page=2) for the general Newton recurrence before its finite-field application.
  Division by the recurrence index is valid over \(\mathbb C\).
* I used [R1523's source check](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) only for the CE11 attribution of \(\Delta/(2\pi)\) (arXiv:math/0607743v2, §3, pp. 4–5).
  I checked (8) directly and did not consult the external article.
  This review accepts the indicated established inputs at statement and application level and includes no whole-source proof audits, proof-assistant verification or completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v37.md#statement) | All hypotheses and conclusions 1–3, including differing witnesses, multiplicities and bounded scales. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0917_v37.md#proof) | Entire proof through (3), all intermediate estimates and logical dependencies at the scopes below. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0917_v37.md#coprime) | Haar limit, compact convergence, null sets and simultaneous coprimality. |
| [Finding](#finding) | [Residual](../../claims/Yin_C_G0917_v37.md#residual) | Taylor clearing, Hardy means, uniform (4), compact suprema and Jensen loss (5). |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0917_v37.md#transfer) | Compact extraction, multiplicities after cancellation, open unions and both inequalities in (6). |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0917_v37.md#exclusion) | Every nonidentically zero restriction and rectangle-specific sequences. |
| [Finding](#finding) | [Logarithmic means](../../claims/Yin_C_G0917_v37.md#means) | Uniform square bound, imaginary translations, both endpoints and the PR04b locator error. |
| [Finding](#finding) | [Periodic lifts](../../claims/Yin_C_G0917_v37.md#lifts) | Full multiplicity, angular normalization (7) and total Jensen bound. |
| [Finding](#finding) | [First moment](../../claims/Yin_C_G0917_v37.md#mass) | Signs, Fubini, projected measure, (8)–(9), cutoffs and (2). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0917_v37.md#blaschke) | Degree cost, regularized quotient, ordered limits and (3). |
| [Finding](#finding) | [Set maps](../../claims/Yin_C_G0917_v37.md#maps) | All three failures without homomorphy. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0917_v37.md#scope) | Arc event, line restriction, strict measure threshold and remaining assumptions. |
| [Finding](#finding) | [C0917 v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Direct inspection of the full rational-pair premise including scalar extension, arbitrary additive flow and exceptional phases on the whole plane. |
| [Finding](#finding) | [C0917 v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Hypothesis match for assertion 2 only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, normalized Haar integral and polynomial formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with boundary zeros and nonzero center. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons counting orders in v37 and the v36 premise. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Finite Blaschke factor convention only. |
| [Finding](#finding) | [PR04b note](../literature/PR04b/readme.md#ronkin) | Normalization and corrected section reference only. |
| [Finding](#finding) | [R1523 source passage](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) | CE11 normalization attribution only. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#finding) | Subsequent comparison of the v36 coprimality argument and its reviewed scope. |
