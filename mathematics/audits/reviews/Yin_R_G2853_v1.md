---
author: Yin
---

# Independent review of the two occupied indices in C999 v4

## Finding

At 2026-12-30T10:17 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0999_v4.md#statement) or the full argument of C999 v4.
I checked the entire 19,592-byte working file `mathematics/claims/Yin_C_G0999_v4.md` at SHA-256 `932F34ABF2C08A8F2044AA6C5318C6482FD39F91A879DF28C16872963C44EA31`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the mathematical scope, startup facts and requested checks without development dialogue, author defenses or a prior verdict on this candidate.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, review findings, bindings and source evidence.

The conclusion gives necessary conditions along the stated sequences with $B_i\in\mathbb Z[X]$ and an occupied even strict interior index.
The ordering of the outputs, $\lambda$ and the choice of $j$ may depend on the input.
All comparison constants can be absolute, with unrestricted cyclotomic multiplicities and no bound on $N/\deg P$.
This intermediate review gives no Task verdict.

### The two height estimates and the central index

Reciprocity gives $1\le q\le N/2$, and the cyclotomic factors contribute zero to $m(R)=\mu$.
In C933 v192 take $(X,Y)=(R,1)$, degree bound $N$, both auxiliaries equal to one and Taylor cutoff $q$.
Coprimality and the degree sum condition hold with equality in the latter.
The log resultant is zero, $W=\mu$, and $R=1+O(z^q)$ at zero gives $V=0$ and $E=0$, including at $q=1$.
The sum $B$ of the depths of distinct interior zeros is at most the sum with multiplicities, which equals $\mu$ since $R(0)=1$.
Put $M=\mu+H(1+B)\le 1/2+3H/2$.
I read the phrase "sum $S$ of the two minimized costs" with the precise normalization $S=a_X+a_Y$ at the minimizing lists in C933 (6).
The unscaled objective $N a_Z+100N\sigma_Z$ plays no role in this substitution.
Equation (9) of C933 gives $S\le 2C_2M$.
The middle expression of (12) with $J=1$ then gives
$$
 \int |\log|R||\,d\nu\le C_3(2M+S)\le 2C_3(1+C_2)M.
$$
The choice of a larger $J$ inside the proof of (9) leaves (12) available at $J=1$.

The identity rows for $1/R$ give joint height $h=\int\log^+|R|\,d\nu$ bounded by this integral.
Irreducibility in characteristic zero, $P(0)=1$ and $\mu>0$ give simple nonzero nontorsion roots, and the numerator cancels none.
The whole order-one nontorsion class is therefore $P$.
C147 v304 (2) applies with denominator measure at most one and gives $\mu\gg e^{-24h}$.
A bounded subsequence of $H$ would bound $h$ there, proving $H\to\infty$ by contradiction.

The three real polynomials have constant one, so pairwise distinctness and the dimension give an affine line with real parameters.
A coefficient equal at two of its three points is constant on the line.
Equality in the triangle bound for a strict interior multiplier makes every subset product identical, and exchanging one factor forces all the unimodular parameters to coincide.
Reality leaves $(1\pm X)^N$.
The plus choice repeats $R$, and the minus choice forces equality at the occupied even position for the other kernel as well, leaving no third output.
Thus (3) holds and the three coefficients at every occupied strict interior index are distinct.
For $|r_l|=1$ both integral output coefficients would vanish, which excludes that possibility.

Let $a$ be the last occupied index through $N/2$.
If $a/N$ were below $\min(1/2,\epsilon_{L/2})$, reciprocity would give the end intervals of width $a$ required in C345 v337 (2), where $L$ is the logarithm of the plastic number.
Eventually $\mu\le L/2$, so the signed copy there would give $1=\pm r_a$ at degree $N$.
This proves the claimed absolute central range, including the possibility $a=N/2$.

### Integer spacing and the squared roots

The oriented factors $1+\zeta X$ have product of their parameters equal to one, so the multiplicity of $-1$ is even after conjugate pairs are removed.
Even degree gives the same parity for $+1$.
Either orientation works at zero linear coefficient.
Conditioning on the counts in each pair leaves independent uniform choices in the pairs represented once.
Their selection probability $2l(N-l)/(N(N-1))$ and the telescoping bound give $1-b_l\le l(N-l)x/(N-1)\le lx$ even for negative real parts.

For $p=l/N$ the squared factor modulus on the extraction circle is $1-2p(1-p)(1-\Re(\zeta e^{it}))$.
Taking square roots and using $\sum\zeta=N(1-x)$ gives the exponent in (4).
The mode at $l$ has mass at least $(3/4)/(4\sqrt v+1)$ by the variance estimate and adjacent probability ratios, with $v\ge1/2$.
For $x\le1/2$ the Gaussian integral contributes $O(v^{-1/2})$ in addition to $e^{-vx}$.
For $x>1/2$ the factor $\sqrt v e^{-vx/2}$ stays bounded.
These bounds cover both ends of the index range.

Ordering the positive deficits gives $\lambda=d_1/d_2$ with $d_2<2$.
The numbers $Ad_1$, $A(d_2-d_1)$ and $A(1-|b_{i,q}|)$ are positive integers.
Thus $1-\lambda\ge1/(2A)$ and $T_i\ge H/A$ since $1-|b_{i,q}|\le1-b_{i,q}$.
C345 v958 (1) with degree $N$ and degree multiplier one gives $A/H=|t_q|\le 1+O(\sqrt\mu)$ because all earlier sums vanish and the reflected mean has modulus at most one.
At the central occupied index $m$, division by $r_m$ in the affine relation and $m(N-m)/N\ge\epsilon N/2$ give $1-\lambda\ll e^{-\epsilon\min_i T_i/4}$.
These inequalities imply all of (6).

Even degree gives $R(X)R(-X)=\prod_\gamma(X^2-\gamma^2)$ with multiplicities, so the polynomial in $X^2$ has degree $N$, measure $2\mu\le1$ and normalized moments $t_{2s}$ even if roots coalesce.
Reciprocity gives $-l[X^l]\log R=Nt_l$.
Below $2q$ only the linear term in $R-1$ contributes, and $Nt_{2q}=q r_q^2-2q r_{2q}$.
If every even position in $(q,2q]$ were empty, among $1\le s<q$ the only possible nonzero $t_{2s}$ would be $t_q$ for even $q$.
Its modulus is bounded, and for $q=1$ the earlier list is empty.
Using C345 v958 (1) again at $q$ gives $|t_{2q}|\ll1$, contradicting $A^2/H\gg H/\log^2(2H)$.
This locates an even $j$ without assuming $r_{2q}\ne0$.

### Uniform errors for small spread

For large $H$ we have $4q\le N$.
Choosing the $s$ perturbed pairs gives $\binom{N-2s}{l-s}/\binom Nl$ in (7).
The factor $y_l-y_l$ kills the added terms with $s>l$, so one polynomial serves all the indices, including $q=1$.
The $s=1$ term of $1-b_l$ is $TN y_l/(N-1)$.
After division, the $s=2$ term has slope $-N^2e_2/(T(N-2)(N-3))$, giving (8) since $2e_2=T^2-\sum_a t_a^2$.

The geometric mean of the largest $2s$ factors of $N!$ is at least $(N!)^{1/N}\ge N/e$ by integration of $\log t$.
Every remaining factor $y-y_a$ has modulus at most $2/H$ on the specified interval.
Using $e_s\le T^s/s!$, the differentiated tail after division is bounded by
$$
 \frac{T^2}{H}\sum_{s\ge3}\frac{(s-1)e^{2s}2^{s-2}}{s!}(T/H)^{s-3}.
$$
The series stays bounded for $T/H\le1$, and the undifferentiated tail is $O(T^2/H^2)$.
The main slope has magnitude $O(T)$, so dividing the difference quotient by $\mathcal D(y_q)=1+O(T/H)$ adds only $O(T^2/H)$ when $T/H\to0$.
This keeps the factor $y_j-y_q=(j-q)(N-j-q)/N^2$ on the entire error in the positive ratio.
In particular $(y_j-y_q)/\Delta\le1/H$ and $(y_j/y_q-1)/\Delta=(N-j-q)/(N-q)\to1$.
For the negative ratio $1+b_q=2+O(T/H)$ gives the second line of (9).
Both limits in (10) follow uniformly even for $j-q=1$.

### Separation for the other kernel

If $\theta$ is bounded below by a positive constant, pass to fixed sign and limits of $\Delta$ and $\theta$ in $[0,1]$ and $(0,\infty]$ respectively.
A further subsequence has $q,j$ fixed or $q\to\infty$.
For fixed $q$ the collision bound gives $w=(1-\theta_0/q)^q$ as the limit of $b_q$, including $w=0$.
For growing $q$ and finite $\theta_0$, $T=\theta H\to\infty$.
The repeated-index error in $s!e_s/T^s$ is at most $4\binom s2/T$ for fixed $s\ge2$.
The factorial quotient in (7) divided by $(l/N)^s$ tends to one uniformly for $q\le l\le2q$ since $1/l\le1/q$ and $l/N\le2/H$.
The majorant $(2e^2\sup\theta)^s/s!$ on this bounded subsequence allows uniform truncation of both series, giving (11) and $w=e^{-\theta_0}$.
For $\theta_0=\infty$, (4) gives $w=0$ and $b_j\to0$.
In all cases $0\le w<1$ and $b_j\to w^{1+\Delta_0}$.
Thus both limiting ratios are positive.
For $\Delta_0>0$ the larger is the average derivative of $t^{1+\Delta_0}$ over $[w,1]$, strictly below $1+\Delta_0$.

When $\Delta_0=0$ we have $q\to\infty$.
On a single pair $Q$ the expression $2Q-(1+X)Q'$ equals $t_a(1-X)$.
The coefficient of degree $l$ in the corresponding expression for the full product is $(N-l)\binom Nl(b_l-b_{l+1})$.
Dividing the two reduced binomials by $\binom{N-1}l$ gives exactly $(N-1-l)/(N-1)$ and $l/(N-1)$ in (12).
For finite positive $\theta_0$, deleting any one pair leaves $T-t_a\to\infty$ and $q(T-t_a)/(N-2)\to\theta_0$ uniformly because $0\le t_a\le4$.
Here $x\to0$, so the reduced linear coefficients stay positive.
Since $l/q\to1$ uniformly for $q\le l<j$, the bracket in (12) is $w+o(1)$ uniformly, the second coefficient being $o(1)$.
Thus $b_q-b_j=\Delta\theta(w+o(1))$ even for one summand.
The positive ratio has scaled difference tending to $\theta_0/(e^{\theta_0}-1)<1$, and the negative ratio tends to $(1-w)/(1+w)<1$.

For infinite $\theta_0$ and $x\ge1/2$, the two exponential bounds are $o(1/q)$, hence $o(\Delta)$.
For $x<1/2$ the oriented first coefficient exceeds $N/2$ and the root sums have modulus at most $N$.
In the C999 v1 induction, the earlier coefficient ratios cost at most $(4\alpha)^{i-1}$ through $\lfloor\alpha N\rfloor$.
Choosing $\sum_{i\ge2}(4\alpha)^{i-1}\le1/4$ leaves at least $N/4$ times the preceding coefficient in the recurrence, proving positivity through $q=o(N)$.
All reduced lists have positive linear coefficient and $(T-t_a)/(N-2)\ge x/2$ eventually since $T\to\infty$.
With $l-1\ge q/2$ and $l=o(N)$, (4) on each reduced list gives $|b_q-b_j|\ll\Delta\theta e^{-c\theta}=o(\Delta)$ after summation.
Consequently $(D_+-1)/\Delta\to0$ and $D_-\le D_+$ on this last subsequence.
This one-sided estimate suffices to exclude a scaled limit of one for $D_-$.
The two ranges of $x$ exhaust every subsequence.

### Comparison and conclusion

Dividing the two affine deficit identities at $j$ and $q$ is legitimate by (3) and occupancy.
Evenness removes the orientation from the numerator, leaving exactly the two signs $\sigma_i^q$ in the denominators.
By (6) the smaller $T_i/H$ tends to zero.
If the larger failed to do so, a subsequence with fixed ordering and signs and larger spread bounded below after division by $H$ would contradict separation and (10).
With both spreads small on this scale the signs must agree, since $D_-$ tends to zero and $D_+$ stays bounded away from zero.

Put $T_*=\max_i T_i$.
The common positive ratio allows cancellation of $y_j/y_q$ and division by $y_j-y_q>0$ with the uniform errors above.
The two values of $\sum_a t_a^2/T$ lie in $[0,4]$, giving $|T_1-T_2|\le4+O(T_*^2/H)$.
For two negative signs cancellation of the common prefactor in (9) gives $|T_1-T_2|\ll T_*^2/H$.
In either case $T_*^2/H=o(T_*)$ can first be absorbed using (6), yielding $T_*\ll\log(2H)$ and then $T_*^2/H=o(1)$.
With negative signs $d_i=1+b_{i,q}$, so (13) would give $d_2-d_1=o(1/H)$ against $1/A\gg1/H$.
Thus $\beta_q(K_i)=b_{i,q}\to1$, and odd $q$ forces both linear coefficients positive since $T_i=o(N)$.

Now $(d_2-d_1)/d_2\gg1/T_*$ by (5), (13) and $A\ll H$.
The central estimate bounds the same quantity by $O(e^{-c(T_*-5)})$, forcing an absolute upper bound on $T_*$.
Hence $T_i\asymp1$, $d_i\asymp1/H$, $A\asymp H$ and both $\lambda$ and $1-\lambda$ are bounded below as claimed.
With only odd interior support, $(R(X)+R(-X))/2=1+X^N$ is exactly the output of $(1+X^2)^n$, confirming the stated exception.
The argument leaves open whether a root of $P$ survives common division, how many positions are occupied and how the joint height behaves for sparse support.

### Input evidence and limits

I found the source evidence adequate for these uses.
I accept the one-variable formula and integrability recorded for Den09, arXiv:0905.0604v1, Section 1, pages 1 and 2, with probability arclength, natural logarithms, leading coefficient and multiplicities including unit-circle zeros.
The questioned normalized height sentence has no role here.
I used C917 v193 only for the composition convention.
I checked the cited decisions and the corresponding findings on C933 v192, C147 v304, C345 v337 and C345 v958 at their stated scopes.
The repeated-index estimate and the positivity induction in C999 v1 apply directly with the parameters above.
C999 v2 (17) and R2851 supply context for (4), whose proof I checked here in full.

The C345 v958 text before its current assessment, ending with one LF, has SHA-256 `30A0DE167BDE2F8C33B86977E26B727A43318A0FD239406F08F0D5D251AC307E`, different from the working digest recorded in R2165.
I checked the present proof of (1) directly.
For $W=U/(1+U)$ the positive real part of $1+2U$ gives $|W|\le1$.
The mean-zero real part of $U-W$ is bounded below by $-6|W|^2$, so its Fourier coefficient gives $r^q|v_q-w'_q|\le24(\xi^2+r^{2q})$ using the squared coefficient sum of $W$ at most one.
Taking $r^q=\xi$ gives (5) for $0<\xi<1$, with the zero case by passage to the limit after division and the unit case by bounded coefficients.
The exterior product $F$ has constant boundary modulus $e^\mu$ and constant term one, including repeated occurrences.
Logarithmic differentiation gives the sign in (6), and the last two terms there cost at most $3\sqrt{e^{2\mu}-1}$ through $q\le N$.
The first multiplier has norm at most $2e$ and constant term one, so both $\xi$ and $|w'_q-t_q|$ are bounded by this error plus $2e$ times the Euclidean norm of the earlier moments.
This establishes exactly the form of (1) used twice above with absolute constants.
I make no claim of byte identity with R2165's input.
I used the other reviewed results at their indicated interfaces without recursively auditing all upstream proofs or reopening original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v4 context](../../claims/Yin_C_G0999_v4.md#origin) | I distinguished the fixed-index comparison and the origin of the coefficient estimate from the hypotheses used here. |
| [Finding](#finding) | [C999 v4 statement](../../claims/Yin_C_G0999_v4.md#statement) | I checked the sequence, arithmetic hypotheses, total measure, uniform constants and every conclusion of (2). |
| [Finding](#finding) | [Effective degree and central index](../../claims/Yin_C_G0999_v4.md#input) | I checked the two height bounds, strict multipliers, coefficient exclusion and signed end blocks. |
| [Finding](#finding) | [Integer spacing](../../claims/Yin_C_G0999_v4.md#first) | I checked orientation, both estimates in (4), the affine parameter, spacing and all bounds in (6). |
| [Finding](#finding) | [Squared roots](../../claims/Yin_C_G0999_v4.md#square) | I checked the degree, measure, multiplicities, parity of the earlier moments and the even index contradiction. |
| [Finding](#finding) | [Small spread](../../claims/Yin_C_G0999_v4.md#small) | I checked the factorial identity, derivative remainder and both ratios in (7) through (10) down to one index of separation. |
| [Finding](#finding) | [Larger spread](../../claims/Yin_C_G0999_v4.md#large) | I checked all subsequences, the fixed and growing indices, uniform summability and the strict limiting inequality. |
| [Finding](#finding) | [Consecutive coefficients](../../claims/Yin_C_G0999_v4.md#adjacent) | I checked (12), deletion of any pair, both orientations and the limits at vanishing relative separation. |
| [Finding](#finding) | [Common ratio](../../claims/Yin_C_G0999_v4.md#conclusion) | I checked the sign comparison, absorption of the two error bounds, spacing, final absolute estimates and the odd support example. |
| [Finding](#finding) | [C917 v193 composition](../../claims/Yin_C_G0917_v193.md#operators) | I checked the normalized coefficients in (2), even degree and the kernel convention. |
| [Finding](#finding) | [C933 v192 notation](../../claims/Yin_C_G0933_v192.md#statement) | I checked the boundary logarithm and the normalization of the auxiliary heights. |
| [Finding](#finding) | [C933 v192 coprime pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked the degree sum, normalized costs, empty list and resultant for the pair consisting of the input and one. |
| [Finding](#finding) | [C933 v192 recovery](../../claims/Yin_C_G0933_v192.md#taylor) | I used (9) and the upper bound in (12) with zero energy, bounded distinct depths and recovery parameter one. |
| [Finding](#finding) | [C147 v304 poles](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the identity rows of the reciprocal of the input and the complete simple nontorsion class. |
| [Finding](#finding) | [C345 v337 end intervals](../../claims/Yin_C_G0345_v337.md#statement) | I checked (2) for the whole product with a margin equal to half the logarithm of the plastic number. |
| [Finding](#finding) | [C345 v337 rigidity](../../claims/Yin_C_G0345_v337.md#rigidity) | I checked the actual shift of the low block and uniformity for products and repetitions. |
| [Finding](#finding) | [C345 v958 comparison](../../claims/Yin_C_G0345_v958.md#statement) | I used (1) for the two root lists of degree $N$ with measures at most one. |
| [Finding](#finding) | [C345 v958 bounded transform](../../claims/Yin_C_G0345_v958.md#bounded) | I checked the Fourier estimate and both endpoint cases in (5). |
| [Finding](#finding) | [C345 v958 truncation](../../claims/Yin_C_G0345_v958.md#comparison) | I checked the product, derivative sign, constant coefficient and uniform error for (1). |
| [Finding](#finding) | [C999 v1 repeated indices](../../claims/Yin_C_G0999_v1.md#index) | I checked the repeated-tuple bound inside the proof of (13) for each fixed expansion order. |
| [Finding](#finding) | [C999 v1 positivity](../../claims/Yin_C_G0999_v1.md#occupancy) | I checked the initial induction for the oriented kernel with first coefficient at least half the degree. |
| [Finding](#finding) | [C999 v2 coefficient estimates](../../claims/Yin_C_G0999_v2.md#indices) | I compared (17) with the two estimates derived in (4) for context. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the inspected one-variable Jensen formula and the integrable logarithms at circle zeros. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | I checked the scope of the operator definitions in the C917 v193 finding. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the empty entry, Taylor cutoff, distinct depths and absolute recovery constants covered by this finding. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked the order classes and the exponent in the bounded denominator measure estimate. |
| [Finding](#finding) | [R562 v337](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) | I checked the fixed margin and whole-polynomial scope of the rigidity finding. |
| [Finding](#finding) | [R2165](Yin_R_G2165_v1.md#finding) | I compared the moment estimate and the recorded revision with the present proof checked directly above. |
| [Finding](#finding) | [R2850](Yin_R_G2850_v1.md#finding) | I checked the scope of the two local calculations reused from C999 v1. |
| [Finding](#finding) | [R2851](Yin_R_G2851_v1.md#finding) | I checked the coverage of the sampling and binomial estimates in C999 v2 as context. |
