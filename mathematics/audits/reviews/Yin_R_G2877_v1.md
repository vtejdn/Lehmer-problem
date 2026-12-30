---
author: Yin
---

# Independent review of biased characters at a common dyadic modulus

## Finding

At 2026-12-30T12:26 UTC I found no mathematical gap in (1)–(3) or their supporting arguments (4)–(14) in [C1001 v2](../../claims/Yin_C_G1001_v2.md#statement).
This finding covers the entire 365-line working candidate with SHA-256 `158ADD7C77E2362FB523FE6B3F06FBF273B20CAD346A59B45FE110A82F030867`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, questions and Task context without proposer dialogue, a defense or a prior verdict on v2.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories and selectors withheld.
I then compared the relevant decisions, earlier findings, source inspections and exact supporting passages, including the norm-grid proof placed after its historical decisions.
The review covers this intermediate result and its stated conditional implication only.

### The real space and the character group

Inversion fixes \(t\), and \(\alpha\) satisfies \(X^2-tX+1=0\) over the fixed field.
Since inversion moves \(\alpha\), the extension has degree two over \(\mathbb Q(t)\) and the negative eigenspace of inversion is \(\delta\mathbb Q(t)\).
The \(g\) distinct pair traces exhaust the conjugates of \(t\), so their monic polynomial \(S\) is irreducible and integral.
For a real trace in \((-2,2)\) the two reciprocal roots are conjugate and \(\delta_i\) is purely imaginary.
Conjugation then takes the selected coordinate to its negative, giving exactly the line \(\delta_i\mathbb R=\mathrm i\mathbb R\).
A real trace outside \([-2,2]\) gives a real line, and the endpoints are excluded by irreducibility.
For nonreal conjugate traces the two choices of representatives permit \(\delta_{i'}=\pm\overline{\delta_i}\).
The conjugacy relation holds on the quotients by these factors and leaves two real dimensions per such pair.
Thus the chosen real metric counts one coordinate per reciprocal pair, including both members of each nonreal trace pair.

The recurrence for \((\alpha^k-\alpha^{-k})/\delta\) and \(p_d=1\) give a unit triangular basis change from \(\delta t^{h-1}\) to \(e_h\).
In v1 the full translates of \(P\) vanish in the positive lag sum and the partial translates give \(b_h\).
The diagonal of \(W(\alpha^{-1})U(\alpha)\) vanishes, giving \(2Z=B-\iota B\) with \(B=B(U,W)\).
Since \(\iota b_h=-p_h-b_{d-h}\), both \(h\) and \(d-h\) give \(e_h=b_h+b_{d-h}+p_h\), with just one contribution at \(g\).
Modulo two, \(c_h\) is \(Q(1)\) minus the coefficient of degree \(h\) in \(P(X)Q(X)Q(X^{-1})\).
Symmetry pairs the coefficients about \(g\), and the middle coefficient reduces to \(p_g Q(1)\).
This proves (4) with the central entry \(c_g\equiv(1-p_g)Q(1)\pmod 2\).

The condition \(Z\in m\Lambda\) requires every entry of \(VU_J\) to be divisible by \(2m\).
The ambient group \(\Lambda'/m\Lambda\) has order \(2m^g\) even if all returns lie in the first of the two cosets of \(\Lambda\) in \(\Lambda'\).
Its annihilator in the indexing lattice is \(m(\Lambda')^*\), with the last dual coefficient divisible by \(2m\) and the others divisible by \(m\).
In particular the two characters at \(m=1\) have means \(1\) and \(2\rho_1-1\).
If \(p_g\) is odd both means equal one.
For any \(m\), conditioning on \(W\) leaves independent signs precisely on \(J\), producing the signed cosines with angle \(\pi a\cdot v_j/m\).
Adding \(m\) to the last coordinate multiplies this conditional product by \((-1)^{\sum_{j\in J}V_{gj}}=(-1)^{c_g}\), so the two lifts cancel for odd parity and agree for even parity.
At a fixed common endpoint, subtraction of a single reference value of \(R/4\) puts each word's value in \(\Lambda'\).
The two shifted values are independent with the same law, so their difference has character mean equal to a squared modulus.
Averaging proves positivity, and summing the characters gives (1) with the full factor \(2m^g\).
Multiplication of all coordinates by \(k\) is injective into the group at \(km\) and preserves the values, proving monotonicity.

### Discriminants and separation

Write \(H=|P(1)P(-1)|=\prod_i|\delta_i|^2\).
The conjugate trace rows in the Vandermonde matrix have equal weights \(|\delta_i|^2=|t_i^2-4|\), so its weighted Hermitian Gram matrix is already real.
This gives \((\operatorname{vol}\Lambda)^2=H|\operatorname{disc}S|\) without a further factor at complex places.
At a root \(\beta_i\), differentiation gives \(\beta_i^{g-1}\delta_i S'(t_i)\).
Multiplication of absolute values over each reciprocal pair cancels the powers of \(\beta_i\), giving \(|\operatorname{disc}P|=H|\operatorname{disc}S|^2\).
Thus the volume is \((H|\operatorname{disc}P|)^{1/4}=D^g\).

In (6) the quotient \(w_i/\delta_i=\overline{b(t_i)/S'(t_i)}/|\delta_i|^2\) obeys exactly the trace reality conditions.
The real pairing recovers the top coefficient of \(bf\bmod S\) by interpolation.
On monomials the entries below total degree \(g-1\) vanish and those at degree \(g-1\) equal one, so reversal gives a unimodular matrix.
This proves that (6) exhausts the real dual.
For \(b\ne0\) of degree below \(g\), the numerator product has modulus at least one by the integral field norm.
The denominator product is \(\sqrt H\,|\operatorname{disc}S|=|\operatorname{disc}P|^{1/2}\).
Taking the geometric mean of the squared coordinates gives \(\|w\|^2\ge g|\operatorname{disc}P|^{-1/g}=g/\Delta^2\).
Each conjugate pair of nonreal traces contributes the square of its common weight to the real determinant of \(K\).
Hence \(\det K=\prod_i T_{\beta_i}=L^{2g}\), and inserting the weights gives (8).

The full Vandermonde row lengths are at most \(\sqrt d\max(1,|\beta|)^{d-1}\), and \(|1-\beta^2|\le2\max(1,|\beta|)^2\).
These give \(\Delta\le d e^{2\mu}\) and \(\sqrt\Delta\le D\le\sqrt{2\Delta}\,e^{\mu/d}\) since \(H\) and the absolute discriminant are positive integers.
For \(\ell_\beta=|\log|\beta||\) reciprocity gives \(\sum_\beta\ell_\beta=2\mu\) and \(\max_\beta\ell_\beta\le\mu\).
In v1, keeping lags through \(\lfloor n/(2(1+n\ell_\beta))\rfloor\) retains at least \(n/(4(1+n\ell_\beta))\) lags eventually, each with \(n-k\ge n/2\) and weight at least \(e^{-1}\).
Together with the pair probability bound below, this gives \(T_\beta\gg n^2/(1+n\ell_\beta)\).
Taking products and using the arithmetic mean of \(1+n\ell_\beta\) gives (9), in particular
\[
 \frac{L}{2\Delta\sqrt{n/g}}\gg
 \frac{e^{-2\mu}}{\sqrt{d^{-1}+2\mu}}\longrightarrow\infty .
\]

### Conditional second moment and Gaussian localization

Write \(p(F)\) for the unconditioned return probability after deleting positions in \(F\).
The zero-tilt factors in C419 are squared real cosines in \([0,1]\), so deleting factors cannot decrease the integral and \(\Pr(i,j\in J\mid\mathcal E)=p(\{i,j\})/(4p(\varnothing))\ge1/4\).
In the list omitting \(j\), the absolute product bound at real tilt \(s\) adds \(\sinh^2(su_i/2)\) to each zero-tilt factor.
Comparing quadratic coefficients gives the second moment bound \(\sum_{i\ne j}|u_i|^2p(\{i,j\})/2\) with the return indicator, adding the real and imaginary estimates for complex \(u_i\).
Forcing the omitted digit to vanish supplies a further factor \(1/2\).
At a hole, \(W(\beta^{-1})=0\) replaces the subtracted tail by the preceding terms in \(2Z(\beta)\), and inversion handles exterior roots.
Averaging over the independent signs kills the cross terms between holes, giving \(T_\beta/4\) with ordered pairs.
The real trace in (10) is therefore at most \(g/4\) in the selected \(g\) coordinates.

For (11) I checked C345 v917 (3) by unfolding a fundamental cell and using the Gaussian transform with phase factor \(e^{2\pi\mathrm i\langle w,b\rangle}\).
The transform follows by integration by parts in one dimension and products in orthonormal coordinates.
With lattice \(mA^{-1/2}\Lambda\), shift \(A^{-1/2}Z\) and parameter \(\lambda^2\), the dual variable is \(A^{1/2}w/m\) and the covolume is \(m^gD^g/L_A^g\).
The phase angle is \(2\pi\langle w,Z\rangle/m\), and solving for the dual sum gives exactly the prefactor in (11).
Gaussian decay and finite support justify the exchanges.

Pairing \(u\) and \(-u\) on the primal side gives the full centered sum times at least \(\exp(-\pi\lambda^2\langle Z,A^{-1}Z\rangle)\).
Since \(\pi\lambda^2=2\) and \(\operatorname{tr}(A^{-1}C)\le g/4\), Jensen's inequality gives \(e^{-g/2}\Theta\).
At zero shift the change \(\lambda\mapsto\sqrt2\lambda\) enlarges the prefactor by \(2^{g/2}\) and decreases every nonconstant primal term.
Thus the outer tail costs at most \(e^{-\pi g/2}2^{g/2}\Theta\), and small character means cost at most \(e^{-g}\Theta\).
Relative to \(e^{-g/2}\Theta\) these give precisely \(\epsilon_g\) in (12).
The primal term at zero gives \(\Theta\ge(\lambda m D/L_A)^g\).

Two representatives of the same character would differ by an element of \(m(\Lambda')^*\subseteq m\Lambda^*\).
For a nonzero difference the transformed length is at least \(m\sqrt g L/\Delta>2\lambda m\sqrt g\) eventually, uniformly for \(A\ge K\).
Thus the retained points represent distinct indices, and positivity permits removing the Gaussian weights and bounding their sum by the full character sum.
Open balls of radius \(\sqrt g L/(2\Delta)\) about the transformed points are disjoint by (8), giving (13) by the volume ratio.
With \(A=K\), dividing (12) by \(2m^g\) gives the bound in (2) for \(\rho_m\).
For each fixed sufficiently large \(d\), take \(2m\) above the largest possible absolute entry of \(VU_J\).
Then \(\rho_m=\rho_\infty\), and the relative error \(\epsilon_g\) is independent of that choice.

### The small modulus and the two parity classes

I checked v1 (4) against its proof and [R2876](Yin_R_G2876_v1.md#finding).
The first 27,798 bytes of the current v1 file have the exact SHA-256 recorded there, before the appended assessment history.
The selected decision binds the same statement, detection, counting and uniformity sections.

In C281 the centered bit sums have coordinate radii \(n\max(1,|\beta|)^{n-1}/2\).
Half-open cells of width one on a real axis and \(1/\sqrt2\) on each complex axis force all conjugates of a difference within one cell to have modulus below one.
The integer norm excludes a nonzero difference, and the product count is at most \((4n)^d e^{(n-1)\mu}\).
Changing bits to signs preserves the support size, so the reciprocal return probability is at most this count by Cauchy–Schwarz.
Its logarithm is \(o(n)\).

For a nonzero frequency modulo \(m\), the first nonzero coefficient \(t_b\) of \(F_t/P\) occurs at \(1\le b\le g\) because \(p_0=1\).
The fresh digit at \(j-b\) has largest atom after multiplication at most \(1/2\), even at additive order two.
Thus the conditional mean of \(2^{-Y_j}\) is at most \(3/4\).
When digit \(j\) is exposed, \(Y_j\) is already known and the conditional mean of \((4/3)^{Y_j}2^{-Y_j\mathbf1_{\{W_j=0\}}}\) is one.
With \(N=n-b\), the two failure bounds are \(2^{N/4}(3/4)^N\) and \(2^{N/16}(3/4)^{N/4}\).
Both decay exponentially, so the union over at most \((64n)^{g+1}\) choices and conditioning on return leave an exponentially small exception to detection at \(n/32\) holes.

Before full rank the next sampled column raises the rank with conditional probability at least \(1/32\) for each prime divisor.
Counting draws after full rank as successes gives failure probability at most \(2^g(1-1/64)^{128g}\le 2^g e^{-2g}\) per prime.
The union costs less than \(1/4\) eventually, and a kernel modulo a composite would contain an element of prime order contradicting the corresponding rank.
For \(B_m(t)\le u\) the sampled squared sum is at most \(4(128g)u\) with probability at least \(3/4\).
Counting centered integer vectors on the joint event of probability at least \(1/2\) by the weight \(e^{-\|z\|^2/(1+u)}\) gives v1 (15).
Writing \(\eta=1/32\), the logarithmic count in the shell starting at \(2^l\eta\) is at most \(1024g\,2^l\).
The cosine bound in v1 (16) gives exponent at most \(-2^{l+1}\eta n/m^2\), and \(\eta n/m^2\ge2048g\) throughout the stated small range.
Summation leaves \(O(e^{-c n/m^2})\), including the exceptional words after multiplication by \(m^g=e^{o(n)}\).

An odd entry of \(V\mathbf1\) excludes every congruence.
When every entry is even, the sign equation reduces to \(V\xi=V\mathbf1/2\bmod m\) for independent fair bits.
The conditional main term after scaling by \(m^g\) is therefore the parity indicator, whose mean is \(\rho_1\).
At the specified \(m_0\), (1) consequently gives total mass \(2m_0^g\rho_{m_0}=2\rho_1+O(e^{-c n/m_0^2})\le2+o(1)\).
This uses \(n/m_0^2\ge2^{16}g\) and includes both possible central parities.

### Descent at a common modulus

For \(A=K+4C\) the eigenvalues of \(K^{-1/2}CK^{-1/2}\) have sum at most \(g/4\), so \(\det A/\det K\le2^g\) and \(L_A\le\sqrt2 L\).
For a fixed retained lift \(w\), the square of a centered reading modulo \(m\) is at most the square of the original integer reading.
The sign average in (4) gives
\[
 n\mathbb E B_m(a)\le \mathbb E\sum_{j\in J}\langle w,z_j\rangle^2
 =4\langle w,Cw\rangle\le\langle w,Aw\rangle\le 2gm^2/\pi .
\]
The same lift \(w\) satisfies \(\Phi(w/m)\ge e^{-g}\) under the original return law.

The bounds on \(D,\Delta\) and (9) give \(M>m_0\) eventually, and \(L\le n\), \(D\ge1\) give \(O(\log d)\) possible stops.
At \(M\), (12) supplies mass at least \((1-\epsilon_g)(8/\sqrt{\pi e})^g\).
For even \(m\) all coordinate periods are even, so an old index has every lift in \(2\Lambda^*\).
Dividing \(w\) and \(m\) together preserves \(w/m\) and the radius condition for the same \(A\).
At a fixed stopping modulus multiplication by \(M/m\) recovers the original index, so there is no merging within that stop.
The total mass reaching \(m_0\) is bounded by the preceding calculation.
Since \(8/\sqrt{\pi e}>2\), the mass per stop averaged over the higher levels exceeds \(2^g\) eventually.
Each summand is at most one, so one such level has at least \(2^g\) distinct new indices satisfying both bounds there.
At this same level (13) gives \(2\le1+2\lambda m\Delta/L\), hence \(m\ge L/(2\lambda\Delta)\ge L/(2\Delta)\).
The first power of two at least \(8L/D\) is strictly below \(16L/D\), proving the other endpoint.

### Source evidence and scope

The prefixes of C345 v917 and C933 v35 preceding their assessments also match the digests in [R1583](Yin_R_G1583_v1.md#finding) and [R1890](Yin_R_G1890_v1.md#finding) respectively.
I checked the Gaussian phase and volume and the strict-record argument directly before comparing those findings.
The Tao09 attribution and Nat26 scalar theta formula agree with the Gaussian normalization used in C345, which proves the required lattice identity locally.
I used the retained source inspections at the indicated passages without a fresh audit of external originals.

Den09 and Smy08 give the total natural logarithm with multiplicities and leading coefficient.
The normalized height assertion questioned in Den09 is unused.
At multiplicative measure at most two, a degree \(j\) polynomial has coefficient bounds \(2\binom ji\), so minima through each bounded degree exist with the constant two as competitor.
Failure of the common gap forces infinitely many strict drops tending to zero.
Below \(\log 2\) a minimizer at a drop has unit leading coefficient, no removable zero root and constant coefficient of modulus one.
Additivity rules out a proper factorization by a smaller-degree positive competitor.
After choosing the monic sign, I accept Smyth's theorem as recorded for the published 1971 edition, page 169.
The root is an algebraic integer other than zero or one and \(e^\mu<\theta_0\) eventually, giving exact reciprocity and \(p_0=1\).
The source's constant-function qualification does not enter this application.
Absence of the roots \(1,-1\) gives even degree.
For the additional power condition, if \(F=\mathbb Q(\alpha^k)\) were a proper subfield, equal moduli above each embedding of \(F\) give \(m(P)=[F:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=N_{\mathbb Q(\alpha)/F}\alpha\).
This lower-degree unit contradicts strict decrease even at equality of the measures.
The proof of (1)–(14) uses only the sequence hypotheses in v2.

For each counted index separately, if the signed cosine product is at least \(e^{-g}/2\) with probability \(p\), its expectation is at most \(p+(1-p)e^{-g}/2\).
Consequently \(p\ge e^{-g}/(2-e^{-g})\), with no simultaneous event asserted.
The retained representatives satisfy \(\|w/m\|\le\lambda\sqrt{g/\min_\beta T_\beta}=o(1)\) by the root estimates above.
A count strictly below \(2^g\) at every dyadic modulus in the interval along a subsequence of each shrinking strict record sequence would contradict (3).
The proof supplies no such upper bound and gives no conclusion on either alternative of the common contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question in v2](../../claims/Yin_C_G1001_v2.md#origin) | The introductory comparison uses the cumulative excess from v1 and asks for a common modulus. |
| [Finding](#finding) | [C1001 v2](../../claims/Yin_C_G1001_v2.md#statement) | I checked the sequence hypotheses, conditioning, character classes, normalizations and all quantifiers of (1)–(3). |
| [Finding](#finding) | [Real space and parity](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked every root type, the integral basis, (4), the extension of index two, positivity and orthogonality. |
| [Finding](#finding) | [Covolume and dual](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked both discriminants, interpolation, exhaustion of the dual and the weighted and unweighted estimates in (5)–(9). |
| [Finding](#finding) | [Gaussian localization](../../claims/Yin_C_G1001_v2.md#localization) | I checked the trace, change of variables, centered comparison, discarded mass, distinctness, packing and the finite support passage to (2). |
| [Finding](#finding) | [New indices](../../claims/Yin_C_G1001_v2.md#new) | I checked (14), the determinant cost, preservation of both bounds upon division, injectivity at each stop and both endpoints of (3). |
| [Finding](#finding) | [Implication and limits](../../claims/Yin_C_G1001_v2.md#scope) | I checked the individual probability estimate, the size of the real representatives and the conditional contradiction on strict records. |
| [Finding](#finding) | [C1001 v1](../../claims/Yin_C_G1001_v1.md#statement) | The sign model, quotient, ordered pair weights, conditional probabilities and uniform range coincide with those used in v2. |
| [Finding](#finding) | [Endpoint and positive lags](../../claims/Yin_C_G1001_v1.md#endpoints) | Monic division, the support bound and the vanishing diagonal give the return cost and the sign in (7). |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G1001_v1.md#basis) | The truncated translates and inversion identity give both contributions to each paired coordinate. |
| [Finding](#finding) | [Central parity](../../claims/Yin_C_G1001_v1.md#parity) | The congruences in (9) distinguish the paired rows and the single central row. |
| [Finding](#finding) | [Conditional moment](../../claims/Yin_C_G1001_v1.md#moment) | I checked the single and double deletion factors and (11) at each selected embedding. |
| [Finding](#finding) | [Trace field](../../claims/Yin_C_G1001_v1.md#packing) | The quadratic extension gives real dimension \(g\) for the negative eigenspace. |
| [Finding](#finding) | [Root estimates](../../claims/Yin_C_G1001_v1.md#radii) | The lag cutoff and product over all embeddings yield (12)–(13) and the growth of the lower endpoint. |
| [Finding](#finding) | [Detection of residues](../../claims/Yin_C_G1001_v1.md#holes) | I checked both conditioning steps, the case of additive order two and the cost of the union in (14). |
| [Finding](#finding) | [Small readings](../../claims/Yin_C_G1001_v1.md#frequencies) | I checked the rank estimate for every prime divisor, injectivity and the sampled vector count in (15). |
| [Finding](#finding) | [Small moduli](../../claims/Yin_C_G1001_v1.md#uniform) | I checked the parity indicator, Fourier normalization, shell sum and exceptional probability in (4) and (16). |
| [Finding](#finding) | [Earlier cumulative bound](../../claims/Yin_C_G1001_v1.md#lifts) | Telescoping the ratios with (3) and (4) gives the cumulative excess cited in the introduction. |
| [Finding](#finding) | [Selected v1 decision](../../claims/Yin_C_G1001_v1.md#decision-ordered-correlations) | I checked the selected argument sections and adoption of the R2876 finding. |
| [Finding](#finding) | [R2876 v1](Yin_R_G2876_v1.md#finding) | I matched the reviewed prefix and compared its independent checks of the conditional law, moments, radii and small-modulus estimate. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | The real and complex cell counts bound the bit support and hence the cost of conditioning on return. |
| [Finding](#finding) | [C419 v1](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | The original independent digit product at endpoint zero gives the deletion expansion used in v1. |
| [Finding](#finding) | [C345 v917](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3) for a translated full lattice in its real span at the two Gaussian scales used in v2. |
| [Finding](#finding) | [R1583 v1](Yin_R_G1583_v1.md#finding) | I verified the input digest and compared the transform, phase and covolume in C345 v917 (3). |
| [Finding](#finding) | [Tao09 attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | The retained reading identifies Section 3, Exercise 41 for the scalar Gaussian transform. |
| [Finding](#finding) | [Nat26 U003](../literature/Nat26/Yin_U003.md#nat26-u003) | DLMF 1.2.8 formulas 20.2.3 and 20.7.32 give the scalar normalization as a cross-check. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 gives the one-variable natural logarithm including the leading coefficient. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | The root product, multiplicativity and coefficient bound apply to unrestricted integer competitors. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction in (9) to shrinking strict records satisfying the hypotheses of v2. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared its independent check of the strict drops, reciprocity and the degree of powers. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold in the theorem on page 169 gives positive reciprocity. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The recorded inspection of printed pages 169–175 covers the theorem and identifies the unused endpoint. |
| [Finding](#finding) | [Smy71 U001 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the nonzero constant term requirement and the scope of the coefficient lemma qualification. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The relative norm calculation in (17)–(19) gives the degree drop and exact multiplicity for the additional record property. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-reviewed norm identity with the embedding product used for the record property. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The cited continuation identifies the individual Task for context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure for the conditional implication only. |
