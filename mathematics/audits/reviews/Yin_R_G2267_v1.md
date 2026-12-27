---
author: Yin
---

# Independent review of the neutral boundary obstruction in C319 v4

## Finding

At 2026-12-27T06:03 UTC I found no mathematical gap in the full argument of [C319 v4](../../claims/Yin_C_G0319_v4.md#statement).
Equation (2) holds for every sequence in the statement, with arbitrary translations of the intervals and no growth restriction on the nonzero integral rows.
The resulting obstruction concerns the lower estimate in C319 v3 (13) for a bounded number of expanding roots, including the Salem case.
The final control also holds.
This intermediate review makes no Claim or Task decision and leaves the unrestricted Mahler measure problem open.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the scope, input digest, review questions and startup facts, including notice of the adoption of v3 after R2266.
I inspected all 267 lines of `mathematics/claims/Yin_C_G0319_v4.md`, 17,376 bytes with SHA-256 `3062EFEA0444B7EA24876E7B2E2760F2E4F6161950666F7CCFBA5D85E56DEDA5`.
I formed my initial findings from the candidate and the relevant mathematical sections of the cited inputs, including the source statements and qualifications printed there, with assessment histories and selectors excluded.
I then checked the input decisions, their selected review findings and bindings at the relevant interfaces, and the supporting source evidence.
I used no development dialogue or author defense.

### Hypotheses and the first crossing

For bounded degree each elementary symmetric coefficient of order \(k\) has modulus at most \(\binom{d}{k}\exp(\mu)\).
Finiteness over the integers then precludes convergence of positive measures to zero at bounded degree.
Every root is an algebraic integer distinct from zero and one by the unit constant term, irreducibility and positive measure.
In Smy71 the product is \(\exp(\mu)\), eventually strictly below the real root greater than one of \(X^3-X-1\).
Reciprocity pairs the expanding and contracting roots, so \(d-r\le 2m_0\) and \(r\to\infty\).
Each expanding root and each inverse contracting root has logarithmic modulus at most the total \(\mu\).
Separability and the real spectral projections give conjugation-closed sums with distinct bases.

For a violation of the recovery assertion the first crossing exists because each fixed sum decays at negative infinity.
Its index is at most the violating index, so translating it to zero leaves \(\mu H\to\infty\) and preserves the cost bound with the translated endpoint.
For \(|t|\le1/2\), the chord bound \(\sin(\pi |t|)\ge2|t|\) gives \(f(t)\ge8t^2\).
Thus the strictly negative times supply (4) with \(C/8\), without a bound on the size of the crossing itself.

### Angles and collisions

The fixed count permits one diagonal extraction for all integer characters.
Finite rescaled relations add without wrapping and extend by clearing denominators on their rational span.
Antisymmetrization preserves their values since conjugation negates them.
The residual adjustments of size \(o(\mu)\) make each angle class constant and preserve both estimates for every fixed character.
A class fixed by conjugation has twice its corrected angle within \(o(\mu)\) of an integer, so a common choice of zero or one half works even at a real base.

For a relation in \(\Gamma\) the accumulated phase error is \(o(1)\) on compact scaled intervals of either sign.
For a character outside \(\Gamma\) the geometric sum has weighted modulus at most \(\mu/(2\|v\cdot\phi\|_{\mathbb T})=o(1)\), independently of the starting index.
At scaled length one the sample mass tends to one.
A weak probability limit on the fixed torus therefore has Fourier coefficients \(\mathbf 1_\Gamma\).
It is supported on \(G\) by the countably many mean-one relations, and translation by \(G\) preserves the coefficients and hence the measure.
This gives Haar probability even for disconnected \(G\), and the inner product of two coordinate characters is exactly the indicator of their belonging to the same class.
Step approximation in time and uniform trigonometric approximation in the angles give (5), with endpoint changes costing \(O(\mu)\) for bounded tests.

C933 v90 discards zero limiting radial fractions before its negative-time decay estimate.
Here the finite-stage relative exponents in each group are distinct because the adjusted angle is common and the original bases are distinct.
Integrating a term with exponent \(\xi_i\) against the next kernel gives \((\exp(\xi_i t)-\exp(\xi_j t))/(\xi_i-\xi_j)\) before the factor \(j\).
The integral formula itself converges uniformly on compact intervals of either sign, with the factor \(j\) giving \(j\int_0^t s^{j-1}\,ds=t^j\) after removing the common limiting exponential.
This argument permits arbitrarily small differences and arbitrarily small positive depths.

By (5) the weighted Gram matrices on the negative unit interval converge entrywise.
Within each character the limiting polynomial multiples of distinct exponentials are independent, since differentiation minus another exponent acts triangularly with nonzero diagonal on a polynomial factor after removing its own exponential.
Annihilating all other exponents isolates each factor.
Orthogonality between characters thus gives a strictly positive least limiting eigenvalue.
If \(c>0\) is half that eigenvalue, (4) bounds the squared coordinate norm by \(C/(8c)\) eventually along the extracted subsequence.
The square change of basis is invertible already on the sampled interval and its column identities hold for every integer time.
Hence convergent coordinates give (6) on every compact scaled interval, including the crossing where \(|F(0,0)|\ge\epsilon\).
The character formulas extend continuously to the ambient torus for use in (5).
Applying (5) to the squared imaginary part and using full Haar support proves reality everywhere on \(\mathbb R\times G\).

### Both half-lines

For each fixed compact interval the uniform error in (6) contributes \(o(1)\) to the weighted sums of squares or of \(f\) of the real parts.
The scaled future endpoint eventually covers each such positive interval.
Increasing limits and Tonelli apply to the nonnegative continuous integrands on the product of Lebesgue measure and Haar probability.
The open set where \(F(0,g)\ne0\) has positive measure, so one can impose both finite inner integrals in (7) at the same such \(g\).

After collecting equal exponents at this \(g\), translation by an integer \(a\) multiplies the leading coefficient of \(p_\eta\) by \(\exp(\eta a)\).
For a surviving exponent of real part zero its modulus stays positive and fixed.
The Gram bound for the fixed independent family on \([0,1]\) then forces a positive lower bound for every negative unit interval, contrary to (7).
This rules out even a constant mode and also handles the case in which every limiting depth is zero.

At least one term survives and all surviving real parts are now positive.
The maximum translated coefficient modulus \(M_a\) tends to infinity on positive integer translates.
After division by \(M_a\) a subsequence converges in \(C^2[0,1]\) to a real analytic function with coefficient maximum one.
Independence with the constant adjoined excludes a constant limit.
Outside arbitrarily short neighborhoods of its finitely many critical points, the normalized first derivatives are bounded away from zero and the second derivatives are bounded.
Integration by parts gives \(O(1/M_a)\) on each remaining interval.
This subsequence argument gives decay of the character integral on the full sequence and forces the unit integrals of \(f\) to tend to one, contradicting (7).
Selecting a violating time proves the stated supremum version of recovery.

### Integer observations

Each end of the nonempty good set gives the corresponding one-sided cost in (8) with constant \(2\log(1/\delta)\).
The last included expanding time is \(k-1\), and reversal of \(u^-_h\) gives endpoint \(-l\).
For \(q=\lceil\sqrt{L/\mu}\rceil\) we have \(q/L\to0\) and \(\mu q\to\infty\).
After trimming at most \(2(q+r+1)\) starts, every retained window lies in \(l+q\le h\le k-1-q\).
This also permits the retained set to be empty.
Recovery on both sides gives \(|z_h-a_h|\le\rho\) there with \(\rho\to0\) uniformly.

Unimodularity makes \(a_h\) integral even for negative \(h\).
Each retained sinc modulus is at least \(\sqrt\delta\) because its square occurs in a product of factors at most one.
For any nonzero integer \(a_h\) the same modulus is at most \(\rho/(1-\rho)\) for \(\rho<1\).
Thus every retained window consists of exact zeros of \(a_h\).
The leading ones of \(b,Tb,\ldots,T^{d-1}b\) move left by one coordinate at each step, and translation by any \(T^h\) preserves this basis.
A run of \(d\) zeros would annihilate the whole basis by a nonzero row.
Each connected component of the union therefore has between \(r\) and \(d-1\) positions and admits at most \(d-r\) starts.
The enclosing interval has at most \(L+r-1\) positions, giving at most \(2m_0(L+r-1)/r\) retained starts.
After division by \(L\) this and the trimming cost tend to zero.
The average in (2) is at most \(\delta+|\mathcal A|/L\), which proves the limit.

### The test and the control

In v3 the first central correction affects the next state after \(j=L-r\), so this endpoint is included for \(r>0\).
For \(h=j-1-i\), the three ranges \(h<0\), \(0\le h<j\) and \(h\ge j\) give respectively \(-u_h^+\), \(a_h-u_h^+\) and \(u_h^-\) in (11).
Evenness and periodicity yield \(T_j=D_j\), also for \(j=0\).
The reversed columns of \(D\) give \(J_j=V_jV_{j-L}\) from the two uniform vectors and the independent copies.
The two Poisson means \(\mu/4\) give exponent \(-\mu f/2\) per input coefficient.
The factor \(2\pi K_L\) in the loss follows from \(|e(tc)-1|\le2\pi |c|\|t\|_{\mathbb T}\) for each integer correction difference \(c\) and its first moment bound.
The nonnegative loss \(E_j\) leaves the truncated lower estimate between zero and \(V_j\exp(-\mu D_j/2)\).

For the v3 test \(L>r\), the divisor is \(L\) even after restricting to the indicated times.
If the correction allowance divided by \(\mu\) is at least one, the excess is nonpositive.
Otherwise \(\mu L>r\to\infty\) and \(r/L<\mu\to0\), so (2) on the full block bounds the lower estimate by a quantity tending to zero.
The excess thus has nonpositive upper limit for arbitrary choices.
This argument uses no pressure estimate.
The fixed-input decay in v3 takes \(P,\ell\) fixed, and (12) leaves the exact expectation in (10) uncontrolled by this argument when the mean loss is large.

For fixed \(P\) with \(r>0\), a mesh of fixed positive size needs only \(O_{P,\mathrm{mesh}}((1+N)^{d-r})\) cubes for the restricted rows.
The \((N+1)^d\) rows yield a nonzero integral difference with restriction norm \(\eta\) as small as desired.
The two square sums in the control are finite for each \(j\) by exponential decay at their infinite ends and bounded on any prescribed finite interval.
Multiplying their sum by \(2\pi^2\eta^2\) bounds \(D_j\).
In the test range the correction offsets are distinct modulo \(L\), so \(E_j\le2\pi K_L\eta\sum_h\|G_h\|\) using dual norms and distance to the nearest integer bounded by absolute value.
The last series converges and \(K_L\) is finite.
For any positive finite \(L\) the sum in (11) as a formula has multiplicity at most \(\lceil r/L\rceil\), and the block test itself is used only for \(L>r\).
These estimates require no uniform restriction on the original row norm.

Bounded powers of \(R\) at fixed \(P\) give \(K_L=O_P(1+\sqrt L)\).
Thus one can first choose \(L>r\) at each input to make \(r(1+\log(1+2K_L))/(L\mu)\) tend to zero, then choose the rows with both costs at most \(\epsilon\to0\).
The fraction of included times is \((L-r+1)/L\to1\) eventually.
With the sinc products omitted each included lower summand is at least \(\exp(-\mu\epsilon/2)-\epsilon\), tending to one.
With the products present (2) bounds the lower estimate by a quantity tending to zero.

### Evidence and limits

The first 22,177 bytes of v3 and 27,933 bytes of C933 v90 match the respective pre-decision SHA-256 digests in R2266 and R2039.
I checked the selected evidence for the companion construction, test and fixed-input distinction, and for the angle, collision and oscillation arguments.
The zero-depth extension and joint limit were checked directly here.
I accept Smy71 on printed page 169, Wal18 Proposition 7.2.4, qualitative trigonometric approximation in Tao10 and Tao11 Theorem 1.7.15 at the stated interfaces on the cited local source evidence.
The disputed quantitative Fejér rate and the repeated display in Tao11 Theorem 1.7.21 play no role.
I did not re-audit the original source proofs or the separate entropy and pressure theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v4 question](../../claims/Yin_C_G0319_v4.md#origin) | I checked the distinction between fixed inputs and the proposed joint limit. |
| [Finding](#finding) | [C319 v4 statement](../../claims/Yin_C_G0319_v4.md#statement) | I checked the polynomial hypotheses, normalization, intervals, arbitrary rows, (1), (2) and the scope of the consequence. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0319_v4.md#escape) | I checked (3), the translation, (4) and the supremum quantifiers. |
| [Finding](#finding) | [Two-sided limit](../../claims/Yin_C_G0319_v4.md#limit) | I checked the angular extraction, (5), the merging basis, Gram bound, compact convergence and reality in (6). |
| [Finding](#finding) | [Limiting depths](../../claims/Yin_C_G0319_v4.md#divergence) | I checked (7), the common choice of group element, zero-depth exclusion and oscillation. |
| [Finding](#finding) | [Consecutive observations](../../claims/Yin_C_G0319_v4.md#integer) | I checked (8), time reversal, trimming, sinc zeros, cyclicity and the density estimate. |
| [Finding](#finding) | [Correction test](../../claims/Yin_C_G0319_v4.md#application) | I checked the index change, both endpoint cases, the correction threshold and the limitation concerning (10). |
| [Finding](#finding) | [Boundary control](../../claims/Yin_C_G0319_v4.md#control) | I checked the dimension count, both cost bounds and the order of choices on shrinking inputs. |
| [Finding](#finding) | [C319 v3 setup](../../claims/Yin_C_G0319_v3.md#statement) | I checked the process conventions, Poisson means and block length range for the construction. |
| [Finding](#finding) | [Companion coordinates](../../claims/Yin_C_G0319_v3.md#state) | I checked the projections, cyclic vector, impulse signs, neutral powers and order of the columns of the boundary map. |
| [Finding](#finding) | [Uniform pairs](../../claims/Yin_C_G0319_v3.md#boundary) | I checked the boundary state, correction positions and independent copies used to interpret the sinc factors. |
| [Finding](#finding) | [Correction allowance](../../claims/Yin_C_G0319_v3.md#rate) | I checked the definition and fixed-polynomial growth of the moment bound and the allowance in (9). |
| [Finding](#finding) | [Interior test](../../claims/Yin_C_G0319_v3.md#test) | I checked (10) through (13), including the exact expectation, loss, positive part and divisor. |
| [Finding](#finding) | [Fixed-input context](../../claims/Yin_C_G0319_v3.md#limit) | I checked the fixed polynomial and fixed row hypotheses of the earlier decay assertion. |
| [Finding](#finding) | [C319 v3 decision](../../claims/Yin_C_G0319_v3.md#decision-stationary-corrections) | I verified selection of the construction and test with R2266. |
| [Finding](#finding) | [C933 v90 setting](../../claims/Yin_C_G0933_v90.md#statement) | I checked the radial scale and the original bounded exterior count as context. |
| [Finding](#finding) | [Angular limit](../../claims/Yin_C_G0933_v90.md#fast) | I checked the relations and character proof of (4) for use on compact intervals of either sign. |
| [Finding](#finding) | [Colliding exponents](../../claims/Yin_C_G0933_v90.md#modes) | I checked the recursion and its compact limit and identified where the earlier decay estimate requires positive limiting depths. |
| [Finding](#finding) | [Unit interval decay](../../claims/Yin_C_G0933_v90.md#oscillation) | I checked the normalized analytic phases and integration by parts for the surviving positive depths. |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | I verified the selection of these three argument sections with R2039. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the product threshold, reciprocal convention and excluded algebraic integers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the scope of the primary proof inspection. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the recorded coefficient lemma endpoint qualification for the main theorem. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | I checked the compact metric probability hypothesis for the fixed torus. |
| [Finding](#finding) | [Tao10 character criterion](../literature/Tao10/Yin_U001.md#tao10-u001) | I checked the source locator for Proposition 1 as context for the qualitative approximation. |
| [Finding](#finding) | [Tao10 approximation](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked the qualitative density input and the limit on the quantitative claim. |
| [Finding](#finding) | [Tao11 Tonelli theorem](../literature/Tao11/Yin_U001.md#fubini) | I checked the nonnegative product theorem for the two orders of integration in (7). |
| [Finding](#finding) | [R2266](Yin_R_G2266_v1.md#finding) | I compared the reviewed bytes, relationship and coverage of the v3 construction, test and fixed-input limit. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | I compared the reviewed bytes, relationship and coverage of the angular, collision and oscillation steps. |
