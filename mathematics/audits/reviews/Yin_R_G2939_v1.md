---
author: Yin
---
# Additive generation by short character lifts on symmetric returns

## Finding

At 2026-12-30T18:33 UTC I found no mathematical gap in (1)–(7) of [C1001 v10](../../claims/Yin_C_G1001_v10.md#statement), the estimates (8)–(25) or the stated limits of the proof.
I checked the entire 638-line working candidate at SHA-256 `2B9EBEDD8DF3CA7F98F17240A4ACECA4AAC259E8EDD69262C960F8E0CBAFC76D`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in proof development or repair.
The delegation supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I received no prior finding on v10, development discussion or author defense.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, then compared the applicable decisions, earlier findings and source evidence.
This finding covers the intermediate Claim alone.

For each sufficiently late polynomial one can fix the entire group at the initial modulus with every prescribed shorter length before choosing \(r\).
For each admissible sequence of \(r\), the same event of lists gives both bounds in (3) and additive generation of \(R\) on every list in that event.
The three inequalities in (5) jointly suffice for (6) on a specified list in this event.
The proof leaves the existence of such a list open.

### The two orders and the metric

Inversion moves \(\alpha\) and fixes \(t\), and \(\alpha^2-t\alpha+1=0\) gives \([F_0(\alpha):F_0]=2\).
The \(g\) distinct pair traces exhaust the roots of \(S\).
The unit property gives \(O=R\oplus\alpha R\).
At a real trace the selected coordinate in \(\mathcal V\) is real or purely imaginary according to the root, and a nonreal conjugate pair contributes two real dimensions with equal weights.
Dividing \(w_i(f)\) by \(\delta_i\) gives \(\overline{f(t_i)/S'(t_i)}/|\delta_i|^2\), which satisfies the trace reality conditions.
Pairing against \(\delta a(t)\) extracts the coefficient of degree \(g-1\) in \(fa\bmod S\) by interpolation.
Reversing one monomial basis makes this matrix triangular with diagonal one, proving the additive isomorphism with the actual order \(R\).

Put \(H=|P(1)P(-1)|=\prod_i|\delta_i|^2\) temporarily.
The real Gram determinant gives \((\operatorname{vol}\Lambda)^2=H|\operatorname{disc}S|\).
The paired derivatives of \(P\) give \(|\operatorname{disc}P|=H|\operatorname{disc}S|^2\), so \(\operatorname{vol}\Lambda=D^g\).
Together with \(\det K=\prod_iT_i=L_N^{2g}\) this gives covolume one for both scaled dual lattices in (8).

On all \(d\) embeddings of \(O\), the original volume is \(\Delta^g\) and the metric rescales it by \(\prod_i L_N^2/(\Delta T_i)=\Delta^{-g}\).
The weights agree on conjugate embeddings, so multiplication by the unit \(\alpha\) is a normal integral automorphism with expansion \(\mu\).
Irreducibility over \(\mathbb Q\) makes every proper filtration cut noninvariant.
In C926 v1 the sum of the cut jumps weighted by the crossing ranks is at most the expansion, so the slope spread is at most \(\mu\).
The rank-weighted mean is zero, giving the lower volume \(e^{-k\mu}\) for every rank \(k\), including nonsaturated sublattices.
The two values on \(\delta R\) are opposite, so restriction to one per pair and the new scaling multiply every length by \(\sqrt\Delta/(\sqrt2D)\).
This gives the first assertion of (8) for every sublattice of \(L^*\).
The absolute field norm of a nonzero element of \(\delta R\) is the square of the selected product of moduli and is at least one.
The geometric mean of the new multipliers is \(1/D\), giving \(b_1\ge\sqrt g/D\).

I accept the one-variable formula in Den09, arXiv v1, §1, pp. 1–2, with natural logarithms, leading coefficient, multiplicities and integrable circle zeros.
The height in Smy08, arXiv v2, is \(\mu/d\) for this primitive minimal polynomial.
This avoids the normalization problem recorded for Den09.
Each point is nontorsion since \(\mu>0\), so the sequence is strict in dimension one.
I accept Bil97, Theorem 1.1, pp. 465–467, at the retained statement and applicability scope for the full orbit.
The upper cap \(\log5\) is inactive for all roots eventually, and the lower truncation makes the test bounded and continuous.
The Haar integrals decrease to zero by integrability and the formula for \(1-X^2\).
Integrality gives \(0\le d^{-1}\log H\), so \(D/\sqrt\Delta\to1\).
C933 v233 (1) applies to these irreducible units without any assumption on degrees of powers.
Its deficit is exactly \(\log(d/\Delta)\), which diverges and is at most \(\log d\).
Hence \(b_1\to\infty\), \(\gamma\to1/\sqrt2\) and \(\mu^{-1}=O((\log d)^3)\), giving \(d<H_0=o(N)\) eventually.

### Density and random displacement

For each positive-dimensional \(J\) in the induction the full dual volume bound implies \(\operatorname{vol}J\le\gamma^{-\operatorname{rank}J}\).
Thus its least slope is at most \(-\log\gamma\), in the direction required for \(\Phi(J)\ge\gamma^2/(2e)\).
I checked the current proof of C926 v5 on the maximizing image.
A summable Gaussian majorant on bounded trace sets gives upper semicontinuity even at rank loss, and the quotient vanishes at both trace extremes by the shortest length and Gaussian duality.
The minimum-slope plane with Gaussian width \(e^{1/2+\lambda(J)}\) gives the lower constant \(1/(2e)\) in v5 (2).
Stationarity in every symmetric direction on \(E_0\) gives \(\pi B^+\operatorname{Cov}(D_{J_0,B})B^+=\Phi(J)I_{E_0}\), forcing \(J_0\) to span that image.
The sum and difference bijection onto pairs congruent modulo two gives the shifted Gaussian product inequality by Cauchy–Schwarz.
Differentiation at equality gives the shifted covariance lower bound after the change of coordinates by \(B^{-1/2}\) on \(E_0\).
The constant quadratic Hessians cancel, leaving curvature at least \(4\pi\Phi(J)\ge2\pi\gamma^2/e\).

The intersection \(J_0\) is primitive and the projected lattice has dual \(J^*\cap E_0^\perp\), so all dual sublattice bounds persist.
Each projected point has a fiber with first coordinates a translate of \(J_0\).
Summing there first and using the product of the two covolumes gives periodization \(1/\operatorname{vol}J\), including the terminal zero-dimensional factor.
The product is smooth, positive and even and its Hessian bound is block diagonal.
For \(J=L\) the periodization is one, which also normalizes the representative probabilities.

The function \(\psi(x)e^{\|x\|^2/(2\sigma^2)}\) is even and log concave, hence bounded by its value at zero.
After completing the square the integrand is jointly log concave with locally uniform Gaussian domination in the integrated coordinates.
The positive continuous sections on the real line allow the quantile interpolation of C933 v200 at each integration.
Its derivative bound \((1-\theta)+\theta T'\ge(T')^\theta\) gives log concavity of the marginal.
Evenness then gives the maximum at zero and the moment bound (10), including the covariance by differentiation.

Given the Gaussian increment, both residues are uniform and both endpoints separately have density \(\psi\).
The intermediate residue after the first Gaussian half is independent of the two halves jointly.
Given that residue, the endpoint residues are independent translates by the negative first and positive second halves, with equal laws.
The two representative kernels therefore give conditionally independent endpoints with equal conditional means.
Their cross moment is the mean of the outer product of that common mean, hence positive semidefinite.
This gives \(2\sigma^2+s^2\) for the covariance bound.
Convexity applied to the midpoint of \(2X_0+G\) and \(G-2X_1\) gives the separate proxy \(4\sigma^2+s^2\).
Dividing by \(a_q^2\ge7.9^2\) gives the respective strict bounds \(0.04\) and \(0.068\) eventually.
Congruence by \(K^{-1/2}\) and the trace against a positive form give (12).

### Atoms, subgroups and parity

Given \(X_0=x,G=y\), the atom at \(z_0\) has mass \(\psi(x+y-z_0)\).
Integrating in \(y\) with the Gaussian density bounded by its maximum gives (13).
The fiber Fourier sum has modulus at most one and is periodic because changing the residue representative reindexes the sum.
Parseval in the translated correlation gives the phase \(-2\pi\langle\nu,y\rangle\) from the conjugated factor.
The squared coefficients sum to at most one, so Gaussian averaging is justified and gives (14) with \(\xi-\nu\).

A proper subgroup has a nonzero annihilating class by a perpendicular frequency in smaller rank or the dual index in full rank.
If the shortest representative has length below \(b_1/3\), its first multiple reaching that length is shorter than \(2b_1/3\).
It is therefore at distance at least \(b_1/3\) from every dual vector, including zero.
The real part of this character dominates twice the subgroup indicator minus one, proving (15) uniformly even for subgroups depending on the list.
For (16) doubling any representative of a nonzero half-dual class gives a nonzero dual vector.
The normalized character average over \(2^g\) classes therefore gives \(2^{-g}+\exp(-2\pi^2s^2b_1^2/4)\) as an upper bound on every translate.
The additive change of lattice carries both estimates to the lifts.

### Lag concentration and the signed bias

For the real functional at lag \(l\) the trace cost is the squared norm of the projection of \((\beta_i^l/\sqrt{T_i})_i\) to \(\mathcal V\).
Deletion at zero tilt gives \(a_{vj}^{(N)}\ge1/4\).
The decreasing lag weights give \(T_i\ge(N/4)\sum_{l=1}^{N-1}|\beta_i|^{2l}\), and the integral comparison in v5 has relative error at most \(2/N+2\mu\).
These yield both weight bounds used in (18).
Summing the functional costs gives \(\operatorname{tr} B_E\le4g\) and \(\operatorname{tr} B_P\le g\) since the latter sum uses the exact ordered pair weights defining \(T_i\).
At most \(2N\) ordered pairs occur at any lag, so \(B_P\preceq2B_E\).

The complex column norms squared are at most four.
For angular separation at least fixed \(\varepsilon>0\), the geometric sum is bounded and \(N/\sqrt{T_iT_j}\le5(1/N+\mu)\).
Nearby columns cost at most four each.
A finite arc cover and full orbit convergence bound their number in every row by \(O(\varepsilon)g+o_\varepsilon(g)\), even for arbitrary choices on the circle.
Taking the degree limit first gives operator norm \(o(g)\) by the absolute row sums.
The independent real Gaussian test gives the determinant bound through the moment proxy alone.
For the chosen \(u\), \(ug\to\infty\) and \(u\|B\|_{\rm op}\to0\), so the logarithmic remainder is \(o(ug)\).
The threshold gaps \(0.28-4(0.068)>0\) and \(0.07-0.068>0\) give (17) simultaneously.

On \(J\), the return at \(\beta_i^{-1}\) turns the negative powers of the earlier digits into the positive powers of the later ones with the indicated sign.
Expanding the two ordered sums gives \(2\langle w,Z_n\rangle/q=\sum_{j\in J}((x_j+y_j)/2)D_j\), hence angles \(\pi D_j\) and the factor four in (20).
Given \(W\) the common letters are independent fair signs, so the second moment counts only equal rows.
Let \(p_{vj}\) denote the return probability at length \(n\) with positions \(v,j\) omitted.
The one-deletion quadratic estimate in v1 followed by forcing \(W_j=0\) gives the weight \(p_{vj}/(4p(n))=a_{vj}^{(n)}\).
Thus the sum of squares in expectation is at most \(2NE(w)\le0.62g<2g/\pi\) throughout \(\mathcal I\) under (19), and at most \(0.09g\) at \(N\).

For each fixed row the integer endpoint map has columns given by the power basis coordinates of \(\alpha^v\).
In C419 v1 the Fourier expansion after taking moduli costs at most \(2^{|A|}p(N)\) for a deleted set \(A\), by forcing the missing digits to zero.
Summation gives the product of hyperbolic cosines, hence the variance proxy \(\sum_v c_v^2\) for any deterministic real row.
Each lag enters at most twice, giving proxy at most \(0.62g/N\), including zero rows.
The union bound in (21) applies before selecting \(J\).
At \(0.1\) the simultaneous good event has probability \(p=1-o(1)\) uniformly.
The log cosine second derivative bound and conditional Jensen give at least \(p\exp(-0.54g/p)\) from this event.
A negative product requires a row of modulus at least \(1/2\), costing at most \(2N\exp(-g/1.24)\) since \(N=4g^2\).
The strict inequalities \(0.54<3/4<1/1.24\) prove the signed lower bound (22).

### Eligibility at the same modulus and lengths

The v1 second moment gives \(\operatorname{tr}(K_n^{-1}C_n)\le g/4\).
The bounded changes argument of v4 survives conditioning since \(-\log p(n)\le d\log(4n)+(n-1)\mu=o(n)\) uniformly here.
Removing \(N-n\) positions loses at most \(4(N-n)/N\) of the deterministic lag weight, giving the uniform comparison of both \(K_n\) and \(L_n\).
In v5 the nonexceptional powers cost at most \(5(2\cosh(1/2))^2<32\) times \((d/N)(H/N+H\ell_i)\) per trace.
The two positive lists at an exceptional trace cost at most \(8d/N\), covered by \(32(d/N)\min(1,H/N+H\ell_i)\).
Thus each \(Q_H\) term in \(A\) contributes at most \(g\) to the weighted trace, giving \(1+1+5/4+2+o(1)\) after normalization.

The lower bound for (24) is \(1-0.04(21/4)/0.58-o(1)>0.63\) eventually by (16), (17) and (23).
Since \(\sqrt{2\pi}\,s>2.13\), the atom estimate gives the claimed cardinality.
The basis \(e_h\) in v2 is triangular over \(\delta R\).
In v1 (9), the coefficients \(c_h,c_{d-h}\) have equal parity by the symmetry of \(P(X)Q(X)Q(X^{-1})\) around degree \(g\), where \(Q=W/P\).
Their sum is even for \(1\le h<g\), and the middle coefficient occurs once in \(2Z_n\).
This gives \(\Lambda'\), with last index period \(2q\) even if all returns happen to lie in \(\Lambda\).
An odd coordinate is equivalent to \(w\notin2\Lambda^*\) and gives a new index for even \(q\).
Interpolation and the nonzero integer numerator norm give separation \(q\sqrt g L_N/\Delta\) in the weighted norm for two different lifts of one index.
This exceeds \(2\lambda q\sqrt g\) eventually, and \(A\succeq K\) excludes such a pair.

The initial dyadic modulus tends to infinity by \(L_N/\Delta\to\infty\) and \(D\le\sqrt{2\Delta}e^{\mu/d}\).
The ellipsoid and bias in (1) are exactly the v5 retention conditions before discarding zero and halving.
A retained lift stops at this initial modulus precisely when it has an odd coordinate.
The qualifying shorter lengths in v4 and v5 use \(4\langle w,C_nw\rangle\le\lambda^2q^2g\).
Requiring every shorter length gives exactly the group in (1), since \(A\succeq4C_N\) already covers \(N\).
The margins \(7.9L_N/D\le q<15.8L_N/D\) and uniform comparison give the v5 modulus range at every such length.
Appending each sign translates the endpoint and multiplies its amplitude by a phase, so the averaged update contracts the squared norm \(p(n)\phi_{q,n}\).
Matching tails gives \(p(N)\ge2^{-(N-n)}p(n)\), yielding the claimed bias on the full interval.
Taking distances to integers in (20) gives the mean estimate of v5 (2).

For both \(H\), the ellipsoid gives \(\langle w,Q_Hw\rangle/q^2\le(64/\pi)\tau_H\).
The omitted negative powers have row span in the exceptional real space of dimension \(r_H\) by the Vandermonde minor and conjugate pairing.
The projection onto its complement is common to all lifts and the eigenvalue weights of that projection give the singular value tail.
The suffix replacement uses both return equations, with a positive suffix sign and disjoint block and suffix positions in each row.
Twice the conditional variance after averaging the shared digits gives the factor two in v5 (13) for every eligible \(k\).
This verifies both bounds of v5 (3) for the same lifts, with a separate resampling law for each \(H\).

### One set of actual lists

The estimate before the ellipsoid bound in v5 (13) holds for every fixed lift.
Revealing the extra data preserves the one-draw marginal given \(k\) and increases the mean squared norm of the conditional mean by conditional Jensen.
The mean squared difference of the draws therefore cannot increase, giving (25) also outside \(\mathcal W\).
The data receive their original weights once.
Independence of the auxiliary draw and (12) now give mean cost at most \(0.04\cdot64\tau_d\).
Since \(\tau_d>0\), the two Markov bounds give \(\mathbb E_{P_r}p_b\le0.02\) and \(P_r(p_b>0.07)\le2/7\).

The adjacent block entropy costs count each block at most twice, giving \(2\mathcal R/(d-1)\) for one draw.
The reference guessing probability is at most \((5/8)^r\), so the averaged collision loss is \(o(1)\) by the binary entropy bound.
The final block with empty suffix can only give zero and is included in this averaging.
The full group satisfies the size and common length hypotheses of v9.
Averaging the individual reading means over this fixed group on the same input and removing zero gives \(P_r(\mathcal Z_r(\mathcal W))\ge1/2-o(1)\).
Intersecting with \(p_b\le0.07\) leaves at least \(3/14-o(1)\), without independence between the events.

For the conditional pair the entropy cost counts the marginal once and the conditional cost twice.
The reference probabilities \(6/16,8/16,2/16\) of absolute paired differences \(0,1,2\) mix the three difference laws in v9 to give \((1,20,54,20,1)/96\) independently across pairs.
Thus the list costs at most \(4\mathcal R/(d-1)\) against the product law.
Conditioning on the intersection of mass \(p\) gives cost at most \(\Xi_p=o(r)\), including \(p=1\).
The centered information summands have range length \(\log54\), so their joint log moment is at most \(rs^2(\log54)^2/8\) at tilt \(s>0\).
Minimizing the entropy comparison gives the loss \((\log54)\sqrt{r\Xi_p/2}+\Xi_p=o(r)\) on that very event.

For each retained list, (24) and \(M_b(w)\le128\tau_d\) hold together with auxiliary probability greater than \(0.63-0.07=0.56\).
Every such lift is in \(\mathcal W_h\).
A proper \(\Gamma_h\) would give a proper subgroup containing this mass, contradicting (15) uniformly.
This proves integral generation in \(R\).
The highest nonzero digit makes \(h\) nonzero of degree less than \(g\).
Multiplication by \(h(t)\) is invertible over \(F_0\), giving the asserted rational span.
The trace pairing recovers \(\alpha^g f_w(t)b(\alpha)\), and multiplication by \(\alpha^{1-d}\) gives \(h(t)f_w(t)\) with vanishing second coordinate in \(O\).
Dividing the difference of the returns by \(\beta_i^{kd}\) gives \(\beta_i^{-g}h(t_i)+\beta_i^d C_{\rm suf}(\beta_i)=0\) with one suffix for all traces.

### The preceding record and the conditional difference

The ceiling \(\log2\) bounds coefficients in each fixed degree, so the positive minima are attained.
Monotonicity and the shrinking sequence imply \(\mathfrak m_{d-1}\to0\).
The first degree attaining that minimum gives a strict decrease and is eventually positive.
Below \(\log2\) the leading coefficient has modulus one, a zero root is removable and a factorization would give a smaller-degree positive competitor by additivity.
The monic irreducible minimizer has no root \(0,1,-1\).
I accept the strict threshold in Smy71, printed p. 169, at the retained inspection of pp. 169–175, since \(\exp(\mathfrak m_{d-1})<\theta_0\) eventually.
Reciprocity gives \(2g_-\le d-2\) and monic \(K_-\) of degree \(g_-<g\).

Multiplication by \(h(t)\) has nonzero integral determinant on \(R\), so the quotient in (4) is finite.
The kernel of the map sending \(c\) to the class of \(cK_-(t)\) is generated by the additive order of the class of \(K_-(t)\), including order one for the zero class.
This gives \(f_0(t)\in R\) and \(v\ne0\) by the degree of \(K_-\).
Removing \(-v+2\Lambda^*\) from the event of mass greater than \(0.56\) costs \(o(1)\) uniformly by (16).
The chosen \(w\) and \(w+v\) therefore both have an odd coordinate.
Using \(B_N(v)\le2NE(v)\) and the four seminorm triangle inequalities, the respective normalized squared costs of the translate are below \(0.612,0.303,0.086,152\).
These lie below \(2/\pi,0.31,0.09,512/\pi\), respectively.
The signed estimate and every shorter length test apply again, so both distinct lifts belong to \(\mathcal W_h\).
Additivity gives (6).
In row \(j\) the factors \(\beta_i^{j+1}b(\beta_i)\) and \(\beta_i^{-j-1}b(\beta_i^{-1})\) give exponents \(j+g\) and \(-j-g\).
The pairing conjugates \(v_i\) back to \(f_0(t_i)/(\delta_iS'(t_i))\), so substitution and squaring give (7) with the factor \(c_h^2/q^2\).

The prescribed subfamily of v9 can still avoid directions on its rational span.
Generation by the larger set gives no uniform coefficient budget.
For a bounded representation the weighted triangle inequality and \(\|b\|_2^2\le8r\) still give the norm bound of v9 (12), and the same suffix gives its geometric bound when \(\ell_i>0\).
The primitive lift \(X^{g-1-g_-}P_-\) retains measure \(\mathfrak m_{d-1}>\mu\).
No positive measure below that previous minimum follows here.

### Evidence and limits

I checked the applicable decisions and the relevant prior finding scopes after the direct mathematical checks.
With LF and one final newline the mathematical prefixes of C1001 v1, v2, v4, v5, v6, v8 and v9 match the digests in R2876, R2877, the R2887 addendum, R2896, R2905, R2929 and R2932 respectively.
The same comparison matched C926 v1 and C933 v35, v200 and v233 to R2462, R1890, R2496 and R2817.
I used C933 v233 (1) at its reviewed scope without repeating the entire chain of earlier discriminant estimates.
The current C926 v5 prefix differs from the digest in R1584.
Its decision records clarifications about spectral variation and the discrete optimizer.
I checked the needed current sections directly and use R1584 for its recorded source inspection.

R1584 covers the shifted comparison of RS17, arXiv v3, pp. 3–5, and the density on the maximizing image in LRR26, arXiv v2, §3, pp. 11–15.
R1658 covers the projection and fiber summation in that construction.
I verified the scaling for the actual dual volume bound through every dimension.
The edition note for Pre73 and R2496 identify the marginal inequality in the proof of Theorem 6 on printed p. 342.
The local quantile proof supplies the needed extension to the Gaussian sections.
The v9 decision supplies the attribution raised in R2932 through Hoe63, printed p. 22, (4.16), with width \(\log54\).
I found the retained source evidence sufficient at these uses.
I did not independently re-audit the original external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1001_v10.md#origin) | I checked the distinction between the prescribed subfamily and the full group. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1001_v10.md#statement) | I checked all hypotheses, the order of choices, (1)–(7) and the scope of the conditional assertion. |
| [Finding](#finding) | [Metric](../../claims/Yin_C_G1001_v10.md#metric) | I checked both covolumes, the sublattice comparison, the shortest length and both limits in (8). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G1001_v10.md#density) | I checked the optimization, projection, fiber sums, curvature and Laplace bound in (9)–(10). |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G1001_v10.md#displacement) | I checked the conditional kernels, cross moment, exponential moments and scaling in (11)–(12). |
| [Finding](#finding) | [Subgroups](../../claims/Yin_C_G1001_v10.md#subgroups) | I checked the atom bound, Fourier signs, character multiples and all parity translates in (13)–(16). |
| [Finding](#finding) | [Lags](../../claims/Yin_C_G1001_v10.md#lags) | I checked both traces, uniform angular counts, operator norms and simultaneous concentration in (17)–(18). |
| [Finding](#finding) | [Bias](../../claims/Yin_C_G1001_v10.md#bias) | I checked (19)–(22) including the actual product sign and the estimates throughout the interval. |
| [Finding](#finding) | [Group](../../claims/Yin_C_G1001_v10.md#group) | I checked (23)–(24), the size bound, new indices, exact grouping and every conclusion imported from v5 (1)–(3). |
| [Finding](#finding) | [Symmetric inputs](../../claims/Yin_C_G1001_v10.md#inputs) | I checked (25), both probability spaces, the intersection, list count, integral generation and suffix identity. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G1001_v10.md#difference) | I checked (4)–(7), the translated parity exclusion, the four costs and the power indices. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1001_v10.md#limits) | I checked the scope of the avoidance comparison, the coefficient budget and the previous minimum. |
| [Finding](#finding) | [C1001 v1 endpoints](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the endpoint count and the ordered sum factor in (7). |
| [Finding](#finding) | [C1001 v1 order](../../claims/Yin_C_G1001_v1.md#basis) | I checked the pairing of the reciprocal indices and the single middle term. |
| [Finding](#finding) | [C1001 v1 parity](../../claims/Yin_C_G1001_v1.md#parity) | I checked the paired coefficient parity in (9). |
| [Finding](#finding) | [C1001 v1 moments](../../claims/Yin_C_G1001_v1.md#moment) | I checked the two deletion factors, the common signs, (10)–(11) and the real second moment. |
| [Finding](#finding) | [C1001 v2 indices](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the trace degree, the two lattices and the index periods including the middle coordinate. |
| [Finding](#finding) | [C1001 v2 dual](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked interpolation, the real Gram determinant and the scale and separation bounds in (5)–(9). |
| [Finding](#finding) | [C1001 v4 norm](../../claims/Yin_C_G1001_v4.md#norm) | I checked the determinant bound (11) used for the bounded representation comparison. |
| [Finding](#finding) | [C1001 v4 weights](../../claims/Yin_C_G1001_v4.md#weights) | I checked the uniform relative comparison (14) at every required length. |
| [Finding](#finding) | [C1001 v4 bias](../../claims/Yin_C_G1001_v4.md#tails) | I checked the phase update and the direction of contraction in (15)–(16). |
| [Finding](#finding) | [C1001 v4 qualification](../../claims/Yin_C_G1001_v4.md#choice) | I checked the quadratic criterion accompanying (18) and the mean estimate. |
| [Finding](#finding) | [C1001 v5 statement](../../claims/Yin_C_G1001_v5.md#statement) | I checked the common parameters, two laws and quantifiers of (1)–(3). |
| [Finding](#finding) | [C1001 v5 scales](../../claims/Yin_C_G1001_v5.md#scales) | I checked both block lengths, truncations, ordered weights and (9)–(10). |
| [Finding](#finding) | [C1001 v5 suffix](../../claims/Yin_C_G1001_v5.md#suffix) | I checked (11)–(13) at every eligible block before restriction to the ellipsoid. |
| [Finding](#finding) | [C1001 v5 projection](../../claims/Yin_C_G1001_v5.md#projection) | I checked the common real rank and projected tail estimate (14). |
| [Finding](#finding) | [C1001 v5 trace](../../claims/Yin_C_G1001_v5.md#cost) | I checked both sets of roots and the constant in (15) for each block length. |
| [Finding](#finding) | [C1001 v5 retention](../../claims/Yin_C_G1001_v5.md#selection) | I checked the trace cost, original modulus and both initial thresholds. |
| [Finding](#finding) | [C1001 v5 grouping](../../claims/Yin_C_G1001_v5.md#descent) | I checked removal of zero, stopping before halving and the exact set of qualifying lengths. |
| [Finding](#finding) | [C1001 v5 entropy](../../claims/Yin_C_G1001_v5.md#entropy) | I checked the adjacent block comparison (19) and binary bound (18). |
| [Finding](#finding) | [C1001 v5 trace pairing](../../claims/Yin_C_G1001_v5.md#integral) | I checked the unscaled reading formula in the power basis. |
| [Finding](#finding) | [C1001 v6 recovery](../../claims/Yin_C_G1001_v6.md#order) | I checked unimodular recovery and the unit factor in the integral decomposition. |
| [Finding](#finding) | [C1001 v8 resampling](../../claims/Yin_C_G1001_v8.md#sampling) | I checked the original weights of revealed data, reversal and symmetric support. |
| [Finding](#finding) | [C1001 v8 variance](../../claims/Yin_C_G1001_v8.md#variance) | I checked the conditional Jensen comparison at each fixed block. |
| [Finding](#finding) | [C1001 v8 collision](../../claims/Yin_C_G1001_v8.md#collision) | I checked the entropy cost (10) and the averaged zero-list loss. |
| [Finding](#finding) | [C1001 v8 coordinate](../../claims/Yin_C_G1001_v8.md#order) | I checked the surviving product in the actual trace order. |
| [Finding](#finding) | [C1001 v8 norm](../../claims/Yin_C_G1001_v8.md#content) | I checked (12) for the short symmetric input of the bounded representation comparison. |
| [Finding](#finding) | [C1001 v9 statement](../../claims/Yin_C_G1001_v9.md#statement) | I checked the list and group definitions, thresholds, reference law and subfamily quantifiers. |
| [Finding](#finding) | [C1001 v9 size](../../claims/Yin_C_G1001_v9.md#surplus) | I checked that the initial group of v10 meets the size and common length requirements of (6). |
| [Finding](#finding) | [C1001 v9 avoidance](../../claims/Yin_C_G1001_v9.md#kernel) | I checked the comparison with the selected subfamily in a single rational hyperplane. |
| [Finding](#finding) | [C1001 v9 list law](../../claims/Yin_C_G1001_v9.md#law) | I checked the two conditional draws, mixture and relative entropy in (3). |
| [Finding](#finding) | [C1001 v9 count](../../claims/Yin_C_G1001_v9.md#count) | I checked (4) for the full group, the suffix in (5) and application of (11) to the intersection. |
| [Finding](#finding) | [C1001 v9 record](../../claims/Yin_C_G1001_v9.md#records) | I checked the preceding minimizer, subgroup, multiplier convention and the scope of (12). |
| [Finding](#finding) | [C419 v1 finite map](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | I checked the zero-endpoint moment (2) for arbitrary deterministic real rows including zero. |
| [Finding](#finding) | [C281 v1 support](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the norm-cell estimate (1) for the return cost at the shorter lengths. |
| [Finding](#finding) | [C926 v1 spread](../../claims/Yin_C_G0926_v1.md#statement) | I checked (2) for multiplication by the unit on the weighted order. |
| [Finding](#finding) | [C926 v1 slopes](../../claims/Yin_C_G0926_v1.md#filtration) | I checked the slope sign and volume bound in every rank. |
| [Finding](#finding) | [C926 v1 cuts](../../claims/Yin_C_G0926_v1.md#crossings) | I checked how irreducibility and normality give the spread estimate. |
| [Finding](#finding) | [C926 v5 mass](../../claims/Yin_C_G0926_v5.md#slope) | I checked the optimization convention and the lower bound in (2). |
| [Finding](#finding) | [C926 v5 variation](../../claims/Yin_C_G0926_v5.md#optimization) | I checked attainment, stationarity, full span and curvature on the maximizing image. |
| [Finding](#finding) | [C926 v5 shifts](../../claims/Yin_C_G0926_v5.md#duality) | I checked the Gaussian mass lower bound and shifted covariance comparison on the support. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict decrease and the reciprocal reduction at (9). |
| [Finding](#finding) | [C933 v200 marginal](../../claims/Yin_C_G0933_v200.md#tail) | I checked the one-dimensional quantile argument and applicability to successive full-line sections. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I checked the hypotheses and normalization of (1) for arbitrary power degrees. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable total logarithm, leading coefficient and integral at circle zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion to absolute logarithmic height with division by the degree. |
| [Finding](#finding) | [Bil97](../literature/Bil97/Yin_U001.md#bil97-u001) | I checked the retained scope of Theorem 1.1 and its original proof boundary. |
| [Finding](#finding) | [Bil97 hypotheses](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, orbit multiplicities and the weak topology for the capped tests and arcs. |
| [Finding](#finding) | [Pre73](../literature/Pre73/readme.md#edition) | I checked the edition note on the concluding inequality of Theorem 6 on p. 342. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope and the coefficient lemma qualification for the record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 for the preceding minimizer. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked the attribution of the information moment estimate to (4.16) on p. 22. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the modulus-one statement used in the reviewed deficit input. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | I checked the RS17 v3 shifted comparison and LRR26 v2 maximizing image source coverage. |
| [Finding](#finding) | [R1658](Yin_R_G1658_v1.md#finding) | I checked the LRR26 v2 forward construction evidence for dual inheritance and summation over fibers. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | I matched the filtration, crossing and expansion checks to C926 v1 (2). |
| [Finding](#finding) | [R2496](Yin_R_G2496_v1.md#finding) | I checked the recorded Pre73 passage and the quantile argument in C933 v200. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked coverage of the deficit for all irreducible units and the degree induction. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the record definition and reduction of the minimizer. |
| [Finding](#finding) | [R639](Yin_R_G0639_v1.md#isolated-conditional-gaussian-whole-finding) | I checked the finite integer endpoint argument and its conditional variance proxy. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I checked the return count and deletion calculations used from v1. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I checked the parity, dual coordinates and discriminant normalization in v2. |
| [Finding](#finding) | [R2887](Yin_R_G2887_v1.md#finding) | I checked the common length estimates and qualification rule in v4. |
| [Finding](#finding) | [R2887 addendum](Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | I checked the revised digest and unchanged scope of the common length estimates. |
| [Finding](#finding) | [R2896](Yin_R_G2896_v1.md#finding) | I checked coverage of both block lengths, the trace estimate and group selection in v5. |
| [Finding](#finding) | [R2905](Yin_R_G2905_v1.md#finding) | I checked the binding for the integral trace coordinates of v6. |
| [Finding](#finding) | [R2929](Yin_R_G2929_v1.md#finding) | I checked the sampling weights, variance, collision bound and recovery interfaces in v8. |
| [Finding](#finding) | [R2932](Yin_R_G2932_v1.md#finding) | I checked the scope of the full-group count, subfamily comparison and bounded representations in v9. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as assignment context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and normalization solely to delimit this intermediate review. |
| [Finding](#finding) | [Ordered sums](../../strategies/Yin_S_G0001.md#ordered) | I checked the cited question about symmetric inputs as context only. |
