---
author: Yin
---

# Independent review of the arbitrary order differential equation in C1004 v8

## Finding

At 2026-12-30T23:23 UTC I found no mathematical gap in [C1004 v8](../../claims/Yin_C_G1004_v8.md#statement), including (2), (3), the comparison (4), the signed multiplicity bound (10) and both examples.
The gap is uniform over all finite orders for fixed degree bound $h$ on the coefficient polynomials, fixed root multiplicity bound $\ell$ and fixed positive lower bound $\kappa$ on $\|a_1\|$.
The necessary estimate allows $\|a_1\|$ to decrease to the stated threshold.
Neither the existence of suitable equations on general records nor a gap for unrestricted integer polynomials follows.
This is an intermediate proof review and gives no Task verdict.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I checked the entire working file, including its introduction and all mathematical sections, at SHA-256 `80CB84E5D00E644A4246F54BF0B99FD529079B06DFC137E093846A67BA4BFD3B`.
The delegation supplied the scope, startup and adoption information and the points to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories excluded.
I then compared the relevant decisions, earlier findings and local source evidence.
I used no development dialogue, author defense or later candidate.

### Parameters and the initial coefficients

The probability integral uses natural logarithms, counts roots with multiplicity and includes $\log|a|$ for leading coefficient $a$.
For constant term one and leading coefficient of modulus one, the positive and negative parts of the root logarithms each sum to $\mu$.
Thus $0<g\le\mu$ on the positive sequence, without reciprocity.
For the proposed length, both arguments of the minimum tend to infinity, $m\le(\log N)^2$ and $mg/\log N\le\sqrt g$.
The proof works for every allowed length.

C1004 v5 uses $l=\ell$, $e=\max(1,3h)$, the same $D=\theta/N$ acting to the right and the same maximum of coefficient sums.
Its layer estimate controls the first $m$ logarithmic derivative coefficients in sum by $N^{1/2+o(1)}$.
After multiplication by $N$ the orders from three onward cost at most $N\lambda_0^3/(1-\lambda_0)$ with $\lambda_0=(m+\|\theta P/P\|_m)/N\le N^{-1/2+o(1)}$.
The cubic normalization costs at most $N^{3\gamma}$, giving exponent $(e+1)(-1/2+3\gamma)+e/2=-1/4$ for the integer minors.
The resulting rational approximation has degree bounds $2e$ and matches through $m-2e$.
This length dominates $\log N$ and the traces are eventually bounded by $N$, as required by v2 with $X=N$.
The finitely many indices up to $L_{2e}$ give $M\ll_{h,\ell}\sqrt{N\log N}$.
Only this initial agreement and the polynomial degree calculation from v5 enter v8.
The extra condition $r=o(m)$ in v5 applies to exact annihilation of $U$.

### Agreement at a fixed fraction

With $X=PU_-$ and $Y=U_+$, the quotient $X/Y=P/U$ has denominator a unit at zero.
Hence $z^s$ divides $X-Y$, including the case of equality.
Both entries are integral with constant term one and degrees at most $d=\max(N,\deg X,\deg Y)\le(1+K)N$.
In C345 v961 take the agreement index $s$, fraction $\delta=c/(1+K)$, approximants $A=B=1$ and approximant height bound zero.
The measure sum there is $m(P)$.
A primitive greatest common divisor normalized at zero is invertible modulo $z^s$.
Removing it keeps the degree bound and leaves a nonzero integral resultant, and restoring it adds its measure once to the joint height and twice to the measure sum.
Thus the integral extension covers the original pair.

Twice the joint height equals $m(P)+\|\log|X/Y|\|_1$ by the pointwise maximum identity away from finitely many zeros.
This proves the first estimate in (4).
For measure sum below the fixed threshold, v961 gives finitely many signed binomial powers, since their integer exponents have bounded absolute sum.
Their mean log modulus is zero, while $m(X)-m(Y)=m(P)$.
For the comparison with v4 one can use $c=1/A$ and $K=A$ since $\log N/\sqrt N\le2/\exp(1)$.
The bound $m(P)\le1$ makes the first conclusion uniform there without using the bound on the circle maximum or the auxiliary rational approximation.

For any admissible $U$ in (3), separation by sign gives total degree $M=o(N)$.
Equality $P=U$ would give measure zero.
The formal series of $U$ and its inverse are integral units, so $q$ is finite, $q\ge m-2e+1$ and $[z^q](H-1)$ is a nonzero integer.
In particular $\log N=o(q)$.
Any subsequence with $q/N$ bounded away from zero would satisfy (4) eventually with $K=1$ and some fixed $0<c\le1$, contradicting positive measures tending to zero.
This proves $x=o(1)$ without requiring uniformity as $c$ decreases to zero.

### Clearing denominators and controlling the tail

In the quotient modulo $z^n$, convolution gives submultiplicativity of the weighted coefficient norm and $D$ has norm $(n-1)/N$.
The multipliers in $S$, $B$ and $E^{\pm k}$ have only nonnegative powers and preserve the truncation ideal.
Conjugation gives $S=D+t$ with $|t|_\rho\le M/N$ because $\rho^b/(1-\rho^b)\le1$ on the entire indicated interval.
Consequently $B H=0$ gives $R=-B(H-1)\in(z^q)$, and modulo $z^{2q}$ we have $\|S\|\le\lambda=(2q+M)/N=o(1)$.

For $E=1-z^L$ each summand of $Et$ has degree at most $L$.
Applying $D+t$ to $E^{-i}V_i$ gives $V_{i+1}=E D V_i-i(DE)V_i+(Et)V_i$, hence $\deg V_i\le iL$.
For $k=\lfloor(q-h-1)/L\rfloor$ the cleared terms through $\min(k,r)$ have degree at most $q-1$.
Below $q$ the full sum vanishes, and from $q$ through $2q-1$ only the cleared tail can contribute.
This uses no separate vanishing of the low coefficients of the tail.
If $r\le k$ the tail is empty.

The bounds $|E^{\pm k}|_\rho\le2^k$ and $|a_i|_\rho\le1$ give
\[
 |z^{-q}R|_{\rho,q}=\rho^{-q}|R|_{\rho,2q}
 \le \rho^{-q}4^k\lambda^{k+1}/(1-\lambda).
\]
The logarithm of the right side divided by $q$ is at most $\log4+(k/q)\log4+((k+1)/q)\log\lambda+o(1)$.
It tends to $-\infty$ since $L$ is fixed, $k/q\to1/L$ and $\lambda\to0$.
Together with $\log N=o(q)$ this proves (5) uniformly in $\rho$ and independently of the number of terms.

### The next coefficients and all derivative orders

Now write $H=1+z^qY$ as in the candidate.
Then $W(0)=xY(0)$ gives $|W|_*\ge x\ge1/N$.
The quadratic and higher terms of $\log H$ start at $2q$.
For $0\le j<q$ and $n=q+j$, multiplying the logarithm coefficient by $n/N$ gives exactly
\[
 w_j=N^{-1}\left(-\sum_\alpha\alpha^{-n}+\sum_{b\mid L,\ b\mid n}b u_b\right).
\]
Here the first sign follows from the constant term one factorization and the second from division by $U$.
The bound $|w_j|\le2\exp(2qg)$ holds eventually since $M/N=o(1)$.
For $J=\lceil12(\log N+qg)\rceil=o(q)$ the tail is at most $4N^{-12\log2}\exp(-(12\log2-2)qg)=O(N^{-8})$, even when $qg$ grows.
The multiplier $j/N$ is at most $J/N$ below $J$ and at most one on the remaining indices eventually.
Since $(\log N)|W|_*/N\ge(\log N)/N^2$, the tail is absorbed in (8), and multiplication by $t$ costs at most $(M/N)|W|_*$.

The shift through $z^q$ gives $S_x=S+x$ and $\|S_x\|\le\lambda$ modulo $z^q$.
The product rule $S_x(FY)=(SF)Y+FW$ counts the multiplier $t$ once.
It gives $\Delta_1=0$ and the recurrence in the candidate because $S_x(x^{i-1}W)=x^{i-1}SW+x^iW$.
Since $S(1)=t$, the two added terms together cost at most $C\lambda^{i-1}\omega|W|_*$ at step $i$.
Iteration yields $C(i-1)\lambda^{i-2}\omega|W|_*$ for $i\ge2$.
Summation costs the bounded factor $(1-\lambda)^{-2}$, including the case $r=1$ where $\Delta_1=0$.
Subtracting $RY$ modulo $z^q$ cancels the zeroth order term exactly.
Equation (5) with $A=3$ suffices for (9) since $\omega|W|_*\ge(\log N)/N^2$.

### Full product and the gap

The estimates through (9) are uniform on the full interval of radii, so the radius for the lower bound may depend on $C_x$.
For nonzero $C_x$, the forbidden intervals have total length at most $2h\delta_h<1/4$.
In the full weighted norm multiplication by $z$ scales by $\rho$.
The reverse triangle inequality for $z-\beta$ thus gives a factor at least $\delta_h$ for $|\beta|\le1$ and at least $|\beta|/2$ for $|\beta|\ge1$.
Both bounds imply the factor $(\delta_h/2)(1+|\beta|)$.
Factoring with multiplicity and bounding the coefficient sum above by $|a|\prod_\beta(1+|\beta|)$ yields the lower bound with $c_h=(\delta_h/2)^h$ even if the degree drops.

For the polynomial $F$ of the first $q$ coefficients of $W$, the coefficients below $q$ of $C_xF$ agree with those of $C_xW$.
The omitted part has norm at most $\|C_x\|$ times the weighted sum $\sum_{j=q-h}^{q-1}|w_j|\rho^j$.
This sum is empty at $h=0$ and otherwise is $O(N^{-8})$ since $q-h\ge J$ eventually.
It is therefore at most $c_h|W|_*/2$ eventually.
Absorption and division by $|W|_*>0$ prove the norm bound with a constant depending only on $h$.
The zero polynomial satisfies the bound directly and a nonzero constant uses the empty factorization.

The higher coefficients contribute at most $x/(1-x)$ to $\|C_x-a_1\|$.
Since $\gamma<1/2$, we have $(M+\log N)/N=o(\|a_1\|)$, so
\[
 (1-o(1))\|a_1\|\le x\big((1-x)^{-1}+O_h(g)\big)=(1+o(1))x .
\]
This gives the last bound in (3) for every stated choice of product, with a starting index that may depend on the sequence.
At bounded degree and $m(P)\le1$ each product of a subset of root moduli is at most $\exp(1)$, giving the stated binomial coefficient bound and a finite integer coefficient set.
Thus a countersequence to (2) must have $N\to\infty$.
Eventually $\kappa\ge N^{-\gamma}$, contradicting $x\to0$ and $x\ge(1-o(1))\kappa$.

### Signed multiplicities and examples

For the real monic reciprocal polynomial the constant coefficient is one.
The condition $s>L$ gives equality of the logarithmic moments through $L$, and inversion preserves both multisets with their weights.
The constant moments are $N$ and $s_0$.
At an $L$-th root $\xi$ the nonconstant terms of the Laurent kernel therefore give the difference $Lk_\xi-s_0$ from the constant contribution $N$.
This includes $L=1$ with $F_1=1$.

For $w=\xi/\alpha$ the modulus of the ordinary square in the Laurent formula is the squared modulus of the geometric sum.
Averaging cancels exactly the mixed terms since $0<|a-b|<L$ off the diagonal.
The remaining average is $L^{-1}\sum_{a=0}^{L-1}|\alpha|^{L-1-2a}$, at most $\exp(L|\log|\alpha||)$.
Put $D_L=\exp(L\mu)-1$.
Expanding a product of one plus the nonnegative exponential excesses bounds their sum on each side of the circle by $D_L$.
Thus the sum of the averaged kernel moduli is bounded by $N+2D_L$, and the moment at $L$ gives $|s_0|\le N+D_L$ using only interior excesses.
The triangle inequality now gives $|N-s_0|+N+2D_L\le3N+3D_L$.

For integral $P$, the two binomial products have constant coefficient one and are primitive.
The primitive gcd and primitive integral representatives of the rational cofactors multiply to primitive polynomials by Gauss's lemma.
The scalar in each original product is therefore a sign, and the factors can all be normalized at zero.
After cancellation their total degree is exactly $\sum_\xi|k_\xi|$, with all roots on the circle and both measures zero.
The choice $K=3(1+B_0)$ in (4) is independent of $L$.
At $s=L$ the example has coefficient $t+1$ at $z^L$ in $P/U-1$, with every $k_\xi=t$ and $\mu=0$, so no such bound survives that endpoint.

For $N=4n+2$, rounding $N^{1-\gamma/2}$ to a multiple of four gives $k<N/2$ eventually and $k\gg(\log N)^2$.
A common root of the two simple binomials would have $\zeta^N=1$ and $(\zeta^2)^{k/2}=-1$, impossible because $N/2$ is odd.
All roots have modulus one, the first discrepancy with $U=1$ is $k$, and the eigenvalues of $D$ on the span of the four monomials are $0,x,1-x,1$.
The operator polynomial equals $(T^2-T)(T^2-T+x(1-x))/2$, so its cubic coefficient has modulus one and the other moduli are smaller.
We have $\|a_1\|=x(1-x)/2\sim N^{-\gamma/2}/2$, eventually above $N^{-\gamma}$ and tending to zero.
Evaluation at $x>0$ with $a_0=0$ gives $xC_x=0$.
This verifies exact cancellation at measure zero and leaves the shrinking positive case with a decreasing linear coefficient open.

### Evidence and source limits

The mathematical bodies through the last nonblank line with a terminal LF match the working hashes in R2972 for v5, R2971 for v4 and both R2167 and R2168 for C345 v961.
I checked the selected decisions and those findings at the interfaces used above.
For v5 the current v2 shift estimate has row bound $b\,b!X^b$ from $b$ entries each bounded by $b!X^b$.
Omitting just that extra factor $b$ in a copy used for hashing recovers the digest in R2968.
R2968 and R2972 both checked the larger bound.
The factor has no effect on the limit for fixed degree.
For v961 the integral step applies C147 v198 to the original pair at a fixed uncentered norm bound and strictly small measure sum.
I verified this scope against its statement, decision and R1472.
I rely on the established input proofs at these scopes and have not repeated the earlier analytic and arithmetic proof chains.

I found the recorded source evidence sufficient for the mathematical uses.
Den09, arXiv v1, Section 1 supplies the total logarithmic convention.
I accept Hay59, TIFR electronic edition, Part I, Section 1.2, centered (1.2) with the recorded boundary treatment.
For a polynomial nonzero at zero, adding the interior contributions to the logarithm of the modulus of its constant coefficient gives the displayed leading coefficient formula.
Any power of $z$ at zero may be removed because its boundary modulus is one.
Hun74, Lemma III.6.11 applies over the unique factorization domain $\mathbb Z$.

The finite sum itself gives $F_L(e^{it})=1+2\sum_{j=1}^{L-1}(1-j/L)\cos(jt)$, agreeing with v4 at $L\ge2$.
The Smy08 unit records the check of the phased square and cosine weights in arXiv v2, Section 4.1.
I used this audit for attribution and verified the Laurent identity directly.
The unit does not reproduce the printed prefactor before (10) on page 325, and I could not check the printed factor of two independently from a regular local copy within scope.
The proof of (10) in v8 uses only the explicit finite sum.
I did not re-audit the original source proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v8 introduction](../../claims/Yin_C_G1004_v8.md#origin) | I checked the distinction between initial agreement and exact annihilation in v5. |
| [Finding](#finding) | [C1004 v8 statement](../../claims/Yin_C_G1004_v8.md#statement) | I checked the measure, parameter order, normalized coefficients and both assertions (2) and (3). |
| [Finding](#finding) | [Long agreement](../../claims/Yin_C_G1004_v8.md#agreement) | I checked (4), its specialization to v4, finiteness of the first discrepancy and the limit of its degree fraction. |
| [Finding](#finding) | [Clearing denominators](../../claims/Yin_C_G1004_v8.md#tail) | I checked conjugation, the strict degree cutoff and the shifted residual in (5) for arbitrary finite orders. |
| [Finding](#finding) | [Coefficient estimates](../../claims/Yin_C_G1004_v8.md#window) | I checked the integer lower bound, logarithmic coefficients and the weighted tail in (6)–(8). |
| [Finding](#finding) | [All derivative orders](../../claims/Yin_C_G1004_v8.md#powers) | I checked the product rule, recurrence, geometric sum and residual absorption in (9). |
| [Finding](#finding) | [Truncated product](../../claims/Yin_C_G1004_v8.md#product) | I checked the choice of radius, full product lower bound and recovery of the omitted coefficients. |
| [Finding](#finding) | [First discrepancy and gap](../../claims/Yin_C_G1004_v8.md#gap) | I checked the relative error, bounded degrees and contradiction for fixed positive linear coefficient bound. |
| [Finding](#finding) | [Signed grid](../../claims/Yin_C_G1004_v8.md#signed) | I checked (10), the integral consequence with variable grid size and the example at equality of order and grid size. |
| [Finding](#finding) | [Zero measure example](../../claims/Yin_C_G1004_v8.md#zero) | I checked squarefreeness, agreement, the four eigenvalues, normalization and exact cancellation. |
| [Finding](#finding) | [C1004 v5 coefficient test](../../claims/Yin_C_G1004_v5.md#statement) | I checked the hypotheses for (1)–(3) with the same length and unrestricted finite order. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the trace sizes used at the growing length and fixed indices. |
| [Finding](#finding) | [C1004 v5 expansion](../../claims/Yin_C_G1004_v5.md#expansion) | I checked the geometric estimate and the exponent cost of the cubic relation. |
| [Finding](#finding) | [C1004 v5 minors](../../claims/Yin_C_G1004_v5.md#minors) | I checked the determinant exponent and the length of rational agreement. |
| [Finding](#finding) | [C1004 v5 denominator calculation](../../claims/Yin_C_G1004_v5.md#solution) | I checked the fixed divisor set and polynomial degree bound used before imposing any order restriction in v8. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#statement) | I checked (1) and (2) for approximants both equal to one and the rescaled fixed fraction. |
| [Finding](#finding) | [C345 v961 integral pairs](../../claims/Yin_C_G0345_v961.md#integer) | I checked common factors, the joint height correction and the strict small measure threshold. |
| [Finding](#finding) | [C1004 v4 comparison](../../claims/Yin_C_G1004_v4.md#statement) | I checked the hypotheses retained in the alternative proof of its conclusion (4). |
| [Finding](#finding) | [C1004 v4 kernel](../../claims/Yin_C_G1004_v4.md#kernels) | I checked the finite Fourier weights and their normalization for lengths at least two. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 definition with probability measure and total natural logarithm. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula, multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the Section 4.1 attribution at the recorded inspection scope and derived the weights directly. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma for integral cancellation with constant term one. |
| [Finding](#finding) | [C1004 v2 trace input](../../claims/Yin_C_G1004_v2.md#statement) | I checked the v5 substitution and the exponent sum at fixed denominator degree. |
| [Finding](#finding) | [C1004 v2 shift](../../claims/Yin_C_G1004_v2.md#shift) | I checked the corrected row bound against the recorded cofactor estimate. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | I checked the fixed norm bound and measure sum in the integral step of C345 v961. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I checked the earlier coverage of v5 for unrestricted order and its use of v2. |
| [Finding](#finding) | [R2971](Yin_R_G2971_v1.md#finding) | I checked the identified v4 comparison and kernel convention. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | I verified coverage of the v961 integral extension and unit approximants. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I verified the second review of the integral reduction and cancellation threshold in v961. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I checked the scope of the trace result and the row factor in its shift estimate. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I checked the reviewed scope of the fixed bound comparison invoked by v961. |
