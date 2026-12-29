---
author: Yin
---

# Reversal, propagation of radial heights and exceptional zeros

<a id="finding"></a>
## Independent review of the two cancelling pairs

At 2026-12-29T11:57 UTC I found the full statement and argument of [C974 v2](../../claims/Yin_C_G0974_v2.md#reversal) valid with the initial coefficient retained in the reflection.
I worked for Yin as an isolated Codex reviewer outside proof development.
I received the unassessed claim and checked its mathematics and the required input passages before reporting my initial findings.
I then inspected the selected input decisions, applicable prior findings and source evidence.
I received no proposer discussion, defense or earlier verdict on this claim.

The initial text had SHA-256 980D8D083F3E40BFF049C6B3C8726CB17EA717CF59E6EFD69DA2F17D9ACBC34F.
I flagged the missing scalar in the definition of \(O_i\) at line 216.
For \(f_i=c_i z^{a_i}P_i\) with \(P_i(0)=1\), the reflected polynomial \(P_i^\#\) alone has log mean \(m(f_i)-\log|c_i|\).
Even \(f_i=2\) would give \(e_i=-\log 2\) with that notation.
The stated boundary comparison and mean in the same argument use \(O_i=|c_i|P_i^\#\), which gives \(e_i=a_i y/N-\log|B_{P_i}|\ge0\).
I checked the coordinating agent's clarification at SHA-256 0674415013A66C198FA07080BF6FCA19BD83541BC84367D2CFBEDB58116EF40E and recovered the original digest by reversing just those two lines in memory.
This restores the scalar already used in (7) for bounded \(\mu\), leaving the hypotheses, estimates and proof unchanged.
My finding covers the full clarified text.

### Algebraic reduction and boundary height

Below the strict threshold, the leading and initial coefficients are units, and each monic irreducible factor has measure below \(\log\theta\).
Smyth's exclusions give exactly the separate factors \(z,z-1\).
Two reversal values force a proper zero sum by elimination over \(\mathbb Q(z)\).
With at least three values the elimination for any prescribed pair leaves two or three terms.
Equal exponents with opposite signs contribute a scalar \(2\) up to sign, allowed in the relation.
All remaining binomial and monomial multipliers have measure zero, so the common multiplicity conclusion for a triple before division applies.
For two terms it follows from proportionality.
Every noncyclotomic irreducible factor other than \(z\) would therefore divide all four entries, contrary to the gcd condition.
For positive measure, evaluation at \(1,-1\) thus forces a common positive sign and even exponent.
The extreme Laurent coefficients after shifting by \(-n\) give the asserted degree, including a constant, and the same symmetry for \(S\) gives \(q\le n\).

Cancellation gives the two contact orders exactly, and the gcds of the normalized entries are integral with unit constant.
The inequality \(\max(X,Y)|S|\le2XY\) and the two log maximum identities give the sign and factor of each term in (1).
Cancellation cannot increase either measure cost in C917 v96 (6), and the two degree ratios sum to \(B\).
For \(0<\mu\to0\) a root outside the unit circle survives in a quotient by an entry missing that root.
One can fix the ordered pair on a subsequence and use \(X=Y=1\) in v96 (3) with arbitrary auxiliary \(b\to\infty\).
The quotient is an integral germ, and the surviving residue and the unweighted measure hypothesis hold.
This contradicts bounded \(H\), hence also bounded \(B\).
For \(q-a\ge\delta q\), \(B\le4(1+1/\delta)n/q\) gives \(q=o(n)\).
For every partition into pairs the primitive sum appears in both triples with its content as a scalar, so below \(\epsilon-\mu\) the same multiplicity comparison would force zero total measure.

### Inner circles

The reflection at \(r_{2q}\) and the first Euler derivative estimate use only the analytic kernel and the two disk products after scaling.
The product \(B_F\) clears the simple poles even at repeated or shared roots.
At zero the contact order clears the remaining division by \(z^b\).
The kernel has integral norm at most \(2q\) after differentiation, and each differentiated disk product costs \(O(q)\).
Since \(q/2\le b\le q\), the denominator on \(r_q\) has modulus at least \(q/(2e)\).
The depth bound permits zeros on \(r_{2N}\), and taking the Poisson estimate from below still bounds the reciprocal on \(r_N\).
These are precisely the zero exclusion and reciprocal control needed in the alternative hypothesis.

The radial integration recovers the branch vanishing at zero with the factor \(r_N^b\).
Concavity applied to \(1+r_N^{-b}|\log F|\) yields the logarithmic term of (4), while the positive real part costs \(O(r_N^b J)\).
Each \(\log^+|E_F^{-1}|\) has integral \(\int\log^+|E_F|\,d\nu-s\), leaving \(-s\le0\) after including the numerator.
The nonzero integer constant term of \(S/z^q\) justifies this sign even at circle zeros.
The bound \(p(q-p)\ge q-1\) in v1 gives \(J\ll1+\log q\) for bounded measure.
The displayed range for \(N\) absorbs the exponential term.
On fixed disks with \(a=0\) the real-part coefficient bound starts at \(p\), giving (5) and the stated necessary bound on \(p\) by taking logarithms along an unbounded subsequence.

### Propagation and the order of the limits

The three independent rows have kernel spanned by the sum relation, so no single entry or pair can vanish through degree \(q\).
The radial estimate in v1 forces \(N\to\infty\) if \(H_N\to\infty\) with \(N\ge q\).
The reflected means, the integer initial terms and \(a_i\le N\) give (7) by bounding each positive part by \(h\) and recovering negative parts from the means.
The same calculation for \(v_{ij}\), using either pair and its order at most \(q\), proves (8).
Zeros give integrable logarithms and positive infinite values are allowed in the superharmonic differences.

The half of \(D_0\) with \(y\le1\) gives the absolute lower constant in (9).
Under the probability with density proportional to \(b\), the mass of \(b\le T\) is at most \(T/\mathbb E b\).
For each fixed rectangle the denominator in the two expected normalized integrals is \(\mathbb E b\), and their numerators are respectively \(O_{A,C}(H_N)\) and \(O_A(1+\mu)\).
Thus a failing set of mass above one half supplies the required translated subsequence.
Interior disk averages and the differentiated Poisson kernel give local uniform bounds and equicontinuity, hence locally uniform harmonic limits on a subsequence.
The normalized error tends to zero in area integral, so a strict unique maximum on a smaller disk would contradict the logarithmic separation bound \(\log 3\) from the sum relation.
Analyticity from the same Poisson expansion makes the complement of the finitely many proper equality sets dense.
With a single repeated group its value equals the maximum everywhere.
With two repeated groups the one containing index 1 has value zero, and the other gives \(U_i-\min(U_i,0)\) through the second row of (8).
In either case uniform convergence on the closed smaller rectangle and unit integral on \(D_0\) contradict failure of (10).

The half-disk lies in the translated rectangle since \(|x-t_I|\le A\).
On the support of the boundary data, \(A-s\ge23A/32\) and the denominator of the kernel without \(\pi\) is at most \(5A^2\) at the target.
The distance on the semicircle is at least \(98A\), giving the stated upper bound there.
After subtraction the boundary comparison on the diameter and arc gives (11) by the minimum principle.
The factor \(1/A\) is canceled by integrating over \(|I|\ge A/2\).
The center multiplicity in the strip is at most \(1/4\) in length, and the selected disks overlap at most twice per period for large \(N\).
Thus the mass in (12) sums to a fixed fraction of \(PH_N\) and the offsets cost \(O_C(A\delta PH_N)\).
Choosing \(\delta\) after fixing \(A,C\) leaves an absolute lower fraction in (6) for every fixed \(A\).
No uniform onset in \(A\) is needed.

For each fixed tuple \(H_N/(N/q)^\eta\) tends to zero at infinity, so its maximum on \(N\ge q\) exists.
Continuity also follows by factoring out the common gcd and applying the linear-factor mean formula to that factor.
Along a diverging sequence of maxima the doubling ratio is at most \(2^\eta\).
An unbounded ratio \(N/q\) would give a subsequence contradicting (6) with one sufficiently large fixed \(A\).
Once \(N/q\le C_0\), a fixed larger \(A\) bounds the maximum by a constant times \(1+H_q\).
With \(q\mu\le Q\), one can then make \(e^{-A/(2C_0)}\) arbitrarily small in (2) while retaining \(N/A\ge1\) eventually.
Monotonicity below \(q\) and the shift cost above \(q\) give (13) for all real \(M\ge1\).

### Exceptional points and the Fourier estimate

Under (14) the contradiction assumes \(H_q\to\infty\), hence \(q\to\infty\) by v1 and \(H_{2q}\ll H_q\) by the preceding growth estimate.
The radial version of (1) costs at most \(A\) for the common sum.
For \(1\le n<q/2\) the zero formal coefficient and the reflected linear-factor coefficient have exactly the difference in (16), including the sign of a pole.
Zeros on the comparison circle enter by integrable radial passage.
Inside that circle the total absolute log cost of the disk products is at most \(\sum d_\alpha u_\alpha\le\mu\).

The two Poisson modulations interpolate both signs with variation at most \(2u_\alpha e^{D u_\alpha}\) per occurrence.
The second-difference bound is linear in the fixed-support \(C^2\) norm and applies by convolution to complex measures.
At all needed endpoints \(D\le(2+kL)M\le\tau q\), so the nonexceptional costs are controlled by (14).
The constant term and the extra means of the interpolants cost \(O(\mu)\).
The initial inactive bands telescope separately for each point.
The active inverse powers cost \(O(\mu)\) since \(\sum_m D_m/m\le2\sum d_\alpha u_\alpha\) by geometric summation.

Multiplying (18) by \(n\) reduces it to the vanishing polynomial evaluated at each \(\gamma_\alpha^{Lm}\).
No separation or division by differences of roots occurs, even when powers coincide.
Modulation shifts the full coefficient list without increasing variation.
On each shifted band the inactive terms cost \(O_{k,L}(\mu)\), and the restored inverse powers cost \(O(D_m/m)\) by the smooth reciprocal multiplier.
On the positive band, away from zero, the cutoff times \(1+jLm/n\) costs \(O_k(1+L)\).
The coefficient bound in (18) sums to \(O_k(e^{-L})\) over active dyadic scales, since each \(Lm u_\alpha\) starts at or above \(L\) and doubles.
This proves (17) also for empty active lists, unbounded multiplicities and exceptional sets lacking conjugation symmetry.

The tail bounds sum to \(O(e^{-\rho/2})\) for \(\rho\ge1\).
For fixed \(L,k,\beta\) one has \(M/q>\tau/(2(2+kL))\) eventually.
Dividing by \(H_q\) and taking the sequence limit superior first removes the additive terms, then \(A\to\infty\) removes the tail, and finally \(L\to\infty\) proves (15).
This contradicts (6) at \(N=q\).
If the count in the final consequence stayed bounded on a subsequence, deletion and \(\beta=1/c\) would give \(C_1=1\) there.
The conclusion counts distinct points across the two quotients for each fixed \(c>0\).

### Wronskian and scope

The Laurent factorizations include \(T_0=2\) and give zero measure for every entry and the sum.
The chosen columns yield a pivot minor of modulus one at \(0,1,m-2\).
The unit-constant gcd preserves this minor and all pivot orders, and its cube contributes zero radial log mean.
Its reciprocal symmetry preserves the common multiplier, whose sign and parity follow after division from the gcd condition.
In each two-column minor the undifferentiated \(A,B\) terms cancel, reducing the maximal total derivative order on \(H_*\) by one.
The resulting upper bound \(O(m^2)\) matches the Jensen lower bound from \(q(q-1)\) at degree \(q+1\).
Here \(B\) in (1) is bounded by the degree ratios, and the zero-free normalized entries give bounded quotients on every fixed smaller disk by the real-part estimate.
The earlier example in v1 instead has top coefficient of modulus \(2q^3\) at degree \(3p+6q\).
The new example excludes the proposed uniform \(3\log q-O(1)\) bound over small inputs including zero measure.
It leaves the positive-measure restriction and the case of many deep points open.

### Inputs and limits of inspection

I checked the cited applications against the proved decisions and the relevant independent findings [R2619](Yin_R_G2619_v1.md#finding), [R2640](Yin_R_G2640_v1.md#finding), [R1649](Yin_R_G1649_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding), [R1661](Yin_R_G1661_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1648](Yin_R_G1648_v1.md#finding).
I relied on their coverage for the underlying results without recursively reviewing all preceding arguments.
I accept the recorded source evidence for the total measure convention, centered Jensen including boundary zeros, Smyth's strict threshold and disk Poisson reproduction at the scopes below.
I found no outstanding source issue for these uses.
I did not reopen the publications or review their original proofs.
This review covers the intermediate claim alone and makes no assessment of Task completion or of a construction from one polynomial.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0974_v2.md#reversal) | Minimality, both thresholds, all multiplier patterns, gcd, sign, parity and degree. |
| [Finding](#finding) | [Pair sums](../../claims/Yin_C_G0974_v2.md#pairs) | Both shifts, (1), divergence, degree consequence and every primitive pair sum. |
| [Finding](#finding) | [Inner circles](../../claims/Yin_C_G0974_v2.md#inner) | (2)–(5), both contacts, zero and reciprocal hypotheses, ranks and fixed disks. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_G0974_v2.md#propagation) | Full bounded-measure hypotheses, rank condition and fixed-\(A\) quantifiers in (6). |
| [Finding](#finding) | [Angular intervals](../../claims/Yin_C_G0974_v2.md#windows) | Initial scalar, (7)–(10), weighted selection, harmonic limits and both multiplicity patterns. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G0974_v2.md#combine) | (11)–(12), kernel constants, integration, periodic overlap and absorption. |
| [Finding](#finding) | [Bounded product](../../claims/Yin_C_G0974_v2.md#bounded) | Growth from (6), maximization and (13) for every positive exponent and all real scales. |
| [Finding](#finding) | [Exceptional points](../../claims/Yin_C_G0974_v2.md#exterior) | Replacement (14), both reduced divisors and the contradiction using (15). |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G0974_v2.md#frequencies) | (16)–(17), scaling, reflection cost, low frequencies and two-sided interpolation. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0974_v2.md#recurrence) | (18), all shifted bands, multiplicities, collisions and uniform summation. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0974_v2.md#tail) | Decay, ordered limits in (15) and divergence of the distinct point count. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0974_v2.md#example) | Every integer \(m\ge6\), gcd, ranks, both determinant bounds and scope of the obstruction. |
| [Finding](#finding) | [Three lines](../../claims/Yin_C_G0345_v1036.md#statement) | Full-support scalar relations, pre-division multiplicities and strict gap. |
| [Finding](#finding) | [Earlier radial estimate](../../claims/Yin_C_G0974_v1.md#test) | Rank and coefficient conventions, monotonicity and (1) at fixed and varying radii. |
| [Finding](#finding) | [Initial determinant](../../claims/Yin_C_G0974_v1.md#determinant) | Euler rows, omitted column, pivot minor and first coefficient (2). |
| [Finding](#finding) | [Fixed disks](../../claims/Yin_C_G0974_v1.md#fixed) | Real-part estimate (4), contact at \(p\) and cancelling pairs (7). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0974_v1.md#shifts) | Equal positive orders with opposite signs and cancellation through order \(q-1\). |
| [Finding](#finding) | [Earlier example](../../claims/Yin_C_G0974_v1.md#loss) | First family only, top degree, coefficient and mean after gcd division. |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G0917_v96.md#statement) | First conclusion of (3) with empty main lists, two unit weights of opposite sign and a surviving residue. |
| [Finding](#finding) | [Boundary logarithm](../../claims/Yin_C_G0917_v96.md#boundary) | Infinite support and the first divergence for the integral quotient. |
| [Finding](#finding) | [Contact bound](../../claims/Yin_C_G0917_v96.md#contact) | (6) for reduced constant-one factors, both costs and both contact orders. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Scaled products, center, multiplicities, reflected modulus and zero-free disk. |
| [Finding](#finding) | [Poisson extension](../../claims/Yin_C_G0917_v86.md#outer) | Kernel bound and passage at boundary zeros for reflected logs. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0917_v100.md#dilation) | First derivative before logarithmic averaging with radius ratio \(e^{-1/(2q)}\). |
| [Finding](#finding) | [Fourier identity](../../claims/Yin_C_G0917_v26.md#reflection) | Signed coefficient formula (2) after scaling, with root order one. |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences for smooth symbols and convolution with finite measures. |
| [Finding](#finding) | [Shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Per-point modulation calculation in (3) on both frequency signs. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and linear factors. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic irreducible factors, excluded roots and strict product threshold. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after monomial removal, multiplicities and zeros on the circle. |
| [Finding](#finding) | [Disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Reproduction on interior closed disks and differentiation away from the boundary. |
