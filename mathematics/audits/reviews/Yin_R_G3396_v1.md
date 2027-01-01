---
author: Yin
---
# Radial jumps and the two first crossings in C1032 v7

## Finding

I found no mathematical gap in (1)–(7), the specialization to shrinking strict records, the one-exterior-root example or the comparison with freely signed densities.
I reviewed the entire working version of [C1032 v7](../../claims/Yin_C_G1032_v7.md#statement) on 2027-01-01T17:55 UTC for Sheng Yin.
The SHA-256 of the full candidate file was `DC03031BF5DE7446B71C3716F72EAEC5994B54262B4584F59E4A19D7641D0FBF`.
This finding concerns the intermediate claim only and makes no Task determination.

I was the isolated reviewing agent in a fresh context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
A lookup of the C855 formulas also exposed a sentence identifying the extent of earlier review coverage without giving its reasoning or verdict.
I then checked the relevant input decisions, the norm argument located after the history in C231, the source evidence and the cited inputs' review findings at the interfaces below.
I received no development dialogue or author defense.

### Arithmetic and the branch

The total logarithm includes the leading coefficient.
For a strict record below both $\log 2$ and $\log\theta_0$, the competitor $2$ gives a ceiling of $\log 2$ and the coefficient bound $2\binom{j}{i}$ at degree $j$ gives attainment.
A zero root could be removed, and any proper factorization of the monic minimizer would have a positive-measure factor of smaller degree with measure at most the minimum.
The nonzero constant coefficient has modulus at most $e^\mu<2$.
Smyth's strict inequality applies to the resulting nonzero algebraic integer distinct from one and gives equality with the reciprocal polynomial, hence constant coefficient one.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^h)$, all extensions of a given embedding of $L$ give the same modulus on $\alpha$ because their $h$th powers agree.
Thus for $\gamma=N_{K/L}\alpha$ one has $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$ by summing positive logarithms over the fibers.
A proper drop would give a lower-degree unit with positive measure at most $\mu$, contradicting strict decrease even at equality.
This proves the required condition for every positive integer $h$.

In the stated class inversion has no fixed root, and the full degree gives distinct images at each power.
Pairing inverses identifies $P_\ell$ with the monic minimal polynomial of $\alpha^\ell$.
The measures $2\mu$ and $4\mu$ separate the two irreducibles, so $F$ has only simple zeros.
For the congruence in C855, $P_2(x^2)=P(x)P(-x)$ gives $P_2\equiv P\pmod 2$.
Writing $P_2=P+2A$ in $P_4(x^2)=P_2(x)P_2(-x)$ gives $P_4(x^2)\equiv P_2(x^2)\pmod4$ since $A(x)P(-x)+A(-x)P(x)$ is even coefficientwise.
Therefore $(P_4-P_2)/(4P_2)$ has integral series and vanishing constant term.
For $h\ge1$ the factorial expansion gives $4^h\binom{1/2}{h}=2(-1)^{h-1}\bigl(\binom{2h-2}{h-1}-\binom{2h-2}{h}\bigr)$.
This verifies the formal substitution for the germ with value one.

### Angular limits and signed moments

The principal factors cut precisely the outward rays of interior zeros inside the disk.
Each point of $U$ is joined to zero by its radius, so the value at zero fixes the product branch throughout $U$.
Its modulus is bounded by the square root of the maximum of $|F|$ on the closed disk.
Radial limits exist off finitely many directions, with value zero at a circle zero reached there.
Conjugation pairs these values, giving real $b_j$, and finite orthogonal projections give $\sum_j|b_j|^2<\infty$ and hence finite $\Delta$.

On each ray the plus approach sends every passed factor's argument $1-z/\beta$ to the lower bank of the negative real axis.
Each such square root changes sign between banks and the other factors agree.
At intermediate zeros both limits vanish.
The odd intervals therefore have variation density $|F(r\xi)|^{1/2}/(\pi r)$ and the even intervals have zero density.
Every direction contributes positive mass just beyond its first zero, including when several zeros share the direction.

On each shortened annular sector the arc sum cancels the radial sum by $\partial_\theta G=ir\partial_rG$.
The smaller angular side runs outward on the plus bank and the larger runs inward on the minus bank.
Moving their sum across the equality leaves $H_{\xi,-}-H_{\xi,+}$ with weight $(r\xi)^{-j}dr/(2\pi i r)$.
This orientation also holds for a single sector of limiting angle $2\pi$.
Below the first zero the banks cancel, and the counterclockwise inner coefficient integral gives zero for negative $j$ and $u_j$ otherwise.
The fixed positive inner radius bounds every power for fixed $j$.
Bounded convergence first closes the angular gaps and then takes the outer radius to one, with no endpoint mass or boundary regularity assumption at a slit.
Summing the contributions of all directions gives (1).

### Crossings and analytic tests

The variation is finite and supported at radii at least $e^{-4B}$ and strictly below one up to null sets.
Dominated convergence gives $M_j\to0$ at the negative end, and a compact subinterval of positive mass gives divergence at the positive end.
A terminating Taylor series would square to a polynomial with even zero multiplicities.
Thus infinitely many integral $u_j$ have modulus at least one while $b_j\to0$.
Both minima exist over all integers, $n\ge j_0$ and $M_{j_0}\le e^{4B}M_{j_0-1}<e^{4B}/2$.
Taking the maximum within each direction can only decrease the sums of depths and squared depths from $6\mu$ and $20E$.
The bounds $\tanh x\le x$ and $\log\cosh x\le x^2/2$ give $0<S\le3\mu$ and $0<\Gamma\le5E$.

Translation by integral $u_j$ preserves the rounding error.
Before $n$ the nearest integer is zero, and at $n$ the strict bound $\delta<1/2$ excludes a tie and forces $c\ne0$.
The error vector beginning with $I_n-c,I_{n-1},\ldots$ has squared norm at most $\delta^2$.
For $0<v<1$ the coefficients of $q(vz)$ have squared norm at most one by circle orthogonality and the series converges uniformly on the slits.
Pairing these sequences and then using domination by $|z|^{-n}$ against the variation gives (9) even for multipliers singular at boundary directions.

Every summand in the exponent before multiplication by $-\lambda$ has positive real part.
On the ray of $\xi$ its own contribution is $\tanh(T_\xi/2)\coth(t/2)\ge1$.
Hence (9) bounds $|c|e^{-\lambda S}$ by $\delta+e^{-\lambda}M_n$ simultaneously on all rays.
At $\lambda=S^{-1}\log(|c|/(2\delta))$ this gives $M_n/|c|\ge (|c|/(2\delta))^{1/S-1}/2$ for every $S>0$.

For $D\ge1$ the two recurrences give leading coefficients $2^{D-1}$ for $\mathcal T_D$ and $\mathcal U_{D-1}$.
The finite exponential sum for $\mathcal U_{D-1}$ gives the bound $D$ even at $y=\pm1$ and telescopes after multiplication by $2i\sin\theta$.
This proves (11) without division at an endpoint.
With $A=\cosh^2(T/2)$ the two lowest Laurent terms each contribute $2^{D-1}(2A)^{-D}$ at power $-D$.
Multiplication by $Z^D$ therefore produces a polynomial with value $A^{-D}$ at zero.
On the circle the two terms in parentheses are real and purely imaginary respectively.
The difference $1-y^2-(1-x^2)/A^2$ equals $2(A-1)(1+x)/A^2\ge0$, so (11) and the interior circle mean give the disk bound.
On the designated slit $1\le\cosh t\le2A-1$ keeps $y$ in $[-1,1]$ and $\sinh(t)/A\le2\tanh(t/2)\le t$ gives (12).
The constant polynomial one covers $D=0$.

Since $\sum_\xi\log A_\xi=\Gamma$ for $A_\xi=\cosh^2(T_\xi/2)$, the full product with $W_\lambda$ has value $e^{-D\Gamma-\lambda S}$ at zero.
On each ray its own polynomial cancels $D$ powers in the modulus, leaving $|z|^{-j_0}(1+4BD)e^{-\lambda}$ as a majorant after all other disk bounds.
With $\lambda=\log((1+4BD)e^{4B}/(2\delta))$ the modulus of the integral is at most $\delta$.
Taking logarithms of $|c|e^{-D\Gamma-\lambda S}\le2\delta$ gives exactly the second inequality of (4), including the factor $S$ on both loss terms.

### Constants, kernel and scope

Since $B\le\mu$ and $B^2\le E\le B\mu$, one may eventually use $\delta=5\sqrt B$ and $L=\log(1/B)\to\infty$.
The bound $|I_n|\le(1+\delta)|c|$ gives the logarithmic lower bound $(1/(3\mu)-1)(L/2-\log 10)-\log(2(1+\delta))$.
Its ratio to $L/(6\mu)$ tends to one.
When $DE\le L$, the loss $\log(1+4BD)\le\log(1+4L/B)=O(L)$ is multiplied by $S=o(1)$.
Thus $5DE\ge D\Gamma\ge L/2-o(L)$, and $DE>L$ already suffices.
These estimates require no uniform bound on the number of rays or on the boundary values of $H$.
With one exterior root, conjugation makes it real and both powered interior zeros positive.
On the interval between them the opposite limits are conjugate, so the real continuous nonzero density has constant sign and $D=0$.

For each fixed input and integer $J$, the power factors and the radial variation densities are bounded.
The series of absolute values is controlled up to a constant by $2/((1-r)+(1-s))$, integrable on the square by splitting along the diagonal.
This includes pairs on the same ray as both radii approach one.
Termwise integration with the conjugated measure gives the squared moduli at indices $J-k$ for all $k\ge0$.
Since $1/10>1/11$, a sequence violating $D>L/(11E)$ under the error hypothesis at arbitrarily small $\mu$ would contradict (5).
Consequently the specified floor gives $J<n$ and every term of (6) is a squared rounding error, proving (7).
At this index $\mathcal K_J>25B$ would force $\Delta^2>25B$ for sufficiently small $\mu$, and equality alone gives no such inference.

For the free real zeros, $V(\infty)=1/v$ removes the polynomial part in the partial fractions and evaluation at zero gives total mass one.
Modulus one on the circle and convergence beyond it give positive-index coefficient energy $1-v^2$ for $V$.
Scaling gives $v^2/(1-v^2)\to0$ for the moment sum since $v\le b^m$.
For each fixed $m$ the bound $b^k\sum_i|w_i|$ is square summable, allowing the stated smoothing accuracy before increasing $m$.
Thus $n=0$ eventually, and the binomial test gives $\liminf_m M_0\ge(1-a)^{-h}$ for each fixed $h$.
Letting $h$ grow forces $M_0\to\infty$, whence $M_{-h}\ge a^h M_0$ sends $j_0$ to minus infinity.
For each fixed integer offset $p\ge0$, the kernel at $j_0+p$ is eventually bounded by the vanishing negative-index energy.
This example allows arbitrary signed densities and controls only fixed offsets.
The lower bound for the actual jumps at the varying cutoff and the small-record error question remain open in this argument.
The test gives no decision about univalence of $X^{-1}+X^kH(X^N)-R(X)$ on the specified preimage of $U$.

### Source evidence

I found the source evidence adequate for these uses.
I used the retained Den09 v1 inspection for Haar probability and the Hay59 electronic edition, Part I, Section 1.2, pp. 3–4, (1.2), for the centered Jensen formula.
Removing a monomial preserves the boundary modulus and the interior corrections cancel the negative root logarithms in the center value.
Circle zeros contribute integrable logarithms and zero correction.
The malformed general display noted in Hay59 does not affect the centered formula.
I used the recorded Smy71 inspection for the strict threshold on printed p. 169 and checked the norm and congruence calculations above against their fixed inputs.
The constant endpoint in the coefficient lemma of Smy71 is outside its applications in the main theorem.
I checked the two generating functions and their series conditions directly in the retained Nat26 release 1.2.8 HTML.
The interval in C855 (SC1) and the positive normalization in C475 are comparisons only.
I relied on the local inspection evidence for the original papers and undertook no new whole-source proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1032_v7.md#origin) | I checked the comparison of the absolute and signed crossings as motivation. |
| [Finding](#finding) | [C1032 v7 statement](../../claims/Yin_C_G1032_v7.md#statement) | I checked every hypothesis, normalization, error restriction and conclusion in (1)–(7). |
| [Finding](#finding) | [Branch and jumps](../../claims/Yin_C_G1032_v7.md#jumps) | I checked power separation, integral coefficients, every ray, orientation and both boundary limits. |
| [Finding](#finding) | [First crossings](../../claims/Yin_C_G1032_v7.md#crossings) | I checked existence on the integers, the bounds in (2)–(3), rounding and the analytic test (8)–(9). |
| [Finding](#finding) | [Exponential multiplier](../../claims/Yin_C_G1032_v7.md#mass) | I checked simultaneous attenuation and the first estimate in (4) for every positive value of $S$. |
| [Finding](#finding) | [Polynomial multiplier](../../claims/Yin_C_G1032_v7.md#polynomials) | I checked both recurrences, the endpoints, the constant coefficient and both modulus bounds including $D=0$. |
| [Finding](#finding) | [Product estimate](../../claims/Yin_C_G1032_v7.md#delay) | I checked the value at zero, change of index, choice of parameter and second estimate in (4). |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G1032_v7.md#small) | I checked both constants in (5), uniform separation of the crossings and the single exterior root case. |
| [Finding](#finding) | [Kernel identity and cutoff](../../claims/Yin_C_G1032_v7.md#kernel) | I checked absolute convergence for every integer cutoff and the precise implication (7). |
| [Finding](#finding) | [Free signed densities](../../claims/Yin_C_G1032_v7.md#limits) | I checked the finite product, smoothing, diverging variation, fixed offsets and limits on the inference. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of the preprint for the probability integral and natural logarithm. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and removal of roots at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with multiplicities and boundary zeros at radius one. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I matched Parts C and D to the original reciprocal input and the unrotated square root. |
| [Finding](#finding) | [C855 v2 calculation](../../claims/Yin_C_G0855_v2.md#argument) | I checked the substitution before (SC9) and the interval in (SC1) used for comparison. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#statement) | I checked the modulo-four premise of the C855 calculation on the same powered polynomials. |
| [Finding](#finding) | [C860 v2 source](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | I checked the scope of Dim19 v1, Lemma 2.1, pp. 3–4, for monic integer polynomials. |
| [Finding](#finding) | [Nat26 18.12.8](../../literature/pdf/Nat26/section-18-12-20261103.html#E8) | I checked the first-kind numerator and denominator for the generating series inside the unit disk. |
| [Finding](#finding) | [Nat26 18.12.10](../../literature/pdf/Nat26/section-18-12-20261103.html#E10) | I checked the second-kind numerator and denominator on the same domain. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked precisely the reduction from the degree minima in (9) to the polynomial hypotheses. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the reciprocal conclusion for an irreducible minimizer. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on printed pp. 169–175. |
| [Finding](#finding) | [Smy71 U001 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the endpoint qualification and its scope for the record reduction. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | I checked Part D for a degree-lowering power of a nontorsion unit. |
| [Finding](#finding) | [C231 v1 norm argument](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the embedding and degree comparison used for a strict record. |
| [Finding](#finding) | [C475 v1](../../claims/Yin_C_G0475_v1.md#statement) | I compared the positive value at zero of the finite Blaschke product with the free real factors. |
| [Finding](#finding) | [C855 selection](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked the selected germ calculation and its precise congruence input. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the independent evidence on the scaled binomial formula and the germ before (SC9). |
| [Finding](#finding) | [C860 selection](../../claims/Yin_C_G0860_v2.md#decision-whole-independent-review-2026-11-04) | I checked the selected original depth premise only. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | I checked the recorded inspection of the finite coefficient argument in Dim19 v1. |
| [Finding](#finding) | [C933 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of (9), Smyth’s theorem and the norm descent. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked independent coverage of the record reduction and its inputs. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I checked the selection of the norm product and its evidence. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review of the equal-modulus fibers and degree loss. |
| [Finding](#finding) | [C475 selection](../../claims/Yin_C_G0475_v1.md#decision-complete-isolated-whole-adoption) | I checked the identification of the comparison statement only. |
| [Finding](#finding) | [R687 v1](Yin_R_G0687_v1.md#whole-compression-independent-finding) | I checked the normalization covered by the earlier comparison evidence. |
| [Finding](#finding) | [S97 context](../../strategies/Yin_S_G0097.md#criteria) | I used the one-branch question only to identify the motivation. |
| [Finding](#finding) | [Individual context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the supplied continuation for context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted total logarithm with the scope of the intermediate result. |
