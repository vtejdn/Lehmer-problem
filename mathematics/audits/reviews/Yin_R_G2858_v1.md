---
author: Yin
---

# Independent review of the two kernel parameters over arbitrary number fields

## Finding

At 2026-12-30T10:39 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0999_v7.md#statement) or any argument of C999 v7.
I reviewed the entire 18,367-byte working file `mathematics/claims/Yin_C_G0999_v7.md` at SHA-256 `D31E1E675981B3CB5F0B49C8085C8B6F60AC6C95983919319ACE3D24F32E8399`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I received the fixed input, the requested checks and the main agent's startup facts without development dialogue, author defenses or a prior verdict on this candidate.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then compared the fixed input decisions, relevant prior findings and bindings, and the cited source evidence.

The estimates in (1) hold along the stated sequences for sufficiently small positive $\mu$, uniformly in the field, its degree and the choices of kernels at each embedding.
The positivity and local ordering assertions already hold before passage to a limit.
The hypotheses include an occupied even strict interior index and allow all multiplicities in $R$.
The conclusion supplies necessary conditions and leaves survival of a nontorsion root and the general Lehmer problem open.
This intermediate review makes no Task determination.

### Sampling from real kernels

In the factorization into $1+\zeta X$, nonreal parameters pair by conjugation.
The product of all parameters is one, so the multiplicity of $-1$ is even, and even degree gives the same parity for $1$.
After orientation each pair contributes $t_a=2(1-\Re\zeta)$ to $T$, including the two real endpoint cases.
Either orientation works at zero linear coefficient.
For a uniform subset the singleton choices in the pairs are conditionally independent and equiprobable given the pair counts.
A double selection contributes one.
A singleton has conditional mean $1-t_a/2$, also the expected sign when an independent mark of probability $t_a/4$ assigns a minus sign to each slot of that pair.
Telescoping the product of these means costs at most the sum of their deficits.
The singleton probability $2l(N-l)/(N(N-1))$ gives $1-b_l\le l(N-l)T/(N(N-1))\le pT$.

I checked the second bound of (2) directly in C999 v4 (4).
For $V=Np(1-p)$ the absolute multiplier $|b_l|$ is bounded by the mean of $\exp(-V(1-(1-T/N)\cos t))$ divided by the binomial mass at its mode $l$.
That mass is $\gg V^{-1/2}$ by the variance bound and $V\ge1/2$.
For $T/N\le1/2$ the angular quadratic term cancels the factor $\sqrt V$ after integration.
For $T/N>1/2$ the factor is absorbed by half the exponential decay.
In either case $VT/(2N)\ge pT/4$.

Given $m$ marked pairs, the distinct positions of their $2m$ slots have the law of independent uniform draws conditioned on no collision.
The absolute error in sign expectation is at most $2\binom{2m}{2}/N$, also valid for $m=0$.
Averaging $(1-2p)^{2m}$ gives the product in (3), and $\mathbb E m^2\le T/4+T^2/16$ gives the asserted error.
Every product factor lies in $[0,1]$ since $t_a\le4$ and $p\le1/2$.

For $T=0$ the lower bound in (3) is immediate.
For $pT\to0$ the first correction is $Np(1-p)T/(N-1)$ and the absolute tail is at most $\sum_{s\ge2}(e^2pT)^s/s!$.
Indeed $2s\le N$ in the coefficient sum and the geometric mean of the largest $2s$ factors of $N!$ is at least $N/e$.
This gives positive $b_l$ and a deficit comparable to $pT$.
For $pT\to\infty$ use (2).
For $pT\to u\in(0,\infty)$ and bounded $T$ the product approximation has vanishing error and product at most $e^{-pT/2}$.
If $T\to\infty$, then $p\to0$.
For fixed $l$ the replacement error is $O_l(1/N)$ and $0\le(1-T/N)^l\le e^{-pT}$.
For $l\to\infty$ the repeated tuples in $T^s$ cost at most $4\binom{s}{2}T^{s-1}$ for fixed $s\ge2$.
The coefficient series thus tends termwise to that of $e^{-u}$, dominated by $(e^2(u+1))^s/s!$ eventually.
These further subsequences exhaust any sequence with $N\to\infty$ on which the claimed positive lower constant could fail.

### Degree, affine dependence and occupation

Reciprocity gives $1\le q\le N/2$.
For C933 v192 take $(X,Y)=(R,1)$, degree bound $N$, auxiliary polynomials one and Taylor cutoff $q$.
Coprimality holds, the log resultant is zero, $W=\mu$ and the Taylor polynomial and energy vanish even for $q=1$.
The sum of distinct interior depths is at most $\mu$ by $R(0)=1$ and the root formula with multiplicities.
Equation (9) bounds the normalized sum $a_X+a_Y$ by $O(1+H)$.
The middle quantity in (12) with $J=1$ then bounds the integral of the absolute boundary logarithm by the same order.
For $1/R$ the identity rows in C147 v304 have joint height $h=\int\log^+|R|$ at most this integral.
Monicity and $\mu>0$ supply an exterior root of some multiplicity $b$.
The entire nontorsion pole class of order $b$ is Galois invariant, and its squarefree monic polynomial divides $R$ over the integers and contains that root.
Thus $0<m(D_b)\le\mu$ and (2) there gives $\mu\gg e^{-24h}$ for $\mu\le1$.
This forces $H\to\infty$ and hence $N\to\infty$ with no factorization restriction.

Every embedding preserves distinctness and the nonzero minors determining rank two.
The three real polynomials have constant term one, so their unique affine coordinates are real.
Equality in the modulus of any strict interior multiplier forces all subset products equal, and exchanging a single slot forces all parameters equal.
Reality leaves $(1\pm X)^N$.
The choice $(1+X)^N$ repeats $R$.
For the negative choice the occupied even interior coordinate is constant along the affine line, forcing the other kernel into the same two choices.
This excludes equality for both kernels, proves $0<T_i\le N$ and makes each occupied strict interior coordinate nonconstant on the line.
The three values there are therefore distinct, so $a_1,a_2,Z$ are nonzero.

For each fixed nonzero $w\in\mathcal O_k$ the product over all embeddings is its nonzero integral norm, so
$$
 \mathbb E_v\log|v(w)|=[k:\mathbb Q]^{-1}\log|N_{k/\mathbb Q}(w)|\ge0.
$$
This counts both complex embeddings in every pair even when the images of the coefficients agree.
If $|r_l|=1$ at an interior position, each fixed output coefficient there has every conjugate of modulus below one and must vanish by this norm calculation.
This contradicts distinctness at that coordinate.
For the last occupied $a\le N/2$ we have $a>0$ and the support lies in the two end intervals of width $a$.
If $a/N$ were sufficiently small, C345 v337 (2) with half the logarithm of the plastic number as margin would give $R=U(1\pm X^{N-a})$ eventually.
Its leading coefficient would give $|r_a|=1$.
Thus a common $m\in[\epsilon N,N/2]$ exists for an absolute $\epsilon>0$.

At each embedding the deficits at $q$ are positive and distinct, and $|v(a_i)|=A d_i$ for each original label.
Dividing the two displacements from $R$ gives $\lambda_v=d_{\min}/d_{\max}\in(0,1)$ and fixes their ratio at every occupied interior position.
The labels of $S,T$ can have either order, including ties.
At $m$ the affine identity gives $1-\lambda_v\le|\beta_m(K_-)|+\lambda_v|\beta_m(K_+)|\ll e^{-c_0 S}$.
This proves (4) with $z_v=A d_{\max}(1-\lambda_v)$.

### First difference and the nearby even index

For $S\ge L\log(2H)$, (4) and $d_{\max}<2$ give (5) with fixed large $L$.
Below this threshold, if $\sigma_s^q=1$, then $d_s\le S/H$ and $d_{s,m}\gg\min(1,S)$ by (3).
Thus $d_t=d_s d_{t,m}/d_{s,m}\ll(1+S)/H$ even as $S$ tends to zero.
If $\sigma_s^q=-1$, then $q$ is odd and $2-S/H\le d_s<2$.
Reflection preserves occupation and parity, so choose an occupied even interior $l\le N/2$ and put $p=l/N$.
Equations (2) and (3) give $d_{i,l}\asymp\min(1,pT_i)$ for both labels.
As $T\ge S$, their ratio gives $d_t\gg1$.
For $T\le C_1\log^2(2H)$ this excludes the positive sign at $q$ for $t$ and bounds both deficits within $T/H$ of two.

In the other range $d_t\le2$ gives $\min(1,pT)\ll\min(1,pS)$.
The alternative $pT\le1$ would bound $T/S$, which exceeds $(C_1/L)\log(2H)$.
Consequently $pS\gg1$ and $pT\gg(C_1/L)\log(2H)$.
Choosing $C_1$ sufficiently large after $L$ gives $d_{t,l}\ge1-O(H^{-2})$.
The nonnegative product in (3) gives $d_{s,l}\le1+O((S+S^2)/N)$.
Together with $N\ge H$ this proves $d_t\ge2-O(\log^2(2H)/H)$ and finishes (5).
Applying the norm to $Z$ gives $A\gg H/\log^2(2H)$.

I checked C345 v958 (1) at $B=1$ for both degree $N$ lists.
In its proof $|W|\le1$ and $\Re(U-W)\ge-6|W|^2$ with zero mean on inner circles give $r^q|v_q-w'_q|\le24(\xi^2+r^{2q})$.
Taking $r^q=\xi$ for $0<\xi<1$, using a limit at zero and bounded coefficients at one gives (5) there.
The exterior product has constant boundary modulus $e^{m(P)}$ with all occurrences counted.
The two error terms of (6) there cost at most $3\sqrt{e^{2m(P)}-1}$ in the truncated coefficient norm through $q$.
The remaining multiplier has constant one and supremum at most $2e$, so earlier moments suffice to control the difference at $q$.

For $R$, reciprocity and the logarithmic derivative give zero earlier moments and normalized moment $-q r_q/N$ at $q$.
The reflected moment has modulus at most one, so $A\ll H$.
The squared list has measure $2\mu\le1$, including repetitions.
If no even $j\in(q,2q]$ were occupied, its earlier moments would vanish except possibly at $q/2$ with modulus $A/H$.
At $2q$ the logarithm of $R$ has coefficient $-r_q^2/2$ since $r_{2q}=0$.
The squared list would therefore have normalized moment $A^2/H\gg H/\log^4(2H)$ at $q$, contradicting the same bounded estimate.
This proves eventual occupation with $2q\le N/2$.

### Comparison at all relative separations

At that even $j$, define $D_\eta=(1-b_j)/(1-\eta b_q)$ for each kernel as in C999 v4 (9).
The two values with $\eta=\sigma_i^q$ coincide by the affine identity.
Write $\theta=T_i/H$ and $\Delta=(j-q)/q$.
For $\theta\to0$, write $y_l=l(N-l)/N^2$ and use the polynomial in $y$ for $b_l$ from (7) there.
Dividing its deficit from one by $T_i y N/(N-1)$ leaves a polynomial of size $1+O(T_i/H)$ on $[0,y_{2q}]$ with derivative main term
$$
 -\frac{N^2}{2(N-2)(N-3)}\left(T_i-\frac{\sum_a t_a^2}{T_i}\right).
$$
The differentiated terms of order $s\ge3$ are bounded by $(s-1)e^{2s}T_i^{s-1}(2/H)^{s-2}/s!$ and sum to $O(T_i^2/H)$.
The divided difference thus retains $y_j-y_q>0$ on the whole error, even for $j=q+1$.
Since $(y_j/y_q-1)/\Delta=(N-j-q)/(N-q)$, we have $(D_+-1)/\Delta\to1$ because $(y_j-y_q)T_i\ll\Delta T_i/H$.
Also $D_-\to0$ since $1+b_q\to2$.

For a subsequence with $\theta\to\theta_0\in(0,\infty]$ and $\Delta\to\delta$, the limits of $b_q,b_j$ are $w,w^{1+\delta}$ for $0\le w<1$.
For fixed $q$ this follows by replacement with $j$ fixed on a further subsequence.
For growing $q$ use the dominated series for finite $\theta_0$ and (2) for infinite $\theta_0$.
For $\delta>0$ both limiting ratios are positive and at most $(1-w^{1+\delta})/(1-w)<1+\delta$ by strict convexity.
For $\delta=0$, $q\to\infty$ and a finer estimate is needed.

In C999 v4 (12) deletion of a pair follows from $2Q-(1+X)Q'=t_a(1-X)$ with $Q=(1+X)^2-t_a X$ and divisor $N\binom{N-1}{l}$.
For finite positive $\theta_0$ the reduced parameters $q(T_i-t_a)/(N-2)$ converge uniformly to $\theta_0$ and $l/q\to1$ uniformly for $q\le l<j$.
The reduced coefficients at $l$ tend uniformly to $e^{-\theta_0}$ and the terms at $l-1$ have vanishing weights.
Summing over the $j-q$ positions gives $(D_+-1)/\Delta\to\theta_0/(e^{\theta_0}-1)<1$.
Here $D_-\to(1-w)/(1+w)<1$ with $w>0$.
For infinite $\theta_0$ and $T_i/N\ge1/2$ the exponential bound is $o(\Delta)$ since $\Delta\ge1/q$.
For $T_i/N<1/2$ the Newton induction gives $b_q\ge0$, and each reduced list has positive linear coefficient and relative spread at least $T_i/(2N)$ eventually.
The two reduced indices are at least $q/2$ eventually, so summing the differences costs $O(\Delta\theta e^{-c\theta})=o(\Delta)$.
Thus $(D_+-1)/\Delta\to0$ and $D_-\le D_+$ in this last case.
These limits exclude both small-spread alternatives independently of any integer spacing.

It follows that $S/H\to0$ implies $T/H\to0$ and eventual agreement of the signs at $q$.
For the positive sign cancel $y_j-y_q$ in the common ratio after removing $y_j/y_q$.
Each $\sum_a t_a^2/T_i$ lies in $[0,4]$, giving the additive four in (8).
For the negative sign the shared factor $Ny_j/(2(N-1))$ cancels directly.
The remainders are uniform for arbitrarily small positive $T_i$.
Since $T^2/H=o(T)$, (7) follows in this regime.

### Large spread and exponential decay

Failure of an absolute bound in (7) for sufficiently small measures would give a sequence of inputs and single embeddings with $\mu\to0^+$ and $T/(1+S)\to\infty$.
The preceding argument excludes a subsequence with $S/H\to0$, hence $S/H\ge c_1>0$ eventually.
Then $S\to\infty$, $S/N\to0$ by $T\le N$, and $q=o(N)$.
The oriented smaller kernel has $k_1=N-S\ge N/2$ and root power sums of modulus at most $N$.
In the Newton recurrence of C999 v1 the previous bounds give $k_{l-i}/k_{l-1}\le(4q/N)^{i-1}$ for $2\le i\le l\le q$.
The tail therefore costs at most $Nk_{l-1}/4$ eventually, proving $k_l\ge Nk_{l-1}/(4l)>0$ inductively.

The coefficient of degree $r$ in $(1-X)/Q$ has modulus at most $(r+1)+r$ by the two geometric series.
For $l<q$ the identity for $NK-(1+X)K'$ thus bounds $|(N-l)k_l-(l+1)k_{l+1}|$ by $Sk_l\sum_{r\ge0}(2r+1)(4q/N)^r\le2Sk_l$ eventually.
Dividing by $(N-l)k_l$ gives $b_{s,l+1}/b_{s,l}\ge1-4S/N$ starting at $l=0$.
Taking logarithms yields (9) since $\log(1-4S/N)\ge-8S/N$ eventually.
Now $T/(4H)-8S/H=(S/H)(T/(4S)-8)\to\infty$, so $|b_{t,q}|=o(e^{-8S/H})$.
For either orientation $|d_s-d_t|\ge b_{s,q}-|b_{t,q}|$.
By (4) the same difference is $O(e^{-c_0 S})=o(e^{-8S/H})$.
This contradiction proves uniformity even at embeddings of vanishing relative frequency.

Write $T\le C_*(1+S)$.
For $S\ge L\log(2H)$ choose $L\ge2/c_0$ so half the decay in (4) supplies the factor $1/H$ and the rest gives exponential decay in $T$.
Below this threshold $T=O(\log(2H))$ and the small-spread comparison applies uniformly by the same subsequence test.
For the positive sign, $d_{\max}\le T/H$ and $T e^{-c_0 S}\ll e^{-cT}$ for some absolute $c>0$.
For the negative sign, C999 v4 (13) has common prefactor $Ny_q/(N-1)\asymp1/H$.
Together with $T-S=O(T^2/H)$ this gives $z_v\ll AT^2/H^2$.
Taking the geometric mean with (4) gives $z_v\ll(A/H)T e^{-c_0 S/2}$, proving (10) after decreasing $c$.
All thresholds can be fixed independently of the field.

### Norms and logarithmic means

From (10) we have $0\le\mathbb E_v\log z_v\le\log(CA/H)-c\mathbb E_v T$.
This proves $A\gg H$ and, with $A\ll H$, bounds $\mathbb E_v T$ and every $\log^+z_v$.
Hence $\mathbb E_v\log^-z_v\le\mathbb E_v\log^+z_v\ll1$.

For each original label $i$, the range $S\ge L\log(2H)$ gives $\log^+|v(a_i)|\le\log(2A)\ll1+S$ and $T_i\ge1$.
For $S<L\log(2H)$ and positive sign, $|v(a_i)|\ll T_i$, giving $\log^+|v(a_i)|\ll1+T$.
For $S<L\log(2H)$ and negative sign, $z_v\ll T^2/H\ll\log^2(2H)/H$, hence $z_v\le H^{-1/2}$ eventually.
Thus $\log(2A)\ll1+\log^-z_v$.
Also $S\ge T/2$ eventually by (8), so $z_v\ll T_i^2/H$ bounds $\log^-T_i$ by a constant plus $\tfrac12\log^-z_v$.

These cases bound $\mathbb E_v\log^+|v(a_i)|$.
The norm of the fixed algebraic integer $a_i$ now bounds $\mathbb E_v\log^-|v(a_i)|$ by that same positive-part mean.
The remaining positive-sign range satisfies $\log^- T_i\le O(1)+\log^-|v(a_i)|$.
Writing $M_v=\max_i|v(a_i)|$ and $m_v=\min_i|v(a_i)|$ gives
$$
 \log\frac1{\lambda_v(1-\lambda_v)}=2\log M_v-\log m_v-\log z_v.
$$
The right side is bounded above by twice the sum of the absolute values of the two coefficient logarithms plus $\log^-z_v$.
This proves the remaining estimate without taking a norm of a locally reordered quantity or assuming algebraic kernels.
The proof gives no uniform pointwise lower bound for each parameter at every embedding.

### Source evidence and review limits

I found adequate evidence for the source uses in this argument.
I accept Den09 U001 for the one-variable formula and integrability at circle zeros in arXiv:0905.0604v1, Section 1, pages 1–2, with natural logarithms, probability arclength, leading coefficient and multiplicities.
The questioned height normalization there is unused.
C917 v193 supplies the coefficient convention and C904 v279 supplies the embedding convention.
The ordinary integral norm identity suffices throughout.

For C999 v1 and v4, C933 v192 and C147 v304, the bodies before assessment history with one final line feed reproduce the recorded working hashes in R2850, R2853, R2323 and R2547 respectively.
For C345 v958 I reproduced the R2165 hash by omitting only the sentence retaining the minimal polynomial assumption in the later applications.
I checked the current proof of (1) directly.
I used the cited results at the indicated interfaces without recursively auditing all earlier project proofs or reopening the original publications.
I used no newer kernel result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v7 scope](../../claims/Yin_C_G0999_v7.md#origin) | I checked the change from integer spacing to the use of fixed algebraic integers. |
| [Finding](#finding) | [C999 v7 statement](../../claims/Yin_C_G0999_v7.md#statement) | I checked the quantifiers, local ordering, unrestricted field degrees and every assertion in (1). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0999_v7.md#kernel) | I checked the real pair representation, marking, collision error and uniform deficit in (2) and (3). |
| [Finding](#finding) | [Input and outputs](../../claims/Yin_C_G0999_v7.md#inputs) | I checked pole orders, strict interior occupation, distinctness, the coefficient norms and (4). |
| [Finding](#finding) | [Preliminary bound](../../claims/Yin_C_G0999_v7.md#before) | I checked both orientations, the two ranges of the larger parameter, the norm of the difference and the squared list. |
| [Finding](#finding) | [Parameter comparison](../../claims/Yin_C_G0999_v7.md#comparison) | I checked adjacent indices, (7) through (9), the induction and the contradiction at large spread. |
| [Finding](#finding) | [Decay](../../claims/Yin_C_G0999_v7.md#decay) | I checked (10) through (12), including the geometric mean and the choice of absolute constants. |
| [Finding](#finding) | [Logarithmic means](../../claims/Yin_C_G0999_v7.md#norms) | I checked both fixed coefficient norms and the mean cost of the local reordering. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the inspected one-variable formula, total logarithm and integrability with circle zeros. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#operators) | I matched the coefficient rule in (2), even degree and real reciprocal kernel convention. |
| [Finding](#finding) | [C999 v4 scope](../../claims/Yin_C_G0999_v4.md#statement) | I distinguished the integer hypotheses in the comparison result from the hypotheses on individual kernels. |
| [Finding](#finding) | [C999 v4 input](../../claims/Yin_C_G0999_v4.md#input) | I checked the comparison with one, the equality test and the end interval argument. |
| [Finding](#finding) | [C999 v4 coefficients](../../claims/Yin_C_G0999_v4.md#first) | I checked both bounds in (4), the moment substitution and the upper bound from the late index. |
| [Finding](#finding) | [C999 v4 squared roots](../../claims/Yin_C_G0999_v4.md#square) | I checked the even moments through twice the first index with the weaker preliminary bound for the coefficient. |
| [Finding](#finding) | [C999 v4 small spread](../../claims/Yin_C_G0999_v4.md#small) | I checked (7) through (10) including uniform differentiated errors and cancellation at nearby indices. |
| [Finding](#finding) | [C999 v4 separation](../../claims/Yin_C_G0999_v4.md#large) | I checked (11), its use with a variable first index and both signs at positive limiting relative separation. |
| [Finding](#finding) | [C999 v4 consecutive positions](../../claims/Yin_C_G0999_v4.md#adjacent) | I checked (12), deletion of any pair and both limiting regimes at vanishing relative separation. |
| [Finding](#finding) | [C999 v4 first multiplier](../../claims/Yin_C_G0999_v4.md#conclusion) | I checked the common ratio calculation and (13) for the oriented multipliers. |
| [Finding](#finding) | [C999 v1 repeated tuples](../../claims/Yin_C_G0999_v1.md#index) | I checked the error for each fixed order of the coefficient series. |
| [Finding](#finding) | [C999 v1 induction](../../claims/Yin_C_G0999_v1.md#occupancy) | I checked positivity and growth through a fixed fraction of the degree for oriented unit roots. |
| [Finding](#finding) | [C933 v192 notation](../../claims/Yin_C_G0933_v192.md#statement) | I checked the boundary logarithm, the auxiliary height of one and the interior depth identity. |
| [Finding](#finding) | [C933 v192 pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked the constant entry, degree sum, resultant and normalized displacement costs. |
| [Finding](#finding) | [C933 v192 recovery](../../claims/Yin_C_G0933_v192.md#taylor) | I checked (9) and (12) with zero energy, bounded distinct depths and recovery parameter one. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the identity rows and the entire order class of an exterior root of arbitrary multiplicity. |
| [Finding](#finding) | [C345 v337 threshold](../../claims/Yin_C_G0345_v337.md#statement) | I checked the margin and whole-polynomial hypotheses of (2). |
| [Finding](#finding) | [C345 v337 blocks](../../claims/Yin_C_G0345_v337.md#rigidity) | I checked the actual shift of the low block, its leading coefficient and the uniform fixed margin. |
| [Finding](#finding) | [C345 v958 moments](../../claims/Yin_C_G0345_v958.md#statement) | I checked (1) for the original and squared lists, allowing all repetitions. |
| [Finding](#finding) | [C345 v958 bounded transform](../../claims/Yin_C_G0345_v958.md#bounded) | I checked the Fourier bound and the endpoint choices in (5). |
| [Finding](#finding) | [C345 v958 reflection](../../claims/Yin_C_G0345_v958.md#comparison) | I checked the logarithmic derivative, truncation and the constant term of the multiplier in (6). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the product formula convention and counting of all embeddings for the ordinary field norm. |
| [Finding](#finding) | [R2853](Yin_R_G2853_v1.md#finding) | I compared the scopes of the real kernel estimates and the arithmetic conclusions for integral outputs. |
| [Finding](#finding) | [R2850](Yin_R_G2850_v1.md#finding) | I checked coverage of the repeated tuple estimate and Newton induction. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | I checked the binding for the unsigned composition convention. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the treatment of constants, distinct depths and the recovery estimate. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked coverage of individual pole orders and the exponent for bounded denominator measure. |
| [Finding](#finding) | [R562 v337](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) | I checked the scope of the rigidity finding for two end intervals and repeated factors. |
| [Finding](#finding) | [R2165](Yin_R_G2165_v1.md#finding) | I compared the reviewed revision and the domain of the reflected moment estimate. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked the convention for the archimedean sum under field extension. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I checked the multiplicity of conjugate embeddings in the normalization. |
