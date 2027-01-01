---
author: Yin
---

# Two close initial coefficients in odd degree and the measure of all critical values

## Finding

I found no mathematical gap in either uniform bound in (1) of Yin_C_G1022_v2.
The conclusion includes exclusion of zero measure for sufficiently small positive \(t\), with no restriction on the common divisors of the indices.
It concerns the full primitive reciprocal output in odd degree.
This intermediate review makes no Task decision and gives no bound for an individual factor.

I performed this initial independent review for Sheng Yin at 2027-01-01T03:49 UTC in a fresh isolated agent context with no role in developing the proof.
I formed my findings from the candidate, the mathematical portions of its cited inputs and my own calculations before checking assessment availability and the cited source evidence.
I used no proposer discussion, defense or earlier review conclusion.
I checked the required arguments of the concurrently reviewed v1 directly and made no assumption about its other results.
The working candidate had SHA-256 `EF2B8A9138B1F97AB70D89FA1B890F75978627521E62E2DB7523E7F40744EEE5`.
The initial v1 file had SHA-256 `85D8BEBE01FD08AD1C18738F324DD03F168F44C4ADDD442034DB4D852426655C`.
After forming my findings I checked the appended v1 decision and verified that the original 27,928 bytes still matched that digest.

### Output and simultaneous coefficients

For each prime the primitive \(F'/b\) remains nonzero after reduction, even when its degree drops.
Over the rational function field in \(Y\) its roots are algebraic over the constant field, so it is a unit modulo \(F-Y\).
The multiplication determinant is therefore primitive, and the factorization over the derivative roots gives leading coefficient \((n/b)^n\) after choosing the positive sign.
Each reciprocal quadratic has constant term one, so centered Jensen at radius one counts the larger modulus with boundary contribution zero and preserves all multiplicities.
This gives the stated total with natural logarithms and the leading term \(n\log(n/b)\).

Failure of either uniform bound gives a sequence of the indicated kind by shrinking both the cutoff and the proposed constant.
Here \(m\to\infty\) follows from \(e-d\ge1\), and \(d/m\to1\).
Both alternatives give \(\mu(F)m/n\to0\), which excludes \(b<n\) by the lower bound \(m\log 2\) for this ratio.
Thus \(F'/n\) is integral and expansion of \(XF'/(nF)\) gives \(jL_j\in\mathbb Z\) at every index.

In v1 the equation for \(U\) has simple roots throughout \(|1/w|<1/R\), since a collision off zero would put one critical contribution above the entire measure.
The branch with \(U(0)=1\) continues on the disk, and the \(n\) rotations exhaust each fiber by separation at infinity and local uniqueness.
The larger reciprocal root determines \(w^n\), giving injectivity even when \(R=1\).
For \(s>R\) this identifies the oriented level boundary and the bounded inner side used in the area identity.
Integration of \(\overline B\,dB/(2i)\) gives the integral of \(|B'|^2\) there for any polynomial \(B\), permitting multiplicities in its image.
Since \(\phi^h-T_h\) vanishes at infinity, the nonnegative part of \(T_h(\psi)\) is precisely \(w^h\).
For \(B=\sum u_hT_h\), angular orthogonality and \(s\downarrow R\) on finite sets of negative powers give (2) with input coordinates \(\sqrt h R^h u_h\).
Increasing the finite column sets gives the row bound.
The residue of \(w^k\,d(T_h(\psi))\) is \(-k c_{hk}\) in the coefficient convention of (3).
Under substitution the logarithmic differential preserves coefficient one and exact monomial differentials contribute zero.
The needed losses are \(h-r\) and \(k+r\), both below \(2n\).
For \(h\le d\) only \(r=h\) survives differentiation, including when \(T_d\) has a constant correction.

### Uniform control of the windows

At \(d,e\) a square of size at least four would force a limiting row cost of at least \(5/4\).
Hence both indices divide \(n\) and are odd, and \(n/m\to\infty\) follows from \(n\ge de/g\) and \(g\le e-d\).
In particular all subsequent uses at bounded multiples of \(m\) stay below \(2n\).
Oddness gives \(n\mid dA_{2d}\) and \(n\mid mA_{d+e}\), while \(mn/(de)=(m/g)(ng/(de))\) is integral even for growing \(g\).
The corrections \(-n/(2d)\) and \(-mn/(de)\) therefore place \(l,B\) in the two claimed discrete sets.
After bounding them by the row inequality, the squared distances to \(-3/4,-3/2\) force \(l=-1/2\) and \(B=-1\) or \(-2\).
The cost is \(47/64+o(1)\), leaving room for at most one intervening nonzero index with \(|jL_j|=1\), since \(h(j-h)/j^2\ge3/16-o(1)\) throughout \(e<j<2d\).

For every sum \(J=h+k<3d\) used in the windows the normalized entry is exactly
\[
 -\sqrt{hk}\,R^{-J}\left(L_J+\frac{k}{2}\sum_{p+q=J,\ p,q\ge d} L_pL_q\right).
\]
Here \(h/d=1/2+o(1)\) uniformly, \(h\le d\) and \(R^{-J}=1+o(1)\).
For a group of diameter \(D=o(M)\) the common columns number \(M-D\), and every selected row in these columns gives a sum within \(M+D\) of the group center.
The disjoint column sets thus see only the specified sums once their neighborhoods have been checked.
Testing on \(M^{-1/2}\xi^h\) gives \(M^{-1/2}\xi^{-k}(\sum_J b_J\xi^J+o(1))\) in each common column, so summing the squared moduli proves (5) for both applications.
The bounded number of terms makes the errors uniform in the phase, including phases chosen separately along the sequence.

Below \(2d\) the pair sum vanishes.
If \(f/d\to1\), the three signed halves exhaust the first neighborhood.
For unequal gaps the six nonconstant frequencies in the squared modulus of the unscaled sum are distinct even with common divisors, giving fourth moment \(9+6=15\) and second moment three.
For equal gaps the map to the gap power is onto the circle, and \(1+z\pm z^2\) reaches modulus at least \(\sqrt5\).
Both tests exceed the norm bound after division by two.
If \(f/d\to\lambda\in(1,2)\), its separate neighborhood contributes \((2\lambda-1)/(4\lambda^2)>0\) in addition to the aligned unit contribution at \(d,e\).
These neighborhoods stay below \(2d\) and contain no other possible support.

Consequently any remaining \(f\) approaches \(2d\) in relative scale.
Uniformly for \(J=2d+o(d)\), both summands in a contributing pair must be \(d+o(d)\), leaving only \(d,e\) as choices.
This also excludes an extra pair at \(2e\).
The half-integer \(eL_{2e}\) must equal \(-1/2\), since the next cost \(27/64\) exceeds the remaining \(17/64\) in the limit.
The remaining \(14/64\) allows at most one further index at relative distance tending to zero, with \(|JL_J|=1\).
After taking subsequences for the two nearest distances, one can take \(M\) of order \(\sqrt{dD'}\), where \(D'\) is the maximum of \(2(e-d)\) and the included extra distance if present.
All excluded distances then exceed \(2M\), and every nonlinear term is at one of the three listed sums.
With \(\xi^{e-d}=\alpha\beta\) the first group saturates (5).
Division by \(-\sqrt{3/4}\,\xi^{2d}\) turns the three prescribed terms into \(1/4,B+3/2,1/4\) up to \(o(1)\), since the middle sign cancels and \(\xi^{2(e-d)}=1\).
The second group therefore has normalized sum \(B+2+o(1)\) plus a possible term of modulus \(1/2+o(1)\).
Such a term stays at distance at least \(1/2-o(1)\) from cancelling either possible sum.
Thus (5) forces its absence and \(B=-2\), proving all of (6).

### Degree, precision and the first differing index

The identity for \(A_{d+e}\) gives \(m\mid 2n\) since \(n^2/(de)=(n/d)(n/e)\).
The reduced odd integers \(d/g,e/g\) are coprime and each is coprime to their half sum \(m/g\).
Their product with \(m/g\) divides \(2n/g\), so
\[
  m/n\le 2g^2/(de)\le 8t^2/(1-t^2).
\]
Thus \(\mu(F)\to0\) also gives \(\mu(F)m/n=o(t^2)\).
In both cases \(R^{2h}=1+o(t^2)\) uniformly up to the largest test index.

The terms of degrees one and two in (8) give exactly (6), and \(JL^*_J\) is integral as a signed sum of squared binomial coefficients.
The \(d,e\) entry consumes \((e/d)(2d/m-1)^2R^{-4m}\to1\) of row \(d\).
Hence every remaining weighted entry is uniformly small, and \(k/d\) is bounded above and away from zero for \(k=J-d\) in the forcing interval.
This gives \(A(k,J)=o(1)\) uniformly.
For \(L^*\) the exponential coefficient vanishes identically outside the sums of \(d,e\).
The bands through degree six separate as \(t\to0\), and \(7d>6m+2a\) eventually, leaving only finitely many pairs to check uniformly.
Within a band the step \(e-d>0\) ensures uniqueness.
The constant term of the formal logarithm gives the two binomial factors by selecting the cancelling powers of \(z\).
The displayed factorization has constant part \(C+xy/C=1-x-y\) in \(z\), and both residual logarithms have strictly one-sided powers.
Thus the limit uses \(C^{r-1}\), whose degree \(r\) part vanishes because the transformed differential has only powers \(W^{r-1},W^{r-3}\) for \(r\ge3\).
At the first discrepancy the exponential difference is exactly \(k(L_J-L^*_J)\).
Its modulus would be at least \(k/J=1-d/J>1/2\) by integrality of both scaled coefficients, contradicting the two uniform estimates.
This includes every intervening zero and every \(J\) dividing \(n\).

### Quadratic form and exact arithmetic

The ten indices are distinct positive integers for small positive \(t\), including \(2a,4a\).
Losses totaling at most \(6m+2a\) use at most six copies of \(d,e\), so all comparisons reduce to a fixed finite set of affine functions.
Equality eventually requires equality of both parts, even for rational \(t\) with growing common divisors in \(m,a\).
For a total loss \(Id+Je\) the two diagonal multipliers therefore give \(s_\alpha^{2I}s_\beta^{2J}\), as required.
In the positive sign matrix the test vector cancels the radial factors and gives \(\sqrt{HK}\sqrt{k/h}=k/m\).
Subtracting its matrix pairing from its squared norm yields the plus sign in (10) by (3).
The opposite exponents contribute once with weight \(r/m\) in the original integer scale.
Positive exponents with zero constant part must be included.
The loss bounds give \(0\le b\le3\) and \(|c|\le10\) for the positive member, and differentiation with respect to the degree variable gives the stated recurrence.

I independently enumerated the 275 multisets of losses \((b,c)\) of total first index at most six, including the empty multiset.
For each multiset of size \(s\) I used \(H^s\), the product of the constant log coefficients divided by the multiplicity factorials, and the denominator correction
\[
  1-S_1t+(S_1^2+S_2)t^2/2,\qquad S_i=\sum (c/b)^i
\]
with repetitions.
I checked all 100 ordered entries through degree two by a second evaluation eliminating lower positive powers of \(\psi\).
Indeed the coefficient of \(w^r\) in \(\psi^h\) for \(r\ne0\) is \((h/r)[X^{-(h-r)}]\exp(-rL^*)\) at the needed losses by the same differential substitution.
Subtracting the positive lower coefficients times the corresponding \(T_r(\psi)\) recovers \(c_{hk}\) at \(w^{-k}\).
For a nonempty loss the factor \(r\) in the exponential expansion cancels the divisor, including for a divided exponent with zero constant part.
The resulting \((k/m)c_{hk}\) agreed with (3) and its transpose entrywise.

My rational calculation gave the diagonal triple \((80,302,1158)\) and the four triples
\[
 (0,0,1384/3),\quad(-56,-808,-2518),\quad
 (-6,1130,11050/3),\quad(-18,-624,-41776/15).
\]
I inspected the [J224 verifier](../../computations/programs/Yin_J_G0224/verify.py) and ran `python -I -B mathematics/computations/programs/Yin_J_G0224/verify.py` read-only with program SHA-256 `9784B9D59E2FAADFFC4760F5F8CC443B9F4B7835361A79AFD34F7973072960B9`.
Its successive factorial expansion gave the same rows and total \((0,0,-2/5)\).
Only the finite calculation uses these checks.
The fixed denominators have nonzero constant terms and the radial correction is \(o(t^2)\), so (10) would have right side \(-2t^2/5+o(t^2)<0\).
This contradiction rules out both sequences.

### Source scope

I checked the cited local source records for Den09 and Hay59 at the passages bound below.
I used their recorded edition and passage evidence without a fresh inspection of the original volumes.
The centered corollary and the boundary argument in Hay59 support the root sum deduced in the Den09 unit.
The Hay59 annular calculation supplies a comparison for the weights, and v1 supplies the polynomial integral directly.

One attribution remains to be verified.
For the normalized exterior map \(\psi(Rz)/R\), the polynomial parts are \(R^{-h}T_h(RX)\), so (2) has the strong Grunsky inequality form for Faber polynomial coefficients.
The supplied area comparison gives no precise source for this simultaneous inequality.
The responsible agent should check a matching statement and locator for attribution.
The local proof above and in the two claim bodies resolves the mathematical step independently of that citation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [V2 scope](../../claims/Yin_C_G1022_v2.md#origin) | I checked the distinction from the earlier restriction on a single mixed index. |
| [Finding](#finding) | [V2 statement](../../claims/Yin_C_G1022_v2.md#statement) | I checked both uniform quantifiers, the full output, zero measure and the two contradiction sequences. |
| [Finding](#finding) | [V2 coefficient matrix](../../claims/Yin_C_G1022_v2.md#operator) | I checked integrality, the simultaneous area bound and the residue formulas (2) through (4). |
| [Finding](#finding) | [V2 first row](../../claims/Yin_C_G1022_v2.md#first) | I checked the four contributions, divisibility and the uniform cost of intervening indices. |
| [Finding](#finding) | [V2 consecutive powers](../../claims/Yin_C_G1022_v2.md#windows) | I checked all sums on the simultaneous blocks, phase choices and the exclusion of extra support through (6). |
| [Finding](#finding) | [V2 degree scale](../../claims/Yin_C_G1022_v2.md#scale) | I checked the product divisibility and the precision of (7) for both sequences. |
| [Finding](#finding) | [V2 later coefficients](../../claims/Yin_C_G1022_v2.md#forcing) | I checked the uniform vanishing limit and the discrete first discrepancy through the full cutoff. |
| [Finding](#finding) | [V2 quadratic form](../../claims/Yin_C_G1022_v2.md#form) | I checked the signs, all ten indices, the norm pairing and the divided exponent calculation. |
| [Finding](#finding) | [V2 second order sign](../../claims/Yin_C_G1022_v2.md#sign) | I checked the recurrence, rational table, remainder and contradiction. |
| [Finding](#finding) | [V1 output](../../claims/Yin_C_G1022_v1.md#statement) | I checked the definitions of the primitive eliminant and reciprocal lift with all multiplicities. |
| [Finding](#finding) | [V1 content](../../claims/Yin_C_G1022_v1.md#content) | I checked primitivity after division by the derivative content, the root product and coefficient divisibility. |
| [Finding](#finding) | [V1 inverse branch](../../claims/Yin_C_G1022_v1.md#branch) | I checked continuation, normalization, exhaustion of fibers and injectivity on the open exterior. |
| [Finding](#finding) | [V1 weighted area](../../claims/Yin_C_G1022_v1.md#area) | I checked the oriented level boundary and identity (8) for arbitrary polynomial weights. |
| [Finding](#finding) | [V1 Laurent substitution](../../claims/Yin_C_G1022_v1.md#change) | I checked differential invariance and the first possible inverse correction at loss twice the degree. |
| [Finding](#finding) | [V1 four contributions](../../claims/Yin_C_G1022_v1.md#nearby) | I checked the expansion and the changed integrality argument needed for noncoprime indices. |
| [Finding](#finding) | [V1 mixed term](../../claims/Yin_C_G1022_v1.md#mixed) | I checked the earlier small common divisor hypothesis for comparison only. |
| [Finding](#finding) | [V1 decision](../../claims/Yin_C_G1022_v1.md#decision-critical-values) | I checked the later selection of the same input sections after forming my findings. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in the recorded preprint conventions. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and roots on the circle. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded Part I, section 1.2, formula (1.2) and boundary terms for the reciprocal quadratics. |
| [Finding](#finding) | [Hay59 area comparison](../literature/Hay59/readme.md#area) | I checked the recorded Part III, section 3.1, weights and the restriction on applying the annular formula to compositions. |
| [Finding](#finding) | [J224 finite problem](../../computations/programs/Yin_J_G0224/readme.md#statement) | I checked the ten inputs, positive exponent convention and loss cutoff against (10). |
| [Finding](#finding) | [J224 reproduction](../../computations/programs/Yin_J_G0224/readme.md#reproduction) | I compared the actual read-only output with the independent rational calculation for all six rows. |
