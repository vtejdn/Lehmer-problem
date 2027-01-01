---
author: Yin
---

# Signs of Artin orders and the cost of Frobenius returns in C387 v3

## Finding

At 2027-01-01T04:24 UTC I independently reviewed the entire working version of [C387 v3](../../claims/Yin_C_G0387_v3.md#statement) for Sheng Yin.
Its SHA-256 was `BE5D9F14F8773BBBD82D23D521BC21A7F6BF086584470235E5F2C454EE91EACB`.
I found no mathematical gap in either argument under the stated assumptions.
The assertion about the signs is conditional on the primitive formula and the analytic hypotheses in the candidate.
The return estimates and the permutation bound use no zero hypothesis.
The application to shrinking records retains the cited record and group inputs.

I worked as a separate agent in a fresh context and had no part in developing the proof.
I received the fixed candidate, the scope of the assignment and the applicable rules.
I formed my initial findings from the mathematical texts before consulting selected input decisions, earlier findings or source assessments.
For the older files with proofs following the history I isolated the cited mathematical sections.
I received no proof-development dialogue or author defense.
This review concerns an intermediate claim and makes no Task decision.

### Orders, conductors and the gamma integral

Removing a power of the variable preserves the Haar integral.
For the remaining polynomial the centered Jensen correction cancels the logarithms of the interior root moduli in the value at zero.
Boundary zeros are logarithmically integrable and give zero correction.
This retains the logarithm of the absolute leading coefficient, all multiplicities and the empty sum for a constant.
For the specified irreducible polynomial every root is a nontorsion unit, since torsion would force measure zero.
The embedding sending a root to its inverse preserves its field and has order two.
The quadratic equation over the trace field gives exactly two roots in each pair.

A fixed pair contributes two to $2\chi_F-\chi_K$ when exchanged and zero when fixed pointwise.
Pair sums realize $\chi_F$ inside the root representation, so the difference space has character $\chi_K-\chi_F$ and dimension $s$.
Transitivity gives $m_M=2-1=1$ despite $M(1)=0$.
The relative split, inert and ramified factors of $\zeta_F^2/\zeta_K$ are $1$, $(1+x)/(1-x)$ and $(1-x)^{-1}$ for $x=(N\mathfrak q)^{-z}$.
Their negative logarithmic derivatives have nonnegative coefficients.
The scalar first moment alone can miss the threshold $s$ in the range of the cited countermodel, which mixes the identity with a flip of count strictly between one and $s$.

I checked the arithmetic Frobenius convention and the signs against Paper I, Theorem 8.8(1), Section 8.4 and (8.6).
The inertia projector averages $\rho(i)$ over $I_p$, so its product with the Frobenius power has trace equal to the corresponding coset average.
This also gives reality for real-valued virtual characters at ramified primes.
The convention $e^{itx}$ places $-u_\rho(p,j)p^{-j/2}\log p$ at positive time and its conjugate at negative time.
Orders at zero and one of the completion are both $-m_\rho$, giving the positive pole term on the right of (7).
At a critical ordinate the gamma factors are regular and nonzero.
The permutation Euler identities and continuation give the net order $2\operatorname{ord}\zeta_F-\operatorname{ord}\zeta_K$ there, including the full central order once.
A negative net order is a pole of the quotient.
The individual squares in (8.5) give no positivity for this difference.

The two genuine conductors are $D_F$ and $D_K/D_F$.
Their log costs sum to $\log D_K$ and their signed difference is $2\log D_F-\log D_K=-A$ by the discriminant tower formula.
Complex conjugation exchanges exactly the circle pairs, so the trace is $r$ and the two virtual dimensions sum to zero.
Thus $k=d_{M,+}=r/2$.

In the beta integral proof of (8), differentiation introduces $\log t$ under the integrable majorant $t^{\Re w-1}e^{-t}(1+|\log t|)$.
The bounded logarithm of the product modulus keeps the gamma limit nonzero.
The two logarithmic derivatives each contribute half the common $\log N-\log\pi$.
Subtracting leaves the reciprocal differences in (8).
Their exponential integrands have absolute sum $e^{-\Re(z)x}(1-e^{-x})/(1-e^{-2x})$, bounded at zero and integrable at infinity.
Consequently the real part on the critical line is the negative cosine transform on the positive half-line of $1/(2\cosh(x/2))$.
The damped inversion kernel has mass $2\pi$, so the cosine integral against $\widehat\psi$ gives $\pi(\psi(x)+\psi(-x))$.
Rapid decay justifies the exchange with the integrable kernel.
This calculation includes tests meeting zero and leaves no point mass there from the gamma terms.
For $M$ it gives $-r c_\phi$.
The compact support excludes even the first prime time and $\phi(0)=1$ retains $-A$.
A normalized autocorrelation of a nonnegative smooth bump as specified has all the required properties.
Nonnegativity of its transform gives the variation inequality in (1), with $c_\phi>0$ and $A\ge0$, hence linear growth for fixed test and $r=d-2$.

### The two signs and the degree-ten test

For the translated test the transform is $\varepsilon e^{it(x_i-x_j)}\widehat\phi(\varepsilon t)$.
Polynomial growth ensures absolute convergence separately for both parts after coincident orders are combined.
Each part gives a positive semidefinite matrix by integrating the outer product of $(e^{itx_i})_i$ against the nonnegative weight.
For fixed finite $S$ the smooth pole and gamma integrals are $O_S(\varepsilon)$ with the field and character fixed.
Only the diagonal sees $\log q_V$.
Unique factorization excludes a prime power or its reciprocal at any ratio of distinct primes.
Thus the only possible prime terms in the limit are the two entries $-V(g_p)\log p/\sqrt p$ connecting each prime to zero.

For a class on which $V\ne0$, subtraction of the two fixed-field counting asymptotics gives $\gg_{L,V} X/\log X$ primes in $(X,2X]$.
Each contributes $\gg_V(\log X)^2/X$ to the squared norm.
One can therefore fix $S$ with $\|v\|_2>|\log q_V|$ before taking the limit.
The two eigenvalues on the central coordinate and the direction of $v$ have opposite signs.
Either finite part would contribute at most its mass times $\varepsilon\|\widehat\phi\|_\infty$ per entry, leaving a semidefinite limit of one sign.
This proves infinite mass of both parts for every stated $V$, including $M$.
The counting argument is for one field at a time.

I expanded $X^5 Q(X+X^{-1})$ and independently computed the polynomial remainders.
The values $Q(0)=3$, $Q(1)=-1$ and the remainder $Y$ modulo $(2,Y^2+Y+1)$ exclude all factors of degree at most two over the binary field, proving irreducibility of the quintic.
Since $Q(2)=-1$ and the leading coefficient is positive, a real root above two has a conjugate in $(0,2)$.
The negative image of $t^2-4$ prevents a square in the trace field, giving degree ten and a root above one.
The order discriminant has absolute norm $|P(1)P(-1)|=|-1\cdot1|=1$, hence $A=0$.
Modulo three I obtain $Q=Y\Phi_5$, $\gcd(P,P')=1$ and $\gcd(P,X^4-1)=X^2+1$.
Distinct reductions kill inertia on the generating roots and make the fourth-power congruence equivalent to inversion by arithmetic Frobenius.
The two common roots give $M(g_3)=2$ and the eigenvalues $\pm2\log(3)/\sqrt3$.

### Returns and the determinant estimate

Conjugation moves both the chosen prime and the counted roots, preserving (10).
For $\ell=1$ the residue relation $\beta^{p^j-\sigma}=1$ implies return at $m$.
For general $\ell$ only return at $\ell m$ follows this way, so the additional congruence at $m$ is essential.
The residue order is prime to $p$, and unramifiedness gives integral depth at least one already at $m/p^{v_p(m)}$.
Each raising to $p$ increases depth by at least one since $\min(a_0+1,pa_0)\ge a_0+1$ for $a_0\ge1$, including $p=2$.
The norm multiplies the original embeddings even if reductions coincide or the power has smaller degree.
Thus counting each root once per prime gives $W_B(m)\le\log C_m$ without a power-basis index restriction.

Each counted pair lies in a cycle of length dividing some witnessing $j\le j_p$.
Consequently $D_{p,B}(m)\log p\le2R(1+Bm)\log(1+Bm)$, using $p^{j_p}\le1+Bm$.
For each sign a divisor of $\ell m$ determines at most one prime power.
Summing the divisor counts gives at most $2B(1+\log B)\tau(m)$ primes, and the extra depths sum to at most $\tau(m)-1$.
Multiplication gives the constant six in (2), also when $m=1$ or the prime set is empty.

The circle determinant has $T$ rows of norm $\sqrt T$ and differences of spacing $h$ occur $T-h$ times.
Removing the monomial of unit modulus leaves a polynomial of degree $\sum_{h<T}h(T-h)=T(T^2-1)/6$.
Applying the disk bound to this polynomial and its reverse gives the claimed two regions, also for $T=2$.
The original $d$ embeddings contribute $(dT/2)\log T$ and $a\mu T(T^2-1)/6$ before division.
Dividing by $T(T-1)/2$ gives exactly $d\log T/(T-1)$ and $a\mu(T+1)/3$.
This uses the undiminished weights in C147 v6 and agrees with Dubickas, printed page 283.
Solving (3) for its certified lower bound gives precisely the threshold (4).

### Uniformity, records and the group event

With $X=aT$ and $Y=1+BX$, the divisor estimate at exponent $\epsilon/2$ and the two logarithms give $D_*\ll_\epsilon B^{1+\epsilon}X^\epsilon$ uniformly for every triple.
The normalized weights sum to one.
Writing $J$ for the right side of (4), success requires $J\le D_*R(Y)\le D_*d/2$.
Even the last numerical test $J\le D_*d/2$ forces $X^{1-\epsilon}\ll_\epsilon d^{1+\theta(1+\epsilon)}/\lambda_d$ since $J\ge X\lambda_d/3$.
This bounds the set of triples for each $d$ and yields $X\le d^{1+\theta+o(1)}$ by taking the upper logarithmic limit before decreasing $\epsilon$.
Also $J\ge2\sqrt{da\lambda_d\log(2)/3}$ by the product of its two terms.
Hence $D_*\le d^{\theta+o(1)}$ and $J/D_*\ge d^{1/2-\theta-o(1)}$ uniformly.
An empty numerical set excludes success.
Otherwise its minimum ratio and maximum $Y\le d^{1+2\theta+o(1)}$ fix one event and one prime cutoff before any prime data are used.

At bounded degree the coefficient bounds at measure at most $\log 2$ give finiteness.
Below $\log 2$, the leading coefficient has modulus one, a zero root is removable and the nonzero integer constant coefficient has modulus at most $e^\mu<2$.
Additivity rules out a factorization on a strict record, and the strict Smyth threshold in C933 v35 gives eventual reciprocity.
If $E=\mathbb Q(\alpha^n)$ had smaller degree, the equal moduli over each embedding of $E$ would give
$$
\mu=[E:\mathbb Q(\gamma)]m(\gamma),\qquad \gamma=N_{K/E}\alpha.
$$
This contradicts strict decrease even at equality.
Consequently different roots have nontorsion quotient and a torsion product forces inverse partners.
The compressed degree is $d$ and $w=2$.
C345 v270 at ceiling one gives independent natural alternating actions on the actual pair blocks.
The unrestricted block estimate of C901 v150 applies to the same partition.
In its two-label argument the joint degree is at most $dw(b-1)$ and the height estimate gives $16\mu^2(29920\log(8d))^{36}\ge d/(w(b-1))>u$.
This recovers (12) and $uH_b\ll(\log(3d))^{37}$.
Eventually a supported three-cycle moves some pairs while fixing another, excluding the regular action required in C389.

Conditional on a coset of $(A_b)^u$, independent right multipliers give independent block maps with fixed parities.
For each block cycle the return product is uniform on one parity class and its cycles correspond bijectively to cycles upstairs.
Disjoint block cycles use disjoint maps.
Inserting letter $i$ creates a new cycle in one of $i$ choices, so the unrestricted generating function is the product in the candidate.
Each parity costs at most a factor two even for $b=2$.
With $z=R/(uH_b)\ge1$, the moment bound gives (6) after discarding $e^{-uH_b}$.
For fixed $\theta<1/2$, the logarithm of $R_d/(euH_b)$ grows at least as a positive multiple of $\log d$ along the records.
Thus $u\log 2-R_d\log(R_d/(euH_b))\le-d^{1/2-\theta-\xi}$ eventually for each stated $\xi$.

### Error allowances and limits

A positive mean and the exterior sign imply $b_0\le\sqrt\delta\|f\|_2$.
Averaging on the Hom spaces projects to intertwiners, whose dimensions are the Kronecker deltas for distinct irreducible types.
Removing $b_0^2$ from the squared norm and using the coefficient one-norm gives (13).
The trivial prime weight is at most $x\log x$.
For the record event, $\sqrt{\delta_d^{-1}-1}$ eventually dominates $\sqrt{Y_d}\log Y_d$.
Hence the specified sum of separate absolute allowances makes the lower estimate negative throughout the polynomial range, also for a surjective pullback with equal fiber sizes.
This compares a prescribed error calculation only.
It supplies neither an actual error lower bound nor a least-prime bound.

The four tensor-curve comparisons concern common powers, local averages, normalized ranks and permitted split-prime diagrams.
None supplies a prime or valuation premise here.
The C901 v32 construction at $m(\alpha)<(\log\theta_0)/2$ gives a reciprocal generator with a primitive twelfth root of unity in its field, measure multiplier in $\{1,2,4\}$ and unit relative discriminant.
Its degree is at least four, so the conditional sign test applies again.
The record action is used on the original sequence only.
For the last proposed test the complementary returns still contribute to the same norms.
With $T=\lceil\sqrt{d\log d}\rceil$, division by $(T+1)/3$ after subtracting the first term of (3) gives $3\eta-o(1)$ under the proposed lower bound.
That lower bound remains unproved.

### Evidence used

I compared the cited passages of the 30 December 2026 Papers I, VII.A and VII.B and the determinant inequality in Dub01 with the candidate.
I used the source units below for the other established statements at their recorded inspection depth.
The selected JR17 passages agree on the identities despite the bibliographic discrepancy recorded there.
I did not re-audit the external proofs or establish Artin holomorphy or the critical-line assertions.
After my own checks I compared the earlier self-reviews of the [character and conductor](Yin_R_G0592_v1.md#current-matching-euler-scalar-finding), [local valuation](Yin_R_G0588_v1.md#current-matching-average-kernel-union-finding), [trace example](Yin_R_G0593_v1.md#current-joint-matching-separation-finding) and [regularity assumption](Yin_R_G0593_v1.md#current-explicit-regular-prime-finding) at those uses.
I also checked the corresponding independent findings on the [discriminant](Yin_R_G0562_v73.md#endpoint-height-review), [determinant](Yin_R_G1255_v1.md#finding), [descent](Yin_R_G1890_v1.md#finding), [independent actions](Yin_R_G0562_v270.md#finding), [block count](Yin_R_G0562_v1210.md#finding), [record specialization](Yin_R_G2840_v1.md#finding) and [quadratic construction](Yin_R_G0562_v1089.md#finding).
The record application retains the primitive-action classification and exclusion inputs of C345 v270 and the height theorem used by C901 v150.
This review does not certify their full antecedent chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two uses](../../claims/Yin_C_G0387_v3.md#origin) | I checked the roles of the Euler product and the scalar moment restriction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0387_v3.md#statement) | I checked the domain, normalization, hypotheses and quantifiers of (1) through (6). |
| [Finding](#finding) | [Explicit formula](../../claims/Yin_C_G0387_v3.md#formula) | I checked primitive local traces, orders, infinity types and both conductor calculations. |
| [Finding](#finding) | [Gamma term](../../claims/Yin_C_G0387_v3.md#gamma) | I checked (8), absolute convergence and inversion including time zero. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0387_v3.md#signs) | I checked the translated tests, the limiting matrix and both infinite masses. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0387_v3.md#example) | I checked irreducibility, the relative discriminant, reduction at three and the eigenvalues. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0387_v3.md#returns) | I checked the witnesses, depth, norm and cycle and divisor counts. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0387_v3.md#norms) | I checked the full determinant weights and the uniform deductions (3) through (5) and (11). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0387_v3.md#records) | I checked the uncompressed pair action and the use of (12). |
| [Finding](#finding) | [Cycles](../../claims/Yin_C_G0387_v3.md#cycles) | I checked the conditional product law, (6) and the event fixed before prime selection. |
| [Finding](#finding) | [Character sums](../../claims/Yin_C_G0387_v3.md#comparison) | I checked (13), the polynomial range and the precise separate error allowance. |
| [Finding](#finding) | [Remaining scope](../../claims/Yin_C_G0387_v3.md#scope) | I checked the comparisons, the unramified transfer and the conditional complementary-return calculation. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | This identifies the assignment supplied by the responsible main agent. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted polynomial domain only. |
| [Finding](#finding) | [C387 v2 (1)](../../claims/Yin_C_G0387_v2.md#matching-induced-character) | Pair sums and differences give the inversion character and trivial multiplicity. |
| [Finding](#finding) | [C387 v2 (4)–(7)](../../claims/Yin_C_G0387_v2.md#matching-small-field-euler-product) | I checked the quadratic factors and the two genuine conductors. |
| [Finding](#finding) | [C387 v2 scalar test](../../claims/Yin_C_G0387_v2.md#matching-scalar-moment-stop) | The scalar countermodel supplies context for the prime selection question. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#relative) | The tower gives the signed conductor and the order bounds the relative discriminant norm. |
| [Finding](#finding) | [C388 v1 (13)](../../claims/Yin_C_G0388_v1.md#lehmer-nonregular-joint-control) | I used the specified polynomial and checked the trace and the actual Frobenius directly. |
| [Finding](#finding) | [C383 v1 (10)](../../claims/Yin_C_G0383_v1.md#matching-union-local-cost) | I checked how the single-prime depth estimate extends to arbitrary return exponents. |
| [Finding](#finding) | [C147 v6](../../claims/Yin_C_G0147_v6.md#harmonic) | I used the determinant bound before any cyclotomic weights are dropped. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, shrinking records and the relative norm descent for powers. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | The label definition identifies precisely the inverse pairs after descent. |
| [Finding](#finding) | [C345 v270 (1)](../../claims/Yin_C_G0345_v270.md#statement) | The conclusion used is the independent product on minimal blocks at ceiling one. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the role of independent factors and the exclusion of linked blocks at the stated inputs. |
| [Finding](#finding) | [C901 v150 (2)](../../claims/Yin_C_G0901_v150.md#statement) | The bound covers every nontrivial block, including one block of all labels. |
| [Finding](#finding) | [C901 v150 height estimate](../../claims/Yin_C_G0901_v150.md#curve) | I checked the joint degree, height normalization and constants for two labels. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I compared the initial pair partition and bound on its block count only. |
| [Finding](#finding) | [C389 v1](../../claims/Yin_C_G0389_v1.md#regular-trace-joint-error-gate) | I checked the regularity hypothesis alone. |
| [Finding](#finding) | [C901 v32 (1) and (4)](../../claims/Yin_C_G0901_v32.md#statement) | I checked the strict input threshold and the multiplier for the comparison. |
| [Finding](#finding) | [C901 v32 generator](../../claims/Yin_C_G0901_v32.md#generation) | The twelfth power recovers the power field and accounts for the extension multiplier. |
| [Finding](#finding) | [C901 v32 inversion](../../claims/Yin_C_G0901_v32.md#involution) | The incompatibility bound enforces reciprocity below the strict threshold. |
| [Finding](#finding) | [C901 v32 basis](../../claims/Yin_C_G0901_v32.md#basis) | The basis discriminant is a unit at every finite place. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm convention on pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with the leading coefficient. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula on pages 3–4 including the boundary-zero convention. |
| [Finding](#finding) | [JR17 (2.3)](../literature/JR17/Yin_U001.md#jr17-u001) | I checked the permutation zeta and direct sum conductor conventions in Sections 2.2, 2.4 and 2.5. |
| [Finding](#finding) | [KW22 v2](../literature/KW22/Yin_U001.md#kw22-u001) | I used the first display on page 1 for a fixed finite Galois extension of the rationals. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The theorem on page 169 gives the strict reciprocity threshold used in the two reductions. |
| [Finding](#finding) | [AV12 Theorem 1.1](../literature/AV12/Yin_U001.md#av12-u001) | I checked the height estimate on the rationally irreducible plane curve in the block argument. |
| [Finding](#finding) | [AV12 Definition 2.1(iii)](../literature/AV12/Yin_U001.md#degree-of-definition) | The degree parameter is bounded by the degree of the defining equation. |
| [Finding](#finding) | [Paper I finite labels](../literature/Ope26af/readme.md#zeros) | I compared the recorded conventions with the conditional hypotheses and (7). |
| [Finding](#finding) | [Paper I prices](../literature/Ope26af/readme.md#price) | The comparison uses simultaneous approximants on common tensor powers. |
| [Finding](#finding) | [Paper I local laws](../literature/Ope26af/readme.md#local) | The comparison uses the bound on expected gains. |
| [Finding](#finding) | [Paper VII.A sections](../literature/Ope26ag/readme.md#sections) | I checked the prescribed words and normalized limit in the comparison. |
| [Finding](#finding) | [Paper VII.B specialization](../literature/Ope26ah/readme.md#specialization) | I checked the split-prime and diagram hypotheses in the comparison. |
| [Finding](#finding) | [Paper I Theorem 8.8(1)](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=152) | I checked arithmetic Frobenius at unramified primes. |
| [Finding](#finding) | [Paper I Section 8.4](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=154) | I checked the order convention, Lemma 8.10 and the individual measures in (8.5) on pages 154–155. |
| [Finding](#finding) | [Paper I Lemma 8.12](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=156) | I checked (8.6), the completion and the treatment of zero on pages 156–157. |
| [Finding](#finding) | [Dub01 page 283](../../literature/pdf/Dub01.pdf#page=5) | I checked the analytic inequality for every integer parameter at least two in Section 3. |
| [Finding](#finding) | [Paper I Theorem 2.2](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I compared the quantifiers on pages 14–15. |
| [Finding](#finding) | [Paper I Theorem 3.1](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I compared the local price laws on page 25. |
| [Finding](#finding) | [Paper VII.A Theorem 1.1](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I compared the section choices and limiting ranks on pages 3–4. |
| [Finding](#finding) | [Paper VII.B Theorem 1.1](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) | I compared both specialization procedures on pages 2–3. |
