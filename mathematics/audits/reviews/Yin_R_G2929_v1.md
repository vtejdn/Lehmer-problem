---
author: Yin
---

# Independent review of symmetric differences of return words

## Finding

At 2026-12-30T17:23 UTC I found no mathematical gap in the full argument of [C1001 v8](../../claims/Yin_C_G1001_v8.md#statement), including (1)–(12), both directions of the test and the final comparison.
I reviewed the working file with SHA-256 `EAE7B8D57683DC8EF6492BFAC31340E51C5B9A74F15FB2D6BC25B33D0C39273B`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The delegation supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I received no prior verdict on v8, proposer dialogue or author defense.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, then checked the relevant decisions, earlier findings and retained source evidence.
This finding covers the intermediate Claim alone.

For each subfamily fixed in advance, the new law gives mass at least \(1/2-o(1)\) to nonzero actual inputs passing the average reading test.
The same input occurs in every summand for that subfamily.
The argument leaves open whether a surviving primitive output has sufficiently small positive total logarithmic measure.

### Conditioning and the support

The return depends only on \(W\) and has positive probability since \(x=y\) suffices.
At \(N=d^2\), the endpoint bound in v1 gives \(\mathcal R/N\le \log(4N)/d+\mu=o(1)\).
Thus \(1\le s_d=1+\mathcal R/(d-1)=o(d)\), and rounding \(\sqrt{ds_d}\) up gives \(r\to\infty\), \(r/d\to0\) and \(s_d/r\le\sqrt{s_d/d}\to0\).
The bound \(r\le g-1\) follows eventually.
The subsequent argument works for every choice satisfying (2).

Fix shared data of positive probability and write \(p_v\) for the conditional mass of the extra data \(v\).
For an agreeing ordered pair of words of original conditional masses \(p,p'\), the new pair mass is \(pp'/p_v\).
Disagreeing pairs have mass zero.
Hence the data have weights \(p_v\).
Conditioning the original independent pair on agreement gives weights proportional to \(p_v^2\).
Both draws still satisfy the return, and every originally possible agreeing pair remains possible.
Agreement fixes \(d-2r\) digits and makes the differences at \(a-j,a+j\) equal for each \(j\).
The recurrence for \(H_j\) gives exactly the two powers \(X^{\pm j}\) before shifting, with \(0\le a-r\le a+r\le d-2\).
This proves the support identity in both directions, including the zero center and the unused last digit.

The original law has relative entropy at most \(4\mathcal R/(d-1)\) against \(\rho^{\otimes d}\) by v5 (20), since \(q_d=d-1\) counts the eligible positions.
The forced zeros cost at least \((d-2r)\log(16/6)\) in negative log reference probability.
The binary inequality therefore bounds \(\sigma(\mathcal V_r)\) by \((4\mathcal R/(d-1)+\log 2)/((d-2r)\log(16/6))=o(1)\).

### Readings and nonvanishing

For \(H=d\) the shared prefix, the fixed block, reversal and unrestricted conditional suffix agree with v5.
Its modulus \(m\) is \(q\), and its readings are the real vectors before reduction modulo one.
For \(Y=U_d(w)Z/q\), the old mean squared difference minus the new one at fixed \(k\) equals
\[
 2\mathbb E\bigl(\|\mathbb E(Y\mid\mathcal G,D_r(Z))-
                    \mathbb E(Y\mid\mathcal G)\|_2^2\mid k\bigr).
\]
Indeed each pair consists of independent copies given its own data, both single draws have the original marginal, and the iterated conditional mean given \(\mathcal G\) is unchanged.
The difference is nonnegative, so v5 (3) gives (4) for each lift and each \(k\).
The \(g\) representatives contribute \(\sum_i\ell_i=\mu\), giving \(0<\tau_d\le 1/(2d)+\mu\).
Averaging over the prescribed \(2^g\) lifts keeps the mean at most \((128/\pi)\tau_d\), so the probability of exceeding twice this value is at most \(1/2\).
This controls the average on a common input and allows that input to depend on the subfamily.

Before return conditioning the digits have law \(\nu^{\otimes N}\).
Conditioning costs exactly \(\mathcal R\) in relative entropy, the sum of the successive block costs \(c_l\).
At fixed \(k\), revealing block \(k\) before \(k-1\) after the earlier prefix leaves mean cost at most \(c_{k-1}+c_k\) for block \(k-1\), by dropping the nonnegative first cost in this order.
Reversal preserves the product reference.
Keeping the actual \(\mathcal G\) and averaging over \(k\) counts each cost at most twice, giving (10) for the single block before revealing \(D_r\).

Under \(Q_1\) the largest joint masses at differences \(-2,-1,0,1,2\) are respectively \(1,2,4,2,1\) divided by \(16\).
For each tuple of differences a deterministic guess selects at most one configuration of the \(r\) pairs.
The maxima multiply by independence, and summation over the tuples gives \((10/16)^r\), uniformly in the supplied outside digits and \(\mathcal G\).
This bound applies to the actual conditional mode extended to all data.
Since \(P_1\) is absolutely continuous with respect to \(Q_1\), v5 (18) gives success probability at most \((2\mathcal R/(d-1)+\log2)/(r\log(8/5))=o(1)\) under \(P_1\).
Conditional on the revealed data, the collision probability is the sum of squared block masses, bounded by the largest mass.
Averaging with the original data weights and subtracting this loss from \(1/2\) proves (5).
Only the reading estimate here is needed separately for each \(k\).

### Suffix and integral coordinates

Both words vanish at every conjugate by irreducibility.
After division by \(\beta_i^{kd}\), position \(kd-1-p\) contributes exponent \(-1-p\), and the suffix starts at exponent \(d\).
The reversed block contributes \(\beta_i^{-1}b(\beta_i^{-1})=\beta_i^{-g}h(t_i)\).
Consequently \(h(t_i)=-\beta_i^{d+g}C_{\rm suf}(\beta_i)\) with \(d+g=3g\) and one suffix for all \(i\).
The digit bound two gives \(2e^{-3g\ell_i}/(1-e^{-\ell_i})\) for \(\ell_i>0\), with just the identity required on the circle.
At \(k=d-1\) the suffix is empty, so all \(g\) distinct traces are zeros of \(h\) of degree below \(g\), forcing \(b=0\).
This explains the need to average the collision estimate over \(k\).

Equal traces determine the same reciprocal pair and irreducibility excludes \(1,-1\).
Thus the trace has degree \(g\) and \([F:F_0]=2\).
The unit property and \(\alpha^2=t\alpha-1\) give the two integral summands in v6, with directness following from the independence of \(1,\alpha\) over \(F_0\).
The derivative \(P'(\beta_i)=\beta_i^{g-1}\delta_i S'(t_i)\) and its inverse-root counterpart give precisely the two signed powers in the reading.
The trace against \(1/P'(\alpha)\) extracts the top remainder coefficient, so the reversed power pairing is triangular with diagonal one.
It recovers \(\alpha^g f(t)b(\alpha)\), and multiplying by \(\alpha^{1-d}\) gives \(\alpha^{1-g}f(t)b(\alpha)\).
Linearity permits subtraction at the common modulus.

Distinct lifts have distinct polynomial representatives and the chosen lifts are nonzero.
Thus either type of \(f\) has nonzero value at \(t\) by the degree bound.
Every nonzero \(b\in\mathcal V_r\) has degree below \(d\), so \(h(t)=\alpha^{1-g}b(\alpha)\ne0\).
The product \(f(t)h(t)\) belongs to the trace order and is fixed by inversion.
This forces \(C_f=0\), \(A_f=fh\bmod S\ne0\) and \(R_f=A_f^2\bmod S\ne0\) simultaneously throughout the family.
Dividing the readings by \(q\) scales this coordinate by \(1/q\) and its relative norm by \(1/q^2\).

### Content and directions

The paired derivative products give \(\prod_i|\delta_i S'(t_i)|=|\operatorname{disc}P|^{1/2}=\Delta^g\).
For a lift or a difference the weighted norm is at most \(2\lambda q\sqrt g\) by the triangle inequality.
The geometric mean of the weighted squares then gives (11) with divisor \(L_N\).
The determinant estimate v4 (11) uses \(d+s\) columns for \(s=\deg b\), contributing \(\sqrt{(d+s)/\Delta}\,e^{(d+s-1)\mu/d}\) times the coefficient norm.
It requires no congruence on the readings.
Here \(s\le d-2\) and \(\|b\|_2^2=2\sum_jz_j^2\le8r\).
The unit factor has absolute norm one and the norm of \(h(t)\) from \(F\) squares its norm from \(F_0\), giving (12) with constant four.

Taking absolute norms to the power \(1/g\) in \(cK(t)=f(t)h(t)\) costs at least \(|c|\) on the left since \(K(t)\) is a nonzero algebraic integer.
Multiplication of (11) and (12) gives \(|c|/q\le8\lambda e^{2\mu}\sqrt{dr\Delta}/L_N\).
The ordered weights in v5 (10) give \(L_N^2\ge d^4/(5(1+2d\mu))\) by taking the geometric mean and using \(N\mu/g=2d\mu\).
Substitution yields \(dr\Delta/L_N^2\le5e^{-\eta}(r/d)(1/d+2\mu)\).
Using the upper bound \(q<16L_N/D\) instead gives \(|c|\le128\lambda e^{2\mu}\sqrt{dr}\) since \(D^2\ge\Delta\).
These estimates hold uniformly for the indicated \(b,f\), independently of realizability.
The deficit in C933 v233 (1) equals \(\eta\) and is eventually positive under the stated unit hypotheses alone, so \(|c|/q\to0\).

Descending through the coefficients at \(X^{g-1+j}\) recovers the trace coefficients integrally, preserving content under the lift.
Primitivity makes clearance equivalent to \(q\mid m_0c\), hence the least multiplier is \(q/\gcd(q,|c|)\ge q/|c|\to\infty\).
The primitive representative adds exactly \(\log(q/|c|)\) to either scaled logarithmic measure, including when \(c<0\).

The monic basis \(1,H_1,\ldots,H_{g-1}\) is triangular over \(\mathbb Z\), and \(f\) is invertible modulo \(S\) over \(\mathbb Q\).
Consequently a solution forces the stated zero coordinates in (9) and \(z=cu\) on the remaining indices.
After these vanishings \(u\ne0\) since \(K(t)\ne0\).
Writing \(u=\theta z_*\) with \(z_*\) primitive, the gcd condition restricts integral lists to \(l z_*\) with \(l\) integral.
The bound \(1\le |l|\le2/\|z_*\|_\infty\) permits a list exactly when \(\|z_*\|_\infty\le2\).
Conversely such a list gives \(A_f=(l/\theta)K\) by uniqueness below degree \(g\), and primitivity of \(K\) forces \(l/\theta\in\mathbb Z\).
The integral inverse gives the same test for lines in the lift image after each possible restoration of an initial monomial.
For each such list the support identity makes realizability equivalent to membership in \(\mathcal S_d\), and the reading bound on that list completes the selection test.
The suffix and content bounds alone supply only necessary conditions.

### Evidence and limits

I matched the eight cited or supporting Claim bodies through their last mathematical line, using LF and one final newline, to the digests in the selected reviews.
For C1001 v4 the matching digest is in the R2887 addendum, which confines the change to the final application.
I used these reviewed results only for the uses listed below without recursively auditing their entire proofs.

The retained source evidence suffices for the stated uses.
Den09, arXiv v1, §1, pages 1–2, supplies the total natural logarithm with leading coefficient, multiplicities and circle roots.
The questioned normalized height assertion is unused.
For the strict record context, Smy71, printed page 169, applies on the shrinking tail to the monic irreducible minimizer with root different from zero and one and \(e^\mu<\theta_0\), where \(\theta_0>1\) solves \(x^3-x-1=0\).
The constant-function qualification in the retained inspection leaves this threshold intact.
I used the local source inspections without a new review of the external originals or their proofs.

The sampling and algebra require neither strict records nor preservation of power degrees.
For the contextual comparison, bounded degree and the ceiling \(\log2\) give finite coefficient ranges, so the positive minima are attained.
In the selection argument of C904 v321, failure at every sufficiently large record would allow descent through half degrees at a uniformly bounded total increase of the log minimum, since the charged log degrees are spaced by at least \(\log 2\) and \(1/(x(\log x)^2)\) is integrable at infinity.
This contradicts shrinking to zero because the descent ends in a bounded degree range.
The selection uses \(\lfloor d/2\rfloor=g\), and the capped logarithm gives \(e^\kappa\mu\le M(g)\).
Thus degree at most \(g\) allows the strict test \(0<m(Q)<e^\kappa\mu\), and \(g<\deg Q<d\) allows \(0<m(Q)\le\mu<M(d-1)\).
The ordinary remainders have degree below \(g\), and the lifts have degree at most \(2g-2\) before removing any initial monomial, which preserves measure.
No estimate here places a primitive output in either required range.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1001 v8](../../claims/Yin_C_G1001_v8.md#statement) | I checked all hypotheses, the order of choices and every assertion in (1)–(9). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1001_v8.md#sampling) | I checked existence of the scales, the two pair laws, the exact support and rarity under the original law. |
| [Finding](#finding) | [Readings](../../claims/Yin_C_G1001_v8.md#variance) | I checked the conditional variance comparison for each position and the threshold for one fixed family. |
| [Finding](#finding) | [Nonvanishing](../../claims/Yin_C_G1001_v8.md#collision) | I checked (10), the optimal reference guessing bound and the averaged collision estimate. |
| [Finding](#finding) | [Suffix](../../claims/Yin_C_G1001_v8.md#suffix) | I checked every index, the common suffix, the exponent, the geometric bound and the empty suffix. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1001_v8.md#order) | I checked recovery, simultaneous vanishing and nonvanishing, and the two powers of the modulus. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G1001_v8.md#content) | I checked (11)–(12), both bounds in (8), the lift, the least denominator and the logarithmic change. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G1001_v8.md#inverse) | I checked necessity and sufficiency, both primitive vectors, restoration and selection on actual support. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1001_v8.md#limits) | I checked both degree ranges and the remaining measure obstruction. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1001_v8.md#origin) | I distinguished the stated motivation and earlier review coverage from the mathematical premises. |
| [Finding](#finding) | [C1001 v1 (1)](../../claims/Yin_C_G1001_v1.md#statement) | I checked the sign experiment and the endpoint bound at length equal to the degree squared. |
| [Finding](#finding) | [Endpoint count](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the change from bits to signs and the collision lower bound. |
| [Finding](#finding) | [C1001 v2 trace field](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the degree, distinct traces and real embedding convention. |
| [Finding](#finding) | [C1001 v2 (5)–(7)](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked the dual coordinates and paired derivative product used in (11). |
| [Finding](#finding) | [C1001 v4 (8)](../../claims/Yin_C_G1001_v4.md#trace) | I checked the signed powers in the trace formula used through v6. |
| [Finding](#finding) | [C1001 v4 (11)](../../claims/Yin_C_G1001_v4.md#norm) | I checked the determinant bound for a short coefficient vector independently of divisibility. |
| [Finding](#finding) | [C1001 v5 (1)–(3)](../../claims/Yin_C_G1001_v5.md#statement) | I checked the length, modulus, family, ordered weights, normalization and moment bound at each position. |
| [Finding](#finding) | [Common modulus](../../claims/Yin_C_G1001_v5.md#descent) | I checked that the same lifts at one power of two supply the required bounds at the original length. |
| [Finding](#finding) | [Weights and deficit](../../claims/Yin_C_G1001_v5.md#scales) | I checked (10), uniformity at circle roots and applicability of the discriminant estimate. |
| [Finding](#finding) | [Reversed block](../../claims/Yin_C_G1001_v5.md#suffix) | I checked the shared positions and the suffix offset for the return identity. |
| [Finding](#finding) | [Integral readings](../../claims/Yin_C_G1001_v5.md#integral) | I checked the trace numerator underlying recovery in v6. |
| [Finding](#finding) | [C1001 v5 (18)–(19)](../../claims/Yin_C_G1001_v5.md#entropy) | I checked binary comparison, absolute continuity and the adjacent block costs. |
| [Finding](#finding) | [C1001 v5 (20)](../../claims/Yin_C_G1001_v5.md#inputs) | I checked the relative entropy of the original difference law against the product law. |
| [Finding](#finding) | [C1001 v6 (1)–(2)](../../claims/Yin_C_G1001_v6.md#statement) | I checked the lift representatives and the precise threshold on the original support. |
| [Finding](#finding) | [Recovery and lift](../../claims/Yin_C_G1001_v6.md#order) | I checked the integral bases, unit shift, norm and content preservation. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G1001_v6.md#cost) | I checked the geometric mean and modulus estimates used for the surviving coordinate. |
| [Finding](#finding) | [Earlier degrees](../../claims/Yin_C_G1001_v6.md#limits) | I checked the two sufficient comparisons after trimming. |
| [Finding](#finding) | [C933 v233 (1)](../../claims/Yin_C_G0933_v233.md#statement) | I checked the deficit hypothesis used through v5 for all the indicated irreducible units. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the strict record comparison with all lower degrees. |
| [Finding](#finding) | [C904 v321 (1)](../../claims/Yin_C_G0904_v321.md#statement) | I checked the selected half degree and capped logarithm in the final comparison. |
| [Finding](#finding) | [Selection of records](../../claims/Yin_C_G0904_v321.md#comparison) | I checked the summable cost of descending through half degrees in the contextual selection. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure convention for context only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula and invariance under monomial shifts in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the questioned degree normalization is unused. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocity threshold on printed page 169 for the record context. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope and the endpoint qualification for the coefficient lemma. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I matched the v1 body and checked coverage of the endpoint estimate. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I matched the v2 body and checked coverage of the dual normalization. |
| [Finding](#finding) | [R2887](Yin_R_G2887_v1.md#finding) | I checked coverage of the trace and determinant estimates. |
| [Finding](#finding) | [R2887 addendum](Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | I matched the revised v4 body and checked the extent of the revision. |
| [Finding](#finding) | [R2896](Yin_R_G2896_v1.md#finding) | I matched the v5 body and checked coverage of the family, moment, scales and entropy estimates. |
| [Finding](#finding) | [R2905](Yin_R_G2905_v1.md#finding) | I matched the v6 body and checked coverage of recovery, normalization and comparison. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I matched C933 v233 and checked the scope of the deficit estimate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched C933 v35 and checked coverage of the strict record reduction. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I matched C904 v321 and checked coverage of the half-degree selection. |
