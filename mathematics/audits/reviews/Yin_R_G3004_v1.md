---
author: Yin
---

# Signed cyclotomic multiplicities from initial agreement in C1006 v7

## Finding

At 2026-12-31T01:18 UTC I found **no mathematical gap** in the [conditional bound and exclusion](../../claims/Yin_C_G1006_v7.md#statement).
For fixed $1/2<a<4/7$ and fixed $\kappa,K>0$, the absolute multiplicity sum is $O_{a,\kappa,K}(d)$ under (1)–(2).
The cleared polynomials then satisfy the integral comparison at a fixed positive fraction of their actual maximum degree.
This rules out the stated data along shrinking strict records.
The argument leaves open how to derive (1)–(2) from a general late linear dependence.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1006_v7.md` with SHA-256 `44FA5F5C6D929E28D7929E3F5D77B7F3E112FF9CAED046266FAB9C203C3A6153`.
The assignment supplied the objective, startup checks, notices of earlier input adoptions and points to test.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, then compared the relevant decisions, source evidence and earlier input findings.
I used no development dialogue, author defense, drafts or intervening working versions.

### Hypotheses, normalization and denominator

At bounded degree the coefficient bounds at measure at most $\log 2$ give finitely many integer polynomials, so $d\to\infty$.
A zero root could be removed and a proper factorization would give a lower degree positive competitor by additivity and nonnegativity.
The monic irreducible minimizer has no torsion root since $\mu>0$.
Its multiplicative measure $e^\mu$ eventually falls below Smyth's strict threshold, giving reciprocity and $P(0)=1$.
Thus the inverse root list gives the same power sums for $P$.
For any polynomial with constant term one, $\log|\operatorname{lc} F|=\sum_i\log|x_i|$ gives $m(F)=\sum_i\log^+|x_i|$, including for $Q$ without reciprocity.
The proof uses no degree assertion about powers of $P$.

The integral factorization of $z^m-1$ forces every cyclotomic constant coefficient to be a unit.
Normalizing it gives $\Psi_1=1-z$ and the stated factorization of $1-z^m$.
The finite integral weights give $A=DR$ by the product rule with $\deg A\le\deg D\le4B$ for $D=QJ$.
The separate estimates for squarefree $Q,J$ also allow overlap between their roots.
The hypotheses on $D_0$ allow unused factors.
Since $D_0(0)=1$, its mean log modulus is nonnegative, so the integral of its negative part is at most $\log^+\ell(D_0)$.
This proves (4) without any degree cost for $D_0$.
Since $P$ is irreducible of degree $d>2B$ eventually and has no torsion root, it shares no root with $D$.
The simple poles of $T$ at the roots of $P$ therefore survive in $T-R$.
The nonzero polynomial $-D\theta P-PA$ has order $k$ and degree at most $d+4B$, so $\kappa d\le k\le d+4B$.

### Boundary and interior estimates

For each nonconstant $F$ among $P,Q,J$ the reversal is monic integral and separable.
With $u=w_i\overline{w_l}$ the squared smoothing excess is $(1-\rho)(1-\rho|u|^2)$.
Reflection gives the normalized distance on opposite sides and adds $(1-|w_i|^2)(1-|w_l|^2)$ to its square on the same side.
Before normalization the ordered product $\prod_{i\ne l}|x_i-x_l|$ equals the absolute discriminant, at least one.
Thus their total loss is at most $h(h-1)|\log\rho|/2+2(h-1)m(F)$, and the diagonal adds at most $hL$.
Absolute convergence at $\rho<1$ gives (5), even when reflected points coincide.

The logarithm series for a unit boundary factor converges in $L^2$ by square summability of $1/j$, with its radial limit identifying the log modulus almost everywhere.
This justifies the Poisson formula for every $y>0$.
For $y\ge1/d$ the remaining square sum in Cauchy–Schwarz is $-\log(1-e^{-2y}/\rho)=O(L)$.
Returning to the boundary at $1/d$ costs at most $h/(2d)$.
The supremum controls the positive part, so subtracting the Poisson mean bounds the averaged negative part and gives (6) by adding the two factors.
Constant factors contribute zero.

For a root of depth $v>0$ the circular means of the numerator and denominator logarithms in the Green term are zero and $-\min(v,y)$.
The factor formula gives (7) throughout the open disk, including the boundary-root case in the Poisson integral.
The direct factor calculation extends the identity of C1004 v10 beyond its half disk.
An origin zero contributes a nonpositive logarithm to the polynomial upper bound inside.
Applying that bound to $z^{-k}PD(T-R)$ and subtracting the two factor identities gives the sign $-ky$ and the positive corrections $G_P+G_Q$, since $G_J=0$.

In (8) write $s=|\log(|\xi|/r)|$ for a root $\xi$ off the integrating circle.
The real parts for exterior and interior roots are $(K_s-1)/2$ and $-(K_s+1)/2$ with the kernel centered at the root angle and of mean one.
A root on the circle contributes real part $-1/2$ almost everywhere.
Each absolute integral is at most one.
In the half moment estimate for the rescaled polynomial, each nonempty group has a normalized analytic average with positive real part and value one at zero.
The principal square root has real part of mean one on inner circles, so Fatou and subadditivity give a bound of $2\sqrt2+1<4$ including the constant term.
Empty groups cost zero.
Concavity then bounds the Poisson average of $\log^+|T|$ by $L+2\log(1+4\|K_y\|_\infty)=O(L)$ on the required range, which supplies the remaining term of (9).

Reversing $A$ at degree $4B$ bounds its boundary maximum by $e^{4Bv}$ times its maximum at radius $e^{-v}$.
The Poisson bound there costs $O(I/v+\sqrt B L)$ in logarithms.
At $v=B^{-1/4}$ this gives $H_A=O(B^{3/4}L)$.
For a sufficiently large fixed multiplier, $y=\lambda_2 B^{3/4}L/k$ belongs to $[1/d,1]$ and $By=O(B^{7/4}L/d)=o(1)$ since $7a/4<1$.
Equation (9) now bounds the mean positive error logarithm by $\mu+m(Q)$, giving mean $\log^+|R|=O(L)$ there.
Off the finite set of root and pole angles, integration in log radius and (8) cost at most $(\deg A+\deg D)y$ for the return to the boundary.
The positive part is Lipschitz and the absolute integral bound justifies the integration, including origin zeros with unit cost.
Hence $I=O(L)$, and $v=B^{-1/2}$ gives (10).
For $A=0$ both $I$ and $H_A$ vanish directly.

### Exceptional arcs and signed contributions

The ordered prime divisors satisfy $p_i\ge i+1$, giving $n/\varphi(n)\le1+\log_2 n$, also for $n=1$.
First $n=O(B^2)$, then $\sum_{n\in\mathcal N}n=O(BL)$.
For $y=d^{-3/5}$, deleting the zero difference on the grid for orders $n,m$ leaves at most $2\lfloor Hy\operatorname{lcm}(n,m)/(2\pi)\rfloor$ nearby differences, each with multiplicity $\gcd(n,m)$.
This counts ordered pairs even for $n=m$ and introduces no additive error per pair of orders.
Dividing by $\varphi(n)$ gives a uniform loss $O(HByL^2)=o(1)$ for every fixed $H>4$.

By (7) the discarded set has measure at most $4(\mu+m(Q))/(ky)$ up to null sets.
As $\sqrt B L=o(ky)$, (10) gives the exponential estimate on its complement and (8) gives (13).
The isolated arcs are disjoint, and losing over half of one costs at least $y/(2\pi)$ in probability measure.
Thus at most $O(1/(ky^2))=O(d^{1/5})$ arcs are spoiled in total.
Every $n\in\mathcal N$ above $d^{6/25}$ has $\varphi(n)\gg d^{6/25}/L$, so even concentrating the entire loss on one order leaves a proportion $1-o(1)$ uniformly.

On each retained set the kernel of its center has size at least a constant times $1/y$ on angular length at least $y$.
For a fixed source $\eta\in\Omega$, every other retained arc is at distance at least $(H-1)y$ from it, even if $\eta$ is nonisolated or belongs to a small order.
Their disjointness bounds the sum of its integrals by a single tail integral of $O(y/(y^2+t^2))$, hence $O(1/H)$.
Taking absolute values after isolating the central kernel costs at most $O(S_c/H)$ for all these tails and $O(ByS_c)$ for the constant terms on the union.
Reality gives the real-part identity and equal absolute weights within each order convert the retained fraction to (14).
The central lower bound and tail constant are independent of $H$, so the coefficient $\lambda_3$ can be fixed before $H$.

### The second circle and the small orders

The radius interval has length comparable to $h_0=L^2/\sqrt d$, while the forbidden intervals have total length $O((d+2B)d^{-4})=o(h_0)$.
A root with $0<v<y_0/2$ has radial separation at least $e^{-y_0/2}-e^{-y_0}\gg y_0$.
The Green identity and $\log(1+t)\le t$ bound its contribution by $O(v/y_0)$.
There are at most $2(\mu+m(Q))/y_0$ deeper roots including equality, and each costs at most $\log(2d^4)$.
Thus $G_P+G_Q=O(L/y_0)$ uniformly, with $L/(ky_0^2)=O(L^{-3})$ and $\sqrt B L=o(ky_0)$, proving (15).

For positive frequency $j$, a root inside the circle has only nonpositive modes and a root outside contributes $\beta^{-j}$ after division by $r_0^j$.
Omitted reflected terms cost at most $m(F)/y_0$.
For the retained roots with positive depth $u<y_0$, the radial difference is at most $2ju e^{jy_0}$ per root.
This verifies (16) for both lists even if inversion changes the roots of $Q$.
All poles of $C$ are on the unit circle, so its scaled Fourier coefficient is its Taylor coefficient.
Up to $V_0=d^{3/10}$, both $jy_0=o(1)$ and $\rho^{-j}=O(1)$ hold uniformly.
The two errors in (16) and the scaled error in (15) fit within $O(\sqrt{jdL})$, yielding (17) by (5).

Möbius inversion over multiples gives $e_m=\sum_{m\mid v}\mu_{\rm M}(v/m)c_v$ and $c_n=\sum_{n\mid m}e_m$ with finite support.
The negative logarithmic derivative of $1-z^m$ starts with $+mz^m$, giving $C_j=\sum_{m\mid j}m e_m$.
Inversion over divisors and (17) cost at most $O(\sqrt{dL}\,V_0\sum_{j\le V_0}j^{-1/2})=O(d^{19/20}\sqrt L)=o(d)$ in (19).
Since $\sum_{n\mid m}\varphi(n)=m$, this pays for all $m\le V_0$ in the small orders, including $n=1$.

For $m>V_0$ each weight $c_v$ can enter only through chains $n\mid m\mid v$ with $v>V_0$.
For $n\le W_0=d^{6/25}$ their total absolute cost per unit weight is at most $W_0\tau(v)^2$.
The prime power bound with exponent $1/20$ and (11) give a ratio to $\varphi(v)$ at most $O(Ld^{6/25}v^{-9/10})=O(Ld^{-3/100})$.
Thus the omitted multiples cost $o(1)S_c$ even with arbitrary signs.
Choose $H$ so $\lambda_3/H<1/4$, then take $d$ large so the remaining coefficients of $S_c$ sum to less than $1/4$.
Absorption proves (3), including empty support.

### Degree and cancellation

The polynomials $X=PU_-$ and $Y=QU_+$ have integer coefficients and constant term one.
Their degrees are $d+\deg U_-$ and $\deg Q+\deg U_+$, with the two cyclotomic degrees summing to $S_c$.
Consequently $d\le D_*\le d+2B+S_c\le C_*d$ for a fixed $C_*$.
The identity $T_X-T_Y=T-R$ follows from $U=U_+/U_-$.
Since $T-R\ne0$, the first nonconstant term $bz^l$ of $X/Y$ exists and contributes $-lbz^l$.
Hence $\operatorname{ord}_0(X-Y)=l=k\le D_*$.

In C345 v961 (2) take the integral pair $X,Y$, degree bound $D_*$, $q=k$, $\delta=\min(1,\kappa/C_*)$ and both approximating polynomials equal to one, of joint height zero.
The integral version permits unequal degrees and common factors since the normalized gcd is a unit modulo $z^k$.
The sum $m(X)+m(Y)=\mu+m(Q)\le3\mu$ eventually falls strictly below the threshold for this fixed fraction and height.
The conclusion cancels every noncyclotomic irreducible factor with multiplicity.
In particular $P\mid Y$, which is impossible since $U_+$ has only torsion roots and $\deg Q<d$.

### Input evidence and limits

I found no unresolved source issue affecting these deductions.
I used the local inspections of Den09, arXiv v1, Section 1, pp. 1–2 for total natural logarithmic measure including the leading coefficient, Bel17, author notes of 12 April 2017, p. 3 and Theorem 7 on p. 6 for cyclotomic factorization and integrality, and Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 1–4, centered (1.2) for the circle mean including boundary zeros.
The normalized height issue in Den09 lies outside the measure convention used here, and the centered corollary in Hay59 avoids the malformed electronic Theorem 1 display.
For C933 v35 I checked the strict multiplicative inequality in Smy71, published p. 169, for the nonzero algebraic integer distinct from one.

I used the [selected comparison](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) at its reviewed scope.
The mathematical text ending at line 309 with a terminal LF matches the working digest in R2167 and R2168.
I checked the integral specialization and the interface to C147 v198, where the bound on $2h-M$ controls the uncentered logarithmic ratio in $L^1$ at a fixed threshold.
The current mathematical text of C1004 v2 through its last mathematical line with a terminal LF has a different digest from the working input in R2968.
I verified the cited divisor identity directly from the finite product in v7, including the sign change from $\theta P/P$.
I used no rational recovery theorem from v2.
I checked the indicated input passages and their applicability without a new audit of the earlier full proofs or source originals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree problem](../../claims/Yin_C_G1006_v7.md#origin) | I checked why clearing both signs requires control of absolute multiplicities. |
| [Finding](#finding) | [C1006 v7 statement](../../claims/Yin_C_G1006_v7.md#statement) | I checked the quantifiers, normalization, support, height, order and both conditional conclusions. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G1006_v7.md#factors) | I checked the sign at order one, the polynomial numerator, unused factors and (4). |
| [Finding](#finding) | [Reflected moments](../../claims/Yin_C_G1006_v7.md#moments) | I checked the ordered discriminant, the boundary limit and both estimates (5)–(6). |
| [Finding](#finding) | [Interior error](../../claims/Yin_C_G1006_v7.md#green) | I checked (7)–(10), including the derivative estimates, radial integration and both numerator bounds. |
| [Finding](#finding) | [Primitive root separation](../../claims/Yin_C_G1006_v7.md#separation) | I checked the uniform order bounds and the nonzero grid differences in (11)–(12). |
| [Finding](#finding) | [Signed arcs](../../claims/Yin_C_G1006_v7.md#arcs) | I checked (13)–(14), the exceptional count per order, the tail from each source and the independence of constants from the separation parameter. |
| [Finding](#finding) | [Second circle](../../claims/Yin_C_G1006_v7.md#fourier) | I checked avoidance of root moduli, both depth ranges and the positive frequency estimates (15)–(17). |
| [Finding](#finding) | [Small orders](../../claims/Yin_C_G1006_v7.md#divisors) | I checked both inversions, the large multiples in (18)–(20) and the order of absorption. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_G1006_v7.md#comparison) | I checked both cleared degrees, exact order, the fixed fraction, the measure threshold and cancellation with multiplicity. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1006_v7.md#limits) | I checked which hypotheses remain necessary for this argument and the limit of the deduction from a recurrence. |
| [Finding](#finding) | [C1006 v3 recurrence](../../claims/Yin_C_G1006_v3.md#rank) | I checked the origin of the recurrence question as context only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded degree finiteness, strict minimality, irreducibility and reciprocity on the shrinking tail. |
| [Finding](#finding) | [C1004 v5 squarefree calculation](../../claims/Yin_C_G1004_v5.md#moments) | I checked the single layer argument with smoothing determined by the ambient degree. |
| [Finding](#finding) | [C1006 v3 Poisson formula](../../claims/Yin_C_G1006_v3.md#sublist) | I checked the individual reflected factor at every inner radius, including unit roots. |
| [Finding](#finding) | [C1004 v10 Green identity](../../claims/Yin_C_G1004_v10.md#height) | I checked the factor calculation in (5) and the range extended by the local proof. |
| [Finding](#finding) | [C904 v337 half moment](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the two normalized groups and rescaling to each circle. |
| [Finding](#finding) | [C1004 v2 sign convention](../../claims/Yin_C_G1004_v2.md#statement) | I checked the positive logarithmic derivative used to define its coefficients. |
| [Finding](#finding) | [C1004 v2 divisor identity](../../claims/Yin_C_G1004_v2.md#classes) | I checked the coefficient formula of (5) directly with the sign used in v7. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#statement) | I checked (2) at the actual degree bound, with two constant approximants and fixed parameters. |
| [Finding](#finding) | [C345 v961 integral pairs](../../claims/Yin_C_G0345_v961.md#integer) | I checked common factors, strict smallness and the conclusion for all noncyclotomic multiplicities. |
| [Finding](#finding) | [C345 v961 decision](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) | I checked the precise scope and selected evidence for the integral comparison. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | I checked the norm and measure hypotheses of (1) used in the integral conclusion of C345 v961. |
| [Finding](#finding) | [C933 v177 boundary expansion](../../claims/Yin_C_G0933_v177.md#upper) | I checked the unit root case underlying the linear factor formula in C1006 v3. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability convention and root formula in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive root factorization on p. 3 and integrality in Theorem 7 on p. 6. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered (1.2) with the boundary zero convention for the normalized denominator. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and reciprocity conclusion used in C933 v35. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the published proof inspection and the endpoint qualification. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the finding on strict minima and Smyth's threshold in C933 v35. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I compared the single layer discriminant and smoothing estimate in C1004 v5. |
| [Finding](#finding) | [R2992](Yin_R_G2992_v1.md#finding) | I compared the boundary factor argument and the scope of the recurrence in C1006 v3. |
| [Finding](#finding) | [R2302](Yin_R_G2302_v1.md#finding) | I compared the boundary integrability evidence for C933 v177. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I compared the Green signs and the half disk restriction in C1004 v10. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I compared the normalized half moment estimate in C904 v337. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I compared the sign reported in the earlier finding with the present divisor calculation. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | I checked the reviewed integral extension and the fixed threshold in C345 v961. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I checked the second review of the degree bound, common factors and arithmetic interface in C345 v961. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I checked the recorded scope of the finite signed product conclusion for C147 v198. |
