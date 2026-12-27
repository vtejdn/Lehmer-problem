---
author: Yin
---

# Independent review of integer prediction and the two real continuations in C933 v174

## Finding

At 2026-12-27T10:55 UTC I found the [statement of C933 v174](../../claims/Yin_C_G0933_v174.md#statement) supported, including the exact test, both disjoint portions, the uniform geometric comparison, the initialization and the quadratic example.
I found one qualification to the description of the remaining question in the [last paragraph](../../claims/Yin_C_G0933_v174.md#limits), at line 581.
Under (5) the cited line theorem already excludes a sequence of successful returns with cost $O(B)$.
An upper construction deduced from hypothetical shrinking records would therefore give a contradiction for the records to which it applied.
The proof gives no such construction.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the assigned revision, the original question, the requested checks and the main agent's startup facts.
I reviewed all 583 lines and 31,656 bytes of `mathematics/claims/Yin_C_G0933_v174.md` at SHA-256 `D3A396A512882DE778B9E438D57CA5FE6BC4F13BA80383B4D8C305BD83113AF6`.
I formed my initial findings from this text and the relevant mathematical passages of its cited Claims with assessment histories and selectors withheld.
I then compared the applicable decisions, source evidence and earlier findings with the inputs used here.
I used no development dialogue, author defense or prior verdict on this candidate.
This is an intermediate proof review and gives no Task verdict.

### Prefix projections and rounding

For $t\ge d$ the admissible multiples form $P$ plus the span of $X^iP$ for $1\le i\le t-d$.
Projection gives the unique minimizer, real also in the complex formulation by conjugation.
The direction space is zero at $t=d$, and inclusion of the affine spaces makes $c(t)$ nonincreasing.
At a later endpoint $j$ the earlier unnormalized row ending at $i$ reads as $X^{j-i}H_{L+i}$, of degree at most $L+j$ and with zero constant coefficient.
This puts it in the later direction space, so the normalized rows are orthonormal.

Reciprocity gives $(P*a)_j=(P(S)a)_{j-d}$, hence every multiple row annihilates each real solution.
The two unit end coefficients allow arbitrary data on $d$ consecutive positions and unique bilateral propagation.
The $L+n-d$ rows starting with endpoint $d-L$ therefore span the full orthogonal complement.
All rows ending before zero vanish on the word, giving the first identity in (3) also for $n=0$.
Extending the preceding projection residual by a zero preserves its expansion in the earlier rows.
The new row kills both this extension and the extended fit, so its zero on the combined list determines the next fitted value as $p_j$.
The coefficient of the new entry before normalization is one.
The choice $\lfloor p_j+1/2\rfloor$ is nearest even at a tie, which gives $|e_j|\le 2|w_j-p_j|$ by the triangle inequality.
Using $c(L+j)\le c(L)$ proves the second part of (3) and the triangular rule determines a unique word from the departures.

### The jump, the minimum and the forcing

The internal equations on the last $L$ entries propagate the first $d$ entries of that block through all the rest.
The extension is integral in both directions and is nonzero exactly when the block is nonzero as a list.
At fixed $k$ the last residual is $a-k=b$ and the middle entries can be minimized independently, with either nearest choice allowed.
The left sum controls the $d$ initial coordinates of $a$, so the continuous rounded objective attains a minimum.
A minimizing pair and its rounded middle attain the joint minimum in (10), justifying both orders in (4) without compactness of the set of words.

Truncating $k$ to $j<0$ gives $v$ with $P*v$ supported in $[0,d)$.
The coefficient at $d-i$ involves $k_{-1},\ldots,k_{-i}$ with coefficient one on $k_{-i}$ for $1\le i\le d$.
This proves the integral bijection in (11).
Adding an arbitrary homogeneous $b$ gives exactly the splittings of C933 v171 by the inverse-root Vandermonde matrix on $d$ consecutive entries.
The negative and nonnegative continuations are respectively $a$ and $b$, so their difference in v171 (17) is $k$ with the displayed positive trace sign.
Their residues coincide, giving precisely $T_{L,M}(F_0(k))$.

With $V_j=w_j-k_j$ on the middle and zero elsewhere, $g-V=a-w$ throughout the observation interval.
Consequently $F=F_0(k)-PV$ has nonzero remainder, degree at most $M+d-1$ and coefficients $-(P*w)_j$ for $0\le j<M+d$.
Only positions from $-d$ through $M+d-1$ are needed.
In v171 (15) put $p=L-d$.
A nonzero right side requires $1-p\le t\le M+d-1$, so $[t-d,t+p-1]$ is inside $[1-L,M+L-2]$.
Using the same fit on these windows counts each squared residual at most $L$ times before division by $L$.
Zero right sides permit zero cost.
This gives $\mathcal Q_L(F)\le\mathcal R_{M+L}(w)$ for arbitrary $M$, including $M=0$ with $V=0$.
The separate window minima need not use the same fit.

### Predictor size and the two cuts

The root product bounds the absolute coefficient of index $i$ by $e^\mu\binom di$, so shrinking positive measures require $d\to\infty$.
Every root has degree $d\ge2$, is nonzero and is nontorsion by irreducibility and positive measure.
Voutier's Corollary 2 gives $B<\log^3(3d)/2$ since $d h(\beta)=\mu$.
Monotonicity of $\log(2L)/L$ above the threshold in (5) then gives $\delta=O(\log^{-9}(3d))=O(B^{-3})$.
In C345 v989 (4) take $r=t-d$ and $N=t$.
Subtracting $2\mu$ leaves $2(d-1)\mu$ in the numerator besides the logarithmic terms, and the absolute discriminant is a positive integer.
This proves (12), its fixed-polynomial limit and $\log c(t)=2\mu+O(\delta)$ uniformly for $t\ge L$ under (5).

The exterior factors have no poles on the closed disk, pair by conjugation and have product modulus $e^\mu$ on the circle.
Reciprocity makes $H_t/A$ a polynomial of constant coefficient one.
Thus the circle mean of $H_t\overline A$ is $e^{2\mu}$, giving both identities in (13) and squared error $O(\delta)$.
In particular $\Delta=o(\mu)$ in (7), so both entries in the minimum defining $R$ tend to infinity.

By (5), $L\mu/(d\log(3d))\ge \log^9(3d)/B\to\infty$.
At every cut $s$, v169 (2) applies with gap zero on $[s-L,s)$ and $[s,s+L)$ to the translates with jump $-S^s k$ in its convention.
A singular integral Hankel matrix would give a nonzero rational polynomial of degree below $d$ killing that jump on $d$ successive indices and hence everywhere.
Coprimality with $P$ would then kill the jump itself.
The absolute determinant is at least one, and the constant is independent of the translations and solutions.
The two windows lie in $U(s)$ and $W(s)$, proving (14) simultaneously even for unbounded $M$.

The squared norm of the nonconstant part of $H_{L+s}$ is $c(L+s)-1$, giving $a_s^2\le(c(L+s)-1)U(s)$.
Reversal preserves the equation by reciprocity and gives $U'(s)=W(M-s)$, proving both inequalities of (15).
For $E<Y$ and $2c(L)Y<\kappa B^3$, $U(0)$ and $W(M)$ are below $Y$, and (14) forces $U(M)$ and $W(0)$ above $Y$.
At the first crossing of $U$ its preceding value is below $Y$ and at the last crossing of $W$ its following value is below $Y$.
Thus both crossing values lie in $[Y,c(L)Y]$.
If $s_-\ge s_+$ then $U(s_+)\le U(s_-)$ and $U(s_+)+W(s_+)\le2c(L)Y$, contrary to (14).
This proves $0<s_-<s_+<M$ and the reflected first crossing is $M-s_+$.
The hypotheses themselves exclude middles too short for these indices.

### Occupied positions, signs and initialization

Compressing the orthonormal rows to endpoints and columns in $I$ gives a contraction with determinant $\prod_{j\in I}c(L+j)^{-1/2}$.
Its smallest singular value is at least this product since every other singular value is at most one.
The word vanishes off $I$ on the prefix, so its selected outputs alone prove (18), with the empty case immediate.
For $Y=\kappa B^3/8$ a full best fit has $E\le CB$ and prefix residual norm at most $\sqrt{CB}$.
Thus the prefix word norm is at least $\sqrt Y-\sqrt{CB}$ and its prediction cost is at most $CB$.
Taking logarithms in (18) gives $|I|\log c(L)\ge2\log B-O_C(1)$.
Division by $2/B+O(B^{-3})$ gives the first count in (6).

Writing $i=M-1-j$, the reversed data are $w'_j=w_i-k_i$ with initial zeros and terminal jump $-k_i$.
The fitted sequence transforms bijectively to $a'_j=a_i-k_i$, preserving each residual under reversal.
The prefix ending just before $M-s_+$ corresponds exactly to $[s_+,M)$.
This gives the second count and (3) bounds the sum of squared departures by $4c(L)CB$ in each direction.
Starting from any eligible pair with a nearest middle gives the same residual bound by (10), independently of ties.

For (19) the unnormalized residual vector on $I$ has norm at most $\sqrt{c(L)\mathcal R_n(w)}$.
Each replaced row has squared error at most $c(L)-e^{2\mu}$ by (13).
The Frobenius norm therefore bounds the change in the quadratic form by $\sqrt{|I|(c(L)-e^{2\mu})}\,\|x\|_2^2$.
Moving the off-diagonal part of the new form across its unit diagonal gives exactly the minus sign in (19).
The first $m=\lceil KB\rceil$ occupied positions precede the cut eventually for each fixed $K>4C$.
Here $\|x\|_2^2\ge m$ and $m\delta=O_K(B^{-2})$, giving a factor at least $1-\sqrt{C/K}-o(1)>1/2$.
The strict lower triangle has Frobenius norm at least $1/2$, so one row has squared mass at least $1/(4m)$ on distinct positive lags.
This proves (20) in each orientation.
Conjugation permutes the exterior roots, giving $\Theta=e^{-\mu}A$ in v110.
Under its depth condition the squared mass on any $K_0/\mu$ or fewer positive lags is $o(\mu)$ even with unrestricted maximum lag, excluding (20).

Conversely (20) makes $J$ nonempty, and $N=\max J$ puts each prescribed index in $[0,N)$.
Squaring the rounded values with rounding error at most $1/2$ gives $\|w\|_2^2\le2D_0^2 B^2(3\mu)+|J|/2$ by (13).
The zero fit bounds $\mathcal R_N$ by this norm squared.
Replacing $H_{L+N}$ by $A$ changes $p_N$ by $O_{D_0,K_0}(\sqrt{\delta B})=o(1)$ uniformly in $N$.
The signed main term is $D_0B\sum_{\ell\in J}A_\ell^2\ge D_0 c_0$ and rounding loses at most $\sqrt{3K_0}/2$ by Cauchy–Schwarz.
Choose $D_0$ with $D_0c_0>1+\sqrt{3K_0}/2$.
Then $p_N>1$ eventually and the next nearest integer adds at most $1/(4c(L+N))$.
Control over further steps remains outside this assertion.

### Geometric comparison for arbitrary lag and either sign

Assume $E\le CBD$ for fixed $C>0$.
With $Y=BR^2/D^2$ one has $Y/(BD)=R^2/D^3\to\infty$ and $Y/B^3\le D^{-2}$, so both cuts exist.
Before the first cut the causal convolution by $H_{L+j}$ vanishes at $j$ on the truncated $y$.
By (13), $\|G-H_{L+j}\|_2^2\le 2\|G-A\|_2^2+2(c(L+j)-e^{2\mu})=O(\Delta)$.
Only $U(j+1)\le c(L)Y$ enters this convolution estimate.
As $\Delta BR^2\le1$, this gives $\epsilon=O(1/D)$ in (21) without summing errors over the length of the middle.

The identity $1-G=(\lambda-\lambda^{-1})X^q/(1-\lambda^{-1}X^q)$ gives the initial weights in (22) and
$$
u_{j+q}=\lambda^{-1}u_j+(\lambda-\lambda^{-1})y_j
       =\lambda u_j+(\lambda-\lambda^{-1})z_j.
$$
For $0\le i<\min(q,s_-)$ the indices $i-mq$ with $m\ge1$ are negative and disjoint between classes.
Each squared weight sum is $(\lambda-\lambda^{-1})^2/(1-\lambda^{-2})=e^{2\mu}-1$.
Thus the sum of the initial squares is at most $(e^{2\mu}-1)U(0)=O_C(D)$, also if $q$ exceeds the observed length.
Taking absolute values bounds $|v_{j+q}-e^\mu v_j|$ by $2\sinh(\mu)\epsilon$ for either sign of $\lambda$.
For $v_j\ge1/8$ the relative error is at most $16\sinh(\mu)\epsilon=o(\mu)$, giving (24).
A step from below $1/8$ ends at a value bounded by $1/8+O(\mu)$.

By (23) only $O_C(D)$ classes start at or above $1/8$.
Any other class reaching $1/4$ spends at least a constant times $B$ steps in $[1/8,1/4)$, since the ratio across that range stays bounded away from one and each logarithmic step is at most $2\mu$.
Those entries have distance at least $1/16$ from the integers after perturbation by $z_j$.
Disjointness and the cost budget bound the total number of classes reaching $1/4$ by $O_C(D)$.
For $v_j<1/4$, $|a_j|<1/2$ eventually, so all these squares together with the left tail cost at most $E$.
In each remaining portion $|a_j|\le2v_j$, and summing backwards from the last entry bounds its total by $4V_*^2/(1-(1+\mu/2)^{-2})=O(BV_*^2)$.
Hence $Y\le E+O_C(BD V_*^2)$ and $V_*\gg_C R/D^{3/2}$.
This argument gives no factor growing with $q$.

The class attaining $V_*$ begins at $O_C(\sqrt D)<D$ and reaches a value exceeding $Z=R/D^2$ by a factor tending to infinity.
Since $Z/D\to\infty$, the first values at least $D$ and strictly above $Z$ occur at distinct ordered indices.
Both predecessors are at least $1/8$ in value, so each overshoot ratio is at most $1+2\mu$.
The lower step ratio gives $O(BD)$ steps, and the largest increment through the step starting at $j_1-q$ is at most $2\mu Z\le2/D^2$.
These are steps in one residue class, with successive indices separated by $q$.

For $f(x)=\|x\|_{\mathbb T}^2$ the sum of two distances to the integers is at most one, giving Lipschitz constant one upon factoring the difference of squares.
Evenness allows comparison with $v_j=|u_j|$ even if the signs alternate.
On a step the variation from $f(a_j)$ is at most $\epsilon+2\mu Z$, and the logarithmic width is $\mu+O(\mu^2+\mu\epsilon)$.
The total integration error in (27) is $O(D(\mu+\epsilon+\mu Z))=O(1)$ since $D\le\log B$.
Adjusting both endpoints costs $O(\mu)$.
The period mean is $2\int_0^{1/2}x^2\,dx=1/12$, and the bounded primitive of the centered function gives an error $O(1/D)$ by integration by parts.
As $\log(Z/D)=D-3\log D$, division by $\mu$ gives (9) with an additive loss $O_C(B)$.
The reflected traversal ends at $M-s_+$ and charges distinct original entries with the same squared residues since $a-b$ is integral.
Adding the two contributions gives the factor $1/6$.
Using $C=1$ below the budget $BD$ and the direct inequality above that budget proves (8) uniformly in all pairs and middle lengths.

### Real exterior roots and the quadratic test

If there is exactly one exterior root, conjugation forces it to be real and its modulus is $e^\mu$.
For either sign of that root, $A=G$ at $q=1$, hence $\Delta=\delta=O(B^{-3})$ and $R\asymp B$.
In particular $D=\log B+O(1)$ and $\log D=\log\log B+O(1/\log B)$.
The Salem lower bound is therefore $B\log B/6-(B/2)\log\log B-O(B)$, with the same constants for a single negative exterior root.

For a real exterior root $\sigma e^\rho$ with $\rho/\mu\to1$, the remaining product $A/G_\rho$ has circle modulus $e^{\mu-\rho}$ and mean one.
Multiplying its squared distance from one by $e^{2\rho}$ gives $e^{2\mu}-e^{2\rho}$.
At index $\ell=m+1$ for $m\ge0$ the derivative of the coefficient of $G_r$ is $-2\sigma^{m+1}(\cosh r-m\sinh r)e^{-mr}$.
For $\mu/2\le\rho\le r\le\mu$ the squared bounds sum to $O(\sum_{m\ge0}(1+m\mu)^2 e^{-m\mu})=O(1/\mu)$.
The squared difference between $G_\rho$ and $G_\mu$ is thus $O((\mu-\rho)^2/\mu)$.
Together the bounds give $o(\mu)$ in (7) for a dominant real root, including the hyperbolic case.
Here the rate still uses the actual $\Delta$.

For $X^2-3X+1$ the discriminant is five and the two positive roots satisfy $\lambda+r=3$ and $\lambda r=1$.
The stated constants give $k_0=1$, $k_1=2$, $\alpha^2=\lambda/5$ and $\beta^2=r/5$.
Each infinite geometric tail of the trial fit contributes $1/(5\sqrt5)$.
Removing the first cost $1/c(L)$ from the prefix of length $j+1$ and using $c(L+j)\le c(L)$ bounds every later squared prediction error by $2c(L)/(5\sqrt5)-1$.
The upper bound tends to $(7+3\sqrt5)/(5\sqrt5)-1<1/4$ since $28<13\sqrt5$.
The bound is independent of $j$, so every sufficiently large $L$ works for all later predictions and every $M\ge0$.
The first departure is one and all later choices are uniquely nearest.
The recurrence gives $1,2,5,13,\ldots$.
Backward propagation gives $k_{-1}=1$ and $k_{-2}=2$, hence $F_0=X-1$ and $V=0$.
Also $0<\beta r^j<1/2$ for $j\ge0$, confirming nearest rounding for the trial fit.
The measure here is fixed and positive.

### Scope of the last paragraph and source evidence

The cost in v167 (1) is the same window sum after interchanging finite sums.
As $P(0)=1$, multiplication by a monomial cannot make $F$ divisible by $P$.
The line theorem in v167 (2) applies with logarithmic exponent $9+1$, uniformly over the resulting Laurent polynomials of arbitrary span.
Thus every successful word on a shrinking sequence satisfying (5) obeys
$$
\mu\mathcal R_{M+L}(w)\ \ge\ \mu\mathcal Q_L(F)\ \longrightarrow\ \infty .
$$
This includes any subsequence of strict records outside (7) satisfying (20), regardless of the initialization or later changes.
Consequently line 581 has a valid reading as a request to derive a cheap return from a hypothetical family for a proof by contradiction.
Reading it as an open question of actual existence of such a sequence under (5) conflicts with lines 574–575.
This qualification affects only the description of what remains and leaves the estimates in (1) through (27) intact.
The one-sided comparison also leaves open the transfer of the rate in (8) to arbitrary integral forcing.
The original question concerns all nonzero integer polynomials without a degree restriction.

I found the local source evidence sufficient for the two direct external uses.
I used Den09, arXiv 0905.0604v1, Section 1, pages 1–2, for the total natural logarithm and root formula, including unit-circle zeros.
The height wording flagged in that audit is unused.
I accept Vou96, author manuscript v1, Section 1, pages 1 and 3–4, Corollary 2, at the statement scope of the cited inspection.
I did not reopen the original papers or independently audit their proofs.

I checked the selected proved decisions and the applicable findings for [finite prediction](Yin_R_G2286_v1.md#finding), [signed intervals](Yin_R_G2294_v1.md#finding), [splittings and windows](Yin_R_G2296_v1.md#finding), [sparse coefficient mass](Yin_R_G2125_v1.md#finding), [the line theorem](Yin_R_G2292_v1.md#finding) and [strict records](Yin_R_G1890_v1.md#finding).
For each of those six inputs the mathematical text preceding assessment material, ending in one newline, matches the SHA-256 recorded in its finding.
I used the established results at the interfaces checked here.
The strategy and Task references supply motivation, and the earlier interval and integer-level comparisons impose no extra hypotheses.
This review does not certify the full transitive chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v174 question](../../claims/Yin_C_G0933_v174.md#origin) | I checked the proposed test and the role of the two motivating comparisons. |
| [Finding](#finding) | [C933 v174 statement](../../claims/Yin_C_G0933_v174.md#statement) | I checked the exact and asymptotic claims, including all choices of words, pairs, lengths, lags, signs and fixed cost constants. |
| [Finding](#finding) | [C933 v174 prediction rows](../../claims/Yin_C_G0933_v174.md#rows) | I checked the affine projection, row count, orthogonality, extrapolation and both parts of (3). |
| [Finding](#finding) | [C933 v174 jump](../../claims/Yin_C_G0933_v174.md#jump) | I checked both minima in (4), the integral bijection, trace sign, empty middle and every forcing coefficient. |
| [Finding](#finding) | [C933 v174 size estimates](../../claims/Yin_C_G0933_v174.md#scale) | I checked the degree bound, (12) and (13), the uniform errors and divergence of the comparison scale. |
| [Finding](#finding) | [C933 v174 stopping indices](../../claims/Yin_C_G0933_v174.md#cuts) | I checked the translated signed bound, both growth inequalities, endpoint crossings, overshoots, strict order and reflection. |
| [Finding](#finding) | [C933 v174 occupied positions](../../claims/Yin_C_G0933_v174.md#occupied) | I checked (18), both counts in (6), reversed residuals and arbitrary nearest choices. |
| [Finding](#finding) | [C933 v174 initial data](../../claims/Yin_C_G0933_v174.md#initial) | I checked the sign and error in (19), the lag mass in (20), the depth exclusion and the cost and limit of the initial prescription. |
| [Finding](#finding) | [C933 v174 geometric steps](../../claims/Yin_C_G0933_v174.md#comparison) | I checked (21) through (24), both signs, the disjoint negative histories and uniformity for arbitrary lag. |
| [Finding](#finding) | [C933 v174 residue classes](../../claims/Yin_C_G0933_v174.md#classes) | I checked the number reaching each threshold, the norm budget, (25) and the existence of a class crossing the required range. |
| [Finding](#finding) | [C933 v174 distances](../../claims/Yin_C_G0933_v174.md#round) | I checked the endpoints, step count, accumulated error, period mean, logarithmic losses and both disjoint contributions to (8). |
| [Finding](#finding) | [C933 v174 real roots](../../claims/Yin_C_G0933_v174.md#real) | I checked the Salem constants, the negative sign, the derivative bound and the discrepancy for a dominant root. |
| [Finding](#finding) | [C933 v174 quadratic](../../claims/Yin_C_G0933_v174.md#quadratic) | I checked both geometric tails, strict uniform rounding, the single departure and the terminal test at every middle length. |
| [Finding](#finding) | [C933 v174 scope](../../claims/Yin_C_G0933_v174.md#limits) | I checked the direction of the cost bound and the conditional interpretation required at line 581. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, the monic specialization and the convention at circle zeros. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the flagged degree normalization does not enter the adopted root formula. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the individual degree, nontorsion root and strict lower bound on degree times height. |
| [Finding](#finding) | [C345 v989 prediction](../../claims/Yin_C_G0345_v989.md#statement) | I checked the minimizing class and (4) with width $t-d$ and total degree bound $t$. |
| [Finding](#finding) | [C345 v989 normal equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the zero constant directions, conjugation and the width zero case. |
| [Finding](#finding) | [C345 v989 determinant bound](../../claims/Yin_C_G0345_v989.md#width) | I checked the shift count, the discriminant term and the exponent of the total measure in the bound for $c(t)$. |
| [Finding](#finding) | [C475 v2 exterior factor](../../claims/Yin_C_G0475_v2.md#statement) | I checked cancellation of the other factors in (1), the reflected denominator and the circle modulus. |
| [Finding](#finding) | [C933 v169 signed estimate](../../claims/Yin_C_G0933_v169.md#statement) | I checked the gap zero specialization of (2) with the opposite jump sign at every translate. |
| [Finding](#finding) | [C933 v169 Gram ratios](../../claims/Yin_C_G0933_v169.md#gram) | I checked the correspondence of the determinant ratio and (4) with the predictor estimate (12). |
| [Finding](#finding) | [C933 v169 jump matrix](../../claims/Yin_C_G0933_v169.md#split) | I checked the determinant obstruction to a nonzero integral jump of deficient rank. |
| [Finding](#finding) | [C933 v169 uniformity](../../claims/Yin_C_G0933_v169.md#parameters) | I checked the absolute lower bound at the length in (5) with no loss from the gap. |
| [Finding](#finding) | [C933 v171 rounded cost](../../claims/Yin_C_G0933_v171.md#statement) | I checked the conventions for the quadratic form, the splittings, the minimum in (5) and the upper bound in (6). |
| [Finding](#finding) | [C933 v171 real solutions](../../claims/Yin_C_G0933_v171.md#solutions) | I checked the orientation of (14) and the full homogeneous freedom after fixing the remainder. |
| [Finding](#finding) | [C933 v171 trace](../../claims/Yin_C_G0933_v171.md#jump) | I checked (17) with the negative continuation minus the nonnegative continuation. |
| [Finding](#finding) | [C933 v171 windows](../../claims/Yin_C_G0933_v171.md#windows) | I checked the common trial fit, window locations and multiplicity for arbitrary middle lengths. |
| [Finding](#finding) | [C345 v620 compression](../../claims/Yin_C_G0345_v620.md#quotient) | I checked the singular value argument used as a model for the finite prediction matrix. |
| [Finding](#finding) | [C933 v110 depth condition](../../claims/Yin_C_G0933_v110.md#statement) | I checked the sequence hypothesis (1) and the normalization of the exterior product. |
| [Finding](#finding) | [C933 v110 unrestricted lags](../../claims/Yin_C_G0933_v110.md#lags) | I checked that the sparse estimate (2) places no bound on the largest exponent. |
| [Finding](#finding) | [C933 v110 coefficients](../../claims/Yin_C_G0933_v110.md#compression) | I checked the shift of positive indices and the squared mass estimate after multiplication by the normalizing constant. |
| [Finding](#finding) | [C933 v167 line theorem](../../claims/Yin_C_G0933_v167.md#statement) | I checked (1) and (2) for the actual Laurent nondivisibility, logarithmic exponent and unrestricted support. |
| [Finding](#finding) | [C933 v167 conditional use](../../claims/Yin_C_G0933_v167.md#scope) | I checked the contradiction that a bounded scaled upper construction on hypothetical records would give. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the same-degree minimum, its strict decrease from smaller degrees and the conditional role of shrinking reciprocal records. |
| [Finding](#finding) | [C933 v85 interval comparison](../../claims/Yin_C_G0933_v85.md#interval) | I checked the use of disjoint intervals as motivation for counting separate costs. |
| [Finding](#finding) | [C917 v13 integer levels](../../claims/Yin_C_G0917_v13.md#rows) | I checked the integer-level comparison as motivation for the traversal argument. |
