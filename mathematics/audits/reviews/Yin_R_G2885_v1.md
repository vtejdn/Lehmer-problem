---
author: Yin
---

# Independent review of the degree gap for quadratic interpolation on a trace block

## Finding

At 2026-12-30T12:55 UTC I found **no mathematical gap** in the [degree estimates (1) and (2)](../../claims/Yin_C_G0904_v318.md#statement) or the argument through (8) and the concluding comparisons.
I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v318.md` at SHA-256 `59BA726B02E7FE822F839F780DE33BD0076ED742C5C447D25B45E29653633256` for Sheng Yin.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed candidate, review questions, delegation context and the scope of the common problem.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with Claim assessment histories withheld.
I then compared the applicable decisions, source inspections and earlier findings with the uses below.
I used no development dialogue or author defense.
This finding covers an intermediate necessary condition on selected shrinking records and makes no Task assessment.

### Records, blocks and interpolation

The constant $2$ supplies a ceiling $\log 2$, and the coefficient bound $2\binom ji$ at this ceiling gives attainment in each bounded degree.
Hence $d$ tends to infinity on the specified sequence.
Strict decrease excludes a removable zero and any factor of smaller degree with positive measure at most $\mu$.
Below $\log 2$ the leading and nonzero constant coefficients have modulus one, and below Smyth's threshold the irreducible monic polynomial is reciprocal.
Inversion has no fixed point since the roots are nontorsion.
For a root $x$, a positive integer $n$ and $F=\mathbb Q(x^n)$, each extension of a given embedding of $F$ gives $x$ the same modulus.
The relative norm $z=N_{\mathbb Q(x)/F}x$ therefore has total measure $\mu/[F:\mathbb Q(z)]>0$.
A proper degree drop contradicts strictness even if this equals $\mu$.

The selection in v310 uses the strict inequality $M(\lfloor\sqrt d\rfloor)>\exp(1/\log d)\mu$.
Under failure of the unrestricted gap, one can take the cutoff $d_0$ large enough that the smaller minima are below $\log 2$ at every step starting above the cutoff.
If all late selections failed, passing to the first degree attaining each smaller minimum would cost a total logarithmic factor at most $2/\log d_0$ since successive degrees are at most square roots.
This would bound the starting minimum below by $\exp(-2/\log d_0)M(d_0)>0$.
Thus arbitrarily late selected records exist under that hypothesis.

Degree preservation excludes torsion quotients of different roots, so the labels in the block action are exactly inverse pairs.
At ceiling one the partition and the sharper block count give $u\ll(\log(3d))^{36}$ and $b=d/(2u)\ge d^{2/3}$ eventually, including $u=1$.
The setwise stabilizer of the roots of $B$ fixes exactly its coefficient field $E$.
Its index is $u$, and a node stabilizer preserves its block, giving $[\mathbb Q(t_i):E]=b$.
Consequently $t_i+a\ne\pm2$, and the two roots are distinct integral inverses.
The interpolant of degree less than $b$ is unique and has algebraic coefficients, and its complement is $T+a-A$.
Their product cannot be identically one since its factors would have constant sum.
Thus $B$ divides the nonzero $G$, and $b>2$ rules out degree at most one for either interpolant.
This gives $2r\ge b$, $\deg C=e$ and leading coefficient $\gamma^2$ for $C$.

### Denominators in (3) and (4)

Write $N=[K:\mathbb Q]$.
At a prime over $p$ of ramification index $e_{\mathfrak p}$ and residue degree $f_{\mathfrak p}$, the logarithm in the candidate equals the logarithm extending $|p|=p^{-1}$ multiplied by $e_{\mathfrak p}f_{\mathfrak p}$.
Relative local degrees sum to the extension degree, and both complex embeddings count separately.
This gives the field invariance and scalar product formula used throughout.
The unit leading term of $t^j$ in degree $j$ gives triangular recovery of the coefficients, so substituting $t$ preserves finite maxima.
Reduction after scaling proves multiplicativity of those maxima.

Put $a_{\mathfrak p}=\max(1,\|A\|_{\mathfrak p})$.
When this exceeds one, the square strictly dominates by integrality of $a$.
Otherwise a zero reduction of $G$ would force two polynomial units to have sum $T+\bar a$.
Thus $\|G\|_{\mathfrak p}=\|C\|_{\mathfrak p}=a_{\mathfrak p}^2$, since $B$ is monic integral.
In particular the finite log norm of $C$ already equals its positive part.
Factoring $C$ gives finite logarithm $2\log|\gamma|_{\mathfrak p}+\sum_i s_i\log^+|v_i|_{\mathfrak p}$.
The corresponding circle measure is $2\log|\sigma\gamma|+\sum_i s_iR(\sigma v_i)$, also at double quadratic roots over the endpoints.
The leading terms cancel by the product formula.
The conjugates of $B(t)$ occur equally often and their product over the $u$ blocks is $X^{-d/2}P(X)$.
This proves (3), which for a constant cofactor gives $L=0$ and $\mathcal M_t(C)=-2J$ without assuming $J=0$.

For (4) put $F=4G(t)$ and $L_Y=\partial Y/Y$ at one embedding.
The formulas $L_F-L_D=UW/(FD)$ and $L_F-2L_U=W/(FU)$ hold by differentiation.
Using the first on $|U|\ge1$ and the second on $|U|<1$ gives the factor $\min(1,|U|)$ on the right after clearing the denominators.
Its integrated log is $m(U)-\int\log^+|U|$.
Clearing Laurent powers gives rational presentations of degrees at most $2r$ for $U,D$ and $6r$ for $F$.
The rational logarithmic derivative estimate therefore bounds the mean log of $1+|L_F|+|L_D|+2|L_U|$ by $\log(3r)+O(1)$ uniformly in the complex coefficients.
The omitted zeros form a finite set and the signed polynomial logarithms are integrable.

Writing $I_U$ for the averaged positive integral, the resulting inequality is
$$
 2I_U\le \mathbb E_\sigma m(U^\sigma)+\log4+\mathcal M_t(G)
       +2h(a)+\log13+\log(3r)-\mathbb E_\sigma m(W^\sigma)+O(1).
$$
Here $|D^\sigma|\le13\max(1,|\sigma a|)^2$ on the circle.
The coefficient of $X^{r+2}$ in $W$ is $2\gamma(2r-2)$, nonzero also for $r=2$.
The signed mean of $\log|\sigma\gamma|$ is at least $-J$ by the scalar product formula and the finite maxima.
Thus the last measure is at least $\log r-J$.
Using $\mathbb E_\sigma m(U^\sigma)\le I_U$ cancels one copy of $I_U$ without assuming any signed measure is positive.
Recovering $A(t)$ costs at most $h(a)+O(1)$, giving $I(A)\le\mu/u+L-J+O(1+h(a))$.
The leading coefficient bound at infinity and the finite maximum yield $h(\gamma)\le I(A)+J$.
The direct quadratic bound on $I(G)$ now gives the second line of (4).
R2879 covers the integral statement of v315.
The signed estimate for $W$ and the exact $2J$ in (3) justify the extension here.

### Matching with arbitrary finite denominators

For $e=0$ both root sums are empty.
Otherwise $1\le s=s_i\le e<r$ and the translated coefficient $C_s(v_i)$ is nonzero.
For $v=v_i$ and $|v|_{\mathfrak p}\le1$ its modulus is at most $a_{\mathfrak p}^2$ by the integral binomial coefficients.
For $R_0=|v|_{\mathfrak p}>1$ the quadratic gives $|A(v)|_{\mathfrak p}\le R_0$ and $|d_v|_{\mathfrak p}=R_0$ for $d_v=2A(v)-v-a$, since $d_v^2=(v+a)^2-4$ even above two.
In the vanishing equations for $1\le j<s$, the products $A_k(v)A_{j-k}(v)$ and the preceding coefficient have modulus at most $R_0^{2-j}$ by induction.
Dividing by $d_v$ gives $|A_j(v)|_{\mathfrak p}\le R_0^{1-j}$.
At $s$ direct expansion costs $a_{\mathfrak p}R_0^{r-s}$ for $A_s(v)$.
Since $|B(v)|_{\mathfrak p}=R_0^b$, this bounds $|C_s(v)|_{\mathfrak p}$ by $a_{\mathfrak p}R_0^{r+1-s-b}$, which suffices for (6).
Summing over distinct roots costs at most $2eJ$ after normalization.

At every embedding $X^bB(t)$ is monic with $2b$ simple roots, and their total positive log modulus is at most $\mu\le1$.
In v316 the diagonal of the damped energy costs $O(b\log(2b))$.
Reflection and damping cost $O(b)$ off the diagonal in addition to the negative log modulus of the discriminant, whose mean is nonpositive by integrality.
The positive kernel count at scale $2/\sqrt b$ and the at most $\sqrt b$ discarded exterior roots therefore give the stated mean error $O(\sqrt b\log^{3/2}(2b))$ after charging the marked inverse pairs.
The remaining losses in the lower bound for $B(v)$ count each nearby trace once.
These estimates use integrality only for the node polynomial.

For the complex coefficient bounds the circle of radius $b^{-2}$ changes $qR$ by at most one for $q\le b$ because $|R(v)-R(w)|\le\sqrt{|v-w|}$.
Extraction of coefficient $s$ costs $b^{2s}$.
Factoring $C(t)$ bounds its log maximum by $2\log^+|\sigma\gamma|+\sum_i s_i R(\sigma v_i)+2e\log2$.
The quadratic then bounds the maximum of $A$ as in v316.
In (12) there, $d_v=0$ gives $G_1(v)=-A(v)=\pm1$, forcing $s=1$.
Otherwise the recursion up to $s-1$ uses only complex division by $d_v$ and the bound $|A(v)|\le1+|v+a|$.
When $d_v\ne0$, its mean negative log modulus is at most $h(d_v)\le h(v)+h(a)+O(1)$ by its square and the product formula.
This controls the multiplicity terms by $O(e\log(2b)+eh(a)+L)$.

Every zero-distance pair is retained, so division by $B(v)$ occurs only at nonshared roots.
Each unmatched root charges nearby nodes to distinct earlier partners at distance at most twice its distance to the respective node.
Averaging over the fixed list of ordered distinct cofactor pairs costs $O(e^2+eH)$ since $h(v_i-v_k)\le h(v_i)+h(v_k)+\log2$ and $h(v_i)\le\mathfrak h(v_i)+\log2$.
The matched main terms of the direct coefficient estimate cost at most $eH$.
The averaged weighted archimedean root sum is at most $L$.
Consequently the entire archimedean error is bounded by
$$
 O\big(e(\sqrt b\log^{3/2}(2b)+e+1+h(a)+h(\gamma)+L)\big).
$$
R2880 covers the integral case of v316, where the archimedean error majorant also controls the full cofactor measure.
Here the explicit $L$ in the error covers the finite part directly.
Let $H_f$ be the full finite part of $H$, let $H_u$ be its mean unmatched archimedean part and let $E_1$ bound the preceding archimedean error.
The product formula on $\prod_i C_{s_i}(v_i)$ gives $0\le -(b-r)(H_f+H_u)+E_1+2eJ$.
In particular even a root matched at every embedding contributes its finite height here.
The remaining matched sum is at most $\mu/u+eb^{-2}$ because the matched nodes are distinct and the transfer costs at most $b^{-2}$ per pair.
Using (4) for $J$ and $h(\gamma)$ and absorbing $eb^{-2}$ gives (5) with coefficient one on $\mu/u$.

### Descent and the integer polynomial in (7)

Over the block splitting field a nonconstant square class relation would produce a weight-two relation by addition of its translate under a three-cycle on mixed entries.
Transitivity on pairs would then identify all classes.
Thus in the unequal case any $b-1$ classes are independent and the successive quadratic extensions permit a single flip on that subset.
A relation involving all $b$ classes may force the omitted sign, and either outcome suffices.
The conjugate differs at a prescribed node and agrees on at least $b-2$ nodes.
This is impossible for $r<b-2$.

For equal classes the ordered pair stabilizer in the alternating group has trivial sign on a chosen square root of the ratio.
Transitivity on triples and normalization of the common sign defect yield the unique compatible ratios in v314.
Their equivariance gives one simultaneous sign character over $E$.
Every even permutation lifts with positive sign by correcting in the kernel or using generation by three-cycles when the character factors through the permutation image.
For a mixed assignment exchange two opposite positions and correct parity by interchanging two positions of the same sign among the remaining $b-2$ positions.
This works for $b\ge6$ and changes just two values, again impossible.
A uniform assignment goes to itself or its complement, so $G$ and $C$ are fixed over $E$.
The distinct cofactor roots form an invariant set there, giving $C_{\rm red}\in E[T]$.

Write $\ell$ for their number.
The product over $u$ embeddings of $E$ is monic rational of degree $2u\ell\le2ue$.
Each embedding extends to exactly $N/u$ automorphisms of $K$, and their restrictions give the same entire factor for that embedding.
Averaging the sum of the $R$ values within each factor thus gives $m(V)=u\sum_i\mathbb E_\sigma R(\sigma v_i)$.
Coincidences across factors keep their multiplicities, as do double roots above $\pm2$.
Clearing denominators minimally gives the primitive $Q=qV$ since $V$ is monic.
For every prime $\log\|V\|_{\mathfrak p}=-\log|q|_{\mathfrak p}$ by primitivity.
Each conjugate quadratic contributes $\log^+|\sigma v_i|_{\mathfrak p}$ by multiplicativity.
For each chosen extension $\sigma$, summing over primes permutes them with their absolute norms preserved.
Thus $\log q=(u/N)\sum_{\mathfrak p,i}\log^+|v_i|_{\mathfrak p}$ and $m(Q)=m(V)+\log q=uH$.
For $\ell=0$ this gives $Q=1$.

### Strict comparison, tails and scope

Under (8) both $e$ and $2ue$ are $o(\sqrt b)$, the latter by cancellation of $u$.
Thus $b-r=(b-e)/2\ge b/3$, $r<b-2$ and $2ue\le\lfloor\sqrt d\rfloor$ eventually.
The shift condition gives $1+h(a)=o(\sqrt b)$, and $H\le L\le eH$ also holds for empty sums.
Moving the $L$ term of (5) to the left after this bound gives the displayed inequality with an absolute $C_1$.
Since $\mu\le1$, $u\ge1$ and $0<\tau\le1$, (8) gives $e^2/b\le\eta^2\tau$ eventually.
Taking $C_1(\eta+3\eta^2/2)\le1/2$ ensures a positive denominator and the stated bound by $1+\tau/2$ uniformly down to $\tau=0$.
For the actual $\tau>0$ this is strictly less than $\exp(\tau)$.
The definition with the cap at one gives $\exp(\tau)\mu\le M(\lfloor\sqrt d\rfloor)$ in both cases.
Thus the earlier minimum forces $m(Q)=0$, whence $H=L=0$.

The primitive polynomial is now monic with all roots in the closed disk and none zero.
The monic polynomials on their powers have integral coefficients by symmetry and a fixed binomial bound.
There are only finitely many such polynomials, so two positive powers of each nonzero root agree, including for repeated factors.
This is the measure-one characterization recorded in Smy08, with a complete local argument in the candidate.
Consequently $1/G(t)$ has precisely $b$ inverse pairs of nonzero nontorsion poles, all on the original orbit, with no cancellation by the numerator.
Its pair height $T=I(G)+2J$ is $O(1+h(a))=o(\log\log d)$.
The variable-height estimate of v310 applies to this field and presentation.
Both $\exp(8T)$ and $\exp(12T)$ are $(\log d)^{o(1)}$, while $\log(2+b)\ge(2/3)\log d$.
This contradicts both alternatives of v310 (2) along any such subsequence, proving (1) with an absolute constant.
The starting index can depend on the sequence and the rate of the shift hypothesis.

Voutier's unnumbered theorem applies to a nonzero nontorsion root of the irreducible $P$ of degree $d\ge2$ and gives the lower bound for $d h(x)=\mu$.
Using $\tau\ge1/\log d$, the block count and $\log(2b)\le\log d$ gives exponent $3+1+36+3/2=83/2$.
The right side of (2) diverges since $\sqrt b\ge d^{1/3}$.
For degree at least $b$ the excess is at least $b/2$, which suffices for both bounds.
The result leaves the larger interpolation degrees below $b$ possible and provides no construction forcing an interpolant below the bound.

### Evidence and limits

I checked the selected decisions and matched the mathematical text through its last prose newline in C933 v35 and C904 v310, v313, v314, v315 and v316 to the respective digests in R1890, R2866, R2875, R2878, R2879 and R2880.
I used these findings only for the unchanged inputs indicated below and checked the additional steps of v318 independently.
I found the local source evidence sufficient at the stated interfaces.
The total measure formula in Den09 is unaffected by the separate degree correction for absolute height.
I used the recorded source inspections at statement and applicability depth, including Voutier's author edition on pages 1 and 3.
I did not re-audit the external proofs or every earlier Claim in the dependency chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#statement) | I checked both degree bounds, all choices of branches, the common shift and the selected sequence hypothesis. |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#origin) | I checked the roles of the earlier divisibility, derivative and matching results. |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#heights) | I checked the signed cofactor measure, finite maxima and block average in (3). |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#denominators) | I checked the derivative identities, extreme coefficient and both inequalities of (4). |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#transfer) | I checked (5) and (6) for arbitrary coefficients, all multiplicities and shared roots. |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#descent) | I checked the two square class cases and all embedding and prime contributions to (7). |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#selection) | I checked (8), the strict comparison, the pole contradiction and the exponent in (2). |
| [Finding](#finding) | [C904 v318](../../claims/Yin_C_G0904_v318.md#limits) | I checked the remaining degree range and dependence on one common shift. |
| [Finding](#finding) | [G0001 v1](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the individual continuation cited for context. |
| [Finding](#finding) | [G0002 v1](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and restricted conclusion with the unrestricted question. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and the relative norm argument for every power. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the strict selection and the joint height and pole hypotheses of (2). |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#selection) | I checked the smaller degree iteration under failure of the unrestricted gap. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#block) | I checked how the common support and alternating action enter the variable height bound. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#cover) | I checked coverage of the orbit and simultaneous survival of the poles. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#short) | I checked the order class and the parameters of the degree estimate. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the uniform comparison with the earlier minimum. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked scalar normalization, extension invariance and multiplicativity. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#statement) | I checked the block size, field and allowed shifts. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#fields) | I checked orbit sizes, distinct unit values, interpolation and divisibility. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#classes) | I checked independent signs on any collection omitting one node. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#ratios) | I checked the simultaneous sign character and positive lifts. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#choices) | I checked the placement of signs under even permutations. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#height) | I checked finite coefficient recovery under trace substitution. |
| [Finding](#finding) | [C904 v315](../../claims/Yin_C_G0904_v315.md#statement) | I checked the precise scope of the integral power inequality (1). |
| [Finding](#finding) | [C904 v315](../../claims/Yin_C_G0904_v315.md#comparison) | I checked the single embedding calculation (7)–(8) before the integral leading coefficient bound. |
| [Finding](#finding) | [C904 v315](../../claims/Yin_C_G0904_v315.md#quadratic) | I checked the substitution and the contribution of the block alone to (6). |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#statement) | I checked the height conventions in (1) and the integral hypotheses of (2). |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#finite) | I checked the translated coefficient recursion and which finite estimates require replacement. |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#potential) | I checked the averaged discriminant estimate and the losses near trace nodes. |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#coefficients) | I checked (8)–(13) at a complex embedding and the new averaging bound. |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#matching) | I checked the single charge per node in (14) and the ordered pairs in (15). |
| [Finding](#finding) | [C904 v316](../../claims/Yin_C_G0904_v316.md#product) | I checked the explicit errors in (16) and the product formula on distinct roots. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the partition and independent alternating actions at bounded measure. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the action on inverse labels and the sharper block count at ceiling one. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked that (2) applies to any block of the uncompressed record labels. |
| [Finding](#finding) | [C933 v27](../../claims/Yin_C_G0933_v27.md#signs) | I checked the product basis argument for all prescribed independent signs. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count in (16), including ramification. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective weights for fractional coefficients. |
| [Finding](#finding) | [C979 v13](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) for arbitrary nonzero rational functions at their presentation degrees. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups giving the positive logarithm estimate in (7). |
| [Finding](#finding) | [C917 v96](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the use of an arbitrary positive scale in the proof of (7). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic measure, multiplicities and circle singularities. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the distinction between the total measure and absolute height. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the strict factor one quarter and the degree normalization in the unnumbered theorem. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocity threshold used for the record. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height convention and Kronecker qualification for repeated factors on page 322. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal valuation and the absolute prime norm. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula including boundary zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field, orbit and fixed field facts in characteristic zero. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked uniqueness at distinct complex nodes. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the record and positive power part of the earlier review. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the reviewed pole bound for variable height and arbitrary fields. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared the product formula and extension conventions. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I compared the block and sign arguments independently of the unit test for integral coefficients. |
| [Finding](#finding) | [R2879](Yin_R_G2879_v1.md#finding) | I checked the scope of the integral power estimate and the embedded derivative identities. |
| [Finding](#finding) | [R2880](Yin_R_G2880_v1.md#finding) | I checked the scope of the integral matching estimate and its use of primitivity. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the arbitrary rational function scope of the logarithmic derivative estimate. |
