---
author: Yin
---

# Independent review of the largest conjugates in the ordinary subset trace

## Finding

At 2026-12-30T11:10 UTC I found no mathematical gap in (2), (3) or (4) of [C998 v3](../../claims/Yin_C_G0998_v3.md#statement) under its stated hypotheses.
The bound in (2) answers the two-root question in [C998 v2](../../claims/Yin_C_G0998_v2.md#limits) affirmatively.
The proof of C998 v2 (22) applies to this ordinary trace, with a coprimality qualification explained below.
This finding covers the entire working file `mathematics/claims/Yin_C_G0998_v3.md` at SHA-256 `23749B420F69B404CE851E48992459C1C8B9F7E9FF4488E624EB3796C526510B`.

Sheng Yin is the human author of this record.
I acted as a separately delegated reviewer in a fresh isolated context and took no part in proof development.
I received the fixed input, the scope and questions for review, the Task context and the applicable rules.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
Only then did I consult the applicable decisions, prior findings and source evidence.
I received no proposer discussion or defense.
This intermediate review makes no Task decision.

### Hypotheses and separation

The total natural logarithmic measure includes the leading coefficient and every root multiplicity.
The bound $|p_j|\le e^\mu\binom dj$ gives finiteness in bounded degree, so $d\to\infty$.
For a shrinking strict record below $\log 2$, removing a zero root or selecting a proper factor of positive measure would contradict the strict decrease.
Both endpoints have modulus one by the root formula.
Smy71 applies eventually since the algebraic integer is different from zero and one and $e^\mu$ falls below the stated cubic threshold.
Reciprocity then gives constant one and inversion pairs without fixed points.
For $K=\mathbb Q(\alpha)$ and $E=\mathbb Q(\alpha^n)$, extensions of each embedding of $E$ give the same modulus on $\alpha$.
Thus $\gamma=\mathrm N_{K/E}\alpha$ has total logarithmic measure $\mu/[E:\mathbb Q(\gamma)]>0$, contradicting minimality in smaller degree if $E\ne K$.

A unique root of largest modulus is real.
Two real roots tied for largest modulus would be opposite and give repeated squares among the conjugates, contradicting degree retention.
Thus a tied pair consists of complex conjugates and the remaining product $C$ has real coefficients.
The inequalities $0<\Delta\le s\le\mu$ and (1) imply $s\ge2/d$ eventually and $B=o(d\Delta)$, hence $B=o(ds)$.
The assumptions in the earlier two-root test give $d\Delta/B\ge c\,ds/B\to\infty$.
Neither the number of largest roots nor the required separation follows here from strict minimality.

### The residual product on the closed disk

In C345 v108 (3) the nonzero integral discriminant makes the sum of the distance logarithms over ordered unequal pairs nonnegative.
Reflecting exterior roots costs at most $2(d-1)\mu$ in that sum.
Smoothing at $\rho=e^{-1/d}$ costs at most $d-1$ off the diagonal and $d\Lambda$ on it.
Expanding the absolutely convergent logarithms gives the squared power sums with weights $e^{-2j/d}/j$.
Deleting at most two terms from each sum preserves the order $O(d(\mu+\Lambda))$ by the squared triangle inequality and the weight sum at most $\Lambda$.
For $|z|\le r$, the other squared factor in Cauchy–Schwarz is at most $\sum_{j\ge1}e^{-2j/d}/j\le\Lambda$ since $s\ge2/d$.
This bounds the reflected logarithm vanishing at zero by $O(B)$.

Every residual linear term $\alpha_i z$ has modulus at most $e^{-\Delta}$, including throughout restoration of an exterior modulus.
For that root the logarithmic derivative in log radius has modulus at most $(e^\Delta-1)^{-1}$ and the interval has length $2\log|\alpha_i|$.
The total error is at most $2\mu/\Delta=o(B)$ since $1/\Delta=o(d/B)$ and $d/B^2=\Lambda^{-2}$.
Taking real parts proves both bounds in (5).

For any $w$ outside the image of the closed disk, $C-w$ stays zero-free on some larger closed disk of radius $R>r$.
Rescale the diagonal to $(C-w)(Rz)$, so all the slots after division by $R$ are strictly interior.
With $m$ slots left and diagonal $D$, fixing one at $u$ gives $D(z)+(u-z)D'(z)/m$ by symmetry and affinity.
At a putative interior zero, $z\ne u$ and $1/(z-u)$ would be the average of $1/(z-\gamma)$ over the roots of $D$, padded by zeros to $m$ entries.
All entries lie in the convex disk $|zv-1|\ge |v|$ since $1-|z|^2>0$.
At $v=1/(z-u)$ one has $|zv-1|=|u||v|<|v|$, contradicting convexity.
This works through the final slot, including a drop in diagonal degree.
The polarization of $C-w$ is $\mathcal C-w$ by uniqueness, so no such $w$ occurs.
The radius $R$ may depend on $w$ because the quantitative bounds come from (5) on the original disk.

### Assignment of the largest factors

A uniform permutation of the factors gives each set of $k$ factors in the $x$ slots probability $1/N$.
This proves (6) and leaves a uniform permutation of the residual factors conditionally on the distinguished slots.
For one largest root at $(x,z)=(y,0)$ the distinguished factor must take a zero slot, of probability $L/d\ge1/2$.
The phase has modulus one, so (5) gives the coefficient bound at zero.

For two largest roots, $F_{\bar y}(\bar y)=NP(\bar y)=0$.
In $F_y(\bar y)$ the two distinguished factors have prescribed opposite slot types, of probability $(L/d)k/(d-1)$.
Their product is $(1-\bar y/y)(1-y/\bar y)=\tau^2$.
This gives (7) with no extra factor of two.
When $\tau\ge e^{-4C_1B}$ the lower bound is $(\eta/2)e^{-9C_1B}$.
Evaluation at $|\bar y|\le1$ costs at most $L+1$ in passing to the coefficient maximum, with $\log(L+1)=o(B)$.

At zero the first factor must take a zero slot.
The second then has $L-1$ zero slots and $k$ slots of value $y$ among the remaining $d-1$.
This gives both weights and the multiplier $1-y/\bar y$ in (8).
The squared distance to the nearer sign is $2(1-|\cos\theta|)\le\tau^2$.
The phase changes by at most $k\tau$, including near the negative real axis.
The slope of an affine slice is bounded by $e^{C_1B}/r$ by differencing its values at $r$ and $-r$.
Changing the $k$ slots one at a time therefore costs at most $k\tau e^{C_1B}$.
Including the phase and the mixed term, the error relative to $e^{-C_1B}$ is at most $(2k+1)e^{-2C_1B}=o(1)$ in the exceptional range.
The reference value is real with modulus at least $e^{-C_1B}/8$ eventually since $L\ge d/2$.
The two summands at zero are conjugates, so their sum retains twice the real part.
This proves (2) uniformly and gives $e^{-o(ds)}$ throughout the earlier test.

### Reversal and the positive content

Extracting the term of index $j+t$ gives precisely $H_{jt}$ in the candidate.
The series $-zP'(z)/P(z)$ gives integral power sums $T_t=\sum_i\alpha_i^t$ for $t>0$ since $P(0)=1$, and $T_0=d$.
Thus $W_k$ is integral of degree at most $L$.
The coefficient bound for $P$ follows from C998 v2 (4) with zero displacements and the same discriminant estimate.
The sum of the $H_{jt}$ is $\binom{d+1}k\le2N$.
Reciprocity and $H_{L-j,k-t}=H_{jt}$ give the stated reversal, which simply permutes the $L+1$ coefficients even if the degree drops.
Bounding the remaining terms before reversal uses $|\alpha_i|^t\le e^{k(s-\Delta)}$ for $0\le t\le k$.
After normalization their combined cost is at most $2d\exp(-k\Delta+O(B))$, negligible against (2) since $k\ge\eta d$.
The upper bound on all terms with $\Delta$ replaced by zero and the reverse triangle inequality give nonvanishing and the first line of (3).

For $W_k/d$ write $q_j=p_j/\binom dj$ and $v_j=[z^j](W_k/d)/(N\binom Lj)$.
With the forward shift $E$ and $D(X)=\sum_{t=0}^k\binom kt(T_t/d)X^t$, cancellation of factorials gives $v=D(E)q$.
Reversing $q$ leaves it unchanged, so reversal of $v$ gives $D^*(E)q$ for $D^*(X)=X^kD(1/X)$.
Commuting the shifts makes $D^*(E)v$ symmetric on $0\le j\le L-k$ since $j+2k\le d$ there.
If $J\ge k$, its first nonzero entry occurs at $J-k$ with value $v_J$ since $D(0)=1$.
Hence $2(J-k)\le L-k$ and $J\le d/2$, also immediate when $J<k$.

For the coefficient of index $J$, the weights $H_{Jt}/\binom{d+1}k$ give the probabilities of $V=k-t$ for $V$ binomial with $k$ trials conditional on success parameter $x$ of density proportional to $x^{L-J}(1-x)^J$.
This follows by integrating the binomial probabilities using the factorial integral in C998 v2.
Put $p=1-e^{-s}$ and $a=kp/(L+2)$.
The estimate $(1-px)^k\le e^{-kpx}\le(1+ax)^{-L-2}$ and the substitution $(1+a)x/(1+ax)$ bound $\mathbb E e^{-sV}$ by $(1+a)^{-(L-J+1)}$.
Eventually $a\le1$, $p\ge s/2$ and $L+2\le d$, so $\log(1+a)\ge\eta s/4$.
Using $|T_t/d|\le e^{st}$ gives the claimed upper bound for the first nonzero coefficient after absorbing $\log d$.
The positive content divides that coefficient, so comparing with the maximum gives the second line of (3) since $L-J\ge d/2-k$.
This reasoning needs no nonzero coefficient at index $L$.

### Scope of the height comparison

The list of properties in the last section of v3 omits a condition used in the proof of C998 v2 (22).
The signed resultant comparison needs $P$ and $Q^\sigma$ to be coprime at every embedding.
The nonzero perturbation $z^k(z-\alpha_1)$ satisfies the stated degree and initial order bounds and preserves projective height under scaling and shifting.
Adding it to $P$ leaves a common zero at $\alpha_1$, so those properties alone cannot justify the resultant step.
For $Q=P+\lambda z^kW_k$ the preceding section supplies $0\ne W_k\in\mathbb Z[z]$ with $\deg W_k\le L<d$.
Irreducibility over $\mathbb Q$ excludes every root of $P$ from the zero set of $W_k$.
Consequently
$$
 Q^\sigma(\alpha_i)=\sigma(\lambda)\alpha_i^k W_k(\alpha_i)\ne0
$$
for every $i$ and every embedding of a number field $K$ containing $\lambda$.
This verifies the missing hypothesis at the exact invocation, even if the top coefficient of $Q$ cancels.
This application requires neither uniqueness of the largest root nor exact degree of the trace and is independent of the conclusion in v3 (4).

Write $\mathcal R=\operatorname{Res}(P,Q)$ and $M=\mathfrak m(Q)$.
At every finite prime the integral coefficients of $P$ and homogeneity of degree $d$ in $Q$ give $|\mathcal R|_{\mathfrak p}\le\|Q\|_{\mathfrak p}^{d}$.
For ramification index $e$ and residue degree $f$, the weight $ef/[K:\mathbb Q]$ on the extending absolute value converts $-\operatorname{ord}_{\mathfrak p}(x)\log p/e$ to $-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p/[K:\mathbb Q]$.
Counting both embeddings of each complex pair, the product formula gives $\mathbb E_\sigma\log|\sigma\mathcal R|/d\ge-\mathfrak m_f(Q)$.
Both $\mathfrak m_f(Q)$ and $m(Q^\sigma)$ are nonnegative because $Q(0)=1$.

In C933 v192 (6) and (9) use the pair $P,Q^\sigma$, degree parameter $2d$, both auxiliary polynomials one and Taylor cutoff $k$.
The sum of degrees is at most $2d$.
The Taylor energy vanishes since $P/Q^\sigma=1+O(z^k)$ at zero.
The distinct interior depths sum to at most $\mu+m(Q^\sigma)$ by centered Jensen, which counts multiplicities and allows circle zeros.
The left side of (9) is $(a_P+a_{Q^\sigma})/2+\log|\sigma\mathcal R|/d$.
Averaging with this sign, applying the finite estimate and using $2d/k\le2/\eta$ gives $a_P+\mathbb E_\sigma a_{Q^\sigma}\ll_\eta 1+M$.
This includes an empty root list for a constant second polynomial.

For each $Z=P,Q^\sigma$ the minimizing list has total displacement at most $a_Z/20$ and undamped energy $2da_Z$.
The circle factor inequality in C998 v2 (4) with extra damping $2/d$ costs at most $1+a_Z/40$ in the logarithm.
Cauchy–Schwarz bounds the remaining series by $\sqrt{2da_Z\Lambda}$.
Averaging the resulting coefficient estimates and adding the finite term bounds the sum of the two projective heights by $O_\eta(1+M+\sqrt{d\Lambda(1+M)})$.
Both local coefficient maxima are at least one, so forming the difference costs at most an additional $\log 2$ globally.
The shift preserves every maximum and the product formula cancels the scalar in $Q-P=\lambda z^k W_k$.
This proves (22) for the trace uniformly in the field and the nonzero algebraic scalar.

With $d/2-k\ge\delta d$, (3) and $B=o(ds)$ give $h_{\rm coeff}(W_k)\gg_{\eta,\delta}ds$.
For $1+M\le d\Lambda$ the square root in (22) dominates and squaring gives $1+M\gg_{\eta,\delta}ds^2/\Lambda$.
The larger range gives this directly since $s\to0$.
As $ds^2/\Lambda=\Lambda(ds/B)^2\to\infty$, the additive one can be absorbed.
For the same $d$ shifts in length $2d$, C933 v181 (7) with its next prediction ratio at most $G$ gives $G\ge(1/512-o(1))(2/\mu)^{1/3}$.
C345 v989 (9) at width $d$ and absolute discriminant at least one give $G\le\Lambda+(2-2/d)\mu$.
Therefore $M/G\gg_{\eta,\delta}(ds/B)^2\to\infty$.
At $k=d/2$ the content comparison permits $J=L$ and supplies no growing primitive height.
The result provides neither separation on all shrinking records nor a construction deciding the unrestricted gap.

### Evidence and source limits

I checked the applicable input decisions and compared the fixed interfaces with the corresponding earlier findings.
In particular the mathematical bodies before assessment history, normalized to LF with one final newline, reproduce the working hashes in [R2854](Yin_R_G2854_v1.md#finding), [R2851](Yin_R_G2851_v1.md#finding), [R2323](Yin_R_G2323_v1.md#finding), [R2835](Yin_R_G2835_v1.md#finding), [R2309](Yin_R_G2309_v1.md#finding) and [R1890](Yin_R_G1890_v1.md#finding).
I checked the discriminant estimate directly and compared [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) at its stated scope without a byte comparison.
I used the earlier results at the indicated interfaces without repeating the full earlier chains.

I accepted the recorded source inspections for the root formula, the strict reciprocity threshold, the discriminant and resultant conventions, centered Jensen and the local weights.
The normalized scalar height issue in Den09 is avoided by using total measure.
The centered formula (1.2) and its proof in Hay59 cover the boundary zeros despite the defective general display in the electronic edition.
I did not re-audit the original publications.
The disk argument proves the closed-disk case of the Grace–Walsh–Szegő coincidence principle directly.
The cited Pri08 inspection concerns the composition inequality.
A separate external locator for the coincidence principle remains unverified within these inputs and is an attribution follow-up only.

### Recheck of the corrected height comparison

At 2026-12-30T11:14 UTC I independently rechecked the [height argument](../../claims/Yin_C_G0998_v3.md#height) in C998 v3 at SHA-256 `A9A3667CC82883D4643EC58036B48F2FA2648569AD171DA3A0A2E907B544C250`.
Restoring the two original sentences in memory in place of the four revised sentences reproduced the original SHA-256 above, confirming that the rest of the file is unchanged.
Since $W_k$ is nonzero and integral of degree less than $d$, irreducibility of $P$ over $\mathbb Q$ gives $W_k(\alpha)\ne0$ at every root of $P$.
Thus $Q^\sigma(\alpha)=\sigma(\lambda)\alpha^kW_k(\alpha)\ne0$ at every embedding, as $\lambda\ne0$ and $P(0)=1$.
This resolves the coprimality qualification for C998 v2 (22), and my full finding on (2) through (4) and the two-root test applies to the corrected file with the same scope and limits.
The separate attribution question for the disk coincidence principle remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C998 v3 statement](../../claims/Yin_C_G0998_v3.md#statement) | I checked the quantifiers, normalization, estimates (2) through (4), uniformity and determinant comparison. |
| [Finding](#finding) | [C998 v3 motivation](../../claims/Yin_C_G0998_v3.md#origin) | I matched the reversal and the two evaluations to the earlier question. |
| [Finding](#finding) | [C998 v3 disk](../../claims/Yin_C_G0998_v3.md#disk) | I checked the reflected energy, radial error, closed disk and specialization in (5). |
| [Finding](#finding) | [C998 v3 evaluations](../../claims/Yin_C_G0998_v3.md#values) | I checked (6) through (8), all assignment probabilities, both signs and the angle threshold. |
| [Finding](#finding) | [C998 v3 trace](../../claims/Yin_C_G0998_v3.md#trace) | I checked integrality, reversal, the error from the other roots, the first nonzero coefficient and the positive content. |
| [Finding](#finding) | [C998 v3 height](../../claims/Yin_C_G0998_v3.md#height) | I checked the coprimality qualification, the application of (22), both size ranges and the endpoint limitation. |
| [Finding](#finding) | [C998 v2 inputs](../../claims/Yin_C_G0998_v2.md#statement) | I used the shrinking hypotheses preceding the additional separation assumption and checked both heights. |
| [Finding](#finding) | [C998 v2 test](../../claims/Yin_C_G0998_v2.md#limits) | I checked the exact phases, coefficient maximum, relative separation and range of indices. |
| [Finding](#finding) | [C998 v2 circle bounds](../../claims/Yin_C_G0998_v2.md#disk) | I checked (4) for arbitrary degree at most d and (5) for the input coefficients. |
| [Finding](#finding) | [C998 v2 coefficient average](../../claims/Yin_C_G0998_v2.md#upper) | I checked (7) and (8) using the bounds on moments and input coefficients and the factorial integrals. |
| [Finding](#finding) | [C998 v2 reversal](../../claims/Yin_C_G0998_v2.md#reverse) | I verified the identity at every nonzero argument with reversal at the prescribed degree bound. |
| [Finding](#finding) | [C998 v2 first index](../../claims/Yin_C_G0998_v2.md#content) | I checked the shift windows and the bound on J independently of the last coefficient. |
| [Finding](#finding) | [C998 v2 all places](../../claims/Yin_C_G0998_v2.md#places) | I checked (20) through (22) for every embedding using rationality and degree strictly below d for the trace. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease in (9), unit endpoints, reciprocity and power degrees. |
| [Finding](#finding) | [C933 v186 Gram bounds](../../claims/Yin_C_G0933_v186.md#statement) | I checked (1) at the same length and with subtraction of twice the total measure. |
| [Finding](#finding) | [C904 v285 Mahler height](../../claims/Yin_C_G0904_v285.md#statement) | I matched (1) in one variable including the finite maxima and the embedding average. |
| [Finding](#finding) | [C345 v108 energy](../../claims/Yin_C_G0345_v108.md#phases) | I checked (3) for the entire reflected list before removing the distinguished roots. |
| [Finding](#finding) | [C999 v2 disk specialization](../../claims/Yin_C_G0999_v2.md#composition) | I checked the single-slot diagonal formula, convex disk and zero padding after rescaling. |
| [Finding](#finding) | [C917 v203 polarization](../../claims/Yin_C_G0917_v203.md#polarization) | I checked the elementary symmetric polynomial representation and its diagonal. |
| [Finding](#finding) | [C998 v1 definitions](../../claims/Yin_C_G0998_v1.md#statement) | I checked the subset expansion and the height conventions in (1) and (2). |
| [Finding](#finding) | [C998 v1 ordinary trace](../../claims/Yin_C_G0998_v1.md#trace) | I matched the power sums and the primitive coefficient normalization. |
| [Finding](#finding) | [C998 v1 difference](../../claims/Yin_C_G0998_v1.md#disk) | I checked (8) for distinct constant-one polynomials. |
| [Finding](#finding) | [C904 v279 projective height](../../claims/Yin_C_G0904_v279.md#statement) | I checked local maxima, the field convention and scalar invariance. |
| [Finding](#finding) | [C904 v275 local weights](../../claims/Yin_C_G0904_v275.md#layers) | I checked the conversion of valuations and the norm calculation in (16). |
| [Finding](#finding) | [C993 v2 finite bound](../../claims/Yin_C_G0993_v2.md#resultant) | I checked (6) with common divisor one and a possible degree drop. |
| [Finding](#finding) | [C993 v2 averaging](../../claims/Yin_C_G0993_v2.md#transfer) | I verified the signed term and the order of averaging for the coprime case. |
| [Finding](#finding) | [C933 v192 conventions](../../claims/Yin_C_G0933_v192.md#statement) | I checked the circle normalization and the zero costs of the two constant auxiliaries. |
| [Finding](#finding) | [C933 v192 pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked (6) with free displacements, a common degree bound and empty lists. |
| [Finding](#finding) | [C933 v192 Taylor bound](../../claims/Yin_C_G0933_v192.md#taylor) | I checked (9) with cutoff k, zero Taylor energy, distinct interior depths and the signed resultant. |
| [Finding](#finding) | [C933 v188 minimization](../../claims/Yin_C_G0933_v188.md#lists) | I checked the energy identity and displacement cost in (6) and (7) for free lists. |
| [Finding](#finding) | [C933 v181 normalization](../../claims/Yin_C_G0933_v181.md#statement) | I matched the power hypotheses, auxiliary even integer and logarithmic ratio in (7). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the use of the next prediction ratio to obtain the constant in the lower bound. |
| [Finding](#finding) | [C345 v989 Gram matrix](../../claims/Yin_C_G0345_v989.md#statement) | I matched the shifts and the width convention. |
| [Finding](#finding) | [C345 v989 upper bound](../../claims/Yin_C_G0345_v989.md#width) | I checked the discriminant and the exponent in (9) at width d. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and measure identity in (17) and (18). |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 for the total root formula, multiplicities and probability measure. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I verified that the scalar height identification on page 1 is unused. |
| [Finding](#finding) | [Smy08 v2 measures](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient and the distinction between total measure and scalar height. |
| [Finding](#finding) | [Smy08 v2 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in Section 9 for a monic polynomial with distinct roots. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the stated inspection scope and the endpoint qualification for the auxiliary lemma. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed page 169 for the record application. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked Section 2 for integer orders, residue degrees and extending absolute values. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2) at constant one with possible circle zeros. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 resultant product for the monic first entry. |
| [Finding](#finding) | [Pri08 source scope](../literature/Pri08/readme.md#composition) | I distinguished Theorem 1.1 on printed page 256 from the local disk specialization. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conditional estimates with the unrestricted alternative for all nonzero integer polynomials. |
