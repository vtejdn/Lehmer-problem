---
author: Yin
---

# Independent review of integral trace multipliers and successive minima

## Finding

At 2026-12-29T06:25 UTC I found the full argument of [C966 v6](../../claims/Yin_C_G0966_v6.md#statement) valid at its stated scope, including (1)–(8), the volume and successive minimum limits and the conditional Salem comparison.
The unassessed candidate had SHA-256 `4C5E115AD720C60EEE7A95C2CDCB95C032AD956BF8A18B3106CCD10B22C9336C`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessments, prior findings, source records or project attribution links.
I received no development discussion or author defense.

### The initial determinant

The two power orbits have full size \(2g\), and their minimal polynomials have distinct positive measures \(2\mu\) and \(4\mu\).
The product \(S\) is squarefree with nonzero integral discriminant, and its real coefficients make \(|S|\) invariant under conjugation.
Its circle zeros form a finite set, so all the Gram matrices on independent families are positive definite.

Expanding the two Vandermonde determinants gives \(q!\) copies of the Gram determinant after relabeling.
Thus \(|\Delta|^2\,d\omega^{\otimes q}/q!\) is a probability measure and the first comparison is Cauchy–Schwarz for the product of the \(q\) weights.
In the enlarged Vandermonde the squared factor from pairs of roots is exactly \(|\operatorname{disc}S|\).
The other root contribution in the row bound is at most \(\exp(2(d+q-1)m(S))\), since the unit circle rows contribute no radial growth.
This gives (4) even with roots on the circle.

Reversal is a linear isometric involution since it sends \(f(z)\) to \(z^{2n}f(\bar z)\) on the circle.
Each pair of exchanged monomials contributes a factor two to the absolute basis determinant and a factor four to the Gram determinant.
The central monomial occurs once.
The positive block has the trace determinant by the unit triangular change of basis.
At step \(j\) in the negative block all earlier polynomials have degree below \(n+j\), so the remainder retains leading coefficient \(-1\).
Its logarithmic measure is nonnegative, and the geometric mean of its squared modulus times the weight is at least \(e^{m(S)}\).
This also handles boundary zeros by integrability.
The empty negative block for \(n=0\) has determinant one.
Consequently \(\det H\le 4^n D_q(|S|)\), and \(m(S)\le6\) gives (3) with absolute constants.

### Volume and individual lengths

The common monomial padding preserves both circle norms at every smaller degree.
For \(p=g+n+1\), reflection uses the central Taylor coefficient once and every earlier one twice.
The contraction for the unbranched factor in C966 v5 and the real symmetry of the matrices allow (4) there with the square root of the determinant in dimension \(n+1\).
The increase in log volume is at most \(p(p-1)L/4+p\log 2\), which gives (5) with the initial determinant estimate.

For a real nonzero multiplier of actual degree \(s\), the common lifted constant term is its leading coefficient.
A square \(Q_2Q_4\) over \(\mathbb C\) would lift to a square \(S\), and the negative Laurent tail gives \(\deg B<g+s\).
Thus the error is nonzero with order \(2(g+s)-\deg B\ge g+s+1\), even for constant \(B\).
The estimate on the other sheet applies without integrality, and the logarithm of the maximum is bounded above in mean by the logarithm of the integral of the sum.
This proves (6).
The orthogonal remainders in increasing degree are monic, so summing \((g+s+1)L/2\) for \(0\le s\le n\) gives (7).
After division by \(n^2\) both bounds for the log volume tend to \(L/4\) for fixed input.

### Successive minima

Positive measure, reciprocity and squarefreeness give a simple interior root, so the singleton estimate gives \(L>0\).
The integral leading coefficient then gives a degree bound in any fixed ball by (6).
In that finite-dimensional space the lattice is discrete, and the monomial basis supplies arbitrarily large independent families as the degree bound grows.
This proves attainment for each \(j\), with at least one degree \(\ge j-1\) needed for \(j\) independent polynomials.

In an orthonormal frame of the real span the lattice has rank \(r=n+1\) and covolume \(V_n\).
The unit ball contains the cube of side \(2/\sqrt r\), giving the restricted product bound \(r^{r/2}V_n\) by Minkowski's second theorem.
Removing the degree restriction can only decrease each minimum.
The sum of the individual lower bounds equals the right side of (7), leaving the difference \(g^2-g-2n-2\) of the two quadratic numerators in (8) and (7).

The last \(k\) indices for \(n=j+k-2\) begin at \(j\).
Their mean lower bound exceeds the one at \(j\) by \((k-1)L/4\), and the excesses at earlier indices are nonnegative.
For the chosen \(k\), \(g\le k\le g+j\) and \(k-1\le g+\sqrt{jT/L}\).
The term \(jT/k\) is at most \(T\) if the minimum selects \(j\) and at most \(\sqrt{jLT}\) otherwise.
This proves (2) also for \(j=1\).
For varying inputs, \(g=o(j)\) gives \(T=O(\log(2+j))\), so the three error terms divided by \(jL\) tend to zero under the stated second condition.
The fixed input limit follows since \(L>0\).

### Cost and comparisons

Retaining the degree restriction at \(n=g\) gives a vector in the required space since its first minimum is bounded by the geometric mean there.
The coefficient of \(L\) after division by \(g+1\) is \(g(2g+1)/(2g+2)\le g\).
The integral remainder has leading coefficient of modulus at least one.
The pointwise inequality \(2|B^\sharp|\le\max(|A^\sharp|^2,|S||U^\sharp|^2)\) on the circle and the second entry alone give the two lower bounds for \(h(U)\).
Thus the cost is at most \(3h(U)/2\le3\log\mathcal N(U)\).
The individual capacity bound with \(b\ge g+1\) gives the opposite inequality in (1), and finiteness at each cost guarantees both minima.
The search requires neither monicity nor a cyclotomic lift.

The opening winding comparison motivates the scale.
The sum over a separated list comes from C966 v5, whereas C966 v3 uses a maximum over single roots and a separate real root term.
For the upper bound every exterior logarithm of \(P\) contributes its square multiplied by \(4+16\) across the two disjoint power orbits.
The slit factor \(1/4\) gives \(L\le5E_2(P)\), hence the coefficient \(15\) in the cost.
For Salem inputs the two exterior depths are \(4\mu,2\mu\), and the radial lower bound uses \((\cosh(4\mu)-\cosh(2\mu))/2\ge3\mu^2\).
On shrinking strict records the degree estimate applies eventually with \(d=2g\).
It gives \(\mu^{-1}=O(\log^3(2g))\), so \(\log(2g)/(g\mu^2)=O(\log^7(2g)/g)\to0\).
This yields the conditional two-sided order and leaves the logarithmic error relevant for small \(gL\) in general.

### Evidence and limits

I checked the selected decisions and the relevant independent findings for the inputs below.
The mathematical bodies of C966 v1, v3, v4 and v5 ending in a single line feed before their assessment sections match their respective reviewed hashes.
I used the retained Den09 and Hen02 inspections for the normalized circle formula and Henk's preprint Theorem 1.3, respectively.
I did not reread the original publications, reprove the accepted inputs in full or perform formal verification.
The project links and the attribution in C966 v5 agree with the stated research setting.
I did not independently verify private proposal history.
This finding covers the intermediate Claim only and gives no decision on the existence of shrinking records or the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v6.md#origin) | Attribution, choice of weight and motivational comparison with winding. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0966_v6.md#statement) | Input hypotheses, absolute bounds, multiplier ranges, Euclidean norm and both regimes for the minima. |
| [Finding](#finding) | [Initial Gram matrix](../../claims/Yin_C_G0966_v6.md#gram) | All nonnegative degree bounds, weight comparison, discriminant, reversal, empty block and (3)–(4). |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0966_v6.md#volume) | Real span, shorter degrees, leading coefficient, (5)–(7) and the volume limit. |
| [Finding](#finding) | [Independent vectors](../../claims/Yin_C_G0966_v6.md#successive) | Attainment, restricted and unrestricted (8), excesses, rounding, uniform (2) and limits. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0966_v6.md#cost) | Degree at most \(g\), conversion to the two costs, (1), exterior square sum, Salem rate and limits of the method. |
| [Finding](#finding) | [Project setting](../../strategies/Yin_S_G0053.md#remainder) | Dated attribution to the remainder investigation only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Cited individual continuation and objective only. |
| [Finding](#finding) | [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted question and total logarithmic measure convention. |
| [Finding](#finding) | [Trace data](../../claims/Yin_C_G0966_v1.md#statement) | Full powers, distinct reciprocal factors, degree, integrality and necessary logarithmic cost. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0966_v1.md#trace) | Truncation, integral remainder, nonsquareness and order of contact for real coefficients. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0966_v1.md#wronskian) | Joint height and the elementary estimate (4). |
| [Finding](#finding) | [Height bounds](../../claims/Yin_C_G0966_v1.md#limits) | Both lower estimates including the leading coefficient and scope of the record comparison. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G0966_v3.md#statement) | Single-root maximum and real alternating sum as motivation only. |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0966_v3.md#consequences) | Lower bound for the logarithm of the degree on shrinking Salem records. |
| [Finding](#finding) | [Least cost](../../claims/Yin_C_G0966_v4.md#statement) | Unrestricted integral search, fixed-input finiteness and attainment. |
| [Finding](#finding) | [Finiteness](../../claims/Yin_C_G0966_v4.md#minimum) | Finiteness at the ceiling given by the constant multiplier and restriction to smaller degrees. |
| [Finding](#finding) | [Taylor estimate attribution](../../claims/Yin_C_G0966_v5.md#origin) | Division of the determinant calculation and the integral vector question. |
| [Finding](#finding) | [Capacity and cost](../../claims/Yin_C_G0966_v5.md#statement) | Winding condition, complex multiplier range and first inequality of (1). |
| [Finding](#finding) | [Branch factor](../../claims/Yin_C_G0966_v5.md#factor) | Interior root reciprocity, boundary zeros, real symmetry and choice of germ. |
| [Finding](#finding) | [Contact estimate](../../claims/Yin_C_G0966_v5.md#height) | Equation (2) for the actual unpadded leading coefficient and nonzero error. |
| [Finding](#finding) | [Subspace determinant](../../claims/Yin_C_G0966_v5.md#compression) | Contraction, real matrices and volume normalization in (3). |
| [Finding](#finding) | [Taylor section](../../claims/Yin_C_G0966_v5.md#padding) | Equation (4), common padding, monomial basis, reflection and real determinant ratio. |
| [Finding](#finding) | [Capacity comparisons](../../claims/Yin_C_G0966_v5.md#odd) | Singleton positivity, separated lists, radial upper bound and Salem lower bound. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict degree decreases, eventual reciprocity and degree preservation for every positive power. |
| [Finding](#finding) | [Degree growth](../../claims/Yin_C_G0933_v186.md#statement) | Equation (1) with degree twice the trace degree on a shrinking sequence. |
| [Finding](#finding) | [Circle formula](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral, natural logarithm, integrability and Jensen formula with unit circle zeros. |
| [Finding](#finding) | [Euclidean minima](../literature/Hen02/Yin_U001.md#minima) | Preprint pages 1–2, full rank in the real span, ball volume and the upper bound for the product. |
| [Finding](#finding) | [Henk's theorem](../literature/Hen02/Yin_U001.md#hen02-u001) | Full-dimensional compact symmetric convex body and covolume convention. |
| [Finding](#finding) | [Henk's edition](../literature/Hen02/readme.md#edition) | Author preprint v1 and page locators only. |
| [Finding](#finding) | [Trace decision](../../claims/Yin_C_G0966_v1.md#decision-cost) | Selected trace argument and cost bounds. |
| [Finding](#finding) | [R2592](Yin_R_G2592_v1.md#finding) | Independent coverage of the trace identity and height bounds. |
| [Finding](#finding) | [Winding decision](../../claims/Yin_C_G0966_v3.md#decision-winding) | Selected comparisons and conditional degree estimate. |
| [Finding](#finding) | [R2595](Yin_R_G2595_v1.md#finding) | Independent coverage of the comparisons and Salem record application. |
| [Finding](#finding) | [Minimum decision](../../claims/Yin_C_G0966_v4.md#decision-finite) | Selected finiteness and attainment assertions. |
| [Finding](#finding) | [R2596](Yin_R_G2596_v1.md#finding) | Independent coverage of the unrestricted search and attainment. |
| [Finding](#finding) | [Capacity decision](../../claims/Yin_C_G0966_v5.md#decision-capacity) | Selected cost, real volume and capacity bounds. |
| [Finding](#finding) | [R2597](Yin_R_G2597_v1.md#finding) | Independent coverage of the height, Taylor determinant and radial estimates. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected strict record descent only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict record hypotheses. |
| [Finding](#finding) | [Growth decision](../../claims/Yin_C_G0933_v186.md#decision-angular-moment-separation) | Selected degree inequality (1) only. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | Independent coverage of the shrinking sequence assumptions and (1). |
