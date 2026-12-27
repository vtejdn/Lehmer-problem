---
author: Yin
---

# Independent review of the full trace and moving sine quotients in C933 v168

## Finding

At 2026-12-27T10:10 UTC I verified the three estimates in [C933 v168](../../claims/Yin_C_G0933_v168.md#statement), including (1)–(5), at their stated scope before integral correction.
The substitution suggested immediately after (10) fails if it retains the intervening squared norm.
The residual comparison proved just below it suffices for every subsequent use.
The final product limit uses the shrinking measure hypothesis of the preceding asymptotic assertion.
I give exact tests of both qualifications below.

I reviewed the entire working file for Sheng Yin as a separate agent in an isolated context with no role in developing the proof.
Its SHA-256 was `71A95887DF94CDD017F27F6653338F62518C2F0090E98645292ADDAABFAB9777`.
I first examined the candidate and the relevant mathematical statements and arguments of its inputs with assessment histories withheld.
I then checked the applicable input decisions, source evidence and the indicated parts of R2154, R2286 and R2291 against my findings.
I used no development dialogue or author defense.
This review concerns an intermediate result and makes no Task determination.

### Projection and the constant in (2)

The symmetric Laurent expansion of $X^{-g}P$ gives monic integral $Q$.
Irreducibility and positive measure exclude torsion roots, and separability gives $g$ distinct inverse pairs since $1$ and $-1$ are excluded.
Each trace determines its pair by a quadratic, so $Q$ has simple roots.
Differentiation gives the stated $W$ with endpoint coefficients $-g,g$.

The $l=L-d$ shifts of $P$ have a unit triangular last minor, giving $\dim V_L=d$ and $R=AA^\dagger=I-\Pi_L$.
The shifts of $W$ fit in the same $L$ rows.
Their inner products are the coefficient autocorrelations in the cost, with reversal of the lag harmless by evenness.
Thus $L\mathcal Q_L(W)=\operatorname{tr}(B^{\mathsf T}B G_l^{-1})=\|BA^\dagger\|_{\mathrm F}^2$.
The centered index difference is exactly $i-j-g$, giving $B=JA-AK$.
On the circle $\overline P W+\overline W P=0$ by reciprocity and the opposite symmetry of $W$.
Taking Fourier coefficients gives $A^{\mathsf T}B+B^{\mathsf T}A=0$, so $U=RBA^\dagger$ is skew symmetric.

Writing $T=AKA^\dagger=RJR-U$ gives $\operatorname{tr}(K^2)=\operatorname{tr}(T^2)=\|RJR\|_{\mathrm F}^2-\|U\|_{\mathrm F}^2$ by $A^\dagger A=I$ and the zero mixed trace.
The components of $BA^\dagger$ in $\operatorname{ran} A$ and $V_L$ are $U$ and $(I-R)JR$.
Adding their squared norms gives $\operatorname{tr}(J^2R)-\operatorname{tr}(K^2)$.
The indices of $K$ run from $g$ through $L-g-1$ before centering, leaving precisely $E$ in (1), including $l=1$.
This also gives the upper bound $d(L-1)^2/(4L)\le dL/4$.

For $t>d$ the endpoint row of the shift matrix selects one extreme column with coefficient one.
The cofactor of the corresponding Gram entry is $\Delta_{t-d-1}$, including the empty determinant.
Restriction to the longer subinterval with endpoint $j$ contracts the unit ball of solutions, so the supremum of the squared coordinate is bounded by the endpoint diagonal $1-\Delta_{t-d-1}/\Delta_{t-d}$ there.
For $m=t-d$ the ratio $\Delta_m/\Delta_{m-1}$ is the minimum at predictor degree $m-1$.
These minima decrease weakly by nesting, so the ratio is at most $\Delta_m^{1/m}$.
The complementary minors of evaluation at the roots and of the shifts give $\Delta_m=\det(E_t E_t^*)/|\operatorname{disc}P|$ in the notation of C345 v989.
The unit triangular shift minor and the initial Vandermonde minor fix the factor.
Bounding the squared row lengths by $t\max(1,|\beta|)^{2(t-1)}$ and using $|\operatorname{disc}P|\ge1$ gives (7) via $1-x^{-1}\le\log x$.

Bounded degree and bounded measure bound the integral coefficients by $e^\mu\binom di$, so $\mu\to0^+$ forces $d\to\infty$.
Voutier's Corollary 2 applies to a nonzero nontorsion root of degree $d\ge2$ and gives $\mu=d\,h(\beta)>2/\log^3(3d)$.
In (2) we have $B_0=L\mu/d$ with $B_0/\log(3d)\to\infty$, hence $\log L=\log d+\log B_0+\log(1/\mu)=o(B_0)$.
Consequently (7) has a common upper bound $\alpha=(2+o(1))\mu$ for all $t\ge L/2$ in the relevant range.

Both weights in (1) have total mass $d$, so the constant terms cancel on substituting $(j-c_L)^2=c_L^2-r_j(L-1-r_j)$.
At most $2\alpha$ mass lies at each distance and the cost increases up to the middle.
Here $h=\lfloor d/(2\alpha)\rfloor\sim d/(2\alpha)$ tends to infinity and $h/L\to0$.
Filling the first $h$ distances and ignoring the nonnegative remainder gives at least $\alpha(1-h/L)h(h-1)\sim d^2/(4\alpha)$.
The subtracted cost is at most $2\sum_{r=0}^{g-1}r=g(g-1)$.
Multiplication by $\mu/d^2$ therefore gives $\liminf\mu\mathcal Q_L(W)/d^2\ge1/8$.

### Cyclic forcing, group order and normalization

For $t=\beta+\beta^{-1}$ the recurrence gives $W_{-j}=-W_j$ and $\Psi_n(t)=\beta^{-s}(\beta^n-1)/(\beta-1)\ne0$.
Oddness gives zero sum.
With $(Sy)_i=y_{i+1}$ we have $Se_k=e_{k-1}$.
At $s$ the discrepancy is $(-W_s-W_{s+1})/\Psi_n=-1$ and at $-s$ it is $+1$.
Thus the defect is $e_{-s}-e_s=(S^{-1}-1)e_s$ since $s+1\equiv-s\bmod n$.
The monic product rule $\sum_{Q(t)=0}Q(X)/(X-t)=Q'(X)$ gives the first identity in (4) and integral forcing.
The identity $(1+S)(S^{-1}-1)=S^{-1}-S$ gives the minus sign in the second.
The rational inverse of the nonsingular integer matrix $P(S)$ gives rational $u$.

For a real lift the open equations in a window are $A^{\mathsf T}$ applied to that window.
The squared norm of the projection onto $\operatorname{ran} A$ is their quadratic form with $G_l^{-1}$, so the calculation in v166 applies over the reals.
For $F(S)e_s$ a coefficient of exponent $k$ lands at $s-k$.
A wrapped lag has absolute value at least $n-\operatorname{span}(F)\ge l$ and the form uses lags only through $l-1$.
This includes $n=L$ for $W$ and allows negative exponents by translation.
Taking the norm of the direct sum of the window residuals divided by $\sqrt L$ gives the shift invariant seminorm $\sqrt{R_L}$.
Each coordinate occurs $L$ times, so this seminorm is bounded by the counting norm.
Thus $R_L((1+S)u)=\mathcal Q_L(W)\le4R_L(u)\le4\|u\|_2^2$, giving $\liminf\mu R_L(u)/d^2\ge1/32$.
This check uses odd $n\ge L$ and permits every signature.

The torus kernel has order $|\det P(S)|=\prod_\beta|1-\beta^n|$.
For primes in $(d^3,Kd^3]$ the nonzero fractions from distinct primes are separated by at least $(Kd^3)^{-2}$.
Excluding a tenth of that distance about each root angle in turns removes at most $d$ primes.
After extracting $e^{n\mu}$, each remaining factor dominates a constant depending on $K$ times $d^{-3}|1-\rho_\beta e^{\mathrm i\arg\beta}|$, where $\rho_\beta=\min(|\beta|,|\beta|^{-1})$.
Indeed away from the grid the sine bound gives order at least $d^{-3}$ when $\rho_\beta^n>1/2$, and close to zero the small angular distance multiplies by $n$ without wrapping while $1-\rho_\beta^n\ge1-\rho_\beta$.
For $\rho_\beta^n\le1/2$ the factor is at least $1/2$.
Before scaling, the comparison factors multiply to $e^{-\mu}|P(1)|\ge e^{-\mu}$.
This recovers (23) of v166 with the upper bound from two per factor.
The prime count in C219 v9 is $\gg_K d^3/\log(2d)$ for sufficiently large fixed $K$, so the retained relative density tends to one for each input sequence.

The shifts of $P(S)^{-1}e_s$ generate the kernel modulo one by the integral coordinate basis.
Equation (4) makes the shift group of $(1+S)u$ the image of this kernel under $W(S)$.
Restriction to $d$ entries is injective by the recurrence and intertwines the shift with the integral companion matrix.
Its eigenvalues are the distinct $\beta$, so the kernel loss is bounded by the absolute determinant $\prod_\beta|\beta P'(\beta)|=|\operatorname{disc}P|$.
Smy08 (33) bounds its logarithm by $d\log d+(2d-2)\mu=o(n\mu)$ in this range by Voutier.
The shift group of $u$ contains that image and lies in the same torus kernel.
Both logarithmic orders are therefore $(1+o(1))n\mu$, too large for the $|P(1)|\le2^d e^\mu$ constants.
This counts the group generated by all translates.

The stated transform sends $S$ to $z_j$ and $e_s$ to $z_j^{-s}$.
The multiplier $W/P$ has squared modulus $4\sin^2\theta_j\,|Q'(t_j)/Q(t_j)|^2$.
The zero mode vanishes, and pairing $j,n-j$ under Parseval with factor $1/n$ gives $8/n$ for $\mathcal E_{1,1}$.
Dividing by $|1+z_j|^2$ gives $\mathcal E_{1,2}$ since $n$ is odd.
The square root $z_j^{(n+1)/2}=(-1)^j e^{\mathrm i\theta_j/2}$ in v137 gives exactly the signs that disappear in the squared sine quotient.
Only the energy convention is used from that estimate.

### Predictors and uniformity

Integrating $|F|^2 v^*G_l^{-1}v$ selects the same lags as the coefficient formula.
At width $j$ the positive Gram form gives the real rational predictor $D_j$ with constant coefficient one and minimum $c'_j=\Delta_{j+1}/\Delta_j$.
Reversing at width $j$ turns orthogonality against powers $1$ through $j$ into orthogonality against degrees $0$ through $j-1$ and preserves the weighted norm.
The reversed polynomial is monic even if $\deg D_j<j$.
After normalization these columns give $MM^{\mathsf T}=G_l^{-1}$ and the kernel sum in the candidate, including $D_0=1$.
In v989 the reversal identity gives $2\operatorname{Re}(A^*D_j)=c'_j+|PD_j|^2$ on the circle in its notation.
The harmonic minimum principle excludes zeros of $D_j$ on the closed disk, hence $m(D_j)=0$.
The logarithms of nonzero Laurent polynomials are integrable even at circle zeros, so Jensen gives $\int |FD_j|^2\,d\nu\ge\exp(2m(F))$ for each $j$.
The product of the $l$ reciprocal minima is $1/\Delta_l$, proving (9) by the arithmetic and geometric mean inequality.

Conjugation supplies a real list and $W(1)=0$ supplies the omitted frequency of the forcing equation even when $C_0(1)=0$.
The span of $WA_1$ is at most $d+n-L=n-l$.
Its measure is at least $\log g+m(A_1)$ by the leading coefficient of $W$, and $m(A_1)\ge0$ by integrality after a monomial shift.
The zero mean allows the maximum $M_0$ to exclude frequency zero.
These facts prove the displayed chain (10).

The symmetric positive semidefinite form of $R_L$ commutes with the shift and hence is diagonal on its distinct complex characters.
The comparison it proves is $M_0^2R_L(y)\ge R_L(C_0(S)y)=\mathcal Q_L(WA_1)$.
A literal substitution at the left of (10) retaining $\|C_0(S)y\|_2^2$ as the next term fails.
Take $P=X^2-3X+1$, $n=7$, $L=3$ and $A_0=A_1=C_0=1$.
This irreducible reciprocal polynomial has positive measure, $W=X^2-1$ and $M_0=1$.
In increasing cyclic order the zero mean vector $y=(0,11,4,1,-1,-4,-11)/29$ satisfies $P(S)y=e_5-e_0$ by substitution.
Since $G_1=(11)$, we get $R_3(y)=2/33<276/841=\|y\|_2^2$.
The residual comparison bypasses that intermediate norm and gives the claimed lower bound directly.

For one ratio the two distinct numerator residues can be represented at distance at most $n/2\le n-L$.
Coprimality makes every nontrivial denominator value nonzero and $M_0\le2$ independently of the indices.
The Fourier moduli give $\|y\|_2^2=\mathcal E_{a,c}$ and $g^2/4=d^2/16$ gives (5).
There are only finitely many squared ratios for fixed $n$ because they depend on residues.
With $L=\lfloor n/2\rfloor$ the hypothesis implies $L/d\to\infty$ and $d\log L/L\to0$ by splitting $\log L=\log d+\log(L/d)$.
The positive integer $\Delta_l$ and the volume bound give $0\le l^{-1}\log\Delta_l=o(1)$ as $\mu\to0^+$.
Then $l/L\to1$ and $\mu d^2\to\infty$ prove both uniform assertions.

For $b$ factors the reduced numerator survives at $z_1$ and has at most $2^b$ occupied residues.
Their circular gaps sum to $n$, hence the largest gap is at least $L$ when $2^bL\le n$.
Opening there gives span at most $n-L$, and $M_0\le2^b$ gives the factor $4^{-b}$ for $R_L(y)$.
With $\mu\to0^+$ and $L/(d\log(3d))\to\infty$ the same determinant estimate gives $\Delta_l^{-1/l}\to1$, so $4^b=o(\mu d^2)$ implies $\mu R_L(y)\to\infty$.
The two growth conditions and the span condition alone would allow $P=X^2-HX+1$ for integers $H\to\infty$, $b=1$, $a=c=1$ and $L=(n-1)/2$ along increasing odd primes.
These polynomials are irreducible for $H\ge3$ by the rational root test and have $\mu\sim\log H$.
Then $|W/P|\le2/(H-2)$ on the circle, giving $\mu R_L(y)\le4\mu/(H-2)^2\to0$.
Thus the reference to the preceding range matters.

### Corrections and sources

If $\mu R_L(u-v)=O(1)$ in (2), the reverse triangle inequality loses at most $O(1/d)$ from $\sqrt{\mu R_L(u)}/d$.
This gives $\liminf\mu R_L(v)/d^2\ge1/32$ for every such integral correction.
Centering can strictly decrease the norm already for $P=X^2+3X+1$ and $n=5$, where $u_2=-3/5$.
Even unbounded nearest integers are possible for the real trace lists.
For $Q=t^2-t-3$ the smaller trace is in $(-2,2)$ and the larger exceeds two.
The smaller trace has degree two and generates a real field over which its nonreal lift has degree two, so $X^2Q(X+X^{-1})$ is irreducible of degree four and has positive measure.
The circle lift $\beta$ thus has infinite order.
Among many powers of $\beta^2$ two lie arbitrarily close, so a positive even power of $\beta$ gives an arbitrarily small nonzero angular step.
Taking successive multiples of such a step from $\beta$ around the circle gives odd powers approaching one along a subsequence.
In (3) the corresponding reciprocal of $\Psi_n$ grows unboundedly in modulus while the other tends to zero, so $|u_1|$ can be arbitrarily large.
A comparable lower estimate after centering and an upper construction on shrinking records both remain outside the conclusion.

I found the source evidence adequate at the interfaces used.
I used the local source units for Den09, Section 1, the stated Corollary 2 of Vou96, Smy08, Section 9, and the sine formula of DDK19, Sections 2–3.
The normalization uses the total natural logarithm with multiplicities throughout.
I checked the discriminant estimate by the Vandermonde row lengths and the sine formula by evaluation.
I accepted the recorded external statements within their inspection limits without a fresh review of the original articles or Voutier's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v168 context](../../claims/Yin_C_G0933_v168.md#origin) | I checked which comparisons motivate the trace construction and where the estimates stop. |
| [Finding](#finding) | [v168 statement](../../claims/Yin_C_G0933_v168.md#statement) | I checked the hypotheses, (1)–(5), the two limits for the minimum and the scope of the lifts. |
| [Finding](#finding) | [v168 position moment](../../claims/Yin_C_G0933_v168.md#moment) | I checked the autocorrelations, skew symmetry, trace subtraction and both endpoint blocks. |
| [Finding](#finding) | [v168 diagonal bounds](../../claims/Yin_C_G0933_v168.md#diagonal) | I checked the cofactor, restriction, uniform asymptotics, mass allocation and the constant $1/8$. |
| [Finding](#finding) | [v168 trace](../../claims/Yin_C_G0933_v168.md#trace) | I checked both wrap signs, rationality, lag cutoff, the constant $1/32$ and both shift group orders. |
| [Finding](#finding) | [v168 Fourier normalization](../../claims/Yin_C_G0933_v168.md#fourier) | I checked the shift multiplier, zero mode, pairing and both squared norms. |
| [Finding](#finding) | [v168 predictors](../../claims/Yin_C_G0933_v168.md#predictors) | I checked the reversed basis, logarithmic integrals and determinant exponent in (9). |
| [Finding](#finding) | [v168 moving indices](../../claims/Yin_C_G0933_v168.md#moving) | I checked (10), the replacement qualification, uniformity, products and the hypotheses of the limit. |
| [Finding](#finding) | [v168 corrections](../../claims/Yin_C_G0933_v168.md#limits) | I checked the reverse triangle estimate and the distinction between real and centered lifts. |
| [Finding](#finding) | [v165 construction](../../claims/Yin_C_G0933_v165.md#construction) | I checked the two projected lists as motivation only. |
| [Finding](#finding) | [v137 trace conventions](../../claims/Yin_C_G0933_v137.md#statement) | I checked the inverse pairs, the grid polynomial and the energy and representatives in (1)–(2). |
| [Finding](#finding) | [v137 sine basis](../../claims/Yin_C_G0933_v137.md#basis) | I checked the grid weights and the signs and denominator in (8). |
| [Finding](#finding) | [v166 windows](../../claims/Yin_C_G0933_v166.md#statement) | I checked the forward shift, cyclic kernel, recurrence spaces and counting normalization in (1). |
| [Finding](#finding) | [v166 forcing](../../claims/Yin_C_G0933_v166.md#forcing) | I checked (20)–(22) with $p=l$ and the extension to real Laurent forcing. |
| [Finding](#finding) | [v166 prime periods](../../claims/Yin_C_G0933_v166.md#primes) | I checked (23), the generator and companion determinant argument and the exceptional set. |
| [Finding](#finding) | [C345 v989 prediction](../../claims/Yin_C_G0345_v989.md#statement) | I checked the width convention, positive measure hypothesis and $m(D_j)=0$ in (2). |
| [Finding](#finding) | [C345 v989 normal equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the minimum, reversal and exclusion of zeros on the closed disk. |
| [Finding](#finding) | [C345 v989 volume](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) at $t-d$ and $L-d$ shifts and the prediction estimate at degree $t-d-1$. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the meaning of strict degree records in the final limitation. |
| [Finding](#finding) | [C147 v77 finite prediction](../../claims/Yin_C_G0147_v77.md#determinant) | I checked the inverse column and cofactor ratio with $j+1$ shifts, including $j=0$. |
| [Finding](#finding) | [C209 v1 shift lattice](../../claims/Yin_C_G0209_v1.md#argument) | I checked the monic kernel basis and Gram identity (1) in Section 2. |
| [Finding](#finding) | [C209 v1 evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | I checked the arbitrary width determinant and the row estimates in (2). |
| [Finding](#finding) | [C147 v228 minors](../../claims/Yin_C_G0147_v228.md#proof) | I checked the normalization in (5) and the complementary minor calculation used at rectangular widths. |
| [Finding](#finding) | [v113 order](../../claims/Yin_C_G0933_v113.md#order) | I checked (6)–(7), including the angle near zero and the exclusion of at most one prime per root. |
| [Finding](#finding) | [v113 generator](../../claims/Yin_C_G0933_v113.md#index) | I checked the generation by shifts and the bound on the constant subgroup. |
| [Finding](#finding) | [C219 v9 prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the binomial and dyadic bounds for the count in a sufficiently large fixed ratio interval. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the root formula, integrable logarithms and invariance under Laurent shifts. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author version at degree $d$ and the conversion from absolute height to total measure. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention and (33) with $M(P)=e^\mu$. |
| [Finding](#finding) | [DDK19 U001](../literature/DDK19/Yin_U001.md#sine-signatures) | I checked the embedding and sign in the sine formula on pages 286–288 used for comparison in v137. |
| [Finding](#finding) | [R2154](Yin_R_G2154_v1.md#finding) | I compared the prior checks of the v137 trace and sine coordinates after my initial inspection. |
| [Finding](#finding) | [R2286](Yin_R_G2286_v1.md#finding) | I compared the prior checks of v989 at the root location, minimum and volume interfaces. |
| [Finding](#finding) | [R2291](Yin_R_G2291_v1.md#finding) | I compared the prior checks of v166 at the autocorrelation cutoff and prime determinant estimate. |
