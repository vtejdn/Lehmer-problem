---
author: Yin
---

# Integer differences on separated angular sets in C933 v121

## Finding

At 2026-12-26T08:55 UTC I found both theorems of [C933 v121](../../claims/Yin_C_G0933_v121.md#statement) supported throughout, including existence of the lag limits.
For each target the same tuple of positive shifts meets all three conditions in (3) under the original fields.
The [decomposition](../../claims/Yin_C_G0933_v121.md#decomposition) needs no pressure hypothesis.
I found no unresolved mathematical step or missing source support at these scopes.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, review questions, original objective, allocation, startup facts and the v120 prefix identification.
I verified all 18,281 bytes of the working v121, lines 1–288, SHA-256 `EEF7B17657A1BB6646B09535D29E7CA779978A88C0ED155F41795AF404238DC8`.
I verified the first 28,373 bytes of v120, SHA-256 `EA4CC599D60D5F6330405D2AAB5A09C1B6857AACFD2A4EE191AA8C757AB3A0A4`, and used only the progression condition and extraction there.
I formed my first findings from the candidate and the relevant mathematical passages before comparing decisions, findings, bindings and source inspection accounts.
I used no development discussion, author defenses or drafts.

### Finite extraction and the remaining angles

The even mesh has \(1/J<\rho/L\), so two selected occurrences cannot round to the same point.
The two real angles are mesh points, and paired choices at ties give an equivariant bijection onto the labels.
For a symmetric remainder \(S\), fixing three labels determines the fourth in an energy quadruple.
Thus \(E(S)\ge\delta s^3\) for \(\delta>0\) gives both \(|S|\ge\delta^{1/3}s\) and \(E(S)\ge\delta|S|^3\).
Tao08 gives a subset of size \(\gg_\delta s\) with bounded doubling in this finite cyclic group.
Tao10b with enlargement one puts it in a symmetric proper coset progression of size \(O_\delta(s)\) and bounded rank.
Adjoining negatives stays in \(S\) and in that progression, whose sum with itself has at most \(2^d\) times its size for rank \(d\), by doubling the integer widths.

On nested subsequences each removal has a positive limiting fraction \(a_i\), and every partial sum is at most one.
Above a fixed positive energy threshold one may use a common lower dyadic threshold, so infinitely many such removals would contradict this bound.
Hence the limiting remainder energies divided by \(s^3\) tend to zero in the infinite case.
At term \(m\) one can choose from the subsequence already controlling the energy after removal \(m\).
The \(m\) size errors total at most \(1/m\), and the remainder energy error is at most \(1/m\).
After retaining a fixed prefix with limiting tail below \(\zeta/3\), the later removals cost less than \(2\zeta/3\) eventually.
The remaining fraction tends to \(1-\sum_i a_i\), so a vanishing remainder fits in the unused allowance.
Finite termination already gives negligible energy and the same alternative for the remainder.
This includes an empty remainder or no removals and works inside every initial subsequence.

For \(|B|=s_B\asymp s\), set \(L_B=s_B/\mu\).
Both the scaled depths and the separation parameter are multiplied by \(s_B/s\), bounded below.
The four rounding errors cost at most two residue units, so a near equality at scale \(1/L_B\) gives one of \(O(1)\) differences of radius at most \(J/L_B+2\).
For ordered pair counts \(b_t\), each contributes at most \(\sum_t b_t^2=E(B)\) by Cauchy–Schwarz on the translated counts.
Thus the angular count \(E_P(B)\) is \(o(s_B^3)\), including repetitions and conjugates.
For bounded \(s\) even the diagonal count \(s_B^2\) precludes this nonempty comparable remainder.

I checked the sufficient direction of v108 Theorem 2 with this same \(\mu\).
The smooth majorant from v107 (10) has absolute second differences summing to \(O(1/L_B)\), uniformly up to the sum of four scaled depths.
The resulting quadratic decay in scaled distance gives an \(O(L_B)\) bound on squared norms for unit coefficient vectors by separation and geometric block decay.
In v108's interpolation the logarithmic loss in the product at each zero is bounded by \(C\sum_{k\ge1} k^{-2}\), so the derivative has modulus \(\gg L_B\).
Removing the common inner factor on the circle and applying the upper bound gives \(\sum_l |g_l|^2\ll 1/L_B\).
The pairing \(\sum_l u_l g_l=1\) for those coefficients yields the matching lower bound.
Splitting coefficients at \(H/\sqrt{s_B}\), the large part has squared supremum at most \(s_B/H^2\).
For the rest the four coefficients cost \(H^4/s_B^2\), and pair counts in \(\lceil L_B\rceil\) circular bins have correlation at every offset at most \(E_P(B)\).
Summing the decaying kernel and dividing by \(\mu L_B^2=L_B s_B\) gives
\[
  \mathcal K(B)\ll H^{-2}+H^4 E_P(B)/s_B^3 .
\]
Taking the sequence limit superior before \(H\to\infty\) proves (4) for the real space, without the full-depth hypothesis of v108 Theorem 1.

A merge adds just the mixed sumset to the two individual sumsets in computing the new doubling bound.
Each merge reduces the finite count, so successive limit extractions leave all surviving mixed ratios divergent.
Properness for a final piece of size \(s_i\asymp s\) counts the subgroup of order \(q\) and all integer coordinates independently.
In the circle the subgroup is exactly the \(q\)-torsion, so width \(q-1\) at \(1/q\) costs a factor \((2q-1)/q<2\) for \(q>1\).
Omit the trivial subgroup and take integer parts of the other widths.
If no coordinates remain, a zero generator of width one also works.
The box has size \(O(s_i)\), with angular errors at most \(1/(2J)\), hence bounded errors also after scaling by \(s_i/\mu\).
This gives v120 (2), which permits a noninjective box map.
Concatenating two boxes multiplies their sizes, as in the introductory comparison.

### Filtered means under the original fields

For monic \(P\) the natural logarithmic measure counts the exterior depths with multiplicity.
Monic division gives integral columns in the full quotient.
In v90 the normalized integral is \(e^{-nt}Z_n(t)\) in v119 notation.
Its nonnegative Fourier weights select zero residues, which concatenate after multiplication of the second word by \(X^n\).
The normalized integral is at most one, and drawing zero in all \(2n\) Poisson variables of mean \(t/2\) gives the lower bound \(e^{-nt}\).
Supermultiplicativity then gives the length limit at fixed \(P\) by division into fixed blocks and a bounded remainder.
This needs no exterior count bound.

A filtered phase has integer column \(\sum_v f_v v_{j+v}\), even for signed coefficients.
At finite nonnegative fields the constant coefficient expansion gives nonnegative cosine means.
Twice the covariance is the mean of the product of the two observable differences on independent copies.
The onto Haar map \((x,y)\mapsto(x+y,x-y)\) changes each difference to \(-2\sin\phi(x)\sin\phi(y)\) for its own character phase \(\phi\).
The transformed density expands in identical cosine products in \(x,y\) with nonnegative weights.
Absolute convergence at fixed fields gives a sum of squares, hence nonnegative covariance and field derivatives.
This works for repeated and zero characters as well.

Multiplication by \(X\) has determinant \((-1)^{\deg P}P(0)\ne0\).
Its transpose is onto on the torus, so shifting the fields and observable together preserves their joint character law before adding the left field.
This gives increasing finite means at fixed lag, bounded by one.
Extending on the right keeps the observable at its old index and increases the lag by one, yielding monotonicity of \(M_F\).
No irreducibility or simplicity of \(P\) is used.
Integrating the last field from zero to \(\mu\) bounds each log increment by \(\mu M_1(0)\), hence \(M_1(0)\ge p_P(\mu)/\mu\) by telescoping.

At \(j=n-1-l-m\) the single translate by \(U\) has lag \(l+m-U\ge l\).
The limiting expected real part of the averaged exponential is therefore at least \(M_F(l)\ge0\).
For \(u,u'\) put \(w=\min(u,u')\) and \(h=|u-u'|\).
The squared modulus expands into cosines with filter \((X^h-1)F\) starting at \(j+w\), since reversing the sign leaves the cosine unchanged.
The support ends by \(l+h\le l+m-w\) relative to this start.
Its limiting mean at lag \(l+m-w\) is bounded above by the mean at \(l+m\).
Thus the second moment bound gives (5) in the claimed direction, including \(h=0\) with mean one.
All shifts are finite at fixed input before the length limit.
Conditioning on the earlier choices and applying Jensen at each independent step gives (6) at the deterministic sum of the ranges.
The law throughout is \(\nu_n^0\) with all fields equal to \(\mu\).

### Choosing the shifts

For a rank \(d\) proper progression covering \(B\), the label count with widths multiplied by \(r\) and one extra shift from \([-r,r]\) is at most \((2r+1)r^d\) times the initial count, using integer widths.
This gives (7) even if enlarged labels collide.
For \(A'\) in (8), symmetry gives \(\ell\cdot(A'+B)\subset D_{r+|\ell|}\).
Multiplication has kernel size \(\gcd(J,|\ell|)\le|\ell|\).
Thus \(|A'+B|=O_{r,\ell}(s)\), while \(|A-A'|\le|A+A|=O(s)\).
Adding the two output coordinates of the injection recovers \(w\), whose fixed representation gives \(x\), and subtracting the first coordinate from \(x\) recovers \(z\).
Consequently \(|A'|/s\ll_{r,\ell}s/|A+B|\to0\), also trivially for empty \(A'\).

Since \(|D_1|\gg s\), exponential growth by \(1+\xi\) contradicts (7) by a finite \(R\) for each fixed \(\xi>0\).
We can use (8) at \(2R\) for every \(r\le R\) because zero pads the sums.
Character orthogonality gives total probability one and the stated intersection ratio as Fourier mean.
It vanishes off \(D_r-D_r=D_{2r}\).
For \(x\in B\cup\{1\}\) the union lies in \(D_{r+1}\), giving intersection ratio at least \(1-\xi\).
At \(x=1\) the chord estimate yields \(16\mathbb E[(T/J)^2]\le2\xi\) on the centered representatives.

The discarded probability \(q_0\) is at most \((J/L)^2\xi/(8\delta^2)\), since integer \(|T|>\lfloor\delta L\rfloor\) implies \(|T|>\delta L\).
For \(q_0<1/2\) a single conditioned squared chord on \(B\) has mean at most \(4\xi\).
The common translation cancels and the expected squared chord for the difference is at most \(16\xi\) by the squared triangle inequality.
At \(h\le2\delta L\) the angle error is at most \(\delta L/J\) turns and the modulus changes by at most \(e^{2b\delta}-1=O_b(\delta)\).
These give (9) uniformly.

The polynomial used to prove (10) is \(K_{m_0}/m_0\) with coefficients \((m_0-|\ell|)/m_0^2\) for \(|\ell|<m_0\).
On the small arc each real part is at least \(1/\sqrt2\), so the polynomial is at least \(1/2\).
Evenness permits the signed difference.
For fixed integer \(m_0\ge2\) the union of the exceptions in (8) for \(0<|\ell|<m_0\) has size \(o(|A|)\).
Elsewhere conditioning changes each zero mean by at most \(2q_0\le1/m_0\) with the stated choice of \(\xi\).
Translation preserves the modulus and independence squares it.
The averaged probability is at most \(2(1/m_0+1/m_0^2)+o(1)\), sufficient for (10).
Off that event the true distance is at least \(1/(16m_0)\) when \(\delta\le1/(16m_0)\).
The chord bound and \(|z e(t)-1|^2=(z-1)^2+z|e(t)-1|^2\) for real \(z\ge1\) give (11).

### One tuple for all three inequalities

For \(p=1\), \(F_1=1\) and \(\kappa=1\) work by lag monotonicity.
Otherwise \(c_*=c^{2^{p-1}}>0\), and choosing \(4(p-1)/m_0<\eta c_*/16\) fixes \(\kappa=(4m_0)^{1-p}\) using only \(p,c,\eta\).
For each fixed \(\tau\), shrink \(\delta\) to satisfy the rounding bounds and \(2(p-1)\delta<\tau\), then take \(\xi\) small enough for conditioning and (10).
In this order each term in \(C_{b,\rho,p}(\delta^2+\xi)\) can be made less than \(\tau^2 c_*/16\) before choosing \(R\).
The finite exceptional-set estimates need only hold eventually for these fixed parameters.

Under the independent choices for one target, (10) and the union bound give expected failing fraction at most \(4(p-1)/m_0+o(1)\).
By Markov the probability of exceeding \(\eta\) is eventually below \(c_*/8\).
Success leaves at least one label passing every test, ruling out any \(h=0\), and gives the product lower bound on the stated fraction.
On each other set its own factor satisfies (9) while the other \(p-2\) factors are bounded by \(2e^b\) each.
The expected sum of the mean squares is therefore at most \((p-1)(2e^b)^{2(p-2)} C_{b,\rho}(\delta^2+\xi)\), with \(C_{b,\rho}\) from (9).
Markov applied to this sum bounds the probability of any attenuation failure by \(c_*/8\).

Every product is supported up to the sum of the ranges \(2(p-1)\lfloor\delta L\rfloor\le\lfloor\tau L\rfloor\).
Thus the random mean \(Y=M_{F_i}(\lfloor\tau L\rfloor)\) has expectation at least \(c_*\) by (6).
Since \(Y\le1\), the probability of \(Y\ge c_*/2\) is at least \(c_*/(2-c_*)\).
Subtracting both failure probabilities leaves at least \(c_*/4\) for simultaneous success, with no independence assumption on the three tests.
One may fix a tuple for each of the finitely many targets under the same original tilt.
The global upper bound follows from \(\sum_v |f_v|\le 2^{p-1}\) and \(|\beta|^{\deg F_i}\le e^b\).

### Evidence and limits

I compared the selected decisions and the relevant portions of R2039, R2122, R2123, R2135 and R2136 with their input bindings.
The prefixes preceding the assessments of v90, v107, v108 and v119 match the recorded SHA-256 digests at 27,933, 21,886, 16,384 and 31,369 bytes respectively.
The earlier two-copy identities apply directly on the torus.
No conditional estimate from C917, adjusted fields from v119 or recovery inequality from v120 enters either proof.

I used the local primary-source inspection records at statement and convention depth without reopening the originals or independently auditing their proofs.
I accept Tao08 Theorem 5.4 (i) to (iv) in the corrected v3 with both inputs \(S\), since the dense translate intersection has doubling controlled by \(HH\subseteq XH\).
I accept Tao10b Theorem A.10 on published p. 173 with group generators and integer coefficients as in the recorded definitions.
Tao08 Lemma 3.2 with sets \(A,A',-B\) and the kernel in Tao10 Proposition 9 supply attribution for the direct calculations above.
No Lipschitz approximation rate is used.
The uniform kernel comparison in v108 has the separate GMPW14 attribution and a direct interpolation proof.

The number of pieces may depend on \(\zeta\).
Shifts and the eventual cutoff may depend on \(\tau\).
The conclusions give no concentration estimate for the filtered observables, common density test or integral lift bound.
The separation restriction remains on the selected angles.
This intermediate mathematical review makes no Claim adoption or Task decision and supplies no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v121 statement](../../claims/Yin_C_G0933_v121.md#statement) | Data, rounding, unadjusted probability, lag limits, Theorem 1 and all bounds in (3). |
| [Finding](#finding) | [v121 Theorem 2](../../claims/Yin_C_G0933_v121.md#decomposition) | Quantifiers, pieces, real past space, empty case and discard budget. |
| [Finding](#finding) | [v121 extraction](../../claims/Yin_C_G0933_v121.md#partition) | Positive energy, diagonal subsequence, remainder count, merging and progression sizes. |
| [Finding](#finding) | [v121 means](../../claims/Yin_C_G0933_v121.md#means) | All integral characters, monotonicity on both sides, delayed comparison (5) and iteration (6). |
| [Finding](#finding) | [v121 shift](../../claims/Yin_C_G0933_v121.md#separate) | Growth, fibers, (7)–(8), Fourier law, truncation, independent difference and (9)–(11). |
| [Finding](#finding) | [v121 choice](../../claims/Yin_C_G0933_v121.md#choice) | Finite scales, degree, common success probability, positive shifts and separate targets. |
| [Finding](#finding) | [v121 limits](../../claims/Yin_C_G0933_v121.md#scope) | Precision dependence, fixed discard fraction and limits of the mean bound. |
| [Finding](#finding) | [v120 box](../../claims/Yin_C_G0933_v120.md#statement) | Only the progression convention (2) and box comparison. |
| [Finding](#finding) | [v120 extraction](../../claims/Yin_C_G0933_v120.md#extraction) | Residue differences, covering, subgroup generator, conjugation and change of scale. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Selection of the fixed extraction and its additive inputs. |
| [Finding](#finding) | [v119 integral](../../claims/Yin_C_G0933_v119.md#statement) | Total measure, columns, full torus, sign and length limit. |
| [Finding](#finding) | [v119 fields](../../claims/Yin_C_G0933_v119.md#fields) | Comparison only with the adjusted probability, excluded from (5). |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Identification of the integral convention and pressure inputs. |
| [Finding](#finding) | [v108 normalization](../../claims/Yin_C_G0933_v108.md#statement) | Counting norm and (1), with the distinct full-depth condition of Theorem 1. |
| [Finding](#finding) | [v108 Theorem 2](../../claims/Yin_C_G0933_v108.md#energy) | Scaled depths and separation, all ordered quadruples and the sufficient direction of (3). |
| [Finding](#finding) | [v108 interpolation](../../claims/Yin_C_G0933_v108.md#norm) | Both sides of (8) at fixed scaled separation. |
| [Finding](#finding) | [v108 count estimate](../../claims/Yin_C_G0933_v108.md#upper) | Coefficient split, bin correlations, uniform fourth moment and normalization. |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of Theorem 2, its estimates and the kernel attribution. |
| [Finding](#finding) | [v107 integral](../../claims/Yin_C_G0933_v107.md#statement) | Original cosine field and pressure convention. |
| [Finding](#finding) | [v107 past](../../claims/Yin_C_G0933_v107.md#distribution) | Real sequences specialized to one copy per selected point. |
| [Finding](#finding) | [v107 means](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy sign, Haar shifts, lag comparison and integration of the last field. |
| [Finding](#finding) | [v107 cutoff](../../claims/Yin_C_G0933_v107.md#test) | Only the smooth majorant (10) with bounded summed depths. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selected endpoint and cutoff arguments and their inputs. |
| [Finding](#finding) | [v90 integral](../../claims/Yin_C_G0933_v90.md#statement) | Normalized integral convention and separate exterior count restriction of the transition. |
| [Finding](#finding) | [v90 limit](../../claims/Yin_C_G0933_v90.md#elementary) | Fourier weights and concatenation for existence at arbitrary exterior count. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Fixed elementary argument and scope of the comparison. |
| [Finding](#finding) | [C917 v192 products](../../claims/Yin_C_G0917_v192.md#rayleigh) | Expansion of identical factors in two variables only. |
| [Finding](#finding) | [C917 v192 substitution](../../claims/Yin_C_G0917_v192.md#duplication) | Onto torus map and addition identities (8). |
| [Finding](#finding) | [C917 v192 comparison](../../claims/Yin_C_G0917_v192.md#provenance) | Graph comparison as motivation only. |
| [Finding](#finding) | [Tao08 energy](../literature/Tao08/Yin_U001.md#energy) | Revised preprint v3, Definitions 3.8 and 4.1, Remark 4.2 and Theorem 5.4 (i) to (iv), pp. 17–18, with counting measure. |
| [Finding](#finding) | [Tao10b progression](../literature/Tao10b/Yin_U001.md#proper-progression) | Published Theorem A.10 at constant enlargement one for extraction, the cover after merging and the growth bound. |
| [Finding](#finding) | [Tao10b properness](../literature/Tao10b/Yin_U001.md#properness) | Definitions A.7 and A.9 and Remark A.8, subgroup coordinate and integer widths. |
| [Finding](#finding) | [Tao08 triangle](../literature/Tao08/readme.md#triangle) | Revised preprint p. 5, Definition 3.1 and Lemma 3.2, attribution for the finite injection. |
| [Finding](#finding) | [Tao10 kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Proposition 9, one-variable finite kernel divided by its order, excluding the disputed rate. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural log of the monic product with all occurrences. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15 for the nonnegative parts of bounded products on finite tori. |
| [Finding](#finding) | [GMPW14 comparison](../literature/GMPW14/readme.md#bounds) | Section 2, normalized kernels at the conjugate points, attribution only for v108 (8). |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 normalized series and concatenation only. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | v107 unadjusted endpoint, covariance sign and smooth cutoff. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | v108 Theorem 2, interpolation, count sufficiency and the attribution question. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | v119 total measure, full torus and pressure normalization. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | v120 preassessment identity and extraction with its two additive theorems only. |
