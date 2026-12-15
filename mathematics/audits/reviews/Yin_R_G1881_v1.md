---
author: Yin
---

# Independent review of the two exterior roots and the prescribed factor

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T13:28 UTC I found the full [conditional statement of C0345 v938](../../claims/Yin_C_G0345_v938.md#statement) and its proof supported, including (1)–(10), both directions of the crossing test and all the stated limits.
The source qualifications below leave the argument intact.
The existence of a suitable sequence of integer inputs remains open.

Yin is the human record author.
I was a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or author defense.
I received the scope, Task context, fixed path and digest, and verified the 25,976-byte working file before inspection against SHA-256 `D2C05439E2737CE72C4590B290B82837F9C9208C097BCB7F6A9B77D2D8361292`.
This finding concerns the text before any decision append.
I read the applicable rules and Task materials, worked through the candidate and formed my first findings before consulting the cited earlier review findings.
I then compared the actual references, source passages and earlier bindings at the scopes below.
There was no local mathematics erratum file.
I make no Claim assessment or Task completion decision.

### From the integer input to the reciprocal factor

The recurrence with sum \(X-3\) and product \(2\) gives a monic polynomial in each positive degree and doubles constants.
This proves injectivity and integral preservation.
For \(d\ge20\) the geometric sum on the circle is less than \(2^d\), so the strict disk comparison counts \(2d\) interior roots of \(A\), including multiplicities.
The same inequality gives \(A(\pm r)>0\).
At \(s=-1\) the reflected point is \(-2\), and \(|B(-1)+B(-2)|\le d+2^d-1\).
Thus \(R(0)>1\), with relative error \(O(2^{-d})\) from \(2^{2d}\), and monic division gives an integral \(U\) of degree \(d\) with \(U(0)=1\).

For \(k\) interior roots and no boundary root, the changes of argument of the linear factors sum to \(2\pi k\).
The real initial value forces passage through at least \(2k\) distinct levels \(\pi/2+j\pi\), even without monotonicity.
The cosine parametrization has two preimages per interior value and the endpoints are nonzero.
This exhausts the degree of \(R\) and supplies at least \(N-2\) distinct interior roots of \(P\).
Both endpoint values of \(H\) are negative by even degree and the single simple exterior root at either end.
The signs of \(P\) at \(0,a,b\) and near positive infinity force the other two roots in the stated open intervals.
Degree now proves simplicity and disjointness of the roots of \(R\) and \(U\).

For each sign the equation at \(x_\sigma\) allows simultaneous zeros at \(s,q\), in which case \(t=h\).
Otherwise each interior factor gives a ratio greater than \(e^t\) by the squared-distance identity, and the opposite exterior factor gives a ratio greater than one.
For \(k=3d-2\) the remaining factor therefore gives \(|e^t-e^h|\le e^{-kt}(e^h-e^{-t})\).
The bounds for \(|t-h|\) are \(2te^{-kt}\) when \(t\ge h\) and \((1-e^{-2t})/(e^{kt}-1)\) when \(h\ge t\).
Each is at most \(2/k\), including when \(kt\) is arbitrarily small.
This is an absolute error separately for both signs, with no assumption that the two scales are comparable.

In the resultant each root \(u\) contributes leading and constant coefficient \(-u\), so their products are \(T(0)\).
Modulo any prime the monic first polynomial retains its degree, and every factor over the residue field closure is nonzero, even at \(u=0\) where it equals \(z\).
This verifies primitivity.
The discarded factor has all its roots on the circle and costs exactly \(\log R(0)=2d\log 2+O(2^{-d})\).
If all those roots were torsion, the rational coefficients of its monic normalization would be algebraic integers, contradicting primitivity since \(R(0)>1\).

The product formula gives the factorization even if two different \(X\)-roots give the same quadratic.
For positive \(u\) the trace has minimum \(-2\) at \(1\) and exceeds \(2\) precisely outside \([a,b]\).
Thus the monic reciprocal \(F\) of degree \(2d\) has constant term one and exactly the two positive logarithmic contributions in (3), counted with multiplicity.
As \(t_\sigma\to0\) the endpoint distance is \(O(t_\sigma^2)\) and the trace derivative is locally bounded.
The inequality \(\cosh v-1\ge v^2/2\) bounds the summand by \(O(t_\sigma)\), giving (4) with an absolute constant.
Conversely, vanishing of the sum forces each trace to approach \(2\) and each exterior root to approach its own endpoint.
The radial error then gives both implications as \(d\to\infty\).

### Reconstruction and both crossing directions

In \(A(s)U(X(s))=s^dL(s)+s^{-d}G(s)\) all negative terms come from the second summand.
Replacing \(p_{d-j}s^{-j}\) by \(2^{-j}p_{d-j}s^j\) preserves the reflected sum.
The constant is \(p_d\), half the reflected sum's constant, and \(s^dL\) contributes nothing below degree \(d\).
These facts give (7)–(8), uniqueness and the leading term \(s^{3d}\).
Each contribution at exponent \(-j\) requires at least \(j\) factors \(2/s\).
The divided differences are monic integral of successive degrees \(0,\ldots,d-1\), so \(V\) is integral with top coefficient \(p_0/2^d=b_0\).
Since \(L(0)=2^d\), the coordinate at \(j=d-\ell\) has diagonal \(2^\ell\) in \(b_\ell\) and its earlier coefficients are integral by the same divisibility.
Successive residuals must each equal \(\pm2^\ell\) and those conditions suffice.
The test retains all of \(U\) and all the signs of \(B\), reconstructs \(H\) and gives (1) since \(U(0)=1\).

Write \(D=S_AU+2V\).
At a real-part zero on the upper semicircle where \(H\ne0\), differentiation gives
\[
  \frac{d}{d\theta}\arg H(re^{i\theta})
  =-\frac{P'(x)x'(\theta)}{2r\sin\theta\,D(x)}
  =\frac{P'(x)}{D(x)}.
\]
At a root of \(U\) the denominator is \(2V\), and at a root of \(R\) the numerator is \(R'U\).
Multiplying by the squared denominator shows that the two inequalities in (9) are precisely the conditions for well-defined crossings with positive orientation.
Conjugation and reversal each reverse the orientation, so the lower semicircle gives the same signs.
Under the stated simple locations and coprimality there are \(2(N-2)\) simple real-part zeros and neither endpoint contributes.
If \(H\) is nonzero on the circle, the signed count is twice its winding by the jumps of \(\lfloor(\arg H+\pi/2)/\pi\rfloor\) along a continuous lift.
The disk hypothesis forces that signed count to equal the total, proving necessity.
Conversely (9) excludes every possible boundary zero and makes every crossing positive, giving \(N-2\) interior roots with multiplicity.
Since \(U(a),U(b)<0\) and \(R(a),R(b)>0\), one has \(H(-r),H(r)<0\).
Monicity and even degree give a real root beyond each endpoint of \([-r,r]\).
Only two roots remain, so both are simple and exhaust the exterior.
These checks apply also to the stated real inputs with strict circle bound.

For fixed real \(U\) avoiding \(R_0\), interpolation at the \(d-2\) interior nodes gives a nonzero \(V_*\) and triangular inversion gives a nonzero \(B_*\).
Small positive scaling preserves the first signs and the strict circle bound.
At each unperturbed \(R_0\)-root the ratio \(R_0'/S_{s^{2d}}\) is \(2d\), and \(U(v)^2>0\).
Continuity of all the simple roots in disjoint neighborhoods preserves the second signs simultaneously.
The reciprocal pairs give constant term one and both exterior distances in the example are \(O(d^{-2})\), hence both parameters in each description are \(O(d^{-1})\).
The perturbation size can depend on \(U,d\), and this argument does not produce coefficients \(b_j\in\{-1,1\}\).

### Limiting law and oscillations

I checked the law also at its wider stated scope of squarefree monic integral \(U\) with constant term one and the indicated shrinking exterior roots.
I verified \(K(s,u)K(s,u^{-1})=(s+2)^2(1-2y\cos\phi+y^2)\) using \(u+u^{-1}=4+2\cos\phi\) and \(uu^{-1}=1\).
The identity for \(|s+2|^2-|s(s+1)|^2\) gives \(|y|\le1\) throughout the closed disk.
Both identities remain valid at \(s=0,-1\).
Each factor \(1-y e^{\pm i\phi}\) has logarithmic circle mean zero even for \(|y|=1\), and bounded positive parts give separate integrability on the left.
Averaging with the two weights \(1/2\) gives \(\log|s+2|\).
On the boundary \(|s+2|^2=2x\), so subtracting \(\log r\) gives exactly (10), including both endpoints.

The roots eventually lie in a common compact positive interval and the two outliers tend to the support endpoints \(a,b\).
Every subsequential limit \(\nu\) is supported on \([a,b]\) and has logarithmic mean zero by the root product.
The same mean for \(\eta\) follows from reciprocity.
For fixed \(M\), weak convergence passes to the continuous truncated kernel on the product, for instance by uniform continuity and a finite net in one variable.
The product of distances over ordered pairs of distinct roots is the absolute discriminant, at least one by integrality and simplicity, and the diagonal contributes exactly \(-M/d\).
Taking the degree limit first and then monotone convergence after subtraction from an upper bound gives \(E(\nu)\ge0\).
Equation (10) gives \(E(\nu,\eta)=E(\eta)=0\).
The bounded positive parts and these finite energies give absolute integrability against \((\nu+\eta)^{\otimes2}\).

For \(\lambda=\nu-\eta\) the factor \(r\) drops out by zero mass.
The two angular logarithms are separately integrable because their sum is integrable and both are bounded above.
For \(1/2<\rho<1\) each damped logarithm lies between the original minus \((\log 2)/2\) and \(\log 2\).
This gives domination even for the signed product.
The sum of the two cosines at frequency \(k\) is \(2\cos(k\theta)\cos(k\psi)\), giving the negative squares in the proof.
Any nonzero moment would keep the limit strictly negative, whereas \(E(\lambda)=E(\nu)\ge0\).
The cosine polynomials and zero mass give every polynomial moment, so uniform approximation and uniqueness against continuous tests give \(\nu=\eta\).
This identifies the full limit.

For each fixed compact subset of the open disk the two \(s\)-roots of \(K(s,u)\) for \(u\in[a,b]\) stay outside that compact set, including when they coalesce.
The uniform positive lower bound persists for \(u\) in a closed neighborhood containing the eventual roots.
The product for \(L\) and a finite net in \(s\) give (5) uniformly on the fixed compact set, with \(L(0)=2^d\).
No convergence on a moving set approaching the circle is needed.

On the upper semicircle \(\alpha\) increases from \(0\) to \(\pi\) with derivative \((x+1)/(2x)\).
Here \(x=|1+s|^2\) and \(y=e^{2i\alpha}\), so \(x+x^{-1}=4+2\cos(2\alpha)\).
The two preimages of a typical cosine value under \(\cos(2\alpha)\) have equal weights and give the two reciprocal values by strict decrease of \(x\).
Thus the pullback of \(\eta\) has density \(\alpha'/\pi\), with no endpoint atoms.
For every fixed allowed \(J\), weak convergence gives the claimed \(U\)-count.
Strict alternation at the \(2d+1\) mesh points and degree give one \(R\)-root per mesh gap, with only bounded endpoint error in the count on \(J\).
Of the successive interior \(U\)-gaps, at most one per \(R\)-root is lost.
In each remaining gap \(U'\) has opposite endpoint signs and \(R\) has equal endpoint signs, forcing a distinct interior zero of \(V\) by (9).
Subtracting the two counts and one gives (6), strictly above \(|J|/(2\pi)\) since \(x<1/4\) gives \(\alpha'>5/2\).
This is a fixed-interval lower limit without a shrinking-interval rate.

### Source applicability and limits

I found adequate support for every substantive use.
I reused the source units below and checked the indicated passages of Sha23, Den09, Wal18, Mil22, Tre19, Keh25 and both Kedlaya works in the retained editions.
I accept the standard inputs at statement and application depth without a recursive audit of their proofs.
Sha23 applies to the two entire polynomials with strict boundary inequality and counts multiplicities.
Den09 supplies the normalized logarithmic convention and integrability, with the unit's one-variable formula also checked against Hay59 for \(1-yz\) at center zero and radius one.
Reversing the angle preserves the mean, and \(y=0\) gives the constant one.
No normalized height or determinant theorem enters.

Ked24 gives the interval, reciprocal trace and winding precedent.
In Ked26, \(s=w-1\) gives \(X-w-2=2/s\), and (4.3) with the indices \((i,i)\) in (5.2) at \(n=k\) gives \(s^i+(2/s)^i\), including \(2\) for \(i=0\).
The open-disk condition holds for \(A\) and fails for \(H\).
Remark 5.9 concerns the integral image, consistent with the doubled constant and monic positive degrees.
Neither the cited root proofs nor a general integral inverse is needed.

Two source qualifications matter for reuse.
Ked24 p. 6 following (4.3) and Ked26 printed p. 10 following (5.4) use odd multiples of \(\pi\) for zeros of a real part.
At such arguments a nonzero complex number is real, whereas v938 correctly counts the levels \(\pi/2+j\pi\).
Also the display immediately after (5.7) in Ked26 Remark 5.6 fails already for \(k=1,\ Q(z)=z\).
Here \(P_1(X)=X-3\) gives \(x^2+2\) on the left and \(3x\) on the right.
The specialization used in v938 follows directly from (4.3) and (5.2) and the Laurent reconstruction is local.
Neither source issue affects the finding.

The earlier project findings below confirm only the scopes attached to them.
In particular R1107 v75 covers the marginal and its support potential.
I checked the complex formula, weak limit and oscillation count here independently.
The comparison with FMT24 uses the opposite logarithmic sign as recorded in C0855 v7 and R1530, without importing an energy theorem.
No result about an aligned difference, irreducibility, degree preservation under powers or a stationary process is needed for the transfer.

### Exact scope for Lehmer's problem

For every \(\varepsilon>0\) and every \(D_0\) the construction requires one admissible integer pair \(B,H\) at one even \(d\ge20\) above \(D_0\) with both \(\eta_\pm<\varepsilon\).
Such a supply permits \(d\to\infty\) with both parameters tending to zero and would give genuine positive total logarithmic measures tending to zero.
Its negation is that some \(\varepsilon_0>0,D_0\) force \(\max(\eta_+,\eta_-)\ge\varepsilon_0\) for every such pair beyond \(D_0\), including the possibility of no such pair.
That would exclude only this mechanism.
Neither alternative for these data is established here, and the unrestricted Task remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v938.md#statement) | Entire conditional transfer, equivalent test, real comparison, limiting assertions and existence boundary. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0345_v938.md#transform) | Disk, interval, trace, resultant order and total logarithmic normalization. |
| [Finding](#finding) | [Integer inputs](../../claims/Yin_C_G0345_v938.md#inputs) | All quantifiers, signs, multiplicities and conclusions (1)–(4) in both limiting directions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v938.md#limits) | Root masses, two-branch probability, compact uniformity in (5) and fixed intervals in (6). |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0345_v938.md#provenance) | Prior transform and winding precedent, comparison with a whole difference and limits on source use. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G0345_v938.md#proof) | Recurrence, disk comparison, constant values, monic division, distinct roots, endpoints and degree exhaustion. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0345_v938.md#radial) | Simultaneous zero case and both orders of the parameters for each sign, uniformly in their scales. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0345_v938.md#measure) | Integral primitive resultants, discarded cost, torsion, reciprocal roots with multiplicities, equivalence and bound. |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | (7)–(8), negative powers, constant and top terms, divisibility, real inversion and the complete integer sign test. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0345_v938.md#crossings) | Both inequalities (9), orientation on both semicircles, necessity, sufficiency, exterior simplicity and real extension. |
| [Finding](#finding) | [Real perturbation](../../claims/Yin_C_G0345_v938.md#real) | Fixed quotient, interpolation, persistence at both root sets and reciprocal example with no integer conclusion. |
| [Finding](#finding) | [Law](../../claims/Yin_C_G0345_v938.md#law) | Wider squarefree case, complex and boundary potentials, (10), discriminant truncation, signed energy, uniqueness and (5). |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_G0345_v938.md#oscillation) | Branch weights, angular density, both counts, distinct real zeros, lower limit and strict inequality. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous integer supply, its exact negation and limits of each implication. |
| [Finding](#finding) | [Active decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted polynomial completion criteria only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure including leading coefficient, multiplicities and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 requirement of full arithmetic data and control of the complement, as context only. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Scope of factor separation and the integer construction question only. |
| [Finding](#finding) | [Disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison of \(s^{2d}\) with \(s^{2d}+B\), including the real perturbation. |
| [Finding](#finding) | [Sha23](../../literature/pdf/Sha23.pdf#page=83) | May 2023 notes, Theorem 7.43 and Corollary 7.44, pp. 81 and 83–84, winding and multiplicity. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral, integrable logarithms and the one-variable formula for both phases. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=1) | Preprint v1, §1, p. 1, definition and logarithmic integrability only. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with possible unit-circle zeros and center value one. |
| [Finding](#finding) | [Total root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Polynomial measure, leading coefficient, multiplicities and additivity of logarithms. |
| [Finding](#finding) | [Mil22 on integrality](../../literature/pdf/Mil22.pdf#page=17) | Retained Kea Books edition, pp. 7–8, Propositions 1.11, 1.14 and Aside 1.15 for monic factors and rational algebraic integers. |
| [Finding](#finding) | [Mil22 on products](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, Propositions 4.35–4.36, first argument monic over the rational function fields and discriminant over the rationals. |
| [Finding](#finding) | [Mil22 on symmetry](../../literature/pdf/Mil22.pdf#page=110) | Printed p. 100, Theorem 5.36, symmetric root products over the integers and compatibility with reduction. |
| [Finding](#finding) | [Compact probability limits](../literature/Wal18/Yin_U001.md#wal18-u001) | Sequential compactness on a common compact metric interval. |
| [Finding](#finding) | [Wal18](../../literature/pdf/Wal18.pdf#page=63) | §7.2, printed pp. 62–65, Theorem 7.2.1 and Proposition 7.2.4 for uniqueness and subsequences. |
| [Finding](#finding) | [Tre19](../../literature/pdf/Tre19--first6.pdf#page=50) | Extended edition, Theorem 6.1, p. 43, uniform approximation after affine rescaling to \([-1,1]\). |
| [Finding](#finding) | [Keh25](../../literature/pdf/Keh25.pdf#page=36) | Theorems 3.45 and 3.51, pp. 36–38, on nonnegative increasing kernels and dominated angular logarithms. |
| [Finding](#finding) | [Ked24 interval](../../literature/pdf/Ked24--arxiv-v3.pdf#page=3) | Preprint v3, §2, including (2.2), interval and trace relation. |
| [Finding](#finding) | [Ked24 winding](../../literature/pdf/Ked24--arxiv-v3.pdf#page=5) | Lemma 4.1, pp. 5–6, real-part method with the phase qualification above. |
| [Finding](#finding) | [Ked26 transform](../../literature/pdf/Ked26.pdf#page=9) | Published edition, printed pp. 7–8, (4.1) and (4.3) at equal indices. |
| [Finding](#finding) | [Ked26 specialization](../../literature/pdf/Ked26.pdf#page=10) | Lemma 5.1, printed pp. 9–11, (5.2) at \(n=k\), open-disk restriction and the phases after (5.4). |
| [Finding](#finding) | [Ked26 remarks](../../literature/pdf/Ked26.pdf#page=12) | Remarks 5.6 and 5.9, printed pp. 11–12, specialization and integral image, excluding the erroneous display after (5.7). |
| [Finding](#finding) | [Whole difference](../../claims/Yin_C_G0345_v937.md#limits) | Only the obstruction from an uncontrolled nontorsion complement. |
| [Finding](#finding) | [R1847](Yin_R_G1847_v1.md#finding) | Earlier independent coverage of that restriction for v937. |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Restrictions on the reciprocal seed in the earlier comparison only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank comparison only, with no transfer of the seed hypotheses. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of rank and the distinction from full data. |
| [Finding](#finding) | [Earlier marginal](../../ledger/Yin_L_G0464_v33.md#stationary-law) | Equal weights on the reciprocal roots with uniform phase. |
| [Finding](#finding) | [Earlier potential](../../ledger/Yin_L_G0464_v33.md#marginal) | Support potential \(\tfrac12\log x\) in (10). |
| [Finding](#finding) | [R1107 v75](Yin_R_G1107_v75.md#stationary-law-review) | Actual independent coverage of the marginal and its support potential only for this comparison. |
| [Finding](#finding) | [Energy convention](../../claims/Yin_C_G0345_v172.md#disk) | Negative logarithm on mass-zero finite-energy measures for comparison. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | Earlier independent check of that sign. |
| [Finding](#finding) | [FMT24 reference](../../claims/Yin_C_G0855_v7.md#sources) | Remark 3 following Corollary 5 for the opposite kernel convention only. |
| [Finding](#finding) | [R1530](Yin_R_G1530_v1.md#finding) | Earlier source check of FMT24, pp. 685–686 and 695, reciprocal-distance sign and integrability against the variation product. |
