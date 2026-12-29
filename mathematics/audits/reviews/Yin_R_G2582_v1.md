---
author: Yin
---

# Independent review of integral Taylor series in a polynomial pencil

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-29T04:45 UTC I found the full [statement and proof of C965 v9](../../claims/Yin_C_G0965_v9.md#statement) mathematically valid.
I reviewed the text before assessment with SHA-256 22A7CAF7919D9D2A2DACBF3C018AAA2680B51E707F94BB058053FC0399B20393.
I was an isolated agent for Sheng Yin with no role in the development of this proof.
I formed and reported my initial finding from the assigned text and its mathematical inputs before consulting prior assessments, reviews or the background of the question.
I then checked the applicable decisions, review bindings, source evidence and comparisons.

The quadratic forms (3) and (4) of C965 v2 split into linear forms in the same pair, explaining the question in [S52](../../strategies/Yin_S_G0052.md#families).
The Task links give context only.
The test (3) holds for every fixed \(q\ge3\) and distinct finite limiting parameters under the stated integrality and prefix bounds, with no restriction on \(R\).
The conclusion about the integral germ requires \(R<\varphi\).
There is no assertion of a converse for small measures.

### Transfer to the lifted function

Since \(A(0)=1\), the order and leading coefficient of \(B\) agree with those of \(h\).
Cancellation preserves \(h\) and can only decrease each logarithmic mean after normalizing the divisor at zero.
Power substitution preserves the means and inserts zero coefficients between the original ones in both \(h\) and \(\psi(h)\).
Multiplying every tested index by \(d\) under \(z\mapsto z^d\) therefore treats bounded \(b\) as well.
The hypotheses of C965 v5 apply throughout, including when a puncture tends to infinity.
The body of v5 through the transfer agrees with the revision reviewed in R2578 after dropping the subsequent assessment and its separating blank line.
I used that independent coverage for the radial estimates and leading coefficient.

Bounded integral prefixes have a bounded number of occupied indices and finitely many coefficient patterns.
After fixing the truncation degree, all required sums and their comparisons can be stabilized together.
The method in C345 v907 applies here through the new argument with scale \(b\) and lift \(g\) itself.
Its theorem for roots of unity and an interior ratio of orders would not imply this test.

After rectangle deletion, a convergent normalization of a triple of punctures gives Montel compactness on successively larger rectangles.
For each fixed input coprimality gives continuity even at poles.
The finite torus preserves compactness, and restoring discarded mass \(o(1)\) leaves all bounded continuous tests unchanged.
For each fixed dyadic threshold the closed tail sets have limiting probability at least \(1-O(S_0^{-1/2})\).
One can obtain the closed-set inequality directly by approximating the indicator from above by \(\max(0,1-k\,\mathrm{dist}(\cdot,E))\) for the closed set \(E\).
Intersection over tails preserves the bound, and the union over arbitrarily large dyadic thresholds has full measure.
Hurwitz in a local chart and the ray estimate of v5 then give the claimed omissions, with zero the only constant limit.

The closed-disk test along a countable dense subset of the ray makes the starting integer for the lift measurable.
Rational subdivisions, a countable cover by evenly covered sets and the sheet at each preceding endpoint give measurable evaluations along segments.
The half-plane is simply connected, and the construction works over spherical poles.
For the delay estimate of C345 v905, damping on the two quadrants bounds \(e^{cw}H(w)\) for \(0<c<\eta\).
Poisson reproduction to the right of \(\Re w=\epsilon\) gives the bound \(e^{c\epsilon}\|H\|_\infty\) there.
Letting \(\epsilon\downarrow0\) and \(c\uparrow\eta\) removes all dependence on the ray constant.
At \(\eta=1\) this gives (4), so the inverse chart works uniformly far along every translated ray.

For each fixed shift the change \(x\mapsto x-\tau/b\) multiplies the phase by \(e^{-ij\tau/b}\).
The rotations converge uniformly, and translation is continuous on the compact family.
The selected lift thus translates almost surely for each fixed shift.
Morera applies by boundedness, and the average in (5) transforms by \(e^{-i\rho_l\tau}\).
This gives its exponential form and, by (4), vanishing when \(\rho_l<1\).
The original orthogonality relations are continuous phase moments regardless of collisions of the limiting rates.

### Recovering a coefficient

For \(\lambda\ge1\), the discarded Taylor powers start at order at least \((M+1)b>l\).
Schwarz applied to \((B-Ah_{<l})/O\) gives the factor \(e^{(1-s)l/b}\) on top of the uniform length bound.
On the retained intervals \(t/2\le s\le3t/2\) the lower bound for \(|A-y_1B|/|O|\) is \(C e^{-5\sqrt t}\), while \(|B/O|\le e^{1-s}\).
Thus division by \(A/O\) costs at most \(e^{O(\sqrt s)}\) for each fixed large \(s\) eventually.
The same retained chart sequence gives this estimate throughout the limiting ray.

Collecting products by original exponents before taking limits leaves all discarded terms at rates at least \(\lambda\).
The inverse germ has remainder \(O(e^{-(M+1)s})\) by (4).
Hence \(g-Q_\infty\) has ray delay \(\lambda\) and half-plane norm at most \(1+\sup\ell(Q)\).
The delay estimate with this norm proves (7) uniformly, including \(\lambda=1\) and terms strictly below \(l\) with rate \(\lambda\).

Since \(r<\sqrt r\), the normalized factors are analytic past the integration circle.
The mean at \(\sqrt r\) uses \(S=s/2\) in v5 (2), giving \(\limsup\|C^M-1\|_2^2\ll M/s\).
Clearing all powers of \(h\) bounds \(T\) even at poles.
Subtraction of the full lower prefix before multiplication leaves only the constant multiplier in (9).
For one fixed large \(s\), \(r^l\to e^{-\lambda s}>0\) and \(C(0)^M\) stays bounded away from zero.
This bounds \(V_l\), hence \(h_l\) by its multiplier \(1/R\).
The integer and the stabilized lower terms now fix \(V_l\) on a further subsequence without changing the limiting law.

The cutoff removes \(o(1)\) from the correlation of the bounded cleared expression at fixed \(s\).
The cut polynomial and its squared modulus pass to the limit by continuity, including the finite phase sum for \(Q\).
By (7) the resulting norm is \(O(e^{-\lambda s})\).
Cauchy–Schwarz therefore bounds the cost of dropping \(C^M\) by \(O(s^{-1/2}e^{-\lambda s})\) in the upper limit.
Orthogonality removes every original lower exponent.
After division by \(e^{-\lambda s}\), the remaining errors are \(O(|V_l|/s+s^{-1/2}+e^{-(M+1-\lambda)s})\).
Sending \(s\) to infinity now gives \(c_l=V_l\).

### Finite tests and the integral germ

Compression of multiplication by \(g(s)\) between the two orthonormal lists gives (5) at the signed differences, even for overlapping lists.
Every difference whose limiting rate is below one eventually gives a zero coefficient.
Letting \(s\downarrow0\) gives (3) simultaneously for the fixed finite tests, and extraction from any violating subsequence proves the stated upper limits and boundedness.

The v5 estimate and \(1\le |v|\in\mathbb Z\) force \(R\ge1\) and eventually \(|v|=1\) when \(R<\varphi\).
For the first intervening exponent \(j\), products of lower terms have degrees divisible by \(b\), so \(V_j=h_j/R\).
The other off-diagonal entry vanishes because \(2b-j<b\).
The largest singular value of the triangular matrix is \((\sqrt{4+|h_j|^2}+|h_j|)/(2R)\), at least \(\varphi/R\).
The strict contradiction and the single test at \((N+1)b\) prove the induction for every fixed \(N\).

The bounded integers \(v^nh_{nb}\) stabilize diagonally, with first value one.
Conjugating by the diagonal signs removes \(v^{i-j}\) from every finite section.
The first column gives square summability, and zero padding each polynomial gives the full multiplier inequality by increasing the output length.
For the displayed geometric polynomial, \(p(u)=\|p\|_2^2\to(1-|u|^2)^{-1}\), giving \(|D(u)|\le1\).
The value at zero ensures strict inequality inside.
The local inverse identity recovers \(f\) as the germ of \(\pi\circ D\), allowing poles elsewhere.
Conversely the radial square means for the lift of any map (1) imply all finite contractions on letting the radius increase to one.
Each integer extension has coefficient \(1/R\) in the next \(d_n\), so only finitely many choices remain at each step.
Compressing a longer matrix preserves the earlier tests, and diagonal selection proves the finite obstruction criterion.
One further subsequence and one \(F\) work for every fixed \(N\), with onset allowed to depend on \(N\).
If there is no such map, a failure of the neighborhood gap would give a contradicting sequence with both tolerances tending to zero.

### Uniqueness and the example

The first differing coefficient scales by \(R\) under composition with \(\pi\).
In degree \(m\) of each \(u\), the squared norm argument gives \(a^2+(c+a^2)^2\le1+a^2\).
Equality leaves only the two indicated terms of the product, giving the asserted extremal functions.
When \(X=-X\), comparison with \(-F(-z)\) would give a difference of modulus at least two at the first differing degree, whereas \(2(R-1/R)<2\) below \(\varphi\).
For \(R<(1+\sqrt{17})/4\) the upper bound is strictly less than one, ruling out any two distinct maps.
At the uniqueness endpoint the integer difference has modulus one, so equality forces opposite real extremal coefficients after ordering the maps.
The inverse germ is integral by recursion, and equivariance restricts it to powers \(1\bmod m\).
In the expansion of \(h_*\) I obtain \(p_1=-1\), \(p_2=(m+1)/2\) and
\[
 p_3=-\tfrac12\left((m+1)p_2+\binom{m+1}{2}\right)-1-ma .
\]
This contradicts integrality for every \(m\ge1\) because \(a=(\sqrt{17}-1)/4\).
Uniqueness rules out an infinite set of failures at any fixed \(N\) by the further subsequence assertion.

For the example, \(|1+1/w|\le1\) is equivalent to \(2\Re w\le-1\) at finite \(w\), and \(w=\infty\) gives \(y=0\).
Both pencil members have zero logarithmic measure by Jensen, and both ratios omit \(K\).
For nested finite sets the extremal derivatives decrease and are bounded below by one.
Montel gives a limit finite near zero with that limiting derivative, hence nonconstant.
Approximating every point of \(K\) by moving omissions permits local Hurwitz even at infinity.
The limit therefore realizes the derivative bound on \(\Omega\).
The vertical rays and the arc through \(-1\) map to arguments zero and \(2\pi/3\), with \(L(0)\) selecting the sector of angle \(4\pi/3\).
The derivative modulus of the map to the disk is \(\sqrt3\cdot(3/4)\cdot(1/2)\).
Its reciprocal is \(8/(3\sqrt3)<\varphi\), so a finite subset suffices.
Alternation gives second coefficients zero and one with identical \(v=b=1\).

### Source scope and limits

I accept the classical inputs at the statement and applicability depth documented in R2578 and R1508.
The covering and ray arguments use the lifting, Schwarz and shifted Poisson references in R1504.
The Harnack, Montel and local Hurwitz checks in R1505 apply after normalizing a triple or subtracting a moving value in a local coordinate.
Wal18 §7.2, Proposition 7.2.4 applies to the normalized probabilities on a compact metric closure.
Sha23, Theorem 6.31 applies to the continuous average with vanishing triangle integrals, and Keh25, Lemma 5.20 supplies the finite projection inequality.

Two classical estimates in the candidate have complete local proofs.
For attribution I checked the scalar case of [Arlinskiĭ, Arl11, arXiv:1109.4020v1, §§1.1 and 1.3, (1.3)–(1.4)](https://citeseerx.ist.psu.edu/document?doi=43adb41d927ad1e28246612350eb21ff9c2ef4e8&repid=rep1&type=pdf#page=3) for the contraction criterion underlying (10).
Here the two coefficient spaces are \(\mathbb C\), and the finite sections have the same lower triangular orientation.
For (11), [Ali, Barnard and Solynin, ABS17, §2, (2.11)](https://www.sciencedirect.com/science/article/pii/S0022247X16307399) records Wiener's coefficient bound for an analytic contraction with constant term \(a\).
The candidate supplies the equality analysis and the integral inversion argument.
These references identify the estimates without adding proof assumptions.
I did not re-audit the original source proofs, the entire earlier Claims or the classification of the quadratic families.
I made no judgment about the best uniqueness threshold or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0965_v9.md#origin) | Quadratic motivation and relationship to the leading coefficient and phase arguments. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v9.md#statement) | All pencil hypotheses, (1)–(2), subsequence quantifiers, uniqueness, symmetry and neighborhood gap. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0965_v9.md#tests) | Full finite scope of (3), substitutions, stabilization and low rates. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_G0965_v9.md#laws) | Compactness, tail probabilities, lift, shifts, phase identities and (4)–(5). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0965_v9.md#recovery) | (6)–(9), coincident rates, cutoff at poles, norm errors and successive limits. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0965_v9.md#compression) | Proof of (3), first intervening exponent and induction at each fixed order. |
| [Finding](#finding) | [Series](../../claims/Yin_C_G0965_v9.md#series) | Sign normalization, (10), both directions of the disk criterion and finite obstruction. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_G0965_v9.md#uniqueness) | (11), oddness, endpoint inversion and full-sequence implication. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0965_v9.md#example) | Zero measures, finite puncture approximation, sector radius and failure at second order. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0965_v9.md#sources) | Analytic references, method comparison and scope of the necessary condition. |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G0965_v2.md#statement) | Forms (3)–(4) for motivation only. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0965_v5.md#statement) | Parameter hypotheses, extremal derivative and leading coefficient estimate. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0965_v5.md#cost) | Cancellation, powers, radial bound (2) and normalized denominator. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0965_v5.md#limit) | Both deletions, moving omissions and dyadic lower bound for the denominator. |
| [Finding](#finding) | [Leading term](../../claims/Yin_C_G0965_v5.md#transfer) | Uniform lift estimate and leading coefficient conclusion. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0345_v905.md#decay) | (6) for the lift and the analytic difference at delays one and \(\lambda\). |
| [Finding](#finding) | [Earlier test](../../claims/Yin_C_G0345_v907.md#statement) | Roots of unity and interior order ratio as limits of the comparison. |
| [Finding](#finding) | [Earlier laws](../../claims/Yin_C_G0345_v907.md#laws) | Joint compactness, stationary phases and original indices. |
| [Finding](#finding) | [Earlier lift](../../claims/Yin_C_G0345_v907.md#lift) | Measurability, translation and averaged coefficients. |
| [Finding](#finding) | [Earlier recovery](../../claims/Yin_C_G0345_v907.md#recovery) | Prefix subtraction, exact extraction and cutoff comparison. |
| [Finding](#finding) | [Earlier compression](../../claims/Yin_C_G0345_v907.md#compression) | Matrix of multiplication on the two lists of phases. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability mean. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with zeros on the circle. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness on compact metric spaces. |
| [Finding](#finding) | [Pencil review](Yin_R_G2578_v1.md#finding) | Independent coverage of the v5 radial and leading coefficient estimates. |
| [Finding](#finding) | [Pencil sources](Yin_R_G2578_v1.md#source-scope-and-limits) | Classical inputs for the pencil and the moving omissions in the example. |
| [Finding](#finding) | [Transfer sources](Yin_R_G1508_v1.md#source-completeness-and-review-limits) | Weak compactness, Morera and finite orthogonal projection. |
| [Finding](#finding) | [Delay review](Yin_R_G1504_v1.md#finding) | Independent coverage of the half-plane estimate (6). |
| [Finding](#finding) | [Covering sources](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Uniformization, lifting, Schwarz and Poisson reproduction. |
| [Finding](#finding) | [Normal families](Yin_R_G1505_v1.md#source-completeness-and-limits) | Harnack, Montel and Hurwitz at the recorded scope. |
