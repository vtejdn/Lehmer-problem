---
author: Yin
---

# First disagreement, splitting of zeros and the entropy collision in C0917 v69

<a id="finding"></a>
## Finding on the whole candidate

At 2026-12-13T01:24 UTC I completed the independent mathematical assessment for Yin of [C0917 v69](../../claims/Yin_C_G0917_v69.md), lines 1–215, SHA-256 `B67E3600101ECF7DB289B39B19080684B54CA5A6D47279B2576EE0A9146A76AD`.
I was a separate reviewing agent with no role in development or repair and no proposer discussion.
I read the fixed proof and the required mathematical inputs and formed my findings before consulting the earlier project reviews cited below.

**I find no gap in v69 subject to the mean recovery theorem [C0917 v68, (2)](../../claims/Yin_C_G0917_v68.md#statement).**
This covers (1), the two sufficient cases, the necessary condition (5) and the fixed-\(r\) collision consequence.
I checked that input at its use here, including the direction needed for failure.
Its separate review was pending at inspection.
Before accepting v69, resolve that input at the stated scope and check any change against the uses below.
This finding makes no adoption and gives no completion judgment for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Scales, congruence and mean

Every fixed group element is an integral combination of finitely many generators of size at most \(j_i\), hence has image \(O_\gamma(j_i)\).
The maximum of the absolute basis images on each nonzero subgroup is \(O(j_i)\) and eventually at least one.
Taking limits of the basis ratios gives a nonzero nondecreasing homomorphism, and the next basis lies in its kernel, so successive scales have ratio tending to zero.
For an exponent of \(Q\) first omitted after stage \(a\), its weight at \(a\) is strictly positive.
At any later stage its normalized exponent tends to \(+\infty\), giving uniform decay on \(\Re s\ge\delta>0\).
The remaining finite sum converges on compact sets by phase convergence.
The constant \(q_0\ne0\) persists since every other exponent eventually has positive image.
Rank zero needs no local test, and no argument requires \(j_i\) or any particular scale to diverge.

Suppress \(i\) in (2).
Multiplying the formal agreement by \(B\) and expanding gives, through order \(j\),
\[
 QE-B(QDP-PDQ)
 \equiv B\{Q^2(1+D)K-QP-QDP+PDQ\}
 =B\{Q(1+D)Z-(DQ)Z\}.
\]
The Euler derivative preserves every positive order of vanishing and \(DQ\) has zero constant.
This proves divisibility by \(z^j\) and gives \(H(0)=B(0)q_0(1+j/N)d\) eventually, including \(d=0\).
Writing \(\ell\) for coefficient length, \(\|QDP-PDQ\|_\infty\le 2\ell(P)\ell(Q)j/N\).
The rest of the numerator is uniformly bounded, and the bound after division follows on circles of radius \(\rho\) by letting \(\rho\uparrow1\) for each fixed \(i\).
No estimate of \(A/B\) away from zero enters.

At \(z=a_i e^{\mathrm i\theta}\), \(a_i^{-j_i}\le e^{1/i}\), \(a_i^{|\nu_i(\gamma)|}\to1\), and \(|Q_i(e^{\mathrm i\theta})-Q_i(z)|\le\ell(Q_i)j_i/(i(1+j_i))\).
Thus \(f_i\) is continuous and uniformly bounded on the circle, and \(S_i=B_i^r H_i\) is uniformly bounded and holomorphic on the disk.
The residual \(Q_i(e^{\mathrm i\theta}) f_i-S_i(z)\) is exactly
\[
 z^{-j_i}B_i(z)^r
 \left\{(Q_i(e^{\mathrm i\theta})-Q_i(z))E_i(z)
      +B_i(z)(Q_iD_iP_i-P_iD_iQ_i)(z)\right\}.
\]
It tends uniformly to zero, stronger than v68 (1).
The normalized angular mean extracts precisely \([z^{j_i}]B_i^r E_i\), since the two radial powers at that order cancel.
Dividing \(S_i(0)\) by \(q_0\) leaves \(B_i(0)^{r+1}(1+j_i/N_i)d_i\) with its complex phase.

### Local tests

For any of the subsequential limits required by v68, Cauchy estimates and diagonal extraction give simultaneous locally uniform limits \(b,h\) of the bounded compositions, preserving the prescribed limit \(b^r h\).
The derivative in the new variable is \(D_i=-\epsilon_i\,d/ds\), with \(\epsilon_i=R_i/N_i\to0\).
Dividing (2) by \(z_i^{j_i}q_i^2\) subtracts \(b_i z_i^{-j_i}(p_i/q_i-\epsilon_i(p_i/q_i)')\) from \(z_i^{-j_i}A_i(z_i)\).
Since \((z_i^{-j_i})'=(j_i/R_i)z_i^{-j_i}\), the bracket after including \(z_i^{-j_i}\) is \(c_iW_i-\epsilon_iW_i'\), with \(c_i=1+j_i/N_i\).
This verifies both signs in (3).
The first term is holomorphic for each \(i\), even if \(j_i/R_i\) is large.

On an isolating closed disk in the half-plane, eventually \(\sup_{\partial D}|q_i-q|<\min_{\partial D}|q|\).
[Shapiro, Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) gives exactly \(m\) zeros counted with orders.
Applying the same comparison on any smaller concentric disk shows that they all converge to the center.
Thus changing the isolating disk does not change the eventual count comparison.
Pass further to fix the number \(k\) of distinct zeros, \(1\le k\le m\).
At a point of multiplicity \(a\), \(W_i\) has pole order at most \(a\), and \(W_i'\) at most \(a+1\), including cancellations.
Multiplication by the product of \((s-s_{i,u})^{a_u+1}\) over distinct points clears (3).
The boundary limit is \((s-s_0)^{m+k}h/q^2\), and the maximum principle bounds the punctured limit throughout the disk.
Consequently \(b^r h/q\) is regular if \(b\equiv0\) or if \(t=\operatorname{ord}_{s_0}b\ge1\) and \(rt\ge k\), since \(b^r q\) supplies \(rt+m\) zeros in the latter case.
The hypothesis \(k\le r\) suffices even at equality.

When \(b(s_0)\ne0\), shrink the disk so \(|b_i|\) is bounded below there eventually.
On a summand \(z_i^n u(s)\), the operator \(c_i+\epsilon_i\,d/ds\) acts on \(u\) by \(c_i-n/N_i+\epsilon_i\,d/ds\).
The finite inverse on polynomials in (4) telescopes, including \(n=j_i\) where the scalar is one.
All scalars lie in \([1,1+j_i/N_i]\), so \(g_i-q_i f=O_f(\ell(Q_i)(j_i/N_i+\epsilon_i))\) on the fixed disk, with zero used for \(f=0\).
The integral of the holomorphic term against \(g_i/b_i\) vanishes exactly.
Integrating the derivative of \(g_iW_i\) around the zero-free boundary gives
\[
 \oint \frac{g_i h_i}{b_i q_i^2}\,ds
 =-\oint(c_i g_i+\epsilon_i g_i')W_i\,ds
 =-\oint z_i^{-j_i}p_i f\,ds=0 .
\]
Only the left side needs a uniform limit on the boundary.
Testing \(h/(bq)\) with \((s-s_0)^u\), \(0\le u<m\), kills every possible negative Laurent coefficient.
This case needs no restriction on splitting.

### What failure forces

I inspected v68 at SHA-256 `2F7EDC3CDDC135A7A15691163A3F615F90C2EE45DD7F0117426E07537DCC7A3A`.
The relevant hypothesis is removability for **every** limiting sequence at almost every character at each stage.
The local argument preserves those quantifiers because a further extraction preserves the specified numerator limit.
On an extraction with all Fourier coefficients convergent, testing against trigonometric polynomials gives bounded torus functions by the Haar \(L^1\) test estimate.
For the holomorphic numerator, negative ordered indices have eventually negative images and hence zero coefficients.
At nonnegative indices the radial weights tend to one.
Testing the circle residual coefficientwise starts the induction with \(Q f^{(0)}=g^{(0)}\) in the notation of v68.
At scale \(l\) the coefficient multiplier is \(e^{-\lambda_l(\gamma)s}\).
The square sum controls the \(L^2\) tails and, by the disk mean inequality on slightly larger compact neighborhoods, the mean squared local suprema of those tails.
This gives a locally uniform analytic version along summably small tails and the continuous test identity in v68 (5).
In [v68, (6)](../../claims/Yin_C_G0917_v68.md#division), the reciprocal is bounded on the test support and contour.
The closed tail sets of exceptional phases have null intersection under this hypothesis by compactness of the bounded holomorphic family.
Weak convergence to Haar then makes the exceptional probabilities tend to zero.
Thus the contour tests apply also to the averaged numerator.

I checked the remaining passage to the mean against the [phase calculation](../../claims/Yin_C_G0917_v37.md#coprime) and [logarithmic square bound](../../claims/Yin_C_G0917_v37.md#means).
Every nonzero frequency is eventually nonzero under specialization.
The separating coordinate preserves a coefficient of modulus \(|q_0|\) on every slice of every face, with bounded degree span and coefficient length, also for complex coefficients.
The one-variable root formula bounds the slice mean below by \(\log|q_0|-d_0\log 2\) for span \(d_0\), and the centered logarithms have uniformly bounded square integrals by the integrable squared logarithmic singularity.
This justifies uniform integrability at the boundary, even with torus zeros.
With \(C=\max(1,\|f^{(l)}\|_\infty)\), the Haar average of \(\log^+(|u_\chi(v)|/C)\) in [v68](../../claims/Yin_C_G0917_v68.md#bound) is bounded and convex by the logarithmic estimate, disk mean inequality and imaginary translation.
The quotient converges in probability to \(f^{(l)}\) at zero by \(L^2\) convergence of the numerator, the face identity and almost everywhere nonvanishing of the boundary denominator.
Thus the average tends to zero at zero and, being nonnegative and convex with an upper bound on the half-line, vanishes throughout.
Imaginary translation gives the bound \(C\) almost surely at each fixed \(s\), and intersecting over a countable dense set and using continuity gives it throughout the half-plane.
For a frequency \(\gamma\) the resulting bounded holomorphic coefficient varies as \(e^{-\lambda_l(\gamma)s}\), so negative weights vanish.
At an index in the kernel each positive-weight denominator term therefore multiplies a zero coefficient.
This gives the next face identity and finally \(q_0\) times the limiting mean equal to the limit of \(S_i(0)\).
Every subsequence permits this extraction, proving the required asymptotic when all the local tests succeed.

For a fixed stage take the intersection of closed tails of all triples \((\chi_{i,l}(\theta),b_{i,\theta},h_{i,\theta})\) from the local tests.
Use as ambient space the product of the character torus and the two closed balls of holomorphic functions with the prescribed uniform bounds, each given the topology of locally uniform convergence.
This space is compact and metrizable by Cauchy estimates and a countable compact exhaustion.
Each point of the intersection is realized along strictly increasing indices.
For each rational disk compactly contained in the half-plane, integer \(u\ge0\) and integer \(n\ge1\), impose
\[
 \min_{\partial D}|q_\chi|\ge1/n,\qquad
 \left|\oint_{\partial D}s^u b^r h/q_\chi\,ds\right|\ge1/n .
\]
The constraints are closed in succession, so the character projection is compact.
Their countable union detects exactly a limit with a nonremovable pole for \(q_\chi\not\equiv0\).
Indeed an isolating rational disk exists and a centered polynomial test with nonzero integral forces a monomial test with nonzero integral.
The identically zero restrictions are Haar null by evaluation at zero.
If each stage's union were null, v68 would prove (1).
Thus failure forces positive Haar measure at some stage, with a possibly different sequence, zero and extraction for each character.
The two tests force \(1\le t<\infty\) and \(m\ge k>rt\) there.
No measurable selection of those witnesses or converse to (5) is needed.

### Factors and the two sufficient cases

Take distinct irreducibles up to associates in \(\mathbb C[\Gamma_l]\), shifting the least exponent to zero and absorbing scalars in the unit.
Zero width gives a constant restriction in \(s\), nonzero almost surely.
For a positive-width factor \(H\), the derivative in [v56](../../claims/Yin_C_G0917_v56.md#variation) keeps the last exponent and loses the first.
Ordered exponent ranges add under multiplication, so \(H\) cannot divide \(D_{\lambda_l}H\).
As \(H_\chi'=-(D_{\lambda_l}H)_\chi\), [v36](../../claims/Yin_C_G0917_v36.md#coprime) gives simplicity and also separates distinct factors on the whole plane almost surely.
Its complex version works with tied weights.
A separating coordinate gives unit end coefficients and a nonzero resultant, hence parameters avoiding common zeros in every complex box.
On each rational disk with zero-free boundary for the second member, contour power sums and Newton's identities make the product of the first member over those zeros holomorphic in nearby parameters.
The product is nontrivial by the resultant argument, so its zero set on the torus arcs is null by the identity theorem and Fubini.
This supplies a simultaneous exceptional set for the finitely many factor tests.

Consequently \(m\) equals the multiplicity of the unique contributing factor almost surely, and \(m\le r\) suffices.
If the full \(Q\) survives, specialization preserves its exact factorization.
Rouché gives a single simple point for the contributing underlying factor, and all its copies have that same point, so \(k=1\).
Comparable positive exponents all first acquire positive weight together, leaving only full or constant stages, even if extra generators introduce earlier scales.
This proves both \(r=1\) cases and locates any positive-measure obstruction on a proper retained face with a repeated positive-width factor.
The full factorization argument cannot force coincidence of the perturbed roots of a proper face.

### Integral application and constants

I read \(m_i\) as a positive integer horizon as in [v40](../../claims/Yin_C_G0917_v40.md#statement), so order zero is included.
Take \(\beta=\inf_i|B_i(0)|>0\), \(M_0\ge1\) bounding both norms, \(L=M_0^{r+1}\) and \(c=\beta^{r+1}/L\).
The pair \((B_i^r A_i,B_i^{r+1})/L\) has real coefficients, norms at most one, combined squared coefficient sum at most two by integration on increasing circles, and denominator constant of modulus at least \(c\).
Its quotient at zero is \(K_i(0)\).

In [v40's collision](../../claims/Yin_C_G0917_v40.md#entropy) use parameter \(c/2\) in C0147 v199, hence mesh \(q=c/8\).
For centered independent digits bounded by \(M\), the second and fourth moments of a sum with squared weight \(v\) are at most \(M^2v\) and \(3M^4v^2\).
Comparison of rounded probabilities with masses proportional to \(e^{-t j^2}\) at \(t=M^{-2}\) and \(t=\log(1+1/v)\) gives the two entropy bounds in v199 (4), with zero entropy at \(v=0\).
One can take \(C_q=8/q^2+\log(1+\sqrt\pi)\) and \(C_{q,M}=48M^4/q^4+2\).
Choose \(M\) then \(\epsilon\) for the strict inequality (5) of v199.
The sumset growth bound \((k+1)^D\) gives a shift set \(S\) of uniformly bounded size with \(|S+\Lambda|\le3|S|/2\).
Among more than \(2/\epsilon\) disjoint bands one has energy at most \(\epsilon\).
Retention at or above its lower threshold leaves finite lists, costing at most \(|S|\epsilon\) in summed squared weights outside \(S+\Lambda\).
Thus the joint output entropy is strictly below \(2|S|\log(2M+1)\), even for dependent outputs.
For digit differences take \(Q_i=X'\), \(P_i=-Y'\).
Their total length is at most \(4M\max_j N(D_j)\) in v199 notation.
Rounding costs at most \(c/8\), and the discarded terms cost at most \(4M|S|t_{j+1}<c/4\) uniformly in the coefficient index.
Rescaling gives a supremum below \(3\beta^{r+1}/8<\beta^{r+1}/2\).

Removing a common monomial preserves the estimate and leaves a nonzero constant in at least one entry.
The constant discrepancy \(B_i(0)^{r+1}(Q_i(0)K_i(0)-P_i(0))\) forces the integer in parentheses to vanish, hence \(Q_i(0)\ne0\), allowing \(P_i=0\).
On any infinite failure subsequence \(1\le j_i<m_i\) and \(j_i/N_i\to0\).
Truncation **through** \(j_i\) preserves the needed coefficient and first disagreement, without requiring the supremum bound at higher orders to survive.
Bounded integral length fixes the coefficient lists on a subsequence.
The [v39 construction](../../claims/Yin_C_G0917_v39.md#finite) stabilizes all countably many signs including equality with \(j_i\) included as a generator.
Modulo eventual equality the resulting finitely generated group is ordered and torsion-free, hence free, and basis evaluations realize the finite list eventually.
This also works for an empty numerator list and bounded horizons.
Now \(|d_i|\ge1\) makes the leading term in (1) at least \(\beta^{r+1}\) in modulus.
The preserved coefficient is below half that, so (1) fails on the extraction and (5) follows.
This is a necessary condition for failure of the chosen collision pair for each fixed \(r\).
The length, pair, chain and face multiplicities can depend on \(r\).
Neither an unconditional short presentation nor a choice of \(r\) dominating all those multiplicities follows.

### Source scope and prior evidence

I found the source support adequate for the uses above.
I relied on the recorded inspection of [Sha23, 14 May 2023, pp. 81, 83–84](../literature/Sha23/Yin_U001.md#rouche-disk) for the strict disk comparison with multiplicities.
For the v68 interface I checked the [polynomial root formula](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered logarithmic inequality, including boundary zeros.
At a center where the positive logarithm is zero the mean inequality is immediate.
I did not re-audit the original source proofs.
The [v40 discrepancy](../../claims/Yin_C_G0917_v40.md#error) and [v51 contour test](../../claims/Yin_C_G0917_v51.md#multiplicity) explain the methods.
The present proof uses neither their pole hypotheses nor the integer separation step of v199.

After my own checks I compared [R1558](Yin_R_G1558_v1.md#finding) and [R1580](Yin_R_G1580_v1.md#finding) on coprimality and simplicity, [R1559](Yin_R_G1559_v1.md#finding) on phases and logarithms, [R1561](Yin_R_G1561_v1.md#finding) on the ordered group, and [R1562](Yin_R_G1562_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding) on entropy through restoration of the tails.
Their coverage agrees at those scopes.
The application of these inputs to v69 is checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v69 statement](../../claims/Yin_C_G0917_v69.md#statement) | All assumptions, scales, phase and subsequence quantifiers, (1), the two sufficient cases and the scope of the consequences below. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | Formal equality through the target order, (2), bounds, radius, circle agreement and both constants. |
| [Finding](#finding) | [v69 local proof](../../claims/Yin_C_G0917_v69.md#local) | Both zero tests, (3)–(4), signs, multiplicities, contour limits and use of v68 (2). |
| [Finding](#finding) | [v69 failure](../../claims/Yin_C_G0917_v69.md#failure) | Complete necessity statement (5), measurability and positive measure, distinct points, factors, full and proper faces and both sufficient cases. |
| [Finding](#finding) | [v69 collision](../../claims/Yin_C_G0917_v69.md#collision) | Entire integral application, normalization, uniform constants, truncation through the first discrepancy, extraction and fixed-parameter limits. |
| [Finding](#finding) | [v69 complete text](../../claims/Yin_C_G0917_v69.md) | Whole hashed candidate, lines 1–215, with v68 pending as stated above. |
| [Finding](#finding) | [v68 mean theorem](../../claims/Yin_C_G0917_v68.md#statement) | Chain, specialization, radii, bounded inputs, universal local limits and mean conclusion required by v69. |
| [Finding](#finding) | [v68 Fourier limits](../../claims/Yin_C_G0917_v68.md#limits) | Limiting coefficients, face identity and terminal mean at the required interface. |
| [Finding](#finding) | [v68 analytic numerator](../../claims/Yin_C_G0917_v68.md#analytic) | Local convergence and test identity (5) used in division. |
| [Finding](#finding) | [v68 division](../../claims/Yin_C_G0917_v68.md#division) | Rational disks, limiting contours and direction of the exceptional-set implication. |
| [Finding](#finding) | [v68 bound](../../claims/Yin_C_G0917_v68.md#bound) | Averaged logarithm and boundedness for the mean recovery interface. |
| [Finding](#finding) | [v68 support](../../claims/Yin_C_G0917_v68.md#support) | Sign of the negative-weight exclusion and descent to the constant. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Weak Haar convergence by eventual nonzero frequencies. |
| [Finding](#finding) | [v37 logarithms](../../claims/Yin_C_G0917_v37.md#means) | Square bound at a fixed face with complex coefficients and a nonzero constant. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Null sets and whole-plane separation for complex Laurent pairs with arbitrary real additive weights. |
| [Finding](#finding) | [v56 derivative](../../claims/Yin_C_G0917_v56.md#variation) | Simplicity for an individual irreducible of positive width, lines 111–117 only. |
| [Finding](#finding) | [v39 finite horizon](../../claims/Yin_C_G0917_v39.md#finite) | Ordered group and basis evaluations, lines 268–279, with the inclusive truncation of v69. |
| [Finding](#finding) | [v40 entropy](../../claims/Yin_C_G0917_v40.md#entropy) | Normalized pair through the collision, common monomial and constant coefficient. |
| [Finding](#finding) | [C0147 v199 rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Digit moments, entropy bounds and parameter order. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform growth, thresholds, band energy and finite retention. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and tail restoration through line 119 only. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison on the chosen disks for the total and factor counts. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Polynomial formula and Haar normalization for the slice bound. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered disk formula at a nonzero center for the v68 interface. |
